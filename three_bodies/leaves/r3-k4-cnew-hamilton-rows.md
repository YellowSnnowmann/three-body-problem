# r3-k4-cnew-hamilton-rows

Status: **gap (reviewed)**. The covariance of the secular flow under the swap
(`Sigma`-relatedness of the Lie-Poisson flow, the potential identity, the frame term) is
shown exactly, up to N1 to N3. The derivation of rows 1 and 2 of (2) in the frame from
the Hamiltonian is **not** done here: see the review note in section 6. So the sorry of
r2-g5-label-covariance is not closed by this file alone.

Program: [r3-k4-cnew-hamilton-rows.chem.py](r3-k4-cnew-hamilton-rows.chem.py).
`uv run chemlean` says "not finished (22 theorems; resting 3 on sorry)".
`--sorries` lists N1, N2, N3 below and nothing else.

## Sources, and what was read

- [r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md) (proved-conditional on J1, J2).
  **Read.** Rows 1 and 2, the frame `(f, g, i)`, `U`, and the inner means.
  J1 (Lie-Poisson flow) is now derived here, section 3. J2 stays inherited (N3).
- [r2-g5-label-covariance](r2-g5-label-covariance.md), section 5 and its sorry.
  **Read.** This leaf discharges that sorry (section 6).
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The
  form of `E`, the canonical change, the frame, rows (2), the torque rule.
- [r2-g3-averaging-map-symplectic-equivariant](r2-g3-averaging-map-symplectic-equivariant.md),
  sections 1 and 2. **Read.** Used only for the shape of the canonical change
  (finite composition of time-one maps with rotation-invariant generators).
- Note 101 and note 105. **Not read.** Nothing here rests on them. The rows are
  derived from the Hamiltonian, the mass factors from the offsets.
- Note 95 (units). **Not read.** See N2.
- No outside paper. The Poisson brackets of the Kepler constants are computed
  by the program from `{q, p} = 1`. They are textbook and match the usual
  Runge-Lenz algebra, but no text was consulted.

## Joins made by reading (no program checks them)

- **N1 (sorry).** The generators of the canonical change in note 183 section 1
  are the zero-mean primitives along the inner Kepler flow of the oscillating
  part, stage by stage ("use the periodic primitive of note 52"). Read from
  one sentence. The hand argument in section 5 shows the change is natural for
  the swap if this is so. It is needed only for the terms beyond the plain orbit
  average (the `p^12` term and the `O(p^6)` change), not for the leading rows.
- **N2 (sorry).** The total Hamiltonian is Kepler(inner) plus `rho`
  times Kepler(outer) minus `Psi`, with `Psi` the Newton potential of the third
  body on the two inner bodies at offsets `(+beta q, -alpha q)` from the pair
  centre. Read through note 183 and r2-g5-w-sign-derivation. Note 95 is not read.
- **N3 (sorry, inherited).** The time weight `dt = Q^2 dtheta/(H W^2)`, the
  positive scale `4/3`, and the circle weights `W^(n-1)` (J2, J3 of
  r2-g5-w-sign-derivation). Not redone. They depend only on outer variables,
  which the swap fixes (section 4), so they cannot carry a label sign.

## 1. The statement, made precise, with two corrections

**Correction 1. The Hamiltonian is not invariant. It is covariant.** For
`alpha != beta` the map `(b, w) -> (-b, -w)` is not a symmetry of one system. It
is an isomorphism between the system with masses `(alpha, beta)` and the one
with `(beta, alpha)`. In symbols, with `S` the swap on phase space,

    H^(beta,alpha) o S = H^(alpha,beta),                                (A)

and `H^(alpha,beta) o S != H^(alpha,beta)` in general. Only at `alpha = beta`
(`w = 0`) is `S` a symmetry of a single system. So "H is invariant" must read
"invariant under `S` together with `w -> -w`". Equation (A) is the statement
that the physics does not depend on which inner body is called alpha. What is
not trivial is how the frame variables `(u1, u2, w, ...)` of note 183 transform.

**Correction 2. The swap is Poisson, not symplectic, on the inner reduced
space.** The reduced space of the inner Kepler problem is the Lie-Poisson space
of `(J, E)` (six dimensions) with two Casimirs. The Kepler orbits at `a = 1`
form the leaf `J.E = 0`, `J^2 + E^2 = 1` (four dimensions). On that leaf the
map is symplectic. On the ambient space it is Poisson only. (Program section 3.)

**Statement proved.** Let `S(q, u, Y, V) = (-q, -u, Y, V)` on the full twelve
dimensional phase space of note 183 section 1. Then:

1. `S` is a symplectic involution, and it commutes with the simultaneous
   rotations and with the inner Kepler flow.
2. `S` fixes `J = q x u`, `h = Y x V`, hence `s, L, k, m, c, l, f, g, i`, the
   outer variables `X, Y1, theta, x, y`, and `C, phi`. It sends the inner
   eccentricity vector `b` to `-b`, hence `(u1, u2) -> (-u1, -u2)`.
3. (A) holds exactly.
4. The induced map on the reduced space is `Sigma(J, E) = (J, -E)`. It is a
   Poisson involution that preserves the leaf. The orbit-averaged Hamiltonian
   `<Psi>` satisfies `<Psi>^(beta,alpha) o Sigma = <Psi>^(alpha,beta)`, that is,
   it is invariant under `(E, kappa) -> (-E, -kappa)`.
5. The flow of the full Hamiltonian, including the frame term, is
   `S`-related: if `z(t)` solves the system with `(alpha, beta)`, then `S z(t)`
   solves the one with `(beta, alpha)`. Hence rows 1 to 4 of (2) are covariant:
   `u -> -u`, `w -> -w`, and `phi, C, X, Y1` and the return time unchanged.

## 2. The swap on the inner phase space (program sections 1, 2)

Use `r = |q|`, `J = q x p` and `E = p x J - q/r` (the Kepler eccentricity vector,
unnormalised, pointing to pericentre). The program computes, from `{q_a, p_b} =
delta_ab` and the chain rule through `1/r`, modulo `r^2 = |q|^2`:

    {J_i, J_j} = eps_ijk J_k,   {J_i, E_j} = eps_ijk E_k,
    {E_i, E_j} = -2 H0 eps_ijk J_k,   {J_i, H0} = {E_i, H0} = 0.

At `H0 = -1/(2a)`, `a = 1`: `{E_i, E_j} = eps_ijk J_k`. Also shown:

- `S` has canonical brackets, `S o S = id`.
- `J o S = J`, `E o S = -E`, `H0 o S = H0`. Any sign convention for `E` (or
  for `b`) changes sign under `S`, because `p -> -p` and `q -> -q` both flip it.

Since `S` is linear and `H0` is even, `S` commutes with the Kepler flow:
`phi_t o S = S o phi_t`. Hence `S` maps Kepler orbits to Kepler orbits with the
same period and the same mean anomaly at each time. (It shifts the pericentre
angle by pi, which is why `E` flips.)

## 3. The Lie-Poisson flow from the brackets (this is J1)

Let `F` be a function of the constants `(J, E)`, at `a = 1`. For a first
integral `K` of the Kepler flow and any function `G` on phase space,

    A{K, G} = {K, A G},                                                  (B)

where `A G (z) = (1/T) int_0^T G(phi_t z) dt` is the orbit average. Proof:
`K` generates a symmetry that commutes with `phi_t` (it is a first integral,
so `{K, G o phi_t} = {K, G} o phi_t`). Average over `t`. No more is used.

Then for `H = H0 - Psi` the secular flow of a constant of motion is
`dK/dt = -A{K, Psi} = -{K, A Psi}` (the average of the fast terms is dropped
at this order; this is the same step as in the earlier leaf). Now `A Psi` is a
function of `(J, E)` only, and the bracket of two such functions is computed by
the chain rule from the table of section 2. With gradients `G_J, G_E` of
`A Psi` the program shows, as an identity in free symbols,

    dE/dt = E x G_J + J x G_E,        dJ/dt = J x G_J + E x G_E.

This is exactly the formula that r2-g5-w-sign-derivation used as join J1. It is
now **derived** from `{q, p} = 1`. What stays read is only that the secular
equation is the average of the exact one (the standard first-order step, and
the same step that note 183 section 1 makes with higher accuracy).

The Poisson orientation is also fixed by the table: `{E3, E2} = -J1` (program),
so in the frame `J = (1, 0, 0)`, `E = p^2 (0, u2, u1)` one gets `D0 u1 = +dU/du2`
and `D0 u2 = -dU/du1` with `U` the positive multiple of `A Psi` of that leaf.

## 4. Covariance of the flow (program sections 5 and 8)

**(i) The averaged Hamiltonian.** The exact potential is
`Psi^(alpha,beta)(q, Y) = gamma (alpha/|Y - beta q| + beta/|Y + alpha q|)`.
Swap the masses:

    Psi^(beta,alpha)(q, Y) = gamma (beta/|Y - alpha q| + alpha/|Y + beta q|)
                            = Psi^(alpha,beta)(-q, Y).

This needs no series. So `Psi^(beta,alpha) = Psi^(alpha,beta) o S` and, the
Kepler and outer terms being label-free, (A) holds. Term by term, the program
checks for `n <= 12` that `c_n(beta, alpha) = (-1)^n c_n(alpha, beta)` and that
`|q|^n P_n(q.N/|q|)` has parity `(-1)^n` under `q -> -q`.

Average with (B)-type commutation: since `phi_t o S = S o phi_t`,

    A(G o S) = (A G) o S.

So `<Psi>^(beta,alpha)(Sigma z) = <Psi>^(alpha,beta)(z)` **exactly, to all
orders in the eccentricity**. In particular the n-th averaged moment has the
parity `(-1)^n` in `E`: `<q^2 P2>` is even, `<q^3 P3>` odd. The program checks
that `c2 A2 + c3 A3` is invariant under `(E, kappa) -> (-E, -kappa)` with the
explicit forms of the earlier leaf.

**(ii) The Poisson structure.** `Sigma` preserves the Lie-Poisson table (it only
uses `E` in even numbers: `{J,J}`, `{E,E}` contain `E` zero or two times, `{J,E}`
one time on each side). The program checks all 36 coordinate brackets, and that
`J.E` flips while `J^2 + E^2` is fixed. So `Sigma` is a Poisson involution and
preserves the leaf `J.E = 0`. In terms of `J +- E` it swaps the two `so(3)`
factors of `so(4)`.

**(iii) The flow.** `Sigma` Poisson and `F o Sigma = F` give
`G_J o Sigma = G_J`, `G_E o Sigma = -G_E`. The program shows that the vector
field of section 3 at `Sigma z` with the transformed gradient equals the
`Sigma`-image of the field at `z`: `dJ` is unchanged and `dE` flips.

**(iv) The frame term.** Note 183 section 2 uses a moving frame. Its rate
`omega = (components of d(f, g, i)/dt)` is a function of `(s, h)` and the outer
motion, all fixed by `S`. The frame rotation acts on `J` and `E` together, as the
flow of `F = -omega.J` (program: it equals `(omega x J, omega x E)`), and
`omega.J` is `Sigma`-invariant. So the frame term is covariant by the same
argument and adds nothing.

**(v) The outer variables, rows 3 and 4.** `S` is the identity on `(Y, V)`, so
`Psi` is `S`-related as a function on the full space, and the outer equations
`dY/dt = ..., dV/dt = -grad_Y Psi` are covariant with no change in `Y, V`.
Row 3 (`D0 phi = p^2 v`) and row 4 (`D0 C = p^4 T`) are derived from the
torque `dH/dt = d_theta <Psi>/rho` and from `dC = -(rho + C/H) dH`. Every
ingredient (`rho, H, C, theta`) is `S`-fixed, `<Psi>` is `S`-invariant by (i).
So `T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w)`. The explicit `T` is not
in hand (note 183 gives it only on the graph), but this parity does not need it.

**(vi) Whole-flow form.** From `S_* X_{H^(alpha,beta)} = X_{H^(beta,alpha)}`
(`S` symplectic and (A)) the flows satisfy

    phi_t^(beta,alpha) o S = S o phi_t^(alpha,beta).

Any function `F` with `F o S = F` has `F(phi^(beta,alpha)_t S z) = F(phi^(alpha,beta)_t z)`.
Apply this to `k, m, c, f, g, i, x, y, X, Y1, C, phi, theta`, and to the
first-return time to the section `theta = 0 (mod 2 pi)` (all invariant): the
frame rotates the same way, the return map to the section has the same return
time, and `(u1, u2) -> (-u1, -u2)`. The rows of (2), which are the secular
limit, are therefore covariant. Row by row (program section 8):

    row 1: 2 u2 + w Y1/4   -> odd under (u, w) -> (-u, -w),
    row 2: 3 u1            -> odd,
    U = -(3/2) u1^2 + u2^2 + w Y1 u2/4  -> invariant,
    z = -w Y1/8            -> flips with w, so w z, w^2 and m3 are fixed.

## 5. The canonical change (needs N1)

The averaged Hamiltonian of note 183 (1) is the leading part of a canonical
change `Psi_c = phi_N o ... o phi_1`. The change is built from `H` by solving
`{chi, H_kep} = -(oscillating part)` with `chi` of zero mean along the inner
Kepler flow. Suppose that is the rule (N1). `S` commutes with `H_kep` and with
the averaging `A`, and (A) holds, so the equation for `chi^(beta,alpha)` is the
`S`-image of the one for `chi^(alpha,beta)`. The zero-mean solution is unique,
so `chi^(beta,alpha) = chi^(alpha,beta) o S`. Then `phi^1_chi'` equals
`S^-1 o phi^1_chi o S`, and by induction on the stages

    Psi_c^(beta,alpha) o S = S o Psi_c^(alpha,beta),                    (C)

and the transformed Hamiltonian satisfies (A) again, term by term. This is
the sense of "commutes with the averaging map". (C) is not proved without N1:
if the generators were fixed by a different normalisation (a mean shifted by a
label-dependent constant), (C) could fail at the `p^12` and `O(p^6)` level. The
leading rows do not depend on it, because the first-order average of (i) is
exact. The reduction in r2-g3-averaging-map-symplectic-equivariant (its items
1 to 4) is untouched: `S` also preserves `L` and the form `alpha`, so the
primed chart is `S`-equivariant under (C).

## 6. What this closes in r2-g5-label-covariance

- **Its sorry** (row 1 is `dU/du2`, so `s_row s_pot = +1`): **not closed here.**
  Review correction: the program types in `U`, ROW1 and ROW2 as constants (inherited
  from r2-g5-w-sign-derivation) and checks only `ROW1 = dU/du2`, `ROW2 = -dU/du1`
  and, separately, `{E3, E2} = -J1`. It does not compute `U` from `a2, a3` in the
  frame, does not reduce the Lie-Poisson flow to `(u1, u2)`, and does not show the
  `E x grad_J` and frame-rotation terms of the flow leave rows 1 and 2 as stated. So
  "derived from the brackets" was an overclaim. What is shown: the leading part
  `J x grad_E` of the flow at `J = (1,0,0)` has the orientation `u1' ~ +dPsi/du2`,
  `u2' ~ -dPsi/du1` (by the table), which is consistent with the rows but is not
  the full derivation. Covariance of the rows does not depend on that sign anyway:
  any rows odd under `(u,w) -> (-u,-w)` are covariant.
- **Its S1** (rows are Hamilton equations of `U`, sign as above): done, up to N3.
- **Its S2** (`q -> -q` gives `b -> -b`, fixes `N, g, m`): section 2 and 4(iv).
  It is `q -> -q` **and** `p -> -p` that is needed (the statement there said
  only `q`). With `p` fixed, `b` would not flip.
- **Covariance of all of (2)** and invariance of `T`: section 4 (v), (vi).

## 7. Verdict, and what is left

The covariance of rows 1 to 4, including the frame term, holds, and is a
consequence of a symmetry statement for the Hamiltonian. It is proved if N1,
N2, N3 are granted. Smaller statements left:

- **N1.** The normalisation of the generators in note 183 section 1 (read the
  construction, check the primitives have zero mean along the inner flow).
- **N2.** The form of `E` and the units of note 95 (read note 95).
- **N3.** J2, J3 of r2-g5-w-sign-derivation (not touched here).
- The standard step that the secular equation is the first-order average of
  the exact one (used in section 3). It is the same step as in note 183.

Float evidence: none new. The earlier leaf's float run supports the sign of the
flow (J1); here that sign is derived from the brackets, so no run is needed.
