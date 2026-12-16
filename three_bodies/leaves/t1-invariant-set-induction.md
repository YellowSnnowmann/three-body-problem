# T1: one induction over trips (safe family, map Phi, margin)

Status: **proved-conditional**. The abstract induction is shown in full
below, by hand, on named hypotheses. The statement as posed is ill-posed
in four places. Section 1 gives the corrected statement. Nothing here
proves S, R or M. It says exactly what each must deliver.

## Joins made by reading, and sources

Hand joins (no program checks them):

1. Sections 3 and 4 (the induction and the covering of time) are hand
   proofs. In the program they are the join J-IND, written out in the
   docstring of `the_induction_over_real_states`, which checks only
   T_n >= n tau0. They were a sorry until 2026-12-16.
2. NOHIT means every pair distance is at least d at every time t >= 0.
   This is the convention of `the_end_state.totum.py`. A hit is a
   distance below d.
3. With NOHIT on [0, T) and bounded size, the solution continues past T.
   The repo states this as `only_a_collision_can_end_the_motion` in
   `for_ever_after` (quoted from the docstring of the_end_state, the
   theorem itself not re-read here). I use it only in Remark 3.3.
4. That the leaves S, R, M of LEAF_B.md, as worded there, give the
   inputs (b), (c), (d) below is a join by reading.

Sources:

| Source | Status |
| --- | --- |
| LEAF_B.md, sections "How to read", "B to the encounter problems" | read |
| the_end_state.totum.py, docstring and header (lines 1-50, grep of NOHIT) | read in part |
| notes/108-b-tail-work.md, first 40 lines | read in part; only its claim "work on binaries outside S can have infinite integral" is used, as a warning |
| totum docs/specs/language.md, every-case.md (`repeats`) | read |
| Lindemann-Weierstrass theorem (section 5) | quoted from memory, not read here; nothing rests on it |

## 1. What is wrong with the statement, and the corrected one

As posed, the lemma has four defects.

* **(D1) Phi(x) is not rational, so chi_K cannot be run on it.** The
  statement asks that "rational x in K stays rational-checkable at each
  step". There is no reason for that, and the proof does not need it.
  Phi(x0) is a state of the flow of an ODE at an event time. Even in
  the two-body radial fall the time to reach a rational radius is
  transcendental (section 5). Correct form: K is a set of **real**
  states. chi_K is evaluated **once**, at the rational start x0.
  Every later state is in K by a **universal** statement over real
  states, Phi(K) inside K. That statement is proved once, by the leaves
  S, R, M, with real or interval arguments. It is never evaluated on
  Phi(x0).
* **(D2) Zeno.** Hypotheses (a)-(c) do not cover all times. If the trip
  times tau(y_n) sum to a finite T*, the trips cover only [0, T*).
  The orbit goes on after T*, and nothing says it stays safe. Need a
  new hypothesis (b2): a least trip time, or divergent sum. Section 3.4
  shows the need with an exact sum, and the program checks it.
* **(D3) Final trips.** A trip can be infinite: a bounded tail with no
  next launch (the compact tail of S2, or the case M0). Then Phi(y) is
  undefined. So Phi is a partial map, and tau(y) is in (0, infinity].
  The lemma must say what (b) and (c) give on such a trip.
* **(D4) The "O-case" is excluded, not covered.** Hypothesis (c) gives
  one diameter bound for all trips. So unbounded returns cannot occur.
  Under (a)-(c) the dichotomy "finite trips or uniform excursions,
  otherwise O-case" has one branch: always uniform. If the margin
  has no positive lower bound, the induction still gives NOHIT, but
  it gives no diameter bound and it does not prove that peaks diverge
  (that is O2). See Theorem B.

Also, (c) says "D(u0) depends only on u0". I need D nonincreasing in u,
so that a larger margin on a trip never gives a larger bound. I state it.

### Setting

Fix masses, G, d > 0 and negative total energy E. X is the set of real
phase states with E and zero centre of mass motion. Let phi_t(y) be the
maximal flow. For y in X let

    floor(y, [0,t]) >= d    mean:  every pair distance of phi_s(y) is >= d for 0 <= s <= t.

diam(y, [0,t]) is the largest pair distance on [0,t]. "Margin" u(y) is
as in LEAF_B.md: inner pair energy minus E at the state y (turn or
launch state), a real number.

### Data

* **K** inside X, a set of real states ("launch states").
* **chi_K**: a procedure that, for every rational state x, halts and
  answers whether x is in K. (This is hypothesis (a).)
* **tau**: K -> (0, infinity].
* **Phi**: {y in K : tau(y) < infinity} -> K. (Defined only on
  finite trips. No need to define it elsewhere.)

### Hypotheses

* **(a) Decidable start.** chi_K halts on rational x and is correct
  for the real set K. (Join: chi_K decides the true set, not a float
  neighbour of it.)
* **(b) Floor on each trip, and the next launch.** (Part of (b): the
  flow of y exists on the whole interval below, so no collision or blow-up
  occurs there. The group law used in 3.2 needs an autonomous flow.) For every y in K:
  floor(y, [0,tau(y)]) >= d, where [0,tau(y)] means [0,tau(y)) when
  tau(y) is infinite. If tau(y) < infinity then phi_{tau(y)}(y) = Phi(y).
  The same d for every y in K.
* **(b2) No Zeno.** There is tau0 > 0 with tau(y) >= tau0 for all y in K.
  (Weaker form: for each orbit the sum of trip times diverges.)
* **(c) Margin and a diameter bound.** There are u0 > 0 and a function
  D on [u0, infinity), nonincreasing, with u(y) >= u0 for all y in K and
  diam(y, [0,tau(y)]) <= D(u(y)) for all y in K (a supremum when
  tau(y) is infinite).
* **(d) Invariance.** Phi maps its domain into K. This is what the
  statement leaves implicit ("Phi: K -> K"). It carries the margin,
  because u >= u0 is part of the definition of K.

### Theorem A (corrected T1)

Assume (a), (b), (b2), (c), (d). Let x0 be a rational state with
chi_K(x0) = true. Then:

1. The orbit through x0 exists for all t >= 0.
2. NOHIT: every pair distance is >= d for all t >= 0.
3. STAY with a uniform bound: every pair distance is <= D(u0) for all
   t >= 0. (Uniform in the number of trips.)
4. Either there is a last trip with tau = infinity, and the orbit is
   in a bounded tail after it, or there are infinitely many trips and
   each returns to K.

If (b2) is dropped, 2 and 3 hold on [0, T*) with T* the supremum of the
launch times, and nothing is claimed after T*.

### Theorem B (no uniform margin: the O-side)

Assume (a), (b), (b2), (d) and (c') u(y) > 0 on K, with D as in (c) on
(0, infinity), nonincreasing. Then 1, 2 and 4 of Theorem A hold, and
the diameter on trip n is at most D(u_n), u_n = u(y_n). So

    sup of the diameter over all time <= sup_n D(u_n).

This is infinite only if u_n -> 0 along a subsequence and D(u_n) is
unbounded. The theorem does not say the sup is infinite, and it does not
say peaks diverge. That needs O2 (separately). Hence the "O-case" of the
statement is not a consequence of the induction. It is a separate
claim about the same orbit.

## 2. What the leaves must deliver

| Leaf | Must give | Used as |
| --- | --- | --- |
| A | chi_K for the rational start x0: halts, correct for real K | (a). Gives y_0 = x0 in K. Does **not** give that K is nonempty elsewhere, nor (d) |
| S1 | for every y in K, an exterior launch: floor >= d from launch to re-entry (or for ever on a final exterior leg) | half of (b) |
| S2 | for every re-entering state: floor >= d until the next launch, or for ever; and the next launch state is a valid K member in the new Jacobi variables | other half of (b), and half of (d) |
| R | for every y in K: tau(y) < infinity, or the tail from y is bounded with floor d. No last outward leg with no return | (b) with the clause for tau = infinity; lets Phi be undefined only on bounded tails |
| M0 | the compact tail stays confined for all later time | the tau = infinity case of (b), (c) |
| M1 | same pair: u(Phi(y)) >= u0 with the same u0 | (d), margin half |
| M2 | change of nearest pair: u(Phi(y)) >= u0 with the same u0 | (d), margin half |
| any of S/R | a least trip time tau0, e.g. from a speed bound v_max(d, E) and a least distance travelled per trip | (b2) |
| M or R | a diameter function D depending only on u, nonincreasing | (c) |

Two points of care.

* **The same u0 and the same d must be used at every trip.** Both are
  constants of K, not of the trip. Note 108 warns that independent
  absolute error bounds at each trip can add to infinity. So (d) must
  be proved as invariance of the exact set K under the exact map. It
  cannot be proved as a chain of trip-by-trip numerical estimates whose
  errors accumulate. A proof that gives u_n >= u0 - sum of eps_k is
  Theorem B territory, not A, unless sum eps_k < u0 is shown.
* **R and M together are equivalent to bounded diameter under NOHIT**
  (LEAF_B.md). That equivalence is not used by the induction. The
  induction takes (c) as given, and (c) is what R and M together
  deliver.

## 3. Proof of Theorem A

### 3.1 The orbit of launches

Define y_0 = x0. By (a) and chi_K(x0) = true, y_0 is in K. Suppose
y_k is in K. If tau(y_k) < infinity set y_{k+1} = Phi(y_k) and that is in
K by (d). If tau(y_k) = infinity stop. Let N in {0,1,...} or infinity be
the number of finite trips. Define the launch times
t_0 = 0, t_{k+1} = t_k + tau(y_k) for k < N.

### 3.2 The flow agrees with the launch states

Claim: phi_{t_k}(x0) = y_k and the orbit exists on [0, t_k], for every
k <= N (or k < N + 1).

Induction on k. For k = 0: phi_0(x0) = x0 = y_0. Step: suppose
phi_{t_k}(x0) = y_k, so the orbit is at y_k at time t_k. By (b), the
flow of y_k exists on [0, tau(y_k)] with floor >= d. By the group law
phi_{t_k + s}(x0) = phi_s(y_k) for s in [0, tau(y_k)]. This gives the
orbit on [t_k, t_{k+1}], and phi_{t_{k+1}}(x0) = phi_{tau(y_k)}(y_k) =
Phi(y_k) = y_{k+1} by (b). Done.

### 3.3 Covering all times

Case N finite. The last launch y_N has tau = infinity. By 3.2 the
orbit is at y_N at time t_N. By (b), floor >= d on [0, infinity) of y_N.
So the orbit exists on [t_N, infinity). Together with 3.2, it exists on
[0, infinity).

Case N infinite. By (b2), tau(y_k) >= tau0, so t_k >= k tau0, hence
t_k -> infinity. The intervals [t_k, t_{k+1}] cover [0, infinity).
(The program proves T_k >= k tau0 by `repeats`.)

Remark. Without (b2) the intervals cover only [0, T*) with T* =
lim t_k. On [0,T*) the floor is d and the size is bounded, so the
solution extends past T* (the repo's "only a collision can end the
motion"). But x(T*) need not be in K. Closure of K and continuity of
Phi at limits would repair this, but these are extra hypotheses, so I
take (b2) instead.

### 3.4 Why (b2) is needed (the Zeno example)

Take tau(y_k) = 2^-k. Then t_k = 2 - 2^(1-k) < 2 for every k, exactly.
The program checks `s + 2h = 2`, `s < 2` by induction, where s is the sum
and h = 2^-n. So an abstract system satisfying (a), (b), (c), (d) can
have all its safe trips inside [0,2), and the hypotheses then say nothing
about t >= 2. This is a defect of the abstract statement. (I do not
claim that the three-body K has Zeno orbits. I claim that the stated
hypotheses do not exclude them.)

### 3.5 NOHIT and the bound

By 3.2 and 3.3 each t >= 0 lies in some [t_k, t_{k+1}] (or in
[t_N, infinity)). On it phi_t(x0) = phi_{t - t_k}(y_k), whose pair
distances are >= d by (b). This is item 2.

For item 3: by (c) the diameter of that trip is at most D(u(y_k)) <=
D(u0), since u(y_k) >= u0 and D is nonincreasing. So every pair distance
at time t is at most D(u0). Item 1 and 4 follow from 3.2, 3.3.

### 3.6 Proof of Theorem B

The same, with D(u_k) in place of D(u0) in 3.5. QED.

## 4. Which hypotheses give which conclusion

| Conclusion | Needs |
| --- | --- |
| orbit exists for all t | (a), (b), (d), (b2) or a final trip |
| NOHIT for all t | the same: the floor in (b) with one d |
| uniform size bound | also (c) with u >= u0 on K |
| bounded diameter implies STAY | (c) only; no energy is used here |
| returns infinitely often | N infinite, from R |

The induction itself never uses that u0 > 0 except to bound D. It
never uses rationality of anything except at the first step.

## 5. Rationality of later states (D1)

Claim: there is no reason that Phi(x0) is rational, and none is needed.

Illustration, not a proof of anything used. Radial two-body fall with
rational a > 0, energy -1/(2a), unit gravity (so a^(3/2) is algebraic): r = a(1 - cos eta), t = a^(3/2)(eta -
sin eta). For rational r > 0 below 2a, cos eta = 1 - r/a is rational,
eta is nonzero. By Lindemann-Weierstrass (quoted, not read here): if
eta were algebraic and nonzero, cos eta would be transcendental. So eta is
transcendental. Then t = a^(3/2)(eta - sin eta), with sin eta algebraic, is
transcendental when a^(3/2) is algebraic and nonzero. So the time at which
the orbit reaches a rational radius is transcendental. In the same way
the position at a rational time is generally not algebraic. A launch
state is defined by an event, so its coordinates might be algebraic in
the two-body case, but in the three-body flow nothing makes them so.

Consequences:

* chi_K is run on x0 only. If K is defined by finitely many exact
  sign conditions on algebraic expressions (leaves a1-a4), chi_K is
  decidable at algebraic points too. That is more than we use.
* The invariance (d) is a statement "for all y in K", with y real. A
  proof by interval arithmetic over a box, with outward rounding,
  is fine. A proof that follows the one orbit of x0 with accumulating
  error is not (note 108, section on summed errors).
* So "accepting the initial state implies the infinite-time conclusion"
  is exactly: chi_K(x0) = true, plus the **theorem** (b), (b2), (c), (d)
  about K. The theorem is where all the open work lies.

## 6. What this does not show

* Nothing here shows that K exists for a given x0, that K is nonempty
  beyond x0, or that a suitable (K, d, u0) exists for each of the 195
  starts. That is T3.
* Nothing here proves S, R or M. Section 2 lists the demands.
* The P and O branches are not covered by this induction, as they rest
  on a final escape (P) or on u_n -> 0 (O, Theorem B).
* A float run of a trip is evidence of nothing here.

## 7. Status

* proved-conditional: Theorem A on (a), (b), (b2), (c), (d) is fully
  shown by hand in section 3. Theorem B likewise on (c') in place of (c).
* The corrected statement differs from the posed one in D1-D4.
* totum: `uv run totum three_bodies/leaves/t1-invariant-set-induction.totum.py`
  checks the two arithmetic facts (T_n >= n tau0, and the Zeno sum). The
  hand induction on real states is the join J-IND, and needs an
  independent reader. The one named sorry is the unseen leaves S, R, M.
