"""Flip-flops as tiny Python classes.

Each one holds one bit (q). Calling clock(...) is one clock edge:
it looks at the inputs and the current q, and sets the next q (Q+).
"""


class SR:
    """S=1 sets, R=1 resets, 00 holds. S=R=1 isn't allowed."""

    def __init__(self, q=0):
        self.q = q

    def clock(self, s, r):
        if s and r:
            raise ValueError("S = R = 1 is not allowed on an SR flip-flop")
        if s:
            self.q = 1
        elif r:
            self.q = 0
        return self.q


class JK:
    """Like SR, but J=K=1 toggles instead of being invalid."""

    def __init__(self, q=0):
        self.q = q

    def clock(self, j, k):
        if j and k:
            self.q = 1 - self.q
        elif j:
            self.q = 1
        elif k:
            self.q = 0
        return self.q


class D:
    """Q+ = D, it just copies the input."""

    def __init__(self, q=0):
        self.q = q

    def clock(self, d):
        self.q = d
        return self.q


class T:
    """T=1 toggles, T=0 holds. Q+ = T xor Q."""

    def __init__(self, q=0):
        self.q = q

    def clock(self, t):
        self.q = t ^ self.q
        return self.q


# ---- building one flip-flop out of another (equations from the K-maps in Notes.md) ----

class DFromJK:
    """D out of a JK: J = D, K = D'."""

    def __init__(self, q=0):
        self.ff = JK(q)

    @property
    def q(self):
        return self.ff.q

    def clock(self, d):
        return self.ff.clock(j=d, k=1 - d)


class DFromSR:
    """D out of an SR: S = D, R = D'."""

    def __init__(self, q=0):
        self.ff = SR(q)

    @property
    def q(self):
        return self.ff.q

    def clock(self, d):
        return self.ff.clock(s=d, r=1 - d)


class TFromSR:
    """T out of an SR: S = Q'T, R = QT (Q goes back into the inputs)."""

    def __init__(self, q=0):
        self.ff = SR(q)

    @property
    def q(self):
        return self.ff.q

    def clock(self, t):
        q = self.ff.q
        return self.ff.clock(s=(1 - q) & t, r=q & t)


def excitation_table(ff_class):
    """For each (Q, Q+) pair, which inputs get you there? Found by trying every input.

    Returns {(q, q_next): [inputs that work, ...]}. Used to check the excitation
    tables in my notes.
    """
    from itertools import product
    import inspect

    n_inputs = len(inspect.signature(ff_class.clock).parameters) - 1  # minus self
    table = {}
    for q, inputs in product((0, 1), product((0, 1), repeat=n_inputs)):
        ff = ff_class(q)
        try:
            q_next = ff.clock(*inputs)
        except ValueError:
            continue  # not allowed (SR with 11)
        table.setdefault((q, q_next), []).append(inputs)
    return table
