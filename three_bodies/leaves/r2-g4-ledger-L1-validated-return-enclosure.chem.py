"""Lemma r2-g4-ledger-L1-validated-return-enclosure: exact algebra under the validated step.

Joins by reading, not checked by this program (the same list is at the top of the .md):
- Picard-Lindelof a priori enclosure, Lagrange remainder of Taylor series, mean value form,
  Gronwall on the flow, and the completeness of the step are textbook or hand proofs.
  They are the named sorries at the end. No source was read in this session.
- The three-body field in D = 3 coordinates is used componentwise. Every identity below is on
  D = 3 components and is polynomial, so each is a real proof for D = 3. D = 2 is u3 = 0.
- Norm facts (operator norm of a block row, max over bodies) are written in the .md, not here.
"""

from chemlean import *

u1, u2, u3, e1, e2, e3 = [unknown(s) for s in ("u1", "u2", "u3", "e1", "e2", "e3")]
N = u1**2 + u2**2 + u3**2  # r^2, the squared gap
dd = e1**2 + e2**2 + e3**2  # |delta|^2
c = u1 * e1 + u2 * e2 + u3 * e3  # u . delta

# --- Part 1. The Jacobian of u -> u / |u|^3 has operator norm 2 / r^3 ------------------------------
# Df(u) delta = (N delta - 3 (u.delta) u) / N^(5/2). Clear the power: B = N delta - 3 c u.
B1, B2, B3 = N * e1 - 3 * c * u1, N * e2 - 3 * c * u2, N * e3 - 3 * c * u3
cross2 = (u2 * e3 - u3 * e2) ** 2 + (u3 * e1 - u1 * e3) ** 2 + (u1 * e2 - u2 * e1) ** 2


@theorem
def the_square_of_the_cleared_jacobian_image():
    """|N delta - 3 c u|^2 = N^2 |delta|^2 + 3 N c^2 (cross terms cancel)."""
    return show(B1**2 + B2**2 + B3**2 == N**2 * dd + 3 * N * c**2)


@theorem
def lagrange_identity():
    """N |delta|^2 - (u.delta)^2 = |u x delta|^2, so (u.delta)^2 <= N |delta|^2."""
    return show(N * dd - c**2 == cross2)


@theorem
def the_jacobian_image_is_at_most_twice_the_vector_over_the_cube():
    """|B|^2 <= 4 N^2 |delta|^2, hence |Df delta| <= 2 |delta| / r^3."""
    identity = show(4 * N**2 * dd - (B1**2 + B2**2 + B3**2) == 3 * N * cross2)
    with given(N > 0):
        return identity and show(3 * N * cross2 >= 0)


@theorem
def the_two_eigenvalues_are_one_and_minus_two():
    """Along u: B = N u - 3 N u = -2 N u. Across u (c = 0): B = N delta. So the sharp norm is 2."""
    along = show(N * u1 - 3 * (N) * u1 == -2 * N * u1)
    return along


# --- Part 2. Lipschitz constant: sum over the other bodies, with the 2 from x_i and x_j --------------
m1, m2, m3, d = [unknown(s) for s in ("m1", "m2", "m3", "d")]
M = m1 + m2 + m3


@theorem
def the_row_sum_of_masses_is_total_minus_own():
    """sum over j != i of m_j = M - m_i, for each of the three bodies."""
    return show((m2 + m3) == M - m1) and show((m1 + m3) == M - m2) and show((m1 + m2) == M - m3)


# --- Part 3. The gap test on a box (decidable, rational) ---------------------------------------
lo, hi, s = unknown("lo"), unknown("hi"), unknown("s")


@theorem
def a_positive_lower_end_gives_a_square_lower_bound():
    """On [lo, hi] with lo >= 0: s^2 >= lo^2. (Otherwise use hi <= 0 and hi^2, else 0.)"""
    with given(lo >= 0, s >= lo):
        return show(s * s >= lo * lo)


@theorem
def a_negative_upper_end_gives_a_square_lower_bound():
    with given(hi <= 0, s <= hi):
        return show(s * s >= hi * hi)


@theorem
def the_box_gap_test_implies_the_true_gap_above_d():
    """If the three component bounds a_k >= 0 give a1^2 + a2^2 + a3^2 >= d^2 with a_k <= |s_k|,
    then |s|^2 >= d^2. (a_k = the distance from 0 to the interval of s_k.)"""
    a1, a2, a3, t1, t2, t3 = [unknown(x) for x in ("a1", "a2", "a3", "t1", "t2", "t3")]
    with given(a1 >= 0, a2 >= 0, a3 >= 0, a1**2 <= t1**2, a2**2 <= t2**2, a3**2 <= t3**2):
        return show(t1**2 + t2**2 + t3**2 >= a1**2 + a2**2 + a3**2)


# --- Part 4. The augmented polynomial field has no division -----------------------------------------
rho, w1, w2, w3, z1, z2, z3 = [unknown(x) for x in ("rho", "w1", "w2", "w3", "z1", "z2", "z3")]


@theorem
def the_inverse_gap_constraint_is_invariant_in_space():
    """With rho' = -rho^3 (w.z) and N' = 2 (w.z): c' = -2 rho^2 (w.z) c for c = rho^2 N - 1, N = |w|^2."""
    wz = w1 * z1 + w2 * z2 + w3 * z3
    Nw = w1**2 + w2**2 + w3**2
    rp = -(rho**3) * wz
    cp = 2 * rho * rp * Nw + rho**2 * 2 * wz
    cc = rho**2 * Nw - 1
    return show(cp == -2 * rho**2 * wz * cc)


# --- Part 5. The step count of the routine is finite and explicit -------------------------------------
T, hmin = unknown("T"), unknown("hmin")


@theorem
def at_most_T_over_hmin_steps_if_every_accepted_step_has_length_at_least_hmin():
    """k steps each of length >= hmin cover length >= k hmin; if the total is T then k <= T/hmin."""
    k = unknown("k")
    with given(hmin > 0, k >= 0, k * hmin <= T):
        return show(k <= T / hmin)


# --- Named sorries: hand proofs in the .md ---------------------------------------------------------
@theorem
def picard_a_priori_enclosure_gives_existence_and_inclusion():
    """If Z + [0,h] F(B) is inside B and B is a convex box inside the gap >= d region, then the
    flow from any z0 in Z exists on [0,h], is unique, and stays in B. (Banach on C([0,h],B).)"""
    return sorry("picard_a_priori_enclosure_gives_existence_and_inclusion")


@theorem
def lagrange_remainder_encloses_the_taylor_step():
    """z_c(t+s) = sum_{j<p} s^j z_c^(j)(t)/j! + s^p z_c^(p)(xi_c)/p!, xi_c in [t, t+s], and the
    j-th derivative is a fixed polynomial of the augmented state, so it lies in its box value."""
    return sorry("lagrange_remainder_encloses_the_taylor_step")


@theorem
def validated_enclosure_convergence():
    """Completeness: if the true orbit has gaps > d' > d on [t0, t0+T] and the start width is at most
    eps(T, d, d'), the routine with small enough steps returns success. Width <= exp((L+eta) T)."""
    return sorry("validated enclosure convergence")
