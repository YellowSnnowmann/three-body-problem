# r3-k1: S4a, transfer of the d-free remainder bound to the chart

Lemma `r3-k1-data-s4a-chart-transfer`. Kind: reduction. It serves S4a of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) (sections 4, 7, 8).
Program: [r3-k1-data-s4a-chart-transfer.chem.py](r3-k1-data-s4a-chart-transfer.chem.py).

**Status: proved-conditional.** This is the second attack. The answer is sharper than the statement:

* **(a)** `||Z||_{C^9} <= C_n d^(-9) p^(n-3)` on the real arc set. So **`beta0 = 9`, `beta1 = 0`**. The
  statement asked for `beta0 <= 9 + 2`. It holds with room.
* **(b)** `||Phi~_n - id||_{C^9} <= C p^6 d^(-9)`, so **`beta0' = 9`**. The sup of `Phi~_n - id` is `C p^6`, free of d.
* **(c)** `p0` depends on `n` and the masses only. It has **no d at all**.

Each step from the two dependency leaves to (a) to (c) is shown by hand here. The dependency leaves are
themselves proved-conditional, and a few chart identifications are joined by reading (list below). The
program checks the exponent bookkeeping in exact rationals.

The first attack got `beta0 = 11` or `12` and needed a Poisson gain "G" that it did not prove. Both losses
came from bounding things apart that must be bounded together at one point. Section 2 says how.
G is not needed.

## Joins made by reading, and sources

Read for this attack:

* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), **read in full.**
  Used: its theorem (section 6). On the relative Cartesian tube `T_(sigma/2)`, `|Z_n| <= C_n |p|^n |y|^-3`
  and `|G_s| <= C_s' |p|^s |y|^-3`. Each time-one flow moves every coordinate by at most `delta/2` of its
  width and keeps the same centre. All constants are free of d. The tube widths are `|y|` in `Y'`,
  `c_m |y|^-1/2` in `V'`, and d-free in `(q, u)`. The leaf is proved-conditional on R, N, S (with S2, a
  reverse-time Gronwall argued in one line), J, O, D1. I inherit all of them.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full.**
  Used: the chart `(tau, Lambda, frame (ehat, nhat, m), theta)` of its section 1, the right inverse `Psi`,
  and its corrected direction **(I)** (sections 4 and 6). `Psi` maps the chart tube `T_sigma'` (width
  `sigma' d` in `tau`, `sigma' (1 - e_0)` in `theta`, `sigma'` in `Lambda` and frame) into the Cartesian
  tube `R_(C_I sigma')`. It needs the band `Lambda_- <= Lambda <= Lambda_+` (its J3). Its constants are
  named but not collected. I also use its counterexamples A, B, C to see why I must **not** use the
  forward direction (F).
* [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), header and section 0, **read.**
  Used: claim (b) and (c). `Z_n`, `G_s` are real, and `Phi` maps real points to real points.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 4, **read.**
  Used: the contract's chart `(lambda, theta, t, z)`, the clock `dchi/dt = H/R^2`, and its remark that
  "`R^2/H` never stands alone; `(R^2/H) R^-3 = 1/(R H)`". That remark, for the tide, is the idea used here
  for the remainder.
* The contract, sections 0, 1, 4, 7, 8, **read.** The previous attack of this leaf, **read**.

Not reopened: `r2-g2-normal-form-domain-contains-arc` (its formulas `pH = |Y' x V'|`, `Y' = p^2 Y` reach me
through the outer-chart leaf, which read it), `r2-g1-h21-c9-remainder-vector-field-kappa5` (not needed: the
p-power is counted here directly). Textbook, **not looked up**: Cauchy on a polydisc, holomorphic
dependence of ODE flows on the initial point, differentiation under the integral. No paper is used.
No float run. Every number in the program is an exact rational.

Joins that no program checks:

* **H1.** The theorem of the d-free induction leaf, as stated there (with its own hypotheses).
* **H2.** Direction (I) of the outer-chart leaf, with its J3 band on `Lambda`, as stated there.
* **JI.** The inner chart functions (`a`, `b`, `lambda`, `kappa`, `eta`, `k`) have d-free Cartesian partials
  on the inner part of the tube. That is the inner part of CH_strip of the arc-field leaf, and the
  saturated-tube leaf. The outer-chart leaf leaves the inner part to the same place (its J4).
* **JC.** The contract's chart `(lambda, theta, t, z)` is an analytic change of the chart used here. It has
  `t = tau` and a d-free Jacobian in the other variables (they are inner elements and rotation angles).
* **JR.** `Z_n` and `G_s` are invariant under the diagonal rotation (h21 is the equivariant normal form).
  So the chart rates descend to the reduced flow on the slice `g = g0`. The slice term is a rotation rate
  of the same kind and size as the frame rows. Same status as CH_rates in the arc-field leaf.
* **JZ.** "The remainder field `Z` in chi-time" is `c X_{Z_n}`, written in the chart of the normal-form
  coordinates. Here `c = R^2/H` is the clock and `X_{Z_n}` is the Hamiltonian field of `Z_n` for
  `{,}_p = {,}_in + (p/rho) {,}_out`. Evaluating `c` at the old point instead of the new one changes
  nothing below: the bound on `c` is pointwise in `|y|`, and `Phi_n` keeps the centre.

## 0. The statement, and what is right and wrong in it

Task: `||Z||_{C^9} <= C_n d^(-beta0) p^n` with `beta1 = 0` and `beta0 <= 9 + 2`. The task argues: one `d^-1` per
`tau`-derivative, plus `d^-3` from the weight `|y|^-3` at `|y| <= 4 rho K/d`.

* The **bound** is true, and better: `beta0 = 9`.
* The **reason** is wrong in two places, as the first attack said. (1) The weight is d-free: `|y| >= 1/16`
  gives `|y|^-3 <= 4096`. The bound `|y| <= 4 rho K/d` bounds the weight from below. (2) "9 + 2" and
  "`d^-3`" do not agree.
* The first attack then found the real second source of `d`: the clock `R^2/H <= C d^-2 p^-3`. That is
  right as a sup. But the clock is large only where `|y|` is large, and there the weight is small. At one
  point their product is `|y|^2 |y|^-3 = |y|^-1 <= 16`. **The weight cancels the clock.** The task's
  instinct that the weight and the d-power are linked was right, but the sign was wrong: the link
  removes `d^-2`, it does not add `d^-3`.
* `Phi_n` is the time-one composition `Phi_6 o ... o Phi_(n-1)` (index fixed as in the reality leaf).

## 1. Setting

**Chart.** Outer: `tau = rho (k0/|Y'| - V'.V'/2)`, `Lam = Y' x V'`, `Lambda = (Lam.Lam)^(1/2)`, `m = Lam/Lambda`,
`ev = V' x Lam/k0 - Y'/|Y'|`, `e = (ev.ev)^(1/2)`, `ehat = ev/e`, `nhat = m x ehat`, and `theta` from the pair
`(cos theta, sin theta) = (Y'.ehat, Y'.nhat)/|Y'|`. Here `|Y'| = (Y'.Y')^(1/2)`, bilinear, principal root.
Inner: the inner chart (JI). `Psi` is the explicit inverse (outer-chart leaf, section 1).

**Tubes.** `T_tau(c)` is the induction tube about a real centre `c = (q_r, u_r, y, v)`. `T_sigma'(x0)` is the
chart tube about a real chart point `x0` whose image `Psi(x0)` lies in the real set K.

**Choice of `sigma'`.** By (I), `Psi(T_sigma'(x0))` lies in `R_(C_I sigma')(Psi(x0))`. That tube has
`|Y' - y| <= C_I sigma' |y|` and `|V' - v| <= C_I sigma' |v|`, in Hermitian norms. On K, `|v|^2/2 <= k0/|y|`, so
`|v| <= sqrt(2 k0) |y|^-1/2`. A Hermitian ball sits in the coordinate polydisc of the same radius. So if

    C_I sigma' <= sigma/8,     C_I sigma' sqrt(2 k0) <= c_m sigma/8,     (inner part, JI)

then `Psi(T_sigma'(x0))` lies in `T_(sigma/8)(c)`, with `c = Psi(x0)`. Every real point of K is an induction
centre: `|y| >= 1/16`, and `|v| <= c2 |y|^-1/2` with `c2 = sqrt(2 k0)`. So `sigma'` is d-free.
Note that the induction tube is **wider** in `V'` than the chart leaf's (`|y|^-1/2` against `|v|`). The
induction leaf's correction 1 asked for exactly this. So the inclusion goes the right way.

**Facts at a point `z = Psi(x)`, `x` in `T_sigma'(x0)`.** The chart functions at `z` take the values `x`,
because `Psi` is a right inverse. So `|Lambda(z) - Lambda_0| <= sigma'`, `|Lam(z)| <= C`, `|ev(z)| <= C`,
`|e(z) - e_0| <= C sigma' d` with `e_0 >= 1/sqrt 2`, and `|e^(i theta(z))| >= e^(-sigma')`. Also
`|Y'(z)| <= 2|y|`, `|V'(z)| <= C |y|^-1/2`, and `|Y'.Y'|^(1/2) >= (1/2)|y|`. Take `sigma' <= Lambda_-/2`, so
`|Lambda(z)| >= Lambda_-/2`. Every `C` here depends on masses, `k0`, and `Lambda_pm` only.

**Clock.** `R = |Y'|/p^2` and `H = Lambda/p` give `c = R^2/H = (Y'.Y')/(p^3 Lambda)`
(`the_chi_clock_is_y_squared_over_p_cubed_lambda`). At `z`: `|c| <= 8 |y|^2/(Lambda_- |p|^3)`.

## 2. The missing idea, in two parts

1. **Rows as brackets, in Cartesian variables.** The chart row of a Hamiltonian field is
   `X_F f = {f, F}_p` for the chart function `f`. Compute it in `(q, u, Y', V')`, where Cauchy for `F` has the
   induction tube's widths (`|y|`, `|y|^-1/2`), and the partials of `f` are explicit. Do **not** write
   `X~ = Pi~ grad F~` in the chart, with chart Cauchy for `grad F~`. Chart Cauchy pays `1/(sigma' d)` for
   `d_tau F~` and `d_theta F~`. That is the loss the first attack tried to buy back with the gain G.
   The bracket never forms `d_tau F~`. So G is not needed.
2. **The clock at the same point.** Multiply the row by `c(z)`, bounded by `|y|^2 |p|^-3` at the **same** `z`.
   The row carries `|y|^(-3)` or less. The product carries `|y|^(-1)` or less, and `|y| >= 1/16`.
   The first attack bounded `c` by its sup (`d^-2`) and the weight by its sup (4096) apart. Those sups are
   taken at opposite ends of the orbit (apocentre and pericentre).
   (`the_pointwise_product_is_d_free_while_the_product_of_sups_is_not`.)

Then Cauchy is used once: at the end, on the chart polydisc, for the nine derivatives of the C^9 norm.
That costs at most `d^-1` per derivative (`tau` and `theta` radii are `~ d`), and `d^0` for the others.

## 3. Lemma 1: the chart rows of a weighted Hamiltonian field

**Statement.** Let `F` be holomorphic on `T_(sigma/2)(c)` with `|F| <= N |p|^a |y|^-3` there. Let `w` be in
`T_(sigma/4)(c)`, and assume the facts of section 1 hold at `w`: `|Lam| <= C`, `|ev| <= C`, `|e| >= 1/2`,
`|Lambda| >= Lambda_-/4`, `|e^(i theta)| >= 1/2`. Then

| row `f` | `|X_F f (w)|` at most | exponent of `|y|` |
|---|---|---|
| `tau` | `C N |p|^(a+1) |y|^(-9/2)` | -9/2 |
| `Lam`, `Lambda`, `m` | `C N |p|^(a+1) |y|^(-3)` | -3 |
| `ev`, `ehat` | `C N |p|^(a+1) |y|^(-7/2)` | -7/2 |
| `nhat` | `C N |p|^(a+1) |y|^(-3)` | -3 (via m) |
| `theta` | `C N |p|^(a+1) |y|^(-3)` | -3 |
| inner (JI) | `C N |p|^a |y|^(-3)` | -3 |

`C` depends on masses, `k0`, `Lambda_pm`, `sigma`, `c_m`, and the inner widths. It does not depend on d.

**Proof.** Cauchy on `T_(sigma/2)(c)` with margin `sigma/4` (S2 of the induction leaf) gives
`|d_(Y'_i) F| <= 4 N |p|^a |y|^-4/sigma` and `|d_(V'_i) F| <= 4 N |p|^a |y|^(-5/2)/(sigma c_m)`. An outer
chart function has no inner variable. So `X_F f = (p/rho) sum_i (f_(Y'_i) F_(V'_i) - f_(V'_i) F_(Y'_i))`, and
`|X_F f| <= (3 |p|/rho) (|f_Y'| |F_V'| + |f_V'| |F_Y'|)`. The partials of `f` at `w` are as follows.

* `tau`: `f_Y' = -rho k0 Y'/(Y'.Y')^(3/2)`, size `<= C |y|^-2`. `f_V' = -rho V'`, size `<= C |y|^-1/2`.
  Products: `-2 - 5/2 = -9/2` and `-1/2 - 4 = -9/2`.
* `Lam`: `d Lam = dY' x V' + Y' x dV'`, so `|f_Y'| <= |V'| <= C|y|^-1/2` and `|f_V'| <= |Y'| <= 2|y|`.
  Products: `-1/2 - 5/2 = -3` and `1 - 4 = -3`. Then `d Lambda = Lam.dLam/Lambda` and
  `dm = dLam/Lambda - Lam dLambda/Lambda^2`. With `|Lam| <= C` and `|Lambda| >= Lambda_-/4`, both are
  `<= C |dLam|`. Same exponent.
* `ev`: `d ev = (dV' x Lam + V' x dLam)/k0 - d(Y'/|Y'|)`. In `Y'`: `|V'|^2 + C/|y| <= C|y|^-1`. In `V'`:
  `|Lam| + |V'||Y'| <= C + C|y|^(1/2) <= C|y|^(1/2)`. Products: `-1 - 5/2 = -7/2` and `1/2 - 4 = -7/2`.
  `ehat = ev/e` with `de = ev.dev/e`, `|e| >= 1/2`, `|ev| <= C`: `|d ehat| <= C|d ev|`. `nhat = m x ehat`
  takes the worse of `m` (-3) and `ehat` (-7/2).
* `theta`: put `E = cos theta + i sin theta = Y'.(ehat + i nhat)/|Y'|`. `d(Y'/|Y'|)` costs `C/|y|`, and
  `{Y', F} = (p/rho) F_V'` has exponent `-5/2`. So that term is `-7/2`. The frame terms are at most `-3`.
  Then `d theta = -i dE/E` and `|E| >= 1/2`. Exponent `-3`.
* Inner: `{f, F}_in` with the inner widths of the induction tube (JI). Exponent `-3`, no factor `p`.
  If an inner chart function also involves `m` (as `c = k.m` does), the `m` part adds `|p|^(a+1)|y|^-3`.

The program computes the table from the partial exponents
(`every_chart_row_of_the_remainder_field_has_a_nonpositive_power_of_y`). QED.

Note that no upper bound on `|y|` was used. The farther out, the smaller each row.
Note also why the forward chart (F) loses (counterexamples A, B of the outer-chart leaf) and the brackets do
not. A generic relative displacement `sigma` in `Y'` moves `tau-hat` by `sigma/d`. But the field of a
weighted `F` moves `Y'` by only `|p|^(a+1) |y|^(-5/2)` and `V'` by only `|p|^(a+1) |y|^(-4)`. Those are far
below the tube widths at large `|y|`. The Hamiltonian structure plus the weight are what make the rows small.

## 4. Theorem (a): S4a with `beta0 = 9`, `beta1 = 0`

**Lemma 2 (sup on the chart tube).** For `x` in `T_sigma'(x0)` put `Z(x) = c(z) (X_(Z_n) f)(z)` with
`z = Psi(x)`, row by row. Then `Z` is holomorphic on `T_sigma'(x0)`, and every row has
`|Z(x)| <= C_n |p|^(n-3)`, with `C_n` free of d.

*Proof.* `z` lies in `T_(sigma/8)(c)` (section 1), and the facts of section 1 hold at `z`. By H1,
`F = Z_n` satisfies Lemma 1 with `N = C_n`, `a = n`. The rows are at most `C C_n |p|^(n+1) |y|^(e_f)` (outer) and
`C C_n |p|^n |y|^-3` (inner), with `e_f <= -3`. Times `|c(z)| <= 8 |y|^2/(Lambda_- |p|^3)` the exponent is at most
`-1`. The worst rows are `Lam`, `theta`, and the inner ones
(`the_clock_eats_two_of_the_three_powers_of_the_weight_in_every_row`). And `|y|^-1 <= 16`.
The power of `p` is `n - 3` (inner rows) or `n - 2` (outer rows). Holomorphy: `Psi`, `Z_n`, its partials, the
chart partials and `c` are holomorphic where used, and `theta` enters only through `dE/E`. QED.

**C^9 at a real point.** Let `x0` be a real chart point of the arc set. The polydisc about `x0` with radii
`sigma' d/2` in `tau`, `sigma' (1 - e_0)/2` in `theta`, and `sigma'/2` in the rest lies in `T_sigma'(x0)`.
On K, `1 - e_0 >= (1 - e_0^2)/2 >= c1 d` with `c1 = Lambda_-^2/(4 rho k0^2)`
(`one_minus_e_is_at_least_half_of_one_minus_e_squared`; the identity for `1 - e^2` is in the outer-chart leaf).
So every radius is at least `r0 d`, with `r0 = (sigma'/2) min(1, c1)`, d-free.
Cauchy for a multi-index with `i` derivatives in `tau` or `theta` and `j` in the rest gives
`(i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9` times the sup, for `i + j <= 9` and `d <= 1`
(`relative_cauchy_costs_one_power_of_one_over_d_per_derivative`). By reality (the reality leaf), the
derivatives of the real field at a real point are these complex ones. Hence

    ||Z||_{C^9, at real points of the arc} <= C_n d^(-9) p^(n-3).

In the contract's chart (JC): `t = tau`, and `theta_contract = theta + phi`, where `phi` is a frame angle. A polydisc
of radius `r0 d/2` in **every** contract variable goes into the polydisc above, because the change has a
d-free Jacobian away from `t`. So the count is the same: at most one `d^-1` per derivative, nine in all.

**So `beta0 = 9` and `beta1 = 0`.** The `n` enters only through `C_n` and the power of `p`. The p-exponent is
`n - 3`. Renaming `n - 3` to `n` (as the contract does with `kappa`) changes `C_n` and never the d-exponent.

**On the power of p.** The task writes `p^n`; this proof gives `p^(n-3)` for `Z_n`, because the clock costs `p^-3`.
The task's literal form follows by applying (a) to `Z_(n+3)`: `||Z_(n+3)||_{C^9} <= C d^-9 p^n`, with `p0` taken
at order `n+3` (still d-free). Since `beta1 = 0`, this shift of `n` leaves `b0 = 36` unchanged. (Added in review.)

Not claimed: that 9 is sharp. The sup is d-free. The `d^-9` is only the Cauchy cost of the `tau` and `theta`
radii. It may be lower in truth. For example, at pericentre the field varies on a scale 1 in `tau`.

## 5. Theorem (b): the chart change

Put `Phi~_n(x) = chart(Phi_n(Psi(x)))`. This is the near-identity change from normal-form chart to
original chart, written in chart variables.

**Claim.** For `p <= p1(n)` (masses and `n` only), `Phi~_n` is holomorphic on `T_sigma'(x0)` and

    |Phi~_n - id| <= C p^6 (inner rows),   <= C p^7 (tau, Lambda, frame, theta rows),

with `C` free of d. Hence `||Phi~_n - id||_{C^9} <= C p^6 d^(-9)` at real points, by the same Cauchy step.
**`beta0' = 9`.** The same holds for the inverse (reverse flows).

*Proof.* Let `z = Psi(x)`, in `T_(sigma/8)(c)`. Follow the path `z -> Phi_(n-1)(z) -> ... -> Phi_n(z)`. By H1 each
time-one flow keeps the centre and moves each coordinate by at most `delta/2` of its width, `delta = sigma/(6n)`.
In all the path moves at most `(n - 6) sigma/(12 n) < sigma/12`, so it stays in `T_(sigma/4)(c)`.

For a chart function `f`, along the flow of `G_s`: `d/dt f(Phi^t_s w) = (X_(G_s) f)(Phi^t_s w)`. Lemma 1 applies with
`F = G_s`, `N = C_s'`, `a = s`, **as long as** the facts of section 1 hold along the path. Bootstrap: let
`t*` be the first time where `|Lambda - Lambda(z)| = Lambda_-/4`, `|Lam - Lam(z)| = 1`, `|e - e(z)| = 1/8`, or
`|Im theta - Im theta(z)| = 1/2`. Before `t*` the rates are at most `C C_s' p^(s+1)` (all row exponents are
`<= 0` and `|y| >= 1/16`). Summed over `s = 6, ..., n-1`, this is at most `2 C max_s C_s' p^7` for `p <= 1/2`
(`the_displacement_of_the_generators_sums_geometrically`). For `p <= p1(n)` that is below every threshold,
so `t*` never comes. The total change of each outer chart function is then `<= C p^7`, and of each inner
one `<= C p^6`.

Holomorphy in `x`: write each row as `f(z) + sum_s int_0^1 (X_(G_s) f)(path) dt`. The integrand is holomorphic
in `(x, t)`: it is built from flows (holomorphic in the initial point, H1) and the explicit chart partials.
`theta` itself is never evaluated off the chart tube. Only its rate `-i dE/E` is integrated. So no branch
question arises. QED.

**No Gronwall, no Faa di Bruno.** The first attack composed `C^9` norms of flows. That needs Faa di Bruno for
`Phi_6 o ... o Phi_(n-1)` and Gronwall in `C^k`, with a threshold of `p` against `d`. Here the composition is
bounded in sup on a complex tube, and Cauchy is applied **once**, to the composite. So the two textbook steps
and the `d`-threshold both disappear.

## 6. Theorem (c): `p0`, and what the contract now gets

`p0(n) = min(p*_n, p1(n), 1/2)`, where `p*_n` is the disc of the induction leaf (d-free, its section 5). The
bootstrap threshold `p1(n)` uses only `C_s'`, `Lambda_-`, and mass constants. **No power of d.** S4a itself
adds no line to the p0 ledger. The contract's own lines still carry d.

Ledger (contract sections 4 and 8), with `beta0 = 9`, `beta1 = 0`
(`the_ledger_with_beta0_nine_and_beta1_zero`):

| quantity | first attack | here |
|---|---|---|
| `beta1` | 0 (given H1) | 0 |
| `beta0` | 11 (with G) or 12 | **9**, no G |
| `beta0'` | 9 (G) or 10 | **9** |
| `b0 = beta0 + 27 beta1 + 27` | 38 or 39 | **36** |
| `b1` | 0 | 0 |
| P3: `p <= c d^((beta0 + 3)/(n - 3))` | `d^(14/(n-3))` | `d^(12/(n-3))` |
| P4: `p <= c_N d^(b1 + b0/N)` | `d^(38/N)` | `d^(36/N)` |
| `p0` of S4a | `c d^(g/7)` | free of d |

Since `b1 = 0`, a fixed power `p <= c d^e` serves every `N >= 36/e`. That was the point of `beta1 = 0`.

## 7. Why the first attack lost, line by line

* **Clock and weight apart.** `sup c ~ d^-2 p^-3` is at apocentre (`|y| ~ 1/d`). `sup |y|^-3 = 4096` is at
  pericentre. At one point the product is `C |y|^-1 p^-3 <= 16 C p^-3`. Bounding them apart lost `d^-2`.
* **Chart Cauchy for the gradient.** `d_tau F~ <= sup/(sigma' d)` is lossy. At pericentre `F~` varies in `tau` on
  a scale of order 1. The true rows follow from the brackets in section 3. That loss was 1 (with G) or 0. G
  was a partial way to see this. The bracket form sees all of it.
* **One d per derivative.** This part was right, and it stays: 9.
* **beta1 = 0.** Right, and for the reason the first attack gave. The induction shrinks a *relative* tube
  by `sigma/(6n)` per step. That is d-free, and the leaf now shows it (H1).

## 8. What is left (the named sorries)

The program's one theorem resting on `sorry` lists:

1. **H1** (inherited): the d-free induction theorem. The flows, (S2), D1 and the rest of its hypotheses are
   open there.
2. **H2** (inherited): direction (I) of the outer-chart leaf, its constants, and its band J3 on `Lambda`.
3. **hand**: the hand proofs of sections 3 to 5 (Cauchy on the tube, the partials of the chart functions, the
   bracket sums, the bootstrap). The program checks their exponents only.
4. **JI**: inner chart functions with d-free partials.
5. **JC**: the contract chart is a d-free change of this one, with `t = tau`.
6. **JR**: equivariance, so that the rates descend to the reduced flow on the slice.
7. **reality**: real C^9 from complex derivatives at real points.

None of these involves `d` except through H2, whose widths (`d` in `tau`, `1 - e_0` in `theta`) are the only
source of the `d^-9`.

## 9. Checks

    uv run chemlean three_bodies/leaves/r3-k1-data-s4a-chart-transfer.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k1-data-s4a-chart-transfer.chem.py

The first prints "not finished (9 theorems; resting 1 on sorry)". Eight theorems pass on exact rationals.
They cover the row exponents, the clock cancellation, the pointwise product against the product of sups,
the clock identity, the relative Cauchy count, the geometric displacement sum, `1 - e >= (1 - e^2)/2`, and the
ledger. The ninth lists the seven joins of section 8. I did not run `--sorries` on
`general_theorem.chem.py`: this leaf is not used by it, and no file it reads changed. No file other than
these two was edited.
