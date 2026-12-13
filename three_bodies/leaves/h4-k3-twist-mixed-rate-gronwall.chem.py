"""Scalar checks for lemma h4-k3-twist-mixed-rate-gronwall (see the .md next to it).

What this file checks (scalar algebra only; it proves no dynamics):
  * the base case, Lemma B: the raw perturbation U = -f Psi is xi^3-divisible.  The binary dipole
    about its barycentre vanishes (the_dipole_about_the_barycentre_vanishes): the first-order Taylor
    terms of alpha g(beta)+beta g(-alpha) cancel; the integral remainder rearranges into (B1)
    (the_integral_remainder_form); and each g''(s) carries the factor R^-3 = (p^2 xi)^3 = p^6 xi^3
    (the_raw_perturbation_has_weight_xi_cubed);
  * the exact physical-time rate weights of (A): dG/dV carries xi^3 and dG/dY carries xi^4, both
    through xi = 0, so no xi^-1 appears;
  * the exact clock of (B): H/R^2 = sqrt(K q0) p^3 xi^2, and the polar-angle/canonical-clock
    correction kappa_time = R (n.dY')/H = O(p^10 xi^2), from dY' = rho^-1 M p^-1 xi^3 gz with
    M = p^12 (the V-dependent part of U is its O(p^12 xi^3) remainder);
  * the slow-row orders of (C) and the exact Omega cancellation;
  * the mixed-rate Gronwall bounds of (D) and the j-derivative = d times t-derivative factor of (E);
  * the pivot (section 4): xi = W/q0 and xi^3 = W^3/q0^3, and the criterion (PIV) -- a perturbation
    M xi^m gives a slow row M xi^(m-2)/p^3 = M W^(m-2)/(p^3 q0^(m-2)), pole-free exactly when
    m >= 2 and a 1/W = 1/(q0 xi) pole at m = 1 (the xi^3 divisibility gives m = 3);
  * the weight-class bracket monomials (PIVOT), the exterior tensor xi-degrees, the field weights
    (FLD), the inner action fixing the exterior variables, and the chart-change xi-powers (CHG);
  * delta = -Delta phi.

Joins by reading, not checked here (each a named sorry in the last theorem):
  POT     the form of the Newtonian potential Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q|
          - 1/R] in note 95's units.  Read: note 95 section 1 (also derived in h22-inner-averaged-
          rates section 2).  The xi^3 divisibility is proved from it in this file.
  STEP    the averaging setup of note 52 sections 2 and 3: the definitions of A, chi, P_v and of
          the halving recursion.  Taken as given.
  FREE    the normal form leaves a remainder free of the inner mean longitude, so I is exactly
          conserved.  Read: note 183 (1).
  CHG-p   the p-powers of the chart change O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5).  Read:
          note 185 section 2.  (The xi-powers are checked here.)
  CHART   q0 and the frame (f, g, m) are smooth in the slow state while |c| <= 1/2, q0 = 1+O(p).
          Read: note 185 section 3 and h62 J3, through the N185-3 CHART join.
  RATES   the h62 rate table with its explicit quotients.  Read: r2-g6c-h62.
  KIN     h22 (E1) R = Q/W, (E3) theta' = 1 - Omega, and the phi' formula.  Read.
  ROOT    the energy root e at the section is C^9 in (psi_0, section data) with p-free bounds,
          e >= 1/2 and W >= c d on the band.  Read: N185-3 section 6 (C^9); N185-4 section 4
          (C^8 bound).
  PIVOT   the preservation of W_3 = {F = xi^3 f} by the bracket, A, chi, P_v and the halving
          recursion over the whole note-52 construction.  Proved in md section 4; its scalar
          identities are the theorems the_exterior_tensor_xi_degrees, the_hamiltonian_field_weights,
          the_inner_circle_action_fixes_the_exterior_variables, the_outer_bracket_raises_the_weight,
          the_flow_of_a_W3_generator_keeps_xi_zero, the_chi_bracket_of_F_has_weight_xi_fourth,
          the_halving_recursion_keeps_W3; the whole-construction induction is a hand step.
          Cross-checked in h4-k3-twist-ext-poisson-weight-class.
  JAC     inner and outer motion are independent Jacobi pairs with zero cross bracket.  Proved in
          md section 4a (the linear Jacobi change preserves the canonical two-form).
  DIV-52  the exterior charts carry t^3 = xi^3 divisibility.  Proved in md section 4g.
  U-A is not a separate read: its xi^3 weight and smoothness are md section 4 on the note-52 tube
          (STEP), its V-independence is the POT form, its inner-longitude freedom is FREE.
  TEXTBOOK  the standard 'C^9 ODE family is C^8 in its data' behind the mixed-rate Gronwall lemma;
          the lemma itself is proved by hand in md section 6.
Floats are not used.  This file checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_dipole_about_the_barycentre_vanishes():
    """The inner masses sit at -beta q and +alpha q about the pair centre, with weights alpha and
    beta, so the weighted dipole is alpha(-beta q) + beta(alpha q) = 0.  With this the two
    first-order Taylor terms of alpha g(beta) + beta g(-alpha) are alpha*beta*g1 and -beta*alpha*g1,
    which cancel.  This is the base case of the xi^3 divisibility (Lemma B)."""
    al, be, q, g1 = (unknown(v) for v in ("al", "be", "q", "g1"))
    with given(
        al > 0,
        be > 0,
        al + be == 1,
        example=[al == 1 / 2, be == 1 / 2, q == 1, g1 == 1],
    ):
        return show(al * (-be * q) + be * (al * q) == 0) and show(al * be * g1 - be * al * g1 == 0)


@theorem
def the_integral_remainder_form():
    """Lemma B, (B1): the constant and linear parts of alpha g(beta)+beta g(-alpha) cancel, leaving
    alpha R1 + beta R2, where R1, R2 are the second-order integral remainders."""
    al, be, g0, g1, R1, R2, S = (unknown(v) for v in ("al", "be", "g0", "g1", "R1", "R2", "S"))
    with given(
        al > 0,
        be > 0,
        al + be == 1,
        al * (g0 + be * g1 + R1) + be * (g0 - al * g1 + R2) - g0 == S,
        example=[al == 1 / 2, be == 1 / 2, g0 == 1, g1 == 1, R1 == 1, R2 == 1, S == 1],
    ):
        return show(al * R1 + be * R2 == S)


@theorem
def the_raw_perturbation_has_weight_xi_cubed():
    """Lemma B, (B2): with 1/R = p^2 xi, each g''(s) carries the factor R^-3 = (p^2 xi)^3 = p^6
    xi^3, so Psi = p^6 xi^3 w: the raw perturbation has the factor xi^3.  (Its leading bracket at
    xi = 0, s = 0 is 3(Yhat.q)^2 - q^2, the quadrupole, so no xi^2, xi^1 or xi^0 term survives.)"""
    p, xi, Bs = (unknown(v) for v in ("p", "xi", "Bs"))
    with given(
        p > 0,
        xi > 0,
        example=[p == 1, xi == 1, Bs == 1],
    ):
        Ri = p * p * xi
        return show(Ri**3 == p**6 * xi**3) and show(Ri**3 * Bs == p**6 * xi**3 * Bs)


@theorem
def the_zeta_derivative_of_the_perturbation_has_weight_xi_cubed():
    """G = M xi^3 g with zeta = V/p.  The chain rule dG/dV = M xi^3 (dg/dzeta)(dzeta/dV) with
    dzeta/dV = 1/p gives dG/dV = (1/p) M xi^3 g_zeta.  Weight xi^3, no xi^-1."""
    M, xi, gz, p, dGdV, dzeta = (unknown(v) for v in ("M", "xi", "gz", "p", "dGdV", "dzeta"))
    with given(
        p > 0,
        xi > 0,
        M > 0,
        p * dzeta == 1,
        dGdV == M * xi**3 * gz * dzeta,
        example=[M == 1, xi == 1, gz == 1, p == 1, dGdV == 1, dzeta == 1],
    ):
        return show(dGdV * p == M * xi**3 * gz)


@theorem
def the_Y_derivative_of_the_perturbation_has_weight_xi_fourth():
    """dxi/dY = -p^2 xi^2 N, dN/dY = p^2 xi (1 - N N).  Then dG/dY =
    M (3 xi^2 g + xi^3 gx)(-p^2 xi^2 N) + M xi^3 gn (p^2 xi (1 - N N)) = p^2 M xi^4 gYreg,
    gYreg = -(3 g + xi gx) N + gn (1 - N N).  So dV'/dtime = -rho^-1 dG/dY =
    -rho^-1 M p^2 xi^4 gYreg, the stated sign.  The xi^2 from d(xi^3) is repaid by dxi/dY."""
    M, xi, g, gx, gn, N, p, reg, dGdY = (
        unknown(v) for v in ("M", "xi", "g", "gx", "gn", "N", "p", "reg", "dGdY")
    )
    with given(
        p > 0,
        xi > 0,
        M > 0,
        reg == -(3 * g + xi * gx) * N + gn * (1 - N * N),
        dGdY
        == M * (3 * xi**2 * g + xi**3 * gx) * (-(p**2) * xi**2 * N)
        + M * xi**3 * gn * (p**2 * xi * (1 - N * N)),
        example=[M == 1, xi == 1, g == 1, gx == 0, gn == 0, N == 1, p == 1, reg == -3, dGdY == -3],
    ):
        return show(dGdY == p**2 * M * xi**4 * reg)


@theorem
def the_outer_clock_is_sqrt_k_q0_p3_xi_squared():
    """R = 1/(p^2 xi), H = s/p with s^2 = K q0: H/R^2 = s p^3 xi^2 exactly.  This is the leading
    clock; the O(p^10 xi^2) factor kappa_time of (B) is checked just below."""
    p, xi, s, K, q0 = (unknown(v) for v in ("p", "xi", "s", "K", "q0"))
    with given(
        p > 0,
        xi > 0,
        s > 0,
        K > 0,
        q0 > 0,
        s * s == K * q0,
        example=[p == 1, xi == 1, s == 1, K == 1, q0 == 1],
    ):
        H = s / p
        R = 1 / (p * p * xi)
        return show(s * p**3 * xi**2 == H / (R * R))


@theorem
def the_clock_correction_is_order_p10_xi_squared():
    """(B3).  kappa_time = R (n.dY')/H with dY' = rho^-1 M p^-1 xi^3 gz, M = p^12 (the V-dependent
    part of U is its O(p^12 xi^3) remainder), H = s/p and R = 1/(p^2 xi).  Then
    kappa_time = p^10 xi^2 gz/(rho s), of order p^10 xi^2 -- the missing factor the previous pass
    struck is real and is this."""
    p, xi, s, rho, M, gz, kap = (unknown(v) for v in ("p", "xi", "s", "rho", "M", "gz", "kap"))
    with given(
        p > 0,
        xi > 0,
        s > 0,
        rho > 0,
        p**12 == M,
        kap * p**2 * s * xi * rho == M * xi**3 * gz,
        example=[p == 1, xi == 1, s == 1, rho == 1, M == 1, gz == 1, kap == 1],
    ):
        return show(kap * rho * s == p**10 * xi**2 * gz)


@theorem
def the_clock_correction_does_not_change_any_row_order():
    """Dividing a row by (1 + kappa_time), kappa_time = O(p^10 xi^2), multiplies it by
    (1 + O(p^10 xi^2)), a relative O(p^4) at most.  Concretely, the row `u` of order p changes by a
    term of order p * p^10 xi^2 = p^11 xi^2 <= p, so the row stays order p.  With xi^2 <= C2 and
    C2 p^10 <= 1, p^11 xi^2 <= p."""
    p, xi, C2 = (unknown(v) for v in ("p", "xi", "C2"))
    with given(
        p > 0,
        p <= 1,
        xi > 0,
        xi**2 <= C2,
        C2 * p**10 <= 1,
        example=[p == 1 / 2, xi == 1, C2 == 1],
    ):
        return show(p**11 * xi**2 == p * (p**10 * xi**2)) and show(p**11 * xi**2 <= p)


@theorem
def the_inner_and_u_rows_are_order_p():
    """inner/h rate M xi^3 over clock s p^3 xi^2 is M xi/(s p^3); u = b/p^2 gives M xi/(s p^5);
    for M = p^6 this is p xi/s, of order p."""
    M, xi, s, p = (unknown(v) for v in ("M", "xi", "s", "p"))
    with given(p > 0, xi > 0, s > 0, p**6 == M, example=[M == 1, xi == 1, s == 1, p == 1]):
        inner = M * xi**3 / (s * p**3 * xi**2)
        u = inner / p**2
        return show(inner == M * xi / (s * p**3)) and show(u == p * xi / s)


@theorem
def the_A_row_is_order_p_fourth():
    """A rate p M xi^3 over clock s p^3 xi^2 is M xi/(s p^2); for M = p^6 this is p^4 xi/s."""
    M, xi, s, p = (unknown(v) for v in ("M", "xi", "s", "p"))
    with given(p > 0, xi > 0, s > 0, p**6 == M, example=[M == 1, xi == 1, s == 1, p == 1]):
        return show(p * M * xi**3 / (s * p**3 * xi**2) == p**4 * xi / s)


@theorem
def the_N_row_is_order_p_fourth():
    """extra N rate p M xi^4 over clock s p^3 xi^2 is M xi^2/(s p^2); for M = p^6 this is
    p^4 xi^2/s."""
    M, xi, s, p = (unknown(v) for v in ("M", "xi", "s", "p"))
    with given(p > 0, xi > 0, s > 0, p**6 == M, example=[M == 1, xi == 1, s == 1, p == 1]):
        return show(p * M * xi**4 / (s * p**3 * xi**2) == p**4 * xi**2 / s)


@theorem
def the_q0_row_is_order_p_fourth():
    """q0 = (pH)^2/K, H' = M xi/(s p^3) per chi, so q0' = 2 pH (pH)'/K; with pH = s and M = p^6
    this is 2 p^4 xi/K.  (Same as dq0/dv * v' with dq0/dv = O(p^3), v' = O(p).)"""
    pH, s, p, xi, M, K = (unknown(v) for v in ("pH", "s", "p", "xi", "M", "K"))
    with given(
        p > 0,
        xi > 0,
        s > 0,
        K > 0,
        p**6 == M,
        pH == s,
        example=[pH == 1, s == 1, p == 1, xi == 1, M == 1, K == 1],
    ):
        Hrate = M * xi / (s * p**3)
        pHrate = p * Hrate
        q0rate = 2 * pH * pHrate / K
        return show(q0rate == 2 * p**4 * xi / K)


@theorem
def the_apsidal_rate_a_is_order_p_fourth():
    """a = (X A'.g - Y1 A'.f)/e^2 with (A'.f, A'.g) = p^4 (gX, gY): a^2 e^2 <= p^8 (gX^2+gY^2)."""
    X, Y, gX, gY, a, e2, p = (unknown(v) for v in ("X", "Y", "gX", "gY", "a", "e2", "p"))
    with given(
        p > 0,
        e2 == X * X + Y * Y,
        e2 > 0,
        a * e2 == p**4 * (X * gY - Y * gX),
        example=[X == 1, Y == 0, gX == 0, gY == 0, a == 0, e2 == 1, p == 1],
    ):
        return show(a * a * e2 <= p**8 * (gX * gX + gY * gY))


@theorem
def omega_cancels_in_psi_exactly():
    """theta' = 1 - Om + kap, phi' = a - Om give psi' = theta' - phi' = 1 - a + kap, no Om."""
    Om, a, kap, th, ph = (unknown(v) for v in ("Om", "a", "kap", "th", "ph"))
    with given(
        th == 1 - Om + kap, ph == a - Om, example=[Om == 0, a == 0, kap == 0, th == 1, ph == 0]
    ):
        return show(th - ph == 1 - a + kap)


@theorem
def delta_is_minus_the_apse_increment():
    """Over a theta-circuit theta gains tp = 2 pi, so delta = (psi_end - psi_0) - tp
    = -(phi_end - phi_0)."""
    th0, th1, ph0, ph1, tp = (unknown(v) for v in ("th0", "th1", "ph0", "ph1", "tp"))
    with given(th1 == th0 + tp, example=[th0 == 0, th1 == 1, ph0 == 0, ph1 == 0, tp == 1]):
        return show((th1 - ph1) - (th0 - ph0) - tp == -(ph1 - ph0))


@theorem
def the_mixed_rate_gronwall_bounds_are_p_free():
    """The k=0 and per-row bounds of the Gronwall lemma: chi <= Chi0 gives
    chi p^m M <= Chi0 p^m M."""
    chi, Chi0, p, M = (unknown(v) for v in ("chi", "Chi0", "p", "M"))
    with given(chi >= 0, chi <= Chi0, p > 0, M > 0, example=[chi == 0, Chi0 == 1, p == 1, M == 1]):
        return show(chi * p * M <= Chi0 * p * M) and show(chi * p**4 * M <= Chi0 * p**4 * M)


@theorem
def a_j_derivative_is_d_times_a_t_derivative():
    """t = d j with 0 < d <= 1: a j-derivative bound d B is at most the t-derivative bound B."""
    d, B = (unknown(v) for v in ("d", "B"))
    with given(d > 0, d <= 1, B >= 0, example=[d == 1, B == 0]):
        return show(d * B <= B)


@theorem
def the_outer_bracket_raises_the_weight():
    """F = t^3 f.  dF/dt = 3 t^2 f + t^3 ft, dF/de = t^3 fe, dF/d(fz) = t^3 fz.  With the tensor
    {t,fz} = -p t^2 N, {e,fz} = p t (1-N N), each outer cross term is t^4 times a factor:
      t1 = (dF/dt){t,fz} = -p t^4 (3f + t ft) N
      t2 = (dF/de){e,fz} =  p t^4 fe (1-N N)
      t3 = (dF/dfz){fz,t} =  p t^5 fz N
      t4 = (dF/dfz){fz,e} =  p t^4 fz (1-N N).
    So {t^3 f, h} lies in W_4 (outer) and W_3 (inner), hence in W_3."""
    t, f, ft, fe, fz, N, p, t1, t2, t3, t4 = (
        unknown(v) for v in ("t", "f", "ft", "fe", "fz", "N", "p", "t1", "t2", "t3", "t4")
    )
    with given(
        t > 0,
        p > 0,
        t1 == (3 * t**2 * f + t**3 * ft) * (-p * t**2 * N),
        t2 == (t**3 * fe) * (p * t * (1 - N * N)),
        t3 == (t**3 * fz) * (p * t**2 * N),
        t4 == (t**3 * fz) * (p * t * (1 - N * N)),
        example=[
            t == 1,
            f == 2,
            ft == 3,
            fe == 4,
            fz == 5,
            N == 6,
            p == 7,
            t1 == -378,
            t2 == -980,
            t3 == 210,
            t4 == -1225,
        ],
    ):
        return (
            show(t1 == -p * t**4 * (3 * f + t * ft) * N)
            and show(t2 == p * t**4 * fe * (1 - N * N))
            and show(t3 == p * t**5 * fz * N)
            and show(t4 == p * t**4 * fz * (1 - N * N))
        )


@theorem
def the_flow_of_a_W3_generator_keeps_xi_zero():
    """chi = t^3 h.  By the bracket's Leibniz rule {t, t^3 h} = t^3 {t,h} + 3 t^2 h {t,t}; with
    {t,t} = 0 this is t^3 {t,h}.  With {t,h} = t^2 g1 (tensor {t,fz} = -p t^2 N, so
    g1 = -p N hz), the flow rate is {t,chi} = t^5 g1 = t times an analytic factor.  So the flow of
    X_chi keeps t = 0 and takes t to t times an analytic factor, hence P_v: W_3 -> W_3."""
    t, h, g1, bt, bth, bthi = (unknown(v) for v in ("t", "h", "g1", "bt", "bth", "bthi"))
    with given(
        t > 0,
        bt == 0,
        bth == t**2 * g1,
        bthi == t**3 * bth + 3 * t**2 * h * bt,
        example=[t == 1, h == 2, g1 == 3, bt == 0, bth == 3, bthi == 3],
    ):
        return show(bthi == t**3 * bth) and show(bthi == t**5 * g1)


@theorem
def the_chi_bracket_of_F_has_weight_xi_fourth():
    """chi = t^3 h, F analytic.  The recursion piece (P-1)F = -int {chi, F} o phi_v dv needs
    {chi,F} in W_3.  With dchi/dt = 3 t^2 h + t^3 ht, dchi/de = t^3 he, dchi/dfz = t^3 hz:
      q1 = (dchi/dt){t,fz} F_fz = -p t^4 (3h + t ht) F_fz
      q2 = (dchi/de){e,fz} F_fz =  p t^4 he F_fz
      q3 = (dchi/dfz){fz,t} F_t =  p t^5 hz F_t
      q4 = (dchi/dfz){fz,e} F_e =  p t^4 hz F_e,
    each t^4 times a factor, so {chi,F} in W_3."""
    t, h, ht, he, hz, Fz, Ft, Fe, N, p, q1, q2, q3, q4 = (
        unknown(v)
        for v in ("t", "h", "ht", "he", "hz", "Fz", "Ft", "Fe", "N", "p", "q1", "q2", "q3", "q4")
    )
    with given(
        t > 0,
        p > 0,
        N > 0,
        q1 == (3 * t**2 * h + t**3 * ht) * (-p * t**2 * N) * Fz,
        q2 == (t**3 * he) * (p * t * (1 - N * N)) * Fz,
        q3 == (t**3 * hz) * (p * t**2 * N) * Ft,
        q4 == (t**3 * hz) * (p * t * (1 - N * N)) * Fe,
        example=[
            t == 1,
            h == 2,
            ht == 3,
            he == 4,
            hz == 5,
            Fz == 1,
            Ft == 1,
            Fe == 1,
            N == 2,
            p == 1,
            q1 == -18,
            q2 == -12,
            q3 == 10,
            q4 == -15,
        ],
    ):
        return (
            show(q1 == -p * t**4 * (3 * h + t * ht) * N * Fz)
            and show(q2 == p * t**4 * he * (1 - N * N) * Fz)
            and show(q3 == p * t**5 * hz * N * Ft)
            and show(q4 == p * t**4 * hz * (1 - N * N) * Fe)
        )


@theorem
def the_halving_recursion_keeps_W3():
    """The step of note 52 section 3, D_new = (P-1)(F+Z) + (P-1)D - int_0^1 (P_v-1)(D-A D) dv.
    If every piece is t^3 times a factor (in W_3), so is the sum: D_new = t^3 (a1+...+a5)."""
    t, a1, a2, a3, a4, a5, Dnew = (unknown(v) for v in ("t", "a1", "a2", "a3", "a4", "a5", "Dnew"))
    with given(
        t > 0,
        Dnew == t**3 * a1 + t**3 * a2 + t**3 * a3 + t**3 * a4 + t**3 * a5,
        example=[t == 1, a1 == 1, a2 == 2, a3 == 3, a4 == 4, a5 == 5, Dnew == 15],
    ):
        return show(Dnew == t**3 * (a1 + a2 + a3 + a4 + a5))


@theorem
def the_chart_change_xi_powers():
    """delta xi = int {xi, chi}, delta N = int {N, chi}, chi = xi^3 h.  By the tensor
    {xi,fz} = -p xi^2 N and {N,fz} = p xi (1-N N):
      {xi, xi^3 h} = xi^3 {xi,h} = xi^3 (-p xi^2 N hz) = -p xi^5 N hz   (weight 5),
      {N,  xi^3 h} = xi^3 {N,h}  = xi^3 ( p xi hN)      =  p xi^4 hN    (weight 4).
    Positive powers, so the chart change introduces no 1/W pole."""
    xi, h, hz, hN, N, p, b_xi, b_N = (
        unknown(v) for v in ("xi", "h", "hz", "hN", "N", "p", "b_xi", "b_N")
    )
    with given(
        xi > 0,
        p > 0,
        b_xi == xi**3 * (-p * xi**2 * N * hz),
        b_N == xi**3 * (p * xi * hN),
        example=[xi == 1, h == 1, hz == 1, hN == 1, N == 1, p == 1, b_xi == -1, b_N == 1],
    ):
        return show(b_xi == -p * xi**5 * N * hz) and show(b_N == p * xi**4 * hN)


@theorem
def the_chart_scale_is_the_weight_over_q0():
    """xi = W/q0 with W = 1 + X cos theta + Y1 sin theta a polynomial in the slow state and
    q0 = 1+O(p).  So xi q0 = W: xi is smooth in S with W in the numerator -- the denominator is q0,
    never W.  This is why no factor 1/W occurs in the field."""
    W, q0, xi = (unknown(v) for v in ("W", "q0", "xi"))
    with given(
        q0 > 0,
        xi * q0 == W,
        example=[W == 2, q0 == 1, xi == 2],
    ):
        return show(xi == W / q0) and show(xi * q0 == W)


@theorem
def the_xi_cubed_is_w_cubed_over_q0_cubed():
    """xi = W/q0, so xi^3 = W^3/q0^3.  U = p^6 xi^3 u = W^3 (p^6 u/q0^3): U/W^3 = p^6 u/q0^3 is
    smooth whenever the quotient u = U/(p^6 xi^3) is.  A power of xi is a power of W over a power
    of q0, so a positive xi-power is a positive W-power."""
    xi, W, q0, u, p = (unknown(v) for v in ("xi", "W", "q0", "u", "p"))
    with given(
        q0 > 0,
        xi * q0 == W,
        example=[xi == 2, W == 2, q0 == 1, u == 1, p == 1],
    ):
        return show(xi**3 == W**3 / q0**3) and show(p**6 * xi**3 * u == W**3 * (p**6 * u / q0**3))


@theorem
def a_xi_power_below_two_would_be_a_pole():
    """The pivot criterion (PIV).  U = M xi^m s, clock p^3 xi^2, so the per-chi slow row is
    M xi^m/(p^3 xi^2) = M xi^(m-2)/p^3 = M W^(m-2)/(p^3 q0^(m-2)), a polynomial in W.  It is
    pole-free in W exactly when m >= 2.  At m = 1 it is M q0 s/(p^3 W): a 1/W = 1/(q0 xi) pole of
    order 1/d.  The xi^3 divisibility gives m = 3, so the row is W times a smooth factor."""
    M, xi, s, p = (unknown(v) for v in ("M", "xi", "s", "p"))
    q0, W = (unknown(v) for v in ("q0", "W"))
    with given(
        p > 0,
        xi > 0,
        q0 > 0,
        W > 0,
        xi * q0 == W,
        example=[M == 1, xi == 1, s == 1, p == 1, q0 == 1, W == 1],
    ):
        row3 = M * xi**3 * s / (p**3 * xi**2)
        row1 = M * xi * s / (p**3 * xi**2)
        return (
            show(row3 == M * xi * s / p**3)
            and show(row3 == M * s * W / (p**3 * q0))
            and show(row1 == M * s / (p**3 * xi))
            and show(row1 == M * q0 * s / (p**3 * W))
        )


@theorem
def the_exterior_tensor_xi_degrees():
    """(EXT-POISSON), section 4a.  With R = 1/(p^2 xi), N = Y/R and {Y_i, Pi_j} = delta_ij,
    d_Y xi = -p^2 xi^2 N and d_Y N_k = p^2 xi (delta_kj - N_k N_j).  So
      {xi, Pi_j} = -p^2 xi^2 N_j = xi^2 . (-p^2 N_j)          (xi-degree 2),
      {N_k, Pi_j} =  p^2 xi (delta_kj - N_k N_j) = xi . p^2 (...)  (xi-degree 1).
    Both are a nonnegative power of xi times bounded data, so the tensor is regular at xi = 0 and
    the xi row carries one extra power.  The linear Jacobi change preserves the canonical two-form,
    so this is the push-forward of the canonical bracket (JAC)."""
    p, xi, N, delta, NkNj = (unknown(v) for v in ("p", "xi", "N", "delta", "NkNj"))
    with given(p > 0, xi > 0, example=[p == 1, xi == 1, N == 1, delta == 1, NkNj == 0]):
        b_xi = -(p**2) * xi**2 * N
        b_N = p**2 * xi * (delta - NkNj)
        return show(b_xi == xi**2 * (-(p**2) * N)) and show(b_N == xi * (p**2 * (delta - NkNj)))


@theorem
def the_hamiltonian_field_weights():
    """(FLD), section 4b.  X_G^a = {a, G}.  With {xi,zeta_j} = -p xi^2 N_j and {N_k,zeta_j} =
    p xi (delta_kj - N_k N_j):
      X_G^xi = {xi,zeta_j} d_{zeta_j}G = xi^2 . (-p N_j gz)   (degree 2),
    and the N-, zeta-rows are xi times bounded data (degree 1), the inner row O(1).  So a weighted
    field keeps a nonnegative xi-power."""
    p, xi, N, gz = (unknown(v) for v in ("p", "xi", "N", "gz"))
    with given(p > 0, xi > 0, example=[p == 1, xi == 1, N == 1, gz == 1]):
        Xxi = -(p) * xi**2 * N * gz
        return show(Xxi == xi**2 * (-(p) * N * gz))


@theorem
def the_inner_circle_action_fixes_the_exterior_variables():
    """Section 4d.  H_i = n I depends on w = (q, u) only, so by FLD X_{H_i}^xi = X_{H_i}^N =
    X_{H_i}^zeta = 0: the inner circle flow g_s fixes (xi, N, zeta).  For F = xi^3 f this gives
    F o g_s = xi^3 (f o g_s), so the xi^3 factors out of the inner average: A F = xi^3 (A f) in
    W_3.  (A scalar identity: a sum of xi^3-multiples is xi^3 times the sum.)"""
    xi, f1, f2, F1, F2 = (unknown(v) for v in ("xi", "f1", "f2", "F1", "F2"))
    with given(
        xi > 0,
        xi**3 * f1 == F1,
        xi**3 * f2 == F2,
        example=[xi == 1, f1 == 1, f2 == 2, F1 == 1, F2 == 2],
    ):
        return show(xi**3 * (f1 + f2) == F1 + F2)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads of project notes,
    sibling leaves, or textbook facts."""
    return (
        sorry(
            "POT (read): the Newtonian potential has the form Psi = lambda[alpha/|Y+beta q| + "
            "beta/|Y-alpha q| - 1/R] in note 95's units, alpha+beta = 1, lambda = gamma/nu.  "
            "Note 95 section 1 (also derived in h22-inner-averaged-rates s.2).  (The xi^3 "
            "divisibility is proved from it in this file.)"
        )
        and sorry(
            "JAC (proved in md section 4a): inner and outer motion are independent Jacobi pairs, "
            "with zero cross bracket; the linear Jacobi change preserves the canonical two-form."
        )
        and sorry(
            "STEP (read): the averaging setup of note 52 sections 2 and 3: the definitions of A, "
            "chi, P_v and of the halving recursion, and the two preparatory steps producing U.  "
            "Taken as given."
        )
        and sorry(
            "DIV-52 (proved in md section 4g): the exterior charts carry t^3 = xi^3 divisibility, "
            "derived from the tensor (sections 4a-4g)."
        )
        and sorry(
            "FREE (read): the normal form leaves a remainder independent of the inner mean "
            "longitude, so the averaged perturbation has no lambda dependence and I is exactly "
            "conserved.  Note 183 (1)"
        )
        and sorry(
            "CHG-p (read): the p-powers of the chart change O(p^7 xi^4), O(p^7 xi^4), O(p^7 "
            "xi^5).  Note 185 section 2.  (The xi-powers are checked in this file.)"
        )
        and sorry(
            "CHART (read): q0 and the frame (f, g, m) are smooth in the slow state while "
            "|c| <= 1/2, and q0 = 1 + O(p).  Note 185 section 3 and h62 J3, through the "
            "N185-3 CHART join."
        )
        and sorry("RATES (read): the h62 rate table with its explicit quotients.  r2-g6c-h62")
        and sorry(
            "KIN (read): h22 (E1) R = Q/W, (E3) theta' = 1 - Omega, and "
            "phi' = (X A'.g - Y1 A'.f)/e^2 - Omega"
        )
        and sorry(
            "ROOT (read): the energy root e at the section is C^9 in (psi_0, section data) with "
            "p-free bounds, e >= 1/2 and W >= c d on the band.  N185-3 section 6 (C^9); "
            "N185-4 section 4 (C^8 bound)"
        )
        and sorry(
            "PIVOT (proved in md section 4): the exterior Poisson tensor has fixed xi-degrees, so "
            "W_3 = {F = xi^3 f} is preserved by the bracket, A, chi, P_v and the halving recursion "
            "over the whole note-52 construction.  The scalar identities are the theorems above; "
            "the whole-construction induction is a hand step.  Cross-checked in "
            "h4-k3-twist-ext-poisson-weight-class."
        )
        and sorry(
            "TEXTBOOK: the standard 'C^9 ODE family is C^8 in its data' behind the mixed-rate "
            "Gronwall lemma; the lemma itself is proved by hand in md section 6"
        )
    )
