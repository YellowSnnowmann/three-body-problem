# R2 G2. S6c: the constants of S4a are the same over the family in (E, L)

Lemma `r2-g2-family-constants-s6c`. Serves G2-H41chart. Kind: new math.
Program: [r2-g2-family-constants-s6c.chem.py](r2-g2-family-constants-s6c.chem.py).
`--sorries` lists three named sorries (INDUCTION, COMPLEX ROTATION, CAUCHY).

**Status: proved-conditional.** Given the induction theorem of
[r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md),
S6c follows by hand, and the algebra of the reduction is checked in exact
rationals. The statement as given needs six corrections (section 1). One of them
is that the Cauchy estimates in `pE` asked for do not hold on a fixed complex disc
and are not needed. S4a itself is **not** proved here. The analytic input is not
shown here: it is the data D1 to D4 and the tube N0 below, taken from other leaves.

## 0. Sources, and joins made by reading

Read, for this leaf:

* [h41-section-chart-uniform.md](h41-section-chart-uniform.md), sections 1, 2, 6 and 8
  (where S4a and S6c are stated). **Read.**
* [r2-g1-h21-induction-and-p-analyticity.md](r2-g1-h21-induction-and-p-analyticity.md),
  sections 0 to 6. **Read.**
* [r2-g1-h21-fixed-parameter-reduction.md](r2-g1-h21-fixed-parameter-reduction.md),
  sections 1 to 4. **Read.**
* [r2-g1-h21-data-exact-weights.md](r2-g1-h21-data-exact-weights.md), sections 1 to 5. **Read.**
* [r2-g2-normal-form-domain-contains-arc.md](r2-g2-normal-form-domain-contains-arc.md),
  sections 0 to 2 (the set K and N0). **Read.** Its sections 3 on were not read.
* [Note 183](../notes/183-b-polar-torque.md), lines 1 to 110 (sections 1 and 2): the
  definitions of `p, C, v, c`, the normal form (1), and the sentence that all generators are
  rotation invariant. **Read.** Not rederived.
* Notes 52, 95, 184, 185: **not opened.** Whatever rests on them is inherited as quoted.
* Cauchy estimates, the identity theorem, the implicit function theorem: textbook, **not looked up**.

Joins that no program checks:

* **D.** The data D1 to D4 of the induction leaf: `Psi = p^6 psi` holomorphic and bounded on a
  complex tube times a disc in `p`; `rho B = p^2 rho J'`; bracket `{,}_in + (p/rho){,}_out`;
  the Kepler circle action free of `p`. D1 is `r2-g1-h21-data-exact-weights`, itself
  proved-conditional (section 4 there). D2 to D4 are as stated there.
* **N0.** The tube `T_sigma` around the real set `K` of the domain leaf, with `sigma >= sigma0 d^s`
  (that leaf's N0). Same status there: demanded of H21, not settled.
* **Act.** The inner action-angle coordinates `(lambda, I, kappa, eta)` are holomorphic on the
  tube and `H0 = -1/(2 I^2)` (note 52 via the h21 leaf, J3). Not re-checked.
* **V.** The chart variables of note 183 section 2: `C = (|L|^2-1-rho^2 H^2)/(2 rho H)`,
  `v = (C - sigma p)/p^2`, `b = p^2 (u1 i + u2 g)`. Taken as written.

## 1. The statement, read, and its corrections

Given: for all `(E, L)` with `|E+1/2| <= d p^2`, `|L| = rho sqrt(K)/p`, the constants `C_n, B_n`
of S4a are the same. Precise version: the change `Phi_n` can be chosen on the quotient by
rotation, analytic in `(pE, p)` on a fixed complex polydisc, equivariant, with Cauchy
estimates in `pE` and `p`; (a) analytic at `p = 0`, (b) equivariance inherited, (c) uniform.

Six corrections.

1. **`E` is not a parameter of `Phi_n`.** `Phi_n` is built on phase space from the function
   `E_{p0} = -1/(2I^2) + rho p0^2 J' - Psi` and the circle mean of `H0`. The value of the energy
   never enters. `pE` appears only afterwards, as the value of one function on the space.
   So there is nothing to be analytic in. The right extended object is the 8-dimensional
   reduced space with `I` (or `E`) as a coordinate. See section 3.
2. **The quotient is not one space.** The reduced space depends on `p`: it is
   `N_p / SO(2)` with `N_p` the level set of `L`. Section 3 shows it is an analytic family,
   trivial in `p` through `p = 0`, so "same constants" has a meaning.
3. **Cauchy in `pE` on a fixed complex disc is false for the return map and not needed.**
   Section 5. The usable radius is of order `sigma p`. The real comparison lemma with `pE`
   frozen as a coordinate replaces it.
4. **Uniform in a larger family than asked.** The constants are the same for every real point
   in `K`, which allows `a in [7/10, 13/10]`, that is `|pE|` up to `O(p^-2)`, not only `|pE| <= d`.
   `d` enters through the domain only (`K` and `sigma0 d^s`), as it does in S4a.
5. **The chart variable `v` zooms in.** `kappa, eta, C - sigma p` are `p^2` times `u1, u2, v`.
   Passing to the chart divides the remainder by `p^2` and gains `p^2` per derivative: the
   order `n` of S4a drops by 2, nothing else. Section 6.
6. **Analytic at `p = 0` means: for each finite `n`, in the scaled variables.** In the chart
   variables the *main part* of the return map is not claimed analytic in `p`
   (divisibility by `p^2` needs parity of the quadrupole, a separate fact), and the reduced
   *symplectic form* has a pole of order one in `p` in its outer block. Section 7.

## 2. The theorem

Notation. `xi = (q, u, Y', V')` scaled variables (`Y' = p^2 Y`, `V' = V/p`),
`s = q x u`, `h' = Y' x V'`, `ell = h' + (p/rho) s`. Then `ell = (p/rho) L`. The level set
`L = (rho sqrt(K)/p) e3` is `N_p = { ell = sqrt(K) e3 }`.
`T = T_sigma` is the complex tube of N0, `P_n(d)` the disc of the induction theorem
(radius `p*_n(d) > 0`, shrinking with `n`, depending on `d` through `sigma0, r0, R0, t*`).

**Theorem S6c (corrected).** Assume D, N0, Act. Fix masses, `d`, `n`. Then there are `p*_n(d)`,
`C_n(d)` and a holomorphic, real map `Phi(xi, p) = (Phi_p(xi), p)` from `T' x P_n` to `T x P_n`
(`T'` a fixed narrower tube, width a fixed fraction of `sigma`) with:

1. `Phi_p` is canonical for the bracket `{,}_p`, equal to the identity up to `O(p^6)`
   (inner) and `O(p^7)` (outer), commutes with rotation, and `ell o Phi_p = ell` on all of `T'`.
2. `E_p o Phi_p = -1/(2I^2) + rho p^2 J' - p^6 psibar + p^12 D + R`, with `R = p^n R~`,
   `|R~| <= C_n(d)` on `T' x P_n`, and `psibar, D, R~` holomorphic.
3. **(Reduction.)** There is a holomorphic family `Sigma_p` of 8-dimensional complex
   manifolds, with a trivialisation `Sigma_p ~ Sigma_0` holomorphic in `p` through 0, such
   that `Phi_p` descends to `Phibar_p : Sigma_p -> Sigma_p`, holomorphic in `(zeta, p)`, with
   `|Phibar_p - id| <= C p^6` and `R` descending to `Rbar` with the same bound `p^n C_n(d)`.
4. **(Family.)** `C_n(d)` and `p*_n(d)` do not depend on `E`, on the direction of `L`, or on
   `|L|` beyond `p`. Every real `(E, L)` whose energy surface meets the real set `K` is covered.
   The C^9 norms of `Rbar` in the trivialising coordinates, taken with `I` (hence `E`) as one
   extra variable and `p` as a parameter, are at most `C_n'(d) p^n`. (Derivatives in `p` itself lose
   `p^-1` each, since `p^n R~` has `d_p^j ~ p^(n-j)`; none are needed, as `p` is fixed on each surface.) By restriction they hold on each surface
   `{E, p fixed}` with the same constant. This is S6c.

S4a itself (that the chart of H41 is a near-identity image of these coordinates, with the arc
inside) is the domain leaf and the h41 chart. It is not touched.

## 3. Part (a): the reduced space, analytic through `p = 0`

**Step 1. The level set.** `L = s + (rho/p) h'`. On `L = (rho sqrt(K)/p) e3` this is
`h' = sqrt(K) e3 - (p/rho) s`. The right side is a polynomial in `p`: no `1/p` is left, and at
`p = 0` it says `h' = sqrt(K) e3` (the outer Kepler problem with angular momentum `sqrt(K)`).
The program checks the identity at three values of `p` (exact).

`N_p = { ell(xi, p) = sqrt(K) e3 }`, with `ell` polynomial in `(xi, p)`. Its differential
in `(Y', V')` has rank 3 when `Y'` and `V'` are not parallel, and `|h'| >= sqrt(K)/2`
on `T` for small `p`. So `N_p` is a complex submanifold of dimension 9, depending
holomorphically on `p` through `p = 0`.

**Step 2. A holomorphic slice.** Rotation about `e3` acts on `N_p`. Let `w = h' x s`. It is
polynomial in `xi`, orthogonal to `e3` on `N_p` (there `w = sqrt(K) e3 x s`, checked exactly), and it
rotates with `xi`. So
`Sigma_p = { xi in N_p : s_1 = 0, s_2 < 0 }` meets each rotation orbit once, because
`w_1 = -sqrt(K) s_2` and `w_2 = sqrt(K) s_1`. (This is the slice `g = g0` of the h41 leaf,
`g` being along `h x s`.) It needs `s_perp = (s_1, s_2) != 0`, which is `l > 0`. On `K`,
`l >= 0.66` and `|s| >= 0.7`, so `|s_perp| >= c0 > 0` (by `|s_perp|^2 = |s|^2 - s_3^2` and
`|c| <= 3/4` up to `O(p)`; this is read from `K`, join N0).

The slice map `pi(xi) = R(xi) xi` with `R(xi)` the rotation about `e3` by the angle with
`cos = -s_2/|s_perp|`, `sin = -s_1/|s_perp|` is holomorphic in `(xi, p)`, where `|s_perp|` has
the branch near its real positive value. It sends `s_perp` to `(0, -|s_perp|)`, and
`pi(R' xi) = pi(xi)` for every rotation `R'` about `e3`. The program checks both on a sample
(including a rotation with `cos = 3/5`, `sin = 4/5`).

**Step 3. A trivialisation.** Coordinates on `Sigma_p`: `(q, u)` with `s_1 = 0` (five
complex dimensions, free of `p`), then `H = sqrt(K) e3 - (p/rho) s` (a known polynomial),
`(y_1, y_2)` for `Y'` with `y_3 = -(H_1 y_1 + H_2 y_2)/H_3`, and the number `r` with
`V' = (H x Y')/|Y'|^2 + r Y'`. Then `Y' x V' = H`. This is `5 + 2 + 1 = 8`. All maps are
holomorphic in `p` through 0, with `H_3 >= sqrt(K)/2` and `|Y'| >= 1/16` on `K`, and
the inverse is the same kind of formula. So `Sigma_p ~ Sigma_0` holomorphically in `p`.
This is the sense in which the reduced spaces for different `L` are one space.

**Step 4. The map.** `Phi_p` preserves `ell` (part 1) so it maps `N_p` to `N_p`, and commutes
with rotation, so `Phibar = pi o Phi_p |_Sigma` is well defined and holomorphic
(a composition). `pi(xi') - xi' = (R(xi') - 1) xi'` is small if `xi'` is close to a point of
`Sigma`: `|Phibar - id| <= (1 + C)|Phi_p - id| = O(p^6)`.

**Step 5. The field.** In the `tau` clock the field of `E_p` is
`omega(I) d/d lambda + p^3 X_1(xi; p)`. The weights are: `H0` 0; `rho B` in scaled outer
variables 3 (induction leaf, W2); the inner field of `Psi = p^6 psi` is 6; its outer field 7.
The program lists them. `X_1` is holomorphic and bounded on `T x P` (D1, D2). In the outer
clock `chi` (`dchi = p^3 dtau` up to a factor analytic in `p`), the field is
`p^-3 omega d/d lambda + X_1`. So **the only singular part at `p = 0` is `p^-3 omega(I)`, in
the direction of `lambda`.** This is the "pull out `p^3`" of the statement. The sixth power is
inside `X_1`, as a factor `p^3` of a regular term. After the normal form `omega` is a function
of `(I, p, slow variables)` free of `lambda`, holomorphic.

**Step 6. The clock constant.** `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` with `|L| = rho sqrt(K)/p`,
`H = |h'|/p` gives
`rho^2 (K - |h'|^2) - p^2 = 2 rho p sqrt(K) s_3 - p^2 (|s|^2 + 1)` on `N_p` (exact, checked),
hence `C = sqrt(K) s_3/|h'| - p (|s|^2+1)/(2 rho |h'|)`. It is holomorphic in `(xi, p)`
through `p = 0`, and `C|_{p=0} = s_3`. The division by `p` hidden in `H = |h'|/p` and in `|L|`
cancels. The chart variable `v` is `(C - sigma p)/p^2`, which is a different matter (section 6).

So (a) holds in the scaled variables: the reduced data `(Sigma_p, Phibar, X, C)` are
holomorphic in `p` through `p = 0`, for each finite `n`.

## 4. Part (b): equivariance is inherited

* Every generator `G_s = chi(Z_s)` is rotation invariant if `Z_s` is: the circle mean `A` and
  the primitive `chi` act on `(q, u)` by an action that commutes with simultaneous rotation
  (D4), so they preserve invariance; brackets of invariants are invariant (the bracket is
  rotation invariant); `rho B` and `Psi` are invariant. This is already the induction
  leaf, steps 1 to 4. Nothing about `E` or `L` is used.
* The time-one map of an invariant `G` for `{,}_p` commutes with rotation, and
  `{L_i, G}_p = 0`, so `ell` is constant along it: `ell o Phi_p = ell`. This is the
  fixed-parameter leaf section 3 (i). Here `{L_i, G}_p = 0` for all three `i` needs invariance under the
  full SO(3), not only rotation about `e3`; the induction leaf gives invariance of its generators, read
  as SO(3). At `p = 0` the identity `ell o Phi_0 = ell` follows by
  continuity (and `Phi_0 = id`).
* **Complex rotations.** `Phi_p` is holomorphic and commutes with the real rotations about
  `e3`. The map `theta -> Phi(R_theta xi) - R_theta Phi(xi)` is holomorphic on the strip
  `|Im theta| < c sigma / |xi|` (as long as `R_theta xi` stays in the domain) and zero on the
  real axis (for real `xi` by equivariance; for complex `xi` by a first identity theorem in `xi`, which
  needs `K` and `T'` rotation invariant: `a, b, c, |Y'|, tau` are, but the tube metric is not
  stated, a hand join), so it vanishes on the strip. The slice rotation `R(xi)` has `|Im theta| <= C sigma /
  |s_perp| <= C' sigma`. So equivariance applies to `R(xi)` after a fixed loss of width
  (shrink `T'`). This is the sorry COMPLEX ROTATION: the argument is a one-line identity
  theorem, not written out beyond this.
* Hence `Phibar` is independent of the choice of representative on the orbit, and
  `Rbar = R` restricted and projected obeys the same bound as `R`.

## 5. Part (c): uniform, and the pE-direction

**The bound is a sup over the tube.** The induction theorem gives `|R~| <= C_n(d)` on
`T' x P_n`, with `T', P_n` fixed by `n, d, sigma0`. Nothing in `E` or `L` appears. The real points
of any energy surface `{E_p = E}` through `K` lie in `T'`. So the same `C_n(d)` bounds `R` on every
such surface. That is the family statement. In particular `|pE| <= d` is more than needed.

**C^9 with parameters as variables.** On `Sigma` use the coordinates of Step 3, plus `I` (equivalent
to `E` at fixed other chart coordinates) and `p`. The remainder `Rbar = p^n R~bar`, with `R~bar`
holomorphic and bounded on a polydisc of fixed width in all of these variables. Cauchy
(T1) gives all derivatives of order at most 9 in `(zeta, I)` (not in `p`, see above) on a smaller polydisc, with
`C_{n}'(d)` depending on the width only. The restriction to `p = p_0` is a coordinate slice. The surface `E = E_0` is a coordinate slice only
after replacing `I` by `E` as coordinate. This change is holomorphic with bounds free of `p`, because
`dE/dI = I^-3 (1 + O(p^2))` is bounded below on the tube (implicit function theorem, T1, not looked up),
so derivative norms change by a fixed factor only. Hence
the `C^9` constants of S4a on every `(E, L)` are bounded by the extended constants: S6c.
(The sorry CAUCHY is this step.)

**The `pE` direction.** `E = -1/(2I^2) + rho B - p^6 psibar + ...`, so
`dE/dI = I^-3 (1 + O(p^6))` and `d I/d(pE) = p^2 I^3 (1 + O(p^6))`. Each `d/d(pE)` costs
**`p^2`** on a function holomorphic in `I`. That makes `E`-derivatives of the remainder
*smaller*, not larger.

For the return map the story is different: the return time is `p^-3 2 pi Omega_0` and the
inner phase advances by `omega(I) p^-3 2 pi Omega_0`. So `d/d(pE)` of the phase shift is of
size `p^2 p^-3 = p^-1` (large, a real twist). In the scaled variable `Lambda = mu lambda`,
`mu = p^3 d^2` (h41 section 6), it is `p^2 d^2`: small. The program lists these exponents.

**Complex `pE` has radius `~ sigma p` only.** Let `pE` have imaginary part `r`. Then `Im I ~ p^2 r`,
`Im omega ~ 3 p^2 r`, and over one outer revolution `Im lambda` drifts by `~ 3 p^2 r p^-3 2 pi Omega_0
= O(r/p)`. To keep the exact orbit inside the tube (width `sigma`), `r <= c sigma p / Omega_0`.
So the claim "Cauchy estimates in `pE` on a fixed complex disc" is **false for the exact return
map** (the orbit leaves the tube), and a Cauchy estimate with radius `~ sigma p` would
lose `p^-1` per derivative, worse than the real route. **Use instead** the real comparison
lemma of h41 section 6 with `pE` (equivalently `I`) as one more coordinate with zero velocity:
its constants are controlled by `C^k` norms of the field in the scaled system, where the
`pE` derivative of the field has weight `p^2 d^2`, harmless. For the *remainder in the `xi`
variables* (not the return map) a complex `I` disc of fixed width is allowed, and was used above.

## 6. The zoom chart, and where `p^-2` goes

The chart variables are `kappa = p^2 u1`, `eta = p^2 u2`, `c = sigma p + p^2 v` (note 183,
`b = p^2(u1 i + u2 g)`). The map `(u, v, p) -> xi` is analytic in `p` (the chart inverse is analytic in `(b, c)`, join Ch of the
domain leaf, which gives C^10 only on the real set; the argument here needs only real C^9 bounds of
composition, not a holomorphic chart). The exact relation is `C = sigma p + p^2 v`; note 183 has
`c = sigma p + p^2 v + O(p^3)` only near `|s| = 1`. So a function
`F(xi)` holomorphic on `T` becomes `F(p^2 u, ..., sigma p + p^2 v, ...)`, holomorphic in `(u, v, p)`
through `p = 0` on a polydisc of radius `O(1)` (for `|p| < p*`, since `p^2 |u| << sigma`).
A `k`-th derivative in `(u, v)` carries `p^{2k} <= 1`: no loss. The *components* of the
remainder field in the directions `kappa, eta, c` are divided by `p^2` when written in `u, v`.
So `Z = O(p^n)` in `xi` becomes `O(p^(n-2))` in the chart. Since S4a lets `n` be as large as
wanted, this shifts the index by 2 in `n` and changes nothing else. The h41 bookkeeping
`n = N + 27` becomes `n = N + 29`. It is a statement about the constants being finite, not about
analyticity of the main part in the chart.

## 7. Failure modes, and what is and is not claimed

* **Analyticity at `p = 0`.** True for each fixed `n`, on `P_n(d)`, in the scaled variables
  (sections 3 to 5). It is **not** claimed that `p*_n(d)` stays positive as `n -> infinity`. The
  series in `p` is probably only asymptotic (small divisors are absent, but each step shrinks the
  disc and the constants grow like `delta^-(2(n-6))`-type products). S4a has `C_n, B_n` indexed by
  `n`, so only finite `n` is used. The constants are uniform for `p <= p0(d, n) = min(p*_n(d),
  c d^(1/4))` (the second from h41 (B)), not for `p >= p_min`; there is no lower cut-off.
* **Real range of `p`.** The disc is complex. Physical `p` is real and positive. Analyticity
  through `p <= 0` is a device for Cauchy estimates only (as in the induction leaf, section 5).
* **The chart main part.** The return map in the zoom chart needs `Delta c` divisible by `p^2`
  to be analytic at `p = 0`. This follows from the parity of the quadrupole
  (`psi_0` even in `kappa, eta`) and the weights `p^(6+2k)`, but that is not shown here. S6c does not
  need it (section 6).
* **The area form.** The Poisson structure `{,}_p` is analytic through `p = 0` and degenerate
  there. The reduced symplectic form on the section has an outer block `(rho/p) d V' ^ d Y'`
  reduced, a pole of order one. The family `Phibar_p` for different `p` is **not** a canonical
  map of one fixed symplectic space (fixed-parameter leaf, section 4). H42 compares areas at fixed
  `(E, L)` only, using the common coordinates of Step 3. It must not assume one fixed form for all
  `p`.
* **Dependence on `d`.** Unchanged. `sigma0` is of order `d` and `t*` of order `d` (data leaf,
  section 1: `R0 ~ rho K/d`), so `p*_n(d) <~ d^(1/2)` and the constants grow as `d` shrinks. S6c adds
  nothing to this, and removes nothing.

## 8. Sublemmas, and what is shown

| # | Statement | Status |
|---|---|---|
| L1 | `ell = (p/rho) L`; level set `h' = sqrt(K) e3 - (p/rho) s`, analytic through `p = 0` | proved by hand, checked exactly |
| L2 | On `N_p`, `h' x s = sqrt(K) e3 x s`; the slice `s_1 = 0, s_2 < 0`; `pi` rotation-invariant | proved, checked on a sample |
| L3 | Trivialisation of `Sigma_p` by 8 holomorphic coordinates, uniformly in `p` | proved by hand (section 3, Step 3) |
| L4 | `C` analytic through `p = 0`, `C|_0 = s_3` | proved, identity checked exactly |
| L5 | Field `= omega d/d lambda + p^3 X_1` | from the weights of D; the program only restates the weights (not a check) |
| L6 | Equivariance and `ell`-preservation of `Phi_p` | from induction and fixed-parameter leaves |
| L7 | Equivariance for complex angles (identity theorem), loss of width | sorry COMPLEX ROTATION |
| L8 | `Phi_p`, `R~` holomorphic, bounded, `Phi - id = O(p^6)` on `T' x P_n(d)` | sorry INDUCTION (D, N0) |
| L9 | C^9 bounds with `(I, p)` as variables, restriction to each `(E, L)` | hand, from Cauchy; sorry CAUCHY |
| L10 | Cauchy in `pE` on a fixed complex disc | **false** for the return map; replaced (section 5) |
| L11 | Zoom chart: `n -> n - 2` | proved by hand (section 6) |

**Answer.** S6c is true, in the corrected form of section 2, **if** the induction theorem holds
on the tube N0. It then holds for a larger family than asked, and it is nearly a triviality:
the change is built before `E` is chosen, so its constants cannot depend on `E`; the rotation
direction is a symmetry; the modulus `|L|` enters only through the parameter `p`, and the
scaled variables make the parameter holomorphic through 0. What was open in S6c is thus **moved**
into L8: the domain N0 and the data D, which is the first gap of the README ranking. Nothing here
makes that gap smaller. Two parts of the statement as given are wrong or unusable and are
corrected: Cauchy in `pE` on a fixed disc (false), and "analytic in `p` for the chart main part"
(not claimed).

## 9. Checks

`uv run chemlean three_bodies/leaves/r2-g2-family-constants-s6c.chem.py`: 11 theorems, resting on
1 `sorry` (three named parts). `--sorries` lists INDUCTION, COMPLEX ROTATION, CAUCHY. The program
checks: the level set identity, equivariance of the cross product, `w = sqrt(K) e3 x s`, the slice
map and its invariance, the numerator identity for `C`, the exponent arithmetic (weights and `pE` exponents are restated from D, so these two
theorems check addition only) and the dimension count. It proves no dynamics and no analysis. No float run was used. `ruff` and the
full test suite were not run.
