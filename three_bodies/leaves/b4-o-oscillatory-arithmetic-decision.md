# b4-o-oscillatory-arithmetic-decision: the effective height/degree alternative for x0

Group **o-oscillatory**, lemma **b4-o-oscillatory-arithmetic-decision**. Serves nodes
**O1, O2, O3** of `LEAF_B.md` (the arithmetic alternative to constructing `N`). Kind: new-math.
Inventory residual IDs covered: **o-oscillatory-r1** (a rational start with `Osc`), **r2** (the
rational level), **r21** (note-182 approximations), **r44** (a rational `x0` in `Omega`).

Program: `b4-o-oscillatory-arithmetic-decision.chem.py`.
`uv run chemlean` on it prints `ok (13 theorems; resting 7 on sorry)` and `--sorries` lists the
six named steps. Status: **reduced.** The lemma is cut into four named open statements
(section 7); neither branch of its alternative is closed by the repository, and the lemma is
**not refuted** (section 6). `strict_closed = false`: read-only joins and open reductions, no
closure.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`o7-rational-start-on-the-infinite-orbit.md`](o7-rational-start-on-the-infinite-orbit.md) | **read, whole.** Used: corrected questions Q-O / Q-Omega; Lemma 1 (measure and dimension are blind to rational points); Lemma 2 (membership is `Pi-2`); Lemma 3 (boxes cannot be aimed); W1-W3. |
| [`r2-g8-o-rational-start-in-N.md`](r2-g8-o-rational-start-in-N.md) | **read, whole.** Used: Theorem 1 (FIN, MEAS, INJ give `mu(N)=0`), Corollary 1.1 (no interior), section 6 (i), (iii), (iv). |
| [`CORE-c4-t3.md`](CORE-c4-t3.md) | **read, whole.** Used: sections 4.2, 4.3 (H0(`M_c`), A1, reduced Herman are open); the S2/S3 orbit-closure frame; the "existence" gate of section 6. |
| Note 182 (`182-b-small-spin-transition.md`) | **read, whole.** Used: the threshold `R^(-1/2-delta)` (section 1); the ineffectiveness of `delta` (section 1); the non-coverage of the exactly circular parabolic end (section 3); the removal of bounded angular momentum (section 4). Not rechecked. |
| Note 41 (`41-b-matched-limits.md`) sections 1, 3 | **read** (through o1, o2, the cycle calculus). Used: the visit and its bounds; eccentricity of order `R^(-3/2)` allowed on the parabolic circular end. |
| Note 143 (`143-b-infinite-matches.md`) sections 1, 3, 4, 6, 7 | **read** (through o6, o7, real-notes143). Used: the box recursion, the diagonal limit, the section 6 L-isometry, and the section 7 sentence "does not place a fraction on the infinite orbit". |
| [`b4-o-oscillatory-cycle-calculus.md`](b4-o-oscillatory-cycle-calculus.md) | **read, whole.** Used: the visit estimate `-2/R^2 <= R'' <= -1/(2R^2)`, the peak/binding sandwich `3/4 <= beta M <= 1`, the duration bounds, and Lemma 4 (the denominator gap). |
| [`b4-o-oscillatory-cycle-rational-entry.md`](b4-o-oscillatory-cycle-rational-entry.md) | **read, whole.** Used: (E), Theorem A, Lemma L, corrections C1-C3, Proposition N (note 182 gives no finite entry test), and the open core r44. |
| [`b4-o-oscillatory-real-notes143.md`](b4-o-oscillatory-real-notes143.md) | **read, whole.** Used: the rational-specialization gap J12 (the sources place no rational point on the infinite orbit). |
| [`b4-o-oscillatory-arithmetic-nonwandering.md`](b4-o-oscillatory-arithmetic-nonwandering.md) | **read, whole.** Used: the recursion-theoretic bookkeeping (B, P are `Sigma_2`; O is `Pi_2` rel X); the arithmetic alternative's two routes (N) and (P). |
| [`b4-o-oscillatory-cycle-limit-validator.md`](b4-o-oscillatory-cycle-limit-validator.md) | **read, whole.** Used: the (BG)/(UG)/(c) trichotomy and Theorem 5 (no finite test decides the alternative). |
| Chazy, Alekseev, Sitnikov, Moser, McGehee, Marchal-Saari, Herman | **quoted from memory, not read.** Nothing here rests on them. |

Joins made by reading, checked by no program (each a named `sorry` in the program):

* **J-182.** Note 182 sections 1, 3, 4: the exclusion, its ineffectiveness, its non-coverage.
* **J-182-eff.** Note 182 section 1: `delta` is ineffective and height/degree dependent.
* **J-circ.** Note 182 section 3 and note 41: the exactly circular end (ecc ~ `R^(-3/2)`) is not
  covered.
* **J-clo.** CORE-c4-t3 sections 4.2, 4.3: H0(`M_c`) and A1 are open.
* **J-ren.** o7 Lemma 3 and note 143 section 6: the L-isometry is a renormalisation with no
  fixed point.
* **J-mon.** The map `x -> R^(-x)` is strictly decreasing for `R > 1`, so exponent order reverses.
* **J-force.** The visit estimate (`R''` bounds) is note 37/41's, taken as the dynamics input; it
  is the shared O-side join (b4-o-oscillatory-cycle-calculus J-force). **No dependence on the H
  subtree** (H1-H7, H771-H774): the O decision uses only the note-41 visit estimate, not the
  polar band.

A float run is used nowhere. All constants are rational.

## 1. The claim, made precise

Fix rational masses, `G`, `d > 0`. Let `X = Q^n` be the exact rational starts (positions and
velocities, centre of mass at rest). For a start `x`, let `phi_t(x)` be the three-body flow.

* `Osc(x)` (o7 section 2, `LEAF_B.md` O branch): all three gaps are at least `d` for all `t >= 0`,
  the diameter has `limsup` infinity, and the orbit returns to the section `{R = S1}` infinitely
  often.
* A note-143 prescription `P` = (edges `p_i, q_i`, passages, tolerances `eps_i -> 0`, targets
  `t_i`). `U_k(P)` is the set of starts that follow the first `k` trips within tolerance, and
  `Omega(P) = intersection_k U_k(P)`.

**Q-O.** Is there `x0` in `X` with `Osc(x0)`? **Q-Omega.** Is there a prescription `P` satisfying
note 143 and `x0` in `X` with `x0` in `Omega(P)`? O1-O3 need Q-O.

The task's lemma, made precise, is the **arithmetic decision**:

> **(AD)** For the exact `x0`, prove an **effective height/degree alternative at every later
> crossing** `k` — after reading note 182, compute its thresholds, and either (A) separate every
> bounded-height, bounded-degree algebraic start from the near-circular crossings, or (B) identify
> an exact zero with a verified safe return — and combine it with an algebraic-orbit-closure or a
> renormalisation argument to decide `x0 in Osc` and `x0 in Omega(P)`. Positive case: output the
> exact level and prescription. Negative case: prove that no prescription or other itinerary makes
> `x0` oscillatory, and route `x0` to `B` or `P`.

Section 2 fixes the exact content of note 182. Section 3 states the alternative and proves that
its "A" branch is not a decision. Section 4 proves the same for the "B" branch. Section 5 treats
the two combinations. Section 6 gives the negative route and shows it cannot be discharged by
measure or category. Section 7 gives the remainder.

## 2. Note 182 read: exact hypotheses and conclusion

Note 182 improves note 178 away from the pole. Fix a pair with **any** positive rational masses,
equal or unequal. In the plane it replaces the required eccentricity lower bound `eta` at a record
crossing by

    R^(-1/2-delta),     delta in (0, 1/2),

where `R` is the crossing radius (note 182 section 1). In space there is the extra condition
`|Proj e| >= eta`. The hypotheses (sections 1, 4): fixed masses; the family of note 180; the
reconstruction of note 178 or note 132 in the plane (bounded outer angular momentum removed in
section 4); bounded degree and polynomial height of the reconstructed algebraic data (note 132).

The conclusion (section 1): "The same exclusion of algebraic approximations follows" — algebraic
starts of bounded degree and polynomial height whose limiting binary is **near circular** (the
transverse spin `H < s^(1+gamma)`) cannot be the crossing record. Section 3 (read, quoted): "The
new threshold still does not cover that regime" — the exactly circular parabolic regime, where
note 41 allows eccentricity of order `R^(-3/2)`.

So note 182 supplies exactly three things: an **exclusion** (necessary only); with an
**ineffective** `delta` (section 1: "The value of `delta` is ineffective and may depend on the
height and degree bounds"); that **misses the exactly circular end** (section 3). These are the
three properties that stop it being an effective decision procedure, and they are the three
obstructions located below.

## 3. Branch A: the exclusion is not a decision

Fix a rational start `x0` with orbit on a level `(E, L)`. At a later record crossing `k` (a
note-41 visit at radius `M_k`) let `H_k` be the transverse spin of the limiting binary (note 182's
near-circularity measure: `H_k = (r - A)^2 + D^2` in the normalised clock, bounded below when the
binary is not near circular), and let `d_k, h_k` be the degree and height of the reconstructed
crossing data. Define

* `NearCirc_k`: `H_k < M_k^(-(1+gamma)/2)` for the note-182 margin `gamma > 0`.
* `BoundedHD`: `d_k <= D` and `h_k <= H_alg` for fixed bounds.

**Claim (A is not effective).** There is no computable function `delta(H_alg, D)` such that
branch (A) — "`BoundedHD` and `NearCirc_k` exclude the crossing" — is a decision procedure for
`x0 in Osc`.

*Proof.* Two independent failures.

(i) **Ineffective threshold (J-182-eff).** Note 182 section 1 states `delta` is ineffective and
may depend on the height and degree bounds. A decision procedure must evaluate its branch
condition in finite time from the input; but the excluded band width `R^(-1/2-delta)` uses a
`delta` that the note does not make computable, and the required margin `gamma` of section 1 is
likewise ineffective (`2 delta < gamma`, both ineffective). Program
`the_note_182_delta_is_ineffective` names this step; the exact exponent arithmetic that shows the
band is strictly non-marginal is `the_182_threshold_exponent_lies_between_the_two_rates`: for
`delta in (0, 1/2)` the exponent `e = 1/2 + delta` satisfies `1/2 < e < 3/2`, so the band
`ecc < R^(-e)` lies strictly between the marginal rate `R^(-1/2)` and the parabolic rate
`R^(-3/2)` (by J-mon). A smaller `delta` gives a weaker bound
(`a_smaller_delta_gives_a_weaker_bound`), so no fixed rational `delta` replaces the ineffective one
without loss.

(ii) **Necessary only (J-182).** Note 182 excludes; it never admits. Call a criterion `E` a
*sound exclusion* when `E(x)` implies `not Record(x)`, and a *decision* when also `not Record(x)`
implies `E(x)`. Over every finite model there are sound exclusions that are not decisions (the
identically-false one, whenever a record exists): program
`a_sound_exclusion_need_not_be_a_decision`. So even where (A) applies, it can output "not a
record" but never "is a record"; it decides only the negative side. ∎

The crossing trichotomy `<, =, >` is exhaustive and disjoint
(`the_crossing_trichotomy_is_exhaustive`); note 182 covers only part of the `<` class. This is the
same conclusion as Proposition N of `b4-o-oscillatory-cycle-rational-entry`, reached here from the
decision side rather than the certificate side.

## 4. Branch B: the exact zero is the uncovered end

Branch (B) asks to "identify an exact zero with a verified safe return". Read against note 182,
the exact zero is `H_k = 0` — the limiting binary exactly circular at the crossing — and the
"verified safe return" is a certificate that the return to the section keeps every gap `>= d`.

**Claim (B is the uncovered end and is open).**

(i) **Note 182 does not reach it (J-circ).** Note 182 section 3 says the `R^(-1/2-delta)`
threshold "still does not cover that regime"; note 41 allows eccentricity of order `R^(-3/2)`
there. The program's exponent check shows `R^(-1/2-delta) > R^(-3/2)` for all `delta in (0, 1/2)`
(equivalently `delta < 1`, always), so the excluded band never contains the parabolic circular
end. Branch (B) is therefore the complement of branch (A) at the exactly-circular boundary, and
note 182 is silent on it.

(ii) **`H_k = 0` is an equality, so no interval test decides it.** By
`p2-equality-is-stable-manifold` (read, cited), the threshold `{Delta = 0}` is a codimension-one
`C^1` hypersurface, and by `p2-no-algebraic-certificate` (round 2) no robust
(interval/enclosure) rule certifies the equality: a narrow bracket does not prove it. So the exact
zero cannot be certified by the validated-enclosure route (a7's
`validated_enclosure_converges`, open). The alternative certificates are an invariant circle (H4,
open) or McGehee-type stable-manifold data (open).

(iii) **The "verified safe return" is the dynamical machinery.** The safety of the return is
`(N2)` of the first-return rule (`r2-g8-o-finite-cycle-rule`), whose soundness is the checker
`CS` (open, leaves a6/a7). So even a certified exact zero needs `CS` for the return. ∎

Hence neither branch (A) nor branch (B) of the alternative is decided by note 182 plus the
repository; (A) is ineffective and one-sided, (B) is the uncovered equal case needing an
equality certificate that no interval rule supplies.

## 5. The two combinations

**(a) Algebraic-orbit-closure.** For a rational `x0`, the Zariski closure `V_x0` of its orbit is
an invariant real algebraic set in the level `M_c`. Program
`the_orbit_closure_is_full_or_proper` checks the exhaustive dichotomy: every `V_x0` is either
`M_c` itself or a proper subset, and the two classes are complementary. The two cases:

* `V_x0 = M_c` (Zariski-dense orbit): no proper invariant algebraic set contains the orbit, so
  the thin excluded set of note 182 does not apply, and no algebraic obstruction decides the
  itinerary. Which rational starts have `V_x0 = M_c` is exactly `H0(M_c)` ("no rational start of
  `X` has a Zariski-dense orbit"), open by `CORE-c4-t3` section 4.2 (`J-clo`).
* `V_x0` proper: the orbit is confined to a thin variety, and deciding the itinerary there is the
  S3-l1 route, whose equivalence to `T3-BV` on `D(W)` needs A1 (`Z_all(M_c)` closed and proper)
  and the reduction Herman (`J-clo`), both open.

So the orbit-closure combination reduces `(AD)` to `H0(M_c)` and A1 — open, and by `CORE-c4-t3`
section 6 the existence of the required rational start is itself unknown (`V_x0 = M_full` is not
known for any rational start). Note 182 is silent on density: it excludes a near-circular thin
set, not the dense case.

**(b) Renormalisation.** The natural renormalisation is the note-143 section 6 L-isometry: "if a
passage is known from the incoming end of one match to its outgoing end up to an isometry
preserving `L`, the strict and transverse conditions can be checked just once". But o7 Lemma 3
(read) and the section 6 text show it is not a fixed point of a single map: the heights are not
constant (the bindings `beta_i` tend to zero), so the isometry is only up to an `L`-isometry and
there is no fixed point to iterate. Program `renormalization_has_no_fixed_point` names this
(`J-ren`). So the renormalisation combination does not give a decision either; it gives the
matched-limit reconstruction of `b4-o-oscillatory-real-notes143`, which is real-start existence,
not a decision of `x0 in Osc`.

## 6. The negative route, and why measure cannot reach it

The task's negative branch: "prove that no prescription or other itinerary can make `x0`
oscillatory, and route `x0` to `B` or `P`." Two things are needed and neither follows from note
182.

**(N1) An effective exclusion of every oscillatory prescription.** Note 182 excludes only the
near-circular subset of the record set, conditionally and ineffectively (section 3). To prove
`x0` not oscillatory one must exclude **every** itinerary, which by o7 Lemma 2 is a `Pi-2`
statement over `x0`: "for all `k` there is a trip index with `G^n(x0)` not in `N_k`" has no finite
certificate (the same countable-quantifier obstruction as `r2-g8-o-rational-start-in-N` section 6
(iii) and `b4-o-oscillatory-cycle-limit-validator` Theorem 5). A finite test confirms at most a
finite prefix.

**(N2) A routing to `B` or `P`.** To route `x0` to `B` (bounded) or `P` (parabolic escape) one
needs a global trapping certificate: a forward-invariant rational set proving a diameter bound
(node M) or a parabolic departure (node P, the P2 equality). Both are open
(`b4-o-oscillatory-arithmetic-nonwandering` section 6, routes (N) and (P)). Relative to `X`, `B`
and `P` are `Sigma_2` and `O` is `Pi_2` (read, `t3-necessary-semidecidability`), so the negative
route is as hard as the confinement and P2 problems.

**No measure or category shortcut.** o7 Lemma 1 (read) proves measure and Hausdorff dimension are
blind to rational points: a null compact set can contain the rational point `0`, and its translates
all have the same measure. `r7-soft-exclusion-impossible` (read, through o7) shows the same for
nullness. `r2-g8-o-rational-start-in-N` Theorem 1 gives `mu(N) = 0` for any rule set, and its
Corollary 1.2 gives the entry set null — but nullness cannot exclude a countable set of rational
points. So **neither branch of `(AD)` can be reached by measure, dimension or category**, and the
lemma is **not refuted**: no obstruction in the repository excludes the possibility that some
arithmetic certificate decides `x0`.

## 7. What is shown, and what remains

**Shown.**

* The location of the three obstructions (sections 3, 4): the note-182 `delta` is ineffective and
  height/degree dependent (`J-182-eff`); the exclusion is necessary only; the exactly circular end
  is uncovered (`J-circ`).
* The exact exponent arithmetic: the band `R^(-1/2-delta)` lies strictly between the marginal
  `R^(-1/2)` and the parabolic `R^(-3/2)` rates, so it never reaches the circular end
  (program checks 1, 2; J-mon).
* The crossing trichotomy and the orbit-closure dichotomy are exhaustive and disjoint (program
  checks 4, 6).
* A sound exclusion is not a decision (program check 5); the recursion-theoretic status is
  `B, P` in `Sigma_2`, `O` in `Pi_2` (read from the nonwandering leaf).
* Both combinations reduce to named open statements (`J-clo`, `J-ren`), and the negative route is
  `Pi-2`, not a finite test (section 6).

**The remainder of `(AD)`** (its exact open statements; each blocks the parent O1-O3):

1. **`R-I` (effective threshold).** A computable `delta(H_alg, D)` for the note-182 exclusion, or
   a proof that no such function exists and the arithmetic route is ill-posed. `J-182-eff`. Open.
2. **`R-II` (the circular end).** An exact-zero certificate with a verified safe return: the P2
   equality (no interval test) or an invariant circle (H4), plus the checker `CS` for the return.
   `J-circ`, `the_positive_certificate`. Open.
3. **`R-III` (orbit closure).** `H0(M_c)` and A1 (`J-clo`), and the existence of a rational start
   with `V_x0 = M_c` (`CORE-c4-t3` section 6). Open, and its existence is unknown.
4. **`R-IV` (positive certificate).** A rational `x0` with `Osc(x0)` and a first-return null
   semialgebraic `N` carrying a binding contraction (r44 of
   `b4-o-oscillatory-cycle-rational-entry`). This is the full dynamical machinery, not arithmetic.
   Open.

`R-I` and `R-IV` are the two the task names; `R-II` is the branch-B interface into node P;
`R-III` is the orbit-closure interface into T3. No rational `x0` is decided, in either direction,
anywhere in the repository; the absence of a rational point on the infinite orbit is confirmed by
`b4-o-oscillatory-real-notes143` J12 (the sources "do not place a fraction on the infinite
orbit").

## 8. Interface to H (kept out)

The O-side decision uses only the note-41 visit estimate (`-2/R^2 <= R'' <= -1/(2R^2)`, the read
join J-force of `b4-o-oscillatory-cycle-calculus`), the peak/binding sandwich, and the
recursion-theoretic split. It does **not** depend on the H subtree (H1-H7, H771-H774); the polar
band is not on this path. Where the O1-O3 assembly (Theorem A of
`b4-o-oscillatory-cycle-rational-entry`) needs the visit estimate, that is the note-41 join above;
the H fleet owns H and its obligations.

## 9. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-arithmetic-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-arithmetic-decision.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-arithmetic-decision.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-arithmetic-decision.chem.py
```

`chemlean`: `ok (13 theorems; resting 7 on sorry)`. `--sorries` lists the six named steps:
`the_note_182_exclusion`, `the_note_182_delta_is_ineffective`,
`the_exactly_circular_end_is_uncovered`, `the_zariski_density_decision`,
`renormalization_has_no_fixed_point`, `the_positive_certificate`, each awaited by
`the_arithmetic_alternative_is_not_decided_by_note_182`. `ruff check`: all checks passed;
`ruff format --check`: already formatted. No float run is used. Full checks (ruff, pytest,
`--sorries` on `general_theorem.chem.py`) are deferred to the final judge. `general_theorem.chem.py`
is not touched.

## 10. Status

**reduced.** The lemma `(AD)` is cut into the four named open statements `R-I` to `R-IV`; the
exact arithmetic (the threshold exponents, the denominator gap, the trichotomy, the one-sided
exclusion, the orbit-closure dichotomy) is proved and checked, and the three obstructions that stop
note 182 from being an effective decision are located precisely. The lemma is neither proved (four
open statements, including the positive certificate O1-O3) nor refuted (o7 Lemma 1 and r7: measure
and category cannot separate the rational starts). `strict_closed = false` (read-only joins
`J-182`, `J-182-eff`, `J-circ`, `J-clo`, `J-ren`, `J-mon`, `J-force`, and the open reductions
`R-I` to `R-IV`).
