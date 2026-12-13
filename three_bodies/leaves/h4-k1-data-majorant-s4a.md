# h4-k1: a finite-jet one-shot normal form and S4a

Lemma `h4-k1-data-majorant-s4a`, kind reduction. It serves S4a of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 4, 7 and 8.
Program: [h4-k1-data-majorant-s4a.chem.py](h4-k1-data-majorant-s4a.chem.py).

**Status: proved-conditional. Strictly closed: no.** The conclusion is unchanged:
`beta0 = beta0' = 9`, `beta1 = 0`, `b0 = 36`, and `p0` is free of `d`.
The proof is new. It does not use the old induction theorem or compose Lie flows.

The previous version of this file had three real gaps.

1. A geometric majorant on the generators does not bound iterated brackets. Every bracket can
   lose a phase-space Cauchy margin, and no estimate of the tail of the infinite Lie series
   followed. Section 4 below uses only a finite Lie--Taylor expansion. Cauchy in `p`, not an
   infinite exponential series, gives the remainder.
2. The old induction's conclusion `D1` was read as an input. Here the coefficients are
   constructed again from the raw interaction. Thus the old induction, its shrinking `p`-discs,
   and its hypothesis (S2) are not inputs. Section 1 proves the nested-tube fact that the new
   construction actually needs.
3. The primitive along the Kepler circle is not made algebraic merely by composing with the
   Lagrange `f,g` formula: it still contains an integral. That claim is withdrawn. Also, if the
   oscillatory remainder has zero mean, the whole mean tail must be kept in the normal form, not
   just a polynomial truncation. Section 3 uses that correct bookkeeping.

## Sources and joins made by reading

Read for this attack:

* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full**. Used for
  the chart-row computation and the pointwise clock cancellation in section 5, not for its normal
  form.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), **read in
  full**. Used for the weighted bracket calculus and to identify the old S1/S2 gap. Its induction
  theorem is **not** an input here.
* [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), sections 0
  to 7, **read**. Used for D2, D3, the division lemma and the averaging sign convention.
* [r2-g1-h21-circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md), **read in
  full**. Used for the Lagrange `f,g` closed form, the period, and the derivative estimates of the
  circle action.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), **read in full**. Used for the
  invariant real core, the saturation, and `0.60 <= |omega| <= 2.16`.
* [r3-k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md), **read in full**. Used for raw D1
  and for the fact that `Psi` is independent of `u` and `V'`.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full**. Used
  only for corrected direction (I), its chart widths and its J3 band. Its false forward statement
  is not used.
* [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), **read in full**. Used
  only for the raw reality inputs R-Psi, R-I, R-g and R-pi. The reality induction is redone here
  for the single generator.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), **read in full**, and
  the contract, **read in full**. Used for the clock and the downstream statement.

Not opened: notes 52 and 183 to 187, the relative-branch and Schwarz leaves, and the
real-set-constants leaf. Their conclusions enter only through D1, D4 and R,N,J,O below. Danby and
Battin are **recalled, not read**. No result rests on them: the Lagrange identities are proved in
the circle-action leaf read above. Polydisc Cauchy, ODE continuation and holomorphic dependence,
and Weierstrass convergence are **used by name, not looked up**, and are collected as join AN.
No paper and no float run is used. The program uses exact rational and Gaussian-rational arithmetic.

The remaining joins, stated exactly, are:

* **D1.** On a raw relative tube, `Psi = p^6 psi(q,Y',p^2)` is holomorphic in `(z,p)` and
  `|psi| <= M |y|^-3`, with `M` and the tube constants free of `d`. It has no `u` or `V'`
  dependence, so its bound needs no `V'`-Cauchy estimate.
* **D2, D3.** `rho B = p^2 rho J'` and
  `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, with `J' = V'.V'/2 - k0/|Y'|`.
* **D4.** The inner Kepler circle action is holomorphic, canonical and `2 pi`-periodic on the
  saturated tube; `omega^-1` and `sup_t ||Dg_t||` are bounded there by d-free constants.
* **R, N, J, O.** The real core is invariant, `|y| >= r0 = 1/16`,
  `|V'| <= c2 |y|^-1/2`, the relative widths and outer Kepler bounds are d-free, and all mass
  constants are fixed.
* **(I), J3.** Corrected inverse chart (I), with d-free `C_I, sigma_I`, and
  `0 < Lambda_- <= Lambda <= Lambda_+` on the real core.
* **Raw reality.** R-Psi, R-I, R-g and R-pi.
* **JI, JC.** The inner chart has d-free Cartesian partials. The contract chart is the stated
  d-free analytic change of the chart here, with `t = tau`.
* **JR, JZ.** Equivariant rates descend to the reduced slice `g = g0`; the slice rotation term
  has the stated size. The chi-clock remainder field is `c X_Z`, with `c = R^2/H`.
* **AN.** The standard analytic facts named above. The exit-time estimate, finite Taylor formula,
  and Schwarz division are proved below rather than hidden in this join.

## 0. Exact statement

Put `N0 = H0 + rho B - Psibar`, `Psibar = A Psi`, and `Q = Psi - Psibar`, so `A Q = 0` and
`E = N0 - Q`. For each `m >= 7` I construct one polynomial generator

    G_m(z,p) = sum_(s=6)^(m-1) p^s gamma_s(z),       A gamma_s = 0,

and its single time-one Hamiltonian flow `Phi_m`. On one fixed d-free relative tube and one disc
`|p| < p0(m)`, with `p0` free of `d`, put

    W_m = E o Phi_m - N0,       M_m = A W_m,       Z_m = (1-A) W_m.

Then `M_m` is holomorphic in `p`, `A Z_m = 0`, and

    |Z_m(z,p)| <= C_m |p|^m |y|^-3,                  (NF)

with `C_m` free of `d`. Reality and rotation equivariance hold. The full analytic mean `M_m` is
retained; its coefficients below order `m` are the finite means found by the recursion.

Taking `m = n+3`, the S4a conclusion on the real arc is

    ||c X_(Z_(n+3))||_(C^9) <= C_n d^-9 p^n,
    ||Phi~_(n+3) - id||_(C^9) <= C p^6 d^-9.

The inverse coordinate change has the same bound. All constants and the final `p0` are independent
of `d`. This is the literal `p^n` required by the contract; it is not a renaming of a weaker claim.

## 1. Invariant nested Cauchy tubes

This section supplies the tube fact directly, instead of assuming the old induction's S1/S2.

Let `U` be a d-free relative Hermitian tube about the invariant real core on which D1 and D4 hold.
For `r` below the tube width define

    T(r) = { z : g_t(z) exists and lies in the radius-r tube about the core for every real t }.

The outer centre `y` is unchanged by `g_t`. The set `T(r)` is invariant by the group law and
periodicity. D4 gives `C_g = sup_(t,z) ||Dg_t(z)|| < infinity` on the slightly larger raw tube.
By compactness in `t` and the Lagrange closed form, this bound is uniform and d-free.

**Nested Cauchy lemma.** If `z` is in `T(r)` and `C_g eta <= r'-r`, then the Hermitian ball
`B(z,eta)` lies in `T(r')`. The same statement holds after replacing `z` by any `g_s(z)`.

*Proof.* For `w` in `B(z,eta)`, follow `g_t(w)`. As long as it remains in the raw tube,
Lipschitz estimation along the segment gives
`|g_t(w)-g_t(z)| <= C_g eta`. Since `g_t(z)` is within `r` of the real core, `g_t(w)` is within
`r'` of it. An exit-time bootstrap shows that the trajectory cannot leave the larger raw tube
before this inequality is satisfied. Periodicity gives all real times. The last clause follows
because `g_s(z)` is also in `T(r)`. QED.

Consequently a polydisc about any point of an inner invariant tube, with coordinate radii equal to
a fixed d-free fraction of the relative widths, lies in the next invariant tube. This is precisely
what repeated Cauchy estimates use. It does not confuse invariance with inclusion of the
unsaturated per-coordinate tube, and the inner real centre is allowed to move with `g_t`.

For `F` holomorphic on `T(r)` put

    A F = (1/2pi) int_0^(2pi) F o g_t dt.

Then `|A F| <= sup |F|` on the same invariant tube. If `A F = 0`, set

    G0 = (1/2pi) int_0^(2pi) (t-pi) F o g_t dt,       chi F = -omega^-1 (G0 - A G0).

Differentiation along `g_s` and periodicity give `{H0,chi F} = -F` and `A chi F = 0`.
Also `|chi F| <= c_chi sup |F|`, with `c_chi = pi c_omega`, free of `d`.
This is an integral formula, not an assertion that `chi F` is algebraic.

## 2. Weighted coefficients, with a finite Cauchy budget

For `F = p^a F~` on a tube `D`, write

    ||F||_(a,D) = sup_(z in D, |p| < p*) |F~(z,p)| |y|^3.

The raw interaction has finite weight-six norm by D1 and by the averaging bound. The nested Cauchy
lemma gives the following two estimates on a domain smaller by relative margin `delta`:

    ||{F,G}_p||_(a+b,D') <= beta0 delta^-2 ||F||_(a,D) ||G||_(b,D),
    ||{rho B,G}_p||_(b+3,D') <= beta1 delta^-1 ||G||_(b,D).       (B)

Here `beta0,beta1` are the d-free constants of the d-free-induction leaf, section 3. For example,
`beta0` contains only `r0,a_q,a_u,c_m,rho,p*`. The inner product has `|y|`-exponent `-3`; the
outer one has exponent at most `-7/2`. For the second line, D2 and D3 supply exactly `p^3`, and
both outer products have exponent `-3/2`. No upper bound on `|y|` is used.

**Coefficient recursion.** Let `G_(<s) = sum_(r=6)^(s-1) p^r gamma_r`. Define, as a finite formal
`p`-jet,

    R_s = [p^s] ( exp(ad_(G_(<s))) E - N0 ),
    gamma_s = chi(R_s - A R_s),          M_s = A R_s.             (R)

Here `ad_G F = {F,G}_p`. The coefficient `R_s` contains no `gamma_s`: the only term at weight `s`
containing it is `{H0,p^s gamma_s}`, which is not part of `G_(<s)`. Every other term contains
strictly lower generator coefficients. Thus (R) is well founded. At `s = 6`, `R_6 = -Q_6`.

Each `R_s` is a finite sum of iterated brackets of order at most `K = ceiling(m/6)`. By (B),
induction on `s`, and the bounds for `A` and `chi`, there are d-free `r_s,Gamma_s` with

    |R_s| <= r_s |y|^-3,       |gamma_s| <= Gamma_s |y|^-3.

For the domain budget, allow generously `K` fresh Cauchy margins at each of the `m-6` stages,
plus `K` for the final Taylor term and two for the flow. Put
`D_m = (m-5)(K+1)+2` and `delta = sigma/(8 D_m)`. Fewer than `D_m` margins suffice, so every
coefficient and every bracket needed below remains on a fixed tube of width at least `7 sigma/8`.
There is no shrinking `p`-disc in this recursion. The constants are finite explicit sums and
products of d-free bracket constants; no closed growth law is needed.

**Reality and equivariance.** For real `p`, conjugation preserves the bracket by raw reality. It
commutes with `A` and `chi` because `g_t` and `omega` are real. Taking a `p`-Taylor coefficient
preserves it. Hence every `R_s,gamma_s,M_s` is real by induction. The same operations preserve
invariance under the diagonal rotation, so `G_m` is rotation invariant. These are direct proofs,
not the old induction's reality theorem.

## 3. One flow, finite Taylor, and the remainder

**Fixed-tube flow.** One further relative Cauchy estimate on `G_m` gives a d-free constant `A_G`
such that, in the coordinate norm normalized by the relative widths,

    |X_(G_m)|_rel <= A_G |p|^6       on T(3 sigma/4),  |p| <= 1/2.

Indeed the finite sum has `sum_(s=6)^(m-1) |p|^(s-6) <= 2`. The inner normalized rows have
`|y|`-exponent `-3`; the outer ones have exponent `-7/2`. Both are bounded by `r0`.

A trajectory starting in `T(sigma/2)` needs relative displacement `sigma/4` to leave
`T(3 sigma/4)`. While it stays there its displacement is at most `t A_G |p|^6`. Hence the first
exit cannot occur before time one if `A_G |p|^6 <= sigma/4`. This proves existence on the whole
interval by ODE continuation. It also proves holomorphic dependence in `(z,p)` by the standard
flow theorem (AN). Take

    p0 = min(p*/2, 1/2, (sigma/(4 A_G))^(1/6)),

which is free of `d`. The inverse flow has the same estimate with `t` replaced by `-t`.

**Finite Lie--Taylor.** For every holomorphic `F` for which the brackets exist, iterating
`d/dt(F o Phi^t) = (ad_G F) o Phi^t` and integrating by parts gives

    F o Phi^1 = sum_(k=0)^(K-1) (1/k!) ad_G^k F
      + int_0^1 ((1-t)^(K-1)/(K-1)!) (ad_G^K F) o Phi^t dt.       (T)

No convergence assertion is made. With `K = ceiling(m/6)`, the last term starts at weight at
least `m`: each application of `ad_G` contributes at least six powers of `p`, and the interaction
and outer term only raise the weight. Therefore the coefficients below `m` in the actual
`E o Phi_m` equal those in the finite formal exponential used in (R).

**Cancellation.** At order `s < m`, (R) gives

    [p^s] W_m = {H0,gamma_s} + R_s
               = -(R_s-A R_s) + R_s = M_s,

which is invariant. Thus `(1-A)W_m` has no coefficient below `m`, proving the algebraic part of
(NF).

**Bound, without the Lie tail.** Duhamel and `E = N0-Q` give

    W_m = int_0^1 {E,G_m} o Phi_m^t dt - Q.

The three brackets `{H0,G_m}`, `{rho B,G_m}` and `{Psi,G_m}` all have finite weighted bounds on
the fixed tube. For the first, use the homological equation rather than differentiating `H0`.
The flow keeps the same outer centre. Consequently there is a d-free `C_W` with
`|W_m| <= C_W |y|^-3` on `|p| < p0`. Averaging gives the same bound for `Z_m`, with `2 C_W`.

For each fixed `z`, Schwarz division now applies to `p -> Z_m(z,p)`. If a holomorphic `f` is
bounded by `C` on `|p| < p0` and its first `m` Taylor coefficients vanish, Cauchy estimates on
every radius `r < p0` give `|f(p)| <= C (|p|/r)^m`; let `r -> p0`. Applying this to `Z_m`
proves (NF) with `C_m = 2 C_W p0^-m`, free of `d`. The quotient `Z_m/p^m` is not needed for any
later estimate. `M_m = A W_m` is analytic and retains the complete mean tail.

## 4. Reality and the real arc

For real `p`, the Hamiltonian vector field of `G_m` is real. The two curves `Phi_m^t(z)` and its
conjugate satisfy the same real ODE, so the flow maps real points to real points. Therefore `W_m`,
`M_m`, `Z_m`, and the inverse displacement are real. At a real point, real partial derivatives
equal the complex derivatives of the holomorphic extension. Thus the complex Cauchy estimates
below are bounds on the real `C^9` norms, with no loss.

The real core is covered: the construction uses every real centre satisfying R,N,J,O and all real
points of the resulting invariant tube. The reduced slice is treated in section 6. No case at
`p = 0` is dropped: there `G_m = 0`, `Phi_m = id`, and `Z_m = 0`.

## 5. S4a: Cartesian brackets and one chart Cauchy estimate

The chart inclusion is compatible with the invariant tubes. Direction (I) sends a d-free chart
tube into a d-free relative Cartesian tube. After shrinking `sigma'` by the d-free factor `C_g`,
every point also has its whole Kepler orbit in the raw tube, so it belongs to the invariant tube
used above. The J3 band gives `|Lambda| >= Lambda_-/2` on the chart tube.

Write `F = Z_m`, with bound (NF). Relative Cauchy on the Cartesian tube gives

    |d_Y' F| <= C_m |p|^m |y|^-4,       |d_V' F| <= C_m |p|^m |y|^(-5/2).

For each chart function `f`, compute `X_F f = {f,F}_p` in Cartesian variables. The explicit chart
partials give the following exponents; the outer bracket also contributes one power of `p`.

| row | exponent before clock |
|---|---:|
| `tau` | `-9/2` |
| `Lam`, `Lambda`, `m`, `nhat` | `-3` |
| `ev`, `ehat`, direction of `Y'` | `-7/2` |
| `theta` | `-3` |
| inner, using JI | `-3` |

The clock is evaluated at the same point:

    c = R^2/H = |Y'|^2/(p^3 Lambda),       |c| <= 8 |y|^2/(Lambda_- |p|^3).

It adds two to every `|y|`-exponent. The worst resulting exponent is `-1`, attained by the
`Lam`, `theta`, and inner rows. Since `|y| >= 1/16`, every row of `c X_F` is bounded by
`C_m |p|^(m-3)`. Outer rows in fact have `|p|^(m-2)`. This uses the pointwise product
`|y|^2 |y|^-3 = |y|^-1`, not the product of the separate suprema, which would introduce `d^-2`.

The composite field is holomorphic on the chart tube. Its `theta` row is formed as `-i dE/E`;
no logarithm or global complex branch of `theta` is evaluated. One polydisc Cauchy estimate now
gives all derivatives through order nine. The radii are `sigma' d/2` in `tau`,
`sigma'(1-e0)/2` in `theta`, and d-free in the other variables. On the arc

    1-e0 >= (1-e0^2)/2 >= c1 d,       c1 = Lambda_-^2/(4 rho k0^2).

Thus a multi-index with `i` derivatives in `tau,theta` and `j` others costs at most
`(i+j)! r0^-(i+j) d^-i <= 9! r0^-9 d^-9`. With `m = n+3` this proves

    ||Z||_(C^9) <= C_n d^-9 p^n.

So `beta0 = 9` and `beta1 = 0`. JC transfers the same count to the contract chart.

## 6. Coordinate change and reduced slice

For one chart function `f`, the single-flow formula is

    f(Phi_m(z))-f(z) = int_0^1 (X_(G_m) f)(Phi_m^t z) dt.

The same Cartesian-row computation, now with `G_m` in place of `Z_m`, gives inner displacement
`O(p^6)` and outer displacement `O(p^7)`. A bootstrap on `Lambda`, `e`, and the frame keeps all
chart denominators d-free and away from zero; shrink `p0` by a d-free amount if needed. The
integral is holomorphic in the initial chart point. Cauchy once on the composite gives

    ||Phi~_m-id||_(C^9) <= C p^6 d^-9.

The reverse flow proves the same for the inverse. Hence `beta0' = 9`.

Finally, `G_m` and `Phi_m` commute with the diagonal rotation by section 2. By JR and JZ the field
descends to `g = g0`. The extra slice rotation rate has the same kind and size as the `Lam` row,
so its exponent after the clock is at most `-1`. The reduced real case therefore has the same
`beta0 = 9`, with no additional `p`-loss.

## 7. Ledger and honest remainder

With `beta0 = beta0' = 9` and `beta1 = 0`:

| quantity | value |
|---|---:|
| `b0 = beta0 + 27 beta1 + 27` | 36 |
| `b1` | 0 |
| P3 exponent `(beta0+3)/(n-3)` | `12/(n-3)` |
| P4 exponent `b1+b0/N` | `36/N` |
| `p0` of this S4a construction | free of `d` |

What is proved is the same S4a statement as requested, by a self-contained finite-jet one-shot
construction. What is not proved is any raw data or chart join listed at the top. In particular,
D1, D4, the corrected inverse chart, the J3 band, and JI/JC/JR/JZ remain open at their sources.
AN remains a named textbook join. No second agent has independently checked this revised whole
argument, so strict closure is false. Sharpness of the exponent nine is not claimed.

## 8. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-majorant-s4a.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-majorant-s4a.chem.py

The first reports `not finished (14 theorems; resting 1 on sorry)`. Thirteen exact-arithmetic
theorems pass. The Fourier jet toy checks the recursion and its sign through order 13, with a
negative control for the wrong primitive sign. Other checks cover the finite Taylor cutoff,
finite `p`-sum, chart exponents, pointwise clock cancellation, relative Cauchy, the order-`n+3`
shift, near-identity orders, reduced slice and ledger. The fourteenth theorem contains the ten
named joins D1; D2,D3; D4; R,N,J,O; (I),J3; raw reality; JI; JC; JR,JZ; AN.

The toy checks formal jet algebra, not the analytic data. The program does not claim that a
geometric series bounds iterated brackets, and it contains no infinite Lie-series convergence
check. No float is used. Only this file and its owned program were written. No earlier-round leaf
was edited, and nothing was committed.
