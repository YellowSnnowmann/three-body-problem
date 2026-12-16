# 140. A finite order for grazing in space

Fix rational positive masses, rational G and a rational distance
floor d > 0. Suppose the negative centre energy E of a rational
start **has a positive conjugate**. This holds in particular if
all three initial gaps are irrational. It holds for all 195
levels in [the census](../../tests/test_b_grazing_tilt.py).

On any parabolic end on this level with limiting binary
pericentre d, the actual pericentre gaps minus d have a
nonzero leading term of order **at most eight** in w = −R′.
This also holds in space with unequal masses. The sign decides
eventual strict clearance or infinitely many strict breaches.
A continuation with a smaller positive floor suffices for this
statement. The test takes the limiting elements as input.

[Note 141](141-b-periapse-count.md) uses this order bound on
finite returning trips without taking limiting data as input.

I read the exterior estimates of [note 41](41-b-matched-limits.md),
the energy argument of [note 87](87-b-grazing.md), the primitives
of [note 90](90-b-turn-phase.md) and [note 91](91-b-grazing-end.md).
No outside source is used. The estimates, averages, field argument
and joins to the [scalar identities](../b_grazing_tilt.totum.py)
and [conjugate test](../b_grazing_conjugate.py) are by hand.
The sample generator uses floats to choose the input fractions.

## 1. The cases left by the sixth order

In physical units the limiting semimajor axis and eccentricity are

    a = G m₁ m₂/(−2E),       e = 1−d/a.

Thus e has a conjugate greater than one. In particular e is
irrational and 0 < e < 1. The limiting outer spin h is nonzero.
Otherwise the squared total spin at the initial point would be
the product of 1+e and a positive rational, by note 87 (7).

From now on use time units with G times total mass one. Use
the inner and outer mass fractions κ and μ, binary mass
difference fraction δ = (m₁−m₂)/(m₁+m₂), binary specific spin
s, axes i,j,k and limiting outer direction N of notes 90 and 91.
Write Y instead of Y₁ for a scalar in this note. Set

    (X,Y,Z) = components of N along i,j,k,
    (U,V,W) = components of h × N,           H = |h|,
    g = √(1−e²),       B = μ a²/(4√(κa)),     C = 15 μ |s| a² e²,
    D = μ a⁴ e (1−e)/4,      M₀ = 2(1−e)(e+4),    b₀ = 4+3e²,
    m = 21e²+53e−4,       l = 5(1+e)(3e+4),
    A = (15/8) μ δ |s| a³ e,
    Q = A Y [b₀−5X²(1+6e²)−5g²Y²].

At periapse the quantity J of note 90 is

    J = (r−d) [2κ + 2ε(r+d)],

where ε is the instantaneous binary specific energy. The bracket
tends to 2κe > 0. By notes 87 and 91, vanishing through order five
requires

    XY = UY + XV = 0,             2 C U V + Q = 0.

Away from the poles these force U V = Q = 0. At a pole Q = 0
so again U V = 0. Thus N and h × N lie in the same principal
plane, either i,k or j,k. The outer spin is normal to that plane.
At a pole in the i,k case the sixth order is strictly negative
by note 91. Only the j,k case needs further work at a pole.

## 2. Retaining the next orders

Write z = 1/R, use a subscript w for instantaneous quantities,
and put F(w) = (N_w·i_w)(N_w·j_w). The equations give

    dw/dt = z² Λ,      Λ = 1−H²z+O(w⁴),       dz/dw = w/Λ,
    z = w²/2 + H²w⁴/8 + O(w⁶).

Here h_w−h and the binary element changes other than phase are
O(|w|³), by note 41. The quadrupole, octupole and next force
terms in the binary acceleration carry powers z³,z⁴,z⁵. Each
comes from a homogeneous polynomial potential of degree 2,3,4
in q, by Taylor expansion at the pair centre. The fourth is a
linear combination of (q·N)⁴, (q·N)²r² and r⁴. Write Q₄ for the
Kepler mean coefficient in J′ from this last force. Then at
actual periapses

    J = ∫₀ʷ [C_u F(u) z + Q_u z² + Q₄,u z³] du/Λ
          − M_w z³ − M₃,w z⁴ + O(|w|⁹).                         (1)

Here M_w and M₃,w are the time means of the phase primitives
of note 90 taken from periapse. In a principal plane,

    M = D [M₀ + m X² − l Y²].

For (1), subtract each primitive minus its Kepler time mean,
times the corresponding power of z, from J. The primitives are
smooth on compact eccentric elliptic charts as in note 90.
Their phase derivative along the Kepler flow removes the
centred rate. The binary perturbation costs O(z⁶) in physical
time, integrating to O(|w|⁹). Derivatives in N of a centred
primitive are centred too, as the Kepler period and motion
are independent of N. The resulting terms have weights z⁵
or smaller, times smooth coefficients including h. Integrating
by parts with another periodic primitive costs O(|w|¹⁰) or
less in magnitude. Indeed the weight has that size and total
variation, the slow factors have bounded variation, and the
new primitive's derivative has error O(z²). Differentiating
z³ itself gives a weight O(|w|⁹) with the same variation bound
of order nine, since z and w are monotone on the leg. Treat
the higher powers in the same way. At periapse the original
primitives vanish. This proves (1), including its endpoint signs.

The mean Q₄ vanishes on either principal plane. The work has
zero mean by periodicity. In the torque projected on k the
only noncentral terms contain

    (q·N)(q × N)·k

times a linear combination of (q·N)² and r². Their means vanish
by reflection in the periapse axis on the Kepler ellipse.

To the orders needed, the fixed-axis direction stays in its
principal plane. In detail,

    N_w = N cos(Hθ) + (h × N) sin(Hθ)/H + O(w⁴),
    θ = ∫₀ʷ du/Λ = w + H²w³/6 + O(w⁵).

The component **normal** to the plane is O(w⁶). To see the
improvement, use conservation of n s_w + f h_w for the two
reduced masses n,f. The averaged leading torque on s lies
along the plane normal for every direction in this plane.
This follows from the diagonal Kepler second moment tensor
in note 91, contracted with N and crossed with N. Replacing
the axes by their limits and N_w by the displayed rotation
costs O(|w|³) in the coefficient. The centred torque integrates
to O(w⁶) by the primitive estimate, and the octupole costs
O(|w|⁵). Hence h_w differs from a vector normal to the plane
by O(|w|⁵). Integrate dN_w/dw = h_w × N_w/Λ to obtain the claim.

## 3. The moving axes

Let t be X in the i,k plane and Y in the j,k plane. In the
two coordinates of this plane put n = (t,Z), n′ = (U,W) or
(V,W) respectively. In this section primes on functions of n
mean differentiation in direction n′. Let f be the projected
mean rate of the **missing** axis, divided by B, under the
quadrupole with the power z³ removed. From the vector formulas
in section 2 of note 91,

    i,k plane (missing j)     f = (g(6−24X²), (6+24e²)XZ/g),
    j,k plane (missing i)     f = (g(6Z²−12), −6gZY).

For example j̇·i = −i̇·j and j̇·k = −k̇·j. In computing i̇ and
k̇ one projects the eccentricity and scaled spin rates off
their own axes before dividing by e and g.

Integrating the missing axis rate from infinity gives the
projected change

    B [f w³/6 + f′ w⁴/8] + O(|w|⁵).

Indeed z/Λ = w²/2 + O(w⁴), the leading change in direction
is w n′, and the other elements change by O(|w|³). The centred
part costs O(w⁶) by parts as in note 91. Hence

    F(w) = B [P w³/6 + T w⁴/6] + O(|w|⁵),
    P = (t n)·f,           T = (t n)′·f + (3/4)(t n)·f′.

Write Q_w = Q₁ w + Q₂ w² + O(|w|³) using the fixed-axis
rotation and Q = 0. The mean M_w to first order is just M
evaluated on the rotating direction. Formula (1) now gives

    8 J = (C B P/9 + Q₁/3 − M) w⁶
        + (2 C B T/21 + 2 Q₂/7 − M′) w⁷ + O(w⁸).                 (2)

## 4. The plane containing the major axis

Suppose Y = V = 0 and X nonzero. Here Q₁ = Q₂ = 0. Put x = X².
Direct multiplication gives

    g P = x(12+18e²−30x),      g T = X U (90+120e²−420x)/4.

If Z = 0 then x = 1 and the sixth term is strictly negative
by note 91. Otherwise U is nonzero. Vanishing of both coefficients
in (2), after dividing by D and clearing factors, requires

    μ e (20+30e²−50x)x = (1−e)(M₀ + m x),
    μ e (225+300e²−1050x) = 14(1−e)m.

The second equation puts x in the field of e. Transfer both
identities to the conjugate with e > 1, using the same letters
there. No inequality on the original x is transferred. Instead
the second equation itself gives

    x > (e−1)m/(75 μ e) > 0.

Substituting into the first equation by eliminating (1−e)m gives

    μ e x [(55+120e²)/14 + 25x] = 2(1−e)²(e+4).

This is impossible. Indeed m ≥ 70e since m−70e = (e−1)(21e+4).
The left side exceeds (e−1)² m²/(225 μ e), strictly above the
right side for e > 1.

## 5. The plane containing the minor axis

Suppose X = U = 0 and Y nonzero. Put y = Y². Now P = −12g y
and T = −45g Y V/2. Thus after dividing by D the two coefficients
in (2) are

    D₆ + Q₁/(3D),                Y V D₇ + 2Q₂/(7D),
    D₆ = −M₀ + y (l−20 μ e(1+e)),
    7D₇ = (1+e)[280−15e+225(1−μ)e].

For equal binary masses both Q terms vanish. The seventh
coefficient is nonzero unless V = 0. In that case y = 1,
and D₆ > 0 by note 91.

Otherwise Q = 0 forces y = b₀/(5g²) ≥ 4/5. Hence D₆ > 0,
since M₀ ≤ 8 and l−20 μ e(1+e) ≥ (1+e)(20−5e) ≥ 20.
Expansion along the rotation gives

    Q₁ = −2 A b₀ V,
    Q₂ = A Y (b₀ H²−15g² V²) = A Y H²(1+27e²).

Here V² = H²(1−y). If the sixth coefficient vanishes then
A V > 0. The two terms of the seventh coefficient have the
same strict sign. This finishes both planes away from the poles.

## 6. The pole

Now X = Y = U = 0, V² = H² > 0. Only the cancellation
Q₁ = A b₀ V = 3D M₀ remains. The seventh term is zero.
The fixed-axis j component of N_w is V w + O(w⁴), since
the cubic terms from θ and the sine cancel. Changing j to
j_w costs O(w⁴) in this component. Indeed the projected
mean j rate along k at the pole is zero, by the spin
formula in note 91, and j_w−j = O(|w|³). Section 3 for
the missing axis i gives

    N_w·i_w = −(7/4) B g V w⁴ + O(|w|⁵).

The contribution of the j component of f is −B g V w⁴,
and that of the k component of f′ is −3 B g V w⁴/4.
The normal component of N_w in fixed axes is O(w⁶).
Consequently

    F(w) = −(7/4) B g V² w⁵ + O(w⁶),
    Q_w = Q₁ w − 5 A g² V³ w³ + O(w⁴),
    M_w = D [M₀ − l V² w²] + O(|w|³).

For Q₄ the first direction derivative also vanishes at a
pole, by the torque expression of section 2. The octupole
force there is normal to the binary plane. Its instantaneous
coefficient in J′ vanishes, so M₃ = 0. In (1) use

    z²/Λ = (w⁴/4)(1+H²w²+O(w⁴)),
    z³ = (w⁶/8)(1+3H²w²/4+O(w⁴)).

In 8J the contributions Q₁ H²/4 and −3D M₀ H²/4 to the
eighth coefficient cancel. This leaves

    8 J = D V² w⁸ [l − (105/8) μ e(1+e) − 15g² M₀/(4 b₀)]
          + O(|w|⁹).

The bracket is strictly positive. The first two terms together
are at least 20 and the subtracted term is at most 15/2.
Thus the pole cancellation means strict clearance on either
sufficiently distant end.

## 7. Testing an input

The three squared distances are positive rationals. Extend
any independent subset of their square classes to a basis
of their span over the field of two elements. Flips of the
basis roots are independent. For a short proof adjoin roots
successively. If the next root were already in the field,
it would be an eigenvector for every previous flip since
its square is rational. The earlier basis monomials have
distinct sign characters, so it would be a rational multiple
of one of them, contrary to independence. Thus each step
doubles the degree and allows both extensions of each flip.

The allowed sign vectors on the three gaps are therefore
exactly those with product +1 over each subset whose product
of squared gaps is a rational square. The kinetic term is
rational. When all gaps are irrational, averaging over all
allowed flips kills every inverse gap. The mean energy is
then nonnegative, so the negative original value forces some
strictly positive conjugate. This argument transfers only
field equalities. It never changes the forces on a solution.

For G = 1 the Python test checks the sign vectors directly
with outward bounds. A false return can be inconclusive.
Of the 195 starts, 194 have three independent classes. Draw
1694 has one rational distance and two independent irrational
ones. It too passes. Seven of the 585 proposed limiting axes
are below d at d = 1/1000. The other 578 are above d. None
of this determines which starts reach a parabolic end.
