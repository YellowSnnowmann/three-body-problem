from chemlean import *

gamma, gp, a, q = (unknown(n) for n in ("gamma", "gp", "a", "q"))

@theorem
def abs_product_general():
    X, Y = unknown("X"), unknown("Y")
    return show(abs(X) * abs(Y) == abs(X * Y))

@theorem
def abs_scale_by_q2():
    X, q = unknown("X"), unknown("q")
    with given(q != 0):
        return show(abs(X) * q**2 == abs(X * q**2))

@theorem
def t1_step1():
    with given(q != 0):
        u, v = unknown("u"), unknown("v")
        with given(u >= 0, u**2 == (gamma - a / q)**2, v >= 0, v**2 == (gp - a / q)**2):
            return show(u * v == abs((gamma - a / q) * (gp - a / q)))
