# b4-r-return-ap-height-at-records

Serves node **R** (and M0) of [LEAF_B.md](../../LEAF_B.md), residual id **r-return-r1**
("AP/height at records"). Kind: new math (reduction), with the exponent arithmetic, the
cover-exclusion duality (its ordering arithmetic checked, its distance-to-exponent step the
read join J5) and a two-sided model independence stated and checked. The lemma itself is not
closed.

Files: this note and
[`b4-r-return-ap-height-at-records.chem.py`](b4-r-return-ap-height-at-records.chem.py)
(16 theorems; `--sorries` lists the four named gaps of section 7).

Status: **reduced** (revision 2). Kept from the earlier revision, and stated in full here:
the exponent arithmetic, the nesting `(a) <= (b)` and the insufficiency of the exponent
`2H+6`. Revision 2 **adds two reduction results**:

* **Thm D (cover-exclusion duality).** Any low-height approximant supplied by the box
  (the density of admissible tuples) can only tie the exclusion the same box forces: a
  cover-based `App(A)` and a cover-consistent `Ex(C)` never conflict. The program checks
  the ordering arithmetic; the distance-to-exponent step is monotonicity (join J5), read.
  Together they make the prior draft's prose "the box cannot supply it" precise.
* **Thm M (two-sided model independence).** The structural form that r1, the tradeoff leaf
  and r2 supply (`X(R) = Gamma(M(R)) + rho(R)`, `|rho| <= R^-1/2`) admits a model where
  outcome (a) **holds** and a model where (a) **fails** and the **curve-restricted** (b)
  **fails** (hence the lemma's (b) fails for `D = 1`). So (a) is not determined by the
  structure, and neither is (b) in the curve-restricted / `D = 1` sense; for `D >= 2` the
  count does not settle the lemma's (b) (section 4, correction). This **refutes revision
  1's claim** (its section 3) that (a) is a "special-`tau`, measure-zero" event: the
  determinant is the transverse term, not `tau`.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`
and no read-only join; that is false here (four `sorry`s, section 7).

## 0. The lemma, made exact

For the true integer-radius records `X(R)` of a putative zero-speed final departure from a
rational start with `e_inf > 0`, prove **one of**

* **(a)** `X(R)` is algebraic of bounded degree and height at most `R^H`;
* **(b)** for some `H, D` there are real algebraic tuples of entry degree at most `D` and
  entry height at most `R^H` within `R^(-2H-6)` of `X(R)`, for infinitely many integer `R`
  (the statement called (AP));
* **(c)** a first-leg test of a different shape, using the orbit and not only the box;

and then combine (a)/(b) with the audited exclusion of note 132 / 178 / 182, or (c)
directly, to rule the departure out. A global radius bound for the start, or a fully proved
exact rational parabolic witness routed to P, is an acceptable replacement.

Two corrections to the statement, neither a weakening, are retained (stated in full here).
**Correction 1:** `(a) <= (b)` (an exact record is a zero-error approximant). **Correction
2:** the literal exponent `2H+6` is insufficient in space (it *ties* the spatial chain
bound), so the honest target for (b) is an exponent above `C(H, D)`, and no fixed exponent
is known to work (section 2).

## 1. Setting, and the joins by reading

**Setting.** Exact rational start, masses positive rational, `G = 1`, `E < 0` algebraic of
degree at most 8, `L` rational, `NOHIT` with floor `d`, and a last outward leg with no
return: `R(t)` strictly increasing, `R -> infinity`, `R' -> 0`, limiting inner binary
eccentricity `e_inf > 0`. On this leg exactly one inner pair is nearest, the tail is one
visit, and `R` crosses every integer `R >= R0` exactly once
(`r2-hypotheses-at-later-crossings`, sections 1 and 3). Let `X(R)` be the note 132
four-tuple of inner data at the crossing of radius `R`.

**The exclusion.** For each `H >= 1` and `D >= 1` there are `C = C(H, D) > 1` and `R0` with

    dist(X(R), A_{R^H})  >  R^(-C)     for every integer R >= R0,      (Ex)

where `A_N` is the set of real algebraic tuples of entry degree at most `D` and entry
height at most `N`, and `dist` is the max norm. This is (H132) of `r3-grid-approximation`.

**The grid.** `X(R)` lies in a fixed box `[-B,B]^4`, and the common-denominator grid meets
it within `(B+1) R^(-H)` (r3 sections 1 and 2). Absorbing the fixed constant, the box gives
`(Cov_{H-eps})` for every `eps > 0`: distance at most `R^(-(H-eps))`. By Theorem D that
forces `C >= H` (not `C > H`; the constant costs the strictness), so r3's hypothesis
`(CH)`, `C < H`, fails.

Joins by reading (no program checks them; the same list is at the top of the program):

* **J1.** `X(R)`, `Ex(C)`, and the grid exponent: note 132 section 3, through
  `r3-grid` sections 1 to 3 and `r4-exponent-comparison` section 1.
* **J2.** `C(H, D) > 2H+5` (planar), `> 2H+6` (space), and no effective upper bound on `C`:
  `r2-g6-r-ch-exponent-chain` sections 2 and 6.
* **J3.** The form `X(R) = Gamma(M(R)) + O(R^(-1/2))` with a fast phase `M(R)`:
  `r2-g6-r-ch-use-of-degree-and-height-tradeoff`, sections 2 and 3.
* **J4.** A zero-speed departure with `e_inf > 0` is kind P: `LEAF_B.md` node P,
  `CORE-c3-p2` section 1.
* **J5.** Monotonicity of `t -> R^(-t)` for `R > 1`: textbook.
* **J6.** Borel-Cantelli, "a countable union of null sets is null", Hermite-Lindemann:
  textbook, quoted, not formalised; they stand as the named `sorry`s of section 7.

## 2. Exponent compatibility, and why the stated exponent is mis-aimed

**Theorem A (program `an_approximant_refutes_the_exclusion_when_its_exponent_is_larger`).**
Let `App(A)` be "`dist(X(R), A_{R^H}) < R^(-A)` for some large integer `R`". Then `App(A)`
and `(Ex)` with exponent `C` are inconsistent at a common `R` **iff `A >= C`**. Proof: both
hold at `R > 1` only if `R^(-A) > dist > R^(-C)`, i.e. `A < C` (monotonicity, J5); at `A = C`
the strict `App` and `Ex` already contradict. The program shows the `A > C` half only
(`an_approximant_refutes_the_exclusion_when_its_exponent_is_larger`); every conclusion below
uses a strict comparison, so the boundary case does not change them.

So outcome (b) at exponent `A` closes node R **exactly when `A > C(H, D)`**. The lemma fixes
`A = 2H+6`. Consequences, all arithmetic in the program:

* **Planar window.** `C(H, D) > 2H+5`, so `App(2H+6)` refutes `(Ex)` whenever
  `C(H, D) < 2H+6`. Program: `the_inventory_exponent_wins_only_in_the_planar_window`.
* **Spatial insufficiency.** `C(H, D) > 2H+6`, so `A = 2H+6 < C`: `App(2H+6)` does **not**
  refute `(Ex)`. Program: `the_inventory_exponent_loses_in_space`.
* **Small eccentricity is worse.** With the note 182 eccentricity `R^(-1/2-delta)` the
  spatial bound is `C > 2H+7+2 delta`, above `2H+6` for every `delta > 0`. Program:
  `a_smaller_eccentricity_raises_the_spatial_bound`.
* **No fixed exponent is universal.** For any `A > 0` the chain also permits `C = A+1 >
  A`, so `App(A)` is consistent with `(Ex)`. Program:
  `no_fixed_exponent_beats_every_chain_constant`.
* **(a) is a special case of (b).** Program: `an_exact_record_is_a_zero_error_approximant`.

**The correction to the lemma.** Outcome (b) at the fixed exponent `2H+6` is insufficient
in space and only conditionally sufficient in the plane. The correct target is `A > C(H,D)`,
and since `C` is not effective, **no fixed exponent is known to work**.

## 3. Duality: a box/density approximant can never beat the exclusion it forces

Revision 1 said, in prose, that "the box cannot supply" an approximant past `(Ex)`. Here is
the precise statement. Let `S = A_{R^H} ^ box` be the admissible set in the box, and suppose
the box covers at some exponent `a >= 0`:

    (Cov_a)      dist(X, S)  <=  R^(-a)     for every X in the box, all large R.

r3 supplies `(Cov_{H-eps})` for every `eps > 0`, the constant `B+1` being absorbed. The next
theorem is the whole content of the "circularity".

**Theorem D (program `the_cover_puts_the_exclusion_exponent_above_the_cover_exponent`,
`a_cover_approximant_never_beats_a_cover_consistent_exclusion`).** Under `(Cov_a)`:

1. Every `X` in the box satisfies `App(A)` for every `A < a` (take `X` itself, distance
   `<= R^(-a) < R^(-A)`). So the cover supplies approximants up to exponent `a`.
2. `(Ex)` with exponent `C` at any `X` needs `R^(-C) < dist(X, S) <= R^(-a)`, hence
   `C > a`. So the cover forces the exclusion exponent to exceed the cover exponent.
3. Consequently `A <= a < C`: `App(A)` derived from `(Cov_a)` and `Ex(C)` consistent with
   `(Cov_a)` **never conflict**. A box-based approximant ties the exclusion at best.

The program checks the ordering arithmetic in 2 and 3; the passage from the two distance
inequalities to `C > a` is monotonicity of `t -> R^(-t)` (join J5), quoted, not formalised.

This is exactly why the grid route dies and why `(CH)` (`C < H`) cannot hold: `(Cov_{H-eps})`
for every `eps > 0` forces `C >= H`. It also says the fix is not a better use of the box but
a genuine property of the specific `X(R)`: only the dynamics, giving a record special by a
factor `R^(H+6)` past the generic grid spacing, can produce `A > C`.

## 4. Two-sided model independence: (a) and (b) are not fixed by the structure

The prior draft argued that (a) is a "special-`tau`, measure-zero" event. That is not
justified. (The draft is not in the repository, so the reading is restated here in full and
refuted on its own terms; nothing below relies on the draft's text.) The structural form
every read leaf supplies is only

    X(R) = Gamma(M(R)) + rho(R),     |rho(R)| <= R^(-1/2),                (curve)

with `Gamma` the algebraic limit Kepler curve (non-circular, `e_inf > 0`) and `M(R)` a fast
phase. Two models satisfy (curve) and disagree on (a).

**Model (P): (a) holds.** Let `X(R)` be the common-denominator grid point of `Gamma(M(R))`.
It is rational of height at most `R^H`. In the lemma's regime `H >= 1`, the fixed constant
is absorbed by large `R`: `|X(R) - Gamma(M(R))| <= (B+1) R^(-H) <= R^(-1/2)`. So (curve)
holds and `X(R)` is algebraic of degree 1 and height at most `R^H` for **every** `R`:
outcome (a) holds, for all `tau`. (The program checks the pure power step `-H <= -1/2`,
which is true for `H >= 1/2`; the constant is the only reason `H = 1/2` needs care.)
Program: `the_grid_point_lies_inside_the_transverse_slack`.

**Model (N): (a) fails; the curve-restricted (b) fails.** Let `X(R) = Gamma(M(R))` exactly,
i.e. `rho = 0`, also `<= R^(-1/2)`. Since `Gamma` is algebraic with `|Gamma'| >= g0 > 0`,
`Gamma(M(R))` is algebraic iff the phase `M(R)` is the phase of an algebraic point of
`Gamma`, a countable set. For each integer `R` the set of `tau` putting `M(R)` there is
countable, hence null; the union over `R` is null. So for Lebesgue-almost every `tau`, model
(N) **fails (a)**. Moreover, **restricting the approximants to algebraic points of the curve
`Gamma`** (a low-height phase within `R^(-(2H+6))/g0` of `M(R)`), there are `O(R^H)` such
phases (tradeoff section 3: `T = R^(H/2)`, `T^2 = R^H` points of `Gamma`) and each bad
`tau`-set has measure `O(R^(-(2H+6)))`, so the measure is `O(R^(-(H+6)))`, summable
(`the_bad_phase_measure_of_model_n_is_summable`); Borel-Cantelli gives that for a.e. `tau`
only finitely many `R` carry one, so model (N) fails the **curve-restricted** (b). Programs:
`the_phase_avoids_the_algebraic_phases_for_almost_every_tau`,
`the_low_height_approximants_are_summable_for_almost_every_tau`,
`the_two_models_share_the_transverse_slack`.

**Correction (this revision).** The curve count does **not** establish that model (N) fails
the lemma's (b), which allows *any* real algebraic four-tuple of entry degree `<= D` and
entry height `<= R^H`, not only points of `Gamma`. The count of *all* such tuples near a
point is the tradeoff leaf's count, whose Borel-Cantelli threshold is `(D+1)H + 1` (tradeoff
section 5); that threshold exceeds `2H + 6` once `D > 1 + 5/H`, so for `D >= 2` the count
does not settle the lemma's (b) and may even give it (if the low-height roots are
`R^(-(D+1)H)`-dense). So model (N)'s failure of the lemma's (b) is proved only for `D = 1`
(threshold `2H+1 < 2H+6`); for `D >= 2` it is **open**. Everything below is read with this
restriction.

**Theorem M.** Models (P) and (N) satisfy the same structural form (curve) and the same
fast phase; (P) satisfies outcome (a) while (N) satisfies neither (a) nor the
curve-restricted (b) (hence, by the correction above, neither (a) nor the lemma's (b) for
`D = 1`). Hence **(a) is not a consequence of the structural hypotheses, and (b) is not one
in the curve-restricted / `D = 1` sense**; whether (b) is a structural consequence for
`D >= 2` is open. Any argument from r1, the tradeoff leaf and r2 alone is an argument about
(curve), and (curve) does not decide the lemma.

This refutes the prior draft's "special `tau`" reading: the models differ in the transverse term
`rho`, not in `tau` (model (P) holds (a) for *all* `tau`). What (a) needs is not a lucky
phase constant but an algebraic choice of the transverse term, which no reading of the
notes supplies or forbids for the true orbit.

**What this does not settle.** Model (P) and model (N) are structures, not shown to be real
three-body departures. Theorem M shows the *available* structure is insufficient; it does
not show that the *true* `rho(R)` is one or the other. Deciding the true case is exactly the
Diophantine condition below.

## 5. The precise obstruction: the lemma is the Diophantine condition (W)

By Theorems A, D and M, the only surviving content of the lemma is a statement about the
true record's own arithmetic, not the box:

> **(W)** There are `H, D` and, for infinitely many integers `R`, a real algebraic four-tuple
> of entry degree at most `D` and entry height at most `R^H` within `R^(-C(H,D))` of `X(R)`.

By Theorem A with `A = C(H,D)` this **implies** the negation of `Ex(C(H,D))` (it needs the
approximant at infinitely many `R`, one more than the negation's "some `R`"); equivalently it
is the condition that the actual transverse term `rho(R)` be special enough that the record
beats the grid by a factor `R^(H+6)`. It is a Diophantine condition on the departure's own
transcendental data (tradeoff leaf section 5, read). On the phase route its ratio is
`(2H+6)/H = 2 + 6/H > 2`, Liouville-like, so it is generically false (Khinchin, quoted); but
"generically false" is not "false", and Theorem M shows the structure cannot upgrade it to
either answer. **This is the residual, and it is not resolvable from the corpus.**

**Outcome (c) is node R itself.** A first-leg test "of a different shape, using the orbit
and not only the box" would have to supply, by Theorem D, a property of the specific `X(R)`
beyond the cover. The only such property in reach is the flow relation between records —
the fast-phase problem itself. By the third bullet of section 2 and `r4-exponent-comparison`
section 5(c), no note supplies such a test. So (c) is open and equivalent to node R's
exclusion.

## 6. Interface: this is the parabolic-elliptic (kind P) question

A zero-speed final departure with `e_inf > 0` is exactly the parabolic-elliptic final
motion, i.e. **kind P** of `LEAF_B.md` and `general_theorem.chem.py`. So node R's exclusion
of the departure and node P's existence question are one statement. `CORE-c3-p2` section 4,
read: no rational start has been shown to have a parabolic final escape; none has been shown
not to; the generic case is a transcendence question about one analytic function. That
question is (W) here, on the record side. The leaf adds no instance toward deciding it.

## 7. What is shown, what is not; sorries and joins

**Shown in the program (exact arithmetic and logic).** Theorem A and its consequences
(planar window, spatial insufficiency, small-eccentricity bound, no universal exponent, the
nesting `(a) <= (b)`); **Theorem D's ordering arithmetic** (given `(Cov_a)` and `Ex(C)`,
`C > a` and `A <= a < C`; the distance-to-exponent step itself is join J5); **Theorem M's
arithmetic** (model (P) is inside the slack for `H >= 1/2`, the constant absorbed for
`H >= 1`; both models share the slack; the model-(N) bad-phase measure `R^(-(H+6))` is
summable).

**Named `sorry`s (`uv run chemlean --sorries`, four).**

* `the_record_carries_a_free_phase` — the structural form (curve), `tau` free (note 41
  section 2, quoted; tradeoff leaf sections 2-3, read).
* `the_phase_avoids_the_algebraic_phases_for_almost_every_tau` — model (N) fails (a) for
  a.e. `tau` (countable union of null sets; Hermite-Lindemann, quoted).
* `the_low_height_approximants_are_summable_for_almost_every_tau` — model (N) fails (b)
  for a.e. `tau` (Borel-Cantelli, quoted).
* `no_exact_rational_parabolic_witness_is_known` — `CORE-c3-p2` Q1 (read).

**Joins made by reading (no program checks them).** J1 to J6 of section 1; plus

* **J7.** `(a) <= (b)` and the exponent classification of section 2 are retained from the
  prior draft (restated in full); their sources are `r4` sections 1 to 3 and
  `r2-g6-r-ch-exponent-chain` sections 2 and 6.
* **J8.** Models (P) and (N) are structures, not real orbits; Theorem M is a statement about
  the structural form, not about the true flow (stated in section 4).

**Not shown, and not claimed.** That (a), (b) or (c) holds for the true record; that the
departure exists or does not; any rational witness either way; any upper bound on `C(H,D)`;
any closure of node R or M0; that the true `rho(R)` is algebraic or badly approximable.

## 8. Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` node R and P; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md` (r-return) | read |
| `r2-hypotheses-at-later-crossings.md` | read in full |
| `r4-exponent-comparison.md` | read (sections 2, 3, 5) |
| `r2-g6-r-ch-exponent-chain.md` | read (sections 2, 3, 6, 8) |
| `r2-g6-r-ch-alpha-below-one-or-refute.md` | read (sections 0, 1, 5, 6) |
| `r2-g6-r-ch-use-of-degree-and-height-tradeoff.md` | read (sections 2 to 6) |
| `r3-grid-approximation.md` | read (sections 1 to 3, status) |
| `CORE-c3-p2.md` | read (sections 1, 2, 4) |
| `b4-r-return-record-arithmetic.md`, `b4-r-return-r2-sublemmas.md` | read (sibling reductions) |
| `b4-r-return-ap-height-at-records.md` (revision 1) | **not in the repository.** It was a working draft superseded before commit, so its claims cannot be checked from the history; revision 2 states in full everything it relies on. |
| notes 41, 132, 178, 179, 182 | **not read here.** Used only as quoted inside the leaves above. |
| Khinchin; Hermite-Lindemann; Borel-Cantelli | **quoted, not read.** They stand as the named `sorry`s. |

No float run is used as proof. Every number in the program is exact.

## 9. Status

**Reduced.** The lemma's three outcomes are not proved. Revision 2 checks the exponent
arithmetic (Theorem A), states the **cover-exclusion duality** (Theorem D) whose ordering
arithmetic the program checks and whose distance-to-exponent step is the monotonicity join
J5, and adds a **two-sided model independence** (Theorem M) that refutes the prior draft's
"special-`tau`" reading of (a) and shows (a) is not a consequence of the available structure,
and (b) is not one in the curve-restricted / `D = 1` sense (for `D >= 2` the lemma's (b) is
open; section 4, correction). What remains is the precise Diophantine condition (W) on the
true record, which no reading of the notes decides, and outcome (c), which is node R itself.
`strict_closed` is **false**: four `sorry`s and eight read-only joins remain, no case is
dropped, and no `sorry` is hidden.

**What this leaf does not edit.** It does not change any other leaf, note or program; it
supersedes the earlier working draft of itself only.

## Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-ap-height-at-records.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-ap-height-at-records.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-ap-height-at-records.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-ap-height-at-records.chem.py
```

Recorded exactly:

```text
three_bodies/leaves/b4-r-return-ap-height-at-records.chem.py: not finished
(16 theorems; resting 4 on sorry, 12 on assumptions)
```

`--sorries` lists exactly the four of section 7. `ruff check` and `ruff format --check`
pass. No full test suite and no `--sorries` on `general_theorem.chem.py` were run: no
shared file was changed.
