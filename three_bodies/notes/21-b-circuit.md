# 21. A finite return count with explicit constants

[Note 20](20-b-passage.md) gives an exponential count for sufficiently
large N. Here is a separate polynomial count with an **explicit** starting
size. It uses only the bounded primitive of [note 18](18-b-kepler-mean.md)
and an angle that keeps increasing through both turning points.

I read the relevant parts of notes [15](15-b-excursion.md), 18 and 20.
No paper is used. The time change, vector estimates, integrals, first
exit and continuation arguments, and joins to the code are by reading.
[b_circuit](../b_circuit.chem.py) checks scalar steps.
[passage_bound](../b_periapse.py) uses exact rational arithmetic.
Neither the theorem nor the code establishes an infinite sequence of
returns.

## 1. Inputs and result

Use the rational family of note 20 with integer N ≥ 10^6. Initially
the inner masses 1,3 have unit separation along the x axis, transverse
relative speed 5/2 along the y axis and centre at rest. The third mass
2 has position 3N² d and velocity 2/N times the positive quarter turn
of d. Write d = (x,y), a rational unit vector. Gravity is 1. Set

    c = −(985/4704) x² + (115/2352) y²,        m = |c|,
    P = floor(m N² / (6·10^7)).

If P ≥ 1 then

* for c > 0 there is permanent escape with speed to spare,
* for c < 0 there are at least P complete returns to periapsis.

There is no hit at 1/1000 during the claimed motion. On the returning
branch, the outer distance R stays between N² and 14N⁶/m throughout
those circuits and exceeds 2N⁶ at each apoapsis. At N = 10^8 along
the x axis this gives **34,899,376** full returns. Along the y axis
at the same N it gives escape. The count is a lower bound, with no
simulation or time sampling.

## 2. The region in which we work

Write s for physical time, r for the inner separation and σ for signed
inner angular momentum including the reduced mass. Work first while

    R ≥ N²,    r ≤ 12,    σ ≥ 1,    |J| ≤ 1/N⁶,    |V|² R ≤ 30.

Here V is outer relative velocity. Use the **physical** specific energy
B and corrected J from note 18, distinct from the scaled variables of
note 20. In particular

    B = |V|²/2 − 6/R,     J = B − Q:M,     J(0) = c/N⁶.

The last equality is exact by the matrix calculation in note 20. No
remainder occurs because J uses just that correction, with no change of
coordinates. At the start B = 0, |V|² R = 12, σ = 15/8 and m ≤ 1/4.

The energy is less than −1/2 since the inner energy is −21/32 and
the outer kinetic energy is (4/3)·2/N². By the size argument of note 15
with W = 1/2, both far distances exceed R−12 and the inner energy is
below −1/4. Hence the inner semimajor axis is bounded by A = 6, r < 12
and |σ| < 4. The inequality σ² < 2·(3/4)·3 r keeps r above the hit
distance while σ ≥ 1. Conservation of total angular momentum gives

    j = (Y × V)/N = 6 + (15/8−σ)/((4/3) N),         5 < j < 7.

Here Y is the outer displacement. Note 18 gives
|Q:M| ≤ 3·6·(3/16)·6²/R³ < 122/R³, so |N² B| ≤ 123/N⁴ < 1/100.
At R = N² the transverse energy alone would give
N² B ≥ 5²/2 − 6 > 1/100. Thus the motion cannot exit through R = N².

## 3. Counting angle instead of time

Use the true coordinates, without averaging. Put w = N²/R,
p = N dR/ds and dτ/ds = w²/N³. Then

    w' = −p,      p' = j² w − 6 + F,      j' = H,
    |F|, |H| ≤ 2592/N⁴.

Indeed the outer acceleration minus the point-mass field has norm at
most 3·6·12²/R⁴ by note 15. Its radial component is multiplied by
N⁴/w² for F. The transverse component is multiplied by N⁴/w³ for H.
Both conclusions follow since w ≤ 1. The force estimate uses only the
separation geometry. The negative radial acceleration estimate of note
15 need not hold at periapsis.

Define X = j²w−6, Y₁ = jp. Then

    X²+Y₁² = 36 + 2 j² N² B,         25 < X²+Y₁² < 49,
    X' = −jY₁ + 2jHw,      Y₁' = jX + jF + pH.

In particular |p| < 2. The continuous angle of (X,Y₁), initially zero,
has derivative at least

    j − 7(2·7+7+2)(2592/N⁴)/25 > 4.

A half revolution ends at the outer maximum, a full one at the next
minimum. Indeed the sign of dR/ds is that of Y₁. Every prefix of a
single revolution has clock length at most 2π/4 < 2. Equivalently

    ∫ ds/R² ≤ 2/N.

This step supplies the missing estimate across the close end of the
outer ellipse. It holds before proving a revolution finishes.

## 4. Errors per circuit

Apply the proof of (1) in note 18 with S = N² as a **lower bound**
on R. The proof of that inequality uses only R ≥ S, the bounds on the
inner orbit, the bounds on |V| and |dV/ds|, and the inverse-square
integral. There are no monotonicity or endpoint conditions in its
integration by parts. Here |V|² ≤ 30/R < 9·6/R and
|dV/ds| ≤ 12/R². Our clock allowance is at most twice the one used
there, so doubling the entire right side suffices. With b = 6/N² and
z = √(6/4) b^(3/2) ≤ b we obtain on any prefix of one circuit

    |ΔJ| ≤ 2·6·(3/16)·6² (14400 b + 43000 z)/N⁶ < 3·10^7/N⁸.

The torque has magnitude at most (3/4)·5·2·12²/R³ by section 3 of
note 18. Thus |Δσ| ≤ 2160/N³ on the same interval. Summing through
P circuits, including any unfinished last one, gives

    |J−J(0)| ≤ m/(2N⁶),        |σ−15/8| ≤ 2160/(6·10^7 N) < 1/1000.

These improve the bootstrap bounds for J and σ. In particular J keeps
its sign. A first exit by any of the conditions in section 2 is now
impossible except for the outer speed threshold.

## 5. Closing the two alternatives

Everywhere in this region |Q:M| < 1/R. At a maximum p = 0 and X < 0,
so j² w < 6, B R = j² w/2 − 6 < −3 and J < −2/R.
At |V|² R = 30 we have B R = 9 and J > 0.

For negative J the speed threshold is impossible. Also J ≥ −7/R and
J ≤ −m/(2N⁶), giving R ≤ 14N⁶/m. The clock therefore has a positive
lower rate in physical time. The distances stay away from zero and
velocities stay bounded by energy, so a finite-time obstruction before
the target angle is impossible. All P circuits finish. At the maxima
J < −2/R together with |J| < 1/N⁶ gives R > 2N⁶.

This also supplies the margin required at the turns in Leaf C. At each
apoapsis the outer kinetic energy per reduced mass is below 3/R. The
magnitude of the far potential per reduced mass is at least 6/(R+12)
and hence above 5/R. Therefore

    E_pair − E > (4/3)·2/R ≥ 4m/(21 N⁶).

There is a lower bound on the time covered. At each minimum X > 0 gives
R < 49 N²/6 < N⁶. Thus each full circuit traverses [N⁶,2N⁶] twice.
There |dR/ds| ≤ |V| ≤ √30/N³ < 6/N³. This proves a safe time interval
from zero through P N⁹/3. In the x-axis example at N = 10^8 this is
more than 10^79 physical time units.

For positive J even the first maximum is impossible. The speed threshold
must be reached first. Indeed until then m/(2N⁶) ≤ J ≤ 15/R, giving
a finite upper radius and hence a positive lower clock rate. At that
threshold 9w = N² B ≤ 1/100, so

    R (dR/ds)² = 30 − j² w > 24.

The radial velocity is outward. From here on the radial acceleration
is bounded below by −12/R² as long as the pair bound holds. Thus
(dR/ds)²−24/R is positive and nondecreasing on ascent. The pair cannot
leave through r = 12 and the torque estimate still applies. Starting
at the threshold radius R₀, the remaining inverse-square integral is
at most 2/√(24 R₀) by integrating with dR/ds ≥ √(24/R). This gives
additional spin loss below 2160/N³, excluding a first loss of the
spin floor. The motion continues for all time, with radial speed
bounded away from zero. Integrability of the outer force gives a
limiting velocity.

## 6. An entire rational grid

If d = (a/k,b/k) with integers a,b and positive integer k, then

    4704 k² c = 5 (46 b² − 197 a²).

The right side cannot vanish. Neither zero component gives equality,
and for nonzero components the exponent of 2 is odd on the left of
46 b² = 197 a² and even on the right. Thus m ≥ 5/(4704 k²).
For N ≥ 10^6 and N ≥ 240000 k the test always has P ≥ 1, since
5·240000² > 4704·6·10^7. This distinguishes the first escape or
return on that grid without integrating. Every fixed rational ray
therefore falls on one side for all sufficiently large N. This does
not extend to later passages, whose data need not be rational.

## 7. Reproduce

```sh
uv run chemlean --sorries three_bodies/b_circuit.chem.py
uv run pytest tests/test_b_periapse.py
PYTHONPATH=three_bodies uv run python -c 'from b_periapse import passage_bound; print(passage_bound(10**8, (1,0)))'
```

The estimate permits choosing a different N for each desired return
count. It gives no single rational starting point with infinitely many
guaranteed returns.
