"""Scalar checks for the shared join h6-shared-join-24-h-start-energy-band.

The join is the fixed outer-energy band at the start of the counterexample.  Note 184
states the initial condition `-rho B >= b0 p^2`, and note 183 section 1 uses the same
band in the normalization `0 < b0 <= -B/p^2 <= b1 < K/2`.  Here B = B_phys is the
physical outer Kepler energy B_phys = |V|^2/2 - K/R_phys of note 95 section 1, at the
start.  Multiplying the normalized band by rho > 0 gives

    rho b0 <= -rho B_phys/p^2 <= rho b1 < rho K/2.

The consumer h4-k4-cnew-traverse-end-energy-tests uses the lower end,
`-rho B_phys/p^2 >= rho b0`, at section 3 (H), and its program takes the resulting
lower bound as a hypothesis of `high_end_test_at_the_start`.

This program checks the exact algebra: note 184's constant rho b0 is positive, its
initial condition is the normalized band, the normalized band gives the weighted
lower end, and the consumer's composition with its energy identity follows.  The band
itself is not proved: it is the counterexample's initial-condition hypothesis (a
J-source), and this leaf derives its exact weighted consequences once.  There is no
sorry and no float.
"""

from chemlean import *


@theorem
def the_weighted_energy_is_rho_times_the_normalized_energy():
    """For rho > 0 and p > 0, rho * (-B/p^2) = -rho B/p^2.  This is the exact
    rewriting that turns a bound on the normalized energy -B/p^2 into the weighted
    quantity -rho B/p^2 the consumer uses."""
    p = unknown("p", above=0)
    rho = unknown("rho", above=0)
    B = unknown("B")
    return show(rho * (-B / p**2) == -rho * B / p**2)


@theorem
def the_note_184_constant_is_positive():
    """rho > 0 and b0 > 0 give rho b0 > 0.  This is the positive constant in note 184's
    initial condition `-rho B >= (rho b0) p^2`, so the weighted lower end below is a
    genuine positive floor, not zero."""
    rho = unknown("rho", above=0)
    b0 = unknown("b0", above=0)
    return show(rho * b0 > 0)


@theorem
def the_note_184_hypothesis_is_the_normalized_band():
    """Note 184's initial condition, written with the note 183 constant, is
    `-rho B >= (rho b0) p^2`.  Dividing by rho p^2 > 0 gives `-B/p^2 >= b0`, the lower
    end of note 183 section 1's normalized band.  The constants b0 and rho b0 are the
    same condition renamed: rho and p are fixed positives."""
    p = unknown("p", above=0)
    rho = unknown("rho", above=0)
    b0 = unknown("b0", above=0)
    B = unknown("B")
    with given(
        -rho * B >= rho * b0 * p**2,
        example=[p == 1, rho == 2, b0 == 1, B == -1],
    ):
        return show(-B / p**2 >= b0)


@theorem
def the_start_band_gives_the_weighted_lower_bound():
    """The lower end of the fixed band, `-B/p^2 >= b0`, multiplied by rho > 0, gives
    the shared weighted lower bound `-rho B/p^2 >= rho b0`.  This is the statement the
    consumer reads at the start."""
    p = unknown("p", above=0)
    rho = unknown("rho", above=0)
    b0 = unknown("b0", above=0)
    B = unknown("B")
    with given(
        -B / p**2 >= b0,
        example=[p == 1, rho == 2, b0 == 1, B == -1],
    ):
        return show(-rho * B / p**2 >= rho * b0)


@theorem
def the_start_band_gives_the_weighted_upper_bound():
    """The upper end of the fixed band, `-B/p^2 <= b1 < K/2`, multiplied by rho > 0,
    gives `-rho B/p^2 < rho K/2`.  This records the other side of the fixed band; the
    consumer needs only the lower end, but the band is two-sided."""
    p = unknown("p", above=0)
    rho = unknown("rho", above=0)
    b1 = unknown("b1")
    K = unknown("K")
    B = unknown("B")
    with given(
        -B / p**2 <= b1,
        b1 < K / 2,
        example=[p == 1, rho == 2, b1 == 1, K == 4, B == -1],
    ):
        return show(-rho * B / p**2 < rho * K / 2)


@theorem
def dividing_by_rho_recovers_the_normalized_lower_bound():
    """Conversely, the weighted lower bound `-rho B/p^2 >= rho b0`, divided by
    rho > 0, gives `-B/p^2 >= b0`.  With the previous theorem this shows the two
    normalizations are the same inequality, so no hypothesis is added by using
    note 183's b0 rather than note 184's rho b0."""
    p = unknown("p", above=0)
    rho = unknown("rho", above=0)
    b0 = unknown("b0", above=0)
    B = unknown("B")
    with given(
        -rho * B / p**2 >= rho * b0,
        example=[p == 1, rho == 2, b0 == 1, B == -1],
    ):
        return show(-B / p**2 >= b0)


@theorem
def the_consumer_high_end_uses_the_band():
    """The consumer's instance at section 3 (H).  With P = p^2, the shared join gives
    `-rho B/P >= rho b0`.  The energy identity (E) gives the lower side
    `D >= -rho B/P - A xm^3`.  Composing the two yields `D >= rho b0 - A xm^3`, which is
    the hypothesis its program `high_end_test_at_the_start` takes.  The consumer's own
    next step, `A xm^3 <= rho b0/2` hence `D >= rho b0/2`, is not repeated here."""
    P = unknown("P", above=0)
    rho = unknown("rho", above=0)
    b0 = unknown("b0", above=0)
    A = unknown("A", above=0)
    xm = unknown("xm", above=0)
    B = unknown("B")
    D = unknown("D")
    with given(
        -rho * B / P >= rho * b0,
        -rho * B / P - A * xm**3 <= D,
        example=[P == 1, rho == 1, b0 == 1, A == 1, xm == 1, B == -1, D == 1],
    ):
        return show(rho * b0 - A * xm**3 <= D)


@theorem
def the_start_band_at_an_exact_sample():
    """A sample in exact rationals: p = 1, rho = 2, b0 = 1, b1 = 1, K = 4, B = -1.
    The band is 0 < 1 <= 1 <= 1 < 2, the weighted lower end is 2 >= 2 (equality), and
    the weighted upper end is 2 < 4."""
    p = 1
    rho = 2
    b0 = 1
    b1 = 1
    K = 4
    B = -1
    return (
        show(b0 > 0)
        and show(-B / p**2 >= b0)
        and show(-B / p**2 <= b1)
        and show(b1 < K / 2)
        and show(-rho * B / p**2 >= rho * b0)
        and show(-rho * B / p**2 < rho * K / 2)
        and show(-rho * B / p**2 == 2)
    )
