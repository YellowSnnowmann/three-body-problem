"""Scalar checks for lemma r3-k3-twist-chart-split (see r3-k3-twist-chart-split.md).

Joins by reading or by hand, not checked here:
  R1  Note 185 (1): E = -1/(2 I^2) + rho B + U + F in the transformed chart, U = -<Psi> + O(p^12 xi^3),
      F = O(exp(-b0/p^3) xi^3), bounds with derivatives after extracting xi^3.  Read.  Named sorry U-A.
  R2  Note 185 section 2: the changes of N, zeta, xi are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives.
      Read.  Named sorry CHG.
  R3  Note 95 section 1: Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R], lambda = gamma/nu,
      B = |V|^2/2 - K/R.  Read.  The Legendre expansion of 1/|Y + s q| is standard (by hand).
  R4  Note 183 section 2: N = x f + y g, k = c m + l f, so k.N = l x; c = sigma p + O(p^2); b = O(p^2).  Read.
  R5  Mean over a circle of cos^2 is 1/2, of sin cos is 0; the eccentric correction to <q q> is even in b
      (rotation by pi maps b to -b and q q to itself), hence O(|b|^2).  By hand.
  R6  Note 185 (5) for part (a): named sorries N185-3, N185-4.  Read, not rederived.
  R7  C^8 of (1 + x)^(3/2) - 1 in j when ||x||_C8 <= C p^4/d <= M: Faa di Bruno, by hand.
Named sorries (listed by --sorries): N185-3, N185-4, U-A, CHG.
This file proves no dynamics.  Floats are not used.
"""

from chemlean import *


@theorem
def the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change():
    """Exact identity.  p^2 D = -1/(2 I^2) - E (definition of D, note 185 section 1), E = -1/(2 I^2) + rho B + U + F
    (note 185 (1), transformed chart), p^2 D_B = -rho B_phys (definition).  Then
    p^2 (D_B - D) = U + F + rho (B - B_phys).  Here k stands for 1/(2 I^2), rB for rho B, rBp for rho B_phys."""
    E, k, rB, rBp, U, F, p2, D, DB = (unknown(v) for v in ("E", "k", "rB", "rBp", "U", "F", "p2", "D", "DB"))
    with given(
        p2 > 0,
        p2 * D == -k - E,
        E == -k + rB + U + F,
        p2 * DB == -rBp,
        example=[p2 == 1, D == 0, DB == 0, E == 0, k == 0, rB == 0, U == 0, F == 0, rBp == 0],
    ):
        return show(p2 * (DB - D) == U + F + (rB - rBp))


@theorem
def the_dipole_cancels_and_the_quadrupole_coefficient_is_nu():
    """Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R].  With 1/|Y + s q| = iR - s n iR^2 + s^2 P iR^3
    + s^3 O iR^4 + ... (n = N.q, P = r^2 P2, O = r^3 P3, iR = 1/R), alpha + beta = 1 gives:
    monopole and dipole cancel, the quadrupole coefficient is alpha beta = nu, the octupole one is nu (beta - alpha)
    (as the theorem states, with O as defined).  So Psi = gamma r^2 P2/R^3 + gamma delta' r^3 P3/R^4 + ... (lambda nu = gamma)."""
    a, b, iR, n, P, O = (unknown(v) for v in ("a", "b", "iR", "n", "P", "O"))
    with given(a + b == 1, example=[a == exact("1/2"), b == exact("1/2"), iR == 1, n == 0, P == 0, O == 0]):
        s1, s2 = b, -a
        sum_ = a * (iR - s1 * n * iR**2 + s1**2 * P * iR**3 + s1**3 * O * iR**4) + b * (
            iR - s2 * n * iR**2 + s2**2 * P * iR**3 + s2**3 * O * iR**4
        )
        return show(sum_ - iR == a * b * P * iR**3 + a * b * (b - a) * O * iR**4)


@theorem
def the_circular_mean_of_the_quadrupole():
    """For q = a (cos L e1 + sin L e2), the mean of (q.N)^2 over L is (a^2/2)(n1^2 + n2^2) (R5), with
    n1^2 + n2^2 + n3^2 = 1, n3 = k.N.  Then <r^2 P2(q.N/r)> = (3/2) <(q.N)^2> - a^2/2 = (a^2/4)(1 - 3 n3^2)."""
    a2, n1, n2, n3, m = (unknown(v) for v in ("a2", "n1", "n2", "n3", "m"))
    with given(
        n1 * n1 + n2 * n2 + n3 * n3 == 1,
        m == a2 / 2 * (n1 * n1 + n2 * n2),
        example=[n1 == 1, n2 == 0, n3 == 0, a2 == 1, m == exact("1/2")],
    ):
        return show(exact("3/2") * m - a2 / 2 == a2 / 4 * (1 - 3 * n3 * n3))


@theorem
def at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four():
    """At the section x = cos theta = +-1 (theta = 0 or pi), k.N = l x with l^2 = 1 - c^2 (R4).  So
    U_lead = -<Psi>_quad = gamma a^2 (3 l^2 x^2 - 1)/4 * iR^3 = gamma a^2 (2 - 3 c^2)/4 * iR^3."""
    g, a2, l, x, c, iR = (unknown(v) for v in ("g", "a2", "l", "x", "c", "iR"))
    with given(x * x == 1, l * l == 1 - c * c, example=[x == 1, l == 1, c == 0, g == 1, a2 == 1, iR == 1]):
        return show(-g * a2 / 4 * (1 - 3 * (l * x) ** 2) * iR**3 == g * a2 * (2 - 3 * c * c) / 4 * iR**3)


@theorem
def theta_leading_term_and_the_eccentricity_shift_of_scaled_secular():
    """iR = p^2 xi, xi = W/q0.  U_lead = g a2 (2 - 3c^2)/4 p^6 W^3/q0^3 =: p^6 Th, so
    Th = g a2 (2 - 3 c^2) W^3/(4 q0^3).  Cross-check with note 185 (3): the shift e0^2 - e^2 = 2 q0 U/(rho K p^2)
    equals (nu/2) a2 (2 - 3 c^2) p^4 W^3/q0^2, which at a2 = 1, c = 0, q0 = 1 is nu p^4 W^3: the J2 of
    scaled-secular 4.1 and 4.4.  Uses rho K nu = gamma (note 183)."""
    g, a2, c, p2, W, q0, Th, U, rK, nu, sh = (
        unknown(v) for v in ("g", "a2", "c", "p2", "W", "q0", "Th", "U", "rK", "nu", "sh")
    )
    with given(
        q0 > 0,
        p2 > 0,
        rK > 0,
        rK * nu == g,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        U == p2**3 * Th,
        sh * rK * p2 == 2 * q0 * U,
        example=[g == 1, a2 == 1, c == 0, p2 == 1, W == 1, q0 == 1, Th == exact("1/2"), U == exact("1/2"), rK == 1, nu == 1, sh == 1],
    ):
        lead = nu / 2 * a2 * (2 - 3 * c * c) * p2**2 * W**3
        s1 = show(sh * rK * p2 * q0**2 == 2 * q0**3 * p2**3 * Th)
        s2 = show(sh * rK * p2 * q0**2 == p2**3 * g * a2 * (2 - 3 * c * c) * W**3 / 2)
        s3 = show(sh * rK * p2 * q0**2 == lead * rK * p2)
        return s1 and s2 and s3 and show(sh * q0**2 == lead, using=[sh * rK * p2 * q0**2 == lead * rK * p2])


@theorem
def theta_over_d_is_nu_w_cubed_over_q0_squared_one_minus_e0_squared():
    """1 - e0^2 = u2 with u2 rho K = 2 q0 D (note 185 (3), U omitted).  With 4 q0^3 Th = g a2 (2 - 3c^2) W^3 and
    rho K nu = g:  Th u2 = nu a2 (2 - 3c^2) W^3 D/(2 q0^2).  At a2 = 1, c = 0, q0 = 1 this is nu W^3 D."""
    g, a2, c, W, q0, Th, rK, nu, u2, D = (unknown(v) for v in ("g", "a2", "c", "W", "q0", "Th", "rK", "nu", "u2", "D"))
    with given(
        q0 > 0,
        rK > 0,
        rK * nu == g,
        u2 * rK == 2 * q0 * D,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        example=[g == 1, a2 == 1, c == 0, W == 1, q0 == 1, Th == exact("1/2"), rK == 1, nu == 1, u2 == 1, D == exact("1/2")],
    ):
        return show(2 * q0**2 * Th * u2 * rK == nu * a2 * (2 - 3 * c * c) * W**3 * D * rK) and show(
            2 * q0**2 * Th * u2 == nu * a2 * (2 - 3 * c * c) * W**3 * D
        )


@theorem
def the_outer_energy_change_is_order_p_squared_times_the_displacements():
    """B = p^2 (zeta^2/2 - K xi) in the scaled outer variables (V = p zeta, R = 1/(p^2 xi)); written on one
    component.  B_phys - B = p^2 (zeta dz + dz^2/2 - K dx) exactly.  With dz = O(p^7 xi^4), dx = O(p^7 xi^5)
    (CHG) this is O(p^9 xi^4), i.e. O(p^3) after division by p^6."""
    p2, z, dz, K, xi, dx = (unknown(v) for v in ("p2", "z", "dz", "K", "xi", "dx"))
    B = p2 * (z * z / 2 - K * xi)
    Bp = p2 * ((z + dz) ** 2 / 2 - K * (xi + dx))
    with given(p2 > 0, example=[p2 == 1, z == 0, dz == 0, K == 1, xi == 0, dx == 0]):
        return show(Bp - B == p2 * (z * dz + dz * dz / 2 - K * dx))


@theorem
def the_theta_is_bounded_below_near_periapsis():
    """Near periapsis cos(psi) >= 0, 0 <= e <= 1, so W = 1 + e cos psi >= 1.  With c^2 <= 1/3 (c = O(p)),
    a2 > 0, g > 0, q0 > 0:  4 q0^3 Th = g a2 (2 - 3c^2) W^3 >= g a2.  So Th > 0, not identically zero."""
    e, cp, W, g, a2, c, q0, Th = (unknown(v) for v in ("e", "cp", "W", "g", "a2", "c", "q0", "Th"))
    with given(
        e >= 0, e <= 1, cp >= 0, cp <= 1, W == 1 + e * cp, g > 0, a2 > 0, q0 > 0, 3 * c * c <= 1,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        example=[e == 0, cp == 0, W == 1, g == 1, a2 == 1, c == 0, q0 == 1, Th == exact("1/2")],
    ):
        return show(W >= 1) and show(W**3 >= 1) and show(2 - 3 * c * c >= 1) and show(4 * q0**3 * Th >= g * a2)


@theorem
def the_centred_twist_differs_from_omega_zero_by_an_exact_scalar():
    """(a). h = p^2 t/2, I = Iinf + 2h, D I^2 Iinf^2 = t (Iinf + h)  [D = t (I+Iinf)/(2 I^2 Iinf^2)].
    The ratio c = I^-3 (t/D)^(3/2) satisfies c^2 (Iinf + h)^3 = Iinf^6, i.e. c = Iinf^(3/2) (1 + p^2 t/(2 Iinf))^(-3/2).
    Shown as the cube of the hypothesis."""
    D, I, Ii, t, h = (unknown(v) for v in ("D", "I", "Ii", "t", "h"))
    with given(D > 0, I > 0, Ii > 0, t > 0, h > 0, I == Ii + 2 * h, D * I**2 * Ii**2 == t * (Ii + h)):
        return show(D**3 * I**6 * Ii**6 == t**3 * (Ii + h) ** 3)


@theorem
def the_ratio_of_the_twists_is_squeezed_by_three_halves_x():
    """x = p^4 Th/D >= 0, R = (D_B/D)^(3/2) = (1 + x)^(3/2).  Squared: (1 + 3x/2)^2 <= (1+x)^3 <= (1 + 3x/2 + 3x^2/8)^2."""
    x = unknown("x")
    with given(x >= 0):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


@theorem
def the_attained_coefficient_is_the_derivative_of_the_secular_period():
    """Cross-check with scaled-secular E1: (3/2) W0^3 u^-2 times J_2 = 2 pi u^-3 is 3 pi W0^3 u^-5 (term A there).
    Scalar part (pi dropped): (3/2) W0^3 w^2 * 2 w^3 = 3 W0^3 w^5, w = 1/u."""
    w, u, W0 = (unknown(v) for v in ("w", "u", "W0"))
    with given(u > 0, w * u == 1, example=[u == 1, w == 1, W0 == 1]):
        return show(exact("3/2") * W0**3 * w**2 * 2 * w**3 == 3 * W0**3 * w**5)


@theorem
def the_chart_shift_in_t_is_comparable_to_the_shift_in_d():
    """D' in [1/2, 2] on the band and D' (t_B - t) = D_B - D = S >= 0 (mean value theorem).  Then 0 <= t_B - t <= 2 S."""
    Dp, tb, t, S = (unknown(v) for v in ("Dp", "tb", "t", "S"))
    with given(Dp >= exact("1/2"), Dp <= 2, S >= 0, Dp * (tb - t) == S, example=[Dp == 1, tb == 0, t == 0, S == 0]):
        return show(tb - t <= 2 * S) and show(tb - t >= 0)


@theorem
def the_two_bands_nest_when_the_shift_is_at_most_half_d():
    """With t <= t_B <= t + 2S and 2S <= d/2:  d <= t_B <= 6d gives d/2 <= t <= 6d, and d <= t <= 6d gives
    d <= t_B <= 13d/2.  (J-band, shown for this range.)"""
    t, tb, S, d = (unknown(v) for v in ("t", "tb", "S", "d"))
    with given(d > 0, S >= 0, t <= tb, tb <= t + 2 * S, 4 * S <= d, example=[d == 1, S == 0, t == 1, tb == 1]):
        with given(d <= tb, tb <= 6 * d):
            first = show(t >= d / 2) and show(t <= 6 * d)
        with given(d <= t, t <= 6 * d):
            second = show(tb >= d) and show(2 * tb <= 13 * d)
        return first and second


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them."""
    return (
        sorry(
            "N185-3: note 185 section 3, read not rederived: with F omitted the slow variables at fixed psi are "
            "smooth in the section data (t, z), bounded t-derivatives through t = 0, q0 - q_f = O(p^4)"
        )
        and sorry("N185-4: note 185 (3)-(4), read not rederived: e - e0 = p^4 W^3 g, g smooth, e0 the energy root")
        and sorry(
            "U-A: note 185 (1), read not rederived: U = -<Psi> + O(p^12 xi^3) and F = O(exp(-b0/p^3) xi^3), "
            "smooth with bounded derivatives on a smaller fixed domain after extracting xi^3"
        )
        and sorry(
            "CHG: note 185 section 2, read not rederived: the changes of N, zeta, xi between the physical and "
            "transformed charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives"
        )
    )
