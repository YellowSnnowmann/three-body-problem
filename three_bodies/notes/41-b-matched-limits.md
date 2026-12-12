# 41. A necessary pair of complete motions for unbounded returns

Take arbitrary positive masses, negative centre energy E,
fixed angular momentum and a fixed positive distance floor d.
Suppose a motion respects the floor forever and every distant
trip returns. If the turns are unbounded, there must exist
**two complete motions** on the same level, safe in both time
directions, with matching data at parabolic infinity.

This gives a search for an obstruction to unbounded returns.
Every finite stage tests compact sets over finite times. It can
exclude a match if even one side of every candidate would have
a hit or a fast escape, forward or backward. The exclusion is
sufficient. A surviving match need not occur in the closure of
the given orbit.

I read the limit argument in [note 15](15-b-excursion.md), the
force estimates in [note 37](37-b-transit.md) and the slow
coordinates of [note 39](39-b-reentry.md). No outside source
is used. This proof and the description of the finite search
are by hand. There is no dependence on the differentiability
estimates or passage hypotheses of notes 38 and 39. No instance
of exclusion on a sampled level is claimed.

## 1. Uniform sections

Use units with G times total mass one. Keep time orientation
unchanged throughout. In the plane or in space take cross
products in three dimensions. Use relative Jacobi variables

    q,u    pair displacement and velocity in fixed index order
    Y,V    third relative to the pair centre
    r = |q|,       R = |Y|,     e = Y/R,      v = R'
    s = q × u,     h = Y × V,   L = n s + f h.

Here n,f are the two reduced masses. Write κ for G times the
pair mass. Work in the centre frame with translation removed.
Set P = Σ G mᵢ mⱼ over unordered pairs. Choose

    a > P/(−E),     V₀ > max over pairs of √(2P/(d min(n,f))),
    H > max over pairs of (|L| + n a V₀)/f.

The nearest gap is always below a by energy. Kinetic energy is
at most P/d. Considering each possible Jacobi decomposition
gives |u| < V₀ and |V| < V₀. When the pair is nearest, |h| < H.

Take S larger than the initial diameter, 4a and 1, so large that

    H²/S + C/S² < 1/2,        C = 3a²/(1−a/S)^4.

A visit is a connected interval with a specified strictly
nearest pair and R > S. The other distances exceed R−a so no
tie can terminate the visit. At an ordinary endpoint R = S.
Throughout its closure the equations give

    Y'' = −e/R² + W,             |W| ≤ C/R⁴,
    q'' = −κ q/r³ + U,           |U| ≤ 16a/R³,
    −2/R² ≤ v' ≤ −1/(2R²).

For W use the expansion at the pair centre in note 37. For U
integrate the derivative of the field of the third body, of
norm at most 2/(R−a)³, along the pair segment. In the radial
equation add |h|²/R³ to the projection of Y''. A returning
visit has one maximum. Integration from it on either leg gives

    v² ≤ 4/R.                                                       (1)

This last condition on **every** visit will constrain the two
complete motions even on their other ends.

## 2. Data that have to agree

In addition to s,h,e use the binary eccentricity vector times κ,

    A = u × s − κ q/r.

Put Z = (e,h,s,A). All four are in the same fixed axes.
Differentiation and cancellation of the central forces give

    |e'| ≤ H/R²,              |h'| ≤ C/R³,
    |s'| ≤ 16a²/R³,           |A'| ≤ 32a² V₀/R³.

Indeed A' = U × s + u × (q × U). For any part of a visit
above radius B ≥ S, between times α and ω, we have

    ∫ dt/R² ≤ 2(v(α)−v(ω)) ≤ 8/√B.

Thus between the two crossings of B the corresponding vector
differences have norms at most

    8H/√B,   8C/B^(3/2),   128a²/B^(3/2),   256a² V₀/B^(3/2).       (2)

The same bounds hold for any shorter stretch there, including
on an unending leg satisfying (1). In particular each such leg
has a limiting Z at infinity. There is no binary phase in Z.

## 3. The two complete motions

Select visits with maxima tending to infinity and pass to a
subsequence with fixed pair. Shift time to the outward crossing
of S for one sequence and to the inward crossing for the other.
Both sequences of time origins tend to infinity. In fact a
bounded interval of start times for these visits would force
arbitrarily long overlapping visits by the speed bound.
Section data lie in a compact set after taking its closure.
Pass to simultaneous limits of both sequences.

The two limiting solutions exist for all real times. For
example replace every inverse cube of distance by the inverse
cube of the larger of the distance and d/2. The resulting
field is globally Lipschitz, since the derivatives on each side
are bounded. On each fixed time interval about zero the limit
has all distances at least d and satisfies the original
equations. It has the same E,L. Both limits satisfy (1) on
every visit by continuous dependence wherever the pair is
strictly nearest and R > S. Thus neither solution has a fast
escape at either end.

The first motion goes out from S for all future time. The
second comes in to S from all past time. To see this, on the
long visits the time from either crossing to the maximum tends
to infinity by the speed bound. Also v² at S is at least
1/S−1/M by the upper acceleration bound for peak M.
On the first limiting half, R ≥ S and v ≥ 0. The strict
acceleration inequality forces v > 0 and R unbounded. On the
second half the same argument in reversed time gives v < 0
in physical time. At infinity (1)
and |h| < H give |V| → 0. Both ends are parabolic.

For every fixed B > S the crossings on these two legs are
transverse, so the original visits' crossing data converge
to them. Hence (2) holds across the two limiting motions at B.
Sending B to infinity shows their limiting Z agree. The
asymptotic binary energies both equal E by the energy identity.
The limiting binary orbit stays above the floor in the weak
sense that its minimum distance is at least d. Indeed shift
along either parabolic end towards infinity and extract a limit
of q,u. On every fixed time interval the tide tends uniformly
to zero and the complete limiting Kepler motion respects d.
It has negative energy and cannot be radial, since inward
radial fall reaches d in finite time, in at least one time
direction. Thus matching s and A really matches the ellipse
with its direction of travel, including the circular case.

## 4. A finite search for the absence of a match

Here is one construction avoiding computation of infinite-time
maps. Choose algebraic bounds as above for rational inputs.
Try all three pairs. For increasing integer B > S let
T = 4B² + 1. Search over two independent section states R = S
with the given pair nearest, the same specified E,L, distances
at least d and the closed velocity bounds of section 1.
Use the cutoff flow on [−T,T]. Require the following.

* Both motions respect the floor on the whole interval.
  At every time with any strictly nearest pair and its R > S
  impose (1) for that pair.
* In the first motion there is a time in [0,T] reaching B,
  with the selected pair nearest, R ≥ S and v ≥ 0 all the
  way from zero. In the second use [−T,0] with v ≤ 0 between
  the event and zero. Impose (2) between the two events.

A matched pair as in section 3 passes all these tests. In
particular each leg reaches B within T, since while R ≤ B
the radial speed in the direction of travel away from S
decreases at rate at least 1/(2B²) from at most 2. The
estimate (2) also follows by comparing each leg to its common
limit, using 4/√B on a single leg with endpoint speed zero.

Conversely if arbitrarily large stages are feasible, compactness
gives simultaneous limits of the two initial states for one
fixed pair. The times to B tend to infinity. The argument of
section 3 applies to each limiting half. To check the match
at a fixed intermediate radius b > S, compare both crossings
of b to their events at B by (2) with b in place of B, and
use (2) again at B. Thus in the limit the discrepancy at b
is at most twice the vector of bounds in (2) evaluated at b.
Sending b to infinity gives equality at infinity.

Infeasibility at a fixed stage is detectable by a search.
Place the two states and two unknown event times in a compact
box. All failures are open relative to this box when nearest
in the event conditions allows ties. For the conditional test
in the first bullet a failure requires strict nearest, R > S
and v² > 4/R. A failure of a path inequality can be witnessed
at a rational fraction of the tested interval by continuity.
The event equations are closed. Use squared quantities or
multiply out denominators on the relevant positive-radius
domains. Exact interval enclosures of the cutoff flow can be
refined on any finite interval. For example a Lipschitz bound
and a bound on speed in state space give Euler local error at
most their product times half the squared mesh. Iterating the
Lipschitz error estimate gives convergence at fixed T. Bounded
cutoff accelerations give the required finite boxes directly.
Subdivide inputs and refine precision and time mesh together.
Strict failures eventually discard a neighbourhood of each
failing input. Compactness gives finite rejection if no input
passes. Interleave these searches over B.

Consequently if there is no such matched pair, a finite stage
can prove that **every** motion on the level starting inside
S, respecting d and returning from every visit, stays bounded.
In fact rejection for all three choices at a common stage B
bounds every peak on visits **starting at time T or later**
by B. Otherwise use the actual two section crossings as the two
initial states. Both time windows are available. The B events
occur within T of the corresponding crossings by the acceleration
bound, including equality at a turn. All the stage tests would
pass. For earlier visits only one can straddle T, and this one
returns in finite time by hypothesis. Up to T the initial size
and speed bound suffice. Rejection at a common stage exists
in the absence case since feasibility at arbitrarily large
stages for even one pair would give a match.

One can restrict to a known closed invariant symmetry class
when it is also testable by closed constraints. For a given
motion the return and distance assumptions still need proof.
In particular a final parabolic departure would have no
incoming half to match. A match somewhere on the level also
does not decide which starts can approach it.
