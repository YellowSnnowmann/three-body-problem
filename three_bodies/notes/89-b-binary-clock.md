# 89. A low spin forces a hit within one binary revolution

A small spin changes slowly on a distant trip. The converse
to a spin protection test needs care. The gap can be large
when the spin is small. We give an upper bound on the time
to an actual breach. It works also for zero spin, unequal
masses and motion in space. A second estimate covers a
circular binary. The third body need not be moving out.

I read the force bound in [note 41](41-b-matched-limits.md),
the spin test in [note 13](13-j-nohit.md), the geometry in
[b_departure](../b_departure.py) and the interval operations
in [what_could_be_kept_map](../what_could_be_kept_map.py).
No outside source is used. The Newtonian equations, clock
change, estimates, continuation and joins between
[the scalar checks](../b_binary_clock.totum.py) and the
[interval test](../b_binary_clock.py) are by hand.
The test takes the enclosure of a state as input.

## 1. Two tests

Take the binary first. Write q,u for the relative position
and velocity of the pair, Y,V for the position and velocity
of the third body relative to the pair centre. Assume the
initial specific inner energy is negative. Use length unit
a equal to the initial osculating inner semimajor axis and
time unit √(a³/(G(m₁+m₂))). Thus the initial inverse axis
and inner gravitational parameter are one. Put

    r = |q|,       R = |Y|,       s = q × u,       w = Y·V/R,
    γ = m₃/(m₁+m₂),           c = max(m₁,m₂)/(m₁+m₂).

Let d > 0 be the hit distance in these units. Subscript zero
means the given instant. Choose D > 0 so that

    R₀ + 7 min(0,w₀) − 2.04 c > D + 49(1+γ)/(2D²),
    λ = 2γ/D³ ≤ .001.                                             (1)

An upper bound on λ within this range works throughout.
Either inequality below guarantees a gap strictly below d
by time 7, provided the given state is collision free.

    d ≤ 1/2   and   (|s₀| + 29λ)² < d (2−(1+15λ)d),             (2)
    1 − √(1−|s₀|²) + 157λ < d.                                  (3)

These are separate sufficient conditions. The code uses (2)
for small floors and (3) elsewhere. A failure to certify
says nothing about future safety. For (1) the code takes
a lower bound M on the left, puts C = 49(1+γ)/2 and requires
M > 0 and 4M³ > 27C. Then D = M−9C/(4M²) > 2M/3 gives
D + C/D² < M. All root bounds are rounded outwards.

## 2. Control until time seven

Suppose all gaps stay at least d. This gives continuation
by the bounded accelerations. Set

    ρ = 2/r − |u|²,     ℓ = √ρ,     y = q·u,     B = q·T,
    q″ = −q/r³ + T.

Start with |ρ−1| ≤ .015 and R ≥ D + 2.04 c. Then

    r ≤ 2/ρ < 2.04,      r|u| ≤ 1/ℓ < 1.008,

by maximizing 2r−ρr². Every point of the pair segment
is farther than D from body three. Integrating the derivative
of the inverse square field along the segment, as in note 41,
gives |T| ≤ λr. Also |Y″| ≤ (1+γ)/D² by the two individual
pulls and the equation for the pair centre. Projecting on
Y₀/R₀ gives the strict trial bound for R through time seven
by (1). Since ρ′ = −2u·T, |ρ′| ≤ 2.016λ. Thus |ρ−1| < 15λ
through time seven, excluding any first exit.

We also obtain

    |s−s₀| ≤ 29λ,       |e−e₀| ≤ 29λ,

where e is the magnitude of b = u × s − q/r. Indeed
|s′| ≤ λr² and r ≤ 2/.985, so 7r² < 29. Differentiation
gives b′ = T × s + u × (q × T), of size at most
2 r |u| λr < 29λ/7. Squaring gives e² = 1−ρ|s|².

## 3. A clock that allows radial motion

Under (2), |s|² < d(2−ρd), so e > 1−ρd > .49. Use

    X = 1−ρr,      Z = ℓ y,       X²+Z² = e².

The lifted angle θ of (X,Z) is well defined even if the
angular momentum vanishes. Since r′ = y/r and y′ = X/r+B,

    θ′ = ℓ/r + [X(ℓ′ y + ℓ B) + Z ρ′ r]/e².

The second term has magnitude below 14λ. Indeed
|ℓ′| ≤ 2.016λ/(2√.985), |y| < 1.008 and |B| ≤ λr²,
so the two coefficients are bounded by 5.24λ and 4.12λ
respectively. Use Cauchy and √(5.24²+4.12²) < 14·.49.
Thus θ increases and

    dt/dθ ≤ (1−e cos θ)/(ρ^(3/2) − 14λ ρr)
          ≤ (1−e₀ cos θ + 29λ |cos θ|)/.94.

Here ρr ≤ 2. A whole turn takes at most (2π+.116)/.94 < 7.
If the angle had traversed less, integrating the positive
majorant over that shorter arc would already contradict
elapsed time seven. At a multiple of 2π, r = (1−e)/ρ < d.
This contradicts safety and proves (2).

## 4. The circular case and a bound for every eccentricity

Use a different increasing clock dτ/dt = 1/r. Exactly,

    dr/dτ = y,      d²r/dτ² + r = 1 + f,       f = (1−ρ)r + r B.

Through time seven, |f| ≤ (15·2.04 + 2.04³)λ < 39.2λ.
For the next estimate use
(15·2.04 + 2.04³) < 157/4. With

    k(τ) = 1 + (r₀−1) cos τ + y₀ sin τ,

the error r−k is the integral of f(z) sin(τ−z) from
zero to τ. On [0,2π] it has magnitude at most 157λ.
The amplitude of k−1 is e₀ by section 3's circle identity,
which holds also at e = 0.

To see that the full interval is available, integrate the
error once more. The kernel becomes 1−cos(τ−z) ≥ 0.
The integral of k over a full turn is 2π and k ≥ 0.
Consequently for any prefix through 2π,

    t = ∫ r dτ ≤ 2π(1+39.2λ) < 7.

Thus τ reaches 2π before time seven. At a minimum of k
we have r ≤ 1−e₀+157λ, proving (3). In fact on a safe
interval the actual minimum m over time seven satisfies

    (1−e₀−29λ)/(1+15λ) ≤ m ≤ 1−e₀+157λ.

The lower bound follows from r ≥ (1−e)/ρ and section 2
when the numerator is positive. A negative lower bound
holds automatically.

## 5. A uniform necessary bound at every distant state

Restore physical units, put κ = G(m₁+m₂) and now let
a be the current inner semimajor axis. Suppose the
motion with fixed negative energy respects d forever.
With a strictly nearest binary sufficiently far from the
third body, a stays between positive bounds. Indeed r ≥ d,
so a ≥ d/2, and the outer potential goes to zero while
the outer kinetic energy is nonnegative. The inner energy
is thus bounded above by half the fixed negative energy.
The velocities are bounded by the full energy and d.
Consequently one can take D = R/(2a) in (1) throughout
the sufficiently distant region. There is no restriction
here to maxima, as the speed bound is uniform.

Let p = a(1−e) and s be the current specific spin.
By (3) and the factorization of note 87,

    p ≥ d − 2512 γ a⁴/R³,
    |s|² − κ d (2−d/a) ≥ −5024 κ γ a⁴/R³.

For the second inequality the factor 2−(p+d)/a is at
most two when p < d, and is nonnegative when p ≥ d.
When d ≤ a/2, (2) also gives, with λ = 16γ(a/R)³,

    |s| ≥ √(κ d (2−(1+15λ)d/a)) − 29λ √(κa).

These bounds apply in particular on both sides of a
return, for every choice of binary that becomes distant
from the third body. They give an explicit error in the
necessary spin test used in [note 88](88-b-grazing-transition.md).
They also apply to a final escape. They do not control
spin in the next close encounter.

I applied the point test to each of the three possible
binary choices on each of the 195 initial states of
[note 71](71-b-forward-fates.md). None passed at the
initial time with d = 1/1000 and G = 1. The examples
in [the tests](../../tests/test_b_binary_clock.py) are
separate rational data.
