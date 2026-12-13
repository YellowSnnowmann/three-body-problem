# h4-k4-cnew-hamiltonian-fast-rows

Status: **proved-conditional**. Rows 1 and 2 of note 183 (2) are derived from the orbit average
of the displayed potential, for **general tilt `c`**, with every coefficient exact. Three named
`sorry` steps remain: the standard first-order averaging identification (JA), the time change and
the positive scale `4/3` (JB), and the O(p) error terms (JC, JD, JE). No coefficient of the rows
is a read join: the leading terms `2 u2`, `w Y1/4`, `3 u1`, the tilt corrections, and the potential
`U` are computed here.

Program: [h4-k4-cnew-hamiltonian-fast-rows.chem.py](h4-k4-cnew-hamiltonian-fast-rows.chem.py).
`uv run chemlean` says "not finished (18 theorems; resting 3 on sorry)". `--sorries` lists JA, JB
and JC/JD/JE below and nothing else. The other 15 theorems are exact arithmetic that passes.

This leaf attacks the obligation in
[H-ROUND3](H-ROUND3.md) k4 ("(3) Derive rows 1 and 2 from the Hamiltonian for general `c`,
including the `O(p)` freezing and frame terms") and closes the genuine checker gap recorded in
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) section 6 ("the program types in `U`,
ROW1 and ROW2 ... does not compute `U` from `a2, a3` in the frame, does not reduce the Lie-Poisson
flow to `(u1, u2)`"). Here the flow is reduced from the brackets, the means are taken with the
`W`-weights, `U` is computed from the same potential, and `row1 = dU/du2`, `row2 = -dU/du1` come
out as a conclusion.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The unit system, the
  expansion (1), the frame `(k, m, c, f, g, i)`, the rows (2), the time weight `dt = Q^2 dtheta/(H W^2)`,
  `R = Q/W`, `a0 = 3 gamma/(4 sqrt K)`.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), sections 1 to 7. **Read.** Its section 3
  derives the reduced brackets and the vector form `dE/dt = E x grad_J F + J x grad_E F` from
  `{q, p} = 1`; its section 6 is the gap this leaf closes.
- [r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md), sections 1 to 7. **Read.** Its rows,
  frame, `U`, and the exact Kepler means are re-derived here.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), sections 4 and 5. **Read.** Its S4/S5 do the same
  general-`c` n = 3 reduction for the torque row; the `(5 l^2 x^2 - 1)` factor agrees with mine.
- Notes 95 (units), 101 (the row assertion) and 105 (moments). **Not read.** Nothing here rests on
  them: the units come from the displayed potential, and the moments from the direct Kepler average.
- No outside paper. The Poisson brackets of the Kepler constants are computed by the program from
  `{q, p} = 1`; they match the standard Runge-Lenz algebra but no text was consulted.

## Joins made by reading (no program checks them)

- **JA (sorry).** The secular flow of the inner vectors is the average over the fast inner angle of
  the exact Poisson flow of `H = H_Kepler - Psi`. This is the standard first-order averaging step
  (Milankovitch; Tremaine-Touma-Namouni). The reduced brackets and the vector form are derived in
  r3-k4-cnew-hamilton-rows section 3; the average itself is read.
  The exact flow is derived; only the averaging step is read.
- **JB (sorry).** The time change and the scale: `R = Q/W`, `dtheta/dt = H/R^2`, `Q = H^2/K`,
  `H = |h|` constant over a circuit, `a0 = 3 gamma/(4 sqrt K)`, and the potential per unit reduced
  mass has `c_2/nu = 1`. These are note 183 sections 1 and 2 (read). Section 6 below turns them
  into the `W^(n-1)` weight and the factor `4/3` by hand; the algebra is exact, the input facts are read.
- **JC, JD, JE (sorry).** The frame rotates at O(p) per unit `tau`; freezing the averaged `b` over
  one circuit costs O(p^3) in the scaled rates; the normal-form remainder `p^12 D` of (1) costs
  O(p^9) in the spin. All are read from note 183 sections 1 and 2. Each is O(p) or smaller, so each
  lies inside the O(p) error of the rows at the precision used.

## 1. The statement

**Setup (note 183 sections 1, 2).** `p = rho sqrt(K)/|L|`; `alpha, beta` are the inner mass
fractions, `alpha + beta = 1`, `nu = alpha beta`, `delta = alpha - beta`, `K = 1 + gamma`,
`a0 = 3 gamma/(4 sqrt K)`. The two inner bodies sit at `+beta q` (mass `alpha`) and `-alpha q`
(mass `beta`) from the pair centre; `q` is their separation, `u` its velocity. The third body is
at `Y`, `R = |Y|`, `N = Y/R`. The inner angular momentum is `J = q x u`; the eccentricity vector
is `E = b = u x J - q/|q|`, pointing to pericentre, `|E| = e`. At `a = 1`: `|J|^2 + |E|^2 = 1`,
`J.E = 0`.

**The displayed potential.**

    Psi = gamma ( alpha/|Y - beta q| + beta/|Y + alpha q| ) > 0.

**The frame (note 183 section 2).** `k = J/|J|`, `m = h/H`, `c = k.m`, `l = sqrt(1 - c^2)`,
`f = (k - c m)/l`, `g = m x f`, `i = (m - c k)/l`. Then `N = x f + y g`, `theta` the slow angle,
`x = cos theta`, `y = sin theta`, `A = X f + Y1 g` the outer eccentricity vector, and
`b = p^2 (u1 i + u2 g)`. `D0` is the increment between consecutive sections `theta = 0 (mod 2 pi)`
divided by `Delta = 2 pi a0 p^3`.

**Claim.** On the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1 (`c = sigma p + p^2 v + O(p^3)`,
`|v| <= V`, `d <= |A| <= 1 - d`, `|u| <= K`), along the true flow,

    D0 u1 = 2 u2 + w Y1/4 + O(p),     D0 u2 = 3 u1 + O(p),

with `w = 5 kappa/4`, `kappa = c_3/c_2 = -(alpha - beta)`. The exact general-`c` forms (proved
below, section 5) are

    D0 u1 = 2 u2 - c^2 u2 + w Y1 (5 l^2/4 - 1)        + O(p^2),
    D0 u2 = (3 - 4 c^2) u1 + w c X (15 l^2/4 - 1)     + O(p),

and `c = O(p)`, so the O(p) statements follow. The one potential is `U` of section 7, with
`dU/du2 = D0 u1` and `-dU/du1 = D0 u2` exactly.

## 2. The mass factors, from the displayed potential

Expand `1/|Y - a| = sum_n (|a|/R)^n P_n(a.N/(|a| R)) / R` in `q/R`. Term by term,

    Psi = gamma sum_{n >= 2} c_n |q|^n P_n(q.N/|q|) / R^(n+1),   c_n = alpha beta^n + beta (-alpha)^n,

where the `n = 0` monopole is constant on the pair and the `n = 1` dipole vanishes
(`c_0 = 1`, `c_1 = 0`; centre of mass). The program shows, exactly,

    c_2 = nu,    c_3 = -nu (alpha - beta) = -nu delta,    c_4 = nu (alpha^2 - alpha beta + beta^2).

Hence `kappa := c_3/c_2 = -(alpha - beta)` and `w := 5 kappa/4 = -(5/4)(alpha - beta)`.

> **Sign note.** Note 183 section 1 writes `w = 5 delta/4 = +(5/4)(alpha - beta)`. The displayed
> potential gives `c_3 = -nu delta`, so `w = 5 c_3/(4 c_2) = -(5/4)(alpha - beta)`, the negative of
> note 183's literal value. [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md)
> (`kappa = -(alpha - beta)`) and [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md) already
> use the potential's sign; [r2-g5-lambda-positive-both-signs](r2-g5-lambda-positive-both-signs.md)
> writes `w = -(5/4)(alpha - beta)`. Only `w^2` and `w z` enter most downstream statements, but the
> sign of `w` in row 1 is `sign(c_3/c_2) = sign(-(alpha - beta))`, fixed by the displayed potential.

## 3. The direct Kepler means

For a Kepler ellipse at `a = 1` in the plane perpendicular to `J`, write `q = (cos E - e, s sin E, 0)`
with `s^2 = 1 - e^2`, `r = 1 - e cos E` (eccentric anomaly `E`), and average with the weight `r dE`
(the mean anomaly). For **any** unit direction `N`, the program re-derives from this parametrisation

    <q^2 P2> = (3/4)[ J^2 - (J.N)^2 + 5 (E.N)^2 ] - 1/2 - (3/4) E^2            (exact in e, every N),
    <q^3 P3> = (15/16)(E.N)( 5 (J.N)^2 - J^2 )                                 (through e^2, every N),

where `P2(t) = (3t^2-1)/2`, `P3(t) = (5t^3-3t)/2`, and `q.N = |q| t`. The program checks the first
identity as polynomials in `(e, c = cos E, t = sin E, N)` reduced by `s^2 = 1-e^2`, `t^2 = 1-c^2`,
`N^2 = 1`; the second through `e^2`. These are the `A2`, `A3` of r2-g5, re-derived here (that leaf
borrowed them; nothing is borrowed now). The `e^3` part of `<q^3 P3>` is `p^6` and is inside the
remainder JE.

## 4. The Lie-Poisson flow

From `{q_a, p_b} = delta_ab` the program (as in r3-k4-cnew-hamilton-rows section 3) gets

    {J_i, J_j} = eps_ijk J_k,   {J_i, E_j} = eps_ijk E_k,   {E_i, E_j} = eps_ijk J_k   (a = 1),

and, for `H = H_Kepler - <Psi>`, the reduced flow

    dE/dt = E x grad_J <Psi> + J x grad_E <Psi>,     dJ/dt = J x grad_J <Psi> + E x grad_E <Psi>.

(For `F = <Psi>` a function of `(J, E)`: `{E_i, F} = (grad_J F x E)_i + (grad_E F x J)_i`, and the
sign of the perturbation in `H` is the minus of note 183 (1).) JA is the statement that this is the
secular flow, i.e. the average over the fast inner angle of the exact flow.

**At general tilt.** In the basis `(f, g, j = f x g)`: `k = (l, 0, c)`, `m = j = (0, 0, 1)`,
`i = (-c, 0, l)` (so `|k| = |i| = 1`, `i.f = -c`, `i.k = i.g = 0`, `c k + l i = m`, `l f + c m = k`;
program section 1). With `E = p^2 (-c u1, u2, l u1)`, `J = k` (`|J| = 1 + O(p^4)`), `N = (x, y, 0)`:

    k.N = l x,     E.N = p^2 sigma,   sigma = u2 y - c u1 x,     |E|^2 = p^4 (u1^2 + u2^2).

The `(u1, u2)` rates are the `i` and `g` components of `dE/dt`: `du1/dt = (dE/dt).i`,
`du2/dt = (dE/dt).g`.

## 5. The reduction to (u1, u2), general c

Write `grad_J <q^2 P2> = (3/2)[J - (J.N)N]` and `grad_E <q^2 P2> = (3/2)[5 (E.N) N - E]`. With
`J = k`, `J - (J.N)N = (l y^2, -l x y, c)` and, in the `(f,g,j)` basis,

    E x grad_J <q^2 P2> = (3/2) p^2 ( c u2 + l^2 x y u1,  u1(l^2 y^2 + c^2),  l(c x y u1 - y^2 u2) ),
    J x grad_E <q^2 P2> = (3/2) p^2 ( c u2 - 5 sigma c y,  u1 + 5 sigma c x,  -l u2 + 5 sigma l y ).

The octupole contributes `grad_E <q^3 P3> = (15/16)(5(J.N)^2 - J^2) N` (order one) and
`grad_J <q^3 P3> = (15/16)(E.N)(10 (J.N) N - 2 J)` (order `p^2`, i.e. `E x grad_J` is order `p^4`):

    J x grad_E <q^3 P3> = (15/16)(5 l^2 x^2 - 1)(J x N),    J x N = (-c y, c x, l y),
    E x grad_J <q^3 P3> = O(p^4).

Projecting on `i = (-c, 0, l)` and `g = (0, 1, 0)`:

    (quad, p^2 part)   u1-rate = (3/2)[ -u2(2 c^2 + l^2(1 + y^2)) + 5 sigma y ],
                       u2-rate = (3/2)[ u1(l^2 y^2 + c^2 + 1) + 5 sigma c x ],
    (oct,  p^0 part)   u1-rate = (15/16)(5 l^2 x^2 - 1) y,     u2-rate = (15/16)(5 l^2 x^2 - 1) c x,

(using `c^2 + l^2 = 1`; the `-c F_f + l F_j` combination of the octupole collapses to the factor
`(c^2 + l^2) = 1`). The program verifies the quadrupole part starts at order `p^2` (so no `p^0`,
`p^1`) and produces exactly the two lines above.

## 6. The W-weights and the scale 4/3 (JB)

For the `n`-th multipole, `Psi_n = gamma c_n |q|^n P_n / R^(n+1)`. The per-circuit increment is
`Delta E = int (dE/dt) dt` over one circuit. Using `R = Q/W`, `dt = Q^2 dtheta/(H W^2)`,
`Q = H^2/K`, `H = |h|` constant:

    Delta E_(n) = gamma c_n /(K^(n-1) H^(2n-1)) int_0^(2 pi) W^(n-1) G_n(theta) dtheta,

where `G_n` is the geometric flow of `<q^n P_n>` (the bracket of sections 4, 5 with the R and gamma
factors removed). The weight is `W^(n-1)` (the `R^(-(n+1))` gives `W^(n+1)`, the time change gives
`W^(-2)`; program J3 of r2-g5). Since `E = p^2 u`,

    D0 u = Delta E / (p^2 * 2 pi a0 p^3).

Substituting `H = sqrt(K)/p + O(1)` and `a0 = 3 gamma/(4 sqrt K)` gives, for `n = 2` and `n = 3`
(`Q2 = coeff_p2` of the quadrupole flow `= G_2/p^2`, `Q3 = coeff_p0` of the octupole flow `= G_3`),

    D0 u = (4/3) c_2 [ mean_theta( W Q2 ) + kappa mean_theta( W^2 Q3 ) ].

The chain is exact: for `n = 2`, `Delta E = gamma c_2 p^3/K^(1/2) int W G_2 dtheta`, `Delta u = Delta E/p^2`,
and `D0 u = Delta u/(2 pi a0 p^3)` gives `(4/3) c_2 mean_theta(W G_2/p^2)` because
`gamma/(K^(1/2) a0) = 4/3`; for `n = 3` the same steps give `(4/3) c_3 mean_theta(W^2 G_3)`. So the factor
`4/3` is the whole positive scale, and the weight is `W^(n-1)`. Normalising the reduced mass
(`c_2/nu = 1`, note 183) sets `c_2 = 1`, which is the program's `_row`. The two `mean_theta` are exact
circle means, `mean(x^(2a) y^(2b)) = binom(2a,a) binom(2b,b) / (4^(a+b) binom(a+b,a))`, computed by the
program. Everything here is exact arithmetic; JB is the fact (read from note 183) that `R = Q/W`,
`dt = Q^2 dtheta/(H W^2)` and `a0 = 3 gamma/(4 sqrt K)` are the right inputs.

## 7. The result

With `w = 5 kappa/4`, the circle means give (`M = mean_theta(W *.))`)

    mean(W (1 + y^2)) = 3/2,  mean(W y^2) = 1/2,  mean(W x^2) = 1/2,  mean(W x y) = 0,
    mean(W x^3) = 0,  mean(W^2 x) = X,  mean(W^2 y) = Y1,  mean(W^2 x^2 y) = Y1/4,  mean(W^2 x^3) = 3X/4,

and the program shows the exact rows

    D0 u1 = 2 u2 - c^2 u2 + w Y1 (5 l^2/4 - 1)         (the O(p^2) forms; O(p^2) corrections inside),
    D0 u2 = (3 - 4 c^2) u1 + w c X (15 l^2/4 - 1).

At `c = 0` (`l = 1`) these are `D0 u1 = 2 u2 + w Y1/4` and `D0 u2 = 3 u1`, exactly. Since
`c = sigma p + p^2 v + O(p^3) = O(p)` on `B(d, V)`, `c^2 = O(p^2)` and the `c`-terms are O(p); hence
`D0 u1 = 2 u2 + w Y1/4 + O(p)`, `D0 u2 = 3 u1 + O(p)`. The program checks both the exact forms and
that the tilt corrections are multiples of `c` (they vanish at `c = 0`).

## 8. The one potential U

Restrict the same potential to the inner eccentricity plane: `J = |J| k`, `|J|^2 = 1 - |E|^2`,
`E = p^2 (-c u1, u2, l u1)`, `N = (x, y, 0)`, and form

    U = (4/3) [ p^4 coefficient of ( mean_theta(W <q^2 P2>_R) + kappa p^2 mean_theta(W^2 <q^3 P3>_R) ) ].

The program shows, exactly,

    U = (-3/2 + 2 c^2) u1^2 + (1 - c^2/2) u2^2 + w Y1 u2 (5 l^2/4 - 1) - w c u1 X (15 l^2/4 - 1),
    U(c=0) = -(3/2) u1^2 + u2^2 + w Y1 u2/4,

and, as a **conclusion**,

    dU/du2 = 2 u2 - c^2 u2 + w Y1 (5 l^2/4 - 1) = D0 u1,
    -dU/du1 = (3 - 4 c^2) u1 + w c X (15 l^2/4 - 1) = D0 u2,

identically in `(u1, u2, c, X, Y1)`. The rows are the Hamilton equations of one `U` (with the
constant frame bracket `{u1, u2} = const`, `{E_Z, E_Y} = -J_X`), not a coincidence of two
computations. At `c = 0`: `U = -(3/2) u1^2 + u2^2 + w Y1 u2/4` and the equilibrium of the graph is
`z = -w Y1/8`.

## 9. The O(p) errors (JC, JD, JE)

- **Frame rotation (JC).** The frame `(f, g, i)` rotates at rate `Omega = -c + O(p^3)` in secular
  units (note 183 section 2), i.e. O(p) per unit `tau` since `c = O(p)`. Its contribution to
  `dE/dt` is `p^2 u * Omega` in the rotating basis, so to `D0 u` it is `O(p)`. Inside the O(p) error.
- **Freezing (JD).** Over a circuit the averaged `b` varies by `O(p^5)`; freezing it costs `O(p^3)`
  in the scaled rates (note 183 section 2). Inside O(p).
- **Remainder (JE).** The `p^12 D` term of (1) costs `O(p^9)` in the spin over one circuit and
  `O(p^10)` in the scaled outer variables (note 183 section 1). Inside O(p).

All three are read from note 183 sections 1 and 2; none is re-derived. Each is `<= O(p)`, so each
sits inside the O(p) error of the rows.

## 10. What this closes, and what remains

**Closed (exact, this leaf).** The route
`Psi -> (c_n, kappa) -> <q^2 P2>, <q^3 P3> -> Lie-Poisson flow -> (u1, u2) reduction -> W-weighted
circle means -> rows`, for general tilt `c`, with every coefficient and every tilt correction
exact, and the identification `row1 = dU/du2`, `row2 = -dU/du1` of one `U`. This discharges the
checker gap of r3-k4-cnew-hamilton-rows section 6 (rows 1 and 2 are now derived, not typed in) and
the weight/scale part of J2/J3 of r2-g5-w-sign-derivation (section 6 turns them into `W^(n-1)` and
`4/3`).

**Remains (named).**

- **JA.** The first-order averaging step. Derived for the flow form (r3-k4 section 3), read for the
  average. This is the same step note 183 makes; it is not closed here.
- **JB.** The input facts `R = Q/W`, `dt = Q^2 dtheta/(H W^2)`, `a0 = 3 gamma/(4 sqrt K)` (note 183).
- **JC, JD, JE.** The three O(p) estimates (note 183).

No other step is unshown. Under the strict rule (**no sorry, no read-only join, no open
reduction**) this node is **not closed**: JA, JB, JC/JD/JE are read joins. Status:
**proved-conditional**.

## 11. Consequences for the parent (k4 transport)

- The rows hold **with the same form** for general tilt `c`: the leading coefficients `2, 3` and the
  constant `w/4` are tilt-independent, and the tilt enters only through the `O(p)` terms
  (`-c^2 u1`, `-c^2 u2`, `w Y1(5 l^2/4 - 1) - w Y1/4 = O(p^2)`, `w c X(15 l^2/4 - 1) = O(p)`).
  So a parent that uses the rows at precision O(p) may freeze `c` to `sigma p` (ledger S5).
- The octupole's `u2`-rate is two powers smaller (`O(c) = O(p)`): row 2 has no `w` term at leading
  order, as claimed. The `w` term is in row 1 only, with the potential's sign (§2).
- `U` is a single function of `(u1, u2)` at each `c`; downstream leaves may use `D0 = J grad U`.
- The physical `C_old` refutation of r2-g5-source-ledger is untouched: this leaf is about the inner
  vector rows in the normal-form coordinates of note 183 (1), not about `C`.

## Checks run

`uv run chemlean three_bodies/leaves/h4-k4-cnew-hamiltonian-fast-rows.chem.py`: 18 theorems,
3 `sorry` (JA, JB, JC/JD/JE). `uv run chemlean --sorries ...`: the same three, nothing else. Full
repo checks belong to the final judge; this leaf edits no shared file.
