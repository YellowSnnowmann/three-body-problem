# r3-k3: N185-4, the energy root `e = e0 + p^4 W^3 g`, to all orders

Lemma `r3-k3-twist-N185-4-all-orders` (serves k3-twist, kind new-math).
Checks: [r3-k3-twist-N185-4-all-orders.totum.py](r3-k3-twist-N185-4-all-orders.totum.py)
(16 theorems; 15 pass on their stated assumptions, 1 rests on `sorry`, 4 named sorries).

**Status: proved-conditional (adversarial check: sound with one wording fix in section 6).** The statement holds, after two small corrections (section 7),
given four named inputs. Two are reads of the project's hand notes (U-A, CHART). One is the
textbook implicit function theorem (IFT). The fourth, FLOW, is needed only for the circuit form
and is N185-3 (a). Everything between them is shown here, by hand and by the chem file. Nothing
here is a float run.

This round goes past the previous attempt in four ways.

1. **U-A is now read at its source.** I read note 52 in this pass. U-A is now its sections 1,
   3 and 4 as written, with no inference of mine. The old form claimed smoothness in `p`.
   That was too strong and is not needed (section 5).
2. **The extension of `u` to `W < 0` is no longer a join.** Round 2 (h62) needed a
   Seeley/Whitney extension. Here it is either not needed or given by note 52's complex tube
   (section 5). This also covers small `t < 0`, which h62 left open.
3. **The C^8 bound with no `p` and no `d` is a short induction (section 4).** Only the
   qualitative IFT is left as textbook.
4. **"chart" is cut down to explicit formulas plus one read fact (CHART).** The conic identity
   that turns energy into (3) is checked (section 2).

## Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md), sections 2 and 3, equations (1) to (4).
  **Read** in this pass. Taken as written, not rederived.
* [Note 52](../notes/52-b-averaging.md), sections 1 to 4. **Read** in this pass (the
  previous attempt had not read it). Its hand arguments are not rederived.
* [r2-g6c-h62-angular-root-to-apocentre](r2-g6c-h62-angular-root-to-apocentre.md).
  **Read** in this pass. It is the round 2 proof of the same root at first order. Its J2
  (conic identity) is checked here. Its HU and Seeley join are replaced (section 5).
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md), sections 0 to
  2 and its join list. **Read.** It is used only to place FLOW and to check that nothing is
  circular (section 6).
* Implicit function theorem, Cauchy estimates, Faa di Bruno formula. Textbook. No paper is used.

Joins that no program checks:

* **U-A (read: note 52 s.1, s.3 (2) and (3), s.4; note 185 s.2).** Use the exterior chart of
  note 52 with `t_52 = S/R`, `S = 1/p^2`, `eps = p`, so `t_52 = xi`. Then `U` (the inner-mean part
  of the normal form in note 185 (1)) is analytic on a fixed complex tube round the real
  domain, with `sup |U| <= C p^6`. The tube widths do not depend on `p` (note 52 s.3: one
  loss of 1/2 and `N` losses of `1/(2N)`). `U` is divisible by `xi^3` (note 52 s.4). On a
  smaller tube, `u = U/(p^6 xi^3)` has `|u| <= C` by the maximum principle on a fixed disc
  `|xi| <= r` (note 52 s.4, "extracted from a uniform bound at constant cost"). The tube
  contains a complex disc round `xi = 0`, since note 52 chart 1 "allow[s] t = 0" and uses "fixed
  small complex neighbourhoods". Note 185 s.2 changes the first two steps of note 52 and says
  "all bounds retain xi^3 by section 4 there". I read that and did not redo it.
* **CHART (read: note 185 s.3; h62 J3).** `q0 = p^2 H^2/K` is an analytic function of the slow
  state, and `q0 = 1 + O(p)`. The frame `(f, g, m)` of note 183 is analytic in the slow state
  for `|c| <= 1/2`.
* **IFT (textbook).** A scalar equation `G(x, l) = 0` with `G` in `C^k` and `dG/dx != 0` at a root
  has a local `C^k` solution `x(l)`. Only this qualitative form is used. The bounds are proved in
  section 4.
* **FLOW (N185-3 (a), not proved there either).** The slow state at fixed `psi` is `C^8` in the
  entry data `(j, z)`, with bounds free of `p` and `d`. It is used only in section 6.
* `F` is omitted, as the lemma states. That is the scope of the lemma, not a gap.

## 1. The statement, made precise

Notation as in note 185 s.3. `e = |A|`, `psi` is the true anomaly of `A`, and
`W = 1 + e cos psi = q0 xi`. `Y` is the slow state (`H`, the frame angle `phi`, the spins, the inner
elements other than the action and the longitude). `t = (I - I_inf)/p^2`,
`x = q0 D(t)/(rho K)`, `e0 = sqrt(1 - 2x)`, `W0 = 1 + e0 cos psi`. The point is
`(psi, t, Y)`. Also `0 < p < p0`, `|E + 1/2| <= eta p^2`, `|c| <= 1/2`, and `|t| <= t1`, where `t1`
is fixed and small (section 7, item 2).

**(P) Pointwise form.** There are `p0, t1, C`, free of `p`, `d` and `E`, such that the root of (3)
near `e0` is

    e = e0 + p^4 W^3 g_P(psi, t, Y; p),      W = W0 (1 + p^4 W0^2 h_P),

with `|d^alpha g_P|, |d^alpha h_P| <= C` for every multi-index `alpha` of order `<= 8` in `(psi, t, Y)`.
Here `W` is the true `1 + e cos psi`. There are no derivatives in `p`.

**(C) Circuit form (the task's wording).** On a circuit at fixed `t = d j`, `d` in `(0, d0]`,
`6 d0 <= t1`:

    e(psi) = e0(psi) + p^4 W^3 g(psi, j, z; p).

Here `g(psi, j, z) = g_P(psi, d j, Y(psi; j, z))`, and its derivatives through order 8 in `(j, z)` at
fixed `psi` are bounded free of `p` and `d`.

(P) is what this file proves. (C) is (P) composed with the slow flow (section 6). Nothing in
(P) depends on `d`. `d` enters only through `t = d j`.

## 2. The reduced equation (R)

**Conic identity (checked: `the_conic_identity_gives_the_scaled_outer_energy`).** Work in the
outer plane with frame axes. Take `A = (a1, a2)`, `N = (n1, n2)`, `|N| = 1`, `W = 1 + A.N`. Then
`zeta = sqrt(K/q0) m x (A+N)` has `|zeta|^2 = (K/q0)|A+N|^2`, and

    |zeta|^2/2 - K xi = K (e^2 - 1)/(2 q0).

This is h62's J2, now checked, given the reconstruction formulas of note 185 s.3 (read).

**Energy (checked: `the_energy_identity_with_xi_cubed_extracted_is_the_reduced_equation`).** With `F`
omitted, `E = -1/(2 I^2) + rho B + U` with `B = p^2 K (e^2-1)/(2 q0)`. U-A gives `U = p^6 (W/q0)^3 u`.
Put `v = 2u/(rho K q0^2)`. Then

    Phi(e) := e^2 - e0^2 + p^4 W(e)^3 v(e, psi, t, Y) = 0,       W(e) = 1 + e cos psi.        (R)

The factor `W^3` comes only from `xi^3`. There is no `1/W` anywhere in (R).

**What `v` is a function of.** The phase point is given by explicit formulas:
`A = e (cos phi f + sin phi g)`, `N = cos theta f + sin theta g`, `theta = psi + phi`,
`zeta = sqrt(K/q0) m x (A+N)`, `xi = (1 + e cos psi)/q0`, and `I = I_inf + p^2 t`, with the inner
data in `Y`. These are analytic in `(e, psi, t, Y)` with bounded derivatives free of `p`. This
needs `q0` near 1 and the frame analytic (CHART). So `v` is `u` composed with an analytic map,
divided by `q0^2`.

## 3. Size, and which root

Take the physical `e*` with `1/2 <= e* <= 2` (the phase domain is bounded and `|A|` is near 1).
By (R), `|e*^2 - e0^2| <= M p^4`. With `e*, e0 >= 1/2` this gives `|e* - e0| <= M p^4`
(`the_actual_energy_gap_...`). On such a ball `e1 + e2 >= 1`. If `p^4 L <= 1/2`, with `L` a
Lipschitz constant of `W^3 v` in `e` along the segment between two roots, the two roots are equal
(`the_root_in_a_small_ball_is_unique`). The Lipschitz bound needs `v` along the segment only.
Both roots are physical for `t >= 0` (section 5), and `W` is linear in `e`. So `W >= 0` on the
segment (`w_is_nonnegative_on_the_segment_...`), and `u` is needed only where `xi >= 0`.

## 4. The divided equation, and the `C^8` bound by induction

Write `c = cos psi`, `l = (psi, t, Y)`, `delta = p^4 W0^3 d1` and `S = 1 + p^4 W0^2 c d1`. Then
`W(e0 + delta) = W0 S` exactly (`the_blown_up_variable_gives_w_equal_w0_times_s`). Set

    G(d1, l) := d1 (2 e0 + delta) + S^3 v(e0 + delta, l) = 0.                                  (D)

Multiplying (D) by `p^4 W0^3` gives (R) at `e = e0 + delta`
(`the_divided_equation_implies_the_original_even_at_w0_zero`). This uses no division, so it holds
at `W0 = 0` too.

Constants. Let `V = sup |v|`, `R0 = 9V/4`, and let `M8` be the `C^8` norm of `v` on the real
domain `Lambda'` of section 5. Each is free of `p` and `d`: Cauchy's estimate on the U-A tube
gives `|d^beta u| <= C beta! r^(-|beta|)`, and composing with the analytic chart of section 2
costs a factor fixed by Faa di Bruno. Also `e0 = sqrt(1 - 2x)` with `|x| <= 1/16`, so `sqrt` is
evaluated on `[7/8, 9/8]`. And `D(t) = t (I + I_inf)/(2 I^2 I_inf^2)` with `I = I_inf + p^2 t` is
rational in `t`, with `t`-derivatives bounded free of `p` for `p <= 1`. So `e0` and `W0` have
`C^8` norms bounded free of `p`.

Step 1 (the ball). Take `p0` so small that `p^4 (9/4)^3 R0 <= 1/16`. Here `|W0| <= 9/4`, since
`e0 <= sqrt(9/8) < 9/8`. Then
for `|d1| <= R0` we have `|delta| <= 1/16` and `S` in `[1/2, 3/2]`
(`s_is_between_one_half_and_three_halves...`). Also `2 e0 + delta >= 3/2`. So
`T(d1) = -S^3 v/(2 e0 + delta)` maps the ball into itself
(`the_divided_map_sends_its_ball_into_itself`).

Step 2 (the slope). `dG/dd1 = 2 e0 + 2 delta + 3 S^2 p^4 W0^2 c v + S^3 p^4 W0^3 dv/de`. The last
three terms are `O(p^4)` with constants `R0, V, M8`. For `p0` small each is at most `1/16`, so
`dG/dd1 >= 1` (`the_slope_of_the_divided_equation_is_at_least_one`). Also `dT/dd1` is `O(p^4)`,
so `T` is a contraction with constant `<= 1/2`. Hence (D) has exactly one solution `d1(l)` with
`|d1| <= R0`, continuous in `l` (uniform contraction).

Step 3 (regularity). `G` is `C^8` on `[-R0, R0] x Lambda'` and its slope is not zero. So the IFT
gives a local `C^8` solution at each point. By uniqueness in the ball it is `d1(l)`.

Step 4 (the bound, by induction on `k = |alpha| <= 8`). `G` is a fixed polynomial in `d1`, `p^4`,
`e0`, `W0`, `c` and `v(e0 + delta, l)`. The factors `p^4` are `<= 1` and are never differentiated.
So `||G||_{C^8([-R0, R0] x Lambda')} <= M`, with `M` a function of `R0`, `M8` and the `C^8` norms
of `e0, W0`, all free of `p` and `d`. Differentiate `G(d1(l), l) = 0` by `d^alpha`. By Faa di
Bruno,

    (dG/dd1) d^alpha d1 = R_alpha,

where `R_alpha` is a universal polynomial in the partials `d_{d1}^i d_l^beta G` (with
`i + |beta| <= k`) and in the `d^gamma d1` with `|gamma| < k`. Each monomial of `R_alpha` has
derivatives of `d1` of order less than `k` only, because the one term with `d^alpha d1` is on
the left. By the induction hypothesis `|d^gamma d1| <= C_{|gamma|}(M)`, so `|R_alpha| <= B_k(M)`.
Since `dG/dd1 >= 1`, `|d^alpha d1| <= B_k(M)` (`the_top_derivative_is_the_rest_over_the_slope`,
with `m = 1`). The base case `k = 0` is `|d1| <= R0`. So `||d1||_{C^8} <= C(M)`, free of `p`
and `d`.

Step 5 (the outputs). `e - e0 = delta = p^4 W0^3 d1`. Since `W^3 = W0^3 S^3` and `S` lies in
`[1/2, 3/2]`, we get

    g_P = d1 S^(-3),     h_P = c d1,     e - e0 = p^4 W^3 g_P,     W = W0 (1 + p^4 W0^2 h_P).

`s -> s^(-3)` is smooth on `[1/2, 3/2]`, so `||g_P||_{C^8}` and `||h_P||_{C^8}` are bounded by
`C(M)`. By section 3, the root is the physical `e`. This proves (P), given U-A, CHART and IFT.

## 5. Where `u` is evaluated. No Seeley extension

Round 2 (h62) had to evaluate `u` at `W < 0`, because its contraction ran in `e` with trial
points past `W = 0`. So it needed a `C^k` extension of `u` across `xi = 0`, a Seeley/Whitney
join. It also left `t < 0` open. Both points are settled here.

* **`t >= 0`.** Then `e0 <= 1`, so `W0 = 1 + e0 cos psi >= 0` for every `psi`. Section 4
  evaluates `v` only at `e0 + delta`, where `W = W0 S` with `S >= 1/2`. There `W >= 0`
  (`w_keeps_the_sign_of_w0`). The uniqueness step uses `v` only on a segment with `W >= 0`
  (section 3). So `u` is needed only on the physical side `xi >= 0`, with derivatives up to
  the boundary. Cauchy's estimate gives those from the tube. No extension at all.
* **Small `t < 0` (the "signed neighbourhood" of note 185 s.3).** Then `x` is in `[-1/16, 0]`,
  `e0 >= 1`, and `W0 >= x` (`for_small_negative_t_w0_is_at_least_x`). So `xi = W0 S/q0 >= -2|x|`
  for `p` small, and `|x| = O(|t|)`. Take `t1` so small that `2|x| < r/2`, where `r` is the radius
  of the U-A disc round `xi = 0`. Then every point used lies in the tube, where `u` is analytic.
  Analytic continuation is the extension, with the same Cauchy bounds. The root (P) is then
  defined for all `psi`. It is physical only where `W >= 0`, and there it is the true `e`
  (section 3, with the Lipschitz bound now from the tube). The hyperbolic arc `W < 0` is not on
  any orbit. The function is still smooth across it, and that is what "the slow equations extend
  through `t = 0`" needs.

So the domain `Lambda'` is: `|t| <= t1`, all `psi`, and `Y` in the real slow domain shrunk by a fixed
margin. U-A itself is not claimed smooth in `p`, and nothing here needs that. Note 185 says that
"smooth dependence on `p` of that integer is never needed". The previous form of U-A asked
for `C^8` in `(e, psi, t, z, p)`. That asked more of note 52 than it gives, and (P) does not
use it.

## 6. The circuit form, and why `d` costs nothing

With `F` omitted, `t` is constant on a circuit (note 185 s.3). Let `Y(psi; j, z)` be the slow
state at anomaly `psi`, started from section data `(j, z)`. Then (P) gives (C) with
`g(psi, j, z) = g_P(psi, d j, Y(psi; j, z))`. In `e0(psi)`, `q0` is evaluated at `Y(psi; j, z)`.
At fixed `psi`, the chain rule (Faa di Bruno) bounds the `(j, z)`-derivatives through order 8 by
a polynomial in:

* the `C^8` norm of `g_P` (section 4);
* `d t/d j = d <= d0 <= 1`, with higher `j`-derivatives of `t` zero
  (`the_band_derivative_in_j_...`);
* the `C^8` norm of `(j, z) -> Y(psi; j, z)`. This is FLOW.

None of these grows as `d -> 0`. This is the whole of the `d`-uniformity. The `1/W` pole that
would cost `1/d` is never formed. (R) has `W^3` as a factor, and (D) solves for `d1` without
dividing by `W0`.

**No circularity.** N185-3 (read, its status line and section 6) says it does not use this
leaf's result (P). It takes U-A and CHART from here, and derives the circuit identity
`e - e0 = p^4 W^3 g`, `g = -2u/(rho K q0^2 (e + e0))`, directly from (R), with `e` the actual
root along the flow. So FLOW (N185-3 (a)) does not depend on (P). Order: N185-3 (a), then (C)
here. (P) is independent of both. An earlier draft of this file said N185-3 uses (P) in its step
6. That was a misreading, and it is removed.

## 7. Corrections to the statement

1. **"Equivalent" is one direction.** (P) gives both lines. The `W`-line alone gives
   `(e - e0) cos psi = p^4 W0^3 h` (`h_is_the_correction_over_...`). That says nothing about
   `e - e0` where `cos psi = 0`, so the `W`-form is weaker. Say "implies". The users that need `e`
   itself (h63 Claim A, scaled-secular item 4) must cite the `e`-line.
2. **A range for `t`.** The statement needs `|t| <= t1`, with `t1` fixed and small. One reason
   is that `e0` stays near 1 (`|x| <= 1/16`). The other is that, for `t < 0`, `xi` stays in the
   U-A disc. The band `d <= t <= 6d` with `6 d0 <= t1` is inside this range. For `t` of order
   one, `e0` can approach 0 and the slope bound of step 2 fails. Nothing in H uses that range.
3. **No `p`-derivatives.** "Smooth in `(psi, j, z, p)`" should read: smooth in `(psi, j, z)` at
   each `p`, with bounds uniform in `p < p0`. Derivatives in `p` are neither proved nor used
   (note 185 s.2 says as much).

With these corrections I found nothing false. The claim is not weakened. It is made precise,
and the `t < 0` part that h62 left open is now covered.

## 8. What is not shown, and why each piece is smaller than N185-4

* **U-A.** This is a statement about one function, `U`, on a complex tube: its size,
  divisibility by `xi^3`, and tube widths free of `p`. It says nothing about roots, `W`, `d` or
  circuits. It is read from notes 52 and 185, which are hand arguments. The one thing not read
  line by line is note 185's change to the first two steps of note 52 ("all bounds retain
  `xi^3`"). That is the place to check if U-A is ever doubted.
* **CHART.** `q0` and the frame analytic in the slow state, `q0 = 1 + O(p)`. This is algebra of
  the spin triangle, read and not redone.
* **IFT.** The qualitative textbook theorem only. The bounds are in section 4.
* **FLOW.** N185-3 (a). It is needed for (C) only, not for (P).

## 9. Results

| Item | Status |
| --- | --- |
| (R) from the energy and the conic identity | checked (two chem theorems), given U-A |
| size and uniqueness of the root | checked scalar steps, given U-A |
| divided equation (D), ball, slope `>= 1` | checked scalar steps |
| `C^8` bound of `d1`, `g_P`, `h_P`, free of `p` and `d` | hand induction (section 4), one step checked, given IFT |
| `u` at `W < 0`: not needed for `t >= 0`; continuation for small `t < 0` | shown (section 5), given U-A |
| circuit form (C), `d`-uniform | shown, given FLOW |
| "equivalent" | corrected: "implies" |
| range of `t`; no `p`-derivatives | corrected |

Runs: `uv run totum three_bodies/leaves/r3-k3-twist-N185-4-all-orders.totum.py` gives
"not finished (16 theorems; resting 1 on sorry, 15 on assumptions)". The 15 are proofs from their
stated assumptions. `--sorries` lists four: U-A, CHART, IFT, FLOW. No float run. I did not run
the test suite or ruff, as instructed, nor `--sorries` on `general_theorem.totum.py`. No file
other than these two was written.
