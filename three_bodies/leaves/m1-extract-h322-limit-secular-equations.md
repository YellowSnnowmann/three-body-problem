# m1-extract-h322-limit-secular-equations: mechanical micro-ledger for child h322 under parent H3

Date: 2026-12-14. Read-only extraction. This file writes no proof program and edits no existing
file. It splits the exact remaining claim of child `h322-limit-secular-equations` under parent
**H3** (`H-README.md` row "h322 limit secular equations", listed `proved-conditional`) into
elementary obligations with one proof step each, and names every piece that is not eligible and
why. It claims no strict closure and does not close H3.

## Sources read

- [`h322-limit-secular-equations.md`](h322-limit-secular-equations.md) and
  [`h322-limit-secular-equations.chem.py`](h322-limit-secular-equations.chem.py), the whole child,
  both read.
- [`m1-extract-h3.md`](m1-extract-h3.md), the direct parent ledger: its section (C) rows H3-C1 to
  H3-C9 and its D17 to D25 for this child, read.
- [`H-README.md`](H-README.md) row for `h322` and the H3 note, and [`H-CLOSURE.md`](H-CLOSURE.md)
  row `H3`, read for the blocker framing.
- The child's notes 89, 95, 100, 183, 184 are named and marked read by the child; I did **not**
  open them, and nothing in the eligible ledger rests on them.

No other leaf was opened. The child's program has 13 `@theorem`s and 6 `sorry` (J1, J2, J3, H1, H2,
H3). Its scalar theorems are real algebra; its hand content is compactness, ODE rotation, and
Gronwall.

## The exact remaining claim

Fix masses with `delta != 0`, so `w = 5*delta/4 != 0`. With `k`, `m` unit, `c = k.m`,
`A.m = 0`, and

    F(c) = (1 - 5*c**2)/4,   G(c) = (11 - 15*c**2)/4,
    W = k x [ F(c)*A + (5/2)*(k.A)*(k - c*m) ],

the child's Theorem, under bounds `0 < alpha_- <= |A| <= alpha_+` and joins J1 (circuit laws
(a)-(e)), J2 (a forward window after each central circuit), J3 (`|b| <= C*d*p**2`), states:

1. **Quantitative secular limit.** There is a modulus `iota(ep)` such that at every central
   circuit `|c| + |k x A| <= ep` once `d <= iota(ep)` and then `p <= p(d)`.
2. **Limit equations.** On every window of fixed secular length, `m` and `A` are constant up to
   `O(p)`, `c` up to `O(p**2)`, `k` follows `k' = c*k x m` up to `O(p)`, and the scaled `b`
   equation reduces to `W = 0` in the sense `sup |W| <= C*sqrt(sup|z| + p)`.
3. **`c = O(p)`.** There is `M`, independent of `d`, with `|c| <= M*p` at every central circuit,
   for `d` small and `p <= p(d)`.

The three supporting lemmas are Lemma A (a small `z` forces a small `W`), Lemma B (a small `W`
forces `|c| + |k x A|` small, by contradiction with the three branches `|c| = 1`, `c = 0`,
`0 < |c| < 1`), and Lemma C (a divergence contradiction giving `|c| <= M*p`). Section 7's
`delta != 0` correction is part of the claim; the sharpness remark `c = sigma*p + O(p**2)` is not.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication over real scalars (or finite
vectors written componentwise) whose antecedents are explicit, and whose one step is finite
algebra, order, substitution, or quotient/remainder. No cited source, no read-only join, no
external analysis, no numerical evidence, no `A06`, no `A15`, no wave-integral composition. A
desired conclusion is never placed among the hypotheses. The scalar consequences of the circuit
laws (an increment bound, a unit norm, orthogonality) enter only as explicit antecedents of a
different implication; the laws themselves are dropped.

## Notation

`c`, `F`, `G`, `l2`, `x`, `y`, `a1`, `a2`, `P`, `Q`, `a_e`, `a_g` are real; `k = (x,y,c)`,
`m = e3`, `A = (a1,a2,0)`, `W = (W0,W1,W2)`; `l2 = x**2 + y**2 = 1 - c**2`; `F = (1-5c**2)/4`,
`G = (11-15c**2)/4`; `P = x*a1 + y*a2`, `Q = x*a2 - y*a1`; `k x A` is the cross product;
`abs_c = |c|`, `abs_kxA = |k x A|`. The
Lemma A variables are `zeta = max|z_j|`, `Delta` the node spacing, `T` the window length,
`mu = sup|W|`, `L` a Lipschitz constant, `e1 = eps_1`; `S_W = sum_j Delta_j*W_j`,
`S_r = sum_j Delta_j*r_j`. For Lemma C, `s2 > 0` with `s2**2 = 2` names `sqrt(2)`, and
`X = min_{+-}|k_J -+ k_0|`. Products use `*`, powers `**`.

## Eligible ledger (H322-01 to H322-59, with H322-46 omitted, dependency order)

### (A) Setup: masses, `F`, `G`, the frame

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-01 | `delta != 0`, `w = 5*delta/4` | `w != 0` | product of two nonzero numbers is nonzero |
| H322-02 | `0 < alpha_- <= absA <= alpha_+`, `A` is the vector of the claim | `absA > 0`, `A != 0` | order: `alpha_- > 0` and `absA >= alpha_-` |
| H322-03 | `F = (1-5*c**2)/4`, `G = (11-15*c**2)/4` | `G = F + (5/2)*(1-c**2)` | expand both right sides |
| H322-04 | `c**2 < 1` | `1 - c**2 > 0` | subtract `c**2` from `1`, order |
| H322-05 | `c**2 < 1`, `F, G` as in H322-03 | `G - F = (5/2)*(1-c**2) > 0` | expand the difference and use H322-04 |
| H322-06 | `G - F > 0` | not (`F = 0` and `G = 0`) | if both were zero the difference would be `0`, not `> 0` |
| H322-07 | `F = (1-5*c**2)/4`, `F = 0` | `c**2 = 1/5` | multiply by `4` and solve the linear equation |
| H322-08 | `G = (11-15*c**2)/4`, `c**2 = 1/5` | `G = 2` | substitute `c**2 = 1/5` |
| H322-09 | `G = (11-15*c**2)/4`, `G = 0` | `c**2 = 11/15` | multiply by `4` and solve the linear equation |
| H322-10 | `F = (1-5*c**2)/4`, `c**2 = 11/15` | `F = -2/3` | substitute `c**2 = 11/15` |
| H322-11 | `c = 0`, `F = (1-5*c**2)/4`, `G = (11-15*c**2)/4` | `F = 1/4`, `G = 11/4` | substitute `c = 0` |
| H322-12 | `abs(k) = 1`, `k = (x,y,c)`, `l2 = x**2+y**2` | `l2 = 1 - c**2`, `l2 >= 0` | expand `abs(k)**2 = x**2+y**2+c**2 = 1` |
| H322-13 | `c**2 < 1`, `l2 = 1 - c**2` | `l2 > 0` | order from H322-04 |
| H322-14 | `k = (x,y,c)`, `m = e3`, `c = k.m`, `c = 0` | `k = (x,y,0)` | substitute the third component `k.m` |

### (B) Residual in the frame of `m`, and its components

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-15 | `m = e3`, `A = (a1,a2,0)`, `k = (x,y,c)`, `l2 = x**2+y**2 = 1-c**2`, `F = (1-5*c**2)/4`, `P = x*a1+y*a2`, `Q = x*a2-y*a1`, `G = F+(5/2)*l2`, `W = k x (F*A+(5/2)*(k.A)*(k-c*m))` | `l2*W0 = c*(-F*Q*x - G*P*y)`, `l2*W1 = c*(-F*Q*y + G*P*x)`, `l2*W2 = l2*F*Q` | expand the cross product in the `m` frame and collect `P,Q` (child theorem `residual_in_the_frame_of_m`) |
| H322-16 | `l2*W2 = l2*F*Q`, `l2 > 0`, `W2 = 0` | `F*Q = 0` | substitute `W2 = 0`, divide by `l2 > 0` |
| H322-17 | `l2*W0 = c*(-F*Q*x - G*P*y)`, `l2*W1 = c*(-F*Q*y + G*P*x)`, `W0 = 0`, `W1 = 0`, `F*Q = 0`, `l2 > 0` | `c*G*P*y = 0`, `c*G*P*x = 0` | substitute `F*Q = 0`, divide by `l2 > 0` |
| H322-18 | `c != 0`, `x**2+y**2 > 0`, `c*G*P*y = 0`, `c*G*P*x = 0` | `G*P = 0` | `x != 0` or `y != 0`; divide by `c` and that coordinate |
| H322-19 | `Q = l*a_g`, `l > 0`, `F*Q = 0` | `F*a_g = 0` | divide by `l > 0` |
| H322-20 | `P = l*a_e`, `l > 0`, `G*P = 0` | `G*a_e = 0` | divide by `l > 0` |

### (C) Lemma B, branch `abs(c) = 1` (pole)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-21 | `abs(k) = abs(m) = 1`, `k.m = c`, `c**2 = 1` | `k = c*m` | expand `abs(k-c*m)**2 = 1-2*c**2+c**2 = 0` |
| H322-22 | `abs(c) = 1`, `k = c*m`, `F = -1`, `W = k x (F*A)` | `W = -c*(m x A)` | substitute `k = c*m`, `F = -1`, pull out the scalar |
| H322-23 | `A.m = 0`, `abs(m) = 1`, `W = -c*(m x A)`, `c**2 = 1` | `abs(W)**2 = abs(A)**2` | `abs(m x A)**2 = abs(m)**2*abs(A)**2-(m.A)**2` |
| H322-24 | `W = 0` | `abs(W)**2 = 0` | square both sides |
| H322-25 | `abs(W)**2 = 0`, `abs(W)**2 = abs(A)**2`, `absA >= alpha_-`, `alpha_- > 0` | contradiction | `abs(A)**2 >= alpha_-**2 > 0`, but it equals `0` |

### (D) Lemma B, branch `c = 0`

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-26 | `c = 0`, `k = (x,y,0)`, `A = (a1,a2,0)`, `W = k x (A/4+(5/2)*(k.A)*k)` | `W = (1/4)*(k x A)` | `k x k = 0`, expand (child theorem `zero_c_leaves_only_k_cross_A`) |
| H322-27 | `W = (1/4)*(k x A)`, `W = 0` | `k x A = 0` | multiply by `4` |

### (E) Lemma B, branch `0 < abs(c) < 1`: the multipliers cannot both vanish

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-28 | `F != 0`, `F*a_g = 0` | `a_g = 0` | divide by `F != 0` |
| H322-29 | `G = 2`, `G*a_e = 0` | `a_e = 0` | divide by `G = 2 != 0` |
| H322-30 | `c**2 = 1/5`, `G = (11-15*c**2)/4` | `G = 2 > 0` | substitute `c**2 = 1/5` and note `2 > 0` |

### (F) Lemma A: summing the `z` increments over a window

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-31 | `w != 0`, for every `j` in a finite block `z_{j+1}-z_j = Delta_j*(w*W_j+r_j)`, `z1 = z_{j1}`, `z2 = z_{j2}`, `S_W = sum_j Delta_j*W_j`, `S_r = sum_j Delta_j*r_j` | `z2 - z1 = w*S_W + S_r` | sum the finite block and collect the two sums |
| H322-32 | `z2-z1 = w*S_W+S_r`, `w != 0` | `S_W = (z2-z1-S_r)/w` | subtract `S_r`, divide by `w != 0` |
| H322-33 | `abs(z_j) <= zeta` for every `j`, `abs(r_j) <= C*(abs(z_j)+p)`, `Delta_j >= 0`, `sum_j Delta_j <= T`, `C >= 0`, `p >= 0` | `abs(S_r) <= C*(zeta+p)*T` | bound `abs(r_j)`, multiply by `Delta_j`, sum, use `sum Delta_j <= T` |
| H322-34 | `abs(z2-z1) <= 2*zeta`, `abs(S_r) <= C*(zeta+p)*T`, `w != 0`, `e1 = (2*zeta+C*(zeta+p)*T)/abs(w)` | `abs(S_W) <= e1` | triangle inequality on H322-32, divide by `abs(w) > 0` |
| H322-35 | `mu > 0`, `L > 0`, `Delta > 0`, `e1 > 0`, `mu > 4*L*Delta`, `lam = mu/(2*L)`, `mu*(lam-Delta)/2 <= e1` | `lam-Delta >= lam/2`, `mu**2 <= 8*L*e1` | `lam = mu/(2L)`, subtract and rearrange (child theorem `sum_over_a_window_beats_a_lipschitz_residual`) |
| H322-36 | `L > 0`, `T > 0`, `Delta > 0`, `Delta <= T/2`, `mu >= 2*L*T`, `mu*(T-Delta)/2 <= e1` | `e1 >= L*T**2/2` | `T-Delta >= T/2`, substitute `mu >= 2LT` (child `a_long_subwindow_is_ruled_out`) |
| H322-37 | `mu <= 4*L*Delta`, `L > 0`, `Delta >= 0`, `r >= 0` | `mu <= max(4*L*Delta, r)` | first branch of a finite maximum |
| H322-38 | `r > 0`, `mu0 > 0`, `r**2 <= mu0**2` | `r <= mu0` | `(mu0-r)*(mu0+r) = mu0**2-r**2 >= 0`, `mu0+r > 0` |
| H322-39 | `4*L*Delta <= mu0`, `r <= mu0` | `max(4*L*Delta, r) <= mu0` | finite maximum is at most `mu0` when both arguments are |
| H322-40 | `absW <= max(4*L*Delta, r)`, `max(4*L*Delta, r) <= mu0` | `absW <= mu0` | transitivity of `<=` |
| H322-41 | `r > 0`, `r**2 = 8*L*e1`, `8*L*e1 <= mu0**2` | `r <= mu0` | substitute the square into H322-38 |
| H322-42 | `e1 = C1*(zeta+p)`, `zeta <= C*d`, `C1 > 0`, `d >= 0`, `p >= 0` | `e1 <= C1*(C*d+p)` | substitute `zeta <= C*d` and add `p` |
| H322-43 | `e1 <= C1*(C*d+p)`, `L > 0` | `8*L*e1 <= 8*L*C1*(C*d+p)` | multiply the nonneg inequality by `8*L > 0` |
| H322-44 | `d > 0`, `p > 0`, `16*L*C1*C*d <= mu0**2`, `16*L*C1*p <= mu0**2` | `8*L*C1*(C*d+p) <= mu0**2` | add the two bounds, divide by `2` |
| H322-45 | `Delta <= mu0/(4*L)`, `L > 0` | `4*L*Delta <= mu0` | multiply by `4*L > 0` |

### (G) Item 1: consumption and near-parallelism

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-47 | `abs_c + abs_kxA <= ep`, `abs_c >= 0`, `abs_kxA >= 0` | `abs_c <= ep`, `abs_kxA <= ep` | each nonnegative term of a sum is at most the sum |
| H322-48 | `abs_kxA <= ep`, `absA >= alpha_-`, `alpha_- > 0`, `u = A/absA` | `abs(k x u) <= ep/alpha_-` | `k x u = (k x A)/absA`, divide by `absA > 0` |

### (H) Item 3, Lemma C: relative changes and the scalar budget

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| H322-49 | `p > 0`, `M > 0`, `C > 0`, `c0 >= M*p` | `2*C*p**2/c0 <= (2*C/M**2)*c0` | `p**2 <= c0**2/M**2`, divide by `c0 > 0` (child `the_relative_change_of_c_is_small`) |
| H322-50 | `abs(cj-c0) <= C*p**2*(S+Delta)`, `S <= 1/abs(c0)`, `Delta <= S` | `abs(cj-c0) <= 2*C*p**2/abs(c0)` | `S+Delta <= 2*S <= 2/abs(c0)`, multiply by `C*p**2` |
| H322-51 | `abs(A_J-A_0) <= C*p*(S+Delta)`, `S <= 1/abs(c0)`, `abs(c0) >= M*p`, `Delta <= S` | `abs(A_J-A_0) <= 2*C/M` | `p*(S+Delta) <= 2*p/abs(c0) <= 2/M` |
| H322-52 | `abs(m_J-m_0) <= C*p`, `abs(c0) >= M*p`, `C > 0` | `abs(m_J-m_0) <= C*abs(c0)/M` | `p <= abs(c0)/M`, multiply by `C > 0` |
| H322-53 | `t >= 0`, `t <= 1`, `t**2+x**2 = 1` | `2-2*t <= 2*x**2` | `2*x**2 = 2*(1-t)*(1+t)` and `1 <= 1+t` (child `unit_vector_near_a_line_is_near_a_signed_unit`) |
| H322-54 | `s2 > 0`, `s2**2 = 2`, `2.83 > 0`, `2.83**2 > 8` | `s2 <= 2.83` | `s2**2 = 2 < 2.83**2`, positive square monotone |
| H322-55 | `ep1 > 0`, `alpha_- > 0`, `ep1/alpha_- <= 1/10`, `s2 <= 2.83`, `s2 > 0` | `s2*ep1/alpha_- <= 0.283` | multiply the nonneg inequalities; `2.83*(1/10) = 0.283` exactly |
| H322-56 | `e <= 1/10`, `2.83 > 0` | `2.83*e <= 0.283` | multiply; `2.83/10 = 0.283` exactly |
| H322-57 | `M > 0`, `M >= 2*(4*C/alpha_-+C4)` | `(4*C/alpha_-+C4)/M <= 1/2` | divide by `M > 0` and use the lower bound |
| H322-58 | `X <= 0.283 + 4*C/(M*alpha_-)`, `(4*C/alpha_-+C4)/M <= 1/2`, `M > 0` | `X + C4/M <= 0.783` | add `C4/M` and bound the two `M`-terms by `1/2` |
| H322-59 | `X + C4/M <= 0.783`, `0.94 - C4/M <= X` | contradiction | add `C4/M`: `0.94 <= X+C4/M <= 0.783` |

Rows H322-15, H322-26, H322-35, H322-36, H322-49 and H322-53 are the child's own checked
theorems in the same form. Every other row is a bridge the child leaves in prose: the field
divisions, the branch values of `F` and `G`, the finite-sum telescoping, the max/square
consumption, and the exact decimal arithmetic. H322-54 to H322-58 use only exact decimal rational
arithmetic (`2.83**2 = 8.0089 > 8`, `2.83/10 = 0.283`) with `s2**2 = 2` named.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| `delta != 0`, `w != 0`; `A` nonzero | H322-01, H322-02 | complete sign algebra |
| `F`, `G`, `G-F>0`, `F` and `G` not both zero | H322-03 to H322-06, H322-12, H322-13 | complete |
| `F = 0` gives `G = 2`; `G = 0` gives `F = -2/3` | H322-07, H322-30, H322-09, H322-10 | complete |
| Lemma B, `abs(c) = 1`: `W = -c(m x A)`, `abs(W) = abs(A) > 0`, contradiction | H322-21 to H322-25 | complete algebraic branch |
| Lemma B, `c = 0`: `W = (1/4)(k x A)`, so `W = 0` gives `k x A = 0` | H322-26, H322-27, H322-11, H322-14 | complete algebraic branch |
| Lemma B, `0 < abs(c) < 1`: frame identity, `F*Q = 0`, `G*P = 0` | H322-15 to H322-20 | complete algebraic branch |
| `0 < abs(c) < 1`: which multiplier vanishes forces a component | H322-28 to H322-30 | complete algebraic half of Step H2 |
| Lemma A: telescoping, `abs(S_W) <= e1` | H322-31 to H322-34 | complete finite-sum chain |
| Lemma A: `zeta <= C*d` gives `e1 <= C1*(C*d+p)` and the squared smallness | H322-42 to H322-45 | complete |
| Lemma A: the two cases `lam = mu/(2L)`, `lam = T`, and the `mu <= 4L*Delta` branch | H322-35 to H322-37 | complete scalar arithmetic |
| Lemma A: `sup abs(W) <= mu0` from the two branches | H322-38 to H322-41 | complete given the maximum branch |
| Lemma A: Lipschitz constant `L` of `W` in `tau` | none | `D-LIP`, external analysis |
| Lemma A: a sub-window of length `lam` containing `j*` | none | `D-SUBWIN`, order/discretisation |
| Lemma B: the limit `W_n -> W_inf`, `c_n -> c`, Riemann sums, `Arzela-Ascoli` | none | `D-H1`, external analysis |
| Lemma B: `a_g = 0` on an interval forces `a_e = 0` and `A = 0` (rotation) | none | `D-H2`, hand ODE analysis |
| Lemma B: the limit contradicts `abs(c0)+abs(k0 x A0) >= ep` | none | `D-LIMIT`, uniform-convergence analysis |
| Item 1: the composition `absW <= mu0` gives `abs_c + abs_kxA <= ep` | none | `D-MODULUS`, the implication is Lemma B, proved by the dropped limit |
| Item 1: split of `abs_c + abs_kxA <= ep` | H322-47 | complete |
| Item 1: `k` near the line of `A`, `abs(k x u) <= ep/alpha_-` | H322-48 | complete |
| Item 1: existence of `mu0(ep)` (the modulus `iota`) | none | `D-MODULUS`, compactness |
| Item 1: choice of `d` and `p` from `mu0` at a fixed circuit | H322-44, H322-45 | finite selection, complete |
| Item 1: uniformity over the starting circuit | none | `D-UNIFORM`, read-only join J2 |
| Item 2: `m`, `A` constant up to `O(p)`, `c` up to `O(p**2)`, `k' = c k x m` up to `O(p)` | none | `D-J1`, read-only join |
| Item 2: `sup abs(W) <= C*sqrt(sup abs(z)+p)` | H322-31 to H322-45 | squared form covered; the sqrt is a naming convention |
| Item 2: `A.m = 0`, `abs(k) = abs(m) = 1` | none | `D-ORTH`, structural antecedents |
| Item 3: relative change of `c` | H322-49, H322-50 | complete |
| Item 3: `abs(A_J-A_0) <= 2C/M`, `abs(m_J-m_0) <= C*abs(c0)/M` | H322-51, H322-52 | complete |
| Item 3: chord of one radian `>= 0.94`, antipodal `>= 1.7` | none | `D-CHORD`, `A15` trigonometry + decimals |
| Item 3: `ktilde` is the rotation by one radian | none | `D-ROT`, ODE/dynamics |
| Item 3: `X <= s2*ep1/alpha_- + 4C/(M*alpha_-)` | H322-53 to H322-55; norm join | scalar part complete, `D-NORM` for the triangle join |
| Item 3: budget `2.83*e <= 0.283`, `(4C/alpha_-+C4)/M <= 1/2`, sum `<= 0.783` | H322-56 to H322-58 | complete exact decimal algebra |
| Item 3: final contradiction `0.94 <= 0.783` | H322-59 | complete given the dropped lower bound |
| Item 3: Gronwall `abs(k_J-ktilde) <= C4/M` | none | `D-H3`, external analysis |
| Item 3: `M` independent of `d` and the quantifier order | H322-57 | `M` is built from `C, C4, alpha_-`; the `d`-independence is in `D-MODULUS` |
| Sharpness remark `c = sigma*p + O(p**2)`, `c` not `o(p)` | none | `D-ASYMP`, asymptotic remark outside the claim |

Every clause of the child's Theorem, Lemma A, Lemma B and Lemma C is either an eligible row or a
named dropped piece. No clause is unaccounted for. The eligible rows do **not** by themselves
prove item 1, item 2 or item 3: the modulus, the circuit laws, the limit, the rotation, the chord
and Gronwall remain outside.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-J1 | J1: the circuit laws (a)-(e) with constants uniform over the wide band (`abs(Dk-c k x m) <= C p`, `abs(Dc) <= C p**2`, `abs(DA) <= C p`, `abs(Dm) <= C p`, `Dz = w W+r` with `abs(r) <= C(abs(z)+p)`, unit norms and mass bounds) | read-only join from notes 95 (5)-(6), 100 (3)-(5), 183 sec 2. Item 2's constancy and rotation clauses are literally these laws, so they are not re-derived here. Individual scalar consequences enter only as explicit antecedents of H322-31 and H322-50 to H322-52 |
| D-J2 | J2: every central circuit has a forward window `T + 1/(M p)` in the wide band and safe prefix | read-only join from note 184 sec 1 and the `t`-drift of note 183 (1). Needed for the uniformity of item 1 and the long window of item 3 |
| D-J3 | J3: `abs(b) <= C d p**2`, so `sup abs(z) <= C d` | read-only join; note 89 (3) is quoted, not rechecked |
| D-H1 | Lemma B's `Arzela-Ascoli` step: linear interpolation of `k_j,c_j,A_j,m_j` into Lipschitz functions, a uniformly convergent subsequence, constants for the limit slopes, and the Riemann-sum limit `k_inf' = c_inf k_inf x m_inf` | external analysis (compactness, uniform convergence, Riemann sums). Named `H1` and a `sorry` in the child |
| D-H2 | Step H2: from `k' = c k x m` the pair `(a_e,a_g)` rotates at speed `c` with constant length, so a component vanishing on an interval forces `A = 0`; the same for the `F = 0` branch | hand ODE/rotation analysis (dynamics, connected interval). Named `H2` and a `sorry`. Only the algebraic branch `F != 0`/`F = 0` survives as H322-28 to H322-30 |
| D-H3 | Step H3: Gronwall comparison of `k_j` with the rotation `ktilde` about `m_0` on a window of length `1/abs(c0)`, giving `abs(k_J-ktilde) <= C4/M` | external analysis (a Gronwall estimate for an ODE flow, and the spacing error). Named `H3` and a `sorry`; chemlean has no Gronwall rule for this flow |
| D-LIP | Lemma A's Lipschitz constant `L` of `W` in `tau`, from `W` being a smooth function on a compact set | external analysis (compactness, differentiability). Consumed only as the explicit name `L` |
| D-SUBWIN | Lemma A's selection of a sub-window of length `lam` inside `[0,T]` containing the node `j*`, and "every sub-window at once" | order/discretisation over an arbitrary finite node set; not a finite algebra step. H322-31 to H322-34 take the sums as given |
| D-LIMIT | passing `W_n -> W_inf` and the inequality `abs(c0)+abs(k0 x A0) >= ep` to the limit, to contradict Lemma B's branches | external analysis (uniform convergence), part of H1. The algebraic contradictions H322-25 and H322-27 are only the pointwise cores |
| D-MODULUS | the existence of `mu0(ep)` and of the modulus `iota(ep)`, stated as "for every `ep` there are `mu0, p0`" and "not explicit (compactness)" | external analysis (a compactness/contradiction modulus). The child marks it non-explicit. Only the finite selection from a given `mu0` is eligible (H322-44, H322-45) |
| D-UNIFORM | the uniformity of item 1 over the starting circuit, "nothing is required of the circuit but J2" | read-only join J2. No scalar row derives it |
| D-CHORD | `2*sin(1/2) in [0.958,0.959]`, the one-radian chord `>= 0.94`, and `4-chord**2 >= 3` (antipodal `>= 1.7`) | `A15` symbolic trigonometry (`sin(1/2)`) plus numerical decimals. The child's `the_chord_of_one_radian` is dropped |
| D-ROT | `ktilde` is the rotation of `k_0` about `m_0` through the angle `abs(c0)*S = 1`, and its horizontal part has length `sqrt(1-c0**2) >= 0.99` | dynamics plus trigonometry: the angle and the `sqrt` lower bound are not finite algebra. The child names `H3`-adjacent prose |
| D-NORM | the unit-vector triangle join `min_{+-} abs(k_J -+ k_0) <= s2*ep1/alpha_- + 4C/(M*alpha_-)` and `abs(u_J-u_0) <= 2*abs(A_J-A_0)/alpha_-` | vector-norm geometry (common-denominator norm inequality and a signed-unit split). Only its scalar consequences are consumed as antecedents of H322-58, H322-59 |
| D-ASYMP | the sharpness remark `c = sigma*p + O(p**2)`, `sigma = 1/(2*rho*sqrt(K)) != 0`, so `c` is not `o(p)`, and the definitional identity `2*rho*rK*sig = 1` (child theorem `c_is_order_p_but_not_smaller`) | an asymptotic remark, not an obligation of the Theorem. The definitional identity is eligible algebra but outside the exact claim, so it is not counted as an obligation |
| D-NVM | the `n` versus `m` remark (`k.n - k.m = O(p)`) and the `1+O(p)` unit difference between notes 95 and 183 | read-only scope remarks, no claim obligation |
| D-ORTH | `A.m = 0` exactly (from `A.h = -N.h = 0`) and `abs(k) = abs(m) = 1` | structural definitions/read joins. They enter H322-21, H322-23 and H322-12 as explicit antecedents, not as conclusions |
| D-FRAME | the identification `P = l*a_e`, `Q = l*a_g` in the rotating frame `m = e3` | a naming convention for coordinates. Only the algebraic consequences H322-19 and H322-20 are kept |
| D-SOURCE | notes 89, 95, 100, 183, 184, named and marked read by the child | cited hand sources; not opened in this extraction, and nothing in the eligible rows rests on them |
| D-NUM | the decimal constants `0.958`, `0.959`, `0.94` used for the chord and its consequences | numerical surrogates for trigonometric values, hence inadmissible. H322-54 to H322-58 use only exact decimal rational arithmetic (`2.83**2 = 8.0089 > 8`, `2.83/10 = 0.283`) with `s2**2 = 2` named |
| D-FLOAT | no float run | none was made or used |
| D-A06 | `A06` (FTC2 / definite integrals) | ineligible by the round rule; not used anywhere in this child |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used anywhere in this child |
| D-A15 | `A15` (symbolic trigonometry / `pi`) | ineligible by the round rule; used only by D-CHORD (and D-ROT), both dropped |

The child's six `sorry` are exactly D-J1, D-J2, D-J3, D-H1, D-H2 and D-H3; `--sorries` on the child
lists those six names. No eligible row uses any of them.

## What this does and does not do

This is a mechanical decomposition of `h322-limit-secular-equations`, not a proof of it and not a
proof of H3. It isolates 58 eligible algebra, order, substitution and quotient/remainder
obligations: the branch algebra of Lemma B (poles `abs(c) = 1`, `c = 0`, `0 < abs(c) < 1`), the
finite-sum and square/maximum arithmetic of Lemma A, the relative-change and exact-decimal budget
of Lemma C, and the near-parallelism consumption of item 1. Item 2's constancy and rotation
clauses are the dropped circuit laws; item 1's modulus and item 3's lower bound rest on the
dropped compactness, trigonometry and Gronwall steps. No existing file was edited and no chemlean
program was written for this extraction. `--sorries` on `general_theorem.chem.py` is unchanged.
No strict closure is claimed.
