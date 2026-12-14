from chemlean import *

_energy = unknown("E")
_pair_energy = unknown("E_pair")
_pair_motion = unknown("T_pair")
_pair_pull = unknown("U_pair")
_total_motion = unknown("T_total")
_total_pull = unknown("U_total")
_far_motion = unknown("T_Y", above=0)
_far_pull = unknown("pot")
_u = unknown("u")


@theorem
def the_energy_split_gives_the_margin():
    with given(
        _energy == _total_motion - _total_pull,
        _total_motion == _pair_motion + _far_motion,
        _total_pull == _pair_pull + _far_pull,
        _pair_energy == _pair_motion - _pair_pull,
        _u == _pair_energy - _energy,
    ):
        return show(_u == _far_pull - _far_motion) and show(_u <= _far_pull)
