# h9-i-scalar-action-package: checked composition of the three scalar action packages

Micro-leaf **H-I-scalar-action-package**. Program:
[h9-i-scalar-action-package.chem.py](h9-i-scalar-action-package.chem.py).

**Joins made by reading (no program checks these).** None inside the scalar implication. The
reciprocal-bound packages, positive actions, fixed constants, and small-`p` hypothesis are explicit
antecedents. Supplying those packages remains outside this leaf. The names `Iphys`, `I`, and `Iinf`
are labels here, not source or consumer identifications.

**Status: independently reviewed, sound, and strict for the exact scalar implication.** See
[the review](h9-i-scalar-action-package.review.md). The generic theorem, all three route composites,
and the exact-minimum common theorem
now pass `chemlean` and `chemlean --sorries` (about 80 s each, under the 180 s cap). The common
theorem was previously stopped by chemlean's exact proof search, not by a false claim; the cause
and the reordering that fixed it are recorded in section 6. This leaf does not repair or discharge
H8's vector, averaging, uniform-fibre, source-normal-form, note 183/185, or consumer obligations.

## 1. Exact scalar packages

For an action `y`, fixed constant `K`, and small parameter `p`, define

    r(y) = 1/(2 y^2) - 1/2,       p_scalar(K) = 1/(1 + 80 K).

The generic antecedents are exactly

    y > 0,   K >= 0,   p > 0,   p <= p_scalar(K),
    r(y) <= K p^2,    -r(y) <= K p^2.

The last two inequalities are the explicit reciprocal-bound package. Neither action conclusion is
an antecedent. The generic theorem proves all of

    p <= 1,                         80 K p^2 <= 1,
    y - 1 <= 4 K p^2,               1 - y <= 4 K p^2,
    y - 1 <= 1/20,                  1 - y <= 1/20.

In particular, the conclusion is the required `1/20`, not merely the intermediate `1/39`, and both
one-sided `O(p^2)` bounds are retained with the explicit factor `4K`.

## 2. Actual route composites

The program has three separate composite theorems, not just a generic lemma followed by prose.
Each takes its own two reciprocal inequalities and threshold hypothesis and returns the six facts
above for its named action:

* `I_phys`, with constant `K_phys`;
* changed `I`, with constant `K_changed`;
* `I_inf`, with constant `eta`.

The route composites use checked `.where` instantiations of the generic theorem. `show` checks every
specialized antecedent and every returned conjunct. There is no `a() and b()` name join.

For the common theorem, `K_phys`, `K_changed`, and `eta` are fixed nonnegative constants. Their
mass, tide, band, and remainder constituents do not enter this scalar micro-leaf. The package
inequalities are

    +/-r(I_phys) <= K_phys p^2,
    +/-r(I)      <= K_changed p^2,
    +/-r(I_inf)  <= eta p^2,

where each `+/-` denotes two separately stated one-sided hypotheses. All three actions and `p` are
positive. These are the complete scalar assumptions; no vector or energy identity is hidden in them.

## 3. Exact common `p0`

Define

    p0 = min(p_scalar(K_phys), p_scalar(K_changed), p_scalar(eta)),
    0 < p <= p0.

The common theorem writes `p0 = 1/(1 + 80*max(Kphys,Kchanged,eta))`. Chemlean's symbolic `max`
takes every ordering case. The ordering is now asked for first, while only the constants'
nonnegativity is given, so each comparison is a cheap split and each path names `p0` by the
corresponding explicit reciprocal `1/(1 + 80*K)`, not an unknown already assumed to have the
desired properties. Exact branch-compatible witnesses (`K` values `0`, `1`, `2`, and `p =
1/1000`) ground both package hypotheses on every path. In every case the theorem proves

    p0 > 0,   p0 <= 1,
    p0 <= p_scalar(K_phys),
    p0 <= p_scalar(K_changed),
    p0 <= p_scalar(eta),

in their equivalent polynomial forms, together with the derived `p*(1 + 80*K) <= 1` for each
route and all six facts for each of the three routes. There is no endpoint exception. No
band-width variable `d` occurs anywhere in the program. All constants are fixed theorem unknowns.
The theorem does not expand or re-derive them from source constituents.

The three route composite theorems remain separate, unchanged, and checked. The common theorem
proves the same six facts per route directly from each reciprocal package and the derived small-`p`
fact; asking chemlean to re-fit a composite's recorded givens is the expensive path described in
section 6.

## 4. Residual boundary

This leaf starts after the reciprocal bounds have been supplied. It therefore leaves exactly the
following outside its claim:

1. Deriving any reciprocal-bound package from an energy identity, band, tide, or remainder estimate.
2. Every vector geometry and averaging step, including uniformity over an averaging fibre.
3. Any source normal-form derivation or note 183/note 185 action identification.
4. Matching these names or bounds to a consumer, and every consumer obligation.

These are residual inputs and exclusions, not extra `sorry`s or proof joins in the scalar theorem.
The common theorem's conclusions remain attached to their exhaustive ordering paths. A downstream
unordered proof must redo that split or use a route composite; chemlean does not expose one joined
path-free fact. This limits reuse but does not leave a case unproved. No numerical evidence is used.

## 5. Sources read

* [H8 markdown and program](h8-i-close-to-one-normal-form.md): **read in full**. Used for the exact
  reciprocal packages, fixed constants, thresholds, both action forms, and scalar-composition residual.
* [a1](h7-shared-1-h-i-close-to-one-a1.md): **read in full**. Used for the independent blockers and
  the original scalar statement.
* [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md), H-I entry: **read**. It confirms that H8 remains
  non-strict and isolates scalar composition as a bottom-up target.
* Chemlean `docs/specs/language.md` and `docs/specs/every-case.md`: **read** before writing the program.
  `docs/specs/cases.md`: **read** for the checked symbolic-`max` case split and exact path witnesses.
* Note 183, note 185, note 95, and consumers: **not read in this pass**. No source or consumer claim
  rests on them here.

## 6. Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    timeout 180 uv run chemlean three_bodies/leaves/h9-i-scalar-action-package.chem.py
    timeout 180 uv run chemlean --sorries three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run ruff check three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run ruff format --check three_bodies/leaves/h9-i-scalar-action-package.chem.py
    timeout 180 uv run chemlean --sorries three_bodies/general_theorem.chem.py

Both runs on this leaf exit `0` and print
`h9-i-scalar-action-package.chem.py: ok (5 theorems; resting 5 on assumptions)`, taking about
80 s each under concurrent load. `--sorries` lists no `sorry`; the program contains no `sorry`
or open reduction.

The earlier obstruction was not a false claim. The symbolic-`max` comparison ran after the six
reciprocal-package inequalities had been given, so chemlean's attempt to decide each comparison
searched the full nonlinear context and did not finish. The program now asks for the ordering
first, with only the constants' nonnegativity given; each comparison is then split cheaply and
each path carries an explicit `p0`. The rewritten common theorem also proves the route facts
directly instead of re-fitting the recorded givens of a route composite, which was the second
slow path. These changes are ordering and presentation only: the threshold, constants, cases,
and all six facts per route are the same.

Ruff check prints `All checks passed!`; format check prints `1 file already formatted`. The
general-theorem audit was attempted but did not finish within 180 s while several unrelated
chemlean runs held the machine at a load average above 25; it is outside these two files and was
not altered. The leaf makes no claim about that audit in this pass.

Only the two H9 files are created by this pass. No H8 file, consumer, registry, general theorem, or
chemlean source is altered.
