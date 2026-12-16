# 35. No low-degree trap through any of the 195 starts

For each start in the [original sample](../data/what_staying_needs.csv),
suppose a set J of relative positions and velocities contains
the start and is forward invariant, with compact collision-free
closure. Then it cannot be given by a finite Boolean combination
of polynomial sign tests of total degree at most

* **six** for any of the 30 planar starts,
* **four** for any of the 165 spatial starts.

Coefficients can be arbitrary real numbers and can depend on
the start. The same result holds if the tests are only meant
to describe J on the specified angular momentum level. The
sample includes starts later settled by other means.

This proposed result uses the hand proofs of [note 33](33-b-algebraic-boundaries.md)
and [note 34](34-b-no-polynomial-region.md). Other hand joins are
the Newton recurrence, reduction of algebraic numbers, digit
bounds, rank argument and passage from a trajectory to a relative
neighbourhood. [b_orbit_jets](../b_orbit_jets.py) and
[b_polynomial_rank](../b_polynomial_rank.py) do the finite
computations in Python. [b_orbit_identities](../b_orbit_identities.totum.py)
checks the component equations, centre moment identity and
inverse-cube derivative. No external papers are used here.

## 1. What is computed

Use the numbers in the sample with [draw](../any_start_map.py)
and seed `litmas`. Floats choose the original fractions. Once
chosen, the inputs and the entire rank calculation are exact.
Only the number column is used. Run from the repository root,
adjusting the worker count to suit the machine.

~~~sh
uv run python three_bodies/b_polynomial_rank.py --jobs 24
~~~

The output was

~~~text
2D: 30 starts, degree 6, rank 2508
3D: 165 starts, degree 4, rank 1550
primes: 1559 to 3011
~~~

For each start let Y be the entries of the two relative positions
q₂,q₃ measured from body 1 and the two relative velocities.
Let b be the degree above. Make one column for each monomial in
Y of degree ≤ b, including the constant. In that column put the
Taylor coefficients in time along the Newtonian motion, starting
with order zero. Work up to order 2510 for d = 2 and 1552 for
d = 3. There is no evaluation at positive time and no claim about
the size of a time step.

The program checks that the angular momentum L₀ at the start
is nonzero. It uses the identity obtained by expanding

    (Σ m_i) L₀ = Σ_(i<j) m_i m_j (x_j−x_i) ∧ (v_j−v_i).

Here the x_i,v_i can include centre translation and drift.

## 2. Rank lost to angular momentum

The number of monomials is 3003 in the plane and 1820 in space.
The equations L−L₀ = 0 give relations on the columns because
angular momentum is constant. We can count independent relations
in the coordinates of note 33. The change from Y is an invertible
linear transformation, hence an isomorphism on the space of
polynomials through degree b.

Use a monomial order comparing total degree first, then a weight,
then lexicographic order. In the plane take any leading monomial
of the single angular momentum equation in this order. In space
we can arrange that the three leading monomials are

    X_y1 V_z1,     X_z1 V_x1,     X_x2 V_y2.

Here the letter denotes a physical component and the digit
the column. Give the four variables in the first two monomials
weight 2 each, the two variables in the last monomial weight 3
each and the other variables weight zero. In the sum of the two
cross products the displayed terms win in their respective
components.

Every monomial through degree b divisible by any of these leading
monomials is therefore the leading term of an equation, obtained
by multiplying one angular equation by a monomial. Choose just
one equation per such term. These equations are independent by
their distinct leading terms. With a = d(d−1)/2 the number of
monomials left is

    R = Σ_(0 ≤ j ≤ min(a,⌊b/2⌋)) (−1)^j binom(a,j) binom(4d+b−2j,b−2j).

This is inclusion-exclusion since the leading monomials have
disjoint variables. Thus R is an upper bound on rank. It gives
2508 and 1550 respectively. If the actual rank reaches R, the
chosen equations span the **entire real kernel**. In particular,
any polynomial through degree b vanishing on an initial trajectory
arc must vanish everywhere on L = L₀.

## 3. Taylor coefficients and reduction

For each pair i < j take u = x_j−x_i, W = u·u, f = W^(−3/2)
and F_ij = u f. With G = 1, Newton's equations by subtraction give

    q₂'' = −(m₁+m₂) F₁₂ + m₃ (F₂₃−F₁₃),
    q₃'' = −(m₁+m₃) F₁₃ − m₂ (F₁₂+F₂₃).

Use ordinary power series coefficients. At order n take dot
products by convolution, then for n ≥ 1 use 2W f' = −3W' f to get

    f_n = −Σ_(i=1..n) (2n+i) W_i f_(n−i) / (2n W₀).

Convolve for F. Divide acceleration coefficient n by (n+1)(n+2)
to obtain position coefficient n+2. Velocity coefficient n is
(n+1) times position coefficient n+1. The starting f₀ is the
inverse cube of the positive distance.

Only the three square roots of the rational W₀ values need to
be adjoined. The program searches for a prime p congruent to
3 modulo 4 above the final order plus one. It verifies primality
by trial division and avoids all zero input denominators and
zero initial squared distances modulo p. For each reduced W₀
it tries W₀^((p+1)/4), verifies the square and tries both signs.
For every nonempty subset of the three radicands whose product
is a square in the rationals, it requires that the corresponding
product of chosen roots equal the reduction of the **positive**
rational square root.

To see sufficiency, choose a maximal independent subset of the
square classes over the rationals. Products of their roots form
a field basis by the argument of note 33 section 1. The ring
generated by these roots over rationals with denominators prime
to p therefore has just the individual squaring relations.
Every remaining root is a positive rational square root of a
subset product divided by a product of basis roots. All factors
in that denominator are units after reduction. The subset checks
give exactly those same expressions modulo p. Every division
in the recurrence is also by a unit. This defines a homomorphism
on the ring used for the Taylor entries. A nonzero minor after
reduction proves a nonzero minor over the reals. A deficient
rank after reduction would be inconclusive.

## 4. Packing and elimination

For N Taylor coefficients choose a power of 256 larger than
p + N p² as digit base. Store the coefficient of index i in
digit i, with index zero least significant. Multiplication of
two packed series with digits reduced modulo p gives ordinary
convolution, since no digit sum exceeds N(p−1)². Keep the first
N digits and reduce each modulo p before another multiplication.

Gaussian elimination proceeds by columns. The first nonzero
entry without a pivot gives a new pivot column, reduced digit
by digit, multiplied by the inverse of its leading entry and
reduced again. To eliminate a residue e against a normalized
pivot, add p−e copies of that pivot and discard the low digit.
Each retained digit receives at most N additions of products
of reduced digits without a carry. Thus the integer operations
implement field elimination. The tests compare small examples
with ordinary convolution and matrix elimination.

## 5. A sign description would give relative interior

At each of the 195 starts the modular rank reaches R. Consider
a proposed finite list of tests. Each tested polynomial either
vanishes on the entire angular momentum level or has a first
nonzero Taylor coefficient within the computed range. In the
latter case it is nonzero throughout a sufficiently short open
time interval right after the start. Use one interval for the
whole finite list. At a time inside it all signs are locally
constant on the angular momentum level. Since J contains the
motion there, it contains a relative neighbourhood. This
contradicts section 4 of note 34.

A separate equality fixing energy could change this argument.
Energy involves inverse distances, and polynomial signs obtained
by clearing their square roots may exceed b. [Note 36](36-b-any-degree.md)
gives a general exceptional-set result at arbitrary fixed degree.
It does not locate the 195 points with respect to those higher
degree exceptions. Neither result decides the long-time outcome
of an individual unresolved start.
