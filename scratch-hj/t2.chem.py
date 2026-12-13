from chemlean import *

@theorem
def kep_change_of_variable():
    e, W, cE, s2 = (unknown(v) for v in ("e", "W", "cE", "s2"))
    with given(W > 0, s2 > 0, s2**2 == 1 - e**2, (1 - e*cE)*W == s2**2,
               example=[e == 0, W == 1, cE == 1, s2 == 1]):
        return show(s2**7 * W == s2**3 * W**3 * (1 - e*cE)**2)

@theorem
def pure_identity():
    q0, p, K, D, rho = (unknown(v, above=0) for v in ("q0","p","K","D","rho"))
    a = 2*q0*D/(rho*K)
    b = 2*p**2*D/rho
    return show(a**3 * p**6 * K == q0**3 * (b**3/K**2))
