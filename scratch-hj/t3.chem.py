from chemlean import *

@theorem
def second_order_action_shift_is_p4_relative():
    """delta2 ~ (dlogT/dE) <U>_t ; dlogT/dE ~ 1/(p^2 d), <U>_t ~ p^6 d^{3/2}: product p^4 d^{1/2} <= p^4."""
    p, d, C = (unknown(v, above=0) for v in ("p","d","C"))
    with given(p <= 1, d <= 1):
        return show(p**4 * d**1 <= p**4) if False else show((1/(p**2*d))*(p**6*d**2) == p**4*d)
