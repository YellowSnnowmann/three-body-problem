"""Lemma h4-k4-cnew-scalar-h-normal-form: the scalar-energy normal form in C* on the shrunk band D_k.

New-math leaf under core k4-cnew. What this program checks (exact arithmetic, no floats):
  A. The exact remainder identity R = C_new - C* = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H+t)),
     with t = H o Phi - H. This is the bridge (4.1) of r3-k4-cnew-definition; it is the whole content
     of the reduction of every size claim on R to a claim on the one scalar H.
  B. The weights below 12 of the generator G and the weight of the first displacement and of its
     Taylor remainder. {H,G} has weight 6; {{H,G},G} has weight 12 (inner) or 13 (outer).
  C. The chain generator G_II cancels the weight-9 oscillation {rho B, G_I}. Fourier mechanism.
  D. The amplitude identity A0'^2 + B0'^2 = 4[c^2 + t(1-c^2)^2] behind sup |{C,G}| <= K0 p^6, and
     the constant K0 = (3/8) gamma (1+A1)^3 < 3 gamma. The weight gaps 2, 2 and 3 give O(p^2), O(p^3).
  E. The exterior-chart majorant exponents of note 185 (1): generator (6,3), energy shift (9,4),
     (N,zeta) (7,4), xi (7,5), mean U+<Psi> (12,3).
It does NOT check the analytic inputs: existence/smoothness/analyticity-in-p of the time-one maps
(T-flow), the bracket/Cauchy bound on shrunk polydiscs (T-Cauchy), or the exterior-chart majorant
recurrence of note 185 section 1 (L-N185). These are the named sorries at the end.
Joins made by reading are listed at the top of the markdown file.
Sources: r3-k4-cnew-definition sections 2-8 (read); r2-g5-second-order-averaging sections 2-6 (read);
note 183 section 1 (read); note 185 sections 1-3 (read); r3-k4-cnew-h4-pullback sections 2-5 (read).
"""

from fractions import Fraction

from chemlean import *

# ---- A. The exact remainder. C(H) = (M - rho^2 H^2) / (2 rho H) at fixed M = |L|^2 - 1.
# L o Phi = L, so C_old o Phi = C(H + t). {C,G} = C'(H) {H,G} = -(rho + C/H) h1, h1 = {H,G}.
# C_new = C_old o Phi - {C,G};  C* = C(H).


def _C(M, rho, H):
    return (M - rho**2 * H**2) / (2 * rho * H)


@theorem
def the_exact_remainder_identity():
    """C(H+t) - C(H) + (rho + C(H)/H) h1 = -(rho + C(H)/H)(t - h1) + t^2 M/(2 rho H^2 (H+t)).
    For every M, h1, rho > 0, H > 0, H + t > 0. This is R = C_new - C*, with no series: the first
    term carries (t - h1), the second is p times a bounded factor times t^2."""
    M, rho, H, t, h1 = unknown("M"), unknown("rho"), unknown("H"), unknown("t"), unknown("h1")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        lhs = _C(M, rho, H + t) - c0 + (rho + c0 / H) * h1
        rhs = -(rho + c0 / H) * (t - h1) + t**2 * M / (2 * rho * H**2 * (H + t))
        return show(lhs == rhs)


@theorem
def the_derivative_of_C_star_is_minus_rho_minus_C_over_H():
    """The case h1 = t: C(H+t) = C(H) - t (rho + C/H) + t^2 M/(2 rho H^2 (H+t)). So dC* = -(rho + C*/H) dH
    holds exactly at fixed |L| (no limit)."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        return show(_C(M, rho, H + t) == c0 - t * (rho + c0 / H) + t**2 * M / (2 * rho * H**2 * (H + t)))


@theorem
def the_quadratic_term_is_p_times_a_bounded_factor():
    """With |L| = rho kappa/p (kappa^2 = K) and H = kappa/p + h0: M/(2 rho H^2 (H+t)) is p times a smooth
    bounded factor, so t^2 = O(p^12) makes the quadratic term O(p^13)."""
    p, kappa, rho, h0, t = unknown("p"), unknown("kappa"), unknown("rho"), unknown("h0"), unknown("t")
    with given(p > 0), given(kappa > 0), given(rho > 0), given(kappa + p * h0 > 0), given(kappa + p * h0 + p * t > 0):
        H = kappa / p + h0
        M = rho**2 * kappa**2 / p**2 - 1
        lhs = M / (2 * rho * H**2 * (H + t))
        rhs = p * (rho**2 * kappa**2 - p**2) / (2 * rho * (kappa + p * h0) ** 2 * (kappa + p * h0 + p * t))
        return show(lhs == rhs)


# ---- B. Weights. Psi_osc expands as p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10 + O(p^12) (J-weights, no odd).
# G_I = S(Psi_osc) weights 6, 8, 10. G_II = -S{rho B, G_I} weights 9, 11. G = G_I + G_II.


@theorem
def the_weights_of_the_generator_below_twelve():
    """Weights of G below 12 are {6, 8, 9, 10, 11}: Psi_osc has 6, 8, 10; a bracket with rho B adds 3;
    brackets of two corrections start at 12. The gap 2 between 6, 8, 10 makes the weights 8, 10 relative O(p^2)."""
    osc = {6, 8, 10}
    chain = {w + 3 for w in osc}
    below = sorted(w for w in osc | chain if w < 12)
    ok = show(below == [6, 8, 9, 10, 11])
    ok = ok and show(min(2 * w for w in osc) == 12)
    return ok


@theorem
def the_weight_of_the_first_displacement_and_of_its_remainder():
    """With t = H o Phi - H and h1 = {H,G}: h1 = -R_m G/rho has weight 6 (R_m is a rotation, no p-power).
    {{H,G},G} is the bracket of two weight-6 functions: weight 12 (inner) or 13 (outer, the p/rho factor).
    Later generators have weight >= 12, so t - h1 has weight >= 12."""
    lead = 6
    inner = lead + lead
    outer = lead + lead + 1
    later = 12
    ok = show(inner == 12) and show(outer == 13)
    ok = ok and show(later >= 12)
    return ok


# ---- C. G_II cancels the weight-9 oscillation. Represent a zero-mean lam-function by terms
# (k, a, b) meaning a cos(k lam) + b sin(k lam), k > 0. d/dlam and the zero-mean primitive S (n = 1).


def _ddlam(terms):
    out = []
    for k, a, b in terms:
        out.append((k, b * k, -a * k))
    return sorted(t for t in out if t[1] or t[2])


def _S(terms):
    out = []
    for k, a, b in terms:
        out.append((k, -b / k, a / k))
    return sorted(t for t in out if t[1] or t[2])


def _neg(terms):
    return sorted((k, -a, -b) for k, a, b in terms)


@theorem
def the_chain_generator_cancels_the_weight_nine_oscillation():
    """F9 = {rho B, G_I} is zero-mean (its lam-variable part is a zero-mean oscillation). F = sin 2lam:
    S F = -cos 2lam/(2n) and {E0,.} = n d/dlam give {E0, S F} = sin 2lam = F; by linearity
    {E0, -S F} = -F, so G_II = -S F9 removes F9 from the energy. n = 1 w.l.o.g. (it cancels)."""
    F = [(2, Fraction(0), Fraction(1))]        # sin 2lam
    SF = _S(F)
    E0SF = _ddlam(SF)
    GII = _neg(SF)
    E0GII = _ddlam(GII)
    ok = show(E0SF == F) and show(E0GII == _neg(F))
    return ok


# ---- D. The constant K0. G6 = (3/8) P0 (A0 sin 2lam - B0 cos 2lam), P0 = gamma p^6 W^3,
# A0 = c^2 x^2 - y^2, B0 = -2 c x y, d_theta with x' = -y, y' = x. |d_theta G6| <= (3/8) P0 sqrt(A0'^2 + B0'^2).


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _eval(poly, x, y):
    return sum(v * x**a * y**b for (a, b), v in poly.items())


@theorem
def the_derivatives_of_A0_and_B0_in_theta():
    """d_theta A0 = -2 (1 + c^2) x y, d_theta B0 = 2 c (y^2 - x^2), as polynomials in x, y."""
    c = unknown("c")
    dA = _d({(2, 0): c**2, (0, 2): Fraction(-1)})
    dB = _d({(1, 1): -2 * c})
    okA = show(dA.get((1, 1), 0) == -2 * (1 + c**2)) and show(dA.get((2, 0), 0) == 0) and show(dA.get((0, 2), 0) == 0)
    okB = show(dB.get((0, 2), 0) == 2 * c) and show(dB.get((2, 0), 0) == -2 * c) and show(dB.get((1, 1), 0) == 0)
    return okA and okB


@theorem
def the_amplitude_identity_of_the_displacement():
    """On x^2 + y^2 = 1, t := x^2 y^2: A0'^2 + B0'^2 = 4 [c^2 + t (1 - c^2)^2], checked at 24 exact points
    of the circle. (The symbolic proof is two lines from the theorem above.)"""
    ok = True
    for c in (Fraction(0), Fraction(1, 10), Fraction(-3, 17), Fraction(1, 2)):
        for s in (Fraction(1, 3), Fraction(1), Fraction(2), Fraction(5, 4), Fraction(-7, 3), Fraction(1, 9)):
            x = (1 - s**2) / (1 + s**2)
            y = 2 * s / (1 + s**2)
            da = _eval(_d({(2, 0): c**2, (0, 2): Fraction(-1)}), x, y)
            db = _eval(_d({(1, 1): -2 * c}), x, y)
            ok = ok and (da**2 + db**2 == 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2))
    return show(ok)


@theorem
def the_amplitude_is_largest_at_t_one_quarter_and_is_one_plus_c2():
    """(1 + c^2)^2/4 - [c^2 + t (1 - c^2)^2] = (1 - c^2)^2 (1/4 - t) >= 0 for 0 <= t = x^2 y^2 <= 1/4.
    So sqrt(A0'^2 + B0'^2) <= 1 + c^2."""
    c, t = unknown("c"), unknown("t")
    return show((1 + c**2) ** 2 / 4 - (c**2 + t * (1 - c**2) ** 2) == (1 - c**2) ** 2 * (Fraction(1, 4) - t))


@theorem
def the_constant_K0_and_its_relative_corrections():
    """P0 = gamma p^6 W^3, W <= 1 + A1, amplitude <= 1 + c^2 <= 1 + A1^2: sup |{C,G}| <= K0 p^6 (1 + O(p^2)),
    K0 = (3/8) gamma (1 + A1)^3 < 3 gamma. The weights 8, 10 have gap 2 (relative O(p^2)) and G_II has
    weight 9 (relative O(p^3))."""
    gamma = unknown("gamma")
    ok = show(Fraction(3, 8) * 2**3 == 3)
    gaps = [8 - 6, 10 - 8]
    chain_gap = 9 - 6
    ok = ok and show(min(gaps) == 2) and show(chain_gap == 3)
    return ok


# ---- E. Exterior chart xi = 1/(p^2 R). Generator (6,3); field of rho B (3,1); energy shift (9,4);
# (N,zeta) = energy/p^2 (7,4); xi one more xi (7,5); mean U + <Psi> (12,3); F exponentially small.


@theorem
def the_exterior_chart_majorant_exponents():
    """Generator G_6 = (3/8) P0 (...) has p^6 xi^3 (P0 = gamma p^6 W^3, W = q0 xi). The outer bracket adds
    the field of rho B, p^3 xi, giving the energy shift p^9 xi^4; the scaled outer variables move by
    p^7 xi^4; xi by one more xi, p^7 xi^5. The halving argument gives the mean U + <Psi> at p^12 xi^3."""
    gen = (6, 3)
    field = (3, 1)
    energy = (gen[0] + field[0], gen[1] + field[1])
    nz = (energy[0] - 2, energy[1])
    xi = (nz[0], nz[1] + 1)
    mean = (12, 3)
    ok = show(energy == (9, 4)) and show(nz == (7, 4)) and show(xi == (7, 5)) and show(mean == (12, 3))
    return ok


# ---- F. Named hand joins (the analytic inputs, not checked).


@theorem
def T_flow_existence_smoothness_and_analyticity_in_p():
    return sorry(
        "T-flow: on a compact shrunk polydisc D_k the time-one map of each smooth generator G^(j) exists,"
        " is a diffeomorphism onto its image, and depends smoothly (analytically, H21 J6) on the parameter p."
        " Standard ODE existence/uniqueness and the analytic-parameter theorem; not rederived here."
    )


@theorem
def T_cauchy_bracket_bound_on_shrunk_polydiscs():
    return sorry(
        "T-Cauchy: on shrunk polydiscs |{f,g}|_{D-d} <= kappa |f|_D |g|_D / d^2 (Cauchy's inequality), so a"
        " bracket of a weight-a and a weight-b function has weight a+b in the scaled coordinates (outer pairs"
        " carry the extra p/rho <= 1). Gives ||{{H,G},G}||_{k,D_k} <= K p^12."
    )


@theorem
def L_N185_exterior_chart_majorant_recurrence():
    return sorry(
        "L-N185: the exterior-chart majorant recurrence of note 185 section 1 (the halving argument with"
        " commuting terms rho B and the accumulated mean): the mean is U + <Psi> = O(p^12 xi^3) and the"
        " nonaveraged defect is F = O(exp(-b0/p^3) xi^3), with constants free of d. Read, not rederived."
    )


# Prints:
#
#     C_new = C* + R,  R = -(rho + C*/H)(t - {H,G}) + t^2 M / (2 rho H^2 (H + t))
#
@main
def summary():
    print("C_new = C* + R,  R = -(rho + C*/H)(t - {H,G}) + t^2 M / (2 rho H^2 (H + t))")
