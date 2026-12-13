# 182. A power of the radius at later crossings

Here is a proposed quantitative improvement of
[note 178](178-b-space-record.md) away from the pole.
Use a fixed pair with **any** positive rational masses,
equal or unequal. In the plane replace the required
eccentricity lower bound η by

    R^(−1/2−δ)

for some fixed δ > 0. In space do the same with the
extra condition |Proj e| ≥ η, where Proj is projection
onto the instantaneous binary plane. The same exclusion
of algebraic approximations follows. The value of δ
is ineffective and may depend on the height and degree
bounds. It may be taken smaller than 1/2.

I read [notes 126](126-b-four-derivatives.md),
[131](131-b-clock-certificates.md), [132](132-b-integer-crossings.md),
[177](177-b-axis-log.md), 178,
[180](180-b-moving-masses.md) and [181](181-b-cubic-transition.md).
No new external source is used. This is a hand argument.
The joins to the clock expansion and the later record
comparison are by reading.

## 1. A first-leg statement

Take the family of note 180 at **fixed** masses. Impose
|Proj e| ≥ η and bounded outer angular momentum. With
H² = (r−A)²+D² in the normalized clock, it suffices that

    H ≥ s^(1+γ)

for some γ > 0. Here and below the order and radius
threshold can depend on the bounds in the hypotheses.
The conclusion is the same uniform first-leg comparison
with twice the drift margin. One can take the algebraic
data of bounded degree and polynomial height of note 132
instead of rational starts, by the same norm bound.

Suppose this fails, taking γ tending to zero and fixed
truncations as in note 181 section 1. By note 180 we may
assume H ≤ s^α for some fixed positive rational α. Adjoin
the same ratios as in note 181 except that s/H replaces
s²/H. This costs a subpower. Adjoin also

    d = (z−w e)/s,       w = e·z,

bounded by the outer angular momentum. Include the
reciprocal of the squared projection in place of the
transverse conditions there. We obtain an arc with

    s = t^b,        0 < ν = ord_t h₊ = ord_t h₋ ≤ b.

The constant outer orbit is now radial, w² = 2K at
zero, and both G_σ = Y·g_σ are units at T = 0.

## 2. The coefficient at cubic order

Use the notation U_l and N_j of note 181. Here take
the coefficient of p^j J at degree b N_j + 3ν.
The extra precision compared with that note is at most
that needed through N_j+3. Along the radial constant
orbit put X = (1+3wT/2)^(−1/3) at the constant w.
The first row of the table in note 181 is now a nonzero
multiple of

    R²/G_σ³ = X²/(e·g_σ)³.

In particular it contributes an X² term for **each**
sign. We check every possible competitor.

The second row of that table starts formally at b+ν.
But B₀(R/G_σ) vanishes identically on every radial orbit.
Its first variation comes only from the initial transverse
velocity s d. Indeed on the radial parabola the transverse
variation of position is 2(R−√R) d/w, by note 177.
Consequently the variation of R/G_σ is a constant times
1−X. Applying the extra time derivative gives a multiple
of X⁴. This term thus starts at 2b+ν ≥ 3ν, with equality
only at ν = b. The higher powers of h_σ from U₀ after
division start at b+3ν and are harmless. The third row
of the table can occur only if ν = b. It is a multiple
of X⁵ because (1/R)′ = −w X⁵.

There are two further candidates because we raised the
target degree. By note 181 section 3, U₃ starts at b+2ν
and U₄ at 2b+ν, both at least 3ν. At equality use their
respective first coefficients at the constant radial
orbit. They give only multiples of X³ and X⁴ respectively.
In detail the divisibilities by t^(2ν) and t^ν in that
section hold as polynomials in the **outer variables**,
before taking outer derivatives. Their leading coefficients
retain the outer orders 2p+3 and 2p+4. On the radial
parabola weighted homogeneity therefore gives precisely
those powers of X after dropping X^(2p), whose derivatives
vanish modulo p.

All other omissions in note 181 section 4 remain valid.
In particular the extra division from U₁ has degree at
least 2b+2ν > 3ν even before reduction. The same strict
inequality discards the differentiated cubic with an
inverse dilation. Terms involving B at the last order
still vanish at the constant point. The equal-mass case
uses the same cubic coefficient, since the only mass
condition needed there is 1−ρ ≠ 0 for ρ = −m₂/m₁.

Thus through this coefficient only X²,X³,X⁴,X⁵ on the
two signed time branches are needed. These eight germs
are independent modulo constants by taking the two
singularities as in note 179. Finitely many derivative
rows retain full rank at large primes. Neither nonzero
cubic coefficient can cancel. This proves the first-leg
statement by the descent.

## 3. Use on the true record

Choose δ positive with 2δ < γ and δ < 1/2. Use the
reconstruction of note 178 or note 132 in the plane.
The angular momentum of the reconstructed data is
uniformly bounded by those formulas even with clipping.
The scaled radius is λ R with λ fixed. The norm and
clearing denominator estimates are unchanged.

On the true visit with M ≥ R^C and C ≥ 3, the speed
estimate in note 132 gives V²/2−K/R = O(R⁻²) using
bounded angular momentum. The tide is O(R⁻³), so
A−m = O(R⁻²) in normalized coordinates. Therefore H
is at least m times the true eccentricity minus O(R⁻²).
An error O(R^(−C)) in the inner data changes H by at
most O(R^(−C)), since it is a norm of smooth entries.
Thus for sufficiently large R the reconstructed data
satisfy H ≥ (λ R)^(−(1+γ)/2). The projected direction
also retains its margin with η halved, by the lower
bound on the binary spin. Apply section 1 and then the
same drift and endpoint comparison as in note 178.

This is an exclusion at the measured section. If the
limiting binary is exactly circular on a parabolic end,
note 41 allows eccentricity of order R^(−3/2) there.
The new threshold still does not cover that regime.

## 4. Removing bounded angular momentum at launch

In fact the first-leg statement of section 1 also works
without the angular momentum hypothesis. Here are the
changes. Omit the coordinate d in that section and put
D₀ = z−w e, ρ = D₀², B_σ = g_σ·D₀. Include the inverse
of 8K−3w², bounded on the real sequence by z² → 2K.

If ρ(0) ≠ 0, use exactly the smaller target degree of
note 181. Its independence proof works without tilt
here. The critical value sets are now disjoint. In fact
in the notation of note 128 a shared value would require
D(U₀) = 0 or ±2i/3. The former is excluded by w and
3K−w². The latter requires U₀ = ±i or ±2i by factoring
the cubics. The first is impossible by K ≠ 0 and the
second would give 3w² = 8K. Thus for each sign we may
choose either critical point. At least one has G_σ ≠ 0
since the quadratic there cannot have two double roots.

If ρ(0) = 0 but D₀(0) ≠ 0, at least one B_σ(0) is
nonzero by the nondegenerate binary plane. Use the same
smaller target degree. The third row of the table cannot
occur since ν ≤ b. In the exact isotropic formula of
note 179, G_σ/R = a+c X with c = −2 B_σ(0)/w and
a+c ≠ 0. The two functions are therefore

    X²/(a+c X)³,           (w c/2) X⁴/(a+c X)².

If c ≠ 0 the two have leading powers −1 and 2 as X
tends to infinity. Both give nonintegral powers in time
and the other branch is meromorphic there. Thus both
coefficients vanish, comparing the second function first.
If c = 0 only the first function remains, again with
power 2. Independence of the nonzero functions suffices
since the second row has a nonzero function for at least
one sign.

Finally suppose D₀(0) = 0. Put κ equal to the least order
of ρ and the two B_σ, allowing infinity. Use degree

    b N_j + min(3ν, b+ν+κ).

For the linear row it suffices to work through relative
degree 2ν−b ≤ b, when nonnegative. Replacing z² by 2K
costs O(s²). By note 179 section 3, writing ξ = g_σ·e,

    G_σ/R = ξ + 2 B_σ (1−x)/W − 2ξ ρ (1−x)²/W²

to first order in B_σ,ρ. The same formula holds with
g_σ in place of a_σ because the projection is linear.
Thus the first possible variation of B₀(R/G_σ) is at
degree κ. There it is a combination of X⁴,X⁵, by
differentiating the reciprocal. At least one combination
is nonzero if κ is finite and needed, since 1−X and
(1−X)² are independent modulo constants and both ξ are
units. At a target below 3ν this alone is impossible by
separation. At 3ν it cannot cancel the X² term, as in
section 2. All other estimates used there still apply.
This finishes the extension.
