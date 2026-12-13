# h4-k6-herman-fiber-darboux: the fiberwise action integral flattens the form

Leaf of k6-herman, serving the H4 invariant-surface step of [LEAF_B.md](../../LEAF_B.md)
(H42 density, H43 normal form) by the new-math route that avoids Herman's
shear-coordinate Schauder proof. Kind: new-math. Program:
[h4-k6-herman-fiber-darboux.chem.py](h4-k6-herman-fiber-darboux.chem.py). It sits beside
[h42-area-density-and-crossing](h42-area-density-and-crossing.md),
[h43-herman-normal-form](h43-herman-normal-form.md) section 7, and
[r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) section 3(c).

**Verdict: proved-conditional.** Every step of the differential geometry is shown by hand below,
with no read join inside the argument: the wedge identity, the strict monotonicity of the fiber
map, the C^5 bounds for the flattening and its inverse, the fixed inner action interval, and the
exponentially small lambda-dependence. What is conditional is only the *input*: that the actual
area form on the graph has the shape (H1) to (H3) below, with the stated d-uniform bounds and an
exponentially small normal-form remainder. That input is a join, read from H42, H43 and note 184,
and not re-derived here. The textbook calculus used (the fundamental theorem, the mean value
theorem, the chain rule for an antiderivative, the one-dimensional inverse function theorem and
Faa di Bruno) is named as a `sorry` in the program, because chemlean has no integrals, no
derivatives and no reals with a limit. Two wordings of the task are corrected in section 0.

Threshold status, since the task names it: this leaf neither uses nor licenses Herman's constants.
It supplies the normalisation (a standard exact measure-preserving twist chart) that makes a
finite-smoothness Moser/Russmann step applicable; the Moser/Russmann step is a separate leaf and
is not claimed here. The corrected constants 5.8/0.081, the threshold 29/80 and the pair 5/0.154
are properties of Herman's theorem as read in the k6 siblings; nothing in this leaf depends on
them. Where the strategy says "no translated constant mu", that is a statement about the
Moser/Russmann application, not about this flattening; the flattened chart does have a rotation
shift gamma0 by construction, exactly as h43 defines it.

## Joins made by reading (no program checks these)

Fix d in (0, d_0]. The working band in the t-coordinate is 2d <= t <= 5d, and x = t/d lies in
[2, 5]. All constants below are required to be free of d. M is the invariant graph z = h(lambda, t).

* **J1 (the form and the band).** On M over the working band the induced form is
  omega|_M = a(lambda, x) dx ^ dlambda, with 0 < alpha <= a(lambda, x) <= beta on T x [2, 5], and
  a in C^5 with |d_lambda^i d_x^j a| <= C_{ij} for 1 <= i + j <= 5, all constants alpha, beta, C_{ij}
  free of d. Source: [h42-area-density-and-crossing](h42-area-density-and-crossing.md) (A) with
  J1, J4, J7, and [h43-herman-normal-form](h43-herman-normal-form.md) sections 1 and 2. **Read, not
  re-derived.** In the t-chart the density is 2 pi p^2 (1+e) with |e| <= p^m; in the x = t/d chart
  it carries the prefactor d, so J1 as stated is the normalised form. See section 6 for what the
  normalisation has to be, and section 7 for the residual risk.
* **J2 (exponentially small lambda-dependence).** Writing a = a_bar + rho with
  a_bar(x) = integral over T of a(lambda, x) dlambda, the remainder rho has
  ||rho||_{C^5} <= eps, where eps is the non-normalised normal-form remainder, of size
  eps <= C_R (p d)^(-B) exp(-b_0 / p^3) on the d-range, by note 185 (6). b_0, B, C_R are the
  open supply SUP_lam and are not extracted. Source: note 185 section 6, read in part in
  [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md); the graph error is
  [r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) (E2). **Read, not
  re-derived.** The form of eps matters; its value does not.
* **J3 (textbook calculus).** The fundamental theorem of calculus, the mean value theorem, the
  chain rule for differentiating an integral in a parameter, the one-variable inverse function
  theorem with its derivative bound, and Faa di Bruno for the derivatives of an inverse. **Used from
  memory; not looked up in this session.** Named `sorry` in the program. Nothing rests on a
  specific textbook, only on the facts.

## Sources, and whether each was read

| Source | Status | Used for |
|---|---|---|
| h42-area-density-and-crossing.md (whole) | **read in this worktree** | J1: the density 2 pi p^2 (1+e) dt^dlambda, its sign, the coordinate costs |
| h43-herman-normal-form.md (sec 1, 2, 4, 7) | **read** | J1: the chart (lambda, r), r = omega~ - n - gamma0, the twist exactly 1 |
| note 184 section 3 and 4 | **read in part** through the leaves above | the band 2d <= t <= 5d, the graph z = h |
| NOTE 185 (6), note 183 (1) | **read in part**, in [r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) and h42 | J2: the exponential remainder |
| Herman, Asterisque 144, VII.11.3 | **not read here**; statement read in the k6 siblings | nothing; the Moser/Russmann step is elsewhere |
| Moser 1962, Russmann 1970 | **not read; not used** | nothing |
| Gradshteyn-Ryzhik, standard calculus texts | **not opened**; plain calculus, from memory | J3 |

No float run is used. Every constant is rational or a proved inequality. This leaf edits no other
file.

## 0. The statement, and two corrections to the task wording

Let T = R/Z, let I be an open interval containing [2, 5], and let U = T x I, with coordinates
(lambda, x). Let omega be the C^5 two-form on U,

    omega = a(lambda, x) dx ^ dlambda,      x in I, lambda in T.

**Hypotheses.**

* **(H1)** a in C^5(U) and a > 0 on U.
* **(H2)** There are constants 0 < alpha <= beta and C_{ij} (1 <= i+j <= 5), all free of d, with
  alpha <= a <= beta and |d_lambda^i d_x^j a| <= C_{ij} on U.
* **(H3)** With a_bar(x) = integral over T of a(lambda, x) dlambda and rho = a - a_bar, one has
  ||rho||_{C^5(U)} <= eps, where eps = eps(d, p) is the exponentially small normal-form remainder.

**Conclusions.** Fix x_0 = 7/2, and 0 < rho_0 <= 3/2, so that I_{rho_0} = [x_0 - rho_0, x_0 + rho_0]
lies inside (2, 5). (The name rho_0 for the half-width avoids the remainder rho of (H3).) Define

    A(lambda, x) = integral from x_0 to x of a(lambda, s) ds,      D(lambda, x) = (lambda, A(lambda, x)).

* **(C1) Wedge identity.** omega = d(A(lambda, x) dlambda) = dA ^ dlambda on U. Equivalently, D
  pulls the standard form back to omega: D^*(dy ^ dlambda) = omega, where y is the second target
  coordinate, and the pushforward of omega is the standard form, D_* omega = dy ^ dlambda.
* **(C2) C^5 bounds.** D is a C^6 diffeomorphism of U onto its image, preserving lambda, and
  d_x A = a in [alpha, beta]. On the compact set T x I_{rho_0} there are constants K_A, K_X, free
  of d, with ||A||_{C^5} <= K_A, and on T x [-alpha rho_0, alpha rho_0] the inverse
  X = second component of D^{-1} satisfies ||X||_{C^5} <= K_X and 1/beta <= d_y X <= 1/alpha.
* **(C3) Fixed inner action interval.** For every lambda, A(lambda, I_{rho_0}) contains the fixed
  interval [-alpha rho_0, alpha rho_0], which is independent of lambda and of d. Equivalently,
  D(T x I_{rho_0}) contains T x [-alpha rho_0, alpha rho_0].
* **(C4) Exponentially small lambda-dependence.** With A_0(x) = integral from x_0 to x of a_bar(s) ds,
  one has ||A - A_0||_{C^5(T x I_{rho_0})} <= K_D eps, K_D free of d. The same bound holds for
  D - D_0 and for D^{-1} - D_0^{-1}, D_0(lambda, x) = (lambda, A_0(x)).

**Correction 1 (type of the pushforward).** The task writes "D_* omega = dA ^ dlambda". As written
this is not well-typed: D_* omega is a form on the target, while dA ^ dlambda is computed from the
source coordinates and equals omega itself. The identity intended is the pair in (C1):
omega = dA ^ dlambda on the source, and D_* omega = dy ^ dlambda on the target. Both are proved.

**Correction 2 (sign of the pairing).** The task writes omega = a dx ^ dlambda and also calls the
flattened form dA ^ dlambda; these are consistent, and I keep the order dx ^ dlambda throughout. With
the opposite order dlambda ^ dx every statement holds with a replaced by -a and a < 0 in (H1); no
step below needs the sign, only |a| >= alpha.

## 1. The wedge identity (C1)

Write the exterior derivative of A dlambda, a globally defined C^6 one-form on the annulus U (A is
single valued because x_0 and x are real, and dlambda is globally defined on T). By the product and
exterior-derivative rules,

    d(A dlambda) = dA ^ dlambda + A d(dlambda) = dA ^ dlambda,

since d dlambda = 0. Now dA = A_lambda dlambda + A_x dx, and A_x = a by the fundamental theorem
(fundamental theorem, J3: d/dx of integral from x_0 to x of a(lambda, s) ds is a(lambda, x)).
Substituting,

    dA ^ dlambda = (A_lambda dlambda + A_x dx) ^ dlambda
                 = A_lambda (dlambda ^ dlambda) + A_x (dx ^ dlambda)
                 = 0 + a dx ^ dlambda = omega.

The A_lambda term dies because dlambda ^ dlambda = 0; this is the whole content: the lambda-dependence
of A is invisible to the form, so no smallness of it is needed for (C1). This also shows omega is
exact, with the explicit primitive A dlambda. On a two-manifold every two-form is closed, and
H^2(T x I) = 0, so exactness was never in doubt; the point of (C1) is the *explicit* primitive,
whose derivative bounds are then the concrete, checkable estimates of section 3.

For the pullback: D^*(dy) = d(y o D) = dA, and D^*(dlambda) = dlambda, so
D^*(dy ^ dlambda) = dA ^ dlambda = omega. For the pushforward, D_* = (D^{-1})^*, and
D^{-1}(lambda, y) = (lambda, X(lambda, y)) with y = A(lambda, X) by definition, so
(D^{-1})^*(dy) = dy and (D^{-1})^*(dlambda) = dlambda; hence D_* omega = dy ^ dlambda. Both forms of
(C1) are shown. The program checks the multilinear coefficient bookkeeping
(`the_wedge_identity_holds_for_any_density`) and that the flattened density is the constant 1
(`the_flattening_makes_the_density_one`).

## 2. The fiber map is a C^6 diffeomorphism (start of C2)

For fixed lambda, x -> A(lambda, x) is C^6 with A_x = a >= alpha > 0 (H1). A C^1 function with a
strictly positive derivative on an interval is strictly increasing, so x -> A(lambda, x) is a C^6
diffeomorphism of I onto the open interval A(lambda, I), by the one-variable inverse function
theorem (J3). Its inverse X(lambda, .) is C^6 on A(lambda, I).

D itself is (lambda, x) -> (lambda, A(lambda, x)). Its derivative is

    DD = [[1, 0], [A_lambda, a]],      det DD = a >= alpha > 0,

so D is a local C^6 diffeomorphism. It is injective: D(lambda, x) = D(lambda', x') forces
lambda = lambda' (first component), and then A(lambda, x) = A(lambda, x') forces x = x' by the strict
monotonicity of x -> A(lambda, x). Hence D is a C^6 diffeomorphism of U onto D(U), a set carrying
the same lambda-circle; D preserves the lambda coordinate exactly. This proves the diffeomorphism
part of (C2) and, with det DD = a, that D is orientation-preserving on U.

## 3. C^5 bounds for the flattening and its inverse (C2)

Restrict to K = T x I_{rho_0}. Differentiate A under the "integral from x_0 to x" (chain rule for an
integral in a parameter, J3):

* d_x^j A = d_x^{j-1} a for j >= 1, and d_lambda^i d_x^j A = d_lambda^i d_x^{j-1} a for j >= 1, i >= 1;
* d_lambda^i A = integral from x_0 to x of d_lambda^i a ds for i >= 1.

Therefore, with |x - x_0| <= rho_0,

    |A| <= beta rho_0,   |d_lambda^i A| <= C_{i0} rho_0,   |d_lambda^i d_x^j A| <= C_{i,j-1} (j >= 1).

Summing over i + j <= 5 gives ||A||_{C^5(K)} <= K_A := C_5 (1 + rho_0), where C_5 = sum_{i+j<=5} C_{ij};
this is free of d. In particular d_x A = a in [alpha, beta] on K.

For the inverse X on K' = T x [-alpha rho_0, alpha rho_0] (which is inside D(K) by section 4), write
X(lambda, y) for the solution of A(lambda, X) = y. Differentiate in y:

    d_y X = 1 / (d_x A)(lambda, X) = 1 / a(lambda, X),      so 1/beta <= d_y X <= 1/alpha;

    d_y^2 X = -a_x(lambda, X) / a(lambda, X)^3,             so |d_y^2 X| <= C_{01} / alpha^3;

and in general Faa di Bruno (J3) gives d_y^j X = P_j(a, a_x, ..., d_x^{j-1} a) / a^{2j-1} at
(lambda, X(lambda, y)), where P_j is a universal integer polynomial; hence |d_y^j X| <= Theta_j, with
Theta_j = Theta_j(alpha, C_{01}, ..., C_{0,j-1}) free of d. Differentiating A(lambda, X(lambda, y)) = y
in lambda gives d_x A d_lambda X = -d_lambda A, that is d_lambda X = -d_lambda A / a, bounded by
C_{10} rho_0 / alpha; the mixed derivatives d_lambda^i d_y^j X are bounded the same way, by the chain
rule and Leibniz applied to the already-bounded lower derivatives of X, a and its derivatives. Summing
over i + j <= 5 gives ||X||_{C^5(K')} <= K_X, a d-free constant depending only on alpha, beta, C_5 and
rho_0. This proves (C2). The program checks the first two derivative identities
(`the_derivative_of_the_inverse_is_one_over_the_density`,
`the_second_derivative_of_the_inverse_is_bounded`) and the index bookkeeping; Faa di Bruno is J3.

The bounds are explicit but not sharp, and nothing below needs them sharp: all that is used is that
K_A and K_X are free of d, and that 1/beta <= d_y X <= 1/alpha.

## 4. The inner band contains a fixed action interval (C3)

The lower bound a >= alpha alone gives (C3), with no smallness and no d. For every lambda,

    A(lambda, x_0 + rho_0) = integral from x_0 to x_0 + rho_0 of a(lambda, s) ds >= alpha rho_0,

    A(lambda, x_0 - rho_0) = - integral from x_0 - rho_0 to x_0 of a(lambda, s) ds <= -alpha rho_0,

using a >= alpha pointwise on the whole interval. Since x -> A(lambda, x) is continuous and strictly
increasing (section 2), its image of I_{rho_0} is the interval

    A(lambda, I_{rho_0}) = [A(lambda, x_0 - rho_0), A(lambda, x_0 + rho_0)] is a superset of [-alpha rho_0, alpha rho_0].

Hence [-alpha rho_0, alpha rho_0] is contained in every fiber image A(lambda, I_{rho_0}), so it is
contained in the image D(T x I_{rho_0}) = T x (intersection over lambda of A(lambda, I_{rho_0})).
The interval is independent of lambda and of d, because alpha and rho_0 are. Equivalently, the inner
band T x I_{rho_0} is a neighbourhood of the action-interval T x [-alpha rho_0, alpha rho_0] uniformly
in d. The program checks the interval inclusion and its endpoints
(`the_inner_action_interval_is_contained_in_every_fiber_image`), with the two endpoint inequalities as
the mean value theorem (J3).

Remark. This is the d-uniformity that the direct classical-Moser argument was said to lack (ROUND3
k6): the oscillation of A only shifts the inner band; it never shrinks the fixed interval, because
the shift is bounded by the pointwise inequality and not accumulated. What does depend on d in the
parent's chart is the *prefactor* of a (J1, section 6); (C3) is stated for the normalised a.

## 5. The lambda-dependence is exponentially small (C4)

Let a_bar(x) = integral over T of a(lambda, x) dlambda, A_0(x) = integral from x_0 to x of a_bar(s) ds,
and R(lambda, x) = A(lambda, x) - A_0(x) = integral from x_0 to x of rho(lambda, s) ds. By (H3),
||rho||_{C^5} <= eps. Then:

* |R(lambda, x)| <= eps |x - x_0| <= eps rho_0;
* d_lambda^i R = integral from x_0 to x of d_lambda^i rho ds for i >= 1 (since d_lambda^i a_bar = 0),
  so |d_lambda^i R| <= eps rho_0;
* d_x^j R = d_x^{j-1} rho (j >= 1), so |d_lambda^i d_x^j R| <= eps.

Summing, ||A - A_0||_{C^5(T x I_{rho_0})} <= K_D eps with K_D = K_D(rho_0) free of d. The same bound
holds for D - D_0 (the first components are equal, the second differ by R) and, by the inverse
function theorem applied to the family, for D^{-1} - D_0^{-1}: differentiating
A(lambda, X(lambda, y)) = y = A_0(X_0(y)) and subtracting gives a linear equation for X - X_0 whose
coefficients are bounded below by alpha; hence ||X - X_0||_{C^5} <= K_X' eps. In particular
d_lambda X (the lambda-dependence of the inverse) is O(eps), and the flattened chart is uniformly
eps-close, in C^5, to the lambda-independent product chart (lambda, x) -> (lambda, A_0(x)).

This is the estimate the task asks for: the lambda-dependence of A is exponentially small, carried by
the normal-form remainder rho. The program checks the two elementary bounds
(`the_lambda_dependence_of_the_action_is_bounded_by_the_remainder`,
`a_remainder_of_size_eps_shifts_the_flattened_form_by_eps_times_rho`).

## 6. Consequence: a standard exact area-preserving twist chart

This section records how (C1) to (C4) are used; the twist-map facts are the parent's (h43 sections 1
to 4), listed here so the reader sees no gap between this leaf and the next.

The return map Phi of the graph preserves omega (h42 (A)). In the flattened coordinates
(lambda, y) = (lambda, A(lambda, x)), by (C1) the form is the standard dy ^ dlambda, so Phi is
area-preserving and exact there (it preserves the measure dy dlambda with density 1; exactness is the
period-zero property on loops, h42 J3, unaffected by the chart). The lambda-increment of Phi is the
omega~(lambda, x) of h43, and h43's r-coordinate is r = omega~ - n - gamma_0; by construction
lambda_+ = lambda + gamma_0 + r mod 1 with the twist exactly 1 and no correction in the first slot
(h43 section 4). The two coordinates are related by the return dynamics, not by a formula: y is the
action, r the lambda-increment.

The nu-rescaling of the strategy. Write the parent's form as
omega|_M = c_d a~(lambda, x) dx ^ dlambda, where x = t/d lies in [2, 5], c_d = 2 pi p^2 d > 0 is the
raw prefactor of the t-chart, and a~ = 1 + e is the normalised density. The normalised density is
d-uniformly bounded: alpha = 1 - p^m <= a~ <= 1 + p^m = beta, and its C^5 bounds are free of d. The
lemma is applied to omega~ = a~ dx ^ dlambda, whose alpha and beta are d-free. Since omega = c_d
omega~ is a fixed positive multiple, its flattening is the flattening of omega~ followed by the global
scaling y -> c_d y, and the fixed action interval of (C3) scales to [-c_d alpha rho_0, c_d alpha
rho_0]. The strategy calls the scaling factor nu = p^3 d^{3/2}: it is the drift scale of the parent's
chart (r3-k6-herman-d-uniformity section 2), and dividing the action increment by nu is what puts the
return map in the h43 form (lambda, r) -> (lambda + gamma_0 + r, r + phi) with twist exactly 1 and
|r| <= 2. The one thing the flattening needs is that the normalised density a~ have alpha, beta and
its C^5 bounds free of d; that is J1, and it is exactly the uniformity the round-3 audits left open
(FZQ uniform in d).

## 7. What this leaf proves, and what stays open

Proved by hand, in full, from (H1) to (H3):

1. (C1) omega = d(A dlambda), D^*(dy ^ dlambda) = omega, D_* omega = dy ^ dlambda.
2. The fiber map is a C^6 diffeomorphism of U onto its image, preserving lambda, det DD = a (section 2).
3. (C2) d-free C^5 bounds K_A, K_X and 1/beta <= d_y X <= 1/alpha (section 3).
4. (C3) the fixed, lambda-independent, d-independent action interval [-alpha rho_0, alpha rho_0]
   contained in every fiber image (section 4).
5. (C4) ||A - A_0||_{C^5} <= K_D eps, and the same for the inverses (section 5).

Not shown, named, none hidden:

* **J1 and J2.** That the actual form on the scaled graph band satisfies (H1) to (H3). J1 is the
  density and its bounds; J2 is the exponentially small remainder. Both are read from H42, H43 and
  note 184/185. In particular the constant alpha of (H1) must be free of d; in the raw t-chart the
  density is 2 pi p^2 (1+e), whose prefactor is d-free but whose x-band is [2, 5] only after x = t/d,
  and the normalised form is the one (H1) is about. **This is the one place the d-uniformity of the
  route could fail, and it is a join, not a computation of this leaf.**
* **J3.** The fundamental theorem, the mean value theorem, the chain rule for an integral in a
  parameter, the one-variable inverse function theorem and Faa di Bruno, all textbook, from memory.
  Named `sorry` in the program.
* **The Moser/Russmann application.** This leaf stops at the standard exact area-preserving twist
  chart. That a finite-smoothness Moser/Russmann theorem (or Herman's theorem, or Rüssmann) then
  produces an invariant graph is a separate step, with its own constants and its own joins, and is
  not claimed here. In particular this leaf does not license 5.8/0.081, nor 29/80, nor any
  translated constant mu; those belong to the theorem application.

Relation to the round-3 verdicts. ROUND3 k6 lists "d-uniformity" as reduced, with the missing
supplies SUP_lam, RD5, FZQ and (T). This leaf removes the *geometric* part of the gap: given the
bound (H2), the flattening and its constants are d-free with no extra hypothesis. The remaining
supplies are exactly the two joins J1 and J2, which are the same objects the round-3 audits name
(the density's d-uniform lower bound, and the normal-form remainder). No claim here is stronger than
"if the input has d-uniform bounds, the output does too".

## 8. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-fiber-darboux.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-fiber-darboux.chem.py

The program checks only scalar and multilinear algebra: the wedge coefficient, the constant
flattened density, the inner-interval inclusion, and the elementary derivative and remainder bounds.
The calculus facts of J3 and the input J1, J2 are named `sorry` / `given`. Exact results are reported
by the harness; no float is used. Full-repo checks (`ruff`, the test suite, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here.
