# 153. Three equations worth of restrictions in space

The proposed result of [note 152](152-b-planar-dimension.md) extends
to the full eight independent coordinates at the rotating orbit in
space. We also get a uniform version for varying three-dimensional
families, even when the remaining coordinates depend nonlinearly
on those three.

Take all rational spatial starts with the three unequal masses
and floor 1/1000 passing the geometric tests of
[note 138](138-b-euler-refinement.md). Bound input heights by Q.
Use the normalized state in that note and put

    C = 1/(1+d)−1,       S = (x,y,p,q,z,k),       X = (C,P,S).

Fix any α > 0. Take |X| ≤ Q^(−α) in maximum norm. Run
[refine_rows](../b_euler_refine.py) at the square of the bit length
of Q. For all sufficiently large Q, on every unresolved start,
**each six of the eight entries of X satisfy a fixed nonzero
integer polynomial in those six entries**. These same equations
hold at all STAY launches on the promise. Thus the exceptional
set has dimension at most five. Its grid count for normalized
step 1/Q is O((1+Q^(1−α))⁵), by the monomial argument in note 152.

I read [notes 67](67-b-euler-cone.md), [68](68-b-stay-graph.md),
[115](115-b-bounded-phase-count.md), 138,
[148](148-b-euler-split.md), [151](151-b-quadratic-obstruction.md)
and 152. This uses the formal algebra results listed in note 152,
with no further outside sources. The restriction to physical states,
the dimension argument and the uniformity estimates are by hand.
[The reduced generator](../b_euler_reduced.py) and
[tests](../../tests/test_b_euler_reduced_spin.py) concern individual
exact inputs. [Chemlean](../b_euler_graph.chem.py) has the spin
identities under the positive sign conditions near the origin.
The programs do not compute the exceptional polynomials.

## 1. Eliminate the two dependent variables

Use r = 1/(1+C), v = p−y, t = q+x, η = J/I. With the normalized
spin pointing in the third direction, the three spin equations
give

    j = (1−η(x t−y v))/r,
    Z = η(y k−z t)/j,
    K = (Z P+η(z v−x k))/r.

The common position and velocity are (r,0,Z), (P,j,K), and the
shape position and velocity are (x,y,z), (v,t,k). The formulas
are rational at the origin with j = 1 there. In particular Z,K
are at least quadratic in shape. Conservation of angular momentum
preserves this chart of physical states locally. Thus the radial
field from note 138 restricts to a field on X by substitution.
All Taylor coefficients are rational by the reference distances.
The linearization consists of the common oscillator, horizontal
shape matrix of note 65 and vertical oscillator of frequency √D.

For rational normalized input X the generator uses precisely
these formulas with spin magnitude I before physical scaling.
Its classifier takes the square of the largest bit length of
the normalized fractions. For such inputs the jet and height
argument below works with Q the maximum normalized height as well,
since physical heights are at most a fixed power of that bound.
For arbitrary rational physical rows the normalized coordinates
may contain square roots, as covered by note 152 section 1.

## 2. The formal graph on eight coordinates

Pull back the signed graph difference A₀ of note 138 to the
eight variables. The derivative in p at zero is nonzero.
The argument of note 115 gives a formal invariant graph in
the eight variables. In solving for the growing coordinate
at each degree the other eigenvalues still have nonpositive
real part. The linearization is rational, and the growing
eigenvalue and its projection require only ℚ(λ). Thus the formal
coefficients are again in that fixed quartic field.

For the uniform finite-order estimates, solve the actual graph
equation for p locally with all seven other variables fixed.
The derivative stays bounded away from zero by continuity.
A small |A₀| therefore costs O(|A₀|) to move to the graph while
maintaining both dependent spin coordinates by the formulas
above. The new state is physical and stays within O(Q^(−α))
by the size proof of note 115 section 1. Indeed note 68 bounds
the growing and decaying amplitudes and the full size, including
the vertical coordinates. Integrating the truncated invariance
equation backwards as in note 115 gives the same estimate to
every fixed order. The nonzero p derivative converts it into
the implicit series estimate of note 152.

At z=k=0 the planar equations are recovered exactly and the formal
graph restricts to the planar one by the recursion. Reversing
z,k reverses Z,K and preserves the four horizontal shape equations
and the common radial equations. Hence the graph is even under
that simultaneous reversal. In its expansion in shape degree
the linear functional along the common plane is exactly l of
note 151 on horizontal variations, extended by zero on vertical
variations. Its quadratic term on horizontal vectors is unchanged.
Here use the same graph normalization by the growing coordinate
as in note 115, also on restriction.

In the shape variables of note 151 with the two extra vertical
entries, let V denote the direct sum of V₋ and the vertical plane.
The complementary space is V₊, the same two-plane as before.
Over the algebraic coefficients of note 151 section 1, the
kernel of l is precisely V. There is no algebraic quadratic
map from V to V₊ satisfying the graph identity through degree
two. Its restriction to V₋ would contradict note 151.

## 3. The dimension argument with the two extra variables

Here are details of the changes to note 152.

* Begin in the graph ring in seven variables. Take the first
  relation in all eight. Its substitution has finite order since
  the linear shape row again has a transcendental ratio. The
  quotient dimensions are now O(m⁶). Take relations in every
  seven variables. Every field solution of the equations has
  transcendence degree at most six over ℚ.
* Suppose there is a common formal irreducible factor f on the
  graph. Set S₁ = u, S₂ = w, and

      S_(i+2) = aᵢ u + bᵢ w + tᵢ,        1 ≤ i ≤ 4,

  with eight independent complex coefficients over the algebraic
  numbers. At t = 0 the projection to V₊ is invertible at the
  origin and the derivative in u is nonzero, as seen by setting
  the coefficients to zero for these two nonvanishing tests.
  Solve for u. At t = 0, u/w is again a series L(C,P,w) since
  the graph vanishes on the common plane. L(C,P,0) has the same
  transcendence on algebraic arcs, by the horizontal projections
  of note 148.
* If the restriction of f at t = 0 has a factor other than w
  or vanishes identically, use the domain of note 152 section 3
  with w nonzero. Adjoining the four aᵢ now gives transcendence
  degree at most 6+4 over ℚ and recovers all bᵢ. Subtracting the
  eight independent constants leaves at most two. Exactly the
  same two equations and restriction to w = 0 in note 152 give
  a contradiction. Weierstrass preparation therefore again gives
  a monic equation in w reducing to w to a positive power at t = 0.
* C,P and all four tᵢ are now independent in the quotient by f.
  Thus u,w are algebraic over their rational function field over
  ℂ. Substitute t = h ξ for a constant four-vector ξ and a formal
  variable h. Avoid the zeros of finitely many nonzero homogeneous
  polynomials in ξ so that the two equations still specialize
  nontrivially. As in note 152 section 4 the Puiseux coefficients
  in h are algebraic over ℂ(C,P). The map taking shape to t
  restricts to an isomorphism on V since its kernel projects
  invertibly to V₊. Thus there are no terms of order below one,
  the coefficient of h is the vector in V corresponding to ξ,
  and the projection of the coefficient of h² to V₊ solves the
  quadratic contact equation in that direction.
* Use ten such ξ giving independent evaluations of the ten
  quadratic monomials in four variables. The determinant condition
  is nonempty by evaluating on the four basis vectors and their
  six pairwise sums. Its product with the finite avoidance
  conditions is a nonzero polynomial, which can be made nonzero
  over ℂ. The isomorphism to V carries these evaluations to
  independent ones there. Interpolation gives an algebraic
  quadratic map on V, impossible by section 2.

Thus two coprime series exist as in note 152 section 5. The
resultant in six variables gives quotient dimensions O(m⁵).
The same finite linear algebra and height comparison yield the
asserted equations in every six entries.

## 4. Families that change with the height

This consequence applies to either note 152 or this note. Write
n = 6 or 8 and d = n−3. Split the coordinates in any fixed
order as X = (v,w) with v of length three and w of length d.
There is a nonzero polynomial R in the entries of a d by three
matrix and a constant δ > 0 with the following property.
At each launch allow any rational matrix M of entry heights
≤ Q^δ with R(M) ≠ 0. Suppose

    |w − M v| ≤ Q^δ |v|².                                        (1)

Then all sufficiently large launches on the original promise
give a decision. The only STAY point on this promise is X = 0.
In particular one may vary the subspace and also perturb the
remaining coordinates quadratically. No equation for those
perturbations is needed.

Take the first nonzero homogeneous part Gᵢ of each polynomial
relation on d+1 entries. Over the rational function field in
the entries of M, the equations Gᵢ(v,Mv) = 0 have only the zero
solution in every extension field. Indeed a nonzero solution
has transcendence degree zero over that field. The entries of
(v,Mv) have degree of transcendence at most d over ℚ, and one
column of M is recoverable, so adjoining M gives at most 3d,
already accounted for by M. But multiplying v by a new
transcendental scalar would preserve the homogeneous equations,
a contradiction.

For each coordinate vⱼ we therefore have an identity

    R(M) vⱼ^a = Σ Bᵢⱼ(M,v) Gᵢ(v,Mv)

with polynomial coefficients over ℤ and R nonzero. Indeed localize
by the powers of vⱼ over the rational function field. A proper
ideal would give a field solution with vⱼ nonzero by taking a
maximal ideal. Clear the powers and the matrix denominators,
and take common a,R by multiplication. Keep just the homogeneous
part of degree a in v. Thus Bᵢⱼ has v degree a−deg Gᵢ or vanishes.

At a point satisfying (1), |X| ≤ 4 Q^δ |v| for Q large. If the
point were unresolved or stayed, each Gᵢ(X) would have magnitude
at most a constant times |X|^(deg Gᵢ+1) by the full polynomial
relations. Replacing w by Mv costs at most a fixed constant
times Q^(cδ) |v|^(deg Gᵢ+1) by (1) and the monomial difference
formula. Here and below c can increase by a fixed amount. The
Bᵢⱼ have magnitude O(Q^(cδ) |v|^(a−deg Gᵢ)) when nonzero.
Meanwhile |R(M)| ≥ Q^(−cδ) by clearing denominators.
Taking |vⱼ| = |v| would give for v ≠ 0

    1 ≤ O(Q^(cδ) |v|).

This is impossible if cδ < α. For v = 0 condition (1) gives
X = 0, covered by the Euler test. This proves uniformity.

The matrix polynomial is obtained by the existence argument,
without practical size bounds here. The decision uses the
original refinement. General starts may fall on the exceptional
directions or have no such short description. This result still
depends on the local Euler dynamics and the height condition.
