# M1-EXTRACT-P2: mechanical micro-ledger for child P2 under parent P

Parent **P** = "Recognize a final zero-speed escape" (OPEN, `LEAF_B.md`). Child **P2** =
"Certify equality at the escape threshold" (§P, row P2): *the actual crossing state is usually
known only by approximation; prove the radial speed equals the critical value of note 16, or give
another proof of departure with speed tending to zero; narrow brackets do not prove equality.*
The child leaf is
[b4-p-parabolic-b2-computable-separation-equivalence.md](b4-p-parabolic-b2-computable-separation-equivalence.md)
and its program. Read: that leaf and program in full; [LEAF_B.md](../../LEAF_B.md) rows P, P1, P2,
P3; the header and joins section of [r2-g5-p2](r2-g5-p2-open-searches-halt-off-sigma.md) (the S1
dependency); the header of [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) (the
superseded sibling); and chemlean `docs/specs/language.md` / `every-case.md`. **Note 16 (H16) was
not read.** No program was written or edited. The existing child program was run read-only
(`uv run chemlean` and `--sorries`): exit 0, "29 theorems; resting 5 on sorry, 22 on assumptions",
`--sorries` lists exactly the three named inputs below.

**What P2's leaf claims.** A reduction, not a decision: on the rational section domain `D_sec`,
`Z_sec` is decidable **iff** a computable separation function `phi` exists (Theorem L1), with a
Post/Certificate corollary, an arithmetic-hierarchy upper bound, a sharpness instance (Theorem O),
and a global form on `D_glob`. `strict_closed` is **false**. This ledger splits that claim into
one elementary obligation per row and marks which rows are inside a mechanical check and which are
outside it. **No self-declared strict closure.** The eligible rows are conditional rational
algebra only; by themselves they do **not** close P2.

**Method.** Every eligible row is a self-contained implication over scalars with exact hypotheses
and one proof step, of the kind chemlean's `unknown` + `given` + `show` already checks in the child
program (each row names the theorem that checks it). No new or lax rule is proposed. A row is
**dropped** when it needs one of: A06 (an integral / FTC), A15 (trigonometric derivative at a
symbolic angle), wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis (limits, Archimedean choices, topology, computability), or numerical /
finite-model evidence. Nothing in child P2 uses A06, A15 or wave-integral composition; the leaf is
computable analysis of a rational scalar cut, so no dropped row rests on them.

## The claim, decomposed (case coverage)

- **Lemma A arithmetic** (the computable cut): a rational bracket around `v*` gives an
  `e`-approximation. Rows P2-01..P2-04. Covers the bracket, its midpoint, and the passage from a
  `v*`-approximation to a `Delta`-approximation.
- **Step B (separation ⇒ decidable)**: threshold `|A| < phi/2`. The three exhaustive cases of
  `Delta` under a separation are `Delta = 0`, `Delta >= phi`, `Delta <= -phi`. Rows P2-05, P2-06,
  P2-07 cover them.
- **Step C (decidable ⇒ separation)**: `phi = |A| - e` off the search. Both sign branches of the
  first `|A_n| > 2^-n`: `A > e` and `A < -e`. Rows P2-08, P2-09.
- **Nonzero witness (co-c.e. half)**: both signs. Rows P2-10, P2-11.
- **Hierarchy arithmetic** (`y = 0` Pi^0_1, `y != 0` Sigma^0_1): the two directions of `y = 0`
  (rows P2-12..P2-14), the two finite witnesses of `y != 0` (rows P2-15, P2-16), and the reverse
  triangle that unites the sign cases (P2-17).
- **J6 / global arithmetic**: the Lipschitz modulus. Rows P2-18, P2-19.
- **Theorem O arithmetic**: the diagonal inequality only. Row P2-20.
- Everything else in the leaf — S1, the dovetail existence, the effective machines, Post, C1, the
  `Pi/Sigma` levels, `W` as `Sigma^0_2`, Theorem O (a)(b)(c), the global form — is **dropped**,
  with its reason in the dropped section.

## Eligible ledger (dependency order)

| id | exact hypotheses | exact conclusion | one proof step | checked by |
|---|---|---|---|---|
| P2-01 | `p < vs`, `vs < q`, `q - p <= e` | `abs(vs - p) <= e` and `abs(vs - (p+q)/2) <= e` and `q - p > 0` | `vs - p` lies in `(0, q-p)`; the midpoint error is at most `(q-p)/2`; `p < vs < q` gives `q-p > 0` | `a_bracket_strictly_containing_vstar_approximates_it` |
| P2-02 | `p < vs`, `vs < q`, `q - p <= e/2`, `e > 0` | `abs(vs - (p+q)/2) <= e` | midpoint error `<= (q-p)/2 <= e/2 < e` | `the_midpoint_of_a_half_width_bracket_has_the_wanted_error` |
| P2-03 | `p < q`, `q - p <= e` | `p < (p+q)/2` and `(p+q)/2 < q` | the average of two distinct reals lies strictly between them | `the_bracket_midpoint_is_strictly_inside` |
| P2-04 | `Delta = v - vs`, `An = v - A`, `abs(vs - A) <= e` | `abs(Delta - An) <= e` | substitute: `Delta - An = (v - vs) - (v - A) = A - vs`, so `abs(Delta - An) = abs(vs - A)` | substitution (adds the `v`-shift to P2-02) |
| P2-05 | `phi > 0`, `abs(Delta - A) <= phi/3`, `Delta = 0` | `abs(A) <= phi/3` and `phi/3 < phi/2` | `abs(A) = abs(A - Delta) <= phi/3`; `phi/3 < phi/2` since `phi > 0` | `a_zero_delta_gives_a_small_approximation` |
| P2-06 | `phi > 0`, `abs(Delta - A) <= phi/3`, `Delta >= phi` | `A >= 2*phi/3` and `2*phi/3 > phi/2` | `A >= Delta - phi/3 >= phi - phi/3 = 2*phi/3`; then `2*phi/3 > phi/2` | `the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third` |
| P2-07 | `phi > 0`, `abs(Delta - A) <= phi/3`, `Delta <= -phi` | `A <= -2*phi/3` and `-2*phi/3 < -phi/2` | `A <= Delta + phi/3 <= -phi + phi/3 = -2*phi/3`; then `-2*phi/3 < -phi/2` | `the_threshold_half_phi_separates_zero_from_minus_phi_when_error_is_a_third` |
| P2-08 | `e >= 0`, `abs(Delta - A) <= e`, `A > e` | `phi = A - e` satisfies `phi > 0` and `Delta >= phi` | `phi = A - e > 0`; `Delta >= A - e = phi` | `the_separation_value_taken_from_a_search_is_positive_and_below_delta` |
| P2-09 | `e >= 0`, `abs(Delta - A) <= e`, `A < -e` | `phi = -A - e` satisfies `phi > 0` and `-Delta >= phi` | `phi = -A - e > 0`; `Delta <= A + e` gives `-Delta >= -A - e = phi` | `the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta` |
| P2-10 | `e >= 0`, `Delta - A <= e`, `A - Delta <= e`, `A > e` | `Delta != 0` | `Delta >= A - e > 0`, so `Delta != 0` | `a_positive_approximation_beyond_its_error_proves_delta_nonzero` |
| P2-11 | `e >= 0`, `Delta - A <= e`, `A - Delta <= e`, `A < -e` | `Delta != 0` | `Delta <= A + e < 0`, so `Delta != 0` | `a_negative_approximation_beyond_its_error_proves_delta_nonzero` |
| P2-12 | `e >= 0`, `abs(y - a) <= e`, `y = 0` | `abs(a) <= e` | `abs(a) = abs(a - y) = abs(y - a) <= e` | `a_zero_value_forces_a_small_approximation` |
| P2-13 | `e >= 0`, `y - a <= e`, `a <= e` | `y <= 2*e` | `y <= a + e <= 2*e` | `small_approximations_for_every_step_force_zero_upper` |
| P2-14 | `e >= 0`, `a - y <= e`, `-a <= e` | `-y <= 2*e` | `-y <= e - a <= 2*e` | `small_approximations_for_every_step_force_zero_lower` |
| P2-15 | `e >= 0`, `abs(y - a) <= e`, `y > 2*e` | `a > e` | `a >= y - e > 2*e - e = e` | `a_value_strictly_above_twice_the_error_forces_a_positive_approximation` |
| P2-16 | `e >= 0`, `abs(y - a) <= e`, `y < -2*e` | `a < -e` | `a <= y + e < -2*e + e = -e` | `a_value_strictly_below_minus_twice_the_error_forces_a_negative_approximation` |
| P2-17 | none (`y`, `a` arbitrary reals) | `abs(a) >= abs(y) - abs(y - a)` | reverse triangle: `abs(y) = abs(a + (y-a)) <= abs(a) + abs(y-a)` | `the_two_sign_cases_are_the_two_approximation_witnesses` |
| P2-18 | `L > 0`, `e > 0` | `e/L > 0` and `L * (e/L) = e` | divide by the positive `L`; invert the division | `the_lipschitz_modulus_maps_the_error_e_to_the_error_e` |
| P2-19 | `L > 0`, `e > 0`, `abs(v1 - v2) <= L*abs(d1 - d2)`, `abs(d1 - d2) <= e/L` | `abs(v1 - v2) <= e` | `abs(v1 - v2) <= L*abs(d1 - d2) <= L*(e/L) = e` | `a_lipschitz_bound_and_a_close_pair_give_a_close_value` |
| P2-20 | `u > 0`, `u < r`, `f > 0`, `f <= 1/2` | `u * f < r` | `u*f <= u/2 < u < r` | `the_diagonal_beats_the_separation_value` |

All twenty rows are exact rational/order implications; each is already checked by the child program
(`uv run chemlean ...chem.py` exit 0). They are the *only* mechanical content of the child's claim.

## Dropped pieces, and why each is ineligible

| id | piece of the child's claim | ineligibility |
|---|---|---|
| D1 | **S1**, the open-searches interface: `TURN_s(d,.)`, `FAST_s(d,.)` computable and halting exactly on `(0, v*)` and `(v*, vmax]` for a single `v*` (H16(a+), H16(c), J1, J3, J5) | unproved read-only join (named `sorry`; hand proof H16 under review). It is the child's standing hypothesis, not an obligation of it. |
| D2 | **Lemma A existence**: "a rational pair `p < v* < q` with `q - p <= 2^-(n+1)` exists and the dovetail reaches it" | unproved read-only join (J-b) + density of `Q`; uses S1's halting sets. Not elementary: an existence/density claim, not a finite implication. |
| D3 | **S1 extraction**: "`TURN(d,p)` halts ⇒ `p < v*`", "`FAST(d,q)` halts ⇒ `v* < q`" | read-only join S1 (the exact halting sets). Only the scalar consequence is kept in P2-01/P2-02. |
| D4 | **Computability of `v*`**, uniformity in `d`; the machine taking `d` as rational input | external analysis (computability of reals). Not a scalar implication. |
| D5 | **Step B machine**: choose `n` with `2^-n <= phi/3`, compute `phi(x)` and `A_n(x)`, halt on every input, answer by `abs(A) < phi/2` | external analysis (Archimedean choice + computability of `phi`, `A_n`). The three arithmetic threshold cases are retained as P2-05..P2-07. |
| D6 | **Step C construction**: search the least `n` with `abs(A_n) > 2^-n`, halts because `Delta != 0` | external analysis (Archimedean search + computability). The value arithmetic is retained as P2-08/P2-09. |
| D7 | **Theorem L1** itself and its promise form ("halts on `P`") | structural / computability: it is the assembly of D2, D5, D6 on S1. A desired conclusion, not a proved elementary step. |
| D8 | **Lemma P (Post's theorem)** and the 9-point finite dovetail model `the_post_dovetail_decides_each_state` | cited mathematical source (textbook J-a) + unproved read-only join; the finite model is finite-model evidence for a general cited theorem, not the theorem. |
| D9 | **Corollary C1**: certificate scheme ⇔ decidable ⇔ separation | depends on Post (D8) and c.e. reasoning; recursion theory, not elementary. |
| D10 | **`D_sec` decidable** via the note-16 description of `K`, and the `v <= 3/sqrt(S) ⇔ v^2 S <= 9` test | unproved read-only join (H16's `K` description was not read) + square-root order equivalence, not a rational implication. |
| D11 | **`Delta = 0` is Pi^0_1, `Delta != 0` is Sigma^0_1** as hierarchy levels | external analysis (limits: `forall n abs(y) <= 2*2^-n ⇒ y = 0`; Archimedean for the `exists n`) + recursion theory. The arithmetic witnesses are retained as P2-12..P2-17. |
| D12 | **`W` is `Sigma^0_2`** (upper bound), through `Z = P` | unproved read-only join (J-h / (J-Z)) + crossing-state existence + recursion theory. |
| D13 | **Theorem O (a)**: computable `v*`, c.e. sign sets, exact halting interface | external analysis / computability (halting-index construction). Only its arithmetic fragment is kept as P2-20. |
| D14 | **Theorem O (b)**: `Z_O` co-c.e. but not c.e., hence not decidable | cited mathematical source (Turing's `Sigma^0_1`-completeness of `K`, J-g) + reduction to `N \ K`. |
| D15 | **Theorem O (c)**: no computable separation exists | cited mathematical source (Kleene's recursion theorem, J-e) + diagonal construction. P2-20 is only its arithmetic core, not the theorem. |
| D16 | **Theorem O band / finite models**: `the_model_value_stays_inside_the_band`, `the_graph_point_off_the_special_set_is_a_rational_point` | numerical / finite-model evidence (a 9-point stand-in for `K`), not a proof of the general construction. |
| D17 | **Theorem L1-glob** (global form on `D_glob`) | unproved read-only joins S2 and S3 (named `sorry`s) plus D5/D6. |
| D18 | **J-d extension**: computable-at-rationals with a computable modulus extends to computable points of `K` | external analysis (Archimedean choice of `n'`, limits) + read-only density join. |
| D19 | **S2** (uniform computability of the `k`-th crossing state) and **S3** (J6: computable Lipschitz constant for `v*`) | unproved read-only joins (named `sorry`s; S3 = H16(e),(f), H16 unreviewed). Their *arithmetic* use is kept as P2-18/P2-19; the existence of the bound is dropped. |
| D20 | **Open existence half** (a rational start in `Z_sec`, or none) and **strictness** of the `Sigma^0_2` level | external analysis / open: not an obligation of the reduction's proof; untouched by the leaf. |

**Explicit check against the forbidden categories.** No obligation here requires A06 (an integral or
FTC), A15 (a trigonometric derivative at a symbolic angle), or wave-integral composition: this
child is computable analysis of a rational scalar cut and contains no integral and no trig step.
The dropped rows D1-D20 exhaust the rest of the child's claim; each is tagged with the category
that excludes it.

## What this reduces to

The mechanical part of P2 is exactly P2-01..P2-20: conditional rational algebra, already checked by
current chemlean. They do **not** close P2 and do **not** certify equality at the escape threshold.
What remains, and blocks the parent P, is non-mechanical: S1 (the open searches and the graph
`Sigma`, H16 unreviewed), and, for the global form, S2 and S3. The reduction is tight in the sense
of Theorem O, but Theorem O is a cited-source recursion-theory result and is dropped here. Hence
`strict_closed` stays **false**; this ledger claims no closure.
