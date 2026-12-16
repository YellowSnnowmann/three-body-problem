# H21. The equivariant normal form to any fixed order

Leaf of H21 in [LEAF_B.md](../../LEAF_B.md). Kind: textbook.
Program: [h21-equivariant-normal-form.totum.py](h21-equivariant-normal-form.totum.py).

**Status: proved-conditional.** The algebra and the order counts are
shown in full (section 3), and a toy model checks them in exact
arithmetic. The analytic estimates (section 4) are written out as a
hand proof but are standard and not rechecked by a program. They are
joined by reading, listed as J1 to J6. The statement is true as
written. Two small points of wording are tightened in section 6.
Audit: the norm of section 2 and the weight of `Z_{s+1}` in section 3
were wrong as first written and are corrected there. J6 (analyticity in
`p`) was missing and is added.

## Joins by reading, and sources

Nothing below is checked by a program except what section 5 names.

* J1. **Setting.** The notation of note 183 section 1 (which is that of
  note 95): inner Kepler part `H0 = -1/(2I^2)`, outer energy `rho B`,
  interaction `-Psi`, spin `L = s + rho h`, `p = rho sqrt(K)/|L|`, and
  the domain bounds on `I`, `b`, `A`. Taken from note 183, not
  rederived. Here `rho` is a fixed constant (fixed masses) and `p` is the
  small number, so `|L|` is of order `1/p`.
* J2. **Weights of the data.** On the stated complex tubes `Psi` is
  analytic, with `Psi = sum_{w >= 6} p^w psi_w` in the scaled outer
  variables, where each `psi_w` is bounded with its derivatives. This is
  the multipole expansion with `|q|/|Y| = O(p^2)`. The scaled outer
  bracket is `{Y', rho V'} = p` (so `{Y', V'} = p/rho`), and `rho B` has
  field of size `p^3` in the scaled variables. Read from note 183
  section 1 and note 185 (1), not rederived.
* J3. **The circle action.** The Kepler flow of `H0`, run for time
  `s/omega` with `omega = I^-3`, is a symplectic `2 pi`-periodic circle
  action on a complex tube around the real near-circular ellipses,
  commuting with simultaneous rotation, with bounds independent of `p`.
  This is note 52 section 2, which I read. The circular orbit is not a
  singular case, because the flow is the Cartesian Kepler flow, which is
  analytic away from the collision `q = 0`. The tube stays at distance
  about one from `q = 0`. No polar or action-angle chart is used.
* J4. **Cauchy estimates and the Lie series** (section 4). Standard.
  Stated with proof sketches; the cited textbook (Arnold, Kozlov,
  Neishtadt) has **not been read**. Note 52 section 2 to 3, which I
  read, proves the same estimates for the same pair `(H0, rho B)`.
* J5. **The parameter `p` is a Casimir.** Section 3, step 0. A short
  hand argument. For rotation invariant `F, G` the cross terms of the
  chain rule through `p(L)` are each a rotation derivative of an
  invariant, hence zero, so the bracket is the frozen-`p` bracket.
* J6. **Analyticity in `p`.** The displacement bounds need
  `dG_s/dp = O(p^(s-1))`, which holds if `Psi = sum p^w psi_w` converges
  and is bounded for complex `p` in a disc of radius `p/2`. This is a
  property of the multipole series, assumed here and **not checked**.
  Without it the identity for `E o Phi` stands, but the displacement
  bounds are not shown.

Sources. Note 183 section 1 (read), note 52 sections 1 to 4 (read to
its equation (5)), note 185 first half and its equation (1) (read).
Arnold-Kozlov-Neishtadt, *Mathematical Aspects of Classical and
Celestial Mechanics*, the averaging chapter: **not read**, named only as
the usual place for the scheme. Nothing here rests on it.

## 1. The statement

Fix `n`, `m`. There are `p0 > 0` and finitely many rotation-invariant
analytic functions `G_6, ..., G_{n-1}` on nested complex tubes such that
the composite `Phi` of their time-one maps is canonical, preserves
`L` exactly, moves the inner variables by `O(p^6)` and the scaled outer
variables by `O(p^7)`, and for `p <= p0`

    E o Phi = -1/(2I^2) + rho B - <Psi> + p^12 D + R,

with `D` independent of the inner mean longitude (that is, constant on
the orbits of the circle action of J3), and `D`, `R / p^n` bounded in
`C^m` on a smaller real tube. Here `I`, `B`, `<Psi>` are evaluated at the
new coordinates, and `<Psi>` is the circle mean of the original `Psi`.

Remarks on wording (all of which the proof respects):

* `D` includes the means of every term of weight 12 up to `n-1`, so it
  depends on `p` smoothly. It is bounded, not fixed.
* `R` is **not** claimed to be free of the longitude. It is the
  oscillatory part left after the last step.
* If `n <= 12` the term `p^12 D` is absorbed in `R` and the claim is
  that only `<Psi>` is left.

## 2. Weights

Work on the scaled coordinates: inner Cartesian variables `(q, u)`, scaled
outer variables `(Y', V')` with `Y' = p^2 Y`, `V' = V/p`, and `p` itself.
For `F` analytic on a tube `T` put

    |F|_T       = sup over T of |F|,
    |F|'_T      = sup over T of all first derivatives of F, inner and
                  scaled outer, with no factor of `p`.

(Audit correction. An earlier draft put a factor `p` on the outer
derivatives, to match the field norm of note 52. That norm does not make
(W1) true: the outer part of `{F, G}` is `(p/rho) dF dG`, and with
`dF <= p^(a-1)`, `dG <= p^(b-1)` it is only `p^(a+b-1)`. The plain norm
is what J2 gives for the data, since each `psi_w` is bounded with its
derivatives, and it is what the displacement count of section 3 and the
field bounds of section 4 use. It is closed under (W1) to (W3) below,
because the average and the primitive act on the inner variables only.)
Say `F` has **weight `w`** on `T` if

    |F|_T <= C p^w     and     |F|'_T <= C p^w.

Three facts, each with a fixed loss `delta` of width and a constant
`C(delta)`:

* (W1) `F` of weight `a`, `G` of weight `b`: `{F, G}` has weight `a+b`.
  The bracket is the inner part (factor 1) plus the outer part (factor
  `p/rho`), and Cauchy bounds the derivatives of the product. The outer
  part is even one power of `p` better, `p^(a+b+1)`.
* (W2) `F` of weight `a`: `{F, rho B}` has weight `a+3`. The function
  `rho B = rho p^2 J'(Y', V')` has scaled field `rho p^2 * (p/rho) = p^3`.
  Only the field of `rho B` is used, never its size `p^2`.
* (W3) Let `A F` be the mean of `F` over the circle action `g_s`. If
  `F` has weight `a`, so do `A F` and `chi(F)`, the primitive of
  `F - A F`, with constants `M_a` and **no loss of width** (note 52,
  section 2).

## 3. The scheme and the order counts

**Step 0. `p` is a constant for every bracket.** All functions here
(`H0`, `B`, `Psi`, and each generator) are rotation invariant. `L` is the
generator of simultaneous rotation. So `{L, F} = 0` for each of them.
`p = rho sqrt(K)/|L|` is a function of `L`. For invariant `F, G`
written in the scaled coordinates and `p`, the chain rule gives
`{F, G} = {F, G}_{p frozen}`, because `{p, G} = 0`. So `p` acts as a
parameter and the weights of section 2 make sense. (J5.)

**Invariant.** Write `K_s = rho B - Psibar + M_s + Z_s`, with
`Psibar = A Psi`. After step `s-1` (starting at `s = 6`) the energy in the
current coordinates is

    E_s = H0 + rho B - Psibar + M_s + Z_s,                    (I_s)

with: `M_s` of weight 12, and `A M_s = M_s`; `Z_s` of weight `s`, and
`A Z_s = 0`. For `s = 6` take `M_6 = 0`, `Z_6 = -(Psi - Psibar)`. This
holds, since `Psi - Psibar` has weight 6 by J2 and (W3).

**Step `s`.** Let `G_s = chi(Z_s)`, with sign so that
`{H0, G_s} = -Z_s` (the homological equation; it needs only that `H0`
generates the circle action, whose frequency `omega` is bounded away from
zero). `G_s` has weight `s` by (W3), and is rotation invariant by J3.
Let `E_{s+1} = E_s o Phi_{G_s}`. The Lie series is

    E_{s+1} = H0 + (rho B - Psibar + M_s)
              + {rho B, G_s}                                    (a)
              + rest.                                           (b)

Here `{H0, G_s} + Z_s = 0` cancels `Z_s`. The terms of `rest` are the
iterated brackets with `G_s` of the pieces `-Z_s` (taking the place of
`H0`), `rho B`, `-Psibar`, `M_s`, `Z_s`, at least once, other than the
single bracket `{rho B, G_s}`. Their weights:

    -Z_s, Z_s   with one G_s:           s + s     >= 12,
    -Psibar     with one G_s:           6 + s     >= 12,
    M_s         with one G_s:           12 + s    >= 18,
    rho B       with two or more G_s:   (s+3)+s   >= 15.

Brackets with more `G_s` have still higher weight, by (W1) and (W2).
**This is where `s >= 6` and the three powers are used.** Each entry
is at least `s+6`, because `2s >= s+6` for `s >= 6`. So `rest` has
weight `s+6 >= 12`, and `{rho B, G_s}` has weight `s+3`. (Audit
correction: an earlier draft said only "weight 12" for `rest`, which
would give `Z_{s+1}` weight `min(s+3,12)`, and that is below `s+1` once
`s >= 12`, that is for `n >= 14`. The count `s+6` has no such cap.)

**Zero mean of (a).** `g_s` preserves `rho B`, because `B` depends on the
outer variables only, so it commutes with `H0`, and `g_s` is symplectic.
Hence `{F o g_s, rho B} = {F, rho B} o g_s`, and averaging gives
`A {F, rho B} = {A F, rho B}`. With `F = G_s` and `A G_s = 0` this
gives `A {rho B, G_s} = 0`.

**Update.** Put

    M_{s+1} = M_s + A(rest),    Z_{s+1} = {rho B, G_s} + (rest - A rest).

Then `A M_{s+1} = M_{s+1}`, `M_{s+1}` has weight 12 by (W3), and
`A Z_{s+1} = 0`, and `Z_{s+1}` has weight `s+3 >= s+1`, since `rest`
has weight `s+6`. This is
(I_{s+1}). Note `Psibar` itself is unchanged: its change under the map
went into `rest`.

**End.** After step `n-1`: `E_n = H0 + rho B - Psibar + M_n + Z_n`. Put
`D = M_n / p^12` and `R = Z_n`. Then `D` is bounded and independent of the
mean longitude, `R` has weight `n`. Each generator is rotation invariant,
so `{G_s, L} = 0` and `L o Phi = L` exactly.

**Displacements.** The time-one map of `G_s` moves a coordinate `x` by
`{x, G_s}`, plus higher terms. For an inner coordinate this is
`O(|G_s|'_T) = O(p^s) <= O(p^6)`. For `Y'` and `V'` the bracket carries
the factor `p/rho`, so it is `O(p^{s+1}) <= O(p^7)`. That is the
claimed `O(p^6)` and `O(p^7)`, once the `p`-rotation of J6 is added.

**The rotation from `p(L)` (J6).** As a function on phase space, `G_s`
depends on `L` through `p`, so its field is the frozen-`p` field plus
`(dG_s/dp)(dp/dL) X_L`, a rotation. By step 0 this rotation does not
change any invariant function, so it does not touch the identity for
`E o Phi`. It does move the coordinates, by the angle
`|dG_s/dp| |dp/d|L||`, with `dp/d|L| = -p/|L| = O(p^2)`. If the data
are analytic in `p` on a complex disc `|p' - p| < p/2`, with the same
weight bounds, Cauchy gives `|dG_s/dp| <= C p^(s-1)`, so the angle is
`O(p^(s+1))`, and the displacements stay `O(p^6)` inner, `O(p^7)`
outer. Averaging, primitive, brackets and Lie series are all
`p`-analytic when the data are.

**Counting of steps.** There are `n - 6` steps, a number that depends on `n`
and not on `p`. So no smooth dependence of any integer on `p` is needed.

**Why 12 is the first mean, not later.** A first-order mean term needs a
bracket of two objects of weight at least 6 (so 12), because the only
way to get a mean at lower weight is `{rho B, G}`, and that is
oscillation free. The toy model of section 5 shows the weight-12 mean is
generically nonzero, so 12 is sharp for the scheme, not just an
upper bound. (For the real `Psi` it could vanish on special cases. No
claim is made.)

## 4. The estimates (hand proof)

Take a tube of width `1` in the sense of note 52 section 2 and spend
`delta = 1/(2n)` per step.

1. **Generator.** `|G_s|` and `|G_s|'` are at most `M_a` times the
   norms of `Z_s`, with no loss, by (W3). Derivatives of `G_s` lose
   `C/delta` by Cauchy.
2. **Existence of the time-one map.** The inner and scaled outer fields of
   `G_s` are at most `C p^s / delta` (outer: `p^{s+1}/(delta rho)`). The flow
   exists for time one on the next tube when this is at most `delta/2`.
   That holds for `p <= p0(n)`, as `s >= 6`.
3. **Taylor.** For a function `F` and `J` terms,
   `F o Phi_G = sum_{j<J} ad_G^j F / j! + r_J`, where
   `r_J` is an integral of `ad_G^J F` along the flow, and
   `|ad_G^J F| <= J! (C/delta)^J |G|^J |F|-or-field`. For the pieces
   we use: `H0` (apply `ad_G H0 = -Z_s` first; no bound on `H0` is
   needed), `rho B` (only its field, `p^3`), `Psibar`, `M_s`, `Z_s`. Each
   `ad_G` adds weight at least 6 for them (for `rho B` it adds
   `s+3 >= 9`). So `J = ceil(n/6) + 1` terms leave a remainder of weight
   at least `n`.
4. **Domains.** After `n - 6` steps the tube has lost `<= 1/2`. The
   constants depend on `n` and `m` only.
5. **Derivatives of any fixed order.** On the final real tube of fixed
   width, Cauchy's estimate on the last unit of width gives `C^m`
   bounds for `D` and `R / p^n`.
6. **Inverse.** The inverse of `Phi` is the composite of the time-minus-one
   maps in reverse order and satisfies the same bounds on a smaller
   tube. This is needed because the later notes read the data in the new
   coordinates and compare with the old ones.

This is the same argument as note 52 sections 2 to 3, for the same
pair `(H0, rho B)`. There the number of steps grows with `1/p^3`, here
it is fixed, so the proof is shorter and needs no halving.

## 5. What the program checks

[The program](h21-equivariant-normal-form.totum.py) runs the scheme of
section 3 on a toy with the same shape, in exact Gaussian rationals:
inner angle and action with `H0 = I` (so `omega = 1`), outer pair
`(y, eta)` with `{y, eta} = 1`, an outer term of weight 3
(`B = eta^2/2 + y^2`) and an interaction of weights 6 and 7, with
trigonometric dependence on the angle up to mode 2. It checks:

* run to weight 12: the only terms left are `I`, `B`, mean `u6`,
  mean `u7`, and no angle dependence at any weight 1 to 11;
* every generator has zero mean, and the bracket `{B, G}` of each has
  zero mean;
* run to weight 14: nothing at weights 8 to 11, and weight 12 carries a
  non-zero mean.

The toy uses outer bracket factor `1`, which is the worst case, since the
real factor `p/rho` only raises weights. It uses constant `omega`. With
`omega(I)` the primitive divides by `omega`, which changes nothing in the
counting. It does not check the analytic estimates or that the real
system has the toy's shape. Those are the sorries:
`totum --sorries three_bodies/leaves/h21-equivariant-normal-form.totum.py`
lists three. They name (a) the Cauchy estimates for finitely many steps,
(b) the shape of the real system (J2, J3), (c) the rotation invariance
of every generator and the constancy of `p`.

## 6. Corrections and comments on note 183

The statement is true as written. Two comments:

* The sentence "a generator that is zero-mean stays zero-mean" is
  best stated as: the **bracket with `rho B`** of a zero-mean function is
  zero mean (section 3). A bracket with `Psibar` is not claimed to be
  zero mean, and it does not need to be: it has weight at least 12.
* The scaled outer displacement is `O(p^7)` only because the outer
  Poisson factor is `p/rho`, with `rho` fixed. In a reading where
  `rho` is itself of order `p` the same displacement would be `O(p^6)`.
  The notes use fixed `rho` (J1), so the claim stands.

## 7. Residual joins

* J2 and J3 are inputs, not re-proved here.
* The estimates in section 4 are a sketch of standard Cauchy and Lie
  series bounds. A full constant-tracking write-up is not given.
* The generic non-vanishing of the weight-12 mean was checked only on the
  toy.
