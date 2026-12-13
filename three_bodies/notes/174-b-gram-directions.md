# 174. Every fixed rational tilt direction in a cancellation family

Take the actual launches of [note 170](170-b-rational-tilt.md)
with masses **1,2,3**. Keep the choices of floor, gravity,
rotation and in-plane corrections there. The two rational
heights can be chosen arbitrarily, except that both cannot
vanish. Write ε = 1/N, t > 0 and let both ε and t tend
to zero. We remove the restriction t ≤ ε from note 172.

* For every fixed rational direction of the heights, all
  sufficiently small launches have a strict hit.
* Normalize the larger absolute height to one, absorbing
  the size into t. If the direction can vary, let H be
  the larger absolute coordinate of the primitive integer
  pair giving that direction. For survival one needs

      H ≥ c ε^(−1/96)

  for some constant c > 0 independent of the direction,
  for sufficiently small ε and t.

These conclusions also hold for fixed rational mass
fractions in the band outside a proper algebraic subset
of the mass plane. Constants can depend on the masses.
There is no claim about arbitrary velocities or about
general rational inputs.

I read notes [118](118-b-rate-planes.md), 170,
[171](171-b-raised-floor.md), [172](172-b-local-tilt.md)
and [173](173-b-gram-graph.md). No outside sources are used.
[The calculation](../b_gram_family.py) uses outward
[interval Taylor coefficients](../b_gram_jet.py).
The field argument, interpolation, asymptotics and joins
between the coefficient calculations and the physical
motions are by hand. [The tests](../../tests/test_b_gram_family.py)
give exact bounds on the determinant and check the grid
of note 173.

## 1. The two small parameters must be comparable

Write r = t², and h = (h₁,h₂) for the normalized heights.
All asymptotic bounds below are uniform over these heights
at fixed masses. They range over a compact set.
In note 170 the coefficient triple W is continuous and
never zero. Indeed three real pair differences of equal
absolute value must all be zero. Thus |W| has a positive
lower bound. The three linear coefficients of r in
the unscaled squared lengths sum to zero and have the
same differences as W. At least one is negative with
magnitude bounded below uniformly. The lengths squared
are 2 plus those linear terms and a common O(r²) term.
Since d² = 2−4ε+O(ε²), initial clearance forces r = O(ε).

At such launches δ = O(ε+r). Nonpositive δ already gives
a hit by note 79 and the impossibility of a rational
equilateral triangle of rational side. Thus a survivor
at sufficiently small parameters is in the required band.
At the scale f = (1+I₀)/2 of note 172,

    f−1 = ε + O(ε²+r),      η = O(ε²+r).

For the latter estimate, mean rate is zero, variance is
O(r²), normal speed squared is O(r), and the common
squared speed and inertia in the new units have no
linear term in ε, as in note 172. At r > 0 the mixed
residual vanishes exactly at the original floor and
the scale s there is positive. Hence f−1 ≤ 2 · 10²⁴ η
by note 172. It follows that ε = O(r). In what follows
both ratios are bounded above and away from zero on
possible survivors.

## 2. A homogeneous determinant

Use x from note 173 at launch. Through degree two we
can replace the floor by √2/(1+ε), since the physical
truncation error is O(ε⁶). The common plane has fixed
normal (1,−1,−1) up to normalization. The normal velocity
is linear in t and enters the Gram matrix only through
the products 12 r hᵢ hⱼ/d⁴ in the physical velocity block.
All operations on this matrix are analytic in ε,r near
zero. In particular, inversion of the initial position
Gram matrix is regular since its limiting determinant
is three. The expansion is

    x = r a(h) + ε² b + ε r c(h) + r² e(h) + O((ε+r)³).

Here a,c are homogeneous of degree two in h and e has
degree four. Each occurrence of a height product carries
one r. At r = 0 the physical positions are equilateral,
with angular speed √3 (1+ε/2). In the chosen units their
length is 1+O(ε²) and speed is 1+O(ε²), giving no term
linear in ε. Moreover b is tangent to the family of
homographic states. For this family positions are a
common scale times a rotated reference, and velocities
are a common radial and tangential pair in those axes.
The tangent evolution of the scale error, radial speed
and tangential speed error is

    R′ = u,       u′ = R+2V,       V′ = −u

by the central force equation. Thus its Gram image
is killed by A(A²+Id), so Pλ b = 0 for λ = α+iβ.

Let J(x) denote the quadratic integral in note 173 (1)
before applying Pλ. Write a subscript 0 for the first
packed coordinate and form three complex numbers

    L = (Pλ a)₀,     B = (Pλ c)₀,     C = (Pλ (e+J(a)))₀.

Note 173 now gives, after division by r,

    |L + ε B + r C| = O(ε²).                                    (1)

The determinant D(h) = Im(conjugate(B) C) is a real
binary sextic. Its nonvanishing for every rational
direction is the key point. The linear coefficient L
can vanish without affecting the argument.

## 3. A second sextic from conjugation

The real and imaginary components in section 2 lie,
as polynomials in h, in the field

    K = ℚ(√3,ρ,α,β),      [K : ℚ] ≤ 16.

Indeed the in-plane velocity corrections and physical
position coefficients are rational since d² has rational
series and J/√3 in note 170 has rational entries. Here
J/√3 refers to the quarter turn of that note. The scale
factor f has rational series and constant one. The
position and velocity Gram blocks are multiplied by
1/(f² d²) and f d²/12 respectively. The cross block
is multiplied by 1/√(12 f). This accounts for all
square roots in the initial data. The spectral formulas
of note 173 introduce only the displayed generators
and i. Taking real and imaginary parts removes i.

By note 118, α is outside ℚ(√3,ρ) for rational masses.
The automorphism over this base sending α to −α extends
to K since β² is in the base. It sends β to β or −β.
Keep i fixed. Define D* by replacing α by −α in the
algebraic formulas, keeping β positive. This exchanges
the incoming and outgoing spectral pairs in the finite
sums. The denominators remain nonzero since all real
parts change sign. If β is also reversed, the selected
root and all summed terms give the complex conjugate
after reordering the purely imaginary modes. This changes
the determinant sign only. Thus a rational zero of D
would be a zero of D*.

Evaluate both sextics on (1,j) for integers −3 through 3.
Lagrange interpolation recovers their coefficients in
ascending powers of the second variable, including the
leading coefficient that tests the missing direction (0,1).
Form twelve rows, the six shifts through degrees zero
to five of each coefficient list. These are coefficients
of all degree-five monomial multiples of the two sextics.
A common nonzero projective root would annihilate every
row by evaluation on the twelve degree-eleven monomials.
The determinant would therefore be zero.

For masses 1,2,3 Gaussian elimination with 256-bit
outward intervals gives the **strict rational bounds**

    −6428 < 10³⁹ det < −6427.

Every pivot interval excludes zero. This proves that
D has no rational projective zero for these masses.

For the general mass statement, the determinant is a
real analytic algebraic function of two mass fractions
on the connected region of positive fractions with
ρ > 1/2. This region is convex since ρ² is a positive
multiple of one minus the sum of the squared fractions.
The polynomial interpolation formulas, spectral roots
and integrals have no singularities there. For this
observation use the finite algebraic sums independent
of the numerical norm cutoff in the program. The value
above proves that the analytic function is not identically
zero. Its minimal polynomial over rational functions
of the fractions has nonzero constant coefficient.
Clearing denominators gives a polynomial identity on
the region by continuity. Every zero lies on the zero
set of its nonzero polynomial constant term. Outside
that proper algebraic set the same argument applies,
using note 173 section 4.

## 4. Directions of increasing height

A fixed nonzero polynomial value of degree k in normalized
heights, with coefficients in K, has absolute value at
least c₁ H^(−16k) if it is nonzero, with c₁ depending
only on the polynomial. In fact multiply it by Hᵏ and
a fixed common integer to clear all algebraic denominators.
Take its nonzero integer norm. Every other conjugate of
the original value is uniformly bounded since the heights
are rational of magnitude at most one.

If L is nonzero apply this to a nonzero real or imaginary
component of degree two. Equation (1) forces |L| = O(ε)
and hence H ≥ c₂ ε^(−1/32). If L vanishes, take the real
determinant of (1) with C. Since C is bounded this gives
|D| = O(ε). Section 3 gives D ≠ 0 and the same norm
argument at degree six gives H ≥ c₃ ε^(−1/96). This
proves both assertions, including the case of one zero
height. This argument leaves very large varying rational directions
open. [Note 175](175-b-gram-clearance.md) addresses them
near four mass ratios. More general choices of the
in-plane rates remain open.
