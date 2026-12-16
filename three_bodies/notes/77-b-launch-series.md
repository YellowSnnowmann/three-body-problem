# 77. Computing the separating speed at fixed spin

Here is an implementation of the formal calculation in
[note 75](75-b-fixed-spin.md) on its example. We also
give a separate first-trip comparison at a specified
distance using the error bound of [note 61](61-b-work-tail.md).
The series can locate candidate inputs even when the
finite comparison gives no answer.

I read notes 61, [74](74-b-prime-frequencies.md), 75
and [76](76-b-launch-height.md). No external paper is
used. [b_launch_energy](../b_launch_energy.py) uses
[b_launch_coordinates](../b_launch_coordinates.py) and
[b_launch_algebra](../b_launch_algebra.py). The canonical
identities, truncation, joins to the averaging argument
and use of the error in [b_launch_decision](../b_launch_decision.py)
are by hand. No formal series evaluation alone is used
as a finite-distance proof.

## 1. Coordinates for the computation

Use masses 1/4,3/4,1, with ν = 3/16, f = 1/2, K = 2.
Keep q,u of note 74 and take

    D = (0,3/5,4/5),    T = (0,4/5,−3/5),
    s = 1/N,     Y = D/s²,       V = s(w D + s h T).

Use h = 1/4 for the finite test. The series routine accepts
any fixed rational h. Work with the scaled outer variables

    X = s² Y,      v = V/s.

Their Poisson bracket is s/f times the usual one. The
outer Taylor variables are X−D and v−2D. The scaled speed
at the reference point is two by K = 2.

For inner variables use the positive square root Λ of
the semimajor axis, G₀ the magnitude of specific angular
momentum and H₀ its third component. Let Ω be the node
longitude, i the inclination, g the angle of periapsis
from the node and l the mean anomaly. Put

    ϖ = Ω+g,     θ = l+ϖ,
    (x,y) = √(2(Λ−G₀)) (cos ϖ,sin ϖ),
    (z,t) = √(2(G₀−H₀)) (cos Ω,sin Ω).

These variables give the three canonical pairs (θ,Λ),
(x,y), (z,t) before multiplying the symplectic form
by ν. To see this, in the plane along the apses write
E for eccentric anomaly and e₀ for eccentricity. Then

    q = Λ² (cos E−e₀, √(1−e₀²) sin E),
    u = (−sin E, √(1−e₀²) cos E)/(Λ(1−e₀ cos E)).

Dotting u into the differential of q gives Λ dl plus
the differential of 2Λ e₀ sin E, using l = E−e₀ sin E.
The frame rotations add G₀ dg + H₀ dΩ. Indeed a rotation
contributes angular momentum dotted into its rotation
axis, zero for inclination about the node. Thus modulo
the exact differential the result is

    Λ dθ − (Λ−G₀) dϖ − (G₀−H₀) dΩ
      = Λ dθ + (y dx−x dy+ t dz−z dt)/2.

The reference circular horizontal orbit has x=y=z=t=0.
To see regular extension use the orbital plane and unit
normal of note 74. The rotation there is rotation around
the node through i. Consequently the eccentricity components
in that plane and the unit normal are

    e = (x,y) √(1/Λ − (x²+y²)/(4Λ²)),
    G₀ = Λ − (x²+y²)/2,
    U = √(1/G₀ − (z²+t²)/(4G₀²)),
    n = (t U, −z U, 1−(z²+t²)/(2G₀)).

These follow from |e|² = 1−G₀²/Λ² and cos i = H₀/G₀.
They are analytic changes of the four small coordinates
with invertible linear part. Thus the form identity extends
by continuity. The code uses the eccentric longitude
equation of note 74 to reconstruct positions.

## 2. Truncation

For a requested speed order n set m = n+2. At energy
degree j retain powers through weight m−j, using weights

| Variables | Weight |
| --- | ---: |
| Λ−1, x,y,z,t | 6 |
| X−D | 3 |
| v−2D | 1 |
| Fourier harmonics of θ | 0 |

An inner bracket of two terms containing tides costs the
sum of their degrees, each at least six. It differentiates
each argument once, losing at most six of its weight.
An outer bracket costs one more order, losing at most
three per argument. In particular the bracket with f B
costs three and uses only outer derivatives. These rules
ensure that no discarded term can affect a retained one.
The primitive only multiplies by Λ³ and divides nonconstant
Fourier terms by their signed frequency times the imaginary
unit. This is the zero-mean primitive since θ′ = Λ⁻³.

Expand the offsets by the usual Legendre recursion, which
follows by differentiating the generating function in
note 74. The coefficient of displacement degree j is
multiplied by −[α(−γ)^j + γ α^j]. The unperturbed terms
outside Hᵢ are f B, with coefficient |v|²/4 − 1/|X|
at energy order two. In each forward exponential the
first bracket with Hᵢ is exactly minus the oscillation.
Include that term in the first iteration, then apply the
bracket to the entire previous increment and divide by
the new iteration number. The reverse exponentials
act on the final expression excluding Hᵢ and use the
opposite generators. Division by f gives J of note 74.

At launch the five inner Taylor variables vanish, θ = 0,
X = D and v−2D = (w−2)D + s h T. The latter has order
at least one on the formal solution. Reduce the resulting
series for J/s² to zero one coefficient at a time, always
dividing by the leading derivative two.

## 3. Coefficients and an independent comparison

For h = 1/4 the beginning of the series is

    2 − s²/64 − 17689 s⁴/409600 − 17689 s⁶/52428800
      − 5124684341 s⁸/671088640000 + 81 s⁹/200.

For an independent error comparison use N ≥ 1000, w > 0,
w² + 1/(16N²) ≤ 8 and floor 1/1000. Note 61 section 7
gives W = 3ν/16 for the energy slack parameter there,
and A = 16/3. The size tests of note 59 through the spin
test hold. In detail the pair bound 2A < 11, H < 4
using the square bound in note 61, U < 23 and
Δ = ν²(1−2/1000) > .03 give the required inequalities
already at S = 10⁶, including 100000 A and K A.
The actual outer spin per reduced mass is 1/4.

For b = 3/5 the circular mean coefficients of degrees
two and four are

    C₂ = (3b²−2)/4,      C₄ = (105b⁴/8−15b²+3)/8.

Indeed the second and fourth mean powers of the sine
are 1/2 and 3/8. The odd mean is zero. The time primitive
of the oscillating quadrupole at launch has only mixed
first and second components. Its contraction with the
directional derivative vanishes since D and V have zero
first component. Thus the comparison of note 61 after
division by s² is

    (w²+s²/16−4)/2 − 2ν [C₂ s⁴ + (1−3ν) C₄ s⁸]
    with error at most 10⁹ · 4ν A⁴ (1+A) s⁹.

Positive beyond the error gives clear escape, negative
beyond the error gives a safe return. Taking N = 10¹⁸
and w equal to the degree eight polynomial above plus
or minus s⁸ gives respectively escape and return. Both
have negative outer point-mass energy already at launch.
The test at the degree eight value itself is inconclusive.

## 4. A denominator check

In the example, section 5 of note 74 and substitution
in note 75 predict at order 2p+8 a contribution to the
coefficient of W whose product by p reduces to

    K ν (α²−γ²) h z (3 b²/2) sin(−pπ/2) / 2
      = −81 sin(−pπ/2) / 8000      modulo p.

Here z = 4/5 denotes the ray component. The inverse
transformation on f B adds V dotted into the position
gradient of the primitive to J. The original tide has
a minus sign, and solving for W divides by minus two.
The calculation of note 75 is for sufficiently large p.
For p = 7 the full calculation through order 22 gives
residue 4 and for p = 11 through order 30 it gives 6,
agreeing with the formula. This tests the transformations
and substitution together at these primes. It cannot
verify the argument for arbitrary p.

An independent run through order 34 reproduces the displayed
series and gives p times the order-(2p+8) coefficient as
4, 6, 11 modulo p for p = 7, 11, 13, respectively.

[Scalar identities](../b_launch_energy.totum.py) check
the inclination and eccentricity norms and the velocity
decomposition. [The tests](../../tests/test_b_launch_energy.py)
also check removal of the phase through energy order 15,
the residue at 7 and the finite comparison. The following
longer command recomputes the order 30 check separately.

~~~sh
uv run pytest tests/test_b_launch_energy.py tests/test_b_launch_coordinates.py tests/test_b_launch_algebra.py
PYTHONPATH=three_bodies uv run python -c 'from b_launch_energy import speed_series; from b_prime_harmonic import modulo_p; print(modulo_p(11*speed_series(30)[30],11))'
~~~
