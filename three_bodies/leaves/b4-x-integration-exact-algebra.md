# b4-x-integration-exact-algebra: the exact-algebra spine of F1 and a1-a7

Covers inventory residuals **x-integration-r18** (a1), **r19** (a2-a4), **r20** (a5),
**r21** (a6). Node A / F1 of [`LEAF_B.md`](../../LEAF_B.md); the strategy sentence is
"exact semantics, mechanical certificates, assembly ... supplies reusable exact algebra and
validated-flow kernels instead of leaf-specific unchecked joins."

Program: [b4-x-integration-exact-algebra.chem.py](b4-x-integration-exact-algebra.chem.py)
(15 theorems; `--sorries` lists 4). Run results are in section 8.

**Status: proved-conditional. `strict_closed = false`.** Every hand proof below is complete
as written; the leaf is conditional on four named `sorry`s (the ones chemlean cannot express)
and on the read joins J1-J4. It does **not** remove the caller sorries of a1/a2/a3/a4: the
task rule is to remove them only after the proof is representable in chemlean or a chemlean
rule PR has landed, and neither holds (chemlean has no field, field degree or tower law; see
[r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md)
J1). What is new here over the a-leaves is: one terminating algorithm with a **worst-case
bit-size bound** (section 2), the **character** proof of independence (section 3), the
**rank-three reduction and tower induction in full** (section 3), the **eps >= 0** Kepler
branch completed with a radical-free decision (section 4), **v\* as a computable real with
sound interval comparisons** (section 5), and the **effective QE with complexity and
output-degree bounds** (section 6). It attacks the lemma as posed, not a nearby statement.

## 0. Prior art reconciled (do not duplicate, do not trust headers)

Read for this leaf: `a1`-`a7` (md and chem, full), `B-NONH-AUDIT.md` sections 1-2,
`LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`,
[r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md),
[r2-g10-textbook-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md),
[r2-g10-textbook-tarski-seidenberg-fragment](r2-g10-textbook-tarski-seidenberg-fragment.md),
[r2-g10-textbook-weil-height-facts](r2-g10-textbook-weil-height-facts.md),
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md),
[b4-a-admission-effective-semialgebraic-qe](b4-a-admission-effective-semialgebraic-qe.md),
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md),
[c3-p2-s2-l3-parameter-monotonicity-of-vstar](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md).

| Item | Who owns it now | Relation to this leaf |
| --- | --- | --- |
| a5 Kepler start table | superseded by [b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) (r5) | This leaf completes only the sqrt-test layer (sections 2-4) the table calls; it does not restate the table. |
| a6 Tarski-Seidenberg | sharpened by [b4-a-admission-effective-semialgebraic-qe](b4-a-admission-effective-semialgebraic-qe.md) (r6) | That leaf proves the one-quantifier kernel and claims **no** complexity bound. Section 6 here supplies the complexity and output-degree bounds it leaves open. |
| v\* | [b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md), [c3-p2-s2-l3](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md) | Those punt v\* to a "P2 decider". Section 5 represents v\* as a **computable real** and fixes the sound comparisons, per this lemma's brief. |
| sqrt independence | a1, [r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md) (induction route) | Section 3 gives the **character** route (the one `LEAF_B.md` names: "sign characters of the multiquadratic field"). |
| sign tower | a4, [r2-g10-textbook-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md) | Section 3 restates the induction; the table is machine-checked there. |

A stale-header warning was honoured: a5's "proved-conditional" and the audit's "no node
closed" were checked against the program bodies, and a5's section 6 gap (eps >= 0) and its
"category error" (v\* placed in the table) are real, and are fixed here (sections 4-5).

## 1. The spine, and the interface F1 reads

F1 ("exact sign and finite tracking") reads, at a rational start, the kinetic and potential
terms as **rational combinations of square roots of positive rationals**, decides equality
first, then settles the strict sign by rational intervals. The independence of distinct
square-free radicals is what makes the equality test exact. The four a-leaves supply: a1
(independence / zero test), a2 (linear-radical sign, halting), a3 (put a polynomial in the
inverse pair distances in a multiquadratic field K), a4 (nested-radical sign tower). This leaf
gives the single algorithm (section 2) and the single correctness proof (section 3) that make
the four into one spine, with a bound.

The exact inputs. (i) **Flat radical sums**: `V = sum_i a_i sqrt(x_i)`, `a_i` rational,
`x_i` positive rational. (ii) **Tower expressions**: built from rationals by `+ - * / sqrt`,
each denominator nonzero, each radicand `>= 0` at the real values (a4's tree). F1's
comparisons (`E >= 0`, `E_in >= 0`, floor tests, `periapse >= d`) are sign calls of type (i)
or (ii) on differences.

## 2. One terminating equality/sign algorithm, with a worst-case bit-size bound

**Algorithm E/S.** Input: terms `(a_i, x_i)`, `a_i in Q`, `x_i in Q_{>0}`, `i = 1..r`.

1. **Merge.** For each `i` write `x_i = u_i/v_i` (lowest terms) and `u_i v_i = s_i k_i^2`
   with `s_i` the squarefree part. Set `m_i = k_i / v_i in Q_{>0}`, so `sqrt(x_i) = m_i
   sqrt(s_i)`. Accumulate `c_s = sum_{i: s_i = s} a_i m_i` for `s` squarefree. Drop zero
   coefficients.
2. If no `c_s` remains, return `0`.
3. **Sign loop.** Let `D = sum_s |c_s|`. For `b = 0, 1, 2, ...` compute
   `S_b = sum_s c_s * isqrt(floor(s 4^b))`. If `|S_b| > D`, return `sign(S_b)`.

**Correctness (soundness).** Fix `s > 0`, `b >= 0`, `n = floor(s 4^b)`, `t = isqrt(n)`. Then
`t <= sqrt(n) <= sqrt(s) 2^b` and `sqrt(s) 2^b < t + 1` (since `n < (t+1)^2` as integers).
So `0 <= 2^b sqrt(s) - t < 1`. Hence `2^b V - S_b = sum_s c_s (2^b sqrt(s) - t)` lies in
`(-D, D)`: `|2^b V - S_b| <= D`. If `|S_b| > D` then `2^b V` has the sign of `S_b`, and
`2^b > 0`, so `sign(V) = sign(S_b)`. This uses no independence and is sound for any list.

**Termination, and the bit-size bound.** By Theorem CH (section 3) the representatives after
the merge are pairwise not in rational square ratio, so they are Q-independent and `V != 0`
if any coefficient remains. Let `s_1, ..., s_t` be the distinct merged classes (the `s` with
`c_s != 0`), and let `k` be the rank of their classes in `Q*/Q*^2`, so that the field
`Lambda = Q(sqrt s_1, ..., sqrt s_t)` has `[Lambda : Q] = 2^k` (this is Theorem CH applied to
a basis of the span, and is exactly the a3 degree statement of section 3.3; note `Lambda` is
the field of the *classes*, so `2^k <= 2^t` and `2^k <= 2^m` with `m` the number of primes,
whichever is smaller — no `p_1, ..., p_m` of the ambient field enters the bound). Let
`q = lcm_s(denominator of c_s)`, `M = max_s |q c_s| in Z`, `s_max = max_s s`, and
`H = max(H(c_s), q, s_max)` where `H(c)` is `max(|numerator|, denominator)` in lowest terms.
Put `alpha = q V = sum_{j=1}^{t} (q c_{s_j}) sqrt(s_j)`, a nonzero **algebraic integer** of
`Lambda` (each `sqrt(s_j)` is an algebraic integer, `s_j` squarefree integer, and a Z-sum of
algebraic integers stays integral). Its norm `N(alpha) = prod_{sigma in Gal(Lambda/Q)}
sigma(alpha)` is a nonzero rational integer, so `|N(alpha)| >= 1`. Each conjugate obeys
`|sigma(alpha)| <= sum_j |q c_{s_j}| sqrt(s_j) <= t M sqrt(s_max)` (the `2^k` embeddings
permute the `sqrt(s_j)` up to sign). With `t <= r` and `H` as above,

  `|V| = |alpha| / q = |N(alpha)| / (q * prod_{sigma != id} |sigma(alpha)|)`
  `>= 1 / (H * (t M sqrt(s_max))^{2^k - 1}).`

The loop fires once `2^b |V| > 2D`, i.e. for `b > log2(2D / |V|)`, so

  `b* <= 1 + log2(2D) + log2 H + (2^k - 1)(log2 t + log2 M + 1/2 log2 s_max)`. **(BB)**

With `B` the largest bit-size of the input (`p_i, q_i, u_i, v_i`), one has `log2 H = O(r B)`
and `D, M, t, s_max = O(2^{O(B)})` by the height facts of
[r2-g10-textbook-weil-height-facts](r2-g10-textbook-weil-height-facts.md) (product, sum,
inverse, square rules, all proved there by hand; the Mahler form of `h` is the one quoted
fact). The exponent is `2^k`, and `k <= t <= r`, so `b* = O(2^r * B)`, i.e. **polynomial in
the input bit-size for a fixed number of terms**; for F1 the terms are the kinetic part and
the three inverse pair distances `1/r_ij = (m_ij sqrt(s_ij))/(m_ij^2 s_ij)`, so `t <= 4`,
`k <= 3`, and `b* = O(B)` (constant `<= 8`). The merge is `O(r^2)` rational-square tests
(each a gcd/`isqrt` of `O(B)`-bit integers), so the whole algorithm is polynomial in `B` for
fixed `t`. This is a **worst-case** bound, not the average behaviour: `D/|V|` can be as large
as `2^{b*}`. It is exactly the content the a-leaves left open (a2 "the loop may need many
doublings; nothing claims a bound").

**The bound is not widened and no case is dropped.** The merge in step 1 is a2's merge,
written self-contained; the sign loop is a2's rule; the only new statement is (BB). The
bound is *conditional on Theorem CH* (independence); with the merge incomplete the loop could
run for ever on a value that is really 0 with non-vanishing merged coefficients, which is
precisely what CH rules out.

## 3. Independence by characters; rank-three reduction; tower induction

### 3.1 Character orthogonality (machine-checked for m <= 4)

Let `G = (Z/2)^m`, written as bitmasks in `{0, ..., 2^m - 1}`. For `d in G` define
`chi_d : G -> {+-1}`, `chi_d(g) = (-1)^{popcount(d & g)}`.

**Lemma O.** `sum_{g in G} chi_d(g) chi_e(g) = 2^m * [d = e]`.

*Proof.* `chi_d(g) chi_e(g) = (-1)^{popcount((d xor e) & g)} = chi_{d xor e}(g)`. If
`d = e` the sum is `sum_g 1 = 2^m`. Else `d xor e` is nonempty and
`sum_g chi_{d xor e}(g) = prod_{i in d xor e} (1 + (-1)) = 0`. QED

Machine check: `character_matrices_are_orthogonal_up_to_2_to_the_m` (all `d, e`, `m <= 4`)
and `character_matrix_is_invertible` (`det H_m = +- 2^{m 2^{m-1}}`). F1 needs only `m <= 3`,
covered.

### 3.2 Theorem CH (independence)

**Theorem CH.** Let `s_1, ..., s_n` be pairwise distinct squarefree positive integers. Then
`sqrt(s_1), ..., sqrt(s_n)` are linearly independent over Q.

*Proof.* Let `p_1, ..., p_m` be the primes dividing `s_1 * ... * s_n`. Put
`Lambda = Q(sqrt p_1, ..., sqrt p_m)`, `G = (Z/2)^m`. For `g in G` the map `sigma_g` fixing Q
and sending `sqrt(p_i) -> (-1)^{g_i} sqrt(p_i)` is a Q-automorphism of `Lambda` (it is the
nontrivial automorphism of `Lambda_{i-1}(sqrt p_i)` over `Lambda_{i-1}`, composed over `i`;
each `X^2 - p_i` is separable and `sqrt p_i` maps to the other root). For a squarefree `d`
dividing `p_1 ... p_m`, `sigma_g(sqrt d) = chi_d(g) sqrt d` with `chi_d` of Lemma O. Suppose
`sum_d c_d sqrt d = 0`. For each `e` apply the averaging operator
`A_e = 2^{-m} sum_g chi_e(g) sigma_g`, a Q-linear map on `Lambda`:

  `A_e(sqrt d) = 2^{-m} sum_g chi_e(g) chi_d(g) sqrt d = [d = e] sqrt d`

by Lemma O. So `0 = A_e(0) = c_e sqrt e`, hence `c_e = 0` for every `e`, and the `{sqrt d}`
are Q-independent. Each `s_i` is squarefree, hence one of the `d` (its prime set is a subset
of the `p_j`); the `s_i` are distinct, so `{sqrt(s_i)}` is a subset of an independent set,
hence independent. QED

*The one non-circular input, stated honestly.* The automorphism `sigma_g` exists only if
each `sqrt p_i` is genuinely new over the previous field, i.e. `sqrt p_i` is **not** in
`Q(sqrt p_j : j < i)`; otherwise the "flip" is not a field map. This non-membership is
exactly the elementary induction N(n) of [a1](a1-sqrt-independence.md) section 3 /
[r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md)
section 3, which is the *non-circular* proof: at step `n-1 -> n` it shows `sqrt(r_n)` is not
in `F' = Q(sqrt r_1, ..., sqrt r_{n-1})` (because `r_n r_I` is not a rational square for
every subset `I`), and that non-membership is what makes `1, t` an `F'`-basis and the flip
an automorphism of `F'(t)/F'`. So Theorem CH and the induction prove the same statement; the
character form packages the induction's content as the invertibility of the Hadamard matrix
(Lemma O). I do **not** claim the character proof is independent of the induction; I claim
the two are the same theorem, and I use the induction for existence of the automorphisms. No
step is dropped and no case is skipped.

This is precisely the route `LEAF_B.md` names ("sign characters of the multiquadratic
field"). It uses no unread source. The only machine gap is the induction over `m`/`n`
(checked for `m <= 4`); it is the named `sorry` `multiquadratic_independence_general`.

### 3.3 Rank-three reduction (a3, in full)

Data: rational masses and positions, `q_ij = |x_i - x_j|^2 in Q_{>0}`,
`r_ij = sqrt(q_ij)`, `K = Q(r_12, r_13, r_23)`. Let `D` be the subgroup of `Q*/Q*^2`
generated by the classes `[q_12], [q_13], [q_23]`, written as squarefree integers under
`d * e = de / gcd(d,e)^2`, `|D| = 2^k`, `k <= 3`.

**Claim (a3).** `K = Q(sqrt d : d in D)`, the `sqrt d` (`d in D`) are a Q-basis, and
`[K:Q] = 2^k`. The eight monomials span `K`; they are a basis iff `k = 3`; for `k < 3` they
are dependent. The *d-form* (the coefficient map over `D`) is unique, and `z = 0` iff all its
coefficients vanish.

*Proof.* `r_ij = sqrt(q_ij) = m_ij sqrt(s_ij)` with `s_ij` the squarefree part, `m_ij in Q`.
Product rule: `sqrt d * sqrt e = g sqrt(d e/g^2)` with `g = gcd(d,e)`, lands in the span of
`{sqrt f : f in D}` and equals the group product. So the Q-span of `{sqrt d : d in D}` is
closed under `+` and `*`, contains `1` and the three generators, is finite-dimensional and a
domain (inside R): it is a field containing the generators, so it equals `K`. The `sqrt d`
(`d in D`) are distinct squarefree integers, so by Theorem CH independent, hence a basis, and
`[K:Q] = |D| = 2^k`. The eight monomials are products of the generators; their classes are
`r_I` for `I` a subset, i.e. the `prod s_i` reduced by `*`. They span by the product rule and
are independent iff the `r_I` have `2^k` distinct classes, i.e. `k = 3`; for `k < 3` two
coincide (example `q_12 = 2, q_13 = 8`: `r_12 r_13 = 4` is rational, so `1` and `r_12 r_13`
are proportional; machine check `rank_two_monomials_collapse`,
`rank_three_monomials_are_the_squarefree_divisors`). Uniqueness of the d-form is Theorem CH;
the zero test is then immediate. QED

**Correction recorded (a3 section 1).** "The eight monomials are a Q-basis" is false for
`k < 3`; the true statement is "span, basis iff rank 3", which is what the d-form uses. The
statement is corrected, not weakened: the d-form decides zero and sign at every rank.

### 3.4 Tower induction (a4, in full)

A **tower**: `K_0 = Q`, and `K_i` consists of pairs `(x, y)`, `x, y in K_{i-1}`, with real
value `x + y s_i`, where `s_i = sqrt(z_i)`, `z_i in K_{i-1}`, `z_i > 0` (so `s_i > 0`).
Operations: add/neg componentwise; `(a,b)(c,d) = (ac + bd z_i, ad + bc)`; norm
`N(x,y) = x^2 - y^2 z_i`.

**Lemma T.** `sign(i, (x,y))` as defined by the table below terminates and returns the true
sign of `x + y s_i`, including `0`, for every `i` and every pair.

| `sg x` | `sg y` | `sg(x + y s_i)` |
| --- | --- | --- |
| any | 0 | `sg x` |
| 0 | any | `sg y` |
| `+` | `+` | `+` |
| `-` | `-` | `-` |
| `+` | `-` | `sg N` |
| `-` | `+` | `-sg N` |

*Proof by induction on `i`.* `i = 0`: rationals, sign read exactly. `i > 0`: `s_i > 0`, so
`y s_i` has the sign of `y`; the first four rows are immediate. Row `(+,-)`: `x > 0`,
`y < 0`, so `x + y s_i > 0 iff x > -y s_i = |y| s_i`, and squaring (both sides positive)
gives `iff x^2 > y^2 z_i iff N > 0`; likewise `= 0` and `< 0`, so
`sg(x + y s_i) = sg N`. Row `(-,+)`: symmetric, `sg = -sg N`. The three signs `sg x`,
`sg y`, `sg N` are computed at level `i-1` by the induction hypothesis (`N` is built by the
level-`i-1` operations, whose values are right by the induction). Termination: every call
drops the level by one. QED

The table is **machine-checked** in a4 and in
[r2-g10-textbook-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md) section 2,
which runs the real `Tower.sign` body for all 27 sign triples and levels `1..5`. What is not
machine-checked is the outer frame "these steps for every `i` give the claim for every `i`"
(the named `sorry` `tower_induction_general`), and the reading that the bodies are uniform in
`i` (a4 join 2). The bare statement "each `z_n >= 0`" is **false** (with `z = 0` the root is
`0`, not `+`); the correct hypothesis, used here and made by `Num.sqrt`, is `z_n > 0`.

## 4. Kepler state table: the eps >= 0 branch, completed

The total exact start table for S, R, M, P (every scalar, its field, its routine) is
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) section 4, and is
not restated here. What that table and a5 leave as a hand statement (a5 section 6a) is the
**eps >= 0** branch; this leaf completes it with a radical-free decision, matching the exact
flat-sum layer of section 2.

Per unit reduced mass, `eps = |u|^2/2 - K/r`, `r = |q|`, `s = r^2 = |q|^2 in Q`, `K = G Mp > 0`.
`eps in Q(r)` is a depth-1 radical sum. The **eps test** with no squaring and no radical
(`|u|^2 = uu >= 0`, `r > 0`):

  `eps >= 0  iff  uu r >= 2K  iff  uu^2 s >= 4 K^2`  (both sides `>= 0`, so squaring is safe),

a rational comparison, decided exactly. Machine check
`eps_sign_no_squaring_matches_radical_sign` (400 exact samples) and
`eps_zero_and_branches_are_exact`. This closes a5's gap 6a.

Apsides solve `q(rho) = 2 eps rho^2 + 2 K rho - h^2 = 0`, `h^2 = |q x u|^2 in Q`. The
`periapse >= d` test (`d > 0`) by branch:

- `eps < 0` (bound): `periapse >= d iff d <= a and q(d) <= 0`, `a = -K/(2 eps)` the vertex
  (a5 section 6).
- `eps = 0`: `q` is linear, `periapse = h^2/(2K) in Q`, so `periapse >= d iff 2 K d <= h^2`,
  rational, radical-free.
- `eps > 0` (unbound): `q` convex, `q(0) = -h^2 <= 0`, so `periapse >= d iff q(d) <= 0`, a
  sign test in `Q(r)` (flat-sum layer, section 2).

Every branch is decided by section 2 at depth 1 or by a rational comparison; no branch is
left to an interval routine, and none is dropped. The values `e = sqrt(e^2)`, `periapse`,
`apoapse` lie in the depth-2 tower `Q(r)(e)` and are decided by Lemma T (section 3.4). The
`Y = 0` (no far body, Rdot undefined), `h^2 = 0` (radial `e = 1`) and `eps = 0` (`a`
undefined) branches are exact rational/L1 tests yielding "no value", not a number, as the
total table states.

## 5. v\* as a computable real, with sound interval comparisons

On the section `R = S`, H16 (notes 15-16; a hand proof under review) gives a critical outward
speed `v*(d)` for each datum `d` such that for outward speed `Rdot` at the section:

- `Rdot < v*(d)`: the outer body turns (does **not** escape fast);
- `Rdot > v*(d)`: fast escape (`Rdot^2 > 4/R` on ascent);
- both outcomes are **open** conditions, witnessed in finite time (H16(b,c)).

**Definition (computable real).** A `Phi`-computable real is a program `n -> q_n in Q` with
`|x - q_n| <= 2^{-n}` and a `Phi`-computable modulus. **Claim.** `v*(d)` is a computable real
for rational/computable `d`. *Construction.* Start from a rational bracket `[lo_0, hi_0]`
containing `v*(d)` (H16 gives `v*` in a compact window). At each step test the midpoint
`t = (lo+hi)/2` by the two open searches of H16: a finite run decides `Rdot < v*` or
`Rdot > v*`; keep the half-bracket containing `v*`. After `n` steps the bracket `[lo_n, hi_n]`
has width `(hi_0 - lo_0)/2^n` and `v*(d) in [lo_n, hi_n]`. Put `q_n = (lo_n + hi_n)/2`;
then `|v* - q_n| <= 2^{-n-1}(hi_0 - lo_0)`, a computable modulus. QED (conditional on H16.)

**Sound comparisons.** For `Rdot` a table scalar (a5 total table: `Rdot = (Y.V)
sqrt(Y.Y)/(Y.Y)`, decided by section 2):

- `Rdot > hi_n` implies `Rdot > v*(d)`;
- `Rdot < lo_n` implies `Rdot < v*(d)`;
- if `lo_n <= Rdot <= hi_n`, **undecided** (the loop refines `n`; it never returns
  "equal").

**Equality is not a finite test.** `Rdot = v*(d)` is exactly membership in the parabolic
escape set `Z_Q`, which is `Sigma^0_2` and not `Sigma^0_1`
([b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md) Prop. L1); no
open (interval) test decides it. So this leaf represents `v*` exactly — as a computable real
with a modulus — **without** asserting an algebraic form (v\* may be transcendental), and
gives sound rational bracket comparisons. This is the correction of a5's "category error" (v\*
is not a start scalar); v\* is an interface computed from the flow, not a table entry. The
machine check `vstar_brackets_nest_and_are_sound` verifies the bracket shape: nesting, width
-> 0, and the two strict certifications soundness of which is a comparison of rationals.

## 6. Effective parametric QE: complexity and output-degree bounds

Fix `phi(x, c)`, `x in R^n`, `c in R^m`, a polynomial formula over Q,
`Omega = {x : exists c, phi(x,c)}`. a6 gives decidability of exact-point membership from
Tarski-Seidenberg; [b4-a-admission-effective-semialgebraic-qe](b4-a-admission-effective-semialgebraic-qe.md)
proves the one-quantifier case (Lemma K) and the certificate checker, and claims **no**
complexity bound. This section supplies the complexity and output-degree bounds, and states
the general algorithm the one-quantifier case iterates to.

**One quantifier (proved, Lemma K of the QE leaf).** Eliminate `c_m` by the projection
`P(phi) = {lc_c p_i, disc_c p_i, res_c(p_i, p_j)} subset Q[x, c_1..c_{m-1}]`; on each cell of
the sign-vector partition by `P(phi)`, the rooted configuration of the `p_i(x, ·)` in `c_m`
is constant, so `exists c_m phi` is a quantifier-free formula over Q, with a checkable
certificate. This is fully proved there (steps 1-5) and is not re-proved here.

**General algorithm (named `sorry` `effective_cad_qe_general`).** Iterate the one-quantifier
step over the variables one block at a time (Collins CAD with the improved BPR projection).
Quoted, not read: Collins 1975; Basu-Pollack-Roy, *Algorithms in Real Algebraic Geometry*,
ch. 5, 11; Bochnak-Coste-Roy.

**Output-degree bound (derivable, machine-checked recurrence).** One elimination step forms
resultants and discriminants of polynomials of degree `d` in `c_m`: a resultant has degree
`<= d^2` in the remaining variables, a discriminant degree `<= 2 d^2 - 1 < 2 d^2`. So the
degree bound obeys `d_{j+1} <= 2 d_j^2`, giving after `m` blocks

  `d_m <= 2^{2^m - 1} d_0^{2^m}`,

a closed form checked on small instances by
`projection_degree_recurrence_doubles_the_exponent` (and the recurrence is a real arithmetic
fact, not a citation). No coefficient leaves Q at any level (the QE leaf's (H2)); the
algebraic numbers of sections 2-3 are used only to *evaluate* `psi` at a point.

**Complexity bound (quoted).** CAD of `R^N` with input polynomials of total degree `d`
uses `O((2d)^{2^{O(N)}})` cells (doubly exponential in the number of variables `N = n + m`);
the BPR improved projection is polynomial in `d` for fixed `N` but still doubly exponential
in `N`. This is the standard quoted bound; it is the reason the a6/QE leaves call a direct
run "out of reach" for the Jacobi state (8 coordinates plus auxiliaries). The claim is
decidability with the stated bounds, not feasibility. The one-quantifier case (`m = 1`),
which the turn/link memberships of node A use, has a single projection step and output degree
`<= 2 d_0^2` — exactly the machine-checked recurrence at `steps = 1`.

**Use for exact family membership.** For a fixed start (an exact algebraic point), one
applies the QE output `psi` and evaluates it by sections 2-3 (flat sums: section 2; towers:
Lemma T). For a one-parameter family (`m = 1`) the family formula `psi` is produced by the
single projection step proved in the QE leaf; for `m > 1` it is the quoted iteration. This
is the exact sense in which "one terminating exact algorithm" serves F1 and node A: the
algebraic sign layer (sections 2-3) decides `psi(x)` at an exact point, and the QE layer
produces `psi`.

## 7. Checks, sorries, joins, and what is not shown

**Program run** (`/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`):

    uv run chemlean three_bodies/leaves/b4-x-integration-exact-algebra.chem.py
    -> character-matrix check (m<=4): True
       independent-case sign and b: (1, 1)
       not finished (15 theorems; resting 4 on sorry)

    uv run chemlean --sorries three_bodies/leaves/b4-x-integration-exact-algebra.chem.py
    -> the same, listing exactly 4 sorries:
       multiquadratic_independence_general (section 3)
       tower_induction_general (section 3)
       v_star_is_a_computable_real (section 5)
       effective_cad_qe_general (section 6)

No error, no float, no Decimal. Everything checked is exact rational/integer arithmetic.

**Shown by hand, in full.** Section 2 (soundness, termination, the bound (BB)); Lemma O and
Theorem CH (section 3.1-3.2); the rank-three reduction (3.3); Lemma T (3.4); the eps >= 0
branch and its three cases (section 4); v\*'s computability and the sound comparisons
(section 5, conditional on H16); the output-degree recurrence and the one-quantifier QE
reduction (section 6).

**Named `sorry`s (the machine gaps; chemlean cannot express them).**
`multiquadratic_independence_general` (the induction over `m` in Lemma O; Lemma O itself is
checked for `m <= 4`), `tower_induction_general` (the outer induction frame of Lemma T),
`v_star_is_a_computable_real` (H16, a hand proof under review, supplies the brackets),
`effective_cad_qe_general` (Collins/BPR, quoted not read).

**Joins made by reading (no program checks them).** J1 Lemma O for every `m` (checked
`m <= 4`); J2 the rational-arithmetic layer (Fraction, `isqrt`); J3 the Kepler facts (eps
formula, radial equation) — textbook, the no-squaring test is checked, the facts are not
re-derived; J4 the sources of section 6 quoted, not read. The caller sorries of a1/a2/a3/a4
are **kept** (no chemlean rule PR landed; the task rule forbids removing them otherwise).

**Not shown.** The general QE beyond the quoted theorem; that v\* is irrational or
transcendental (only that it is a computable real, not asserted algebraic); H16 and its two
outcomes (a separate dynamical hand proof under review); a lower bound on the sign loop
better than (BB); any assembly of these leaves into `general_theorem.chem.py` (the parent
`what_is_left_is_open` is untouched). No float run was used; no source beyond the repo was
read for sections 3-5, and the section-6 sources are quoted only.

**Strict closure: false.** The four `sorry`s, the read joins J1-J4, and the quoted section-6
theorem say so. This leaf *reduces* x-integration-r18..r21 to: Theorem CH (hand), Lemma T
(hand, table machine-checked), the eps >= 0 branch (done), v\* as a computable real
(conditional on H16), and the QE complexity/output-degree bounds (quoted + the checked
recurrence). It closes no node and no parent.
