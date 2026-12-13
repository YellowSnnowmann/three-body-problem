# b6-focus-r-claim-w-a2: Claim (W), the noncircular departure approximant

Independent attempt 2/3 on the exact child **claim-w of parent R**. The child as
given: *supply Claim (W) — the noncircular departure arithmetic approximant at the
exclusion exponent.* The parent's task text calls it "essentially the route target,
not a minor arithmetic lemma".

**Status: stuck, with a precise blocker.** Claim (W) is not proved and, on the
evidence here, cannot be proved from the established inputs: it is a Diophantine
statement about the departure's own phase constant `tau`, which note 41 says is not
in the limit data, and a Borel–Cantelli model shows the good set of phases is null.
No counterexample to (W) for the *true* orbit is constructed (the orbit is unknown);
what is shown is that (W) does not follow from the established description, together
with the exact exponent bookkeeping for every case. `strict_closed = false`.

Files: this note and [the checks](b6-focus-r-claim-w-a2.chem.py)
(`uv run chemlean` and `--sorries` print `ok (22 theorems; resting 19 on assumptions)`,
**no sorry**). Everything checked is exact rational or linear-exponent arithmetic.

## 0. The exact child, with all quantifiers

Setup from [r-node](b4-x-integration-r-node.md) sections 1 and 6, [note 132](../notes/132-b-integer-crossings.md),
[r1](r1-parabolic-asymptotics.md). Planar (the spatial form is the same), `G = 1`,
positive rational masses, negative algebraic `E`, algebraic `L`, positive floor `d`,
NOHIT. A **zero-speed departure** is `R -> infinity`, `R' -> 0` with the third body
leaving and the inner pair settling. Positive-speed escapes (`v_inf > 0`, case F2)
are excluded by the parent. The zero-speed leg splits into

* **noncircular**: `e_inf > 0` (a genuine limit ellipse), the case of this child;
* **circular**: `e_inf = 0`, which is **Statement P** and outside this child.

For each integer radius `R` let `X(R) = (q·e, q·Je, u·e, u·Je)` be the note-132
four-tuple, in the compact box `[-B,B]^4`. Let `A_N` be the real algebraic
four-tuples of entry degree `<= D` and entry height `<= N` (note 123/132 height).
Let `C(H,D) > 2H + 5` (plane), `> 2H + 6` (space) be the note-132 exclusion
exponent: `Ex(C)` is "`dist(X(R), A_{R^H}) > R^-C` for all large integer `R`".

**Claim (W).** There are integers `H >= 0`, `D >= 1` such that

> `dist(X(R), A_{R^H}) < R^(-C(H,D))` for infinitely many integers `R`.

The child is exactly the noncircular statement; the circular case is P.

The program checks three structural facts about the case split. A zero-speed leg is
noncircular or circular, exclusively (Part A). The noncircular limit has
`0 < e_inf < 1`, hence `1 - e_inf^2 > 0`: a genuine ellipse, the phase map is
injective and `Gamma'` never vanishes (this is what lets the count below be applied
to one coordinate). A fixed algebraic phase costs no height (`R^0 = 1`).

## 1. Sources, and read status

"My" = read in this worktree this session. Files used only as quoted are marked.

| Source | Status |
| --- | --- |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) and its program | **read in full** — parent R, the exponent dichotomy, the route circularity, the three sorries |
| [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) | **read in full** — (W) in record coordinates, outcomes (a)/(b)/(c) |
| [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) | **read in full** — `X(R) = Gamma(M(R)) + O(R^-1/2)`, the count threshold |
| [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md) | **read in full** — `(CH)` equivalence, grid sharpness |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | **read in full** — `C(H) > 2H+5`, `p` ineffective |
| [r4-exponent-comparison](r4-exponent-comparison.md) | **read in full** — ratio-1 obstruction, (AP), the `D >= 2` caveat |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | **read in full** — limits, rates, genuine ellipse |
| [r3-grid-approximation](r3-grid-approximation.md) | **read in full** — grid bound, height |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read in full** — the insensitivity impossibility |
| notes [132](../notes/132-b-integer-crossings.md), [41](../notes/41-b-matched-limits.md), [182](../notes/182-b-small-spin-transition.md) | **read in full** |
| notes 125, 130, 131, 178, 179, 180, 181 | **not read as files**; used only as quoted inside the leaves above |
| Chazy, McGehee, Marchal–Saari, Khinchin–Groshev, Borel–Cantelli, Weil height | **not read**; standard, named only where a step uses them |
| `chemlean/docs/specs/language.md`, `every-case.md`, `cases.md` | **read** |

Joins made by reading, not checked by any program (named J in the program header):

* **J1.** Node R is per-start and, inside the B subtree, has F2 (positive-speed) and
  circular escapes removed; the residue is the zero-speed noncircular departure. A
  reading of `LEAF_B.md` row R and r-node sections 1 and 8.
* **J2.** Note 132's `Ex(C)` is a **necessary** condition on a crossing meeting the
  first-leg hypotheses; `C(H) > 2H+5` (plane) and `> 2H+6` (space) from the chain.
* **J3.** `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`,
  `t(R) = c R^(3/2) + c1 R^(1/2) + ... + tau`, and `tau` is not in the limit data
  Z = (e,h,s,A) (note 41 section 2: "there is no binary phase in Z").
* **J4.** `Gamma` is an algebraic curve over the limit field and is injective with
  `|Gamma'| > 0` in the noncircular case (r2-g6 section 3, r1 part (b)).
* **J5.** The count of algebraic numbers of degree `<= D` and height `<= N` is
  `O_D(N^(D+1))`; Borel–Cantelli and the mean value theorem are standard.
* **J6.** Monotonicity of `t -> R^-t` for `R > 1`.
* **J7.** The grid bound of r3 sections 1–2: every `X` in `[-B,B]^4` is within
  `(B+1) R^-H` of a rational tuple of height `<= R^H`.
* **J8.** r7's insensitivity theorem: a property of a set closed under countable
  change cannot separate the rational starts from a general countable set.

## 2. What is proved, and the exact boundary

**Theorem 2.1 (boundary; checked, `the_boundary_case_a_equal_to_c_conflicts`,
`the_three_radius_cases_are_exhaustive`).** With `R > 1` and exponents `A, C > 0`:
`App(A)` (`dist < R^-A`) and `Ex(C)` (`dist > R^-C`) conflict at a common `R` iff
`A >= C`. Claim (W) is the case `A = C(H,D)`, the **boundary `A = C`**. At that
boundary the conflict is strict: `dist < R^-C` and `dist > R^-C` cannot both hold.

**Theorem 2.2 (strict versus weak; checked,
`a_strict_approximant_is_also_a_weak_one`,
`the_strict_approximant_forbids_the_exclusion_at_the_same_radius`,
`at_the_exact_radius_neither_the_strict_approximant_nor_the_exclusion_holds`).**
`dist < R^-C` implies `dist <= R^-C` and forbids `dist > R^-C`. At `dist = R^-C`
both the strict approximant and the strict exclusion fail. So the **weak** failure
of the exclusion (`dist <= R^-C` infinitely often) is strictly weaker than Claim
(W) at the boundary radius. This is the precise sense in which (W), not `¬Ex`, is
the statement node R needs: (W) gives the contradiction through Theorem 2.1, while
`¬Ex` alone need not.

**Corollary 2.3.** If Claim (W) holds, then `Ex(C(H,D))` is false, so the departure
is absent by the parent's Theorem 3.4. The converse does not follow at the boundary.
This is the whole route-target circularity, now at the exact boundary.

## 3. The exponent arithmetic, all cases (checked)

The program checks each exponent inequality exactly; no float is used.

* **Chain above the height.** `C > 2H + 5 > H` for every `H >= 0`
  (`the_chain_bound_is_above_the_height`).
* **Grid never reaches it.** `H < 2H + 5`, so the box's `App(H)` never conflicts
  with `Ex(C_chain)` (`the_grid_exponent_never_reaches_the_chain_exclusion`).
* **Slope one never reaches it.** Any expansion in `R^(-1/2)` has
  `A <= H + 1/2 < 2H + 5 <= C` (`any_slope_one_approximant_stays_below_the_chain`).
* **Degree raises the count threshold.** The count threshold is `(D+1)H + 1`, and
  `(D+1)H + 1 >= 2H + 1` for `D >= 1`
  (`the_degree_bound_raises_the_count_threshold`).
* **Degree one is settled.** `2H + 1 < 2H + 5 <= C`, so at `D = 1` the count is in
  its summable regime (`rational_approximants_at_the_chain_exponent_are_a_thin_set`).
* **Every degree `D` has a settled window.** The bad-set exponent is `(D+1)H - C`;
  the sum over `R` converges exactly when `(D+1)H - C < -1`, i.e. `C > (D+1)H + 1`.
  Above it the count settles; at or below it the count does not
  (`the_degree_d_count_is_settled_exactly_above_its_threshold`).
* **The chain forces `D = 1` into the settled regime.** `C > 2H + 5` gives
  `2H - C < -5 < -1` and `C > 1`
  (`the_chain_exponent_is_in_the_settled_regime_at_degree_one`).
* **Monotonicity in `D`.** `A_N(D-1) ⊆ A_N(D)`, so the exclusion at degree `D`
  implies it at every smaller degree; a longer degree bound never makes the
  exclusion easier (`the_exclusion_is_monotone_in_the_degree_bound`).

The case split is exhaustive. `e_inf = 0` is P (excluded here); `e_inf > 0` is this
child. Within the child, `D = 1` is settled (generically false, §4); `D >= 2` is
settled when `C > (D+1)H+1` and open when `C <= (D+1)H+1`; `H` is free but
`C > 2H+5 > H` always.

## 4. The adversarial search: (W) is not a consequence of the inputs

The child is not a minor arithmetic lemma, so the first job is to ask whether it
could be *false*, or at least not provable. I did not find a counterexample to (W)
for the true orbit (that would require knowing the orbit). What I can show is that
(W) does **not** follow from the established inputs, and that the only exact routes
reduce to the same unknown.

**Model (r2-g6 section 5, restated).** Replace the leading part of the record by
`X_R(phi) = Gamma(phi + m_R)`, with `Gamma` injective of class `C^1`,
`|Gamma'| >= g0 > 0`, and `m_R = n_inf c R^(3/2) + ...` the known part of the phase;
`phi` is the free offset (`tau` plus the deterministic correction). Fix `H, D`.
For a candidate algebraic tuple in `A_{R^H}`, work in one coordinate `j` with
`|Gamma_j'| >= g0/2`. If `|X_R(phi)_j - a_j| <= R^-C` then the mean value theorem
puts `phi` in an interval of length `O(R^-C / g0)`. There are `O_D(R^{(D+1)H})`
values of `a_j`. So the set of bad `phi` at radius `R` has measure at most

    c_D R^((D+1)H - C).                                          (4.1)

By Borel–Cantelli, if `(D+1)H - C < -1` then, for Lebesgue-almost every `phi`, only
finitely many `R` are bad. **This is an exact negative statement about the model,
not about the one departure.** The threshold arithmetic is checked
(`the_degree_d_count_is_settled_exactly_above_its_threshold`); the cover and the
Borel–Cantelli step are standard (J4, J5).

**Consequence at degree one.** For `D = 1`, `(D+1)H - C = 2H - C < -5 < -1` for
every `H >= 0` and every admissible chain `C > 2H+5`. So for almost every offset
`phi`, Claim (W) at degree one fails. This is the exact "generic falsehood" of (W)
at `D = 1`.

**The `D >= 2` fork (r4 section 5(b), requoted).** For `D >= 2` the threshold
`(D+1)H+1` can exceed the chain lower bound `2H+5`; then (4.1) is not summable and
the count does not settle it. Two things are true and neither is a proof of (W):

* If a **box-uniform** approximant held at some `(H,D)` with
  `C(H,D) < (D+1)H+1` — some algebraic tuple within `R^-C` for *every* `X` in the
  box — then `Ex(C(H,D))` would fail at every `X` (checked as the pincer
  `a_uniform_approximant_at_the_exclusion_exponent_would_refute_the_exclusion`).
  Note 132's exclusion and a box-uniform (W) at the same `(H,D)` cannot both hold.
* Whether the true record falls in the unsettled window depends on the actual
  `tau` and on the sub-`R^-1/2` corrections, which the notes do not determine.

So (W) can only be true at `D >= 2` by a genuine Diophantine property of the
departure, or false by the same property with the opposite sign. The count gives no
existence.

**The invariable-parameter argument (precise blocker, by hand).** The established
inputs — r1's limits and rates, note 41's data `Z = (e,h,s,A)`, the compact box, and
note 132's hypotheses — are all invariant under changing the phase constant `tau`
(note 41: there is no binary phase in `Z`; r2-g6 Claim 2.1). Claim (W) is not
invariant: (4.1) shows the set of offsets for which it fails at `D = 1` has full
measure in the model. Therefore no proof that uses only those inputs can establish
(W). This is the same shape as r7's impossibility: a property that cannot see a
parameter cannot decide a question that depends on it. The parameter here is `tau`
(and the sub-`R^-1/2` trace of the record), not a measure class.

## 5. The alternative exact routes, and why each fails

The task asks, if no counterexample, for an alternative exact proof route. Three
were tried; all reduce to the same unknown.

1. **The record is itself algebraic** (`X(R) ∈ A_{R^H}` for all large `R`).
   Outcome (a) of [record-arithmetic](b4-r-return-record-arithmetic.md) section 6.
   This holds at a first launch (algebraic limit data), and is the only known exact
   source. At later crossings `X(R)` is a value of the flow through the phase
   `M(R)`, which is transcendental in general (Hermite–Lindemann at an algebraic
   point of `Gamma`); no algebraic record is known. Not available for node R.
2. **One fixed algebraic point of `Gamma`** (e.g. the pericentre phase). Since a
   fixed phase costs no height (`R^0 = 1`, Part A), if the phase `M(R)` came within
   `R^-C` of that phase for infinitely many `R`, then (W) would hold with `H = 0`.
   But the target `R^-C` is summable (`C > 2H+5 >= 5 > 1`; checked
   `a_fixed_algebraic_point_route_still_needs_a_summable_phase_target`), so in the
   model with a free offset this is again a finite-hit event. The route needs the
   same Diophantine input.
3. **A slope-one expansion in `R^(-1/2)`.** At best `A <= H + 1/2 < 2H + 5 <= C`
   (`any_slope_one_approximant_stays_below_the_chain`); and by r2-g6 the expansion
   does not exist anyway (`X(R)` carries the fast phase). No gain.
4. **An effective clock order / a different exclusion.** This is not a route to
   (W): it changes `C(H,D)`, and `C` is not effective (r2-g6 section 6). It cannot
   make `C` fall below `H` (r4 Theorem A / r3), and it does not produce approximants.

The summability arithmetic behind route 2 is checked exactly: the telescoping bound
`1/R^2 <= 1/(R(R-1))` for `R >= 2`
(`the_square_reciprocal_is_at_most_the_telescoping_term`) and the first thirty
partial sums of `sum 1/R^2` below two
(`the_first_thirty_partial_sums_of_the_square_reciprocals_stay_below_two`). The
general `s > 1` convergence is standard (J5–J6) and is checked as the exponent
inequality `-(C) < -1` (`the_shrinking_target_has_a_finite_expected_hit_count`).

## 6. The precise blocker

**B1 (phase).** Claim (W), at every degree including the settled `D = 1`, is a
Diophantine approximation condition on the departure's phase constant `tau` (and its
sub-`R^-1/2` corrections). `tau` is fixed by the start but is not a function of the
limit data (J3, note 41), and no source gives a bound or an arithmetic property of
it. The model (4.1) shows the good set of `tau` is null at `D = 1`.

**B2 (degree).** At `D >= 2` the count threshold `(D+1)H+1` can exceed the chain
lower bound, so the count is silent. A box-uniform approximant there would refute
note 132's exclusion at that `(H,D)`; a pointwise one would be the same phase
property as B1. Either way the notes do not decide it.

**B3 (circular case).** `e_inf = 0` is Statement P, not this child; it is a separate
open core (r-node section 5).

**What would close the child.** Any one of: (i) an exact algebraic formula for
`X(R)` at later crossings (unavailable); (ii) a new Diophantine theorem placing the
orbit's `tau` in the good set for infinitely many `R` (a genuinely new input about
the rational start, beyond the limit data); (iii) a dynamical argument that the
departure cannot occur at all (that is node R itself, not a step toward it). None is
in the notes, and this attempt found no fourth route.

## 7. What is shown, and what is not

**Shown (checked in chemlean, 22 theorems, no sorry).** The noncircular/circular
split and the genuine ellipse; the boundary `A = C` and the strict/weak separation;
the exponent arithmetic for the chain, the grid, slope one, the degree count
threshold, the degree-one settled regime, monotonicity in `D`; the summability
arithmetic; the pincer showing a box-uniform approximant would refute the exclusion;
and the fixed-point route's summability requirement.

**Shown by hand.** The model (4.1) with the cover and Borel–Cantelli step; the
invariable-parameter argument that (W) is not implied by the established inputs; the
failure of the three alternative exact routes.

**Not shown, and not claimed.** That (W) holds or fails for the true orbit; that any
rational start is a zero-speed noncircular departure; any upper bound on `C(H,D)`;
the value of `tau`; any closure of node R. No sibling leaf or proof is edited. The
child is the route target, and this attempt confirms it is not a smaller arithmetic
step.

## 8. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-claim-w-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-claim-w-a2.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-claim-w-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-claim-w-a2.chem.py
```

Results (run 2026-12-13 in this worktree):

```text
b6-focus-r-claim-w-a2.chem.py: ok (22 theorems; resting 19 on assumptions)
b6-focus-r-claim-w-a2.chem.py: ok (22 theorems; resting 19 on assumptions)
All checks passed!
1 file already formatted
```

`--sorries` lists **no sorry**: there is no `sorry(` in the program. The 19 "on
assumptions" are the `given(...)` hypotheses, not missing steps. No float is used.
`general_theorem.chem.py --sorries` was **not** run: no file it depends on changed,
and this leaf edits nothing outside its own two files.
