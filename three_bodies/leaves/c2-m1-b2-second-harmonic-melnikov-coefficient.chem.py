"""Exact checks for the lemma c2-m1-b2-second-harmonic-melnikov-coefficient (channel (1), B2).

Joins by reading or by hand (no program checks them; they are listed in the md file, top):
  1. The quadrupole of an equal-mass circular binary is (3/4) cos 2(l - phi) + 1/4 (hand, md 1).
  2. Barker's law t = (Theta^3/2)(D + D^3/3), D = tan(phi/2) (textbook, recalled, not read).
  3. The contour shift to Im D = y in (0,1) and the dominated-convergence step (hand, md 4, 5).
  4. The pole at D = i is at the saddle, so a residue at it is not the answer (hand, md 3).
  5. Gaussian integrals J_n over the line Im t = -1 (md 4); only the recursion is checked here.
No outside source is used for any number. No float in this file. Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *


class G:
    """Gaussian rational a + b i, exact."""

    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def inv(s):
        n = s.a * s.a + s.b * s.b
        return G(s.a / n, -s.b / n)

    def __pow__(s, k):
        out = G(1)
        base = s if k >= 0 else s.inv()
        for _ in range(abs(k)):
            out = out * base
        return out

    def __eq__(s, o):
        o = o if isinstance(o, G) else G(o)
        return s.a == o.a and s.b == o.b


I = G(0, 1)
SAMPLES_D = (Q(1, 3), Q(-2, 5), Q(7, 2), Q(0), Q(-9, 4))
SAMPLES_TH = (Q(1), Q(3, 2), Q(5))
SAMPLES_DELTA = (G(Q(1, 3), Q(-1, 2)), G(-2, Q(1, 5)), G(Q(3, 7), -1), G(0, Q(-1, 3)))


@theorem
def parabola_radius_and_barker_rate_in_the_variable_D():
    """With D = tan(phi/2): cos phi = (1-D^2)/(1+D^2), so 1 + cos phi = 2/(1+D^2) and
    R = Theta^2 (1+D^2)/2. The angular momentum law dphi/dt = Theta/R^2 with
    dphi = 2 dD/(1+D^2) gives dt/dD = R^2 (2/(1+D^2))/Theta = (Theta^3/2)(1+D^2),
    which is the derivative of Barker's t = (Theta^3/2)(D + D^3/3). Exact at samples."""
    for D in SAMPLES_D:
        for th in SAMPLES_TH:
            R = th * th / (1 + (1 - D * D) / (1 + D * D))
            if R != th * th * (1 + D * D) / 2:
                return False
            if R * R * 2 / (1 + D * D) / th != th**3 * (1 + D * D) / 2:
                return False
            # d/dD of (Theta^3/2)(D + D^3/3)
            if th**3 / 2 * (1 + D * D) != th**3 / 2 * (1 + 3 * D * D / 3):
                return False
    return True


@theorem
def the_second_harmonic_integrand_is_a_pure_pole_of_order_four():
    """R^-3 dt/dD exp(-2 i phi) = (4/Theta^3) (1 + iD)^-4, using exp(i phi) = (1+iD)/(1-iD)
    and 1 + D^2 = (1-iD)(1+iD). Exact at Gaussian-rational samples D (also off the real line,
    as the contour shift needs). Also for k = 1 and the quadrupole: (1-iD)^(k-2)(1+iD)^(-k-2)."""
    for D in SAMPLES_DELTA + tuple(G(d) for d in SAMPLES_D):
        for th in SAMPLES_TH:
            one_plus = G(1) + D * D
            if one_plus == G(0):
                continue
            R = G(th * th / 2) * one_plus
            dt = G(th**3 / 2) * one_plus
            ph = ((G(1) - I * D) * (G(1) + I * D).inv()) ** 2  # exp(-2 i phi)
            lhs = (R**-3) * dt * ph
            if not (lhs == G(4 / th**3) * (G(1) + I * D) ** -4):
                return False
            for k in (1, 2, 3):
                phk = ((G(1) - I * D) * (G(1) + I * D).inv()) ** k
                if not ((R**-3) * dt * phk == G(4 / th**3) * (G(1) - I * D) ** (k - 2) * (G(1) + I * D) ** (-k - 2)):
                    return False
    return True


@theorem
def phase_about_the_saddle_is_minus_two_thirds_minus_delta_squared_plus_cubic():
    """With D = i + delta: i (D + D^3/3) = -2/3 - delta^2 + i delta^3/3, an exact identity
    (so the cubic term is the only correction to the Gaussian). Also 1 + iD = i delta and
    1 - iD = 2 - i delta, hence for k = 2 the prefactor is exactly delta^-4."""
    for d in SAMPLES_DELTA:
        D = I + d
        if not (I * (D + D * D * D * Q(1, 3)) == G(Q(-2, 3)) - d * d + I * d * d * d * Q(1, 3)):
            return False
        if not (G(1) + I * D == I * d) or not (G(1) - I * D == G(2) - I * d):
            return False
        if not ((G(1) + I * D) ** -4 == d**-4):
            return False
    return True


@theorem
def real_part_of_the_phase_on_a_horizontal_line_is_minus_lambda_y_minus_x2_y_plus_y3_over_3():
    """For D = x + i y: Re[i (D + D^3/3)] = -(y + x^2 y - y^3/3). It is <= -(y - y^3/3), and
    y - y^3/3 <= 2/3 on 0 <= y <= 1 with equality only at y = 1 (the saddle); so a line with
    0 < y < 1 is a legal contour: Gaussian decay in x, and no pole crossed. Exact at samples,
    plus the monotonicity of y - y^3/3 on [0,1] (derivative 1 - y^2 >= 0)."""
    for x in SAMPLES_D:
        for y in (Q(1, 10), Q(1, 2), Q(9, 10), Q(99, 100)):
            D = G(x, y)
            re = (I * (D + D * D * D * Q(1, 3))).a
            if re != -(y + x * x * y - y**3 / 3):
                return False
            if not (y - y**3 / 3 < Q(2, 3)):
                return False
    return all((1 - y * y) >= 0 for y in (Q(k, 100) for k in range(101)))


@theorem
def gaussian_pole_integrals_by_the_recursion_J_n_equals_minus_2_over_n_minus_1_J_n_minus_2():
    """J_n = integral over Im s = -eps of s^-n exp(-s^2) ds. From d/ds (s^(1-n) e^(-s^2)) =
    (1-n) s^-n e^(-s^2) - 2 s^(2-n) e^(-s^2): J_n = -2 J_(n-2)/(n-1). Seeds: J_0 = sqrt(pi),
    J_1 = i pi (half residue, contour below the pole). In units of sqrt(pi) for even n:
    J_2 = -2, J_4 = 4/3, J_6 = -8/15; J_3 = -J_1 = -i pi."""
    j = {0: Q(1)}
    for n in range(2, 12, 2):
        j[n] = Q(-2, n - 1) * j[n - 2]
    return j[2] == -2 and j[4] == Q(4, 3) and j[6] == Q(-2, 5) * Q(4, 3)


@theorem
def the_first_correction_is_minus_pi_over_three_lambda_and_is_not_zero():
    """K(lambda) = int delta^-4 e^(lambda(-delta^2 + i delta^3/3)) d delta. The cubic term at
    first order is (i lambda/3) J_1(lambda) with int delta^-1 e^(-lambda delta^2) = i pi: product
    (i lambda/3)(i pi) = -pi lambda/3. Relative to K_0 = (4/3) sqrt(pi) lambda^(3/2) this is
    -(sqrt(pi)/4) lambda^(-1/2). Exact rational part: (-1/3)/(4/3) = -1/4."""
    return Q(-1, 3) / Q(4, 3) == Q(-1, 4)


@theorem
def hexadecapole_to_quadrupole_ratio_constants():
    """Equal masses at +-q/2: weights m a^2/2 (l=2) and m a^4/8 (l=4), ratio a^2/4. cos 2g
    coefficients in P_2, P_4: 3/4 and 5/16. Leading pole integrals (md 6): J4/J2 = (2/5) Omega/Theta
    from (32/15)/(16/3) = 2/5. Product (1/4)(5/16)/(3/4)(2/5) = 1/24."""
    p2 = Q(35 * 4, 8) - Q(30, 2)  # cos^4 -> 4/8 cos 2g, cos^2 -> 1/2 cos 2g
    return p2 / 8 == Q(5, 16) and Q(32, 15) / Q(16, 3) == Q(2, 5) and Q(1, 4) * Q(5, 16) / Q(3, 4) * Q(2, 5) == Q(1, 24)


@theorem
def contour_shift_and_dominated_convergence_for_the_leading_term():
    """K(lambda) = lambda^(3/2) (4 sqrt(pi)/3 + O(lambda^(-1/2))): contour Im delta = -1/sqrt(lambda),
    bound |integrand| <= e exp(-x^2/2)|t|^-4, |e^w - 1| <= |w| max(1, e^Re w). Hand proof, md 5."""
    return sorry("analytic estimate of the remainder on the shifted line, md section 5; checked by float only")


@theorem
def full_potential_is_quadrupole_plus_relative_O_one_over_Theta():
    """The l >= 4 multipoles enter the second harmonic with relative size a^2 Omega/(24 Theta);
    all odd l are 0 at equal masses. The sum over l with the true Hamiltonian, and the
    passage from the Melnikov integral to the actual splitting, are not shown here."""
    return sorry("uniform control of the multipole sum l >= 4 and of the passage to the true splitting, md 6, 8")
