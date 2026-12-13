# 116. No unresolved phases for sufficiently large reciprocal denominators

Use the family of [note 113](113-b-euler-phase.md) with
the physical masses and floor there. Fix any positive
rational b, positive integer r and positive integer B.
For each integer N use

    e = 1/N,        h = b/Nʳ,

and take **all** rational phases t in [1/2,1] and slopes s
in [−2,2] of height at most Nᴮ. There is N₀ such that for
every N ≥ N₀ **every one of these starts hits strictly or
escapes permanently without a hit**. No phase list is
excluded. There is an inverse power of N lower bound
on the distance in slope from the exact STAY graph.
The exponent can depend on the fixed b,r,B.

Here is the broader proposed theorem. Let H be the height
of a positive rational e, i.e. the maximum of the absolute
numerator and the positive denominator in lowest terms.
Fix γ > 1/2 and require

    e ≤ H^(−γ),       h = b eʳ,       height(t), height(s) ≤ Hᴮ.      (1)

Then for all sufficiently large H the same conclusions hold,
with H in place of N. Only 1/2 < γ ≤ 1 is of interest.
The finite test in note 113 section 6 with Q ≥ H gives a
definite answer on every such table for all sufficiently
large H. We do **not** have an effective upper bound for
the last exceptional H.

I read [note 115](115-b-bounded-phase-count.md), the polynomial
construction in [note 73](73-b-two-equations.md), the growth
rate calculation of [note 65](65-b-euler-exit.md) and note
113. I use Schmidt's Subspace Theorem. I read the statement
and remark in [Evertse's notes, Theorem 7.1, page 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2),
without checking a proof of the theorem. All the arguments
here are by hand, including the application of that theorem,
the curve argument and the joins to the earlier local exit
tests. This does not solve general Leaf B.

## 1. From an extremely close slope to a fixed algebraic curve

Write F for the exact separating slope at e,t,h. Use T
for a formal variable and put

    V(T,t) = S(T cos θ,T sin θ,b Tʳ),        t = tan(θ/2),

in the notation of note 115. We use two results there.

* V is transcendental over ℂ(T,t) by section 6, for this
  **fixed** b. The complex direction of section 2 is what
  allows the specialization of h.
* Truncated at any fixed order k−1, V(e,t) approximates F
  with error O_k(eᵏ) uniformly on the phase interval. Indeed
  take order k+r in section 1, before substituting h = b eʳ.
  Dividing the graph error by Ph costs at most a constant
  times e^(−1−r). Keep terms through order k−1 after
  expanding the rational functions of h at zero. This is
  an asymptotic statement and uses no convergence of V.

For a nonzero integer polynomial P(T,t,s) define its order
to be the first power of T with nonzero coefficient as a
function of t in P(T,t,V(T,t)). This is finite and additive
on products. For every C > 0 we can find such a P with

    order(P) > C deg P.                                            (2)

Take total degree at most d and demand vanishing below
k = floor(C d)+1. At degree n the series V has coefficients
in ℚ(λ)(t) whose t denominators divide (1+t²)ⁿ, with
numerators of degree at most 2n. Indeed the terms come
from at most n powers of sin θ and cos θ and coefficients
constant in t. Products have the same bound. After accounting
for the explicit powers of t in P and clearing denominators,
vanishing gives at most 4k(2k+d+1) rational linear conditions,
using note 65 for the degree four field. The number of
unknowns is (d+1)(d+2)(d+3)/6. For sufficiently large d a
nonzero kernel vector exists. Clear its denominators.

Obtain two coprime polynomials P₁,P₂ satisfying (2) as in
note 73 section 2. Namely after obtaining P₁ of order w,
use C+w for the next construction. Remove from its output
every factor shared with P₁, with repetitions. Each removed
factor has order at most w and degree at least one. Hence
(2) survives removal. Order of the remaining polynomial
is positive so it is nonconstant. We can use rational
factorization and clear denominators again. The number w
can be found by the formal recursion until a nonzero term
appears, by transcendence.

Choose C with γ C > 1+2B. Take an integer K larger than
C times both resulting degrees and at least two. For all
large H, a candidate satisfying (1) and

    |s − F| ≤ eᴷ                                                   (3)

must satisfy P₁(e,t,s) = P₂(e,t,s) = 0. In fact Pᵢ at the
candidate is O(e^min(K,order(Pᵢ))) by the uniform expansion,
whereas a nonzero value would have magnitude at least

    H^(−(1+2B) deg Pᵢ)

by the three rational denominators. The estimates contradict
each other for large H.

Eliminate t. If either polynomial is independent of t take
that polynomial. Otherwise their resultant in t is nonzero
since a common factor of positive t degree over ℚ(T,s)
would give a common polynomial factor by primitivity.
In either case there is a **fixed nonzero** polynomial
R(T,s) over the rationals vanishing on the candidates.
Even if leading coefficients drop on specialization, the
resultant still vanishes at a common finite root.

## 2. Four conjugate limits force enough sheets

Suppose infinitely many candidates exist. Their heights H
are unbounded by the other height bounds. Pass to a sequence
with H tending to infinity and e tending to zero. Their
slopes tend to

    s₀ = −2λ/(λ²+D−1)

by the constant term of V. Take a fixed irreducible rational
factor R₀ of R vanishing on a subsequence. It has degree
d ≥ 1 in s, since e takes infinitely many distinct values.
Its specialization R₀(0,s) is not identically zero by
irreducibility. It vanishes at s₀.

The number s₀ has four conjugates. Indeed λ has conjugates
λ,−λ,iω,−iω by note 65. The two real ones give opposite
nonzero reals, the other two opposite nonzero imaginary
numbers. The denominator for the latter is nonzero since
ω² > 9/4 > D−1. Thus the multiplicity m of s₀ in R₀(0,s)
satisfies 4m ≤ d.

For clarity we give the local branch argument. On a small
punctured complex disc in T the leading coefficient and
discriminant in s are nonzero, by irreducibility in
characteristic zero. The roots continue analytically along
paths there. Exactly m roots stay in a small disc about
s₀, counting by the argument principle on its boundary
where R₀(T,s) is uniformly close to R₀(0,s). Continuation
around zero permutes these m roots. Pass to a subsequence
on one branch over the positive real ray. If its cycle has
length a then 1 ≤ a ≤ m. Substitution T = uᵃ makes the
branch single-valued and holomorphic in the punctured disc.
It stays bounded there and extends holomorphically to zero.
Call the resulting function y(u). On our subsequence

    s = y(e^(1/a)),          d ≥ 4a.                               (4)

Its Taylor coefficients are algebraic. For example, given
the coefficients through degree n−1, insert their polynomial
plus uⁿ Z for s into R₀(uᵃ,s). The first nonzero coefficient
polynomial in u, viewed as a polynomial in Z, vanishes at
the next coefficient of y. It cannot be a nonzero constant.
This proves the assertion inductively starting with s₀.

## 3. The Subspace Theorem excludes the sequence

Take a large fixed integer n and use the M = (n+1)d monomials

    Tⁱ sʲ,           0 ≤ i ≤ n,       0 ≤ j < d.

There are M independent linear forms L₀,...,L_(M−1) in these
coordinates with algebraic coefficients such that the jth
combination on T = uᵃ, s = y(u) is O(uʲ). Indeed use the
successive Taylor coefficient rows through order M−2. At
each j the kernel for vanishing through order j−1 has
dimension at least M−j over the algebraic numbers. Choose
the forms successively from j = M−1 down to zero, retaining
independence. No rational independence of Taylor values is
needed here.

At each candidate multiply the vector of monomial values
by the common denominator

    D₀ = denominator(e)ⁿ denominator(s)^(d−1) ≤ H^(n+B(d−1)).

This gives a nonzero integer vector X of maximum norm at
most 2^(d−1) H^(n+B(d−1)). By (1) and (4),

    ∏ |Lⱼ(X)| ≤ Cₙ H^[ M(n+B(d−1)) − γ M(M−1)/(2a) ].

The exponent divided by M is negative for sufficiently
large n. Indeed its coefficient of n is

    1 − γ d/(2a) ≤ 1 − 2γ < 0.

Fix such an n. Hence the product is at most a constant
times ‖X‖^(−δ) for some fixed δ > 0. The Subspace Theorem
in the form cited above puts these integer vectors in a
finite union of proper rational linear subspaces. One
therefore contains infinitely many members of the sequence.
A defining rational linear form of this subspace gives a
nonzero polynomial in T,s of s degree strictly below d
vanishing on those members. That is impossible. It is
coprime to R₀ over ℚ(T) by irreducibility, so after clearing
denominators a Bézout relation would force a fixed nonzero
polynomial in T to vanish at infinitely many distinct e.

This excludes (3) for all sufficiently large H. In particular
the distance in slope exceeds eᴷ ≥ H^(−K). The bracket of
note 113 of width at most 2^(−H) eventually resolves every
pair. This gives no way to assert that a particular finite
table is past the last exception. The arithmetic conclusion
requires the special family and (1). It does not give a
decision procedure for every rational initial state.
