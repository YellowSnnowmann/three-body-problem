# 45. What the large repeating motions tell us about Leaf B

We can say more about the motions of [note 42](42-b-retrograde.md).

1. On each of its 20 sampled levels there are safe repeating
   motions with **both** raw escape signs of [note 43](43-b-sign-reversal.md)
   on **every** outward leg. They reverse before the maximum.
2. **No point** of any of the constructed motions on these
   levels has rational relative positions and velocities.
   Thus changing the starting time, reversing direction or
   rotating the plane cannot turn them into rational solutions
   on these levels. This includes the ten unresolved draws.

The second assertion concerns these large motions, not all
bounded or parabolic motions on the level. The example of
[note 44](44-b-velocity-fibres.md) has rational energy and
does not have the arithmetic obstruction.

I read the relevant parts of [notes 18](18-b-kepler-mean.md),
[33](33-b-algebraic-boundaries.md), 42 and 43. No external
source is used. The analysis, field argument and connection to
the motions are by hand. [b_pass_bounds](../b_pass_bounds.totum.py)
checks the error budget in section 1.
[b_level_radicals](../b_level_radicals.py) checks the ranks,
shape counts and distance comparisons using rational arithmetic.
The generator uses floats only to choose the original fractions.

## 1. Outward energy signs on every repetition

Use the variables and units of note 42. To avoid confusing the
inner eccentricity B with an energy, put

    K = |V|²/2 − 1/R,       Q = (3ddᵀ−Id)/(2R³).

Here K−Ψ is the outer energy per unit f with the **true**
interaction. First take a parabolic shot F = 0 with arbitrary
p in the launch rectangle. All the bounds of section 4 of note
42 hold for it. Their proofs needed only |p| ≤ 1/2. With M₀
the initial mean binary moment of that note, we claim

    |K(t) − ν Q(t):M₀| < (5/4) ν/H⁶                               (1)

on the whole ascent. A colon denotes full contraction.
Both terms vanish at infinity. Use K' = V·W and the exact
identity for any fixed symmetric matrix A

    Q':A = V·G(A)/R⁴.

This follows by differentiating Q on rank-one squares, then
by linearity. Integrate from t to infinity, using the force
remainder of note 42 and

    q q − M₀ = M − M₀ + N' − E₂.

Here are the costs in units ν/H⁶. Take l = 1.0001.

* The force remainder costs at most
  4.2 · 1.54³ l⁷ · 2.01 · 8/H². Indeed dt = R² dθ/h,
  ∫w³ dθ ≤ 8 and H|V| ≤ l (1+|D|) ≤ 2.01.
* For the change of M use its variation bound 50 · 0.000055.
  Multiply by 3 · 2.01 l⁶ · 4.8 using h|V| ≤ 2.01 and
  ∫w² dθ ≤ 4.8.
* For N' integrate by parts against the functional
  A ↦ H⁶ V·G(A)/R⁴. With another factor H³ the functional
  has norm at most 105 and variation at most
  3 · 160 + 17 · 35 · 4. In fact (H²/R)⁴ decreases from at
  most 17. The variation of H V is at most 4.01 since its
  derivative in angle has norm at most
  (H/h)(1+7.6ν/R²). Thus H⁹ V/R⁴ has norm at most 35
  and variation at most 160. Use the bounds 3 and 17 for
  G and its angle derivative from section 6 of note 42.
  The boundary at infinity vanishes. Allowing two boundary
  terms, the cost together with E₂ is at most

      [3(2 · 105 + 3 · 160 + 17 · 35 · 4) + 70 · 105 · 0.000055]/H³.

At H ≥ 25 the three costs sum to less than 5/4, as claimed.

At launch, with X,Y₁ as in note 42,

    H⁶ Q₀:M₀ = (2λ)³ a₀² (2X−Y₁)/2 > 1.9

since 2X−Y₁ ≥ 1/2. During the first ten time units the
change is at most 10 · 105 · 1.5/H³ < 1/8 by the functional
bound above. Thus K stays positive there with strict slack.
The angle between the two displacements sweeps more than π
in that time because the rotations are opposite and the inner
speed in angle exceeds 0.8/1.54². At an interior perpendicular
crossing the outer distances both exceed R, so Ψ < 0 and
K−Ψ > 0 as well. The radial speed is strictly positive there.

Take the sequence of repeating solutions in note 42 with
maximum tending to infinity. Pass to a subsequence converging
at launch to a parabolic shot. On its first ten units the
strict positivity of K persists for all sufficiently late
members by continuous dependence. The maximum is later than
ten and there is a perpendicular crossing during this interval.
At the maximum itself both K and K−Ψ are negative for all
sufficiently large radii, since h is bounded and Ψ = O(R⁻³).
Each sign therefore reverses on strict ascent. Repetition up
to rotation gives these reversals **infinitely often on one
motion**, always with the same pair. For any prescribed ratio
R/r the same proof works above that ratio by raising the lower
bound on H in (1) of note 42 and choosing suitable masses.
It concerns signs away from the maximum. The margin at the
maximum is positive and repeats unchanged.

## 2. How much of the energy can disappear into a number field?

Work now in the original units. Use rational masses and
G = 1. Let one given rational start have pair weights
wᵢ = mⱼ mₖ and squared distances dᵢ, numbering the three
pairs in any fixed order. Its centre energy is

    E = T₀ − Σ wᵢ/√dᵢ,         T₀ rational.

Let r be the rank of the square classes of the dᵢ in the
positive rationals modulo squares. This is the largest number
of them for which no nonempty subproduct is a square.

Take any other collision-free state with the same masses and
E. Suppose its relative coordinates and velocities are all
in a real number field K. Its centre kinetic energy is in K
and its squared distances Dᵢ are in K. Denote the rank of
the original dᵢ modulo squares **in K** by s. Then

    2^(r−s) divides [K:ℚ].                                         (2)

Indeed the subgroup of rational classes generated by the dᵢ
that become squares in K has rank r−s. Adjoining the square
roots of that many independent rational generators gives
a subfield of K of degree 2^(r−s).

For clarity, the elementary fact used here works over either
base field. Roots of independent classes generate a field
with basis the square-free products of the roots, and one
may flip each sign independently. Induct on the generators.
A square root of an element of the base in the preceding
extension would have to be an eigenvector for every sign
flip, since its square is fixed. Distinct basis monomials
have distinct sign patterns, so this root would be a single
monomial times a base scalar. Independence excludes this for
the next generator, which therefore doubles the degree and
allows the extra sign flip. The old flips extend by keeping
the new root fixed. In particular, positive square roots from
distinct classes are linearly independent over the base,
including the class of one.

Compare the two energy expressions, grouping radical terms
in the two potentials by square class in K. For every
nontrivial class the **sums of the actual positive terms in
that class must agree**. This follows by taking a basis for
the combined classes of the dᵢ and Dᵢ. Reciprocal roots
have the same class and differ within it by factors in K.
Only the trivial component can change with kinetic energy.
There are at least s distinct nontrivial groups on the old
side, each contributing at least

    u = minᵢ wᵢ/√dᵢ > 0.

Consequently, if **some two** of the three new positive
potential terms have sum below u, then s ≤ 1. Only the group containing the remaining term could
reach u. Hence

    2^(r−1) divides [K:ℚ]       for r ≥ 1.                          (3)

This applies to arbitrary states, even without equal angular
momentum. In particular if r ≥ 2, at a rational state with
this energy the diameter cannot exceed 2 Σ wᵢ / u. Otherwise
two gaps would exceed half that bound by the triangle inequality.

## 3. Testing every time on the constructed orbits

For each successful pair on each level of note 42, including
the parabolic shot, both outer distances are always greater
than or equal to

    g = b [h_min²/2.002 − 1.54],
    h_min = (ℓ + 0.85 n √κ)/f.

Indeed the outer minimum in scaled units is H²/(2λ) and
the inner separation stays below 1.54. This holds also on
the reflected pieces and rotated copies. Thus the sum of the
two outer potential terms is bounded by c(1−c)/g.
The calculation verifies strictly

    (c(1−c)/g)² dᵢ < wᵢ²       for each original pair i.

This proves the premise of (3) without approximating an orbit.
On 19 of the 20 levels the divisor is four. On draw 1694 it
is two. All 20 exclude rational coordinates and velocities
at every time. For example, draw 1772 cannot be one of the
constructed motions even at a different phase. The energy
of a nearby rational start might be slightly different. This
argument requires exact equality.

## 4. The rational shapes on the other side

Across the full sample 194 starts have rank three and only
1694 has rank two. At rank three the three original classes
are distinct and nontrivial over the rationals. A new rational
state on that level needs at least one term in each class.
Thus it has exactly one in each. The kinetic energy agrees as
well and the only possible ordered squared distances are

    Dᵢ = (wᵢ/w_{π(i)})² d_{π(i)}

for a permutation π. In this formula the weights stay attached
to the original body labels. At a collinear rational state
all gaps would have rational ratios, giving at most one class.
Consequently the triangle must have positive area. In the
plane the area must be rational by the determinant formula.
Compute sixteen times its square as (Σ Dᵢ)² − 2 Σ Dᵢ².

| Ordered triples left after these necessary tests | Draws of rank three |
| --- | --- |
| 1 | 129 |
| 2 | 62 |
| 3 | 1 |
| 4 | 2 |

For 129 draws **every rational state** of the same energy,
masses and ambient dimension has the original three labelled
distances. For the others these are upper counts only. No
realizability of the extra triples is assumed. The reflection
search of note 44 stays within the original triple.

~~~sh
uv run python three_bodies/b_level_radicals.py
uv run pytest tests/test_b_level_radicals.py
~~~

A real motion from rational data need not remain rational.
These restrictions apply at instants of exact arithmetic
membership. They give no uniform upper bound on its intervening
real excursions. A proof of boundedness using the rational
initial condition would have to propagate additional information
through those excursions.

## 5. A uniform gap for rational approximations with bounded denominator

There is an elementary quantitative version. Fix the original
negative E with rank at least two and the rational masses. Take
**any** rational state with relative coordinates and velocities
on the grid (1/Q)ℤ, Q a positive integer. Let P = Σ wᵢ.
If its diameter D exceeds 2P/u then its energy E* satisfies

    |E* − E| ≥ C Q^(−8447)

with a positive constant depending only on the original data.
No bound on the numerators is required. The power here is crude.
This limits methods that try to replace a distant state by
fractions while keeping the energy much more accurately than
the state.

Here are details of the gap estimate. Constants denoted by C
or c below can vary from line to line. Assume |E*−E| < |E|/2,
since otherwise the claim is immediate. A smallest gap is at
most 2P/|E| by energy. All gaps are at least 1/Q. Thus
T* ≤ P Q. Each gap is √Nᵢ/Q for a positive integer Nᵢ,
and a fixed integer times Q² T* is integral by the relative
kinetic energy formula.

Consider E minus T* plus any subset of the new positive
potential terms. If the result is nonzero and t terms were
used, its absolute value is at least

    c (Q² ∏ √Nᵢ)^(−m) Q^(1−m),          m = 2^(3+t),                (4)

where the product is over those terms. Indeed work in the
multiquadratic field generated by the three original roots
and those t new roots. Its degree is at most m. Each conjugate
is bounded by C Q by the same estimates, since signs alone
change. Multiply by a fixed integer times Q² ∏ √Nᵢ to make
the expression integral over ℤ. Explicitly, clear the fixed
denominators and express the old radicals using square roots
of integers. The product of all conjugates of this multiple
is a nonzero integer. One can also see this by using independent
square classes as in section 2. The product is rational, is
a polynomial with integer coefficients in roots of integers,
and on collecting terms only integer square roots contribute
to its rational component. The clearing factor has the same
absolute value under every embedding. This gives (4).

First retain only the term for a smallest gap. Equality is
impossible because one new radical cannot supply two distinct
nontrivial classes. Here m = 16 and √Nᵢ ≤ C Q. The gap in (4)
is at least c Q^(−63). The two omitted terms total at most
2P/D by the triangle inequality. For D above a sufficiently
large constant times Q^63 this leaves at least half the gap.

In the remaining case D ≤ C Q^63, the other two roots are at
most C Q^64 each. Now retain all terms. Equality is excluded
by D > 2P/u and section 2. The clearing factor is at most
C Q^(2+1+64+64). Using m = 64 gives the claimed exponent
64 · 131 + 63. In particular exponentially small energy error
on a distant excursion requires linearly many denominator bits
in the requested number of bits of energy accuracy, up to
constants depending on the start.
