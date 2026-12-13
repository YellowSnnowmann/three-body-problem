# H4 K1: the contract-chart scaling obstructs the requested S4a transfer

Lemma `h4-k1-data-cart-s4a`. Program:
[h4-k1-data-cart-s4a.chem.py](h4-k1-data-cart-s4a.chem.py).

**Status: refuted as posed; a corrected transfer is proved conditionally below.** The requested
conjunction has two false clauses.

1. In the actual contract chart, the clocked remainder of weight `a` is `O(p^(a-5))`, not
   `O(p^(a-3))`. The two missing powers come from `u_j = b_j/p^2`, `v = (C-sigma p)/p^2`, and,
   when the action time is used, `t_I = (I-1)/p^2`. Thus the required reindexing is `n+5`, not
   `n+3`.
2. The actual first nontrivial normal-form map has a generically nonzero `p^4` displacement in
   `v`. Hence `||Phi~_n-id|| <= C p^6 d^-9` is false. Section 3 computes its leading coefficient
   from the quadrupole; this is not merely a failure of the previous estimate.

The correct conditional conclusions are

    ||Z_n||_{C^9} <= C_n d^-9 p^(n-5),
    ||Z_(n+5)||_{C^9} <= C_n d^-9 p^n,
    ||Phi~_n-id||_{C^9} <= C p^4 d^-9.

Consequently `beta0 = beta0' = 9`, `beta1 = 0`, and the downstream ledger still has `b0 = 36`.
The intrinsic construction threshold can remain free of `d`. These corrections do not close G1,
G2, H6, or H7.

## 0. Sources and joins

Read for this attack:

* Note 183, lines 21 to 125, **read**. Used for `p`, `sigma`, `C`, `v`, the normal form, and the
  `chi` clock. Note 184, lines 45 to 190, **read**. Used for `t_I` and the section coordinates.
  Note 95, lines 33 to 50 and 110 to 113, **read**. Used for the exact interaction and Kepler
  identities.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 4, **read**. Used
  for `Z_6 = -(Psi-A Psi)`, `G_6 = chi Z_6`, and the orders of the later generators.
* [r2-g1-h21-averaging-primitive-no-small-divisors](r2-g1-h21-averaging-primitive-no-small-divisors.md),
  sections 0 to 4, **read**. Used for the exact formula
  `chi F = I^3 (2 pi)^-1 int (s-pi) F o g_s ds` and its sign.
* [h21-return-map-differentiated](h21-return-map-differentiated.md), sections 1, 3, 6, 7 and 7a,
  **read**. Its independent count already gives `kappa = 5`; section 7 has exactly the two losses
  found here. Its formula `C = |s|c + p(|s|^2-1)/(2 rho Lambda)` is checked in section 1 below.
* [h41-section-chart-uniform](h41-section-chart-uniform.md), sections 1 to 3 and 6, **read**, and
  [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0, 1, 4,
  7, 8, **read**. Used for the exact S4a statement and the `b0` ledger.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 5,
  **read**. Used for the chart and clock, not for its unproved CH hypotheses.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) and
  [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full**. They
  remain the two inherited hypotheses H1 and H2 of the conditional upper bound in section 5.
* [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), **read in full**. The
  short reality argument needed here is repeated in section 5 rather than treated as a new join.
* The previous version of this leaf and [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md),
  **read in full**. Their error was to stop at the unscaled Kepler chart and call JC a read join.

No outside paper is used. Cauchy on a polydisc, holomorphic ODE dependence, Taylor with integral
remainder, and the identity theorem are textbook facts, **not looked up**. No float run is used.
The program uses exact rationals only.

The only inherited sorries in the corrected upper bound are:

* **H1.** The `d`-free weighted induction: `|Z_a| <= C_a p^a |y|^-3` and
  `|G_s| <= C_s p^s |y|^-3` on the anisotropic Cartesian tube, with centre-preserving flows. Its
  own R/N/S/J/O/D1 hypotheses, including the S1/S2 repair, remain open in its leaf.
* **H2.** Direction (I) of the inverse outer Kepler chart on the arc tube. Its refuted forward
  direction is not used. On the arc its Lambda band is proved in section 4 below; the remaining
  tube inclusion and its constants are still inherited.

The contract-chart formulas, the extra `p` scalings, the clock pullback, equivariance, and reality
are derived here. They are no longer unnamed chart identifications.

## 1. The actual contract chart

Put `r = |q|`, `s = q x u`, `b = u x s-q/r`, `I = a^(1/2)`, `Y' = p^2 Y`, `V' = V/p`, and

    Lambda = |Y' x V'| = p H,       C = (|L|^2-1-rho^2 H^2)/(2 rho H),
    v = (C-sigma p)/p^2,             (u_1,u_2) = (components of b)/p^2.

There are two time coordinates in the literature for this interface:

    t_B = tau/p^2 = -rho B/p^2,       t_I = (I-1)/p^2.

The corrected-interface-contract uses `t_B`; note 184 uses `t_I`. Both are covered below. The
parameter `p` is frozen, not a differentiation variable.

Since `|L|^2 = |s|^2+rho^2 H^2+2 rho |s| H c`, the definition of `C` is exactly

    C = |s| c + p (|s|^2-1)/(2 rho Lambda).                         (1)

At fixed `L` and `p`, `C` is a function of `Lambda` alone and

    dv/dLambda = C_H/p^3,
    C_H = -(|L|^2-1)/(2 rho H^2)-rho/2 <= -rho/2                  (2)

for `|L| >= 1`. This derivative is nonzero and mass-bounded on the arc. It is the source of the
sharp counterexample, not an optional chart convention.

The other chart functions are explicit. The frame is

    k = s/|s|,  m = (Y' x V')/Lambda,  c = k.m,  l = sqrt(1-c^2),
    f = (k-cm)/l,  g = m x f,  i = (m-ck)/l.

The outer apse angle and position angle are obtained without `arccos` from

    E_phi = ehat.f + i ehat.g,       E_theta = N.f + i N.g,
    d phi = -i dE_phi/E_phi,         d theta = -i dE_theta/E_theta.

If `nu` is the true anomaly in `(ehat,nhat)`, then `E_theta = E_nu E_phi`, so `theta = nu+phi`
modulo `2 pi`. The inner eccentric longitude `F` and mean longitude `lambda` obey

    lambda = F-kappa sin F+eta cos F,
    d lambda = (1-kappa cos F-eta sin F)dF-sin F d kappa+cos F d eta.  (3)

On the tube `r`, `|s|`, `l`, `e`, and the denominator in (3) are bounded away from zero. Thus (3)
and the explicit formulas for `a`, `b`, `I`, `k`, `f`, `g`, `i` give `d`-free Cartesian partials
for every unscaled inner row and for `phi` and `theta`. This proves the former JI and JC chart
joins. The divisions by `p^2` in `u`, `v`, `t_B`, and `t_I` must still be counted.

## 2. The first obstruction: two powers of `p`

Let `F` have the H1 bound `|F| <= N p^a |y|^-3`. Cartesian Cauchy on the H1 tube gives

    |F_{Y'}| <= C N p^a |y|^-4,     |F_{V'}| <= C N p^a |y|^(-5/2).

Direct differentiation of `tau`, `Lam`, the eccentricity vector, and the frame therefore gives the
following physical-time rows. The last column uses `c_chi = |Y'|^2/(p^3 Lambda)` at the same
point and `|y| >= 1/16`.

| row | bound on `X_F f` | after multiplication by `c_chi` |
|---|---:|---:|
| unscaled inner `a,b,I,lambda,kappa,eta` | `C p^a |y|^-3` | `C p^(a-3)` |
| `tau` | `C p^(a+1) |y|^(-9/2)` | `C p^(a-2)` |
| `Lambda`, frame, `nu`, `phi`, `theta` | `C p^(a+1) |y|^-3` | `C p^(a-2)` |
| `u_1,u_2` | `C p^(a-2) |y|^-3` | `C p^(a-5)` |
| `v`, by (2) | `C p^(a-2) |y|^-3` | `C p^(a-5)` |
| `t_I` | `C p^(a-2) |y|^-3` | `C p^(a-5)` |
| `t_B` | `C p^(a-1) |y|^(-9/2)` | `C p^(a-4)` |

For example, `X_F Lambda = O(p^(a+1)|y|^-3)` and (2) give exactly
`X_F v = (C_H/p^3) X_F Lambda = O(p^(a-2)|y|^-3)`. The clock removes three more powers. No
pointwise cancellation can restore the two powers removed by the definition of `v`.

The same count applies to displacements. H1 gives inner `O(p^6)` and scaled outer `O(p^7)`, so

    Delta u_j = O(p^4),   Delta v = O(p^4),   Delta t_I = O(p^4),
    Delta t_B = O(p^5),   unscaled inner = O(p^6),   scaled outer = O(p^7).  (4)

The next section shows that the `p^4` in `Delta v` is attained by the actual normal form.

## 3. Exact quadrupole counterexamples

### 3.1 A regular point of the arc

Take a circular inner orbit of radius one in the `e_1,e_2` plane, and write

    q(s) = (cos s,sin s,0),       Y' = N(beta) = (cos beta,0,sin beta).

Here the scaled outer radius is `r=1`. Choose `V' = -speed e_beta`, where
`e_beta = (-sin beta,0,cos beta)` and `speed^2 = 2(K-d/rho)`. Then

    Y' x V' = speed e_2,  Lambda = speed,  c = e_3.e_2 = 0,  tau = d.

For small `d` this has `a=1`, `b=0`, `|c| <= 1/2`, `tau` in the arc band, and Lambda in the band
proved in section 4. The outer eccentricity is near one, not zero. In particular all chart
denominators are regular. Direct differentiation in the outer Cartesian variables gives, for a
function `W(Y')`,

    {Lambda,W}_out = W_beta.                                      (5)

This is the clean `p -> 0` limiting geometry. To put the example in the contract's fixed `v`-ball,
tilt the inner plane by `O(p)` and use (1) to choose `c` so that `v` has a prescribed finite value
`v_0`. For the circular case this is simply `c = sigma p+p^2 v_0`. If the `t_I` band is used, also
deform to `I = 1+d p^2` and choose `c` from (1) in the same way. These deformations are `O(p)` in
the chart derivatives. Thus evaluating at the actual tilted point changes the leading coefficients
below only by `O(p)`; the computations at `c=0`, `I=1` are their limits, and no leading coefficient
acquires a zero.

The scaled quadrupole, obtained by expanding note 95's interaction to second order in `q`, is

    psi_6 = gamma/(2 |Y'|^3) (3(N.q)^2-q.q).

On the circular orbit its oscillatory part is

    psi~ = 3 gamma cos^2(beta)/(4 |Y'|^3) cos(2s).                (6)

### 3.2 The clocked remainder really has the `a-5` order

At order six `Z_6 = -(Psi-A Psi)`, so its leading term is `-p^6 psi~`. At `beta = pi/4` and `s=0`,
(6) gives `psi~_beta = -3 gamma/4`. With (5), the bracket factor `p/rho`, and (2),

    d Lambda/dt = 3 gamma/(4 rho) p^7 + O(p^8),
    dv/dt = 3 gamma C_H/(4 rho) p^4 + O(p^5).

Since `r=1`, the clock is `c_chi = 1/(p^3 Lambda)`, hence

    dv/dchi = 3 gamma C_H/(4 rho Lambda) p + O(p^2).               (7)

By (2), the absolute leading coefficient is at least `3 gamma/(8 Lambda)`, which is nonzero.
This is the actual order-six remainder in the actual contract row. It confirms `a-5 = 1`, and
refutes the general claim that every clocked contract row is `O(p^(a-3))`. In particular the
order-six instance cannot support a `C d^-9 p^3` estimate as `p -> 0` at fixed `d`.

### 3.3 The actual near-identity map is not `O(p^6)` in `v`

The primitive formula and (6) give, on the circular orbit (`I=1`),

    U := chi psi~ = 3 gamma cos^2(beta)/(8 |Y'|^3) sin(2s).

The first generator is `G_6 = -p^6 U+O(p^8)`. At `beta = s = pi/4`, `U_beta = -3 gamma/8`.
Consequently its time-one map satisfies

    Delta Lambda = 3 gamma/(8 rho) p^7 + O(p^8).

Later generators start at weight seven and cannot change this leading term. The composition order
also does not matter: maps before `Phi_6` alter the point only at higher order. Therefore, for
every `n >= 7`, the actual composite map has

    Delta v = 3 gamma C_H/(8 rho) p^4 + O(p^5),                   (8)

and the absolute leading coefficient is at least `3 gamma/16` by (2). Division by `p^6` is
unbounded as `p -> 0`. The inverse map has the negative leading displacement, so the same
obstruction applies in either chart direction. This refutes the requested `C p^6 d^-9` bound, and
proves that the `p^4` in (4) is not an artefact of a coarse estimate.

## 4. The arc Lambda band, and the inverse chart

The band J3 needed by H2 is available on the arc with `d`-free endpoints. Indeed
`rho H = |L-s|`, `|L| = rho sqrt(K)/p`, and `|s| <= 11/10` on the arc, so

    sqrt(K)/2 <= Lambda = pH <= sqrt(K)+11p/(10 rho) <= 2 sqrt(K)   (9)

for `p <= 10 rho sqrt(K)/11`. The lower bound is the arc fact `pH >= sqrt(K)/2`. Thus take
`Lambda_- = sqrt(K)/2` and `Lambda_+ = 2 sqrt(K)`.

H2 then supplies a `d`-free `sigma'` for which the explicit inverse `Psi` maps the chart tube
(width `sigma'd` in `tau`, `sigma'(1-e_0)` in `theta`, and `sigma'` elsewhere) into the Cartesian
H1 tube. On the arc `1-e_0 >= c_1 d`. Only this inverse direction is used. The counterexamples to
the forward global chart remain untouched.

The formulas of section 1 give a contract-chart polydisc inside this inverse-chart tube, with
radii `r_0 d` in `theta`, `t_B` (or `t_I`), and `r_0` elsewhere. The shrink `r_0` is `d`-free.
For `t_B`, a variation `r_0 d` changes `tau` by only `p^2 r_0 d`; for `t_I`, it changes `I` by
`p^2 r_0 d`. A variation `r_0` in `v` changes `C` by `p^2 r_0` and Lambda by `O(p^3 r_0)`. These
are smaller than the inverse-chart widths. The remaining formulas are `d`-free local diffeomorphisms
by section 1.

## 5. Corrected conditional transfer

Assume H1 and H2. The table in section 2, with `|y|^-1 <= 16`, gives a `d`-free supremum bound
`C_a p^(a-5)` on the completed contract-chart remainder. Apply Cauchy once to that completed
field on the polydisc of section 4. A multi-index with `i` derivatives in the radius-`d`
coordinates and `j` elsewhere costs at most

    (i+j)! r_0^(-i-j) d^-i <= 9! r_0^-9 d^-9,       i+j <= 9.

The same argument applied to (4), after one Cauchy use on the completed near-identity map, gives
`C p^4 d^-9`. This proves the three displays in the status paragraph. Applying the remainder
estimate at weight `a = n+5` gives the contract's `p^n` normalization. Hence

    beta0 = 9,  beta1 = 0,  beta0' = 9,
    b0 = beta0+27 beta1+27 = 36,  b1 = 0.                           (10)

The threshold for these estimates is the H1/H2 construction and bootstrap threshold, so it is
`d`-free. This does not assert a `d`-free threshold for every downstream smallness demand.

**Clock pullback.** If `E o Phi = E_N+Z_a`, canonicity gives the exact field in normal-form
coordinates as `X_(E_N)+X_(Z_a)`. In `chi` time it is multiplied by `(R^2/H) o Phi`, not by a
clock magically evaluated at an unrelated point. Phi keeps the Cartesian centre, and the H2
bootstrap keeps Lambda in a fixed band, so the old-point clock has the same bound
`C |y|^2 p^-3`. Cauchy is applied only after this completed pullback. This derives the former JZ
join without identifying two different clocks.

**Equivariant slice.** Each generator is invariant under diagonal rotation and preserves `L`.
Its flow is therefore equivariant. All contract functions above are invariant under rotation
about `L`, so their rates descend to the quotient. Restricting to `g = g_0` changes only the
representative by a rotation about `L`; it adds no rate to these invariant functions. This derives
JR, including the slice restriction.

**Reality.** The data, circle action, primitive, and constant real bracket preserve the reflection
`F*(z) = conjugate F(conjugate z)`. Thus the generators and remainders are real on real points.
Their real-time flows preserve real points, as does the explicit chart. At a real point the real
partial derivatives are the complex partial derivatives in the real coordinate directions. Hence
the complex Cauchy bounds above are exactly the requested real `C^9` bounds.

## 6. Consequences for the parent claims

* H41'(A) asks for a chart change tending to the identity. The sharp `p^4 d^-9` estimate still
  supplies that for fixed `d`, conditionally on H1/H2. The stronger `p^6` claim must be withdrawn.
* H41'(D) is normalized with remainder `p^n`. Use normal-form order `n+5`, not `n+3`. Since the
  order shift does not alter `d`, the ledger (10), `b0 = 36`, and `b1 = 0` survive. This also
  agrees with the independently computed `kappa = 5` in h21-return-map-differentiated.
* Any consumer that used `p^6` for a uniform smallness threshold must recompute it. For example,
  making the chart error `O(1)` uniformly from `C p^4 d^-9` asks `p <= c d^(9/4)`; keeping it below
  a further radius of order `d` asks `p <= c d^(5/2)`. The construction threshold being `d`-free
  does not remove these separate downstream conditions.
* G1, G2, H6, and H7 remain open. H1 still contains its unwritten S1/S2 repair and open data
  joins, H2's tube constants remain inherited, and no second agent has checked this new chain.
  Under the strict rule this leaf is not closed.

## 7. Checks

Run

    uv run chemlean three_bodies/leaves/h4-k1-data-cart-s4a.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-cart-s4a.chem.py

The program checks the chart-scaling exponents, the quadrupole primitive coefficients, the two
nonzero counterexample coefficients, the Lambda band arithmetic, the Cauchy count, and the
corrected ledger in exact rationals. It runs ten theorems and reports
`not finished (10 theorems; resting 1 on sorry)`. `--sorries` lists exactly H1 and H2 from the
corrected conditional upper bound. The refutation in section 3 does not rest on either sorry.
`uv run ruff check` and `uv run ruff format --check` both pass on the program. No float run was
used, and no file other than this leaf's two owned files was edited.
