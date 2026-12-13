# 157. Finitely many possible velocities at the given triangle

Take positive rational masses, gravity G and distance floor d.
Use two fixed planar coordinates, total mass M, centre energy E
and the band of [note 133](133-b-shape-lines.md),

    P = Σᵢ<ⱼ mᵢ mⱼ,       minᵢ<ⱼ mᵢ mⱼ/P ≥ 1/10,      P/M² ≥ 1/5,
    0 < δ = 1 + 2 E d/(GP) ≤ 10⁻⁴⁰.

Fix a positive integer B. Require that each of the eight raw
relative position and velocity entries is rational of height
at most δ⁻ᴮ. A survivor respects the floor throughout the future.

Here is a proposed improvement of [note 136](136-b-elliptic-shape.md)
for all sufficiently small positive δ. Constants are uniform
over the starts with these fixed data.

* At **each fixed set of relative positions**, at most a constant
  number of relative velocities can survive. Neither the spin,
  initial expansion rate nor energy has to be fixed. Count across
  the whole sufficiently small range of δ at once.
* Each five of the eight relative entries obey a fixed nonzero
  integer polynomial on survivors. On a grid of step 1/D and
  with δ ≤ D^(−a) for fixed a > 0, the count of surviving states
  is O(D (1+D^(1−a))³). For this grid conclusion choose B with
  a B > 1 so the height condition holds automatically.

[Note 83](83-b-velocity-uniqueness.md) gives uniqueness with
additional data and without the height bound. This note uses
the planar triangle specifically. A rational planar triangle
cannot be equilateral. That fact matters for the first assertion.

I read [note 80](80-b-triangle-spin.md), 83, 133, 136, [137](137-b-moving-amplitude.md),
[146](146-b-euler-full-table.md), [152](152-b-planar-dimension.md)
and [156](156-b-triangle-split.md). I use the formal algebra
results cited in note 152 with no new outside sources. The proof
is by hand, including the joins to the earlier estimates and
the splitting checked in [chemlean](../b_triangle_split.chem.py).
The polynomials and velocity bound have not been computed.

## 1. Equations on the reduced coordinates

Use X,Y,w,p of note 136. Here w,p are two-vectors and X,Y are
the common coordinates. Work with one choice of orientation
and reflection there at a time. The four variables X,Y,w are
O(δ). For survivors p agrees to every fixed order with a
formal series g(X,Y,w) over a fixed number field. More exactly

    p = g_<j(X,Y,w) + Oⱼ(δʲ),        g(X,Y,0) = 0.

The term linear in w is R(X,Y) w of note 156.

Keep a list of integer equations on all sufficiently small
survivors. In the four-variable series ring substitute g for p
and take the quotient by this list and terms of order ≥ j.
Call its dimension Dⱼ. If Dⱼ = O(j^(b−1)), then for each b
of the six reduced entries we can add an equation just in them.
Indeed the argument of note 152 section 1 uses order j = N l
for degree l and a sufficiently large fixed N. The rational
linear conditions are at most the number field degree times
Dⱼ. The lower bound for nonzero values is note 136 equation
(6). The finite jet identity modulo the previous equations and
the graph estimate then give exact vanishing.

Begin with Dⱼ = O(j⁴) and take equations on each five entries.
At least one substituted series is nonzero. In fact otherwise
both components of g would satisfy polynomial equations over
ℂ(X,Y,w), by taking the four independent entries and just one
component of p. This contradicts note 136 section 4. Subtraction
of the dimension of the multiples of that nonzero series gives
Dⱼ = O(j³). Take equations on each four entries, so that any
field solution now has transcendence degree at most three.

## 2. Excluding a common factor

Suppose a nonunit irreducible factor f divides every substituted
equation in ℂ[[X,Y,w]]. We distinguish two cases.

**The restriction f(X,Y,0) vanishes identically.** Pass to
coefficients in the fraction field of ℂ[[X,Y]] and view f
as a series in w. It is still nonzero of positive order. Make
a constant invertible linear change of w to coordinates u,v
with f regular in v, by avoiding the zeros of its first nonzero
homogeneous part. Prepare in v and take a Puiseux root v(u)
vanishing at zero over an algebraic closure of this fraction
field. Then w tends to zero and is nonzero, and substitution
into g makes sense by positive order.

The six reduced entries solve all our equations. Since X,Y,u
are independent, v and both components of p are algebraic over
ℂ(X,Y,u). Hence their Puiseux coefficients are algebraic over
ℂ(X,Y), by successive extraction as in note 152 section 4.
The leading nonzero w coefficient and the p coefficient at
the same order give a nonzero algebraic vector in the graph
of R over the common variables. This contradicts note 156
section 4.

**The restriction f(X,Y,0) is nonzero.** Make a linear change
r,v in X,Y and prepare f in v over ℂ[[r,w]]. This is possible
by choosing the v axis off the first homogeneous zeros of the
restriction. Modulo f the variables r,w₁,w₂ are independent
by formal division. The quotient is a domain and its six
reduced entries have transcendence degree at most three.
Thus v and each p entry satisfy nontrivial polynomial equations
over ℂ(r,w). Clear denominators.

Set w = t ξ for a constant nonzero two-vector ξ such that
all three equations remain nonzero by avoiding finitely many
homogeneous zeros as in note 152. After specialization work over
the fraction field of ℂ[[r]] and take a Puiseux root v(t) of
the prepared monic polynomial. Its order is nonnegative by
monicity. Its constant term v₀ is a root of the prepared
restriction at w = 0, so has positive r order or is zero.
Here and below use a finite root change for r if necessary.

To justify substitution, first reduce every series modulo the
prepared polynomial to a polynomial in v. One gets the same
answer by direct substitution. Indeed expand first about v₀,
which is permitted in the r-adic series after a root change.
Then v(t)−v₀ has positive t order or is zero. At any fixed
t order only a finite number of powers of this difference and
of w are needed. In particular multiples of f vanish, since
the unit in preparation remains a unit.

The specialized equations show that all the coefficients of
v(t),p(t) are algebraic over ℂ(r). Thus v₀ gives a convergent
algebraic arc through zero with r nonconstant. Convergence
follows by the finite branching and root bound argument in
note 137 section 3. At order one the graph gives

    p₁ = R(X(r,v₀),Y(r,v₀)) ξ,

where p₁ here denotes the coefficient of t. This uses g(X,Y,0)
identically zero, so no positive order of v(t) affects this
term. Both sides now give an algebraic stable direction along
the arc, contrary to note 156.

There is therefore no common irreducible factor. As in note 152
section 5 take two coprime series by a linear combination, prepare
in a common last variable and use their nonzero resultant in the
other three variables. The order count gives Dⱼ = O(j²), also
over the original number field by finite ranks. Consequently
**each three of the six reduced entries** satisfy a fixed
nonzero integer polynomial on survivors.

## 3. Fix the shape

For each of X,Y,p₁,p₂, where the subscripts again index the
two components, use an equation in that entry and w₁,w₂.
At fixed w there are at most a bounded number of possibilities
for the four entries unless one equation specializes identically
to zero. That exception lies on a fixed nonzero polynomial

    H(w₁,w₂) = 0

obtained by multiplying one nonzero coefficient from each
equation. We handle the whole exception, including its singular
points near zero. The case w = 0 is absent. Indeed the two
rational side vectors of an equilateral triangle would have
absolute determinant divided by squared side length equal to
√3/2, which is irrational.

Take t to be the larger in absolute value of the two w entries
and write the other as t s. Treat the two choices separately.
Thus t ≠ 0 and |s| ≤ 1. Divide H after substitution by its
largest common power of t, obtaining A(t,s) with A(0,s)
a nonzero polynomial. We need only the finitely many roots
s₀ of this polynomial. Indeed |A(0,s)| = O(|t|), so by factoring
there is some such s₀ with

    |s−s₀| = O(δ^ε)

for a fixed ε > 0 which we may take at most one. If A(0,s)
is constant nonzero there are no sufficiently small exceptions.

Write b = p/t. The variables X,Y,t,s,b have the same polynomial
height property (6) of note 136 after increasing its constant,
since they use fixed algebraic operations and t ≠ 0. In
particular |t| is bounded below by a fixed power of δ.
The formal series

    b = g(X,Y,w)/t = L(X,Y,t,s−s₀)

is well defined since g has positive w degree. Each finite
truncation below order j in these four variables has error
Oⱼ(δ^(ε j)) on the exceptional survivors. Indeed take an
arbitrarily high fixed order in the original estimate to pay
for division by t. Expanding the resulting polynomial and
discarding terms of degree at least j costs the stated error,
and no original terms of degree above j affect the truncation.

We can now apply the same dimension argument in X,Y,t,s−s₀,
substituting L. Adjoin s₀ to the fixed number field.
The previous equations on triples in X,Y,w,p, when rewritten
using w and p = t b, still force transcendence degree at most
two wherever t is invertible. We explain how to use this even
at t = 0.

In the ordinary polynomial ring on X,Y,t,s,b over the algebraic
numbers, invert t and impose all the previous equations.
For any three linear coordinates of these entries over the
algebraic numbers there is a nonzero polynomial in the three
in this ideal. Otherwise inverting all their nonzero polynomials
would leave a proper ideal and a maximal ideal quotient would
give a field solution with three independent elements, impossible.
Clear denominators. In particular take an equation on X,Y,t
and divide out all powers of t. It holds at the actual launches.
Its restriction at t = 0 is a nonzero polynomial in X,Y.
If a unit at zero there are no such late launches.

Choose linear coordinates r,v in X,Y over the rationals making
this last restriction monic in v after constant rescaling.
Take two further equations by the same localization argument
in r,t,bᵢ, dividing out common powers of t. Add these three
equations and A(t,s) to the list for the new graph. Only
exact vanishing is needed for these initial equations, so
their finitely many algebraic constants are allowed.

Modulo t this formal quotient is finite dimensional. Indeed
s−s₀ is nilpotent by A(0,s), so it suffices to set it to zero
and use the finite filtration by its powers. The first equation
in r,v then gives finitely many algebraic branches v(r) through
zero, possibly with multiplicities. On each such branch at
least one of the two remaining equations is nonzero as a series.
Otherwise both entries of

    L(X,Y,0,0) = R(X,Y) ξ,      ξ = (1,s₀) or (s₀,1),

would be algebraic over ℂ(r), excluded by note 156. Choose a
constant linear combination nonzero on all the finitely many
branches. The determinant argument of note 146 section 5
therefore kills the quotient by a power of r, proving finite
dimension. Filtering by t up to order j gives dimension O(j).

The degree argument of section 1 with ε j in place of j in
the error estimate now gives nonzero integer equations pairing
t with each of X,Y,b₁,b₂. Each specializes nontrivially for
all sufficiently small nonzero t, by taking a nonzero coefficient
as a polynomial in t. This gives a uniform bound on the number
of possibilities at each exceptional w as well.

At fixed positions, after the orientation and reflection choices
of note 136, w, the scale and the rotation are fixed. Each
choice of X,Y,p gives at most one velocity by the reconstruction
in that note. Summing the finite bounds proves the first claim.

## 4. Raw coordinates and a grid

For the five-entry equations use the reconstruction of note 136
section 6 in the original four-variable graph ring. The rotation
and scale still cost O(l²) Laurent coefficients at degree l,
but by section 2 each now costs O(j²) rational linear conditions
at order j. Take j = 5 B l + 1. There are order l⁵ unknowns
against O(l⁴) conditions. The same bounded rotation and scale
and the rational denominator bound δ^(−5 B l) give exact
vanishing. Take products over the orientation choices.

For the grid it suffices to count positions. They lie within
O(D^(−a)) of finitely many fixed rotation circles in four real
coordinates by note 80. For a < 1, cover by O(Dᵃ) balls of
comparable radius. Each contains O((1+D^(1−a))⁴) grid positions.
For a ≥ 1 use O(D) balls of radius 1/D instead. The velocity
bound in section 3 gives the asserted count in both cases.

These necessary restrictions leave open the existence of an
individual rational survivor. They concern planar positive
clearance near the equilateral energy limit, far from the
general distant excursions in Leaf B.
