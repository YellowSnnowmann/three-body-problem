# 22. A bound for all time on B2

For the exact mirror start B2 of [note 9](9-kam-for-leaf-b-on-b2.md),
the following is a computer-assisted argument for

    121/280 < every mutual distance < 242/35

at all times. In particular there is no hit at 1/1000. This also works
on a narrow band of energies and for a disk of initial conditions on
a section. The bound covers the time **between** returns. The argument
never needs a return map on the interior of the disk.

I read note 9 and the relevant parts of the local programs linked
below. I use its trial curve and Taylor integrator. The iteration in
sections 4–5 is given here in full. The KAM paper cited there was not
consulted for this argument. Its theorem and the old program's
`sorry` are not premises here.

The joins to Newtonian motion, the analytic estimates, convergence and
the separation argument are by hand. [Section](../b2_section.chem.py),
[iteration](../b2_iteration.chem.py) and [inside](../b2_inside.chem.py)
check scalar parts. The numerical enclosures rely on Python integer
arithmetic, chemlean's elementary function bounds and the implementations
described below. There is no independent proof checker for the whole
argument. This deals only with mirror motion.

## 1. Coordinates and a test for starts

Take G = 1 and masses 1, 1, 1/10. The first two are related by a half
turn round the third's axis. This symmetry persists by uniqueness. In
the frame of their midpoint write r for their gap and h for the third's
signed height. Let l > 0 be r² times the angular speed of the pair,
choosing the positive orientation. Dots use physical time. Removing
the centre of mass and fixing the cyclic angular momentum l/2 gives

    E = (ṙ² + l²/r²)/4 + ḣ²/21 − 1/r − 1/(5 sqrt(r²/4 + h²)).

Indeed the reduced masses are 1/2 and 2/21. Use the pair angle in
radians as clock, denoting differentiation by a prime. Put

    W = l²/(2r),   y = h/r,   X = y/W = 2h/l²,
    W' = −l ṙ/2,   U = W y' − y W' = l ḣ/2,    D = sqrt(1/4 + y²).
    H = l² E = W'² + (4/21) U² + V_X(W),
    V_X(W) = W² − 2W − (2/5) W/D.

In V, D² = 1/4 + X²W². The equations in
[for_ever_fence](../for_ever_fence.chem.py) are

    W'' = 1 + 1/(20 D³) − W = −∂_W V_X/2,
    y'' = −y + y(1 − D⁻³)/W.

Here and below take |H + 22627/26250| ≤ 5·10⁻⁴⁹. Since
W² − (14/5)W ≤ H, we have 7/20 < W < 14/5. Thus r stays
bounded above and bounded away from zero. Each other distance is
at least r/2. Energy bounds both speeds, so the smooth motion continues
in both directions for all time. Both clocks run without bound since their rate ratio l/r² is
bounded above and away from zero.

On W' = 0 take the root with positive ∂_W V. Use

    S = 3.413474485143941,       A = 0.0158260258953528,
    x = S X,     Y = U/S,       x − iY = sqrt(2 A J) exp(2πiθ).

All decimal constants in the argument are exact. This sheet exists for
0 ≤ J ≤ 1.15. Indeed H − (4/21) U² > −1 ≥ V_X(1), V_X(0) = 0,
and ∂²_W V_X = 2 + 3WX²/(10D⁵) ≥ 2. The upper root is above 1
and the lower one below 1. The sheet also exists for U = 0 at **every**
real X. Motion crosses it transversely with W'' < 0.

**Claim.** Every start on that sheet with J ≤ 0.9 stays between the
strict distance bounds 5l²/56 and 10l²/7. B2 has r = 1, h = ṙ = 0,
pair velocities ±11/10 perpendicular to the gap, and ḣ = 1/2.
It gives l = 11/5, E = −187/1050, H = −22627/26250, W = 121/50,
U = 11/20 and J = (U/S)²/(2A) < 0.9.

[distance_bounds](../b2_stay.py) tests rational data on this section.
It checks the energy interval by squaring a positive pull, so it also
works when D is irrational. For many further exact examples take h = 0.
Lines of slope t through B2 in the (W,U) plane cut the energy ellipse
again at

    z = −(51/25 + 22t/105)/(1 + 4t²/21),
    W = 121/50 + z,     U = 11/20 + tz.

For rational t near −10 these pass the test by strict inequalities.
Take any positive rational l, r = l²/(2W), pair speeds l/(2r) and
ḣ = 2U/l.

**Off the section.** For W ≥ 2 move towards increasing W, backwards
if W' < 0. Since W'' ≤ −3/5 while W ≥ 2, one reaches the upper
sheet within 5|W'|/3 radians. Along this segment |U| < 5/2 by
V ≥ −49/25. Extend x = SX, Y = U/S to this segment. Then

    X' = U/W²,             U' = W y'' − y W'' = −(21/20) y/D³.

Since |y| ≤ D and D ≥ 1/2, both |x'| and |Y'| are below 3.
The test therefore allows a nonzero initial gap rate when W ≥ 2 and

    (|x| + 5|W'|)² + (|Y| + 5|W'|)² ≤ 2A · 0.9.

The claim on the section gives the same bounds in both time directions.
The strict inequalities at B2 give an open set within the mirror family.

## 2. The actual return

Let P be the next downward crossing of W' = 0 on the upper sheet.
We need only an annulus. With w = (5 + √5)/10, the bounds to be
verified are

    P(θ,J) = (θ + w + f, J + g),    |f| ≤ 0.1,    |g| ≤ 0.2,
    |Im θ| ≤ 0.05,                  |J − 1| ≤ 0.15.

First consider [kam_b2_taylor](../kam_b2_taylor.py). Its only use of
H in the initial value problem is the ball for −H in `start`. In
units 2⁻¹⁶⁰ this ball has centre
1259786573252812964959801017518908033743039453330 and radius 1.
[b2_barrier](../b2_barrier.py) checks containment of the whole H
interval. Subsequent evolution has no H parameter. The same enclosure
therefore works separately for every fixed H in this interval.

Here are details of the join to that code.

* For each complex polydisc of starts the energy equation is solved
  near a polynomial guess. With residual ≤ ε, slope modulus ≥ m and
  second derivative bounded by L, the test 2Lε < m² gives a root
  within 2ε/m by contraction with the slope frozen at the guess.
  The derivative there stays nonzero and has positive sign for real
  inputs. Its formula is 2W − 2 − 1/(10D³). Thus we selected the
  upper sheet. The local analytic roots agree by uniqueness.
* Taylor models keep polynomials plus enclosures. Multiplication
  charges discarded terms by absolute values. The extra variables
  in `absorb` encode correlated errors. For any guessed matrix M,
  Qη + e = Q(η + Me) + (I − QM)e. Both new errors are bounded
  before rescaling. Floating guesses choose M but supply no bound.
  The time series use complex rooms enclosing the flow by the rate
  bound times the step length, then Cauchy's estimate for the tail.
  In particular `_rates` requires a positive lower bound for
  1/4 − |y|² throughout each room. **Every real segment used here
  has |y| < 1/2**, including the final event window.
* At the end `_event` applies the same contraction test to W' as a
  function of time. In the final window W > 7/5 for real starts,
  so W'' < 0. The window starts after time zero. On every earlier
  step `_next_check` excludes zeros, puts W below 1, or has W > 7/5
  with W' initially nonpositive and strictly decreasing. Thus there
  is no intermediate meeting with W' = 0, W > 1. The return time is
  positive and varies smoothly near each real input.
* The complex solution follows the analytic ODE, and the simple event
  defines the analytic continuation of P. Enclosures need not vary
  analytically. The true solutions do, by local uniqueness and the
  implicit function theorem. Two intersecting open polydiscs with
  real centres have a connected intersection containing an open real
  set. The maps agree there by the first return check and hence agree
  throughout. Reflection (y,y') ↦ (−y,−y') gives P(−x,−Y) = −P(x,Y).

**Exactness.** In the reduced mechanical system use the primitive
p_r dr + p_h dh, with p_r = ṙ/2 and p_h = 2ḣ/21. Fix l and E.
The variation of its integral on a trajectory segment equals the
difference of endpoint primitives. Indeed integrating by parts leaves
the integral of the variation of the Hamiltonian, zero at fixed E.
Using a common interval with a variable time scale gives the same
formula since the scale multiplies that zero. On the section p_r = 0,
so this proves exactness for a nonzero constant times Y dx.
The latter differs from (Y dx − x dY)/2 = 2π A J dθ by d(xY/2).
Consequently P preserves the integral of J dθ around closed curves,
and det DP = 1 by exterior differentiation, also on the complex domain
by continuation. No orbit inside the inner rim was needed.

## 3. Bounding the map and a trial curve

Here are the details of the faster cover in [b2_cover](../b2_cover.py).
Write s = √J, R₀ = √(2A). Use the larger disk |s − 1| ≤ R where
R = 0.15/(1 + a) and a is the downward square root bound for 0.85
in [kam_b2_fence](../kam_b2_fence.py). This contains the chosen
branch since Re √J ≥ √0.85. With 20 evenly spaced centres in half
a turn, `needed_radius` bounds both Cartesian offsets by

    R₀ cosh(π/10) (R + 2π sqrt(1/80² + 0.05²)) + centre rounding.

This is less than 0.075055, the input radius, itself rounded upwards
in the models. The expression follows by integrating the sine and
cosine derivatives along a straight line. The reflected discs cover
the other half.

Set a₋ = x − iY, a₊ = x + iY. Bound the two relative deviations of
the returned a₋, a₊ from exp(2πiw) a₋, exp(−2πiw) a₊.
Bound g by the change in
a₋a₊ divided by 2A. These functions are holomorphic, with nonzero
input denominators. By maximum modulus in s and in exp(2πiθ) it
suffices to check |s − 1| = R and Im θ = ±0.05. Conjugation
interchanges the deviations, so one edge suffices.

Use 8 angular cells per disc and 40 arcs in s. The coordinates
ξ are offsets from the stored centre divided by the actual radius r₀
rounded up to units 2⁻¹⁶⁰. Their displacement from the rounded cell
centre is at most

    R₀ cosh(π/10) π ((1 + R)/320 + R/40) / r₀ + 10⁻⁸.

The two angular half widths in radians are π/320 and π/40.
Each elementary factor at the centre is checked within 10⁻¹³.
Each real component is a sum of at most two products of four
factors of modulus below 2, including the components of s. Telescoping
the products, dividing by r₀ > 0.07 and rounding both components to
2⁻³² costs less than the added 10⁻⁸.

For one monomial of powers i,j, with centre coordinate moduli bounded
by b,c and displacement ≤ d, charge the variation

    (b+d)^i (c+d)^j − b^i c^j.

All coefficients in this difference are nonnegative. Sum with absolute
coefficients and add the stored model remainder once. The centre value
itself uses signed integer complex arithmetic. Only actual points must
be in the model domain, since the variation bound concerns a polynomial.
Divide by the respective lower bounds R₀(1−R) exp(∓π/10).
If C bounds both relative deviations, the check gives C < 1 and
bounds both logarithms by C + C²/(2(1−C)). Their difference divided
by 4πi supplies f. On real points it is the rotation correction in
turns. This proves the bounds of section 2 and fixes the lift.

Use the exact coefficients in [the curve file](../data/kam_b2_curve.json)
with the conventions of [kam_b2_curve](../kam_b2_curve.py),

    K(t) = (t + u(t), v(t)),
    u = Σ_{j≥1} u[j−1] sin(4πjt),    v = Σ_{j≥0} v[j] cos(4πjt).
    E = P(K) − K₊,     K₊(t) = K(t+w).

From here E means the error. Bounds on strips come from summing
absolute wave amplitudes times exp(4πj width), with an extra factor
4πj for derivatives.

| Width | u bound | v−1 bound | u' bound | v' bound |
| --- | --- | --- | --- | --- |
| 0.038 | 0.012 | 0.08 | 0.16 | unused |
| 0.008 | 0.008 | 0.052 | 0.1 | 0.72 |

Thus on the wide strip K fits the map domain and |E| ≤ 1 in max
norm. The error has period 1/2 by reflection. At t = j/802 for
0 ≤ j < 401, `point_return` and `errors_at` bound it by 8·10⁻³³.
The real lift error is below 0.1 + 2·0.012 turns. The positive dot
product and the arctangent in `errors_at` therefore give this same lift.

Put x = exp(4π·0.008), q = exp(−4π(0.038−0.008)). In the discrete
Fourier transform each coefficient costs at most the sample bound.
Frequencies outside [−200,200] alias into that range, with no larger
weight x^|j| than their original weight. Their true coefficients
are bounded by exp(−4π·0.038 |j|) by contour shift. Charging each
omitted wave twice, for itself and its alias, gives

    ‖E‖₀.₀₀₈ ≤ 8·10⁻³³ (1 + 2 Σ_{j=1}^{200} x^j) + 4 q^201/(1−q)
              < 10⁻²².

We also need the mean twist. Write a = 1 + u', T = ∂_J f(K)/(a a₊).
With h = 10⁻⁶, room b = 0.15 − ‖v−1‖₀.₀₃₈ − h using the computed
upper bound, the centred difference for ∂_J f has error ≤ 0.1 h²/b³
by Cauchy's third derivative estimate. The two output angles differ
by at most 0.2 turns, so the principal arcsine of the oriented sine
gives their difference in radians. Its error from using the sine
alone is at most the cube of its absolute value, by the positive
series of arcsine and π/2 − 1 < 1. The program also checks the dot
product and sine interval. For the 31 equally spaced samples over
half a turn only nonzero multiples of 31 affect the average. By the
same contour shift their total is at most

    2 (0.1/b) (1 − ‖u'‖₀.₀₃₈)⁻² z/(1−z),   z = exp(−4π·0.038·31).

Including both errors, `twist_bound` gives |mean T| ≥ 0.067.

## 4. Solving the rotation equation

Use supremum norms on strips and the maximum over components.
A subscript + shifts the argument by w. For a one-periodic analytic
h on width ρ there is a zero-mean solution

    ξ − ξ₊ = h − mean h,     ‖ξ‖_{ρ−δ} ≤ ‖h‖_ρ/(2δ)

for 0 < δ ≤ 0.001, δ < ρ. Here is the estimate including the mean
subtraction.

For k ≥ 1, the distance of kw from any integer p is at least 1/(4k).
Otherwise the nonzero integer 5p² − 5pk + k², factored using w and
1−w, has absolute value below (5/4)(√5/5 + 1/4) < 1.
For 1 ≤ k ≤ M the fractional parts on either side of the nearest
integer are therefore spaced by at least 1/(4M), including the first
gap from zero. The j-th distance on each side is at least j/(4M).
Since |1−exp(2πiz)| ≥ 4 dist(z,ℤ) for real z, the sum of inverse
squared divisors up to M, including **both signs** of k, is at most
8M² by Σ j⁻² ≤ 2.

Set x = exp(−4πδ). Partial summation bounds the sum weighted by
x^|k| by 8x(1+x)/(1−x)² ≤ 16/(1−x)². Divide each nonconstant
Fourier coefficient by 1−exp(2πikw). Parseval on the two edges
bounds the sum of squared coefficients of h with weights
exp(4πρ|k|) by 2‖h‖². Cauchy–Schwarz now gives absolute convergence
and the factor 4√2/(1−x) ≤ 1/(2δ), since
1−x ≥ 4πδ/(1+4πδ) ≥ 12δ. The zero mode never entered.

## 5. Correcting the curve

Start at width ρ = 0.008. At step n use δ = 0.001·2⁻ⁿ and lose
3δ of width. Maintain

    ‖u‖ ≤ 0.009,     ‖v−1‖ ≤ 0.06,     ‖u'‖ ≤ 0.12,    ‖v'‖ ≤ 0.75,
    |mean T| ≥ 0.06,     e = ‖E‖ ≤ 2·10⁻²² / 32ⁿ.

Let b = v'. Use a frame Q with columns (a,b) and (0,1/a). Its
determinant is one and both Q and its inverse have row sums in
absolute value below 2. Put

    η = Q₊⁻¹ E,       B = Q₊⁻¹ DP(K) Q.

Thus ‖η‖ ≤ 2e. On losing δ, the first column of B differs from
(1,0) by Q₊⁻¹ E', at most 2e/δ. The second is (T,d) with
‖T‖ ≤ 0.1/(0.09·0.88²) < 3 by Cauchy. If the first column is
(1+p,q), det B = 1 gives (1+p)(d−1) = qT−p. Since |p| < 1/2,
|d−1| ≤ 16e/δ. Hence B differs from the triangular matrix with
diagonal 1 and upper entry T by at most 18e/δ in row norm.

Exactness gives the key estimate

    mean η₂ = −mean(E₂ E₁'),       |mean η₂| ≤ e²/δ.

Indeed the integral of J dθ is equal on P(K) and K₊. Subtracting
the two integrands gives a₊ E₂ − b₊ E₁ + (v₊ E₁)' + E₂ E₁'.
The first two terms give η₂, and the derivative integrates to zero.

Solve first for a zero-mean Z and then choose a constant c,

    Z − Z₊ = −η₂ + mean η₂,
    W₂ = Z + c,      c = −mean(η₁ + T Z) / mean T,
    W₁ − (W₁)₊ = −η₁ − T W₂.

The last right side has zero mean. Use section 4 twice, once on
each equation. On width ρ−δ, ‖Z‖ ≤ e/δ and
‖W₂‖ ≤ (1 + (2δ+3)/0.06) e/δ ≤ 52e/δ. On ρ−2δ the zero-mean
solution has ‖W₁‖ ≤ 79e/δ². All functions are real on the real axis.
The correction Δ = Q(W₁,W₂) has norm at most 160e/δ² and derivative
at most 160e/δ³ on ρ−3δ.

For K + Δ the linear part of the new error including E is

    Q₊ (η + B (W₁,W₂) − ((W₁)₊,(W₂)₊)).

It costs at most 2(e²/δ + (18e/δ)(79e/δ²)). The nonlinear part
comes only from f and g, both bounded by 1 within max radius 0.03
of K since 0.008 + 0.009 + 0.03 < 0.05 and 0.06 + 0.03 < 0.15.
Apply Cauchy on the complex line along the correction. Its norm is
less than 0.015, so the geometric tail costs at most
2‖Δ‖²/0.03² < 2300‖Δ‖² for a nonzero correction. Altogether

    e_new ≤ 7·10⁷ e²/δ⁴ ≤ e/32.

The last comparison holds initially and improves by a factor two
per step. The total loss of width is 0.006. The sum of the correction
bounds, even for derivatives, is less than 10⁻⁹ since their ratio
is at most 8/32. This preserves the first four bounds with room.
For the twist compare each new curve directly with the initial one.
Along the segment between them both inverse slopes are bounded by
1/0.88. Each partial derivative of ∂_J f is at most 2/0.03² by
Cauchy on the polydisc, and |∂_J f| ≤ 1/0.03. Thus the twist changes
by at most

    10⁻⁹ (4/(0.03²·0.88²) + 2/(0.03·0.88³)) < 0.007.

This completes the induction. Uniform convergence gives an analytic
curve on the open strip of width 0.002, with P(K) = K₊ exactly.
Its angle increases strictly once around the circle. Its real image
is a graph in (θ,J) with 0.94 ≤ J ≤ 1.06.

## 6. Why the inside cannot escape

The fixed H manifold of the reduced motion is diffeomorphic to
ℝ × S². To see this, for each X let m be the unique minimum point
of V_X on W > 0. Use the coordinate

    z = sign(W−m) sqrt(V_X(W) − V_X(m)).

This is smooth with positive derivative even at m, by strict convexity
and Taylor's formula with integral remainder. The minimum depends
smoothly on X. At W = 0 the potential is 0 > H and it tends to
infinity as W grows. Hence the entire sphere

    z² + W'² + (4/21) U² = H − V_X(m)

is available at each X, with strictly positive squared radius.
Rescaling gives the product. In particular every loop contracts
and both tails X ≥ 10/7 and X ≤ −10/7 are connected.

Flow the invariant curve to its next return and identify the ends by
the rotation. This gives a smooth embedded torus. In detail, the
return time is positive and smooth on a compact circle. Transversality
gives local flow coordinates, also across the seam using the return
diffeomorphism. Two segments cannot meet at distinct interior ages,
since then the earlier starting segment would have an intervening
upper crossing. At equal ages uniqueness gives equal starts. This
shows injectivity after identification, and compactness gives the
embedding. The torus meets W' = 0, W > 1 **only** in the graph of
section 5. By section 2, |y| < 1/2 on the entire torus. Thus
|X| = |y|/W < 10/7 everywhere on it.

From the section origin X = U = 0 follow the upper root with U = 0
to X = 10/7, or to X = −10/7. Each path crosses the torus exactly
once, transversely. Indeed in the section these are rays of fixed
angle, and at their ends J > 1.06. The graph is transverse to each
ray and the flow is transverse to the section.

Neither endpoint can be joined to the origin avoiding the torus.
Otherwise there is a piecewise smooth loop crossing it just once.
Here is a direct separation argument. The orientable torus in this
orientable three-manifold has a smooth unit normal. Normal segments
give a signed collar by the inverse function theorem and compactness.
In that collar take the one-form ψ(s) ds, s the signed normal
coordinate and ψ a smooth bump of integral one supported near zero.
Extend by zero. This form is closed. With sufficiently small support
its integral round the loop is ±1 by transversality and compactness
away from the crossing. But the loop contracts, so Stokes' theorem
gives zero.

Every point of the section disk J ≤ 0.9 joins the origin by a radius
on the upper sheet disjoint from the torus. Its orbit cannot meet the
invariant torus by uniqueness. If it reached a tail, we could join
the arrival point to the corresponding U = 0 endpoint within that
path-connected tail. The radius, orbit segment and last path would
then join the origin to that endpoint without crossing the torus.
This proves |X| < 10/7 along the orbit. Finally

    5l²/28 < r < 10l²/7,        |h| < 5l²/7,
    r/2 ≤ sqrt(r²/4 + h²) < 10l²/7.

This proves the claim. In the full problem without mirror symmetry,
the dimension argument fails. A two-dimensional torus in the larger
energy surface does not separate the exits this way.

## 7. Reproduction

From the root run

    uv run python three_bodies/b2_barrier.py --replay --workers 20
    uv run pytest three_bodies/test_b2_barrier.py

The first command recomputes 20 complex discs, checks all stored fields
except timing, follows 401 real samples and 62 twist probes, and checks
the strip estimates. The tests include the three chemlean files.
Without `--replay` the script uses the stored discs and takes the
sample and twist bounds as inputs. It checks input hashes to detect a
different trial curve or model file. A hash does not validate the math.
