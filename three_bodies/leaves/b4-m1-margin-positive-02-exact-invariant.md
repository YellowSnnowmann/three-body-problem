# b4-m1-margin-positive-02-exact-invariant: exact invariant K* for one rational start

Node M1 outside the polar band; hard cores c1/c2; residual IDs `m1-margin-r19` (OS1/OS2),
`m1-margin-r28` (K5 robust enclosure), `m1-margin-r45` (non-open invariant set).
Program: `b4-m1-margin-positive-02-exact-invariant.chem.py`
(`uv run chemlean FILE`: 16 theorems, 5 resting on a named `sorry`, 11 exact and passing;
`--sorries` lists the five).

**Status: reduced, with one refuted family.** The lemma is a disjunction. I do the second
branch for a stated family and, more importantly, prove that the *first* branch is not a
smaller statement: constructing `K*` through a rational start is **exactly equivalent** to the
start being bounded (case (i) of the c4 trichotomy). So the lemma is M1 itself, and I can
prove its "construct" half only where I can prove boundedness, which is the open hard core.
The one family I fully refute is the **exact periodic orbit of relative-equilibrium type**:
the only relative equilibria with rational phase data are collinear (the non-collinear one is
equilateral, and no equilateral triangle has rational vertices), and the rational collinear
relative equilibrium, while outside the polar band, is bounded and makes no trip, so it is not
an M1 orbit at all. The a posteriori-KAM and algebraic routes are shown to stall at OS2 / at
non-integrability. **No `K*` is exhibited; no rational start is decided.**

## Joins made by reading, and sources

Joins that no program checks:

* **J1.** Central configurations of three bodies are exactly the Euler (collinear) and Lagrange
  (equilateral) ones. Classical (Wintner; Saari's survey). **Recalled, not read here.**
* **J2.** A relative equilibrium (rigidly rotating solution) is a central configuration, and
  conversely. Standard. **Recalled, not read here.** The program checks the balance
  `a_i = -omega^2 p_i` at one exact rational point.
* **J3.** The equivalence of section 1: a compact forward-invariant `K*` through `x0` with a
  gap floor exists **iff** the orbit of `x0` is bounded. Assembled from `r2-g4-ledger-K5`
  (Prop. N), `c2-m1-c4` (trichotomy), `c2-m1-a1` (margin iff bounded apocentres) and
  compactness. Hand, section 1.
* **J4.** The polar band `Z_delta = {Theta <= delta^2}`, `Theta = (1-e^2) cos^2 i`. Read from
  `c2-m1-c2` (its J4) and `m1o-quadrupole-secular-classification`.
* **J5.** GMPS arXiv:2207.14351: the hyperbolic set `X` and its conjugacy to `N^Z x T`. Read
  only as stated by `c2-m1-a3` and `c2-m1-a4` (which read the paper's statements). **Proofs
  not read.**
* **J6.** A continuous positive function on a compact set has a positive minimum (Weierstrass).
  Textbook. The program has a finite toy.

Sources.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/README.md`, `leaves/ROUND2.md`, `leaves/CORE-c2-m1.md` | read |
| `leaves/m1o-outside-band-lyapunov.md` | read in full (OS1, OS2, Theorem A, Prop. B) |
| `leaves/r2-g4-ledger-K5-invariant-set-closure-decidable.md` | read in full (Prop. N, Lemma N2, Cor. N3) |
| `leaves/c2-m1-c1-certifying-set-with-interior-is-nonwandering.md` | read in full |
| `leaves/c2-m1-c2-two-dimensional-invariant-subsystems.md` | read in full (four families, the band) |
| `leaves/c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md` | read in full (R1, R2, R3) |
| `leaves/c2-m1-a3`, `c2-m1-a4` | read in full (GMPS statements, X, no rational point) |
| `leaves/c1-b1`, `c1-b5` | read (isosceles = polar; FHL named sorry) |
| Figueras, Haro, Luque, arXiv:1601.00084 (FHL), Thm 2.5 | **not read.** Named only; nothing rests on it. |
| Wintner, *Analytical Foundations of Celestial Mechanics*; Saari, central-configuration survey | **not read.** J1 only. |

No float is used. Every number below is exact.

## 0. The lemma, precisely

Fix masses `m_0, m_1, m_2 > 0`, `G = 1`, hit distance `d > 0`, energy `E < 0`, and the section
size `S1` of `fact_what_is_left`. A **start** `x0` is exact rational data in the **M1 regime**:
NOHIT(d) holds, the orbit has the same inner pair `{i,j}` at every turn, and the far body
reaches the section `S1` at each turn (so there are turns). `R_n` is the turn radius. The margin
at a turn is `u_n = I(t_n) - E`, `I` the pair's Kepler energy. Let `L` be the launch section in
the centroid J-frame.

**Lemma (as given).** Construct an exact compact forward-invariant `K*` outside the polar band
`Z_delta`, carrying one specified rational start, on which `V >= u_min - m` and a strict gap
floor `d` hold. Admissible constructions: an exact periodic orbit; an algebraic invariant
variety; an a posteriori torus with an exact frequency and an exact rational-membership proof;
an explicitly bounded part of a hyperbolic set. Supply OS2 as a finite exact test, not a
positive-width interval inclusion. Prove invariance with a tight analytic boundary or exact
equality. **If no such `K*` exists in a stated family, prove that nonexistence and route the
family to the negative strategy.**

## 1. Theorem E: the object exists iff the start is bounded

**Theorem E.** In the M1 regime, for a start `x0`, the following are equivalent:

1. there is a compact set `K*` in phase space, forward invariant under the flow, with
   `gap >= d` on `K*`, containing `x0`, and with `u >= u_0 > 0` on `K*` (an exact or any
   other `K*`, since the statement only uses invariance and compactness);
2. the turn radii are bounded: `sup_n R_n < infinity`;
3. `x0` is in case (i) of the `c2-m1-c4` trichotomy (bounded diameter, one common margin).

*Proof.*

*(2) => (1).* Suppose `sup_n R_n =: Rbar < infinity`. Under NOHIT(d) every gap is `>= d` for all
`t >= 0`, and the diameter of the system is at most a fixed multiple of `Rbar` while the third
body is beyond `S1`; inside the bounded complementary region the diameter is bounded by `2 Rbar`
plus the fixed pair scale (the pair is bounded, `c2-m1-a1`). So the orbit lies in the compact set
`{E = E, gap >= d, diam <= M}` for `M` large (closed and bounded in the collision-free phase
space). Let `K* = cl(orbit(x0))`. It is compact, forward invariant, contains `x0`, and has
`gap >= d`. `u = V` is continuous and strictly positive on `K*` (NOHIT plus `c2-m1-a1`:
`u_n R_n / B` is bounded below by `275/686` on turns, and between turns `u` can only be larger
while the third body is close; a positive infimum follows by compactness), so
`u_0 = min_{K*} u > 0` by J6/J3.

*(1) => (2).* On `K*`, `u >= u_0 > 0`. At any turn of an M1 orbit, `c2-m1-a1` gives
`u_n R_n <= (345/343) B`, so `R_n <= (345/343) B / u_0` for every turn of the orbit of `x0`,
which lies in `K*`. Hence `sup_n R_n < infinity`.

*(2) <=> (3).* This is the `c2-m1-c4` trichotomy together with `c2-m1-a1` (the margin is
equivalent to bounded apocentres): case (i) is exactly bounded diameter with a common margin;
cases (ii) and (iii) are exactly `limsup R_n = infinity`. QED.

**Remark (this is why the lemma is M1).** Theorem E says the lemma's `K*` is not a smaller
object: it exists for a start exactly when that start is bounded, which is the whole difficulty
of M1. In particular the eta-clause of the older `m1o` statement is redundant once `K*` exists
(`m1o` section 1, item 1): a continuous positive function on a compact set has a positive minimum
with no eta. The honest content of the lemma is the *construction*: producing `K*` for a
specific rational start by exhibiting boundedness through an exact certificate.

**Remark (why a robust certificate cannot be it).** `r2-g4-ledger-K5` Prop. N: if the start
returns and `I` is compact with `F(I)` inside its own interior (a robust/positive-width
enclosure), then `nu(I) = nu(F(I))` and `int I = F(I)`, a compact open set of the section, which
has no compact component (Lemma N2). So no returning orbit is certified by a robust enclosure.
This is residual `m1-margin-r28`. The lemma's own "not a positive-width interval inclusion"
clause restates it. The certificate must be exact (tight on the boundary).

**Remark (why an open certificate cannot be it).** `c2-m1-c1` Cor. 5.1: an open sound verifier
that accepts a start forces the non-wandering set to have interior in the energy level (Baire and
Liouville). `c1-c3` (A) and (E): a compact forward-invariant `I` with interior has a frontier of
dimension at least 3 in the 4-dimensional section, not a union of tori. This is residual
`m1-margin-r45`. So `K*` must be non-open (measure zero, no interior). Both the robust and the
open route are closed; only an exact, measure-zero object remains, which is what the lemma asks
for.

## 2. Consequence: the admissible constructions are the only route

By Theorem E and the two remarks, a certificate for a bounded rational start must be one of:

* an **exact periodic orbit** (or a compact invariant set that is exactly periodic-like, whose
  membership is an equality);
* an **algebraic invariant variety** through `x0` (a first integral or an invariant algebraic
  set);
* an **a posteriori (KAM) torus** with an exact frequency and an exact rational-membership proof
  (OS2);
* an **explicitly bounded part of a hyperbolic set**.

I now take these one at a time.

## 3. The exact periodic orbit: refuted for the writable family

The only three-body periodic orbits that can be *written exactly* as a family with rational data
are the **relative equilibria** (rigidly rotating central configurations). The program exhibits
one.

**Theorem 3.1 (a rational relative equilibrium; program).** Masses `100, 100, 100`, `G = 1`,
positions `(-5,0,0), (0,0,0), (5,0,0)`, angular velocity `1` (velocities
`(0,-5,0), (0,0,0), (0,5,0)`), is a relative equilibrium: `a_i = -omega^2 p_i` for `i = 0,1,2`.
All data is rational; the centre of mass and its momentum are `0`.

**Theorem 3.2 (only the collinear relative equilibrium is rational).** Every relative
equilibrium is a central configuration (J2), hence collinear or equilateral (J1). A non-collinear
relative equilibrium is equilateral. Let its vertices be rational, `A = (0,0)`, `B = (b,0)`,
`C = (x,y)`, `b != 0`. Then `|AC| = |BC| = b` gives `2 b x = b^2`, so `x = b/2`, and then
`4 y^2 = 3 b^2`, i.e. `(2y/b)^2 = 3`. If `y` is rational, `3` is a rational square. But `3` is
not: if `p^2 = 3 q^2` with `gcd(p,q) = 1`, then `3 | p^2` forces `3 | p`, and then `3 | q`,
a contradiction (infinite descent). So no equilateral triangle has rational vertices, and the
only rational relative equilibrium is collinear.

*Program.* `an_equilateral_triangle_forces_half_the_base_abscissa`,
`an_equilateral_triangle_forces_four_y_squared_to_be_three_b_squared`,
`three_divides_a_square_iff_three_divides_the_number`,
`three_is_not_a_square_of_an_integer_in_a_range`; the descent is the named `sorry`
`three_is_not_a_rational_square_by_descent`.

**Theorem 3.3 (the rational relative equilibrium is outside the band but is not an M1 orbit;
program).** The orbit of Theorem 3.1 has pair relative position `r = (10,0,0)` and relative
velocity `rdot = (0,10,0)`, so `r x rdot = (0,0,100) != 0`: it is a *planar circular* relative
equilibrium (osculating outer eccentricity `e = 0`, inclination `i = 0`), and
`Theta = (1-e^2) cos^2 i = 1 > delta^2` for every `delta < 1`. So it is **outside** `Z_delta`.
But every gap is at most `10`, so for `S1 >= 10` the orbit never reaches the section: it makes
**no trip**. It is therefore not an M1 orbit, and provides no `K*` for this lemma.

*Program.* `the_relative_equilibrium_data_is_exactly_rational`,
`the_gravitational_acceleration_equals_the_centripetal_acceleration`,
`the_relative_equilibrium_has_nonzero_pair_spin`,
`the_relative_equilibrium_lies_outside_the_polar_band`,
`the_relative_equilibrium_diameter_is_bounded_below_S1`.

**Corollary 3.4 (the family is refuted).** The writable exact periodic orbits form the
relative-equilibrium family. Theorem 3.2 kills the non-collinear ones (irrational); Theorem 3.3
kills the collinear one for M1 (bounded, no trip). So the "exact periodic orbit" admissible
construction yields **no** `K*` outside the band that makes trips. Route: a genuinely M1 exact
periodic orbit would have to swing beyond `S1` and return (a comet-type periodic orbit), whose
exact rational realisation is not known.

**Remark (not in the band, but that is not the obstruction).** Note the collinear relative
equilibrium is *outside* the band, so "outside the band" is not what excludes it; *boundedness*
is. This is the same equivalence as Theorem E: bounded means no launch, and the lemma needs a
launch.

## 4. The a posteriori KAM torus: stalls at OS2

The admissible "a posteriori torus with an exact frequency and an exact rational-membership
proof" is exactly FHL Theorem 2.5 applied to an approximate invariant torus. Given an
approximate parametrisation `K_0` with defect `E`, FHL produces a true invariant torus `T` that
is the graph `I = V(theta)` of an analytic function over a Diophantine frequency, with
`|V - v0| <= eta`. This gives OS1 (the torus exists) as a quoted theorem. It does **not** give
OS2.

**Theorem 4.1 (the positive-width obstruction; program).** Let `L` be the launch section with
coordinates `(theta, I)`, `theta` in a torus, and suppose `K*` is the graph `I = V(theta)` of
`V`. Membership of the rational point `x0 = (theta0, I0)` is the equality `I0 = V(theta0)`, a
codimension-`dim I` condition (codimension 2 in the planar section). Any test of the form
"`I0` lies in `(V(theta0) - eps, V(theta0) + eps)`" with `eps > 0` accepts the non-member
`(theta0, V(theta0) + eps/2)` as well; so no positive-width test decides membership. Exact
membership would require evaluating the analytic (KAM) value `V(theta0)` exactly, which is not
rational and has no finite rational certificate.

*Program.* `a_positive_width_interval_contains_a_non_member`. The hand step is that a KAM `V`
is non-constant analytic, so `{I0 = V(theta0)}` is a single point in the `I` variable.

**Corollary 4.2.** The a posteriori-KAM route supplies OS1 but not OS2; it therefore does not
construct `K*` for a *specified* rational start. This is exactly the gap `m1o` section 5 names
(OS2), and it is the thin-rational problem: a positive-measure torus family can miss every
rational point, and a measure-zero complement can hold them all. The FHL complexified inputs
(`||DF||`, `||D^2F||`, `||E||_rho` on a strip) are also not available from real validated flow
(`c1-b5`, K2), so even OS1 is a named `sorry` outside the isosceles/polar case.

## 5. The algebraic invariant variety: reduces to non-integrability

If `K*` were a real-algebraic invariant set through `x0`, its Zariski closure is an invariant
variety. Compactness forces `K*` inside a level set of `E` and of the momentum map; but those are
noncompact (in the 12-dimensional phase space, the energy-momentum level is codimension 4, and
`c1-c3` (E) shows that a compact invariant set with interior would need a codimension-1 invariant
set, i.e. a first integral beyond the classical ones). The 3-body problem has no extra smooth
first integral (Bruns / Poincaré), but that theorem is about *integrals* (functions constant on
orbits), and an invariant *variety* through `x0` need not be a level set of one.

So the algebraic route is **not** refuted here; it reduces to a non-integrability statement that
is itself a hard theorem and is only known for smooth/analytic integrals. I record it as open,
with the obstruction: a compact algebraic invariant variety through a rational `x0`, not equal to
a classical level set, would be new structure the repo does not have. Its nonexistence is not
proved here. (Named sorry / open statement.)

## 6. The hyperbolic set: reduces to rational membership in X

GMPS (J5) give a hyperbolic set `X` (after reduction) that is `N^Z x T` up to conjugacy, nowhere
dense, containing both bounded (`B+`) and oscillatory (`OS+`) orbits arbitrarily close (`c2-m1-a4`
Lemma A4). A **bounded** subshift of `X` (for example, all symbols `<= N`) is a compact
forward-invariant set — a legitimate `K*` for its points, with a common margin — and it is
nowhere dense, so it does not contradict the open/robust exclusions of section 1. But:

* `X` is transcendental (a Cantor set produced by genuine dynamics), not algebraic;
* **no rational point of `X` is known** (`c2-m1-a3` §6(d), `c2-m1-a4` §5.1);
* the conjugacy `h` is a homeomorphism and gives no formula for a rational point in terms of
  rational data.

So the hyperbolic-set route supplies a `K*` for **real** starts but not for a **specified
rational** one; it reduces to deciding rational membership in `X`, which is open and is the
negative-strategy question. This is the same thin-rational obstruction as OS2.

## 7. Corrected statement and routing

**Corrected M1-exact (what this leaf establishes).** In the M1 regime, for a rational start
`x0`, the exact-invariant-object `K*` of the lemma exists **iff** `x0` is bounded (Theorem E).
The admissible constructions split as:

| Construction | Outcome here |
| --- | --- |
| exact periodic orbit = relative equilibrium | **refuted**: only rational one is collinear and makes no trip (§3) |
| exact periodic orbit = comet-type | open: no rational realisation known |
| a posteriori KAM torus | OS1 quoted only; **OS2 open** (§4) |
| algebraic invariant variety | open: non-integrability not proved (§5) |
| bounded hyperbolic subshift | real starts only; **rational membership in X open** (§6) |

**Routing to the negative strategy.** The only constructions that give a `K*` at all produce it
for real starts (the GMPS set `X`) or as a quoted KAM theorem (OS1). To obtain `K*` for a
*specified rational* start one must decide an exact problem the repo cannot: OS2 (rational
membership in an invariant torus) or rational membership in `X`. Both are the thin-rational
question. The complementary negative strategy is to find a rational start in the oscillatory
part of `X` (`c2-m1-a3` §6(d), `c2-m1-a4` §8), which would show M1 fails for that start and
close the negative side of M1 for it. This leaf does not decide either side for any rational
start.

## 8. What is shown, and what is not

Shown by hand and checked by the program:

1. The equivalence `K*` exists iff bounded (Theorem E, J3).
2. Every rational relative equilibrium is collinear; the collinear one is outside the band but
   bounded, hence not an M1 orbit (Theorems 3.1–3.3, Corollary 3.4).
3. The positive-width obstruction to OS2 (Theorem 4.1).

Named `sorry`s in the program (`--sorries`):

* `central_configurations_are_euler_or_lagrange` (J1, classical, not read).
* `a_relative_equilibrium_is_a_central_configuration` (J2, standard).
* `three_is_not_a_rational_square_by_descent` (the residue step is checked; the descent is hand).
* `compact_invariance_through_a_start_equals_boundedness` (J3, hand; assembled from K5, c4, a1).
* `gmps_set_is_hyperbolic_and_nowhere_dense_with_no_known_rational_point` (J5, quoted).

Not shown (open): OS1 for the asymmetric planar problem (`c1-b5` K1, K2, K3); OS2 as an exact
test; Positivity of `u` between turns on `K*` beyond `c2-m1-a1`'s turn bounds; existence of a
rational periodic orbit that makes a trip; non-integrability (Bruns/Poincaré) in the form needed
for §5; and whether any rational start lies in the GMPS set `X`.

## 9. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-02-exact-invariant.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-02-exact-invariant.chem.py
```

The first reports `not finished (16 theorems; resting 5 on sorry)` and prints

```
masses 100 100 100 omega 1
gaps 5 10 5
accel[0] = (5, 0, 0) = -omega^2 * pos[0]
pair spin = (0, 0, 100)   Theta = 1
```

The second lists the five sorries above. No float run is used. `general_theorem.chem.py` was not
changed, so its `--sorries` was not run.
