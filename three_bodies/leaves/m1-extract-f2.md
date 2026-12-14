# m1-extract-f2: mechanical micro-ledger for child F2 under parent F

Date: 2026-12-14. Read-only extraction. No proof program was written and no existing file was edited.
No node is declared closed, and nothing here claims strict closure.

Child **F2** is the inventory row in [m1-micro-inventory.md](m1-micro-inventory.md): markdown
`b4-f-foundations-three-kinds-and-search-joins.md`, program
`b4-f-foundations-three-kinds-and-search-joins.chem.py`. Its claim is the three-kinds theorem
`what_goes_on_for_ever_is_one_of_three_kinds` and the fate search of `any_start`, supplied through
the joins r17 (top of `fact_what_is_left`), r18 (`any_start`, `the_loner_is_found`,
`for_ever_escapes`) and r19 (`tree_escapes_sooner`, `tree_pair_alone`). The leaf reports no `sorry`;
it keeps `strict_closed = false` because what remains is the model-to-code reading of Python, the
modelling `given`, and joins inherited from called parents.

Sources read for this ledger: the two b4 files in full; for blocker context only,
[b6-focus-f-f2.md](b6-focus-f-f2.md) sections 7-8 (the twelve canonical F2 code/read joins and the
missing refinement rule), [m1-micro-inventory.md](m1-micro-inventory.md) (the F2 row), and chemlean
`docs/specs/language.md`, `every-case.md`, `cases.md` (the `show`/`given`/`lasts`/`change`/case
constructs). No other leaf was read in full.

## The eligibility rule used

A piece is an **eligible obligation** only when it is a self-contained implication whose hypotheses
are the exact antecedents of one elementary step and whose conclusion is not among its hypotheses.
The step must be one current chemlean construct or one finite normalization: polynomial/rational
algebra, order arithmetic, a substitution, a finite case split, `change` on declared rates, or
`lasts` on declared rates. Explicit geometric hypotheses are allowed only when they are the exact
antecedents of such an implication. Nothing requiring A06 (definite integral / FTC2), A15 (symbolic
trigonometry), a wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence is eligible.

The b4 program's `given(j2 == R**2 * B - u**2)` is **not** carried as a hypothesis below: the
Lagrange identity is the obligation F2-03. Likewise the arm length, the quadratic root bound and the
projection inequalities are stated as conclusions, never assumed.

## Coverage of the child's claim

| source item | disposition | IDs |
| --- | --- | --- |
| J17.1 vector calculus behind `R''` and the spin | eligible | F2-01, F2-02, F2-03, F2-04, F2-05, F2-06 |
| J17.1 four exact rational samples | dropped: numerical evidence | D01 |
| J17.1 pull is `G M/R^2`, `Y''.N = -g` as Newton's law | dropped: cited source / modelling `given` | D02 |
| J17.2 same `Phi` object across two theorems | eligible `Phi` rate only; object identity dropped | F2-07, D03 |
| J17.2 `C = 6 K rho + jm^2`, `K = G M` matching | dropped: read-only join | D04 |
| J17.3 far body stays beyond a passed size | eligible monotone half; unboundedness read dropped | F2-08, D05 |
| J17.4 two cases cover every time | eligible | F2-09, F2-10 |
| J17.5 three-kind partition | eligible Boolean core; naming and `E=0` dropped | F2-11, D06, D07 |
| J18.1 tests read `run.now()` | dropped: read-only join | D08 |
| J18.2 one `near` passed to three tests | unit conversion eligible; object identity dropped | F2-17, F2-18, D09 |
| J18.3 loner inequality and the two kinds | eligible | F2-12, F2-13, F2-14, F2-15, F2-16 |
| J18.3 code's `loner` computes the named formula | dropped: read-only join | D10 |
| J18.4 3000-digit margin arithmetic | eligible; use-graph and suffficiency dropped | F2-19, D11, D12 |
| J19.1 cross-file variable names | dropped: read-only join | D13 |
| J19.2 arm length | eligible | F2-22 |
| J19.3 energy split and its two projections | projections eligible; split/constancy inherited | F2-24, F2-25, D18 |
| J19.4 spin-rate lower bound | comparison eligible; `v >= w` and physical bound excluded | F2-23, D14, D15 |
| J19.5 `K` above `G m1 m2/A` puts the root below `A` | quadratic implication eligible; naming dropped | F2-21, D17 |
| claim (c) tree pair escapes sooner | pointwise inequality eligible; no-later step dropped | F2-20, D16 |
| section 6 obstruction | dropped: read-only joins and inherited open joins | D19, D20, D21, D22 |

## Eligible obligations

### r17, the three-kinds joins

**F2-01 (radial-rate algebra).**
Hypotheses: real `R, B, u, e` with `R > 0`.
Conclusion: `(B + e*R)/R - u^2/R^3 = (B - (u/R)^2)/R + e`.
Step: expand `(u/R)^2 = u^2/R^2` and put both sides over `R^3`; both equal
`(B + e*R - u^2/R^2)/R`.

**F2-02 (spin substitution).**
Hypotheses: real `R, B, u, j2` with `R > 0` and `j2 = R^2*B - u^2`.
Conclusion: `j2/R^3 = (B - (u/R)^2)/R`.
Step: substitute `j2` and divide the numerator by `R^3`.

**F2-03 (Lagrange identity in components).**
Hypotheses: reals `y1,y2,y3,v1,v2,v3`; `R2 = y1^2+y2^2+y3^2`; `B = v1^2+v2^2+v3^2`;
`u = y1*v1+y2*v2+y3*v3`;
`j2 = (y2*v3-y3*v2)^2 + (y3*v1-y1*v3)^2 + (y1*v2-y2*v1)^2`.
Conclusion: `j2 = R2*B - u^2`.
Step: expand both sides as degree-4 polynomials and cancel the shared mixed terms; the remainder is
the sum of the three squared 2x2 minors. This is the identity the b4 program assumes as a `given`.

**F2-04 (radial rate as a derivative).**
Hypotheses: `R > 0`; `u` and `R` have rates `u' = B + e*R` and `R' = u/R`; `R''` is the rate of `R'`.
Conclusion: `R'' = (B + e*R)/R - u^2/R^3`.
Step: `change(u/R, [(R, u/R), (u, B + e*R)])` is `(u'*R - u*R')/R^2`; substitute the two rates.

**F2-05 (radial identity assembled).**
Hypotheses: `R > 0`; `R'' = (B + e*R)/R - u^2/R^3`; `j2 = R^2*B - u^2`.
Conclusion: `R'' = j2/R^3 + e`.
Step: substitute F2-01 and F2-02 into the displayed `R''`; both sides are `B/R - u^2/R^3 + e`.

**F2-06 (pull naming substitution).**
Hypotheses: `R > 0`; `j2 = R^2*B - u^2`; `radial = Y''.N`; `g = -radial`;
`R'' = j2/R^3 + radial`.
Conclusion: `R'' = j2/R^3 - g`.
Step: substitute `radial = -g`.

**F2-07 (far-body energy rate).**
Hypotheses: `R > 0`; `Phi = v^2/2 - K/R + C/(2*R^2)`; `R` has rate `v` and `v` has rate `a`.
Conclusion: `change(Phi, [(R,v),(v,a)]) = v*(a + K/R^2 - C/R^3)`.
Step: apply `change`; differentiate `-K/R` and `C/(2*R^2)` with `R' = v` and collect the factor `v`.

**F2-08 (a passed size stays passed).**
Hypotheses: a motion `R` with rate `speed`; `speed >= 0` throughout; `R >= B` at the start time.
Conclusion: `R >= B` at every later time.
Step: `lasts([(R, speed), (speed, push)], never_falls=[R >= B], throughout=[speed >= 0])`.

**F2-09 (two-case bound, near side).**
Hypotheses: reals `q, q0, vm, B, t, T` with `q0 >= 0`, `vm >= 0`, `B >= 0`, `t <= T`,
`q <= q0 + vm*t`.
Conclusion: `q <= q0 + vm*T + B`.
Step: `q <= q0 + vm*t <= q0 + vm*T <= q0 + vm*T + B`, from `vm >= 0` and `q0 + vm*T >= 0`.

**F2-10 (two-case bound, far side).**
Hypotheses: reals `q, q0, vm, B, T` with `q0 >= 0`, `vm >= 0`, `B >= 0`, `T >= 0`, `q <= B`.
Conclusion: `q <= q0 + vm*T + B`.
Step: `q <= B <= B + q0 + vm*T`, since `q0 >= 0` and `vm*T >= 0`.

**F2-11 (three-kind partition).**
Hypotheses: `bounded` and `never_back` are Boolean, each `True` or `False`.
Conclusion: `int(bounded) + int(never_back and not bounded) + int((not bounded) and (not never_back)) = 1`
for all four assignments.
Step: enumerate the four assignments; if `bounded` is `True` the sum is `1+0+0`, else
`0 + never_back + (1 - never_back) = 1`.

### r18, the search and loner joins

**F2-12 (loner square from a positive gap).**
Hypotheses: reals `r, d, eps` with `r >= 0`, `d >= 0`, `eps >= 0`, `d - eps > 2*(r + eps)`.
Conclusion: `(d - eps)^2 > 4*(r + eps)^2`.
Step: factor `(d-eps)^2 - 4*(r+eps)^2 = (d-eps-2*(r+eps))*(d-eps+2*(r+eps))`; the first factor is
positive by hypothesis, the second because `d - eps > 2*(r+eps) >= 0`.

**F2-13 (kind 2 gives the gap).**
Hypotheses: reals `r, R, d, A, eps, w, t` all `>= 0`; `r <= A`; `R >= w*t`; `d >= R - r`;
`w*t > 3*(A + eps)`.
Conclusion: `d - eps > 2*(r + eps)`.
Step: `d - eps >= R - r - eps >= w*t - r - eps > 3*(A+eps) - r - eps
= 3*A + 2*eps - r >= 2*A + 2*eps >= 2*(r + eps)`.

**F2-14 (kind 3 gives the gap).**
Hypotheses: reals `r, R, d, eps, v, t` all `>= 0`; `r <= v*t/6`; `R >= v*t`; `d >= R - r`;
`v*t > 6*eps`.
Conclusion: `d - eps > 2*(r + eps)`.
Step: `d - eps >= R - r - eps >= v*t - r - eps >= 5*v*t/6 - eps > v*t/3 + 2*eps >= 2*(r + eps)`;
the middle strict step is `v*t/2 > 3*eps`, which is `v*t > 6*eps`.

**F2-15 (kind 2 squared gap).**
Hypotheses: the hypotheses of F2-13.
Conclusion: `(d - eps)^2 > 4*(r + eps)^2`.
Step: apply F2-12 to the linear gap F2-13.

**F2-16 (kind 3 squared gap).**
Hypotheses: the hypotheses of F2-14.
Conclusion: `(d - eps)^2 > 4*(r + eps)^2`.
Step: apply F2-12 to the linear gap F2-14.

**F2-17 (run-unit clearance implies true clearance).**
Hypotheses: reals `x, near, length` with `near >= 0`, `length > 0`, `close = near/length`,
`x >= close`.
Conclusion: `x*length >= near`.
Step: `(x - close)*length >= 0` and `close*length = near`.

**F2-18 (below `near` implies below `close`).**
Hypotheses: reals `x, near, length` with `near >= 0`, `length > 0`, `close = near/length`,
`x*length < near`.
Conclusion: `x < close`.
Step: `(x - close)*length = x*length - near < 0` and `length > 0`, so `x - close < 0`.

**F2-19 (the 3000-digit margin arithmetic).**
Hypotheses: reals `truth, seen, reach, room, c` with `c > 0`, `room > 0`, `truth >= room`,
`truth - seen <= c*10^-3000`, `reach <= c*10^-3000`, `2*c*10^-3000 < room`.
Conclusion: `seen - reach > 0`.
Step: `seen >= truth - c*10^-3000 >= room - c*10^-3000`, so
`seen - reach >= room - 2*c*10^-3000 > 0`.

### r19, the tree-pair joins

**F2-20 (each-on-its-own speed floor is no smaller).**
Hypotheses: reals `R, A, v, c, P1, P2` with `R > A > 0`, `0 < c < 1`, `P1 >= 0`, `P2 >= 0`.
Conclusion:
`v^2 - 2*P1/(R - c*A) - 2*P2/(R - (1-c)*A) >= v^2 - 2*(P1 + P2)/(R - A)`.
Step: `R - c*A > R - A > 0` and `R - (1-c)*A > R - A > 0`, so
`P1/(R-A) >= P1/(R-c*A)` and `P2/(R-A) >= P2/(R-(1-c)*A)`; subtract twice each from `v^2`.

**F2-21 (pair inside the quadratic stays inside `g/K`).**
Hypotheses: reals `K, g, r, s` with `K > 0`, `g >= 0`, `s >= 0`, `r >= 0`,
`K*r^2 - g*r + s <= 0`.
Conclusion: `r <= g/K`.
Step: if `r = 0` then `0 <= g/K`; if `r > 0`, `K*r^2 - g*r <= -s <= 0` gives
`r*(K*r - g) <= 0`, so `K*r - g <= 0` and `r <= g/K`.

**F2-22 (arm length).**
Hypotheses: vectors `D, q` in `R^3`; `R = |D| > 0`; reals `c >= 0`, `r >= 0`;
`|q| <= c*r < R`.
Conclusion: `|D + q| >= R - c*r`.
Step: `|D+q|^2 = R^2 + 2*D.q + |q|^2 >= R^2 - 2*R*|q| + |q|^2 = (R-|q|)^2` by
`D.q >= -R*|q|`; since `R - |q| >= R - c*r > 0`, the nonnegative square roots compare.

**F2-23 (spin-rate comparison).**
Hypotheses: reals `G, m3, r, A, R` with `G >= 0`, `m3 >= 0`, `0 < r < A`, `R > A`.
Conclusion: `-2*G*m3*r^2/(R-A)^3 >= -2*G*m3*A^2/(R-A)^3`.
Step: `r < A` gives `r^2 < A^2` and `(R-A)^3 > 0`, so `r^2/(R-A)^3 < A^2/(R-A)^3`;
multiplying by `-2*G*m3 <= 0` reverses the inequality.

**F2-24 (middle speed dominates radial speed).**
Hypotheses: vectors `D', N, W` in `R^3` with `|N| = 1`, `N.W = 0`, `D' = R'*N + W`, `R'` real.
Conclusion: `|D'| >= |R'|`.
Step: `|D'|^2 = R'^2*|N|^2 + 2*R'*(N.W) + |W|^2 = R'^2 + |W|^2 >= R'^2`; both `|D'|` and `|R'|`
are nonnegative.

**F2-25 (spin bounds the pair speed times size).**
Hypotheses: vectors `q, q'` in `R^3`; `r = |q| >= 0`; `l = |q x q'|`.
Conclusion: `l <= r*|q'|`.
Step: the Lagrange identity (F2-03) gives `|q x q'|^2 = |q|^2*|q'|^2 - (q.q')^2 <= |q|^2*|q'|^2`;
take nonnegative square roots.

## Inherited checked dependencies (not obligations)

**Status of the rows, read from the b4 program (not a closure claim).** The program proves the
algebraic cores F2-01, F2-02, F2-05, F2-06, F2-07, F2-08, F2-09, F2-10, F2-11, F2-12, F2-13,
F2-14, F2-17, F2-18, F2-19, F2-20, F2-21, and the composed F2-15/F2-16. F2-03 is the Lagrange
identity the program assumes as `given(j2 == R**2 * B - u**2)`; it is a genuine obligation, not a
hypothesis of this ledger. F2-04 is the derivative half, stated here as its own `change` step.
F2-22, F2-24 and F2-25 are the elementary contents of inherited checked theorems. None of these
statuses is a strict closure of F2.

These are not re-derived and are not counted as eligible. They are checked theorems of other leaves
that the b4 program calls, and they supply no new elementary step here.

- `tree_two_pulls.an_arm_is_this_long` (F2-22 re-derives its elementary content; the call itself is
  inherited).
- `tree_tide.the_energy_is_that_of_the_two_motions` (the Jacobi energy split) and
  `for_ever_after.the_energy_stays_the_same` (constancy of `E`).
- `tree_pair_alone.the_pull_of_each_alone`, `the_spin_of_the_pair`,
  `the_spin_keeps_the_pair_within_the_larger_root`, and the physical bound
  `l' >= -2*G*m3*r^2/(R-A)^3` from `the_third_turns_the_pair_by_this`.
- `the_loner_is_found.loner_names_the_leaver_of_a_bound_pair`,
  `loner_names_the_leaver_of_a_loose_pair`,
  `a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough`.
- `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds`.
- `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`; its own top records an
  `assumed each` of `spans_reach_any_time`, an unproved read-only join, so this dependency stays
  open in its own file.

## Dropped pieces, and why they are ineligible

D01. **Four exact rational samples of the vector identity**
(`the_vector_identity_holds_at_rational_samples`). Dropped: numerical evidence. Exact fractions at
four states instantiate the identity; they do not prove the universal claim. The universal claim is
kept as F2-03.

D02. **The pull is `G M/R^2`, and `Y''.N = -g` as Newton's law** (J17.1). Dropped: cited
mathematical source and modelling `given`. Newton (1687) is quoted, not read; the parent carries the
radial identity as a `given`. The bare naming substitution is F2-06.

D03. **The `Phi` of one theorem is the `Phi` of the next** (J17.2). Dropped: unproved read-only
join. "The Python module-level `_phi` object is the same object in both theorems" has no chemlean
sentence. The algebraic rate of `Phi` is kept as F2-07.

D04. **`C = 6*K*rho + jm^2` and `K = G*M` match across theorems** (J17.2). Dropped: unproved
read-only join (which symbol is bound to which expression).

D05. **"`R` unbounded above means for each `B` some time has `R > B`"**, and the contrapositive
use of `a_far_body_in_a_bounded_stretch_turns_back` (J17.3). Dropped: external analysis and a
definitional reading. The monotone half is F2-08.

D06. **The branches are kinds 1, 2, 3 in `the_three_kinds_below_zero`, and the two-case split of
`what_is_left_at_zero_energy`** (J17.5). Dropped: unproved read-only join. The Boolean partition is
F2-11.

D07. **The `E = 0` classification and clearance** (J17.5). Dropped: out of this child's scope. It is
F3's claim and the leaf says it is not touched.

D08. **Every test in `any_start._search.ask` reads `run.now()` and never the true state** (J18.1).
Dropped: unproved read-only join (Python control flow).

D09. **One `near` object is passed to the hit, clearance and stay tests** (J18.2). Dropped:
unproved read-only join. The unit conversion inside it is kept as F2-17 and F2-18.

D10. **The code's `loner` computes exactly the named formula** (J18.3). Dropped: unproved read-only
join.

D11. **The 3000-digit cap of `fate` is not in the served chain**, read from the `use` graph
(J18.4). Dropped: unproved read-only join (a reading of Python imports). The exact arithmetic
condition is F2-19.

D12. **Whether 3000 digits suffice for a particular `fate` run** (J18.4). Dropped: external
analysis and numerical evidence. It belongs to `for_ever.chem.py`'s leaf; no start is decided here.

D13. **The cross-file names `x = R - A`, `v = R'`, `a = R''`** (J19.1). Dropped: unproved read-only
join.

D14. **"`R' >= w` is what the passed test kept"** (J19.4). Dropped: unproved read-only join about
the state a test retains.

D15. **The physical spin-rate bound `l' >= -2*G*m3*r^2/(R-A)^3`** (J19.4). Dropped as an inherited
checked theorem of `tree_pair_alone`; it is not re-derived here. Its elementary comparison half is
F2-23.

D16. **The step from the pointwise each-on-its-own inequality to "the leaver is found no later along
a motion"** (claim (c)). Dropped: external analysis about how a test is run over a motion, and a
read-only join. The pointwise inequality is F2-20.

D17. **"`K > G*m1*m2/A` is the test itself", and the larger-root-below-`A` naming** (J19.5).
Dropped: unproved read-only join. The quadratic implication is F2-21.

D18. **The energy split `E = n*|D'|^2/2 + mu*|q'|^2/2` less the three pulls, and the constancy of
`E`** (J19.3). Dropped as inherited checked theorems of `tree_tide` and `for_ever_after`. The two
elementary projection halves are F2-24 and F2-25.

D19. **Continuation by `fact_the_motion_goes_on`** (C5), including its `assumed each` of
`spans_reach_any_time`. Dropped: inherited dependency resting on an unproved read-only join in its
own file.

D20. **Calls of the parent theorems** (C3/C4: three-kinds, the two loner theorems, the two extra
escape tests). Dropped as already-checked dependencies; they contribute no new elementary step.

D21. **The section 6 model-to-code obstruction** (which Python function receives which object; the
missing refinement rule in `certificates.py`). Dropped: unproved read-only join with no chemlean rule
of proof. This is the exact reason F2 stays non-strict.

D22. **Citations Newton 1687, Chazy 1922, Marchal and Saari 1976, Weierstrass, Painleve, and
KAM/Siegel-Moser.** Dropped: cited mathematical sources, quoted and not read; nothing here rests on
their text.

## Filter checks, and what is not claimed

- No eligible row needs **A06** (definite integral / FTC2): r17-r19 contain derivatives (`change`)
  but no integrals. No eligible row needs **A15** (symbolic trigonometry): no angle or trig identity
  occurs. No row is a **wave-integral composition**. If any of these had been needed, the piece
  would have been dropped.
- The four exact rational samples are the only sample check in the b4 program; they are dropped as
  D01. The leaf uses no float or `Decimal` run as proof.
- This ledger does **not** claim strict closure, does not decide any rational start, and does not
  close any of D01-D22. It records only that the listed obligations are elementary and within
  reach of current chemlean constructs.
