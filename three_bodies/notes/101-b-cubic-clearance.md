# 101. A cubic clearance bound in every orientation

[Note 100](100-b-polar-alignment.md) leaves open a
configuration where the apsides follow the inner normal.
The small tilt needed for this tracking produces a second
component of the forcing. It requires a positive clearance
even in that configuration. For unequal binary masses the
result bounds **every** return, with no inclination test,
in a range of binding energies. For an initially bound
outer orbit with sufficient margin it also excludes a
final escape provided the floor holds.

I read the derivations in notes [95](95-b-forced-pair.md),
[97](97-b-angular-growth.md), [98](98-b-parabolic-growth.md),
[99](99-b-polar-survival.md) and 100. No outside paper
is used. The mechanics, averaging, error estimates, limits
and joins to [the equilibrium identity](../b_polar_threshold.totum.py)
are by hand. The coefficients here are asymptotic.
[Note 102](102-b-cubic-diameter.md) gives a separate
effective test with conservative constants.

## 1. Statement

Use the units of note 95 and its notation. The distance
floor is one, E is the centre energy, B the outer specific
Kepler energy, A the outer eccentricity vector and b the
inner one. Fix positive mass ratios with δ ≠ 0. At the
tested point take pair 12 closest and set

    P = |h₀|²/K → ∞,     p = 1/√P,      w = 5δ/4,
    σ = ν√K/(2γ),        C_* = 11 |w| σ / 24.

Assume |A₀| → e with 0 < e < ∞ and E → −1/2.
Under the weak floor and recurrence in note 95,

    liminf (E + 1/2 − ρ B₀)/p³ ≥ C_* e.                          (1)

The same holds under the floor alone if e < 1.
For e = 1 it suffices to have B₀ ≤ −c₀ p³ for any
fixed c₀ > 0. This last case is useful at a first
crossing from stronger binding.

Consequently suppose for fixed η > 0

    E + 1/2 ≤ (C_*−η) p³.                                         (2)

Then on a safe recurrent orbit,

    sup R ≤ (ρ K/η + o(1)) P^(3/2).                               (3)

For (3) assume E → −1/2. The conclusion needs no initial
bound on |A₀|. If initially −ρ B₀ ≥ η p³, the same
diameter control holds under the floor alone. Here R
is distance from the pair centre. The diameter differs
by a bounded amount. As usual the statements apply
along sequences with the stated hypotheses, with no
effective size cutoff.

## 2. The tilt at small clearance

It suffices to prove (1) on subsequences where the
ratio on its left is bounded above. At time zero
R ≥ const P by the conic identity. The safety estimate
of note 89 gives ε_inner ≥ −1/2−O(p⁶) as in note 95.
Thus the ratio is bounded below by −O(p³). Also
E+1/2 = O(p²). We can use the controls in note 95
section 2. On a safe future the nearest pair stays
fixed, |h−h₀| is bounded, R ≥ const P and |A| remains
bounded. This argument used energy and the floor only.

Use the angle and the circuit differences of note 95,

    θ′ = |h|/R²,       τ = 3γ p³ θ/(4√K),        θ₀ = 0,
    Δ = 2π · 3γ p³/(4√K),       D = forward difference / Δ.

Up to τ = 2/p the estimate of note 100 section 2 gives
B = B₀ + O(p⁶), since J = ρ B − ⟨Ψ⟩ changes by O(p⁸)
and the inner mean of the tidal potential is O(p⁶).
For the compact domain needed at first, energy gives
a = 1+O(p²) and note 89 gives |b| = O(p²). The energy
estimate applies on every available prefix. If e < 1
or B₀ ≤ −c₀ p³ then B stays negative bounded away
from zero for each P on this prefix, so R is bounded
above there and the full angle is reached. Recurrence
also suffices. It follows uniformly that

    a−1 = 2(E+1/2−ρ B₀) + O(p⁶),     |b| ≤ a−1 + O(p⁶),
    |A| = e + o(1).                                               (4)

In particular |b| = O(p³).

Write k = s/|s|, m = h/|h|, c = k·m. On 0 ≤ τ ≤ 1/p,

    k × A = o(1),           c = σ p + o(p).                        (5)

Here are the details of the extension from note 100.
In sections 3 and 4 there only P b → 0, near circularity
and limiting |A| positive are needed. The forcing is
linear in A, so the same rotation argument gives
alignment, c = O(p) and Dc = O(p³). For the outer
rotation in section 5 take limiting A of length e.
In the angular integrand replace 1+X by 1+e X and
the velocity by √K(−Y₁,e+X,0). The second component
after removing ν p⁴/4 is

    (1+e X)² (9−15X²) X + 6(1+e X) Y₁² X.

Its mean is −3e/2. The other means vanish. Thus still

    DA = −σ p m × A + o(p),
    Dk = −c m × k + o(p),            Dm = O(p²).

If e > 1 the full angle itself is impossible by the
conic identity and the first circuit comparison with
a rotating unit vector. For e ≤ 1 the rotation rates
must match on the clock p τ as in note 100. The bound
on Dc then gives (5) uniformly.

## 3. Separating the small forcing from the fast oscillation

We need an error smaller than p³ in the eccentricity
rate per unit τ. The crude circuit error in note 95
can be of this very size. Correct b **before** taking
the circuit difference.

Use the physical derivative L = L₀+L₁+L₂ of note 98
section 2 and its zero-mean Kepler primitive I. Write
v = P/R in this paragraph. The vector G = Lb is
O(p⁶ v³) with smooth bounded factors. Set

    b̃ = b − I G + I(L₁ I G).

Since L₁ acts only on outer coordinates, L₁ I G has
inner mean zero. The same two differentiations as
in note 98 yield

    L b̃ = ⟨G⟩ + O(p¹² v³),       b̃−b = O(p⁶ v³).

Indeed L₂ I G and (L₁+L₂) I(L₁ I G) both satisfy
this error bound. The mean of the quadrupole is
linear in b for fixed a,l,N. Thus under (4) the
mean rate is O(p⁸ v³) including the octupole.
As ∫ v³ dt = O(p⁻³) on a circuit, b changes by
O(p⁵) within it. This sharper bound allows freezing b
in the quadrupole at a cost O(p⁵) after division by Δ.
Changes of k,a by O(p³) in those coefficients multiply
b. Their changes in the octupole coefficient multiply
p². Higher multipoles cost O(p⁴) or less in D b̃.

Use the instantaneous m and Q = |h|²/K at each node.
In the quadrupole rate one may replace (P/Q)^(3/2)
by one with error O(p⁴) since |b| = O(p³).
In the octupole keep (P/Q)^(5/2) until after averaging.
The circuit calculation of note 95 gives

    D b̃ = 2 k × b + c b × m − 5(b·m) k × m
          + w p² (P/Q)^(5/2) k × [F A + (5/2)(k·A)(k−cm)]
          + O(p⁴),                 F = (1−5c²)/4.                  (6)

The angular substitutions cost O(p⁴) in the bounded
coefficients, also for circuits with very large turns.

## 4. The compulsory component

Use the orthonormal frame i,g in the binary plane,

    r = √(1−c²),      i = (m−ck)/r,       g = k × i,
    f = (k−cm)/r,     a₁ = A·f,           b₁ = A·g,
    X = b̃·i/p³,      Y = b̃·g/p³.

Both X and Y are bounded. The basis rates are O(p).
By (5), a₁ tends uniformly to e or −e after choosing
the alignment sign on a subsequence. Denote that signed
limit by a_*. Project (6) along g. Since the forcing
bracket has component −c(11−15c²)a₁/4 along i,

    DY = −3X − 11 w σ a_*/4 + o(1).                               (7)

Sum up to the last node before τ = 1/p. The average
of DY tends to zero because Y is bounded. Thus the
mean X tends to −11 w σ a_*/12. Taking absolute values
and using (4) proves (1).

There is also a pointwise version. From (5) and the
rotation rates, Db₁ = o(p). Projection on i gives

    DX = −2Y − w (P/Q)^(5/2) F b₁/p + o(1).

Boundedness of X over each unit τ interval implies
b₁ = O(p), since b₁ moves by o(p) on that interval
and the coefficient of b₁/p stays away from zero.
Take a subsequence with b₁(0)/p → d_*. On every fixed
interval the two difference equations then limit to

    X′ = −2(Y−Y_*),          Y′ = −3(X−X_*),
    X_* = −11 w σ a_*/12,    Y_* = −w d_*/8.

Every limiting solution remains bounded on the entire
positive half line by (4). This follows by ordinary
Euler comparison on each fixed interval with the same
initial limit and uniform bound. Hence

    Y(0)−Y_* = √(3/2) (X(0)−X_*)

in the limit, since the opposite component grows
exponentially. At nodes with available time tending
to infinity in both directions inside the controlled
interval, both differences tend to zero, using d_*
at the new origin. The same argument works on all
fixed intervals on either side.

## 5. An all-time barrier

In (2) the energy and spin estimates preceding (4)
still give bounded s, h = h₀+O(1) and R ≥ const √P
throughout the safe future. The preliminary note 89
bound gives ε_inner ≥ −1/2−O(R⁻³) even without an
initial estimate for |A|. Consequently B ≤ O(p³) and
the conic relation gives a global upper bound on |A|.

Under recurrence, if −ρ B ever falls below (η−ε)p³
for fixed 0 < ε < η along a sequence of tests, apply
(1) at those instants. There |A| → 1 and replacing
p by the new value changes it by a relative O(p).
The left side is at most C_*−ε+o(1), impossible.
If instead the initial −ρ B₀ is at least η p³, use
the first crossing of (η−ε)p³. At that point the
negative binding is sufficient for the version of
(1) needing only the floor.

Thus −ρ B ≥ (η−o(1)) p³ at all future times in either
case. Since B ≥ −K/R this proves (3). The argument
bounds the escape margin conditional on safety. It does
not prove that every start in a bounded region stays
above the floor forever.
