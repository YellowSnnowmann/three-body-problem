# 113. Rational perturbations of a noncircular Euler orbit

Use the three unequal masses and physical floor 1/1000 of
[note 65](65-b-euler-exit.md). Fix a sufficiently small
**positive rational** eccentricity e. The construction below
has rational positions and velocities, fixed negative energy
and fixed angular momentum. The level is strictly on the
higher energy side of [note 67](67-b-euler-cone.md). Two
rational parameters t,s select the phase and the direction
of a velocity change. A third parameter h > 0 sets its size.
At h = 0 we have an elliptic Euler orbit. At positive h the
bodies leave the line immediately.

Here is a proposed result for review. Take 1/2 ≤ t ≤ 1,
−2 ≤ s ≤ 2. For every α > 0 and every ε > 0, take **any one**
rational 0 < h ≤ Q^(−α) for the whole table of t,s of height
at most Q. Height bounds the absolute numerator and positive
denominator in lowest terms. There is a finite test giving
a strict hit or a permanent safe escape except for at most

    O_(e,α,ε)(Q^ε)

pairs. This counts the unresolved pairs, including any that
stay forever. The constant is independent of the choice of
h, and the test does not need α or ε. For example h = 1/Q
uses input fractions themselves of polynomial height in Q.
The argument gives no common count for the **union** of the
exceptions as h varies. It gives no individual verdict at
equality with the separating graph.

The main step is that the tangent to this graph changes
**transcendentally with the phase even with both integrals
fixed**. A monodromy argument detects this without computing
a single transcendental value at a rational phase.

I read notes 65, 67, [68](68-b-stay-graph.md),
[69](69-b-critical-points.md) and
[72](72-b-growing-series.md). The argument below uses no
external paper. [The generator](../b_euler_phase.py) and
[tests](../../tests/test_b_euler_phase.py) concern the inputs
and the fast comparison in section 5. [Chemlean](../b_euler_phase.chem.py) checks scalar
identities. The exits of note 68, variational equations,
complex continuation, Taylor estimates, decision procedure
and counting argument are joined by hand. The refinement in
section 6 has not been implemented.

## 1. A rational family on one level

Work first in calculation units with the columns ξ,w and
squared mass norms I,J of note 67 section 1. Thus position
and velocity are ξ X + w W and ξ V + w U. Let η = J/I.
Put t = tan(θ/2), so cos θ = (1−t²)/(1+t²) and
sin θ = 2t/(1+t²). Use

    r = 1/(1+e cos θ),        P = e sin θ,      a = η h² (1+s²),
    X = (r,0),                W = (0,0),
    V = (P (1−a)/(1+a), 1/r), U = 2P h (s,1)/(1+a).

This puts the common displacement along the first axis
at launch at every phase, by a separate rotation for each
input. The equations do not depend on this rotation. The
common radial kinetic term plus the shape kinetic term is
unchanged since (1−a)²+4a = (1+a)². Orthogonality of the
columns, W = 0 and the pull identity of note 65 give

    L = I,       E = I (P² + 1/r² − 2/r)/2 = I(e²−1)/2.

For the actual data divide positions by 484 and multiply
velocities by 22. This divides spin by 22, multiplies
energy by 484 and preserves E L². At h > 0 the transverse
shape velocity is nonzero. The two centred columns of
positions then become independent at small positive time.

At h = 0 the common motion is Keplerian with specific spin
one, true anomaly θ and radius r. Indeed θ̇ = 1/r² gives
ṙ = e sin θ and r̈ − r θ̇² = −1/r². It stays in the local
regime of note 68 in the rotating radial axes and is periodic
in inertial axes with period T = ∫₀²π r² dθ. Take e so small
that the compact family of launch states is in the open
decision neighbourhood of that note. Throughout, sufficiently
small e is an existence condition. We do not infer a numerical
cutoff from sample calculations.

## 2. The linear equation for the shape

Write B for the quarter turn and D = 60224/27675 as in note 65.
In the linearized equations along the common orbit, the two
columns decouple. This follows by applying the mass matrix
of note 65 section 1 to each component of a variation. Every
pair sees the same radial and transverse derivative factors
2 and −1 times the inverse cube of its separation. The common
block is the Kepler variation. For the shape block put

    W = r R u,

where R is rotation from the first axis to the radial
direction, and primes now denote derivatives in θ. Write
β = θ̇. In R axes the second time derivative of W is

    (r̈−r β²) u + (2ṙ β+r β̇)(u′+B u) + r β²(u″+2B u′).

The middle coefficient vanishes. The linearized acceleration
in these axes is D diag(2,−1) u / r². Thus

    u″ + 2B u′ = H u/(1+e cos θ),      H = diag(1+2D,1−D).        (1)

When W = 0 the shape velocity variation gives u′ = r R⁻¹ U.
In particular the tangent to our h perturbation has u = 0,
u′ = 2rP(s,1).

At e = 0 the four multipliers for one turn are exp(±2πλ)
and exp(±2πiω), with λ,ω as in note 65 section 2. They are
simple since 3/2 < ω < 7/4. The fundamental matrix varies
analytically with e and phase by the linear equation on a
compact interval. Thus for all sufficiently small e there
is one simple positive multiplier μ > 1, its reciprocal and
two nonreal multipliers of modulus one. To check reciprocity,
in inertial position and velocity coordinates the pairing

    W₁·U₂ − U₁·W₂

is constant for two shape variations since the acceleration
matrix is symmetric. The change of variables to (1) is
periodic, so the one-turn matrix is conjugate to its inverse
transpose. The two nonreal eigenvalues are conjugate. For
the common block all eigenvalues are one. The nearby Kepler
orbits are periodic with period depending smoothly on energy.
Differentiate return at that variable period. The fixed-time
derivative differs from the identity by the field vector
times a covector killing that vector, up to sign.

The STAY graph of note 68 is C² in a neighbourhood of the
launch family. Its tangent hyperplane at a periodic launch
is preserved by the time T map. Indeed a nearby STAY point
is again a STAY point if its image is in the neighbourhood,
and the time map is a local diffeomorphism. At zero eccentricity
the normal is the growing row of note 65 by note 68 section 3.
Continuity and simplicity therefore make the normal at small
e the left μ eigenline. In particular it is zero on the
common block. Everything here is uniform on the phase interval.

Let l₊(θ), l₋(θ) be left eigenrows of the shape return matrix
in (u,u′) variables for μ and 1/μ. Transport rows by the
inverse fundamental matrix of (1). This gives the eigenlines
at every phase since the one-turn matrices are conjugate.
Write (p₊,q₊), (p₋,q₋) for their restrictions to u′. At e = 0
these pairs are proportional to

    (λ²+D−1, 2λ),        (λ²+D−1, −2λ)

by the projector formula in note 65 with both signs of λ.
They are independent and p₊ is nonzero, still true at small e.
Orient the first normal towards escape, so p₊ > 0 by continuity.
The limiting separating slope in our variables is

    f(t) = −q₊(θ)/p₊(θ).                                         (2)

It is analytic and strictly between −2 and 2. The latter
follows at e = 0 from the bounds on λ and D and then by
continuity. For fixed positive e the factor 2rP is strictly
positive and bounded below on the interval.

## 3. Why the slope has no polynomial equation

Set z = exp(iθ) = (1+it)/(1−it). Consider (1) over the
complex z sphere. Its first order system in (u,u′) has matrix

    1/(iz) [ 0                         Id ]
           [ 2z H/(e z² + 2z + e)     −2B ].

There are only simple poles. At each of the two distinct
nonzero roots of the quadratic the residue has square zero.
At zero the residue is block upper triangular with eigenvalues
0,0,2,−2. At infinity use 1/z and obtain their negatives.
Here **e ≠ 0** matters.

Continuation around each pole acts by a unipotent matrix.
Indeed on circles of radius ρ in the local variable, the
system in the angle has matrix i times the residue plus
O(ρ) uniformly. The return matrices tend to the exponential
of 2πi times the residue by continuous dependence. All the
small circles have conjugate return matrices by radial
transport. Thus their characteristic polynomial is the
limiting one, with every root one. The same holds for
inverse transport acting on rows. Loops based at a regular
point, going along a stem around one pole and back, generate
all continuation by cutting the punctured sphere along arcs.
In particular the physical one-turn loop is a product of
these generators and their inverses.

Fix a base phase in the interior. Suppose (2) satisfies a
nonzero polynomial relation over ℂ(t). Choose the base away
from zeros of the leading coefficient and clear denominators.
Homogenize in the ratio variables. Every continued row, when
evaluated back at the base, then has its last two entries
on the union of finitely many complex lines through zero.
This remains true when either or both entries are zero,
by continuation of the homogeneous polynomial identity.

In fact **only the original line is needed**. For any word
in the generators allow an arbitrary integer exponent on
each letter. Starting at l₊, the last two entries of the
resulting row depend polynomially on these exponents, by
the binomial formula for a unipotent matrix. The product of
the finitely many linear equations of the lines vanishes
on every integer tuple, hence as a polynomial. One factor
vanishes identically. At the zero tuple the pair is nonzero,
so that factor defines the original line. This works for
every word.

Let V be the linear span of the continued rows at the base.
Every generator preserves V with determinant one there by
unipotence. Thus the physical loop acts with determinant
one on V. This action on rows is right multiplication by the
inverse of the one-turn matrix. It has simple spectrum
and contains the eigenvector l₊ with eigenvalue 1/μ on V.
The only eigenvalue of modulus greater than one is μ.
Consequently V also contains l₋, by decomposing into the
distinct eigenspaces. This is impossible since the two
restrictions to u′ are independent. This proves the claim.

In particular the separating graph in the three parameters
t,h,s cannot be semialgebraic on any open phase interval
all the way down to h = 0. Indeed after taking its closure
from h > 0, the trace there would give the graph of (2) by
section 4. A semialgebraic graph with empty interior is
contained in a polynomial zero set by multiplying its
nontrivial tests.

## 4. Approximating the boundary to arbitrary order in h

Use a signed defining function of class C² for the
STAY graph near the launch states, positive towards escape,
as in note 68. It vanishes for h = 0. After composition with
our inputs divide by h and extend to zero by integration of
the h derivative. The result is C¹ with value at zero a
positive multiple of s−f(t), uniformly positive derivative
in s and opposite signs at s = ±2 for small h. Thus for
0 < h sufficiently small there is a unique separating value

    s = F(t,h),            F(t,0) = f(t).

Below it the motion hits strictly and above it there is safe
permanent escape. The following extra approximation is needed.
For each integer k ≥ 1 there are functions fⱼ analytic on
a neighbourhood of the phase interval such that uniformly

    F(t,h) = f(t) + Σ_(1≤j<k) hʲ fⱼ(t) + O_k(hᵏ).                  (3)

Here the constants may depend on e. We do not assume that
the whole STAY graph has derivatives of all orders.

Use the time T map of the planar relative equations in
inertial coordinates in calculation units. It is analytic
on a neighbourhood of the compact family of reference
orbits at this fixed e, by collision avoidance up to T.
At each launch of the unperturbed family translate that
fixed point to the origin. In linear coordinates (c,b) write

    c₁ = A c + O(|(c,b)|²),        b₁ = μ b + O(|(c,b)|²),

with b along the growing eigenvector and c in its invariant
complement. Use analytic bases locally in the parameter t,
by the simple eigenprojection. All eigenvalues of A have
modulus at most one. The actual graph is b = G(c) with
G(0) = 0 and DG(0) = 0 by section 2. This graph is locally
forward invariant, including at points whose future after
time T might no longer lie in the chart. Only membership
at time T is needed, while both endpoints are in the chart.

Choose a polynomial g(c) through degree k with no constant
or linear term, so b₁−g(c₁) at b = g(c) vanishes through
degree k. At degree j solve the linear equation with operator

    v ↦ μ v − v ∘ A

on homogeneous degree j polynomials. Triangularization gives
eigenvalues μ minus products of j eigenvalues of A, all
nonzero. Thus these coefficients are analytic in t. With
W = b−g(c) we have

    W₁ = a(c,b) W + O(|c|^(k+1)),             a(0,0) = μ.

This follows by integrating the partial derivative in b.
Shrink the chart to have a ≥ μ₀ > 1. On the actual graph
the c map has derivative A at zero. Choose 1 < γ with
γ^(k+1) < μ₀. A norm with operator norm of A strictly below
γ exists by scaling the Jordan blocks. In a small chart on
the graph we then have |c₁| ≤ γ |c|. Use the same norm on
a small phase interval by continuity and cover the compact
interval by finitely many such choices.

For small c ≠ 0 iterate on the graph up to the largest n
with γⁿ |c| ≤ ρ, where the closed radius ρ lies inside the
chart. Take ρ small enough that a step from the graph there
has its image inside the domain of the graph representation
by continuity at zero. The iterates exist by induction.
Back substitution gives

    |W| ≤ C μ₀^(−n) + C |c|^(k+1) Σ_(j≥0) (γ^(k+1)/μ₀)^j
        = O(|c|^(k+1)).

The first term uses μ₀ > γ^(k+1) and maximality of n.
So on the actual graph b = g(c) + O(|c|^(k+1)).
This is the discrete version of note 72 section 6.

Now (b−g(c))/h on the launch family has an analytic extension
to zero, with simple zero s = f(t) there by section 2.
The analytic implicit root differs from F by O(hᵏ), since
c = O(h) and the s derivative is bounded away from zero.
Taylor expansion yields (3). The coefficients agree on
overlaps by uniqueness of finite asymptotic expansions.

## 5. An implemented test independent of how small h is

Here we can give actual ranges. Require 0 < e ≤ 10⁻⁴⁰ and
0 < h ≤ 1/100, with t,s in the original rectangle. Use
the **cutoff graph** of note 68 sections 2 and 3 in the
spin-normalized radial coordinates of note 67. Write Y
for the reduced initial vector, Π for the projection away
from the growing mode, l for its growing row and

    A₀ = l Y − G(Π Y).

This uses the graph of note 68, separate from the local
coordinates of section 4. The initial spin normalization
is the identity and the nonzero entries possible in Y are

    r−1,   P (1−a)/(1+a),   p = 2Ph s/(1+a),   q = 2Ph/(1+a).

The initial size is at most 2e in maximum norm. Thus the
explicit bounds of note 68 apply, with the sign of A₀
deciding the exit. Set

    M = λ²+D−1,        B₀ = 2λ(λ²+ω²),
    b(s) = 2(Ms+2λ) / ((1+a) B₀).

Here l Y = Ph b(s). The point Y₀ obtained with h = 0 has
G(ΠY₀) = 0 since its reduced orbit stays small with zero
shape for all time. We claim

    |A₀/(Ph) − b(s)| ≤ 10¹⁶ e.                                  (4)

To see the h factor one must subtract the common orbit.
For the cutoff nonlinearity N of note 68 section 2 we have
|DN(X)| ≤ 10⁸ |X| globally. Indeed on the support |X| ≤ 2·10⁻¹⁷
and the uncut bounds are 10⁶ |X| for the derivative and
10⁵ |X|² for the value. The multiplier gradient has norm
at most 1.6·10¹⁹ in the dual norm. Use |Π| ≤ 14, |l| ≤ 13.
Each c = Π Y or Π Y₀ has norm at most 3e, since
|Y−Y₀| ≤ 4Ph and |Π Y₀| ≤ 2e. The difference of c values
is bounded by 56Ph. The same estimates apply for two slopes
s₁,s₂, with 56Ph |s₁−s₂| for the difference by differentiating
the four entries (|∂ₛ a| ≤ .000021).

For the two cutoff graph trajectories at time u the norms
and the norm of their difference have corresponding bounds
multiplied by 101 exp(.1u), by the contraction of note 68.
Subtract the two integrals there for G. The difference is
bounded by

    13 · 10⁸ · 101² · 3e · 56Ph / (λ−.2) < 10¹⁶ e Ph,

with the extra slope difference factor in the second case.
This proves (4) and a Lipschitz estimate of the same size
for the error in (4). Since b′ > .3 by 3/2 < λ < 7/4,
15 < B₀ < 21 and 2.17 < D < 2.18, the normalized A₀ has
slope at least 1/4 in differences. It has opposite strict
signs at −2 and 2. Thus the unique threshold and exit
orientation hold throughout these explicit ranges.

The function `quick_exit` compares b(s) with ±10¹⁶ e in
the exact quartic field of note 65. Above gives escape and
below gives a hit. Overlap returns no verdict. For example
this separates s = −1 and s = 1 for the same phase and
every allowed h, even h = 10⁻¹⁰⁰⁰. There is no time
integration in this test.

## 6. A finite refinement

For each fixed rational t,e,h in section 5 approximate F(t,h)
to width 2^(−Q). Try rational pairs of slopes in [−2,2] of
smaller separation in parallel. Test the lower endpoint
for a strict negative exit and the upper for a strict positive
one by the crossing procedure of note 68 section 3. In
particular detect a transverse arrival at growing amplitude
±10⁻²⁴ from the inside, with the earlier trajectory covered.
Each strict side is recognized in finite time by that note.
The monotonicity just proved gives a straddling pair even
when a trial slope is exactly on the graph. Outside the
resulting closed bracket give the corresponding verdict.
An unresolved pair satisfies

    |s−F(t,h)| ≤ 2^(−Q).                                         (5)

This refinement is finite for the explicit ranges. Its
asymptotic count uses sufficiently small fixed e as in
sections 1 to 4. No complexity bound is claimed.

## 7. Counting the entire unresolved table

Use the interpolation argument of note 69 section 4, with
an extra approximation because the graph varies with Q.
Choose a degree d and m = (d+1)(d+2)/2 with

    ε(m−1)/2 > 2d.

For the monomials in t,s of degree at most d, consider
the unit sphere of real coefficient vectors defining
polynomials P. By section 3, P(t,f(t)) is analytic and
never identically zero. At each pair of a coefficient
vector and a phase some derivative in t of order j ≥ 0
is nonzero. By continuity take finitely many open product
neighbourhoods covering this compact set, with phase
intervals and the indicated absolute derivatives bounded
away from zero. Let J₀ be the largest order in this cover.

Now choose k so large that α k > max(2dm,2J₀)+1.
Write f_h for the polynomial in h on the right of (3)
without the remainder. The same cover works for all
P(t,f_h(t)) for small h, with lower bounds halved, by
uniform convergence through order J₀. Derivatives through
order m are uniformly bounded too. Equations (3) and (5)
place all unresolved pairs within vertical distance

    O_k(Q^(−α k) + 2^(−Q))

of this **one** analytic graph for the given table.

Partition the phase interval into O(Q^ε) intervals of
length at most Q^(−ε). On each take any m unresolved rows
of monomial values. Their determinant, if nonzero, is at
least Q^(−2dm) in magnitude by clearing denominators.
Replacing s by f_h(t) costs o(Q^(−2dm)) by the last estimate.
For the resulting graph rows the determinant is bounded by
O(Q^(−ε m(m−1)/2)) by Taylor expansion as in note 69.
Indeed repeated Taylor orders give proportional rows, and
remainders of order m−1 can be repeated without decreasing
the minimum sum of orders. Hence every such determinant is
zero for large Q. On each interval one unit polynomial P
vanishes at all unresolved pairs there.

Within that interval use the finitely many products from
the cover containing this P in their coefficient part. For
one with order j, any j+1 distinct candidate phases would
give a divided difference of order j of P(t,f_h(t)) bounded by

    O_k((Q^(−α k) + 2^(−Q)) Q^(2j))

by separation of distinct fractions by at least Q⁻². This
tends to zero, contradicting the derivative lower bound
by Rolle's theorem, or the value bound if j = 0. There
is at most one unresolved s per phase by (5) and the same
separation. Thus only a bounded number of pairs per interval
survive. This proves the stated count and leaves open the
exact equality test at individual fractions.
