# 34. A compact region with a polynomial boundary cannot work

Take any three positive masses in two or three dimensions.
Use the centre coordinates of [note 33](33-b-algebraic-boundaries.md).
Call a set safe if its closure is compact and contains no collision.
Call it forward invariant if each motion from it stays in it
throughout its forward existence. Safety then gives existence
for all positive times.

**Proposed theorem.** A safe forward invariant set J whose
boundary lies in the zero set of a nonzero polynomial in X,V
has empty interior. This includes any finite Boolean combination
of polynomial sign tests, with arbitrary degrees and real
coefficients. Indeed after dropping identically zero tests, the
product of the tested polynomials works. Away from its zeros
all signs are locally constant.

There is also a version **on a fixed nonzero angular momentum
level** in section 4. This is important when one imposes the
angular momentum of an exact start as an equality.

This is a hand proof for review. I use the proposed classification
of tangent patches in note 33. The flow, volume, geometry of
energy levels and extension from a fixed spin are joined by
reading. [b_free_flight](../b_free_flight.totum.py) checks the
linear cost comparison and the second derivative on a circle.
No external paper is used here.

## 1. The edge is made of trajectories

Suppose J has interior. Work in the open collision-free phase
space. Put C equal to the closure of the interior of J.
It is compact, nonempty and the closure of its own interior.
Its boundary lies in the boundary of J. In fact a point of
the former lies in the closure of J and cannot be inside J.

For t ≥ 0 the flow Φ_t carries the interior of J into itself,
since it is locally a diffeomorphism. It carries C into C by
continuity, first for short times, then for all times by
continuation on a compact subset of the smooth domain.
Its Jacobian determinant is 1. The derivative of this determinant
is the determinant times the divergence, which vanishes since
the position rate depends only on velocity and the velocity
rate only on position.

Thus Φ_t(C) is a compact subset of C of the same volume.
If a point were missed, an open neighbourhood disjoint from
the image would meet the interior of C, losing positive volume.
Hence Φ_t(C) = C. The flow and its local inverse preserve the
interior, so they also preserve the boundary. In particular
the field is tangent wherever the boundary is smooth.

## 2. One polynomial covers the entire boundary

Let h be the polynomial in the hypothesis, with repeated
factors removed. A constant h is impossible since C has
boundary. Smooth hypersurface patches are dense in the boundary
of C for the following elementary reason.

In any small ball about a boundary point choose an interior
point and an exterior point, both with h nonzero. Join them by
a segment. We can perturb the endpoints inside their open sets
so that h has only simple zeros along the segment. First choose
a direction where the highest homogeneous part of h is nonzero.
In coordinates along and transverse to this direction, h has
constant nonzero leading coefficient in the line coordinate.
The leading homogeneous part of h is the product of the
leading forms of the factors, so each factor depends on that
coordinate. Thus h is
square-free over the field of rational functions of the transverse
coordinates, by primitivity and factorization. It is coprime
to its line derivative there. Clear denominators in a Bézout
identity. Moving the segment slightly in parallel avoids the
zeros of the resulting nonzero transverse polynomial.

Some point of the segment belongs to the boundary. There the
gradient of h is nonzero. In a small coordinate box about this
point, h = 0 is a graph with two connected open sides. Each
side is entirely inside or entirely outside C. Both kinds of
point occur off the graph in this box, because C is the closure
of its interior and the exterior is open. So the graph itself
is a boundary patch.

By section 6 of note 33 there is a single nonzero polynomial
H in energy E and angular momentum L vanishing on these patches.
By continuity it vanishes on the whole boundary of C.

Choose a point in the interior of C with X of rank two and
H(E,L) nonzero. To see that this is possible, rank two holds
on a dense open set. For each such X the linear map V ↦ L
is onto. In space the two perpendicular planes to the two
columns span space. In the plane one nonzero column suffices.
The kernel has dimension three in either case. Off the proper
subspace of minimum norm velocities at each L, varying V along
the kernel varies the kinetic energy to first order. So on
a smaller open set (E,L) has open image.

Every continuous path from the chosen point at constant E,L
in the collision-free space must remain in C, since it cannot
touch the boundary. It remains to see where such paths can go.

## 3. A path to arbitrarily small separation

These paths are through **states**. They need not solve the
equations of motion. Keep I = |X|² fixed and write U for the
positive potential sum Σ c_l/|X a_l| of note 33.

For a rank two X and a prescribed L, the minimum kinetic energy
T₀ is attained at the rigid rotation V₀. In the plane the angular
speed is L/I and T₀ = L²/(2I). In space put

    A = I Id − X Xᵀ,    ω = A⁻¹ L,    (V₀)_j = ω × X_j,
    T₀ = L·A⁻¹L / 2.

Indeed A is positive definite since the columns are independent,
and Σ X_j × (ω × X_j) = Aω. A rotation is orthogonal to the
kernel of the angular momentum map, by the scalar triple product.
This proves minimality, and the same calculation with signed area
works in the plane.

The allowed velocities at E,L form a sphere about V₀ in the
three-dimensional kernel, possibly a single point. It is path
connected. First move on this sphere to

    V = V₀ + √(2(E + U − T₀)/I) X.                                (1)

The radial direction X is in the kernel. Formula (1) gives
a continuous choice for subsequent moves while E + U ≥ T₀.

In space, rotate X so its plane becomes perpendicular to L, if
L is nonzero. Do this so T₀ never increases. Here are details.
In the original frame of X, write L/|L| as n cos θ + u sin θ
with n a unit normal of the nearer sign, u a unit vector in
the plane and 0 ≤ θ ≤ π/2. For the rotated shape R X, use
rotations R starting at the identity for which RᵀL/|L| follows
this arc with θ decreasing to zero. The cost divided by |L|²/2
is

    cos² θ / I + sin² θ (u·A⁻¹u).

The normal is an eigenvector with largest eigenvalue I. Hence
u·A⁻¹u ≥ 1/I, and U is unchanged. This gives the required move.

Now stay in this plane. In both dimensions T₀ = |L|²/(2I)
throughout. Even at a collinear shape we may use the same
rigid rotation with angular speed L/I in the plane, or vector
L/I in space. It still has angular momentum L and the stated
cost, including when L = 0.

Vary the positive definite Gram matrix G = XᵀX with trace I.
On a straight line through G in the trace plane the function

    U(G) = Σ c_l (a_lᵀ G a_l)^(−1/2)

is convex. Choose any nonzero trace-free symmetric direction
and take the sign with nonnegative initial derivative. Along
that ray U never decreases until the first singular matrix.
This endpoint exists since the positive semidefinite slice
of trace I is bounded, and it has rank one. Lift the path
by X(G) = B √G, where B is the original isometry from the
polar decomposition at the beginning of this move. The positive
square root is continuous up to the endpoint, as is also seen
from (G + √det(G) Id)/√(I + 2√det(G)). Use (1) along the path.

If a distance vanishes at the endpoint we have states with that
distance arbitrarily small. Otherwise write the collinear shape
as X = e yᵀ with e a fixed unit vector and |y|² = I. Move y on
its circle, taking the sign of angle giving nonnegative initial
derivative of U. Continue up to the first zero of some y·a_l.
Such a zero occurs within a half circle. Until then each
g = |y·a_l| satisfies g'' = −g in angle and

    (1/g)'' = 1/g + 2(g')²/g³ > 0.

Again U never decreases. Formula (1) is valid all the way up
to but excluding collision. Both cases give states in C with
a separation arbitrarily close to zero, impossible by safety.
This proves the theorem.

## 4. An equality fixing angular momentum

Let L₀ ≠ 0. Suppose that on the level L = L₀ a safe forward
invariant J₀ has nonempty relative interior and is given there
by a finite Boolean combination of polynomial signs. Thicken
it by scaling and rotations. For ℓ in a small open ball about
L₀ put s = |ℓ|/|L₀|. In the plane take R = Id. In space choose
a rotation R carrying L₀/|L₀| to ℓ/|ℓ| continuously in ℓ.
For unit vectors u,v in that order one can take

    K = v uᵀ − u vᵀ,    R = Id + K + K²/(1 + u·v).

This is the rotation in their span fixing its orthogonal
complement, as is checked on u and v, and is the identity
when u = v. Take the ball small enough that the denominator
stays positive on its closure, which also avoids zero.

The map

    (ℓ, X, V) ↦ (s² R X, R V / s)

is a homeomorphism of the ball times the original level onto
the states with angular momentum in the ball. Read ℓ off the
image and undo the transformation. The transformation carries
solutions to solutions with time scaled by s³, by the inverse
square law. The image of the product with J₀ is forward invariant,
has interior and has compact collision-free closure, by the bounds
on s and the same formula on the closed ball.

It also has a finite description by polynomial signs. Substitute
the explicit inverse in the tests defining J₀. Clear positive
denominators. In space reduce powers of |ℓ| using |ℓ|² = ℓ·ℓ.
To determine the sign of a + b|ℓ|, test the signs of a,b and
when they oppose compare a² with b²(ℓ·ℓ). In the plane s = ℓ/L₀.
This contradicts the theorem. The same argument with scaling
alone works on a fixed nonzero energy level if angular momentum
is free, since energy scales by 1/s² and its sign tests use only
positive square roots of polynomials. One may remove successive
square roots in those tests by the same sign comparison.

The extension does not free **both** a fixed E and a fixed L.
The product E|L|² is unchanged by these transformations.
Neither argument rules out a set of turns that is invariant
only under the return map. Flowing between turns can produce
a boundary outside the polynomial class.
