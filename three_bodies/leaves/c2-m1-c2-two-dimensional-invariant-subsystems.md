# Lemma c2-m1-c2-two-dimensional-invariant-subsystems

Node M1 of `LEAF_B.md`, strategy C(2). Status: **refuted as stated (four systems, not three), with a
corrected statement proved by hand. Adversarial check: the collinear hit claim was overclaimed and is
narrowed below.** The list of three systems is incomplete. There are four. The fourth is a
non-planar isosceles family with the pair moving on a fixed axis. Also the claim "NOHIT fails" is
true for three of the four and needs a mass condition for the collinear one (sections 4, 5).
Checks: `c2-m1-c2-two-dimensional-invariant-subsystems.chem.py` (12 theorems, 4 named `sorry`).

## Joins made by reading, and sources

Joins that no program checks:

- **J1 (classification, section 3).** A hand case analysis over all closed subgroups of
  O(3) x S_3. The program repeats it by brute force only inside the octahedral group O_h
  (48 rotations and reflections) times the allowed permutations, for three mass vectors. It does
  not cover other angles. Named `sorry` `every_subgroup_not_only_those_inside_the_octahedral_group`.
- **J2 (reduction count).** Reduced dimension `2c - 2` for a free circle action and `2c - 4` for a
  free SO(3) action at nonzero momentum (Marsden-Weinstein). Recalled, **not read**. Freeness off
  the axis locus is read from `r2-g2-m1-spatial-obstruction` (its J1). Named `sorry`.
- **J3 (hit time, section 5).** A hand ODE comparison. The program checks signs at rational states.
  Named `sorry`.
- **J4 (the band).** "Polar band" here is `Z_delta = { Theta <= delta^2 }` of
  `m1o-quadrupole-secular-classification` (G), with `Theta = (1 - e^2) cos^2 i`. That it equals the
  band of notes 183 and 184 is a join by hand, as that leaf says. Notes 183 and 184 were **not read**
  for this leaf (only the first page of 184 and the file list). Named `sorry`.
- **J5.** The meaning of "2-dimensional Poincare section": section 1. This is my reading of the
  task wording. If the task meant something else the count changes.

Sources.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/ROUND2.md` header names, `r2-g2-m1-spatial-obstruction.md` header and section 0 | **read** |
| `m1o-quadrupole-secular-classification.md` section 2 (F), (G) | **read** (the definition of `Z_delta`) |
| `r2-g2-m1-assembly-with-s2-interface.md` header and joins | **read** |
| Sitnikov, Alekseev (via GMPS) | quoted in the task, **NOT read**. Nothing rests on them |
| Marsden-Weinstein reduction | recalled, **NOT read** |
| Herman's question, Poincare recurrence, Sigma_2 shift conjugacy (items 1 and 3 of strategy C) | not used here |

No float is used. The program works over exact fractions.

## 0. The verdict in short

1. **Four systems, not three.** For masses with `m_i = m_j` the fixed spaces with a 2-dimensional
   section are: (i) collinear; (ii) planar isosceles; (iii) the Sitnikov-type spatial isosceles
   (pair rotating about the axis through the third body); (iv) the **pair-axis isosceles**: pair on a
   fixed axis `n`, third body in the plane normal to `n`, the whole triangle turning about `n`.
   For `m_i != m_j != m_k` there is only (i).
2. **Spin of the exchanged pair.** In (i), (ii), (iv) the pair {i,j} has relative position parallel
   to relative velocity: zero spin. Exact (section 4). In (iii) the pair spin is nonzero, but the
   outer body moves on the spin axis, so the outer spin is zero.
3. **NOHIT.** In (ii) and (iv) the pair separation is strictly concave at all times. So the pair
   hits (or the solution ends in another collision) within a time of one binary period, or leaves
   for ever. In (i) the same concavity holds only **while {i,j} is the nearest pair** and
   `m_k < (4/3)(m_i + m_j)`. The nearest pair in a collinear orbit can change, and then the
   argument does not give a hit (adversarial check, section 5). For a heavier third body it is not
   decided here.
4. **The band.** (i), (ii), (iv) have pair spin zero, so `e = 1` and `Theta = 0`: they lie in
   `Z_delta` for every `delta`, because `Z_delta` contains the whole locus `e = 1`. (iii) lies in
   `Z_delta` by a cone argument (section 6). So the corrected statement: **every 2-dimensional
   symmetric subsystem sits in the critical locus `Theta = 0`**. That part of the task's claim stands.
5. **What this does not give.** It does not rule out an invariant circle or barrier that is not a
   fixed-point set (the slow reductions of round 2 were averaged, not fixed sets). So the "Why" of
   the task, as an explanation of the round 2 failures, is only half supported (section 7).

## 1. Definitions (my reading, J5)

Phase space: three bodies, masses `m_i`, centre of mass and total momentum zero. Configuration space
`C = {q in (R^3)^3 : sum m_i q_i = 0}`, dimension 6, phase space `T*C`, dimension 12.

`Gamma` = the group of pairs `g = (A, sigma)`, `A in O(3)`, `sigma` a permutation of bodies with
`m_{sigma(i)} = m_i`, acting by `(g q)_{sigma(i)} = A q_i` on positions and momenta alike. It is
linear and symplectic. No time reversal.

For a subgroup `H`, `F = Fix(H)` is a symplectic subspace `F_q x F_p` with `F_q = F_p`, of dimension
`2c`, `c = dim F_q`. Collision points are not phase points. A fixed space inside the collision locus
(for example `A = 1` with a swap gives `q_i = q_j`) is **dropped**. The flow preserves `F`.

The residual symmetry: the rotations `X in so(3)` that map `F` into itself, modulo those acting as
zero on `F`. Let `k` be the dimension of that Lie algebra (it is 0, 1 or 3). The program computes `k`
exactly for each fixed space. Reduction at a generic nonzero momentum:

    reduced dimension  d = 2c      if k = 0
                         2c - 2    if k = 1
                         2c - 4    if k = 3

(J2). The energy level has dimension `d - 1` and a Poincare section `d - 2`. So
**"2-dimensional section" means `d = 4`**, a reduced system with two degrees of freedom.
A one degree of freedom system (`d = 2`) has a 0-dimensional section and is integrable.

## 2. The table (program, exact)

Every fixed space found inside O_h x permutations, with its invariants. `c`, `k`, `d`, the shape of
the generic configuration, the number of pairs with identically zero spin, and the number of pairs
whose outer motion is along the pair-spin axis. Multiplicities are counts of distinct subspaces.

Masses (1,2,3), only `sigma = id`:

    c=2 k=0 d=4 collinear   x13   <- 2-D section
    c=4 k=1 d=6 planar      x9
    c=6 k=3 d=8 space       x1

Masses (1,1,2), the swap of bodies 1 and 2 allowed (the rows with `d = 4` are the four families):

    c=1 k=0 d=2 collinear (symmetric collinear)
    c=2 k=0 d=4 collinear                        <- (i)
    c=2 k=0 d=4 planar, 1 pair of zero spin      <- (ii) planar isosceles
    c=3 k=1 d=4 space, pair-12 spin nonzero, outer spin zero, R parallel to the spin axis
                                                 <- (iii) Sitnikov-type
    c=3 k=1 d=4 space, pair-12 spin zero         <- (iv) pair-axis isosceles
    c=2 k=1 d=2 planar (planar central: A = -1 on the plane)
    c=3 k=3 d=2 space  (central: A = -1 with the swap)
    c=4 k=1 d=6 planar, c=6 k=3 d=8 space

Masses (1,1,1): the same rows, and in addition `c=2 k=1 d=2` equilateral triangles (the 3-cycle
fixed space), which is a one degree of freedom system. No further `d = 4` row.
Theorems `generic_masses_have_only_the_collinear_two_dimensional_section`,
`equal_pair_gives_exactly_four_families_with_a_two_dimensional_section`, `equal_masses_add_no_fifth_family`,
`the_pair_axis_family_is_not_one_of_the_three_in_the_lemma`.

## 3. The classification by hand (J1)

Let `H <= Gamma` be a closed subgroup, `F = Fix(H) != 0`, not in the collision locus. Let
`pi: H -> S_3` be the permutation part, `K = ker(pi) = H cap (O(3) x 1)`, `V = (R^3)^K`, `v = dim V`.
Write `W = R^2` for the Jacobi space: `r = q_i - q_j`, `R = q_k - (q_i + q_j)/2` when `m_i = m_j`.

**(a) `pi(H) = 1`.** Then `F = V (x) W`, `c = 2v`. A closed subgroup of O(3) that fixes a plane pointwise
is `{1, sigma_Q}`. One that fixes a line is any subgroup of O(2) x {1, -1}-type about that line.
So `v = 3`: `K = 1`, the whole space (`c = 6`, `k = 3`, `d = 8`). `v = 2`: planar (`c = 4`, `k = 1`
about the plane normal, `d = 6`). `v = 1`: collinear (`c = 2`, `k = 0`: only the rotations about the line
preserve `F` and they act as the identity there, `d = 4`). `v = 0`: `F = 0`.

**(b) `pi(H)` contains only a swap of an equal pair `{i,j}`.** Pick `(A, swap)` in `H`. Then `A`
normalizes `K` and preserves `V`. A point of `F` has `q_i = A q_j`, `q_j = A q_i`, `q_k = A q_k`, so
`A r = -r`, `A R = R`. Hence `F = V_- (+) V_+` (eigenspaces of `A|V`) and `c = v`.
`(A,swap)^2 = (A^2, id)` lies in `K`.

- `v = 3` (`K = 1`): `A^2 = 1`. `A = 1` gives `r = 0`, collision, dropped.
  `A = -1`: `r` free, `R = 0`. Central, `k = 3`, `d = 2`.
  `A = sigma_P` (reflection in a plane `P`): `r` along the normal `n`, `R` in `P`. This is **(iv)**.
  `k = 1` (rotation about `n`), `d = 4`.
  `A = R_pi^l` (half turn about a line `l`): `r` perpendicular to `l`, `R` along `l`. This is **(iii)**.
  `k = 1` (rotation about `l`), `d = 4`.
- `v = 2` (`K = {1, sigma_Q}`, `V = Q`): `A|Q` is an involution of the plane. A reflection of `Q`:
  `r` and `R` in `Q`, `r` along the mirror normal, `R` along the mirror: **(ii)**, `c = 2`, `k = 0`
  (rotations about the normal of `Q` break the mirror), `d = 4`. `A|Q = -1`: `R = 0`, planar central,
  `k = 1`, `d = 2`. `A|Q = 1`: collision.
- `v <= 1`: `c <= 1`, `d <= 2`.

**(c) `pi(H)` contains a 3-cycle** (all three masses equal). `(A, c3)^3 = (A^3, id)` lies in `K`.
On `W = R^2` the 3-cycle is a turn by `2 pi/3`. A point of `F` needs `A` to have a rotation plane
with angle `+-2 pi/3` on the right side, which gives `c = 2` at most: the equilateral triangles in a
plane normal to the axis. `k = 1`, `d = 2`. Any `H` with a 3-cycle has `F` inside this one.

Since `d = 4` occurs only for `c = 2, k = 0` or `c = 3, k = 1`, and these are the rows above,
the list is **(i), (ii), (iii), (iv)**. `(iv)` is missing from the lemma. It needs `m_i = m_j` like (ii)
and (iii). It is not (ii): for nonzero angular momentum about `n` the triangle plane turns, so the
motion is not planar. It is not (iii): in (iii) the pair rotates and the third body sits on a fixed
axis; in (iv) the pair sits on a fixed axis and the third body goes round it.

## 4. Spin of the exchanged pair

For a point of `F` and the exchanged pair `{i,j}`:

- (i) collinear: `r` and `rdot` lie on the line, so `r x rdot = 0`.
- (ii), (iv): `r = (1 - A) q_i`-type, along the mirror normal `n`, and so is `rdot`. So `r x rdot = 0`.
  The program checks this on random exact states of each family, and the table shows
  "1 pair with zero spin" for them.
- (iii): `r = (1 - R_pi) q_i = 2 q_i^perp`, `rdot = 2 qdot_i^perp`, both perpendicular to `l`. So
  `r x rdot` lies along `l` and is nonzero for a generic state. The outer position is
  `R = q_k - (q_i + q_j)/2`, and `q_i + q_j = (1 + R_pi) q_i = 2 q_i^par` lies on `l`, as does `q_k`.
  So `R` and `Rdot` lie along `l`: the outer spin `R x Rdot` is **zero**, and `R` is parallel to the
  pair spin axis. (Checked at exact states: `sitnikov_type_state_keeps_the_symmetry_and_the_outer_body_on_the_axis`.)

For the other two pairs `{i,k}` in (ii), (iii), (iv): `|q_i - q_k| = |q_j - q_k|` by symmetry. So when the
exchanged pair is not the nearest, the nearest pair is a tie and the "same inner pair" question has no
unique answer. In a state with a unique nearest pair, that pair is `{i,j}`. This justifies talking only
about `{i,j}`.

## 5. NOHIT: the pair separation is concave (J3)

Let `rho = |r|` for the exchanged pair, `M = m_i + m_j`. A hit of the pair is `rho -> 0`.

**(ii) and (iv).** `r = rho n` with `n` fixed in the mirror normal direction. Every force on body `i` from
body `k` has a component along `n` pointing to the mirror plane (body `k` lies in the plane). So

    rho'' = - M / rho^2 - m_k rho / d_ik^3  <=  - M / rho^2  < 0,      d_ik = |q_i - q_k|.

The program checks the sign on a rational state (bodies (3/2,0,+-4), (-3/2,0,0), masses 1,1,2,
distances 8, 5, 5): the relative acceleration along `z` is negative and at most `-2/64`.
Equations hold for every value of the angular momentum about the axis.

**(i) collinear.** Order the bodies `i, j, k` on the line with `{i,j}` nearest. Then `k` is not between
them (else it would be nearer to one of them than `rho`), say beyond `j`, at distance `D >= rho` from
`j`. Then

    rho'' = - M / rho^2 + tau,    tau = m_k ( 1/D^2 - 1/(D + rho)^2 ),
    tau rho^2 = m_k t^3 (2 + t) / (1 + t)^2,    t = rho / D in (0, 1].

The function `t^3 (2+t)/(1+t)^2` is increasing and equals `3/4` at `t = 1`. (Program: exact check on a
grid of 100 points; the monotonicity is also clear from the derivative of `log`, each factor
`t^3`, `2+t` rising faster than `(1+t)^2` in the range.) So `tau rho^2 <= (3/4) m_k`. If
`m_k < (4/3) M` put `M' = M - (3/4) m_k > 0`; then `rho'' <= -M'/rho^2 < 0` while `{i,j}` is nearest.

**Lemma (hit or unbind).** Let `rho > 0` be `C^2` on `[t0, T)`, with `rho'' <= -M'/rho^2`, `M' > 0`,
`rho(t0) = rho0`, `rho'(t0) = v0`, and `rho <= rho_*` on the interval. Put `gamma = M'/rho_*^2`. Then
`rho'' <= -gamma` and `rho(t) <= rho0 + v0 (t - t0) - gamma (t - t0)^2 / 2`. The right side is negative
for `t - t0 > (v0 + sqrt(v0^2 + 2 gamma rho0)) / gamma`. So `T` is at most that time: the pair
separation reaches 0, or the solution ends in another collision, before then. If `v0 <= 0` the bound
is `t - t0 <= rho0^{3/2} sqrt(2 / M')`, the radial free-fall scale, about one binary period.
Proof: the displayed inequality is Taylor with the integral remainder. `QED`.

The alternative is `rho > rho_*` somewhere: the pair separation is not bounded by `rho_*`. If the
diameter is bounded along the orbit (the NOHIT-and-bounded regime of `LEAF_B`), one can take
`rho_*` = the diameter and the pair hits. So **in (ii), (iv), no orbit
with bounded diameter avoids a hit** (or another collision): NOHIT fails. (For them `M' > 0` is automatic.)
In (i) with `m_k < (4/3) M` the same follows only for an interval on which `{i,j}` stays the nearest
pair. `{i,j}` nearest is not preserved by the flow (the gap `d_jk` can fall below `rho`). So for a
collinear orbit the argument gives a hit only if `{i,j}` is nearest from `t0` to the end. **Not proved**
that a bounded collinear orbit hits. The check also found the monotonicity remark above sloppy: the
clean proof is `d/dt log f = 3/t + 1/(2+t) - 2/(1+t) > 3 - 2 > 0` on `(0,1]`.

Not decided: (i) with `m_k >= (4/3) M`. The tide can then exceed the pair attraction, and I have no
argument either way. I do not claim the lemma's "hits within one binary period" there.

## 6. (iii) lies in the polar band (J4)

Take the inner orbit of the pair `{i,j}` with spin `j_vec = r x rdot`, unit direction `jhat`. Let `N` be the
unit normal of the outer orbit, `Theta = (1 - e^2) cos^2 i = (1 - e^2) (jhat . N)^2`.

**Cone inequality.** `N` is perpendicular to the outer position `R`. If the angle between `R` and
`+-jhat` is `alpha`, then `jhat . N = (jhat - (jhat . Rhat) Rhat) . N`, so `|jhat . N| <= sin alpha`.
Hence `Theta <= sin^2 alpha`. So every state whose outer position is within angle `delta` of the inner
spin axis lies in `Z_delta`.

In (iii), `R` is parallel to `jhat` (section 4): `alpha = 0`. The outer spin is zero, so `N` is not defined
on the family itself. The inequality holds for every `N` that is perpendicular to `R`, so `Theta = 0` for
any choice, and `Z_delta` is closed. Every state of (iii) with `r x rdot != 0` is therefore in `Z_delta` for
all `delta > 0`. `QED`, up to J4. For (i), (ii), (iv), `j_vec = 0`, so `e = 1`; the locus `{e = 1}` is part of
the critical set `{Theta = 0}` (the quadrupole leaf, end of (G)). The osculating elements are singular
there (a radial Kepler orbit), so "inside the band" for these means "on the boundary locus of the band".

Whether the band of notes 183 and 184, a set in the full phase space defined by their torque estimates,
contains these families is not shown.

## 7. What this means for node M1

What is proved:

1. For `m_i = m_j`, exactly four symmetric subsystems (fixed-point sets of subgroups of `Gamma`) have a
   2-dimensional section. For distinct masses only the collinear one does.
2. Three of them (and the fourth in the polar-band sense) are exactly the places where the nearest pair has
   zero spin, or sits in the critical locus. Orbits in (ii), (iv) hit, in the bounded regime, in about one
   binary period. In (i) this holds only while the pair stays nearest (mass condition). So **for
   (ii) and (iv) no M1 trapping orbit lives there; for (i) this is not proved.** For (iii), the Sitnikov-type family, its states are in
   `Z_delta` for all `delta`, so it is a band phenomenon.

What is not proved, and the task's "Why" overreaches:

- A KAM or twist barrier does not need a symmetric subsystem. The round 2 planar route used an averaged
  (slow) reduction, which is a 2-degree-of-freedom approximate system with no exact symmetry subspace.
  Section 3 says nothing about it. Round 2 refuted those routes by other means (Lemma NS: no exact second
  integral). So the statement "this explains why every planar or spatial KAM route failed" is **not**
  supported by this lemma. At most it explains why no *exact* low-dimensional symmetric reduction offers a
  barrier outside the band.
- Higher-dimensional invariant tori (3 degrees of freedom) also exist and may constrain motion. The
  claim "twist barriers need a 2-dimensional subsystem" is a statement about separation of the energy
  level by invariant circles in a 2-D section. It is true for that mechanism (invariant circles separate
  a 2-D section, tori in 4-D do not: Lemma NS of `r2-g2-m1-assembly-with-s2-interface`). It is not a
  theorem that no other barrier can exist.
- Items 1 and 3 of strategy C (Herman, Sigma_2-completeness) are untouched.

## 8. The corrected statement

> Let `m_i = m_j`. Let `Gamma` be the linear symmetries of the 3BP Hamiltonian (rotations,
> reflections, exchanges of equal masses, no time reversal). Let `F = Fix(H)` for a subgroup `H`, not
> inside the collision locus, with residual rotation algebra of dimension `k` and reduced dimension
> `d = 2c - (0, 2, 4)[k] = 4` (a 2-dimensional section). Then `F` is one of
> (i) collinear; (ii) planar isosceles; (iii) Sitnikov-type spatial isosceles (pair half-turn about the
> axis of the third body); (iv) pair-axis isosceles (pair mirrored in a plane through the third body).
> (ii), (iii), (iv) need `m_i = m_j`. For `m_i, m_j, m_k` distinct only (i) occurs.
> In (i), (ii), (iv) the exchanged pair has `r x rdot = 0`; in (ii), (iv), and in (i) when
> `m_k < (4/3)(m_i + m_j)`, the pair separation is strictly concave (in (i) only while {i,j} is the nearest pair), and in (ii),
> (iv) any orbit of bounded diameter has a hit; in (i) a hit is not proved. In (iii) the outer position is parallel to the pair spin axis, so the states lie in
> `Z_delta` for every `delta > 0`; in (i), (ii), (iv) they lie in `{e = 1}`.

Remaining open here: (a) the full proof of J1 beyond O_h is by hand, not run; (b) J2, J4 as above;
(c) collinear with `m_k >= (4/3)(m_i + m_j)`; (d) what replaces the lemma as an explanation for the
round 2 failures: a statement about averaged reductions, not fixed sets.

## 9. The sorries to run

`uv run chemlean --sorries three_bodies/leaves/c2-m1-c2-two-dimensional-invariant-subsystems.chem.py`
lists four: the subgroup analysis beyond O_h, the free-action reduction count, the hit-time comparison,
and the band equality. I did not run `--sorries` on `general_theorem.chem.py`, since I changed no file
there.
