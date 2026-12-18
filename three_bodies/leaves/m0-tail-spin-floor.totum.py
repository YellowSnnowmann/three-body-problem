"""Leaf m0-tail-spin-floor: what a finitely specified forward-invariant J with all gaps >= d can be.

The statement is open at its core (see `m0-tail-spin-floor.md`). What is shown here is the exact
arithmetic of two hand steps and a finite toy of the Liouville step. What is a named `sorry` is
what no program here checks.

Joins by reading (no program checks them):
  1. Liouville: the flow keeps the microcanonical measure on a regular level of the reduced
     space, and that measure is positive on open sets. Textbook, NOT read here.
  2. Painleve, as it is used here: a solution whose gaps stay >= d > 0 extends while they do
     (energy bounds the speeds). Since 2026-12-18 this is the extension half of J3 of
     s2-compact-spin-bootstrap (a named sorry there), which `only_collisions_stop_the_flow`
     calls; Painleve's full statement (a solution that stops ends in a collision) is not used.
  3. The Sundman-type step (Lemma S in the .md) is a hand proof. Here only its algebra is
     checked at exact rational samples. Samples are not a proof of an identity; the .md
     proves it by hand.
  4. A float run of Lemma S on 37 random planar starts (stopped at gap 0.01) was made while writing. Evidence only
     and is not part of this file.
Sources: Sundman 1912 (quoted from memory, NOT read; nothing rests on it, Lemma S is
re-derived). `the_end_state.totum.py`, `leaves/m0-pair-floor-from-spin.md`: read.
"""

from fractions import Fraction as Q
from itertools import product

from totum import *

_bootstrap = use("s2-compact-spin-bootstrap")

# --- 1. Algebra of Lemma S (descent step). ---


def g_derivative_gap(a, ip, ell2, absE):
    """With I = a^2, z = I'^2, and the bound I'' >= L^2/I + z/(4 I) - 2|E| used at its edge
    (equality), return G' - 4 |E| |I'| I^(-1/2) for G = (z + 4 L^2) I^(-1/2).
    It must be 0 at the edge, so G' <= 4 |E| |I'| I^(-1/2) when I' < 0 (the inequality is
    multiplied by 2 I' < 0, which turns it round)."""
    I = a * a
    z = ip * ip
    ipp = ell2 / I + z / (4 * I) - 2 * absE
    zprime = 2 * ip * ipp
    Gprime = zprime / a - Q(1, 2) * (z + 4 * ell2) * ip / (a**3)
    return Gprime - (-4 * absE * ip / a)


@theorem
def the_descent_identity_holds_at_exact_samples():
    """G' equals -4 |E| I' I^(-1/2) at the edge of the bound, on a grid of exact rationals.
    So with I' < 0 (so that -I' = |I'|) the bound gives G' <= 4 |E| |I'| I^(-1/2)."""
    ok = True
    for a, ip, ell2, absE in product(
        [Q(1, 3), Q(1), Q(5, 2), Q(7)], [Q(-1, 5), Q(-3), Q(-11, 2)], [Q(1, 4), Q(2), Q(9)], [Q(1, 8), Q(3)]
    ):
        ok &= g_derivative_gap(a, ip, ell2, absE) == 0
    return ok


@theorem
def the_closing_inequality_gives_the_floor():
    """From 4 l^2 / b <= 4 l^2 / a + 8 |E| (a - b) with 0 < b < a:
    4 l^2 (a - b) / (a b) <= 8 |E| (a - b), so l^2 <= 2 |E| a b, so b >= l^2 / (2 |E| a).
    Checked: at b = l^2 / (2 |E| a) the first inequality is an equality, and it fails below."""
    ok = True
    for ell2, absE, a in product([Q(1, 4), Q(2), Q(9)], [Q(1, 8), Q(3)], [Q(1, 2), Q(2), Q(6)]):
        b = ell2 / (2 * absE * a)
        if b >= a:
            continue
        lhs = lambda b: 4 * ell2 / b
        rhs = lambda b: 4 * ell2 / a + 8 * absE * (a - b)
        ok &= lhs(b) == rhs(b)
        ok &= lhs(b / 2) > rhs(b / 2)
    return ok


# --- 2. A finite toy of the Liouville step. ---


@theorem
def toy_forward_invariant_set_of_a_bijection_is_invariant():
    """Toy for 'finite measure + forward invariant => invariant': on Z_8 with the bijection
    x -> x + 3, every J with phi(J) subset J has phi(J) = J. Exhaustive over all 256 subsets.
    This is the counting form of mu(phi J) = mu(J), mu(J) finite. The real step is the
    named `sorry` `liouville_measure_is_invariant`."""
    n = 8
    for mask in range(1 << n):
        J = {x for x in range(n) if mask >> x & 1}
        img = {(x + 3) % n for x in J}
        if img <= J and img != J:
            return False
    return True


@theorem
def toy_decreasing_function_is_constant_on_cycles():
    """Toy for the Lyapunov collapse: if V(phi x) <= V(x) for the bijection above, V is constant.
    Exhaustive over V: Z_8 -> {0,1,2}, 6561 maps."""
    n = 8
    for V in product(range(3), repeat=n):
        if all(V[(x + 3) % n] <= V[x] for x in range(n)):
            if len(set(V)) != 1:
                return False
    return True


# --- 3. Named steps that are not shown. ---


@theorem
def liouville_measure_is_invariant():
    """The microcanonical measure on a regular level of the reduced space (planar: translations and
    rotation removed, level of H) is kept by the flow, and is positive on nonempty open sets.
    Used by Theorems B and C of the .md. The level has no critical point of H away from relative
    equilibria. Textbook; J1."""
    return sorry(
        "Liouville's theorem on the reduced level, positive density, regular away from relative"
        " equilibria: textbook, not read"
    )


@theorem
def only_collisions_stop_the_flow():
    """What J2 is used for (J* closed, and the flow defined on J, md section 3): a solution whose
    gaps stay >= d > 0 extends while they do, so one with gaps >= d wherever it is defined is
    defined for all t >= 0. This is the extension half of J3 of s2-compact-spin-bootstrap
    (`the_set_of_good_times_is_open_and_closed`: gaps >= d bound U, the energy bounds the speeds,
    and the solution extends), called here since 2026-12-18. Until then this said Painleve's full
    theorem (a solution that cannot be continued ends in a collision), which nothing here uses."""
    return _bootstrap.the_set_of_good_times_is_open_and_closed()


@theorem
def min_gap_is_continuous_through_collision():
    """For fixed T, x -> min over [0,T] of the smallest gap along the orbit of x is continuous on
    the level, also at states that hit before T (value 0). Used only for the continuity
    obstruction (Theorem E). Regularization, textbook; J3."""
    return sorry("continuity of the regularized binary-collision flow: textbook, not read")


@theorem
def the_open_core():
    """The weaker target, reduced: given the isolated-pair floor (Lemma S + m0-pair-floor-from-spin),
    what remains is a lower bound for the pair spin |s| of every close pair along the whole tail,
    and the pair energy eps <= 0 there. No such bound is known for a start with no symmetry.
    b4-a-admission-assembled-predicate (its Tail disjunct) and node_m's eps leaf call it too."""
    return sorry(
        "OPEN: lower bound, from exact data, for the spin of the close pair at every near-encounter"
        " on [t0, infinity), and the pair energy eps <= 0 there; it would give NOHIT on the tail"
    )
