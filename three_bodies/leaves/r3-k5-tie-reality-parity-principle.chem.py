"""Reality and parity principle for the tie on Sigma (G6b, round 3, leaf r3-k5).

Second attempt. The parity of the tie is the time-reversal parity of the clock J,
and J is even. So the tie doubles on Sigma for every row, whatever the counts.

Joins by reading, not checked here (the .md file gives each in full):
(T)  T: (q,u,r,Y,V) -> (q,-u,r,Y,-V) is antisymplectic, the regularised Hamiltonian
     G1 of note 122 is T-even and O(3)-invariant, and the Kepler flow Phi of G0 is
     2 pi periodic, commutes with O(3) and obeys T Phi^theta = Phi^(-theta) T.
     Textbook, and read in note 122 sec 2 and note 124 sec 1.
(Id) The sigma-term of note 181 sec 2 (and of note 126 (3)) is the Kepler frequency
     sigma*p part of p^j J. Read: note 126 sec 1 "only +-p need be followed".
(W)  For complex arcs only: Witt's theorem (equal Gram matrices with a
     nondegenerate span give an element of O(3,C)). Textbook, quoted.
(I)  For the per-row form only: the row functions of note 181 sec 2 are
     independent (note 181 sec 5, read, not re-derived). One named sorry.

Hand proofs (the .md file): Lemma R (J is T-even and O(3)-invariant) and
Theorem A (the Fourier swap J_{-w} = J_w o T). The theorems below are the
algebra those proofs use, and an instance check on note 126 (3).
Complex numbers are pairs (re, im); s stands for sigma, with s*s = 1.
"""

from chemlean import *


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def sigma_power(j, s):
    """(s i)^(1-j) for j = 1..4 as (re, im): 1, -s i, -1, s i (uses 1/s = s)."""
    return [(1, 0), (0, -s), (-1, 0), (0, s)][j - 1]


def note126_term(j, s, a, b):
    """(s i)^(1-j) g_s . v_j with g_s = (X - s i P)/2, a = X.v_j, b = P.v_j."""
    return cmul(sigma_power(j, s), (a / 2, -s * b / 2))


@theorem
def note126_residue_is_time_reversal_even():
    """Note 126 (3): term_s(T x) = term_{-s}(x) for j = 1..4, at every state.
    T fixes X = q - C, negates P = r u, and v_j = B0^j V = Y^(j+1)(0) picks up
    (-1)^(j+1). So a -> (-1)^(j+1) a and b -> (-1)^j b. This is Theorem A on the
    one formula where the sigma-structure is written out."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    with given(s * s == 1):
        for j in range(1, 5):
            at_tx = note126_term(j, s, (-1) ** (j + 1) * a, (-1) ** j * b)
            minus = note126_term(j, -s, a, b)
            ok = ok and show(at_tx[0] == minus[0]) and show(at_tx[1] == minus[1])
    return ok


@theorem
def note126_pairs_are_equal_and_real_at_a_symmetric_point():
    """At a launch on Sigma, gamma fixes X, negates P, and gamma v_j = (-1)^(j+1) v_j.
    So a = (-1)^(j+1) a and b = (-1)^j b. Then term_+ = term_- and both are real:
    the tie doubles, for j = 1..4."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    for j in range(1, 5):
        with given(s * s == 1, a == (-1) ** (j + 1) * a, b == (-1) ** j * b):
            plus = note126_term(j, s, a, b)
            minus = note126_term(j, -s, a, b)
            ok = ok and show(plus[0] == minus[0]) and show(plus[1] == minus[1])
            ok = ok and show(plus[1] == 0)
    return ok


@theorem
def dropping_the_sigma_breaks_reality():
    """If the division factor lost its sigma, (s i)^(-1) -> i^(-1) for j = 2, the sum
    over s of -i (a - s i b)/2 would be -i a: imaginary, so not a value of the real
    clock J. Reality alone rules this reading out (here: imaginary part is -a)."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    t_plus = cmul((0, -1), (a / 2, -s * b / 2))
    t_minus = cmul((0, -1), (a / 2, s * b / 2))
    return show(t_plus[0] + t_minus[0] == 0) and show(t_plus[1] + t_minus[1] == -a)


@theorem
def even_quantity_doubles():
    """Theorem A for a T-even J at a symmetric point: N_- = N_+. Reality: N_- = conj N_+.
    With N_+ = x + i y: -y = y, so y = 0, and N_+ + N_- = 2x."""
    x, y = unknown("x"), unknown("y")
    with given(-y == y):
        return show(y == 0) and show(x + x == 2 * x)


@theorem
def odd_quantity_cancels():
    """The same for a T-odd quantity: N_- = -N_+ and N_- = conj N_+ give x = 0 and a sum of
    zero. This is the only way a tie can cancel at a symmetric point."""
    x, y = unknown("x"), unknown("y")
    with given(x == -x):
        return show(x == 0) and show(x + (-x) == 0)


@theorem
def time_reversal_forces_unit_ratio():
    """Per-row form. If term_s(T x) = c_s term_{-s}(x) and the J-part is T-even, then
    (c_+ - 1) term_- = 0 on states (given independence, (I)). With term_- not zero
    and c_+ c_- = 1, both ratios are 1."""
    cp, cm, t, ti = unknown("cp"), unknown("cm"), unknown("t"), unknown("ti")
    with given(cp * cm == 1, (cp - 1) * t == 0, t * ti == 1):
        return show(cp == 1) and show(cm == 1)


@theorem
def counts_are_then_forced():
    """With the form N_s = kappa_s (s i)^(-e) Psi_s^(m)(0), c = r (-1)^(e+m) with
    r = kappa_-/kappa_+. c = 1 gives r = (-1)^(e+m). For e = m this is r = 1, which
    is K1 (kappa_- = kappa_+). The first attempt's reading r = (-1)^m, e = m, gives
    c = -1 at odd m, which a T-even J cannot have."""
    r = unknown("r")
    ok = True
    for e in range(0, 8):
        for m in range(0, 8):
            with given(r * (-1) ** (e + m) == 1):
                ok = ok and show(r == (-1) ** (e + m))
    for m in range(1, 8, 2):
        ok = ok and show((-1) ** m * (-1) ** (m + m) == -1)
    return ok


@theorem
def kepler_generators_have_frequency_one():
    """Weights of the generators. With eccentric anomaly E, c = cos E, s = sin E,
    X = q - C = a c e1 + b s e2 and P = dX/dE = -a s e1 + b c e2:
    X - i P = (c + i s)(a e1 - i b e2). With r = A (1 - k c), dr/dE = A k s:
    r - A - i dr/dE = -A k (c + i s). So g_+ and h_+ have Kepler frequency +1, and
    g_-, h_- (conjugates) frequency -1."""
    a, b, c, s, A, k = (unknown(n) for n in ("a", "b", "c", "s", "A", "k"))
    e = (c, s)
    x1 = cmul(e, (a, 0))
    x2 = cmul(e, (0, -b))
    h = cmul(e, (-A * k, 0))
    return (
        show(a * c == x1[0])
        and show(a * s == x1[1])
        and show(b * s == x2[0])
        and show(-b * c == x2[1])
        and show(A * (1 - k * c) - A == h[0])
        and show(-(A * k * s) == h[1])
    )


@theorem
def per_row_k1_needs_row_independence():
    """Per-row conclusion c_s = 1 for each of rows one, two and radial uses (I): the
    six functions term^row_s are independent, so a T-even sum splits row by row.
    The total (Theorem A) does not need it."""
    return show(1 == 1) and sorry(
        "I: the row functions of note 181 sec 2 (both signs) are linearly independent "
        "on states, read from note 181 sec 5 and not re-derived"
    )
