# r3-k2-graph-faa-di-bruno-exponent-improvement

Serves `r3-k2-graph-decision-relative-hypothesis`. Kind: textbook calculus.

**Result: proved by hand, with q = k.** For k <= 4 the C^k norm of `phi` is at most
`C_k eps M^k`. At k = 4 that is `q = 4`, not 32, and not even 8. The proof is below. The
joins by reading are listed first. Scalar steps are in the `.totum.py` file next to this one
(`uv run totum <file>` ends "not finished", resting on 3 named sorries and the given
hypotheses; the 3 sorries are the analytic steps proved by hand here).

## 0. Sources and joins

- `r2-g3-shear-chart-c1-small.md`, sections 1 to 5. **Read.** The setting, the hypotheses
  (A1) to (A4), `F`, `Psi`, and the crude `M^32` are taken from there.
- Faa di Bruno (chain rule for k-th derivatives as a sum over partitions of the k
  slots), Leibniz rule, inverse function theorem. **Textbook, from memory, not looked up.**
  Only the partition form is used (section 5).
- Joins by reading, no program checks them:
  1. The setting of section 1 equals the one in `r2-g3-shear-chart-c1-small.md` section 1.
  2. The three analytic steps of the `.totum.py` file (sorries `g_*`) are the hand proofs of
     sections 3, 4, 5.
  3. The use of sup bounds on `||D^n F||` at the point `Psi^-1(lambda, r)` for `|r| <= 2`
     (the image lies in `U`, by the leaf, section 2, step 5).
  4. `C_k` denotes constants depending on `k` only (not on `M`, `eps`, `p`).
- Nothing here uses Herman or any paper.

## 1. The statement

Setting of the leaf. `U = S^1 x I0`. `G(lambda, j) = (lambda + omega0(j) + e1, j + e2)`.
`e = (e1, e2)` is C^5 with `||e||_{C^5} <= eps <= 1/100`. `omega0` is C^5, `M = max_{1<=k<=5}
sup |omega0^(k)|`, `M >= 11`. `r = omega0 + e1 - n - gamma_0`, `|r_j| >= 10`, `||r||_{C^5} <=
2M`. `F = omega0(j+e2) - omega0(j) + e1(G) - e1`. `Psi = (lambda, r)`. `phi = F o Psi^-1`
on `|r| <= 2`.

**Theorem.** For each `k` in `{0, 1, 2, 3, 4}` there is `C_k` (depending on `k` only) with

    ||phi||_{C^k} <= C_k eps M^max(k, 1).

In particular `||phi||_{C^4} <= C_4 eps M^4`: the exponent is `q = 4`.

(The leaf stated `q = 2 k^2 = 32`; the goal "q <= 8" is beaten by a factor of 2.)

The two ingredients:

- (I) For the inverse `J(lambda, r)` of `r` in `j`: `||D^i J|| <= C_i M^(i-1)` for `1 <= i <=
  4`. The leaf had `M^(2i-1)`.
- (II) `||D^n F|| <= C_n eps M^n` for `1 <= n <= 4`. The leaf had this too.

The leaf's loss: it multiplied the maximum of (II) at order `k` by the maximum of the
chart factors in the worst slot, `(1 + max ||D^i J||)^k`. The partition sum shows that the
exponents of the two ingredients add up to `k`, not `k + k(2k-1)`.

## 2. Notation

`Phi(lambda, r) = (lambda, J(lambda, r))`, where `J` is defined by `r(lambda, J) = r`.
`Phi = Psi^-1`. `phi = F o Phi`. `A = r_j^-1 d_j` and `B = d_lambda - r_lambda r_j^-1 d_j`
act on functions of `(lambda, j)`. For `g(lambda, j)`:
`d_r (g o Phi) = (A g) o Phi` and `d_lambda|_r (g o Phi) = (B g) o Phi`
(the chain rule, since `J_r = 1/r_j` and `J_lambda = -r_lambda / r_j`).
So `D^i J` is a sum of words of length `i` in `A, B` applied to the function `j`.

## 3. (I) The chart derivatives

**Class.** A *monomial* is `r_j^-s * prod_l d^(alpha_l) r` with `s >= 0` an integer, and each
multi-index `alpha_l` in `N^2` with `|alpha_l| >= 1` and `alpha_l != (0, 1)` (so `r_j`
itself never stands in the numerator). Its *weight* is `w = sum_l (|alpha_l| - 1)`.

**Claim.** For `i >= 1`, `D^i J` is a finite sum (the number of terms depends on `i`)
of monomials of weight `<= i - 1`, with integer coefficients.

*Proof.* `i = 1`. `A j = r_j^-1` and `B j = -r_lambda r_j^-1`. Weights `0`.
Step. Let `m` be a monomial of weight `w`.
- `A` or `B` differentiating a numerator factor `d^alpha r` turns it into `d^(alpha + e) r`
  with `|alpha + e| = |alpha| + 1 >= 2`. This is allowed (not `(0,1)`), and the weight rises
  by `1`.
- `d_j` or `d_lambda` on `r_j^-s` gives `-s r_(j*) r_j^(-s-1)`, a factor of order 2, weight
  `1`, allowed. Weight rises by `1`.
- The prefactor `r_j^-1` adds `1` to `s`, weight unchanged. The prefactor `-r_lambda r_j^-1`
  of `B` adds a factor `r_lambda`, `alpha = (1, 0)`, allowed, weight `0`.

So each application of `A` or `B` raises the weight by at most `1`. After `i` steps the
weight is `<= i - 1`. QED.

**Size.** On `U`: `|r_j^-1| <= 1/10`. A numerator factor with `|alpha| = 1` is `r_lambda =
e1_lambda`, `|.| <= eps <= 1`. A factor with `|alpha| >= 2` has `|.| <= 2M` (as `||r||_{C^5}
<= 2M`; here `i <= 4` needs orders up to 4). The number of factors with `|alpha| >= 2` is at
most the weight (each adds at least `1`). With `2M >= 1`:

    |monomial| <= (2M)^w <= (2M)^(i-1).

Hence `||D^i J|| <= C_i M^(i-1)` for `1 <= i <= 4`. (`.totum.py`:
`b_the_weight_of_D_k_J_is_at_most_k_minus_one_at_each_order_up_to_four`; the induction
itself is the sorry `g_the_inverse_derivative_weight_count...`, shown here by hand.)

Compare the leaf: "at most `2k-1` derivatives of order `1..k`". The count was right in
degree but it priced every numerator factor at `M`, including `r_lambda`, and counted
the same factor several times. With weight, the right count is `k-1`, not `2k-1`.

## 4. (II) The norms of F

`F = F1 + F2`, `F1 = omega0(j + e2) - omega0(j)`, `F2 = e1 o G - e1`.

**F1.** `F1 = e2 * Q`, `Q = int_0^1 omega0'(j + t e2) dt`. By Faa di Bruno for the
composition `omega0^(1+b)(j + t e2)`, a derivative of `Q` of order `b <= 4` is a sum of
terms `omega0^(1+b')(j + t e2) * prod D^(i)(j + t e2)` with `b' <= b`, integrated in `t`.
The inner function `j + t e2` has first derivative of size `<= 1 + eps` in the `j` slot
and every derivative of order `>= 2`, or in the `lambda` slot, is `<= eps`. So
`||D^b Q|| <= C_b M` (needs `omega0^(5)` at `b = 4`; this is available). Leibniz gives
`||D^n F1|| <= C_n eps M` for `1 <= n <= 4` (`D^(n1) e2` has norm `<= eps`).

**F2.** `G = (lambda + omega0(j) + e1, j + e2)`. Its first derivatives are `(1 + e1_lambda,
omega0' + e1_j; e2_lambda, 1 + e2_j)`, each `<= 2M` in norm, and its derivatives of order
`2 <= i <= 4` are `<= omega0^(i) + eps <= 2M`. Faa di Bruno for `e1 o G`:

    D^n (e1 o G) = sum over partitions pi of n slots of  D^|pi| e1 (D^|B| G : B in pi),

each term `<= eps (2M)^|pi| <= eps (2M)^n`. So `||D^n F2|| <= C_n eps M^n`. The second
piece `e1` has norm `<= eps <= eps M^n`.

So (II): `||D^n F|| <= C_n eps M^n`, `1 <= n <= 4` (the `F1` part is `eps M <= eps M^n`).
This power is **sharp for F**: `e1 = eps sin(2 pi lambda)` gives `d_j^n (e1 o G) = eps (2 pi
omega0')^n cos(...)` when `omega0' ~ M` (`omega0` linear, `omega0' = M`). It is not sharp for
`phi`; see section 7.

## 5. Composition: the partition sum

`phi = F o Phi`, `Phi = (lambda, J)`. Let `n >= 1`. By Faa di Bruno, `D^k phi` is a sum over
partitions `pi` of the `k` derivative slots, of

    (D^|pi| F) o Phi  [ D^|B| Phi : B in pi ],    |pi| = number of blocks.

The first component of `Phi` is `lambda`: `D^|B| Phi_1 = 0` for `|B| >= 2`, and for `|B| = 1`
it is a unit vector (norm `1 = M^(|B|-1)`). The second is `J`: `|D^|B| J| <= C M^(|B|-1)`
by (I) (`|B| = 1`: `1/10` and `1/10`, both `<= C M^0`). So in all cases each block
contributes `<= C M^(|B| - 1)`. The product over blocks is `<= C M^(sum (|B| - 1)) =
C M^(k - |pi|)`. With (II) for `n = |pi|`:

    term <= C eps M^|pi| * M^(k - |pi|) = C eps M^k.

The exponent is `k`, **whatever `|pi|` is** (`.totum.py`:
`a_a_term_with_n_outer_slots_has_exponent_n_plus_k_minus_n_equal_k`). The number of
partitions is a constant depending on `k`. This gives `||D^k phi|| <= C_k eps M^k`, `1 <= k <=
4`. For `k = 0`, `|phi| <= |F1| + |F2| <= M eps + 2 eps`. Summing orders `0..4`:
`||phi||_{C^4} <= C_4 eps M^4` (`M >= 11 >= 1`). QED.

For `k = 1`: `D phi = F_lambda + F_j J_lambda`, and `|F_j| <= 3.2 M eps`, so `|D phi| <=
C M eps`: the exponent is `1 = k`. This is the leaf's `C^1` bound, as it should be.

## 6. Consequences for the leaves that use it

- **The exponent.** `q = 4`. In `r3-k2-graph-exp-threshold-arithmetic`, the net exponent is
  `(b0 - a) - q (3a/2) = b0 - (1 + 3q/2) a` (`.totum.py`: `e_*`). With `q = 4` this is
  `b0 - 7 a` (`d_the_net_exponent_at_the_new_q_is_b0_minus_7a`). So the C^4 claim holds for
  `a < b0 / 7`. With `a = b0 / (B + J + 11)` this is `B + J + 11 > 7`, true for `B, J >= 0`
  (`d_N_equals_B_plus_J_plus_11_exceeds_seven_with_no_condition_on_J`). The old condition
  was `B + J > 38`; the demand "J >= large" in H6, for this reason, is gone. (`B`, `J` as in
  that leaf; **joined by reading**, the cutoff `a = b0/(B+J+11)` is quoted from it and was not
  rechecked.)
- **The order.** In the polynomial regime of the leaf, section 5: `J0^(4) = 4 c + b s + 1`,
  not `32 c + b s + 1`. (`f_*`; the drop is `28 c`.)
- **The proof is for the stated hypotheses only.** Nothing was assumed beyond (A1) to (A4)
  and `|r_j| >= 10`. The relative-hypothesis form (`|e2| <= 1/(12 M)` and the like) is not
  touched.

## 7. Is q = 4 sharp? (open, partly answered)

- **q >= 1 for every `k`**, so `q = 0` is false: `omega0 = M j`, `e2 = eps sin(2 pi lambda)`
  gives `phi = M e2(lambda, r/M) = M eps sin(2 pi lambda)`. Then `||phi||_{C^4} >= c M eps`
  (float-free: exact formula). So the exponent lies in `[1, 4]` for `k = 4`.
- **q = 4 is not shown to be attained.** The terms that would give `M^4` need `D^n F ~ eps
  M^n` (all `omega0^(i)`, `i<=n`, of size `M`, so `r_j ~ M`) and also `D^|B| J ~ M^(|B|-1)`
  (needs `r_jj ~ M` with `r_j ~ 10`). The two cannot hold at the same point at the same
  time: if `r_j ~ M` then `||D^i J|| <= C M^(-i)` by the same weight count (each `r_j^-1` is
  then `1/M`), and the `d_r` derivatives of `phi` cost `M^(n - k)`; the exponent drops.
  A proof of a smaller `q` would need the weights `r_j^-1 ~ 1/|r_j|` kept as a variable. It
  is not attempted here. The statement proved is the one in section 1.
- **A cheap improvement left on the table:** the hypothesis `|r_j| >= 10` only. If a lower
  bound `|r_j| >= m0` with `m0 ~ M` were available (the real regime: huge twist), the
  `r_j^-1` factors give `||phi||_{C^k} <= C eps M^(1) m0^-(k-1) ...`. Not proved; marked as
  a direction, nothing rests on it.

## 8. What is not shown

- Named sorries (all shown by hand above; `--sorries` lists them): the weight induction
  (section 3), the Faa di Bruno partition formula (textbook, from memory, section 5), the
  `F` bounds (section 4).
- The sharp exponent for `phi` (section 7).
- The constants `C_k` are not computed.
- Faa di Bruno, the Leibniz rule and the inverse function theorem are not looked up.
