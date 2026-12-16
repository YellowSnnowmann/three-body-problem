# 15. What one outward crossing can guarantee

For Leaf B, the difficult step is to carry a condition through the next close encounter.
Here is a condition we can check **before** a distant trip. It gives a return, an upper
bound on the turning radius and a lower bound on all three distances until re-entry.
There is also a necessary condition on the limit of arbitrarily long returning trips.

The scalar inequalities are in [b_excursion](../b_excursion.totum.py) and
[b_radial](../b_radial.totum.py). The joins below are by hand. In particular the checker
does not derive the vector equations from Newton's law, integrate the spatial Taylor
remainders, prove the continuity arguments, or verify the provenance of the saved runs.
I read the relevant parts of [fact_what_is_left](../fact_what_is_left.totum.py),
[j_nohit](../j_nohit.totum.py), [j_trip](../j_trip.totum.py) and
[b_anypair](../b_anypair.totum.py). No external paper is used.

## Two exact answers to the energy question

Take G = 1. Three equal masses 2/5 at positions −1, 0, 1 with velocities −1, 0, 1
have E = 0. At time t the positions are −q, 0, q with q = (1 + 3t/2)^(2/3).
The middle forces cancel and q'' = −1/(2q²). All distances diverge.

For E < 0 use the following planar start. Subtract the common centre position and
velocity if desired. This leaves all relative coordinates unchanged.

| Mass | Position | Velocity |
| --- | --- | --- |
| 1 | (−3/4, 0) | (0, −3/2) |
| 3 | (1/4, 0) | (0, 1/2) |
| 2 | (100, 0) | (w, 0) |

The energy in the centre frame is
−3/2 + 2w²/3 − 2/(100 + 3/4) − 6/(100 − 1/4).

* With w = 1 the third escapes and no distance ever drops to 1/1000.
* With w = 3/10 the third turns at R ≤ 500 and returns to R = 100.
  There is no hit on this excursion. Its subsequent fate is open here.

Both have E < −9/10. The proof of these statements follows below. The escaping
case has speed to spare, so it falls outside the remaining open branch.

## A distance threshold independent of the hit cutoff

Work in the centre frame. Fix the pair 1,2. Let r be its separation, R the distance
of body 3 from its barycentre, s the magnitude of its angular momentum and L the
magnitude of total angular momentum. Take 0 < W ≤ −E and put

```text
K = G(m1 + m2 + m3)        A = G m1 m2           B = G m3 (m1 + m2)
n = m1 m2/(m1 + m2)        f = B/K               a = 2 A/W
H = (L + sqrt(n A²/W))/f
S ≥ max(4a, a + 2B/W, 8H²/(3K)).
```

Start anywhere with R ≥ S and r ≤ a. Both far distances exceed R − a since
each offset from the barycentre is strictly less than r. Thus the magnitude of
the far potential is less than W/2. Subtracting the nonnegative outer kinetic
energy gives E_pair < −W/2. The transverse part of the pair kinetic energy gives

```text
s²/(2 n r²) − A/r ≤ E_pair < −W/2,
s² < n(2 A r − W r²) ≤ n A²/W.
```

Hence r < a, even at a supposed first equality. By continuity these bounds persist
while R ≥ S and the solution exists. The pair is uniquely nearest there. The outer
specific angular momentum h satisfies f h ≤ L + s, so h ≤ H. This uses the angular
momentum decomposition in Jacobi coordinates. It avoids a bound on the speed at a hit.

For each end of the pair write t = D/R for its distance D from body 3, and p for
its squared offset divided by R². The cosine of the angle between the two lines
from body 3 to the end and to the barycentre is (1+t²−p)/(2t) ≥ 15/16.
The mass-weighted mean of t² is 1 + mean(p) ≤ 17/16 by cancellation of the offsets.
Since 1/t² ≥ 2−t², the radial pull g in units K/R² is at least 225/256 > 7/8.
It is at most 16/9 since t ≥ 3/4. Using R'' = h²/R³ − g in physical units gives

```text
−2K/R² ≤ R'' ≤ −K/(2R²).
```

## Spin loss without a time limit

Measure distance in S, time in sqrt(S³/K), and pair spin in
Q = n G m3 a²/(S sqrt(K S)). Write x = R/S, v = dx/dimensionless time, and z
for one fixed component of the pair spin divided by Q. Primes below use this time.

The difference of the third body's fields at the ends of the pair gives the
torque after crossing with the pair vector and multiplying by n. Integrate the
directional derivative of F(Y) = Y/|Y|³ along the segment. Only its part perpendicular
to the pair contributes. Its norm is 3 |cos θ sin θ|/|Y|³ ≤ 3/(2|Y|³), with θ
the angle to the pair. Split at the barycentre. At fraction t along either half
of its own length, |Y| ≥ R(1 − t/4). The average of (3/2)(1 − t/4)^−3 is 7/3.
The two lengths sum to r, and the cross product contributes another r. Thus

```text
|z'| ≤ 7/(3x³),       v' ≤ −1/(2x²),       (z − 14v/3)' ≥ 0.
```

This is the useful cancellation. A long time near the turn costs only the
change in radial speed. On descent v² − 4/x cannot rise, by the lower radial
acceleration bound. From a turn at radius T in physical units this gives
v ≥ −2 sqrt(1 − S/T) until re-entry. Project along the spin at the turn.
The maximum loss on **either** side of that turn, using time reversal, is

```text
(28/3) Q sqrt(1 − S/T).
```

In reverse time choose the axis along the reversed spin. For a test made before
the turn, take the axis along the spin at the outward crossing. A sufficient
condition for safety throughout the excursion is

```text
S − a ≥ d,       s_start > sqrt(2 n A d) + (14/3) Q (v_start + 2).
```

Indeed v ≥ 0 on ascent and v ≥ −2 on descent. The spin bound then forces r > d
by s² < 2 n A r. These arguments apply up to a supposed first hit and exclude it.
The distances bounded away from zero give bounded velocities by energy, so
the motion continues on every finite time interval until re-entry. On descent
v becomes strictly negative and keeps decreasing, so re-entry takes finite time.

## A sharper return test using the outer energy

Let e = |V|²/2 − 1/x in scaled units, where V is the relative velocity of the
third body about the pair. Define b = 3(a/S)². The outer acceleration differs
from the point-mass field by at most b/x⁴. To see this, Taylor expand F at the
barycentre displacement. The mass-weighted linear term vanishes. In direction
u of unit length, writing j = Y/|Y| and c = u·j, the second derivative times
|Y|⁴ is (15c²−3)j − 6cu, of norm at most 6. The segment stays at distance at
least 3x/4 and the weighted mean squared offset is at most (a/S)²/4.
The Taylor remainder factor 1/2 gives the stated bound.

On ascent the transverse speed is at most sqrt(3/8)/x < 5/(8x). Work is the
dot product of V with the acceleration error. Consequently

```text
|e'| ≤ b (v + 5/(8x))/x⁴,
C = e + b (1/(3x³) + 5v/4),        C' ≤ 0.
```

The derivative of the first correction cancels the radial work bound. The
second uses v' ≤ −1/(2x²) and x ≥ 1. If C ≤ −η < 0 at the outward crossing,
then −1/x ≤ e ≤ −η throughout ascent. Thus **T ≤ S/η**. The acceleration
is bounded above by a strictly negative constant until the turn, so it occurs
in finite time under the safety condition. At the turn the far potential
magnitude is at least 4B/(5T) and kinetic energy at most 3B/(16T).
Hence E_pair − E ≥ B/(2T) ≥ Bη/(2S).

For both examples above use W = 9/10, S = 100, K = 6, a = 20/3, L = s = 3/2.
Both pass the safety test with d = 1/1000. At w = 3/10, v² = 3/2 and C ≤ −1/5,
giving the claimed return. At w = 1, v² = 100/6. On ascent v² − 4/x cannot
decrease. Its positive initial value keeps v positive and bounded away from
zero forever. All example comparisons are exact in b_excursion.

## A necessary limit for unbounded returns

Assume E < 0, NOHIT with fixed d > 0, and every exterior trip returns. Choose
a fixed S for each possible pair as above, larger than its initial R. Then
**unbounded size is equivalent to the closure of the outward crossing states
containing a state that escapes with zero limiting relative speed**. Take the
three sections separately and require r ≤ a. This argument is by hand.

* Arbitrarily large sizes give arbitrarily large R with a fixed near pair on a
  subsequence. Indeed some pair has r ≤ (A+B)/W by energy. For large size the
  other two distances grow, so the far potential falls below W/2 and r < a.
  Follow back until R = S. The strict pair bound prevents exit through r = a.
* At that section, positions in the centre frame are bounded. Velocities are
  bounded by energy and d. Extract a converging subsequence of crossings whose
  turn radii tend to infinity. Time to the turn diverges by the speed bound.
  Solutions converge on each finite interval. For example replace each force
  denominator |Y|³ by max(|Y|,d/2)³. The resulting field is globally Lipschitz
  by its bounded derivatives on each side and continuity across the boundary.
  A difference of starts of size ε grows at most to ε exp(Lt) for a Lipschitz
  constant L, by integrating the differential inequality for its norm.
  Each limiting distance is at least d, so the cutoff changes no limit orbit.
* The limit stays at x ≥ 1 with v ≥ 0 for all forward time. Strict concavity
  forces v > 0 and x unbounded. Every returning ascent satisfies v² ≤ 4/x by
  reversing the descent estimate. The bound passes to the limit, and transverse
  speed is at most 5/(8x). Thus the full relative velocity tends to zero.
* Conversely a bounded orbit has a common distance bound on every forward
  segment from a crossing. This passes to all finite intervals from a limit
  state and rules out escape there.

There is a quantitative restriction on this limit. Apply the work estimate to
both signs of e. At the turn −S/T ≤ e_turn ≤ −13S/(16T) and v_start ≤ 2.
Thus |e_start − e_turn| ≤ 17b/6. The limiting crossing must satisfy
**|e_start| ≤ (17/2)(a/S)²**. In physical units the width on each side is
(17/2) K a²/S³. Ruling out this entire interval is sufficient to exclude
unbounded returns. Entering it alone proves nothing about escape.

## What the saved runs can test

Run from the repository root.

```sh
uv run totum --sorries three_bodies/b_radial.totum.py three_bodies/b_excursion.totum.py
uv run python three_bodies/b_excursion_map.py
```

Of the 71 late or waiting cases of note 14, 60 have files and 52 have turn
windows. Among these, **76 windows from 14 starts** meet the distance tests.
All 76 pass the spin test with d = 1/1000. Every one lies below the old S1
for that far body. The starts are 124, 179, 386, 530, 722, 1059, 1129, 1265,
1390, 1502, 1609, 1625, 1639 and 1743.

The scan uses fractions with outward root bounds. It relies on the saved
[fixed-pair windows](../what_could_be_kept_map.py) and the litmas seed by
filename. Opposite endpoint signs give an interior maximum of R for that
pair. The larger endpoint lower bound applies at the maximum. The upper
bounds on r and R and the lower bound on spin squared from the column
called v apply across the window. This column means s²/s_star² − 1, distinct
from radial speed here. At the maximum, R ≥ S and r ≤ a prove the pair is
nearest. There is no need to assume it was nearest throughout the window.
The scan checks the saved bounds and does not rerun the integrations.

For an exact start with G = 1, `b_excursion_map.outward_trip(rows, pair)`
sets S to the current R and checks the tests in this note. Its answer is
`escape`, `return` with an upper bound, or `None` when inconclusive. The
two negative-energy examples are tested in `tests/test_b_excursion_map.py`.
I also tried all three choices of pair at time zero for the 195 starts in
`what_staying_needs.csv`. None passed there. The saved windows let us check
the spin at later turns, without reconstructing the state at outward crossing.

These are local results. In particular, the spin test for 1743 on its distant
legs is compatible with a later close encounter. **Leaf B remains open.**
We still need to control the motion inside the sections, including changes of
pair, and show that all later crossings avoid the escaping limit set.

## A sufficient condition for all trips under NOHIT

There is a case in which we can bypass the crossing test entirely. This
uses the virial identity in [j_monotone](../j_monotone.totum.py), which I read.
The scalar proof is in [b_inertia](../b_inertia.totum.py).

Write M for total mass, P for the sum of the three G m_i m_j, and A_max
for their maximum. Assume W = −E > 0. If

```text
δ = 2W − A_max/d > 0,
```

then **all distances have a common finite upper bound until a hit**.
In particular NOHIT implies STAY for this class, with no symmetry assumption.

Let D be the diameter, U the positive magnitude of potential energy, and
I the sum of mass times squared distance to the centre. At least two distances
are ≥ D/2 by the triangle inequality. As long as every distance is ≥ d,

```text
U ≤ A_max/d + 2P/D,
I'' = 2(U − 2W) ≤ −δ   whenever D ≥ 4P/δ.
```

The identity follows by twice differentiating I. Velocities give 4 times
kinetic energy and each pair of opposite forces contributes −2 G m_i m_j/r_ij.
Use I = Σ_{i<j} m_i m_j r_ij²/M and set

```text
I_entry = max(I(0), P (4P/δ)²/(GM)),
I_limit = I_entry (1 + 4P/(dδ)).
```

On any connected interval with I > I_entry we have D > 4P/δ, so I' strictly
decreases. At the left endpoint I = I_entry. By Cauchy's inequality,
I'² ≤ 8 I times kinetic energy ≤ 8 I_entry P/d there. As long as I' ≥ 0,
I'² + 2δ I cannot rise. Thus I ≤ I_limit on the rising part and also on
the rest of the interval. This applies to every interval with the same
bound. In particular r_ij² ≤ M I_limit/(m_i m_j) for all pairs.

For an exact example set G = 1, masses 1, 2, 3, positions (0,0), (3,0),
(0,4) divided by 2500 and velocities (1/4,0), (0,1/4), (0,0) multiplied
by 50. Remove the centre motion. At d = 1/1000 the inequality holds and
the start is outside the hit region. The estimate alone allows a later hit.

At the same d **none of the 195** sampled starts meet this condition.
Even an upper bound on 2Wd/A_max is below 43/1000 for each. The test
in [test_b_excursion_map](../../tests/test_b_excursion_map.py) uses exact
intervals to check this limitation.
