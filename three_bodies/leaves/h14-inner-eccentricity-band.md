# h14. The inner binary is near circular in the band

Lemma `h14-inner-eccentricity-band`. It serves H1 of the
[proof tree](../../LEAF_B.md) and is the second numerical join of
[note 184](../notes/184-b-polar-band.md), section 1.
Checks: [h14-inner-eccentricity-band.totum.py](h14-inner-eccentricity-band.totum.py).

**Status: proved, conditional on one join made by reading
(J1 below).** The totum file checks the arithmetic. It proves
no dynamics beyond the rate bound of J4. Since 2026-12-17 J2 is
checked (the energy form is leaf h11's Jacobi forms, the two
bounds are checked here), J4 is checked (from leaf h311's tide
gradient and leaf h15's rate and duration steps), and J1 calls
leaf h311's J1, the same lemma, named once there.

## Joins by reading, and sources

Sources, with what I did with each:

* [Note 89](../notes/89-b-binary-clock.md). **Read in full.** I checked
  the algebra of section 1 and section 5 (the contrapositive of its
  inequality (3), the factor 157 times 16). I did **not** rederive the
  estimates of its sections 2 to 4. Nothing here rests on a paper.
* [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2. **Read.**
  Source of the definitions of E, Psi, B, b, L and of the
  statement (4), a(1-|b|) >= 1 - O(P^-3).
* [Note 183](../notes/183-b-polar-torque.md) section 1 and
  [note 184](../notes/184-b-polar-band.md) section 1,
  [note 185](../notes/185-b-shrinking-band.md) lines 55 to 70. **Read.**
* No outside source is used.

Joins that no program checks:

* **J1.** Note 89 (3) is true as stated, with its hypothesis (1)
  holding at D = R/(2a). I use only its contrapositive. Leaf h311
  reads the same lemma in the same form; since 2026-12-17 this J1
  calls h311's J1, a named sorry there.
* **J2.** The definitions of note 95 section 1 are the ones in which
  note 183 writes E = -1/(2I^2) + rho B - Psi. In particular E is the
  total energy in the units of note 95 and the closest-gap bound
  r <= (1+Lambda)/(-E) of note 95 section 2 holds. I rederive from
  these definitions every bound used below (section 3), but I take the
  definitions themselves from the note. Checked since 2026-12-17:
  E = eps + rho B - Psi is leaf h11's `jacobi_energy_and_spin_are_the_notes`
  (for every masses), and r (-E) <= 1 + Lambda and |u|^2/2 <= 1 + Lambda
  are `the_nearest_gap_is_at_most_the_weight_over_minus_e` and
  `the_inner_speed_is_bounded_by_the_weight`. Read: the names, and h11's
  readings (units, centre-of-mass frame).
* **J4.** Every point of the traverse has a safe window of 20 physical
  time units on one side inside the safe prefix. It follows from
  |dx/dt| = O(p^7) (note 184 section 1: the outer perturbation is
  O(p^8) and the speed O(p)) and from a traverse of length at least
  d/p^7 >> 40. The rate bound is read, not derived here. Its O(p^7) constant is
  that of a compact band and may depend on d, so J4 holds only for p
  small depending on d. That is why the lemma takes the window as a
  hypothesis. The constant 15 does not use the rate.
  Checked since 2026-12-17 (`j4_a_window_on_one_side_of_every_point`).
  x = -rho B/p^2 has rate -V.grad Psi/p^2, so |dx/dt| <= |V| G/p^2
  with G = |grad Psi|. Leaf h311 checks |grad F| <= (1803/18) alpha beta
  r^2/R^4 for r <= R/2, so G R^4 <= c = (1803/18) gamma S_0^2. Leaf h15
  checks G <= 256 c p^8 (R >= 1/(4p^2)), |dx/dt|^2 <= 8K (256 c)^2 p^14
  (|V|^2 <= 8 K p^2) and, by `lasts`, a traverse time of at least
  5d/cap, cap = sqrt(8K) 256 c p^7. Here 8 cap <= d once
  2048 sqrt(8K) c p^3 <= kappa1 (masses only) and kappa1 p^4 <= d, so the
  traverse lasts at least 40, and each of its points has 20 units on
  one side, 7 a^(3/2) <= 20 as a <= 2. Read: the names, the bounds of
  section 3 on the traverse (B < 0 there), and the rate of x (program
  docstring, J4 (a) to (e)). The rate constant depends only on the
  masses, and J4 needs only the masses-only bound on p above, beside
  the lemma's own kappa1 p^4 <= d.

## 1. Answers to the questions asked

**Is note 89 eq. (3) an equation for |b|?** No. It is neither an
equation for |b| nor a statement about the centre of the forced circle
of note 95. It is a **sufficient condition for a hit** within time 7:

    1 - sqrt(1-|s0|^2) + 157 lambda < d     =>     a gap below d by time 7.

In the axis units of note 89 (inner a = 1, rho = 1) the left term is
1 - e0 with e0 = |b|, the inner eccentricity, so (3) says the
pericentre plus 157 lambda is below the floor. Its **contrapositive**
is the usable statement: on a safe window

    pericentre >= floor - 157 lambda.

This bounds |b| from **above** only. It gives nothing from below
(e = 0 is allowed), and nothing about a forced circle. The note 184
wording "equation (3) gives |b| <= C d p^2" is correct in substance
but names an inequality, and the step from it to |b| needs the
unit change and the energy identity written out in section 4.
Note 95 (4) and note 89 section 5 already state the contrapositive in
physical units; I use the latter, rederived in section 4.

**Does C hide a factor 1/d?** Not if the energy clearance is at most
d: then C = 15. If the clearance is only |E+1/2| <= eta p^2 with eta
fixed, the same proof gives C = 13 + 2 eta/d, which does hide 1/d
(section 6). So eta must be taken at most d. This is automatic in the
contradiction sequence of 184 section 1, where E+1/2 = o(p^2).

**Physical and scaled energy.** Physical means the osculating inner
energy eps = |u|^2/2 - 1/r = -1/(2a) in the units of note 95
(inner gravitational parameter one, gap floor one). Scaled means the
quantities divided by p^2:

    x = -rho B / p^2,      Delta = (E+1/2) / p^2,      sigma = eps + 1/2.

The identity E = eps + rho B - Psi gives, exactly,

    sigma = (x + Delta) p^2 + Psi.                                      (1)

## 2. Statement

Fix the masses (hence alpha, beta, gamma, nu, K, Lambda = gamma/nu,
rho = Lambda/K, c = max(m1,m2)/(m1+m2)). Notation of note 95.
Let S_0 = 3(1+Lambda), S = S_0 sqrt(2(1+Lambda)) and

    kappa1 = gamma (1024 S_0^2 + 1286144).

**Lemma.** There is p1 > 0 depending only on the masses, and
d1 = 1/60, such that the following holds. Let 0 < d <= d1,
0 < p <= p1 and kappa1 p^4 <= d. Take a point of a safe prefix
(pair 12 closest, all gaps >= 1) with

    d <= x <= 6d,       |Delta| <= d,                                   (H)

and with a safe window of 20 physical time units on one side
inside the prefix (J4). Then

    (a) |eps + 1/2| = |sigma| <= 8 d p^2,                               (2)
    (b) the tide satisfies |Psi| <= (kappa1/2) p^6 <= d p^2 / 2,
    (c) |b| <= 15 d p^2.                                                (3)

The constant 15 depends on nothing: not on d, not on p, not on the
masses. The conditions on p are p <= p1 and p^4 <= d/kappa1, the latter
a statement about p **relative to d** and the only place d meets p.

The conditions 6d < b0 and 12d < rho K of 184 section 1 are not used.

## 3. A priori bounds from the energy

All of this uses only the definitions (J2) and the hypotheses.

**Energy.** E = -1/2 + Delta p^2 and |Delta| <= d <= 1/60, so
-E >= 1/2 - 1/60 >= 1/3 and E < 0.

**Closest gap.** The total energy is at least minus the sum of the
three pair potentials, which is at most (1+Lambda)/r_min
(here Sum m_i m_j / (m1 m2) = 1 + gamma/nu). So with pair 12 closest

    r <= (1+Lambda)/(-E) <= 3 (1+Lambda) = S_0.

**Inner speed and spin.** The kinetic part is at least |u|^2/2, and the
potential part is at most 1+Lambda since gaps are at least one. So
|u|^2/2 <= E + 1 + Lambda < 1 + Lambda and

    |s| <= r |u| <= S.

**Outer spin.** L = s + rho h and p = rho sqrt(K)/|L| (note 183), so
|h| >= (|L| - |s|)/rho >= sqrt(K)/p - S/rho.

**Outer distance.** x > 0 means B < 0. Then |V|^2 = 2B + 2K/R < 2K/R and
|h| <= R |V|, so |h|^2 <= 2 K R and

    R >= |h|^2/(2K) >= (1-y)^2/(2 p^2),     y = S p/(rho sqrt(K)).

Once p <= 0.29 rho sqrt(K)/S we have (1-y)^2 >= 1/2, so

    R >= 1/(4 p^2),       |V| <= sqrt(8K) p.                            (4)

(checked in the totum file). The condition p^2 <= 1/(8 S_0) gives
r <= R/2.

## 4. Proof of the lemma

**Step 1. The tide.** Psi = Lambda [alpha f(beta) + beta f(-alpha) - f(0)]
with f(s) = 1/|Y + s q|. The first-order terms cancel because
alpha beta - beta alpha = 0. Taylor's formula with the second
derivative along q (the Hessian of 1/|z| has norm 2/|z|^3, and
|Y + s q| >= R - r >= R/2) gives

    |Psi| <= Lambda (alpha beta^2 + beta alpha^2)/2 * 2 r^2/(R-r)^3
          =  Lambda alpha beta r^2/(R-r)^3 = gamma r^2/(R-r)^3
          <= 8 gamma r^2/R^3    <=  512 gamma S_0^2 p^6,

by alpha beta (alpha+beta) = alpha beta and R^-3 <= 64 p^6. This is
the O(p^6) of note 184, with its constant. (Here Lambda alpha beta =
Lambda nu = gamma.)

**Step 2. Energy: part (a) and the axis.** By (1),
sigma = (x+Delta) p^2 + Psi. With x in [d,6d] and |Delta| <= d,
x+Delta lies in [0,7d]. Since kappa1 p^4 <= d we have
2|Psi| <= kappa1 p^6 <= d p^2, so |Psi| <= d p^2/2 and

    -d p^2/2 <= sigma <= 7.5 d p^2,    so |sigma| <= 8 d p^2.

Hence (b) and (a). Moreover sigma <= 7.5/60 < 1/4 and

    1/a = -2 eps = 1 - 2 sigma,      a = 1/(1-2 sigma) <= 2.            (5)

So the physical inner energy is -1/2 + O(d p^2) **with the constant 8**,
once |Delta| <= d. The O(p^6) tide is compared with d p^2 by the
single inequality kappa1 p^4 <= d.

**Step 3. Note 89 (3) at D = R/(2a).** Rescale lengths by a and times by
sqrt(a^3). The state then has axis one and rho = 1 exactly. The floor
is 1/a in these units: a physical gap g >= 1 is g/a >= 1/a. This is
valid for either sign of sigma.

Hypothesis (1) of note 89 reads, with R' = R/a, w' = sqrt(a) w:

    R' + 7 min(0,w') - 2.04 c > D + 49(1+gamma)/(2 D^2),
    lambda = 2 gamma/D^3 <= .001.

By (4) and (5): R' >= 1/(8 p^2), |w'| <= sqrt(2) |V| <= sqrt(16 K) p.
Take D = R'/2 >= 1/(16 p^2). The left minus D is at least
1/(16 p^2) - 28 sqrt(K) p - 2.04, which tends to infinity as p goes to
zero, and 49(1+gamma)/(2D^2) <= 6272 (1+gamma) p^4 and
lambda <= 8192 gamma p^6 tend to zero. So both parts hold for
p <= p1, with p1 from these four explicit inequalities and the two
conditions of section 3. None involves d.

The time of seven axis units is at most 7 * 2^(3/2) < 20 physical
units, inside the window (J4). Reversing velocities if the window is
on the past side keeps energies and the safe floor, and note 89 allows any
sign of w. Since all gaps stay at least 1/a in axis units on the window,
no gap goes below 1/a, so note 89 (3) with d' = 1/a **fails**:

    1 - e + 157 lambda >= 1/a,     lambda = 16 gamma (a/R)^3   (D = R/(2a)).

(J1.) Here 1 - sqrt(1-|s0|^2) = 1 - e because rho = 1 and
e^2 = 1 - rho |s|^2 (note 89 section 2). Therefore

    e <= 1 - 1/a + 157 lambda = 2 sigma + 2512 gamma a^3/R^3
      <= 2 sigma + 2512 * 8 * 64 gamma p^6.                             (6)

(the first equality is (5); 157*16 = 2512, a <= 2, R^-3 <= 64 p^6.)

**Step 4. Part (c).** Combine (6) with step 2 and step 1:

    |b| = e <= 2 (x+Delta) p^2 + 2|Psi| + 1286144 gamma p^6
            <= 14 d p^2 + kappa1 p^6  <= 15 d p^2.

Here 2|Psi| <= 1024 gamma S_0^2 p^6, so
2|Psi| + 1286144 gamma p^6 <= kappa1 p^6 and kappa1 p^4 <= d. QED.

(|b| equals the eccentricity because the inner gravitational parameter
is one, so b = u x s - q/r has length e for any a.)

## 5. What this gives H1

* The inner energy is -1/2 + O(d p^2) and the inner eccentricity is at
  most 15 d p^2, **uniformly in small d**, at every point of the
  traverse of [d,6d] for p small enough relative to d.
* The sequence needed for the diagonal argument of 184 section 2 is
  d_n -> 0 with p_n^4 <= d_n/kappa1: take p_n as small as the other
  fixed-band errors of 184 section 2 also demand (the "C(d) p^r < d"
  rule there). Our requirement is one more of that kind and is
  independent of the rest.
* The statement t traverses [2d,5d] in 184 section 1 needs the same
  assumption. Indeed t = x + Delta + O(d^2 p^2) from
  -1/(2 I^2) + 1/2 = t p^2 (1 + O(p^2)) and (1). With |Delta| <= d/2
  and the error below d/2, x = 6d gives t >= 5d and x = d gives
  t <= 2d, so continuity gives the traverse. With |Delta| of size
  eta > d the offset t - x can exceed d and the claim fails as stated.
  The remedy is the same: eta <= d.

## 6. The case of a fixed eta

If only |Delta| <= eta is assumed, step 2 gives sigma <= (6d+eta) p^2 +
|Psi| and step 4 gives

    |b| <= (12 + 2 eta/d + 1) d p^2,

so the constant is 13 + 2 eta/d, unbounded as d -> 0 for fixed eta.
That the proof gives no better does not show the statement is false:
the bound is one-sided, and I did not look for a data set that
attains it. I expect that points of the safe set with |b| near
2 eta p^2 exist (the data at the point are free), so I expect no
bound of the form C d p^2 in general. Not proved either way.

## 7. Corrected statement for 184 section 1

Replace "Equation (3) of note 89 gives |b| <= C d p^2 with a
constant independent of small d" by:

> The physical inner energy is -1/2 + sigma with |sigma| <= 8 d p^2, and
> the contrapositive of note 89 (3), applied with D = R/(2a) on a
> safe window of seven axis units, gives |b| <= 2 sigma + O(p^6) <=
> 15 d p^2. This needs |E+1/2| <= d p^2 at the point (automatic as
> E+1/2 = o(p^2)) and p^4 <= d/kappa1.

## 8. What remains

* J1: stated above (J2 and J4 are checked since 2026-12-17). J4's
  rate bound O(p^7), from a force bound of order p^8, is now derived
  from checked theorems of leaves h311 and h15.
* The existence of p1 is shown by a limit in p for the explicit
  inequalities of sections 3 and 4, none involving d. I did not compute p1.
* Whether the o(p^2) of the contradiction sequence can be improved to
  d p^2 uniformly in a family (not only for each d with p small) is
  not needed here: for each fixed d the lemma applies once p is small.
