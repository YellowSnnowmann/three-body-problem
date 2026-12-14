# a1: square roots of positive rationals are independent

Node A, kind textbook. Status: proved by hand, in full. The program
`a1-sqrt-independence.chem.py` checks only the exact bookkeeping and holds the
theorem as one named sorry (`sqrt_independence`), because chemlean has no
field theory.

## Joins made by reading, and sources

- J1. This whole proof is a hand proof. No program checks it. The `sorry`
  `sqrt_independence` in the `.chem.py` stands for it.
- J2. The integer routines in the `.chem.py` (`squarefree_part`, `split`,
  `merge`, `is_zero`) are checked on a few cases only. That they are right
  for every input is read from Section 2.
- J3. `sqrt(a) * sqrt(b) = sqrt(a*b)` for positive reals, and the tower law
  for field degrees (degree 2 over a field gives a basis `1, t` and
  products of bases are bases). Both are standard and used without proof.
- Sources named by the task: `b_radical_sign.py`, notes/79, LEAF_B.md.
  Not read by me. Nothing here rests on them.
- Literature, NOT read, cited from memory only: A. S. Besicovitch, J. London
  Math. Soc. 15 (1940) 3-6; L. J. Mordell, Amer. Math. Monthly (1953).
  Nothing rests on them. The proof below is self-contained.

## 1. Statement

Let q_1, ..., q_n be positive rationals. Assume q_i / q_j is not the square
of a rational for i != j. Then sqrt(q_1), ..., sqrt(q_n) are linearly
independent over Q.

The statement is well posed and true. Two remarks on the hypotheses.

- Positivity is needed. If some q_i = 0 then sqrt(q_i) = 0 and the set is
  dependent. (Negative q would give imaginary numbers; not in scope.)
- The pairwise condition is the right one. It is not needed that every
  product of several q_i is a non-square. The proof reduces to primes
  where that holds for free.

Corollary (zero test). For any positive rationals p_1, ..., p_m and any
rationals a_1, ..., a_m, put each p_i = s_i * m_i^2 with s_i squarefree
positive integer and m_i rational. Then

    sum a_i sqrt(p_i) = sum over squarefree s of c_s sqrt(s),
    c_s = sum of a_i m_i over those i with s_i = s.

This sum is 0 if and only if every c_s = 0.

## 2. Reduction to squarefree integers

Every positive rational p = u/v has p = (uv) / v^2. Write uv = s * k^2 with
s squarefree (take s as the product of primes with odd exponent in uv).
Then p = s * (k/v)^2, so sqrt(p) = (k/v) sqrt(s) with k/v > 0 rational.
The number s is unique: if s * m^2 = s' * m'^2 then s/s' is a rational
square, and for squarefree integers that forces s = s' (compare the
exponent of each prime). So p/p' is a rational square exactly when
s = s'. Hence the hypothesis "no ratio is a square" says that the
squarefree parts s_1, ..., s_n are pairwise distinct, and
sqrt(q_i) = m_i sqrt(s_i) with m_i != 0. Independence of the sqrt(q_i)
is therefore the same as independence of the sqrt(s_i). The Corollary
follows by merging terms with equal s, as written above.

So it is enough to show: distinct squarefree positive integers
s_1, ..., s_n have Q-independent square roots.

## 3. The key claim

Notation. For a finite list R = (r_1, ..., r_n) of positive rationals, let
F(R) = Q(sqrt r_1, ..., sqrt r_n), a subfield of the reals. For a subset I
of {1..n} let r_I = product of r_i over i in I (r_empty = 1).

Say R is *clean* if r_I is not a rational square for every nonempty I.

**Claim N(n).** Let R = (r_1, ..., r_n) be clean and let s be a positive
rational such that s * r_I is not a rational square for every I, empty
included. Then sqrt(s) is not in F(R).

Proof by induction on n.

n = 0. F is Q and s is not a square, so sqrt(s) is irrational.

Step n-1 to n. Put R' = (r_1, ..., r_{n-1}) and F' = F(R'). R' is clean.
Then F(R) = F'(t) with t = sqrt(r_n).

(a) t is not in F'. Apply N(n-1) to R' with s := r_n. Its hypothesis is
that r_n * r_I is not a square for I a subset of {1..n-1}. That is r_J for
J = I plus {n}, nonempty, so not a square, because R is clean. So t is
not in F'. Hence 1, t are linearly independent over F'
(if a + b t = 0 with b != 0 then t = -a/b is in F').

(b) Suppose, for contradiction, sqrt(s) = x + y t with x, y in F'.
Squaring: s = (x^2 + r_n y^2) + 2xy t. By (a) the coefficient of t is
zero, so 2xy = 0, and s = x^2 + r_n y^2.

- If y = 0: sqrt(s) = x is in F'. But N(n-1) applies to R' and s, because
  s * r_I for I in {1..n-1} is one of the products already assumed
  non-square. So sqrt(s) is not in F'. Contradiction.
- If x = 0: sqrt(s) = y t, so sqrt(s * r_n) = sqrt(s) * t = y r_n is in F'.
  Apply N(n-1) to R' and s' := s * r_n. Its hypothesis: s' * r_I =
  s * r_{I plus n} is not a square, which is assumed. So sqrt(s') is not
  in F'. Contradiction.

Both cases fail, so sqrt(s) is not in F(R). QED.

## 4. Basis of the multiquadratic field

**Claim B(n).** For clean R of length n, the 2^n numbers sqrt(r_I), I a
subset of {1..n}, form a basis of F(R) over Q.

Proof. n = 0: the basis is {1}. Step: by the key claim (a) with the
empty s-condition, t = sqrt(r_n) is not in F', and t^2 = r_n is in F', so
F(R) = F' + F' t with basis {1, t} over F' (every element of F'(t) is
a + b t, since t^2 is in F'; independence by (a)). By the tower law and
the induction hypothesis, products b * 1 and b * t for b in the basis of
F' form a basis over Q. These are sqrt(r_I) for I not containing n and
sqrt(r_{I'}) = sqrt(r_I) * sqrt(r_n) for I' = I plus n, using
sqrt(a) sqrt(b) = sqrt(ab) for positive reals. QED.

## 5. The theorem

Let s_1, ..., s_n be distinct squarefree positive integers. Let
p_1, ..., p_k be the primes dividing at least one of them. Take
R = (p_1, ..., p_k). It is clean: a product of distinct primes is a
squarefree integer greater than 1, hence not a square. By B(k) the numbers
sqrt(d), d a product of a subset of the primes (the squarefree divisors of
p_1...p_k), are a Q-basis of F(R), in particular distinct basis vectors
are independent. Each s_i is such a d (including s_i = 1 for empty I),
and the s_i are distinct, so sqrt(s_1), ..., sqrt(s_n) are a subset of the
basis, hence independent over Q. With Section 2 this proves the
statement and the Corollary. QED.

## 6. Use in the decision procedures

- Zero test. Given an expression sum a_i sqrt(p_i) with rational a_i and
  positive rational p_i, merge by squarefree part (Section 2) and test the
  merged coefficients. All zero iff the value is 0. This is exact,
  needs only integer factoring of numerators and denominators, and always
  terminates. `is_zero` in the `.chem.py` implements it.
- Sign. If the merged coefficients are not all zero, the value is a
  nonzero real, so interval arithmetic with halving error eventually
  separates it from 0. So the search for a strict sign terminates and the
  procedure is a decision procedure for sign of such sums. (The step
  "nonzero implies some interval excludes 0" is just the definition of a
  nonzero real number; the independence theorem supplies the nonzero.)
- Not covered: expressions with products or quotients of different roots,
  nested roots, or sums where the radicands are not rational. Those need
  a separate lemma; for products sqrt(a) sqrt(b) = sqrt(ab) the sum
  reduces back to this form. Division by a sum of roots is not covered.

## 7. What is shown and what is not

Shown by hand in full: Sections 2 to 5. Not machine checked (J1). The
only machine content is exact integer bookkeeping on four examples and
one sorry:

    uv run chemlean --sorries three_bodies/leaves/a1-sqrt-independence.chem.py
    -> lists theorem 'sqrt_independence' (the hand proof above).

A float run was not used for anything here.

## 8. Feature retry: integers and explicit finite sets

The editable chemlean at `6f04e153` has whole-number checker atoms (ADR 39) and `least`/`greatest`
for written-out lists (ADR 40). Neither reaches this statement:

- There is no set type, no indexed family `s_1..s_n` with symbolic `n`, no `forall i < n`, and no
  induction on `n` adding a member. `least`/`greatest` take one list whose length is fixed in the
  program. Writing the claim for `n = 1, ..., K` is still finitely many lengths, not the statement.
- At a fixed length the vocabulary is still missing: no squarefree predicate, no rational-valued
  unknowns (real coefficients make the claim false), no `not in Q`, and a concrete non-square
  `sqrt(2)` is inexact and cannot enter a theorem.
- The hand proof is an induction on `n`, and no chemlean rule states that induction.

The `sorry` `sqrt_independence` stays. This is an expressiveness gap, not a mathematical one. The
probes and exact outputs are in `a1-sqrt-independence.feature-retry.md`. No theorem was proved, so
nothing is strict; a future success is CANDIDATE STRICT only, pending the chemlean follow-up PR.
