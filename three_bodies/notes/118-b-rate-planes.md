# 118. A nonzero rational test using just two directions

Here is a proposed improvement to [note 86](86-b-planar-rate.md).
Use its mass and binding range. Take a planar motion with
rational input in **two or three coordinates** and unequal
initial sides, meaning the three lengths are not all equal.
The plane in three coordinates can have an irrational unit
normal. Let g be the triple of squared gaps with weighted
mean removed, and k the triple of pair displacement-velocity
dot products with its weighted mean removed. Use physical
units. Then g is nonzero. If no pair ever goes below d,
k is nonzero and the following holds.

There is an explicitly computable rational number F with

    0 < |F| ≤ 10²⁴ δ.                                             (1)

Its value uses only the masses, the direction of g and
the direction of k. One may rescale the two triples
**separately** by any nonzero factors without changing F.
It does not use the spin frequency. In particular a square
frequency three times a rational square, left exceptional
in note 86 section 5, poses no problem here.

I read the shape and gap estimates of [note 85](85-b-shape-variance.md),
note 86 and [note 117](117-b-equilateral-height.md).
No external source is used. The geometry, integer divisibility,
field arguments and dynamical joins are by hand.
[The classifier](../b_high_binding.py) uses exact arithmetic
for (1). [The examples](../../tests/test_b_rate_planes.py)
test the algebra on mean-zero triples. [Chemlean](../b_rate_planes.chem.py)
checks scalar identities for determinants and masses.

## 1. A restriction on the mass field

Use M = Σ mᵢ, P = Σ_{i<j} mᵢmⱼ and the numbers of note 86,

    ρ² = 27 P/(4 M²),       α² = (2ρ−1)/4,       ρ,α > 0.

Then

    α ∉ ℚ(ρ,√3).                                                  (2)

For irrational ρ the embedding negating ρ extends with
real image on this field, since the other generator is
a real square root of 3. It negates the sign of α², so
(2) follows. For rational ρ, if α belonged to ℚ(√3),
it would be rational or √3 times a rational since its
square is rational. Thus 2ρ = 1+4c a² with a rational
and c equal to 1 or 3.

This is impossible. For a nonzero rational write v₃ for
the exponent of 3 in its factorization. In either case
v₃(1+4c a²) ≤ 0. Indeed when v₃(4c a²) = 0 we must have
c = 1 and a a unit at 3. The sum then has residue 2.
Consequently 9−(2ρ)² has even valuation and, after dividing
out that power of 3, residue −1 modulo 3. But

    9−(2ρ)² = (3/M)² ((m₁−(m₂+m₃)/2)² + 3((m₂−m₃)/2)²).

In a nonzero sum of the form x²+3y² with rational x,y,
the two nonzero summands have valuations of opposite
parity. The leading residue after removing the power of
3 is always 1, including when one summand vanishes.
This contradiction proves (2).

## 2. The angle residual

Write [ , ] for the rational metric on the mean-zero
plane of note 86 and | | for its norm. Let B be the
operator of note 86 section 1 and J one of the two quarter
turns. Put A = 3B+ρ Id, w = A g, and compute

    f = (α² [w,w] [k,k] − (1+α²) [w,k]²) / ([g,g] [k,k]).

For rational ρ take F = f. Otherwise replace ρ by −ρ
throughout this formula, including in α², to obtain f′,
and take F = f f′. The result is rational and invariant
under both rescalings. For the algorithm one can reduce
all products using ρ² and keep the constant and linear
terms, taking the field norm only in the irrational case.

Here is why f cannot vanish. All entries of A and J
are in ℚ(ρ,√3) by note 86 section 1. In the metric the
numerator equals

    α² [w,Jk]² − [w,k]².

Vanishing would give either α in that field, impossible
by (2), or both inner products zero. The latter forces
w = 0, impossible by positivity of A. Thus F is nonzero
also in the field norm case.

To bound f we may use the scaled g,κ of note 86, since
κ is a nonzero real multiple of k. Nonvanishing of k
follows from (1) of note 85 since the variance is positive
and the tilt is zero. With the sign of J from note 86,

    |w + 4(α Id−J)κ| ≤ 10²⁰ δ |κ|.

We have |w| ≤ 4.5 |g| since B is positive self-adjoint
with trace one, and |κ| ≤ 2 |g| by this inequality and
| (α Id−J)κ | ≥ |κ|. Taking the inner product with
κ + α Jκ gives

    |[w,κ] + α [w,Jκ]| ≤ 2·10²⁰ δ |κ|².

The other factor is bounded by 2 |w| |κ|. Hence
|f| ≤ 4·10²¹ δ. In the conjugate formula |α²| ≤ 1
after conjugation, and the conjugate operator A has norm
at most 4.5 as well. Therefore |f′| ≤ 100, proving (1).

For a check take equal masses, g = (1,−1,0), k = (1,1,−2).
The old rational-ρ formula on physical triples gives
3 Ω²−16 for squared angular frequency Ω². At Ω² = 16/3
it vanishes. Here F = 9/2. This checks the difference
between the tests at the algebraic level. We do not assert
these triples come from a surviving orbit.

## 3. A restriction on whole rational families

Suppose the rational mass data satisfy

    ρ irrational,        ρ/√3 irrational.                          (3)

For example masses 1,2,3 give ρ² = 33/16. In the space
of four free entries of (g,κ), **every** fixed rational
two-dimensional linear subspace V misses the two kernels

    A g + 4(α Id−J)κ = 0

away from zero. In particular there is a positive lower
bound on δ for survivors with (g,κ) in V. The bound can
depend on V. The subspace condition uses the normalized
κ, so the relative scaling matters in this assertion.

Write the two columns of a rational basis of V as (gᵢ,kᵢ),
and G,K for the two by two matrices with respective columns
gᵢ and kᵢ. Each triple here is represented by its first
two entries. If V meets a kernel nontrivially the following
determinant vanishes,

    det(A G + 4(α Id−J)K).

On expanding the two columns the pure terms are

    (2ρ+3)(ρ det G + 4 det K).

Indeed tr B = 1, det B = ρ²/9, and det(α Id−J) = 1+α².
The mixed terms are α times a quantity in ℚ(ρ) and √3
times another in ℚ(ρ), by the metric determinant of note
86. By (2) the α coefficient must vanish. By (3) the
√3 coefficient and pure terms must vanish separately.
Since ρ is irrational, det G = det K = 0.

The two projections of V then both have rank one since
V has dimension two. It is the product of two rational
lines. A kernel vector would give a real proportionality
between A g and (α Id−J) k for nonzero rational generators
g,k of those lines. This is precisely the vanishing
excluded in section 2. The contradiction proves the
assertion. To obtain a lower bound use the positive least
singular value on V for each sign and the error estimate
of section 2. These constants can be bounded using real
algebraic arithmetic for given V.

The argument does not give a common positive bound over
all rational planes. Directions with large and increasing
denominators can still approach the required slope.

## 4. An application to rational affine lines

Fix the masses in this range, G,d and **any** rational
affine line of planar positions and velocities written
in two coordinates. For this line there is an effectively
obtainable δ₀ > 0 such that every rational start on it
with 0 < δ < δ₀ has a strict hit. No condition (3) or
bound on the input denominators is needed here.

Suppose instead that there are survivors with δ tending
to zero. Every squared gap must tend to d² by note 80.
If all position differences are constant this is impossible
by irrationality of the area ratio for an equilateral
triangle. Otherwise at least one squared gap is quadratic
in the line parameter with strictly positive leading
coefficient. The parameters must be bounded. Pass to a
subsequence tending to a root τ of the equation for that
gap to equal d². This root has degree at most two over
the rationals. At the limit the triangle is equilateral.
The determinant of its two sides divided by d² gives
±√3/2, so ℚ(τ) = ℚ(√3).

The physical triples g,k are rational polynomials in the
parameter. They cannot be identically zero by the necessary
conditions. Divide each by its own leading power of the
parameter difference from τ. This gives limiting nonzero
triples with entries in ℚ(√3). The proof of nonvanishing
of f in section 2 works unchanged over this larger input
field, by (2). But the dynamical upper bound for |f|
there tends to zero, a contradiction by continuity.

To obtain a threshold one may test δ₀ = 10^(−n) starting
at n = 40 by real algebraic elimination as in note 109.
Ask whether there is any real parameter with 0 < δ < δ₀,
all squared gaps in [d²,d²(1+50δ)], both triples nonzero
and |f| ≤ 4·10²¹ δ. Use positive roots for all lengths.
The same limiting argument, which used only these inequalities
and the rational line coefficients, excludes arbitrarily
small δ even for this real test. Thus the search terminates.
The threshold depends on the line. The result does not
provide a single threshold covering all rational starts.
