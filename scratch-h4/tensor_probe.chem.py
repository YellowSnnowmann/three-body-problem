from chemlean import *

p = unknown("p")
rho = unknown("rho")
Y1, Y2, Y3 = (unknown(v) for v in ("Y1", "Y2", "Y3"))
P1 = unknown("P1")

@theorem
def probe_R_deriv():
    with given(p > 0, rho > 0, Y1 * Y1 + Y2 * Y2 + Y3 * Y3 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2 + Y3 * Y3)
        return show(change(R, [(Y1, 1)]) == Y1 / R)

@theorem
def probe_xi_row():
    with given(p > 0, rho > 0, Y1 * Y1 + Y2 * Y2 + Y3 * Y3 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2 + Y3 * Y3)
        xi = 1 / (p**2 * R)
        N1 = Y1 / R
        dxi_dY1 = change(xi, [(Y1, 1)])
        bracket = (1 / (rho * p)) * dxi_dY1
        return show(bracket == -(p / rho) * xi**2 * N1)

@theorem
def probe_sphere_row():
    with given(p > 0, rho > 0, Y1 * Y1 + Y2 * Y2 + Y3 * Y3 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2 + Y3 * Y3)
        xi = 1 / (p**2 * R)
        N1 = Y1 / R
        N2 = Y2 / R
        dN1_dY2 = change(N1, [(Y2, 1)])
        bracket = (1 / (rho * p)) * dN1_dY2
        return show(bracket == (p / rho) * xi * (0 - N1 * N2))
