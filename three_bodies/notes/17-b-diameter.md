# 17. A diameter bound at the circular binary threshold

Here is a sufficient condition for **all** trips of an exact start. It covers the
equality case missed by the virial estimate of [note 15](15-b-excursion.md),
and an explicit small interval on the other side. The conclusion is uniform
up to the first violation of the separation constraint. It does not prove that
the start avoids a hit.

The idea is to follow the energy of the close pair backwards from a hypothetical
very distant point. Close to the critical energy, avoiding a hit forces the pair
to be almost a unit circle. On part of one revolution, the tide of the third body
forces its radius below one. The sign survives averaging, even for an inclined orbit.

This is a hand argument with scalar checks in [b_tidal_work](../b_tidal_work.totum.py),
[b_half_turn](../b_half_turn.totum.py) and [b_no_long_ascent](../b_no_long_ascent.totum.py).
The vector mechanics, Taylor estimates, time integrals, choice of phase, and
joins between the programs are by reading. I read the relevant parts of
[b_radial](../b_radial.totum.py), [b_excursion](../b_excursion.totum.py),
[j_trip](../j_trip.totum.py), [b_inertia](../b_inertia.totum.py) and notes 15
and [16](16-b-radial-graph.md). No paper is used here. The proof needs review.

## 1. Claim and constants

Let d > 0 be the required minimum separation, D₀ ≥ d an upper bound on
the initial diameter, and E the energy in the centre frame. With positive
masses and gravity, suppose

    2 (−E) d ≥ max over pairs of G m_i m_j.                      (1)

Then the diameter has a finite upper bound throughout any time interval
starting at zero on which every distance is at least d. In particular,
under NOHIT the motion stays bounded for all positive time.

Here is the slightly stronger version we prove. For each pair i,j with
remaining body k, form the following numbers. The bounds are chosen for
simple inequalities, not for a useful integration time.

    μ = m_i + m_j             γ = m_k/μ                 ν = m_i m_j/μ²
    λ = γ/ν                   K = 1 + γ                 P = 1 + λ
    D = D₀/d                  U = 1 + 2P                V = 1 + 2PK/λ
    H = D V + (K/λ)(D+5) U
    C = max(10, D, V, H, P, K, 1/ν)
    S = 10^16 C²              η = γ/S³                  L = 10^5 S³/ν

It suffices that for each pair

    (−E) d / (G m_i m_j) ≥ 1/2 − η/1000.                         (2)

The diameter bound in the original units is d times the largest L + 3P.
All these numbers are rational for rational data. The calculator
[b_diameter.py](../b_diameter.py) gives them. Because η is positive this
really improves on (1), though by very little.

## 2. Reduction to one outward leg

Fix a pair. Measure length in d, time in √(d³/(Gμ)) and energy in
G m_i m_j/d. Put q = position of j relative to i, Y = position of k
relative to their centre, r = |q|, R = |Y|, e = Y/R and u = q'.
Write α = m_i/μ, β = m_j/μ. The scaled energy and inner energy are

    E₀ = ε + (λ/K)|Y'|²/2 − λ [α/|Y+βq| + β/|Y−αq|],
    ε = |u|²/2 − 1/r.

Under NOHIT the potential magnitude is at most P, hence |u| ≤ U and
|Y'| ≤ V. In these variables q × u + (λ/K) Y × Y' is constant.
Initially r,R ≤ D. Thus |Y × Y'| ≤ H whenever r ≤ 5.

Suppose the claimed diameter bound is exceeded. At that time select
a nearest pair as i,j. The potential is at most P/r and at least
−E₀ ≥ 2/5, so r ≤ 3P and R > L. Both far distances are ≥ R − r.
Their potential is less than 1/100, so ε ≤ −2/5 + 1/100 and r < 5.
Follow this fixed pair back towards the start. At a first equality
r = 5 with R ≥ S the same potential bound still gives r < 5, impossible.
Thus we reach R = S since the initial R is smaller. On the intervening
arc [b_radial](../b_radial.totum.py) applies because r ≤ 5 ≤ R/4 and
H² ≤ 3KR/8. It gives

    −2K/R² ≤ R'' ≤ −K/(2R²).

By strict concavity the arc from the last crossing of S up to its
first subsequent crossing of L is increasing. Set those times to 0 and
T. This change of time origin is only for sections 2 to 6. In particular
we never need to know which pair was nearest on any earlier trip.

While R' ≥ 1/√S, integrate √S R'/R² to bound the integral of 1/R²
by 1/√S. For the remaining time use 1/R² ≤ −2R''. Consequently

    ∫₀ᵀ dt/R² ≤ 3/√S,       |e(t)−e(0)| ≤ 3H/√S.

Here |e'| ≤ H/R². We use H/√S and V/S ≤ 10^−8, γ/S^(3/2) ≤ 10^−16
and η ≤ 10^−32, all immediate from section 1.

## 3. The tidal work with its sign

Write f(X) = 1/|X| and subtract the point-mass potential. Define

    Ψ = λ [α f(Y+βq) + β f(Y−αq) − f(Y)],
    F = 3(q·e)² − r²,            A = ∇q Ψ.

The inner equation is q'' = −q/r³ + A. The sign matters. In particular
ε' = u·A, so (ε−Ψ)' = −∇Y Ψ·Y'. The estimates below are uniform on
the arc.

    |Ψ − γ F/(2R³)|                    ≤ 10^4 γ/R⁴
    |∇Y Ψ·e + 3γ F/(2R⁴)|            ≤ 10^5 γ/R⁵
    |∇Y Ψ|                            ≤ 1000 γ/R⁴
    |A − γ [3(q·e)e − q]/R³|          ≤ 500 γ/R⁴

To check them, expand on the straight segments from Y to the two ends.
They stay at distance ≥ 0.9R from zero. The weighted first displacement
vanishes, the second moment coefficient is αβ = ν and the absolute
third moment coefficient is ≤ ν. The Hessian of f is (3eeᵀ−Id)/R³.
Its radial derivative at fixed q gives the second displayed leading term.
For j = 3,4 the norm of the j-th derivative of f is at most 24/R⁴
and 204/R⁵ respectively. Differentiating the Hessian gives three terms
with coefficient 3 and one with coefficient −15 on unit vectors.
Another differentiation gives three double contractions with coefficient
3, six single contractions with coefficient −15 and one product with
coefficient 105. Bound each contraction by one. Taylor's remainders use
r ≤ 5 and λν = γ. For A use γ times the difference of the two gradients.
In particular |A| ≤ 11η, |q·A − γ F/R³| ≤ 10^4 γ/R⁴ and |F| ≤ 50.

At T the entire far potential is at most λ/(L−5) ≤ 2η/10^5.
Ignoring the outer kinetic energy gives
ε(T)+1/2 ≤ η/1000 + 2η/10^5. Put

    b = (S/R)³,      w = −b' = 3 S³ R'/R⁴,      M(t) = ∫ₜᵀ w F ds.

The weight is positive and decreasing by concavity. Integrate the
identity for ε−Ψ from t to T, keeping the upper bound at T. We get

    (ε(t)+1/2)/η ≤ (b(t) F(t) − M(t))/2 + 1/100.                (3)

Indeed the integral to add is +∫ₜᵀ ∇Y Ψ·Y' ds. Its leading radial
term is −η M(t)/2. The radial error divided by η is ≤ 10^5/(4S).
The transverse error is ≤ 1000 H ∫ ds/R² ≤ 3000 H/√S in the same
units. Charge 2·10^4/S for the endpoint Taylor errors and 25/100³
for the final leading term since L ≥ 100S. Including the terminal
energy allowance, the sum is below 1/100.

## 4. A close pair forced to be nearly circular

First use |M| ≤ 50 to obtain ε + 1/2 ≤ 51η. Set I = (r²−1)/2.
Then I ≥ 0 by NOHIT and

    I'' = 2ε + 1/r + q·A,         I'' + I/16 ≤ 153η.

Indeed 1−1/r = 2I/[r(r+1)] ≥ I/15 and q·A ≤ 51η.
For any ω > 0, integration by parts yields

    ω[I(t)+I(t+π/ω)] = ∫₀^(π/ω) (I''+ω²I)(t+s) sin(ωs) ds.

Take ω = 1/4. The endpoint at t+4π is nonnegative, so I(t) ≤ 4896η
whenever that interval fits. In particular this holds from 0 up to
the time B when R = 100S, since L−100S > 4πV. Hence on [0,B],

    0 ≤ r−1 ≤ I ≤ 5000η,     |u| ≤ 2,     |q''+q| ≤ 20000η.

Use the energy ceiling for |u|, and r−1/r² ≤ 3(r−1) for the last
bound. The time B is at least 7 by the speed bound. It is at most
30000 S^(3/2) since B/(100S)² ≤ ∫₀ᴮ dt/R² ≤ 3/√S by section 2.

## 5. The mean that the tide subtracts

Project on the **fixed** direction e(0). Write x = q·e(0), h = x''+x
and p = x(0)²+x'(0)². On [0,B], |h| ≤ 20000η and |x'| ≤ 2. Thus

    |x²+x'²−p| ≤ 80000η B ≤ 80000·30000·10^−16,

by differentiating the sum of squares. Also

    |F − (3x²−1)| ≤ 6·25·3H/√S + 10000η < 1/10000.

Indeed both projections have magnitude at most 5, they differ by at most
5|e−e(0)|, and r²−1 = 2I.

On [0,7] compare x with X(t) = x(0) cos t + x'(0) sin t. The difference
is the integral of h(s) sin(t−s) from 0 to t, at most 7·20000η in
magnitude. Pick τ in [0,π] with X(τ+s)² = p cos²s. This is possible
also when p = 0. At τ we have

    √p ≤ 1 + 5000η + 7·20000η ≤ 1.001,     p ≤ 1.01.

Set F₀ = 3p/2−1. In particular |F₀| ≤ 1. We claim that for 0 ≤ t ≤ 7,

    |M(t)−F₀| ≤ 1/100,       |b(t) F(t) − (3X(t)²−1)| ≤ 1/100.     (4)

For the first estimate use the exact identity

    2x² = x²+x'² − (xx')' + x h.

Integrate against w from t to B. The mass is at most one. Integration
by parts bounds the derivative term in magnitude by
10[w(t)+w(B)] + 10[w(t)−w(B)] = 20 w(t) ≤ 60V/S, since |xx'| ≤ 10
and w decreases. Thus the integral of w(F−F₀) on that interval costs
at most

    1/10000 + (3/2)(80000·30000·10^−16 + 60V/S + 5·20000η).

To compare with F₀ itself add at most 51 b(B) = 51/100³ for the
tail and its missing mass, and 1−b(t) ≤ 3·7 V/S at the beginning.
The sum is below 1/100. For the second estimate in (4), use the
projection error 1/10000, add 3(5+2)·7·20000η for replacing x by X,
and 50·3·7 V/S for replacing b by one.

## 6. Half a turn gives a contradiction

For t = τ+s, 0 ≤ s ≤ π, we have t ≤ 2π < 7. Put
F₁ = 3p cos²s−1 = F₀ + (3p/2) cos(2s). On this interval

    0 ≤ I − (1−1/r) ≤ 2I² ≤ η/100,      |q·A/η − bF| ≤ 1/100.

The first bound follows by factoring the difference using r ≥ 1, and
the second from section 3. Substituting (3) and (4) into the identity
for I'' gives

    (I''+I)/η ≤ 2F₁ − F₀ + 1/10.

Use the positive sine kernel again, now with ω = 1. The result is

    [I(τ)+I(τ+π)]/η ≤ ∫₀^π [F₀ + 3p cos(2s)] sin s ds + 2/10
                    = p − 2 + 2/10 ≤ −79/100.

In the integral put z = cos s and integrate F₀ + 3p(2z²−1) from −1 to 1.
Both endpoints on the left are nonnegative. This contradiction excludes
even a single such ascent and proves the diameter bound.

## 7. What the test decides

Take G = 1, masses 1,2,3, d = 1/1000, D₀ = 1/100 and planar positions
(0,0), (3ℓ,0), (0,4ℓ). Use velocities (1/10,0), (0,1/10), (−1/10,1/20)
before removing the common drift. The centre-frame kinetic energy is
97/4800 and the potential magnitude is 157/(60ℓ). Write W for the maximum
of the three thresholds on −E in (2). The following are exact comparisons
in [the tests](../../tests/test_b_diameter.py).

- ℓ = 12560/14400097 gives −E = 3000, equality in (1).
- ℓ = (157/60)/((W+3000)/2 + 97/4800) gives W < −E < 3000.
- In both cases 10^−62 < 3000−W < 10^−61 and the diameter bound lies
  between 10^63 and 10^64. The conclusion requires separation ≥ d.
  No claim is made here that either start avoids a hit.

At d = 1/1000 none of the 195 sampled starts passes (2). The largest
pair product already gives a ratio 2(−E)d/(G m_i m_j) below 43/1000
for each start. Away from this narrow energy range a far binary can
have room for a noncircular orbit. The estimate that forces I to be
small then fails. Whether a finite calculation can decide boundedness
for every exact start remains open.
