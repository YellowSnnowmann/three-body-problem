# 58. Forever on most of a fixed energy and spin curve

Here is a proposed application of
[note 57](57-b-nonresonance.md). For each sufficiently large
integer N take the same three masses, the same **rational
positions**, the same negative energy and the same angular
momentum along a one-parameter curve of velocities. The
velocities are rational functions of t with rational
coefficients. Take −1/10 ≤ t ≤ 1/10.

* Outside a set of t of length O(exp(−c N³)), the three
  bodies stay together **forever** in both directions. All
  gaps exceed 3/4. The same pair stays nearest.
* There are infinitely many outward crossings of the
  section S1 of Leaf B, with **positive Φ on every one**.
  The true pair energy margin stays above 1/(5N²), even
  between turns.
* For each fixed sufficiently large N and all sufficiently
  large Q, among reduced fractions t of denominator at most
  Q, at most O(exp(−c N³) Q²) fail to have the same safety
  and margin for |time| ≤ exp(Q^(1/40)). On that interval
  the successful starts make at least exp(Q^(1/41)) complete
  trips, with positive Φ at all the outward crossings.

Here c > 0 is independent of N,Q. Thresholds are existential,
and the lower threshold for Q can depend on N. The second
bullet concerns the real parameters in the first. **No
particular rational parameter has been proved to pass the
infinite test.** A short excluded set can contain all
rational parameters.

I read the averaging and orbit arguments of
[notes 52](52-b-averaging.md), [53](53-b-nested-time.md),
[55](55-b-resonant-drift.md) and 57. No external paper is used.
[b_velocity_curve](../b_velocity_curve.py) generates rational
inputs. [Its chemlean companion](../b_velocity_curve.chem.py)
checks scalar identities and strict comparisons. The joins to
the physical equations, analytic changes, differentiated
limits, measure estimate and rational count are by hand.

## 1. A rational parametrization of the velocities

Use the coordinates of note 53. Put

    (m₁,m₂,c) = (1/6,1/2,1/3),    m = 2/3,    K = 1,
    n = 1/8,    f = 2/9,    ν = n/m,
    S = N²,    ε = 1/N,     q = (1,0),    ξ = (0,1).

As before Y = S ξ, V = ε ζ. To leave a,b for the two
semimajor axes, write the reference velocity components
as A = 1/5, B = 4/5 and −k = −1/10. Set

    D = −B/A + ε³ k/A + t,
    W = D² + 1 + ε²(f/n)[1 + ε²(n/f)²],
    λ = −2 A t / W,
    (u₁,u₂,ζ₁,ζ₂) = (A,B,−k,0) + λ (D,1,ε n/f,1).                  (1)

The two signed specific spins are h = B+λ and
k_out = k−ε(n/f)λ. Thus the total spin n h + f k_out/ε
equals 1/10 + N/45 throughout. The change in twice the
kinetic energy divided by n is

    2λ [A D + B − ε³ k] + λ² W = λ(2 A t + λ W) = 0.

Indeed the kinetic form in these units is
|u|² + ε²(f/n)|ζ|². This explains the construction. Intersect
a line in the spin plane through the reference point with
the kinetic energy ellipsoid, and take its second root.
At t = 0 the line is tangent. All positions are fixed, so
the full energy H is fixed too. By (3) of note 53,

    H = −49/1200 − 199/(900 N²) + O(N⁻⁶).

We require no rationality of H. For rational t the state
in the centre frame is rational by the linear formulas of
note 53. Distinct parameters give distinct states. Indeed
λ is read from ζ₂ and it vanishes only at t = 0. Otherwise
u₁ gives D and hence t.

## 2. A common analytic domain

Write ℓ for the limit of λ as ε tends to zero. Then

    ℓ = −(2/5)t/[(t−4)²+1],     |ℓ| < 1/400,
    ℓ′ = −(2/5)(17−t²)/[(t−4)²+1]².

In particular |ℓ′| has a positive lower bound. These
expressions and (1) extend to a fixed complex neighbourhood
of the real interval with their denominators bounded away
from zero.

At ε = 0 the inner speed squared is A²+B² = 17/25 by
the kinetic identity. The outer scaled speed squared is
k²+ℓ². The limiting elements are

    a_* = 50/49,      b_* = 1/(d−ℓ²),     d = 2−k² = 199/100,
    e_*² = 1 − (B+ℓ)²/(m a_*),     E_*² = 1−k²(d−ℓ²).

Here e,E denote the inner and outer eccentricities. From
the bound on ℓ we get 1/5 < e_* < 13/50, hence
a_*(1−e_*) > 37/49 > 3/4. Also 15/16 < E_*² < 1.
The inequalities have uniform slack by compactness.
Both spins stay uniformly positive. These data fit the
compact nonradial, noncircular ranges of note 55 for all
large N. The scaled total spin C of that note is
ε n B + f k, independent of t.

In the reduced coordinates of note 55 let L,P/ε,U be
the three actions and Ω the gradient of the integrable
part in those canonical actions. The inverse changes from
physical data to the averaged variables tend to the identity
in the scaled Cartesian coordinates by note 53. Converting to
ellipse variables uses analytic maps on the ranges above.
For instance the pericentre direction comes from a nonzero
eccentricity vector, and the anomaly comes from the two
coordinates of section 3 of note 50, whose squared sum
is bounded away from zero. Angles can be lifted locally.
The final slow action substitution changes the inner
angular action by O(ε²) and its angles by O(ε²) by note 55.
Thus, uniformly along the curve,

    L → n√(m a_*),     P → f√b_*,     U → n(B+ℓ).                  (2)

These limits hold through three t derivatives. In detail
all changes and small errors just used have the same bounds
on slightly smaller fixed complex neighbourhoods, by the
analytic estimates of notes 52, 53 and 55. For the angles take
a finite cover by local branches on the limiting curve.
Shrinking each neighbourhood once, (1) still maps it inside
the corresponding domains for all large N. Cauchy's estimates
then apply directly in t. This gives uniformly bounded first
three derivatives for the scaled actions and angle lifts.
No differentiation of the number of averaging steps with
respect to ε is involved.

## 3. Bending of the frequency curve

Use the scaled frequency curve in note 57,

    (Ω₂/(ε³ Ω₁), Ω₃/(ε⁶ Ω₁)).

Write ω = √(m/a_*³). From (2) and the differentiated
expansion of note 55 its limit, through three derivatives, is

    X = (d−ℓ²)^(3/2)/ω,        Y = M (B+ℓ) X,
    M = 3 f a_* / (4 m² k³) = 18750/49.

Indeed the two fast frequencies after removing the ε³
factor from the second tend to ω and b_*^(−3/2).
The third, divided by ε⁶, tends to 2 q_* n(B+ℓ)/(f k)³,
where q_* is the coefficient called q in section 1 of
note 55,

    q_* = 3 f⁴ ν a_* / (8 b_*^(3/2) m n²).

Use ν = n/m to obtain the displayed M. The derivative
limits again follow on smaller fixed domains.

Differentiate first in ℓ. The determinant of the velocity
and acceleration of (X,Y) in this coordinate equals

    M [2 X_ℓ² − X X_ℓℓ] = 3 M (d−ℓ²)(d+4ℓ²)/ω².

Changing parameter to t multiplies the determinant by (ℓ′)³.
Its absolute value is bounded below by a positive constant
even at t = 0, where X′ vanishes. Thus the actual scaled
frequency curve has the same nondegeneracy for large N.
Its speed is bounded below as well, since its acceleration
is bounded. This verifies the remaining hypotheses of note 57.

## 4. Every outward crossing on the good set

By note 57 the element estimates (1) of note 53 now hold
with the times and exceptions stated above. The bounds
of section 2 put the inner pericentre above 3/4 with fixed
slack. Both outer distances stay between fixed positive
multiples of N². On the selected intervals, including the
infinite ones, equation (2) of note 53 gives

    S (nI − H) = f (d−ℓ²)/2 + o(1) > 1/5,

where I is the physical specific energy of the inner pair.
The inequality holds for large N and all t in our parameter
range to which the estimate applies.

Use the hit threshold 1/1000 for S1 with body 3 far.
Write R = |Y|. Uniformly, S1/S tends to 4k² = 1/25,
strictly between the scaled outer turning radii by section
6 of note 53. The scaled outer eccentricity stays away
from zero. The lifted outer eccentric anomaly therefore
increases at rate at least c₁/N³ by section 5 there. Each
full cycle gives an outward crossing, a maximum and an
inward crossing. On the infinite interval this gives
infinitely many such trips. In positive time exp(Q^(1/40))
it gives at least exp(Q^(1/41)) complete trips once Q
is sufficiently large depending on N.

At each crossing equation (7) of note 53 yields

    S Φ = −(d−ℓ²)/2 + 1/(32k²) + o(1)
        = 213/100 + ℓ²/2 + o(1) > 2.

All these errors are uniform in the time and in the surviving
parameters. In particular a positive lower bound on −Φ at S1
is **not necessary** for safe bounded motion of these real
starts. This does not decide whether that sign is necessary
for any more restricted class of rational starts.

## 5. Counting parameters and comparing denominators

The count in note 57 uses t = p/q in lowest terms with
1 ≤ q ≤ Q. There are at least a constant times Q² such
parameters in our interval. Indeed before imposing coprimality
there are Q²/10 + O(Q) pairs. Those with a common divisor
are at most

    (Q²/10) Σ_{j≥2} j⁻² + O(Q log Q)

by summing the same bound at Q/j for 2 ≤ j ≤ Q. The sum
of inverse squares starting at two is at most 1/4 + 1/2
by integral comparison. Thus the exceptional proportion is
O(exp(−c N³)).

For fixed N the least common denominator of the relative
state coordinates is between two positive multiples of q²
depending only on N. To see this, put D = D₀ + p/q in (1).
After clearing fixed denominators,

    λ = A₁ p q / F(p,q),
    F(p,q) = A₂ p² + A₃ p q + A₄ q²

with integer coefficients, A₁ nonzero and A₂,A₄ positive.
The form F is a positive multiple of q² W, thus comparable
to q² here. The common divisors of F with p and with q
divide A₄ and A₂ respectively, by reducing modulo p and q.
So cancellation in λ costs at most |A₁| A₂ A₄. The relative
velocity component u₂ = B+λ gives the lower bound after
allowing the fixed denominator of B. The upper bound follows
from (1) since even D λ has denominator dividing a fixed
multiple of F. The change to and from centre coordinates
costs only fixed rational factors.

This comparison concerns height. It does not promote the
finite test for fractions to an infinite one. A given fraction
can be among the exceptions at every larger Q.

~~~sh
uv run chemlean --evidence three_bodies/b_velocity_curve.chem.py
uv run pytest tests/test_b_velocity_curve.py
~~~
