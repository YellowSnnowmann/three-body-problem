# r2-g5-scale-factors-frozen

Round 2 leaf. It serves G5-p4-terms (kind: computation) and is J5 of
[h23-outer-eccentricity-drift](h23-outer-eccentricity-drift.md).
Program: [r2-g5-scale-factors-frozen.chem.py](r2-g5-scale-factors-frozen.chem.py).

## Verdict

**proved-conditional.** The claim is true, with one correction to how it
is written (section 6). From five stated estimates on the flow of the
slow vector (A1 to A5), I prove with explicit remainders:

    int_0^{2 pi} W x y S dtheta = 2 pi nu p^4 S0 M0 + O(p^5),
    M0 = mean(x y W0 O0 + x^3 F/3 - y^3 G/3) = -5 X Y1/32,

so the mean of (3) is `5 nu p^4 X Y1/16 + O(p^5)`. The variation of the
scale factors through C, H, l^2 contributes **zero at order p^4**, and
at most O(p^6) in total. The O(p^5) is caused by the remainders of
(A1) and (A5), not by the scale factors. The Taylor step and the
estimates are a hand proof (named `sorry`, H2). The algebra is
checked by chemlean. No claim is weakened.

## Joins made by reading (no program checks them)

* **H1.** The estimates (A1) to (A6) of section 1. They are the inputs
  R1, R2 of [h23-torque-integration-by-parts](h23-torque-integration-by-parts.md)
  (leaves H21, H22), restated here. I take them as hypotheses. None is
  re-proved.
* **H2.** The Taylor expansion with integral remainder and the integral
  estimates of sections 3 to 5. A hand proof, written in full below,
  not machine checked.
* **H3.** That the integrand of (3) is `W x y S(zeta)` with S a smooth
  function of zeta *exactly*, up to the H24 terms. This is how (3) is
  written in note 183. This leaf does not show that the true
  `dC/dtheta` equals `-2 a0 p^3 W x y S` minus the H24 terms (section 7).

## Sources, and whether they were read

* [h23-outer-eccentricity-drift.md](h23-outer-eccentricity-drift.md)
  sections 5 and 7: read in full.
* [Note 183](../notes/183-b-polar-torque.md) sections 2 and 3 and
  equations (3), (4): read.
* [h23-torque-integration-by-parts.md](h23-torque-integration-by-parts.md):
  read steps 1 to 6 and R1 to R4. I use its F, G, O0 and the value 5/16.
  I do not use its step 4 (the running integral in H).
* Textbook only, quoted from memory: Taylor's formula with integral
  remainder, the fundamental theorem of calculus. Nothing depends on a
  paper.
* A float run (section 8) is evidence, not proof.

## 1. Setting and hypotheses

Units, `a0 = 3 gamma/(4 sqrt K)`, `nu`, `rho = gamma/(K nu)`,
`sigma = nu sqrt K/(2 gamma)`, `Q = H^2/K`, `W = 1 + X x + Y1 y` are as
in note 183. Write `h = log H`. A circuit is `theta in [0, 2 pi]`. Write
`zeta = (X, Y1, h, C, c, ...)`, `zeta0 = zeta(0)`, `Df(theta) = f(theta) - f(0)`.
The constants M depend on the compact band only, and p is in
`(0, p0]` with `p0` small. The quantities `a` (so `a^2`), `|L|`, `K`,
`rho` are constants of the flow (leaf H21). Define

    S = S~ / (1 - Omega),
    S~(C, h, c) = a^2 (1 + C e^(-h)/rho) (1 - c^2) K^(3/2) p^(-3) e^(-3h).

This is the scale factor of (3): `(p^2 Q)^(-3/2) = K^(3/2) p^(-3) e^(-3h)`
and `l^2 = 1 - c^2`. S does not depend on X, Y1 or u. Hypotheses on the
band, for `theta in [0, 2 pi]`:

* **(A1)** `|X' - nu p^4 F| <= M p^5` and `|Y1' - nu p^4 G| <= M p^5`,
  with F, G the polynomials of note 183 section 3 in `(x, y, X, Y1)`.
  They are bounded and Lipschitz (constant M) on the band.
* **(A2)** `C' = -2 a0 p^3 W x y (1 + eps)`, `|eps| <= M p^2`.
  Here eps may depend on anything. Only its size is used.
* **(A3)** `h' = (3 nu/2) p^4 W x y + r_h`, `|r_h| <= M p^6`.
* **(A4)** `|s|' = O(p^7)` (the note's hand join) and `|s| = 1 + O(p^2)`.
  Then `c' = C' (1 + O(p^2)) + O(p^7)`, shown in section 2.
* **(A5)** `Omega = nu p^4 O0(theta; X, Y1) + r_Omega`, `|r_Omega| <= M p^5`,
  with `O0 = -3 W x^2/4`.
* **(A6)** (size of the scale factor at the section) `S~0 = 1 + O(p^2)`:
  from `a^2 = 1 + O(p^2)`, `C e^(-h)/rho = O(p^2)`, `c^2 = O(p^2)`,
  `p^2 Q = 1 + O(p^2)`. Also `|C|, |c| <= M p` and `e^(-h) <= M p`.

## 2. The scalar c follows C (exact identity, then a bound)

From `L = s + rho h` and `s . h = |s| H c`:
`|L|^2 = |s|^2 + 2 rho |s| H c + rho^2 H^2`, so

    C = (|s|^2 - 1)/(2 rho H) + |s| c.

(The program checks this identity.) Differentiate. The first term has
derivative `|s| |s|'/(rho H) - (|s|^2 - 1) h'/(2 rho H)`. By (A4), (A3)
and `1/H = O(p)`, `|s|^2 - 1 = O(p^2)` it is `O(p^8) + O(p^2 p^4 p)
= O(p^7)`. Hence `c' = (C' - O(p^7) - c |s|')/|s| = C' (1 + O(p^2)) + O(p^7)`.
With `|C'| <= M p^3` this gives `c' = C' + O(p^5)`.

## 3. Displacements over one circuit

**Crude bounds.** From (A1), (A2), (A3), section 2, and the boundedness
of F, G: `|DX|, |DY1| <= M p^4`, `|DC| <= M p^3`, `|Dh| <= M p^4`,
`|Dc| <= M p^3`. In particular `W = W0 + O(p^4)` with `W0 = 1 + X0 x + Y0 y`
(here `Y0 = Y1(0)`), and zeta stays in a slightly larger band for small p.

**Frozen primitives.** `P(theta) = int_0^theta W0 x y = y^2/2 - X0 x^3/3 + Y0 y^3/3`.
`Fh(theta) = int_0^theta F(t; X0, Y0) dt`, and `Gh` likewise.
P is a trigonometric polynomial, so `P(2 pi) = P(0) = 0`. This is the
fact "the mean of `W0 x y` is zero for all X0, Y0", from
`int x y = int x^2 y = int x y^2 = 0` (each odd under `y -> -y` or
`x -> -x`; the program checks the means with exact moments).
Also `int F = int G = 0` (program), so `Fh(2 pi) = 0` and Fh, Gh are
periodic.

**Step 3a (X, Y1).** In `X(theta) - X0 = int X'`, replace X' by `nu p^4 F`
at the section values. The error is `<= 2 pi M p^5` from (A1), plus
`nu p^4 * Lip * (|DX| + |DY1|) * 2 pi <= M p^8`. So

    DX = nu p^4 Fh + rho_X,  DY1 = nu p^4 Gh + rho_Y,  |rho_X|, |rho_Y| <= M p^5,

and `DW = x DX + y DY1 = nu p^4 (x Fh + y Gh) + rho_W`, `|rho_W| <= M p^5`.

**Step 3b (C, h, c).** `W x y = W0 x y + DW x y` and `DW = O(p^4)`, so by (A2)

    DC = -2 a0 p^3 P(theta) + rho_C,
    |rho_C| <= p^3 (M p^4 + M p^2) 2 pi <= M p^5.

By (A3), `Dh = (3 nu/2) p^4 P + rho_h`, `|rho_h| <= M p^6` (the `DW` part
costs `p^8`). By section 2, `Dc = -2 a0 p^3 P + rho_c`, `|rho_c| <= M p^5`.

## 4. Taylor expansion of S~ with integral remainder

For a smooth function f of `u = (C, h, c)` along the segment from
`u0` to `u(theta)`,

    f(u) = f(u0) + grad f(u0) . Du + int_0^1 (1 - s) D^2 f(u0 + s Du)[Du, Du] ds,

so the remainder is at most `(1/2) sup |D^2 f| |Du|^2` (sup over the
segment). With `E = e^(-h)`:

    d_C S~ = a^2 (E/rho)(1 - c^2) K^(3/2) p^(-3) E^3        = O(p),
    d_h S~ = -3 S~ - a^2 (C E/rho)(1 - c^2) K^(3/2) p^(-3) E^3  = O(1),
    d_c S~ = -2 c a^2 (1 + C E/rho) K^(3/2) p^(-3) E^3      = O(p).

Here `p^(-3) E^3 = O(1)`, because `E = 1/H = p/sqrt K (1 + O(p))`. The
second derivatives have sizes (powers of p)

    CC: 0 (S~ is linear in C),  hh: O(1),  cc: O(1),
    Ch: O(p),  Cc: O(p^2),  hc: O(p).

The order table (program, theorem
`every_first_order_taylor_term_is_p4_and_every_second_order_term_is_p6_or_smaller`):
the first order products are `p * p^3 = p^4`, `1 * p^4 = p^4`,
`p * p^3 = p^4`; the second order products are at least
`p^0 * (p^3)^2 = p^6` (cc), and `p^8` or smaller for hh, Ch, Cc, hc.
Hence

    S~(theta) = S~0 + d_C S~0 DC + d_h S~0 Dh + d_c S~0 Dc + R,   |R| <= M p^6.

Insert section 3b. The `rho` parts of the displacements cost at most
`p * p^5 = p^6`, `1 * p^6`, `p * p^5` respectively. So

    S~(theta) = S~0 + p^4 s1 P(theta) + R1,   |R1| <= M p^6,
    s1 = p^(-4) [ -2 a0 p^3 (d_C S~0 + d_c S~0) + (3 nu/2) p^4 d_h S~0 ].

`s1` is a **constant of the circuit** (it depends on `zeta0` and p only)
and `|s1| <= M`. This is the point of the lemma: three different
variables move, with different rates and different signs, and every
one of them is a constant multiple of the same function P.

**The Omega factor.** `1/(1 - Omega) = 1 + Omega + Omega^2/(1 - Omega)`
(the program checks this identity), and `Omega^2 = O(p^8)`. By (A5), and
because `O0(theta; X, Y1)` differs from `O0(theta; X0, Y0)` by `O(p^4)`
(Lipschitz in the band, crude bounds of section 3),
`1/(1 - Omega) = 1 + nu p^4 O0(theta) + rho_Omega`, `|rho_Omega| <= M p^5`,
where from here `O0(theta) := O0(theta; X0, Y0)`.

**Product.** `S = S~/(1 - Omega)` with `S~ - S~0 = O(p^4)`:

    S(theta) = S~0 + p^4 s1 P(theta) + nu p^4 S~0 O0(theta) + E,   |E| <= M p^5.   (*)

(The cross term is `O(p^4 * p^4)`, and `S~0 rho_Omega` is `O(p^5)`.)

## 5. The integral

Let `I = int_0^{2 pi} W x y S dtheta`, `W = W0 + DW`. Insert (*):

1. `int W0 x y S~0 = S~0 * 0 = 0` (the frozen mean).
2. `int W0 x y p^4 s1 P = p^4 s1 int P' P = p^4 s1 [P^2/2]_0^{2 pi} = 0`,
   because `P' = W0 x y` and `P(2 pi) = P(0)`. **This is the claim of
   the task.** It is exact, not only O(p^5). (Program: `mean(P' P) = 0`,
   and any multiple kappa of it leaves the value 5/16.)
3. `int W0 x y nu p^4 S~0 O0 = nu p^4 S~0 int x y W0 O0`.
4. `int W0 x y E` is at most `2 pi M p^5` in size.
5. The `DW` terms. `DW (S - S~0) x y = O(p^4 * p^4)`. And
   `S~0 int DW x y = S~0 nu p^4 int x y (x Fh + y Gh) + O(p^5)`.
   By parts with `d(-x^3/3) = x^2 y dtheta` and `d(y^3/3) = x y^2 dtheta`:
   `int x^2 y Fh = [-x^3 Fh/3] + int x^3 F/3 = int x^3 F/3`, since
   `x = 1` at both ends and `Fh(2 pi) = Fh(0) = 0`; and
   `int x y^2 Gh = [y^3 Gh/3] - int y^3 G/3 = -int y^3 G/3`, since
   `y = 0` at both ends. So item 5 is
   `S~0 nu p^4 int (x^3 F/3 - y^3 G/3) + O(p^5)`.

Add 1 to 5:

    I = nu p^4 S~0 int [ x y W0 O0 + x^3 F/3 - y^3 G/3 ] dtheta + O(p^5)
      = 2 pi nu p^4 S~0 M0 + O(p^5).

The program computes `-2 M0 = 5 X Y1/16` with exact circle moments
(theorem `equation_four_by_parts_gives_five_X_Y_over_sixteen`). With
`S~0 = 1 + O(p^2)` (A6), the product `S~0 M0` differs from `M0` by
`O(p^2)`, and

    (1/(2 pi)) int (-2 x y W S) dtheta = 5 nu p^4 X0 Y0/16 + O(p^5).    QED

Every constant in the O(p^5) is explicit in M of (A1) to (A6).
The O(p^5) comes only from: `rho_X, rho_Y` (A1, via `rho_W`),
`rho_Omega` (A5), and item 4. The scale factors contribute `O(p^6)`.

## 6. What changes in the statement as given

1. "`S(theta) = S(0) + p^4 s1 P(theta) + O(p^5)`" is not right as
   written. S also contains `1/(1 - Omega)`, whose variation
   `nu p^4 (O0(theta) - O0(0))` is **not** a multiple of P. The right
   form is (*): the variation of `S~` (through C, H, l^2) is `p^4 s1 P`,
   and the Omega variation is the separate term that (4) already
   counts. The conclusion is unchanged.
2. P must be built with the frozen `W0` (values X0, Y0 at the section).
   With the moving W it is not a function of theta alone, and the
   exact `int P' P = 0` fails by `O(p^4)`, which would be `p^8`. Harmless,
   but the exactness in item 2 uses the frozen P.
3. "The variation of S through C, H, l^2 contributes ZERO at order p^4"
   is true and sharper: it contributes `O(p^6)` after the zero.
4. "The whole p^4 in (4) comes from W's X, Y1 variation and Omega" is
   true and exact: the three summands of `M0` are the three terms of
   step 5 (items 3 and 5).
5. The claim needs only a **bounded gradient and Hessian of S~** and the
   displacement sizes. It does not need S to satisfy any
   differential equation, nor the O(p^8) remainder for `dC/dtheta`
   that J5 of h23 asked for. See section 7 for what that does leave.

## 7. What is not shown here, exactly

* (A1) to (A5) are the inputs R1, R2 (leaves H21, H22) as used in
  [h23-torque-integration-by-parts.md](h23-torque-integration-by-parts.md).
  H22's correction 1 gives a **genuine** `p^5` term in `d(X, Y1)/dtheta`,
  namely `-2 a0 p^5 v W x^2 (Y1, -X)`. It sits inside (A1), so it
  contributes to the O(p^5) of the conclusion. This leaf does not show
  that it vanishes. Nothing here claims it does.
* Whether the true `dC/dtheta` equals `-2 a0 p^3 W x y S(zeta)` plus
  the H24 terms plus a remainder of order `p^8` (H3). The h23 leaf
  said "the remainder in `dC/dtheta` must be O(p^8)". After this leaf,
  the correct statement of what is needed is: *the circular quadrupole
  torque has the exact form `-2 a0 p^3 W x y S(zeta)`, with S the
  smooth function above*. The non-circular, octupole and hexadecapole
  torques (relative p^4, so p^7 in `dC/dtheta`) are the three H24 terms
  of note 183 (5) and are not treated. That the rest is `O(p^8)` is
  a statement for H24 and J3 of h23, still open.
* The hand join of note 183: `|s|` changes by `O(p^7)` over a circuit
  (A4). It only enters section 2, through `c' = C' + O(p^5)`. Even
  `|s|' = O(p^5)` would give that bound, so the lemma does not depend
  on the sharp O(p^7).

## 8. Float evidence (not a proof)

A fourth order Runge-Kutta run integrates the model flow with
`X' = nu p^4 F`, `Y1' = nu p^4 G`, `h'` as in (A3), `C' = c' = -2 a0 p^3 W x y S`
and the exact S of section 1 (`Omega = nu p^4 O0`), with `nu = 0.2`,
`gamma = 1`, `X0 = 0.3`, `Y0 = 0.4`, 20000 steps. Residual
`I - (-5 pi nu p^4 X0 Y0/16)`, divided by `p^4`:

    p = 0.4:  -2.3e-4     p = 0.2:  -2.9e-5     p = 0.1:  -5.3e-6

It shrinks by a factor 8 then 5.4 per halving of p. A clean `O(p^2)`
law (the factor `S~0 = 1 + O(p^2)`) would give 4, so the data are
only roughly consistent with it: the run is too coarse to fix the rate,
and I do not read an exponent off it. What it does show is that the
residual is small and falls with p. In this model the remainders
of (A1) and (A5) are zero, so only the scale factors and the integral
decomposition are tested. It does not test the hypotheses against the
real three-body flow.

## 9. Smaller statements this reduces to

1. (H1) The estimates (A1) to (A6) and `S~0 = 1 + O(p^2)` with
   explicit M on the band (H21 and H22 leaves).
2. (H3) The exact form of the circular torque as `-2 a0 p^3 W x y S(zeta)`,
   with the remainder after it of H24 type plus `O(p^8)`.
3. (G5 next step) The next-order p^5 term of the circuit integral:
   it is fed only by `rho_X, rho_Y, rho_Omega` and item 4. It is not
   zero by this lemma.

`uv run chemlean` reports: not finished. `--sorries` lists exactly
H1 and H2, the two hand statements above. All algebra of sections 2, 3,
4 (order table) and 5 is checked.
