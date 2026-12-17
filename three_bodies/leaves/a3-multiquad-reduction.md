# a3: polynomials in inverse pair distances are exact elements of K

Node A, kind reduction. Status: **proved-conditional**. Every step is shown
below except three named `sorry`s: a1 (hand proof in another file), the
induction over an arbitrary polynomial, and the gcd ring law of the map
algorithm. Since 2026-12-17 the first is no copy: the program calls a1's own
`sqrt_independence`, so it lists two `sorry`s of its own and a1's. The statement
needs one correction (Section 1).

Feature retry at totum main `6f04e153`: the general algebraic core is now
stated over symbolic positives and checked by totum, not sampled. Six
general theorems are proved in `a3-multiquad-scalar-package.totum.py`; a3 keeps
their public names as wrappers through `use`. The two remaining gaps need integer
gcd/squarefree arithmetic and an induction over polynomial terms, which the
new integer and finite-set features do not supply. The exact outputs and the
missing features are in
[`a3-multiquad-reduction.feature-retry.md`](a3-multiquad-reduction.feature-retry.md).

## Joins made by reading, and sources

- **J1 (lemma a1).** Square roots of positive rationals with pairwise
  non-square ratios are linearly independent over Q. Proved by hand in
  `a1-sqrt-independence.md`, which I read. No program checks it. Here it was
  the `sorry` `sqrt_independence_needed_for_zero_test`; since 2026-12-17 that
  theorem calls a1's `sqrt_independence`, which states it for every finite set of
  squarefree integers. Used for: the zero test, the uniqueness of the d-form
  (Section 3), and the degree of K.
- **J2 (lemma a2).** `radical_sign` is sound and halts when some merged
  coefficient is nonzero. Hand proof in `a2-radical-sign-sound.md`, which I
  read. It rests on a1. Used only for the sign step.
- **J3.** That the Python in the `.totum.py` is the algorithm of Section 4
  for all inputs is read from this file. The general algebraic identities are
  now checked for every positive datum (Section 4); the map's gcd key
  operation is a named `sorry`.
- **J4.** Basic facts, used without proof: `sqrt(a) sqrt(b) = sqrt(ab)` for
  positive reals; a positive rational p/q equals `s m^2` with `s` a
  squarefree integer and `m` rational (a1, Section 2, proved there).
- **J5.** The 64 checked identities are only a pairwise multiplication table,
  not a checked closure proof for arbitrary finite Q-linear combinations. The
  induction on the degree of an arbitrary polynomial P, from that table to
  every monomial of P, is a hand step. It is the `sorry`
  `every_polynomial_in_inverse_distances_lies_in_the_span`. No finite list of
  polynomials stands in for it.
- **J6.** The two checked triple-product theorems assume only the special
  relation `s_23 = s_12 s_13`. A general rank-two merge has
  `s_23 = s_12 s_13 / gcd(s_12,s_13)^2`; its extra reduction is not checked.
- Sources read: `three_bodies/b_critical_energy.py`, function `compare`
  (lines 29 to 140), and `_rational_sqrt`, `LEAF_B.md` (tree and the F1 and
  F2 text), `a1` and `a2` md files. **Notes 79 and 117 were not read.**
  Nothing here rests on them. I did not re-read `b_radical_sign.py`; I use
  `radical_sign` through its a2 proof.
- No float is used anywhere. The checks in the `.totum.py` are exact.

## 1. Statement, and one correction

Data: rational masses `m_i > 0`, a rational `G`, rational positions
`x_i` and velocities `v_i` in R^3 (planar is the case of zero third
coordinate). No two bodies coincide. Put `q_ij = |x_i - x_j|^2`. Each
`q_ij` is a positive rational. This does not depend on which body is far.
Put `r_ij = sqrt(q_ij)` and `K = Q(r_12, r_13, r_23)`.

**Claim as given.** `K` has degree dividing 8, and a Q-basis is the eight
monomials `1, r_12, r_13, r_23, r_12 r_13, r_12 r_23, r_13 r_23, r_12 r_13 r_23`
"after merging square classes".

**What is true.** The degree of K is `2^k`, where `k` is the rank in
`Q*/Q*^2` of the classes of `q_12, q_13, q_23`, so `k` is 0, 1, 2 or 3.
It divides 8. The eight monomials always **span** K. They are a basis only
when `k = 3`. If `k < 3` they are dependent. For example `q_12 = 2`,
`q_13 = 8`: then `r_13 = 2 r_12` and `r_12 r_13 = 4` is rational. So
"basis of eight monomials" is false in the degenerate cases, which are the
cases the task cares about. The correct basis is the one in Section 3.
(`expansion_of_eight_monomials_is_a_spanning_set_not_a_basis` checks the
example.) The word "after merging" in the task repairs this only if the
merge is taken to drop the dependent monomials; Section 3 does so precisely.

**Theorem (a3).** Let `P` be a polynomial over Q in three variables and put
`y_ij = 1/r_ij`. Then `P(y_12, y_13, y_23)` is an element of K. It is
computed with exact fractions by the algorithm of Section 4. Assuming a1:

1. It is zero if and only if all coefficients of its d-form vanish.
2. Its sign is given by `radical_sign` on its d-form, and the search halts.

Every quantity of the task is such a value (Section 5).

## 2. Squarefree parts

For a positive rational `q = u/v`, write `uv = s k^2` with `s` the product
of the primes of odd exponent in `uv`. Then `q = s (k/v)^2`. Put
`m = k/v`. This `s` is unique, a squarefree positive integer, and
`q/q'` is a rational square if and only if `s = s'` (a1, Section 2).

Write `s_ij` and `m_ij` for `q_ij = s_ij m_ij^2`. Then
`r_ij = m_ij sqrt(s_ij)` and

    1/r_ij = sqrt(s_ij) / (m_ij s_ij).

So `y_ij` is a rational multiple of a single `sqrt(s_ij)`. The inverse
is in K without any division in K.

## 3. The d-form

Let `T` be the set of squarefree integers dividing `s_12 s_13 s_23`.
Let `D` be the subset of `T` generated by `s_12, s_13, s_23` under the
operation `d * e = d e / gcd(d,e)^2`. Under this operation `D` is a
subgroup of an elementary abelian 2-group. Its order is `2^k`, with `k`
the rank in Section 1. Every element of `D` is a squarefree integer.

**Fact 1 (product rule).** For squarefree `d, e` with `g = gcd(d, e)`:

    sqrt(d) sqrt(e) = g sqrt(d' e')   with d' = d/g, e' = e/g,

and `d' e'` is squarefree, because `d'` and `e'` are squarefree and
coprime. Proof: `sqrt(d) sqrt(e) = sqrt(de) = sqrt(g^2 d'e') = g sqrt(d'e')`.
The product `d' e'` is the group product `d * e` above.

**Fact 2 (span).** `K = Q(sqrt s_12, sqrt s_13, sqrt s_23)`, because
`r_ij = m_ij sqrt(s_ij)`. By Fact 1 the Q-span of `{sqrt(d) : d in D}`
contains `1` (the identity of D is 1, from `d * d = 1`), is closed under
multiplication, and contains each generator `sqrt(s_ij)`. It is a
Q-algebra which is finite dimensional and a domain (it sits inside R), so
it is a field. It contains the three generators, so it equals K.

**Fact 3 (basis, uses a1).** The numbers `sqrt(d)`, `d` in `D`, are
distinct squarefree integers, so by a1 they are linearly independent.
With Fact 2 they are a Q-basis of K, and `[K : Q] = |D| = 2^k`.

**Definition.** The *d-form* of `z` in K is the unique family of
rationals `(c_d)_{d in D}` with `z = sum c_d sqrt(d)`. Unique by Fact 3.

**Merged classes are handled by construction.** Say `s_12 = s_13 = s`
(this is exactly "`q_12 q_13` is a rational square", and it includes
`q_12/q_13` square). Then `D` is generated by `s` and `s_23`, with rank at
most 2. The monomial `r_12 r_13 = m_12 m_13 s` is the rational
`m_12 m_13 s` times `sqrt(1) = 1`. In the d-form this is the entry at
`d = 1`. There is no separate "monomial" coordinate that could disagree
with it. The same holds when `s_23 = s_12 s_13 / gcd^2` (rank 2 from
three classes): `r_12 r_13 r_23` is rational. The d-form never uses the
eight monomials, only the squarefree classes, so no case split is needed.

## 4. Algorithm

Input: the data of Section 1 and a polynomial `P` over Q, given as a
sum of terms `coef * y_a y_b ... y_c` with indices in the three pairs.

1. Compute `q_ij` as exact fractions. Factor `numerator * denominator`
   of each `q_ij` (trial division suffices in principle; this is the
   only factoring). Get `s_ij` and `m_ij` (Section 2).
2. Represent a value as a finite map `d -> c_d`, `d` squarefree, `c_d`
   nonzero rational. Represent `y_ij` as `{s_ij : 1/(m_ij s_ij)}`.
3. Sum: add maps entrywise, drop zeros.
4. Product: for entries `(d, c)`, `(e, f)` add `c f gcd(d,e)` at key
   `(d/g)(e/g)`, `g = gcd(d,e)` (Fact 1). Drop zeros. No new factoring
   is needed. Every key stays a squarefree divisor of `s_12 s_13 s_23`.
5. Evaluate `P` by sums and products. The map is closed under both.

Size: at most `|D| <= 8` entries at every step. A polynomial with `t`
monomials of degree `n` costs about `t n` products of maps of size at
most 8, in exact fractions.

**Correctness.** Steps 3 and 4 compute the sum and the product in K,
by Fact 1 and distributivity. The map after step 5 is the d-form of
`P(y)` by uniqueness (Fact 3), once zero entries are dropped.

What totum now checks for every positive datum, not on samples:

- `inverse_distance_is_a_rational_multiple_of_the_root`: `1/r = u/(m s)`
  from `r = m u` and `u^2 = s`.
- `same_class_inverse_distances_are_rational`: if `s_12 = s_13 = s` then
  `(1/r_12)(1/r_13) = 1/(s m_12 m_13)`, replacing the old 7 x 5 x 5 grid.
- `square_root_product_rule`: `u v = g w` from `d = g d'`, `e = g e'`,
  `u^2 = d`, `v^2 = e`, `w^2 = d' e'`. This is Fact 1's identity, without
  assuming `g` is the gcd.
- `the_eight_monomials_span_is_closed_under_products`: all 8 x 8 = 64 pairwise
  products of the eight monomials (a complete multiplication table, not a
  sample). This does not by itself check products of arbitrary finite Q-linear
  combinations; the stable function name is broader than the checked content.
- `triple_root_product_in_rank_two` and
  `inverse_product_of_three_pairs_reduces_to_the_roots`: two algebraic identities
  for the special triple-product relation `s_23 = s_12 s_13` only. They do not
  cover a general rank-two merge, which needs the denominator `gcd(s_12,s_13)^2`.

Two steps are still named `sorry`:

- `every_polynomial_in_inverse_distances_lies_in_the_span` is the induction
  from the 64-pair table through arbitrary finite linear combinations to every
  monomial of an arbitrary `P`. totum has no term or list type and no
  program-usable whole exponents with parity.
- `the_d_form_product_is_a_ring_product_for_every_class_set` is the gcd key
  law. totum cannot state `gcd(d,e)` or squarefree in a proof.

The old random and grid checks remain in the file as `assert`s, marked as
evidence. They are not offered as the proof. The proof of those two steps
is Fact 1 plus the ring axioms of R (hand), or a future totum rule.

**Zero test (assuming a1).** `z = 0` iff the map is empty. If the map is
empty, `z = 0`. Conversely if some `c_d != 0`, the `sqrt(d)` are independent
(a1), so `z != 0`.

**Sign (assuming a1 and a2).** The keys are already distinct squarefree
integers, hence already merged in the sense of `radical_sign`. Call
`radical_sign([(c_d, d)])`. By a2 part 3 the answer is the sign of `z`
whenever it returns. By a2 part 4, since some `c_d != 0`, it returns. If the
map is empty the sign is 0. a2 expands each `sqrt(d)` as a rational
bracket by `isqrt(floor(d 4^b))`. This is the "sqrt of a rational"
expansion of the task. The monomials never enter.

## 5. Which node-A quantities are in K

All of these are polynomials in the `y_ij` with rational coefficients.
Rationals used: masses, `G`, positions, velocities, and the
centre-of-mass shift, all rational because the data are.

- Pair energy `E_ij = (1/2) mu_ij |v_i - v_j|^2 - G m_i m_j y_ij`, with
  the reduced mass and the relative velocity rational.
- Total energy `E = T - G sum m_i m_j y_ij`. `T` is rational.
  (`compare` forms exactly this, `potential_terms`, with `coefficient/distance`.)
- `I` and `L`. `I = sum m_i |x_i - c|^2` and `L = sum m_i (x_i - c) x (v_i - w)`
  are rational (c, w the centre of mass position and velocity). `|L|^2`
  is rational.
- `u = E_in - E`: difference of two such elements.
- `E |L|^2 + I^3/2`: rational times `E`, plus a rational. This is the
  expression `compare` tests, with `CRITICAL_I` there playing the part
  of `I` here. The check
  `critical_expression_sign_on_rank_two_and_rank_three_states` evaluates
  it in d-form on two states and compares the sign with a rational
  enclosure (200-bit `isqrt`) of the same d-form. That check tests the sign
  step only. The reduction itself (`split`, `inv_dist`, `mul`) is tested by
  `d_form_energy_matches_direct_pair_enclosure`, which encloses each
  1/r_ij straight from q_ij and never builds a d-form.
- Any finite Boolean combination of `=, <, >` tests between such values
  is decided exactly, since each test is a zero test or a sign.

Spatial and planar data are one case. Which body is far changes only
which `q_ij` is called "far", not the algorithm.

## 6. What `compare` does and what this adds

`compare` keeps `potential_terms` for the pairs whose `q_ij` is a rational
square (then `y_ij` is rational, `d = 1`), and encloses the rest with
rational intervals of growing precision. It stops when an interval
excludes 0. It never returns when the true value is 0 and some
radical pair remains (it can loop for ever). The d-form gives the zero test
that `compare` lacks, as a finite computation, and it decides the sign
by the same intervals with a terminating guarantee. The task says `compare` also groups
positive coefficients by square class. It does not: the module docstring
(lines 1 to 6) says that grouping is a hand join and "this module supplies the
exact comparison only". The code has no grouping. The d-form groups all terms by class and decides zero first, as in the F1 text of `LEAF_B.md` ("equality is
decidable first, then rational intervals settle either strict sign").

I did not run `compare` on degenerate cases. That `compare` can loop on a
true zero with a radical pair is read from its code (the `while True`
loop returns only on `value_lo > 0` or `value_hi < 0`). It is a remark,
not part of the theorem. I did not check it by running it.

## 7. Where the statement stops

- **Products with a non-rational quotient.** If a predicate needs
  `1/z` for `z` in K non-rational, or `sqrt(z)`, it is outside the
  polynomial claim. `1/z` stays in K (K is a field) and is computed by
  multiplying by the Galois conjugates (sign changes of `sqrt(p)`, one
  per prime, which are automorphisms by a1 Fact 3). I do not prove this
  here and do not need it for node A. `sqrt(z)` (for example a speed
  `sqrt(2 (E - U))`) can leave K and is not covered.
- **Irrational data.** Irrational `G` or masses fall outside. The claim
  is for rational data, as the task says.
- **Cost of factoring.** Step 1 factors integers of the size of
  `numerator * denominator` of `q_ij`. Trial division is correct but may be
  slow for huge inputs. Termination is not affected. Correctness is not
  affected by the method of factoring.
- **Coincident bodies.** `q_ij = 0` has no `y_ij`. The statement
  excludes it, as `compare` does (`coincident bodies`).
- The complexity of the sign loop is not bounded (see a2, "What is not
  shown").

## 8. What is shown and what is not

Shown by hand, in full, given a1: Sections 2 to 5, namely Facts 1 to 3,
correctness of the algorithm, the zero test and the sign. The statement
as given is corrected at one point: the eight monomials are a spanning
set, a basis only for rank 3.

Checked by totum for every positive datum (six general theorems, no
sorry): the inverse-distance formula, the same-class product, the square-root
product rule, the 64 pairwise monomial identities, and two triple-product
identities restricted to `s_23 = s_12 s_13`. The standalone scalar package has
6 theorems about every case, checked again by `certificates.py`. The table is
not a checked finite-linear-combination span closure, and the triple identities
do not cover the general rank-two relation with the `gcd(s_12,s_13)^2` divisor.

Rests on named `sorry`s: a1 (J1), a2 (J2), the induction over an arbitrary
polynomial (J5), and the gcd ring law of the map algorithm (J3). Not shown:
any bound on running time; anything about `1/z` or `sqrt(z)` (Section 7).

Commands run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`
with editable totum main `6f04e153`:

    uv run totum three_bodies/leaves/a3-multiquad-scalar-package.totum.py
    uv run totum --sorries three_bodies/leaves/a3-multiquad-scalar-package.totum.py
    uv run totum --proofs /tmp/a3-multiquad-scalar-package-proofs.json three_bodies/leaves/a3-multiquad-scalar-package.totum.py
    uv run totum three_bodies/leaves/a3-multiquad-reduction.totum.py
    uv run totum --sorries three_bodies/leaves/a3-multiquad-reduction.totum.py
    uv run totum --proofs /tmp/a3-multiquad-reduction-feature-proofs.json three_bodies/leaves/a3-multiquad-reduction.totum.py

All six commands exit 0. The standalone runs report "ok (6 theorems; resting 6
on assumptions)"; its proof export is "ok (6 theorems about every case, checked
again)". The a3 runs report "not finished (6 assertions, 14 theorems; resting 3
on sorry, 6 on assumptions)", and `--sorries` lists the same three sorries. Its
own proof export is "ok (0 theorems about every case, checked again)" because
the six direct universal proofs now live in the imported package. Exact outputs,
including the scoped ruff checks, are in the feature-retry file. In the chem file
`F` is fluorine, so `Fraction` is imported as `Q`. I did not run the full test
suite, by instruction.
