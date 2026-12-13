# 107. An exchange that requires a bound third pair

On four of the sampled levels a switch from binary ij to binary ik
requires **negative two-body energy of jk** in between. Here i is
the heaviest body on each of these levels. The bound holds in space
as well as in the plane. It applies on every visit to a band of
shapes, including visits with no distant flight. With a large enough
hit floor this also gives a permanent restriction on the identity of
the far body up to the first hit.

I read the [Hill study](13-j-hill.md), its code and table, the
Jacobi argument of [note 37](37-b-transit.md) and the component
estimate of [note 92](92-b-return-graph.md). No external paper is
used. [Chemlean](../b_handover_gate.chem.py) checks four polynomial
steps. The mechanics, continuity, inequalities and joins to the
[rational calculation](../b_handover_gate.py) and
[examples](../../tests/test_b_handover_gate.py) are by hand.
Floats choose the original starts only.

## 1. A shape constraint

Use G = 1 and positive masses. Let W be the magnitude of the
negative centre energy and L the magnitude of angular momentum.
Use the following mass factors and distances.

    m = mⱼ+mₖ,     M = mᵢ+m,      A = mⱼ mₖ,      B = mᵢ m,
    n = A/m,       f = B/M,       K = 2W M L²,
    p = min(rᵢⱼ,rᵢₖ),       l = rⱼₖ,        y = l/p.

Consider the band max(rᵢⱼ,rᵢₖ) ≤ h p, with h ≥ 1. For h = 1
the two distances coincide. Every switch of their order passes
through this set. Choose 0 < t < 1. Test

    K > (A/y+B)² (A y²+B h²)          at both y = t and y = 1+h.   (1)

Then throughout the band y < t. In fact with moment of inertia I,
positive potential U and kinetic energy T in the centre frame,

    L² ≤ 2 T I,     W = U−T,      K ≤ M I U²,
    M I ≤ p² (A y²+B h²),         U ≤ (A/y+B)/p.

The third inequality uses 4T(U−T) ≤ U². The right side in (1)
has derivative of the sign of y³−h². Thus the whole interval
[t,1+h] is excluded. The triangle inequality gives y ≤ 1+h.

## 2. Binding the other pair

Let q be the relative position of j,k and Y the position of i
relative to their mass centre. Write T₁ = n|q′|²/2 and
T₂ = f|Y′|²/2. The two-body energy in question is Eⱼₖ = T₁−A/l.
The key is to charge only the fraction y of T₁ to the angular
momentum bound. Cauchy on the two angular momenta gives

    L² ≤ 2(y T₁+T₂) (n l²/y + f |Y|²).

Since I = n l² + f |Y|², the second factor in parentheses is at
most p² C/M, where

    z = min(t,M/(2mᵢ)),          C = B h² + n (M z − mᵢ z²).

Indeed y² A + M n (y−y²) = n (M y−mᵢ y²), maximized at z
on [0,t]. Using the same fraction on the potential makes y A/l
equal to A/p. Consequently

    −W ≥ (1−y) Eⱼₖ + M L²/(2 C p²) − (A+B)/p
       ≥ (1−y) Eⱼₖ − C (A+B)²/(2 M L²).

The second line minimizes a quadratic in 1/p. If

    η = 1 − (A+B)² C / K > 0,

then Eⱼₖ ≤ −η W/(1−y) < −η W throughout the band.
This is an instantaneous Kepler energy. Nothing here ensures
it remains negative after leaving the band.

There is also an absolute gap bound. Put D = B h² + A t².
Use the ordinary kinetic energy bound with I ≤ D p²/M to get

    W l² − A l − B l y + M L² y²/(2D) ≤ 0.

Minimize in y to obtain

    l ≤ A / (W (1−B² D/K)) = G₀.                                  (2)

The denominator is positive by (1) at t. A positive lower bound
for W suffices throughout. Replacing W by this bound lowers K and
η and raises G₀.

## 3. Sampled levels

These four starts in note 13 have a single forbidden Euler order
according to its interval test. We use (1) directly. Indices start
at zero. The bounds for η and G₀ below are rounded out at h = 1.

| Draw | i | t | η greater than | G₀ below |
| --- | --- | --- | --- | --- |
| 101 | 1 | 0.39 | 0.07 | 0.654 |
| 551 | 2 | 0.42 | 0.09 | 0.484 |
| 1059 | 0 | 0.16 | 0.01 | 0.157 |
| 1561 | 1 | 0.34 | 0.03 | 0.181 |

For h = 1.002 the respective choices of t are 0.40, 0.42, 0.18,
0.36 and the lower bounds on η are 0.068, 0.090, 0.005, 0.030.
Thus a switch between opposite sides outside the band requires
an interval of binding. For instance if d is a positive floor
and V bounds relative speeds, travel from equality to a band
edge takes at least (h−1)d/(2V), by the rate of change of
rᵢⱼ−rᵢₖ. One may take V² = 2(A+B)/(d times the least pair
reduced mass). An unbounded sequence of switches between these
two distant binaries would force infinitely much time with
jk bound. This leaves open repeated passages through the band.

## 4. A diameter bound even without a Hill circle

If d > G₀ at h = 1 then the order of rᵢⱼ and rᵢₖ cannot
change on a safe prefix. Suppose the first is initially smaller.
By energy,

    W ≤ A/d + B/rᵢⱼ,        rᵢⱼ ≤ B/(W−A/d) = b.

The denominator is positive by (2). Thus only k can go arbitrarily
far. If also 2Wd > mᵢmⱼ, apply the final concavity estimate of
note 92 with this width b. To recall it, write R for the distance
of k to the ij centre, a = mᵢmⱼ, c = mₖ, P = (mᵢ+mⱼ)c,
n₁ = a/(mᵢ+mⱼ), f₁ = P/M. Choose R₀ ≥ max(2b,R_initial)
by doubling until

    H = 2W−a/d−2P/(R₀−b)−2n₁ c b²/(R₀−b)³ > 0.

At R ≥ R₀ the second derivative of n₁ rᵢⱼ²/2 is at most −H,
by substituting the pair energy and bounding the tide by
2c b/(R₀−b)³. The function lies between zero and n₁ b²/2.
Comparison at the midpoint bounds the duration of such an
interval by 2b √(n₁/H). Since |R′|² ≤ 2(a+P)/(d f₁), this
bounds the diameter on the entire safe prefix.

For a test at the original d = 1/1000 take the rational draw
1059, divide each position by s² and multiply each velocity by s.
The masses are unchanged. These are **new starts**. K stays fixed,
but G₀ and all limiting parabolic pair axes shrink by s².

* At s = 13 the 01 and 02 axes both exceed d. Nevertheless the
  first pair stays within 0.012 while safe and only 2 can go
  arbitrarily far.
* At s = 16 the 02 axis still exceeds d. The 01 width is below
  0.008 and the diameter is below 0.289 throughout the safe
  prefix. The original circle test in b_confined_pair is
  inconclusive here.

Both new starts actually hit. The 160-bit ellipsoid run of
[note 71](71-b-forward-fates.md) gives a strict hit of 01 at
step 5 for s = 16 and step 6 for s = 13. I read its replay
code and used the same test on the upper distance endpoint.
The unscaled draw does not meet the gap test at the original
floor and neither hit belongs to that draw.

## 5. Unequal masses which do stay

There are also cases where this argument applies throughout a
safe orbit. Take d = 1/1000 and

    masses = (33872,592,1776)/19479,        X = (0,1,4/3),
    positions = (X/324,0),                  velocities = (0,18λ X),

where the coordinate formulas are componentwise over bodies.
Take 101/100 ≤ λ ≤ 26/25. With t = 1/5, h = 1 and i = 0,
the tests give G₀ < 0.00084 and η > 0.07. The 01 width is
below 0.009 and the diameter bound below 1.2 while safe.
The 02 limiting parabolic axis is above d. The endpoint at
the larger λ suffices for these inequalities since W decreases
and K decreases as λ²(2−λ²). Use the same R₀ and upper width
as at that endpoint for the concavity estimate.

In fact these are collinear motions of constant shape. One can
verify safety independently. At the unscaled positions X write
gᵢ for the signed Newtonian acceleration. Direct substitution
gives gᵢ−g₀ = −Xᵢ for each body. Hence relative to body zero
the positions are Xᵢ times one vector z solving

    z″ = −z/|z|³,     z(0) = (1/324,0),      z′(0) = (0,18λ).

Indeed the accelerations rotate with z and scale by |z|⁻².
Translating to uniform centre motion restores the original data.
The radial energy equation bounds |z| between 1/324 and
λ²/[324(2−λ²)], its two turning radii. The smallest gap is
at least 1/972 > d, the diameter is below 1/200 and continuation
gives all positive time.

The collinear order with 1 in the middle is open under the
ordinary shape test. To see this fix the centre and inertia of
the unscaled X. On that circle the distances between neighbours
are positive linear forms restricted to an arc. Each reciprocal
has strictly positive second derivative in angle, since the
distance has second derivative equal to its negative. The same
holds for the extreme gap. Thus the central shape, stationary
by the acceleration identity, minimizes U in that order. At this
shape U = I by taking the mass scalar product of the acceleration
with minus the centred position. The ratio of K to M I U² is
λ²(2−λ²) < 1. So there is a shape path between the 01 and 12
collision regions. The prefix bound above also uses the floor.

All strict comparisons for the prefix bound persist under small
perturbations, including ones breaking collinearity. The separate
proof of safety uses the exact constant shape. It gives no such
claim for nearby starts.

~~~sh
uv run python three_bodies/b_handover_gate.py
uv run pytest tests/test_b_handover_gate.py tests/test_b_confined_pair.py
uv run chemlean --sorries three_bodies/b_handover_gate.chem.py
~~~
