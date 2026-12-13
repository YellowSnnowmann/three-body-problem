# h41-averaged-closeness-c8

Leaf serving H41 in [LEAF_B.md](../../LEAF_B.md), kind reduction. It
makes precise the sentence of [note 184](../notes/184-b-polar-band.md)
section 3 that starts "For each fixed band the exact map differs by
O_d(p^N) in C^8". Program:
[h41-averaged-closeness-c8.chem.py](h41-averaged-closeness-c8.chem.py).
It overlaps [h21-return-map-differentiated](h21-return-map-differentiated.md)
and goes further in two ways, named in section 1.

## Verdict

**proved-conditional.** Under five named premises R1 to R5, every step
below is shown by hand (a short ODE argument). The premises are the
inputs from H21 and are not shown here. The statement as worded is true
in substance, with these corrections:

1. The loss of three powers is **not** per derivative in the angle
   lambda. The angle-free system does not depend on lambda, so lambda
   derivatives lose nothing. The loss is per derivative in the **slow
   data** (t, z) of the lambda **row** of the flow.
2. The lambda row loses one power more than the slow rows: 3(k+1) = 27
   for k = 8, against 3k = 24. The earlier leaf h21 left the lambda row
   out of its claim. H41 needs it, since F is the map of (lambda, T).
3. No power is lost to the return-time root, if the outer angle theta
   is used as time (section 3). "A fixed number of further powers" for the
   root is then zero. The only further loss, 12 powers, is the scale of
   y in H41 (section 7).
4. "Exact return map" means the return map of the **normalized**
   system, in the coordinates of note 183 (1). It is not the return map
   in the original Jacobi coordinates (R5).
5. The constants and p0 depend on the order n. The order is chosen
   after N. This is the quantifier "for each N there is an order".

## Joins by reading (no program checks them)

- **R1.** The truncated normal form of note 183 (1), in the chart of
  note 184 section 2 (lambda, t, z) and the scaled outer variables, in
  time theta, is a system whose coefficients have C^9 norms bounded
  uniformly in p on a fixed compact domain (section 3 says which
  fields). Note 183 says "smooth bounded coefficients". Read, not
  rederived.
- **R2.** The remainder of (1), written as a vector field in this chart
  and in time theta, has C^9 norm at most C_n p^(n - kappa), with kappa
  a fixed number **independent of n**. Note 183 says "the same error
  estimates hold with any preassigned finite number of derivatives on a
  smaller domain". That kappa does not depend on n is my reading: the
  scalings (p^2 Y, V/p, bracket factor p/rho, slow time p^3) are
  fixed before n. Not shown.
- **R3.** The outer orbit stays in a compact regular domain, with
  0 < a0 <= |A| <= a1 < 1, and the outer angle rate is at least
  theta_min > 0, on a domain W1 that contains the orbit through one
  revolution of every point of W0. Note 183 sections 1 and 2.
- **R4.** In the truncated system t is an exact first integral, and
  the zero z_*(t) of note 184 section 3 is an exact fixed point of the
  angle-free map. Note 183: "Then I is exactly fixed."
- **R5.** The return map used in H41 is that of the normalized system,
  with section theta = 0 in the new coordinates. The canonical change to
  the original coordinates is close to the identity (O(p^6)), but a
  section in one set of coordinates is not a section in the other.
  Note 184 does not say which it means.
- **R6.** Standard ODE facts: variation of constants in the form of
  section 4 (derived there), Faa di Bruno, linear Gronwall. Used from
  memory. No outside source was read.

## Sources

- [Note 183](../notes/183-b-polar-torque.md): read in full.
- [Note 184](../notes/184-b-polar-band.md): read, sections 1 to 4
  (lines 60 to 300), the derivative-count paragraph and the H41 set-up.
- Notes 52 and 89: **not re-read.** Nothing here rests on them beyond
  what notes 183 and 184 quote.
- [h21-return-map-differentiated](h21-return-map-differentiated.md):
  read in full.
- No float run is used. Every number below is an exponent of p.

## 1. What is new against h21

h21 proves Z = Pi(z) + O(p^N) for the slow rows in time theta and leaves
the lambda row out. Here the lambda row is proved too, with its extra
power, and the result is turned into the quantities H41 uses: the frequency
derivatives p^9, and r(x,0) = O(p^N) (section 7).

## 2. The statement, corrected

Let k = 8. Fix a compact domain W0 of the slow chart (t, z) and the
larger domain W1 of R3. Let P_eps be the exact return map of the
normalized system (R5) from the section theta = 0 to itself, on
(lambda, t, z) in R/Z x W0. Let P_0 be the return map after the remainder
of order n is dropped. Then:

> **Claim.** P_0(lambda, t, z) = (lambda + omega(t, z), t, Z(t, z)),
> with omega and Z smooth, and
> ||Z|| bounded, ||D^j omega|| <= C p^-3 for 0 <= j <= 9. For every
> N there are n = N + kappa + 27, constants C_N, p_N such that for
> 0 < p < p_N
>
>     ||P_eps - P_0||_{C^8} <= C_N p^N,
>
> and the slow rows (t, z) of the difference are in fact O(C_N p^(N+3)).

The second sentence of the Claim is read off section 6. With the
slow rows at p^(N+3) we are not claiming a weaker or a stronger result
than the task statement; it is the same statement with the row
by row detail.

## 3. The set-up in time theta

By R3, theta' >= theta_min > 0 for the exact system too (the remainder is
small), so theta is a time. A return to theta = 0 mod 2 pi is the flow
for time 2 pi in theta. This removes the transverse root: there is
no implicit function theorem and no derivative of the return time. R3
and the claim that "transverse" is the same as theta' > 0 are the same
fact as in h21 section 3.

Write x = (lambda, w), with lambda in R (lift) and w = (t, z, theta) in
W1. Here theta is carried as a state variable with theta' = 1 exactly
(for X_0 and for X_eps alike, so Y has no theta component), because the
slow field depends on theta through the outer Kepler motion (note 183
section 1: x = cos theta, y = sin theta). Derivatives are taken in the
initial data on the section theta = 0, that is in (lambda, t, z) only.
In time theta the exact system is

    lambda' = p^-3 ( Lam(w) + eps a(lambda, w) ),
    w'      = V(w) + eps b(lambda, w),                       (3.1)

with a, b 1-periodic in lambda, eps = p^(n - kappa). The factor p^-3 is
the inner mean motion over the outer angular speed, in slow time (inner
period of order one, outer period p^-3 in physical time). By R1, Lam
and V have C^9 norms at most B, uniformly in p, and by R2, a and b have
C^9 norms at most B. By R4, the t component of V is zero. Division by
theta' leaves this form because the divisor equals Theta(w) + eps (small)
and Theta >= theta_min. Write X_eps = X_0 + eps Y, with

    X_0 = (p^-3 Lam(w), V(w)),   Y = (p^-3 a, b).

X_0 does not depend on lambda. Its flow Phi_0 is

    Phi_0(s; lambda, w) = ( lambda + p^-3 L(s; w), phi_V^s(w) ),
    L(s; w) = int_0^s Lam(phi_V^r(w)) dr.

So D Phi_0 does not depend on lambda. Its entries: d(lambda)/d(lambda)
= 1; the entries d(lambda)/d(w) are p^-3 D L; the w rows are D phi_V.
With R1 and bounded s, every derivative of order 1 to 9 of phi_V and of
L is bounded by C. So **every derivative of order 1 to 9 of the lambda row
of Phi_0 is at most C p^-3, and those of the w rows at most C.**
Also, the slow rows are independent of lambda. This is the
point behind correction 1.

## 4. Variation of constants

Fix x. Put g(r) = Phi_0(2 pi - r; Phi_eps(r; x)). Then

    g'(r) = D Phi_0(2 pi - r; Phi_eps(r)) (X_eps - X_0)(Phi_eps(r)),

because d/ds Phi_0(s; y) = D Phi_0(s; y) X_0(y) (flow property, so
-D_s Phi_0 + D_y Phi_0 X_eps(Phi_eps) = D Phi_0 (X_eps - X_0)). Integrate
over r in [0, 2 pi]; g(2 pi) = Phi_eps(2 pi), g(0) = Phi_0(2 pi; x):

    P_eps(x) - P_0(x) = eps int_0^2pi D Phi_0(2 pi - r; Phi_eps(r;x))
                                         Y(Phi_eps(r; x)) dr.      (4.1)

This is the formula of variation of constants, derived in four lines.
It needs only the existence of Phi_eps(r; x) in W1 for r in [0, 2 pi]
(R3, see section 5).

## 5. A priori bounds on the exact flow

**Lemma A.** If eps p^(-3k) <= 1 with k = 8, then for 1 <= j <= 8 and
r in [0, 2 pi], the derivatives in the initial data x of the exact flow
obey

    |D^j w_eps| <= C,     |D^j lambda_eps| <= C p^-3,

and Phi_eps(r; x) stays in W1 for x in the section over W0.

*Proof.* Existence in W1: the w equation is V + eps b with |V| and |b|
bounded, and so w moves by at most C over time 2 pi. R3 says the domain
W1 is chosen so that this is inside. (This is R3, not shown here.)

Induction on j. Differentiate (3.1) j times in x. Put
u_j = (D^j w, p^3 D^j lambda). Then

    d/dr u_j = M u_j + (forcing from lower orders),

where the matrix M has entries bounded by C: the w row has D V = O(1)
and the term eps d_lambda b * D^j lambda, which in the variable u_j is
eps p^-3 d_lambda b, at most 1 since eps p^-3 <= 1; the lambda row,
multiplied by p^3, has Lam' times D^j w, bounded, plus eps d_w a. The
forcing is a sum of products of derivatives of order < j (Faa di Bruno)
of the fields at the argument (lambda_eps, w_eps), times products of
lower derivatives of lambda_eps and w_eps. Each lambda derivative in a
product costs p^-3 by the induction hypothesis, and each field
derivative of a, b carries the factor eps, so the largest term in the
w equation has size eps p^(-3j) <= 1 (as j <= k), and in the lambda
equation size p^-3 eps p^(-3j) <= p^-3. So the forcing in u_j is
bounded by C. Linear Gronwall on [0, 2 pi] with bounded M and bounded
forcing gives |u_j| <= C. For j = 1 the same argument starts the
induction with the initial value I (the derivative of the initial point),
which is bounded in the w part and has lambda part p^3 * (1 or 0) <= 1. QED.

## 6. The difference in C^8

Differentiate (4.1) j <= 8 times in x. The integrand is the product
of

    A(r; x) = D Phi_0(2 pi - r; Phi_eps(r; x)),
    B(r; x) = eps Y(Phi_eps(r; x)).

*The factor A.* D Phi_0 depends only on the w-part of its argument
(section 3), so A is a function of w_eps(r; x). Its entries are at most
C, except the lambda-w entries, which are p^-3 D L. All derivatives
of these functions of w are as in section 3: those of the entries at
most C, the lambda-w entries at most C p^-3 (k + 1 = 9 derivatives of phi_V and L
are needed; this uses the C^9 hypothesis).
By Lemma A, D^a of the composite with w_eps has at most the same size:
each factor D^b w_eps is at most C. So

    |D^a A|  <= C (entries),    <= C p^-3 (lambda-w entries),  a <= 8.

*The factor B.* The lambda component is eps p^-3 a(lambda_eps, w_eps),
the w component is eps b(lambda_eps, w_eps). Each derivative in x of a
function of (lambda_eps, w_eps) costs at most p^-3 (Lemma A; the
worst term is d_lambda^j a (D lambda_eps)^j). So

    |D^a B_lambda| <= C eps p^-3 p^(-3a),     |D^a B_w| <= C eps p^(-3a).

*The product.* The lambda row of A B is 1 * B_lambda + (p^-3 D L) * B_w.
By Leibniz and the bounds above, for j <= 8:

    |D^j (A B)_lambda| <= C eps p^(-3(j+1)),
    |D^j (A B)_w|      <= C eps p^(-3 j),

since D A has no growth beyond the p^-3 already counted once (the
lambda-w entries). Integrating over r in [0, 2 pi] changes only C. So

    ||P_eps - P_0||_{C^k, lambda row} <= C eps p^(-3(k+1)),
    ||P_eps - P_0||_{C^k, w rows}     <= C eps p^(-3k).

For k = 8 these are eps p^-27 and eps p^-24. With eps = p^(n - kappa)
and n = N + kappa + 27 the first is p^N, and Lemma A's condition
eps p^-24 = p^(N+3) <= 1 holds. This proves the Claim except
that: R1 to R5; the form of P_0, and the bound on omega.

*Form of P_0.* By section 3, P_0(lambda, w) = (lambda + omega(w), phi_V^(2 pi) w),
with omega(w) = p^-3 L(2 pi; w). Since t is a first integral
(R4), the t component of phi_V^(2 pi) is t. The theta component of
the time 2 pi map is theta + 2 pi, the section again; dropping it gives
(t, z). Every derivative of omega of order 0 to 9 is at most
C p^-3 by section 3. QED.

## 7. The interface with H41

H41 (note 184 section 3) puts x = (lambda, T) with T = t/p^12, and
y = (z - z_*(t))/p^12 in the exact eigenbasis at z_*(t) (bounded
C^8 norm, bounded inverse, R4). It needs three things.

(a) **The frequency map.** The lift F - id has derivatives of orders
one to seven O(p^9). In P_0 the lambda component of F - id is
omega(t, z_*(t) + p^12 B y) and the T component is zero. Each derivative
in T or y gains p^12 over the derivative in t or z, and the t, z
derivative of omega is at most C p^-3 (section 6). So the derivative is
at most C p^(12 j - 3) <= C p^9 for j >= 1. The lambda derivatives of
F - id are zero. Program: `scaling_turns_p_minus_3_into_p_9`,
`higher_derivatives_in_the_scaled_variables_are_no_larger`.
For the exact map F_eps the C^8 error of section 6 on the lambda row is
p^(n - kappa - 27), which is at most p^9 once n >= kappa + 36. For n
as chosen below this holds.

(b) **The base r(x, 0).** By R4 the angle-free map fixes the line
y = 0 exactly and leaves T unchanged, so y_+ = 0 there, and r(x, 0)
is the y component of P_eps. That is the difference of the w rows of
P_eps and P_0, divided by p^12 (by the scale of y), and composed with
the coordinate change (z_*(t_+) with t_+ - t of size p^N, bounded
derivatives). Its C^7 norm is at most C p^(n - kappa - 24 - 12);
T and y derivatives gain further. The loss 12 is the scale of y.
There is no further loss from the return-time root (section 3).

(c) **The order n.** H41 needs r(x, 0) = O(p^N') for N' > M + 6, where
p^M is the graph norm. Take N' = M + 7 and

    n = (M + 7) + kappa + 24 + 12 = M + kappa + 43.

Then (a) holds too, since n - kappa - 27 = M + 16 >= 9 if M >= 0. Program:
`h41_interface_budget` (M = 10, 20 with kappa = 6) and
`exact_lambda_derivatives_stay_below_p9`.

The quantifiers in H41 are: M is fixed first (graph norm and loop of
note 184), then n by (c), then the constants C_n, p_n, then p. The
"diagonal" in d of note 184 section 2 fixes d before p. The constants
depend on d (the compact band: W0 in t) through R1 and R3, as note 184
writes O_d. I did not check that C_n is uniform as d -> 0. Note 184
takes p small after d, which is enough here.

## 8. What is not shown

- R1, R2, R3, R4, R5 (section "Joins"). Of these R2 is the one that
  matters: **kappa must not grow with n.** If it did, for example by
  a factor proportional to n, the loss in the Claim could not be paid
  by raising n. The natural reading is that kappa comes from the
  scalings (a fixed power of p per derivative and per bracket factor),
  none of which depend on n. Note 183 does not say it. It is a
  request to the author of H21 to state it as a lemma.
- **Dependence on n.** P_0 is the return map of the truncation at order
  n, so omega, Z, z_*(t), the eigenbasis B and the gaps 1 - kappa p^5 of
  note 184 section 3 are all objects of order n. The Claim fixes n only
  after N, and H41 fixes n after M, so H41 builds its chart from the
  order-n objects. That the spectral gaps of note 184 hold for every
  such n (they differ from the lowest-order objects by a high power of
  p, if R2 holds) is not shown here. It is a further hand join.
- The domain shrinks at each of the finitely many time-one maps of
  note 183. W0 must be inside the final domain. R3.
- p^3 omega tends to the outer Kepler period Omega_0(t) in C^8 (note
  184 section 3, next sentence). That is not part of this lemma. It needs
  Lam = Lam_0 + O(p^2) in C^9, which follows from R1 if the p dependence of
  Lam is smooth through p = 0 (an open join of h21, J2).
- The statement says C^8. H41 needs C^7 for r and C^6 for the graph.
  There is one spare derivative; the proof gives C^8 as stated.

## 9. Checks

    uv run chemlean three_bodies/leaves/h41-averaged-closeness-c8.chem.py
    uv run chemlean --sorries three_bodies/leaves/h41-averaged-closeness-c8.chem.py

The first reports "not finished" (six theorems on assumptions, three on
sorry). The second lists three sorries:

1. the remainder is C^9 small with fixed loss kappa (R2);
2. the truncated field is bounded in C^9 in the scaled chart, with the
   outer orbit regular (R1, R3);
3. the calculus of sections 4 to 6, which chemlean cannot do.

Sorry 3 is a hand proof, shown above. Sorries 1 and 2 stay joins by reading.
