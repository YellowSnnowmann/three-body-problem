# 131. One finite test for the exterior families

The [Python search](../b_clock_trip.py) uses the same
clock polynomials on eccentric and circular launches.
It gives rational upper bounds for the largest exterior
radius and elapsed time up to the first decision. These
bounds are in the units of the **input**. In the return
case they include descent back to the starting radius.
In the escape case they end at the fast escape test.
The escape itself is permanent.

The proposed coverage result is that on each of the
families of notes 125, 126, 128, 129 and 130 this single
algorithm with default settings succeeds for all sufficiently
large starting distances. It takes polynomial time in the
bit length of the input there. The proof for nearly circular
launches does not assume the two formal energy series in
notes 74 and 122 are identical. It compares their physical
endpoint bounds. The distance threshold depends on the
family and is unknown. Outside the stated promises a strict
certificate still applies but the program can return None.

I read [notes 15](15-b-excursion.md), [74](74-b-prime-frequencies.md),
[122](122-b-eccentric-clock.md), [125](125-b-exterior-descent.md),
[126](126-b-four-derivatives.md), [128](128-b-transverse-launches.md),
[129](129-b-circular-transverse.md) and [130](130-b-near-circles.md).
No new external source is used. The energy drift, endpoint
comparisons, arithmetic coverage, runtime and the passage
to physical units are hand arguments. The tests check
[the search](../../tests/test_b_clock_trip.py) and
[physical bounds](../../tests/test_b_clock_bounds.py)
on individual rational examples. They do not check the
all-orders arguments.

## 1. Radius and time from a strict comparison

Use the normalized units of note 122. Write S for the
starting radius, s₀ = 1/√S, R for the current radius,
and g for the strictly positive gap

    max(low, −high) − error.

On the ascent through the turn or fast escape test we have
|J_p| ≥ g by the drift estimate. On this same ascent

    A = r(1+u²)/2 ≤ 3m,          z² ≤ 5K,          d ≤ 4m.

Indeed r ≤ 4m and r u² ≤ 2m. The scaled outer kinetic
energy minus K therefore has magnitude at most 3K/2.
The tail beyond the leading term in J_p is bounded by
T₄/R² < d K/(4mR) ≤ K/R by the domain test in note 122.
Hence

    g ≤ |J_p| ≤ 6K/R,         R ≤ M = 6K/g.

On a descent the same radius bound is automatic. Throughout
the interval R″ ≤ −K/(2M²). The outward radial speed
starts at most 2√K s₀. Thus time on ascent is at most
4s₀ M²/√K. From a turn at zero radial speed the radius
decreases by at least K t²/(4M²) in descent time t until
re-entry. Thus descent lasts at most 2 M^(3/2)/√K, which
is at most 2 s₀ M²/√K since M ≥ S. These arguments use
the safety result of note 122 through the whole interval.

The program uses 6 s₀ M²/min(1,K) for total duration,
rounding s₀ up. Undo the normalization by dividing M by
a lower bound for λ = −2E/n and time by a lower bound
for λ√λ. All arithmetic in the certificate is exact on
the rational endpoints.

## 2. Why one order eventually works

For the eccentric families of notes 125, 126 and 128,
the descent proves that at some fixed order p the initial
absolute clock value exceeds twice the exact drift bound
for all sufficiently large S. This has a uniform power
margin. Indeed the factor multiplying s₀^(p−2) in the
drift bound has a positive lower bound by the nonzero
leading polynomial and the compact mass and floor bounds.
For any larger fixed order the additional terms in the
initial value are O(s₀^(p+1)), with a constant allowed
to depend on that new order. Its drift is of higher order
too. Thus all higher fixed orders retain a power margin
with the same exponent once S is sufficiently large.

For notes 129 and 130 first work in their original circular
units. The proof there gives a fixed k and an initial
truncated physical energy polynomial of absolute value
greater than s^(k−3), s the inverse square root of the
starting radius. Take k ≥ 6. This is uniform under the
specified hypotheses. The error from Taylor truncation
in the launch variables is o(s^(k−3)), as is the drift of
order O_k(s^(k−2)). The endpoint is a strict turn or the
test R′² = 4K/R. At either endpoint the physical polynomial
has magnitude O_k(1/R), since it is B + O_k(R⁻³) in the
compact exterior domain of note 74. Thus its endpoint
radius is at most a constant times s^(−k+3).

Now use the normalized clock. In these families λ tends
to one in the circular units and the normalized floor
remains in a compact subinterval of (0,1/2). The domain
tests of note 122 have slack for all large S at each
fixed order. Indeed the initial spin tends to the circular
spin, the scaled transverse speed squared is at most
3K/32 and the scaled radial speed lies in [√K,√(3K)].
A change of length scale preserves e,z and the turn and
fast tests, so the clock sees the very same endpoint.
Its normalized radius is O(s₀^(−k+3)).

At this endpoint the leading clock term has magnitude
at least d K/(4mR) by note 122, with R now normalized.
At any fixed clock order the tail is O(1/R²). Consequently
the absolute clock value there is at least a fixed positive
multiple of s₀^(k−3) for large S. Choosing clock order
at least k makes its drift o(s₀^(k−3)). Transport this
bound back to the start to obtain the required gap for
every such fixed order. A preliminary rotation or rescaling
as in note 130 section 5 preserves the comparisons by the
same argument. In particular the program need not construct
a physical Fourier series or know that the orbit is close
to circular.

## 3. Precision and bit cost

The argument above uses exact evaluations. Let b be the
largest bit length of any absolute input numerator or
denominator, at least one. The default search tries orders
from 5 through max(9, bit_length(b)), with dyadic precision
max(128,(p+2)b) at order p. This is a finite ceiling chosen
to increase without bound. An explicit max_order overrides
the ceiling.

In these families b tends to infinity and log S = O(b).
Indeed normalized distances are obtained by a fixed number
of rational operations and square roots. Every nonzero
intermediate quantity in the fixed input normalization
lies between 2^(−C b) and 2^(C b) in absolute value for
some constant C. Use the common denominator and conjugate
bounds in note 125, or take the norm of each algebraic
number after clearing denominators. The degrees are bounded.
Also the assumed heights give b = O(log S). At a fixed
order p the dyadic input errors can be made O(2^(−L b))
for any required **fixed** L by taking p sufficiently
large, as follows.

Before evaluating the clock polynomial only a fixed number
of interval operations occur, independent of p. Products
and reciprocals amplify errors by at most 2^(O(b)) once the
divisor intervals are narrower than half the corresponding
nonzero magnitudes. The positive lower bounds on divisors
make this true inductively for all sufficiently large
fixed p. Square roots, even at zero, cost at most a halving
of the error exponent by |√x−√y| ≤ √|x−y| before rounding.
Each rounding adds at most two grid units to interval width.
Thus the widths after normalization are at most

    2^[(C₁−C₂ p)b]

for fixed C₁ and C₂ > 0 independent of p, for large b.
For fixed p the polynomial evaluation after normalization
has bounded inputs and coefficients by compactness. Its
operations increase that width by at most a factor depending
on p, plus the same sort of rounding errors. The drift
expression uses a floor bounded away from zero. Comparisons
involving growing S and outer spin use a fixed number of
extra operations already covered by adjusting C₁,C₂.
The domain inequalities have uniform slack after dividing
the growing radius inequalities by S.

Take a fixed p large enough to beat the power margin
of section 2. The ceiling eventually includes it. On
the promise the number of attempted orders is thus bounded
independently of input size, even though the bound is
unknown. At any one of these fixed orders the number
of arithmetic operations is fixed. Rational coefficients,
dyadic endpoints and integer square root arguments have
O_p(b) bits by the same bounds and the fixed number of
operations. This proves the asserted polynomial bit cost
on the promise. It gives no practical bound on the largest
polynomial dictionary needed.

## 4. Four examples

Call certify from b_clock_trip with the same positional
arguments as comparison. For each row use N = 10⁶⁰,
q = (1,0,0), u = (0,1,0), floor 1/1000 and

    Y = N² e,        V = 4(99e + 20t)/(101N).

The vectors e,t are orthogonal unit vectors. The initial
outer point energy is exactly zero. The inner binary is
eccentric in the first two rows and circular in the last
two. All four default searches succeed at order nine.
The last two columns give strict upper bounds in input
units after division by the indicated powers.

| Masses | 3e | 3t | Outcome | Radius / N⁶ | Time / N¹¹ |
| --- | --- | --- | --- | --- | --- |
| 1,1,6 | 1,2,2 | 2,1,−2 | Escape | 200 | 240000 |
| 1,1,6 | 2,1,2 | 1,2,−2 | Return | 1297 | 10100000 |
| 1/4,3/4,7 | 1,2,2 | 2,1,−2 | Escape | 385 | 885000 |
| 1/4,3/4,7 | 2,2,1 | 2,−1,−2 | Return | 193 | 222000 |

The radius is the distance of body three from the centre
of mass of the first two. There is no upper radius bound
after the fast test in the escape cases. Neither return
row establishes STAY.
