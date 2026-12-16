# a6: membership in a parametric semialgebraic family is decidable

Node A, kind textbook. Status: proved-conditional. It rests on one named
theorem, Tarski-Seidenberg quantifier elimination (the sorry
`tarski_seidenberg` in the `.totum.py`). Everything else is shown below by
hand. The statement as given is true, with one correction (section 2).

## Joins made by reading, and sources

- J1. The whole argument is a hand proof. The `.totum.py` checks only a toy
  family on a rational grid (evidence, not proof) and holds the textbook
  theorem as a sorry.
- J2. Tarski-Seidenberg is used as a black box (section 1, Theorem T).
- J3. Sign of a number in Q(sqrt s_1, ..., sqrt s_k) is decided by the zero
  test of `a1-sqrt-independence.md` plus interval arithmetic. That zero test
  is a hand proof from a1; I did not re-run it here.
- J4. That a given certificate family of M1 or H4 really has the form
  "exists c with phi(x, c)" is NOT shown. It is a hypothesis of the lemma.
- Sources, NOT read, cited from memory, nothing rests on them beyond the
  statement of Theorem T: A. Tarski, "A decision method for elementary
  algebra and geometry" (1951); G. E. Collins, CAD (1975); Bochnak, Coste,
  Roy, "Real Algebraic Geometry", ch. 2 and 5. Also from memory, used only
  in section 4 as warnings: Matiyasevich (1970) on Hilbert's tenth problem;
  Richardson (1968) on undecidability with sin and exp; Macintyre and
  Wilkie (1996) on real exp under Schanuel. Not read.
- LEAF_B.md (M1 row, H4 rows) was read for context.

## 1. Statement

Setting. Fix n, m >= 0. A formula phi(x, c) with x in R^n and c in R^m is
a *polynomial formula over Q* if it is built from atoms p(x, c) = 0,
p(x, c) > 0 (p in Q[x, c]) by "and", "or", "not". (So <=, >=, <, != are
allowed.) Put

    Omega = { x in R^n : there is c in R^m with phi(x, c) }.

Theorem T (Tarski-Seidenberg, with effectiveness; the sorry). There is an
algorithm that, given phi, returns a polynomial formula psi(x) over Q with
no quantifier and no c, such that for all x in R^n: x in Omega iff psi(x).

Lemma A6. Let phi, Omega be as above. Let x be a point of R^n that is
real algebraic and is given exactly, meaning one of:

1. each coordinate is rational;
2. each coordinate lies in Q(sqrt s_1, ..., sqrt s_k) with the s_i
   positive rationals, and is written as a Q-combination of the sqrt's;
3. (general) each coordinate is a root of a given nonzero rational
   polynomial together with a rational isolating interval.

Then "x in Omega" is decidable: a terminating program returns yes or no,
and the answer is right.

Hypotheses are all explicit: phi has rational coefficients; the only
quantified variables are real and finitely many; x is exact. No bound on
complexity is claimed or needed.

## 2. Corrections and what the statement does not say

- "Every real algebraic point" needs the point *given exactly*. A float
  near a point decides nothing. A float run is evidence, not proof.
- Irrational coefficients in phi must be handled: sqrt(2) as a coefficient
  is fine (adjoin a variable d with d*d = 2, d > 0, and quantify it too),
  but pi, e, or exp(1) as a coefficient is not covered.
- Real quantifiers only. "There is a real margin eps > 0" is covered.
  "There is an integer n" is not (section 4).
- The Jacobi frame is covered, with a remark: Jacobi variables are linear
  in positions, with rational mass ratios. The potential has 1/r with
  r = sqrt(sum of squares). Add r as a quantified variable with
  r*r = (sum of squares), r > 0, and clear denominators. Then every
  gap condition, the energy, the angular momentum and the spin are
  polynomial formulas over Q. Masses must be rational (or algebraic: the
  same trick).

## 3. Proof of Lemma A6, from Theorem T

Step 1. Apply Theorem T to get psi. By T, x in Omega iff psi(x). This is
one application of T to the formula phi; the sorry is exactly this.

Step 2. psi is a finite Boolean combination of atoms p(x) = 0 and
p(x) > 0 with p in Q[x_1..x_n]. So it is enough to decide, for each such
p, the sign of p(x) in {-, 0, +}. Then evaluate the Boolean combination.

Step 3 (case 1, rational x). p(x) is a rational number, computed exactly.
Its sign is read off. Done.

Step 4 (case 2, x in the sqrt tower). Substituting gives
p(x) = sum_j a_j sqrt(t_j) with a_j rational and t_j positive rational
(expand the products; sqrt(a) sqrt(b) = sqrt(ab)). By a1 the number
p(x) is 0 iff every merged coefficient c_s is 0; this is a finite exact
test. If it is 0 we are done. If not, p(x) != 0, so
|p(x)| > 0. Compute p(x) with rational interval arithmetic: each
sqrt(t) is bracketed by rationals to any width 2^-N (integer square root
of a scaled numerator). The bracket of p(x) has width at most C * 2^-N
for a C computed from the a_j. Increase N until the bracket excludes 0.
This halts because |p(x)| > 0. The sign is the sign of the bracket.

Step 5 (case 3, general algebraic x). Standard. Let K be a real
algebraic field containing the coordinates, with a primitive element
theta given by its minimal polynomial and an isolating interval. Each
coordinate and p(x) is a rational polynomial in theta, of degree below
deg(theta). p(x) = 0 iff the minimal polynomial divides it (exact
gcd over Q). If not zero, refine the isolating interval by bisection
(sign of the minimal polynomial at rational endpoints is exact) until the
interval bracket of p(theta) excludes 0. This halts because p(theta) != 0.
(Coordinates not already in a single simple extension are put there by
the primitive element theorem; stated, not re-proved. Read by memory.)

Step 6. Combine. The answer is the truth value of psi(x). QED, given T.

Remark (a route that avoids Steps 2-5). Write the exact point as a
sentence: "exists y with q_i(y) = 0, y in its isolating box, and
phi(y, c)". Apply T to this sentence with no free variable. T returns a
quantifier-free sentence, i.e. a constant truth value. That decides
membership too, and it shows that case 3 needs nothing new. The route in
Steps 1-5 is kept because it gives psi once, then reuses it for many x.

## 4. What is not covered (the information A5's successor needs)

Each item below falls outside the lemma. The lemma gives no result there.

1. Unbounded integer or discrete index. A family "exists n in N" or
   "for all trip numbers n" or "after k encounters" is a quantifier over
   Z, not R. Such an Omega is a union of semialgebraic sets, one per n,
   and need not be semialgebraic. If one allows polynomial equations
   with an integer quantifier, membership is undecidable in general
   (Matiyasevich, from memory, not read). So the lemma gives no decision
   for M1 *across all trips* unless the invariance step is itself in the
   semialgebraic form. For a fixed finite n, it is covered.
2. The flow map. The time-t map of the three-body ODE is not polynomial.
   "x lies on an orbit that stays at gaps >= d for all time" is a
   statement about the flow. It is not of the form phi unless an invariant
   region is produced by other means. The lemma decides membership in a
   *given* region, not the existence of one.
3. exp, sin, cos, angles. Atoms with exp or trigonometric functions of
   the unknowns leave the semialgebraic world. With sin and exp
   together, decidability fails in general (Richardson, memory). For exp
   alone the decision rests on Schanuel's conjecture (Macintyre and
   Wilkie, memory). The lemma claims nothing. Angles may be recovered
   as (cos, sin) with cos^2 + sin^2 = 1 if only algebraic relations in
   them are used; then it is covered. Using the angle itself, or a
   winding number, is not.
4. Parameters that are not quantified but infinite-dimensional (a
   function, a time-dependent margin eps(t)). Not covered.
5. Irrational non-algebraic data: x or a coefficient equal to pi, e, or a
   decimal truncation taken as exact. Not covered.
6. Existence. The lemma says nothing about whether a suitable Omega
   exists. For M1 it decides membership once a semialgebraic invariant
   set is exhibited. Producing it is the content of H4 and M1.
7. Complexity. Not claimed. Known cylindrical decomposition is doubly
   exponential in the number of variables (memory). Jacobi variables for
   a planar three-body state carry 8 coordinates and several auxiliaries,
   so a direct run may be out of reach. Decidability is the claim, not
   feasibility.

## 5. Worked toy, with exact checks

Toy for "common margin": phi(x, c) = c > 0, c*c <= x_1, c <= x_2.
Omega = { x : exists margin c > 0 ... }.

Claim: Omega = { x_1 > 0 and x_2 > 0 }.

- Necessity. If c > 0 and c*c <= x_1 then x_1 > 0. If c > 0 and
  c <= x_2 then x_2 > 0.
- Sufficiency. If x_1, x_2 > 0 put c = min(x_2, x_1, 1). Then c > 0,
  c <= x_2, and c <= 1 and c <= x_1 give c*c <= 1 * c <= x_1.

So psi(x) = x_1 > 0 and x_2 > 0. The hand proof above shows it for all
x; the `.totum.py` checks it on a rational grid only (evidence). The point
x = (2, sqrt 3) is in the sqrt tower. psi holds by Step 4: sqrt 3 has
merged coefficient 1, nonzero, and the bracket (1.73, 1.74) excludes 0.
The program records only the exact fact 3 > 0.

## 6. What this gives for node A and M1

If the M1 certificate, or the H4 invariant region with its free rational
parameters, can be written as a polynomial formula over Q in the Jacobi
variables (with auxiliary radii as quantified variables), then node A is
decidable for every exact start of type 1, 2 or 3, by Lemma A6, with no
further work. What would break it, ranked by how likely it is to occur:
an integer trip index (item 1), a flow-map atom (item 2), and an angle
or exp atom (item 3). A successor lemma must therefore either (a) show
the invariant set is closed under the one-trip return in polynomial
form, so no trip index appears, or (b) accept a finite horizon n and say
so.

## 7. Status

Proved-conditional on Theorem T (textbook, not read, named sorry).
Remaining sorries by `--sorries`: only `tarski_seidenberg`.
Hand joins: J1 to J4 above.
