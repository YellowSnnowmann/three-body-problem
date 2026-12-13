"""Scalar checks for lemma h4-k3-twist-scaled-two-point-action (see the .md next to it).

This program checks the scalar algebra of the Hamilton-Jacobi two-point action route: the
Kepler chain rule, the action factoring, the boundary identity's scalar content, the
relative-error preservation, the j-derivative d-scaling, the (1+x)^(3/2) squeeze, the
physical-vs-centred chart shift and the frame-term size.  It proves no dynamics.

Joins made by reading (no program checks them); each is a named sorry at the foot:

  U-A     note 185 (1): U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u, u smooth with C^10 bounds
          free of p and d on a fixed complex tube through xi = 0; U free of the inner
          longitude.  Read.
  CHART   note 185 section 3: q0 = p^2 H^2/K and the frame (f, g, m) are smooth in the slow
          state while |c| <= 1/2; q0 = 1 + O(p).  Read.
  N185-3  note 185 section 3: with F omitted the slow flow at fixed psi is C^8 in the section
          data (t, z) with bounds free of p and d; q0 - q_f = O(p^4); d psi/d chi = 1 + O(p^4).
          Read.
  N185-4  note 185 (3)-(4): e = e0 + p^4 W^3 g, W = W0 (1 + p^4 W0^2 k), g, k C^8-bounded,
          free of p and d.  Read.
  HJ-REG  The F-free averaged return map has a two-point generating function W(t, z; j) that
          is C^9 in the section data, uniformly in p and d, and whose reduced part Wred has
          d-free C^9 bounds.  Standard Hamilton-Jacobi in Delaunay variables, made uniform.
          The uniform-in-d part is the read; the proof of the boundary identity itself is in
          md section 2 and is not a join.

Floats are not used.  This file checks scalar and polynomial identities and bounds only.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The pure Kepler chain rule: action -> return time and angle increment
# ---------------------------------------------------------------------------


@theorem
def the_inner_kepler_action_gives_the_return_time():
    """Pure inner Kepler, H = -1/(2 I^2).  Abbreviated action over one revolution of lambda is
    W = 2 pi I (tp = 2 pi).  Then dW/dI = tp = Dlam (the angle increment) and dI/dE = I^3
    (I = (-2E)^(-1/2)), so the chain rule gives T = dW/dE = (dW/dI)(dI/dE) = tp I^3."""
    Ia, dW, dI, T = (unknown(v) for v in ("Ia", "dW", "dI", "T"))
    tp = unknown("tp")
    with given(
        tp > 0,
        Ia > 0,
        dW == tp,
        dI == Ia**3,
        dW * dI == T,
        example=[tp == 6, Ia == 1, dW == 6, dI == 1, T == 6],
    ):
        return show(tp * Ia**3 == T) and show(T > 0) and show(dW == tp)


@theorem
def the_outer_kepler_action_gives_keplers_third_law():
    """Outer Kepler, B = |V|^2/2 - K/R.  u = (-2B)^(-1/2) (so -2 B u^2 = 1), semimajor axis
    a = -K/(2B) = K u^2, action variable J = K u, abbreviated action over one revolution
    Wout = 2 pi J (tp = 2 pi), dWout/dB = T = tp K u^3.  Then T^2 K = tp^2 a^3: Kepler's
    third law (T = 2 pi a^(3/2)/sqrt K)."""
    K, B, u, a, tp, T = (unknown(v) for v in ("K", "B", "u", "a", "tp", "T"))
    with given(
        K > 0,
        B < 0,
        u > 0,
        tp > 0,
        T > 0,
        -2 * B * u**2 == 1,
        a == K * u**2,
        tp * K * u**3 == T,
        example=[K == 1, -exact("1/2") == B, u == 1, a == 1, tp == 1, T == 1],
    ):
        return show(tp * tp * a**3 == T * T * K) and show(T > 0)


# ---------------------------------------------------------------------------
# 2. The circuit action: factoring and the angle-rate identity
# ---------------------------------------------------------------------------


@theorem
def the_circuit_action_splits_into_the_kepler_action_and_a_remainder():
    """alpha = I dlambda + alpha_out + alpha_frame.  The two-point circuit action over one
    outer revolution is W = I Dlam + 2 pi J + Wred (J the outer action variable, Wred the
    reduced remainder).  Identity: Wred = W - I Dlam - 2 pi J."""
    Ia, Dlam, J, tp, W, Wred = (unknown(v) for v in ("Ia", "Dlam", "J", "tp", "W", "Wred"))
    with given(
        Ia * Dlam + tp * J + Wred == W,
        example=[Ia == 1, Dlam == 0, J == 0, tp == 1, W == 0, Wred == 0],
    ):
        return show(Wred == W - Ia * Dlam - tp * J)


@theorem
def the_angle_increment_is_the_circuit_time_over_the_action_cube_plus_the_tidal_part():
    """On the F-free shell I is constant, so dlambda/dt = dH/dI = 1/I^3 + dU/dI.  Integrating
    over the circuit of time T: Dlam = T/I^3 + dlam, with dlam = int (dU/dI) dt the tidal part.
    Exact scalar identity between Dlam, T, I and dlam."""
    Dlam, T, Ia, dlam = (unknown(v) for v in ("Dlam", "T", "Ia", "dlam"))
    with given(
        Ia > 0,
        Dlam * Ia**3 == T + dlam * Ia**3,
        example=[Ia == 1, T == 6, dlam == 0, Dlam == 6],
    ):
        return show(Dlam * Ia**3 == T + dlam * Ia**3) and show(Ia**3 * (Dlam - dlam) == T)


# ---------------------------------------------------------------------------
# 3. First variation: the boundary identity and the O(p^4) preservation
# ---------------------------------------------------------------------------


@theorem
def the_first_variation_boundary_identity():
    """dW = [alpha(x_1).dx_1] - [alpha(x_0).dx_0] + dW_frame + T dE.  On the section the two
    endpoint momenta are the section data and T is the coefficient of dE.  Scalar content:
    T dE = dW - boundary - dW_frame, so T = (dW - boundary - dW_frame)/dE for dE != 0."""
    dW, boundary, dWf, T, dE = (unknown(v) for v in ("dW", "boundary", "dWf", "T", "dE"))
    with given(
        dE != 0,
        T * dE == dW - boundary - dWf,
        example=[dE == 1, dW == 1, boundary == 0, dWf == 0, T == 1],
    ):
        return show(dW == T * dE + boundary + dWf)


@theorem
def a_p4_scalar_correction_to_the_generating_function_gives_a_p4_time_error():
    """T = dW/dE.  Model W = W0 (1 + p^4 k) with |k| <= M and dW0/dE = T0, plus a remainder
    e = W0 p^4 (dk/dE) bounded by M T0 p^4.  Then |T - T0| = |T0 p^4 k + e| <= 2 M T0 p^4:
    a scalar O(p^4) relative error in W gives a scalar O(p^4) relative error in T."""
    T, T0, k, p4, M, e = (unknown(v) for v in ("T", "T0", "k", "p4", "M", "e"))
    with given(
        T0 > 0,
        p4 > 0,
        p4 <= 1,
        M > 0,
        k <= M,
        k >= -M,
        e <= M * T0 * p4,
        e >= -M * T0 * p4,
        T0 * (1 + p4 * k) + e == T,
        example=[T0 == 1, p4 == 1, M == 1, k == 0, T == 1, e == 0],
    ):
        return show(2 * M * T0 * p4 >= T - T0) and show(2 * M * T0 * p4 >= T0 - T)


@theorem
def the_j_derivative_gains_only_a_power_of_d_at_most_one():
    """t = d j with 0 < d <= 1.  A k-th j-derivative is d^k times the k-th t-derivative, and
    d^k <= 1 for every order k >= 1.  So a d-free C^9(t,z) bound is a d-free C^9(j,z) bound.
    Orders 1 to 9 shown (the C^9 range of the lemma)."""
    d = unknown("d")
    with given(d > 0, d <= 1, example=[d == 1]):
        ok = show(d <= 1)
        for k in range(2, 10):
            ok = ok and show(d**k <= d)
        return ok


# ---------------------------------------------------------------------------
# 4. The two charts: the squeeze and the p^4/d of the physical reading
# ---------------------------------------------------------------------------


@theorem
def the_ratio_of_the_twists_is_squeezed_by_three_halves_x():
    """x >= 0: 1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2."""
    x = unknown("x")
    with given(x >= 0):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


@theorem
def the_physical_chart_shift_is_p4_over_d_relative():
    """t_B = t + p^4 Theta/D with D = d s (t = d s in the band) and Theta >= c s of order one
    (chart-split section 3).  Then the relative shift x = p^4 Theta/D is comparable to p^4/d,
    from below: x >= c p^4/d.  That is the O(p^4/d) of the physical reading; the centred
    reading has no such factor."""
    p4, Th, D, d, s, x, c = (unknown(v) for v in ("p4", "Th", "D", "d", "s", "x", "c"))
    with given(
        p4 > 0,
        Th > 0,
        d > 0,
        s > 0,
        c > 0,
        d * s == D,
        x * D == p4 * Th,
        Th >= c * s,
        example=[p4 == 1, Th == 1, D == 1, d == 1, s == 1, x == 1, c == 1],
    ):
        return show(x * D == p4 * Th) and show(x * d * s >= c * p4 * s)


# ---------------------------------------------------------------------------
# 5. The frame one-form and the reduced-action scale
# ---------------------------------------------------------------------------


@theorem
def the_frame_one_form_contributes_relative_order_p4():
    """The frame angle per circuit is IOm = O(p^4) absolute (frame-term (B): -(3 pi nu/4) p^4
    + O(p^5)).  The leading circuit action is W ~ p^(-3) d^(-3/2) (the twist scale, note 185
    (5)).  So the frame contribution to W is relative p^4 / (p^(-3) d^(-3/2)) = p^7 d^(3/2),
    which is at most p^4 for 0 < p <= 1, 0 < d <= 1 (the d^(3/2) <= 1)."""
    p, q, rel = (unknown(v) for v in ("p", "q", "rel"))
    with given(
        p > 0,
        p <= 1,
        q > 0,
        q <= 1,
        rel == p**7 * q,
        example=[p == 1, q == 1, rel == 1],
    ):
        return show(rel <= p**4)


@theorem
def the_reduced_action_keeps_the_d_free_bound():
    """If the circuit action W, the trough action I Dlam and the outer action tp J each have
    d-free C^9 bounds, then so does Wred = W - I Dlam - tp J (algebra of C^9 norms combined by
    the triangle inequality).  A scalar model: ||W||, ||I Dlam||, ||tp J|| <= M implies
    ||Wred|| <= 3M, free of d."""
    M, w, iDL, oJ, wr, k = (unknown(v) for v in ("M", "w", "iDL", "oJ", "wr", "k"))
    with given(
        M > 0,
        w <= M,
        w >= -M,
        iDL <= M,
        iDL >= -M,
        oJ <= M,
        oJ >= -M,
        wr == w - iDL - oJ,
        example=[M == 1, w == 0, iDL == 0, oJ == 0, wr == 0, k == 0],
    ):
        return show(wr <= 3 * M) and show(wr >= -3 * M)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads of the tree's hand
    notes, or textbook Hamilton-Jacobi analysis."""
    return (
        sorry(
            "U-A (read): note 185 (1): U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u, u smooth with "
            "C^10 bounds free of p and d on a fixed complex tube through xi = 0; U free of the "
            "inner longitude.  Source of the weight-3 seed in the reduced action"
        )
        and sorry(
            "CHART (read): note 185 section 3: q0 = p^2 H^2/K and the frame (f, g, m) smooth in "
            "the slow state while |c| <= 1/2; q0 = 1 + O(p)"
        )
        and sorry(
            "N185-3 (read): note 185 section 3: with F omitted the slow flow at fixed psi is C^8 "
            "in the section data (t, z) with bounds free of p and d, through xi = 0; "
            "q0 - q_f = O(p^4); d psi/d chi = 1 + O(p^4)"
        )
        and sorry(
            "N185-4 (read): note 185 (3)-(4): e = e0 + p^4 W^3 g, W = W0 (1 + p^4 W0^2 k), g and "
            "k C^8-bounded, free of p and d"
        )
        and sorry(
            "HJ-REG (read, standard Hamilton-Jacobi made uniform): the F-free averaged return map "
            "has a two-point generating function W(t, z; j) that is C^9 in the section data "
            "uniformly in p and d, and its reduced part Wred = W - I Dlam - tp J has d-free C^9 "
            "bounds.  The boundary identity and the Kepler factoring that produce it are proved in "
            "md sections 2 and 3; the uniform-in-d C^9 bound is the read"
        )
    )


# Prints, on
#   uv run chemlean three_bodies/leaves/h4-k3-twist-scaled-two-point-action.chem.py
#
#     not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
#
# and `--sorries` lists exactly U-A, CHART, N185-3, N185-4, HJ-REG.
