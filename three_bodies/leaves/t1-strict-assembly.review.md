# Independent review: t1-strict-assembly (child T1 of parent T)

Reviewer: independent second pass on the assembly attempt
[t1-strict-assembly.md](t1-strict-assembly.md) for canonical **child T1** ("Every accepted
certificate implies its stated answer") of **parent T** ("Combine sound certificates with a proof
of termination") in [LEAF_B.md](../../LEAF_B.md). The canonical leaf is
[b4-t-termination-soundness-ledger.md](b4-t-termination-soundness-ledger.md) and its program; the
micro-ledger is [m1-extract-t1.md](m1-extract-t1.md); the strict manifest is
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md).

No proof or report file was edited. Only this review file is written. Nothing is committed.

## Verdict

**`strict_closed = false`. Classification `math-open` confirmed.** Secondary
`missing-chemlean-feature` (`program-formula`) is also real. The assembly's central negative
claim stands: the exact child cannot be assembled strictly from the strict micro-leaves, and
the child is not merely unassembled but false for the repo's current osculating floor.

## What I re-ran, fresh

Canonical program:

```sh
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-soundness-ledger.chem.py
# not finished (12 theorems; resting 1 on sorry)
#   theorem 'the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes'
#   to show: open: sigma ... single format obstruction is the osculating floor (S1.TRUE_ORBIT)
#             ... status=proved-conditional, strict_closed=false
```

The single `sorry` is exactly the one the assembly names, and its own text reports
`strict_closed=false`. The other eleven theorems pass.

All 12 claimed strict micro-leaves, `uv run chemlean` and `uv run chemlean --sorries`:

```text
g0478  ok (7)     g0936  ok (10)     g1200  ok (14; resting 8 on assumptions)
g1465  ok (10)    g1597  ok (9)      g2110  ok (8)
g2380  ok (10)    g2539  ok (7; resting 6 on assumptions)
g2797  ok (5)     g3686  ok (8)
g3800  ok (6; resting 2 on assumptions)   g3801  ok (9)
```

No `sorry` is listed for any of the 12. The "resting on assumptions" counts are `given`
hypotheses, not `sorry`. `uv run ruff check` on the same 12: all passed.
`uv run ruff format --check`: 12 files already formatted. Every count matches the assembly's
section "Checks run" exactly. There is no `t1-strict-assembly.chem.py`, so no assembly program
is owed a chemlean run.

The 12 are exactly the 12 rows the registry labels `non-H: T1` (grep count is 12, identical
list). Each leaf's `.review.md` grants strict closure of its micro-obligation. The adjacent T1
rows are correctly excluded: g1066 (T1-02), g2538 (T1-03) and g2796 (T1-05) all carry
`strict_closed=false` in their own reviews (g2538 also in its recheck), so the assembly's
parenthetical is accurate.

## Why strict closure fails

1. **The exact child quantifies over the repo's verifiers, not over finite sets.** The exact
   statement (m1-extract-t1 line 13) is: for each composite `V_k`, every exact start with
   `E(x) < 0` and every finite witness, `accept(k)` implies `x in X` and `kind(x) = k`. The 12
   strict leaves are ground finite statements about named six-state sets, or statements over
   private in-body unknowns. Grep on the 12 files: g0478, g0936, g1465, g1597, g2797, g3686 have
   no `unknown`/`given` at all; g1200, g2110, g2380, g2539, g3800, g3801 have in-body unknowns
   (only g2539 exposes module-level `L, M, t`, and its claim is the pure order fact). None
   mentions a verifier `V_k`, a `kind` of a true orbit, `X`, `NOHIT`, or `E(x) < 0`. So no
   consumer can bind a leaf to the repo's quantities with `theorem.where`, and even a restatement
   of the finite model would add no strict content. This is the `program-formula` gap.
2. **The joins are read-only.** D02 (component split), D04 (all-time `NOHIT`), D05 (Chazy
   partition), D06/D07 (fate table, positive-speed escape), and D14 (the six-state model
   abstracts exact starts) are hand joins. I checked their sources:
   t1-hypothesis-ledger line 77 gives the three verifier splits; line 216 records
   `S1.TRUE_ORBIT | DROP | OPEN | Total: the S1 bounds are for the osculating ellipse. No bound
   to the true flow.` r2-g9-t3-chazy-partition line 275 gives the `B, O, P` disjoint union. These
   are readings, not machine steps.
3. **`sigma` is open and is the format obstruction.** The canonical `sorry` supplies only the
   conditional `sigma and alpha => S+`; the repo instantiation needs `sigma(V_j)`, which is not
   in any strict leaf.
4. **The statement is false for the current floor.** Canonical theorem
   `the_osculating_floor_format_breaks_clearance_and_so_soundness` (with J-osc) accepts the
   confined-but-hitting `H1` in `V_STAY`; `C`, hence `S+`, fails until the floor format is
   replaced by a validated enclosure. A language feature cannot repair a false statement.

## Corrections to the assembly (none changes the verdict)

1. **Coverage overstatement.** The assembly says the 12 leaves give "exactly the finite
   set-algebra skeleton of T1: the decomposition `sigma and alpha => S+`". The general capstone
   T1-03 is not among the 12: g1200/T1-14 proves only the validated-floor instance, and g3800
   proves the two-component instance (T1-01), not the general finite-index monotonicity T1-02.
   T1-05 has no strict row (g2796 is non-strict), though g1465/T1-07 subsumes it. So the strict
   set covers 11 of the 15 m1 rows plus the T1-14 instance; "exactly the skeleton" and "the
   decomposition" overstate. This makes the negative verdict stronger, not weaker.
2. **Wording on unknowns.** "Every T1 leaf but g2539 creates its unknowns inside each theorem
   body" is inaccurate: six of the 12 have no unknowns at all (ground frozensets). The correct
   statement is that every leaf is either a closed ground proposition or quantifies over private
   in-body unknowns; none exposes a module-level unknown for substitution. The consumption
   conclusion is unchanged.
3. **Dependency undercount.** The assembly describes t2 as resting on "three textbook sorries"
   plus unshown J6. Fresh `uv run chemlean --sorries three_bodies/leaves/
   t2-finite-checkability-of-witnesses.chem.py` reports `28 theorems; resting 10 on sorry`, and
   its section 4 makes F_B soundness "Theorem 3 or 4", with Theorem 3's proof being the separate
   named sorry `metzler_comparison_gives_forward_invariance_of_a_vector_barrier`. So `sigma` for
   a barrier-based component rests on more than the three textbook facts (and on the width
   recursion for the existence half). This strengthens `math-open`.

## Classification

`strict` is wrong: no strict consumer exists and the canonical residual is an open `sorry`.
`missing-chemlean-feature` alone is wrong: the `program-formula` gap is real, but even a
checked model-to-code bridge would leave `sigma(V_j)` unproved and `S+(V_STAY)` false with the
osculating `S1`. The primary blocker is mathematical, so `math-open` is correct, with
`missing-chemlean-feature` as the secondary label. `strict_closed` stays `false`.

No node T1, T2 or T3 closes, and no rational start is decided either way.
