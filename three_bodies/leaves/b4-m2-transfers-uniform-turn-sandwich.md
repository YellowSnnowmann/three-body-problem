# b4-m2-transfers-uniform-turn-sandwich: one turn sandwich for every pair

Serves node M2 of `LEAF_B.md`, the three residual ids **m2-transfers-r8, r9, r10, r38**, and the
turn calculus behind the B2 J2/J5 joins of `c5-s2tail` and the spectral-theorem sorry of `c2-m1-a1`.
Kind: textbook calculus, unified over all pairs
and turns. Program: `b4-m2-transfers-uniform-turn-sandwich.chem.py` (run `uv run chemlean FILE`
and `--sorries`).

**Status: proved-conditional.** Every algebraic and arithmetic step is checked by chemlean, for all
masses and every choice of far body. Two steps are genuine real analysis, hand-proved in section 3,
and chemlean has no rule for either: the integral remainder of Taylor's formula and the
mean-value inequality along a segment. They stay named `sorry`. The older
`symmetric_norm_is_sup_of_quadratic_form` sorry is **removed**: the Hessian norm bound is proved
directly by a polynomial expansion, with no spectral theorem. So the turn calculus is reduced from
three sorries (K6) to two, and those two are the only real-analysis facts left.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/leaves/c2-m1-a1-margin-iff-bounded-apocentres.md` / `.chem.py` | read in full. Its three sorries are re-derived here; the spectral-theorem one is discharged. |
| `three_bodies/leaves/m2-turn-margin-formula.md` / `.chem.py` (formula F, bound T1) | read in full. Re-derived, not quoted. Its join 3 is re-derived as J-hyp. |
| `three_bodies/leaves/c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` / `.chem.py` | read. The `(2/21) c_k/R` and `c_k/(R-b0)` form and the J2/J5 turn algebra are taken over as the companion form G; its J8 is not. |
| `three_bodies/leaves/r2-g3-s2-caseII-restated-trichotomy.md` | read. Its Theorem A (`u_n R_n -> c`) is the model for G4. |
| `three_bodies/fact_what_is_left.chem.py`, `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`, `the_spin_of_the_far_body_is_bounded` | read. Used for the explicit size `S1`; re-derived in section 2. |
| `three_bodies/leaves/README.md`, `LEAF_B.md` | read. |
| `ROUND2.md`, `three_bodies/leaves/ROUND2.md`, the `CORE-c*.md` judges | **not re-read for this leaf.** Only the task text names their results. |
| Note 107 (handover gate), note 41 (matched limits), note 89 (binary clock) | **quoted, not read.** Nothing here rests on them. Section 2 re-derives the one size fact that matters, from `fact_what_is_left` directly. |
| Legendre generating function, `abs(P_k) <= 1`, Banach's diagonal-norm fact | **not used.** They were K6's third sorry. Section 3.3 shows they are unnecessary. |
| Taylor's formula, the mean-value inequality, the Hessian of `1/abs(z)` | textbook calculus, recalled and hand-proved here; not read from a text. |

Third-party papers (GMPS oscillatory orbits, Chazy classes, Sitnikov) are **not used and not read**.
Nothing rests on any unread source.

## Joins that no program checks

1. **J-def.** A turn of the far body `k` is an apocentre: `R' = 0` and `R'' <= 0`, as in `LEAF_B.md`
   and K6. The program takes Newton's law only through the algebra of A2.
2. **J-rad.** At `R' = 0`, `R R'' = |Y'|^2 + Y.Y''`. Differentiate `R^2 = Y.Y` twice.
3. **J-tri.** `|Y + s q| >= R - |s| r`, and `1/z^3` falls as `z` grows.
4. **J-hyp.** The turn hypotheses `R >= 8 r` and `R >= 2 h^2/(G M)` hold beyond `S1`. This is quoted
   from `fact_what_is_left` and re-derived in section 2. Nothing in the program re-proves it.
5. **J-frame.** `E` and `E_pair` are the centre-of-mass-frame energies.
6. **J-seq.** The step from the pointwise sandwich to `sup`, `inf`, `liminf`, `limsup` of the turn
   sequence, including the empty and finite sequences (section 6).
7. **J-val.** The stored K6 turn numbers are the enclosure midpoints of K6, not re-run.

## 1. Setup and the exact formula

Fix masses `m1, m2, m3 > 0`, `G > 0`, and a far body `k` with pair `{i, j}` the other two. Put

    M = m1 + m2 + m3,  M_p = M - m_k,  n = m_i m_j / M_p,  f = m_k M_p / M,
    alpha = m_j / M_p,  beta = m_i / M_p,  q = x_j - x_i,  r = |q|,
    Y = x_k - (m_i x_i + m_j x_j)/M_p,  R = |Y|,  h = |Y x Y'|,  B_k = G m_k M_p.

Then `x_k - x_i = Y + alpha q`, `x_k - x_j = Y - beta q`, with lengths `d_i`, `d_j`. In the centre
frame the energy is exactly

    E = E_pair + (f/2)|Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j.

With `u = E_pair - E` and `motion = (f/2)|Y'|^2`, and `tide = G m_k (m_i/d_i + m_j/d_j - M_p/R)`,

    u = B_k / R - motion + tide.                                            (F)

This is an identity. **Checked:** `A1` (the kinetic split, a polynomial identity per coordinate),
`A2` (the pair force cancels in the outer acceleration), `A3` (formula F from the definitions).

## 2. The two turn hypotheses, re-derived from `fact_what_is_left`

`fact_what_is_left` (read) proves `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`:
for `R >= S1 := max(8 rho, 2 C / K)` with `K = G M` and `C = 6 G M rho + jm^2`,

    -3 K / (2 R^2) <= R'' <= -K / (2 R^2).                                 (pull)

Here `rho` is the pair radius (`r` of section 1), and `jm^2` is the bound of
`the_spin_of_the_far_body_is_bounded` on the far body's spin per unit reduced mass, `j = |Y x Y'|`,
so `jm >= h`.

* `R >= S1` gives `R >= 8 rho`, i.e. `R >= 8 r`. This is the first turn hypothesis.
* `R >= S1` also gives `R >= 2C/K = 12 rho + 2 jm^2/(G M)`. Since `jm^2 >= h^2`, this gives
  `R >= 2 h^2/(G M)`. This is the second turn hypothesis.

So for `R` beyond the explicit `S1` of `fact_what_is_left`, both quoted turn hypotheses hold, with no
extra assumption. The arithmetic of this step is **checked:** `Jh_the_turn_hypotheses_hold_beyond_S1`
(from `R >= 8 rho`, `R >= 2C/(G M)`, `C = 6 G M rho + jm^2`, `jm >= h`). What is *not* re-proved is
`(pull)` itself and the identification `rho = r`, `jm >= h`, which is the reading join **J-hyp**. Nothing
below re-proves `(pull)`.

## 3. The calculus facts, hand-proved

### 3.1 The Tide bound `T1`

Let `g(t) = 1/|Y + t q|`, so `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, `1/R = g(0)`, `alpha + beta = 1`.

    tide = B_k [ beta (g(alpha) - g(0) - alpha g'(0)) + alpha (g(-beta) - g(0) + beta g'(0)) ].

The first-order parts `beta alpha g'(0) - alpha beta g'(0)` cancel. So `tide = B_k (beta e1 + alpha e2)`
with `e1, e2` the two Taylor remainders of `g` at `t = alpha`, `t = -beta`.

*Hessian.* `Hess(1/|z|) = (3 z z^T - |z|^2 I)/|z|^5`. For a vector `v`, put `a = (z.v)^2`,
`Z = |z|^2 |v|^2`. Cauchy-Schwarz (`a <= Z`) gives `|3a - Z| <= 2Z`. **Checked:**
`B1_hessian_quadratic_form_is_at_most_twice_the_scale`, and `B2_cauchy_schwarz_from_lagrange_identity`
proves `Z - a` is a sum of three squares, so `a <= Z` with no spectral theorem.

*Norm, directly.* `|H(z) v|^2 = |3 s z - Z v|^2 / Z^5` with `s = z.v`, `Z = |z|^2`. The expansion
`sum_i (3 s z_i - Z v_i)^2 = Z (3 s^2 + Z V)`, `V = |v|^2`, is a **polynomial identity** (checked:
`B3a`). With `s^2 <= Z V` this gives `|H(z) v|^2 <= 4 V / Z^3`, i.e. `|H(z) v| <= 2 |v| / |z|^3`
(**checked:** `B3`). This replaces `||H|| = sup |v^T H v|` (the spectral theorem) by one line of
algebra. **This is the improvement over K6**: the sorry `symmetric_norm_is_sup_of_quadratic_form` is
gone.

*Segment.* For `|t| <= rho = max(alpha, beta)`, `|Y + t q| >= R - rho r > 0` (J-tri, needs `R > rho r`,
true as `R >= 8 r`). So `g'' = q^T Hess(1/|.|) q <= 2 r^2 K`, `K = 1/(R - rho r)^3`.

*Taylor (C1, sorry).* For `f` of class `C^2` on `[0, 1]`,

    f(1) - f(0) - f'(0) = int_0^1 (1 - s) f''(s) ds,   so   |f(1) - f(0) - f'(0)| <= (1/2) sup |f''|.

*Proof.* `f(1) - f(0) = int_0^1 f'(s) ds`. Integrate by parts: `int_0^1 f'(s) ds = [ (s-1) f'(s) ]_0^1
- int_0^1 (s-1) f''(s) ds = f'(0) + int_0^1 (1-s) f''(s) ds`. Rearranged. For the bound,
`|int_0^1 (1-s) f''(s) ds| <= sup|f''| int_0^1 (1-s) ds = (1/2) sup|f''|`. `[]`

So `|e1| <= alpha^2 r^2 K`, `|e2| <= beta^2 r^2 K`, and

    |tide| <= B_k (beta alpha^2 + alpha beta^2) r^2 K = B_k alpha beta r^2 K =: T1.     (**checked:** C3)

### 3.2 The outer acceleration from the first derivative

Newton's law gives (checked: A2) `Y'' = -G M (beta F(D1) + alpha F(D2))`, `F(z) = z/|z|^3`, `D1 = Y + alpha q`,
`D2 = Y - beta q`. So `a_tide = Y'' + G M F(Y) = -G M [ beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y)) ]`.
No first-order cancellation is needed here. `DF = -Hess(1/|z|)`, with norm at most `2/|z|^3 <= 2K` on the
segment (section 3.1).

*Mean-value inequality (C2, sorry).* For `F` of class `C^1` on a segment,
`F(Y + v) - F(Y) = int_0^1 DF(Y + s v) v ds`, so `|F(Y + v) - F(Y)| <= |v| sup_seg ||DF||`.

*Proof.* `h(s) = F(Y + s v)` is `C^1` with `h'(s) = DF(Y + s v) v`; the fundamental theorem of calculus
gives `h(1) - h(0) = int_0^1 h'(s) ds`; take norms and bound `||DF||` on the segment. `[]`

Hence `|F(D1) - F(Y)| <= 2 alpha r K`, `|F(D2) - F(Y)| <= 2 beta r K`, and

    |a_tide| <= G M (beta 2 alpha r K + alpha 2 beta r K) = 4 G M alpha beta r K.       (**checked:** C4)

So the price of dropping the third derivative is the constant, not the sign. This discharges K6's other
two sorries at the level of the bound (they were `tide_bound_T1_of_m2` and the third-derivative route).

### 3.3 No third derivative

K6 bounded `a_tide` through the second derivative of `F` (`6/|z|^4`, from `|P_3| <= 1` and Banach's
diagonal-norm fact) — the third derivative of `1/|z|`. Section 3.2 shows it is not needed. The constants
suffer: the lower constant becomes `275/686 > 0.4008` instead of K6's `2325/4802 > 0.4841`. Nothing
below depends on its value, only on its being positive.

## 4. The far constants

Assume `R >= 8 r`, so `x = r/R <= 1/8`, and `rho = max(alpha, beta) <= 1`, `alpha beta <= 1/4`.

* Motion, apocentre route: `motion <= w/2 + P` with `P = f R |a_tide|/2` (section 5) and
  `P <= (32/343) w` (**checked:** D4).
* Motion, spin route: `R >= 2 h^2/(G M)` gives `h^2/R^2 <= G M/(2R)`, so
  `motion = (f/2)(h^2/R^2) <= (f G M)/(4R) = B_k/(4R) = w/4` (**checked:** E4). And `motion >= 0`.
* Tide: `y = 1 - rho x >= 7/8` (D1), so `T1 = w alpha beta x^2 / y^3 <= (2/343) w` (**checked:** D3),
  and `2/343 <= 1/100`.

## 5. The turn sandwiches

At a turn of `k`, `u = w - motion + tide`. Two routes.

**(a) Apocentre route.** From J-rad and `R'' <= 0`: `|Y'|^2 <= G M/R + R |a_tide|`, so
`motion <= w/2 + P` with `P = f R |a_tide|/2 <= (32/343) w` (section 4). With `|tide| <= (2/343) w`:

    u >= (1/2 - 32/343 - 2/343) w = (275/686) w,     u <= (1 + 2/343) w = (345/343) w.

**Checked:** `E1`, `E2`, `E5`.

**(b) Spin route.** `motion <= w/4 >= 0` and `|tide| <= w/100`:

    u >= (1 - 1/4 - 1/100) w = 0.74 w,     u <= (1 + 1/100) w = 1.01 w.

**Checked:** `E3`, `E5`.

Both hold at every far turn. The **sharpest combined** sandwich at a far turn is therefore
`0.74 B_k/R <= u <= (345/343) B_k/R`: the spin route gives the better lower constant `0.74 > 275/686`,
and the apocentre route the better upper constant `345/343 < 1.01`. Neither route dominates the other
on both sides.

## 6. All pairs at once: the three-valued form and the sequences

The far body changes with the turn, so at turn `n` the far body is `k_n` and `B_n = B_{k_n}`. From A1's
`M_p = M - m_k`,

    B_k = G m_k (M - m_k),

so `B` has **one value per far body**, three in all: `B_k = G m_k (M - m_k)`, `k = 1, 2, 3`
(**checked:** `F1a`). Let `B_min = min_k B_k`, `B_max = max_k B_k`. At every turn with `R >= max(8 r, S1)`,
`c B_k <= u_n R_n <= C B_k`, so `B_k >= B_min` and `B_k <= B_max` give

    c B_min <= u_n R_n <= C B_max,   c = 275/686,  C = 345/343          (**checked:** F1b, F1c)

(or `c = 0.74`, `C = 345/343` for the sharpest combined lower side). This is uniform over the three
values and over which of the other two bodies is `i` or `j`.

**Pointwise thresholds** (`u_n R_n` is the turn data, `R_n` the radius). **Checked:** F2.

* (i) `u_n >= e > 0` at a turn gives `R_n <= C B_max / e`.
* (i) `R_n <= S` gives `u_n >= c B_min / S > 0`.
* (ii) `0 < u_n <= e` gives `R_n >= c B_min / e`.
* (ii) `R_n >= S` gives `u_n <= C B_max / S`.

**The sequence step (J-seq, by hand).** Put `theta_n = u_n R_n / B_n`, so `theta_n` lies in `[c, C]`.

* *(i)* If `u_n >= m > 0` for all `n >= n0`, then `R_n <= C B_max/m`: bounded. If `R_n <= S` for all
  `n`, then `u_n >= c B_min/S > 0`: a common margin. The first direction uses only `C B_max`.
* *(ii)* If `limsup R_n = infinity`, take `n_l` with `R_{n_l} -> infinity`; then
  `u_{n_l} <= C B_max/R_{n_l} -> 0`, and `u_n > 0` always, so `liminf u_n = 0`. Conversely if
  `liminf u_n = 0`, take `n_l` with `u_{n_l} -> 0`, `u_{n_l} > 0`; then
  `R_{n_l} >= c B_min/u_{n_l} -> infinity`, so `limsup R_n = infinity`. Along the whole sequence the
  same argument gives `u_n -> 0` iff `R_n -> infinity`. `[]`

**Empty and finite turn sequences.** If there are no turns, the conjunction "for all `n`, `c B_min <=
u_n R_n <= C B_max`" holds vacuously, `sup R_n = 0 < infinity` (sup over the empty set), and every
`e > 0` is a common margin. **Checked:** `F3a` (the empty tuple satisfies the sandwich; `sup = 0`). If
the sequence is finite and nonempty, `sup R_n = max R_n`, a finite number, so a common margin exists and
equals `c B_min / max R_n` by (i). **Checked:** `F3b` (the max of two radii; induction adds the rest). So
both equivalences (i) and (ii) hold for the empty, the finite nonempty, and the infinite turn sequence.

## 7. The c5-s2tail companion form

The c5 leaf replaces the gate bound `r_ij <= b` by the energy gap bound `r_ij <= b0`, with
`b0 = Sig/W`, `Sig = m1 m2 + m1 m3 + m2 m3`, `W = -E > 0`, and `c_k = m_k M_p`. At a turn with
`R >= 6 b0`,

    (2/21) c_k / R  <=  u  <=  c_k / (R - b0),      and  u R -> c_k.        (**checked:** G)

Details: `g <= Sig/W = b0` (G1, from `K >= 0`, `E = -W`, `U <= Sig/g`); `Phi = m_k(m_i/r_ik + m_j/r_jk)`
lies in `[c_k/(R+b0), c_k/(R-b0)]`, so `u <= Phi <= c_k/(R-b0)` (G3); the turn `R'' <= 0` gives
`K <= c_k R/(2(R-b0)^2)`, so with `t = b0/R <= 1/6`, `u >= (c_k/R)(1/(1+t) - 1/(2(1-t)^2)) >= (2/21)c_k/R`
(G2a, G2). The sharp form `c_k - (c_k b0 + Lam^2/(2 nu))/R <= u R <= c_k + 2 c_k b0/R` gives `u R -> c_k`
(G4), where `Lam` bounds the outer angular momentum and `nu = M_p m_k/M`. This is the checked algebra of
c5's J2 (the turn bound `K <= c_k R/(2(R-b0)^2)`) and J5 (the energy split `u = Phi - K`), so the
corresponding B2 joins of `c5-s2tail` are supplied; its J8 (local constancy) is not part of this leaf.

## 8. What closes, and what remains open

**Discharged here (checked by chemlean, no sorry):** the Jacobi energy split (A1, A3) and the outer
radial identity's kinematic core (A2); the explicit-size step that the turn hypotheses hold beyond `S1`
(Jh); the Hessian quadratic form and **norm** bound, with the spectral theorem removed (B1, B2, B3a, B3);
the tide bound T1 and the outer-acceleration bound (C3, C4); all far
constants (D); both turn sandwiches and the sharpest combined form (E); the three-valued `B_min/B_max`
form (F1); the four pointwise thresholds and the empty/finite sequence cases (F2, F3); the c5 companion
form and `u R -> c_k` (G). This supplies the checked algebra behind the B2 **J2** (Jacobi equation, A2,
A3) and **J5** (Jacobi kinetic and energy split, A1, A3) joins of `c5-s2tail`, and makes explicit the
`c2-m1-a1` extension to a changing pair (section 6). It does **not** cover `c5-s2tail`'s **J8**
(local constancy of the innermost pair), which is a separate hand argument and is not part of the turn
sandwich, nor J2's radial identity `R R'' = |Q'|^2 - R'^2 + Q.Q''` (that is J-rad, a hand join).

**Still open (named `sorry`, hand-proved in section 3):**
`C1_taylor_second_order_remainder` and `C2_mean_value_inequality_for_a_vector`. chemlean is an exact
real-algebraic prover (polynomial identities, sums of squares, linear and nonlinear real arithmetic) and
has no rule for the integral remainder or the mean-value inequality; a new proof rule would belong in
chemlean as its own pull request, which this leaf does not make. These two are the **only** remaining
calculus inputs of the turn sandwich.

**Joins left by reading:** J-def, J-rad, J-tri, J-hyp (section 2), J-frame, J-seq (section 6), J-val.

**Not addressed (belongs to other nodes):** the turn *existence* (that a far apocentre occurs at all,
node R and M0); the transfer *gate* of note 107 (node M2's gate leaves, quoted not read here); the
compact passages outside `R > S` (c5's compact phase). This leaf is the static turn calculation only; it
does not decide whether `sup R_n` is finite. In particular it does **not** claim node M2 is closed: it
supplies the uniform sandwich that every M2 transfer needs, and leaves the gate and the pass-through to
the other M2 leaves.

## 9. Check against the existing theorems

* `c2-m1-a1`'s `(275/686) B <= u R <= (345/343) B` is section 5(a) for one fixed pair. This leaf adds the
  spin route (section 5(b)), removes the spectral-theorem sorry, and makes `B` change with the turn.
* `m2-turn-margin-formula`'s `0.74 w <= u <= 1.01 w` is section 5(b); its two sorries (`jacobi_split`,
  `tide_is_small`) are A3 and C3 here.
* `c5-s2tail`'s `(2/21) c_k/R <= u <= c_k/(R-b0)` is section 7; consistent with section 5, with the
  different normalization (`b0` vs `r/R <= 1/8`).
* `r2-g3`'s Theorem A (`u_n R_n -> c`) is G4.

## 10. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.chem.py
~~~

The first runs with no false claim: **35 theorems, 5 resting on a sorry, 27 on assumptions.**
`--sorries` lists exactly two: `C1_taylor_second_order_remainder` (waiting: `C3_tide_bound_T1`,
`E1_apocentre_lower_bound_275_over_686`) and `C2_mean_value_inequality_for_a_vector` (waiting:
`C4_outer_acceleration_bound_from_the_first_derivative`, `E1_apocentre_lower_bound_275_over_686`).
No float is used in any claim; there is no float run in this leaf.
