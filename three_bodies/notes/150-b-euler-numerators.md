# 150. A necessary prime condition on the eccentricity numerator

Use [note 149](149-b-euler-slow-count.md) for any fixed
0 < γ ≤ 1 and integer B ≥ 1. All three rational launch parameters
t,h,s are still free in the table. Write e = n/H in lowest terms.
Let D = 60224/27675. Call a prime eligible if it does not divide
27675 and the following polynomial has a root modulo the prime.

    Z⁴ + (2−D) Z² + (1+2D)(1−D).                                 (1)

Fix any finite set S of primes to ignore. Write n₊ for the product
of the **full prime powers** in n at eligible primes outside S.
Here is a proposed necessary condition on every candidate of
sufficiently large H. For each fixed 0 < ε < 1,

    n₊ > (1/e)^(1−ε).                                              (2)

Thus for every fixed γ > 0 the finite test eventually decides
every launch whose numerator uses just primes in S and ineligible
primes. The denominator can be arbitrary subject to the table.
This also allows an extra eligible factor up to H^(γ/2), by taking
ε = 1/2. The last exception is ineffective. The test itself needs
no factorization and gives a sound decision or error bound even at
smaller heights in its domain.

A second conclusion concerns the form of any infinite sequence of
candidates. After passage to a subsequence **all four parameters
are rational functions of one rational number**. The functions
satisfy the formal separating equation to every order at one real
algebraic parameter. A curve of genus one cannot account for such
a sequence.

I read notes [116](116-b-reciprocal-eccentricity.md),
[146](146-b-euler-full-table.md) and 149. I read the following
statements, without checking the full proofs.

* The smooth curve and function field correspondence in the
  [Stacks Project, Theorem 53.2.6](https://stacks.math.columbia.edu/tag/0BXX),
  the [genus zero criterion](https://stacks.math.columbia.edu/tag/0C6U)
  and the [degree and étaleness of multiplication on abelian
  varieties, Lemmas 39.9.8–9](https://stacks.math.columbia.edu/tag/0BF9).
* Faltings's theorem as [Theorem 1.1 in Poonen's notes](https://math.mit.edu/~poonen/papers/p-adic_approach.pdf#page=1)
  and the genus one and Mordell–Weil statements on [slide 12 of
  his introduction](https://math.mit.edu/~poonen/slides/rational.pdf#page=12).
* Schmidt's Subspace Theorem and the remark on ineffectiveness
  in [Evertse, Theorem 7.1](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
  I also read [Bugeaud, Evertse and Győry, Proposition 3.1](https://arxiv.org/pdf/1708.08290#page=13)
  and its argument from the p-adic Thue–Siegel–Roth theorem,
  without checking that underlying theorem.

The curve argument, prime bound and joins to the earlier notes are
by hand. [Python](../b_euler_prime.py) checks individual primes
and contributions from a supplied list. [Tests](../../tests/test_b_euler_prime.py)
compare with direct evaluation. No finite prime test here
independently certifies a fate.

## 1. One curve

Take a sequence of candidates with H tending to infinity. As in
note 137 section 1, pass to a subsequence so polynomial identities
over the algebraic numbers on the tuple hold eventually or fail
eventually. The field over ℚ of these sequences has transcendence
degree one. Indeed w tends to zero through positive values and
the equations A₁,A₂,A₃ of note 149 make x,y,s algebraic over ℚ(w).
The energy identity gives e and then P,t,h are algebraic by the
recovery formulas there. The algebraic constants of this field
are just ℚ since each element specializes to rational numbers.

Take a smooth projective model X over ℚ. Equivalently use a
primitive element of this finite extension of ℚ(e), take the
plane model and resolve its finitely many exceptional points
by normalization. There is a common open set on which the two
models are isomorphic, with all parameter functions regular.
The sequence gives infinitely many rational points on this open
set. Indeed the primitive element is a rational expression in the
tuple and its equation as well as the inverse expressions hold
eventually. Any fixed denominators nonzero in the field are
nonzero eventually. The curve is geometrically integral since
the constants are ℚ in characteristic zero. Alternatively a
geometric factorization into distinct conjugate components
would put all rational points at their finite intersections.

Write T for the function e on X. It is nonconstant. Faltings
excludes genus above one. To exclude genus one we need also
the speed at which T tends to zero.

## 2. Pulling the approximation back to a high degree map

Here is the height estimate we need. On a smooth projective
geometrically integral curve over ℚ let T have degree d. Suppose
infinitely many rational points with distinct positive values of
T approach a zero of order a, with T ≤ height(T)^(−γ). Then

    γ d ≤ 2a.                                                       (3)

Indeed take a primitive element Z for the function field over
ℚ(T). It may be made regular at all zeros of T by multiplying
by a power of T. Its values have height ≤ Hᴮ¹ for some fixed B₁
and large H = height(T). To see this evaluate a fixed integer
polynomial equation at T after clearing denominators. Outside
finitely many values the leading and constant coefficients are
nonzero integers of polynomial size, so the rational root bound
applies. Take Z nonzero.

Near the zero use the local coordinate z with T = zᵃ, absorbing
a nonvanishing analytic factor by taking its a-th root. Then Z
is analytic in z with algebraic Taylor coefficients, by the
polynomial recursion of note 116 section 2. The argument of
section 3 there applies without its condition 4a ≤ d. Use the
M = (l+1)d monomials Tⁱ Zʲ with 0 ≤ i ≤ l and 0 ≤ j < d.
The nested vanishing spaces of their jets give independent
algebraic forms of respective orders at least 0 through M−1.
Clear each point's vector to integers at cost H^(l+B₁(d−1)).
The product bound has exponent

    M (l+B₁(d−1) − γ(M−1)/(2a)).

If (3) fails this is negative for large fixed l. The Subspace
Theorem gives a proper rational linear relation infinitely often,
impossible since the indicated monomials are independent in the
function field and a nonzero rational function has only finitely
many zeros. This proves (3).

If X has genus one, choose a rational point as origin. By
Mordell–Weil, for every positive integer m there are finitely
many classes modulo multiplication by m. On a subsequence our
points are Q + [m]R for one fixed rational Q and rational R.
On the source curve the pulled back function T has degree m²d.
The multiplicity of every zero is at most d because this map is
unramified. Pass to a convergent subsequence of the R on the
compact complex curve. Its limit is a zero of the pulled back
function, with the same approximation inequality on its values.
Choose m with γ m² > 2 to contradict (3).

## 3. A rational parameter and its four conjugate values

The remaining curve has genus zero and a rational point, hence
is the projective line over ℚ. Write v for a rational parameter.
Pass to a subsequence tending to a zero θ of T, finite after a
rational coordinate change. The function s tends to s₀ of note
146, so it is regular at θ with s(θ) = s₀. Consequently

    ℚ(λ) = ℚ(s₀) ⊆ ℚ(θ),        k = [ℚ(θ):ℚ] ≥ 4.

Here λ is the positive root of (1), and s₀ has degree four by
note 116. All coordinates bounded on the sequence extend
regularly at θ. Write a for the multiplicity of this zero of T.
In particular x,y,w vanish there to order at least a by their
bounds O(e). The formal identity

    s(v) = L(x(v),y(v),w(v))

holds at θ. For every fixed m, the difference from the truncated
series is O(eᵐ) on the sequence by note 149. Its Taylor expansion
must vanish through orders below am, since a smaller nonzero
leading term would dominate on that sequence. This gives the
identity at every order, without assuming L convergent.

## 4. Primes coming from the zero of T

Write v = i/j in lowest terms, j positive, and M = max(|i|,j).
The function T is a quotient of two integer binary forms of the
same degree with no common projective zero. At primitive pairs
their common divisor is bounded. Indeed use a polynomial Bézout
identity after setting one variable to one, clear denominators
and homogenize. The divisor divides a fixed constant times a
power of j. Reversing the variables gives the same bound with
i and the coprimality proves the assertion.

Let F be the homogenized primitive minimal polynomial of θ.
Then Fᵃ divides the numerator form over ℚ, hence over ℤ by
primitivity. Up to a bounded divisor, F(i,j)ᵃ therefore divides
the reduced numerator n. Enlarge the ignored finite set S for
the proof to include the primes of that bounded divisor, the
leading coefficient of F and 27675. Also ignore denominator
primes of a fixed rational polynomial expressing λ in θ.
Outside a further finite set, every prime dividing F(i,j) is
eligible. Indeed j is invertible there and i/j is a root of
F(X,1) modulo the prime. Substitute the polynomial for λ into
(1). The result is a multiple of F(X,1) over ℚ, and we can
ignore all primes in the denominators of this identity.
Thus the substitution gives a root of (1) modulo the prime.

For any δ > 0 the part of |F(i,j)| outside this enlarged set
is at least a positive constant times M^(k−2−δ) by Proposition
3.1 cited above. Its hypotheses hold since F has degree k ≥ 4,
nonzero discriminant and a nonzero value at every primitive
rational pair. The same estimate gives

    |v−θ| ≥ c M^(−2−δ)

since |F(i,j)| ≤ C Mᵏ |v−θ| near θ. Thus, with constants that
can depend on the chosen curve and δ,

    n₊ ≥ c₁ M^(a(k−2−δ)),          1/e ≤ c₂ M^(a(2+δ)).

Take δ small enough that 2−δ > (1−ε)(2+δ). This proves (2)
on the subsequence for large M. If the claim failed at arbitrarily
large H we could have started with a sequence violating (2),
a contradiction.

The prime restriction can ignore infinitely many different primes.
For example away from the denominator, 2 and discriminant primes,
if 9D²−8D is a nonsquare modulo a prime then the quadratic in Z²
cannot have a root there. Eligibility is necessary only for the
large divisor in (2). It does not suffice for any launch to stay.

There are infinitely many such nonsquare primes. The discriminant
has square class 2·61·73·941 by the exact fraction in note 65.
Given a finite list of primes choose a positive odd integer M
congruent to 5 modulo 8 and to 1 modulo every odd prime on the
list or dividing the displayed square class or 27675. The Chinese
remainder theorem allows this. By quadratic reciprocity each of
the three odd factors has Jacobi symbol +1 modulo M since all
are 1 modulo 4, while 2 has symbol −1. A prime divisor of M
must therefore give symbol −1 for the discriminant. It is outside
the prescribed list.

## 5. When the numerator is squarefree or prime

If n is squarefree outside a fixed S, then on the subsequence
above a = 1. Indeed |F(i,j)| has an unbounded part outside the
enlarged S and its a-th power divides n there. Consequently the
map T has degree d ≤ 2/γ by (3). In particular if γ > 2/5 it
has degree four, and ℚ(θ) is exactly ℚ(λ).

If n is prime the numerator form of T is a constant times F
even without that last restriction on γ. To see this write it
as F G. The form G does not vanish at (θ,1) since a = 1.
Any positive degree for G gives |G(i,j)| tending to infinity
since i/j tends to θ and j tends to infinity. But the product
has absolute value n times a bounded integer and both factors
would tend to infinity. This is impossible for prime n since
one factor must be divisible by n. In this case d = k is a
multiple of four. These restrictions concern any infinite
sequence after passage to a subsequence. They give no converse.
