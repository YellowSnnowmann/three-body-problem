# 181. Joining the circular and eccentric launch ranges

Here is a proposed first-leg test with **no eccentricity
restriction** under the tilted transverse hypotheses of
[note 129](129-b-circular-transverse.md). The transition
between [note 130](130-b-near-circles.md) and
[note 180](180-b-moving-masses.md) is the issue.

Use the compact normalized family, velocity box, height
and spin slack of [note 125](125-b-exterior-descent.md),
with fixed unequal inner masses and third mass, all positive
rational, G = 1. Take m = 1 as in note 129, using a fixed
change of units if necessary. Replace the last line of (1)
of note 125 by the three conditions (1) of note 129 in the
frame along q, its transverse velocity and their normal.
Use its slightly tighter upper bound |e × z|² ≤ 3K/32.
Then for some β > 0 in those three conditions, one fixed
clock order suffices at sufficiently large radius. The
answer is a safe return or permanent fast escape.

I read notes 125, [126](126-b-four-derivatives.md),
[127](127-b-even-residue.md), [128](128-b-transverse-launches.md),
129, 130, [131](131-b-clock-certificates.md),
[177](177-b-axis-log.md) and 180. No outside source is used
here. The high frequency calculation, pole comparison and
joins to the descent are by hand. The [polynomial tests](../../tests/test_b_axis_cubic.py)
compare the cubic coefficient with direct Legendre sums
for selected primes and masses. They do not prove the
order count or its dynamical application.

## 1. The arc to exclude

Put H² = (r−A)²+D² = 4 h₊h₋ in the notation of note 177,
taking H nonnegative on real data. If the conclusion fails,
take the diagonal sequence of clock failures in note 126
section 4 with β tending to zero. Each fixed truncation
through order k has value O_k(s^(k+1)) on this sequence.
By note 180 and the power margin of note 131 section 2,
we may suppose H ≤ s^δ for some fixed positive rational δ.
Indeed otherwise some fixed order has a lower bound by a
positive constant times s^(k−2) on a subsequence.

For every fixed ε in (0,1), eventually H > s^(2+ε).
Otherwise on that subsequence the true Kepler eccentricity
is O(s^(2+ε)). In fact z² = 2K+O(s²) from the clock and
A−m = O(s⁴) from physical energy. The eccentricity vector
times m differs from −C by (A−m)q/r and |C| = H.
Thus r tends to m = 1, the speed to one and the inner
spin per unit reduced mass to one. Spin slack gives
r strictly above twice the floor with uniform slack.
Apply note 130 section 5 with exponent ε/2 and note 131
section 2 to contradict the same fixed truncation estimate.
The rotated frame and normalized data have the required
degree and height bounds by fixed operations and roots,
as in those notes. A smaller fixed comparison floor can
also be used for the endpoint estimate, which only needs
the dynamics of the same ascent.

Adjoin H, H/s^δ, (r−A)/H, D/H and s²/H in the descent,
plus the fixed root of s as in note 130 and the directional
reciprocals of note 129. All are bounded or grow by a
subpower, with polynomial clearing denominators and conjugate
bounds as before. The two ratios with denominator H have
sum of squares one. The resulting algebraic arc, s = t^b,
therefore has

    ord_t h₊ = ord_t h₋ = ord_t H = ν,       0 < ν ≤ 2b.            (1)

At zero the binary is circular since r = A = m, D = 0.
Choose axes along the binary as above, so at zero
g_σ = (1,−σ i,0)/2. Write G_σ = Y·g_σ. Both G_σ at
Y = e are units by the projection condition. As in note
129 the outer plane is nondegenerate and 0 ≠ w = e·z,
w² ≠ 3K. Make the same prime field reductions as note
124, keeping all these units and leading coefficients.

## 2. Three possible contributions

Set N_j = 2p+2+3j for fixed positive j. The object now
is the coefficient at degree

    b N_j + μ,       μ = min(3ν, b+ν) ≤ 3b

of p^j J on the arc. We claim this coefficient is integral
at p. After removing −(−A(0))^j i^(−j)/(fm), its reduction
is a sum of jth derivatives along the central flow at the
constant point, with time replaced by σ times time. For
each sign use only the rows attaining the minimum.

    degree above b N_j      function                  multiplier
    3ν                      R²/G_σ³                   nonzero
    b+ν                     B₀(R/G_σ)                 nonzero
    3b                      B₀(1/R)                   unrestricted

Each multiplier is independent of j. Here and below
the list of j can be any fixed finite list, with p large
enough for the whole list. This precision is essential.
Terms at later orders can have more denominator primes
or higher powers of this one.

Use H_a^σ from note 177 for the high frequency input at
order a after the lower normalizations, reserving H
without indices for the eccentricity measurement.
Write U_l = H_(2p+l)^σ. We give the input calculations
first, and count subsequent brackets in section 4.

### The cubic contribution from U₂

Repeat note 127 sections 3 and 4 retaining M_l at every
tide. The extra static tide l = p is zero modulo p
because M_p ≡ M₁ = 0 for fixed rational masses. The
dilation term still vanishes. In the two bracket sums
there is no need for either index to be even. The same
averaging of the two denominators works for every pair.
Put h = h_σ, g = g_σ and x = G_σ/(R h) using the current
entries, and write E_l(x) as in note 127 (5). Removing
h^p R^(−p−1) the sums are

    c²/(2n) Σ_(l=2)^(p−3) M_l M_(p−1−l) E_l(x)
    + c²/(2f) Σ_(l=2)^(p−5) M_l M_(p−3−l) E_(l+1)(x).              (2)

The single twice shifted tide after the same removal
has degree at most two in g/h by P_(p−3) ≡ P₂.
All expressions can be multiplied back before substituting
the arc, so the division by h here is just polynomial
bookkeeping.

The highest power of x in (2) is exactly p−3. In fact
the appendix of note 177 works at general x up to terms
of degree at most two, since Σ E_l(x) = 0, E₀ = −1 and
E₁ has degree two. Thus up to those terms (2) equals

    −c m² Σ_(l=0)^(p−1) ρ^l E_l(x),        ρ = −m₂/m₁.

Use the angular average of note 127 section 5 with
v = 1−cos θ, d = (p−1)/2. The last display is

    c m² ⟨v [(1−ρ)² + 2ρ v (1−x²)]^d⟩.

The coefficient at x^(2d) is zero because ⟨v^(d+1)⟩ = 0
modulo p. That at x^(2d−2) is

    c m² d (1−ρ)² (−2ρ)^(d−1) binom(2d,d)/2^d,

a unit. On restoring the removed factors the leading
term thus has exactly h³, and outer dependence
G_σ^p R^(−2p) R²/G_σ³. The pth powers can be evaluated
at the initial point before the outer derivatives. This
gives the first row of the table.

### The linear contribution from U₀

As in note 177, the first outer derivative of U₀ gains p.
To take j+1 outer derivatives and divide by p, use

    U₀ = −c M_(p−1) h R^(−p) T_(p−1)(Y/R,g).

Only the top angular term has just one factor h since
g² = h². Its coefficient in the Legendre polynomial
is binom(2p−2,p−1)/2^(p−1), divisible by p exactly once.
The moment reduces to m. After cancellation the outer
factor is G_σ^p R^(−2p) R/G_σ. All other terms contain
at least h³, and are integral after the differentiated
expression is divided by p. Indeed P_(p−1) ≡ 1 leaves
only the angular constant, differentiated through R^(−p).
One extra derivative and its factor −A/(σ i) give the
second row.

### The possible contribution at 3b

At this degree only constant entries are needed for a term
starting at N_j+3. For U₂ with j+1 outer derivatives we
must use its value on the circle **before dividing by p**.
The only surviving input on the circle is the static l = p
term. To see this use the degree count of note 177 section
3. At D₀ = p the total angular degree is at most p−1.
On the circle fast phase is an actual rotation, so this
degree cannot carry frequency p. More explicitly assign
one vector index to q,P,C, two to the angular momentum
tensor and zero to the other scalar entries. The inner
bracket table never increases the total number of indices.
The initial number is bounded by the sum of the multipole
indices, using scalar r² for q². Splitting preserves the
bound. Each index has rotation weights of magnitude at
most one. This argument applies before reduction.

At D₀ = p+1 there is just the static tide. Its moment
M_p is divisible by p. After division P_p(x) ≡ x^p,
and the circular frequency coefficient is proportional
to G_σ^p R^(−2p−1). This gives the third row, including
the extra derivative. No assumption on M_p/p modulo p
is needed.

## 3. Bounds for the other inputs

Use the index count above and D₀ of note 177. All estimates
here commute with any fixed number of outer derivatives.

* U₁ has two factors of h even before reduction, from the
  extreme frequency of the once shifted tide p−2. Modulo
  p it has at least p−1 by note 124.
* U₃ is O(t^(2ν)) modulo p. The excess-one possibilities
  vanish by note 177 section 3. At D₀ = p the count gives
  at most p−2 vector indices since O+d₀ is odd, in the
  notation there. To carry frequency σ p all p linear
  entries must be of frequency σ. At least two of them
  are scalar, hence give h.
* U₄ is O(t^ν) modulo p. It suffices to work modulo t^ν,
  where the binary is circular, even if the radius varies.
  Indeed D = 0 and r = A imply u² = 1 and C = 0 there,
  so q and P have equal square and are orthogonal. The
  rotation argument still holds over this truncated ring.
  At D₀ = p the index count is too small. At D₀ = p+2
  the static p+1 tide is even, hence has no frequency p
  on the circle. At D₀ = p+1 we need O+d₀ = 0 to have
  enough indices. This leaves a dilation of the p tide,
  killed by M_p, or one inner bracket of static leaves
  with total index p. In a pair of tides one index is
  greater than (p−1)/2 and less than p. Its Legendre
  polynomial reduces to one of strictly lower degree by
  note 127. This reduces the index bound before the bracket
  since q² = r². A pure Z₂ leaf would require a generator
  of order 2p+2, absent from the lower steps.
* U₅ vanishes at the circular point modulo p. For D₀ ≤ p+1
  the sum of indices D₀−1−O−d₀ is less than p by parity
  of O+d₀. At D₀ = p+2 a single shift of the p tide is
  killed by M_p. An outer bracket is zero for static
  tides and unavailable with Z₂ as in note 177.

## 4. Check the denominator count after substitution

Use the linear high order recurrence of note 126 through
2p+5+3j. Count from 2p+3j, so the maximum extra cost
is five. Each uncancelled bracket costs at least three
and j of them are needed. The basic one is outer Z₂.
An inner Z₂ or Z₄ cancels its division and costs two
or four extra. Outer Z₄ costs two extra. All three carry
B. The next possibilities are inner and outer Z₆,
costing three and four extra. There is no Z₃ or Z₅.
A further uncancelled division costs at least three
extra. Lower inverse steps up to this precision can
only use the preliminary dilation from extra cost two
or the outer shift from three. The dilation has a factor
B and the shift differentiates only outer variables.
In using this count a term with fewer than j uncancelled
divisions vanishes modulo p. As usual all factorials and
low frequency divisions are units for large p.

Here are the checks for the small remaining budgets, to
account for possible losses of factors vanishing at the
circle.

* For U₀, the first uncancelled bracket differentiating
  the pth powers loses a p. Preceding cancelled inner
  brackets simply give factors of B or B², killed by the
  basic outer derivative. More precisely B₀ acts only on
  U₀ in their product. A first inner Z₆ after a cancelled
  bracket could differentiate that product, but at total
  extra cost five only inner Z₂ can have preceded it,
  and the inner bracket leaves B fixed. A first outer Z₆
  after such a bracket already costs six extra. Thus the
  only way to keep j powers is j+1 basic brackets with
  at most two extra orders left. With no further cost
  this is the linear term. Spending two more introduces
  B, zero at the radial-energy point z² = 2K. This last
  check needs only the constant point, even for the inverse
  dilation acting on the divided expression.
* U₁ has four extra orders available. With j divisions
  at most one inner differentiation other than frequency
  operations or one inverse dilation can occur, or two
  dilations at the very last order. The factor h^(p−1)
  after reduction suffices throughout. With j+1 divisions
  only basic brackets fit. The unreduced h² factor puts
  this term at least at degree 2b+2ν above b N_j, beyond
  μ. In particular a possible denominator here does not
  affect the coefficient under study.
* U₂ has three orders available. Two extra orders can
  introduce B or an inverse dilation. Even differentiating
  once leaves the cubic term of order at least 2ν, and
  2b+2ν > μ. At three extra orders an inner Z₆ or the
  inverse shift still leaves zero at the circle modulo p.
  In fact the formula in section 2 is divisible by h³
  as a polynomial on physical entries, so one inner
  differentiation is harmless. The j+1 basic brackets
  were computed on the exact constant circle in section 2.
* U₃ with basic brackets has degree at least b+2ν above
  b N_j, greater than μ. Spending the remaining two
  orders gives a factor B at the constant point, also
  for the inverse dilation. U₄ has at most one spare order
  and 2b+ν > μ. U₅ has none and section 3 applies.

These checks show that before taking the coefficient
there is no need to reduce any nonintegral fraction
modulo p. They prove the table in section 2.

## 5. The three functions are independent

Use the parabolic chart of note 128 section 3. Restore the
two signs of time. On either branch there is a critical
time absent on the other because w(3K−w²) ≠ 0. At such
a time the other branch is meromorphic, hence has only
even powers of the square root of the time difference.
Continue to the critical sheet of the selected branch as
in note 129. In its parameter u near u₀ = ±i, write
v = u−u₀. Up to nonzero factors,

    R = v (1+v/(2u₀)),       time difference = v² (1+v/(3u₀)).

Here G_σ is a quadratic of the form a(1−u²)+b₁ u,
nonzero as a polynomial. If it vanishes at u₀ it has
a double zero by substitution. But a zero would mean the
nonzero null vector Y at u₀ is perpendicular to g_σ.
Since g_σ is also null, they would be proportional in
three dimensions. Indeed a two-dimensional totally
isotropic plane cannot fit in its orthogonal complement.
Then Y₃ = 0, excluded by the tilt hypothesis as in note
129 section 5.

Thus G_σ ≠ 0 there. B₀(1/R) has a cubic pole in the
square root, and B₀(R/G_σ) a simple pole. The remaining
function R²/G_σ³ is regular with nonzero odd coefficient.
Indeed G_σ′/G_σ = −u₀ at u₀, and the logarithmic derivative
of (R²/G_σ³)/(time difference) in v at zero is

    1/u₀ − 1/(3u₀) + 3u₀ = 7u₀/3.

Comparing odd powers therefore forces all three coefficients
to vanish, first on this branch and then on the other.
This gives independence modulo constants. As in note 130
a finite set of derivative rows has full rank and keeps it
after reduction at sufficiently large selected primes.
But at least one of the first two rows of the table must
occur, with nonzero coefficient. This contradicts the arc
of ties and completes the proposed argument.

The result does not cover equal masses at a circular limit
or a vanishing tilt in this transition range. In particular
on distant visits with bounded outer angular momentum
|e × z| = O(s), so this last extension does not by itself
remove the eccentricity requirement in note 178.
