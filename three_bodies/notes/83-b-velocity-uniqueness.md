# 83. At most one surviving velocity on a two-dimensional plane

Fix masses, G, d and positions. Work in centre coordinates
and suppose the mass and binding hypotheses of
[note 80](80-b-triangle-spin.md) hold. Fix the angular
momentum vector and the initial derivative of the second
moment. **At most one velocity** with these data can
keep all distances at least d for all forward time.
This holds in space as well as in the plane. We do not
need to fix the energy within the stated band.

For noncollinear positions the free velocities form a
two-dimensional affine plane before imposing the binding
inequality. In particular on a rational plane of this kind,
a finite test can eliminate all but at most one velocity
of any given bounded height. There is a logarithmic bound
on the physical time needed in scaled units. This leaves
a possible exceptional velocity even as the height grows.

I read notes 79 and 80, [81](81-b-spatial-spin.md) and
[82](82-b-quarter-turn.md). No external paper is used.
The changes of frame, matrix and differential estimates,
finite test and joins to those notes are by hand.

## 1. One frame for the entire future

Use the units and mass norm of note 80. Take the initial
triangle plane as horizontal with normal chosen to have
positive dot product with L. Under survival this is
well-defined. Indeed by notes 81 and 82,

    1−2·10⁻³⁷ ≤ K ≤ 1,      S ≤ 3·10⁻³⁷.

Write e for the spin unit vector. Its projection onto the
initial plane has length less than 2·10⁻¹⁸. The squared
projection times .14 is at most the initial squared mass
norm of the heights along e, since the matrix D of note
82 has least singular value above .99 and the weighted
sum of n nᵀ dominates .15 Id. Hence the chosen normal
differs from e by less than 3·10⁻¹⁸.

Write Y,Z for the projections of Q onto the initial plane
and its normal, with Z identified with a real configuration.
For all time |Z| and |Z′| are less than 10⁻¹⁷. Also

    |Q′ − JQ| ≤ 10⁻¹⁷,

where J is now the quarter turn in this fixed plane,
zero on its normal. This follows from (2) and (3) of
note 81 and the bound just proved on the change of axis.
The projected squared lengths differ from one by at most
2·10⁻³³. Use the horizontal decomposition of note 81,

    Y = exp(iφ)(r ξ + a),      exp(−iφ)Y′ = (u+i v) ξ + c + Ja,

where u = r′, v = r φ′ and a,c are in the real shape
plane orthogonal to ξ and Jξ. By the reconstruction in
note 80 and the velocity bound,

    |a|, |r−1| ≤ 10⁻²⁹,
    |u|, |v−1|, |c| ≤ 10⁻¹⁶.

In particular the combined Euclidean norm of the reduced
state (C,a,c), with C = (r−1,u,v−1,Z,Z′), is below 10⁻¹⁵.
The rotation angle does not enter the reduced equations.

## 2. Stable and unstable velocity components

Let F be the scaled acceleration evaluated at (r ξ+a,Z).
Write F₀,Fₛ,Fᵥ for its common complex, shape and vertical
components. The exact equations are

    r′ = u,      u′ = v²/r + Re F₀,      v′ = −u v/r + Im F₀,
    Z″ = Fᵥ,
    a′ = c − (v/r−1) Ja,
    c′ = Fₛ + a − 2Jc − (v/r−1) Jc.

They follow by differentiating in the moving horizontal axes.
At zero the linear part on shape is A₀ of note 80. The
linear part B on C is the vertical harmonic oscillator
and the system

    R′ = u,       u′ = R + 2V,        V′ = −u

for R = r−1, V = v−1. Indeed horizontal and vertical
derivatives decouple by reflection, and the vertical
acceleration derivative is −Id at equal unit gaps.
We have ‖exp(tB)‖ ≤ 20 for all t since R+V is constant
and R″+R = 2(R+V).

On the negative spectral plane of A₀ write c = T a.
With α,β,Bₛ as in note 80,

    T = −(2α Id−2J)⁻¹ (3Bₛ + (α²+β²) Id),       ‖T‖ ≤ 2.25.

This is the whole graph by the dimension and relation
in note 80 section 3. Change variables to H = c−Ta.
Then the equations read

    C′ = B C + f₀,     a′ = T a + H + f₁,     H′ = U H + f₂,
    U = −2J−T.

Invariance gives the zero linear coefficient of a in
the last equation. The eigenvalues of T and U are
−α ± iβ and α ± iβ respectively by triangularity.
Both ‖exp(tT)‖ and ‖exp(−tU)‖ are at most 10 exp(−t/2)
for t ≥ 0. Indeed remove the real exponential and
use the cosine plus the sine times the remaining matrix
divided by β, with ‖U‖ ≤ 4.25, α < 1, β > .8.

For any two states in the ball |(C,a,c)| ≤ 10⁻¹⁴,
each difference of the nonlinear terms fᵢ has norm
at most

    η max(|ΔC|, |Δa|, |ΔH|),              η = 10⁻⁸.

Here are bounds for the derivative estimate. On the
straight segment the pair lengths exceed .9, and a
pair displacement is at most √10 times the input norm.
The second derivative of the acceleration has norm
below 10⁴, using 24/.9⁴ on each pair, the mass fractions
summing to at most one for each body and the pair norm
on differences. The remaining products and quotients
in the five equations have combined second derivative
norm below 1000 by differentiation with r > .99 and
|v| < 1.01. Subtract the linear part and use the ball
radius. Recovery of (C,a,c) costs at most six times
the maximum norm and formation of f₂ costs at most four.

## 3. Two forward motions

Suppose the reduced coordinates of two motions stay in
that ball for 0 ≤ t ≤ t₁. Assume the same initial positions,
L and second moment derivative. Use the same initial plane
and reference ξ for both. Then Δa(0) = 0, and the initial
normal velocities agree. Indeed the horizontal components
of L determine the two independent vertical velocities
in centre coordinates, since the horizontal positions span
the plane. The same rank calculation shows that fixing L
and the radial derivative leaves two velocity components
free. In the plane simply omit the normal equations.

In the common coordinates the fixed radial and spin
components give

    r Δu = −⟨a,Δc⟩,       r Δv = −⟨Ja,Δc⟩

at time zero. Therefore |ΔC(0)| ≤ |ΔH(0)|. For a time
function W put [W] = sup exp(−t/4)|W(t)| on this interval.
Let N be the maximum of [ΔC], [Δa], [ΔH]. Integrate C,a
forwards and H backwards. The exponential bounds give

    [ΔC] ≤ 20 [ΔH] + 80 η N,
    [Δa] ≤ 20 ([ΔH] + η N),
    [ΔH] ≤ 10 exp(−t₁/4) |ΔH(t₁)| + 40 η N.

For example the backward kernel after weighting is bounded
by 10 exp(−(s−t)/4) for s ≥ t. Thus N ≤ 21 [ΔH], and

    |ΔQ′(0)| ≤ 2 [ΔH] ≤ 10⁻¹⁰ exp(−t₁/4).                       (1)

Here |ΔH(t₁)| ≤ 7·10⁻¹⁴ from the ball. For two survivors
we can take t₁ arbitrarily large, proving uniqueness.

## 4. A finite exclusion test

Fix the positions, masses and units. Rational differences
of velocities relative to body one with denominators at
most D differ, when distinct, by at least D⁻² in some
physical component. Thus distinct scaled centre velocities
are separated by at least √(p d/(GM)) D⁻² in mass norm.
Choose t₁ so (1) is strictly smaller. A sufficiently
large constant plus 8 log D suffices.

For a finite list with the same L and radial derivative
in the binding band, first discard violations of the
necessary input conditions. For each remaining start,
use validated integration up to t₁ with two overlapping
tests. Certify either an exit above reduced norm 10⁻¹⁵
at some time or a whole segment of norm below 10⁻¹⁴.
An exit rules out survival by section 1. One can compute
r, u, v, a and c without unwrapping an angle by dividing
the common complex coordinate by its modulus. This is
regular throughout the ball. If a motion would leave
the chart or become singular it must first pass the
smaller threshold within the chart. For an initial
failure of the chart or the necessary initial bounds
use the strict bounds in section 1 with the same slack.

Refining interval lengths and precision suffices for these
open tests. A strict exit has a finite witness and otherwise
compactness gives slack in the larger ball throughout the
interval. On that ball all forces have bounded derivatives,
so even first-order Taylor steps with a uniform second
derivative bound converge on each fixed time interval by
the usual geometric sum of local errors. Restart from
exact data on refinement. No efficiency claim about that
integration follows from the horizon alone.

By (1) at most one candidate can pass the whole-segment
test. Such a candidate is still undecided. In particular
this does not test whether the velocity of a single
arbitrary rational input equals a surviving one.
