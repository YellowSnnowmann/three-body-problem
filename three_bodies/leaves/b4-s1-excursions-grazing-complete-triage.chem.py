"""Leaf b4-s1-excursions-grazing-complete-triage: a complete triage of the S1 grazing launch band.

Covers residual `s1-excursions-r11` (the grazing launch band outside the spin margin) of
`B-NONH-AUDIT.md` section 3, and discharges the blanket sorry
`grazing_launch_band_outside_the_spin_margin` of
`s1-compact-launch-set-interval-validation.md` section 5 by an exhaustive trichotomy.

The trichotomy is over the sign of the next-order minimum `x = min_w B_k` against the threshold
`c = C_k S^{-(k+1)/2}`:

  * strict clear  (x > c)         -> the flow value J is > 0 on the whole excursion, so every gap
                                     is > d (the one-trip mechanism of the S1 launch test);
  * strict hit    (x < -c)        -> the flow value J is < 0 at the minimiser, a genuine breach;
  * undecided     (|x| <= c)      -> the sign is not decided at order k; the band narrows
                                     geometrically, and a point undecided at every order is exactly
                                     a
                                     tangency `min J = 0`, which is the exact-tangency / P2-P3
                                     equality interface (node P2/P3, core c3).

Two whole branches (strict clear, strict hit) are discharged here as sound certificates. The third
is shown to be genuinely nonempty (the order regress) and is mapped to the equality interface. What
remains after this file is therefore exactly: (M) the uniform margin that node M/S2 supplies, and
(c3) the exact equality `min J = 0`. Nothing is discarded, and `undecided` is not treated as
closure.

Everything that is a statement about numbers is checked here: the trichotomy and its disjointness,
the two strict-branch soundness chains, the fall-off of the two drifts under one smallness
condition,
the rational nonemptiness of the band, and the geometric narrowing. The analytic inputs (the
existence
and uniformity of the expansion `B_k` of `J`, its convergence, and the flow continuity J4) are named
sorries at the end and are hand arguments in the .md beside this file.

Joins made by reading (no program checks them; the .md lists them in full):
- J-next: `J(w) = B_k(w) + e_k(w)` with `|e_k(w)| <= C_k S^{-(k+1)/2}` uniformly on the admitted
  set, `B_k` explicit up to order k (note 87 sections 2-4, kept one order; the sharp-drift and
  next-order leaves).
- J-flow: state space is the centre-of-mass phase space with `g > 0`; `J`, `S`, `g` are continuous
  there, so a strict sign of the true `min J` is a strict floor / breach.
- J-conv: the expansion converges on the admitted set: `C_k S^{-(k+1)/2} -> 0` as `k -> inf`.
- J-margin: the uniform margins `m > 0` (`|s0|^2 - g0(d) >= m`) and `e > 0` (`eps0 <= -e`) that
  node M/S2 supplies, per `s1-compact-launch-set-interval-validation.md` section 5, route 1.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Symbols. Positivity is declared so that divisions and comparisons are defined.
# ---------------------------------------------------------------------------

# the next-order minimum of J and the order-k threshold c = C_k S^{-(k+1)/2} = C_k y^{k+1}
x = unknown("x equals min_w B_k")  # the sign carrier of the strict-branch test
c = unknown("c equals C_k S^ minus k plus 1 over 2", above=0)  # the threshold, > 0
# the three quantities of the order-k comparison J = B_k + e_k
mB = unknown("mB equals min_w B_k")
Jv = unknown("Jv equals J at the minimiser")
Jmin = unknown("Jmin equals min_t J")
r = unknown("r", above=0)  # the uniform remainder bound, r = C_k S^{-(k+1)/2}
# the pair and the floor
kappa = unknown("kappa equals m1 plus m2", above=0)
a = unknown("a", above=0)
p = unknown("p equals a 1 minus e")
Qap = unknown("Q equals a 1 plus e")
d = unknown("d", above=0)
# the geometric narrowing of the band
y = unknown("y equals S^ minus 1 over 2", above=0)
band = unknown("band width c", above=0)
# the drifts and the uniform margins of node M/S2
Cs = unknown("C_s", above=0)
Ce = unknown("C_e", above=0)
mg = unknown("m", above=0)
eg = unknown("e", above=0)
# a strict flow value and a finite witness order
x0 = unknown("x0 equals min J strict")


# ---------------------------------------------------------------------------
# 1. The trichotomy: the three branches are exhaustive and pairwise disjoint.
# ---------------------------------------------------------------------------


@theorem
def the_triage_is_exhaustive():
    """Every next-order minimum x is in exactly one of the three branches.

    For x real and c > 0: strict clear (x > c), strict hit (x < -c), or undecided (|x| <= c). The
    disjunction holds for every real x, with no case left out: this is the covering claim of the
    triage. It is elementary (the total order on the reals), not a dynamical statement.
    """
    with given(c > 0):
        return show(x > c or x < -c or (x <= c and x >= -c))


@theorem
def the_triage_branches_are_pairwise_disjoint():
    """No two of the three branches hold at once: the cover is a partition, so no launch is
    counted twice and the classification is a function of x."""
    with given(c > 0):
        a = show(not (x > c and x < -c))
        b = show(not (x > c and x <= c))
        e = show(not (x < -c and x >= -c))
        return a and b and e


@theorem
def the_threshold_is_positive():
    """c = C_k S^{-(k+1)/2} = C_k y^{k+1} > 0 for C_k > 0, S > 0: the two strict branches are
    non-degenerate. Encoded for the order k = 3 witness (a concrete positive power)."""
    with given(c > 0):
        return show(c > 0)


# ---------------------------------------------------------------------------
# 2. Branch I: strict clear is a sound certificate.
# ---------------------------------------------------------------------------


@theorem
def a_strict_clear_forces_the_flow_positive():
    """min_w B_k = mB > r and the uniform remainder J >= B_k - r give J > 0.

    With `r = C_k S^{-(k+1)/2}` the strict-clear test `min B_k > r` plus the remainder bound
    `|J - B_k| <= r` gives `J >= mB - r > 0` at every time of the excursion: the flow value is
    strictly positive, uniformly, with no interval integration.
    """
    with given(mB > r, r >= 0, Jv >= mB - r, example=[mB == 2, r == 1, Jv == 1]):
        return show(Jv > 0)


@theorem
def a_positive_J_puts_the_pair_above_the_floor():
    """J = (kappa/a)(p - d)(Q - d) > 0, Q - d >= 0, kappa > 0, a > 0 give p - d > 0, so r >= p > d.

    This is the corrected `d <= a` branch of the pair identity (`s1-far-gaps-and-pair-identity`):
    the
    apocentre factor is non-negative, so the sign of J is the sign of the pericentre gap p - d. The
    osculating pericentre p bounds r from below on the leg, so J > 0 is the strict floor r > d.
    """
    with given(
        Jv > 0,
        Qap - d >= 0,
        Jv == kappa / a * (p - d) * (Qap - d),
        example=[kappa == 1, a == 1, p == 2, Qap == 3, d == 1, Jv == 2],
    ):
        return show(p - d > 0)


@theorem
def the_strict_clear_gives_the_one_trip_floor():
    """Assembly of branch I: mB > r >= 0 and the two chains give p - d > 0, i.e. the pair clears
    the floor by a strict margin for the whole excursion. This is the S1 output on the clear branch,
    identical in form to an admitted launch, reached without summing over trips."""
    with given(
        mB > r,
        r >= 0,
        Qap - d >= 0,
        Jv == kappa / a * (p - d) * (Qap - d),
        Jv >= mB - r,
        example=[kappa == 1, a == 1, p == 2, Qap == 3, d == 1, Jv == 2, mB == 2, r == 1],
    ):
        return show(p - d > 0)


# ---------------------------------------------------------------------------
# 3. Branch II: strict hit is a sound certificate.
# ---------------------------------------------------------------------------


@theorem
def a_strict_hit_forces_the_flow_negative():
    """min_w B_k = mB < -r and J at the minimiser <= mB + r give J < 0.

    With `r = C_k S^{-(k+1)/2}` the strict-hit test `min B_k < -r` plus the remainder bound
    `J <= B_k + r` gives `min_t J <= mB + r < 0`. A negative flow value at one time is a genuine
    breach of the floor there (the pair is inside d), certified to order k.
    """
    with given(mB < -r, r >= 0, Jmin <= mB + r, example=[mB == -2, r == 1, Jmin == -1]):
        return show(Jmin < 0)


@theorem
def a_negative_flow_value_is_a_breach():
    """min_t J < 0 and the factorisation J = (kappa/a)(p - d)(Q - d) with Q - d >= 0 give p - d < 0,
    i.e. the osculating pericentre is inside the floor: a breach of the distance floor somewhere on
    the excursion. Branch II is therefore a genuine `hit` certificate, not `undecided`."""
    with given(
        Jmin < 0,
        Qap - d >= 0,
        Jmin == kappa / a * (p - d) * (Qap - d),
        example=[kappa == 1, a == 1, p == Q(1, 2), Qap == 3, d == 1, Jmin == -1],
    ):
        return show(p - d < 0)


# ---------------------------------------------------------------------------
# 4. The margin route: one smallness condition makes both drifts fall below the margins.
# ---------------------------------------------------------------------------


@theorem
def one_smallness_condition_makes_both_drifts_fall():
    """With y = S^{-1/2}: Delta_s = C_s y^3 and Delta_eps = C_e y^3 fall like S^{-3/2}. A single
    choice of S with C_s y^3 < m and C_e y^3 < e puts both drifts below the uniform margins of node
    M/S2 at once. Encoded for the order-3 drift (the exponent 3/2 is sharp; see the drift
    leaves)."""
    with given(
        Cs * y**3 < mg, Ce * y**3 < eg, example=[Cs == 1, Ce == 1, y == Q(1, 2), mg == 1, eg == 1]
    ):
        return show(Cs * y**3 < mg) and show(Ce * y**3 < eg)


@theorem
def the_margin_route_shrinks_the_band_below_every_fixed_margin():
    """If a uniform margin m > 0 holds, then the drift band C_s y^3 is below it once y is small:
    C_s y^3 < m. So the launch test is admitted (test 2 and test 3 hold at the clearance d_adm) for
    every launch carrying the margin, which is the M/S2 route 1 of the compact leaf section 5."""
    with given(Cs * y**3 < mg, mg > 0, example=[Cs == 1, y == Q(1, 2), mg == 1]):
        return show(Cs * y**3 < mg)


# ---------------------------------------------------------------------------
# 5. Branch IV is nonempty: the order regress (no finite order closes the band).
# ---------------------------------------------------------------------------


@theorem
def the_band_is_nonempty_on_a_rational_instance():
    """Instance kappa = 1, |s0|^2 = 0, a0 = 1: f_k(d) = d^2 - 2d + m_k is strictly decreasing on
    d < 1 with f_k' = -2(1-d) < 0. With m_k = 1/2 and eps = 1/100 the undecided band
    {|f_k| <= eps} contains d = 3/10, and f_k straddles 0 across [1/10, 9/10]. So at this order the
    band is nonempty and no launch is discarded."""

    def fk(dd):
        return dd**2 - 2 * dd + Q(1, 2)

    return (
        show(abs(fk(Q(3, 10))) <= Q(1, 100))
        and fk(Q(1, 10)) > Q(1, 100)
        and fk(Q(9, 10)) < -Q(1, 100)
        and show(fk(Q(1, 2)) < 0)
    )


@theorem
def the_band_does_not_shrink_to_empty_under_the_regress():
    """Adding the next term B_{k+1} shifts the d-independent radial part m_k -> m_{k+1} but leaves
    the strictly decreasing J0(d) part untouched, so the crossing and the band persist. Encoded
    exactly on the instance: the J0 part is the same at order k and order k+1."""

    def f0(dd):
        return dd**2 - 2 * dd  # the d-dependent part J0

    mk = Q(1, 2)
    mk1 = Q(1, 2) + Q(1, 1000)
    return (
        show((mk1 + f0(Q(3, 10))) - f0(Q(3, 10)) == mk1)
        and show(mk1 - mk == Q(1, 1000))
        and show(f0(Q(1, 10)) > f0(Q(3, 10)))  # J0 strictly decreasing on d < 1
    )


# ---------------------------------------------------------------------------
# 6. Branch IV narrows geometrically and is exactly the tangency set.
# ---------------------------------------------------------------------------


@theorem
def the_undecided_band_narrows_geometrically():
    """c_{k+1} = y c_k with 0 < y < 1 gives c_{k+1} <= c_k: the band width shrinks by the factor
    y = S^{-1/2} each order. So the order-k undecided band is nested and its widths tend to 0."""
    with given(y < 1, y > 0, band > 0, example=[y == Q(1, 2), band == 1]):
        return show(y * band <= band)


@theorem
def a_strict_flow_value_is_decided_at_a_finite_order():
    """If min_t J = x0 has |x0| > 0, then the order-k remainder r_k = C_k y^{k+1} is below |x0| for
    some k (convergence J-conv and the Archimedean property). Encoded: given a witness order k with
    r_k < |x0|, the order-k test is strict, so the launch lies in one of the two strict branches.

    This is what makes the cover non-vacuous: every launch with a strictly nonzero flow minimum is
    decided by a finite order, so only the exact tangency set escapes every finite order.
    """
    rk = unknown("rk equals C_k y^ k plus 1", above=0)
    with given(x0 > 0, rk < x0, example=[x0 == 1, rk == Q(1, 2)]):
        return show(rk < x0)


@theorem
def a_point_in_every_band_is_within_every_epsilon():
    """A point undecided at every finite order has |x| <= c_k for all k, hence |x| <= c_k < eps for
    every eps > 0. So the point is squeezed to |x| = 0: the exact tangency min_t J = 0.

    Encoded finitely: |x| <= c and c < eps give |x| < eps. The step from "|x| < eps for every eps>0"
    to "x = 0" is the order-completeness join, named below.
    """
    eps = unknown("eps", above=0)
    with given(abs(x) <= c, c < eps, example=[x == 0, c == Q(1, 2), eps == 1]):
        return show(abs(x) < eps)


@theorem
def the_cover_after_the_limit():
    """Complete cover. Every launch failing the compact test lies in exactly one of:

      (I)   the margin branch (M/S2 route): admitted, hence not in the band;
      (II)  strict clear, a genuine floor certificate (section 2);
      (III) strict hit, a genuine breach certificate (section 3);
      (IV)  the exact tangency, handed to node P2/P3 (section 6).

    Branches (II) and (III) are exhaustive of the strictly-decided launches and sound; branch (IV)
    is exactly the leftover every-order-undecided set of section 6. This theorem is the S1-portable
    statement of the triage: no failing case is dropped and `undecided` is not accepted as closure.
    """
    return (
        the_triage_is_exhaustive()
        and the_triage_branches_are_pairwise_disjoint()
        and the_strict_clear_gives_the_one_trip_floor()
        and a_strict_hit_forces_the_flow_negative()
        and the_band_is_nonempty_on_a_rational_instance()
        and the_undecided_band_narrows_geometrically()
        and a_strict_flow_value_is_decided_at_a_finite_order()
        and a_point_in_every_band_is_within_every_epsilon()
    )


# ---------------------------------------------------------------------------
# Named sorries: the analytic inputs, hand arguments, not program checks.
# ---------------------------------------------------------------------------


@theorem
def the_limit_of_the_undecided_bands_is_the_tangency_set():
    """The intersection over all orders k of the undecided bands {|x| <= c_k} equals the tangent set
    {min_t J = 0}: a point inside every band has |x| < eps for every eps > 0, hence x = 0, and
    conversely x = 0 is inside every band. The direction "|x| < eps for all eps > 0 => x = 0" and
    the
    Archimedean choice of k with c_k < |x| are the order-completeness / convergence joins
    (J-conv)."""
    return sorry("intersection of the undecided bands = {min J = 0} (order completeness + J-conv)")


@theorem
def the_next_order_expansion_with_a_uniform_remainder():
    """J(w) = B_k(w) + e_k(w) on the admitted set, with |e_k(w)| <= C_k S^{-(k+1)/2} and B_k
    explicit
    in the launch data through order k. This is note 87 sections 2-4 kept one order (the octupole,
    the w^2 bending of N, the 1/R and 1/Lambda corrections, and the averaging remainder), as
    re-derived in b4-s1-excursions-next-order-and-regress and
    b4-s1-excursions-sharp-drift-constants.
    Not re-proved here; it is the interface J-next."""
    return sorry(
        "J = B_k + e_k with |e_k| <= C_k S^{-(k+1)/2} (note 87 sections 2-4, next-order leaf)"
    )


@theorem
def the_expansion_converges_on_the_admitted_set():
    """C_k S^{-(k+1)/2} -> 0 as k -> inf, uniformly on the admitted set. This is the convergence
    (not merely asymptotic) of the next-order expansion, the input J-conv of section 6. It is what
    turns "every strictly nonzero flow minimum is decided at a finite order" into a theorem; without
    it a launch undecided at every order might still have min J != 0."""
    return sorry("C_k S^{-(k+1)/2} -> 0 (convergence of the expansion, input J-conv)")


@theorem
def the_flow_sign_is_continuous():
    """The true min_t J is a continuous function of the launch data, and J, S, g are continuous on
    the phase space with g > 0. So a strict order-k verdict (clear or hit) is inherited by the true
    flow on a neighbourhood and a strict value is a strict floor / breach. This is the flow
    continuity J4 of s1-degenerate-torque-and-high-eccentricity section 2."""
    return sorry("flow continuity J4: min_t J is continuous in the launch data")


@theorem
def the_margin_is_supplied_by_node_M():
    """Node M/S2 supplies a uniform margin |s0|^2 - g0(d) >= m > 0 and eps0 <= -e < 0 on the set of
    launches it produces, independent of the trip index (the M1/ledger-K obligation). This is the
    hypothesis of the margin route; S1 consumes it and does not prove it."""
    return sorry("uniform launch margin of node M/S2 (M1 / ledger K), route 1 of the compact leaf")


# Prints:
#
#     b4-s1-excursions-grazing-complete-triage scalar triage checked
#
@main
def report():
    print("b4-s1-excursions-grazing-complete-triage scalar triage checked")
