# b4-a-admission-floored-rational-start

Serves node A of [LEAF_B.md](../../LEAF_B.md) (initial membership) through the residual
**a-admission-r21** (the C5 rational start in the floored set off the families). Program:
[b4-a-admission-floored-rational-start.chem.py](b4-a-admission-floored-rational-start.chem.py).

`uv run chemlean FILE` exits 0 and says "not finished (34 theorems; resting 12 on sorry, 5 on
assumptions)". `--sorries` lists **10 distinct named `sorry`s** (section 8). The 12 theorem-level
rests are the ten theorems that carry a `sorry` (one each) plus the two chain theorems
(`the_families_meet_the_level_in_nothing` and `the_reduction_of_the_floored_rational_start`). The
5 "assumptions" are the `given(...)` conditions that let the program divide: `Uh > 0`,
`K - E0 > 0`, the positive-definite kinetic form, and `M > 0`, `s > 0`, `sigma > 0`.

## Status: reduced, and this round the two easy halves are made unconditional.

The previous pass reduced the lemma to the open `Pi-1` statement `P(x0)` with ten named sorries.
That was correct but left two things conditional that do not need to be: (i) the sentence "`x0`
is off every classical family" leaned on the textbook `J2`, and (ii) the question "is the level
`M` off the families at all?" was never asked. This round answers both, unconditionally.

1. **`x0` is off every classical family, exactly and unconditionally** (Theorem 2). Its shape is
   not a central configuration: the cross product `q_0 x a_0 = 10638739/32524800` is non-zero, and
   a central configuration has `a_i` parallel to `q_i`. So `x0` is not homographic; it is not
   collinear (area `-220/21`), and it is not mirror-isosceles (its three masses are distinct, and
   the mirror family needs two equal masses). **The old `J2` sorry is gone from this half.**
2. **The whole level is off every classical family** (Theorem 5). For these data **no homographic
   orbit lies on `M`**: a homographic orbit with shape invariant `C = I U^2` sits on the level
   `(E, L)` iff `C >= 2 |E| L^2`, and here every central-configuration shape has `C` strictly below
   `2 |E0| L0^2 = 228666112472367694247209/708051312863870976000000 ~ 0.32295133`. The equilateral
   shape has `C = sigma^3/M = 2197/12800 ~ 0.17164`; the three Euler collinear shapes have
   `C ~ 0.20153, 0.21221, 0.19309` (exact rational enclosures). So `Fam` meets `M` in nothing.
   The one unshown input is the classical Euler–Lagrange classification of the three-body central
   configurations (one named `sorry`, `J-CLASS`).
3. **Consequence for the lemma.** With `Fam ∩ M = empty`, *every* rational start of `M` is off the
   families, so the off-family clause is **free**: the lemma's conclusion is exactly "`R(Q)` is
   non-empty". The substantive open content is unchanged — `R(Q) != empty` is still the `Pi-1`
   statement `P(x0)` or some other rational floored start — but the off-family half is no longer a
   separate obligation.
4. **The relative-equilibrium routes are void for this data** (Theorems 6, 7). `M` carries no
   relative equilibrium (`E = -sigma^3/(2 M L0^2) ~ -0.13722 != E0`; Euler equilibria are
   collinear, `L = 0`), and the Lagrange equilibrium of these masses is linearly unstable
   (`beta = sigma/M^2 = 65/256 > 1/27`). The `T1'`-Lyapunov route to `int R != empty` needs
   Routh-stable masses and the equilibrium's own level; it cannot touch `x0`. This is a real
   sharpening of the obstruction: the lemma's data admits no relative-equilibrium certificate.

Reading Tall (all-time) is **not** decided and is not made to look smaller. The lemma's own
statement is respected; nothing is weakened, no case dropped, no refutation treated as closure.
`strict_closed = false`.

## Joins made by reading, and sources

Hand joins (no program checks them; the program `sorry`s that depend on them are named):

* **J-HOM.** A homographic orbit `q_i(t) = s(t) R(t) q_i(0)` (with `q(0)` a central configuration)
  satisfies `I(t) = s^2 I_0`, `L = s^2 omega I_0`, and `E = 1/2 I_0 sdot^2 + L^2/(2 I_0 s^2) - U_0/s`,
  with shape invariant `C = I_0 U_0^2`. The motion of `s` is a 1-D system whose effective potential
  has minimum `-C/(2 L^2)`; a homographic orbit on the level `(E, L)` exists iff `E >= -C/(2 L^2)`.
  Derived here from the definitions (section 4); no source used.
* **J-CLASS.** The three-body central configurations are the three Euler collinear shapes and the
  Lagrange equilateral shape (Euler 1767, Lagrange 1772). Textbook, **not read.** One `sorry`.
* **J1.** Uniqueness of solutions: each classical family is invariant under the flow both ways.
* **J5.** Subadditivity of Lebesgue measure (the Cantor lemma).
* **J6.** Projecting from a rational point of a real ellipsoid gives rational points dense in it.
* **J7.** Rational half-angle tangents and Pythagorean rotations are dense among shapes and
  angles; the implicit function theorem supplies a real zero with non-zero gradient.
* **J8.** A compact invariant set inside the open floored region that is Lyapunov stable in `M`
  gives `R` non-empty interior.
* **J9.** The all-time floor statement has a finite refutation by validated integration: a
  violation is found in finite time, while a true statement has no finite confirmation.
* **J10.** `dim M = 6` and, for `L0 != 0`, `dim(Fam ∩ M) <= 2`; so `Fam` has empty interior in `M`.
* **J11.** Rational points are dense in every non-empty open subset of `M` (from S2', section 7).

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` | **read** |
| `CORE-c5-s2tail.md` (all) | **read** |
| `c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md` and `.chem.py` (all) | **read** |
| `b4-a-admission-rational-thin-floored-points.md` and `.chem.py` (all) | **read** |
| `b4-a-admission-invariant-set-k.md`, `b4-a-admission-tail-spin-floor.md`, `b4-a-admission-tight-invariant-admission.md`, `b4-a-admission-invariant-circle.md`, `b4-a-admission-symmetric-circle-admission.md` (heads) | **read** |
| `B-NONH-AUDIT.md` (a-admission section, r21) | **read** |
| `docs/specs/language.md` (chemlean) | **read** |
| Serre, *A Course in Arithmetic*, ch. IV (Meyer / Hasse–Minkowski) | **quoted, from memory, not read.** One named `sorry`. |
| Herman, ICM 1998 | **quoted, not read.** The slice-Herman `sorry` only. |
| Xiang Yu, arXiv 1911.12269 | **abstract and excerpts only, not read.** Used only to call the Lagrange target open; the resonance list and `beta < 1/27` are taken from it as quoted. |
| Euler/Lagrange central configurations, Gascheau–Routh condition | **textbook, not read.** `J-CLASS`, and background for `beta`. |
| Pila–Wilkie 2006 | **quoted, not read.** Remark only. |

No float run is used. Every number in the program is an exact rational.

## 1. The explicit start, self-contained

Masses `(1, 1/2, 1/10)`. Before centring, `P1 = (0, 0)`, `P2 = (0, 1)`, `P3 = (220/21, 0)`;
the triple `21, 220, 221` gives distances `1`, `220/21`, `221/21`. After centring, exactly

* `q = ((-55/84, -5/16), (-55/84, 11/16), (275/28, -5/16))`,
* `v = ((14053/34560, -39/1600), (-28187/34560, -39/1600), (3/256, 117/320))`,
* `E0 = -1561808861761/6049105920000` (`~ -0.25819`),
* `L0 = 382637/483840` (`~ 0.79083`),
* `K = 637279169/2488320000`, `U = 250051/486200`, so `E0 = K - U` exactly.

**Theorem 1 (program, exact).** `x0` is centred, has zero momentum, the three rational distances
above, lies on the rational level `(E0, L0)` with `E0 < 0` and `L0 != 0`, and has least gap
`1 >= d = 1/2`, diameter `221/21 <= S1 = 30`, hierarchy `220/21 > 10`.

## 2. x0 is off every classical family, unconditionally

Write `a_i = -sum_j m_j (q_i - q_j)/r_ij^3` for the gravitational acceleration at `x0` (all
`r_ij` rational, so `a_i` is rational). A central configuration satisfies `a_i = -lambda q_i` for
one common `lambda`; in particular `a_i` is parallel to `q_i`. The program computes the exact
witness

> `q_0 x a_0 = 10638739/32524800 != 0`,

so `a_0` is not parallel to `q_0` and `x0` is **not a central configuration**. Since a homographic
solution `q_i(t) = s(t) R(t) q_i(0)` has `q(0)` central, `x0` lies on no homographic orbit.
Separately, `x0`'s triangle has non-zero area (`-220/21`), so it is not collinear, and its three
masses are distinct, so it is not mirror-isosceles (that family needs two equal masses; for these
masses the family is empty).

**Theorem 2 (program, exact, no sorry).** `x0` is off collinear, off mirror-isosceles, and off
homographic. This is unconditional: the old leaf's `J2` sorry is not used for `x0` any more. (The
homographic family includes the rotating Euler collinear relative equilibria; those are covered
because their `q(0)` is a central configuration, which `x0`'s is not.)

## 3. The spin identities, kept

**Theorem 3 (program, exact).** Collinear radial data (positions and velocities along one line)
has `L = 0` identically; mirror data with two equal mirrored masses has `L = 0` identically. Both
identities are rechecked in the general symbolic form. So for `L0 != 0` the collinear and the
mirror families are off `M`, and `Fam ∩ M` reduces to the homographic family.

## 4. No homographic orbit lies on M

The homographic ansatz, derived (J-HOM). Let `q(t) = s(t) R(t) q(0)` with `q(0)` a central
configuration, `I_0 = sum m_i |q_i(0)|^2`, `U_0 = U(q(0))`, `omega` the rotation rate. Then

* the inertia is `I(t) = s^2 I_0`, and the angular momentum `L = s^2 omega I_0` is conserved;
* the energy is `E = 1/2 I_0 sdot^2 + L^2/(2 I_0 s^2) - U_0/s`, conserved;
* the motion of `s` is the 1-D system with effective potential `V(s) = L^2/(2 I_0 s^2) - U_0/s`,
  whose minimum is `-I_0 U_0^2/(2 L^2) = -C/(2 L^2)`, `C = I_0 U_0^2`.

So a homographic orbit of that shape lies on the level `(E, L)` **iff** `E >= -C/(2 L^2)`; for
`E = E0 < 0`, `L = L0 != 0`, this is `C >= 2 |E0| L0^2 =: BARRIER`. The invariant `C = I U^2` is
scale-invariant (`q -> t q`: `I -> t^2 I`, `U -> U/t`, `C -> C`), so `C` depends only on the shape.
BARRIER here is `228666112472367694247209/708051312863870976000000 ~ 0.32295133`.

**Theorem 4 (program, exact).** Every central-configuration shape of these masses has
`C < BARRIER`:

* equilateral (Lagrange): `C = sigma^3/M = 2197/12800 ~ 0.17164`;
* the three Euler collinear shapes: with the middle body fixed, the balance `a_1/x_1 = a_2/x_2 =
  a_3/x_3` (positions `X1 = -(mM + mR(1+b))/M`, `X2 = X1 + 1`, `X3 = X1 + 1 + b`) clears to a
  quintic in the ratio `b`, one per choice of middle body, with `C ~ 0.20153`, `0.21221`,
  `0.19309`. Each quintic has a **unique** root in `(0, 1)`, certified exactly by `g(0) < 0 < g(1)`,
  `g'(0) < 0 < g'(1)`, `g''(0) < 0 < g''(1)`, and `g''' > 0` on `[0, 1]` (so `g` decreases then
  increases once). The program encloses the root in a rational interval `[p, qq]`. On it
  `U = mL mM + mL mR/(1+b) + mM mR/b` is strictly decreasing in `b`, so `U <= U(p)`; and `I` is a
  convex quadratic, so `I <= i_hi` over `[p, qq]`. Hence `C = I U^2 <= i_hi U(p)^2`, bounded by
  exact rational arithmetic. (An earlier version took the `1/(1+b)` term at `b = qq` for the
  upper bound, which is *below* `U(p)`; that was not an upper bound. The fix tightens the
  checked inequality and changes no conclusion.)

**Theorem 5 (program + `J-CLASS`).** By J-CLASS these are all the shapes, so **no homographic
orbit lies on `M`**, and with Theorem 3 (collinear `L = 0`, mirror empty) `Fam ∩ M = empty`. Hence
*every* rational start of `M` is off the families.

## 5. M carries no relative equilibrium; the Lagrange equilibrium is unstable

**Theorem 6 (program, exact).** A Lagrange relative equilibrium on angular momentum `L` has
`E = -sigma^3/(2 M L^2)`; at `L = L0` this equals `~ -0.13722 != E0`. Euler relative equilibria are
collinear, `L = 0 != L0`. So `M` contains no relative equilibrium.

**Theorem 7 (program, exact).** `beta = sigma/M^2 = 65/256 > 1/27` (Gascheau–Routh fails), so the
equilateral relative equilibrium of these masses is linearly unstable. The Routh-stable masses
`(1, 1/100, 1/1000)` used by the `T1'` route are different. So the Lyapunov-stability route to
`int R != empty` — and hence to a rational floored start — is **void for the lemma's data**: `x0`
cannot be certified by any relative-equilibrium argument.

## 6. Family-based certificates: the exact logic, corrected

Let `Fam` be the union of the classical families, and let a **family-based certificate** accept a
start (with the verdict "floored") only when the start lies in `Fam`.

**Theorem 8 (program, truth table).** "It covers every rational floored start" holds iff "every
floored start lies in `Fam`"; its negation is "some floored start lies off `Fam`". This is the
`c5-s2tail-C5-a` equivalence, proved exactly.

**Theorem 9 (program + Theorem 5, corrected).** For the lemma's data the equivalence is
degenerate, and the honest split is:

* the task's literal clause "no family-based certificate covers all rational starts" is true
  **vacuously** in the "cannot accept" reading, because `M(Q)` is not contained in `Fam`
  (indeed `Fam ∩ M = empty`): the certificate accepts no start of `M` at all; and
* in the **substantive** reading — "the certificate fails even on a floored start" — it is
  equivalent to `R(Q) != empty`. If `R(Q) != empty`, the witness is off `Fam` automatically.

The program checks both equivalences over the truth table of a single start's two membership
flags, restricted to the pairs admissible under `Fam ∩ M = empty` (no start in both): "every
floored start lies in `Fam`" iff "no floored start", and "some floored start is off `Fam`" iff
"there is a floored start". This is not a definitional tautology; it is a finite model of the
set-theoretic step, which itself is by hand.

So Theorem 5 lets the off-family clause be dropped from the obligation: for these data the lemma
is exactly **"there is a rational start in `R(1/2, 30)`"**, which is open.

## 7. Density of rational points of the level (S2', up to Meyer)

**Theorem 10 (hand + program; the one textbook step is Meyer).** For rational masses, rational
`E0 < 0`, `L0`, `M(Q)` is dense in `M`. Proof as in `c5-s2tail-C5-a` section 3: rational-distance
shapes are dense (J7); near a good point the affine quadric `G_{q_hat}` has a real zero with
non-zero gradient (J7); Meyer (named `sorry`) gives one non-zero rational zero of the
non-degenerate indefinite five-variable form `F(v, z) = L0 K(v) - U(q_hat) ell(v) z - L0 E0 z^2`;
lines from it give rational points dense on the real ellipsoid (J6, the exact identity checked);
the rescaling `q = lambda q_hat`, `lambda = U(q_hat)/(K(v) - E0)`, lands each exactly on the level
(checked). The program also exhibits an exact non-degenerate indefinite instance of `F` on a
second shape (sides `1, 84/13, 85/13`).

**Corollary 10.1.** `M(Q)` is non-empty; and if `int_M R != empty` then `R(Q) != empty` (J11,
`Fam` closed with empty interior, J10). This is the implication `int R => contains`; it does not
give `x0`.

## 8. The all-time floor, and the open residuals

**Statement `P(x0)`.** For all `t >= 0`, every gap of the orbit of `x0` is `>= 1/2` and the
diameter is `<= 30`. Program name `the_explicit_start_keeps_the_floor_for_all_time`; it is the
substantive open `sorry` of reading Tall, and it certifies the lemma for the specific start `x0`.
The lemma's conclusion is `R(Q) != empty`; `P(x0)` is one witness, and no other rational floored
start is known.

**Theorem 11 (hand, J9).** `P(x0)` is `Pi-1`. A violation occurs at a finite time and is found by
validated integration; a true `P(x0)` has no finite confirmation, and by `c5-s2tail-C4` no
semialgebraic (class-K) certificate. Program
`the_all_time_floor_has_a_finite_refutation_and_no_finite_confirmation`.

**Theorem 12 (hand, J5).** In a closed cube remove an open cube of volume `vol(B) 2^-(k+1)` round
the `k`-th rational point. The rest is closed, of measure `>= vol(B)/2`, of empty interior, and
holds no rational point. So measure and topology cannot decide the empty-interior arithmetic
question. Program `a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point`.

**Theorem 13 (hand, J8).** A compact invariant set inside the open floored region that is
Lyapunov stable in `M` gives `int_M R != empty`, hence a rational floored start (with Corollary
10.1). Program `a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior`.

**Open.** The slice-Herman statement `int_M R = empty`; the Lyapunov stability of the Lagrange
relative equilibrium in its own level (`T1'`, reachable only for Routh-stable masses, not these);
a rational point on a KAM torus. Named `sorry`s
`the_floored_set_of_the_slice_has_empty_interior`,
`the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level`,
`a_rational_point_on_a_kam_torus`.

### The ten named sorries, located

`--sorries` lists exactly these (one per line; the theorem that carries each):

1. **`J-CLASS`** — the three-body central configurations are the three Euler collinear and the
   Lagrange equilateral shapes — `the_level_M_has_no_homographic_orbit`. Textbook, not read.
   Needed for `Fam ∩ M = empty` (Theorem 5). **Not** needed for `x0 ∉ Fam` (Theorem 2).
2. **Meyer's theorem** — `meyer_indefinite_forms_in_five_variables_have_a_rational_zero`.
   Textbook (Serre ch. IV / Hasse–Minkowski), from memory, not read. Supports S2'.
3. **`J6`, `J7`** — density of the projected points and of the rational-distance shapes —
   `rational_points_of_the_planar_level_are_dense`. Hand proof in section 7.
4. **`P(x0)`** — `the_explicit_start_keeps_the_floor_for_all_time`. The single open `Pi-1`
   dynamical statement.
5. **`J9`** — `the_all_time_floor_has_a_finite_refutation_and_no_finite_confirmation`. Hand.
6. **`J5`** — `a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point`.
   Textbook.
7. **`J8`** — `a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior`. Hand.
8. **`T1'`** — `the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level`. Open; void
   for the lemma's masses (Theorem 7).
9. **Slice-Herman** — `the_floored_set_of_the_slice_has_empty_interior`. Open; Herman quoted.
10. **A rational point on a KAM torus** — `a_rational_point_on_a_kam_torus`. Open; no mechanism.

## 9. What is proved exactly, and what is open

**Program (exact, unconditional):** Theorems 1 to 3 (time-zero admission; `x0 ∉ Fam`; the spin
identities); the exact part of Theorem 4 (equilateral `C`, the three Euler quintics with their
uniqueness certificates and rational `C` enclosures, all below BARRIER); Theorems 6 and 7 (no
relative equilibrium on `M`; `beta = 65/256 > 1/27`); the family-certificate truth table; the
density identities; the Cantor sums; the interior/density truth table; the rationality of the
Lagrange level; the Routh-stable mass choice.

**Hand:** J-HOM (section 4); Theorem 5's step from central-configuration shapes to `Fam ∩ M =
empty`; Theorem 9's vacuity split; Theorem 10 (density, on Meyer, J6, J7); Theorem 11 (`P(x0)` is
`Pi-1`); Theorem 12 (Cantor); Theorem 13 (Lyapunov gives interior).

**Open:** `P(x0)` — equivalently `R(Q) != empty` for these data; `int_M R = empty` (slice-Herman);
`T1'`; a rational point on a KAM torus.

**Strict closure.** Not claimed. `P(x0)` is open; `J-CLASS` and Meyer are named external
theorems, not re-proved; `int_M R = empty` and the KAM-rational targets are open. `Fam ∩ M =
empty` is exact up to `J-CLASS`. `strict_closed = false`.

## 10. Relation to the previous leaves, and what is new

* This file **supersedes the previous version of itself** in three places: `x0 ∉ Fam` is now
  unconditional (old `J2` removed), the whole level is shown off `Fam` (new), and the
  certificate-equivalence is corrected (the previous "Theorem 3" is a bare tautology; Theorem 9
  gives the honest vacuity/substance split).
* It keeps `c5-s2tail-C5-a` and `b4-a-admission-rational-thin-floored-points` as the lead leaves
  and does not supersede their statements; it rechecks `x0` self-containedly and sharpens the
  reduction.
* `b4-a-admission-tail-spin-floor` and `b4-a-admission-invariant-set-k` (heads read) identify the
  tail floor with NOHIT and rule out robust finite invariance; the all-time side of this lemma is
  the same wall (`NB(d, S1)` for a rational non-homographic start) and is not re-proved here.

## 11. Not done

* No validated (interval) integration of `x0`; the float run of `c5-s2tail-C5-a` (to `t = 10^5`)
  is cited only as a guess. Theorem 11's semi-decision is not executed.
* No explicit rational point of the second shape (Meyer gives one; a naive search did not).
* No `--sorries` run on `general_theorem.chem.py`; nothing here touches it.
* No full tests or ruff, as instructed. `J-CLASS` and Meyer were not read in full and are quoted
  steps. `strict_closed = false`.
