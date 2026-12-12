# 92. Can an arbitrarily distant return lead back to itself?

We give a finite search that addresses **all later trips**
of one exact start, allowing changes of binary. A successful
stage bounds the **number** of trips above a specified
radius. The bound is uniform over every safe prefix. It
need not bound the duration or radius of those exceptional
trips.

The obstruction to success has an exact description.
A parabolic match of [note 41](41-b-matched-limits.md)
must be accessible from the given state by arbitrarily
accurate chains of orbit segments. After re-entry it must
also be possible to get back to the same launch by such
chains. A finite graph can exclude this even if an entire
family of safe matches lives elsewhere on the level.

I read notes 41 and [42](42-b-retrograde.md), the circle
argument of [note 13](13-j-hill.md) and the force bounds
of [note 37](37-b-transit.md). No outside source is used.
The mechanics, compactness and construction of the graph
from the flow are by hand. [The graph code](../b_return_graph.py)
constructs and checks ranks once given the edges. The
[component test](../b_confined_pair.py) and
[example](../../tests/test_b_confined_pair.py) use a direct
inequality to verify a two-vertex graph. The general interval
search below is a mathematical algorithm, not implemented
here.

## 1. Compressing a whole excursion to a single edge

Fix a negative energy, angular momentum, masses and floor d
as in note 41. Use its centre frame and units with G times
total mass one. Use the bounds a on the nearest gap, V₀ on
all Jacobi speeds and H on exterior angular momentum from
its section 1. Take S so large that the estimates there
apply already at S/2, and

    S > 8 (1 + a + V₀ + initial diameter).

Use the compact state set X on the specified level with
all gaps at least d and diameter at most 3S. The initial
state x₀ belongs to X. Positions and velocities are bounded
in the centre frame. Use the ordinary maximum norm on
states. Define three kinds of directed edges between states
of X. All physical segments below must respect d everywhere,
including endpoints.

* A local edge follows the solution for any time in [1,2],
  staying in X.
* A finite excursion edge follows one nearest binary with
  outer radius R from S outward to its return to S. Require
  R ≥ S throughout and maximum M ≥ 2S. The two endpoint
  states are in X. Label the edge by 1/M.
* An infinite excursion edge goes from an outward crossing
  of S to an inward crossing of S with the **same** binary.
  From the first crossing there is a parabolic ascent to
  infinity and to the second there is an incoming parabolic
  leg from infinity. The two legs stay at R ≥ S with the
  indicated pair nearest, respect d and have the same
  limiting outer direction, outer specific spin, inner
  specific spin and eccentricity vector. Label it by zero.

For clarity a parabolic leg means monotone radius tending
to infinity at its infinite end and outer speed tending to
zero. An infinite edge is a formal join, with no asserted
motion through infinity. Give local edges the separate
label 1. Write K for this labelled relation.

Every actual safe solution on which all visits return gives
an infinite path from x₀. Use a finite excursion edge for
every visit reaching 2S. Between these edges the diameter
is at most 2S+a since a nearest pair is always available.
These intervening times are at least one. Indeed at an
incoming crossing of S the pair stays nearest while above
S/2, the radius decreases by strict concavity, and the
speed bound prevents reaching S/2 within one time unit.
The initial state is also at least one unit of time from
any outgoing crossing of S. Any length at least one is a
sum of times in [1,2], as is clear by division by its
integer part. The same construction works up to the last
completed large excursion of any safe prefix. There may be
an unfinished visit after it.

Local edges may also permit other encodings. Nothing in
the proof requires the path to be unique. For the converse
direction needed below, concatenating exact successive
finite edges follows an actual orbit by uniqueness. Their
durations are at least one by the speed bound.

## 2. A compact relation and finite enclosures

For a finite excursion the radial speed v decreases
strictly and

    −2/R² ≤ v′ ≤ −1/(2R²),        v² ≤ 4/R.

The second bound follows by integrating from the maximum.
It holds also for a parabolic leg by integration from
infinity. Recall the bounds of note 41 (2) on changes in
the matched data Z = (direction, outer spin, inner spin,
inner eccentricity vector times κ). Write them as the
vector Δ(B) of upper bounds above radius B. They tend
to zero. For a parabolic match the differences between
the two events at B satisfy the same bounds by adding
the estimates from the two tails, each costing at most
half Δ(B). No match of the inner phases is used.

Here are finite closed tests for enclosing K, indexed by
an integer B > 2S. Retain the local edges. For excursions
use the union of the following two tests.

1. Test actual excursions with 2S ≤ M ≤ B, keeping
   their labels 1/M. Duration at most 8B² suffices since
   |v| ≤ 2/√S and −v′ ≥ 1/(2B²). Take the two endpoint
   times and a maximum time as variables with v = 0
   at the maximum.
2. From the first endpoint forward and the second backward
   test monotone increases from S to B in times at most
   4B² each. Require the pair nearest, the floor, the
   radial speed bound v² ≤ 4/R and the comparison Δ(B)
   between the two events at B. Allow any label in [0,1/B].

Both include equalities. The second test includes every
finite excursion with M ≥ B and every infinite edge.
In all tests use the flow with a Lipschitz cutoff inside
d as in note 41. Path inequalities concern compact time
intervals and are closed by continuous dependence. One may
allow ties for nearest since there cannot be one at R ≥ S
with this pair nearest. Thus each finite test is compact
after projecting out the event times.

For a sequence of passing edges with B tending to infinity,
any convergent subsequence of states and labels gives a
member of K. For a positive excursion label the maxima
and hence durations are bounded. For label zero the radii
reached in both directions tend to infinity. Both event
times go to infinity by the speed bound. On fixed time
intervals each limit is a monotone exterior leg. Strict
radial concavity rules out a bounded radius and the speed
bound gives zero limiting speed since |h| is bounded.
At any fixed b > S the two crossings of b eventually
exist and converge by transversality. Their Z difference
is bounded by 2Δ(b) plus an error tending to zero, using
the two intermediate arcs and the comparison at B, or
simply by Δ(b) on genuine excursions. Sending b to infinity
proves the match. This proves the assertion, and proves
compactness of K by applying the same tests to members
of K itself.

Infeasibility of a finite test with endpoints restricted
to given closed boxes can be detected as in note 41.
In brief, use the compact box of state and time variables
and subdivide. Any failure is strict, with a path failure
witnessed already at a rational fraction of the interval.
Use refining outer enclosures for the cutoff flow, for
instance the Euler error bound of note 41. A finite cover
of strict failures suffices. For rational input the units,
level and constants can all be given by algebraic numbers
with rational enclosures. One never has to validate equality
of two computed trajectories to discard an impossible edge.

## 3. The graph test

Cover a compact ambient box containing X by finitely many
closed boxes of small diameter with overlapping interiors.
Take a separate initial vertex representing the singleton
{x₀} with no incoming edges. Include an unmarked edge from
it to each box containing x₀. For each ordered pair of
boxes, and also from this initial vertex, allow

* an unmarked edge for a local edge or test 1 of section 2,
* a marked edge for test 2.

Here and below an edge is allowed until all the corresponding
possibilities have been excluded. One may retain extra edges.
At M = B use the marked copy when counting a physical visit.
Labels away from zero need not be stored. All actual completed
visits reaching B can therefore be counted along one path
as marked edges.

Assign nonnegative integers to a set of vertices containing
the initial vertex and closed under all outgoing edges.
Require that ranks weakly decrease on every edge of that set
and strictly decrease on marked edges. An initial rank m
certifies at most m completed visits reaching B, on **every
safe prefix of this start**. In particular under NOHIT and
return of every visit, the motion stays bounded. Indeed
the other trips are bounded in diameter by B+a, and the
finitely many exceptions all have finite maxima. A final
departure needs separate treatment.

Such ranks exist exactly when no reachable directed cycle
contains a mark. Necessity follows by adding the inequalities.
For sufficiency take the maximum number of marks on any
path starting at each reachable vertex. Repeated vertices
can be removed without losing marks. With n reachable
vertices only n−1 edges are therefore needed. The code
relaxes the edge inequalities from initial zero ranks.
After j sweeps each rank bounds from above the counts on
paths of length at most j, and is itself the count on some
path. Thus a change in sweep n certifies a marked cycle.
The separate verifier checks just the rank inequalities
and closure. [The tests](../../tests/test_b_return_graph.py)
include every graph on two vertices allowing either or
both labels on each directed edge.

Increase B to infinity and shrink the boxes to points.
Run the searches for edge deletions in parallel over the
stages, retesting the ranks as edges disappear. This is a
finite procedure in every successful case.

## 4. Exactly when the search succeeds

For ε > 0, an ε-chain from x to y is a finite list of
edges of K with gaps less than ε. Include the gap from x
to the first source, the gaps from each target to the
next source and the last gap to y. An empty list is
allowed when x and y are within ε. Take the edges in
their indicated time direction. Write x ⇝ y when such
chains exist for every ε > 0.

The procedure with the tests of section 2 and exhaustive
edge deletions succeeds **if and only if** there is no
infinite edge (p,q,0) in K with

    x₀ ⇝ p,             q ⇝ p.                                     (1)

For the proof, take covers by overlapping boxes so that
any two sufficiently close points of X belong to a common
box. For example use closed doubled grid cubes centred
at the centres of the covering grid cells. The initial edges
to boxes containing x₀ permit starting at the exact point
within any such box.
There are no other transitions without physical tests.

Suppose (1) holds. At any one stage take chains with
sufficiently small gaps. Choose a common box at each gap
to realize each chain as a graph path. At the join to
the infinite edge the box must accommodate the endpoint p
and possibly both nearby approximations to p. Choose the
gaps small enough that a ball of twice the gap radius
about any point is contained in one box, as is possible
with the doubled cubes. Use the same box at p for the
two paths. The infinite edge is marked at every stage.
It belongs to a reachable cycle, so no rank is possible.

Conversely, suppose there is no success. At each stage
consider the ideal finite graph after deleting all infeasible
edges. If it admitted ranks, the finitely many needed
deletions would eventually succeed. So it has a reachable
marked cycle. Select a marked edge of the cycle, a path
from the start to its source and the rest of the cycle
from its target back to its source. Take witnesses in
section 2 for each transition. Along a subsequence the
selected marked edges converge to an infinite edge (p,q,0)
by compactness and their label bound.

At stage j every witness is within o(1) of an edge of K,
uniformly as j tends to infinity. Otherwise a subsequence
at distance bounded below would have a limit in K by
section 2. Replace each witness by a nearby edge of K.
The new gaps are at most twice this uniform error plus
the mesh, with the endpoint convergence errors added
at p and q. The first unmarked move to a box containing
x₀, if present, can be dropped. The number of transitions
does not multiply the bound on the largest gap. This
gives the chains in (1).

This obstruction implies the match of **complete** motions
in note 41. To see this, concatenate the marked edge and
an ε-chain back to its source, and repeat in both directions.
Pass to a limit as ε decreases to zero, by compactness of K
and a diagonal selection on each finite list of edge indices.
The result is a doubly infinite path through the given
infinite edge with no gaps. Trace backwards from p through
the preceding finite edges, continuing on the incoming
parabolic leg if another infinite edge is reached. Infinite
lists of finite edges have infinite duration. This gives
the whole past of the outward motion, and similarly the
whole future of the incoming one from q. A visit extending
to infinity must be one of the parabolic legs. The local
edges stay within diameter 3S and finite excursion edges
end back at S. On any returning
visit the radial speed bound follows from the maximum.
Thus both complete motions obey the restrictions in note 41.

The converse assertion about **actual** unbounded visits
would be stronger than (1). The chains have errors at
arbitrarily many joins. They need not shadow the initial
orbit. In particular failure of all the graph tests gives
no verdict that the motion makes unbounded returns.

## 5. A two-vertex certificate

Here is a direct way to check the graph hypotheses on a
class of levels. It also supplies a bound on the entire
safe prefix even if the next visit would fail to return.

Use G = 1, masses m,n,c, pair distance r and outer Jacobi
radius R with c outside. Write

    A = mn,      B = (m+n)c,     P = A+B,
    u = A/(m+n),       f = B/(m+n+c),      W ≤ −E,    W > 0.

Here u and f are reduced masses. Write L for total angular
momentum in the centre frame. Require

    4r₀ < R₀,              2Wd > A,
    2W |L|² > (4A + 4B/3)² (f + u/16).                           (2)

The wall of note 13 gives 4r < R for all time before
a hit. At equality the positive potential magnitude U
is at most (4A+4B/3)/R and inertia I = u r² + f R².
Cauchy gives |L|² ≤ 2I(U−W), so 2W |L|² ≤ I U² by
(U−2W)² ≥ 0. This contradicts (2). On the inner side,
W ≤ U ≤ (A+B/3)/r, so r ≤ D = (A+B/3)/W.

Choose R* ≥ max(R₀,2D) so that

    δ = 2W − A/d − 2B/(R*−D) − 2u c D²/(R*−D)³ > 0.

This is possible by (2). On any safe interval with R ≥ R*
write q for the pair displacement and T for the differential
force from the third body per unit mass. Its norm is
at most 2cD/(R*−D)³ by the field derivative. The binary
energy Eᵢ is at most −W+B/(R*−D) by the full energy.
Consequently

    u (r²/2)″ = 2Eᵢ + A/r + u q·T ≤ −δ.

The midpoint bound for this second derivative on any
interval of length t gives δ t²/(8u) ≤ D²/2 by the
nonnegative endpoint values. The time above R* on one
such interval is therefore at most 2D√(u/δ). The speed
bound |R′| ≤ √(2P/(df)) now gives

    diameter ≤ R* + D + 2D √(2P u/(δ d f)).                       (3)

Every interval starts at R* or at the initial time. This
uses no assumption that a hit is avoided indefinitely.

For a graph certificate on the level use two regions
4r < R and 4r > R. They are closed relative to X by
(2), and no physical edge can join them. At sufficiently
large distances on the first side only the indicated
binary can be nearest, since R−r > 3r. Its exterior
intervals cannot extend to infinity by the same duration
bound, even when the interval starts already above R*.
Hence infinite edges cannot connect the regions either.
Take S large enough that any excursion on the first side
would stay above R* and require more than the duration
bound merely to reach 2S. Then there are no such edges.
Allow both labels on self-loops on the other side. With
the initial vertex identified with the first region, a
single rank zero on that region certifies the graph.

This is also an exclusion by (1). The two compact parts
of X have positive separation whenever both are present.
Small gaps cannot leave the initial side. Thus the full
search must eventually succeed even without specifying
these regions in advance.

## 6. A level with a match that cannot be used

Take the following rational data, with G = 1 and
d = 1/1000. The initial pair centre is at rest at the
origin, and the positions and velocities are recovered
by the mass shares in the usual Jacobi coordinates.

    m = 989/1000,       n = 1/1000,       c = 1/100,
    q = (51/50000,0),   q′ = (0,623/20),
    Y = (1/10,0),       Y′ = (0,16/5).

The exact tests give .533248 < −E < .533249. For
the first two bodies the limiting binary axis mn/(−2E)
is below d. Conditions (2) hold, and (3) gives a diameter
below .5533 over the safe prefix. For the **other** pair
of masses m and c the limiting axis exceeds .009 and the
spin parameter of note 42 exceeds 41. That pair satisfies
all the hypotheses of note 42, including its mass ratio
and distance conditions. Under its hand argument there
are safe complete matched motions and repeating motions
of arbitrarily large size on this same level.

Thus excluding every match on the entire level would fail.
The component of the specified start still excludes even
a single journey beyond the displayed bound while safe.
The start could hit. The calculation does not show that
the initial pair stays above d for all time.

## 7. A one-sided test including final departures

Now assume NOHIT and no escape with positive limiting
speed. Drop the assumption that all visits return. There
is a second version of the graph test. Its success gives
a diameter bound B+a for **all time**, with no exceptional
trips. Its obstruction has a description that does not
use any formal jump at infinity.

Use the previous graph and also flag any box that could
start just the **outgoing half** of test 2 of section 2.
Require only a safe ascent from S to B with v² ≤ 4/R.
Use the same time bound and the same exhaustive exclusions.
Stop successfully when no flagged box is reachable.

Indeed consider the first visit reaching B. Every previous
large excursion has returned and can be encoded as before.
If the current visit returns, integration from its maximum
gives v² ≤ 4/R. If it never returns, strict concavity forces
a monotone unbounded ascent with a limiting radial speed.
A positive limit gives fast escape since |h| is bounded,
the transverse speed tends to zero and the pair stays
bounded. In the remaining case integrate from infinity to
get the same bound. Thus the outward crossing would be in
a reachable flagged box. All motion before any such visit
has diameter at most B+a.

Use ⇝₀ for chains as in section 4 with **finite edges
only**, including local ones. The one-sided search fails
at every stage exactly when

    x₀ ⇝₀ p for some safe outward parabolic leg starting at S.      (4)

The implication from (4) uses overlapping boxes as before.
For the reverse, take paths to flagged boxes in the ideal
graphs. Their terminal witnesses converge along a subsequence
to a safe parabolic ascent by the one-leg proof in section 2.
Replacing transitions by nearby edges of K gives x₀ ⇝ p
for its source p. If the approximating chains include
infinite edges, stop each at the **first** such source
instead. Those sources also launch parabolic legs. Together
with p they range over a compact set by the one-leg argument.
A subsequential limit now gives (4), since the truncated
chains before these sources use only finite edges.

This is an exact limitation of the proposed method. The
terminal state p in (4) can be approached with small resets
at arbitrarily many intermediate states in the compact
region. The resulting cumulative error need not be small.
For the actual trajectory, no resets are permitted. To
prove Leaf B from these tests in general one would need,
among other things, to distinguish the accessible sets
with and without these errors.
