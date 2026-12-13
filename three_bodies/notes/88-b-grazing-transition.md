# 88. A hit test across the parabolic transition

At a fixed distant launch, changing radial speed can move
the motion from return to escape. The critical speed itself
is difficult to recognize for rational input. There are
intervals containing that transition where a strict hit
can be decided **without** deciding the radial outcome.
This gives a further restriction on initial data that can
lead to a safe parabolic escape.

I read [note 18](18-b-kepler-mean.md) and
[note 87](87-b-grazing.md). No outside source is used.
The averaging error, sign comparisons, estimates at the
maximum or infinity and joins to [the exact code](../b_grazing.py)
and [inputs](../../tests/test_b_grazing.py) are by hand.

## 1. The strip

Use the assumptions and notation of note 87 and consider

    |S v₀² − 2| ≤ 52/S.                                            (1)

Define ν = m₁ m₂/(m₁+m₂)². Use the initial binary mean
tensor M₀ of note 87 section 3. Its contraction in the
direction N₀ and trace are

    m = (1−e₀² − (s₀·N₀)²/κ + 5 (b₀·N₀)²)/2,
    tr M₀ = 1 + 3e₀²/2.

These follow from the two diagonal moments on the binary
plane and |s₀|² = κ(1−e₀²). Set

    E* = (v₀² + |h₀|²/S²)/2 − 1/S − ν (3m − tr M₀)/(2 S³),
    error = 120000 ν/S⁴.

If E* < −error the trip returns. If E* > error there is
escape with positive speed. Both assertions concern the
Newtonian continuation through any breach of the floor.

To verify this, use the outer work identity in note 18
section 4 up to the first maximum or v² = 4/R on ascent.
The hypotheses there on the size and spin of the binary
served to justify the differential estimates, which here
hold by note 87 section 2 even if the floor fails.
In detail a ≤ 2, r ≤ 4, |V| ≤ 3/√R, |V′| ≤ 2/R²,
and ∫ dt/R² ≤ 4/√S on this prefix. The latter follows
from monotonicity of v and v₀ ≤ 2/√S. Thus the proof
of note 18 applies with A = 2, K = 1,
b = 2/S and z = √(1/κ) (2/S)^(3/2). Its error

    4ν (14400 b + 43000 z)/S³

is below the displayed error for S ≥ 10¹². At a maximum
the corrected energy is negative because |h| ≤ 5, and
at the fast threshold it is positive. On an unending
ascent without the fast threshold it tends to zero. At
the fast threshold integration of the bound for radial
acceleration gives permanent escape with positive speed.
This proves both comparisons.

## 2. A common interval for the torque

Use z = w/v₀. In the derivative of the quartic of note
87 section 6 **only** in the first factor replace v₀²
by v*² = min(v₀²,2/S). Thus the derivative is

    (1/S − v*² z + v*² z²/2) (c₀ + c₁ z).

Keep the same initial margin J₀. The first factor stays
nonnegative up to z = 2. Use [0,2] if a return has
been proved and [0,1] otherwise. Write m* for the
minimum of this modified quartic on that interval.
Then

* If m* < −10⁸ S^(−5/2), the binary has a strict hit.
* If m* > 10⁸ S^(−5/2) and an outer outcome has been
  proved, all three gaps clear d through the corresponding
  return or forever on escape.

For a proof, the first factor changes by at most 26/S²
on [0,2]. The resulting error in values is at most
4000 S^(−5/2) using |c₀+c₁z| ≤ 30 v₀. For a return
the endpoint error through z = 2 was already bounded
in note 87 section 4, independently of the radial test.
If the outer outcome is unknown and there is a return,
the part through z = 1 is exactly the ascent.

On an unending ascent, integration of radial acceleration
from S to infinity gives 0 ≤ v∞² ≤ 104/S². Hence the
true terminal w lies within 11/S of v₀. On the missing
piece |P(w)| ≤ 26/S² + (11/S)²/2 by (1) and the
quadratic formula about w = v₀. The error in the minimum
from including that piece is at most 30000 S⁻³. This
includes a parabolic escape with v∞ = 0. The estimates
of note 87 sections 4 and 5 now give the two claims.
When only the ascent is used it lasts at least 1000,
so the pericentre passage argument works there too.

The method can use a stronger radial test if one becomes
available. The estimates of this section do not depend
on a minimum positive separation of v₀ from any critical
speed.

## 3. Every speed in the strip can be excluded at once

Take G = 1, any two positive masses of sum 1/4, third
mass 3/4 and initial binary centre and velocity zero.
Use the initial q,u of note 87 section 7, so the
eccentricity vector lies on the positive first axis and
the binary rotates in the positive sense. For n ≥ 10¹² put

    S = 2 n²,       d = 2/5 − 1/(4 n³).

Choose any unit direction N₀ with X Y₁ ≤ −1/3, in space
or in the plane. Give the outer orbit any initial specific
spin of magnitude at most four perpendicular to N₀.

**Every positive radial speed satisfying (1) leads to
a strict hit on ascent.** For each fixed pair of masses
the total energy is negative for all sufficiently large n
since the inner energy is fixed negative and the outer
kinetic energy tends uniformly to zero.

Indeed y = n v₀ satisfies |y²−1| ≤ 13/n². At w = v₀
the unmodified integral of P has value

    (y/2−y³/3) / n³ > .16 / n³.

Use .999 ≤ y ≤ 1.001. The integral of w P(w) to the
same endpoint has magnitude at most 2/n⁴. Since
|F₁| ≤ 8, n³ J₀ ≤ .076 and 15 μ |s₀| e₀² = 81/50,
we obtain

    n³ B(v₀) ≤ .076 + (81/50) (−.16/3 + 16/n) < −.01.

The clipping error and the test error together are
below .001/n³. This proves the assertion using only
the common ascent interval.

In particular the strip includes a parabolic launch.
The return and fast escape tests in note 87 section 1
give those outcomes just outside its endpoints. Both
outcomes are open by continuous dependence and the
strict acceleration at the turn or strict escape at
a sufficiently distant finite point. A connected speed
interval joining the two contains a speed with neither
outcome. Every such speed is in (1) and gives an
unending ascent with zero limiting speed by note 87
section 2. This reasoning is for the continued equations.
The strict hit has already excluded safe escape there.

## 4. Exact launch pairs

Use n = 10¹², equal inner masses and zero outer spin.
Take v₀ = 1/n, exactly the two-body escape speed.
The leading correction uses 3m−tr M₀ = 2.7 X²−.58
in the plane. The exact tests give the following results.

| Direction | Positive second component | Negative second component |
| --- | --- | --- |
| (3/5, ±4/5) | Clear return | Hit |
| (5/13, ±12/13) | Clear escape | Hit |

Finally take the first two directions and replace v₀ by

    (1 + ν (49/125)/(16 n⁴)) / n.

Here 49/125 is the value of 3m−tr M₀. The new E* is
strictly positive but smaller than its error. The code
leaves the positive direction open. The negative direction
still gives a hit. These examples do not decide whether
a safe returning input makes unbounded later trips.

## 5. A two-sided constraint at every sufficiently distant turn

This application concerns the turns themselves, without
fixing a launch curve. Use arbitrary positive masses,
G times total mass one, negative total energy E and
a fixed positive floor d. Assume a motion respects the
floor and has returning excursions with maxima T tending
to infinity. Pass to a fixed choice of binary as in
[note 41](41-b-matched-limits.md). I read its uniform
section and compactness arguments. Let n and f now be
the inner and outer reduced masses. Use κ,μ,q,u,s,h
as in note 87, without requiring initial semimajor axis
one. Put

    a∞ = −nκ/(2E),          s_d² = κ d (2−d/a∞).

Suppose a∞ > d. At each turn write a_T,e_T for the
osculating binary elements and let

    J_T = |s_T|² − κ d (2−d/a_T).

Then every such sequence has

    lim inf T (|s_T|²−s_d²) ≥ 2 f d²/n.                           (2)

There is a further direction-dependent restriction
when the left side is near its lower limit.

To see (2), on the part of a visit with R ≥ T/2 the
binary position and velocity are bounded by note 41.
The outer spin is bounded too. The force difference
in the binary is O(T⁻³), and its energy at the turn
satisfies

    −nκ/(2a_T) = E + f/T − f |h_T|²/(2T²) + O(T⁻³),

by expansion at the pair centre. In particular

    J_T = |s_T|² − s_d² − 2 f d²/(nT)
          + f d² |h_T|²/(nT²) + O(T⁻³).                          (3)

The compactness argument of note 41 works also with
the time origins at the maxima. Each limiting binary
there is a complete elliptic Kepler motion respecting d
in both directions. Its pericentre is at least d.
Hence any subsequence with J_T tending to zero has
e_T tending to 1−d/a∞ in (0,1), and no negative limit
of J_T is possible. On such a subsequence the moving
angle argument of note 87 section 5 gives an actual
pericentre passage within bounded time of the turn.
As |J′| = O(T⁻³) there, we get J_T ≥ −O(T⁻³).
This proves (2) by (3), since a violation would force
such a subsequence.

## 6. The angular penalty for a near-grazing sequence

Along a sequence with J_T tending to zero, define F_T
and F₁_T as F and F₁ of note 87, using the instantaneous
axes, direction and outer spin at the turn. Set

    C_T = 15 μ |s_T| a_T² e_T²,
    λ_T = √T |F_T|,             b_T = F₁_T.

The coefficients C_T are bounded above and away from zero.
For every **fixed** x ≥ 0, the following inequality holds
on the same sequence,

    T² J_T / C_T ≥ λ_T (x+x³/6) − b_T (x²/2+x⁴/8)
                    − O_x(T^(−1/2)).                               (4)

Indeed take as signed independent variable w = −R′ with
origin at the turn. Both w = ±x/√T occur while R ≥ cₓ T
for some cₓ > 0. For example use note 41 to integrate
−R″ ≥ 1/(2R²) from the maximum in either time direction,
so w² ≥ 1/R−1/T. Take cₓ = 1/(2+x²). The bounds of
note 87 sections 2 to 4 now apply with constants depending
on x and the fixed data. For clarity, dt/R² = (1+Oₓ(1/T)) dw,
so on this interval the elements change by Oₓ(T^(−3/2))
and the inner energy changes by Oₓ(T⁻³) by the exact
potential identity of note 87. The eccentricity stays
away from zero and one. The same moment primitive gives
the same averaged torque error Oₓ(T^(−5/2)). In particular

    1/R = 1/T + w²/2 + Oₓ(T⁻²),
    N = N_T + w (h_T × N_T) + Oₓ(T⁻¹).

Integrating the torque on either side as in (1) of note
87, the change in J at w = ±x/√T is

    C_T [ ± F_T (x+x³/6) T^(−3/2)
            + b_T (x²/2+x⁴/8) T⁻² ] + Oₓ(T^(−5/2)).

Each endpoint has J ≥ −Oₓ(T⁻³) by the nearby pericentre
argument. Use the smaller of the two expressions to get
(4). No assumption about the angle at the next close
encounter enters this calculation.

If T² J_T is bounded above, so is λ_T by (4) at x = 1.
Pass to limits λ_T → λ and b_T → b. Then b ≥ 0, and
if b = 0 we must have λ = 0. Indeed for each fixed x
take the lower limit in (4) first, and only then let
x grow. If b > 0 the derivative on the right in the
limit is (1+x²/2)(λ−b x), giving the stronger bound

    lim inf T² J_T / C_T ≥ λ²/(2b) + λ⁴/(24 b³).                  (5)

In particular J_T = o(T⁻²) forces F_T = o(T^(−1/2)).
This restricts the rate of approach to the directions
of note 87 section 9. It does not supply an upper bound
on T when the motion has a larger margin.
