# r2-g5-w-sign-derivation

Status: **proved-conditional**. The claim is **true as stated**, with two
wording notes (section 1). Every sign is shown by exact arithmetic. Two
steps are `sorry` in the program, and both are textbook or bookkeeping
joins, not signs (section 6).

Program: [r2-g5-w-sign-derivation.chem.py](r2-g5-w-sign-derivation.chem.py).
`uv run chemlean` on it says "not finished (17 theorems; resting 2 on
sorry)". `--sorries` lists J1 and J2 below and nothing else.

## Sources, and what was read

- [h24 slow row correction terms](h24-slow-row-correction-terms.md),
  section 5. **Read.** It is the statement under test.
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.**
  The frame, the rows (2) and the time weight are taken from it.
- Note 101 (the rows of (2) in the source) and note 105 (offsets).
  **Not read.** Nothing here rests on them. The rows are re-derived from
  the Hamiltonian, and the mass factors from the offsets.
- Orbit-averaged vector equations (Milankovitch; Tremaine, Touma and
  Namouni 2009). **Not read this session.** Used only as the form of J1,
  which I re-derived from Poisson brackets in section 3 and checked by a
  float run. Nothing rests on the paper.
- No other outside source.

## Joins made by reading (no program checks them)

- **J1 (sorry).** The secular flow of the inner vectors is the
  Lie-Poisson flow of the orbit-averaged Hamiltonian. This is the
  standard fact behind the vector equations. I state the brackets in
  section 3 and test the signs by a float run. The run is evidence only.
- **J2 (sorry).** Bookkeeping that fixes the positive scale: the time
  weight `dt = Q^2 dtheta/(H W^2)` of note 183, `p^2 Q = 1 + O(p^2)`,
  the potential per unit reduced mass (so `c_2/nu = 1`), and
  `a0 = 3 gamma/(4 sqrt K) > 0`. These make the factor `4/3` used by the
  program the whole scale. The O(p) frame and finite-circuit terms are
  dropped here, as in note 183.
- **J3 (read).** The rows are the circle mean with the weights
  `W^(n-1)` (`W` for the quadrupole, `W^2` for the octupole). That is the
  rule of [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md). The
  program uses it as given.
- **J4 (read).** `Psi` is the positive disturbing function, and the
  total Hamiltonian is `E = -1/(2 I^2) + rho B - Psi` (note 183 (1)).
  The inner flow and the torque `dH/dt = d_theta <Psi>/rho` both come from
  this one `H`. See section 5.

## 1. The statement, and two wording notes

Claim: at `c = 0`, in the frame with `k x i = -g` and `k x g = i`,

    D0 u1 = 2 u2 + w Y1/4,    D0 u2 = 3 u1,    w = 5 kappa/4 = -(5/4)(alpha - beta),

the linear potential is `w (5x^2-1) u2 y` with the same `w`, and
`z = -w Y1/8` is the equilibrium.

Result: all of it holds. The program shows the rows with the exact
coefficients 2 and 3 and the exact `w`, and shows
`D0 u1 = dU/du2`, `D0 u2 = -dU/du1` with one `U`.

Two wording notes.

1. The request says `(k, i, g)` is right-handed. It is **not**. With
   `k x i = -g`, the triple `(k, i, g)` is left-handed. The right-handed
   ones are `(f, g, i)` with `f = k`, and `(i, k, g)`. The two cross
   products that note 183 states are right. Only the name of the triple
   was off. The program checks this.
2. The scale `D0` of the rows contains the factor `3/4` of the quadrupole,
   which sits in `a0 = 3 gamma/(4 sqrt K)`. Without `a0` the rows would be
   `(3/2) u2` and `(9/4) u1`. The ratio is the same. So "exactly 2 and 3"
   uses J2.

## 2. The averaged potential, from the Hamiltonian

Positions from the pair centre: mass alpha at `+beta q`, mass beta at
`-alpha q`, `q = r_alpha - r_beta`. The outer body (direction N, distance
R) has potential

    Psi = gamma sum_n c_n |q|^n P_n(q.N/|q|) / R^(n+1),    c_n = alpha beta^n + beta (-alpha)^n.

The program checks `c_2 = nu` and `c_3 = -nu (alpha - beta)`, so
`kappa = c_3/c_2 = -(alpha - beta)`. Per unit reduced mass, `c_2/nu = 1`.
Here `Psi > 0` is the tidal disturbing function: `+3 y^2/4` at the circle.

Let `J` be the inner angular momentum (length `sqrt(1-e^2)`, `a = 1`),
`E = b` the eccentricity vector to pericentre. Exact Kepler means (weight
`r dE`, `q = (cos E - e, s sin E, 0)`, `s^2 = 1 - e^2`, any direction N):

    <q^2 P2> = (3/4)[J^2 - (J.N)^2 + 5 (E.N)^2] - 1/2 - (3/4) E^2     (exact in e)
    <q^3 P3> = (15/16) (E.N) (5 (J.N)^2 - J^2) + O(e^3)

The program computes the left sides as polynomials in `e, c, t, s, n1, n2,
n3` and shows they equal the right sides (the second exactly, the third
through `e^2`). The `e^3` part is `p^6`, as in h24.

Two facts used below:

- `E.N` does not depend on `J`. So `d/dk` acts on `b.N` **only through
  the factor** `5 (k.N)^2 - 1` of the octupole. `b.N` is not differentiated
  by `k` at fixed `b`. This is what "b is perpendicular to k" gives here.
- The restriction `J^2 = 1 - E^2` adds `-(3/4) E^2 (1 - (J.N)^2)` to the
  quadrupole. It matters for `U` (the value) and not for the rows.

## 3. The flow, with its signs

For `H = H_Kepler - Psi`, with brackets `{J_i,J_j} = e_ijk J_k`,
`{J_i,E_j} = e_ijk E_k`, `{E_i,E_j} = e_ijk J_k` (`a = 1`):

    dE/dt = E x grad_J Psi + J x grad_E Psi,
    dJ/dt = J x grad_J Psi + E x grad_E Psi.

This is the form `-(j x d/dj + e x d/de)` with `Phi = -Psi`. It is join J1.

**Float check (evidence, not proof).** I integrated the perturbed Kepler
problem with a fixed N (random direction, `e = 0.05`, quadrupole plus
octupole with `kappa = -0.6`, strength `1e-7`, 20 revolutions, tolerance
1e-12) and compared the mean change of `J` and `E` with the two lines
above. The relative misfit was 2.4 percent for `E` and 0.03 percent for
`J`. With the opposite overall sign it was 202 and 200 percent. So the sign
of the flow is right. The script is a scratch file and is not kept.

**The frame.** At `c = 0`: `f = k`, `i = m`, `g = m x f`. In the basis
`(f, g, i)`: `J = (1, 0, 0)`, `E = p^2 (0, u2, u1)`, `N = (x, y, 0)`.
`E.N = p^2 u2 y`, as in note 183. Then the program computes `dE/dt` from
`Psi_2` and `Psi_3` as polynomials and takes the circle means.

By hand (the program does the same with all terms):

- `Psi_2`: `grad_E = (15/2)(E.N) N - (3/2) E` and
  `J x grad_E = (0, (3/2) E3, (15/2 y^2 - 3/2) E2)`.
  `grad_J = (3/2) y (y, -x, 0)` and
  `E x grad_J = ((3/2) E3 x y, (3/2) E3 y^2, -(3/2) E2 y^2)`.
  The Y component of `dE` is `(3/2)(1 + y^2) E3`; the Z component is
  `(6 y^2 - 3/2) E2`.
- Weighted by `W`: `mean(W(1+y^2)) = 3/2` and `mean(W(6y^2-3/2)) = 3/2`.
  Times `4/3`, with `E3 = p^2 u1`, `E2 = p^2 u2`:
  `D0 u2 = 3 u1` and `D0 u1 = 2 u2 + ...`. Row 2 has **no** `w` term.
- `Psi_3`: `grad_E = kappa (15/16)(5x^2 - 1) N` (order one).
  `J x grad_E = kappa (15/16)(5x^2-1) y` along Z. The weight is `W^2 p^2`
  (one more power of `1/R` is a factor `p^2 W`). So the Z component adds
  `(4/3) kappa (15/16) mean(W^2 (5x^2-1) y) = (5 kappa/4)(Y1/4)`,
  with `mean(W^2 (5x^2-1) y) = 2 Y1 mean((5x^2-1) y^2) = Y1/4`.
  The sign is **plus**, and the factor is `w Y1/4` with `w = 5 kappa/4`.
- `E x grad_J Psi_3` is two orders smaller (`p^4`). This is the `d/dk`
  acting on `b.N`. The program shows its `p^0` and `p^1` parts vanish.
- The X component (along `k`) has zero mean. It is the frame term: `E`
  must stay perpendicular to `J`, and `k` moves at order `p`.

All of this is the program's `the_first_row_...`, `the_second_row_...`,
`the_component_of_the_flow_along_k...`, `the_cross_term...` and
`the_octupole_flow...`.

## 4. One potential, same sign of `w` in row and potential

Restrict `Psi` to `J = (sqrt(1-E^2), 0, 0)` and form

    U = (4/3) [mean(W Psi_2) + kappa p^2 mean(W^2 Psi_3)]   (the p^4 part).

The program shows

    U = -(3/2) u1^2 + u2^2 + w (Y1/4) u2,        D0 u1 = dU/du2,    D0 u2 = -dU/du1,

with the same `w = 5 kappa/4` in the row and in the linear potential. The
linear part of `U` is `w (5x^2-1) u2 y` averaged with `W^2`, so the
relative sign between row 1 and the potential is `+`. The equilibrium
of the rows is `z = -w Y1/8` (`2 z + w Y1/4 = 0`, and `u1 = 0`). This
agrees with h24 section 5, which now no longer rests on note 101.

The orientation is also consistent with the bracket: `{E_Z, E_Y} = -J_X
= -1`, so `dE_Z/dt = +dPsi/dE_Y`, that is `D0 u1 = +dU/du2`.

## 5. Why a mismatch cannot happen, and what it would do

The sign of `m3` is the sign of the row times the sign of the potential
(`z` from the row, `Phi_3` in the torque). Both come from one `Psi`:

- the rows from `dE/dt = {E, H}` with `H = ... - Psi`;
- the torque from `dH/dt = -dH_total/d theta = +d_theta <Psi>` (J4).

Reverse `Psi` and the rows flip as a whole, `z` does not move (its
equation is homogeneous), and the torque flips. Then `m3` would change sign.
That is not a mismatch of two conventions. It would mean the whole
Hamiltonian had the opposite sign, which would also flip `2 u2` to
`-2 u2`. The rows of note 183 fix `Psi` positive.

For the record the program computes `m3` for both choices of `z`:

    z = -w Y1/8 (derived):   m3 = + w^2 X Y1/32,
    z = +w Y1/8 (mismatch):  m3 = - w^2 X Y1/32.

So the derived sign gives the plus sign of h24. Lambda
`= (15 - 35 nu + w^2)/32` stands.

## 6. What is not shown

- **J1.** The vector flow of the averaged Hamiltonian. Standard, not
  re-derived from the Cartesian brackets here (that needs the
  Runge-Lenz algebra). The float run supports the signs.
- **J2.** The positive scale. It cannot change a sign, because `a0`,
  `Delta`, `H`, `Q` and `W` are positive. It does fix the exact numbers
  2 and 3 against `a0`.
- The O(p) frame, finite-circuit and completeness terms of h24 are not
  touched. They are the open `sorry` of h24, not this leaf.

## 7. Verdict

The sign of `w` in rows (2), the sign of `w` in the linear potential
and the equilibrium `z = -w Y1/8` are **correct**. The statement is not
refuted and not ill-posed. The join "sign of `w`" in the h24 and README
lists can be marked as derived, up to J1 and J2.
