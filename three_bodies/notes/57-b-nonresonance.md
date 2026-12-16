# 57. An infinite test on a velocity curve

We now obtain an **all-time** conclusion, at the price of
excluding small intervals of parameters at infinitely many
scales. The parameters are tested at the original launch.
They select the actual trajectory, with no adjustment of
its initial state. We use the estimates of
[notes 55](55-b-resonant-drift.md) and
[56](56-b-resonance.md). Our proof does not require an
invariant torus theorem.

For curves satisfying the conditions below, at size scale S,
the element bounds of [note 53](53-b-nested-time.md) hold
forever in both directions outside a set of real parameters
of length at most

    C exp(−c S^(3/2)).

In addition, for **fixed** sufficiently large S and every
sufficiently large integer Q, all but at most

    C exp(−c S^(3/2)) Q²

reduced fractions of denominator at most Q in the parameter
interval satisfy the same bounds for times

    |time| ≤ exp(Q^(1/40)).

The second assertion counts fractions directly. It does not
follow from the first measure bound. The threshold on Q can
depend on S. The fractions missed at one height can include
all those with a much smaller height. In particular this is
no proof that a single rational parameter passes the infinite
test. [Note 58](58-b-velocity-curve.md) supplies a rational
curve with the required geometry.

I read the averaging, coordinate and Fourier arguments of
[notes 52](52-b-averaging.md), 53, 55 and 56. The analytic
bounds, interval count, changes of variables and joins to the
physical orbit are by hand. No external paper is used.
[b_nonresonance](../b_nonresonance.totum.py) checks scalar
identities and exponent budgets. These checks do not locate
a physical launch on the infinite intersection.

## 1. Hypotheses on the curve

Use (3) of note 55, with ε = S^(−1/2), on fixed compact
noncircular, nonradial planar ranges. Use the same masses
and the same total angular momentum along the curve for
each ε. In the reduced canonical coordinates write the
Hamiltonian as h₀(I)+D₀(I,θ) and put Ω = ∇h₀. Here
I = (L,P/ε,U). The first component of Ω has a uniform
positive lower bound. We have fixed complex margins and

    |D₀| ≤ C exp(−λ/ε³).

Take a launch curve with real parameter t in a fixed compact
interval of positive length. Assume its scaled actions
(L,P,U) and local lifts of its angles have uniformly bounded
first three derivatives in t. Assume also that the plane curve

    W₀(t) = (Ω₂/(ε³ Ω₁), Ω₃/(ε⁶ Ω₁))

at these launches has uniformly bounded first three derivatives
and |det(W₀′,W₀″)| bounded below by a positive constant.
Shrinking the parameter interval by a fixed amount is allowed
when **constructing** a curve to which the result applies.

These are hypotheses on the original points after the
specified coordinate changes of note 55. Bounds before those
changes suffice when the changes converge with derivatives
and the limiting determinant is nonzero, as in note 58.

## 2. An analytic step without short resonances

Let

    K₀ = floor(exp(λ/(2000 ε³))),       Kⱼ₊₁ = Kⱼ².

At stage j put K = Kⱼ, r = K⁻⁴⁴. Work near the current
coordinates of a launch with Hamiltonian hⱼ + Dⱼ, using a
complex action polydisc of radius r and an angle strip of
width sⱼ = s(1+2^(−j)) for fixed small s > 0. We assume

    |Dⱼ| ≤ K⁻¹⁰⁰⁰,       hⱼ = hⱼ(I).

Keep the launch only if, at its current action p,

    |k·∇hⱼ(p)| ≥ K⁻⁴⁰   for 0 < |k|₁ ≤ K,   k integral.        (1)

The first step starts inside fixed domains. As shown below,
the derivatives of hⱼ through order four are bounded by fixed
constants, with Ω₁ still bounded below. Thus the complex
divisors on the polydisc are at least K⁻⁴¹, since their
change is O(Kr).

Here are the modifications to note 56. Take V = 0 and
N = floor(√K) steps, keeping hⱼ fixed during all N steps.
Spend a total normalized width

    dⱼ = 2^(−j−3),      δ = dⱼ/N

in the notation U(a) there. This loses less than sⱼ−sⱼ₊₁
in strip width and at most r/8 in action radius. There
is a further angular margin of at least s dⱼ for the next
stage. For all large K₀, uniformly in j, δ⁻¹ ≤ K^(3/5)
since K rises by squaring.

With current remainder bound m the generator has norm
≤ 27 K⁴⁴ m from the divisor and low mode count. Its time-one
displacement in units r,sⱼ is bounded by C K⁸⁸ m/δ ≤ K⁹⁰ m.
On a loss δ the change of any bounded analytic function is
at most K⁹² m times its norm, by the same Cauchy and flow
argument. The omitted Fourier tail is bounded by

    C δ⁻³ exp(−sδK/2) m ≤ m/4.

The terms retained at zero index are independent of the
angles, with total norm at most 2 K⁻¹⁰⁰⁰ if m halves at
every step. The estimate for the new remainder in note 56
is now bounded by

    m/4 + K⁹² m (2 K⁻¹⁰⁰⁰ + m + 27 K³ m) ≤ m/2.

This closes the induction. Add the retained terms to hⱼ.
The resulting hⱼ₊₁ and Dⱼ₊₁ satisfy

    |hⱼ₊₁−hⱼ| ≤ 2 K⁻¹⁰⁰⁰,
    |Dⱼ₊₁| ≤ K⁻¹⁰⁰⁰ 2^(−N) ≤ (K²)⁻¹⁰⁰⁰.

The changes of coordinates and their inverses differ from
identity by at most C K⁻⁹¹⁰ in ordinary coordinates on
action radius 3r/4 and strip width sⱼ₊₁. Partial inverse
compositions fit by summing the displacement bounds.
The new launch is the inverse image of the old one. Its
polydisc of radius (K²)⁻⁴⁴ fits inside that 3r/4 radius.
Thus the domains suffice for another step.

There are two useful details about differentiating the
construction.

* On radius r/2, Cauchy's estimate through four derivatives
  costs at most C r⁻⁴. Thus hⱼ₊₁−hⱼ has derivatives there
  bounded by K⁻⁸⁰⁰ through order four. The maps minus
  identity have derivatives through order three bounded by
  K⁻⁷⁰⁰ there on a fixed narrower angle strip, including
  the real torus. The geometric sums give the uniform
  bounds on hⱼ used above, by induction on the nested
  domains.
* At one stage all the formulas on a surviving parameter
  interval are the same local analytic formulas. They use
  the same Fourier indices, divisors, widths and number of
  compositions. The polydisc centre only selects where
  these formulas are estimated. In overlapping sufficiently
  small neighbourhoods along the curve they agree, by
  uniqueness of the flows and the preceding formulas. Thus
  derivatives along each retained interval are given by
  ordinary composition. One can also fix any one launch and
  do a finite prefix on its successive complex domains,
  evaluating the same maps on nearby initial data. Strict
  domain margins allow this even at an endpoint of a
  retained interval.

In particular the launch derivatives in canonical coordinates
remain O(ε⁻¹) through order three on each piece. Indeed, at
each step their increments are at most C K⁻⁷⁰⁰ times the
cube of one plus the current derivative bound, so the sum
fits inside twice an initial bound. Define Wⱼ as in section
1 using hⱼ and the current launch. On retained intervals

    ‖Wⱼ₊₁−Wⱼ‖ in C³ ≤ K⁻⁶⁰⁰.                                 (2)

For this comparison through the third derivative one needs
order five of hⱼ to evaluate its fourth derivatives at
slightly different actions. These too are bounded uniformly,
by the same Cauchy estimate with r⁻⁵ on the increments,
which costs only K²²⁰. The factors in the chain rule and
the scaling of Wⱼ cost at most fixed powers of ε⁻¹, absorbed
in (2). Local lifts of angles suffice throughout. This
proves the uniform derivative and determinant bounds for
all Wⱼ on their respective intervals.

## 3. Passing a stage controls a whole time interval

At the end of stage j all the angle dependence is in
Dⱼ₊₁. On real points within r/2 of the stage centre its
angle derivatives are bounded by C K⁻¹⁰⁰⁰ 2^(−N), by the
fixed strip margin to the real torus. Thus for

    |time| ≤ exp(K^(1/4))

the action displacement in these last coordinates stays
below K⁻²⁰⁰. This prevents a first exit through r/2 since
the initial displacement is at most C K⁻⁹¹⁰. Transforming
back to stage zero adds at most 2C Σᵢ≤ⱼ Kᵢ⁻⁹¹⁰ in displacement
by the endpoint estimates. All preceding maps are defined
there by nesting. The solution in the last chart maps to
the true orbit by canonicity and uniqueness.

The resulting change of the three actions of note 55 is
smaller than every fixed power of ε. As in section 6 there,
this gives all the physical bounds of note 53 on the stated
interval. The constants do not grow with j. A point passing
every stage therefore satisfies these bounds **forever**.
No limiting interchange of time and coordinate changes is
needed. One may use a separate finite chart for each time.

## 4. How much is discarded

Work on one interval reaching stage j. Normalize a nonzero
short k by putting

    (a,b,c) = (k₁, ε³ k₂, ε⁶ k₃) / |(k₁, ε³ k₂, ε⁶ k₃)|,
    F(t) = a + (b,c)·Wⱼ(t).

Failure of (1) for this k implies

    |F| ≤ C ε⁻⁶ K⁻⁴⁰ ≤ K⁻³⁸.

We discard this **whole** closed sublevel set, using the
last threshold, even if it removes extra points. At every
t, at least one of |F|, |F′|, |F″| has a uniform positive
lower bound. Indeed the matrix of these three linear forms
on (a,b,c) has determinant det(Wⱼ′,Wⱼ″), and its entries
are bounded. All three functions have bounded derivative.
Divide the original parameter interval into a fixed number
of pieces sufficiently short that on each intersection with
the present interval one of the three lower bounds persists,
with half the constant.

If the bound is on F the sublevel set is empty. If on F′
it has length O(K⁻³⁸) and is one interval. If on F″ the
first derivative is strictly monotone, so at most two
intervals occur. Each has length O(K⁻¹⁹). Indeed if the
second derivative is at least b₀ > 0 in absolute value,
the absolute second difference at two endpoints and their
midpoint is at least b₀ times the squared length divided
by four, and at most 4 K⁻³⁸. Use limits for open endpoints.

Consequently, per incoming interval the discarded pieces
and the surviving components each number at most C K³.
The discarded pieces can each be covered by intervals of
length at most C K⁻¹⁹. At stage j, including all ancestors,
the number of such intervals is at most

    C^(j+1) (K₀ ... Kⱼ)³ ≤ Kⱼ⁷

for K₀ sufficiently large, since the product is less than
Kⱼ². The total discarded length is at most C Σ Kⱼ⁻¹²
which is O(K₀⁻¹²). This proves the real measure assertion.

## 5. Fractions

Take Q so large that K₀ ≤ Q^(1/5) and stop at the last j
with Kⱼ ≤ Q^(1/5). Then Kⱼ > Q^(1/10), since Kⱼ₊₁ = Kⱼ².
Every remaining parameter has passed through this stage,
giving the stated time by section 3.

Distinct reduced fractions with denominator at most Q
are separated by at least Q⁻² by cross multiplication.
Hence the number removed is at most

    C Q² K₀⁻¹² + Σᵢ≤ⱼ Kᵢ⁷ ≤ C Q² K₀⁻¹² + 2 Q^(7/5).

For each sufficiently large S, increasing Q absorbs the
last term into the first. This gives the asserted count
with c > 0 independent of S. For example it applies to all
Q ≥ K₀²⁰ after increasing the uniform constant.

The count concerns the **launch parameter** denominator.
To deduce a velocity height one must substitute into the
actual parametrization. Rationality cannot be inferred from
the positive measure of the limiting set, and success
through finitely many stages does not prove infinite success.
