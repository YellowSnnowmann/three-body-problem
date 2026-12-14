"""Micro-obligation g3563 for consumer R-E05: the upper sandwich at every far time.

Exact hypotheses (and no others):
  u = pot - T_Y;
  T_Y >= 0;
  pot <= B_k / (R - r);
  R > r.

Exact conclusion:
  u <= B_k / (R - r).

Single step: u = pot - T_Y <= pot (because T_Y >= 0), then transitivity with
pot <= B_k / (R - r). Pure order; no turn, no radial equation, no distance bound,
no calculus.

Joins made by reading (no program checks these):
- none. The claim is one order step; the only inequalities used are the four
  hypotheses and the subtraction u = pot - T_Y. R > r is not used by the order
  step itself; it is an antecedent of the micro-implication (it keeps R - r
  away from zero), so it is stated and left unused rather than dropped.
- No A06, no A15, no wave-integral composition, no cited source, no float.
"""

from chemlean import *

# Plain unknowns: no positivity is assumed beyond the stated antecedents.
_u = unknown("u equals E_pair minus E")
_pot = unknown("pot equals m_k m_i over d_i plus m_j over d_j")
_TY = unknown("T_Y")
_Bk = unknown("B_k equals m_k m_i plus m_j")
_R = unknown("R equals |Y|")
_r = unknown("r equals |x_j minus x_i|")


@theorem
def the_upper_sandwich_holds_at_every_far_time():
    """u = pot - T_Y, T_Y >= 0, pot <= B_k / (R - r), R > r give u <= B_k / (R - r).

    u = pot - T_Y <= pot since T_Y >= 0; and pot <= B_k / (R - r); transitivity.
    This is exactly R-E05 of the m1-extract-r ledger (gid g3563).
    The four antecedents are exactly those of the micro-implication. R > r is the first
    context in the same `with` so that the checker enters it (and so knows R - r is not
    zero) before it constructs the quotient in the third antecedent; it is the same
    hypothesis, not an extra one.
    """
    with (
        given(_r < _R),
        given(
            _u == _pot - _TY,
            _TY >= 0,
            _pot <= _Bk / (_R - _r),
        ),
    ):
        return show(_u <= _Bk / (_R - _r))
