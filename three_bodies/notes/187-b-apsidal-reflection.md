# 187. A rational launch at an outer apsis

The arithmetic tests in [note 186](186-b-rational-returns.md)
use two different sets of complex critical values. At an
exact apsis they coincide. Here is a proposed replacement
using the poles of two distinct quadratics and the two
critical points of a single time map.

I read the parabolic chart of [note 128](128-b-transverse-launches.md),
the residue formulas of [129](129-b-circular-transverse.md),
[130](130-b-near-circles.md), [181](181-b-cubic-transition.md)
and the dynamical joins in [185](185-b-shrinking-band.md) and
186. The [scalar checks](../b_apsidal_reflection.totum.py) cover
reflection, quadratic elimination and the determinant.
No new outside source is used. The changes to height
descent, the pole comparison and the dynamical conclusions
are by hand.

## 1. H77. The apsidal family

Use section 1 of note 186, including the unequal rational
inner masses, height bound, E ≤ −1/4, weak floor at launch,
closest pair and energy clearance. Replace its lower bound
on |w| by the exact equation Y·V = 0. Keep the upper speed
bound and the positive lower bound on squared transverse
speed. Write k for the binary normal, N = Y/|Y| and
P = V/|V| at launch, and put

    n = k·N,       l = k·P.

Assume fixed positive lower bounds on |nl| and |n²−l²|.
These are finite algebraic conditions on the launch.
For sufficiently small η and sufficiently large launch
radius S the following claims are proposed.

* Under NOHIT the magnitude of the corrected binding
  coordinate at launch has an inverse power lower bound
  in S. The negative sign gives a permanent positive-speed
  departure. The positive sign gives an all-time diameter
  bound by a power of S via the barrier in note 185.
* If the launch also has |B_physical| ≤ η p², then either
  there is a strict breach or the third body escapes with
  positive speed from a bound binary. The finite search
  in part 3 of the general theorem must end in this case.

The spin geometry bounds exclude a neighborhood of exact
polar alignment. In particular this argument does not
control apsidal launches whose |nl| tends to zero.

## 2. H771. The two reflected quadratics

Suppose the claimed power lower bound fails. Use the
contradiction sequence of note 186 section 8, so both
finite energy series satisfy its (4). The angular proof
there that the radius reaches each fixed power of S in
one passage needs T bounded below and does not require an
initial radial velocity. Thus that proof also works here.

For the two arithmetic arguments, use the oriented axes
of the binary at launch as in note 186. Denote the two
circular Fourier vectors by g_σ. On an algebraic arc
produced by the descent, impose the identity w = 0.
Adjoin the reciprocals of nl and n²−l², the squared
projection onto the binary plane, and the tilt numerator.
All are bounded on the real sequence by the hypotheses.
Indeed l² ≤ 1−n², and n²+l² > 0 implies nonzero tilt.
The required roots and denominators have polynomial
height by the same argument as in note 186. These
reciprocals preserve the nonvanishing conditions at
the constant point of each complex arc.

At that point the outer energy is zero by the leading
term of either series and the scaled velocity has
square 2K. Use note 128 (6). Its length B is one and
the initial parameter is zero. In the axes N,P the
two signs of time are described by parameters u and
−u since u+u³/3 is odd. Write

    R = 1+u²,        a T = u+u³/3,
    A = N·g₊,        C = N·g₋,
    J = P·g₊,        D = P·g₋,
    G = A(1−u²)+2Ju,        F = C(1−u²)−2Du.

Both A,C are nonzero. Both quadratics have two simple
zeros, none at u = ±i, by the tilt argument in note
181 section 5. More directly their discriminants are
4(A²+J²) and 4(C²+D²), nonzero by the squared sum
of the projections. They have no common zero since

    AD+JC = −nl/2 ≠ 0.

In fact a common zero would give u = 0 and 1−u² = 0
by eliminating the two linear variables u,1−u².
The reflected derivative with respect to signed time
is the operator

    ± a/(1+u²) · d/du

with plus for G and minus for F. At roots of G or F
the multiplier is regular and nonzero.

For the signed sum of derivatives of 1/R the two terms
are multiples of **one** function, a d(1/R)/(R du).
Its pole has order three at u = i. This reduction to
one function also holds on the whole formal arc before
the parabolic specialization. For any central inverse
square solution with Y·V = 0 initially, the radius is
even in time. Indeed time reversal followed by reflection
in the initial radial line fixes the data. The identity
holds for Taylor derivatives by the same reflection
argument over a field of characteristic zero and, for
a fixed finite derivative list, in sufficiently large
prime fields. The sign difference of the two scalar
multipliers of the signed-time functions, including any
sign from an extra derivative in the residue formula,
therefore has to be kept when computing
higher coefficients of the arc.

## 3. H772. The first order past the circular limit

Consider first the eccentricity range of note 181 with
0 < ν ≤ 2b in its notation. Its coefficient and
denominator analysis in sections 2 to 4 is unchanged.
At the first order indicated there, lift the row
equations in j to complex numbers as in section 5
there. They would give a constant as a sum of the
active functions, with scalar coefficients. Express
them in u. The last row gives the common cubic pole
from section 2 above. The second row consists of

    a/R · d(R/G)/du,        −a/R · d(R/F)/du.

These have double poles at the zeros of their respective
quadratic and order at most one at u = ±i. The first
row gives R²/G³ and R²/F³, with cubic poles at the
respective quadratic zeros and no poles at u = ±i.
At each of the disjoint quadratic zero sets compare
first the cubic and then the double pole. Every active
coefficient of the first two rows must vanish. At
least one of these rows must occur, and its scalar is
nonzero at sufficiently large selected primes by
note 181. Thus the finite derivative equations are
inconsistent there too.

Here lifting can be phrased as a column rank statement
without assuming any particular coefficients lift.
After merging the last two signed radial columns into
one, the selected functions are independent modulo
constants. This follows from the disjoint poles and the
cubic radial pole. Their Taylor derivatives of positive
order at u = 0 therefore contain a finite full-rank
matrix. All entries are algebraic and the rank persists
at sufficiently large selected primes. The nonzero
first or second row multiplier contradicts that rank.

## 4. H773. The nearly circular range

The case of an eccentricity smaller than x^(2+ε) for
some fixed ε > 0 calls for the physical energy series
of note 130. Keep the counting there, including the
use of a rational fractional power between 2 and
2+ε. The following replaces its sections 3 and 4 on
an arc with the reflection of section 2 above.

With δ_σ as in that note, at a first order strictly
below six above 2p+3j, the only possible functions
are the common radial derivative, at most one A_a
for each sign, and B₁ for either sign. For the radial
term use the difference of its two scalar series
as explained in section 2. At either critical point
its order-three pole cannot cancel against the other
functions, all of which have at most a simple pole
there. At zeros of G or F the corresponding A_a
has pole order a and B₁ has pole order two. If both
occur for the same sign, the equality of their
orders in the launch scale is

    4 + a δ_σ = 5 + δ_σ < 6.

Then δ_σ < 1 and a > 2. The higher pole of A_a
cannot cancel. After discarding that term, neither
can the pole of B₁. If only one occurs, its pole
suffices. As before, the quadratic zeros for the two
signs are disjoint. Thus these functions at any first
order below six are independent modulo constants.

For precision about the shift to order six, fix the arc
and an arbitrary sufficiently large selected prime.
Apply the finite full-rank derivative lists to the
first order with a nonzero scalar, after combining the
common radial columns as series. There are finitely
many candidates, since δ_σ > 0 and the fixed fractional
power bounds the possible a. At that first order the
functions are evaluated at the constant point because
no scalar has a lower nonzero term. This eliminates
every first order below six. In particular B₁ has a
nonzero leading scalar whenever δ_σ is finite and
less than one, by note 130 section 2. Thus δ_σ ≥ 1
or is infinite. No term hidden by a lower-order
reflection cancellation remains below six.

At order six the extra functions just considered have
at most a cubic pole at the critical points. The
unperturbed part from note 129 (4), after merging the
radii, is an unknown multiple of 1/R³ plus the fixed
nonzero scalar D of that formula times

    [ A (n(1−u²)+2lu)² + C (n(1−u²)−2lu)² ] / R⁵.

The weights at the constant point are A,C by the
chosen reductions. Any terms from the leading radial
difference at this order have only the cubic pole
because its lower coefficients vanished as a series.
To avoid the fifth-order pole at both u = ±i would
require

    (n+il)² A + (n−il)² C = 0,
    (n−il)² A + (n+il)² C = 0.

The determinant is 8i nl(n²−l²). It is nonzero by
hypothesis, while A,C are nonzero. So the fixed
function is independent of the span of all lower
pole terms and constants. A finite algebraic linear
combination of its Taylor derivatives annihilates
that span and not the fixed function. The combination
persists after reduction at all sufficiently large
selected primes. This contradicts the formal tie.

## 5. H774. The all-time conclusions

As in note 186 sections 3 and 4, the proof needs two
distinct series. If the argument of section 4 applies
on a subsequence, use the physical series to get a
contradiction. Otherwise the clock eccentricity
satisfies H_c > x^(2+ε) eventually for every fixed
ε > 0, and H_c = O(x²). Adjoin the ratios in note
186 section 4 and use the clock series. On the arc
obtained there the positive order ν of both signed
eccentricity factors is at most 2b. This gives the
contradiction in section 3. The power lower bound
follows exactly as in note 186 section 8. All of the
geometric identities for the arcs come from the exact
initial state and its coordinate changes. The height
bound enters only at launch.

For the negative sign, t_launch is below minus the
exponential cutoff for large S. Argument 185 section
7 confines the entire angular motion to less than 4π
in the changed clock and gives the positive limiting
outer speed as in note 186 section 5. For the positive
sign take d equal to the lesser of d₀ and t_launch/5.
It exceeds the cutoff and the barrier gives a radius
bound C/(p² d) as in note 186 section 8.

Finally impose the extra initial bound on |B_physical|.
If the hit and positive-speed searches could both run
forever for arbitrarily small η and arbitrarily large
S, choose a sequence with η tending to zero. The
general theorem gives NOHIT and rules out a positive
limiting departure speed. Only the positive sign
above remains. Even without the all-time barrier,
angular drift keeps t strictly positive for any fixed
polynomial number of circuits, since it starts above
a fixed inverse power. That angular interval must
be reached, since the lower binding bound gives a
finite upper radius on every incomplete interval.
The angle estimates in note 100 section 3 now apply
on a bounded secular window at launch, with |b|/p²
tending to zero and |A| tending to one as in note
186 section 6. They give k parallel or antiparallel
to A in the limit. But the exact apsidal equation
makes A at launch a scalar multiple of N, with
positive scalar tending to one. This would force
l tending to zero, contrary to the fixed lower
bound on |nl|. Thus at least one of the searches
terminates on the stated family. The proof leaves
the size threshold ineffective.
