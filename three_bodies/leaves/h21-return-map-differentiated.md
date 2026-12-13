# h21-return-map-differentiated

Leaf of H21 in [LEAF_B.md](../../LEAF_B.md), for the last paragraph of
section 1 of [note 183](../notes/183-b-polar-torque.md).
Program: [h21-return-map-differentiated.chem.py](h21-return-map-differentiated.chem.py).

## Verdict

**proved-conditional, after correcting the statement.** (Adversarial
check: one gap fixed. The action coordinate must be the scaled one,
t = (I-1)/p^2 of note 184, not the raw change of I. See section 7a.) The lemma begins
"after h21-equivariant-normal-form". It rests on two properties of that
normal form, and only on them: N1, the truncated Hamiltonian is a
polynomial in p whose coefficients are smooth through p = 0, and N2, the
remainder has C^9 bounds. Both are sorries in the program and both are
statements of the sibling leaf, where N1 is its unchecked join J6. Every
other step is shown here, by program or by hand.

This version goes further than the first attempt in four ways.

1. Its premise P3, the compact regular domain, is **proved**. It follows
   from the band of note 183 through two exact Kepler identities, and it
   holds for all time of the truncated flow, not only for one revolution.
2. Its premise P1 was **false as written**, in the rows of u and v.
   The correct form is proved from N1 by one structural fact: the Kepler
   part of E moves no slow variable (section 4).
3. Its premise P2 is reduced to N2, with the fixed loss kappa = 5.
4. Its claim S3 and its "Pi_j is free of D for j < 9" were **false in the
   chart**. In the scaled variables u and v the p^12 term costs p^7 per
   revolution, not p^9. The statement's own numbers (p^9 in spin, p^10 in
   scaled outer variables) are right, and p^7 is still below every
   retained term and every stated error of (2) of note 183.

## Joins made by reading (no program checks them)

* J1. The setting and band of note 183 section 1: the units, the
  definitions of p, C, v, sigma, the band 0 < b0 <= -B/p^2 <= b1 < K/2,
  and the normal form (1). Not rederived.
* J2. The outer vectors of note 95: h = Y x V, A = V x h/K - N,
  B = |V|^2/2 - K/R. The program checks the two identities of note 95
  line 112 in the orbit plane. That they are the vectors of note 183
  is read.
* J3. The section chart of note 184 section 3: fixed E, L, quotient by
  rotation about L by holding g fixed, the spin triangle, a regular inner
  longitude, |A| from energy. Read there, used in section 3 below. The
  smoothness of the regular inner longitude at the circle is taken from
  note 184.
* J4. The scaled outer bracket is (p/rho) times the standard one, and
  rho B = rho p^2 B~ in scaled variables. Read from note 183 and the
  sibling leaf (its J2).
* J5. Inner Kepler brackets of the eccentricity vector are of order one
  (the Laplace-Runge-Lenz algebra). Used only for the example in
  section 6. From memory.
* J6. Smooth dependence of ODE solutions on initial data and parameters,
  the implicit function theorem, Taylor's formula, Gronwall. Standard,
  from memory. No source read.
* J7. The in-circuit rate dC/dtheta = -2 a0 p^3 W x y + O(p^5) of note 183
  section 3. Used only to show that P1 of the first attempt is false.

## Sources

* Note 183: sections 1 to 3 read in full. It holds the statement.
* Note 184: section 3 (lines 150 to 210) read. It gives the section
  chart and the remark on three powers per lambda derivative.
* Note 95: lines 100 to 120 read (the two exact identities).
* Sibling leaf h21-equivariant-normal-form.md: its joins section read.
* No outside source read. Nothing rests on an outside source.

## 1. The statement, corrected

As given: the one-revolution map of (u1,u2,X,Y1,phi,C) exists, is smooth,
has a Taylor expansion in p with C^m-bounded coefficients, D and the
remainder cost O(p^9) in spin and O(p^10) in scaled outer variables, and
the true map is O(p^N) close to the truncated one in C^8.

Four phrases need care.

**(a) The variables are redundant.** At fixed E, L and I the section is
four-dimensional (12 phase dimensions, minus 3 for L, 1 for the rotation
about L, 1 for E, 2 for I and lambda, 1 for the section). phi is the
angle of (X, Y1), and |A| is fixed by energy (section 3). So the chart is

    z = (u1, u2, phi, v),     v = (C - sigma p)/p^2,

as in note 184. (X, Y1) = |A|(cos phi, sin phi) is a smooth function of z.
The Taylor and C^m claims hold in v. In the raw C each derivative costs
p^-2. The energy parameter enters smoothly and may be kept as a fifth
coordinate that the map fixes.

**(b) The slow field is not p^3 small in every row.** In slow time the
field is p^3 F(zeta; p) before scaling. After division by p^2 the rows
of u and v are p times a smooth function, and the row of phi is p^3 times
one. This is enough for everything the lemma claims. That the net change
per revolution of u is O(p^3) and of v is O(p^5) is the content of (2)
(H22, H23). It is not part of this lemma.

**(c) The true map is a skew product** on (z, j, lambda), where j is the
change of the scaled action t = (I-1)/p^2 of note 184 (not of I itself,
see section 7a) and lambda the inner longitude. The claim is
Z = Pi(z; p) + O(p^N) and J = j + O(p^N) in C^8 as functions of all of
(z, j, lambda). The lambda component is the fast angle. It is not claimed.

**(d) The p^12 term.** Its costs are p^9 in spin and in b, p^10 in scaled
outer variables, as stated. In the chart that is p^7 in u and v, and p^9
in phi.

Corrected statement. Fix a band D0: b0 <= -B/p^2 <= b1 as in note 183,
|u| <= U, |v| <= U. Assume N1 and N2. Then for p small:

* (A) The return map Pi(z; p) of the truncated system to theta = 0 exists
  on D0, is C^infinity in (z, p) through p = 0, and Pi = id + p M with M
  smooth. For each m and M0 it has a Taylor expansion of order M0 in p
  with coefficients bounded in C^m.
* (B) The p^12 term changes Pi by O(p^7) in C^m in the rows of u and v
  and O(p^9) in the row of phi. So the Taylor coefficients Pi_j with
  j <= 6 do not depend on D. These bounds are sharp under what is
  stated about D.
* (C) For each N there is an order n of (1) such that the true return
  map satisfies the skew-product bounds of (c) with error C_N p^N.

## 2. The compact regular domain (was P3; now proved)

Write beta = -B/p^2, H = |h| and eta = p H/sqrt(K).

Step 1. Two exact identities of outer Kepler (note 95 line 112). In the
orbit plane, with A = V x h/K - Y/R,

    R (1 + A.N) = H^2/K = Q,         |A|^2 = 1 + 2 B H^2/K^2.

Program: `osculating_conic_radius`, `eccentricity_from_energy`. So
|A|^2 = 1 - 2 beta eta^2/K (`eccentricity_in_band_variables`).

Step 2. eta is near one. The definition of C and |L| = rho sqrt(K)/p
give rho^2 H^2 + 2 rho C H = |L|^2 - 1. Multiplying by p^2/(rho^2 K),

    eta^2 + 2 t eta = 1 - q,   t = p C/(rho sqrt K),   q = p^2/(rho^2 K).

Program: `scaled_definition_of_c_gives_the_eta_equation`. If |t| and q are
at most eps <= 1/8, then eta < 2 and |eta^2 - 1| <= 5 eps
(`scaled_outer_spin_is_near_one`). On D0, |C| <= sigma p + U p^2, so
eps = O(p). Also eta is a smooth function of (p C, p^2) with eta = 1 at
p = 0, as the positive root of the quadratic.

Step 3. The band gives the domain. If 0 < b0 <= beta <= b1,
|eta^2 - 1| <= d < 1 and 2 b1 (1 + d) < K, then

    0 < 1 - 2 b1 (1+d)/K <= |A|^2 <= 1 - 2 b0 (1-d)/K < 1.

Program: `band_gives_eccentricity_strictly_inside_zero_one`. Since
b1 < K/2 strictly, d = 5 eps works for p small. So
0 < a0 <= |A| <= a1 < 1 with a0, a1 depending only on the band. The lower
bound makes phi a smooth coordinate. The upper bound gives

    W = 1 + X x + Y1 y >= 1 - a1 > 0

(`conic_factor_is_bounded_below`, a Cauchy-Schwarz step), so the outer
radius R = Q/W lies between two multiples of Q, and Q = K eta^2/p^2.

Step 4. The band persists. In the truncated system E and I are fixed, so

    rho p^2 beta = -rho B = -(E + 1/(2 I^2)) - <Psi> + p^12 D.

<Psi> and p^12 D are O(p^6) by N1, so beta changes by O(p^4) over **any**
time of the truncated flow. A band with margin at the start stays inside
the band with half the margin for all time, once p is small. For the
true system I moves by O(p^(n-3)) per unit slow time, which is far below
this over one revolution. So the hand join named in the task is shown,
given the band of note 183 at the start.

## 3. The chart is smooth through p = 0

Let zeta be the coordinates of the sibling leaf: inner Cartesian (q, u)
(regular at the circle), spin s, scaled outer (Y~, V~) = (p^2 Y, V/p).
Each slow quantity is a smooth function of (zeta, p):

* b and |s| = I sqrt(1 - |b|^2): smooth in the inner variables.
* k = s/|s|, m = Y~ x V~/|Y~ x V~|, c = k.m, and the frame f, g, i where
  l = sqrt(1 - c^2) >= 1/2. Here c = O(p) on D0 (note 183, c = sigma p +
  p^2 v + O(p^3)).
* C = |s| c + p(|s|^2 - 1)/(2 rho H~), H~ = p H = |Y~ x V~|. This follows
  from |L|^2 = |s|^2 + rho^2 H^2 + 2 rho |s| H c and the definition of C.
  This form is smooth at p = 0, unlike the defining fraction.
* A, X = A.f, Y1 = A.g, phi = arg(X + i Y1) (smooth as |A| >= a0), theta.

The inverse is the chart of note 184 section 3 (J3). Given
(z, theta, lambda, I, E, p): c from C (the derivative of C in c is
|s|, near one); eta and H from step 2; b = p^2(u1 i + u2 g); |A| from
energy, |A|^2 = 1 - 2 beta eta^2/K, where beta solves the energy relation
of step 4 by the implicit function theorem (the <Psi> term is O(p^4)
after division by p^2, so it is a small smooth perturbation); A from |A|
and phi; N from theta; R = Q/W; the outer velocity from (A, h, N) by
Kepler; L from the spin triangle with g held fixed. Every step is smooth
in its inputs and in p, on D0 and for p small, because l, eta, W and |A|
are bounded away from zero there. So zeta = Phi(z, theta, lambda, I; p)
with Phi smooth through p = 0 and all derivatives bounded.

## 4. The slow field (was P1; corrected and proved from N1)

N1. The truncated Hamiltonian is

    E_tr = -1/(2 I^2) + rho B - sum_{w=6}^{n-1} p^w E_w(zeta; p),

with E_w smooth in (zeta, p) through p = 0, independent of lambda and
rotation invariant. The p^12 D term is one of the E_w. (Sorry.)

**Key fact: the Kepler part moves no slow variable.** The flow of
-1/(2 I^2) is the inner Kepler flow. It keeps b and s. The flow of rho B
is the outer Kepler flow. It keeps h and A. So it keeps m, and it keeps
s, k, c, C and the frame f, g, i. Hence for every slow quantity
Zq in {b, C, A.f, A.g, phi},

    {Zq, -1/(2 I^2) + rho B} = 0.

Only theta and lambda move under the Kepler part.

Now the slow time s = p^3 t. The brackets of zeta are of size one in the
inner variables and spin, and of size p/rho in the scaled outer ones
(J4). So

    dZq/ds = p^-3 {Zq, E_tr} = p^3 F_Zq(zeta; p)   (b, C, frame),
    dA/ds  = p^4 F_A(zeta; p),

with each F smooth in (zeta, p). In the chart, by section 3,

    du/ds   = p   F_b~(z, theta; p),
    dv/ds   = p   F_C~(z, theta; p),
    dphi/ds = p^3 F_phi~(z, theta; p),

all smooth through p = 0 and independent of lambda (E_w are). The angle:

    dtheta/ds = p^-3 (H/R^2)(1 + O(p^3)) = Theta(z, theta; p),
    Theta = sqrt(K) W^2/eta^3 + p^3 (smooth),

since H/R^2 = H W^2/Q^2 = K^2 W^2/H^3 = p^3 sqrt(K) W^2/eta^3, and the
frame and N move by O(p^6) per unit physical time under the E_w.
By section 2, Theta >= sqrt(K)(1 - a1)^2/8 - C p^3 > 0 (eta < 2). This is
the transversality of the section theta = 0, now proved.

**Why the first attempt's P1 was false.** It asked dz/ds = p^3 G~ in
every row. Note 183 section 3 gives dC/dtheta = -2 a0 p^3 W x y + O(p^5)
inside a circuit (J7), so dv/dtheta = -2 a0 p W x y + O(p^3). Its circle
mean vanishes, but the field itself is of size p, not p^3. The net
p^5 change of v per revolution comes from averaging, which is (2), not
the size of the field. Pi = id + p^3 M is therefore not a consequence of
this lemma. Pi = id + p M is.

## 5. Theorem A: the return map exists, is smooth, has a Taylor expansion

Use theta as the independent variable:

    dz/dtheta = g(z, theta; p) = (p F_b~, p F_C~, p^3 F_phi~)/Theta,

C^infinity on D1 x S^1 x (-p0, p0), where D1 is D0 with margin, and
|g| <= G p. A solution from D0 at theta = 0 stays in D1 up to 2 pi once
2 pi G p is below the margin. The band coordinate beta stays in the band
by section 2, step 4. So

    Pi(z0; p) = z(2 pi; z0, p)

exists. It agrees with the first return in slow time: the return time
solves theta(s*) = 2 pi, and the s-derivative there is Theta > 0, so s*
is smooth by the implicit function theorem (J6).

By smooth dependence on initial data and parameters (J6), Pi is
C^infinity on D0 x [0, p0). Derivatives of every order are continuous on
a compact set, hence bounded. Since g = p g1 with g1 smooth,
Pi(z; p) = z + p M(z; p) with M smooth, by writing
Pi - id = integral of g and dividing by p (Hadamard's lemma in p).

Taylor in p with integral remainder:

    Pi(z; p) = sum_{j < M0} p^j Pi_j(z) + p^M0 R_M0(z; p),

with Pi_j = (1/j!) d^j Pi/dp^j at p = 0 and R_M0 bounded in C^m on D0 for
each m. Pi_0 = id. The Pi_j solve the variational hierarchy of the
theta-equation, so they are computable from the Taylor coefficients of g.

## 6. Theorem B: the p^12 term (was S3; corrected)

D is one of the E_w with w = 12. Its share of the field is, by section 4,
p^-3 times p^12 times the bracket, so

* spin and b: p^9 per unit slow time; scaled outer variables: p^10.
  These are the statement's numbers. Program: `d_term_in_the_slow_chart`.
* u = b/p^2 and v = (C - sigma p)/p^2: p^7. phi through the frame
  (k moves by p^9): p^9.

Over one revolution (theta runs over 2 pi, Theta bounded below) the same
powers bound the change of Pi in C^m. This is Gronwall on the
theta-equation with a perturbation p^7 g_D in the u, v rows and p^9 in the
phi row (the same estimate as section 7 with no lambda loss). So

    Pi_with_D - Pi_without_D = O(p^7) (u, v rows), O(p^9) (phi row),

and Pi_j for j <= 6 does not depend on D (j <= 8 in the phi row).

Against (2): the stated errors per revolution are Delta O(p) = p^4 in u,
Delta p^4 O(p)/p^2 = p^6 in v, Delta O(p^3) = p^6 in phi. D gives
p^7, p^7, p^9: below each, by p^3, p and p^3
(`d_term_is_below_the_stated_errors_of_2`). So note 183's sentence "these
errors are smaller than the terms retained below" is true in the chart.

**The p^7 is sharp under what is stated about D.** Note 183 says only
that D is smooth, rotation invariant and free of lambda. Take
D = (b.N) f(R~) with f smooth and positive, R~ = p^2 R. It has those
properties. By J5, {b, b.N} = (s x N)-type, of size one when N is not
along k. Then db/dt = p^12 O(1) and, over a revolution of length p^-3,
b moves by p^9 times the outer mean of f(R~)(k x N), which is a nonzero
multiple of k x A for suitable f when |A| >= a0. So u moves by a nonzero
multiple of p^7. A p^9 bound in u would need D to be even in b, which is
not stated. The first attempt's S3 ("p^9 in u") is therefore not
available, and its claim "Pi_j is free of D for j < 9" fails in u and v.

## 7. Theorem C: the true map against the truncated map (was P2)

N2. The remainder of (1) is O(p^n) in C^9 in zeta, uniformly on a
smaller domain, for each fixed n. (Sorry. It is the sibling leaf's
section 4.)

The true field in slow time and in the chart. The remainder has the
same bracket sizes as the E_w, and the chart has bounded derivatives
(section 3). The change to slow time costs p^-3 and the division by p^2
in u and v costs p^-2. Derivatives in z do not lose: d/du = p^2 d/db and
d/dv = p^2 d/dC. So with Y = (z, j), j the change of t = (I-1)/p^2 (section 7a),

    dY/dtheta      = (g, 0) + eps r(Y, lambda, theta; p),
    dlambda/dtheta = p^-3 w(Y, theta; p) + eps r_lambda,
    eps = p^(n - 5),    r, r_lambda bounded in C^9,

so kappa = 5. Here w = I^-3/Theta + O(p^3) is smooth. The term
{z, H0 + rho B} still vanishes, since the Kepler part is the same.
The truncated field g depends on j smoothly (through I in E_w).

Claim. For k <= 8 and eps p^-24 <= 1, the k-th derivatives of Y - Y0 in
the initial data (z, j, lambda), where Y0 solves the system with
eps = 0, satisfy d_k <= C_k eps p^(-3k) on [0, 2 pi].

Proof, by induction on k.
(i) lambda(theta) = lambda0 + integral of p^-3 w + eps r_lambda. Its
derivatives of order i >= 1 in (z, j) are O(p^-3) times derivatives of Y
of order <= i (and products of lower ones), and its derivative in
lambda0 is 1 + O(eps). (ii) By Faa di Bruno the k-th derivative of
r(Y, lambda(theta), theta) has worst term (d_lambda^k r)(d lambda)^k,
of size p^(-3k). So the forcing has k-th derivative at most
C eps p^(-3k) when lower derivatives of Y are bounded. (iii) The
equation for d^k (Y - Y0) is linear with coefficient d_Y g + eps d_Y r +
eps p^-3 O(1), bounded once eps p^-3 <= 1. Its forcing is the
difference of coefficients times d^k Y0, controlled by d_0, ..., d_(k-1),
plus the term of (ii). Gronwall on [0, 2 pi] gives
d_k <= C(d_0 + ... + d_(k-1) + eps p^(-3k)). At k = 0, d_0 <= C eps.
The induction closes with constants depending on k <= 8 only.

The return time is the same theta = 2 pi in both systems, since theta
is the independent variable in both. So the true return map is

    (z, j, lambda) -> (Z, J, Lambda),
    ||Z - Pi(z; p)||_C8 + ||J - j||_C8 <= C eps p^-24 = C p^(n - 29).

Given N, take n = N + 29 (`remainder_budget_with_kappa_five`, for
N = 4, 8, 12; the rule is plain addition). In Pi, j is held as a
parameter: Pi(z; p) means the truncated map at t = t0 + j, which is
smooth in j (section 7a).

The p^-3 loss per derivative is the one in note 184, now with the
fixed extra loss kappa = 5 computed: three powers for slow time and two
for the chart. Note 184 says "a fixed additional power". It is five.

## 7a. Correction found in review: j must be the scaled action

The first draft took j as the raw change of I. That is wrong for C^8
bounds. At fixed E the energy relation of section 2, step 4, reads
rho p^2 beta = -(E + 1/(2 I^2)) + O(p^6), and |A|^2 = 1 - 2 beta
eta^2/K. So d beta/dI = O(p^-2), and the field g, which depends on |A|
through W, has d g/dI of size p * p^-2. Each derivative in raw j loses
p^2 that section 7 did not count. The fix is the coordinate of note 184,
t = (I-1)/p^2, with E = -1/2 + p^2 e. Then beta = (t - e)/rho + O(p^2)
is smooth in t with bounded derivatives, E_w are smooth in I = 1 + p^2 t,
and d/dt = p^2 d/dI is no worse. The true drift of t per unit theta is
p^-2 times that of I, (p^(n-3))/p^2 = p^(n-5), the same eps as in
section 7. In w the dependence on t is p^2 smaller. So section 7 goes
through unchanged with j the change of t, and kappa = 5 stands. With raw
j the claim would need 16 more powers (two per derivative, eight
derivatives). The sign and constants of beta in t are read from note 184
line 72 (hand join, with J1 and J3).

## 8. What is left, and what is not claimed

Sorries in the program (`--sorries` lists exactly these two):

* N1 `truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients`:
  the sibling leaf's normal form with smooth p-dependence. In the
  sibling leaf this is its join J6 (analyticity of the multipole series
  in p), assumed and not checked there.
* N2 `remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables`:
  the sibling leaf's section 4, proved-conditional there.

Hand steps, not checked by a program: sections 3 to 7 (the chart, the
key fact, the ODE and Gronwall arguments, the example of section 6).
They rest on J3 to J7.

The program: `uv run chemlean` reports 12 theorems, 10 resting on
assumptions (the identities, the bounds and the exponent counts, each
proved for every case under its `given`) and 2 on sorry.

Not claimed: anything about the lambda component, any iterate of the
true map, and the orders of (2). Pi = id + p^3 M, and Pi_1 = Pi_2 = 0,
are consequences of (2), not of this lemma.

## 9. Consequence for H3 and H4

H3 and H4 may treat Pi as a smooth map of the four-dimensional chart
z = (u1, u2, phi, v) (energy fixed), smooth in p through zero, with
derivatives of every fixed order bounded. They may drop D from Pi_j for
j <= 6. They may replace the true return map by Pi with error p^N in C^8,
as a skew product over lambda and with j as a parameter, for one
revolution. Iterating needs the count of section 7 redone for the
iterate. The persistence of the band in section 2, step 4, holds for
the truncated flow over all time, which may help H4.
