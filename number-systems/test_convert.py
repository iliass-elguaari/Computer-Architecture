import unittest

from convert import (add_twos_complement, binary_to_decimal, binary_to_hex, binary_to_octal,
                     from_twos_complement, hex_to_binary, subtract_twos_complement, to_binary,
                     to_twos_complement)


class BaseConversions(unittest.TestCase):
    # the examples from my notes

    def test_45_625(self):
        self.assertEqual(to_binary(45.625), "101101.101")
        self.assertEqual(binary_to_hex("101101.101"), "2D.A")
        self.assertEqual(binary_to_octal("101101.101"), "55.5")

    def test_43_25(self):
        self.assertEqual(to_binary(43.25), "101011.01")
        self.assertEqual(binary_to_hex("101011.01"), "2B.4")
        self.assertEqual(binary_to_octal("101011.01"), "53.2")

    def test_binary_to_decimal(self):
        self.assertEqual(binary_to_decimal("110110.1"), 54.5)
        self.assertEqual(binary_to_decimal("10110.101"), 22.625)

    def test_hex_and_octal_back_to_binary(self):
        self.assertEqual(hex_to_binary("2F"), "101111")
        self.assertEqual(binary_to_hex("101111"), "2F")  # 57 octal = 101 111 = 2F hex
        self.assertEqual(binary_to_octal("101111"), "57")

    def test_zero_and_whole_numbers(self):
        self.assertEqual(to_binary(0), "0")
        self.assertEqual(to_binary(8), "1000")
        self.assertEqual(binary_to_hex("0"), "0")

    def test_fraction_that_never_ends_is_cut_off(self):
        self.assertEqual(to_binary(0.1, max_fraction_bits=8), "0.00011001")


class TwosComplement(unittest.TestCase):

    def test_6_bit_examples(self):
        self.assertEqual(to_twos_complement(-19, 6), "101101")
        self.assertEqual(to_twos_complement(27, 6), "011011")
        self.assertEqual(to_twos_complement(-27, 6), "100101")

    def test_7_bit_examples(self):
        self.assertEqual(to_twos_complement(-50, 7), "1001110")
        self.assertEqual(to_twos_complement(-64, 7), "1000000")
        self.assertEqual(from_twos_complement("1011011"), -37)
        self.assertEqual(from_twos_complement("1000001"), -63)
        self.assertEqual(from_twos_complement("0111111"), 63)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            to_twos_complement(32, 6)  # 6 bits only go from -32 to 31
        with self.assertRaises(ValueError):
            to_twos_complement(-33, 6)

    def test_round_trip_every_6_bit_number(self):
        for v in range(-32, 32):
            self.assertEqual(from_twos_complement(to_twos_complement(v, 6)), v)


class Overflow(unittest.TestCase):

    def test_minus_19_plus_27_has_no_overflow(self):
        result, overflow = add_twos_complement("101101", "011011")
        self.assertEqual(from_twos_complement(result), 8)
        self.assertFalse(overflow)

    def test_minus_19_minus_27_overflows(self):
        # -46 doesn't fit in 6 bits, two negatives gave a positive
        result, overflow = subtract_twos_complement("101101", "011011")
        self.assertEqual(result, "010010")
        self.assertTrue(overflow)

    def test_7_bit_examples(self):
        a, b = to_twos_complement(27, 7), to_twos_complement(-50, 7)
        result, overflow = add_twos_complement(a, b)
        self.assertEqual(from_twos_complement(result), -23)
        self.assertFalse(overflow)
        result, overflow = subtract_twos_complement(b, a)  # -50 - 27 = -77, too small
        self.assertTrue(overflow)

    def test_two_positives_giving_a_negative(self):
        result, overflow = add_twos_complement("0111", "0001")  # 7 + 1 in 4 bits
        self.assertEqual(result, "1000")
        self.assertTrue(overflow)


if __name__ == "__main__":
    unittest.main()
