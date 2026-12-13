# r2-g4. The area density in the chart (lambda, r) has one sign and size p^5

Status: **proved-conditional** on the density formula D and the loop
identity S of note 184 sec 4 (read, not re-derived), and on the three
estimates R1 to R3 of
[h43-herman-normal-form](h43-herman-normal-form.md) (read there, not
re-derived here). Serves
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md),
gap G4. Nothing is machine checked except scalar steps.

## Joins made by reading (no program checks these)

* D. On the invariant graph M = {z = h(lambda,t)} the restriction of
  the invariant two-form, in the chart (lambda,t), is
  2 pi p^2 (1 + eta(lambda,t)) dt^dlambda, with ||eta||_{C^0} <= C p^J'
  for some J' > 0, on 2d <= t <= 5d. Source: note 184 sec 4 ("the
  pairing on dt, dlambda ... is exactly p^2 times 2 pi ... the graph
  error costs o(p^2)"). **Read. Not re-derived.** Orientation: I read
  the pairing omega(d_t, d_lambda) as the positive number
  2 pi p^2 (1+eta). The note says "pairing on dt, dlambda" and I take
  that order.
* S. The graph map preserves the integral of the section primitive over
  every loop (note 184 sec 4, first paragraph). Read.
* R1 to R3, and the chart. As in h43-herman-normal-form, sec 1 to 4:
  W = p^3 omega~ = a(t) + b(lambda,t); W_t = Omega0'(t) + o(1) uniformly
  (a' tends to Omega0' by R2, b_t = O(p^K) by R1 and R3);
  r = W/p^3 - n - gamma0; the strip |r| <= 2 lies in 3d < t < 4d; the
  inverse is t = T(lambda,r), a C^5 map. Read from that leaf.
* Plane topology: two disjoint essential simple closed curves in the
  strip bound a region of positive area. Named `sorry`.

Sources, read status. Note 184 sec 3, 4: read. h43-herman-normal-form:
read in full. Notes 185 sec 4 (for R2): read only through the h43
leaf's quotation of it. Herman's theorem: not used here.

## 1. Statement

Take p small enough, depending on d. Let M, W, r, T be as above and put

    c = 2 pi p^2 (1 + eta),     |eta| <= 1/2 on the band (J' > 0, p small).

**Claim.** In the chart (lambda,r) on |r| <= 2 the restricted two-form is
a(lambda,r) dlambda^dr with

1. (Formula, exact) a = -c T_r = 2 pi p^2 (1+eta) p^3 / (-W_t)
   = 2 pi p^5 (1+eta) / |W_t|, all at (lambda, T(lambda,r)).
2. (Sign) W_t < 0, so a > 0 everywhere on the strip.
3. (Size) a = 2 pi p^5 (1 + o(1)) / |Omega0'(T)|, uniformly. Moreover
   there are m', M' > 0 depending on d only with
   m' p^5 <= a <= M' p^5 on |r| <= 2.
4. (Stokes) The factor p^5 does not enter the Stokes contradiction.

A note on orientation. With the form written as c dt^dlambda, the
coefficient of **dr^dlambda** is c T_r, which is negative. The
coefficient of **dlambda^dr** is minus that, which is positive. The task
text wrote a = c T_r as the coefficient of dlambda^dr. That is the
opposite sign with the orientation I read. It does not matter for the
use: in both readings the coefficient has one fixed sign, and Stokes
needs only that. I state the sign for dlambda^dr as in part 2.

## 2. Proof of part 1 (the exact formula)

The chart Psi(lambda,t) = (lambda, r(lambda,t)) is a diffeomorphism of
the window onto the cylinder (h43 sec 3). Its inverse is
(lambda,r) -> (lambda, T(lambda,r)), and on M we then have
t = T(lambda,r), z = h(lambda, T(lambda,r)). The pullback of a form on M
to the (lambda,r) chart is the pullback by this inverse of its
expression in (lambda,t). For the form c dt^dlambda:

    dt = T_r dr + T_lambda dlambda,
    dt^dlambda = T_r dr^dlambda + T_lambda dlambda^dlambda = T_r dr^dlambda.

No second term arises: dlambda^dlambda = 0. So the lambda-slot of the
chart carries no correction (scalar step
`the_pairing_in_the_new_chart_is_minus_T_r_times_the_old_one`, the same
fact as a 2x2 determinant with the second column (0, T_r)). Hence

    c dt^dlambda = -c T_r dlambda^dr,     a = -c T_r.

By the definition of r, r_t = W_t / p^3 at fixed lambda, so

    T_r = 1 / r_t = p^3 / W_t     (scalar step
    `the_slope_of_T_in_r_is_p_cubed_over_W_t`).

Therefore a = -c p^3 / W_t = 2 pi p^5 (1+eta) / (-W_t)
(scalar step `the_density_is_positive_and_equals_two_pi_p_fifth_...`).
Everything is evaluated at t = T(lambda,r). The regularity: T is C^5, so
T_r is C^4; eta is only C^0 by D (the form restricted to a C^5 graph is
C^4, but only the C^0 size of eta is claimed). This is enough: Stokes
(sec 5) integrates a over a region and needs a measurable bounded
density, and the exactness comes from the primitive, not from a.

## 3. Proof of part 2 (sign)

By h43 sec 3: a' + b_t = Omega0'(t) + e with |e| <= m_d/4, where
Omega0'(t) = -(3/2) K (rho/2)^(3/2) t^(-5/2) is negative with modulus
between m_d and M_d on [2d,5d]. So W_t = Omega0' + e satisfies
-W_t >= 3 m_d / 4 > 0 and -W_t <= M_d + m_d/4 (scalar step
`the_slope_of_the_period_has_one_sign_on_the_strip`; the program takes the
upper bound M as an unknown, so it covers the true M_d, about 9.9 m_d). The sign of Omega0' is read from
Omega0 = K (rho/(2t))^(3/2), decreasing in t, by hand. So W_t < 0
everywhere on the strip, for every lambda, and p small. With 1+eta >= 1/2
the factor (1+eta) is positive. Hence a > 0. In particular a does not
vanish and does not change sign on the whole cylinder |r| <= 2.

## 4. Proof of part 3 (size)

Lower and upper bounds. Put w = -W_t, so 3 m_d/4 <= w <= M_d + m_d/4 =: M''.
With |eta| <= 1/2 (scalar step `the_density_is_between_two_multiples_of_p_fifth`):

    pi p^5 / M''  <=  a  <=  4 pi p^5 / m_d,

so one may take m' = pi / M'' and M' = 4 pi / m_d, with m' p^5 <= a <= M' p^5.
(Check: upper: 2 pi (3/2) / (3 m_d/4) = 4 pi / m_d. Lower: 2 pi (1/2)/M''
= pi / M''.) These depend on d only, through m_d, M_d, and not on p or on
(lambda, r). They hold on the whole strip |r| <= 2, since T stays in
3d < t < 4d there and the bounds of h43 hold on 2d <= t <= 5d.

Asymptotic form. By R2 (a' tends to Omega0' in C^0) and R1, R3 (b_t is
O(p^K)), W_t(lambda,t) = Omega0'(t) + o(1) uniformly on the band. As
|Omega0'| >= m_d, |W_t| / |Omega0'(t)| -> 1 uniformly. With eta -> 0
uniformly (D, J' > 0), a = 2 pi p^5 (1 + o(1)) / |Omega0'(T)|.

A remark that goes slightly beyond the task, **marked as a consequence
of the read joins and not independently checked**. On |r| <= 2 the
point T differs from t* = 7d/2 by at most delta = 4 p^3 / mu (h43 sec 3,
mu = m_d/2), and Omega0'' is bounded on the band. So Omega0'(T) =
Omega0'(t*) + O(p^3). Hence

    a = [2 pi p^5 / |Omega0'(t*)|] (1 + o(1)),

with the same o(1) as above: the density is constant to leading order,
and its non-constancy is the sum of three small pieces: the O(p^3) shift
of T, the o(1) of R2 (whose rate is not stated in h43), and eta.
So the sentence of h43 sec 7, "a positive smooth density, but not
constant", is true but weak. It can be strengthened once R2 comes with a
rate. This is not needed for G4.

## 5. Part 4: the Stokes step does not see p^5

The use is note 184 sec 4. Let gamma be a smooth simple essential curve
in |r| < 1 and f the graph map, with image f(gamma) in the strip (phi
small in C^4, h43 part 3). Suppose gamma and f(gamma) are disjoint.
They bound an annulus A in the strip. [Positive area of A: named
`sorry`, plane topology; a point outside the strip is joined to an end of
the cylinder without meeting either curve, so A lies in the strip.]

By S, the integral of the primitive alpha over f(gamma) equals the
integral over gamma. By Stokes on A (with the orientation by the
boundary), the integral of d alpha = a dlambda^dr over A equals the
difference of the two boundary integrals, so it is zero. But by parts 2
and 3,

    integral over A of a dlambda^dr  >=  m' p^5 Area(A)  >  0,

where Area(A) is the Lebesgue area in (lambda,r) and the inequality
uses that a has one sign and a >= m' p^5. Contradiction, so gamma meets
f(gamma): the intersection property in the chart (lambda,r).

The factor p^5 is a positive constant for each fixed p and multiplies
both sides of the statement "the integral is zero". It cannot turn a
strictly positive number into zero (scalar step
`the_factor_p_fifth_cannot_change_the_sign_of_the_stokes_integral`).
So the Stokes step needs only: (i) one sign for a, (ii) a >= m'' > 0
with m'' allowed to depend on p, (iii) Area(A) > 0. Part 3 gives more
than (ii) needs, a bound proportional to p^5 uniform in p, which is
useful if one wants the contradiction to hold with a quantitative
margin, such as a bound on how far f(gamma) is pushed from gamma.

One sign is **essential**. If a took both signs, one could have a
region A where the positive and negative contributions cancel, and
the integral would vanish with no contradiction (scalar step
`a_density_of_changing_sign_would_allow_a_zero_integral`). So the sign
claim of part 2 is not a cosmetic point: it is what makes Stokes work.
It is also the one place where the sign of Omega0' (the twist) enters
the area argument, together with its use in the chart.

## 6. What this does for gap G4

* The density in (lambda,r) is exactly a = 2 pi p^5 (1+eta)/|W_t|.
  Not the earlier draft factor p^-1 |Omega0'|.
* Its sign is fixed (positive for dlambda^dr, with the orientation
  above) and its size is between m' p^5 and M' p^5, uniformly.
* If a theorem of Herman type needs an exactly symplectic base form
  dlambda^dr, one would rescale r or change coordinates to flatten a.
  That is not done here. If the theorem needs only the intersection
  property, G4 is closed up to D and S, which are read.

## 7. What is not shown

* D and S are read from note 184 sec 4 and not re-derived. The
  formula "exactly 2 pi p^2" for the pairing of d_t and d_lambda, and
  the claim that the error is o(p^2), are the weakest links, since note
  184 sec 4 states them in two sentences.
* The positive area of an annulus is stated, not proved.
* The o(1) of part 3 has no rate (R2 is quoted without one in h43).
* Part 4 uses that f(gamma) stays in the strip: this is part 3 of h43
  (phi small in C^4), itself conditional on R1 to R3.
* The orientation reading of D (positive pairing on d_t, d_lambda) is
  mine. If the note meant the other order, the sign of a flips and
  nothing else changes.

## 8. What the program checks

`r2-g4-density-one-sign.chem.py` checks the scalar steps named above;
`uv run chemlean` finishes "not finished" with three theorems resting on
`sorry`: the join D with S, the positive area of an annulus, and the
final theorem that depends on both. `--sorries` lists the first two. No
case was replaced by a few cases: each `sorry` stands for the general
statement.
