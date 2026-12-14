"""Probe: the literal row B4A2-05 with only its six stated antecedents, no B_min > 0."""
from chemlean import *

u = unknown("u")
Bk = unknown("B_k")
Bmin = unknown("B_min")
R = unknown("R", above=0)
D = unknown("D", above=0)
c = unknown("c")


@theorem
def literal_row():
    with given(u >= c * Bk / R, Bk >= Bmin, R <= D, R > 0, c > 0, D > 0):
        return show(u >= c * Bmin / D)
