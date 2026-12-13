# r3-k7-clock-continuation: the clock lemma assembled from its leaves (serves k7-clock, kind reduction)

Status: **reduced.** The lemma is true as stated, and the assembly checks. It rests on the four
calculus leaves (named sorries, worded as in each leaf's markdown), on **four more small
calculus steps that no leaf states** (named sorries `sorry_assembly_*`, proved by hand in
section 3), and on the bootstrap S3 taken as hypothesis J1. It is not "proved": the leaves and
the four assembly steps are hand calculus, and S3 is not proved here.

What this round adds to the earlier attempt:

* **A gap in "the four leaves suffice".** The four leaf statements, taken literally, do not give
  the lemma. Four steps are missing: t(tau) = int r (A1), the bound
  |int f sin(tau - z) dz| <= M int |sin| (A2), continuity of f in tau and T* > 0 (A3), and the
  polar angle with cos^2 + sin^2 = 1 (A4). Each is now a named sorry with a hand proof here.
* **S1 is no longer used.** The old lemma took (r0 - 1)^2 + y0^2 = 1 - |s0|^2 from the sibling
  `r2-g6a-kepler-identities`. At time 0 it is a polynomial identity; the program now checks it
  (`lagrange_identity_for_the_cross_product`, `kepler_identity_at_time_zero`).
* **The continuation is checked, not just its last line.** `the_clock_does_not_stop_short_of_a_turn`
  takes tau1 = min(T*, 2 pi) and "t is a function" as scalar hypotheses and shows
  tau1 != T*, tau1 = 2 pi, 2 pi < T*. The old program showed only t1 != 7.
* **One sorry docstring was not the leaf's statement.** The earlier `sorry_leaf_integrated_twice`
  assumed delta'' + delta = f; the leaf assumes delta = the Duhamel integral. They agree only
  through the Duhamel leaf. The docstring now has the leaf's own hypothesis. The regularised-ode
  docstring now has the leaf's hypotheses (q, u C^1, T continuous, r >= d on [0,7]).
* `r3-k7-clock-regularised-ode.md` **does exist now** (the earlier attempt said it did not).

Program: [r3-k7-clock-continuation.chem.py](r3-k7-clock-continuation.chem.py).
`uv run chemlean` says "not finished (21 theorems; resting 10 on sorry, 12 on assumptions)".
`--sorries`: see section 5.

## Joins by reading, and sources

* **J1 (S3, used as hypothesis).** The bootstrap leaf `r2-g6a-bootstrap`, section 0: with
  condition (1) of note 89, lambda <= 1/1000, rho(0) = 1, and a solution on [0,7] with all gaps
  >= d > 0: |rho - 1| < 15 lambda, r < 2.04, |B| <= lambda r^2, B = q.T. Its section 1 gives the
  equation q'' = -q/r^3 + T with T = gamma (F(x1) - F(x2)), the sign convention of the
  regularised-ode leaf. Statement and section 1 **read**; proof **not audited here**. Its remark
  that the strict "<" needs lambda > 0 does not matter: only "<=" is used.
* **J2 (instantiation).** chemlean has no integral and no function space, so a leaf cannot be
  applied to an f. The unknowns of `time_and_error_bounds` stand for the leaf conclusions at
  f = forcing, M = 39.2 lambda, tau1 = min(T*, 2 pi), a = r0 - 1, b = y0. Each hypothesis line
  in that theorem carries a comment naming the leaf it comes from. Checked by reading in section 4.
* **J3 (bookkeeping).** tau1 = min(T*, 2 pi) is written as tau1 <= T*, tau1 <= 2 pi,
  (tau1 - T*)(tau1 - 2 pi) = 0. "t is a function" is written as t(tau1) - t(T*) = L (tau1 - T*)
  for some real L (the difference quotient when tau1 != T*, any L when tau1 = T*). Both encodings
  are exact, by reading.
* **J4.** pi < 3.1416, classical, quoted.
* **Sources.** `r2-g6a-clock-lemma.md` and `.chem.py`: **read** in full. The four leaf files
  `r3-k7-clock-regularised-ode`, `-duhamel`, `-integrated-twice`, `-turn-integrals`: markdown
  **read** in full (statements and proofs), programs read for their theorem names. Their proofs
  were read but not re-audited step by step. Hartman (cited by the Duhamel leaf) and
  Stiefel-Scheifele (cited by the regularised-ode leaf): **not read**, and nothing rests on them.
  No outside paper. No float.

## 1. The statement, with the quantifiers

Setting: S3 (J1) on [0,7], rho0 = 1, lambda <= 1/1000, r >= d > 0. tau(t) = int_0^t ds/r,
T* = tau(7), t(tau) the inverse, f = (1 - rho) r + r B as a function of tau,
k = 1 + (r0 - 1) cos tau + y0 sin tau, e0 = sqrt(1 - |s0|^2), s0 = q0 x u0,
tau1 = min(T*, 2 pi).

* (a) |f| <= 39.089664 lambda < 39.2 lambda on [0, T*].
* (b) T* > 2 pi, and t(2 pi) <= 2 pi (1 + 39.2 lambda) < 6.53 < 7.
* (c) |r - k| <= 156.8 lambda <= 157 lambda on [0, 2 pi].
* (d) |s0| <= 1, and there is tau_m in [0, 2 pi] with r(tau_m) <= 1 - e0 + 157 lambda.

True as written. Use the strict T* > 2 pi everywhere (the old lemma wrote T* >= 2 pi in (b)).

## 2. The chain, in order

1. **Clock and ODE (leaf regularised-ode).** tau is a C^1 bijection [0,7] -> [0, T*] with
   dt/dtau = r. r_tautau + r = 1 + f, and delta = r - k has delta'' + delta = f,
   delta(0) = delta'(0) = 0 on [0, T*], hence on [0, tau1] (restriction).
2. **(a), checked** (`forcing_bound_is_below_39_2_lambda`): at each t in [0,7],
   |f| <= (15 c + c^3) lambda = 39.089664 lambda < 39.2 lambda, c = 2.04. Every z in [0, T*] is
   tau(t) with t <= 7, so |f| <= M := 39.2 lambda on [0, T*].
3. **f is continuous, T* > 0** (A3).
4. **Duhamel (leaf).** delta(tau) = int_0^tau f(z) sin(tau - z) dz on [0, tau1].
5. **Error bound.** By A2, |delta(tau)| <= M int_0^tau |sin u| du; by leaf turn-integrals (ii)
   that is <= 4 M = 156.8 lambda (`time_and_error_bounds`), for tau in [0, tau1].
6. **Integrated twice (leaf, consequence)** at T = tau1 in [0, 2 pi]:
   |int_0^tau1 delta| <= M (tau1 - sin tau1) <= 2 pi M.
7. **Amplitude, checked.** `lagrange_identity_for_the_cross_product` and
   `kepler_identity_at_time_zero`: rho0 = 1 gives (r0 - 1)^2 + y0^2 = 1 - |s0|^2, so |s0| <= 1 and
   e0 <= 1 (`amplitude_is_at_most_one`). With a = r0 - 1, b = y0, c = cos tau, s = sin tau
   (c^2 + s^2 = 1 by A4): a c + b s >= -e0 (`cosine_sine_form_is_at_least_minus_amplitude`,
   `square_below_gives_bound`), so k >= 1 - e0 >= 0 (`k_is_nonnegative`) for every tau.
8. **Time, checked** (`time_and_error_bounds`). By A1, t(tau1) = int_0^tau1 k + int_0^tau1 delta.
   Turn-integrals (iv) with k >= 0, then (i): int_0^tau1 k <= int_0^{2 pi} k = 2 pi. With step 6:
   t(tau1) <= 2 pi (1 + 39.2 lambda) < 2 (3.1416)(1.0392) = 6.5295... < 6.53.
9. **Continuation, checked** (`the_clock_does_not_stop_short_of_a_turn`). t(T*) = 7 and
   t(tau1) < 6.53. If tau1 = T* then t(tau1) = 7; so tau1 != T*, hence tau1 = 2 pi < T*. This is
   (b). Steps 5 and 8 now hold on [0, 2 pi]: that is (c) and t(2 pi) < 6.53.
10. **(d), checked.** If e0 > 0, (c, s) = (-a/e0, -b/e0) is on the unit circle with
    a c + b s = -e0 (`minimum_of_k_is_attained_at_the_opposite_phase`); by A4 it is
    (cos tau_m, sin tau_m) with tau_m in [0, 2 pi), and k(tau_m) = 1 - e0. If e0 = 0, then k = 1
    and any tau_m works. With (c): r(tau_m) <= 1 - e0 + 157 lambda (`hit_test_bound`).

Not circular: every bound is used on [0, tau1], inside [0, T*] where t <= 7. (b) comes after,
from step 9.

## 3. The four assembly steps, by hand

**A1. t(tau) = int_0^tau k + int_0^tau delta for tau in [0, T*].** By step 1, t(tau) is C^1 with
derivative r(tau), continuous. FTC: t(tau) - t(0) = int_0^tau r. t(0) = 0 since tau(0) = 0.
r = k + delta by definition of delta, both continuous, and the integral is linear. QED.

**A2. If f is continuous on [0, tau] and |f| <= M there, then
|int_0^tau f(z) sin(tau - z) dz| <= M int_0^tau |sin u| du.** Put g(z) = f(z) sin(tau - z),
continuous. Then -|g| <= g <= |g|, so by monotonicity |int g| <= int |g|. And
|g(z)| <= M |sin(tau - z)|, so int |g| <= M int_0^tau |sin(tau - z)| dz. Substitute u = tau - z
(du = -dz, z = 0 -> u = tau, z = tau -> u = 0): int_0^tau |sin(tau - z)| dz =
int_0^tau |sin u| du. QED. (The Duhamel leaf gives only the formula; the turn-integrals leaf
bounds int_0^tau |sin u| du; this step joins them.)

**A3. f(tau) is continuous on [0, T*], and T* > 0.** The solution is C^2 and collision free
on [0,7] (J1), so q, u are continuous, r = |q| >= d > 0, and T = gamma (F(x1) - F(x2)) is
continuous because body 3 stays at distance > D from the pair segment (S3 item 4). So
rho = 2/r - |u|^2, B = q.T and f(t) are continuous in t; t(tau) is continuous; the composition
is continuous. T* = int_0^7 ds/r > 7/2.04 > 0 since r < 2.04. So tau1 = min(T*, 2 pi) > 0, as
the Duhamel leaf asks. This is also the "T continuous" hypothesis of the regularised-ode leaf.

**A4. cos^2 u + sin^2 u = 1, and every unit vector is (cos u, sin u), u in [0, 2 pi).**
Classical (the polar angle). Not proved here.

## 4. Do the sorries match the leaves? (the check asked for)

Leaf by leaf, the statement in its markdown against the docstring of the sorry and the use.

* **Regularised-ode.** Leaf: q, u C^1, q' = u, u' = -q/|q|^3 + T, T continuous, r >= d > 0 on
  [0,7]; f = (1 - rho) r + r B, B = q.T; conclusions (i) to (iii). Docstring: the same words.
  Hypotheses come from J1 and A3. The restriction from [0, T*] to [0, tau1] is trivial. Same f.
  The leaf's remark that rho0 = 1 is not used there is correct; rho0 = 1 enters only at step 7.
* **Duhamel.** Leaf: tau1 > 0, f continuous on [0, tau1], delta in C^2, delta'' + delta = f,
  zero data. Docstring: the same. Used with tau1 = min(T*, 2 pi) (> 0 by A3), f continuous by
  A3, delta from step 1. Same f, same tau1.
* **Integrated-twice.** Leaf: f continuous on [0, T], delta = the Duhamel integral; identity;
  consequence for |f| <= M and 0 <= T <= 2 pi. Docstring: the same (corrected this round). Used
  at T = tau1 <= 2 pi, with delta = the Duhamel integral by step 4, M = 39.2 lambda by step 2.
  The leaf's "M = sup |f|" in its section 3 is any bound M >= sup |f|; the proof uses only
  |f| <= M. Match.
* **Turn-integrals.** Leaf: for real a, b and tau in [0, 2 pi], (i) to (iv). Docstring: the
  same. Used with a = r0 - 1, b = y0, tau = tau1 or any tau <= tau1 <= 2 pi; (iv) with k >= 0
  from step 7, k continuous hence integrable. Match.

So once the eight sorries (four leaves, four assembly steps) are discharged, the conjunction
`clock_continuation` stands on J1 to J4 only. The scalar hypothesis lines of
`time_and_error_bounds` are, line by line, the leaf conclusions at these instances (J2):
t1 = Ik + Id is A1; Ik <= 2 pi is turn (i), (iv); |Id| <= M K, K <= 2 pi is integrated-twice;
dmax <= M S is Duhamel with A2; 0 <= S <= 4 is turn (ii).

## 5. What `--sorries` lists

For `clock_continuation`: the eight sorries `sorry_leaf_regularised_ode`, `sorry_leaf_duhamel`,
`sorry_leaf_integrated_twice`, `sorry_leaf_turn_integrals`,
`sorry_assembly_time_is_the_integral_of_r`, `sorry_assembly_duhamel_kernel_bound`,
`sorry_assembly_forcing_is_continuous_in_the_clock`, `sorry_assembly_polar_angle`.
For `clock_continuation_on_the_leaf_programs` (which imports the four leaf programs with `use`),
also the sorries inside them: `sine_of_a_difference_splits` (Duhamel), `sorry_fubini_triangle`
and `sorry_kernel_integral_over_a_turn` (integrated-twice), the four of turn-integrals, and the
calculus joins J1 to J4 of regularised-ode (four sorries in one theorem, `calculus_joins`).
All are calculus. Nothing else is listed.

## 6. Stale text to remove in `r2-g6a-clock-lemma` (not edited here)

* The .chem.py docstring and the md say the calculus is three sorries (`sorry_duhamel`,
  `sorry_integrated_twice`, `sorry_integrals_over_a_turn`) and "12 theorems, 3 on sorry". Point
  instead to this file: the four leaves plus A1 to A4.
* Say in its header that **S3 is used as the hypothesis J1** and is not proved there.
* Drop J2 (S1, Kepler identities) as a dependency: the time-0 identity is checked here.
* `clock_cannot_stop_short_of_a_turn` shows only t_star != 7. Replace by
  `the_clock_does_not_stop_short_of_a_turn`.
* (b) says T* >= 2 pi, the end of its section 3 says T* > 2 pi. Use the strict form.
* Its theorems `minimum_value_gives_the_hit_test_bound` and `a_square_below_a_square_bounds_below`
  exist in its program (checked); here they are `hit_test_bound` and `square_below_gives_bound`.

## 7. What is open

* The four leaves and A1 to A4: textbook calculus, by hand, as named sorries. chemlean has no
  integral, so a program cannot check them; a rule for integrals would be a chemlean pull request.
* S3 (J1): proof not audited here.
* Not run: the full suite, ruff. Run: `uv run chemlean` and `--sorries` on the program.
