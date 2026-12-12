# 61. An explicit error for the four terms of the spatial sign test

Use the masses, gravity constant one and Jacobi coordinates of
[note 60](60-b-spatial-sign.md). The bound below applies also to
real data. Assume the exterior size and safety tests of
[note 15](15-b-excursion.md), an outward launch at radius S
with 0 < R′ ≤ 2√(K/S), and an upper bound A on the inner
semimajor axis during the unresolved ascent, as in
[note 18](18-b-kepler-mean.md). Require

    S ≥ max(1, 100000 A, KA/m).

Here K is total mass, m the inner mass and ν the product of
the inner mass fractions. The hypotheses of section 2 of
[note 59](59-b-planar-threshold.md) before the shape test
suffice with the same A in space. Write B = |V|²/2 − K/R.
Evaluate all means and primitives of note 60 on the **current**
inner ellipse, taking the zero-mean N₂ of [note 49](49-b-trip-clock.md).
The prime on Q denotes differentiation through Y at velocity V.
Put

    J = B − Kν [Q:M₂ + λ O:M₃ + (1−3ν) T₄:M₄ + Q′:N₂].
    C = 10⁹ Kν (K/m) A⁴(1+A).

For every prefix up to a turn or the fast threshold R′² = 4K/R,

    |J(t)−J(0)| ≤ C S^(−11/2).                                      (1)

In particular C is rational for rational masses and A. There is
no dependence on an eccentricity lower bound or the hit floor.
The floor and spin assumptions still serve to keep the motion
regular. Section 6 gives the signs at the two possible endpoints.

This is a hand proof. I read the estimates in notes 15, 18, 49,
59 and 60 and the threshold code in b_planar_threshold. No paper
is used. The scalings, tensor, Poisson bracket and integral
estimates and the joins to Newton's equations and the sign test
have no machine check here.

## 1. Work in binary units

Use length A, time √(A³/m) and specific energy m/A until section 6.
Reuse the letters for the resulting quantities, including S.
Thus the inner Kepler mass is one, total mass k = K/m ≥ 1,
third mass μ = k−1, a ≤ 1 and S ≥ max(100000,k). The hypotheses
of note 18 give on this ascent

    r = |q| ≤ 2a,      r|u| ≤ √a,      r|u|² ≤ 2,
    |V| ≤ 3√(k/R),     |V′| ≤ 2k/R²,
    ∫ R^(−p) dt ≤ 4 S^(3/2−p)/√k     for p ≥ 2.                    (2)

For the last bound keep R⁻² in the integral and use R ≥ S
for the remaining powers.

Let F(Y) = 1/R. For inner mass fractions α,γ in index order put

    φ = [α F(Y+γq) + γ F(Y−αq) − F(Y)]/ν,
    Tⱼ = [α γʲ + γ (−α)ʲ] DʲF(Y) / (ν j!),      j = 2,3,4.

In this note T₂,T₃,T₄ include the weights, so they are Q, λ O
and (1−3ν) times note 60's unweighted T₄ respectively. The exact
equations give

    B′/(kν) = V·∂Y φ,      u′ = −q/r³ + U,      U = μ ∂q φ.

On each offset segment distances are ≥ 0.99 R. Use the bound
j!/R^(j+1) for the multilinear norm of DʲF from note 49.
Tensor products below are symmetric, with each product bounded
by the product of the vector lengths, and sums by the sum of
the bounds. All tensor estimates may thus be contracted against
any form of multilinear norm one. Taylor expansion gives

    B′/(kν) = Σ Tⱼ′:qʲ + E,       |E| ≤ 900√k R^(−15/2),
    |U| ≤ 3k r/R³,               |U − μ ∂q(Q:q²)| ≤ 10k r/R⁴.      (3)

Indeed the fifth absolute offset moment divided by ν is at most
r⁵. The force remainder costs 6 r⁵/(0.99R)⁷ before multiplication
by |V|. The inner force uses the difference of the two gradients.
Keep just its linear term for the last bound, with error at most
3μ r²/(0.99R)⁴.

## 2. Outer time derivatives

The coefficients in front of DʲF/j! have magnitude at most one.
We use

    |Tⱼ| ≤ R^(−j−1),            |Tⱼ′| ≤ 15√k R^(−j−5/2),
    |Tⱼ″| ≤ 280 k R^(−j−4),    |Q‴| ≤ 2000 k^(3/2) R^(−15/2).

For Q′ use 9 in place of 15. The first two derivative constants
are bounded by 3(j+1) and (j+1)(9(j+2)+2). To bound Y‴
differentiate the weighted outer acceleration. The terms in u
contain a difference of Hessians. Hence

    |Y‴| ≤ k [2|V|/(0.99R)³ + 6ν r|u|/(0.99R)⁴]
          ≤ 20 k^(3/2) R^(−7/2).

Thus the third derivative constant for Q is at most
60·27 + 3·12·3·2 + 3·20.

## 3. Moments and derivatives at fixed q

Let D₀ be differentiation along the inner unforced Kepler motion
and δ the extra derivative through u at rate U. Write q(s) for
the frozen ellipse with mean anomaly increment s. With uniform
average over 0 ≤ s ≤ 2π, and τ = a^(3/2), set

    Mⱼ = ⟨q(s)ʲ⟩,       Nⱼ = τ ⟨(s−π) q(s)ʲ⟩,
    L₂ = τ² ⟨[π²/6 − (s−π)²/2] q(s)²⟩.

The kernels have zero mean. By translation and integration by
parts as in note 49,

    D₀Mⱼ = 0,      D₀Nⱼ = qʲ−Mⱼ,      D₀L₂ = N₂.

We need bounds on a further derivative in section 4. At the
current point choose any velocity direction v with |v| ≤ r/100.
For a function X put |X|⋆ = |X| + |∂ᵤ X[v]|. This obeys the
product bound, including for products with contractions. A
direction or coefficient declared fixed in a derivative is
held fixed in this norm too.

Use the eccentricity vector e, signed vector of angular momentum
l and auxiliary variables of note 18,

    l = q × u,     e = u × l − q/r,     c = a e,
    X = q+c,       Z = r√a u,           h = 1−r/a,    g = −q·u/√a.

At eccentric anomaly increment w,

    x(w) = X cos w + Z sin w − c = q(s(w)),
    s(w) = w − h sin w + g(cos w−1),    b(w) = ds/dw.

These formulas hold at a circular orbit as well. The ordinary
bounds |X|,|Z|,|c| ≤ a and |h|,|g| ≤ 1 are in note 18.
The changes along v satisfy

    |∂a| ≤ 0.02a,   |∂e| ≤ 0.04,     |∂c| = |∂X| ≤ 0.06a,
    |∂Z| ≤ 0.05a,   |∂h| ≤ 0.04,     |∂g| ≤ 0.05.

Use ∂a = 2a² u·v, |∂e| ≤ 2r|u||v| and the product rule.
In particular |aᵖ|⋆ ≤ 2aᵖ for |p| ≤ 3. At fixed w we have

    |x|⋆ ≤ 3a,      |s−π|⋆ ≤ 4,       |b|⋆ ≤ 3.

Here |s−π| ≤ π and 0 ≤ b ≤ 2 before differentiation.
Changing variables to w in each integral now gives

    |Mⱼ|⋆ ≤ 3·3ʲ aʲ,       |Nⱼ|⋆ ≤ 24·3ʲ aʲ τ,
    |L₂|⋆ ≤ 540 a² τ².

For the last bound use π²/6 + 4²/2 ≤ 10. In particular all
these norms are ≤ 2000. The corresponding δ derivatives are
bounded by 600000 k/R³, since |U| ≤ 300(k/R³) r/100.

## 4. The leading mean variation cancels

The integral of |Q| |δM₂| alone would only give order S^(−9/2).
Freeze Q and use the inner canonical bracket

    {F,G} = ∂q F·∂u G − ∂u F·∂q G,      D₀F = {F, |u|²/2−1/r}.

For fixed symmetric forms D,E of degree two define

    χ(D,E) = {D:M₂, E:N₂}.

Write χ = χ(Q,Q) when the forms are those of the actual motion.
The derivation rule for D₀ on brackets gives

    D₀χ = {Q:M₂, Q:q²−Q:M₂} = {Q:M₂, Q:q²}.

Consequently by (3) the leading part of −Q:δM₂ is μ D₀χ.
The omitted part costs at most 2000000 k/R⁷ by the derivative
bound in section 3. We integrate D₀χ as

    [χ] − ∫ [χ(Q′,Q) + χ(Q,Q′) + δχ] dt.                          (4)

Here brackets with no comma at the endpoints mean final minus
initial. We prove the bound

    |χ(D,E)|⋆ ≤ 10⁶ |D| |E|.                                       (5)

This estimate includes a mixed second derivative. We avoid any
inverse powers of the minimum pair distance by using the
symmetries of the Kepler problem.

Take |D|,|E| ≤ 1. By the axes of the ellipse,

    M₂ = [a (|l|² Id − l lᵀ) + 5 a² e eᵀ]/2.

Indeed the centred ellipse has squared axes a² and a|l|²,
and the mean in note 49 adds 2a² e eᵀ to half the sum of
their outer products. Write G = D:M₂ as a function of a,l,e.
Since |l|⋆ ≤ 2√a and |e|⋆ ≤ 2, the partial derivatives satisfy

    |Gₐ|⋆ ≤ 48a,     |G_l|⋆ ≤ 16 a^(3/2),     |G_e|⋆ ≤ 40a².

Use |tr D| ≤ 3 and the displayed quadratic formula. The flow
derivative {·,G} is the sum of the Kepler derivative with
coefficient 2a² Gₐ, a rotation generated by l with coefficient
G_l, and the derivatives generated by e with coefficient G_e.
This is the chain rule, using da/dI = 2a² for the specific
energy I. Apply it to E:N₂, reversing sign to get χ(D,E).

The first term costs at most 384·31 a⁵ in the star norm by
D₀N₂ = q²−M₂. For the second, the rotation acts on both vector
slots of N₂. Thus the cost is at most 16·2·216 a⁵.
For the last take any fixed unit vector d and write
Δ = {·, d·e}. Direct differentiation gives

    Δa = 0,       Δc = d × l,
    Δq = 2(q·d)u − q(u·d) − (q·u)d,
    Δu = −|u|²d + (u·d)u + d/r − (q·d)q/r³.

For Δc substitute the last two equations in e or use
{e₁,e₂} = l₃/a and cyclic permutations. As r|u|⋆ ≤ 2√a
and r(|u|⋆)² ≤ 3, we have

    |Δr|⋆ ≤ |Δq|⋆ ≤ 4r|u|⋆ ≤ 8√a,      r|Δu|⋆ ≤ 8,
    |ΔX|⋆ ≤ 10√a,    |ΔZ|⋆ ≤ 40√a,     |Δc|⋆ ≤ 2√a,
    |Δh|⋆ ≤ 16/√a,   |Δg|⋆ ≤ 40/√a.

Indeed |Δr|⋆ |u|⋆ + r|Δu|⋆ ≤ 20. In the w integral for N₂
these give bounds 80√a for Δx, 120/√a for Δs and 80/√a for
Δb, all in the star norm. Therefore

    |ΔN₂|⋆ ≤ 2(120·9·3 + 4·2·3·80·3 + 4·9·80) a³ ≤ 24000 a³.

These directional bounds also apply to variable coefficient
vectors by the product rule. More precisely each of the bounds
counts the undifferentiated value and the derivative together
for a fixed unit direction. In differentiating a variable
coefficient, use the same bound for the undifferentiated value
in the direction of the coefficient derivative. This costs at
most the stated bound times the coefficient's star norm. The
third contribution is at most 40·24000 a⁵. Adding the three
costs proves (5). In particular |δχ| ≤ 3·10⁸ k/R⁹.

## 5. Accounting for a prefix

In these units J/(kν) = B/(kν) − Σ Tⱼ:Mⱼ − Q′:N₂.
Differentiate. Besides (3)'s error and −Σ Tⱼ:δMⱼ, the
integrated terms are exactly

    −[Q″:L₂] + ∫ (Q‴:L₂ + Q″:δL₂ − Q′:δN₂) dt,
    [Tⱼ′:Nⱼ] − ∫ (Tⱼ″:Nⱼ + Tⱼ′:δNⱼ) dt,        j = 3,4.

This follows by two integrations by parts for j = 2 and one
for each of j = 3,4. Use (4) for the leading mean term.
Here are upper bounds on absolute contributions divided by
√k S^(−11/2), rounded up. In each row with j = 3,4 both
indices are included.

| Contribution | Bound |
| --- | --- |
| E in (3) | 3600 |
| Mean variation for j = 3,4 | 4800000 |
| Omitted part of the second mean | 8000000 |
| μ times endpoints and Q′ terms in (4) | 74000000 |
| μ times δχ in (4) | 12000 |
| Q″ endpoints and Q‴ integral | 17120000 |
| Q″:δL₂ | 6720 |
| Q′:δN₂ | 21600000 |
| Tⱼ′ endpoints and Tⱼ″ integral for j = 3,4 | 4600000 |
| Tⱼ′:δNⱼ for j = 3,4 | 720 |

For example the two Q′ terms in (4) cost at most
4·2·9·10⁶ k S⁻⁶ before division, using (2) and μ ≤ k.
The δχ term costs at most 12·10⁸ k^(3/2) S^(−15/2).
Here k S⁻⁶ divided by the unit is ≤ 1, and both
k^(3/2) S^(−15/2) and k S⁻⁷ divided by the unit are
≤ 1/S ≤ 10⁻⁵. The other rows use (2) in the same way.
The sum is less than 2·10⁸.

## 6. Restoring dimensions

The dimensionless estimate for J is 2·10⁸ kν √k S^(−11/2).
Multiply by m/A and replace S by the physical S divided by A.
The primitive N₂ carries a time factor cancelled by the time
derivative on Q. Thus the physical coefficient is at most

    2·10⁸ Kν √(K/m) A^(9/2) ≤ C,

which proves (1).

For the endpoint signs, in binary units |J−B| ≤ 5 kν/R³.
Indeed the means cost at most 4+8/R+16/R² in units kν/R³,
and Q′:N₂ costs at most 18000√k/R^(3/2) ≤ 18000/R.
At a turn |V|² ≤ 3k/(8R), so J < 0. At the fast threshold
J > 0. On an endless unresolved ascent J tends to zero.
Thus J at launch strictly above the error implies escape with
speed to spare. A value strictly below minus the error implies
a turn. Note 15 gives the safety and continuation in either
case. No repeated-crossing claim follows from this estimate.

## 7. An integer cutoff on a rational family

For the data of note 60, [b_spatial_sign](../b_spatial_sign.py)
returns the leading term with `first_trip` and a sufficient
positive integer N with `threshold`. The decision applies for
that N and **every larger integer** at S = 2K N². No trial
integration is involved.

We use note 59, section 2, up to the shape test. The safety
argument is the same in space with the norm of the spin vector.
Here are details of the rational bounds in the code. For
d = |q|² = j/l in lowest terms, take

    p = ceil(√(jl))/l,     r₊ = (p + d/p)/2,
    t = |u|²/(2m),         W = P (1−dt²)/(4r₊),     A = P/W,

where P is the product of the two inner masses. Indeed
r₊ ≥ √d and P(1/r−t) = P(1−dt²)/[r(1+rt)] ≥ 2W.
For initial inner spin s = n |q × u|, with n the inner
reduced mass, use the exact s² in the spin slack. In the
numerator of the spin loss test use floor(√(s²)) + 1 for s.
For the outer spin test replace H² in note 59 with

    2(s² + n P²/W)/f²,

where f is the outer reduced mass. This bounds
(s + √(n P²/W))²/f² by the square inequality. All other
size and spin tests before the shape test are unchanged.

Let c₂,c₃,cₚ,c₄ be the four terms in (1) of note 60 multiplied
respectively by S³, S⁴, N S⁴ and S⁵. They are constant on this
family and lie in the quadratic field of r. If c₂ ≠ 0 require

    S |c₂| > 57400 A³.

This uses note 18 directly, as in note 59. It avoids using the
special formulas for higher moments, which assume c₂ = 0.

Otherwise multiply the launch correction by S⁵/(Kν). Apart
from the common minus sign its terms are

    S c₃,       2K N cₚ,       c₄.

Take the absolute value of the first nonzero entry and subtract
the absolute values of the later ones, obtaining z. Check both

    z > 0,       S z² > [10⁹ (K/m) A⁴(1+A)]².

These imply strict dominance over (1), including when only the
last term survives. The comparisons are exact by the quadratic
sign rule. Dividing all costs by the magnitude of the leading
entry gives a sum of decreasing powers of N with nonnegative
coefficients, tending to zero. Thus the tests eventually pass
and remain true. The program doubles N until success, then
bisects to find the first integer passing these sufficient tests.

For example let m = 10200/7, third mass one, q = (11,10,17),
u = (3,−10,1), d = (1,0,0) now denoting the unit launch ray,
and floor 1/1000. The following are exact program outputs.
The second mean vanishes. The two middle columns give the
fixed velocity direction and the leading inverse power of S.

| First inner share | Direction | Power | Sufficient N | First trip |
| --- | --- | --- | --- | --- |
| 1/4 | d | 4 | 4897 | Escape |
| 3/4 | d | 4 | 4897 | Return |
| 1/2 | d | 9/2 | 799295 | Escape |
| 1/2 | (60/61,11/61,0) | 9/2 | 645258 | Escape |

~~~sh
uv run pytest tests/test_b_spatial_sign.py
~~~

The tests also compare three nonzero second means with the
exterior test in b_excursion_map. A synthetic comparison checks
strictness for the last term alone. This last check makes no
claim of a physical example reaching that term.
