# r2-g6a-kepler-identities: the Kepler identities under a force T

Status: **proved** (all steps shown; each by hand below and by chemlean in
`r2-g6a-kepler-identities.chem.py`, 17 theorems, no `sorry`). The joins by
reading are listed next. The statement is true as written, with two remarks
(R1, R2) that sharpen it.

## Joins made by reading, and sources

Sources:

- Note 89 s.2-4 (this repo): **read**. It is the statement being served.
- Two-body Kepler problem (Goldstein, Murray-Dermott): **not consulted**.
  Nothing rests on them. Every identity is checked by direct differentiation.

Joins no program checks:

- J1. The derivative rules: `r' = y/r`, `(1/r)' = -y/r^3`, `u' = -q/r^3 + T`,
  and the product rule for dot and cross products. The program takes the
  derivatives as written here and checks the polynomial identity that results.
- J2. The time change `dtau = dt/r` is the chain rule: `d/dtau = r d/dt`.
- J3. `k` solves `k'' + k = 1`, `k(0) = r0`, `k'(0) = y0`: one line of calculus.
  The amplitude `e0` is the nonnegative root of the checked square, as
  `e0 = |b0| >= 0`.
- J4. `c = cos tau`, `s = sin tau` obey `c^2 + s^2 = 1`.
- J5. Scalar steps in the program are fed by the vector theorems they name;
  the composition is a substitution of equal quantities.
- J6. `|s|^2 >= 0`.
- J7. The identities are pointwise in time, on a stretch where `q` is smooth
  and `r > 0`. Nothing else is assumed of `T`.

## Setting

Axis units, `mu = 1`. On a stretch with `r = |q| > 0`:
`q'' = -q/r^3 + T`, `u = q'`, `w = 1/r`, `y = q.u`, `B = q.T`,
`rho = 2/r - |u|^2`, `s = q x u`, `b = u x s - q/r`, `e = |b|`.
The facts used are `r w = 1` and `r^2 = q.q`.

## Algebra first

Two vector identities, both polynomial:

- (L) Lagrange: `|s|^2 = |q|^2 |u|^2 - (q.u)^2 = r^2 |u|^2 - y^2`.
- (P) Triple product: `u x (q x u) = |u|^2 q - y u`, so
  `b = (|u|^2 - 1/r) q - y u`.

(L) is the theorem `lagrange_identity_for_s`; (P) is `b_in_closed_form`.

## (i) The size of b

`|b|^2 = (|u|^2 - 1/r)^2 r^2 - 2 y^2 (|u|^2 - 1/r) + y^2 |u|^2`
`= (|u|^2 - 1/r)^2 r^2 - y^2 (|u|^2 - 2/r)`
`= (|u|^2 - 1/r)^2 r^2 + rho y^2`.

Put `y^2 = r^2 |u|^2 - |s|^2` from (L):

`|b|^2 = r^2 |u|^4 - 2 r |u|^2 + 1 + rho r^2 |u|^2 - rho |s|^2`.

Now `rho r^2 |u|^2 = 2 r |u|^2 - r^2 |u|^4`. The first three terms cancel
against it, leaving

    e^2 = |b|^2 = 1 - rho |s|^2.          (theorem i_e_squared_is_one_minus_rho_s_squared)

Also `eps = |u|^2/2 - 1/r = -rho/2` by the definition of `rho`
(`i_energy_is_minus_rho_over_two`). When `rho > 0`, `a = -1/(2 eps) = 1/rho`,
and the identity reads `a (1 - e^2) = |s|^2`, that is `e^2 = 1 - |s|^2/a`
(`i_semi_major_axis_form`). This is the identity h14 and h311 use.

No step divides by `e`, `|s|` or `rho`. So (i) holds for `e = 0`, `s = 0`
and for `rho <= 0` (where only `e^2 = 1 - rho |s|^2` is meant, with no `a`).

## (ii) The three derivatives

Use `u' = -q/r^3 + T` and `(1/r)' = -y/r^3`.

- `rho' = 2 (1/r)' - 2 u.u' = -2y/r^3 + 2y/r^3 - 2 u.T = -2 u.T`.
  (`ii_rho_prime`; `u.q = y`.)
- `s' = u x u + q x u' = 0 - (q x q)/r^3 + q x T = q x T`. (`ii_s_prime`)
- `b' = u' x s + u x s' - (1/r)' q - u/r`. Expand each piece.
  - `u' x s = -(q x s)/r^3 + T x s`. By (P) with roles swapped,
    `q x s = q x (q x u) = y q - r^2 u`. So `u' x s = -y q/r^3 + u/r + T x s`.
  - `u x s' = u x (q x T)`.
  - `-(1/r)' q = + y q/r^3`.
  - The last piece is `-u/r`.

  Sum: `-yq/r^3 + u/r + T x s + u x (q x T) + y q/r^3 - u/r
  = T x s + u x (q x T)`. (`ii_b_prime`; it uses `r^2 = q.q`.)

## (iii) r and y

- `r r' = q.u = y`, so `r' = y/r` (from `r^2 = q.q` and `r > 0`;
  `iii_r_prime_from_r_squared`).
- `y' = |u|^2 + q.u' = |u|^2 - |q|^2/r^3 + B = |u|^2 - 1/r + B`. With
  `|u|^2 = 2/r - rho`: `y' = 1/r - rho + B = (1 - rho r)/r + B`.
  (`iii_r_prime_and_y_prime`.)

## Time change

With `dtau = dt/r` (J2): `dr/dtau = r r' = y`. Then
`d^2 r/dtau^2 = r y' = 1 - rho r + r B`, so

    d^2 r/dtau^2 + r = 1 + (1 - rho) r + r B = 1 + f.

(`iii_time_change_second_order`.) Here `f = (1 - rho) r + r B`.

## The clock function k

Suppose `rho = 1` at `tau = 0`. Then `|u|^2 = 2/r0 - 1` and, by (L),
`y0^2 = r0^2 |u|^2 - |s|^2 = 2 r0 - r0^2 - |s0|^2`. Hence

    (r0 - 1)^2 + y0^2 = r0^2 - 2 r0 + 1 + 2 r0 - r0^2 - |s0|^2 = 1 - |s0|^2 = e0^2,

by (i) with `rho = 1` (`amplitude_equals_e0_squared_direct` and
`amplitude_equals_e0_squared`). For `k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau`,
`k - 1 = A cos tau + B' sin tau` has amplitude
`sqrt(A^2 + B'^2) = sqrt((r0-1)^2 + y0^2) = e0` (the nonnegative root, J3).
`k` solves `k'' + k = 1`, `k(0) = r0`, `k'(0) = y0` (J3), the same data as
`r(tau)` at `tau = 0`, so `r - k` obeys `(r-k)'' + (r-k) = f` with zero data.

**The two special cases the note passes over.** The identity is a polynomial
identity, so no case is excluded.

- `e0 = 0` (circle): `(r0-1)^2 + y0^2 = 0` forces `r0 = 1`, `y0 = 0`, so
  `k = 1` for all `tau` (`circle_case_e_zero`).
- `s0 = 0` (radial, `e0 = 1`): `(r0-1)^2 + y0^2 = 1`
  (`radial_case_s_zero`). Here `k` is a sinusoid of amplitude 1 about 1, and
  `k >= 0` holds with equality allowed.

**Sign of k.** If `e0 <= 1` then `k >= 0`. With `c^2 + s^2 = 1` (J4) and
`A^2 + B'^2 <= 1`:

    2 (1 + A c + B' s) = (A + c)^2 + (B' + s)^2 + 1 - (A^2 + B'^2) >= 0.

(`k_is_nonnegative_when_e0_at_most_one`.) The clause "when `e0 <= 1`" is
automatic here: when `rho = 1`, `e0^2 = 1 - |s0|^2 <= 1`
(`e0_at_most_one_when_rho_is_one`).

## Remarks (sharpening, not corrections)

- R1. The relation `a = 1/rho` needs `rho > 0`. For `rho <= 0` (parabola,
  hyperbola) only `e^2 = 1 - rho |s|^2` and `eps = -rho/2` are meant. The
  statement says "so a = 1/rho when rho > 0", so it already says this.
- R2. `k >= 0` bounds only the comparison function `k`, not `r`. For `r` one
  needs the forced equation with `f`, which is outside this lemma.

## What the program checks

17 theorems, all `ok`, no `sorry` (`--sorries` lists none). The vector
identities are checked componentwise over three components of `q`, `u`, `T`,
with `r`, `w` as further unknowns tied by `r w = 1`, `r^2 = q.q`. The
`resting on assumptions` count is those hypotheses (`given`). Where the
solver could not close a vector identity in one go (the `a`-form, and the
chain from (i) to the amplitude), the step is split into a scalar theorem and
the vector theorem it uses, joined by J5. A float run was not used.
