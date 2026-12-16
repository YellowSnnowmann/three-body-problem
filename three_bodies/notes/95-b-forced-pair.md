# 95. A forced hit after many distant returns

A nearly circular binary can lose its clearance even when
the third body always stays far away up to the hit. We give
two tests on a forward orbit. Both use **many** outer
revolutions. The bounds are uniform as the outer period
goes to infinity. One test applies in the plane. The other
applies near a resonance in space.

* In the plane there is a necessary clearance for a whole
  circle traced by the eccentricity vector. For an unequal
  pair this circle usually has a nonzero centre.
* At squared inclination cosine 2/3 a component of the
  forcing keeps the same phase. This gives a larger lower
  bound on the clearance required to survive.
* For exact rational starts we compute the leading time to
  a first breach, in angular units. Two planar starts have
  identical energy, angular momentum and positions. For one
  there is a breach. The other stays clear for an arbitrarily
  large fixed multiple of that time in angular units.

These are asymptotic results with no numerical cutoff.
They leave the general all-time decision open.

I read parts of notes [17](17-b-diameter.md),
[20](20-b-passage.md), [89](89-b-binary-clock.md),
[90](90-b-turn-phase.md) and [91](91-b-grazing-end.md).
No outside paper is used. The mechanics, averaging, error
estimates, limits and joins to the
[scalar checks](../b_forced_eccentricity.totum.py) and
[exact examples](../b_forced_pair.py) are by hand.

## 1. The tests

Use units of length d, time √(d³/(G(m₁+m₂))) and centre
energy Gm₁m₂/d. Fix positive mass ratios. Write

    α = m₁/(m₁+m₂),   β = 1−α,    δ = α−β,    ν = αβ,
    γ = m₃/(m₁+m₂),   K = 1+γ,    λ = γ/ν,     ρ = λ/K.

Let q be position two minus position one, Y the third
position relative to the pair centre, and u,V the respective
velocities. Put

    r = |q|,     R = |Y|,     N = Y/R,      s = q × u,     h = Y × V,
    ε = |u|²/2 − 1/r,         B = |V|²/2 − K/R,
    b = u × s − q/r,          A = V × h/K − N,
    L = s + ρ h,              E = ε + ρ B − Ψ,
    Ψ = λ [α/|Y+βq| + β/|Y−αq| − 1/R].

L and E are conserved. Subscript 0 means the tested instant.
Start with pair 12 closest and all gaps at least one. Take

    P = |h₀|²/K → ∞,     |A₀| ≤ M,     E → −1/2,

for fixed M. Write k = s/|s| when defined, n = L/|L| and

    θ′ = |h|/R²,     θ₀ = 0,      τ = 3γ θ/(4√K P^(3/2)),
    z = P b,         w = 5δ/4.

Call a future recurrent here if it has points in a bounded
region of relative position space at arbitrarily late times.
This includes STAY and unbounded motions with repeated
returns. The tests assume this recurrence and the weak
floor at every future time. A strict violation excludes STAY.

**Plane.** For |E+1/2| = O(1/P), necessarily

    2P(E+1/2) + λ(1−|A₀|²)
      ≥ |w A₀| + |z₀ − w A₀| − O(P^(−1/2)).                      (1)

For example, fix η > 0 and w ≠ 0. If 2P(E+1/2) ≤ |w|−η
in this range then R is bounded by a constant times P
**for the whole future** under the two assumptions.
Indeed apply (1) afresh at any sequence of points with
R/P → ∞. There |A| ≥ 1−o(1), and P changes by a relative
O(P^(−1/2)) as shown below. The left side is at most
|w|−η+o(1) and the right at least |w|−o(1).
The bound on |A| needed for reapplication follows below too.

**Space.** Suppose w ≠ 0, |A₀| ≥ e₀ > 0 and

    |(k₀·n)² − 2/3| ≤ C/√P.                                       (2)

Then for some c₁ > 0 depending only on the fixed bounds
and masses, necessarily

    E + 1/2 ≥ c₁/√P                                                (3)

for all sufficiently large P. One may use the initial outer
normal in place of n in (2) with a change of C. If in
addition |A₀| ≤ 1−e₀, (3) holds even without recurrence.
Thus in this latter case failure forces a strict breach.

## 2. Uniform control

Under the weak floor velocities in the centre frame are
bounded by energy, and the closest gap is bounded above
by (1+λ)/(−E). So |s₀| is bounded and |L| grows like √P.
At all later times the diameter is at least a constant
times √P by the angular momentum bound. Two different
closest pairs cannot tie. Thus r and s stay bounded,

    h = h₀ + O(1),      R ≥ const √P,       |h|²/K = P + O(√P).

These arguments also work with floor 1/2. If recurrent,
θ goes to infinity by bounded velocities and repeated
visits. If θ stays finite, R must tend to infinity.

The exact identities

    1/R = K(1+A·N)/|h|²,         B = K²(|A|²−1)/(2|h|²)

show that on any stretch with |A| bounded we have
R ≥ const P, |V| = O(P^(−1/2)), B = O(1/P). Hence

    a = −1/(2ε) = 1 + O(|E+1/2| + 1/P).

For a future keeping the weak floor, note 89 (3) with
D = R/(2a) in its units gives

    a(1−|b|) ≥ 1 − O(P^(−3)).                                      (4)

Indeed its speed and distance conditions hold uniformly,
and |b|² = 1−|s|²/a. In particular k exists for large P.
For the planar energy range the same reasoning first with
R ≥ const √P gives a bounded above and away from zero
(use B ≥ −K/R and r ≥ 1). Note 89 then gives
ε ≥ −1/2−O(R^(−3)), so B ≤ O(1/P) everywhere, proving
the required global bound on |A|.

There is also a version of the planar diameter conclusion
requiring **only** the weak floor. Keep the same strict
slack η and assume |A₀| ≤ 1−e₀ for fixed e₀ > 0.
Choose a fixed v between 1−e₀ and 1 so close to one that

    λ(1−v²) + |w|(1−v) < η/2.

A first crossing of |A| = v would have enough future
angle for (1), by (5) below applied from that crossing
with e₀ replaced by 1−v. The relative change in P from
the original start is O(p), where p = 1/√P. So (1)
would imply |w|−η + λ(1−v²) ≥ |w|v − O(p), impossible.
Hence |A| < v and R ≤ (P+O(√P))/(1−v) forever.
This excludes both escape and arbitrarily large returns
under the floor assumption.

The force errors follow by Taylor expansion with bounded
r. With l = q·N,

    V′ + K N/R² = O(R^(−4)),
    T = u′ + q/r³
      = γ (3l N−q)/R³
        + γδ [(15l²−3r²)N/2−3l q]/R⁴ + O(R^(−5)).

For example the outer acceleration is −K times the weighted
mean of X/|X|³ at Y+βq and Y−αq with weights α,β.
The inner perturbation is γ times the value at Y−αq
minus γ times the value at Y+βq. Taylor remainders are uniform since r/R goes to zero.

Call 2π in θ a circuit. On any part of one circuit,

    ∫ R^(−j) dt = O(P^(3/2−j))   for j ≥ 2,
    Δh = O(P^(−3/2)),    ΔA = O(P^(−2)),     ΔB = O(P^(−3)).       (5)

Use dt = R² dθ/|h|. For A the force error multiplies
O(|h|+R|V|). These estimates hold while |A| ≤ M+1.
By continuity they give control up to τ = t₀ √P for a
small fixed t₀ > 0, since that takes O(t₀ P²) circuits.
For |A₀| ≤ 1−e₀ take t₀ small enough to keep |A| ≤ 1−e₀/2.
Then R ≤ const P and θ must reach the target even without
recurrence, provided the floor holds. This also proves
continuation to the target with floor 1/2 if no earlier
crossing of that floor occurs.

## 3. One circuit

Here and below put p = 1/√P. Work where |a−1| and |b|
are O(p), including the continued example orbits below.
Write D for a forward difference over one circuit divided
by its τ length

    Δ = 2π · 3γ/(4√K P^(3/2)).

All terms on the right are sampled at the start. Put
c = k·n, F = (1−5c²)/4. The difference formulas are

    Dk = c k × n + O(p),           Dc = O(p²),          DA = O(p),
    Dz = 2 k × z + c z × n − 5(z·n) k × n
         + w k × [F A + (5/2)(k·A)(k−cn)] + O(p(1+|z|)).           (6)

The extra order in Dc is important. Here are the details.

First average the rates over the unperturbed inner ellipse.
For a smooth coefficient G(q,u,N) of R^(−j), j = 3 or 4,
write Φ for Kepler flow and T₀ for its period. The function

    (1/T₀) ∫₀^T₀ (t−T₀/2) G(Φ_t(q,u),N) dt

has Kepler derivative G minus its time mean. It and its
first derivatives are bounded uniformly near circular
motion. The ellipses lie in a compact set away from collision
and the period is smooth there. Integrate the derivative
along the true orbit with weight R^(−j). The endpoints
cost O(P^(−j)). So do the integrated derivatives of the
weight and of N by (5), |R′| ≤ |V| and |N′| = θ′.
The extra derivative from T costs O(P^(3/2−j−3)).
Thus the substitution costs O(P^(−j)) on **any part** of
one circuit, including in the rates of k and b.

For the quadrupole use note 91 section 2 with inner
parameter one and l₁ = s/√a. Before the R^(−3) factor,

    mean b′ = (γ a^(3/2)/4)
        [−6(l₁·N)b × N + l₁ × (−12 b + 30(b·N)N)],
    mean k′ = (γ a^(3/2)/4)
        [−6(k·N) k × N + O(|b|²)].

The second line projects the rate of l₁ to the unit sphere.
For k the octupole contributes O(1/P) to Dk. For b its
coefficient must be kept. At a = 1, b = 0 take k vertical,
N = (X,0,Z), q = (C,S,0), u = (−S,C,0) with C,S cosine
and sine. Use b′ = T × s + u × (q × T). Dropping γδ, the
octupole y component is

    −X (15 X² C²−3)(1+S²)/2 + 3 X C².

The other two components have zero mean by parity
(the last is identically zero). With means 1/2 for C²,S²
and 1/8 for C²S² the vector coefficient becomes

    (15γδ/16) [5(k·N)²−1] k × N.

For example in the plane with A along the first axis,
the second component of the weighted vector k × U
for positive normal is (1+cos θ)² cos θ at |A| = 1.
A primitive is θ+2 sin θ+sin θ cos θ−sin³ θ/3, also
checked in the scalar file.

Smoothness gives error O(p) in the octupole coefficient off the
unit circle. The result also holds for X = 0.

Over one circuit a,k,b change by O(P^(−3/2)) or less
even with absolute values on their raw rates. Hence
freezing them costs O(P^(−3)) in the integrated rates.
For z the factor P on this error and division by Δ
give O(p). For k the error after division is O(p³).
Within the circuit z changes by O(p) by the same crude
bound, enough for interpolation below.

Let m be the initial h/|h| of this circuit, Q the initial
|h|²/K, and U the unit vector rotating from the initial
N about m through the angle traversed. Since dN/dθ is
(h/|h|) × N, (5) gives N = U + O(P^(−2)). To integrate
the means substitute

    1/R = [1+A·U+O(P^(−2))]/Q,       |h| = √(KQ)(1+O(P^(−2))).

The first error is additive inside the numerator even at a
very distant turn. Denote a circular average by brackets.
With Π the projection perpendicular to m,

    ⟨(1+A·U) UUᵀ⟩ = Π/2,
    ⟨(1+A·U)² [5(k·U)²−1] U⟩
       = [(5/4)|Πk|²−1] A + (5/2)(k·A) Πk.

Indeed A is perpendicular to m. Odd moments vanish, and the
fourth moments in the plane are 3/8 and 1/8. Using dt from
(5), the weights for the two means are respectively
1+A·U and (1+A·U)² up to their scalar factors and errors.
The R^(−5) remainder costs O(P^(−1)) in Dz or less.

This gives (6) after replacing m by n, Q/P by one,
a by one and l₁ by k, with errors O(p) in the coefficients.
For Dc retain the leading k rate before replacement,

    a^(3/2) (P/Q)^(3/2) (k·m) k × m + O(p²).

The main term is exactly perpendicular to n since L is
a combination of k and m. This proves the stronger bound.

## 4. The planar circle

In the plane k = σ n, σ = ±1. Write Jv = n × v. By (4)
z stays bounded for the energy range in (1). Equation (6)
reduces on every fixed τ interval to

    Dz = σ J(z−w A₀) + O(p).

Here (5) gives A = A₀ + O(p). Thus uniformly on the interval

    z = w A₀ + exp(σ J τ)(z₀−w A₀) + O(p).                         (7)

Indeed the exact rotation step differs from its linear
term plus identity by O(Δ²). Summing in the rotating frame
costs O(p+Δ), and the within-circuit error is O(p).
The maximum norm of the leading vector on [0,2π] is
|w A₀|+|z₀−w A₀|. By (5),

    P(a−1) = 2P(E+1/2) + λ(1−|A₀|²) + O(p).

Applying (4) at the maximum gives (1).

## 5. The spatial resonance

To prove (3), suppose it fails along a sequence with
(E+1/2)/p bounded above by a quantity tending to zero.
By (4), E+1/2 ≥ −O(1/P) and hence |a−1|, |b| = o(p)
throughout the interval from section 2. Thus |z| = o(1/p).
Take t₀ small enough that |A| ≥ e₀/2 there. By (2) and
(6), c = c_* + O(p) at circuit endpoints, where c_* is
the signed root of c_*² = 2/3 nearest the initial c.

Use the orthonormal pairs

    i = (n−ck)/√(1−c²),      j = k × i,      f = (k−cn)/√(1−c²),
    z = x i + y j,           a₁ = A·f,       b₁ = A·j.

We have n × f = −j, and A·n = O(p). To leading order the
frame rotates about n at speed −c by (6). More precisely
each basis vector v satisfies Dv = −c n × v + O(p) by
Taylor expansion of the smooth formulas. Consequently

    Da₁ = c_* b₁ + O(p),       Db₁ = −c_* a₁ + O(p),
    Dx = −2y − w F_* b₁ + O(p(1+|z|)),
    Dy = (5c_*²−3)x − w c_* H_* a₁ + O(p(1+|z|)),                 (8)
    F_* = (1−5c_*²)/4,         H_* = (11−15c_*²)/4.

In fact frame rotation cancels c z × n. The projection
of the forcing bracket on i is −c H a₁ + O(p), with
H = F+(5/2)(1−c²), and on j it is F b₁. Products of
increments cost O(Δ(1+|z|)) in the rates.

Now form

    I = 2 y a₁ + c_* x b₁ − w (2H_*−F_*) a₁ b₁/2.

Substitution in (8) gives

    DI = w c_* (a₁²+b₁²)/24 + O(p(1+|z|)).                        (9)

The homogeneous term cancels because 9c_*²−6 = 0.
The remaining factor is −(2H_*+F_*)/2 = 1/24.
The error is o(1) and the main term has fixed sign and
magnitude bounded below. Summing to the last circuit before
τ = t₀/p gives a change bounded below in magnitude by a
positive multiple of 1/p. Yet I = o(1/p) everywhere.
This contradiction proves (3).

## 6. Exact starts and times to first breach

Take G = 1, masses d times (3/4,1/4,1/3) and positive
rational d. The velocity unit is one. Use the dimensionless
positions below multiplied by d and put the pair centre
at rest at the origin. For a positive integer N₀ set

    P = 4N₀²/3,      e = 1/2,      Y = (P,0),     V = (−e,1)/N₀.

Then A₀ = (0,e), w = 5/8. In space append a zero third
coordinate to Y,V. All these starts have E → −1/2.
Use first breach time in the sense of infimum over r < 1.

### Two orientations in the plane

Set C₀ = we = 5/16, D₀ = 2C₀, g = 1+D₀/(2P) and

    q = (g²,0),       u = (∓C₀/(Pg), 1/g).

Only a radial velocity changes sign. Thus L and E agree
exactly, while z₀ = (0,±C₀). In both cases

    P(a₀−1) = D₀ + O(1/P).

For the upper sign there is strict clearance on every
fixed τ interval for sufficiently large N₀. For the lower
sign the first breach has

    τ_hit → arccos(1/4).

Indeed (7) gives constant leading norm C₀ for the upper
sign and C₀√(5−4 cos τ) for the lower. The latter crosses
D₀ transversely at the indicated angle.

For detail on using the estimates before knowing survival,
continue with floor 1/2 and stop also at |b| = p. By (5)
and the initial bound on A, throughout any fixed τ interval
up to stopping, P(a−1) = D₀ + O(p). The proof of (7)
still works. First (6) gives |Dz| ≤ const (1+|z|),
so |z| is bounded by iterating 1+const Δ as a growth
factor. Hence |b| stays below p, also inside circuits.
Since r ≥ a(1−|b|) on the instantaneous ellipse, the
floor 1/2 cannot be met either. This proves continuation.
Where the limiting norm lies strictly below D₀ with a
fixed margin, the same inequality gives r > 1. Where
it exceeds D₀ with a fixed margin, note 89 (3) gives a
strict breach within bounded physical time, an extra
O(P^(−3)) in τ. This proves the limits. In particular
equality of the two conserved quantities cannot decide
survival even over these long finite intervals.

### Circular start in space

Use the integer part function and put

    t = (⌊√(3N₀²)⌋−⌊√(2N₀²)⌋)/N₀,
    C = (1−t²)/(1+t²),      S = 2t/(1+t²),
    g = 1 + 1/(N₀⌊√N₀⌋),    q = (g²,0,0),     u = (0,C,S)/g.

Then b₀ = 0, and C = √(2/3) + O(p). The first breach has

    τ_hit / T → 24/(|w|e),         T = P(g²−1).

In particular the number of circuits to the first breach
is of order P^(7/4), since T is of order P^(1/4).

To see this, use any fixed multiple of T as horizon with
the same stopping conditions as above. On this interval
A changes by O(pT), so P(a−1) = T + O(pT) by (5) and
energy conservation. The hypothesis on c for (8) holds
since Dc = O(p²). Take the imaginary unit ι and write

    U = x + 2ι y/c_*,      Z = a₁ − ι b₁.

Then (8) gives

    DZ = ι c_* Z + O(p),
    DU = ι c_* U + ι w Z/24 − ι w (H_*−F_*/2) conjugate(Z)
         + O(p(1+|U|)).

The homogeneous Euler multiplier has norm 1+O(Δ²).
Iteration bounds |U| by O(T) since (p+Δ)T tends to zero
and the forcing stays bounded. Thus |b| = O(T/P) = o(p),
and again neither stop occurs. Multiplication by
exp(−ι c_* τ) gives

    Z = exp(ι c_* τ) Z₀ + O(pT),
    U = exp(ι c_* τ) ι w Z₀ τ/24 + O(1).

Indeed the accumulated rate errors are O((p+Δ)T²) = O(1).
The conjugate term contributes a bounded geometric sum
after multiplication by Δ, since |1−exp(−2ι c_* Δ)| is
bounded below by a positive constant times Δ.
The estimates extend inside circuits by the bounds in
section 3 and bounded variation of the frame there.

Now |Z₀| → e and |z| ≤ |U|. In every interval of length
2π/|c_*| the leading term of U is real somewhere, so |x|
attains the leading envelope there up to bounded error.
The same comparison with a(1−|b|) and note 89 as in the
planar example proves the limit. Neither example assumes
an averaging theorem valid all the way to infinite time.
