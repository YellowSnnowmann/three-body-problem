# 115. Only a bounded number of unresolved phase and slope pairs

Use the rational inputs of [note 113](113-b-euler-phase.md).
Here is a proposed sharper count **as the eccentricity tends
to zero**. Fix any α > 0. Take one positive e and one positive
h for a whole table of phases 1/2 ≤ t ≤ 1 and slopes
−2 ≤ s ≤ 2. Require

    height of each of e,h,t,s ≤ Q,       e ≤ Q^(−α),      h ≤ h₀.

Height bounds the numerator and denominator in lowest terms.
There are constants h₀ > 0 and B depending only on α and the
fixed problem data such that for all sufficiently large Q
**at most B pairs** remain undecided by the finite test of
note 113 section 6. Thus at most B of the pairs can stay.
The test distinguishes a strict hit and a safe permanent
escape on every other pair. In particular one can take
h tending to zero at any rate consistent with the height
condition. There is no exclusion of particular algebraic
curves in the e,h plane.

The result with fixed e in note 113 has a different range.
Here we allow a polynomial approach to the circular orbit
at the same time as the table grows. The bound can be very
large. We have no test of equality at all the remaining
points.

I read the estimates in [note 68](68-b-stay-graph.md),
the high order calculation of [note 72](72-b-growing-series.md),
the two-polynomial argument of [note 73](73-b-two-equations.md),
and notes 113 and [114](114-b-phase-reversal.md). No external
paper is used. The argument is by hand throughout, including
the joins to the earlier local decision results. The
auxiliary polynomials are for the coverage proof only.

## 1. A series in two common coordinates

Use C = e cos θ, P = e sin θ and D,λ,ω as in note 113.
Write 𝕂 for the degree four field ℚ(λ), and use the
six-dimensional radial chart Y of note 114. We first
construct a formal series

    S(C,P,h) = s₀ + terms of positive degree in C,P,
    s₀ = −2λ/(λ²+D−1).

Its homogeneous term of degree j has coefficients rational
in h over 𝕂 and regular at h = 0. In fact these coefficients
have a common denominator R(h)^(O(j+1)) for some fixed
polynomial R with R(0) nonzero and numerator degrees O(j+1).
The same linear bound works through any order k with a
common denominator of exponent O(k+1).

Here are the construction and estimates. Use the formal
invariant graph in radial coordinates. Split Y into the
growing scalar b = l Y and c = Π Y as in note 114, with
linear field A. Solve for

    W(Y) = b − g(c),        g = O(|c|²),        D_flow W = K W.     (1)

As in note 72 section 6, first impose vanishing of the
derivative at b = g(c). At degree j the operator on the
unknown homogeneous polynomial v is λ v − Dv[A c]. Its
eigenvalues have positive real part since no growing mode
occurs in c. The field coefficients of Newton's equations
in this chart are rational at each Taylor order by the
rational reference distances. Thus the solution is unique
over 𝕂. Formal division by b−g(c) gives K with K(0) = λ.
On the common plane with all four shape entries zero, g
vanishes identically. That plane is invariant and the same
recursion restricted to it has zero forcing at each order.

Substitute the launch of note 113 into W, using r = 1/(1+C).
Every shape entry is divisible by Ph, so W is divisible by
Ph. Its quotient has constant term in C,P equal to

    2 ((λ²+D−1)s + 2λ) / ((1+η h²(1+s²)) 2λ(λ²+ω²)).

The zero s₀ is simple. Solving the quotient equal to zero
formally for s gives S. More explicitly expand the quotient
in C,P and s−s₀. At total degree n the rational coefficients
have denominator a power of R = 1+η h²(1+s₀²) and numerator
degree and denominator exponent bounded by a constant times
n+1. This follows by geometric expansion of the launch
fractions, using W only through degree n+1. Removing Ph
does not introduce a pole at zero. Divide by the nonzero
slope of the constant term and move the higher terms to the
other side. This changes the bounds by a fixed amount.

To see linear growth after implicit solution, represent
each substitution by a rooted tree. At a vertex a term of
degree a in C,P and degree b in s−s₀ contributes a and
has b children. The terms (a,b) = (0,0),(0,1) are absent.
In a tree of total degree j the sum of all a is j. There
are at most j vertices with a positive and at most j−1
others since each other vertex has at least two children.
The sum of all b is the number of edges. Thus the sum of
a+b+1 is O(j). Multiplying and then putting all terms over
one power of R proves the asserted bounds.

Let S_k keep terms of degree < k in C,P. For every fixed
k ≥ 1 and all large Q an unresolved pair satisfies

    |s − S_k(C,P,h)| ≤ O_k(Q eᵏ + 2^(−Q)).                        (2)

To verify the expansion on the actual threshold, the STAY
orbits in the radial chart remain O(e) for all positive
time. Indeed at launch their size ρ is at most 2e. In the
notation of note 68 section 1 their growing coefficient
has magnitude at most .00001·14 times their size by the
cutoff graph. The decaying coefficient up to any time
is bounded by 13ρ plus 13·10⁵/λ times the square of the
maximum size so far. Use (1) of that note and the bound
33·10⁻²⁴ on size to absorb the two small terms, giving
maximum size at most 1000ρ. This uses only the graph on
the trajectory, independent of how small h is.

For W truncated through degree k the derivative along this
motion is the truncated W times λ+O(e), plus O_k(e^(k+1))
by (1). Integrate back from arbitrarily large time, using
boundedness and the multiplier at least one, to get
W_truncated = O_k(e^(k+1)) initially. Divide by Ph with
P ≥ 4e/5 and h ≥ 1/Q. The resulting quotient is analytic
also at h = 0 and agrees with the formal quotient through
degree k−1 in C,P. Substitution of S_k therefore leaves
O_k(eᵏ). Its s derivative is uniformly positive on the
slope interval for small e,h by the constant term formula.
This proves (2) first for the threshold and then for an
unresolved pair by the bracket of note 113.

## 2. The highest Fourier coefficients cannot satisfy an equation

Introduce the complex series

    U(w) = S(w/2,w/(2i),0).

We claim U is transcendental over ℂ(w). This is stronger
than knowing that the slope is transcendental as a function
of phase at each small positive eccentricity. It detects
the part of the phase dependence that survives in the
highest Fourier coefficient of every order.

Differentiate (1) in the four shape variables on the
common plane. The differential of W there is a row zero
on common variations. In the variational variables (u,u′)
of note 113 section 2 write its shape part as l₀(C,P).
The change from these variables is regular at C=P=0.
Explicitly in the radial axes the shape displacement is
r u, the inertial velocity is P u + (u′+B u)/r and one
subtracts B r u from this velocity to get (p,q), with B
the quarter turn. At zero this gives the identity change.
By (1), on a shape variation the derivative in θ of its
pairing with l₀ is r² K times that pairing. This is a
formal differential identity, since d/dθ acts on C,P
as −P ∂_C + C ∂_P and the linearized equation is (1) of
note 113. The variation of the multiplier contributes
zero since W is zero on the common plane.

Restrict to C = w/2, P = w/(2i). The phase derivative
becomes i w d/dw. Thus the restricted row l₀ obeys

    i w dl₀/dw + l₀ A(w) = k(w) l₀,
    A(w) = [  0                Id  ],       k(0) = λ.
           [  H/(1+w/2)       −2B  ]

Here H = diag(1+2D,1−D). Multiplication by a formal unit
with constant one changes k(w) to the constant λ by
integrating (λ−k(w))/(iw) and exponentiating. Call the
resulting row m. Its value at zero is the growing row of
note 65. Since the perturbation at h = 0 has u = 0 and
u′ proportional to (s,1), the series U is minus the ratio
of the last to the penultimate entry of m. Indeed the
division by Ph in section 1 at h = 0 is just the first
variation in h divided by P, and the factor 2r cancels.

This normalized row is convergent near w = 0. At order n ≥ 1
the matrix to invert on rows is

    A(0) + (in−λ) Id.

It is invertible by the four eigenvalues ±λ,±iω and its
inverse is bounded uniformly in n by the large n geometric
series and finitely many remaining terms. The right hand
side is the convolution of lower rows with the positive
orders of A. Choose a radius so small that the sum of
norms of these orders weighted by powers of the radius,
times the inverse bound, is less than 1/2. Summing the
coefficient inequalities to each finite order then proves
absolute convergence.

Now w^(iλ) m(w) is a transported row, i.e. a solution of
the row equation with zero right hand side. It picks up
the multiplier exp(−2πλ) around zero. The same construction
starting with each of the other three left eigenrows works
with its eigenvalue in place of λ. For the imaginary pair
use that 2ω is not an integer. This gives four independent
rows with distinct multipliers, including exp(2πλ) and
two of modulus one. The first two real-rate rows have
independent restrictions to the last two coordinates on
a small positive ray, by note 113 section 2 at w = 0
after removing their scalar powers.

The only other poles of the system are −2 and infinity.
Their continuation matrices are unipotent. At −2 the
residue of A(w)/(iw) is square zero, and at infinity the
residue is block triangular with integer eigenvalues
0,0,2,−2. Use the small-circle argument of note 113
section 3. Loops about these **two** poles generate the
whole group, since the sphere has just three punctures.

If U were algebraic, apply the integer powers argument of
that section at a small positive base w. The last two
entries of all continuations of the growing row must lie
on one line. Their span in four coordinates is invariant
and the two unipotent generators have determinant one on it.
The loop about zero therefore has determinant one there
too. The growing row has multiplier exp(−2πλ), forcing the
row with multiplier exp(2πλ) into that span as the only
possible compensation in modulus. This contradicts the
independence on the last two coordinates and proves the claim.

## 3. No fixed degree factor can be uniformly too small

Use z = exp(iθ), t = (z−1)/(i(z+1)) and replace C,P in
S_k by e(z+1/z)/2, e(z−1/z)/(2i). This gives a Laurent
polynomial T_k(z). Fix a degree d. For every polynomial
H(t,s) of degree at most d set

    V_H(z,s) = (1+z)ᵈ H((z−1)/(i(z+1)),s).

The coefficient norm below is the largest absolute coefficient.
There is a finite M = M(d) so that, for each fixed k > M,
small enough positive e and 0 ≤ h sufficiently small,

    ‖V_H(z,T_k(z))‖ ≥ c(d,k) e^M ‖H‖.                             (3)

Here c(d,k) > 0 is independent of H, including polynomials with
complex coefficients. To prove this, substitute z = w/e. Then

    C = (w + e²/w)/2,        P = (w − e²/w)/(2i).

The Laurent coefficients of T_k(w/e) tend, as e,h tend to
zero, to those of U through degree k−1, with all other
coefficients tending to zero. For polynomials V(w,s) of
degree at most d **in each variable**, the linear map

    V ↦ coefficients of orders 0 to M of V(w,U(w))

is injective for some finite M. Otherwise the descending
kernels in a fixed finite dimensional space would have
nonzero intersection, contradicting section 2. Its minimum
norm on the unit sphere is positive. With k > M the same
lower bound halved works using T_k(w/e), by continuity of
the finitely many entries, even though these substitutions
can also produce negative powers.

Apply this to V(w,s) = V_H(w/e,s). The fixed linear map
H ↦ V_H is injective. Replacing z by w/e only increases
the absolute coefficients for e ≤ 1. Thus some coefficient
of order j from 0 to M after substitution has magnitude at
least a fixed multiple of ‖H‖. Returning to z multiplies
that coefficient by eʲ, proving (3). In particular, for
integer nonzero H, the lower bound is at least c Q^(−M)
since e ≥ 1/Q by the height condition.

## 4. Constructing a small integer polynomial for each table

For any fixed large integer L₀ choose a sufficiently large
degree d and put k = L₀ d. For all sufficiently large Q
there is a nonzero integer polynomial H(t,s) of total degree
at most d with coefficient norm at most Qᵈ, such that

    ‖V_H(z,T_k(z))‖ ≤ C(d,k) Qᵈ eᵏ.                               (4)

The polynomial may depend on e,h,Q. The important point is
that its coefficient bound has exponent d, even when
L₀ is large.

Here are the details. For each of the (d+1)(d+2)/2 monomials,
form V and substitute the series S for s, **discarding all
terms of degree at least k in C,P after the power is taken**.
Then put in the expressions in z from section 3. There are
only O(d+k) Laurent coefficients. Each is a linear combination
of the eight basis elements of 𝕂(i) over the rationals,
with 𝕂 the real field in section 1. In this fixed basis,
all these rational entries together, including every column,
can be put over a common positive integer denominator with
resulting integers bounded by

    C(d,k) Q^(C₁(d+k))

for a constant C₁ independent of d,k. Indeed section 1 gives
numerator degrees and denominator powers O(d+k) also for
products of at most d terms through degree k−1. Put all
terms over one common power of R and one constant integer
denominator before evaluating at the rational h. On inserting
h and e, clear powers of their denominators and invert the
value of R to the required power in the fixed number field.
For example, for the cleared field denominator take the
determinant and adjugate of its multiplication matrix. It
is invertible since R is nonzero here. The dimension is
fixed, so these bounds retain the stated form. Constants
depending only on d,k have no effect on the exponent.

Take all coefficient vectors with entries 0,...,Qᵈ (Q may
be taken integral). Their images under the cleared matrix
have at most

    C'(d,k) Q^(C₂(d+k)²)

possibilities for a fixed C₂, including the factor Qᵈ
in the bound on each output entry. Take d large enough that
d times the number of columns exceeds C₂(d+k)². This works
since the left side grows cubically at fixed L₀.
Subtract two distinct vectors with identical images to get
the required nonzero H. All the retained terms cancel at
these particular data. The omitted terms in the finite
expression using T_k have degree at least k in e, with
uniformly bounded coefficients before multiplication by
the entries of H, proving (4). The same estimate with a
different constant holds using any fixed T_n with n ≥ k.

## 5. Two coprime equations

Choose L₁ with α L₁ > 6 and use section 4 with this ratio,
giving d₁, k₁ and H₁. For an unresolved pair, (2) and (4)
imply

    |H₁(t,s)| ≤ C Q^(d₁+1) (e^k₁ + 2^(−Q)) < Q^(−2d₁)

for Q sufficiently large. Indeed the evaluation of the
Laurent polynomial on the unit circle costs at most a fixed
factor by its bounded number of terms. Also |1+z| ≥ 1
in the phase interval. The derivative in s of H₁ on the
relevant bounded box costs O(Q^d₁). But a nonzero evaluation
at these fractions has magnitude at least Q^(−2d₁).
Hence H₁ vanishes exactly there.

Now take M from section 3 for d₁. Choose L₂ with

    α L₂ > M + 6

and take d₂ large enough in section 4 that k₂ = L₂ d₂ > M.
Call the second polynomial P₂. Divide out from P₂ **every**
irreducible factor over the rationals shared with H₁, with
its entire multiplicity in P₂, leaving H₂. Use primitive
integer factors, so the quotient is integral by Gauss's
lemma. The coefficient norm of H₂ is at most C Q^d₂.
Indeed for two polynomials of fixed bounded degrees the
product norm is bounded below by a positive constant times
the product of the norms. Apply compactness to the two
unit spheres and use absence of zero divisors. Each removed
factor has norm at least one. At most d₂ factors are removed.

Use V with the actual degree of each factor for the next
calculation. The operation is then multiplicative, since
total degrees add. If the original use of V included extra
powers of 1+z, stripping them costs at most a fixed factor
by the same norm estimate. Apply (3) to each removed factor
with T_(k₂). The use of its actual degree instead of d₁
still gives a lower bound c Q^(−M), since multiplying by
the extra fixed powers can increase the norm only by a
bounded factor. Thus (4) implies

    ‖V_(H₂)(z,T_(k₂)(z))‖ ≤ C Q^(d₂+M d₂) e^k₂.

This division uses the norm estimate for Laurent polynomials
too, by clearing bounded negative powers. All degree bounds
here are fixed before Q varies. In particular the lower
bound is on the whole coefficient vector of a factor after
substitution. Dividing its **value at the candidate point**
would be invalid, since that value could be zero.

As for H₁, equation (2) with k₂ now yields

    |H₂(t,s)| ≤ C Q^(d₂+M d₂+1) (e^k₂ + 2^(−Q)) < Q^(−2d₂).

So H₂ also vanishes at every unresolved pair, and H₁,H₂
are coprime. If either is a nonzero constant there are
no such pairs. Otherwise the intersection has bounded
cardinality depending only on d₁,d₂. For instance make a
rational linear change giving both constant nonzero leading
coefficients in the second variable. Their resultant is
a nonzero polynomial in the first variable by coprimality.
Its degree is at most (d₁+d₂)² by the determinant formula.
At each root the second variable has at most d₁ choices.
The resulting bound is uniform even though the equations
and the change of variables can vary with the table.

Only finitely many smallness conditions on h were needed,
including section 3 at the fixed d₁,k₂. Choose h₀ to meet
them all. This proves the count. The polynomials do not
test whether a remaining pair lies on the exact graph.
Even a single unclassified rational pair still matters for
Leaf B.

## 6. Entire rational families with no unresolved slopes

There is also a uniform **zero** count away from finitely
many phases when the phase and one scale coefficient have
smaller height. Keep the hypotheses above and put

    h = b eʳ

for any fixed positive integer r and positive rational b.
For some δ > 0 depending on α,r, suppose also that t and b
have height at most Q^δ. For each b one can exclude a finite
list of phases depending on b, of uniformly bounded length.
Then the test decides **every** slope of height at most Q
at every other such phase, for all sufficiently large Q.
The list can be specified by polynomial equations. In
particular for fixed b and any fixed rational t off its
list this applies eventually with no further restrictions
on the slope beyond the original height bound.

To see this put

    V(T) = S(T cos θ,T sin θ,b Tʳ)

as a formal series. For every fixed complex b this series
is transcendental over ℂ(t,T). Indeed pass to z as in
section 3 and suppose a nonzero relation polynomial in
z,T,V holds. In its identity of series in T substitute
z = w/T. This operation is legitimate coefficientwise in
the following sense. A summand Tⁿ zʲ becomes T^(n−j) wʲ.
For V the coefficient of Tⁿ before substitution is a Laurent
polynomial with exponents between −n and n since h = b Tʳ.
Afterwards the powers of T are nonnegative and for each
one the powers of w are bounded below. Products agree by
collecting coefficients, or by mapping into ℂ((w))[[T]].
The constant coefficient in T is U(w) of section 2, since
each positive power of h lowers the maximum z exponent at
that order. In the polynomial relation the coefficients now
have finite Laurent powers of T. Remove the smallest power
and set T = 0. A nonzero polynomial equation in w,U results,
contradicting section 2.

Choose integers d,k with α k > 2d+4 and
(d+1)(d+2)/2 > 4k. Consider the coefficient rows of
Tⁱ V(T)ʲ for i+j ≤ d, over ℂ, with one column per monomial.
For every b some finite initial segment has full column
rank over ℂ(t) by transcendence. In fact one length M
works for all b. The entries at each order are polynomials
in b and rational functions of t with denominators powers
of 1+t², over 𝕂. Pick one nonzero maximal minor at b = 0.
After clearing denominators it can vanish identically in t
for only finitely many b, the common roots of its coefficient
polynomials. For each such b take a new minor and enlarge M.
This is a finite search over algebraic numbers. At fixed b
exclude the phases where all these full minors vanish.
At least one numerator is a nonzero polynomial in t of
bounded degree, giving the asserted uniform finite list.

At an allowed rational t,b take an integer polynomial H(T,s)
of degree at most d, nonzero and vanishing through order k−1
on substitution of V. There are at most 4k rational
constraints by the field basis. A nonzero kernel vector
can be chosen by minors, so its entries are O(Q^(Cδ)).
Indeed all matrix sizes and rational functions of t,b in
this calculation are fixed. The first nonzero coefficient
of H(T,V(T)) occurs at some j with k ≤ j < M by full rank.
Its absolute value is at least c Q^(−Cδ), increasing C if
needed, by the field norm. The finitely many coefficients
through any further fixed order are O(Q^(Cδ)). These bounds
use clearing denominators and the three other embeddings
of 𝕂, exactly as for the multiplication matrices above.

For an unresolved pair, (2) gives the expansion of H(e,s)
through order M with remainder O(Q^(Cδ+1) e^(M+1)).
In detail, insert (2) with k there replaced by M+1,
substitute h = b eʳ and Taylor expand the resulting finite
rational functions of h about zero. The extra powers of b
in the remainders cost only a fixed increase of C, since
b ≤ Q^δ and b eʳ tends uniformly to zero for small δ.
If necessary expand through order M plus an integer greater
than 2/α so the extra factor Q is absorbed before comparison
to the leading term. All choices of orders precede δ.
With δ sufficiently small the term of order j therefore
dominates all later terms. This gives

    0 < |H(e,s)| ≤ C' Q^(Cδ) eᵏ < Q^(−2d).

The nonzero rational value must be at least Q^(−2d) in
magnitude, a contradiction. This conclusion leaves the
finite exceptional list open and uses the stated relations
between the scales. It does not resolve general Leaf B.
