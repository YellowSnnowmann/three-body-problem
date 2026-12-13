# b4-f-foundations-multiquadratic-independence-and-sign

Node F foundations, outside subtree H. Carries inventory residuals **f-foundations-r1**
(the a1 `sqrt_independence` sorry) and **f-foundations-r2** (the a2
`a_nonzero_sum_halts_and_zero_returns_zero` sorry). It supersedes `a1-sqrt-independence`
and `a2-radical-sign-sound` for these two residuals; those files are not edited. Nothing
here depends on subtree H.

Kind: textbook, with complete hand proofs and a program that checks the finite algebra on
two independent exact engines.

**Status: proved-conditional (corrected).** One sub-clause of the parent lemma is false and is refuted
here: "for distinct squarefree `d_i > 1` the `2^n` monomials form a `Q`-basis" fails for
`d = (2, 3, 6)` (Section 1.7). The corrected basis statement (the a3 correction) is proved,
and the true independence theorem behind r1 and both sign tests behind r2 are proved. There
is no `sorry`. **Strict closure is not claimed, and Part 4 proves exactly why it cannot
be reached inside this project:** the coefficient in r1 and in the termination of r2 is a
*rational*, and chemlean quantifies only over the reals, over which the independence
statement is *false* (machine-checked counterexample). So the field-theoretic steps are
complete hand proofs no chemlean rule can state, and closing them would need an assistant
with a rational or integer type and field theory (a new chemlean rule is a separate PR, not
this leaf).

## Sources, read or quoted

Read in full inside the repo: `a1-sqrt-independence.md` and `.chem.py`;
`a2-radical-sign-sound.md` and `.chem.py`;
`r2-g10-textbook-sqrt-independence-induction.md` and `.chem.py`;
`b4-f-foundations-span-basis-and-tower.md` and `.chem.py`; `LEAF_B.md`; `CONTINUE.md`;
`three_bodies/leaves/README.md`; `ROUND2.md`; `B-NONH-AUDIT.md` section 1; the chemlean
docs `language.md`, `every-case.md`, `cases.md`, `each-n.md`.

Quoted by name only, **not read**, and nothing rests on them: Besicovitch, *J. London
Math. Soc.* 15 (1940) 3-6; Mordell, *Amer. Math. Monthly* (1953). The classical
independence theorem is proved from scratch in Part 1, so no outside result is used.

No float and no `Decimal` appears in the program or supports any claim. The exact
`Algebraic` numbers use chemlean's own cyclotomic engine; every one is exact.

## Joins made by reading (no program checks them)

1. The hand proofs below: the field induction N(n) / B(n) (Sections 1.3-1.4), the r1
   theorem (1.5), the zero-test corollary (1.6), the a2 termination argument (2.3), and the
   recursive sign test's soundness and termination (2.4-2.5). The program checks the finite
   algebra, the universal rows, a finite recursion and its measure, not these general steps.
2. That the Python in the `.chem.py` implements the stated formulas for every input is read
   from this file. The program checks stated grids, the finite ranks, a finite recursion,
   the measure edges, and the universal sign-table rows.
3. Part 4: that chemlean cannot state a rational coefficient. An argument about the
   language, read from its docs, evidenced by the machine-checked real counterexample
   (`real_coefficients_break_independence`).
4. `sqrt(a) sqrt(b) = sqrt(ab)` for positive reals, and `sqrt(q) 2^b - floor(sqrt(q) 2^b)`
   in `[0, 1)`. Elementary, used throughout.

---

## Part 1. The independence theorem and the corrected basis (r1)

### 1.1 Statements, and the clause that is false

The parent lemma asks two things of part (a):

* **(I) Independence.** A rational combination of the square roots is zero iff every
  coefficient is zero. Precisely (a1): let `q_1, ..., q_n` be positive rationals with
  `q_i / q_j` not the square of a rational for `i != j`. Then `sqrt(q_1), ..., sqrt(q_n)`
  are `Q`-linearly independent.
* **(B) Basis.** For distinct squarefree integers `d_1, ..., d_n > 1`, the `2^n` monomials
  `prod_{i in S} sqrt(d_i)` form a `Q`-basis of `K = Q(sqrt d_1, ..., sqrt d_n)`.

(I) is true and is exactly what r1 needs. (B), **as stated with only "distinct squarefree",
is false**: take `d = (2, 3, 6)`. These are distinct squarefree and `> 1`, but
`sqrt 2 * sqrt 3 = sqrt 6`, so the monomial for `S = {1,2}` equals the monomial for
`S = {3}`. Two of the eight monomials coincide, so they are not a basis (Section 1.7). The
correct hypothesis is that the classes of the `d_i` in `Q*/Q*^2` are `F_2`-independent
("clean"); then (B) holds. This is the same correction a3 records for the eight monomials
of node A, and `b4-f-foundations-span-basis-and-tower` states it for three generators.

### 1.2 Reduction to squarefree integers

Every positive rational `q = u/v` is `(uv)/v^2`. Factoring the integer `uv = s k^2` with
`s` the product of the primes of odd exponent gives a unique squarefree `s` and
`q = s m^2` with `m = k/v > 0` rational. If `q = s m^2 = s' m'^2` with `s, s'` squarefree
then `s/s' = (m'/m)^2` is a rational square; comparing prime exponents forces `s = s'`. So
`q_i / q_j` is a rational square exactly when `s_i = s_j`, and `sqrt(q_i) = m_i sqrt(s_i)`
with `m_i > 0`. Independence of the `sqrt(q_i)` is therefore the same as independence of
the `sqrt(s_i)`, and the `s_i` are distinct squarefree integers. The program checks the
decomposition and its squarefreeness (`square_class_decomposition_reconstructs_and_is_squarefree`).

### 1.3 The key claim N(n) (the step the Galois sketch omits)

Let `R = (r_1, ..., r_n)` be positive rationals, `F(R) = Q(sqrt r_1, ..., sqrt r_n)`, and
`r_I = prod_{i in I} r_i` (`r_empty = 1`). Call `R` **clean** if `r_I` is not a rational
square for every nonempty `I`. "Clean" is exactly `F_2`-independence of the classes of the
`r_i`.

**Claim N(n).** Let `R` be clean and let `s > 0` have `s r_I` not a rational square for
every `I` (empty included). Then `sqrt(s)` is not in `F(R)`.

*Proof by induction on `n`.* `n = 0`: `F = Q` and `s = s r_empty` is not a rational
square, so `sqrt(s)` is irrational.

Step `n-1 -> n`. Put `R' = (r_1, ..., r_{n-1})`, `F' = F(R')`, `t = sqrt(r_n)`, so
`F(R) = F'(t)`. `R'` is clean (its subsets are subsets of `R`).

(a) `t` is not in `F'`. Apply N(n-1) to `R'` with `s := r_n`. Its hypothesis needs `r_n r_I`
not a square for every `I` subset of `{1,...,n-1}`, empty included. Now `r_n r_I =
r_{I union {n}}` with `I union {n}` nonempty, so it is not a square because `R` is clean.
Hence `t` is not in `F'`. Then `1, t` are `F'`-independent: if `a + b t = 0` with `b != 0`
then `t = -a/b` lies in `F'`.

(b) Suppose `sqrt(s) = x + y t` with `x, y` in `F'`. Squaring and using `t^2 = r_n`,

    s = (x^2 + r_n y^2) + 2 x y t.

Now `s` lies in `Q`, so in `F'`, and `(s - x^2 - r_n y^2) - 2 x y t = 0` is an `F'`-relation
between `1` and `t`. By (a) the coefficient of `t` vanishes: `2 x y = 0`, so `x = 0` or
`y = 0` (a field has no zero divisors), and `s = x^2 + r_n y^2`.

* If `y = 0` then `sqrt(s) = x` lies in `F'`. But N(n-1) applies to `R'` and the same `s`:
  `s r_I` for `I` subset of `{1,...,n-1}` is among the products assumed non-square, so
  `sqrt(s)` is not in `F'`. Contradiction.
* If `x = 0` then `sqrt(s) = y t`, so `sqrt(s r_n) = sqrt(s) t = y r_n` lies in `F'`. Apply
  N(n-1) to `R'` and `s' := s r_n > 0`. Its hypothesis is `s' r_I = s r_{I union {n}}` not a
  square, which is assumed. So `sqrt(s r_n)` is not in `F'`. Contradiction.

Both cases fail, so `sqrt(s)` is not in `F(R)`. This proves N(n). QED

The quantifier order matters: N(n-1) is used for the three pairs `(R', r_n)`, `(R', s)`,
`(R', s r_n)`, so N must be stated for all `s`, not a fixed one. This is the step the
"Galois group is `(Z/2)^n`" sketch takes for granted.

### 1.4 The basis B(n)

**Claim B(n).** For clean `R`, the `2^n` numbers `sqrt(r_I)`, `I` a subset of `{1,...,n}`,
form a `Q`-basis of `F(R)`.

*Proof by induction on `n`.* `n = 0`: `{1}`. Step: `t = sqrt(r_n)` is not in `F'` by N(n-1)
with `s = r_n` (the hypothesis is `r_n r_I = r_{I union {n}}` not a square, as `R` is
clean), and `t^2 = r_n` lies in `F'`, so `F(R) = F' + F' t` with `{1, t}` an `F'`-basis. By
induction `{sqrt(r_I) : I subset of {1,...,n-1}}` is a `Q`-basis of `F'`. By the tower law
the products with `1` and with `t` form a `Q`-basis of `F(R)`. These products are
`sqrt(r_I)` and `sqrt(r_I) t = sqrt(r_I r_n) = sqrt(r_{I union {n}})`. So the `2^n`
monomials are a basis. QED

### 1.5 The r1 theorem: distinct squarefree roots are independent

**Theorem (I).** Let `s_1, ..., s_n` be distinct squarefree positive integers. Then
`sqrt(s_1), ..., sqrt(s_n)` are `Q`-linearly independent.

*Proof.* Let `p_1, ..., p_g` be the distinct primes dividing some `s_i` (`g = 0` if all
`s_i = 1`). `R = (p_1, ..., p_g)` is clean: a product of distinct primes is a squarefree
integer `> 1`, hence not a rational square. By B(g), `{sqrt(d) : d | p_1...p_g}` is a
`Q`-basis of `F(R)`. Each `s_i` is squarefree with prime factors among the `p_j`, so `s_i`
is one of those `d` (the product of the subset of primes dividing it); distinct `s_i` give
distinct `d`, hence distinct basis vectors. A subset of a basis is independent. So the
`sqrt(s_i)` are independent. QED

Combining with 1.2 gives (I) for positive rationals with pairwise non-square ratios:
`sqrt(q_i) = m_i sqrt(s_i)` with `m_i > 0`, and `sum a_i sqrt(q_i) = sum (a_i m_i) sqrt(s_i)`
is zero iff every `a_i m_i = 0` iff every `a_i = 0`. This is exactly the a1 statement and
the sorry `sqrt_independence`.

### 1.6 The zero-test corollary

For any positive rationals `p_1, ..., p_m` and rationals `a_1, ..., a_m`, write
`p_i = s_i m_i^2` with `s_i` squarefree and `m_i` rational. Merging terms with equal `s_i`,

    sum_i a_i sqrt(p_i) = sum_{s squarefree} c_s sqrt(s),    c_s = sum_{i : s_i = s} a_i m_i.

By (I) this is zero iff every `c_s = 0`. This is a finite exact test: it needs only the
squarefree parts, no sign and no interval. The program checks the merge on the standard
cancellation cases `sqrt 8 - 2 sqrt 2 = 0`, `sqrt 12 - 2 sqrt 3 = 0`,
`sqrt(1/2) - sqrt 2 / 2 = 0`, and `sqrt 2 + sqrt 3 - sqrt 5 != 0`
(`merge_is_exact_on_square_class_cases`).

### 1.7 The basis clause (B): refuted as stated, proved corrected

**Refutation.** `d = (2, 3, 6)`: distinct squarefree, all `> 1`, but `sqrt 2 sqrt 3 = sqrt 6`.
The `2^3 = 8` monomials are `1, sqrt 2, sqrt 3, sqrt 6, sqrt 6, 2 sqrt 3, 3 sqrt 2, 6`; the
monomial for `{1,2}` and the monomial for `{3}` are the same real number, and the nonzero
coefficient vector `+1` on `{1,2}` and `-1` on `{3}` has value `0`. So they are not a basis,
and the naive "all eight monomial coefficients vanish" test is unsound. The program checks
this (`distinct_squarefree_does_not_force_distinct_monomials`).

**Correction.** For distinct squarefree `d_1, ..., d_n > 1`, the `2^n` monomials are a
`Q`-basis of `K = Q(sqrt d_1, ..., sqrt d_n)` **if and only if** the classes of the `d_i`
are `F_2`-independent. Sufficiency is B(n) with `r_i = d_i`. Necessity: if `d_I` is a
square for a nonempty `I`, then `prod_{i in I} sqrt d_i` is rational, a nontrivial rational
relation among the monomials, so they are dependent. In particular *pairwise coprime* `d_i`
are automatically `F_2`-independent (a product of distinct primes is never a square), so the
basis holds there; "distinct" alone does not. The program checks the rank: for `d = (2,3,5)`
the eight monomials have rank `8`; for `(2,3,6)` rank `4 = 2^2`; for `(2,3,12)` rank `4`;
for `(2,8,18)` rank `2`; in every case the rank is the square-class rank `|D| = 2^k`
(`rank_of_the_monomials_equals_the_square_class_rank`).

The main uses downstream need only (I), the independence of the `sqrt(q_i)`, never the
eight-monomial basis; so the false clause does not weaken the residuals.

### 1.8 The Galois / character picture (why the route is right, and what it omits)

Assume `d_1, ..., d_n` are clean, and set `K = Q(sqrt d_1, ..., sqrt d_n)`. By B(n),
`[K:Q] = 2^n`. Then each map `sigma_i` that flips the sign of `sqrt d_i` and fixes the other
`sqrt d_j` is a well-defined field automorphism of `K`: on the `Q`-basis `{sqrt(d_S)}` it
acts by `sqrt(d_S) -> (-1)^{[i in S]} sqrt(d_S)`, and this respects products because
`sqrt(d_S) sqrt(d_T) = (prod_{i in S cap T} d_i) sqrt(d_{S xor T})`. The `sigma_i` commute,
each has square `1`, and the `2^n` products are distinct. So `Gal(K/Q) = (Z/2)^n`, and the
`2^n` monomials are the simultaneous eigenvectors with the `2^n` distinct characters
`chi_S(prod sigma_i^{eps_i}) = (-1)^{sum_{i in S} eps_i}`. Dedekind's lemma then makes them
independent over the fixed field `K^G = Q`.

The finite content of this is the character orthogonality
`sum_I chi_I(A) chi_I(B) = 2^n [A = B]`, equivalently `H H^T = 2^n I` for the Hadamard
matrix `H[I][A] = (-1)^{|I cap A|}`. The program checks it for `n = 0..4`
(`sign_characters_are_orthogonal`).

What the sketch omits is exactly N(n): `Gal(K/Q) = (Z/2)^n` and `[K:Q] = 2^n` are the same
fact as the basis, so using the group to prove independence is circular unless `[K:Q] = 2^n`
is known first. The induction of 1.3 supplies that fact. Thus the Galois account is the
structural reason, and the induction is the proof; this leaf uses the induction and does not
rest on the sketch.

---

## Part 2. The sign tests (r2)

Two sound, terminating sign/zero tests occur in the repo. Both rest on (I). r2 is literally
the second one, `radical_sign` of `b_radical_sign.py`.

### 2.1 The a2 procedure: merge, then a doubling bracket

Input: terms `(a_i, x_i)` meaning `a_i sqrt(x_i)`, each `x_i > 0` rational, `a_i` rational.

1. **Merge.** Scan the terms; for a new `x`, look for a representative `rep` with `x/rep` a
   rational square `r^2` (test `square_class(x) = square_class(rep)`, Section 1.2). If found,
   replace `(a, x)` by `(a r, rep)`, since `sqrt x = r sqrt(rep)`. Else `x` becomes a new
   representative. Drop terms with zero coefficient. After merging, distinct representatives
   satisfy `x_i / x_j` not a rational square.
2. **Bracket.** Let `D = sum |a_i|`. For `b = 16, 32, 64, ...` form
   `S_b = sum a_i isqrt(floor(x_i 4^b))` and stop at the first `b` with `|S_b| > D`,
   returning `sign(S_b)`. If the merged list is empty, return `0`.

### 2.2 Soundness (unconditional, no independence needed)

For `x > 0`, `b >= 0`, `s = isqrt(floor(x 4^b))`: `s^2 <= floor(x 4^b) <= x 4^b`, and
`floor(x 4^b) < (s+1)^2` by definition of `isqrt`, so `x 4^b < (s+1)^2`. Hence
`0 <= sqrt(x) 2^b - s < 1` (`the_bracket_identity_holds_for_all_grid_inputs`). Then

    2^b V - S_b = sum_i a_i (sqrt(x_i) 2^b - s_i),   |2^b V - S_b| <= sum_i |a_i| = D.

If `|S_b| > D` then `|S_b| - D > 0`, and `2^b V = S_b + (error of absolute value <= D)` has
the sign of `S_b`; since `2^b > 0`, `sign V = sign S_b`. Merge preserves `V` (2.1 step 1).
So **every sign the loop returns is correct, for any input, with no independence
assumption.** This is soundness. The program cross-checks the output of the a2 loop against
an independent exact d-form sign (exact zero, then a 400-bit enclosure) on a grid
(`the_a2_stop_test_agrees_with_an_exact_dform_sign`).

### 2.3 Termination and zero-exactness (this is r2; uses r1)

If the merged list is nonempty, its representatives are pairwise not in rational square
ratio, so by (I) the merged `sqrt(x_i)` are `Q`-independent and `V != 0`. Let `m = |V| > 0`.
Choose `b` with `2^b m > 2 D`. Then `|S_b| >= 2^b m - D > D`, so the test fires at that `b`.
Since `b` doubles from `16`, it reaches such a `b` after finitely many steps, and the test
is already true at every larger `b`; so the loop halts at or before it. Conversely, if the
merged list is empty then `V = 0` and the procedure returns `0` without entering the loop;
and if `V = 0` with a nonempty merged list, then `|S_b| <= 2^b |V| + D = D` for all `b`, so
the loop would never fire. Hence the procedure returns `0` **iff** `V = 0`. So the a2
procedure halts on every input and returns `sign(V)`, including the exact zero, which is
precisely `a_nonzero_sum_halts_and_zero_returns_zero`.

The only place (I) is used is here: it converts pairwise non-square ratios into `V != 0`.
Note this is the *pairwise* form of (I), weaker than the basis; the merge produces pairwise
distinct square classes, which (I) suffices for.

### 2.4 The recursive sign test, with the (radicals, exponents) measure

The second test is the recursion named in the parent lemma, run on independent radicals. Let
`d_1, ..., d_n` be squarefree positive integers whose classes in `Q*/Q*^2` are
`F_2`-independent (clean), `r_i = sqrt d_i`, `K = Q(r_1, ..., r_n)`. By B(n) the `2^n`
monomials `prod_{j in S} r_j` are a `Q`-basis, so every element has a unique d-form
`z = sum_S c_S prod_{j in S} r_j`. Write `nu(z)` for the number of distinct radicals `r_j`
occurring (some `c_S != 0` with `j in S`) and `sigma` for the total exponent sum of a
monomial expression of `z` during computation (the final d-form has `sigma <= n`).

This clean form covers every input. For any positive rationals `q_1, ..., q_m`, the classes
of their squarefree parts generate a finite group `D` of order `2^k`; `{sqrt d : d in D}` is
a `Q`-basis of `Q(sqrt q_1, ..., sqrt q_m)` (B(k) with the finitely many primes, as in 1.5),
and each `sqrt(q_i)` is a rational multiple of a basis element (1.2). So an element is
always given by a d-form in the independent set `D`.

To compute `sign(z)`:

1. **Normalize.** Replace each `r_j^2` by `d_j` (a rational) in the monomial expression,
   which preserves the value up to rational factors and lowers `sigma`, until every exponent
   is `0` or `1`; the result is the unique d-form.
2. **Split.** If `nu(z) = 0`, `z` is rational and we return its ordinary sign. Else pick an
   occurring radical `r_j` and write `z = A + B r_j`, where `A` collects the terms not
   containing `r_j` and `B` those containing it, factored by `r_j`. Both `A, B` lie in the
   field generated by the other occurring radicals. Since the representation is unique and
   `r_j` occurs, `B != 0`.
3. **Table.** Compute `sx = sign(A)`, `sy = sign(B)` recursively. Then `sign(z) = sx` if
   `sy = 0`; `= sy` if `sx = 0`; `= sy` if `sx = sy`; and if `sx sy = -1`, `= sx * sign(N)`
   with `N = A^2 - B^2 d_j`, an element of the subfield, computed by the product rule.

**Termination by the well-founded measure `mu = (nu, sigma)`**, lexicographic. Normalization
keeps `nu` and strictly lowers `sigma` (each `r_j^2 -> d_j` removes two exponents), so it
terminates by `sigma in N`. Every recursive call is on `A`, `B` or `N`, each in the field of
at most `nu - 1` radicals (because `r_j` is dropped), so `nu` strictly drops and `mu` is
lexicographically smaller even if normalizing `N` raises `sigma`. `N x N` is lexicographically
well founded, and `nu = 0` is the base. Hence every computation terminates. The program runs
this recursion on three clean generator sets, `{2,3,5}`, `{2,3,5,7}` and `{6,10,105}`, over a
grid of two-term d-forms, checks its answer against the exact d-form sign, and checks that the
pair `(generators remaining, number of terms)` drops on every recorded call
(`the_recursion_matches_the_exact_oracle`). `{6,10,105}` is `F_2`-independent but not pairwise
coprime (`gcd(6,10) = 2`), so the split must carry the factor `1/gcd(g,e)` in
`sqrt(d) = sqrt(g) sqrt(e) / gcd(g,e)` for `d = group_product(g,e)`; the program does, and a
first draft that dropped it returned wrong signs on this set. The generator count is coarser
than `nu` but drops by exactly one at every call, so it certifies the same well-founded
recursion.

### 2.5 Soundness and zero-exactness of the recursive test

Let `z = x + y r` with `r = sqrt d > 0`, `d > 0`, `x, y` real, `N = x^2 - y^2 d`. The table
is the elementary identity:

* `y = 0`: `z = x`.
* `x = 0`: `z = y r` and `r > 0`, so `sign z = sign y`.
* `x, y` nonzero with `sign x = sign y`: two same-signed terms, so `sign z = sign y`.
* `x > 0 > y`: `z = x - |y| r`; both `x` and `|y| r` are nonnegative, so `z > 0`, `= 0`,
  `< 0` according as `x^2` is `>`, `=`, `<` `y^2 d = N`; hence `sign z = sign N = sx sign N`.
* `x < 0 < y`: `z = -|x| + y r`; `z > 0` iff `y^2 d > x^2` iff `N < 0`, so
  `sign z = -sign N = sx sign N`.

So `sign z = table(sx, sy, sign N)` is a real identity for **all** real `x, y` and `d > 0`.
It does not even need `r` to be outside the lower field, so the same table is correct for a
collapsing radicand; the termination proof above, however, is for the clean representation.
The program checks the table as universal real implications over all `9` sign pairs
`(sx, sy)` — with `sign N` split three ways only where the rule uses it, `13` cases of
`(sx, sy, sign N)` in all — with `s > 0`, `s^2 = z` given and an example point for each case
so none is vacuous (`the_recursive_sign_table_is_correct`).

*Soundness by induction on `nu`.* Base `nu = 0`: `z` is rational and its sign is exact.
Step: the recursive calls on `A, B` (fewer radicals) return the true `sx, sy` by induction,
and the call on `N` returns `sign N`; the table gives the true `sign z`.

*Zero-exactness.* In each row: `y = 0` gives `0` iff `x = 0` iff `z = 0`; `x = 0` gives `0`
iff `y = 0` iff `z = 0`; same nonzero signs never give `0` and `z != 0`; the opposite-sign
rows give `0` iff `N = 0` iff `z = 0`. So `sign(z) = 0` iff `z = 0`. In the clean setting
this means only the zero d-form returns `0`; the program checks the exact zeros `{}`,
`r_2^2 - 2` and `r_2 r_3 - r_6` and confirms them on both engines
(`the_empty_and_repeated_forms_are_exact_zeros`).

### 2.6 Relation to the residuals

* **r1** is (I): proved in 1.5, with the zero-test corollary in 1.6. The a1 sorry
  `sqrt_independence` is discharged (by hand; no chemlean field theory exists).
* **r2** is 2.2-2.3: the a2 procedure is sound unconditionally and halts with exact zero
  detection given (I). The a2 sorry `a_nonzero_sum_halts_and_zero_returns_zero` is
  discharged.
* 2.4-2.5 additionally prove the *recursive* sign test named in the parent lemma, with the
  stated `(radicals, exponents)` measure.

---

## Part 3. Two independent exact engines, and the exact zeros

The program carries a second exact engine that shares no code with the d-form: chemlean's
own `turn` / `Algebraic` arithmetic (cyclotomic representation). It builds
`sqrt2 = turn(1/8) + turn(-1/8)`, `sqrt3 = turn(1/12) + turn(-1/12)`,
`sqrt5 = 1 + 2 (turn(1/5) + turn(-1/5))` and their products, so every element of
`Q(sqrt2, sqrt3, sqrt5)` is an exact `Algebraic` number, and equality and order are exact.

* `distinct_squarefree_does_not_force_distinct_monomials` checks the `(2,3,6)` refutation on
  the d-form **and** on this engine: `sqrt2 * sqrt3 = sqrt6` exactly, and `sqrt2, sqrt3,
  sqrt6` are distinct.
* `two_exact_engines_agree_on_sign` compares the two engines on all `8 x 8 x 5 x 5` two-term
  combinations of the `{2,3,5}` class group with small integer coefficients, on all three
  answers. They agree. This is evidence that both engines are exact, not a proof of either;
  it is the "two implementations share no code" cross-check the a2 leaf asked for an oracle
  to give.
* `the_empty_and_repeated_forms_are_exact_zeros` confirms the exact zeros on both engines.

---

## Part 4. The precise obstruction to strict closure (why no chemlean rule states r1)

The only steps r1 and r2 leave to reading are the field induction N(n) / B(n) (1.3-1.4) and
the recursion's frame (2.4). Part C of `b4-f-foundations-span-basis-and-tower` already
proves that no chemlean rule states a *structural* induction frame (the rules `repeats`,
`for_each_n`, `cases`, `lasts`, `joined`, `show` are each examined). For r1 the obstruction
is sharper and different, and it is not only the induction frame: **the statement itself
cannot be written in the language.**

Independence of `1, sqrt2, ...` over a coefficient domain `F` is: *for all `a_i` in `F`, if
`sum a_i sqrt(d_i) = 0` then every `a_i = 0`.* To state this, the language needs a way to
say that an `a_i` lies in `F = Q`. chemlean has none:

1. `unknown(name)` is an arbitrary real, and the only constraints `given` can add are
   polynomial comparisons among such reals. A finite set of those defines a semialgebraic
   set, and the set of rationals is not semialgebraic (nor is `Q^n`), so no finite `given`
   forces a free real to range over `Q`.
2. `exact` and the fraction literals build one fixed number, not a family. `quantity`,
   `measured`, and the `turn` numbers all build fixed numbers too; none is a quantifier over
   `Q`.
3. `for_each_n` is the Archimedean step (`count` passes every number), not a quantifier over
   integers or rationals (see `each-n.md`).

So r1 is not "under-proved": it is **unstatable** in chemlean. And the neglect is not
harmless: the statement becomes **false** when the coefficients range over the reals that
the language *can* quantify over. The program proves this:
`real_coefficients_break_independence` exhibits `a = -sqrt2`, `b = 1` (both real, both
nonzero) with `a + b sqrt2 = 0` exactly, so `1` and `sqrt2` are `R`-linearly dependent. The
same applies to r2's termination: "the loop with nonzero merged coefficients halts" holds
because a rational combination of distinct squarefree roots is nonzero, which is again a
statement about *rational* coefficients.

Consequences for closure, stated precisely:

* r1, r2, and the recursive sign test are complete **hand** proofs (Sections 1.3-1.6, 2.2-2.5);
  they rest on no `sorry` and no unproved hypothesis.
* They are joins made by reading, so strict closure (no join made only by reading) is **not**
  reachable here. Closing them needs a proof assistant that has a rational (or integer) type
  and field degree. chemlean does not, and adding such a rule is a separate chemlean PR with
  its part in `certificates.py`, tests, and an ADR, which this leaf must not do.
* A second-agent sound check of Part 1-3 would still not make it strict closure, since the
  hand joins of Part 1 would remain.
* The machine-checkable part is as large as this project allows: the square-class algebra,
  the merge, the character orthogonality, the finite ranks, the `(2,3,6)` refutation on two
  engines, the two-engine agreement, the a2 grid, the `13`-case sign table, the finite
  recursion, and its measure. What remains un-machine-checked is exactly the two
  field-theoretic frames, and Part 4 shows the first is outside the language's semantics.

---

## What the program shows

`three_bodies/leaves/b4-f-foundations-multiquadratic-independence-and-sign.chem.py`, 12
theorems, no `sorry`. Run in `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`:

    uv run chemlean three_bodies/leaves/b4-f-foundations-multiquadratic-independence-and-sign.chem.py
    -> ok (12 theorems; resting 1 on assumptions), exit 0
    uv run chemlean --sorries <same file>
    -> same; no sorry is listed, exit 0
    uv run ruff check <same file> && uv run ruff format --check <same file>
    -> All checks passed! ; 1 file already formatted

The one theorem resting on assumptions is the recursive sign table
(`the_recursive_sign_table_is_correct`); its assumptions `s > 0`, `s^2 = z` and the signs of
`x, y, N` are exactly the definition of a level and the induction hypothesis, not gaps.
`--evidence` lists them. The new checks over the previous attempt are: the exact
`Algebraic` engine and its agreement with the d-form engine; the machine-checked
real-coefficient counterexample that is the obstruction of Part 4; the genuine
multiquadratic recursion on `{2,3,5}`, `{2,3,5,7}` and the non-coprime clean set `{6,10,105}`;
and the measure dropping on every recorded call.

## What is shown and what is not

Shown by hand in full: N(n), B(n), the r1 theorem, the zero-test corollary, the refutation
and correction of the basis clause, the Galois/character account modulo the induction, the
a2 soundness/termination/zero-exactness, and the recursive sign test's termination,
soundness and zero-exactness. Machine-checked: the square-class decomposition and merge, the
character orthogonality, the monomial ranks and the `(2,3,6)` counterexample on two engines,
the two-engine sign agreement, the bracket identity, the a2/d-form agreement on a grid, the
`13` sign-table cases, the multiquadratic recursion against the exact oracle, the
exact zeros, and the measure edges.

Not shown: a machine formalization of the field induction or of the recursion measure
(complete hand proofs; chemlean has no field, no degree, no structural recursion, and no way
to say "rational" -- Part 4); any bound on bit size or running time (the lemma claims none);
and the second-agent sound check that strict closure would additionally need.

## Residuals

* **f-foundations-r1** (a1 `sqrt_independence`): closed for this leaf. The independence
  theorem and the zero-test corollary are proved; the basis clause is corrected and its
  false form refuted; and Part 4 proves r1 is unstatable in chemlean.
* **f-foundations-r2** (a2 `a_nonzero_sum_halts_and_zero_returns_zero`): closed for this
  leaf. Soundness unconditional, termination and zero-exactness from r1. The recursive sign
  test with the `(radicals, exponents)` measure is also proved and its recursion checked.
* No dependency on subtree H.
