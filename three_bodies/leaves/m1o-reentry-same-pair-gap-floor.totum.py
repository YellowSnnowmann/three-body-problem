"""Exact checks for the lemma m1o-reentry-same-pair-gap-floor (node M1 of LEAF_B.md).

Joins by reading (no program checks them; the hand proofs are in m1o-reentry-same-pair-gap-floor.md):
  1. The Jacobi equations of motion, the Taylor bounds on the tide, and the ODE steps
     (bootstrap, monotone radial energies, averaging over the Kepler period) are hand proofs
     in the md, sections 1 to 6. This program checks only the algebra those proofs use.
  2. The claim that the even trigonometric quadrature on 4 points is exact for trigonometric
     polynomials of degree at most 3 is a one-line hand proof (md section 5).
  3. Notes 51, 49, 92, 125, 105, 108 were not opened. Nothing here rests on them.
  4. `the_inbound_crossing_is_a_launch_of_the_next_trip` calls `the_compact_phase_pair_identity`
     of b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes (since 2026-12-18; open there).
     Read: c2 takes the data B, the conditions (a) to (d) on S, S_0(B) and the bootstrap of
     Theorem A from this leaf, so its "inward re-entry box" is the box of md section 3, and its
     claim (from that box, the next outward crossing R = S has the same pair nearest, with a
     common margin) is the corrected statement of md sections 8 and 9 (item 2).
No float is used. The float run of the md is evidence only and is not checked here.
"""

from fractions import Fraction

from totum import *

_c2 = use("b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes")

# ---------------------------------------------------------------- vector helpers (exact)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def scale(c, a):
    return [c * x for x in a]


def add(*vs):
    return [sum(c) for c in zip(*vs)]


# Rational points (q, u) with |q| rational, from Pythagorean quadruples.
POINTS = [
    ([1, 2, 2], [Fraction(1, 2), -1, Fraction(1, 3)], 3),
    ([2, 3, 6], [Fraction(-1, 5), Fraction(1, 2), 0], 7),
    ([4, 4, 7], [Fraction(1, 4), Fraction(-1, 3), Fraction(1, 7)], 9),
]


@theorem
def eccentricity_vector_identities():
    """With I = |u|^2/2 - kap/r, s = q x u, sigma = |s|^2, A = u x s/kap - q/r:
    |A|^2 = 1 + 2 I sigma/kap^2 and A.q = sigma/kap - r (md section 1, fact G2).
    Exact on rational points with rational r."""
    for q, u, r in POINTS:
        for kap in (Fraction(1), Fraction(3, 2), Fraction(5)):
            s = cross(q, u)
            sig = dot(s, s)
            I = dot(u, u) / 2 - kap / r
            A = add(scale(1 / kap, cross(u, s)), scale(-1 / Fraction(r), q))
            if dot(A, A) != 1 + 2 * I * sig / kap**2:
                return False
            if dot(A, q) != sig / kap - r:
                return False
    return True


@theorem
def kepler_part_of_the_eccentricity_rate_vanishes():
    """A' = (q'' x s + u x s')/kap - (u/r - q (q.u)/r^3). With q'' = -kap q/r^3 + F and s' = q x F
    the Kepler part is -q x s/r^3 - u/r + q (q.u)/r^3, which is zero. So A' = (F x s + u x (q x F))/kap
    (md section 2). Exact on rational points."""
    for q, u, r in POINTS:
        s = cross(q, u)
        r3 = Fraction(r) ** 3
        kepler = add(scale(-1 / r3, cross(q, s)), scale(-1 / Fraction(r), u), scale(dot(q, u) / r3, q))
        if kepler != [0, 0, 0]:
            return False
    return True


kap = unknown("kap", above=0)
J = unknown("J", above=0)  # J = |I| = -I > 0
e = unknown("e", above=0)


@theorem
def pericentre_and_apocentre_in_terms_of_e_and_I():
    """sigma = kap^2 (1 - e^2)/(2 |I|) (from |A|^2 = 1 + 2 I sigma/kap^2). Then
    sigma/(kap (1+e)) = kap (1-e)/(2|I|) and sigma/(kap (1-e)) = kap (1+e)/(2|I|) (md section 2)."""
    with given(e < 1):
        sig = kap**2 * (1 - e * e) / (2 * J)
        return show(sig / (kap * (1 + e)) == kap * (1 - e) / (2 * J)) and show(
            sig / (kap * (1 - e)) == kap * (1 + e) / (2 * J)
        )


a0 = unknown("a0", above=0)
e0 = unknown("e0", above=0)
De = unknown("De", above=0)
DI = unknown("DI", above=0)


@theorem
def pericentre_floor_loss_is_linear_in_the_drifts():
    """d' = kap (1 - e0 - De)/(2 (|I0| + DI)) with |I0| = kap/(2 a0). Then
    a0 (1 - e0) - d' <= a0 De + 2 a0^2 DI / kap (md section 3, Theorem A)."""
    with given(e0 < 1):
        dprime = kap * (1 - e0 - De) / (2 * (kap / (2 * a0) + DI))
        return show(a0 * (1 - e0) - dprime <= a0 * De + 2 * a0 * a0 * DI / kap)


@theorem
def explicit_constants_of_theorem_a():
    """Arithmetic of the explicit bounds in md section 3, with theta >= 1/2, r+ = 4 a0, gamma >= M0/2:
    L <= 16/(3 sqrt M0) S^-3/2 (since 8 sqrt2 / sqrt(M0/2) = 16/sqrt M0);
    De <= 4 * 8 * 8 = 256 times mu sqrt(2/kap) a0^(3/2) L, so the factor 256 * 16/3 = 4096/3;
    DI: 2 * 16 * 8 = 256 and 12 * 16 * 16 = 3072; 3072 * 2/3 = 2048; 256 + 2048 = 2304;
    3072 * 16/3 = 16384; eps1 <= 4 * (1/4) * 4 * 8 = 32 (times M0 a0)."""
    return (
        Fraction(8) * 2 == 16  # 8 sqrt2 * sqrt2 = 16
        and 4 * 8 * 8 == 256
        and Fraction(256 * 16, 3) == Fraction(4096, 3)
        and 2 * 16 * 8 == 256
        and 12 * 16 * 16 == 3072
        and Fraction(3072 * 2, 3) == 2048
        and 256 + 2048 == 2304
        and Fraction(3072 * 16, 3) == 16384
        and Fraction(4) * Fraction(1, 4) * 4 * 8 == 32
    )


# ------------------------------------------------- the Kepler second moment (md section 5)


@theorem
def kepler_second_moments_by_exact_quadrature():
    """Time averages over one Kepler period, in the frame (P, Q) of the ellipse, with eccentric anomaly E:
    x = a (cos E - e), y = b sin E, dt proportional to (1 - e cos E) dE. Each integrand is a trigonometric
    polynomial of degree <= 3 in E, so its mean equals the mean over E = 0, pi/2, pi, 3 pi/2 exactly.
    Result: <x^2> = a^2 (1/2 + 2 e^2), <y^2> = b^2/2 = a^2 (1 - e^2)/2, <x y> = 0. Checked for unknown e."""
    cs = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # (cos E, sin E)
    xx = sum((c - e) ** 2 * (1 - e * c) for c, sn in cs) / 4
    yy = sum(sn**2 * (1 - e * c) for c, sn in cs) / 4  # times b^2
    xy = sum((c - e) * sn * (1 - e * c) for c, sn in cs) / 4  # times a b
    weight = sum((1 - e * c) for c, sn in cs) / 4
    return weight == 1 and xx == Fraction(1, 2) + 2 * e * e and yy == Fraction(1, 2) and xy == 0


@theorem
def secular_spin_rate_projection():
    """With M2 = a^2 diag(1/2 + 2 e^2, (1 - e^2)/2, 0) in the frame (P, Q, n) and any outer direction
    N = (x, y, z): n . ((M2 N) x N) = (5/2) a^2 e^2 x y (md section 5). Polynomial identity in unknowns."""
    x, y, z, a = unknown("x"), unknown("y"), unknown("z"), unknown("a")
    M2N = [a * a * (Fraction(1, 2) + 2 * e * e) * x, a * a * (1 - e * e) / 2 * y, 0 * z]
    torque = cross(M2N, [x, y, z])
    return torque[2] == Fraction(5, 2) * a * a * e * e * x * y


@theorem
def counterexample_orientation_constant():
    """P.N0 = 3/5, Q.N0 = -4/5: (15/2) (3/5)(-4/5) = -18/5, and the S^-3/2 coefficient of the
    pericentre drop: (18/5) / 8 = 9/20 (md section 6)."""
    return Fraction(15, 2) * Fraction(3, 5) * Fraction(-4, 5) == Fraction(-18, 5) and Fraction(18, 5) / 8 == Fraction(
        9, 20
    )


# ---------------------------------------------------------------------- what is not shown


@theorem
def c_k_bounds_of_the_launch_to_reentry_map():
    """The C^1 bound of md section 7 is a hand proof. The closed form of the C^k recursion, and a bound
    better than exp(Lam t*), are not written."""
    return sorry("closed form of the C^k variational recursion for the flow and the crossing time; md section 7")


@theorem
def the_inbound_crossing_is_a_launch_of_the_next_trip():
    """Ill-posed as stated, so not proved. An inbound crossing has R' < 0; the next launch is an
    outward crossing after the compact phase, which is node S2 (md section 8). What is open in its
    place: S2, the compact phase from the inbound crossing (the re-entry box of md section 3) to
    the next outward crossing, with the same pair nearest and a margin. That is
    `the_compact_phase_pair_identity` of b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes,
    open there (join 4)."""
    return _c2.the_compact_phase_pair_identity()


@theorem
def per_trip_losses_combine_to_a_common_margin():
    """The loss is of exact order S^-3/2 per trip and has either sign (md sections 3 and 6).
    A common margin over infinitely many trips needs cancellation between trips."""
    return sorry("a common margin over all trips: cancellation of the per-trip spin drifts; see m1o-no-summable-shortcut")
