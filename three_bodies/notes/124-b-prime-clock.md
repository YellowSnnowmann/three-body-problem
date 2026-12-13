# 124. A prime denominator for eccentric binaries

Work in the normalized units of [note 122](122-b-eccentric-clock.md)
with λ = 1, in two or three dimensions. Keep fixed rational
positive masses and suppose m₁ ≠ m₂. The following concerns
the formal polynomial series J itself, before solving for
a speed. Set

    h₊ = (r−A−iD)/2,          g₊ = (q−C−iP)/2,

with h₋,g₋ defined by changing i to −i. Use the bilinear
square even for complex inputs. On actual real data the two
h's are conjugates. Given the real launch coordinates
**at s = 0**, impose

    h₊ h₋ ≠ 0,                 e·(q−C) ≠ 0.                         (1)

The first condition says that the binary is eccentric.
The second asks that the outer ray see a nonzero component
of the displacement from the centre of the inner ellipse.
Indeed A = m there, C is minus m times the eccentricity
vector, and the semimajor axis is m.

Here is the proposed result. Consider **any** algebraic
power series for the entries q,u,r,e,z in a parameter t,
regular at zero, with algebraic number coefficients,
r² = q², e² = 1, A(0) = m, and (1) at zero.
We allow complex entries and s = tᵃ for any positive
integer a. Then

    J(s,q,u,r,e,z) ≠ 0                                            (2)

as a formal series. This applies even without imposing
the entire physical energy constraint along the curve.
The proof calculates the first possible bad denominator
at every sufficiently large prime. The separate passage
from algebraic series to **varying rational points** is
in [note 125](125-b-exterior-descent.md).

I read the prime computations of [74](74-b-prime-frequencies.md)
and [75](75-b-fixed-spin.md), the finite Lie series argument
of [19](19-b-phase.md) and note 122. No outside paper is
used. The normal form, order count, frequency calculation
and arithmetic proof for all primes are by hand.
[Chemlean](../b_prime_clock.chem.py) checks scalar identities.
[Finite checks](../../tests/test_b_prime_clock.py) test the
Legendre and mass reductions on small primes only.
[A separate test](../../tests/test_b_clock_residue.py)
specializes the original recurrence of note 122 to
one radial coordinate before differentiating. At
masses 1,2,1, r = q = 6, u = 0, e = 1, z = 2,
the residues p J_(2p+4) are 3 and 5 at primes 5
and 7 respectively, in agreement with (3). This
checks algebra only, with no claim of radial survival.

## 1. First remove the point-mass outer energy exactly

Write B = V²/2−K/R. Use the regularized Hamiltonian

    G = G₀ + f r B + r U,     G₀ = n(A−m),     U = W−f B.

Use the convention L_χ H = {H,χ}. First apply
exp(L_χ) with

    χ = D τ(B),        τ = n log k,      k = (1+2f B/n)^(−1/2).

The inner transformation is q ↦ k q, u ↦ u/k because
B,D are kept. The outer one is the flow of B for time
D τ′(B), with the physical bracket including 1/f.
They are evaluated at the original B,D. Hence

    G₀ + f r B  ↦  n (A/k−m).

This follows by substituting k and cancelling the term
in k² B. The image of r U is the original series with
the inner dilation and the outer flow just specified.
The result has a term

    Z₂ = f A B

of order two, using B of order two, and all remaining
terms have order at least four. The terms from the
point-mass energy already commute with G₀. Continue with
the zero-mean homological steps of note 122 at all orders.
Let T be the whole transformation, including the preliminary
one, and TG = G₀+Z. The desired invariant is T⁻¹ Z/(f m).

**Why it is the same J.** Replace χ by vχ with real v
from zero to one, always normalizing the result from order
two onwards. At each finite order the transformations T_v
depend smoothly on v, and

    (∂ᵥ T_v) T_v⁻¹ = L_ψ

for a positive-order series ψ. Indeed differentiating
one exponential gives the integral from zero to one
of its derivative generator conjugated by the exponential
at that fraction of the step. This follows by expanding
the finite series at any chosen order. Conjugation takes
Hamiltonian derivations to Hamiltonian derivations since
the transformations preserve brackets. Apply the product
rule to the remaining factors.

Since T_v G commutes with G₀, so does {T_v G,ψ}. This
implies δψ = 0 where δ = {·,G₀}. Induct on order.
The contributions of lower terms of ψ against T_v G−G₀
already commute by Jacobi. The remaining term at each
order is minus δ applied to that coefficient of ψ. It
can be invariant only if zero, by the frequency splitting
in note 122. Thus T_v⁻¹ G₀ is independent of v, and so
is T_v⁻¹ Z_v = G−T_v⁻¹ G₀. This permits the preliminary
step without changing the polynomial computed there.

## 2. Where a denominator p can arise

Fix a sufficiently large odd prime p, excluding the finite
set of primes in the fixed rational constants and their
required inverses. Use coefficients in ℚ(i), with real
and imaginary components integral at p when their reduced
denominators avoid p. The aim through order 2p+4 is

* all coefficients of J below order 2p+4 are integral at p,
* the next coefficient has at worst one power of p in the
  denominator, with

    p J_(2p+4) ≡ − K c M_(p−2) A/(f m)
                    Σ_(σ=±) h_σ^(p−1) e·g_σ             mod p,      (3)
    M_l = m₁ (−m₂/m)ˡ + m₂ (m₁/m)ˡ.

Here J_j denotes the coefficient of sʲ. Polynomial equalities
are on the generators of note 122 with their physical
identities. In particular we may reduce using r² = q²
before evaluating a polynomial on an algebraic curve.

The preliminary transformation and its inverse introduce
no bad prime in the orders in question. The substitution
on inner entries uses only k and its inverse and powers
of them, with binomial denominators powers of two after
taking out fixed constants. For example q and P transform
to k q and P respectively, while A,C follow directly by
substitution. In C the product u²q can be written using
C,q,D u, or one can just use the physical entries q,u.
For counting **the transformed tides** only q and r are
needed. For the outer transformation τ′/f = −1/(1+2fB/n)
has a geometric series. A bracket with B on outer
variables raises order by three. Thus only factorials
of indices at most (2p+4)/3 occur. The same estimates
apply to the inverse by changing the sign of the flow
time and inverting the dilation. In applying the inverse
to general coefficients, D and B are invariant and the
outer derivative always holds the inner entries fixed.
There is no need to expand the logarithm itself.

All subsequent nontrivial normalizing generators have
order at least six. Their Lie factorials have indices
below p. Splitting into frequencies under δ uses only
powers of two and i in the projections, by (1) of note
122. Only taking a primitive can introduce p, by dividing
the frequency k by way of the factor 1/(ik). This Fourier
description agrees with the polynomial primitive there
by uniqueness at zero mean.

At order j the degree in the inner generators alone is
at most floor(j/2) for positive-order terms before the
final inverse preliminary transformation. Call j minus
twice the inner degree the excess of a term. These are
the counts.

* The tide of multipole degree l before transformation is

      −c M_l r R^(−l−1) T_l(e,q),

  of order 2l+2 and inner degree l+1. The polynomial T_l
  is as in note 122. Each extra factor B from dilation
  or τ′ adds two to the excess. Each outer flow derivative
  adds three to order and one D to degree, adding one to
  the excess. Terms from n(A/k−m) at order 2j have degree
  one and excess 2j−2.
* An inner bracket between positive orders adds at least
  two to the sum of the excesses. An outer bracket adds
  at least one. Brackets with G₀ and frequency projection
  preserve the degree bound. These rules follow from the
  linear bracket table.
* The only terms of excess zero at positive order are
  the original tides and Z₂, or their projections and
  primitives. An outer bracket of two such tide terms
  vanishes since both are independent of V. An outer
  bracket of Z₂ with a tide primitive can have excess
  one, but Z₂ contributes **zero** inner frequency, so
  its frequency absolute value is at most the degree
  minus one. This loss persists under projection or a
  bracket with G₀.

Thus below order 2p no primitive can introduce p. At
orders 2p,2p+1 only frequencies ±p can do so and they
require inner degree p. In the inputs to those homological
steps the only possible sources of these frequencies are

    order 2p       the tide l = p−1,
    order 2p+1     the first outer flow derivative of l = p−2.      (4)

Indeed in the second line a single excess-one bracket
with Z₂ was just excluded, and all other nonzero bracket
contributions have larger excess. The leading flow time
for this derivative gives displacement −D V. The inverse
bracket estimates used below need no frequency classification
beyond these two orders.

## 3. The first cancellation and the term that survives

The positive and negative frequency parts of q,r are
g_σ,h_σ. By expansion g_σ² = h_σ². In particular the top
frequency of r T_l has coefficient h_σ T_l(e,g_σ).
For the ordinary Legendre polynomials one has

    P_(p−1)(x) ≡ 1,          P_(p−2)(x) ≡ x   mod p.

For example the coefficients of P_j(1+2y) at yᵏ are
binom(j,k) binom(j+k,k), by expanding the generating
function ((1−t)²−4ty)^(−1/2) in y. At j=p−1 only
the constant survives. At j=p−2 only the first two
survive and the linear coefficient is 2 modulo p.
Homogenizing with g_σ² = h_σ² gives the same identities
without requiring division by h_σ.

Write χ_j for the correcting Hamiltonian of order j
including its power of s. At order 2p the only possible
pole has residue

    p χ_(2p) ≡ −c M_(p−1) Σ h_σ^p R^(−p)/(σ i)   mod p.

All derivatives of this residue vanish modulo p, since
the variables occur as pth powers. Thus its Hamiltonian
derivation is integral at p. Here R⁻ᵖ means exactly
s^(2p). The inner and outer brackets can be computed
before reduction on physical coordinates. Differentiating
identities such as g_σ² = h_σ² is valid there.

For l = p−2, before the extra flow derivative the top
frequency of the tide reduces to

    −c M_(p−2) h_σ^(p−2) (Y·g_σ) R^(−p).

Differentiate in Y along −D V. The derivative of R⁻ᵖ
vanishes modulo p. The frequency σ of D is σ i h_σ.
Division by σ i p for the primitive gives

    p χ_(2p+1) ≡ c M_(p−2) Σ h_σ^(p−1) (V·g_σ) R^(−p)   mod p.      (5)

This time differentiation in V need not kill the residue.

Here is a detailed check on other possible contributions.
Just before order 2p the transformed Hamiltonian is
integral through order 2p+4. Through this cutoff each
generator of order ≥ 2p can act at most once, and no two
of them can act on the same term. Only G₀, Z₂ and the
order-four term of n(A/k−m) can be targets. Brackets
with G₀ remove exactly the oscillatory part, and so
cannot alter the mean. The order-2p derivation is integral
by the preceding calculation. For order 2p+1 the inner
bracket with Z₂ is integral, since it differentiates by δ,
which cancels the primitive denominator. The outer bracket
has order 2p+4 and zero mean, as the A in Z₂ is invariant.
Thus the input at order 2p+2 is integral. Its primitive
can again act on Z₂ through the cutoff only by the inner
bracket, which is integral by the same argument. Later
generators can act only on G₀. In particular even if
the last primitive has further denominators, the final
mean Z is integral through the cutoff.

On applying the inverse steps to Z there is no order-zero
target. The only possible pole is therefore the negative
outer bracket of Z₂ with (5), divided by f m. Earlier
inverse steps of lower positive order cannot modify this
first residue, since they raise order and are integral.
The inverse preliminary map is the identity to leading
order as well. Now ∂_Y B = K e/R² and the outer bracket
carries 1/f. This proves (3). Finally for all sufficiently
large primes

    M_(p−2) ≡ (m₂−m₁) m²/(m₁ m₂) ≠ 0   mod p

by Fermat's identity on the two rational mass fractions.

## 4. Why no algebraic curve can be an exact formal tie

For an algebraic power series with algebraic number
coefficients all coefficients belong to one number field
and have only finitely many denominator primes. Indeed
use the minimum polynomial over the algebraic numbers
and the series substitution of note 74 section 6.
Its derivative has finite order j by separability. Replace
the unknown by its truncation below k plus tᵏ times a
new unknown, k > j. After division by t^(k+j) the equation
at zero is linear with nonzero slope. Recursion uses only
the finitely many constants of this polynomial equation
and the reciprocal of that slope. Use a common field and
set of denominators for every series, including i.

We can reduce these constants to the prime field for
infinitely many p, keeping the nonzero quantities in (1)
nonzero. To see this take an integral primitive element
of the number field. Express all needed constants including
the reciprocals in its powers with finitely many integer
denominators. Its monic minimum polynomial has roots
modulo infinitely many primes. Here is the elementary
argument. For a nonconstant integer polynomial f choose
a with f(a) ≠ 0. Given a finite list with product M,
the integer f(a+M f(a) k)/f(a) is one modulo each listed
prime and has magnitude above one for large k. Any prime
factor is new and gives a root of f modulo that prime.
Exclude all denominator primes. Evaluating the primitive
element at such a root defines the required reduction
on the ring of coefficients with denominators inverted.

Now take the coefficient of t^(a(2p+4)) in the series
in (2), with a the exponent in s = tᵃ. Multiply by p
and reduce. All earlier orders disappear by integrality.
In (3) use only constant terms of the input series.
Both h_σ^(p−1) equal one in the prime field. What remains
is

    − K c M_(p−2) e·(q−C)/f

at zero, nonzero by construction. This proves (2).
The argument concerns the formal equation. By itself
it would not exclude a single isolated exact parabolic
launch at a finite distance.
