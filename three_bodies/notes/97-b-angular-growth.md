# 97. Growth from an exactly circular binary to a strict hit

The clearance need no longer be small. Fix **any** distance
floor between zero and the initial radius of a circular
binary. Start the third body on a much larger bound orbit
in a perpendicular plane. For the two rational families
below the near pair breaches the floor after order
P^(3/2) log P outer revolutions, with P the outer semilatus
rectum in units of the binary radius.

This includes unequal and equal inner masses. With equal
masses a small oscillation **within the initial revolution**
supplies the growing component. Dropping that oscillation
before setting initial values gives the wrong answer.
We also give a test for other inclinations. These are
asymptotic results. No cutoff on P is computed.

I read parts of [note 13](13-j-secular.md),
[note 89](89-b-binary-clock.md), [note 91](91-b-grazing-end.md)
and [note 95](95-b-forced-pair.md). No outside paper is
used. The mechanics, error bounds, limits and joins to
[the scalar algebra](../b_angular_growth.totum.py) and
[the initial data checks](../../tests/test_b_angular_growth.py)
are by hand.

## 1. Data and result

Use note 95 with length unit now the initial inner
semimajor axis. Thus a₀ = 1, inner gravitational parameter
one and distance floor 0 < d < 1 fixed. Fix positive
mass ratios. Use the initial outer normal n = h₀/|h₀|
as fixed axis. Write

    P = |h₀|²/K,     p = 1/√P,      l = s/√a,       k = l/|l|,
    τ = 3γ θ/(4√K P^(3/2)),        θ′ = |h|/R²,      θ₀ = 0.

Take P → ∞. Suppose the inner start is circular, k₀
and n fixed, and the outer eccentricity vector A₀ fixed
with |A₀| < 1. Fix also the initial radial directions
q₀ and N₀. The limiting centre energy is −1/2.

    c = k₀·n,     ω = √(6−10c²),     E_m = ω/√6.

Assume c² < 3/5 and 1−d < E_m. Define an integer j and
a signed coefficient S as follows.

**Unequal pair.** Take j = 1. Write

    r₀ = √(1−c²),    f = (k₀−cn)/r₀,     g = k₀ × n/r₀,
    a₁ = A₀·f,       b₁ = A₀·g,         w = 5δ/4,
    F = (1−5c²)/4,   H = (11−15c²)/4.

Then

    S = r₀ w [−F(ω b₁−c a₁) + (2cH/ω)(ω a₁+c b₁)]/(ω²+c²).        (1)

**Equal pair.** Take j = 3. Let q(t),u(t) run around the
initial Kepler circle with the given initial phase. Hold
N₀ fixed, use l₀ = k₀ and form

    T₂ = 3(q·N₀) N₀ − q,
    G₂ = T₂ × l₀ + u × (q × T₂).

Let D₂ be the value at zero of the periodic primitive of
G₂ with mean zero. It exists by sign reversal after π.
Set

    v = −γ (1+A₀·N₀)³ D₂,
    S = v·n + (2/ω)(l₀ × v)·n.                                     (2)

If S ≠ 0 the first strict breach, dated by its infimum,
has angular time

    ω τ_hit = j log P + log(4ω/(√15 |S|))
                        − arcosh(E_m/(1−d)) + o(1).                (3)

### Examples

Use G = 1, pair mass one and third mass 1/3. Let
q₀ = (0,0,1), u₀ = (0,−1,0) and put the pair centre
at rest at the origin. Take P = (4/3)N² with N an integer,
Y₀ = (P,0,0). Then k₀ is along the first axis.

* For pair masses 3/4,1/4 take V₀ = (−1/2,1,0)/N. Then
  n is along the third axis, A₀ = (0,1/2,0), c = 0,
  b₁ = −1/2 and S = 5/(64√6).
* For pair masses 1/2,1/2 take V₀ = (0,1,0)/N. Again
  n is along the third axis and c = 0. Here A₀ = 0,
  N₀ = k₀, G₂ = u and D₂ = q₀. Thus S = −1/3.

Both have E_m = 1 so (3) applies at every fixed d in
(0,1), including 1/1000. All three gaps stay above d
until the approach described by (3).

## 2. Uniform domain and rates

Take 1−d < e₁ < E_m. Continue until |b| reaches e₁
or τ reaches (j/ω) log P plus any fixed constant. Work
on a slightly larger compact interval of eccentricities
below one for local estimates. The outer orbit stays
bound throughout this calculation. Indeed use temporary
bounds 1/2 ≤ a ≤ 2 and |A| ≤ (1+|A₀|)/2. Then s is
bounded so h = h₀+O(1), R is between positive constants
times P and |V| = O(p). By note 95 (5) each circuit
changes A by O(p⁴), hence the total change is O(p log P).
Energy gives a = 1+O(p²). This improves both bounds.
All gaps are bounded away from zero on the continued
interval. For each P the angular clock has a positive
lower speed there. So continuation to the stopping rule
is justified even past the specified floor.

Use D for a difference over a circuit divided by the
τ step Δ = 2π · 3γ p³/(4√K). At the nodes put

    Q(l,b) = (l·n) l × n − 5(b·n) b × n,
    M(l)b = 2 l × b + (l·n) b × n − 5(b·n) l × n.

Then Dl = Q(l,b) + O(p). For the unequal pair,

    Db = M(l)b + P⁻¹ W(k,A) + O(p |b| + p³),
    W(k,A) = w k × [(1−5(k·n)²) A/4
                         + (5/2)(k·A)(k−(k·n)n)].                (4)

These follow by the circuit calculation of note 95
section 3. Keep the full l in the two quadrupole
rates of note 91 section 2. In particular the term
30(b·N)b × N gives −5(b·n)b × n after outer averaging
and time scaling. The time mean of the octupole in
the b rate differs from the circular one by O(|b|+p²)
by smoothness on this compact set. Kepler averaging
and freezing the inner elements still cost O(p⁶)
per circuit before division by Δ. Replacing the current
outer normal by n and the semilatus ratio by one costs
O(p) in the coefficients, with the quadrupole b rate
linear in b. The crude inner changes within a circuit
are O(p³).

## 3. The equal mass correction

For equal masses we need a variable B close to b with

    B = b + O(p⁶),        B₀ = p⁶ v + o(p⁶),
    DB = M(l)B + O(p |B| + p⁹).                                    (5)

Here B denotes a vector, distinct from the specific outer
energy in note 95. A direct bound on discarded oscillations
would swamp the p⁶ initial value. The following construction
uses the exact symmetry under (q,u) ↦ (−q,−u).

Use outer coordinates Y/P and V/p. On the compact region
the true time derivative operator L differs from its
inner Kepler part L₀ by a vector field O(p³), with the
inner force correction O(p⁶). All smooth estimates here
hold also for any fixed finite number of derivatives on
slightly smaller compact regions. This follows from the
force formulas with denominators bounded away from zero
in the scaled coordinates. The operator commutes with
the symmetry and b is odd.

Write brackets for averaging over the inner Kepler period,
and J for taking a primitive with zero mean of the
oscillatory part, as in note 95 section 3. Then
L₀ JG = G−⟨G⟩. Both operations preserve parity and
smooth estimates by the bounded period formula.
Every odd mean of order O(p^m) can be written as
a matrix of that order times b. Indeed the mean depends
only on a,k,b and the outer variables. These are smooth
parameters for the ellipse modulo phase. Locally choose
a smooth unit direction r in the plane normal to k, take

    q = |s|² r/(1+b·r),      u = s × (b+r)/|s|²,

and evaluate the mean there. Oddness gives zero at b = 0.
Integrate the derivative along the segment from zero to b,
projecting input vectors into the plane. This gives a
smooth matrix independent of phase.

Start with B = b and zero matrix T. If R = LB−T B
is odd of order p^m, factor ⟨R⟩ = U b as above with
an even matrix U. Replace B by B−JR and T by T+U.
The new residual is

    U(b−B) − (L−L₀)JR + (T+U)JR.

It is odd of order at most O(p^(m+3)), since B−b and
T are O(p⁶). Three steps with m = 6,9,12 give a
residual O(p¹⁵). In the first step R = Lb has leading
term γ G₂/R_outer³ on the initial circle, where R_outer
denotes the actual outer distance. This gives the
initial value in (5) since P/R_outer = 1+A₀·N₀.

For precision about the leading matrix, for the quadrupole
mean choose exactly the linear map in note 91 section 2
on all ambient vectors, using the current l. Factor
the remaining odd mean by the derivative procedure.
Thus T is this quadrupole matrix including its radial
factor, plus O(p⁸). The time length of a circuit is
O(p⁻³). Integration gives within-circuit change of B
at most O(p³ |B_start| + p¹²), by the linear growth
bound. Freeze B and the inner elements in the leading
matrix and average around the circuit as for (4).
The residual contributes O(p⁹) after division by Δ.
This proves (5).

One more estimate is needed. Although B need not be
perpendicular to l, it satisfies

    l·B = O(p⁶ |B| + p⁹).

Indeed l·Lb = −b·Ll by the exact constraint. On the
reference ellipse b and l are constant and Ll is O(p⁶).
Thus l·J(Lb) = O(p⁶ |b|). The two further corrections
are O(p⁹). This proves the estimate even when B vanishes.

## 4. A scalar equation

Use ξ = b for unequal masses and ξ = B otherwise.
Write ε = P^(−j) here for the size of the initial
effect. Define

    t = l·n,      x = ξ·n,       y = (l × ξ)·n,       u = |ξ|².

In this section u is a scalar. Define W = 0 for equal
masses and use (4) otherwise. Put

    f₁ = W·n,      f₂ = (l × W)·n,      f₊ = f₁ + 2 f₂/ω.

At the circuit nodes (4) and (5) give

    Dt = O(p),
    Dx = 2y + ε f₁ + O(p(|ξ|+ε)),
    Dy = (3−5t²−8u+5x²)x + ε f₂ + O(p(|ξ|+ε)),
    Du = 10xy + O(p+ε).                                             (6)

For the third formula the two contributions from
Q × ξ and l × M(l)ξ, dotted with n, are

    −t² x − 5x(u−x²),       −2(1−u)x + t²x − 5x(t²−1+u),

up to the errors in (6). We used |l|² = 1−u + O(p⁶)
and the perpendicularity estimate above. Products of
increments after division by Δ are O(Δ(|ξ|+ε)).
In particular t = c+O(p log P) and

    u − 5x²/2 = O(p log P)                                         (7)

uniformly. These follow by summing the differences.
We will use (7) only at macroscopic eccentricity.
Its error would be much too large at the start.

## 5. Extracting the growing component

Set

    X = x + 2y/ω,      Y = x − 2y/ω,      T = log(1/ε)/ω.

As long as |ξ| is small, the projections on n and
n × l control its size. Indeed |l × n| is bounded
below there since t is close to c. Decompose ξ along
l and those two directions projected into its normal
plane. The estimate on l·ξ gives

    |ξ| ≤ const (|X|+|Y|+p³ε).

For unequal masses use exact perpendicularity. By (6),

    DX = ω X + ε f₊ + R₊,
    DY = −ω Y + ε (f₁−2f₂/ω) + R₋,
    |R₊|+|R₋| ≤ const [(p log P + |ξ|²)|ξ| + p ε].                (8)

The forcing is bounded. For any sufficiently large
fixed L₁, up to τ = T−L₁ we have

    |X| + |Y| + |ξ| ≤ C₁ ε exp(ωτ)                                 (9)

with C₁ independent of L₁. Here are details of the
long-time comparison. Interpolate linearly between nodes,
keeping f₁,f₂ constant on each step. In (8) the cost of
using interpolated X,Y in the linear parts is at most
const Δ (|ξ|+ε) with |ξ| sampled on the left. Equivalently
one can use the discrete products (1±ωΔ) to the number
of steps, which equal exp(±ωτ)(1+O(Δ log P)).

Assume the bound for |X|+|Y| with constant M up to a
node. The integral of the errors through the next step,
weighted by exp(−ωτ)/ε, is at most

    const [(1+M)p log² P + (1+M)³ ε² exp(2ωτ)]                     (10)

at the right endpoint. This is obtained by integrating
the linear and cubic bounds in (8) using the projection
estimate. Both normalized growth kernels are bounded by
this weight for errors at earlier times. Initial data and
forcing contribute a fixed bound independent of M.
Choose M above twice that bound plus one, then L₁ large
and P large. This closes the induction. The smallness
condition on ξ cannot fail first, by the projection
estimate and the O(p³) crude changes within a circuit.
This proves (9).

On any fixed initial time interval l tends to the solution
of l′ = c l × n with initial value k₀ and A tends to A₀.
Indeed Dl has this limit by (9) and the circuit bound
on A, and the linear equation has bounded propagation.
Thus for the unequal pair, in the frame rotating about n
at rate −c, the projections a,b of the fixed A₀ on the
rotating f,g satisfy

    a′ = c b,      b′ = −c a,      (a,b)(0) = (a₁,b₁).

By (4) the limiting f₊ in that frame is
r₀ w (−F b + 2cH a/ω). Its integral against exp(−ωτ)
on the positive half line is exactly (1), by the two
primitive identities in the algebra file. For equal
masses the integral vanishes and X₀/ε tends to (2).

Now fix s ≤ −L₁ and evaluate at τ = T+s. The forcing
integral with this weight converges by the fixed-interval
calculation and its uniform exponential tail. Bound (10)
gives

    X(T+s) = exp(ωs) [S + O(exp(2ωs)) + o(1)],
    Y(T+s) = O(exp(3ωs)) + o(1).                                   (11)

For Y the decaying kernel makes its initial and bounded
forcing terms O(ε). The constants are uniform as s
decreases, with the o(1) terms taken for each fixed s.

## 6. The first large excursion of the eccentricity

Shift time by T. On every compact s interval before
stopping, the interpolated variables have bounded slopes
by (6). Limits along subsequences satisfy the limiting
differential equations by summing the differences.
One can extract them on all compact intervals back to
−∞ by taking convergent values on a countable dense set
and using the common slope bound. By (7) and (11),

    x″ = ω² x − 30 x³,      u = 5x²/2,
    x(s) ∼ (S/2) exp(ωs),      x′(s) ∼ (ωS/2) exp(ωs)
                                                   as s → −∞.

The first integral is (x′)² − ω² x² + 15 x⁴ = 0.
The constant is zero by the past limit. On the growing
branch separation of variables, or substitution followed
by uniqueness from a small fixed nonzero x, gives

    x = sign(S) (ω/√15) sech(ω(s−s₀)),
    ω s₀ = log(4ω/(√15 |S|)).

In particular the limiting eccentricity is
E_m sech(ω(s−s₀)). This limit applies through any fixed
point on the rising side strictly below e₁. Otherwise
take the first stopping times along a subsequence.
They are bounded below in shifted time by (9), and a
finite limiting stop would have to give eccentricity e₁
by continuity and the within-circuit estimates, contrary
to the displayed solution at that time. The same argument
shows uniqueness of every subsequential limit there.

The limiting eccentricity passes 1−d with positive
derivative. Before that time minus any fixed positive
tolerance the gaps exceed d for large P, by (9), uniform
convergence on compact intervals, a → 1 and
r ≥ a(1−|b|). Just after the crossing the osculating
pericentre lies below d by a fixed amount. Note 89 (3)
then gives a strict breach within bounded physical time,
since the third body remains at distance of order P.
This adds o(1) to τ. Letting the tolerance decrease
proves (3).

The argument decides neither vanishing S nor the case
where this first maximum misses the floor. A finite
calculation valid for general initial fractions remains
open.
