# r2-g6c: rates from a perturbation of size M xi^3 (serves H62)

Status: **proved-conditional**. Every algebraic step is shown. The
conditions are the named joins below, all about hypotheses and read
from notes, none about the computation. The program
[r2-g6c-h62-perturbation-rates-xi3.totum.py](r2-g6c-h62-perturbation-rates-xi3.totum.py)
checks 7 theorems with no `sorry`. It checks the Kepler cancellation and
the power counting, not any analysis.

## Sources and joins

- Note 185 section 3, first half: **read**.
- Note 185 section 2 (the chart `N, zeta, xi`, equation (1)): **read**.
- Note 52 section 1 (Poisson brackets of the exterior chart): **read**.
  Used only to fix which variable is conjugate to which.
- Note 95 (definitions of `h, A, B, N, K, rho`): **read**.
- No outside theorem is used. Product rule and chain rule only.
  Not machine-checked beyond the program above.

Joins made by reading (nothing checks them):

- J1. Conjugacy. Outer position `Y` has conjugate momentum
  `rho V` (up to fixed positive constants, absorbed in `O`).
  Inner variables are canonical with `O(1)` brackets, after the
  coordinate change of note 185 section 2.
- J2. Size facts on the prefix: `R >= c p^-2`, so `xi <= C`;
  `|V| = O(p)`; `|h| <= R |V| = O(1/(p xi))`; `q0 = p^2 H^2/K`
  bounded away from 0 and infinity, where `H = |h|`.
- J3. The perturbation `G = M xi^3 g`, with `g` smooth and bounded with
  its first derivatives in `N, zeta, xi`, the inner variables, and `p`,
  **including `xi = 0`**. For `F` this is the Cauchy estimate on a
  slightly smaller domain, as in note 185 (1). It costs a fixed domain
  loss and leaves `b0` unchanged up to a fixed factor in the constant
  (`b0` may be taken the same, since the loss is in the analytic width
  and not in the exponent of `p`).
- J4. The unperturbed flow is `rho B` with
  `B = |V|^2/2 - K/R`. Its inner part is a Kepler flow, so the
  inner action is conserved by the unperturbed part and only the inner
  longitude moves. This is the one thing omitted ("omit the unperturbed
  inner longitude rate").
- J5. `chi` is the angle swept by `Y`, and `H = |h|` is taken as the
  angular momentum of the actual motion, so `dchi/dtime = H/R^2` is
  the definition of `H`. If instead `h = Y x V` with `V` the canonical
  velocity, then `dY/dtime = V + dY'` and `dchi/dtime = |h + Y x dY'|/R^2`.
  The correction `Y x dY'` is `O(M xi^2 p^-3)`, a relative `O(M xi^3 p^-2)`
  of `|h|`. It is small when `M` is `exp(-b0/p^3)` or `p^12`, but any
  part of `U` or `rho B` that depends on `V` also moves `Y`, and that
  is not examined here. Note 185 states `dchi/dtime` without proof;
  this join is read from it, not shown (adversarial check, round 2).

## 0. What is claimed, and a correction to the wording

Claim. For a Hamiltonian term `G` of size `M xi^3`, with J3, the
extra physical-time rates are

| quantity | rate |
|---|---|
| inner elements (action, eccentricity vector, ...) | `O(M xi^3)` |
| `h` | `O(M xi^3)` |
| `A` | `O(p M xi^3)` |
| extra part of `N` | `O(p M xi^4)` |

and `dchi/dtime = sqrt(K q0) p^3 xi^2`. Dividing, every perturbation
rate has a factor `xi`.

This is **true as stated**. One wording point needs care. The factor
`xi` is left, but the powers of `p` are not all gone. Per unit `chi`:

- inner elements and `h`: `O(M xi / p^3)`,
- `A`: `O(M xi / p^2)`,
- `N`: `O(M xi^2 / p^2)`.

So "a factor `xi`" means `xi` times a negative power of `p`, not
`xi` times `M` alone. The consequence below uses these powers.
The program checks them (`dividing_by_chi_rate_leaves_a_factor_xi`).

The original text of note 185 says the changes of `t` per circuit are
`O(p^-5 exp(-b0/p^3))`. That agrees with this count.

## 1. The rates in physical time

Write `G(Y, V, inner) = M xi^3 g`, with `xi = 1/(p^2 R)`, `N = Y/R`,
`zeta = V/p`. By J1 the extra equations of motion are
(constants dropped)

    dY'/dtime =  dG/dV,
    dV'/dtime = -dG/dY,
    d(inner)'/dtime = inner Poisson bracket of the variable with G.

The unperturbed parts are Kepler: `dY = V`, `dV = -K Y/R^3`.

**Inner elements.** Any inner variable `w` has `dw'/dtime = {w, G}`
with `O(1)` brackets (J1), and `G` has bounded first derivatives in
the inner variables (J3). So `|dw'/dtime| <= C M xi^3`.
For the action `I`: `dI/dtime = -dG/d(lambda)`, again `O(M xi^3)`.
Here `lambda` is the inner longitude. This uses a derivative of the
coefficient in the angle `lambda`, which is J3. It is not a
derivative of the trajectory in the fast angle.

**Size of `dY'`.** `G` depends on `V` only through `zeta = V/p`.
So `dG/dV = p^-1 M xi^3 dg/dzeta`, and `|dY'| <= C M xi^3 / p`.

**Size of `dV'`.** `xi` and `N` depend on `Y`:

    d xi / dY = -N/(p^2 R^2) = -p^2 xi^2 N,
    d N / dY  = (I - N N^T)/R = p^2 xi (I - N N^T).

Then

    dG/dY = M (3 xi^2 g + xi^3 g_xi)(-p^2 xi^2 N) + M xi^3 g_N p^2 xi (I - N N^T)
          = M p^2 xi^4 (smooth).

The loss of one power of `xi` from differentiating `xi^3` is
repaid by `d xi/dY = p^2 xi^2`. So `|dV'| <= C M p^2 xi^4`.
(Program: `exterior_derivative_of_xi_cubed_keeps_smoothness`.)
This also shows the factor is divisible by `xi^4` exactly, with a
smooth quotient. So no `xi^-1` appears at `xi = 0`.

**The rate of `h = Y x V`.**

    dh' = Y x dV' + dY' x V      (Kepler part: Y x dV = 0, V x V = 0).

- `|Y x dV'| <= R |dV'| = (p^-2 xi^-1) M p^2 xi^4 = M xi^3`.
- `|dY' x V| <= (M xi^3 / p)(p) = M xi^3`.

So `dh'/dtime = O(M xi^3)`, smooth quotient by `xi^3`.
(Program: `kepler_flow_has_zero_rate_of_h`, and the power
table in `physical_time_rates_have_the_stated_powers`.)

**The rate of `A = V x h/K - N`.** The Kepler terms cancel. This is
the Laplace-Runge-Lenz identity. In the program it is the polynomial
identity: after clearing `R^3`,
`R^3 dA = -(Y (Y.V) - V R^2) - (R^2 V - (Y.V) Y) = 0`
(`kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed`).
The extra part is

    dA' = V x dh'/K + dV' x h/K - dN'.

- `|V x dh'| <= p M xi^3`.
- `|dV' x h| <= (M p^2 xi^4)(1/(p xi)) = M p xi^3` (J2).
  Both pieces of `dV'` have the same size, and `h`'s `1/xi` is
  absorbed by the extra `xi` in `dV'`. The quotient is smooth.
- `dN' = (dY' - N (N.dY'))/R`, size
  `(M xi^3 / p)(p^2 xi) = p M xi^4`.

So `dA'/dtime = O(p M xi^3)` and the extra part of `dN/dtime` is
`O(p M xi^4)`, which is also `O(p M xi^3)` because `xi <= C`.
This is the table in 0.

Note the nonlinear terms. `dA'` is linear in `G` only if we count
the products `(V + dV')` etc. Cross terms such as `dV' x dh'` are
of size `M^2` times smaller powers, and are not part of the claim.
The claim is the first-order (linear) response to `G`. For `F`, where
`M` is exponentially small, the products are exponentially smaller
than `M` and dominated; for `M = p^12` (the remainder of `U`) the same.
That domination is not proved here: it needs the solution to stay in
the chart, which is the H61 prefix bound, J2.

## 2. Division by `dchi/dtime`

By J5, `dchi/dtime = H/R^2 = H p^4 xi^2`. With
`H = sqrt(K q0)/p` (definition of `q0`) this is
`sqrt(K q0) p^3 xi^2`. It holds along the perturbed trajectory too,
because `q0` is defined from the actual `H` (J5: this is a definition
of `H`, not a theorem; see the caveat in J5 on `Y x dY'`). Nothing was
assumed about `h` being constant. Only a lower bound `c p^3 xi^2`
on the clock is needed, and the J5 correction does not spoil it.

Divide each rate of 1 by `p^3 xi^2` (J2: `q0` bounded):

    inner, h :  M xi^3 / (p^3 xi^2)     = M xi / p^3,
    A        :  p M xi^3 / (p^3 xi^2)   = M xi / p^2,
    N        :  p M xi^4 / (p^3 xi^2)   = M xi^2 / p^2.

The numerators are divisible by `xi^3` with a smooth quotient (1),
so the divided rate is `xi` times a smooth function, including at
`xi = 0`. That is the point: the clock `dchi/dtime` vanishes to
second order at `xi = 0`, the numerators vanish to third order, and
there is no pole. No derivative in the fast angle was used.

## 3. One circuit changes `t` by `O(p^-5 exp(-b0/p^3))` from `F`

`t = (I - I_inf)/p^2`. `I_inf` is fixed by the conserved `E`. In the
form (1) of note 185,

    E = -1/(2 I^2) + rho B + U + F,

with `rho B` and `U` independent of the inner longitude `lambda`.
Then exactly `dI/dtime = -dF/dlambda`, since only `F` depends on
`lambda`. So `U` and `rho B` do not change `t` at all, and the change
of `t` is from `F` alone. By 1 with `M = exp(-b0/p^3)`:

    |dt/dtime| = |dI/dtime| / p^2 <= C M xi^3 / p^2,
    |dt/dchi|  <= C M xi / p^5.

Over one circuit `chi` runs over `2 pi`, and `xi <= C` (J2), so

    |Delta t| <= 2 pi C M / p^5 = O(p^-5 exp(-b0/p^3)).

This `t` is the `t` of the changed coordinates. Note 185 (2) says the
inverse change of inner entries is `O(p^6 xi^3)`, not exponentially
small. So the physical `t` at two points of a circuit differs by this
bound plus the coordinate-change error at the two ends, which this
leaf does not bound. The claim here is about the changed `t` only.

The same bound holds over any part of a circuit. For `4 pi` of `chi`
(H66) it doubles. The constant depends on the fixed domain loss in J3.
It does not depend on `p` or on the number of previous circuits, but
the bound is **per circuit**: `n` circuits give `n` times this, and
the claim says nothing about an unbounded number of them.

## 4. What this does not give

- It is a first-order bound for one perturbation term. It says
  nothing on the sum over many circuits (that is H64, H66).
- It assumes the trajectory stays in the chart domain on the circuit
  (J2). It does not show an actual parabolic orbit returns. The
  note itself says so.
- The inner elements in a singular chart (`|b|` near 1) would break J1.
  Here `|b| = O(p^2)`, so Cartesian inner variables are fine.
- It does not check the claim `F = O(exp(-b0/p^3) xi^3)` itself. That
  is note 185 (1), via note 52.

## 5. Statement as proved

Under J1 to J5, for `G = M xi^3 g` as in J3, the extra physical-time
rates are `O(M xi^3)` (inner elements, `h`), `O(p M xi^3)` (`A`) and
`O(p M xi^4)` (`N`), each with a smooth quotient by its power of `xi`.
Per unit `chi` they are `xi` times a smooth function of size
`M p^-3`, `M p^-2`, `M xi p^-2`. For `G = F`, `|Delta t| = O(p^-5 M)`
on any single circuit, with `M = exp(-b0/p^3)`.

Nothing is left as a `sorry`. The status is `proved-conditional`
only because J1 to J5 are hypotheses read from notes 52, 95, 185.
