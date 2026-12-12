# 74. No parabolic tie at any polynomial height on a spatial family

Here is a proposed extension of [note 60](60-b-spatial-sign.md).
We allow tuning of the outward speed to **any fixed polynomial
height** in the launch distance. At sufficiently large distances
the first outward trip is decided in polynomial physical time
in that distance, with no parabolic escape. This includes
launches closer to the critical speed than the errors of any
one preassigned low order test.

Take G = 1 and any two **unequal** positive rational masses
α,γ with α+γ = 1. Let the third mass c be any positive
rational. Put ν = αγ, K = 1+c, f = c/K. Use Jacobi coordinates
as in note 60, with q pointing to the mass γ. Fix rational
b,z,τ such that

    b²+z² = 1,    b z τ ≠ 0,    τ² ≤ 3K/32,
    w₀² = 2K−τ² is not a rational square,     w₀ > 0.

Use D = (0,b,z) and T = (0,z,−b). For integers N tending
to infinity set s = 1/N and launch at

    q = (1,0,0),   u = (0,1,0),
    Y = s⁻² D,     V = s (w D + τ T),       0 < w,   w²+τ² ≤ 4K.

For example take masses 1/4,3/4,1, b = 3/5, z = 4/5,
τ = 1/4. Then w₀² = 63/16. Use any fixed hit floor
between zero and 1/2, including 1/1000.

For each fixed A > 0 and all sufficiently large N, take
**every** rational w of numerator and denominator at most
Nᴬ in absolute value. Either the third body returns safely
to radius N² or escapes permanently with positive speed and
no hit. The total energy is negative. A finite polynomial
in s over ℚ(w₀) separates these two outcomes for all such
N. The order and the size threshold can depend on A and
the fixed data. We do not supply a numerical size threshold.
Watching for a strict turn or the fast escape test instead
works without knowing that threshold, on the same promise.

The key is that the formal speed separating the two outcomes
has denominators involving **infinitely many primes**. We
isolate one contribution that cannot cancel even in the full
interacting system. The argument is about the first trip.
A return still leaves open everything after re-entry.

I read the exterior bounds of [notes 15](15-b-excursion.md),
[59](59-b-planar-threshold.md), [61](61-b-work-tail.md),
the finite averaging of [19](19-b-phase.md), and the
arithmetic argument of [69](69-b-critical-points.md).
No external paper is used. [b_prime_harmonic](../b_prime_harmonic.py)
and its [tests](../../tests/test_b_prime_harmonic.py) check
selected coefficients. [The order test](../../tests/test_b_prime_orders.py)
checks a finite enumeration at sample primes. The proof
for all primes, orbital estimates, changes of variables and
all joins to the dynamics are by hand.

## 1. The formal speed

By note 59 section 2 through its safety argument, for large N
the exterior bounds of note 15 hold, including the spin floor
until re-entry or forever on escape. The initial inner spin
is ν and the required squared slack is ν²(1−2 floor) > 0.
The specific outer spin at launch is |τ| N. Until a turn
or the fast test R′² = 4K/R, R = |Y|, we have

    −2K/R² ≤ R″ ≤ −K/(2R²),       |V| ≤ 3 √(K/R).

The inner states stay in a fixed compact set of nonradial
elliptic states. The fast test gives strict escape with speed
to spare by the strict lower acceleration bound from note 15
(the inward pull costs at most 16K/(9R²)). A turn is strict too.

Write the physical Hamiltonian as

    H = Hᵢ + f B + U,    Hᵢ = ν (|u|²/2 − 1/|q|),
    B = |V|²/2 − K/R,
    U = −c [α/|Y+γq| + γ/|Y−αq| − 1/R].

In the order convention of note 19, scale Y by s⁻² and V
by s. Each tide of multipole degree l ≥ 2 has order 2l+2.
The dipole cancels. A bracket in the inner variables adds
orders. A bracket in the outer variables adds one more.
Bracketing with f B thus raises order by three.

Use the following specific version of the finite averaging
construction of note 19 section 5. Proceed in increasing
integer order. Write the term at the current order as
its inner Kepler mean plus the oscillation D₁. Take the
zero-mean primitive χ with {χ,Hᵢ} = D₁ and transform by
exp({·,χ}). The order in question becomes its mean.
All work at any finite order involves only finite sums.
With P the successive transformations, set

    P H = Hᵢ + f B + Z,           J = P⁻¹(f B + Z)/f.

Here Z commutes with Hᵢ and the equalities are formal.
This gives a compatible series at every order, since
higher transformations cannot change the preceding orders.
On actual data truncation through order m gives

    J = B + O(R⁻³),      |J(t)−J(0)| = O(s^(m−2))                  (1)

on the unresolved ascent. Indeed the derivative is of order
m+1 by preservation of brackets. Integrate R^(-(m+1)/2)
using the bound on the integral of R⁻² in note 61. At a
turn J is negative, since the transverse kinetic energy
is at most 3K/(16R) by note 59. At the fast test J is
positive. On an endless unresolved ascent R tends to
infinity by the acceleration bound, so J tends to zero.

At launch formally solve J/s² = 0 for w. The leading term
of J/s² is (w²−w₀²)/2. There is a unique formal solution

    W(s) = w₀ + O(s⁴).

The coefficients are in ℚ(w₀), as detailed below. We use
the formal solution even without asserting convergence or
analyticity of a true critical speed.

## 2. Which denominators can enter?

We give details about Kepler coordinates since Fourier
division in a singular coordinate system could give a
misleading count. Work near the circular orbit just specified.
Use the positive square root a₀ of the semimajor axis, the
first two components of the unit normal n to the orbit,
the two eccentricity components e in the orbital plane,
and the fast mean longitude θ. Identify the original plane
with the orbital plane by the rotation

    I + C + C²/(1+n₃),       C x = (e₃ × n) × x,

where e₃ is the original third unit vector. This rotation
takes e₃ to n by substitution and is equivariant under
rotations about e₃.

For clarity, in plane coordinates put r(F) = (cos F,sin F),
let J₀ be the positive quarter turn and set

    θ = F − (J₀ e)·r(F),
    q/a₀² = r(F) − e − (J₀ e) [(J₀ e)·r(F)]/(1+√(1−|e|²)).

The velocity is the F derivative of q divided by
a₀³(1−e·r(F)). These are the eccentric anomaly formulas:
align e with the first axis to get cos F−|e| and
√(1−|e|²) sin F, and rotate back. Differentiation gives
the Kepler equations with θ′ = a₀⁻³. They are regular
coordinates at the circle. The inverse recovers a₀ by
energy, n by normalizing angular momentum and e by the
eccentricity vector. Recover r(F) by the invertible
linear map in the displayed position equation and then
θ modulo a turn. All denominators here are nonzero near
the reference circle.

The inner Poisson matrix in these coordinates is independent
of θ. Translation in θ is the Hamiltonian flow of ν a₀
since Hᵢ = −ν/(2a₀²). Thus it preserves the bracket.
The entries can be computed at F = 0 at each choice of
the slow coordinates, by the coordinate Jacobian and its
inverse. At zero eccentricity and inclination that Jacobian
has determinant a nonzero rational times a power of a₀,
by the scaling of q and u and the smooth inverse. Its
inverse series thus introduces only fixed prime denominators
and powers of a₀. The same is true for the square roots by
the binomial series with half-integer exponent. Inverting
θ(F) by substitution about F = θ uses at degree k in
the eccentricity only factorials up to k! from sine and
cosine. This gives finite trigonometric polynomials at
every such degree. Powers and derivatives in a₀ use
Laurent polynomials, evaluated finally at one.

Fix a sufficiently large odd prime p, excluding primes
in the fixed rational constants and their required inverses.
A rational number is called integral at p when its reduced
denominator is prime to p. We will track this property
through energy order 2p+9. In complex Fourier notation
track both rational components. The only possible new
denominators divisible by p come from **integrating a
nonconstant Fourier mode** of frequency divisible by p.
Here is the size check.

* Every expression with r tide factors has order at least
  6r. In expanding the exponentials, factorials therefore
  only reach indices ≤ (2p+9)/6. In transformations of
  Hᵢ first replace {Hᵢ,χ} by the negative oscillation.
  There is then no need to bracket with Hᵢ in the remaining
  terms. A bracket with f B acts only on the outer variables.
* Count degree k in the four small components of e and n
  (only the first two of n). In a term evaluated at k = 0,
  a subexpression can have degree at most the number of
  tide factors outside it. Each subsequent inner bracket
  differentiates this argument only once, has regular
  coefficients and needs at least one more tide factor.
  Other operations cannot lower the degree. Thus the
  needed factorials in the Kepler coordinates also have
  index below p. The spatial multipole coefficients come
  by expanding an inverse square root, using only powers
  of two in denominators.
* Taking the mean retains the constant Fourier coefficient,
  and the zero-mean primitive divides other coefficients
  by i h and multiplies by a₀³ at frequency h. This proves
  the denominator assertion, including rationality after
  recombining the real terms at θ = 0.

## 3. Locating an integration at frequency p

Consider a subexpression entering such a primitive, built
from r tides whose degrees sum to L. Let b₁ be the number
of other tides in the full term. At small-coordinate degree
k its Fourier frequencies satisfy

    |h| ≤ L+k,       and if k = 0 then h ≡ L mod 2.                (2)

For the bound rotate the inner vectors together about the
original third axis. This translates θ and rotates e and
the two inclination variables by the same angle. A degree k
monomial in those four variables has rotation frequencies
of magnitude at most k. The inner rotation frequencies
of a multipole are at most its degree, being polynomial
in q. The Poisson brackets are equivariant under these
inner rotations, the primitives and averages commute with
them, and f B has frequency zero. Thus the rotation
frequencies of the subexpression are bounded by L.
Decompose the small variables into their complex components
of weights ±1 to get (2). For parity use (q,u) ↦ (−q,−u).
On the circle it shifts θ by π and on the expression
it acts by (−1)^L, since each tide has its degree parity.

The total order d satisfies

    d ≥ 2L+2r+6b₁,       k ≤ b₁.

If b₁ = 0 the primitive must still act on f B, at cost
at least three. Indeed a lone primitive has mean zero
and cannot appear by itself in Z. Corrections to f B in
the inverse transformation require that bracket. In the
forward transformation the first bracket with Hᵢ was
already replaced as above. In particular for d ≤ 2p+9
the only possible nonzero multiples are h = ±p.

Since L ≥ p−k, we have 2r+4b₁ ≤ 9. Thus b₁ ≤ 1.
The following list gives all possible (r,b₁,k,L−p).
For b₁ = 0 impose also the extra three and parity.

    (1,0,0,0)   (1,0,0,2)   (2,0,0,0)   (3,0,0,0)
    (1,1,0,0)   (1,1,1,−1)  (1,1,1,0)   (2,1,1,−1).

For b₁ = 1 the remaining tide has degree at least two.
The list follows by using L ≥ p−1 if k = 1 and L ≥ p
otherwise. It allows some terms that actually vanish.

## 4. The coefficient at order 2p+9

Write J_d(w) for the launch coefficient of s^d in J
before solving for w. We claim

* all J_d through 2p+5 have coefficients integral at p,
* at degree 2p+9 the **constant coefficient in w** is
  nonintegral at p.

We make no integrality claim for the three intervening
degrees. All these assertions are for sufficiently large p.

For n₁ tides of total degree L₁ the exact order has the form

    d = 2L₁ + 2n₁ + 3j + δ,

where j counts brackets with f B and δ counts outer
brackets joining two expressions which both contain tides.
Thus 0 ≤ δ ≤ n₁−1. If j = 0 all expressions are independent
of outer momentum, so δ must be zero.

First take b₁ = 0. At 2p+5 the only possible troublesome
term is one tide of degree p acting by its primitive on f B.
The degree p mass factor is ν(α^(p−1)−γ^(p−1)), divisible
by p by Fermat's congruence. This cancels the only Fourier
division by p. No earlier terms qualify, even allowing b₁ = 1.

At 2p+9 and b₁ = 0 the order formula leaves only

    n₁ = 1,   L₁ = p+2,    j = 1,   δ = 0,
    n₁ = 3,   L₁ = p,      j = 1,   δ = 0.                       (3)

In particular for two tides with L₁ = p one would need
3j+δ = 5 with δ ≤ 1. In (3) the primitive involving all
tides acts on f B. If it acted there inside the forward
transformation, its result still has zero mean, so it
cannot contribute to Z without a further bracket. Thus
the contribution comes from the inverse transformation
acting on f B. It is the directional derivative of the
primitive in direction V, up to an overall sign. The
primitive before this derivative is independent of V.

For the three-tide line there is no earlier division by p
in the same expression. A proper part with two tides has
degree sum at most p−2, too small by section 3, and a
single tide would have b₁ = 2. Before the primitive at
frequency ±p the coefficient on the circle is a polynomial
in D of degree at most p, apart from a power of R. This
follows from the multipole degrees and the absence of
outer brackets. By simultaneous rotation about the third
axis it has azimuthal weight of magnitude p. Consequently
it is a constant times (D₁ ± i D₂)^p, using subscripts
here for Cartesian components. Expand in the two complex
horizontal coordinates and D₃ to see this, since degree p
is exhausted by the required weight. The constant is
integral at p by the same expansion. The tangential
derivative in direction T therefore contributes a factor
p and cancels the only possible division by p. The radial
derivative is multiplied by w. This proves that the
three-tide line contributes no denominator p to the
constant coefficient in w.

Next consider b₁ = 1. At order 2p+9 the two entries with
L = p and the one with r = 2 would need exactly one extra
order beyond the minimum, so would need an outer bracket
with j = 0. This is impossible. For r = 1 and L = p−1
there must be a remaining quadrupole and j = 1, δ = 0.
Indeed increasing the remaining degree by one would again
require an outer bracket with j = 0.

Here the occurrence at frequency p requires one small
variable. In the degree p−1 multipole only the highest
power of D·q can contribute. Lower powers have degree
at most p−3 in D and obey the frequency bound with that
smaller degree by simultaneous rotations. The top Legendre
coefficient binom(2p−2,p−1)/2^(p−1) is divisible by p,
since only its numerator factorial contains p. Thus one
primitive is harmless. Two integrations at this frequency
on the one-tide part require using the only f B bracket
between them. This leaves only an inner bracket with the
quadrupole. Such a bracket in Z would have to have zero
frequency. This cannot happen, since even through first
degree in the small variables the quadrupole has frequencies
of magnitude at most three. In the inverse transformation
the twice integrated part can act only on the **mean**
quadrupole, since returning to f B would require another
bracket with it. The bracket with that mean vanishes on
the circle. Indeed the linear small variable at frequency
p here must be eccentricity, by the parity under inversion
of q,u. The mean quadrupole is even in eccentricity.
The Poisson matrix entries coupling eccentricity to other
variables vanish at e = 0 by the same inversion and θ
independence. This disposes of all the b₁ = 1 cases.

## 5. The surviving term

It remains to compute the first line of (3). On the circle
D·q = b sin θ. The degree p+2 term of U is

    −c ν (α^(p+1)−γ^(p+1)) R^(−p−3) P_(p+2)(b sin θ),

where P_l is the Legendre polynomial, from expansion of
the two inverse distances. Its mass factor is a unit at
p for large p since α² ≠ γ². We compute the coefficient
of cos(p φ) in P_(p+2)(b cos φ), with φ = θ−π/2.

In the ring of power series modulo p put
A(t) = 1−2b cos φ t+t². Using complex exponentials as
formal Laurent variables, the generating function satisfies

    A(t)^(−1/2) = A(t)^((p−1)/2)
                 (1−2 b^p cos(p φ) t^p+t^(2p))^(−1/2).

Indeed A(t)^p equals the new radicand, and the series
square roots with constant one are unique. The first
factor has degree p−1 and its t² coefficient is
P₂(b cos φ) modulo p. Therefore the cosine coefficient
at t^(p+2) is congruent as a polynomial in b to

    b^p (3b²−2)/4.

The derivative with respect to b is congruent to
3 b^(p+1)/2. This is a unit at p. The θ primitive divides
by p and evaluates at θ = 0 with sine factor sin(−pπ/2)
equal to ±1. Differentiation along T changes b at rate
z/R and has zero radial component. Thus the constant
coefficient in w contains this derivative multiplied by
τ z, the unit mass and normalization factors, and 1/p.
It cannot be integral at p. This proves both assertions
of section 4. The nonzero transverse speed, tilt and
unequal masses all enter this calculation.

## 6. Why an algebraic threshold is impossible

Call an element of ℚ(w₀) integral at p if its two rational
coefficients on 1,w₀ are. These elements form a ring for
all sufficiently large p. For each such p, W must have a
coefficient failing this test through degree 2p+7.
Otherwise substitute W into J and take order 2p+9. All
terms through 2p+5 remain integral. The three intervening
terms cannot contribute since W−w₀ starts at degree four.
At degree 2p+9 the potentially nonintegral terms just
found are linear in the velocity, with nonintegral
constant component and rational coefficient of w.
Since w₀ is irrational the two components cannot cancel.
This contradicts J(s,W(s)) = 0.

An algebraic series in ℚ(w₀)[[s]] could have only finitely
many bad primes. To prove this take a polynomial relation
over that field of smallest degree in W. Its derivative in
W has finite order r on the series. Substitute the series
through degree m > r plus s^(m+1) times an unknown tail
and divide by s^(r+m+1). The resulting polynomial has at
s = 0 a linear equation for the tail with nonzero slope.
Only finitely many primes occur in its coefficients and
the reciprocal of the slope. Recursive coefficient solution
introduces no more. This proves the assertion and hence
the transcendence of W as a formal series.

## 7. From formal coefficients to physical time

Take an integer d and k = floor((binom(d+2,2)−1)/2).
There is a nonzero integer polynomial P in two variables
of degree at most d for which P(s,W(s)) vanishes through
degree k−1. Those coefficients impose at most 2k rational
linear conditions. Choose d so large that k > (1+A)d.
The first nonzero order j ≥ k is finite by section 6,
and can be found by continuing the formal calculation.

Let Wⱼ be the polynomial through degree j. For some
constant a > 0 and all large N, every allowed w satisfies

    |w−Wⱼ(1/N)| ≥ a N^(−j).                                       (4)

Otherwise, when the difference is smaller, a bounded
derivative of P on the compact box gives |P(1/N,w)|
at most a constant times N^(−k). The denominator divides
N^d times the denominator of w raised to d. Thus the
value must be zero. Yet P(s,Wⱼ(s)) has magnitude at least
a positive constant times sʲ, contradicting the derivative
bound for sufficiently small a.

Take the truncation in (1) with m > j+4. At Wⱼ the
launch value of J/s² is O(s^(j+1)). At any allowed w,
its difference from that value is

    (w−Wⱼ) [(w+Wⱼ)/2 + O(s⁴)],

by the leading term and bounded derivatives of the finite
polynomial. The bracket is uniformly positive. Thus (4)
gives a signed separation of J from zero by at least a
fixed positive multiple of s^(j+2), exceeding twice
the drift for all large N. Section 1 proves the asserted
outcome, with return below the polynomial and clear
escape above.

Finally |J| ≤ C/R on the unresolved ascent. The separation
therefore gives R ≤ C₁ N^(j+2) throughout. Using R″ ≤
−K/(2R²) and the bounded initial speed bounds the time to
the turn or fast test by O(N^(2j+4)). After a turn the
same acceleration bound until re-entry gives a polynomial
time bound as well. The fast test can be taken with a
strict inequality by continuing a little, since the lower
acceleration estimate there is strict. Thus interval
integration with increasing precision suffices on the
promised family. The physical time bound gives no bound
here on the bit cost of that integration.

~~~sh
uv run pytest tests/test_b_prime_harmonic.py tests/test_b_prime_orders.py
~~~
