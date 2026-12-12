# 52. An exponentially accurate exterior energy

For any fixed positive masses, take a compact family of
nonradial inner ellipses, including circles. At large radius
S we can replace the finite orders in [note 19](19-b-phase.md)
by **one corrected energy with exponentially small drift**.
Its error through a whole distant trip is bounded independently
of duration. The same construction works on an ascent to infinity.

One consequence is a formula for the return phase of a trip
reaching M. To get an error tending to zero, the starting
section for the formula need only grow as a constant times
(log M)^(2/3). Another use is to average the outer motion too
when both orbits are elliptic. This controls successive trips
for an exponentially long time in [note 53](53-b-nested-time.md).

I read the relevant parts of notes 19, 20, [38](38-b-critical-time.md),
[39](39-b-reentry.md), [49](49-b-trip-clock.md) and
[50](50-b-inner-phase.md). No external paper is used.
[b_averaging](../b_averaging.py) allocates domain widths given
norm bounds. [Its chemlean companion](../b_averaging.chem.py)
checks scalar identities. The analytic continuation, Cauchy
estimates, changes of variables and orbital applications are
by hand. The constants below depend on the compact sets and
masses. No numerical threshold for a sampled start is claimed.

## 1. Two choices of coordinates

Put ε = S^(−1/2). Take G times total mass one. In the notation
of note 38 use **physical** energies and radii unless stated
otherwise. Let Hᵢ = n I be the binary energy, and let
B = |V|²/2 − 1/R. The Hamiltonian is

    H = Hᵢ + f B + U,       U = −f Ψ.

Canonical momenta are n u and f V. Scale V = ε ζ and use
either of these outer position coordinates.

1. For R ≥ S put t = S/R and e = Y/R. Allow t = 0 and a
   bounded set of ζ. In these coordinates

       {t, f ζⱼ} = −ε t² eⱼ,
       {eₖ, f ζⱼ} = ε t (δₖⱼ−eₖeⱼ),
       B = ε² (|ζ|²/2 − t).

   Components of position commute, as do those of momentum.
   These formulas define an analytic Poisson tensor up to t = 0.
   Indeed Jacobi extends by continuity. Use e on the unit sphere.
2. On compact regions of scaled outer ellipses use Y = S ξ.
   Then {ξₖ, f ζⱼ} = ε δₖⱼ and B = ε² J where
   J = |ζ|²/2 − 1/|ξ|. Work away from zero radius.

Use fixed small complex neighbourhoods. All squared norms in
analytic formulas continue by the bilinear dot product, with
square root taken from positive real values. U has analytic
size O(ε⁶) together with its Hamiltonian vector field. Indeed
the weighted potential has a factor ε² and its first-order
terms in the two offsets of size ε² cancel. In the first chart
the prefactor and both offsets have an additional t. Hence
U is divisible by t³ there. The field of f B has size O(ε³)
in either chart, even though the function has size O(ε²).

## 2. Analytic averaging estimate

Here are details of the uniformity needed when the number of
steps grows. Use the convention X_G F = {F,G}. Write

    H₀ + F + Z + D

with F and Z commuting with H₀. Initially Z = 0. Suppose
X_H₀ has positive frequency ω in radians per time, a function
of H₀, and the flow g_s of X_H₀/ω is a circle action of
period 2π. It preserves the bracket, being generated locally
by a primitive of 1/ω as a function of H₀. We require this
action and its first derivatives, 1/ω and its Hamiltonian
field, to be uniformly bounded on fixed complex neighbourhoods.
We never require a uniform bound on the function H₀.

In the first application H₀ = Hᵢ and F = f B. In the second,
in the elliptic chart, H₀ = f J/ε and F = 0. In each case
the action is the ordinary Kepler flow parametrized by mean
anomaly increment. The factor ε in the outer bracket cancels
1/ε in the second H₀. The actions thus have no dependence on
ε. Their periods in physical Kepler units are analytic
functions of the respective negative energies, and the two
actions commute. They extend holomorphically in the initial
state for real s on a full period, on a common neighbourhood
of each compact union of nonradial ellipses. For example,
on fixed small balls away from the singularity, Picard
iteration for a short time is a uniform contraction on
holomorphic maps into a larger ball, by a bound on the
field derivative. Compose a finite number of such steps
and shrink the starting neighbourhood by compactness.
The group identities extend by analyticity.

Take nested invariant open tubes with one unit of width to
spend. A loss δ in the width parameter gives a margin of
at least a fixed multiple of δ in coordinates. To see this,
start with a compact real set invariant under the actions.
Take points for which the maximum distance to this set over
the whole real circle action is below a threshold. Use both
circles together if both are present. The compact actions
have bounded derivatives and hence this maximum is locally
uniformly Lipschitz. Choose the thresholds in a fixed small
positive interval inside the common neighbourhood. This
gives the claimed margins, with room for smaller fixed tubes
after the iteration. For the direction sphere one can use
a finite set of analytic charts with margins and uniformly
bounded frame changes. Rotations can also be included by
starting with a rotation invariant compact set.

Write m(G) for the sup norm of X_G and ‖G‖ for the maximum
of this and the sup norm of G. On the current tube set

    A D = average D ∘ g_s,
    χ = (1/ω) average (s−π) D ∘ g_s,     0 ≤ s ≤ 2π.

Integration by parts gives {χ,H₀} = D−A D. There is a fixed
Mₐ ≥ 1 with ‖A D‖, ‖χ‖ ≤ Mₐ ‖D‖ **without domain loss**.
Indeed the field of D ∘ g_s is the pullback of X_D, and
the product rule uses just the assumed bounds on 1/ω.
Any commuting circle or rotation symmetry of all the data
is inherited by χ and the new Hamiltonian.

Let P_v be pullback by the flow of χ for time v, |v| ≤ 1.
There is a fixed K ≥ 1 such that on loss δ, provided
K ‖χ‖ ≤ δ,

    ‖P_v G − G‖ ≤ (K/δ) ‖χ‖ m(G).                            (1)

Here and below constants include chart comparisons. In fact
Cauchy's estimate on a fraction of the margin gives first
derivative bounds for X_G, χ and X_χ at cost C/δ. The
bracket with χ has function bound from dχ applied to X_G
and field bound from the commutator, giving the right
product of norms. For K large the displacement is smaller
than another fraction of the margin and the derivative of
the flow and its inverse have bounded norm by the linear
variation equation, since C ‖χ‖/δ is bounded. The flow
preserves the bracket by Jacobi. Integrate the pullbacks of
{G,χ} to obtain (1). This proves the estimate with **one**
inverse width. It applies at t = 0 as well.

## 3. Paying for all steps

Take initial bounds b ≥ m(F), d ≥ ‖D_initial‖, d > 0.
Set M = Mₐ in this section only and put

    μ = K M [b + (2+3M)d] ≤ 1/8,
    N = floor(1/(4μ)).

Use one loss of 1/2 and N further losses of 1/(2N).
At a step with ‖D‖ ≤ r ≤ d, take P = P₁ and replace Z by
Z+A D. The remaining perturbation is exactly

    (P−1)(F+Z) + (P−1)D − ∫₀¹ (P_v−1)(D−A D) dv.

This uses the first bracket with H₀ exactly, avoiding any
estimate on H₀. If ‖Z‖ ≤ 2M d, (1) bounds the new norm by

    (K M r/δ) [b + 2M d + d + (1+M)d] = μ r/δ.

The flow condition holds since K M d ≤ μ ≤ δ/2.
Every step at least halves the norm, proving the assumed
bound on Z by summation. The first step leaves at most
2μ d. Thus the final perturbation, difference of Z from
the initial average, and total coordinate displacement
have respective bounds

    2μ d · 2^(−N),       4M μ d,       2M d.                  (2)

Use an ambient vector norm for displacement, or path
length for a fixed metric. For the inverse changes use the
same sum on a smaller fixed tube, which fits since d tends
to zero. Fields and derivatives of the composite maps are
bounded on smaller tubes by Cauchy applied to the coordinate
maps. The arithmetic in (2) is what the Python function
checks given b,d,M,K. To avoid expanding huge denominators
it permits keeping fewer than N halvings.

In the first application b = O(ε³), d = O(ε⁶). Write P for
the composite pullback, Aᵢ for the first average. Then

    P H = Hᵢ + f B + Z + D,        {Hᵢ,Z} = 0,
    Z = Aᵢ U + O(ε⁹),              ‖D‖ ≤ C ε⁶ exp(−c/ε³).     (3)

Constants c,C are positive and may change between estimates.
Each transformation commutes with simultaneous rotations.
In fact each generator is rotation invariant, so the full
angular momentum is preserved exactly.

## 4. Integrating to infinity

In the first chart all Z, D and χ remain divisible by t³.
Brackets of such functions with analytic functions preserve
this divisibility, since the coefficient on ∂/∂t is O(t²).
The flows preserve t = 0 and take t to t times an analytic
factor. The step formula in section 3 then proves the claim.
On smaller tubes the t³ factor can be extracted from a
uniform bound at constant cost, by the maximum principle
on a fixed small disk about zero, and division elsewhere.
Likewise t after the composite or its inverse is O(t) by
the derivative bound.

In original coordinates put

    J_S = (H−P⁻¹ Hᵢ)/f.

It follows that

    |J_S − B| ≤ C ε⁶ t³,     |dJ_S/dtime| ≤ C ε⁶ t³ exp(−c/ε³).

Indeed P J_S = B + (Z+D)/f. For B ∘ P⁻¹, meaning the
function transformed by the inverse change, the difference
from B vanishes to order at least three in t by integrating
its brackets with the generators. It has size O(ε⁸) before
extracting that factor by the displacement estimate. For
the derivative use bracket preservation and {Hᵢ,D} in
(3), taking an inner derivative on a smaller tube.

Now take either leg of note 38 with bounded physical outer
spin. Its whole motion fits the tubes for S sufficiently
large. In particular |ζ| is bounded even on a fast unending
ascent. The comparison of note 50 gives

    ∫ R⁻³ dtime ≤ C S^(−3/2)

up to the turn or infinity, since the radial acceleration
is ≤ −1/(2R²). Thus the variation of J_S on either leg is
at most

    C S^(−3/2) exp(−c S^(3/2)).                               (4)

For escape, J_S tends to the exact limiting kinetic energy
per unit outer reduced mass. On return let β = −B at the
maximum M, **in physical units**. Then

    |β + J_S(launch)| ≤ C [M⁻³ + S^(−3/2) exp(−c S^(3/2))].  (5)

This also locates the critical radial speed exponentially
well. At fixed other section data the derivative in scaled
radial speed x of J_S at launch is x/S + O(S⁻³), by the
analytic bounds on a smaller tube. Near √2 its zero exists
and is unique. The actual critical shot of note 38 has
limiting kinetic energy zero, so (4) bounds its distance
from this zero by C S^(−1/2) exp(−c S^(3/2)).
An exponentially thin interval still leaves equality
possible for a specified exact input.

## 5. A return phase from the launch state

Consider a returning trip with M ≥ 3S. For this estimate take

    M ≤ exp(c₀ S^(3/2))

with 0 < c₀ < 2c/5 using the exponent of (5). Put
b = −J_S(launch) and j₀ = |Y₀ × V₀|². Denote the comparison
duration in note 49 by T(S,b,j₀). We claim that both

    duration = T(S,b,j₀) + O(S^(−1/2)),
    θ₁ = θ₀ + ω((E+f b)/n) T(S,b,j₀) + O(S^(−1/2))

hold uniformly, with θ a lifted phase in radians and ω the
inner Kepler frequency as a function of specific energy.
These are estimates using an analytic function of the launch
state. Computing that function to adequate precision and
locating the section are separate tasks.

First apply the radial comparison of note 49 at the actual
β and j = |Y* × V*|². Its time error is O(S^(−1/2)).
At fixed binding write D = 1/β, l = j/(1+√(1−2βj)),
y = (S−l)/(D−2l) and w = √(y(1−y)). The duration divided
by 2√(D/2) is

    D (π/2 − arcsin √y) + (D−2l) w.

At fixed D its derivative in l equals (l−D y)/((D−2l)w)
by differentiation. This is O(√(S/D)), and ∂l/∂j is bounded.
For the derivative in D at fixed l, y changes at rate
−y/(D−2l), giving a bounded derivative of the display. Since
∂l/∂β is bounded, the full duration derivatives in j and
β are respectively O(√S) and O(M^(5/2)). These estimates
hold on the interpolating rectangle since by (5) b/β tends
uniformly to one, D is comparable to M and y to S/M with
1−y bounded below. The torque gives |j−j₀| = O(S^(−3/2)).
Multiply (5) by M^(5/2) for the remaining error. This proves
the time assertion.

Use the smooth phase chart of note 39 even at a circular
binary. In physical time its rate differs from ω(I) by
O(R⁻³) from the tide. The other orbit parameters drift by
O(S^(−3/2)), so a slightly enlarged chart suffices. Note
50 gives |I−(E+fβ)/n| ≤ C/R³ by integrating the work from
the turn. The phase error from both rates is O(S^(−3/2)).
Changing β to b in the frequency costs O(M^(3/2)|β−b|)
in phase, which proves the second assertion.

In particular for a sequence of very long trips one may
apply this estimate at S = A (log M)^(2/3) with A sufficiently
large. The error then tends to zero. This choice illustrates
the scale of the required section. It uses M and does not
by itself tell when an ascent will turn.

## 6. A second average on elliptic families

Use the second chart of section 1. Require the scaled outer
Kepler states to range in a compact nonradial elliptic
family too. Both circles can include circular orbits where
an argument of periapsis alone would be singular. Apply
sections 2 and 3 to

    H₀ + D_initial = f J/ε + Z/ε³

using Z from (3). Hᵢ commutes with both terms and with every
generator of this second procedure, so it is fixed exactly.
Keep the first tiny defect separate. Here b = 0 and
d = O(ε³). After restoring the ε³ and pulling back the
first defect under the second change we obtain

    H_new = Hᵢ + ε² f J + Z₂ + D₂,
    {Hᵢ,Z₂} = {J,Z₂} = 0,
    Z₂ = Aₒ Aᵢ U + O(ε⁹),      ‖D₂‖ ≤ C ε⁶ exp(−c/ε³).

Here Aₒ averages over the outer ellipse. For the first
defect use a smaller fixed tube on which the inverse
derivative of the second change is bounded. The displacement
of the composite is O(ε³). Both changes preserve angular
momentum. On a slightly smaller domain the statements hold
also for any fixed finite number of derivatives by Cauchy.

The first pass extends the exponential removal of the inner
angle from [note 20](20-b-passage.md), section 3, to spatial
and circular states. The second pass here needs a compact
elliptic outer family. Note 20 handles near-parabolic planar
passages by a different second step. In either construction a
fixed positive error per passage cannot just be summed over
infinitely many passages. The question of an invariant set
through each rational start remains.
