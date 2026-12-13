# h4-k7-clock-calculus-base: the named calculus base, attacked on both clauses, with the checkable boundary drawn

Serves the core `k7-clock`, Strategy 1 (the direct Sundman-clock family):
[h4-k7-clock-direct-input-packet](h4-k7-clock-direct-input-packet.md),
[h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md),
[h4-k7-clock-direct-windowed-eccentricity](h4-k7-clock-direct-windowed-eccentricity.md),
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
[h4-k7-clock-direct-global-floor](h4-k7-clock-direct-global-floor.md), and the
[r3 clock leaves](r3-k7-clock-duhamel.md) those leaves re-prove. It is the **inventory lemma**: it
asks which facts, beyond the chain's own hypotheses, the whole chain uses, and whether one finite
named base covers all of them.

**Status: refuted, on both clauses; the previous correction is itself not tight.** The lemma says
(i) its list `L` is the *complete* list of non-derived inputs, and (ii) `L` "cannot be
machine-checked". The previous pass refuted (i): `L` omits six classes of input. It then accepted
(ii) and reduced the residual to a core `C = {C1, C2, C3}` plus the hypothesis `(H3)`. **Two things
stand and one is now false.**

* **(i) stays refuted.** `L` is not the complete list (section 2). Nothing here weakens that.
* **(ii) is true for the items of `L` as general theorems, and false for the clock's *use* of
  them.** The chain uses the FTC and the mean value inequality only through the *inequality
  propagation* `|F(t) - F(t0)| <= (t - t0) sup |F'|`, which is a `gronwall`/`lasts` step on a
  motion of declared rates and **is** machine-checkable (section 3, and theorems in the companion
  program, with a negative control each). The ambient ordered-field algebra the chain uses
  (Cauchy-Schwarz, the Lagrange identity) is likewise machine-checkable and is in no calculus base
  at all (section 4). So the machine-checkable region of the clock layer is **strictly larger** than
  the previous pass recorded, and the named `sorry` is **strictly smaller**: it is the differential
  *identities* on the classical solution, its *existence* `(H3)`, and the general analytic theorems
  (section 5).
* **The previous corrected list is not minimal and draws the boundary wrongly.** `C3`, the
  integral's additivity, monotonicity, substitution and norm inequality, is not an independent
  primitive: additivity follows from the FTC in both directions, monotonicity from the mean value
  theorem, substitution from the chain rule with the FTC, and the norm inequality from monotonicity
  (the sibling [one-place](h4-k7-clock-calculus-base-one-place.md) states the monotonicity, norm and
  vector-FTC cases as D1 to D3), so the previous reduction overcounts the primitives. Completeness
  `C1` is presupposed by the FTC — its statement that `int_a^b h` exists rests on uniform
  continuity, hence on completeness — and it has non-integral uses (the IVT, the sup of the closed
  good set), so it is kept as a primitive. The previous reduction's boundary (`C` = the whole
  uncheckable residue) also does not distinguish the checkable ambient algebra and the checkable
  propagation from the uncheckable analysis. The tight statement is in section 6, with a named use
  for each primitive.

**Strict closure: false.** The completeness of the tight primitive list is a reading of the leaves
(join R1); the obstruction is a reading of the prover's sources (join R2); that the checkable region
is exactly the algebra plus the propagation is a reading (join R3); the residue is carried as one
named `sorry`; and no second agent has audited this file. `strict_closed = true` needs all five
discharged, and they are not.

## Joins that no program checks

* **R1. Reading of the leaves.** That the tight list of section 6 generates every calculus item of
  the family is an audit of the six direct leaves, the eleven r3 clock leaves and the note-89
  setting, as they stand. A later edit means re-reading. A reading, not a missing step.
* **R2. Reading of the prover's sources.** The obstruction (section 7), including the claim that a
  `gronwall`/`lasts` propagation is a chemlean theorem while a differential identity is not, is read
  off `docs/specs/language.md`, `every-case.md`, `growth.md`, `certificates.md`,
  `src/chemlean/certificates.py`, `claims.py`, `functions.py` and `src/lib/foundations/calculus.chem.py`
  at commit `4146822e2549f0246450a944471415f184ac6971` (none modified). A claim about the tool.
* **R3. Reading of the boundary.** That the chain's analytic uses split exactly into "declared-rate
  propagation" (checkable) and "differential identity / existence" (not) is a reading of the
  leaves' own `--sorries` and prose-base lists, matched to the two running theorems of section 3.
  The matching, not the running, is the join.

## 1. The lemma, verbatim, and its two clauses

> The complete list of non-derived inputs is: the fundamental theorem of calculus and the Leibniz
> rule for a parameter integral; the chain and product rules; the mean value theorem in the form "a
> `C^1` function with zero derivative on an interval is constant"; the inverse function theorem;
> continuity of `rho`, `R` and the gaps; the intermediate value theorem; and `cos^2 + sin^2 = 1` with
> every unit vector equal to `(cos u, sin u)`. Each is applied only to functions shown `C^1` or `C^2`.
> chemlean has no integral or derivative, so these cannot be machine-checked.

Call `L` the first-sentence list. **(i) Completeness:** "the complete list of non-derived inputs
*is* `L`." **(ii) The tool boundary:** "chemlean has no integral or derivative, so these cannot be
machine-checked." The lemma is the conjunction. The previous pass refuted (i) and treated (ii) as
true. This file agrees on (i), sharpens (ii) into an exact boundary (sections 3 to 5), and refuses
the previous reduction's minimality claim (section 6).

## 2. Clause (i): `L` is not the complete list (this stands)

Six classes of input are used by a named step and are neither in `L` nor derivable from it. Each is
attested by the chain's own `--sorries`, "foundational base" or join list.

| # | omitted input | named use |
|---|---|---|
| a | the mean value inequality (sup/integral form) | [global floor](h4-k7-clock-direct-global-floor.md) J4, section 5; [energy drift](r3-k7-clock-energy-drift.md) J1 |
| b | the ODE existence-and-continuity hypothesis `(H3)` | [sundman](h4-k7-clock-direct-sundman-oscillator.md) `sorry_ode_existence_and_continuity`; [anchor](h4-k7-clock-direct-anchor-conversion.md) F1 |
| c | a numerical bound on `pi` | sundman `sorry_pi_below_3_1416`; global-floor J5; [integrated-twice](r3-k7-clock-integrated-twice.md) H3 |
| d | trig addition formulas, derivative identities, periodicity | sundman `sorry_angle_addition_and_polar_parametrization`; [duhamel](r3-k7-clock-duhamel.md) `sine_of_a_difference_splits`; [turn-integrals](r3-k7-clock-turn-integrals.md) |
| e | Fubini on a triangle | anchor F2; [integrated-twice](r3-k7-clock-integrated-twice.md) `sorry_fubini_triangle` |
| f | additivity, monotonicity, substitution, `|int F| <= int |F|` | [first exit](h4-k7-clock-direct-first-exit.md) 3.3; [tide-field-bound](r3-k7-clock-tide-field-bound.md) 4; turn-integrals |

No one of the six is in `L`, and no rule of `L` applied to the functions already in hand produces
`(H3)` (the existence of a function not yet in hand) or a bound on `pi`. So `L` is not closed:
**clause (i) is false.** This is the previous result, verbatim; it is not repeated further. The
sibling [one-place](h4-k7-clock-calculus-base-one-place.md) section 3 independently enumerates the
same facts as its base `B1..B9`, with a machine `--sorries` list, so the omission is attested twice.

## 3. Clause (ii): the clock's use of the FTC and the mean value inequality is machine-checkable

Clause (ii) is true for the items of `L` read as *general theorems*: they quantify over functions and
sets, which the language has no type for, and `pi`, `sin`, `cos` are inexact, so no comparison
settles them (section 7). What clause (ii) gets wrong is the **location of the clock's residual**.
The chain never uses the mean value theorem as a general theorem; it uses one *instance* on the ODE
solution:
`|rho(t) - rho(t0)| <= (t - t0) sup |rho'|` and `eps(t) - eps(t0) >= -(t - t0) sqrt(2 kappa) K p^3`.
Each is an inequality on a motion whose *rate* (`rho' = -2 u.T`, `eps' = u.T`) is the analytic input
and whose *propagation* — rate bound in, integral bound out — is the prover's own rule.

**The companion program checks both halves of that propagation, with no `sorry`:**
`a_rate_below_a_bound_gives_a_gronwall_band` (a `gronwall` with `K = 0`: from `g' = r <= M` and
`g < a` at the start, `g < a + M t`) and `a_rate_bounded_below_keeps_the_quantity_above_a_line` (a
`lasts`: from `g' = r >= -M`, `M >= 0`, `g + M t` never falls). Both are `ok`. **The negative
controls fail**, so neither is vacuous: remove `r >= -M` and chemlean answers
`cannot show that 'g + t M >= 0' does not fall: its change is r + M`; remove `r <= M` and it answers
`where '- g + E a + W' is 0, its change can be below zero, as for r = 100, ...`. So the rate
hypothesis is genuinely consumed, and the propagation is genuinely proved.

**What this refutes.** The previous pass, accepting clause (ii), named `C2` (the "derivative and
integral rules") as part of the uncheckable residue. In fact the *only* uncheckable content of `C2`
is that `rho' = -2 u.T` — the differential *identity*; once the rate is declared, the FTC/mean-value
*propagation* is a chemlean theorem. So clause (ii), read as "the clock's use of the FTC and the mean
value inequality cannot be machine-checked", is **false**; and the named `sorry` shrinks from all of
`C` to the identities plus existence plus the general theorems.

**What still cannot be checked.** The differential identities (`rho' = -2 u.T`; `eps' = u.T`;
`r_tautau + r = 1 + f`, `f = (1 - rho) r + r B`; `R'' = (|V|^2 - R'^2)/R + Y.Y''/R`) are not
formulas: the language has no term former for `d/dt` of a function given only as the solution of
Newton's equations, and no `int`. This is why the rate must be *declared* (`throughout=[...]`) and
is the exact residue. No bound of the chain changes: section 3 adds machine-checked content and
removes nothing from any theorem.

## 4. The ambient algebra is machine-checkable and is in no calculus base

`L`, `C` and the sibling `B1..B9` all list only *calculus*. But the chain uses elementary algebra
that is not calculus: Cauchy-Schwarz `(W.v)^2 <= |W|^2 |v|^2` and the Lagrange identity
`|W|^2 |v|^2 - (W.v)^2 = |W x v|^2 >= 0`, in the radial acceleration of
[first exit](h4-k7-clock-direct-first-exit.md) 3.4, in the outer Kepler bound of
[input-packet](h4-k7-clock-direct-input-packet.md) section 4, in the energy drift of
[energy-drift](r3-k7-clock-energy-drift.md) section 3, and in the planar amplitude identity of
[sundman](h4-k7-clock-direct-sundman-oscillator.md) section 10; the segment parametrisation of
[first exit](h4-k7-clock-direct-first-exit.md) 3.2; and the triangle inequality. These are ordered-
field and Euclidean facts. `the_ambient_algebra_is_machine_text` **checks the Lagrange identity and
its Cauchy-Schwarz consequence exactly, as polynomial comparisons, with no `sorry`** (the sibling
programs already check the individual cross-product identities; here it is stated as the one
algebraic lemma the chain needs). So the machine-checkable region includes a layer, call it `L0`,
that the previous list never separated: **`L0` is not calculus, is not in `L`, and is checked.**

## 5. The exact checkable/uncheckable boundary

Putting sections 3 and 4 together, every analytic input the clock layer uses falls on exactly one
side.

**Machine-checkable (chemlean carries it, no `sorry`):**

* `L0` — the ordered-field and Euclidean algebra: Cauchy-Schwarz, the Lagrange identity, the
  triangle inequality, the segment parametrisation, and every exactly-rational consequence.
* the **propagation** — every instance of the FTC, the mean value inequality, or the integral's
  order and linearity laws that the chain uses, *once the rate is declared*: the drift
  `|rho - 1| <= 14.112 lambda`, the radial trial bound, the outer bootstrap and the energy drift are
  each a rate bound fed to a `gronwall`/`lasts` theorem (section 3). The rate bound itself (for the
  drift, `|rho'| <= 2.016 lambda`) is the analytic input, on the `throughout` side; the propagation
  from it is what the prover carries.
* the **numbers** — the clock constants, the polynomial identity behind `pi < 22/7`, the value
  `22/7`, the positivity of the integrand, and both time bounds.

**Not machine-checkable (hands, one named `sorry`):**

* the differential **identities** on the classical solution (section 3);
* the **existence** of that classical collision-free solution, `(H3)`;
* the general analytic **theorems** — completeness of the reals (with EVT/IVT and the sup of a
  closed set), the mean value theorem, the inverse function theorem, the FTC as an identity (with
  the integral's order and linearity laws as its corollaries), the trigonometric circle, and `pi`.

This boundary is stated in the program's one `sorry`,
`the_identities_and_the_existence_are_the_gap`.

## 6. The tight primitive list, and why each primitive is needed

The residual of the clock layer — the inputs beyond the leaves' own hypotheses — is **`A` + the
identities + `(H3)`**, where

* **`A`** is the analytic primitive core: **(a)** completeness of the reals; **(b)** the FTC in
  both directions and the Leibniz rule, *stated as identities on the solution* (the integral's
  linearity, additivity, monotonicity, substitution and `|int F| <= int |F|` follow from these with
  the mean value theorem and the chain rule, so they are corollaries, not primitives; the sibling
  [one-place](h4-k7-clock-calculus-base-one-place.md) states the monotonicity, norm and vector-FTC
  cases as D1 to D3); **(c)** the product and chain rules; **(d)** the one-variable inverse function
  theorem; **(e)** the trigonometric circle with `pi`; **(f)** the differential identities of section
  3; **(g)** existence `(H3)`.
* **`L0`** — the ambient algebra of section 4 — is *not* a primitive: it follows from the
  ordered-field axioms, so it is not a non-derived input. It is listed because it is load-bearing
  and machine-checkable, and because the previous pass's boundary did not separate it.

`C` grouped these differently and counted them wrongly. Three corrections:

1. **The FTC presupposes completeness; completeness is retained.** The FTC for a continuous integrand
   *is* a theorem of the complete ordered field — its statement that `int_a^b h` exists for
   continuous `h` rests on uniform continuity, hence on completeness. So completeness is not
   independent of the FTC in the sense that any axiom list assuming the FTC has already assumed
   completeness; but it has named uses that do not go through the integral (the IVT in input-packet
   4, the sup of the closed good set in first-exit 5), so it is kept as a primitive. The overcount is
   `C3`, the integral's order laws, which are corollaries of the FTC and are not primitives (item 3).
2. **`L0` belongs on the checkable side, and the previous boundary merged it with analysis.**
   Neither `L` nor `C` lists the ambient algebra, and rightly so (it is not a primitive); but it is
   machine-checkable, and the previous reduction's claim that `C` is the whole uncheckable residue
   did not separate the checkable algebra from the uncheckable analysis. Section 4 does.
3. **The identities and `(H3)` are the real residue**, not the integral's order laws; the latter are
   either derivable from the FTC (the sibling [one-place](h4-k7-clock-calculus-base-one-place.md)
   D1 to D3 derives monotonicity, `|int F| <= int |F|` and the vector FTC from B2/B5) or checkable
   propagation (section 3 here).

**Necessity, by named use** (each primitive is used by a step that no other supplies):

| primitive | the step that needs it |
|---|---|
| ambient algebra `L0` (derived, load-bearing) | first-exit 3.4 `R'' >= -|Y''|`; input-packet 4 outer-`B` bound; energy-drift 3 `u.T >= -VM` |
| completeness (a) | input-packet 4 step 5 (IVT); first-exit 5 (sup of the closed good set is attained); one-place B7 |
| FTC + Leibniz (b), order laws as corollaries | first-exit 3.3 tide bound; global-floor 5 drift; integrated-twice; turn-integrals |
| product & chain (c) | regularised-ode `r_tautau + r = 1 + f`; first-exit 3.1 `DG`; energy-drift 1 `eps' = u.T` |
| IFT (d) | sundman §4 `dt/dtau = r`; anchor §3 clock inverse |
| trig circle (e) | sundman §7 Duhamel kernel; §10 polar minimum; turn-integrals |
| identities (f) | the rates named in (b), (c); they are the declared `throughout` of section 3 |
| `(H3)` (g) | every leaf: without a solution on the window there is no `q, Y, rho, R` to bound |

This is the same content as the sibling [one-place](h4-k7-clock-calculus-base-one-place.md) base
`B1..B9` and its corollaries `D1..D8`, re-grouped: its `B1` and `B5` are (a) (the mean value
theorem follows from completeness through the extreme value theorem); its `B2, B3` are (b); its
`B4` is (c); its `B6` is (d); its `B8, B9` are (e); its `B7` is `(H3)` + (a); its `D1..D3` are the
integral order laws now carried as corollaries of (b), and its `D4`, the mean value inequality, is
the analytic input whose declared-rate propagation section 3 checks. The difference is that
this file separates `L0` (checkable) and the propagation (checkable) from the identities (not).
Neither list is widened or weakened by the other.

## 7. The obstruction, source-checked

Read at commit `4146822e2549f0246450a944471415f184ac6971` (none modified):
`docs/specs/language.md`, `every-case.md`, `growth.md`, `certificates.md`,
`src/chemlean/certificates.py`, `claims.py`, `functions.py`, `src/lib/foundations/calculus.chem.py`.

* **A theorem is a Boolean combination of comparisons.** A comparison is between sums of products of
  *atoms* with exact rational coefficients; `certificates.py` `_read_atoms` accepts exactly `name`
  (an `unknown`), `root`, `inverse`. There is no set type and no function type, no `int_a^b f`, and
  no `d/dt` of an arbitrary function. `functions.py` reads `sin`, `cos`, `exp` of an *exact number*
  only; `every-case.md`: "Numbers have to be exact, so `pi` and measured numbers are refused."
* **The rules.** `_STEPS`, `_MOTIONS = {lasts, happens, settles, joined, reaches}`,
  `_NUMBERS`, `{each_n, repeats}`; the only derivative is `_change`, the chain rule along declared
  rates for a *polynomial*. `gronwall` "has no rule of its own" (`certificates.md`): it writes a
  `lasts` with rates `E' = K E`, `W' = c E`.
* **Consequence 1 (why `A` is unstatable).** Every item of `A` quantifies over a function or a set,
  or is a differential identity on a function the language cannot name. So no program can state it:
  it can only be a `given` or a `sorry`.
* **Consequence 2 (why the propagation and `L0` ARE statable).** A `lasts`/`gronwall` claim is a
  comparison of formulas in unknowns that move at declared rates; the Lagrange identity is a
  polynomial comparison. Both are inside the fragment, and the program checks them (sections 3, 4).
* **Dichotomy.** Any program that tries to replace an item of `A` has one of two shapes: a fresh
  atom related by `given`, resting on an assumption; or a strictly weaker scalar shadow. There is no
  third shape. This is the exact content of clause (ii), restricted to `A`.

## 8. Consequence for the parent

1. **No theorem of the chain changes.** Section 3 adds machine-checked content; no bound, constant
   or case is altered. The number `6.53` may be read with the sharper `pi < 3.1416` or with the
   derived `pi < 22/7` giving `6.54`; both are checked.
2. **The machine-checkable region is larger and named.** `L0` and the propagation are checkable; the
   program carries them. The residue is the identities, `(H3)` and the general theorems — one
   `sorry`.
3. **The residual is not `C`.** The non-derived inputs are `A` + the identities + `(H3)` (section 6),
   with the integral's order laws `C3` derived from the FTC and completeness `C1` retained as a
   primitive, and the ambient algebra `L0` derived (so not an input at all) but checkable.
4. **The parent's *dynamical* read joins are outside this leaf** and remain open in the family:
   global-floor J1 (note-95 Jacobi setting), J2 (h12 (i)/(ii), t = 0 data), J3 (first-exit
   bootstrap S3), and the windowed-eccentricity join A. The direct leaves **carry** them as their
   own read joins, not discharged; this calculus leaf neither checks nor discharges them.
5. **Still not machine-closeable.** No edit to the `.chem.py` can check `A`; a repair would be a
   chemlean rule for derivatives and integrals, with certificate, tests and an ADR, as a separate
   pull request (chemlean may not be modified here).

## 9. Sources, and whether they were read

* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7: **read**. [H-README.md](H-README.md),
  [H-ROUND3.md](H-ROUND3.md), [CORE-H-k7-clock](CORE-H-k7-clock.md): **read**. [H-ROUND2.md](H-ROUND2.md):
  **read** (the G6a section and its clock rows). [ROUND3.md](ROUND3.md): **not read** here.
* The six direct leaves: **read in full**, in particular [input-packet](h4-k7-clock-direct-input-packet.md)
  §§3 to 6, 10; [first-exit](h4-k7-clock-direct-first-exit.md) §§2 to 5, 12; [sundman](h4-k7-clock-direct-sundman-oscillator.md)
  §§3 to 12; [global-floor](h4-k7-clock-direct-global-floor.md) J4/J5; [anchor](h4-k7-clock-direct-anchor-conversion.md)
  F1 to F3, §9; [windowed](h4-k7-clock-direct-windowed-eccentricity.md).
* The r3 clock leaves — [duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
  [turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md),
  [tide-field-bound](r3-k7-clock-tide-field-bound.md), [energy-drift](r3-k7-clock-energy-drift.md),
  [continuation](r3-k7-clock-continuation.md), [anchor-hit-test](r3-k7-clock-anchor-hit-test.md),
  [eccentricity-window](r3-k7-clock-eccentricity-window.md), [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md):
  **read in full**. Their named sorries are the source of the boundary in section 5. The eleventh,
  [inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md): **read** (header, joins and section 2,
  not in full). Its only calculus input is the energy-drift statement A2, itself conditional on a
  chain rule and the mean value inequality — both in the boundary of section 5; its other inputs
  (A1, A4, A5) are hypotheses and Kepler algebra, not calculus.
* [h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md): **read**. It proves a
  sufficient list `B1..B9`; this file asks the sharper question and separates the checkable pieces.
* chemlean checkout, **all read and none modified**, at commit `4146822`: `docs/specs/language.md`,
  `every-case.md`, `growth.md`, `certificates.md`; `src/chemlean/certificates.py`, `claims.py`,
  `functions.py`; `src/lib/foundations/calculus.chem.py`. The `gronwall`/`lasts` claims are checked by
  running the prover, not by this reading.
* [note 89](../notes/89-b-binary-clock.md): **read** only as the setting quoted by the leaves; no step
  rests on it. Hartman, Stiefel-Scheifele, Rudin, Archimedes, Niven: quoted by siblings; **not read**,
  and nothing rests on them. The `pi < 22/7` proof is the standard integral one, restated here rather
  than left to an earlier revision: `x^4 (1-x)^4 = (1+x^2)(x^6 - 4x^5 + 5x^4 - 4x^2 + 4) - 4` for
  every `x` (`the_polynomial_identity_behind_pi_below_22_over_7`), so
  `22/7 - pi = int_0^1 x^4 (1-x)^4 / (1+x^2) dx`: the polynomial's antiderivative contributes
  `1/7 - 2/3 + 1 - 4/3 + 4 = 22/7` (`the_antiderivative_at_one_is_22_over_7`), and `4/(1+x^2)`
  integrates to `4 arctan 1 = pi` over `[0,1]` (the trigonometric circle, (e)); the integrand is
  positive on `(0,1)` (`the_positive_integrand_makes_pi_below_22_over_7`). The last passage — a
  positive continuous integrand gives a positive integral — is monotonicity of the integral, `C3`,
  derived from the FTC in section 6; it is hand analysis, not a program step.
* No float is used anywhere. Every number in the program is exact.

## 10. Joins, sorries, and open reductions

* **Joins made only by reading:** R1 (the leaves; the tight list is complete), R2 (the prover's
  sources; the obstruction), R3 (the boundary of section 5, matched to the running theorems).
* **Named `sorry`:** one, `the_identities_and_the_existence_are_the_gap`, standing for the
  differential identities, `(H3)`, and the general analytic theorems. `--sorries` lists exactly it.
* **Open reductions:** none in this leaf. The parent's open *dynamical* reads (§8 item 4) are
  recorded, not hidden.

## 11. Checks run

All in this worktree (`worktrees/h-polar-leaves`, branch `h-polar-leaves`).

```
uv run chemlean three_bodies/leaves/h4-k7-clock-calculus-base.chem.py
 -> not finished (10 theorems; resting 1 on sorry, 5 on assumptions)   EXIT=0
uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-calculus-base.chem.py
 -> same line, then exactly one gap: line 202 theorem
    'the_identities_and_the_existence_are_the_gap'                       EXIT=0
uv run ruff check ... -> All checks passed!
uv run ruff format --check ... -> 1 file already formatted
```

The ten theorems: `the_ambient_algebra_is_machine_text`;
`a_rate_below_a_bound_gives_a_gronwall_band`;
`a_rate_bounded_below_keeps_the_quantity_above_a_line`; `the_exact_constants_of_the_clock`;
`pi_below_three_point_one_four_one_six_gives_the_turn_time`;
`the_polynomial_identity_behind_pi_below_22_over_7`; `the_antiderivative_at_one_is_22_over_7`;
`pi_below_22_over_7_gives_the_turn_time`; `the_positive_integrand_makes_pi_below_22_over_7`;
and the one `sorry`. The five "assumptions" are the `given` hypotheses of the scalar implications,
discharged in the prose. **Negative controls** (separate probe programs, not in the repo): dropping
`r >= -M` gives `cannot show that 'g + t M >= 0' does not fall: its change is r + M`; dropping
`r <= M` from the `gronwall` gives `where '- g + E a + W' is 0, its change can be below zero, as for
r = 100, ...`. So the propagation theorems are used, and non-vacuous. The full test suite,
repo-wide `ruff`, and `--sorries` on `general_theorem.chem.py` were not run; they belong to the
final judge.
