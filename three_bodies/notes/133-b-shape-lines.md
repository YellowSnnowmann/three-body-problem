# 133. The signed shape velocity and four-dimensional families

Here are two proposed tests for a **strict hit** near
equilateral rotation. They concern safety over the whole
future. We impose no condition at later crossings.

* The first test uses the sign of the change in the shape
  of the triangle. It applies to planar motions in two or
  three coordinates. It distinguishes two rational inputs
  left open by the earlier tests.
* The second excludes **every fixed rational linear subspace
  of dimension at most four** in the eight planar relative
  position and velocity coordinates, for the mass and
  frequency classes in section 4. For sufficiently high
  binding in the band below, every rational start on the
  subspace has a strict hit. The threshold depends on the
  subspace. There is no upper bound on input denominators.

In particular the second result covers any fixed rational
linear rule for choosing the four components of the relative
velocities from the four components of the relative positions.
It also covers any rational affine family of dimension at
most three by taking its linear span. For example one may
take masses 1,2,3 and G = d = 1.

I read [notes 80](80-b-triangle-spin.md),
[83](83-b-velocity-uniqueness.md), [86](86-b-planar-rate.md),
[117](117-b-equilateral-height.md), [118](118-b-rate-planes.md)
and [119](119-b-shape-products.md). No external source
is used. The dynamical estimates, geometry, field argument
and links to the classifier are by hand. [Chemlean](../b_shape_lines.chem.py)
checks two scalar identities. [Python](../b_shape_lines.py)
implements the signed comparison for [the classifier](../b_high_binding.py).
The [algebra tests](../../tests/test_b_shape_lines.py)
and [examples](../../tests/test_b_signed_shape_case.py)
check the formulas and decisions on the specified inputs.
They do not prove the dynamical implication.

## 1. The shape coordinates

Take positive rational masses m₀,m₁,m₂, gravity G and floor d,
and assume as in note 80

    M = Σ mᵢ,    P = Σ_(i<j) mᵢ mⱼ,    min_(i<j) mᵢ mⱼ/P ≥ 1/10,
    P/M² ≥ 1/5,       0 < δ = 1+2 E d/(GP) ≤ 10⁻⁴⁰.

Use centre energy E. Write

    Ω = √(GM/d³),      ρ = √(27P/(4M²)),      α = √(2ρ−1)/2.

For planar motion orient the axes for positive spin.
Zero spin and collinear initial positions already exclude
survival by note 80. Let Q,Q′ be scaled centre positions
and velocities in units d and dΩ. Use complex coordinates,
J multiplication by i and the orientation of the triangle
to choose ζ = (1+iσ√3)/2, σ = ±1, so the equilateral
reference ξ has differences 1,ζ in order from body zero.
Write

    L(W) = W₂−W₀ − ζ(W₁−W₀).

Let L* replace ζ by its conjugate. In the complex line
orthogonal to ξ in the mass metric, L is a similarity.
Indeed it is complex linear with no kernel on that line.
It takes the shape operator of note 80 to the real matrix

    B = 1/(4M) [ m₀+m₁+4m₂      σ√3(m₀−m₁) ]
                [ σ√3(m₀−m₁)      3(m₀+m₁) ].

For a verification, the full operator B₀ of note 80 has
body i entry Σ_(j≠i) (mⱼ/M) Δξᵢⱼ (Δξᵢⱼ·ΔWᵢⱼ). It sends
the kernel of L into itself, including translations.
Thus one can evaluate L B₀ on (0,0,w). With u = ζ·w,
v = (ζ−1)·w using real dot products, the result is

    [m₀ ζ u + m₁(ζ−1)v + m₂(u−v)]/M.

This gives the displayed matrix. Put H = 3B+ρ Id.

## 2. The signed comparison

Remove the argument of the first side by putting
b = (Q₁−Q₀)/|Q₁−Q₀|. In these axes define

    x = b̄ L(Q),               y = b̄ L(Q′−iQ).

A necessary condition for all future separations to be
at least d is

    |H x + 2(α Id−J)y| ≤ 10¹⁸ δ |x|.                              (1)

To see this use the decomposition in note 83,

    Q  = exp(iφ)(r ξ + a),
    Q′ = exp(iφ)((u+i v)ξ + c + Ja).

The proof of note 86 section 2 gives |a| ≤ 1000δ,
|r−1| ≤ 10δ, |c| ≤ 5 |a| and

    |c−T a| ≤ 10¹⁶ δ |a|,
    2(α Id−J) T = −(3Bₛ+ρ Id)

in the mass norm on the shape line, with Bₛ the shape
operator. This estimate uses the motion within its own
oriented plane. The argument does not need a rational
choice of its axes. In axes with angle φ the claimed
left side is therefore at most 4·10¹⁶ δ |L(a)| by
the similarity. To change to b, the argument changes
by a rotation U with ‖U−Id‖ ≤ 10⁴δ. Indeed in the φ
frame the first side differs from the positive real r
by at most √10 |a|. Normalize and use r ≥ 1−10δ.
Only H needs a commutator correction since J commutes
with U. Its cost is at most 2‖H‖ ‖U−Id‖ |L(a)| and
‖H‖ ≤ 4.5. This proves (1), also when x vanishes.

The classifier tests each component against
10¹⁸ δ (|Re x|+|Im x|). It chooses the spin normal and
uses dot and triple products with the first side to
give both x and y a common positive scale, d times
the physical first side length. The orientation sign is
that of the spin dotted with the cross product of the
two sides. All terms apart from α are sums of rational
multiples of square roots of positive rationals. For
a comparison of the form U + α V with opposite signs
of U,V, take the sign of U times that of U²−α² V².
This keeps equality exact. It uses no closeness tolerance
beyond the proved comparison.

## 3. A direction that changes the answer of the test

Set all masses to one, G = 1/3, d = 1. Write
sⱼ = floor(10¹⁸⁰√j)/10¹⁸⁰. Identify the plane with ℂ.
Take

    r = 1+10⁻⁴⁸,      e = 10⁻⁵⁶,     k = 10⁻⁴⁸/2,
    q₀ = 0,    q₁ = r,    q₂ = r(1+i s₃)/2 + e.

Give all bodies velocity (i+k)qⱼ and add to body two
the increment

    e (−s₂/2 ± i).

The two earlier rate tests accept both choices. The new
comparison proves a future strict hit for the plus sign.
The minus sign remains unresolved. This is consistent
with the equal-mass matrix B = Id/2, for which T on the
shape line is −α Id−J. A negative real component in the
increment alone does not enforce the required rotation.
The tests also replace q₂ by its conjugate before setting
the velocities and recover the same two verdicts.

## 4. A restriction with no denominator limit

Work now in two fixed coordinates with rational data.
Take any fixed rational linear subspace V of dimension
at most four in the relative coordinates

    q₁−q₀, q₂−q₀, v₁−v₀, v₂−v₀.

Suppose Ω and Ω/√3 are irrational, and put K = ℚ(√3,Ω).
Assume

    α ∉ K(ρ).                                                     (2)

This includes every irrational ρ. In that case the
embedding negating ρ extends with real image over the
other square roots, and takes α² to a negative number.
For rational ρ the field condition can be tested by
square classes. The conclusion is that there is an
effectively obtainable δ₀ > 0 such that every rational
start in V satisfying section 1 with δ < δ₀ has a
strict hit. With dimension at most three, condition
(2) can be dropped.

Use the four complex forms of note 119,

    A = L(Q′−iQ),     B₁ = L(Q′+iQ),
    C = L*(Q′−iQ),    F = L*(Q′+iQ).

They form an invertible real linear change of variables
over K. Treat each complex number as two real entries.
Reflect V if necessary for positive spin and consider
the two possible choices of σ separately. For survival,
by note 117 and the bounds in section 2,

    |A| ≤ 500δ,     |B₁| ≤ 1500δ,     |C| ≤ 500δ,
    |F−exp(iφ) f₀| ≤ 10⁵δ,         f₀ = 2i L*(ξ) = ±2√3.

For the last inequality expand F in the moving frame
and use |u|,|v−1| ≤ 500δ and ‖L*‖ ≤ √20. In particular
|F| ≥ 3. Both A,B₁ are nonzero. Indeed the initial
triangle cannot be equilateral in two rational coordinates
and the maps T,T+2J have least singular value above .2
by note 117.

The image W of V in these coordinates must intersect
the F coordinate plane nontrivially for arbitrarily small
δ. Otherwise on W the projection to A,B₁,C has least
singular value s > 0, giving 3s ≤ 2000δ. This is a
computable threshold, with the zero space trivial.

If there is such an intersection take a nonzero vector
in it over K by linear elimination. The two independent
sign changes of √3 and Ω act on the four forms. The
first exchanges A,C and B₁,F. The second exchanges
A,B₁ and C,F with minus signs. Since V is rational,
applying field automorphisms to the inverse image of
the vector yields vectors in V supported, after the
same coordinate change, on each of the other three
planes. Thus the dimension is at least four. In dimension
four, W is the direct sum of four **real lines**, one
in each coordinate plane, each defined over K.

## 5. The four lines cannot support the decay

Write

    N(α) = Id − 4 J H⁻¹(α Id−J).

We claim that for survivors

    |F̄ B₁ − N(α)(F̄ A)| ≤ 10¹⁹ δ |F̄ A|.                          (3)

In the φ frame, A is L(c) and B₁ is L(c)+2J L(a).
Solve the rate equation in section 2 for L(a). This
gives the claimed comparison with error at most
10¹⁸ δ |L(c)| before multiplying by |F|. Here ‖H⁻¹‖ ≤ 1
by ρ > 1 and |c| ≥ .2 |a| by the bound on T and the
error in section 2 (the least singular value exceeds
.2 with room since the determinant exceeds one and
the norm is at most 2.25). The change of axes from
φ to F up to a real sign costs at most 10⁵δ in rotation
norm by section 4. The commutator with N has norm at
most 2·10⁵δ ‖N‖ with ‖N‖ ≤ 9. This proves (3).

Take nonzero K-vectors f,a₀,b₀ on the F,A,B₁ lines.
Put z = f̄ a₀, w = f̄ b₀. By (3) the number

    g = |det(w,N(α)z)| / (|w| |z|)

must be at most 10¹⁹ δ. But g is strictly positive.
Otherwise apply the automorphism over K(ρ) changing
α to −α by (2). This would make both N(α)z and
N(−α)z collinear with w. In oriented orthonormal
principal axes of H with eigenvalues x,y, the
determinant of the two vectors is

    8α [(y−4)z₁² + (x−4)z₂²] / (xy).

Both eigenvalues are below four. Indeed their sum is
3+2ρ ≤ 6 and, using det B = ρ²/9,

    (4−x)(4−y) = 4−5ρ+2ρ² = 2(ρ−5/4)² + 7/8.

Thus the determinant is negative. This contradiction
proves the strict lower bound g/10¹⁹ on δ. All line
and matrix calculations are real algebraic. Taking
a smaller positive rational bound and the minimum
over the finitely many signs gives the stated threshold.

For a fixed V the argument needs no bound on how
well a rational start approximates equilateral shape.
The uniformity is only over that one V. It does not
exclude sequences in changing subspaces or cover the
general masses, energies and orientations of Leaf B.
