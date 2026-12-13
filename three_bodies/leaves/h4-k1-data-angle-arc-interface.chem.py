"""H4 K1: exact arithmetic for the regularized angle/arc interface.

The markdown gives the hand proofs.  This program checks the finite constant
recipes, the Lambda band, the corrected inclusion in the actual induction tube,
and the exact contract dictionary.  It uses one rational instantiation

    rho = 1/8, k0 = 1, Lambda_- = 1/2, Lambda_+ = 2, d0 = 1/1024,

so sqrt(8 rho) = 1 and sqrt(d0) = 1/32.  The bounds sqrt(2) <= 3/2 are
deliberately conservative.  No number here is a float and no theorem is a
sample substitute for the general proof in the markdown.
"""

from fractions import Fraction as Rat

from chemlean import *

RHO = Rat(1, 8)
K0 = Rat(1)
LM = Rat(1, 2)
LP = Rat(2)
D0 = Rat(1, 1024)
SD = Rat(1, 32)
C1 = LM * LM / (4 * RHO * K0 * K0)
SQRT2_UP = Rat(3, 2)
SF0 = Rat(1, 1000)  # forward constants are evaluated at this upper value
SI0 = Rat(1, 10000)  # inverse constants are evaluated at this upper value
SIGMA_CAP = Rat(1, 100)

# Forward constants.  A is the coefficient of |delta Lam|/(sigma d^-1/2).
A = Rat(21, 10)
BE = 58 * RHO * LP * LP + 24 * LP * A * SD + 174 * RHO * LP * A * SF0 * SD
CE2 = 2 * BE / (RHO * K0 * K0)
CE = SQRT2_UP * CE2
CEV = 4 * SQRT2_UP * LP / K0 + Rat(231, 50) + 3
CEH = 2 * (CEV + CE)
CM = 6 * A / LM
CT = 6 + 2 * CEH + 6 * CEH * D0 + CM * CM / 2 + 3 * CM * SD + CM * CEH * SD + 3 * CM * CEH * D0
CFRAME = 2 * CM + 2 * CEH * SD + CM * CEH * SF0 * D0
CF = max(58 * RHO * K0, 3 * A * SD, CFRAME * SD, 2 * CT / C1)
SF = min(SF0, SIGMA_CAP / CF)

# Inverse constants.  CI includes a factor two for Cauchy on a half tube.
BI = LP * LP + (8 + SI0) * (2 * LP + SI0)
CIE2 = 2 * BI / (RHO * K0 * K0)
CIE = SQRT2_UP * CIE2
CP = (2 * LP + SI0) / (LM * LM)
CW = 2 * CIE / C1 + 2 + SI0
CR = CP + 2 * CW + 2 * CP * CW * SI0
CY = CR + 8 + 8 * CR * SI0
CL = 1 / (LM - SI0)
CCOEF = CIE / C1 + 4
CWREL = CCOEF * (1 + 2 * SI0) + 2
CV = CL + CWREL + CL * CWREL * SI0
CI = 2 * max(CY, CV)

# Sample induction-tube data.  The general inclusion is displayed in the .md.
SIGMA_DATA = Rat(1, 24)
C_M = Rat(1)
C2_UP = SQRT2_UP
A_Q = Rat(1)
A_U = Rat(1)
C_IN = Rat(1)
SI = min(
    SI0,
    SIGMA_DATA / (8 * CI),
    C_M * SIGMA_DATA / (8 * C2_UP * CI),
    A_Q * SIGMA_DATA / (8 * C_IN),
    A_U * SIGMA_DATA / (8 * C_IN),
)


@theorem
def the_lambda_band_is_proved_on_the_enlarged_real_set():
    """If p <= 2 rho sqrt(K)/5, then Lambda is within sqrt(K)/2 of sqrt(K).

    On K, |s|^2 = a(1-e^2) <= 13/10 <= (5/4)^2.  Thus
    |p s/rho| <= (2/5)(5/4) sqrt(K) = sqrt(K)/2.  The exact formula is
    Lambda = |sqrt(K) n - p s/rho|, so the two triangle inequalities give
    sqrt(K)/2 <= Lambda <= 3 sqrt(K)/2, inside [Lambda_-, Lambda_+] here.
    """
    ok = Rat(13, 10) <= Rat(5, 4) ** 2
    ok = ok and Rat(2, 5) * Rat(5, 4) == Rat(1, 2)
    ok = ok and Rat(1, 2) == LM and Rat(3, 2) <= LP
    ok = ok and 16 * D0 * LP * LP <= RHO * K0 * K0 / 2
    return ok


@theorem
def the_forward_constant_recipe_closes():
    """All forward smallness conditions hold at SF0, and CF*SF <= 1/100."""
    ok = Rat(1, 10) >= SF0 * D0
    ok = ok and A * SF0 * SD <= LM / 6
    ok = ok and Rat(1, 4) >= CE2 * SF0 * D0
    ok = ok and CM * SF0 * SD <= 1
    ok = ok and CEH * SF0 * D0 <= 1
    ok = ok and Rat(1, 2) >= CT * SF0 * D0
    ok = ok and 0 < SF <= SF0 and CF * SF <= SIGMA_CAP
    ok = ok and Rat(1, 2) == C1
    return ok


@theorem
def the_inverse_constant_recipe_closes():
    """All inverse smallness conditions hold at SI0."""
    ok = Rat(1, 10) >= SI0 and SI0 <= LM / 2
    ok = ok and Rat(1, 4) >= CIE2 * SI0 * D0
    ok = ok and Rat(1, 2) >= CW * SI0
    ok = ok and CI >= 2 * CY and CI >= 2 * CV
    return ok


@theorem
def direction_I_enters_the_actual_induction_tube():
    """The chosen SI makes every relative Cartesian width at most sigma_data/8."""
    ok = 0 < SI <= SI0
    ok = ok and CI * SI <= SIGMA_DATA / 8
    ok = ok and C2_UP * CI * SI <= C_M * SIGMA_DATA / 8
    ok = ok and C_IN * SI <= A_Q * SIGMA_DATA / 8
    ok = ok and C_IN * SI <= A_U * SIGMA_DATA / 8
    # The exact identity 1-e >= (1-e^2)/2 = tau Lambda^2/(rho k0^2)
    # gives the order-d lower bound at both ends of the band.
    for d in (D0, D0 / 2, D0 / 100):
        for tau in (d / 4, 8 * d):
            for lam in (LM, LP):
                one_me2 = 2 * tau * lam * lam / (RHO * K0 * K0)
                ok = ok and 0 <= one_me2 <= 1
                ok = ok and tau * lam * lam / (RHO * K0 * K0) >= C1 * d
        ok = ok and SI * d > 0 and SI * C1 * d > 0
    return ok


@theorem
def a_fixed_chart_polydisc_does_not_fit_the_shrinking_forward_tube():
    """A small rational frame rotation has d-free relative position displacement.

    Rotate (ehat,nhat) with (cos,sin) = ((1-t^2)/(1+t^2),2t/(1+t^2)), t=1/1000.
    At theta=0, |Y-Y0|^2/|Y0|^2 = (1-cos)^2+sin^2 = 2(1-cos).  This is a
    positive d-free number, hence exceeds (sigma_F d)^2 for all small d.
    """
    t = Rat(1, 1000)
    co = (1 - t * t) / (1 + t * t)
    sn = 2 * t / (1 + t * t)
    relative_sq = (1 - co) ** 2 + sn * sn
    ok = co * co + sn * sn == 1
    ok = ok and relative_sq == 2 * (1 - co) and relative_sq > 0
    # This is also the squared frame distance per vector, so both frame rows
    # and the position displacement lie inside the displayed cap.
    ok = ok and 2 * relative_sq < SIGMA_CAP**2
    d = Rat(1, 10**12)
    ok = ok and (SF * d) ** 2 < relative_sq
    return ok


@theorem
def the_contract_v_lambda_dictionary_is_exact():
    """F=rho^2 Lambda^2+2 rho(sigma p^2+p^3 v)Lambda+p^2-rho^2 K.

    With C=sigma p+p^2 v, H=Lambda/p and |L|^2=rho^2 K/p^2, this is exactly
    2 rho H C = |L|^2-1-rho^2 H^2.  The derivative identity is
    dv/dLambda = -(rho Lambda+sigma p^2+p^3 v)/(p^3 Lambda).
    """
    ok = True
    for p in (Rat(1, 100), Rat(1, 20)):
        for lam in (Rat(1, 2), Rat(1), Rat(2)):
            for v in (Rat(-3), Rat(0), Rat(7)):
                sigma = 1 / (2 * RHO)
                f = (
                    RHO * RHO * lam * lam
                    + 2 * RHO * (sigma * p * p + p**3 * v) * lam
                    + p * p
                    - RHO * RHO * K0
                )
                # Reproduce F from the unscaled H,C identity.
                big_l_sq = RHO * RHO * K0 / (p * p)
                big_h = lam / p
                big_c = sigma * p + p * p * v
                f_again = (
                    p * p * (2 * RHO * big_h * big_c - big_l_sq + 1 + RHO * RHO * big_h * big_h)
                )
                dv_dlam = -(RHO * lam + sigma * p * p + p**3 * v) / (p**3 * lam)
                f_lam = 2 * RHO * RHO * lam + 2 * RHO * (sigma * p * p + p**3 * v)
                f_v = 2 * RHO * p**3 * lam
                ok = ok and f == f_again
                ok = ok and f_lam + f_v * dv_dlam == 0
    return ok


@theorem
def the_inner_kepler_identities_are_polynomial():
    """The regularized inverse satisfies q.q=r^2 and u.u=2/r-1/a.

    Put A0=kappa cos(F)+eta sin(F)=1-r/a and
    B0=kappa sin(F)-eta cos(F).  Then A0^2+B0^2=kappa^2+eta^2 and
    a(B0^2+1-kappa^2-eta^2)=2r-r^2/a.  This is the identity used in section 1.
    It also checks the translation factor: q_F=(ar/w)u and F_s=a/r imply
    q_s=w^3 u, not w u.
    """
    ok = True
    for kap in (Rat(0), Rat(1, 10), Rat(-1, 5)):
        for eta in (Rat(0), Rat(1, 20), Rat(-1, 10)):
            for co, sn in ((Rat(1), Rat(0)), (Rat(3, 5), Rat(4, 5))):
                for a in (Rat(7, 10), Rat(1), Rat(13, 10)):
                    aa = kap * co + eta * sn
                    bb = kap * sn - eta * co
                    r = a * (1 - aa)
                    ok = ok and aa * aa + bb * bb == kap * kap + eta * eta
                    lhs = a * (bb * bb + 1 - kap * kap - eta * eta)
                    ok = ok and lhs == 2 * r - r * r / a
                    ok = ok and (2 * r - r * r / a) / (r * r) == 2 / r - 1 / a
    # The explicit conic derivative has q_F=(ar/w)u.  Since F_s=a/r,
    # q_s=(a/r)q_F=w^3u.  Use a=4 as well as a=1 to pin down the power.
    for a, wa in ((Rat(1), Rat(1)), (Rat(4), Rat(2))):
        r = Rat(7, 10)
        sn = Rat(3, 5)
        qf_e = -a * sn
        u_e = -wa * sn / r
        ok = ok and qf_e == (a * r / wa) * u_e
        ok = ok and (a / r) * qf_e == wa**3 * u_e
    # Circular-point Jacobian: invert (dl,da,dkappa,deta), then differentiate
    # a and b in Cartesian coordinates and recover the same four variations.
    for a, wa in ((Rat(1), Rat(1)), (Rat(4), Rat(2))):
        for da, dl, dk, dh in (
            (Rat(0), Rat(0), Rat(1, 10), Rat(0)),
            (Rat(1, 20), Rat(-1, 30), Rat(1, 25), Rat(-1, 50)),
        ):
            x = da - a * dk
            y = a * dl
            z = -(dh + dl) / wa
            w = (2 * a * dk - da) / (2 * a * wa)
            ok = ok and 2 * x + 2 * a * wa * w == da
            ok = ok and y / a == dl
            ok = ok and x / a + 2 * wa * w == dk
            ok = ok and -y / a - wa * z == dh
    return ok


# Prints (the exact large constants are intentionally not abbreviated):
#
#     Lambda band and all smallness conditions: checked
#     forward sigma_F, C_F, C_F sigma_F = ...
#     inverse sigma_I, C_I = ...
#     C_I sigma_I and c2 C_I sigma_I = ...
@main
def show():
    print("Lambda band and all smallness conditions: checked")
    print("forward sigma_F, C_F, C_F sigma_F =", SF, CF, CF * SF)
    print("inverse sigma_I, C_I =", SI, CI)
    print("C_I sigma_I and c2 C_I sigma_I =", CI * SI, C2_UP * CI * SI)
