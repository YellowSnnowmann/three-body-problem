# f3-no-rational-lagrange-cp: a rational equilateral start never has E = 0

Node F3, kind computation. Status: the lemma is proved by hand, in full,
with one standard descent kept as a named sorry. One step of the task's
sketch is false and is corrected in section 4.

## Joins made by reading, and sources

- J1. Scaling a rational triangle by 1/s keeps it rational and equilateral.
- J2. A rational isometry keeps dot products (polarization of the norm).
- J3. The descent for y^2 + z^2 = 3 (section 2). The program holds it as
  the sorry `three_is_not_a_sum_of_two_squares`. Residues mod 3 and a
  search up to c = 120 are checked by program.
- J4. sqrt(q) is rational only if q is a square of a rational.
- J5. Section 6 (E = 0 forces every distance rational) rests on the
  independence of square roots, [a1](a1-sqrt-independence.md). In the
  program it is `sqrt_independence_from_a1`, which since 2026-12-17 calls
  a1's `sqrt_independence` (the same claim; a named sorry there, and a
  tree step of node A). The main lemma (section 1 to 3) does not use it.
- J6. The Hasse-Minkowski step in section 4 is read. It is not needed
  for the main lemma. An exhaustive search checks its outcome (below).
- J7. The Euler family in section 7 is a central configuration by a
  per-body identity along the axis. That the motion is the homothetic one
  is read from [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md).
- Sources, NOT read, quoted from memory: Serre, A Course in Arithmetic,
  ch. III-IV (Hilbert symbol, Hasse-Minkowski); Cassels, Rational
  Quadratic Forms. The Hilbert symbol formulas in the program are from
  memory, and they are tested against the search, not trusted.
  Nothing in sections 1 to 3 rests on them.
- LEAF_B.md (F1, F3) and the sorry `what_is_left_is_open` were read as
  context. `general_theorem.totum.py` was not opened.

## Statement

Take G = 1, positive rational masses, and rational Cartesian places and
velocities in Q^3. If the three places are the corners of an equilateral
triangle, then E != 0.

Here E = T - U. T = (1/2) sum m_i |v_i|^2 is rational. U = sum m_i m_j / r_ij.

The statement is well posed and true. It needs no centre-of-mass or
central-configuration hypothesis, and no condition on the velocities.
The side must be nonzero (a zero side is a hit).

## 1. Reduction to: the squared side is not a rational square

Let q = r^2 be the common squared side. It is a positive rational, since
it is |u|^2 for a rational vector u. Put Sigma = m1 m2 + m1 m3 + m2 m3 > 0.
All three distances equal r = sqrt(q), so

    U = Sigma / sqrt(q) = (Sigma / q) * sqrt(q).

If q is not the square of a rational, then sqrt(q) is irrational (J4), so U
is a nonzero rational times an irrational, which is irrational. T is
rational. So E = T - U is irrational, hence not 0. It remains to show:

**Claim A.** If u, v in Q^3 give an equilateral triangle, then q = |u|^2 is
not a square in Q.

(A real equilateral triangle has u = B - A and v = C - A with |u|^2 =
|v|^2 = q and u.v = q/2, because |B - C|^2 = 2q - 2 u.v = q.)

## 2. Proof of Claim A

Suppose q = s^2 with s rational. Replace u, v by u/s, v/s (J1). Now
|u|^2 = |v|^2 = 1 and u.v = 1/2.

Step 1. Put P = 2v - u. Then P.u = 2(u.v) - |u|^2 = 0. And
|P|^2 = 4|v|^2 - 4 u.v + |u|^2 = 4 - 2 + 1 = 3.
(Both identities are checked by program as polynomial identities.)

Step 2. A rational reflection to e1 = (1,0,0). If u = e1 take tau = id.
Otherwise n = u - e1 has n.n = 2 - 2 u1 != 0. Set
tau(x) = x - (2 x.n / n.n) n. It is rational, and it keeps lengths
(program identity: |n.n x - 2(x.n) n|^2 = (n.n)^2 |x|^2). For |u| = 1 we
have 2 u.n = n.n (program identity 2 u.n - n.n = u.u - 1). So
tau(u) = u - n = e1.

Step 3. By J2, tau(P).e1 = tau(P).tau(u) = P.u = 0. So tau(P) = (0, y, z)
with y, z rational, and y^2 + z^2 = |P|^2 = 3.

Step 4. No rational y, z have y^2 + z^2 = 3. Clear denominators: whole
numbers a, b, c, c > 0, with a^2 + b^2 = 3 c^2. Take c least. Squares mod 3
are 0 or 1 (checked by program), so a^2 + b^2 = 0 mod 3 forces a = b = 0
mod 3. Then 9 divides 3 c^2, so 3 divides c. Divide a, b, c by 3: a smaller
solution. Contradiction. (Descent: J3, the program's sorry.)

So q is not a square of a rational. Claim A holds, and with it the lemma.
In particular no rational triangle is equilateral in Q^2, and the unit
side (q = 1) never occurs in Q^3.

Remark (this is the same fact in form language). Equilateral with side^2 q
in Q^3 means the form <q, 3, 3q> is equivalent to <1,1,1> (take the
orthogonal basis u, u x v, u x (u x v)). For q = 1 this gives <3,3> =
<1,1> by Witt cancellation, i.e. 3 a sum of two squares. Step 2 is the
explicit Witt step.

## 3. A check on a case

Masses 1,1,1 at (1,0,0), (0,1,0), (0,0,1), q = 2:
U = 3/sqrt 2 = (3/2) sqrt 2 = 2.12132... T = 2121/1000 is below U and
2122/1000 is above it (program, exact interval test). No rational T equals
U. This is the decision F1 makes exactly, and a float run would have
called T = 2.1213 "zero energy".

## 4. The Hasse-invariant claim in the sketch is false. Corrected.

The sketch said: the form <q, 3q> embeds in <1,1,1> over Q only if
q in 2 (Q*)^2. **That is false.** Counterexample, q = 6:

    A = (0,0,0), B = (2,1,1), C = (1,-1,2)
    |B|^2 = |C|^2 = 6, B.C = 3, |B - C|^2 = 6.

Program: `a_side_squared_six_triangle_disproves_the_two_k_squared_claim`.
The statement that is needed (q not a square) is true, but the stronger
claim was wrong.

The right criterion (J6, read). <q, 3q> embeds in <1,1,1> iff
<q, 3q, 3> ~ <1,1,1> (the complement is <3> by the determinant). Both are
positive definite with equal determinant class, so by Hasse-Minkowski this
holds iff the Hasse invariants agree at every prime p. I computed
c_p<q,3q,3> = (q,-3)_p (3,-1)_p by hand, using bilinearity. So the
condition is (q,-3)_p = (3,-1)_p for all p. Now (3,-1)_p = -1 at p = 2, 3
and +1 elsewhere. Equivalently (2q, -3)_p = 1 for all p, i.e.

    2q is a norm from Q(sqrt -3):  2q = x^2 + 3 y^2 with x, y in Q.

So q = 2 (x^2 + 3 y^2). It includes q = 2 k^2 (take y = 0, x = 2k, so 2q = 4k^2) but it is larger: q = 6 = 2 * 3, q = 14 = 2 * 7 =
2 (4 + 3), q = 26, 38, 42, ...

Evidence (program, exact integers, exhaustive over the box |coord| <= 7):
the squarefree parts of squared sides of equilateral triangles in Z^3 are
exactly 2, 6, 14, 26, 38, 42, 62, 74, 78, 86, and the criterion above accepts
precisely these squarefree numbers below 90 (and nothing the search
missed). This is a test, not a proof of the Hasse-Minkowski step.

Squares are never accepted: 2q = x^2 + 3 y^2 needs an even power of 2 in
2q (2 is inert in Q(sqrt -3)), but q = k^2 has 2q with odd 2-adic valuation.
This agrees with Claim A, which is proved without any of this.

## 5. The lemma is not made false by a bigger class

For q in the accepted set the radical in U is sqrt(q) with q a non-square,
so the lemma still applies. All accepted q have squarefree part > 1.

## 6. General shapes: what E = 0 forces on rational data

Let the three squared distances q_ij be rational and positive. Write
U = sum_{i<j} (m_i m_j / q_ij) sqrt(q_ij). Group the terms by the
squarefree part s of q_ij. Each group has coefficient a sum of positive
rationals times a rational, so it is positive. By the independence of
sqrt(s) over Q (J5, [a1](a1-sqrt-independence.md)), U is rational only if
every group has s = 1. E = 0 needs U = T rational. So:

**Corollary B (conditional on A1).** For rational data, E = 0 holds only if
all three distances r_12, r_13, r_23 are rational.

Hence a rational start at E = 0 is a triangle (or a line) with three
rational sides in Q^3.

- Equilateral: all sides equal, so rational r means q a square. Claim A
  rules this out. This is the Lagrange case.
- Euler (collinear): three rational distances are automatic for rational
  collinear places. No obstruction (section 7).
- Any other shape (not a central configuration): E = 0 is possible (read: a
  rational 3-4-5 triangle has rational U, and every positive rational is a
  sum of three rational squares, so T can be matched; not run), but it is not
  a central configuration, so the homothetic certificate does not apply.
  Program, examples: sides^2 (2,2,2) gives class {2}; (1,4,9) in a line
  gives class {1}; (2,3,6) gives three classes, all positive.

For three bodies the central configurations are exactly the equilateral
one (any masses) and the collinear ones (read, standard: Lagrange, Euler;
not re-proved here).

## 7. The Euler case is not empty: a rational E = 0 central start exists

Masses m, mu, m at -a, 0, a (rational m, mu, a > 0), G = 1. Pull on the body
at +a is -(mu/a^2 + m/(2a)^2) = -omega^2 a with omega^2 = (mu + m/4)/a^3,
and on the middle body it is 0. So it is a central configuration (program).

Take a = 2 mu + m/2 and velocities (-1, 0, 1) (velocity = x / a, kappa = 1/a).
Then T = m. U = (2 m mu + m^2 / 2) / a = m (2 mu + m/2) / a = m. So E = 0
exactly, for every rational m, mu > 0 (program: `show(U == T)`).
Instance: masses 2, 1, 2 at -3, 0, 3, velocities -1, 0, 1: U = 2, T = 2.

Reason it is general: scaling places by a sends U to U/a and I to a^2 I, so
kappa^2 = 2U/I becomes (2U_0/I_0) / a^3. With a = 2U_0/I_0 (U_0, I_0 at scale 1) we get
kappa = 1/a, rational, for any rational collinear central shape.

So the set of rational exact E = 0 central starts is **not empty**: the
sketch's dichotomy "empty or non-homothetic" has the first branch false.
The Euler homothetic start is homothetic and rational.

## 8. Effect on F3 (corrected statement and what remains)

Proved: for exact rational input, the Lagrange (equilateral) case never
occurs at E = 0. So [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md)
need not be used in the Lagrange case for exact input.

Not proved, and not what the sketch said: "reduces F3 to deciding whether
rational CP states exist at all". They do exist (Euler, section 7). The
reduction is instead:

- R1. (Done here.) Lagrange with rational data: E != 0.
- R2. (Open.) Euler with rational data at E = 0: the exact clearance for
  a collinear homothetic parabolic orbit. The program of
  f3-exact-homothetic-clearance holds its Euler hypothesis as a sorry
  (`a_is_a_central_configuration`), and it is needed here.
- R3. (Open, if the rest of F3 needs it.) Rational E = 0 starts that are
  not central configurations: they are covered by the zero-energy
  classification of `fact_what_is_left.totum.py`, not by this lemma.
- R4. (Conditional on A1.) Corollary B: E = 0 forces three rational
  distances. This can be used as a cheap exact filter: if any q_ij is a
  non-square, E != 0.

## Check list

- `uv run totum three_bodies/leaves/f3-no-rational-lagrange-cp.totum.py`
  passes. 20 theorems.
- `--sorries` lists two: `three_is_not_a_sum_of_two_squares` (the descent)
  and, since 2026-12-17, a1-sqrt-independence's `sqrt_independence` (A1,
  used only in Corollary B; before, the copy `sqrt_independence_from_a1`).
- The full test suite and ruff were not run (deferred by the task).
