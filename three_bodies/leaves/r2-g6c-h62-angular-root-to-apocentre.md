# r2-g6c-h62: the angular root through the limiting apocentre

Serves H62 of [LEAF_B.md](../../LEAF_B.md). Kind: computation.
Program: [r2-g6c-h62-angular-root-to-apocentre.totum.py](r2-g6c-h62-angular-root-to-apocentre.totum.py)
(16 theorems, 3 named `sorry`, no failure).

**Status: proved-conditional.** (Round 2 adversarial check: sound
with fixes. The proof of the factor `h` in section 5 and the
domain of `u` in HU were repaired. Signed `t < 0`, used by the
"signed neighbourhood" of note 185 s.3, is not covered.) Every step is shown from one input
hypothesis (HU below) and three read joins. The statement is true
as written once two things are made precise: the range of `t`, and
what "smooth" means for `U`. Nothing is false. Section 8 gives the
corrected statement.

## Sources and joins by reading

| Source | Status |
|---|---|
| Note 185 s.3 eqs (3), (4) | read |
| Note 185 s.2 eq (1), the form of `U` | read, **not re-derived** (it is leaf H61) |
| Note 185 s.3 perturbation rates (the `M xi^3` list) | read, not re-derived |
| Note 183 s.2 (frame, `Omega`, `dtheta/dchi = 1 - Omega`) | read in round 1 and here |
| Note 52 (scaled variables, bracket factor `p/rho`) | read only for the scalings; not re-derived |
| Implicit function theorem, Taylor's formula | textbook, used with the hypotheses checked below |

Joins no program checks:

- **J1 (HU).** `U = p^6 xi^3 u`, where `u` depends on `(xi, N, zeta, z, p)`
  (all outer variables, not only `Y`), is `C^k` and bounded with
  its first `k` derivatives uniformly in `p`, on the closed domain
  `|e-1| <= 1/4`, `W >= 0`. Here `k` is the fixed finite number
  in the claim. The leading part is the averaged quadrupole and
  octupole, `Psi = R^-3 (...)`, with `R^-1 = p^2 xi`, so
  `R^-3 = p^6 xi^3`; it depends on `Y` only and is analytic in `xi`. The
  rest is the `O(p^12 xi^3)` remainder of (1), whose derivative
  bounds note 185 states but leaf H61 owns. **Added in round 2
  review:** the contraction in section 3 evaluates `G` at trial
  values `e` with `W = 1 + e cos psi < 0` (at `t = 0`, `psi = pi`
  every `e > 1` does this), outside the physical domain `W >= 0`.
  So HU must also give `u` a `C^k` extension to `W >= -1/8` with
  the same bounds (and to small `t < 0`, since `e0` is then still
  defined). For the multipole part this is automatic (polynomial in
  `xi`); for the remainder it is a Seeley/Whitney extension, an
  extra hand join. The root found is the physical one, since
  `W = W0 w >= 0` below.
- **J2.** The outer energy in the changed variables is exactly
  `B = -K p^2 (1-e^2)/(2 q0)`, with `e = |A|`,
  `A = V x h/K - N`, `H^2 = K q0/p^2`. This is the conic identity
  `|A|^2 = 1 + 2 B H^2/K^2`. The bracket scaling that gives `K`
  here is from note 52, not re-derived.
- **J3.** `q0` is a smooth function of `(p, C, c)` with
  `q0 = 1 + O(p)`. Note 185 s.3 says so by "the spin triangle". Not re-derived.
- **J4.** The rate bounds: the perturbation of `dN/dtime`, `dA/dtime`
  from a term `M xi^3 u` and the frame rate `Omega`. Only their
  exponent counts are checked here (section 6).
- **J5.** `F` is omitted, as the lemma says. With `F` the root
  keeps the same form but `F` depends on the inner longitude
  `lambda`, which is no longer a parameter. That is outside this leaf.

A float run was not used. All numbers are exact algebra.

## 1. Setting

Variables: `t` (fixed on the slow flow when `F` is omitted, since `I`
is conserved then), the angles `psi`, `phi`, `theta = psi + phi`,
the slow vector `z`, the parameter `p in (0, p0]`. With `F` omitted
and `E` exact, put `E = -1/(2 I^2) - p^2 D(t)`. The change of
coordinates gives

    E = -1/(2 I^2) + rho B + U.

Hence `-p^2 D = rho B + U`. Insert J2:

    -p^2 D = -rho K p^2 (1-e^2)/(2 q0) + U
    e^2 = 1 - 2 q0 D/(rho K) - 2 q0 U/(rho K p^2).        (3)

The program checks this step (`energy_identity_gives_e_squared`).
Write `x = q0 D/(rho K)`, `e0 = sqrt(1 - 2x)`. Then (3) reads

    e^2 - e0^2 = - 2 q0 U/(rho K p^2).

## 2. The equation is regular, with `p^4`

By HU, `U = p^6 xi^3 u` and `xi = W/q0`, `W = 1 + e cos psi`.
Therefore

    2 q0 U/(rho K p^2) = p^4 W^3 kappa,
    kappa = 2 u/(rho K q0^2).

The program checks the exponents and the factor
(`potential_term_is_p_fourth_w_cubed`). Since `rho, K` are fixed
and `q0 = 1 + O(p)` (J3), `kappa` is `C^k`, bounded, with bounded
derivatives, **uniformly in `p`**. Note `kappa` depends on `e`
only through `W(e)` and through the `zeta`-slot of `u`.

Define, for `(t, psi, phi, z, p)` in the domain and `e` with
`|e - e0| <= 1/8`,

    G(e) = e^2 - e0^2 + p^4 W(e)^3 kappa(e).

Then

    dG/de = 2 e + p^4 [3 W^2 cos psi kappa + W^3 d kappa/de].

The bracket is `O(1)` by HU. So `|dG/de - 2e| <= C p^4`. Take
`t1` so small that `x <= 1/16` (section 5); then `e0 >= sqrt(7/8) > 7/8`. Then `e >= 3/4`,
and for `p <= p0` small, `dG/de >= 5/4`
(`ift_derivative_in_e_bounded_below`). This is the "derivative in e
bounded below".

## 3. Existence, smoothness, including `t = 0`, `psi = pi`

`G` is `C^k`. At `p^4 = 0` the root is `e = e0`. We need the
root in the ball `|e - e0| <= 1/8`. Use the contraction
`Phi(e) = e - G(e)/(2 e0)`; `Phi'(e) = 1 - dG/de / (2e0) = O(p^4) + O(|e-e0|)`
is at most `1/7 + C p^4 < 1/2` on the ball for small `p0` (so `Phi` is a
contraction mapping the ball into itself); `|Phi(e0)-e0| = |G(e0)|/(2e0) <= C p^4 W^3 <= 1/16`.
So there is a unique root in the ball, and the implicit function
theorem with parameters `(t, psi, phi, z, p)` gives that it is `C^k`
in all of them, with derivative bounds depending only on the
sup norms of the first `k` derivatives of `kappa` and on the lower
bound of `dG/de`. These do not depend on `p`.

Nothing in this uses `W != 0`. The point `t = 0, psi = pi` has
`e0 = 1`, `W0 = 0`, `W = 0`. `G` is smooth there: the factor `W^3`
is a polynomial in `e, cos psi`, and `kappa` is bounded. So the
root passes smoothly through the limiting parabolic apocentre.
This is the only claim "including `t = 0, psi = pi`".

## 4. The estimate `e - e0 = p^4 W^3 g`

From `e^2 - e0^2 = -p^4 W^3 kappa` and `e + e0 >= 1`:

    e - e0 = p^4 W^3 g,    g = - kappa/(e + e0).

`g` is `C^k` and bounded, since `e + e0 >= 3/2` and `kappa` is.
The program checks the inequality `|e-e0| <= |eta|` for `eta = p^4 W^3 kappa`
(`e_difference_from_squares`, both signs). This is the first line of (4).

Remark: `g` is smooth, but `W^3` is not extractable after
differentiation in `t`: `d_t(e-e0) = O(p^4 W^2)` only. The claim says
"`g` smooth bounded", which is true, and nothing more is claimed.

## 5. The second line of (4) and the comparison of `W`

Write `W = 1 + e cos psi = W0 + (e - e0) cos psi`, so
`W = W0 + p^4 W^3 g cos psi` and, with `s = p^4`,

    W (1 - s W^2 g cos psi) = W0                           (checked: w_fixed_point_form)

Put `a = s W^2 g cos psi`. On the domain `W <= 2 + 1/4 + ...`
is bounded, so `|a| <= C p^4 <= 1/4` for small `p0`. Then
`1/(1-a)` lies in `[1 - 2|a|, 1 + 2|a|]`
(`inverse_factor_bound`, `inverse_factor_bound_negative`), so

    W = W0 w,   w = 1/(1 - a),   |w - 1| <= 2|a| <= C p^4 W^2.

Now `W^2 <= (1+2|a|)^2 W0^2 <= 2 W0^2`, giving
`|w - 1| <= C' p^4 W0^2`: this is `W = W0 (1 + O(p^4 W0^2))`.

Smoothness of the factor. (Round 2 correction: the first draft
solved `w = 1 + s' w^3 g cos psi` with `g` "evaluated at `W = W0 w`".
That treats `g` as a function of `W`, which it is not, since
`e = (W-1)/cos psi` fails near `cos psi = 0`, and `w = W/W0` is the
very quotient whose smoothness at `W0 = 0` is in question.) The
argument that avoids both: put `eps = e - e0 = p^4 W0^3 eta` and
`s' = p^4 W0^2`. Then `W = W0 + eps cos psi = W0 (1 + s' eta c)`,
`c = cos psi`, with no division. The equation `G = 0` reads

    eta = - kappa(e0 + eps) (1 + s' eta c)^3 / (2 e0 + eps),   eps = p^4 W0^3 eta,

where `kappa(e0+eps)` is the `C^k` function `kappa` evaluated at
`e = e0 + eps` (its `W` and `zeta` slots follow). The right side is
`C^k` in `eta` and all parameters, `W0 = 1 + e0 cos psi` being a
smooth function of `(t, psi)`. Its `eta`-derivative is `O(p^4)`, so
it is a contraction on `|eta| <= 4 sup|kappa|` and the IFT gives
`eta` `C^k`, bounded, also at `W0 = 0`. By uniqueness in
`|eps| <= 1/8` this is the root of section 3. Then

    W = W0 (1 + p^4 W0^2 h),   h = eta c,   |s' eta c| <= C p^4 <= 1/2,

so `w = W/W0 = 1 + p^4 W0^2 h` is in `[1/2, 2]` and `W >= 0` follows
from `W0 >= 0`. The inequality `|w-1| <= C p^4 W0^2` above is
recovered. The derivative bounds use `W0 = 1+e0 cos psi` smooth with
`d_t W0 = O(1)`. (`g` of section 4 is `eta / (1+s' eta c)^3`.)

Comparison with `t + 1 + cos psi`, for `0 <= t <= t1`. Here we need the
range. Put `x = q0 D/(rho K)` and `delta = 1 - e0`. From
`e0^2 = 1 - 2x`, `0 <= x <= 1/8`:

    1 - 2x <= e0 <= 1 - x,  so  x <= delta <= 2x
    (e0_between_one_minus_two_x_and_one_minus_x).

And `D = t (I + I_inf)/(2 I^2 I_inf^2)` with `I, I_inf = 1 + O(p^2)`,
`t >= 0` gives `D = t (1 + O(p^2))`, `q0 = 1 + O(p)`, so
`x = t/(rho K) (1 + O(p))` and `delta` is comparable to `t`. Next

    W0 = 1 + (1 - delta) c = (1 + c) - delta c,   c = cos psi.

For `delta <= 1/4` and `|c| <= 1` the program checks
`(delta + 1 + c)/4 <= W0 <= 2 (delta + 1 + c)`
(`w0_comparable_lower`, `w0_comparable_upper`). With `w` in
`[1/2, 2]`, `W` is comparable to `t + 1 + cos psi`, the constants
depending on `rho K` and the range `t1`. This is for `t >= 0`,
as the claim says.

## 6. The angular rates

Everything below uses J4 and only counts exponents.

`dchi/dtime = sqrt(K q0) p^3 xi^2` (note 185 s.3). Extra
perturbation rates, from a term `M xi^3 u`, `M = p^6`:

- extra `dN/dtime`: `p M xi^4`;
- `dA/dtime`: `p M xi^3`.

Divide by the `chi` rate:

    p M xi^4 / (p^3 xi^2) = p^4 xi^2,    p M xi^3 / (p^3 xi^2) = p^4 xi
    (rate_exponents).

With `xi = W/q0` bounded on the domain (it is not divided by `W`), both
are `O(p^4)`. So, apart from the frame, `theta` has rate `1 + O(p^4)`
(unperturbed `N` rate in `chi` is `m x N`, unit angular speed), and the
angle of `A` in the inertial plane moves by `O(p^4)`, since `e >= 3/4`.
The frame rate is `Omega = -2 a0 p^3 c W x^2 + O(p^6)` (note 183 s.2) with
`c = O(p)`, so `Omega = O(p^4)` (`frame_rate_exponent`).
By note 183, `dtheta/dchi = 1 - Omega`. Both `theta` and `phi` (the
frame angle of `A`) carry the same frame term `-Omega`, so
`dpsi/dchi = 1 + O(p^4)`; "the frame terms cancel" in the claim is this.

One consequence for (4): `de/dchi = O(p^4 W^2)`: it is the derivative
of (4) along the flow. This is consistent with `dH/dchi = O(p^3)`.
It is not an independent proof.

The rate bounds hold including `xi = 0`: every term is a polynomial in
`xi` with bounded coefficients (the "after substitution" remark in the
note). The program has no model of that; it is J4.

## 7. What "no assertion that the orbit returns" means

The root `e(t, psi, phi, z, p)` is a function on the closed
angular domain. It is defined by an algebraic equation, so no
dynamics is used to obtain it. The slow equations with `F` omitted
then have a smooth right side in `(psi, z)` at each fixed `t`,
including at `psi = pi` for `t = 0`. Their solution through
`psi = pi` at `t = 0` exists and is `C^k`-smooth. What it does **not**
say is that an actual orbit of the full system (with `F`) reaches
`psi = pi` with `t = 0`. For `t < 0` (hyperbolic) `W0 = 0` at
`cos psi = -1/e0`, and the root is physical only where `W >= 0`.
The leaf therefore restricts to `t >= 0` (section 8).

## 8. Corrected statement

Let HU, J2, J3, J4 hold, `F` be omitted, `k` fixed. There are
`p0, t1, C > 0` such that for `0 < p <= p0`, `0 <= t <= t1`, all
`psi`, `phi`, `|z| <= Z`, `c = O(p)`:

1. `G(e) = 0` has a unique root with `|e - e0| <= 1/8`; it is `C^k` in
   `(t, psi, phi, z)` with bounds uniform in `p`, also at
   `t = 0, psi = pi`.
2. `e - e0 = p^4 W^3 g` with `g` `C^k`, bounded; `d_t(e-e0) = O(p^4 W^2)`.
3. `W = W0 (1 + p^4 W0^2 h)` with `h` `C^k`, bounded.
4. `W` is comparable to `t + 1 + cos psi`.
5. `dtheta/dchi = 1 + O(p^4)`, `dpsi/dchi = 1 + O(p^4)`, with the
   derivatives of the right sides bounded.

Differences from the claim as worded: (a) `t >= 0` stated,
since for `t < 0` the point `W = 0` lies on the circle and the
orbit is hyperbolic; (b) HU must include `zeta`, because `U` after the
canonical change need not depend on `Y` alone; (c) "in `t, z`
uniformly in `p`" is for `p` in `(0, p0]`, not smooth in `p`.
Derivatives in `p` are not claimed and not used. (d) The signed
neighbourhood of note 185 s.3 includes `t < 0`; this leaf does not
prove the root there. The same IFT works algebraically for small
`t < 0` once `u` is extended to `W < 0`, but the physical region is
then `W >= 0` only, and that is not shown here.

## 9. What remains

- **HU.** The derivative bounds of `u` on this domain, in particular
  at `xi = 0` and with the `zeta` dependence. This is H61. The
  leading part is checked above by the multipole form; the
  remainder is read.
- **J4.** The perturbation and frame rates were counted, not
  re-derived from the brackets of note 52.
- **Is `p^4` sharp?** The leading quadrupole `u` is generically
  nonzero, so yes up to constants. Not needed.

`--sorries` on the program lists three: HU (named `hypothesis_form_of_U`),
IFT with Taylor (`implicit_function_theorem_and_taylor`), and the rate
scalings (`frame_and_perturbation_rates`). The first and third are
reads; the second is textbook and the hypotheses are verified in
sections 2 and 3, and the contraction constants are by hand.
I did not run `--sorries` on `general_theorem.totum.py`; no other
file was changed.
