# 23. How much a distant flight turns the inner binary

The difficulty in [note 21](21-b-circuit.md) was to control the effect
of each return indefinitely. Here we use the large change of binary phase
on the distant flight. [Note 24](24-b-steering.md) uses it to choose
the next close passage. Both arguments are for a planar family with
three different positive masses. The far body stays the same.

I read the relevant parts of notes [15](15-b-excursion.md),
[16](16-b-radial-graph.md), [18](18-b-kepler-mean.md) and 21.
No paper is used. This is a hand proof for review. The ODE, differentiability,
volume and limiting arguments are by hand. [b_flight_time](../b_flight_time.totum.py)
checks scalar steps for the independent time estimate in section 7.
It does not check the first variations. All smallness thresholds below
are existential.

## 1. Family and result

Set G = 1. The masses in order are 1, ε, λε. Write

    κ = 1+ε,   K = κ+λε,   n = ε/κ,   f = κλε/K,   H = 8/5.

Use relative coordinates q,u for body 2 relative to 1 and Y,V for
body 3 relative to the pair centre. R = |Y|, p = dR/dt and h = Y × V
is signed. Fix the centre-frame energy E and angular momentum L with

    E/n = −1/2 + O(ε),      L = n + f H.

The constant here is bounded uniformly for the launches of note 24.
Put B = |V|²/2 − K/R and b = −B/ε. This b is the instantaneous binding,
scaled up to order one. Write J for positive quarter turn. The eccentricity
vectors and inner Kepler energy are

    c = −(q × u) Ju/κ − q/|q|,       A = −h JV/K − Y/R,
    I = |u|²/2 − κ/|q|.

Use the direction of A as angle zero. In this frame let z be c/λ and
φ be inner mean longitude in radians. Keep the prograde inner branch.
At R = S large the section coordinates at fixed E,L after taking out
rotation are (b,z,φ), separately for p > 0 and p < 0.

Fix a small constant β > 0, b in [β/2,3β] and |z| ≤ 8. Use slightly
larger closed ranges in the estimates. Take S sufficiently large,
λ sufficiently small, then ε sufficiently small, all positive. Constants
in first derivative bounds may depend on β. We specify the order of limits
because no uniformity as β goes to zero is needed.

Follow a point on the outgoing section forward to the maximum of R.
From the incoming section integrate **backwards** to the same type of
maximum. Write σ = +1 and −1 respectively. Use coordinates

    (a,Z,α) = (b,z,φ) at the maximum, with α lifted along the flight.

Each half has a unique such endpoint before leaving the exterior.
The following estimates include first derivatives in (b,z,φ), denoted
by the subscript 1. Small remainders as ε tends to zero are for fixed
S and λ. The bounds on the values of the first two changes have
absolute constants for β fixed.

    |a−b| ≤ C/S³,         ‖a−b‖₁ ≤ C/S² + o(1),
    |Z−z| ≤ C ε/S^(3/2),  ‖Z−z‖₁ = O(ε),
    ‖ε^(3/2) α − σ P(a)‖₁ = o(1),      P(a) = π/(2a)^(3/2).       (1)

Take α on any bounded initial phase chart, with no reduction modulo
2π at the end. For fixed initial φ we may invert (b,z) ↦ (a,Z)
on interior ranges. In these coordinates there is an additional
two-sided bound

    0 < c₀ ≤ |∂α/∂φ at fixed a,Z| ≤ C₀.                            (2)

Here c₀,C₀ may depend on S,λ,β but are independent of ε.
In particular the variation in (2) does not grow like the duration.
This distinction is essential to matching the two halves.

## 2. Coordinates and forces

The near-circular coordinates used here are smooth even at c = 0.
One verification uses the inner semimajor axis l = −κ/(2I),
the unit vector d = (cos F, sin F) and eccentric longitude F solving

    F − c × d = ℓ,

where ℓ is inertial mean longitude. Put g = sqrt(1−|c|²). Then

    q/l = d − c − (Jc · d) Jc/(1+g),
    u = (∂q/∂F) sqrt(κ/l³)/(1−c·d).

Rotating c to the first axis gives the ellipse with coordinates
l(cos F−|c|, g sin F) in those axes, with F measured from that axis.
These formulas give the inverse by extracting I,c, then d from the
invertible linear part and finally ℓ. Under the unforced flow
ℓ' = ω(I) = (−2I)^(3/2)/κ. This follows by differentiating F − c × d,
or by the constant areal speed. All coordinate changes and derivatives
used here are bounded on a fixed neighbourhood of the unit circle in
the unscaled variables.

Write F₀(X) = X/|X|³, e = Y/R, α₁ = 1/κ and α₂ = ε/κ. The exact equations are

    q'' = −κ F₀(q) + T,     T = λε [F₀(Y−α₁q) − F₀(Y+α₂q)],
    Y'' = −K F₀(Y) + W,
    W = K [F₀(Y) − α₁ F₀(Y+α₂q) − α₂ F₀(Y−α₁q)],
    E = n I + f(B−Ψ),
    Ψ = K [α₁/|Y+α₂q| + α₂/|Y−α₁q| − 1/R].

Throughout the exterior with q,u near the circular family,

    T = O(λε R⁻³),     W = O(ε R⁻⁴),     Ψ = O(ε R⁻³).           (3)

These estimates hold with derivatives in q,u,e and R∂_R at fixed
other arguments. Expand in q/R near zero. The weighted linear term
cancels and every remaining term for W,Ψ has a factor ε by smoothness
at ε = 0. For T use the difference of two fields.

To construct section coordinates orient A horizontally. Given h,b,R
and the sign of p,

    p² = 2K/R − 2εb − h²/R²,
    A = (h²/(KR)−1)e − (hp/K) Je.

This determines e. At a maximum use p = 0 and the larger root R
instead, so e points opposite A. In each chart solve

    I = E/n + (f/n)(εb + Ψ),
    h = H + (n/f)(1 − κ sqrt((1−λ²|z|²)/(−2I))).

The second equation is conservation of angular momentum. Its right
side is H + O(λ + ε/λ), with z derivative O(λ) at fixed I.
Substitute it in the first equation. At S the derivative in I of
the right side tends to zero by (3), even allowing O(1/λ) from h.
At a maximum R is of order 1/ε with bounded logarithmic derivatives
in b,h, and the same argument applies. On a sufficiently large
interval |I+1/2| ≤ Cε the map is a contraction into itself.
Thus the charts exist with bounded first derivatives. In particular
h tends in C¹, as ε goes to zero, to

    H + (1 − sqrt(1−λ²|z|²))/λ.

This tends to H as λ goes to zero. On the flight itself one can
use inertial c/λ, ℓ, e, h and b, without eliminating h. The first
energy equation alone determines I, with all implicit derivatives
controlled by (3).

## 3. From S to R = η/ε

Fix η > 0 small enough that 8βη < 1/4. Use increasing R as
independent variable on each half, integrating in the time direction
σ. In the stated collars w = |p| is comparable to R^(-1/2).
In this section let U denote the list of slow coordinates

    U = (b,h,e,c/λ,arg A).

The last coordinate is redundant and tracked by differentiation.
Primes in the next display are physical derivatives. Directly,

    B' = V·W,      h' = Y × W,       e' = h Je/R²,
    A' = −(h JW + h' JV)/K,
    c' = −((q × u) JT + (q × T) Ju)/κ,
    ℓ' = ω(I) + D_u ℓ · T.

For example the two terms from the unperturbed acceleration cancel
the derivative of q/|q| in c. Since |V| ≤ C/√R and |A| is near one,
division by σw gives bounds

| Quantity | Bound for its R derivative |
| --- | --- |
| b | C R⁻⁴ |
| h, c/λ, arg A | C ε R^(-5/2) |
| e | C R^(-3/2) |
| ℓ | ω(I)/(σw) + an error of magnitude ≤ C λε R^(-5/2) |

The first two lines give small changes. The energy relation keeps
the inner orbit near the circular family. By first exit, taking S
large and then the masses small, all the required collars last to
η/ε. In particular the far distances are large and the inner
separation is above 1/2.

Here are details for derivatives, since a bound growing exponentially
with physical time would invalidate this argument. Differentiate
with respect to any unit initial coordinate direction. Denote variations
by δ, with D(R) the running maximum of |δU| and 1. At fixed R,

    |δw|/w ≤ C(εR |δb| + |δh|/R),
    |δI| ≤ C λ ε (|δb| + R⁻³ (D + |δℓ|)).

For the second estimate explicitly differentiate at fixed R in the
inertial chart. The inverse ellipse formulas give

    |δq| ≤ C(|δI| + λ|δ(c/λ)| + |δℓ|),
    δI = (f/n)(ε δb + Ψ_q δq + Ψ_e δe).

The partial derivatives of Ψ are O(ε/R³). Absorb the coefficient
of |δI| on the right, using f/n = O(λ). No derivative of a
radius-dependent hitting time is being estimated in physical time.

Consequently the first two rows of the table can be differentiated
at a cost of a factor C(D+|δℓ|). For the third row the factor is
just CD. For the last row we obtain

    |d(δℓ)/dR| ≤ C[(R^(-1/2) + εR^(3/2))D + εR^(-5/2)|δℓ|].

Indeed the dangerous divisors occur in differentiating 1/w,
and the derivative of the frequency is bounded. Integrating with
the scalar integrating factor gives

    |δℓ| ≤ C (√R + εR^(5/2)) D(R).

Indeed the integral of the coefficient of |δℓ| is at most
2Cε/(3S^(3/2)). Its exponential is bounded by two. Bound D by
its final value on the interval and integrate the other two powers
of R directly. This estimate includes the bounded starting variation
of the inertial longitude since we fix the initial apsis direction.

Substitute in the slow rows. With T₀ = η/ε, the integrals controlling
the increments divided by D(T₀) are at most constants times

    S^(-5/2) + ε/√S                    for b,
    ε/S + ε² T₀                         for h, c/λ, arg A,
    S^(-1/2)                            for e.

The sum is small, so D is bounded by twice a constant for the initial
chart. The constants here can be uniform for small λ by taking ε
sufficiently small after λ. This proves the bounds for a,Z in (1)
up to the cut, including the rotating frame.

## 4. Near the maximum

Set x = εR, v = σp/√ε. Let τ be elapsed time in the chosen direction
multiplied by ε^(3/2). Starting at x = η we use

    dx/dτ = v,
    dv/dτ = −K/x² + ε h²/x³ + e·W/ε².

Stop at the first v = 0. In addition to U track the scaled longitude
ξ = ε^(3/2) ℓ. On any fixed compact region with x bounded away from zero
and bounded v the right sides have the following orders.

| Variable | Rate in τ |
| --- | --- |
| b | O(ε³) |
| h, c/λ, arg A | O(ε^(5/2)) |
| e | O(√ε) |
| ξ | σ ω(I) + O(λε⁴) |

Use the physical derivative formulas above, including on a small
continuation past the turn. The orders also bound partial derivatives
at fixed unscaled ℓ. For ξ derivatives of the oscillatory terms,
multiply their bounds by ε^(-3/2). The e equation has no longitude
dependence. For ω(I) the oscillatory part of I is O(λε⁴) by (3).
In detail the ξ partials of the rates of b, the second row, e
and ξ are respectively O(ε^(3/2)), O(ε), zero and O(λε^(5/2)).
Similarly W/ε² is O(ε³), with ξ partial O(ε^(3/2)).
Thus the vector field converges in C¹
to the radial Kepler field, with U constant and dξ/dτ = σ.
The cut data have bounded derivatives by section 3. The limit
turn occurs at x = 1/b_cut with strictly negative acceleration
bounded away from zero. A common compact collar and bounded time
suffice for all cut data. Continuous dependence of the flow and its
linear variation equation, followed by implicit differentiation at
the simple turn, gives C¹ convergence of the endpoint map.
More explicitly keep b_cut between β/4 and 4β. One can use
η/2 ≤ x ≤ 8/β and |v| ≤ 4/√η, continuing the limiting solution
a short uniform time past v = 0. On this collar dv/dτ ≤ −β²/128
for sufficiently small ε. If the turn time is τ₀, then

    δτ₀ = −δv(τ₀)/(dv/dτ)(τ₀),
    δU_end = δU(τ₀) + (dU/dτ)(τ₀) δτ₀.

The right sides use fixed-clock variations. They are bounded
and differ from the limiting formulas by o(1) with the same cut
values and variations, by the integral equations on this finite
interval. In
particular the additional changes of the slow coordinates in row
two cost O(ε^(5/2)) in value and O(ε) in derivative. The first row
costs O(ε³) and O(ε^(3/2)) respectively.

It remains to check the scaled phase accumulated **before** the cut.
With x = εR its main integral, apart from the sign, is

    ∫_{εS}^η ω(I) [2K/x − 2b − εh²/x²]^(-1/2) dx.

The integrated perturbation to ℓ from T tends to zero in scaled C¹
by the second-row bounds of section 3. For each fixed x > 0,
b(x/ε) − a tends to zero in C¹ by the tail estimates of sections 3
and 4. The same is true of ω(I) − 1 by the bound on δI. The
integrand and each first variation are bounded by C√x, since
ε/x ≤ 1/S and εR ≤ η. Hence subtracting the integrand with
K = 1, h term zero, b = a and ω = 1 gives o(1) in integrated C¹,
uniformly by splitting at any small positive x. Section 4 supplies
the rest of the integral up to the turn. Changes of frame cost o(1)
after scaling. In total we get σ times

    ∫₀^(1/a) (2/x − 2a)^(-1/2) dx = π/(2a)^(3/2),

using x = sin²(t)/a. This proves (1).

## 5. Volume controls the remaining derivative

In Jacobi position and velocity coordinates the flow preserves volume.
Its divergence vanishes since accelerations depend only on position.
Outer polar variables (R,p,h,arg e) have unit absolute Jacobian, as
the two factors R and 1/R cancel. Inner variables (I,c,ℓ) have smooth
positive density with upper and lower bounds by section 2. Using
relative angles and rotating c into the A frame does not change
volume. For fixed R,p,h the direction of A is arg e plus a function
of R,p,h. Scaling c gives the common factor λ².

At fixed R,p the absolute Jacobian of (E,L) with respect to I,h
in these coordinates is comparable to nf. Indeed L_h = f, L_I = O(n),
E_I = n + O(f ε/R³), E_h = f(h/R² − ∂_h Ψ), with ∂_h Ψ = O(ε/R³)
at fixed I,R,p,z,φ. The A direction has bounded h derivative.
In particular, writing D for the absolute Jacobian just computed,
the local volume is

    λ² ρ(I,c,ℓ) / D · dE dL d(arg A) dR dp d²z dφ,

up to a constant depending only on the masses. Here ρ is the
positive bounded inner density. The transformation is triangular
in the indicated order because the change to E,L is made at fixed
R,p,z,φ and overall angle. There is no factor involving 1/p in
this elimination, even on p = 0. Thus fixing the two integrals
and dropping the overall rotation gives density comparable to
λ²/(nf) in (R,p,z,φ). The induced crossing
measure multiplies this by the absolute normal speed and deletes the
normal differential. To see invariance, include E,L, rotation and
elapsed time as extra coordinates of a tube of trajectories.
Volume preservation equates the endpoint Jacobians. E,L are unchanged
and rotation is translated, so their differentials contribute no
factor. Shifting the time origin on each trajectory to the other
crossing is also a translation. This argument is local and works
for either time direction.

At S the extra factor in b coordinates is |p| |∂p/∂b| comparable
to ε by p²/2 = K/S − εb − h²/(2S²).
Here h_b = O(ε) from the implicit equations of section 2 at fixed
z,φ. At the maximum the factor is |p'| |∂R/∂a|, also comparable
to ε since |p'| is comparable to ε² and
εR = 1/a + o(1) in C¹ in the endpoint chart. Indeed at fixed
Z,α use the larger root

    εR = (K + sqrt(K² − 2εa h²))/(2a).

Here h and its first derivatives remain bounded by section 2.
The small factor in the section Jacobian is therefore the same
at the two surfaces even though their normal coordinates differ.
Consequently the full four-dimensional half-map has absolute
determinant bounded above and below by positive constants.
By (1), the block (b,z) ↦ (a,Z) at fixed φ is close to the identity
in C¹. The inverse on smaller ranges follows by contraction with
a collar for the small displacement. Dividing the full determinant
by that block determinant gives (2) by the chain rule.

## 6. Permanent escape on the other side

If b at S is below −β with |z| ≤ 8 and the speed is outward, suppose
also |b| ≤ C for a fixed constant. As long as b remains below −β/2,
p² ≥ K/R + εβ for sufficiently large S and bounded h. Thus |V|/p
is bounded. The b, h, c/λ estimates of section 3 apply up to infinity.
The change in b is less than β/2 for large S. The same continuation
argument excludes a first exit, gives positive limiting radial speed
and prevents a hit. There is no restriction here on how the body came
to be outgoing.

## 7. A separate estimate in physical time

For clarity about the clock, one can also estimate the absolute time
error on an exterior arc, without estimating derivatives. Rescale
units here so K = 1. Suppose the close pair stays bounded, h is bounded
and R is large. Let M be a maximum, freeze the comparison momentum
h₀ = h(M) and put b₀ = 1/M − h₀²/(2M²). The radial acceleration is

    R'' = −1/R² + h²/R³ + O(R⁻⁴) ≤ −1/(2R²).

Consequently w² ≥ d = 1/R − 1/M on either side. The torque satisfies
|h'| ≤ C/R³. Integrating from R to M using w ≥ √d gives
|h−h₀| ≤ 2C/R^(3/2) by the primitive below. The radial acceleration
therefore differs from the one with h₀ and no tide by O(R⁻⁴).
Integrate twice the acceleration in radius starting from the turn.
With w₀² = 2(1/R−b₀) − h₀²/R² ≥ d we obtain

    |w² − w₀²| ≤ C₁ d/R²,
    |1/w − 1/w₀| ≤ C₁/(2R²√d),      ∫_S^M dR/(R²√d) = 2√(1/S−1/M).

Thus the time from S to M differs from the comparison Kepler time by
at most C₁/√S, uniformly even as M goes to infinity. For the comparison
speed one needs h₀² ≤ S/2, ensured by increasing S. The estimates
of sections 3–5 address a different issue, how derivatives behave
during flights of duration comparable to ε^(-3/2).
