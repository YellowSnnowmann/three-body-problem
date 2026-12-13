# 169. Separating initial distortion from tilt

The previous direction test used equal initial sides.
Here is a necessary condition for **all spatial starts**
in the mass and binding band of [note 80](80-b-triangle-spin.md).
The squared gaps and normal speeds can cancel in the
leading equation. We give the exact shift that accounts
for this and an arithmetic consequence for rational data.
In particular the cancellation for masses 1,2,3 requires
two simultaneous vector equalities.

I read [notes 82](82-b-quarter-turn.md),
[83](83-b-velocity-uniqueness.md), [84](84-b-equilateral-tilt.md),
[85](85-b-shape-variance.md), [86](86-b-planar-rate.md),
[118](118-b-rate-planes.md), [167](167-b-signed-tilt.md)
and [168](168-b-tilt-angle.md). No external sources are
used. [Chemlean](../b_tilt_shift.chem.py) checks scalar
polynomial identities. The dynamical extension, matrix
reduction, field argument and height estimate are by hand.

## 1. The three triples

A possible survivor starts with noncollinear positions and
nonzero normal spin by note 82. Choose the normal for positive
spin and let z be the velocities along it, h = |z|. Use scaled
units. For each of the following triples remove its weighted
mean as in note 85,

    g     squared side lengths,
    k     dot products of each side with its velocity,
    y     squared differences of z.

Use the metric of note 86 and put s = max(|g|,|y|).
If s = 0 the start is equilateral with zero tilt and
note 84 applies. Otherwise define the matrices B,J,U,P,Q
and ρ,α as in notes 86 and 168, transporting the shape
operators by the isometry L. In particular J is the
transported quarter turn with the orientation just chosen.
Define

    F = U³+4U,         X = 9 B/ρ² − Id,
    C = 3(ρ²+12)/(2ρ²),
    K = k − J X g,           Y = y + C B g.

For survival we claim

    |F K + 3 B Y| ≤ 10²⁰ δ s.                                  (1)

Here K is a vector, separate from the energy-spin product
in earlier notes.

## 2. The error with both inputs present

Use the fixed initial plane of note 83. All-time estimates
in the original-band case of note 167 section 1 used only
note 82 and survival. They still hold with a₀ = a(0)
nonzero. Section 2 there starts with Z(0) = 0 as required.
In the weighted integral bounds the first line becomes

    [a] ≤ 2 |a₀| + 4 ([H]+10¹² δ N),

where H = c−T a and N = max([a],[H]). The second line
is unchanged. Thus N ≤ 200 (|a₀|+h²), and the same
backward integral, using the unnormalized D of note 84,
gives

    |c(0)−T a₀ + 2 F⁻¹ D(z)| ≤ 10¹⁶ δ (|a₀|+h²).                (2)

In this display the matrices act on shape before transport.
No division by h occurs. Since L D(z) = (3/2) B y, and
|D(z)| ≥ .04 h², we have h² ≤ 38 |y|. Also
|a₀| ≤ 2 |g| and |a₀| ≤ 1000 δ by the initial-plane
triangle estimates of notes 80 and 85. For the first
inequality note 85 uses the weighted triple norm, which
is at most the metric norm since ‖B‖ ≤ 1.

The exact formulas in note 85 section 3 at launch give

    |g−2 L a₀| + |k−L c(0)| ≤ 10¹⁰ δ (|a₀|+h²).                (3)

For details, |r−1| ≤ 10⁴ δ and |v/r−1| ≤ 10⁵ δ by
note 167. We have h² ≤ 3000 δ by the vertical part of χ.
Hence |c(0)| ≤ 10⁶ δ by note 85 equation (2).
Averaging the side and velocity dot products gives
|r u + ⟨a₀,c(0)⟩| ≤ 290 δ by note 82, so |u| ≤ 400 δ.
A triple of pair dot products of configurations b,c
has weighted norm at most √10 |b| |c| by the pair weights.
Removing the mean does not increase that norm and passing
to the metric of note 86 costs at most three since the
smallest eigenvalue of B exceeds .15. Substitution in
the two formulas gives (3).

Transport (2) and multiply by F, whose norm is below 100.
Use (3), ‖T‖ ≤ 2.25, and U T = −3B from the stable plane
identity. This yields

    |F k + (3/2)(U²+4 Id) B g + 3 B y| ≤ 10²⁰ δ s.              (4)

## 3. Computing the shift

Write r = ρ, d = 1.5+r and suppress the identity matrix
in scalar summands. We need

    F J X + (3/2)(U²+4) B = 3 C B².                            (5)

By note 168, d F = α P + J Q and
U = α(3B+r)/d + J(3B−3−r)/d.
Use U² = 2α U−r and B² = B−r²/9.
For a symmetric two by two matrix A,
A J = J adj(A) and J A J = −adj(A). Hence the coefficient
of α J on the left of (5), multiplied by d, is

    adj(P) X + 3(3B−3−r) B = 0.

Indeed adj(P) X = r(3B+r) by multiplication using B².
The remaining contribution from F J X is
(3+r)(3B+r) X/d since adj(Q) = −(3+r)(3B+r).
The remaining contribution from the second term is

    (3/2) ((r−1/2)(3B+r)/d + 4−r) B.

Replacing B² again, the combined coefficients of B and
the identity are respectively

    (3+r)(27/r²+9/r−3)/d + (3/2)((r−1/2)(3+r)/d + 4−r)
        = 9(r²+12)/(2r²),
    −(3+r)²/d − (r−1/2)r²/(2d) = −(r²+12)/2.

These are the two cleared identities in the scalar file.
They give 3 C B², proving (5). Now (4) is exactly (1).

## 4. Rational data and the exceptional equation

Let D₀ be the physical floor and G the gravitational
constant. On rational input g,y have rational entries.
For y use the rational cross product of two sides to
compute the squared normal components. All components
of k are rational multiples of √q where q = 1/(G M D₀).
The entries of J are rational multiples of √3 by note 86.

Assume

    α ∉ E = ℚ(ρ,√3,√q).                                        (6)

This holds for every irrational ρ, including masses 1,2,3.
Indeed the embedding negating ρ extends to E with real
image since all its generators have real conjugates.
It makes α² negative. For rational ρ the only exceptions
are when α²/q or α²/(3q) is a rational square. This
follows by the square classes of the biquadratic field,
since α ∉ ℚ(√3) by note 118. Equivalently write a possible
square root as a+b√q over ℚ(√3) when the extension has
degree two. Its square in ℚ forces a b = 0.

Under (6), the only exact zero of the left side of (1) is

    k = J X g,             y = −C B g.                          (7)

Indeed d F K = α P K+J Q K. All entries except the factor
α are in E. Thus P K = 0, giving K = 0 by positive
definiteness in note 168, and then B Y = 0 gives Y = 0.
The converse follows directly. Since X has eigenvalues
λ/(λ(1−λ))−1 > 0 for eigenvalues λ of B, (7) with
s positive requires g,k,y all nonzero. It also requires
q/3 to be a rational square by the entries of J. In
particular if 3 G M D₀ is not a rational square then (6)
rules out cancellation entirely.

The remaining square classes can also be separated. They
have rational ρ. The numbers 1, √3, α, √3 α are linearly
independent over the rationals by note 118.

* If α²/(3q) is a rational square, write k = √3 α w with
  rational w. In d F K + 3d B Y the only pure √3 term is
  √3 α² P w. Thus w = 0. The √3 α term then forces
  P J X g = 0, so g = 0 and y = 0, contrary to s > 0.
* If α²/q is a rational square, write k = α w with rational
  w. Separate the rational part and the multiple of √3 α.
  The leading expression vanishes exactly when

      Q w = adj(P) X g = ρ (3B+ρ) g,
      3d B Y = −α² P w − adj(Q) X g.

  Indeed the part containing J once is
  α (J Q w − P J X g), and the double occurrence uses
  J Q J = −adj(Q). Since Q and B are invertible this
  determines w and y uniquely for each g.

Thus for all rational masses only two possible square
classes of q admit any exact cancellation at positive s.
One is three times a rational square. The other can occur
only for rational ρ and is α² times a rational square.

## 5. A height restriction allowing unequal sides and tilt

Fix the rational masses. For s positive let b be the
largest absolute component of g and y taken together.
Then b > 0 and s ≤ 3 b by the metric bound in section 2.
Let H be any common denominator for the rational entries

    gᵢ/b,       yᵢ/b,       kᵢ²/b².

Every survivor must satisfy at least one of the following,

* The exact leading expression F K + 3 B Y vanishes.
* H ≥ c δ^(−1/16) for an effective positive constant c
  depending only on the masses.

Indeed the normalized entries of k are bounded in absolute
value by a fixed constant. This follows from (1), the
bounds on g,y and invertibility of F. In the field E(α),
each embedding preserves the absolute values of these
individual components since their squares are rational.
The field degree is at most 16. Multiplication by H makes
every normalized input entry an algebraic integer, including
kᵢ/b since its square after multiplication is an integer.
The matrices have entries in a fixed number field up to the
two orientations. Choose a common positive integer clearing
their coefficients into algebraic integers, for example
by leading coefficients of integer polynomial equations.

If a component of the normalized expression is nonzero,
its product over embeddings has absolute value at least
a fixed constant times H⁻¹⁶ by integer norm. All factors
except the original one are bounded by fixed computable
constants using the coefficient conjugates. The original
one is at most a fixed multiple of δ by (1). This proves
the assertion. For fixed normalized data the cutoff is
even simpler. A nonzero left side of (1) divided by s and
10²⁰ gives a positive explicit lower bound on δ itself.

These restrictions concern possible survivors. Neither
(7) nor cancellation in the second square class proves
survival. Arbitrarily high normalized denominators remain
an obstacle even away from exact cancellation.
