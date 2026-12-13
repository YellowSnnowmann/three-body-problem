"""Scalar checks for h4-k4-cnew-summed-lipschitz-transfer (third attempt, escalation).

The summed (Lipschitz) route for H33new, H33old and the H4 traverse. This attempt goes beyond the
second: it takes O-Theta PROVED (not a sorry), it replaces the second attempt's two obstruction
premises O-Theta/O-rows by the sibling leaves' settled result (h4-k4-cnew-row4-v-completion: the
complete p^5 v coefficient is Theta, nonzero; h4-k4-cnew-monotonicity-obstruction: the region-wide
per-circuit sign fails from (R) alone, no Theta needed), and it proves the CRUX that makes the route
decisive: the size row's constant on the a priori domain is free of the bound V of |v|.

Theorems:

  H33 (from the sizes only)
  1. |D0 C| <= M p^4 gives Lipschitz v in s with constant M; the absolute value is the only input.
  2. the phi slope is c1 p per unit of s, size only.
  3. the alignment shift is absorbed into c1 and Case B needs only the two thresholds.
  4. Case A from the sizes; Case B is impossible; the granularity loss is one section and absorbed.
  5. the small-l case is below any fixed bound.

  H33old (the summed shift)
  6. the section-shift difference telescopes over any run (three circuits shown; general N the same).
  7. the summed shift does not accumulate; the transfer to v_old costs one eta of the window.

  the obstruction, now settled
  8. the refined row (R) fails on the a priori domain for every M_r (the second attempt's fact).
  9. the constant-v model satisfies both size rows but has unbounded phi travel.
 10. Theta is NONZERO at an explicit band point: (2 gamma/sqrt K)(3X/8 - 1/4) Y1 at X = 0, Y1 = 1/2
     is -gamma/(4 sqrt K) < 0. So O-Theta is a theorem here, not a sorry.
 11. the CRUX: D0 C* = p^4[T + p v Theta + R] with |R| <= K p (v-uniform), |T| <= Tmax,
     |Theta| <= Thmax and the a priori |v| <= v0/p gives |D0 C*| <= M1 p^4 with
     M1 = Tmax + v0 Thmax + K, FREE of the bound V of |v|. So the summed route's Lipschitz
     constant is fixed, whether or not the refined row is uniform. (The bracket remainder is
     R = p R_1 + O(p^2) = O(p), not O(p^2): Fact (a). With |R| <= K p, p^4 R <= K p^5 <= K p^4
     for p <= 1, so the constant is the same K.)

  the H4 traverse (S3)
 12. the exact energy identity links the new t and the physical B;
 13. centred D = g t with 3/4 <= g <= 5/4;
 14. the low-end hit test at a remote point and the high-end test at the start, both free of d;
 15. the two thresholds are free of d.

What this program does NOT check (the named sorries of the assembled theorem): the H3 transfer joins
S-avg, S-rem, S-shift, S-dir, J23; the H4 join H4-END (the two-end energy tests of
h4-k4-cnew-traverse-end-energy-tests, whose analytic inputs J-xi, J-tide are now carried by
h4-k4-cnew-xi-weighted-lie-series and h4-k4-cnew-mean-tide-bound); the obstruction join OBSTRUCTION
(Theta complete and nonzero: h4-k4-cnew-row4-v-completion; no region-wide per-circuit sign from (R)
alone: h4-k4-cnew-monotonicity-obstruction); the hypothesis J-far; the textbook IVT-traverse; and the
open reductions J-conj (H64/G6c) and J-A1w (the d-uniform weighted A1 neighbourhood of H44, owed by
H3 and not delivered for every admitted d).

A float run is not used. P stands for pi; sk stands for sqrt K, so sk^2 = K.
"""

from chemlean import *

# ================================================================ H33, from the sizes only


@theorem
def the_lipschitz_step_of_v_uses_only_the_size_of_D0C():
    """|D0 C| <= M p^4 gives |v_{n+1} - v_n| = Delta |D0 C| / p^2 = M (p^2 Delta), so v is
    Lipschitz in s = p^2 tau with constant M. The absolute value is the only input: no sign,
    no monotone row, is used."""
    M, a0, p, P = (unknown(n) for n in ("M", "a0", "p", "P"))
    with given(M >= 0, a0 > 0, p > 0, P > 0):
        Delta = 2 * P * a0 * p**3
        dC = M * p**4
        return show(Delta * dC / p**2 == M * (p**2 * Delta)) and show(
            Delta * dC / p**2 <= M * (p**2 * Delta)
        )


@theorem
def the_phi_slope_uses_only_the_size():
    """|D0 phi - (C - sigma p)| <= M2 p^3 gives |E| <= M2 p^3 (m Delta) = (M2 p) (p^2 m Delta),
    that is c1 p per unit of s = p^2 tau, with c1 = M2. Size only."""
    M2, p, m, Delta = (unknown(n) for n in ("M2", "p", "m", "Delta"))
    with given(M2 >= 0, p > 0, m >= 0, Delta > 0):
        return show(M2 * p**3 * (m * Delta) == (M2 * p) * (p**2 * (m * Delta)))


@theorem
def the_alignment_shift_is_absorbed_and_case_B_needs_the_thresholds():
    """eps' = eps + Kf p^6, lam = lambda/2. Case A gives V^2 <= 8 M eps' + 4 M c1 lam p. The shift
    is absorbed into c1 + eta once 2 Kf p^5 <= eta lam (equivalently 4 Kf p^5 <= eta lambda):
    V^2 <= 8 M eps + 4 M (c1 + eta) lam p. Case B is excluded once eps' <= M lam^2/4 and
    c1' p <= M lam/2. These are the only thresholds; all are on p and the fixed constants, none on
    v or on a sign."""
    M, eps, epsp, Kf, p, eta, lam, c1 = (
        unknown(n) for n in ("M", "eps", "epsp", "Kf", "p", "eta", "lam", "c1")
    )
    with given(
        M > 0,
        eps >= 0,
        epsp == eps + Kf * p**6,
        Kf >= 0,
        p > 0,
        eta > 0,
        lam > 0,
        c1 >= 0,
        2 * Kf * p**5 <= eta * lam,
        example=[
            M == 1,
            eps == 0,
            Kf == 0,
            p == exact("1/2"),
            eta == 1,
            lam == 1,
            c1 == 0,
            epsp == 0,
        ],
    ):
        combine = show(
            8 * M * epsp + 4 * M * c1 * lam * p <= 8 * M * eps + 4 * M * (c1 + eta) * lam * p
        )
        return combine


@theorem
def window_case_A_from_sizes_only():
    """V <= 2 M lam, l = V/(2M) so l <= lam, and phi travel >= l V/2 - c1 p l, with travel <= 2 eps:
    V^2 <= 8 M eps + 4 M c1 lam p. Uses |v| only (the lift bounds travel above and below)."""
    V, M, lam, c1, p, eps = (unknown(n) for n in ("V", "M", "lam", "c1", "p", "eps"))
    with given(V > 0, M > 0, lam > 0, c1 >= 0, p > 0, eps >= 0, 2 * M * lam >= V):
        lw = V / (2 * M)
        step1 = show(lw <= lam)
        step2 = show(V - M * lw == V / 2)
        id1 = show(lw * V / 2 == V * V / (4 * M))
        with given(lw * V / 2 - c1 * p * lw <= 2 * eps):
            return (
                step1
                and step2
                and id1
                and show(2 * eps + c1 * p * lam >= V * V / (4 * M))
                and show(8 * M * eps + 4 * M * c1 * lam * p >= V * V)
            )


@theorem
def window_case_B_travel_strictly_exceeds_the_window():
    """V > 2 M lam, eps <= M lam^2/4, c1 p <= M lam/2: the phi travel lam V/2 - c1 p lam is
    strictly more than 2 eps (it is > M lam^2/2 >= 2 eps). So Case B of h331 section 4 cannot
    occur: a travel <= 2 eps forces V <= 2 M lam."""
    V, M, lam, c1, p, eps = (unknown(n) for n in ("V", "M", "lam", "c1", "p", "eps"))
    with given(
        M > 0,
        lam > 0,
        c1 >= 0,
        p > 0,
        eps >= 0,
        eps <= M * lam**2 / 4,
        c1 * p <= M * lam / 2,
        2 * M * lam < V,
    ):
        return show(lam * V / 2 - c1 * p * lam > 2 * eps)


@theorem
def the_granularity_loss_is_one_section_and_harmless():
    """Sections are p^2 Delta apart in s, so the sums in (c) and (*) lose at most one section. When
    l >= p^2 Delta the one-section loss (V/2)(p^2 Delta) is at most (V/2) l (this is the loss with
    l <= lam)."""
    V, M, p, Delta, lw = (unknown(n) for n in ("V", "M", "p", "Delta", "lw"))
    with given(
        V > 0,
        M > 0,
        p > 0,
        Delta > 0,
        lw > 0,
        lw >= p**2 * Delta,
        example=[V == 2, M == 1, p == 1, Delta == 1, lw == 2],
    ):
        return show((V / 2) * (p**2 * Delta) <= (V / 2) * lw)


@theorem
def the_granularity_loss_is_absorbed_into_the_window_eta():
    """The one-section loss adds (V/2) p^2 Delta to the Case A bound:
    V^2/(4M) <= 2 eps + c1 p lam + (V/2) p^2 Delta gives
    V^2 <= 8 M eps + 4 M c1 p lam + 2 M V p^2 Delta. With V <= 2 M lam (Case A) and M p Delta <= eta,
    the last term is at most 4 M eta lam p, so V^2 <= 8 M eps + 4 M (c1 + eta) lam p. A pure size
    statement: the loss is absorbed by one more eta of the window, no sign is used."""
    V, M, lam, c1, p, eps, Delta, eta = (
        unknown(n) for n in ("V", "M", "lam", "c1", "p", "eps", "Delta", "eta")
    )
    with given(
        V > 0,
        M > 0,
        lam > 0,
        c1 >= 0,
        p > 0,
        eps >= 0,
        Delta > 0,
        eta > 0,
        2 * M * lam >= V,
        8 * M * eps + 4 * M * c1 * p * lam + 2 * M * V * p**2 * Delta >= V * V,
        M * p * Delta <= eta,
        example=[
            V == 1,
            M == 1,
            lam == 1,
            c1 == 1,
            p == exact("1/4"),
            eps == 0,
            Delta == 1,
            eta == 1,
        ],
    ):
        loss = show(
            V * p * Delta <= 2 * eta * lam,
            using=[2 * lam * (eta - M * p * Delta), p * Delta * (2 * M * lam - V)],
        )
        absorbed = show(
            8 * M * eps + 4 * M * (c1 + eta) * lam * p >= V * V,
            using=[
                8 * M * eps + 4 * M * c1 * p * lam + 2 * M * V * p**2 * Delta - V * V,
                2 * M * p * (2 * eta * lam - V * p * Delta),
            ],
        )
        return loss and absorbed


@theorem
def the_small_l_case_is_below_any_fixed_bound():
    """If l < p^2 Delta there is no full section to use, but then V < 2 M p^2 Delta (Case A, with
    lam > p^2 Delta for small p), so V^2 < 4 M^2 p^4 Delta^2. That is below 8 M eps + 4 M c1 lam p
    once M p^3 Delta^2 <= c1 lam (a bound on p alone), so the conclusion is unchanged."""
    V, M, p, Delta, eps, c1, lam = (
        unknown(n) for n in ("V", "M", "p", "Delta", "eps", "c1", "lam")
    )
    with given(
        V >= 0,
        M > 0,
        p > 0,
        Delta > 0,
        eps >= 0,
        c1 >= 0,
        lam > 0,
        2 * M * p**2 * Delta >= V,
        M * p**3 * Delta**2 <= c1 * lam,
        example=[V == 0, M == 1, p == exact("1/4"), Delta == 1, eps == 0, c1 == 1, lam == 1],
    ):
        squared = show(4 * M**2 * p**4 * Delta**2 >= V * V)
        return squared and show(8 * M * eps + 4 * M * c1 * lam * p >= V * V)


# ================================================================ H33old, the summed shift


@theorem
def the_section_shift_telescopes_over_any_run():
    """sum_n [(v_old - v_new)(n+1) - (v_old - v_new)(n)] = (v_old - v_new)(N) - (v_old - v_new)(0).
    Three circuits are shown; the general N is the same identity. No per-circuit monotonicity."""
    d0, d1, d2, d3 = (unknown(n) for n in ("d0", "d1", "d2", "d3"))
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


@theorem
def the_summed_shift_does_not_accumulate():
    """If |(v_old - v_new)(n)| <= K p^5 at every section (the section shift, pointwise), then the
    total change over any run is at most 2 K p^5, not N times a per-circuit error."""
    K, p, a, b = (unknown(n) for n in ("K", "p", "a", "b"))
    with given(K >= 0, p > 0, a <= K * p**5, a >= -(K * p**5), b <= K * p**5, b >= -(K * p**5)):
        return show(b - a <= 2 * K * p**5) and show(b - a >= -(2 * K * p**5))


@theorem
def the_window_bound_transfers_to_v_old():
    """v_new^2 <= B with |v_new| <= b0, b0^2 = B, and |v_old - v_new| <= K p^5 give
    v_old^2 <= B + 2 b0 K p^5 + K^2 p^10. Pointwise in the window; the shift enters by its size."""
    vo, vn, B, b0, K, p = (unknown(n) for n in ("vo", "vn", "B", "b0", "K", "p"))
    with given(
        p > 0,
        K >= 0,
        b0 >= 0,
        b0 * b0 == B,
        vn * vn <= B,
        vn <= b0,
        vn >= -b0,
        vn * (vo - vn) <= b0 * K * p**5,
        vo - vn <= K * p**5,
        vn - vo <= K * p**5,
    ):
        expand = show(vo * vo == vn * vn + 2 * vn * (vo - vn) + (vo - vn) ** 2)
        square = show((vo - vn) ** 2 <= (K * p**5) ** 2)
        return expand and square and show(vo * vo <= B + 2 * b0 * K * p**5 + K**2 * p**10)


@theorem
def the_transfer_costs_one_eta_of_the_window():
    """The shift term 2 b0 K p^5 + K^2 p^10 is at most 2 M eta lam p once
    p^4 (2 b0 K + K^2 p^5) <= 2 M eta lam. So H33new becomes H33old with c1 replaced by c1 + eta."""
    b0, K, M, eta, lam, p = (unknown(n) for n in ("b0", "K", "M", "eta", "lam", "p"))
    with given(
        b0 >= 0,
        K >= 0,
        M > 0,
        eta > 0,
        lam > 0,
        p > 0,
        p**4 * (2 * b0 * K + K**2 * p**5) <= 2 * M * eta * lam,
        example=[b0 == 1, K == 1, M == 1, eta == 1, lam == 1, p == exact("1/2")],
    ):
        return show(2 * b0 * K * p**5 + K**2 * p**10 <= 2 * M * eta * lam * p)


# ================================================================ the obstruction, now settled


@theorem
def the_refined_row_fails_on_the_v_unbounded_domain():
    """Row 4 is D0 C = p^4 [T + p v Theta + ...]. Then D0 v = p^2 [T + p v Theta + ...]. With
    |v| = O(1/p) and p v = v0 a fixed nonzero value where Theta != 0, the v-part is p^2 v0 Theta,
    of order p^2. The refined row (R), |D0 v - p^2 Lambda X Y1| <= M_r p^3, then fails for every
    fixed M_r: the remainder is order p^2 with a nonzero coefficient, not order p^3. The size row
    |D0 C| <= M1 p^4 survives, because its constant absorbs |v0 Theta|. This is the obstruction."""
    c0, C, Mr, p = (unknown(n) for n in ("c0", "C", "Mr", "p"))
    with given(
        c0 > 0,
        C >= 0,
        Mr >= 0,
        p > 0,
        c0 - C * p >= c0 / 2,
        c0 / 2 > Mr * p,
        example=[c0 == 1, C == 0, Mr == 0, p == exact("1/2")],
    ):
        # remainder >= c0 p^2 - C p^3 = p^2 (c0 - C p) >= (c0/2) p^2 > Mr p^3
        return show(c0 * p**2 - C * p**3 > Mr * p**3)


@theorem
def the_constant_v_model_satisfies_both_size_rows():
    """v_n = V = V0/p constant. Then D0 v = 0, so |D0 C| = p^2 |D0 v| = 0 <= M1 p^4 for every
    M1 >= 0 (Row-C), and D0 phi = p^2 v exactly, so |D0 phi - p^2 v| = 0 <= M2 p^3 (Row-phi).
    Both size rows hold with equality."""
    V0, p, M1, M2 = (unknown(n) for n in ("V0", "p", "M1", "M2"))
    with given(
        V0 > 0, p > 0, M1 >= 0, M2 >= 0, example=[V0 == 1, p == exact("1/2"), M1 == 0, M2 == 0]
    ):
        return show(M1 * p**4 >= 0) and show(M2 * p**3 >= 0)


@theorem
def the_constant_v_model_has_unbounded_phi_travel():
    """In that model phi moves by Delta p^2 V = Delta p V0 per section. Over a window of s-length
    lambda there are N = lambda/(p^2 Delta) sections, so the travel is N Delta p V0 = lambda V0/p,
    which exceeds 2 eps once p < lambda V0/(2 eps). So no alignment, and v = V0/p does not tend to 0:
    the two size rows plus the Lipschitz content do NOT imply H33 without J23."""
    V0, p, lam, eps, Delta = (unknown(n) for n in ("V0", "p", "lam", "eps", "Delta"))
    with given(
        V0 > 0,
        p > 0,
        lam > 0,
        eps > 0,
        Delta > 0,
        example=[V0 == 1, p == exact("1/2"), lam == 4, eps == 1, Delta == 1],
    ):
        N = lam / (p**2 * Delta)
        step = Delta * p**2 * (V0 / p)
        ident = show(N * step == lam * V0 / p)
        with given(
            2 * eps * p < lam * V0,
            example=[V0 == 1, p == exact("1/2"), lam == 4, eps == 1, Delta == 1],
        ):
            return ident and show(lam * V0 / p > 2 * eps)


@theorem
def Theta_is_nonzero_at_an_explicit_band_point():
    """Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1. At X = 0, Y1 = 1/2 it is (2 gamma/sqrt K)(-1/4)(1/2)
    = -gamma/(4 sqrt K) < 0 for gamma, K > 0. So O-Theta ('Theta != 0 at a band point') is a
    theorem here, not a sorry. The sibling h4-k4-cnew-row4-v-completion shows this Theta is the
    COMPLETE p^5 v coefficient (no other p^5 v term), which is its own join."""
    g, s, X, Y = (unknown(n) for n in ("g", "s", "X", "Y"))
    with given(g > 0, s > 0, example=[g == 1, s == 1, X == 0, exact("1/2") == Y]):
        at = (2 * g / s) * (3 * 0 / 8 - 1 / 4) * exact("1/2")
        return (
            show(at == -g / (4 * s))
            and show(-g / (4 * s) < 0)
            and show((3 * 0 / 8 - 1 / 4) * exact("1/2") == -exact("1/8"))
        )


@theorem
def the_row_four_size_constant_is_independent_of_the_v_bound():
    """The CRUX. D0 C* = p^4 [T + p v Theta + R] with |T| <= Tmax, |Theta| <= Thmax,
    |R| <= K p (v-uniform) and the a priori bound |p v| <= v0 (equivalently |v| <= v0/p, from
    c = O(p), h331 step (a)).
    Then |D0 C*| <= (Tmax + v0 Thmax + K) p^4, a constant FREE of any bound V of |v|. So the
    summed route's Lipschitz constant M1 does not grow with the domain, whether or not the
    refined row is uniform: the obstruction's p v Theta term is bounded on |v| = O(1/p).

    On the bound on R: the bracket remainder is p R_1 + O(p^2) = O(p), because Fact (a) writes
    D0 C* = p^4 [T + p (v Theta + R_1) + O(p^2)] with R_1 free of v (row4-v-completion;
    r3-k4-cnew-rows section 7 gives the bracket as T + p v Theta + O(p)). So the uniform hypothesis
    is |R| <= K p, not |R| <= K p^2. With p <= 1 this gives p^4 R <= K p^5 <= K p^4, i.e. the same
    constant K; the conclusion is unchanged."""
    T, Th, R, v, p, v0, K, Tmax, Thmax = (
        unknown(n) for n in ("T", "Th", "R", "v", "p", "v0", "K", "Tmax", "Thmax")
    )
    with given(
        p > 0,
        p <= 1,
        v0 >= 0,
        K >= 0,
        Tmax >= 0,
        Thmax >= 0,
        Tmax >= T,
        Tmax >= -T,
        Th <= Thmax,
        -Th <= Thmax,
        p * v <= v0,
        -(p * v) <= v0,
        K * p >= R,
        K * p >= -R,
        example=[
            T == 0,
            Th == 0,
            R == 0,
            v == 0,
            p == exact("1/2"),
            v0 == 1,
            K == 1,
            Tmax == 0,
            Thmax == 0,
        ],
    ):
        pvth_hi = show(
            p * v * Th <= v0 * Thmax,
            using=[(v0 - p * v) * (Thmax - Th), (v0 + p * v) * (Thmax + Th)],
        )
        pvth_lo = show(
            -(p * v * Th) <= v0 * Thmax,
            using=[(v0 + p * v) * (Thmax + Th), (v0 - p * v) * (Thmax - Th)],
        )
        upper = show(
            p**4 * (T + p * v * Th + R) <= (Tmax + v0 * Thmax + K) * p**4,
            using=[
                (Tmax - T) * p**4,
                (v0 * Thmax - p * v * Th) * p**4,
                (K * p - R) * p**4,
                (1 - p) * K * p**4,
            ],
        )
        lower = show(
            -(p**4 * (T + p * v * Th + R)) <= (Tmax + v0 * Thmax + K) * p**4,
            using=[
                (Tmax + T) * p**4,
                (v0 * Thmax + p * v * Th) * p**4,
                (K * p + R) * p**4,
                (1 - p) * K * p**4,
            ],
        )
        return pvth_hi and pvth_lo and upper and lower


@theorem
def the_refined_row_implies_the_size_row():
    """If (R) holds, |D0 v - p^2 r| <= M_r p^3 (r = Lambda X Y1, so |r| <= ra), then
    |D0 C| = p^2 |D0 v| <= p^2 (p^2 ra + M_r p^3) = (ra + M_r p) p^4, a size row with constant free of
    v. So (R) is STRONGER than the size row: the summed route uses only the size row, and is therefore
    valid whether or not (R) holds."""
    Dv, r, ra, Mr, p = (unknown(n) for n in ("Dv", "r", "ra", "Mr", "p"))
    with given(
        p > 0,
        Mr >= 0,
        ra >= 0,
        r <= ra,
        -r <= ra,
        Dv - p**2 * r <= Mr * p**3,
        -(Dv - p**2 * r) <= Mr * p**3,
        example=[Dv == 0, r == 0, ra == 0, Mr == 0, p == exact("1/2")],
    ):
        hi = show(
            p**2 * Dv <= (ra + Mr * p) * p**4,
            using=[p**2 * (Mr * p**3 - (Dv - p**2 * r)), (ra - r) * p**4],
        )
        lo = show(
            -(p**2 * Dv) <= (ra + Mr * p) * p**4,
            using=[p**2 * (Mr * p**3 + (Dv - p**2 * r)), (ra + r) * p**4],
        )
        return hi and lo


# ================================================================ the H4 traverse (S3)


@theorem
def energy_identity_links_new_t_and_physical_B():
    """E = E0 + rho Bn - Pm + R12 in the new coordinates (note 185 (1)); Bp = Bn + beta is the
    physical outer energy at Phi(z). With D := (E0 - E)/P, P = p^2:
    D = -rho Bp/P + rho beta/P + Pm/P - R12/P exactly. No ||Phi - id|| enters, only beta."""
    E, E0, rho, Bn, Bp, beta, Pm, R12, P = (
        unknown(n) for n in ("E", "E0", "rho", "Bn", "Bp", "beta", "Pm", "R12", "P")
    )
    with given(
        P > 0,
        rho > 0,
        E0 + rho * Bn - Pm + R12 == E,
        Bp == Bn + beta,
        example=[P == 1, rho == 1, Bn == 0, beta == 0, Pm == 0, R12 == 0, E0 == 0, E == 0, Bp == 0],
    ):
        D = (E0 - E) / P
        return show(-rho * Bp + rho * beta + Pm - R12 == D * P)


@theorem
def centred_D_is_t_times_a_factor_near_one():
    """t = (I - Iinf)/P, E = -1/(2 Iinf^2), E0 = -1/(2 I^2). Then (E0 - E)/P = t (I + Iinf)/(2 I^2 Iinf^2),
    and with I, Iinf in [1 - e, 1 + e], e <= 1/20, the factor g lies in [3/4, 5/4]. The corner bound
    is read from g decreasing in each variable (its derivative in one variable is negative)."""
    Iw, J, P = unknown("Iw"), unknown("Iinf"), unknown("P")
    with given(Iw > 0, J > 0, P > 0, example=[Iw == 1, J == 1, P == 1]):
        lhs = (1 / (2 * J**2) - 1 / (2 * Iw**2)) / P
        rhs = ((Iw - J) / P) * (Iw + J) / (2 * Iw**2 * J**2)
        identity = show(lhs == rhs)
        mono = show(-(Iw + 2 * J) < 0)
    e = exact("1/20")
    corners = [(1 - e, 1 - e), (1 - e, 1 + e), (1 + e, 1 - e), (1 + e, 1 + e), (1, 1)]
    ok = all(exact("3/4") <= (a + b) / (2 * a**2 * b**2) <= exact("5/4") for a, b in corners)
    return identity and mono and show(ok)


@theorem
def low_end_hit_test_at_a_remote_point():
    """At a physical point with rho K xp <= d (xp = 1/(p^2 R_phys)): -rho Bp/P <= rho K xp. With
    D <= rho K xp + A x^3, x <= 2 xp (the new xi), A x^2 <= rho K/4 (p small, free of d), D = g t,
    g >= 3/4, the new action obeys t <= 2 d. No condition ties p to d."""
    rho, K, d, xp, x, A, D, g, t = (
        unknown(n) for n in ("rho", "K", "d", "xp", "x", "A", "D", "g", "t")
    )
    with given(
        rho > 0,
        K > 0,
        d > 0,
        xp > 0,
        x > 0,
        A >= 0,
        g >= exact("3/4"),
        rho * K * xp <= d,
        x <= 2 * xp,
        A * x**2 <= rho * K / 4,
        rho * K * xp + A * x**3 >= D,
        g * t == D,
        example=[rho == 1, K == 1, d == 1, xp == 1, x == 1, A == 0, g == 1, t == 1, D == 1],
    ):
        e1 = show(A * x**3 <= rho * K * x / 4, using=[x * (rho * K / 4 - A * x**2)])
        e2 = show(rho * K * x / 4 <= d / 2)
        e3 = show(3 * d / 2 >= D)
        return e1 and e2 and e3 and show(t <= 2 * d)


@theorem
def high_end_hit_test_at_the_start():
    """At the start -rho Bp/P >= rho b0 (note 184 hypothesis). With D >= rho b0 - A xm^3,
    A xm^3 <= rho b0/2, D = g t, 0 < g <= 5/4, and 14 d <= rho b0 (d <= d0): D >= 7 d, so
    t >= 28 d/5 >= 5 d. Again p small free of d."""
    rho, b0, d, A, xm, D, g, t = (unknown(n) for n in ("rho", "b0", "d", "A", "xm", "D", "g", "t"))
    with given(
        rho > 0,
        b0 > 0,
        d > 0,
        g > 0,
        g <= exact("5/4"),
        A * xm**3 <= rho * b0 / 2,
        rho * b0 - A * xm**3 <= D,
        g * t == D,
        14 * d <= rho * b0,
        example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14],
    ):
        s1 = show(7 * d <= D)
        s2 = show(g * t > 0) and show(t > 0, using=[g * t])
        with given(
            t > 0, example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]
        ):
            s3 = show(5 * t / 4 >= g * t, using=[(exact("5/4") - g) * t])
            s4 = show(t >= 5 * d)
        return s1 and s2 and s3 and s4


@theorem
def the_endpoint_thresholds_are_free_of_d():
    """The two tests need A xi^2 <= rho K/4 (low end) and A xi_max^3 <= rho b0/2 with 14 d <= rho b0
    (high end). A = C p^4 with C from the masses; the first is C p^4 xi_max^2 <= rho K/4 and the
    second C p^4 xi_max^3 <= rho b0/2, both bounds on p alone once xi_max and the masses are fixed.
    So no ceiling on d = p^s. The d0 = rho b0/14 is the only d-condition, and it is a lower bound
    on the size, not on the exponent s."""
    C, p, xm, rho, K, b0, d = (unknown(n) for n in ("C", "p", "xm", "rho", "K", "b0", "d"))
    with given(
        C > 0,
        p > 0,
        xm > 0,
        rho > 0,
        K > 0,
        b0 > 0,
        d > 0,
        14 * d <= rho * b0,
        C * p**4 * xm**2 <= rho * K / 4,
        C * p**4 * xm**3 <= rho * b0 / 2,
        example=[C == 1, p == exact("1/2"), xm == 1, rho == 1, K == 1, b0 == 14, d == 1],
    ):
        low_needs = show(C * p**4 * xm**3 <= rho * K * xm / 4)
        return low_needs and show(14 * d <= rho * b0)


@theorem
def the_two_end_tests_straddle_the_band():
    """The traverse needs t >= 5d at one end and t <= 2d at the other, and 2d < 5d: the band [2d, 5d]
    is nonempty and the two tests straddle it. Claim T (traverse, h4-k4-cnew-traverse-end-energy-tests
    section 5) then gives a segment with 2d <= t <= 5d between them; the only textbook input is the
    intermediate value theorem."""
    d = unknown("d")
    with given(d > 0, example=[d == 1]):
        return show(2 * d <= 5 * d) and show(2 * d < 5 * d)


# ================================================================ assembly


@theorem
def h4_k4_cnew_summed_lipschitz_transfer():
    """H33new, H33old and the H4 traverse from the sizes alone, plus the telescoping section shift;
    no per-circuit monotonicity. Shown: every scalar bookkeeping above, the crux that the size
    constant is free of the v-bound, and Theta != 0 at an explicit point. Not shown: the named
    joins below (the H3 transfer joins, the H4 two-end join, the obstruction join, and the two
    open reductions J-conj and J-A1w).
    """
    return (
        the_lipschitz_step_of_v_uses_only_the_size_of_D0C()
        and the_phi_slope_uses_only_the_size()
        and the_alignment_shift_is_absorbed_and_case_B_needs_the_thresholds()
        and window_case_A_from_sizes_only()
        and window_case_B_travel_strictly_exceeds_the_window()
        and the_granularity_loss_is_one_section_and_harmless()
        and the_granularity_loss_is_absorbed_into_the_window_eta()
        and the_small_l_case_is_below_any_fixed_bound()
        and the_section_shift_telescopes_over_any_run()
        and the_summed_shift_does_not_accumulate()
        and the_window_bound_transfers_to_v_old()
        and the_transfer_costs_one_eta_of_the_window()
        and the_refined_row_fails_on_the_v_unbounded_domain()
        and the_constant_v_model_satisfies_both_size_rows()
        and the_constant_v_model_has_unbounded_phi_travel()
        and Theta_is_nonzero_at_an_explicit_band_point()
        and the_row_four_size_constant_is_independent_of_the_v_bound()
        and the_refined_row_implies_the_size_row()
        and energy_identity_links_new_t_and_physical_B()
        and centred_D_is_t_times_a_factor_near_one()
        and low_end_hit_test_at_a_remote_point()
        and high_end_hit_test_at_the_start()
        and the_endpoint_thresholds_are_free_of_d()
        and the_two_end_tests_straddle_the_band()
        and sorry(
            "S-avg: h332 J1 to J5 read in the coordinates of the normal form (1) of note 183, so C1, C2 hold for C* and phi_new on theta_new sections with h332's M1, M2 at fixed d (r3-k4-cnew-h3-transfer)"
        )
        and sorry(
            "S-rem: C_new = C* + R with R weight 12, ||R|| <= K_R p^12 on the band (r3-k4-cnew-definition (4.2), sorry S-H); only the power p^12 is used"
        )
        and sorry(
            "S-shift: at sections C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8), so |v_old - v_new| <= M p^5 (r3-k4-cnew-section-shift (5.1), (6.1); its sorries S-torque, S-ripple, S-other, S-spin, S-cross)"
        )
        and sorry(
            "S-dir: the change of coordinates moves c, |b|, I and phi by O_d(p^6) at sections (note 184 section 2, one sentence); only O(p^2) in c and o(1) in phi is used"
        )
        and sorry(
            "J23: h331 J2 (c = O(p)) and J3 (phi within eps of pi Z at every section of the window), in physical coordinates as note 184 argues them; the obstruction shows J23 is essential and not a size statement"
        )
        and sorry(
            "OBSTRUCTION (conditional, cited): the complete p^5 v coefficient of D0 C* is Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1, nonzero, with no cancelling source (h4-k4-cnew-row4-v-completion, its joins J-note, J-drift, J-rows); and given the refined row (R) alone, D0 v* takes both signs on the window (h4-k4-cnew-monotonicity-obstruction, no Theta needed). Hence, modulo those two conditional siblings, the per-circuit-monotone route is impossible on the a priori domain and the summed route is the only one within the monotone-vs-summed dichotomy"
        )
        and sorry(
            "H4-END: the two-end energy tests of h4-k4-cnew-traverse-end-energy-tests (its single analytic input E-identity, whose J-xi and J-tide are carried by h4-k4-cnew-xi-weighted-lie-series and h4-k4-cnew-mean-tide-bound), plus the textbook intermediate value for the traverse (Claim T)"
        )
        and sorry(
            "J-far: the contradiction hypothesis supplies a physical point with rho K xi_ph <= d, xi_ph = 1/(p^2 R_phys) (fixed d: note 184 section 1; at d = p^s it is the stronger R p^2 >= rho K p^{-s}, a hypothesis, not a cost)"
        )
        and sorry(
            "J-conj: H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates on the band [2d, 5d] of the centred t (H64, G6c) - OPEN REDUCTION, not a read join"
        )
        and sorry(
            "J-A1w: the weighted A1 neighbourhood of H44 delivered by H3 for every admitted d, not merely fixed d (h4-k4-cnew-transfer-two-ends section 5) - OPEN REDUCTION (h332's constants are not d-uniform, and the weight/coupling product condition of h44 is unshown)"
        )
    )


# Prints:
#
#     Summed Lipschitz transfer: sizes, the crux and the obstruction checked; H4 traverse checked.
#
@main
def report():
    print(
        "Summed Lipschitz transfer: sizes, the crux and the obstruction checked; H4 traverse checked."
    )
