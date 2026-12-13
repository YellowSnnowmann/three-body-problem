# r2-g8-o-validated-flow: soundness of the flow tube and the variational enclosure

Serves `g8-o` (the named sorry `the_flow_tube_and_variational_enclosure_are_sound` of
`o4-derivative-or-sign-test-checkable`, items T1 to T4 and J1). Kind: textbook.
Status: **proved-conditional**. Every step is shown by hand, except five textbook theorems
that are quoted and not read (J1 to J5 below), and the coordinate change J6, which is not written out. Nothing about the size of the boxes is claimed.

## Joins made by reading, and sources

- **Sources read.** `three_bodies/leaves/o4-derivative-or-sign-test-checkable.md` (sections 1 to 3, the
  exact form of T1 to T4) and its `.chem.py` (the sorry). `LEAF_B.md` and `leaves/README.md`.
  chemlean `docs/specs/language.md` and `docs/specs/sorry.md` (the part on `sorry`).
- **Sources not read (quoted from memory of the standard statements, nothing opened).** Moore, *Interval
  Analysis*; Lohner (enclosure of ODE solutions); Makino and Berz (Taylor models); Tucker (validated
  numerics); and any ODE textbook for J1 to J3 (Hartman, or Coddington and Levinson, or Hirsch and Smale).
  **Nothing here rests on a page of any of them.** The five facts used from them are small and
  are named J1 to J5. Any ODE text states J1 to J3.
- **Hand joins (no program checks them).**
  - J1 (`q1_...`). Uniqueness: a solution of `y' = F(y)` on `[0,h]` with values in `U` is the restriction
    of the maximal solution, when `F` is locally Lipschitz.
  - J2 (`q2_...`). If `F` is `C^2` the flow is `C^1` in `(t, x)` on its open domain, and
    `D_x Phi_t(x)` solves `Y' = DF(Phi_t x) Y`, `Y(0) = I`.
  - J3 (`q3_...`). The implicit function theorem.
  - J4 (`q4_...`). Moore's inclusion theorem for the interval evaluation of `F`, `DF` and the Lie
    derivatives. Section 7 shows the one non-obvious case (the power `s^(-k/2)`) and the rest is
    induction on the expression. Shown here for order 1 and for `DF`. Not written out for higher Lie derivatives.
  - J5 (`q5_...`). Soundness of Taylor-model arithmetic (a better range bound for the polynomial
    part). Needed only if one wants Taylor models and not plain interval evaluation of the Taylor
    coefficients. Not needed for the statement as proved here.
  - J6. The identification of `o4` coordinates (positions and momenta) with `(r, v)`: a rational
    linear change by the masses. Soundness is invariant under an invertible linear change of
    coordinates when boxes are mapped to boxes of the new coordinates. A box maps to a larger box.
    Not written out.
- **The program.** `r2-g8-o-validated-flow.chem.py` runs the check of sections 3 to 6 on one real
  instance, in exact fractions. It is a test that the check is well formed and can pass. It is not part of the
  proof. It does not show that its own `field` and `jacobian` are correct. A one-off float finite-difference
  run (not a proof, evidence only) found the true `DP` of that instance inside the printed box.
- A float run is a guess and not a proof. The only floats in this leaf are in that one remark.

## 1. The statement, with what was wrong in it

The task as given says: if boxes `W_k` and a-priori boxes `W_k'` satisfy `W_k + [0,h] f(W_k') in W_k'`
and `Phi_h(W_k) in W_{k+1}`, then the flow stays in `W_k'`; likewise the variational matrix; likewise the
event-time correction. This is **true**, with these changes.

1. **`W_k'` must be convex and inside the domain.** A box is convex. It must also lie in
   `U = {all three gaps > 0}`, where `f` is analytic. Section 7 shows that interval evaluation of `f`
   on `W_k'` succeeds only then, so the check itself forces it.
2. **The Lipschitz bound is not an input.** On a compact convex set inside `U` a `C^1` field is
   Lipschitz, with `L = max |Df|` (mean value inequality). Soundness uses only that it exists.
   The number `L` matters for how fast the boxes shrink, which is another leaf (`a7`, `s2`).
3. **The inclusion `Phi_h(W_k) in W_{k+1}` is not a separate hypothesis.** The Taylor formula with the
   Lagrange remainder over the a-priori box proves it (Proposition 1). Order 1 is the Picard step.
4. **The inclusion needs no strictness.** The usual textbook argument is a first-exit argument and
   wants the box to contain a neighbourhood. The proof here uses a fixed point, and a closed
   inclusion is enough.
5. **The variational statement is about the whole time interval of a step.** `D_x Phi_t` is enclosed for
   *every* `t` in `[t_k, t_{k+1}]` by one box `Y_k'`, not only at nodes. This is what T4 needs for all `t`
   in the hitting-time interval.
6. **Existence of the hit and the event-time derivative need two more hypotheses.** The sign
   of `s` must change strictly across the window, and `ds . f` must keep a strict sign on all
   a-priori boxes of the window (strict transversality). A first-hit claim also needs `s < 0`
   before the window (E0 below).
7. **The box `B_in` of o4 is a box in the ambient space.** A box "in the section" is a thin ambient
   box. `D P` is the derivative of the ambient map restricted to the tangent space of the section.
   Restriction commutes with the derivative, so the enclosure is for the restriction too.

Nothing is false, so nothing is weakened. The corrected statement is Theorem S in section 6.

## 2. Setting

`U` is open in `R^N`. `F : U -> R^N` is analytic (so `C^m` for every `m` needed). For the planar
problem `N = 12`, the state is `(r_1, r_2, r_3, v_1, v_2, v_3)` and `F = (v, a)` with
`a_i = sum_{j != i} G m_j (r_j - r_i) / |r_ij|^3`, `U = {r_i != r_j}`. Rational masses and `G`.
All that follows holds for any analytic `F`. Only section 7 uses the form of the three-body field.

`Phi_t(x)` is the maximal solution of `y' = F(y)`, `y(0) = x`. A *box* is a product of closed bounded
intervals, so it is compact and convex. For a set `S`, `F(S)` is the range.
`F_1 = F`, `F_{j+1} = DF_j . F` are the Lie derivatives, and `F_0 = id`. Along a solution `y`,
`y^(j)(t) = F_j(y(t))` (induction: `d/dt F_j(y) = DF_j(y) F(y)`).

## 3. Lemma 0: a closed inclusion traps the solution

**Lemma 0.** Let `K` be a compact convex subset of `U`, `W` any subset of `R^N`, `h > 0`, and suppose

    (H1)   W + [0,h] F(K)  is contained in  K.

Let `C` be the closed convex hull of `F(K)`. Then for every `y_0` in `W` the maximal solution `y` of
`y' = F(y)`, `y(0) = y_0`, exists on `[0,h]`, and for every `t` in `[0,h]`:

    y(t) in K     and     y(t) in y_0 + t C.

*Proof.* If `W` is empty there is nothing to show. Otherwise `K` and `F(K)` are nonempty, and
taking the time `0` in (H1) gives `W` contained in `K`.

(a) *Key fact.* Let `y_0` be in `W`, `t` in `[0,h]`, `c` in `C`. Then `y_0 + t c` is in `K`. Indeed
`c` is a limit of convex combinations `sum lambda_i v_i` with `v_i` in `F(K)`. For these,
`y_0 + t sum lambda_i v_i = sum lambda_i (y_0 + t v_i)`, and each `y_0 + t v_i` is in `K` by (H1)
(the same `t` for all `i`). `K` is convex, so the combination is in `K`. `K` is closed, so the limit is.

(b) *Means lie in `C`.* Let `z : [0,t] -> K` be continuous and `t > 0`. Then
`m = (1/t) int_0^t F(z(s)) ds` is in `C`. If not, `C` is closed and convex, so a linear form `ell` and a number
`beta` exist with `ell(m) > beta >= ell(c)` for all `c` in `C`. But `ell(m)` is the average of
`ell(F(z(s)))`, each of which is at most `beta`. This is a contradiction.

(c) *Lipschitz.* `F` is `C^1` on `U`, `K` is compact and convex, so `|F(a) - F(b)| <= L |a - b|` on `K`
with `L = max_K |DF|` (mean value inequality along the segment `[a,b]`, which is inside `K`).

(d) *Fixed point.* Let `X` be the set of continuous `z : [0,h] -> K`. Give the space of continuous
functions the norm `||z|| = max_t e^{-2 L' t} |z(t)|` with `L' = L + 1`. It is equivalent to the sup norm. `X` is
closed in it, so complete, and nonempty (the constant `y_0`). Define `(Tz)(t) = y_0 + int_0^t F(z(s)) ds`.
By (b) and (a), `(Tz)(t) = y_0 + t m` is in `K`, and `Tz` is continuous, so `T` maps `X` to `X`.
By (c), `|Tz_1(t) - Tz_2(t)| <= L int_0^t |z_1 - z_2| <= L ||z_1 - z_2|| int_0^t e^{2L's} ds <= (L / 2L') e^{2L't} ||z_1 - z_2||`.
So `T` is a contraction with ratio `L / 2L' < 1`. Banach's theorem gives a fixed point `y` in `X`.

(e) `y = Ty` makes `y` a `C^1` solution on `[0,h]` with `y(0) = y_0`, valued in `K` inside `U`. By J1 the maximal
solution is defined on `[0,h]` and equals `y`. The last claim `y(t) in y_0 + tC` is (b) for `y`. QED.

Note that (H1) is used only through (a). No interior of `K` and no strictness is needed.

## 4. Proposition 1: one validated step, and the endpoint inclusion

**Proposition 1 (Taylor step).** Assume Lemma 0, `F` of class `C^{m-1}` with `m >= 1`, and boxes `E_j` with
`E_j` containing `F_j(W)` for `1 <= j <= m-1`, and `E_m` containing `F_m(K)`. For each `y_0` in `W`

    Phi_h(y_0)_i  in  (y_0)_i + sum_{j=1}^{m-1} (h^j / j!) (E_j)_i + (h^m / m!) (E_m)_i     for each i.

So any box `W^+` containing the right side (the sum of intervals, rounded outward) satisfies
`Phi_h(W) in W^+`.

*Proof.* The solution `y` lies in `K` on `[0,h]` (Lemma 0), and is `C^m`. Take the component `y_i`. Taylor's
formula with the Lagrange remainder gives
`y_i(h) = sum_{j<m} (h^j/j!) y_i^(j)(0) + (h^m/m!) y_i^(m)(theta_i h)` for some `theta_i` in `(0,1)`.
Here `y^(j)(0) = F_j(y_0)`, which lies in `E_j` for `j < m` (as `y_0` is in `W`). And
`y^(m)(theta_i h) = F_m(y(theta_i h))`, which lies in `E_m` (as `y(theta_i h)` is in `K`). The remainder uses
the whole of `K`, which is why the a-priori box is needed. QED.

For `m = 1` this reads `Phi_h(y_0) in y_0 + h E_1`, with `E_1` containing `F(K)`: the Picard step of the task.
The last claim of Lemma 0 gives the same with `C` for `E_1`.

## 5. Proposition 2: the chain (T1 and T2)

Take nodes `0 = t_0 < ... < t_N`, `h_k = t_{k+1} - t_k`, boxes `W_k`, and convex compact `K_k` in `U`
(the a-priori boxes `W_k'`) with, for every `k`:

    (A_k)  W_k + [0, h_k] F(K_k)  contained in  K_k,        (B_k)  Phi_{h_k}(y) in W_{k+1}  for every y in W_k.

(B_k) is supplied by Proposition 1 for chosen Taylor data, or taken as a hypothesis.

**Proposition 2.** For every `x` in `W_0`, `Phi_t(x)` is defined for `t` in `[0, t_N]`, `Phi_{t_k}(x)` is in `W_k`,
and `Phi_t(x)` is in `K_k` for all `t` in `[t_k, t_{k+1}]`.

*Proof.* Induction on `k`. The case `k = 0` is `Phi_0 = id`. If `x_k = Phi_{t_k}(x)` is in `W_k`, Lemma 0 on
`(K_k, W_k, h_k)` applies to `y_0 = x_k`: the solution through `x_k` is defined on `[0, h_k]` and stays in `K_k`.
By the semigroup property `Phi_{t_k + s}(x) = Phi_s(x_k)`. At `s = h_k` it is in `W_{k+1}` by (B_k). QED.

**Clearance (T2).** `K_k` is in `U`, so every gap is positive on it. If an interval lower bound of
`|r_ij|^2` over `K_k` is above `d^2`, then `|r_ij(Phi_t x)| > d` for all `t` in `[0, t_N]`,
all `x` in `W_0`, all pairs. This is a direct reading of Proposition 2.

## 6. The variational equation, the event and DP (T3, T4)

### 6.1 Variational boxes

`F` is `C^2` on `U`. The augmented field `F~(y, Y) = (F(y), DF(y) Y)` on `U x R^{N x N}` is `C^1`, and analytic when
`F` is. Take boxes `Y_k` (matrix boxes, the a-priori boxes) and `M_k`, and `K~_k = K_k x Y_k`
(compact, convex, inside the domain). Assume for every `k`:

    (A~_k)  (W_k x M_k) + [0, h_k] F~(K~_k)  contained in  K~_k,
    (B~_k)  the time `h_k` map of the F~ flow takes W_k x M_k into W_{k+1} x M_{k+1},   M_0 = {I}.

A checkable form of the range `F~(K~_k)` is the box `(F^box(K_k), J^box(K_k) . Y_k)`, where `J^box` is an
interval matrix containing `DF(K_k)` entry by entry and `.` is the interval matrix product. The range is
inside it, so (A~) follows from the check on this box. Proposition 1 applied to `F~` gives (B~) with
Taylor data of `F~`. Order 1 is `M_{k+1} = M_k + h_k J^box Y_k`.

**Proposition 3.** For every `x` in `W_0` and `t` in `[t_k, t_{k+1}]`: `D_x Phi_t(x)` is in `Y_k`,
and `D_x Phi_{t_k}(x)` is in `M_k`.

*Proof.* Induction. `M_0 = {I} = D_x Phi_0`. Suppose `x_k = Phi_{t_k}(x)` is in `W_k` (Proposition 2) and
`A_k = D_x Phi_{t_k}(x)` is in `M_k`. For `s` in `[0, h_k]` put `Y(s) = D_x Phi_s(x_k) . A_k`. By J2, `Y' = DF(Phi_s x_k) Y`,
`Y(0) = A_k`. So `(Phi_s(x_k), Y(s))` solves `F~` from `(x_k, A_k)`, which is in `W_k x M_k`. By Lemma 0 for `F~`
it stays in `K~_k`, so `Y(s)` is in `Y_k`. The chain rule on `Phi_{t_k + s} = Phi_s o Phi_{t_k}` gives
`D_x Phi_{t_k + s}(x) = Y(s)`. At `s = h_k`, (B~_k) gives `Y(h_k)` in `M_{k+1}`. QED.

J2 needs `F` of class `C^2` at least. The three-body field is analytic on `U`.

### 6.2 The event

Let `s : U -> R` be `C^1` (for o4 a polynomial: a radius or a coordinate). Fix a window of whole steps
`p < q`, so `T = [t_p, t_q]`. Hypotheses:

- (E1) `hi s(W_p) < 0 < lo s(W_q)`, by an interval enclosure of `s` on the boxes `W_p`, `W_q`.
- (E2) a closed interval `D` with `ds . F(K_k)` contained in `D` for all `p <= k < q`, and `lo D > 0`.
  (The case of a negative `D` is the same with `s` replaced by `-s`, and then (E1) reads the other way.)
- (E0, only for a first hit) `hi s(K_k) < 0` for `k < p`. Then `s(Phi_t x) < 0` before `t_p`, so the root
  below is the first zero.

**Proposition 4.** For every `x` in `W_0`:

1. There is exactly one `tau(x)` in `T` with `s(Phi_tau(x)(x)) = 0`, and it lies in `(t_p, t_q)`.
2. For every node `t_c` in `T`: `tau(x)` is in `t_c - s(W_c) / D`. This is the interval Newton window.
   It cuts `T` to `T_new = T intersect (t_c - s(W_c)/D)`.
3. `tau` is `C^1` near `x` as the local branch of the root, `D tau = - ds . D_x Phi_tau / (ds . F)` at `Phi_tau(x)`, and
   `P(x') = Phi_{tau(x')}(x')` has

       D P(x) = ( I - F ds / (ds . F) ) . D_x Phi_{tau(x)}(x),

   with `F` and `ds` at `P(x)`.
4. If `Phi_t(x)` is in `K_k` and `D_x Phi_t(x)` is in `Y_k` on `[t_k,t_{k+1}]`, then `DP(x)` is inside
   `( I - F^box ds^box / D ) . Y^hull`, with `F^box` a box containing `F(K_k)`, `ds^box` a box containing `ds(K_k)`,
   and `Y^hull` the hull of the `Y_k` of the steps meeting `T_new`. The `F^box` and `ds^box` are the hulls over
   those steps. Products and the quotient are interval operations.

*Proof.* Put `g_x(t) = s(Phi_t(x))`, `C^1` in `t` (and in `(t,x)` by J2).

(1) `g_x(t_p)` is in `s(W_p)`, so it is negative, and `g_x(t_q) > 0` by (E1) and Proposition 2. For `t` in `T`,
`g_x'(t) = ds . F(Phi_t x)` and `Phi_t(x)` is in some `K_k` with `p <= k < q`, so `g_x'(t)` is in `D > 0`.
So `g_x` is strictly increasing on `T`. By the intermediate value theorem there is a root, and strict
monotonicity makes it unique. It is interior since `g_x(t_p), g_x(t_q) != 0`.

(2) `0 = g_x(tau) = g_x(t_c) + g_x'(theta)(tau - t_c)` for some `theta` between `t_c` and `tau`, both in `T`. So
`g_x'(theta)` is in `D`, `g_x(t_c)` is in `s(W_c)`, and `tau - t_c = - g_x(t_c) / g_x'(theta)` is in `- s(W_c) / D`
(interval division by `D > 0`).

(3) `G(t, x') = s(Phi_t(x'))` is `C^1` near `(tau(x), x)` and `partial_t G = ds . F(Phi_tau x) != 0` there. By J3
there is a `C^1` function `tau~` near `x` with `G(tau~(x'), x') = 0` and `tau~(x) = tau(x)`. Since `tau(x)` is
interior to `T`, and the root in `T` is unique for `x'` in `W_0`, `tau~` and `tau` agree on `W_0` near `x`.
(The flow is defined on an open set containing `W_0`, so `D tau` and `DP` are ambient derivatives even
at a boundary point `x` of the box `W_0`.) Differentiating
`G(tau~(x'), x') = 0` gives `D tau~ = - ds . D_x Phi_tau / (ds . F)`. Then `DP = F(P) D tau + D_x Phi_tau`
(chain rule, `d/dt Phi_t = F(Phi_t)`), which is the formula.

(4) `tau(x)` is in `T_new` and in some step `k`. At `t = tau`, `Phi_t(x)` is in `K_k` and `D_x Phi_t(x)` in `Y_k`
(Proposition 3). The point `P(x) = Phi_tau(x)` is in `K_k`, so `F(P)` is in `F^box` and `ds(P)` in `ds^box`.
`ds . F(P)` is in `D`. Every entry of `I - F ds/(ds . F)` is `delta_ij - F_i (ds)_j / (ds . F)`, so each lies in
the interval entry computed from the boxes. Interval matrix multiplication is inclusion monotone.
QED.

**On the section.** `P` maps `W_0` to `{s = 0}` by construction, so `ds . DP = 0` exactly. The true row `ds(P) . DP` is 0, so any sound box for it contains 0. The program's check of this
is weak: row `SECTION_INDEX` of its matrix is `(1 - F_i/speed)` times a unit vector, and an interval `1 - speed/speed`
contains 0 by arithmetic alone. It is a smoke test, not a test of the section property. The wrapping of the interval product
(each entry used separately, `F_i` repeated) makes boxes wider than needed. That costs width, not soundness.

**Theorem S (the corrected statement).** Let `F` be analytic on open `U` with convex compact `K_k` in `U`,
the hypotheses (A_k), (B_k) of section 5, (A~_k), (B~_k) of 6.1, and (E1), (E2) of 6.2. Then for all `x` in `W_0`:
(i) the flow stays in `W_k` at nodes and in `K_k` between them; (ii) `D_x Phi_t(x)` is in `Y_k` for all `t` of step `k`;
(iii) the section is crossed once in `T`, transversally, at a time in the Newton window; (iv) `DP(x)` is in the box of
Proposition 4(4). The hypotheses are exactly the finite checks of T1 to T4 of o4. J1, J2, J3 are used. J4 is needed to make the
checks computable.

## 7. The checks can be done with rational interval arithmetic (J4, partly)

An interval evaluation of a polynomial in `r, v` is sound by induction on the expression, since sum,
difference, product and `sq` return intervals containing the values (Moore). What is not polynomial in the
field are the powers `s^(-k/2)` with `s = |r_ij|^2` and `k = 3` (in `F`) and `k = 3, 5` (in `DF`). Higher Lie derivatives bring
`k = 7, 9, ...` and polynomial factors: the family is closed under differentiation since
`d/dt s^(-k/2) = -(k/2) s^(-k/2 - 1) ds/dt` and `ds/dt = 2 d . d'` is polynomial.

**Rational enclosure of `s^(-k/2)`.** Let `k = 2m + 1` and `s` in `[a, b]` with `a > 0`. The map is decreasing, so
the range is `[b^(-k/2), a^(-k/2)]`. With rationals `rd(a) <= sqrt(a)` and `ru(b) >= sqrt(b)` (integer square
roots, scaled), the interval `[ 1/(b^m ru(b)), 1/(a^m rd(a)) ]` contains the range: `1/(b^m ru(b)) <= 1/(b^m sqrt b)`
and `1/(a^m rd(a)) >= 1/(a^m sqrt a)`. `rd(a) > 0` once the scale is fine enough, so there is no division by zero.
If `lo |r_ij|^2 = a > 0` fails, the evaluation is refused. That is how `K_k` in `U` is certified.

**Endpoint rounding.** Rounding every endpoint outward to a multiple of `2^-80` only widens an interval, so every
inclusion above survives.

What is not written out: the induction for the general Lie derivatives; the passage to Taylor models (J5);
and a proof that a given program computes these formulas (J6 and the remark in the sources list).

## 8. What the program shows

`uv run chemlean r2-g8-o-validated-flow.chem.py` passes with 12 theorems, 5 of them resting on `sorry`
(J1 to J5). The 7 others are exact checks on one instance. Planar field, masses `1,1,1`, `G = 1`,
start `r = (0,0), (2,0), (0,2)`, `v = 0, (0,1), (1,0)` (a point), step `h = 1/200`, ten Picard steps, hit distance `d = 1/2`,
section `s = x_3 - 119/2500` (the x coordinate of body 3).

- `tube_was_found_and_every_step_inclusion_rechecks`: for each step, (A_k) and (A~_k) hold, with the
  inclusions tested by a function separate from the search.
- `every_gap_stays_above_the_hit_distance_on_every_apriori_box`: T2.
- `the_section_is_crossed_inside_the_last_window_and_strictly_transversally`: (E1) and (E2) on step 10.
- `the_newton_window_is_a_proper_part_of_the_step`: the window is about `[0.04746, 0.04756]` inside `[0.045, 0.05]`
  (fractions printed to five digits by hand).
- `the_dp_box_is_finite_and_kills_the_section_direction`: every entry of the `DP` box has width below 10 (the
  actual largest width is about `0.0094`), and the `ds` row contains 0.
- `a_step_that_is_too_long_is_refused`: the same boxes with `h = 1` fail (A_k). The checker does not accept
  everything.
- `the_root_enclosure_is_outward_on_samples`: spot checks of section 7, with exact squares.

The width of `W_10` is about `1.3e-4` to `1.9e-4` in each coordinate. These numbers are exact fractions that were
printed as floats for this note, so they describe the run and prove nothing beyond it.
The instance is not a passage of any leaf of `LEAF_B`. It shows only that the form of T1 to T4 can be run.
No claim in `LEAF_B` rests on it.

## 9. Verdict

**proved-conditional.** Theorem S is proved by hand in sections 3 to 6 from J1, J2, J3, with the computability of
the checks (J4) shown for order 1 and for `DF`. Taylor models are not needed and J5 is not used by the proof. The
statement as posed is correct. Only seven small changes of form were needed (section 1), and none weakens the claim.

**What this does not give.**

- It does not say a tube *exists* with small width. That is convergence (`a7`, `s2`, Gronwall) and is open there.
- It does not say that the hit time is the first zero without (E0).
- It does not give `d(beta)` or the `Lam` box of o4. That is J2 of o4 and is separate.
- It does not give the clearance of the infinite legs (J5 of o4).
- It does not check the exact rational data of any real passage.

**Smaller statements left (each strictly smaller).**

1. `q1`, `q2`, `q3`: textbook ODE theorems, to be cited from a read source. Candidates: Hartman,
   *Ordinary Differential Equations*, or Hirsch and Smale. Not read, chapters not checked.
2. `q4`: the induction of Moore's theorem for the Lie derivatives of the three-body field of every order used.
   For a fixed order it is a finite computer-algebra check of the coefficient polynomials.
3. `q5`: Taylor-model arithmetic, only if Taylor models and not interval Taylor coefficients are used.
4. J6: the linear change of coordinates between `(r, v)` and the positions and momenta of o4, with its box image.
5. The check that the code in a certificate checker computes the formulas of section 7 (no proof, only the
   spot checks listed in section 8).

Items 1 and 3 are about the literature. Item 2 is routine and finite for each order. Items 4 and 5 are bookkeeping.
Nothing in this list needs a new idea.
