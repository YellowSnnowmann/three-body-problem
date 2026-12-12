# 104. The clearance required at each inclination

The leading coefficient in [note 103](103-b-pericentre-clearance.md)
is reached only near coplanarity on a long safe orbit.
We compute the larger coefficient at other inclinations.
At perpendicular inclination the smallest possible
coefficient is still strictly larger than the coplanar
one. Attaining that smaller polar value on a recurrent
orbit requires a specific spin projection.

I read notes [95](95-b-forced-pair.md),
[97](97-b-angular-growth.md), [98](98-b-parabolic-growth.md),
[100](100-b-polar-alignment.md), [101](101-b-cubic-clearance.md)
and 103. No outside source is used. All joins between
the finite estimates, averaging, orientation limits,
optimization and example are by hand.

## 1. Asymptotic restrictions

Use the units of note 95 and the J of note 103. Take
fixed positive mass ratios. Assume pair 12 closest,
weak floor one and recurrence. At the tested instant
suppose

    P = |h₀|²/K → ∞,      p = 1/√P,
    E + 1/2 = O(p⁶),      J₀ = o(p⁶).

For instance the last condition holds at radial maxima
with R₀/P³ → ∞. Write k = s/|s|, m = h/|h|, c = k·m
and suppose c₀ tends to c_*. Put

    L = liminf (E+1/2) P³/γ.

For an unequal pair the hypotheses are impossible by
note 101. For an equal pair the following bounds hold.

* If c_* ≠ 0 then L ≥ 2(2−c_*²).
* If c_* = 0 then

      L ≥ L_p = (1+x)³(2−x²)/4,        x = (√31−1)/5.

  In particular L_p > 2. If 2ρ s₀·h₀ stays away
  from one then L ≥ 4.

More precisely in the polar case, on any subsequence
with limiting normalized energy below four, one needs

    2ρ s₀·h₀ → 1.

If the limit is exactly L_p, also k₀·A₀ → 0. This
last alignment differs by a quarter turn from the
unequal mass alignment of note 100.

## 2. A bound on each circuit

Use τ = 3γ p³ θ/(4√K) as in note 95. We can follow
the orbit through τ = C/p for **any fixed C**.
The uniform estimates are

    |b| + |a−1| = O(p⁶),     J = o(p⁶),       |A| = 1+o(1).

Indeed R ≥ const √P first by angular momentum and
the energy bounds for a safe orbit. Also s stays
bounded and h = h₀+O(1) as in note 95. Section 2
of note 103 gives R ≥ const P and B ≤ O(p⁶)
throughout the safe future. That proof uses just
an upper bound of order p⁶ for E+1/2 with constants
adjusted. At the test point J₀ implies B₀ = O(p⁶)
so |A₀| tends to one. This justifies also the use
of note 101 for unequal masses.

On the indicated window the energy with full Kepler
mean, J_mean of note 103 section 7, changes by O(p⁸)
by note 100 section 2. Its initial difference from J
is O(p¹⁰), since a−1 and b initially are O(p⁶)
by energy and note 89 and the octupole vanishes.
Since the potential is O(p⁶), this gives B = O(p⁶)
throughout. Repeating the same estimates on a,b,J
gives the asserted bounds. This argument never needs
a lower bound on the magnitude of B.

On each circuit N follows rotation about m with
error O(p⁴). Changes in k and A are O(p³) and
O(p⁴) respectively. For d a unit vector in the
plane normal to m at the start of that circuit,
there is thus an instant with

    N = d + o(1),       P/R = 1+A·d + o(1).

Apply note 103 (6) at that instant. Its local
derivation only needs the stated estimates on the
inner variables and outer velocity. In particular
it applies with constants depending on the fixed
energy bound and with seven extra time units if
necessary. We obtain uniformly at the circuit nodes

    (E+1/2) P³/γ ≥
       max over d of (1+A·d)³ [1+(k·d)²]/4 − o(1).                 (1)

The maximum here tests every direction traversed,
including those on either side of closest approach.

## 3. Inclinations with a nonzero limiting cosine

In fixed τ time the limiting k rotates about the
fixed m at speed −c_* and A stays fixed. This is
note 100 (3) and the bound DA = O(p) for the
circuit difference divided by the τ step. If
0 < |c_*| < 1, some time in a full limiting rotation
puts the projection of k on the line of A. Take
d in the direction of A in (1). Its right side
then tends to 2(2−c_*²). For |c_*| = 1 the initial
circuit already suffices.

## 4. Perpendicular inclination

For c_* = 0 take limiting unit A and k in the outer
plane. Let φ in [0,π/2] measure the angle between
their lines. Choose the sign of k and the sense
of longitude so that k is at angle φ from A.
The limiting right side of (1) is

    max over θ of (1+cos θ)³ [1+cos²(θ−φ)]/4.                      (2)

Its unique minimum in φ is at π/2. There the
expression is (1+z)³(2−z²)/4 with z = cos θ.
The derivative has the sign of 6−2z−5z² in (−1,1).
The maximum is at the stated x, strictly between
√(1/2) and one. Thus θ_* = arccos x is in (0,π/4).
For φ < π/2 we have |θ_*−φ| < π/2−θ_* so evaluating
at θ_* already gives a strictly larger value. At
z = 1 the perpendicular case gives two, proving
the strict inequality L_p > 2.

To prove the spin restriction we need the longer
window. The outer rotation formula of note 100
holds for **every** polar azimuth. For detail,
at the limit set m vertical, A along the first
axis and k = (u,v,0). Let N = (X,Y,0) run around
the circle. In the notation of note 102 (7) put

    T = (15(uX+vY)²−3) N − 6(uX+vY) k.

Using S = 1+X, U₁ = (−Y,1+X,0), the mean of

    S² T × m + S U₁ × (N × T)

is (0,3−9(u²+v²)/2,0). For example the second
component before averaging is
−S² T₁ − S U₁,₁ (X T₂−Y T₁). Expand and use
the second moments 1/2 and fourth moments 3/8
and 1/8 with odd powers averaging to zero.
Thus the coefficient is −3/2 regardless of the
azimuth. As in note 100, with σ = ν√K/(2γ),

    DA = −σ p m × A + o(p),
    Dk = (1+O(p)) c k × m + O(p³),      c = c₀ + O(p²).

These hold uniformly to τ = C/p, using Dc = O(p³)
and the polar limit. The error constants may depend
on C. Also m = m₀+O(p) there.

If |c₀|/p tends to infinity, the relative direction
sweeps a full turn on the clock |c₀|τ. If c₀/p
tends to a finite b different from σ, it sweeps
a full turn on the clock p τ by taking C large
enough. Indeed after division by the respective
clock rate the difference equations converge on
each fixed interval to rotations, with relative
speeds of magnitude one or |b−σ|. In either case
(1) with the projections aligned gives L ≥ 4
along that subsequence. A subsequence argument
therefore proves the spin restriction since
|s₀| tends to one and |h₀| = √K/p.

## 5. Finite windows attaining the orientation bounds

For any rational c and s with c²+s² = 1 take
the family of note 103 section 7, but orient it
as follows. Use coordinate unit vectors i,j,k and
keep the positive lengths of q,u,Y,V from there.
Let their directions in order be

    j,        −c i+s k,        j,         −i.

The inner normal is s i + c k. The initial outer
normal is k and the initial apsidal direction is j.
All initial data are rational. The energy calculation
is unchanged, as are the initial zero-mean primitive
and eccentricity comparison after rotating the inner
frame. The initial coefficient in (1) on the left
tends to 2+h/2 with h the positive rational parameter
of that family.

On **each fixed τ interval** the proof of note 103
section 7 through the estimate b_f = O(p⁹) is
unchanged. It uses equal masses and compactness,
not coplanarity. In the radial formula (5) there,
the square bracket is at least −(1+(k_inner·N)²)/2,
where k_inner is the instantaneous inner normal.
Consequently if 2+h/2 strictly exceeds the maximum
of the limiting right side of (1) over that interval,
the actual gaps stay strictly above one throughout
for all sufficiently large n. For c ≠ 0 that maximum
is at most 2(2−c²). For c = 0 the limiting normal
remains perpendicular to A on each fixed τ interval,
so the maximum is L_p. Thus the two bounds are
approached from above by rational examples on those
finite windows. This does not show attainability
on infinite recurrent orbits. In particular the
polar examples have c₀ = 0, so the longer window
can impose a stronger restriction.
