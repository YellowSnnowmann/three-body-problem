# c4-t3-s3-l2: positive measure and empty interior do not decide rational points of X

Serves core problem c4-t3 (T3), strategy S3 (coincidence route).
Program: `c4-t3-s3-l2-positive-measure-soft-barrier.chem.py` (`uv run chemlean FILE` passes with
12 theorems; `--sorries` lists 5 named sorries, all general-k or textbook steps proved by hand below).

**Status: proved, with the hand joins listed here. Adversarial check: sound, with one wording fix (the fixed-point remark is about Model S only; Model T gives K1 with no rational point at all).** The statement is true as asked. Two
corrections to the wording are made in section 1: the second model has to name a stratum Z, and
the two sets are models of the *profile* of X, not of the three-body flow.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Thin-sets leaf, Theorem C (Zariski-dense rationals in a null closed invariant set) | **read** (`r2-g9-t3-rational-points-on-thin-sets.md`, section C). Its model is null; here the sets have positive measure. |
| L5' Lemma 8 (translates of a hypersurface; countable union argument) | **read** (`r2-g9-t3-parabolic-witness-L5prime.md`, section 5). Same idea, sharpened to invariant sets. |
| Herman (empty interior of X), Arnold-Fejoz KAM (positive measure of X) | **quoted** in the task, **not read**. Nothing here rests on them. They only name the profile that the models must match. |
| J1 closed forms for every k (fat Cantor, arcs) | hand, section 2. Program checks k <= 200. |
| J2 distinct exponentials are linearly independent | hand, section 5 (P1). Named sorry. |
| J3 two reals of irrational ratio generate a dense subgroup | hand, section 5 (P2). Named sorry. |
| J4 q is an open map; measure of q^-1(P) | hand, section 5 (P3). Named sorry. |
| J5 grid of (d+1)^2 points is on no curve of degree d | hand, section 5 (P4). Named sorry. |
| J6 effective openness of the complements | hand remark, section 6. Not used for the main claims. |

No float is used. Nothing in this file is a statement about the three-body flow.

## 1. The claim, and what it is

**Profile of X.** Under Herman (quoted) and the closed-set frame of `r2-g9-t3`, X is: closed,
invariant, with empty interior, of positive measure, and the complement of a countable union of
effectively listed open sets (the certificate boxes). The two sets below match exactly this list
and also the following arithmetic feature, which is what S3 uses: **every start off a special
stratum Z has a Zariski-dense orbit** (no rational invariant variety through it).

**Theorem (soft barrier).** There is a polynomial flow Phi_t on R^2 with rational coefficients,
an invariant closed set Z = {0} (the fixed point), and two closed invariant sets K1, K2 such that

1. K1 and K2 have empty interior and positive Lebesgue measure.
2. Every orbit of every point x not in Z is Zariski dense in R^2 (so V_x = R^2 for all x outside Z).
3. K1 contains no rational point except 0. (The point 0 lies in every non-empty closed invariant
   set, because orbits tend to 0 as t -> -infinity. So 0 is forced and lies in Z.)
4. K2 contains a Zariski-dense set of rational points, all different from 0.
5. Both are effectively closed (complements are effective unions of open sets), so the T3
   frame "X is the complement of enumerated open certificates" does not separate them.

Also (Model T) for the exact twist map T(theta, I) = (theta + a(I), I), with a a rational
polynomial with a' not 0, there are K1^T, K2^T with properties 1, 3 and 4 where K1^T has no
rational point at all. Here orbits are not Zariski dense (they lie on the line I = const), so Model
T matches the profile without the Zariski-dense-orbit feature. It is given because the task asked
for a twist map.

**Corrections.**

* "Same profile as X" can only mean the list above. X is not integrable and these models are
  (conjugate to) integrable. So the theorem says: the properties {closed, invariant, nowhere dense,
  positive measure, polynomial rational dynamics, Zariski-dense orbits off Z, effectively closed}
  do not decide whether X has a rational point off Z. It does not say X has or lacks one.
* In Model S (and any flow whose orbits tend to a fixed point as t -> -infinity) a nonempty
  closed invariant set contains the fixed point 0, so K1 can only avoid rationals off Z = {0}. This
  is a property of Model S, not of all flows: in Model T, K1^T = R x P1 has no rational point at
  all, as the task asked. So the task's K1 exists as stated for the twist map. For Model S,
  which also has Zariski-dense orbits, the correct statement is "no rational point off the fixed
  stratum Z", which is exactly the S3 question. (An earlier wording called the task's K1
  impossible in the plane. That was too broad and is withdrawn.)

## 2. The two Cantor-type sets (hand proofs, program checks k <= 200)

**The fat Cantor set F in [0,1].** Gaps g_k = 4^-k. Stage 0: [0,1]. At stage k, from each of the
2^(k-1) kept intervals remove the open middle interval of length g_k.

* The kept intervals at stage k all have length L_k, with L_0 = 1, L_k = (L_(k-1) - 4^-k)/2.
  Claim L_k = 2^(-k-1) + 2^(-2k-1). Proof by induction: (2^(-k) + 2^(-2k+1) - 2^(-2k))/2
  = 2^(-k-1) + 2^(-2k-1). So L_k > 0. (Program: `the_stage_lengths_...`.)
* The kept length is 2^k L_k = 1/2 + 2^(-k-1). Removed: sum_(j>=1) 2^(j-1) 4^-j = 1/2. So F = the
  intersection of the stages is compact, with measure 1/2 > 0.
* F has empty interior: an interval inside F lies in one stage-k interval for each k, so its
  length is at most L_k -> 0.
* The endpoints of the kept intervals are never removed, so they lie in F. They are dyadic
  rationals (program: `..._dyadic_endpoints`). There are infinitely many. So F contains
  infinitely many rationals.

**The set P1 in [0,1] with no rational.** List the rationals of [0,1] as q_1, q_2, ... by
(denominator, numerator). Let J_n be the open interval around q_n of length 2^(-n-2). Total length
at most 1/4. Let P1 = [0,1] minus the union of the J_n.

* P1 is compact. Its measure is at least 3/4. It contains no rational (each q_n is in J_n).
* P1 has empty interior: the union of the J_n contains all rationals of [0,1], hence is dense in
  [0,1].

(Same trick as L5' Lemma 8 and the "remove discs in order of height" of the task. What is new is
that it is done inside an invariant set, section 3 and 4.)

## 3. Model T: the shear twist (rational coefficients)

M = R^2 with coordinates (theta, I). Map T(theta, I) = (theta + I, I) (more generally
theta + a(I)). Flow version: Phi_t(x, y) = (x + t y, y). Both are polynomial with integer
coefficients, and T is an exact symplectic twist map (theta + I has d/dI = 1). The coordinate I is
invariant (program: `the_shear_flow_is_a_group_and_keeps_y`, `the_shear_twist_keeps_I_...`).

For a closed P in R put K(P) = R x P. It is closed and invariant because membership depends only
on I.

* Empty interior iff P has empty interior (projection to I is open).
* Measure: K(P) meets the strip |theta| <= 1 in measure 2 |P|. Positive iff |P| > 0.
* K1^T = K(P1): a point (theta, I) with I in P1 has I irrational (P1 has no rational). So
  **K1^T has no rational point at all.**
* K2^T = K(F): its rational points are Q x (F ∩ Q), a product of two infinite sets, hence
  Zariski dense in R^2 (P4 below).

Both have the profile of X: closed, nowhere dense, positive measure, invariant. QED for Model T.

## 4. Model S: the spiral flow (rational coefficients, Zariski-dense orbits)

Flow: x' = A x on R^2, A = [[1,-3],[1,1]] (integers). Eigenvalues 1 +- i sqrt3. Z = {0}.

**Normal form.** Let a = (0,1), b = (sqrt3, 0). Then A a = a - sqrt3 b and A b = b + sqrt3 a
(program: `the_real_basis_...`, exact in Z[sqrt3]). Write x = u a + v b, so x1 = sqrt3 v, x2 = u.
Then u' = u + sqrt3 v, v' = v - sqrt3 u. In polar form (u, v) = r (cos phi, sin phi):
r' = r and phi' = -sqrt3. Hence

    q(x) = phi + sqrt3 ln r   (mod 2 pi)

is constant along orbits. q is a real analytic map R^2 minus 0 -> R/2piZ. It is a submersion.
For rational lambda > 0: q(lambda x) = q(x) + sqrt3 ln lambda (scaling does not change phi).

**The sets.** For a closed P in R/2piZ let K(P) = q^-1(P) union {0}. It is closed in R^2 (a
limit of points of q^-1(P) is 0 or a point of q^-1(P) by continuity and closedness of P), and it
is invariant. (P3 below: empty interior and positive measure.)

Let D = q(Q^2 minus 0), a countable set. By P2, D is dense in the circle.

* **K1 = K(P1'),** where P1' is the circle minus open arcs J_n' around the points d_n of D
  (enumerated), of length 2^(-n-2) each. Total at most 1/4 < 2 pi. Same argument as section 2:
  P1' is closed, has empty interior (the arcs contain the dense set D), and has measure
  >= 2 pi - 1/4 > 0. A rational x not 0 has q(x) in D, so q(x) is in an arc, so x not in K1.
  So **K1 has no rational point except 0.**
* **K2 = K(F'),** F' = F0 union q(S) union {c}, with these pieces:
  * F0 is the image of F under t -> 2 pi t mod 2 pi: closed, empty interior, measure pi.
  * Fix c = 0 in the circle. For each d >= 1 choose a (d+1) x (d+1) grid G_d of distinct rational
    points of R^2 minus 0 with q(G_d) inside (c - 1/(d+1), c + 1/(d+1)). Construction: by P2
    there is a rational x0 with |q(x0) - c| < 1/(2(d+1)). Since q is continuous at x0 not 0 pick a
    rational h > 0 so small that the points x0 + h (i, j), 0 <= i,j <= d, keep q within
    1/(2(d+1)) of q(x0).
  * S = union of the G_d. Then q(S) is a countable set whose only accumulation point is c, so
    q(S) union {c} is closed and countable, hence with empty interior. So F' is closed, has empty
    interior (union of two closed nowhere dense sets), and measure >= pi.
  * S is in K2 and consists of rational points. **S is Zariski dense in R^2:** a nonzero
    polynomial g of degree d vanishes on no G_d (P4). So K2 contains a Zariski-dense set of
    rational points. (Program: `a_grid_of_d_plus_one_squared_points_...` for d <= 6.)

**Zariski-dense orbits (P1).** Take x not 0 and let g be a real polynomial with g(Phi_t x) = 0 for
all t. With z = u + i v: z(t) = z0 e^((1 - i sqrt3) t). Write g in z, zbar: g = sum c_jk z^j zbar^k.
Then g(Phi_t x) = sum c_jk z0^j zbar0^k e^(lambda_jk t) with lambda_jk = (j+k) - i sqrt3 (j-k). The
map (j,k) -> (j+k, j-k) is injective, so the lambda_jk are pairwise distinct (program checks
j,k <= 40). Distinct exponentials are linearly independent (J2). So c_jk z0^j zbar0^k = 0 for all
j,k, so all c_jk = 0 since z0 not 0. So g = 0. QED. In particular **V_x = R^2 for every x outside
Z**, for every start, not only rational ones. This is the exact analogue of Theorem C step 1,
with the conjugate direction replaced by distinct exponents, and with rational coefficients of the
field instead of an irrational direction.

## 5. The four general steps

**P1 (independence of exponentials; J2).** Claim: if lambda_1, ..., lambda_m are distinct complex
numbers and sum a_i e^(lambda_i t) = 0 for all real t, then all a_i = 0. Induction on m. m = 1:
e^(lambda t) is never 0. Step: multiply by e^(-lambda_m t) and differentiate:
sum_(i<m) a_i (lambda_i - lambda_m) e^((lambda_i - lambda_m) t) = 0. The exponents are distinct,
so by induction a_i (lambda_i - lambda_m) = 0, so a_i = 0 for i < m, then a_m = 0. QED.

**P2 (density of D; J3).** The set {sqrt3 ln lambda : lambda in Q, lambda > 0} is the subgroup of
R generated by sqrt3 ln p, p prime. It contains alpha = sqrt3 ln 2 and beta = sqrt3 ln 3. Their
ratio is ln 2 / ln 3, irrational: if ln 2 / ln 3 = a/b then 2^b = 3^a with b, a whole numbers, not
both 0, impossible by unique factorisation (program checks a box). A subgroup of R generated by
alpha, beta with beta/alpha irrational is dense: the set {m alpha + n beta} mod alpha is
{n beta mod alpha}, infinite and in the bounded interval [0, alpha), so by pigeonhole two values
n1 beta, n2 beta are within eps mod alpha, so some nonzero n beta - m alpha has absolute value
below eps, and its multiples fill R with spacing below eps. QED. Then mod 2 pi it is dense in
the circle. For a target c and a rational point x1 (any, not 0), q(lambda x1) = q(x1) + sqrt3 ln
lambda gets within any eps of c. So D is dense and the rational x0 of section 4 exists.

**P3 (K(P) is nowhere dense and has positive measure; J4).** q is a submersion
(dq(r d/dr) = sqrt3 and dq(d/dphi) = 1, so dq is onto), hence open. If an open U not containing 0
lay in q^-1(P), then q(U) would be open and inside P, impossible if P has empty interior. Adding the
point 0 keeps this. Measure, in the (u,v) coordinates (a linear map, which keeps null sets and
positive sets): in polar coordinates the area element is r dr dphi = e^(2s) ds dphi, s = ln r. For
fixed s, the set of phi with phi + sqrt3 s in P has measure |P|. So for an annulus e^(s1) < r <
e^(s2), the measure of q^-1(P) is |P| (e^(2 s2) - e^(2 s1))/2 > 0 when |P| > 0. QED.

**P4 (grids; J5).** If g(x, y) has degree <= d and vanishes on d+1 distinct values x_0..x_d times
d+1 distinct values y_0..y_d, then g = 0. Proof: write g = sum_(i<=d) g_i(y) x^i. For fixed y_j the
polynomial in x has d+1 roots, so every coefficient g_i(y_j) = 0. Each g_i has degree <= d and d+1
roots y_0..y_d, so g_i = 0. QED. A set that is not in the zero set of any nonzero polynomial is
Zariski dense. Also, for Model T: Q x (F ∩ Q), with F ∩ Q infinite, contains such a grid for
every d.

## 6. Transfer to nonlinear flows, and effectiveness

**Transfer (nonlinear rational polynomial flows).** Let phi be a polynomial automorphism of R^2
with rational coefficients and polynomial inverse with rational coefficients (for example
phi(x, y) = (x, y + x^2 + x)). Put Psi_t = phi Phi_t phi^-1. Its vector field is
Dphi . A . phi^-1, polynomial with rational coefficients. Then:

* phi maps K1, K2 to closed invariant sets for Psi, with empty interior and positive measure
  (phi is a diffeomorphism, so it keeps null sets and positive sets).
* phi maps Q^2 onto Q^2 (both phi, phi^-1 are rational), so phi(K1) has no rational point except
  phi(0), and phi(K2) keeps a Zariski-dense set of rationals (phi maps a Zariski-dense set to a
  Zariski-dense set, because pulling back a polynomial by phi gives a polynomial).
* Orbits of x not phi(0) stay Zariski dense, by the same pull-back.

So the barrier is not a feature of linear or integrable-looking vector fields in these
coordinates. (It is still integrable as a dynamical system; see section 7.)

**Effective closedness (J6, hand remark).** The complement of K1 in R^2 minus 0 is q^-1 of the
union of the arcs J_n'. The centre d_n = q(x_n) of arc n is a computable real (x_n rational, phi
and ln of rationals computable), so the union is an effective union of open sets. The complement
of K2: F' complement is the complement of F0 (an effective union of open arcs with dyadic
endpoints) intersected with the complement of {q(s)} union {c} (a computable sequence converging to
c, whose complement is effectively open). So both K1 and K2 are Pi^0_1 classes in the plane. This
is the same logical shape as X = M minus Acc. (Not used by the main claims.)

## 7. What this gives for S3, and what it does not

* **The soft arguments are exhausted.** S1 gave: X has empty interior (Herman). S2 gave: X has
  positive measure (KAM). The theorem shows that closed, invariant, nowhere dense, positive measure,
  rational polynomial dynamics, Zariski-dense orbits off Z, and effective closedness all hold in a
  model where X has no rational point off Z (K1), and in another where it has a Zariski-dense set of
  them (K2). So no argument built only from these properties can decide the dichotomy of S3.
  This includes any further measure or category argument (the kind refuted twice before), by
  the same reason as L5' Lemma 8.
* **The collapse branch is not free in the models.** In Model S with K1, every rational start has
  q(x) in some arc J_n', a semidecidable event, so membership is decided by dovetailing. With K2
  the complement of K2 is effectively open: "x not in K2" is semidecidable and "x in K2" is not, for
  rational x with q(x) in F'. This is the shape of the S3 collapse: it needs that no rational off Z
  is in X, and that fact is arithmetic about the flow, not a formal consequence of the frame.
* **A mechanism must be arithmetic.** In both models what separates K1 from K2 is the relation
  between the rational set and the invariant q: the set D = q(Q^2) is dense in the circle in
  every case, and K1 is cut out by listing D, K2 by choosing F' to contain part of D. Any decision
  for X must use how rational starts sit relative to the actual invariant structure of the
  three-body flow (the stable and unstable sets, the Chazy classes), not the topology and measure
  of X.

**Not shown (named open points).**

1. X is not known to be of the form K(P) for any invariant q. In the three-body flow there is no
   known invariant function of this kind. K1 and K2 are tailored to the rational set by
   construction. A set defined dynamically (as hit / escape / bounded) is not tailored. The
   theorem does not show a dynamically defined set with this profile and no rational points exists.
   It shows that the profile does not exclude it. Truth for the three-body flow: **open.**
2. The models are integrable. A non-integrable model of this kind (a polynomial map with rational
   coefficients and a dynamically defined closed nowhere dense positive-measure invariant set with
   a decided rational-point status) is not given. A natural next question is a **Henon-type or
   standard-map-type set** (a fat set of invariant circles of a rational twist map, as KAM gives):
   for the standard map with rational parameter, does the KAM set contain a rational start? That
   is the exact small-case analogue of S3 and is open as far as read here (not searched in the
   literature; nothing rests on this remark).
3. Model T has no Zariski-dense orbit; it is only the profile match for the twist-map clause.

**Smaller precise statements left, in order of use.**

* **S3-a (twist-map question).** For a non-integrable exact twist map with rational polynomial
  coefficients that has a KAM set of positive measure, does that set contain a rational start off
  the special strata, with an exact proof? Open.
* **S3-b (arithmetic invariant).** Find a function q-like on the three-body energy level whose
  level sets contain the hit/escape sets and compute D = q(rational starts). K1 versus K2 is then
  the question of how D meets the set. No such q is known.

## 8. Checks run

* `uv run chemlean three_bodies/leaves/c4-t3-s3-l2-positive-measure-soft-barrier.chem.py`:
  12 theorems, 1 resting on sorry (the five named general steps, all proved in section 5).
* `--sorries` run on this file only. Not run: the full test suite, ruff, and the general-theorem
  check. No other file was edited.
