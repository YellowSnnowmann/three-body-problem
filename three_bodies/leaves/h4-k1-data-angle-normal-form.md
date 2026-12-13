# h4-k1-data-angle-normal-form: a regularized inner atlas and the Cartesian N0 tube

Lemma `h4-k1-data-angle-normal-form`, kind reduction. It serves
`r2-g1-h21-induction-and-p-analyticity` (D1 to D4 and N0), and through it G1, G2 and H6.
Program: [h4-k1-data-angle-normal-form.chem.py](h4-k1-data-angle-normal-form.chem.py).

**Status: proved-conditional.** This pass removes the two open geometric reductions of the
previous version. First, section 2 constructs the regularized inner atlas explicitly; no
Delaunay or Poincare theorem is assumed. Second, the normal form is pulled back through the
**inner atlas only**. The outer variables remain Cartesian throughout N0. Consequently the
previous claim that `U_{c sqrt(d)}(K)` is impossible was wrong: counterexample A of the outer
relative-chart leaf concerns analyticity of an *outer Kepler-element chart*, not analyticity
of the Cartesian normal form. Section 7 proves

    Phi_n is real analytic on U_{c_* sqrt(d)}(K),

with `c_* > 0` free of `d`. Thus N0 holds with `s = 1/2` (and also with the smaller, previously
used `s = 1` tube when `d <= 1`). All induction constants and `p*_n` are free of `d`. The
remaining conditions are the named data/read joins in section 0 and the standard analytic
facts whose proofs are indicated. No second-agent whole-chain check has been made, so strict
closure is not claimed.

## 0. Sources and joins made by reading

Read for this leaf:

* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), in full:
  the relative weighted norm, C/M/P/B1/B2, the flow estimate, and the recursion.
* [r2-g1-h21-lie-step-cauchy-weights](r2-g1-h21-lie-step-cauchy-weights.md), in full: the
  corrected loss `3 delta`, Taylor with integral remainder, and the weight table.
* [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), in full: the star
  calculus and reality of Hamiltonian flows.
* [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md), in full, and
  [r3-k1-data-real-identification](r3-k1-data-real-identification.md), in full: D1, its
  derivatives, reality and reflection symmetry.
* [r3-k1-data-real-set-constants](r3-k1-data-real-set-constants.md), in full, and
  [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md), in full:
  the real set `K`, N0, `r0 = 1/16`, `Rq0 = 169/100`, and `|y| <= 4 rho k0/d`.
* [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md), in full,
  and [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), sections 1 to 4: the Cartesian
  circle action and the saturation problem replaced here.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), in full, and
  [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), in full: the arc-only S4a
  interface and counterexamples A/B/C. **The outer chart is not used in N0 below.**
* LEAF_B.md sections H/H6/H7, [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), and
  [H-ROUND3.md](H-ROUND3.md), read. The concurrent Cartesian N0 leaves were read as
  cross-checks, but no step below rests on them.

Named read joins:

* **JD.** D1/D2/D3 and the definition of `K`: `Psi = p^6 psi`,
  `|psi| <= M|y|^-3`, `rho B = rho p^2 J'`, and
  `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`; the real-centre bounds and tube widths. These are
  the cited data leaves, not re-derived here.
* **JR.** Rotation invariance of the Cartesian data and reality of `Psi`, from the weights,
  real-identification, reality, and h21 leaves (all read). Reality of `H0`, `J'`, the bracket,
  and the Kepler flow is also derived directly from their formulas below.
* **JS.** S4a is a separate arc-only transfer. Its chart identification, `Lambda` band, and
  contract-chart joins remain as in the S4a leaf. This leaf proves N0, not S4a.

Textbook facts, not looked up: the inverse/implicit function theorem, Banach's fixed point
theorem, holomorphic dependence of ODE flows, Cauchy on a polydisc, Taylor with integral
remainder, and the identity theorem. The uses are written out below. No paper is cited.
Notes 95 and 183 reach JD/JR through the read leaves; they were not reopened. No float run is
used. Every program number is an exact rational.

## 1. Setting and the anisotropic outer tube

The inner Kepler data are

    r = |q|,  s = q x u,  b = u x s - q/r,  e = |b|,
    a^(-1) = 2/r - |u|^2,  H0 = -1/(2a),  I = sqrt(a),  omega = a^(-3/2).

On `K_in`, `a in [7/10,13/10]` and `e <= 3/10`; hence `r >= 49/100`, `s != 0`, and
`3/5 <= omega <= 2`. The outer mass constant is written `k0` to distinguish it from the set
`K`. For a real centre `(q_r,u_r,y,v) in K`, use coordinate widths

    tau a_q, tau a_u, tau |y|, tau c_m |y|^(-1/2)

in `(q,u,Y',V')`, with `a_q,a_u,c_m` free of `d` (JD). On `K`,

    |y| >= 1/16,  |v| <= sqrt(2 k0) |y|^(-1/2),  |y| <= 4 rho k0/d.

The first two bounds give the required d-free estimate for `J'`; the last is used only for
Euclidean coverage in section 7. No outer angle, eccentricity frame, or `Lambda` band occurs.

## 2. An explicit regularized inner atlas

### 2.1 Two frame charts cover every inclination

For a reference axis `A in {e_z,e_x}`, put, wherever `A x k != 0`,

    E1 = (A x k)/|A x k|,  E2 = k x E1.

Then `(E1,E2,k)` is an oriented orthonormal frame of the orbital plane. Restrict the `A`-chart
to `|A.k| <= sqrt(3)/2`, so `|A x k| >= 1/2`. The two domains cover `S^2`: otherwise both
`|k_z|` and `|k_x|` exceed `sqrt(3)/2`, giving `k.k > 3/2`, impossible. Thus **two**, not an
unproved number of, real-analytic frame charts cover every inclination, including `i = 0,pi`.
The same construction works on a sufficiently small complex neighbourhood, with the bilinear
dot product and principal roots.

Write the eccentricity vector in this frame as

    beta1 = b.E1,  beta2 = b.E2,  e^2 = beta1^2 + beta2^2.

Unlike an argument of periapsis, `(beta1,beta2)` is regular at `e = 0`. For `e > 0`, define
`varpi` by `beta1 = e cos(varpi)`, `beta2 = e sin(varpi)`. These are unnormalised Poincare
coordinates. With `L = sqrt(a)` and `G = L sqrt(1-e^2)`, the usual Poincare radius is
`sqrt(2(L-G)) = e sqrt(2 L alpha)`, where `alpha = (1-sqrt(1-e^2))/e^2 = 1/(1+sqrt(1-e^2))`.
Thus the ordinary Poincare coordinates are just `(beta1,beta2)` multiplied by the nonvanishing
analytic factor `sqrt(2 L alpha)`. Canonicality is not needed for the domain argument; the
pulled-back bracket is bounded in section 4.

### 2.2 The inverse chart in closed form

Let `F = E + varpi` for `e > 0`, where `E` is eccentric anomaly, and let `lambda = M + varpi`.
Kepler's equation becomes

    lambda = F - beta1 sin F + beta2 cos F,                         (K)

with no division by `e`. Put `alpha = 1/(1+sqrt(1-e^2))` and
`D = 1 - beta1 cos F - beta2 sin F = 1 - e cos E`. The perifocal formulas, after rotating by
`varpi`, give the following **explicit regularized inverse**:

    q = a [ (cos F - beta1 + alpha beta2 (beta1 sin F - beta2 cos F)) E1
          + (sin F - beta2 - alpha beta1 (beta1 sin F - beta2 cos F)) E2 ],       (Q)

    u = a^(-1/2) D^(-1)
        [ (-sin F + alpha beta2 (beta1 cos F + beta2 sin F)) E1
        + (cos F - alpha beta1 (beta1 cos F + beta2 sin F)) E2 ].                (U)

Every coefficient is analytic through `beta1 = beta2 = 0`. In particular no first-order series
truncation or equation-of-centre theorem is used. On the real set `D >= 1-e >= 7/10`.

Conversely, for `e > 0`,

    e cos E = 1-r/a,  e sin E = (q.u)/sqrt(a),

determine `E`, hence `F = E+varpi` and `lambda` by (K). At `e = 0`, `F` is the polar angle of
`q` in `(E1,E2)` and `lambda = F`. Thus (Q,U,K) really is the chart inverse, not just a formal
regularization.

**Nondegeneracy at the circular orbit.** It suffices to check the planar Jacobian at
`beta1 = beta2 = 0`; rotations handle every `lambda`. At `lambda = F = 0`, (K) gives
`F_beta1 = 0`, `F_beta2 = -1`, and (Q,U) gives

    q_a = E1, q_beta1 = -a E1, q_beta2 = -2a E2, q_lambda = a E2,
    u_a = -(1/2)a^(-3/2) E2, u_beta1 = a^(-1/2) E2,
    u_beta2 = a^(-1/2) E1, u_lambda = -a^(-1/2) E1.

For a variation with `delta q = 0`, these formulas force `delta a = a delta beta1` and
`delta lambda = 2 delta beta2`. The remaining velocity variation is

    delta u = -(a^(-1/2) delta beta2) E1 + ((1/2)a^(-1/2) delta beta1) E2,

whose determinant in `(beta1,beta2)` is `1/(2a) != 0`. Together with the nonzero `(a,lambda)`
position block, this proves invertibility at `e = 0`. For `e > 0`, independence can also be seen
without quoting Delaunay theory. Variation of `a` at fixed `(E,e,varpi)` changes the energy and
keeps `b` fixed. Variation of `E` keeps `(a,b)` fixed and is nonzero: away from an apsis `q_E != 0`,
and at an apsis `u_E != 0`. Variation of `varpi` rotates the nonzero vector `b`, while variation
of `e` changes its magnitude. Hence the four planar differentials are independent; the two frame
directions supply the remaining two. The inverse function theorem gives the same conclusion
on a complex neighbourhood. Compactness gives uniform chart and inverse Jacobians on the fixed
inner band. This discharges the previous atlas and circular-orbit gaps by construction.

### 2.3 The Kepler action is exactly angle translation

The quantities `a,b,k` are Kepler first integrals. Also `M' = a^(-3/2) = omega` and
`E' = omega/(1-e cos E)`. Therefore, including `e = 0` by direct evaluation or continuity,

    F' = omega/D,  lambda' = D F' = omega.

The flow `g_s` of `I = sqrt(a)` has `s`-derivative `I^3` times the physical-time derivative, so

    g_s(a,lambda,beta1,beta2,k) = (a,lambda+s,beta1,beta2,k).       (G)

For physical `H0`-time `t`, the shift is `omega t`. Every other inner and outer coordinate is
fixed. This is exact at circular and equatorial orbits. It needs no canonicality theorem and no
reverse-time estimate.

## 3. Product tubes and S1/S2

In either chart take a product tube

    T^A_tau = { |Im(lambda-lambda0)| < tau } x P_tau(a,beta1,beta2,k) x T^out_tau,

where `P_tau` is a polydisc with fixed d-free radii and `T^out_tau` is the outer tube of
section 1. By (G), `g_s` translates the real part of `lambda` and fixes everything else. Hence:

* **S1.** `g_s(T^A_tau) = T^A_tau` for every real `s`, with the same centre and outer `y`.
* **S2.** A point at distance `delta` from every boundary has its coordinate polydisc of radii
  `delta` inside the same tube. This is ordinary strip/polydisc nesting.

Both constants are exactly `1`. On a sufficiently small complex tube, (K) has a unique root:
`F -> lambda + beta1 sin F - beta2 cos F` is a contraction on a strip because its derivative is
`beta1 cos F + beta2 sin F`, close to `e cos E`, with `e <= 3/10`. Banach iteration is
holomorphic and locally uniform. Then (Q,U) is holomorphic, `D != 0`, and the frequency is
nonzero. The transition maps between the two frame charts are holomorphic rotations of the
planar coordinates and commute with (G).

D1 transfers by substituting the holomorphic `q` of (Q); `Y'`, `V'`, and `p` are untouched.
Choose the chart polydiscs so their images lie in the original D1 tube. D2 is unchanged. The
inner bracket in a chart is `DF J_in DF^T`, whose entries are real analytic and bounded on the
compact chart tubes. It need not be in constant canonical form for the estimates: its bounded
coefficients merely enter the d-free constants `beta0` and `theta'`.

## 4. The finite Lie induction and closed majorant

The mean and primitive are the orbit integrals of the d-free leaf. In the chart,

    A F = (1/2pi) int F(lambda+s,.) ds,
    chi F = -omega^(-1)(G0-A G0),
    G0 = (1/2pi) int (s-pi) F(lambda+s,.) ds.

S1 gives `|A F| <= |F|` and `|chi F| <= pi c_omega |F|`, `c_omega = 5/3`, on the same tube.
Integration by parts gives `{H0,chi F} = -(F-A F)`. Fourier modes have divisors `i k omega`,
`|k| >= 1`, but no Fourier sum is needed for the bound. There is no multi-frequency resonance.

Cauchy (S2), the bounded chart bracket, and the outer estimates of section 1 give B1/B2 with
new finite constants `beta0,beta1,c_chi,theta'`, all independent of `d`. The chart constants
absorb the finitely many bracket entries and chart Jacobians. With `delta = sigma/(6n)` and
`tau_s = sigma - 3(s-6)delta`, one has `tau_n > sigma/2`. Set

    beta = 4 beta0/delta^2,  beta_rho = 2 beta1/delta,
    z_6 = 2M, m_6 = 0, g_s = c_chi z_s,

and, for `6 <= s <= n-1`,

    r_s = (1/2) beta z_s g_s + (1/2) beta beta_rho g_s^2
          + (beta g_s + (1/2) beta^2 g_s^2)(M+m_s+z_s),
    z_(s+1) = beta_rho g_s + 2r_s,  m_(s+1) = m_s+r_s,
    p*_(s+1)^s = min(p*_s^s, delta^2/(4 theta' g_s)).

The invariant is exactly

    E_s = H0+rho B-Psibar+M_s+Z_s,  A M_s=M_s, A Z_s=0,

with `Psibar` of weight 6, `M_s` of weight 12, and `Z_s` of weight `s`. The homological term
cancels `Z_s`; every other second-order term has weight at least `s+6`. The flow threshold makes
each time-one map move every chart coordinate by at most `(delta/2)` of its width. The two
bracket losses and the flow loss fit in `3 delta`. This is the same finite proof as the d-free
leaf, now with S1/S2 proved rather than assumed.

For a closed majorant put `U_s = max(1,z_s,m_s,M)` and

    K3 = (1/2)beta c_chi + (1/2)beta beta_rho c_chi^2
         + 3 beta c_chi + (3/2)beta^2 c_chi^2,
    A0 = 1 + beta_rho c_chi + 2K3.

Then `r_s <= K3 U_s^3` and `U_(s+1) <= A0 U_s^3`, hence

    U_s <= A0^((3^(s-6)-1)/2) U_6^(3^(s-6)).

Thus `z_n`, every `g_s`, and the resulting `p*_n > 0` are finite explicit functions of the
d-free input constants. The minimum defining `p*_n` has only `n-6` entries. On the final tube,

    |Z_n| <= z_n |p|^n |y|^-3,  |G_s| <= g_s |p|^s |y|^-3.

## 5. Reality, equivariance, holomorphy, and gluing

* **Reality.** Frames, `a,b,k`, (K), (Q), and (U) have real coefficients. The unique real fixed
  point of (K) is preserved by conjugation, and the complex fixed point is unique in the same
  strip. Therefore the charts commute with conjugation. The real weights in `A` and `chi`, the
  real bracket matrix for real `p`, and uniqueness of ODE flows give the star calculus of the
  reality leaf. Induction makes every `M_s,Z_s,G_s,Phi_s` real; reverse-time flows are real too.
* **Holomorphy in `p`.** D1 supplies a complex `p`-disc. Brackets, averaging, primitive,
  composition, and ODE flow preserve joint holomorphy. The disc shrinks only by the displayed
  d-free thresholds. No derivative by `p` is needed for divisibility.
* **Rotation equivariance.** A fixed reference axis need not be equivariant, but the two-chart
  family and all formulas are intrinsic. On overlaps, the angle translation, mean, primitive,
  brackets, and flows agree because they are different coordinates for the same objects.
  Induction on overlaps proves that the generators and maps coincide. They therefore glue to a
  single map on the union of chart images. Simultaneous `SO(3)` rotation preserves the Cartesian
  data (JR), so the glued maps and remainders are equivariant.
* **Flow containment.** Each factor stays in its own shrinking product tube with the same
  centre. Gluing changes no domain. Cauchy is applied only after the finite composite, not to a
  `C^k` composition recursion.

## 6. Pullback through the inner atlas only

The union of the two inverse-chart images covers a fixed complex neighbourhood `W_in` of
`K_in`. More precisely, compactness of `K_in`, the two open chart covers, and their uniformly
bounded Jacobians give a `sigma0 > 0`, free of `d`, such that the inner part of the section 1
tube of width `sigma0` lies in the union. The outer factor is unchanged. After shrinking it once
for the induction, the glued `Phi_n`, its inverse, and `Z_n` are therefore holomorphic on a
fixed anisotropic **Cartesian** tube `T^C_(sigma0/2)` about `K`.

This is the complete pullback needed for N0. There is no composition with the outer
near-parabolic chart and hence no direction (F) or (I), no `Lambda_-`, no outer eccentricity
frame, and no outer `theta` branch. In particular, real points in a complex Cartesian tube are
allowed to have `tau < 0`: `J' = V'.V'/2-k0/|Y'|` and the interaction remain analytic there.
The induction never requires the outer energy to keep a sign.

## 7. N0 on `U_{c_* sqrt(d)}(K)`

Let `U_r(K)` be the isotropic Hermitian `r`-neighbourhood in `C^12`. Put

    c_* = min( (sigma0/2) a_q, (sigma0/2) a_u,
               (sigma0/2)/16, (sigma0/2)c_m/(2 sqrt(rho k0)) ) > 0.

Take `d <= 1` and `r = c_* sqrt(d)`. If `z` is within `r` of a centre in `K`, then every
coordinate displacement is at most `r`. The inner widths and the `Y'` width contain it by the
first three entries of the minimum. For `V'`, the real centre satisfies
`|y| <= 4 rho k0/d`, so

    (sigma0/2)c_m |y|^(-1/2)
      >= (sigma0/2)c_m sqrt(d/(4 rho k0))
      = [(sigma0/2)c_m/(2 sqrt(rho k0))] sqrt(d) >= r.

Hence `U_{c_* sqrt(d)}(K) subset T^C_(sigma0/2)`. Therefore `Phi_n` and its inverse are real
analytic on `U_{c_* sqrt(d)}(K)`, and `Z_n` is holomorphic there. **N0 holds with `s = 1/2`.**
For any `sigma_0 <= c_*`, `U_(sigma_0 d)(K)` is smaller when `d <= 1`, so the earlier sufficient
form with `s = 1` also holds. No sharpness is claimed for the `V'` direction.

**Correction to the previous version of this leaf.** Counterexample A of the outer-chart leaf
shows that a fixed relative Cartesian displacement changes the scaled outer element
`tau/d` by `O(sigma/d)`. It refutes a fixed-width *outer-element chart*, and nothing else. It
does not produce a pole of `Phi_n`, `J'`, or `Psi` in Cartesian coordinates. The old inference
"therefore N0 cannot have width `c sqrt(d)`" was a category error and is withdrawn. The
counterexamples B/C likewise restrict only the unused outer chart.

## 8. Consequences and remaining gaps

The induction threshold `p*_n` is independent of `d`. So is every chart and tube constant above.
The parent's already sufficient `s = 1` domain is retained, while the stronger requested
`c sqrt(d)` domain is now supplied. S4a still needs the arc-only outer chart to express `C^9`
bounds in `(tau,theta,...)`; its radii of order `d` and its ledger `beta0 = 9`, `beta1 = 0`,
`b0 = 36` are not changed by this N0 improvement (JS). No claim is made that the outer chart
itself has a `sqrt(d)` forward tube.

Open items, named exactly:

1. **JD/JR:** the Cartesian D1-D3, real-set, reality, and rotation-invariance inputs are read
   joins, not re-derived in this file.
2. **JS:** S4a's arc chart and contract identifications remain conditional in their own leaf.
3. **Analysis:** the implicit/fixed-point, ODE, Cauchy, Taylor, and identity-theorem steps are
   proved by hand as indicated but are not represented in chemlean.
4. **Independent review:** no second agent has checked this whole argument. Strict closure is
   therefore false. There is no remaining open geometric reduction in the N0 route itself.

The program checks the loss budget, frequency and divisor bounds, weight table, recursion and
majorant, two-frame cover arithmetic, circular-orbit Schur determinant, and the exact
`sqrt(d)`-tube inequalities. It does not check the analytic formulas or the real dynamics.

## Verdict

A complete explicit regularized inner atlas replaces the Delaunay assumption, and (G) gives
S1/S2 with constant `1`. The Lie induction and its d-free majorant follow. Most importantly,
N0 uses only the inner pullback: the outer variables never leave Cartesian coordinates. This
proves the requested `U_{c_* sqrt(d)}(K)` normal-form domain, conditionally on JD/JR and the
named analytic facts, and refutes the previous version's claimed obstruction. Status:
**proved-conditional**, not strict closure pending independent review and the named data joins.
