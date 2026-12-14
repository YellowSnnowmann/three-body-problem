"""Leaf m2-g3408: the Hamiltonian vector field pairs to minus the directional derivative.

Canonical micro-obligation g3408, consumer `h42-exact-reduced-return`, obligation H42R-06.
Ledger entry: OMITTED-LEDGER, exact text in shard-1.json at gid g3408.

Exact hypotheses (all of them, and nothing else):

    Hq, Hu, HY, HV, wq, wu, wY, wV  real;
    rho > 0;
    Xq == Hu;
    Xu == -Hq;
    XY == HV / rho;
    XV == -HY / rho;
    omega(X, w) == (Xu*wq - Xq*wu) + rho*(XV*wY - XY*wV).

Exact conclusion:

    omega(X, w) == -(Hq*wq + Hu*wu + HY*wY + HV*wV).

Single step: substitute the four components of X into the pairing, expand, and collect using
rho*(1/rho) == 1.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the reals below.  No
source is used, no float is used, no other leaf is composed in, and no `sorry` is left.  The
antecedents are exactly those of the micro-implication.  `rho > 0` supplies `rho != 0`, so
`rho * (1/rho) == 1` is the cancellation of the single step.  The last hypothesis,
`omega(X, w) == (Xu*wq - Xq*wu) + rho*(XV*wY - XY*wV)`, is the component definition of the
pairing; it is written down as given and not used to hide the conclusion.  No definite integral
(A06), no trigonometry (A15), no wave-integral composition and no float appears here.
"""

from chemlean import *


@theorem
def g3408():
    """Under the six component/positivity hypotheses and for arbitrary reals, omega(X, w) is -dH(w).

    Write the four components of X as given: Xq = Hu, Xu = -Hq, XY = HV/rho, XV = -HY/rho.
    Then

        omega(X, w) = (Xu*wq - Xq*wu) + rho*(XV*wY - XY*wV)
                    = (-Hq*wq - Hu*wu) + rho*((-HY/rho)*wY - (HV/rho)*wV)
                    = -(Hq*wq + Hu*wu) - HY*wY - HV*wV
                    = -(Hq*wq + Hu*wu + HY*wY + HV*wV),

    where the third line cancels rho against 1/rho, using rho != 0 from rho > 0.  This is the
    exact conclusion of g3408.
    """
    Hq, Hu, HY, HV, wq, wu, wY, wV = (
        unknown(n) for n in ("Hq", "Hu", "HY", "HV", "wq", "wu", "wY", "wV")
    )
    Xq, Xu, XY, XV = (unknown(n) for n in ("Xq", "Xu", "XY", "XV"))
    rho = unknown("rho")
    omega = unknown("omega")
    with (
        given(rho > 0),
        given(
            Xq == Hu,
            Xu == -Hq,
            HV / rho == XY,
            -HY / rho == XV,
            omega == (Xu * wq - Xq * wu) + rho * (XV * wY - XY * wV),
        ),
    ):
        return show(omega == -(Hq * wq + Hu * wu + HY * wY + HV * wV))
