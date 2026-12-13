# H774. The angle contradiction at an outer apsis

Leaf of H774 (kind: reduction). It serves the last paragraph of
[note 187](../notes/187-b-apsidal-reflection.md) section 5. The checks are
in [h774-apsidal-angle-contradiction.chem.py](h774-apsidal-angle-contradiction.chem.py).

## Status

**Proved, on one cited hand argument.** Every step of this leaf is
checked by chemlean, except one: the alignment conclusion of
[note 100](../notes/100-b-polar-alignment.md) sections 2 and 3. The
lemma takes that conclusion as its input ("the alignment gives k
parallel or antiparallel to A"). I have now read note 100. This leaf
checks its algebra (the bracket and its case split, section 4). The
limiting equation itself is still a hand argument of note 100. The
named sorry `note_100_alignment_at_the_launch` stands for it.

This goes further than the earlier attempt in three ways.

1. **Fewer inputs.** The hypotheses "|A| -> 1" and "|b|/p^2 -> 0" are not
   needed as dynamical inputs. With Y.V = 0, the launch bound
   |B_physical| <= eta p^2 alone gives |A| = s with
   |s - 1| <= 8 eta / mu (section 2). The hypotheses (1) of note 100
   (P -> oo, E + 1/2 = o(1/P), |A_0| -> 1) all follow from the launch
   data (section 3). Note 100 derives |b| = o(p^2) itself, in its
   section 2.
2. **The algebra of note 100 section 3 is checked** (section 4).
3. **The example is checked against every listed launch condition**
   (section 6). B_physical is exactly zero. p^2 and the coupling Psi
   have explicit bounds. The example is in the family for every
   s >= max(3, 27/(2 eta)).

## Joins made by reading (no program checks them)

1. **J1. Note 100 sections 2 and 3.** At a test point with pair 12
   closest, (1) of note 100 and a safe future over the window of its
   section 3 give k x A -> 0 at that point. The window is a tau-interval
   of length one past the test point, plus the room section 2 needs.
   I read the argument. It rests on note 95 (5), (6) and note 89, which
   I did not read. The sorry `note_100_alignment_at_the_launch` stands
   for J1.
2. **J2. Definitions.** A = V x h/K - N, B = |V|^2/2 - K/R, h = Y x V,
   s = q x u, k = s/|s|, L = s + rho h, E = eps + rho B - Psi as in
   [note 95](../notes/95-b-forced-pair.md) section 1 (read).
   p = rho sqrt(K)/|L| as in [note 183](../notes/183-b-polar-torque.md)
   section 1 and [note 185](../notes/185-b-shrinking-band.md) section 1
   (read). B_physical is B in physical coordinates, as in 185 (2).
   I assume 186's scaled variables N = Y/S, z = sqrt(S) V,
   w = N.z, T = |N x z|^2 refer to the same physical launch state.
3. **J3. The list of launch conditions.** I took the conditions of
   [note 186](../notes/186-b-rational-returns.md) section 1 and note 187
   section 1 to be exactly those listed in section 6 below.
4. **J4. Triangle inequality** for the distances |Y + beta q| and
   |Y - alpha q|: each lies within r of R = |Y|.
5. **J5. The contradiction sequence.** NOHIT, the positive sign, and a
   safe future that reaches the window of note 100 section 3 are
   hypotheses of the lemma. They come from 187 section 5 and are not
   shown here. Note 100 section 1 states its conclusion for a future that
   is recurrent and respects the weak floor, and its section 2 says "if
   recurrence is assumed all requested angles are reached". The lemma does
   not prove that recurrence. 187 section 5 argues that the angular
   interval is reached, because the lower binding bound gives a finite
   radius on every incomplete interval. That argument is part of J5.

## Sources

| Source | Status |
|---|---|
| Note 187 sections 1, 2, 5 | read |
| Note 186 sections 1, 5, 6, 7 | read |
| Note 100, whole note (sections 1 to 6) | read |
| Note 185 sections 1 and 2 | read |
| Note 95 sections 1 and 2 (units, definitions, conic identities) | read |
| Note 183 section 1 (definition of p) | read |
| Note 95 (5), (6), note 89 (3), used inside note 100 | not read; only quoted by note 100 |

No outside paper is used.

## 1. What is claimed

Take the apsidal family of 187 section 1, with the extra launch bound
|B_physical| <= eta p^2. So Y.V = 0 at launch, w = 0, T >= mu,
|z| <= 1/mu, |E + 1/2| <= eta p^2, and |nl| >= c0, |n^2 - l^2| >= c0
for a fixed c0 > 0. Here n = k.N, l = k.P, P = V/|V|.

**Claim.** There is no sequence of such launches with eta -> 0,
S -> oo, NOHIT, and a safe future that reaches the window of note 100
section 3.

## 2. A is a multiple of N, with scalar tending to +1

Scaled variables: Y = S N, V = z/r with r^2 = S. Then
(`scaled_outer_spin_and_eccentricity_vector`)

    V x (Y x V) = N |z|^2 - z w,      |h|^2 = S T.

So A = (N |z|^2 - z w)/K - N, and A.N = T/K - 1 since
|z|^2 = w^2 + T (`A_dot_N_equals_T_over_K_minus_one`). With w = 0:

    A = s N exactly,     s = T/K - 1.     (`apsidal_launch_makes_A_a_multiple_of_N`)

There is no o(1) in the direction. Also A is normal to h for any Y, V
(`A_lies_in_the_outer_plane`).

**The scalar from the outer energy.** With w = 0, |z|^2 = T, so

    B = (T - 2K)/(2S).                     (`scaled_outer_energy`)

This agrees with the conic identity of note 95,
B = K^2(|A|^2 - 1)/(2|h|^2), when |A| = |s| and |h|^2 = S T
(`apsidal_A_agrees_with_the_conic_identity_of_note_95`). That is an
independent check of the formula for A.

Now p^2 <= 4/P with P = |h|^2/K = S T/K (section 3). So
|B| <= eta p^2 gives

    |T - 2K| T <= 8 eta K,      |s - 1| mu <= 8 eta.
    (`outer_energy_bound_pins_T_near_2K`, `scalar_tends_to_plus_one`)

So s -> +1 as eta -> 0. Once 16 eta <= mu, s >= 1/2
(`scalar_is_at_least_a_half_once_eta_is_small`). In particular s is
nonzero and positive. This answers the sign question of the lemma.
s -> -1 is impossible: it would need T -> 0, against T >= mu. And
s = 0 would mean T = K, which is excluded once 8 eta < mu.

This route is sharper than the one in 187. It does not use |A| -> 1
from 186 section 6 or 185 section 2; it derives it. The form of the
lemma, 1 - (A.N)^2 = T w^2/K^2 + o(1) with w = 0, is the same fact:
(A.N)^2 = s^2 -> 1.

The sign does not decide the contradiction. Section 5 uses only
s^2 >= 1/4. A wrong sign could not make it vacuous.

## 3. The hypotheses (1) of note 100 hold at launch

Note 100 (1) asks at the test point for

    P = |h_0|^2/K -> oo,    E + 1/2 = o(1/P),    |A_0| -> 1.

* P = S T/K >= S mu/K -> oo (`note_100_P_grows_with_the_launch_radius`).
* |L| >= rho H - |s_inner|, with |s_inner| bounded by energy and the
  floor (note 95 section 2). For large S, rho H >= 2|s_inner|, so
  |L|^2 >= (rho H)^2/4 (`total_spin_is_at_least_half_the_outer_one`).
  Then p^2 H^2 <= 4K, that is p^2 <= 4/P
  (`p_squared_is_at_most_four_over_P`).
* So |E + 1/2| <= eta p^2 gives |E + 1/2| P <= 4 eta -> 0
  (`energy_excess_is_small_against_one_over_P`).
* |A_0| = |s| -> 1 by section 2.

Note 100 also needs pair 12 closest, fixed mass ratios with
delta != 0, floor one, and the weak floor on the future. The first
three are launch conditions of 186 section 1. The last is NOHIT. Note
100 says its proof needs only the future through
0 <= tau <= 1/p plus a bounded extra amount. Section 3 at the launch
needs only the first part of it. That this future is reached is J5.

Note 100 section 2 then gives |b| = o(p^2) uniformly on the window.
So the lemma's hypothesis |b|/p^2 -> 0 is a consequence, not an
extra input.

## 4. The algebra of note 100 section 3

Note 100 section 3 gets the limiting equation, throughout an interval
of tau-length one,

    k x X = 0,     X = F A + (5/2)(k.A)(k - c m),     F = (1 - 5c^2)/4,

with m the outer normal and c = k.m constant. This equation is J1.
Its case split is checked here. Use the frame (m, e, e') with k in the
(m, e) plane: k = (c, q, 0), q^2 = 1 - c^2. A = (0, a1, a2), since A is
normal to m.

* X = (0, (11 - 15c^2)/4 a1, F a2)
  (`note_100_bracket_in_the_rotating_frame`). So X is normal to m.
* k x X = (q x2, -c x2, c x1) for X = (0, x1, x2)
  (`note_100_cross_with_a_vector_normal_to_m`). If c != 0 this is zero
  only if X = 0.
* F = 0 forces (11 - 15c^2)/4 = 2 (`note_100_two_factors_never_vanish_together`).
  So for 0 < |c| < 1, X = 0 needs a1 = 0 or a2 = 0 throughout. As k
  turns about m at the nonzero rate c, and A is a fixed nonzero vector
  normal to m, neither A.e nor A.e' vanishes on an interval. (A.e is
  a cos(theta) + b sin(theta) in the angle of turning. By hand.)
* |c| = 1: F = -1, X = -A and |k x A|^2 = |A|^2 -> 1
  (`note_100_polar_case_bracket_is_minus_A`). Impossible.
* c = 0: k x X = (k x A)/4 (`note_100_equatorial_case_leaves_k_cross_A`).
  So k x A = 0.

Compactness then gives c = o(1) and k x A = o(1) uniformly on the
window, including the launch. That step is note 100's and is part of J1.

## 5. The contradiction

Write k = (n, l, c) in the frame (N, P, N x P). It is orthonormal since
Y.V = 0, and N x P = m. So l^2 <= 1 - n^2
(`spin_components_in_outer_frame`). For unit k, N
(`cross_with_a_multiple_of_N`):

    |k x A|^2 = |k x sN|^2 = s^2 (1 - n^2).

From |nl| >= c0 and |n| <= 1: l^2 >= c0^2, so 1 - n^2 >= c0^2
(`transverse_part_bounded_below_by_nl`). With s >= 1/2:

    |k x A|^2 >= c0^2/4.            (`alignment_defect_has_fixed_lower_bound`)

This holds at every launch of the sequence once 16 eta <= mu. It
contradicts k x A -> 0 from J1. The theorem
`the_apsidal_family_contradicts_alignment` puts the chain together.

Equivalently: k x A -> 0 with A = sN and s -> 1 gives 1 - n^2 -> 0, so
l -> 0, against |l| >= |nl| >= c0. The bound |n^2 - l^2| >= c0 is not
used here. It is needed in 187 section 4.

Note 100 also gives c -> 0, which our launches need not violate. The
contradiction comes from the direction of A, not from c.

## 6. The family is nonempty

Masses 3/4, 1/4, 1/3 in note 95 units. Then alpha = 3/4 != beta = 1/4,
nu = 3/16, gamma = 1/3, K = 4/3, lambda = 16/9, rho = 4/3
(`example_masses`). Take an integer s >= 3, t = 1/s, e = t^5,
g = 1 + e.

**Outer.** Y = (0, R, 0), V = (v, 0, 0), R = S = 8s^4/3, v = 1/s^2.
Then (`example_outer_state`):

* Y.V = 0, so w = 0 exactly.
* B_physical = v^2/2 - K/R = 0 exactly.
* h = (0, 0, -8s^2/3), T = R v^2 = 8/3 = 2K, P = 16 s^4/3.

So A = N = e_y exactly (s = 1).

**Inner.** k = (1, 2, 2)/3, qh = (2, 1, -2)/3, uh = k x qh =
(-2, 2, -1)/3, an orthonormal frame with qh x uh = k
(`example_binary_frame`). Put q = g^2 qh, u = uh/g. Then r = g^2,
|u|^2 = 1/g^2 (circular, unit parameter), s_inner = g k and
eps = -1/(2g^2) (`example_inner_state`). Translate to the centre of
mass frame by rational operations.

**Spin projections.** N = e_y, P = e_x, m = -e_z. So n = 2/3,
l = 1/3, k.m = -2/3, nl = 2/9, n^2 - l^2 = 1/3, 1 - (k.m)^2 = 5/9
(`example_spin_projections`). Take c0 = 2/9. And
|k x A|^2 = 5/9 for every s
(`example_A_equals_N_and_misses_k_by_a_fixed_angle`).

**p.** L = g k + rho h = (g/3, 2g/3, 2g/3 - 32s^2/9). For s >= 3,
|L|^2 <= 16 s^4 (`example_total_spin_is_large`). So
p^2 = rho^2 K/|L|^2 = (64/27)/|L|^2 >= 4/(27 s^4)
(`example_p_squared_from_below`).

**Coupling.** Psi = lambda[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R].
Since alpha + beta = 1, Psi = lambda[alpha(1/d1 - 1/R) + beta(1/d2 - 1/R)].
By J4, |d1 - R| <= beta r and |d2 - R| <= alpha r. So
|1/d - 1/R| <= x/((R - x)R) (`reciprocal_distance_gap`), and

    |Psi| <= 2 lambda nu r/((R - r)R) = 2 gamma r/((R - r)R) <= 3/(8 s^8)

for r <= 2, s >= 3 (`example_coupling_is_tiny`).

**Energy.** E + 1/2 = (g^2 - 1)/(2g^2) + rho B - Psi, and B = 0. The
first term lies in (0, 3e/2]. So 0 < E + 1/2 <= 2 t^5
(`example_energy_excess`). Then |E + 1/2| <= eta p^2 once
27 t <= 2 eta, that is s >= 27/(2 eta)
(`example_energy_excess_is_below_eta_p_squared`). Also E <= -1/4.
The clearance E + 1/2 is of order s^-5, above any fixed multiple of
p^3 (of order s^-6), as in 186 section 7.

**The conditions of 186 section 1 and 187 section 1** (J3), each checked:

| Condition | Value |
|---|---|
| rational masses, first two unequal, sum one | 3/4, 1/4; third 1/3 |
| pair 12 closest, all gaps >= 1 | r = g^2 in (1, 2]; d1, d2 >= R - 2 > 1 |
| E <= -1/4 | E + 1/2 in (0, 2 s^-5] |
| \|E + 1/2\| <= eta p^2 | for s >= 27/(2 eta) |
| T >= mu, \|z\| <= 1/mu | T = \|z\|^2 = 8/3, mu = 1/2 |
| Y.V = 0 (replacing \|w\| >= mu) | exact |
| \|nl\| >= c0, \|n^2 - l^2\| >= c0 | 2/9, 1/3; c0 = 2/9 |
| \|B_physical\| <= eta p^2 | B_physical = 0 |
| height <= S^B | numerators and denominators are polynomials in s of degree at most about 10, and S = 8s^4/3; B = 3 suffices |

`example_meets_the_launch_conditions` collects these. So for each
eta > 0 and each S_0 the family has a member with S > S_0. The claim
of section 1 is not empty.

I read the weak floor at launch as the gap condition (part of J3).
The height row is by hand: g^2 has denominator s^10, and the centre of
mass shift multiplies by fixed mass fractions.

For this example the contradiction says: if J1 holds, no safe future
reaches the window. So the outcome is a strict breach or a
positive-speed departure, as 187 claims. This is the same outcome as
in the polar example of note 100 section 6 and the example of 186
section 7.

## 7. What this does not prove

* J1, the limiting equation of note 100 section 3. It is a hand argument
  there, resting on note 95 (6) and note 89, which I did not read.
* J5: that under NOHIT the positive-sign launches reach the window.
  That is 187 section 5 and note 185, outside this leaf.
* Launches with |nl| -> 0. There l -> 0 is consistent, as 187 says.

## 8. Corrections to the text of 187 section 5

None of substance. Three precision points.

* A = sN holds exactly, with s = T/K - 1. Only s tends to one.
* s -> 1 follows from |B_physical| <= eta p^2 at launch alone, with
  |s - 1| <= 8 eta/mu. The appeal to 186 section 6 for |A| -> 1 is not
  needed here.
* The hypothesis used is |nl| >= c0. The bound on |n^2 - l^2| is used
  only in 187 section 4.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/h774-apsidal-angle-contradiction.chem.py
uv run chemlean --sorries three_bodies/leaves/h774-apsidal-angle-contradiction.chem.py
```

Output: `not finished (37 theorems; resting 2 on sorry, 30 on assumptions)`.
`--sorries` lists one gap, `note_100_alignment_at_the_launch` (J1).
`the_apsidal_family_contradicts_alignment` waits for it. I did not run
ruff or pytest, as the task asked.
