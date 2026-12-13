# 98. Escape or a hit after many very long returns

Two exact launches have the same masses, three initial
distances, negative energy and angular momentum vector.
Both start with a circular binary and exactly zero
outer two-body energy. For one launch the third body
escapes permanently with speed to spare and the pair
stays safe. For the other the pair hits after order
P^(3/2) log P outer revolutions. The outer distance
reaches order P³ on each full return. The physical
time to the hit is of order P⁶ log P.

The claims hold for all sufficiently large members of
the two families. The proof gives no numerical cutoff.
They distinguish two ways to fail STAY and leave open
the general decision.

I read parts of [note 18](18-b-kepler-mean.md),
[note 21](21-b-circuit.md), [note 77](77-b-launch-series.md),
[note 78](78-b-variable-order.md) and the derivations in
[95](95-b-forced-pair.md) and [97](97-b-angular-growth.md).
No outside paper is used. The averaging, angle and time
estimates, extension of note 97 and joins to the
[initial data checks](../../tests/test_b_angular_growth.py)
are by hand.

## 1. Starts

Use the examples of note 97 with the same q₀,u₀ and
masses. In particular the pair has masses 3/4,1/4 or
1/2,1/2. The third mass is 1/3. Use fixed coordinate
unit vectors i,j,k along the first, second and third
axes in this section. With G = 1, the inner start is

    q₀ = k,       u₀ = −j,       s₀ = i.

Let m be a positive integer, P = (4/3)m² and take

    Y₀ = (P/2) D,      V₀ = (2/m) k × D.

Use a fixed floor 0 < d < 1. The outcomes are

* D = i gives escape.
* D = j gives a strict breach.

The data can be taken in the centre frame. The relative
velocity of each pair of bodies need not have the same
length between the two starts. But the kinetic energy is
the same by the Jacobi sum. The distances agree since
q₀ is perpendicular to D. The outer spin is (4m/3)k
and the eccentricity vector is D. Both total energies
are equal and tend to −1/2 in note 97 units.

## 2. Controlling the outer energy over many circuits

Use note 95 notation, with inner length unit as in note
97. In particular B is again the outer specific energy,
Ψ the exact tidal potential and brackets denote inner
Kepler time average at fixed outer data. Set

    J = ρ B − ⟨Ψ⟩,       p = 1/√P,       w = P/R,       v = V/p.

Up to angular time τ ≤ C log P for any fixed C, on the
compact inner domain of note 97 section 2, we claim

    J = J₀ + O(p⁹ log P),         J₀ = −2γ(1−3(s₀·D)²)p⁶ + O(p⁸).   (1)

All estimates hold also on incomplete arcs if that much
angle is never reached. Start with temporary bounds
1/2 ≤ a ≤ 2, |A| ≤ 2, |b| ≤ e₁ < 1, where A and b are
outer and inner eccentricity vectors. As in note 95,
R ≥ const P, |V| ≤ const p and the change of A is
O(p⁴) per circuit or part thereof. Hence A = D+O(p log P)
and energy gives a = 1+O(p²). This improves the first
two bounds. No upper bound on R has been used.

Here is a proof of (1) that does not accumulate a first
order energy error on each circuit. On bounded w,N,v
the exact tide is p⁶ w³ times a smooth bounded function,
including at w = 0. This follows by Taylor expansion in
q/R with the constant and linear terms removed. All
estimates of smooth factors in this section hold with
any fixed finite number of derivatives. The initial
value in (1) follows by averaging the quadrupole on
the circle, whose position second moment is
(Id−s₀s₀ᵀ)/2. Notice the opposite signs at the two starts.

Write L for physical time differentiation. Split it as

    L = L₀ + L₁ + L₂

with L₀ the inner Kepler field, L₁ the outer Kepler
field and L₂ the two tidal corrections. In w,N,v the
outer Kepler rates are

    −p³ w² N·v,      p³ w (v−N(N·v)),      −K p³ w² N.

The inner correction in L₂ is O(p⁶ w³), the outer one
O(p⁷ w⁴) in the v rate. In particular applying L₁ to a
smooth factor times w³ gains p³ and keeps the w³ factor.

Let { , } be the inner canonical bracket. The energy
identity gives

    L J = L₁(Ψ−⟨Ψ⟩) + {⟨Ψ⟩, Ψ} = F.                              (2)

Indeed the outer perturbing acceleration is ∂_Y Ψ/ρ
and the inner perturbing Hamiltonian is −Ψ. The first
term of (2) has mean zero because L₁ acts only on outer
variables. So does the bracket. The Hamiltonian flow
of ⟨Ψ⟩ commutes with the Kepler flow and preserves
its period, since ⟨Ψ⟩ commutes with Kepler energy.
Thus its bracket with Ψ averages to the bracket with
⟨Ψ⟩ itself. We have F = O(p⁹ w³).

Use the zero-mean Kepler primitive operator I of note
97 section 3. The first correction J−IF has derivative

    −L₁ IF − L₂ IF.

Here L₁ IF is again of zero mean and O(p¹² w³). So
J−IF+I(L₁ IF) has derivative O(p¹⁵ w³). The two
corrections together are O(p⁹ w³). Over any circuit or
part of one, ∫ w³ dt = O(p⁻³) by the angular clock.
There are O(p⁻³ log P) circuits under consideration.
Integration proves (1). In particular the error is
o(p⁶) even when individual return times are very long.

## 3. The escaping orientation

When D = i, (1) gives J ≥ 3γ p⁶. Up to a fixed amount
of angle θ the binary stays close to the unit circle,
by integrating its raw perturbation as in note 95.
There must be an outward crossing of R = P before
θ reaches 2π/3. Indeed N follows rotation of D about
the initial outer normal with error O(p⁴) on this
interval, A = D+O(p⁴) and

    P/R = (1+A·N) KP/|h|².

If the crossing had not occurred the angular speed
would stay bounded below for fixed P, and at that
angle the right side would tend to 1/2.

For R ≥ P the radial identity yields

    R′² = 2(J+⟨Ψ⟩)/ρ + 2K/R − |h|²/R²
         ≥ const p⁶ + K/(2R),

since ⟨Ψ⟩ = O(R⁻³) and |h|² = KP(1+O(p)).
Thus the motion continues outward. The remaining angle
is bounded by integrating

    const √P ∫_P^∞ R^(−3/2) dR.

Apply the estimates initially up to a fixed angle
larger than this bound plus 2π. Neither an angular exit
nor a stop at e₁ is possible, because the crude changes
of b and a are O(p³) for this many radians. Hence all
gaps stay strictly above d and the third body escapes
with positive limiting speed. The velocity limit exists
by integrability of the acceleration on the final leg.

## 4. The returning orientation

For D = j, (1) gives J ≤ −γ p⁶. The distance stays
below a fixed multiple of P³ up to the stops in section 2.
Indeed ⟨Ψ⟩ = O(R⁻³), whereas B ≥ −K/R. Hence for
each P the angular clock keeps advancing up to the
requested time or the stop at eccentricity e₁.

The growth proof of note 97 applies with A₀ = D.
Here are the checks needed at |A₀| = 1.

* The estimates for changes of A, b, l on a circuit
  use the weighted integrals in note 95 and remain
  uniform. The proof of note 97 (4) requires
  only bounded |A| and a lower bound on R/P. In the
  angle average 1+A·N is allowed to vanish.
* In the equal mass argument use w,N,v as in section 2.
  Every residual LB−T B in note 97 section 3, with
  B there the corrected inner vector, has a factor w³.
  Initially this follows from the force. The primitive
  and the factorization of the mean in the inner
  eccentricity preserve it because w is an outer
  parameter. The rates in section 2 preserve it when
  differentiating and give the same gains in p as before.
  Integrating these terms uses ∫ w³ dt = O(p⁻³)
  in place of a bound on elapsed time. Thus the
  corrected vector estimates (5) of note 97, including
  the within-circuit estimate, still hold.
* The actual time from a strict osculating breach with
  fixed margin to a true breach is bounded as before
  by note 89. The larger R can only help that test.

For the unequal pair use (1) of note 97 with c = 0
and b₁ = −1. For the equal pair take the first axis
in the inner plane along j and its positive quarter
turn along k. In this frame q₀ is the second axis.
The circular quadrupole rate has components
−sin t−3 sin t cos² t and −2 cos t−3 cos t sin² t,
where q has components (cos t,sin t). Their primitives
of mean zero are cos t+cos³ t and −2 sin t−sin³ t.
At t = π/2 the primitive is −3q₀. Hence the S and
integer index j₀ of the growth law are

    unequal pair    S = 5/(32√6),     j₀ = 1,
    equal pair      S = 24γ = 8,      j₀ = 3.

Both are nonzero. In particular the first breach satisfies

    √6 τ_hit = j₀ log P + log(4√6/(√15 |S|))
                         − arcosh(1/(1−d)) + o(1).                 (3)

Choose e₁ between 1−d and one and C above j₀/√6.
The angular horizon in section 2 then suffices.

## 5. Duration of one circuit

Put B_* = 2γ/ρ. The duration of every complete circuit
from θ = 2πl to θ = 2π(l+1) before the stop is

    [2π K/(2 B_*)^(3/2) + o(1)] P^(9/2),                           (4)

uniformly in the circuit index l. We give the comparison
because near a distant turn the additive angular errors
in a generic orbit comparison can exceed the inverse
distance.

Let m₀ denote the initial outer spin direction on each
circuit. At any point of it write

    Q = |h|²/K = P(1+O(p)),        w = (P/Q)(1+A·N).

By (1),

    B = p⁶ [−B_* + O(p² + w³)],    |A|² = 1 + 2 B Q/K.

Use rotation of the initial N about m₀ as comparison
on this circuit. Both the error of the rotating vector
and the change of the unit A direction are O(p⁴) by
note 95 (5). The start of each circuit is within
O(p log P) of D in direction N. Indeed over a full
revolution the comparison rotation returns exactly
and the errors sum to O(p log P). The same bound holds
for A−D. Thus the angle where the comparison rotation
reaches the negative initial unit A direction lies
near the middle of the circuit. Let φ measure angular
displacement from this point. The squared norm of the
sum of N and the current unit A direction differs from
2(1−cos φ) by O(p⁴ |φ|+p⁸).

In particular for φ = p² z with z bounded the identity
for w first gives w = O(p⁴), then

    w/p⁴ = B_*/K + z²/2 + o(1).

On the whole circuit w ≥ const (p⁴+φ²). In fact w
is bounded below by a multiple of p⁴ by the radius
bound in section 4. For |φ| ≥ C₁ p² with C₁ large
the direction estimate gives the φ² bound, since
||A|−1| = O(p⁴) and the range of φ stays in [−4,4].

Finally dt = P² dφ/(|h| w²). Change variables to z
and divide by P^(9/2). On bounded z the limiting
density is

    1/[√K (B_*/K+z²/2)²].

The global bound is a constant times (1+z²)⁻², so its
tails are uniformly small. Integration over the real
line gives (4), for example by tangent substitution.
The same upper bound holds for the last partial circuit.
The radius at φ = 0 is asymptotic to K P³/B_*.

Multiplying (4) by the number of circuits given by (3)
and the definition of τ gives the physical first breach
time in these units,

    t_hit ∼ [4 K^(3/2) j₀/(3γ √6 (2 B_*)^(3/2))] P⁶ log P.

All asymptotic statements refer to fixed masses and d.
The tests check the initial equalities only.
