import unittest

from flip_flops import D, DFromJK, DFromSR, JK, SR, T, TFromSR, excitation_table


class CharacteristicTables(unittest.TestCase):
    # every row of each table: (Q, inputs) -> Q+

    def test_sr(self):
        rows = {(0, (0, 0)): 0, (1, (0, 0)): 1,   # hold
                (0, (1, 0)): 1, (1, (1, 0)): 1,   # set
                (0, (0, 1)): 0, (1, (0, 1)): 0}   # reset
        for (q, inputs), q_next in rows.items():
            self.assertEqual(SR(q).clock(*inputs), q_next, f"SR Q={q} SR={inputs}")
        with self.assertRaises(ValueError):
            SR().clock(1, 1)

    def test_jk(self):
        rows = {(0, (0, 0)): 0, (1, (0, 0)): 1,   # hold
                (0, (1, 0)): 1, (1, (1, 0)): 1,   # set
                (0, (0, 1)): 0, (1, (0, 1)): 0,   # reset
                (0, (1, 1)): 1, (1, (1, 1)): 0}   # toggle
        for (q, inputs), q_next in rows.items():
            self.assertEqual(JK(q).clock(*inputs), q_next, f"JK Q={q} JK={inputs}")

    def test_d(self):
        for q in (0, 1):
            for d in (0, 1):
                self.assertEqual(D(q).clock(d), d)

    def test_t(self):
        for q in (0, 1):
            self.assertEqual(T(q).clock(0), q)      # hold
            self.assertEqual(T(q).clock(1), 1 - q)  # toggle


class Conversions(unittest.TestCase):

    def test_d_from_jk_and_sr_act_like_d(self):
        for cls in (DFromJK, DFromSR):
            for q in (0, 1):
                for d in (0, 1):
                    self.assertEqual(cls(q).clock(d), D(q).clock(d), f"{cls.__name__} Q={q} D={d}")

    def test_t_from_sr_acts_like_t(self):
        for q in (0, 1):
            for t in (0, 1):
                self.assertEqual(TFromSR(q).clock(t), T(q).clock(t), f"T from SR Q={q} T={t}")

    def test_a_sequence_of_clocks(self):
        ff = TFromSR()
        self.assertEqual([ff.clock(t) for t in (1, 1, 0, 1)], [1, 0, 0, 1])


class ExcitationTables(unittest.TestCase):
    # "I want Q to go from this to that, which inputs do I apply?"

    def test_sr_excitation_matches_my_notes(self):
        table = excitation_table(SR)
        self.assertEqual(sorted(table[(0, 0)]), [(0, 0), (0, 1)])  # S=0, R=X
        self.assertEqual(table[(0, 1)], [(1, 0)])                  # S=1, R=0
        self.assertEqual(table[(1, 0)], [(0, 1)])                  # S=0, R=1
        self.assertEqual(sorted(table[(1, 1)]), [(0, 0), (1, 0)])  # S=X, R=0

    def test_jk_excitation_matches_my_notes(self):
        table = excitation_table(JK)
        self.assertEqual(sorted(table[(0, 0)]), [(0, 0), (0, 1)])  # J=0, K=X
        self.assertEqual(sorted(table[(0, 1)]), [(1, 0), (1, 1)])  # J=1, K=X
        self.assertEqual(sorted(table[(1, 0)]), [(0, 1), (1, 1)])  # J=X, K=1
        self.assertEqual(sorted(table[(1, 1)]), [(0, 0), (1, 0)])  # J=X, K=0


if __name__ == "__main__":
    unittest.main()
