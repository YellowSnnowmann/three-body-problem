# r2-g10-textbook-mod3-descent: 3 is not a sum of two rational squares

Status: **reduced.** The statement is true and well posed (c > 0 is needed: a = b = c = 0
solves it). Every step is shown by program except two named sorries. Both are textbook
facts about whole numbers. A model shows that no program built only from identities,
residue tables and Euclidean division can remove the second one.

Program: `r2-g10-textbook-mod3-descent.chem.py`. `uv run chemlean` on it says
`not finished (15 theorems; resting 2 on sorry, 6 on assumptions)`, exit 0.
`--sorries` lists two sorries, both inside
`a2_plus_b2_equals_3c2_has_no_whole_solution_with_c_positive`:

- `one_step_lift_by_euclidean_division`
- `every_c_k_is_a_whole_number_at_least_one_by_induction_on_k`

## Joins by reading (no program checks these)

- J1. The k-step identity (`repeats`), the sorry on C_k, and Archimedes (`for_each_n`) are
  put together by reading. `joined` takes neither `repeats` nor `for_each_n`, and
  `for_each_n` cannot be used by other theorems (each-n.md says so). The join: item 4 gives
  c = 3^k C_k for every k; the sorry gives C_k >= 1; item 5 then gives c <= 0, against c > 0.
- J2. The model ring R: that it is a discretely ordered ring with Euclidean division by 9,
  and that this blocks every proof that uses only such facts. The program checks the
  computations in R on the elements named, and for k = 0..40. The general case is below.
- J3. Clearing denominators: rational y, z can be written a/c, b/c with a common whole
  c > 0. (The identity behind it is checked.)

## Sources

- Classical infinite descent (Fermat). **Not read.** Written from memory.
- Shepherdson, "A non-standard model for a free variable fragment of number theory" (1964):
  a model of open induction where sqrt 2 is rational. **Quoted from memory, not read.**
  Nothing rests on it. The model below is built and checked here, and it is the same idea.

## Statement

There are no whole numbers a, b, c with c > 0 and a^2 + b^2 = 3 c^2. So y^2 + z^2 = 3 has
no rational solution.

## What the first pass left, and what this pass does

The first pass left one sorry: "division algorithm and well-ordering". This pass asks
which part of that is truly needed. It splits the descent into a finite part, an infinite
part on real numbers, and one induction that needs the word "whole".

## Proof, step by step

1. **Rational to whole.** y = a/c, z = b/c. Then (y^2 + z^2 - 3) c^2 = a^2 + b^2 - 3c^2.
   Program: `a_rational_solution..._clearing_denominators`.
2. **Residues.** Mod 9, a^2 + b^2 = 3c^2 has 27 solutions among 729 triples. In all of them
   a, b, c are 0 mod 3. Program: `mod_nine_table_forces_all_three_to_be_multiples_of_three`,
   and the two mod 3 tables.
3. **One-step lift (sorry 1).** If a, b, c are whole and a^2 + b^2 = 3c^2, then a/3, b/3,
   c/3 are whole. Proof: Euclidean division writes a = 9q + r with r in 0..8, and the same
   for b, c. Then a^2 = r^2 mod 9, so the residues satisfy the table of step 2, so each r is
   0 mod 3, so 3 divides a, b, c. This is about one triple. It uses no induction beyond the
   division algorithm itself. chemlean has no word for "whole" or for "divides", so it is a
   sorry.
4. **The identity of one step.** (3a)^2 + (3b)^2 - 3(3c)^2 = 9(a^2 + b^2 - 3c^2), and
   0 < c < 3c. Program: `dividing_a_solution_by_three...`.
5. **k steps (program, `repeats`).** Start at (a, b, c, P = 1). One step sends
   (A, B, C, P) to (A/3, B/3, C/3, 3P). With c > 0 the program shows that always
   - P^2 (A^2 + B^2 - 3C^2) = a^2 + b^2 - 3c^2,
   - P C = c, P >= 1, C > 0.

   So after k steps P = 3^k and C = C_k = c / 3^k, and a solution stays a solution.
   Program: `after_k_divisions_by_three_the_triple_is_c_over_three_to_the_k...`. This holds
   for real numbers. It says nothing about whole numbers.
6. **C_k is whole and at least 1 (sorry 2).** By induction on k: the triple after 0 steps is
   whole; if the triple after k steps is a whole solution, step 3 makes the next one whole,
   and step 5 makes it a solution. A whole number above 0 is at least 1. This is the one
   induction in the proof. `repeats` cannot carry it, because its invariants are polynomial
   claims about real numbers, and "whole" is not one.
7. **Archimedes (program, `for_each_n`).** If for each k there is C_k >= 1 with
   c = 3^k C_k, then c <= 0, since 3^k passes c + 1 for some k. Program:
   `a_number_that_is_three_to_the_k_times_at_least_one_for_each_k_is_not_positive`.
8. **Join (J1).** Steps 5, 6, 7 give c <= 0, against c > 0. So there is no solution.

The first pass used "take c least" (well-ordering). This pass needs no least element. It
needs only: Euclidean division (sorry 1), and an induction on k for one predicate
(sorry 2). Archimedes, which the first pass hid inside well-ordering, is now shown.

## Why sorry 2 cannot be removed with the tools at hand (the model)

Let K = Q(sqrt 3), a real field. Let R be the set of polynomials in t with coefficients
in K whose constant term is a whole number. Order R by "t is above every number": f > 0
when the coefficient of the top power of t is positive.

- R is a ring: constant terms add and multiply as whole numbers.
- R is discretely ordered: nothing lies strictly between 0 and 1. A polynomial of degree
  0 is a whole number. One of degree 1 or more is above every number or below every
  number.
- R has Euclidean division by 9 (and by 3): f = 9 q + r, with r the constant term of f
  mod 9, and q = (f - r) / 9. The constant term of q is whole, so q is in R.
  Program: `in_the_model_every_element_has_a_residue_mod_nine` (on samples).
- In R, a = sqrt(3) t, b = 0, c = t is a solution with c > 0.
  Program: `in_the_model_ring_a_squared_plus_b_squared_is_three_c_squared_with_c_positive`,
  with sqrt 3 written exactly as turn(1/12) + turn(-1/12).
- Step 3 holds in R, for every solution in R, by the same proof: if a whole number n is in
  9R, then n = 9q with q constant, so n/9 is whole. So the mod 9 table lifts to R.
- Steps 5 and 6 hold in R for every standard k: t / 3^k is in R and is above 1.
  Program: `in_the_model_every_descended_triple_is_in_R...` checks k = 0..40.

What fails in R is step 7: t is above 3^k for every k. R is not Archimedean.

So any proof that uses only the ring rules, the order, the residue tables, and Euclidean
division is also a proof about R, where the claim is false. No such proof exists. A proof
has to use that whole numbers are standard: either an induction over them (sorry 2, or
well-ordering), or that they are real numbers where Archimedes holds, together with an
induction that carries "whole" through k steps. chemlean gives the Archimedes half
(`for_each_n`), and not the induction half.

The same model also shows that "a solution has 3 | a, b, c" plus "dividing by 3 gives a
smaller solution" are both true in R, so the first pass's finite facts could never close
the gap by more tables.

## The 3-adic valuation form

Another route needs this one fact instead of sorry 2:

- V3. Every whole x != 0 is 3^k m with k a whole number >= 0 and m not divisible by 3.

From V3 the rest is finite. Write a^2 + b^2 = 9^k (a1^2 + b1^2) with not both of a1, b1
divisible by 3 (k = least of the two valuations), so a1^2 + b1^2 is 1 or 2 mod 3.
Write 3c^2 = 3 * 9^j m^2 with m^2 = 1 mod 3. If k <= j then a1^2 + b1^2 = 3 * 9^(j-k) m^2
is 0 mod 3; if k > j then m^2 = 3 * 9^(k-j-1) (a1^2 + b1^2) is 0 mod 3. Both are false.
V3 is false in R (t is no 3^k m), and its proof is an induction too. It is not smaller
than sorry 2, only different. chemlean has no 3^k for a whole unknown k, so it is not
coded.

## What would close it

A chemlean rule of induction on whole numbers, or a predicate "whole" that `repeats` can
keep, with its part in `certificates.py`, tests and an ADR. That is a chemlean pull
request. It is not made here. The checker was not touched.

## Evidence only

No solution with c <= 120 (`no_solution_with_c_up_to_120_evidence_not_proof`). Not proof.
The model checks for k = 0..40 are exact, but they check named elements only; the general
claims about R are J2.

## Effect on the parent

In `f3-no-rational-lagrange-cp.chem.py`, the sorry `three_is_not_a_sum_of_two_squares` can
be narrowed to the two sorries named here. That file is not edited by this leaf.
