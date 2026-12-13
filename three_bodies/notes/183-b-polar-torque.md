# 183. The torque when two rotation rates nearly agree

This is H2 of the [proof tree](../../LEAF_B.md).
It concerns a compact band of **negative** outer energies.
The new calculation is the sign of a slow instability.
It is useful only with the confinement and separation
arguments in [note 184](184-b-polar-band.md). In particular
an expanding direction alone gives no all-time decision.

I read the averaging calculation of [note 52](52-b-averaging.md),
the rates in [95](95-b-forced-pair.md), [99](99-b-polar-survival.md),
[100](100-b-polar-alignment.md), [101](101-b-cubic-clearance.md),
[104](104-b-inclination-barrier.md) and the moments in
[105](105-b-trip-impulse.md). No new outside source is used.
[Python](../b_polar_averages.py) computes three polynomial
averages exactly and [chemlean](../b_polar_torque.chem.py)
checks the other two and two primitives. The dynamics,
differentiation bounds and interpretation of the averages
are hand arguments for review.

## 1. H21. One fast angle

Use the units of note 95, with floor one, inner gravitational
parameter one and fixed positive mass ratios. Write α,β
for the two inner mass fractions, δ = α−β, ν = αβ, γ
for the third mass in units of the pair mass, K = 1+γ,
ρ = γ/(Kν), w = 5δ/4. Use q,u,Y,V,r,R,N,s,h,b,A,B,Ψ
as there. In particular b and A are the inner and outer
eccentricity vectors and N = Y/R. Write

    L = s+ρ h,    E = −1/(2I²)+ρ B−Ψ,     I = √a,
    p = ρ√K/|L|,      a₀ = 3γ/(4√K),       σ = ν√K/(2γ).

Here a is inner semimajor axis. The choice of p uses the
conserved total spin. Take p small, E = −1/2 + O(p²),
inner ellipse near circular and

    0 < b₀ ≤ −B/p² ≤ b₁ < K/2,       0 < |A| < 1.

Constants in error estimates may depend on the compact
band. Write H = |h| and Q = H²/K. Then H = √K/p + O(1)
and I = 1+O(p²). In outer coordinates p²Y,V/p the
bracket has factor p/ρ. Both ellipses stay in fixed
compact regular domains for the unperturbed flow. The
inner action angle increment is the Kepler circle action
of note 52 and includes the circular orbit itself.

For any fixed order n we can make a rotation equivariant
canonical change, O(p⁶) in the inner variables and O(p⁷)
in the scaled outer variables, after which

    E = −1/(2I²)+ρ B−⟨Ψ⟩ + p¹² D + O(p^n).                        (1)

Here D is independent of the inner mean longitude, and
the same error estimates hold with any preassigned finite
number of derivatives on a smaller domain. Indeed use the
periodic primitive of note 52 to remove the oscillatory
part of each power starting at six. A bracket with ρB
adds three powers and has zero inner mean when applied
to a zero-mean generator. Brackets between two corrections
begin at twelve. Use finitely many time-one maps on
successively smaller domains. This proves the expansion
by Taylor's formula and keeps L exactly since every
generator is invariant under simultaneous rotation.
All coordinates henceforth refer to (1).

First omit the remainder. Then I is exactly fixed. We
compute the map of the slow entries over one revolution,
holding E,L fixed. In the stated band a revolution takes
O(p⁻³) time. The p¹² term costs O(p⁹) in spin over this
time and O(p¹⁰) in scaled outer position and velocity.
These errors are smaller than the terms retained below.
One can use any fixed number of derivatives of the map
in the scaled entries. Indeed in time p³ times physical
time the slow equations have smooth bounded coefficients
in regular Kepler coordinates after dropping the cyclic
angle. Their limit is the outer Kepler equation. The
return section below is transverse. Smooth dependence
through one revolution, followed by Taylor expansion in
p, gives the differentiated estimates. The calculation
does not iterate an error bound on the fast angle.

## 2. H22. The moving frame

Define

    k = s/|s|,    m = h/H,    c = k·m,    l = √(1−c²),
    f = (k−cm)/l,      g = m × f,         i = (m−ck)/l,
    A = X f+Y₁ g,      N = x f+y g,       x = cos θ, y = sin θ,
    C = (|L|²−1−ρ² H²)/(2ρ H),           v = (C−σp)/p²,
    b = p² (u₁ i+u₂ g),                 φ = arg(X+i_complex Y₁).

Use bounded u₁,u₂,v and take the section θ = 0 modulo 2π.
In particular c = σp + p² v + O(p³) by |s| = I√(1−|b|²),
and p² Q = 1+O(p²) by the equation for C. Let χ be given
by dχ/dt = H/R² and measure secular time by τ = a₀ p³ χ.
Use D₀ for the increment between consecutive sections
divided by Δ = 2π a₀ p³. Then the proposed equations are

    D₀ u₁ = 2u₂ + w Y₁/4 + O(p),
    D₀ u₂ = 3u₁ + O(p),
    D₀ φ  = p² v + O(p³),
    D₀ C  = p⁴ [T(u₁,u₂,X,Y₁) + O(p)].                            (2)

The first two follow from the inner averaged rates in
note 101 (6), retaining |b| = O(p²) here. Over a circuit
the averaged b varies by O(p⁵). Freezing it therefore
costs O(p³) in the scaled rates. The changes of k,a in
the linear quadrupole multiply b, and in the octupole
they multiply p². The frame rotates by O(p) per unit τ.
At c = 0 we have k × i = −g and k × g = i. This fixes
the signs in the first two rows.

For the third row use Ω = g·df/dχ. Up to errors from
the final two terms of (1), dθ/dχ = 1−Ω. Write
W = 1+X x+Y₁ y, so R = Q/W. The leading spin rate is

    ds/dχ = −2 a₀ p³ W (k·N) k × N + O(p⁵).

This is the circular quadrupole with relative scale
error O(p²). Its component along g has the extra factor
c. Also dm/dχ = O(p⁵) since the component perpendicular
to m of the leading spin rate has that factor. Consequently

    Ω = −2 a₀ p³ c W x² + O(p⁶)
      = ν p⁴ O₀ + O(p⁵),         O₀ = −3 W x²/4.

For the first equality use g·df = (g·dk−c g·dm)/l,
the circular quadrupole with exact factors a², |s| and Q,
and that the noncircular torque error is O(p⁷) here.
Within a circuit c changes by O(p³). The average of W x²
is 1/2. Thus the frame rotates at rate −c + O(p³)
in secular units. The outer pericentre rotates at
−σp + O(p³). To see the precision, in note 100 section 5
the in-plane part of the quadrupole field depends on
the projection l f of k quadratically, with error O(c²)
from replacing l by one. The remaining scale errors are
O(p²) relative. The mean in note 104 section 4 works for
any X,Y₁ by expanding W, with result proportional to
m × A. Equivalently use the two zero averages below
with the frame rate kept to one extra order as above.
Subtracting gives the third row of (2).

## 3. H23. Drift of the scalar C

At the precision of (2), dH/dt = ∂θ⟨Ψ⟩/ρ. This is the
component of the torque about m, so ∂θ rotates N alone
holding R and the inner ellipse fixed. Also

    dC = −(ρ+C/H)dH.

Divide by the angular speed and use θ as variable. The
circular quadrupole contribution to D₀ C is the circle
mean of

    −2 x y W (1+C/(ρH)) a² l² (p²Q)^(−3/2) /(1−Ω).               (3)

The frozen mean of x y W is zero. We must account for
changes **within** a circuit to relative order p⁴.
The scale factors involving H,C,l have constant terms
and corrections proportional to

    p⁴ ∫₀^θ W x y dθ

through this order, by the leading spin rate and
dH = −m·ds/ρ. Indeed dC/dθ = −2a₀ p³ Wxy + O(p⁵),
d log H/dθ = 3ν p⁴ Wxy/2 + O(p⁶) and dl² = −2c dc.
Here changes in |s| due to b are O(p⁷). Products of the
displayed primitive with its derivative have zero mean.
The factor a is fixed. This leaves Ω and the changes
of X,Y₁ in W.

At the needed order set

    T₁ = (15x²−9)x,             T₂ = (15x²−3)y,
    F = (W² T₂ + 6Wxy(X+x))/4 + O₀ Y₁,
    G = (−W² T₁ + 6Wxy(Y₁+y))/4 − O₀ X.

Then d(X,Y₁)/dθ = ν p⁴(F,G) + O(p⁵). Indeed the outer
acceleration correction is Kν/(4R⁴) times the vector
with planar components T₁,T₂ at c = 0. Insert this into
the eccentricity rate in note 100 using the velocity
components K(−Y₁−y,X+x)/H. The cross product xT₂−yT₁
equals 6xy. The final terms are due to the moving frame.
The means of F,G vanish. Integrating the corrections
to W in (3) by parts using primitives −x³/3,y³/3 gives

    −2ν mean(xy W O₀ + x³ F/3 − y³ G/3) = 5ν X Y₁/16.           (4)

The Python calculation uses X,Y for X,Y₁. It uses exact
circle moments, zero for an odd exponent and otherwise

    mean(x^(2a) y^(2b)) = binom(2a,a) binom(2b,b)
                           / (4^(a+b) binom(a+b,a)).

This follows by integrating by parts and using x²+y² = 1.

## 4. H24. The slower instability

The leading fast equations in (2) have zero at
u₁ = 0, u₂ = z = −w Y₁/8. Only on that graph do we need
the value of T. The rest of T is smooth. In addition to
(4) there are three terms of relative order p⁴. After
removing p⁴ from the secular rates they are

    mean[−W ∂θ(3 x² z² + 15 z² y²)/3]                  = 0,
    mean[−w W² ∂θ((5x²−1)zy)]                         = w² X Y₁/32,
    mean[−(1−3ν) W³ ∂θ P₄(x)/2]                      = 15(1−3ν) X Y₁/32.

Here P₄(x) = (35x⁴−30x²+3)/8. For the first line use
the quadratic correction to the circular second moment
in note 105, discarding angle-independent terms. The
third moment there gives the linear potential
3γ w (5x²−1)(b·N)/(4R⁴). For the fourth moment the
mass factor after removing γ is α³+β³ = 1−3ν and
the circular Legendre average is 3 P₄(x)/8 by the
second and fourth circle moments. Higher multipoles
cost at least p⁶ in the secular rate. The changes of
the frozen entries in these three terms are o(1) with
error O(p) or smaller. The same expansions with general
bounded u₁,u₂ give a smooth coefficient before restriction.

Consequently the slower two rows on the fast equilibrium
graph, divided by p² in the variables φ,v, tend to

    φ′ = v,           v′ = Λ X Y₁,
    Λ = (15−35ν+w²)/32 > 0.                                       (5)

Positivity uses ν ≤ 1/4. At either alignment φ = 0 or π
the derivative of X Y₁ in φ is |A|². The two fast
eigenvalues in secular time tend to ±√6. The two slow
ones, divided by p², tend to ±√Λ |A|. For the latter
eliminate the fast variables using their invertible
two by two derivative. This gives precisely the derivative
of the restricted field (5), including the derivative
of z. This sign calculation motivates the barrier in
note 184. It does not itself show that any orbit stays
near the equilibrium graph.
