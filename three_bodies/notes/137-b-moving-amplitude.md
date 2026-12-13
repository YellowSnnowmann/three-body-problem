# 137. The velocity perturbation can vary on each launch

Use the rational family of [note 113](113-b-euler-phase.md)
and [its Python generator](../b_euler_phase.py), with the same
three unequal masses and floor 1/1000. The eccentricity e,
phase parameter t, perturbation parameter h and slope s are
rational. Write H for the height of e. Height means the
maximum of absolute numerator and positive denominator
after reduction.

Fix 1/2 < γ ≤ 1 and positive integers B and L. Here is a
proposed strengthening of [note 116](116-b-reciprocal-eccentricity.md).
There are η > 0, h₀ > 0, a positive integer K and H₀ such
that the following holds for H ≥ H₀. Take

    0 < e ≤ H^(−γ),       0 < h ≤ h₀,
    1/2 ≤ t ≤ 1,          −2 ≤ s ≤ 2,
    heights of h,t,s ≤ Hᴮ.

Suppose **some** nonzero integer polynomial of total degree
≤ L and maximum absolute coefficient ≤ H^η vanishes at (e,h).
It can be chosen separately for every start. Then

    |s − F(e,t,h)| > eᴷ,                                          (1)

where F is the separating slope in note 113. Every such
launch gives a strict hit or a permanent safe escape. The
finite test of note 113 section 6 with Q = Hᴮ distinguishes
them since its bracket has width at most 2^(−Q) and
e ≥ 1/H. [Note 138](138-b-euler-refinement.md) implements a
different refinement with the same error guarantee and
gives a polynomial time bound on this promise.

For example take e = 1/N. One can vary h = b/Nʳ with the
phase and slope, for positive rational b of height at most
N^η and 1 ≤ r < B, r ≤ L. Use the equation given by
clearing h−b eʳ. One can also take **all** small h of
height at most N^η by a linear equation in h alone. Decrease
η below one for these examples. The constants are ineffective.
In particular this is no last-exception test at a given N.

I read notes 113, [115](115-b-bounded-phase-count.md) and 116,
and the statement and remark of Schmidt's Subspace Theorem
in [Evertse's notes, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I did not check its proof. The use of the local exit graph,
series specialization, elimination and arithmetic argument
below are by hand.

## 1. What a counterexample sequence would give

If the conclusion fails, take η = h₀ = 1/j, K = j and
H₀ tending to infinity. This gives a sequence with h → 0,
with slope error at most eʲ, and with nonzero relations
A(e,h) = 0 whose coefficient vectors b have fixed length
and entries of height H^o(1). Include zeros for missing
monomials. After passing to a subsequence, every polynomial
over the algebraic numbers in the entries e,h,t,s,b either
vanishes eventually or is eventually nonzero. Enumerate
these countably many polynomials and use nested infinite
subsequences followed by a diagonal. We use equalities
of sequences up to eventual equality. The resulting ring
of polynomial values has no zero divisors and we can
take its fraction field.

Let k = ℚ(b) inside this field. Every element of k has
rational values of height H^o(1), by the height rules for
fixed sums, products and divisions. A nonzero element of
k with fixed algebraic numbers adjoined has absolute value
at least H^(−o(1)) and at most H^o(1) eventually. For
the lower bound clear denominators to algebraic integers
in a fixed number field and bound all other conjugates.
In particular e is transcendental over k. A nonzero
polynomial relation in e over k would have a first nonzero
term dominating all higher terms. Thus A makes h algebraic
over k(e).

Put c = cos θ = (1−t²)/(1+t²), v = sin θ = 2t/(1+t²).
Use S from note 115 and write

    V(T,t,h) = S(T c,T v,h),      s₀ = −2λ/(λ²+D−1)

with λ,D as in note 113. On the sequence, for every fixed m,

    s = V_<m(e,t,h) + Oₘ(eᵐ),           s−s₀ = O(e).              (2)

Here the subscript keeps powers of T below m. Indeed use
the threshold estimate of note 115 section 1 at order
larger than m+B/γ+1 to absorb Hᴮ, then drop the extra
terms, uniformly bounded after division by eᵐ. The
constant term s₀ has degree four by note 116 section 2.

## 2. If e and h are algebraically independent over ℚ

We claim s is algebraic over k(e). First V is transcendental
over ℂ(T,t,h). Otherwise clear denominators in a relation,
remove all common powers of h and specialize at h = 0.
The coefficients are regular there. This contradicts note
115 section 6 at perturbation coefficient zero, using its
highest Fourier coefficient argument.

For every C > 0 there is a nonzero integer polynomial P
in T,t,h,s with

    order_T P(T,t,h,V) > C deg P.                                 (3)

Indeed use total degree ≤ l, demanding vanishing below
m = ⌊C l⌋+1. By note 115 section 1 each coefficient through
that order of each substituted monomial has a common
denominator dividing

    (1+t²)^m (1+κ h² (1+s₀²))^(O(m+l)),

where κ is the fixed inertia ratio there. The cleared
degrees in t,h are O(m+l). This follows by adding orders
in a product and allowing one constant cost per factor.
All coefficients lie in the fixed quartic field. Thus
there are O(m(m+l)²) rational conditions on order l⁴
unknowns. Clear denominators of a nonzero solution.

Obtain two coprime such polynomials. If the first has
finite order w after substitution, use C+w for the
second and divide out all factors shared with the first
with their full multiplicities in the second. Each costs
at most w in order by additivity. The resulting polynomial
still satisfies (3), so it cannot be constant.

Take γ C > 1+3B. Both polynomials vanish at e,t,h,s
by (2), since a nonzero rational value has magnitude at
least H^(−(1+3B) deg P). The order bound is uniform on
the real box by the displayed denominators. Eliminate t
by the resultant, or take an equation already independent
of t. Coprimality gives a nonzero polynomial in T,h,s.
Since e,h are algebraically independent over ℚ it gives
a nonzero equation for s over ℚ(e,h). This proves the
claim since h is algebraic over k(e).

## 3. If e and h are algebraically dependent over ℚ

Take an irreducible equation over ℚ. Its h degree is positive
since e takes infinitely many values. As in note 116 section 2
we can pass to a branch along the positive ray and write

    e = uᵃ,       h = y(u),       y(0) = 0

for an integer a ≥ 1 and a convergent algebraic series y.
Indeed the roots continue with finite permutation around
a sufficiently small punctured disc avoiding zeros of the
leading coefficient and discriminant. A common power kills
the permutation. The polynomial root bound leaves at worst
poles, excluded on this branch by h → 0. All coefficients
belong to one number field. For this last point take the
finite order r of the derivative in h on the branch, using
separability. Beyond order r, changing the coefficient
of uⁿ first changes the equation at order n+r by a nonzero
fixed multiple. Recursion uses just the starting coefficients,
algebraic by successive extraction of the first nonzero
coefficient polynomial as in note 116.

The series V(uᵃ,t,y(u)) is transcendental over ℂ(u,t).
For detail put z = exp(iθ), so t is a rational function
of z with a rational inverse over ℂ. A term of degree n
in u has Laurent exponents j in z with a |j| ≤ n.
Replace z by w/uᵃ. We obtain a series in u with coefficients
in ℂ((w)). Indeed for each fixed remaining u power the
w exponents are bounded below, and each pair of exponents
has a unique preimage. Multiplication agrees coefficient
by coefficient. Its constant term in u is

    S(w/2,w/(2i),0),

since every positive power of y costs positive u order.
This is transcendental by note 115 section 2. In a proposed
polynomial relation in u,z and the series, the substituted
polynomial coefficients are Laurent polynomials. Divide
out their least u power before setting u to zero to get
a contradiction.

Now construct two coprime integer polynomials in **T,t,s**
by the same dimension argument as in section 2 with order
measured in u after T = uᵃ. Through order m the coefficients
after substitution have t denominators dividing (1+t²)^m
and cleared degrees O(m+l), over a fixed number field.
This gives O(m(m+l)) conditions against order l³ unknowns.
Take order greater than C times degree with γ C/a > 1+2B.
Use (2) and the convergent y at each fixed truncation to
conclude exact vanishing at e,t,s. Eliminate t to see that
s is algebraic over ℚ(e), proving the same claim as before.

## 4. A rational slope with slowly varying coefficients

We finish by showing that (2) is incompatible with s
algebraic over k(e). Choose a polynomial R(T,Z) over k
of Z degree d minimal for R(e,s) = 0, with all common
powers of T removed. Thus d ≥ 1 and R(0,Z) is nonzero.
By the lower bound of section 1 we have R(0,s₀) = 0.
If m is its multiplicity at s₀ then

    4m ≤ d.

Indeed the coefficients specialize to rational numbers
on every sufficiently late sequence member. The same
vanishing derivatives therefore hold at all four conjugates.

Over k with algebraic constants adjoined, set W = Z−s₀.
Let r be the lowest total degree of R(T,s₀+W) in T,W.
Thus 1 ≤ r ≤ m. In the space of polynomials truncated
below total degree j, imposing this equation leaves
dimension at most r j. For j ≥ r subtract the count
of monomials below degree j−r from the count below j,
since multiplication by R is injective up to that order.
For j < r the bound holds directly.

Fix n and consider the M = (n+1)d monomials

    Tⁱ Zᵖ,       0 ≤ i ≤ n,        0 ≤ p < d.

For 1 ≤ j ≤ J = ⌊M/r⌋, reduce their jets modulo R and
terms of order ≥ j as just described. This gives at most
r j linear rows over the extended field. Zero in these
rows at a formal combination means that combination is
a polynomial multiple of R up to order ≥ j. We next
replace the moving coefficients by fixed algebraic ones.

Let U_l be the rational span of all monomials of degree
≤ l in the coefficient tuple b. Choose a monomial basis
including 1. Its dimension D_l is unchanged over the
algebraic numbers, since evaluation is on rational tuples
and a dependence splits on a number field basis. Multiply
each of the M monomials above by every element of this
basis, giving N = M D_l coordinates.

After clearing denominators in the finitely many rows
for each j, their entries are polynomials in b over the
algebraic numbers of degree ≤ c for one c fixed after n.
Consequently for combinations of the N coordinates with
**constant algebraic** coefficients, vanishing in those
rows imposes at most r j D_(l+c) scalar conditions.
Indeed expand each resulting polynomial value in a basis
of U_(l+c). A combination satisfying them evaluates at
e,s to a number bounded by

    H^o(1) eʲ.

The multiple of R vanishes exactly and all remaining
terms contain at least j factors from e,s−s₀. Their
coefficients are fixed elements of k with algebraic
constants adjoined. All denominators are eventually
nonzero by the initial subsequence choice.

The solution spaces are nested by their definition modulo
successive orders. Starting from j = J and extending bases
downwards to j = 0 gives N independent linear forms with
algebraic coefficients and orders adding up to at least

    Σ_(j=1 to J) max(0, N − r j D_(l+c)).

For any ξ > 0 we may take l so that D_(l+c) ≤ (1+ξ) D_l.
Otherwise iteration would force exponential growth, whereas
the number of monomials grows polynomially. Dividing the
sum by N, the average order is therefore at least

    M/(2r(1+ξ)) − 1.

For example sum 1−x/A over positive integers up to A,
with A = M/(r(1+ξ)), and compare to its integral.
Take ξ small enough that 2γ/(1+ξ) > 1. Then choose n
large and l as above. Since d/r ≥ 4 the average order
times γ strictly exceeds n+B(d−1).

Clear the coordinate vector to an integer vector X using
the denominators of e,s to powers n,d−1 and the finitely
many denominators of the chosen b monomials. This costs
at most H^(n+B(d−1)+o(1)), also bounding ‖X‖ up to a
fixed factor and H^o(1). Thus the product of absolute
values of the N forms is at most H^(−δ) for some δ > 0
eventually. The vector contains a cleared constant 1.
Schmidt's Subspace Theorem now puts these integer vectors
in finitely many proper rational linear spaces, by taking
a sufficiently small positive power of ‖X‖ in its bound.

A rational equation from one such space holds infinitely
often, hence eventually by our subsequence choice.
It gives a nonzero polynomial over k in T,Z of Z degree
below d by independence of the b monomials. It remains
nonzero as a polynomial in Z at e since e is transcendental
over k. Vanishing at s contradicts minimality of d. This
proves (1) and the proposed result.

There is no fixed relation required between the different
launches. There is still a restriction on the degree and
coefficient size of an equation at each launch. Allowing
arbitrary polynomial height in h without that restriction
is open here. The conclusion addresses this local Euler
family only.
