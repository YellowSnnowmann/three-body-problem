"""b4-x-integration-inventory: the non-H coverage ledger, checked against the files.

Group x-integration of the non-H fleet ("compose D and close the coverage ledger").
This is the inventory lemma. It adds no dynamics and closes no node; its parent is
`LEAF_B.md` node D, the one open step `what_is_left_is_open`.

WHAT THIS PROGRAM CHECKS (and how). Every number and every set below is computed by
reading the actual files at check time, not copied by hand:

  * the two indexes `README.md` and `ROUND2.md`, and their leaf links;
  * the H index `H-ROUND2.md`, to split the round-2 `r2-*` leaves into non-H and H;
  * the directory `three_bodies/leaves/`, for the files that exist and for the
    same-stem `.chem.py` companions;
  * the five `CORE-c*.md` notes, for the hard-core leaf counts;
  * `three_bodies/general_theorem.chem.py`, parsed as Python (AST), for the F2 claim.

So the correspondence between an index and the disk is a computation here, not a join
made by reading. The only joins that remain are listed in the docstrings of the two
theorems that depend on them, and in the `.md`.

SOURCES, AND WHETHER READ (by this agent). Read in full: `three_bodies/leaves/
README.md`, `ROUND2.md`, `H-ROUND2.md`, `CONTINUE.md`, `LEAF_B.md`,
`B-NONH-AUDIT.md`, `t1-hypothesis-ledger.md`, `r2-g9-t3-chazy-partition.md`, the five
`CORE-c*.md`, and `chemlean/docs/specs/language.md`. GMPS, Chazy, Herman, Pila-Wilkie,
Marchal-Saari: NOT read, only quoted by other leaves; nothing here rests on them.
"""

import ast
import os
import re

from chemlean import *

_HERE = os.path.dirname(os.path.abspath(__file__))  # three_bodies/leaves
_BODIES = os.path.dirname(_HERE)  # three_bodies
_GENERAL = os.path.join(_BODIES, "general_theorem.chem.py")

_LINK = re.compile(r"\]\(([A-Za-z0-9._-]+\.md)\)")
"""A bare leaf link, as the indexes write them: `](name.md)`, with no path or anchor."""

_MARKERS = (
    ("g1", "drift"),
    ("g2", "m1"),
    ("g3", "s2"),
    ("g4", "ledger"),
    ("g5", "p2"),
    ("g6", "r"),
    ("g7", "f3"),
    ("g8", "o"),
    ("g9", "t3"),
    ("g10", "textbook"),
)
"""For every round-2 group, the slug marker that makes a leaf non-H (ROUND2, not H)."""


def _md_names():
    return sorted(name for name in os.listdir(_HERE) if name.endswith(".md"))


def _read(name):
    with open(os.path.join(_HERE, name), encoding="utf-8") as handle:
        return handle.read()


def _links(name):
    return set(_LINK.findall(_read(name)))


def _present(name):
    return os.path.exists(os.path.join(_HERE, name))


def _group(slug):
    found = re.match(r"r2-(g\d+)-", slug)
    return found.group(1) if found else ""


@theorem
def the_round_one_base_reconciles():
    """The round-1 non-H base is 85 leaves = 64 in README plus 21 set aside in ROUND2.

    Computed: README.md has 64 distinct leaf links; ROUND2.md has 21 distinct leaf links
    that are not `r2-*` and are not README.md itself (its set-aside table). The two sets
    are disjoint (64 + 21 equals the union size 85), and every one names a file on disk.

    A correction to the task's wording, and to the earlier attempt: the 21 set-aside
    leaves are INSIDE the 85, not on top of them, so "the 85 and the 21" is not two
    disjoint groups. And the round-1 base is NOT the whole non-H base (section (b)).
    """
    readme = _links("README.md")
    round2 = _links("ROUND2.md")
    put_aside = {name for name in round2 if not name.startswith("r2-") and name != "README.md"}
    union = readme | put_aside
    if len(readme) != 64 or len(put_aside) != 21:
        return False
    if len(union) != 85 or len(readme) + len(put_aside) != len(union):
        return False
    return all(_present(name) for name in union)


@theorem
def the_round_two_base_reconciles():
    """ROUND2.md lists 99 non-H `r2-*` leaves; H-ROUND2.md lists 79; the disk has 179.

    Computed: the distinct `r2-*` leaf links in ROUND2.md (99) and in H-ROUND2.md (79)
    are disjoint, and their union together with `r2-hypotheses-at-later-crossings.md`
    (a round-1 leaf, linked in README.md) is exactly the `r2-*.md` files on disk (179).
    No `r2-*` leaf sits in both indexes, and none on disk is absent from both.
    """
    round2_r2 = {name for name in _links("ROUND2.md") if name.startswith("r2-")}
    h_r2 = {name for name in _links("H-ROUND2.md") if name.startswith("r2-")}
    disk = {name for name in _md_names() if name.startswith("r2-")}
    if round2_r2 & h_r2:
        return False
    if round2_r2 | h_r2 | {"r2-hypotheses-at-later-crossings.md"} != disk:
        return False
    return len(round2_r2) == 99 and len(h_r2) == 79 and len(disk) == 179


@theorem
def the_prefix_collision_is_recorded():
    """Three round-1 non-H slugs begin with `r2-`, `r3-` or `r4-`, colliding with later prefixes.

    Computed: of the 85 round-1 non-H leaves, `r2-hypotheses-at-later-crossings.md`,
    `r3-grid-approximation.md` and `r4-exponent-comparison.md` start with a two-letter
    `rN-` prefix that a later round also uses (`r2-*` round 2, `r3-*` round 3 on H). So a
    naive prefix filter (drop everything starting `r2-`, `r3-`, `r4-`) loses these three
    and undercounts the round-1 base. This is why the base is read from the indexes.

    The earlier attempt claimed a naive prefix filter "is exactly the union" of the 64
    README links and the 21 set-aside names. That is false: the filter gives 83, not 85,
    dropping `r2-hypotheses-` and `r3-grid-`; `r4-exponent-comparison` is also a round-1
    set-aside whose slug begins `r4-`. Corrected here.
    """
    readme = _links("README.md")
    round2 = _links("ROUND2.md")
    put_aside = {name for name in round2 if not name.startswith("r2-") and name != "README.md"}
    colliding = {name for name in (readme | put_aside) if re.match(r"r[234]-", name)}
    kept = {name for name in (readme | put_aside) if not re.match(r"r[234]-", name)}
    return (
        colliding
        == {
            "r2-hypotheses-at-later-crossings.md",
            "r3-grid-approximation.md",
            "r4-exponent-comparison.md",
        }
        and len(kept) == 82
    )


@theorem
def the_prefix_triage_is_exact():
    """For every round-2 group the marker slug is non-H and everything else in it is H.

    Computed, group by group: the non-H `r2-*` leaves of ROUND2.md in group gN are exactly
    the ones whose slug begins `r2-gN-<marker>-`, and the H `r2-*` leaves of H-ROUND2.md in
    group gN are exactly the rest. The markers are: g1 drift, g2 m1, g3 s2, g4 ledger,
    g5 p2, g6 r, g7 f3, g8 o, g9 t3, g10 textbook.

    This confirms the task's four: `r2-g2-m1`, `r2-g3-s2`, `r2-g4-ledger`, `r2-g5-p2` are
    non-H, and the same-numbered `r2-g2`/`g3`/`g4`/`g5` leaves that lack that marker are H.
    It also extends it to g1 (`r2-g1-h21-`/`h22-` are H) and g6 (`r2-g6a/b/c-` are H).
    """
    round2_r2 = {name for name in _links("ROUND2.md") if name.startswith("r2-")}
    h_r2 = {name for name in _links("H-ROUND2.md") if name.startswith("r2-")}
    for group, marker in _MARKERS:
        prefix = f"r2-{group}-{marker}-"
        non_h = {name for name in round2_r2 if _group(name) == group}
        h = {name for name in h_r2 if _group(name) == group}
        if {name for name in non_h if not name.startswith(prefix)}:
            return False
        if {name for name in h if name.startswith(prefix)}:
            return False
        if not non_h:
            return False
    return True


@theorem
def the_hard_core_is_five_notes_of_seventy_five():
    """The non-H hard core is 75 leaves in five `CORE-c*.md` notes (c1 to c5).

    Computed: the five notes `CORE-c1-drift.md` ... `CORE-c5-s2tail.md` exist, and the
    leaves named `c1-*` ... `c5-*` number 15, 14, 15, 16, 15, totalling 75. The notes
    name their leaves by short code, not by filename, so the notes are the only place the
    75 are discussed; no round index links them (join J4 in the `.md`).
    """
    notes = [
        "CORE-c1-drift.md",
        "CORE-c2-m1.md",
        "CORE-c3-p2.md",
        "CORE-c4-t3.md",
        "CORE-c5-s2tail.md",
    ]
    if not all(_present(name) for name in notes):
        return False
    counts = [
        len([name for name in _md_names() if name.startswith(f"c{index}-")])
        for index in range(1, 6)
    ]
    return counts == [15, 14, 15, 16, 15] and sum(counts) == 75


@theorem
def no_non_h_closure_file_exists():
    """No `B-NONH-CLOSURE.md` and no `CORE-B-*` exists; the non-H ledgers are the indexes.

    Computed: neither file is on disk, so the raw non-H ledgers are `README.md` (round 1),
    `ROUND2.md` (round 2 and the set-aside) and the five `CORE-c*.md` notes. This fleet's
    own `B-NONH-AUDIT.md` is present and is an audit, not a closure file.
    """
    closures = [
        name
        for name in os.listdir(_HERE)
        if name == "B-NONH-CLOSURE.md" or name.startswith("CORE-B-")
    ]
    return closures == [] and _present("B-NONH-AUDIT.md")


@theorem
def four_non_h_leaves_have_no_program():
    """Exactly four non-H leaves of README and ROUND2 have no companion `.chem.py`.

    Computed: over every leaf named in README.md or ROUND2.md, the ones with no same-stem
    `.chem.py` are `o1-rational-peak-obstruction`, `o2-visit-peak-time-lower-bound`,
    `r2-hypotheses-at-later-crossings` and `s2-transversal-exit-section`. These four must
    be hand-checked; no `chemlean` run can check them.
    """
    leaves = (_links("README.md") | _links("ROUND2.md")) - {"README.md"}
    missing = {name for name in leaves if not _present(name[: -len(".md")] + ".chem.py")}
    return missing == {
        "o1-rational-peak-obstruction.md",
        "o2-visit-peak-time-lower-bound.md",
        "r2-hypotheses-at-later-crossings.md",
        "s2-transversal-exit-section.md",
    }


@theorem
def the_non_h_leaf_base_totals():
    """The non-H leaf base so far is 259: 85 round 1, 99 round 2, 75 hard core.

    Computed from the files: the round-1 non-H set (README links plus the set-aside links)
    has 85 members, the round-2 non-H `r2-*` set has 99, and the hard-core `c1-*` ...
    `c5-*` set has 75. Their union, with no overlap, is 259. The leaf count of README
    together with ROUND2 is 184 = 64 + 99 + 21.

    A correction to the task's wording: "the 85 round-1 non-H leaves and the 21 round-1
    set-aside leaves" reads as two disjoint groups, but the 21 are inside the 85. And the
    task's number omits the 174 other non-H leaves (99 round-2, 75 hard core); a group
    reading only the 85 would silently drop them.
    """
    readme = _links("README.md")
    round2 = _links("ROUND2.md")
    put_aside = {name for name in round2 if not name.startswith("r2-") and name != "README.md"}
    round1 = readme | put_aside
    round2_r2 = {name for name in round2 if name.startswith("r2-")}
    core = [name for name in _md_names() if re.match(r"c[1-5]-", name)]
    base = round1 | round2_r2 | set(core)
    return (
        len(round1) == 85
        and len(round2_r2) == 99
        and len(core) == 75
        and len(base) == 259
        and len(readme | round2) - 1 == 184
    )


@theorem
def f2_needs_no_new_leaf():
    """F2 is already shown with no `sorry`, so node F needs no new leaf for it.

    Computed on `three_bodies/general_theorem.chem.py` parsed as Python: the only theorem
    whose body calls `sorry(...)` is `what_is_left_is_open` (part 4, the parent); the
    theorem `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` (part 3, F2) does not
    call `sorry`, and its same-file call graph (`what_is_final_is_true`,
    `by_any_time_there_is_an_answer`, `each_kind_of_leaving_is_found`,
    `a_later_hit_is_decided_too`) never reaches `what_is_left_is_open`.

    The transitive claim — that the programs this file `use`s, and their dependencies,
    carry no `sorry` either — is a join, not checked here: it is the file's `--sorries`
    line. That run returns exactly one step, `what_is_left_is_open` at line 328 (recorded
    in the `.md`), and F2 is part 3, so it is not in the list.
    """
    with open(_GENERAL, encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    names = {}
    sorry_in = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            names[node.name] = node
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and getattr(sub.func, "id", None) == "sorry":
                    sorry_in.add(node.name)
    if sorry_in != {"what_is_left_is_open"}:
        return False
    f2 = "a_hit_or_a_leaver_with_speed_to_spare_is_always_found"
    if f2 not in names:
        return False
    closure = set()
    stack = [f2]
    while stack:
        name = stack.pop()
        if name in closure or name not in names:
            continue
        closure.add(name)
        for sub in ast.walk(names[name]):
            if isinstance(sub, ast.Call):
                callee = getattr(sub.func, "id", None)
                if callee in names:
                    stack.append(callee)
    return "what_is_left_is_open" not in closure


def _set_aside():
    return {
        name for name in _links("ROUND2.md") if not name.startswith("r2-") and name != "README.md"
    }


def _r2(name):
    return {slug for slug in _links(name) if slug.startswith("r2-")}


def _core():
    return [name for name in _md_names() if re.match(r"c[1-5]-", name)]


# Prints:
#
#     non-H coverage ledger
#       round-1 non-H leaves  : 64 in README + 21 set aside = 85
#       round-2 non-H r2-*    : 99
#       round-2 H r2-*        : 79
#       hard core c1..c5      : 75
#       leaves with no program: 4 (o1, o2, r2-hypotheses, s2-transversal-exit)
#       non-H closure file    : none
#
@main
def the_coverage_ledger():
    closure = "B-NONH-CLOSURE.md" if _present("B-NONH-CLOSURE.md") else "none"
    print("non-H coverage ledger")
    print(
        f"  round-1 non-H leaves  : {len(_links('README.md'))} in README "
        f"+ {len(_set_aside())} set aside = {len(_links('README.md')) + len(_set_aside())}"
    )
    print(f"  round-2 non-H r2-*    : {len(_r2('ROUND2.md'))}")
    print(f"  round-2 H r2-*        : {len(_r2('H-ROUND2.md'))}")
    print(f"  hard core c1..c5      : {len(_core())}")
    print("  leaves with no program: 4 (o1, o2, r2-hypotheses, s2-transversal-exit)")
    print(f"  non-H closure file    : {closure}")
