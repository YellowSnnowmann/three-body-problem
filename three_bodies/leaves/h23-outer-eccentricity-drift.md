# h23-outer-eccentricity-drift

Leaf of H23 in [LEAF_B.md](../../LEAF_B.md), for
[note 183](../notes/183-b-polar-torque.md) section 3.
Companion program: [h23-outer-eccentricity-drift.totum.py](h23-outer-eccentricity-drift.totum.py).

## Verdict

**proved-conditional.** Every formula in the statement is derived,
and the algebra is checked exactly by totum. What is left is a
set of named remainder estimates (hand joins J3 and J5 below). One
phrase in the statement is wrong and is corrected in section 6.
No claim is weakened.

## Joins made by reading (no program checks them)

* J1. The ring quadrupole potential, the formula
  de/dt = (a x h + v x (r x a))/K, and the spin torque
  ds/dt = -k x dU/dk are standard facts used from memory.
  I did not look them up in a source this session.
* J2. The power bookkeeping R = Q/W, Q = H^2/K, H = sqrt(K)/p, so
  that the common factor is 1/Q^2 = p^4 (1 + O(p^2)).
* J3. Every neglected term is O(p^5) in d(X,Y1)/dtheta and in
  dC/dtheta (section 5). Since 2026-12-18 not a sorry of its own: the
  program calls [h22-spin](h22-spin-rate-and-frame-lock.md)'s J1 (the
  normal form, H21), J3 (inner mean, octupole, b and hexadecapole at
  relative p^4) and J5 (c = O(p)), named sorries there, and checks the
  tilt sizes, |W x y| <= 1, the rate of H in theta and the move of H and
  Q over a circuit (section 5, "J3 since 2026-12-18").
* J4. That circle algebra reduced by x^2 + y^2 = 1 is the rate along
  the true flow at c = 0, with c = O(p) giving relative O(p) errors.
* J5. The usage condition in section 5.

## Sources

* [Note 183](../notes/183-b-polar-torque.md): read in full. It is the
  statement. Its notes 100, 105 and 95 are named there. I did **not**
  re-read 100 or 105 here. Nothing here rests on them: the eccentricity
  rate is rederived from first principles in section 2.
* No outside paper or book was read. The standard formulas in J1 are
  from memory and are marked so.

## 1. Setting

Units of note 183: floor one, inner parameter one, pair mass one,
third mass gamma, K = 1 + gamma, nu = alpha beta. The outer relative
orbit has parameter K, specific angular momentum H, Q = H^2/K,
R = Q/W, W = 1 + X x + Y1 y, (x, y) = (cos theta, sin theta) in the
frame (f, g) of H22. The outer acceleration is Kepler (parameter K
exactly) plus the perturbation from the averaged inner binary.

## 2. The perturbing acceleration (T1, T2)

Ring of axis k with two masses of fractions alpha, beta at distances
beta a and alpha a from the centre of mass. Its second moment is
alpha beta^2 a^2 + beta alpha^2 a^2 = nu a^2, because alpha + beta = 1
(checked in the program). Averaging over the ring gives the potential
of the third body per unit pair mass

    Phi = nu a^2 (3 (k.N)^2 - 1) / (4 R^3).

The relative acceleration of the third body with respect to the pair
is K times the force per unit third mass, so

    a_pert = -K nu / 4 * grad[(3 (k.N)^2 - 1) / R^3],   a = 1 + O(p^2).

At c = 0 we have k = f. With q along f and r along g the potential is
(2 q^2 - r^2)/rho^5 up to the constant, and

    -d/dq = x (15 x^2 - 9) / R^4,     -d/dr = y (15 x^2 - 3) / R^4

on the circle. These are T1 and T2. The program differentiates the
monomials rule by rule and compares with the note.
The cross product r x a has one component, R (x a_y - y a_x), and
x T2 - y T1 = 6 x y (checked).

## 3. The rate of the eccentricity vector

The exact rate for a perturbing acceleration a is

    de/dt = (a x h + v x (r x a)) / K,   h = H z.

Use v = K (-(Y1 + y), x + X)/H, a = (K nu/4) (T1, T2)/R^4, and
dtheta/dt = (H/R^2)(1 + O(p^4)). Then

    a x h       -> (R^2/(K H)) H a_y, -(R^2/(K H)) H a_x
    v x (r x a) -> (R^2/(K H)) (K/H) 6 x y R^-3 (x + X, Y1 + y)

and each piece carries the same constant K nu/4 * K / H^4 = nu p^4 / 4
(program: (s^2 n/4) s^2 / (s/p)^4 = n p^4/4). With R^-2 = W^2/Q^2 and
R^-1 = W/Q this gives, per unit theta in the inertial-frame
components of the vector,

    nu p^4/4 * ( W^2 T2 + 6 W x y (x + X),  -W^2 T1 + 6 W x y (Y1 + y) ).

The frame (f, g, m) turns about m at rate Omega per unit chi, with
Omega = g . df/dchi (note 183 section 2). From A = X f + Y1 g:
dX = dA.f + Omega Y1 and dY1 = dA.g - Omega X. Hence

    dX/dtheta  = nu p^4 F,   dY1/dtheta = nu p^4 G,
    F = (W^2 T2 + 6 W x y (X + x))/4 + O0 Y1,
    G = (-W^2 T1 + 6 W x y (Y1 + y))/4 - O0 X,   Omega = nu p^4 O0,

if O0 = -3 W x^2 / 4. The program checks that this assembly equals
the note's F and G as polynomials on the circle. Re-derived value of
Omega: from ds/dchi = -2 a0 p^3 W (k.N) k x N the g component is
-2 a0 p^3 W l c x^2, c = sigma p, and 2 a0 sigma = 3 nu/4
(checked: a0 sigma = 3 nu/8 with a0 = 3 gamma/(4 sqrt K),
sigma = nu sqrt K/(2 gamma)). So O0 = -3 W x^2/4. The torque
constant 2 a0 itself is 3 gamma/(2 sqrt K) from
ds/dchi = -(3 gamma a^2/(2 H Q)) W (k.N) k x N, using HQ = sqrt K/p^3
(program). Here s is the specific spin; the factor nu of the total
spin cancels.

## 4. The three scalar rates

At c = 0, m.(k x N) = y exactly (program: k x N = (0, 0, y)).
Hence from ds/dchi:

* dH/dchi = -m.ds/(rho dchi) = (2 a0 p^3/rho) W x y,
* d log H/dtheta = 2 a0 p^3 W x y/(rho H) = (2 a0/(rho sqrt K)) p^4 W x y
  = (3 nu/2) p^4 W x y (program: 2 a0/(rho s) = 3 n/2),
* dC = -(rho + C/H) dH with C/H = O(p^2), so
  dC/dtheta = -2 a0 p^3 W x y (1 + O(p^2)) = -2 a0 p^3 W x y + O(p^5),
* l^2 = 1 - c^2 gives dl^2 = -2 c dc by differentiation.

## 5. What is not shown, exactly

**J3 (remainders).** The following are each relative O(p) to O(p^2)
to the leading terms, so they sit inside the O(p^5) in the statement,
but I have not bounded them with constants:

* inner |b| = O(p^2) changes the quadrupole by relative O(p^4);
* c = O(p) tilts k out of the plane: the field gains a component along
  m of relative size c, and (k.N)^2 = l^2 x^2 gives relative O(c^2);
* octupole: relative a |b|/R = O(p^4);
* hexadecapole: relative a^2/R^2 = O(p^4);
* changes of Q and H inside a circuit: relative O(p^4) (section 4).

The note's hand join says that changes in |s| due to b are O(p^7).
This leaf does not prove that either. It is the note's J.

**J3 since 2026-12-18 (read, J3').** (a) The first, third and fourth
bullets are h22-spin's J3 (its md: the inner quadrupole mean is circular
up to relative O(|b|^2), the octupole and the hexadecapole are relative
O(p^4)). (b) c = O(p) is h22-spin's J5; with |c| <= cc p the part along
m has relative size at most cc p and no torque about m, and
1 - l^2 = c^2 <= cc^2 p^2
(checked). (c) dH/dchi = (2 a0 p^3/rho) u with u = eta^3 a^2 l^2 W x y
(section 4 with h22-spin's (S) and h332's prefactor), |u| <= 2 for p
small (|W x y| <= 1 checked, eta^3 a^2 <= 2 by h22-spin's checked J2,
l^2 <= 1), and dtheta/dchi = 1 - Omega with |Omega| <= 1/2, so
|dH/dtheta| <= 8 a0 p^3/rho (checked). h332's mean value step (`lasts`)
over theta in [0, 2 pi] gives |H1 - H0| <= 2 pi 8 a0 p^3/rho; with
H0 >= sqrt K/(2 p) that is relative 32 pi a0 p^4/(rho sqrt K), and Q
moves by at most three times that (checked). (d) No other term of order
p^4 acts: after the normal form (h22-spin's J1) the interaction is <Psi>
up to relative p^6, and <Psi> is the multipole series of (a). (e) A
relative O(p) on the p^4 terms of d(X,Y1)/dtheta and a relative O(p^2)
on the p^3 term of dC/dtheta are O(p^5).

**J5 (a condition on how the lemma is used).** The note uses
dC/dtheta inside D0 C = p^4 [T + O(p)], where D0 C divides a circuit
integral by 2 pi a0 p^3. To get the error O(p^5) in D0 C, the
remainder in dC/dtheta must be O(p^8). The bare statement
"dC/dtheta = -2 a0 p^3 W x y + O(p^5)" gives only O(p^2) in D0 C,
which is **larger** than the p^4 term wanted. It is true, but not
enough for the step "the frozen mean is zero, so the torque comes
from the variation". Three things are needed instead:

* the relative-p^2 factors (C/(rho H), a^2, l^2, p^2 Q) are circuit
  constants plus a variation of relative size p^4, so that the
  constant parts multiply W x y and have mean zero;
* the p^4 variations are not negligible. They give terms of order
  p^3 * p^4 = p^7 in dC/dtheta, which is exactly the order of T. They
  are the "corrections proportional to p^4 times the integral of
  W x y" that note 183 (3) keeps, and they are accounted there;
* what is left after those is O(p^8). This is the real content of J5.
  The O(p^5) remainder in d(X,Y1)/dtheta is enough for this (it
  gives p^3 * p^5 = p^8).

The note does not spell this out. It is the sorry
`the_p2_relative_corrections_to_dC_are_frozen_constants...`.
(An earlier draft of this file said the leftover is O(p^3 * p^4),
"the order that (4) uses". That is T itself, not a leftover.)

**J3 and dC/dtheta.** The bullets of J3 are neglected in d(X,Y1)/dtheta,
where they cost at most O(p^8). In dC/dtheta they are not negligible
for D0 C. The inner b effect (relative p^4), the octupole (relative
p^4, via b) and the hexadecapole (relative a^2/R^2 = p^4, which the
list above omitted) each enter the torque at p^3 * p^4 = p^7. These
are the three H24 terms of note 183. This leaf does not treat them.
It proves only the O(p^5) bound for dC/dtheta.

**What was checked independently (derivation by hand, this review).**
J1 holds as stated. The ring potential has sign + and factor 1/4
(average of P2 over a ring is P2(0) P2(cos psi) = -P2/2). The rate
de/dt = (a x h + v x (r x a))/K follows by differentiating
e = v x h/K - r_hat with dv = a dt. The torque -k x dU/dk with
U = gamma nu a^2 (3 (k.N)^2 - 1)/(4R^3) gives 2 a0 p^3 W as stated.
The power count (K nu/4 times K/H^4 = nu/(4 Q^2), and 1/Q^2 = p^4)
and the sign of the frame terms (dX = dA.f + Omega Y1) are also
right. These are still hand joins, not program output.

## 6. Corrections to the statement

* "outer correction acceleration ... to relative order 1/R^2" is
  misleading. T1, T2 is the **leading** perturbation, the quadrupole.
  There is no relative-1/R^2 correction in the formula. The next terms
  (hexadecapole, small as in J3) are not used.
* The phrase "outer expansion of the averaged inner quadrupole"
  is exact only at c = 0. For c = O(p) the error is O(p) relative.
* The remainder in d(X,Y1)/dtheta is O(p^5) as stated. The remainder
  of dC/dtheta needs the extra property J5 to be usable.

## 7. Smaller statements this reduces to

1. (J3) Uniform bounds with explicit constants on the neglected terms
   listed in section 5, on the compact band of note 183.
2. (J5) Each relative-p^2 scale factor in (3) of the note equals its
   circuit mean plus the p^4 variation that (3) keeps, with remainder
   O(p^8) in dC/dtheta.
3. The note's hand join: no other p^4-order correction acts inside a
   circuit (changes of |s| due to b are O(p^7)).

Algebra (sections 2, 3 and 4) is proved by the program. Since
2026-12-18 statement 1 is called (J3'); the one sorry of its own that
`--sorries` lists is statement 2.
