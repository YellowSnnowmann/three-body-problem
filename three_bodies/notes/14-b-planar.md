# 14. Leaf B for planar starts: a tree, and what is left

**The question.** Leaf B of [`the_end_state.totum.py`](../the_end_state.totum.py) is open for every
start with E < 0 and no symmetry. Take the planar ones: all three places and velocities in one
plane, which the motion keeps. 30 of the 195 are planar. Break B for them into claims that are
proved, refuted, assumed, or open, and name the one that is left.
[`b_planar.totum.py`](../b_planar.totum.py) holds the tree and the proofs,
[`b_planar_map.py`](../b_planar_map.py) follows the open starts, and `data/b_planar/` has the rows.

```sh
uv run totum examples/three_bodies/b_planar.totum.py        # about 4 minutes
nice uv run python examples/three_bodies/b_planar_map.py --start 1772 --seconds 3000
```

**Verdict.**

- **B is not closed for any planar start, and nothing here makes it smaller.** The tree has 20
  leaves: 9 proved, 2 refuted, 3 assumed, 5 open, 1 measured. The open ones are one statement in
  five forms (section 7).
- **Planar is not simpler where it counts.** It has 3 degrees of freedom, so the energy level has
  5 dimensions and the section of turns has 4. A KAM torus there has 2 dimensions and fences
  nothing (section 3). The mirror route (B2) cannot be aimed at a planar start.
- **Planar is simpler in two small ways, and worse in one.** Simpler: the pair's spin is one signed
  number (s + S = L, no mutual inclination, so no Kozai exchange); and the margin at a turn is a
  function of four numbers. Worse: a pair that is nearly in a line is one *condition* (s = 0) in the
  plane and three in space, so near hits fill more of the section (section 4).
- **The 17 open starts were followed with exact bounds** for 50 minutes each, on a machine at load
  300 or more. They gave 0 to 598 turns each. One, 1772, looks like a regular secular cycle over 71
  turns. None gives a proof of anything beyond its own time (section 6).
- **The count is 17 open, not 18.** In `data/any_start_longer.csv` the planar starts are 7 *leaves*,
  6 *hit*, 13 *late*, and 4 *waiting*. So 13 are refuted and 17 are open. (Note 12 says 18; its
  count was taken before start 1561 was settled as a hit.)

Tags as in notes 7 to 12: **proved** (by `b_planar.totum.py`, up to what it says it rests on),
**assumed** (a textbook fact, named and not shown), **mine**, **float** (a guess). A source marked
*from memory* was not read in this work.

## 1. The 30 planar starts

Masses are rounded. "Needs" is the sub-claim of `what_staying_needs.csv`. Window is its `leaf`
column. The last column is the answer of the two-hour runs (`any_start_longer.csv`).

| # | masses | shape | needs | window | long run |
| --- | --- | --- | --- | --- | --- |
| 89 | 0.984, 0.009, 0.007 | nested | any pair | none | late |
| 98 | 0.074, 0.055, 0.871 | split | any pair | none | late |
| 192 | 0.034, 0.961, 0.006 | nested | any pair | comparable | late |
| 262 | 0.017, 0.980, 0.003 | nested | any pair | comparable | late |
| 317 | 0.015, 0.015, 0.970 | split | any pair | comparable | late |
| 341 | 0.188, 0.188, 0.623 | nested | one energy | comparable | late |
| 376 | 0.258, 0.524, 0.218 | nested | one energy | far within a swing | late |
| 415 | 0.751, 0.030, 0.220 | split | any pair | comparable | leaves (2448 s) |
| 726 | 0.987, 0.009, 0.004 | nested | any pair | comparable | late |
| 799 | 0.041, 0.149, 0.811 | nested | any pair | comparable | hit (582 s) |
| 816 | 0.025, 0.650, 0.325 | split | any pair | comparable | hit (4430 s) |
| 979 | 0.152, 0.177, 0.671 | nested | any pair | comparable | hit (1163 s) |
| 1098 | 0.021, 0.775, 0.204 | nested | any pair | far within a swing | late |
| 1101 | 0.768, 0.049, 0.183 | nested | any pair | far within a swing | late |
| 1171 | 0.071, 0.860, 0.070 | split | any pair | comparable | leaves (2215 s) |
| 1185 | 0.957, 0.011, 0.033 | nested | any pair | comparable | late |
| 1278 | 0.431, 0.371, 0.199 | split | any pair | comparable | leaves (820 s) |
| 1394 | 0.032, 0.619, 0.349 | split | any pair | comparable | leaves (55436 s) |
| 1484 | 0.004, 0.995, 0.001 | split | any pair | comparable | late |
| 1500 | 0.251, 0.679, 0.070 | split | any pair | comparable | hit (3896 s) |
| 1505 | 0.009, 0.922, 0.069 | nested | three spins | none | late |
| 1561 | 0.017, 0.872, 0.110 | nested | any pair | none | hit (239 s) |
| 1743 | 0.845, 0.021, 0.134 | nested | any pair | comparable | waiting |
| 1772 | 0.785, 0.008, 0.207 | nested | any pair | comparable | waiting |
| 1777 | 0.646, 0.286, 0.068 | split | any pair | comparable | leaves (3704 s) |
| 1783 | 0.002, 0.995, 0.002 | split | any pair | comparable | leaves (1112 s) |
| 1798 | 0.022, 0.011, 0.968 | split | any pair | comparable | hit (1841 s) |
| 1916 | 0.008, 0.756, 0.237 | nested | any pair | none | waiting |
| 1944 | 0.119, 0.867, 0.014 | nested | any pair | none | leaves (1865 s) |
| 1987 | 0.346, 0.447, 0.207 | nested | one energy | none | waiting |

Counts, all proved by reading the tables (`thirty_starts_are_planar_and_none_has_a_symmetry`):

- by need: any pair 26, one energy 3 (341, 376, 1987), three spins 1 (1505);
- by shape: nested 18, split 12;
- by long run: 13 refuted (7 leaves, 6 hit), 17 open (13 late, 4 waiting). Of the 17: any pair
  13, one energy 3, three spins 1; nested 14, split 3 (98, 317, 1484);
- no start has a symmetry (`kept_by`).

`planar` is read from `kam_for_the_195.csv`; the starts are drawn again by
`any_start_map.draw("litmas", n)`, and for all 30 the draw has 2 directions.

## 2. The reduction, written out

Take bodies i, j (the pair) and k (the far body), with n = m_i m_j / (m_i + m_j) and
N = m_k (m_i + m_j) / M. Jacobi vectors in the plane:

    r = x_j - x_i,    R = x_k - (m_i x_i + m_j x_j) / (m_i + m_j),    p = n r',    P = N R'.

The centre of mass is at rest and is left out. The distances of the far body to the two are
|R + (m_j / (m_i + m_j)) r| and |R - (m_i / (m_i + m_j)) r|, so

    H = |p|^2 / 2n + |P|^2 / 2N - G m_i m_j / r - G m_k m_i / |R + m_j r / (m_i + m_j)|
                                                 - G m_k m_j / |R - m_i r / (m_i + m_j)|.

That is 8 numbers. The spin is L = r x p + R x P = s + S, with s the spin of the pair and S that
of the far body, each a signed number in the plane. A turn of the plane moves all four vectors
together and keeps H and L.

| step | dimension left | why |
| --- | --- | --- |
| places and velocities of 3 bodies | 12 | 3 bodies, 2 directions, 2 numbers each |
| leave out the centre | 8 | its place and speed: 4 |
| fix L (not 0), divide out the turn | 6 | Marsden and Weinstein (**assumed**; read in part, note 19): minus the group (1), minus its stabiliser (1) |
| fix E | 5 | the level |
| R . P = 0, the turn of the far body | 4 | the section |

So **3 degrees of freedom**, and the return map F lives on a 4-dimensional section.
`the_reduced_section_has_four_dimensions` checks the count for the plane (12, 8, 6, 5, 4), for
space (18, 12, 8, 7, 6, so 4 degrees of freedom), and for a mirror start (2 degrees).

**Coordinates on the section.** At a turn there are six numbers that a turn of the plane leaves
alone: R, the angle theta from r to R, the length r, p_r, p_t = s / r, and P_t = S / (N R). E and L
cut it to four. Take (E_pair, s, psi, theta) with psi the eccentric anomaly of the pair. Then S =
L - s, and R follows from the energy, as the one solution of

    f(R) = S^2 / (2 N R^2) + V(R, r, theta) = E - E_pair,    V the pull of the far body.

**f'(R) = -N R''** (`a_turn_is_crossed_the_same_way_by_every_motion`, from N R'' = S^2 / (N R^3) -
V_R). At a turn R is largest, so R'' < 0 and f' > 0. So R is single-valued and the section is
crossed the same way by every motion: it is a chart, and F is a well-defined return map.

**The margin at a turn** (`at_a_turn_the_margin_is_the_pull_less_the_swing`). In the plane
(R x P)^2 = R^2 P^2 - (R . P)^2, so at R . P = 0 the far body's motion is S^2 / (2 N R^2), and

    E_pair - E = U - S^2 / (2 N R^2),    U the pull of the far body on the two.

The margin u = (E_pair - E) / W of `the_end_state` is a function of (r, theta, R) and S = L - s. The
same identity holds in space with the length of S.

F is smooth, symplectic, and keeps volume (Poincare, Cartan: **assumed**, *from memory*).

## 3. What an invariant set has to be: a count

This is P2 of the tree in section 7: what a set J that F carries must be like.

- **Whole motions.** J with an inside is never carried strictly into itself: F keeps volume. So no
  funnel and no box (`no_wall_is_crossed_one_way_only`, called by
  `an_invariant_set_with_an_inside_is_made_of_whole_motions`). **Proved elsewhere.**
- **Which sets divide.** The section has 4 dimensions. A closed invariant set that divides it has
  3. A KAM torus has 2: with k degrees of freedom the section has 2k - 2 and the torus k - 1, a
  hole of 1 only for k = 2 (`a_torus_fences_only_in_two_degrees`: the count is proved). A closed
  set of dimension at most n - 2 divides no connected n-dimensional manifold (Hurewicz and Wallman,
  *Dimension Theory*, Ch. IV, theorem IV 4, read in part: **assumed**; note 19, 1.2, says what it does not give). So with 3 degrees
  of freedom the complement of the tori is connected, as note 9 said for the 195 (Cheng and Xue
  say the same; see `three-body-kam-195`, note 9, section 1). A torus is no wall.
- **What does divide.** A 3-dimensional invariant hypersurface: a level set of a kept number besides
  E and L, or the edge of an invariant set with an inside. No such number is known for any start.
  Bruns (1887, **assumed**, *from memory*) says the only algebraic kept numbers of three bodies are
  the classical ten. That does not rule out a non-algebraic J: it is not a refutation.
- **Orbit closure.** The closure of the F-orbit of x0 is invariant. "It is bounded, with the two
  floors" is B itself. This is the same statement and not a step.
- **Arnold diffusion.** For 3 or more degrees, orbits between tori may drift. Whether the
  planar three-body problem does is neither proved nor refuted here.

So **(P2.4) a bounded invariant set that holds the start is open**, and a torus can never be it,
unless the start lies exactly on the torus (note 9).

## 4. The planar increments, and the hit between turns

What one trip does, exactly. Hamilton's equations in Jacobi coordinates give (**assumed**, a
textbook step): H = E_pair + E_out + Phi, with Phi the coupling, depending on r, R, and theta.
Then Delta E_pair = -(integral of Phi_r . r') over the trip, and the torque on the pair is
s' = Phi_theta, S' = -Phi_theta.

- **One scalar torque, no inclination** (P3.1, proved: `the_pair_and_the_far_body_swap_one_spin`,
  `two_spins_in_the_plane_meet_at_two_angles`). In space, |L|^2 = s^2 + S^2 + 2 s S cos(i) with a
  mutual inclination i that changes. In the plane cos(i) is +1 or -1. The exchange of inclination and
  eccentricity (Kozai, Lidov) has no angle to use. Eccentricity still moves: the planar secular
  problem is a 1-degree system (**assumed**, *from memory*), and the runs show it (start 1772,
  section 6).
- **The margin at a trip's end** (P3.3, open): u(n+1) >= u(n) on J. The planar form gives it no help:
  Delta E_pair is an integral of Phi over the whole trip.
- **No hit between turns.** An osculating pair with spin s has r_p (1 + e) n k = s^2, with k =
  G m_i m_j and 0 <= e <= 1. So s^2 / (2 n k) <= r_p <= s^2 / (n k), and s^2 >= 2 n k d keeps it
  d apart (P3.4, proved: `a_pair_with_spin_comes_no_nearer_than`,
  `a_spin_above_a_floor_keeps_the_pair_apart`). This is for the pair alone, as the third moves it
  (that is leaf C3 of `leaves_a_and_c`). **P3.5 (open): the floor s^2 - 2 n k d >= 0 on every trip.**
- **Planar is worse for hits** (P3.6, proved: `a_thin_pair_spin_is_a_fatter_slab_in_the_plane`).
  In the plane s = 0 is one equation and divides the section, and s changes sign only through it.
  In space s = 0 is three. So the states with |s| < h fill a slab of width h round a wall, against
  a ball of radius h: h^1 against h^3. For h = 1/100 that is 10^4 times more. It also means that a
  planar pair that is held away from s = 0 keeps the sign of s, so it keeps its sense of rotation
  for ever. Orbit flips (a pair that turns round) happen through e = 1; Li, Naoz, Kocsis and Loeb,
  ApJ 785 (2014) 116, found them in near-coplanar triples (abstract and introduction read, note 19).

**P4.1 closes the induction** for two numbers (proved: `a_margin_and_a_spin_that_no_trip_lowers_hold_at_every_turn`,
by `repeats`): u >= e and s^2 - 2 n k d >= 0 at the start, and no trip lowering either, give both
at every turn. The `each` lines are P3.3 and P3.5. They are the whole content.

## 5. The B2 pipeline on a planar start: what it needs, and why it does not fence

`kam_b2_taylor.py` (read only, branch `three-body-kam-taylor`) bounds the return map P of the
mirror family over complex discs round a curve, with Taylor models in 2 numbers, and the cited
theorem of Moser turns "P twists an almost closed curve" into a true closed curve. The curve is a
wall, so the start inside it stays. For a planar start:

1. **A system in 3 degrees, with no roots.** The B2 file has one ODE pair with
   q = (1/4 + y^2)^(-3/2). Here: r, R, theta, p_r, P_R, s, and the four inverse distances as numbers
   of their own (as note 12, point 1), 8 or 9 numbers, not 4.
2. **Taylor models in 4 numbers**, not 2: the monomials of degree d are C(d+4, 4) against
   C(d+2, 2), 1001 against 66 at d = 10 (15 times), 1820 against 91 at d = 12 (20 times). A product
   table grows as the square of that.
3. **A KAM theorem for a 2-torus of a symplectic map of 4 dimensions** with a bound that can be
   checked (an a posteriori theorem, as in de la Llave, Gonzalez, Jorba, Villanueva, Nonlinearity
   18 (2005), or Haro, Canadell, Figueras, Luque, Mondelo, *The parameterization method*, 2016; both
   **from memory**, not read). It needs a Diophantine pair of frequencies, chosen by hand, a
   parametrisation of the torus by two angles, and bounds on its error, on the twist, and on the
   Diophantine constants. The curve of B2 is one angle.
4. **A start on the torus.** For B2 the start lies *inside* the curve, and that is a finite test.
   Here the torus has no inside (section 3). The start has to be *on* it, and that is the infinite
   list of Diophantine conditions of note 9. A fraction with 3 digits is not known to satisfy it,
   and no finite proof of it is known.

**So the pipeline can at most prove that a torus exists in a box**, as note 12 does for closed
motions: a staying family with no inside. It cannot give leaf A for an exact start. For an
exact start near a torus it can give a time, which may be large, and never for ever (Nekhoroshev
type bounds; Niederman 1996 for the planetary problem, **from memory**, not read).
**Refuted** as a route to B (P5.2): "a planar KAM torus fences the start". **Open** (P5.1):
whether the 3-degree pipeline runs at all. Nothing of it was built here.

Which starts it would be about: 18 of the 30 planar starts are nested (14 open), and 376 is the one
that note 9 names as the best candidate (Hill holds its pair, and q is at most 0.150, note 9).

## 6. The 17 open starts, followed with exact bounds

`b_planar_map.py` is `what_could_be_kept_map.py` with more columns. A turn is placed as there: the
bounds on u, v, R, r hold for every turn in a window. The columns theta, psi, e_in, s / L are
**floats**, taken at the interpolated moment where R R' = 0, and they guess. Each run had 3000 s of
clock, at a load of 300 on 95 cores, with `nice`. "Time" is the time of the motion that the run
reached. **Kind** is the pair and the far body of the commonest turn, as pair/far.

| # | turns | time | kind, share | u, least to most | v, middles | least R / r |
| --- | --- | --- | --- | --- | --- | --- |
| 89 | 26 | 1272 | 02/1 77% | 0.0334 to 0.0941 | -0.79 to -0.71 | 10.9 |
| 98 | 0 | 32 | - | - | - | - |
| 192 | 28 | 872 | 12/0 96% | 0.4428 to 0.4461 | 0.27 to 0.63 | 7.3 |
| 262 | 598 | 5638 | 01/2 68% | 0.0631 to 0.0648 | -0.71 to -0.69 | 1.7 |
| 317 | 40 | 187 | 02/1 65% | 0.1761 to 0.2712 | -0.77 to -0.66 | 2.1 |
| 341 | 3 | 157 | 02/1 100% | 0.0720 to 0.1125 | -0.24 to -0.12 | 10.1 |
| 376 | 16 | 133 | 01/2 100% | 0.0647 to 0.0661 | -0.51 to -0.51 | 12.6 |
| 726 | 2 | 346 | 01/2 100% | 0.0094 to 0.0094 | -0.96 to -0.96 | 35.3 |
| 1098 | 17 | 222 | 02/1 100% | 0.4850 to 0.4861 | -0.58 to -0.47 | 35.5 |
| 1101 | 4 | 96 | 02/1 100% | 0.0047 to 0.0047 | -0.86 to -0.86 | 63.0 |
| 1185 | 92 | 1016 | 02/1 53% | 0.0451 to 0.0706 | -0.87 to -0.82 | 3.1 |
| 1484 | 86 | 415 | 01/2 50% | 0.0374 to 0.2249 | -0.97 to -0.86 | 1.0 |
| 1505 | 19 | 182 | 01/2 100% | 0.4100 to 0.4228 | 0.61 to 0.67 | 10.0 |
| 1743 | 14 | 1060 | 01/2 100% | 0.1963 to 0.1964 | -0.85 to -0.79 | 24.0 |
| 1772 | 71 | 3803 | 01/2 100% | 0.6136 to 0.6164 | 0.45 to 1.20 | 13.2 |
| 1916 | 10 | 58 | 12/0 100% | 0.0039 to 0.0040 | -0.74 to -0.74 | 8.4 |
| 1987 | 13 | 782 | 01/2 100% | 0.0302 to 0.0309 | -0.79 to -0.79 | 30.4 |

u is an exact bound over the turns of the kind. v = s^2 / s*^2 - 1; v > 0 at a turn means the pair
has spin to spare, which gives u > 0 there (`spin_to_spare_is_energy_to_spare`). The program prints
the same with `rough v`: the median second difference of v over its range, which is 0 for a smooth
curve of the turn number and near 1/2 if the numbers are shuffled. It is a float-free guess about
the shape, and nothing more.

**Readings (all guesses, from 2 to 598 turns).**

- **Smooth-looking, and the best behaved: 1772.** 71 turns of the pair (0, 1) with body 2 far
  (R / r at least 13). u stays in 0.6136 to 0.6164 (bound widths are 7e-4 each), the far body does
  not change, and v rises from 0.81 to 1.19 by turn 24 and falls to 0.48 by turn 68, smoothly, as e_in goes
  0.55, 0.40, 0.66. The pair's spin is 1.3 % of L. The phases theta and psi look quasi-random. So (u, v)
  lie on a curve while the angles scatter: that is what a 2-torus of the section looks like in
  this projection, and also what a planar secular cycle looks like. It is **not** a proof, and
  `v` is still falling at the end (0.58, 0.53, 0.48 over the last turns).
- **Also smooth, short: 1098, 1743, 192, 376, 1916.** 17, 14, 28, 16, 10 turns. Too few to say.
  1098 and 192 are 100 % and 96 % of one kind, with v changing smoothly.
- **Smooth in v with u almost fixed over 598 turns: 262.** u 0.063 to 0.065 and v -0.71 to -0.69
  on the commonest kind (68 %). The others are turns of the pair (0, 2) with the heavy body 1 "far"
  at R / r about 1.2: conjunctions of the two light bodies, where u is about 1.1. Least R / r is
  1.7, so most of these are not trips of a far body at all.
- **Rough-looking: 89 (v rough 0.34), 1987 (0.43, 13 turns), and between: 1505, 317.**
- **Mixed kinds: 1185, 1484, 317, 262, 89.** Far bodies swap between turns, so F is not one map.
- **0 to 4 turns: 98, 726, 341, 1101.** The pair swings too fast for the steps in 50 minutes.
- **Nothing was reached beyond the size S1.** Every turn beyond S1 has R >= 16 rho0 (note 8). R / r
  is at most 63 here, and S1 itself was not tested against R. So these are turns of the section,
  and not yet turns that leaf B asks about.
- **Lower-dimensional set?** Only 1772 (and perhaps 262) has enough turns to look. Its (u, v)
  fall on a curve. With 4 numbers on the section, a 2-torus would make every pair of them lie
  on a curve or a band. I did not fit it. Floats only, so no start is said to lie on one.

## 7. The tree, the core, and the merge

```text
B for a planar start (30 of the 195: 13 refuted by long runs, 17 open, no symmetry)
|- P0.1 STAY and NOHIT for the 13 that long runs settled                    refuted
|- P1  the turn map F on the reduced section
|  |- P1.1  4 dimensions from 12 numbers; 3 degrees of freedom              proved
|  |- P1.2  f'(R) = -N R'' > 0 at a turn: the section is a chart            proved
|  |- P1.3  E_pair - E = U - S^2 / (2 N R^2) at a turn                      proved
|  `- P1.4  F smooth, symplectic, volume kept                               assumed
|- P2  what an invariant set has to be
|  |- P2.1  whole motions: no funnel, no box                                proved (elsewhere)
|  |- P2.2  a torus is 2-dimensional in 4: no wall (count)                  proved
|  |        a set of dimension <= n - 2 divides nothing                     assumed (Hurewicz-Wallman)
|  |- P2.3  no other algebraic kept number                                  assumed (Bruns)
|  `- P2.4  a bounded invariant set that holds the start                    OPEN
|- P3  the planar increments of one trip
|  |- P3.1  s + S = L: one torque, no inclination                           proved
|  |- P3.2  Delta E_pair is an integral of the coupling                     assumed
|  |- P3.3  u never falls from trip to trip, on J                           OPEN  <- the core
|  |- P3.4  s^2 >= 2 n k d keeps an osculating pair d apart                 proved
|  |- P3.5  that floor holds on every trip                                  OPEN
|  `- P3.6  near hits: a slab round s = 0, h against h^3                    proved
|- P4  the closure
|  |- P4.1  both floors on every trip give margin and no hit at each turn   proved (`repeats`)
|  `- P4.2  an invariant J with both floors, holding the start              OPEN
|- P5  KAM on a planar start
|  |- P5.1  a 3-degree Taylor-model pipeline (section 5)                    OPEN
|  `- P5.2  a torus fences the start                                        refuted
`- P6  the 17 open starts, followed with exact bounds                       measured
```

**The core that remains.** P3.3 with P3.5, on an invariant set J that holds the start (P2.4,
P4.2). It is leaf B of `the_end_state` for a start in the plane, and it is the same statement as
for all the others: the plane changes the count (3 degrees, 4 dimensions, no wall from a torus),
the pair's spin (one scalar), and the hit (a wall at s = 0), and none of these gives J.

**The same statements as in the other cases**, so the trees can be joined:

| planar leaf | same as |
| --- | --- |
| P1.3 the margin identity | C1 of `leaves_a_and_c`, for every case; the identity holds in space too |
| P2.1, P2.3 | the same in every case |
| P2.2 | the same count with k = 3 (plane) or 4 (space) or 2 (mirror) |
| P3.3, any one of the 26 "any pair" starts | "one energy, of any pair": u never falls, also across a change of the far body |
| P3.3, 341, 376, 1987 | "one energy": the far body is one fixed body |
| P3.5, P3.4 | C3 of `leaves_a_and_c`, no hit between turns; with a scalar s |
| 1505 (three spins) | each pair keeps its spin above the bound by a fixed amount: P3.5 per pair |
| P4.1 | `a_number_that_no_trip_lowers_holds_at_every_turn`, with two numbers |
| P5 | the nested case of note 9: 18 of the 30 planar starts are nested (14 open) |
| "comparable" (20 starts) and "none" (7) | the same B with no window of the far body |

## 8. What was not done

- No planar start is shown to stay, and no step towards it is proved beyond the tree.
- The 3-degree KAM pipeline was only listed. Nothing was run on a planar start.
- The runs are short in turns (0 to 598), at a heavy load, and none was checked against S1. The
  guesses about regularity use floats and at most 71 turns of one kind (598 for 262).
- Three sources (Hurewicz and Wallman, Bruns, Li et al.) and the theorems of de la Llave et al.
  and of Niederman are named *from memory*. Check before use.
- One more `sorry` sits in `leaf_p3_the_margin_and_the_spin_floor_hold_on_every_trip`, which
  names the core. `uv run totum --sorries examples/three_bodies/b_planar.totum.py` lists it.
