# 138. A finite test to any number of bits near the rotating line

For the three unequal masses and floor 1/1000 of
[note 65](65-b-euler-exit.md), here are two implementations
in [b_euler_refine](../b_euler_refine.py).

* For **all planar and spatial rational inputs** passing the
  geometric tests of [note 67](67-b-euler-cone.md), including
  both sides of the critical energy, `refine_rows(rows,bits)`
  returns a local decision or proves |A₀| ≤ 2^(−bits).
  A₀ is the initial signed difference from the graph of
  [note 68](68-b-stay-graph.md) in its normalized coordinates.
  Its sign separates strict hit from permanent safe escape.
  Zero gives STAY.
* For the elliptic family of [note 113](113-b-euler-phase.md)
  section 5, `refine(e,t,h,s,bits)` returns a strict hit,
  permanent safe escape, or proves |s−F(e,t,h)| ≤ 2^(−bits)
  for the actual separating slope. It does this on a single
  trial slope, even if that slope is on the graph.

Both tests return None for the indicated bound alone.
The time in bit operations is polynomial in the length of
the rational input and the **requested number of bits**.
For [note 137](137-b-moving-amplitude.md) this gives a
polynomial time hit or escape decision on the stated promise
for sufficiently large H, without knowing the exponent K.
There is no decision of equality for arbitrary input here.

I read notes 65, [66](66-b-euler-space.md), 67, 68, 113,
[114](114-b-phase-reversal.md) and 137. No outside source
is used. [Chemlean](../b_euler_refine.chem.py) checks scalar
derivatives and spin substitutions. The coordinate changes,
series enclosures, transport, bounds on the graph, meaning
of the exits and complexity argument are by hand. These
depend on the earlier exit certificates in notes 65–68.

## 1. Coordinates and equations

Use the column vectors ξ,w, their squared mass norms I,J
and η = J/I of note 67. Undo the physical scaling as there.
In the common and shape components X,W,V,U of the positions
and velocities set

    A = X × V + η W × U,      σ = |A|,
    H = X − A (A·X)/σ².

Use the geometric conditions of note 67 section 1 with
its spin scale denoted here by σ. They use rational
squares only and guarantee initial size ρ ≤ 10⁻³⁹.
Divide positions by σ², multiply velocities by σ and
take components in the axes along H, A × H, A in that
order, each normalized. Thus the common and shape
positions, then velocities, read

    (1+d,0,Z), (x,y,z), (P,j,K), (p−y,q+x,k).

Each component before the additions is a signed square
root of a nonnegative rational. Integer square roots
after scaling give dyadic approximations with any prescribed
absolute error in [the chart](../b_euler_chart.py). The
geometric tests precede rounding. In the phase family use
the exact formulas of note 113 directly, with σ = 1.

Write R for maximum norm in the ten variables

    Y = (d,P,x,y,p,q,Z,K,z,k).

The last four can be omitted in the plane. With r = 1+d
set j = (1−η(x(q+x)−y(p−y)))/r and Ω = j/r. For each pair
i < l put a = ξ_l−ξᵢ, b = w_l−wᵢ and

    Δ = (a r + b x, b y, a Z + b z).

Add −mᵢ m_l Δ/(Δ·Δ)^(3/2) times a/I to the common force
C and times b/J to the shape force S. This is the mass
orthogonal projection of the pair's two accelerations.
In scaled time the equations of note 67 give

    d′ = P,                  P′ = C₁ + j Ω,
    x′ = p + (Ω−1)y,         y′ = q − (Ω−1)x,
    p′ = S₁ + x + 2q + (Ω−1)q,
    q′ = S₂ + y − 2p − (Ω−1)p,
    Z′ = K,  K′ = C₃,        z′ = k,  k′ = S₃.

These equations extend to nearby variables even if a
rounded state no longer satisfies both transverse spin
equations. We use the physical interpretation only for
the true solution.

## 2. A complex time disc for one step

Take any initial point with R ≤ 10⁻³⁶. We claim that
the solution through it is analytic on the complex time
disc of radius 16 with norm at most 10⁻¹⁵. The dot product
in the force here is bilinear. Throughout R ≤ .01 each
squared distance differs from a² by less than .12 a²,
using .5 ≤ a ≤ 1.5, |b| ≤ 1, |Δ₁−a| ≤ .025 and the
other two entries bounded by .01 and .025 respectively.
Indeed twice .025/.5 plus the three squared errors
divided by .5² is below .12. Use the inverse cube branch
given by the binomial expansion. Its modulus is below
10. All field components have modulus below 10⁴ by
I > .19, J > .009, sum of pair mass products below one,
|j|, |Ω| < 2. The constant term vanishes. For the linear
part B, the nonlinear remainder therefore obeys

    |Y′−B Y| ≤ 2·10⁸ R²       for R ≤ 10⁻¹⁵

by Cauchy's estimate along the ray from zero.

The horizontal shape block of B is A_D in note 65,
with norm below 8, four simple eigenvalues of magnitude
below 2 and mutual gaps above one. Each spectral projector
is bounded by 1000 using the three factors in its
interpolation polynomial. Other blocks are oscillators
of frequency 1 or √D. Hence for complex time τ,

    ‖exp(τ B)‖ ≤ 4096 exp(2 |τ|).

Along any ray up to a first R = 10⁻¹⁵ variation of
constants followed by Gronwall gives

    R(τ) ≤ 4096·10⁻³⁶ exp((2+4096·2·10⁻⁷)|τ|).

At |τ| ≤ 16 this is strictly below 10⁻¹⁵. Local analytic
solutions therefore extend throughout the disc. For
detail, on a smaller closed state ball inside R < .01,
the field and derivative are bounded. Picard iteration
on a sufficiently short complex time disc is a contraction
uniformly for starts with R ≤ 10⁻¹⁵. At a putative first
limiting radius, discs centred just inside it continue
the solution past the boundary, agreeing on overlaps
by uniqueness. This proves the claim. In particular
the Taylor remainder at time 2 after degree N is at most

    10⁻¹⁵ 8^(−N) / 7.                                             (1)

## 3. Enclosing the Taylor sum

[The stepper](../b_euler_time.py) uses expansions in time
divided by two. For a coefficient of degree n in the rates,
multiply by 2/(n+1) to obtain the next state coefficient.
Store each entry as an integer centre and nonnegative integer
radius in units of 1/U, with U a power of two. Addition and
subtraction add radii. A product of two entries (a,e),(b,f)
has numerator error at most

    |a| f + (|b|+f)e

in units of 1/U². Sum over each convolution, divide by U,
and allow for the floor of the centre and rounding up the
error. For rational scaling also round outwards.

For an inverse power B = A^(−p/2), p = 2 or 3, take the
constant term by interval monotonicity, using

    floor(√(U^(p+2)/aᵖ))

for the lower integer approximation at a/U and adding one
for the upper. From 2 A B′ + p A′ B = 0, for n > 0,

    2n A₀ Bₙ = −Σ_(i=1 to n) (2n+(p−2)i) Aᵢ B_(n−i).

The A₀ here is the constant coefficient of the argument.
Take the floor quotient c of the computed numerator by
2n times the integer centre a of A₀. Add its remainder
and 2n |c| times the radius of A₀ to the numerator error.
Dividing by the positive lower denominator 2n(a−radius)
then bounds the error about c. This follows by subtracting
the true denominator times c from the true numerator.

Pick N so (1) costs at most half a prescribed tolerance.
Double the bit precision if the sum of the coefficient
radii exceeds the remaining half on any component. This
terminates. For fixed N all the errors tend to zero, and
the constant denominators are uniformly positive. Even
at the starting precision U ≥ 2¹⁴⁷ the inputs to inverse
powers have positive lower bounds. The only ones used are
r and squared distances. The initial components are within
one unit of their centres. For Δ, scaling by coefficients
of magnitude ≤ 1.5 and adding needs at most 12 units per
component. Summing three squares costs below 200 units
by the product estimate with centres bounded by 2 in
physical units. The true squared lengths exceed .24.

For a bit bound, the number of arithmetic nodes per order
apart from the convolution sums is fixed. Exact Taylor
coefficients at every node are uniformly bounded by
section 2 and Cauchy's estimate, also for the intermediate
forces and inverse powers. While the largest radius so
far in physical units is ε ≤ .01, one new node has radius
at most C(N+1)(ε+1/U) for some fixed C. This follows
from the product estimate and in the inverse recurrence
from dividing weights ≤ 3n by a denominator bounded below
by a constant times n in physical units. There are O(N)
nodes, counting each convolution as one. Hence O(N log(N+2)
+ log(2+1/tolerance)) bits suffice by induction, including
the condition on the largest radius. Fixed constants here
may be large. There are O(N²) integer operations at a given
precision, all with polynomial bit size including the
initial rational input.

## 4. Restarting at rounded points

Put R₀ = 10⁻³⁶ and E₀ = 10⁻⁴³. For a run of m steps,
use tolerance

    ε = E₀ / (100 (m+1) 64ᵐ)

for the initial approximation and each step. At the end of
each step take just the returned centre for the next start.
As long as all step starts have size ≤ R₀, the discrepancy
from the true solution through the entire run is at most
E₀. We explain the estimate and the check of this condition
together.

Use the cutoff system of note 68 for comparison. Each
exact piece from a restart point agrees with the cutoff
system for two units of real time. Indeed ‖B‖ < 8 and
the linear estimate can use ‖B‖ ≤ 7.5 by the explicit
rows of note 67. The cutoff remainder has Lipschitz
constant 10⁻⁸ and vanishes at zero. Thus a piece has size
at most R₀ exp(16) < 10⁻²⁹ and never sees the cutoff.

On real time intervals the linear propagator satisfies
‖exp(tB)‖ ≤ 100 exp(7t/4) by notes 65–67. Using the
same variation of constants for the difference of two
solutions, insert the rounding jumps as additive errors
at their times. Gronwall gives the bound

    100 (m+1) ε exp((7/4 + 100·10⁻⁸) 2m) ≤ E₀.

Indeed exp(3.500002) < 64. The constant 100 is paid only
once because the same linear propagator acts throughout.
The true cutoff trajectory therefore has size below
2·10⁻²⁹. Its growing amplitude has magnitude below
13 times this size, short of the 10⁻²⁴ exit section.
So this trajectory also agrees with the physical solution.
These bounds apply to each prefix as soon as its step
starts have passed the size check.

## 5. When a step gives no answer

Write a = l Y for the growing row of note 65 on the
horizontal shape entries. In the notation of note 68,
with growing projector Π, put

    A₀ = a − G((Id−Π)Y).

We use A₀ also at later times. The Lipschitz constant
of G is ≤ 10⁻⁵ and G(0) = 0. Both l and Π have norm ≤ 13.
Thus with bars denoting computed quantities it is enough
to test

    |ā| > 13 E₀ + 14·10⁻⁵ (|Ȳ|+E₀).                             (2)

When this holds, the sign of ā is the sign of A₀ and
therefore gives the exit. Compare exactly in the quartic
field. When (2) fails,

    |a| ≤ 26 E₀ + 14·10⁻⁵ (R+2E₀).

By note 68 section 1 the decaying amplitude b has magnitude
below 2·10⁻³⁸ and R ≤ 100ρ + 32 max(|a|,|b|). With
ρ ≤ 10⁻³⁹ the last two inequalities give R < 8·10⁻³⁷.
Hence |Ȳ|+E₀ ≤ R₀. The initial point also satisfies the
size check, proving the induction. The explicit guard
in the code records a failure of these estimates as an
error.

If there was no decision by time 2m, then |A₀(2m)| ≤ 14 R₀.
By note 68 section 3 its magnitude grows at least at
exponential rate λ−.001 > 1.499 if nonzero. Therefore

    |A₀(0)| ≤ 14 R₀ 2^(−4m).                                     (3)

Here exp(2·1.499) > 16. For the general test choose the
smallest nonnegative m giving the requested accuracy in
(3). The test first uses [the earlier exact cases](../b_euler_cone.py)
including the Euler STAY family. It imposes no energy
side condition for the subsequent refinement.

## 6. The phase test and cost

For the phase input use P = 2 e t/(1+t²) as in note 113,
the radial speed before the velocity perturbation. It is
positive. Note 113 section 5 gives

    |s−F(e,t,h)| ≤ 4 |A₀(0)|/(P h).

Choose m least with 56 R₀ 2^(−4m) ≤ P h 2^(−bits).
The test first uses [note 114's quadratic comparison](../b_euler_phase_jet.py).
If the enclosure with half-width E contains zero, then
|A₀(0)|/(P h) ≤ 2E. Thus the code also returns early
when 8E ≤ 2^(−bits) in this case.

Both algorithms use at most a constant times the requested
bits plus the input bit length in steps. They try up to
64 steps first, then double the horizon up to m, restarting
with the tighter error budget. They give an exit as soon
as it is proved and give the requested error alone only
at the final horizon or by the early comparison. By
sections 3–4 the order N is O(m+1) and the precision is
polynomial. Only dyadic centres of polynomial length pass
between steps. The other exact calculations use fixed
degrees. In particular the sign tests in the fixed number
field take polynomial time. A nonzero quantity of polynomial
bit length is separated from zero by an inverse power of
two with polynomial exponent by clearing denominators
and taking a field norm. The same argument applies to
the bounded number of radicals in the initial energy test.

In note 137, take bits equal to Hᴮ as there. This number
can be supplied in binary. For all sufficiently large H
on its promise, |s−F| > eᴷ ≥ H^(−K), with K fixed but
unknown. Thus a stage with O(log H) steps already forces
an exit by (3) since P h is bounded below by a fixed
inverse power of H. The geometric doubling uses only
polynomial time in log H. This consequence needs the
hand proof in note 137. The error guarantee of the code
does not use that asymptotic theorem.

## 7. Examples

For the [phase tests](../../tests/test_b_euler_refine.py)
take e = 10⁻⁴⁰, t = 1/2 and h = 1/100. Write

    n = −854116054271090717484823164025587768122953458730794199689718336054.

The two slopes (n ± 10000)/10⁶⁶ pass neither earlier
sign test. At 210 bits the lower one gives a strict hit
and the higher one permanent escape. The slopes were
chosen by bisection on the sign of the centre of the
quadratic enclosure. The decisions use the new time
steps, including their uncertainties.

For [spatial examples](../../tests/test_b_euler_refine_rows.py)
use the unscaled columns

    X = (1,0,0),        W = (x,0,0),
    V = (0,1,−η x k),   U = (0,0,k),         k = 10⁻⁴⁰.

Here A is exactly the third unit vector. Use the physical
scaling as before. At 280 bits the answer for x = 0 is
permanent escape and for x = −10 k² it is a strict hit.
Both are outside the earlier energy and quadratic decisions.
[Step tests](../../tests/test_b_euler_time.py) also check
individual inverse powers and the equilibrium enclosure.

These tests do not treat arbitrary energy levels away
from the rotating line. In particular they do not address
the unbounded sequence of returning visits on other levels.
