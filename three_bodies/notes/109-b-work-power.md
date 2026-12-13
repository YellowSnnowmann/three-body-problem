# 109. A power law for the least observable change

The work bound of [note 108](108-b-tail-work.md) can be made
uniform as the observation radius tends to infinity. On a safe
forward motion at negative energy there are constants c > 0,
R₀ and an integer p ≥ 1 such that at every time with outer
radius R ≥ R₀, **each pair** has

    max |ε(t₂)−ε(t₁)| ≥ c / Rᵖ.                                    (1)

Here ε is that pair's specific two-body energy. Both times
can be taken from a fixed finite grid in the next unit of
time. This includes turns and inward flight. All constants
can be chosen using the masses, floor and level alone.
Even the exponent and number of grid points can be taken
independent of those parameters. The length covered by
the grid can depend on them.

I read [note 41](41-b-matched-limits.md) and note 108,
including the differential ideal and interpolation arguments.
The result is by hand. The elimination argument is given below
to specify the algorithm. No external source is used. The
bounds are effective in principle on algebraic input. I have
not computed the universal order or exponent.

## 1. A set described without reference to future safety

Use G times total mass one and the bounds of note 41,
with a strictly larger than the upper bound on the nearest
distance. Fix a decomposition with nearest pair of mass κ,
relative state q,u, separation r and outer state Y,V.
Write s = q × u, h = Y × V and R = |Y|. Take a fixed speed
bound V₀ and outer spin bound H on safe states as in that
note.

At every sufficiently distant point of a safe forward motion,

    |s|² ≥ κd/4.

Indeed on any fixed time window starting there, R stays large
by the speed bound and the pair remains nearest. Spin changes
by O(R⁻³). If the displayed bound fails, |s|² ≤ κd/2
throughout the window for large enough initial R. Then

    r″ ≤ |s|²/r³ − κ/r² + O(R⁻³) ≤ −κ/(4a²).

Choose the window longer than 8a² V₀/κ. This contradicts
the speed bound. Only a finite safe continuation is used.

Consider the following enlarged set of instantaneous states
on the level, in centre coordinates.

    d ≤ r ≤ a,      |u|,|V| ≤ V₀,     |h| ≤ H,     |s|² ≥ κd/4.

Require R larger than a sufficiently large constant. These
conditions are polynomial sign conditions with auxiliary
positive square roots. No time evolution is used in the test.

## 2. Uniform continuation towards a fixed section

Choose the time direction making R′ ≤ 0. Every state in this
enlarged set continues in that direction down to a fixed
large section S, with a uniform positive lower bound on all
gaps. Here the allowed floor can be smaller than d.

To see this, stop at the first of R = S, |s|² = κd/8,
|h| = H+1, |R′| = V₀+1 or r = a. The last is impossible
when S > 4a because some pair must always be strictly closer
than a. While the chosen pair lies within a it is nearest.
The radial bounds of note 41 hold with H+1, so

    −2/R² ≤ R″ ≤ −1/(2R²),      R′² ≤ V₀² + 4/S.

For large S the speed stop cannot occur. Also

    ∫ R⁻³ dt ≤ 2(V₀+1)/S

by integrating the acceleration inequality. Both spins have
rates bounded by fixed constants times R⁻³ independently of
the speeds. Thus their stops cannot occur either. The inner
gap is bounded below by a fixed positive constant. Indeed
if n is the inner reduced mass and P the sum of all three
gravitational mass products then

    n |s|²/(2 r²) ≤ kinetic energy ≤ P/r.

This also bounds all speeds. There is continuation up to S,
which is reached in finite time by strict concavity.

Consequently no pair can have identically constant energy
through such a segment when the starting R is sufficiently
large. Otherwise reverse the segments and take a sequence
reaching arbitrarily large radii from S. Use the compactness
argument of note 108 section 4 with the reduced floor to
obtain a final departure with a constant energy for one fixed
pair. The contradiction uses both the inner and cross-pair
proofs of that note. The section can always be increased
at the start since the reduced floor is independent of S.

## 3. The algebraic lower bound

For one of the three pairs take f = ε′ and the order h
found by the rational search of note 108 section 7. Use

    J = Σ from j = 0 to h−1 of (Dʲ f)².

This is a polynomial in the bounded variables there. If J
vanishes at the initial point, uniqueness for the linear
system in that note implies constant energy throughout the
segment in section 2, in either time direction. Thus for all
sufficiently large R the enlarged set has J > 0 everywhere.

For each fixed R the state set is compact. Centre coordinates
are bounded for fixed separations, the other gaps are at
least R−a, and the normalized vectors and inverse distances
are continuous there. Let x = 1/R. Write y(x) for the
minimum of J and 1 on the slice, taking 1 on an empty slice.
For small positive x we have

    0 < y(x) ≤ 1,            y(x) ≥ c₁ xᵖ                           (2)

with c₁ positive. Here are details giving a single exponent
that works at all parameter values.

The graph of this minimum is a first-order formula over the
reals. Use the polynomial equations defining the bounded
variables from the physical coordinates, the energy and spin
level, the state inequalities, x R = 1 and the usual comparison
with every other state on the slice. Keep the level, floor,
bounds and masses as parameters. Section 4 produces a finite
list of polynomial sign tests describing this graph. Specialize
the parameters, discarding identically zero polynomials and
replacing their tests by the appropriate truth values. Each
graph point must lie in the zero set of at least one remaining
polynomial, since otherwise the signs would hold in an open
disc, impossible for a graph.

For each remaining polynomial divide out its largest power
of y. At y > 0 its zeros satisfy

    a(x) = −y b(x,y)

where a is a nonzero polynomial. For sufficiently small x > 0
we have |a(x)| ≥ c₂ xᵏ by the first nonzero coefficient at
zero. The absolute coefficient sum of b bounds it for
0 ≤ x,y ≤ 1. If b vanishes identically there are no such
zeros for small positive x. Otherwise this gives the required
lower bound. Take p at least one and at least the largest
degree in x in the unspecialized list. This proves (2).
The finite number of pairs and the two possible dimensions
do not affect the conclusion.

For algebraic data there is also a direct search for the
cutoff and constant. With p fixed, test increasing integers
n for the universal inequality J ≥ xᵖ/n on the enlarged set
for 0 < x ≤ 1/n. Section 2 and (2) ensure eventual success.
The initial spin argument has effective constants using
|q × U| ≤ 16a²/R³ and the speed bound, or one can use it
only as an asymptotic restriction on the time at which (1)
is applied.

## 4. Elimination by univariate sign counts

For completeness the following procedure suffices for the graph
in section 3. Eliminate one existentially quantified real variable
z at a time, using negation for universal quantifiers. Branch on
the vanishing of leading coefficients in z, retaining every
polynomial which is not identically zero in that variable.
Constant tests are direct. Form the squarefree part P of the
product of the nonconstant polynomials by the Euclidean algorithm.
The degrees bound the number of branches, including tests on
vanishing remainders. All results are rational functions of
the remaining variables on each branch. Check signs at the
roots of P, at the roots of the squarefree part of P′ when
P′ is nonconstant, and at both infinities by leading terms.
This samples every sign pattern because there is a derivative
root between consecutive roots of P and the signs on the
complementary intervals are constant.

Here is how to check the sign patterns at the roots of a
squarefree polynomial Q without introducing new quantified
variables. In the algebra of remainders modulo Q, compute
the matrix of the real symmetric form

    (u,v) ↦ trace of multiplication by H u v

for every product H of the original polynomials with exponents
in {0,1,2}. Use the power basis and polynomial division.
Its signature is the sum of sign H at the real roots. Indeed,
evaluation at all real roots and one from each conjugate pair
identifies the algebra with a product of real and complex
fields by polynomial interpolation. At a real root the form
is scalar multiplication by the value of H. A complex factor
contributes 2 Re(H u v), either zero or a real form of negative
determinant with one sign of each kind. Symmetric elimination
computes the signature by sign tests and rational arithmetic.
If all diagonal entries vanish but an off-diagonal entry does
not, use the sum of the corresponding basis vectors as a pivot.

These sums determine the counts of all patterns. For a sign
s in {−1,0,1}, its three indicators are (s²−s)/2, 1−s² and
(s²+s)/2. Multiply the desired indicators and expand. Each
monomial sum is one of the computed signatures. Thus elimination
uses finitely many branches of rational sign conditions.
Clearing denominators with their signs recorded gives polynomial
tests. This also describes an exact decision procedure for the
search in section 3 when algebraic constants are given by
isolating data.

## 5. From derivatives to observations

Use the positive block length l ≤ 1 and grid of note 108
section 8. If M is the maximum of lʲ |Dʲ f| on the block
for j < h and D₀ the largest cell change of ε, that argument
gives M ≤ 4h A D₀/l. At the initial point we also have

    M ≥ l^(h−1) √(J/h).

Together with (2) this gives a lower bound proportional to
R^(−p/2) and thus (1) for R ≥ 1. Take the union of the three
grids for the three possible choices of f. The number of
points depends only on the polynomial orders h, since the
amplitude bounds affect l alone. All inequalities continue to
hold for a finite segment if the floor is known through the
spin window and the observation block.

This gives a local cost for a high visit without any symmetry
or condition on its phase. Such a cost is compatible with an
infinite sequence of visits. It does not provide an upper
bound on the work budget of a particular trajectory.
