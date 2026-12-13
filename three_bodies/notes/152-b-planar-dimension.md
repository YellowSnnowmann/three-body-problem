# 152. Three free coordinates left near the planar rotating orbit

Use [note 138](138-b-euler-refinement.md) for the three unequal
masses and floor 1/1000. Take **all** rational planar starts in
its geometric domain. In its normalized variables write

    C = 1/(1+d)−1,     P = common radial speed,
    S = (x,y,p,q) = rotating shape position and velocity.

Fix any α > 0. Bound the heights of the physical input fractions
by Q, and suppose

    max(|C|,|P|,|x|,|y|,|p|,|q|) ≤ Q^(−α).

Here is a proposed strengthening of [note 73](73-b-two-equations.md).
For sufficiently large Q, run [refine_rows](../b_euler_refine.py)
with the square of the bit length of Q as accuracy in bits.
Every unresolved start lies on a fixed algebraic set of dimension
at most **three in the six coordinates**, independent of Q.
Specifically, for each four of the six coordinates a nonzero
integer polynomial just in those four vanishes on the unresolved
set. All STAY points also satisfy the equations. The remaining
points outside the set give strict hits or permanent safe escapes.

There is no choice of a perturbation plane, of an energy side
or of rational normalized coordinates in this assertion. For
example on the grid of normalized coordinates with step 1/Q
in the shrinking box the corresponding bound on the number
left is O((1+Q^(1−α))³). On a generic fixed three-dimensional
linear subspace through the origin, all sufficiently small starts
on this height promise are decided. The exceptional set can still
include nonzero rational points. This is not a decision of their fate.

I read [notes 67](67-b-euler-cone.md), [68](68-b-stay-graph.md),
73, [115](115-b-bounded-phase-count.md), 138,
[146](146-b-euler-full-table.md), [148](148-b-euler-split.md) and
[151](151-b-quadratic-obstruction.md). I read the formal Weierstrass
preparation and unique factorization statements on pages 16–19 of
[Hochster's notes](https://sites.lsa.umich.edu/hochster/wp-content/uploads/sites/1337/2024/10/615W12.pdf#page=16)
and the [Newton–Puiseux theorem, Theorem 13](https://armj.math.stonybrook.edu/pdf-Springer-final/020-0147.pdf#page=12).
I did not check their full proofs. The arguments, including all
joins to the finite test and the modular obstruction, are by hand.
The equations below are for the coverage proof. The program does
not compute them.

## 1. Searching by truncated series

Use the formal graph W of note 115 in C,P,S. It has coefficients
in the quartic field of note 65. Its growing row at zero has
nonzero coefficient of p, so one may solve formally for p in the
remaining five variables. Write the resulting series as g.

For any fixed m a launch with |A₀| smaller than every fixed inverse
power of Q, in particular one with |A₀| ≤ 2^(−bits) as above,
satisfies

    p = g_<m + Oₘ(Q^(−αm)).

Indeed the move to the actual graph and backward integration of
the truncated invariance equation in note 146 section 2 work for
the whole planar chart. The moved state satisfies the normalized
spin constraint by setting the angular velocity component as in
note 67. It has size O(Q^(−α)). There is no division by a shape
component here, only implicit solution with nonzero derivative.
This proof also works on any fixed finite list of orders with
|A₀| ≤ Q^(−K) for sufficiently large fixed K.

A fixed integer polynomial of degree l in the six coordinates
at the launch is either zero or has absolute value ≥ c Q^(−B l)
for a single B independent of the polynomial. The positive c
may depend on it. Indeed note 138 section 1 expresses the
coordinates using a bounded number of square roots of rationals
of height bounded by a fixed power of Q. This applies also to
1/(1+d), by inverting the nonzero rational under the square root.
Clear the denominators of the radicands to obtain algebraic
integers after multiplication by a common integer ≤ Q^b for
fixed b. Their conjugates have modulus ≤ Q^b after increasing b.
Raise the common denominator to power l, bound all other conjugates
and use the nonzero integer norm in a field of bounded degree.
This proves the claim.

Maintain a finite list of exact polynomial relations on the launches
under consideration. In the five formal variables substitute g
for p in that list. Let D_m be the dimension of the quotient by
the substituted list and terms of degree ≥ m over the quartic
field. For d₀ chosen coordinates, whenever D_m = O(m^(d₀−1)),
we can add a nonzero relation in those coordinates. Use degree l,
m = N l with fixed integer N satisfying α N > B. Vanishing in
the quotient imposes at most 4D_m rational linear conditions
against order l^d₀ unknowns. A nonzero solution at large fixed l
gives an integer polynomial after clearing denominators. As in
note 146 section 4, writing out the relation modulo the earlier
equations to finite order gives size O(Q^(−αm)) at the launches.
Hence we have exact vanishing eventually. All searches use
increasing finite degrees.

## 2. The dimension problem in five variables

From the empty list use d₀ = 6 to obtain one polynomial.
No nonzero polynomial vanishes identically after substitution
of g. Here is a direct check in these normalized variables.
Take its first nonzero homogeneous part in S, with coefficients
polynomial in C,P. Vanishing on the graph would make this part
vanish on the whole kernel of the linear shape row l of note 151,
in rotating coordinates. Indeed take the first shape degree
after solving for p. Thus l as a linear form would divide this
polynomial over the fraction field of the series in C,P. Every
such linear factor has algebraic coefficient ratios. For example
restrict to generic lines in shape space parallel to the p axis.
The root from l on each line is algebraic, and three independent
choices of offsets recover all ratios. But l has a transcendental
ratio by note 151 section 1, unchanged under the invertible
algebraic coordinate change there.

The substituted polynomial of finite order r already gives
D_m = O(m⁴) by subtracting the dimension of its multiples from
the full count, using orders below m−r. Apply section 1 for
each five coordinates to obtain six more polynomials. Let
the resulting list be called the equations. In any field where
the equations hold the six entries together have transcendence
degree at most four over ℚ. Otherwise some five would be
independent.

We claim that their substitutions have **no common nonunit
irreducible factor** in the formal graph ring over ℂ. Assume
such a factor f for sections 3–5. This ring is a power series
ring in five variables, with formal coordinate changes permitted.
Thus f describes one putative hypersurface in the graph.
Reducing modulo f gives a domain by unique factorization.
We will deduce the impossible quadratic correction of note 151.

## 3. Intersect with a plane of shape states

Write S = (S₁,S₂,S₃,S₄). Choose four complex constants a,b,c,d
algebraically independent over the algebraic numbers. Use coordinates

    S₁ = u,    S₂ = w,    S₃ = a u + b w + t₁,
                          S₄ = c u + d w + t₂.

Write t = (t₁,t₂). At t = 0 this is a generic two-dimensional
plane. Its projection to V₊ in note 148 at zero is invertible
because the determinant condition is polynomial in the constants,
with algebraic coefficients, and holds at the position plane
a=b=c=d=0 by note 147. The coefficient of u in the linear
graph equation at zero is also nonzero by note 65. Solve W = 0
for u. At t = 0 the result has the form

    u = w L(C,P,w),

since the common plane gives zero. As in note 147 section 2,
L(C,P,0) is transcendental on every nonconstant complex algebraic
arc through the origin in C,P. In fact on that arc the two input
vectors, in the coordinates of note 151, have independent
projections to V₊ near zero. Use note 148 section 3. This argument
requires only the two nonvanishing tests at zero, so the constants
are allowed to be complex.

We show that f(C,P,0,w) is w to a positive power times a unit.
If the restriction is zero take h = C. Otherwise if the claim
fails take an irreducible factor h other than w up to units.
In either case reduce the restricted equations in the fraction
field of ℂ[[C,P,w]]/(h). Here w is nonzero and transcendental
over ℂ since it belongs to the maximal ideal in the domain.

In this field C,P,S together have transcendence degree at most
four over ℚ by section 2. Adjoin a and c. The resulting field
contains b and d as well, by solving the displayed shape equations
at t = 0 using w ≠ 0. Since a,b,c,d are independent, the remaining
degree over ℚ(a,b,c,d) is at most two. In particular C,P,w,u/w
together have transcendence degree at most two over ℂ.

This is impossible by the argument of note 146 section 5. For
clarity take a nonzero relation A(C,P,w), remove common powers
of w and choose linear coordinates r,v in C,P making A(r,v,0)
monic in v up to a constant. Likewise take B(r,u/w,w), removing
powers of w. The two substituted series are divisible by h.
Modulo w they generate an ideal of finite colength. Indeed the
nonunit part of A at the origin is a monic factor with roots
vanishing at zero, algebraic in r. On each such branch
B(r,L(C,P,0),0) is nonzero by the arc result. The determinant
of multiplication modulo that monic factor is therefore nonzero
and kills the quotient, as in note 146. A unit in either equation
would already give a contradiction. But h modulo w is a nonzero
nonunit in two variables and cannot divide both, since its own
quotient has infinite dimension by the order count. This proves
the claim on f.

## 4. The first two terms of a branch

Use Weierstrass preparation in w to make f monic in w over
ℂ[[C,P,t₁,t₂]] after dividing out a unit. Its restriction at
t = 0 is exactly wᵏ by uniqueness, k ≥ 1. The variables C,P,t₁,t₂
are independent in the quotient, since it is free over their
series ring. The six original coordinates have transcendence
degree at most four also over ℂ by the same polynomial equations.
They generate a field containing C,P,t₁,t₂. Thus w and u each
satisfy a nontrivial polynomial equation over ℂ(C,P,t₁,t₂)
modulo f. Clear denominators.

As in note 151 let F be the fraction field of ℂ[[C,P]], and
say algebraic to mean algebraic over ℂ(C,P). Substitute

    t = z ξ

for a constant two-vector ξ. Avoid the finitely many projective
directions where either polynomial equation becomes identically
zero. This is possible by taking any nonzero homogeneous part
in t of a nonzero coefficient. Treat C,P as elements of F.
The specialized monic polynomial in w has only zero roots at
z = 0. By Newton–Puiseux take a root w(z) in fractional power
series over an algebraic closure of F, with positive order or
identically zero. Substitute in the formal expression for u.
This makes sense because t and w vanish at zero. Both u and w
now have algebraic coefficients in their expansions. Indeed each
satisfies the specialized equation over ℂ(C,P,z), so at each
successive order the first nonzero coefficient polynomial after
subtracting earlier terms and dividing by the next power forces
an algebraic coefficient, as in note 116. Zero coefficients are
allowed. All substitutions into equations modulo f are valid
since a multiple of f goes to zero.

Change the shape to Y of note 151, an invertible linear change
depending rationally on C,P. Denote by T the linear map taking
Y to t in the current coordinates. Its restriction to V₋ is
an isomorphism over the algebraic coefficient field. Indeed its
kernel at zero projects invertibly onto V₊, and this nonzero
determinant persists over the field.

A term of smallest order below one in Y(z) would be killed by
both T and l, since T Y(z) = z ξ and W = 0. By note 151 section 1
every algebraic vector killed by l is in V₋. Thus no such term
is possible. The coefficient Y₁ of z is the unique Z in V₋ with
T Z = ξ. At order two we obtain

    l Y₂ + W₂(Z) = 0.

Terms of nonintegral order strictly between one and two cannot
contribute to the quadratic term at order two. Projecting Y₂
onto V₊ preserves the displayed identity. Choose three distinct
allowed projective directions ξ. Their Z are pairwise independent
in the two-plane. Interpolation of quadratic forms in two variables
at these three vectors is invertible, by the bound of two roots
for a nonzero binary quadratic. Interpolate the three projected
values to an algebraic quadratic H from V₋ to V₊. The identity
l H + W₂ = 0 holds on all of V₋ since it holds on those same
three vectors. This contradicts note 151 and excludes f.

## 5. Getting equations on every four coordinates

Thus the ideal of the substitutions in the five-variable graph
ring contains two coprime series. Take one nonzero series and
a linear combination of the list avoiding its finitely many
irreducible factors. Each avoidance excludes a proper linear
subspace of the coefficients over ℂ. Choose a common last
direction on which both first nonzero homogeneous terms are
nonzero. By Weierstrass preparation both series are units times
monic polynomials in that variable, with all lower coefficients
vanishing at the origin of the other four variables.

Their resultant is a nonzero series in the four remaining
variables. Indeed Gauss's lemma over the factorial coefficient
ring would otherwise give a common monic factor of positive
degree. Reducing the polynomials modulo the maximal ideal gives
pure powers, so this factor would be a nonunit in the full
series ring. The resultant belongs to the ideal by the
determinant identity. Modulo the first monic polynomial the
quotient is generated over the other four variables by bounded
powers of the last variable. Modulo order m it is consequently
bounded in dimension by a fixed multiple of the four-variable
dimension modulo the resultant and order m. This is O(m³) by
the order count. The dimension bound descends to the quartic
field since at every order the ranks are those of finite
coefficient matrices under scalar extension.

Now section 1 applies with d₀ = 4 for every four coordinates,
proving the proposed relations. The argument also gives the
same relations under |A₀| ≤ Q^(−K) for some sufficiently large
fixed integer K.

## 6. Grid count and generic subspaces

For the grid each coordinate has at most N = 1+2 floor(Q^(1−α))
values. At all grid points satisfying the equations, arbitrary
functions can be interpolated by polynomials of total degree
≤ 6N using the separate coordinate lists. Reduce these polynomials
by the four-coordinate equations, using total degree then
lexicographic order, until no monomial is divisible by any of
their leading monomials. Degree does not increase. If all equations
have degree ≤ L, at most three exponents of a surviving monomial
can be ≥ L. Thus only O(N³) monomials are needed. The dimension
of the function space gives the count.

For the generic subspace write the six coordinates as (v,M v)
with v of length three and M a three by three matrix. First take
its entries as independent indeterminates. Any common solution in
any extension field of ℚ(M) has v algebraic over ℚ(M). Indeed if
v is nonzero, one can recover one column of M from the point
and the other six entries. The point has transcendence degree
at most three over ℚ by the equations. Thus even after adjoining
the matrix the total degree of transcendence is at most nine.

For each v coordinate there is therefore a nonzero univariate
polynomial in it over ℚ(M) in the ideal of the restricted equations.
Otherwise localize by all nonzero polynomials in that coordinate.
The ideal remains proper and quotienting by a maximal ideal gives
a field with a solution transcendental in that coordinate, which
was just excluded. Clear denominators in these three identities.
Off a fixed proper algebraic subset of matrices they still bound
each coordinate to finitely many choices. The origin is then
isolated if present. This includes generic rational M. The
shrinking box eventually excludes all nonzero solutions in
the subspace. At zero the original Euler test gives STAY.

The conclusion leaves an exceptional algebraic set of possible
starts even in the plane, and says nothing about general rational
starts far from the rotating orbit. The size beyond which the
coverage applies has not been computed.
