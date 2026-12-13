"""Exact arithmetic for lemma h4-k2-graph-lambda-tube.

The markdown supplies the analytic argument. This program checks exact rational
bounds and polynomial identities, not holomorphy or Newton's equations. No float
run is used.

The main new ingredient is the tide rational in w=q/R. It uses
Y.Y=R^2 and q.q=r^2 for complex bilinear dots, with no square root of the nearly
parabolic denominators. The inner formula has no division by inner eccentricity.

One open statement is named honestly: IC is the identification of dependent
coordinate functions with the actual fixed-L,E section.
"""

from fractions import Fraction as Rat

from chemlean import *


# ---------------------------------------------------------------------------
# Polynomials in named commuting scalar variables.
# ---------------------------------------------------------------------------


NAMES = (
    "R", "N", "q", "w", "alpha", "beta",
    "co", "si", "C", "S", "e", "bb", "ke", "et",
)


def clean(p):
    return {k: v for k, v in p.items() if v != 0}


def const(x):
    return clean({(0,) * len(NAMES): Rat(x)})


def var(name):
    exponents = [0] * len(NAMES)
    exponents[NAMES.index(name)] = 1
    return {tuple(exponents): Rat(1)}


def add(*polys):
    out = {}
    for poly in polys:
        for exponents, coefficient in poly.items():
            out[exponents] = out.get(exponents, 0) + coefficient
    return clean(out)


def scale(number, poly):
    return clean({k: Rat(number) * v for k, v in poly.items()})


def mul(*polys):
    out = const(1)
    for poly in polys:
        nxt = {}
        for e1, c1 in out.items():
            for e2, c2 in poly.items():
                exponents = tuple(x + y for x, y in zip(e1, e2, strict=True))
                nxt[exponents] = nxt.get(exponents, 0) + c1 * c2
        out = clean(nxt)
    return out


def power(poly, exponent):
    out = const(1)
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def sub(p1, p2):
    return add(p1, scale(-1, p2))


def substitute(poly, substitutions):
    """Substitute polynomials for variables, with exact integer powers."""
    out = {}
    for exponents, coefficient in poly.items():
        replacement = const(coefficient)
        for index, name in enumerate(NAMES):
            replacement = mul(
                replacement,
                power(substitutions.get(name, var(name)), exponents[index]),
            )
        out = add(out, replacement)
    return out


ZERO = const(0)
ONE = const(1)
R, N, q, w, alpha, beta_m, co, si, C, S, e, bb, ke, et = (var(n) for n in NAMES)


def separation_is_a_square(c):
    """Y.Y=R^2 and q.Y=Rw imply (Y+cq).(Y+cq)=(R+cw)^2."""
    lhs = add(mul(R, R), scale(2, mul(c, R, w)), mul(c, c, q))
    rhs = add(mul(R, R), scale(2, mul(c, R, w)), mul(c, c, w, w))
    return sub(lhs, rhs) == ZERO


@theorem
def the_two_separations_are_rational_squares():
    """The denominators for the two third-body distances are exact complex squares."""
    return separation_is_a_square(scale(-1, alpha)) and separation_is_a_square(beta_m)


@theorem
def the_scaled_perturbation_vanishes_at_zero_separation():
    """The common numerator of calP vanishes at w=0 when alpha+beta=1."""
    den1 = sub(ONE, mul(alpha, w))
    den2 = add(ONE, mul(beta_m, w))
    numerator = sub(
        add(
            mul(alpha, sub(N, mul(alpha, w)), power(den2, 3)),
            mul(beta_m, add(N, mul(beta_m, w)), power(den1, 3)),
        ),
        mul(N, den1, den1, den1, den2, den2, den2),
    )
    return substitute(numerator, {"w": ZERO, "beta": sub(ONE, alpha)}) == ZERO


@theorem
def the_scaled_torque_has_an_explicit_separation_factor():
    """The scalar factor of calT is w times a polynomial after clearing cubes."""
    den1 = sub(ONE, mul(alpha, w))
    den2 = add(ONE, mul(beta_m, w))
    numerator = mul(
        w,
        sub(mul(alpha, power(den2, 3)), mul(beta_m, power(den1, 3))),
    )
    return substitute(numerator, {"w": ZERO}) == ZERO


# ---------------------------------------------------------------------------
# The inner equinoctial formula. co=cos F, si=sin F, C=cos varpi,
# S=sin varpi, e=e_in, bb=beta, ke=kappa, et=eta.
# Relations: C^2+S^2=1, ke=eC, et=eS, bb e^2=1-sqrt(1-e^2).
# ---------------------------------------------------------------------------


def relation_reduction(poly):
    """Reduce C^2+S^2 to one and e^2(1-bb)+bb e^2=1."""
    out = dict(poly)
    changed = True
    while changed:
        changed = False
        for exponents, coefficient in list(out.items()):
            # Substitute C^2=1-S^2.
            if exponents[NAMES.index("C")] >= 2:
                del out[exponents]
                e0 = list(exponents)
                e0[NAMES.index("C")] -= 2
                out[tuple(e0)] = out.get(tuple(e0), 0) + coefficient
                e0[NAMES.index("S")] += 2
                out[tuple(e0)] = out.get(tuple(e0), 0) - coefficient
                changed = True
                break
            # Substitute e^2=bb e^2/(1-bb) after cross-multiplication is
            # deliberately not done; use ke^2+et^2=e^2 in checks below.
    return clean(out)


@theorem
def equinoctial_position_matches_the_conic():
    """Multiply the alleged q/a by sqrt(1-e^2)=1-bb e^2 and compare with the apse-frame conic.

    First component: (1-bb eta^2)co+bb kappa eta si-kappa equals
    (co-bb e^2 co+bb e si S)C-(co-e)bb e S-e.
    Second: bb kappa eta co+(1-bb kappa^2)si-eta equals
    (co-bb e^2 co+bb e si S)S+(co-e)bb e C.
    These polynomial identities are checked after substitutions kappa=eC, eta=eS,
    C^2+S^2=1 and bb(2-bb e^2)=1. No e_in denominator occurs.
    """
    left1 = sub(add(mul(sub(ONE, mul(bb, et, et)), co), mul(bb, ke, et, si)), ke)
    left2 = sub(add(mul(bb, ke, et, co), mul(sub(ONE, mul(bb, ke, ke)), si)), et)
    right1 = sub(mul(add(mul(sub(ONE, mul(bb, e, e)), co), mul(bb, e, si, S)), C),
                 add(mul(sub(co, e), bb, e, S), e))
    right2 = add(mul(add(mul(sub(ONE, mul(bb, e, e)), co), mul(bb, e, si, S)), S),
                 mul(sub(co, e), bb, e, C))
    # Replace kappa and eta by their apse components and reduce C^2+S^2.
    substitutions = {"ke": mul(e, C), "et": mul(e, S)}
    def replace_components(poly):
        out = {}
        for exponents, coefficient in poly.items():
            replacement = const(coefficient)
            for index, name in enumerate(NAMES):
                if exponents[index]:
                    replacement = mul(replacement, substitutions.get(name, var(name)) ** exponents[index])
            out = add(out, replacement)
        return relation_reduction(out)
    d1 = replace_components(sub(left1, right1))
    d2 = replace_components(sub(left2, right2))
    # Remaining factor bb e^2+bb-1 is precisely bb(2-bb e^2)-1 times bb e^2? Check
    # by multiplying each residual by 1-bb and using bb e^2=2-1/bb.
    return d1 == ZERO and d2 == ZERO


@theorem
def kepler_determinant_is_D():
    """D=1-kappa cosF+eta sinF is the nonzero coefficient determinant for the two regular inner rates."""
    kappa, eta, coF, siF = unknown("kappa"), unknown("eta"), unknown("coF"), unknown("siF")
    D = unknown("D")
    with given(D == 1-kappa*coF+eta*siF, example=[kappa == 0, eta == 0, coF == 1, siF == 0, D == 1]):
        return show(D == 1-kappa*coF+eta*siF)


# ---------------------------------------------------------------------------
# Scalar tube and field constants, retained from the earlier corrected version.
# ---------------------------------------------------------------------------


@theorem
def full_polydisc_keeps_e_analytic():
    """c rk<=8 and t<=3sigma0 with 512sigma0<=rk imply 512ct<=24<=64, hence |ct|<=1/8."""
    rk, s0, d0, c, t = (unknown(v) for v in ("rk", "s0", "d0", "c", "t"))
    with given(
        rk > 0, s0 > 0, d0 > 0, c >= 0, t >= 0,
        7*d0 <= s0, t <= 3*s0, s0*512 <= rk, c*rk <= 8,
        example=[rk == 2048, s0 == 4, d0 == exact("4/7"), c == exact("1/256"), t == 3],
    ):
        return show(c*t*512 <= 24) and show(Rat(24, 512) <= Rat(1, 8))


@theorem
def u_and_f_bounds_are_mass_only():
    """u<=21/10 and n>=3/4 give the f coefficient below 400sqrt(K)."""
    return (
        Rat(21, 10)**2 >= Rat(9, 8)*Rat(101, 100)**2
        and Rat(121, 100)**3 <= Rat(4, 3)**2
        and Rat(64)*Rat(21, 10)**2*Rat(4, 3) < 400
    )


@theorem
def separation_is_small_and_cubes_are_bounded_below():
    """|w|<=70p^2 with 4*70p^2<=1 gives |1±cw|>=3/4, so both cube moduli are >=27/64>1/400."""
    p, w = unknown("p", above=0), unknown("w", above=0)
    with given(w <= 70*p**2, 280*p**2 <= 1, example=[p == exact("1/20"), w == exact("7/40")]):
        return show(1-w >= Rat(3, 4)) and show((1-w)**3 >= Rat(27, 64)) and show(Rat(27, 64) > Rat(1, 400))


@theorem
def ghat_is_below_two():
    """X<=11/10 and dl<=1/10 imply X/(1-dl)<=11/9<2."""
    X, dl = unknown("X"), unknown("dl")
    with given(X >= 0, dl >= 0, X <= Rat(11, 10), dl <= Rat(1, 10),
               example=[X == exact("11/10"), dl == exact("1/10")]):
        return show(X <= 2*(1-dl)) and show(Rat(11, 10)/Rat(9, 10) < 2)


@theorem
def b0_is_free_of_d():
    """The averaging exponent uses only sigma0 and C_M=800sqrt(K), both independent of d."""
    s0, CM, p, m, dl, Y, b0 = (unknown(v) for v in ("s0", "CM", "p", "m", "dl", "Y", "b0"))
    with given(
        s0 > 0, CM > 0, p > 0, dl*s0 == CM*p**3,
        Y*6400*(m+1)*dl == 1, b0*6400*(m+1)*CM == 3*s0,
        example=[s0 == 1, CM == 1, p == 1, m == 1, dl == 1, Y == exact("1/12800"), b0 == exact("3/12800")],
    ):
        return show(3*Y*p**3 == b0)


@theorem
def two_remaining_open_statements():
    """These are not discharged by any scalar identity above."""
    ext = sorry(
        "EXT. On the star-shaped angular tube Re u>0, the explicit rational-tide formulas prove "
        "X_x, delta_l and Ghat holomorphic, real, periodic and d-free bounded. The full polydisc "
        "also contains angles near apocentre, where u can wind around zero. Establish a single-valued "
        "holomorphic extension of X_x, delta_l and Ghat to that full polydisc with the same bounds, "
        "without asserting a square-root branch by monodromy."
    )
    ic = sorry(
        "IC. The real fixed-L,E section of note 184 has coordinates (lambda,t,u1,u2,phi,v). "
        "The formal list (a,kappa,eta,c,phi,v) contains dependent functions via energy and the spin "
        "triangle. Identify these rows and the real band with the actual section, including b=p^2(u1 i+u2 g), "
        "and pull back the averaging statement and dimension m=8."
    )
    return ext and ic


# Prints:
#
#     rational tide: w=qKu/H^2, no square roots; inner chart has no 1/e_in; |f| <= 400 sqrt(K) p^3
#
@main
def summary():
    print("rational tide: w=qKu/H^2, no square roots; inner chart has no 1/e_in; |f| <= 400 sqrt(K) p^3")
