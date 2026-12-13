# 125. Excluding the exceptional set for eccentric launches

Here is a proposed first-leg theorem with **no exceptional
polynomial set** in the stated range. The inner state,
outer direction and velocity can all vary from one rational
start to the next. The argument uses the prime calculation
of [note 124](124-b-prime-clock.md) and a descent on
algebraic sets. It does not use the proposed exclusion of
algebraic walls on fixed levels in notes 120 and 121.

Use arbitrary fixed positive rational masses m₁ ≠ m₂ and c,
G = 1 and either two or three spatial coordinates. Use
the normalization, notation and finite test of
[note 122](122-b-eccentric-clock.md). In particular

    H = −n/2,     R = s⁻²,    Y = R e,    V = s z,
    A = r (u²+1)/2,      D = q·u,       C = (1−u²)q/2 + D u.

Fix B > 0, η > 0 and take a compact family of the
normalized q,u,e,z,d, with positive inner distance r
and floor d. Require

    √K ≤ e·z ≤ √(3K),              |e ∧ z|² ≤ K/8,
    n |q ∧ u| ≥ √(2 n² m d) + η,
    |e·(q−C)| ≥ η,                  (r−A)²+D² ≥ η.                 (1)

The last line keeps a component of the inner oscillation
away from zero. We use the actual launch values here.
Take rational input **before normalization**, including
the floor, with heights at most Rᴮ. Height is the larger
of the absolute reduced numerator and positive denominator.

Then there exist an order p and threshold R₀ such that for
R ≥ R₀ the order-p test with sufficiently fine enclosures
always gives one of the following two answers.

* Permanent positive-speed escape, with every pair safe.
* A strict outward turn and safe re-entry to radius R.

In particular no first parabolic departure is possible
there. We do not assume fixed spins, a power-series
parametrization of the inputs, or rational square roots.
The theorem works also inside a fixed energy and spin
family satisfying these bounds. No effective p or R₀ is
obtained by the descent. A search over orders and precisions
needs neither number on the promise. What happens after
return is a separate question.

I read notes 122, [123](123-b-exterior-height.md) and 124.
For the algebra I read the statements of Noether normalization
in [Stacks, Lemma 10.115.4](https://stacks.math.columbia.edu/tag/00OY)
and the dimension formula for domains in
[Stacks, Lemma 10.116.1](https://stacks.math.columbia.edu/tag/07NB).
I use these without checking their proofs. The series
specialization, local and global algebra, height argument
and joins to the physical test are by hand. No finite
experiment stands for the all-orders assertion.

## 1. What a sequence of failures would imply

Use the polynomial coefficients J_j of note 122 at λ = 1.
Write F = Σ sʲ J_j. This is a formal sum and F_<k denotes
the finite sum below k. We can take the J_j as polynomials
in r,q,u,e,z with rational coefficients and degree O(j+1),
by substituting for all the other inner entries. Neither
the constants in the degree bound nor the number of
variables grow with the chosen truncation.

For each fixed p ≥ 5 all the domain tests hold when R
is sufficiently large. Indeed the limiting energy forces
A to tend to m uniformly, so r ≤ 2m+o(1). The outer
spin bound is H₀ ≤ |e ∧ z|/s + O(1) and (1) gives strict
slack in the radius test. The floor remains in a compact
positive interval. Thus the error in note 122 is O_p(s^(p−2)).

If the conclusion fails, for arbitrarily large fixed orders
p there are inputs with arbitrarily small s where

    |F_<(p+1)| ≤ 2 error_p.

Otherwise some order would suffice, with room for outward
rounding. Take a diagonal sequence with p increasing, s
decreasing to zero and, for **each fixed** k,

    F_<k = O_k(sᵏ).                                                (2)

Indeed for the pth choice take s so small that twice the
error is at most s^(p−3) and the sum of absolute terms
from k+1 through p is at most sᵏ for each k ≤ p−3.
This is a finite list by the compact bounds. The remaining
term of degree k has a fixed bounded coefficient.

Adjoin as coordinates the two scaled inverse distances

    vᵢ = (1+2s² bᵢ e·q+s⁴ bᵢ² r²)^(−1/2)

with bᵢ as in note 122 and the reciprocal of

    g = ((r−A)²+D²) e·(q−C).

All coordinates, including s, are bounded. In addition
to r² = q² and e² = 1 the following polynomial identities
hold on the sequence,

    vᵢ²(1+2s² bᵢ e·q+s⁴ bᵢ² r²) = 1,
    n(A−m)+r s²(f z²/2−c Σ mᵢ vᵢ) = 0,       g (1/g) = 1.         (3)

Thus **any** algebraic power-series arc satisfying these
identities with s = tᵃ, a a positive integer, has A(0) = m
and nonvanishing g at zero, even on a different distance
sheet. Note 124 excludes F = 0 formally on every such
arc with algebraic number coefficients.

Finally there is a fixed constant C such that for every
fixed nonzero rational polynomial P in these coordinates
of positive degree l, for all sufficiently late terms,

    P = 0     or     |P| ≥ s^(C l).                               (4)

This follows by the common denominator and conjugate bounds
of note 123 section 4. Only finitely many arithmetic
operations and square roots have been added. Fixed rational
coefficients of P are harmless after clearing their common
denominator. The index after which (4) holds can depend
on P. The constant C need not.

## 2. Pass to the smallest algebraic set

Choose a closed algebraic set over ℚ of least dimension
containing infinitely many sequence points. Keep those
points, passing to one irreducible component over ℚ.
Equivalently take a prime ideal of equations over ℚ.
Write A₀ for the resulting finitely generated domain,
and d₀ for its dimension. This notation is separate from
the clock variable A and floor d. Every nonzero element
of A₀ vanishes on only finitely many of the retained
points by minimality. In particular (3) and the two norm
identities hold in A₀. We have d₀ ≥ 1 and s is nonconstant
by strict decrease.

We will show that near a general point of each component
of dimension d₀−1 of s = 0 the series F divides a power
of s in a local completion. Otherwise one could follow
an algebraic branch on which the entire formal energy
vanishes, contrary to section 1. After clearing one
fixed power of s the remaining exceptional set will
have dimension at most d₀−2.

## 3. The local calculation

Take a prime ideal P of A₀ containing s with
dim(A₀/P) = d₀−1. There are only finitely many such P:
each is minimal over s by the strict drop in dimension
of a proper closed subset of an irreducible variety.
Use local ring O = (A₀)_P. Lift a transcendence basis of
the residue field to elements of O. Their rational
function field k over ℚ embeds in O since a nonzero
polynomial in the lifts is a unit. The residue field
is finite over k. Also s is transcendental over k.
In any nontrivial equation one could remove the lowest
power of s and reduce modulo P, contradicting the
nonzero constant term in k. Therefore the fraction
field of A₀ is finite over k(s) by the dimension formula.

The quotient O/sO is finite-dimensional over k. Indeed
its only prime is its maximal ideal, which is nilpotent
since it is finitely generated and each generator is
nilpotent. Use the finite filtration by its powers.
It follows that the completion

    Ô = lim O/sʲO

is finite as a module over k[[s]]. Lift a finite spanning
set modulo s and expand any element successively in
these generators one power of s at a time. At each step
the remainder after subtraction is divisible by s:
in the inverse limit the compatible representatives of
a zero-mod-s element can be divided by s after dropping
one precision, since s is a nonzero divisor in O.
This proves the assertion directly.

**Claim.** F is a unit in Ô[1/s]. Suppose otherwise.
Modulo a maximal ideal it vanishes in a field finite
over k((s)), by module finiteness. Images of the original
coordinates are integral over k[[s]] and algebraic over
k(s). For the second assertion the map on O is injective:
any nonzero element of O is algebraic over k(s) with
a nonzero constant term in its minimum polynomial, so
cannot map to zero after s is inverted.

Embed k in ℂ by choosing algebraically independent complex
values of its generators, and embed the finite field
extension into an algebraic closure of ℂ((s)). Each
coordinate is given by a convergent Laurent series in
t after one common substitution s = tᵃ. To see this,
its polynomial over k(s) splits in such series. On a
punctured disc the roots are holomorphic locally and
continue with finite permutation, since the discriminant
and leading coefficient have no zeros there after
shrinking. A common power kills the permutations, and
a polynomial root bound limits the poles. These series
provide all the roots also in the formal field. There
are no negative exponents in our selected images since
they are integral over k[[s]], by comparison of the
lowest orders in a monic equation.

Evaluation of F in those series agrees with the image
of the completed element. For precision t^(a j) the
difference from F_<j belongs to sʲ Ô, whose image
has order at least a j since all of Ô is integral.
Thus we have a power-series solution of (3), the norm
equations and F = 0. We still have to turn its complex
coefficients into algebraic numbers.

## 4. Specialize the coefficients only once

For each coordinate use a separable polynomial over
k(t) killing its series, clearing denominators. As in
note 124 section 4 divide out the order of its derivative
after a sufficiently long truncation. The equation for
the tail now has a nonzero linear slope at zero. This
shows that **all** the series coefficients lie in one
finitely generated ℚ-subalgebra of ℂ. Include the
finitely many starting coefficients, polynomial constants
and reciprocal slopes. Recursion for each successive
coefficient uses only addition and multiplication in
this algebra.

Pass to any maximal ideal of that algebra. Its residue
field is a number field by Noether normalization applied
to the residue field as a finitely generated ℚ-algebra.
The nonzero slopes stay nonzero since we included their
inverses. The specialized equations still give algebraic
power series by the prepared tail relations. All identities
persist coefficient by coefficient, including g (1/g) = 1.
This contradicts note 124. The claim in section 3 follows.

## 5. Remove a fixed power of s

For the finitely many primes P in section 3 choose a
common integer b ≥ 0 so sᵇ belongs to F Ô at each one,
by clearing the inverted powers of s. Reduce modulo
s^(b+1) and clear local denominators. At each P we
have elements d_P,h_P in A₀ such that

    d_P F_<(b+1) = sᵇ h_P  in A₀,           h_P outside P.

Indeed modulo s^(b+1) the right hand side is sᵇ times
a unit after clearing denominators. The multiple of
s^(b+1) in the exact identity can be absorbed in h_P
without changing it modulo P. Take a rational linear
combination giving one pair d₁,h with h outside all
those primes. This is possible since a finite union
of proper linear subspaces cannot fill a rational vector
space. If there are no such primes, take b = 0 and
d₁ = h = 0. In all cases

    dim A₀/(s,h) ≤ d₀−2,                                          (5)

where negative dimension means the zero ring.

By (2) and boundedness of each fixed polynomial in the
coordinates, for every fixed k ≥ 1 we now have

    h + Σ_(i=1 to k−1) sⁱ hᵢ = O_k(sᵏ),        hᵢ = d₁ J_(b+i).    (6)

This follows by multiplying F_<(b+k) by d₁ and dividing
by sᵇ at the sequence points. Choose representatives
for h,hᵢ of degrees O(i+1), possible by section 1.
No bounds for these polynomials as k tends to infinity
are needed.

## 6. A last polynomial of small size

Consider ordinary polynomials in the lifted coordinates
of degree at most l. Their image in A₀ has dimension
at least a positive constant times l^d₀: take powers
of d₀ algebraically independent elements of fixed
degree. In contrast the number of independent remainders
of degree at most l in A₀/(s,h) is O((l+1)^(d₀−2)) if
the ring is nonzero. For the latter bound take a finite
module over a polynomial algebra of dimension at most
d₀−2 by Noether normalization. Express 1 and multiplication
by each coordinate on a fixed module generating list.
The polynomial coefficients have fixed degrees, so
products of length l use only degrees O(l+1) in the
polynomial algebra. For the zero ring there are no
remainders.

To keep degree under control, do polynomial division
by a fixed Gröbner basis of the ideal defining A₀/(s,h)
in a total-degree-first monomial order. Explicitly the
ideal of leading monomials is finitely generated, and
one takes a polynomial for each generator. Subtracting
multiples never raises degree. The unreduced monomials
are independent in the quotient since a nonzero linear
combination in the ideal would have a divisible leading
monomial. Express each basis polynomial once in terms
of the defining ideal of A₀, s and h. This gives, in
A₀, a decomposition of any polynomial P of degree l,

    P = remainder + s U + h V,          deg U, deg V ≤ l+C₀,

for a fixed C₀. One may use linear choices throughout,
for instance by prescribing the reduction of each
monomial in advance.

Replace h using (6), and repeat this division at the
next powers of s up to but excluding k. On the sequence
we get

    P = Σ_(j<k) sʲ remainderⱼ + O_(P,k)(sᵏ).

The degree at step j is at most l+C₁ j for fixed C₁.
Indeed division costs a fixed additive constant and a
term moving ahead i ≥ 1 steps costs at most another
O(i+1) by (6). Each discarded error multiplies only
bounded fixed polynomials. This operation is linear
on representatives of the initial polynomial space.

Take k = floor((C+1) l)+1 using (4). The total number
of rational linear conditions to kill all the remainders
is at most O(l^(d₀−1)), strictly smaller than the initial
dimension for large l. Work on a choice of independent
representatives in A₀. We obtain a polynomial P nonzero
there and O(sᵏ) on the sequence. It cannot be a nonzero
constant. By (4) it must vanish on all sufficiently late
points, contrary to minimality in section 2. This
contradiction proves the first-leg theorem.

## 7. Limits of the argument

The essential step was that the formal series has no
algebraic arc even over complex coefficients with the
nonvanishing conditions imposed. Mere transcendence in
several variables, as in note 123, would allow such arcs.
The descent uses only boundedness, polynomial height,
linear degree growth, and the absence of these arcs.

The argument does not give the last exceptional distance.
The lower bounds in (1) cannot be deleted from this proof.
For example, as an eccentricity tends to zero the prime
residue argument can lose both h terms. The test itself
is valid without (1) whenever its checked hypotheses hold.
It may then overlap. An arbitrary later crossing is not
known to have the required arithmetic height. No uniform
bound for all turns of a rational orbit follows here.
