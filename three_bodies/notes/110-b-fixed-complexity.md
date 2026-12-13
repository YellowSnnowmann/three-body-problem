# 110. Why increasing the order of the corrected energy matters

The binary energy plus a polynomial correction of fixed degree
cannot have uniformly exponentially small instantaneous drift on
a whole exterior region. This remains true if **all coefficients
are fitted anew at each distance**, and even if the region is
restricted to bounded angular momentum. There is a quantitative
bound for polynomials and a weaker one for rational functions.

I read the classification in [note 33](33-b-algebraic-boundaries.md),
its rational extension in [note 36](36-b-any-degree.md), the scaling
of [note 52](52-b-averaging.md) and the elimination argument of
[note 109](109-b-work-power.md). The result uses the proposed
first-integral arguments of notes 33 and 36. All the analysis
here is by hand. No outside source or numerical calculation is used.

## 1. Statement

Fix positive masses, G times total mass one, in the plane or space.
Remove translations. Use Jacobi positions q,Y and velocities u,V
for a fixed binary. Write H for the **physical** binary Kepler
energy, f for the outer reduced mass and D for differentiation
along the Newtonian field.

Allow polynomials of degree at most d in components of

* relative positions and velocities,
* inverse pair distances and unit pair directions.

For each large S set s = 1/√S. Use the states

    (q,u),        Y = s⁻² y,        V = s z,

where the parameters range over a fixed bounded open set with
closure in the region of negative inner binding energy H < 0,
nonzero inner spin and 1 < |y| < 2. Alternatively take

    V = s v y + s² z                                                   (1)

with scalar v and vector z varying in an open set together with
q,u,y. This keeps the total angular momentum bounded. One can
take a small open box in either case. Use a smaller closed box
with interior inside it whenever compactness is needed.

There are positive constants c₀,c₁ such that throughout the
range of sufficiently large S every such polynomial F obeys

    sup |F−H| ≤ c₀/S   implies   sup |D F| ≥ c₁ S^(−16d−46).          (2)

The two suprema use the same region. Derivatives hold the
coefficients fixed. In particular a correction of size O(S⁻³)
qualifies. Section 5 allows a quotient of polynomials of bounded
degree with no poles on the box, at the cost of an unspecified
power. The statement is about an open set of states. It does
not give a lower bound along a selected trajectory, on one
energy and spin level or on the net drift over a full passage.

## 2. The obstruction from equal integrals

There are two points in the open box with the same total energy
and angular momentum, and H values differing by at least b s²
for some b > 0 independent of s. To see this, start in the
interior with q·u nonzero. In the first parameterization change
z by a small fixed multiple of y to change |z|². In (1) change
v to change v². Keep the positions fixed. The outer kinetic
energy changes by a nonzero multiple of s² plus O(s³). Outer
spin is unchanged. Change u by a multiple of q of size O(s²)
to offset the kinetic energy change exactly, using the nonzero
radial derivative. This also preserves inner spin. The excess
potential is unchanged because positions are fixed. These
choices work throughout a small open set of starting points.

By note 33, a polynomial of the stated type whose D derivative
vanishes on an open set is a polynomial in total energy and
angular momentum. Indeed each coordinate belongs to its ring
K[V] and vanishing on a physical open set implies the field
identity there. Thus the distance in supremum norm from H
to the space of such first integrals is at least b s²/2.

## 3. A uniform order for detection on rays

Choose a linear complement to the kernel of D in the space of
the allowed polynomials, identifying expressions that agree as
functions. Give it any fixed coefficient norm. For a member P
of that complement, D P has degree at most m = d+3 in the same
variables, by the inverse gap and direction equations of note 108.
Fix the parameters in either scaling and consider the analytic
function of s near zero

    U(s) = s^(2m) (√p₁(s) √p₂(s))^m (D P)(s),

where p₁,p₂ are the squared lengths of y plus the two signed
mass-share multiples of s² q. These have degree at most four
and positive constant term. They correspond to the two distant
gaps. Each outer inverse gap or unit component has denominator
one such root and numerator of degree at most two. Positions
can cost s⁻², and velocities have degree at most two. The
inner inverse gap and unit direction are constant along the ray.

Assign weight one to s and two to either root. After clearing
as displayed the weighted degree is at most 8m. For detail,
in a monomial let j count outer position factors, k velocity
factors and l factors with a root denominator. Its weight
is at most

    2m−2j + 2k + 2l + 2(2m−l) = 6m−2j+2k.

since j+k+l ≤ m. Form the monic polynomial in an auxiliary
variable T given by the product of T−U over the four choices
of root signs. All odd root powers cancel. Its coefficients
are polynomials in s of degree at most 32m because replacing
a squared root by its radicand does not raise weight.

If the physical U is not identically zero, its order of
vanishing at zero is at most 32m. Indeed divide out the
largest power of T common to the product. The remaining
constant term is a nonzero polynomial of degree at most
32m, and the equation at T = U expresses it as U times
an analytic function. This also handles dependent roots.

## 4. Coefficients that depend on S

On the unit sphere of the chosen complement there is a
uniform lower bound

    sup |D P| ≥ c s^(30m).                                           (3)

If the complement is zero the obstruction in section 2 already
suffices. Otherwise, for a contradiction take s tending to zero
and unit vectors Pₛ with the left side o(s^(30m)). Pass to a
subsequence converging in coefficients to a unit P. For any
fixed interior parameter point the same physical region contains
the ray states at τs for τ in a neighbourhood of one. Indeed use
y/τ² and τ z as parameters in the first scaling. In (1) use
y/τ², τ³ v and τ² z. These reproduce the state at τs using
the original scale s. Throughout this small interval **the
polynomial being evaluated is still Pₛ**.

Consequently U for Pₛ evaluated at τs is o(s^(32m)).
Taylor expand through order 32m at zero. The remainder
is O(s^(32m+1)) uniformly for the unit coefficients, by
finite dimensionality. Evaluating at 32m+1 distinct fixed
values of τ and inverting the Vandermonde matrix gives

    coefficient of order j in U for Pₛ = o(s^(32m−j))

for every j through 32m. Passing to P shows that its U
vanishes identically on the ray by section 3. This works
for every interior parameter choice. On a smaller box the
radicands stay positive on a common interval about zero,
so analytic continuation there shows D P vanishes on a
physical open set. This contradicts the complement choice.

Now write F = I + P with D I = 0. On the smaller box each
basis polynomial of the complement is O(s^(−2d)), hence
sup |P| ≤ C s^(−2d) ||P||. Take c₀ = b/4 in section 2.
The approximation to H forces ||P|| ≥ c s^(2d+2). Using
(3) gives a lower bound proportional to

    s^(30m+2d+2) = S^(−16d−46).

This proves (2). No regularity or growth condition on the
choice of coefficients with S was needed.

## 5. Rational expressions

On a fixed smaller closed parameter box with interior, allow
F = P/Q where P and Q have degree at most d and Q is nonzero
on the box. Again take c₀ = b/4 for this box. For every
sufficiently small fixed s, the infimum of sup |D F| under
the required approximation cannot be zero.

Indeed normalize Q to unit coefficient norm in the space of
polynomial functions. The bound on P/Q bounds P in supremum
norm since Q is bounded on this fixed box. This bounds the
coefficients of P by equivalence of norms. The supremum is
a norm since restriction to a physical open set is injective.
If the infimum were zero, take coefficient limits P₀,Q₀.
Then Q₀ is nonzero as a function. Passing to the limit after
clearing denominators gives

    Q₀ D P₀ − P₀ D Q₀ = 0,         |P₀−H Q₀| ≤ c₀ s² |Q₀|.

By note 36 section 1 the quotient is rational in E,L.
Away from its exceptional denominators this contradicts the
two-point comparison of section 2. To justify avoiding all
poles, choose the two points by a fixed small shift of the
outer velocity parameter and the small radial adjustment of
u. This is locally invertible on the interior region used
there, since one can undo the shift and solve the same energy
equation on the same radial branch. The two exceptional sets
therefore both have empty interior and closed union relative
to a small open patch. In particular the comparison can be
made away from them.

Finally the lesser of one and this infimum, taking one for
an empty class, is semialgebraic in s. Use finite coefficient
variables, the universal tests on the box and the definition
of infimum by lower bounds and arbitrary positive slack.
All derivatives are rational expressions in the allowed
variables. Sections 3 and 4 of note 109 now give a positive
power-law lower bound. This does not give the explicit
polynomial exponent in (2) for the rational class.

The obstruction concerns fixed algebraic complexity. The
averaging construction of note 52 takes more steps as S
increases. Its exponentially small estimates are compatible
with this restriction.
