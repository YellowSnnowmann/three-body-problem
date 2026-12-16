# h4-k2-graph-rmax-zero-d-free. A5 from the d-free restoration rate

Lemma `h4-k2-graph-rmax-zero-d-free`, kind new-math, fourth pass (after a killed agent's third
pass, whose file is replaced there), repaired in a second repair round. It serves hypothesis
**A5** of
[h41-graph-transform-gap](h41-graph-transform-gap.md) and the core k2-graph of
[LEAF_B.md](../../LEAF_B.md), section H (H6, H64; `S4(EXCL)`). Program:
[h4-k2-graph-rmax-zero-d-free.totum.py](h4-k2-graph-rmax-zero-d-free.totum.py).

**Status: proved-conditional. Strict closure: no.** A5 is here shown to be a **consequence of**
one named statement — the d-free exponential restoration rate **D4** — and that statement's
exponential (positive-rate) form is shown to be **necessary**, since a finite-order restoration
fails A5 (section 6). The argument is different from the killed agent's third pass in four ways:

1. **The identification is derived, not joined, and its units are fixed** (section 3). The
   normal row is `r(x,0) = ell^(-1) P(j)^(-1)[ E_z - z_*'(j) E_j - ½ z_*''(j) E_j^2 - ... ]`,
   with `E_j` the **`j`-increment** of the base map, bounded as a **component of the same
   `(j,z)`-chart error** as `E_z` (D4). The killed pass wrote `E_j = Δt/d` with an extra
   `d^(-1)` on top of `eps^(-B)`, and left the **I2 dispute** ("`O(p^4)` vs `O(p^4/d)`") open.
   Section 5 closes it: the `d`-power of `E_j` is **already carried by the fixed `B`** of
   `eps^(-B)`, so the net exponent is the **fixed integer `B+12`**, and the killed pass's `+1`
   was a double count that does not change any verdict (both `B+12` and `B+13` are fixed).
2. **The input is D4 itself, in its native `(j,z)` chart**, not a bespoke row combination
   "NRL". This removes the intermediate object and matches the graph-transform sibling's own
   A5, [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) (10) — the two leaves
   then read the same input.
3. **The obstruction is proved with the correct unit bookkeeping** (section 6): a finite-order
   normal form gives the error the **vector** scale `O(p^m)` in the `(j,z)` chart, hence
   `r(x,0) = O(p^(m-12) d^(-12))`, which **diverges along the floor for every fixed `m`**. So
   A5 **fails** on the finite-order route: no pure-power route works. This is the "relative
   drift" the task names, done without the killed pass's stray `d^(-1)`.
4. **The implication and its necessity are carried to the parent** (section 6): A5 follows
   from D4 with `b0 > 0`, and the exponential form is needed — a degenerate rate (`b0 = 0`,
   the physical `chi` clock) or a finite-order restoration leaves only a **fixed** power
   `d^(-(B+12))`, hence fails A5, which is outcome **(C)** of
   [uniformity-decision](h4-k2-graph-uniformity-decision.md). `S4(EXCL)` must keep its
   fixed-power form (never a growing `d^(-N(d))`).

The one named input of substance is **D4** (section 4), read from conditionals on ROWS or on
CH-lambda. **No `d >= p^s` substitute is made**; the range is the H6 floor
`exp(-a/p^3) <= d <= d0`.

## Sources, read or quoted

Read in this worktree:

* [LEAF_B.md](../../LEAF_B.md) H/H6/H7; [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md),
  [H-ROUND3.md](H-ROUND3.md), [CORE-H-k2-graph.md](CORE-H-k2-graph.md). **Read.**
* [h41-graph-transform-gap.md](h41-graph-transform-gap.md), all, and its program. A1 to A6,
  the reading `N >= max(M+7, J+65)`. **Read in full** (source of the statement).
* [h4-k2-graph-graph-transform.md](h4-k2-graph-graph-transform.md), all. The sibling that runs
  A1 to A6 in note 185's `ell = eps^12` chart and gives A5 as `C eps^(-(B+12)) exp(-b0/p^3)`
  (its (10)) from D1 to D4. **Read in full**; its (10) is the same object as this leaf's and
  is the exponent this leaf rederives. Its program **fails** at line 127 (its own admission),
  so its (10) is a hand step, re-derived here.
* [h4-k2-graph-centered-twist.md](h4-k2-graph-centered-twist.md), all. Its section 2.4 is the
  `theta`-clock restoration estimate `Delta = Phi_F - Phi_0`, `||Delta||_{C^8} <= C eps^-B
  exp(-b0/p^3)`, from the sole input ROWS; its section 2.2 has "a `j`-derivative is `d` times a
  `t`-derivative, `d <= 1`"; its section 2.4 has "`z_*(t)` with five bounded `t`-derivatives"
  and higher derivatives of `z_*(dj)` carrying `d^m <= 1`, the two readings of D1. **Read in
  full.** Source of D4 and of the identifier scaling. **Caveat (verdict issue 7):** its program
  fails (CORE-H-k2-graph section 7: the theorem at line 463 is false, the arithmetic at line
  603 fails). The section 2.4 restoration estimate used for D4 is a **hand** argument, separate
  from those failing theorems, so this route to D4 is doubly weak (an open input on a
  compromised source); the clean source is nf-chart Theorem A below.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d.md](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  sections 1 to 7. Theorem A: the lambda-clock remainder is `exp(-b0/p^3)`, `b0 = 3 sigma0/
  (6400 (m+1) C_M)` free of `d`, given CH-lambda; section 7 the `chi`-clock degeneration; its
  Corollary C's relative-chart drift `d^(-1) K exp(-b0/p^3) <= K exp(-(b0-a)/p^3)`. **Read in
  full** (second source of D4, and source of the unit `d^(-1)`).
* [h4-k2-graph-uniformity-decision.md](h4-k2-graph-uniformity-decision.md), all. The
  trichotomy (A)/(B)/(C); branch (B) empty (its Theorem 1); decision (A) ⟺ `b0` a positive mass
  constant (its Theorem 3). **Read in full.**
* [r3-k2-graph-exp-small-drift-in-nf-chart.md](r3-k2-graph-exp-small-drift-in-nf-chart.md),
  all. E2 (no `j`-drift in the normal form) is a separate input, not free from area
  preservation (its section 4: area forces the drift constant, not zero). **Read in full.**
* [r3-k2-graph-obstruction-d-below-exp-threshold.md](r3-k2-graph-obstruction-d-below-exp-threshold.md),
  all. The two unit readings of `b0`; `2 b0/5` vs `2 b0/3`. **Read in full.**
* [h4-k2-graph-j-chart-transform.md](h4-k2-graph-j-chart-transform.md), all. The literal
  `j = t/d` and `t/p^12` charts fail A2 for the base map `F`. **Read in full.** A2 is about
  `F - id`, not about `r(x,0)`.
* [h4-k2-graph-hyperbolicity-d-free.md](h4-k2-graph-hyperbolicity-d-free.md), sections 1, 2, 5.
  **Read in full.**
* Notes [183](../notes/183-b-polar-torque.md), [184](../notes/184-b-polar-band.md),
  [185](../notes/185-b-shrinking-band.md), all. Note 183 (1)'s finite-order normal form; note
  184 section 3's band, chart and `O_d(p^9)`; note 185 section 3 line 135 (`Δ t = O(p^-5
  exp(-b0/p^3))`), section 4 (5), section 5 (the `eps^12` chart, `a(B+J+10) < b0`, and (6)
  "in `j,z` coordinates ... `C eps^(-B) exp(-b0/p^3)`"). **Read in full.**
* [r2-g6c-h64-no-crossing-exclusion.md](r2-g6c-h64-no-crossing-exclusion.md), sections 1 to 7.
  `S4`, section 4(ii) (the floor matters). **Read in full.**

Quoted, not read, not used as proof: note 52 (the averaging step count `n = floor(c/p^3)`) —
**used only through note 185 section 5, read**; Neishtadt 1984, Arnold-Kozlov-Neishtadt,
Hirsch-Pugh-Shub, Fenichel, Herman — **not read, not used**. Chain rule, Faa di Bruno, Cauchy
estimates, Taylor with integral remainder, the inverse/implicit function theorems, and
`exp(z) >= z^r/r!` — **textbook, from memory**; the `exp`-beats-power step is a program `sorry`.

No float run is used anywhere. No number below is a number from a run.

Joins that no program checks:

* **J-id.** The identification of section 3 (hand, from the chart, `Z_NF(j,z_*(j))=z_*(j)`, and
  the frame replacement `P(j+E_j) -> P(j)`, whose `O(E_j)` cost is quadratic and absorbed).
* **J-chart.** Note 185 section 5's chart `T = j/ell`, `ell = eps^12`, `eps = p d`,
  `w = P(j)^(-1)(z - z_*)/ell` (section 3). Read in the note and the sibling.
* **J-conv.** The chart transfer of section 4 (chain rule, hand; the program checks the
  exponents only).
* **J-D1.** `d`-free `C^8(j)` bounds for `z_*(j)` and `z_*'(j)` (D1 of the centred-twist leaf).
  Read.
* **J-D4.** D4 (section 4). Read from the centred-twist leaf (from ROWS) or the nf-chart leaf
  (from CH-lambda); not derived here.
* **J-FIN.** The finite-order drift scale of section 6 (a `p`-power), hand from note 183 (1).
* **J-rate.** `exp` beats every fixed power (the program `sorry`).

## 1. The statement

Fix the masses (inner masses unequal, floor one) and `p = rho sqrt(K)/|L|`. Let `0 < d <= d0`,
`y = p^(-3)`, and `0 < a` with the H6 floor `exp(-a y) <= d <= d0`. Use note 184's section:
coordinates `(lambda, t, z)` on `S^1 x [2d, 5d] x R^4`, `z = (u1,u2,phi,v)`, band
`j = t/d in [2,5]`. In note 185's chart put `eps = p d`, `ell = eps^12`, `T = j/ell`, and
`w = P(j)^(-1)(z - z_*)/ell` (a 4-vector normal displacement; written `w`, not `y`, so that it
is not confused with the exponent `y = p^(-3)`). The exact section return is

    x = (lambda, T),  x+ = F(x, w),  w+ = D(T) w + r(x, w),                     (1)

with `D` diagonal, stable entries at most `1 - kappa p^5`, unstable at least its reciprocal,
`kappa` a mass constant, and `r` the four normal rows.

**Lemma (rmax-zero-d-free).** For every integer `N >= 1` there is `C_N`, free of `d`, with

    ||r(x, 0)||_{C^6(lambda,T)} <= C_N p^N   for 0 < p < p0(N),  exp(-a/p^3) <= d <= d0.  (2)

In particular A5 of h41 holds with `C` and `N` free of `d` for the prescribed
`N >= max(M+7, J+65)`. The bound holds for **every** `N` (section 5); the prescribed minimum
is not a restriction. No `d >= p^s` substitute is made.

Write the **exact-minus-normal-form return** in the `(j,z)` chart as

    E = (E_lambda, E_j, E_z) = (exact return) - (normal-form return),           (3)

so `E_j` is the `j`-increment and `E_z` the `z`-error, both on `z = z_*(j)`. The normal-form
return is `(lambda + omega_NF(j), j, Z_NF(j,z))`: `lambda`-free and with **zero** `j`-drift,
and `Z_NF(j, z_*(j)) = z_*(j)` (note 184 section 3; D1). By D4 (section 4), the full vector
`E = (E_lambda, E_j, E_z)` is the object bounded.

## 2. The chart, and why not the literal `j` chart

A5 is a statement about `r`, not about the base map `F`. The literal `j` chart and the
`t/p^12` chart fail h41's **A2** (the base map `F - id`, not `r`): in a chart `T = t/L` the A2
constant is `L p^(-12) d^(-5/2)`, which exceeds any fixed number for `L = d` or `L = p^12`
([j-chart-transform](h4-k2-graph-j-chart-transform.md)). That is a statement about
`d_T omega`, the twist derivative; it does not touch `r(x,0)`. What A5 depends on is the chart
factor `ell^(-1)` (section 4) and the identifier `z_*'(j)` of the base (section 3); both are
fixed below. So the chart is note 185's `ell = eps^12` chart, the same chart the sibling
graph-transform verifies A1 to A6 in; in it A2 to A5 all hold with `d`-free constants and the
range is the full H6 floor.

## 3. The identification `r(x,0) = ell^(-1) P(j)^(-1)( E_z - z_*'(j) E_j + O(E_j^2) )`

The graph point `w = 0` is `z = z_*(j)`. Its image under the exact map (3) is

    (lambda + omega_NF + E_lambda, j + E_j, Z_NF(j, z_*(j)) + E_z)
      = (lambda + omega_NF + E_lambda, j + E_j, z_*(j) + E_z),

using `Z_NF(j, z_*(j)) = z_*(j)`. The image's `j`-coordinate is `j + E_j`, and the chart (1)
measures the normal displacement (in the frame `P`) from the base **at the moved point**, so
the frame is `P(j + E_j)`; replacing it by `P(j)` costs `O(|E_j|)` in the frame, hence
`O(|E_j| |E_z - z_*' E_j| / ell)` in `w+`. That is quadratic: with
`|E_j| <= K eps^{-B} exp(-b0 y)` by D4 and `eps^{-B} exp(-b0 y) -> 0`, it is at most
`K eps^{-B} exp(-b0 y)` up to constants, the same scale as the linear term. Thus

    w+ = ell^(-1) P(j)^(-1) [ z_*(j) + E_z - z_*(j + E_j) ]
       = ell^(-1) P(j)^(-1) [ E_z - z_*'(j) E_j - ½ z_*''(j) E_j^2 - ... ].    (4)

The linear part is exact; the quadratic remainder is `O(E_j^2)` and negligible since
`|E_j| <= ||E|| = O(eps^(-B) exp(-b0 y)) -> 0`. **The identifier is `z_*'(j) = d z_*/d j`**, the **`j`-derivative** of
the base, and it is bounded: D1 gives `z_*(dj)` `d`-free `j`-derivatives, and centred-twist
section 2.2 gives `d z_*/d j = d · (d z_*/d t)` with `d <= 1`, so either reading gives
`|z_*'(j)| <= C`. **What is not used is `d z_*/d t`**: with `|z_*'(j)| = O(1)`, the factor
`d z_*/d t = z_*'(j)/d` would add one `1/d`, and the previous pass's reviewer flagged exactly
this. Here the identifier is the `j`-derivative, so there is no such `1/d` from the base.

Two conventions, one conclusion. If the chart measured the normal displacement from the
**fixed** base `z_*(j)` (the "frozen-base" reading), the shift `z_*(j+E_j) - z_*(j)` would be
absent and `r(x,0) = ell^(-1) P(j)^(-1) E_z`. The sibling graph-transform's A5 does not
display the shift term (it says "`r(x,0)` consists only of the exact restoration error"); its
D4 bounds the whole vector `E`, so its A5 is consistent with either convention. Both readings
give the **same** bound, because `E_j` is a component of the same error vector `E` as `E_z`
(section 5). The base-shift term is therefore kept and shown harmless, rather than dropped.

## 4. The chart transfer, and the single input D4

**Lemma (chart transfer).** Let `R(lambda,j)` be a function on the band with `C^6(lambda,j)`
norm `M_R`, and put `rho(lambda,T) = ell^(-1) R(lambda, ell T)`. Then

    ||rho||_{C^6(lambda,T)} <= C_6 ell^(-1) M_R,   C_6 a fixed integer constant.   (5)

**Proof.** Value: `|rho| = ell^(-1)|R| <= ell^(-1) M_R`. `D_lambda^b rho = ell^(-1) D_lambda^b R`.
`D_T rho = ell^(-1)[ell D_j R] = D_j R`, so `|D_T rho| <= M_R`; in general `D_T^a rho =
ell^(a-1) D_j^a R`, and `ell <= 1` gives `ell^(a-1) <= 1`. Mixed `D_lambda^b D_T^a` obey the
same. Max over orders `<= 6` gives (5). QED (chain rule; textbook).

**Corollary (the whole bound).** Apply (5) with `R = E_z - z_*'(j) E_j`, a mass-only linear
combination of the components of `E` of (3); by D1 and (4) its `C^6(lambda,j)` norm is at most
`C M`, where `M = ||E||_{C^8(lambda,j,z)}`. So

    ||r(.,0)||_{C^6(lambda,T)} <= C_6' ell^(-1) M = C_6' eps^(-12) M.             (6)

The chart contributes **exactly one** `ell^(-1) = eps^(-12) = p^(-12) d^(-12)`; the
`T`-derivatives do not add to it (they reduce). Program:
`the_chart_value_contributes_exactly_one_factor_ell_inverse`,
`a_chart_derivative_of_order_a_has_ell_exponent_a_minus_one`,
`ell_inverse_carries_exactly_twelve_powers_of_d`.

**The single input.**

> **D4 (restoration estimate).** There are constants `K, B, b0`, **free of `d`**, with
> `B >= 0`, `b0 > 0`, such that the exact-minus-normal-form error (3) has `C^8(j,z)` norm

    ||E||_{C^8(j,z)} <= K eps^(-B) exp(-b0 y),   y = p^(-3),   eps = p d,            (7)

> uniformly for `0 < p < p0` and `exp(-a y) <= d <= d0`.

D4 is **exactly** the restoration estimate of the sibling graph-transform's D4 and of note 185
(6) ("in `j,z` coordinates ... `C eps^(-B) exp(-b0/p^3)`"). Its two read sources are: the
`theta`-clock estimate of [centered-twist](h4-k2-graph-centered-twist.md) section 2.4 (from
**ROWS**), and Theorem A of
[nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) (from
**CH-lambda**). Both give `K, B, b0` free of `d`.

## 5. The exponent: a fixed integer `B+12`, and the units resolved

**Theorem.** D4 implies the lemma. Combining (6) and (7),

    ||r(.,0)||_{C^6} <= C_6' K eps^(-(B+12)) exp(-b0 y)
                     = C_6' K p^(-(B+12)) d^(-(B+12)) exp(-b0 y).                 (8)

On the floor `d >= exp(-a y)`, `d^(-(B+12)) <= exp(a(B+12) y)`, so

    ||r(.,0)||_{C^6} <= C_6' K p^(-(B+12)) exp(-(b0 - a(B+12)) y).                (9)

So D4 gives (2) whenever `b0 > a(B+12)`. Program:
`the_net_d_exponent_is_the_fixed_integer_B_plus_twelve`,
`the_net_exponent_is_b0_minus_a_times_B_plus_twelve`,
`the_margin_is_positive_exactly_when_a_times_B_plus_twelve_is_below_b0`.

**The units resolved (closes the I2 dispute and the killed pass's `+1`).** The killed third
pass wrote `E_j = Δt/d` with an explicit extra `d^(-1)` on top of `eps^(-B)`, obtaining
`eps^(-(B+13))`, and left open whether the twist correction is `O(p^4)` or `O(p^4/d)`. The
resolution is that **the `d`-power of `E_j` is already inside the fixed `B`**: D4 (7) bounds the
**vector** `E = (E_lambda, E_j, E_z)` in the `(j,z)` chart, so `E_j` is one of its components
and `|E_j| <= ||E|| <= K eps^(-B) exp`. Note 185 section 3's sharper `Δ t = O(p^-5 exp)` gives
`E_j = Δ t/d = O(p^-5 exp/d)`; since `d^(-1) <= d^(-B)` for `d <= 1` and `B >= 1`, this is
**contained** in `eps^(-B) exp` with `B = 5`. There is no `d^(-1)` **on top of** `eps^(-B)`.
Hence the net exponent is the fixed integer `B+12`, and the killed pass's `+1` was a double
count. This is immaterial to every verdict anyway: `B+12` and `B+13` are both fixed integers,
and the margin/cutoff below covers either (program:
`the_net_d_exponent_is_the_fixed_integer_B_plus_twelve`,
`the_cutoff_covers_the_drift_shifted_exponent`).

**The margin is not an extra input.** D4 is exactly note 185 (6), so the `B` of (7) **is**
the note's loss exponent `B_H`; this is an identification, not an independent read. Note 185
section 5's cutoff is `a(B_H + J + 10) < b0`, with `J >= 7` a fixed budget. Taking
`B = B_H`: `B + 12 = B_H + 12 < B_H + J + 10` since `J >= 7 > 2`, so
`a(B+12) < a(B_H + J + 10) < b0`. Program: `the_h6_cutoff_covers_the_margin_when_j_exceeds_two`,
`the_cutoff_makes_the_margin_positive`. The H6 cutoff already supplies the margin; no new
condition on `a` is introduced from without — `a` is free in H6.

**No growing exponent.** Every bound in the construction has the form
`C p^alpha d^beta exp(-gamma/p^3)` with `alpha, beta, gamma` fixed, so the `d`-exponent of
`r(x,0)` is the fixed integer `B+12`; no `d^(-N(d))` with `N(d) -> infinity` appears. This is
[uniformity-decision](h4-k2-graph-uniformity-decision.md) Theorem 1 (branch (B) empty),
re-grounded on (4) and (8); it does not use D4 beyond (8). Program:
`the_d_exponent_is_the_fixed_integer_B_plus_twelve`.

**Exp beats the power.** With `beta = b0 - a(B+12) > 0`, `y = p^(-3)`, for every integer `N`
there is `C_N = C_6' K r! beta^(-r)`, `r = ceil((B+12)/3) + N + 1`, free of `d`, with
`C_6' K p^(-(B+12)) exp(-beta y) <= C_N p^N`, since `p^(-(B+12)) = y^((B+12)/3)` is absorbed by
`exp(beta y) >= (beta y)^r / r!`. Program:
`exp_beats_every_fixed_power_given_a_positive_net_exponent`. This is J-rate.

## 6. The obstruction: the finite-order route fails, and A5 needs `b0 > 0` under D4

Section 5 rests on the **exponential** form (7). This section shows the exponent is not
decorative: no pure-power route works, and A5 needs the exponential (positive-rate)
restoration form.

**The finite-order route.** The finite-order normal form of note 183 (1) is

    E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n),   I = sqrt(a),              (10)

the remainder `O(p^n)` for any preassigned finite `n`, from finitely many time-one maps on a
fixed domain. Its error is `lambda`-free to order `p^n`, so the residual **vector** (3) is
`O(p^m)` in `C^0`, `m = m(n)` fixed, `m -> infinity` as `n -> infinity`. Because D4 is stated
in the **`(j,z)` chart**, this is the **`j`-increment directly** (there is no extra `1/d` from
`j = t/d`): `E_j = O(p^m)`, alongside `E_z = O(p^m)`. Hence by (4)–(6),

    ||r(.,0)|| <= C ell^(-1) O(p^m) = C p^(m-12) d^(-12).                          (11)

At the floor `d = exp(-a y)` this is `C p^(m-12) exp(12 a y) = C p^(m-12) exp(12 a/p^3)`,
which **diverges** along the floor, for every fixed `m`. So no finite order `n` makes A5 hold:

> **Obstruction (method).** If the restoration error is a pure power of `p` (in particular for
> every finite-order note-183 normal form), then `r(x,0) >= c p^(m-12) d^(-12) -> infinity`
> along the floor `d = exp(-a/p^3)`. Hence **A5 fails for every fixed `N`.** The exponential
> form (7) is therefore **necessary for this chart**: no pure-power restoration can give A5.
> The obstruction does not rule out some other, non-D4 form; that classification is open.

Program: `a_polynomial_restoration_error_diverges_along_the_floor`,
`the_relative_drift_carries_one_over_d`. The `d^(-12)` is the chart `ell^(-1)`; enlarging the
order `n` does not remove it. (The killed pass wrote `d^(-13)` from a stray `d^(-1)`; the
correct exponent is `d^(-12)` by section 5, and the divergence conclusion is unchanged.)

**The two directions inside the D4 form.** By section 5, D4 with `b0 > 0` gives A5. And
if the rate degenerates to `b0 = 0` (the physical `chi` clock: nf-chart section 7,
uniformity-decision section 6(a): `b0_chi = c d^(3/2) -> 0`, below one averaging step on the
floor), the restoration error is only `C eps^(-B)`, and (8) reads
`||r(.,0)|| <= C eps^(-(B+12))`, a **fixed** power `d^(-(B+12))`, which is not `o(p^N)`. Hence,
**for an error of the D4 form**,

> **A5 holds (for the H6 range, up to fixed powers of `1/eps`) if and only if D4's rate `b0` is
> bounded below by a positive mass constant.**

This is a statement about the rate **in the exponential form**, not a dichotomy for every
conceivable exact return. The one other route examined is a finite-order (pure `p`-power)
restoration, and the obstruction above shows it fails A5. What is **not** shown is that every
exact return has either the D4 form or a pure power form; that classification is open, and it
is why the lemma stays conditional. This matches the decision of
[uniformity-decision](h4-k2-graph-uniformity-decision.md) Theorem 3, obtained here directly from
the identification (4) rather than through a chart ledger; it does not need the full trichotomy
(the growing-exponent branch (B) is empty by Theorem 1).

**A5 needs the mean drift, not only the oscillatory part.** The normal form is `lambda`-free
with **zero** `j`-drift. Area preservation forces the drift of a `lambda`-free normal-form map
to be **constant**, not zero ([exp-small-drift](r3-k2-graph-exp-small-drift-in-nf-chart.md)
section 4). So D4 is not a consequence of the oscillatory smallness alone: its `E_j` component
includes the **mean** action drift, which note 185 section 3 states is `O(p^-5 exp(-b0/p^3))`
(no `d`). This is the substance the task calls "the needed relative drift". No route that bounds
only the oscillatory part can give A5.

**Consequences for the parent.** This is *the* place the floor matters (h64 section 4(ii)).
Since the implication holds and branch (B) is empty, `S4(EXCL)` must keep its **fixed-power**
form (`C p^K eps^(-Q)`, `Q` fixed), beaten by `exp(-b0/p^3)` under `a(B+J+10) < b0`; it must
**not** be restated with growing powers `d^(-N(d))`. If the true rate degenerates, the honest
outcome is (C): the graph exists for each `d` with a fixed power of `1/d`, and the node is not
closed — but the obstruction is in the **rate**, not in the identification.

## 7. What is shown, what is not

**Shown (program: scalar identities and exponent arithmetic only, no dynamics):**

* the identification (4) (`residual_at_zero_is_the_row_error_over_ell`), `ell = eps^12`,
  `ell^(-1) = p^(-12) d^(-12)` (`ell_is_eps_to_the_twelve_and_at_most_one`);
* the chart transfer (5): one factor `ell^(-1)`, `T`-derivative exponent `a-1 >= 0`
  (`the_chart_value_contributes_exactly_one_factor_ell_inverse`,
  `a_chart_derivative_of_order_a_has_ell_exponent_a_minus_one`);
* the exponent (8), (9) and the margin
  (`the_net_d_exponent_is_the_fixed_integer_B_plus_twelve`,
  `the_net_exponent_is_b0_minus_a_times_B_plus_twelve`,
  `the_margin_is_positive_exactly_when_a_times_B_plus_twelve_is_below_b0`);
* the cutoff `a(B_H+J+10) < b0`, `J >= 7`, covers the margin and the `+1`-shifted exponent
  (`the_h6_cutoff_covers_the_margin_when_j_exceeds_two`, `the_cutoff_makes_the_margin_positive`,
  `the_cutoff_covers_the_drift_shifted_exponent`);
* the fixed-`d`-exponent mechanism and `exp`-beats-power
  (`the_d_exponent_is_the_fixed_integer_B_plus_twelve`,
  `exp_beats_every_fixed_power_given_a_positive_net_exponent`);
* the obstruction (11): `d^(-12)` is the chart factor, a polynomial `E_j` diverges
  (`a_polynomial_restoration_error_diverges_along_the_floor`,
  `the_relative_drift_carries_one_over_d`).

**Not shown (named `sorry`, `--sorries`):**

* **J-D4** (7): the d-free restoration estimate, `K, B, b0` free of `d`, `b0 > 0`. The one
  input of substance (section 4). Supplied by centred-twist section 2.4 (from **ROWS**) or by
  nf-chart Theorem A (from **CH-lambda**); both conditional.
* **J-id** (4): the identification (section 3). Hand.
* **J-chart**: note 185 section 5's chart (section 3). Read.
* **J-FIN** (10)–(11): the finite-order drift `O(p^m)`, `m` fixed (section 6). Hand from note
  183 (1).
* **J-rate**: `exp(z) >= z^r/r!` (section 5).

Also not shown: the numerical values of `B, b0, K`, the cutoff `a` (not extracted); the opening
of ROWS (note 183 (2),(5)) and of CH-lambda (`CH_strip`, `CH_rates`, `CH_p_analytic`); a
second-agent check of this argument. The constants `C_N` are not computed and are not claimed
sharp. **Not strict closure:** one open dynamical input, itself resting on two open physical
inputs, and no independent check. No conclusion is weakened to hide that fact.

## 8. Run

    uv run totum three_bodies/leaves/h4-k2-graph-rmax-zero-d-free.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k2-graph-rmax-zero-d-free.totum.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-rmax-zero-d-free.totum.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-rmax-zero-d-free.totum.py

`--sorries` lists exactly five gaps, in this order: `J-D4` (the one input of substance),
`J-id` (the identification), `J-chart` (note 185 section 5's chart), `J-FIN` (the finite-order
drift `O(p^m)`), and `J-rate` (`exp(z) >= z^r/r!`). The program checks scalar identities and
exponent arithmetic only; it proves no dynamics and no analysis. No float run is used.
Full-repository tests and `general_theorem --sorries` belong to the final judge.

The exact outputs are:

    A5: r=ell^-1(E_z-z' E_j) <= C K eps^-(B+12) exp(-(b0-a(B+12))/p^3): d-uniform O(p^N)
    three_bodies/leaves/h4-k2-graph-rmax-zero-d-free.totum.py: not finished (18 theorems; resting 1 on sorry, 17 on assumptions)

(the first line is the `@main` summary). `ruff check` reports "All checks passed!" and
`ruff format --check` reports "1 file already formatted". The markdown is under the
500-line limit.
