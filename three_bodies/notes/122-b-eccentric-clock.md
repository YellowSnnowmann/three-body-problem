# 122. A polynomial escape test to arbitrary order for eccentric binaries

The clock matters in the exterior calculation. Multiply the
Hamiltonian minus the actual energy by the inner distance.
Then the fast motion is a harmonic oscillator in a small
list of variables. **All** drift cancellations can be made
with polynomials in those variables. Neither small eccentricity
nor a choice of the orbital plane is required. The polynomial
degree is at most linear in the order.

This gives a first-leg test with an explicit error in the
plane and in space, for arbitrary rational masses. It works
also at a circular binary and at nonzero inclination. The
input may have irrational distances. Two exact examples
are in section 5. A safe return to the starting radius
leaves open all encounters after that return.

I read [notes 15](15-b-excursion.md), [19](19-b-phase.md),
[52](52-b-averaging.md), [59](59-b-planar-threshold.md),
[61](61-b-work-tail.md) and [74](74-b-prime-frequencies.md).
No external paper is used. The time change, Poisson algebra,
all-orders argument, norm bounds, and joins from the sign
comparison to the trajectory are by hand.
[Chemlean](../b_eccentric_clock.chem.py) checks the fast
scalar rates. [Python](../b_eccentric_clock.py) computes the
polynomials with [rational coefficients](../b_clock_poly.py).
The [bracket test](../../tests/test_b_clock_brackets.py)
compares every generator bracket with direct differentiation.
[The sign test](../b_clock_trip.py) uses [outward intervals](../b_clock_interval.py)
for the initial values and exact fractions for the estimates.

## 1. The change of time

Use G = 1, positive masses m₁,m₂,c, and write

    m = m₁+m₂,   n = m₁m₂/m,   K = m+c,   f = mc/K.

Use the relative displacement q from body 1 to 2, with
velocity u, and Y from their centre to body 3, with velocity
V. Write r = |q|, R = |Y|. Set b₁ = m₂/m, b₂ = −m₁/m.
The physical energy function is

    H = n (u²/2−m/r) + W,    W = f V²/2 − c Σ mᵢ/|Y+bᵢq|.

Let E < 0 be its value at launch. Take λ = −2E/n and

    G₀ = n(A−m),     A = r (u²+λ)/2,
    G₁ = r(H−E) = G₀ + r W.

On H = E the field of G₁ is r times the physical field,
by the product rule. For any test function J, the physical
derivative is {J,G₁}/r there. All brackets use momenta
n u and f V. **Hold λ fixed** in these derivatives.

For the field δ of G₀ add these functions,

    D = q·u,       P = r u,          Lᵢⱼ = qᵢuⱼ−qⱼuᵢ,
    C = (λ−u²)q/2 + D u.

Then δA = δC = δLᵢⱼ = 0 and

    δr = D,     δD = A−λr,      δq = P,      δP = C−λq.              (1)

These follow from δu = −(u²+λ)q/(2r) and δq = r u.
In particular r−A/λ and q−C/λ oscillate at frequency √λ.
This is an identity in functions of q,u off the energy
surface too. We need no continuation through r = 0.

The inner bracket of any two entries in this list, including
q and r, is linear in the list. Besides (1), the following
are the nonzero types, up to reversal, multiplying the
brackets here by n,

    [r,D] = r,        [r,Pᵢ] = qᵢ,        [r,Cᵢ] = Pᵢ,
    [D,qᵢ] = −qᵢ,     [D,Cᵢ] = Cᵢ−λqᵢ,
    [qᵢ,Pⱼ] = δᵢⱼ r,  [qᵢ,Cⱼ] = δᵢⱼ D + Lᵢⱼ,
    [Pᵢ,Pⱼ] = −Lᵢⱼ,   [Pᵢ,Cⱼ] = δᵢⱼ (A−λr),   [Cᵢ,Cⱼ] = λ Lᵢⱼ.

The bracket with Lᵢⱼ on the left acts on each vector index
by replacing i by j and j by minus i, killing other entries.
For L itself apply this to both indices and add. These
formulas follow by differentiating with ∂r/∂q = q/r and
using q² = r². For example the two uᵢuⱼ terms in [Pᵢ,Cⱼ]
cancel. The bracket test reduces by q² = r² and checks
the polynomial identities including their λ dependence.

## 2. Finite recurrence

Use

    s = R^(−1/2),     e = Y/R,     z = V/s.

The coefficient at order j means the polynomial multiplying
sʲ. In the outer bracket the gradients of sʲ F are
s^(j+2) times Xⱼ F and s^(j−1) times F_z respectively, where

    Xⱼ F = F_e + e (z·F_z/2 − e·F_e − j F/2).

Thus the outer bracket adds one to the sum of the orders,
and the inner bracket just adds the orders. In G₁ the term
at order two is f r (z²/2−K). For l ≥ 2 the term at order
2l+2 is

    −c r Σ mᵢ (−bᵢ)ˡ T_l,      T₀ = 1,    T₁ = e·q,
    l T_l = (2l−1)(e·q) T_(l−1) − (l−1) q² T_(l−2).

Indeed expand the inverse square roots of
1+2s² bᵢ e·q+s⁴ bᵢ² q². Differentiating the generating
function gives this recurrence, and Σ mᵢ bᵢ = 0.

To split a polynomial F into its constant frequency M and
the derivative of a primitive χ, start with M = F, χ = 0.
For k from 1 through the degree in the inner generators use

    X = δM/(λ k²),        χ ← χ − X,          M ← M + δX.

The sum M + δχ remains F. Each update kills frequency
k√λ of M and keeps its constant term. By (1) there are
no frequencies above the degree times √λ. Thus δM = 0
at the end. No inverse trigonometric function, series in
eccentricity or integral left unevaluated is needed.

Process positive orders j of the current Hamiltonian in
increasing order, starting at two. Use this split on its
coefficient F and transform by exp({·,sʲχ}). The change at
order j is −δχ, by (1). Earlier orders do not change.
Use the bracket argument in note 19 section 5. The Lie
series is finite modulo any higher order and preserves
brackets by Jacobi. Write T for the composite and put

    T G₁ = G₀ + Z,      δZ = 0,        J = λ T⁻¹ Z / (f m).

Thus {J,G₁} = 0 formally and the leading term of J is

    s² (A/m) (z²/2−K).                                             (2)

In fact the mean of r is A/λ. There is no order three.
Write J_p for the truncation through order p. The Poisson
bracket with G₁ vanishes through that order. This statement
holds in the original variables after all the substitutions.
The [tests](../../tests/test_b_clock_trip.py) also check the
formal zero bracket directly through order nine for selected
masses in both dimensions.

For use in arithmetic arguments the degree of coefficient
j ≥ 2 in **all** the listed generators and e,z is at most
2j−1. The initial orders satisfy this by inspection. Splitting
does not raise degree. A bracket of two positive orders
i,j has inner degree bound on total degree
(2i−1)+(2j−1)−1 and outer bound at most
(2i−1)+(2j−1), using Xᵢ and one velocity derivative.
Bracketing with G₀ uses (1). These bounds prove the
claim through every transformation and its inverse.

## 3. A finite error from the entire force

For the implementation normalize the input **once**.
Multiply lengths, including the floor, by the original λ
and divide velocities by √λ. This carries solutions to
solutions with time multiplied by λ^(3/2), by the inverse
square law. Energy becomes −n/2, hence below λ = 1.
The variables e,z do not change. Use d for the new floor
and s₀ for the initial s.

Assume the exterior bounds of section 4. On the part of
the ascent with 0 ≤ R′ ≤ 2√(K/R) they give

    d ≤ r ≤ a = 4m,     r u² ≤ 2m,      z² ≤ 5K.

All the inner generators, z and e are bounded entrywise
by M = 1+5K. In particular |P|, |D| and |Lᵢⱼ| are at most
√(2ma) and |C| ≤ a/2+3m. Use ρ = 1/(4(1+a)) and require
s₀ ≤ ρ. For each term of J_p write v for its rational
coefficient, j for its order and k for its monomial degree
excluding s. Form

    B = Σ |v| Mᵏ ρʲ (j+3k+1),
    T₄ = Σ_(j≥4) |v| Mᵏ ρ^(j−4),
    C₀ = B [2 + (5+18a)mc/n + a(3M+6K)].

We claim that along this part of the ascent

    |{J_p,G₁}| ≤ C₀ (s/ρ)^(p+1).                                  (3)

Freeze the real values of q,u,e,z and vary s on the
complex disc |s| ≤ ρ. The inverse square root arguments
above differ from one by at most 2ρ²a+ρ⁴a² < 1/2.
Use the branches at one. On the boundary of the disc

    |W| ≤ 5mc ρ²,       |W_q|∞ ≤ 6mc ρ⁴,
    |W_Y|∞ ≤ 6mc ρ⁴,    W_V = f s z.

Indeed each differentiated inverse distance has entries
bounded by ρ⁴(1+ρ² a) 2^(3/2), times at most one more
factor |bᵢ| ≤ 1. The kinetic term is bounded by 5mc ρ²/2.

For the inner part use (1) and the table in section 1.
Under δ each entry has derivative bounded by 2M. Brackets
of any one entry with r or one q component have size at
most M/n, since D and Lᵢⱼ in [qᵢ,Cⱼ] cannot both occur
in the same entry. The product rule thus bounds the inner
contribution by B [2+(5+18a)mc/n]. For the outer part
the sum of absolute entries of F_z for a monomial is at
most k M^(k−1). The corresponding sum for Xⱼ F is at
most k M^(k−1)+3(j/2+k) Mᵏ, since the weighted degrees
in z,e sum to at most k. In particular this is at most
3(j+3k+1) Mᵏ. Using the gradient powers of s and dividing
by f gives the remaining a B(3M+6K). There is no pole at
s = 0 in the bracket. Apply the maximum modulus principle
to the bracket divided by s^(p+1), using the cancellations
of section 2. This proves (3).

By note 15 the physical integral of R⁻² up to any such
time is at most 4s₀/√K, using R″ ≤ −K/(2R²). Hence
for p ≥ 5 the drift of J_p is at most

    error = 4 C₀ s₀^(p−2) / (d min(1,K) ρ^(p+1)).                 (4)

Here 1/d pays for the factor 1/r in physical time. No
bound on the duration of the ascent was used.

## 4. Endpoints and safety

Write ℓ for the magnitude of total spin and set

    H₀ = (ℓ+2nm)/f,          S = s₀^(−2).

The initial tests in the code require r < a and

    S ≥ max(4a, a+4mc/n, a+d, 8H₀²/(3K)),
    n |q ∧ u| > √(2 n² m d) + (56/3)n c a² s₀³/min(1,K),
    0 < e·z ≤ 2√K,             T₄ s₀² < d K/(4m).

The first two lines suffice in note 15 since −E = n/2,
the inner spin bound there is √2 nm and the dimensionless
initial radial speed is at most two. In particular there
is no hit until return or forever on escape. The outer
specific spin is at most H₀, so the squared transverse
component of z is at most 3K/8. This gives the bounds
used in section 3.

At a turn z²/2−K ≤ −K/2, and at R′² = 4K/R on ascent
it is at least K. As A ≥ d/2, (2) has the corresponding
strict sign even after adding the remaining terms bounded
by T₄ s⁴. An endless unresolved ascent has R tending to
infinity by strict radial concavity, so J_p tends to zero.
Consequently an initial lower bound above (4) forces the
fast test, and an upper bound below minus (4) forces a
turn. At the fast test the outward velocity remains
positive with a positive limiting speed by the upper
bound 16K/(9R²) on the inward acceleration in note 15.
After a turn, the negative radial acceleration forces
re-entry. The code returns no verdict for overlapping
bounds or a failed hypothesis. Precision and order are
separate parameters. Intervals are rounded outward on a
dyadic grid, including all roots and the normalization.

## 5. Exact spatial examples

Take masses 1,2,5, floor 1/1000 and

    q = (1,0,0),    u = (0,1,0),     N = 10⁶⁰,
    Y = N² e,       V = 4 e/N.

The inner eccentricity is 2/3 and the outer point-mass
energy is zero. Take the following two unit directions.
The table gives exact rational centres for enclosures
of the order-nine polynomial in normalized units,
**multiplied by N⁶**. Each enclosure fits within 10⁻⁹⁰
of the displayed centre. The drift after the same
multiplication is below 10⁻³³.

| e | Centre | First leg |
| --- | --- | --- |
| (1,2,2)/3 | 4/75 | Permanent escape |
| (2,1,2)/3 | −4/225 | Safe return |

The tests above use 1600 bits and check these bounds by
rational comparisons. The bound at order eight includes
zero in both cases. The large distance illustrates the
order dependence of a conservative bound. These examples
do not show a practical advantage over the explicit
low-order moment tests of note 61.
