"""Arithmetic behind s2-switch-certificate-carry.md.

Checked: (1) under the gate, jk is strictly nearer than the minimal gap, so a switch between
two pairs that share the gated body cannot happen; (2) the band of the hysteresis h lies in the
gate band; (3) a fixed loss c per switch uses up any margin e after e/c switches; (4) the
margin identity E_pair - E = U_far - T_far. Joins by reading are listed in the md file. One
named sorry: the open carry across a compact segment. The gate itself (note 107: y < t in the
band) is shown for every state by `m2-note-107-gate`; read are its joins J1 (its unknowns are note
107's state in Jacobi arrows), J2 (p = min(r_ij, r_ik) and the other named unknowns) and J3 (modus
ponens from its checked theorems).
"""

from totum import *

_gate = use("m2-note-107-gate")


@theorem
def under_the_gate_the_third_pair_is_strictly_nearest():
    """y = l/p < t < 1 and p > 0 give l = y p < p. At a switch to Q the gap p = g_Q is minimal,
    so l >= p. The two cannot both hold."""
    t, y, p, l = (unknown(s) for s in ("t", "y", "p", "l"))
    with given(t < 1, y < t, p > 0, l == y * p, example=[t == 1 / 2, y == 1 / 4, p == 1, l == 1 / 4]):
        return show(l < p)


@theorem
def a_switch_state_is_in_the_gate_band_when_h_is_at_most_the_gate_h():
    """At a switch g_P = h g_Q. If 1 < h <= hg then g_P <= hg g_Q, so max(g_P, g_Q) <= hg p."""
    h, hg, g = (unknown(s) for s in ("h", "hg", "g"))
    with given(h <= hg, g > 0, example=[h == 1001 / 1000, hg == 501 / 500, g == 1]):
        return show(h * g <= hg * g)


@theorem
def a_fixed_loss_per_switch_uses_up_any_margin():
    """If every switch loses at least c > 0 and N c >= e, then e - N c <= 0: no positive margin
    is left after N switches."""
    e, c, N = (unknown(s) for s in ("e", "c", "N"))
    with given(c > 0, N * c >= e, example=[e == 1, c == 1 / 10, N == 10]):
        return show(e - N * c <= 0)


@theorem
def the_margin_is_the_far_pull_minus_the_far_motion():
    """E = E_pair + T - U with T, U the far body's kinetic energy about the pair and its pull
    on the pair. So E_pair - E = U - T."""
    Ep, T, U, E = (unknown(s) for s in ("Ep", "T", "U", "E"))
    with given(E == Ep + T - U):
        return show(Ep - E == U - T)


@theorem
def the_gate_itself_is_note_107():
    """Note 107 sections 1 and 2: if (1) holds at y = t and y = 1+h for the body i, then throughout
    the band max(r_ij, r_ik) <= h min(r_ij, r_ik) the ratio y = r_jk / min(r_ij, r_ik) is below t.
    Shown for every state in space, with W > 0 and 0 < t < 1, by `the_gate_excludes_the_band` of
    `m2-note-107-gate`."""
    return _gate.the_gate_excludes_the_band()


@theorem
def the_margin_across_a_compact_segment_with_switches():
    """Open. This is node B / M2: from a margin e at one turn, a margin e'' > 0 at the next, on
    a level where the gate does not exclude the switch. The number of switches is finite on any
    finite time (dwell time) but unbounded over the tail."""
    return sorry("carry_margin_across_switches: no bound on the segment length is known")


if __name__ == "__main__":
    pass
