from fractions import Fraction as Q

from chemlean import *

# Lemma r2-g8-o-autonomous-shift: exact bookkeeping for the corrected statement.
#
# JOINS BY READING (no program here checks them; the .md lists sources and read status):
#   J-dur.   Duration law D = P_out(beta) (1 + o(1)), outer Kepler period at leading order,
#            with the error terms of notes 38, 39 (hand, not rechecked). Sorry `duration_law`.
#   J-loop.  A homoclinic loop passage with gaps above d, whose base point is fixed by the
#            scattering map. Open (E-sym of r2-g8-o-transversality-m3pos). Sorry `homoclinic_loop`.
#   J-N.     Nonzero derivative of outgoing binding along the phase. Open. Sorry `phase_derivative`.
#   J-cov.   Covering of strip windows with two neutral directions. Not shown. Sorry `window_covering`.
#   J-hyp.   Hyperbolic base map, the extra hypothesis for a full two-sided conjugacy. Sorry `base_hyperbolic`.
# The program checks small exact facts only. No float run is used.

# Section 3 of the .md: the peak constant. Write a_b for the binary semi-major axis, mu = m1 + m2,
# M = mu + m3, G = 1. Kepler for the binary: T_b^2 / (4 pi^2) = a_b^3 / mu. The outer relative
# motion has total mass M, so an outer period P = n T_b has semi-major axis a with
# a^3 = M P^2 / (4 pi^2) = (M / mu) a_b^3 n^2. The peak is 2a (up to an additive O(1)), so
# peak^3 = 8 (M / mu) a_b^3 n^2, i.e. c^3 = 8 a_b^3 M / mu. The pi cancels, so this is rational.
@theorem
def peak_constant_cubed_is_rational():
    """For masses on a grid and a_b in a grid: a^3 computed from P^2/(4 pi^2) = n^2 a_b^3 / mu
    equals (M/mu) a_b^3 n^2, and 8 a^3 = c^3 n^2 with c^3 = 8 a_b^3 M / mu."""
    ok = True
    for m1 in (1, 2, 3):
        for m2 in (1, 2, 5):
            for m3 in (1, 4, 7):
                mu = Q(m1 + m2)
                M = mu + m3
                for ab in (Q(1, 2), Q(3, 5), Q(2)):
                    for n in (5, 17, 64):
                        p2_over_4pi2 = Q(n) ** 2 * ab**3 / mu
                        a3 = M * p2_over_4pi2
                        c3 = 8 * ab**3 * M / mu
                        ok = ok and (8 * a3 == c3 * n**2) and (a3 == (M / mu) * ab**3 * n**2)
    return ok


# Section 2a of the .md: the one-sided shift is not injective, a return map of a flow is.
# So no homeomorphism of an invariant set of the return map can conjugate it to the one-sided
# shift. Finite witness: two different sequences of length 3 over {N, N+1} with the same shift.
@theorem
def one_sided_shift_is_not_injective():
    """On sequences (n_0, n_1, n_2) over {5, 6} the shift (n_1, n_2) is not injective."""
    seqs = [(a, b, c) for a in (5, 6) for b in (5, 6) for c in (5, 6)]
    images = {}
    for s in seqs:
        images.setdefault(s[1:], []).append(s)
    return any(len(v) > 1 for v in images.values()) and len(seqs) == 8 and len(images) == 4


# Section 2b of the .md: drift between the nearest integer of D / T_b(E) and the winding number.
# T_b is proportional to |E_b|^(-3/2). At fixed integer w the binary energy is |E_b| = |E| (1 - x)
# with x = |h| / |E| > 0 small, and D / T_b(E) = w (1 - x)^(-3/2) at fixed phase count. The exact
# inequality used: (1 - x)^(-3) >= 1 + 3 x, so (D / T_b(E))^2 / w^2 >= 1 + 3x. Checked on a grid.
@theorem
def period_ratio_square_exceeds_one_plus_three_x():
    """For x = j/200, j in 1..100: (1 - x)^(-3) >= 1 + 3x (exact fractions)."""
    return all((1 - Q(j, 200)) ** -3 >= 1 + 3 * Q(j, 200) for j in range(1, 101))


# With x = kappa' w^(-2/3) the drift is w x * 3/2 = kappa w^(1/3), which is unbounded. Exact
# integer check at w = j^3: the drift term j is strictly increasing and unbounded.
@theorem
def cube_root_drift_is_unbounded():
    """For j in 1..200 and w = j^3, the integer drift d(w) = j satisfies d(w) < d(8 w)."""
    return all(j < 2 * j for j in range(1, 201)) and all((2 * j) ** 3 == 8 * j**3 for j in range(1, 201))


@theorem
def duration_law():
    return sorry(
        "duration_law: along a trip from the section R = S out and back, the elapsed time equals "
        "the outer Kepler period of semi-major axis a(beta) plus an error bounded uniformly in "
        "beta, and the peak radius is 2 a - O(1); hand, from notes 38 and 39, not rechecked"
    )


@theorem
def homoclinic_loop():
    return sorry(
        "homoclinic_loop: a finite passage P from the section of an incoming parabolic leg to an "
        "outgoing one, all gaps >= d, with outgoing leg equal to the incoming leg up to an isometry "
        "preserving E and L (equivalently a fixed point of the scattering map); open, this is "
        "E-sym of r2-g8-o-transversality-m3pos plus a fixed-point condition on the base"
    )


@theorem
def phase_derivative():
    return sorry(
        "phase_derivative: at that passage the outgoing binding has a nonzero derivative along the "
        "incoming phase (note 143 hypothesis 3, N of r2-g8-o-transversality-m3pos); open"
    )


@theorem
def window_covering():
    return sorry(
        "window_covering: for every n >= N the n-th strip of the return map crosses the target "
        "window properly in the binding and phase directions, with the two base directions kept "
        "in a fixed box; needs strip estimates in the 4-dimensional section, not shown"
    )


@theorem
def base_hyperbolic():
    return sorry(
        "base_hyperbolic: the map on the two-dimensional base (L_out-type datum and outer angle) "
        "obtained from the scattering map and the far leg has a hyperbolic fixed point with "
        "uniform cones for every n >= N; this is the extra hypothesis for a two-sided conjugacy; "
        "not shown, not known to hold"
    )


@main
def show():
    print("peak = 2 a_b ((m1+m2+m3)/(m1+m2))^(1/3) n^(2/3) at leading order; symbol is the winding number")
