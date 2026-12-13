# 158. A finite test with boundedly many velocities left

Use the planar band and rational inputs of
[note 157](157-b-finite-velocities.md). Try

    from b_triangle_refine import refine_rows
    verdict = refine_rows(rows, steps, gravity, floor)

where rows are the three mass, position, velocity triples.
A result of `"hit"` proves a strict violation at some forward
time, possibly after the requested number of steps. A result
of `None` leaves the outcome open. One step is one scaled
time unit. All numerical comparisons use integer or fraction
arithmetic.

For the height promise of note 157 take steps equal to the
square of the largest bit length of the numerators and
denominators of the eight relative entries. The proposed result
here is that **all the bounds in note 157 apply to every launch
left undecided by this finite test**, for sufficiently small δ.
In particular there are only boundedly many candidate velocities
per set of positions. The bound is uniform across the whole
small range of δ. The test takes polynomial time in the input
bit length and the number of steps. The asymptotic threshold
and bound on the count have not been evaluated.

I read notes [79](79-b-high-binding.md), [80](80-b-triangle-spin.md),
[82](82-b-quarter-turn.md), [136](136-b-elliptic-shape.md),
[138](138-b-euler-refinement.md) and 157. No new outside sources
are used. The [test](../b_triangle_refine.py) uses a
[Taylor polynomial](../b_triangle_time.py) with the
[coefficient arithmetic](../b_euler_time.py) of note 138.
The [step tests](../../tests/test_b_triangle_time.py) check
low orders independently. [Two examples](../../tests/test_b_triangle_refine.py)
use the full calculation. The mechanics, tail, propagated
error, complexity and joins to the graph argument are by hand.

## 1. Which states to eliminate

Use the units of note 79. Multiply physical relative positions
by 1/d and velocities by √(d/(GM)). The squared speed scale
and squared distances are rational. Compute δ by the pair formula
for centre kinetic energy and the reciprocal physical distances.
Specifically if Qᵢⱼ,Vᵢⱼ are unscaled differences,

    δ = 1 + Σ (mᵢmⱼ/P) [d |Vᵢⱼ|²/(GM) − 2d/|Qᵢⱼ|].

Use the radical sign comparison in note 79. Check initial
distances first. A nonpositive δ gives a strict hit since the
rational planar triangle cannot be equilateral. In the stated
band zero spin is also impossible for survivors by note 82.
Use pair cross products with weights mᵢmⱼ for the spin sign.
Reflect the second coordinates if needed to make spin positive.

Choose H = 2^(−l) with δ ≤ H < 2δ by binary search. Rotate
the axes at unit angular speed. For any pair let x be its
position in these axes, u its inertial velocity in those axes
and v = u−Jx with J the positive quarter turn. At every point
of a survivor notes 79 and 82 give

    0 ≤ |x|²−1 ≤ 50δ,   | |u|²−1 | ≤ 210δ,   |x·u| ≤ 290δ.

The directed area x × u is positive for each pair by note 82
section 3. Resolving along x and Jx gives |v| < 600δ.
Indeed the radial speed has magnitude ≤ 290δ and the positive
transverse speed differs from |x| by at most
210δ + 50δ + (290δ)² by comparing squares.

At the start and each integer time use approximate x,v for all
three pairs. Continue only while

    −H/100 ≤ |x|²−1 ≤ 100 H,       |vᵢ| ≤ 1000 H                   (1)

for both components. With Euclidean errors below H/1000 on
each vector these comparisons cannot exclude a survivor.
For a failed comparison of squared length use |x| ≤ 2 on
a hypothetical survivor to bound the change by 5H/1000.
The lower comparison also detects actual penetration at the
sample time if the approximated length is below that limit.

## 2. The disc of one Taylor step

Use X,Y for the differences of bodies 1 and 2 from body 0
and V,W for their rotating velocities. Write a,b,c for the
masses divided by their sum. For f(x) = x (x·x)^(−3/2),

    X′ = V,   V′ = X − 2JV − (a+b)f(X) + c(f(Y−X)−f(Y)),
    Y′ = W,   W′ = Y − 2JW − (a+c)f(Y) − b(f(Y−X)+f(X)).

These follow by subtracting the accelerations in rotating axes.
The third difference satisfies the corresponding cyclic equation.
Use the maximum of the Euclidean norms of all three position
and all three velocity differences, also over complex entries.
Dot products inside f remain bilinear.

A real state passing (1) is within 10⁴ H of a unit equilateral
equilibrium of this system. For instance take the first side
along X. Its length differs from one by at most 100 H. The
component of Y along X is

    (|X|²+|Y|²−|Y−X|²)/(2|X|)

and differs from 1/2 by less than 300 H. Subtract its square
from |Y|² and use the corresponding choice of sign to get
the other component within 1000 H of ±√3/2. The third side
is bounded by addition, and the velocity estimates are direct.

In the complex ball of radius .001 about that equilibrium
the field is analytic with derivative norm at most 9.
Indeed for a side near a real unit vector e, |x·x−1| < .003.
The derivative of f at e is I−3eeᵀ of norm two. Throughout
the ball its second derivative has norm below 30, by bounding
the three contractions with coefficient −3 times
|x·x|^(−5/2) and one with coefficient 15 times |x·x|^(−7/2)
using |x| ≤ 1.001. Thus use 3 as a bound on the first derivative.
In each difference equation the sum of absolute force weights
is at most two, and the rotation terms cost at most three.

Start either at the approximation or within H/1000 of it.
Throughout the complex time disc of radius four the difference
from equilibrium is bounded by

    (10⁴+1) H exp(36) < 10⁻¹⁶.

For example apply the Lipschitz estimate on each radial segment
up to the first exit. The bound precludes exit. Analytic existence
on the whole disc follows also by Picard iteration from the
constant initial state. The successive differences on each
segment are bounded by the initial displacement times
(9 |t|)ʲ/j! for iteration j ≥ 1. Thus every iterate stays in
the analytic ball and the convergence is uniform. In particular
the time-one Lipschitz factor is at most exp(9) < 2¹³.
Cauchy's coefficient estimate after subtracting the constant
equilibrium bounds the coordinate tail beyond degree n at
time one by 10⁻¹⁶ /(3 · 4ⁿ), less than 2^(−48−2n).

## 3. Precision and termination

For a run of N steps take accuracy k = l+16 N+12. Initial
square roots are rounded with coordinate error at most 2^(−k)
by integer square roots. Each step from the approximate state
uses degree at least (k+1−48)/2, rounded up, so the tail
costs less than half that tolerance. The coefficient calculation
uses integer centres and radii in a common dyadic unit. It
sums their errors and doubles the bit precision until this
contribution is at most the other half. The inverse power rule
for a squared length A and its inverse cube factor B follows
by comparing coefficients in 2 A B′ + 3 A′ B = 0 as in note 138.
The coefficient of order j+1 of each state component is the
order j rate divided by j+1. Rates are collected before any
state series is extended.

Changing two components and taking one difference costs less
than a factor three in the chosen norm. Thus, starting with
error ≤ 3 · 2^(−k), each step multiplies the previous error
by at most 2¹³ and adds at most 3 · 2^(−k). The error after
j steps is at most 3 · 2^(14j−k) < H/1000 for 0 ≤ j ≤ N.
Induction justifies the starting radius at every use of the
disc proof. The program restarts with increasing N for early
elimination. A verdict at any stage is valid.

For bit cost the search for l takes polynomial time by the
fixed number of square roots and the norm bound of note 136
section 5. A nonzero δ is bounded below by an inverse power
of the input height. The same argument bounds precision for
each nonzero comparison with a dyadic rational of O(l) bits.
Exact zero is detected by rational square classes.

The step degree is O(k). Each exact intermediate coefficient
of the fixed system of series operations is bounded by a
constant, by the disc proof and Cauchy's estimate. In the
inverse power recurrence the constant squared length stays
above .9. As long as errors are below .01, each new centre
error and radius is bounded by a polynomial in the degree
times the previous maximum error or radius plus a fixed
multiple of the rounding unit. Indeed products use both
input errors and their product, each convolution has at most
n+1 terms, and the recurrence weights are at most 3n before
division by 2j times the constant term at order j ≥ 1.
The positive constant inverse power uses an integer square
root on both bounds. There are O(n) successive stages since
the operation list per coefficient is fixed. Thus O(k log(k+2))
bits with a sufficiently large factor suffice by induction,
also after summing the errors. Even at smaller trial precisions
the integer sizes stay polynomial. To see this bound absolute
centres plus radii, in physical units, by the same convolution
recurrences with positive signs, an added constant per operation
and bounded inverse constant factors. The following bound suffices.

For an explicit majorant argument take L large, and bound
positive-order state coefficients of degree j by L^(j²).
In the fixed additions and products at degree j, a split into
orders i and j−i costs at most L^(j²), with a polynomial
factor in j from the number of terms and intermediate additions.
For the inverse power use induction to bound its coefficients
by (j+1)^c L^(j²) times a fixed constant. The term using order j
of the squared length and order zero of the inverse is covered
by taking c larger than the fixed polynomial degree for the
squared length. All splits with both orders positive save
at least L^(2j−2), absorbing the extra polynomial factors for
large L. The state integration at the end of this stage saves
L^(2j+1) at the next order. Order zero uses bounded constants
and positive squared length intervals at the starting precision.
This gives O(n²) bits beyond the fixed-point scale, sufficient
for polynomial cost. The number of steps is polynomial in the
requested horizon including all restarts.

## 4. What a long undecided run implies

A launch that passes through N steps has actual positions and
velocities within O(δ) of a unit equilateral equilibrium in
rotating axes throughout each step by section 2. Different
steps need not use the same reference angle. Thus throughout
the segment the coordinates of note 136 satisfy

    |X| + |Y| + |w| + |p| = O(δ)

in that note's notation. Indeed the reduction and its first
derivatives are bounded on a neighbourhood of the compact
circle of equilibria and these entries vanish there. The
common angle rate is 1+O(δ). Orientation stays fixed.

With the proposed bit-length choice, N grows faster than
log(1/δ). This follows from the same algebraic lower bound on
δ used in section 3, using just the relative data at the fixed
masses, gravity and floor. The final common angle traversed
is at least N/2 for small δ. Apply the proof of note 136
section 2 to the finite segment. The only change is a terminal
term in the backwards variation of constants. For fixed order j
write b for the error of the truncated graph. Its equation in
angle has the form

    b′ = V b + Oⱼ(δ |b| + δʲ)

with V the unstable matrix there. For clarity the backward
constant evolution is bounded by A exp(−α t), α > 0. The
perturbation linear in b can be included as a matrix of norm
Oⱼ(δ) along the segment by the difference formula. The
backward integral inequality and Gronwall then bound the
perturbed evolution by A exp(−α t/2) for small δ. Thus the
initial error costs Oⱼ(δʲ) plus Oⱼ(δ exp(−α N/4)).
The latter is smaller than every fixed power of δ eventually.

This proves exactly the finite-order estimates used in
note 157, including after division by a nonzero shape component
of bounded height. Its two conclusions follow on the entire
undecided set. The test itself never infers survival from
passing a finite number of steps.

## 5. Two strict hits

The tests use masses 1,1,1, gravity 1/3 and floor one. Put

    h = 10⁻⁴¹,    A = 10¹⁰⁵,   u = floor(A√3)/(2A),
    s = floor(A√2)/(2A).

For (x,y) equal to (0,0), (1,0), (1/2,u), use

    position = ((1+h+c h)x, (1+h−c h)y),
    velocity = (−(1−h/2)y−(b+s c)h x, (1−h/2)x−(b−s c)h y).

Both examples pass the earlier [high binding test](../b_high_binding.py)
without a verdict. With (b,c) = (19/20,1), the first step
gives a strict hit. With (99/100,−1/2) it takes two steps.
Both also work after reflection. These are exact tests of
individual inputs. They give no decision for general starts
away from this high binding regime.
