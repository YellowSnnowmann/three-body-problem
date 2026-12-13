# 128. No mass restriction for transverse launches

Here is a proposed first-leg theorem for **all mass ratios**.
The two inner masses may agree exactly, or approach equality
at any rate. The direction and size of the transverse velocity
can vary. There is no restriction on mutual inclination.

Use the normalized variables, positive compact mass range,
compact family, spin slack, velocity box and height limit
of [note 126](126-b-four-derivatives.md) section 4, with
its three inequalities (6) replaced by just

    (r−A)²+D² ≥ R^(−α),          |e ∧ z|² ≥ R^(−α).                (1)

Then there exist α > 0, an order and a distance threshold
such that beyond the threshold the finite test of
[note 122](122-b-eccentric-clock.md) at that order with
sufficient precision always separates permanent fast escape
from a safe turn and re-entry. In particular this works
for any fixed positive lower bounds in (1). The choice
of constants is ineffective. The proposed proof concerns
rational starts before normalization of height at most
a fixed power of R. It gives no height control on later
crossings and does not decide what follows a return.

I read notes 122, [124](124-b-prime-clock.md),
[125](125-b-exterior-descent.md), 126 and
[127](127-b-even-residue.md). No external source is used
here. I use elementary analytic continuation of linear
ordinary differential equations. The residue argument,
the proof with complex continuation and the use of the
descent are by hand. [Chemlean](../b_even_sums.chem.py)
checks scalar identities for the parabolic parametrization.

## 1. The formal obstruction

As in note 125 we must exclude algebraic power series in t
with algebraic number coefficients, s = t^b for a positive
integer b, along which the clock energy J vanishes. Take
mass series too. In this note all conditions from here
through section 5 are on **constant terms** unless specified
otherwise. Use the physical polynomial identities including
r² = q², e² = 1 and the definitions of the inner entries.
Require A = m, nonzero m₁,m₂,m,c,K and

    h₊h₋ ≠ 0,      det Gram(q,u) ≠ 0,
    w(K+w²)(3K−w²)(2K−w²) ≠ 0,              w = e·z.             (2)

The Gram determinant uses the bilinear dot product. The
leading term of J gives z² = 2K, so e,z span a nondegenerate
plane. Put X = q−C. Since X = (A/r) q − D u and P = r u,
the pair X,P is independent. In two or three dimensions
these two vectors cannot both be orthogonal to e and z.

Reduce to the prime field at infinitely many primes as in
note 124, including i and the inverses indicated by (2).
In particular p ≡ 1 modulo four. Let j be any fixed positive
integer and put N_j = 2p+2+3j. For all sufficiently large
such p the series pʲ J is integral through order N_j in s,
and zero modulo p strictly below N_j−1. Indeed the count of
note 126 section 1 works unchanged for fixed j and the one
extra order. An extra denominator would need at least three
more orders from the source at 2p+1. From 2p the first
differentiation or the cost of an inner Z₂ bracket gives
the same exclusion. In this argument integrality is over
the mass parameter ring, before substituting mass series.

At order N_j−1 the residue is (3) of note 126. Write
Δ(t) = m₁(t)−m₂(t). If Δ has order ν < b, consider the
coefficient of t^(b(N_j−1)+ν). For ν = 0 the constant
moment M_(p−2) is nonzero by note 124. For 0 < ν < b
the moment starts in degree ν with coefficient −6 Δ_ν
modulo p. Indeed write the two masses as (m±Δ)/2 and
expand

    2^(1−p) [−(m+Δ)(1−Δ/m)^(p−2) + (m−Δ)(1+Δ/m)^(p−2)].

This also works at ν = b. For ν < b only the initial
moment coefficient times the other constant factors can
contribute. Taking j from 1 to 4, note 126 section 2
forces X,P both orthogonal to e,z, impossible by (2).
Thus Δ is divisible by t^b.

Now use the coefficient of t^(b N_j). At N_j−1 the moment
contributes −6 Δ_b, also when Δ_b = 0. At N_j the constant
masses agree, so apply (1) of note 127. As h_σ^p = h_σ in
these reductions, vanishing gives

    Σ_σ h_σ σ^j B₀ʲ Q̃_σ(e,z) ≡ 0,                                 (3)
    Q̃_σ = −m S(x_σ)/R + 3(a_σ·V)²/2 − 3 Δ_b σ i (a_σ·V)/(2m),
    a_σ = g_σ/h_σ,        x_σ = a_σ·Y/R.

Indeed the relative multiplier in the first residue is
(−6 Δ_b)/(4m) times σ i. We have removed a common i^(−j).
For every fixed finite list of j all these equations hold
at the same infinitely many primes. No assertion for
unbounded j at one prime is required.

## 2. Lifting the derivatives

Follow the Kepler flow of B₀ through Y = e, V = z at time
T = 0. Evaluate the σ term at time σ T. Its jth derivative
incorporates the factor σ^j in (3). Write y_σ = x_σ² on
this branch. If x_σ is constant then x_σ = 0 and a_σ·V = 0,
as is also seen from the parametrization below. In this
case S(0) = 1/2 for the chosen primes.

For a nonconstant x_σ replace F_p in note 127 by a complex
solution F of

    y(1−y) F″ + (1−2y) F′ − F/4 = 0.                              (4)

Allow a separate solution for each sign, analytic at y_σ(0).
The polynomial F_p solves (4) modulo p. Indeed the recurrence
is (k+1)² f_(k+1) = (k+1/2)² f_k and its right hand side
vanishes at k = (p−1)/2. At an ordinary point each fixed
jet is determined linearly by F,F′ there with denominators
avoiding all sufficiently large primes. At 0 the displayed
recurrence determines the jet from F alone. At 1 use the
same recurrence in 1−y. These statements also describe
the characteristic zero analytic solutions. At the two
singular points the indicated series converge locally by
the ratio test.

Consequently for every finite number of derivatives, the
equations obtained from (3) by this replacement form a
linear system in at most four initial values over the
number field. They have solutions modulo infinitely many
primes, supplied by F_p. Thus they are consistent in
characteristic zero. An inconsistent system would have
a linear combination giving 0 = 1, which reduces at all
but finitely many of these primes. The nested nonempty
affine solution spaces stabilize since their dimensions
can decrease only finitely often. We obtain a complex
analytic identity

    Σ_σ h_σ Q̃_σ(σ T) = constant,                                   (5)

using S(x) = 1 − [F(x²)+2x² F′(x²)]/2 for a nonconstant
argument and S(0) = 1/2 for a constant argument.

## 3. An algebraic chart for the two branches

Put L² = 2K−w², choose either square root L, and set

    B = L²/(2K),      U₀ = w/L,       a = K/(B L),
    D(U) = U+U³/3,    D(U)−D(U₀) = a T.

Here B is a length used only in this chart. In an
orthonormal basis of the outer plane the orbit is

    Y = B (1−U², 2U),           R = B (1+U²),
    V = 2aB (−U,1)/(1+U²).                                       (6)

Indeed K = 2a²B³. Differentiation gives the Kepler
acceleration and at U₀ the Gram matrix of Y,V equals
that of e,z, so choose the isometry matching them.
For the other branch change T to −T. A constant x_σ
requires the projection of a_σ on this plane to vanish,
by comparing the coefficients of 1,U,U² in (6).

The critical values of T on the plus branch are
(±2i/3−D(U₀))/a and those on the minus branch are
their negatives. The two sets differ. Their centres
could agree only if D(U₀) = 0, excluded by w ≠ 0
and w² ≠ 3K. They may have one common value.

## 4. The elliptic terms cannot contribute an algebraic function

Here are details to account for possible cancellation between
the two solutions of (4). First continue (5) a little to
a common ordinary point of all nonconstant arguments. Take
loops in the T plane based there that restore both algebraic
branches in (6). Exclude critical values and the images of
0,1,∞ of the nonconstant y arguments on all sheets. We may
avoid any further finite set of points and move the base
point slightly as necessary.

For either nonconstant argument y the action of these loops
on the two-dimensional solution space of (4) has no invariant
line. To see this first consider loops in the y plane.
There is a unique line of solutions analytic at zero and
a unique such line at one. Going around each point acts
by a nonidentity unipotent matrix fixing its line. Indeed
given the analytic solution f with value one there, a
second local solution is

    f(y) ∫ dy / [y(1−y) f(y)²],

as follows by substitution. The integrand has a simple
pole of nonzero residue. Each nonzero power of this loop
has the same unique invariant line. The two lines are
distinct when transported along the interval (0,1).
The series Σ b_k² yᵏ at zero diverges as y increases
to one. For instance k b_k² increases for k ≥ 1 by the
coefficient ratio, so b_k² ≥ 1/(4k). Thus the solution
is unbounded there.

Transport both loops back along the same path to the base
y value. We may detour around extra ordinary points
without changing their action. Some positive power of each
is induced by a loop in T restoring both branches. In fact
y is a nonconstant rational function of U and T is a
polynomial in U. Lift paths from y by local inversion,
avoiding the finite set of critical values, poles and
images of excluded points. The inverse branches are
permuted, so after repetition U and T return. Repeat
again if necessary to restore the other cubic branch.
Continuation of (4) therefore contains the two powers
with distinct invariant lines, proving the assertion.

For a nonconstant argument take the vector space of germs
at the common base point of the form

    [F(y)+2y F′(y)]/R

on its branch. This is a linear image of that solution
space, compatible with all the loops. The kernel is
invariant and hence zero or the whole space. Each nonzero
image is therefore irreducible of dimension two. The
sum of the two images has no nonzero fixed vector. Indeed
their intersection is invariant, so two nonzero images
either coincide or form a direct sum. This reasoning
allows the two pulled-back equations even to be identical.

The sum of the elliptic terms in (5) is fixed by all the
loops, since the remaining terms are rational in the
restored branches. It is therefore zero. This also covers
a single nonconstant argument or none.

## 5. An uncancelled singularity

After section 4 each summand of (5), up to its nonzero
factor h_σ, has the form

    −m′/R + 3(a_σ·V)²/2 + d_σ (a_σ·V),

where m′ = m in the nonconstant case and m/2 otherwise.
Take a critical value belonging only to the plus branch.
Continue the identity to the corresponding U = i or −i
on that branch, by a path in the U plane avoiding all
other forbidden preimages. This is possible since only
finitely many points are excluded. The other branch
remains bounded there since it is over a regular finite
value. On the plus branch a_σ·V has at worst a simple
pole in U by (6). If it has a pole the square gives
a double pole with nonzero coefficient. Otherwise
−m′/R gives a simple pole. Either contradicts (5).
This excludes every algebraic arc subject to (2).

## 6. Descent to rational starts

Use note 126 section 4 with the reciprocal of the product
in (2) in place of its exclusions, including the Gram
determinant. The factors involving w other than 2K−w²
stay away from zero along a sequence of failures. Indeed
w ≥ √K and the leading term of J forces z² = 2K+o(1).
For the last factor one needs slightly more precision.
Along the diagonal sequence of note 125 section 1,

    z² = 2K + O(s²)

by taking the truncation below order four, since there
is no order three and A tends to m. Hence 2K−w² differs
from |e ∧ z|² by O(s²). Under (1) with α tending to zero
it is eventually at least half that lower bound. The spin
slack keeps the Gram determinant away from zero. Thus the
adjoined reciprocal has subpower size and polynomial height
in precisely the sense of note 126. No inverse of a mass
difference is needed. Sections 2 through 5 of note 125
now give the contradiction to a diagonal sequence of
failures. This proves the assertion at the start.

The restriction on transverse motion matters here. For
a radial outer trajectory the arguments in section 4
can be constant at values other than zero and the
algebraic pole argument no longer separates the same
terms. Circular inner limits also remain outside (1).
