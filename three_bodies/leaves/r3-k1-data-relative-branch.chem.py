"""K1 round 3: the branch of the weights lemma on a tube of RELATIVE width, scalar part, exact.

The tube: |zeta| <= sigma Rq0, |eta| <= sigma |y|, |y| >= r0, |t| <= t*, sigma = 1/24, t* = r0/(20 Rq0).

What this program checks, in exact rational arithmetic (no floats):

  * the chain of constants: 2 s + s^2 <= 49/576 at s = 1/24; 1 - 49/576 = 527/576; the factor (1+s)^2 = 625/576;
  * with u = t* Rq0 / r0 = 1/20: the bound on |w_c| is (625/527)(2u + u^2) = 0.1215.. <= 1/7;
  * (6/7)^(-1/2) < 1.09 (compare squares), (527/576)^(-1/2) < 1.05, and 1.09 + 1 < 2.1 (the |F| bound);
  * u = 1/20 is not sharp: the exact threshold is u_max = sqrt(1 + 527/4375) - 1 (about 0.0586); the program
    checks 1/20 < u_max by squaring and that u = 1/15 fails;
  * a scaling check: the three inequalities do not mention |y| or any upper bound of |y| (the chain uses only
    the ratio t Rq0 / |y| <= t Rq0 / r0). Shown as: the bound is a function of u alone.

What it does not check, and names by sorry: the vector inequalities |a.b| <= |a||b| (bilinear product, Hermitian
norms), |Y'| <= (1+sigma)|y|, |q| <= (1+sigma) Rq0 (triangle inequality in C^3), and that the principal root
is holomorphic where its argument stays in a disc about 1 (textbook). These are hand joins in the .md.
"""

from fractions import Fraction as Rat

from chemlean import *

SIGMA = Rat(1, 24)
U = Rat(1, 20)  # t* Rq0 / r0
SEVENTH = Rat(1, 7)


def dev_bound(s):
    """|Y'.Y'/|y|^2 - 1| <= 2 s + s^2."""
    return 2 * s + s * s


def w_bound(s, u):
    """|w_c| <= (1+s)^2 (2u + u^2) / (1 - dev_bound(s))."""
    return (1 + s) ** 2 * (2 * u + u * u) / (1 - dev_bound(s))


@theorem
def deviation_of_the_square_is_at_most_a_seventh():
    return dev_bound(SIGMA) == Rat(49, 576) and dev_bound(SIGMA) <= SEVENTH and 1 - dev_bound(SIGMA) == Rat(527, 576)


@theorem
def w_is_at_most_a_seventh_for_u_one_twentieth():
    b = w_bound(SIGMA, U)
    return b == Rat(625, 527) * Rat(41, 400) and b <= SEVENTH and b < Rat(1216, 10000)


@theorem
def threshold_is_not_sharp_but_positive():
    """u is allowed up to u_max with (u_max + 1)^2 = 1 + 527/4375. Check 1/20 is below it by squaring,
    and that the bound at u = 1/15 already fails (so the constant is of the right order)."""
    below = (1 + U) ** 2 < 1 + Rat(527, 4375)
    fails = w_bound(SIGMA, Rat(1, 15)) > SEVENTH
    return below and fails


@theorem
def root_and_F_bounds():
    # |(1+w)^(-1/2)| <= (1 - 1/7)^(-1/2) < 1.09  <=>  7/6 < 1.09^2
    f_ok = Rat(7, 6) < Rat(109, 100) ** 2
    # |(Y'.Y'/|y|^2)^(-1/2)| <= (527/576)^(-1/2) < 1.05  <=>  576/527 < 1.05^2
    r_ok = Rat(576, 527) < Rat(105, 100) ** 2
    # |F| <= alpha f + beta f + 1 <= 1.09 + 1 < 2.1
    F_ok = Rat(109, 100) + 1 < Rat(21, 10)
    return f_ok and r_ok and F_ok


@theorem
def the_bound_does_not_see_y():
    """w_bound depends on (s, u) only. Rescaling |y| -> lam |y| with lam >= 1 only shrinks t Rq0 / |y|,
    and the bound is increasing in that ratio, so |y| >= r0 is the worst case."""
    ok = True
    for k in range(0, 40):
        ratio = U / (1 + Rat(k, 3))  # t* Rq0 / |y| for |y| = r0 (1 + k/3)
        ok = ok and w_bound(SIGMA, ratio) <= w_bound(SIGMA, U)
    return ok


@theorem
def the_vector_inequalities():
    return (
        sorry("|a.b| <= |a||b| for the bilinear product on C^3 with Hermitian norms (Cauchy-Schwarz)")
        and sorry("|Y'| <= (1+sigma)|y|, |q| <= (1+sigma) Rq0, |Y'.q| <= (1+sigma)^2 |y| Rq0 (triangle inequality)")
        and sorry("principal root of z, Re z > 0 or z in disc |z-1| < 1, is holomorphic in z, hence in (q, Y', t)")
    )


@main
def show():
    print("dev bound:", dev_bound(SIGMA), "=", float(dev_bound(SIGMA)))
    print("w bound  :", w_bound(SIGMA, U), "=", float(w_bound(SIGMA, U)), " (limit 1/7 =", float(SEVENTH), ")")
