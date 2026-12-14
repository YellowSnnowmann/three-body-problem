# m1-extract-f: mechanical micro-ledger for child F under parent D

Scope. This is the extraction for **F, "Route cases with a finite witness or a settled
energy sign"**, the first child of D in `LEAF_B.md`. F splits into F1 (exact sign and
finite tracking), F2 (hit or positive-speed escape) and F3 (zero-energy classification
and clearance). Read for this extraction: `LEAF_B.md` (the D-to-Q section and the tree);
`three_bodies/general_theorem.chem.py` parts 1 and 3 and the F2 checks;
`three_bodies/fact_what_is_left.chem.py` section 4 (E = 0);
`three_bodies/fact_the_pair_returns.chem.py` (only its scalar test lemmas);
`three_bodies/the_loner_is_found.chem.py`;
`three_bodies/settled_by_proof.chem.py` sections 4 and 5; and the sign ledgers
`three_bodies/leaves/a1-sqrt-independence.md`, `a2-radical-sign-sound.md`. The literature
those two name (Besicovitch 1940, Mordell 1953) was **not read**, and nothing below rests on
it. No source outside these files was used.

Method. Every eligible row is one elementary obligation: exact hypotheses, exact
conclusion, and one proof step. The step is either a finite rational/order computation
(`exact`, `show`, `assert`, substitution, clearing denominators, a triangle or product
inequality), or an application of an existing chemlean temporal construct (`happens`,
`lasts`, `repeats`, `joined`) to a **declared** trajectory, with no analysis imported from
outside chemlean. Each row carries its route and its type. Nothing here is a proof program
and no existing file is changed.

Drop rule applied. A piece is ineligible if it needs A06 (fundamental theorem of calculus),
A15 (trig/angle facts), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis (ODE existence/uniqueness, IVT, MVT, limits, field
theory), or numerical evidence. Explicit scalar hypotheses are used only as the exact
antecedents of a self-contained elementary implication; no desired conclusion is written as
a hypothesis.

**This is a ledger, not a closure.** The eligible rows below do not prove F. The strict
sign, its completeness, the existence and tracking of the motion, and every clearance
verdict are dropped, and the parent D stays open. The file records exactly which mechanical
pieces survive and why the rest cannot enter.

## Coverage of F's cases

| F case | eligible rows | dropped pieces |
|---|---|---|
| F1 strict energy sign E ≠ 0 | F1-01..F1-05 | D1, D2, D4, D5 |
| F1 finite tracking | F1-06..F1-11 | D6, D7 |
| F2 hit witness | F2-04, plus F2-01 room test | D8, D9, D10 |
| F2 positive-speed escape from a bound pair | F2-02, F2-03, F2-06..F2-09 | D9, D10, D14 |
| F3 zero-energy classification | F3-01..F3-10 | D11, D12 |
| F3 clearance / later hit at E = 0 | none | D13, D16 |
| E = 0 pair energy after a positive-E escape | none (outside D) | D15 |

## F1. Exact sign and finite tracking

### F1-01 — kinetic energy is rational (TRIVIAL, substitution)

- Hyp: masses `m_i ∈ Q_{>0}`, velocities `w_i ∈ Q^3`, and `T = Σ_i (m_i/2)|w_i|^2`.
- Concl: `T ∈ Q`, with `T = Σ_i Σ_k m_i w_{ik}^2 / 2`.
- Step: expand `|w_i|^2 = Σ_k w_{ik}^2` and add finitely many rationals.
- Route: `exact` on the rationals. No exclusion.

### F1-02 — rationalize the pair potential (TRIVIAL, algebra)

- Hyp: positions `x_i ∈ Q^3`, all pairs distinct, `s_ij = |x_i - x_j|^2 ∈ Q_{>0}`,
  `G, m_i ∈ Q_{>0}`, and `U = -G Σ_{i<j} m_i m_j / sqrt(s_ij)`.
- Concl: `U = -G Σ_{i<j} (m_i m_j / s_ij) sqrt(s_ij)`.
- Step: for `s > 0`, `1/sqrt(s) = sqrt(s)/s`; multiply through and collect.
- Route: `show` after clearing `sqrt(s)^2 = s`. No exclusion.

### F1-03 — merging equal radical classes (ALGEBRA, substitution)

- Hyp: `V = Σ_i a_i sqrt(x_i)` with `a_i ∈ Q`, `x_i ∈ Q_{>0}`; for one pair
  `r = sqrt(x_i/x_j) ∈ Q_{>0}`.
- Concl: replacing `(a_i, x_i)` by `(a_i r, x_j)` leaves `V` unchanged.
- Step: `sqrt(x_i) = r sqrt(x_j)`; substitute and merge the coefficients of `sqrt(x_j)`.
- Route: `show` of the resulting rational identity. This is a2's merge pass, one pair at a
  time. No exclusion.

### F1-04 — zero direction of the value test (TRIVIAL, substitution)

- Hyp: after merging, every class coefficient `c_s = 0`.
- Concl: `V = Σ_s c_s sqrt(s) = 0`.
- Step: substitute `c_s = 0` into the finite sum.
- Route: `show`. No exclusion. (The converse is dropped: D4.)

### F1-05 — the stop test gives the sign (ORDER)

- Hyp: `b` fixed, `S_b = Σ_i a_i · isqrt(floor(x_i 4^b))`, and the approximation satisfies
  `|S_b/2^b - V| ≤ (Σ_i |a_i|)/2^b`; also `|S_b| > Σ_i |a_i|`.
- Concl: `sign(V) = sign(S_b)`.
- Step: `|V - S_b/2^b| < |S_b|/2^b`, so `V` and `S_b` lie strictly on the same side of 0.
- Route: `show` of the two order implications for `S_b > 0` and `S_b < 0`. The antecedent is
  an explicit numerical error bound, not a conclusion. No exclusion.

### F1-06 — unrolling the per-step error recurrence (ALGEBRA, induction)

- Hyp: `B > 1`, `A ≥ 0`, `e_0 ≥ 0`, and `e_{k+1} ≤ B (e_k + A)` for `k = 0,…,n-1`.
- Concl: `e_n ≤ B^n e_0 + A B (B^n - 1)/(B - 1)`.
- Step: unroll `n` times and sum the geometric series `B + B^2 + … + B^n`.
- Route: `repeats`/`show`; exact rational recurrence. No exclusion.

### F1-07 — `C G c p ≤ p^2` (ORDER)

- Hyp: `p ≥ c^2`, `C G ≤ c`, `c ≥ 1`.
- Concl: `C G c p ≤ p^2`.
- Step: `C G c ≤ c^2 ≤ p`; multiply by `p > 0`.
- Route: `show`, exactly `the_error_is_small_for_c_times_p`. No exclusion.

### F1-08 — error at most `1/p^6` (ORDER)

- Hyp: `p ≥ c^2`, `C G ≤ c`, `c ≥ 1`.
- Concl: `C c p / p^8 · G ≤ 1/p^6`.
- Step: `C G ≤ c` and `p ≥ c^2 ≥ 1`, so `C c p G / p^8 ≤ c^2 p / p^8 ≤ 1/p^6`.
- Route: `show`, using F1-07 and `p ≥ 1`; exactly
  `the_error_is_at_most_one_over_p_to_the_sixth`. No exclusion.

### F1-09 — a distance is off by at most `m` (ORDER)

- Hyp: `p ≥ c^2`, `C G ≤ c`, `c ≥ 1`, `c m ≥ L`, `error ≤ C c p / p^8 · G`,
  `off ≤ L · error`.
- Concl: `off ≤ m`.
- Step: `off ≤ L·error ≤ L/p^6 ≤ L/c ≤ m`.
- Route: `show`, chaining F1-08 and `c ≥ L/m`; exactly `the_distance_is_off_by_at_most_m`.
  No exclusion.

### F1-10 — enough steps pass the goal (ORDER)

- Hyp: `passed ≥ steps · least`, `steps ≥ goal / least`, `least > 0`.
- Concl: `passed ≥ goal`.
- Step: `passed ≥ steps·least ≥ (goal/least)·least = goal`.
- Route: `show`. No exclusion.

### F1-11 — the step floor is positive (TRIVIAL, order)

- Hyp: `safe > 0`, `cap > 0`, `first > 0`, `least = min{safe/4, cap, first}`.
- Concl: `least > 0`.
- Step: the minimum of three positive rationals is positive.
- Route: `exact`/`show`. No exclusion.

## F2. Hit or positive-speed escape

### F2-01 — a test with room is said by tight bounds (ORDER)

- Hyp: `value ≥ room > 0`, `bound ≥ value - error`, `error < room`.
- Concl: `bound > 0`.
- Step: `bound ≥ value - error > room - room = 0`.
- Route: `show`, exactly `a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough`.
  No exclusion.

### F2-02 — loner names the leaver, bound pair (ORDER)

- Hyp: `r ≤ A`, `R ≥ w t`, `d ≥ R - r`, `w t > 3 (A + eps)`, with `A, eps ≥ 0`, `w, t > 0`.
- Concl: `(d - eps)^2 > 4 (r + eps)^2`.
- Step: `d - eps ≥ w t - r - eps > 3(A+eps) - (A+eps) = 2(A+eps) ≥ 2(r+eps) ≥ 0`; square.
- Route: `show`, exactly `loner_names_the_leaver_of_a_bound_pair`. No exclusion.

### F2-03 — loner names the leaver, loose pair (ORDER)

- Hyp: `r ≤ v t/6`, `R ≥ v t`, `d ≥ R - r`, `v t > 6 eps`, with `v, t, eps > 0`.
- Concl: `(d - eps)^2 > 4 (r + eps)^2`.
- Step: `d - eps ≥ 5 v t/6 - eps` and `v t > 6 eps` give `d - eps > 2(r + eps) ≥ 0`; square.
- Route: `show`, exactly `loner_names_the_leaver_of_a_loose_pair`. No exclusion.

### F2-04 — a passed step never came within `1003/1000 d` (ORDER)

- Hyp: `d > 0`, `root > 0`, `(255/256) root ≥ d`, `root ≤ held`, `r ≥ held - u`,
  `u ≤ d/2000`.
- Concl: `r > (1003/1000) d`.
- Step: `held ≥ root ≥ (256/255) d`, so `r ≥ (256/255 - 1/2000) d > (1003/1000) d`.
- Route: `show`, exactly `a_step_that_is_passed_never_came_within_1003_thousandths`.
  No exclusion.

### F2-05 — the near-test quadratic is strictly negative (ALGEBRA)

- Hyp: `level > 0`, `q > d > 0`, `far ≥ q`, `hold = level(q + far)`,
  `square = 2 level q far`.
- Concl: `-2 level d^2 + 2 hold d < square`.
- Step: the difference equals `2 level (q - d)(far - d) > 0`.
- Route: `show` of the factorization. This is the scalar test `nearer` in
  `a_later_hit_is_decided_too`. No exclusion.

### F2-06 — the B-test algebra (ORDER/ALGEBRA)

- Hyp: `level < 0`, `0 ≤ spin ≤ cmax`, `level + kh < 0`,
  `2 level d^2 + 2 pull d ≥ 0`, and
  `2 level d^2 + 2 pull d - spin^2 < -(2 kh d^2 + 2 cmax kc)`.
- Concl: `spin > 2 kc`, `spin - kc > 0`, `level + kh < 0`, and
  `2(level + kh) d^2 + 2 pull d < (spin - kc)^2 - kc^2`.
- Step: if `spin ≤ 2 kc` then `spin^2 ≤ 2 cmax kc` and the first two givens contradict the
  strict last one; the remaining three are the displayed `show`s with `kc^2 ≥ 0`.
- Route: `show`, exactly `the_test_says_yes_when_the_value_at_d_is_below_minus_delta`'s
  four conclusions. No exclusion.

### F2-07 — a down-opening parabola is above its chord (ALGEBRA)

- Hyp: `P(x) = -k x^2 + 2 g x - c^2`, `k ≥ kappa > 0`, `b - a ≥ m1`, `r - b ≥ m2`,
  `P(a) ≥ -Delta`, `P(r) ≥ 0`.
- Concl: `P(b) ≥ -Delta + kappa m1 m2`.
- Step: the chord identity
  `(r-a)P(b) = (r-b)P(a) + (b-a)P(r) + k(b-a)(r-b)(r-a)`, with both endpoint terms
  nonnegative after adding `Delta`.
- Route: `show`, exactly `a_parabola_that_opens_down_is_above_its_chord_by_k_times_the_gaps`.
  No exclusion.

### F2-08 — a positive factor comes off (ORDER)

- Hyp: `p > 0`, `p x ≥ 0`.
- Concl: `x ≥ 0`.
- Step: divide the inequality by `p > 0`.
- Route: `show`, exactly `a_positive_factor_can_be_taken_off`. No exclusion.

### F2-09 — a small value at the first margin is below the second (ALGEBRA)

- Hyp: `d > 0`, `reach > 0`, `level·reach ≤ -pull`, `r ≥ 1002 d/1000`,
  `2 level d^2 + 2 pull d - s2 ≥ -Delta`,
  `2 level r^2 + 2 pull r - s2 ≥ 0`.
- Concl: `2 level (1001 d/1000)^2 + 2 pull (1001 d/1000) - s2 ≥
  -Delta + 2(pull/reach)(d/1000)^2`.
- Step: apply F2-07 with `a = d`, `b = 1001 d/1000`, `r = r`, `m1 = m2 = d/1000`,
  `kappa = 2 pull/reach`, `k = -2 level`.
- Route: `show`, exactly
  `a_pair_with_a_small_value_at_the_first_margin_is_below_the_second`. No exclusion.

## F3. Zero-energy classification and clearance

### F3-01 — at E = 0 the size push equals T and U (ALGEBRA)

- Hyp: `E = 0`, `E = T - U`, `I'' = 2T - U`.
- Concl: `I'' = U` and `T = U`.
- Step: substitute `E = 0` to get `T = U`, then `I'' = 2T - U = T = U`.
- Route: `show`, exactly `at_zero_energy_the_push_on_the_size_is_T_and_U`. No exclusion.

### F3-02 — a bounded moment bounds every distance (ORDER)

- Hyp: `Σ_k m_k r_k^2 / 2 ≤ I0`, `s0^2 n ≥ 2 I0`, `m_k ≥ n > 0` for each `k`.
- Concl: `r_k^2 ≤ s0^2` for each `k`.
- Step: `m_k r_k^2 ≤ Σ_j m_j r_j^2 ≤ 2 I0 ≤ s0^2 n ≤ s0^2 m_k`; divide by `m_k > 0`.
- Route: `show`, exactly `a_size_that_is_at_most_I0_is_bounded`. No exclusion.

### F3-03 — bounded distances give a least pull (ORDER)

- Hyp: `r_ij ≤ S0` for the three pairs, `G, m_i > 0`, `S = G(m1m2 + m1m3 + m2m3)`,
  `U = Σ_{i<j} G m_i m_j / r_ij`.
- Concl: `U ≥ S/S0 > 0`.
- Step: each term `G m_i m_j / r_ij ≥ G m_i m_j / S0`; add the three terms.
- Route: `show`, exactly `a_bounded_size_has_a_least_pull`. No exclusion.

### F3-04 — kinetic energy bounds each speed (ORDER)

- Hyp: `T ≤ S/r`, `m_i v_i^2 ≤ 2T`, `T ≥ 0`.
- Concl: `m_i v_i^2 ≤ 2S/r`.
- Step: `m_i v_i^2 ≤ 2T ≤ 2S/r`.
- Route: `show`, exactly `at_zero_energy_all_speeds_shrink_with_the_distances`'s
  algebraic core. No exclusion. (The resulting limit is dropped: D12.)

### F3-05 — the moment bounds the largest distance (ALGEBRA/ORDER)

- Hyp: `I = Σ_{i<j} n_ij r_ij^2 / 2` with `n_ij > 0`, and `r_ij ≤ S` for every pair.
- Concl: `I ≤ (Σ_{i<j} n_ij) S^2 / 2`; hence if `I ≥ B` then
  `S ≥ sqrt(2B / Σ_{i<j} n_ij)`.
- Step: replace each `r_ij^2` by `S^2`, add, and solve the resulting quadratic inequality
  for `S > 0`.
- Route: `show`. No exclusion.

### F3-06 — a positive acceleration passes any speed (TEMPORAL, `happens`)

- Hyp: a declared trajectory `q` with `q'' ≥ c > 0` at every moment, and `p0 > 0`.
- Concl: some time has `q' ≥ p0`.
- Step: `happens(q' ≥ p0, counts_down = p0 - q', by = c, throughout = [q'' ≥ c])`.
- Route: `happens`, exactly `_speeds_up`. The only antecedent is the declared rate; no
  analysis is imported. No exclusion.

### F3-07 — a speed once reached is kept (TEMPORAL, `lasts`)

- Hyp: a declared trajectory with `q'' ≥ c > 0`, and `q' ≥ p0` at a time.
- Concl: `q' ≥ p0` at every later moment.
- Step: `lasts(never_falls = [q' ≥ p0], throughout = [q'' ≥ c])`.
- Route: `lasts`, exactly `_stays_fast`. No exclusion.

### F3-08 — a positive speed passes any bound (TEMPORAL, `happens`)

- Hyp: a declared trajectory with `q' ≥ p0 > 0` throughout, and a bound `B`.
- Concl: some time has `q ≥ B`.
- Step: `happens(q ≥ B, counts_down = B - q, by = p0, throughout = [q' ≥ p0])`.
- Route: `happens`, exactly `_gets_there`. No exclusion.

### F3-09 — a size that grows once grows for ever (TEMPORAL, `joined`)

- Hyp: a declared trajectory with `q'' ≥ 0` throughout and `q' ≥ p1 > 0` at the start.
- Concl: `q' ≥ p1` thereafter, and `q ≥ B` at some later time for every bound `B`.
- Step: `joined([_keeps_going, _past_every_bound], once = [q ≥ B], always = [q' ≥ p1],
  start = [q' ≥ p1], throughout = [q'' ≥ 0])`.
- Route: `joined`, exactly `a_size_that_grows_once_grows_for_ever`. No exclusion.

### F3-10 — a never-growing size is pushed above zero (TEMPORAL, `happens`)

- Hyp: a declared trajectory with `q'' ≥ c > 0` throughout.
- Concl: if `q' ≤ 0` at every moment then some time has `q' > 0`.
- Step: `happens(q' > 0, counts_down = -q', by = c, throughout = [q'' ≥ c])`.
- Route: `happens`, exactly `a_zero_energy_size_that_never_grows_is_pushed_by_at_least_c`.
  No exclusion.

## Dropped pieces and why each is ineligible

| id | dropped piece | reason |
|---|---|---|
| D1 | Linear independence of distinct square-free radicals (`a1`'s `sqrt_independence`). | Cited mathematical source (Besicovitch, Mordell; quoted, not read) plus a hand field-theory proof. No chemlean route; the sign test's completeness rests on it. |
| D2 | `_rational_sqrt` is exact: `p/q` in lowest terms is a rational square iff `p` and `q` are perfect squares. | Coprimality/prime-factorization theorem; a1's J2 says the integer routines are checked on cases only. Unproved read-only join. |
| D3 | Termination of the radical sign loop when some merged coefficient is nonzero. | Needs D1 and the archimedean fact `|V| > 0` plus convergence of the `2^-b` approximations; external analysis. |
| D4 | Value-zero converse: `V = 0` implies every merged coefficient is zero. | Needs D1. |
| D5 | Floor-sqrt error bound `|isqrt(floor(x 4^b))/2^b - sqrt(x)| ≤ 2^-b` for every `b`. | Integer square-root theorem with no chemlean term former; unproved read-only join. F1-05 assumes the bound explicitly instead. |
| D6 | Existence, uniqueness and continuity of the classical collision-free motion (`a_motion_goes_on_while_it_stays_apart`, hypothesis H3). | ODE existence/uniqueness: external analysis. |
| D7 | A positive floor on every solver step (`no_step_is_shorter_than_a_floor`). | Solver-side arithmetic join in `for_ever_time`, read but not proved here; unproved read-only join. F1-10/F1-11 use only its arithmetic consequence. |
| D8 | `ask` returns only the six named answers, and the hit-reporting convention `after_a_hit_the_answer_for_a_later_time_is_a_hit`. | Explicit "joined by reading" about the code's answer set; unproved read-only join. |
| D9 | The case split B/N/F in `a_later_hit_is_decided_too`; that one reach `A` serves all later moments; that a late moment `t` is reached. | Hand joins across `fact_the_pair_returns`; unproved read-only joins and dynamics. |
| D10 | The pair's later return and clearance: real roots, `z`-fall at a fixed rate, coming down to `d2` in a time. | Continuum dynamics (IVT, MVT, ODE comparison): external analysis. |
| D11 | The E < 0 split into kinds 1, 2, 3 and the far body's limit speed (`settles`). | MVT/limit arguments; external analysis. Also belongs to Q, not F. |
| D12 | That at E = 0 all three part and all speeds tend to 0 (`what_is_left_at_zero_energy` and the limit conclusion). | Needs D11's limit speed plus `fact_zero_all_part`, `fact_zero_one_leaves`; external analysis and read joins. F3-04 stops at the finite bound. |
| D13 | The E = 0 clearance verdict: absence of a later hit inferred from a finite timeout. | Open in `LEAF_B.md`; a conditional classification does not license it. Needs an all-time floor (P3-type), external analysis. |
| D14 | "The strict speed test cannot certify the case of all limiting speeds zero." | Negative statement about an external criterion; external analysis, no finite certificate. |
| D15 | Zero pair energy after an escape at positive total energy. | Stated outside D in `LEAF_B.md`; not a case of F. |
| D16 | "The sign alone settles boundedness at zero, since a hit rules out STAY and NOHIT." | Rests on D8's answer-set reading and on the meaning of the outputs; unproved read-only join. |
| D17 | The far body's energy settling (`the_energy_of_a_far_body_settles`). | Limit theorem; external analysis. |
| D18 | Square-free decomposition `p = s m^2` and its uniqueness. | Prime factorization/induction over integers; not expressible with chemlean's ordered-field steps. The merge route (F1-03) does not need it. |

## What F still blocks in D

F can supply, mechanically, only: the rational and radical bookkeeping that turns a start
into `E = T - G Σ (m_i m_j / s_ij) sqrt(s_ij)` (F1-01..F1-04), the conditional sign test
once an explicit error bound and margin are given (F1-05), the error arithmetic of the
solver (F1-06..F1-11), the scalar witness tests for a hit or a bound-pair escape
(F2-01..F2-09), and the finite/temporal core of the zero-energy push (F3-01..F3-10). What
is **not** supplied, and keeps F open: exactness and completeness of the sign decision
(D1, D3, D5), the motion and its tracking (D6, D7), the answer conventions (D8), the
later-hit and clearance arguments (D9, D10, D13), the limit conclusions (D11, D12, D14,
D17), and the square-free and out-of-scope pieces (D18, D15). Therefore no row above may be
read as closing F, and parent D is unchanged.
