# CORE-H-k2-graph: strict judge verdict

Judge of the core **k2-graph** of node H of [LEAF_B.md](../../LEAF_B.md), the chart
input `S4` of H64 (which feeds H64 and, through it, H76). This file reads the round-4
`h4-k2-graph-*` leaves, their round-3 and round-2 dependencies, and the notes they
cite; it runs the relevant `chemlean` checks; and it decides whether the conjunction
of the leaves closes the core under the strict rule. It does not trust the workflow
JSON. It writes only itself.

## 1. The exact original obligation

On the whole range `exp(-a/p^3) <= d <= d0`, with `a = c0/N_H` and `N_H = B+J+11`
the H6 cutoff, the core asserts:

- **(I)** the invariant graph `M` of the polar-band section return map exists as a
  `C^5` graph with `d`-free `p`-power bounds; and
- **(II)** the section map `G(lambda,j) = (lambda + omega0(j) + e1, j + e2)` admits
  the shear chart `Psi(lambda,j) = (lambda, r)`, `r = omega0 + e1 - n - gamma0`, with
  - **(a)** `Psi` a `C^5` diffeomorphism onto a set containing `|r| <= 2`, preimage in
    `|j - 7/2| <= 0.251`;
  - **(b)** `Psi G Psi^-1 = (lambda + gamma0 + r, r + phi)`;
  - **(c)** `||phi||_C1 <= 1/4`;
  - **(d)** `||phi||_C4` small enough for Herman's `W^{3,2}` input;
  all uniform in `d`.

The old shear chart is refuted for small `d`. The task forbids silently replacing the
target by `d >= p^s`. **Strict closure** means a second agent checked the whole
argument sound, with no `sorry`, no join made only by reading, no open reduction, and
no missing case.

## 2. Verdict

**closed = false.** The conjunction of the round-4 leaves does **not** close the core.

- Half (II) is a *complete implication* from named inputs, not a proof: every input
  is itself open or reduced.
- Half (I) is conditional on two read inputs (`ROWS`, `CH-lambda`) plus an unresolved
  differentiated graph-transform step; its own program fails.
- No unconditional statement about the real return map exists anywhere in the tree.
- No second agent has checked either half. Four leaf programs fail (section 7), so
  even the machine-checked content of the graph half is broken.
- This matches the round-3 synthesis: "none of k1 to k9 is closed".

Conditional progress is not closure. The honest status is the same as H-ROUND3 k2:
**not closed**, with the chart algebra essentially done and every statement about the
real map conditional.

## 3. Strategies tried, and their outcomes

### 3.1 The old relative-hypothesis shear chart — refuted
[r2-g3-shear-chart-c1-small](r2-g3-shear-chart-c1-small.md). On a range `d >= p^s` it
proves (a)-(c) (the `C^4` claim needs `J >= 32 c + b s + 1`). On the whole range
`d >= exp(-a/p^3)` it does **not** follow from "shear plus `K p^J` in `C^5`" for any
fixed `J`; its section 7 gives a counterexample. The round-3 decision leaf corrects
the model: it is **not** area-preserving (`det = 1 - 2 pi eps omega0' cos`), so the
refutation holds only in the constant-drift / nonzero-flux class. For exact
zero-flux maps the relative hypothesis follows from an absolute one (Lemma D). The
statement is superseded, not closed.

### 3.2 Route A — d-free normal form, exponentially small error (Strategy 2)
Leaves: [exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md),
[nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
[h4-k2-graph-exp-remainder](h4-k2-graph-exp-remainder.md),
[h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md),
[h4-k2-graph-nf-ham-zero-drift](h4-k2-graph-nf-ham-zero-drift.md),
[h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md),
[h4-k2-graph-mod-est-comparison](h4-k2-graph-mod-est-comparison.md),
[h4-k2-graph-cmp-lambda-row](h4-k2-graph-cmp-lambda-row.md),
[h4-k2-graph-orbit-in-x](h4-k2-graph-orbit-in-x.md),
[h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md).

Outcome: E1, E2, E3 are derived from the named inputs **CH-lambda(+FT)**, **P-HAM**,
**TW-data**, **H-graph**. `exponential-assembly` then gives claims (a)-(d) from these
inputs, sharpening the comparison loss `d^(-17/2)` to `d^(-5/2)` (threshold
`a < 2c0/17`). But **H-graph** (the `d`-uniform invariant graph) is open, so even this
route cannot assert (a)-(d) for the real graph return map. `cmp-lambda-row`,
`mod-est-comparison`, `nf-ham-zero-drift`, `chlambda-d-free-tube` are each
proved-conditional on their own reads. **Verdict: complete implication, inputs open.**

### 3.3 Route B — flux, absolute `C^1` plus twist-free `C^4` (Strategy 1)
Leaves: [chart-flux-assembly](h4-k2-graph-chart-flux-assembly.md),
[flux-full-band](h4-k2-graph-flux-full-band.md),
[full-band-exactness](h4-k2-graph-full-band-exactness.md),
[area-density-d-uniform](h4-k2-graph-area-density-d-uniform.md),
[invariant-density](h4-k2-graph-invariant-density.md),
[absolute-error-c1](h4-k2-graph-absolute-error-c1.md),
[absolute-graph-error](h4-k2-graph-absolute-graph-error.md),
[twist-free-c4](h4-k2-graph-twist-free-c4.md).

Outcome: `chart-flux-assembly` proves the implication from five inputs (**FLUX**,
**AREA**, **ERR**, **C4F**, **TW**), reduces it to three (**TW**, the `C^5` budget, and
**C4F**, which internally consumes **FLUX** and **AREA**), and proves a precise
**obstruction**: a small `C^1` error, a near-constant density and zero flux — even
with bounded twist ratio — do **not** close claim (d). An exact area-preserving,
zero-flux model with `kappa = 1` and `N <= 1/120` has `||phi||_C4 > 1/4`. So the `C^5`
budget is a necessary, independent input. `absolute-graph-error` shows "avoid
exponential smallness" is **false as posed**: the `j = t/d` chart carries `1/d`, so
absolute `C^5` smallness needs an exponential rate above `q a`. **Verdict: complete
implication + obstruction; all inputs open or reduced.**

### 3.4 The graph half (Strategy 3)
Leaves: [graph-transform](h4-k2-graph-graph-transform.md),
[uniformity-decision](h4-k2-graph-uniformity-decision.md),
[hyperbolicity-d-free](h4-k2-graph-hyperbolicity-d-free.md),
[rmax-zero-d-free](h4-k2-graph-rmax-zero-d-free.md),
[j-chart-transform](h4-k2-graph-j-chart-transform.md) (refuted),
[graph-to-error-transfer](h4-k2-graph-graph-to-error-transfer.md) (refuted).

Outcome: `j-chart-transform` is **refuted** — the literal `j = t/d` chart fails A2
(in a chart `T = t/L`, the A2 constant is `L p^-12 d^(-5/2)`, so `L = d` gives
`p^-12 d^(-3/2)`, unbounded). The chart must be note 185's `eps^12` rescaling
(`T = j/ell`, `ell = eps^12`). `graph-transform` claims a direct `C^6` contraction on
the exact map in that chart, conditional on `ROWS`; `uniformity-decision` decides
branch (A) (`C, kappa, N` `d`-free) conditional on `ROWS` + `CH-lambda`.
`graph-to-error-transfer` is **refuted**: `h_inf` alone does not bound `e`. **Verdict:
conditional on `ROWS` + `CH-lambda`; not closed.**

## 4. Refutations and their parent consequences

1. **Old shear chart** (r2-g3-shear-chart-c1-small): false for small `d`. Consequence:
   H42/H43 must use the flux route or an exponentially small `C^5` error; the chart is
   stated on the flux/relative class, not on "shear + `K p^J`".
2. **j-chart-transform**: the literal `j = t/d` and `T = t/p^12` charts fail A2.
   Consequence: the invariant graph must be built in note 185's `eps^12` chart (or the
   lambda clock); the p0-ledger and h64 width choice must be re-based on it, not merely
   relabelled.
3. **graph-to-error-transfer**: `h_inf` does not bound `e`. Consequence: `(GRAPH)` and
   `(ERR)` are **independent** inputs; the graph half does not by itself supply the
   chart error. The node needs both.
4. **chart-flux-assembly section 7 obstruction**: area + zero flux + bounded `kappa` +
   small `C^1` error do not give (d). Consequence: `(ERR)` must include the `C^5`
   budget; "the chart closes with three absolute inputs" is false for (d).
5. **absolute-graph-error**: "avoid exponential smallness" is false as posed.
   Consequence: the `C^5` bound needs an exponential rate above `q a`; no power-floor
   replacement is available on `exp(-a/p^3) <= d <= d0`.

None of these is an impossibility theorem for the real dynamics: no leaf shows `S4`
fails. The obstruction leaf `(L)` is unproved and source-less and bounds only the old
relative-hypothesis method.

## 5. Verified unconditional results

Very few, and none about the real map:

- The chart algebra, given the named inputs: `Psi` a `C^5` diffeomorphism with the
  preimage bound (a), the exact shear conjugacy (b), and the `C^1` bound (c)
  ([r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md);
  rechecked in chart-flux-assembly sections 2-3).
- The Faa di Bruno exponent `q = 4` (threshold `beta > 6a`), superseding the crude
  `M^32` (`48a`) — [r3-k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md).
- The exact obstruction model of chart-flux-assembly section 7 (machine-checked
  exact arithmetic).
- The scalar ledgers, exponent identities and `epsilon`-budget in every assembly
  program that exits 0.
- The reduced-twist ratio `kappa <= 17/3 < 6` on the chart band `I0` (centered-twist
  section 4), *conditional on `ROWS`* for the normal-form rows.
- **No** unconditional statement about the real return map, `M`, `e`, `phi`, or the
  flux.

## 6. Remaining mathematical blockers

The core is not closed because each of the following is an open mathematical
statement, not a technicality. Blockers (1)-(3) are specific to the graph half; the
rest are shared inputs of both halves.

1. **ROWS.** The leading divided return field of note 183,
   `(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`, with `Lambda = (15 - 35 nu + w^2)/32`, and
   its differentiated corrections. It is the sole physical input of the graph half's
   normal-form chain (`centered-twist` J1, `exact-twist-ratio` ND/ROWS,
   `uniformity-decision` J-ROWS). It is **read** from note 183, not re-derived. The
   `centered-twist` program that is supposed to check the derived rows **fails**
   (section 7).
2. **CH-lambda.** The `d`-free holomorphic tube for the averaging (the full polydisc,
   not only the star-shaped tube), which makes the exponential rate `b0` free of `d`.
   `chlambda-d-free-tube` reduces it to the read primitive `CHART-FIELD` and the
   interface `IC`; `lambda-tube` leaves `EXT` (the single-valued continuation of the
   averaged field from the star to the full polydisc, where `u` winds around zero) and
   `IC` open. This is the "one place the floor genuinely matters".
3. **The exact lambda-dependent invariant graph (S4/EXCL).** `graph-transform` claims a
   direct `C^6` contraction on general graphs in the `eps^12` chart, but (i) its
   program fails at line 127, (ii) it rests on ROWS, (iii) `J-ITER` (h41's contraction
   and `C^5` limit) is hand functional analysis, not machine-checked, and (iv) the two
   siblings `absolute-assembly` section 7.1 and `exponential-assembly` section 8
   describe the graph sibling's argument as a *lambda-independent* contraction with an
   unjustified transport step (`||(I-T)^-1|| = O(p^-5)`, not `O(1)`). Whether the
   current direct-contraction text closes that gap is not settled by any checked
   argument; the version conflict itself means no single agreed, checked proof of `M`
   exists.
4. **J-ITER.** h41 Lemmas A and B, the `C^0` contraction and the `C^5` limit are hand
   functional analysis; the program does not check convergence.
5. **FLUX** on the full band. `flux-full-band` / `full-band-exactness` give zero signed
   `rho`-flux on the enlarged strip `|r| <= 2 + 1/240`, but conditional on the graph,
   band, slice and averaging joins; the `|r| <= 3/2` statement of r2 is not the target.
6. **AREA.** The `d`-uniform `C^4` smallness of `rho/rho_min - 1`. `area-density-d-uniform`
   and `invariant-density` prove the exact form and invariance but reduce the smallness
   to a graph input (`||d_lambda h||_{C4} <= C_h p^3`, open) and a section input
   (`||d_l H'||` small). The scalar spread `delta <= 1/(25 kappa)` does not give the
   `C^4` quotient norm.
7. **ERR.** The absolute `C^5` smallness of `e`. `absolute-graph-error` shows it is
   false as posed; it needs the exponential comparison (CH-lambda + P-HAM + TW-data)
   with rate above the `d`-loss `q`. `absolute-error-c1` is conditional on that
   comparison.
8. **C4F.** The twist-free `C^4` bound `||phi||_C4 <= C4(kappa)(N_5 + Delta)`.
   `twist-free-c4` proves it only under the added density condition
   `eps + ||eta||_C4 <= 1/2` (needed for Lemma F); the literal statement (arbitrary
   finite `eta_4`) is not established.
9. **TW.** `M_tw <= 6 m`, `m >= 11`. `exact-twist-ratio` reduces it to ND (the analytic
   normal-form data) and ROWS; both read.
10. **No second-agent check** of either half, and **four failing programs** (section 7).
    Under the strict rule this alone prevents closure.

## 7. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

- `uv run chemlean` on all 28 `h4-k2-graph-*.chem.py`. 24 exit 0. **Four exit 1:**
  - `h4-k2-graph-graph-transform.chem.py:127` — cannot show `p^65 - p^65 d^65 >= 0`
    (true for `0<d<1`; a chemlean step the program omits). This is the graph-half
    construction program.
  - `h4-k2-graph-centered-twist.chem.py:463` — theorem
    `the_two_fast_divided_rows_have_rates_two_three_and_the_octupole_shift` is **false**;
    and `:603` — the four slow circle means check fails. This is the graph-half
    normal-form-data program.
  - `h4-k2-graph-lambda-tube.chem.py:193` — `TypeError: dict ** int`. This is the
    CH-lambda program.
  - `h4-k2-graph-return-comparison.chem.py:61` — cannot take `exp` of a symbolic
    quantity. This is the E3 comparison program.
- `--sorries` on the assembly programs confirms their named open inputs:
  `chart-flux-assembly` (FLUX, AREA, ERR, C4F, TW), `absolute-assembly` (GRAPH, ERR,
  TW, DEN0, DEN4, FLUX, C4F), `exponential-assembly` (CH-lambda/FT, P-HAM, TW-data,
  H-graph, exp-series), `uniformity-decision` (ROWS, CH-lambda).
- The chart-flux-assembly program prints the expected three lines including the
  obstruction `kappa=1, zero flux, N<=1/120, but ||phi||_C4 > 1/4`.
- Full-repo `ruff`, `pytest` and `general_theorem --sorries` were **not** run (they
  belong to the final judge). No float run is used as proof. No file other than this
  one was written, and nothing was committed.

## 8. One precise highest-value next step

**Prove ROWS: derive the leading divided return field of note 183,
`(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`, and its differentiated corrections, from the
explicit Hamiltonian (the two Legendre inner means and the averaged torque), so that
the normal-form data D1-D4 are proved rather than read.**

Why this step: ROWS is the **sole physical input** of the graph half (`centered-twist`
J1, `exact-twist-ratio` ND/ROWS, `uniformity-decision` J-ROWS) and of the twist input
`TW` of the chart half; it is a **finite, explicit, checkable** computation (not an
analytic-continuation problem); and it is currently only "read" from note 183, with
the program meant to check it (`centered-twist.chem.py`) **failing**. Doing it removes
the largest read join in the node and, together with `CH-lambda` (blocker 2), decides
`S4(EXCL)` — the graph half (I) — which is the one place the floor genuinely matters.

Concretely: (1) re-derive the rows and the slow coefficient `Lambda` from the explicit
potential and inner means; (2) repair `centered-twist.chem.py` so its theorems pass
(the false theorem at line 463 and the arithmetic at line 603), or record precisely
which row identity is wrong; (3) then settle whether the direct `C^6` contraction of
`graph-transform` section 3 (on general, lambda-dependent graphs) is valid — repairing
its line-127 failure and obtaining a second-agent check — or supply the differentiated
transport estimate the siblings flag as missing. Until ROWS and CH-lambda are proved
and one of these two graph arguments is independently checked, (I) stays open and the
core stays not closed.
