# h9-i-scalar-action-package: checked composition of the three scalar action packages

Micro-leaf **H-I-scalar-action-package**. Program:
[h9-i-scalar-action-package.chem.py](h9-i-scalar-action-package.chem.py).

**Joins made by reading (no program checks these).** None inside the scalar implication. The
reciprocal-bound packages, positive actions, fixed constants, and small-`p` hypothesis are explicit
antecedents. Supplying those packages remains outside this leaf. The names `Iphys`, `I`, and `Iinf`
are labels here, not source or consumer identifications.

**Status: candidate with an open machine-check gap; not independently reviewed; no strict-closure
claim.** The generic theorem and all three route composites passed chemlean before the common
theorem started. The exact-minimum common composite did not finish its proof search in the extended
runs and was stopped. Thus the full file has not passed chemlean or `--sorries`; the common `p0`
statement below is a candidate, not a checked theorem. This leaf does not repair or discharge H8's
vector, averaging, uniform-fibre, source-normal-form, note 183/185, or consumer obligations.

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

The common theorem writes `p0 = 1/(1 + 80*max(K_phys,K_changed,eta))`. Chemlean's symbolic `max`
takes every ordering case. In each case `p0` is therefore the corresponding explicit reciprocal, not
an unknown already assumed to have the desired properties. Exact branch-compatible witnesses ground
the package hypotheses. The candidate theorem asks chemlean to prove in every case

    p0 > 0,   p0 <= 1,
    p0 <= p_scalar(K_phys),
    p0 <= p_scalar(K_changed),
    p0 <= p_scalar(eta),

in their equivalent polynomial forms, together with all six facts for each of the three routes.
There is no endpoint exception. No band-width variable `d` occurs anywhere in the program. All
constants are fixed theorem unknowns. The theorem does not expand or re-derive them from source
constituents.

## 4. Residual boundary

This leaf starts after the reciprocal bounds have been supplied. It therefore leaves exactly the
following outside its claim:

1. Deriving any reciprocal-bound package from an energy identity, band, tide, or remainder estimate.
2. Every vector geometry and averaging step, including uniformity over an averaging fibre.
3. Any source normal-form derivation or note 183/note 185 action identification.
4. Matching these names or bounds to a consumer, and every consumer obligation.

These are residual inputs and exclusions, not extra `sorry`s or proof joins in the scalar theorem.
No numerical or float evidence is used.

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

    uv run chemlean three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run chemlean --sorries three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run ruff check three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run ruff format --check three_bodies/leaves/h9-i-scalar-action-package.chem.py
    uv run chemlean --sorries three_bodies/general_theorem.chem.py

The full chemlean run was stopped during `the_exact_minimum_p0_gives_all_three_action_packages`
after more than twelve minutes in one attempt and further extended optimized attempts. A phase marker
in an earlier run printed `scalar route composites checked`, confirming that the generic and three
route theorems had passed before that point. The marker was then removed. No counterexample or false
claim was reported. The exact blocker is the common theorem's repeated exact proof search over the
symbolic-`max` paths; caching the three specialized small-`p` facts did not make it finish. The full
`--sorries` rerun therefore was not completed. The program contains no `sorry` or open reduction,
but that textual fact is not a substitute for the unfinished checker run.

Ruff check prints `All checks passed!`; format check prints `1 file already formatted`. The
general-theorem audit exits `0` and reports `not finished (10 theorems; resting 1 on sorry, 9 on
assumptions)`. Its only listed sorry is the pre-existing `what_is_left_is_open` at line 328. This
leaf adds no entry.

Only the two H9 files are created by this pass. No H8 file, consumer, registry, general theorem, or
chemlean source is altered.
