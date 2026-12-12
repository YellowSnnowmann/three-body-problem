# 94. An unbounded orbit must lose nearby exact trajectories

Fix one solution with negative energy respecting a positive
distance floor. If it has arbitrarily high returns, or a
final parabolic departure, it has the following sensitivity.
On a part of a trip at radius R, even allowing **diameter
errors of order √R**, the volume of nearby starts that
track its diameter is O(1/√R). For a bounded error the
bound is O(R^(−3/2)). The comparison trajectories solve
the exact equations throughout. There are no resets of
the kind studied in [note 93](93-b-state-errors.md).

This gives a sufficient condition for boundedness through
one start. A fixed neighbourhood on which diameter histories
differ by a bounded amount is enough, even if the bound on
the diameter of the central solution is unknown. The same
holds with just a positive volume of tracking starts, and
even with errors growing as a sufficiently small power
of diameter. For each high trip the set of tracking starts
can be different.

We also get an estimate indexed by **number of returns**.
For every j the volume at a section making a jth distant
return with peak at least B is O(1/B), uniformly in j.
Section 5 states what follows without assuming independence.

I read the exterior estimates of [note 41](41-b-matched-limits.md),
the volume computation of [note 48](48-b-incoming.md)
and the return map argument of note 93. No outside source
is used. All bounds and joins in this note are by hand.
They do not show tracking at an individual rational start.

## 1. The cost in volume of specifying two radial quantities

Use centre coordinates, units with G times total mass one,
and fixed positive masses. Use bounded sets of initial
states with energy bounded above by a strictly negative
constant and bounded spin. Consider trajectories respecting
a fixed positive floor d until the intervals studied below.
Volumes may be taken either in the ambient relative phase
space or on a fixed regular energy and spin level, with
the invariant density in note 93. Constants can depend on
these choices. The ambient version does not keep the energy
or spin fixed across starts.

For a chosen nearest pair write r,R for the inner and outer
Jacobi lengths and v = R′. Take intervals I at sufficiently
large radius and J on the velocity line. Then the volume
of states with R in I and v in J obeys

    volume ≤ C |I| |J|.                                            (1)

This is uniform in the location of both intervals. The
same estimate holds for a finite union over the nearest
pair choices. In the ambient case r and all velocities
are bounded by energy and the floor. The transverse outer
velocity has size at most H/R by angular momentum. In
dimension p the outer position volume gives a factor R^(p−1)
and the transverse velocity ball cancels it. The remaining
two factors give (1).

For the level version use the window argument in note 48
section 1. Here are details of the change for intervals.
In mass coordinates the columns of position X are proportional
to the inner and outer Jacobi vectors. For noncollinear
positions the spin map on velocities has a three dimensional
kernel containing the outer radial velocity axis. Changing
the complementary velocities to spin costs the reciprocal
square root of the determinant of the map times its transpose.
This factor is bounded by

    C/R in the plane,       C/(r R² sin θ) in space,

where θ is the angle of the columns. Indeed in the plane
the determinant is |X|². In space the eigenvalues are the
two squared singular values and their sum, since the matrix
is |X|² Id − X Xᵀ. The product of the singular values is
the area of the parallelogram of the columns.

Take windows of half-width δ about each specified integral.
At fixed spin integrate over the radial component, of
interval length proportional to |J|. At fixed radial component
the energy window costs at most 4πδ in the two remaining
orthogonal kernel coordinates by the area of an annulus.
The spin windows supply the other powers of δ. The position
integral cancels the R factors and the sine, leaving a
bounded inner integral and a radial factor |I|. Collinear
positions have zero ambient volume. Divide by the integral
window volume and use compactly supported chart cutoffs
as in note 48 to get the level bound. One can enlarge both
intervals slightly and use r between d/2 and twice the prior
upper bound for the cutoff argument. Exhaust the regular
part and let the interval enlargements decrease to zero.
This argument includes regular points with collinear positions.

## 2. A time interval around a high radius

Let D(t) be the maximum pair distance on the reference
motion. At a sufficiently large radius

    R ≤ D ≤ R+a,

where a bounds the nearest gap, by convexity of the norm
at the pair centre and the triangle inequality. While D
is large the nearest pair is unique and cannot change.
All the constants can be taken common to the reference
and the candidate tracking motions.

Suppose that at time t₀ the reference has R = T large,
and throughout [t₀,t₀+τ] its radius is between T/2 and 2T.
Take a set of initial states whose exact motions respect
the floor until the end of this interval and satisfy

    |D_other(t) − D(t)| ≤ W             on this interval,

where 1 ≤ W ≤ T/8. No comparison is required outside the
interval. The other radius stays between T/4 and 3T
and differs from the reference by at most W+2a. The
nearest pair can differ between motions.

For any of these motions the outer equation of note 41
gives, with common constants,

    R″ = −1/R² + O(T⁻³).

Here the spin term is bounded by H²/R³ and the force
remainder is O(T⁻⁴). Thus the difference y of the two
radii satisfies

    |y| ≤ C W,       |y″| ≤ C W/T³,

by the derivative of the monopole force. Integration twice
from the left endpoint gives

    |y′(t₀)| ≤ 2 C W/τ + C W τ/(2T³).

For τ ≤ T^(3/2) this is O(W/τ). Therefore at the **same
time** t₀ every tracking motion has R in an interval of
length O(W) and v in one of length O(W/τ). Volume is
preserved by the fixed time map up to that time. Using
(1), the volume of all these initial states is

    O(W²/τ).                                                       (2)

Only the diameter is tracked. No bound is assumed on the
phase error, the direction of escape, or the difference
between the two spins beyond the original uniform bounds.

## 3. Consequences for one unbounded reference

At a maximum T, take τ = T^(3/2)/8. This interval fits
for large T. Indeed up to a first exit from [T/2,2T]
the acceleration magnitude is at most 8/T² and the
initial radial speed is zero. On a parabolic end use
the same τ from any sufficiently large T. The starting
speed is at most 2/√T by integrating from infinity.
Both estimates give a displacement strictly below T/2.
Thus (2) gives

    volume ≤ C W²/T^(3/2).                                         (3)

On a final positive-speed escape the velocity bound V₀
allows τ = T/(4(1+V₀)) instead. The bound is C W²/T.

In particular if there is a positive volume of exact
motions respecting the floor forever with

    |D_other(t) − D(t)| ≤ C (1+D(t))^α        for all t ≥ 0,

then the reference stays bounded for α < 1/2. If a
positive-speed escape is already excluded, α < 3/4
suffices. Indeed an unbounded motion has either unbounded
returning peaks or an unending ascent, by strict exterior
concavity. In the second case v decreases to a nonnegative
limit and the transverse velocity tends to zero. Each
possibility contradicts the appropriate vanishing volume
bound. For negative α just use the constant bound. The
conclusion also holds for a finite but unspecified C
depending on the tracking motion, by countable union
over positive integers.

For a quantitative local statement in a smooth chart of
dimension k at the reference start, a whole ball of radius
ρ ≤ ρ₀ tracking a slow trip with error W must have

    ρ ≤ C₁ (W²/T^(3/2))^(1/k)

by the positive density. Thus a neighbourhood guaranteed
to track with fixed error through all those times must
shrink to zero. The calculation does not show that a
bounded motion admits such a fixed neighbourhood.

## 4. Measuring at returns instead of matching elapsed time

On a fixed regular level use the outgoing section K
and the invariant section density λ of note 93 section 4.
Take η = 1/(2√S), so every safe returning visit reaching
2S starts on K. Number the launches at K, counting
the initial point as launch one. Count a later launch
only if the entire history up to it is safe. This numbering
may include some shorter trips. Count all binaries together.

Let H_B be the starts on K whose current visit safely
reaches a maximum ≥ B and returns safely, together with
safe unending parabolic ascents. For B ≥ 4S,

    λ(H_B) ≤ C/B.                                                  (4)

Indeed on the way out each such start spends at least
c B^(3/2) time in the shell B/2 ≤ R ≤ 3B/4. The speed
is positive and bounded by 2/√R by note 41. Along the
way the nearest pair cannot change. The map from a start
and an elapsed time in this part of its visit to the
current state is injective. In reverse time follow the
pair to the unique outgoing crossing of S on that visit.
In transverse charts the volume element of this tube is
dλ dt by flow invariance and the definition of the section
density. The tube volume is at most C √B by (1) with
a velocity interval of length at most 3/√B. Division
gives (4). All sets here are measurable by the finite
event argument of note 93, using a countable exhaustion
for unbounded times. The same estimate holds for the larger set where
a slow safe ascent reaches B with the speed bound
through B, without any condition after that event.

The first return to K is an injective partial map preserving
λ on its domain of safe segments. Pulling (4) back through
j−1 such returns shows

    λ{launch j exists and belongs to H_B} ≤ C/B                    (5)

with the **same constant** for every j. Thus if one
particular motion makes ever higher returning trips, it
cannot for each such launch index j share a fixed positive
fraction of that peak height with a uniformly positive
volume of initial section states. This statement requires
no synchronization of their flight times. A final safe
parabolic ascent has measure zero by sending B to infinity
in (5) and taking the countable union over j.

## 5. An almost everywhere bound in the trip index

Write Mⱼ for the maximum on a safe completed return at
launch j and zero if absent or incomplete. For every
δ > 0 and almost every starting point of K,

    max over j ≤ n of Mⱼ = O(n (log n)^(1+δ)),
    Σ_{j≤n} Mⱼ^(3/2) = O(n^(3/2) (log n)^(3(1+δ)/2)).              (6)

Indeed take n = 2ᵏ and B = n k^(1+δ). The volume of any
exceedance of B among the first n indices is at most
C n/B by (5). Moreover

    ∫ min(Mⱼ,B)^(3/2) dλ ≤ C₁ √B

by integrating (3/2)√t times the volume of Mⱼ > t over
0 ≤ t ≤ B, using finite section volume at small t.
The set where the truncated sum exceeds B^(3/2) therefore
also has volume O(n/B). The measures are summable in k.
The union beyond any given k has measure tending to zero.
This proves both estimates at dyadic n and monotonicity
fills in the gaps. No independence assumption enters.

The second estimate bounds total time on these completed
exterior trips up to a fixed factor. From the maximum M
on either side the radial bounds give v² ≥ 1/R−1/M.
Integrating dR/√(1/R−1/M) from zero to M gives π M^(3/2)/2.
There is no bound here on the intervening interior times.
Neither estimate in (6) is a uniform bound on all peaks.

## 6. One estimate for the whole future near incoming data

There is a stronger consequence on an initial neighbourhood
W of the type in note 48 section 2. There is a common
time T₀ > 0 such that two points of W on the same orbit
cannot be separated by time at least T₀ along a safe
segment. This follows from the backward escape exclusion
there, or from a strict past hit at the common time T₀.
Take W bounded with diameter initially below S.

For x in W let N_B(x) count **all** completed visits reaching
B before any violation of the floor. There is no observation
time bound. On the specified level we have

    ∫_W N_B(x) dν(x) ≤ C T₀/B,       B ≥ 4S.                        (7)

To see this let Z_B be the shell in the proof of (4),
including its radial speed restriction and the floor.
For each time t ≥ 0 propagate the part of W still safe
through t. Integrate its occupation of Z_B, first over
initial volume and then time. At a fixed state in Z_B the
set of possible elapsed times from W along safe segments
has diameter at most T₀ by the backward property. By
invariance, changing variables to the current state and
then integrating in time bounds the total by T₀ ν(Z_B).
This is at most C T₀ √B by (1). Each counted visit costs
at least c B^(3/2) time there, proving (7).

In particular the volume ever making even one such trip
is O(1/B) and the integral of the sum of M^p over all
completed visits with M ≥ 4S is finite for each p < 1
by summing in dyadic shells. The backward witnesses of
note 48 give such a W for ten of the original starts.
These are neighbourhood conclusions. They permit the
central rational point itself to be exceptional.
