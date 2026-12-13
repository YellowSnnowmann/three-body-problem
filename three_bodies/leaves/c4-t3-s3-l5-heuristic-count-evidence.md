# c4-t3-s3-l5. Heuristic count of rational starts in the KAM region (evidence only)

Serves core problem c4-t3 (T3), strategy S3 (coincidence route), lemma l5.
Program: `c4-t3-s3-l5-heuristic-count-evidence.chem.py`. `uv run chemlean FILE` reports
"not finished (26 theorems; resting 10 on sorry)". The 16 others are exact and pass. No false claim.

**Status: reduced, with a corrected statement. Not proved, not refuted.**
This is the second pass. The first pass found that the lemma is ill-posed in two places and gave
two exact toys with opposite answers. This pass adds four things:

* **Theorem A (sharper).** Knowing the count `N_X(H)` is the same as deciding every start of
  height at most `H`. Finite-time data can only ever certify upper bounds. So a count can confirm
  the "No" side of the S3 dichotomy at a given height, and can never confirm "Yes" (section 2).
* **Theorem B (the correct comparison).** The measure the count should be compared with is the
  limit law of the height, not Lebesgue. And the measure gives only an upper bound on the share:
  `limsup N_X/N <= nu(closure X)`, `liminf >= nu(interior X)`. Under Herman the window is
  `[0, nu(closure X)]`, and the toys reach both ends (section 3).
* **Toy 3 (new).** A continuous, computable frequency map for which `X` has the same shape
  (closed, nowhere dense, positive measure) and membership of rational starts is **undecidable**:
  start `r_n` is in `X` iff Turing machine `n` never halts. So the S3 dichotomy is really a
  **trichotomy**, and "Yes" has a tame form (toy 2) and a wild form (toy 3) (section 5).
* **A correction to the float evidence.** The first pass's float run was in a system with two
  degrees of freedom, where invariant tori trap and `X` can have interior. It does not test the
  Herman regime at all (section 7).

The direction of the dichotomy is **not** settled. The expectation stated with the lemma ("rational
starts in X off Z exist") is neither supported nor refuted, and Theorem A says why no count can
support it.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Herman: `X` has empty interior | **quoted** through S1-l2 (`c4-t3-s1-l2-...md`, **read** in this repo in pass 1). Herman's text **not read**. |
| Arnold-Fejoz KAM: positive measure of bounded orbits | **named by Herman, not read.** Used only as the premise `mu(X) > 0`. |
| `c4-t3-s3-l1-collapse-off-strata.md` (Theorem 1, the dovetail halts exactly off `X`) | **read** (sections 1 to 3). Theorem A uses its Theorem 1 as stated. |
| `c4-t3-s2-l4-standard-strata-exact.md` (Euler and Lagrange strata are in `Z`) | grep-read only (the lines on Euler). Used in section 8 to rule out a cheap example. |
| Legendre (convergents), Liouville, Roth, Khinchin | textbook, recalled, **not read**. |
| Farey count of fractions in an interval (J-F) | textbook, recalled, **not read**. Named `sorry`. |
| Portmanteau theorem; equidistribution of rationals of bounded height (J-P) | textbook, recalled, **not read**. Named `sorry`. |
| Undecidability of the halting problem (J-U) | textbook. Named `sorry` together with the hand proof of toy 3. |
| KAM in two degrees of freedom traps orbits in an energy level (Arnold, Moser) | textbook, recalled, **not read**. Used in section 7 only. |
| Bombieri-Pila (1989), Pila-Wilkie (2006) | **named from memory, not read.** Section 8 remark only. Nothing rests on them. |
| Celletti-Chierchia, Locatelli-Giorgilli (computer-assisted KAM) | **named from memory, not read.** Nothing rests on them. |

Hand joins that no program checks:

* (J-A1) Theorem A uses l1's Theorem 1: the dovetail on a rational start halts iff the start is not
  in `X`. That rests on F1 and F2 of LEAF_B (l1's `sorry` J-F). Not rechecked here.
* (J-K) The Kepler reduction (section 6). Hand proof.
* (J-L) The law of `sqrt(a/b)` for starts of height at most `H` (toy 2). Hand area computation.
* (J-T3) The hand proof that toy 3's map is continuous and computable and that its `X` has the
  stated shape (section 5). The program checks the finite exact parts only.
* (J-R) The float run of section 7 is a float. Its script is described, not in the repo.

Every number is marked **exact** (integer or fraction arithmetic in the program), **float**, or **hand**.

## 1. Setting

Fix rational masses and a coordinate box `B` (after a rational affine change) of dimension `m`.
The height of `a/b` in lowest terms is `max(|a|, b)`; of a point, the maximum over its coordinates.
`N(H)` is the number of rational points of `B` of height at most `H`, and `N_S(H)` the number in `S`.
`X` is the set of starts with no hit and bounded size (the set of S1). `X_T` is the set of starts
with no hit and size at most `R` up to time `T`. Then `X subset X_T' subset X_T` for `T <= T'`, and
`X = intersection of the X_T` is the named `sorry` `finite_time_survival_set_decreases_to_X`.
`Z` is the union of the special standard strata (l1, section 1).

## 2. Theorem A: the count is exactly as hard as the decision

Write `D_H` for the problem "given a start of height at most `H`, is it in `X`?".
By l1's Theorem 1 (J-A1) there is one procedure, the dovetail of the hit search and the
positive-speed escape search, that halts on a rational start exactly when the start is not in `X`.

**Theorem A.** Assume J-A1.

1. `N_X(H)` can be computed from above: it is the limit of the computable non-increasing sequence
   `N(H) - #{starts of height <= H whose dovetail has halted within s steps}`.
2. From the number `N_X(H)` alone, membership in `X` of every start of height at most `H` can be
   computed. Conversely, deciding `D_H` gives `N_X(H)`. So `H -> N_X(H)` is computable iff
   membership of rational starts in `X` is decidable.
3. The same holds off `Z`: replace `N_X(H)` by `N_{X minus Z}(H)` (membership in `Z` is decidable).
4. In the arithmetic hierarchy, "`x in X`" for one rational start is a `Pi_1` statement, the S3
   answer "Yes" (some rational start off `Z` is in `X`) is `Sigma_2`, and the collapse "No" is `Pi_2`.
5. A finite simulation of every start up to time `T` proves only statements of the form
   `N_X(H) <= k`. It proves "No at height `H`" (`N_{X minus Z}(H) = 0`) when every dovetail halts,
   and it can never prove `N_X(H) >= 1`.

*Proof.* (1) The set of starts of height at most `H` is finite and listable. A start stops being
counted when its dovetail halts, and by J-A1 that happens exactly for the starts not in `X`. So the
sequence falls to `N_X(H)` and stays there.
(2) Given `k = N_X(H)`, run all dovetails in rounds until `N(H) - k` of them have halted. This
happens, because exactly that many halt. The ones that have not halted are then the starts in `X`,
since no further start can halt. The converse is counting.
(3) The same argument on the finite set of starts off `Z`.
(4) "`x in X`" is "for every `s`, the dovetail has not halted by step `s`". Then "Yes" is
"there is `x` off `Z` with `x in X`", and "No" is its negation.
(5) A finite simulation sees only halting events or their absence up to time `T`. A halting event
removes a start, so it proves an upper bound. The absence of an event up to `T` is consistent with
a halt at `T + 1`, so it proves nothing about membership. QED (given J-A1).

The program checks (2) and the monotone shape of (1) on every table of 4 starts with halting steps
in `{never, 1, ..., 4}`: `the_exact_count_recovers_membership_of_every_start`,
`finite_time_counts_are_upper_bounds_that_only_fall` (exact, pass).

**What this does to the lemma.** The lemma asks for counts "that stay in the KAM region for a
validated finite time `T(H)`". A validated finite-time test is a simulation, so by (5) it gives
upper bounds only. A validated `T(H)` that makes the count exact would, by (2), decide `D_H`.
The lemma's expected direction, "Yes", is exactly the direction that no finite simulation can
certify. A proof of "Yes" must use a membership argument that is not a simulation: an invariant
set, or an arithmetic proof like toy 2's (section 4).

**Remark.** The first pass gave Proposition 1: `N_X(H) <= N_{X_T}(H)`, equal for `T >= T_0(H)`.
That is the special case of (1) and (5) with continuous time, and it needs `X = intersection X_T`.

## 3. Theorem B: what the measure can and cannot say

**Correction of the reference measure.** The rational points of height at most `H` in `B` do not
in general equidistribute to Lebesgue measure. They equidistribute to a limit law `nu_B` of the
height (J-P). For a box inside `(-1, 1)^m` the height of `a/b` is `b` and `nu_B` is uniform. For
`[1, 4]` with `a/b`, the height is `a` and the law has density `(4/3) r^-2`. Exact check at height
160: the share of starts with `a/b <= 2` is `3904/5856 = 2/3`, while Lebesgue would give `1/3`
(`the_count_follows_the_height_law_not_lebesgue`, exact, passes). So "compare the count with the
measure" must mean `nu_B`, not the Liouville or Lebesgue measure of the region.

**Theorem B (hand, given J-P).** Let `nu_H` be the uniform measure on the rational points of `B` of
height at most `H`, and assume `nu_H -> nu_B` weakly (J-P). Then for any set `S` in `B`,

    nu_B(interior S)  <=  liminf N_S(H)/N(H)  <=  limsup N_S(H)/N(H)  <=  nu_B(closure S).

*Proof.* The portmanteau theorem (J-P) applied to the open set `interior S` and the closed set
`closure S`, with `N_S/N` squeezed between the two. QED.

Under Herman `interior X` is empty, so the theorem gives `0 <= liminf <= limsup <= nu_B(closure X)`.
**The measure is an upper bound and nothing more.** Both ends occur with the same shape of `X`:

* Toy 1 (section 4): share `0` for every `H`, while `nu(closure X) > 0.7`. Lower end.
* Toy 2 (section 4): shares `0.894, 0.859, 0.845, 0.833` at `H = 20, 40, 80, 160` (exact), against an
  exact enclosure `nu(X) in [0.8171, 0.8278]`. It sits at the upper end. That the limit is exactly
  `nu(X)` is not proved; the numbers are exact finite counts.

**Proposition 3 (hand, from pass 1).** In `[0, 1]^m` there is a closed, nowhere dense set of volume
more than half with no rational point. (Cover the `k`-th rational by a ball of radius `eps 2^-k`.)
Its union with the rational points has the same measure and holds them all. So measure, Baire
category and empty interior do not decide S3. Arithmetic check: `total_length_of_the_cover_is_below_two_eps`.

A set whose boundary has measure zero (Jordan measurable) has `N_S/N -> nu_B(S)`. `X` under Herman
is the opposite case: it has empty interior, so `X` lies in its own boundary and the boundary has
positive measure. This is why the naive heuristic has no theorem behind it.

## 4. Toys 1 and 2 (from pass 1, exact)

The Diophantine class `Sigma = {w in [1, 2] : |w - p/q| >= eps/q^3 for all p, q >= 1}`, `eps = 1/20`.
It is closed, nowhere dense, of measure at least `1 - 2 eps (zeta(2) + zeta(3)) > 0.7`.
The toy `X` is `w^-1(Sigma)` for a frequency map `w` of the start `r = a/b`.

**Toy 1: `w = r`.** A rational is never in `Sigma` (take `p/q = r`). No rational start is in `X`.
Program: `rational_frequency_map_leaves_no_rational_start_in_X`.

**Toy 2: `w = sqrt(a/b)`.** The stratum `Z` is `ab` a square (`w` rational); exact check
`square_ratio_stratum_is_exactly_the_rational_frequencies`. Off `Z`, `w` is a quadratic irrational.

*Proposition 4 (hand, Legendre).* Off `Z`, membership in `Sigma` is a finite check of convergents.
A violation `|w - p/q| < eps/q^3 <= 1/(2q^2)` forces `p/q` to be a convergent. For a convergent,
`q_k^2 |q_k w - p_k| >= q_k / (A + 2)` with `A` the largest partial quotient (finite: the expansion is
periodic). So no convergent with `q_k >= (A + 2)/eps` violates. Checked against brute force
(`q <= 150`, height `<= 12`): `convergent_test_equals_brute_force_on_a_small_range`.

*Proposition 5 (hand, exact test).* Off `Z` at height `<= H`: `|w - p/q| >= 1/(3 H^2 q^2)` when
`|w - p/q| <= 1`. Test: `liouville_lower_bound_for_the_diophantine_constant`.

Exact counts (`the_square_stratum_is_thin_in_the_count`):

| `H` | starts in `[1, 4]` | on `Z` | in `X` | share off `Z` |
| --- | --- | --- | --- | --- |
| 20 | 98 | 4 | 84 | 0.894 |
| 40 | 368 | 7 | 310 | 0.859 |
| 80 | 1476 | 12 | 1237 | 0.845 |
| 160 | 5856 | 24 | 4857 | 0.833 |

Measure enclosure (density `(8/3) w^-3`, J-L): `nu(X) in [0.8171, 0.8278]`, exact
(`share_of_rational_starts_in_X_matches_the_measure_of_X`).

In toy 2 membership is decidable off `Z`, and the proof of membership is a finite arithmetic
computation that is not stable under perturbation. This is "Yes, tame".

## 5. Toy 3: the same shape, and undecidable membership

**Construction.** Let `r_n = p_n/q_n` be the convergents `3/2, 7/5, 17/12, ...` of `sqrt 2`
(`p^2 - 2q^2 = +-1`), and `rho_n = 1/(10 q_n^2)`, `J_n = (r_n - rho_n, r_n + rho_n)`.
Fix an enumeration of Turing machines. Put `v_n = sqrt 2` if machine `n` never halts, and
`v_n = p_(n+t+1)/q_(n+t+1)` if it halts at step `t`. Define `w : [1, 2] -> R` by `w(x) = x` off the
`J_n`, and on `J_n` by the tent

    w(x) = x + (v_n - r_n) (1 - |x - r_n| / rho_n).

Let `X3 = w^-1(Sigma)`.

**Theorem C (hand, J-T3; finite parts exact).**

1. The `J_n` are pairwise disjoint and do not contain `sqrt 2`. So `w` is well defined.
2. `w` is continuous and computable.
3. `X3` is closed, nowhere dense, and has measure at least `0.7 - 0.1 > 0.6`.
4. `r_n in X3` iff machine `n` never halts. So membership of rational starts in `X3` is
   undecidable (it is `Pi_1`-hard), and the S3 answer is "Yes" (infinitely many machines never halt).

*Proof.* Facts about the convergents: `|sqrt 2 - p/q| = 1/(q (p + q sqrt 2))`, and
`2q < p + q sqrt 2 < 3q`, so `1/(3q^2) < |sqrt 2 - p/q| < 1/(2q^2)`. Also `q_n >= 2^n`, and
`q_(n+2) >= 3 q_n`. (Exact for `n <= 40`: `pell_convergents_lie_between_one_third_and_one_half_over_q_squared`.)

(1) `rho_n = 1/(10 q_n^2) < 1/(3 q_n^2) < |r_n - sqrt 2|`, so `sqrt 2` is not in `J_n`. Convergents
alternate sides of `sqrt 2`. Two on opposite sides are separated by `sqrt 2`. For `m > n` on the same
side, `q_m >= 3 q_n` and `|r_n - r_m| = |r_n - sqrt 2| - |r_m - sqrt 2| > 1/(3q_n^2) - 1/(18 q_n^2)`
`= 5/(18 q_n^2)`, while `rho_n + rho_m <= 1/(10 q_n^2) + 1/(90 q_n^2) = 1/(9 q_n^2) = 2/(18 q_n^2)`.
Exact check for `n <= 30`: `the_tents_are_disjoint_and_miss_sqrt2`.

(2) Each tent is continuous and equals `x` at both ends of `J_n`. On `J_n`,
`|w(x) - x| <= |v_n - r_n| <= |v_n - sqrt 2| + |r_n - sqrt 2| < 1/q_n^2`, which tends to `0`. The only
limit point of the `J_n` is `sqrt 2`, where `w = x` is continuous. So `w` is continuous.
Computable: `v_n` is a computable real uniformly in `n`. Run machine `n` for `s` steps. If it has
halted at `t <= s`, `v_n` is known exactly. If not, `p_(n+s+1)/q_(n+s+1)` is within
`1/q_(n+s+1)^2 <= 4^-(n+s+1)` of `v_n`, whichever value it has. Then `w(x)` is computed from `x` to any
precision (decide which `J_n` an approximation of `x` lies near; only finitely many `J_n` are
farther than any given distance from `sqrt 2`, and near `sqrt 2` the bound `1/q_n^2` controls `w - x`).
Bound checks for halting values (`n <= 20`, `t <= 12`, exact):
`a_halting_value_keeps_the_tent_slopes_nonzero` (`rho_n < |v_n - r_n| < 1/q_n^2`).

(3) Closed: `w` continuous, `Sigma` closed. Off the `J_n`, `X3` is `Sigma` minus the `J_n`, which
is nowhere dense. On `J_n`, `w` is affine on each half with slope `1 +- (v_n - r_n)/rho_n`. The
slope is not zero: if `v_n = sqrt 2` it is irrational, and if `v_n` is rational then
`|v_n - r_n| > rho_n` (checked above; by hand `> 1/(3q_n^2) - 1/(2 q_(n+2)^2) >= 1/(3q_n^2) - 1/(18 q_n^2)`
when `v_n` is on the same side, larger otherwise). An affine bijection pulls a nowhere dense set
back to a nowhere dense set. Measure: `X3` contains `Sigma` minus the union of the `J_n`, of measure
at least `0.7 - sum 2 rho_n > 0.6` (`the_tents_have_small_total_length`: `sum 2 rho_n < 1/10`, exact).

(4) `w(r_n) = v_n`. If machine `n` never halts, `v_n = sqrt 2`, which is in `Sigma`
(`sqrt2_is_in_the_diophantine_class`, exact by the toy 2 check). If it halts, `v_n` is rational,
never in `Sigma`. So `r_n in X3` iff `n` never halts. If membership of rational starts were
decidable, so would be the halting problem (J-U). Bookkeeping check:
`a_coded_start_is_in_X_iff_its_machine_never_halts`. QED (J-T3, J-U).

**What toy 3 shows.** Everything that S1 and S2 know about the real `X` at the level of shape holds
for `X3`: closed, nowhere dense, positive measure, membership `Pi_1` at rational points, rational
points present. Yet membership is undecidable. So no argument that uses only the shape can give a
decision procedure, and the dichotomy of S3 is a trichotomy:

| Outcome off `Z` | Toy | Consequence for D |
| --- | --- | --- |
| No: no rational start in `X` | 1 | D decidable by the dovetail (l1, Theorem 1) |
| Yes, tame: rational starts in `X`, membership decidable by an exact non-simulation proof | 2 | D decidable, by perturbation-unstable proofs; T3-BV fails under Herman |
| Yes, wild: membership not decidable | 3 | D undecidable |

The real system is not of the form `w^-1(Sigma)`, so the table is a map of possibilities, not a
result. What separates the tame and the wild case in the toys is the regularity and arithmetic of
`w`: toy 2's `w` is algebraic, toy 3's `w` is a tent built from the halting problem. The real flow is
real-analytic with rational data. Whether analyticity alone excludes the wild case is open even for
toys (named `sorry` `an_analytic_frequency_map_can_be_wild`). I do not know a construction with an
analytic `w`; the difficulty is that an analytic `w` cannot be changed near one point without
changing it everywhere.

## 6. The real system at zeroth order (hand, J-K; from pass 1)

Two planets around a central mass, rational masses and start, `G = 1`. For body `i`,
`1/a_i = 2/r_i - v_i^2/mu_i` with `r_i = sqrt(rho_i)`, `rho_i` rational. So `a_i` is in
`Q(sqrt(rho_i))` and the mean-motion ratio `w = n_1/n_2` has `w^2` in `Q(sqrt(rho_1), sqrt(rho_2))`:
`w` is algebraic of degree at most 8. It is rational (an exact osculating resonance, a stratum) or an
irrational algebraic number, hence not Liouville (Liouville, Roth; not read). So at zeroth order the
real system looks like toy 2, not toy 1 and not toy 3. This is a mechanism for "Yes, tame" at
that order and no more:

1. KAM for the planetary problem needs the full frequency vector, including the secular
   frequencies (from Laplace coefficients, hypergeometric in the semi-axis ratio). Their arithmetic at
   rational data is unknown to me (named `sorry`, J-S). Values of hypergeometric functions at
   algebraic points can be transcendental, so the toy-2 finiteness need not survive.
2. Diophantine frequencies are an input to KAM, not a proof that a start lies on a torus.
3. `X` is larger than the KAM set.

## 7. Float evidence, and why it does not test the Herman regime

Pass 1 ran the planar circular restricted problem (`mu = 1/1000`, massless third body, RK4 step
0.02, a box near the secondary's orbit; full description below). **Float, unvalidated.**

Result 1 (`T = 600`, 4000 samples each, binomial sd 0.008): survival share 0.486 for uniform reals;
0.512, 0.474, 0.475, 0.488, 0.465 for rational starts of height 32, 64, 128, 256, 512.
`N(H)` is exact (1081 at `H = 32`, all run; `1.43e15` at `H = 512`) and grows like `H^8`.
Result 2 (uniform reals, 3000 samples): share 0.623, 0.549, 0.495, 0.475, 0.462, 0.458, 0.451 at
`T = 75, 150, ..., 4800`. Still falling.

Box: `x in [0.78, 0.92]`, `y in [-0.03, 0.03]`, `vx in [-0.03, 0.03]`, `vy in [0.20, 0.27]` in the
rotating frame with primaries at `(-mu, 0)` and `(1 - mu, 0)`. Survival: distance to the secondary
`>= 0.05` and `0.4 <= |(x, y)| <= 1.5` up to `T`. Rational starts: products of reduced fractions of
height `<= H` in each coordinate interval.

**Correction (new, hand; the KAM fact is quoted).** This system has two degrees of freedom. An energy
level (Jacobi level) is three-dimensional, and an invariant 2-torus in it cuts it in two. Where KAM
tori exist, the region between two of them is invariant, so `X` restricted to that level contains
an open set of the level. The Herman premise (empty interior) is a statement for three or more degrees
of freedom, where tori do not separate (the c1-c3 leaf, title read). So:

* In the float run's system, `X` can have interior, and then Theorem B gives
  `liminf N_X/N >= nu(interior X) > 0`. Agreement of rational and real survival shares is what that
  predicts. It is not evidence about the Herman regime.
* The survival share at finite `T` is the share of `X_T`, an upper bound (Theorem A (5)).
* The run is outside the repo's class (massless body) and uses a non-validated integrator.

So the float evidence of pass 1 has to be withdrawn as evidence for S3. It remains a correct
illustration of Theorem A (counts at finite `T` fall and do not settle).

**What a relevant float experiment would need.** Three or more degrees of freedom off `Z` (the
reduced planar three-body problem has three), a region where KAM tori are known to exist, and a
validated integrator. Even then, by Theorem A (5), it gives upper bounds only. I did not run it.

## 8. Remarks on where the arithmetic mechanism must come from

1. **No cheap rational point of `X` off `Z`.** A rational relative equilibrium or homographic
   start (Euler, Lagrange) gives a rational start of `X`, but these lie on the Euler and Lagrange
   strata, which are in `Z` (s2-l4, grep-read). Periodic orbits through rational points would lie on
   one-dimensional invariant varieties, which l1 puts in its N-set, not in "dense off `Z`".
2. **One torus holds few rational points.** By Bombieri-Pila and Pila-Wilkie (named from memory,
   **not read**, nothing rests on it), a compact analytic torus that is not algebraic holds
   `O(H^epsilon)` rational points of height at most `H`. If "Yes" held with positive density
   (`N_X ~ c N(H)`, of order `H^(2m)`), the rational points would sit on at least `H^(2m - epsilon)`
   different tori: one coincidence per torus, not many on one. The uniform form of Pila-Wilkie needs
   a definable family, and the KAM family over a Cantor set of frequencies is not one, so this gives no
   bound on `N_X`.
3. **The mechanism in toy 2 is periodicity.** The infinite `Pi_1` check closes because the
   continued fraction of a quadratic irrational is periodic. An analogue for the real system would be
   an exact arithmetic description of the frequency vector at rational data (algebraic, or values of
   functions with known effective irrationality measures). Section 6 gives this only at zeroth order.

## 9. What the lemma yields, as precise statements

* **(A) proved, given J-A1.** `N_X(H)` is computable from above; computing it exactly is equivalent
  to deciding every start of height at most `H`; finite simulations prove only upper bounds, so they
  can confirm "No at height `H`" and never "Yes". "Yes" is `Sigma_2`, "No" is `Pi_2`.
* **(B) proved, given J-P.** The right reference is the height law `nu_B`, not Lebesgue (exact check).
  `nu(interior X) <= liminf N_X/N <= limsup N_X/N <= nu(closure X)`; under Herman the window is
  `[0, nu(closure X)]`. A fat nowhere dense set may hold no rational point.
* **(C) proved, exact.** Toy 1: none. Toy 2: decidable off a thin `Z`, shares at the top of the window.
* **(C') proved, given J-T3 and J-U (new).** Toy 3: same shape, undecidable rational membership.
  The dichotomy is a trichotomy (No / Yes tame / Yes wild).
* **(D) hand.** At zeroth order the real frequency ratio at a rational start is resonant or
  algebraic irrational: toy-2-like, not toy 1 or 3.
* **(E) withdrawn as evidence.** The pass-1 float run is in a two-degree-of-freedom system where
  `X` can have interior; it does not test S3. It only illustrates (A).
* **(F) open, named.** Secular arithmetic at rational data (J-S); whether an analytic map can be wild;
  the dichotomy itself for the real system.

**Corrected lemma.** *Finite-time counts of rational starts give only upper bounds on `N_X(H)`, and an
exact count is a decision procedure (A). The measure bounds the asymptotic share from above only,
and with respect to the height law (B). Which of the three outcomes holds depends on the arithmetic
of the dynamics at rational data, which no count and no shape argument can supply (C, C').*

## 10. Run and check

```sh
uv run chemlean three_bodies/leaves/c4-t3-s3-l5-heuristic-count-evidence.chem.py
uv run chemlean --sorries three_bodies/leaves/c4-t3-s3-l5-heuristic-count-evidence.chem.py
```

"not finished (26 theorems; resting 10 on sorry)". The `--sorries` list: portmanteau window (J-P),
toy 3's hand proof with the halting problem (J-T3, J-U), the analytic wild map (open), the Kepler
reduction (J-K), the Farey count (J-F), `X = intersection X_T`, Arnold-Fejoz (J-A), Herman (J-H),
the secular arithmetic (J-S), and the S3 dichotomy itself.
