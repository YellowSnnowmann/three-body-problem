# r2-g1-drift-averaging-remainder-h3: the averaging remainder H3, for every launch speed

Serves g1-drift (node S1). Kind: new-math. Status: **proved-conditional.** The statement is
true for one excursion with any launch speed, any outer energy and any duration. Under H1
(which has `|h| <= 5`) every outer path with `R >= S` on `[0,t]` IS one excursion, so the
statement as worded is covered (section 6, corrected in the adversarial check). The proof is by
hand. Scalar steps are checked in `r2-g1-drift-averaging-remainder-h3.totum.py` (11 theorems, 2 named `sorry`).

## Joins made by reading, and sources

- J1. `notes/87-b-grazing.md` sections 1 to 3 (**read** in this task): the range, the force bounds
  of section 2 (`|U| <= 60/R^4`, `|T - tidal| <= 300/R^4`, `|s'| <= 48/R^3`, `|b'| <= 7680/R^3`,
  `|eps'| <= 240/R^3`, `|Lambda - 1| <= 26/S`), the mean tensor of section 3. The constants are
  **taken as given, not re-derived** (sorry `note87_force_bounds_H1`).
- J2. `s1-spin-and-energy-drift-whole-excursion.md` (**read**): hypotheses H1 to H3, Lemma I, the
  bootstrap. Lemma I is re-derived here (section 2) so nothing rests on it unread.
- J3. `s1-averaging-remainder-many-revolutions.md` (**read**, not trusted blindly): the idea of the
  bounded primitive `W` and one integration by parts. Its two open points are closed here:
  hypothesis (V) is not needed, and (I) holds for any single excursion, hyperbolic too.
- J4. `notes/18-b-kepler-mean.md`: **quoted only** via note 87. The mean tensor is checked
  by scalar algebra here (trace test, section 3), not by reading note 18.
- J5. Smoothness of the Kepler flow and period on negative energy, `s != 0`; compactness of
  closed bounded sets (textbook, hand; sorry `compact_primitive_W`).
- J6. No paper used. No float run made. Nothing here is a numerical claim.

## 1. Statement

Notation of note 87: `kappa >= 1/4`, `mu = 1 - kappa`, `q, u` inner, `Y, V` outer, `r, R, N = Y/R`,
`v = R'`, `h = Y x V`, `s = q x u`, `b = u x s/kappa - q/r`, `e = |b|`, `i = b0/e0`, `k = s0/|s0|`,
`j = k x i`, `G(t) = int_0^t (N.i)(N.j) dt/R^3` along the true motion.

**Range.** `a0 = 1`, `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S = R0 >= 10^12`, and `v0 >= 0` **arbitrary**.
No hypothesis on the outer energy.

**Excursion.** From `R = S` outward, until the first time `R` returns to `S`, or for all time.
This includes a bound orbit of any apogee, a parabola, and a hyperbola with any `v_inf`.

**Theorem (H3).** There is `C`, depending only on the compact range `kappa in [1/4, 1]`
(through the bounds of `W` in section 4), such that for every such excursion and every `t` on it

    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C S^(-5/2).

`C` does not depend on the apogee `B`, on `v0`, on `v_inf`, or on the duration. Hypotheses: H1 below.

**H1** (note 87 section 2, read, not re-derived). While `R >= S` and `.5 <= a <= 2`,
`.05 <= e <= .95`, `|h| <= 5`: `q'' = -kappa q/r^3 + T`, `T = T0 + T1`,
`T0 = mu (3 N N^T - Id) q/R^3`, `|T1| <= 300/R^4`, `|T| <= 12/R^3`; `R'' = -Lambda/R^2` with
`|Lambda - 1| <= 26/S`; `|h'| <= 60/R^3`, `|s'| <= 48/R^3`, `|b'| <= 7680/R^3`, `|eps'| <= 240/R^3`.
Also `r <= 4`, `r >= .025`.

## 2. Lemma I: the outer integrals, for every launch speed

Set `y = S^(-1/2)`, `rho = 1/R`, `I_k = int_0^t dt/R^k`.

(a) `v' = -Lambda/R^2 < 0`. So `v` falls strictly, `R` turns at most once. Each leg is monotone.

(b) `v v' = -Lambda v/R^2 = Lambda rho'`. So `(v^2/2)' = Lambda rho'`. Put `Lambda = 1 + lambda`.
On a monotone leg `rho` moves by at most `1/S`, so
`v(t)^2 - v(s)^2 = 2 (rho(t) - rho(s)) + err`, `|err| <= 2 (26/S)(1/S)`.

(c) *No turn* (includes `R -> infinity`, any `v0`). `w = v0 - v` is nondecreasing, `W := v0 - v_inf <= v0`,
and `W (v0 + v_inf) = v0^2 - v_inf^2 <= 2/S + 52/S^2 =: c y^2` with `c <= 2.01`. So `W v0 <= c y^2`
and `W^2 <= W v0 <= c y^2` (theorem `speed_drop_uniform_in_launch_speed`). Hence
`W <= 1.42 y` **for every `v0`**. A fast launch makes `W <= c y^2/v0` small. A slow one has `W <= v0` small.
This is where note 87 needed `v0 <= 2/sqrt(S)`; it is not needed.

(d) *Turn, then return to `S`.* At the turn `v = 0`, so by (b) `v0^2 <= c y^2`, `v0 <= 1.42 y`.
On the return leg from the turn to `R = S` the same identity gives `v(T)^2 <= c y^2`. So
`W = v0 - v(T) = v0 + |v(T)| <= 2.84 y`.

(e) `dt/R^2 = dw/Lambda`, so `I_2 <= W/(1 - 26/S) <= 2.9 y` (theorem `clock_bound_constants`).
For `R >= S`: `I_k <= S^(-(k-2)) I_2`. In particular `I_3 <= 2.9 y^3`, `I_4 <= 2.9 y^5`
(theorem `fourth_moment_clock`).

(f) On a leg `|v| dt = |dR|`. So `int |v| R^-4 dt = (1/3) int |d R^-3| <= (2/3) S^-3`.

**Bootstrap.** Let `t*` be the first time one of the bounds of H1 fails. On `[0, t*]`, (a) to (f)
hold. Then `|h - h0| <= 60 I_3`, `|b - b0| <= 7680 I_3 <= 2.3e4 y^3`, `|eps - eps0| <= 240 I_3`.
All are `<= 10^-13`, so no bound can fail at `t*`, so `t* = infinity` on the excursion. Also the
pair stays inner-nearest (other gaps `>= R - 4`). This is the argument of note 87 section 2,
with `I_3` supplied by (e) instead of by `v0 <= 2/sqrt(S)`.

Note: Lemma I itself is the s1-spin leaf's Lemma I; here it is re-derived with the constant 2.9.

## 3. The mean tensor and the weight

`Mbar(x) = <q q^T>` over one Kepler period (for the current `x = (q, u)`), with `a`, `e`, `P`:

    Mbar = (a^2/2) [ (1 - e^2) P + 5 b b^T ],     P = Id - s s^T/|s|^2.

In the axes `(i, j, k)` of the initial state with `a = 1`: `Mbar0 = diag(1/2 + 2 e0^2, (1 - e0^2)/2, 0)`.
(Trace test: `a^2(1 + 3e^2/2) = <r^2>`. This is the known mean square radius. Checked as
scalar algebra only; the tensor is quoted from note 87 section 3.)

Torque. `s' = q x T`. With `T0` as above, `q x T0 = B[q q^T]` where `B[Q] := (3 mu/R^3) (Q N) x N`
(the `-mu q/R^3` term drops since `q x q = 0`). So

    Delta s = int B[q q^T] dt + int q x T1 dt.                                     (3.1)

Spin projection. `k . ((Mbar0 N) x N) = (alpha X) Y1 - (beta Y1) X = (alpha - beta) X Y1`, `X = N.i`,
`Y1 = N.j`, and `alpha - beta = (5/2) e0^2` (theorems `diagonal_moment_gap`,
`torque_component_along_spin`). So `2 s0 . int B[Mbar0] dt = 15 mu |s0| e0^2 G(t)`
(theorem `coefficient_fifteen`). This is the **only** place `e0` and the axes enter. The
quantity in the Theorem is exactly `2 s0 . (Delta s - int B[Mbar0]) + |Delta s|^2` (section 5).

## 4. The bounded primitive `W` (hand)

`K = {x : a in [1/2, 2], e in [.05, .95]}`, with `kappa in [1/4, 1]` as a parameter. Let
`Omega = {negative Kepler energy, s != 0}`, open. On `Omega` the Kepler flow `Phi_tau` is complete
(no collision), smooth in `(x, tau, kappa)`, and periodic with smooth period `P(x) = 2 pi sqrt(a^3/kappa)`.
For `g(x) = q q^T - Mbar(x)` (zero mean over a period) define

    W(x) = (1/P) int_0^P tau g(Phi_tau x) d tau.

**Claim 1.** `L W = g`, `L` the Kepler vector field. For `y = Phi_sigma x`,
`W(y) = (1/P) int_sigma^(P+sigma) (tau - sigma) g(Phi_tau x) d tau`. Differentiate in `sigma`:
`(1/P) [P g(Phi_(P+sigma) x) - int_sigma^(P+sigma) g] = g(y) - 0`. QED.

**Claim 2.** `W` is smooth on `Omega`. (`g, Phi, P` smooth, compact `tau` interval.)

**Claim 3.** `K x [1/4,1]` is compact in `Omega x [1/4,1]`. Closed because `r >= a(1-e) >= .025`
keeps away from `r = 0`, and `e <= .95 < 1`. Bounded because `r <= 4` and `|u|^2 <= kappa (2/r - 1/a)`.
So `|W| <= C_W`, `|D_u W| <= C_W'`, and `Mbar` is Lipschitz in `(a, s, b)` with constant `L_M`, all on `K`.
This is the **only** use of `e <= .95` (it keeps off collision orbits, where `W` blows up) and
the only source of the dependence of `C` on `kappa`. Constants not explicit. Sorry `compact_primitive_W`.

Along the true orbit, `x' = L x + (0, T)`, so

    d/dt W(x(t)) = g(x(t)) + D_u W . T.                                           (4.1)

## 5. Proof of the Theorem

Everything below is on the excursion, with H1, Lemma I and the bootstrap in force. Write `C` for
constants depending only on `kappa`'s range.

**Step 1, octupole and higher.** `|q x T1| <= r |T1| <= 4 * 300/R^4`, so
`|int q x T1| <= 1200 I_4 <= 3500 y^5`.

**Step 2, integrate by parts.** `q q^T = Mbar(x(t)) + g`. By (4.1), `g = (W)' - D_u W . T`:

    int B[g] dt = [B[W]]_0^t - int B'[W] dt - int B[D_u W . T] dt.

- *Boundary.* `|B[W]| <= 3 mu C_W R^-3 <= 3 mu C_W y^6`. Two ends: `<= C y^6 <= C y^5`.
- *Weight.* `B' ` differentiates `R^-3` and `N` twice. `|(R^-3)'| = 3 |v| R^-4`, and
  `N' = V_perp/R`, `|N'| = |h|/R^2 <= 5/R^2` **exactly** (`V = v N + (h x N)/R`).
  So `|B'| <= 3 mu (3 |v| R^-4 + 10 R^-5)` and, by (f) and `|h| <= 5`:
  `int |B'| |W| <= 3 mu C_W (2 S^-3 + 10 S^-3 I_2) <= C y^6`.
  **No bound on `|V|`, and no hypothesis (V), is needed.** This is the point that removes the
  hyperbolic restriction of `s1-averaging-remainder-many-revolutions`: `|v|` enters only as `|dR|`.
- *Perturbed flow.* `|B[D_u W . T]| <= 3 mu R^-3 C_W' 12 R^-3`. So `int <= C S^-4 I_2 <= C y^9`.

Total: `int B[g] dt = O(y^6)`. By (3.1): `Delta s = int B[Mbar(x(t))] dt + E1`, `|E1| <= C y^5`.

**Step 3, freezing the elements.** `a, s, b` have rates `<= 240/R^3`-type bounds (from `eps', s', b'`
and `a = -kappa/(2 eps)`), so for `x(t), x(0)` in `K`:
`|Mbar(x(t)) - Mbar(x(0))| <= L_M C int_0^t R^-3 <= C I_3 <= C y^3`.
Then `|int B[Mbar(x(t)) - Mbar0]| <= 3 mu C y^3 I_3 <= C y^6` (theorem `freezing_cost_order`).
So `Delta s = int B[Mbar0] dt + E2`, `|E2| <= C y^5`.

**Step 4, assemble.** `|s|^2 - |s0|^2 = 2 s0 . Delta s + |Delta s|^2`. By H1,
`|Delta s| <= 48 I_3 <= 140 y^3`, so `|Delta s|^2 <= 2e4 y^6` (theorem `squared_increment`).
`|s0| <= 1` (since `|s0|^2 = kappa a0 (1 - e0^2)`). Using section 3,

    | |s|^2 - |s0|^2 - 15 mu |s0| e0^2 G | <= 2 |s0| |E2| + 2e4 y^6 <= C y^5 = C S^(-5/2).   QED.

(Given H1 and sorry `compact_primitive_W`.)

Order bookkeeping: the largest terms are the octupole step and `I_4`; everything else is `S^-3`
or smaller (theorem `lower_orders_are_dominated`). The exponent 5/2 is sharp for unequal inner
masses: the octupole torque has a nonzero mean of size `S^(-5/2)` (read in the sibling leaf, not rechecked).

## 6. "Every outer path with R >= S, every duration" (corrected)

The first version of this section said the wording was too broad and that long near-circular
outer paths (`T >~ S^(7/4)`) might break the estimate. That was wrong, and the worry is empty.

1. H1 carries `|h| <= 5` (kept by the bootstrap, since `|h - h0| <= 60 I_3`). A near-circular outer
   orbit at `R ~ S` needs `|h|^2 ~ S`, so it violates H1. Under H1, section 2 (a) gives
   `v' = -Lambda/R^2 < 0`, so `R` is concave-like: it rises, turns at most once, and falls.
2. A path with `R >= S` on `[0,t]`, `R(0) = S` (this is `S = R0`), must have `v0 >= 0`. It then
   cannot come back through `S` and stay `>= S`: arriving at `S` with `v < 0` it goes below.
   So the time set is exactly one excursion (up to the first return). Every `t` allowed by the
   original wording lies on it. The Theorem of section 1 therefore IS the statement asked for,
   for every duration, including `R` returning at the end, parabolic and hyperbolic escape.
3. `I_2 <= 2.9 y` holds for every such path by section 2 (e). The "I_2 grows with T" scenario
   cannot occur under H1. Paths that leave H1 (large `h`) are outside the claim, and no claim
   is made for them.
4. Joins unchanged: H1 itself (note 87 section 2) is read, not re-derived. A path that re-enters
   `R >= S` after dipping below is a different object and is not covered.
5. The only point where `|v|` could have mattered, the weight variation, uses `|v| dt = |dR|`
   and `|N'| = |h|/R^2` (section 5, Weight). No bound on `|V|` is used.

## 7. What is shown and what is not

Shown by hand, given H1: the Theorem, with `C` independent of `B`, `v0`, `v_inf`, duration.

Not shown (joins):
- **Sorry `note87_force_bounds_H1`.** Constants of note 87 section 2 read, not recomputed. It is
  a hypothesis. If any of these were wrong, the exponent stays and only `C` changes (the proof
  uses `|T1| <= C/R^4`, `|T| <= C/R^3`, bounded `Lambda - 1 = O(1/S)`).
- **Sorry `compact_primitive_W`.** Textbook ODE smoothness and compactness. `C` not explicit.
  An explicit `C` would need the Kepler primitive in closed form (trig polynomial in the
  eccentric anomaly) and its `u` derivative.
- Mean tensor formula quoted from note 87 section 3; only its trace is tested.
- The identity `q x T0 = B[q q^T]`, `V = v N + (h x N)/R`, `d(v^2/2) = Lambda d(1/R)`: hand vector
  algebra, not checked by a program.
- The Theorem concerns `|s|^2`. `|s|` itself follows as in `s1-spin` Theorem B.
- Corollary C (quartic equals `G`) is a different step and is not treated here.

Consumers: `s1-spin-and-energy-drift-whole-excursion` can replace its sorry
`averaging_remainder_note_87_section_3` by this theorem, with its own `10^5 y^5` replaced by `C y^5`
(the constant 10^5 of note 87 is not reproduced here), leaving it conditional on the same H1.

## 8. Sub-lemmas for the next leaf

1. `W_explicit`: explicit `C_W, C_W', L_M` on `K` for `e <= .95` (closed form).
2. `H1_recompute`: re-derive the note 87 section 2 constants, any masses.
3. (withdrawn) The long near-circular path case lies outside H1; see section 6.
