# h24-slow-row-correction-terms

Status: **proved-conditional**. Every number in the statement is shown.
Two joins are made by reading and are listed below. One of them, that
no other term of relative order p^4 exists, is a `sorry` in the program.

Program: [h24-slow-row-correction-terms.totum.py](h24-slow-row-correction-terms.totum.py).
It runs clean, and `--sorries` lists exactly one item, the join above.

## Joins made by reading, and sources

Sources, with read status:

- [Note 183](../notes/183-b-polar-torque.md), sections 3 and 4. **Read.**
  The statement, the rate (3), the value (4) and the equations (2) are taken from it.
- [Note 105](../notes/105-b-trip-impulse.md), section 1. **Read (first 80 lines).**
  Its formula for 2 M2 and the mass factor 1-3 nu are used only as a
  cross-check. The program re-derives the Kepler means and does not use them.
- [b_polar_averages.py](../b_polar_averages.py). **Read, and run.** It gives
  5/16 for (4). The two first means of the statement are also in
  [b_polar_torque.totum.py](../b_polar_torque.totum.py).
- Note 101 (the rows of (2)). **Not re-read.** Quoted from note 183.
- No outside paper is used.

Joins that no program checks:

1. **Torque rule.** The change of C over a circuit is, term by term, the circle mean of
   `-W^(n-1) d_theta Phi_n`. Here Phi_n is the angle part of the n-th
   multipole of the inner-orbit-averaged potential, normalised so that the
   circular quadrupole gives y^2. This is note 183's own rule: (3) has
   `-2 x y W = -W d_theta(y^2)`. The power W^(n-1) is `R^-(n+1)` times the
   Jacobian dt = dtheta / W^2 (section 3 below).
2. **Completeness.** No term of relative order p^4 other than (4) and the
   three listed enters D0 C. This is the `sorry`. Section 4 says why it is
   believable and what it would take to prove.
3. **Sign of w.** The sign of w against alpha - beta depends on the order of the
   two inner bodies in note 183. I fix it by the first two rows of (2).
   See section 5.
4. **Bounded frozen entries.** Freezing X, Y1 and z inside a circuit is
   an O(p) error. Section 3 argues it, but not with derivative bounds.

## 1. The statement, restated

On the graph u1 = 0, u2 = z = -w Y1/8, with W = 1 + X x + Y1 y, the
three circle means, after removing the common p^4, are

    m2 = mean[-W d_theta(3 x^2 z^2 + 15 z^2 y^2)/3]  = 0
    m3 = mean[-w W^2 d_theta((5x^2-1) z y)]           = w^2 X Y1/32
    m4 = mean[-(1-3 nu) W^3 d_theta P4(x)/2]          = 15 (1-3 nu) X Y1/32

with P4(x) = (35 x^4 - 30 x^2 + 3)/8. These are true. The program checks
all three in `the_three_means_are_zero_and_the_two_stated_multiples`.
In words: the first vanishes because its angle part is even in x and in y,
so `d_theta` of it is odd in both. Every term of W times it has an odd power
of x or of y. The other two are direct circle moments
(mean x^2 y^2 = 1/8, mean x^4 y^2 = 1/16, and so on).

The statement is **not ill-posed**. One wording needs a note. The three
terms are in the units of (3), with no factor nu. The term (4) carries
nu because it comes from the rotation rate Omega, which is of order nu p^4.
So "the common p^4" is p^4 alone. With it,

    5 nu/16 + w^2/32 + 15 (1-3 nu)/32 = (15 - 35 nu + w^2)/32 = Lambda.

The program checks this too. If one divided out a common nu p^4 instead, one
would get (25 - 45 nu + w^2)/32. That is wrong. The text of (5) is right.
Lambda > 0 for 0 < nu <= 1/4 because 15 - 35 nu >= 25/4 there.

## 2. Where the three potentials come from (derived here)

Take the circular-plane geometry of the lemma at c = 0. The inner orbit
lies in the plane (m, g), with a = 1 and the eccentricity vector b = e g.
The outer direction is N = x k + y g, so
`q.N = y (cos E - e)` and `|q| = r = 1 - e cos E` exactly.
The time weight over the inner orbit is r dE.

The potential of the outer body, from the pair centre, is a series in
`c_n |q|^n P_n(q.N/|q|) / R^(n+1)`. With the offsets of note 105
(mass beta at -alpha q, mass alpha at +beta q, alpha + beta = 1) the mass factors
are exact polynomials in alpha. The program checks

    c_2 = nu,   c_3 = -nu (alpha - beta),   c_4 = nu (alpha^3 + beta^3) = nu (1 - 3 nu).

Exact Kepler means (the program compares the whole polynomial in e and y):

    <q^2 P2> = 3y^2/4 - 1/2 + e^2 (3 y^2 - 3/4)                  exact in e
    <q^3 P3> = (15/4) e y - (75/16) e y^3 + O(e^3)
    <q^4 P4> = 3/8 - 15 y^2/8 + 105 y^4/64 + O(e^2)

(the other parts are listed in the program; they are of order e^3 and e^2.)
Divide by 3/4, the coefficient of y^2 in the circle value of the
second moment, and use y^2 = 1 - x^2:

    Phi_2 = y^2 - 2/3 + e^2 (4 y^2 - 1)
    Phi_3 = (5/4) kappa (5x^2 - 1) e y,      kappa = c_3/c_2 = -(alpha - beta)
    Phi_4 = (1 - 3 nu) P4(x)/2

The program checks each against the lemma:

- `e^2 (4y^2 - 1)` equals `e^2 (x^2 + 5y^2)` up to the constant -2 e^2, and constants
  have zero derivative. The lemma writes (3x^2 z^2 + 15 z^2 y^2)/3
  = z^2 (x^2 + 5 y^2). This is the quadratic term (it has weight 5 b b
  minus the correction -e^2 in a^2 (1-e^2)).
- `(4/3)(15/4 e y - 75/16 e y^3) = (5/4)(5x^2-1) e y`. With w = 5 kappa/4
  this is `w (5x^2 - 1) e y`, which is the stated linear potential
  (note 183 writes the same thing as 3 gamma w (5x^2-1)(b.N)/(4 R^4), the
  factor 3 gamma/4 being the common normalisation).
- `(4/3)(3/8 - ...) = P4(x)/2`. Here the circle Legendre average is
  `P4(0) P4(x) = 3 P4(x)/8`, which is the addition theorem and also what the
  polynomial gives.

Also checked: for b along m, `(q.N)^2 = y^2 (1-e^2) sin^2 E`, and the
second moment is `3y^2/4 - 1/2 - (3/4)(y^2+1) e^2`. This agrees with the
formula of note 105 and is used in section 5.

With e = p^2 z, `z` is the entry u2. Orders: R = Q/W with p^2 Q = 1 + O(p^2),
so `|q|/R` is O(p^2). Then the relative sizes of the terms in the potential are
e^2 ~ p^4 (second moment), p^2 . e = p^4 (third), p^4 (fourth).

## 3. From potential to rate, and the order count

Fix n. In (3), `dH/dt = d_theta <Psi>/rho`, and `d_theta` moves N while
the inner ellipse (k and b in the frame) stays. This acts only on x, y in
`Phi_n`, since `b.N = p^2 u2 y` has b fixed in the frame. The factor
`R^-(n+1) = W^(n+1)/Q^(n+1)` and `dt ~ dtheta/W^2`, up to a constant that is
common to all n at the precision used. So the n-th contribution has the
angle weight `W^(n-1)`, with n-1 = 1, 2, 3 for the three terms. The Q-powers
are `(p^2 Q)^(-(n+1)/2) = 1 + O(p^2)`, which only changes the p^4 terms
by O(p^6).

Frozen entries. Inside one circuit X, Y1 change by a relative O(p^4)
and the entries u by O(p), as in note 183 section 2. The three terms are
already of relative order p^4, so freezing them changes the answer by
O(p) relative to the retained terms (O(p^8) absolute against the
leading p^4 scale). The deviation of u2 from z is O(p) by (2). This
is argued as in note 183 and is join 4. No derivative bound is redone.

## 4. Completeness, the open join

The statement says that no other term of relative order p^4 survives.
What the program and section 2 show:

- n = 2 is exact in e. Its only order-p^4 piece is e^2 (4 y^2 - 1).
- n = 3 is linear in e plus e^3. The e^3 part is p^2 p^6 = p^8.
  The circle part (e = 0) is P3(0) P3(x) = 0.
- n = 4 has the circle part, of relative p^4, and its e^2 part is p^8.
- n = 5: circle part zero (P5(0) = 0), e part p^2 p^4 p^2 = p^8.
  n = 6 is p^8. In general order p^(2n-4) at the circle and so n >= 5 costs at
  least p^6 (for n = 5 and e=0, zero).

So inside the averaged multipole potential no other p^4 term exists.
What remains for the `sorry` is: nothing else of relative p^4 comes from
(a) the difference a = I^2 = 1 + O(p^2) (a constant factor on each moment,
costs p^2 times a p^4 term, and a factor on all of (3) which only rescales
time), (b) the canonical change of H21, whose remainder in (1) is of order p^12
and so far below the terms kept, (c) the frame terms
(Omega, drift of X, Y1) that make (4), and (d) the finite-circuit
averaging corrections. Items (b) and (d) need the differentiated return
map estimates of note 183 section 1, which I did not redo.
That is why the lemma is conditional, not proved.

## 5. Cross-check of the sign of w

I did not re-read note 101. The first two rows of (2) are

    D0 u1 = 2 u2 + w Y1/4,    D0 u2 = 3 u1.

Take the averaged potential in u, U = mean[W Phi_2 + W^2 Phi_3] with the
full (constant included) e^2 part. The program gives its quadratic part
`-(3/2) u1^2 + u2^2` and its linear part `w (Y1/4) u2`. So
`dU/du2 = 2 u2 + w Y1/4` and `-dU/du1 = 3 u1`. These are the two rows
of (2), with the sign `+` for Phi_3. So the sign of w in the lemma's second
line is the one that gives the stated equilibrium z = -w Y1/8, and
w^2 in the answer does not depend on it. This check also fixes the relative
size of 2 : 3 in the rows, which agrees with the program's quadratic part.

## 6. What would close the lemma

- Prove join 2 by a full order count in the first-return map of H21,
  with the derivative bounds of note 183 section 1. This is the substance.
- Check the sign of w once against note 101, section 6.

Neither changes any number above.
