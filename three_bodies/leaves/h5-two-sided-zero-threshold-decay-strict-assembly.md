# h5-two-sided-zero-threshold-decay: strict assembly status

Date: 2026-12-14. Parent **H5**, child `h5-two-sided-zero-threshold-decay` (branch `h-polar-leaves`).
This is the assembly report for the child. It records why no consumer program is written and what
still blocks the child.

**Classification: missing-chemlean-feature.** The whole child cannot be composed into one strict
consumer. The blocking gap is chemlean's claim language, which cannot write the child's displayed
envelope (a symbolic exponent, and an exponential of an unknown) and cannot state a pointwise
family over every node `j`. The child also rests on source/hand joins J1, J2, J4 and J5, plus J3's explicit (D1)/(G1)
antecedents, which no program checks; those are recorded below but are not math-open by the gap map.

**Later J3 update:** `h5-extended-cylinder-lipschitz` is an independently reviewed hand proof,
not a chemlean-strict leaf. It proves the
whole extended-cylinder forward/inverse estimate from explicit fixed-band inputs. This removes
J3's smoothing-extension gap but changes neither the feature classification nor the child's
`strict_closed=false`.

## Sources read

- [`h5-two-sided-zero-threshold-decay.md`](h5-two-sided-zero-threshold-decay.md): sections 1 to 6,
  the statement, its earlier joins J1 to J6, and its then-current status
  "proved, conditional on J1 to J6 only". The later J3 update above supersedes that status.
- [`h5-two-sided-zero-threshold-decay.chem.py`](h5-two-sided-zero-threshold-decay.chem.py): the six
  checked facts, run fresh below.
- [`m1-extract-h5-two-sided-zero-threshold-decay.md`](m1-extract-h5-two-sided-zero-threshold-decay.md):
  the mechanical decomposition TZD-01 to TZD-35 and its DROPPED list.
- [`m1-extract-h5.md`](m1-extract-h5.md): rows H5-31 to H5-45, which the child extraction says are
  the same arithmetic, plus the H5-D18/D19/D20 drops.
- [`M2-STRICT-REGISTRY.md`](M2-STRICT-REGISTRY.md), [`M2-PARENT-INVENTORY.md`](M2-PARENT-INVENTORY.md),
  [`CHEMLEAN-GAP-MAP.md`](CHEMLEAN-GAP-MAP.md): the registry, the H5 counts, and the child's tags
  `EL SJ` (exp-log plus source-join, not `MO`).
- [`m2-g1947.md`](m2-g1947.md), [`m2-g1826.md`](m2-g1826.md), [`m2-g1725.md`](m2-g1725.md),
  [`m2-g1452.recheck.md`](m2-g1452.recheck.md), [`m2-g1453.recheck.md`](m2-g1453.recheck.md): the
  strict arithmetic leaves and the two gap verdicts that bear on this child.

## What the child claims, and what can be written

The child's exact displayed claim has three parts (its section 1):

- **Part A (envelope).** For every `j` in `0..n`,
  `M_j <= C (1+a)^(-min(j,n-j)) <= C exp(-kappa min(j,n-j))`, `kappa = a/(1+a)`, with `a <= 1`
  giving `kappa >= a/2`.
- **Part B (accumulated error).** `d_j <= bD C (1+a)/g`, `g = a - bL > 0`, for every `n` and `j`,
  from the base and graph orbits.
- **Part C (normalised recurrence).** `(1-q) e <= b/(1+a)` at every step, so `e <= b/g`; the weaker
  `e' <= q e + b` keeps `(1-q) e <= b`.

The child's current status says A, B and C are shown, conditional on J1, J2, J4-J6 and J3's
(D1)/(G1) antecedents. The six theorems in the companion program prove one-step implications and the two
`repeats` inductions: the unstable and stable maximum steps, the growing chain, the accumulated
error invariant, the sharpness counterexample, and the explicit constants. They do not state or
prove the displayed envelope, and they are not registry leaves.

Fresh probes on the claim language (files under `/tmp/h5probe/`, not added to the repo):

| probe | claim tried | chemlean result |
|---|---|---|
| `probe_power.chem.py` | `C * (1 + a) ** (-e) >= 0`, symbolic `e` | error: `the power of an unknown has to be a whole number` |
| `probe_exp.chem.py` | `(1 + a) ** (-e) <= exp(-kappa * e)` | error: `the power of an unknown has to be a whole number` |
| `probe_exp2.chem.py` | `exp(-kappa * e) <= 1`, symbolic `e` | error: `cannot take exp of - kappa e: it is not an exact number or quantity` |
| `probe_min.chem.py` | `min(j, n - j) >= 0` | ok: `min` of two unknowns is accepted |

So `min` itself is not the gap. The gaps are: a symbolic exponent (`(1+a)^(-e)`, `c^(-(n-j))`),
`exp`/`log` of an unknown (J4), and a pointwise family `M_j` over every node `j`. A pointwise bound
over an indexed family is not a term of the language: `repeats` carries one running invariant, and
the repository already records the corresponding drop as H5-D20, "hand induction over sets and
types; only the scalar `repeats` chain H5-31 is kept".

## Strict micro-leaves that feed this child

The registry has no leaf for this child by name. The child's arithmetic maps to rows H5-31 to
H5-45, and the strict leaves that match those rows are these.

- [`g1947`](m2-g1947.md) (registry, strict): the growing chain, `M_n >= c^(n-j) M_j`, encoded by a
  running product. This is the H5-31 / TZD-04 arithmetic. It gives only a lower bound along one
  chain and only as `M_i >= P_i` inside a `repeats`; it does not state the child's upper envelope
  with `min(j, n-j)`, and its conclusion is not the displayed power.
- [`g1826`](m2-g1826.md) (registry, strict): `min(j, n-j) >= L` from `j >= L` and `n - j >= L`.
  This is the index step (H5-40/41 arithmetic). It supplies the order comparison only.
- [`g1725`](m2-g1725.md) (registry, strict): two consecutive maxima differ by at most `7/5`,
  row H5-27. It serves the hyperbolic child, not this one, and is not a part of Parts A to C.
- [`g1452`](m2-g1452.recheck.md) row H5-32 and [`g1453`](m2-g1453.recheck.md) row H5-33 are the
  exact envelope rows with symbolic powers. Both are **gap**, `strict_closed = false`, and both
  are absent from the frozen registry. `g1453`'s verdict is the same language refusal:
  "a symbolic exponent is not a term of chemlean's claim language". `g1452`'s literal probe fails
  with the same `the power of an unknown has to be a whole number`.

No strict leaf states Parts A, B or C of this child. The only leaves that state an envelope row are
the two gap verdicts, and their recorded reason is exactly the missing feature. `g1947` and `g1826`
cannot be `using`-composed into the child because the child's conclusion is a pointwise envelope
over all `j`, not one running lower bound, and because the displayed form cannot be typed.

## Remaining clauses and needed features

Clauses still not strictly established (TZD ids from the extraction):

| Clause | TZD rows | What is needed |
|---|---|---|
| A, `M_j = 0` | TZD-01 | plain scalar; expressible, but only inside the pointwise family |
| A, unstable node chain to `n` | TZD-02, TZD-04, TZD-06, TZD-07 | H1 row (J1); symbolic exponent for the envelope |
| A, stable node chain to `0` | TZD-03, TZD-05, TZD-06, TZD-07 | H2 row (J1); symbolic exponent |
| A, `M_j > 0` is unstable or stable | TZD-02, TZD-03, total order | pointwise family over `j` |
| A, rational envelope `C(1+a)^(-min)` | TZD-04 to TZD-07 | symbolic exponent with monotonicity for base `> 1`; `min` selection |
| A, exponential envelope and `kappa >= a/2` | TZD-08, J4 | `exp`/`log` of an unknown |
| B, forward half `m..n` | TZD-09 to TZD-17 | H3 defect (J2); strict J3 under unshown (D1)/(G1); homeomorphism gives `y`; pointwise family |
| B, backward half `m..1` | TZD-18 to TZD-23 | same J2, J3, existence of `y` |
| B, `d_m = 0` | TZD-14 | substitution; expressible |
| B, combine the halves | TZD-24 | scalar; expressible once both halves are |
| B, constants `bL <= a/2` and product bound | TZD-25 to TZD-28 | exact scalar; already in the companion program |
| B, `O(p^(M+4))` / `O(p^4)` reading | TZD-28 plus D07, D12 | asymptotic reading and the `p^M` tube (source) |
| C, recurrence and `q < 1` | TZD-15, TZD-29 to TZD-31 | scalar; the companion program has the invariant |
| C, base and one-step invariant | TZD-32, TZD-33 | scalar; expressible |
| C, conclusion `e <= b/g` | TZD-34 | scalar; expressible |
| C, weaker `e' <= q e + b` | TZD-32, TZD-35 | scalar; expressible |
| every `n` and `j` | `repeats`, H5-D20, J6 | a pointwise family feature, or the hand glue J6 |

Needed chemlean features, stated exactly:

1. **Symbolic exponent.** A whole-number or real exponent of an unknown, with the order rules for
   base `> 1` and negative exponents. This blocks `C (1+a)^(-min(j,n-j))`, `c^(-(n-j))`,
   `c0 (1+a)^(-(n-i))`, and the `q` exponent in Part C. Without it the displayed Part A cannot be
   written, let alone proved.
2. **`exp`/`log` of an unknown.** This blocks J4, `(1+a)^(-m) <= exp(-kappa m)` with
   `kappa = a/(1+a)`, the exponential envelope, and the `kappa >= a/2` reading. The gap map's `EL`
   tag is this feature.
3. **A pointwise family over an index with `min` selection.** A way to state and prove
   `M_j <= C (1+a)^(-min(j,n-j))` for every `j` in `0..n` in one claim, or an indexed finite list
   with a universal conclusion. `repeats` can carry a single running invariant but not conclude a
   family over all `j`; this is the H5-D20 drop.

No new chemlean rule was added, and chemlean was not touched.

## Non-chemlean blockers

These are the child's own read-only joins. They are not chemlean features and, per the gap map,
they are not math-open.

- **J1.** Note 184 section 5 gives the unstable and stable maximum rows (H1), (H2) with growth
  `1+a`, `a = kappa1 p^5`, zero threshold. Not shown; source read only.
- **J2.** The base map differs from the graph map by at most `bD |w_j|` (H3), `bD = c p^9`.
  Not shown; source join.
- **J3. Proved and reviewed by hand later.** `h5-extended-cylinder-lipschitz` proves `G` and
  `G^{-1}` are
  `(1+bL)`-Lipschitz in the base/graph coordinates on the whole extended cylinder, with explicit
  constants and `bL<a`. Its fixed-band return-map and `C^5` graph bounds are named antecedents.
  The former smoothing-extension gap is closed; the child remains open.
- **J4.** `(1+a)^(-m) <= exp(-kappa m)` is textbook and also needs feature 2 to be a machine step.
- **J5.** The index bookkeeping (the middle node, odd length) is done by hand.
- **J6.** The inductions are `repeats`; the glue between them and the status "conditional on J1 to
  J6 only" is by hand.
- **Orbit existence.** The exact graph orbit `y` with `y_m = x_m`, forwards and backwards, rests on
  the `G^{-1}` iterates of J3 (extraction D06).
- **Asymptotic reading.** `O(p^(M+4))` and the `p^M` tube (D07, D12) are not exact scalar
  certificates; the exact `4 (c/kappa1) p^4 C` is kept at TZD-28.

## Why no consumer program

The task allows a dedicated consumer only if existing strict results compose into the exact child
statement. They do not:

- The displayed Part A cannot be written in chemlean (probe `probe_power.chem.py`).
- The exponential form needs `exp` of an unknown (probe `probe_exp2.chem.py`).
- The pointwise "for every `j`" family has no term former; `repeats` carries one invariant, and the
  extraction already names the gap H5-D20.
- The only strict leaves for the matching rows (`g1947`, `g1826`) are a running lower bound and a
  min comparison, not the child's pointwise envelope; the leaves that state the envelope rows
  (`g1452`, `g1453`) are gap verdicts for the same language refusal.
- Parts B and C additionally rest on J2 and on J3's unshown (D1)/(G1) antecedents. Strict J3
  supplies the Lipschitz bounds and global orbit existence.

A consumer that proved only Part C, or only the constants, would be a weakened statement or
another micro-leaf, which this task forbids. No consumer `.chem.py` is therefore written. No
existing proof, statement or bound was edited or weakened.

## Checks run

- `uv run chemlean three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py`:
  `ok (6 theorems; resting 6 on assumptions)`, exit 0.
- `uv run chemlean --sorries three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py`:
  `ok (6 theorems; resting 6 on assumptions)`, no missing step listed, exit 0.
- Probes `/tmp/h5probe/probe_power.chem.py`, `probe_exp.chem.py`, `probe_exp2.chem.py` fail with
  the language errors quoted above; `probe_min.chem.py` passes. These are outside the repo.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: run, but it did not finish
  within the 180 s limit, as recorded by other leaves; this report adds no file the general theorem
  imports, so its result does not depend on it.
- Ruff/format: no new program was added, so no new `*.chem.py` needed checking. A repository-wide
  `uv run ruff check .` reports the pre-existing backlog (11562 findings across the tree) and
  `ruff format --check .` reports 491 files to reformat; this report's `.md` is not a Python file
  and changes neither count.

## What would close the child

1. A chemlean feature for symbolic exponents with order/monotonicity, and a feature for
   `exp`/`log` of an unknown, plus a pointwise finite-family conclusion over an index. These go to
   chemlean as a pull request with certificates, tests and an ADR, never as a laxer check here.
2. A machine statement of Parts A, B and C that uses those features and reuses the companion
   program's one-step theorems and `g1947`/`g1826` where they apply.
3. Reading and showing J1/J2 and J3's (D1)/(G1) antecedents, and supplying the hand glue J5/J6.
   J3 is supplied mathematically by the reviewed extended-cylinder hand proof, whose global
   homeomorphism also
   gives forward/backward orbit existence under those same inputs.

Until then the child stays non-strict: not math-open as recorded by the gap map (`EL SJ`), but
blocked by missing chemlean features and by source joins that no program checks.
