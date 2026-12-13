# r2-g1-h21-c9-remainder-vector-field-kappa5

Round 2 leaf of G1-H21 in [LEAF_B.md](../../LEAF_B.md). It is N2 of
[h21-return-map-differentiated](h21-return-map-differentiated.md) and R2 of
[h41-averaged-closeness-c8](h41-averaged-closeness-c8.md).
Program: [r2-g1-h21-c9-remainder-vector-field-kappa5.chem.py](r2-g1-h21-c9-remainder-vector-field-kappa5.chem.py).

## Verdict

**proved-conditional, after correcting the statement in three places.**
Adversarial check (round 2): n-independence of kappa and the row counts
confirmed. Two weak points marked: J8 (the form theta = nu + phi is not
stated in h21 and was not read there) and the claim in section 5 that the
h21 bound stays p^(n-29), which is not shown (it may be p^(n-30)). The
kappa = 6 for the lambda row is an upper bound, not shown sharp.
The main point holds and is proved by hand: **kappa does not depend on n.**
The order n enters only through the factor p^n in sup|R|. Every other loss
is a fixed power of p (clock p^-3, chart division p^-2) times a derivative
order (9) that is fixed before n. The h41 reading of R2 is right.

The three corrections:

1. **The lambda row has kappa = 6, not 5,** unless the clock theta depends
   on the outer variables only. The time change divides by
   {theta, E_tr + R}, and a perturbation of that denominator multiplies the
   large rate p^-3 w of lambda (section 3). Slow rows keep kappa = 5.
   h41's program already uses kappa = 6 throughout. That is safe.
2. **The list of rows is not complete.** If the chart recovers |A| from the
   truncated energy E_tr (as section 3 of h21-return-map-differentiated
   does), the coordinate e = (E_tr + 1/2)/p^2 is not conserved by the true
   flow. It drifts at the same size p^(n-5). So Y = (z, j, e), and the
   "energy parameter that the map fixes" is fixed only up to eps.
3. **The value 5 needs the tube to be of fixed width in the scaled
   variables** (Y~ = p^2 Y, V~ = V/p). A fixed width in Y alone costs p^-2
   per Y~ derivative. Then kappa is at most 5 + 18 = 23 on C^9, still
   independent of n. Hypothesis T below asks for the scaled tube.

What is still read, not shown: J1 to J5 below. They are the hypotheses of the
lemma and the facts of the chart. The calculus (Cauchy, Faa di Bruno, a
quotient) is a hand proof in section 4. The program checks only the powers
of p and lists two sorries.

## Joins made by reading (no program checks them)

* J1 (T). The assembly lemma gives R holomorphic on a tube of fixed width
  delta > 0 around the real domain, **in the scaled variables**
  zeta = (inner Cartesian q, u; spin s; Y~, V~; lambda; I), with
  sup |R| <= C_R p^n there for real small p. The complex p of the task is
  not used. Only real p in (0, p0] matters. Not shown: that the assembly
  lemma states the tube in the scaled variables.
* J2. The Poisson tensor Pi(zeta; p) in these variables has entries that are
  C^9 bounded uniformly in p. The outer block carries p/rho (note 183,
  J4 of the sibling leaf). Only boundedness is used, not smallness.
* J3. The chart of note 184 section 2, with the gradient sizes in section 2
  below. That each chart function F has the form p^-s G(zeta; p) with G
  bounded in C^9 uniformly in p, and that Phi is bounded in C^9 uniformly
  in p, is section 3 of h21-return-map-differentiated (read, not reproved).
  The frame is built from the spin direction k and the outer plane normal m.
* J4. The truncated field in theta-time is bounded in C^9 in the slow rows,
  it is p^-3 w in the lambda row with w bounded in C^9, and
  {theta, E_tr} = p^3 Theta with Theta >= Theta_min > 0 (section 4 of
  h21-return-map-differentiated, read).
* J5. R is SO(3) invariant and all chart functions are rotation invariant,
  so the bracket in the reduced chart equals the bracket in the full space.
  E and L are Casimirs or first integrals and add no row of their own except
  the e row of correction 2.
* J8. The clock is theta = nu + phi (outer true anomaly plus the angle of A
  in the spin frame). h21 section 4 gives only dtheta/ds = p^-3 (H/R^2)
  (1 + O(p^3)), which fits this form but does not state it. If theta were
  a function of the outer variables alone, the lambda row is p^(n-5).
  Either way the bound p^(n-6) is a valid upper bound. Not checked.
* J6. Taylor's and the standard calculus facts (Cauchy estimates, Faa di
  Bruno, quotient rule). From memory, no source read.

## Sources

* h21-return-map-differentiated.md: sections 3, 4, 7, 7a read.
* h41-averaged-closeness-c8.md: statement of R2 and section 8 read.
* Note 184 section 3 (lines 160 to 215) read: the chart and the remark on
  "three powers per lambda derivative and a fixed additional power".
* Note 183 not re-read in this leaf. It enters only through J1 to J4.
* No outside source read. Nothing rests on one.

## 1. The statement, made precise

Setting. Phase space coordinates zeta (J1). E o Phi = E_tr + R in the
normalized variables. The chart functions are

    F in {u1, u2, v, t, e}  (scaled rows, gradient p^-2),
    F in {phi, outer slow variables, lambda, theta}  (gradient O(1)),

with u = b/p^2, v = (C - sigma p)/p^2, t = (I-1)/p^2, e = (E_tr + 1/2)/p^2.
The clock theta is the outer angle. The true field in theta-time is

    dF/dtheta = {F, E_tr + R} / {theta, E_tr + R}.

**Claim (corrected).** Fix the derivative order m = 9 and n >= 9. There are
K (independent of n and p) and p0(n) such that for p <= p0 and on the smaller
domain

    dY/dtheta = g(Y, theta; p) + eps r,           eps = p^(n-5) C_R,
    dlambda/dtheta = p^-3 w + eps r_lambda,

with the C^9 norm of r at most K and that of r_lambda at most K p^-1, where
Y = (z, j, e). If {theta, R} = O(p^(n+1)) in C^9 (theta a function of the
outer variables only), then r_lambda is bounded by K. Neither K nor the
exponent 5 depends on n.

## 2. Gradient sizes

Each is a statement about the chart, taken from J3.

| F | gradient of F in zeta | reason |
|---|---|---|
| u1, u2 | p^-2 | u = b/p^2, b smooth |
| v | p^-2 | v = (C - sigma p)/p^2, C smooth (formula of section 3 of h21) |
| t | p^-2 | t = (I-1)/p^2 |
| e | p^-2 | e = (E_tr + 1/2)/p^2 |
| phi, A.f, A.g | 1 | smooth because a0 <= abs(A) |
| lambda | 1 | regular longitude of note 184 |
| theta | 1 | outer angle from the frame |

The first four rows are the only place where p^-2 appears. Derivatives of
these rows in z do not add to it: the composite F o Phi has z derivatives
that are bounded after the factor p^-2 is taken out, because
D^k Phi = O(1) and b = p^2 u gives db/du = p^2, which is small.

## 3. Count, row by row

Write b_F = {F, R}, a_F = {F, E_tr}, c = {theta, E_tr} = p^3 Theta, and
d = {theta, R}. By J1 and J2 the gradient of R is at most C_R p^n (Cauchy,
section 4). Then

    dF/dtheta - a_F/c = (b_F c - a_F d) / (c (c + d)) = p^-3 (b_F - g_F d) / (Theta + p^-3 d),

where g_F = a_F/c is the truncated field. Three sizes.

1. **b_F.** It is |grad F| times |Pi| times |grad R|, so at most p^-s C_R p^n,
   with s = 2 on the first four rows and s = 0 on the rest.
2. **g_F d in the slow rows.** g_F = O(1) by J4, and d = {theta, R} = O(p^n)
   by J2 (the gradient of theta in the spin directions is O(1)). So it is
   p^n, not larger than b_F. After the factor p^-3 it is p^(n-3).
3. **The denominator.** p^-3 d = O(p^(n-3)) is below Theta_min/2 once n >= 4
   and p is small. The quotient rule keeps the C^9 bounds.

So the slow rows are bounded by p^-3 p^-2 p^n = p^(n-5) (rows u, v, t, e)
and by p^(n-3) (phi, outer rows, where p^(n+1) p^-3 = p^(n-2) for the
outer-outer block). All are at most eps. This is the count of the task, and
it is right.

**The t row is exactly free of the clock term.** g_t = 0, since t is a first
integral of the truncated system (J4: E_w do not depend on lambda). So its
size is the pure b_t = p^-2 {I, R} = p^-2 (dR/dlambda) = p^(n-2), then
p^-3. The e row likewise has g_e = 0 because {E_tr, E_tr} = 0.

**The lambda row.** Here g_lambda = p^-3 w, so the clock term is
p^-3 g_lambda d = p^-6 w d. With d = O(p^n) this is p^(n-6). The direct term
b_lambda = {lambda, R} = O(p^n) gives p^(n-3). So the row is p^(n-6) = eps p^-1.
Is d really of size p^n and not smaller? The clock is the outer angle from
the node of the frame. That is theta = nu + phi with nu the outer true
anomaly (outer variables only) and phi the angle of A in the frame, which is
a chart variable and depends on the spin direction. So
d = {nu, R} + {phi, R} = O(p^(n+1)) + O(p^n), and {phi, R} is of size p^n
for a general R. No cancellation is available from SO(3) invariance, since
phi is itself invariant. So the lambda row has kappa = 6 for this clock, and
kappa = 5 for a clock that is a function of the outer variables alone
(which changes the section, a matter for R5 of h41, not touched here).

## 4. Hand proof of the C^9 bounds (J6)

(a) Cauchy. If sup |R| <= C_R p^n on the polydisc tube of width delta then
for each multi-index a, |a| <= 10, the derivative satisfies
|D^a R| <= a! delta^-|a| C_R p^n on the real domain shrunk by delta/2.

(b) Composition. A derivative of order k <= 9 in the chart variables (z,
theta, lambda, t) of (D R) o Phi is, by Faa di Bruno, a sum of products
(D^i D R) o Phi times D^(j1) Phi ... D^(jl) Phi, with i >= 1... that is, with
exactly one factor of R. The factors D^j Phi are O(1) (J3). So the
composite is at most K_k C_R p^n, linear in R.

(c) Chart rows. The coefficients of the brackets, grad F and Pi, are
p^-s times C^9-bounded functions composed with Phi. Products and
the quotient 1/(Theta + p^-3 d) are C^9 bounded by the Leibniz rule and
the quotient rule, since the denominator is at least Theta_min/2.

(d) The constants K_k depend on delta, on k, on the C^9 bounds of Phi, Pi,
Theta, g and on Theta_min. They do not depend on n. The only n-dependence is
C_R (and the requirement p <= p0(n) so that eps is small). This is the
independence of kappa from n. It is automatic, and no scaling is chosen
after n.

**The domain** shrinks by a fixed delta/2 for the C^9 bounds. The shrinkage
is in the scaled variables and does not depend on n or p.

## 5. What the corrections do to the users

* **h21-return-map-differentiated section 7** needs Y to include e (or
  fixed true energy, with the chart rebuilt from E_tr + R by the implicit
  function theorem, which is a p^n perturbation of the same chart). With
  a lambda row of size eps p^-1 the Claim d_k <= C eps p^(-3k) still holds:
  the lambda row enters Y only through the second-order coupling
  eps r(Y, lambda), and a bounded multiple of eps p^-1 is below the p^-3
  already allowed per lambda derivative once eps p^-3 <= 1. **Not shown:** whether the final bound
  stays C p^(n-29). A lambda row of size eps p^-1 may cost one more power
  per the p^-3 budget of section 7, giving C p^(n-30), that is n = N + 30
  there. That is consistent with kappa = 6 in h41. The claim that the extra
  p^-1 is absorbed was not proved in this leaf. The lambda component of the return map
  is not claimed there.
* **h41-averaged-closeness-c8** takes kappa = 6 in its program and in
  `h41_interface_budget`. That is the right value for the lambda row and
  an over-estimate by one for the slow rows. The budget n = N + kappa + 27
  stands. R2 should be restated as: slow rows eps = p^(n-5), lambda row
  eps p^-1, kappa = 6 as a common bound, independent of n.

## 6. What is not shown

* J1: the tube is in scaled variables and has fixed width. If the assembly
  lemma gives the tube in unscaled Y, replace 5 by at most 23 (program,
  last theorem). Still independent of n.
* J2 to J5: as listed. J3 and J4 are the content of h21 sections 3 and 4.
* That {phi, R} is not smaller than p^n for the true remainder. Only an
  upper bound is needed for the Claim. For kappa = 6 being sharp, a
  lower bound would be needed, and none is claimed.
* The assembly lemma itself (sup |R| <= C_R p^n), and the existence of the
  shrinking domain, belong to the sibling leaves.

## 7. Checks

    uv run chemlean three_bodies/leaves/r2-g1-h21-c9-remainder-vector-field-kappa5.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g1-h21-c9-remainder-vector-field-kappa5.chem.py

The first reports "not finished": nine theorems, seven resting on the
assumptions of their own `given`, two on `sorry`. The two sorries are
(1) the calculus of section 4, (2) the joins J3 and J4. No other file was
edited. `--sorries` on `general_theorem.chem.py` was not run, since no file
it depends on changed.
