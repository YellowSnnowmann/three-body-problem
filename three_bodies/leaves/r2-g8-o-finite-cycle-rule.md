# R2 leaf: a finite cycle rule that forces unbounded peaks on a rational start

Lemma r2-g8-o-finite-cycle-rule. Serves g8-o (kind: reduction). Status:
**proved-conditional**. The soundness theorem (Theorem 1) is shown in full
by hand, from the hypotheses (N1) to (N5) that define the rule. It rests on
three named joins, two of them read from sibling leaves (H, J-pi) and one
open (the checker, CS). Two corrections to the task statement are in
section 1. The program `r2-g8-o-finite-cycle-rule.chem.py` checks the
arithmetic and lists two `sorry`s (`the_trip_induction`,
`the_checker_is_sound`).

## Sources and joins

| Source | Status |
| --- | --- |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read**. Used: Claim 1 (`abs(D-R) <= r < a`), Theorem A (trichotomy), Lemma B. Proofs not rechecked. |
| [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | **read**. Used: the time bounds of a visit, with hypothesis H. Proofs not rechecked. |
| [t1-invariant-set-induction](t1-invariant-set-induction.md) | **read**. The template (Theorem A, B, section 3). |
| [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) | **read**. Used only in section 6 (`3/4 <= beta M <= 1`, conditional on its J1, J2). |
| Notes 41, 142, 143 | **not reopened**. Reached only through the o1, o2, o6 leaves above. Nothing here rests on them except as those leaves state. |
| Archimedes bounds `3 < pi < 22/7`, `sqrt2 < 3/2` | textbook, **quoted** |

Hand joins (no program checks them):

* **H.** On every leg of the rule the visit hypothesis of o2 holds:
  `-2/R^2 <= R'' <= -1/(2R^2)` for the turn radius R, and `S1 >= 1`. This
  is the output of note 41 section 1 at a large S1 (o2 takes it the same
  way). It is part of (N1) below, so it is a hypothesis of the rule and
  the checker has to certify it.
* **J-pi.** o2's constants in rational form: `c1 = pi/4 >= 3/4` and
  `C0 = (pi sqrt2 / 2) S^(3/2) <= (5/2) S^(3/2)`.
* **J-flow.** The group law of the flow and "an orbit with all gaps `>= d`
  on a bounded interval continues" (the repo's
  `only_a_collision_can_end_the_motion`). As in t1 join 3.
* **CS (open).** A finite certificate (rational boxes and validated
  enclosures) implies the real-state statements (N1) to (N5). This is
  `the_checker_is_sound`. It rests on leaves a6 and a7 and is not shown.
* **The existence of N** for a given x0 is a separate leaf. Nothing here
  says any x0 has a rule.

No float run is used anywhere. All constants are rational.

## 1. What the statement gets wrong

The task says: a closed set N, a map F with `peak(F^(k+1) x) >= lambda
peak(F^k x)` and `return time <= T0 peak^(3/2)`. Four points.

* **(P1) "Closed" cannot mean compact.** If N is compact and the peak
  M is continuous and finite on N, then M is bounded on N. But
  `M(F^k y) >= lambda^k M(y)` is unbounded. So the rule has no compact N
  (Proposition 3). N is closed only inside the set of states with a
  finite next peak, and it reaches toward the states with outer energy 0
  (peak infinity). In coordinates: a strict inequality `beta > 0`, or an
  unbounded coordinate. Closedness is **not used** by the soundness proof.
* **(P2) The bound `T0 peak^(3/2)` is not free.** By o2 the visit alone
  lasts at least `(3/2) M^(3/2) - 5 S1^(3/2)`. So `T0 < 3/2` is
  inconsistent with unbounded peaks (Proposition 2), and an accepted rule
  has `T0 >= 3/2` (really `T0 >= pi/2`). The upper bound on visit time is
  already o2's `pi M^(3/2)`. Only the compact passage after the visit is
  new in `T0`. The upper bound is **not used** to prove the conclusions.
  It gives the effective bound of Theorem 1 (vi).
* **(P3) The lower bound on trip times is what is needed, and o2 gives
  it.** The task lists "upper bound on return times". Zeno (t1, D2) is
  excluded by a lower bound, `tau >= (3/2) M^(3/2) - 5 S1^(3/2)`, and
  the peaks grow, so the times add up to infinity. No separate least trip
  time is needed. This is the one place o2 is used.
* **(P4) Which statements are about real states.** F maps real states.
  Only `x0` is rational. `chi_N` is evaluated once, at the start, as in
  t1 D1. The invariance (N2), (N3) is a statement for **all** real y in N,
  proved by the certificate, never by following one orbit.

## 2. Setting and the rule

Fix masses, G, energy `E < 0`, `a > P / (-E)` as in o1. X is the set of
real states with that energy and the centre of mass at rest, `phi_t` the
flow. For a state with a strictly nearest pair (gap `r < a`, the other two
gaps larger), R is the distance of the third body to the pair's centre
(o1). By o1 Claim 1, `abs(D - R) <= r < a` where D is the diameter.

Data of a **rule** `Rl`:

* `x0` an exact rational state;
* rational constants `S1 >= 1`, `d > 0`, `lambda > 1`, `T0 > 0`;
* a finite list of rational polynomial inequalities, defining the set N of
  states `y` in X with a strictly nearest pair, `R(y) = S1`, `R'(y) > 0`;
* finite certificates (rational boxes, validated enclosures) that the
  statements (N1) to (N5) below hold. The checker `Accept(Rl)` verifies
  them. It also rejects `lambda <= 1` and `T0 < 3/2` (Proposition 2).

Semantic content, to be certified:

* **(N1) Leg.** Every `y` in N has a time `sigma(y) > 0` with `R > S1` on
  `(0, sigma)`, `R = S1` at `sigma`, R of class C^2 on `[0, sigma]`, and
  H on the leg. Let `M(y) = max R` over `[0, sigma(y)]`.
* **(N2) Trip, clearance, invariance.** Every `y` in N has a time
  `tau(y) >= sigma(y)` with `F(y) := phi_tau(y)(y)` in N, the flow of y
  existing on `[0, tau(y)]`, and every pair distance of `phi_s(y)` at
  least `d` for `s` in `[0, tau(y)]`. The same `d` for all y.
* **(N3) Growth.** `M(F y) >= lambda M(y)` for all y in N.
* **(N4) Time bound.** `tau(y) <= T0 M(y)^(3/2)` for all y in N.
* **(N5) Entry.** There is `t* >= 0` with `phi_t*(x0)` in N, the flow of
  `x0` existing on `[0, t*]`, and all pair distances at least `d` there.
  (If `x0` is in N, `t* = 0`.)

"Rl accepted" means `Accept(Rl)`. The soundness of `Accept` is CS.

## 3. The statements

**Theorem 1 (soundness).** Assume (N1) to (N5), with H and `S1 >= 1`.
Then for the orbit of `x0`:

1. (exists) it exists for all `t >= 0`;
2. (no hit, gaps) every pair distance is `>= d` for all `t >= 0`;
3. (returns) there are times `s_0 < s_1 < ...` tending to infinity with
   `R = S1` at each, hence `D <= S1 + a`: the section is returned to
   infinitely often (Ret(S1 + a) of o1);
4. (peaks) there are times `p_k -> infinity` with `R(p_k) = M_k` and
   `M_k >= S1 (1 + k (lambda - 1))`, so `sup_k M_k = infinity`;
5. (limsup) `D(p_k) > M_k - a`, so `limsup D = infinity` and
   `liminf D <= S1 + a`: the orbit is in case (W) of o1 Theorem A. It is
   neither bounded nor escaping, and Lemma B (a) to (e) of o1 all hold;
6. (effective) the k-th launch time satisfies
   `t_k <= t* + T0 * sum over j < k of M_j^(3/2)` and
   `t_k >= (s/2)(k^2 - k) - c k` with `s = (3/2) S1 (lambda - 1)`,
   `c = 5 S1^2`.

**Corollary (the rule).** CS and `Accept(Rl)` give 1 to 6 for the
rational start `x0` of `Rl`.

**Proposition 2.** If (N1), (N2), (N4) hold and N has an orbit of trips
with `M_k -> infinity` then `T0 >= 3/2`. (So the checker may reject
`T0 < 3/2` at once.)

**Proposition 3.** If N is compact, M is continuous on N and finite, and
(N3) holds with N nonempty, then a contradiction follows. (So N is not
compact.) Join: continuity of M by the implicit function theorem at the
transversal turn `R' = 0`, `R'' < 0`. Not shown.

## 4. Proof of Theorem 1

Notation: `y_0 = phi_t*(x0)`, `y_(k+1) = F(y_k)`, `M_k = M(y_k)`,
`sigma_k = sigma(y_k)`, `tau_k = tau(y_k)`, `t_0 = t*`,
`t_(k+1) = t_k + tau_k`. By (N5) `y_0` is in N, and by (N2) every `y_k`
is in N. (chemlean: `the_trip_induction` holds the following steps 1 and
5 as one sorry.)

**Step 1 (orbit follows the launches).** Claim: for every k the flow of
`x0` exists on `[0, t_k]`, `phi_(t_k)(x0) = y_k`, and all pair distances
are `>= d` on `[0, t_k]`. Induction. `k = 0` is (N5). Step: the flow of
`y_k` exists on `[0, tau_k]` with distances `>= d` by (N2). By the
group law `phi_(t_k + s)(x0) = phi_s(y_k)` for `s` in `[0, tau_k]`. So the
flow of `x0` exists on `[0, t_(k+1)]`, the distances are `>= d`, and
`phi_(t_(k+1))(x0) = F(y_k) = y_(k+1)`. (J-flow, as in t1 section 3.2.)

**Step 2 (peaks grow).** `M_k > S1` since R rises from `S1` on a leg. By
(N3), `M_(k+1) >= lambda M_k`. Claim `M_k >= S1 (1 + k (lambda - 1))`.
Induction: `k = 0` since `M_0 >= S1`. If it holds for k then
`M_(k+1) >= lambda M_k >= lambda S1 (1 + k (lambda - 1))`, and
`lambda (1 + k (lambda - 1)) - (1 + (k+1)(lambda - 1)) =
k (lambda - 1)^2 >= 0`. (chemlean:
`one_step_of_the_bernoulli_bound`.) In particular `M_k -> infinity`,
since `lambda - 1 > 0`. This is item 4 for the peaks. The time `p_k` is
the turn time of the leg, in `[t_k, t_k + sigma_k]`. It exists since R is
continuous on a compact interval.

**Step 3 (a leg takes long; o2).** Each leg is a visit in the sense of
o2: `R = S1` at both ends, `R > S1` inside, H holds. By o2 item 2 and
J-pi, the duration obeys
`sigma_k >= 2 c1 M_k^(3/2) - 2 C0 >= (3/2) M_k^(3/2) - 5 S1^(3/2)`.
As `M_k >= S1 >= 1`, `M_k^(3/2) >= M_k`. As `S1 >= 1`, `S1^(3/2) <= S1^2`.
So `tau_k >= sigma_k >= (3/2) M_k - c` with `c = 5 S1^2`, and by Step 2,
`(3/2) M_k >= (3/2) S1 (1 + k (lambda - 1)) >= s k` with
`s = (3/2) S1 (lambda - 1) > 0`. So **`tau_k >= s k - c`**.

**Step 4 (the times add up to infinity).** Claim
`t_k - t* >= (s/2)(k^2 - k) - c k`. Induction: `k = 0` is `0 >= 0`. Add
`tau_k >= s k - c`:
`(s/2)(k^2 - k) - c k + s k - c = (s/2)((k+1)^2 - (k+1)) - c (k+1)`.
(chemlean: `the_time_reached_is_a_quadratic_in_the_number_of_trips`.)
If `s (k - 1) >= 2 (c + 1)` and `k >= 1` then
`(s/2)(k^2 - k) - c k = k ((s/2)(k - 1) - c) >= k`, so `t_k - t* >= k`
(chemlean: `the_time_exceeds_any_bound_after_enough_trips`). Hence
`t_k -> infinity`. This is where the Zeno case (t1, D2) is excluded.
The upper bound of item 6 is `tau_j <= T0 M_j^(3/2)` summed, from (N4).

**Step 5 (every time is covered; items 1, 2).** The intervals
`[t_k, t_(k+1)]` cover `[t*, infinity)` since `t_k -> infinity`. By
Step 1 and (N5) the orbit exists on `[0, infinity)` with every distance
`>= d`. Item 1 and item 2.

**Step 6 (returns; item 3).** Put `s_k = t_k + sigma_k`, in
`(t_k, t_(k+1))` since `tau_k >= sigma_k` and `phi_(sigma_k)(y_k)` is
inward (`R' < 0` there as R is strictly concave and `R > S1` before) while
`F(y_k)` is outward, so `tau_k > sigma_k`. At `s_k` the nearest pair has
`r < a` (o1: energy bound `-E <= P/r`), and `R = S1`. By o1 Claim 1
`D(s_k) <= S1 + a`. The `s_k` strictly increase and `s_k >= t_k -> infinity`.

**Step 7 (item 5).** By o1 Claim 1, at `p_k` the nearest pair has `r < a`
and `D(p_k) >= R(p_k) - r > M_k - a`. As `p_k >= t_k -> infinity` and
`M_k -> infinity`, `limsup D = infinity`. With Step 6,
`liminf D <= S1 + a < infinity`. So Theorem A of o1 gives case (W), and
Ret(S1 + a) holds, so Lemma B (a) to (e) of o1 holds: the orbit is
unbounded, and (d) holds for every B and T. (Here the o1 setting is
met: `E < 0`, a gap floor `d` and global existence, items 1 and 2.)
QED.

## 5. Proof of the two propositions

**Proposition 2.** By Step 3, `tau_k >= (3/2) w_k - 5 S1^(3/2)` with
`w_k = M_k^(3/2)`, and by (N4) `tau_k <= T0 w_k`. So
`(3/2 - T0) w_k <= 5 S1^(3/2)`. If `T0 < 3/2`, then, with
`w_k >= M_k >= S1 (1 + k (lambda - 1))`, we get
`(3/2 - T0) S1 (lambda - 1) k <= 5 S1^(3/2)` for every k. That is false
for large k. (chemlean: `a_small_T0_forces_a_bounded_number_of_trips`.)
QED. From o2 the true bound is `T0 >= pi/2` (take the exact `c1`).

**Proposition 3.** Take y in N. `M(F^k y) >= lambda^k M(y) >=
M(y)(1 + k (lambda - 1))`. All `F^k y` are in N, N compact, M continuous,
so bounded on N by some B. Take k with `M(y)(1 + k(lambda - 1)) > B`.
Contradiction. QED. The same argument shows that `F` has no fixed or
periodic point in N.

## 6. Where (N3) can come from: binding contraction

The leaf o6 gives the peak from the binding `beta` at the peak:
`3/4 <= beta M <= 1` (conditional on its J1 and J2). Suppose N is given by
a binding coordinate and the certificate shows `beta(F y) <= beta(y) / mu`
with rational `mu > 4/3`. Then `M(F y) >= (3 mu / 4) M(y)`, so (N3) holds
with `lambda = 3 mu / 4 > 1`. Proof: `beta' M' >= 3/4`,
`mu beta' M <= beta M <= 1`, so `beta' (M' - (3 mu / 4) M) >= 0` and
`beta' > 0`. (chemlean: `binding_contraction_gives_peak_growth`.)

The factor `3/4` of o6 costs a loss: contraction by `mu <= 4/3` gives no
peak growth by this route. The sharper form of o6,
`1 - H^2/(2M) <= beta M <= 1`, would give `lambda` near `mu` for large M.
It is not used here.

Consequence for the shape of N. The margin `u = beta` of t1 tends to 0
along the cycle, so t1 Theorem A (uniform margin `u0`) does **not**
apply. This rule is a case of t1 Theorem B, whose induction gives
NOHIT and the return structure, plus here (N3), which gives unbounded
peaks, something Theorem B alone does not.

## 7. What is shown and what is not

Shown (by hand, with the arithmetic checked in chemlean):

* Theorem 1 and Propositions 2, 3, on (N1) to (N5), H, J-pi, J-flow.
* The rule's static checks: `lambda > 1` and `T0 >= 3/2`.
* The induction of t1, with o2 giving the least trip time and o1 giving
  the equivalence of peaks and limsup. No float anywhere.

Not shown:

* **CS**: that a finite certificate establishes (N1) to (N5) for all real
  y in N. The hypotheses are universal over a real set. A verifier must use
  validated enclosures over boxes, not one orbit (t1 section 2, note 108
  warning). Open.
* **Existence of N** for any rational x0. Open, separate leaf. A rule that
  fits o6's cycle needs the binding contraction of section 6 on all of N.
* **H** on every leg of N, and that the leg ends strictly inward and the
  next launch is strictly outward (Step 6). Part of the certificate (N1),
  (N2).
* That `D` is the right gauge when the nearest pair switches during the
  passage. Only the leg needs a fixed strictly nearest pair, since
  Steps 6, 7 use the nearest pair at one instant each.

`--sorries` on `r2-g8-o-finite-cycle-rule.chem.py` lists exactly
`the_trip_induction` (Step 1 and 5 as a hand join) and
`the_checker_is_sound` (CS). The program does not touch
`general_theorem.chem.py`, so the `--sorries` of that file is unchanged
and was not run.

## 8. Status

**proved-conditional.** Theorem 1 holds as a theorem about hypotheses
(N1) to (N5). The rule is sound if the checker is (CS). Corrections to the
statement: closed means not compact (P1), `T0` has a floor of `3/2` (P2),
the lower bound on trip time is what the induction needs (P3). The
statement as written is otherwise well-posed.
