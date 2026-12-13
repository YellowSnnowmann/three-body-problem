# 108. An energy change on every sufficiently high trip

Fix a negative energy, angular momentum, masses and positive hit
floor d. Use the distant sections of [note 41](41-b-matched-limits.md).
For every fixed large S there exist a radius B > S, a positive
number η and a finite list of times in [0,1] with the following
property. On **every** safe ascent from S to B, among the listed
times after the outward crossing there are two at which the inner
specific Kepler energies differ by more than η. The first unit
of time can be replaced by any prescribed positive duration.

In particular on a motion with unbounded returns the absolute
work on binaries outside S has infinite integral, even if the
observations are restricted to short windows at launch. This
applies with changes of binary. The argument does not give a sign
for the net work over an entire return.

I read the compactness and force estimates of note 41, the tide
in [note 90](90-b-turn-phase.md) and the local flow estimates in
[note 92](92-b-return-graph.md). No external paper is used.
[Chemlean](../b_tail_work.chem.py) checks the harmonic calculation
and the derivative in section 3. The asymptotic estimates, limit
arguments and finite search are by hand. The search is an existence
argument for an algorithm. It has not been run on the sampled levels.

## 1. A constant binary energy on a final departure?

Use G times total mass one. Keep one pair nearest throughout an
outward flight to infinity. Write q,u for the relative position
and velocity, r = |q|, Y = RN for the third body relative to the
pair centre and h = Y × Y′. Use mass fractions κ for the binary
and μ for the third. Write α,β for the shares within the binary,
q pointing from the first body to the second. Put

    s = q × u,      A = u × s/κ − q/r,      ε = |u|²/2 − κ/r.

Suppose for contradiction that ε is constant. It is negative by
taking the limit in the total energy formula, since the far potential
vanishes and the outer kinetic energy is nonnegative. Write
a = −κ/(2ε). All the following estimates refer to the outgoing tail.

By note 41, r,u,h remain bounded, R″ = −1/R² + O(R⁻³)
and R′ tends to a nonnegative limit v. Integration gives

    R′² = v² + 2/R + O(R⁻²).

Set b = 1/2 for v = 0 and b = 1 for v > 0. Then R′ is
comparable to R^(b−1) and for p > 2−b

    ∫ from now to infinity R^(−p) dt = O(R^(2−b−p)).

The vectors s,A,h have derivatives O(R⁻³) and converge with
error O(R^(−1−b)). The direction N has derivative h × N/R²
and converges with error O(R^(−b)). The limiting ellipse has
nonzero spin. Indeed time translates tending to infinity have
a subsequence converging on every bounded time interval to an
unforced Kepler solution with d ≤ r ≤ const. Zero spin would
give r″ = −κ/r² bounded above by a strictly negative constant.
The translated limits follow directly from bounded q,u, the
vanishing tide and continuous dependence away from collision.

With X = q·N the inner perturbation has the form

    U = μ/R³ (D N − H q),
    H = α f(α/R) + β f(−β/R),     D = R [f(α/R)−f(−β/R)],
    f(z) = (1−2zX+z² r²)^(−3/2).

Here H tends to one and D tends to 3X in the sense of a
uniform error O(1/R). Constant energy gives

    q·u = λ (u·N),            λ = D/H.                               (1)

On the limiting Kepler orbit this says 3(q·N∞)²−r² is
constant. In units of a let the coordinates of q be
(cos θ−e, g sin θ) where g = √(1−e²), θ is eccentric anomaly
and e the limiting eccentricity. Let P,Q be the projections
of N∞ on these axes. The second harmonics of the derivative
give P Q = 0 and 3P²−1 = g²(3Q²−1). If e is nonzero the
first harmonic also gives 3P²−1 = 0, impossible. When e = 0,
P Q = 0 and P² = Q² imply both vanish. Thus the only remaining
possibility is a circular limit seen from its pole.

## 2. A nonzero limiting outer spin

Write k = N∞. From dN/dR = (h × N)/(R² R′) we have

    R^b (N−k) → Z = −c (h∞ × k),

where c = √2 for v = 0 and c = 1/v otherwise. Assume h∞ ≠ 0.
Then Z is a nonzero vector in the limiting binary plane.
Since q,u are perpendicular to s and s∞ is parallel to k,
both q·k and u·k are O(R^(−1−b)).

Translate time once more along a subsequence tending to infinity
and take the limiting circle q₀,u₀. On each bounded interval
R changes by a vanishing relative amount. Thus R^b X and
R^b (u·N) converge to q₀·Z and u₀·Z. Taylor expansion at
1/R = 0 gives

    λ = 3X + (α−β)(15 X²−3 r²)/(2R) − 9(α−β)X²/R + O(R⁻²).

In particular R^b λ tends to 3 q₀·Z plus a constant. Multiply
(1) by R^(2b). On the left use q·u = −r A·u. The vector
R^(2b) A is bounded since A∞ = 0 and 2b ≤ 1+b. It converges
on a further subsequence to a vector independent of translated
time because A′ = O(R⁻³). The left side is now a first harmonic.
The right side is a first harmonic plus 3(q₀·Z)(u₀·Z).
Adding the identity half a period later cancels the first
harmonics and forces that product to vanish everywhere. A
nonzero planar Z on a nontrivial circle makes this impossible.

## 3. Zero limiting outer spin at the pole

Now h∞ = 0. Initially h = O(R^(−1−b)) gives
N−k = O(R^(−1−2b)). Hence X and u·N are O(R^(−1−b)).
In the torque only D N contributes, with D = O(1/R).
Thus s′ and, by conservation of angular momentum, h′ are
O(R⁻⁴). Integrating again gives

    s−s∞, h = O(R^(−2−b)),         N−k = O(R^(−2−2b)),
    X, u·N = O(R^(−2−b)),          r′ = O(R^(−3−b)),

where the last line uses (1). A direct integral of the bound
on r′ loses too much at zero limiting speed.

Instead set B(r,R) = λ evaluated at X = 0. From the formula
for f the difference quotient D extends smoothly to 1/R = 0.
At X = 0 the constant term in λ vanishes for every r, so

    B, ∂ᵣ B = O(R⁻¹),       ∂ᴿ B = O(R⁻²),      λ−B = O(|X|).

The corrected radial quantity has derivative

    (r²/2 − B X)′ = (λ−B)(u·N) − B q·N′ − B′ X.

The three terms are O(R^(−4−2b)), O(R^(−5−b)) and
O(R⁻⁵) respectively. Indeed N′ = O(R^(−4−b)) and
B′ = O(R^(b−3)). Integrating to infinity and restoring
B X gives r−a = O(R^(−3−b)). Here r → a follows from
the circular limit.

But the radial equation now gives

    r r″ = 2ε + κ/r − (r′)² + q·U = −μ a²/R³ + o(R⁻³).

In particular r″ is strictly negative with magnitude at
least a positive constant times R⁻³. Integrating only until
the radius R doubles, and using r′ → 0 and eventual concavity,
gives r′ at least a positive constant times R^(−1−b).
This contradicts the earlier bound. Constant energy is
therefore impossible in every case.

## 4. Finite observations

Fix an exterior S as in note 41. The set of possible outward
states at R = S on the chosen level with the chosen nearest
pair and all gaps at least d is bounded in centre coordinates.
Use R′ ≥ 0 for a closed constraint. Consider ascents staying
safe, with R nondecreasing, up to the first crossing of B.
The time needed tends uniformly to infinity as B grows,
since speeds are bounded.

Take successively B = S + 2ⁿ, mesh times j/2ⁿ for
0 ≤ j ≤ 2ⁿ, and η = 2⁻ⁿ. Skip small n until the crossings
must take more than one unit. If the claim failed for every
n, take initial states of counterexamples, fixing the pair
along a subsequence. A limit gives a safe nondecreasing
solution for all forward time by compactness on finite
intervals. It tends to infinity since R″ ≤ −1/(2R²)
prevents a bounded nondecreasing radius. The meshes become
dense and energies converge uniformly on [0,1], so the
limiting binary energy is constant there.

The energy is real analytic in time throughout the
collision-free interval. For a direct reason, near any real
state with positive gaps extend each inverse distance by
the binomial series in the change of its squared distance.
The complex vector field is bounded and Lipschitz on a smaller
closed polydisc. Picard iteration in a sufficiently small
complex time disc stays inside and contracts in the uniform
norm. The uniform limit is holomorphic and its real restriction
is the solution. The same series argument applies to ε. Thus
constancy continues along the entire limit solution, contrary
to sections 1 to 3.

For exact input one can search for such n. For each n use
a compact test interval of duration greater than 2 V₀ B²
with V₀ the speed bound of note 41. An ascent cannot stay
between S and B this long since R′ loses at least 1/(2B²)
per unit time. Include a variable endpoint time in the
interval, require S ≤ R ≤ B, R′ ≥ 0, all gaps at least d,
the given pair nearest, R = B at the end and all mesh
differences at most η. This counterexample test is closed.
To make its rejection effective, use a Lipschitz continuation
of the force cutting off inverse distances below d/2 as in
the local estimates of note 92. Enclose the flow from boxes
in the initial states and time, refine the mesh of path
constraints, and reject by strict violations. Flow enclosures
can converge uniformly on the fixed finite time interval by
Euler steps with the Lipschitz error bound. For an empty
test, arbitrarily fine surviving boxes would have a convergent
subsequence giving an actual counterexample. Consequently
dovetailing these exclusions over n terminates. This may
require large B and fine time meshes.

## 5. A necessary failure of absolute summability

Assume safety for all forward time. For every sufficiently
large integer S let W(S) be the sum over all visits outside
S of the integrals of |ε′| during those visits, always using
the nearest pair there. Take S larger than the initial
diameter. Then

* For bounded motion W(S) vanishes for all large S.
* For a final departure 0 < W(S) < ∞ for all large S.
  Beyond a sufficiently large S there is only the final leg.
  Section 4 gives positivity, and the tide gives
  |ε′| = O(R⁻³), integrable by section 1.
* For unbounded returns W(S) is infinite for every large S.
  Infinitely many different ascents reach the B of section 4.
  Each contributes at least η on a disjoint time interval.

In fact in the last case at least one fixed pair has infinite
positive and negative work over the entire motion. One pair
is selected infinitely often. Its specific energy is bounded
at all times by the speed and floor bounds. The fundamental
theorem of calculus then forces both signs to have infinite
integrals when the absolute integral diverges. We make no
claim that both signs diverge on the exterior alone.

These statements give a criterion in terms of an infinite
sum. A finite upper bound on W(S) at one section would exclude
oscillation. No method of finding such a bound from the initial
fractions in general follows here. In particular the observations
do not distinguish a finite number of large excursions from an
infinite number based on a finite prefix.

## 6. The two cross pairs

In fact on a final departure **none** of the three specific
pair energies can be constant. For the other two pairs there
is a shorter proof. Denote the nearest pair by i,j, with
shares α,β. Let k be the leaver, and consider the i,k energy

    εᵢₖ = |Y′+βu|²/2 − (ακ+μ)/|Y+βq|.

The inner ε now need not be constant. It converges to a negative
limit with error O(R^(−1−b)) by integrating its derivative.
Thus its osculating semimajor axis a tends to some a∞ at the same
rate. The same translate argument as in section 1 shows that the
limiting spin is nonzero. Consequently the instantaneous Kepler
ellipses stay in a compact family with positive lower pericentre
and bounded periods for all sufficiently late times.

Average over one forward Kepler period of the ellipse at the
current time. On this bounded interval the inner position and
velocity differ from their Kepler comparison by O(R⁻³), by
the tide and the Lipschitz bound away from collision. The
outer velocity changes by O(R⁻²), the radius by O(1).
The comparison u averages to zero and its squared length
averages to κ/a. The latter follows by averaging the derivative
of q·u and using the Kepler energy. Also |Y′|²/2 at the
beginning of the interval is v²/2 + 1/R + O(R⁻²) by
section 1 and bounded h. Thus the mean is

    v²/2 + β² κ/(2a∞) + β κ/R + o(1/R).

The positive coefficient βκ precludes constancy. Interchange
i and j for the other cross pair. Section 4 therefore works
for all three energies simultaneously, allowing different
witness times for each. In particular if returns are unbounded,
each of the three pair energies has infinite absolute variation
over the full forward motion, with both signs contributing.
No hypothesis about which label repeats is needed.

## 7. Detecting a constant energy in finite algebra

For an exact start the following test terminates. It can be
expensive. I read the polynomial chain argument of
[note 36](36-b-any-degree.md), section 6. Here use **bounded**
variables even when positions go to infinity. Use translation-free
velocities, inverse gaps ρ and the unit displacement N for each
pair with relative velocity u. The equations include

    ρ′ = −ρ² N·u,          N′ = ρ (u−(N·u)N).

Every acceleration is a sum of signed mass coefficients times
ρ² N. Treat masses and the gravity constant as additional
variables with zero derivative. This is a polynomial differential
operator D over the rationals. For any pair take the polynomial

    f = D (|u|²/2 − G(mᵢ+mⱼ)ρ).

The increasing chain of ideals generated by f,Df,… stabilizes
by the Hilbert basis theorem. Thus at some h ≥ 1

    Dʰ f = Σ from j = 0 to h−1 of Pⱼ Dʲ f                           (3)

with rational polynomial coefficients. One can find such a
relation by increasing the sum of h and the coefficient degree
bound and solving rational linear systems. No bound on orbit
duration or initial height enters the search. We have not
computed this universal relation.

At rational initial states evaluating the first h entries is
an algebraic sign problem involving just square roots. The
columns f,…,D^(h−1)f solve a homogeneous linear system along
the actual orbit. By uniqueness, if all vanish at the initial
point the chosen pair energy is constant until collision.
Conversely constancy forces all to vanish. It is possible to
stop at the first nonzero derivative without finding (3).
[The initial test](../b_tail_work.py) takes this first step
by comparing signed inverse cubes after clearing square roots.
Its zero output for a pair only tests the first derivative.
For i,j with relative velocity u = vⱼ−vᵢ, the sign is that of

    u·(xₖ−xⱼ)/rⱼₖ³ − u·(xₖ−xᵢ)/rᵢₖ³.

If the numerators have the same nonzero sign, compare squared
magnitudes, reversing the comparison when both are negative.
All 585 initial derivatives on the 195 draws are nonzero by
[the exact test](../../tests/test_b_tail_work.py). The original
generator uses floats to select the initial fractions only.

If one energy is constant, a safe forward motion cannot have a
final departure or unbounded returns by sections 1 to 6, so its
diameter stays bounded. In fact the search in section 4 bounds
the diameter through the safe prefix even without assuming
perpetual safety. For the B found there no ascent can reach B
while safe. This does not decide whether a hit occurs.

## 8. Uniform sampling without knowing the distant section

There is also a single finite sampling rate valid at every
radius on a fixed negative energy level with a fixed floor.
This applies to any of the powers f above. In (3) choose C ≥ 1
bounding Σ |Pⱼ| by substituting absolute coefficient bounds
on the whole bounded state box. Indeed ρ ≤ 1/d, N is unit
and centre speeds are bounded by energy. Put

    A = h (h−1)! (4h)^(h−1),      0 < l ≤ 1/(2 A C).

On a safe interval of length l use 2h equal cells and let D₀
be the maximum absolute change of the chosen pair energy across
one cell. Then

    D₀ ≤ ∫ |f| dt ≤ 4 h A D₀.                                    (4)

For the upper bound take the largest of lʲ |f^(j)| on the
interval for 0 ≤ j < h and call it M. By (3),
lʰ |f^(h)| ≤ C l M. Taylor expand f at a maximizing time
through degree h−1 in the time coordinate scaled by l. In
each even numbered cell, starting with zero, the mean value
theorem supplies a point with |f| ≤ 2h D₀/l. The h points
are separated in scaled time by at least 1/(2h). The Taylor
polynomial there has magnitude at most 2h D₀/l + C l M.

Interpolate at the h points. With origin at the maximizing
time all nodes have modulus at most one. The sum of absolute
coefficients of each Lagrange numerator is at most 2^(h−1)
and its denominator has magnitude at least (2h)^(1−h).
Restoring the factorials for derivatives gives

    M ≤ A (2h D₀/l + C l M).

Absorb the last term and integrate to get (4). This also
covers h = 1. The cell differences may change sign arbitrarily.

For example an infinite observation with no binary labels works
as follows. Partition forward time into blocks of length l, using
a common fine mesh for all three tests. At each block take the
minimum over the three pairs of the sum of absolute energy changes
on its cells. Count the block only if its initial diameter exceeds
S. For a common mesh subdivide each of the three meshes by a
common multiple. Subdivision only increases the sum and leaves
it bounded by the continuous absolute work.

For bounded motion the resulting sum vanishes at large S. For
final escape it is finite by the estimate on the nearest pair,
and positive at every sufficiently large S by sections 1 to 3,
6 and (4). For unbounded returns it diverges for every S.
Indeed apply section 4 at a section above S with time window
of length 3l. A complete grid block fits in the window but
the original witnesses need not lie inside it. Use the same
compactness argument requiring the witness in **every**
length-l subinterval of that window. Failure would give a
subsequence of bad intervals converging to a positive-length
interval of constancy on a final departure, impossible as
before. Thus on one whole block of each such visit all three
absolute works have a common positive lower bound. Its initial
diameter exceeds S because the Jacobi radius does. Equation
(4) transfers this lower bound to the minimum of the three
discrete sums. The windows are disjoint across visits.

This removes the choice of pair and the need to observe a
continuous time interval. The infinite sum remains.
