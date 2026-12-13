# 170. Rational launches with exact mixed cancellation

The two vector equalities in [note 169](169-b-mixed-tilt.md)
can hold together for arbitrarily small positive δ. This
works even for a fixed asymmetric mass triple such as 1,2,3.
Below we give a construction and an exact comparison for
general input. [Note 171](171-b-raised-floor.md) explains
why the constructed cancellation can still lead to a hit.

I read notes [86](86-b-planar-rate.md),
[167](167-b-signed-tilt.md), [168](168-b-tilt-angle.md)
and 169. No external sources are used. The quarter turn,
launch construction and asymptotics are by hand.
[Chemlean](../b_tilt_floor.chem.py) checks the squared
length identities. The [fixture](../../tests/tilt_launch.py)
implements the construction with rational arithmetic.

## 1. An oriented comparison for unequal sides

In the order 01,02,12 use the first two entries of
a weighted mean-zero triple as coordinates. Denote their
metric matrix from note 86 by H. For masses a,b,c and
M = a+b+c, P = ab+ac+bc, the coordinate basis triples are

    e₁ = (1,0,−a/c),    e₂ = (0,1,−a/b).

Let σ be the sign of angular momentum dotted with
(q₁−q₀) × (q₂−q₀). Noncollinearity and nonzero σ are
necessary for survival by note 82. The two coordinates
of the transported quarter turn Jv are

    σ √3 P/(2Ma) (−[e₂,v], [e₁,v]),

where brackets denote the metric. Indeed this is the
metric quarter turn by the determinant of H in note 86.
To see the sign, for positive σ and equal masses use
ξ = (1,ζ,ζ−1), ζ = (1+i√3)/2 and shape basis i conjugate(ξ).
The first two rows of L from note 167 are then
(0,−1), (√3/2,1/2), of positive determinant. Rotating the
shape basis does not change the sign. The determinant
cannot vanish as the masses vary through positive values,
since L is invertible by note 86 and the basis obtained
by projecting (0,1,1) varies continuously. Conjugating
the reference for negative σ reverses this sign.

[The triples](../b_tilt_triples.py) use the squared normal
projection via the cross product, without choosing a unit
normal. The angular momentum sign uses the equivalent
weighted sum over pairs. For each physical rate multiply
by 1/√(G M d) after subtracting its mean. [The test](../b_tilt_shift.py)
forms the residual R = F K + 3 B Y of note 169, multiplied
by 1.5+ρ to avoid division. Here K denotes the shifted rate.
The squared metric norm is compared strictly with

    (1.5+ρ)² 10⁴⁰ δ² max([g,g],[y,y]).

[The arithmetic](../b_tilt_radical.py) stores p+α r for
sums p,r of rational multiples of square roots of rationals.
Products reduce by α² = (2ρ−1)/4. For opposite signs compare
p² with α² r² and multiply the comparison sign by sign(p).
This also handles dependent square classes and exact ties.
The comparison gives a necessary condition by note 169,
including when all three input triples are nonzero.

## 2. A construction

Fix rational masses in the band of note 80. Fix two
rational heights h₁,h₂, not both zero. Let t be their
common small positive amplitude. Use physical vectors

    x = (1,1,0),   y₀ = (1,0,1),   n = x × y₀ = (1,−1,−1).

Write H₀ for the weighted centering of
(h₁²,h₂²,(h₂−h₁)²), and take

    C = 3(ρ²+12)/(2ρ²),      W = −B⁻¹ H₀/C,
    u = (W₁−W₂)/6,           v = (W₂−W₃)/6,

with pair entries numbered from one. These are rational
since B⁻¹ = 9(Id−B)/ρ². Put q₀ = 0 and

    q₁ = x + t² (u x + v y₀),
    q₂ = y₀ + t² ((u+v) x − u y₀).

The three deformation vectors on pairs have the same
squared length, so their t⁴ contributions cancel.
Consecutive differences of squared lengths are exactly
6u t² and 6v t². Thus g = t² W/d² at any floor d.

Choose G M d = 12 and velocities with normal parts
2 t hᵢ n/d² for i = 1,2. Take v₀ = 0. Then the centred
scaled squared normal differences are y = t² H₀/d²,
giving y = −C B g exactly. For the in-plane parts use
λ n × qᵢ plus corrections cᵢ in the plane of x,y₀.
Set the target physical rates to

    T = 6 (J/√3) X g,         X = 9 B/ρ² − Id,

using positive orientation. Solve

    q₁·c₁ = T₁,     q₂·c₂ = T₂,
    q₁·c₂ = q₂·c₁ = (T₁+T₂−T₃)/2.

The Gram matrix is invertible for small t. These rational
corrections are O(t²) for d near √2. For λ near one,
orientation stays positive. The three physical rates
are precisely T, so k = T/√12 = J X g. This completes
the two equalities. All three triples are nonzero.

For an explicit limit take ε = 1/N with N a large integer,
λ = 1+ε/2 and d the truncation of √2 at denominator N⁶,
divided by 1+ε. For 0 < t ≤ ε the squared gaps in scaled
units are 1+2ε+O(ε²). The squared common rotation speed
in mass norm is

    (d²/12) 3 λ² (2+O(t²)) = 1−ε+O(ε²).

The other contributions to total squared speed are O(t²).
Since the potential in these units is 1−ε+O(ε²), this
gives δ = ε+O(ε²). Thus these are negative-energy starts
above the floor in the required band for sufficiently
large N. The vanishing is exact for each such N.
