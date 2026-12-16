# 37. Enclosing a long trip from one outgoing box

For seven of the exact starts, we can put the next distant turn
and the next inward crossing in short time intervals. We also
get a positive pair energy margin at the turn and a distance
floor throughout the trip. For example, at time about 2649
in start 1181, the calculation already gives a safe return
between times 72142 and 72173.

These are individual trips. The section is the actual distance
at a chosen step, which can be much smaller than S1. Nothing
asserts that this test passes on **later** outward legs. Nor do
the estimates rule out a hit during the next close encounter.

I read [note 15](15-b-excursion.md), the relevant code in
[settled_by](../settled_by.totum.py), [three_body_ellipsoid](../three_body_ellipsoid.totum.py)
and [what_could_be_kept_map](../what_could_be_kept_map.py).
No external paper is used. [b_transit](../b_transit.py) checks
rational comparisons. [b_transit.totum.py](../b_transit.totum.py)
checks scalar identities. The mechanical equations, integrals,
continuation argument, joins to the code and the soundness of
the ellipsoid prefix are by reading. As elsewhere in this
repository, this is a computer-assisted argument for review.

## 1. Inputs and measurements

Use draw numbers from the original list and seed `litmas`.
The generator uses floats to choose the exact rational inputs.
All bounds below are rounded **outwards** from rational intervals.
Time is measured from the original start. The far body is numbered
from zero. S is the distance of that body to the centre of mass
of the other two at the end of the prefix. The floor in the
last column is for the inner pair from that point to re-entry.

| Draw | Far | S | Maximum R | Time at maximum | Time back at S | Pair floor |
| --- | --- | --- | --- | --- | --- | --- |
| 380 | 1 | 193–194 | 388.539–388.547 | 8529–8530 | 15519–15521 | 0.146 |
| 554 | 0 | 63–64 | 67.838–67.903 | 6278–6282 | 6469–6474 | 0.465 |
| 554 | 0 | 252–253 | 6061.222–6065.556 | 531155–531767 | 1053474–1054697 | 0.442 |
| 1181 | 1 | 237–238 | 1027.332–1027.557 | 37396–37411 | 72142–72173 | 0.203 |
| 1625 | 2 | 45–46 | 153.362–153.366 | 2590–2591 | 4541–4542 | 0.064 |
| 1867 | 0 | 86–87 | 125.093–125.102 | 1591–1593 | 2634–2635 | 0.035 |
| 1922 | 1 | 336–337 | 896.075–896.140 | 29844–29849 | 56330–56339 | 0.140 |
| 1965 | 2 | 143–144 | 168.735–168.742 | 2744–2745 | 3914–3915 | 0.169 |

Two [float records](../data/b_anypair_cases.csv) are especially
misleading. For 554 and 1625 the [float follower](../b_anypair_map.py)
stops when R exceeds 10000, at reported times 36670 and 3920.04.
Both lie well inside the respective longer certified excursions. The pair
gap stays below 3, so by the triangle inequality every mutual
distance is below 6069 in the first case and below 157 in the
second. The distance of any body to the other two's centre of
mass cannot exceed the diameter. Thus neither float event is
an event of the exact motion at that time. A later escape is
still possible.

Run from the repository root.

~~~sh
uv run python three_bodies/b_transit_sample.py --replay --jobs 5
uv run python three_bodies/b_margin_drop.py
uv run pytest tests/test_b_transit.py tests/test_b_departure.py
uv run totum --evidence three_bodies/b_transit.totum.py
~~~

[The replay](../b_transit_sample.py) loads the existing programs
with the same loader as the sample generator. It takes 20480
accepted steps at 224 bits except on draw 554 (20032 and 28672
steps at 320 bits) and 1625 (20480 steps at 320 bits). Every step has to
clear the 1/1000 lower bound for all three pairs throughout
the step. Any near-hit report aborts certification, including
one falling inside the solver's 1 percent tolerance. Every
position and velocity interval at the final step is rounded
out to multiples of 2⁻⁶⁴. These endpoints and the exact time
must reproduce [the saved data](../data/b_transit.json).
Without `--replay` only the exterior calculation is repeated.
The earlier boxes are then inputs. No float forecast enters
the proof.

## 2. Radial comparison

Take G = 1. Write m for the pair mass, c for the far mass,
K = m+c, A for the product of the two pair masses, n = A/m,
f = mc/K and ν = n/m. Use q,u for the pair displacement and
velocity and Y,V for the third relative to the pair centre.
Write r = |q|, R = |Y|, v = R', and h = Y ∧ V for the outer
specific angular momentum. Subscript 0 denotes the outgoing
box time and S = R₀. Use the full centre energy E.

Try r < a, with 2a < S. For R ≥ S the outer acceleration and
the positive outer potential divided by f are

    Y'' = −K Y/R³ + W,          K/R + Ψ,
    |W| ≤ C/R⁴,                 |Ψ| ≤ K ν a²/(S−a)³ = P,
    C = 3 K ν a²/(1−a/S)⁴.

Indeed expand at the pair centre as in note 15. The weighted
linear term cancels and the weighted mean squared displacement
is ν r². The second derivatives in any unit direction of the
inverse distance and the inverse-square field have norms at
most 2/distance³ and 6/distance⁴ respectively.

Try also |h−h₀| < D. Define

    D = 8C/(S √(K S)),
    j₋ = max(0, |h₀|−D)² − C/S,      j₊ = (|h₀|+D)² + C/S.

Require j₊ < KS/2 and K+C/S² ≤ 2K. Then

    −2K/R² ≤ −K/R² + j₋/R³ ≤ R'' ≤ −K/R² + j₊/R³ ≤ −K/(2R²).

With v₀ > 0 and b = K/S − |V₀|²/2 > 0 the initial speed
is less than √(2K/S). The descent speed is at most 2√(K/S)
by integrating the lower acceleration bound from the maximum.
On any prefix up to re-entry,

    |h−h₀| ≤ C ∫ dt/R³ ≤ 2C (v₀−v)/(K S) < D.

The pair angular momentum therefore changes by at most f D
in norm, by conservation of the total angular momentum vector.
This closes the second trial bound as long as the first holds.

## 3. Binding, spin and radius

Freeze the angular momentum term at its initial value. Put

    B = v²/2 + |h₀|²/(2R²) − K/R,
    J = (2|h₀|+D)D/(2S²),            ε = J + C/(3S³).

Initially B = −b. Its derivative is v times

    (|h|²−|h₀|²)/R³ + W·Y/R.

Integrating in R costs at most ε on each monotone leg. The
actual specific Kepler energy differs from B by at most J.
Thus the inner energy is at most −p, where

    p = −E − f(b + 2ε + J + P).

Require p > 0 and spin floor l = n |q₀ ∧ u₀| − f D > 0.
The transverse kinetic energy gives

    p r² − A r + l²/(2n) ≤ 0.

Require the lower root above 1/1000, the upper root strictly
below a and S−a > 1/1000. Starting with r₀ < a, these
inequalities and section 2 prevent a first failure of either
trial bound, and bound all velocities by energy. Smooth
continuation follows. The code searches for a suitable a,
rechecking the bounds each time. When using a box we take
the lower endpoint of S in error bounds and upper endpoints
where needed. For example j₊ uses the upper endpoint of |h₀|
and j₋ the lower.

Require b > ε. Then B stays strictly negative on ascent,
bounding the radius by K/(b−ε). The upper bound on R''
forces a finite turn, followed by finite re-entry. At the
turn with radius M,

    e = K/M − |h₀|²/(2M²) ∈ [b−ε,b+ε],
    M = (K + √(K²−2 |h₀|² e))/(2e).

Use the larger root since M ≥ S and |h₀|² < KS/2. At that
turn the margin E_pair − E is at least f(b−ε−J−P).
On re-entry the specific Kepler binding lies between
b ± (2ε+J). We require positive lower bounds for both.
These are bounds on the actual three-body motion.

## 4. The two clocks

On **either** leg integrate the acceleration comparison
from the turn. The squared radial speed lies between the
values at j₊ and j₋ respectively of

    2K(1/R−1/M) − j(1/R²−1/M²)
      = 2K(M−R)(R−l)/((M+l) R²),     l = Mj/(2KM−j).

Here l is a comparison radius which may be negative. The
integral of inverse speed from S to M is

    √((M+l)/(2K)) [ (M+l)(π/2−arcsin √y) + (M−l)√(y(1−y)) ],
    y = (S−l)/(M−l).

Substitute R = l + (M−l) sin² θ. The integrand in θ is
2R times the constant square root. This formula uses the
same true M on both legs, with the interval from section 3.
Adding two copies of the resulting time interval is safe even
though the physical times can differ.

The program uses π = 16 arctan(1/5) − 4 arctan(1/239),
by the tangent addition formula with the angle π/4 in the
first quadrant. Each arctangent is bracketed by consecutive
alternating partial sums. For y ≤ 1/2 the arcsine series after
removing √y starts at 1. Its successive term ratio is
y(2i+1)²/((2i+2)(2i+3)), by integrating the binomial series.
It is at most 1/2, so the remaining sum is bounded by the last
included term. Above 1/2 take the complementary angle.

## 5. A separate test on the escape side

[b_departure](../b_departure.py) keeps a lower bound on the
transverse speed and uses the exact mass-weighted collinear
upper bound on the outer pull. Its docstring gives the hand
proof, including a finite integral for the total future torque.
For the masses 1,3,2 and positions of note 15 it certifies
permanent safe departure at initial outward speed 347/1000
and zero transverse speed. It also does so at outward speed
1/5 with transverse speed 7/20. The earlier radial test is
inconclusive on both. Neither example is a new classification
of a waiting start.

## 6. A drop of more than a factor of 87 without changing the far body at the turns

On draw 554 the two rows are **consecutive turns above radius
64**, allowing any choice of far body. At both, body 0 is far.
The second radius exceeds 89 times the first. For the margins
m₁,m₂ = E_pair − E at those turns,

    87.889 ≤ m₁/m₂ ≤ 89.529.

[The calculation](../b_margin_drop.py) checks the rational bounds
used below. Divide the lower bound of section 3 for either margin
by an upper bound for the other. For an upper bound at a maximum
M use f(1/M + a²/(4(M−a)³)), since the outer kinetic energy is
nonnegative, K = 1, ν ≤ 1/4 and we may take a = 7/2. Both
transits certify smaller pair sizes. The ratio may also be read
as the ratio of the margins normalized by the common −E.

Here is the proof of consecutiveness. At each instant choose
a nearest pair and use the distance R of the third to its centre.
The nearest separation is less than a, since the sum of all
three mass products divided by −E is less than a. If R > 30
then both other gaps exceed R−a and the nearest pair is unique.
Thus on each connected visit to R > 30 this choice stays fixed,
and an endpoint in the interior of the time interval has R = 30.
Formally one may take the disjoint open sets for the three
choices, requiring the given pair to be strictly nearest.

Let t₀,t₁ be the two outgoing box times. They are less than 2750
apart. From the first maximum to its re-entry time u the strict
descent is known. From t₁ to the second maximum the ascent is
known. It remains to check the interval [u,t₁], of length less
than 2368, with both endpoints lying in R > 30.

On any visit to R > 30 the force error constant of section 2
is at most 16 by substituting S = 30 and a = 7/2. This needs
only the bound on the nearest separation. In particular

    R'' ≥ −1.05/R²,     |h'| ≤ 16/R³

where h' here is the physical time derivative. At both box
times |h| < 3/2. On the visit containing u, integrate from
t₀ through u. On the visit containing t₁ integrate backwards
from t₁. Within the interval under consideration the bound is

    |h| < 3/2 + 2750 · 16/30³ < 4.

Hence R'' ≤ (−1 + 16/30 + 16/30²)/R² < 0 on those visits.
They must be distinct since u is inward and t₁ is outward.
Neither can contribute another maximum in [u,t₁].

The last ascent from radius 30 to the box at t₁ with S > 252
takes more than 1740 time units. Indeed v₁² < 2/S and the
lower acceleration bound give v² ≤ 2.1/R on that ascent.
The time is at least

    2(252^(3/2) − 30^(3/2))/(3√2.1) > 1740.

On any intervening visit with maximum P ≥ 64, the stretch from
P/2 to P and back alone costs at least 2 P^(3/2)/√2.1.
On each monotone part integrate from a zero of radial speed at
its higher end, obtaining v² ≤ 2.1(1/R−1/P) ≤ 4.2(P−R)/P²
when R ≥ P/2. This also works with extra local extrema,
since each speed is compared to an extremum no higher than P.
Integration in radius gives the claimed lower bound even if
some radii are traversed repeatedly. It exceeds 2368−1740.
There is no time for such a visit.

This says nothing about which binary was nearest throughout the
intervening close passage. Also 64 is far below the original S1
for this start. The example refutes a small relative loss bound
at this smaller section. It does not disprove a uniform positive
margin over infinitely many turns.
