# 176. The growing part in terms of three pair triples

In the original units and band of [note 80](80-b-triangle-spin.md),
centre three triples by subtracting their weighted means,

    g     squared distances,
    k     pair displacements dotted with relative velocities,
    z     squared relative speeds.

These use the entire velocity, including the normal part.
With the oriented gap operators of note 170 form

    p = B k − J B g,       v = B (z + (Id + 1.5 B) g),
    H = v + U p,           s = max(|g|,|k|,|z|).

Here U = −2J−T as in note 169, with the metric of note 86.
A necessary condition for survival is

    |H| ≤ 10²⁵ δ s.                                             (1)

When H = 0 the linearized Gram state has no growing
component. In the generic field case of note 169, a
rational launch with H = 0 has **no decaying component
either**. This supplies an alternative to normal-velocity
coordinates and identifies the centre space used in
[note 175](175-b-gram-clearance.md).

I read [notes 83](83-b-velocity-uniqueness.md),
[86](86-b-planar-rate.md), [159](159-b-triangle-margin.md),
[169](169-b-mixed-tilt.md), [170](170-b-rational-tilt.md),
[173](173-b-gram-graph.md) and 175. The dynamics,
linear algebra and arithmetic consequences are by hand.
[The tests](../../tests/test_b_gram_rates.py) check every
column on three mass triples as a sign and coefficient
check. No external sources are used.

## 1. Projecting the linear field

Apply the Gram construction of note 173 at f = 1. Let
Π x = (g,k,z), a linear map because the circular reference
has constant squared lengths, constant squared speeds and
zero rates. Under the linear equation x′ = A x,

    g′ = 2 k,
    k′ = z − g + 1.5 B g,
    z′ = −2 k − 3 J B g.                                        (2)

Indeed at unit inverse cubes the accelerations are the
negatives of the position vectors. This gives all the
terms except those with B. The change of acceleration
from varying inverse cubes, on the reference triangle ξ,
is 1.5 times the adjoint of the map taking a configuration
to its pair dot products with ξ, applied to the squared
length changes. This follows from the pair formula for
the mass metric, or directly from D in note 173.
Constant length changes contribute only a common dilation
in this acceleration and drop out after centering.
On mean-zero input the adjoint lies in shape as in note
86. Taking pair dot products with ξ gives B, and with
Jξ gives −J B by skew symmetry and transport of J.
This derivation applies to the entire linear Gram field,
since the terms with varying inverse cubes use only the
reference Gram entries.

Put d = B g. Then (2) reads

    d′ = 2J d + 2p,     p′ = v − 2J p,     v′ = 3B p.             (3)

The last two equations have exactly the shape matrix
of note 83. Thus H′ = U H and p′ = T p + H.
The map Π is onto by choosing arbitrary symmetric
position and speed blocks and the symmetric part of
the cross block. On its kernel all inverse cube changes
are common. In particular the dimension of this kernel
is four. In the ordering of the packed Gram matrix its
two diagonal blocks are multiples of the equilateral
position Gram matrix R with diagonal one and off-diagonal
1/2. The cross block is a multiple of R plus a skew
matrix. Writing a,b,c for the coefficients of R in
the position, cross and speed blocks, (2) before centering
gives on that kernel

    a′ = 2 b,     b′ = c + a/2,     c′ = −2 b.

The skew part is constant. Thus there are no growing or
decaying modes on the kernel. It follows from (3) that H
detects precisely the growing part, and p = v = 0 detects
the centre space. In the latter case

    k = J X g,          z = −(Id+1.5 B) g,                       (4)

since B⁻¹ J B = J B²/det B = J X on the gap plane.

## 2. An error proportional to the pair differences

For x′ = A x + N(x) use the maximum entry norm on x.
We claim the errors in the last two equations of (2)
are bounded by 10¹⁸ δ s. Indeed |x| ≤ 10⁶ δ by note
173. The projection costs at most 24, using at most
four entries in a pair product, centering and the metric
bound of note 169. There is an x₀ in its kernel with

    |x−x₀| ≤ 6s,        |x₀| ≤ 145 |x|.

For each triple subtract the symmetric two by two block
whose diagonal is the first two entries and whose
off-diagonal is half their sum minus half the third.
Each entry of a triple is bounded by √10 times its
metric norm. These subtractions give the claimed bounds.

The full field preserves the kernel since common
distances give D a scalar multiple of the identity
in note 173. Thus Π N(x₀) = 0. On |y| ≤ 10⁻³ the derivative
of N has norm at most 10⁵ |y|. For example each length
square has derivative norm at most four. The inverse
cube as a function of that square has first and second
derivatives bounded by two and five on [.996,1.004].
The resulting first and second derivatives of L have
row sum bounds 24 and 240. Apply the product rule to
both terms of the Gram field and subtract its linear
part. The segment from x₀ to x therefore gives the
claimed bound since 24 · 10⁵ · 145 · 10⁶ · 6 < 10¹⁸.

Use weight exp(−t/4) for time suprema and let W be
the maximum of the weighted norms of d,p,H. Since
‖B⁻¹‖ ≤ 7 and ‖U‖ ≤ 4.25, the weighted norm of s is
at most 100 W by substitution. Thus the error terms in
the p,H equations have weighted norms at most 10²¹ δ W.
With brackets denoting weighted norms, integration
forwards on d,p and backwards on H gives

    [d] ≤ s(0) + 8 [p],
    [p] ≤ 4 s(0) + 4 ([H]+10²¹ δ W),
    [H] ≤ 8 · 10²¹ δ W.

Use the exponential bounds of note 159 and orthogonality
of exp(2Jt). Boundedness under survival justifies the
backward integral. Thus W ≤ 40 s(0) and (1) follows.

## 3. Rational directions

Assume α is outside ℚ(ρ,√3,√q), q = 1/(G M d_floor),
as in note 169 section 4. This includes all masses
with irrational ρ. For rational data the entries of
p and v are in that field, and

    (1.5+ρ) U = α (3 B+ρ Id) + J (3 B−(3+ρ) Id).

Thus H = 0 implies p = 0 by positive definiteness,
and then v = 0. If q/3 is not a rational square,
(4) implies g = k = z = 0 since J X is √3 times an
invertible rational matrix and k has entries in √q ℚ.

For physical data in at most three dimensions this last
case is homographic. The position Gram block is a positive
multiple of R and the cross block gives a common dilation
and rotation for the in-plane velocities. Their own Gram
block is a multiple of R. The remaining normal velocity
block is therefore also a multiple of R and has rank at
most one. Since R is invertible it vanishes. Equilateral
Kepler motion follows by uniqueness.

For nonhomographic survivors with H nonzero, normalize
all triples by the largest absolute entry of g and z
together. This number is positive. Indeed U is invertible
with ‖U⁻¹‖ ≤ 4 by integrating its backward exponential,
so (1) bounds |k| by a constant times max(|g|,|z|)
after absorbing the error. The same argument bounds
all normalized entries uniformly. As in note 169
section 5, any common denominator D of the normalized
entries of g,z and the **squares** of the normalized
entries of k must satisfy

    D ≥ c δ^(−1/16)

at fixed masses. Normalize H by the same factor and
take the integer norm of a nonzero component after
clearing the fixed coefficients and multiplying by D.
The degree is at most 16 and the other conjugates are
bounded since all normalized input squares are rational.
This restriction leaves arbitrarily high denominators
open. It does not make the linear equations sufficient
for survival.
