# 148. Which algebraic directions can kill the growing row?

Here is a shorter proof of the transcendence used in
[notes 144](144-b-euler-phase-laws.md), [146](146-b-euler-full-table.md)
and [147](147-b-euler-planes.md). It also gives a precise limitation.
The four-dimensional variational system has two algebraic invariant
planes. On every nonconstant algebraic arc of common states through
the rotating solution, the algebraic vectors killed by the growing
row are **exactly the second plane**. The real kernel has one more
dimension. That last direction cannot be chosen algebraically along
the arc, even allowing complex coefficients.

I read [notes 65](65-b-euler-exit.md), [113](113-b-euler-phase.md),
[115](115-b-bounded-phase-count.md) and [145](145-b-euler-twist.md).
For context I read the introduction and equations (1)–(2) in
[A new perturbative solution to the motion around triangular Lagrangian
points in the elliptic restricted three-body problem](https://d-nb.info/1242840273/34).
They discuss splitting a related linear system. I did not read
Tschauner's original paper. Neither paper is needed below. I derived
the form below by solving for a preserved skew pairing.
[Chemlean](../b_euler_split.chem.py) checks the polynomial identities
after hand differentiation. [Exact tests](../../tests/test_b_euler_split.py)
check matrix products at sample arguments. The matrix reasoning,
continuation, twist and joins to the graph are by hand. This proof
uses sections 1–3 of note 145 but bypasses its interval calculation.

## 1. A second skew pairing

Let D = 60224/27675, m = 3D+1, B the quarter turn and
H = diag(1+2D,1−D). Use C,P for the common coordinates x,y of
note 146. In the angle variable of note 113 the shape equation
on columns (U,U′) has matrix

    A = [ 0           I ],       C′ = −P,       P′ = C.
        [ H/(1+C)   −2B ]

Let E = C²+P², constant under this differentiation. In addition to
the constant skew form J of note 145 put

    b = (1+C)(m+C),
    c = 3Dm/4 + DC − (C²−P²)/2,
    a = ((2−D)m + (3m+1−D)C + 2E)/2,
    p = b+c,     s = b−c,       q = p′/2,     r = −s′/2,

    L = [ p q ],      K = [  aB     L  ],       J = [ 2B    I ].
        [ r s ]           [ −Lᵀ    bB  ]           [ −I    0 ]

Then K′+AᵀK+KA = 0. Indeed the equations for p,s hold by definition
and b′ = q−r. The three remaining entries are precisely

    (1+C)a′ = q(1−D)−r(1+2D),
    (1+C)q′ = b(1+2D)+(1+C)(a−2p),
    (1+C)r′ = −b(1−D)+(1+C)(−a+2s).

These are the first three checks. Now let R = J⁻¹ K. It is carried
by conjugation under transport because both forms are preserved.
It has trace zero and

    R² = Δ I,        Δ = ab−ps+qr,
    16Δ = m²(9D²−8D) + 4D(D+3)E + 4E².                            (1)

For the matrix identity, the blocks of R are Lᵀ, −bB, aB−2BLᵀ
and L−2bI in row order. Multiply using tr L = 2b,
B Lᵀ B = L−2bI and the two by two characteristic equation of L.
The last scalar identity is the fourth check.

At C = P = 0 direct substitution gives

    R = m/2 (A² − (D−2) I/2).

Use the square root of Δ positive at zero. The eigenspaces V₊,V₋
of R for ±√Δ are two-dimensional, with projectors (I ± R/√Δ)/2.
At zero they are the real-rate and imaginary-rate planes respectively.
They are orthogonal to each other for J since R is self-adjoint
for that pairing. Thus J is nondegenerate on each and every loop
transport preserves both with determinant one on each.

These assertions extend to the complex phase variable ζ of note 146.
Indeed C and P along the phase are Laurent polynomials in ζ, with
E constant. Thus R is single valued there. For small initial C,P
the growing eigenrow of the physical return belongs to the dual of
V₊ extended by zero on V₋. This follows by the splitting, continuity
and the simple eigenvalue at zero.

## 2. The trace on the first plane

Use the notation O,U,D of note 145 for the three loops, writing
D₀ for its loop D here to distinguish it from the mass constant.
Work on V₊ or its dual. For generic small nonzero eccentricity D₀
has eigenvalues t,t⁻¹ with t of infinite multiplicative order by
section 2 of that note. In particular t ≠ ±1.

The meridians O,U are unipotent. So too are U⁻¹D₀ and OD₀ up
to conjugacy. Indeed the first is a meridian of the other moving
pole, by cutting the disk of D₀ along the stem of U. The second
encloses all finite poles, hence is inverse to a meridian of
infinity up to conjugacy. The order of multiplying the two factors
does not affect these statements.

In a basis diagonalizing D₀ let the first diagonal entries of U
and O be x,y. Their second entries are 2−x,2−y. From the two
traces just found,

    (2−x)t + x/t = 2,       yt + (2−y)/t = 2,
    x = 2t/(1+t),           y = 2/(1+t).

The product of the off-diagonal entries of each matrix is
−(t−1)²/(1+t)² by determinant one. Both products are nonzero.
Consequently for Z = diag(X,1/X),

    tr(O Z U Z⁻¹) = α + β X² + γ X^(−2),                         (2)
    α = 8t/(1+t)²,           αβγ ≠ 0.

The other two coefficients are products of opposite off-diagonal
entries. In particular the trace has **three** terms.

## 3. The precise kernel statement

Take an algebraic arc as in note 146 section 3, with C,P tending
to zero. Allow algebraic vectors with meromorphic entries after
a finite root change of the arc parameter. Let l₊ be the physical
growing row. Suppose l₊ kills such a vector v and its projection
v₊ to V₊ does not vanish identically. Then the line of l₊ in the
two-dimensional dual of V₊ is itself algebraic, since it is the
annihilator of v₊ there.

First let E be nonzero as a germ. Pass to the moving base point
and pole parameter of note 146 section 3. The parameter of the
arc is algebraic over the pole parameter since E is nonconstant.
Choose the base generically, with v₊ nonzero. In the continuation
of note 145 section 3 take q large enough that the algebraic line
and splitting also return after the parameter path. This is
possible by finite permutation. Avoid the isolated exceptional
points as there. After n repetitions the continued physical loop
therefore has the same eigenline in this dual plane at the base.

Its restricted matrix has entries Laurent polynomial in tⁿ and
polynomial in n. Indeed the words in O,U,D₀ and the puncture
meridians in note 145 section 3 all preserve the splitting at
the base. A connector to a different base just identifies the
corresponding planes. The unipotent powers are still polynomial
and only D₀ powers are needed in addition. Its determinant is one
and its trace is (2) at X = t^(±qn). The approach path can be
chosen as there since the additional algebraic singularities are
isolated. Even if labels of the two planes permute on the approach,
all the words are evaluated after returning to the original base.

Choose a constant basis starting with the common eigenline. The
lower left entry vanishes identically as a Laurent polynomial in
X = tⁿ and ordinary polynomial in N = n by the shift argument
of note 145 section 4. The determinant is identically one by
the same argument. Thus the diagonal entries are units in
ℂ[X,X⁻¹,N], necessarily ν Xʲ and ν⁻¹ X^(−j). Their sum cannot
be (2) with X replaced by X^(±q), which has three terms. This
contradiction proves the claim.

On a null line E = 0 use the three-puncture system of note 115
section 2, or its conjugate. The preserved pairing above applies
on this line too. The growing row line as a function of the line
coordinate is a transported line by that note. If algebraic it
would come back after some power of each unipotent generator.
Each generator would then fix its vector since it is unipotent.
Their group includes the loop at zero acting by exp(−2πλ) or
its inverse, which is impossible. This handles both lines.

We conclude that l₊ kills an algebraic vector exactly when
R v = −√Δ v. In particular on any arc where two algebraic test
vectors have independent projections to V₊ the corresponding
slope has no polynomial equation. Conversely, if those projections
are dependent and at least one is nonzero, their ratio under l₊
is algebraic as a projective pair. This includes an exact test of
the obstruction which a general four-dimensional irreducibility
argument would miss.

## 4. A consequence for curved families

One may replace the linear shape state u a + w b in note 147 by
a fixed rational map Φ(x,y,u,w) into four rotating coordinates,
regular at the origin with rational coefficients. Require

    Φ(x,y,0,0) = 0,     a = ∂ᵤ Φ(0),     b = ∂w Φ(0),

and the degree-four condition of note 147 on a,b. Use the same
formula there for the spin correction j at the actual shape.
The height and size conditions are on x,y,u,w as before.
Then the same eventual conclusions hold. In particular the
shape need not lie in one plane for the family.

Indeed after u = w Z the formal equation still divides by w
and has the same constant term l(a)(Z−σ). In the first-order
size estimate use Φ = u a + w b + O(τ)(|u|+|w|), since the map
vanishes on the common plane. Its rational denominators are units
and finite truncations have the same asymptotic errors. At zero
shape the two test vectors are now the u,w derivatives at
(x,y,0,0), pulled back by the algebraic change of note 147 section 2.
Their projections to V₊ are independent at zero. Otherwise the two
rows with exponents λ and −λ would have the same ratio there,
contrary to the four distinct conjugates. Independence persists
on every arc at small parameter. Section 3 gives exactly the
transcendence needed in note 146 sections 3–5. All the dimension
arguments use the four small input coordinates themselves and
apply without change. The test uses the physical rows of Φ and
the bit budget from the input parameters.

For example Φ = (xw,yw,u,w) has the velocity plane at zero but
spans all four shape coordinates as the parameters vary.
This argument requires a fixed map with the stated common plane
and derivative properties. It leaves unrestricted rational
perturbations and the global problem open.
