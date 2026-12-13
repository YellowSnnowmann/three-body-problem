# 112. Only finitely many polynomial trap boundaries on a regular level

Fix the masses and a regular level N of negative centre energy
and angular momentum, nonzero in space. Work in the plane or
space after removing translations. Consider forward invariant
sets J described on N by finitely many polynomial sign tests
with arbitrary real coefficients. Require their closures compact
and free of collisions. Neither the degree, number of tests,
diameter nor minimum gap is fixed in advance.

Here is a proposed consequence of [note 111](111-b-level-drift.md).
There are only finitely many possibilities for

    closure in N of the interior in N of J.

In particular one finite diameter and one strictly positive
gap bound work for the interiors of **all** such traps on N.
For initial states satisfying the orbit identity conclusion of
[note 46](46-b-orbit-closure.md), this also applies to any J
containing the state, as a bound on its orbit. For algebraic
level data there is a search converging to the largest member.
We lack a stopping rule for a negative answer.

I read the volume and boundary arguments of
[notes 34](34-b-no-polynomial-region.md) and
[36](36-b-any-degree.md), notes 46, [93](93-b-state-errors.md)
and 111. The proof uses the proposed fixed-level result of
note 111 and the published finiteness theorem specified in
section 2. The algebraic geometry and dynamical joins are by hand.
[Chemlean](../b_level_divisors.chem.py) checks four scalar
identities only.

## 1. Rational position coordinates

Work over the complex numbers for the algebra. Use two relative
position vectors of lengths r and r t and directions e and f.
Write c = e·f and let the third distance be r(1+z t). Then

    (1+z t)² = 1+t²−2ct,        t = 2(z+c)/(1−z²).

For real noncollinear states t is positive and |z| < 1 by
strict triangle inequalities. Both unit directions have standard
rational coordinates by stereographic projection. Thus positions
and all three distances have rational parameters x consisting
of r,z and the two sets of direction coordinates. The inverse
coordinates are rational in positions and distances on the
chart. There are m = 2d parameters in spatial dimension d.

Solve the spin equations in velocities, translate to the centre
of the kinetic quadratic in the three remaining variables, and
diagonalize by completing squares over K = ℂ(x). Divide by
the available kinetic energy. On the nondegenerate part the
remaining equation is

    a₁ y₁² + a₂ y₂² + a₃ y₃² = 1,        aᵢ ∈ K,       aᵢ ≠ 0.      (1)

Use a chart with the required minors nonzero. The associated
function field F is the one in note 111. The derivation D of
motion is polynomial in y with coefficients in K since the
velocity changes of coordinates are affine over K. The constant
field of D in F is ℂ by note 111.

Discard finitely many fixed algebraic sets to use these
coordinates, including denominators, collinearity and vanishing
available kinetic energy. They have empty interior in N.
Indeed the collinear positions have dimension d+1 and at most d
velocity dimensions after the energy and spin conditions.
A minimum-energy velocity is unique for given noncollinear
positions. These dimensions are below m+2, the dimension of N.
For all other position exclusions use the free position patch
and field argument in note 111. One may add finitely many
further nonzero equations in this field to the discarded sets
throughout the proof. Each has empty interior for the same reason.

## 2. Finitely many possible walls

Here is the short proof. Localize the polynomial ring in x by
inverting one polynomial g covering all denominators in (1)
and the equations of motion in x,y. Include the numerators of
the aᵢ in g too. Impose (1), obtaining a domain A. Indeed
division in y₃ is monic after rescaling, and over K the equation
is irreducible by rank three. This gives an irreducible complex
affine variety of dimension m+2 with coordinate ring A, fraction
field F and a regular vector field D. In particular D preserves
A, since D(1/g) = −Dg/g².

By [Bell, Moosa and Topaz, *Invariant hypersurfaces*, Corollary 1.2](https://arxiv.org/pdf/1812.08346#page=2),
infinitely many invariant irreducible hypersurfaces here would
give a nonconstant rational first integral, contrary to section 1.
I read the statement and deduction from their Theorem 1.1 in
the introduction, not the proof of the main theorem. The
hypotheses in the corollary concern exactly a complex affine
variety with a derivation of its ring. In particular smoothness
of a projective compactification is not a hypothesis.

Take the union Z on N of the discarded sets of section 1 and
the real preimages of these finitely many hypersurfaces.
Include the exclusions where the chart or its inverse is not
defined. This is a closed semialgebraic set in N of empty
interior. Indeed on the open chart it is relatively closed,
and the excluded complement is closed and included in Z.
Use real and imaginary parts of defining polynomials and the
positive distances. Z is fixed independently of J.

## 3. Why this covers the boundary

Use all closures and interiors relative to N. Put

    C = closure(interior J).

This is compact and semialgebraic. The flow maps the interior
of J into itself for positive time since each time map is
locally open. It also maps C into C by continuous dependence
and continuation on a compact collision-free set. As in note
36 section 3, restricting phase volume in submersion coordinates
for energy and spin gives a smooth positive invariant density
on N. The image of C at any positive time is compact and has
the same finite measure as C. It contains C since any missed
point of C has a neighbourhood meeting the interior of J in a
nonempty open set. Thus C and its boundary are invariant for
both signs of time.

Let S be the part of the boundary in the open chart, viewed
in its x,y coordinates. Take the ideal I of all functions in A
vanishing on S. It is radical and stable under D. Through every
point of S a short trajectory remains in S, so differentiation
of a vanishing function gives zero at that point. Also I contains
a nonzero function. Drop the tests identically zero in the field
and multiply the remaining ones in the chart, clearing any
denominators. At a point where all these tests are nonzero the
signs are constant nearby, so that point cannot be on the
boundary. Use the product 1 for an empty list.

Every minimal prime over I is stable under D. Indeed in the
reduced ring A/I, localization at a minimal prime gives a
field. The kernel of the localization map is that prime, and
D extends by the quotient rule, hence preserves the kernel.
There are only finitely many minimal primes by Noetherianity.
Any of height one is covered by Z. Each remaining component
has complex dimension at most m. Its real part in the chart
has real dimension at most m as well. Otherwise a projection
onto m+1 coordinate axes would contain an open real ball by
a smooth cell of that dimension or larger. The projected
coordinates are algebraically dependent over ℂ, which forbids
such a ball.

In a small coordinate ball on N missing Z this leaves at most
pieces of codimension two or higher for the boundary. They
cannot separate the ball. In detail, the two-segment argument
of note 36 section 4 joins any two points off these pieces by
choosing an intermediate point outside the rays through them.
If the ball met the boundary, it would contain both an open
part of C and an open part outside C. Choose the endpoints
there off the pieces to get a contradiction. Hence

    boundary C ⊆ Z.

Here and below I use the semialgebraic decomposition and real
decision results cited in note 36, without rereading Coste's
texts. Taking interiors and closures uses first-order formulas
with balls. In particular N minus Z has finitely many connected
components by a finite partition into connected cells.

Each such component is entirely in C or disjoint from C.
Since C is the closure of an open set and Z has empty interior,
C is recovered by closing the union of the included components.
This proves the asserted finiteness, even allowing arbitrary
real coefficients and arbitrary complexity in J.

## 4. A common largest compact set

Write `C*` for the union of all the C, including the empty set.
This finite union is compact, semialgebraic, collision-free
and invariant for both signs of time. It equals the closure
of its own interior, so taking J = `C*` gives `C*` itself.
Every nonempty C is fixed by the connected rotation group
preserving the angular momentum, in the plane or about the
spin axis in space. Indeed all its rotations are among the
finitely many C, and rotation of a compact set is continuous
in Hausdorff distance. Thus even a J defined using a preferred
direction has a rotation-invariant closure of its interior.

If the initial point satisfies the conclusion of note 46,
then any J containing it contains a short forward arc. Ignore
tests identically zero on the noncollinear part, which is dense
in N. The other tests have isolated zeros along this arc.
Arbitrarily near the start there are therefore points in the
interior of J, and the start belongs to C. In fact the same
argument at **every** point of the resulting two-sided orbit
applies to the tests for C. A polynomial vanishing on a short
arc anywhere on it vanishes back to the initial arc by analytic
continuation. An invariant boundary is impossible there since
the signs become locally constant somewhere along the arc.

Consequently for these starts the existence of any such J
is equivalent to membership in the interior of `C*`.
Every such orbit admits the same upper diameter and positive
gap bounds by compactness of `C*`. One may also restrict the
family to J whose **closures** have every gap strictly above
a chosen hit floor. The same conclusions hold for this smaller
family, since finite unions preserve the strict margin. We do
not convert equality at the floor to a strict safety claim.

## 5. A search without guessing the number of tests

For algebraic masses and level data there is a concrete
increasing sequence of compact semialgebraic traps that reaches
`C*` in finitely many strict enlargements. No stopping index is
given. With a prescribed algebraic floor and strict margin use
the corresponding smaller family throughout.

Take all monomials M in positions and velocities of total degree
at most b, including 1, as one row. Put

    q = dimension of the span of M(z) for z in N,
    T(z) = rows M(z), DM(z), D²M(z), ...,
    Z_b = {z in N with rank T(z) < q}.

These ranks are computable in principle. Test independence
of evaluations at a tuple of real level points by minors
and elimination. Use note 36 section 6 to stop the derivative
list by a polynomial module relation in the variables including
the inverse distances. Here q is computed **on this level**.
It need not equal the maximum rank across levels. The rows
of T lie in the span defining q by differentiation along
the motion. Rank loss means precisely that some polynomial
of degree at most b vanishes on the local orbit but not on N.
This follows by analyticity and taking the annihilators of
the two row spaces. Thus Z_b is closed, semialgebraic,
invariant along every collision-free interval in both time
directions and increasing with b.

In fact Z_b has empty interior. Take a basis f₁,...,f_q of
the restrictions of the monomials in F. This gives the stated
q by the open patch identity. The Wronskian of the basis under
D is nonzero in F. To see this, divide all entries of the first
row by f₁ and use the product rule on the later rows. The
determinant is f₁^q times the Wronskian of

    D(f₂/f₁), ..., D(f_q/f₁).

These are independent over ℂ, for a constant linear relation
would make a combination of the ratios D-constant, hence in
ℂ by note 111. Induct starting at q = 1. The nonzero minor
cannot vanish on an open part of N.

For each connected component O of N minus Z_b test whether
its closure is compact and collision-free. Keep exactly these
components, requiring also the strict margin on the closure
if imposed. Let K_b be the union of their closures. All these
steps are finite real algebraic calculations. For instance take
a connected cell partition of the open complement and join
cells when the closure of one meets the other there. A joined
pair is connected as a union. Distinct graph components are
relatively closed by finiteness and thus also relatively open.
Compact containment can be tested by a finite upper bound on
diameter and a positive lower bound on gaps. Energy then bounds
velocities in the centre frame. To produce the partition one
can use cylindrical decomposition as in the real decision
method, with algebraic sample points.

O is invariant along intervals of existence because a continuous
orbit missing Z_b stays in one component. For kept O the compact
bounds give continuation forever, and the closure is invariant
by continuous dependence. In particular K_b belongs to the
family of C. Also K_b is contained in K_(b+1). The larger
exceptional set can split an O but cannot remove an open part,
and the smaller components inside a kept O still pass the tests.

For **every** J described by tests of degree at most b the
boundary of C lies in Z_b. Otherwise follow a boundary orbit
a short time to avoid the isolated zeros of all the tests
nontrivial on N, contradicting boundary membership just as in
section 4. Hence every component meeting the interior of C
is kept and contained in C. Density off Z_b gives C ⊆ K_b.
The output itself can require tests of degree greater than b.

In particular apply this to J = `C*`, which has some finite
description. It follows that K_b = `C*` for all sufficiently
large b. Even when the original description uses real constants,
`C*` therefore has a description with real algebraic coefficients.
The process provides positive certificates. Equality at two
successive stages does not certify that no further increase
will occur.

## 6. Consequences and limits

By [note 47](47-b-repulsive.md) and the level checks in note
93 section 5 the argument applies to the 195 starts in their respective
dimensions, subject to the proposed hand proofs. Any positive
certificate of the stated type through such a start forces
safety and boundedness in **both** directions and for an open
set around the start. In particular a rigorously verified
backward departure rules it out even for a forward-only J.
For a search at degree b one can just test the component of
the prescribed start since the start avoids every Z_b.

On each of the 20 levels in [note 42](42-b-retrograde.md)
with arbitrarily large safe motions repeating up to rotation,
all those motions reaching beyond the common diameter bound
miss **every** C. There is no implication that they miss
lower-dimensional J. Those motions are real and were not
identified with the draws.

This does not give an upper bound on the degree where K_b
stabilizes. More fundamentally, it does not prove that every
safe bounded rational orbit has a semialgebraic trap. Tests at
successive turns with nonalgebraic motion in between also fall
outside the argument. Leaf B remains open.
