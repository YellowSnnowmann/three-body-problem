# 102. A computable cubic diameter bound up to a breach

For a bound outer start, the fifth power of spin in
[note 96](96-b-forced-diameter.md) can be replaced by
the third power. We need a lower bound on the initial
outer binding. The test works in all orientations and
the initial outer radius can already be much greater
than the semilatus rectum. For weaker outer binding
we get a separate exclusion of STAY, including a range
where a strict hit is compulsory. The constants here are aimed
at giving a finite calculation. They are very large.

I read notes [89](89-b-binary-clock.md),
[95](95-b-forced-pair.md), 96, [98](98-b-parabolic-growth.md),
[100](100-b-polar-alignment.md) and [101](101-b-cubic-clearance.md).
No outside sources are used. The dynamics, inequalities,
integration, and joins to [the scalar identities](../b_polar_threshold.totum.py),
[the circular mean](../b_forced_eccentricity.totum.py) and
[the calculator](../b_forced_diameter.py) are by hand.
The proof below gives its own error estimates. It does
not use an unknown cutoff from an asymptotic argument.

## 1. Claim

Use the units of note 95. With an unequal pair set

    C = max(10, λ, K, 1/ν, 1/γ, 1/|δ|),     P = |h₀|²/K,
    H = ⌊√P⌋,     p = 1/√P,      η = C⁻¹²⁰/H³.

Suppose initially all gaps are at least one and

    H ≥ C¹⁰⁰⁰,       r ≤ 2,       |s| ≤ 2,
    E ≤ −1/2 + η.                                                   (1)

Write B₀ for the initial outer specific energy.

* If B₀ ≥ −η, there is a strict breach or R tends to
  infinity. In particular this excludes STAY.
* If −η ≤ B₀ ≤ −η/4, there is a strict breach.
* If B₀ ≤ −η, on every interval from the start
  respecting the floor the diameter is at most

      C¹²⁵ H³ + 4.                                                  (2)

In the last case we prove B < −η/4 on that interval.
Thus under NOHIT this supplies both a fixed pair and a
uniform return margin in this range.

Use circuit_bounds for the constants, circuit_obstruction
for the first two cases and circuit_diameter_until_breach
for the third, trying all pair choices. In physical units
B is divided by G(m₁+m₂)/d to give the B above.
The comparison squares two nonnegative sides. The
centre energy uses the same square class calculation
as in note 96. There is no verdict if the test fails.

## 2. The binding interval

Consider a safe interval from the start with at least
40 physical time units. Shorter intervals are addressed
in section 7. The initial estimates of note 96 section 2
apply because E < −.49. Throughout the safe
interval r < 4, 1/2 ≤ a ≤ 2, |h−h₀| ≤ 10 C³.
Write Q = |h|²/K. Then

    |Q/P−1| ≤ C⁶ p,         C⁻¹²⁰ p³ ≤ η ≤ 2 C⁻¹²⁰ p³.

Work on any subinterval where B ≥ −2η, called the
binding interval here. Introduce

    z = P/R,      V = p v,       m = h/|h|,       k = s/|s|.

At every instant use note 89 (3) with R/(2a) in
that test, forwards or backwards, whichever has at
least 20 physical units. Reversal preserves a and |b|.
Since R ≥ H/(4C²), |V| ≤ 2C² and 1/2 ≤ a ≤ 2,
its two size conditions hold. Thus

    a(1−|b|) ≥ 1−10⁶ C/R³.

So the inner specific energy is ≥ −1/2−2·10⁶ C/R³.
Using |Ψ| ≤ 10³ C/R³ and 1/ρ ≤ C² gives B ≤ C²² p³.
The conic identities |A|² = 1+2BQ/K and Q/R = 1+A·N
now give 0 < z ≤ 3. Applying the same inequalities
again gives B ≤ 2C²η, ||A|−1| ≤ C⁻¹¹⁰ p and |v| ≤ 3√K,
as well as a(1−|b|) ≥ 1−C¹⁰ p⁶.

Since |Ψ| ≤ 10³ C/R³ and ρ ≤ C, the upper bound on
the inner energy is −1/2 + (2+C)η. The last two
bounds and |s|² = a(1−|b|²) give

    |a−1| + |b| + |r−1| + ||s|−1| ≤ C⁶ η.

Put X = q/r and U = k × X. From
u = s × (b+X)/|s|² we get

    |q−X| + |u−U| + ||s|/r²−1| ≤ C⁸ η.                            (3)

This also justifies the unit k used above.

Use the angle θ′ = |h|/R², with physical time derivative
here. A circuit is 2π in θ. Use τ = 3γ p³ θ/(4√K).
A complete circuit has τ length Δ between C⁻³ p³
and C³ p³. For a circuit or part thereof,

    ∫ z³ dt ≤ C² p⁻³.                                              (4)

This follows from dt = P² dθ/(|h| z²).
A τ interval of length at most three contains at most
C⁵ p⁻³ circuits including partial ones.

## 3. Explicit circular averages

We give the error details for use both on partial
circuits and in the difference equations below.
All norms on vectors are Euclidean. Use the sum
distance for lists of vectors. Write

    l = N·X,        T₂ = 3l N−X,
    T₃ = (15l²−3) N/2−3l X,
    F(T) = T × k + U × (X × T),
    G = (3−15l²) N/2 + 3l X.

The two perturbing accelerations, inner T and outer F_o,
have the expansions

    T = γ p⁶ z³ T₂ + γδ p⁸ z⁴ T₃ + error,
    F_o = Kν p⁸ z⁴ G + error.

The errors are bounded respectively by
C¹⁶ z³ (p¹⁰ + η p⁶) and C¹⁶ z⁴ p¹⁰.
Indeed use (3) and the derivative bounds for the
inverse square field through order three in note 96.
The second order terms have opposite signs in the
outer weighted mean and the signed inner difference.
The outer quadratic weight is ν and its linear weight
vanishes. For clarity, the combination γδ T₃ has
the sign for q = position two minus position one.

The following table lists leading terms of physical
rates. In each row multiply the displayed function
by the indicated power of p. The eccentricity rate
uses the sum of its two rows.

| Rate | Power | Function |
| --- | ---: | --- |
| b′ | 6 | γ z³ F(T₂) |
| b′ | 8 | γδ z⁴ F(T₃) |
| s′ | 6 | γ z³ X × T₂ |
| B′ | 9 | Kν z⁴ v·G |
| A′ | 7 | ν z³ [G × (N × v) + v × (N × G)] |

For the last row h = (N × v)/(p z). The errors
for b′, s′, B′, A′ respectively are at most C²² z³
times

    p¹⁰ + η p⁶,         p⁸,           p¹¹,            p⁹.

These follow by substitution, using |u|,|q|,|s| ≤ 2,
b′ = T × s + u × (q × T), and the exact outer rate
formulas of notes 95 and 100.

Brackets below mean the unit circle average with
X,U rotated together and k fixed. Thus

    ⟨F(T₂)⟩ = 0,    ⟨F(T₃)⟩ = (15/16)(5(k·N)²−1) k × N,
    ⟨X × T₂⟩ = −(3/2)(k·N) k × N,
    ⟨G⟩ = [(15(k·N)²−3) N − 6(k·N) k]/4.

The first two follow from note 95 section 3. The others
use ⟨XXᵀ⟩ = (Id−kkᵀ)/2.

Here is a quantitative justification for integrating
the table with these averages. For any function f
in the table define

    I f = (1/(2π)) ∫₀^{2π} (t−π) f(X cos t+U sin t,
                                  U cos t−X sin t, ...) dt.

Its derivative under unit rotation is f−⟨f⟩.
Write O for the outer Kepler derivative with p³
removed, acting on z,N,v by

    −z² N·v,       z(v−N(N·v)),        −K z² N.

It commutes with I and the average. In the actual
rates of X,U,k the errors from unit rotation are at
most C¹²(η+p⁶ z³) in sum, by (3), s′ and
X′ = (|s|/r²) U. The only outer error from p³ O
is F_o/p in v′, of size at most C¹² p⁷ z⁴.

For use in the derivative bounds, each f is z³
times a polynomial. After removing z³ the polynomial
and its first two derivatives have norms ≤ C¹⁶.
The same bounds with C²⁰ hold for I f. After removing
z³ from I O I f the first derivatives and value are
bounded by C³⁵. Here are details on the allowances.
The original products have at most ten vector or
scalar factors of norm ≤ 3C, with at most 100 terms
counting numerical multiplicity after distributing
the products. Only v and K can exceed 3 in these
products and their combined degree is at most two.
Two differentiations use at most 100 choices of
factors per term. Taking I costs at most π in
value and at most 4π through the second derivative.
For O acting on z³ times a polynomial, after division
by z³ the extra multiplier is −3z N·v. This multiplier,
the three outer rates and their first derivatives
are bounded in sum by C⁶. These bounds give the
displayed allowances including the second integration.

Consequently for the rows of power j one may subtract
p^j I f from the corresponding variable. Its rate
then has the averaged term with additional error
at most C⁴⁰ p^(j+3) z³ by the chain rule. The
correction itself is bounded by C²⁴ p^j.
For the first row of b also add p⁹ I O I f.
This cancels the p⁹ O I f term because its circle
mean is zero. The remaining additional error for
this row is bounded by

    C⁵⁰ z³ (η p⁶ + p¹²).

Indeed on z³ times a polynomial, the rotation and
v errors preserve the factor z³. The outer derivative
of the second correction costs a further p³ with
coefficient at most C⁴⁵ after pulling out z³.
Call the corrected eccentricity b̃. Then

    |b̃−b| ≤ C⁴⁰ p⁶,
    |b̃′ − γδ p⁸ z⁴ ⟨F(T₃)⟩| ≤ C⁵² z³ (η p⁶ + p¹⁰).              (5)

## 4. There is time for many revolutions

The circular mean of the B′ row is the derivative
with k held fixed of

    Kν p⁶ z³ (1−3(k·N)²)/4.

Allowing k to move costs at most C²⁰ p¹² z³
by (3) and the torque bound. Therefore on any τ
interval of length at most three in the binding interval
the change of B is at most C⁵⁰ p⁵. Indeed the physical
rate error after the first averaging correction is
at most C⁴² p¹¹ z³, and (4) gives ∫ z³ dt ≤ C⁷ p⁻⁶.
The endpoints of the displayed potential and the
averaging correction are covered by the same bound.
We show that **no binding interval can have τ length
three**. Suppose one does. Use complete circuits
from its start up to the last node before τ length
two. This gives length between 1.9 and 2.

## 5. Circuit differences

Let D denote the forward difference divided by Δ.
All coefficients on the right are evaluated at the
left node. Put

    c = k·m,       F₀ = (1−5c²)/4,     w = 5δ/4,
    W = k × [F₀ A + (5/2)(k·A)(k−cm)],
    α = (P/Q)^(3/2),       β = (P/Q)^(5/2).

Here α,β are local abbreviations unrelated to the
mass fractions of note 95. We use the following bounds.

    |D b̃ − w p² β W| ≤ C⁻⁶⁰ p³,
    |Ds − α c k × m| + |Dk − α c k × m| ≤ C²⁰⁰ p²,
    |DA − p J(k,m,A)| ≤ C²⁰⁰ p².                                  (6)

Define J by averaging in longitude over a unit vector
d perpendicular to m. In this formula only, put

    S = 1+A·d,        U₁ = m × (A+d),
    T = (15(k·d)²−3)d − 6(k·d) k.

Then

    J = ν√K/(3γ) mean [S² T × m + S U₁ × (d × T)].                (7)

We record the estimates verifying (6). Direct integration
of the unaveraged s′ and A′ rows gives changes at most
C³⁰ p³ and C³⁰ p⁴ on a circuit by (4). Thus h changes
by at most C³² p³, and m and Q/P by at most C³⁶ p⁴.
Also k changes by at most C³² p³. Compare N to rotation
of its initial value about the initial m through the
angle traversed. The difference is bounded by C³⁸ p⁴
by dN/dθ = m × N. In the angular integrals substitute

    z = (P/Q)(1+A·N),         v = √(KP/Q) m × (A+N).

These identities are exact before freezing. Replacing
N by the comparison rotation and k,m,A,Q/P by their
initial values makes errors at most C⁴⁵ p³ in the
arguments including z,v. Pass to θ before freezing,
so the factor z³ or z⁴ is reduced by two powers
by dt = P² dθ/(|h| z²). The remaining polynomial
has no small denominator.

For a row of power j, this gives a freezing error in
D of at most C¹⁰⁰ p^(j−6+3). Indeed the averaged
coefficient after removing z², including the factor
1/√(KQ/P), has first derivatives bounded by C³⁰
from the displayed product bounds, with Q/P in
[.99,1.01]. The angular integral divided by Δ
costs at most C⁵ p⁻⁶ including the physical time
factor. For s,A the endpoints of the corrections
in section 3 cost at most C³⁰ p^(j−3) in D,
and the integrated rate errors at most C⁵⁰ p^(j−6+2).
For b̃ the rate error in (5) costs at most
C⁵⁷(η+p⁴) by (4). With η ≤ 2 C⁻¹²⁰ p³ this and
the freezing error are below C⁻⁶⁰ p³.

The remaining circular integrals for s and b̃ are
exactly the two moments of note 95 section 3 with
weights S and S² respectively. They give α c k × m
and w p² β W. Projection and division by |s| give
the k rate with an error bounded by C¹⁵⁰ p², using
(3) and the second order error at most 10 Δ |Ds|²
in the rate of the unit direction. For A the two
cross products give p (P/Q)² J. Replacing (P/Q)²
by one costs at most C²⁰ p² using section 2.
This proves (6).

The following consequences will be useful.

    |Dm| ≤ C⁵ p |c| + C²¹⁰ p³,      |Dc| ≤ C²²⁰ p²,
    |Dk| ≤ 2|c| + C²⁰⁰ p²,         |DA| ≤ C¹³ p.

For the first two use Dh = −Ds/ρ. In Dm the term
from the leading torque is exactly perpendicular
to both k and m. The normalization remainder is at
most 10 Δ |Dh|²/|h|² and the product error for Dc
at most Δ |Dm| |Dk|. Also |J| ≤ C¹⁰ and its Lipschitz
constant in k at fixed m,A is ≤ C¹² by (7).
In particular if k = ±A/|A| then

    J = −σ m × A,        σ = ν√K/(2γ) ≥ C⁻³.

This is the mean −3|A|/2 in note 101 section 2.
It holds for all nonzero A perpendicular to m.

## 6. The contradiction

All sums in this section are over successive mesh
steps and weighted by Δ. On any consecutive block,

    |Σ Δ β W| ≤ C⁻⁵⁵ p.                                            (8)

Indeed (3),(5) give |b̃| ≤ C⁻¹¹⁰ p³. Telescope the
first rate of (6), using |w| ≥ 1/C. Also |DW| ≤ C⁶
by its formula and the bounds after (7). Hence at
every node

    |W| ≤ C⁻²⁰⁰.

To see this take an adjacent block, to either side
that fits, of length between C⁻²⁵⁰ and 2 C⁻²⁵⁰.
The variation of W there is at most 2 C⁻²⁴⁴,
and .9 ≤ β ≤ 1.1. A larger value would contradict
(8) by projection on its direction.

For |c| < 1 set

    r₁ = √(1−c²),      f = (k−cm)/r₁,       g = k × m/r₁,
    i = (m−ck)/r₁,      a₁ = A·f,           b₁ = A·g,
    H₁ = (11−15c²)/4.

The components of W along i,g are −F₀ b₁ and
−c H₁ a₁. If |c| ≥ .95 both multipliers have
absolute value above .5 and |A| ≥ .99. At |c| = 1
use W = −k × A directly. Thus |c| < .95 everywhere.
By the bounds after (7), differentiation of the
frame gives

    |Da₁−c b₁| + |Db₁+c a₁| ≤ C²⁴⁰ p.                            (9)

For example Dk = −c m × k with error at most
C²¹⁰ p by |α−1| ≤ C⁸ p. For fixed m the same
rotation gives Df = −c m × f and Dg = −c m × g
to leading order. Use m × f = −g and m × g = f.
The first two derivatives of the frame as functions
of k,m are bounded by C⁸ when |c| ≤ .96 by the
quotient rule, more than covering the step errors
and the small changes of m in (9).

If at any node |c| ≥ C⁻⁴⁰ then throughout the mesh
it keeps its sign and |c| ≥ C⁻⁴⁰/2 by the Dc bound.
At that node one of |H₁|, |F₀| is at least .4 since
H₁−3F₀ = 2. That same factor stays above .3 in
magnitude. In the first case |a₁| ≤ C⁻¹⁵⁸ throughout
by the bound on W. Then |b₁| ≥ .9 with constant sign
by (9) and the small step size. So Da₁ has fixed sign
and magnitude at least C⁻⁴⁰/4 by (9), impossible over
length 1.9. In the second case |b₁| ≤ C⁻¹⁹⁹ and
the same argument applies to Db₁. Thus

    |c| < C⁻⁴⁰,        |b₁| ≤ C⁻¹⁹⁹,         |a₁| ≥ .9.

The sign of a₁ is fixed. Moreover the sums (8) remain
bounded by C⁻⁵⁰ p if each term is dotted with the
moving i or g. This follows by summation by parts
since |Di|, |Dg| ≤ 1 now, by the frame derivative
bound and the small rates of k,m.

If anywhere |c| ≥ C⁻⁴⁵ p then on the entire mesh it
keeps its sign and at least half this magnitude.
Since H₁ ≥ 2, projection on g in (8) gives a
contradiction. Hence |c| < C⁻⁴⁵ p throughout.
In particular |Dg| ≤ C⁻³⁵ p. Also k is within
C⁻³⁸ of one of ±A/|A| by the bounds on c,b₁.
The Lipschitz bound on J and (6) give

    |Db₁ − σ p a₁| ≤ C⁻²⁰ p.

Indeed (−m × A)·g = a₁. Thus b₁ changes monotonically
with rate of magnitude ≥ C⁻⁴ p. There is a block of
length at least .4 over which b₁ has constant sign
and magnitude at least C⁻⁵ p. Take a block near
one end according to its sign at the middle.
This contradicts (8) projected on i since F₀ ≥ .2.
The proposed binding interval is impossible.

## 7. Consequences for the entire motion

The contradiction shows that on any binding interval
of section 2 the total change of B between any two
points is at most C⁵⁰ p⁵ < η/8, by section 4.

If B₀ ≥ −η on a forever safe orbit, B cannot reach −2η.
Thus the entire future has finite θ. This implies R
tends to infinity since |V| is bounded and |h| is bounded
below, so repeated visits to a bounded set would force
infinite angle. If also B₀ ≤ −η/4 then B ≤ −η/8
forces R ≤ 8K/η, impossible. This proves the first
two claims, since the floor ensures continuation.

When B₀ ≤ −η, a crossing to −η/4 would give a binding
interval from the last −η/2 to −η/4, again impossible.
If the available safe interval is shorter than 40,
use |B′| ≤ 10⁴ K |V|/R⁴ from note 96 (1) with
|V| ≤ 2C², R ≥ H/(4C²). Even over 40 units this
costs less than η/8. Thus B < −η/4 throughout.
Consequently R ≤ 4K/η ≤ C¹²⁵ H³, proving (2).

## 8. Exact examples

Use the masses, units and rows of note 96 section 5.
For integer n = 10¹⁰⁰¹ use P = (6/5)n², the present
η and g = 1 + 5/(16P) + η/2. The bound (2) applies
and the test of note 96 does not. Now use g = 1+η/2
and change only the outer velocity to

    V = (−(1−n²η/2), 1)/n.

Then B₀ = −η/2 + n²η²/8. This gives a strict hit.
For V = (−1,1)/n instead, B₀ = 0 and the test only
excludes STAY. [The exact tests](../../tests/test_b_forced_diameter.py)
check these inputs including the binding comparisons.
No time stepping is used.
