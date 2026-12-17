"""Lemma o6-peaks-diverge-along-cycle: the peak of a visit is fixed by its binding, M ~ 1/beta.

Units of note 41: G times total mass is 1, so the outer Kepler term is 1 / R. All numbers are
dimensionless. M is the peak radius of a visit (R' = 0 there), j = h^2 the squared outer angular
momentum at the peak, H2 = H^2 the bound of note 41 section 1, S the visit radius, and b the binding

    b = 1 / M - j / (2 M^2),   that is   2 b M^2 = 2 M - j,

the outer Kepler energy at the peak with its sign flipped (note 38 section 1, note 39 section 1).

Joins made by reading (no program here checks them):
- `binding_at_the_peak` is shown for every place and velocity in space. What is read: Y is the far
  body's place from the pair centre and V = Y' its velocity, so the outer Kepler energy of note 41's
  units is |V|^2/2 - 1/|Y|; a peak of R = |Y| is a turn, R' = Y.V / R = 0; notes 38 and 39 scale by
  Y = S xi, V = zeta / sqrt(S), and their binding at the maximum is beta = -F = 1/|xi| - |zeta|^2/2
  (note 38 section 1); and the M, b, j of the theorems below are M = |Y|, b = 1/|Y| - |V|^2/2 and
  j = |Y x V|^2 at the peak, so their given 2 b M^2 = 2 M - j is what it shows.
- `visit_hypotheses`: M >= S, j <= H2 and S > 2 H2 on a visit. These are note 41 section 1 (the
  smallness H^2/S + C/S^2 < 1/2 and |h| < H when the pair is nearest). Not shown here.
Sources: notes 38, 39, 41, 143 (read, in this repository). Nothing outside is used.

What is shown here: the binding at a turn, 2 b M^2 = 2 M - j, and its scaling by S; from that and
the visit hypotheses, 3 / (4 b) <= M <= 1 / b, exact, and the choice of the binding bound
b0 = 3 / (4 T) that forces the peak above any target T.
"""

from totum import *

M, b, j, H2, S, T, b0 = (unknown(n, above=0) for n in ("M", "b", "j", "H2", "S", "T", "b0"))
# The far body: Y its place from the pair centre and V = Y' its velocity, in note 41's units. And
# xi, zeta, the same state in the scaled units of notes 38 and 39.
_Y = vector(*[unknown(f"Y{k}") for k in (1, 2, 3)])
_V = vector(*[unknown(f"V{k}") for k in (1, 2, 3)])
_xi = vector(*[unknown(f"xi{k}") for k in (1, 2, 3)])
_zeta = vector(*[unknown(f"zeta{k}") for k in (1, 2, 3)])


@theorem
def the_binding_at_a_turn_of_R():
    """At a turn of R = |Y|, that is Y.V = 0, put M = |Y|, b = 1/M - |V|^2/2 and j = |Y x V|^2.
    Then 2 b M^2 = 2 M - j. For every place Y that is not 0 and every velocity V, in space.

    At the turn the speed is all tangential: |Y x V|^2 = |Y|^2 |V|^2 - (Y.V)^2 = M^2 |V|^2.
    """
    with given(norm_squared(_Y) > 0, dot(_Y, _V) == 0):
        peak = sqrt(norm_squared(_Y))
        binding = 1 / peak - norm_squared(_V) / 2
        spin = norm_squared(cross(_Y, _V))
        return show(2 * binding * peak**2 == 2 * peak - spin)


@theorem
def the_scaled_binding_is_S_times_the_binding():
    """Notes 38 and 39 scale by the size S > 0: Y = S xi, V = zeta / sqrt(S), with time
    t = S^(3/2) tau. Their binding beta = 1/|xi| - |zeta|^2/2 is S times the binding
    b = 1/|Y| - |V|^2/2 of the same state. For every xi that is not 0 and every zeta, in space,
    at a turn or not."""
    with given(norm_squared(_xi) > 0):
        place, speed = _xi * S, _zeta * (1 / sqrt(S))
        binding = 1 / sqrt(norm_squared(place)) - norm_squared(speed) / 2
        scaled = 1 / sqrt(norm_squared(_xi)) - norm_squared(_zeta) / 2
        return show(scaled == S * binding)


@theorem
def binding_at_the_peak():
    """2 b M^2 = 2 M - j: the binding is the flipped outer Kepler energy at the turn R' = 0; and the
    scaled binding of notes 38 and 39 is S times it.

    Both are shown for every state, by the two theorems it calls. That these are the binding,
    peak and squared spin of the theorems below is read (the first join above).
    """
    return the_binding_at_a_turn_of_R() and the_scaled_binding_is_S_times_the_binding()


@theorem
def visit_hypotheses():
    """On a visit: M >= S, j <= H2 and S > 2 H2 (note 41 section 1). Not shown here."""
    return sorry("note 41 section 1: H^2 / S + C / S^2 < 1 / 2 and |h| < H with the pair nearest")


@theorem
def the_binding_is_at_most_one_over_the_peak():
    """b M <= 1, from 2 b M^2 = 2 M - j and j >= 0 (so b M^2 <= M, divide by M)."""
    with given(2 * b * M * M == 2 * M - j):
        return show(b * M * M <= M) and show(b * M <= 1, using=[b * M * M <= M])


@theorem
def the_binding_is_at_least_three_quarters_over_the_peak():
    """b M >= 3 / 4 when j <= H2, M >= S and S > 2 H2: 2 b M^2 = 2 M - j >= 2 M - M / 2.

    j <= H2 < S / 2 <= M / 2, so 2 b M^2 >= 3 M / 2, and dividing by 2 M gives b M >= 3 / 4.
    """
    with given(
        2 * b * M * M == 2 * M - j,
        j <= H2,
        M >= S,
        S > 2 * H2,
        example=[M == 4, S == 4, H2 == 1, j == 1, b == 7 / 32],
    ):
        return show(2 * j <= M) and show(4 * b * M * M >= 3 * M) and show(4 * b * M >= 3, using=[4 * b * M * M >= 3 * M])


@theorem
def a_small_enough_binding_forces_a_high_peak():
    """b < b0 = 3 / (4 T) gives M > T. From 4 b M >= 3 and 4 b0 T = 3: 4 b M >= 4 b0 T > 4 b T."""
    with given(4 * b * M >= 3, 4 * b0 * T == 3, b < b0):
        return show(4 * b * M >= 4 * b0 * T) and show(M > T, using=[4 * b * M > 4 * b * T])


@theorem
def the_whole_lemma():
    """The peak sandwich 3 <= 4 b M and b M <= 1, and the choice b0 = 3 / (4 T), up to the two joins."""
    return (
        the_binding_is_at_most_one_over_the_peak()
        and the_binding_is_at_least_three_quarters_over_the_peak()
        and a_small_enough_binding_forces_a_high_peak()
    )
