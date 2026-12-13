# 127. Equal masses and the next prime denominator

For equal inner masses the residue of [note 126](126-b-four-derivatives.md)
vanishes by symmetry. Here is a proposed formula for the next one.
The term at issue now includes interactions between **two** tides.
The sum of their contributions involves a polynomial solution of
the differential equation for the complete elliptic integral.
[Note 128](128-b-transverse-launches.md) uses the formula to
exclude formal ties for eccentric binaries with transverse motion.

I read [notes 122](122-b-eccentric-clock.md),
[124](124-b-prime-clock.md) and 126. No external source is used.
The order count, bracket computation, polynomial identities for
all primes and joins to the clock series are by hand.
[Chemlean](../b_even_sums.chem.py) checks scalar identities.
[Finite checks](../../tests/test_b_even_sums.py) use direct
Legendre products. A [radial check](../../tests/test_b_clock_residue.py)
uses the original energy series. Neither test proves the formula
for general orbits or arbitrary primes.

## 1. Formula

Use the notation and normalization of notes 124 and 126. Take
m₁ = m₂ = m/2, n = m/4, K = m+c, f = mc/K. For σ = ±1 set

    h = h_σ,     a = g_σ/h_σ,     x = a·Y/R,     a² = 1.

Use this calculation where both h's are nonzero. All squares
are bilinear. For an odd prime p let d = (p−1)/2 and write

    F_p(y) = Σ_(k=0)^d b_k² yᵏ,       b_k = binom(2k,k)/4ᵏ,
    S(x) = 1 − (−1)^d [F_p(x²) + 2x² F_p′(x²)]/2,
    Q_σ = −m S(x)/R + 3(a·V)²/2.

Recall B₀ = V·∂_Y − K Y/R³·∂_V. Fix any positive integer j.
For all sufficiently large primes p set N = 2p+2+3j. Then
pʲ J_k is integral at p for k ≤ N, reduces to zero below N
and at N satisfies

    pʲ J_N ≡ −4cm (−A)ʲ/(fm)
              Σ_σ h_σ^p (σ i)^(−j) (B₀ʲ Q_σ)(e,z).                (1)

Here evaluation sets Y = e, V = z, R = 1 **after**
differentiation. The prime bound can depend on j. As in
note 126 these computations work over the mass parameter
ring with inverses, allowing later substitution of series.
The reduction in (1) can be computed with i² = −1 even
if i is outside the prime field.

## 2. Where the residue starts

Apply the preliminary transformation and normalize below 2p
as in notes 124 and 126. Use the notation G₀ + Z + H of note
126, with H starting at 2p. Its high-frequency components are
integral through N for p sufficiently large compared with j.
The argument there still works since N < 3p and the preliminary
outer flow uses factorial indices at most N/3.

Again only frequencies σ p need be followed. An input at order
b needs at least j brackets of cost at least three to contribute
to (1). The order 2p+1 source is gone since the odd moment
vanishes. At order 2p the input reduces to a multiple of
h^p R^(−p). A first bracket costing at least three loses an
extra factor p by differentiation. A first inner bracket with
Z₂ costs two and cancels one division. To contribute at N it
would have to be followed by precisely j outer Z₂ brackets.
After cancelling the first division the expression reduces
to a multiple of B h^p R^(−p), killed by B₀ modulo p. Here
B = V²/2−K/R. This accounts also for repeated inner brackets,
since a second such bracket already costs too much.

Thus at N only the input H at b = 2p+2 followed by j outer
Z₂ brackets matters. Each bracket acts by −A B₀ and is paired
with a division by σ i p. The inverse transformation supplies
the minus sign as in note 126. To prove (1) it suffices to
compute the frequency σ p of this input modulo p, up to terms
killed by B₀. We claim it is

    4cm h^p R^(−p) (Q_σ − B).                                    (2)

## 3. A list of terms of small excess

Count excess as order minus twice the inner degree, as in
note 124. Frequency σ p at order 2p+2 requires excess at
most two. The static multipole l = p is absent. The dilation
of l = p−1 comes with k^p, k = (1+2fB/n)^(−1/2), whose
first correction is divisible by p. Of the single tides
only the second outer flow derivative of l = p−3 remains.
A single flow derivative has odd order.

An inner bracket adds two to the excess. Thus it can use
only two static terms. Brackets with G₀ are understood as
frequency operations. Z₂ is invariant, and a tide at order
2p has yet to be normalized, so no bracket with Z₂ enters
this part of H. The outer bracket adds one to excess and
two static tides have zero outer bracket. The double outer
bracket possibility starting with Z₂ and a tide loses at
least one unit of frequency from the invariant A factor
in Z₂. Indeed outer brackets only multiply inner factors,
and all resulting projections retain that factor. The
same exclusion holds for one outer bracket of Z₂ with
a flow derivative. This leaves precisely one outer
bracket of a static tide with a once shifted tide.

For bookkeeping, when two oscillating terms U,V are
normalized at distinct orders with U earlier, their cross
term here is {V,δ⁻¹ U}. Mean factors cannot supply the
required frequency since the other factor has degree < p.
If the orders coincide, use half of each orientation,
by expanding the exponential to second order including
its action on G₀. At frequencies adding to σ p the two
orientations agree modulo p since the two divisors have
opposite residues and the bracket is alternating. Neither
divisor vanishes in the pairs below. This permits either
ordering of a pair, once per unordered pair of components.

## 4. Computing the three contributions

Write P_l for Legendre polynomials and T_l for their
homogenizations in note 122. Set

    M_l = m 2^(−l) for even l,     M_l = 0 for odd l,
    W_l = R^(−l−1) T_l(Y/R,g_σ).

The top component of a static tide after removal of
−c M_l is H_l = h W_l. Its next component is
L_l = A W_l + h C·∂_g W_l. We use the frequency with
sign σ in each. All the high frequencies computed
below are extreme or one below extreme, as specified.

**One tide.** For l = p−3, P_l ≡ P₂ by the binomial
expansion in note 124, or the symmetry P_(p−1−k) ≡ P_k
proved below. Thus the top component including its
prefactor reduces to

    −4cm h^(p−2) R^(−p) [3(a·Y)²−Y²]/2.

Apply D² B₀²/2 using the leading shift of note 124.
The required D component is σ i h in each factor.
Factoring out 4cm h^p R^(−p), this gives

    [3(a·V)²−V²−K(3x²−1)/R]/2.                                  (3)

**Inner bracket.** Here l,k are even, at least two, and
l+k = p−1. We need one top and one next component. With
the bracket multiplied by n the table gives

    [h,A] = σ i h,   [g,A] = σ i g,
    [h,C_j] = σ i g_j,   [g_i,C_j] = σ i h δ_ij.

All brackets among h,g vanish by frequency. Thus

    [H_l,L_k]/(σ i)
       = h(l+k+1) W_l W_k + h³ ∂_g W_l·∂_g W_k.

The first term vanishes modulo p. Use {L_k,δ⁻¹ H_l}
and sum over l, so the remaining weight is −1/(l+1).
This counts each top and next choice once including
when l = k. The gradient product is symmetric, giving
the averaged weight 1/[2l(l+1)] modulo p.

To evaluate it, the gradient of T_l at g = h a is
h^(l−1) times l P_l a + P_l′(e−x a), with e = Y/R.
Use k ≡ −l−1 and P_k ≡ P_l. Since M_l M_k ≡ m² and
n = m/4, after the same factor as in (3) we get

    c S₀(x)/R,      S_δ(x) = ½ Σ_(l even, 2 ≤ l ≤ p−3−δ)
       [−P_l P_(l+δ) + (1−x²) P_l′ P_(l+δ)′/((l+1)(l+δ))].       (4)

**Outer bracket.** Here l+k = p−3. Take the top of
the shifted l component, −σ i h V·∂_Y H_l. The bracket
of H_k with its primitive supplies

    −h³ ∂_Y W_k·∂_Y W_l / [f(l+2)].

Both moments and c² still multiply this. Since k ≡ −3−l,
the symmetric weight is

    ½ [−1/(l+2) − 1/(k+2)] ≡ ½ [1/(l+1) − 1/(l+2)]
                            = 1/[2(l+1)(l+2)].

The gradient of W_l is hˡ R^(−l−2) times

    −(l+1)P_l e + P_l′(a−x e).

Use P_k ≡ P_(l+2) and M_l M_k ≡ 4m². After taking out
the common factor as before the contribution is K S₂(x)/R.
Combining (3) and (4) with S₀ = S and S₀+S₂ = (1+3x²)/2
now gives (2).

## 5. Two polynomial sums

Here is a derivation of both identities in section 4. Use the
average over θ on a circle, written ⟨ ⟩. Applied to polynomials
in cos θ it is the Laurent constant term under
cos θ = (t+t⁻¹)/2. In particular reduction modulo p is legal
for coefficients integral at the odd prime.

For u = x²+(1−x²)cos θ, let E_l = −⟨(1−cos θ) P_l(u)⟩.
For l > 0 over the rationals we have

    E_l = −P_l(x)² + (1−x²) P_l′(x)²/[l(l+1)].                    (5)

For detail, first use u = xy + √(1−x²)√(1−y²) cos θ with
x,y in (−1,1). Applying

    ∂_x ((1−x²) ∂_x) + (1−x²)⁻¹ ∂_θ²

to P_l(u) gives −l(l+1)P_l(u). Indeed on u it gives −2u
and the squared gradient is 1−u², so use the Legendre
equation. This equation follows by differentiating the
generating function of note 122. The average is polynomial
in x and satisfies the same Legendre equation with no θ
term. It must be P_l(x) P_l(y), by setting x = 1 and
comparing leading powers for uniqueness. The average
weighted by cos θ has the form √(1−x²) times a polynomial
v(x). By integration by parts twice,

    (1−x²)v″ − 4x v′ + [l(l+1)−2]v = 0.

Thus v is a multiple of P_l′ by differentiation and leading
powers again. At x = 1 it equals √(1−y²) P_l′(y)/2 by
expansion. Use P_l′(1) = l(l+1)/2 from the Legendre
equation and set y = x to get (5).

For S₀ take half the sum of E_l over even indices excluding
0 and p−1 in [0,p−1]. For S₂ take half the sum over odd
indices excluding 1 and p−2. For the latter use m′ = l+1
in (4), put P = P_(m′), U = (1−x²)P′ and substitute

    P_(m′−1) = xP + U/m′,        P_(m′+1) = xP − U/(m′+1),
    P_(m′−1)′ = xP′−m′P,         P_(m′+1)′ = xP′+(m′+1)P.

These follow by comparing generating function coefficients.
The summand inside the brackets becomes (5) at m′.

Through t^(p−1) the Legendre generating function reduces
to (1−2ut+t²)^d. Indeed the binomial coefficients agree
through that degree, since d ≡ −1/2. The polynomial is
reciprocal, proving P_(p−1−l) ≡ P_l. At t = 1 the full sum
gives [2(1−u)]^d. Its average weighted by 1−cos θ vanishes,
since ⟨(1−cos θ)^(d+1)⟩ = binom(p+1,d+1)/2^(d+1) ≡ 0.
The four omitted terms are twice E₀ and twice E₁ modulo p.
Thus S₀+S₂ = −E₀−E₁ = (1+3x²)/2.

The even part also uses t = −1. Thus

    S₀ = 1 − ¼ ⟨(1−cos θ) [2(1+u)]^d⟩.

Write y = x² and v = sin²(θ/2). Then 2(1+u) = 4(1−v+yv).
Use ⟨v^a (1−v)^b⟩ = b_a b_b / binom(a+b,a), by integrating
the derivative of sin^(2a−1) cos^(2b+1) over the half angle
and iterating, with the pure powers given by the constant
term. The coefficient of yᵏ in the average above is

    2·4^d (k+1)/(d+1) b_(k+1) b_(d−k)
       ≡ 2(−1)^d (2k+1) b_k².

Here 4^d ≡ 1 and b_j ≡ (−1)^j binom(d,j) through index d.
This proves S₀ = S without evaluating at any special x.

## 6. A check against the original recurrence

Take the radial specialization with masses 1,1,1 and A = 2,
e = 1, z = 2. Here g_σ = h_σ, S(1) ≡ 3/4 by (4), and
Q_σ = (3K−3m/4)/R + 3B. At p = 7, r = D = 2 gives
h_σ = −σ i. Equation (1) predicts 7 J₁₉ ≡ −360 ≡ 4.
At r = 4, D = 0 both h's are one. Using
B₀²(1/R) = 2z²+K at the radial unit point predicts
49 J₂₂ ≡ 3960 ≡ 5. The exact radial recurrence gives
both values. This is only an algebra check.
