# 126. Removing the directional restriction in the plane

The proposed first-leg theorem of
[note 125](125-b-exterior-descent.md) holds with its last
line of conditions (1) replaced by

    (r−A)²+D² ≥ η,                                               (1)

and, **only in space**, the additional condition

    |Proj e|² + |Proj z|² ≥ η.                                   (2)

Here Proj is orthogonal projection on the plane of the
inner motion, spanned by q,u. All the other assumptions of
note 125 remain, including unequal inner masses, a compact
family with spin slack, the range for the outward velocity
and the polynomial height bound. In the plane this now
covers every binary phase and outer direction in the box.
In space it allows e normal to the binary plane if z has
a sufficiently large in-plane component. The excluded
limiting directions have both vectors normal to the plane.

I read the prime and descent arguments of
[notes 124](124-b-prime-clock.md) and 125, and the clock
construction in [122](122-b-eccentric-clock.md). No new
external source is used. The frequency and denominator
bounds, reduction at primes, and joins to the descent
and dynamics are by hand. [Chemlean](../b_clock_kicks.chem.py)
checks scalar differentiation formulas. The [radial
test](../../tests/test_b_clock_residue.py) checks a second
denominator at one small prime. These checks do not verify
the general argument.

## 1. Higher powers of the prime

Use the notation of note 124. Take the unit point-mass
flow operator in the outer variables

    B₀ = V·∂_Y − K Y/R³·∂_V,

meaning that it uses the specific energy B and the ordinary
bracket without a mass factor. Let v_j be B₀ʲ V evaluated
at Y = e, V = z. The order in s of B₀ʲ V is 1+3j.
Write N_j = 2p+1+3j. For 1 ≤ j ≤ 4 and all sufficiently
large primes p, we claim the following two statements.

* For every order below N_j the coefficient of J multiplied
  by pʲ is integral at p and vanishes modulo p.
* At order N_j it is integral after multiplication by pʲ
  and the residue is

      pʲ J_(N_j) ≡ −(−A)ʲ c M_(p−2)/(f m)
                      Σ_(σ=±) h_σ^(p−1) (σ i)^(1−j) g_σ·v_j.      (3)

The first case is (3) of note 124 since v₁ = −K e.

Here is the order check for all four. Truncate at 2p+13
and take p > 17, also excluding fixed bad primes. Perform
the exact preliminary transformation and all homological
steps strictly below order 2p. Their integrality proof
in note 124 is unchanged: even (2p+13)/3 is below p.
Write the result G₀ + Z + H, where Z consists of the
normalized positive orders below 2p and H starts at
2p. Write M for frequency zero projection and δ⁻¹
for the inverse on nonzero frequencies. Z commutes
with G₀ and starts with Z₂ = f A B. There is no
order three, since the preliminary transformation
gives the pure point terms in even orders and the
tides start at six.

Two generators of orders ≥ 2p cannot interact in this
truncation. Thus their sum χ is determined by

    χ = δ⁻¹ ((1−M)H + {Z,χ}).

Indeed the change in high orders is −δχ + {Z,χ}.
Bracketing with Z preserves frequency by Jacobi, so
the normalized high part is just M H. In the inverse
application to the normalized positive orders the
result, before undoing the lower steps and scaling
by 1/(f m), is

    Z + M H − {Z,χ}.

Thus every possible denominator p comes from iterating
the displayed linear recurrence and taking one last
bracket. The lower inverse steps are integral and
strictly raise order in their nonidentity terms.

By the inner degree bounds of note 124 all frequencies
here have absolute value ≤ p+6 < 2p. Only ±p need be
followed. At either frequency start from one component
of H of order b ≥ 2p. The initial division adds at most
one power of p to the denominator. Each further bracket,
including the final one, is one of the following.

* The inner bracket with Z₂ raises order by two but
  contributes a factor σ i p since it is −f B δ.
* The outer bracket with Z₂ raises order by three.
  It acts by −A B₀.
* All other brackets raise order by at least four.

For j powers in the denominator after the last bracket,
at least j brackets of cost three or more are necessary.
In detail, with k brackets there are k divisions in
total, counting the initial one but none after the last
bracket. Each inner Z₂ bracket cancels one such factor.
All derivatives preserve integrality. At b = 2p one
additional factor is lost because the first bracket
differentiates the pth powers of note 124 section 3.
For an inner Z₂ bracket at this first step that gain
would count the same p twice. In that case the net
cost of the step is still two in order. Either it
occurs, requiring total order at least 2p+2+3j, or
the first bracket costs at least three and loses an
additional factor, requiring at least 2p+3(j+1).

It follows that order N_j is the first possible order
and equality forces b = 2p+1 and exactly j outer Z₂
brackets. Each intermediate division is by σ i p.
Use (5) of note 124 for the initial primitive. In B₀
derivatives of R^(−p) vanish modulo p, so the remaining
derivatives act only on V. The final minus sign and
normalization give (3). This argument does not assume
that an individual high correction has only a single
power of p in its denominator.

## 2. The four directions

On an algebraic power-series arc as in note 124, suppose
F = J vanishes. Use the same reductions to the prime
field, retaining both nonzero h terms at the constant
point by (1). In (3) only this constant point contributes
to the residue at degree a N_j after s = tᵃ, since every
earlier term disappears on multiplication by pʲ. For
these reductions h_σ^(p−1) equals one. This last step
requires reduction into the prime field. It need not
hold in a larger residue field.

Write X = q−C and recall P = r u. At our constant point
A = m. The sums of g_σ times (σ i)^(1−j) are respectively
X, −P, −X, P. Hence the four vanishings require

    X·v₁ = X·v₃ = P·v₂ = P·v₄ = 0.                               (4)

Indeed a nonzero algebraic number can be kept nonzero
in the reductions by including its reciprocal. The mass
factor is nonzero by note 124. The leading order of J
requires z² = 2K. With w = e·z the vectors after division
by −K are

    v₁/(−K) = e,
    v₂/(−K) = z − 3w e,
    v₃/(−K) = (2K−3z²+15w²)e − 6w z,
    v₄/(−K) = (−30K+45z²−105w²)w e + (8K−9z²+45w²)z.

To check these, put u₀ = 1/R, h = Y·V, v = V² and
differentiate starting with u₀³ Y. The rates are
−h u₀³, v−K u₀, −2K h u₀³ respectively. For the third
derivative of V the coefficients after removing −K are

    2K u₀⁶−3v u₀⁵+15h² u₀⁷,          −6h u₀⁵

on Y,V. One more differentiation gives the fourth row
above at R = 1.

If w(K+w²) ≠ 0, (4) forces both X and P orthogonal to
both e and z. For X use the first and third rows.
For P insert P·z = 3w P·e in the fourth row. The
coefficient of P·e becomes 30w(K+w²), as asserted.
Thus F cannot vanish on an algebraic arc for which

    [(X·e)²+(X·z)²+(P·e)²+(P·z)²] w(K+w²) h₊h₋ ≠ 0               (5)

at the constant point. This suffices even over complex
arcs. No positivity of the complex squares was used.

## 3. Apply the descent

On our real compact family the left hand side of (5)
is bounded away from zero. In fact h₊h₋ ≥ η/4 and
w ≥ √K. Also

    X = (1+u²) q/2 − D u,        P = r u,

so these span the inner plane by the spin slack. Their
least singular value in that plane has a positive minimum
on the compact set. In two coordinates e is already in
the plane. In three coordinates use (2).

Adjoin the reciprocal of the expression in (5) in place
of 1/g in note 125. This is still the reciprocal of a
polynomial with rational coefficients. It is bounded and
has the same type of height estimate. The argument of
section 2 excludes every algebraic arc arising in that
descent. The rest of note 125 applies unchanged.

This removes a hypothesis for unequal inner masses. It
does not yet cover the limiting configurations. Section 4
allows slow approach to them. The test concerns the
outward trip and any immediate re-entry.

## 4. How fast can the exclusions shrink?

In fact one can allow a power of R in the bounds, with an
unknown exponent. Keep the compactness, positive floor,
velocity box and uniform spin slack of note 125. Allow all
three rational masses to vary in a compact subset of the
positive octant, with the same input height bound.
Then there are **fixed** α > 0, order p₀ and distance R₀
such that the first-leg test succeeds for R ≥ R₀ whenever

    |m₁−m₂| ≥ R^(−α),     (r−A)²+D² ≥ R^(−α),
    |Proj e|² + |Proj z|² ≥ R^(−α).                               (6)

The last condition is automatic in the plane. None of these
constants has been estimated numerically. We give the
modifications to the proof since uniformity does not follow
merely by taking a union over fixed choices.

First the polynomial size bounds in note 125 continue to hold.
Adjoin masses, reciprocals of masses, and reciprocals of m
and K. One can include n,f and their reciprocals using
their defining identities. The coefficient J_j has degree
O(j+1) also in the enlarged list. Indeed use the original
recurrence of note 122. An initial multipole has at most
a fixed multiple of its order in mass degree. Each bracket
between positive orders costs at most one further reciprocal
reduced mass, with the remaining linear table independent
of masses. A bracket with G₀ is always performed as δ and
uses no mass factor. Each split is mass independent too.
Thus the mass degree of a positive order j before final
scaling is bounded by C j−1 for a fixed large C, inductively
under all Lie steps. The final scaling costs a fixed amount.
Physical norm and remainder bounds for each fixed order are
uniform by compactness.

For the no-arc argument include the reciprocal of m₁−m₂
as well as that of (5). The computations at a prime apply
also to formal algebraic masses varying along the arc.
Indeed the clock brackets hold the masses constant when
differentiating. Until reduction the coefficient computation
works over the ring of mass parameters and the indicated
inverses. For each sufficiently large prime the only
denominators to consider beyond this ring are the numerical
frequency divisions and factorials already counted. In (3)
leave M_(p−2) unevaluated until substituting constant terms
of the mass series and reducing to the prime field. The
moment reduction of note 124 then applies, and is nonzero
since the inverses are present. All the reductions used
in sections 1 to 3 therefore remain valid.

Suppose there is no triple of constants as claimed. At
successively increasing orders j use α = 1/j in (6) and
choose failures of the comparison with twice the drift
allowance at arbitrarily large R. As in note 125 section 1
we obtain a sequence with (2) of that note for each fixed
truncation. All lifted coordinates now have size at most
s^(−o(1)), in the sense that they are O(s^(−ε)) for
**every** ε > 0. Indeed the two added reciprocals cost at
most a constant times R^(2/j) by (6), the uniform least
singular value in section 3 and the w bound. The other
coordinates are bounded. Their height cost is still only
a fixed power by the norm argument, regardless of j.

Sections 2 to 5 of note 125 give the same algebraic
identities. In estimate (6) there the error now becomes
O(s^(k−ε)) for each fixed k and every ε > 0, since the
fixed polynomial multiplier can grow by a subpower.
The same change applies after the last polynomial division:
each fixed k uses only finitely many products of such
polynomials, so the exponent loss can be shared among
them. Taking ε = 1/2 in the resulting bound still gives
a strict contradiction to the lower bound for the chosen
k > (C+1) l in note 125. This proves (6). In particular
even a family converging to equal masses more slowly than
every inverse power of the radius is allowed if the other
bounds hold. Exact equality is still excluded.
