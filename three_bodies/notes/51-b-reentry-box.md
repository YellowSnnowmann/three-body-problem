# 51. Where all three bodies come back

The clock of [note 49](49-b-trip-clock.md) gives positions and
velocities on return when combined with control of both orbital
planes. In particular we can tell the sign of the excess potential
on all eight returns. It changes sign over three trips, including
the longer trip of draw 554.

I read notes [37](37-b-transit.md), 49 and [50](50-b-inner-phase.md),
the clock, binary phase and transit code and the step and clearance
checks in [settled_by](../settled_by.totum.py). No external paper
is used. [b_reentry_box](../b_reentry_box.py) checks rational
enclosures. The force and vector identities, integration, choice
of inverse branches, joins to the saved prefixes and soundness of
the ellipsoid replay are by hand. Floats select the initial fractions
only.

## 1. The outer body

Use G = 1 and the notation of note 50, including K = m+c = 1,
the bounds P,Q,C for U, Ψ, W, and H for |h|. The radial acceleration
is at most −p/R² with p = K−H²/S−C/S² > 0. Integrate R⁻³ over
one leg as in note 50, keeping the peak radius M. The bound is

    J = √(2x/p) (x/3 + 1/M),      x = 1/S − 1/M.

Put L = min(2J, T_max/S³) for the sum over both legs.
Write b = K/S−|V|²/2 on return and β for the binding at the turn.
Note 50 gives

    |b−β| ≤ w = C [(1/S³−1/M³)/3 + H J/S²],

keeping the upper limit M in the radial work integral.

Let D = V × h/K − Y/R. Differentiate to get

    h′ = Y × W,      K D′ = W × h + V × (Y × W).

We bound |Δh| by the smaller of note 37's spin loss divided
by f and 3Q L/2. For the latter, the derivative of the third
body's field along the pair has component perpendicular to
the pair of length at most 3c/[2(R−r)³] per unit displacement,
since |sin θ cos θ| ≤ 1/2. Thus |q × U| ≤ 3cr²/[2(R−r)³].
Multiply by n/f and use conservation of angular momentum to
bound |h′| by 3Q/(2R³). From |V| ≤ |R′| + H/R we obtain

    |ΔD| ≤ (C/K) [1/S² − 1/M² + 2H L/S],

since the radial term integrates |R′|/R³ from S to M and back.
Use S rounded down and evaluate the M terms by interval arithmetic.
At the actual inward crossing let N = Y/S and

    v = −√(2(K/S−b)−|h|²/S²),     t = |h|²/(KS)−1.
    V = v N + h × N/S,            D = t N − (v/K) h × N.

Both N and D are perpendicular to h. Inverting gives

    N = [t D + (v/K) h × D] / [1−2b|h|²/K²].

The denominator equals |D|². Check strict positivity of both
this and v². These formulas also cover h = 0.

## 2. Orienting the inner ellipse

Write s = q × u, A = u × s/m − q/r, g = √(−2I). Total angular
momentum n s + f h is constant. At return,

    |Δs| = (f/n)|Δh|,       |I−(E+fβ)/n| ≤ (f/n)(Q/S³+w).

Throughout the trip, r²|u|² = 2mr−g²r² ≤ m²/g² and the same
energy bound applies. Differentiate A as above using U in place
of W. Both terms cost at most r|u||U|/m. Thus |ΔA| ≤ 2P L/g_min.

At return intersect the bounds on e = |A| from the vector drift
and from e² = 1−g²|s|²/m². Require 0 < e < 1. Let p = A/e,
z = g(s × p)/m. The two ellipse axes in units of the semimajor
axis are p and z. With the eccentric anomaly η of note 50,

    q = (m/g²) [(cos η−e)p + sin η z],
    u = g [−sin η p + cos η z] / (1−e cos η).

Solve η−e sin η = θ after removing whole turns from the lifted
mean anomaly. The code requires a single open half-turn and reflects
negative angles. On [0,π] the solution increases with θ and with e,
since 1−e cos η > 0 and sin η ≥ 0. Bisect the endpoint problems
48 times on [0,4]. If a residual straddles zero, the root distance
is at most its absolute upper bound divided by 1−e. The sine and
cosine polynomials through degrees 39 and 40 have error at most
4⁴⁰/40! on this range. Split the enclosed angle into 16 pieces and
take endpoint bounds, including the sine maximum at π/2 if needed.

For mass shares α and γ in increasing body index order in the pair,
the positions in the centre frame are −γq−cY/K, αq−cY/K and mY/K,
respectively for the pair and the third body. Use u,V for velocities.
The program restores the original body order.

## 3. Tides at the two crossings

Let l = q/r, d = r/S, t = l·N, x = 2t+γd, y = −2t+αd. Write
B = √(1+γdx), A = √(1+αdy) for the two distances to the third
body divided by S. To avoid subtracting nearly equal terms, use

    H(a) = (2+a)/(2a(1+a)²),
    1/a − 1 = −(a²−1)/2 + (a²−1)² H(a),
    Ψ S³/(Kαγr²) = (α/B+γ/A−1)/(αγd²)
                 = −1/2 + γ x² H(B) + α y² H(A).

Factoring the difference of the inverse cubes gives

    χ = (A²+AB+B²)(2t+(γ−α)d)/[(A+B)A³B³],
    U S³/(cr) = χ N − (α/A³ + γ/B³) l.

Compute the signs of Ψ, I′ = u·U and (|s|²)′ = 2s·(q × U) in this
order. At return evaluate before taking the hull over angle pieces.
A question mark means unresolved. The signs are instantaneous.
They do not tell us the net work or torque through the next encounter.

The four widths are upper bounds on Euclidean box diameters
multiplied by a million, rounded up.

| Draw | Steps | q | u | Y | V | Out | Back |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 380 | 20480 | 18015 | 36254 | 5715 | 4 | `---` | `-++` |
| 554 | 20032 | 76275 | 40135 | 40106 | 105 | `+-+` | `+++` |
| 554 | 28672 | 243334 | 173894 | 25278 | 12 | `+++` | `--+` |
| 1181 | 20480 | 168549 | 185516 | 44964 | 22 | `+++` | `-++` |
| 1625 | 20480 | 16617 | 476748 | 1367 | 8 | `---` | `+++` |
| 1867 | 20480 | 59941 | 383617 | 9369 | 18 | `--+` | `-?+` |
| 1922 | 20480 | 88187 | 69447 | 38794 | 11 | `+++` | `+--` |
| 1965 | 20480 | 26344 | 66580 | 4902 | 4 | `--+` | `--+` |

## 4. Direct comparison

~~~sh
uv run python three_bodies/b_reentry_box.py
uv run pytest tests/test_b_reentry_box.py
uv run python three_bodies/b_reentry_box.py --replay-short --replay-1965
~~~

The last command continues the original ellipsoid solver past the
saved step on two trips. Both replays reproduced the outgoing boxes.
These steps bracketed R = S. After bisection the two strict
inequalities were less than 10⁻¹³ time units apart on each trip.
Elapsed times are rounded out.

| Draw | Bits | Bracketing steps | Elapsed |
| --- | --- | --- | --- |
| 554 | 320 | 21208–21209 | 383.510619214097–383.510619214098 |
| 1965 | 224 | 52648–52649 | 2338.734635738337–2338.734635738338 |

To rule out a missed crossing, work backwards from the lower endpoint to
the earliest possible return in note 37. Put a = Σ mᵢmⱼ/(−E),
summing over pairs. Some pair is always at distance at most a
by energy. The designated pair starts closer than a here. While
R ≥ S/2 it must stay at distance at most a by continuity, since
at equality the other distances are at least S/2−a > a. Thus
|V′| ≤ K/(S/2−a)². The code bounds the change in Y and checks
R cannot drop to S/2. Bounding |(Y·V)′| by |V|²+R|V′| then
shows that R has been decreasing through this time interval.

All direct steps clear D = 1/1000. With μ the least pair reduced
mass, every relative velocity is bounded by √(2Σ mᵢmⱼ/(Dμ))
by negative energy. Accelerations of relative coordinates are at
most 2K/D². The same bounds apply to the Jacobi coordinates by
convexity. Widen the lower endpoint by these rates times the bracket
width. All twelve direct Jacobi enclosures and the time bracket
lie inside the corresponding predictions for both trips. The other
six rows use the outgoing boxes of note 37.
