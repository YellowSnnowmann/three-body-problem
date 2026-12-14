# m1-extract-a1-sqrt-independence: mechanical micro-ledger for a1 under A

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child `a1-sqrt-independence` under parent **A** into elementary
obligations with one proof step each, and it names every piece that is not eligible and why.
It claims no strict closure.

## Sources read

- [`a1-sqrt-independence.md`](a1-sqrt-independence.md) and
  [`a1-sqrt-independence.chem.py`](a1-sqrt-independence.chem.py), the whole child.
- [`LEAF_B.md`](../../LEAF_B.md), the row for A and the D-to-Q prose that cites the
  square-free radical argument.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child's status:
  admission leaf, non-strict, under blocked parent A.
- chemlean's `docs/specs/every-case.md` and `src/chemlean/prover.py`, only to decide
  which steps the current prover can show.

No leaf-level dependency ledger is linked from a1. The child names `b_radical_sign.py`,
`notes/79` and `LEAF_B.md`, and says it did not read them and that nothing rests on them.
No other leaf was opened for this ledger.

## The exact remaining claim of a1

Let `q_1, ..., q_n` be positive rationals with `q_i/q_j` not a rational square for `i != j`.
Then `sqrt(q_1), ..., sqrt(q_n)` are linearly independent over `Q`. The child proves this by
hand and holds it as one sorry, `sqrt_independence`. The remaining claim has five parts:

1. **Section 2, reduction.** Every positive rational `p = u/v` is `s*(k/v)^2` with `s`
   square-free; `sqrt(p)` is a rational multiple of `sqrt(s)`; `p/p'` is a rational square
   exactly when the square-free parts agree.
2. **Claim N(n).** For clean `R`, if `s*r_I` is never a rational square, then `sqrt(s)` is
   not in `F(R)`. Induction on `n`, with the two-term extension `F(R) = F'(t)`, `t =
   sqrt(r_n)`, and the subcases `y = 0` and `x = 0`.
3. **Claim B(n).** For clean `R`, the `2^n` roots `sqrt(r_I)` form a basis of `F(R)`.
4. **Section 5, assembly.** Distinct square-free `s_i` are subset sums of the primes dividing
   them, hence distinct basis vectors of a clean multiquadratic field.
5. **Corollary zero test.** `sum a_i sqrt(p_i)` merges by square-free part to
   `sum_s c_s sqrt(s)`, and this is zero exactly when every `c_s` is zero.

Eligible below are only the self-contained real and rational algebra steps. The number
theory, the field theory, the induction, the general finite sums, the analytic sign test and
the finite examples are DROPPED, unweakened, in the last section.

## Eligible obligations

Every row is a self-contained implication over the reals. Hypotheses are exact scalar
antecedents; no row assumes independence, irrationality, field membership, or its own
conclusion. The route names a proposed chemlean theorem; the same claims were checked with
the current prover (all shown). `supplies` says which part of the claim the row feeds.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| A1-01 | `u>0`, `v>0` | `u/v = (u*v)/v^2` | multiply top and bottom by `v`; `v^2 != 0` | Section 2, `p=u/v` rewritten | `the_positive_rational_has_the_denominator_square_form` |
| A1-02 | `p>0`, `s>0`, `m>0`, `p = s*m^2` | `sqrt(p) = m*sqrt(s)` | substitute `p`; `sqrt(s*m^2)=sqrt(s)*sqrt(m^2)=m*sqrt(s)` (A1-06, A1-07) | Section 2, square factor out | `the_square_factor_comes_out_of_the_root` |
| A1-03 | `num>0`, `den>0`, `s>0`, `k>0`, `num*den = s*k^2` | `sqrt(num/den) = (k/den)*sqrt(s)` | `num/den=(num*den)/den^2=s*(k/den)^2`, then A1-01 and A1-02 | Section 2 formula | `the_denominated_radicand_splits_at_its_square_free_part` |
| A1-04 | `q>0`, `q'>0`, `s>0`, `m>0`, `m'>0`, `q=s*m^2`, `q'=s*m'^2` | `q/q' = (m/m')^2` | substitute both, cancel `s`, and `m^2/m'^2=(m/m')^2` | Section 2, forward ratio | `equal_square_free_parts_make_the_ratio_a_rational_square` |
| A1-05 | none | `sqrt(1) = 1` | `1=1^2` and `1>0`; the positive square root is unique | empty product `r_empty=1` | `the_empty_product_has_unit_root` |
| A1-06 | `a>0`, `b>0` | `sqrt(a*b) = sqrt(a)*sqrt(b)` | both sides are positive; squaring gives `a*b` on both | Section 4, product of basis roots | `a_product_of_roots_is_the_root_of_the_product` |
| A1-07 | `a>0` | `sqrt(a^2) = a` | `a` is the positive root of `a^2` | Section 2 and 4, square factor | `the_root_of_a_positive_square_is_its_base` |
| A1-08 | `t>0`, `r>0`, `t^2 = r` | `(x+y*t)^2 = x^2 + r*y^2 + 2*x*y*t` | expand the square and replace `t^2` by `r` | N(n) step (b), after squaring | `squaring_the_two_term_extension_uses_the_root_relation` |
| A1-09 | `s>0`, `sqrt(s) = x+y*t` | `s = (x+y*t)^2` | square both sides of the root equality | N(n) step (b), squaring | `squaring_the_root_equality` |
| A1-10 | `w+b*t = 0`, `b != 0` | `t = -w/b` | move `w` to the other side and divide by `b` | N(n) step (a), algebraic half | `a_nonzero_extension_coefficient_solves_for_the_root` |
| A1-11 | `2*x*y = 0`, `x != 0` | `y = 0` | `2*x != 0`, and a product is zero only if a factor is | N(n) step (b), case split | `a_vanishing_two_term_coefficient_forces_the_other_factor_zero` |
| A1-12 | `s>0`, `sqrt(s) = x+y*t`, `y = 0` | `sqrt(s) = x` | substitute `y=0` | N(n) step (b), `y=0` case | `the_pure_base_case_of_the_two_term_extension` |
| A1-13 | `s>0`, `sqrt(s) = x` | `s = x^2` | square both sides | N(n) step (b), `y=0` case | `the_root_equals_a_base_only_at_its_square` |
| A1-14 | `r>0`, `t>0`, `t^2 = r` | `sqrt(r) = t` | `t` is a positive square root of `r`; it is unique | N(n) step (b), `x=0` case | `a_positive_number_with_the_given_square_is_the_root` |
| A1-15 | `s>0`, `r>0`, `y>0`, `t>0`, `t^2=r`, `sqrt(s)=y*t` | `sqrt(s*r) = y*r` | `sqrt(s*r)=sqrt(s)*sqrt(r)=(y*t)*t=y*r` (A1-06, A1-14) | N(n) step (b), `x=0` case | `the_pure_root_case_multiplies_into_y_times_r` |
| A1-16 | `s>0`, `r>0`, `y>0`, `t>0`, `t^2=r`, `sqrt(s)=y*t` | `s = r*y^2` | square `sqrt(s)=y*t` and use `t^2=r` | N(n) step (b), `x=0` case | `the_pure_root_case_squares_to_r_times_y_squared` |
| A1-17 | `s>0` | `sqrt(s) > 0` | a positive number has a positive root | rules out the degenerate both-zero case | `a_positive_radicand_has_a_positive_root` |
| A1-18 | `c1=0`, `c2=0`, `s1>0`, `s2>0` | `c1*sqrt(s1)+c2*sqrt(s2) = 0` | substitute the zero coefficients | Corollary, backward direction | `a_merged_coefficient_vector_of_zeros_gives_the_zero_sum` |
| A1-19 | `s>0`, `sqrt(p1)=m1*sqrt(s)`, `sqrt(p2)=m2*sqrt(s)` | `a1*sqrt(p1)+a2*sqrt(p2) = (a1*m1+a2*m2)*sqrt(s)` | substitute the two root equalities and collect `sqrt(s)` | Corollary, two-term merge | `two_terms_with_one_square_free_part_merge_into_one_coefficient` |
| A1-20 | `rI>0`, `rn>0`, `t>0`, `t^2 = rn` | `sqrt(rI)*t = sqrt(rI*rn)` | `sqrt(rI)*t=sqrt(rI)*sqrt(rn)=sqrt(rI*rn)` (A1-14, A1-06) | Claim B(n), basis multiplication | `a_basis_root_times_the_generator_is_the_product_root` |

A1-05 covers the empty index in `r_empty=1` and the empty subset in Section 5. A1-06 and
A1-20 cover the machine-checkable half of join J3 (`sqrt(a)sqrt(b)=sqrt(ab)`); the tower-law
half of J3 is D-FIELD3. No row states that any set of roots is independent.

## Coverage of the claim

- **Section 2.** A1-01 rewrites `u/v`. A1-02 lifts `s` out of the root. A1-03 is the exact
  formula `sqrt(num/den)=(k/den)sqrt(s)`. A1-04 is the forward ratio direction. The
  existence of `s,k` is D-NT1; uniqueness of `s` is D-NT2; the reverse ratio direction and
  the transfer of independence are D-NT2 and D-TRANSFER.
- **N(n), base `n=0`.** `F` is `Q` and `sqrt(s)` is irrational for a non-square `s`. This is
  D-BASE (number theory and field degree). No eligible row is left.
- **N(n), step `n-1` to `n`.** Building `F(R)=F'(t)` and the finite-product bookkeeping
  `r_n*r_I=r_{I∪{n}}` are D-FIELD1 and D-PROD. Part (a): A1-10 is the algebraic half of
  `a+b*t=0` giving `t=-a/b`; membership `t∈F'` and `1,t` independence are D-FIELD1, and the
  application of N(n-1) with `s:=r_n` is D-INDUCT. Part (b): A1-09 then A1-08 square the
  extension. The step from the equality to `2*x*y=0` is D-COEFF (linear independence over a
  subfield). A1-11 splits `2*x*y=0`. The `y=0` case is A1-12 and A1-13, then D-INDUCT for the
  N(n-1) contradiction. The `x=0` case is A1-14, A1-15, A1-16, then D-INDUCT. The both-zero
  case is excluded by A1-17. The final membership contradiction is D-CLOSE.
- **B(n).** The base is D-BASE. `t∉F'`, `F(R)=F'+F't`, and the tower law are D-FIELD3.
  A1-20 (with A1-06) is the product `sqrt(r_I)*sqrt(r_n)=sqrt(r_I*r_n)`. That the products
  form a basis is D-FIELD3. A1-05 covers the empty basis vector.
- **Section 5.** D-NT3 (a product of distinct primes is square-free and above 1), D-BASIS
  (each `s_i` is a basis vector and a subset of a basis is independent), and D-NT1 cover it.
  A1-05 covers `s_i=1` from the empty subset.
- **Corollary.** A1-19 is the two-term merge; A1-18 is the backward zero direction. The
  general `m`-term merge and the `c_s` formula are D-GENSUM. The forward direction, "zero sum
  forces every `c_s=0`", is the independence theorem itself, D-INDEP.
- **Section 6.** The sign test and interval separation are D-ANALYSIS. The integer routines
  and their examples are D-NUM. Nested roots, products of different roots beyond A1-06, and
  division by a sum of roots are D-OUT.

Every clause of the claim is either an eligible row or a named dropped piece below. Nothing is
left unaccounted for.

## DROPPED (ineligible, with reason)

**D-NT1 existence of the square-free decomposition.** `uv = s*k^2` with `s` square-free, as
the product of primes with odd exponent. Reason: it needs unique prime factorization and a
square-free predicate. chemlean has no integers, divisibility, primes, or finite
factorization rule, so this is an unproved read-only join (J2) and external number theory.
A1-03 assumes the decomposition exists; it does not produce it.

**D-NT2 uniqueness of the square-free part, and the reverse ratio direction.** `s*m^2 =
s'*m'^2` with `s,s'` square-free forces `s=s'`, by comparing prime exponents. Reason: the
same missing integer number theory (J2). It also supplies "`p/p'` a rational square only if
the square-free parts agree".

**D-NT3 the clean field in Section 5.** A product of distinct primes is a square-free integer
above 1, hence not a square. Reason: unique factorization and the square-free predicate, an
unproved read-only join, not a chemlean statement.

**D-TRANSFER independence is the same after multiplying by `m_i`.** The finite
linear-algebra argument over `Q` that turns independence of `sqrt(s_i)` into independence of
`m_i sqrt(s_i)`, `m_i != 0`. Reason: it quantifies over all coefficient vectors and uses the
independence predicate, which chemlean cannot state. A1-19 only merges two fixed terms.

**D-BASE base case `N(0)` and `B(0)`.** `F` is `Q`; a positive rational that is not a rational
square has an irrational root. Reason: irrationality of `sqrt` needs the number theory of
D-NT2, and `F=Q` is a field-degree statement. External, not elementary real algebra.

**D-PROD finite-product bookkeeping.** `r_n*r_I = r_{I∪{n}}` for every finite subset `I`, and
the check that clean `R` gives the hypothesis of N(n-1) at `s:=r_n`. Reason: a statement over
all finite subsets is not expressible in chemlean's language; only fixed finite products are.

**D-FIELD1 `t` is not in `F'` and `1,t` are independent over `F'`.** Part (a) of the step.
Reason: it applies N(n-1) (D-INDUCT) and uses vector-space independence over a subfield, an
unproved read-only join (J3). A1-10 keeps only the algebraic implication.

**D-COEFF the coefficient of `t` is zero.** From `s = U + V t` with `s,U,V` in `F'` and `t`
not in `F'`, conclude `V=0`. Reason: this is linear independence over a subfield, an unproved
read-only join (J3), and the central field-theory step of the proof. No hypothesis here would
be anything but the desired conclusion in disguise, so it is dropped, not restated.

**D-FIELD3 the multiquadratic basis.** `F(R)=F'+F't` with `t^2 in F'`, the tower law, and the
claim that products of bases are bases. Reason: field degree and the tower law, an unproved
read-only join (J3). A1-06, A1-20 and A1-05 keep only the symbolic products.

**D-INDUCT the induction and its applications.** The induction principle on `n`, and each
application of `N(n-1)` to `R'` with `s:=r_n`, `s`, or `s*r_n`. Reason: a proof schema plus
field membership, outside chemlean's exact algebra.

**D-CLOSE the final contradiction.** `sqrt(s)` not in `F(R)` from the failure of both
subcases, and `sqrt(s)` not in `F'` contradicting `sqrt(s)=x`. Reason: field membership and
logical assembly over the field, not a scalar identity.

**D-BASIS Section 5 assembly.** Each `s_i` is a square-free divisor of `p_1...p_k`, the
`2^k` roots are a basis, and a subset of a basis is independent. Reason: D-NT3 plus the basis
theory of D-FIELD3.

**D-GENSUM the general zero test.** `sum_{i=1}^m a_i sqrt(p_i) = sum_s c_s sqrt(s)` for
arbitrary finite `m`, and `c_s = sum_{s_i=s} a_i m_i`. Reason: chemlean has no general finite
sum or product over an index set. A1-18 and A1-19 cover only one and two terms.

**D-INDEP the forward zero test.** A zero sum forces every merged coefficient `c_s` to be
zero. Reason: this is exactly the independence theorem, the child's own conclusion. It is not
restated as a hypothesis or an obligation.

**D-ANALYSIS the sign decision procedure.** A nonzero real is separated from zero by halving
intervals, so the sign search terminates. Reason: external one-variable analysis and
termination, outside exact algebra; also numerical in spirit.

**D-NUM finite and numerical evidence.** The four assert examples (`squarefree_part(8)=2`,
`split(9,4)=(1,3/2)`, and the `is_zero` samples), the one-instance theorem
`merged_zero_implies_value_zero`, and any float run. Reason: finite instances and numerical
evidence, not the general claim. They do not prove `is_zero` exact.

**D-JOIN read-only hand joins.** J1, the whole hand proof held as `sqrt_independence`; J2,
that the integer routines are right for every input; and the tower-law half of J3. Reason:
read-only joins no program checks. The provable half of J3 is A1-06 and A1-07.

**D-OUT out of scope.** Nested roots, products or quotients of different roots beyond
A1-06, sums whose radicands are not rational, and division by a sum of roots. Reason: the
child itself excludes these; they are not part of this claim.

**D-A06, D-A15, D-WAVE.** Empty for this child. a1 uses no definite integral or FTC (A06),
no symbolic trigonometry or `pi` (A15), and no wave-integral composition or phase averaging.

## What this does and does not do

This file isolates 20 eligible elementary obligations. It does not prove a1, does not prove
N(n) or B(n), and does not claim strict closure. The number theory, field theory, induction,
general finite sums and analytic sign test remain in DROPPED, unweakened and unproved. No
existing file was edited and no chemlean program was written for this extraction.
