# c5-s2tail-A4: the compact-tail class has positive measure

Serves node S2 of `LEAF_B.md` (the infinite compact tail), strategy A (counterexample).
Program: `c5-s2tail-A4-the-compact-tail-class-has-positive-measure.chem.py`
(`uv run chemlean FILE`, then `--sorries`; 8 theorems, 4 rest on a named `sorry`).

**Status: reduced.** The claim as asked is true for a suitable class of masses, but it rests on a KAM
theorem I read only in part, so it is not "proved". Two sharper points came out:
the claim says nothing about rational starts (section 5), and no explicit `d`, `S1` come out (section 4).
One exact rational start with an infinite compact tail is shown (section 6).

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Fejoz 2002, *Quasiperiodic motions in the planar three-body problem*, J. Diff. Eq. 183, 303-341 | **read in part.** I read the abstract, section 1 (setting, Jacobi coordinates), section 2.1 (the perturbing region, Definition 2.1) and the sufficient condition for it, the text on Theorem 3.3 and Lemma 3.2 as returned by a search tool, and the proof of Theorem 3.5. I did not read the proof of Theorem 3.2 (Herman's KAM) or Appendices B and C. |
| Arnold 1963 (Russian Math. Surveys 18), Chierchia-Pinzari 2011 | **from memory, not read.** Only named. Nothing rests on them. |
| `s2-tail-sufficient-invariant.md` Propositions 1, 6, 7 | **read.** Used in section 3 for the shape of the sets. |
| J1. Liouville volume and first integrals E, L | **hand join,** textbook. Not written out. |
| J2. Fubini/coarea on a level; the critical set of (E, L) is null | **hand join,** textbook (the critical set is a proper analytic subset). |
| J3. For each fixed mass vector, Theorem 3.3 gives a positive Liouville measure of invariant Lagrangian tori in the Galilean phase space | **hand join.** Read in the highlights only. See section 2 for what exactly is joined. |
| J4. Every such torus is a compact subset of the collision-free space | **hand join.** Section 3, step 2. |

No float run is used.

## 1. The statement, made precise

Setting: planar, `G = 1`, masses `m0, m1, m2 > 0` rational, centre of mass at rest. `P` is the phase space
reduced by translations, collisions removed (an open set of R^8). `mu` is its Liouville measure.
`gmin(y)` is the least gap and `R(y)` the diameter of the triangle. For `d > 0` and `S1 < infinity` put

    F_d(S1) = { y in P : the orbit of y exists for all t >= 0, gmin(phi_t y) >= d, R(phi_t y) <= S1 }.

On a level `M(E, L) = {E = E0, L = L0}` use the level measure `nu(E, L) = mu / (dE ^ dL)`, defined
at the regular points of `(E, L)`.

**Statement A4 (as it must be read).** There are rational masses, numbers `d0 > 0`, `S0 < infinity`
and a set of levels `(E, L)` of positive two-dimensional measure, with `E < 0`, such that

    nu(E, L)( F_d(S1) ) > 0   for every d <= d0, S1 >= S0, and every such level.

The words "some (E, L)" in the task are thus read as "a positive-measure set of levels". A single level
cannot be named by this method (section 4). The monotone part is free: `F_d(S1)` grows when `d`
falls or `S1` rises.

## 2. The KAM input

Fejoz (section 2.1) works in `P x M`, with `M = R^3` the masses. The perturbing region `Pi^k_eps`
is the open set where the perturbing function is `eps`-small in a `C^k` norm. It contains the **lunar
region**: inner pair `(m0, m1)`, outer body `m2`, with the Jacobi frame of section 1.1.
With the outer eccentricity bounded away from 1, a sufficient condition (said by Fejoz to be elementary)
is

    (mu_1 + m2) M2 / M1^2 * (a1 / a2) < eps.

So for **any fixed masses**, rational ones included, a small enough ratio `a1/a2` is in the region.
This is the "hierarchical" case. The inner eccentricity is bounded away from 1 (Fejoz excludes the
double inner collision here), and `Delta = sigma * a1 (1 + e1) / (a2 (1 - e2)) < 1`, so the outer
ellipse does not meet the inner ones.

**Theorem 3.3 (Fejoz), second part, as I read it.** In the perturbing region (for k, n large, eps
small) a positive measure of quasiperiodic Lagrangian tori of the secular system survive in the
planar three-body problem, as invariant tori of the full Hamiltonian, in the frame rotating with the
ellipses. In the Galilean frame they have one more frequency, the angular speed of the rotation.

**Adversarial check (added).** The abstract of the paper, as returned by a search (the PDF was not re-read), says the positive
measure is "in the perturbing region of phase and parameter space". So the proved statement is a positive measure in `P x M`.
By Fubini that gives positive measure for a positive-measure set of masses, and that set can miss every rational mass vector.
So A4 for **rational** masses is NOT shown by the text read: J3(a) is a real gap, not a routine join. A4 for
some real masses follows from J1-J4. For rational masses, one needs a fixed-mass KAM statement (not read).

What is joined (J3): (a) the measure is positive for each fixed masses and not only for a positive-measure
set of masses (the theorem is in `P x M`; its proof uses `h = (a1, a2, c)` as the parameter, and says
the masses could be used instead); (b) the lift from the rotation-reduced space to `P` keeps positive
measure (the fibre is a circle). Both are what the proof's wording supports. I did not check them.
If only (a) failed, rational masses could be missed by a positive-measure set of masses, so (a) matters.

## 3. Proof of A4 from the KAM input

**Step 1. `F_d(S1)` is closed in P.** Let `y_n` be in `F_d(S1)` with `y_n -> y` in `P`. Put
`K = {y : gmin >= d, R <= S1, |E(y)| <= C}` with `C` above all `|E(y_n)|` (they converge). With the
centre of mass at rest, `R <= S1` bounds the positions, `gmin >= d` bounds the potential,
and `|E| <= C` then bounds the kinetic energy. So `K` is compact in `P`. For `t` less than the
maximal time `T*` of `y`, continuous dependence gives `phi_t(y_n) -> phi_t(y)`, so `phi_t(y)` is in `K`
(closed, E is conserved). If `T* < infinity`, the orbit stays in a compact set of `P` up to `T*`, so it
extends, a contradiction. So `T* = infinity`, and `y` is in `F_d(S1)`. []
So `F_d(S1)` is Borel, and `nu` of it makes sense.

**Step 2. The tori lie in the union.** Let `T` be the KAM set of J3: `mu(T) > 0`. Each `y` in `T` lies on an
invariant torus, the image of a torus `T^4` under a continuous map into `P` (J4: the torus is
embedded in the perturbing region, where the orbit keeps `a1 (1 - e1) > 0`, and
`a2 (1 - e2) - a1 (1 + e1) > 0` follows from `Delta < 1`). The continuous functions `gmin` and `R` have
on this compact set a positive minimum `d_y` and a finite maximum `S_y`. The orbit stays in the torus, so
`y` is in `F_{1/n}(n)` for any integer `n >= max(1/d_y, S_y)`. So `T` lies in the increasing union of the
closed sets `F_{1/n}(n)`.

**Step 3. One `n` works.** `mu(T) > 0` and `T` is inside the union, so by countable additivity
there is an `n` with `mu(F_{1/n}(n)) > 0`. Put `d0 = 1/n`, `S0 = n`. Monotonicity in `d`, `S1` gives
`mu(F_d(S1)) > 0` for `d <= d0`, `S1 >= S0`.

**Step 4. Levels (J2).** The map `(E, L)` has a critical set that is a proper analytic subset of
`P`, so `mu`-null. Off it, the coarea formula gives
`mu(F) = integral of nu(E, L)(F) dE dL`. So the set of levels with `nu(E, L)(F) > 0` has positive
measure.

**Step 5. `E < 0`.** With `I = sum m |x|^2` about the centre of mass, the Lagrange-Jacobi identity is
`I'' = 4E + 2U`. If `E >= 0` then `I'' >= 2U >= 2 sum m_a m_b / S1 = c > 0` for all `t >= 0`,
so `I` grows at least like `c t^2 / 2`. But `R <= S1` bounds `I`. Contradiction. So `E < 0`. []

Steps 1, 3, 5 are hand proofs shown above. Steps 2 and 4 rest on J3, J4, J2, J1. The program carries
them as the three sorries `f_is_closed...`, `a_positive_measure_set...`, `the_level_slice...`.

## 4. What this does not give

* **No explicit `d`, `S1`, mass or level.** KAM constants (the `eps` of the theorem, the Diophantine
  constants) are not made explicit in Fejoz's statement. The statement is an existence one. So the
  "examples with inner pericentre > d and outer apocentre < S1" of the task are a description of the
  class, not numbers. A tight example would need an a posteriori KAM theorem with checked
  constants (cf. `s2-tail-sufficient-invariant.md`, Q-torus).
* **No single level.** A set of levels of positive measure; a given rational `(E, L)` may have
  `nu(F) = 0`. Whether it does is the arithmetic of the level, not decided here.
* **The tori have empty interior in the level as far as known.** `F` is a Cantor-type set of tori. Whether it
  has interior is Herman's question (see `s2-tail-sufficient-invariant.md`, Propositions 6, 7). A4
  does not need it. A4 gives positive measure, not an open set, so it leaves Proposition 6's (ii)
  untouched: it does not say that there is an open set of leavers-free starts.

## 5. What it says about rational starts (the claim of the task, corrected)

The task says: "It rules out any hope that, for rational starts, case (b) of S2 never happens in measure."
That sentence is not well posed. The rational starts are a countable set, so they have
measure zero in any measure on `P`. "In measure" cannot be about them. What is true:

* **A4 rules out every argument by measure.** A proof that case (b) of S2 is empty cannot go
  through "almost every start has a floor-free orbit", "typical orbits visit the compact region
  and leave", Poincare recurrence, ergodicity on the level, or any finite-time argument whose
  verdict is open (that is `s2-tail-sufficient-invariant.md`, Theorem 2, plus A4). The class is
  non-empty on a positive-measure set of levels and each such level slice has positive measure.
* **A4 does not put a rational start in `F`.** A closed set of positive measure can miss `Q^8`
  (a fat Cantor set built by deleting small intervals around every rational point). `F` is
  plausibly such a set, with the tori Cantor-distributed. So A4 does **not** refute "for rational
  starts the compact tail is empty". The statement that does is **A4-rational**:

  *Some rational start with rational masses lies in `F_d(S1)` for some `d, S1`.*

  Section 6 proves this for one orbit (a relative equilibrium). A rational start on a **KAM torus**
  is open and the program carries it as a sorry. Positive measure does not decide it.
* So the claim in the task, "any proof for rational starts has to use the arithmetic of the start", is
  **true in this form:** by A4, no measure argument shows that all starts of S2 have a floor, and
  a start such as the one in section 6 has a floor for all time that nothing but its exact data shows.
  It is not shown by A4 alone that the arithmetic is needed for generic rational starts.

## 6. A rational start with an infinite compact tail (exact)

Masses `(m0, m1, m2) = (28, 42, 28)`, bodies on a line at `x = (-1, 0, 1)`, velocities
`(0, 7 x_i)` perpendicular to the line. Then:

* The centre of mass is 0 and the momentum is 0 (checked in the program).
* Newton's acceleration of body `i` equals `-omega^2 x_i` with `omega = 7`: for the outer body
  `42/1 + 28/4 = 49 = 7^2`. For the middle body the two pulls cancel. (Checked exactly.)
* So the line rotates rigidly at angular speed 7: this is an Euler relative equilibrium. The gaps
  are `1, 1, 2` for all time. It lies in `F_1(2)`.
* `T = 1372`, `U = 1176 + 1176 + 392 = 2744`, so `E = -1372 < 0` (checked in the program).

How it was found: for positions `(0, 1, 1 + b)` the Euler equations are linear in the masses, and the
kernel is `m proportional to (B, -C, A)` with `A = a (a^-3 - u)`, `B = b (b^-3 - u)`, `C = (a + b)((a + b)^-3 - u)`,
`u = omega^2 / M`; positivity needs `(a + b)^-3 < u < min(a^-3, b^-3)`. Taking `b = 1`, `u = 1/2` gives
masses in the ratio `2 : 3 : 2`; scaling by 14 makes `omega^2 = u M = 49` a rational square.

The orbit is unstable in general (Euler configurations are saddles), has measure zero, and is symmetric, so it is
in `FAMILIES`-type symmetric starts, not in the 195 starts of `the_end_state`. It shows only that the
class `F` meets the rational starts for some masses. It does not make a claim about the 183 ungated levels.

## 7. Consequence for the node S2, in words

1. The infinite compact tail of S2 is a real object: a closed set of positive measure on a
   positive-measure set of levels, for hierarchical masses. No measure or finite-time
   argument removes it. So the leaf `m1_fixed_pair_diameter` (Q_II as written) is a claim about
   a class that contains this set whenever its hypotheses (masses, level, Case II) admit it.
   I did not check that Case II admits it. That is a join by hand and is not made here.
2. The orbits of this class have a spin floor trivially (they are on a compact torus, so `gmin >= d`).
   This does not give a spin floor **proved from the state** for the rational start; it only
   says the floor is not false.
3. What a certificate must reach: either a torus through an exact rational start (A4-rational on a torus,
   open), or an invariant set with an exact finite description. Both are in
   `s2-tail-sufficient-invariant.md` (Q-torus, Q-wall).

## 8. Smaller statements left

* **A4a** (proved here up to J1-J4): A4 as in section 1.
* **A4b** (reading, J3a): Theorem 3.3 gives positive measure for each fixed mass vector in the
  lunar region. Needs the proof of Theorem 3.2 and the `h`-parametrisation read in full.
* **A4c** (open): a rational start on a torus of the Fejoz/Arnold class, with the floor read from the torus.
  Needs a quantitative KAM theorem and a rational point.
* **A4d** (open): explicit `d0`, `S0` and a level.
* **A4e** (hand, section 6): rational Euler start with `F_1(2)` gaps, `E < 0` (shown, exact, program).

Run: `uv run chemlean --sorries` lists the four sorries (closedness and measure bookkeeping,
KAM input, level slice, rational point on a torus).
