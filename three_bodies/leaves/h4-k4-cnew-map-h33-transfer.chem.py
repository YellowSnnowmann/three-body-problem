"""Scalar checks for the section-map H33 transfer (leaf h4-k4-cnew-map-h33-transfer).

Joins by reading (nothing here checks them): the three coarse rates of the
section (first-return) map P for v_P = (C_P - sigma p)/p^2 --
(L) Lipschitz v_P in s = p^2 tau with constant M;
(G) phi-slope D0 phi = C_P - sigma p + O(p^3) with constant c1;
(A) the a priori bound |v_P| <= V0 / p;
-- the section shift |v_old - v_P| <= Kd p^5 at the sections; and the
centered-band placement estimates. This file checks only the elementary
scalar inequalities of the h331 window argument (Lemma A) and of the physical
transfer (Lemma B). It proves no dynamics.

The window argument is stated for an abstract (v, phi) with the three rates;
it is the h331 argument word for word, with the section constants. What makes
it a statement about v_P is only that v_P has the three rates (Lemma T).
"""

from chemlean import *


@theorem
def small_mismatch_keeps_half_its_size_on_the_window():
    """V<=M, ell=V/(2M): a slope-M function from V stays >= V/2 on [0,ell]."""
    V, M = unknown("V"), unknown("M")
    with given(V > 0, M > 0, V <= M):
        ell = V / (2 * M)
        return (
            show(ell <= 1 / 2)
            and show(V - M * ell == V / 2)
            and show(ell * (V / 2) == V * V / (4 * M))
        )


@theorem
def large_mismatch_keeps_half_its_size_on_half_unit_window():
    """V>=M, ell=1/2: V - M/2 >= V/2, and the travel ell*V/2 equals V/4."""
    V, M = unknown("V"), unknown("M")
    with given(V > 0, M > 0, V >= M):
        return show(V - M / 2 >= V / 2) and show(V / 4 > 0)


@theorem
def large_mismatch_is_excluded_when_eps_and_p_are_small():
    """V>=M and travel V/4 - c1 p <= 2 eps force 8 eps + 4 c1 p >= M."""
    V, M, eps, cp = (unknown(n) for n in ("V", "M", "eps", "cp"))
    with given(V >= M, M > 0, eps >= 0, cp >= 0, V / 4 - cp <= 2 * eps):
        return show(8 * eps + 4 * cp >= M)


@theorem
def small_mismatch_is_quadratically_small():
    """V<=M and V^2 - 4 M q <= 8 M eps (travel V^2/(4M) - q <= 2 eps,
    multiplied by 4M) force V^2 <= 8 M eps + 4 M q, q = c1 p."""
    V, M, eps, q = (unknown(n) for n in ("V", "M", "eps", "q"))
    with given(M > 0, V >= 0, eps >= 0, q >= 0, V * V - 4 * M * q <= 8 * M * eps):
        return show(8 * M * eps + 4 * M * q >= V * V)


@theorem
def case_a_general_half_window_lam():
    """Any half window lam>0. V<=2 M lam, ell=V/(2M): ell<=lam, V-M ell=V/2, and
    travel ell V/2 - q lam <= 2 eps (q = c1 p) gives V^2 <= 8 M eps + 4 M q lam."""
    V, M, lam, eps, q = (unknown(n) for n in ("V", "M", "lam", "eps", "q"))
    with given(V > 0, M > 0, lam > 0, eps >= 0, q >= 0, 2 * M * lam >= V):
        ell = V / (2 * M)
        ok = show(ell <= lam) and show(V - M * ell == V / 2)
        with given(ell * V / 2 - q * lam <= 2 * eps):
            return ok and show(8 * M * eps + 4 * M * q * lam >= V * V)


@theorem
def case_b_general_half_window_lam():
    """Any half window lam>0. V>2 M lam, ell=lam: V-M lam>=V/2, and travel
    lam V/2 - q lam <= 2 eps forces M lam^2 < 2 eps + q lam (no division)."""
    V, M, lam, eps, q = (unknown(n) for n in ("V", "M", "lam", "eps", "q"))
    with given(
        M > 0,
        lam > 0,
        eps >= 0,
        q >= 0,
        2 * M * lam < V,
        lam * V / 2 - q * lam <= 2 * eps,
    ):
        return show(V - M * lam >= V / 2) and show(M * lam * lam < 2 * eps + q * lam)


@theorem
def case_b_is_excluded_by_explicit_thresholds():
    """If 4 eps <= M lam^2 and 2 q <= M lam then 4 eps/lam + 2 q < 2 M lam,
    so V > 2 M lam contradicts the case-B travel bound."""
    M, lam, eps, q = (unknown(n) for n in ("M", "lam", "eps", "q"))
    with given(M > 0, lam > 0, eps >= 0, q >= 0, 4 * eps <= M * lam * lam, 2 * q <= M * lam):
        return show(4 * eps + 2 * q * lam <= 2 * M * lam * lam)


@theorem
def the_physical_v_is_within_d_of_the_section_v():
    """If |v_P|<=b0, v_P^2<=B0 and |v_old-v_P|<=d then v_old^2<=B0+2 b0 d+d^2."""
    vP, vold, b0, B0, d = (unknown(n) for n in ("vP", "vold", "b0", "B0", "d"))
    with given(
        b0 >= 0,
        d >= 0,
        vP >= 0,
        vP <= b0,
        vP * vP <= B0,
        vold - vP <= d,
        vP - vold <= d,
    ):
        return show(vold * vold <= B0 + 2 * b0 * d + d * d)


@theorem
def the_p5_shift_is_absorbed_into_the_linear_coefficient():
    """Remainder R = 2 b0 Kd p^5 + (Kd p^5)^2. If b0 <= 2, Kd p^5 <= 1 and
    5 Kd p^5 <= 2 M eta lam p, then R <= 2 M eta lam p."""
    b0, Kd, p, M, eta, lam = (unknown(n) for n in ("b0", "Kd", "p", "M", "eta", "lam"))
    d = Kd * p * p * p * p * p
    with given(
        b0 >= 0,
        Kd >= 0,
        p > 0,
        M > 0,
        eta >= 0,
        lam > 0,
        b0 <= 2,
        d <= 1,
        5 * d <= 2 * M * eta * lam * p,
    ):
        return show(2 * b0 * d + d * d <= 5 * d) and show(5 * d <= 2 * M * eta * lam * p)


@theorem
def the_generic_p4_shift_gives_the_same_form():
    """Same transfer with Kg p^4 in place of Kd p^5 (no sharp ripple)."""
    b0, Kg, p, M, eta, lam = (unknown(n) for n in ("b0", "Kg", "p", "M", "eta", "lam"))
    d = Kg * p * p * p * p
    with given(
        b0 >= 0,
        Kg >= 0,
        p > 0,
        M > 0,
        eta >= 0,
        lam > 0,
        b0 <= 2,
        d <= 1,
        5 * d <= 2 * M * eta * lam * p,
    ):
        return show(2 * b0 * d + d * d <= 5 * d) and show(5 * d <= 2 * M * eta * lam * p)


@theorem
def the_three_coarse_rates_hold_for_the_section_map():
    """Joins J-L, J-G, J-A: the three coarse rates of the section map P."""
    return (
        sorry("J-L: |v_P(s') - v_P(s)| <= M |s' - s| on the window, s = p^2 tau, M fixed")
        and sorry("J-G: D0 phi = C_P - sigma p + O(p^3) with constant c1 (phi the lift)")
        and sorry("J-A: |v_P| <= V0 / p on the band (a priori, no bound on v_P assumed)")
    )


@theorem
def the_section_shift_gives_the_physical_v():
    """Joins J-sharp and J-gen: v_old - v_P at the sections."""
    return sorry(
        "J-sharp: v_old - v_P = Kd p^5 cos 2 lam (1 + O(p)) + O(p^6) at sections"
    ) and sorry("J-gen: v_old - v_P = O(p^4) at every point (NF_SIZES, no sharp ripple)")


@theorem
def the_retained_nodes_lie_in_the_weighted_A1_neighbourhood():
    """Join J-place: centered-band drift/window estimates place every retained
    node of the H4 traverse in the weighted A1 neighbourhood, uniformly."""
    return sorry(
        "J-place: the central portion of the traverse lies in weighted A1, "
        "all retained nodes, uniformly over the H4 traverse"
    )


@theorem
def the_window_argument_transfers_to_v_P():
    """Lemma T: given J-L, J-G, J-A and alignment J3, v_P^2 <= 8 M eps + 2 M c1 lambda p
    on every section of a window of s-length >= lambda."""
    return (
        small_mismatch_keeps_half_its_size_on_the_window()
        and large_mismatch_keeps_half_its_size_on_half_unit_window()
        and large_mismatch_is_excluded_when_eps_and_p_are_small()
        and small_mismatch_is_quadratically_small()
        and case_a_general_half_window_lam()
        and case_b_general_half_window_lam()
        and case_b_is_excluded_by_explicit_thresholds()
        and the_three_coarse_rates_hold_for_the_section_map()
    )


@theorem
def h33_transfer_to_the_section_map():
    """The whole lemma: H33 for v_P, transfer to physical v, and placement in A1."""
    return (
        the_window_argument_transfers_to_v_P()
        and the_physical_v_is_within_d_of_the_section_v()
        and the_p5_shift_is_absorbed_into_the_linear_coefficient()
        and the_generic_p4_shift_gives_the_same_form()
        and the_section_shift_gives_the_physical_v()
        and the_retained_nodes_lie_in_the_weighted_A1_neighbourhood()
    )
