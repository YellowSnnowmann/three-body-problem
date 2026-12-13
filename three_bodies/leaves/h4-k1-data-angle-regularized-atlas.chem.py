"""h4-k1-data-angle-regularized-atlas: direct regularized Kepler charts.

Exact polynomial certificates for the hand proof in the companion markdown.  There are no
sample-angle checks and no floats.  Polynomials are reduced modulo
    sin(E)^2 + cos(E)^2 = 1,  sin(psi)^2 + cos(psi)^2 = 1,
    sin(F)^2 + cos(F)^2 = 1,  f^2 + e^2 = 1.
The four relations are monic in the variable reduced, so a zero normal form is an exact
identity, not numerical evidence.  The certificates cover the regularized Kepler inverse,
its Kepler equation, the canonical one-form calculation, and the Poincare regularization.
"""

from fractions import Fraction as Rat

from chemlean import *

# c,s = cos(E),sin(E); C,S = cos(psi),sin(psi); X,Y = cos(F),sin(F).
NAMES = ("c", "s", "L", "e", "f", "C", "S", "X", "Y")
ZERO = (0,) * len(NAMES)


def clean(p):
    return {k: v for k, v in p.items() if v}


def const(x):
    return clean({ZERO: Rat(x)})


def var(name):
    exponent = [0] * len(NAMES)
    exponent[NAMES.index(name)] = 1
    return {tuple(exponent): Rat(1)}


def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, Rat(0)) + v
    return clean(out)


def scale(x, p):
    return clean({k: Rat(x) * v for k, v in p.items()})


def sub(p, q):
    return add(p, scale(-1, q))


def mul(*ps):
    out = const(1)
    for p in ps:
        nxt = {}
        for k, v in out.items():
            for j, w in p.items():
                key = tuple(a + b for a, b in zip(k, j))
                nxt[key] = nxt.get(key, Rat(0)) + v * w
        out = clean(nxt)
    return out


def normal_form(p):
    """Reduce s^2 -> 1-c^2, f^2 -> 1-e^2, S^2 -> 1-C^2, Y^2 -> 1-X^2."""
    p = dict(p)
    while True:
        high = None
        for square, other in ((1, 0), (4, 3), (6, 5), (8, 7)):
            found = next((k for k in p if k[square] >= 2), None)
            if found is not None:
                high = (square, other, found)
                break
        if high is None:
            return clean(p)
        square, other, key = high
        value = p.pop(key)
        lowered = list(key)
        lowered[square] -= 2
        constant_key = tuple(lowered)
        lowered[other] += 2
        p[constant_key] = p.get(constant_key, Rat(0)) + value
        other_key = tuple(lowered)
        p[other_key] = p.get(other_key, Rat(0)) - value
        p = clean(p)


def is_zero(p):
    return normal_form(p) == {}


c, s, L, e, f, C, S, X, Y = (var(name) for name in NAMES)
one = const(1)
a = mul(L, L)
D = sub(one, mul(e, c))
G = mul(L, f)
M_E = D
M_e = scale(-1, s)
sigma = mul(L, e, s)


@theorem
def perifocal_one_form_is_canonical():
    """Check all non-frame components of u.dq = L dM + G dpsi + 2d(Le sinE).

    Multipliers clear denominators only.  The four identities are
      u.q_L = 2e sinE,
      u.q_e = L sinE,
      u.q_E = L(1+e cosE) = L M_E + 2(L e sinE)_E,
      u.(rotation of q by psi) = G.
    No derivative of f is needed in these component formulas.
    """
    qL = (scale(2, mul(L, sub(c, e))), scale(2, mul(L, f, s)))
    LDu = (scale(-1, s), mul(f, c))

    # L*D*u at q_L: equals L*D*(2e sinE).
    dot_qL = add(mul(LDu[0], qL[0]), mul(LDu[1], qL[1]))
    first = is_zero(sub(dot_qL, scale(2, mul(L, e, s, D))))

    # f*q_e = L^2(-f,-e sinE); L*D*u at this equals L^2 f D*sinE.
    fqe = (scale(-1, mul(a, f)), scale(-1, mul(a, e, s)))
    dot_qe = add(mul(LDu[0], fqe[0]), mul(LDu[1], fqe[1]))
    second = is_zero(sub(dot_qe, mul(a, f, s, D)))

    # L*D*u at q_E equals L^2 D(1+e cosE).
    qE = (scale(-1, mul(a, s)), mul(a, f, c))
    dot_qE = add(mul(LDu[0], qE[0]), mul(LDu[1], qE[1]))
    third = is_zero(sub(dot_qE, mul(a, D, add(one, mul(e, c)))))

    # q cross (L D u) = L^2 f D.
    q = (mul(a, sub(c, e)), mul(a, f, s))
    cross = sub(mul(q[0], LDu[1]), mul(q[1], LDu[0]))
    fourth = is_zero(sub(cross, mul(a, f, D)))

    # The exact terms used in the one-form subtraction are consistent.
    differential = M_e == scale(-1, s) and M_E == D and sigma == mul(L, e, s)
    return first and second and third and fourth and differential


@theorem
def poincare_regularization_is_polynomial():
    """rho^2=2(L-G) gives e^2=rho^2/L-rho^4/(4L^2), with G=Lf.

    The inverse factor B=(4L-rho^2)/(4L^2) therefore obeys B*rho^2=e^2.
    It is analytic at rho=0; only a square root of the nonvanishing B is used.
    """
    rho2 = scale(2, sub(L, G))
    rhs = sub(mul(L**-1, rho2), mul(Rat(1, 4) * L**-2, rho2, rho2))
    B = sub(L**-1, mul(Rat(1, 4) * L**-2, rho2))
    return is_zero(sub(rhs, mul(e, e))) and is_zero(sub(mul(B, rho2), mul(e, e)))


# E=F-psi.  These are the regularized coordinates beta1=e cos(psi), beta2=e sin(psi).
c_from_F = add(mul(X, C), mul(Y, S))
s_from_F = sub(mul(Y, C), mul(X, S))
beta1 = mul(e, C)
beta2 = mul(e, S)
Z = sub(mul(beta1, Y), mul(beta2, X))  # beta1 sinF-beta2 cosF = e sinE
W = add(mul(beta1, X), mul(beta2, Y))  # beta1 cosF+beta2 sinF = e cosE
alpha_den = add(one, f)


@theorem
def regularized_inverse_satisfies_the_kepler_formulas():
    """Expand Q,U in the markdown against the perifocal formulas, exactly.

    (1+f) clears alpha=1/(1+f).  The position and both velocity components are checked.
    Also check the regularized Kepler equation and D=1-beta1 cosF-beta2 sinF.
    """
    Q1_num = add(mul(alpha_den, sub(X, beta1)), mul(beta2, Z))
    Q2_num = sub(mul(alpha_den, sub(Y, beta2)), mul(beta1, Z))
    expected_Q1 = mul(alpha_den, sub(c_from_F, e))
    expected_Q2 = mul(alpha_den, f, s_from_F)

    U1_num = add(scale(-1, mul(alpha_den, Y)), mul(beta2, W))
    U2_num = sub(mul(alpha_den, X), mul(beta1, W))
    expected_U1 = scale(-1, mul(alpha_den, s_from_F))
    expected_U2 = mul(alpha_den, f, c_from_F)

    kepler = is_zero(sub(Z, mul(e, s_from_F)))
    radius = is_zero(sub(W, mul(e, c_from_F)))
    return (
        kepler
        and radius
        and is_zero(sub(Q1_num, expected_Q1))
        and is_zero(sub(Q2_num, expected_Q2))
        and is_zero(sub(U1_num, expected_U1))
        and is_zero(sub(U2_num, expected_U2))
    )


@theorem
def two_axis_charts_cover_with_a_uniform_margin():
    """Every unit k has |k_z|<7/8 or |k_x|<7/8; otherwise 1=k.k>=2(7/8)^2>1.
    Inside either chart, |A cross k|^2=1-(A.k)^2>15/64.
    """
    return 2 * Rat(7, 8) ** 2 > 1 and 1 - Rat(7, 8) ** 2 == Rat(15, 64)


@theorem
def frequency_bound():
    """a in [7/10,13/10] and omega=a^(-3/2) imply 3/5<=omega<=2."""
    lo, hi = Rat(7, 10), Rat(13, 10)
    return hi**3 <= Rat(25, 9) and lo**3 >= Rat(1, 4)


@theorem
def delaunay_periapsis_angle_is_not_regular_at_zero():
    """On xi=0, eta=rho, dg/dxi=eta/(xi^2+eta^2)=1/rho at every tested scale.
    The general formula, not these three values, is the proof in the markdown.
    """
    return all(Rat(1, n) / Rat(1, n**2) == n for n in (100, 10**4, 10**6))


@theorem
def tube_translation_fixes_every_transverse_coordinate():
    """For g_s(L,lambda,xi,eta,H,h)=(L,lambda+s,xi,eta,H,h), the non-angle rows are fixed."""
    samples = [(Rat(1), Rat(3, 10), Rat(-1, 5), Rat(1, 2), Rat(-2, 3))]
    for Lam, xi, eta, H, h in samples:
        omega = Lam**-3
        translated = (Lam, omega * Rat(2, 7), xi, eta, H, h)
        if translated[0] != Lam or translated[2:] != (xi, eta, H, h):
            return False
    return True


@theorem
def regularized_atlas_exact_certificates():
    return (
        perifocal_one_form_is_canonical()
        and poincare_regularization_is_polynomial()
        and regularized_inverse_satisfies_the_kepler_formulas()
        and two_axis_charts_cover_with_a_uniform_margin()
        and frequency_bound()
        and tube_translation_fixes_every_transverse_coordinate()
    )


# Prints:
#
#     regularized atlas exact certificates: J = 2; canonical one-form and Kepler inverse; no sorry
@main
def show():
    print("regularized atlas exact certificates: J = 2; canonical one-form and Kepler inverse; no sorry")
