# b4-o-oscillatory-a2-invariant-rule: the finite rule set `N` (r3, r4), the checker
# soundness CS (r5), and the real-state trip induction (r6)

Lemma `b4-o-oscillatory-a2-invariant-rule`, group `o-oscillatory` (nodes O1, O2, O3), kind:
new-math (tractability 1 of 5). Covers the inventory residual IDs **o-oscillatory-r3** (finite `N` +
integer first-return `tau`), **o-oscillatory-r4** (existence of `N`), **o-oscillatory-r5** (CS,
checker soundness) and **o-oscillatory-r6** (real-state trip induction). Program:
`b4-o-oscillatory-a2-invariant-rule.chem.py`.

Status: **conditionally refuted, of the semialgebraic rule set `N` (the existence half, r3-r4), in
the generic case; reduced otherwise.** The lemma asks for a finite rational (semialgebraic) set `N`
through the prescribed rational `x0`, with `x0 in N` and `F(N) subset N`. **Theorem Z (new,
section 3)** shows that **no such semialgebraic `N` exists whenever the first-return orbit of `x0`
is Zariski-dense in the section** — the generic case, and exactly the case the previous pass on this
file calls "the new mathematics".

The refutation is **doubly conditional**, and the two conditions must be read with it:

* **(ZD)**, the section orbit's Zariski density. This is **open**, the section form of the
  `H0`-type statement the T3 core rests on, and it is **not known to hold for any rational start**
  (CORE-c4-t3 §3.3, §4.3). So Theorem Z refutes r3-r4 at a point whose existence is unproved; it is
  a conditional refutation, not a decision of the semialgebraic existence question at the
  prescribed `x0`.
* **J-zar**, the real-algebraic-geometry fact that a semialgebraic set has the dimension of its
  Zariski closure and that a full-dimensional one has an open cell. This is **quoted from
  Bochnak-Coste-Roy, not opened**; it is load-bearing for Theorem Z and would have to be read
  before the refutation is self-contained (section 8).

Under the literal reading of "finite" the refutation is **unconditional** (Theorem F, section 2),
but that reading is ruled out by the task's own "`N` is NOT required compact". Under the intended
semialgebraic reading, then, what is established in the generic case is: *if* `(ZD)` holds *and*
J-zar holds, no semialgebraic `N` exists. The honest status is therefore **conditional on `(ZD)`
AND on the quoted BCR fact**; "refuted" is shorthand for that and nothing stronger. The exact
residual is stated in section 4. Part (II) is as before: **Theorem C** proves the real-state trip
induction (r6); **Theorem CS** proves the checker soundness (r5) conditional on the
quantifier-elimination oracle `a6`, the validated-enclosure interface `a7`, and the ODE/Moore
substrate `Q1`-`Q4`. `strict_closed = false`. No rational start is decided; no node is closed.
All-`H` dependency is left to the separate H fleet (section 7).

This file supersedes the two earlier Sonnet leaves on r3-r6
([b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md) for r3, r4;
[b4-o-oscillatory-cycle-checker](b4-o-oscillatory-cycle-checker.md) for r5, r6) and its own
previous pass. The previous pass re-derived the interface end to end and added Theorems A, B.2, C,
D, E, but left the semialgebraic existence "open"; Theorem Z closes it at a Zariski-dense point,
conditional on `(ZD)` and J-zar. Their results are credited and kept.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../../LEAF_B.md), [CONTINUE.md](../../../CONTINUE.md), [leaves/README.md](README.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 (the residual index: r1-r5 = rational start, W2 level, W3 finite `N`, existence of `N`, CS; r6 = real-state induction) | **read.** Not trusted where stale. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read, whole.** The rule (N1)-(N5), Theorem 1, Propositions 2, 3, section 6 (`lambda = 3 mu/4`). |
| [t1-invariant-set-induction](t1-invariant-set-induction.md) | **read, whole.** The template, corrections D1-D4, the Zeno warning. |
| [b4-o-oscillatory-cycle-checker](b4-o-oscillatory-cycle-checker.md) | **read, whole.** Theorem I (trip induction), Theorem CS, Proposition O, Lemma S/C, the substrate Q1-Q4. |
| [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md) | **read, whole.** Theorem A (accumulation on `dE`), Theorem B (equivalence with a semialgebraic invariant set), Theorem C ((COV) = (HN2)+(HN3)). |
| [b4-o-oscillatory-b6-hn2-compact-certificate](b4-o-oscillatory-b6-hn2-compact-certificate.md) | **read, whole.** (HN2) refuted as posed; the phase-local replacement. Its result is not re-claimed here. |
| [b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md) | **read, whole.** `FOR`, Propositions 2.1 (INJ), 3.1 (FIN), 4.1 (MEAS), 5.1 (null), 5.2 (`N != empty`; the remark that the semialgebraic `N` is the strictly stronger form), 6.2 (exact self-similarity is parabolic), W1-W3. |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read, whole.** Theorem 1 (a rule set is null), §3 FIN/MEAS/INJ, Corollary 1.1/1.2, §6 (i)-(iii) (entry is not a finite test). The nullness is the load-bearing input of Theorem Z; **not reproved here**. |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read, whole.** (HN1)-(HN3), §7 (the codimension correction). |
| [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md) | **read, whole.** The binding `beta = 1/M - h^2/(2M^2)`, the sandwich `3/4 <= beta M <= 1`, the visit bounds. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md), [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md), [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md), [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read.** o1 Claim 1 / trichotomy; o2 time bounds; o6 peak law; o7 Lemma 1 (measure is blind), Lemma 2 (`Pi-2`). |
| [b4-o-oscillatory-arithmetic-decision](b4-o-oscillatory-arithmetic-decision.md) | **read, whole.** The `Pi-2` status of `x0 in O`, the no-measure-shortcut fact. |
| [c4-t3-s3-l4-stable-proof-implies-not-herman](c4-t3-s3-l4-stable-proof-implies-not-herman.md) | **read** (§1-§6 and the open joins). Its J-SA (`dim S = dim Zariski closure`), Theorem 4 (semialgebraic acceptance sets have codimension ≥ 2 at a Zariski-dense point), and open L-an. |
| [c4-t3-s2-l6-generic-rational-start-is-zariski-dense](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md), [CORE-c4-t3](CORE-c4-t3.md) | **read.** `V_x = W(x)`, `Z_V`, the `H0(M_c)` statement, "no rational start with a Zariski-dense orbit is known". |
| [b4-a-admission-tail-spin-boundary](b4-a-admission-tail-spin-boundary.md) | **read** (Theorem 7 / K4 and §4). |
| [a6-parametric-family-qe](a6-parametric-family-qe.md), [a7-section-propagation](a7-section-propagation.md) | **read (statement).** Used as interfaces, not proofs. |
| Bochnak-Coste-Roy, *Real Algebraic Geometry* (`dim S = dim` of the Zariski closure; a top-dimensional semialgebraic set has interior) | **quoted, not opened.** Used once (J-zar, Theorem Z). |
| Guardia-Martin-Paradela-Seara (GMPS), arXiv:2207.14351 | **statements read** (through c2-m1-a3 and cycle-invariance §6). **Proofs not read.** Section 5 only. |
| Chazy 1922, Sitnikov 1960, Alekseev 1968; Hartman, Moore, Lohner, Tucker; Archimedes `3 < pi < 22/7`, `sqrt2 < 3/2` | **quoted, NOT read.** Names and sanity checks only. Nothing rests on a page of any. |

Joins (no program checks them; program names in brackets):

* **J-zar.** For a semialgebraic set `S`, `dim S` equals the dimension of its Zariski closure; and a
  semialgebraic subset of the `D`-manifold `Sigma` of dimension `D`, whose Zariski closure has
  dimension `D`, contains an open `D`-cell of `Sigma` and has positive flux measure. Bochnak-Coste-
  Roy; **quoted, not opened.** (`a_semialgebraic_set_has_the_dimension_of_its_zariski_closure`.)
* **J-null.** r2-g8-o-rational-start-in-N Theorem 1: a rule set obeying (N1)-(N5) with `lambda > 1`
  and FIN, MEAS, INJ has flux measure zero. **Read there**, cited. FIN/MEAS/INJ are supplied for the
  first-return rule by b4-a Propositions 2.1, 3.1, 4.1. (`the_rule_set_has_flux_measure_zero`.)
* **J-period.** A finite invariant set of an injective self-map contains a periodic point
  (pigeonhole). Elementary. (`a_finite_rule_set_is_impossible`.)
* **J-flow.** Group law of the autonomous flow, and "a floored orbit on a bounded interval
  continues" (`only_a_collision_can_end_the_motion`). As t1 join 3; used in Theorem C step 1.
* **J-force.** The visit estimate `-2/R^2 <= R'' <= -1/(2R^2)` (H of o2) from `|W| <= C/R^4`.
* **J-pi.** The o2 rational constants `c1 = pi/4 >= 3/4`, `C0 <= (5/2) S1^(3/2)`.
* **J-cont, J-trans.** The peak `M` is continuous at a transversal turn; the first return to
  `Sigma` is transversal on the compact pieces used (implicit function theorem).
* **J-meas, J-fub.** Borel measurability and finite flux measure, the null-image fact.
* **J-pi2.** "`x0`'s orbit meets `N`" is `Pi-2` (o7 Lemma 2, r2-g8-o §6 (iii)).

A float run is used nowhere. All constants are rational.

## 1. The lemma, exactly

Fix rational masses `m_i > 0`, `G = 1`, a rational energy `E0 < 0`, a hit distance `d > 0`, a
section radius `S1 >= 1`, and an exact rational start `x0` of `what_is_left_is_open`. Let `X` be the
phase space with energy `E0` and centre of mass at rest. Because the angular momentum `L` is
conserved, the section is taken **at fixed `(E, L)`**: `Sigma = {R = S1, R' > 0} cap {E = E0, L =
L0}`, a `C^1` manifold of dimension `D` (`D = 4` in the planar case), carrying the flux measure `mu`
(section J-meas; r2-g8-o §2). Let `phi_t` be the flow, `G` the first-return map to `Sigma`, `D_G`
its domain, `E_esc = Sigma minus D_G` the escape set.

**Data of a rule** `Rl` (finite-cycle-rule §2, in the first-return form `FOR` of b4-a §1):
`x0`; rational `S1 >= 1`, `d > 0`, `lambda > 1`, `T0 > 0`; a set `N subset Sigma` defined by
**finitely many rational polynomial inequalities** (so semialgebraic), with `x0 in N`; and

* **(N1)** leg: every `y in N` has `sigma(y) > 0` with `R > S1` on `(0, sigma)`, `R = S1` at
  `sigma`, `R` of class `C^2` on `[0, sigma]`, and hypothesis H of o2; `M(y) = max R`;
* **(N2)** trip: `tau(y) >= sigma(y)`, the flow of `y` exists on `[0, tau(y)]`, every pair distance
  is `>= d` there, and `F(y) = phi_{tau(y)}(y) in N`, `tau` the **first** return;
* **(N3)** growth: `M(F y) >= lambda M(y)` on `N`;
* **(N4)** time bound: `tau(y) <= T0 M(y)^(3/2)` on `N`;
* **(N5)** entry: `x0 in N` (the case `t* = 0`).

The lemma is three parts: **(I)** construct such an `Rl` for the prescribed `x0` (r3, r4);
**(IIa)** prove CS — a finite certificate for (N1)-(N5) implies them for every real `y in N` (r5);
**(IIb)** prove the trip induction over all trips (r6).

Three corrections of the previous pass stand: **(K1)** `N` is not compact (Proposition 3 /
Theorem A); **(K2)** semialgebraic is strictly stronger than Borel — the GMPS horseshoe is a Cantor
set, not semialgebraic; **(K3)** `lambda = 3 mu/4 > 1` needs `mu > 4/3`. The task's two
simplifications are correct: **(S1)** `N` need not be compact, only closed inside the finite-peak
states; **(S2)** entry is free (`t* = 0`), a finite sign test in a radical tower.

## 2. Theorem F: the literal reading of "finite" is false

The task says "construct an explicit **finite** rational set `N`". Read literally — `N` a finite set
of points — the lemma is **false, unconditionally**:

**Theorem F.** There is no finite set `N` with `x0 in N`, `F(N) subset N` (`F` the first-return map,
hence injective), obeying (N3) with `lambda > 1`.

*Proof.* `F|_N` is an injective self-map of the finite set `N`, hence a bijection, hence every point
of `N` is periodic: `F^k(x0) = x0` for some `k >= 1` (J-period). Then `M(F^k x0) = M(x0) > 0`. But
(N3) iterated (Bernoulli) gives `M(F^k x0) >= M(x0) (1 + k (lambda - 1)) > M(x0)`
(program `geometric_growth_forbids_a_periodic_point`, `a_finite_rule_set_is_impossible`).
Contradiction. QED

*What the program checks.* `a_finite_rule_set_is_impossible` has the body
`geometric_growth_forbids_a_periodic_point() and sorry(...)`: chemlean checks that body, i.e. that
the arithmetic theorem holds and that the pigeonhole step is supplied, **not** that the two
implications above compose into Theorem F. That composition is the hand proof in this section. The
program records dependency structure; it does not machine-check Theorem F's logic.

The task's own phrase "`N` is NOT required compact" excludes this reading (a finite set is compact),
and (N1)-(N5) are universal statements over `N` meaningful only for an infinite `N`. So the literal
reading is not the intended one; it is recorded because it is the one reading under which the lemma
is decided outright. The intended reading is semialgebraic (§3), where the lemma is decided at the
generic point instead.

## 3. Theorem Z: no semialgebraic rule set carries a Zariski-dense orbit (conditional on `(ZD)` and J-zar)

This is the new content. It uses the nullness (J-null) *opposite* to the way the previous pass used
it: there, nullness was a negative fact about `N`; here, it is what forbids `N` large enough to
contain a Zariski-dense orbit.

Let `Lambda = {G^k x0 : k >= 0}` be the first-return orbit of `x0`, a countable subset of `Sigma`,
and let `Z(.)` denote the Zariski closure. Put

> **(ZD)** `Z(Lambda) = Z(Sigma)`, equivalently `dim Z(Lambda) = D = dim Sigma`: the return orbit is
> Zariski-dense in the section.

`(ZD)` says `x0` has **no real-algebraic invariant of the return map beyond the integrals** `(E, L)`
(and centre of mass). It is the section form of the T3 core's `V_{x0} = W(x0)` / `H0(M_c)`
(c4-t3-s2-l6, CORE-c4-t3 §2-3), and it is **not automatic and not impossible**: the section `Sigma`
already fixes `E` and `L`, so `Lambda` is not confined by a conserved quantity, and a generic return
orbit is Zariski-dense there. (A rule for the prescribed `x0` lies in the shell `(E, L) = (E0, L0)`:
the flow preserves `L`, and `F(N) subset N` with `x0 in N` keeps the orbit at `L0`, so taking
`Sigma` to be this section loses nothing.) Whether the prescribed `x0` satisfies `(ZD)` is open
(section 4).

**Theorem Z.** Assume `(ZD)`, and assume FIN, MEAS, INJ (supplied for the first-return rule by b4-a
Propositions 2.1, 3.1, 4.1). Then there is **no** semialgebraic `N subset Sigma` with `x0 in N` and
`G(N) subset N` obeying the rule (N1)-(N5). In particular r3-r4 are impossible at `x0`, so the
lemma's part (I) is false at `x0`.

*Proof.* Suppose `N` is such a rule set. Since `x0 in N` and `G(N) subset N`, the whole orbit lies in
`N`: `Lambda subset N`. Hence `Z(N) supseteq Z(Lambda) = Z(Sigma)`, and by J-zar
`dim N = dim Z(N) >= dim Z(Lambda) = D`. But `N subset Sigma`, so `dim N <= D`. Therefore
`dim N = D`. A semialgebraic subset of the `D`-manifold `Sigma` of dimension `D` contains an open
`D`-cell (J-zar), hence has positive flux measure: `mu(N) > 0`. On the other hand, `N` obeys (N1)-(N5)
with `lambda > 1` and FIN, MEAS, INJ, so by J-null `mu(N) = 0`. Contradiction. QED

(Program: `no_semialgebraic_rule_set_carries_a_zariski_dense_orbit`. Its body is the conjunction of
the two sorry-theorems `a_semialgebraic_set_has_the_dimension_of_its_zariski_closure` (J-zar) and
`the_rule_set_has_flux_measure_zero` (J-null); chemlean checks that conjunction, **not** the
implication "or Zariski-dense `=>` no semialgebraic `N`". The implication, and the dimension and
measure steps inside it, are the hand proof above. In particular the program does not machine-check
Theorem Z's logic.)

**Corollary Z.1 (the semialgebraic requirement is not a technicality).** Under `(ZD)`, the
strengthening "`N` is defined by finitely many rational polynomial inequalities" (K2) is not merely
"harder than Borel" (the previous pass's reading): it is **unsatisfiable**. So the GMPS Cantor set is
not an alternative route to the same object — at a Zariski-dense point a **non-semialgebraic** (or
non-definable) invariant set is the *only* kind there can be.

**Corollary Z.2 (CS is vacuous, and the QE oracle has nothing to decide, under `(ZD)`).** The
previous pass (Theorem B.2, Theorem CS) shows the universal step of CS needs a real quantifier-
elimination oracle `a6` and cannot be a finite pointwise or box-cover check. Theorem Z sharpens what
that means: the *semialgebraic certificate the oracle is applied to does not exist*. The certificate
class of CS is empty at `x0`, so `a6` is necessary *and* inapplicable there. This does not weaken CS;
it says CS and the existence of `N` cannot both be met through the semialgebraic class at `x0`.

## 4. The dichotomy and the exact residual (r3, r4)

Theorem Z and its contrapositive give a clean split:

**Dichotomy.** For the prescribed rational `x0`, exactly one holds:

1. **`(ZD)` holds.** Then r4 is impossible (Theorem Z): no semialgebraic rule set through `x0`
   exists, and the lemma's part (I) is false at `x0`. The O-certificate, if any, must be
   non-semialgebraic (§5).
2. **`(ZD)` fails.** Then `dim Z(Lambda) <= D - 1` and `Lambda` lies in a **proper** real-algebraic
   subset `V` of `Z(Sigma)` (an "orphan", in the T3 core's language). Only here can a semialgebraic
   `N` contain the orbit measure-wise (`dim N <= D - 1`, so `mu(N) = 0` is no longer forced to
   contradict J-zar); and r4 then further requires a `G`-invariant semialgebraic set in `V` with
   (N1)-(N5). This is the confined-case residual.

So the sole remaining r3-r4 obligation is the **H0-type statement**:

> **(ZD-or-orphan)** The prescribed `x0` either has a Zariski-dense section orbit — in which case
> r4 is impossible — or carries a real-algebraic return invariant beyond the integrals.

This is the section form of `H0(M_c)` of the T3 core, which the core lists as **open**, with "no
rational start with a Zariski-dense orbit is known" (CORE-c4-t3 §3.3, §4.3). Two consequences:

* The previous pass's residual "existence of a semialgebraic Markov partition (COV)" and "a rational
  point on the invariant set" (its §6) are **subsumed**: existence can hold only in case 2, and the
  rational point is the prescribed `x0` (entry, `t* = 0`, is free — S2).
* Case 2 is *not* the case that the previous pass hoped for. `(ZD)` failing means `x0` is a
  **special** start (it lies on an algebraic invariant), the kind the T3 core calls an orphan; the
  semialgebraic `N` in case 2 is then a thin semialgebraic subset of `V`. Whether such a start
  exists among the oscillatory starts is the same open arithmetic-dynamical question.

No claim is made that case 1 or case 2 holds for the prescribed `x0`; `(ZD)` is not known to hold
for a single rational start, so Theorem Z is a refutation at an **uninstantiated** hypothesis, not a
decision of r4. This is why the refutation is conditional on `(ZD)` (and on the quoted J-zar) and why
the leaf is not a proof of non-existence.

## 5. What this does to Strategy A (the certificate class)

Strategy A wants a finite semialgebraic rule `N`, checked once, with the universal step decided by a
real closed field (QE). Theorem Z says this is impossible at a Zariski-dense point. The alternatives,
and their status:

* **Non-semialgebraic invariant set (Cantor / horseshoe).** Realized over the reals by GMPS (§6 of
  the previous pass): a `G`-invariant Cantor set `N_real` with the peak ratio. It carries the orbit
  and does not contradict Theorem Z, because a Cantor set is not semialgebraic, so J-zar does not
  apply. But then the universal step of CS is **not** a sentence of the real closed field, and the
  `a6` QE oracle does not decide it: CS would have to be re-proved over a non-definable class.
* **Validated-enclosure itinerary.** One can certify a finite prefix by validated enclosures (a7),
  but "infinitely many returns with growth" is an all-time statement; a finite prefix does not give
  it (r2-g8-o §6 (iii): entry is a countable-quantifier condition, not a finite test). The previous
  pass's Theorem B.2 (no finite pointwise certificate) already forbade the pointwise collapse.
* **An exact renormalizing symmetry.** Blocked: an exact self-similarity forces `E = L = 0`
  (b4-a Prop 6.2), the parabolic node P, not the O-oscillatory node.

So at a Zariski-dense point the O-route has **no** certificate of the semialgebraic/definable class
the tree's T-leaves can check, and the only surviving object is a non-definable invariant set whose
soundness is not `a6`. This is a precise obstruction, not a gap in the formulation.

## 6. Theorem C (r6) and CS (r5): part (II), unchanged

**Theorem C (real-state trip induction).** Assume (FR), (N1)-(N5), with H and `S1 >= 1`. For the
orbit of `x0`: (1) it exists for all `t >= 0`, every pair distance `>= d`; (2) there are times
`s_0 < s_1 < ... -> infinity` with `R = S1`, so `D <= S1 + a`; (3) peaks `M_k >= S1 (1 + k (lambda
- 1)) -> infinity`, so `limsup R = infinity`; (4) `t_k <= t* + T0 sum_{j<k} M_j^(3/2)` and
`t_k - t* >= (s/2)(k^2 - k) - c k`, `s = (3/2) S1 (lambda - 1)`, `c = 5 S1^2`. *Proof.* Previous
pass / cycle-checker Theorem I: **safety** = (N2)+group law (J-flow); **growth** = (N3)+Bernoulli;
**covering of time** = the o2 lower bound excluding Zeno (J-pi); **returns** = o1 Claim 1. QED. This
discharges the `sorry` `the_trip_induction`; it uses only (N1)-(N5) and the joins, so it is
independent of Theorem Z.

**Theorem CS (checker soundness, r5).** Assume Q1-Q4 (ODE/Moore), the QE oracle `a6`, and the
validated-enclosure interface `a7`. If `Accept(Cert)` holds then (N1)-(N5) hold for every real `y in
N`, with entry free at the rational `x0` (S2). *Proof.* cycle-checker §6: (N1) from the trapped leg
and the event hypotheses `(E1),(E2)` with Q3; (N2) from the box chain and the clearance; (N3) from
the symbolic binding formula `3/4 <= beta M <= 1` and the enclosure of `F y`, the universal closure
decided by `a6` and the enclosure-to-truth step by `a7`; (N4) from o2's upper bound and QE; (N5) from
the rational `x0` sign test. Transcendence enters only through the binding formula and the boxes. So
CS is exactly "`a6` + `a7` + the ODE/Moore substrate". By Theorem Z, under `(ZD)` no such `Cert`
exists, so CS is vacuous there (Corollary Z.2).

**Proposition O (why the universal step is symbolic).** If `N` obeys (FR)+(N3), `lambda > 1`, then
`M` is unbounded on `N`, `N` is not compact, and no finite box cover carries a uniform peak bound.
So `Accept` must decide (N1)-(N4) symbolically (`a6`). Unchanged.

## 7. Interface to `H` (kept out)

The O route here is a thin invariant set at the parabolic boundary; `H` is a high-angular-momentum
one-energy-interval barrier, the **B** alternative, disjoint from the O basin. The only shared object
is the binding `beta` and the peak conversion `3/4 <= beta M <= 1`, H-independent. This leaf uses
nothing from `H1`-`H7`, `H771`-`H774`, or the `CORE-H-*` files. No dependency on `H` is claimed.

## 8. Status, checks, sorries

**Conditionally refuted** (of the semialgebraic rule set `N`, r3-r4, in the generic case, on
`(ZD)` and the quoted J-zar), **reduced** otherwise; part (II) as before. Shown by hand:

* **Theorem F** (the literal reading is false, unconditional; joins J-period).
* **Theorem Z** (no semialgebraic rule set carries a Zariski-dense return orbit; joins J-zar, J-null)
  and Corollaries Z.1, Z.2.
* **Dichotomy** and the residual `(ZD-or-orphan)` = the section form of `H0(M_c)`.
* **Theorem C** (r6, trip induction), **Theorem CS** (r5, conditional on `a6`, `a7`, Q1-Q4),
  **Proposition O**.

The program `b4-o-oscillatory-a2-invariant-rule.chem.py` checks the arithmetic (items 1-10 in its
docstring) in exact rational form. It does **not** check Theorems F or Z as implications: their
bodies are conjunctions of the component sorry-theorems (items 10 and the J-zar/J-null pair), i.e.
the dependency structure; the implications are hand proofs in sections 2 and 3. `uv run chemlean`
prints the `@main` line

    peaks grow: M_k >= M_0 (1 + k (lam - 1)); times: t_k >= (s/2)(k^2-k) - c k -> infinity;
    no finite bound on N; n v <= C; mu > 4/3 => lam > 1; T0 >= 3/2; finite N impossible;
    semialgebraic N impossible at a Zariski-dense point: ok

then `not finished (18 theorems; resting 7 on sorry, 12 on assumptions)`. `--sorries` lists exactly
the five open sites: `a_finite_rule_set_is_impossible` (J-period), and, via Theorem Z,
`a_semialgebraic_set_has_the_dimension_of_its_zariski_closure` (J-zar, quoted) and
`the_rule_set_has_flux_measure_zero` (J-null, cited), plus
`the_prescribed_orbit_is_confined_to_a_proper_algebraic_subset` (the residual `(ZD)`, open) and
`the_checker_is_sound_symbolically` (CS). `ruff check` and `ruff format --check` pass.
`general_theorem.chem.py` is not touched, so its `--sorries` list is unchanged and was not run (full
checks belong to the final judge).

**Not shown (open).** (1) `(ZD)` for the prescribed `x0` (the `H0`-type residual); (2) the confined
case (2) of the dichotomy; (3) the QE oracle `a6` and the enclosure convergence `a7`; (4) CS over a
non-definable class, if the certificate is not semialgebraic. Under the strict rule ("no `sorry`, no
read-only join, no open reduction"), this leaf does **not** close node O: it conditionally refutes
the semialgebraic route at the generic point (on `(ZD)`, which is uninstantiated, and the quoted
J-zar), reduces r3-r4 to `H0`, and leaves CS conditional.
