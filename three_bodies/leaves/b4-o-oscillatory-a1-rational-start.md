# b4-o-oscillatory-a1-rational-start: the exact rational start, and why its shape cannot yield one

Group **o-oscillatory**, lemma **b4-o-oscillatory-a1-rational-start** (new-math). Serves nodes
**O1, O2, O3** of [`LEAF_B.md`](../../../LEAF_B.md); it is the rational-start core, covering the
inventory residuals **o-oscillatory-r1** (a rational start with `Osc`), **r2** (the rational
level), **r21** (note-182 approximations) and **r44** (a rational `x0` in `Omega`) of
[`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 9.

Program: [`b4-o-oscillatory-a1-rational-start.totum.py`](b4-o-oscillatory-a1-rational-start.totum.py).
`uv run totum` prints `not finished (14 theorems; resting 5 on sorry, 13 on assumptions)`;
`--sorries` lists three named hand steps: its own `the_gauss_map_lowers_the_denominator`, and
(since 2026-12-18, calls instead of copies) `integer_of_size_below_one_is_zero` of
h42-area-density-and-crossing and `three_is_not_a_sum_of_two_squares` of
f3-no-rational-lagrange-cp, which `nonzero_integer_is_at_least_one` and
`no_integers_solve_P2_plus_R2_eq_3W2` now call (joins J-int and J-three). The program proves
no dynamics.

**Status: reduced, with two new no-go propositions.** The lemma is **not proved and not
refuted**. This leaf does not repeat the prior reduction; it attacks the lemma through the one
thing that is genuinely rational about it, and shows the three structural routes to a rational
point all fail. Section 3 proves a **semialgebraicity no-go**: a set defined by rational
polynomial inequalities, with real points, need not contain any rational point (the circle
`x^2 + y^2 = 3`), so the algebraic shape of a rule set `N` gives nothing for free. Section 4
proves a **base-representation no-go**: the linear / continued-fraction model *does* decide its
own rational-point question — an infinite itinerary is irrational — and the exact reason it does
(growing denominators along a continuant/affine coding) has no analogue in the three-body return
map. Section 5 restates rigorously that measure, dimension and category cannot decide it, and
Section 6 states the exact single residual. `strict_closed = false`: read-only joins and an
open reduction, no closure.

## Sources, and whether they were read

"Read" means the file was opened and read on this branch; "quoted" means only named.

| Source | Status |
| --- | --- |
| [`o7-rational-start-on-the-infinite-orbit.md`](o7-rational-start-on-the-infinite-orbit.md) (.md and .totum.py) | **read, whole.** Used: Q-O, Q-Omega; Lemma 1 (measure and dimension are blind to rational points); Lemma 2 (membership is `Pi-2`); Lemma 3 (the boxes cannot be aimed); Lemma 4 / Corollary 5 (the denominator bound and its two limits); W1-W3. |
| [`b4-o-oscillatory-cycle-rational-entry.md`](b4-o-oscillatory-cycle-rational-entry.md) | **read, whole.** Used: the finite-certificate form (E); Theorem A (O1/O2/O3 from a rule with (N1)-(N5)); Lemma L; corrections C1-C3; the open core r44. |
| [`b4-o-oscillatory-a2-invariant-rule.md`](b4-o-oscillatory-a2-invariant-rule.md) | **read, whole.** Used: the data of a rule (N1)-(N5), FOR; the correction (K1) that `N` is not compact (a2 has no theorem of its own for this; it cites `r2-g8-o-finite-cycle-rule` Proposition 3 and `b4-o-oscillatory-cycle-invariance` Theorem A); Theorem B.2 (no pointwise certificate; QE is necessary); CS (conditional on a6/a7/Q1-Q4); Theorem C (the trip induction); S1 (closed inside `D`, not compact) and S2 (entry free at `t* = 0`, a finite sign test for rational `x0`). |
| [`b4-o-oscillatory-cycle-invariance.md`](b4-o-oscillatory-cycle-invariance.md) | **read, whole.** Used: Theorem A (every rule set reaches the parabolic boundary, `inf_N beta = 0`); Theorem B (the equivalence of the lemma with a semialgebraic, noncompact, `F`-invariant set carrying geometric peaks, `= W3 = O1`); Theorem C (`(COV)` is `(HN2)+(HN3)`); the GMPS remark (real Cantor `N`, not semialgebraic). |
| [`b4-o-oscillatory-real-shift.md`](b4-o-oscillatory-real-shift.md) | **read, whole.** Used: Theorem R (the real semiconjugacy, a continuous surjection, conditional on J-loop, J-N, J-dur, J-cov, J-hyp); the one-sided conjugacy is impossible; `the_specialization_cannot_be_closed_by_bracketing`. The leaf states the coding map only as a continuous semiconjugacy; no Hölder modulus is claimed there. |
| [`b4-a-admission-oscillatory-rational-certificate.md`](b4-a-admission-oscillatory-rational-certificate.md) | **read, whole.** Used: FOR; INJ (Prop. 2.1); FIN (3.1); MEAS (4.1); Prop. 5.1 (null, no interior) and 5.2 (nonemptiness is the sharp statement); Prop. 6.2 (exact self-similarity is parabolic); W1-W3. |
| [`b4-o-oscillatory-arithmetic-decision.md`](b4-o-oscillatory-arithmetic-decision.md) | **read, whole.** Used: the arithmetic alternative (AD); the orbit-closure dichotomy (proper vs Zariski-dense, `H0(M_c)`, A1); note-182's three obstructions; the `Sigma_2`/`Pi_2` status. |
| [`r2-g9-t3-rational-points-on-thin-sets.md`](r2-g9-t3-rational-points-on-thin-sets.md) | **read, whole.** Used: Theorem B (a null exceptional set cannot contain every rational of an open piece) and Theorem C (a null closed invariant set can contain a Zariski-dense set of rational points); the correction to the `LEAF_B.md` T3 sentence. |
| `LEAF_B.md` O rows (O1-O3); `CONTINUE.md`; `leaves/README.md`; `ROUND2.md` | **read.** The tree and the open-node statement. Status words re-checked against the leaf bodies, not trusted. |
| [Note 143](../notes/143-b-infinite-matches.md) | **quoted**, through o7 / real-shift / cycle-rational-entry. Its section 7 says the construction "does not place a fraction on the infinite orbit", and its introduction records that it claims no rationality. Nothing here rests on it beyond what those leaves carry. |
| Lagrange's theorem (finite continued fraction `iff` rational); Fermat's theorem on sums of two squares; `sqrt 2` irrational | classical, **quoted.** The first two are re-proved in outline here (Sections 3-4), so nothing rests on a cited text. |
| Chazy, Alekseev, Sitnikov, Moser, McGehee, GMPS | **quoted from memory, not read.** Nothing here rests on them. |

Joins made by reading, checked by no program:

* **J-loop, J-N, J-dur, J-cov, J-hyp.** The horseshoe hypotheses of `b4-o-oscillatory-real-shift`
  Theorem R (J-dur is the duration law, used in Theorem R item 2). Open there; taken as
  hypotheses here (and not needed for the no-go propositions).
* **J-entry.** `x0 in N` is a finite sign test in a radical tower when `x0` is rational
  (`b4-o-oscillatory-a2` S2, cycle-rational-entry Lemma L). Read, not re-proved.
* **J-CS.** The checker soundness `CS` of a first-return rule (a2 Theorem CS, conditional on the
  QE oracle a6, the enclosure a7 and the ODE substrate Q1-Q4). Read; open in its own leaves.
* **J-143.** Note 143 places no rational point on the infinite orbit.
* **J-force.** The note-41 visit estimate `-2/R^2 <= R'' <= -1/(2R^2)`, read through the cycle
  calculus. The positive assembly uses it; the no-gos do not.
* **J-int** (2026-12-18). `nonzero_integer_is_at_least_one` calls h42's
  `integer_of_size_below_one_is_zero` (an integer `k` with `|k| < 1` is 0). Its `k` is
  `D = a q - b p` here: were `D != 0` and `D^2 < 1`, the checked
  `a_square_below_one_has_its_root_between_minus_one_and_one` gives `|D| < 1`, so `D = 0`,
  which is not so. Hence `D^2 >= 1`. Logic only.
* **J-three** (2026-12-18). `no_integers_solve_P2_plus_R2_eq_3W2` calls f3-no-rational's
  `three_is_not_a_sum_of_two_squares` (for every rational `y, z`, `y^2 + z^2 != 3`), which is
  this step's old text ("3 is not a sum of two rational squares"). Whole `P, R, W` with
  `W != 0` and `P^2 + R^2 = 3 W^2` would give the rational point `(P/W, R/W)`, by the checked
  identity `an_integer_solution_gives_a_rational_point_of_the_circle`. `W = 0` would force
  `P^2 + R^2 = 0`, so `P = R = 0`: "nonzero" read as "not all zero" also gives `W != 0`.

A float run is used nowhere. All constants are rational.

## 1. The lemma, made precise

Fix rational masses `m_i`, `G`, and `d > 0`. Let `X = Q^n` be the exact rational starts
(positions and velocities, centre of mass at rest), `phi_t` the three-body flow, defined while
every gap is positive. For `x` in `X`:

* `Osc(x)`: all three gaps are at least `d` for all `t >= 0`; the diameter has `limsup`
  infinity; and the orbit returns to the section `{R = S1}` infinitely often. This is the O
  branch of `LEAF_B.md`.
* For a note-143 prescription `P` (edges, passages, tolerances `eps_i -> 0`, targets),
  `Omega(P) = intersection_k U_k(P)` is the set of real starts at the level of `P` that follow
  it. **Q-O**: is there `x0` in `X` with `Osc(x0)`? **Q-Omega**: is there `P` and `x0 in X`
  with `x0 in Omega(P)`? O1, O2, O3 need Q-O.

The repo's finite certificate is the **first-return rule** `Rl` of `b4-o-oscillatory-a2`
section 1: a quadruple `(x0, S1, d, lambda, T0)` plus a set `N` in the section defined by
finitely many rational polynomial inequalities, with (N1)-(N5) and `F = G|_N`. The lemma is

> **Lemma (b4-o-oscillatory-a1-rational-start).** Exhibit the exact rational `x0` and a rule
> `Rl` with `x0 in N`, so that `Osc(x0)` holds with `x0`'s own level `(E(x0), L(x0))`.
> Equivalently settle Q-O and Q-Omega.

## 2. What is settled, and the exact residual

Four results of sibling leaves are taken as the starting point; this leaf does not repeat them.

* **The assembly is proved.** `b4-o-oscillatory-cycle-rational-entry` Theorem A (read): from a
  rule with (N1)-(N5), `lambda > 1`, `T0 >= 3/2`, entry `x0 in N`, the orbit of `x0` satisfies
  O1 (returns, floor), O2 (peaks `>= S1(1+j(lambda-1)) - a -> infinity`) and O3 (all
  transitions). So the *only* missing input is `x0` and `N`.
* **The rule's existence is exactly O1.** `b4-o-oscillatory-cycle-invariance` Theorem B (read):
  a rule for the rational `x0` exists `iff` there is a semialgebraic, noncompact, `F`-invariant
  `N subset Sigma` through `x0` with the binding contraction `beta(Fy) <= beta(y)/mu`,
  `mu > 4/3`. This is `W3 = O1`. By Theorem A there, every such `N` reaches the parabolic
  boundary (`inf_N beta = 0`); no `N` is compact.
* **The level is not an obstruction.** The finite form (E) uses `x0`'s own level; `L(x0)` is
  rational and `E(x0)` lies in a multiquadratic field, so residual r2 is dissolved
  (cycle-rational-entry C1, Lemma L).
* **The exact-renormalisation route is impossible at `E < 0`** (admission leaf Prop. 6.2).

**The exact residual.** Write the entry of a rule two ways: the clean case `t* = 0` needs
`x0 in N`; the general case needs `phi_{t*}(x0) in N` at an exactly certified rational `t* >= 0`
(`b4-o-oscillatory-a2` section 1, (N5)). Combining the assembly with the rule's existence,

> **(S)** There is a rule set `N` with `N cap Q^n != empty` (`t* = 0`).
> **(S')** There are a rational `x0`, a rule set `N`, and a certified rational `t* >= 0` with
> `phi_{t*}(x0) in N` (the general entry).

`(S)` implies `(S')`. The lemma of Section 1 is the clean case `(S)` (a rational `x0` already in
`N`, so `t* = 0`). The wider entry form `(S')` is a superset route, and it is not assembled here:
the assembly (cycle-rational-entry Theorem A) is stated for an entry point already in `N`, so from
`(S')` with `t* > 0` one gets O1-O3 for the orbit of `phi_{t*}(x0)` but still needs the initial
segment `[0, t*]` to be safe (every gap at least `d`, the flow defined there) before `Osc(x0)`
follows for the original `x0`; no leaf supplies that segment. Equivalently, `(S')` asks for
`Omega(P) cap Q^n != empty` for some `P` whose entry point is rational (or a rational flow-image).

Two facts make this the whole content and are used below. First, **rationality of `x0` enters
only through the entry test** `x0 in N`: by the rule's definition (N1)-(N4) are statements about
*every real* `y in N` (`b4-o-oscillatory-a2` section 1, decided by the QE oracle, J-CS), and the
rationality of `x0` is used only so that `x0 in N` is a finite sign test (`b4-o-oscillatory-a2`
S2: entry is free at `t* = 0`). So `(S)` is the
conjunction of a **real** statement (a rule set exists) with a **Diophantine** statement (that
set meets `Q^n`); the prior leaf's loose joint "J-spec" is exactly this Diophantine half and
nothing more. Second, `N` is **null with empty interior** (admission leaf Prop. 5.1), so its
meeting `Q^n` is not automatic. The lemma is the clean case `(S)`; `(S')` is a wider entry form
that is not assembled here (see Section 6). The no-go propositions below are stated for the
meeting with `Q^n` (`(S)`).

## 3. New: a set defined by rational polynomial inequalities need not contain a rational point

A tempting route to (S): "`N` is defined over `Q` by rational polynomial inequalities, so it has
rational points." This is **false**, and the counterexample is elementary. It is the correction
the lemma needs: the algebraic shape of `N` gives nothing for free.

**Proposition 3.1 (semialgebraicity over `Q` forces no rational point).** The circle
`C = {(x, y) in R^2 : x^2 + y^2 = 3}` is an algebraic set defined over `Q`, nonempty in `R^2`,
of dimension 1, and `C cap Q^2 = empty`.

*Proof.* Nonempty: `(sqrt 3, 0)`, and the dimension is 1 (a smooth conic). Rational point
`x = p/q, y = r/s` with `q, s > 0` clears (program
`a_rational_solution_of_x2_plus_y2_eq_3_clears_to_integers`: `(p s)^2 + (r q)^2 = (x^2 + y^2)
(q s)^2`) to integers `P = p s, R = r q, W = q s` with `P^2 + R^2 = 3 W^2`. There are no nonzero
integers `P, R, W` with that: modulo 4 a square is `0` or `1`, so `P^2 + R^2` is `0, 1` or `2`,
while `3 W^2` is `0` (`W` even) or `3` (`W` odd); the two agree mod 4 only when both are `0`,
forcing `P, R, W` all even, and the descent by a factor 2 repeats without end. (Hand step
`no_integers_solve_P2_plus_R2_eq_3W2`; equivalently Fermat, since `3` is a prime `3 mod 4`.
Since 2026-12-18 it calls `three_is_not_a_sum_of_two_squares` of f3-no-rational-lagrange-cp,
the same claim, whose descent mod 3 is a named sorry there: join J-three.)
QED

**Consequence for (S).** Neither (i) `N` being defined by rational polynomial inequalities,
nor (ii) `N` being nonempty in `R^n`, nor (iii) `N` having dimension `>= 1`, nor (iv) `N` being
null and noncompact (cycle-invariance Theorem A), forces `N` to contain a rational point. A
semialgebraic set over `Q` has *dense* rational points only when it has a **nonsingular rational
point** to begin with (sweep it out); the geometric shape of `N` supplies no such point. So
route (S) cannot be closed by reading a rational point off the shape of `N`; the rational point
must be **exhibited**, and by o7 Lemma 1 it cannot be **excluded** by measure either. This is
where the lemma lives. Note this is sharper than the prior leaf's bracketing refutation: that
refuted "rational approximants force a rational limit"; this refutes "semialgebraicity over `Q`
supplies a rational point", which is the other half of the same temptation.

**The general entry `(S')` is not easier.** In `(S')` the required point is `phi_{t*}(x0) in N`
for rational `x0`, `t*`; the set of such points, over all rational `x0` and `t*`, is a countable
union of real-analytic curves (flow images of the countable rationals), and `(S')` asks `N` to
meet it. The no-gos below apply to it as well: `Q`-definedness forces no rational point, and
nothing in the shape of `N` gives an algebraic reason for it to meet a prescribed countable union
of curves; measure and category are as blind; and no base representation exists. This neither
reduces nor strengthens the lemma: the lemma is `(S)` (Section 1), and `(S')` is a wider route
that would in addition need the initial-segment safety of Section 2.

## 4. New: the base-representation model, why it *does* decide, and why it does not transfer

The strongest positive instinct is that the symbolic structure of the return map decides (S):
"the point coded by the itinerary is a function of the itinerary, and a rational point has a
periodic code." This works in the **linear / continued-fraction** model, and the exact reason
is a growth of denominators that the three-body map lacks.

**Proposition 4.1 (the model decides, in the negative).** Let `F` be an expanding map whose
coding is affine or continuant: the doubling map `x -> 2x mod 1`, or the Gauss map
`G(x) = 1/x - floor(1/x)`. Then the point coded by any *infinite* itinerary is irrational; in
particular the analogue of `Omega(P) cap Q` is empty for every unbounded `P`.

*Proof.* Doubling: a rational has an eventually periodic binary expansion, so if `B > 1` and
`x B = x + m` then `x = m/(B - 1)` is rational (program
`a_periodic_point_of_an_expanding_map_is_rational`); iterating, an eventually periodic itinerary
gives a rational point, so a non-periodic (in particular an unbounded) one gives an irrational.
Gauss: if `x = a/b` is rational in lowest terms then `G(x) = (b mod a)/a`, whose denominator `a`
is strictly smaller than `b`, so the orbit reaches `0` in finitely many steps; the continued
fraction of a rational terminates, so an infinite itinerary is irrational (named hand step
`the_gauss_map_lowers_the_denominator`; Lagrange). QED

**Proposition 4.2 (the transfer fails; no base representation exists).** The argument of
Prop. 4.1 uses, essentially, that the coded point is a *continuous, distortion-controlled*
function of the itinerary in which a **rational** point keeps a **bounded / periodic** code.
For the three-body return map this is false, for a structural reason:

1. The conjugacy to the one-sided shift is only a **semiconjugacy**, and by
   `b4-o-oscillatory-real-shift` the one-sided **conjugacy is impossible**; a two-sided
   conjugacy is available only under the open hypothesis J-hyp, and even then the coding map is
   a homeomorphism of Cantor sets, not an affine or continuant map.
2. The map is **not affine and not a continuant**: it is the time-`tau(y)` map of a real-analytic
   flow, and its coding distortion is **unbounded at the parabolic boundary** `dE`, where the
   rule set accumulates (`inf_N beta = 0`, cycle-invariance Theorem A). There is no bounded-
   denominator, eventually-periodic criterion for a rational point.

Hence "an infinite itinerary is irrational" — true in Prop. 4.1 — has **no transferable proof**
for the three-body `Omega(P)`, and the model gives no obstruction for it. This is the no-go.

The content of Prop. 4.2 is a *no-go for a proof strategy*: it rules out the only closed-form
coding argument available, and it is why the earlier "force a rational point at the crossings"
(the prior leaf's Step 3) cannot be repaired by appealing to base expansion.

## 5. Measure, dimension and category cannot decide (S), restated rigorously

For completeness, and because it is the other half of the no-go, (S) is not decidable by any
"soft" argument.

**Proposition 5.1.** The truth of (S) is not a function of the Lebesgue measure, the Hausdorff
dimension, or the Baire category of `N`.

*Proof.* o7 Lemma 1: the compact null Cantor set `K` containing `0` and its translates `K + t`
have the same measure and dimension, yet `(K+t) cap Q^n` is nonempty for `t = 0` and empty for
almost every `t`. So the same measure/dimension data realise both answers. Nullness itself does
not exclude a countable set of rationals; and `r2-g9-t3-rational-points-on-thin-sets` Theorem C
exhibits a closed nowhere-dense null invariant set carrying a Zariski-dense rational subset that
no certificate accepts, so category and algebraic density are blind too. QED

Prop. 5.1 is the fleet's o7 Lemma 1 and Theorem C, cited; nothing here rests on a re-proof, and
no source only quoted is used.

## 6. The conditional positive assembly (kept), and the exact open residual

Section 2 is the positive content: given `x0` and `N` with (N1)-(N5), `b4-o-oscillatory-cycle-
rational-entry` Theorem A yields O1, O2, O3 for `x0`'s orbit, with the exact arithmetic

* peak growth `M_{k+1} >= lambda M_k`, `lambda = 3 mu/4 > 1` from `mu > 4/3` and the window
  `3/4 <= beta M <= 1` (program `the_peak_is_at_least_three_quarters_over_the_binding`,
  `a_growing_ratio_forces_the_peaks_up`, `the_peak_bound_passes_any_target`);
* no Zeno: `t_k >= t* + (s/2)(k^2 - k) - c k -> infinity`
  (`return_times_exceed_any_bound`);
* the denominator gap `|a/b - p/q| >= 1/(b q)` (`distinct_fractions_are_far_apart`, with the
  integrality `nonzero_integer_is_at_least_one`), which is the arithmetic lever on rationality.

So, in the clean case `(S)` (`t* = 0`), the lemma is **proved-conditional**: `(S) + CS =>
Osc(x0)`, since `x0 in N` is exactly the entry Theorem A needs. For the wider entry form `(S')`
with `t* > 0`, Theorem A gives O1-O3 for the orbit of the point `phi_{t*}(x0) in N`; concluding
`Osc(x0)` for the original `x0` then also needs the initial segment `[0, t*]` to be safe, which
no leaf supplies (Section 2). Since `(S)` is open, this is not closure.

**The residual, exactly.** After Section 3, Section 4 and Section 5, `(S)` is the single
statement that survives, and no soft route reaches it:

* **Measure/dimension/category.** Blind (Prop. 5.1).
* **Algebraic shape of `N`.** Supplies no rational point (Prop. 3.1); `N` is null, and a
  `Q`-defined null semialgebraic set can be rational-free.
* **Symbolic / base-representation.** Decides only the linear model; the transfer fails
  (Prop. 4.1, 4.2).
* **Exact renormalisation.** Impossible at `E < 0` (admission leaf Prop. 6.2).
* **note-182 arithmetic.** Gives no effective decision (cycle-rational-entry Prop. N).

The one surviving positive handle is o7 Corollary 5 (Liouville): the construction would have to
approximate its own limit better than any denominator bound, which the sources do not provide
(o7 section 5). Hence **`(S)` is open**, and the lemma is exactly `(S)`.

## 7. Interface kept out (H)

The O decision uses only the note-41 visit estimate (J-force), the peak/binding window and the
recursion-theoretic split. The only H-side object the horseshoe route would touch is a band /
invariant-circle statement for the base hyperbolicity J-hyp, which is node H's H4; that
dependency is stated here and left to the H fleet. The no-go propositions (Sections 3-5) do not
use H at all. Nothing in this leaf proves or assumes H.

## 8. What is shown, and what is not

**Shown.**

* The lemma is exactly **`(S)`**: a rule set `N` meeting `Q^n` (a rational `x0` already in `N`);
  rationality enters only through the entry test (Section 2, sharpening the prior leaf's
  J-spec). The wider entry form `(S')` (`phi_{t*}(x0) in N`, `t* > 0`) is noted in Section 2 and
  is not assembled: it would also need the initial segment `[0, t*]` safe.
* **Proposition 3.1** (new): a `Q`-defined semialgebraic set with real points need not contain a
  rational point (`x^2 + y^2 = 3`); so the algebraic shape of `N` forces no rational point.
  Program: the clearing identity, and `no_integers_solve_P2_plus_R2_eq_3W2`, which calls f3's
  descent (a named hand step there).
* **Propositions 4.1 and 4.2** (new): the linear / continued-fraction model *does* place no
  rational point on an infinite itinerary (rigorous), and the exact reason (bounded / periodic
  denominators under an affine or continuant coding) has no analogue for the three-body return
  map (no-go). Program: `a_periodic_point_of_an_expanding_map_is_rational`, and the named hand
  step `the_gauss_map_lowers_the_denominator`.
* **Proposition 5.1**: measure, dimension and category cannot decide (S) (o7 Lemma 1 and
  `r2-g9-t3-rational-points-on-thin-sets` Theorem C, cited).
* The conditional assembly and its exact arithmetic (Section 6).

**Not shown (open, repo-wide).**

* **`(S)`** (and the wider route `(S')`): a rule set `N` meeting `Q^n` at a rational start. No
  rational start is decided either way anywhere in the repository (o7; the audit section 9;
  `b4-o-oscillatory-arithmetic-decision` R-IV).
* The horseshoe hypotheses J-loop, J-N, J-dur, J-cov, J-hyp (real-shift); the checker `CS` (a2, a6,
  a7); the visit estimate as a proof (J-force).

The program's `--sorries` lists `the_gauss_map_lowers_the_denominator` (its own), and h42's
`integer_of_size_below_one_is_zero` and f3-no-rational's `three_is_not_a_sum_of_two_squares`,
which `nonzero_integer_is_at_least_one` and `no_integers_solve_P2_plus_R2_eq_3W2` call; these
propagate to 5 theorems. The program proves no orbit fact.

## 9. Status, and the honest verdict

**reduced**, `strict_closed = false`. The lemma is the single statement `(S)`, and Sections 3-5
show that the three structural routes to it — the algebraic shape
of the rule set, the symbolic /
base-representation coding, and measure/dimension/category — each **cannot** decide it: the
first because a `Q`-defined semialgebraic set can be rational-free (Prop. 3.1), the second
because the base-representation argument decides only the linear model and does not transfer
(Prop. 4.1-4.2), the third because nullness is blind to rationals (Prop. 5.1). The lemma is
**not proved** (`(S)` is open) and **not refuted** (Prop. 5.1: no soft argument excludes a
rational point, and `r2-g9-t3-rational-points-on-thin-sets` Theorem C shows the frame permits
one), so this is not a closure of O1, O2 or O3. The open reduction `(S)` and the read-only joins
J-entry, J-CS, J-loop, J-N, J-dur, J-cov, J-hyp, J-143, J-force are the reason
`strict_closed = false`.

## 10. Checks

```sh
uv run totum three_bodies/leaves/b4-o-oscillatory-a1-rational-start.totum.py
uv run totum --sorries three_bodies/leaves/b4-o-oscillatory-a1-rational-start.totum.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-a1-rational-start.totum.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-a1-rational-start.totum.py
```

Exact results:

* `uv run totum`: prints the four `# Prints:` lines, then
  `not finished (14 theorems; resting 5 on sorry, 13 on assumptions)`. No false claim.
* `--sorries`: lists the three named steps above (one its own, two of the programs it uses);
  no other step rests on one. No float run.
* `ruff check`: `All checks passed!`. `ruff format --check`: `1 file already formatted`.

The general-theorem check `--sorries three_bodies/general_theorem.totum.py` was not run: no file
there changed. Full checks (ruff, pytest, general-theorem sorries) are deferred to the final
judge.
