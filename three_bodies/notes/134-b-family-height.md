# 134. An explicit cutoff for a whole launch family

Fix the positive rational masses, G and d of
[note 133](133-b-shape-lines.md), with the mass restrictions
there. Take a rational linear space V of dimension k in the
eight raw relative coordinates of its section 4. Let h be
the maximum absolute coordinate of the primitive integer
vector of maximal minors of a basis of V. Thus h depends
only on V. A basis change multiplies all minors by the
same nonzero rational number, which disappears up to sign
on clearing denominators and dividing by the gcd.

Here is a proposed bound on δ = 1+2Ed/(GP) for **all**
rational survivors in V. A survivor keeps every separation
at least d for all future time. We consider only δ > 0.
For fixed masses, G and d the cutoff for a strict hit
decreases at worst as a constant times h⁻¹⁶. In particular
the result applies also to a sequence of different spaces.

I read notes [117](117-b-equilateral-height.md),
[119](119-b-shape-products.md) and 133. No external source
is used. [Python](../b_family_height.py) computes h and
[binding_cutoff](../b_shape_family.py) returns the bound
below or None outside the stated cases. The dynamical
estimates, field argument, norm bounds and their links
to the code are by hand. The tests check
[the minors](../../tests/test_b_family_height.py) and
[the cutoff](../../tests/test_b_shape_family.py) by example.

## 1. Formula

Write Ω² = GM/d³ = p/q in lowest terms and K = ℚ(√3,Ω).
Use the actual masses here. Write M₀ and P₀ for the sum
and pair sum of the **primitive positive integer** triple
proportional to the masses. Put

    L = 4M₀,      ρ² = 27P₀/(4M₀²),      α² = (2ρ−1)/4,
    B = binom(8,k) k! [4(p+q)]ᵏ h,
    b = min(10⁻⁴⁰, 1/(6000 B⁴)).

Use positive roots. We obtain the following lower bounds.

* For [K:ℚ] = 2 and 1 ≤ k ≤ 2, or [K:ℚ] = 4 and
  1 ≤ k ≤ 3, survival implies δ ≥ b.
* For [K:ℚ] = 4, k = 4 and α outside K(ρ), survival implies

      δ ≥ min(b, 1/(10¹⁹ (800 L² B)ⁿ)),      n = [K(ρ,α):ℚ].

In the last case n is 8 if ρ belongs to K and 16 otherwise.
For any positive rational t, √t belongs to K precisely when
one of t divided by 1,3,Ω²,3Ω² is a rational square. Indeed
√t must be an eigenvector of every sign change. The basis
1,√3,Ω,√3Ω has four distinct characters in degree four.
In degree two one uses just 1,√3. For irrational ρ the
condition on α follows from note 133. For rational ρ
apply the same square test to α².

## 2. A minor away from the large coordinate

Suppose δ < b and the motion survives. Use the linear map
to F,A,B₁,C of note 133 and call the image of V under
this map W. Reflection for positive spin does not change h.
In this section multiply the map by 2qΩd to estimate the
height of W. This leaves W unchanged. Its entries are
algebraic integers in K since qΩ = √(pq) and 2ζ has
integer or radical components. Each entry has magnitude
at most 4(p+q) under every embedding, by the formulas for
the two differences in each form. Apply the kth exterior
power of this scaled map to the primitive integer vector
of minors. This gives a nonzero vector u of algebraic
integers spanning the exterior line of W. Expanding the
minors gives |τ(uⱼ)| ≤ B for every index j and embedding τ.
A nonzero uⱼ therefore has magnitude at least B⁻³ by its
nonzero integer norm.

If W misses the F plane except at zero, choose a nonzero
minor on k of the six axes A,B₁,C. On W each F entry is
a linear combination of these k coordinates with coefficients
of magnitude at most B⁴ by Cramer's rule using u. Apply
this to the original unscaled forms. At least one F entry
has magnitude ≥ 1 while the chosen coordinates have
magnitudes ≤ 1500δ by note 133. Hence

    1 ≤ 1500 k B⁴ δ,

contrary to δ < b.

If W meets the F plane, the conjugates of this intersection
give subspaces on distinct planes as in note 133. In
degree four this requires k ≥ 4. In degree two the other
plane is B₁ if Ω is rational and A if Ω/√3 is rational.
For k ≤ 2 these two lines exhaust W. One of A,B₁ must
vanish, impossible by note 117.

## 3. The four lines

It remains to treat degree four with k = 4. Choose K-vectors
vᵢ on the four lines for i = F,A,B₁,C, scaling one so their
wedge in that order is exactly u. Write them as f,a,b₁,c.
Each product of one component from each is a signed coordinate
of u, hence integral over ℤ. There are sixteen such products.
Taking the Euclidean norm gives

    |f| |a| |b₁| |c| ≤ 4 B.                                      (1)

Take H,N as in note 133. Over T = K(ρ,α) put

    S = L H,
    R = (det S) N = (det S) Id − 4 J adj(S) (Lα Id−LJ).

All entries are algebraic integers by the formula for the
shape matrix, Lρ = 2√(27P₀) and (Lα)² = L(√(27P₀)−M₀).
Under any embedding, including nonreal ones, |α| ≤ 1,
|ρ| ≤ 3/2 and each entry of S is bounded by 5L.
The operator norms of S and its adjugate are at most 10L,
so |det S| ≤ 100L² and ‖R‖ ≤ 200L².

For each embedding τ of T let πτ be the permutation of
the four planes given by its signs on K. It is the identity
or a product of two disjoint swaps. If γ is an automorphism
of the algebraic closure then

    γ(vᵢ) = t(γ,i) v_(πγ(i)),       ∏ᵢ t(γ,i) = ±1.                    (2)

Indeed conjugating the scaled map of section 2 permutes its
coordinate blocks up to signs, and the input wedge is rational.
Thus γ(u) is that same signed permutation applied on the
exterior power. Comparing the reordered wedges proves (2).

For each τ take the number

    Dτ = det( bar(v_(πτ(F))) v_(πτ(B₁)),
              τ(R) (bar(v_(πτ(F))) v_(πτ(A))) ).

Here bar and multiplication are the ordinary polynomial
operations on pairs of components, extended algebraically.
We permute the original vectors and conjugate the matrix.
Each Dτ is nonzero. For the identity this is the positive
angle result of note 133 section 5 and det S > 0. For all
others apply (2) to an extension of τ.

The product of these n numbers is a rational integer.
Indeed the action on the four planes is transitive and
each Dτ has degrees 2,1,1,0 on the permuted vectors.
Each vector therefore occurs with total degree n. Applying
γ permutes the factors by τ ↦ γτ, apart from a multiplier
(∏ᵢ t(γ,i))ⁿ = 1. In each expanded term group the components
into n groups of one from each vector. Each group is
integral by section 3, as are the matrix entries. This
proves both rationality and integrality.

For the identity factor use the extra factor
g = |det(f̄ b₁,N(f̄ a))|/(|f|² |a| |b₁|) of note 133.
For the others use just the matrix bound. The vectors
in each factor are real, so multiplication by a barred
vector scales lengths by its norm. Consequently

    1 ≤ |∏τ Dτ| ≤ (200 L² |f| |a| |b₁| |c|)ⁿ g
                 ≤ (800 L² B)ⁿ 10¹⁹ δ

by (1) and note 133. This proves the stated bound.

## 4. A family reaching the limit

For masses 1,2,3 and G = d = 1 take relative coordinates

    (r,0), (r/2,s), (0,u), (v,u/2).

This space has h = 4. The computed cutoff lies strictly
between 10⁻²⁶⁴ and 10⁻²⁶³. For r > 1 the equilateral
circular choice s = √3 r/2, u = √(6/r), v = −√3 u/2
has δ = 1−1/r. Taking rational r down to one and
approximating the other entries by rationals sufficiently
closely preserves initial strict clearance and gives
positive δ tending to zero. Thus the conclusion can
force a future hit even for families admitting arbitrarily
close approximations to the limiting rotation. It gives
no general decision for fixed δ and unbounded h.
