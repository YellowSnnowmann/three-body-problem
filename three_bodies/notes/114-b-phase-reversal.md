# 114. Reversing the exit with the phase

Fix the launch of [note 113](113-b-euler-phase.md). For
**every rational** 0 < e ≤ 10⁻⁶⁰ there is a computable
rational slope s depending only on e with the following
property. Use any rational 0 < h ≤ 10⁻¹².

* At t = 1/2 there is permanent escape without a hit.
* At t = 1 there is a strict hit.

The three unequal masses, negative energy, angular momentum,
slope and parameter h agree. The positions and the scale of
the velocity perturbation vary with the phase as prescribed
in note 113. All data are rational. The test in section 5
of that note is inconclusive at both phases. Here a quadratic
test works with no lower bound on h. We also get a real
bounded solution at an intermediate phase, with nonzero
shape velocity. Rationality of such a phase is open.

I read the projector in [note 65](65-b-euler-exit.md), the
vertical coefficient of [note 66](66-b-euler-space.md),
the radial frame equations in [note 67](67-b-euler-cone.md),
the cutoff graph in [note 68](68-b-stay-graph.md), the
analytic bounds of [note 70](70-b-critical-series.md),
the quadratic force of [note 72](72-b-growing-series.md)
and note 113. No outside source is used.
[Chemlean](../b_euler_phase_jet.chem.py) checks the scalar
expansion. The projection, integral, error estimates and
interpretation of the exits are hand joins.
[The solver](../b_euler_resolvent.py), [test of the sign](../b_euler_phase_jet.py)
and [checks](../../tests/test_b_euler_phase_jet.py) use
exact rational and quartic arithmetic.

## 1. The correction

Work on the full explicit range of note 113 section 5 for
now. Keep its symbols P = e sin θ, a = η h²(1+s²), growing
row l, nongrowing projection Π, initial state Y, signed
difference A₀ and cutoff graph G. Use the six planar variables
(d,Pᵣ,x,y,p,q) with d = r−1. Pᵣ is the actual common radial
velocity, initially P (1−a)/(1+a). The linear field A is
the unit oscillator in the first two variables and the
matrix A_D of note 65 on the last four. All vertical variables
stay zero also for the cutoff graph trajectories with planar
nongrowing data. Reflection fixes the data and commutes with
the cutoff equations, so this follows by uniqueness in the
integral equation of note 68.

Write N for the cutoff nonlinearity and N₂ for its quadratic
part. Only the last four entries of N₂ enter l N₂. In order
they are

    −2d y,
     2d x,
    −6D d x + β(−3x²+3y²/2) − 2d q,
     3D d y + 3β x y + 2d p.

Indeed the radial shape accelerations before accounting for
rotation have the quadratic terms of note 72 section 4 with
common displacement (d,0) and no vertical variables. The
angular speed in the radial frame is 1−2d to first order.
Substitute in note 67 section 3. The constant β is the
signed shape square coefficient there taken from note 66,
10133399396/2613876075.

Solve for a homogeneous quadratic W of six variables by

    λ W(z) − DW(z)[A z] = l N₂(z).                                (1)

The eigenvalues of differentiation along A on quadratics
are sums of two members of ±i, ±λ, ±iω. None equals λ.
Thus the 21 by 21 linear system is invertible. We keep
each product zᵢ zⱼ only once with i ≤ j. On c = Π Y the
linear orbit Z(u) = exp(u A)c is bounded for u ≥ 0. By
differentiating exp(−λu) W(Z(u)) we get

    W(c) = ∫₀^∞ exp(−λu) l N₂(Z(u)) du.

The common oscillator alone has no forcing here, so W is
zero on that plane. The main estimate is

    |A₀ − l Y − W(c)| ≤ 10⁴⁰ e² P h.                             (2)

The factor Ph on the right matters for starts almost
indistinguishable from an Euler orbit. The error in a plain
quadratic expansion at the circular solution need not give
this factor.

## 2. Comparing with the common motion before taking the error

Use maximum norms. The global derivative estimates needed are

    |DN(X)| ≤ 10⁸ |X|,           |DN₂(X)| ≤ 10¹¹ |X|,
    |D(N−N₂)(X)| ≤ 10²⁹ |X|².                                    (3)

The first is in note 113. For the second use the coefficient
bound of note 70 section 1. The degree j part of the derivative
costs at most 1000 j 6000ʲ |X|^(j−1) by counting ordered
monomials, with j = 2 here. Up to radius 10⁻¹⁷ the cutoff
is one and summing this bound from j = 3 gives the third
inequality. Above that radius use the first two estimates.

Compare the cutoff graph trajectories X,X₀ with nongrowing
data c,c₀, where c₀ is for h = 0 at fixed e,t. Use Z,Z₀
for the two linear trajectories. A prefix Δ denotes the
difference of the two quantities. For a path T use
‖T‖ᵦ = sup_(u≥0) exp(−b u) |T(u)|. By note 113 section 5
and the same linear bounds,

    ‖X‖_.1, ‖X₀‖_.1, ‖Z‖_.1, ‖Z₀‖_.1 ≤ 303 e,
    ‖ΔX‖_.1, ‖ΔZ‖_.1 ≤ 5656 Ph.

The paths X do not start at the proposed launches unless
those launches are on the graph. They are used to evaluate
the function G. By the integral equation X−Z = K N(X)
of note 68 and |K| < 1100 at weight .2, (3) gives

    ‖X−Z‖_.2, ‖X₀−Z₀‖_.2 ≤ 2·10¹⁶ e²,
    ‖Δ(X−Z)‖_.2 ≤ 2·10¹⁷ e Ph.

For example the second coefficient is bounded by
1100·10⁸·303·5656. It follows that

    ‖Δ(N(X)−N₂(Z))‖_.3 ≤ 10³⁸ e² Ph.

Indeed the remainder N−N₂ costs 10²⁹·303²·5656 by integration
on a segment. For N₂(X)−N₂(Z) use the derivative at the
midpoint applied to X−Z, exact for a quadratic. Differencing
this product costs at most
10¹¹ (303·2·10¹⁷ + 5656·2·10¹⁶). The sum fits the bound.

Finally −G(c) is the integral above with N(X(u)) in place
of N₂(Z(u)), by note 68. Both integrals vanish for the
common motion at h = 0. Thus the difference estimate bounds
their error by 13·10³⁸ e² Ph/(λ−.3), proving (2). In
particular the sign test in `quadratic_exit` follows by
dividing by the positive factor Ph.

## 3. One slope, two signs

Use 0 < e ≤ 10⁻⁶⁰, 0 < h ≤ 10⁻¹² and put

    s₀ = −2λ/(λ²+D−1).

This lies strictly between −1 and 0. Choose s by bisection
in this interval, keeping the lower endpoint when the width
first reaches e² or less. This gives 0 ≤ s₀−s ≤ e².
All comparisons use note 65's quartic root. Therefore
|l Y|/(Ph) ≤ e² by the formula for b in note 113.

Let B(y,z) = W(y+z)−W(y)−W(z). The following exact checks
are in the test file. The sum of absolute coefficients of
W is below 100. Put z₀ = (0,0,0,0,2s₀,2) in the order
of section 1. With e₁,e₂ the two common coordinate vectors,

    .258 < B(−e₁,z₀) < .259,
    −.116 < B(e₂,z₀) < −.115.                                    (4)

To use these constants put c = e y + Ph z where y consists
of the two initial common entries divided by e and zero
shape. The vector z is Π applied to zero common entries
and shape (0,0,2s,2)/(1+a). Write

    y₀ = −cos θ e₁ + sin θ e₂.

Then |y| ≤ 2, |y−y₀| ≤ 2e + 2a, |z| ≤ 56 and
|z−z₀| ≤ 28(e²+a), since Π fixes z₀. The latter follows
from the choice of s₀. The coefficient bound gives
|W(z)| ≤ 100 |z|² and |B(y,z)| ≤ 200 |y| |z|. Hence

    W(c)/(e Ph) = B(y,z) + h sin θ W(z),
    |W(c)/(e Ph) − B(y₀,z₀)| < 10⁻⁶.

Indeed bound the mixed error by
200 ((2e+2a)·56 + 28(e²+a)) and the last term by
10⁻¹²·100·56². By (2) the other errors after this division
sum to at most e + 10⁴⁰ e. For t = 1/2 use cosine 3/5,
sine 4/5. For t = 1 use cosine zero, sine one. Thus (4)
implies respectively

    A₀/(e Ph) > .06,             A₀/(e Ph) < −.11.

This proves the two exits. Continuity and the classification
in note 68 give at least one intermediate phase with all
distances bounded above and strictly clear of the hit floor
for all forward time. Equality with such a phase for rational
data is still a decision problem.

The direct examples in the tests use e = 10⁻⁶⁰ with
h = 10⁻¹² and 10⁻¹⁰⁰⁰. They check both the failure of the
first-order test and the opposite second-order verdicts at
the two phases. Neither the examples nor the proof classify
the original 195 draws.
