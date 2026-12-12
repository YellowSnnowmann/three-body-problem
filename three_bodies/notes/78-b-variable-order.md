# 78. A finite error at any chosen order

Use the exact family and units of
[note 77](77-b-launch-series.md) with h = 1/4.
Here is a finite test with a tunable order, including an
explicit radius and error. It distinguishes a permanent
escape from a safe return for two rational launches whose
scaled radial speeds differ by 2·10⁻¹⁶⁰⁰. The order ten
energy comparison in note 77 leaves both unresolved.

I read the force estimates of [note 61](61-b-work-tail.md),
the averaging of [74](74-b-prime-frequencies.md) and
the calculation of note 77. No external paper is used.
[b_launch_certify](../b_launch_certify.py) evaluates the
polynomial and compares fractions. The analytic estimates,
choice of domains and joins to the series, dynamics and
exterior outcomes are by hand.

## 1. The test

For an integer m ≥ 8 put

    a = 1/(10¹² m²),    B₀ = 10¹⁰ m².
    Require s = 1/N ≤ a/2,        |w−2| ≤ s.

Use the energy polynomial of note 77 through order m,
including the weighted Taylor truncation there. Evaluate
at the exact launch and divide by s². The allowed error is

    10⁶ B₀ a^(1−m) s^(m−4).                                       (1)

Above this error there is permanent escape with positive
speed and no hit. Below its negative there is a safe return
to the launch radius. On overlap there is no claim.
We need a bound both on what is lost by the Taylor
truncation at launch and on how the untruncated energy
coefficients drift on an ascent of arbitrary length.

## 2. Keeping the binary in a chart

Note 77 section 3 gives the exterior safety estimates
and |q| < 11, |u| < 45, using |q| > 1/1000 and negative
inner energy for the velocity bound. The difference from
the isolated inner acceleration is below 1000/R³ by the
derivative bound 2/(R−11)³ for the inverse square field
on the segment of offsets. On the unresolved ascent

    ∫ R⁻³ dt ≤ 4/N³,       |V| ≤ 3 √(2/R)

by note 61. The specific binding energy, specific angular
momentum vector and eccentricity vector therefore change
by at most 10⁷/N³ each. Indeed their derivatives in the
extra acceleration F are, up to sign,

    u·F,     q × F,     F × (q × u) + u × (q × F).

Initially the specific binding is 1/2, normal e₃,
specific spin one and eccentricity zero. Since N > 10¹²,
the five inner Taylor variables of note 77 have magnitudes
below .0001 throughout. For example use
Λ = (2 binding)^(−1/2), G₀ equal to the spin magnitude
and H₀ its third component. The two squared planar
radii of the small variables are 2(Λ−G₀), 2(G₀−H₀).

## 3. Analytic domains

Use the formal dilation Y = X/r², V = r v with r held
constant during differentiation. At a real state we will
take r = R^(−1/2). For each coefficient of order j from
zero to m use a complex neighbourhood of radius

    ρⱼ = .002 − j δ,       δ = 1/(10⁴ m).

This means the five small variables have modulus below
ρⱼ, θ has imaginary part bounded by ρⱼ, X is within ρⱼ
per component of a real unit vector, and v is within ρⱼ
per component of a real vector of norm at most five.
The real states above have margin more than δ in every
domain. The domains are invariant under real translations
in θ.

Here are checks on the analytic formulas. At radius .002
we have |Λ−1| ≤ .002, |G₀−1| ≤ .003. In the two square
roots for e and n in note 77 the arguments differ from
one by less than .01 by substitution. Each component of
e and each horizontal component of n has modulus below
.003. Solve for F−θ by iteration in the disc of radius
.02. Both sine and cosine have modulus below two there,
so the map sends this disc into itself with derivative
bounded by .012. Iteration gives the analytic branch.
The in-plane position components have modulus below three
and after the tilt each is below four. The denominators
1+n₃ and 1+√(1−|e|²) have modulus above 1.9, taking
squares bilinearly before the root.

For |r| ≤ .01 the scaled offsets X plus or minus either
mass fraction times r² q have bilinear squares within
.02 of one. In fact each component changes from a real
unit vector by at most .0024. All inverse distances after
removal of r² thus have modulus below two. It follows
that the original Hamiltonian outside Hᵢ is r² times a
function bounded by 100, using the kinetic expression
in note 77. Its j-th coefficient is bounded by
100 · 100^(j−2) for j ≥ 2, by Cauchy's formula.
The inner Hamiltonian −ν/(2Λ²) is bounded by one.

## 4. A common budget for the exponentials

Use the sum of the sup norms of coefficient functions
on their respective domains multiplied by aʲ. We
truncate only the dilation order at m here, **keeping
whole coefficient functions**. For two series starting
at orders at least two, a bracket costs at most B₀ times
the product of these norms. Indeed each argument has
at least δ of margin on the output domain. Use Cauchy
for one derivative on each. The inner factor is 1/ν
and the outer factor r/f costs at most 1/f in this
estimate. Six products in each part cost at most

    (6/ν + 6/f) δ⁻² < B₀.

When one argument is the original f B the inner part
vanishes. The brackets with Hᵢ will be removed exactly.
The mean costs at most one. For the zero-mean primitive
at one order use the integral against the mean-angle
shift t, weighted by (t−π)/(2π) on [0,2π] and multiplied
by Λ³. Integration by parts gives the prescribed derivative
and the resulting mean is zero. Its norm is bounded by
20 times the norm of the whole coefficient before removing
the mean.

Let S be the norm of the current Hamiltonian outside Hᵢ.
Initially S ≤ 200 a² by section 3. At a forward step with
generator χ, write L for bracketing with it, and D₁ for
the oscillation. Thus L Hᵢ = −D₁. If S ≤ 1000 a², then

    ‖L‖ ≤ 20 B₀ S ≤ 1/(100m).

In exp(L)(Hᵢ + H_rest) subtract Hᵢ. The part H_rest−D₁
has norm at most S by replacing a coefficient by its mean.
The other terms cost at most

    (S + 2S) [exp(1/(100m)) − 1],

by the higher brackets on Hᵢ after the first replacement.
The step therefore multiplies the bound by at most
exp(6/(100m)). There are at most m steps, closing this
induction. The inverse exponentials applied to the result
outside Hᵢ cost a further factor at most exp(1/100).
After division by f the energy polynomial J_m has norm

    ‖J_m‖ ≤ 10⁴ a².

## 5. The two errors

At each real state use its scaled X,v as above.
Bracket J_m with the full H, including Hᵢ. Sum absolute
values of the resulting coefficients weighted by aʲ.
This is at most 2 B₀ · 10⁴ a² by section 4 and the
geometric bound for H, now using the real-state margin
δ for **both** differentiated arguments at all orders.
The terms through m vanish by note 74. Thus the absolute
time derivative is at most

    2 B₀ · 10⁴ a² (R^(−1/2)/a)^(m+1).

This use of dilation is valid pointwise. A homogeneous
coefficient multiplied by its power of r gives the same
function of physical variables at every fixed dilation,
since the coefficients come from homogeneous potentials,
the velocity scaling and the graded brackets. We need no
derivative of a state-dependent choice of r. Integrating
as in note 74 bounds the drift by

    8 B₀ · 10⁴ a^(1−m) s^(m−2).

For the launch truncation, vary the dilation as a complex
parameter r and set v = 2D + r [(w−2)D/s + h T].
For |r| ≤ a this lies inside every domain. At r = s
the actual launch is recovered. All other Taylor variables
vanish, and θ = 0. Hence the code retains precisely the
Taylor polynomial through degree m in this one variable.
On the disc J_m is bounded by 10⁴ a². The tail is at most

    2 · 10⁴ a² (s/a)^(m+1).

Adding the two bounds and dividing by s² gives (1).

## 6. The endpoints and two inputs

To control the endpoint signs, retain the cost of the
tides separately. Initially the part outside Hᵢ + f B
has norm at most T₀ = 2·10¹⁰ a⁶ by section 3. Write T
for its current norm in the forward transformation. Then
‖L‖ ≤ 20 B₀ T because the degree being processed is at
least six. Removing the oscillation does not increase T.
The remaining change costs at most

    3 S · 40 B₀ T ≤ T/(10m),

using S ≤ 1000 a² and the definition of a. Hence T < 2 T₀
throughout. Each inverse step changes the series outside
Hᵢ by at most 1000 a² · 80 B₀ T₀ ≤ T₀/(10m).
Outside f B the order remains at least six. Consequently

    |J_m − B| ≤ 6 T₀ (R^(−1/2)/a)⁶ ≤ 12·10¹⁰/R³.

This is below 1/(2R) on the whole ascent. The endpoint
signs of note 74 and the limit zero in the endless case
therefore hold, proving the test.

Now take N = 10¹⁰⁰, m = 24, and let w be the degree
16 truncation of the formal speed at 1/N plus or minus
N⁻¹⁶. [The exact tests](../../tests/test_b_launch_certify.py)
check that the normalized comparison value times N¹⁶
has magnitude between one and three with the respective
sign. The error times N¹⁶ is below 10⁻²⁰. The plus choice
gives permanent escape, and the minus choice returns
safely to N². Both are below point-mass escape speed.
The degree 16 value alone is unresolved by this comparison.
The two inputs differ only in a radial velocity and have
the same total angular momentum. This argument gives no
conclusion past the safe return.

~~~sh
uv run pytest tests/test_b_launch_certify.py
~~~
