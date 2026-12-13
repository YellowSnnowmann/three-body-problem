# b4-p-parabolic-a10-ledgers-and-h16-interface

Serves node P of [LEAF_B.md](../../LEAF_B.md): P1 (locate the last outward leg), P2 (exact
equality at the escape threshold), P3 (future clearance), and the T1 hypothesis-ledger P-rows.
Covers inventory residuals **p-parabolic-r100** (L3 finite chain), **r101** (L1 validated return
enclosure), **r102** (t1 ledger P-rows), **r103** (a5/a7 interface), **r105** (r2-hypotheses
later-crossing joins at the corrected `R^(-3/2)` rate) and **r106** (the exact H16 interface) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8. Kind: integration / interface typing.

**Status: proved-conditional modulo H16, the sibling leaves, and named textbook steps.**
`strict_closed = false`. Every P-support interface is given one canonical statement with exact
hypotheses and conclusions, and its typing (a producer's conclusion implies a consumer's
hypothesis) is proved by hand and checked as finite bookkeeping in
[b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py](b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py)
(`uv run chemlean`: `ok (26 theorems; resting 13 on assumptions)`; `--sorries`: the same, **no
`sorry`**; ruff clean).

**What is new against the first attempt.** The first attempt typed the interfaces against the
round-2 leaves (`r2-g4-ledger-L1/L3`, `A2/A3`) and left the producer gaps as bare names. This
version (i) retypes every interface against the leaves that actually carry the P node now
(`a1` to `a9`, `b2`, `c6`), (ii) records the P3 producer's leading periapse drift `G` and its
sign rule (absent before), and (iii) adds the **finite-data obstruction** (section 6): a proof
that no producer *of this assembly* supplies the equality, so the two equality rows
`P2.EQUALITY`/`P2.EXACT_STATE` and `P3.FLOOR_TAIL` are typed only by importing the equality from
H16(f) together with a separation modulus, and the assembly's external input is H16. The single
non-textbook external hypothesis for the P node proper is still
**H16** (notes 15 and 16), stated in section 1 and **not proved here**; it is not subtree H. The
method hypothesis **H-width** is not an input at all: `a3` removes it (Routes A and B).

## Joins made by reading, and sources

Read in full for this file:

- [CORE-c3-p2.md](CORE-c3-p2.md): the core statement, the three strategies, the refutations, the
  open joins, the "single most promising next step".
- [r2-hypotheses-at-later-crossings.md](r2-hypotheses-at-later-crossings.md): the source of r105
  (the note-41 (2) rates, the `eta = ecc_inf/2` deduction, the floor/spin/height split).
- [b4-p-parabolic-a1-hypothesis-a-from-h16.md](b4-p-parabolic-a1-hypothesis-a-from-h16.md) and
  [b4-p-parabolic-a8-periapse-floor-and-sign.md](b4-p-parabolic-a8-periapse-floor-and-sign.md):
  the `v*` equivalence (H16(a)-(d)) and the periapse drift `G` and its sign rule.
- [b4-p-parabolic-a5-section-admissibility-and-critical-shot.md](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md):
  the H16 clause list (a) to (g), the explicit `S0`, the critical-shot existence.
- [t1-hypothesis-ledger.md](t1-hypothesis-ledger.md) at the ledger table (the 40 rows, the two
  readings, the classes `L, K, Rt, Z, E, W, C`) and section 6 (the seven obligations).

Read at their headers and deciding sections:

- [b4-p-parabolic-a2-validated-prefix-soundness.md](b4-p-parabolic-a2-validated-prefix-soundness.md),
  [b4-p-parabolic-a3-prefix-completeness.md](b4-p-parabolic-a3-prefix-completeness.md),
  [b4-p-parabolic-a4-effective-section-constants.md](b4-p-parabolic-a4-effective-section-constants.md),
  [b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md),
  [b4-p-parabolic-a9-strict-clearance-hypotheses.md](b4-p-parabolic-a9-strict-clearance-hypotheses.md).
- [b4-p-parabolic-b2-computable-separation-equivalence.md](b4-p-parabolic-b2-computable-separation-equivalence.md)
  (header and section 0: the decidability equivalence and its hypotheses),
  [b4-p-parabolic-c6-sigma-real-analytic.md](b4-p-parabolic-c6-sigma-real-analytic.md) (header:
  `Sigma` real-analytic, resting on H16 and BFM Cor. 2.11; `J-FLOW` is dropped).
- [a5-kepler-state-table.md](a5-kepler-state-table.md), [a7-section-propagation.md](a7-section-propagation.md),
  [b4-x-integration-verifier-ledger.md](b4-x-integration-verifier-ledger.md) (the total reading and
  the five clearance rows).
- `LEAF_B.md` rows P1 to P3 and the P, O, termination table; `CONTINUE.md`; `leaves/README.md`;
  `ROUND2.md` sections g4-ledger and g5-p2; `B-NONH-AUDIT.md` section 8.

**Not read:** notes 15, 16, 41, 132, 178, 179, 182 themselves (hand proofs; read here only
through the leaves above). Chazy, McGehee, BFM, GMPS, Pila-Wilkie, Herman, Julliard-Tosel,
Sutherland, Hasse are **quoted, not read**; nothing here rests on any of them except through a
leaf that names it as a `sorry`. No float run is used as proof.

Joins made by reading (no program checks them):

- **J-H16.** H16 (notes 15 and 16) is a correct hand proof under review. This is the single
  non-textbook hypothesis of the P node. Section 1 states it; it is not proved here.
- **J-leaves.** The producer statements of `a1` to `a9`, `b2`, `c6` are as those files state them.
  This file types their conclusions; it re-proves none of them.
- **J-rows.** Each status in the ledger (section 4) is my reading of `t1-hypothesis-ledger` and
  `b4-x-integration-verifier-ledger`. The program checks only the shape.
- **J-notes.** The note-41 tail rates and the note-132/178/182 hypotheses are as the r2 leaf
  reports them; the corrected exponent `R^(-3/2)` is the one `CONTINUE.md` and `m1o-reentry` fix.

## 0. What the lemma asks, and what "well-typed" means here

An **interface** is a triple `(P, H, C)`: a producer statement `P` with hypotheses `Hyp(P)` and
conclusion `Con(P)`, a consumer hypothesis `H`, and a consumer `C`. The edge is **well-typed**
when `Con(P)` implies `H` under the shared background (the domain, the masses, `G = 1`, `E < 0`,
NOHIT, the section `R = S`). A **support assembly** is a finite set of such edges. It is
well-typed when each edge is well-typed and each producer is either an axiom (H16, a textbook
theorem, an exact rational check, or a named sibling leaf) or the conclusion of an earlier edge.

**Composition lemma (hand).** If every edge of an assembly is well-typed and the producer graph
is acyclic with all leaves in the axiom set, then the assembly is well-typed. Proof: by induction
on a topological order; an edge whose producer is an earlier conclusion composes two
implications, and implication is transitive. The program checks the acyclicity and the axiom set;
the implications are the per-section hand proofs below. QED.

The rest of this file is the ledger of edges. Section 1 gives the axiom H16. Sections 3 to 5 give
the four interface families the task names. Section 6 gives the obstruction. Section 7 lists what
is typed now and what stays open.

## 1. The single external dependency: H16 (r106)

H16 is the conjunction of the clauses below. Each is stated in note 15 or note 16, whose proofs
are hand arguments under review; none is re-derived here. The notation is that of
[b4-p-parabolic-a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) section 1:
Jacobi inner pair `(q, u)`, `r = |q|`, `eps = |u|^2/2 - kappa/r`, `kappa = G(m_i + m_j)`; third
body `Y`, `R = |Y|`, `V = Y'`; unit `K = GM = 1`; `n = m_i m_j/(m_i + m_j)`, `f = (m_i + m_j) m_k/K`,
`A = G m_i m_j`, `a = 2A/W`, `W > 0` a lower bound on `-E`; the section `R = S`, `Y = S e`,
`V = v e + b/S`, `|b| <= H`, `v in [0, 3/sqrt(S)]`.

- **(a) Radial bounds on the exterior.** If `R >= S >= max(4a, a + 2Bp/W, 8H^2/3)` and `r <= a`,
  then `r < a` at a supposed first equality and
  `-2/R^2 <= R'' <= -1/(2R^2)`, `|Y x V| <= H`, `r < a`. (`Bp = G m_k(m_i + m_j)`.)
- **(b) Spin loss.** On an unresolved ascent, and on an excursion that turns, the pair angular
  momentum `s = n h` changes by at most `(28/3) Q`, `Q = n G m_k a^2 / S^(3/2)` (for a turn at
  radius `T`, `(28/3) Q sqrt(1 - S/T)`; for a never-turning ascent the same `O(S^(-3/2))`).
- **(c) Direction.** If `4H/sqrt(S) + a/S <= 1/512`, every vector from a pair end to the third body
  makes with `e` a unit direction within `1/256`.
- **(d) Transport.** On a common unresolved prefix satisfying note 16's condition (2), on the
  compact family with the `B` of note 16 section 3, `sqrt(S) >= 20000 C` with `C = 64 J B^2` gives
  `D(t) <= z(t)/1000`, `D` the running maximum of `|Delta q|, |Delta u|` between the two shots.
- **(e) Uniform exterior estimates.** Under `E < 0`, NOHIT at floor `d`, and no fast escape, for
  `S` above the explicit thresholds: over the time `T` after the crossing, `R >= S/2`, the inner
  pair stays `r <= a`, the tidal acceleration on the pair is at most `kappa/(4a^2)`, and the pair
  spin changes by at most `sigma`.
- **(f) Critical-speed graph.** The critical speed is unique and continuous in the data, and the
  graph `Sigma = {Delta = 0}` is `C^1` on the compact family. Only continuity is used by the P1
  interface; the `C^1` form is the interface to P2.
- **(g) Units and constants.** `K = 1`, `G m_a <= 1`, and the constants `a, H, W, B` of note 16
  section 1, depending on the masses and the box only, not on `S`.

**H16(a+).** Clause (a) with its strict conclusion `r < a` at a supposed first equality. It is the
form the energy and spin bands (section 3) use. The program checks only that the clause inventory
used by the interfaces is exactly `(a)` to `(g)`; it does not prove any clause.

**The same H16 across the node.** The P-support leaves all use this one bundle: `a1` uses
H16(a)-(d); `a5` uses (a)-(d) plus the (e)-(g) it derives; `a8`/`a9` use H16(a) and the limits;
`c6` uses H16(f). That the bundle is a single, `S`-independent object is J-H16. If the H fleet
splits or renumbers the clauses, every interface in section 2 must be rechecked against the new
numbering; the program's `the_h16_clauses_used_are_exactly_the_stated_clauses` is the guard.

**Explicit `S0`.** `S0` is the maximum of the computable numbers listed in
[b4-p-parabolic-a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) section 7
(`4a, a + 2Bp/W, 8H^2/3, 100, 1024a, (4096H)^2, (20000C)^2, f(9+H^2)/W, (56 n G m_k a^2/(3 sigma))^(2/3),
(128 n G m_k a^2 T/sigma)^(1/3), (512 G m_k a^3/kappa)^(1/3), 2VT, twice the first three`). For
`S >= S0` every clause of H16 holds at once. This is a finite exact-rational check of the
threshold arithmetic (the a5 program), not a proof of the clauses.

## 2. The interface ledger

The edges the task names, with the producer leaf, the consumer hypothesis, and the typing.

| ID | Interface | Producer (leaf) | Consumer hypothesis | Typing |
| --- | --- | --- | --- | --- |
| I1 | section admissibility | a5, H16(a+),(b),(c),(d) | `S >= S0`, band `D = {eps <= -w0, h >= h0}` | exact (section 3) |
| I2 | critical shot | a5, H16(a),(f) | a `v in [0, 3/sqrt(S)]` with `R -> inf`, `R' -> 0` | exact (section 3) |
| I3 | crossing spin floor | a4 (constants) | `s0 >= sigma` | textbook (section 3) |
| I4 | validated prefix, soundness | a2 (Thm 2) | `S2/M1/P1` window `[0,T]`, gaps `>= d` | textbook (section 3) |
| I5 | prefix completeness | a3 (`CERT`, Route A/B) | a success on `B0` for every true crossing | textbook (section 3) |
| I6 | finite chain | I4, I5 | `P1.PAST` on `[0,t_k]` | producer (section 3) |
| I7 | exact start table | a5-kepler (exact scalars) | a7's `Omega*` membership and floor tests | exact (section 5) |
| I8 | section point | a7 (Thm 2), I7 | `P1.PAST` crossing state | sorry (section 5) |
| I9 | critical speed `v*` | a1, H16(a)-(d) | `P2.EXACT_STATE` equivalence test | H16 (section 5) |
| I10 | later-crossing record | r2 leaf (note 41 (2)) | `R` hypotheses at every integer crossing | textbook (section 5) |
| I11 | H16 graph | c6, H16(f) | `Sigma = {Delta = 0}` is a `C^1` null graph | textbook (section 5) |
| I12 | periapse drift | a8 (`G`, sign rule) | P3 tail sign at the limiting periapse | sorry (section 5) |
| I13 | P3 clearance | a9 (H_conv, H_R, H_prefix) | floor on the whole tail | sorry (section 5) |
| I14 | P2 equality | b2 (separation) | `v = v*` decidable | sorry (section 6) |

The program checks that every interface has a known kind, that the producer graph (I6 names I4,
I8 names both a7, its open producer, and I7, its exact start table) is acyclic with every
producer edge pointing at a declared interface or a leaf, and that the only interfaces whose
producer it records as itself open are I8, I12, I13, I14 (a7, a8, a9, b2). The kind column is a
coarse shape-check: read against the producers (section 5), the interfaces that import a
non-textbook hand result are I1, I2, I9 (H16), I8 (a7's `validated_enclosure_converges`), I10
(notes 132/178/182) and I11 (BFM Cor. 2.11); the program's grouping of I3, I4, I10, I11 as
"textbook" is its shape convention, not a claim that those producers carry no named step, and I8
is recorded as an open producer because a7 carries the named `sorry`. `a3` removes the method
hypothesis H-width (Routes A and B).

## 3. P1: the finite prefix and the chain (r100, r101, r103)

### L1: the validated return enclosure (r101)

**Statement.** Inputs, all rational: masses; a box `B0 = [z_lo, z_hi]` (with the augmented
`rho_ij` box `[1/r_hi, 1/r_lo]`); a floor `d > 0`; a horizon `T > 0`; an order `p >= 1`; step
bounds `0 < hmin <= hmax`. The routine `V` (a priori box, Taylor step, gap test) runs in finitely
many exact rational operations.

- **Theorem 2 (soundness, every `T`).** If `V` reports success on `B0` with horizon `T`, then for
  **every** state `z0 in B0` the true three-body orbit through `z0` exists on `[0,T]`, lies in the
  recorded boxes, and keeps every gap `>= d` there. This is proved in
  [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md) (22 theorems; one named
  step, the completeness of the real numbers) from the completeness of the reals, which yields
  Banach's fixed point theorem, the mean value theorem and the intermediate value theorem, plus
  the corrected Picard inclusion `eps + h F <= rho`; the spatial KS identities are machine-checked.
- **Theorem 4 (completeness).** Fix `B0` of width `w_0` and suppose the true image has all gaps
  `>= g* > d` on `[0,T]`, `kappa = g* - d`. Then for every `eta > 0` there are `p, hmax, hmin` and
  a width bound `eps > 0` such that `w_0 <= eps` makes `V` succeed. This is proved in
  [b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md) (25 theorems; seven named textbook
  sorries) from the Taylor remainder, the Gronwall/Lipschitz flow bound, interval inclusion and
  interval Newton, with the corrected one-step recursion of `r2-g10` (Route A) or the
  interval-Picard fixed point (Route B). The method hypothesis **H-width** is **removed** by a3;
  a3 shows it is false for the plain mean-value form, where the corrected factor
  `exp(T (D h^p + K rho))` is needed.

**Corrections.** (1) "Uniformly for any `T`" holds for **soundness**, not for success: for a fixed
box of positive width the boxes can leave the `{gaps >= d}` region once `T` is large, so the true
claim is `eps(T)`. (2) The hypothesis "every `B_k` stays at squared gaps `>= d^2`" is the test the
routine runs, checked in exact rational arithmetic, not an assumption on the orbit. (3) `E(x) < 0`
and the rationality of `x` are unused; the only input is `B0`. (4) A step cap `hmin` is needed for
termination. (5) The Lipschitz bound needs convexity, so the gap test is on the whole box `B_k`.

**Typing (I4, I5).** `Con(L1 Theorem 2)` is "true orbit enclosed on `[0,T]`, all gaps `>= d`". The
consumers S2, M1, P1 each ask for exactly a validated enclosure of the true flow on a window with
a gap floor. So `Con(a2) => H(consumer)`, with `B0` supplied by the caller. `Con(a3)` is the
matching completeness: a true crossing in the floor region is found by `V` for fine enough boxes.
The crossing-time box is the job of `s2-transversal-exit` and the interval Newton step of
`s2-validated-segment-floor`; this edge takes `B0` as given. **This is the step the first attempt
left as the bare sorry `validated enclosure convergence`: it is now carried by a3 (Routes A/B, no
H-width),
not by a new external hypothesis.**

### L2 and L3: the finite chain on real orbits (r100)

**L2 (one-step admission).** For each `i`, `B_i` lies in the admitted set (the exact test that the
launch from `B_i` meets the hypotheses of S1, S2, R, M). **L3 (finite chain).** A witness is
`w = (k, T_1 < ... < T_k, B_0, ..., B_k)` with `B_0 = x` exact. `L1` is the per-step enclosure,
with the added clause `L1(c)`: no outward crossing of `S` in the open interval `(t_{i-1}, t_i)`.
The claim is: `V_P(x, w) = accept(P)` implies `Q(k)` — `X` on `[0,t_k]` lies in the tubes,
`X(t_i) in B_i`, the `B_i` are admitted, and the outward crossings on `[0,t_k]` are exactly
`t_1, ..., t_k`. This is a **soundness** statement.

**Typing (I6).** The induction is the admission chain: `L1(c)` and `L2` are the per-step
hypotheses, and the chain claim is proved by the Lipschitz margin on the ball, the orbit-stays
bound from `|f| <= F`, root existence and strict-monotonicity uniqueness. So `Con(I4, I5) => Q(k)`,
and `Q(k) => H(P1.PAST)`. **J-A2A3.** The round-2 hypotheses `L1` and `L2` of the L3 leaf are now
carried by the a2/a3 leaves (soundness and completeness) and the admission chain; the label
mapping is the join.

**What stays open.** Completeness of the chain (that a true crossing state lies in `A_{u'}` for
some `u' > 0`, i.e. `mu(z*) > 0`) is a named gap and is not proved. There is no bound on `k` in
advance; with a least trip time `tau0` one has `k <= e/tau0`, but `tau0` is itself a hypothesis.
`B_k` is not shown to be the **last** outward crossing: that is P2/P3 or node Z, not this lemma.

## 4. The t1 hypothesis-ledger P-rows (r102)

The ledger has 40 rows; the five P-rows and their two readings are below. `LEAF` means a sibling
leaf claims it; `OPEN` means no check is known; `DOM` means true on the domain.

| Row | Promise | Total | Content | Interface |
| --- | --- | --- | --- | --- |
| P1.PAST | LEAF | LEAF | a finite leg, validated segment | I6 (a2/a3 chain) |
| P1.LAUNCH | OPEN | OPEN | class `L` (next launch admitted) | I5, I6 |
| P2.EQUALITY | OPEN | OPEN | class `E`: `Delta = 0` at the critical speed | I9, I14 |
| P2.EXACT_STATE | OPEN | OPEN | class `E`: the exact crossing state | I9 |
| P3.FLOOR_TAIL | DOM | OPEN | Lemma U; total: class `C` on the binary left behind | I12, I13 |

**Typing (I6, I9, I12, I13, I14).** `P1.PAST` is typed by the a2/a3 chain (section 3).
`P1.LAUNCH` is the same one-step statement as `S2.NEXT_LAUNCH` and `M1.REENTRY_LAUNCH`; it is
typed by I5 and I6 for a **finite** prefix, and the infinite case is node K, not here. `P2.EQUALITY`
and `P2.EXACT_STATE` are class `E`: by [CORE-c3-p2](CORE-c3-p2.md) no robust (interval) verifier
accepts a P start, and `Z_sec` is decidable iff a computable separation `phi` exists; the equality
test needs the exact closed condition `v = v*`, which is I9/I14 (section 6). `P3.FLOOR_TAIL` is
class `C`: under the promise reading it is `DOM` (Lemma U of `t1-hypothesis-ledger`), and under
the total reading it is the clearance obligation `C` on the binary left behind, including the case
where its limiting periapse equals `d` (I12, I13; section 5). The five clearance rows
`{S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL}` are exactly the
rows open only under the total reading.

**Classes.** The four open P-rows fall into `L` (`P1.LAUNCH`), `E` (`P2.EQUALITY`,
`P2.EXACT_STATE`) and `C` (`P3.FLOOR_TAIL`); `P1.PAST` is `LEAF`. The program checks this
partition and that `P1.LAUNCH` is the only open row that is a finite search (class `L`). The
ledger statement holds, in the total reading, iff `L, K, Rt, Z, E, W, C` all hold; this file types
the P part of `L`, `E` and `C` and leaves the rest.

## 5. The a5/a7 interfaces, and the later-crossing record (r103, r105)

### a5 and a7 (r103)

**a5: the exact start table.** At a rational start, `E`, `L`, `|L|^2`, `h_out^2`, the sign of
`Rdot`, and the floor tests are exact rational or depth-1 radical comparisons in
`Q, Q(r), Q(|Y|)`; `e^2` is in `Q(r)`, `a` is `Q(r)` after one field inverse, and `periapse >= d`
is a depth-1 test (section 6 of a5). **The critical speed `v*` of note 16 is not given a closed
form**; it is defined as a limit of motion. Its *uniqueness and continuity* are H16(f); its
*existence* is H16(b) plus connectedness, proved in a5; the *equivalence* `R -> inf, R' -> 0 <=>
g = v* - R' = 0` is a1 (H16(a)-(d)). The test `Rdot = v*` would need `v*` as an exact number; that
is the obstruction of section 6.

**a7: section propagation.** `a7`'s reading (a) (a semialgebraic pullback) is false; its exact
version is the integral saturation `Omega*` (Theorem 1, hand). Its reading (b) is the procedure `P`
(validated Taylor integration, interval Newton on `g`, then `a6` quantifier elimination on the box
`B`), proved conditional on `validated_enclosure_converges` (J2). `P` halts and is correct when
`Phi(x0)` is in the interior of `Omega` or of its complement; the boundary and the tangential /
infinite-`tau` cases are left open (`H-bd`).

**Typing (I7, I8, I9).** `Con(a5-kepler)` is the exact start table; `H(a7)` is the exact membership
test for the integral-boundary part and the floor tests. So `Con(I7) => H(a7)`: a5's `I(x0)` is
exact and `Omega*` is given by `a6` quantifier elimination, which is exactly Theorem 1 of a7. The
reverse edge `Con(I8) => H(P1.PAST)` carries the named `sorry` `validated_enclosure_converges`.
The `v*` step is needed only on the P2 side (I9), not by a7's `P`, which uses `a6` on the box and
never evaluates `v*`. So the a5/a7 interface is well-typed with `v*` isolated on the P2 edge.

### The later-crossing record at `R^(-3/2)` (r105)

**The corrected rate.** On a zero-speed departure the tail variables of note 41 satisfy, on the
unending leg (`e = Y/R` the **outer direction**, `s = q x u` the inner spin, `h = Y x V` the outer
angular momentum, `A = u x s - kappa q/r` the inner Laplace vector, `ecc = |A|/kappa` the inner
eccentricity):

    |A(R) - A_inf| <= 256 a^2 V0 / R^(3/2),   |s(R) - s_inf| <= 128 a^2 / R^(3/2),
    |e(R) - e_inf_vec| <= 8H / sqrt(R),       |h(R) - h_inf| <= 8C / R^(3/2).

**The correction.** The re-entry loss is `S^(-3/2)`, not `S^(-2)` (`CONTINUE.md`,
`m1o-reentry-same-pair-gap-floor`). The old `S^(-2)` is a strictly stronger claim than the notes
support: for `R = w^2 > 1`, `R^(-2) = 1/w^4 < 1/w^3 = R^(-3/2)` (program). The corrected threshold
is `R_e = (2c/ecc_inf)^(2/3)`, larger than the old `(2c/ecc_inf)^(1/2)` (program). The direction
bound `R^(-1/2)` is weaker than the action bound `R^(-3/2)` (program); the eccentricity condition
(2) is carried by the action bound, so `eta = ecc_inf/2` holds with the `R^(-3/2)` rate.

**Typing (I10).** `Con(note 41 (2))` gives `|A(R) - A_inf| <= c R^(-3/2)`, so for
`R >= R_e = (2c/ecc_inf)^(2/3)` one has `ecc(R) >= ecc_inf/2`. This is exactly the hypothesis
`H-eta` (`ecc >= eta`) of notes 132/178 at **every** integer `R >= R_e`, with `eta = ecc_inf/2`, a
positive rational function of the fixed data (program). The record is stated in full in the r2
leaf: `H-field` (`E` algebraic, degree `<= 8`), `H-L` (`L` rational), `H-floor` (NOHIT),
`H-visit` (note 41 section 1), `H-eta` (this edge), `H-M` (`M = infinity`), `H-C` (`C = p+4`,
orbit-dependent, ineffective). Every row is available from the start data except `H-lowness`, the
open reduction r4.

### The P3 producer: the leading drift `G` and its sign (r105/P3)

**a8's drift (new here).** On the zero-speed departure the near periapse `rho` of the limiting
Kepler orbit drifts by the quadrupole tide. With `N_inf` the outer direction at infinity,
`e_hat = A_inf/e_inf`, `y_hat = s_hat x e_hat`, `n_x = N_inf . e_hat`, `n_y = N_inf . y_hat`:

    G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y,
    rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1)).

The prefactor is positive for `0 < e_inf < 1`, `m3, a_inf, m > 0`, so `sign(G) = sign(n_x n_y)`
when `G != 0`, and the tail sign `sign(rho(t_k) - d) = -sign(n_x n_y)` is eventually constant: a
**grazing floor** when `n_x n_y < 0`, a **hit** when `n_x n_y > 0`. The program checks the
positivity of the prefactor times `n_x n_y`, the drift's sign at both signs of `n_x n_y`, its
vanishing when `n_x = 0`, and the two tail signs. This is the P3 producer's leading term; it is
the content the first attempt omitted.

**Typing (I12).** `Con(a8)` is the tail expansion with the sign rule; `H(P3)` is the future floor
with equality allowed at the limiting periapse. The leading term types; the **equality** case
`rho_inf = d` does not (section 6). The `G = 0` case is reduced to the `R^-2` coefficient `D`
(a8), not decided.

## 6. The obstruction: the equality rows are not typeable by finite data

This is the precise obstruction the task invites. It separates the rows that the assembly *does*
type (P1) from the rows it *cannot*, and shows that the assembly's external input is H16.

**The producer classes.** By section 2, every producer of the P-support assembly is one of: H16
(an external hand proof); a named textbook theorem; a finite exact-rational check; or one of the
four leaves `a7, a8, a9, b2` that carry an open named step (a7's `validated_enclosure_converges`
on I8; a8, a9, b2 as below). Each *sound* finite producer returns a verdict from finitely many
exact rational operations on the start `x` — equivalently, a finite Boolean combination of strict
(open) and non-strict (closed) polynomial or algebraic inequality conditions on `x`.

**Theorem 6.1 (P1 is typeable).** `P1.LAUNCH` (class `L`) is a finite search: from an admitted
inward crossing of the true orbit it returns, in finitely many exact steps, a certificate that the
next outward launch lies in the admitted set. It is typed by I5 and I6. So at least one open P-row
*is* closed by finite producers.

**Theorem 6.2 (obstruction for the equality rows).** No producer *of the P-support assembly* types
the three rows `P2.EQUALITY`, `P2.EXACT_STATE`, `P3.FLOOR_TAIL`: each sound finite producer in the
assembly returns a verdict from finitely many exact rational operations on the start `x` (an open
or closed inequality test), and none of the assembly's producers supplies the equality. Each row
asserts an equality of a limit-defined computable real to a prescribed value:

- `P2`: `v - v* = 0`, `v*` the limit-defined critical speed (a1, a5);
- `P2.EXACT_STATE`: the crossing state equals its limit; the state is known only by enclosure;
- `P3`: `rho_inf - d = 0`, `rho_inf = a_inf (1 - e_inf)` limit-defined (a8).

*Proof.* (i) An open condition does not force an equality: if a magnitude satisfies `|phi| < eps`
with `eps > 0`, then `phi = eps/2` satisfies the bound and is not zero (program
`an_open_gap_bound_does_not_force_the_gap_to_zero`). (ii) A positive-width enclosure holds two
distinct values, so an interval verdict is consistent with at least two values of the enclosed
quantity (program `a_positive_width_enclosure_holds_two_distinct_values`). (iii) The gap `Phi =
v - v*` is continuous (H16(f)) and non-constant: `v = 0` turns and `v = 3/sqrt(S)` fast-escapes
(H16(b)), while `v*` is strictly interior, so `Phi` takes both signs and `{Phi = 0}` is a
nonempty closed set with empty interior. A sound robust (interval / continuous-verdict) method
halts on a finite interval and returns a verdict from it; on the equality face the interval has
positive width and contains both a value with `Phi = 0` and a value with `Phi != 0`, so no verdict
is sound on both (this is the argument of [b4-p-parabolic-a8](b4-p-parabolic-a8-periapse-floor-and-sign.md)
section 7 for `rho_inf = d`, and of `c3-p2-s2-l6` Theorem R for "no robust verifier accepts P").
(iv) The general statement is [b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md):
on the computable section states, `Z_sec` is decidable iff a computable separation `phi > 0`
exists with `Delta != 0 => |Delta| >= phi`. Absent `phi`, membership is not decided by any
*robust* finite producer in the assembly. QED (scalar cores machine-checked; the continuity and
decidability steps are the cited leaves).

**Consequence, and its exact scope.** The assembly has no producer that supplies the equality, so
the equality rows can be typed only by importing the equality as an external *closed condition* —
precisely H16(f)'s graph `Sigma = {Delta = 0}` — together with a separation modulus `phi`, the open
obligation `E`. The two *proved* general statements behind this are the robust-verifier barrier
(no interval / continuous-verdict method accepts a P start: `c3-p2-s2-l6` Theorem R, `a8` section
8) and `b2`'s equivalence (`Z_sec` decidable iff a computable separation exists). The stronger
reading — that *no* finite producer whose verdict is a finite Boolean combination of open or
closed inequality conditions on the exact data types the rows — is equivalent to the equality set
`{v = v*}` not being semialgebraic, i.e. to the open transcendence question of `CORE-c3-p2`
section 4, and is **not** proved here; `b2`'s Theorem O shows the computability of `Delta` alone
does not decide the equality. So H16 is the external closed condition the assembly uses, and no
producer in the assembly replaces it; whether some other finite producer could is open. This
matches the ledger classes: `E` and `C` are exactly the equality obligations, `L` the finite one.

## 7. What is well-typed now, and what remains open

**Well-typed.** Every P-support interface has one canonical statement with exact hypotheses and
conclusions (sections 1 to 5), and the composition lemma (section 0) applies: the producer graph
is acyclic, its leaves are H16, the textbook facts, the exact rational checks, and the sibling
leaves. The single non-textbook external hypothesis for the P node proper is H16. The five P-rows
are typed as far as they can be: `P1.PAST` by the a2/a3 chain, `P1.LAUNCH` by I5/I6 for a finite
prefix, `P2.EQUALITY`/`P2.EXACT_STATE` by I9/I14 with the equality isolated, `P3.FLOOR_TAIL` by
I12/I13. Section 6 shows the last three cannot be typed by finite data.

**Named `sorry`s, now located in the producers (not new external hypotheses).** Read off the
current programs, not the round-2 headers.

- a2: one named step, the **completeness of the real numbers**; Banach's fixed point theorem, the
  mean value theorem and the intermediate value theorem are proved from it (the earlier
  three-sorry list is superseded).
- a3: seven named textbook steps (`the_picard_inclusion_on_a_box`,
  `the_interval_extension_width_bound`, `the_interval_value_contains_the_range`,
  `the_interval_newton_isolates_the_root`, `the_corrected_taylor_step_recursion`,
  `the_taylor_remainder_decays_with_order`, `the_exponential_domination`). The method hypothesis
  **H-width** is **removed** by a3 (it is false for the plain mean-value form).
- a4: `kepler_flow_variation_bounds` and `transport_estimate_with_B`; the segment step is proved.
- a7: `validated_enclosure_converges`; `boundary_equality_for_transcendental_images` (`H-bd`).
- a8: **no `sorry`**; proved-conditional on H1 to H5 (the P3a limits via a7, `H_avg` via its
  Lemma C), with the `G = 0`/`D = 0` sub-case out of scope.
- a9: **no `sorry`**; H_conv, H_R and H_prefix are proved from a7 and a2/a3.
- b2: three named steps (`the_open_searches_halt_exactly_off_sigma`,
  `the_crossing_states_are_uniformly_computable`,
  `v_star_is_lipschitz_in_d_with_a_computable_constant`); Post's theorem is **proved** there.
- c6: the BFM analytic clause (r75, proof unread); `J-FLOW` is **dropped** (not used).
- r105: the note-41/132/178/182 hand proofs; note 179's external theorems (quoted, not read).

**Open, and not closed here.**

- **P2 equality.** No rational start is shown to have a parabolic final escape, and none is shown
  not to. `Z_sec` is decidable iff a computable separation `phi` exists; no robust verifier
  accepts P. The generic case `{D != 0, S^2 <= C_F g}` and all later legs (GL) are open.
- **P3 clearance.** The floor on the whole tail including equality at the limiting periapse
  (`rho_inf = d`) is not finitely certifiable; the `G` sign rule and the corrected `R^(-3/2)`
  rate are the interface, not a proof of clearance.
- **Finite-prefix completeness.** `mu(z*) > 0` (section 3) and the crossing-time box `B0` (I4).
- **H16 itself.** Not proved here; it is the single external hypothesis, and section 6 shows no
  producer in the assembly replaces it (whether some other finite producer could is open).

No node closes. `strict_closed = false`.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py
uv run ruff check three_bodies/leaves/b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py
uv run ruff format --check three_bodies/leaves/b4-p-parabolic-a10-ledgers-and-h16-interface.chem.py
```

The first reports `ok (26 theorems; resting 13 on assumptions)`; the second lists no `sorry`. The
program checks exactly: the corrected `R^(-3/2)` rate and its threshold; that `R^(-2)` is strictly
stronger than `R^(-3/2)`; that the corrected threshold is larger than the old one; that the action
rate is stronger than the direction rate; the positivity of `eta = ecc_inf/2`; the sign of the
drift `G` and the two tail signs; the H16 clause inventory; the interface kinds and the
acyclicity of the retyped ledger; that the open producers are a7/a8/a9/b2; the five P-rows,
their open rows, the `L/E/C` partition, and that `P1.LAUNCH` is the only finitely-typeable open
row; and the three scalar cores of the obstruction. The analysis (the composition lemma, the
L1/L2/L3 typing, the a5/a7 typing, the later-crossing record, the obstruction's decidability step)
is hand-proved in sections 0 to 6 and is not machine-checked. No refinement of H16 is claimed, and
no new proof rule was added to chemlean.
