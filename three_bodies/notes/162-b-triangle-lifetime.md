# 162. How long a near miss of the velocity graph can last

For a planar triangle with a little room above the floor,
there is a range where the initial velocity error alone
determines survival. A nonzero error also gives upper and
lower bounds for the time of the first strict violation.
Both estimates are logarithmic in the inverse error with
the same leading rate as the launch approaches the circle.
No bound on the input height or on the elapsed time is needed.

I read [notes 133](133-b-shape-lines.md),
[136](136-b-elliptic-shape.md), [159](159-b-triangle-margin.md),
[160](160-b-triangle-graph.md) and [161](161-b-triangle-series.md).
No external paper is used. The dynamical argument, including
the comparison with the shortest side, is by hand.
[Python](../b_triangle_lifetime.py) checks sufficient launch
conditions and computes rational enclosures for the two bounds.
It uses [logarithm bounds](../b_triangle_log.py) and the
velocity residual of note 161. These calculations do not
check the analytic argument.

## 1. A time estimate

Use the mass band of note 133, the units of note 136, positive
common angular momentum h and the coordinates of note 160.
Here c = (X,Y), θ is the increase in common angle, and

    a = h(0)²−1,     d = p−g(c,w),      D = |d|.

The letter d denotes a velocity difference in this note.
The distance floor is one. Suppose

    0 < a ≤ 10⁻³⁵,       |c(0)| ≤ a/4,      |w(0)| ≤ .11 a,
    D(0) ≤ a.                                                (1)

If D(0) = 0, every side stays strictly above one and the
diameter stays bounded. Otherwise, let τ be the infimum of
scaled physical times at which some side is strictly below
one. Set λ = 2 · 10²¹ a, and use α from note 159. Then

    (1−10a) max(0, log(a/(160 D(0)))) / (α+λ)
       ≤ τ ≤ (1+10a) log(160 a/D(0)) / (α−λ).                    (2)

Thus for fixed m > 1 and D(0) between two positive fixed
multiples of aᵐ, as a tends to zero,

    τ = ((m−1)/α) log(1/a) + O(1).                              (3)

In (2) the loss in the exponent matters for very small D(0).
The argument never discards a term of order a times an
unbounded length of time.

## 2. An exact equation transverse to the graph

Put H = g−Tw, J the positive quarter turn, V = −2J−T.
Use primes for derivatives in θ. Subtract the graph
tangency equation from the p equation of note 136 at the
same c,w. The c equation does not involve p, and the p
equation is affine in p. Thus

    w′ = T w + H + d,
    d′ = V d + E d,      E = −I Id/(1+X) − ∂w H.                (4)

Here I is the imaginary common acceleration of note 160.
Tangency holds on a neighbourhood of zero by that note and
hence throughout the smaller balls used here by analyticity.

Work up to D = 100 a, provisionally with

    |c| < a/2,       |w| < 1000 a,      |h²−(1+a)| < a/4.       (5)

Write R = 1000 a. By note 161 equation (1) with n = 1,

    |H| ≤ 2 · 10¹⁶ R |w|,     ‖∂w H‖ ≤ 8 · 10¹⁶ R.

For the derivative use the same bound on the complex ball
of radius 2R and Cauchy's estimate on lines of radius R.
Note 160 gives |I| ≤ 1000 |w|². Hence ‖E‖ ≤ 10²¹ a.

By note 159 the norm of exp(Ts) is at most 1.6 exp(−αs)
for either sign of s, and −V = Tᵀ. Applying variation of
constants and Gronwall in both directions gives, for s ≤ t
in the angle variable,

    D(t) ≤ 1.6 exp((α+λ)(t−s)) D(s),
    D(s) ≤ 1.6 exp(−(α−λ)(t−s)) D(t).                            (6)

The same argument for the first equation of (4), using
the bound for H, gives

    |w(t)| ≤ 1.6 exp(−.56 t) |w(0)|
             + ∫₀ᵗ 1.6 exp(−.56(t−s)) D(s) ds
           ≤ .176 a exp(−.56 t) + 3 D(t).                      (7)

Indeed α > .574 and the integral costs at most
1.6²/(2 · .56) times D(t) by (6).

## 3. Control independent of how long the orbit waits

In particular |w| < 301 a. For every t in this segment,

    ∫₀ᵗ |w(s)|² ds ≤ 5 · 10⁵ a².

Square (7) using twice the sum of squares and use the
second inequality of (6) from the endpoint with D(t) ≤ 100 a.
In note 160 we have |c′−Jc| ≤ 10⁴ |w|² and
|(h²)′| = |2h² I/(1+X)| ≤ 10⁴ |w|². Consequently

    |c| ≤ a/4 + 5 · 10⁹ a²,    |h²−(1+a)| ≤ 5 · 10⁹ a².

This strictly improves (5). The equations are smooth on
the resulting closed range, all pair lengths are above .9
and h remains positive. Thus continuation is possible until
D reaches 100 a, or forever if that never happens. In
particular throughout the segment

    1+.73 a < r = h²/(1+X) < 1+1.27 a,
    1−10 a < dt_physical/dθ = r²/h < 1+10 a.

If D ≤ a/100, (7) gives |w| ≤ .206 a. Each side length is
at least r(1−√10 |w|) > 1 by the pair weights. This proves
the zero-error result using (6). When D(0) > 0, (6) forces
the endpoint D = 100 a in finite angle. The first inequality
of (6) bounds the earliest possible attainment of a/100,
which gives the lower bound in (2).

## 4. Why the growing velocity must shorten a side

The upper bound needs a lower bound on shape. Define

    K = ∫₀^∞ exp(Ts) exp(−Vs) ds.

The integrand is a matrix times its transpose since −V = Tᵀ.
The exponential bound and the same bound for the inverse
give, as quadratic forms,

    .27 Id < K < 3 Id.

Indeed its eigenvalues lie between 1/(2α · 1.6²) and
1.6²/(2α), using .574 < α ≤ 1/√2. Differentiating the
integrand gives T K − K V = −Id. Therefore W = w−K d obeys

    W′ = T W + H − K E d.

The forcing has norm below 10²⁴ a² by (4) and (5).
Since |W(0)| ≤ 3.11 a, the bound on exp(Ts) gives
|W| ≤ 1.6 · 3.11 a + 3 · 10²⁴ a² < 5 a.
At D = 100 a we now have |w| > 22 a. The shortest side
by the linear side estimate of note 159 section 4 is at most

    r − .14 r |w| + 20 r² |w|² < 1.

This uses only the side geometry in that section. The orbit
is allowed to continue through the floor for this argument.
The second inequality in (6) bounds the angle at D = 100 a
from above, proving the other half of (2).

## 5. Rational starts and reproducible bounds

For the Python test also impose the domain of note 158.
After its initial screen use the intervals of note 161.
Take the sum of absolute upper bounds for each vector norm,
and the largest component distance from zero for a lower
bound on D(0). The time routine checks (1) by interval comparison and
uses the smaller range 0 < D(0) ≤ a/100 to target late hits. If any check fails the time
test returns `None`. This says nothing about other tests.

For the logarithm, divide the argument by a power of two
to reach [1,2] and round outwards on the grid of step 2⁻⁸⁰.
For 1 ≤ y ≤ 2 set u = (y−1)/(y+1). Integrating the geometric
series gives log y = 2 Σ u^(2j+1)/(2j+1) for j ≥ 0.
After 16 terms the remainder lies between zero and
2 u³³/(33(1−u²)). Apply this also at two.

[The time tests](../../tests/test_b_triangle_lifetime.py)
give the following strict outer bounds by rational comparison.

| Launch | Lower | Upper |
| --- | ---: | ---: |
| Equal masses in note 161 | 129 | 144 |
| Masses 1,2,3 with m = 2 | 130 | 146 |
| Masses 1,2,3 with m = 3 | 267 | 285 |

[The asymmetric examples](../../tests/test_b_triangle_delayed.py)
take G = 1/6, floor one, A = 10⁻⁴¹, Z = 1+A,
Ż = (A/10+i)/√(1+A), w = A/20 and p equal to the graph
through degree m+1 at c = (0,A/10) plus Aᵐ in the first
direction. Use
Z(ξ+η w) and Ż(ξ+η w)+η p/√(1+A) for the sides and their
velocities. Use midpoints of the 1000-bit interval results
for the two differences from body zero. All tests start
again from those exact rational rows. In particular they
do not assume the rounding preserved any invariant.
Both pass the older classifier and seven time steps.
The tests also keep the variants with zero initial radial
speed, setting Y to zero as well. In both of those the
earlier test already detects K > 1. All four require order
m for the series test with its current tail estimate.

More generally fix any masses in the band and any integer
m ≥ 2. For A tending to zero use the same real construction
in scaled units with the exact g and round the raw relative
entries to within A^(m+1). The coordinates and g have bounded
first derivatives there. Hence a = A + O(A^(m+1)) and
D(0) = Aᵐ + O(A^(m+1)), with (1) for all small A.
The binding parameter is δ = A + O(A²). Indeed the common
circular orbit alone gives 1−1/(1+A), radial speed contributes
only at second order, the shape velocity
is orthogonal to the common component, and the first
variation of the potential in shape vanishes by the
equilateral force. Rounding changes δ by O(A^(m+1)).
Thus (3) occurs at negative energy on rational data for
every such m. For A = 1/N a common grid of denominator
N^(m+1) suffices. Keeping the graph exactly on rational
data, or deciding its equality there, remains open.
