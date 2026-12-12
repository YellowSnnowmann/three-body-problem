# 100. A necessary spin projection at arbitrarily distant returns

There is an exceptional orientation in the circular
forcing calculation. The inner normal lies in the outer
plane and points along its apsidal line. The leading
forcing then vanishes. However the outer apsides turn
on a longer time scale. To keep the floor the inner
normal has to follow them. This fixes a **nonzero**
limiting dot product of the specific spins, even though
their unit vectors become perpendicular.

I read [notes 95](95-b-forced-pair.md),
[97](97-b-angular-growth.md), [98](98-b-parabolic-growth.md)
and [99](99-b-polar-survival.md). No outside sources are
used. The extension of the energy estimate, averages,
projection, limiting argument and example are by hand.
No program checks these joins.

## 1. Statement

Use the units and variables of note 95. The floor is
one and the masses have fixed ratios with δ ≠ 0. Test
at any point with pair 12 closest, h the outer specific
spin and s the inner specific spin. Suppose along a
sequence

    P = |h₀|²/K → ∞,       E + 1/2 = o(1/P),       |A₀| → 1.        (1)

If the future is recurrent and respects the weak floor,
necessarily

    |(s₀/|s₀|) × A₀| → 0,            2ρ s₀·h₀ → 1.                 (2)

In particular this applies at very distant radial maxima
with R₀/P → ∞, where |A₀| = |P/R₀−1|. It constrains
any putative sequence of unbounded returning survivors
in this energy and spin regime. It does not by itself
exclude all such sequences. No two-sided window is needed.

In fact the proof only needs the future through an angular
interval 0 ≤ τ ≤ 1/p plus a bounded extra amount in τ,
with p = 1/√P. All estimates use fixed mass ratios.
The angles and τ are those of note 95.

## 2. Maintaining the small eccentricity

The estimates of note 95 section 2 apply throughout
a safe future. In particular the closest pair stays
fixed, |h−h₀| = O(1), |A| stays bounded, R ≥ const P
and |V| = O(p). For the last bounds use the argument
there starting from R ≥ const √P. If recurrence is
assumed all requested angles are reached.

On this longer interval the proof of note 98 (1) gives

    J = ρ B − ⟨Ψ⟩ = J₀ + O(p⁸),        J₀ = o(p²).

Indeed now we use O(p⁻⁴) circuits, each with integrated
remainder O(p¹²), and endpoint terms O(p⁹). The argument
requires only the compact inner domain and bounds on
P/R and V/p. The initial estimate follows from (1)
and the conic relation for B. Since ⟨Ψ⟩ = O(p⁶) this
gives uniformly

    B = o(p²),     |A| = 1+o(1),     a = 1+o(p²),     |b| = o(p²).

For the last inequality use note 89 as in note 95 (4).
For a finite window allow sufficient extra time for this
estimate. In particular z = P b tends to zero uniformly.

## 3. What vanishing forcing requires

Write m = h/|h|, k = s/|s|, c = k·m. At every sequence
of nodes up to τ = 1/p take a convergent subsequence
of the directions. Consider first a fixed additional
interval of τ length one. By note 95 (6), on this local
interval the limiting m and A are constant. The inner
normal satisfies

    k′ = c k × m,        c constant.

Here and below primes in limiting equations refer to
the indicated slow clock. These limits follow by Euler
comparison on a bounded interval, or summing differences
and using bounded slopes. Since z tends uniformly to
zero, its limiting equation requires **throughout** this
interval

    k × [F A + (5/2)(k·A)(k−cm)] = 0,       F = (1−5c²)/4.

If |c| = 1 the bracket is −A, impossible. If
0 < |c| < 1 the bracket must vanish as it is normal
to m. Its components along the rotating projection
of k and the perpendicular direction are the respective
components of A multiplied by (11−15c²)/4 and F.
Neither component of A is identically zero during a
nontrivial rotation and the factors cannot both vanish.
Thus c = 0 and then k × A = 0.

By compactness we have c = o(1) and k × A = o(1)
uniformly on the long interval. The alignment sign is
constant there for each large P by continuity and the
small changes within one circuit.

## 4. Resolving the small inclination

For this step use the **instantaneous** outer normal m.
The circuit difference D of note 95 gives

    Dk = a^(3/2)(P/Q)^(3/2) c k × m + O(p³),      Q = |h|²/K,
    Dc = O(p³).                                                     (3)

To verify the sharper error, the averaged quadrupole
torque on s from note 91 has the same leading direction
k × m, with the eccentric correction O(|b|²). The
octupole torque on a circle has zero mean since q
changes sign after half a period and the octupole
force is quadratic. Its contribution is therefore
O(p² |b|) by smoothness, using the circle at the current
a. The remaining force terms cost O(p⁴). The inner
averaging and freezing errors are O(p³) in the rates,
as in note 95, and the approximation of the rotating
outer direction costs O(p⁴). This proves the first
line and also Ds parallel to k × m up to O(p³).
The latter assertion follows directly by applying the
same estimates to q × T. Since Dh = −Ds/ρ we have

    Dm = −(Id−mmᵀ) Ds/(ρ|h|) + O(p² Δ),

where Δ is the circuit step in τ. Dotting the two
normal rates with the opposite normals proves the
second line of (3), including the product of increments.
Consequently c = c₀ + O(p²) over the whole interval.

We first obtain c₀ = O(p). Otherwise take a subsequence
with |c₀|/p tending to infinity. During τ length 1/|c₀|
the change of A is O(p/|c₀|) by note 95 (5). Also
m = m₀ + O(p) by angular momentum. But on that interval
(3) rotates k about m₀ through an angle tending in
magnitude to one. To see this divide (3) by |c₀| and
use the clock |c₀|τ. The errors tend uniformly to zero
and the mesh tends to zero. This contradicts alignment,
since k starts almost perpendicular to m₀.

## 5. The turning rate of the outer apsides

We claim that at the nodes

    DA = −p [ν√K/(2γ)] m × A + o(p).                              (4)

Use the acceleration error F_o = V′ + K N/R² with
physical time derivative. It enters the eccentricity
rate as

    [F_o × h + V × (Y × F_o)]/K.

In the leading term replace F_o by its circular inner
mean from the quadrupole,

    (Kν/(4R⁴)) [(15(k·N)²−3) N − 6(k·N) k].

This is the Y gradient of the circular potential
γ(1−3(k·N)²)/(4R³) divided by ρ.

For detail on accuracy, put w = P/R, v = V/p.
The displayed eccentricity rate before averaging
is p⁷ w³ times a smooth bounded function of the inner
state and w,N,v. Use h = Y × V to see the factor.
Higher multipoles cost an extra p². Taking a Kepler
primitive as in note 98 section 2 gives endpoint errors
O(p⁷) and a remaining derivative O(p¹⁰ w³) with
integral O(p⁷) on a circuit. The mean can be evaluated
on the unit circle up to a uniform o(1) in its smooth
coefficient. Thus the integrated error is o(p⁴), as
needed after division by Δ of order p³.

For a limiting circuit take m vertical, unit A on the
first axis and k = ±A. Write X,Y₁ for cosine and sine
of longitude measured from A. At leading order

    N = (X,Y₁,0),      w = 1+X,       v = √K (−Y₁,1+X,0).

These substitutions are uniform in the smooth angular
integrand. Use V = K m × (A+N)/|h|, the conic relation
and note 95 (5). In particular dividing the time rate
by θ′ still leaves a factor w, so no division by
1+X is needed at the distant end.

After removing the factor ν p⁴/4, the second component
of the angular integrand is

    (1+X)² (9−15X²) X + 6(1+X) Y₁² X.

Indeed the acceleration bracket has first component
(15 X²−9) X and its cross product with N, in the
order N first, has vertical component 6 X Y₁.
The first component of the angular rate has zero
mean by reflection and the vertical component vanishes.
The displayed mean is

    2(9/2−15·3/8) + 6/8 = −3/2.

Restoring factors and dividing the full integral by Δ
gives (4). The computation is unchanged by reversing k.

Take a subsequence with c₀/p tending to b_* and with
convergent initial directions. In the clock p τ,
equations (3) and (4) have limits

    k′ = −b_* m₀ × k,         A′ = −[ν√K/(2γ)] m₀ × A.

Again these follow by summing the differences on a
fixed interval with uniformly vanishing rate errors.
The directions must remain aligned or opposite. Their
rates therefore agree, giving b_* = ν√K/(2γ).
This holds on every such subsequence. Since |s₀| tends
to one and |h₀| = √K/p, this proves (2).

## 6. An exactly polar launch with zero leading forcing

Here is a use of the nonzero projection test. In note
95 units use G = 1, d = 1, masses 3/4,1/4,1/3 and
a positive integer m. Set

    P = (4/3) m²,         g = 1+1/m³,
    q₀ = (0,0,g²),        u₀ = (0,−1/g,0),
    Y₀ = (0,P,0),         V₀ = (−1,1,0)/m.

Take the pair centre at rest at the origin. These are
rational starts. For a different rational physical floor
multiply positions and masses by that floor. The velocities
are unchanged. The outer energy B₀ is zero, A₀ and k₀
are both on the positive first axis, and s₀·h₀ = 0.
The inner circle gives E+1/2 = O(m⁻³), so (1) holds.
The coefficient S in note 97 (1) vanishes for these
directions. That leading growth test cannot decide them.

For all sufficiently large m there is a strict breach.
Indeed on a safe future the required angular interval
must be reached. To see this, the circular mean and
k₀·N₀ = 0 give

    J₀ = −γ g⁴/(4P³) + O(P⁻⁴).

The estimate in section 2 keeps J below a negative
constant times P⁻³ up to the requested angle. As in
note 98 section 4 this bounds R above by a constant
times P³, so θ keeps advancing. The conclusion (2)
would then contradict the exact zero spin dot product.
This is an asymptotic hit result with no numerical cutoff.
