# 186. From one rational launch to all later returns

This is a proposed consequence of the shrinking intervals
of [note 185](185-b-shrinking-band.md). In a restricted
family one can use the height of the **initial** state
to exclude unbounded returns. There is no hypothesis about
the arithmetic of any later state. The launch can be
inward or outward. It need not be close to radial.

I read notes [74](74-b-prime-frequencies.md),
[95](95-b-forced-pair.md), [100](100-b-polar-alignment.md),
[122](122-b-eccentric-clock.md), [125](125-b-exterior-descent.md),
[126](126-b-four-derivatives.md), [129](129-b-circular-transverse.md),
[130](130-b-near-circles.md), [181](181-b-cubic-transition.md)
and 185. I also read parts 1 and 3 of
[the general theorem](../general_theorem.chem.py).
[Chemlean](../b_shrinking_band.chem.py) checks the
projection identity with its energy error and the launch
algebra of section 7. The results used from these notes are hand
arguments with the review boundaries there. The comparison
of the two clocks, the use of height descent, the dynamical
conclusions and the algorithm under a promise are also by
hand. No new outside source is used.

## 1. H7. Claims and restrictions

Use G = 1, floor one, fixed positive rational masses,
first two unequal with sum one. Use the physical coordinates
of note 95 with pair 12 closest, and the constant p of note
185. Let S be the launch radius of the third body relative
to the pair centre. Put

    N = Y/S,        z = √S V,        w = N·z,        T = |N × z|².

Fix B > 0 and μ > 0. Take exact rational input of height
at most Sᴮ, with E ≤ −1/4, all starting distances at least
one and

    μ ≤ T,      μ ≤ |w|,      |z| ≤ 1/μ,      |E+1/2| ≤ η p².       (1)

Here height bounds each absolute reduced numerator and
positive denominator before any normalization. With η
sufficiently small and S sufficiently large, the proposed
conclusions under **NOHIT** are as follows.

* Unbounded returns are impossible. No initial orientation
  hypothesis is needed. In fact, if the physical angle
  integral ∫ H/R² dt reaches p⁻⁴, the diameter stays
  below a fixed power of S for the entire future
  (section 8).
* If additionally, with k,m the initial unit spin directions,

      1−(k·N)² ≥ μ,             1−(k·m)² ≥ μ,                     (2)

  the alternatives are bounded motion and permanent departure
  with positive speed. The latter uses less than 16 radians
  of the physical angle integral over the entire future.
  This gives a finite decision **on the promise** by section 5.

The energy bound E ≤ −1/4 ensures the high angular
momentum regime of note 185. Indeed r, |s| are bounded by energy,
the floor and the closest pair condition, and

    p ≍ S^(−1/2)

since H² = S T. The constants are ineffective. In
particular the claims do not provide a recognition test
for the promised range. An unbounded departure at zero
speed outside (2) remains to be considered.

## 2. H71. The narrow interval forces a very long first passage

Write x = S^(−1/2), h_* = exp(−a/p³) and t for the
corrected coordinate of note 185. We first exclude

    −h_* ≤ t_launch ≤ 5 h_*                                       (3)

under (2). For this exclusion one only needs bounded η.
In (3) the angular drift of note 185 section 3 gives
|t| ≤ 6 h_* up to χ length 4π, including incomplete
arcs. On the same interval B_physical = O(p⁶) by (2)
there and the uniform bound on ξ_ph. In particular
|A| tends to one, and |b| = O(x²) by the floor.

The radius must reach S^n for **each fixed** n > 1
before accumulating 4π of χ, for large enough S. If
the angle never gets that far the radius is unbounded,
since otherwise its rate is bounded below. If the angle
is reached, the argument of note 185 section 7 gives a
point with ψ equal to π. There W is at most a constant
times h_* by the equation for D(t) at that angle. This
gives the required radius by the coordinate comparison.
The angle here can be measured from A even away from (2).

Stop at the first such radius, using physical R. There
is no requirement that R be increasing before this stop.
Throughout this part of the orbit we have

    R ≥ const S,       R |V|² = O(1),       ∫ R⁻² dtime = O(x).

The first bound follows from note 185. For the second
use B_physical = O(p² h_* + R⁻³) from (2) there with
R ≤ S^n. For the last use the χ budget and H ≍ 1/p,
including the bounded ratio of the two angle rates.
All inner elements stay in a compact nonradial elliptic
domain. These are the only orbit bounds needed below. In
particular we do not invoke the first-leg theorems of
notes 129 and 181, which impose T ≤ 3K/32 and a
positive radial velocity. We need their formal
coefficient calculations only.

## 3. H72. Two near-zero series at the same input

Consider separately the physical averaging series of
note 74 and the polynomial clock of note 122. For the
latter normalize by λ = −2E as in that note, since the
physical energy in its units is ν E. The normalized
initial radius is λ S. For the former we may also scale
by the initial binary radius and rotate to the binary
frame as in note 130 section 5. These are constant changes
for each orbit, with scale factors tending to one. The
variables w,T and the two conditions (2) are unchanged.

For either series the truncation through order l ≥ 5
changes by O_l(x^(l−2)) on the stopped interval. Indeed
its time derivative is O_l(R^(−(l+1)/2)) by the formal
bracket cancellation and Taylor remainder on the compact
domain of section 2. The clock has the additional bounded
factor 1/r. Integrate using ∫ R⁻² dtime = O(x) and
R ≥ const S. At the stop the truncation is O_l(S^(−n))
since it starts at order two in inverse square root of
the radius. Take n > l. Thus each truncation at launch
is O_l(x^(l−2)). Taking l larger than any prescribed
fixed order k and dropping the tail gives the estimate

    sum of orders below k = O_k(x^k)                              (4)

for each series, in its own scale. We do not equate the
series. We use a common physical endpoint to show both
would have to vanish to every fixed order on a sequence
of counterexamples. This step replaces the first-leg
velocity box and the radial concavity estimate in the
earlier notes.

## 4. H73. Why the two estimates are incompatible

Suppose there is an unbounded sequence of launch radii
in (3) with (1), (2) and NOHIT. In normalized clock
variables write A_c = r (1+u²)/2, D_c = q·u and

    H_c² = (r−A_c)² + D_c².

Here A_c is a scalar, distinct from the outer vector A.
We have A_c−1 = O(x⁶) by the normalized energy equation,
B_physical = O(x⁶) and the tidal bound. Thus H_c = O(x²)
since it differs in magnitude from the true binary
eccentricity by at most |A_c−1|, as in note 181.

For each fixed rational 0 < ε < 1 we must eventually
have H_c > x^(2+ε). Otherwise on that subsequence use
the rotating binary frame of note 130 section 5. The true
eccentricity is O(x^(2+ε)). The launch perturbations in
that frame are of the same size. Expand the physical
series in this frame as in sections 1 to 4 there, using
a rational fractional order strictly between 2 and
2+ε. Equation (4) holds for this expansion too by Taylor
remainder, choosing a higher fixed integer truncation
before dropping terms. For the fractional order one
adjoins the fixed root of the small variable as there.

Here are the nonvanishing requirements for that argument.
At the real launch z² = 2K+O(x⁴), so w(3K−w²) stays
away from zero by (1). The transverse norm squared,
the projection squared and the tilt numerator
T(1−(k·m)²) have fixed positive lower bounds. Adjoin
their reciprocals and that of w(3K−w²) in the descent.
They ensure the corresponding conditions at the constant
point of **every complex arc** obtained there. In particular
the two critical value sets differ, and neither G sign
vanishes at the starting point or at its selected critical
point. No restriction on the sign of w is used. To be
precise, use the independence argument of note 130
section 3 even for the unperturbed term B₀(1/R). Its
cubic pole on the selected branch kills that coefficient
at the first possible order. Thus there is no need for
the two specific derivatives in note 129 section 5,
which separately required 3w²−K and 2K−3w² nonzero.
The fifth order pole in note 130 section 4 then rules
out the arc. Height descent applies to (4) as in note
129 section 6. The rotations and fixed roots preserve
the polynomial denominator and conjugate bounds.
This proves the asserted lower bound on H_c.

Now apply the **clock** part of note 181. With x_c the
normalized inverse square root radius, adjoin

    H_c,    H_c/x_c,    (r−A_c)/H_c,    D_c/H_c,    x_c²/H_c.

All have at most subpower growth by the preceding bounds.
Their heights are polynomial since they use fixed algebraic
operations. Adjoin the same directional inverses as above
and the binary frame, which is regular since r and the
binary spin tend to one. Apply the descent of notes 125
and 126 section 4 to the clock estimate (4). On the
resulting arc x_c = y^b, the two signed factors h₊,h₋
of note 181 have equal order strictly positive and at
most 2b. Indeed the normalized two components of H_c
have sum of squares one, so both signed combinations
are units. The first and last ratios with x_c bound
the order from below and above. Thus sections 2 to 5
of note 181 exclude this arc. To detail the transfer
to the wider velocity range, the static angular averages
and vector index counts in its sections 2 and 3 precede
evaluation of any velocity. The derivatives are taken
as polynomial operations in the outer entries at unit
radius. Section 4 uses z² = 2K at the constant point
to discard factors of the Kepler energy. This follows
from the leading clock coefficient with A_c = 1 there.
No component of z has been bounded in this calculation.
In section 5 nonzero T gives a nondegenerate outer
plane, and w(3K−w²) ≠ 0 separates the critical values
of the two signed times. Tilt keeps G nonzero at the
selected critical point. The three functions then
have respectively a nonzero regular odd coefficient,
a simple pole and a cubic pole in the square root on
that branch. The other signed branch has only even
powers. The resulting independence contradicts the
nonzero coefficient from the first or second row of
the table in note 181. This excludes (3). All height
arguments here are at launch. No later state has been approximated by rational
data of some assumed height.

## 5. H74. Passing from the first circuit to all time

If t_launch > 5 h_* the forbidden traverse with d = h_*
gives t > 2 h_* forever under NOHIT. Thus R is bounded
by note 185 section 6. If t_launch < −h_*, the proof in
section 7 there shows χ cannot advance 4π. This implies
R tends to infinity by the bounded velocities, since
infinitely many visits to a bounded region would give
infinite χ. The drift estimate on this finite angle
gives a limiting t ≤ −h_*/2. Hence B_physical tends to
a strictly positive value by (2) of note 185. The bounded
outer spin then implies positive limiting outward speed.
The physical angular integral is less than 16 since its
rate divided by the χ rate tends uniformly to one as
p tends to zero.

Under (2) this proves the second claim. On the stated
promise, dovetail the positive-speed search from the
general theorem with rigorous finite integrations seeking
a strict lower bound above 16 on the physical integral.
One can sum lower bounds on H/R² times subinterval length
using enclosures of the positions and velocities, refining
on each fixed interval. The integrand is smooth here.
In the bounded case H stays bounded away from zero and
R is bounded above, so this search terminates. In the
other case the positive-speed search terminates. Without
the promise, this angle comparison is not a certificate.

Finally suppose the first claim fails for arbitrarily
small η and arbitrarily large S. Choose a sequence with
η → 0 and S → ∞ on which the motion is unbounded
**and** reaches the physical angle p⁻⁴. This includes
every putative unbounded recurrent counterexample, since
recurrence gives infinite angle. Unboundedness excludes
t_launch > 5 h_* and the angle excludes t_launch < −h_*
by the two sign arguments, giving (3). Its drift control
lasts throughout that polynomial angular interval.
On it the physical |A| tends to one and |b|/p² tends
to zero by note 185 section 2 and the binary floor
test. In particular the bounded secular window in
note 100 section 3 is available. Its alignment argument
gives k × A → 0 at launch. But

    A·N = T/K−1,       1−(A·N)² = T w²/K² + o(1).

The first identity follows by expanding V × h, the
second uses |z|² → 2K. Thus 1−(k·N)² is bounded below
by a positive constant, and 1−(k·m)² tends to one.
This supplies (2) with a smaller fixed μ. Sections
2 to 4 give the contradiction. Every recurrent orbit
has infinite angle, proving the first claim.

The remaining restrictions matter. For instance an
apsidal launch can have w = 0 and both signed time
branches can then share their critical values. Also a
family with bounded outer spin and S tending to infinity
has T tending to zero. Neither case is covered. The
argument does not decide NOHIT for the included inputs.

## 6. H75. A family where the hit search or escape search must end

One can remove the promise of future safety on a smaller
family. Keep (1), (2), E ≤ −1/4, and additionally require

    |B_physical,launch| ≤ η p²,        |C−σp| ≥ μ p²,               (5)

where C is computed at launch from the **physical** H
as in note 183. For sufficiently small η and sufficiently
large S the search in part 3 of the general theorem must
end. Either there is a strict breach or there is a
positive-speed departure of one body from a bound pair.
Use the subsequent hit checks of that theorem when needed.
The two events need not be disjoint.

Here is the extra argument. On any sequence with NOHIT,
recurrence, p → 0, E+1/2 = o(p²) and B_launch = o(p²),

    C_launch = σp + o(p²).                                       (6)

Indeed t_launch = o(1) by (2) of note 185. The drift
estimate keeps t = o(1) on any fixed polynomial number
of circuits. Thus |A| → 1 and |b| = o(p²) on these
windows. They are available by recurrence. Apply the
alignment and c = O(p) arguments of note 185 section 5
starting anywhere in the first half of a window of
χ length p⁻⁶. Each application only needs future time.
In the last comparison take the first section after
launch and follow the interval of length one in p²τ.
The bounded slope of v and the uniform small variation
of the lifted φ force v → 0 also at this **initial**
node. For if its magnitude were bounded below, its
sign and half that lower bound would persist for a
fixed positive interval to the right. This contradicts
the uniform alignment by integrating the slope of φ.
Moving from launch to the first section changes C by
O(p³). The canonical change costs O(p⁶) in C by the
spin change and conservation of L. This proves (6).
Only the angular estimates are needed for this step.

If the termination claim failed for arbitrarily small
η and arbitrarily large S, the general theorem would
give NOHIT and no positive-speed departure. There is a
shorter proof here that does not use the invariant circle.
Sections 2 to 4 exclude (3), and the negative sign
argument in section 5 excludes t_launch < −h_*.
Hence t_launch > 5 h_* and t stays above 4 h_* for
χ length p⁻⁶ by the exponential drift estimate. If
that angle were never reached, t ≤ C₁ ξ_ph would
bound R forever, forcing infinite angle. Thus the
finite windows in the proof of (6) are available.
Equation (6) contradicts (5). This is a sufficient
asymptotic family for termination of an existing search.
It does not estimate how large S has to be.

## 7. A rational launch matching the first spin condition

For a concrete use of (6), take masses 3/4, 1/4, 1/3
so K = ρ = 4/3. For a positive integer l put

    n = l²,       P = 4n²/3,       g = 1+l⁻⁵,
    a = 9/(64n) + 1/(2n²),        X = (1−a²)/(1+a²),   Z = 2a/(1+a²),
    q = (0,g²,0),       u = (−Z,0,X)/g,
    Y = (0,P,0),        V = (−1,1,0)/n.

Translate to the centre frame by rational operations.
All distances exceed one for large l. The outer B is
zero, A is the first unit vector, H = 4n/3 and the
binary is circular with spin g(X,0,Z). The alignment
and the first projection test of note 100 both hold
in the limit. In particular 2ρ s·h tends to one.
The clearance E+1/2 is asymptotic to l⁻⁵, larger than
any fixed multiple of p³. But

    C = g Z + (g²−1)/(2ρH),          σp = 1/(2|L|),
    C−σp = 1/n² + o(n⁻²),           p² ~ 3/(4n²).

Indeed |L| = ρH + O(1/n). Thus (C−σp)/p² tends
to 4/3, contradicting (6) if the motion is safe
and recurrent.

In fact the outcome for all sufficiently large l must
be a **strict breach**. If safe, the changed initial
binding satisfies

    p² D(t_launch) = γ g⁴/(4P³) + o(P⁻³) > 0.

To see this, the physical outer B is zero, the change
in B costs O(p⁹), and the averaged quadrupole has the
displayed value since k·N = 0. The higher multipoles,
coordinate shifts in the mean and the last terms in
(1) of note 185 are smaller. Thus t_launch is of order
p⁴. Even without the invariant circle proof, this
positive lower bound survives through χ length p⁻⁶
by section 3 of note 185. The required angle is reached,
since t ≤ C₁ ξ_ph bounds R while the lower bound holds.
The proof of (6) uses only this window. This gives the
contradiction without needing either a height argument
or an assumption of recurrence for this example.

## 8. H76. A polynomial bound on the whole motion

There is an improvement in the **size** of the bound.
With (1) and the assumptions in section 1, there is
a fixed exponent N such that on a safe future reaching
physical angle p⁻⁴,

    diameter ≤ S^N at all times.

There is no extra condition (2). The exponent and
the thresholds are ineffective. This statement uses
the shrinking barrier, unlike section 7.

First, under (2) there is some integer m > 0 such that
|t_launch| ≥ S^(−m) for all sufficiently large launches
in this safe family. Otherwise choose a sequence with
S tending to infinity and t_launch smaller in magnitude
than every fixed inverse power of S. Repeat sections
2 to 4. On the first 4π of χ the quantity |t| still
decays faster than every fixed inverse power by note
185 section 3 and p ≍ S^(−1/2). At ψ = π the same
is true of W, since D(t) ≥ const W there. Hence each
fixed S^n is reached as before, including the case
when the available angle is shorter. The bound on
R |V|² through that stop now uses

    R |B_physical| ≤ O(S^n p² |t| + R⁻²).

It stays bounded for each fixed n. This proves (4)
again for both series and gives the same contradiction.

To remove (2), if no positive η and m suffice on the
family reaching angle p⁻⁴, take η tending to zero on
the sequence just constructed. The angular drift
keeps |t| smaller than every fixed inverse power on
the entire interval. The alignment argument of section
5 then supplies both inequalities of (2) with a smaller
fixed constant. This contradicts the preceding paragraph.

Finally t_launch must be positive, since the negative
sign with this power margin precludes angle p⁻⁴ by
section 5. Take d = min(d₀,t_launch/5) in note 185.
It is at least a fixed positive multiple of S^(−m),
so exceeds the exponential cutoff for large S. Thus
t > 2d for the whole future. From t ≤ C₁/(p² R)
we get R ≤ C₂ S^(m+1), which proves the assertion
after increasing the exponent. The estimate covers
every excursion on this orbit using the height bound
only once.
