# h11-diameter-from-spin. Bounded speeds, bounded nearest gap, diameter at least c/p

Leaf of H1 in [LEAF_B.md](../../LEAF_B.md). It is the first half of the first
paragraph of [note 184](../notes/184-b-polar-band.md), section 1.
Status: **proved**, with the joins J1 and J3 below. The scalar steps, the
vector norm bounds J2, the gap triangle inequality and, since 2026-12-17, the
Jacobi forms of J1 are in [the totum file](h11-diameter-from-spin.totum.py).
J3 now calls the intermediate value theorem, J5 of
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.totum.py),
a named textbook sorry already in the tree. So `uv run totum --sorries` lists
that one step and nothing of this program.

## Read, quoted, joined by reading

* Read: note 184 section 1 (the claim). Read: notes 95 (units, p, E, L,
  weak floor) and 52 (variables q,u,Y,V,s,h). Note 101 was not used.
  Note 89 was not used.
* No paper is used. It is an elementary hand estimate.
* J1 (checked since 2026-12-17, section 1 here): E and L of note 95 are
  the total energy and spin divided by the reduced mass mu12, with weights
  1, m3/m2, m3/m1. Read: the units of note 95, the centre-of-mass frame, and
  that the plain names are the sizes (program docstring, J1).
* J2 (checked with vectors: `inner_spin_is_bounded_by_the_norms`,
  `outer_spin_is_bounded_by_the_norms`, `pair_centre_lies_inside_the_diameter`,
  `a_bounded_square_gives_a_bounded_length`): |s| <= r|u|, |h| <= R|V|, and
  r, R <= D.
* J3 (triangle inequality checked with vectors,
  `gaps_obey_the_triangle_inequality`; the interval-crossing is the
  intermediate value theorem, a named textbook sorry): the three gaps are
  continuous and obey the triangle inequality. Read: the gaps are continuous
  in time, so D = min(g13, g23) - g12 is continuous, and a zero of D is a tie
  of the two nearest gaps (section 5).
* The totum file checks the scalar chain, the cross-product norm bounds, the
  pair-centre convexity, the gap triangle inequality and the J1 algebra. The
  interval-crossing half of J3 rests on the intermediate value theorem.
  A float run is not used anywhere.

## Statement

Masses m1 != m2, m3 positive (unequal is not used; it is not needed here).
Notation of note 95: alpha = m1/(m1+m2), beta = 1-alpha, nu = alpha beta,
gamma = m3/(m1+m2), K = 1+gamma, lambda = gamma/nu, rho = lambda/K.
Let W = 1 + lambda. Take a solution on a time interval (the safe prefix)
with every gap at least 1 and

    pair 12 closest at t = 0,    |E + 1/2| <= 1/6,    p = rho sqrt(K)/|L|.

(The hypothesis |E+1/2| <= eta p^2 gives |E+1/2| <= 1/6 when
eta p0^2 <= 1/6, and that is all that is used. So p0 depends on eta.)
Put C1 = sqrt(2W), c = rho sqrt(K) / sqrt(2W(1+rho)), C = 3W. Then, if
p < p0 with p0 = min(sqrt(1/(6 eta)), c/(2C)), at every point of the prefix:

1. kinetic energy T = |u|^2/2 + rho |V|^2/2 <= W, so |u| <= C1 and
   |V| <= C1/sqrt(rho);
2. the nearest gap m satisfies 1 <= m <= 3W;
3. the diameter D (largest gap) satisfies D >= c/p;
4. pair 12 is the unique nearest pair for the whole prefix, so
   r = |q| <= 3W and |s| <= 3W C1.

The constants depend only on the masses. The statement as given in the task
is right. The one correction is that "|s| bounded" is item 4 and needs a
short extra step (the nearest pair cannot change); it is not just speeds.

## 1. J1. Energy and spin in the notes' variables

Total kinetic energy over mu12 is |u|^2/2 + (mu3/mu12)|V|^2/2, where
mu3 = m3(m1+m2)/M and mu12 = m1 m2/(m1+m2). Then
mu3/mu12 = m3 (m1+m2)^2/(M m1 m2) = gamma/(nu K) = rho. Likewise the
total spin over mu12 is q x u + rho Y x V = s + rho h, with the same rho.

Potential over mu12 (units G(m1+m2) = d = 1): -sum m_i m_j/(m1 m2 r_ij),
that is -1/r12 - (m3/m2)/r13 - (m3/m1)/r23. Check against note 95:
E = eps + rho B - Psi, with eps = |u|^2/2 - 1/r, B = |V|^2/2 - K/R and
Psi = lambda[alpha/r13 + beta/r23 - 1/R] where r13 = |Y+beta q|,
r23 = |Y - alpha q|. The 1/R terms cancel since rho K = lambda. So

    E = T - 1/r12 - lambda alpha / r13 - lambda beta / r23,

and lambda alpha = m3/m2, lambda beta = m3/m1 (use lambda = m3(m1+m2)/(m1 m2)).
Weights w12 = 1, w13 = lambda alpha, w23 = lambda beta have sum W.
This is a conserved quantity; L is conserved too. (Both are read in note 95;
the algebra above checks they agree with the physical ones.)

Checked since 2026-12-17, for every masses and every positions and velocities
(no case of the masses is needed): `the_jacobi_vectors_give_the_other_two_gaps`
(Y + beta q = x3 - x1, Y - alpha q = x3 - x2, Y = alpha (x3 - x1) + beta (x3 - x2)),
`the_kinetic_energy_and_the_spin_over_mu12_are_the_jacobi_forms` (the two splits,
with the centre-of-mass terms written out, so they hold in any frame) and
`the_energy_over_mu12_is_the_note_95_form` (E/mu12 = T - U = eps + rho B - Psi, and
the weights). Read: the units (G(m1+m2) = d = 1, energy and spin unit mu12), the
centre-of-mass frame (x_c = v_c = 0) and the names of the sizes.

## 2. Speeds (item 1)

Each gap is at least 1, so with x_ij = 1/r_ij we have 0 < x_ij <= 1 and

    T = E + sum w_ij x_ij <= (-1/2 + 1/6) + W <= W.

So |u|^2 + rho|V|^2 <= 2W. Totum: `speeds_are_bounded_by_the_total_weight`
(it shows T <= W from E <= 0 and x <= 1). This is the explicit inequality
the note left out: K.E. <= |E| + sum 1/gap, here with the weights.

## 3. Nearest gap (item 2)

Let m be the least gap and xm = 1/m, so every x_ij <= xm. Since T >= 0 and
E <= -1/3:

    1/3 <= -E <= -E + T = sum w_ij x_ij <= W xm,

so m <= 3W. The lower bound m >= 1 is the floor. Totum:
`nearest_gap_is_bounded`. This is the "inner binding energy of the nearest
pair is bounded below" in the task, in its simplest form: no pair needs
to be identified.

## 4. Diameter (item 3)

Let D be the largest gap. Each body is within D of each other, and the
pair centre alpha x1 + beta x2 lies on the segment [x1,x2], so by convexity
of distance |Y| = |x3 - centre| <= max(r13, r23) <= D. Also r <= D.
(J2.) Hence

    |L| <= |s| + rho|h| <= r|u| + rho R|V| <= D(|u| + rho|V|).

By Cauchy-Schwarz, (a + rho b)^2 <= (1+rho)(a^2 + rho b^2)
(difference is rho (a-b)^2 >= 0; totum `cauchy_step_for_the_spin_sum`),
so (|u| + rho|V|)^2 <= 2W(1+rho). With |L| = rho sqrt(K)/p:

    D >= rho sqrt(K) / (p sqrt(2W(1+rho))) = c/p.

Totum: `diameter_is_at_least_spin_over_speed` shows the squared form
2W(1+rho) D^2 p^2 >= rho^2 K from the same givens. The two cross-product
bounds |s| <= r|u| and |h| <= R|V|, and the pair-centre convexity
|Y| <= max(r13, r23), are checked with vectors by
`inner_spin_is_bounded_by_the_norms`,
`outer_spin_is_bounded_by_the_norms`,
`pair_centre_lies_inside_the_diameter`, and
`a_bounded_square_gives_a_bounded_length`.

## 5. The nearest pair is fixed (item 4)

At any time, if two gaps tie for least with common value m, the third gap
is at most 2m by the triangle inequality (J3), so D <= 2m <= 6W
(totum `two_small_gaps_cap_the_diameter`; the triangle inequality itself is
checked with vectors by `gaps_obey_the_triangle_inequality`). But D >= c/p > 6W
when p < c/(6W). Hence the nearest pair is unique at every time. The gaps are
continuous, so the set of times where pair 12 is the unique nearest is
open, and so is the set where another pair is. These two sets partition
the (connected) prefix, and pair 12 is in the first at t = 0. So pair 12
stays the unique nearest pair, r12 = m <= 3W, and |s| <= r|u| <= 3W C1.
(The task says "pair 12 closest" at the start; at the start this is also
unique by the same tie argument.)

The continuity and the open-set partition are the remaining part of J3. In
the program it is the intermediate value theorem (J5 of the validated-tracking
leaf, a named textbook sorry): D = min(g13, g23) - g12 is continuous, positive
at t = 0, and negative at any time t1 where another pair is the unique nearest.
So D has a zero s in (0, t1), and at s two gaps tie for least. `hits` shows a
first zero of a level that rises at a fixed positive rate, which is the
opposite direction: no totum rule says that a continuous gap difference which
is nonzero at one time stays nonzero on the connected prefix.

With p0 as stated, c/(2C) = c/(6W) gives the condition used in this section.

## What is and is not shown

* Shown by hand and by totum scalar and vector steps: items 1 to 4,
  including the cross-product norm bounds and the pair-centre convexity (J2)
  and the gap triangle inequality (J3).
* Remaining named sorry: none in the totum file. The interval-crossing part
  of J3 rests on the intermediate value theorem (J5 of the validated-tracking
  leaf). J1 is checked; its units, frame and names are read. Item 4 is also
  `the_pair_size_and_its_spin_are_bounded`: r <= 3W and |s|^2 <= 18 W^3, so
  r, |s| <= C0 = 3W sqrt(2W). Leaf h311 uses this as its J4.
* Not claimed: that pair 12 is the closest *after* the prefix leaves the
  floor, that R p^2 is large, or any dynamics. Those belong to later
  leaves of H1 and H3. The constants are effective in the masses.
* Equal inner masses are not excluded by this lemma.
