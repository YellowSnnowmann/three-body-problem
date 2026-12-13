# 144. Remove the exceptional phases

Use the launches, masses and floor in [note 113](113-b-euler-phase.md).
Take the table in [note 139](139-b-phase-amplitude.md) section 3.
Here is a proposed improvement of its section 4. Fix integers B,L ≥ 1
and 1/2 < γ ≤ 1. With H the height of the rational eccentricity e, take

    0 < e ≤ H^(−γ),    1/2 ≤ t ≤ 1,    0 < h ≤ .01,    |s| ≤ 2,
    heights of the rational numbers t,h,s ≤ Hᴮ.

There are η > 0, K a positive integer and H₀ such that for H ≥ H₀,

    |s − F(e,t,h)| > eᴷ                                             (1)

whenever **some** nonzero integer polynomial of degree ≤ L and maximum
absolute coefficient ≤ H^η vanishes at (e,t). F is the separating slope.
There is no exceptional polynomial to avoid. This includes all phases
of height ≤ H^η, in particular **every fixed rational phase**, with
h and s still free. As in note 139, [refine](../b_euler_refine.py)
with the square of the bit length of H decides between strict hit
and safe permanent escape in polynomial time on this promise.
Indeed its slope error falls below any fixed power of e since e ≥ 1/H.
The threshold H₀ is ineffective.

I read notes 113, [115](115-b-bounded-phase-count.md),
[137](137-b-moving-amplitude.md), [138](138-b-euler-refinement.md)
and 139. I read the statement and remark on Schmidt's Subspace Theorem
in [Evertse, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I did not check its proof. The series, continuation, arithmetic and
joins to the dynamics and test are by hand. [Chemlean](../b_euler_pole.chem.py)
checks scalar identities. [Tests](../../tests/test_b_euler_pole.py)
check six exact launches and some algebra. [Note 145](145-b-euler-twist.md)
gives the continuation argument for general algebraic phase laws,
including a separate integer enclosure calculation. Section 2 here
gives an independent route for fixed phases.

## 1. The series at zero amplitude

Write V(T,t,h) = S(T cos θ,T sin θ,h) as in note 137, with
t = tan(θ/2). Put D = 60224/27675, Hs = diag(1+2D,1−D), and let B₀
be the quarter turn. To avoid confusing the height with a matrix
we use Hs for the shape matrix. Use

    z = exp(iθ) = (1+it)/(1−it),        T = −2a/(1+a²).

The variation on the common orbit has matrix in the variable z

    1/(iz) [ 0                                   Id  ]
           [ (1+a²)z Hs / ((z−a)(1−az))          −2B₀ ]            (2)

on the columns (u,u′) of note 113. A prime means d/dθ. Work also on
the dual space, transporting rows by the inverse fundamental matrix.
Treat these transports as operators acting on the left on the dual.
Let M be transport on that space around the positive physical circle
from z. At a = 0 the exponents in θ are x = λ,−λ,iω,−iω as in note 113.
M has simple eigenvalues exp(−2πx). Its four eigenlines project to
distinct nonzero lines in the last two entries. The projected pairs are

    (x²+D−1, 2x).

Indeed the left eigenvector equations give the ratio, and the
determinant for x,y is 2(x−y)(xy−D+1). For the pair ±iω use
ω² > 9/4 > D−1. These properties persist for small a and base points
near any fixed point of the unit circle. For nearby complex z use
a short connector to the circle.

V(T,t,0) is the Taylor series of −q/p on the growing eigenline,
where (p,q) is its projection. To check this, differentiate the
formal invariant graph identity in note 115 section 1 on the common
plane. As in its section 2 the pairing of the resulting shape row
with a variation has derivative r² K times itself in θ. Now substitute
C = T cos θ and P = T sin θ. The row is periodic coefficient by
coefficient. Integrate the scalar pairing equation through one turn,
formally in T. The row is thus a left eigenrow of column return,
with eigenvalue exp(2πλ) at zero. The simple eigenvalue and a
normalization by the nonzero p determine the formal row uniquely
at every order, by inversion on the complementary eigenspaces.
The analytic eigenrow exists by the implicit function theorem and
analytic dependence of the linear equation on its coefficients.
It has that same series. The division by Ph at h = 0 cancels 2rP
in the velocity variation up to a nonzero scalar, giving −q/p.
This uses no analyticity of the nonlinear STAY graph.

## 2. A short proof for a constant phase

Fix z₀ on the unit circle apart from ±1. Suppose −q/p is algebraic
in a. Clear denominators and homogenize in the projected pair.
At a generic small positive a every continued eigenline at that
parameter projects into a fixed finite union of lines, including
the possibility of zero projection. The polynomial identity continues
even through a pole of the ratio.

Approach a = z₀ radially from the open disk, first moving to the
appropriate ray. Use an anchor on the circle a short arc from z₀
and away from 1/z₀. The return based at the anchor extends analytically
across this parameter. Indeed use a fixed loop detouring outwards near
z₀ and inwards near 1/z₀. It still encloses 0,a and excludes 1/a.
The discriminant is nonzero off isolated points by simplicity near
zero. Small detours avoid those points. Analytic dependence here
and below follows by solving on successive short fixed paths away
from the poles, with short variable ends. Deform paths by homotopy
where they overlap. No differential equation in a is assumed.

After m turns of a about z₀ the anchored eigenline comes back, for
some positive m, by the finite permutation of the eigenvalues.
The connector along the short arc to z₀ changes by a meridian about
a for each turn, up to orientation. In the coordinate z−a the last
endpoint winds once around zero while the entry into a small disk
does not wind. There are no other punctures in this disk. Transport
back down the radial path gives a simple stem from z₀ to a, avoiding
0. One can first take the starting a on the same ray as z₀.
The small discriminant detours change none of these homotopies.
Thus if U is this meridian on the dual and l the initial growing
row, all U^(mn) l occur projectively, for integers n.

Follow these continuations by k turns of a about zero at small
radius. The original eigenline is single valued there. The stem
to a winds k times around the inner pair 0,a, giving conjugation
of U by M^k, up to reversing k. To see this rotate an inner disk
containing 0,a and taper the rotation to zero at the unit circle.
The outer pole moves outside that circle. Only the inner meridian
is used here.

For each k the projections of M^k U^(mn) M^(−k) l are polynomial
in n by unipotence from note 113 section 3. A product of the finitely
many linear forms of the projected lines vanishes identically, so one
factor vanishes identically. At n = 0 the projection singles out the
original line. Thus the span of all M^k U^m l projects into this one
line. It is M-invariant. By simple spectrum and the four distinct
projected lines it is contained in the original eigenline. Hence
U^m fixes l by unipotence and so does U. But the physical circle
is the product of this meridian and one about zero in one order
or the other, by cutting along the simple stem. Both are unipotent.
The other meridian would have to preserve the line as well, forcing
the physical multiplier to be one. This is impossible.

The same conclusion holds for every convergent algebraic phase
branch t = y(u), T = uᵇ with y(0) in the real interval, by note 145.
The poles of the algebraic change between a and T away from zero
do not affect algebraicity of the germ.

## 3. Removing a fixed algebraic curve

Suppose a sequence in the table has H tending to infinity and
|s−F| ≤ eʲ at index j. No nonzero fixed rational polynomial in
e,t can vanish along it infinitely often. Indeed pass to such a
subsequence and then a single branch

    e = uᵇ,    t = y(u),    u > 0,    y(0) in [1/2,1].

Here b is a positive integer and y is convergent algebraic with
coefficients in a fixed number field, by the punctured disk
argument of note 137 section 3. Use boundedness of t to exclude
poles. Put W(u,h) = V(uᵇ,y(u),h). This is transcendental over
ℂ(u,h). Otherwise remove common powers of h from a polynomial
relation and specialize at h = 0, contradicting sections 1 and 2.
All coefficients are regular there by note 115. The analytic
identification at zero amplitude permits the substitution in t
since it is local in both T and t.

Construct two coprime nonzero integer polynomials P(T,h,Z) with

    order_u P(uᵇ,h,W) > C deg P,          γ C/b > 1+2B.

For degree ≤ l demand vanishing through order floor(C l).
After clearing the common h denominator, the coefficient degrees
in h are O(l) by note 115 section 1. The substitution in t
only uses fixed number field constants, since 1+y(0)² is nonzero.
This costs O(l²) rational equations on order l³ unknowns.
For the second polynomial increase C by the finite order of the
first and divide away shared factors with full multiplicity as
in note 137 section 2.

The expansion justified in note 139 section 3 holds uniformly
through every fixed order for the full h interval. Substitution
of y in a fixed truncation preserves the bounds as u tends to zero.
Thus P(e,h,s) is O(u^w) for w the order just constructed. If nonzero
its absolute value is at least H^(−(1+2B) deg P). Hence both
polynomials vanish eventually. Eliminating h gives a nonzero
polynomial relation in e,s, taking an equation already independent
of h if available. This contradicts note 137 section 4 with k = ℚ,
since s−s₀ = O(e) and s₀ has four conjugates. This proves the claim.

## 4. Uniformity

If (1) failed, take η = 1/j, K = j and H₀ tending to infinity.
Use the polynomial R(T,Z,t) of note 139 section 3. Its proof needs
only the slope error bound through every fixed order, so R(e,s,t)
vanishes eventually. Choose one nonzero coefficient in Z. By
section 3 it does not vanish at (e,t) eventually. Apply the sequence
field argument of note 139 section 4. Over the field of the slowly
varying coefficients, t is algebraic over the field generated by e
and R gives the same for s. Note 137 section 4 again contradicts
this. This proves (1).

In note 139 section 5 one may now keep **t = 2/3 exactly** with
e = 1/N. The same endpoint signs, uniqueness and derivative bounds
apply. The unique real STAY amplitude in [1/1000,1/100] has distance
greater than N^(−K) from every rational amplitude of height ≤ Nᴮ
for sufficiently large N and some K depending on B ≥ 3. Indeed
the upper derivative bound converts any violation into a violation
of (1) after increasing K. The height condition on the critical
slope holds by the same bisection estimate as in note 139.

The proof does not exclude all phases of height Hᴮ. It supplies no
test for the last exceptional H or for unrestricted rational starts.
