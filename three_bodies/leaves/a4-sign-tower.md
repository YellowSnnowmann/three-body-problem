# a4-sign-tower: exact sign and zero test for nested square roots

Serves node A of `LEAF_B.md`. Kind: textbook, with a short hand proof written out.

## Joins made by reading, and sources

- **Hand joins (no program checks them).**
  1. The correctness proof of section 4 for every tower. The chem file holds its induction as
     the named sorry `the_induction_over_the_levels`. The sign rule of section 3 is checked
     there for all reals x, y and every s > 0 (`the_sign_rule_is_right_at_one_level`, 2026-12-16):
     each `if` takes cases, so the nine paths cover every case.
  2. `E_in` lies in `Q(r_12)`, `L_in^2` is rational, and `e^2 = 1 + 2 E L^2 / (mu k^2)` is the
     squared length of the Laplace-Runge-Lenz vector, so `e^2 >= 0` for real data. These are
     read from the repo notes. The procedure does not need the last one: it tests the sign of
     `e^2` itself and refuses a negative radicand.
  3. The size of the integers in the exact fractions is not bounded here (section 6).
- **Sources.**
  - Basu, Pollack, Roy, *Algorithms in Real Algebraic Geometry*: Sturm sequences, resultants,
    real root isolation. **Not read here.** Only named for route (b) in section 7. Nothing rests on it.
  - Bochnak, Coste, Roy, *Real Algebraic Geometry*: same status. **Not read.** Nothing rests on it.
  - Repo files `b_radical_sign.py`, `b_turn_sextic.py`, `notes/106-b-turn-sextic.md`,
    `b_euler_resolvent.py`: only `b_radical_sign.py` was opened (linear case, as the task says).
    No claim here depends on the others.
- A float or `Decimal` run is evidence, never proof. The one such run is in
  `a_rational_threshold_on_the_periapse_is_decided`, and it only cross-checks the exact signs.

Status: **proved-conditional**. Proved by hand in sections 2 to 5. The conditions are the hand joins
above: the section 4 induction is not machine-checked (named sorry), and the Kepler data facts
(join 2) are read from notes. The chem file has 10 theorems: local identities, exact cases and
a check that the procedure agrees with `Decimal` on random trees was run once outside the repo
(evidence only, 3000 trees; the one disagreement was `Decimal` rounding, exact answer 0).
`the_collapsed_value_is_twice_x` checks only the two arithmetic identities, not the case split
(y of either sign); the case split is the hand proof in section 3.

## 1. The statement, corrected

The statement as given is nearly right. Three points need care.

1. "Non-vanishing denominators" is not a side condition to assume. The procedure decides it
   (zero test) and refuses the input if a denominator is zero.
2. `sqrt(z)` needs `z >= 0`. The procedure decides that too, with the same sign test.
   If `z = 0` the root is `0`. If `z < 0` it stops with an error.
3. "`x + y sqrt z = 0` iff `x = y = 0` or (`z` is a square in `K` and `x = -y sqrt z`)" is true
   when `sqrt z` means the non-negative root. But the procedure below does **not** test whether
   `z` is a square in `K`. That test is hard in general and is not needed.

**Theorem (a4).** Let `E` be an expression built from rational constants with `+ - * /` and
`sqrt`, where each denominator is nonzero and each radicand is `>= 0`, at the real values.
Given the tree, a terminating procedure that uses only exact rational arithmetic returns
`sign(E)` in `{-1, 0, +1}`. It also returns an error when a denominator is zero or a radicand
is negative. If the tree has `n` square roots of nonzero radicands, `E` lies in a tower of `n`
quadratic steps, so it has degree at most `2^n` over `Q`.

## 2. Setup: the tower

A tower is a chain `K_0 = Q`, `K_1`, ..., `K_n` of sets of real numbers.

- `z_i` is an element of `K_{i-1}` with real value `> 0`.
- `s_i = sqrt(z_i)`, the positive root.
- An element of `K_i` is a **pair** `(x, y)` of elements of `K_{i-1}`, with value `x + y s_i`.
- `K_{i-1}` sits in `K_i` as `(x, 0)`.

The pair is not unique when `z_i` is a square in `K_{i-1}`. Example: `sqrt 8` is `(0, 1)` over
`z = 8`, but also `2 sqrt 2` at the next level. This does not matter. Everything below is
about the **real value** of a pair, and each rule is proved for values.

Operations on pairs, from `s_i^2 = z_i`:

- add: componentwise.
- negate: componentwise.
- multiply: `(a, b)(c, d) = (ac + bd z_i, ad + bc)`.
- norm: `N(x, y) = x^2 - y^2 z_i`, an element of `K_{i-1}`.

The chem theorems `the_product_rule_of_pairs` and `the_conjugate_product_is_the_norm` check the
two polynomial identities behind these rules.

## 3. The rules

Write `u = x + y s` with `s = s_i > 0`, `s^2 = z`, and `x, y` in `K_{i-1}`. Let `sg` be the sign.

**Sign rule.**

| `sg x` | `sg y` | `sg u` |
| --- | --- | --- |
| any | 0 | `sg x` |
| 0 | any | `sg y` |
| `+` | `+` | `+` |
| `-` | `-` | `-` |
| `+` | `-` | `sg(x^2 - y^2 z)` |
| `-` | `+` | `-sg(x^2 - y^2 z)` |

In short: if signs differ, the answer is `sg x * sg N`.

*Proof.* The first four rows: `s > 0`, so `y s` has the sign of `y`. Two terms of one
sign, or one term zero, give that sign.

Row `+,-`: `x > 0` and `y < 0`. Then `u > 0` iff `x > -y s = |y| s`. Both sides are
positive, so this holds iff `x^2 > y^2 s^2 = y^2 z`. Likewise `u = 0` iff `x^2 = y^2 z`, and
`u < 0` iff `x^2 < y^2 z`. So `sg u = sg(x^2 - y^2 z)`.

Row `-,+`: `x < 0`, `y > 0`. Then `u > 0` iff `y s > |x|` iff `y^2 z > x^2`. So
`sg u = sg(y^2 z - x^2) = -sg N`. QED.

The sign of `N` is a sign in `K_{i-1}`, found by the same rule one level down. No squareness
test appears.

**Inverse rule.** Let `u != 0` (so by the sign rule the decision is already made).

- If `N != 0`: `1/u = (x/N, -y/N)`, because `(x + y s)(x - y s) = N` by the identity above.
- If `N = 0`: then `y != 0`, because `y = 0` would give `x^2 = 0`, so `u = 0`. Also `x != 0`,
  because `x = 0` would give `y^2 z = 0`, impossible with `z > 0` and `y != 0`. From `x^2 = y^2 z`
  we get `|x| = |y| s`, so `y s = sg(y) |x|`. Hence
  `u = x + sg(y)|x|`. If `sg x = sg y` this is `2x`. If not, it is `0`, which was excluded.
  So `u = 2x`, an element of `K_{i-1}`, and `1/u = (1/(2x), 0)`.
  This is the theorem `the_collapsed_value_is_twice_x`, applied to both roots of `x^2 = (y s)^2`.

**Radical rule.** For `sqrt(w)` with `w` in the tower: find `sg w`. If `< 0`, error. If `0`,
the value is `0`. If `> 0`, append a new top level with `z_{n+1} = w` and return `(0, 1)`.
Old elements lift to the new level as `(x, 0)`.

Every element made by the tree has value equal to the real number the tree names. This
follows by induction on the tree from the operation rules, and the rules are real identities
(section 2, and the inverse rule).

## 4. Correctness and termination

**Claim.** For every tower and every pair `(x, y)` at level `i`, the procedure
`sign(i, (x, y))` terminates and returns the sign of the real value `x + y s_i`.

*Proof by induction on `i`.*

- `i = 0`: the element is a rational number. Its sign is read off exactly.
- `i > 0`: assume the claim for `i - 1`. The procedure calls `sign` at level `i-1` on `x` and
  on `y`; by induction these are correct and terminate. If the table needs `N`, the procedure
  builds `N = x^2 - y^2 z_i` by `add`, `neg`, and `mul` at level `i-1`. These are finite
  componentwise computations (induction on the level again), and `N` has the real value
  `x^2 - y^2 z_i` by section 2. Then `sign(i-1, N)` is correct by the induction hypothesis.
  The table of section 3 turns these three signs into `sg u`. QED.

The same induction gives: `inverse` terminates and is correct (section 3, inverse rule, which
calls `inverse` at level `i-1` only), and the zero test is `sign == 0`.

Only the program part is a computation. The machine-checked pieces are the identities and the
cases. The induction itself is the hand join named above.

## 5. Cost and depth

- A tree with `n` nonzero square roots has `n` levels, so its values have degree at most `2^n`
  over `Q`. Each element is a binary tree of depth `n` with `2^n` rational leaves.
- `sign` at level `i` makes at most 3 calls to `sign` at level `i-1` plus a few multiplications
  at level `i-1`. So the work is exponential in `n` (about `c^n` operations on rationals) and
  finite. For depth 2 and 4 this is tiny.
- This is the plain tower. It is not minimal. The sign test is exact, so a slow run never
  changes an answer.

### Kepler quantities, worked

Inner pair of masses `m_1, m_2`, relative position `r`, relative velocity `v`, all rational.
Let `mu = m_1 m_2 / (m_1 + m_2)`, `k = G m_1 m_2`, taken rational.

| Quantity | Formula | Field | Level of the tower |
| --- | --- | --- | --- |
| `r_12` | `sqrt(r.r)` | `Q(r_12)` | 1 (0 if `r.r` is a rational square) |
| `E_in` | `mu v.v / 2 - k / r_12` | `Q(r_12)` | 1 |
| `L_in^2` | `mu^2 |r x v|^2` | `Q` | 0 |
| `a` | `-k / (2 E_in)`, needs `E_in < 0` | `Q(r_12)` | 1 |
| `e^2` | `1 + 2 E_in L_in^2 / (mu k^2)` | `Q(r_12)` | 1 |
| `e` | `sqrt(e^2)` | `Q(r_12)(e)` | **2** |
| periapse | `a (1 - e)` | `Q(r_12, e)` | 2 |
| apoapse | `a (1 + e)` | `Q(r_12, e)` | 2 |

So the nesting depth of `e`, and of periapse and apoapse, is **2**, and these numbers have
degree at most `4` over `Q`. Division by `E_in` is safe once `sign(E_in) < 0` is decided, which
is the bound-orbit test (a sign test at level 1). If `E_in >= 0`, `a` and `e` are not defined
by these formulas and the procedure stops after the first test.

With `sg(x - y)` for two such numbers `x, y`, every comparison of `a`, `e`, periapse or apoapse
with a rational threshold, with each other, or with another tower number, is one `sign` call at
level 2 on their difference. That includes the exact **zero** cases: a circular orbit has
`e^2 = 0` exactly, and then `e = 0` by the radical rule, not a tiny positive number.

The chem file runs the sample `m = (1, 2)`, `r = (1, 1, 0)`, `v = (-1/4, 1/4, 1/8)`:
`r_12 = sqrt 2`, `E_in < 0`, depth 2, `0 < e < 1`, `0 < periapse < apoapse`. It prints exact
signs against thresholds `1/10, 1/2, 1, 2, 3`. A `Decimal` run at 60 digits agrees (evidence only).
The circular case `m = (1, 1)`, `r = (2, 0, 0)`, `v = (0, 1, 0)` returns `e = 0` exactly.

Positions are rational, so `r_12^2` is rational and level 0 holds the base data. For `r_13` and `r_23` in other pairs (nodes P, S, M, R), each new distance is one more
level, so the combined certificate with three distances and the eccentricity is at most
depth 4 in the plain tower. That count is a bound on levels, not a claim about those
certificates; those are other leaves.

## 6. What is not shown

- The bit size of the numerators and denominators. The procedure is exact in any case. A bound
  would be a separate leaf and is not claimed here.
- Machine proof of the induction of section 4. It is the named sorry. `--sorries` lists one gap
  and nothing else. The step it applies, the table of section 3, is checked.
- Floats play no part in any claim.

## 7. Route (b), only named

Alternative: compute an integer minimal polynomial for `E` by resultants. Isolate roots by
Sturm sequences. Test zero by gcd with the minimal polynomial. This is standard (Basu-Pollack-Roy;
Bochnak-Coste-Roy). **Not read here and not used.** Route (a) above needs no outside result.

## 8. Run

```sh
uv run totum three_bodies/leaves/a4-sign-tower.totum.py
uv run totum --sorries three_bodies/leaves/a4-sign-tower.totum.py
```

The first prints the sign table. The second lists one sorry,
`the_decision_is_correct_for_every_tower`: induction on the level of the tower.

## 9. Conclusion for node A

For rational initial data (rational masses, `G`, positions, velocities), the nested-radical
inequalities of the Kepler inner pair listed in section 5 are decided exactly, including
equalities. Other distances and certificates are other leaves. The repo claim "rational intervals settle either strict sign" is
complemented by this exact zero test: when the interval method cannot decide, the tower
`sign` returns `0` or the strict sign.
