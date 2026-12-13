"""Exact algebra beside b4-p-parabolic-b1-stable-manifold-and-integral-structure.md.

Second pass.  It keeps the sound glue of the first pass (the outer read-out identity, the
telescoping of the energy integral, the sign trichotomy of the equality, the tail constant,
the C^1 exponents) and adds the exact arithmetic of the two new theorems of the leaf:

  1. Theorem K, the read-out ceiling: for a C^k conclusion the phase term drives the
     (k+1)-th variation of F(T) like T^(k-1), which has to be o(T^2); that holds for
     k <= 2 and fails from k = 3.  So the read-out route's ledger passes for C^1 and C^2
     and cannot reach real-analyticity (AN, r16).  The test is necessary only, so this is
     a ceiling on the route, not a proof of C^2.  Exact integer arithmetic.
  2. Theorem S, the sharpened GL residue on the limit set L: the return defect is the
     continuous image of a speed interval, so opposite strict signs force a zero
     (sufficiency), a single strict sign forces none (obstruction), and the only
     undetermined case is a one-sided touch at an extremum.  Finite models, exact
     rationals.

The two named sorries remain AN (r16) and GL (r17) in the sharpened form of Theorem S.
H16 and the joins J1 to J9 are hypotheses of the assembly, not re-proved here.

No float is used.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """Exact rational claim. `show` ignores a false bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ==================================================== 1. the outer read-out identity


@theorem
def the_read_out_changes_only_by_the_tidal_power():
    """F = R'^2 + h^2/R^2 - 2K/R.  With R'' = -K/R^2 + h^2/R^3 + w:
    F' = 2 R' R'' + 2 h h'/R^2 - 2 h^2 R'/R^3 + 2 K R'/R^2 = 2 R' w + 2 h h'/R^2.
    The Kepler part cancels, so F changes only by the tidal power."""
    rr, rd, h, hd, k, w = (unknown(n) for n in ("R", "Rd", "h", "hd", "K", "w"))
    with given(rr > 0):
        rdd = -k / rr**2 + h**2 / rr**3 + w
        f_dot = 2 * rd * rdd + 2 * h * hd / rr**2 - 2 * h**2 * rd / rr**3 + 2 * k * rd / rr**2
        return show(f_dot == 2 * rd * w + 2 * h * hd / rr**2)


# ==================================================== 2. the integral and its sign


@theorem
def the_energy_integral_telescopes_to_the_limit_value():
    """I(x) = F(0) + int_0^inf F' = F(0) + (F(inf) - F(0)) = F(inf).  On the critical
    shot F(inf) = vinf^2, since R' -> vinf, h/R -> 0, K/R -> 0.  So I = vinf^2."""
    f0, finf, vinf = unknown("F0"), unknown("Finf"), unknown("vinf")
    with given(finf == vinf**2):
        return show(f0 + (finf - f0) == vinf**2)


@theorem
def the_energy_integral_is_a_nonnegative_square():
    """vinf >= 0, so I = vinf^2 >= 0.  Equality is a minimum of a nonnegative quantity,
    never a sign change: that is why no open test can reach it."""
    vinf = unknown("vinf")
    with given(vinf >= 0):
        return show(vinf * vinf >= 0)


@theorem
def a_nonzero_escape_speed_gives_a_positive_integral():
    """tau = infinity alone is not equality.  A Delta > 0 orbit has tau = infinity and
    I = vinf^2 > 0.  So the conjunction (tau = infinity AND I = 0) is needed in (C2)."""
    vinf = Frac(1, 2)
    must(vinf > 0)
    must(vinf * vinf > 0)
    must(Frac(0) * Frac(0) == 0)
    return True


# ==================================================== 3. the tail integral and its constant


@theorem
def the_tail_integrand_integrates_to_the_three_halves_power_bound():
    """|F'| <= 2 sqrt(3K) C_W R^-9/2; dt = dR/R', 1/R' <= sqrt(2R/(3K)); the product has
    exponent -9/2 + 1/2 = -4, whose integral is -4 + 1 = -3.  Constant:
    2 sqrt(3K) C_W sqrt(2/(3K)) (1/3) = (2 sqrt2/3) C_W = 32 sqrt2 K a^2, C_W = 48 K a^2."""
    e = Frac(-9, 2) + Frac(1, 2)
    must(e == -4)
    must(e + 1 == -3)
    must(Frac(3) * Frac(2, 3) == 2)
    must(Frac(2, 3) * 48 == 32)
    return True


@theorem
def the_radius_time_law_gives_the_two_thirds_exponent():
    """R^(3/2) = A0 t with A0^2 = 9K/2, so R ~ t^(2/3) and R^-3 ~ t^-2.  The read-out
    F = O(R^-3) is then O(t^-2), matching the tail exponent -3 in R."""
    must(Frac(3, 2) * Frac(2, 3) == 1)
    must(Frac(2, 3) * 3 == 2)
    must(Frac(3, 2) ** 2 * 2 == Frac(9, 2))
    return True


# ==================================================== 4. the C^1 read-out exponents


@theorem
def the_first_variation_of_the_read_out_is_dominated_by_its_initial_value():
    """dF/dv at time 0 is 2v >= 2/sqrt(S) ~ t0^(-1/3).  The corrections (dR'|W|,
    |V| R^-5 dR, |V| R^-4 dtheta) have exponent t0^(-5/3) < t0^(-1/3).  So dF(T)/dv
    is bounded below by S^(-1/2), uniformly in T."""
    main = Frac(-1, 3)
    corrections = [Frac(-5, 3), Frac(-5, 3), Frac(-5, 3)]
    for c in corrections:
        must(c < main)
    return True


@theorem
def the_shooting_roots_are_cauchy_in_c1():
    """|v_T - v*| <= C S^(1/2) R(T)^-3 ~ T^-2.  |dv_T'/dd - dv_T/dd| <= C(T^-1 + T^-2 log T):
    the tail of the first-variation integrals (exponent -2 + 1 = -1) plus |v_T - v_T'|
    times sup |d2 F(T)| (exponent -2 + 1 = -1).  Both tend to 0, so the derivatives are
    uniformly Cauchy and the limit v* is C^1."""
    root_gap = Frac(-2)
    tail = Frac(-2) + 1
    must(root_gap < 0)
    must(tail == -1)
    must(tail < 0)
    return True


# ==================================================== 5. Theorem K: the C^k ceiling


@theorem
def the_read_out_ceiling_is_exactly_c_two():
    """Theorem K (new).  To read C^k of v* off the shooting roots, the (k+1)-st data-variation
    of the finite-time read-out F(T) has to be o(T^2).  The phase-to-the-(k+1) term of the
    averaged field drives tau^(-3 + k + 1) = tau^(k-2); its integral over [0, T] is T^(k-1).
    So the phase contribution is o(T^2) exactly for k-1 < 2.  Hence the ledger passes for
    k = 1 and k = 2, and provably fails from k = 3: the read-out route cannot reach
    real-analyticity.  The test is necessary only, so this is a ceiling on the route, not a
    proof of C^2.  This is the exact method ceiling behind the sorry AN (r16)."""
    for k in (1, 2, 3, 4):
        integrand = Frac(-3) + k + 1  # tau^(k-2)
        integral = integrand + 1  # T^(k-1)
        if k <= 2:
            must(integral < 2)  # o(T^2): the route closes
        else:
            must(not (integral < 2))  # o(T^2): the route fails
    return True


# ==================================================== 6. Theorem S: the L-criterion


@theorem
def opposite_signs_in_the_return_defect_force_a_parabolic_return():
    """Theorem S(ii), finite model.  The return defect v |-> Delta(P(x_v)) is continuous on the
    speed interval (a continuous image of a connected set is connected).  If two speeds carry
    defects of opposite strict sign, a speed between them carries defect 0: its return state is
    in Sigma, so P^-1(Sigma) accumulates at x*.  Purely on the sign change; no size is used."""
    lo, hi = Frac(-1), Frac(1)
    defect = {lo: Frac(-1, 4), Frac(0): Frac(0), hi: Frac(1, 4)}
    must(defect[lo] < 0)
    must(defect[hi] > 0)
    a, b = defect[lo], defect[hi]
    hit = (-a) / (b - a) * (hi - lo) + lo  # the linear model's zero of the defect
    must(hit == 0)
    must(lo < hit < hi)
    return True


@theorem
def a_single_signed_return_defect_has_no_parabolic_return_near_the_threshold():
    """Theorem S(iv), finite model.  If the return defect keeps one strict sign on the whole
    speed interval -- equivalently Delta o Pi keeps one strict sign on the limit set L -- then it
    attains no zero there.  GL fails near x* by this route: no P^-1(Sigma) lies just below x*."""
    values = [Frac(1, 10), Frac(1, 5), Frac(1, 3)]
    must(all(v > 0 for v in values))
    must(min(values) > 0)
    zero = Frac(0)
    must(not (min(values) <= zero <= max(values)))
    return True


@theorem
def a_one_sided_touch_at_an_extremum_is_the_only_undetermined_case():
    """Theorem S(iv).  The gap between necessity (0 in Delta o Pi(L)) and sufficiency (opposite
    signs on L) is exactly a one-sided touch: the minimum is 0 with no negative value, so the
    curve may approach 0 and miss it.  Neither sign test decides this case, and no size test can:
    it is the sharp residue of r88."""
    values = [Frac(0), Frac(1, 4), Frac(1, 2)]
    must(min(values) == 0)  # 0 is attained on L (necessity holds)
    must(not (min(values) < 0))  # but no strict negative value (SIGN fails)
    must(max(values) > 0)
    return True


@theorem
def the_limit_values_of_the_return_defect_are_the_values_on_the_limit_set():
    """Theorem S(i), finite model.  Every z in L is a limit of crossing states, and Delta o Pi is
    continuous near L, so the defect at the crossings converges to the defect at z; conversely a
    limit value of the crossings is Delta o Pi at a limit point.  So the limit values of the
    return defect are exactly Delta o Pi(L).  This is what makes SIGN on L the right object."""
    lipschitz = Frac(1)  # |Delta o Pi| is Lipschitz near L, constant 1
    at_z = Frac(5, 2)  # Delta o Pi (z)
    for n in (2, 4, 8):  # crossings at distance 1/n from z
        at_crossing = at_z + lipschitz / n
        must(abs(at_crossing - at_z) <= lipschitz / n)
    return True


# ==================================================== 7. the crossing-maximum bookkeeping


@theorem
def a_zero_of_the_crossing_maximum_is_the_last_crossing():
    """Prop. G_k(3) of the IVT leaf: the maximum of a finite set of crossing Deltas is
    attained, and an entry with Delta = 0 is the last crossing (after it the orbit
    leaves).  Finite bookkeeping, exact."""
    entries = [Frac(-3), Frac(1, 2), Frac(-1), Frac(0)]
    must(max(entries) == Frac(1, 2))
    must(max(entries) > 0)
    zeros = [Frac(-2), Frac(0), Frac(-1)]
    must(max(zeros) == 0)
    must(not (max(zeros) > 0))
    return True


# ==================================================== 8. the two open leaves


@theorem
def the_critical_speed_is_real_analytic_in_all_data():
    """Sublemma AN (r16).  Not shown and not refuted.  Theorem K fixes the ceiling of the
    structural route at C^2; analyticity needs an independent input (BFM's parabolic
    invariant-manifold theorem, proof unread in c3-p2-s3-l1), so it is not reachable here."""
    return sorry("real-analyticity of v* in all data, or a counterexample (AN, r16)")


@theorem
def a_returning_crossing_can_later_escape_parabolically():
    """Sublemma GL (r17) in the sharpened form of Theorem S.  GL holds near x* exactly when the
    return defect attains 0, which follows from opposite strict signs of Delta o Pi on the
    connected limit set L (Theorem S(ii)) and is implied by it (Theorem S(iii)).  Whether the
    signs are opposite on L -- SIGN -- is not decided: it is a datum of the passage kick, which
    H16 does not constrain.  The finite-check version is SIGN on the whole arrival set Lambda."""
    return sorry("existence (or not) of a later preimage of Sigma (GL, r17; residue SIGN on L)")
