# 70. A finite Taylor test for the exceptional motion

We can replace the long wait in [note 69](69-b-critical-points.md)
by a finite expansion calculated in a field of degree four.
It uses the given start alone. Its only possible inconclusive
answer within the low and critical region of
[note 67](67-b-euler-cone.md) is on the critical level.

For order n the output is a certified exit, the Kepler
case or **undecided**. The latter requires matching eleven
measurements on the stable curve within the error below.
The error decreases geometrically, independently of how
long a candidate follows the rotating line. Every point
off that curve in the stated region gets a decision at
finite order. Passing all orders still does not give a
stopping rule for a point on the curve.

I read notes 67, 69, the projector calculations of
[note 65](65-b-euler-exit.md) and the estimate through the
two exits in [note 66](66-b-euler-space.md).
[b_euler_arc](../b_euler_arc.py) uses the arithmetic of
[b_euler_field](../b_euler_field.py) and
[b_euler_series](../b_euler_series.py).
[b_euler_coeff](../b_euler_coeff.chem.py) checks the
resolvent, radial and area identities. The convergence
bounds, equations of motion, interpretation of the series,
joins to the force projection and the two exits are by
hand. No external paper is used.

## 1. An explicit disc of convergence

Use the six planar variables of note 69 in order
(d,P,x,y,p,q). Here D will denote the mass-mode
eigenvalue 60224/27675. Write the equations as

    F(Z) = A Z + N(Z),          N(0) = 0,     N′(0) = 0.

These are equations in the rotating frame of note 67,
where the first two variables form an oscillator at the
linear level. The shape components are the last four.

In the complex polydisc of radius 1/1000 the analytic
branch of N has maximum component less than 1000. Here
are details. Each pair difference starts at (a,0) with
.5 ≤ a ≤ 1.5 using the index order. Each component
of its change is at most .0025 in modulus. The bilinear
square differs from a² by at most 2a·.0025+2·.0025²,
less than .011 a². The positive square root therefore
extends and has modulus above .49. Each force component
per body is bounded by 1.1·1.51/.49³. Projection onto
either mode costs at most a factor three. In the chart

    r = 1+d,       v = p−y,      t = q+x,
    j = (1−η(x t−y v))/r,       Ω = j/r

are bounded by two in modulus. Substitution in (3) of
note 67 and subtraction of the linear part give the
stated bound. Multivariable Cauchy bounds each Taylor
coefficient of total degree k by 1000·1000ᵏ.

Construct Z(u) as in note 69. Use the series norm
Σ |Zⱼ| hʲ for h = 10⁻¹⁷, taking maximum component in
each coefficient. The inverse matrices

    (−jλ Id − A)⁻¹,          j ≥ 2,

have norm below 100. Integrate −exp(−jλt) exp(−At)
from zero to infinity and use the backward propagator
bound 100 exp(λt) from the same projectors as in note 65.
On the series ball of radius 3h, the substitution followed
by coefficient inversion costs at most

    10⁵ Σ_{k≥2} (6000·3h)ᵏ < h

since there are at most 6ᵏ monomials of degree k. Its
Lipschitz constant is bounded by the derivative of
10⁵ Σ_{k≥2} (6000 t)ᵏ at t = 3h, below 1/100.
The prescribed first term u v₋ has norm below 2h.
Thus the fixed point exists with the stated bound 3h.

This parametrization covers every possible decaying
solution that reaches the optional test in the code.
Indeed the initial state has norm at most 2·10⁻⁴⁰.
Its coordinate b from note 67 is at most 26·10⁻⁴⁰
in magnitude. On |u| ≤ 10⁻³¹ the higher order tail in
b(u) is bounded by 13·3h (|u|/h)². At the two ends,
b(u) therefore takes opposite signs with magnitude above
10⁻³². The entire interval describes decaying solutions
inside the domain of note 67, since the state norm there
is at most 3·10⁻³¹ and decreases in its **upper bound**
as u is multiplied by exp(−λ time). Equality of the initial
b values implies equality of the states by note 67 section 4.

## 2. The change of parameter

Let X be the normalized squared gap of bodies 1 and 2
as in note 69, with indices from zero. Put

    z = X−1/4 = (r/2+x)² + y² − 1/4 = u + O(u²),
    S = h/100 = 10⁻¹⁹.

On |u| ≤ h we have |z| ≤ 4h from the series norm.
The higher order part z−u has modulus at most

    4h Σ_{k≥2} (|u|/h)ᵏ.

On |u| ≤ 2S this is below S and its derivative has
modulus below 1/4, by differentiating the majorant.
Thus for every |z| ≤ S there is a unique inverse in
that smaller disc by iterating u ↦ z−(z(u)−u), starting
at zero. The inverse is analytic in the open disc by
uniform convergence or implicit differentiation. It
agrees with the branch needed in section 1.

The eleven observables are the squared area of the
parallelogram and the ten ordinary dot products of the
four normalized planar vectors

    (r,0),       (x,y),       (P,j),       (v,t).

Write g = w₁−w₀ in note 67's notation. The squared
area equals [(1−g/2) r y]² by the two gap expressions.
On the inverse disc these eleven functions have modulus
below 100, immediately from the same chart bounds.
Consequently, if |z| ≤ S/2, the error of each order n
Taylor polynomial in z is at most

    200 (|z|/S)^(n+1).                                             (1)

This applies throughout the optional check of the code,
since |z| there is at most 10⁻³⁸ by the initial chart
bound. For mixed entries apply t ↦ t|t| to both ends
of the **real** interval obtained from (1). This increasing
function gives exactly the convention of
[b_euler_signature](../b_euler_signature.py). It is applied
after Taylor evaluation, so it requires no analyticity
at zero.

## 3. Computing and testing the series

Use exact coefficients in ℚ(λ), reducing products by
the quartic of note 65. Arithmetic, including comparisons
at its positive root, uses fractions. For order j ≥ 2
evaluate F on the state series through order j−1, with
the next coefficient set to zero. Its j-th coefficient
is the known right hand side. Solve

    (τ Id − A) dⱼ = (a,b,c,d,e,f),       τ = −jλ.

The first two components of dⱼ are (b+τ a)/(1+τ²)
and τ times this value minus a. For the last four
components (X,Y,P,Q), eliminate P = τ X−c and Q = τ Y−d.
This gives

    (τ²−1−2D) X − 2τ Y = e + τ c − 2d,
    2τ X + (τ²−1+D) Y  = f + τ d + 2c.

The determinant does not vanish by section 1. The tests
substitute the coefficients back into the original field
and independently form the energy from the kinetic terms
and three reciprocal distances. The first through sixth
coefficients of the energy vanish exactly. Finally invert
the unit-slope series for z and substitute into each
observable.

If any one interval excludes the measured value, the
motion cannot decay. Note 67 then proves escape for
positive x and a strict hit for negative x. The code
calls this test only after the size, scale, energy and
planarity checks of that note. In particular the negation
of decay would not suffice on the higher energy side.

Conversely suppose the input passes the optional check
at every order. Taking limits forces every dot product
to agree exactly with the curve point indexed by z.
The signed square convention is injective. Equality of the
Gram data gives equality up to an orthogonal change as in
note 69. Thus the same normalized motion applies, with the
same safety margins. The curve point used in this converse
indeed has |u| ≤ 10⁻³¹, since |z| ≤ 10⁻³⁸ and the inverse
derivative has norm below two.

## 4. Cost and coverage on the rational inputs

Take the height convention of note 69 and let H be the bit
length of Q. Use n = H². This is an asymptotic prescription,
not the default order in the sample code. The tail in (1)
is then smaller than any fixed inverse power of Q as Q
increases. Thus the conclusions of note 69 hold for this
algorithm too. In detail, the area test gives (2) there
with the new error. The determinant and interpolation
proofs for each fixed ε only compare that error with
fixed powers of Q. The Gram tests give the necessary
closeness in section 5 directly, including for mixed
entries since signed squaring is Lipschitz on this bounded
interval. The high-contact polynomial in section 6 also
compares only with fixed powers at each fixed α.

The finite test can be made with **polynomially many bit
operations in H**. We give the arithmetic details because
the number of actual revolutions before exit has no such
bound in the argument.

* The energy comparison at irrational gaps needs only
  O(H) fractional bits. Each nonzero comparison value
  is a sum of a bounded number of rational multiples of
  square roots of rationals of height at most a fixed
  power of Q. Its product over distinct field embeddings
  is nonzero rational with denominator bounded by another
  fixed power. Indeed use a maximal independent set of
  the square classes, of size at most three. Replace the
  dependent radicals by rational multiples of their products.
  The rational multipliers have polynomial height by squaring.
  The product over sign choices then uses a bounded number
  of operations and has rational coefficients after the
  squares are taken out. Every other factor is bounded by
  a fixed power too. Thus a nonzero absolute value is at
  least an inverse power. The zero case was addressed
  in note 67. This justifies doubling precision to a
  strict sign with polynomial cost.
* For the series, multiplication in the fixed field costs
  a bounded number of rational operations. The coefficients
  of degree k of F in the six chart variables have a
  common denominator dividing C^(k+1) and magnitudes at
  most C^(k+1) for a fixed integer C large enough. Indeed
  expand the rational denominators about their nonzero
  rational constant terms. The inverse cubes of distances
  use the binomial series of exponent −3/2 on a quadratic
  polynomial with zero constant term after removing the
  constant distance. The binomial coefficient at order i
  is (−1)ⁱ(2i+1) binom(2i,i)/4ⁱ. All other denominators
  are fixed. The size bound also follows from section 1.
* In the power basis of the field, the inverse matrix at
  degree j has entries of height bounded by a fixed power
  of 2+j, by the fixed-size inverse formula over the
  rationals. Let Bⱼ be a common denominator with this
  bound. Fully expand a coefficient of order k in the
  recursion as a sum over ordered trees. Each leaf uses
  the first vector, and each internal vertex multiplies
  at least two lower coefficients with a Taylor coefficient
  of N and an inverse matrix. There are k leaves, fewer
  than k internal vertices and fewer than 2k edges. Thus
  denominators divide

      C₁^(C₂ k) (B₂ B₃ ... Bₖ)ᵏ

  for fixed integers C₁,C₂, including the fixed costs of
  field multiplication. The terms have logarithmic size
  O(k log(2+k)) above one by the same product estimate.
  There are at most exponentially many labelled trees,
  by recording the traversals and component labels at
  each edge. Thus the bit lengths are polynomial in k.
  This argument is for bounding sizes only. The algorithm
  uses convolutions, without enumerating trees.
* All subsequent series operations have the same polynomial
  bit bound. For example through order n take the common
  denominator of the chart coefficients and the fixed
  constants. For products contributing to a coefficient,
  at most n nonconstant factors occur. Reciprocal and root
  recursions divide only by fixed nonzero constants here.
  For reversion of a unit-slope series the higher terms
  again expand as trees with at most n leaves and no unary
  internal vertices. This uses at most a linear number of
  factors from the input series per term. These estimates
  bound partial sums as well and apply with reduced fractions.
  Evaluation uses a rational of O(H) bits. Comparing a
  nonzero cubic at λ by bisection takes polynomially many
  bits by the determinant argument of note 65 (4) applied
  to its four coefficients.

The number of truncated operations is polynomial in n.
Use iterative loops over degrees if necessary to avoid a
language recursion limit. No bound here says what order
suffices at an arbitrary input. In particular the algorithm
with n = H² is allowed to return undecided in the small
exceptional set just counted.

~~~sh
uv run pytest tests/test_b_euler_arc.py tests/test_b_euler_field.py tests/test_b_euler_series.py
uv run chemlean --evidence three_bodies/b_euler_coeff.chem.py
~~~

## 5. Two planar starts that need the extra test

[b_planar_critical](../b_planar_critical.py) constructs
two noncollinear rational examples at exact equality. The
positions and velocities are chosen so x p < 0 in the
normalized chart. Thus neither the shape sign alone in
note 67 nor a nonzero height out of the plane can settle
them. For both, the squared area fails the order-four
interval. We give the construction so the large fractions
need not be copied.

In the calculation units, before the final scaling,
take a triangle with vertices 0, (1,0) and

    v (1−u²,2u) / [(v−u)(1+uv)],
    u = 10⁻⁴⁶,     v = (3 + h·10⁻⁴³)u.

Here h = 1 for a hit and h = −2 for clear escape.
The two sides from the first and second vertices have
lengths v(1+u²) and u(1+v²) divided by the same
denominator, by squaring. Let B be the positive potential
sum of this triangle. Use its mode positions X,W as in
note 67, writing planar vectors as complex numbers. Put

    m = |X|² + η |W|²,        ρ = B/I,         T = ρ²−1/m.

Multiply the positions by ρ. Take mode velocities (V,U)
equal to the following vector divided by ρ,

    (i/m + p)(X,W) + (t+i k)(−η conjugate(W),conjugate(X)).

The second vector is orthogonal to the first mode direction
in the complex inner product of weights 1,η, and has squared
norm η m. Taking the imaginary part against the positions
gives spin I. The energy equation at −I/2 becomes

    m p² + η m (t²+k²) = T.

Write T/(ηm) = N/D in lowest terms and η = a/b likewise.
Choose an integer C, take p = a C / D and represent
ND−ab C² as the sum of two integer squares. Dividing
these integers by D gives t,k with signs chosen to point
initially towards the rotating shape. The generator checks
the square identities directly, so it needs no assumption
about prime numbers. Apply the final factors 1/484 and
22 to positions and velocities as in note 65.

The tests verify critical energy by exact comparison, including
the rational distances. The original test returns undecided
and the series test settles both. In particular the sign of
the radial shape velocity initially can point towards the
rotating line even when a permanent exit is inevitable.

~~~sh
uv run pytest tests/test_b_planar_critical.py
~~~
