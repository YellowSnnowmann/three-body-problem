# b4-p-parabolic-a4-effective-section-constants

Node P (parabolic), residuals **p-parabolic-r8, r9, r10**: the three
`p1-effective-section` steps **r8** `kepler_flow_variation_bounds`, **r9**
`neighbourhood_segment_in_D_prime`, **r10** `transport_estimate_with_B`, with
their constants **derived** rather than asserted and read off the H16 (note 16)
quadrupole expansion. Program:
[b4-p-parabolic-a4-effective-section-constants.chem.py](b4-p-parabolic-a4-effective-section-constants.chem.py)
(`uv run chemlean`: `not finished (45 theorems; resting 2 on sorry, 40 on
assumptions)`; `--sorries` lists exactly two names).

**Status: proved-conditional.** Two of three are discharged modulo one reading step:

* **r9 is closed up to one reading step, and without the mean value theorem.**
  `neighbourhood_segment_in_D_prime` is a proved theorem, built only from
  machine-checked elementary facts (the reverse-triangle inequality, the Lagrange
  identity) and exact scalar algebra. The one step no program checks — from an
  actual state to the scalars `eps, h` — is J8. It supersedes the r9 half of
  [p1-effective-section](p1-effective-section.md) and
  [b4-a-admission-effective-section](b4-a-admission-effective-section.md), where
  the same step rested on the MVT.
* **r8 and r10 keep one named `sorry` each**, but each is now a single, exact
  general principle, *proved in full by hand below* and *shown to be outside
  chemlean's rules* (§5). The vague "textbook real analysis (J4), not read" of
  the previous attempt is replaced by a derivation and a precise obstruction.

`status=proved` and `strict_closed=true` need every step shown with no `sorry`,
no read join and no open reduction. False here: r8 and r10 are not
machine-checked, H16 is a hand proof under review (J1), no second agent has
checked this file.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks the exact algebra, norm
facts, margins and quadrupole constants; the two named `sorry`s are its only analytic steps.

* **J1.** Notes 15 and 16 (`notes/15-b-excursion.md`, `notes/16-b-radial-graph.md`)
  are hand proofs; I read both in full in this worktree. H16 = note 16. Its
  quadrupole (tidal-tensor) expansion, sections 3 and 4, supplies the constants
  `8`, `40`, `64` of §1. I do not re-derive its vector steps, compactness, or
  the join to actual orbits.
* **J2.** Banach (1938): a symmetric trilinear form attains its norm on the
  diagonal. **Quoted from memory, not read.** Used only to pass
  `||D^3(1/r)|| <= 6/r^4`; the scalar inequality `|15c^3 - 9c| <= 6` is proved
  in the program.
* **J3.** Units `K = G(m1+m2+m3) = 1` by rescaling time; then `G m_k <= 1`, and
  on the section `m = min(R1,R2) >= 1`. By reading.
* **J4.** Elementary calculus, named where used: Picard–Lindelöf (the flow and
  its first two derivatives in the initial data exist and are continuous —
  also a named `sorry` in the sibling `b4-p-parabolic-a6`), the product and chain
  rules, the fundamental theorem of calculus for a `C^1` curve. The two norm
  facts the older leaves also needed — the reverse-triangle inequality and the
  Lagrange identity — are **machine-checked here** (§3.1), so they are no longer
  joins.
* **J5.** The H16 quadrupole expansion of the third-body forcing (note 16
  sections 3 and 4), read and used for the constants `8, 40, 64`.
* **J6.** The compact family is fixed by `(masses, W, sigma, L, H)` with
  `eps0 < 0` at the crossing; `S0` depends on `eps0` (defect 1 of
  `p1-effective-section`).
* **J7.** The downstream use of these bounds (note 16 sections 3 and 4, the cone
  and the graph) is not re-derived; only the three residual inputs are.
* **J8 (r9).** The passage from an actual state to the scalars of §3:
  `eps(z) - eps(y) = (|u(z)|^2 - |u(y)|^2)/2 + kappa(1/r(y) - 1/r(z))`, `h = |q x u|`,
  and `|u(z)| <= |u(y)| + |z - y|`, `|r(z) - r(y)| <= |z - y|` (B1). Exact algebra
  plus this reading step; no program checks the passage from `(q, u)` to `eps, h`.
* **J9.** The `Lip(DPhi)` expression in §2.4 is read from p1-effective-section §3.4;
  only the `M2` correction is this leaf's (§2.5).
* **J10 (r10).** The §4.2 chain-rule decomposition and the §4.3 integration steps
  (`z + D` nondecreasing, so it pulls out of `int_0^t`) are hand steps inside the r10 `sorry`.

Sources, with read status. "read" means read in this worktree, by me.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` §8 (p-parabolic, r1-r106), `CORE-c3-p2.md` | read |
| [p1-effective-section](p1-effective-section.md) and its `.chem.py` | read in full |
| [b4-a-admission-effective-section](b4-a-admission-effective-section.md), [b4-a-admission-later-section-constants](b4-a-admission-later-section-constants.md), [b4-f-foundations-p1-computable-interface](b4-f-foundations-p1-computable-interface.md), [b4-p-parabolic-a6-section-size-lower-bound](b4-p-parabolic-a6-section-size-lower-bound.md) | read |
| note 15, note 16 | read in full |
| chemlean `docs/specs/language.md`, `every-case.md`, `growth.md` | read |
| Banach, symmetric multilinear norms | quoted, **not read** (J2) |
| Guardia–Martín–Paradela–Seara (arxiv 2207.14351), every other paper | **not read**; none is used |
| Picard–Lindelöf, the chain/product rules, the fundamental theorem of calculus | standard; **not read** here (J4) |

No float run is used as proof; every number in the program is exact (the `10^780`
comparison is exact integer arithmetic).

## 0. The lemma

Fix masses, `G`, a pair `(i,j)` with third body `k`, `K = 1`. Let `eps0 < 0` and
`sigma > 0`. Put

```text
kappa = G(m_i+m_j),   n = m_i m_j/(m_i+m_j),   A = G m_i m_j,
f = G m_k(m_i+m_j),   J = max(1, f/n),
W = -n eps0/2,        w0 = W/(2n) = -eps0/4,   h0 = sigma/(2n),
w1 = w0/2,            h1 = h0/2,
r1 = h1^2/(2 kappa),  u1 = sqrt(2 kappa/r1) = 2 kappa/h1,
P1 = 2 pi kappa (2 w1)^(-3/2),   Fm = u1 + kappa/r1^2,
L1 = 1 + 2 kappa/r1^3,           L2 = 6 kappa/r1^4,
Pp = 6 pi kappa (2 w1)^(-5/2),   Ppp = 30 pi kappa (2 w1)^(-7/2),
g2 = Ppp Fm^2 + Pp L1,
M1 = exp(P1 + 4 pi kappa^2/h1^3),   M2 = L2 P1 M1^3,
r_max = kappa/w1,   Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1,
rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm).
```

Let `D = {eps <= -w0, h >= h0}` and `D' = {eps <= -w1, h >= h1}`. Then:

* **(R8) Kepler-flow variation bounds.** On `D'`: `eps >= -kappa^2/(2h1^2)`,
  `r >= r1`, `|u| <= u1`, `P <= P1`, `|F| <= Fm`; for `0 <= t <= P`,
  `||D phi_t|| <= M1` and `||D^2 phi_t|| <= M2`; and with
  `Phi(theta,y) = phi_{theta P(y)}(y)`,
  `|omega'| <= 3/(2 pi h1)`, `|dPhi/dtheta| <= P1 Fm`,
  `||DPhi|| <= M1 + Pp Fm^2`, and the `Lip(DPhi)` of §2.4.
* **(R9) Neighbourhood-segment inclusion.** Any two states `y, y'` of `D` with
  `|y - y'| < rho` have their whole segment in `D'`.
* **(R10) Transport estimate with `B`.** With
  `B0 = max(1, 3/(2 pi h1), P1 Fm, M1 + Pp Fm^2, Lip(DPhi))` and
  `B = max(B0, 2 B0/rho)`, on a common unresolved prefix with `w >= w0/2` and
  `|p'| <= w/4`, `D(t) <= C [3 z(t) + 8 (z(t) + D(t))] / sqrt(S)`, `C = 64 J B^2`;
  if `C/sqrt(S) <= 1/20000` then `D(t) <= z(t)/1000`.

## 1. The H16 quadrupole expansion

Let `Y` be the third body's position relative to the pair barycentre, `q_a` the
offsets of the two pair bodies (`|q_a| <= r/2 <= a/2`), `X_a = Y - q_a`. The
differential acceleration felt by the inner pair is
`T = G m_k (X_1/|X_1|^3 - X_2/|X_2|^3)`. The monopole parts cancel; the first
surviving term is the **quadrupole** (tidal) term, tensor
`D(X/|X|^3) = (I - 3 l l^T)/|X|^3`, `l = X/|X|`, with eigenvalues `-2, 1, 1`
and operator norm `2/|X|^3`. (H16 line 175 writes `3 l l^T - I`, the derivative
of `-X/|X|^3`; same operator norm, no constant changes.) Reading the constants off it:

* each `|X_a| >= m/2`, so `1/|X_a|^2 <= 4/m^2`; with `G m_k <= 1` and two bodies,
  `|T| <= 8/m^2`;
* the derivative norm is `2/|X_a|^3 <= 16/m^3`; each end moves by at most
  `5z/4 + D`, two bodies, so `|Delta T| <= 40(z+D)/m^2`;
* the energy difference picks up the far-potential constant `4(5z/4+D)/m^2`.

The `64` in `C = 64 J B^2` is `5 + 48 <= 64`: the `5` from the energy difference
and the `48 = 8 + 40` from the two force bounds. The program checks
`|3c^2 - 1| <= 2`, `|T| <= 8/m^2`, `|Delta T| <= 40(z+D)/m^2`, and each scalar
combination exactly.

## 2. R8: the Kepler-flow variation bounds

Work on `D' = {eps <= -w1, h >= h1}`.

### 2.1 Geometry (machine-checked)

`eps = |u|^2/2 - kappa/r` and `|u| >= h/r`, so
`eps >= h^2/(2r^2) - kappa/r = (h/r - kappa/h)^2/2 - kappa^2/(2h^2) >= -kappa^2/(2h1^2)`.
The periapse `r_per = p/(1+e)`, `p = h^2/kappa >= h1^2/kappa`, `0 <= e < 1`, so
`r_per > p/2 >= h1^2/(2kappa) = r1`; hence `r >= r1`. Then `|u| <= u1`,
`P <= P1`, `|F| <= Fm`, `r <= r_max`. All in Part A of the program.

### 2.2 First variation: the machine-checked core, then the generalised Gronwall

The Kepler field is `F(q,u) = (u, -kappa q/|q|^3)`, and
`DF = [[0, I], [G, 0]]`, `G = -kappa (I - 3 qhat qhat^T)/r^3`.

**Machine-checked.** `G a = -kappa (a - 3 (q.a) q/|q|^2)/r^3`, so
`|G a|^2 r^6 = kappa^2 (|a|^2 + 3 (q.a)^2/|q|^2) <= 4 kappa^2 |a|^2` by
Cauchy–Schwarz. Hence `||G|| <= 2 kappa/r^3`; and since `r >= r1`,
`||DF|| = max(1, ||G||) <= 1 + 2 kappa/r^3 <= 1 + 2 kappa/r1^3 = L1`. This is
`the_tidal_tensor_operator_norm_is_two_kappa_over_r_cubed`.

**Machine-checked.** For one column `j(t) = (a,b)` of `J = D phi_t`
(`j' = (b, G a)`), the logarithmic rate of `|j|^2` is
`2 a.b + 2 b.(G a) <= (1 + 2 kappa/r^3)|j|^2`, using `|G a| <= 2 kappa |a|/r^3`,
the two Cauchy–Schwarz facts and `2 X Y <= X^2 + Y^2`. This is
`the_pointwise_variation_norm_grows_at_most_by_the_field_norm`.

**The one remaining step: generalised Gronwall.** This is the named `sorry`
`kepler_flow_variation_bounds`. Here it is, proved.

Claim. Let `J: [0,P] -> R^{6x6}` be `C^1` with `J' = DF J`, `J(0) = I`, and
`||DF(t)|| <= L(t) := 1 + 2 kappa/r(t)^3`, `L` continuous and `>= 0`. Then for
`0 <= t <= P`, `||J(t)|| <= exp(int_0^t L) <= M1`.

Proof. Put `phi(t) = ||J(t)||` (operator norm). For `h > 0`,
`|phi(t+h) - phi(t)| = | ||J(t+h)|| - ||J(t)|| | <= ||J(t+h) - J(t)||`, by the
reverse triangle inequality for the operator norm. Since `t |-> J(t)` is `C^1`,
`||J(t+h) - J(t)|| <= int_t^{t+h} ||J'||`, so
`|phi'| <= ||J'|| = ||DF J|| <= ||DF|| ||J|| = L(t) phi(t)` wherever `phi'`
exists (a.e., `phi` being Lipschitz as `J` is `C^1`). Let
`Psi(t) = phi(t) exp(-int_0^t L)`. `Psi` is absolutely continuous and
`Psi' = exp(-int L)(phi' - L phi) <= 0` a.e., so `Psi` is nonincreasing; hence
`phi(t) <= phi(0) exp(int_0^t L) = exp(int_0^t L)` since `J(0) = I` and
`||I|| = 1`. Finally `int_0^t L = t + int_0^t 2 kappa/r^3`. For `0 <= t <= P`,
`t <= P <= P1`, and the polar relation `dt = r^2 dphi/h`, `1/r = (1 + e cos phi)/p`,
gives `int_0^P 2 kappa/r^3 dt = (2 kappa/h)(2 pi/p) = 4 pi kappa^2/h^3 <= 4 pi kappa^2/h1^3`
(the exact rational core `the_polar_revolution_integral_...` and the exponent
inequality `the_gronwall_exponent_is_the_period_plus_the_polar_integral` are
machine-checked). So `||J(t)|| <= exp(P1 + 4 pi kappa^2/h1^3) = M1`. ∎

The proof uses only the reverse triangle inequality for the operator norm, the
`C^1` mean-value form of the integral (J4), the product rule (J4), and the polar
integral (machine-checked).

### 2.3 Second variation

`U' = DF U + D^2F[J,J]`, `U(0) = 0`, with `D^2F[(dq,du),(dq,du)] = (0, kappa D^3(1/r)(dq,dq))`.
For unit `a`, `c = a.qhat`, `D^3(1/r)(a,a,a) = (9c - 15c^3)/r^4` and
`|9c - 15c^3| <= 6` on `[-1,1]` (machine-checked). By J2 the norm of the
symmetric trilinear form is attained on the diagonal, so `||D^2F|| <= 6 kappa/r^4 <= L2`.
Variation of constants, `U(t) = int_0^t Psi(t,s) D^2F(phi_s)[J_s,J_s] ds`, with
`||Psi(t,s)|| <= M1` (the same Gronwall exponent on `[s,t]`) and `||J_s|| <= M1`,
gives `||U(t)|| <= int_0^t M1 L2 M1^2 ds <= L2 P1 M1^3 = M2`.

### 2.4 The section `Phi` and `B`

`Phi(theta,y) = phi_{theta P(y)}(y)`, `dPhi/dtheta = P F`,
`DPhi = D phi_{theta P} + theta F (grad P)^T`. The period derivatives are
`P'(eps) = 6 pi kappa (-2eps)^(-5/2) <= Pp`, `P''(eps) = 30 pi kappa (-2eps)^(-7/2) <= Ppp`;
`|grad eps| <= Fm`, so `|grad P| <= Pp Fm` and
`|Hess P| <= Ppp Fm^2 + Pp L1 = g2`. Therefore `|omega'| <= 3/(2 pi h1)`,
`|dPhi/dtheta| <= P1 Fm`, `||DPhi|| <= M1 + Pp Fm^2`, and, differentiating the
two terms of `DPhi` by the chain rule, `Lip(DPhi) <= M2 + L1 M1 g1 +
L1 (M1 + Fm g1) g1 + Fm g2` with `g1 = Pp Fm` — the expression of
p1-effective-section §3.4 (read; J9), except `M2 = L2 P1 M1^3` here, which only
enlarges it. Finally
`B = max(B0, 2 B0/rho)` is a global Lipschitz constant: for `|y-y'| <= rho` use
`Lip(DPhi) <= B0`; for `|y-y'| >= rho` use `|DPhi(y)-DPhi(y')| <= 2 sup|DPhi| <= 2 B0 <= (2 B0/rho)|y-y'|`.
Both branches are machine-checked.

### 2.5 Two corrections to the earlier statements

These only enlarge `B` and `S0`; nothing is weakened.

1. `M2 = L2 P1 M1^3`, not the earlier `L2 P1 M1^2`: the variation-of-constants
   formula carries the propagator factor `M1` in addition to `||J_s||^2 = M1^2`.
   The old value is too small and is not an upper bound
   (`the_second_variation_bound_carries_three_factors_of_the_first_variation`).
2. `B`'s far-pair entry is `2 B0/rho` with `B0 >= sup|DPhi|`, not the earlier
   `2 sup|Phi|/rho`, which bounds the state `Phi`, not its differential.

An earlier draft listed a third "correction", `||DPhi|| <= M1 + P1 Pp Fm^2`, from a
cross term `theta P F (grad P)^T`. That was wrong: with `s = theta P` the chain rule
gives `DPhi = D phi_{theta P} + theta F (grad P)^T`, **no** factor `P`, so the norm is
`theta |F| |grad P| <= Fm * Pp Fm = Pp Fm^2` — the parent's bound. The extra `P1` was
spurious and, as `P1 < 1` is attainable, could have made `B` too small. Withdrawn.

## 3. R9: the neighbourhood segment in `D'` — scalar theorem, no mean value theorem

The old step: on the `r1/2`-ball, `|grad eps| <= Gm`, `|grad h| <= Gm`, and the
mean value theorem along the segment gives `|eps(z) - eps(y)| <= Gm rho`,
`|h(z) - h(y)| <= Gm rho`; then the margins. The mean value theorem is the
join. **This leaf removes it.** Both differences are bounded by *pure algebra*
from the elementary norm facts, which are themselves machine-checked.

### 3.1 The two elementary norm facts (machine-checked)

* `the_reverse_triangle_bounds_the_norm_change`: for vectors in `R^3`,
  `(|w| - |u|)^2 <= |w - u|^2`, component form. Expanding leaves `|w| |u| >= w.u`,
  which is the Lagrange identity `|w x u|^2 >= 0`. Likewise
  `the_speed_change_is_at_most_the_state_change`:
  `|w| <= |u| + |w - u|`. So the norm is `1`-Lipschitz: **no derivative, no mean
  value theorem.**
* `the_cross_product_norm_is_at_most_the_product`: `|a x b| <= |a| |b|`,
  component form, from `|a|^2 |b|^2 - |a x b|^2 = (a.b)^2 >= 0`, then roots.
  `a_cross_product_with_one_short_factor_is_small`: `|q' x du| <= Qm rho` when
  `|q'| <= Qm` and `|du| <= rho`.

### 3.2 The energy difference, by algebra

Write `a = |u(y)|`, `b = |u(z)|`, `R = r(y)`, `R2 = r(z)`, all scalars, with the
segment facts `a <= u1`, `b <= a + rho` (from B1), `R >= r1`, `R2 >= r1/2`,
`R2 - R <= rho` (from B1). Then

```text
|u(z)|^2/2 - |u(y)|^2/2 = (b^2 - a^2)/2 <= rho (u1 + rho/2),
-kappa/r(z) + kappa/r(y) = kappa (1/R - 1/R2) <= 2 kappa rho/r1^2,
```

the first from `b <= a + rho` and `a <= u1`, the second from
`1/R - 1/R2 = (R2 - R)/ (R R2) <= rho/(r1 * r1/2)`. Adding,

```text
eps(z) - eps(y) <= rho (u1 + rho/2) + 2 kappa rho / r1^2.        (E)
```

Machine-checked in `the_speed_squared_growth_is_bounded`,
`the_reciprocal_difference_is_bounded`, and their assembly
`the_energy_difference_is_bounded_by_the_gradient_constant`.

### 3.3 The spin difference, by algebra

`h = |q x u|`. The exact identity
`q' x u' - q x u = q' x (u' - u) + (q' - q) x u`, the cross-norm bound, and
`|q(z)| <= Qm = r_max + r1/2`, `|u(y)| <= u1`, `|z - y| <= rho` give

```text
|h(z) - h(y)| <= |q'| |u' - u| + |q' - q| |u| <= rho (Qm + u1).      (H)
```

Machine-checked in `the_spin_difference_is_bounded_by_the_gradient_constant`
(taking the two cross terms from `a_cross_product_with_one_short_factor_is_small`).

### 3.4 The margins and the assembly

Let `y in D`, so `eps(y) <= -w0`, `h(y) >= h0`, and let `z` be any point of the
segment, so `|z - y| < rho <= r1/2`. Then `r(z) >= r1/2`, `|u(z)| <= u1 + rho`,
`|q(z)| <= r_max + r1/2`, and (E), (H) hold. Since
`Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1` bounds both difference constants
`u1 + rho/2 + 2 kappa/r1^2` and `Qm + u1`
(`the_two_difference_constants_fit_inside_Gm`), and `rho` is chosen so that
`Gm rho <= min(w0/2, h0/2)`,

```text
eps(z) <= eps(y) + Gm rho <= -w0 + w0/2 = -w1,
h(z)   >= h(y)   - Gm rho >=  h0 - h0/2 =  h1,
```

so the whole segment lies in `D'`. The assembly is the proved theorem
`the_segment_lies_in_D_prime`; the scalar core is
`the_segment_endpoint_stays_in_the_margin`; the positivity of `rho` is
`the_neighbourhood_radius_is_positive`. **This is residual r9, reduced to
machine-checked algebra plus the reading identification J8.**

The old gradient theorems (`the_gradient_of_the_inner_energy_is_bounded_on_the_ball`,
`the_gradient_of_the_spin_is_bounded_on_the_ball`) are kept only for reading; the
proof above does not use them.

## 4. R10: the transport estimate with `B`

### 4.1 The three sub-bounds

Set `m = min(R1,R2)` on the common unresolved prefix. By H16 section 3,
`|Delta Y| <= 5z/4`, `|Delta V| <= 5w/4`, `w0 t <= 2z`, and
`int_0^t ds/m^2 <= 8/sqrt(S)`. Then `|T| <= 8/m^2`, `|Delta T| <= 40(z+D)/m^2`
(§1), and the energy difference per unit `f` gives

```text
|Delta eps| <= 5 J [ (w0+w)/sqrt(S) + (z+D)/m^2 ].
```

Machine-checked in `the_energy_difference_is_bounded_by_five_J`. The constants
`8` and `40` come from the quadrupole tensor.

### 4.2 The difference derivative

Let `U_i(theta,t) = Phi(theta, y_i(t))`. The composition (chain) rule gives
`d/dt U_i = omega_i d/dtheta U_i + DPhi(theta, y_i)(0, T_i)`. Compare along
`theta' = -omega_1`; the frequency difference contributes exactly
`(omega_2 - omega_1) d/dtheta U_2`. Pairing `Delta T` with `DPhi(.,y_2)`, the
four factors `B` are the Lipschitz bound of `DPhi`, its bound, `|omega'|` and
`|dPhi/dtheta|`, so

```text
B^2 |Delta eps| + B d |T_1| + B |Delta T| <= C [(w0+w)/sqrt(S) + (z+D)/m^2],
C = 64 J B^2,
```

using `8 B + 40 B = 48 B <= 48 J B^2` and `5 + 48 <= 64`. The combination is
machine-checked (`the_transport_derivative_is_bounded_by_C`).

### 4.3 The integration and the angle supremum

Both shots start from identical inner data, so `Delta U(.,0) = 0`. This is the
second named `sorry`, `transport_estimate_with_B`. Here it is, proved.

Claim. Let `v(theta,t) in R^6` be `C^1` in `t` with `|d/dt v(theta,t)| <= Q(t)`
for every angle `theta` and every `t in [0,T]`, with `Q >= 0`, and `v(theta,0) = 0`.
Then `sup_theta |v(theta,t)| <= int_0^t Q`.

Proof. Fix `theta`. By the fundamental theorem of calculus for a `C^1` curve,
`v(theta,t) = int_0^t (d/ds) v(theta,s) ds`. The triangle inequality for the
integral gives `|v(theta,t)| <= int_0^t |(d/ds) v(theta,s)| ds <= int_0^t Q(s) ds`,
because the pointwise bound holds for every angle. The right side does not
depend on `theta`, so taking the supremum over `theta` costs no factor:
`sup_theta |v(theta,t)| <= int_0^t Q`. ∎

Applying it pointwise to `v = Delta U` and the §4.2 bound, with `d <= D`,
`w0 t <= 2z`, `int_0^t w ds = z(t) - z(0) <= z(t)` and `int_0^t ds/m^2 <= 8/sqrt(S)`,

```text
D(t) = sup_theta |Delta U(.,t)| <= C int_0^t [(w0+w)/sqrt(S) + (z+D)/m^2] ds
     <= C [ (w0 t + int_0^t w ds)/sqrt(S) + (z+D) int_0^t ds/m^2 ]
     <= C [ 3z + 8(z+D) ] / sqrt(S).
```

The scalar closing step `the_transport_integral_closes` is machine-checked; the
only analytic input is J4 (chain rule, FTC) and J1 (H16's scalar bounds).

### 4.4 The closing scalar

`c = C/sqrt(S)`. From `D <= c(3z + 8(z+D))`, `D(1 - 8c) <= 11 c z`; with
`c <= 1/20000`, `1 - 8c >= 99/100` and `D <= (1100/99) c z <= z/1800 <= z/1000`.
Machine-checked (`the_transport_inequality_closes_for_a_large_section`).

## 5. What chemlean cannot check, precisely — the obstruction

Both remaining `sorry`s are single general principles, not gaps in the mathematics;
each is outside chemlean's rule set, and the two demonstrations are the evidence.

**r8 — the coefficient moves.** chemlean's `gronwall`
(`docs/specs/growth.md`) handles `g' <= K g + c` with `K` and `c` **fixed**:
"Give `K` and `c` as numbers or unknowns without a rate." The necessary
coefficient here is `L(t) = 1 + 2 kappa/r(t)^3`, a function of the moving state.
A minimal program `gronwall(x**2, [(x, v), (q, dq)], grows_by=q, ...)` is refused,
exactly:

```text
error: `grows_by` has to be fixed, for the bound to be e^(K t) and not another function: 'q' has an unknown in it that has a rate
```

and the moving object is a `6x6` matrix, which chemlean has no law for. With the
*constant* substitute `L = 1 + 2 kappa/r1^3`, chemlean can state a different theorem
with exponent `L P1` instead of `P1 + 4 pi kappa^2/h1^3`; the difference is the factor
`8 (kappa/h1)^3/(2 w1)^(3/2)`, so the integrated exponent is out of reach. The rule
that would close r8 is a **comparison rule for a linear ODE system with a coefficient
bounded by a known function of time** (Gronwall with a moving `K`), which the sibling
`b4-p-parabolic-a6` also needs.

**r10 — the norm of a vector-valued budget.** chemlean's `lasts` follows a
scalar formula whose rate is a polynomial in the unknowns. The transport needs
`B(t) = int_0^t Q` and `|v(t)| <= B(t)` where `v` is a `6`-vector; the rate of
`|v|^2 = p.p` is `2 p.p'`, and the step `p.p' <= |p| |p'|` is Cauchy–Schwarz,
which the polynomial search does not close. A minimal program (`exp6`, in the
notes of the run) is refused, exactly:

```text
error: cannot show that '- p1^2 - p2^2 - p3^2 + B^2 >= 0' does not fall:
its change is - 2 p1 r1 - 2 p2 r2 - 2 p3 r3 + 2 B Q
```

The rule that would close r10 is a **scalar-motion rule for a vector whose norm is
compared with an accumulated budget** (an integrated comparison principle), or a
Cauchy–Schwarz rule usable on the moving vector; both hands are on J4, not H16.

## 6. Where `B` is polynomial in the data and where it is exponential

Every entry of the maximum defining `B` is a fixed rational function of `(kappa, w1, h1)`:

```text
1,  3/(2 pi h1),  P1 Fm,  M1 + Pp Fm^2,  the Lip(DPhi) expression with M2 = L2 P1 M1^3,
```

and `B = max(B0, 2 B0/rho)` adds only the rational factor `2/rho`. Thus every
entry except the two containing `M1 = exp(P1 + 4 pi kappa^2/h1^3)` and
`M2 = L2 P1 M1^3` is rational in `(kappa, 1/sqrt(w1), 1/h1)`; `pi` enters as a
positive constant and can be bounded by rationals (`314/100 < pi < 22/7`). So

```text
M1 <= B <= C_alg M1^3,      log B = Theta(kappa^2/h1^3)   as h1 -> 0,
```

`B` is polynomial in the data height **except for the single exponential factor**
`exp(P1 + 4 pi kappa^2/h1^3)` (`B_is_between_the_first_and_third_power_of_the_gronwall_factor`).

Two specializations.

* **Part 2 (the spin floor from `d`).** With `sigma = n sqrt(kappa d)/4`,
  `h1 = sqrt(kappa d)/16`, so `4 pi kappa^2/h1^3 = 16384 pi sqrt(kappa)/d^(3/2)`:
  exponential in `d^(-3/2)` (`the_part_two_spin_floor_gives_the_exponent_16384`).
* **The note 15 family, `K = 1` units.** `kappa' = 2/3`, `h1' = 1/(2 sqrt 6)`,
  exponent `(16 pi/9)(2 sqrt 6)^3 > 656`; then `S0 >= B^4 >= exp(2624) > 2^2624 > 10^780`
  (`the_generic_threshold_is_far_above_the_special_family_threshold`, exact
  integer arithmetic; the rescaling is reading J3). A lower bound for the
  formula, not the true threshold.

`b4-p-parabolic-a6` shows a **polynomial** `B` exists through a regularisation,
so the exponential is an artifact of the crude sub-estimate; it is not removed
here.

## 7. What is resolved, what remains

* **r9 — reduced.** Machine-checked scalar algebra, no MVT, plus the one reading
  identification J8; `neighbourhood_segment_in_D_prime` is a proved scalar theorem.
* **r8, r10 — proved by hand, not machine-checked.** Each is one named general
  principle (§2.2, §4.3), derived in full, with the exact chemlean rule it needs
  (§5). The algebraic cores (operator norm of `G`, the pointwise variation
  inequality, the quadrupole constants, the transport combination and closing
  scalar) are machine-checked.
* **Remaining inputs.** H16 (J1, under review), Banach quoted (J2), the calculus
  base (J4). `strict_closed = false`: r8 and r10 are not machine-checked and no
  second agent has checked this file. Nothing is weakened or dropped; §2.5 only enlarges
  `B` and `S0`.
* **Not attempted.** The exact equality `Rdot = v*` (P2) and a proof of H16 are
  outside this lemma.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-a4-effective-section-constants.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-a4-effective-section-constants.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (45 theorems; resting 2 on sorry, 40 on
  assumptions)`. No false claim, no float.
* `--sorries`: lists exactly `kepler_flow_variation_bounds` (line 962) and
  `transport_estimate_with_B` (line 980); no other step rests on one. The `40`
  "assumptions" are the `given` hypotheses of the exact cores and the
  machine-checked elementary facts.

`ruff format --check` passes; `ruff check` reports only the 23 pre-existing SIM300
Yoda conditions at HEAD, none new. `pytest` and the general-theorem check were not run (no other file changed).
