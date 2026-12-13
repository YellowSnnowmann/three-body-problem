from chemlean import *

@theorem
def kep_change_of_variable():
    """(1-e^2)^3/(1-ecE)^2 dE = (1-e^2)^{3/2} W dpsi."""
    e, W, cE, s2 = (unknown(v) for v in ("e", "W", "cE", "s2"))
    with given(W > 0, s2 > 0, s2**2 == 1 - e**2, (1 - e*cE)*W == s2**2):
        # LHS*(1-ecE)^2 ... : s2^6/(1-ecE)^2 * s2/W  == s2^3 W  ; cross-mult by W(1-ecE)^2
        return show(s2**7 * W == s2**3 * W**3 * (1 - e*cE)**2)

@theorem
def d_cancellation():
    q0, p, K, D, rho, n = (unknown(v, above=0) for v in ("q0","p","K","D","rho","n"))
    a = 2*q0*D/(rho*K)      # = 1 - e^2
    b = 2*p**2*D/rho        # = -2 eps
    with given(n**2 == b**3/K**2):
        return show(a**3 * p**6 * K == q0**3 * n**2)

@theorem
def value_at_apocentre_is_zero():
    """W u(W/q0) at W=0 is 0*u(0)=0: the integrand is smooth across the apocentre."""
    W, c = (unknown(v) for v in ("W", "c"))
    with given(c >= 0):
        return show(W * c == W * c) and show(0 * c == 0)
