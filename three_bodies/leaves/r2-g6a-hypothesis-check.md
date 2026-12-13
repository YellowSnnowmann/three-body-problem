# r2. Hypothesis (1) of note 89 holds on h12's information (serves G6a)

Status: **proved-conditional.** Every inequality below is shown, and the
scalar steps are checked in
[the program](r2-g6a-hypothesis-check.chem.py). It runs, and `--sorries`
lists nothing. The condition is the joins J1 to J4 below, which are read and
not checked. No step is a `sorry`.

## Joins by reading, and sources

* **J1. h12 (i), (ii).** I use, on a safe prefix [0,T] where all gaps are at
  least 1 and pair 12 is closest: r = d12 with 1 <= r <= C1;
  R >= c1/p - 2C1; eps <= -1/2 + C p^2; E <= -1/4. Source:
  [h12](h12-nearest-pair-trapped.md), read, proved there up to its one
  sorry (b'). **This leaf does not use (b')** and does not use the lower
  bound eps >= -1/2 - C p^2. That is the point: the lower bound for a comes
  from the floor r >= 1, not from the thing to be proved.
* **J2. Jacobi reduction (note 95 section 1).** Units: length d, inner
  gravitational parameter 1, so eps = |u|^2/2 - 1/r and a = -1/(2 eps).
  Total kinetic energy is |u|^2/2 + m |V|^2/2, with m = lambda/K > 0 (I write
  m to keep rho for note 89's rho). I checked that the potential part of
  E = eps + m B - Psi is -1/r - lambda(alpha/d13 + beta/d23), which is the
  Newton potential, so the kinetic part is forced. Read, not re-derived.
* **J3. Rescaling of note 89 section 1.** Note 89 uses length a, time
  sqrt(a^3/(G(m1+m2))), so the inner parameter is 1 and the velocity unit is
  sqrt(1/a) in note 95's units. Hence R' = R/a and w' = w sqrt(a), where
  w = Y.V/R. gamma and c are mass ratios, so they do not rescale. Note 89's
  state is "the state at the tested instant", so I apply it at each t of the
  prefix with a = a(t).
* **J4. Form of hypothesis (1)** (note 89 section 1): D > 0 with
  R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2) and
  lambda = 2 gamma / D^3 <= .001, in a-units, with c = max(m1,m2)/(m1+m2).
  Also negative inner energy and a collision-free state.

Sources. **Note 89 section 1 and section 5 were read** (the text, not its
code, and not its proofs in sections 2 to 4, which I did not check).
h12 was read. Notes 95 and 183 were read only as far as section 1. No
outside paper. No float run.

## What is shown

Fix the masses and eta. Let kappa = 1 + m3/m2 + m3/m1 (the sum of the mu_ij),
and V0 = sqrt(2 kappa / m).

**Lemma.** There is p0 > 0, depending only on masses and eta, such that for
0 < p < p0 and every t in [0,T]:

* (a) eps(t) < 0 and 1/2 <= a(t) <= 2;
* (b) with D = R'/2, R' = R/a: R' >= c1/(4p), |w'| <= (3/2) V0, and
  hypothesis (1) of note 89 holds in a-units, with
  lambda = 16 gamma / R'^3 <= 1024 gamma p^3 / c1^3 <= .001.

### Corrections to the task text

* The bound is R' >= c1/(2p) - C1, not c1/(2p). It gives R' >= c1/(4p)
  once p <= c1/(4 C1). Nothing else changes.
* "|V| <= V0 by h12" is not literally in h12. h12 step 1 bounds the total
  kinetic energy. The step to |V| is Step V below. It costs nothing.
* The word "uniform" for a is only pointwise here. (1) is a condition on one
  state, so only the values a(t) of each t matter, and a(t) is in [1/2, 2]
  for all t. No claim is made about how a changes.

### Step E. The bound on |V| (theorem `velocity_of_the_third_body_is_bounded`)

On the prefix all gaps >= 1, so U >= -kappa. E <= -1/4 gives T <= kappa, so
|u|^2/2 + m |V|^2/2 <= kappa. With |u|^2 >= 0, m |V|^2 <= 2 kappa, so
|V| <= V0. This depends only on masses. (Here V is the velocity of body 3
relative to the pair centre, the V of note 95 and of note 89.)

### Step (a). a is in [1/2, 2]

* **Upper.** Take p0 so that C p0^2 <= 1/4. Then eps <= -1/2 + 1/4 = -1/4 < 0.
  So e = -eps >= 1/4 and a = 1/(2e) <= 2
  (theorem `inner_axis_is_at_most_two`). The constant C is the one of h12
  (ii) and depends on masses and eta.
* **Lower.** eps = |u|^2/2 - 1/r >= -1/r. With eps < 0 this says
  e <= 1/r, that is r <= 2a, the usual fact r < 2a on a bound orbit. Now
  r = d12 >= 1 is the floor of the safe prefix, so e <= 1 and a = 1/(2e)
  >= 1/2 (theorem `inner_axis_is_at_least_one_half`).

**No circle.** The lower bound uses only the floor r >= 1 at the same instant
t and eps < 0. It does not use eps >= -1/2 - C p^2, nor any bound on a, nor
that the floor persists after t. The upper bound uses only the upper bound
for eps from h12 (ii), which h12 proves with no use of (b').

### Step (b). Hypothesis (1)

Let t be in [0,T]. All of the below are at the instant t.

1. **Distance.** R = R' a with 0 < a <= 2 gives R' >= R/2
   (theorem `distance_in_a_units_is_at_least_half_the_distance`). By h12 (ii),
   R >= c1/p - 2C1, so R' >= c1/(2p) - C1. For P = 1/p >= 4 C1/c1, that is
   p <= c1/(4C1), this is at least c1 P/4 = c1/(4p)
   (theorem `distance_in_a_units_is_at_least_c1_over_4p`).
2. **Radial velocity.** w' = w sqrt(a), with |w| <= |V| <= V0 and a <= 2.
   Since sqrt 2 < 3/2, |w'| <= (3/2) V0
   (theorem `radial_velocity_in_a_units_is_bounded`).
   (The task's sqrt(2) V0 is also true and slightly sharper. I use 3/2 so
   the arithmetic is rational.) Hence 7 min(0, w') >= -(21/2) V0.
3. **The inequality.** Put D = R'/2. Then 2.04 c <= 2.04 since c < 1, and
   49(1+gamma)/(2 D^2) = 98 (1+gamma) / R'^2 <= 98 (1+gamma) when R' >= 1.
   Assume

       R' >= X0 := 21 V0 + 5 + 196 (1 + gamma).                    (*)

   Then R' - D = R'/2 >= (21/2) V0 + 5/2 + 98 (1+gamma), so

       R' + 7 min(0,w') - 2.04 c - D - 49(1+gamma)/(2D^2)
         >= (21/2) V0 + 5/2 + 98(1+gamma) - (21/2) V0 - 2.04 - 98(1+gamma)
         = 0.46 > 0.

   This is the theorem `hypothesis_one_with_D_equal_R_over_two`
   (which now takes y = 1/R' as y*R' = 1 and derives y <= 1 and y^2 <= 1 from R' >= 1, rather than assuming y <= 1). The margin 0.46 is explicit,
   so the strict inequality of (1) holds. (*) follows from step 1 if
   c1/(4p) >= X0, i.e. p <= c1/(4 X0). Note X0 >= 5 > 1, so R' >= 1 too.
4. **lambda.** lambda = 2 gamma / D^3 = 16 gamma / R'^3. With
   1/R' <= 4p/c1 =: 4z, 16 gamma / R'^3 <= 1024 gamma z^3. This is
   <= .001 when gamma z^3 <= 1/1024000, that is
   gamma (p/c1)^3 <= 1/1024000
   (theorem `tidal_smallness_parameter_is_cubic_in_p`). So lambda = O(p^3).

### The constant p0

p0 is the least of:

1. h12's own p0 (it includes c1/p0 > 4 C1 and eta p0^2 <= 1/4);
2. sqrt(1/(4C)), so that C p0^2 <= 1/4;
3. c1/(4 C1);
4. c1/(4 X0), with X0 = 21 V0 + 5 + 196(1+gamma) and V0 = sqrt(2 kappa/m);
5. c1 (1/(1024000 gamma))^(1/3).

Each depends only on the masses and eta (C also on eta). None depends on t,
T, p or the orbit. This is rational inequalities in the sense required once
c1, C1, C, V0, kappa are given numbers: items 3 and 4 are linear in p,
item 2 is p^2 <= 1/(4C), item 5 is p^3 <= c1^3/(1024000 gamma).

## What this does not show

* It shows (1) only. Hypothesis (1) is the entry to note 89 sections 2 to 4.
  Note 89's conclusions (2) and (3) need further conditions on the state
  (for (3), the spin side). I did not check them here, and nothing here
  says the hit follows.
* Note 89 section 2 also starts with |rho - 1| <= .015, where rho = 2/r -
  |u|^2 is the inverse axis in a-units. With a taken as the current osculating
  axis, rho = 1 exactly at the tested instant, so this holds trivially at
  the start of each application. The drift of a over the following seven
  time units is note 89's own control (its section 2), not rechecked.
* The step "D = R/(2a) works throughout" of note 89 section 5 now has a
  proof for the h12 prefix, using R >= c1/p only. Its other claim, that a is
  bounded between positive constants in the general setting, is not needed
  and is not proved here (it uses the energy hypothesis of h12 instead).
* Whether the safe prefix exists (NOHIT, J3 of h12) is not touched.

## Checks run

`uv run chemlean three_bodies/leaves/r2-g6a-hypothesis-check.chem.py` reports
"ok (9 theorems; resting 9 on assumptions)" (the assumptions are the
`with given` blocks). `--sorries` lists nothing. The full test suite and ruff
were not run, by instruction.
