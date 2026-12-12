# 69. How many fractions could approach the rotating line?

At critical energy the two exceptional arcs of
[note 67](67-b-euler-cone.md) are the two sides of **one
analytic curve**. In two rational observables the curve
satisfies no polynomial equation. The proof uses a feature
far away from the rotating motion. One side comes from
infinity in backward time. The spinning pair then passes
through collinearity with the third body infinitely often.

Here is a consequence for rational inputs. Use the same
masses, G, scaling and threshold as in notes 65–68. Work
in a sufficiently small fixed neighbourhood on the low side
**including equality** in note 67. Allow the numerators
and denominators of the input fractions to have magnitude
at most Q in lowest terms. Up to changes of centre, orientation
including reflection, and Newtonian scale, a finite method
leaves at most

    O_ε(Q^ε)

cases for **every** ε > 0. This counts the undecided states,
not just the actual exceptional points. The same method
works for all ε. The scale here is restricted as in note 67,
where the positive escape and hit margins hold throughout
the range. Moreover for every α > 0 the method decides all
inputs within Q^(−α) of the reference start for sufficiently
large Q. Section 6 proves the stronger version using just one
normalized squared gap. No running time bound is asserted.

I read the mode, exit and graph estimates in
[notes 65](65-b-euler-exit.md),
[66](66-b-euler-space.md), 67 and
[68](68-b-stay-graph.md), and the long-time spin estimate
in [b_departure](../b_departure.py). No external theorem
on counting rational points is used. The analytic argument,
estimates, determinant count and joins to the finite exit
proofs are by hand. [b_euler_signature](../b_euler_signature.py)
calculates the rational coordinates used for counting.

## 1. The two arcs meet analytically

Use the planar reduced equations of note 67. Set all four
vertical coordinates equal to zero, which satisfies the
transverse spin constraints. The remaining variables are
D = (d,P,x,y,p,q). Write the equations as

    D′ = A D + N(D).

The matrix A consists of the common oscillator and the
shape matrix of note 65. N is real analytic at zero and
vanishes to second order there by the explicit equations.
The square roots in the distances have positive initial
arguments, and all rational denominators are nonzero.
Let v₋ be the decaying vector, with common components
zero and x component one. It has eigenvalue −λ.

There is a real analytic parametrization

    D(u) = u v₋ + O(u²),        D(u exp(−λt))

giving the states at launch and after time t ≥ 0 respectively.
Here is a construction to justify analyticity across zero.
Seek coefficients dⱼ of uʲ with d₁ = v₋. For j ≥ 2 use

    (−jλ Id − A)dⱼ = [uʲ] N(D(u)).

These matrices are invertible by the spectrum in note 65.
The inverse norms are uniformly bounded by some B, for
instance by a geometric series at all large j. On complex
series with sum of coefficient norms weighted by rʲ use
the norm given by that sum. Products of scalar series have
the product bound. On a ball of norm at most 3r, substitution
into N has norm O(r²) and Lipschitz constant O(r), by
majorizing the absolutely convergent series with absolute
coefficients and telescoping each monomial. Fix the first
coefficient and zero constant term. Multiplying each higher
coefficient by the corresponding inverse gives a contraction
into the same ball for r sufficiently small. Completeness
follows from absolute summability. Its fixed point solves
the equations by differentiation on smaller discs.
All coefficients are real by the recursion.

The stable coordinate b of note 67 is u + O(u²), so this
is also an analytic graph over small b. Its states satisfy
the critical energy equation by convergence and conservation.
By note 67 section 4 every sufficiently small decaying
state equals the point with the same b. In what follows
shrink the initial neighbourhood so every possible b(0)
is inside a compact subinterval of this graph domain.
This restriction is existential. The stable solutions
there have size at most 16 |b(0)| exp(−t) by (4) of
note 67.

## 2. Two observables with no polynomial identity

Use centre positions rᵢ in the normalized spin units.
Consider

    X = |r₂−r₁|²,       Y = |(r₁−r₀) × (r₂−r₀)|².

Both are rational functions of the original rational
data, since s² is rational in note 67. They are invariant
under the frame rotation. At u = 0, X = 1/4 and dX/du = 1.
In fact the reference gap is 1/2 in the first coordinate
and its first variation is w₂−w₁ = 1. Thus Y = f(X)
is analytic on a fixed interval around 1/4.

Suppose there is a polynomial relation on a nonempty
open subinterval. By analyticity it holds on both sides.
Take u small and **positive**. Follow this motion backwards
in time, reflecting the second coordinate as well so that
spin is restored. This is a physical forward solution in
the units of note 67. In the chart, the operation on the
shape coordinates is

    (x,y,p,q) ↦ (x,−y,−p,q).

Thus the initial growing coefficient is u + O(u²), while
the decaying one is O(u²). By the proof in note 67 it
must reach the positive escape box. The sign x is positive.
The verified motion clears the floor and body 2 leaves
with speed bounded below. Neither reversal nor reflection
changes X,Y at corresponding times. A polynomial identity
on the initial arc continues along the entire escaping
solution by analyticity off collisions.

In this solution let q be the gap from body 0 to body 1
and R the position of body 2 relative to their centre.
The bounds of b_departure give upper and lower positive
bounds on |q| and on the absolute value of its angular
momentum, with constant sign. Thus the lifted angle of
q has derivative of constant sign bounded away from zero.
The outer angular momentum is bounded by conservation.
Since |R| grows at least linearly, the angle of R has
integrable derivative on the tail. Consequently q and R
are parallel or antiparallel infinitely often, and also
perpendicular infinitely often. At the former times Y
vanishes and X tends to infinity. At the latter Y is
strictly positive.

Remove all factors of Y from a proposed nonzero polynomial
relation. The resulting polynomial still vanishes by
analyticity, first where Y is nonzero and then everywhere.
Its restriction at Y = 0 is a nonzero polynomial in X
with infinitely many distinct zeros. This contradiction
proves the assertion. In particular the same conclusion
holds on the negative arc without following it past a hit.

## 3. A finite selection of candidates

Use note 67 wherever its sign test answers. In the remaining
planar equality case, use two searches in parallel. One
detects a strict hit or a clear escape, as in notes 67 and
68. The other checks through normalized time Q that

    R(t) < 300 R(0) exp(−t)     for 0 ≤ t ≤ Q,                    (1)

with R the maximum state size in note 67. Keep a candidate
if the second search succeeds first. Treat the equilibrium
separately. On a decaying solution (1) follows
directly from R(t) ≤ 16 |b(0)| exp(−t)
and |b(0)| ≤ 13 R(0).

Both strict tests can use convergent interval approximations
on compact regular segments. For example on each fixed
compact chart box inside the regular domain use Euler steps
with uniform bounds on the field and its first derivative.
The local error is at most half the product of those bounds
times the squared step, by integration. Accumulating it with
factor 1 plus step times derivative bound gives uniform
convergence on a fixed time interval, with rounding errors
made smaller than the squared step. Include each entire
step using the speed bound. Refine the bounds on exp(−t)
too, by its Taylor series with remainder. Strictness on
a compact time interval has positive slack. If (1) cannot
be verified on a given input, the first search must succeed,
since note 67 leaves only the decaying case. This proves
finiteness without any uniform estimate of exit times.

Every candidate lies within O(exp(−Q)) of the analytic
curve in the normalized variables. Compare the orbit with
the point on the curve having the same initial b. Both
sizes are bounded by 300 R(0) exp(−t) through Q. Repeat
the last difference estimate of note 67 section 4, now
ending at Q. The stable projection has zero initial
difference. The remaining terms carry a final difference
of size O(exp(−Q)), with backwards propagator norm at
most 100. Thus the maximum difference M over the interval
satisfies

    M ≤ C exp(−Q) + 200·10⁶·300 R(0) M.

The last coefficient is less than half. This proves
the bound, hence also

    |Y−f(X)| ≤ C₁ exp(−Q)                                        (2)

for the initial observables, using bounded derivatives of
the graph and of the coordinate changes on smaller closed
intervals.

## 4. Counting the nearby rational points directly

All rational functions of the input used below have fixed
coefficients and degrees. Their numerators and denominators
in lowest terms are thus bounded by Qᴮ for some fixed
integer B for Q large, by clearing the input denominators.
Use one B for all these functions. In particular distinct
values of X are separated by at least Q^(−2B).

Fix ε > 0. Take all monomials Xⁱ Yʲ with i+j ≤ d, giving
m = (d+1)(d+2)/2 columns. Choose d so large that

    ε(m−1)/2 > 2 B d.

Partition the compact X interval into O(Q^ε) pieces of
length at most Q^(−ε). For any m candidate points in
one piece take the determinant of the matrix of monomial
values. If nonzero it has magnitude at least Q^(−2Bdm).
Indeed multiply each row by the product of the two
denominators each to power d.

On the other hand replacing Y by f(X) in each row costs
O_d(exp(−Q)) in the determinant by (2) and boundedness.
For these graph rows the determinant is bounded by

    C_d Q^(−ε m(m−1)/2).

Expand each row in Taylor powers about the same left
endpoint up to order m−2 with remainder of order m−1.
In the multilinear expansion two equal Taylor orders
give proportional rows and zero determinant. Treat
each remainder as order m−1, allowing repetitions for
remainders. The total order of any surviving term is
therefore at least m(m−1)/2. This gives the bound since
all derivatives needed are bounded on the compact interval.

Consequently all m-row determinants vanish for large Q.
There is a polynomial of degree at most d vanishing on
every candidate point in that piece. Take its coefficient
vector of Euclidean norm one. We next show it can cover
only a bounded number of distinct X values, even though
the polynomial can change with the piece and Q.

For every such polynomial P the analytic function
h(X) = P(X,f(X)) is not identically zero by section 2.
Hence at each X some derivative of finite order, possibly
order zero, is nonzero. By continuity this derivative
is bounded away from zero on a product of neighbourhoods
of X and of the coefficient vector. Take the X neighbourhood
to be an interval. By compactness of the product of the
closed interval and coefficient sphere a finite collection
of these products suffices. For each P, use those of the
collection whose coefficient neighbourhood contains P.

In a product with derivative order j, we cannot have j+1
distinct candidate X values for large Q. At each such
value |h| ≤ C_d exp(−Q) by (2). Interpolate these values
by a polynomial of degree at most j. Its highest coefficient
has magnitude at most

    (j+1) C_d exp(−Q) Q^(2Bj)

by the Lagrange formula and the separation of X values.
For j positive, repeated Rolle applied to the difference
gives a point where the j-th derivative of h is j! times
this coefficient. For j zero use the value directly.
Either contradicts the uniform lower bound. Summing over
the finite cover gives the required constant per piece.
Thus the number of different X values is O_ε(Q^ε).

## 5. From one gap back to the state

In the normalized units take all the pairwise dot products
of the four vectors X,W,V,U of note 67, where X in this
list is the common vector, distinct from our squared gap
observable. The position block and velocity block are
rational, using the factors 1/s⁴ and s². For a mixed dot
product c store c|c|, which is rational since the scale
factor for c is 1/s. This changes no information.
These ten entries are Lipschitz on the compact domain
and each has the same denominator bound after increasing
B in section 4 if necessary.

For a fixed observed gap, the nearby curve point is
unique, since the squared gap is a local coordinate.
More precisely the points on the curve supplied in
section 3 have gap within O(exp(−Q)) of the observed
one. Their parameters differ from its inverse image
by O(exp(−Q)). Hence two candidates with the same
observed gap have all ten entries within O(exp(−Q)).
Their rational entries must coincide by separation.

Equality of dot products gives an orthogonal map taking
the four normalized vectors to the other four. Indeed it
gives an isometry on their spans by taking equal linear
combinations, since the norm of each combination is the
same. Extend using orthonormal bases of the complements.
Thus the candidates agree up to the changes allowed in
the introduction. This finishes the count.

The argument also bounds rational points actually on the
arcs. At fixed distance from the reference start the bound
can still miss one rational point at every
larger height, and (1) alone never certifies convergence
for a particular input.

~~~sh
uv run pytest tests/test_b_euler_signature.py
~~~

## 6. No candidates at any fixed inverse power of the height

In fact for every fixed α > 0 and all sufficiently large Q,
the same finite method leaves **no** unresolved cases with

    |X−1/4| ≤ Q^(−α).

In particular this applies to starts approaching the reference
point at any prescribed inverse power of Q. The conclusion
is uniform over changing rational directions. The threshold
on Q can depend on α. The assertion concerns the energy
range of this note, including exact equality.

To prove it, the Taylor coefficients of the analytic
parametrization in section 1 belong to the fixed field
ℚ(λ) of degree four. Indeed N has rational Taylor coefficients
since the reference distances are rational. The matrix
inverses in the recursion and v₋ have entries in ℚ(λ).
Both squared observables are polynomial in the chart
positions with rational coefficients. The same field
therefore suffices for their Taylor series.

Choose a degree d and let m be the monomial count of
section 4. Put k = floor((m−1)/4). Among the polynomials
of degree at most d there is a nonzero polynomial P with
**integer** coefficients such that

    P(X(u),Y(u)) = O(uᵏ).

Indeed vanishing of the first k coefficients imposes at
most 4k rational linear equations on m unknowns. Clear
denominators in a nonzero solution. By section 2 the order
of this zero is finite, say j ≥ k. Since X′(0) = 1 the
function P(X,f(X)) also has order j at 1/4. For d large
there are positive constants c,C with

    c |X−1/4|ʲ ≤ |P(X,f(X))| ≤ C |X−1/4|ᵏ

in a fixed small interval about 1/4.

Take d large enough that α k > 2 B d, using the fixed
denominator exponent B of section 4. At a candidate in
the asserted range, (2) now gives

    |P(X,Y)| ≤ C Q^(−α k) + O_d(exp(−Q)) < Q^(−2Bd).

But the denominator divides the product of those of X
and Y each to power d. Thus P(X,Y) is exactly zero.
If X differs from 1/4 then |X−1/4| ≥ 1/(4 Qᴮ).
The lower bound of order j would then contradict (2)
for large Q. If X = 1/4 then Y = O(exp(−Q)) since
f(1/4) = 0. Rational separation gives Y = 0, which
means collinear positions and is decided in note 67.

This argument only needs a finite j for each fixed d.
It does not give a common radius independent of the input
height. A possible sequence of exceptional rational
points approaching the rotating start would have to do
so more slowly than every fixed inverse power of its height.
