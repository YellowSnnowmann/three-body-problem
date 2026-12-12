# 75. Keeping the angular momentum fixed

The prime denominator argument of
[note 74](74-b-prime-frequencies.md) also works when
the initial velocities and distances change at **fixed
total angular momentum**. In this case there is no
irrationality condition on the limiting scaled speed.

Keep the unequal inner masses, circular binary, hit
floor and spatial directions of note 74, with b z ≠ 0.
Fix any nonzero rational h. Replace the launch there by

    Y = N² D,      V = w D/N + h T/N²,
    0 < w,         w² + h²/N² ≤ 4K.

Now the total spin is ν e₃ + f h (D × T) independently
of N and w. For every A > 0, for all sufficiently large
integers N and **all** rational w with numerator and
denominator bounded by Nᴬ, there is a safe return to
radius N² or a permanent escape with positive speed
and no hit. As in note 74 there is a polynomial time
bound in N on the duration of the unresolved leg.
The mass and spin are fixed but the energy need not be.
This excludes a parabolic first trip on the stated
family. It does not follow the subsequent encounter.

I read note 74 including its hand dependencies. No new
external paper is used. The symmetry, coefficient argument
and joins to the trip bounds are by hand.
[The tests](../../tests/test_b_prime_spin.py) check the
launch arithmetic in an example, and
[these order checks](../../tests/test_b_prime_spin_orders.py)
test the enumeration at sample primes.

## 1. A symmetry at the initial state

First leave τ indeterminate in note 74. Use the formal
corrected energy coefficients J_d(w,τ) there and the same
choice of successive zero-mean primitives. Every term
with total multipole degree L₁ satisfies

    d ≡ L₁ mod 2

if its evaluation at launch is nonzero. In fact reversing
both velocities fixes Hᵢ, f B and every original tide.
It negates a Poisson bracket relative to the bracket of
the pulled back functions. Averaging commutes with this
reversal and the zero-mean primitive anticommutes, by
reversing the Kepler time. Thus every generating function
is odd under the reversal and each term of the transformed
or inversely transformed energy is even. These assertions
hold separately for each multipole list, for instance
by attaching an independent formal multiplier to each
multipole.

Reflecting the first Cartesian coordinate of all vectors
is a simultaneous orthogonal change preserving all these
operations. Compose it with time reversal. At launch this
negates q and u while leaving Y fixed and negating V.
The inner inversion gives the factor (−1)^L₁ as in note 74.
The V sign gives (−1)^d by the scaling, since Y contributes
even order and only V contributes odd order. Equivalently
each outer bracket changes velocity parity, including each
bracket with f B. This proves the symmetry.

## 2. Even orders through 2p+10

For sufficiently large odd primes p, the polynomials
J_d(w,τ) have coefficients integral at p at **each** of
d = 2p+6, 2p+8, 2p+10. Here and below integral at p for
polynomials refers to all coefficients. The new order
limit still gives factorial indices strictly below p
in section 2 of note 74.

To check this, keep r,b₁,k,L as there, put M equal to
the sum of remaining multipole degrees, and set n₁ = r+b₁.
For a division by p we need

    k ≤ b₁,     L ≥ p−k,     M ≥ 2b₁,
    d = 2(L+M)+2n₁+3j+δ,      L+M even.

Here δ ≤ n₁−1 and j = 0 requires δ = 0. For b₁ = 0
the even condition contradicts (2) of note 74. For
b₁ ≥ 2 we need 2r+4b₁ ≤ 10, so only r = 1, b₁ = 2,
L = p−2, M = 4 is possible, again of odd total degree.

This leaves b₁ = 1. For r = 1 one has L+M ≤ p+3.
If L+M = p+1 the only choice is L = p−1, M = 2, k = 1.
One can use j = δ = 0, or j = δ = 1. The latter would
require an outer bracket to combine the two tides. This
cannot consume the small variable and therefore gives
zero. With j = δ = 0 only one division is possible on
the one-tide part and the degree p−1 top coefficient
cancels it as in note 74.

For r = 1 and L+M = p+3 there is no budget for j or δ.
The possibilities for L are p−1, p and p+1. In the first
two cases divisibility follows respectively from the top
coefficient and the mass factor of note 74. The last
case needs k = 1 by parity and M = 2. For r = 2 or 3, the
only possibility is L = p−1, M = 2, k = 1, j = δ = 0.
Larger r is impossible since the even sum is at least p+1.

In all three remaining cases a primitive at ±p, linear in a
small variable, must combine with the quadrupole without
any further bracket with f B. As at the end of section 4
of note 74, the variable is eccentricity by inversion
parity since L is even. The bracket cannot have a mean
against the quadrupole, which has frequencies of magnitude
at most three through first degree. And its bracket with
the mean quadrupole vanishes on the circle. This proves
the even-order assertion.

## 3. Substitution of the fixed spin

Set τ = h s, s = 1/N. The formal positive solution of
J/s² = 0 now satisfies

    W(s) = √(2K) − h² s²/(2√(2K)) + O(s⁴).

In particular the coefficients at orders one and three
vanish. Suppose all its coefficients through order 2p+8
are integral at p. Use the basis 1,√(2K) if independent,
or ordinary rational arithmetic if 2K is a square.

Look at order 2p+10 of J after substitution. Section 4
of note 74 covers d ≤ 2p+5. Section 2 above covers all
remaining even d. At d = 2p+7 a possible division by p
requires two tides with L = p acting on f B, since the
single remaining tide case has no way to spend one
extra order above 2p+6. More explicitly for b₁ = 0 use
the first row of the list in note 74 and the order formula,
and for b₁ = 1 use its second row. The only potentially
nonintegral contribution is linear in w,τ since there is
just one bracket with f B. Neither has a cubic coefficient.

At d = 2p+9 all possibly nonintegral terms are linear
in w,τ too. The coefficient of τ is nonintegral at p
by sections 4–5 of note 74 before multiplying by τ.
Thus the remaining order one from substitution gives
precisely h times this coefficient modulo integral terms.
There is nothing from w at first order. This contradicts
the formal equality and proves that denominators in W
involve infinitely many primes, even for rational √(2K).

Sections 6–7 of note 74 now apply without change in the
argument. The outer transverse speed meets the initial
bound there for large N. The formal series still has
coefficients in a field of degree at most two and leading
root derivative √(2K) > 0.

~~~sh
uv run pytest tests/test_b_prime_spin.py tests/test_b_prime_spin_orders.py
~~~
