# 154. Even a single algebraic shape direction fails at second order

[Note 151](151-b-quadratic-obstruction.md) excluded a quadratic
correction on an entire plane. Here is a proposed strengthening.
Take both common variables C,P as indeterminates, with the
three unequal masses of [note 65](65-b-euler-exit.md). Work over
an algebraic closure of the fraction field of ℂ[[C,P]].
Call an element algebraic if algebraic over ℂ(C,P).

There is **no** nonzero algebraic shape vector Z and algebraic
shape vector h such that the graph expression of
[note 153](153-b-spatial-dimension.md) satisfies

    W(C,P,s Z + s² h) = O(s³).                                    (1)

This includes vertical changes and arbitrary mixtures with
horizontal ones. In particular the formal graph contains no
nonconstant algebraic shape arc through zero shape over the
generic common state. The assertion concerns variation over
the two common coordinates. It does not decide (1) after
specializing them to a particular rational pair.

I read notes 65, [66](66-b-euler-space.md),
[113](113-b-euler-phase.md), [115](115-b-bounded-phase-count.md),
[138](138-b-euler-refinement.md), [148](148-b-euler-split.md), 151
and 153. I use the formal Newton–Puiseux result cited in
[note 152](152-b-planar-dimension.md), with no other outside source.
The dynamics, continuation and algebraic deductions here are by
hand. [Python](../b_euler_vertical.py) checks the new modular
obstruction with [tests](../../tests/test_b_euler_vertical_obstruction.py).
The horizontal calculation is the one in note 151.

## 1. The vertical block

Use the horizontal shape coordinates of note 151 and write the
vertical displacement and velocity as

    z = r u,      k = P u + v/r,       r = 1/(1+C).

As in note 151 use the time variable increasing at rate 1/r².
The linear vertical block on (u,v) is

    B = [       0           1 ].
        [ (1−D)/(1+C)−1     0 ]

Indeed the physical vertical acceleration at linear order is
−D u/r², and differentiating r u twice gives the common radial
acceleration times u plus u″/r³ with primes in the new time.
The common radial acceleration is 1/r³−1/r². Thus B at C = 0
has exponents ±i√D.

Write A for the horizontal matrix, M = diag(A,B). Use Y for
the six shape entries. The quadratic forcing G of the shape
equation has horizontal part equal to that of note 151 plus

    (3β/2) e₃ u²/(1+C),          e₃ = (0,0,1,0).

Indeed note 66 section 1 gives this force at radius one. The
common height and vertical velocity are quadratic by note 153,
so the mixed product with the common height there has order at
least three. The scaling is exactly that of note 151 section 2.
The common variables have no linear shape terms in their field.
Reflection precludes a horizontal force term with just one
vertical factor. We will not need the vertical part of G.

## 2. Work first on one complex line

Set C = x, P = −i x. Then the common derivative ∂ becomes
i x d/dx. Use algebraic coefficients over ℂ(x) in an algebraic
closure of ℂ((x)) in sections 2–5. The splitting of note 148
gives rational projectors onto the two horizontal planes V₊,V₋
on this line. Write Vᵥ for the vertical plane and V = V₋ ⊕ Vᵥ.
Extend Π₊ by zero on Vᵥ. In shape degree write

    W = l Y + W₂(Y) + O(shape³).

By notes 148 and 153 the algebraic vectors killed by l are exactly
V. The two entries on any algebraic basis of V₊ are therefore
linearly independent over the algebraic coefficients.

We need two elementary facts about the transport of vectors
on V₋ and Vᵥ. For columns use the derivative ∇ = ∂−M and
its induced derivatives on tensors and duals by the product
rule. The planes are preserved by ∇. Call a subspace invariant
if ∇ sends its elements into it. This definition allows a basis
depending algebraically on x.

* Neither plane has an invariant algebraic line. The same is true
  of their duals.
* Their symmetric squares have no nonzero proper invariant
  algebraic subspace. There is no invertible algebraic map between
  these two squares commuting with ∇.

For the first fact the linear equation is dY/dx = M Y/(i x).
It has just three possible singularities 0,−1,∞. At −1 the
residue is square zero. At infinity the horizontal limiting
matrix before the factor 1/(i x) has eigenvalues 0,0,2i,−2i
and the vertical one has eigenvalues ±i. The residue in 1/x
has integer eigenvalues. The two corresponding meridians are
therefore unipotent by the small-circle argument of note 113
section 3. The restrictions and duals are unipotent as well.

At zero the analogous argument gives the spectra on V₋ and Vᵥ

    exp(±2πiω),        exp(±2πi√D),

respectively. Use bases regular at zero obtained by projecting
constant vectors, so their derivatives do not change the residue.
Neither spectrum contains one. In fact ω has degree four since
ω² generates a real quadratic field and has negative conjugate
−λ², so it cannot be a square in that field. Also D = 60224/27675
is not a rational square.

An algebraic invariant line continues as a transported line.
Indeed on a regular disk a generator has derivative ∇ equal to
a scalar times itself, and scalar rescaling gives a solution.
It returns after a positive power of each meridian by finite
branching. Here one can realize the finite collection of algebraic
entries as analytic branches at an ordinary base point, by taking
a root of a separable primitive equation away from its discriminant
and denominators. Implicit differentiation respects this embedding.
Additional branch points are avoided by detours in ordinary disks.
A unipotent matrix with a power preserving a line fixes every
vector on that line. This follows by expanding the power minus
identity as the nilpotent part times an invertible polynomial.
The meridians at −1 and infinity generate the continuation, so
the return about zero would have a fixed nonzero vector, impossible.

For the second fact, a proper nonzero subspace of a three-dimensional
square gives a line in that square or in its dual by annihilation.
Over algebraic coefficients a binary quadratic factors. In an
invariant line generated by a product of two distinct linear factors,
differentiating and reducing modulo either factor proves that factor
generates an invariant line. For a repeated factor cancel one copy
after differentiation and use characteristic zero. This also works
in the dual, contradicting the first fact.

An invertible intertwiner would return after some positive number
n of turns about zero and conjugate those powers of the two returns
on the squares. Besides one their eigenvalues are exp(±4πi nω)
and exp(±4πi n√D). Equality would put ω in ℚ(√D), impossible.
This proves both facts.

## 3. Differentiate a single relation

Regard W₂ and G as linear maps on symmetric tensors, with Z²
standing for Z ⊗ Z. Put

    T = Sym²(V₋) ⊕ Sym²(Vᵥ).

The missing mixed products are killed by W₂ by reflection.
Let U be the space of algebraic ξ in T for which there exists
an algebraic h in V₊ satisfying

    l h + W₂(ξ) = 0.                                               (2)

Such h is unique, so h = H(ξ) is an algebraic linear map on U.

The formal derivative of W along the field is a scalar multiple
of W. Let k₀ be the constant shape term of that scalar. Comparing
degrees one and two gives

    ∂l + l M = k₀ l,
    ∂W₂ + W₂ M⁽²⁾ + l G = k₀ W₂           on T,

where M⁽²⁾ acts on each input in turn and adds. The term from
the degree-one multiplier times l vanishes on T. Changes to the
common field start in degree two and W has no constant shape term.
Thus differentiation of (2) yields

    l (∇h − Π₊ G(ξ)) + W₂(∇ξ) = 0.

In particular U is invariant and

    ∇(H(ξ)) − H(∇ξ) = Π₊ G(ξ).                                   (3)

If U is nonzero it contains at least one entire summand of T.
Indeed the intersections and projections are invariant, so are
zero or full by section 2. With both intersections zero a nonzero
U would be the graph of an invertible intertwiner, also excluded
there. We only have to rule out (3) on each whole summand.

## 4. Two inconsistent rational equations

Average over the conjugates of H over ℂ(x) in (3), as in
note 151. The planes and all the forcing coefficients are
rational on this line. The average would therefore give a
rational solution. For Sym²(V₋) extend the inputs by Π₋.
After division by 3β/2 this is exactly equation (4) of note 151.
Its rational solutions were excluded there by the order-seven
residual.

For Sym²(Vᵥ) keep the two vertical inputs and write the output
in four horizontal coordinates. After the same division we need

    i x H′ = L(A,B) H + F(x)/(1+x),
    L(A,B) H = A H − DH[B (u,v)ᵀ],       F(x) = Π₊ e₃ u².

Here H is written as a homogeneous quadratic polynomial in u,v.
At x = 0 the exponents of L are one of ±λ,±iω minus one of
0,±2i√D. None is an integer multiple of i by section 2.
At −1 the residue operator is nilpotent since both residue
matrices are nilpotent. Thus by the pole comparisons of note 151
section 4 there are no finite poles. At infinity the corresponding
differences are integer multiples of i of absolute value at most
four. F has degree at most two by the projector formula, so the
forcing grows at most linearly. Hence H has degree at most four.

Write (1+x)A = A₀+x A₁ as in note 151, and

    (1+x)B = B₀ + x B₁,    B₀ = [ 0  1 ],     B₁ = [ 0  1 ].
                                  [−D  0 ]          [−1  0 ]

For Lⱼ = L(Aⱼ,Bⱼ) solve in the twelve coefficients, ordered
by output then u²,uv,v²,

    (i n I − L₀) Hₙ = Fₙ − (i(n−1) I − L₁) H_(n−1)

for n from zero through four. Take H_(−1) = 0 and F₃ = F₄ = 0.
The last required equation is (4i I − L₁) H₄ = 0. Use the same
field reductions and full rank checks as in note 151 section 5.
The code interpolates the degree-two forcing at 0,1,2 and solves
all five systems. Run from the root

    PYTHONPATH=three_bodies uv run python -c 'from b_euler_vertical import obstruction; print(obstruction(181,19,28))'

The first entry of the last left side is **102 modulo 181**.
The check at (193,81,14) gives **30 modulo 193**. Either excludes
the needed rational solution, proving U = 0.

## 5. From the line to the full statement

We have proved that on the complex line the only algebraic
solution of (2) with h in V₊ and ξ in T is the zero pair.
This statement passes to the two common variables. Use

    x = (C+iP)/2,      y = (C−iP)/2.

Expand first in y with coefficients in ℂ((x)). All projectors
and the rows of the formal equation are regular in y in this
sense. Choose algebraic bases by projecting constant vectors
independent after projection at the origin, also for the
symmetric squares. These bases remain bases on setting y = 0.

If a nonzero pair solved (2) in the two variables, embed its
finite extension of the formal fraction field into Puiseux
series in y over an algebraic closure of ℂ((x)), extending the
given expansion. This uses Newton–Puiseux. Its coordinates in
the chosen bases are algebraic over ℂ(x,y). Divide them all
by the same least fractional power of y, so that they have
nonnegative orders and at least one has order zero. Their
constant terms are algebraic over ℂ(x). Indeed for each rescaled
coordinate clear its polynomial equation and remove common
powers of y before setting y = 0. Equation (2) is homogeneous
in the pair. Taking constant terms would give a nonzero pair
on the line, a contradiction.

Finally the first order condition in (1) puts Z in V. Writing
Z = a+b in V₋ ⊕ Vᵥ, the second order condition is (2) with
the projected h and ξ = (a²,b²). Thus a = b = 0. The same
argument excludes a Puiseux shape arc with algebraic coefficients
and positive leading order j. Take the coefficients at j and
2j, since no other orders contribute to W₂ at 2j.

The obstruction is to a shape arc at fixed, independent common
variables. A branch on which the common variables obey a separate
equation, or which meets the zero shape plane only at the origin,
need not furnish such an arc.
