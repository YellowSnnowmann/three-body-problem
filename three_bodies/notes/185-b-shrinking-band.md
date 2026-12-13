# 185. A barrier close to zero outer binding

The interval in [note 184](184-b-polar-band.md) has fixed
width in the scaled energy. That would miss a return whose
radius is a high power of the angular momentum. Here is a
proposed extension. The width can go down to an exponential
in the cube of the angular momentum. The proof separates
the angular equations, which stay regular, from the clock,
which does not.

This is a hand argument in branch H of [the tree](../../LEAF_B.md).
It depends on the torque in [note 183](183-b-polar-torque.md)
and on the surface and invariant circle argument in note 184.
I read both, [52](52-b-averaging.md), [89](89-b-binary-clock.md),
[95](95-b-forced-pair.md), [98](98-b-parabolic-growth.md)
and [100](100-b-polar-alignment.md). I use the same invariant
curve theorem as note 184 with the source status given there.
The angular extension, derivative estimates and joins are by
hand. [Chemlean](../b_shrinking_band.chem.py) checks
the action identity, leading twist, circle derivative
and two scalar bounds. No program establishes this barrier.

## 1. H6. Statement and units

Use the units of note 95, including the floor one. Fix
positive mass ratios with unequal inner masses. Use the
**constant** p = ρ√K/|L| and notation of note 183. Take
pair 12 closest at launch. Write

    I∞ = (−2E)^(−1/2),       t = (I−I∞)/p²,
    D(t) = [−1/(2I²)−E]/p²
         = t (I+I∞)/(2 I² I∞²).

Here I is the inner Kepler action after a single change of
coordinates in section 2, used throughout the orbit. The
centering is important. An O(p²) error in t could exceed
the whole interval.

The proposed statement is that there exist a,d₀,η,p₀ > 0
such that for

    0 < p < p₀,       |E+1/2| ≤ η p²,       exp(−a/p³) ≤ d ≤ d₀

no safe segment can go from t = 5d to t = 2d, **or the
reverse**. There is no bound on the number of revolutions.
Here and below use segments in a safe prefix long enough
for the short binary test in at least one time direction
at each point. A fixed length 40 in physical time suffices
for small p, as detailed below. This restriction is automatic
on a safe future. Section 6 gives a formulation using actual
turns, without having to observe the changed coordinates.

## 2. H61. One exponentially accurate coordinate

On such prefixes note 95 section 2 gives uniformly

    r, |s| = O(1),       H = √K/p + O(1),
    R ≥ const p⁻²,       |V| = O(p),       |b| = O(p²).

For detail, initially one only knows R ≥ const/p from
energy, the floor and L. This excludes a nearest pair tie.
Since B ≥ −K/R and r ≥ 1 the physical inner energy lies
between −1 and −1/2+O(p). Hence its semimajor axis lies
between 1/2 and 1+O(p). In one time direction we have
at least 20 units, more than seven after rescaling by
the inner period unit. Apply note 89 (3) with D there
equal to half the current scaled outer distance, reversing
velocities if needed. It gives a_inner (1−|b|) ≥ 1−O(R⁻³).
Thus B ≤ O(p²), so |A| is bounded by the conic identity.
This improves R, then V, a_inner and b as claimed.

Use the exterior chart of note 52 with

    ξ = 1/(p² R),        N = Y/R,        ζ = V/p.

Choose fixed domains covering these bounds with room.
The canonical change preserves L. It gives

    E = −1/(2I²) + ρ B + U + F,
    U = −⟨Ψ⟩ + O(p¹² ξ³),        F = O(exp(−b₀/p³) ξ³),             (1)

for some b₀ > 0. U is independent of inner longitude λ.
The bounds hold after extracting ξ³, with any fixed finite
number of derivatives on smaller domains. From here on
coordinates are changed unless called physical.

Here is why the first error in (1) starts at twelve.
Spend fixed domain losses on two initial operations of
note 52. The first remainder is the bracket of ρ B with
the first generator, of order nine, plus O(p¹²). The
bracket has zero inner mean since the generator does.
The second operation therefore adds only O(p¹²) to the
mean and leaves O(p¹²) by the bracket estimate. Now
apply the halving argument with commuting terms ρ B
and the accumulated mean of size O(p⁶). Their combined
field is O(p³). The additional mean is O(p¹²) and
the defect exponentially small. All bounds retain ξ³
by section 4 there. One may use a predetermined number
of steps from uniform majorants for each p. Smooth
dependence on p of that integer is never needed.

The inverse changes of inner entries are O(p⁶ ξ³).
The changes of N,ζ,ξ are respectively O(p⁷ ξ⁴),
O(p⁷ ξ⁴), O(p⁷ ξ⁵) by the outer bracket, with the
same estimates for the forward change. In particular

    D(t) = −ρ B_physical/p² + O(p⁴ ξ³).                           (2)

This also proves t bounded on the prefix. The estimate
is useful at a remote turn. At a general point the
error in (2) can be much larger than d.

## 3. H62. Angular equations through the limiting apocentre

Put q₀ = p² H²/K, W = 1+A·N = q₀ ξ. Here q₀ is a
scalar, unrelated to the binary position. Reconstruct

    ζ = √(K/q₀) m × (A+N),       dχ/dtime = √(K q₀) p³ ξ².

The perturbations from a Hamiltonian term of size M ξ³
with smooth bounded coefficient contribute at most

    O(M ξ³) to the physical time rates of inner elements,
    O(M ξ³) to dh/dtime,
    O(p M ξ³) to dA/dtime and the extra part of dN/dtime.

For these bounds omit the unperturbed inner longitude
rate. Indeed the corrections to dY/dtime and dV/dtime
are O(M ξ³/p) and O(p² M ξ⁴). In h use the product rule
and in A differentiate V × h/K − N, canceling the Kepler
terms. The extra N rate is O(p M ξ⁴). All these estimates
are for smooth factors after substitution, including
at ξ = 0. Division by the χ rate thus leaves a factor
ξ in every perturbation. The unperturbed N rate in χ is
m × N. In particular a circuit or any part of it changes
t by O(p⁻⁵ exp(−b₀/p³)) from the sole term F. This
estimate uses no differentiation in the fast angle
along the trajectory.

Near the alignments use the frame of note 183. Put
ψ = θ−φ, the true anomaly of A, and e = |A|. Energy gives

    e² = 1 − 2 q₀ D(t)/(ρK) − 2 q₀ (U+F)/(ρK p²),
    W = 1+e cos ψ.                                                (3)

After substituting W/q₀ for ξ the derivative of the
equation for e has magnitude bounded below near e = 1.
It defines a smooth root there, even at t = 0, ψ = π.
For t near zero set e₀ = √(1−2 q₀ D(t)/(ρK)) and
W₀ = 1+e₀ cos ψ. In fact

    e−e₀ = p⁴ W³ times a smooth bounded function,
    W = W₀ (1 + O(p⁴ W₀²)).                                      (4)

For the second line factor W₀ = W(1+O(p⁴ W²)) in the
first and invert the factor. The error after extracting
p⁴ W₀² is smooth. For positive t this yields W comparable
to t+1+cos ψ. The angular speeds dθ/dχ and dψ/dχ are
1+O(p⁴) for c = O(p) since the frame and the inertial
apsides move by O(p⁴) per unit χ. For ψ the frame terms
cancel. These formulas extend the **slow equations**
with F omitted through t = 0. They make no assertion
that an actual parabolic orbit returns.

For clarity, use θ as independent variable in the slow
map, holding t constant when F is omitted. On a signed
neighborhood of the limiting point take θ = 0 for
alignment and θ = π for opposition, so the section is
near periapsis in both cases. The latter choice changes
the lower limits of primitives in note 183. Their added
constants multiply zero means, and the full circle
means are unchanged. The slow variables z of note 184
are regular after scaling. Indeed db/dχ = O(p⁵) for
|b| = O(p²) by the quadrupole zero on a circle and
the octupole bound. Also dC/dχ = O(p³), so even the
v rate is O(p). The same estimates hold with bounded
derivatives in t and z. The chart uses H through q₀
and pH, smooth functions of p,C near p = 0 by the
spin triangle. Derivatives of the bounded scaled rows
therefore stay bounded through a circuit.

It follows that the divided return rows in note 183
(2) hold uniformly down to t = 0, including any fixed
finite number of derivatives in t,z. More explicitly,
the terms from the O(p¹² ξ³) part of U cost O(p⁹)
in b,C and O(p¹⁰) in A per revolution. For the rest,
the integrands of sections 2 to 4 there use only W,
q₀, the regular spin frame and e bounded away from
zero. Replacing the frozen elements by their variations
uses the angular equations just bounded. Taylor expansion
of these smooth equations through the stated orders has
uniform remainder on the full closed angular interval.
There is no estimate here by elapsed physical time.
The implicit zero z_*(t), the fixed neighborhood in
the divided rows and the two pairs of gaps in note 184
section 3 consequently persist uniformly to t = 0.

## 4. H63. The long period and the twist

Use a band d ≤ t ≤ 6d and write j = t/d, ε = pd.
First omit F. Let ω be the increment in turns of the
inner mean longitude on the section. Uniformly near the
two alignments we claim

    p³ ω = (K/I³) (ρ/(2 D(t)))^(3/2) (1+O(p⁴)).                  (5)

The relative error has the same bound through eight
derivatives in j,z. The point of the claim is the
derivative in j. A mere estimate of elapsed time would
not establish twist.

In the frame attached to the spins the instantaneous
longitude rate in turns is 1/(2π I³) + O(p⁶ ξ³).
Indeed the inner tidal rates have this bound and the
frame derivatives in physical time do too. Use ψ as
integration variable. The integrand for p³ ω is

    q₀^(3/2) (1+O(p⁴)) / (2π I³ √K W²).

Take q_f equal to q₀ at entry. In a circuit q₀−q_f =
O(p⁴) since dH/dχ = O(p³). In (4) replace q₀ by q_f
in e₀. This costs O(p⁴ d) in W₀. All these estimates
hold with eight derivatives at **fixed ψ**, since the
slow equations and the initial and terminal anomalies
are smooth with bounded derivatives. More explicitly,
ψ starts at θ_section−φ, and advances monotonically
with dψ/dθ = 1+O(p⁴). Its range differs from a whole
turn by O(p⁴) at the terminal endpoint. This uses
the frame and apsidal rates for c = O(p) throughout
the neighborhood, without needing a fixed point. One can extend
the slow integration a fixed short way at either end.
For e_f = √(1−2 q_f D(t)/(ρK)), the denominator
1+e_f cos ψ is comparable to d+1+cos ψ, and each
positive order j,z derivative is O(d). Thus replacing
the integrand by the one with q_f and 1+e_f cos ψ
costs a relative O(p⁴), also after differentiation
of the error relative to that integrand. Indeed for
W_f = 1+e_f cos ψ every derivative of 1/W_f through
order eight is O(1/W_f) by the product rule applied
to W_f (1/W_f) = 1. In (4) the factor W₀/W_f is
one plus O(p⁴ d)/W_f with all numerator derivatives
O(p⁴ d), so all derivatives of its deviation from
one are O(p⁴). The other relative factors already
have smooth O(p⁴) deviations. Extending or
cutting the interval to exactly one period costs an
additive O(p⁴) with derivatives, since both endpoints
stay away from apocentre.

The mean of (1+e_f cos ψ)⁻² is (1−e_f²)^(−3/2)
by the Kepler period. Alternatively, with x = cos ψ
and y = sin ψ the derivative check gives
(1−e_f²)/W_f² = 1/W_f − e_f (y/W_f)′. The derivative
integrates to zero and the tangent half-angle substitution
gives mean(1/W_f) = (1−e_f²)^(−1/2). The q_f powers cancel. The absolute
integrals of the differentiated errors are bounded by
O(p⁴) times this same scale, which proves (5). On
z_*(dj) the rescaled increment p³ d^(3/2) ω tends
in C⁸ to K (ρ/(2j))^(3/2) as p,d tend to zero.
In particular the absolute twist in j is comparable to
p⁻³ d^(−3/2).

Now restore F. In j,z coordinates and lifted λ the
difference from the map without F is bounded in C⁸ by

    C ε^(−B) exp(−b₀/p³)                                          (6)

for some fixed B, provided this bound is sufficiently
small, increasing B if needed. Here is the derivative
argument. Work on a slightly enlarged positive band
with θ as independent variable over exactly 2π. The
unperturbed j,z equations have bounded derivatives.
The λ equation is independent of λ, and its coefficients
and first nine derivatives cost only fixed powers of
ε⁻¹ by (3), (4) and W ≥ const d. This remains true
with θ fixed instead of ψ since the claim now allows
powers of d⁻¹. The perturbations from F have the
exponential factor with only power losses, including
the change in the energy root from (3). Multiply the
lift of λ by a sufficiently high fixed power of ε.
This bounds the unperturbed vector field and its first
nine derivatives independently of the width. Each
derivative of the periodic perturbation in the new
coordinate costs only the inverse of this scaling.
Take B large enough to cover these losses, 2π time
of smooth dependence and rescaling back. In detail
the zeroth order difference obeys a linear Gronwall
bound, and each differentiated difference satisfies
the same bound with forcing from lower orders and
the differentiated perturbations. Induction gives (6).
One can work on a smaller neighborhood throughout,
as the unperturbed slow entries move by o(1) and the
perturbation is small. In particular there is no
exponential of the physical period in (6).

## 5. H64. A single choice of exponential width

We specify why only finitely many powers are required.
First fix the graph and comparison estimates of note
184, sections 3 to 5, using j in place of t. In their
small tube scale the base j and the normal displacement
by ε⁻¹², leaving λ in turns. By (5) the unscaled
frequency has C⁸ norm O(ε⁻³). Thus the base derivative
minus the identity and higher derivatives through
order seven are O(ε⁹). The derivatives of the normal
diagonal in the scaled base are O(ε¹²), and the
quadratic remainder has C⁷ norm O(ε¹²) on the unit
tube. The two normal gaps are at least κ p⁵, which
dominates ε⁹.

The graph iteration there works with graph size ε^M
for any one sufficiently large fixed M if the error
at zero is o(ε^(M+5)). Scaling back through five
derivatives costs a fixed power. The restricted area
on the approximate graph has density 2π p² d in j,λ.
All entries in the primitive and their needed derivatives
cost only powers of ε⁻¹ by (3) and W ≥ const d.
The section is actually near periapsis. The exactness
and intersection proof is unchanged. For the change
to the angle increment coordinate use (5), which has
nonvanishing j derivative along the approximate graph.
Its inverse through five derivatives costs fixed powers
by implicit differentiation. Thus a fixed power accuracy
of the graph and of (6) suffices for both the area
and the small C⁴ error in the invariant circle theorem.
The circle lies near j = 7/2, well inside the band.

In the fixed neighborhood the maximum argument of
note 184 needs only an error o(p⁵ ε^M) for entrance
to a tube of radius ε^M, taking M > 12. The discarded
length O(p⁻⁵ log(1/ε)) is at most a fixed power of
ε⁻¹. On the smaller tube the zero-threshold estimate
gives base error O(ε⁹/p⁵) in scaled coordinates,
uniform in segment length, by the same geometric sum.
These requirements, including the loss on changing
coordinates, impose a **finite** lower bound on the
needed error exponent. Choose an integer J larger
than that bound. Then choose a > 0 so small that

    a(B+J+10) < b₀.

For d ≥ exp(−a/p³) this makes (6) o(ε^J), absorbing
any fixed powers of p in the spare exponential. We
also have the small t drift of section 3 even after
division by d and summation over any fixed polynomial
in p⁻¹. None of these choices depends on a crossing
length or on the orbit.

To verify entry into the fixed neighborhood, suppose
the assertion of section 1 fails for this a. Take
counterexamples with p,d,η tending to zero and restrict
to a traverse from 5d to 2d or conversely within those
endpoints. Work between j = 9/2 and j = 5/2, with
the spare half units as buffers. By the drift estimate,
each point there has both angular windows needed in
note 184 section 2. In physical coordinates |A| → 1
and |b|/p² → 0 by (2) and the binary test. Apply the
finite window argument of note 100 first for fixed
secular length and then for length 1/|c| if |c|/p
is unbounded. It uses bounded ξ,ζ only. The angular
clocks in the two coordinate systems have ratio
1+O(p⁶) by the displacement estimates of section 2.
This gives alignment and c = O(p) uniformly, using
slightly smaller buffers after each step.

For the last window take section differences as in
note 184 (2). The estimates of section 3 above apply
also before v is known bounded. Use c = O(p) in the
frame rate, dC/dχ = O(p³) and the zero frozen mean
of xyW. The changes of q₀, l² and X,Y₁ are O(p⁴)
in one circuit. Thus D₀ C = O(p⁴) and
D₀ φ = C−σp+O(p³) uniformly. Bounded slopes of v
on time p²τ and uniform alignment then give v → 0
as in note 184. This places the entire central
traverse in the fixed neighborhood of a single sign.
After discarding the two ends the comparison orbit
would cross the circle near 7/2, in one direction
or the other. This proves the proposed exclusion,
subject to the hand arguments cited above.

## 6. H65. One actual turn controls the whole prefix

Write ξ_ph = 1/(p² R_physical) and h_* = exp(−a/p³).
There is a constant C such that any **physical radial
maximum** of radius M with

    1/(p² M) ≥ C h_*

bounds the diameter of the entire safe prefix by C M.
The same statement holds on the whole safe future if
there is one such maximum. Both conclusions allow
arbitrarily many other returns.

Indeed (2) and B_physical ≥ −K/R_physical imply
t ≤ C₁ ξ_ph everywhere. At a radial maximum
R″ ≤ 0. The radial equation gives

    H_physical²/(K M) ≤ 1 + O(M⁻²),
    −B_physical = (K/M) (1−H_physical²/(2 K M)) ≥ K/(3M).

Here the noncentral acceleration is O(M⁻⁴) by the
vanishing dipole and bounded binary diameter. Equation
(2) now gives t_turn ≥ c₁/(p² M) for a fixed c₁ > 0.
The correction is O(p⁴ ξ_ph³), hence small even relative
to ξ_ph. Set d = min(d₀, t_turn/5). It is at least h_*
for C large enough, and at least c₂/(p² M) by uniform
boundedness of ξ_ph. By section 5 and continuity t
stays above 2d on both sides of the turn. Comparing
with C₁ ξ_ph proves the radius bound. Absorb the
bounded binary diameter by increasing C.

## 7. H66. A necessary condition on an unbounded survivor

Suppose the future is safe, recurrent in the sense of
note 95 and unbounded. Then at **every** time

    −h_* < t < 5 h_*.

Indeed t ≥ 5 h_* anywhere would block access to t ≤ 2 h_*
in either direction, contradicting the arbitrarily large
radii and t ≤ C₁ ξ_ph. For the other sign suppose
t ≤ −h_* somewhere. Recurrence gives infinite future χ.
By the angular drift estimate, for the next 4π of χ
we still have t ≤ −h_*/2. Then (3) gives e ≥ 1/2.
Use the oriented angle ψ from A to N in the moving
outer plane, without using k to define an axis. Its
derivative is 1+O(p⁴) in χ by section 3, since the
inertial change of A is O(p⁴) and e is bounded below.
Hence it reaches π modulo 2π. There W = 1−e > 0 and

    D(t) = ρK W(1+e)/(2 q₀) + O(p⁴ W³) > 0,

a contradiction. This uses one finite angular window
and works even if the sign of the physical outer
energy changes during it.

In particular every radial maximum on such a survivor
would have to be at least a constant times
p⁻² exp(a/p³). The result restricts the whole itinerary
but leaves the exponentially small region itself open.
The constants are ineffective. It gives no proof of
safety, nor a test of the general rational input.
