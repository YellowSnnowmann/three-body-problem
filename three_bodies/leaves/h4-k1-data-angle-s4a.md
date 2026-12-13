# H4 k1: the reduced action row obstructs S4a

Lemma `h4-k1-data-angle-s4a`. Kind: refutation of the proposed reduction. It serves S4a of
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md).
Program: [h4-k1-data-angle-s4a.chem.py](h4-k1-data-angle-s4a.chem.py).

**Status: refuted as a proof; the actual H21 remainder is still open.** The previous version of
this leaf claimed `beta0 = beta0' = 9`, `beta1 = 0`, `b0 = 36`, and a `d`-free `p0`. That proof is
wrong. It never computes the contract's action row `v`, and its join JC, saying that the reduced
chart has a `p`-uniformly bounded Jacobian, is false.

The exact scaling gives a `v` row of order `p^(n-2) |y|^-3`, hence order
`p^(n-5) |y|^-1` after the chi-clock, not `p^(n-3)`. The same defect gives a generic
`p^4`, rather than `p^6`, first displacement of `v` under the first near-identity generator.
Section 3 gives a real, diagonal-rotation-invariant holomorphic example with the exact H1 weight.
Section 5 makes it zero-mean as well. Thus the analytic and symmetry hypotheses used in the old
proof do not imply its conclusion.

This is not a counterexample to the actual, still uncomputed H21 remainder. It is a counterexample
to the asserted inference from the stated H21 estimates. A rescue must prove a special two-power
cancellation in the actual `Z_n` and `G_s`. Until then S4a, its two `beta0` values, `b0 = 36`, and
the downstream contract bookkeeping are not established. No weaker replacement theorem is
substituted here.

## Sources and what was read

* [h41-section-chart-uniform](h41-section-chart-uniform.md), **read in full.** The reduced chart
  has `z = (a, kappa, eta, c, phi, v)` and refers to note 183 for `v`.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2, **read**, especially lines 85 to
  96. These give the exact formulas for `C`, `v`, `Lambda`, and the fixed-family relation for `p`.
* [Note 95](../notes/95-b-forced-pair.md), section 1, **read.** The Cartesian definitions of
  `Y, V, h, H, L` and the units.
* [h4-k1-data-cart-data-complete](h4-k1-data-cart-data-complete.md), sections 3 to 5, **read.**
  The exact scaled bracket is `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full.** Its
  Cartesian rows and pointwise clock cancellation. Its table stops at the auxiliary outer chart.
* [r3-k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md), **read in full.**
  `Lambda = |Y' x V'| = pH`, and the corrected inverse tube.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), **read in full.**
  S4a and the `W^9 eps` bookkeeping in section 4.
* [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md), lines 1 to 45, **read.** Its independent
  unit check says that a `p^7` shift of `C` is a `p^5` shift of `v`, consistent with section 1 here.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md),
  [r2-g1-h21-assembly-displacement-inverse-cm](r2-g1-h21-assembly-displacement-inverse-cm.md),
  [r3-k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md), and
  [h21-equivariant-normal-form](h21-equivariant-normal-form.md), **read.** These supply the H1
  weight, generator displacement, reality, and diagonal-rotation equivariance tested below.
* [h4-k1-data-angle-data-transfer](h4-k1-data-angle-data-transfer.md) and
  [h4-k1-data-angle-regularized-atlas](h4-k1-data-angle-regularized-atlas.md), **read in full.**
  Their canonical Poincare convention corrects the rotating-pair assertion of the old draft.
* [h4-k1-data-angle-homological-estimate](h4-k1-data-angle-homological-estimate.md) and
  [h4-k1-data-closed-kepler-tube](h4-k1-data-closed-kepler-tube.md), **read in full.** Used only
  for the separate atlas and homological-sign audit in section 7.

No outside paper is used. No float run is used. The program uses exact rational arithmetic and
Laurent polynomials with integer exponents. Its finite specializations are checks; the general
identities are proved below by direct algebra.

## 1. The exact reduced action scaling

Fix the masses and the family, so

    |L| = rho sqrt(K) / p,       Lambda = p H,
    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),
    v = (C - sigma p)/p^2.

Here `Lambda` is positive on the arc and `sigma` is a mass constant. Substitution gives the exact
Laurent formula

    v = rho (K - Lambda^2)/(2 Lambda) p^-3
        - (1/(2 rho Lambda) + sigma) p^-1.                                  (1)

Consequently

    d v / d Lambda
      = - rho (K + Lambda^2)/(2 Lambda^2) p^-3
        + 1/(2 rho Lambda^2) p^-1.                                           (2)

Equivalently `dv/dLambda = p^-3 dC/dH`, with

    dC/dH = -(|L|^2 - 1)/(2 rho H^2) - rho/2
          = -rho(K + Lambda^2)/(2 Lambda^2) + p^2/(2 rho Lambda^2).          (3)

The leading coefficient in (2) is nonzero for every positive `K, rho, Lambda`. Therefore JC of the
old leaf is false as a uniform statement: the reduced chart Jacobian is not `p`-uniformly bounded.
This is not an action-angle singularity. It occurs at every ordinary noncollision outer Kepler
point, including points away from angular-momentum degeneracies.

Equation (3) also has the useful limit

    dC/dH -> -rho K/(2 Lambda^2) - rho/2 != 0          as p -> 0

at fixed `Lambda`. Thus the dangerous derivative does not accidentally vanish asymptotically.

## 2. The missing bracket row

Let `F` be holomorphic on an induction tube and satisfy the H1 bound

    |F| <= C_a |p|^a |y|^-3.                                                  (4)

The old Cartesian table correctly gives

    |{Lambda,F}_p| <= C_a' |p|^(a+1) |y|^-3.                                 (5)

Combining (2) and (5) gives only

    |{v,F}_p| <= C_a'' |p|^(a-2) |y|^-3.                                     (6)

The chi-clock is exactly

    c_chi = R^2/H = |Y'|^2/(p^3 Lambda).                                      (7)

Its pointwise product with (6) is bounded by

    |c_chi {v,F}_p| <= C_a''' |p|^(a-5) |y|^-1.                              (8)

Since `|y| >= 1/16`, this is `d`-free, but it has two fewer powers of `p` than the claimed
`p^(a-3)`. The last nine-order Cauchy estimate can multiply by `d^-9` and a constant; it cannot
change the `p` exponent. Hence the old proofs of both theorem (a) and theorem (b) fail before the
Cauchy step.

For comparison, the unaffected rows have the following orders after the clock:

| row | `p` exponent | `|y|` exponent at worst |
|---|---:|---:|
| `tau` | `a-2` | `-5/2` |
| `Lambda`, `m`, `theta` | `a-2` | `-1` |
| frame | `a-2` | at most `-1` |
| inner | `a-3` | `-1` |
| **`v`** | **`a-5`** | **`-1`** |

Thus the pointwise clock argument itself is sound. Its omitted reduced action row is the problem.

## 3. An exact example saturating the missing row

The following example shows that (6) and (8) are not artifacts of a lossy estimate. Write
`Q = Y'.Y'` and define

    F_a = p^a (q.Y') Q^-2.                                                   (9)

On the real tube `|q.Y'| <= |q| |Y'|` and `Q = |Y'|^2`, so

    |F_a| <= |q| |p|^a |Y'|^-3 <= C |p|^a |y|^-3.

The same bound with a fixed constant holds on the usual complex relative tube, where `Q` is bounded
away from zero and `|Y'|` is comparable to `|y|`. Moreover `F_a` is holomorphic there, real at real
points, and invariant under every simultaneous spatial rotation of `(q,u,Y',V')`.

Evaluate at a point with

    Y' = (r,0,0),       V' = (0,w,0),       q = (0,1,0),

where `r,w > 0` and `Lambda = r w`. Such an orthogonal outer position and velocity occurs at an
apsis. At this point `q.Y' = 0`, `Q = r^2`, and direct differentiation gives

    d_(Y') F_a = p^a (0,r^-4,0),             d_(V') F_a = 0,
    d_(Y') Lambda = (w,0,0),                 d_(V') Lambda = (0,r,0).

Therefore the scaled bracket is exactly

    {Lambda,F_a}_p
      = (p/rho)(Lambda_Y'.F_V' - Lambda_V'.F_Y')
      = -(1/rho) p^(a+1) r^-3.                                               (10)

Applying (2), and then multiplying by (7), gives the exact two-term formula

    c_chi {v,F_a}_p
      = (K + Lambda^2)/(2 Lambda^3) p^(a-5) r^-1
        - 1/(2 rho^2 Lambda^3) p^(a-3) r^-1.                                 (11)

The leading coefficient is strictly positive. Dividing (11) by the old claimed bound
`C p^(a-3)` produces a nonzero multiple of `p^-2` as `p -> 0`. No choice of constant can repair
that. Cauchy differentiation and restriction to real points preserve this leading term.

This example is not asserted to be the actual H21 remainder. It proves that H1's weighted
holomorphic estimate, reality, and diagonal-rotation invariance do not imply the old `v` bound.

## 4. The near-identity map has the same obstruction

Let `G_s` have the H1 weight `|G_s| <= C_s |p|^s |y|^-3`. The generic displacement bound obtained
from the Cartesian rows is

    |delta Lambda| <= C_s' |p|^(s+1) |y|^-3.

Equation (2) then gives only

    |delta v| <= C_s'' |p|^(s-2) |y|^-3.                                     (12)

For the first generator `s = 6`, this is `p^4 |y|^-3`, not `p^6`. The fact that `|y|^-3 <= 16^3`
makes the constant `d`-free but does not restore the powers of `p`.

More precisely, take `F_s` from (9) and let `phi_s^t` be its Hamiltonian flow. At the point of
section 3,

    d/dt [v(phi_s^t)] at t=0 = {v,F_s}_p
      = (K + Lambda^2)/(2 Lambda^2) p^(s-2) r^-3
        - 1/(2 rho^2 Lambda^2) p^s r^-3.                                     (13)

Taylor's formula for the time-one flow therefore gives a leading `p^(s-2)` displacement. For
`s = 6`, the old claim `|Phi~_n - id| <= C p^6` cannot follow from the stated Cartesian
estimates. The inverse flow has the same first derivative with the opposite time parameter, so
reversing the composition does not remove the obstruction.

## 5. Zero mean does not remove it

The H21 generators are also zero-mean under the inner Kepler circle action. The example can be
made to satisfy that condition too. Put

    G_s = F_s - A F_s,

where `A` is the average over the closed inner Kepler flow. Then `A G_s = 0`. Averaging preserves
holomorphy, reality, diagonal-rotation invariance, and the weighted bound on a saturated tube.

At an exactly circular unit inner orbit, the average of the position vector `q` is zero. Hence
`A(q.Y') = 0` for every fixed `Y'`, so `G_s = F_s` at that inner orbit. Equations (10), (11), and
(13) therefore hold verbatim for this zero-mean, real, diagonal-rotation-invariant generator.
Reality, equivariance, zero mean, and the H1 weight are not the missing rescue hypothesis.

The actual Lie induction may impose additional algebraic structure on its particular `G_s` and
`Z_n`. No such structure, and no cancellation of the leading term in (11) or (13), was shown in the
old proof or in the inputs it cited.

## 6. Consequence for S4a and the parent

The following conclusions of the old leaf are withdrawn:

* `||Z||_{C^9} <= C_n d^-9 p^(n-3)` on the full reduced chart;
* `||Phi~_n-id||_{C^9} <= C d^-9 p^6`;
* `beta0 = beta0' = 9`, `beta1 = 0`, and a `d`-free `p0` as consequences of those bounds;
* `b0 = 36` as an established interface constant.

The identity `b0 = beta0 + 27 beta1 + 27` is only conditional arithmetic. In the parent contract,
`W^9 eps` consumes `p^27`, and the choice `n = N+27` relies on the unproved S4a exponent after its
order renaming. The missing two powers mean that this bookkeeping cannot be reused unchanged.
Any rescue must also recheck the separate near-identity chart error used in part (A). This leaf
does not replace the parent claim by a version with a larger order shift.

The remaining rescue obligation is exact:

> **S4a-RESCUE.** For the actual H21 remainder and actual composed generators, prove two extra
> powers of `p` in every reduced `v` derivative through order nine, and prove the corresponding
> `p^6` near-identity `v` estimate, or identify a different reduced action chart and prove that the
> entire downstream contract still applies to it.

Changing `v` merely to make the estimate pass would change the contract chart and is not a proof of
S4a.

## 7. Two independent errors in the withdrawn atlas argument

The atlas mechanism was not a rescue in any case.

First, the old draft used a Poincare pair with angle `l+g` and claimed that the Kepler flow rotated
it. In the canonical convention of the companion data-transfer leaf, the fast longitude is
`lambda = l+g`, while the Poincare pair is built from `(G,g)` and is fixed when `l` advances.
Equivalently, with `gamma = -g`, the one-form identity

    L d lambda + (L-G) d gamma = L dl + G dg

shows that `(lambda,L;gamma,L-G)` is canonical. The Kepler flow translates `lambda` and fixes
`gamma`, hence fixes the canonical Poincare pair. The old rotating-pair assertion is therefore
withdrawn, not retained as another join.

Second, with the primitive written as

    PF = I^3 (2 pi)^-1 integral_0^(2pi) (t-pi) F(g_t) dt,

integration by parts gives `d_lambda PF = I^3(F-AF)`. Thus

    {H0,PF} = -(F-AF),

but the equivalent displayed identity is `omega d_lambda PF = F-AF`, not its negative. This sign
correction does not affect the `v` exponent refutation above.

## 8. Named sorries and joins

The program names the following unresolved items.

* **S4a-RESCUE:** the special actual-H21 cancellation stated in section 6. This is the new precise
  obstruction. No atlas, clock, or Cauchy estimate supplies it.
* **H1-H2:** the inherited d-free induction and corrected outer inverse-tube statements remain
  open at their sources. They are insufficient without S4a-RESCUE.
* **REAL-REDUCED:** the remaining domain, reduced-slice, and reality joins are not closed here.
  The countermodel is already real and diagonal-rotation invariant, so these joins cannot explain
  away the obstruction.
* **ANALYSIS:** the hand checks of holomorphic averaging and first-order Taylor expansion of the
  Hamiltonian flow. Their exact algebraic outputs are (10), (11), and (13).

Joins made only by reading are the source identifications listed at the top: the contract's `v` is
note 183's `v`; `Lambda = pH`; the scaled bracket has factor `p/rho`; and the parent consumes S4a
through `W^9 eps`. The formulas themselves are rederived here.

## 9. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-angle-s4a.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-s4a.chem.py

The program checks the Laurent formula for `v`, its derivative, the exact example coefficients,
the `a-5` and `s-2` exponents, the unaffected row ledger, the canonical longitude matrix, and the
conditional arithmetic `9+27=36`. It does not print a proof of S4a. Its `sorry` report lists the
four groups above. No other file was edited, and no float computation was used.
