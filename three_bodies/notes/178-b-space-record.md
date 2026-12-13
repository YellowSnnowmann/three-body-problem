# 178. Six measurements on a spatial excursion

The proposed obstruction of [note 132](132-b-integer-crossings.md)
extends to three dimensions. Keep its negative algebraic
energy, algebraic total angular momentum L, positive rational
masses, G = 1, future distance floor, and visits with an
unequal inner pair. There is no restriction on inclination.
[Note 179](179-b-axis-trace.md) gives an argument to include
equal masses as well.

Use a right-handed orthonormal frame with third axis e = Y/R
and first axis in the direction of the projection of L onto
the plane perpendicular to e. When that projection vanishes
use **any** first axis perpendicular to e. Record just the
six components of q,u in this frame. The measurement is
in physical units. No knowledge of the rotation to a fixed
frame is needed.

For any fixed η,H > 0 and positive integer D there are C > 1
and R₀ such that on either half of a returning visit with
peak M, or a zero-speed departure with M = ∞, if

    R ≥ R₀,      M ≥ R^C,     |u × (q × u)/m − q/|q|| ≥ η,

then at every integer radius R the record has maximum norm
distance greater than R^(−C) from every real algebraic tuple
with entry degrees at most D and heights at most R^H.
Use ordinary minimal polynomial heights as in note 132.
The assertion also works if R itself is real algebraic of
degree at most D and height at most R^H.

I read [notes 41](41-b-matched-limits.md),
[125](125-b-exterior-descent.md), [131](131-b-clock-certificates.md),
132 and [177](177-b-axis-log.md). No external source is used.
[Chemlean](../b_space_record.chem.py) checks scalar identities.
The estimates, height argument and joins to the first-leg
theorems are by hand.

## Recover the outer velocity

Write S = q × u, H₀ = Y × V and L = n S + f H₀. For the
outward half, or after time reversal for the inward half,

    a = √max(0, |L|²−n² S₃²),       L = (a,0,n S₃),
    H₀ = ((a−n S₁)/f, −n S₂/f, 0),
    V = (H₀₂/R, −H₀₁/R, v).

Time reversal negates q's velocity, V and L. Negating both
transverse axes preserves the frame convention, and the record
changes only by signs. Recover v from the energy by the
positive square root in note 132, now subtracting the squares
of both transverse components. For approximations use the
same formulas with clipping in a. When clipping acts the
new angular momentum need not have the original magnitude.
The first-leg test does not fix that magnitude.

Indeed if the six errors are at most ε = R^(−C), compactness
gives O(ε) error in S and O(√ε) in a, since clipping is
1-Lipschitz and (x−y)² ≤ |x²−y²| for nonnegative x,y.
The transverse velocity changes by O(√ε/R). The radial
radicand changes by O(ε+√ε/R²) since the potential and
inner energy have bounded first derivatives and both
transverse speeds are O(1/R). By section 1 of note 132
the true radicand is at least K/R for large R, K = m+c.
For C > 3 this gives a positive radicand and total error
O(R√ε) in √R V. All constants can be chosen uniformly in
the frame, even at the pole.

## Compare the two trajectories at the section

The compactness, velocity and spin estimates in section 1
of note 132 use only norms, central motion and the floor.
They apply in space by note 41. Thus both states satisfy
the required margins for a smaller fixed rational comparison
floor. The same is true of the eccentricity bound with η
halved for the approximant. The field degree, clearing
denominator and conjugate bounds in section 2 of note 132
apply to the reconstructed data, including algebraic R
and the two possible branches for clipping. No entry of
the unknown rotation occurs. The estimates are uniform
in C. The reconstructed energy is exactly the prescribed E.

Apply the descent using note 177. For a fixed order p the
absolute value of the truncated clock on the reconstructed
data is greater than twice the drift allowance, which in
turn is at least c₀ R^(−(p−2)/2) for some c₀ > 0, as
in section 3 of note 132. The clock polynomial changes by
O_p(R√ε) and the drift allowance is the same. Choose
C > p+4. The true gap therefore exceeds half this lower
bound for large R. Note 131 gives either permanent fast
escape or a turn with M = O(R^((p−2)/2)). Both contradict
the chosen visit. This proves the exclusion.

As in note 132, along any sequence of peaks tending to
infinity with a noncircular limiting binary, the exclusion
then holds throughout R₀ ≤ R ≤ M^(1/C) on both halves,
after dropping finitely many visits and choosing η small
enough. The same argument applies on a final parabolic
departure with noncircular limit. Nothing here forces even
one approximation that accurate on a motion starting at
a rational point.
