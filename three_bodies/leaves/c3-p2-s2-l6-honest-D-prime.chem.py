"""Finite checks for lemma c3-p2-s2-l6-honest-D-prime. Read the .md first.

Joins by reading, not checked here (all named in the .md, section 0):
- (J-U) Each verifier is a table: the time at which a pair (j, w) accepts, as in
  t2-dovetail-semidecision. The schedule below is the t2 schedule, cut at LIMIT.
- (J-X) The five kinds HIT, LEAVE, B, P, O partition the starts of energy below 0
  (`general_theorem.what_goes_on_for_ever_is_one_of_three_kinds`, read; it is not imported, since
  `use` looks beside this file and in the chemlean library, and general_theorem is in neither).
- (J-F) `general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found`, read. Named sorry
  below, as it is not called from here.
- (J-R), (J-Z), (J-S) and S2-l1: see the .md.
- Soundness of each verifier is an input of the model, not a result.
The 1-d section model of part 3 is made up: Delta(x) = x - 1/3. It illustrates Theorem R and proves
nothing about the real v*. No outside source was read. Float runs: none. All numbers are exact.
"""

from fractions import Fraction
from itertools import product

from chemlean import *

KINDS = ["HIT", "LEAVE", "B", "P", "O"]
WHOLE = ["HIT", "LEAVE"]  # the F branch for E < 0
LIMIT = 6


# --- 1. The schedule of D' (t2), on a finite model. ---


def dovetail(accept, nverif):
    """Stage s tests verifier j <= s, for s steps. Returns (stage, j) or None."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(nverif, s) + 1):
            t = accept.get(j)
            if t is not None and t <= s:
                return (s, j)
    return None


def models(answers, truth):
    """All acceptance tables (time in {none, 1, 2}) that are sound for `truth`:
    a verifier may accept only if its answer is the true kind."""
    options = [[None, 1, 2] if a == truth else [None] for a in answers]
    for row in product(*options):
        yield {j + 1: t for j, t in enumerate(row) if t is not None}


@theorem
def a_sound_dovetail_never_outputs_a_wrong_kind():
    """Every list of three verifiers over the five kinds, every true kind, every sound table."""
    for answers in product(KINDS, repeat=3):
        for truth in KINDS:
            for acc in models(answers, truth):
                out = dovetail(acc, 3)
                if out is not None and answers[out[1] - 1] != truth:
                    return False
    return True


@theorem
def with_no_verifier_for_P_the_dovetail_never_halts_on_P():
    """Answers HIT, LEAVE, B, O only. A start whose true kind is P is never accepted."""
    for answers in product(["HIT", "LEAVE", "B", "O"], repeat=3):
        for acc in models(answers, "P"):
            if dovetail(acc, 3) is not None:
                return False
    return True


@theorem
def halts_on_every_start_of_the_F_branch_when_the_F_verifiers_are_complete():
    """If some verifier with the true answer HIT or LEAVE accepts, D' halts with that answer."""
    for answers in product(KINDS, repeat=3):
        for truth in WHOLE:
            for acc in models(answers, truth):
                if not acc:
                    continue
                out = dovetail(acc, 3)
                if out is None or answers[out[1] - 1] != truth:
                    return False
    return True


@theorem
def a_halt_on_B_or_O_needs_a_B_or_O_verifier():
    """Whatever halts on a start of kind B (or O) has answer B (or O). Halting is not promised."""
    for answers in product(KINDS, repeat=3):
        for truth in ["B", "O"]:
            for acc in models(answers, truth):
                out = dovetail(acc, 3)
                if out is not None and answers[out[1] - 1] != truth:
                    return False
    return True


# --- 2. Pair energy below zero (exact algebra, every case). ---


@theorem
def a_positive_speed_leaver_leaves_a_bound_pair_below_zero_energy():
    """In the limit E = (1/2) mu c^2 + E_pair. With mu > 0, c > 0, E < 0: E_pair < E < 0."""
    e_tot, e_pair = unknown("E", "J"), unknown("E_pair", "J")
    mu, c = unknown("mu", "kg", above=0), unknown("c", "m/s", above=0)
    with given(e_tot < 0, e_tot == mu * c**2 / 2 + e_pair):
        below = show(e_pair < 0, using=[mu * c**2 > 0])
    return below


# --- 3. Theorem R on a made-up one-dimensional section. ---

STAR = Fraction(1, 3)  # the toy threshold: Delta(x) = x - 1/3, P exactly at Delta = 0
GRID = [Fraction(k, 96) for k in range(97)]  # rational starts of the toy, 1/3 = 32/96 among them
CELLS = [(Fraction(a, 8), Fraction(b, 8)) for a in range(8) for b in range(a + 1, 9)]


def toy_kind(x):
    delta = x - STAR
    return "P" if delta == 0 else ("LEAVE" if delta > 0 else "B")


def inside(x, cell):
    return cell[0] < x < cell[1]


@theorem
def a_robust_verifier_for_P_that_accepts_the_threshold_is_unsound():
    """A robust verifier accepts a union of open intervals. Each open interval with rational ends
    (here: eighths) around 1/3 holds a rational start with Delta > 0, of kind LEAVE. So no sound
    robust verifier with answer P accepts 1/3: a union accepts 1/3 only through one of its cells."""
    hits = [c for c in CELLS if inside(STAR, c)]
    if not hits:
        return False
    for cell in hits:
        if not any(inside(x, cell) and toy_kind(x) == "LEAVE" for x in GRID):
            return False
    return True


@theorem
def the_point_verifier_is_sound_and_not_robust():
    """`accept iff x == 1/3` is sound for P on the toy and accepts 1/3. No open cell is inside its
    accepting set: each cell around 1/3 holds a grid point that it rejects. So the toy shows that
    soundness alone does not force divergence on Z; robustness does (Theorem R and item (b) of the .md)."""
    accepted = [x for x in GRID if x == STAR]
    sound = all(toy_kind(x) == "P" for x in accepted)
    not_robust = all(
        any(inside(x, c) and x != STAR for x in GRID) for c in CELLS if inside(STAR, c)
    )
    return sound and accepted == [STAR] and not_robust


# --- 4. Named steps not shown here. ---


@theorem
def the_F_verifiers_below_zero_are_sound_and_complete():
    """(J-F): general_theorem part 3, read, not called."""
    return sorry(
        "general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found (read, not run"
        " here): a hit, or a positive-speed leaver of a bound pair with its later hit decided,"
        " is found in finite time and the output is true"
    )


@theorem
def a_robust_sound_verifier_accepts_no_start_of_P():
    """Theorem R of the .md, the real flow. Hand proof in section 4, from (J-Z), (J-R) and g5-p2."""
    return sorry(
        "Theorem R: a verifier whose accepting set of rational starts is relatively open, and that"
        " is sound on rational starts, accepts no start of P. Hand proof from P1 (last crossing on"
        " Sigma, H16), g5-p2 Step 1 (both signs near Sigma), FAST sound, and continuous dependence"
    )


@theorem
def a_separation_gives_a_complete_P_verifier():
    """Direction (<=) of Theorem L of the .md. Not shown."""
    return sorry(
        "global phi of S2-l1 (with its J6 and the extension to computable section states), plus"
        " computable crossing states of rational starts and a decided no-hit before the crossing,"
        " give a sound and complete P-verifier on rational starts"
    )
