# f3-never-near-without-negative-pair-energy

Status: **proved-conditional**, and the statement as given is **partly wrong**. Part A (the final
inequality without the gate) is proved. The step "replace r < A by r <= A + u t and get explicit p, q"
is true for q, false for p. Corrected statement and open pieces below.

## Joins made by reading, and sources

- J1. Polar split: |x'|^2 = r'^2 + c^2/r^2 for r > 0, with c = |x x x'| the spin per unit mass. By
  hand. Not checked (chemlean has no vectors here).
- J2. r is continuous, so a path from r > d to r < d meets d. By hand (intermediate value).
- J3. The pair is 2-body plus the perturbation f from the leaver: x'' = -g x/r^3 + f. Hand join.
- J4. |f| <= kappa r / L^3 with kappa = 2 G m3, from `for_ever_parting.chem.py`
  (`the_leaver_pulls_the_two_of_the_pair_almost_alike`). Read (docstring and the code around it).
  Its proof in that file assumes d1, d2 >= L and |d1 - d2| <= r. I did not re-derive the constant
  when r is not small against L; nothing in Part A rests on it.
- J5. c' >= -r|f| and h' <= |x'||f|. Read in the docstring of
  `the_spin_and_energy_of_the_pair_settle`, where they are "facts of gravity, arrows, not shown".
  I take them as given.
- J6. R' >= w > u and r <= A + u t from `leaves_a_loose_pair` and `the_sooner_tests_last`. Read
  (docstring of `leaves_a_loose_pair`, and item 8 of the join list in `for_ever_parting`). The
  second is a join by reading there too.
- J7. e >= R - r for the distance of the leaver to each body. Read, same file, item list.
- `three_bodies/tree_escapes_sooner.chem.py`, `fact_what_is_left.chem.py`: **not read** beyond what
  `for_ever_parting.chem.py` says of them. Nothing here rests on them.
- Kepler energy and spin relation: textbook (Danby). **Not read.** It is derived below from J1.

## Setting

Pair: relative position x, r = |x| > 0, g = G(m1 + m2), c = |x x x'|, h = |x'|^2/2 - g/r.
By J1, at any moment with r > 0:

    h = r'^2/2 + c^2/(2 r^2) - g/r.        (E)

## Part A: the final inequality, no gate (proved)

**Claim A.** Let d > 0, p > 0, and q any real number, with p^2 > 2 q d^2 + 2 g d. Let [t0, T) be an
interval on which r > 0, c >= p and h <= q, and r(t0) > d. Then r(t) > d on all of [t0, T).

**Proof.** Suppose r(t1) <= d for some t1. By J2 there is a t* in [t0, t1] with r(t*) = d. At t*,
(E) times 2 d^2 gives

    2 h d^2 = d^2 r'^2 + c^2 - 2 g d  >=  c^2 - 2 g d  >=  p^2 - 2 g d,

using r'^2 >= 0 and c >= p > 0 (so c^2 >= p^2). With h <= q this gives p^2 <= 2 q d^2 + 2 g d. That
contradicts the test. QED.

The sign of q is not used. In the algebra, only d^2 > 0 multiplies h <= q. So q = 0, q > 0 and the
limit h_inf = 0 are all fine. Checked in chemlean: `at_distance_d_the_inequality_would_fail`,
`the_test_says_the_opposite`.

**Corollary A'.** If r > d on [t0, T) and no other pair meets, T is not a pair collision. The pair
stays at least d apart, so the only way to end the solution is a leaver collision, and the leaver
is farther than L from the pair. So under the givens of Part A the pair does not hit. That a solution which stays
bounded away from pair collisions can only end by a collision is Painleve's theorem for three
bodies. Hand join, not re-read here.

What the old gate q < 0 does in `never_this_near`: it is used (1) in the final test, where it is not
needed (Part A), and (2) to bound |x'| for the h tail. Item (2) is next.

## Part B: the energy tail, any sign of q (proved by hand, conditional on J3, J5)

Replace "h < 0, so |x'| <= S/r" by the bootstrap on r > d.

Let F(t) bound |f(t)|. On a stretch where r > d, (E) and r'^2 >= 0, c >= 0 give

    |x'|^2 = 2h + 2g/r  <=  2h + K,   K = 2g/d.

So 2h + K >= |x'|^2 >= 0, and it is > 0 since K > 2g/r. Put y = sqrt(2h + K) > 0. By J5,
y' = h'/y <= F |x'| / y <= F. So y(t) <= y(t0) + I, with I the integral of F over [t0, t), and

    h(t) <= q := ( (sqrt(2 h0 + K) + I)^2 - K ) / 2.

This q is explicit and may be negative (when h0 is below -(K/2) enough). It does not use the gate.

Time origin. In `for_ever_parting` the bound is z = A + u t with t from the start of "from then
on", and L = R - z. Here tau = t - t0 is measured from t0, so A below stands for z(t0) = A_0 + u t0
(r <= z(t0) + u tau still holds) and L0 = R(t0) - z(t0) must be > 0. This is a hypothesis of the
lemma, not a consequence. If t0 is the start, A = A_0.

With J4, J6, J7: r <= A + u tau, L(tau) >= L0 + v tau where tau = t - t0, L0 = R0 - A > 0,
v = w - u > 0. Then F(tau) = kappa (A + u tau)/(L0 + v tau)^3 and

    I = kappa (A v + u L0) / (2 v^2 L0^2).

I checked this closed form with sympy (difference simplifies to 0). Float and symbolic algebra
is evidence, not a chemlean proof. In the chem file only an exact spot check at all-ones is run
(`tail_integral_closed_form_spot_check`, value 1).

Bootstrap logic: the bound on [t0, t) uses r > d on [t0, t). Let t_f be the first time with
r = d, if any. On [t0, t_f) r > d, so the bound holds there, by continuity at t_f, and Part A
(with c >= p from Part C) says r(t_f) = d is impossible. So no t_f. This is the usual first-failure
argument. It is by hand.

## Part C: the spin tail. This is where the statement is wrong

The statement says r <= A + u t "replaces" r < A with explicit tail integrals. For q it does
(Part B, the integrand has one power of r). For p it does **not**. By J5 and J4,
c' >= -r|f| >= -kappa r^2 / L^3. With r <= A + u tau and L >= L0 + v tau,

    integral of kappa (A + u tau)^2 / (L0 + v tau)^3 d tau  ~  kappa (u^2 / v^3) ln T   as T -> infinity.

(Checked by sympy: the limit of integral over ln T is kappa u^2 / v^3.) So the crude bound gives
no uniform floor p > 0 for all later times. Only a finite horizon floor p_T = c0 - I1(T) exists,
and it falls to minus infinity.

This is not an artefact of the proof. When u > 0 and the pair separates at a linear rate, the
pair attraction g/r^2 and the leaver's tide kappa r/L^3 are both of order tau^-2, so the
"2-body plus perturbation" picture (J3) is not a small perturbation. A pair with q > 0
(hyperbolic) can have r linear in tau.

What does work:

- If h <= 0 for all later times (q <= 0, which includes q = 0), then |x'|^2 <= 2g/r, so
  (sqrt r)... r^(1/2) r' <= sqrt(2 g), r^(3/2) <= r0^(3/2) + (3/2) sqrt(2g) tau. Then r = O(tau^(2/3)),
  r^2/L^3 = O(tau^(-5/3)), and the spin integral is finite. This only widens the old gate
  q < 0 to q <= 0. Marginal gain.
- For q > 0 no uniform p comes from these tools.

## Corrected statement

**Lemma (proved).** Part A, as above, for any real q.

**Lemma (proved by hand, conditional on J3 to J7).** Part B: an explicit q for any sign of h0,
without the gate, provided r > d is bootstrapped.

**Lemma (false as stated).** "r <= A + u t gives explicit p and q." The p tail is log divergent.

**Not shown** (named sorry
`spin_tail_is_finite_when_the_pair_grows_slower_than_linearly` in the chem file):

1. S-a. A spin floor for q > 0: either sublinear growth of r under h <= q, q > 0 (false for a
   truly hyperbolic pair), or a spin estimate that does not use |c'| <= r|f| (for example,
   a spin measured in the leaver's frame, or the relative angular momentum of the pair about the
   pair-leaver axis). Open.
2. S-b. The case q > 0 might need a different argument for "never near": for the loosening pair
   with h_inf > 0 the distance r grows linearly, so r >= d follows from a lower bound on
   r' late, not from spin. Open, not in this lemma.

## What this means for LEAF_B

The clearance test of Part A is gate-free and sound. A zero-pair-energy (parabolic after escape)
orbit can only be certified with a finite-q route if c has a uniform floor. For h_inf = 0 and
h <= q with q small but positive, the spin tail is the missing piece. A certificate of
`pair energy exactly 0 after escape` is therefore **not** obtained from the crude replacement.

## Checks run

- `uv run chemlean three_bodies/leaves/f3-never-near-without-negative-pair-energy.chem.py`:
  runs. Core theorems checked. Not finished: one named sorry (the open sublemma) and two
  theorems resting on assumptions.
- `--sorries`: lists exactly the one sorry above.
- Full tests and ruff were not run (deferred).
