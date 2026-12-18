# h311. Small binary eccentricity from the distance floor

Leaf of H31 in [LEAF_B.md](../../LEAF_B.md), used by
[note 184](../notes/184-b-polar-band.md) section 1.
Status: **proved conditional** on one named join (J1). J4 was
added in review: the first draft was circular without it (see J4).
J2 and J3 are checked in totum since 2026-12-17, with the joins by
reading listed at the top of the program. Also since 2026-12-17,
J1 is shared: leaf h14's J1 and leaf h12's part (b) call it (the same
lemma), and J4 is leaf h11's lemma.
Scalar checks: [h311-floor-small-eccentricity.totum.py](h311-floor-small-eccentricity.totum.py)
(29 theorems; one named sorry, J1; J4 calls h11, which rests on the
intermediate value theorem).

## Joins made by reading, and sources

* J1. [Note 89](../notes/89-b-binary-clock.md) (3) and its use in
  section 5 there. I read notes 89 sections 1 to 5 in this session.
  I did not re-derive the proof of (3), and I did not run it. The
  constants 157 and 2512 are as printed. Only the arithmetic
  15*2.04 + 2.04^3 < 157/4 is checked (program). Since 2026-12-17
  leaf h14's J1 (the same reading of note 89 (3) at D = R/(2a)) and
  leaf h12's part (b) call this J1, so it is named once; its text
  names both forms.
* J2. The tide and the rate of B, for r <= R/2. Checked
  (2026-12-17): |Psi| <= (58/9) gamma r^2/R^3 and
  |B'| <= (1803/18) K alpha beta |V| r^2/R^4, for every masses. What
  is read: the scalar names are the sizes and products of Y, q, V,
  and the instantiations, items J2 (a) to (d) of the program.
* J3. The traverse lasts longer than 40 time units. Checked
  (2026-12-17): T >= c d p^-7 with c = 5/(rho C_B), > 14 for p below
  (5 C/(14 rho C_B))^(1/3) and, since a later fix the same day, > 40
  for p below p1 = (C/(8 rho C_B))^(1/3). What is read: B along the
  traverse is the B of the `lasts` theorem, with |B'| <= C_B p^9
  (J2'). The window of 7 inner units is 7 a^(3/2) time units, with
  a <= 2 at the point by (A) of section 3, so at most 20 (checked:
  49 a^3 <= 400); T > 40 gives every point 20 units on one side
  (checked). T > 14 was too short: one side of every point needs
  T >= 14 a^(3/2), more than 14 for every a > 1.
* J4. A priori bounds r <= C0 and |s| <= C0 at the point, from
  [note 184](../notes/184-b-polar-band.md) section 1 ("the weak
  floor bounds all speeds ... r and |s| stay bounded"). Since
  2026-12-17 this is leaf [h11](h11-diameter-from-spin.md), which
  proves it with C0 = 3W sqrt(2W), W = 1 + lambda, from the floor
  and the energy alone (its items 1, 2 and 4). Read: h11's
  hypotheses hold here, |E + 1/2| <= d p^2 <= 1/6 for p^2 <= 1/6
  (checked), and its p0 depends only on the masses. Without J4 sections 2 and 3 are circular: R >= 1/(2p^2)
  needs |s| bounded; the tide bound O(p^6) needs r <= R/2 and r bounded;
  the bounds a <= 2 and |s|^2 <= a(1-e^2) <= 2 needed in section 2 come
  from the tide bound of section 3. J4 supplies r, |s| <= C0 first,
  then R, then Psi, then a, and the constants (2 replaced by C0
  where used) stay independent of d.
* Definitions: [note 95](../notes/95-b-forced-pair.md) section 1
  (read), [note 183](../notes/183-b-polar-torque.md) section 1
  (read). Note 184 section 1 (read) is the statement to serve.
* Source of Kepler geometry: textbook, not looked up. The two
  facts used are proved in section 1.

## The statement, corrected

Note 184 writes "the physical inner energy is -1/2 + O(d p^2)"
and "|b| <= C d p^2". Two points need to be said.

1. The O(d p^2) needs **E + 1/2 = O(d p^2)**, not only
   |E+1/2| <= eta p^2 with eta fixed before d. The hypothesis
   as written in 184 gives O((d + eta) p^2). In the contradiction
   sequence of 184 section 1 we have E + 1/2 = o(p^2), so it is
   fine there. I state the lemma with E + 1/2 as a hypothesis.
2. The floor is not needed "on the whole traverse". It is needed
   on a **window of 7 inner time units, on one side of the point**,
   and that window lies in the safe prefix. See "Where the floor
   enters". Launch alone is not enough, and the whole traverse is
   more than needed.

**Lemma.** Fix masses (alpha, beta, gamma > 0). There are constants
p1 > 0 and C (depending only on the masses, not on d) so that the
following holds. Let d in (0, 1] and 0 < p < p1 with p^4 <= d/C.
Take a safe prefix: pair 12 closest, all pair distances >= 1.
At a point of the prefix suppose

    |E + 1/2| <= d p^2,      d p^2 <= -rho B <= 6 d p^2,

and that the window of 7 inner units (J3) holds. Then, in the
units of note 95 (floor 1, inner parameter 1),

    a = 1 + O(d p^2),       a(1-e) >= 1 - C p^6,        e = |b| <= 50 d p^2.

Here a is the osculating inner semimajor axis and e = |b| its
eccentricity (b of note 95). The 50 is what section 4 gives. The
point is that the constant does not depend on d.

## 1. Two exact facts

Write eps = |u|^2/2 - 1/r (inner energy) and s = q x u, with
b = u x s - q/r.

(a) |b|^2 = 1 + 2 eps |s|^2. Indeed (u x s).q = s.(q x u) = |s|^2
and |u x s|^2 = |u|^2 |s|^2 since u is perpendicular to s. So
|b|^2 = |u|^2|s|^2 - 2|s|^2/r + 1. When eps < 0 write eps = -1/(2a).
Then |s|^2 = a(1-e^2) and e = |b| with the usual osculating
Kepler ellipse through (q,u). This is the textbook identity,
shown here so that e = |b| is not read.

(b) The periapsis of this ellipse is a(1-e). Also r <= a(1+e) <= 2a
for the actual r at the point, since the ellipse passes through q.

## 2. The binding gives R large, the tide is small

Let h = Y x V, H = |h|, K = 1 + gamma. We have L = s + rho h and
|L| = rho sqrt(K)/p by the definition of p, so

    H >= (|L| - |s|)/rho = sqrt(K)/p - |s|/rho.

Since |s|^2 <= a(1-e^2) <= a <= 2 (section 3), H = sqrt(K)/p - O(1).
If B <= 0 then V^2/2 <= K/R, and V^2 >= H^2/R^2 (the radial part
of V is dropped). Multiply: H^2 <= 2KR (checked in the chem file).
Hence

    R >= H^2/(2K) = 1/(2 p^2) (1 + O(p)).                          (R)

Also |V| <= sqrt(2K/R) = O(p).

Tide. U(Y) = alpha/|Y + beta q| + beta/|Y - alpha q|, so
Psi = lambda (U - 1/R). Taylor expand 1/|x| about Y to second
order with remainder. The first order terms are alpha beta q.grad
- beta alpha q.grad = 0. The second order remainder and the
gradient of it are bounded for r <= R/2 by an absolute constant
times nu r^2/R^3 and nu r^2/R^4. So with r <= 2a <= 4, by (R),

    |Psi| <= C r^2/R^3 = O(p^6),      |grad Psi| = O(p^8).         (J2)

The constants are computed in the totum file (2026-12-17). With
y = R/d and u = (d^2 - R^2)/R^2 >= -3/4 at each distance, so that
y = (1 + u)^(-1/2), the second-order remainders are bounded exactly:
0 <= y - 1 + u/2 <= (10/9) u^2 and 0 <= y^3 - 1 + 3u/2 <= (94/9) u^2.
The dipole terms cancel as alpha u1 + beta u2 = alpha beta r^2/R^2.
This gives |U - 1/R| <= (58/9) alpha beta r^2/R^3, so
|Psi| <= (58/9) gamma r^2/R^3, and |grad(U - 1/R)| and
|V . grad(U - 1/R)|/|V| at most (1803/18) alpha beta r^2/R^4.
I also get, from the centre-of-mass computation
Y'' = K grad U (written by hand: x3'' minus the centre's
acceleration, the pair's own force cancels), that

    B' = K V . grad(U - 1/R),     |B'| = O(p . p^8) = O(p^9).      (J2')

## 3. The inner axis, and the eccentricity at a point

E = eps + rho B - Psi is conserved (note 95). So

    x := eps + 1/2 = (E + 1/2) - rho B + Psi.

With the hypotheses, x <= d p^2 + 6 d p^2 + C p^6 <= 7 d p^2 + C p^6
and x >= -d p^2 - C p^6 + d p^2 > -C p^6. Take p^4 <= d/C so that
Cp^6 <= d p^2 and take p small so 8 d p^2 <= 1/4. Then
-1/4 <= x <= 8 d p^2 =: y, and since eps = -1/2 + x < 0, a is
defined: 1/a = 1 - 2x. The chem file checks

    a <= 2,   a >= 2/3,   a - 1 <= 4 y = 32 d p^2.                 (A)

This shows a = 1 + O(d p^2), also from below since x >= -C p^6.

## 4. Where the floor enters: the periapsis

J1 reads, from note 89 (3), section 5. Let a be the osculating
semimajor axis at the point (a-units). Suppose all pair distances
along the true motion, over a window of 7 inner time units
(7 a^(3/2) in physical time) beginning or ending at the point,
are >= 1. Then the periapsis of the osculating ellipse at the
point satisfies

    a(1-e) >= 1 - 2512 gamma a^4/R^3  =: 1 - theta.                (J1)

Conditions of note 89 (1), in a-units with D = R/(2a), hold for
p small by (R) and |V| = O(p): D + 49(1+gamma)/(2D^2) + 2.04 c
+ 7|V| < R/a. A scalar form is in the chem file. And lambda =
16 gamma a^3/R^3 <= .001, since R is of order p^-2. Then

    theta = 2512 gamma a^4/R^3 <= 2512 gamma 16 (3p^2)^3 = O(p^6).

(With a <= 2 and R >= 1/(3p^2) for small p. The constant is
independent of d.)

**Elementary step** (checked in the chem file). From
a(1-e) >= 1 - theta, e >= 0:

    a e <= a - 1 + theta.

Now a >= 2/3 and a - 1 <= 32 d p^2, theta <= d p^2 (for p^4 small),
hence a e <= 33 d p^2 and

    e <= (3/2)(33 d p^2) <= 50 d p^2.

The chem file checks the same step with x <= 7 d p^2 and
theta <= 2 d p^2, giving 60 d p^2. Both are C d p^2 with C
independent of d. That is the lemma. Since
e = |b| by 1(a), **|b| <= C d p^2**.

## 5. Where the floor enters, exactly

The point to say clearly: in the periapsis bound (J1) the quantity
tested is the **actual** distance r(t) over a window; the quantity
bounded is the **osculating** periapsis at the single instant.
The link is note 89 section 4: the actual r equals the Kepler
solution k(tau) up to an error 157 lambda on a full turn
(the tide is O(lambda) = O(p^6)), so over one turn the actual
minimum is within 157 lambda of the osculating periapsis, and a
floor of 1 on the actual minimum gives the periapsis bound.
Hence:

* The floor is needed on the window [t, t + 7] or [t - 7, t]
  (in inner units) around the point. Not at the point only,
  because at a single time the osculating periapsis can be
  below 1 with r(t) >= 1: an eccentric ellipse with r near
  apoapsis passes the test at t but breaks the floor within a
  turn. This is exactly what the window excludes.
* Time reversal is allowed. The equations are reversible and
  |b|, a, s do not change under it. So one of the two windows
  suffices. For a point at least 7 inner units from the start
  of the safe prefix use the past, else the future.
* The window must be inside the safe prefix. It is not needed to
  hold on the whole traverse, nor does a failure of the floor
  outside the window matter.

(J3) Every point of the traverse is more than 20 time units from
one of its ends. Indeed -rho B moves from 6 d p^2 down to
d p^2, a change of at least 5 d p^2, with |B'| = O(p^9) (J2'). So
the traverse takes at least c d p^-7 time units. For fixed d and
p small this exceeds 40: explicitly, for p^4 <= d/C and p below
(C/(8 rho C_B))^(1/3). The window of 7 inner units is 7 a^(3/2)
time units, with a the osculating axis at the point and a <= 2 by
(A) of section 3 (which uses the energy and the tide, not J1 or
J3). So it is at most 20 units, and every point **of the
traverse** has a window on at least one side, inside the traverse
and so inside the safe prefix. (An earlier text said "more than
14": that is too short, since one side of every point needs
14 a^(3/2) units, more than 14 when a > 1.)

## 6. What is and is not shown

Shown by hand (and by the scalar checks):
exact identity |b|^2 = 1 + 2 eps |s|^2; R >= H^2/(2K);
the arithmetic from a(1-e) >= 1-theta and the energy to
e <= C d p^2; the independence of C from d.

Conditional (named, listed by --sorries):

* J1 note 89 (3), not re-derived (also h14's J1 and h12's (b)).
* J4 the a priori bounds r, |s| <= C0: since 2026-12-17 leaf h11,
  which rests on the intermediate value theorem (a named textbook
  sorry of the validated-tracking leaf).

Checked since 2026-12-17, with joins by reading (program docstring):
J2 (the O(p^6) tide and the rate of B, with explicit constants;
Y'' = K grad U and B' = K V . grad(U - 1/R) too) and J3 (the long
traverse, by the mean value inequality as `lasts`: more than 40 units,
so a window of 7 inner units fits on one side of every point).

Not shown: the explicit constants C, p1 of the lemma as a whole;
they rest on J1 and J4 (C0 of J4 is explicit). The lemma assumes E + 1/2 = O(d p^2).

Corrections to 184. (i) Add E + 1/2 = O(d p^2) (o(p^2) in the
sequence). (ii) Cite note 89 (3) with the **window** hypothesis,
not "floor on the traverse". (iii) Cite the sign: x >= -C p^6,
so a - 1 is not only bounded above.

## 7. Sanity of the constants (no proof)

I did not run a float check of (J1). A cheap one would integrate
the pair with a distant third body and compare a(1-e) with the
minimum of r over one turn. It is not done here.
