# b4-a-admission-multiquadratic-tower

Serves node **A** of [LEAF_B.md](../../../LEAF_B.md) (exact input and decidable membership).
Carries inventory residuals `a-admission-r3` and `a-admission-r4` of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2: the a3 multiquadratic span/basis correction and
the a4 tower induction. The program is
[b4-a-admission-multiquadratic-tower.chem.py](b4-a-admission-multiquadratic-tower.chem.py).

**Status: proved-conditional.** Everything below is shown by hand, and every local law and the
finitely many cases are machine-checked. The one open condition is the dependency **INDEP**
(radical independence), carried by the sibling leaf
[b4-a-admission-radical-independence-sign](b4-a-admission-radical-independence-sign.md), which I
read and ran in this pass. That leaf supplies the square-class decomposition and the finite
sign-character engine, and holds Besicovitch independence (its own `besicovitch_independence`
`sorry`, from a1's hand proof) as its single open step. INDEP is stated exactly in section 1 and
held here as the named `sorry` `radical_independence`. Two further named `sorry`s stand for the
"for every input" reading of two hand inductions (sections 3 and 4) written out here in full.
Because one step — INDEP — is justified only through that leaf's hand proof, `strict_closed` is
**false**.

## Joins made by reading, and sources

- **J1 (INDEP).** Distinct square classes have Q-linearly independent square roots. Hand proof
  in [a1-sqrt-independence.md](a1-sqrt-independence.md), read in full (sections 3-5 are the
  proof of Claim B, the multiquadratic basis). The canonical carrier is the sibling leaf
  [b4-a-admission-radical-independence-sign](b4-a-admission-radical-independence-sign.md), read
  and run here; its finite engine is checked, and its one open step is Besicovitch independence,
  which it holds as `besicovitch_independence` (hand proof in a1). The program holds INDEP as
  the named `sorry` `radical_independence`.
- **J2 (tower induction).** That `Tower.sign`/`Tower.inv` are correct for every tower and every
  input, not only for the checked grid. The hand proof is section 3; the program records it as
  `the_decision_is_correct_for_every_tower`. It uses only the sign rule and the norm rule.
- **J3 (bit-size bound).** That the level-0 coefficient bit size during sign on a depth-n input
  is at most `2^n (B0 + C)`. The hand proof is section 4; the program records it as
  `the_bit_size_bound_holds_for_every_tower` and machine-checks the one-step inequality
  (`the_multiplication_size_increase_is_at_most_doubling_plus_a_constant`) and the observed
  bounds on the depth-2 and depth-4 examples.
- **J4 (code is the algorithm).** That the Python implements the stated operations for all
  inputs is read from this file; the program runs them on the finitely many cases listed in
  section 6.
- **Sources read:** [LEAF_B.md](../../../LEAF_B.md) (tree, F1/F2 text), [CONTINUE.md](../../../CONTINUE.md),
  [leaves/README.md](README.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2,
  [a1-sqrt-independence.md](a1-sqrt-independence.md),
  [a3-multiquad-reduction.md](a3-multiquad-reduction.md),
  [a4-sign-tower.md](a4-sign-tower.md),
  [b4-a-admission-radical-independence-sign.md](b4-a-admission-radical-independence-sign.md) and
  its program (run: `not finished (7 assertions, 15 theorems; resting 2 on sorry)`). **Not read:**
  notes 79/117, and every outside text (Basu-Pollack-Roy, Bochnak-Coste-Roy, Besicovitch, Mordell
  are only names). Nothing here rests on an unread source. No float is used as a step; the program
  is exact.

## 0. The claim, split

Fix rational masses, `G`, positions and velocities. Let `q_ij = |x_i - x_j|^2` (positive
rational) and `r_ij = sqrt q_ij`. The lemma has five parts. (1) For an independent set of
square classes `D`, `|D| = 2^k`, the numbers `{sqrt(d) : d in D}` are a basis. (2) Terminating
algorithms for `+`, `*`, `=`, sign, inverse and square root in the tower. (3) The
quadratic-tower norm rule `N(x, y) = x^2 - y^2 z`, including collapsed fields and zero
denominators. (4) Explicit degree and bit-size bounds. (5) The induction instantiated at every
Kepler expression, including the depth-2 and the combined-depth-4 landing cases. Parts 1 to 5
are the whole of what the lemma asks; part 1 uses INDEP and nothing here re-proves it.

## 1. The multiquadratic D-basis (part 1)

Let `D` be a finite subgroup of `Q*/Q*^2` of order `2^k`, given by its elements as **distinct
squarefree positive integers** (the representatives `d`). The group law is
`d * e = sf((d/g)(e/g))`, `g = gcd(d, e)`, where `sf` is the squarefree part
(`the_d_form_is_a_commutative_ring_on_D`, `products_of_sqrt_classes_land_in_D_as_the_group_law_says`,
and the module-level `class_group` checks `{1}`, `{1,2}`, `{1,2,3,6}`, `D_8` for generators
`[]`, `[2]`, `[2,3]`, `[2,3,5]`).

**Fact 1 (product rule).** For squarefree `d, e` with `g = gcd(d, e)`,
`sqrt d * sqrt e = g sqrt((d/g)(e/g))`, and `(d/g)(e/g)` is squarefree. Proof:
`sqrt d sqrt e = sqrt(de) = sqrt(g^2 (d/g)(e/g)) = g sqrt((d/g)(e/g))`, and `d/g`, `e/g` are
squarefree and coprime, so their product is squarefree. Checked for all pairs of `D_4` in
`products_of_sqrt_classes_land_in_D_as_the_group_law_says`.

**Fact 2 (span).** Put `K = Q(sqrt d : d in D)`. The Q-span of `{sqrt d : d in D}` contains
`1` (`d * d = 1`), is closed under multiplication (Fact 1) and under addition, and is a
subring of the reals, finite dimensional over Q, hence a domain, hence a field. It contains
every generator, so it equals `K`. Checked as a ring in
`the_d_form_is_a_commutative_ring_on_D`.

**Theorem 1 (INDEP, interface — J1).** Distinct square classes `d_1, ..., d_m` have
Q-linearly independent square roots: if `sum c_i sqrt(d_i) = 0` with `c_i` rational then every
`c_i = 0`. *Proved by hand in a1-sqrt-independence.md sections 3-5 (Claim B), which I read; the
canonical carrier is the sibling leaf
[b4-a-admission-radical-independence-sign](b4-a-admission-radical-independence-sign.md), read and
run here (its finite sign-character engine and class-group lemmas are checked; its one open step
is Besicovitch independence, from a1). Not machine-checked in this file, held as the `sorry`
`radical_independence`.*

**Corollary 1.1 (basis).** `{sqrt d : d in D}` is a Q-basis of `K`, and `[K : Q] = |D| = 2^k`.
Proof: Fact 2 gives a spanning set; the elements of `D` are distinct square classes, so
Theorem 1 gives independence. ∎ (`a_multiquadratic_value_lies_in_at_most_2_to_the_l_elements`
flattens depth-`l` values and checks the support lies in `D` and has at most `2^l` elements.)

**Corollary 1.2 (unique d-form).** Every `z in K` is `sum_{d in D} c_d sqrt d` for exactly one
family `(c_d)`. So `z = 0` iff every `c_d = 0`. This is the exact zero test of a3, and the
reason the merged classes need no case split.

**Remark (the eight monomials).** The task's eight monomials of `r_12, r_13, r_23` always
**span** `K` but are a basis only at rank 3. With `r_12 = sqrt2`, `r_13 = sqrt3`,
`r_23 = sqrt6` (rank 2, `|D| = 4`) the monomial `r_12 r_13 - r_23` is `0`, so they are
dependent (`the_eight_monomials_span_but_are_not_a_basis_below_rank_three`). The d-form over
`D`, not the monomials, is the basis. This corrects the task's "eight-monomial basis".

## 2. The quadratic tower (parts 2 and 3)

**Definition.** A tower is `K_0 = Q ⊂ K_1 ⊂ ... ⊂ K_n` with `K_i = K_{i-1}(s_i)`,
`s_i = sqrt(z_i)`, `z_i in K_{i-1}`, `z_i > 0` at the real values. An element of `K_i` is a
**pair** `(x, y)` of elements of `K_{i-1}` with value `x + y s_i`; `K_{i-1}` sits in `K_i` as
`(x, 0)`. The pair is **not** unique when `z_i` is a square in `K_{i-1}`; every rule below is
proved for the **real value**, so uniqueness is not needed (a4, section 2).

**Operations.** From `s_i^2 = z_i`:
`+` and `-` componentwise; `(a,b)(c,d) = (ac + bd z_i, ad + bc)`;
`N(x, y) = x^2 - y^2 z_i`, an element of `K_{i-1}`.

**Identity 2.1 (product rule of pairs).** `(a + b s)(c + d s) = (ac + bd s^2) + (ad + bc) s`.
Machine-checked, `the_product_rule_of_pairs`.

**Identity 2.2 (norm rule, part 3).** `(x + y s)(x - y s) = x^2 - y^2 s^2 = N(x, y)`.
Machine-checked, `the_conjugate_product_is_the_norm`. Consequence: for `u = x + y s`,
`u = 0` iff `x = y = 0` iff `N = 0` and `y = 0`; and for `u ≠ 0`,
`1/u = (x/N, -y/N)` when `N ≠ 0`.

**Identity 2.3 (norm is multiplicative).** `N(uv) = N(u) N(v)`. Machine-checked,
`the_norm_is_multiplicative_over_a_quadratic_step`. This is the mechanism that reduces a sign
or an inverse one level down, every time.

**Sign rule.** With `sg` the sign and `s > 0`:

| `sg x` | `sg y` | `sg(x + y s)` |
| --- | --- | --- |
| any | 0 | `sg x` |
| 0 | any | `sg y` |
| `+` | `+` | `+` |
| `-` | `-` | `-` |
| `+` | `-` | `sg N` |
| `-` | `+` | `-sg N` |

Proof of the last two rows (`x > 0 > y`): `u > 0` iff `x > -y s = |y| s` iff (both sides
positive, square) `x^2 > y^2 z` iff `N > 0`; likewise `u = 0` iff `N = 0`. The row `- , +` is
the negation. The first four rows are immediate (`s > 0`). Machine-checked on the grid
`the_sign_rule_agrees_with_a_rational_square_radicand` (a rational-square radicand `z = w^2`
is the case the identity says: `x + y s = x + y w`).

**Collapsed fields (part 3).** If `z_i = w^2` is a square in `K_{i-1}` then `s_i = w` (the
positive root) lies in `K_{i-1}`, so `K_i = K_{i-1}`: the step adds no degree. The pair
`(x, y)` still has the value `x + y w`, and `N = x^2 - y^2 w^2`. If `N ≠ 0` the sign and
inverse rules above apply unchanged. If `N = 0` then `x^2 = (y w)^2`, so `x = ± y w` and
`u = x + y w` is `0` or `2x` — Identity `the_collapsed_value_is_zero_or_twice_x`. Since `u ≠ 0`
was assumed, `u = 2x` and `1/u = (1/(2x), 0)`. Checked with the collapsed radicand
`z = (1 + sqrt2)^2`: `sqrt z = 1 + sqrt2` exactly and `1/(5 + 3 sqrt2) = (5 - 3 sqrt2)/7`
(`a_collapsed_step_keeps_the_field_and_still_decides`).

**Zero denominators.** A denominator is a tower value `u`. The procedure tests `sg u`
(terminating, by the sign rule) and raises if it is `0`; otherwise it inverts, by the identity
`1/u = (x/N, -y/N)` or, in the collapsed case `N = 0`, by `1/u = (1/(2x), 0)`. Checked: no
zero in a grid of `Q(sqrt2, sqrt3)` is inverted (`a_zero_denominator_is_refused`), and
`u · (1/u) = 1` exactly for every nonzero grid element
(`inversion_is_correct_in_a_depth_two_field`).

**Square roots.** For `sqrt(w)`: test `sg w`. If `< 0`, error; if `0`, the value is `0`; if
`> 0`, append a new top level with `z_{n+1} = w` and return `(0, 1)`. Checked by
`a_negative_radicand_is_refused` (a4) and by the collapsed case above.

**Termination and correctness (J2).** Sign, inverse and the equality test terminate by
induction on the level: at level 0 the sign of a rational is read off; at level `i` each rule
makes finitely many calls at level `i-1` (the sign rule at most three; inverse one), and the
calls at level `i-1` terminate by the induction hypothesis. Correctness is the induction
hypothesis together with the sign rule and Identity 2.2. The full argument is a4 section 4,
repeated here; the program records it as `the_decision_is_correct_for_every_tower`. Equality
is `sg(u - v) = 0`.

## 3. Degree and bit-size bounds (part 4)

**Degree.** A value built from a tree with `n` square-root nodes lies in a tower of at most `n`
quadratic steps, so `[Q(value) : Q] ≤ 2^n`. For a genuine multiquadratic field of rank `k`
(no collapsing), Corollary 1.1 gives equality `2^k = |D|`. The program checks
`|D| ∈ {1, 2, 4, 8}` for ranks `0` to `3`
(`a_multiquadratic_value_lies_in_at_most_2_to_the_l_elements`) and that the depth-2 and
depth-4 landing values sit at levels 2 and 4
(`the_depth_two_landing_is_decided_exactly`, `the_combined_certificate_lands_at_depth_four`).

**Bit size.** Work in the multiquadratic d-form over `D`, `|D| = 2^k`. Let `H` be the largest
bit size (of numerator and denominator in lowest terms) of a class `d in D`, and let `B` bound
all coefficient bit sizes of the operands.

- *Addition:* coefficient `c_d + c'_d`, bit size at most `B + 1`.
- *Multiplication:* `c''_k = sum_{d * e = k} gcd(d,e) c_d c'_e`, at most `|D| = 2^k` terms;
  each term has bit size at most `2B + H`; so the sum has bit size at most `2B + H + k + 1`.
  This is the one-step inequality, machine-checked on the field of generators `2, 3, 5`:
  `the_multiplication_size_increase_is_at_most_doubling_plus_a_constant`.

Then the sign recursion at level `i` builds `N = x^2 - y^2 z_i` from operands of coefficient
bit size at most `B_i` and the radicand `z_i` (coefficient bit size at most `β`). By the two
rules, `x^2` has size at most `2B_i + H + k + 1` and `y^2 z_i` at most `2B_i + β + 2H + 2k + 2`,
so `N` has size at most

    B_{i-1} (of N) ≤ 2 B_i + β + 2H + 2k + 3 =: 2 B_i + C,   C = β + 2H + 2k + 3.

Unrolling `n` levels from `B_n = B0`:

    2^n B0 + (2^n - 1) C  ≤  2^n (B0 + C).

**Theorem 2 (bit size — J3).** On a depth-`n` input with level-0 leaf bit size at most `B0` and
radicand coefficient bit size at most `β`, every rational the sign (or inverse, or equality)
procedure meets has bit size at most `2^n (B0 + C)`, `C = β + 2H + 2k + 3`. *Proof: the
unrolling above, by induction on the level.* Recorded as
`the_bit_size_bound_holds_for_every_tower`.

**Time.** The sign recursion makes at most `3` calls per level, so at most `3^n` leaves, each a
fixed number of rational operations on numbers of the bound above: time at most
`3^n · poly(B0 + C)`, finite for every input. For depth 2 this is a handful of operations; for
depth 4 it is at most `81` leaves.

**Evidence on the landing cases (checked, not proof of the general bound).** The program runs
the recursion and reports the largest level-0 bit size it met: `1` on the Kepler depth-2
example and `2` on the depth-4 example, far below the bounds `4 (B0 + C)` and `16 (B0 + C)`
(`the_depth_two_and_depth_four_size_bounds_hold_on_the_examples`). These are checks of the
examples; the general statement is Theorem 2.

## 4. Kepler instantiation (part 5)

Inner pair `m_1, m_2`, relative position `r` and velocity `v` rational; `mu = m_1 m_2/(m_1 + m_2)`,
`k = G m_1 m_2`. Every expression is a tower value (a4, section 5):

| expression | formula | level |
| --- | --- | --- |
| `r_12` | `sqrt(r·r)` | 1 (0 if `r·r` is a rational square) |
| `E_in` | `mu v·v/2 - k/r_12` | ≤ 1 |
| `L_in^2` | `mu^2 |r × v|^2` | 0 |
| `a` | `-k/(2 E_in)`, needs `E_in < 0` | ≤ 1 |
| `e^2` | `1 + 2 E_in L_in^2/(mu k^2)` | ≤ 1 |
| `e` | `sqrt(e^2)` | **2** |
| periapse, apoapse | `a(1 ∓ e)` | 2 |

Each of `=`, `<`, `>` between any two of these, or against a rational threshold, is one `sign`
call: `sg(x - y)`. The bound-orbit test is `sg(E_in) < 0`, at level 1. The induction of
section 2 applies at every row: all six operations are total and terminating, and the exact
zero case is caught (a circular orbit has `e^2 = 0` exactly, and then `e = 0`, not a small
positive number — `the_circular_case_is_zero_and_not_small`).

**Depth-2 landing.** The inner-pair certificate (`r_12, E_in, a, e, peri, apo`) has
`n = 2` radical nodes: `[K : Q] ≤ 4`, bit size at most `4 (B0 + C)`.
`the_depth_two_landing_is_decided_exactly`: for `m = (1, 2)`, `r = (1, 1, 0)`,
`v = (-1/4, 1/4, 1/8)` the tower is `Q ⊂ Q(sqrt2) ⊂ Q(sqrt2, e)`, `E_in < 0`, `0 < e < 1`,
`0 < peri < apo`, all decided exactly.

**Combined depth-4 landing.** A section certificate adds the two remaining distances:
`r_13 = sqrt q_13` (level 2), `r_23 = sqrt q_23` (level 3), then `e = sqrt(e^2)` on top
(level 4). So `n = 4`, `[K : Q] ≤ 16`, bit size at most `16 (B0 + C)`, time at most `81`
leaves. `the_combined_certificate_lands_at_depth_four`: with `q_12 = 2`, `q_13 = 3`,
`q_23 = 5` (independent classes, rank 3) and `e^2 = 3 + sqrt2` (so `e` is genuinely outside
`Q(sqrt2)`, its norm `7` is no square), the value `1 + r_13 - r_23 + e` has `16` rational
leaves and its sign is exact. Nothing collapses, and the bound is `16` not `8`: the four
radical nodes are distinct.

**What "instantiate at every expression" rules out.** The general tower theorem alone would not
say whether the actual admission expressions collapse or hit a denominator. Rows checked: the
rational-square collapse (`z = w^2`, section 2), the collapsed *step* (`z = (1 + sqrt2)^2`),
the zero-denominator refusal, and the circular zero eccentricity. Each Kepler expression above
is one of these cases or an affine combination of them, so the induction lands on all of them.

## 5. Interface to node A's start propagation

The admission predicate of node A consumes exactly these tests: a sign at level 0 or 1 for the
energy and the distance floors, and level-2 (inner pair) or level-4 (section) signs for the
periapse, apoapse and eccentricity comparisons. The membership decision is therefore a finite
exact computation for a given rational start, and the propagation step can be written against
`sign`, `cmp`, `inverse` and `sqrt` alone. This leaf supplies those primitives; it does not
supply a family or an invariant set, which is the rest of node A (other leaves).

## 6. What is shown, sorries, refutations

**Shown by hand:** sections 1 to 4, and the instantiation of section 4. Corrected point: the
eight monomials are a spanning set, a basis only at rank 3 (section 1 remark).

**Machine-checked (exact):** module-level `class_group` counts; the d-form ring laws on `D_8`;
the group-law landing; the eight-monomial dependency; the three tower identities (product rule,
norm rule, norm multiplicativity); the collapsed identity; the sign-rule grid; inversion
correctness and zero refusal in `Q(sqrt2, sqrt3)`; the collapsed-step field identity; degree
support counts `≤ 2^l`; the one-step bit-size inequality; the depth-2 and depth-4 landing
facts and observed bounds; the circular zero case.

**Named `sorry`s (3):**
1. `radical_independence` — INDEP, the dependency (J1, read; its own open step is Besicovitch
   independence).
2. `the_decision_is_correct_for_every_tower` — the tower induction (J2, proved here in section 2).
3. `the_bit_size_bound_holds_for_every_tower` — the general bit-size bound (J3, proved here in section 3).

**Refuted / corrected as posed:** the eight monomials are not a basis below rank 3 (part 1).

**Not shown:** a bound on the cost of factoring the `q_ij` (termination is unaffected);
anything about `sqrt(z)` for `z` an element of the tower other than the radical rule (the rule
is correct, but the *degree* of the resulting field is bounded only by `2^n`, not computed);
and the internal proof of the dependency leaf.

## 7. Run

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-multiquadratic-tower.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-multiquadratic-tower.chem.py
```

The first prints the D-basis sizes `[1, 2, 4, 8]`, the depth-2 Kepler comparison, and the
depth-4 landing, and reports "not finished (7 assertions, 20 theorems; resting 3 on sorry)".
The second lists the three sorries above. Exact output is in the file comment above `@main`.
