# 50. The binary phase after a long trip

Given the duration and the **outer Kepler binding at maximum
radius**, one can recover the mean anomaly of the binary on
re-entry. On all eight trips of [note 37](37-b-transit.md)
the extra error radius is below 0.00072 turns. This radius
is in addition to uncertainty in the inputs. It stays small
even for the trip lasting over a million time units.

The key is where to measure the frequency. A constant error
in the initial frequency, multiplied by the whole time, can
cost many turns. We use the total energy and the outer binding
at the turn to get a reference frequency. The difference from
that frequency is bounded by a multiple of R⁻³ on both legs.

I read note 37, the phase coordinates of
[note 39](39-b-reentry.md), [b_transit](../b_transit.py),
[b_transit_sample](../b_transit_sample.py) and the Jacobi
helpers in [b_departure](../b_departure.py). No external paper
is used. [b_inner_phase](../b_inner_phase.py) checks rational
bounds. [b_inner_phase.totum.py](../b_inner_phase.totum.py) checks
scalar identities. The vector mechanics, inequalities, angular
lift, integration, prefix enclosures and joins between these
steps are by hand. This result assumes the motion reaches the
saved box as in note 37. Any tighter time and binding bounds
must be justified separately.

## 1. Integrals that cost little time near the turn

Use the notation of note 37. The pair has displacement q, rate
u, length r, mass sum m, reduced mass n and ν = n/m. The third
mass is c, its displacement from the pair centre is Y, with
velocity V and radius R. Put K = m+c, f = cm/K, h = Y × V.
Take G = 1. A trip starts on ascent at radius S and returns
to that same radius after one turn at M. Use any certified
upper bounds a on r and H on |h| during the trip. In the code
these come from the pair radius bound and from conservation
of angular momentum with the spin loss bound of note 37.
Use a lower bound on S in all error estimates.

On each leg, R″ ≤ −K/(2R²) by note 37, so

    |R′| ≥ √(K(1/R−1/M)).

From any radius X on the leg to the turn, in either direction,
the integral of R⁻³ over positive elapsed time is at most

    2(y³/3 + y/M)/√K ≤ J(X) = √(8/(9 K X³)),
    y = √(1/X−1/M).

Indeed substitute √(1/R−1/M) in the inverse-speed integral
and use (1−z)(1+2z)² ≤ 2 with z = X/M. The difference is
(1+z)(1−2z)². This bound is uniform in M.

## 2. Recovering a reference frequency

Put I = |u|²/2 − m/r, B = |V|²/2 − K/R. Write the equations
and centre energy as

    q″ = −m q/r³ + U,      Y″ = −K Y/R³ + W,
    E = n I + f (B − Ψ).

The excess potential Ψ and the force W obey note 37's bounds,
using the current radius in the denominators. Write

    d = 1−a/S,     Q = K ν a²/d³,     C = 3Q/d,     P = 2ca/d³,
    |Ψ| ≤ Q/R³,    |W| ≤ C/R⁴,        |U| ≤ P/R³.

For U integrate the field derivative, of norm at most
2c/(R−a)³, along the segment between the bodies.

Let β be **−B at the turn**, equal to K/M − |h|²/(2M²)
with the actual h there. The reference inner energy is

    I* = (E + f β)/n.

On either leg integrate B′ = V·W between the current radius
R and the turn. The radial part costs at most C/(3R³).
The transverse part costs at most C H J(R)/R² since the
transverse speed is |h|/R. As R J(R) decreases, this gives

    |I − I*| ≤ F/R³,     F = (f/n) [Q + C (1/3 + H S J(S))].

For g = √(−2I), g* = √(−2I*), take positive bounds
g_min, g_max for both from g*² ± 2F/S³. The Kepler rate
g³/m differs from g*³/m by at most 3g_max F/(m R³), by
the derivative in I. The code requires g_min > 0.

## 3. Mean anomaly in the instantaneous orbital plane

Define

    x = 1 − r g²/m,      z = (q·u) g/m,      e = √(x²+z²).

Then e² = 1 − |q × u|² g²/m². For e > 0 these are e times
the cosine and sine of the eccentric anomaly of the current
Kepler ellipse. In fact its semimajor axis is m/g², and in
axes along pericentre and transverse in the direction of
motion, the ellipse has scaled coordinates
(cos η − e, √(1−e²) sin η). Thus r = (m/g²)(1−e cos η).
The sign of sin η is the sign of q·u, by positive angular
momentum in these axes. This identifies both coordinates.
The area swept from pericentre as a fraction of the whole
ellipse is (η − e sin η)/(2π) by integration. Hence the
lifted mean anomaly in radians is

    θ = arg(x + iz) − z,

taking the initial argument in (−π,π] and continuing it.
This definition also works when the plane moves. The code
uses twice arcsin √((1−x/e)/2) with sign from z, using the
series of note 37. It rejects an unresolved branch cut.

Since I′ = u·U, direct differentiation gives

    (x′, z′) = (g/r)(−z, x) + (A, D),
    A = 2r (u·U)/m,    D = [g (q·U) − (q·u)(u·U)/g]/m.

The perturbation has norm at most 2|U|/g. To see this,
take the first axis along u, nonzero by the spin floor.
Write q/r = (s,t) in the plane of q,u and let (p,w) be the
components of U there. Then

    g A = 2 √(1−x²) p,       g D = −2x s p + (1−x)t w.

By s²+t² = 1 the second square is at most
4x² p² + (1−x)² w². Adding gives at most 4(p²+w²).

Write J = J(S). The variation of e is at most

    Δ = 2J · 2P/g_min

since only the perturbation changes the norm. Require
e_min = e_initial − Δ > 0. This prevents a first zero.
The unforced contribution to θ′ is g(1−x)/r = g³/m.
The other terms are (xD−zA)/e² − D. In turns, for the
duration T of the trip, we have proved

    |θ_return/(2π) − θ_initial/(2π) − T g*³/(2πm)|
       ≤ [Δ(1 + 1/e_min) + 2J · 3g_max F/m] / (2π).

At fixed masses and bounded a,H,g_max, with g_min and
e_min bounded below, this is O(S^(−3/2)) independently
of the duration. It excludes circular binaries, for which
pericentre alone cannot define this phase.

## 4. Results with the original boxes

| Draw | Steps | Eccentricity lower bound | Extra radius in millionths of a turn, rounded up |
| --- | --- | --- | --- |
| 380 | 20480 | 0.723 | 84 |
| 554 | 20032 | 0.630 | 720 |
| 554 | 28672 | 0.649 | 79 |
| 1181 | 20480 | 0.741 | 97 |
| 1625 | 20480 | 0.762 | 92 |
| 1867 | 20480 | 0.887 | 335 |
| 1922 | 20480 | 0.867 | 121 |
| 1965 | 20480 | 0.550 | 676 |

~~~sh
uv run python three_bodies/b_inner_phase.py
uv run pytest tests/test_b_inner_phase.py
~~~

The initial choice of fractions used floats. The table uses
only interval arithmetic on rationals after that choice.
The bounds above concern the **error around the drift**.
For example, the second trip of 554 still has over 135 turns
of uncertainty in the drift with the time interval of note 37.
The function `phase(record, elapsed, peak_binding)` accepts
tighter intervals for T and β. It intersects them with note
37's bounds and returns the full lifted interval in `.turns`.
Consistency by intersection alone cannot verify those inputs.
The formula makes no prediction about a later close encounter.
