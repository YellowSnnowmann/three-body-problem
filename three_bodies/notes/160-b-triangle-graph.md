# 160. A convergent velocity graph and seven units of clearance

For the planar mass and binding range of
[note 159](159-b-triangle-margin.md), here is a proposed
characterization at **every height**, including real data.
The stable velocity series of [note 136](136-b-elliptic-shape.md)
converges. Its equality at the start replaces the all-time
neighbourhood assumption of note 159. Clearance then needs
checking only through scaled time seven.

The graph involves two unknown real velocity components.
The coefficients are computable algebraic numbers for fixed
rational masses. We give an explicit geometric tail. The
condition is an equality of real numbers. Approximation
alone does not decide that equality on rational data.

I read [notes 79](79-b-high-binding.md), [80](80-b-triangle-spin.md), [82](82-b-quarter-turn.md),
136, [157](157-b-finite-velocities.md),
[158](158-b-triangle-refinement.md) and 159. No external paper
is used. The fixed point, convergence, reconstruction and
bounds are by hand. The scalar coordinate identities are in
[chemlean](../b_elliptic_shape.chem.py) with the joins of
note 136. [The time test](../b_triangle_refine.py) is separate.
It does not evaluate this series.

## 1. The conditions at launch

Use the floor as length unit and the time unit of note 80.
Reflect to positive spin. Zero spin cannot survive by note 82.
Use the equilateral reference ξ of the same orientation as
the initial triangle. Collinear positions cannot survive by
note 80 section 1. In the complex mass inner product write

    Q = r exp(iφ)(ξ+w),      w orthogonal to ξ,
    u = dr/dt,    h = r² dφ/dt,    X = h²/r−1,    Y = h u,
    p = dw/dφ.

Use real orthonormal axes in the two-dimensional shape space.
All coordinates here are evaluated at the launch unless a
time argument is given. The conditions are

1. The coordinates are defined, h > 0, and
   max(|h−1|, |(X,Y)|, |w|) ≤ 10⁻³⁵.
2. In the formal notation of note 136, p = g(X,Y,w) exactly.
3. All distances are at least one through scaled time seven.

The claim is that these conditions are necessary and sufficient
to stay above the weak floor forever. In this range that also
bounds the diameter by note 79.

For necessity of the first condition, note 80 gives
|r−1| ≤ 10δ and r |w| ≤ 1000δ. At each time the pair velocity
in inertial axes differs from the quarter turn of its position
by at most 600δ by note 158 section 1. The mass norm obeys
the same bound by the weighted sums of squares. Project onto
the common component to get |u|, |h/r−r| ≤ 600δ, so
|h−1| < 700δ and |(X,Y)| ≤ 3000δ. This works on the whole
future for a survivor.

## 2. A contraction on the half line

Write θ = φ − φ(0) and use primes for θ derivatives. Put
c = (X,Y), b = p−T w, where T and the quarter turn J are
as in note 159. Use the letters D,I,U of note 136 for the
common and shape accelerations at ξ+w, and Bₛ of note 80.
The equations of note 136 become

    c′ = J c + f,      w′ = T w + b,      b′ = V b + F,
    V = −2J−T,          p = T w + b,
    f = (2I, 1+D+Y I/(1+X)),
    F = (U − D w − I Jw − I p)/(1+X) − 3 Bₛ w.

Indeed the linear stable graph gives T²+2JT = 3 Bₛ. Both
nonlinear functions vanish to second order. The first depends
quadratically or higher on shape. Every term of F contains a
shape variable.

The estimates below use complexified real coordinates and
Euclidean norms, with the same real axes. For 0 < R ≤ 10⁻¹⁴
use the closed ball of radius R of continuous functions on
θ ≥ 0 with norm

    sup max(|c|, exp(θ/8) |w|, 100 exp(θ/8) |b|).

This is complete by rescaling to bounded continuous functions.
For two elements of this ball at norm distance d, let a prefix
Δ denote their difference and set q = exp(−θ/8). We use

    |Δf| ≤ 10⁷ R d q²,        |ΔF| ≤ 10⁷ R d q.                   (1)

Here are bounds to check the constants. Over |w| ≤ 10⁻⁶,
each complex pair displacement has norm ≤ √10 |w|. As in
note 158 section 2 the pair force has second derivative norm
at most 30 there. The body forces are weighted means with sum
of absolute mass fractions at most one, so their second
derivatives in two unit shape directions have norm ≤ 300
per body. Taking differences and the weighted pair norm
gives at most 600. Thus each of the remainders

    D+1,       I,       U−(−Id+3Bₛ)w

has norm ≤ 1000 |w|² and derivative norm ≤ 1000 |w|.
For the difference estimates use |w| ≤ Rq, |Δw| ≤ d q,
|p| ≤ 3 Rq and |Δp| ≤ 3 d q. In F first combine the numerator
after subtracting 3 Bₛ w to obtain

    U−(−Id+3Bₛ)w − (D+1)w − I(Jw+p) − 3X Bₛ w.

The reciprocal of 1+X is bounded by two and its difference
by 4d. The product rule for differences now gives (1).

By note 159 section 2, ‖exp(T t)‖ ≤ 2 exp(−t/2) for t ≥ 0.
The same bound holds for exp(−V t), since if T = −α Id−J+S
then −V = −α Id+J+S has the same symmetric part and the
opposite skew part. In fact −V = Tᵀ.

For given c₀,w₀ of norms ≤ R/4 take as the three new functions

    exp(Jθ) c₀ + ∫₀^θ exp(J(θ−s)) f(s) ds,
    exp(Tθ) w₀ + ∫₀^θ exp(T(θ−s)) b(s) ds,
    −∫_θ^∞ exp(V(θ−s)) F(s) ds.

All integrands use the old functions. The integral parts have
Lipschitz constants in the respective weighted norms at most

    4 · 10⁷ R,        2 / (100 · (1/2−1/8)),
    200 · 10⁷ R / (1/2+1/8).

Each is below .06. They vanish on the zero function and the
free terms have norm at most R/2. Thus there is one fixed
point in the ball by geometric iteration. It solves the
differential equations, and smaller admissible balls give
the same answer by uniqueness.

## 3. Why this is the formal graph

Set g* = T w₀ + b(0) using the fixed point. For R = 10⁻¹⁴
it is holomorphic on max(|c₀|,|w₀|) < R/4. Each iterate from
zero is holomorphic at each finite θ, by the uniform tail
estimate for the last integral, and the convergence is uniform.
The value at zero is zero, its derivative is T on w and zero
on c by the quadratic remainders.

Starting in a much smaller ball, translate the solution by
any positive time. The translated functions still satisfy
the integral equations with the translated initial c,w.
Their weighted norm can only decrease. In the large ball
these initial values are within the allowed quarter radius,
so uniqueness gives p(θ) = g*(c(θ),w(θ)). Differentiating at
zero gives tangency. By the uniqueness recursion of note 136
section 2, g* has exactly the Taylor series g in the question.

On max(|c|,|w|) ≤ 10⁻³⁵ a bound for the tail starting with
homogeneous degree j is

    10⁻¹⁴ (10⁻²⁰)ʲ / (1−10⁻²⁰).                                  (2)

Indeed on the closed ball of parameter radius 10⁻¹⁵ the
fixed point bound gives |g*| ≤ 10⁻¹⁴. Apply Cauchy's estimate
along the complex line scaling all arguments simultaneously.
This is a bound for the entire series tail, independent of
the height of a particular launch.

## 4. Necessity and sufficiency

For a survivor, note 159 section 1 gives (2) and (3) there.
In its notation call the two shape coordinates a and b₀,
so that

    a = r w,       b₀ = u w + (h/r)p + (h/r−r) Jw.

Thus |w|, |p| are each at most twice |(a,b₀)|. By (3) there
and θ ≤ 2t, their norms multiplied by exp(θ/8) are bounded
by 4096 · 5 · 1000δ. The function b = p−Tw satisfies the
corresponding estimate with an extra factor four. Together
with the common estimate of section 1 this puts the functions
inside our ball of radius 10⁻¹⁴. The variation of constants
equations apply. In the last one the terminal term vanishes by
the exponential bound on exp(−V t). Uniqueness proves condition 2.

Conversely assume the three launch conditions. Take R = 10⁻³³.
The solution given by section 2 has exactly the required initial
c,w,p. Reconstruct h by

    h′ = h I/(1+X),       r = h²/(1+X),       dt/dθ = r²/h.

These equations give |log(h/h(0))| ≤ 8000 R² since
|I| ≤ 1000 R² exp(−θ/4) and |1+X| > 1/2. In particular |h−1| < R and |r−1| ≤ 5R.
The time rate is between 1/2 and two for real data, so the
whole forward half line is covered. To check reconstruction,
logarithmically differentiate r to get r′/r = Y/(1+X),
so dr/dt = Y/h. The Y equation gives d²r/dt² = h²/r³ + D/r².
The h and p equations now give the transverse common and
shape accelerations by the calculation in note 136 section 1.
The resulting orbit has positive gaps throughout by the
smallness of r−1 and w. It is the physical orbit by uniqueness
of the initial value problem.

In particular |dr/dt| ≤ 2R, |dφ/dt−1| ≤ 20R, and the two
shape coordinates a,b₀ above have combined norm ≤ 10R.
This proves the all-time condition (2) of note 159. Seven
time units include one revolution by that note. The third
launch condition therefore gives the floor for all time.

The first condition and truncated series with (2) provide
tests for failure of equality using algebraic arithmetic on
rational data. The two real equalities themselves are still
unresolved in general. Even a decision of them in this band
would leave distant excursions and other masses in Leaf B.

## 5. Cost and an effective use of the series

For fixed rational masses the truncation needed for b bits of
absolute accuracy on the above launch domain can be computed
in polynomial time in b and the input bit length. This is an
algorithmic consequence of (2), not a timing estimate for the
separate integration test. Take j = b+1. The recurrence of
note 136 section 2 at each order has polynomial matrix size
since there are just four arguments. Here are details about
bit length, since formal solvability alone need not control it.

Use a fixed number field containing the axes and T. Work with
the graph correction B(c,w) = g(c,w)−T w of order two. Let
z = (c,w) and A = diag(J,T). At degree n apply the inverse of

    P ↦ (dP) A z − V P

to the degree n part of

    F(c,w,B) − (dB) (f(c,w), B).

These inverses through order j have entries with rational
coordinates of polynomial bit length by the determinant bound,
expanding over a fixed rational basis. Indeed the matrices
before inversion have polynomial size and entries of bit length
O(log(j+2)) up to fixed constants. The same polynomial bit
bound holds for the fixed field coefficients of f,F through
degree j by geometric and binomial expansion of the denominators.
For a pair force the squared length has constant one and degree
two in w. A binomial coefficient of order i costs at most the
denominator of the exponent to power i times i! as clearing.
Products of the fixed shape coefficients cost at most a common
integer to power O(j) as clearing and grow at most exponentially
under each embedding.

Choose a common integer Dⱼ clearing all these data, including
the fixed field multiplication table. Its bit length is still
polynomial since the list has polynomial length. In an expanded
recursion tree for an order n coefficient of B, give each node
of order k weight k−1. The sum of child weights is at most the
parent weight, with a loss of at least one except for a
binary product. Indeed F has total order at least two
before substitution of B. A derivative of B times a term of f
costs one order in differentiation and gains at least two. A
derivative of B times B of orders r,s gives order r+s−1 with
child weights summing to r+s−2. In this last case the sum
equals the parent weight. But it has two children of positive
weight. Thus there are at most n−1 nodes of strict loss, including
leaves, and at most n−2 binary nodes of no loss. In this system
F is at most linear in B. Each node uses boundedly many field
multiplications, a matrix entry and an integer factor at most j.
After expanding matrix products and polynomial coefficients
into sums, each node has polynomially many index choices. All
products therefore have a common clearing Dⱼ to power O(j)
and the sum has polynomial bit length. This gives the bit
bound for computing the coefficient arrays by degree without
building the trees.

On rational input, evaluation adds only a bounded number of
square roots and arithmetic operations to obtain the arguments.
A common clearing for them to power j suffices. The algebraic
values can be enclosed by rational intervals to the required
precision in polynomial time. For example approximate each
argument and fixed basis entry by b plus a polynomial number
of guard bits. The polynomial coefficient heights just proved,
the polynomial number of monomials and the product difference
formula bound the loss. In computing the arguments themselves
every nonzero divisor or radicand has an inverse at most
exponential in the input bit length by the norm argument of
note 136. This suffices for integer square root enclosures.

For fixed B in the height promise of note 157 one can also
make the equations on each three reduced entries in its
section 2 effective, including a threshold on δ. Use the
launch bounds of section 1 as necessary preliminary tests.
In particular take max(|c|,|w|) ≤ 3000δ. In (2) the ratio
10⁻²⁰ may then be replaced by 3 · 10¹⁸ δ, by the same
one-variable Cauchy estimate. Given a finite list of preceding
relations, search the finite jet systems of note 157 at increasing
degree l with order j = N l for an integer N larger than the
computable height exponent in note 136 equation (6). The
dimension proof there and in note 157 guarantees termination
at the successive stages of five, four and three entries.
Retain the polynomial multipliers witnessing membership modulo
order j, truncating the multipliers themselves below j.

At a survivor the previous relations hold exactly, so replacing
g by its truncation in them costs at most a computable constant
times δʲ by the tail bound and polynomial differences. All
discarded high degree terms of the finite polynomial identity
are bounded the same way by summing absolute coefficient bounds.
Thus there is an explicit upper bound C δʲ for the new polynomial
on survivors. Comparing with the norm lower bound gives a
positive threshold since the order exponent is strictly larger.
Decreasing the threshold at each of the finitely many stages
suffices. These constructions do not give small degrees in
practice. A nonzero polynomial at the input can certify a strict
hit below the threshold. Vanishing does not prove survival.
