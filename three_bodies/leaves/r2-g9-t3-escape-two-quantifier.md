# r2-g9-t3: escape is two quantifiers, not three

Node g9-t3, kind textbook. Status: **proved, conditional on named hand joins J1 to J4** (textbook
calculus and mechanics, all with a hand proof below; none checked by a program). The constants are
re-derived here and agree with note 5, with two small corrections (section 6). The program
`r2-g9-t3-escape-two-quantifier.totum.py` checks all the algebra of the constants. `--sorries` lists
five named steps, J1 to J4.

## Joins made by reading, and sources

- J1. Hand join. Jacobi form of the outer equation: `R'' = Rhat . R''vec + l^2/R^3` and
  `R''vec = -(M/m)(m_i u_i + m_j u_j)`. Derived by hand in section 3. Sorry `jacobi_outer_equation`.
- J2. Hand join. `E` and `L` are conserved, and split as `K = K_pair + K_R`,
  `L = mu rho x rho' + nu R x R'` in the centre-of-mass frame. Sorry `conservation_and_splitting`.
- J3. Hand join. Topology and one-variable calculus: a finite disjoint closed cover of a ray has one
  member; a positive concave function on a ray is nondecreasing. Sorries `closed_cover_is_connected`
  and `concave_positive_nondecreasing`.
- J4. Hand join. `r_ij(t)` and `R(t)` are computable reals, uniformly in the start. The flow leaf
  `r2-g9-t3-flow-computable.md` proves this for the size; its box gives every pair distance, and `R`
  is a fixed rational function of the positions and one square root. I did not re-read that proof
  for `R`. Sorry `matrix_is_pi_one`.
- J5. Convention. Starts are taken in the centre-of-mass frame (total momentum 0, origin at the centre
  of mass), with G = 1 and rational masses. Pair distances do not change by this move. `E` is the
  energy in that frame. For a start with momentum, subtract the rational mean velocity first.
- J6. Not re-derived here. "Escape with speed to spare is Sigma_1" (note 5, Theorem 6 table). Used
  only in section 7 for P.
- Sources. `three_bodies/notes/5-is-there-a-method-for-every-start.md`, Theorem 6, upper-bound
  proof: **read**; its constants are re-derived below. `r2-g9-t3-flow-computable.md`, header: read.
  Marchal and Saari (1976): **not read, not quoted**. Nothing rests on it. The inequality
  `R'' <= -M/(4R^2)` is derived here from scratch.
- Float runs: none.

## 1. The statement, made exact

Fix a start `x` in X: E < 0, no hit for t >= 0. Write `r_ij(t)` for pair distances and
`size(x,t) = max r_ij(t)`. Masses `m_1, m_2, m_3`, `M` their sum, `P = m_1 m_2 + m_1 m_3 + m_2 m_3`.
For a pair `{i,j}` with third body `k`: `m = m_i + m_j`, `mu = m_i m_j / m`, `nu = m m_k / M`.
`rho = x_i - x_j`, `r = |rho|`. `c` is the pair's centre of mass, `Rvec = x_k - c`, `R = |Rvec|`.

Constants. Take a rational `e` with `0 < e <= |E|`. Put `a = P / e`. Let
`h2(a) >= max over pairs of 2(|L|^2 + 2 mu a P) / nu^2` be a rational (it exists: `L` is a rational
vector, so `|L|^2` is rational). Put `b = 4a + 10 h2 / M`. Then `b > a`, and `b` is rational.

**Theorem.** For x in X and any such `e`, `a`, `h2`, `b`, these are equivalent:

1. `size(x,t) -> infinity`.
2. There are a pair `{i,j}` and a time `T >= 0` such that for all real `t >= T`:
   `r_ij(t) <= a` and `R(t) >= b`.

Moreover, in (2) the pair is unique, and "for all real t >= T" can be "for all rational t >= T".
The "if" part (2 => 1) holds for **every** rational `a > 0` with `b` built from it as above. It also
does not use `e`. Only the "only if" part needs `a = P/e`.

## 2. Some pair is always within a

Energy: `E = K - U`, `U = sum m_i m_j / r_ij`. So `U = K + |E| >= |E| >= e`. If all three
`r_ij > a = P/e` then `U < P/a = e`. Contradiction. So at every time some `r_ij <= a`. (Checked:
`cover_some_pair_is_within_a`.) If two pairs are within `a`, say `r_12, r_13 <= a`, then
`r_23 <= 2a` and `size <= 2a`. (`two_pairs_within_a_bound_the_size`.) So **if `size > 2a`, exactly
one pair is within a.** Note 5 says `4a`; `2a` is enough.

## 3. The outer equation (J1)

Let `u_i = (x_k - x_i)/r_ik^3`, `u_j = (x_k - x_j)/r_jk^3`. The force on k is
`x_k'' = -m_i u_i - m_j u_j`. The pair's own force cancels in `m_i x_i'' + m_j x_j''`, so
`c'' = (m_k/m)(m_i u_i + m_j u_j)`. Hence
`Rvec'' = -(1 + m_k/m)(m_i u_i + m_j u_j) = -(M/m)(m_i u_i + m_j u_j)`.

Also `x_i - c = (m_j/m) rho`, `x_j - c = -(m_i/m) rho`, so `x_k - x_i = Rvec - (m_j/m) rho`.
Let `s_i = (m_j/m) r`, `s_j = (m_i/m) r`. Both are `<= r`. Then `|r_ik - R| <= s_i`,
`|r_jk - R| <= s_j`. And `Rhat . (x_k - x_i) >= R - s_i`.

For a function `R(t) = |Rvec|` with `R > 0`: `R'' = Rhat . Rvec'' + (|Rvec'|^2 - R'^2)/R`, and
`|Rvec'|^2 - R'^2 = l^2 / R^2` with `l = |Rvec x Rvec'|`. So
`R'' = Rhat . Rvec'' + l^2 / R^3`.

## 4. The "if" direction (2 => 1)

Assume (2) with `r <= a`, `R >= b >= 4a` on `[T, inf)`.

**Tidal pull.** For `s <= a < R` the map `s -> (R - s)/(R + s)^3` is decreasing (derivative
`-(4R - 2s)/(R + s)^4 < 0`; checked in cross-multiplied form: `tidal_pull_decreases_with_the_offset`). So
`Rhat . (x_k - x_i)/r_ik^3 >= (R - s_i)/(R + s_i)^3 >= (R - a)/(R + a)^3`. Adding with weights `m_i`,
`m_j`, which sum to `m`:
`Rhat . Rvec'' <= -(M/m) m (R - a)/(R + a)^3 = -M (R - a)/(R + a)^3`.
For `R >= 4a`: `125 R^2 (R - a) >= 48 (R + a)^3` (checked, `tidal_pull_for_R_at_least_4a`), so this is
`<= -(48/125) M / R^2`. Note 5's 0.38 is this with 0.384 rounded down.

**Angular momentum of the outer motion.** In the centre-of-mass frame
`L = mu rho x rho' + nu Rvec x Rvec'` (J2). So `nu l <= |L| + mu r |rho'|`. The pair's kinetic energy
`K_pair = (mu/2)|rho'|^2 <= K <= U` (as `E < 0`). With `r_ik, r_jk >= R - a >= 3a`,
`U <= m_i m_j / r + m_k m /(3a)`. So
`(mu r |rho'|)^2 = 2 mu r^2 K_pair <= 2 mu r^2 (m_i m_j / r + m_k m/(3a)) <= 2 mu a (m_i m_j + m_k m/3) <= 2 mu a P`.
(Checked: `pair_share_of_angular_momentum`; `m_i m_j + m_k m = P`.) Hence
`l <= (|L| + sqrt(2 mu a P))/nu =: h`, and `h^2 <= 2(|L|^2 + 2 mu a P)/nu^2 <= h2`
(from `(x+y)^2 <= 2x^2 + 2y^2`, checked).

**Absorbing the centrifugal term.** `R'' <= -(48/125) M/R^2 + h2/R^3`. Since `R >= 10 h2/M`, we have
`h2 <= (M R)/10 <= (67/500) M R`, because `10 >= 500/67`. Then `h2/R^3 <= (67/500) M/R^2` and
`48/125 - 67/500 = 1/4`. So **`R'' <= -M/(4 R^2)` for all `t >= T`.** (Checked:
`centrifugal_is_absorbed`, `the_constants_fit`.)

**R tends to infinity.** `R > 0` and `R'' < 0` on `[T, inf)`: `R` is concave and positive, so
`R' >= 0` everywhere there (else `R' <= -c < 0` from some time on and `R` becomes negative; J3).
So `R` is nondecreasing, `R >= b`. Suppose `R <= R_inf < infinity` always. Then
`R'' <= -kappa` with `kappa = M/(4 R_inf^2) > 0`, so `R'(t) <= R'(T) - kappa (t - T) < 0` for large `t`
(checked: `radial_speed_cannot_stay_nonnegative`). Contradiction. So `R -> infinity`, and
`size >= r_ik >= R - a -> infinity`. ∎

This direction used `E < 0` only in `K <= U`, and used no other property of `a`.

## 5. The "only if" direction (1 => 2)

Assume `size -> infinity`. Choose `T0` with `size(x,t) > 2a` for `t >= T0`. Let
`A_ij = { t >= T0 : r_ij(t) <= a }`. Each is closed, since `r_ij` is continuous (no hit). By
section 2 their union is `[T0, inf)`, and by `size > 2a` they are pairwise disjoint. A finite disjoint
closed cover of a connected set has one nonempty member (J3). So one pair, say `{i,j}`, has
`r_ij <= a` on all of `[T0, inf)`.

Then `size = max(r_ij, r_ik, r_jk)`, and `size > 2a > a` means `size = r_ik` or `r_jk`. Both are
within `a` of `R` (section 3, using `r <= a`), so `R >= size - a`. Hence `R -> infinity`, and there is
`T >= T0` with `R >= b` on `[T, inf)`. ∎

Nothing in this direction depends on `b`. It depends on `a` only through "some pair is always within a".

## 6. Corrections of note 5

- The pair-change argument works for `size > 2a`, not only `4a`. And it is a connectedness argument
  on closed sets, not "a moment when two pairs are, or none". The former is exact; the latter needs
  the same facts.
- "R stays positive so it can never fall" is not the point. Concavity and positivity give `R' >= 0`.
  The limit step is as note 5 says.
- The constant 0.38 is `48/125 = 0.384`. The condition `R >= 4a` is what makes `(R-a)/(R+a)^3`
  large enough. Note 5 takes `b >= 4a` and `b >= 10 h^2/M`; I take `b = 4a + 10 h2/M`, which is
  bigger than both (safe) and strictly above `a`.
- `h` was "at most a number h". Here it is explicit: `h = (|L| + sqrt(2 mu a P))/nu`, and
  `h2` rational avoids the square root. Maximise over the three pairs so the constant does not depend
  on which pair is found.

## 7. Complexity

**The matrix is Pi_1 and closed.** For fixed pair and `T`, the condition for one real `t` is
`r_ij(t) <= a and R(t) >= b`, two closed conditions. For all real `t >= T` it is equivalent to all
rational `t >= T`, by continuity of `t -> (r_ij, R)` (J3). By J4 there is a program `F(x, t, n)`
returning a rational `q` with `|q - r_ij(t)| <= 2^-n` (for x in X, every t). For a computable real,
"real <= rational a" holds iff `q_n <= a + 2^-n` for all n. (If `real <= a` then `q_n <= a + 2^-n`;
if `q_n <= a + 2^-n` for all n then `real <= a + 2^(1-n)` for all n.) Likewise "real >= b". So the
matrix `for all rational t >= T, for all n: (q_n <= a + 2^-n and q'_n >= b - 2^-n)` is Pi_1.
Written with "if F halts in s steps with value q" it is Pi_1 on every input, halting or not.

**Constants are computable.** `E < 0` is decidable and `E` has a rational interval enclosure of any
width (radicals, general_theorem part 1). For `x` in X search until the upper end `hi < 0` and put
`e = -hi`. Then `0 < e <= |E|`. `P`, `a`, `|L|^2`, `h2`, `b` are rational and computed from `x` with
no further search. The pair is a choice among three.

**Theorem (Sigma_2).** On X, `escape = { x : size -> infinity }` equals
`X and { x : exists pair, exists T in Q, exists e, [certified E <= -e] and for all t >= T [matrix] }`,
a Sigma_2 relation (Sigma_1 certificate for `e`, then Pi_1). Equivalently, with `e` fixed
canonically as above, `exists T for all (t,n)`. So the three-layer form "for all N exists T for all
t" was not needed. This is **Sigma_2 relative to X**: off X the formula is defined but means nothing.

**Consequences, conditional on J6.** Within X, `P = escape and not (speed to spare)`.
Speed to spare is Sigma_1 (note 5), so its complement is Pi_1, in Sigma_2. So P is Sigma_2.
`O = X minus (B or escape)`: `B` is Sigma_2 (note 5: exists N for all t size <= N) and escape is
Sigma_2, so `O` is Pi_2. This matches the table in note 5. This leaf only supplies the escape row
with constants shown; it does not touch B or J6.

## 8. What is not obtained

- **Not Sigma_1.** The matrix `for all t >= T` is a genuine Pi_1 statement and I do not refine it to
  Sigma_1. A finite certificate would have to prove it. The natural attempt is a forward-invariant
  region at one time `T`: `R >= b`, `R' >= 0`, outer energy positive, inner energy bounded. For
  hyperbolic escape (speed to spare) the outer energy is strictly positive, a Sigma_1 test, and the
  region plausibly closes. For zero-speed escape the outer energy tends to 0, the invariance
  margin vanishes, and this is exactly node P2 (equality at the threshold). I claim nothing here
  about such a refinement. It is the next leaf, not a consequence of this one.
- **No lower bound.** That `escape` is not Sigma_1 on X is not shown here.
- **Marchal and Saari** (1976), where the radial inequality is used in a dynamical classification,
  was not read. The inequality was derived directly, and needs no citation.
- **Collisions** are outside X. For starts with a later hit, "escape" is not defined by this matrix.

## 9. Verdict

The statement is true, with a corrected and explicit form (section 1). It holds on X, for any
rational `a > 0` in one direction, and for `a = P/e` in both. P is Sigma_2 relative to X and O is Pi_2,
if J6 and note 5's B row hold. Proved modulo J1 to J4, each a textbook step with a hand proof above
(J4 uses the flow leaf). The program checks the algebra for all values of its unknowns.
