# c1-b6: what strategy B decides, and what it cannot

Leaf of `LEAF_B.md`, node c1 (drift and a common margin), strategy B (the spatial isosceles family,
two degrees of freedom). Program: `c1-b6-isosceles-coverage-limits.chem.py` (17 theorems, 6 named
`sorry`, all listed in section 8).

**Status: proved-conditional, with one correction to the statement. Audited: the hit claim is now `E < 0` (at `E = 0` equality is attained); `U` is closed in `N'`, and `N'` itself is not flow invariant (turning points leave it), which does not affect section 5 since `X`, `A` and `U` are defined by orbits through points of `N'`. Also, orbits in the plane `zeta = 0` never meet the section, so they are in `U` by definition even though bounded: `U` means 'no finite certificate of the three kinds', not 'dynamically undecided'.** The task says the undecided
rest is "non-empty and open". It is **not open**. It is closed, and it is non-empty (section 5, hand
proof resting on three named hand joins J1 to J3, no KAM and no source). Whether it has interior, or
positive measure, is not shown. What is quoted (Alekseev, Moeckel, via Hu et al.) is only that it
contains oscillatory starts; that part is not used for anything proved here. The conclusion stands:
B is a partial verifier for T2 on a measure-zero class and says nothing about asymmetric data.

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The symmetric set is flow invariant, and the Routh reduction to `(rho, zeta)` with integrals
  `E` and `L` is right. Hand, section 2. Named `sorry`. (Same join as c1-b2 item 1.)
- **J2.** For `E <= 0`, `L != 0` the reduced solutions exist for all time. Hand, section 3. Named `sorry`.
- **J3.** The level set `N'` is connected and the escape set `X` is open. Hand, section 5. Named `sorry`.
- **J4.** A certified invariant circle of the section map traps the region it encloses. This needs
  `P` defined and continuous on a neighbourhood of the closed disc, with a continuous return time.
  Named `sorry`. **No circle is shown to exist.** The non-emptiness result does not use J4.
- **J5.** Oscillatory starts exist in this family. **Quoted, not read.** Named `sorry`. Not used below.
- **J6.** What "u-margin" and "J-margin" mean exactly is defined in c1-b1. Files c1-b1, c1-b2 (`.md`), c1-b3
  and c1-b5 appeared in this worktree while I worked (other workers). I did **not** read them, and c1-b4 I did not
  see. My statements about them come from the task text only.
  I use the working meaning of `LEAF_B.md` (u = inner-pair energy minus total energy at a turn; a
  margin is a positive lower bound on it over all turns, equivalent to bounded diameter). A check of
  my section 4 against c1-b3 and c1-b5 is left (section 10).

| Source | Status |
|---|---|
| `LEAF_B.md`, `ROUND2.md` hard-core list | **read** |
| `c1-b2-isosceles-exact-gap-floor-from-integrals.chem.py` (no `.md` exists) | **read**, header and the floor theorems. Its floor is sharper than the one I use; I rederive mine. |
| `r2-g8-o-sitnikov-statement.md` (Alekseev III Thms 8, 9; Sitnikov 1960; McGehee 1973) | **read** here as that note's text. The primary sources were **not** reread by me. |
| `c2-m1-c2-two-dimensional-invariant-subsystems.md` (the four symmetric systems; (iii) is this family) | **read**, sections 0 and 6 |
| `c2-m1-a2/a3/b4` GMPS notes (Guardia, Martin, Paradela, Seara, arXiv:2207.14351) | **read** in their notes. The paper is for unequal inner masses; I use nothing from it. |
| Alekseev, Moeckel, "Hu et al." on the layer near `w = 0` and oscillatory starts | **QUOTED**, from the task text. One search snippet (arXiv:2308.00338, "A symplectic dynamics approach to the spatial isosceles three-body problem") says Alekseev showed the oscillation without the massless assumption, and that Alekseev and Moeckel found rich dynamics for large mass-ratio and for small angular momentum. I read only that snippet. I could not identify "Hu et al." or what `w` is. **Nothing rests on any of this.** |
| A-posteriori KAM (Celletti-Chierchia, de la Llave and others) | named from memory, **NOT read**. Only used in the definition of a "certified circle". |

No float is used. The program works over exact fractions and exact algebra.

## 0. The verdict in short

1. **The family.** Masses `(m, m, M)`, the pair swapped by a half turn about the axis `L`, the third
   body on `L`. After removing the centre of mass and the angle, two degrees of freedom `(rho, zeta)`
   with integrals `E` and `L` (axial spin). It sits in a 6-dimensional linear subspace of the
   12-dimensional phase space: **Lebesgue measure zero** (`the_symmetric_family_has_six_of_twelve_dimensions`).
2. **Four kinds of start, for `E < 0`, `L != 0`, and a hit distance `d <= A/B`** (explained below):
   - **H (Hill-bounded):** `E < E*(L)`. Decided by the integrals alone, no circle. Bounded, floor, margin.
   - **A (circle-decided):** the start is swept into the disc of a certified circle. Margin from the circle.
   - **X (escape found):** a finite test shows the third body leaves with positive speed.
   - **U (the rest):** everything else.
3. **No hits.** With `L != 0` and `E < 0`, `rho > A/B` (strict: equality needs `E = 0`, and at `E = 0`
   the turning point `rho = A/B`, `zeta = 0` does occur, so there a hit at `d = A/B` is possible). So no pair
   gap reaches `2A/B` and no third-body gap reaches `A/B`. A hit with `d <= A/B` cannot happen for `E < 0`. This is the J-margin, for all time.
4. **U is closed and not empty** whenever `E*(L) < E < 0` (the escape set is open, not everything, and
   the level set is connected). `U` contains the boundary of `X`. **U is not "open".**
5. **A, X, H are open; U is their closed complement.** So a rational start is decided by B only if it
   lies in an open set that a certificate can name. Starts on a parabolic (zero-speed escape) set, and
   oscillatory starts, are in `U`.
6. **Scope.** The class is measure zero. A start with one asymmetric digit is not in it. B's circles
   are circles of a 2D map; they say nothing about nearby 3-degree-of-freedom data.

## 1. The family and its integrals

Pair bodies of mass `m` at `(+rho cos th, +rho sin th, h)` and `(-rho cos th, -rho sin th, h)`. Third
body of mass `M` at `(0, 0, z3)`. Centre of mass: `2 m h + M z3 = 0`. Put `zeta = z3 - h`,
`S = 2m + M`, `mu = 2 m M / S`. Then `h = -M zeta / S`, `z3 = 2 m zeta / S`. Checked:
`the_third_body_kinetic_energy_is_mu_over_two_zeta_dot_squared` (the vertical kinetic energy is
`(mu/2) zeta'^2`, `zeta = z3 - h`, the centre of mass stays).

Gaps: pair `2 rho`; each pair-to-third gap `g = sqrt(rho^2 + zeta^2)`.

Axial spin `L = 2 m rho^2 th'`. Spin energy `m rho^2 th'^2 = L^2 / (4 m rho^2)`
(`the_axial_spin_term_is_L_squared_over_four_m_rho_squared`). With gravity constant `G`:

    E = m rho'^2 + (mu/2) zeta'^2 + V(rho, zeta),
    V = L^2/(4 m rho^2) - G m^2/(2 rho) - 2 G m M / sqrt(rho^2 + zeta^2).

This is c1-b2's `E` with `r = 2 rho`. Two integrals, `E` and `L`: the reduced system has two degrees
of freedom, the level set `N = {E, L fixed}` is 3-dimensional, a section is 2-dimensional.

The vertical equation is `zeta'' = -kappa zeta / g^3` with `kappa = G S`
(`the_third_body_acceleration_has_constant_g_times_total_mass`). It does not contain `rho` except in `g`.

## 2. Join J1: invariance and reduction (hand)

The map `R` = (half turn about the axis) composed with (swap of the two pair bodies) is linear and
symplectic, and commutes with the flow because the equal masses make the equations symmetric. By
uniqueness of solutions, the fixed set of `R` is invariant. This is the "fixed space is invariant"
step of `c2-m1-c2` section 1 and of c1-b2. Rotation about the axis is a symmetry too, so `th` is
cyclic and `L` is its integral (Noether). Substituting the fixed-set form in the Lagrangian and
reading off `E` and `L` is the algebra checked above. Not checked by a program: that the reduced
Euler-Lagrange equations are the restrictions of the full ones. Named `sorry`
`invariance_and_routh_reduction`.

## 3. Join J2 and the floor (all time, from integrals)

**Floor.** `V >= L^2/(4 m rho^2) - B / rho` with `B = G m (m/2 + 2M)`, because `g >= rho`
(`the_third_gap_is_at_least_rho`) and `-2GmM/g >= -2GmM/rho`. The kinetic terms are `>= 0`, so
`E >= A/rho^2 - B/rho` with `A = L^2/(4m)`. If `E <= 0`, then `A - B rho <= E rho^2 <= 0`, so

    rho >= A / B = L^2 / (G m^2 (2m + 8M)).

Checked: `the_floor_on_rho_for_nonpositive_energy`, `a_over_b_is_the_closed_form`. So the pair gap is
`>= 2A/B`, each third-body gap `>= A/B`, **for all time**, for every solution with `E <= 0`, `L != 0`.
This agrees with c1-b2 (their `r >= b/a` with `r = 2 rho`). Their exact root is sharper for `E < 0`.

**Global existence (J2, hand).** Kinetic energy `= E - V <= E + 2GmM/rho_min + G m^2/(2 rho_min)`,
so velocities are bounded. Gaps are bounded below. A solution of an ODE with a locally Lipschitz
right side away from collisions, bounded velocity and a gap floor, cannot blow up in finite time.
Named `sorry`.

**Consequence.** For `L != 0`, `E < 0` (for `E = 0` only `d < A/B`: the point `rho = A/B`, `zeta = 0`, at rest, has `V = 0 = E`) and a hit distance `d <= A/B`, there is **no hit**: not a
finite one, not a late one. This is a statement about the whole class at once, not a finite search.
For `d > A/B` hits can occur (they form an open set); then the sets below must be taken inside the
no-hit part. I do not treat that case. The case `L = 0` (planar, the pair can collide on the axis) is
also not treated. Both are smaller classes.

## 4. The three decided sets

Let `N' ` be the part of `N` over the interior of the Hill region `R = {V < E}`.

**H, Hill-bounded: `E < E*(L)`.** Put `V_p(rho) = L^2/(4 m rho^2) - G m^2/(2 rho)` (the pair alone).
With `s = 1/rho`, `V_p - E* = (L^2/(4m)) (s - s*)^2 >= 0`, where `s* = G m^3/L^2` and

    E*(L) = -G^2 m^5 / (4 L^2),    reached at rho* = L^2 / (G m^3).

Checked: `the_pair_effective_potential_has_minimum_minus_g2_m5_over_4L2`. Since `g >= |zeta|`,
`E >= E* - 2GmM/|zeta|`. If `E < E*`, then `|zeta| <= 2GmM/(E* - E)` for all time
(`below_the_pair_threshold_zeta_is_bounded_by_the_integrals`). The third body never goes far, `u` has
a positive margin, and the gap floor holds. **No circle is needed.** This is a case where "the
u-margin comes from a circle" is not the whole story: B decides all of `E < E*` with integrals alone.
(It is the deeply bound corner and says nothing about excursions.)

**A, circle-decided.** Take the section `Sigma = {zeta = 0, zeta' > 0}` of `N`, and `P` its first
return map, area preserving in a suitable symplectic coordinate (standard for a 2-degree-of-freedom
section; join with J4). Suppose `gamma` is a `P`-invariant Jordan curve in the domain of `P`,
certified by an a-posteriori KAM theorem, and `D` the open disc it bounds. Then `P(D) = D` (the bounded
component of the complement of an invariant curve is mapped to itself, by orientation and area
preservation). So every orbit whose section points start in `D` stays in `D`: the flow-swept region of
`D` is a **bounded invariant open set**, and `zeta` is bounded on it, so `u` has a positive margin on
it by compactness (J4). Set `A` = union of such swept regions over all certifiable circles. `A` is
open if the section is transverse (a flow-box argument). Hit-free and floor: by section 3.

Important: A includes the chaotic zones **between** island chains inside `gamma`. What it needs is one
enclosing circle. That is the whole strength of B, and it is one dimension low: in three degrees of
freedom an invariant 2-torus does not separate the 5-dimensional energy surface, which is why the main
problem lacks it (the task's K5).

**X, escape found.** Suppose at some time `zeta > 0`, `zeta' > 0` and `e = zeta'^2/2 - kappa/zeta > 0`.
Since `zeta/g^3 <= 1/zeta^2`, we have `zeta'' >= -kappa/zeta^2`, so `e' = zeta' (zeta'' + kappa/zeta^2) >= 0`
while `zeta' >= 0` (`the_escape_test_energy_cannot_fall`: the identity
`zeta'' + kappa/zeta^2 = kappa (g^3 - zeta^3)/(zeta^2 g^3)` and `g >= zeta`, so `g^3 >= zeta^3`).
If `zeta'` ever reached 0 at some first time, `e` there would be `-kappa/zeta < 0`, but `e >= e(0) > 0`.
So `zeta' > 0` for ever, `e >= e0 > 0`, `zeta'^2 >= 2 e0`, and `zeta -> infinity` with speed at least
`sqrt(2 e0)`. The mirror test for `zeta < 0`. `X` is the set where the test holds at some time. It is
open: the condition is strict, holds at a fixed time, and the flow is continuous (J2, J3). Cost: one
finite integration to a certified time plus one inequality. Pair gaps stay `>= 2A/B`.

An exact example (`an_exact_start_that_passes_the_escape_test`): `G = m = M = 1`, `L = 1`. So `S = 3`,
`kappa = 3`, `mu = 2/3`, `E* = -1/4`, `rho* = 1`, floor `rho >= 1/10`. Start `rho = 1`, `p_rho = 0`,
`th' = 1/2`, `zeta = 100`, `zeta' = 1/2`. Then `e = 1/8 - 3/100 = 19/200 > 0`: escape. Also
`-1/4 < E < 0`, from exact bounds on the irrational `1/g` with `g >= 100`. This start is in `X`, and
in the range `E* < E < 0` of section 5.

**U** is everything else in `N'`.

## 5. The rest is closed, and not empty (hand; joins J1, J2, J3)

**Claim.** Let `L != 0`, `E* < E < 0`, `d <= A/B`. Then `X`, `A` are open and disjoint, and
`X != empty`, `N' \ X != empty`, `N'` is connected. Hence `boundary(X) ∩ N' != empty`, and every point
of it lies in `U`.

*Proof.* (a) **`X` and `A` are open and disjoint.** `X` is open by section 4. `A` is open, J4.
Disjoint: an orbit in `A` stays in a bounded set; an orbit in `X` has `zeta -> infinity`. (b) **`X` is
not empty.** Take `rho = rho*`, `zeta` large, `p_rho = 0`, `zeta' > 0`
fixed by `E`. As `zeta -> infinity`, `V(rho*, zeta) -> E*`, so `(mu/2) zeta'^2 -> E - E* > 0`, while
`kappa/zeta -> 0`. So the test passes for `zeta` large. And such a start is in `N'` (kinetic energy
positive). (c) **`N' \ X` is not empty.** Take `zeta = 0`, `zeta' = 0`, and `rho` with `V(rho, 0) < E`.
This exists because `min_rho V(rho, 0) < E*`: at `zeta = 0`, `V(rho, 0) = V_p(rho) - 2GmM/rho < V_p(rho)`,
so its minimum is below `E*`, which is below `E`. The plane `zeta = 0` is invariant (odd symmetry),
so the orbit has `zeta = 0` for ever and is not in `X`. (d) **`N'` is connected (J3).** `V` is
non-decreasing in `|zeta|`, since `1/sqrt(rho^2 + zeta^2)` falls. So if `(rho, zeta)` lies in the open
Hill region `{V < E}`, so does `(rho, zeta')` for `|zeta'| < |zeta|`. So the region is joined to
its slice `zeta = 0`. That slice is `{rho : V_p(rho) - 2GmM/rho < E}`. In `s = 1/rho` this is a
quadratic inequality in `s` with positive leading coefficient, so it is an interval. So the Hill
region is connected. Over each point the kinetic energy `E - V > 0` is a positive definite
quadratic form in `(p_rho, p_zeta)`, so the fibre is a circle. A circle bundle over a connected base
is connected. (e) A non-empty open set `X` in a connected space `N'` that is not all of it is
not closed, so there is a point `x` of its closure not in `X`. If `x` were in `A` (open), a
neighbourhood of `x` would lie in `A`, miss `X`, contradiction. If `x` is decided by `H` or by a hit,
it is not: `H` needs `E < E*`, and there are no hits (section 3). So `x` is in `U`. QED.

**What this does and does not say.**

- It needs **no circle** and no oscillatory theorem. It does not matter whether `A` is empty.
- It does **not** say `U` has interior. `boundary(X)` could be a thin set. Whether it carries
  positive measure is the content of what is quoted, and not shown here.
- It does **not** say `U` contains a rational start. `boundary(X)` is plausibly a codimension-1 set
  (the parabolic, zero-speed-escape set is expected to be a hypersurface by McGehee 1973 / Alekseev III
  as read in `r2-g8-o-sitnikov-statement`; I do not use this). A hypersurface can miss every rational
  point, or contain many: unknown. This is the T3 coverage worry, in miniature.
- The 'open' of the task is replaced by **closed**. `U` is the complement of open sets in `N'`.

## 6. What B decides, exactly

For `L != 0`, `E < 0`, `d <= A/B`, a start in the family is **decided by B** if and only if it is in
`H ∪ A ∪ X` with a certificate that is **finite and checkable**:

| Decided | Certificate | What it gives |
|---|---|---|
| `H` (`E < E*(L)`) | the exact sign of `E - E*` (radical sign, c1-b2 and `a1`, `a2`) | bounded for ever; floor `A/B`; `u` margin from `|zeta| <= 2GmM/(E* - E)` |
| `A` | an enclosing certified circle of the section map and a finite run to the section | bounded for ever; floor `A/B`; margin from the disc |
| `X` | a finite integration to a time at which `e > 0`, with `zeta' > 0` | positive-speed escape; no later hit |
| (no hit set) | none: `rho >= A/B` for all time | the J-margin, free |

Three honest limits on this table.

1. **A is a union over certificates, not one set.** What is needed is a circle that encloses a
   given rational start. Whether such a circle exists, is Diophantine, and can be certified is itself
   not decided by any finite step I know. Between two certified circles there are islands, a chaotic
   sea, and unknown circles. A rational start in the sea is in `U` for B's purposes, even if a larger
   circle exists that nobody has certified. So `A_certified` is a subset of "starts enclosed by an
   invariant circle", and I do not claim equality.
2. **Search can say yes to `X` and to a hit but never no.** For `U`, finite search never stops. This is
   the usual one-sidedness (`T2` versus `T3` in `LEAF_B.md`).
3. **A margin is a number, not a proof of uniformity over the family.** B gives a margin for a given
   start, from its circle. It does not give one margin for all starts of the class.

## 7. What is in `U` (and what B cannot reach)

Types of final motion, by the repo's trichotomy (`general_theorem.what_goes_on_for_ever_is_one_of_three_kinds`):
stay, one leaves with speed tending to 0, or swings out for ever and returns (oscillatory).

- **Stay, not in H and not in a certified disc.** In U. Includes starts in the chaotic sea inside an
  uncertified circle, or in a thin layer outside the last certified circle. Not shown to exist, not
  shown absent.
- **Zero-speed escape (type P).** In U for certain: the test needs `e > 0`, and the limit speed is 0.
  Exact equality is not available to a finite search (the repo's P2 problem).
- **Oscillatory (type O).** In U by definition: not bounded, so not in H or A; not escaping, so not in X.
  **Existence in this family is quoted** (J5): Alekseev's Theorems 8 and 9 are for a massless third
  body and small eccentricity as read in `r2-g8-o-sitnikov-statement`; part II p 511 says positive
  third mass "will be done separately"; Sitnikov 1960 has small positive mass for oscillation only.
  The snippet I saw says Alekseev and Moeckel go further. I did not read it. So for
  `M` a general rational mass, the claim "U contains oscillatory starts" is **not** established here.
  It does not matter for the verdict: section 5 gives `U` non-empty without it.
- **The "stochastic layer near `w = 0` outside the last certified circle."** Quoted from the task. In the
  standard picture it is the region of the section map next to the parabolic invariant manifolds, where
  the stable and unstable curves cross transversally, KAM circles accumulate but do not seal it, and
  starts there can be oscillatory. I could not identify the meaning of `w`; the snippet says "small
  `varpi`" (small angular momentum). Not used. **It is not shown here that this layer has interior or
  that it contains a rational start.**

## 8. The program and its named sorries

`uv run chemlean three_bodies/leaves/c1-b6-isosceles-coverage-limits.chem.py` prints two numbers and
ends "not finished (17 theorems; resting 6 on sorry, 4 on assumptions)". The four assumptions are the
`given` blocks of the inequality lemmas; each is shown for all positive reals under its hypothesis. The
exact checks with no sorry: the vertical mass reduction, the spin term, `kappa`, the pair minimum `E*`
as a perfect square, the floor `rho >= A/B`, its closed form, `g >= rho`, the escape-test monotonicity,
an exact escape start with `-1/4 < E < 0`, the Hill bound for `E < E*`, and the dimension count.
`--sorries` lists:

1. `invariance_and_routh_reduction` (J1, hand).
2. `global_existence_for_nonpositive_energy_and_nonzero_spin` (J2, hand).
3. `the_reduced_level_set_is_connected_and_the_escape_set_is_open` (J3, hand, section 5).
4. `a_certified_circle_traps_the_region_it_encloses` (J4).
5. `oscillatory_starts_exist_in_the_family` (J5, **quoted**).
6. `certified_circles_exist_for_some_rational_start` (open; not needed for non-emptiness of `U`).

The topological steps of section 5 (connectedness, closure, openness) are hand proofs and are not in
the program. I did not run the test suite or ruff, as instructed.

## 9. Conclusion: a partial verifier on a measure-zero class

1. **What B decides**: starts of the symmetric family that are Hill-bounded (`E < E*`), or enclosed by
   a certified circle, or pass the finite escape test. For all of them the gap floor is `A/B`, free,
   from `E` and `L`.
2. **What it does not**: `U`, a closed non-empty set (for `E* < E < 0`) that contains the boundary of
   the escape set, the zero-speed escapes, and, if the quoted theorems apply to the mass `M`, oscillatory
   starts. For those, B has no certificate, and any positive certificate would have to be an
   argument about the section map near the separatrix, which is a different problem.
3. **Measure zero.** The family (axis fixed) is a 6-dimensional subspace of 12 dimensions. Letting the axis
   direction vary (2 more parameters) gives an 8-dimensional set, still of measure zero. (Audit note: the
   proofs above fix the axis; rotating the data is a symmetry, so nothing changes.) It has rational points
   (a rational axis gives a rational half turn) and no more than those. It is **not** the rational
   inputs of D. A rational start with asymmetric data is outside it.
4. **Nothing for asymmetric data.** The invariant circles are of a 2D map. For a generic start the
   reduced problem has at least 3 degrees of freedom; tori do not separate; the K5 obstruction stands.
   The floor `A/B` uses the symmetric energy formula and does not extend (an asymmetric start can
   have a pair gap that varies independently). I make **no** claim of stability of B's certificates
   under small asymmetric perturbation, in either direction.
5. **B closes neither c1 nor D.** It is a partial verifier for T2: it gives a margin on a small class
   for every start that it decides, and it shows by section 5 that an undecided region of the same
   family exists regardless of how many circles are certified.

## 10. What is left (strictly smaller)

1. J1, J2, J3 as full proofs (the first two are routine ODE and symmetry; J3 is a short topology
   argument written out above).
2. Does `U` have interior in the family? An argument that `boundary(X)` has positive measure, or the
   opposite, for `M > 0`. This is the real content of the quoted layer.
3. Does `boundary(X)` contain a rational start for a given `(m, M, L)`? Needs a rational point on a
   hypersurface that is expected to be transcendental in character.
4. Read Alekseev, Moeckel and the paper with "Hu et al." (candidate: arXiv:2308.00338) for the oscillatory
   existence with `M > 0` and for what `w` means. Then replace J5 by a read statement or drop it.
5. Read c1-b1 to c1-b5 as they now stand and check sections 3 and 4 against them. One actual certified
   circle for one rational datum, to make `A` non-empty (the task of c1-b4/b5).
6. The cases `d > A/B` (open hit set) and `L = 0` (planar, collisions possible).
