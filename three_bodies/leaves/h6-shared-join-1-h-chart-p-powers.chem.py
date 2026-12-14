"""Scalar checks for lemma h6-shared-join-1-h-chart-p-powers (see the .md next to it).

What this file checks (scalar algebra only; it proves no dynamics):
  * the exterior tensor rows, with p- and xi-degrees explicit:
    {xi,zeta_j} = -p xi^2 N_j and {N_k,zeta_j} = p xi (delta_kj - N_k N_j); the fixed mass factor
    is absorbed, as in the consumer's the_chart_change_xi_powers;
  * the three chart-change rows for a perturbation U = p^6 xi^3 u, by the chain rule:
      {xi,U}     = -p^7 xi^5 (N.u_zeta)                              (p^7, xi^5),
      {N_k,U}    =  p^7 xi^4 ((delta-NN) u_zeta)_k                   (p^7, xi^4),
      {zeta_i,U} =  p^7 xi^4 [N_i(3u + xi u_xi) - ((delta-NN)u_N)_i] (p^7, xi^4),
    and the inner row {w,U} = O(p^6 xi^3) (p^6, xi^3).  So the p-powers are 7,7,7,6 and the
    xi-powers 5,4,4,3, matching note 185 section 2 and the consumer's xi-power check;
  * the per-step p-degree gain: a generator chi_j = xi^3 h_j whose field is a p^a xi^b bracket gains
    exactly p^3 per step through the leading recursion term {rho B, chi_j} (the field of rho B is
    O(p^3)), so the j-th field is p^{7+3(j-1)};
  * the geometric tail: sum_{j>=1} p^{7+3(j-1)} = p^7/(1-p^3) <= 2 p^7 for p^3 <= 1/2, so the
    higher generators cannot raise the order set by the leading bracket.

Joins by reading, not checked here (each a named sorry in the last theorem):
  U-A     the exterior perturbation is U = p^6 xi^3 u + O(p^12 xi^3) with u and its first partials
          in (xi,N,zeta) bounded on the fixed tube.  Proved, not read, in the consumer
          h4-k3-twist-mixed-rate-gronwall section 4 / Lemma B.
  STEP    the averaging generator chi = S(U - A U) of note 52 section 2, and the classification of
          the remaining generators as higher p-degree.  Read: note 52 sections 2 and 3.
  FLOW    the displacement identity delta a = int_0^1 {a,chi}(Phi_s) ds over unit flow time, bounded
          in size by sup |{a,chi}|.  Standard ODE (A-flow); not expressible in chemlean without a
          new proof rule.  See the .md section 4.

Floats are not used.  This file checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_exterior_tensor_rows_have_p_degrees_one_and_two():
    """The exterior bracket in the chart xi = 1/(p^2 R), N = Y/R, zeta = V/p (mass factor absorbed).
    With {Y_i, Pi_j} = delta_ij, Pi = rho p zeta, R = 1/(p^2 xi), N = Y/R:
      d_Y xi = -p^2 xi^2 N,   d_Y N_k = p^2 xi (delta_kj - N_k N_j),
    so {xi,Pi_j} = -p^2 xi^2 N_j and {N_k,Pi_j} = p^2 xi (delta_kj - N_k N_j); in zeta this is
    {xi,zeta_j} = -p xi^2 N_j (xi-degree 2, p-degree 1) and {N_k,zeta_j} = p xi (delta-NN)."""
    p, xi, N, delta, NkNj = (unknown(v) for v in ("p", "xi", "N", "delta", "NkNj"))
    with given(p > 0, xi > 0, example=[p == 1, xi == 1, N == 1, delta == 1, NkNj == 0]):
        b_xi = -(p**2) * xi**2 * N
        b_N = p**2 * xi * (delta - NkNj)
        return show(b_xi == xi**2 * (-(p**2) * N)) and show(b_N == xi * (p**2 * (delta - NkNj)))


@theorem
def the_xi_row_of_the_chart_change_is_p_seven_xi_fifth():
    """U = p^6 xi^3 u.  {xi,U} = {xi,zeta_j} d_{zeta_j}U = (-p xi^2 N_j)(p^6 xi^3 u_zeta_j)
    = -p^7 xi^5 (N.u_zeta).  p-degree 1 + 6 = 7, xi-degree 2 + 3 = 5."""
    p, xi, N, gz, b = (unknown(v) for v in ("p", "xi", "N", "gz", "b"))
    with given(
        p > 0,
        xi > 0,
        b == (-p * xi**2 * N) * (p**6 * xi**3 * gz),
        example=[p == 1, xi == 1, N == 1, gz == 1, b == -1],
    ):
        return show(b == -(p**7) * xi**5 * N * gz) and show(b == xi**5 * (-(p**7) * N * gz))


@theorem
def the_N_row_of_the_chart_change_is_p_seven_xi_fourth():
    """{N_k,U} = {N_k,zeta_j} d_{zeta_j}U = (p xi (delta_kj - N_k N_j))(p^6 xi^3 u_zeta_j)
    = p^7 xi^4 ((delta-NN) u_zeta)_k.  p-degree 1 + 6 = 7, xi-degree 1 + 3 = 4."""
    p, xi, delta, NkNj, gz, b = (unknown(v) for v in ("p", "xi", "delta", "NkNj", "gz", "b"))
    with given(
        p > 0,
        xi > 0,
        b == (p * xi * (delta - NkNj)) * (p**6 * xi**3 * gz),
        example=[p == 1, xi == 1, delta == 1, NkNj == 0, gz == 1, b == 1],
    ):
        return show(b == p**7 * xi**4 * (delta - NkNj) * gz) and show(
            b == xi**4 * (p**7 * (delta - NkNj) * gz)
        )


@theorem
def the_zeta_row_of_the_chart_change_is_p_seven_xi_fourth():
    """{zeta_i,U} = {zeta_i,xi} d_xi U + {zeta_i,N_j} d_{N_j}U, with
    d_xi U = p^6 xi^2 (3u + xi u_xi), d_N U = p^6 xi^3 u_N, {zeta_i,xi} = p xi^2 N_i, and
    {zeta_i,N_j} = -p xi (delta_ij - N_i N_j).  Hence
    {zeta_i,U} = p^7 xi^4 [N_i(3u + xi u_xi) - ((delta-NN)u_N)_i].  Both terms are p^7 xi^4."""
    p, xi, N, g, gx, gn, delta, NkNj, b = (
        unknown(v) for v in ("p", "xi", "N", "g", "gx", "gn", "delta", "NkNj", "b")
    )
    with given(
        p > 0,
        xi > 0,
        b
        == (p * xi**2 * N) * (p**6 * (3 * xi**2 * g + xi**3 * gx))
        - (p * xi * (delta - NkNj)) * (p**6 * xi**3 * gn),
        example=[p == 1, xi == 1, N == 1, g == 1, gx == 0, gn == 0, delta == 1, NkNj == 0, b == 3],
    ):
        first = p**7 * xi**4 * N * (3 * g + xi * gx) - p**7 * xi**4 * (delta - NkNj) * gn
        return show(b == first) and show(
            b == p**7 * xi**4 * (N * (3 * g + xi * gx) - (delta - NkNj) * gn)
        )


@theorem
def the_inner_row_of_the_chart_change_is_p_six_xi_cubed():
    """Inner entries move under the inner bracket only (cross brackets vanish), {w,U} = p^6 xi^3
    (bounded).  p-degree 6, xi-degree 3, matching note 185: inner O(p^6 xi^3)."""
    p, xi, g, b = (unknown(v) for v in ("p", "xi", "g", "b"))
    with given(
        p > 0,
        xi > 0,
        b == p**6 * xi**3 * g,
        example=[p == 1, xi == 1, g == 1, b == 1],
    ):
        return show(b == xi**3 * (p**6 * g)) and show(b == p**6 * (xi**3 * g))


@theorem
def the_three_chart_change_rows_have_p_seven_and_xi_powers_five_four_four():
    """Summary: the three outer rows are xi: p^7 xi^5 . (bounded), N: p^7 xi^4 . (bounded),
    zeta: p^7 xi^4 . (bounded).  All three carry p^7; the xi-powers are 5,4,4."""
    p, xi, bx, bn, bz = (unknown(v) for v in ("p", "xi", "bx", "bn", "bz"))
    with given(
        p > 0,
        xi > 0,
        bx == p**7 * xi**5,
        bn == p**7 * xi**4,
        bz == p**7 * xi**4,
        example=[p == 1, xi == 1, bx == 1, bn == 1, bz == 1],
    ):
        return show(bx == p**7 * xi**5) and show(bn == p**7 * xi**4) and show(bz == p**7 * xi**4)


@theorem
def the_per_step_field_gains_three_p_powers():
    """The leading recursion term is {rho B, chi_j}.  rho B has p-degree 2 and its Hamiltonian field
    has p-degree 3, so applying it to chi_j = xi^3 h_j (p-degree d_j) gives p-degree d_j + 3.
    With chi_j of p-degree 6 + 3(j-1) the next is 6 + 3j."""
    j, dj, dnext = (unknown(v) for v in ("j", "dj", "dnext"))
    with given(
        j >= 1,
        dj == 6 + 3 * (j - 1),
        dnext == dj + 3,
        example=[j == 1, dj == 6, dnext == 9],
    ):
        return show(dnext == 6 + 3 * j) and show(dnext == dj + 3)


@theorem
def the_geometric_tail_is_at_most_twice_the_leading_row():
    """The j-th generator's field has order p^{7+3(j-1)}.  Summing over the finitely many steps,
    S = sum_{j>=1} p^{7+3(j-1)} obeys S(1 - p^3) = p^7, so S = p^7/(1-p^3); with p^3 <= 1/2 this is
    at most 2 p^7.  So the higher generators cannot raise the order set by the first."""
    p, S = (unknown(v) for v in ("p", "S"))
    with given(
        p > 0,
        p**3 <= 1 / 2,
        S * (1 - p**3) == p**7,
        example=[p == 1 / 2, exact("1/112") == S],
    ):
        return show(1 / (1 - p**3) <= 2) and show(p**7 / (1 - p**3) == S) and show(2 * p**7 >= S)


@theorem
def joins_of_the_chart_change_orders():
    """Steps not shown here, named so --sorries lists them.  All are reads of note 52, the
    consumer's proved perturbation weight, or standard ODE."""
    return (
        sorry(
            "U-A (proved in the consumer): the exterior perturbation is U = p^6 xi^3 u + O(p^12 "
            "xi^3) with u and its first partials in (xi,N,zeta) bounded on the fixed tube.  Proved "
            "in h4-k3-twist-mixed-rate-gronwall section 4 / Lemma B; not a read."
        )
        and sorry(
            "STEP (read): the averaging generator chi = S(U - A U) of note 52 section 2, and the "
            "classification of the remaining generators as higher p-degree.  Note 52 sections 2-3."
        )
        and sorry(
            "FLOW (standard): the chart change is the displacement delta a = int_0^1 "
            "{a,chi}(Phi_s) ds over unit flow time, bounded in size by sup|{a,chi}|.  Standard ODE "
            "(A-flow), not expressible in chemlean; see the .md section 4."
        )
    )
