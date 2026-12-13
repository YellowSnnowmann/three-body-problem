# 172. A mixed tilt estimate at the initial size

Take the band of [note 80](80-b-triangle-spin.md).
The scale d of the weak floor can differ substantially
from the size around which a nearly circular state moves.
We can use a second length unit even when survival does
not give a stronger floor by [note 171](171-b-raised-floor.md).

Let f be any number in [1,1+3δ]. Measure positions
in units of f d, time in units of √((f d)³/(G M)) and
use the mass norm of note 80. **All** quantities on the
right below are launch data in these new units,

    η² = (I−1)² + ⟨Q,Q′⟩² + (|Q′|²−1)² + A + h⁴.

Here I = |Q|², A is the variance of squared lengths and
h is the norm of the normal velocity. Let R(f) and s(f)
be the mixed residual and scale of notes 169 and 171,
in the same new units. Survival at the **original** floor
requires

    |R(f)| ≤ 10²² η s(f).                                       (1)

The distinction is useful when h is of order δ and
contributes only order δ² to η. The spin deficit used to
raise the floor in note 171 can be of order h², costing
order h in the clearance.

I read notes [79](79-b-high-binding.md),
[82](82-b-quarter-turn.md), [83](83-b-velocity-uniqueness.md),
[85](85-b-shape-variance.md), [167](167-b-signed-tilt.md),
[169](169-b-mixed-tilt.md), [170](170-b-rational-tilt.md)
and 171. No outside sources are used. The estimates and
the joins to [the classifier](../b_high_binding.py) and
[the scale comparison](../b_tilt_shift.py) are by hand.

## 1. Bounds in the new units

Use the fixed plane at launch and the reduced variables of
note 83. The new positions are the old ones divided by f,
and velocities are multiplied by √f. The time parameter
is changed throughout. Newton's equations and the reduced
equations are unchanged. Under survival, all squared gaps
differ from one by at most 60δ by note 79. The all-time
bounds of note 167 section 1 now give

    |r−1| ≤ 2 · 10⁴ δ,    |v/r−1| ≤ 2 · 10⁵ δ,
    |a| ≤ 10⁶ δ,          |Z|² ≤ 3000 δ.

In particular the reduced state stays inside the ball
of radius 10⁻¹⁴ in note 83. Indeed a,Z,r divide by f,
v,u,Z′ multiply by √f and c becomes √f c plus
(√f−1/f) Ja in terms of the old variables.

Use brackets with subscript λ for the supremum in time
with weight exp(−λt). Write z = Z′(0), h = |z|,
H = c−Ta, U = −2J−T and D for the quadratic force of
note 167. Since |Z″+Z| ≤ 200 δ |Z| by the pair operator,

    |Z| ≤ h exp(200 δ t).

Put L = |a(0)|+h², and abbreviate s(f) by s.
As in notes 85 and 169, |a(0)| ≤ 2√A ≤ 2|g| and
h² ≤ 38 |y|. The first bound uses the same launch
identity g = 2r Lₛ a + centred quadratic terms, with
r still within 2 · 10⁴ δ of one. Thus L ≤ 40 s and
L ≤ 3 η.

We record a pointwise version of the force bound of
note 167 (2). Put

    W = |r−1| + |v/r−1| + |a| + |Z|².

Then

    |f₁| ≤ W |a|,
    |f₂−D(Z)| ≤ 10⁵ W (|a|+|H|+|Z|²).                          (2)

Indeed along the same horizontal segment the derivative
error of the force is at most
100 (|r−1|+√10 |a|+10 |Z|²). At zero a the error is
bounded by 10⁴ |Z|⁴ + 24 |r−1| |Z|². The rotation
terms cost at most |v/r−1| (|H|+4.5 |a|). This proves
(2), with W ≤ 2 · 10⁶ δ.

## 2. Distinguishing common motion from vertical speed

Use weight λ = 1/8. For N = max([a]λ,[H]λ) use the
kernels of note 167 with forward integral cost at most
four and backward cost at most eight. Since [|Z|²]λ ≤ h²,

    [a]λ ≤ 2 |a(0)| + 4 ([H]λ + 10¹² δ N),
    [H]λ ≤ 8 (5 h² + 10¹² δ (2N+h²)).

Thus N ≤ 200 L. In particular |c(0)| ≤ 205 L.
At launch |r−1| ≤ 2η by I = r²+|a|², and |u| ≤ 2η
by ⟨Q,Q′⟩ = r u + ⟨a,c⟩. Also

    v² = |Q′|² − u² − |c+Ja|² − h²,

so |v−1| ≤ 3η, since v is close to one. Here η ≤ 10⁴ δ
by the original pair bounds of note 82, the rescaling
and the bound on h² in note 167.

For the three variables C = (r−1,u,v−1), the common
linear evolution has norm at most 20 by note 83.
Their nonlinear remainder is bounded by

    10⁻⁸ (|C|+|a|+|H|) + 10⁵ |Z|².

Indeed first set Z and Z′ to zero and use the derivative
estimate of note 83. The only change on restoring them
is the horizontal force, independent of Z′ and even
in Z, with second derivative bounded by 10⁴ there.
Thus integration forward gives

    [C]λ ≤ 200 η + 160 (10⁻⁸ ([C]λ+2N) + 10⁵ h²)
          ≤ 2 · 10⁷ η

where the last bound follows after absorption. In particular
[W]λ ≤ 2 · 10⁸ η. This step avoids charging the initial
vertical speed as a linear common velocity error.

## 3. The backward integral with the new error

Each squared gap differs from one by at most 20 W by
expanding |r Δξ+Δa|²+(ΔZ)². Hence

    |Z″+Z| ≤ 100 W |Z|.

With weight 3/16 the sine integral costs at most 16/3,
and [Z] at weight 1/16 is at most h. Therefore

    [Z−z sin t] at weight 3/16 ≤ 2 · 10¹¹ η h.

With weight 1/4 the bilinear bound 4.8 for D then gives
an error at most 2 · 10¹² η h² for D(Z)−D(z) sin² t.
Using (2) and the two weight-1/8 bounds gives

    [f₂−D(z) sin² t] at weight 1/4
        ≤ 2 · 10¹² η h² + 10⁵ (2 · 10⁸ η)(2N+h²)
        ≤ 5 · 10¹⁷ η s.

Integrate H backwards with cost at most eight. With
F = U³+4U we obtain

    |c(0)−T a(0)+2 F⁻¹ D(z)| ≤ 4 · 10¹⁸ η s.

In the two launch identities of note 85 section 3, replacing
g by 2 Lₛ a and k by Lₛ c costs at most 10⁸ η s in total.
Indeed the common errors are at most 10η at launch,
|a| ≤ 2s, |c| ≤ 205 L and the centred pair product
costs at most 10 times the product of mass norms in the
gap metric. Transport and multiply by F as in note 169.
Using ‖F‖ < 100 and ‖T‖ ≤ 2.25 proves (1).

## 4. A family of strict hits

In the code let I₀ refer to the original units and choose
f = (1+I₀)/2. Note 79 gives 1 ≤ I₀ ≤ 1+5δ under survival.
The comparison uses η² directly, which is rational.
This test needs no assumption that distances stay above f d.

For rational starts with exact mixed cancellation at the
original floor and positive s(1), note 171 (3) and (4) give

    (f−1) s(1)/100 ≤ f² |R(f)| ≤ 10²² f³ η s(1).

In particular **f−1 ≤ 2 · 10²⁴ η** is necessary. For
the family in note 170 with 0 < t ≤ ε, f = 1+ε+O(ε²).
In these new units the squared speed and inertia differ
from one by O(ε²). The mean rate is zero, √A = O(t²)
and h² = O(t²). Hence η = O(ε²). For every fixed choice
of masses and heights there, all sufficiently small ε
give strict hits, uniformly for 0 < t ≤ ε.

[Exact tests](../../tests/test_b_tilt_launch.py) include
masses 1,2,3 with ε = 10⁻⁴³ and heights 1,0. Both t = ε²
and t = ε give hits. At t = 10⁻²³ these first-order tests
remain inconclusive. [Note 173](173-b-gram-graph.md)
proves a strict hit for that example. This last choice lies outside the
family just proved. Neither the general high-binding
decision nor the general Leaf B problem follows.
