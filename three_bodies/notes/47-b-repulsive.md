# 47. The signed motions scatter on all 195 draws

Change the sign of each pair force whose **initial** distance is
irrational. Keep these signs fixed for all time. Use the masses,
positions and velocities of the original draw. For the 195 starts of
[note 45](45-b-distant-states.md), the following hold in positive time.

* The signed solution exists forever. All distances grow at least
  linearly for large time. All velocities converge.
* The three limiting velocities form a triangle of positive area
  with three different side lengths.
* In each of the 165 spatial cases, angular momentum about the
  centre is not normal to the plane of this triangle.

All pairs repel on 194 draws. On draw 1694 the distance between
the first two bodies is 1251/1000. These two still attract. On every draw
the initial positions are noncollinear by a positive two-edge Gram
determinant. The squares of the irrational distances have independent
square classes. Thus each choice used here comes from one
field automorphism by section 2 of note 45. The escape result here
concerns the signed equations. It gives no direct conclusion about
escape or boundedness for the original attractions.

I read note 45 and the sample and rank checks cited in
[b_repulsive](../b_repulsive.py). That program supplies the integer
estimates and rational balls for the limiting relative velocities.
[b_repulsive_bounds](../b_repulsive_bounds.totum.py) checks five
scalar identities. The proof joining these to the differential
equations, including the two continuation arguments, is by hand.
No external source was used.

## 1. The equations and one step

Total mass and G are one. For cyclic indices i,j,k let xᵢ be
position j minus position k. Write

    fᵢ = σᵢ xᵢ / |xᵢ|³,       xᵢ'' = fᵢ − mᵢ Σₗ fₗ,

with sign +1 for repulsion and −1 for attraction. Subtract the two
body accelerations to obtain the equation. The map on the right
from the f's has norm at most two for the maximum of the three
Euclidean norms. Indeed the row sum of absolute values is 1+mᵢ.

Use U = 2¹¹². The stored position and velocity centres are integers
in units 1/U. The corresponding radii eₓ and eᵥ are in the same
units. Rounding each coordinate down costs less than two units
in Euclidean norm since the dimension is at most three.
For a step of duration h > 0 use s = t/h in [0,1] from the current
time. Construct one vector polynomial p per edge with integer
coefficients to approximate U x. Its constant term is the stored
position and its linear term the stored velocity times h, rounded
down. We use n = 22 below. The choice of h in `_size` is a guess.
The bounds must pass separately for every proposed step.

For each p write q = p·p. Use a scalar polynomial c of degree n
to approximate U⁴/|p|³. Then σ pc approximates U² f(p/U).
At stage k from 0 through n, compute qₖ and then cₖ, with
subscripts denoting coefficients. Take floors in

    c₀ = ⌊√(U⁸ / q₀³)⌋,
    cₖ = ⌊−Σ_{i=1}^k (2k+i) qᵢ c_{k−i} / (2k q₀)⌋       (k > 0).

Form the k-th coefficient of σ pc on the three edges. Apply the
mass matrix above, multiply by h²/[U(k+1)(k+2)] and round down
coordinatewise to get p_{k+2}. Thus p ends at degree n+2.

## 2. Certifying the defect

All bounds in this section use the integer scale of the polynomials.
Let aᵢ = ⌊|pᵢ|⌋ + 1. Bound |p| from below by
r = a₀ − 1 − Σ_{i>0} aᵢ and from above by R = Σ aᵢ.
Require r > 0. For lists A,B of nonnegative numbers let

    tail(A,B) = Σ_{i+j>n} Aᵢ Bⱼ.

Consider W = 2 q c' + 3 q' c. A term qᵢ cⱼ has weight 3i+2j
in degree i+j−1. For 1 ≤ i+j = k ≤ n the entire coefficient has
absolute value at most 2k q₀ by the floor in the recurrence.
For k > n the weight is at most 8n+12 since deg q ≤ 2n+4.
Put bⱼ = |cⱼ| and Q = (|q₀|,…,|qₙ|). Thus throughout the step

    |W| ≤ n(n+1) q₀ + (8n+12) [tail(Q,b) + tail(a,a) Σ bⱼ] = D.

The last summand includes every product using qᵢ with i > n.
Now (|p|³ c − U⁴)' = |p| W/2. The initial error in c₀ is at most
one unit. Integration gives

    |c − U⁴/|p|³| ≤ (a₀³ + R D/2) / r³ = B.

Hence the force polynomial truncated through n differs from the
desired U² f(p/U) by at most R ⌈B⌉ + tail(a,b). Call the maximum
of these three bounds F. Let A denote the exact acceleration as
a function of the three relative positions. Including every
rounding of p_{k+2}, the defect satisfies

    |p'' − U h² A(p/U)| ≤ ⌈2 h² F/U⌉ + 2(n+1)(n+2)(n+3)/3 = d

in the maximum norm. The last term sums 2(k+1)(k+2) over k = 0…n.

## 3. A tube for the exact motion

Now let r be the least of the three lower bounds from section 2.
Within distance r/10 of p in stored units, each physical distance
is at least 9r/(10U). The derivative of z/|z|³ has norm 2/|z|³,
by the radial and tangential eigenvalues. The scaled acceleration
U h² A(·/U) therefore has Lipschitz bound

    L = 4 h² [10U/(9r)]³

along each segment joining p to a point in this tube at the same s.
Let b = ⌈h eᵥ⌉ + 2 bound the initial derivative error in s.
Up to any time in the tube, twice integrating the acceleration
error bounds the largest position error M so far by

    M ≤ eₓ + b + (d + L M)/2.

The code requires L < 2 and

    E = ⌈[2(eₓ+b) + d]/(2−L)⌉ < r/10.

Consequently M ≤ E. The exact trajectory cannot reach the tube
boundary, and positions, accelerations and velocities stay bounded
away from any finite-time singularity on the step. Local existence
and continuation cover the whole interval. Store p(1) and p'(1)/h,
the latter rounded down, with new errors E and
⌈(b + d + L E)/h⌉ + 2 respectively.

## 4. From the last step to infinity

In physical units take a common positive lower bound r on the
three distances and s on their radial speeds at the endpoint.
For the latter, with centres X,V and Euclidean errors a,b, use

    (X·V − a |V|) / (|X| + a) − b

when the numerator is positive. The code uses upper bounds for
both lengths and accepts only a strictly positive result after
rounding down. Require r s² > 8. As long as each relative velocity
changes by at most s/2, projection on its own initial radial
direction gives a distance of at least r + st/2. Thus the total
change in each relative velocity is bounded by

    ∫₀^∞ 2/(r + st/2)² dt = 4/(r s) < s/2.

Again there can be no first failure, and no finite singularity.
The integrable acceleration gives limiting relative velocities.
The centre velocity is constant by pair cancellation, giving the
three individual limits too. Add the impulse bound to the stored
velocity radius, rounding out.

Finally, `_good` compares lengths using these balls. For two edge
centres a,b with common error e, any two-coordinate determinant
changes by at most e(|a|+|b|+e) by bilinearity. One component is
certified nonzero. In space compute the exact angular momentum

    L = Σ_{cyclic} mⱼ mₖ xᵢ × xᵢ'

at the draw. Expanding gives the centre-frame formula because
total mass is one. The signed pair forces are central, so L stays
fixed. For some limiting edge with centre a, the test obtains
(a·L)² > e² |L|². That edge has nonzero projection on L.

## 5. Rerun

~~~sh
uv run python three_bodies/b_repulsive.py
uv run pytest tests/test_b_repulsive.py
~~~

Every draw passes. The largest number of finite steps used is 104
on draw 1798. The original generator uses floats to choose the
fractions. All computations after choosing them are exact.
