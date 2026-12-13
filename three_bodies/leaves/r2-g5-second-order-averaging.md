# R2-G5. Second order averaging in H21 and its share of D0 C

Round 2 leaf, serves G5-p4-terms. Kind: computation.
Program: [r2-g5-second-order-averaging.chem.py](r2-g5-second-order-averaging.chem.py).

**Status: proved-conditional, with a corrected statement.** The order counts are shown
and checked on a toy in exact arithmetic. The estimates with explicit constants are shown
by hand from seven stated hypotheses (Q1 to Q7). Those hypotheses are the input of the H21
leaf (J2, J3) and of note 183, and are not shown here. The task statement is true in
substance, but four details of it are wrong or loose. Section 1 lists them.
The one with the most weight is point (e): the claim is shown in the coordinates of (1);
in the original coordinates it is **not available** (an error of order `p^3` is not excluded,
and is not shown to occur).

## Joins made by reading, and sources

Nothing in the list is checked by a program except what section 8 names.

* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3. **Read, as a statement.**
  Taken from it, not rederived: the normal form (1); the rate `dH/dt = d_theta <Psi>/rho`;
  `dC = -(rho + C/H) dH`; `dchi/dt = H/R^2`; `tau = a0 p^3 chi`; `D0` is the increment
  between sections divided by `2 pi a0 p^3`; the shape of (2). The fourth row of (2),
  `D0 C = p^4 [T + O(p)]`, is the thing this leaf must not spoil.
* [h21-equivariant-normal-form.md](h21-equivariant-normal-form.md). **Read in full.**
  Status proved-conditional. Taken from it: J1 to J3 (setting, weights of the data, the circle
  action), the scheme of its section 3, the facts W1 to W3. Its J4 (Cauchy estimates) is made
  explicit below for two generators, so this leaf **discharges J4 for the part it needs**
  and does not touch J6.
* [h24-slow-row-correction-terms.md](h24-slow-row-correction-terms.md) section 4.
  **Read.** Its item (b) is the sentence this leaf makes quantitative.
* Cauchy's inequality on a polydisc and the Lie series. Textbook, **not read in a source this
  session**. The Cauchy inequality is one line (section 2). Deprit, Arnold-Kozlov-Neishtadt:
  **not read**, and nothing rests on them.

Joins that no program checks:

1. **J-Q.** The real system satisfies Q1 to Q7 (section 2).
2. **J-rate.** The rate facts of note 183 listed above, read as statements.
3. **J-shift.** The shift of the section crossing time (section 5, step 4). Hand argument.
4. **J-D0.** That D0 is applied to the true flow, with the section `theta = 0`, in the
   coordinates of (1).

## 1. The statement, corrected

Task text: (i) first order averaged Hamiltonian is exactly `<Psi>` with no extra `p^3`
term, and the outer frequency enters only `g`; (ii) `R2 = (1/2){g, Psi_osc}` is `O(p^12)`,
its `theta` derivative too, and it contributes `O(p^6)` to `D0 C`; (iii) orders up to 11
are at most `O(p^18)`, and the remainder `O(p^12)` of note 183 contributes `O(p^6)`.

What is true, in order:

* **(a) First order, exact, to all orders in `p^3`.** At order one in `Psi` the mean part of
  the transformed energy is `-<Psi>` exactly, whatever the power of `rho B` that is used.
  The outer term acts only through zero-mean terms `ad_{rho B}^k G` of weight `6 + 3k`.
  The words "the outer frequency enters only g" are loose: it also enters the transformed
  energy through those oscillatory terms. They have zero mean and are removed by the next
  generators. So the claim stands if read as a statement about the mean.
* **(b) Second order: the term is incomplete.** The second order terms are
  `-{<Psi>, g} - (1/2){Psi_osc, g}`, not `(1/2){g, Psi_osc}` alone. The extra term
  `{<Psi>, g}` has the same weight and **zero mean**, so the mean is
  `M2 = (1/2) A{g, Psi_osc}` as stated. Both terms are `O(p^12)`.
* **(c) Rate of C.** The share of the whole weight 12 part (mean and oscillatory) in `D0 C`
  is at most `Gamma p^6`, with `Gamma` explicit (section 5). That is `p^2` relative to `T`
  and one power below the allowed error `p^5`. So the order count passes with margin `p`.
* **(d) Order of the rest.** "Orders up to 11" is ill-posed. Meant: a term of degree `k` in
  `Psi` has weight at least `6k`; degree 3 and up is at least `p^18`. The remainder of
  note 183 (1) is `p^12 D + O(p^n)`; the `p^12 D` part is the weight 12 mean `M2` plus
  its higher-weight tail, and `O(p^n)` gives `O(p^(n-6))` in `D0 C`.
* **(e) Coordinates. Important.** Everything above is for `C` and `D0` read in the
  coordinates of (1), as note 183 says ("all coordinates henceforth refer to (1)"). In the
  original coordinates the claim `D0 C = p^4 [T + O(p)]` is **not shown, and not
  excludable to fail** (section 6; the failure is an upper bound, not shown to occur):
  the original `C` may jitter with the inner phase by `O(p^6)`, so its
  increment between sections has an error of order `p^6 / p^3 = p^3 > p^4`.

## 2. Setting and hypotheses

Write `E = H0 + rho B - Psi` for the energy before the change. `A` is the mean over the
circle action `g_s` of `H0` (J3), `Psi_bar = A Psi`, `Psi_osc = Psi - Psi_bar`. Brackets are
those of H21 (inner bracket 1, outer bracket `p/rho` in scaled variables).

Norms. For `T` a complex tube of polydiscs and `T - d` the points of `T` whose closed
polydisc of radius `d` lies in `T`, `|F|_T` is the sup norm. Cauchy: `|dF/dz_i|_{T-d} <=
|F|_T / d`. Hypotheses, with `p <= p0`, all constants free of `p`:

* **Q1.** Tubes `T0 > T0 - d > ...` are invariant under the circle action `g_s`.
* **Q2.** Bracket constant. `kappa = sum_ij |J_ij|` (outer entries carry `p/rho <= 1`). By
  Cauchy `|{F,G}|_{T-d} <= kappa |F|_T |G|_T / d^2`, and the field of `G` moves a
  coordinate by at most `kappa |G|_T / d` on `T - d`.
* **Q3.** `|Psi|_{T0} <= a p^6`. (This is J2 summed over weights 6 and up.)
* **Q4.** `rho B` has field of size `p^3`: `|{rho B, F}|_{T-d} <= (b p^3 / d) |F|_T`
  (this is W2). The rotation of the outer pair alone about `m` (the derivative `d_theta`)
  satisfies `|d_theta F|_{T-d} <= kappa_theta |F|_T / d`.
* **Q5.** Rates (J-rate): `dH/dt = d_theta F / rho` for a rotation invariant addition `F`
  to the energy. **Hidden join, now named:** it is used for `F = N`, so `N` must be invariant
  under the joint rotation about the angular momentum `m`. This is expected (`Psi`, `H0`, `B`
  are invariant, so every generator and bracket is, and the circle action commutes with the
  rotation), but it is read, not shown here; `dchi/dt >= c_chi p^3`; one circuit has `chi`-length at most `3 pi`;
  `|rho + C/H| <= 2 rho`.
* **Q6.** The real band lies in `T0 - 7 d`.
* **Q7.** Let `w` be all coordinates except the inner longitude. The `w` field of
  `E0 = H0 + rho B - Psi_bar` does not see the longitude and is Lipschitz with constant
  `l p^3` on the tube. The part `R_Psi(w)` of `dC/dchi` due to `Psi_bar` has sup at most
  `c_R p^3` and Lipschitz constant `Lam p^3`.

**Primitive.** For `f` of zero mean along the orbits, with `|f| <= a`, put
`chi f (z) = -(1/2pi) int_0^{2pi} (pi - s) f(g_s z) ds`. Then `d/ds (chi f)(g_s z) = f(g_s z)`
(integrate by parts, the boundary terms cancel because the mean is zero), `A chi f = 0`,
and `|chi f| <= (1/2pi) a int_0^{2pi} |pi - s| ds = (pi/2) a`. So `M = pi/2`, with
**no loss of width**. `|A F| <= |F|`.

**Two facts on the mean.** Both because `g_s` is symplectic and preserves `B` and `Psi_bar`
(they do not see the inner longitude):

* `A{F, rho B} = {A F, rho B}`, so a zero-mean `F` gives `A{F, rho B} = 0`.
* `A{F, Psi_bar} = {A F, Psi_bar}`, so `A{G, Psi_bar} = 0` for zero-mean `G`.

## 3. Proof of (a) and (d), the order counts

Put `Psi -> eps Psi` and expand in `eps`. Take the scheme of H21 section 3: generators
`G_s = chi(Z_s)`, `{H0, G_s} = -Z_s`.

**Degree one.** The `eps^1` part of the energy after step `s` is
`H0 + rho B - Psi_bar + Z_s^{(1)}`, because all brackets of `H0` or `rho B` with a generator of
degree one are of degree one, and brackets of two generators or of `Psi` with a generator
are of degree two. At each step the new `Z` of degree one is `{rho B, G_s}`, which has zero
mean by the first fact. So the mean of the `eps^1` part is `-Psi_bar` at every step, and
nothing is added at any weight. This is (a). It is sharper than H21: it holds with every
power of `p^3`, not only below weight 12. The program checks it up to weight 18 in the
toy: the degree one mean is `mean(u6)` at weight 6 and empty at weights 7 to 18.

**Weights.** Each of `Psi` (weight at least 6), `ad_{rho B}` (adds 3) and a bracket (adds
weights; the outer bracket adds a further `p/rho`) can only raise the weight. A generator
of degree `j` is a combination of degree `j` terms of weight at least `6j`. By induction a
term of degree `k` has weight at least `6k`. So degree 3 and up is `O(p^18)` (d). The
program checks that the degree 3 mean is empty below weight 18, and degree 2 is empty below 12.

**Degree two, the mean.** After the first generator `G` (weight 6, `{H0, G} = Psi_osc`), the
terms of degree two and weight 12 are

    -{Psi_bar, G} - (1/2){Psi_osc, G}.

(Derivation in section 4, formula K2.) The mean of the first is zero by the second fact. So

    M2 = A K2 = (1/2) A{G, Psi_osc}     (weight 12).

This is the claim (b). In the program the weight 12 mean equals `(1/2) mean{Z6, G6}` exactly,
and its inner part equals `-(1/2) d/dI mean(Z6^2)` (an identity by parts in the longitude). In
the toy, `M2 != 0`, so 12 is the true order of the scheme. For the real `Psi` it can vanish
in special cases; no claim is made.

**Where `p^3` first enters the mean.** At degree two and weight 15 (the toy has a nonzero
mean there: four terms). It comes from `{ {rho B, G}, G }` and from `{rho B, G'}`-type terms. It is a relative `p^3`
correction to `M2`, inside the same `p^12 D`. So "no `p^3` term" is true at degree one only.

## 4. Explicit estimates for two generators (the content of J4 here)

Let `A_ := a p^6` (a bound for `|Psi|`), `beta := b p^3`, `g := |G| <= M * 2 A_ = pi A_`.
Put the dimensionless numbers

    r := kappa g / d^2,        t := 2 M beta / d.

Assume **`r <= 1/8` and `t <= 1/8`** (this holds for `p` small, with `p0` depending on
`a, b, kappa, d`). It implies the flow of each generator moves a coordinate by at most
`d` in time one (`kappa g / d <= d`), so the flows map `T - 2d` into `T - d`.

**Step 1.** `G = chi(Psi_osc)`, so `{H0, G} = Psi_osc`. Let `Phi` be its time one map. For `f(u) = E o Phi_u`,
`f(1) = f(0) + f'(0) + int_0^1 (1-u) f''(u) du`, with `f' = {E, G} o Phi_u` and
`{E, G} = Psi_osc + F9 - {Psi, G} =: S`, where `F9 = {rho B, G}`. Hence

    E1 = H0 + rho B - Psi_bar + F9 + K,
    K  = -{Psi, G} + int_0^1 (1-u) {S, G} o Phi_u du.

Weight 9: `F9`, zero mean. Expanding `S`, `K = K2 + K3` with
`K2 = -{Psi_bar, G} - (1/2){Psi_osc, G}` (weight 12) and `K3` of weight at least 15
(`{F9, G}`, 15; the rest at least 18). Bounds, using Q2, Q4:

    |{Psi, G}|          <= r A_                        on T0 - d,
    |F9|                <= (beta/d) g = A_ t           on T0 - d,
    |S|                 <= 2 A_ + A_ t + r A_          on T0 - d,
    |K|                 <= r A_ (2 + t/2 + r/2)        on T0 - 3d.

**Step 2.** `G' = chi(F9)`, `{H0, G'} = -F9`, `|G'| <= M A_ t =: g'`, and `r' := kappa g'/d^2 = r t / 2`.
The same identity gives

    E2 = H0 + rho B - Psi_bar + N,
    N  = K + {rho B, G'} + N',

with `N'` the sum of `-{Psi_bar, G'}`, `{F9, G'}`, `{K, G'}` and the integral term
`int (1-u){S', G'} o Phi'_u du`, `S' = -F9 + {E1 - H0, G'}`. Bounds on `T0 - 6d`:

    |{rho B, G'}| <= A_ t^2 / 2,
    |N'|          <= r' A_ + r' A_ t + r' |K| + (1/2) r' |S'|,
    |S'|          <= A_ t + A_ t^2/2 + r' A_ + r' A_ t + r' |K|.

**Result.** Put `C_N := (4 kappa M a^2 + 2 M^2 a b^2) / d^2`. The leading part of the sum is
exactly `A_ (2 r + t^2/2) = C_N p^12`: the first piece of `C_N` is degree two in `Psi`
(from `K2`), the second is degree one (`{rho B, G'}`, zero mean, weight 12). Under
`r, t <= 1/8` every other term is at most the leading part (checked in exact rationals on a
grid in the program; by hand: the extra terms are at most `r A_ (1/8 + 1/16 + 1/64 + 0.14 + ...)`
and `r A_ <= (2r + t^2/2) A_ / 2`). So

    |N|_{T0-6d} <= 2 C_N p^12,        |d_theta N|_{T0-7d} <= 2 kappa_theta C_N p^12 / d.        (4.1)

That is (ii): the weight 12 part is `O(p^12)` with `d_theta` derivative `O(p^12)`, constant explicit,
one derivative in the outer variables, loss `d` for it. The mean of `N` is the mean of `K`
(the first fact kills `{rho B, G'}`), `|A N| <= 2 (C_N)p^12` and is the `p^12 D` of H21. Its degree
two part is `M2 + O(p^15)`.

The same two steps give the displacement used in section 6: the time one map of `G` moves the
scaled outer variables by `kappa g / d * (p/rho) = O(p^7)`.

## 5. The share of N in D0 C

Decompose, along the true trajectory in the coordinates of (1), the energy as `E0 + N`
with `E0 = H0 + rho B - Psi_bar`. Then `dC/dchi = R_Psi(w) + R_N(z)` with, by `dC = -(rho + C/H) dH`
and `dH/dt = d_theta F / rho` (Q5),

    |R_N| <= ( |rho + C/H| / rho ) |d_theta N| / (dchi/dt) <= 2 * (2 kappa_theta C_N p^12 / d) / (c_chi p^3)
           = 4 kappa_theta C_N p^9 / (c_chi d).

So `dC/dchi` per unit `chi` is `p^3 * (potential / p^6)`: for a weight `w` term it is `p^(w-3)`.
Over one circuit (`chi`-length at most `3 pi`), divided by `2 pi a0 p^3`:

    Step 1.  | D0 C |_N  <=  Gamma p^6,       Gamma = 6 kappa_theta C_N / (a0 c_chi d).

**Step 2. Trajectory term.** `R_Psi` is evaluated on the true `w`, not on the flow `w~` of `E0`
(which is the flow that note 183 section 2 to 3 treat when it says "first omit the remainder").
The `w` equation is `w' = f0(w) + f_N(lam, w)`: `E0` does not see the longitude, so `f0` does
not depend on it, and `f_N` is bounded by the sup over the whole invariant tube. Let
`phi := kappa |N| / d <= 2 kappa C_N p^12 / d` bound `f_N`, and `t_c = 3 pi / (c_chi p^3)` the
circuit time. Gronwall with the Lipschitz constant `l p^3` of Q7 gives

    |w - w~| <= phi t_c e^(l p^3 t_c) = (6 pi kappa C_N / (c_chi d)) e^(3 pi l / c_chi) p^9.

Hand join: this compares `R_Psi` at equal `chi`; the true and the `E0` flows have different
`dchi/dt` and different section crossings, which is absorbed in J-shift and Q7, not shown.
The key point: the Lipschitz constant is `l p^3`, not `O(1)`, because the fast longitude is
not in `w`; so `e^(l p^3 t_c)` is a constant, not `e^(1/p^3)`. Then the change of the `R_Psi`
part is at most `(3 / (2 a0)) Lam |w - w~| = O(p^9)`. (Scaled outer entries move by
`O(p^10)`, matching note 183.)

**Step 3.** The first piece of `D0 C` is that of the flow of `E0`, which is note 183's own
computation `p^4 [T + O(p)]`. So

    D0 C = p^4 [ T + O(p) ] + O(Gamma p^6) + O(p^9)   =   p^4 [ T + O(p) ].

The weight 12 term enters at relative `p^2`, and `p^6 < p^5`: the order count passes, with margin `p`.

**Step 4 (J-shift, hand).** The section is `theta = 0`. The weight 12 term changes
`dtheta/dchi` by `d_H N / rho` over `dchi/dt`: `|d_H N| <= p |N|' = O(p^13)` because `H`
is conjugate to `theta` with `{theta, H} = 1/rho` and `d_H = p d_{(Y' x V')}` in scaled
variables; divided by `p^3` it is `O(p^10)`. So the crossing time and the chi-length of the
circuit change by `O(p^10)`, and `R_Psi = O(p^3)` multiplies it, giving `O(p^13)/p^3 = O(p^10)`
in `D0 C`. Not carried with constants.

**Remark (not needed, not shown).** The bound `p^6` need not be sharp. At leading order the
second order mean `M2` is the mean square of the inner quadrupole oscillation. For a
circular, coplanar inner orbit it depends on the outer angle only through the distance
`R`, and `d_theta` holds `R` fixed (note 183 section 3). If so, `d_theta M2` carries an extra factor
(`c` or `b`, so `p` to `p^2`) and the share of `M2` in `D0 C` would be `O(p^7)` or smaller. A
reader should not use this without a proof. It does not change the verdict.

## 6. The coordinates of (1) and the original ones (point e)

`C` in note 183 is `(|L|^2 - 1 - rho^2 H^2) / (2 rho H)` with `H` the outer angular momentum.
Let `C_old` be that function in the original coordinates and `C_new` in the coordinates of (1).
The change of variables `Phi` moves the scaled outer variables by `O(p^7)` (section 4, and
H21 section 3, "Displacements"). `H = |Y' x V'| / p`, so `H` moves by `O(p^6)`, and
`C_old - C_new = delta C = O(p^6)` (since `dC = -(rho + C/H) dH`). This displacement depends on the
inner longitude: it is generated by `G`, which is purely oscillatory. Then

    D0 C_old = D0 C_new + [ delta C(P z) - delta C(z) ] / (2 pi a0 p^3).

Between two sections the inner longitude changes by about `p^-3` radians, so in general
`delta C (P z) - delta C(z)` is of the size of `delta C`, namely `p^6`, and the last term is
`O(p^3)`. That is larger than `p^4 T`. It is not claimed to be nonzero (it is not shown to be
nonzero for the real `Psi`; the toy outer oscillation is generic), but nothing excludes it.

Consequence for later leaves. Statements about the one circuit map `D0 C = p^4 [T + O(p)]`
are valid for `C_new`. For a barrier argument that needs `C_old` it is enough that the
two differ by `O(p^6)`, a bounded offset much smaller than the barrier width (an order `p^2` or more
smaller than the `p^4 ...` scale of `C`), but **the per circuit monotonicity of `C_old` is not
available**. Any leaf that reads `D0 C_old` per circuit needs a separate proof. The J6 of H21
(analyticity in `p`) is needed for the displacement bound, as H21 says.

## 7. What is proved, what is not

Proved here (by hand, from Q1 to Q7), for the real scheme of H21 section 3 limited to two
generators:

1. (a) the mean at degree one is exactly `-Psi_bar`, to all orders in `p^3`;
2. (b) the weight 12 mean is `(1/2) A{G, Psi_osc}`, and the term `{Psi_bar, G}` is zero mean;
3. (4.1) the weight 12 part of the energy and its `d_theta` derivative are `O(p^12)` with explicit constant `C_N`;
4. (c) the share in `D0 C` is at most `Gamma p^6 + O(p^9)`;
5. (d) degree `k` terms are `O(p^(6k))`;
6. (e) the warning on the original coordinates.

Not proved:

* Q1 to Q7 for the real system (J-Q). In particular the constants `a, b, kappa, kappa_theta,
  l, Lam, c_chi` are not evaluated, so `p0` is not computed. The statement is "there is `p0`
  and constants", with the explicit dependence of section 4.
* The rate facts of note 183 (J-rate), the section shift (J-shift, section 5 step 4).
* The assertion in step 3 that the first piece is `p^4 [T + O(p)]` rests on note 183 and on
  the leaf `h24-slow-row-correction-terms` (itself proved-conditional on a completeness sorry).
  This leaf shows only that weight 12 does not spoil it.
* H21 J6 and the coordinate change (point e).

Everything conditional on H21's open items J4 and J6: **J4 is replaced by section 4 for two
generators** (hypotheses Q1 to Q7 stand in for J2, J3); J6 is still open and only affects section 6.

## 8. What the program checks

[The program](r2-g5-second-order-averaging.chem.py) is in two parts, in exact rationals.

* **A (toy).** The H21 scheme on the toy (inner angle and action, `H0 = I`, outer pair, `B` of weight
  3, `u6` of weight 6), run to weight 18 with the interaction scaled by 1, 2, 3 and split by degree in
  the scale: degree 1 mean is `mean(u6)` at weight 6 and empty above; degree 2 empty below 12 and not
  empty at 12; degree 3 empty below 18; weight 12 mean equals `(1/2) mean{Z6, G6}`; the inner part is
  `-(1/2) d/dI mean(Z6^2)`; generators and their brackets with `B` have zero mean.
* **B (bound chain).** The formulas of section 4 in exact rationals: the leading part is `C_N p^12`
  exactly, and under `r, t <= 1/8` the total is at most twice that on a grid of over a hundred
  parameter points; the exponent count `12 - 3 - 3 = 6 < 5 + 1`. The grid is a test of my
  algebra, not a proof for all parameters; the hand bound in section 4 is the proof.

`chemlean --sorries` lists three items: Q1 to Q7 for the real system, the rate facts of
note 183, the section time shift. They are the joins J-Q, J-rate, J-shift above. The checks do not
show that the toy has the shape of the real system, and do not show Cauchy estimates (section 4 is
by hand).

## 9. Sublemmas

1. `r2-g5.a` Degree one mean is `-Psi_bar` to all orders in `p^3`. Shown (section 3).
2. `r2-g5.b` `M2 = (1/2) A{G, Psi_osc}`. Shown; toy checked.
3. `r2-g5.c` Weight 12 bound (4.1) with constant `C_N`. Shown by hand, given Q1 to Q7.
4. `r2-g5.d` Rate: `|D0 C|_N <= Gamma p^6`, trajectory term `O(p^9)`. Shown by hand, given J-rate.
5. `r2-g5.e` Section shift `O(p^10)`. Hand, no constants.
6. `r2-g5.f` Q1 to Q7 for the real system. Open (J-Q).
7. `r2-g5.g` Whether `d_theta M2` is smaller than `p^12`. Open, not needed.
8. `r2-g5.h` In the original coordinates, `D0 C_old` has an error `O(p^3)` in general. Shown as an upper
   bound only; whether it is attained is open.
