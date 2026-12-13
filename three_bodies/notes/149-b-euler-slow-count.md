# 149. Counting the remaining launches when eccentricity shrinks slowly

Use [note 146](146-b-euler-full-table.md) with **any** fixed
0 < γ ≤ 1, keeping all the other conditions in its first display.
Call a launch a candidate when [refine](../b_euler_refine.py)
with the square of the bit length of H gives no answer. This
includes any STAY launches in the domain.

Here are proposed bounds. For all sufficiently large H there are
at most a fixed number of candidates **per e**, counting all t,h,s
together. Moreover for every ε > 0 the number of candidates over
all rational eccentricities with N ≤ H < 2N is

    O_ε(1 + N^(1/2−γ+ε)).                                         (1)

For example at γ = 1/4 this is O_ε(N^(1/4+ε)) across the whole
range, even with all three parameter heights as large as H¹⁰⁰.
For γ > 1/2 note 146 already gives eventual zero. Here we need
no Subspace Theorem. We can construct the bounding polynomial
equations by finite linear algebra and elimination. Their degrees
can be very large.

I read [notes 115](115-b-bounded-phase-count.md),
[116](116-b-reciprocal-eccentricity.md), [138](138-b-euler-refinement.md),
[139](139-b-phase-amplitude.md) and 146. No outside paper is used.
The construction, determinant estimate and joins to the earlier
dynamical and arithmetic hand proofs are by hand. The construction
of the bounding equations is not implemented.

## 1. Constructing equations in just two coordinates

Use the direct coordinates x,y,u,w and s = u/w of note 146.
On this table w is positive, the four direct coordinates are O(e)
and their heights and that of s are ≤ Hᴮ¹ for a fixed integer B₁
obtained by the rational formulas. By note 138 a candidate has
slope error at most two to the negative square of the bit length
of H. Thus its graph difference is smaller than every fixed
power of H⁻¹ eventually. The argument of note 146 section 2
through equation (4) gives

    s = L_<m(x,y,w) + Oₘ(eᵐ),       s−s₀ = O(e)

for every fixed m. This part needs no lower bound on γ other
than positivity. We do not use the algebraic independence
conclusion there.

Here is a direct construction in successively fewer variables.
Keep a finite list of rational polynomial equations in x,y,w,s
already known to hold on all sufficiently large candidates.
Start with the empty list. Substitute the series L for s and
form the jet quotient of note 146 section 4 modulo this list
and all terms of degree ≥ m. Use a fixed integer C with
γ C > 4B₁. If γ is not given effectively it suffices to use
a positive rational lower bound.

Whenever the quotient dimension is O(m^(d−1)), take **any**
d independent rational linear coordinates in the four formal
variables, independent before substitution. Find a polynomial
in them of degree ≤ l, nonzero before substitution, vanishing
in the quotient at m = C l. Search increasing l by linear
algebra over ℚ using the quartic basis. The number of conditions
is O(l^(d−1)) and the number of unknowns has order lᵈ, so the
search ends. After clearing denominators it holds exactly on all
sufficiently large candidates. Indeed the jet relation gives an
O(eᵐ) bound using the existing exact equations. A nonzero value
would have magnitude at least H^(−4B₁l) by the denominators of
x,y,w,s.

* First take d = 4. The unrestricted dimension is O(m³).
  The resulting equation has finite order after substitution by
  note 146 section 3. With it in the list the dimension is O(m²)
  by the count of multiples in that note.
* Take d = 3 to get A(x,y,w). Remove common powers of w since
  w > 0. If A(x,y,0) has nonzero constant term there are no
  candidates eventually. Otherwise make the rational linear
  change to r,v of note 146 section 5 and apply the d = 3 step
  to r,s,w. Remove common powers of w from this equation too.
  Use the two resulting equations in the list. The determinant
  argument of that section now gives dimension O(m).
* Take d = 2 for w paired with each of x,y,s. This gives fixed
  nonzero polynomials A₁(w,x), A₂(w,y), A₃(w,s). Discard factors
  depending only on w since w tends to zero through positive
  values. If an equation becomes constant we again have eventual
  zero.

All operations use finite truncations. The dimension estimates
prove termination without specifying the orders of contact in
advance.

## 2. A bounded number across all slopes

Over ℚ(w) successively adjoin formal roots x,y,s of the three
polynomials by taking the quotient by each made monic in its
last variable. This gives a finite dimensional algebra with the
usual basis of bounded powers, even for reducible polynomials.
Form the determinant of multiplication by

    T² − x² − y² − η w²(1+s²).

This is monic in T. After clearing denominators we have a nonzero
polynomial F(w,T). At a candidate all leading coefficients used
as denominators are nonzero eventually since w is small positive.
Evaluation at the common roots shows F(w,e) = 0. Indeed evaluation
is a nonzero linear functional killing the image of that
multiplication. Remove all factors in w alone.

For small positive e the specialization F(w,e) is nonzero as a
polynomial in w since at least one coefficient polynomial in e
is nonzero. Thus there are boundedly many w and then boundedly
many triples x,y,s. The table has P = √(e²−x²) > 0, and

    t = P/(e+x),        h = w/(P+y).

Both denominators are positive by the launch formulas. This
proves the first claim.

There is also a nonzero polynomial R(T,S) vanishing at (e,s)
on all sufficiently large candidates. If F is independent of
w it already excludes all large candidates. Otherwise eliminate
w from F(w,T) and A₃(w,S). Take A₃ itself if independent of w.
In the other case the resultant is nonzero since a common factor
of positive w degree must be independent of both T and S by the
separate variable sets. Such factors have been removed. Leading
degree drops at specialization do not prevent vanishing at a
common finite root.

## 3. A determinant over a short interval

Treat the finitely many irreducible rational factors of R
separately, omitting ones excluding all sufficiently large
candidates. For one such factor write d for its S degree.
As in note 116 section 2, over small positive e the relevant
roots near s₀ are covered by finitely many convergent branches

    e = zᵃ,     s = f(z),      z > 0,       4a ≤ d.

Indeed the multiplicity at s₀ over T = 0 is at least the cycle
length a of the branch and all four conjugates occur with that
multiplicity. Keep one branch. It suffices to bound the number
of distinct pairs (e,s) on it by section 2.

For a positive integer n take M = (n+1)d monomials Tⁱ Sʲ,
0 ≤ i ≤ n, 0 ≤ j < d. Evaluate them at any M candidates on
the branch with N ≤ H < 2N and z in one interval of length δ.
A nonzero determinant has magnitude at least

    (2N)^(−M(n+B(d−1)))

by clearing denominators separately on each row. It has
magnitude at most

    Cₙ δ^(M(M−1)/2).

For example replace evaluation rows successively by divided
differences on the first one, two, up to M nodes, extracting
the Vandermonde factor. The divided differences are uniformly
bounded. On a fixed small complex circle enclosing all nodes
they are the Cauchy integrals of the analytic functions divided
by the product of the differences from the nodes, by partial
fractions. Repeated nodes already give zero determinant.

Set δ = N^(−2/d−ε). Choose n so large that
(2/d+ε)(M−1)/2 > n+B(d−1). Thus every such determinant is zero
for sufficiently large N. On this interval all rows satisfy
one nonzero rational equation of S degree below d and T degree
at most n. This holds also with fewer than M rows. By
irreducibility the equation is coprime to the branch polynomial
over ℚ(T). Their resultant is nonzero and has degree bounded
independently of the interval and N. If the new equation is
independent of S just use its T roots. There are therefore only
boundedly many e on the interval.

The range 0 < z ≤ N^(−γ/a) needs O(1 + N^(2/d+ε−γ/a))
intervals. Since 4a ≤ d this proves (1), using the constant
term in the bound when γ > 1/2. The same proof works for an
inverse power error H^(−K) with sufficiently large fixed K,
since the construction only needs finitely many orders.

Neither a short list nor a counting bound decides the fate
of an individual candidate. This leaves the slow shrinkage
case open at such points.
