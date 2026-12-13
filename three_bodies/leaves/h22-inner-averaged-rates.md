# H22. The inner averaged rates

Lemma `h22-inner-averaged-rates`. It serves H22 of [Leaf B](../../LEAF_B.md) and
the second row of (2) in [note 183](../notes/183-b-polar-torque.md).
Program: [`h22-inner-averaged-rates.chem.py`](h22-inner-averaged-rates.chem.py).

**Verdict: proved-conditional.** The coefficients 2, 3 and w/4, the signs, and
w = 5(alpha - beta)/4 are shown, with exact fractions, from the Kepler
average of the disturbing function. The size of the remainder, O(p), is not
shown. It is reduced to five named hand estimates (R1 to R5), kept as one
`sorry`. The statement itself is not false. One remark below sharpens it: the
O(p) in the second row is real and has a known coefficient.

## What is read, what is joined by reading

Sources.

- Note 183 section 2 (2). Read in full. It is the statement.
- Note 101 sections 3 and 4, especially (6) and (7). Read in full. Used here
  as a cross check. Nothing in the proof of the coefficients rests on it.
- Note 100 section 5 and note 95. Note 95 was read for its conventions only
  (q is position two minus position one, alpha = m1/(m1+m2), Psi, A, b).
  Note 100 was not re-read. Nothing rests on it.
- Note 98 (the normal form for b). Not re-read. It is named only in R1.
- No outside paper. The Legendre generating function is taken as textbook
  knowledge. It was not looked up. The program checks its first four terms.
- Float evidence, which is a guess and not a proof: see the last section.

Joins that no program checks.

1. **J1.** The Gauss form of the eccentricity rate (proved by hand below).
2. **J2.** The inner mean over the mean anomaly is taken with the outer
   direction N, the outer distance R and the plane frozen over one inner
   period. A change over one inner period is of relative size p^3.
3. **J3.** The outer clock: dt = R^2 dtheta / H, R = Q/W, and
   1/(Q H) = p^3/sqrt(K) at leading order. This uses H = sqrt(K)/p + O(1)
   and Q = H^2/K from note 183 section 1. It fixes the factor 4/3 below.
4. **J4.** The outer plane stays normal to m, and k, m, A are frozen over
   one revolution. The drift of each is in R5.
5. **J5.** The errors R1 to R5. They stand as the `sorry` named
   `the_remainders_are_o_of_p`. `--sorries` lists exactly that one.
6. **J6.** The conventions of note 95. If q were position one minus position
   two, then delta would change sign, and so would w and z = -w Y1/8. Nothing else
   would change, since H24 uses w only through w^2 and the sign of z.

## 1. The statement, as read

Take the units of note 95: inner gravitational parameter 1, inner
semi-major axis 1 at leading order. Let b be the inner eccentricity vector
and k the inner normal. Let m be the outer normal and c = k.m. At c = 0 the
frame is i = m, f = k, g = m x f, so that

    k x i = -g,     k x g = i,     i x g = -k.

The program checks these three cross products. In the plane of the inner
orbit, b = p^2 (u1 i + u2 g). The outer orbit has eccentricity vector
A = X f + Y1 g and W = 1 + X x + Y1 y, with N = x f + y g. One outer
revolution takes the time 2 pi a0 p^-3 and D0 is the change over it, divided
by 2 pi a0 p^3. The claim is

    D0 u1 = 2 u2 + w Y1/4 + O(p),
    D0 u2 = 3 u1 + O(p),          w = 5 (alpha - beta)/4.

The sentence "frame rotation is O(p)" in the statement is true but not
sharp. See section 6.

## 2. The relative force

Let q = r2 - r1 (note 95). The two bodies sit at -beta q and alpha q
relative to the pair centre. Y is the third body, R = |Y|, N = Y/R, and
gamma is the third mass over the pair mass. The pull of the third body on
each inner body is gamma (Y - r_i)/|Y - r_i|^3. So the relative acceleration is

    q'' = -q/r^3 + f,     f = a2 - a1 = grad_q Psi,
    Psi = (gamma/nu) [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ].

A direct differentiation gives the second equality. For
alpha/|Y + beta q| the gradient is -alpha beta (Y + beta q)/|.|^3, and for
beta/|Y - alpha q| it is alpha beta (Y - alpha q)/|.|^3. Their sum is
nu [(Y - alpha q)/|.|^3 - (Y + beta q)/|.|^3] and the factor gamma/nu
leaves gamma [...]. This is what the program calls the potential, and it
is the Psi of note 95.

The Legendre generating function is 1/|Y - x| = sum_n |x|^n P_n(cos) / R^(n+1).
The program checks the terms up to n = 3 by the series of (1+z)^(-1/2).
For the point x = -beta q the angle is reversed, so P_n(-cos) = (-1)^n P_n(cos).
The weight of the term n is

    alpha (-beta)^n + beta alpha^n.

With alpha + beta = 1 this is 1 for n = 0, 0 for n = 1, nu for n = 2,
nu delta for n = 3 (delta = alpha - beta), and nu (1 - 3 nu) for n = 4. The
program checks these five. So

    Psi = gamma q^2 P2/R^3 + gamma delta q^3 P3/R^4 + O(R^-5),

with P_n taken at cos = q^ . N. The masses enter only through delta.
This is the origin of w. The sign of delta follows the convention of
note 95 (J6).

## 3. The Gauss form (J1)

Let h = q x v and e = v x h - q/r, with the inner gravitational parameter 1.
Then e is the eccentricity vector b of note 95. Differentiate it. We have
h' = q x f, because q x q'' = q x f. Also q'' = -q/r^3 + f. Thus

    e' = q'' x h + v x h' - (q/r)'
       = (-q/r^3) x h + f x h + v x (q x f) - (q/r)'.

Now (-q/r^3) x (q x v) = -(q (q.v) - v r^2)/r^3 = v/r - q (q.v)/r^3,
and this equals (q/r)'. Those two cancel, and

    e' = f x h + v x (q x f),          s' = q x f,

where s = h is the inner angular momentum. This is J1 and it is the
formula that the program uses.

## 4. The average over the inner orbit

The program takes the Kepler ellipse with a = 1 in the frame (i, k, g),
where k is the inner normal, and b = e (cos(phi) i + sin(phi) g). With E
the eccentric anomaly, in terms of P = (cos phi, 0, sin phi) and
Q = k x P = (sin phi, 0, -cos phi),

    q = (cos E - e) P + sin E Q,       v = (-sin E P + cos E Q) (1 + e cos E),

to the first order in e. The mean over the mean anomaly is the integral
against (1 - e cos E) dE / (2 pi). The force is the gradient of the
quadrupole or the octupole part of Psi, taken symbolically and then put
on the orbit. The program evaluates every mean as a sum of the circle
moments. The two relations cos^2 + sin^2 = 1 and |N| = 1 are used to
reduce. The results are exact polynomials. Write b_i = b.i, b_g = b.g,
and N = (n1, n2, n3) in the frame (i, k, g).

Quadrupole, per unit gamma/R^3, to the first order in e:

    b_i' = -3/2 [ -5 b_i n1 n3 + b_g (n1^2 - 4 n3^2 + 1) ]
    b_k' = -3/2 n2 ( -b_i n3 + n1 b_g )
    b_g' = -3/2 [ b_i (4 n1^2 - n3^2 - 1) + 5 b_g n1 n3 ]
    s'   =  3/2 n2 ( -n3, 0, n1 )

There is no part independent of b. Octupole, per unit gamma delta/R^4, at e = 0:

    b_i' = -15/16 n3 (5 n1^2 + 5 n3^2 - 4)
    b_k' = 0
    b_g' =  15/16 n1 (5 n1^2 + 5 n3^2 - 4)
    s'   = 0

These are the theorems
`the_inner_average_of_the_quadrupole_is_linear_in_b` and
`the_inner_average_of_the_octupole_does_not_need_b`.

## 5. The average over one outer revolution

The outer ellipse has R = Q/W, and the time on it obeys dt = R^2 dtheta/H.
So a term gamma/R^3 integrates to gamma/(Q H) times the theta integral of W,
and a term gamma/R^4 to gamma/(Q^2 H) times the theta integral of W^2.
Take 1/(Q H) = p^3/sqrt(K) (J3). Then

    quadrupole:  D0 = (gamma p^3/sqrt(K)) / ( (3 gamma/(4 sqrt(K))) p^3 )  mean(W ...)
                    = (4/3) mean_theta ( W ... ),
    octupole:    D0 = (4/3) p^2 delta mean_theta ( W^2 ... ),

since a0 = 3 gamma/(4 sqrt(K)). The factor 4/3 is the reason that a0 has its
form. When the outer plane is tilted by c = k.m, the outer direction in
the frame (i, k, g) is N = (-c x, l x, y), with l^2 = 1 - c^2, because
f = l k - c i and g is common. The exact circle moments are
mean(x^2) = mean(y^2) = 1/2 and mean(x^2 y^2) = 1/8. Also

    mean(W) = 1,   mean(W y^2) = mean(W x^2) = 1/2,
    mean(W x y) = 0,   mean(W^2 y) = Y1,   mean(W^2 y^3) = 3 Y1/4.

The program computes the means by the moment rule, not from this table.

**Quadrupole.** Put N in the formulas of section 4. For the b_i row,
the term 5 c x y b_i drops out because mean(W x y) = 0, and

    D0 b_i = -2 b_g mean( W (c^2 x^2 - 4 y^2 + 1) )
           = -2 b_g ( c^2/2 - 2 + 1 ) = 2 (1 - c^2/2) b_g,
    D0 b_g = -2 b_i mean( W (4 c^2 x^2 - y^2 - 1) )
           = -2 b_i ( 2 c^2 - 3/2 )   = (3 - 4 c^2) b_i.

This holds for every c, as an exact polynomial identity (theorem
`one_revolution_turns_b_by_the_two_two_by_two_rates`). At c = 0 it
is 2 and 3. Here b_i = p^2 u1 and b_g = p^2 u2, so

    D0 u1 = 2 u2,        D0 u2 = 3 u1,         at c = 0.

**Cross check with note 101 (6).** At every c, the bracket there is
2 k x b + c b x m - 5 (b.m) k x m. With k x i = -g, k x g = i and
m = c k + l i the i part is 2 b_g - c^2 b_g, and the g part is
-2 b_i + c^2 b_i + 5 l^2 b_i = (3 - 4 c^2) b_i. These equal the numbers
above. Note 101 (6) and this section are therefore two derivations of
one polynomial. They share only the potential.

**Octupole at c = 0.** Here N = (0, x, y), so n1 = 0, n3 = y, and
b_i' = -15/16 y (5 y^2 - 4), b_g' = 0. Then

    mean(W^2 y^3) = 3 Y1/4,   mean(W^2 y) = Y1,
    mean( W^2 (-15/16) (5 y^3 - 4 y) ) = -15/16 (15/4 - 4) Y1 = 15 Y1/64,
    D0 b_i = (4/3) p^2 delta (15 Y1/64) = (5/16) delta p^2 Y1.

With w = 5 delta/4 this is w Y1/4 times p^2, and the b_g part is zero
(theorem `the_octupole_forcing_is_five_sixteenths_delta_Y`). Dividing
by p^2:

    D0 u1 = 2 u2 + w Y1/4,         D0 u2 = 3 u1,          at c = 0.

## 6. The frame, and the sharp form of the O(p) terms

**The spin and the frame.** The spin rate in section 4 has the b-independent
form (3/2) n2 (-n3, 0, n1). With N = (-c x, l x, y) its i part is
-(3/2) l x y, whose weighted mean is zero. Its k part is zero. Its g part is
-(3/2) c l x^2 and so, with the factor 4/3, the mean rate is

    D0 s = -c l g       (theorem `the_frame_does_not_turn_at_the_leading_order`).

So the inner normal tilts about the axis i at the rate c l, and that is
the O(p) of "the frame rotates", since c = sigma p + O(p^2). A rotation about
i does not move i. It turns g toward k, and b has no k part. So the term
b.(D frame) in D(b.i) and D(b.g) vanishes at this order. This is a computation
at leading order, and the error estimate R5 below is what it is used for. The
statement "O(p)" for it is safe, and no sharper one is claimed.

**The sharp O(p).** Keep the first power of c in the octupole. Then the b_g row
gets

    D0 b_g = (11/4) w c X p^2   +  higher,        i.e.   D0 u2 = 3 u1 + (11/4) w c X + ...

This is the theorem `the_octupole_forcing_of_the_second_row_is_of_order_cc`.
With c = sigma p it is (11/4) w sigma p X. It matches the
-11 w sigma a_*/4 of note 101 (7), where the sign comes from g being
reversed in note 101 (there g is k x i) and a_* is the signed limit of X.
So the O(p) in the second row of (2) is sharp, and it is **not** a weak
bound that a better argument removes. The first row has errors of order c^2
from the means above, and R1 to R5 below.

**The fast part.** The matrix [[0,2],[3,0]] has characteristic
polynomial t^2 - 6, so the fast eigenvalues are +/- sqrt(6). The row
equations u1' = 2 u2 + w Y1/4, u2' = 3 u1 have the zero u1 = 0,
u2 = -w Y1/8, since 2 u2 + w Y1/4 = 0. This is the z of H24. The program
checks both (theorem `the_fast_part_has_roots_sqrt_6_and_the_stated_equilibrium`).

## 7. What is not shown: R1 to R5

The program holds these in one `sorry`, `the_remainders_are_o_of_p`.
Each is a statement about an error size. None is a statement about a
coefficient.

- **R1. Inner oscillation.** The true b is the mean b plus an oscillation of
  zero mean. Show that the normal form of note 98 (note 101 section 3)
  removes it, so that b~ - b = O(p^6 v^3) and the mean rate of b~ is the
  averaged rate with error O(p^12 v^3) in the normalised time. Read in
  note 101 section 3, not re-derived here.
- **R2. Freezing.** Show that b varies by O(p^5) within one revolution, so
  that holding b fixed in the average of section 5 costs O(p^3) in u.
  Note 101 section 3 states this. The 12th-power remainders are claimed
  in note 183 (1) without detail.
- **R3. Higher terms of the same average.** The terms of order e^2 in the
  quadrupole, the n = 4 multipole, and a = 1 + O(p^2) each cost a factor
  O(p^2) in u. The program computes the e^1 terms only. The estimate
  for n = 4: it is smaller than the quadrupole by R^-2 = O(p^4).
  The e^2 term of the quadrupole is smaller than the e^1 term by
  |b| = O(p^2).
- **R4. The clock.** Show 1/(Q H) = p^3/sqrt(K) (1 + O(p)) and that W, R
  and the angle theta can be taken as for a Kepler orbit of fixed A over
  one revolution, with the relative errors that note 183 section 2 gives
  (the rate dX/dtheta is of order p^4).
- **R5. Frame and axes.** Show that k, m change by the amounts in section 6
  (k at the rate c l, m at O(p^2)), so that the frozen-axis average errs by
  O(p) in u, and that b . (D frame) is small, as in section 6.

If R1 to R5 hold, the lemma holds. If any fails, the coefficient part
(sections 2 to 6) still holds as a statement about the averaged field,
and what fails is only the passage from the averaged field to the
return map.

## 8. Float evidence (not a proof)

A direct integration of the inner Kepler orbit with the tidal force of
gamma/R^3 = 1e-6 and gamma delta/R^4 = 3e-7, with N held fixed at
(0.3, 0.5, 0.2)/|.|, e = 0.03 and phi = 0.7, over 40 revolutions, gave
the mean e' = (2.128e-7, -2.24e-9, -3.31e-7). The formulas of section 4
give (2.124e-7, -2.39e-9, -3.308e-7). The difference is of the size of
the e^2 terms and of the window. That run used the same force formula as
the program, so it checks J1 and the average, and not the expansion of Psi.
A second run compared that force to the exact pull of the third body
at R = 50 and R = 100 with alpha = 0.7, gamma = 0.4. The octupole sign and
size were right, and the remaining relative error halved when R doubled, as
a term of order R^-1 does. Neither run was kept in the repository.

## Checks

    uv run chemlean three_bodies/leaves/h22-inner-averaged-rates.chem.py
    uv run chemlean --sorries three_bodies/leaves/h22-inner-averaged-rates.chem.py

The first reports 13 theorems with 2 resting on the one `sorry`
(`the_remainders_are_o_of_p`, and the summary theorem that uses it). I
changed three coefficients one at a time (the factor 4/3, the 11/4 and the
5/4) and each made a theorem fail, so the checks do bite.

Review note. An adversarial check found that the program used Python floats
(`4 / 3`, `15 / 16` and so on) while claiming exact fractions. It now uses
`Fraction` throughout, and all 13 theorems still report the same result. The
header joins in the `.chem.py` file are numbered differently from J1 to J6
above; the list in this file is the one to read. I also re-checked section 4
with a float quadrature of the Gauss formula (not a proof) and it agrees with
the stated quadrupole and octupole means.
