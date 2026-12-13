# b4-p-parabolic-c9: the parabolic-manifold import and the two-quantifier classification

Group p-parabolic (node P, node P2, core c3-p2). Kind: source import plus new algebra, a
correction of a heuristic, and a refutation. Residuals covered: `p-parabolic-r94` (parabolic
manifolds: BFM_FIT, PI_C1, CK, GL), `p-parabolic-r95` (escape is Sigma_2, P is Sigma_2 given J6,
no Sigma_1 refinement), `p-parabolic-r96` (the Sigma_1 route via the limit binary, refuted at the
invariance step). Files: this note and
[`b4-p-parabolic-c9-parabolic-manifolds-and-quantifier.chem.py`](b4-p-parabolic-c9-parabolic-manifolds-and-quantifier.chem.py).

**Status: reduced.** The three residuals are pinned to exact statements, and the frozen-manifold
regularity (the `GT` boundary piece of BFM_FIT and the analyticity piece of CK) is now settled at
frozen slow data, removing the two `sorry`s of the previous attempt that carried it:

1. **The frozen manifold is analytic, not parabolic (new, settles an open `sorry`).** The s-time
   normal block of `N` is a *hyperbolic* saddle with rates `-mu/2` and `+mu` (`mu = sqrt(2K)`),
   not a parabolic point. Hence its invariant graph is the stable manifold of an analytic
   hyperbolic fixed point and is **analytic**. In the clean truncation (`mu = 1`, `h^2 = 1`, no
   higher tidal terms) the graph has the exact closed form `Y = sqrt(1 - x^2) - 1`, the algebraic
   branch of `phi^2 + 2 phi + x^2 = 0`, radius exactly 1; its derivative is the graph equation,
   checked exactly. This **converges the formal normal-form series** and therefore **refutes the
   "expected to diverge" heuristic** of `r2-g8-o` section 5 and `b4-o` section 4.2, which cited
   the *parabolic* model `x' = -x^2, y' = y` (eigenvalues 0, 1). It resolves `b4-o`'s `sorry`
   `the_parabolic_normal_form_series_converges` for the object that `b4-o` actually computed, and
   it resolves the boundary `C^1` `GT` at frozen slow data. **P needs only this** group.
2. **The import (r94), remainder.** Existence, `C^1` and the flow saturation of `W^s_loc(N)` are
   proved-conditional on H16 and p2's J5 to J9 (unchanged); PI_C1 is proved-conditional on H16 and
   p2 Sublemma V; the `C^k` (`k >= 3`) of `v*` and GL are open (unchanged). What newly remains
   open is one question: the regularity of the *coupled* manifold, where the slow data drift and
   the phase is infinitely fast.
3. **The classification (r95).** On `X = {E < 0, NOHIT}`, escape is `Sigma_2` and, given the join
   J6, P is `Sigma_2`; O is `Pi_2`. **No `Sigma_1` refinement is obtained**, and the natural
   open-acceptance route is refuted (Theorem B of `r2-g9-t3-parabolic-sigma1-via-limit-binary`,
   conditional on N16, FAM, CONT). A lower bound (that P is *not* `Sigma_1`) is not proved.
4. **The refutation (r96), strengthened.** The proposed `Sigma_1` route through the limit binary
   fails at its invariance step: `{R >= b, R' >= 0}` is **not** forward invariant. The previous
   attempt gave one exact rational rest state; here it is a whole **ray**: for the symmetric
   collinear configuration at rest the outer acceleration is
   `R'' = -(3/2)(1/(R+1/2)^2 + 1/(R-1/2)^2) < 0` for **every** `R > 1/2`, so the state is in
   `{r <= a, R >= b, R' >= 0}` and leaves it immediately. The corrected trap is `C*_b`; the
   remaining estimates (the tidal `R''` bound J1, the section dichotomy N16, the Noetherian
   chain) are open.

`strict_closed = false`: the import rests on H16 and p2's J5 to J9 (hand joins), PI_C1 on H16 and
Sublemma V, the coupled-manifold regularity and the `C^k` of `v*` and GL are open, and the
classification rests on the two-quantifier joins J1 to J4 and J6. Nothing is weakened to make a
step pass.

## Joins by reading, and sources

Read in this worktree (nothing here rests on anything else):

- [`r2-g8-o-parabolic-manifolds-3body`](r2-g8-o-parabolic-manifolds-3body.md) all sections. The
  four obligations, the corrected Theorem M, the field's orders, the divergence heuristic of
  section 5; the source of r94.
- [`b4-o-oscillatory-real-parabolic-manifolds`](b4-o-oscillatory-real-parabolic-manifolds.md) all
  sections. The formal graph recursion (lemmas 4 to 7), the field in two time gauges, the CK and
  GL reductions. The heuristic corrected here is `b4-o` section 4.2 and 6.
- [`r2-g9-t3-escape-two-quantifier`](r2-g9-t3-escape-two-quantifier.md) all sections. The `Sigma_2`
  classification and its five joins; the source of r95.
- [`r2-g9-t3-parabolic-sigma1-via-limit-binary`](r2-g9-t3-parabolic-sigma1-via-limit-binary.md)
  all sections. The invariance refutation (section 2) and Theorems A to E; the source of r96.
- [`p2-equality-is-stable-manifold`](p2-equality-is-stable-manifold.md) sections 1 to 3, 5, 6, 8.
  Theorems A, B, C1, Sublemma V, Proposition E.
- [`b4-p-parabolic-c6-sigma-real-analytic`](b4-p-parabolic-c6-sigma-real-analytic.md) section 5
  (read). Its reduced (frozen slow data, `theta`-independent) stable graph is proved analytic by an
  explicit Banach contraction, and its resonance ratio `c/a = 2` is the same "ratio two" used here;
  the frozen-graph analyticity of section 2 below agrees with it. c6's remaining `sorry` `r75` is
  the same coupled-manifold question carried here by `the_coupled_manifold_regularity`.
- [`note 16`](../notes/16-b-radial-graph.md) (H16), sections 1, 2, 6, 9.
- [`CORE-c3-p2`](CORE-c3-p2.md) sections 1 to 4.

Quoted, not read (named only; nothing rests on them): Baldoma-Fontich-Martin I/II, Baldoma-Haro,
McGehee 1973, Guardia-Martin-Paradela-Seara, Chazy, Alekseev, Marchal-Saari, Robinson-Saari,
Fenichel, Herman, Pila-Wilkie.

Hand joins no program checks them:

- **J-SM.** The general frozen graph is analytic. The frozen field is analytic in `(x, Y)` near
  `(0, 0)` (Legendre expansion in `x^2`), its linearisation is hyperbolic, so the analytic stable
  manifold theorem for a hyperbolic fixed point gives an analytic invariant graph. The clean case
  is proved exactly here (section 2). Standard; the clean case is self-contained.
- **J-BFM.** Existence of `W^s_loc(N)` as a set, its `C^1` hypersurface structure and its flow
  saturation: r1 Theorem B and p2 Theorems A, B, C1 and section 3(c). Conditional on H16 and
  p2 J5 to J9. Read.
- **J-PI.** PI_C1: p2 Sublemma V (sections 5.2-5.3) and dominated convergence; the exponent count
  is in b4-o lemma 8, not re-proved here. Conditional on H16 and J5 to J7. Read.
- **J-H16.** Note 16 is a hand proof under review; its section 6 uniform-inner-family clause is the
  open flag (section 1.1 below).
- **J-CONT.** At the rest state all distances are positive, so the field is analytic near it and
  `R''` is continuous; hence `R'(t) = R''(0) t + o(t) < 0` for small `t > 0` (elementary).
- **J-TAYLOR.** `R'(t) = R'(0) + integral_0^t R''(s) ds`; with `R'' < 0` near `0`, `R' < 0` just
  after `0`. Calculus, hand.
- **J-DIFF.** `(1 + phi) phi' + x = 0` is the derivative of `phi^2 + 2 phi + x^2 = 0`. Calculus,
  hand; the program checks the residual vanishes given both.

## 0. The lemma, in three parts

- **Part I (r94).** Import the parabolic-manifold facts for `N`: BFM_FIT, PI_C1, CK, GL, with
  exact interfaces and statuses. New: the frozen graph is analytic.
- **Part II (r95).** Escape is `Sigma_2`; P is `Sigma_2` given J6; no `Sigma_1` refinement.
- **Part III (r96).** The proposed `Sigma_1` route is refuted at the invariance step; the
  remaining estimates are open.

## 1. Part I: the parabolic-manifold import (r94)

### 1.1 The setting, the invariant set, and the H16 interface

Planar three bodies, positive masses, `G = 1`, centre of mass removed, `E < 0`, `L` fixed, a fixed
Jacobi decomposition (pair `ij` inside, body `k` outside). With `x = R^(-1/2)`, `y = R^(1/2) R'`,
the t-time field is (r2-g8-o section 2, checked in b4-o):

    x' = -x^4 y / 2,   y' = x^3 (y^2/2 - K + h^2 x^2 + ...),
    (s, A, h)' = O(x^6),   e' = O(x^4),   theta' = nu(eps) + O(x^6).

Every first derivative of the `(x, y)` part vanishes at `x = 0`: `N` is normally **degenerate**
(parabolic) in t-time. `N = {x = 0, y = sqrt(2K)}` is a 3-manifold of periodic orbits (phase
circles with state-dependent frequency `nu(eps)`). The dimension count is checked
(`the_parabolic_manifold_dimension_count`): `N` has dimension 3, `W^s_loc` dimension 4 in the
5-dimensional reduced level and 3 in the 4-dimensional section, normal bundle rank 2 (one stable,
one unstable direction), `W^s` codimension 1 in the level. H16 (note 16, a hand proof under
review) supplies the compact inner family, the `R''` sandwich `-2/R^2 <= R'' <= -1/(2R^2)`, the
opening of turn and fast escape, the uniqueness and continuity of `v*`, and a Lipschitz bound. Its
load-bearing clause for the import is the **uniform** compact family (note 16 section 6), whose
own header calls it open; it is the same flag b4-o section 3 raises. Everything in Part I is
conditional on it. No statement in this leaf uses the H subtree (`H`, `H1`-`H7`, `H771`-`H774`).

### 1.2 The four obligations, exact statements and status

| Obligation | Exact statement | Status here | Where the open piece lives |
| --- | --- | --- | --- |
| BFM_FIT: existence, `C^1`, saturation | `W^s_loc(N)` exists, is a `C^1` embedded submanifold with boundary of dimension 4 in the reduced level (3 in the section), and is the flow saturation of `{Delta = 0}` | proved-conditional on H16 + J5-J9 (J-BFM) | r1 Theorem B, p2 Theorems A, B, C1, section 3(c), read |
| BFM_FIT: boundary regularity | the regularity of the invariant graph at `N` | at **frozen slow data: analytic** (section 2, new); coupled: open | `the_coupled_manifold_regularity` |
| PI_C1 | the asymptotic-data map `Pi: W^s_loc(N) -> N` is `C^1`, with `C^1` phase fibres | proved-conditional on H16 + Sublemma V (J-PI) | p2 sections 5.2-5.3, read |
| CK: analyticity | whether `W^s` (equivalently `v*`) is analytic at `N` | at frozen slow data: **yes** (section 2, new); coupled: open | `the_coupled_manifold_regularity` |
| CK: `C^k`, `k >= 3` | whether `v*` is `C^k` for `k >= 3` at positive `x` | open (named sorry) | `v_star_is_c_three_on_the_section`; read-out stops at `C^2` |
| GL | the global stable set equals the saturation of the local one | open (named sorry) | `a_returning_crossing_can_later_escape_parabolically` |

**What P actually needs.** P (and P2) uses only: (i) the graph `{Delta = 0} = W^s_loc(N)` on the
section (p2 Theorem B), (ii) its `C^1` hypersurface structure (p2 Theorem C1), and (iii) its
saturation as the image of `[0, infinity) x ({Delta = 0} ∩ level)` under the flow (p2 section
3(c)). All three are in the first row, proved-conditional on H16 and J5 to J9. P does **not** use
the coupled-manifold regularity, the `C^k` of `v*`, or GL. So the import that P needs is
proved-conditional.

## 2. The new part: the frozen graph is analytic (r94's GT and CK)

This section settles what the previous attempt left open for the object `b4-o` computed.

**The s-time field.** In the s-time gauge `dt = x^{-3} ds` (that is `ds = x^3 dt = dt/R^{3/2}`,
p2 section 3) the normal block is (b4-o lemma 3):

    dx/ds = -(x/2) (mu + Y),   dY/ds = mu Y + Y^2/2 + F(x),

with `Y = y - sqrt(2K)`, `mu = sqrt(2K) > 0`, and `F` analytic with `F = O(x^2)`
(`F(x) = h^2 x^2 + c x^4 + ...`, the Legendre expansion in `x^2`). The unstable rate is exactly
twice the stable magnitude (`in_s_time_the_normal_block_is_a_saddle_of_ratio_two`).

**Theorem A (hyperbolic, not parabolic).** The linearisation of this field at `(0, 0)` is
`diag(-mu/2, +mu)`. Both eigenvalues are nonzero and of opposite sign, so the fixed point is
**hyperbolic** (`the_s_time_linearisation_is_a_hyperbolic_saddle`). This is the whole point: the
model `x' = -x^2, y' = y` cited by `r2-g8-o` section 5 has eigenvalues 0 and 1 and is parabolic;
the s-time normal block is not.

**Theorem B (frozen graph is analytic).** There is `x_c > 0` and a real-analytic `phi` on
`|x| < x_c`, `phi(0) = phi'(0) = 0`, whose graph `Y = phi(x)` is invariant and is the stable
manifold of the frozen normal block. Proof. The frozen field is analytic in `(x, Y)` near the
origin (the Legendre series converges for `|x|` small). Its fixed point is hyperbolic (Theorem A).
The analytic stable manifold theorem for a hyperbolic fixed point -- the graph transform is a
sup-norm contraction on graphs over a fixed interval, the contraction rate being the stable
multiplier `e^{-mu s} < 1` -- gives an analytic invariant graph through the origin, tangent to the
stable eigendirection `Y = 0`. QED (J-SM).

**The clean case, exactly.** Take `mu = 1`, `F(x) = x^2` (so `K = 1/2`, `h = 1`, no higher tidal
terms). Then the invariant graph is the algebraic branch

    phi(x) = sqrt(1 - x^2) - 1,   the branch phi(0) = 0 of   phi^2 + 2 phi + x^2 = 0.

Indeed, differentiating the curve gives `(1 + phi) phi' + x = 0`, so the graph residual is

    x(1 + phi) phi' + 2 phi + phi^2 + 2 x^2 = x[(1 + phi) phi' + x] = 0,

which the program checks exactly (`the_frozen_clean_graph_has_closed_form`); the field values on
the graph are `dx/ds = -(x/2) sqrt(1 - x^2)` and `dY/ds = x^2/2 = phi'(x) dx/ds`, so the graph is
invariant. It is analytic on `|x| < 1` with radius exactly 1 (a square-root branch point at
`x = ±1`).

**Corollary (the formal series converges).** The Taylor coefficients `b_m` of `phi` obey the
recursion `(2m+2) mu b_m + sum_{p+q=m} (2p+1) b_p b_q + forcing = 0`, the same recursion `b4-o`
reads off its `P` (`the_frozen_series_recursion_reproduces_the_leading_coefficients`; `b_1 = a2`,
`b_2 = a4`). In the clean case they are exactly the binomial coefficients of the closed form,
`b_m = C(1/2, m) (-1)^m` for `m = 1..8`
(`the_frozen_clean_series_coefficients_are_the_closed_form_coefficients`: `-1/2, -1/8, -1/16,
-5/128, ...`). Since the graph equation determines the formal solution uniquely and the analytic
branch solves it, the formal series **converges** to `phi`.

**What this corrects.** `r2-g8-o` section 5 and `b4-o` section 4.2/6 wrote that the formal series
"is expected to diverge" and concluded "not analytic at `N` in general", reasoning from the model
`x' = -x^2, y' = y`. That model is parabolic; the s-time normal block is hyperbolic. The formal
series converges, `b4-o`'s `sorry` `the_parabolic_normal_form_series_converges` is settled for the
series it wrote (answer: yes), and the boundary `C^1` `GT` is settled at frozen slow data (indeed
analytic). The same frozen-graph analyticity is reached independently, and more elementarily, in
the sibling leaf [`b4-p-parabolic-c6`](b4-p-parabolic-c6-sigma-real-analytic.md) section 5, by an
explicit Banach contraction on the reduced `theta`-time field (its resonance ratio `c/a = 2` is the
same ratio two used here); the two agree, and c6's `r75` is the same coupled question that
`the_coupled_manifold_regularity` carries below. This is one place the round moves an import
obligation, jointly with `b4-p-parabolic-c6`.

**What is still open (the coupled manifold).** `W^s_loc(N)` is **not** the frozen graph, because
the slow data move: in s-time `e` drifts at `O(x)` and `(s, A, h)` at `O(x^3)`, while the normal
rates are `O(1)`, and the binary phase `theta` is infinitely fast (`dtheta/ds = nu x^{-3} + ...`).
The full, tangential regularity of the coupled manifold is a Fenichel-type question: the normal
rates dominate the tangential ones near `x = 0`, so Fenichel gives `C^1` (conditional), but
analyticity in the slow directions is not implied and is open. This is the single named `sorry`
`the_coupled_manifold_regularity`, covering both the `GT` boundary `C^1` of the full manifold and
the CK analyticity of the full manifold. The `C^k` (`k >= 3`) of `v*` is separately open
(`v_star_is_c_three_on_the_section`; the read-out method stops at `C^2`, b4-o lemma 9).

## 3. Part II: escape is Sigma_2 (r95)

### 3.1 The exact formula

Fix a start `x` in `X` (`E < 0`, no hit for `t >= 0`), centre-of-mass frame, `G = 1`, rational
masses. Let `M = m1 + m2 + m3`, `P = m1 m2 + m1 m3 + m2 m3`. For a pair `{i,j}` with third body
`k`: `m = m_i + m_j`, `mu = m_i m_j/m`, `nu = m m_k/M`, `rho = x_i - x_j`, `r = |rho|`, `c` the
pair barycentre, `Rvec = x_k - c`, `R = |Rvec|`. Take a rational `e` with `0 < e <= |E|`, put
`a = P/e`, let `h2 >= max_pairs 2(|L|^2 + 2 mu a P)/nu^2` be rational, and put `b = 4a + 10 h2/M`.
Then (r2-g9-t3, Theorem, section 1):

    size(x, t) -> infinity   iff   there is a pair {i,j} and a time T >= 0 such that for all
    real t >= T:  r_ij(t) <= a  and  R(t) >= b.

The "if" direction holds for every rational `a > 0`; the "only if" needs `a = P/e`. The pair is
unique, and "for all real `t >= T`" can be "for all rational `t >= T`". The program checks the
constant algebra (`the_escape_constants_fit`): `b = 4a + 10 h2/M > a`, and `48/125 - 1/4 = 67/500`
with `10 * 67 >= 500`, so `R >= 10 h2/M` absorbs the centrifugal term into `R'' <= -M/(4R^2)`.

### 3.2 The five joins of r95

The equivalence rests on five hand joins, each a textbook step with a hand proof in the source
(`r2-g9-t3-escape-two-quantifier`, sections 3 to 7). The equivalence itself is the source's
theorem, adopted here as a read join (J-EQ) and not re-proved; this leaf re-checks only the
constant algebra and the quantifier shape.

- **J1.** Jacobi form of the outer equation: `R''vec = -(M/m)(m_i u_i + m_j u_j)` and
  `R'' = Rhat . R''vec + l^2/R^3`, `l = |Rvec x Rvec'|`.
- **J2.** `E` and `L` are conserved and split as `K = K_pair + K_R`,
  `L = mu rho x rho' + nu Rvec x Rvec'`.
- **J3a.** A finite disjoint closed cover of a ray has one member.
- **J3b.** A positive concave function on a ray is nondecreasing (so `R'' < 0`, `R > 0` give
  `R' >= 0`).
- **J4.** `r_ij(t)` and `R(t)` are computable reals uniformly in the start, and "real <= rational"
  is `Pi_1`.

### 3.3 Why it is Sigma_2

The matrix `for all rational t >= T: r_ij(t) <= a and R(t) >= b` is `Pi_1`: by J4 each distance is
a computable real, and for a computable real `s`, `s <= a` holds iff `q_n <= a + 2^-n` for all
`n`; likewise `s >= b`. The pair is one of three (finite choice), `T` is rational (a `Sigma_1`
witness), and `a, b` are computed from `E` and `L` with no further search (`E < 0` is decidable
and `E` has rational interval enclosures). An existential over a `Pi_1` matrix is `Sigma_2`. The
program records the block count (`the_escape_is_two_quantifiers_not_three`): "exists (pair, T)"
then "for all `t >= T`", two blocks, not the three-layer "for all `N` exists `T` for all `t`".
The matrix being `Pi_1` is J4 (`the_escape_matrix_is_pi_one`, named sorry), not checked. This is
`Sigma_2` **relative to `X`**.

### 3.4 P is Sigma_2 given J6; O is Pi_2

Within `X`, P `= escape and not (speed to spare)`. By J6 (note 5, Theorem 6 table) speed to spare
is `Sigma_1`, so its complement is `Pi_1` and lies in `Sigma_2`. Hence P is `Sigma_2` given J6
(`speed_to_spare_is_sigma_one`, named sorry). `O = X \ (B ∪ escape)`; `B` is `Sigma_2` and escape
is `Sigma_2`, so `O` is `Pi_2`. This matches note 5's table.

### 3.5 No Sigma_1 refinement

Two things are shown, and one is not.

- **The natural open route is refuted.** A rule whose accepting set is open and whose conclusion
  is "`R >= b` for all `t >= T`" accepts no point of the speed-zero escape `Z_b` (Theorem B of the
  source; `open_acceptance_misses_p`, named sorry, needs N16, FAM, CONT, NOHIT).
- **The invariance route is refuted unconditionally** (Part III below).
- **Not shown: that P is not `Sigma_1`.** No lower bound is proved. Whether some other exact
  `Sigma_1` description exists (an invariant algebraic variety, L5') is open. So the honest
  statement is: escape is `Sigma_2`, P is `Sigma_2` given J6, and no `Sigma_1` refinement is
  obtained; the two natural `Sigma_1` routes are refuted.

## 4. Part III: the Sigma_1-via-limit-binary route, refuted at the invariance step (r96)

### 4.1 The proposed route

The route tries to certify a zero-speed escape by a finite check: exhibit a time `T` and a region
`{r <= a, R >= b, R' >= 0}` at `T`, and invoke **forward invariance** of `{R >= b, R' >= 0}` to
conclude `R >= b` for all later time, hence `R -> infinity` with `R' -> 0`. The load-bearing step
is the invariance claim.

### 4.2 The invariance step is false: an exact ray

**Claim as posed.** "`{R >= b, R' >= 0}` is forward invariant."

**False.** Take masses `1, 1, 1`, `G = 1`, positions `(-1/2, 0)`, `(1/2, 0)`, `(R, 0)`, all
velocities zero. The pair barycentre is `(0, 0)`, `Rvec = (R, 0)`, so `R' = 0` and `r = 1`. The
forces give

    x1'' = (1 + 1/(R+1/2)^2, 0),   x2'' = (-1 + 1/(R-1/2)^2, 0),
    x3'' = -(1/(R+1/2)^2 + 1/(R-1/2)^2, 0),

so `c'' = (x1'' + x2'')/2` and `Rvec'' = x3'' - c'' = -(3/2)(1/(R+1/2)^2 + 1/(R-1/2)^2) e_x`. This
identity is checked symbolically (`the_rest_state_outer_acceleration_identity`), and it is
**strictly negative for every `R > 1/2`**, so the failure is a whole ray, not one point. At the
rational state `R = 9/2`, with `a = 1`, `b = 4`, one has `r = 1 <= a`, `R = 9/2 >= b`, `R' = 0`,
`E = -(1 + 1/5 + 1/4) = -29/20 < 0`, and `Rvec'' = -(3/2)(1/25 + 1/16) = -123/800 < 0`
(`the_concrete_rational_rest_state_is_inside_the_claimed_set`). This exact value comes from the
forces directly, so the refutation does **not** rest on the tidal bound J1. (Translating all
positions by `(-3/2, 0)` puts the centre of mass at the origin; pair distances, `R`, `R'`, `R''`
are unchanged.)

**Conclusion.** All distances are positive, so the field is analytic near the state and `R''` is
continuous; `R'(t) = R''(0) t + o(t) < 0` for every small `t > 0` (J-CONT, J-TAYLOR). Hence the
solution leaves `{R' >= 0}` immediately. The set is not forward invariant
(`the_forward_invariance_claim_is_false`).

### 4.3 The corrected trap and the split (needs N16)

The maximal forward-invariant subset of `{R >= b}` inside `G_b = {r <= a, R >= b}` is
`C*_b = { x in G_b : R(Phi_t x) >= b for all t >= 0 }`. It is closed and forward invariant, but an
intersection over all future times, so no finite inequality system names it. On `C*_b` (with J1
and J15) `R' > 0` always and `R -> infinity` (Lemma 1(c) of the source, hand). The fast quantity
`Phi = R'^2 - 4/R` has derivative `2 R' (R'' + 2/R^2)` (checked:
`the_fast_escape_quantity_has_this_derivative`), so it is non-decreasing on an ascent with
`R' > 0`; the corridor `1/R <= 2/R <= 4/R` contains the Kepler parabolic speed
(`the_corridor_holds_the_parabolic_speed`). Hence, under J1, J15 and N16, `C*_b = O_b ∪ Z_b`,
where `O_b` is the positive-limit-speed part (a union of open sets) and `Z_b` is the speed-zero
part, exactly the boundary of `C*_b` in `{R > b}`, a closed (`Pi_1`) set. So "speed zero" is
`Pi_1`, and the `Sigma_1` route cannot be made to work by an open validated enclosure.

### 4.4 The remaining estimates, open

- **R'' bound (J1).** On `r <= a`, `R >= b >= max(4a, 10 h2/M)`: `R'' <= -M/(4R^2)`. The constant
  arithmetic is checked (`the_escape_constants_fit`); the tidal and spin bounds behind it are a
  hand join (`the_radial_bound_from_the_tides`, sorry).
- **Section dichotomy (N16).** The turn / fast-escape / critical dichotomy at every `S >= S0`,
  with the uniform inner-family clause of note 16 section 6 (`the_section_dichotomy`, sorry).
- **Noetherian chain.** For a rational polynomial barrier `L` through a P start, the ascending
  chain `I_k = (L, XL, ..., X^k L)` stops at some `k0` and `X(I_k0) ⊆ I_k0` (Hilbert basis
  theorem; `the_noetherian_chain_of_lie_derivatives_stops`, sorry). Used only for Corollary E.1 of
  the source; the `Sigma_2` classification does not use it.

### 4.5 What this does and does not refute

- **Refuted:** the literal forward-invariance claim `{R >= b, R' >= 0}` (unconditional, exact, on
  the whole ray `R > 1/2`); and the open-acceptance `Sigma_1` route (Theorem B, conditional on
  N16, FAM, CONT).
- **Not refuted:** that P is not `Sigma_1`. The corrected trap `C*_b` is not finitely describable,
  and its speed-zero part is a `Pi_1` boundary, but no proof that no exact `Sigma_1` description
  exists is given. The barrier question is L5' (a rational invariant variety through a P start),
  open, and the subject of [`b4-p-parabolic-b7`](b4-p-parabolic-b7-zq-and-rational-points-reduction.md)
  and [`b4-p-parabolic-b10`](b4-p-parabolic-b10-relativization-and-witness-dimension.md).

## 5. Assembly and verdict

| Residual | What is settled | Status |
| --- | --- | --- |
| `p-parabolic-r94` | the four obligations have exact interfaces and statuses; the frozen graph is analytic (clean case exact, closed form `sqrt(1-x^2)-1`, so the formal series converges -- the divergence heuristic is refuted); the P import needs only existence/`C^1`/saturation on H16 + J5-J9; the coupled-manifold regularity, `C^k` of `v*`, and GL are open | reduced (frozen GT/CK settled) |
| `p-parabolic-r95` | escape is `Sigma_2`; P is `Sigma_2` given J6; O is `Pi_2`; no `Sigma_1` refinement; the open route is refuted | proved-conditional on J1-J4, J6 |
| `p-parabolic-r96` | the invariance step is false on the whole ray `R > 1/2` (exact); the trap is `C*_b`; J1, N16, the Noetherian chain open | refuted (the route) / reduced |

The parent P2 is **not** closed: no rational start of kind P is shown to exist or not to exist.
What moved beyond the previous attempt: the s-time normal block's hyperbolicity is used to settle
the frozen invariant-graph question (the formal series converges; the closed form is exact in the
clean case), correcting the `r2-g8-o`/`b4-o` divergence heuristic; the refutation is strengthened
to a whole ray; and the import for P is pinned to a proved-conditional interface that P can use
without the coupled-manifold question.

## 6. Program and exact run results

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-c9-parabolic-manifolds-and-quantifier.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-c9-parabolic-manifolds-and-quantifier.chem.py
```

The first prints the `@main` line and `not finished (23 theorems; resting 10 on sorry, 9 on
assumptions)`; exit 0. `--sorries` lists exactly nine named steps: `the_coupled_manifold_regularity`,
`v_star_is_c_three_on_the_section`, `a_returning_crossing_can_later_escape_parabolically`,
`the_radial_bound_from_the_tides`, `the_section_dichotomy`,
`the_noetherian_chain_of_lie_derivatives_stops`, `the_escape_matrix_is_pi_one`,
`speed_to_spare_is_sigma_one`, `open_acceptance_misses_p`. The "resting 10" is those nine plus the
assembly theorem that waits on them. The 9 "assumptions" are the `given` hypotheses of the scalar
checks, not gaps. `ruff check` and `ruff format --check` pass. No float run is used; every constant
is exact. The two former sorries `bfm_fit_boundary_graph_transform` and
`the_parabolic_normal_form_series_converges` are replaced by proved theorems for the frozen
normal block; the coupled question is carried by `the_coupled_manifold_regularity`.

## 7. What is not claimed

- No rational start of kind P is constructed or excluded.
- The frozen graph is analytic (proved); the **coupled** `W^s_loc(N)` regularity is open
  (`the_coupled_manifold_regularity`), as are the `C^k` of `v*` and GL.
- H16 is a hand proof under review; its section 6 uniform-inner-family clause is open.
- The classification is `Sigma_2` relative to `X`; no lower bound (P is not `Sigma_1`) is proved.
- The `R''` bound J1, the section dichotomy N16 and the Noetherian chain are open.
- `strict_closed = false`.
