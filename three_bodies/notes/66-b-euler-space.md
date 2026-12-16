# 66. Every rational line through the rotating start in space

Use the same rotating start, three unequal masses, scaling
and hit floor as in [note 65](65-b-euler-exit.md). Now allow
all velocities and positions in three dimensions. In **every
fixed rational straight direction**, sufficiently close to
the rotating start, there is an exact decision on each side.
It requires at most a quadratic term. A pointwise version
decides all rational inputs with common denominator Q at
distance at most Q^(−α) for any fixed α > 8/9 and Q large.

The distinction from the planar case is a pure change of
shape perpendicular to the plane. It produces no linearly
growing component. We show that its first nonlinear effect
on that component cannot cancel for rational directions.
The sign in this case is the same on both sides of zero.
This still gives no decision for general rational starts.
In particular the result on lines does not include arbitrary
curves tangent to these lines.

I read note 65, [b_euler_exit](../b_euler_exit.py) and the
branch enclosure in [b_branch_box](../b_branch_box.py).
No paper is used. [b_euler_space](../b_euler_space.py) makes
the rational test. [b_euler_vertical](../b_euler_vertical.totum.py)
checks two oscillator identities and the projected force
coefficient. [The tests](../../tests/test_b_euler_space.py)
include the two three-dimensional interval calculations.
The dynamics, scalar projection, transformations, estimates
and joins to the solver and note 65 are by hand.

## 1. A correction for the two vertical oscillations

Keep the decomposition and variables U,V of note 65 for
the horizontal coordinates, with A = A_D. Write the three
heights as xᵢ T + wᵢ Z after subtracting the centre. Use
Y = (T,T′,Z,Z′). To first order

    T″ = −T,          Z″ = −D Z.

Indeed the vertical derivative is the transverse derivative
and there is no rotation term in that direction. Call this
linear evolution S(t). Both 2 by 2 blocks have maximum row
sum at most 2, by the sine and cosine solution and 1 < D < 3.

Let l be the first row of the growing projector P of note 65,
so l A = λ l. The vertical contribution to the quadratic
term in V′ has only a third coordinate, given by

    F(Y) = 3D T Z + (3/2) β Z²,       β = 10133399396/2613876075.

For body i the horizontal term from the expansion in heights is

    (3/2) Σ_{j ≠ i} mⱼ (xᵢ−xⱼ)
        [(xᵢ−xⱼ)T + (wᵢ−wⱼ)Z]² / |xᵢ−xⱼ|⁵.

Project onto the w coordinate as in note 65. The first
square gives zero since Bx = x, the mixed term uses Bw = D w,
and the last square gives the displayed rational β after
removing the factor 3/2. No horizontal-vertical products
occur in the second derivative of a horizontal force, by
reflection. With no shape change V = 0 the purely horizontal
quadratic term also vanishes.

Use e₃ = (0,0,1,0) in the four horizontal coordinates. Put

    Q(Y) = l e₃ ∫₀^∞ exp(−λs) F(S(s)Y) ds,
    y = l V + Q(Y),                  a = y(0).                    (1)

This Q is a quadratic form. Translating the integration
variable shows its derivative along the linear vertical
flow equals λ Q − l e₃ F. Thus y′−λ y has no pure vertical
quadratic term. We bound its remaining terms in section 3.

## 2. The arithmetic of the correction

Write (A₀,B₀,z,u) for Y(0) and t = λ². Define

    L₁ = (t+D+1)² − 4D,              L₂ = λ(t+4D),
    C = λ[(t+D+1) A₀ z + 2 B₀ u]
            + (t+D−1) A₀ u + (t+1−D) B₀ z,
    E = (t+2D) z² + 2 λ z u + 2u².

The integrals of TZ and Z² under S(s) with weight exp(−λs)
are C/L₁ and E/L₂. For instance expand T and Z as cosine
and sine at frequencies 1 and √D, dividing the sine terms
by the respective frequencies. Use the sum and difference
identities and the integrals λ/(λ²+r²), r/(λ²+r²)
for cosine and sine of frequency r, obtained by integrating
the complex exponential. Since l e₃ = (t+D−1)/(2λ(t+ω²)),
the numerator of a after clearing denominators is

    f(λ) L₁ L₂ + (t+D−1)[3D C L₂ + (3/2) β E L₁],                (2)

where f is (1) of note 65 for the horizontal shape V(0).
The denominator 2λ(t+ω²)L₁L₂ is positive and below 20000
by λ < 7/4, t < 49/16, D < 11/5 and t+ω² < 6.
Reduce (2) modulo the quartic in note 65. Its four rational
coefficients detect zero exactly, and otherwise the bisection
in that note divided by 20000 gives a positive lower bound
L for |a|, comparable to it by fixed factors.

**Claim.** If V(0) = 0 and (z,u) is nonzero, then Q(Y(0))
cannot vanish for rational A₀,B₀,z,u.

Write k = β/(2D) > 0, R = L₁/(t+4D). A zero would give
λ C + k R E = 0. Separate the coefficients of 1 and λ
over the quadratic field of t as in note 65. Dividing the
even part by t gives the two identities

    (t+D−1) A₀ u + (t+1−D) B₀ z + 2 k R z u = 0,
    (t+D+1) A₀ z + 2 B₀ u + k R [(t+2D) z² + 2 u²]/t = 0.       (3)

Use t² = (D−2)t + (D−1)(2D+1). With n = 18D²−7D+1
and h = 3D/[(2D+1)n], direct multiplication gives

    R = (3D/n) [3(D−1)² + (3D+1)t],
    R/t = h [3D²+14D−5 + (3D−3)t],
    R(t+2D)/t = h [12D³+19D²−10D+3 + (12D²−D+1)t].

These identities are checked by fraction arithmetic in the
tests. The coefficients of 1 and t must vanish separately.

* If z = 0, the coefficient of t in the second equation
  is 2 k h (3D−3) u², strictly positive.
* If u = 0, subtract D+1 times that coefficient from the
  constant coefficient in the second equation. The result
  is k h z²·2(4D−1)(D−1), strictly positive.
* Otherwise the first equation gives
  A₀/z = −k (18D²−6D)/n by adding its coefficient of t
  to its constant coefficient divided by D−1. The coefficient
  of t in the second equation then gives
  k h (3D−3)(2u²−z²) = 0. This would make √2 rational.

This proves the claim. It is important that V(0) be zero
here. One may prescribe nonzero rational V(0) of quadratic
size to cancel the correction, since the four coefficients
in f can be chosen arbitrarily over the rationals.

## 3. Following the corrected coordinate

All norms below are maximum component norms unless indicated.
Set r = max(|U|,|V|,|Y|). Let N denote the entire nonlinear
remainder after subtracting the linear systems. When r ≤ .001
we have

    |N| ≤ 5000 r²,
    |N_V−e₃ F| ≤ 10000 r |V| + 10⁷ r³.

Indeed each pair displacement is at most 2.5√3 r in Euclidean
norm. The second derivative argument of note 65 costs at most
3·1.1·6·(2.5√3)²/.48⁴ < 10000. The norm of the third
derivative of the force is at most 204/.48⁵ along all
these segments. Differentiate the reciprocal distance
four times, counting three terms of coefficient 3, six
of coefficient 15 and one of coefficient 105. Thus the
third order Taylor remainder costs at most
3·1.1·204·(2.5√3)³/(6·.48⁵) < 10⁷. For the remaining
horizontal quadratic term subtract at V = 0, as in section 1.

Consequently

    |Q| ≤ 10⁶ r²,      |dQ| ≤ 2·10⁶ r,
    |y′−λy| ≤ 10⁶ r |V| + 10¹¹ r³.                               (4)

Use |l| ≤ 13 as a linear functional, the integral (1) with
|S| ≤ 2, and the same bound 10000 on the second derivative
of F. For the second line the vertical error enters multiplied
by dQ.

Suppose now ρ = r(0) ≤ 10⁻⁴⁶. If V(0) and the last two
coordinates of Y(0) vanish, the Kepler solution still works
in space. Its common vector is just tilted, with the same
energy and angular momentum estimates as in note 65. Otherwise
require a nonzero a. Choose H from L as before, so 2ᴴ L ≥ 1.
Use the following exact sufficient tests.

    b = 1000(1+H)ρ,         c = 1000 |V(0)| + 10⁷ (4+H) b²,
    b ≤ 10⁻⁴²,              b H² ≤ 10⁻²⁵,
    bc + b³ ≤ 10⁻³⁰ L.                                             (5)

In particular c ≤ b, since H ≥ 1. Write Z₀(s) = |a| exp(λs),
denoting this scalar by p below. By (4), p starts below
δ = 10⁻²⁴ and reaches it at some time ≤ H. Try

    r ≤ 3p+b,             |V| ≤ 3p+c

up to this time. The following estimates close the comparison.

First, by variation of constants with the bounds of note 65,

    |U|, |Y| ≤ b/10 + 10⁷ p² + 10⁶ b²(1+H)²,
    |V−v l V| ≤ 100 |V(0)| + 10⁷ p² + 10⁶ H b².

For the first line bound the convolution against p² using
100 exp(λs), and against b² using 100(1+s), since
r² ≤ 18p²+2b². For the second line the nongrowing propagator
is bounded by 100, giving a factor at most H on b².

Next use (4), with r |V| ≤ 9p²+6bp+bc and
r³ ≤ 108p³+4b³. Convolution with exp(λs) gives

    |y−sign(a) p| ≤ 10⁷ p² + 10⁻¹⁷ p.

Indeed the p² and p³ costs together have coefficient at most
(9·10⁶+108·10¹¹δ)/λ on p². The terms proportional to p
or constant cost at most

    [6·10⁶ bH + (10⁶ bc + 4·10¹¹ b³)/L] p

by (5) and λ > 1. Finally |Q| ≤ 10⁶(18p²+2b²).
Using |v| < 2 and V = (V−v l V) + v(y−Q), we get

    |V−sign(a) p v| ≤ c/5 + 10⁸ p² + 2·10⁻¹⁷ p.

This and the U,Y estimates strictly improve the two trial
bounds, since 10⁶ b(1+H)² ≤ 4·10⁻¹⁹. All gaps stay above
.49. The motion therefore reaches p = δ. At this time
the errors in U,V,Y relative to the linear growing state
are below 10⁻³⁸. As in note 65, use the instantaneous
frame to orient the axes. All inertial coordinates lie
in the boxes with radius 10⁻³² used in `spatial_box`.

With the third direction included the 160-bit checks still
give the same inequalities as note 65. The positive box
clears .498 through time 49 in 60 steps. Body 2 then escapes
with radial speed above .344 and both other bodies stay
more than .902 apart. The negative box reaches a distance
below .36 between 1 and 2 at time 33 in 35 steps. Restore
the input units as in note 65.

## 4. Coverage

On a rational line at parameter τ the deviations are linear
in τ. If the horizontal V direction is nonzero, the growing
coefficient has a nonzero linear term by note 65. Thus
L is comparable to |τ|. Otherwise a shape change must
have a nonzero vertical component. Now L is comparable
to τ² by section 2 and c = 10⁷ (4+H) b². In either case
H = O(1+|log |τ||), and (5) holds eventually. This also
gives the signs from the direction alone.

For example leave the horizontal coordinates of the rotating
start unchanged. In the calculation units put the three
heights equal to 10⁻⁶⁰ wᵢ with zero vertical velocities.
This gives escape. Using 10⁻⁶⁰(wᵢ−xᵢ) instead gives a hit.
Reversing all heights preserves each answer. Both examples
pass the exact pointwise test.

For common denominator Q and ρ = O(Q^(−α)), α > 8/9,
first suppose V(0) is nonzero. By note 65 (4) the linear
term has magnitude at least a constant times Q⁻⁴ ρ⁻³.
This dominates the O(ρ²) correction uniformly. Hence
H = O(log Q) and (bc+b³)/L tends to zero by the bound
O((1+log Q)³ Q⁴ ρ⁵). If V(0) is zero but there is a
vertical shape change, the same determinant argument
applied to the reduced cubic (2) gives a lower bound
of a constant times Q⁻⁸ ρ⁻⁶. Indeed the coefficients
are now O(ρ²) with common denominator dividing a fixed
multiple of Q². Again H = O(log Q), and (bc+b³)/L
is O((1+log Q)⁴ Q⁸ ρ⁹), tending to zero. Thus (5)
passes uniformly for sufficiently large Q.

~~~sh
uv run pytest tests/test_b_euler_space.py
~~~
