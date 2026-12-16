# 99. What a long surviving polar orbit must look like

The growth calculation in [note 97](97-b-angular-growth.md)
started on a circle. Here the initial eccentricity is free.
A long segment that stays above the floor near perpendicular
inclination must approach a particular small eccentricity
vector in its interior. We give that vector to leading order.
The result applies at arbitrarily late times on a recurrent
orbit. It also gives a forward exclusion on just one side
of the growing motion.

I read notes [89](89-b-binary-clock.md),
[95](95-b-forced-pair.md), 97 and [98](98-b-parabolic-growth.md).
No outside source is used. The orbit estimates, difference
argument and joins to [the scalar identities](../b_angular_growth.totum.py)
are by hand. No claim of infinite safety follows from
meeting a necessary condition.

## 1. Local test at any time

Take the units of note 97 with a = 1 at the instant being
tested, called zero. The dimensionless floor d is in (0,1).
Fix the mass ratios and d, or work in a compact range of
positive ratios and floors inside this interval. Fix M
and a positive slack η. Use the initial outer normal n and

    P = |h₀|²/K → ∞,       p = 1/√P,       |A₀| ≤ M,
    l = s/√a,         k = l/|l|,       t = l·n,
    τ = 3γ θ/(4√K P^(3/2)),        θ′ = |h|/R².

Require the inclination band

    |t₀| ≤ √(3/5) d(2−d) − η.                                     (1)

Here t₀ includes the inner angular momentum magnitude.
For a full safe future assume recurrence in the sense of
note 95. Then θ grows without bound, as justified below.
Alternatively all conclusions about a window only need
safety and enough angle on that window.

There is a constant C such that the following conclusions
hold for all sufficiently large P. Use a window of length
C log P in τ on each indicated side of zero. All three
gaps must stay at least d there.

* With a **forward** window only, if

      (b₀·n) ((l₀ × b₀)·n) ≥ 0,                                    (2)

  then |b₀| = O(P⁻¹) for the unequal pair and O(P⁻³) for
  the equal pair. In particular an eccentricity bounded
  away from zero on this side excludes a safe recurrent
  future. If |A₀| ≤ 1−η it forces a strict breach even
  without assuming recurrence.
* With **both** windows, the same bounds hold without (2).
  Moreover the following more precise formulas are
  necessary at the tested instant.

For equal masses form D₂ as in note 97 section 1 on the
unit circle with normal k₀ and initial radial unit vector
q₀/|q₀|. Then

    b₀ = γ P⁻³ (1+A₀·N₀)³ D₂ + O(P^(−9/2)).                        (3)

For unequal masses let c = k₀·n, r = √(1−c²) and put

    f = (k₀−cn)/r,       g = k₀ × n/r,       i = (n−ck₀)/r,
    a₁ = A₀·f,          b₁ = A₀·g,          w = 5δ/4,
    F = (1−5c²)/4,       H = (11−15c²)/4,
    U = −w r c (2H+F)/(6−9c²),          V = (c U + w r F)/2.

Then

    P b₀ = (U a₁ i − V b₁ g)/r + O(p).                            (4)

The errors in these tests are uniform even when |A₀|
approaches one. The angular window may take a very
long physical time. The results are asymptotic and
give no numerical cutoff.

## 2. From safety to a compact set of ellipses

In a window of the stated length a safe trajectory has
a = 1+O(p²), A = A₀+O(p log P), R ≥ const P and
|h−h₀| = O(1). Use the same first exit as note 98
section 2, in either direction, with |A| ≤ M+1.
Here r_inner ≥ d suffices initially for the crude estimates
without an eccentricity bound. In detail, for 1/2 ≤ a ≤ 2
we have r_inner ≤ 4 and s bounded. Thus |h−h₀| = O(1)
by angular momentum. The conic identities give the R
bound and |V| = O(p). Hence the force and A estimates
apply and energy gives the improved a bound. Over a
full safe future, if the requested angle is never reached,
these estimates persist. Then R tends to infinity by
bounded velocities and positive |h|, precluding recurrence.
If |A₀| ≤ 1−η the upper bound R ≤ const P during the
window also precludes such a stop.

Except within bounded physical time of the last endpoint
we have by note 89

    a(1−|b|) ≥ d − O(P⁻³).

Discard at most the last circuit to ensure this much
time. Indeed the angular speed is O(p³). Thus

    L² = |l|² = 1−|b|² ≥ d(2−d) − O(p²).

In particular no nearly radial ellipse needs to be
averaged. Use circuit nodes anchored at the tested
instant. The estimates for differences in notes 97
and 98 hold on the resulting compact domain. The O(p²)
change of a from its value at zero suffices for all of
them. In particular Dt = O(p) gives t = t₀+O(p log P).
By (1), throughout the window

    3L − 5t²/L³ ≥ const > 0,        L²−t² ≥ const > 0.               (5)

Here D still denotes the forward difference divided
by Δ, the τ step of one circuit.

## 3. Two scalar components

Use ξ = b for unequal masses and the corrected vector
of note 97 (5) for equal masses. Write

    x = ξ·n,       y = (l × ξ)·n,       v = y/L,
    ε = P⁻¹ for unequal masses,     ε = P⁻³ for equal masses.

For equal masses l·ξ = O(p⁶ |ξ| + p⁹) by note 97.
Together with (5) this gives

    |ξ| ≤ const (|x|+|v|+p⁹).                                      (6)

Indeed n and n × l projected to the plane normal to l
are orthogonal with lengths bounded below. For unequal
masses the p⁹ term can be omitted.

In the quadrupole equations with ξ perpendicular to l
and u = |ξ|² = 1−L², the Gram identity gives
y² = (1−u)(u−x²)−t²u. Since L′ = −5xy/L in those
equations, the scalar rates in note 97 simplify to

    x′ = 2 L v,          v′ = (3 L − 5 t²/L³) x.                     (7)

In particular both coefficients have a positive lower
bound even at large eccentricity in the band (1).
For the actual circuit differences the errors to add
to the two right sides are

    O(p(|x|+|v|) + ε)              for unequal masses,
    O(p(|x|+|v|) + p⁹)             for equal masses.                 (8)

For clarity, the estimate on Dl from note 97 gives
DL = −5xy/L + O(p), and that error is multiplied by y
on differentiating y/L. In the equal mass case use
|ξ−b| = O(p⁶). Errors of order p⁶ in u or the Gram
identity are multiplied by x in (7). In Dy the errors
from l·ξ are O(p⁶|ξ|+p⁹). Products of increments in
the difference rule for y/L cost O(Δ(|ξ|+ε)). Thus
(6) gives (8), with Δ of order p³.

## 4. A bound independent of endpoint phases

Consider any such difference equations with positive
bounded coefficients a,b bounded away from zero in
Dx = a v and Dv = b x, and errors bounded by
C₂(p(|x|+|v|)+δ₁). Put

    X = x+v,      Y = x−v,       Z = max(|X|,|Y|).

Then the diagonal coefficients in DX,DY are respectively
(a+b)/2 and −(a+b)/2. The off-diagonal coefficients
have absolute value |a−b|/2, smaller by min(a,b).

There are fixed constants K₁,κ > 0 such that above
Z = K₁ δ₁ a dominant X implies

    Z_next ≥ (1+κΔ) Z,

and a dominant Y implies the analogous inequality for
Z_previous. For X use the triangle inequality on the
forward step and take p small, K₁ large. For Y first
express the previous step backwards. Replacing previous
X,Y by current X,Y on its right side costs O(Δ(Z+δ₁))
in the rates since coefficients are bounded and
Z_previous ≤ (Z+O(Δδ₁))/(1−O(Δ)). Keep the previous
coefficients. The same strict margin then works.

The growth direction cannot switch on the next step.
That would require growth on going back to the smaller
value. Hence a value above threshold grows geometrically
all the way to an endpoint. At nodes at least T away
from both ends in τ we obtain

    Z ≤ K₁ δ₁ + const (sup Z) exp(−κ T/2).                          (9)

Only the forward endpoint is needed if |X| ≥ |Y|
initially. Ties are allowed.

Apply (9) with T a sufficiently large multiple of log P.
This gives |ξ| = O(P⁻¹) or O(p⁹) respectively in the
middle of a two-sided window, by (6). For a forward
window (2) implies the required dominance for ξ = b.
For the corrected vector there is an O(p⁶) perturbation
to both components.
For that case widen the forward cone slightly to
|Y| ≤ (1+ζ)|X| with fixed small ζ > 0. Provided
|X| ≥ K₁ δ₁, the strict diagonal margin still gives
growth of |X| by a factor 1+κΔ, after decreasing κ
and increasing K₁. The cone persists. Indeed the upper
bound for |Y_next| is

    (1−Δ(a+b)/2)(1+ζ)|X| + Δ |a−b| |X|/2
                      + const Δ(p|X|+δ₁),

which is at most (1+ζ)|X|. By (6) and the O(p⁶)
perturbation, (2) implies membership of this wider cone
whenever |b₀| exceeds a sufficiently large multiple
of p⁶. The forward growth over a sufficiently long
logarithmic window would contradict boundedness.
This proves the forward tests.

For equal masses in the two-sided case, ξ₀ = O(p⁹).
The leading correction is the Kepler primitive of
the quadrupole force in the eccentricity rate. The
initial ellipse differs by O(p⁶) from the unit circle
with the indicated normal and radial direction.
The octupole vanishes and the next force term is
O(p¹⁰). Thus note 97 section 3 gives (3).

## 5. Location of the unequal mass vector

On the middle half of the two-sided window we now
have |b| = O(p²) at the nodes by (9). In this section
take c,r,f,g,i,a₁,b₁,F,H,U,V as in section 1 but
evaluated at each node with current k,A and fixed n.
Use L = 1+O(p⁴) and t = c+O(p⁴). The rotation and
projection formulas in note 95, with fixed axis n,
give

    Dc = O(p),     Da₁ = c b₁ + O(p),     Db₁ = −c a₁ + O(p).

Indeed Dk = c k × n + O(p), DA = O(p) and A·n = O(p)
because the instantaneous outer normal differs from
n by O(p). The stronger bound on Dc in note 95 used
the total spin axis and is unnecessary here.

Keeping the forcing in note 97 (4) yields

    D(P x) = 2 P v − w r F b₁ + O(p),
    D(P v) = (3−5c²) P x + w r c H a₁ + O(p).

The pair U a₁, V b₁ satisfies these same two formulas
in place of P x, P v, up to O(p). For frozen c this
is the identity

    c U = 2 V − w r F,        −c V = (3−5c²) U + w r c H.

Changes of the coefficients cost O(p) in the rates,
since the denominators are bounded away from zero.
Subtract and apply (9) again on this middle window
with δ₁ = p. For sufficiently large C the two
differences at zero are O(p). Since x = r b·i and
v = −r b·g, this proves (4).

## 6. Scope for Leaf B

The windows can be centred on any late passage on a safe
recurrent trajectory. In particular at high outer spin
one cannot prescribe an eccentric interior binary freely,
even if the outer energy is as close to zero as desired.
The two components are constrained simultaneously. In
contrast a test of the future alone allows a decaying
component inherited from the start.

For example take a sequence of safe recurrent motions
on which the two windows are available at the test point,
the mass ratios are fixed and unequal, and the inclination
becomes perpendicular. If the initial outer eccentricity
has a nonzero limiting projection on g, (4) forces

    P b₀·g = −w b₁/8 + o(1).

Thus even an exactly circular interior state is excluded
there for large P. This does not exclude a motion following
the required small vector or a later change of inclination
out of the band.
