# CORE-H-k8-topology: judge's verdict on the original core

Worktree `worktrees/h-polar-leaves`, branch `h-polar-leaves`, HEAD `e3fcd35`.
This is the strict Sonnet judge for the original core **k8-topology** (node
H4/H5 of [LEAF_B.md](../../LEAF_B.md); the barrier of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) step 4,
its Z4 and worry F3, [h43](h43-herman-hypotheses-and-separation.md) 5(ii)-(iv),
[h44](h44-shadow-and-crossing.md) section 5,
[r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md)).

**Repair update, 2026-12-13.** `h4-k8-topology-graph-separation-elementary`
now has a genuine independent Sonnet recheck: `sound`, `strict_closed=true`,
with no remaining join or sorry. Fresh main-session chemlean and `--sorries`
checks pass. This retires blocker 10 for that exact leaf only. The core stays
open because the `d`-uniform Lipschitz input and full assembly remain open.

**VERDICT: closed = false.** The topology of the core is proved or read; the
core as stated is **not** closed. The one genuine open mathematical input is the
`d`-uniform Lipschitz bound `Lip b < 1` for the real lift (Strategy A's H1 and
H6), which is analysis, not topology; and every other link of the core is either
a hand join proved here, a read join, or a program `sorry` that the strict rule
counts. No independent second agent has re-checked the whole conjunction.

## 1. The original core, stated exactly

Let `Z = S^1_lambda x R_T` and `A = R_j x S^1_lambda`. Let `F` be the reduced
return map on the invariant band, or its global base map `f` whose lift is
`F(x) = x + b(x)` with `b` continuous, `b(lambda+1,T) = b(lambda,T)`,
`|b_T| <= B`. Let `C = graph(c)` be an essential invariant circle (`c : S^1 -> R`
continuous, `f(C) = C` as a set). Prove, unconditionally:

1. `f` is a homeomorphism of `Z` with bounded `T`-displacement (equivalently, the
   band injection `F : B -> A` extends to a homeomorphism `F~` of the whole
   cylinder with end preservation);
2. `C` separates `Z` into exactly two open connected sides `U+ = {T > c}`,
   `U- = {T < c}`, with `{T > max c}` and `{T < min c}` on different sides;
3. `f` preserves each side, `f(U+) = U+`, `f(U-) = U-`, so every bi-infinite
   orbit keeps its side;
4. no safe-prefix segment runs from `j = 5d` to `j = 2d` nor the reverse, so
   h5's shadow is impossible.

Plus: the whole of the k8 topology (Jordan, Schoenflies, invariance of domain,
graph separation, global extension, essential-circle separation) must be either
proved outright or read from genuine sources (proof read, not statement-only),
and the r3-audit reduction of the path to {global map + graph separation + IVT}
must be made unconditional and independently checked.

Read literally, clause 1 has two readings: (a) the abstract map theorem "every
admissible `b` gives a homeomorphism `f = id + b` with `f = G` on the band"; (b)
the constructed map "the base map of the extended h41 system is a homeomorphism
and equals `G` on the band". Section 6 shows (a) is **false** for its fourth
clause and (b) is a read join.

## 2. What was actually checked

Read in this worktree (opened and followed, not merely the JSON): LEAF_B.md
sections H/H6/H7; H-README.md; H-ROUND3.md section k8; H-ROUND2.md G3/G4;
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
in full; and the h4 leaves
[graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md),
[base-map-global-homeomorphism](h4-k8-topology-base-map-global-homeomorphism.md),
[centred-uniform-lipschitz](h4-k8-topology-centred-uniform-lipschitz.md),
[shadow-impossible](h4-k8-topology-shadow-impossible.md),
[global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md) in full,
plus the headers/verdicts of the other h4-k8 leaves.

Programs run with `uv run chemlean` (all exit 0). `ok` means no `sorry`;
`not finished` lists the `sorry` count.

| Program | Result |
|---|---|
| graph-separation-elementary | ok (6 theorems) |
| shadow-impossible | ok (16 theorems) |
| collar-barrier | ok (16 theorems) |
| end-preservation | ok (10 theorems) |
| sphere-jordan-read | ok (11 theorems) |
| mayer-vietoris-read | ok (12 theorems) |
| elementary-graph-separation | ok (5 theorems) |
| base-map-global-homeomorphism | not finished (17; 2 sorry) |
| centred-uniform-lipschitz | not finished (16; 1 sorry) |
| global-barrier-endpoint | not finished (6; 2 sorry) |
| displacement-side-preservation | not finished (7; 4 sorry) |
| banach-cylinder-homeomorphism | not finished (14; 2 sorry) |
| collar-and-gluing | not finished (14; 2 sorry) |
| winding-from-lifting | not finished (8; 6 sorry) |
| essential-circle-separation-read | not finished (8; 4 sorry) |
| invariance-of-domain-read | not finished (11; 4 sorry) |
| two-curves-three-components | not finished (13; 2 sorry) |
| single-essential-curve-separation | not finished (9; 2 sorry) |
| thomassen-jordan-schoenflies-read | not finished (10; 5 sorry) |

`grep -c "sorry("` is 0 for the two clean topology programs
(graph-separation-elementary, shadow-impossible).

## 3. Strategy A (global base map by Banach, bounded-displacement barrier)

The r3 audit's preferred route: `f = id + b` is global by Banach, the barrier
uses bounded displacement instead of end preservation, and the only topology is
graph separation and the IVT. Outcomes:

- **[graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md)
  (Q4): proved.** A self-contained hand proof from the definitions of a
  topological space, continuity, connectedness and order completeness: `Psi` is
  a homeomorphism; `U±` open, connected, nonempty, disjoint; `Z \ C = U+ ⊔ U-`
  are exactly the two components; `{T > max c} ⊆ U+`, `{T < min c} ⊆ U-`. `T1`
  to `T3` are proved as Lemmas A, B-G; the IVT is Lemma D' from F0. The leaf
  claims `strict_closed = yes`; the basis is a self-read of the earlier
  decomposition plus an independent second route (Lemma N, over-the-top
  path-connectivity). This judge re-read the whole argument and found every step
  sound. This is the one genuinely completed topological argument of the core.
- **[base-map-global-homeomorphism](h4-k8-topology-base-map-global-homeomorphism.md)
  (Q1/Q2 map theorem T): proved, with 2 program `sorry`.** Given `b` continuous,
  periodic, `||Db|| <= k < 1`, `|b_T| <= B`: `F = id + b` is a bijection of `R^2`
  with `(1-k)^{-1}`-Lipschitz inverse; periodic `b` descends to a homeomorphism
  `f` of `Z`; `|b_T| <= B` gives a two-sided `T`-displacement `B` and keeps both
  ends. The two `sorry` are completeness of `R^2` (Banach existence) and the
  elementary quotient topology, both proved in words.
- **[centred-uniform-lipschitz](h4-k8-topology-centred-uniform-lipschitz.md)
  (the `d`-uniform `Lip b < 1`): reduced.** Confirms the `T`-derivative core
  (`d_T^k omega_0 = c^k p^(12k-3) d^(3(k-1)/2)`, `d`-free, exactly `c p^9` at
  `k=1`) and **refutes** the previous pass's `lambda`-row step (section 6).
  Conditional on H1-H6 and J-graph. **H1 (CH-lambda) is open** ("not proved
  anywhere"); **H6 is new** and itself conditional. This is the analytic blocker.
- **[displacement-side-preservation](h4-k8-topology-displacement-side-preservation.md)
  (clause 3): proved, 4 program `sorry`.** `f(U+) = U+`, `f(U-) = U-` from IVT on
  each vertical ray, no graph-separation theorem needed; the 4 `sorry` are the
  IVT and three set-theoretic steps, proved in words.
- **[shadow-impossible](h4-k8-topology-shadow-impossible.md) (clause 4):
  proved-conditional.** The barrier `f(U±) = U±` for **any** closed `C` whose
  complement is two components with separated ends, complete, no `sorry`, no
  missing case, no IVT and no graph structure in the barrier. It is conditional
  on the read joins (F)+(DISP), (C), (SEP)+(ENDS), (S) of section 8.
- **[global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md):
  proved-conditional.** The graph-case barrier, complete inside the lemma, on
  inputs (B), (G), (R1), (S). Replaces h5's F3 (band extension) and the step
  bound S.

**Strategy A outcome.** The topology (clauses 2, 3, 4) is complete; clause 1's
homeomorphism is proved abstractly but its hypothesis `Lip b < 1` for the real
lift is **not** established uniformly in `d`.

## 4. Strategy B (classical extension, end-preservation barrier)

Fallback for clause 1: extend the band map by Jordan/Schoenflies/invariance of
domain and select sides by end preservation. Outcomes:

- **[banach-cylinder-homeomorphism](h4-k8-topology-banach-cylinder-homeomorphism.md):
  proved, 2 program `sorry`** (completeness, quotient topology).
- **[collar-and-gluing](h4-k8-topology-collar-and-gluing.md): proved-conditional**,
  from (H3) Schoenflies discs and (H4) invariance of domain; Theorem 6 shows these
  are **unavoidable** for `F~` (equivalent to Schoenflies + invariance of domain).
- **[end-preservation](h4-k8-topology-end-preservation.md): proved-conditional**,
  Lemma A proved in full; the single join is the collar homeomorphism `F~`.
- **[invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md):
  proved-conditional** on Schoenflies (Thomassen 3.1, read) + the winding facts.
- **[thomassen-jordan-schoenflies-read](h4-k8-topology-thomassen-jordan-schoenflies-read.md):
  proved-conditional** on Thomassen 3.1 alone (read as page images); Claim S is
  proved equivalent to plane Schoenflies.
- **[collar-barrier](h4-k8-topology-collar-barrier.md): proved-conditional.**
  Barrier iff the edge condition (E'); counterexample `F0(j,lambda) = (12-2j,lambda)`
  shows degree `±1` and a homeomorphism extension do not suffice.

**Strategy B outcome.** A complete fallback for clause 1, but every link is a
**read join** (Jordan Hatcher 2B.1, Schoenflies Thomassen 3.1, invariance of
domain Hatcher 2B.3, the collar/gluing). Under the strict rule a read join is an
unresolved condition.

## 5. Strategy C (homological essential-circle separation)

For a `C` that is only an essential simple closed curve (h42/G4-Stokes path):

- **[winding-from-lifting](h4-k8-topology-winding-from-lifting.md): proved**,
  6 program `sorry` (the lifting facts and winding facts, hand-proved).
- **[sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md): proved**, no
  read join: Jordan from the singular-homology definitions.
- **[mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md): proved**, no
  read join.
- **[essential-circle-separation-read](h4-k8-topology-essential-circle-separation-read.md):
  proved-conditional** on J-CT; Lemma E proves the "exactly two components" step
  is **logically equivalent** to essential Jordan separation.
- **[two-curves-three-components](h4-k8-topology-two-curves-three-components.md):
  proved-conditional** on the reduced Mayer-Vietoris sequence.
- **[single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md):
  proved-conditional**, 2 program `sorry`.

**Strategy C outcome.** Separation of a general essential curve is proved from
read J-CT/MV, and the count is **forced** to be Jordan-strength (not removable).

## 6. Refutations, and their consequences for the parent

1. **The `lambda`-row step of the previous centred-chart pass is refuted.**
   On the extended base map `b_lambda = omega(t, h(lambda,T))`, so
   `d_lambda b_lambda = d_z omega * d_lambda h`. H2 gives
   `d_z omega = O(p d^(-3/2))` (d-exponent `-3/2`), and J-graph only bounds
   `d_lambda h`; so `d_lambda b_lambda = O(p d^(-3/2))`, not `O(p^9)`. Even
   `d_lambda h = O(p^N)` for every `N` leaves d-exponent `-3/2`. **Consequence:**
   H1-H5 cannot close the lemma; the new input **H6** is required. Corroborated by
   [h4-k2-graph-absolute-assembly](h4-k2-graph-absolute-assembly.md) section 7.1
   (`(GRAPH)` is open) and
   [h4-k2-graph-j-chart-transform](h4-k2-graph-j-chart-transform.md) section 4.
   The parent (H41 A1/A2) is unaffected in form but now needs H6.
2. **Clause S (`f = G` on the band) is refuted as not entailed by the
   hypotheses.** Two admissible maps `b_0 = 0` (gives `f = id_Z`) and
   `b_1 = eps(sin 2 pi lambda, 0)` (gives `f != id_Z`) both satisfy the
   hypotheses, so they cannot both equal a fixed external `G`. Read as a
   universal statement over admissible `b`, the four-clause statement is false.
   **Consequence:** `S` is not derivable from the map theorem; it is the read
   join h41 A1, and the parent
   ([global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)) already
   lists it separately as (R1). The parent's (B) is unaffected.
3. **The two-curve frontier clause `delta not in cl U_lo, gamma not in cl U_hi`
   is refuted as written.** For `gamma = {j=0}`, `delta = {j=-1}` (both essential,
   disjoint), `U_lo = {0 < |z| < e^-1}` has `Fr_A(U_lo) = delta`, so `delta` **is**
   in `cl U_lo`. **Consequence:** the correct statement is that `Fr_A(U_lo)` is
   exactly one of `gamma, delta` and `Fr_A(U_hi)` the other. Sibling leaves
   (`r3-k8-topology-two-curves-three-components`,
   `h4-k8-topology-read-mayer-vietoris-two-curves`) still carry the false clause
   and need correction by their owners.
4. **Already-ruled-out routes (not repeated).** R1 shear-chart degree-one lift
   (refuted for all `d >= exp(-a/p^3)`); R2 statement-only Jordan/Schoenflies/
   invariance-of-domain (fixed by the read leaves); R6 smooth-Jordan mod-2
   standalone. The essential-circle count is **forced** to Jordan strength, so R5
   (re-decomposition) adds nothing.

## 7. Verified unconditional results

- **Graph separation (Q4).** A complete hand proof from the definitions; `T1` to
  `T3` proved, the IVT from order completeness. The one genuinely completed
  topological argument of the core.
- **The barrier theorem.** `f(U±) = U±`, side constancy of every bi-infinite
  orbit, for any closed separating `C` with separated ends and a bounded-
  displacement homeomorphism: complete, no `sorry`, no missing case. Counter-
  examples show (DISP) and (C) necessary and (ENDS) not implied by (SEP).
- **The map theorem T.** `F = id + b` is a homeomorphism of `Z` with two-sided
  `T`-displacement `B`, given `||Db|| <= k < 1`: hand-proved from completeness
  and elementary quotient topology.
- **The `T`-derivative core of the centred chart.** `d_T^k omega_0 =
  c^k p^(12k-3) d^(3(k-1)/2)`, `d`-free for all `k >= 1`.
- **Winding facts** (from covering-space lifting), **sphere Jordan** (from
  singular homology, no read join), **Mayer-Vietoris** (no read join).
- **End-placement** `{j < J0}`, `{j > J1}` in different components: input-free
  from F0-F5 via winding.
- **Invariance of domain in the plane** from Schoenflies + winding (removes the
  homology floor of the earlier route).

## 8. Remaining blockers (mathematical)

1. **H1 (CH-lambda): the `d`-free `lambda`-clock normal-form chart with `d`-free
   C^9 bounds on a `d`-free tube.** Open ("not proved anywhere"); source
   [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
   Theorem A. If the tube is not `d`-free, `c0` is not `d`-free and the whole
   centred-chart reduction lapses. **This is the single genuine open input of the
   core for clause 1 via Strategy A.**
2. **H6 (the `lambda`-row error `e_1` is `d`-free small in C^6).** New, required
   because blocker 1's companion step is refuted (section 6.1); itself conditional
   on CH-H ([h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md)
   (11) / note 185 (6)). It is essentially the `lambda`-row of the conclusion, so
   the conditional is weak for that row.
3. **H2 (centred twist)** fails if a `1/W` pole survives in N185-3/N185-4;
   **H3** (`d`-free normal-form remainder, "J-normal") open; **H4** (drift rate
   `c0 > (q+3/2)a`) open; **J-graph** (`d`-free C^6 regularity of `h`) read.
4. **(S) the shadow is an exact orbit segment of `f` with its two ends in
   different components.** Read from h5 Z1/Z4/step 3 and h44 sections 4-5, which
   are themselves conditional. The barrier does not apply to an approximate
   orbit.
5. **(C) `f(C) = C` for the actual Herman circle.** Herman's theorem is a `sorry`
   in h43 (statement read, proof not read); the circle's graph form is a read
   join (R2).
6. **(R1) `f = G` on the band** is a read join, and is provably not entailed
   (section 6.2).
7. **Program `sorry`.** Banach existence (completeness of `R^2`) and the quotient
   topology in [base-map-global-homeomorphism](h4-k8-topology-base-map-global-homeomorphism.md);
   the IVT and set-theoretic steps in
   [displacement-side-preservation](h4-k8-topology-displacement-side-preservation.md);
   the other counts in section 2. Hand-proved but not machine-checked; the strict
   rule counts a program `sorry`.
8. **Strategy B's classical theorems are read from sources** (Jordan Hatcher
   2B.1, Schoenflies Thomassen 3.1, invariance of domain Hatcher 2B.3, the
   collar/gluing). Proofs read, but read joins under the strict rule.
9. **Essential-circle separation (non-graph)** rests on read J-CT / MV, and the
   count is equivalent to essential Jordan separation.
10. **No independent second-agent check** of most leaves; the
    graph-separation-elementary `strict_closed = yes` rests on a self-read and
    needs a genuine third party.

## 9. Quantifiers and degenerate cases

- The `d`-range `exp(-a/p^3) <= d <= d0` is where H1-H5 fail and H6 is needed;
  the previous pass's claim that H1-H5 suffice for all `d` is refuted (6.1).
- The barrier covers both traverse directions (section 7 of shadow-impossible)
  and the empty/nonempty cases; `B = 0`, constant `c` and the identity map fall
  under the argument.
- The `C` of the core is a **graph** (`c : S^1 -> R` continuous), so graph
  separation supplies (SEP)+(ENDS) with `J+ = max c`, `J- = min c`; the max/min
  exist by compactness of `S^1`.
- The non-graph case is genuinely outside graph separation (a different
  component count is possible) and is handled only by the read Strategy C.
- `(ENDS)` is not implied by `(SEP)`; the theorem is stated with `(ENDS)`.

## 10. Verdict and the one highest-value next step

**closed = false.** The topology of the core is proved (graph separation; the
barrier; side preservation; winding, sphere-Jordan, Mayer-Vietoris) or read from
genuine sources (Strategy B/C). The core as stated is not closed because clause 1
is not unconditional: Strategy A needs the open analytic input H1 (with H6), and
Strategy B is a read join. The dynamical joins (C), (S), (R1) are read and
conditional; the program `sorry` are counted; and no independent second agent has
re-checked the whole conjunction.

**Highest-value next step.** Prove **H1 (CH-lambda): the `d`-free `lambda`-clock
normal-form chart with `d`-free C^9 bounds on a tube of width of order `d`, for
`exp(-a/p^3) <= d <= d0`.** This is the only open mathematical input of the core
that is not a read join, and it is the exact step
[r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
Theorem A leaves open. With H1 and H6 (blockers 1-2) the centred-chart bound
`||D^m b|| <= C p^9` follows, hence `Lip b <= 1/100` uniformly in `d`, and clause
1 becomes unconditional via Strategy A. If H1 is shown to fail (e.g. the tube is
not `d`-free), the honest fallback is Strategy B: read/reproduce the classical
extension and the collar, which the task permits as "read from genuine sources"
but which is a read join under the strict rule.
