# 146. All phases and amplitudes in the shrinking Euler table

Here is a proposed result for review. Use the three unequal masses,
scaling and floor in [note 113](113-b-euler-phase.md). In the table of
[note 139](139-b-phase-amplitude.md) section 3 take **all** rationals

    0 < e ≤ H^(−γ),    1/2 ≤ t ≤ 1,    0 < h ≤ .01,    |s| ≤ 2,
    heights of t,h,s ≤ Hᴮ,    H = height(e),

for fixed 1/2 < γ ≤ 1 and integer B ≥ 1. There is a positive integer K
such that for all sufficiently large H every entry satisfies

    |s − F(e,t,h)| > H^(−K).                                      (1)

In particular **no entry stays**. The finite [test of note 138](../b_euler_refine.py)
with the square of the bit length of H decides every entry in polynomial
time, giving a strict hit or safe permanent escape. The last exceptional
H is ineffective. There is no condition on an equation describing t or h.

The new step is to use the two actual velocity components in place of
the amplitude and slope. In these coordinates a supposed sequence
of very close rational points would force an algebraic curve at zero
shape velocity. [Notes 144](144-b-euler-phase-laws.md) and
[145](145-b-euler-twist.md) then rule out that curve. We need their
argument also for complex phases leaving every compact annulus.

I read [notes 68](68-b-stay-graph.md), 113,
[115](115-b-bounded-phase-count.md), [137](137-b-moving-amplitude.md),
[138](138-b-euler-refinement.md), 139 and the statement and remark on
Schmidt's Subspace Theorem in [Evertse, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I did not check that theorem's proof. The dynamical, complex and
arithmetic arguments and joins to those notes are by hand.
[Chemlean](../b_euler_coordinates.chem.py) checks cleared coordinate
identities. [Python](../b_euler_coordinates.py) constructs the rows and
runs the finite test. [The tests](../../tests/test_b_euler_coordinates.py)
give exact examples. They do not establish the asymptotic assertion.

## 1. More general coordinates

In common and shape coordinates before physical scaling take

    common position (1/(1+x),0),       shape position (0,0),
    common velocity (y,1+x),           shape velocity (u,w).

Take rational x,y,u,w of heights ≤ Hᴮ. Fix C ≥ 1. Use a positive
rational scale τ of height H such that

    max(|x|,|y|,|u|,|w|) ≤ C τ,      τ ≤ H^(−γ).                  (2)

One may take τ to be the absolute value of any nonzero coordinate,
or the positive square root, if rational, of

    x² + y² + η (u²+w²),          η = J/I

with I,J as in note 113. The spin in calculation units is I and
the energy is I/2 times this expression minus I/2. In particular
all sufficiently small launches are on the negative side.

For all large H on this promise the only STAY launches have
u = w = 0. More precisely, otherwise the signed difference A₀ of
note 138 section 5 obeys

    |A₀| > H^(−K)                                                  (3)

for some K depending only on the fixed bounds and problem data.
Thus the direct test with the square of the maximum input bit length
as precision eventually decides all launches in (2). The geometric
conditions of note 138 hold as the coordinates go to zero. At least
one coordinate is nonzero and its denominator is ≥ 1/(C τ), so the
precision grows faster than log H. The earlier Euler test decides
the zero shape case. A return of None outside the asymptotic guarantee
leaves the outcome open.

For the table take τ = e,

    x = e cos θ,       P = e sin θ,       a = η h² (1+s²),
    y = P (1−a)/(1+a),     w = 2Ph/(1+a),      u = w s.

Then τ² is the displayed sum, w is positive and heights have the
required bound after increasing B by a fixed amount. In comparing
the launch to the one on the graph with s replaced by F, the change
of all coordinates is at most a constant times |s−F| by the rational
formulas on the box. A₀ is Lipschitz by note 68. Hence (3) gives (1)
after increasing K. We prove (3) below.

## 2. Consequences of a sequence violating the estimate

If (3) fails, take H tending to infinity with nonzero shape velocity
and |A₀| ≤ H^(−j) at index j. Pass to one choice of scale in (2).
Use the subsequence of note 137 section 1 so that polynomial
equalities over the algebraic numbers in all coordinates and τ
either hold eventually or fail eventually. As there, work in the
fraction field of these sequences up to eventual equality.

Write the planar normalized state as

    Y = (1/(1+x)−1, y, 0, 0, u, w).

Write l for the growing row and Π for the nongrowing projection
in note 115. With G as in note 68,

    A₀ = lY − G(ΠY) = b (u−s₀ w) + O(τ)(|u|+|w|),      b ≠ 0,
    s₀ = −2λ/(λ²+D−1).

Indeed G is C² with zero derivative at zero, and vanishes on the
common plane of nearby Kepler motions. The linear term follows
from note 113. The maximum of |u|,|w| is ≥ H^(−B). Thus w is nonzero
eventually, |u| = O(|w|) and s = u/w satisfies

    s−s₀ = O(τ).

Its height is at most H^(2B). By note 137 section 4 with k = ℚ,
τ and s are algebraically independent over ℚ as sequences. The
argument there uses just this approximation, the four conjugates
of s₀ and γ > 1/2. In particular the field generated by x,y,w,s
has transcendence degree d at least two. Indeed τ is algebraic
over that field in each allowed choice.

We also have one fixed formal series L(x,y,w) over the quartic
field 𝕂 = ℚ(λ) such that for every fixed positive integer m

    s = L_<m(x,y,w) + Oₘ(τᵐ).                                     (4)

Here subscripts truncate below total degree m. To see this use
the formal graph expression W of note 115 section 1 evaluated at
Y with u = ws. Every term is divisible by w since the common
plane has identically zero graph expression. After division the
constant in x,y,w is b(s−s₀). Solve for s formally to get L.
Coefficients at each order before implicit solution are polynomials
in s, so fixed truncations are uniform for bounded s.

For the error, move the launch to the actual graph by subtracting
A₀ times the growing eigenvector normalized by l. This leaves ΠY
unchanged. The new small planar state is physical in the radial
chart with unit normalized spin, using the angular component
determined by that spin. Its STAY orbit stays O(τ) by note 115
section 1. The size argument there needs only the initial size
and the graph property on the orbit. Integrating the truncated
invariance equation backwards as there gives W through degree k
of size Oₖ(τ^(k+1)) initially. Returning to Y costs Oₖ(H^(−j)).
Division by w costs at most Hᴮ. Take k > m+B/γ+1 and truncate
the divided series below degree m. Its s derivative stays away
from zero by the constant term. Comparing with the formal root
through that order proves (4). This argument requires only finite
order approximations even if the full formal graph diverges.

## 3. No algebraic curve of common coordinates

Let L₀(x,y) = L(x,y,0). On **any** nonconstant convergent algebraic
arc x(v),y(v) over ℂ through (0,0), L₀(x(v),y(v)) is transcendental
over ℂ(v). Here v is a local variable, with a further root change
allowed. This is the needed form of the continuation result.

Indeed L₀ is the slope given by first variation of shape velocity.
It equals S(x,y,0) of note 115 since the h derivative in its launch
at zero leaves the common velocity unchanged and multiplies the
shape direction by 2y. Dividing out that factor gives the same
formal equation even at y = 0.

If x²+y² vanishes identically, the arc lies on one of the two
complex lines of note 115 section 2. Its transcendental series U
or the conjugate series is evaluated at 2x. This stays transcendental
since v is algebraic over ℂ(x) on a nonconstant algebraic arc.

Otherwise put

    T² = x²+y²,      z = (x+i y)/T,     1/z = (x−i y)/T.

Use a root change so T is holomorphic, and a as in note 144.
Then z is algebraic over ℂ(a), since T is nonconstant. The crucial
facts at the initial end are

    T z → 0,          T/z → 0.

The circle ζ = z exp(iφ), 0 ≤ φ ≤ 2π, therefore separates 0,a
from 1/a,∞ for small nonzero v. It gives the same physical free
loop used in note 145. On this circle the coefficient in the
variation is 1/(1+x cos φ−y sin φ) in place of 1/(1+T cos θ).
It depends analytically on x,y through zero uniformly in φ.
Thus all four projected pairs remain distinct and nonzero and
the multipliers have the limits of note 144, even when z tends
to zero or infinity.

More explicitly, substitute C = x cos φ−y sin φ and
P = x sin φ+y cos φ in the pairing proof of note 144 section 1.
This identifies L₀ with the Taylor series of the analytic eigenline
ratio in the two variables x,y, by the same uniqueness. Its
restriction to the arc is therefore the actual continued germ.
Note 145 now applies unchanged after starting on this separating
circle. A connector to the unit circle exists in the annulus
|a| < |ζ| < 1/|a|. The section there is allowed to be algebraic,
and the twist near a = 1 already treats every limit of the moving
endpoint. No loop of a around zero with fixed base point is needed.
This proves the claim.

In particular L is transcendental over ℂ(x,y,w). A relation after
removing common powers of w would specialize to one for L₀.
Restrict to a generic line y = c x on which at least one nonzero
polynomial coefficient remains nonzero, contradicting the claim.

## 4. How many independent coordinates can remain?

Work in 𝕂[[x,y,w]], now using letters also for indeterminates.
Let I be generated by any fixed finite list of polynomials vanishing
on the sequence in x,y,w,s, **after** replacing s by L. Write
D_m for the dimension over 𝕂 of the quotient by I and all terms
of degree ≥ m. Then D_m cannot be O(m^(d−1)).

Indeed choose d algebraically independent members of x,y,w,s.
Consider rational linear combinations of their monomials through
degree l. Vanishing in this quotient after substitution gives at
most 4 D_m rational linear equations. If the stated bound held,
take m = ceil(C₁ l) with γ C₁ > 8B. For large l there are more
unknowns than equations. Fix one such l and a nonzero solution,
clearing denominators. This polynomial on the sequence is O(τᵐ).
To check this, write its truncated expression as a sum of multiples
of the generators modulo degree m. Only finitely many coefficients
are needed. Evaluate the equality using (4) for each occurrence of
L and use that the original equations vanish exactly. Terms of
order ≥ m cost O(τᵐ) by (2).

A nonzero value has magnitude ≥ H^(−8Bl) by clearing the rational
coordinate denominators, including that of s. Thus the polynomial
vanishes eventually, contrary to independence. This proves the
dimension assertion.

With no equations D_m = O(m³), excluding d = 4. For d = 3 take
any one nontrivial equation on the four coordinates. It remains
nonzero on substitution by section 3. If its order is r, its
multiples by polynomials of degree below m−r are independent
modulo degree m, since orders add. Subtracting their dimension
leaves O(m²), another contradiction. Thus d = 2.

## 5. Cut the surface by w = 0

Since w tends to zero through nonzero values it is transcendental
over ℚ in the sequence field. Take a nonzero polynomial relation
A(x,y,w) over ℚ, removing common powers of w. Then A(x,y,0) is a
nonzero polynomial vanishing at the origin. Choose rational linear
coordinates r,v in x,y making A(x,y,0) monic in v after constant
rescaling. Choose the v axis off the zeros of its top homogeneous
part. There is also a nonzero rational relation B(r,s,w) since
d = 2. Again remove common powers of w, so B(r,s,0) is a nonzero
polynomial in r,s. Both divisions are legitimate since w ≠ 0.

Use these two equations for I. We show that modulo w the formal
quotient has finite dimension. Work over ℂ for this calculation.
Rank on each finite truncation is unchanged by extension of scalars.

Write A₀(r,v) for the monic polynomial just obtained, unrelated
to the signed graph difference. Split off its monic factor a(r,v)
from the roots tending to zero, retaining multiplicities. For
detail, separate repeated factors over ℂ(r) and continue the
distinct roots on a small punctured r disk avoiding any further
collisions. They have finite permutation, so are single valued
after r = zⁿ. They remain bounded by monicity and hence extend
holomorphically there. The product from roots with zero limit
is invariant under the permutation, so its coefficients are
convergent in r. All other factors together give a unit at the
origin. In particular a(0,v) = vᵏ for some k ≥ 1.

Modulo a, formal series can be reduced to the basis 1,v,...,v^(k−1)
over ℂ[[r]]. Indeed vᵏ reduces to a multiple of r, so coefficients
in the reduction of successive v powers converge r-adically to
zero. Equivalently multiplication by v is given by the companion
matrix C with Cᵏ divisible by r. Evaluate

    b(r,v) = B(r,L₀(x,y),0)

on this matrix. Its determinant is nonzero. Over the root change
above it is the product of the values of b on the roots, by
triangularizing C, or first using polynomial truncations and
passing to the limit. Every such root gives a nonconstant
algebraic arc through the origin since r = zⁿ. None of these
values is zero by section 3, since B(r,s,0) is nonzero. Therefore
the determinant is a power of r times a unit. By the adjugate
identity the quotient by a,b is killed by that power of r.
It has finite dimension, as claimed.

Finally filter the quotient defining D_m by powers of w. Each
successive quotient is an image under multiplication by wʲ of
the quotient modulo w, and there are at most m layers. The
finite dimension just proved gives D_m = O(m). This contradicts
section 4 for d = 2, proving (3) and hence (1).

The height and shrinkage conditions matter in this argument.
In particular the four-conjugate estimate in section 2 uses
γ > 1/2. The proof covers a family of positions on one Euler
line with a full planar velocity perturbation. It does not
treat general nearby shape positions, arbitrary rational points
on the STAY graph, or distant returning triples.
