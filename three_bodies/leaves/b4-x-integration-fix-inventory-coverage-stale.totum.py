"""Lemma b4-x-integration-fix-inventory-coverage-stale.  See the .md of the same stem.

Group x-integration.  Residuals x-integration-r23 and x-integration-r93..r99: the non-H
coverage ledger and the stale corrections.

WHAT THIS PROGRAM CHECKS.  Unlike the first version of this leaf, this program READS THE
REPOSITORY at check time -- the leaves directory, the two round indexes, the five CORE-c*.md
notes, CONTINUE.md and three_bodies/general_theorem.totum.py -- and asserts every count, every
H/non-H partition, every file-existence claim and every quoted correction string in the
ledger.  So the ledger's conformance to the repository is machine-checked here, not read off
disk by hand and copied in as a literal.  The value-moving corrections are checked as exact
fractions.  The program proves nothing about the motion; no node is composed or closed.

JOINS MADE BY READING (no program below checks them; the .md names them):

  J1. ATTRIBUTION.  That a correction's carrier leaf is the leaf whose ARGUMENT establishes the
      corrected form.  The program checks the carrier file exists, is not an H file, and
      contains the recorded old and new strings; it does not check that the carrier owns the
      argument (a leaf that merely quotes the correction would pass the string test too).
  J2. THE CORE-c1 READING.  That the sentence quoted from CORE-c1-drift.md means c1's positive
      side lies in subtree H's domain.  The program checks the sentence is present verbatim.
  J3. THE PROVER MAPPING.  That `totum --sorries general_theorem.totum.py` lists exactly the
      one `sorry(` call the program counts in the source, and that F2 and its premises are not
      on that list.  The program checks the source text; the per-theorem regret list is the
      prover's, reported by the run in the .md.
"""

import os
import re

from totum import *

_HERE = os.path.dirname(os.path.abspath(__file__))
_REPO = os.path.dirname(os.path.dirname(_HERE))

# Index files (not leaves).  From the round indexes and this run's own outputs.
_INDEX = frozenset(
    {
        "README",
        "ROUND2",
        "H-ROUND2",
        "H-README",
        "ROUND3",
        "B-NONH-AUDIT",
        "LEAF_B",
        "CONTINUE",
    }
)

# H-owned file prefixes (the exclusion this fleet must never cross).
_H_PREFIXES = ("h-", "CORE-H-", "r3-k")


def _read(name):
    """Read a file in the leaves directory."""
    with open(os.path.join(_HERE, name), encoding="utf-8") as handle:
        return handle.read()


def _read_repo(rel):
    """Read a file relative to the repository root."""
    with open(os.path.join(_REPO, rel), encoding="utf-8") as handle:
        return handle.read()


_FILES = frozenset(os.listdir(_HERE))
_MD = frozenset(n[:-3] for n in _FILES if n.endswith(".md"))


def _md_links(text):
    """The leaf stems a markdown file links to as `[...](stem.md)`."""
    return {m for m in re.findall(r"\]\(([A-Za-z0-9._-]+)\.md\)", text)}


_README = _read("README.md")
_README_LINKS = frozenset(_md_links(_README) - _INDEX)
_ROUND2 = _read("ROUND2.md")
_HROUND2 = _read("H-ROUND2.md")


def _set_aside():
    """The 21 leaves set aside in round 1 (ROUND2.md, 'Lemmas set aside in round 1')."""
    lines = _ROUND2.splitlines()
    start = lines.index("## Lemmas set aside in round 1")
    out = []
    for line in lines[start:]:
        m = re.match(r"\|\s*\[([A-Za-z0-9._-]+)\]", line)
        if m:
            out.append(m.group(1))
    return frozenset(out)


_SET_ASIDE = _set_aside()
_ROUND1 = _README_LINKS | _SET_ASIDE

# Round-2 files, split by which index names them.
_R2 = frozenset(s for s in _MD if s.startswith("r2-"))
_R2_NONH = frozenset(s for s in _R2 if s in _ROUND2 and s not in _HROUND2)
_R2_H = frozenset(s for s in _R2 if s in _HROUND2 and s not in _ROUND2)
_R2_BOTH = frozenset(s for s in _R2 if s in _HROUND2 and s in _ROUND2)
_R2_NEITHER = frozenset(s for s in _R2 if s not in _HROUND2 and s not in _ROUND2)

# The hard-core leaves c1..c5.
_HARDCORE = {f"c{i}": frozenset(s for s in _MD if s.startswith(f"c{i}-")) for i in range(1, 6)}

# Every non-H leaf stem this fleet owns, and the ones with no companion program.
_NONH_STEMS = _ROUND1 | _R2_NONH
_NO_PROGRAM = frozenset(s for s in _NONH_STEMS if (s + ".totum.py") not in _FILES)

# Group buckets of the 85 round-1 non-H leaves (longest prefix first, so m1o != m1).
_BUCKET_PREFIXES = ("s1", "s2", "m0", "m1o", "m2", "f3", "t1", "t2", "t3", "a", "r", "p", "o")


def _bucket(stem):
    for p in _BUCKET_PREFIXES:
        if stem.startswith(p):
            return p
    return "?"


_BUCKETS = {}
for _s in _ROUND1:
    _BUCKETS[_bucket(_s)] = _BUCKETS.get(_bucket(_s), 0) + 1

# The stale corrections: id, carrier stem, and the strings its text must contain.
_CORRECTIONS = (
    ("s1-far-gap", "s1-far-gaps-and-pair-identity", ("d <= 2a", "d <= a")),
    ("reentry-loss", "m1o-reentry-same-pair-gap-floor", ("S^-2", "S^ minus 3 over 2")),
    (
        "t3-zero-measure",
        "r2-g9-t3-rational-points-on-thin-sets",
        ("can contain every rational point",),
    ),
    ("grid-route", "r2-g6-r-ch-exponent-chain", ("2H + 5",)),
    ("grid-route-r4", "r4-exponent-comparison", ("2H + 5",)),
    ("sandwich", "c2-m1-a1-margin-iff-bounded-apocentres", ("2325/4802", "275/686")),
    ("c3-p2-l3", "c3-p2-s1-l3-liouville-gap-ladder", ("c3-p2-s1-l4",)),
    ("c3-p2-l5", "c3-p2-s1-l5-beyond-all-orders-remainder", ("H16",)),
    (
        "b5-only-nb",
        "c5-s2tail-B5-what-is-left-of-the-margin-core",
        ("only part of S2 not covered",),
    ),
)

_C1_NOTE = _read("CORE-c1-drift.md")
_CONTINUE = _read_repo("CONTINUE.md")
_GENERAL = _read_repo(os.path.join("three_bodies", "general_theorem.totum.py"))


def _is_h(name):
    """True for an H-owned leaf stem or index."""
    return name in ("H", "H-README", "H-ROUND2") or any(name.startswith(p) for p in _H_PREFIXES)


# =====================================================================================
# (a) F2 is already shown, with no sorry (x-integration-r23).
# =====================================================================================


@theorem
def f2_rests_on_no_sorry_in_the_source():
    """F2 (`a_hit_or_a_leaver_with_speed_to_spare_is_always_found`) and its premises carry no
    `sorry`.  Read from the source: the file makes exactly one `sorry(` call, and it is inside
    `what_is_left_is_open` (the open part 4), not in F2 or its premises.  The prover agrees:
    `--sorries` lists only `what_is_left_is_open` (run in the .md)."""
    one_sorry = _GENERAL.count("sorry(") == 1
    open_part = "def what_is_left_is_open():" in _GENERAL and "return sorry(" in _GENERAL
    names = (
        "a_hit_or_a_leaver_with_speed_to_spare_is_always_found",
        "by_any_time_there_is_an_answer",
        "each_kind_of_leaving_is_found",
        "a_later_hit_is_decided_too",
        "above_zero_energy_someone_leaves",
    )
    present = all(f"def {n}():" in _GENERAL for n in names)
    return one_sorry and open_part and present


@theorem
def the_general_theorem_has_ten_theorems():
    """`general_theorem.totum.py` carries ten `@theorem`s, matching the prover's
    `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`."""
    return _GENERAL.count("@theorem") == 10


# =====================================================================================
# (b) The round-1 proof base is 85 = 64 README links + 21 set aside (r93, r94).
# =====================================================================================


@theorem
def the_round_one_base_is_64_plus_21():
    """The 85 round-1 non-H leaves are the 64 linked in README.md plus the 21 set aside in
    ROUND2.md -- disjoint, and every file present on disk.  Read from the two indexes."""
    present = all((s + ".md") in _FILES for s in _ROUND1)
    return (
        len(_README_LINKS) == 64
        and len(_SET_ASIDE) == 21
        and len(_ROUND1) == 85
        and not (_README_LINKS & _SET_ASIDE)
        and present
    )


@theorem
def the_round_one_group_counts_sum_to_85():
    """The 85 round-1 non-H leaves, by group: a1-a7 7; s1 7; s2 10; m0 5; m1o 8; m2 5;
    r 7; p 10; o 8; f3 9; t1-t3 9.  Counted from the stems on disk.  The 21 set-aside
    leaves are INSIDE the 85, not on top of it (85 + 21 = 106 is wrong)."""
    want = {
        "a": 7,
        "s1": 7,
        "s2": 10,
        "m0": 5,
        "m1o": 8,
        "m2": 5,
        "r": 7,
        "p": 10,
        "o": 8,
        "f3": 9,
        "t1": 3,
        "t2": 2,
        "t3": 4,
    }
    return want == _BUCKETS and _BUCKETS["t1"] + _BUCKETS["t2"] + _BUCKETS["t3"] == 9


@theorem
def the_two_prefixed_round_one_leaves_are_in_readme():
    """Two round-1 leaves carry an `r2-`/`r3-` name -- `r2-hypotheses-at-later-crossings` and
    `r3-grid-approximation` -- so a prefix-only rule that drops every `r2-*`/`r3-*` name would
    lose them.  Both are in the README set (the refinement over the earlier inventory leaf,
    which claimed a prefix rule covers all 85 with no orphan)."""
    return (
        "r2-hypotheses-at-later-crossings" in _README_LINKS
        and "r3-grid-approximation" in _README_LINKS
        and "r2-hypotheses-at-later-crossings" not in _R2_NONH
    )


@theorem
def the_round_two_base_partitions():
    """The `r2-*` files number 179 on disk and split 99 (ROUND2, non-H) + 79 (H-ROUND2, H) +
    1 (`r2-hypotheses-at-later-crossings`, a round-1 README leaf), with none in both indexes.
    Read from the two indexes, not trusted from a header."""
    return (
        len(_R2) == 179
        and len(_R2_NONH) == 99
        and len(_R2_H) == 79
        and len(_R2_BOTH) == 0
        and frozenset({"r2-hypotheses-at-later-crossings"}) == _R2_NEITHER
    )


@theorem
def the_non_h_leaf_base_totals():
    """The non-H leaf base: 85 (round 1) + 99 (round 2) + 75 (hard core c1..c5) = 259, all read
    from disk.  A group that reads the proof base as the 85 round-1 leaves alone drops 174."""
    hard = sum(len(_HARDCORE[f"c{i}"]) for i in range(1, 6))
    hard_split = [len(_HARDCORE[f"c{i}"]) for i in range(1, 6)]
    return (
        len(_ROUND1) + len(_R2_NONH) + hard == 259
        and len(_R2_NONH) + hard == 174
        and hard == 75
        and hard_split == [15, 14, 15, 16, 15]
    )


# =====================================================================================
# (c) The prefix triage: which same-numbered `r2-gN` leaves are non-H (r95).
# =====================================================================================


def _g_group(g):
    """The `r2-g<g>-*` stems on disk."""
    return frozenset(s for s in _R2 if s.startswith(f"r2-g{g}-"))


def _g_marker(g, marker):
    """Those `r2-g<g>-<marker>-*` stems."""
    return frozenset(s for s in _g_group(g) if s.startswith(f"r2-g{g}-{marker}-"))


@theorem
def the_prefix_triage_partitions_g2_to_g5():
    """For g2..g5 the marker suffix (m1/s2/ledger/p2) is non-H (in ROUND2) and every other
    `r2-gN` leaf of that number is H (in H-ROUND2): the marker set and the rest partition the
    group's files on disk.  Counts 11/9, 9/9, 10/10, 9/10."""
    pairs = ((2, "m1"), (3, "s2"), (4, "ledger"), (5, "p2"))
    counts = []
    for g, marker in pairs:
        mk = _g_marker(g, marker)
        rest = _g_group(g) - mk
        if not (mk <= _R2_NONH and rest <= _R2_H and (mk | rest) == _g_group(g)):
            return False
        counts.append((len(mk), len(rest)))
    return counts == [(11, 9), (9, 9), (10, 10), (9, 10)]


@theorem
def the_h_owned_g1_g6_leaves_are_h():
    """The H-owned same-numbered leaves: `r2-g1-h21-*` and `r2-g1-h22-*` are H, and for g6 the
    `r2-g6-r-*` leaves are non-H while `r2-g6a-`/`g6b-`/`g6c-` are H.  So triage by prefix must
    treat those as H too, not only the four markers."""
    g6_nonh = _g_marker(6, "r")
    g6_h = frozenset(s for s in _R2 if s.startswith(("r2-g6a-", "r2-g6b-", "r2-g6c-")))
    g1_h = frozenset(s for s in _g_group(1) if s.startswith(("r2-g1-h21-", "r2-g1-h22-")))
    g6_all_disk = frozenset(s for s in _R2 if s.startswith("r2-g6"))
    return (
        g1_h <= _R2_H
        and len(g1_h) == 9
        and g6_nonh <= _R2_NONH
        and len(g6_nonh) == 11
        and g6_h <= _R2_H
        and len(g6_h) == 32
        and (g6_nonh | g6_h) == g6_all_disk
    )


# =====================================================================================
# (d) The CORE-c1 handoff to H, and c1's retirement into cores 4 and 5 (r96).
# =====================================================================================


@theorem
def the_c1_handoff_sentences_are_in_the_note():
    """CORE-c1-drift.md hands the spatial-isosceles strategy to H and retires c1 as a separate
    core.  Read from the note: 'Whoever owns H should be given b2, b3 T4, b4 Theorem A and b6.'
    and 'It is not a separate problem.' and 'retire c1 as a separate hard core' are present
    verbatim."""
    return (
        "Whoever owns H should be given b2, b3 T4, b4 Theorem A and b6." in _C1_NOTE
        and "It is not a separate problem." in _C1_NOTE
        and "retire c1 as a separate hard core" in _C1_NOTE
        and "every positive result of strategy B is a result inside subtree H's domain" in _C1_NOTE
    )


# =====================================================================================
# (e) The non-H ledger files, and CONTINUE.md's stale 'In flight' claims (r97).
# =====================================================================================


@theorem
def the_non_h_ledger_files_exist_and_no_closure_does():
    """The non-H ledgers are README.md, ROUND2.md, the five CORE-c*.md notes and
    B-NONH-AUDIT.md -- all present on disk.  There is no `B-NONH-CLOSURE.md` and no
    `CORE-B-*.md`, read off the directory, not trusted from a header."""
    notes = all(
        f"CORE-{n}.md" in _FILES for n in ("c1-drift", "c2-m1", "c3-p2", "c4-t3", "c5-s2tail")
    )
    return (
        "README.md" in _FILES
        and "ROUND2.md" in _FILES
        and "B-NONH-AUDIT.md" in _FILES
        and notes
        and "B-NONH-CLOSURE.md" not in _FILES
        and not any(n.startswith("CORE-B-") for n in _FILES)
    )


@theorem
def the_continue_in_flight_claims_are_stale():
    """CONTINUE.md (the 'In flight on 2026-12-13' block) says the non-H run 'writes `b4-*`,
    `B-NONH-AUDIT.md`, `CORE-B-*.md`, and `B-NONH-CLOSURE.md`', and its index table marks
    `ROUND3.md` and the core notes as pending.  Read from the file: it names `CORE-B-*.md` and
    `B-NONH-CLOSURE.md`, which do not exist, while ROUND3.md and the five CORE-c*.md do."""
    names_absent_outputs = "CORE-B-*.md" in _CONTINUE and "B-NONH-CLOSURE.md" in _CONTINUE
    outputs_missing = "B-NONH-CLOSURE.md" not in _FILES and not any(
        n.startswith("CORE-B-") for n in _FILES
    )
    outputs_present = "ROUND3.md" in _FILES and "CORE-c1-drift.md" in _FILES
    return names_absent_outputs and outputs_missing and outputs_present


# =====================================================================================
# (f) The four non-H leaves with no program (r98).
# =====================================================================================


@theorem
def four_non_h_leaves_have_no_program():
    """Exactly four non-H leaves have no companion `.totum.py`: o1-rational-peak-obstruction,
    o2-visit-peak-time-lower-bound, r2-hypotheses-at-later-crossings and
    s2-transversal-exit-section.  Computed over every non-H leaf stem on disk, so a fifth
    programless leaf or a new program would change this set."""
    want = frozenset(
        {
            "o1-rational-peak-obstruction",
            "o2-visit-peak-time-lower-bound",
            "r2-hypotheses-at-later-crossings",
            "s2-transversal-exit-section",
        }
    )
    return want == _NO_PROGRAM


# =====================================================================================
# (r99) The stale corrections, their carriers, and the arithmetic.
# =====================================================================================


@theorem
def every_correction_carrier_exists_is_non_h_and_holds_its_text():
    """For each recorded correction carrier (nine records over the eight corrections: the grid
    route has two), the carrier leaf exists, is not an H file, and contains the recorded old and
    (where it moves a value) new strings.  The strings are read from the carrier files; the
    ATTRIBUTION of the correction to the carrier's argument is the reading join J1 of the .md,
    not checked here."""
    for _cid, carrier, needed in _CORRECTIONS:
        if (carrier + ".md") not in _FILES:
            return False
        if _is_h(carrier):
            return False
        text = _read(carrier + ".md")
        for needle in needed:
            if needle not in text:
                return False
    return True


@theorem
def the_b5_label_is_corrected():
    """The task lists the 'only NB(d, S1) left of S2' refutation as `c2-m1-b5`.  The carrier is
    `c5-s2tail-B5` (it states the claim at section 7); `c2-m1-b5` is the equal-mass fixed-pair
    oscillatory-orbit leaf and does not state it.  Read from both files."""
    b5 = "c5-s2tail-B5-what-is-left-of-the-margin-core.md"
    osc = "c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.md"
    claim = "only part of S2 not covered"
    return b5 in _FILES and osc in _FILES and claim in _read(b5) and claim not in _read(osc)


@theorem
def s1_false_branch_is_nonempty_when_j_is_positive():
    """The round-1 S1 lemma 'for `d <= 2a`, `r_min >= d` iff `J >= 0`' is false.  Carrier
    counterexample: a = 1, e = 1/2, d = 7/4 < 2a give J = (kappa/a)(p-d)(P-d) = 5/16 > 0 with
    p = 1/2 < d.  The corrected side condition is `d <= a`."""
    kappa, a, e = 1, 1, exact("1/2")
    p, P = a * (1 - e), a * (1 + e)
    d = exact("7/4")
    j = (kappa / a) * (p - d) * (P - d)
    return exact("5/16") == j and j > 0 and p < d and d <= 2 * a


@theorem
def reentry_loss_exponent_is_not_two():
    """The node-M1 re-entry loss is `S^-3/2`, not `S^-2`.  At S = k^2 = 4 both are exact and
    S^-3/2 = 1/8 > 1/16 = S^-2, so the correction strictly weakens every floor that used
    S^-2 (it is not dischargeable by a sign argument)."""
    k = 2
    s = k * k
    return exact("1/8") == 1 / k**3 and exact("1/16") == 1 / s**2 and (1 / k**3) > (1 / s**2)


@theorem
def sandwich_constant_superseded():
    """`c2-m1-a1`'s 275/686 (~0.4008) supersedes the old 2325/4802 (~0.484); both are positive,
    so every consumer that used only positivity is unaffected (the cosmetic correction).  The
    stale decimal 0.484 truncates 2325/4802 upwards."""
    return (
        exact("275/686") > 0
        and exact("2325/4802") > 0
        and exact("275/686") < exact("2325/4802")
        and exact("2325/4802") > exact("484/1000")
    )


@theorem
def b5_margin_arithmetic():
    """`c5-s2tail-B5` Theorem: 8/9 - 32/49 = 104/441, a constant its own program does not
    check."""
    return exact("8/9") - exact("32/49") == exact("104/441")
