# 67. A whole region of decisions up to the critical energy

Keep the three unequal masses and rotating start of
[note 65](65-b-euler-exit.md), with the 1/1000 hit distance.
We can drop the restrictions on directions and denominators
in [note 66](66-b-euler-space.md) on **one side of a critical
energy**. Let E and L be the energy and angular momentum
about the centre. Put I = 32549/168100.

In the explicit neighbourhood below, if

    E |L|² < −I³/2,

the sign of one position coordinate decides between a
strict hit and permanent escape without a hit. This includes
all spatial inputs there. Even at equality the same test
works for every genuinely spatial start. It also works
at equality for collinear positions off the rotating solution.
The rotating solution stays bounded.

In fact at equality the **only** additional possibility
is approach to the rotating solution with exponential
convergence, hence bounded motion forever. In the reduced
variables this exceptional motion lies on at most two orbit
arcs. It must be planar. It remains open whether a rational
start can occur on either arc. On the higher energy side
this proof gives no classification.

I read notes 65 and 66 and the initial error and step tests
in [b_branch_box](../b_branch_box.py). The rational test is
[b_euler_cone](../b_euler_cone.py) with
[b_critical_energy](../b_critical_energy.py).
[b_euler_energy](../b_euler_energy.chem.py) checks scalar
identities. The reduction, proof of exit, convergence, arithmetic
and joins to the two boxes of note 66 are by hand. The only
external result used below is Meyer's theorem in the last
section. I read the statement in Corollary 3.3.4 of
[these notes on quadratic forms](https://www-fourier.univ-grenoble-alpes.fr/~peters/Books/QuadraticForms/QuadForms.pdf#page=84).
It serves only to check that a family of rational examples
at equality exists. The exit proof does not use it.

## 1. Coordinates

First undo the length and velocity scaling as in note 65.
Use ξᵢ and wᵢ for the vectors x and w from that note. In
centre coordinates write positions and velocities as

    ξᵢ X + wᵢ W,              ξᵢ V + wᵢ U.

The two columns are orthogonal in the mass inner product
with squared norms I and J = 136477957/14072113925.
Write η = J/I, between .05 and .051. Compute

    A = X × V + η W × U = L/I,         s = |A|.

Here L denotes the spin after undoing the scale. Require
.999 ≤ s² ≤ 1.001. Divide positions by s² and multiply
velocities by s to put the spin magnitude at I. This leaves
E |L|² unchanged, so the energy bound including equality
becomes E ≤ −I/2. The threshold in the new units is
.484/s², strictly between .48 and .49.

Take the third axis parallel to the spin and the first
along the horizontal projection of the common position X.
Use this moving frame as long as that projection is nonzero.
In the normalized units write the common position and
**inertial** velocity, then the shape position and velocity,
as

    (r,0,Z),          (P,j,K),         r = 1+d,
    (x,y,z),          (v,t,k),         p = v+y,     q = t−x.

Now the spin equation and frame angular speed give

    j = (1−η(x t−y v))/r,           Ω = j/r.

The other two components of the spin equation hold throughout.
We will only need this one. Denote the maximum absolute
value of d,P,Z,K,x,y,z,p,q,k by R. Assume initially
R ≤ 10⁻³⁹. The position sign in the claim is that of x.

Here are the rational initial tests with the vectors **before**
dividing positions by s². Let H be the projection of X
perpendicular to A. Require, with τ = 10⁻⁴⁰,

    ||H|²/s⁴−1| ≤ τ,         |X−H|, |W| ≤ τ s²,
    s |V−A×X/s⁴| ≤ τ,        s |U| ≤ τ.

These imply R ≤ 2τ. The sign of x is the sign of H·W.
The sign of p is that of s⁴ H·U + (A×H)·W. A nonzero
vertical coordinate is detected by the dot products with A.
All these tests use only rational arithmetic and squared
norms. They give an explicit neighbourhood independent of
any direction or denominator.

If W and U vanish we have a Kepler solution as in note 65.
Otherwise we compare energy. For rational data and nonzero
spin, equality requires rational pair distances. Indeed in
a field obtained by adjoining their square roots of rational
squares of distances, any irrational inverse distance admits
an automorphism changing its sign. To see this, start with
the conjugation in that quadratic subfield. Adjoin each
remaining square root successively. If already in the field
its image is fixed by the previous choice. Otherwise either
sign extends the automorphism by the quadratic equation.
Every term of the positive potential sum either stays fixed
or changes sign, and at least one changes. The sum cannot
be rational. Thus at irrational distances refining rational
square root intervals eventually gives a strict comparison.

## 2. Energy controls every deviation by x alone

Work with R ≤ 10⁻¹². The energy expansion is

    2(E+I/2)/J =
        (d²+P²+Z²+K²)/η + p²+q²+k²
        −(1+2D)x² + (D−1)y² + D z² + error,
    |error| ≤ 10⁷ R³.                                             (1)

Here D = 60224/27675 as in note 65. To verify this,
the gravitational potential energy at the rotating solution
is −I and its first change is I d. Its quadratic term is

    I(−2d²+Z²)/2 + J(−2D x²+D y²+D z²)/2.

This follows from Bξ = ξ, Bw = D w and orthogonality
as in the force differentiation of note 65. The third
derivative of reciprocal distance has norm at most
24/.48⁴ from the three terms of coefficient 3 and one of
coefficient 15. The displacement in each pair difference
is at most 2.5√3 R. The sum of mass products is below one.
Thus the remainder costs at most
2·24·(2.5√3)³/(6 J·.48⁴) times R³ in (1).

In the kinetic energy, replace j² by
1−2d+3d²−2η(x t−y v). The error is below 10 R³
by the exact identity in b_euler_energy, since
|η(x t−y v)| ≤ 4η R². Now
v²+t²−2(x t−y v) = p²+q²−x²−y².
This proves (1), including the error after adding 10/η
to the preceding constant.

Consequently E ≤ −I/2 implies

    R ≤ 5 |x|/2.                                                  (2)

Indeed every positive square has coefficient at least one.
If R exceeds |x| then R² ≤ (1+2D)x² + 10⁻⁵ R².
In particular x has constant sign unless we are precisely
at the equilibrium, since uniqueness forbids reaching it
from a different state at finite time.

## 3. Only the growing and decaying modes can dominate

Put B₀ = (d,P,Z,K,z,k) and S = (x,y,p,q).
The equations in this frame have the form

    B₀′ = C B₀ + N₀,             S′ = A_D S + N₁,
    |N₀|, |N₁| ≤ 10⁵ R².                                          (3)

Here C is the direct sum of the three oscillator matrices
with frequencies 1,1,√D. A_D is as in note 65. To check
(3), the common horizontal radial acceleration is the
radial force plus j²/r. The force is −1+2d to first
order and j²/r = 1−3d + O(R²), with error below 20 R²
by the spin equation. We have d′ = P. The two vertical
accelerations are the vertical forces. For the shape,
write F,G for its two horizontal force components. Then

    x′ = p+(Ω−1)y,          y′ = q−(Ω−1)x,
    p′ = F+x+2q+(Ω−1)q,     q′ = G+y−2p−(Ω−1)p.

We have |Ω−1| ≤ 4R and F,G have linear parts 2D x,−D y.
The nonlinear force estimate 5000 R² of note 66 uses just
positions, so it applies here as well. This proves (3).

Let a,b be the first coordinates of the growing and decaying
projections of S. Their projectors have norm below 13 and
the corresponding unit-first-coordinate vectors are

    v₊ = (1,h,λ,λh),           v₋ = (1,−h,−λ,λh),
    h = −2λ/(λ²−1+D).

Use the λ,ω of note 65. Adding the two projectors gives

    a+b = [(3+D+λ²)x+2q]/(λ²+ω²).

Equations (1) and (2) imply |q| ≤ 2.5 |x| and λ² > 2.5.
In particular |a+b| ≥ .4 |x| and has the sign of x.
Thus for m = max(|a|,|b|),

    R ≤ 16 m,    |a′−λa|, |b′+λb| ≤ 10⁹ m².                     (4)

Until m = δ = 10⁻²⁴ these estimates hold by continuity,
since a first R = 10⁻¹² would contradict (4).
The distances stay above .49, all speeds stay bounded and
r remains positive. There can be no loss of the solution
or of the frame.

Whenever |b| dominates, it decreases at least as fast as
exp(−time). Whenever |a| dominates, it increases at least
as fast as exp(time). Indeed λ > 1.5 and 10⁹δ < .5.
At a tie away from zero the derivative of |a|−|b|
is strictly positive. Therefore there is at most one switch,
from decay to growth. If m never reaches δ it decays to
zero exponentially. Otherwise at its first arrival |a| = δ
and a has the sign of x. The integral of m² until this time
is at most δ² by integration on the two monotone pieces.
The duration need not be bounded in advance.

## 4. The exit and the exceptional arcs

At arrival the variables B₀ and S−a v₊ are each below
10⁻³⁶ in norm. Use variation of constants on the oscillatory
and nongrowing parts, whose propagator bounds are 2 and
100 by notes 65 and 66. Thus the error in either is at most

    100·10⁻³⁹ + 100·10⁵·256 δ² < 10⁻³⁶.

The common j differs from one by at most 3·10⁻³⁶ by its
formula. Reconstructing inertial coordinates as in note 65
puts them within 10⁻³² of the indicated spatial branch
centre. Hence note 66 applies with slack in the scaled
floor, even with the 1% tolerance. Positive x gives permanent
escape of body 2. Negative x gives a strict hit.

Suppose instead that m decays forever. Energy must equal
−I/2 by continuity. All vertical coordinates vanish.
Indeed for Y = (Z,K,z,k), the vertical force remainder
is at most 10000 R |Y|, by subtracting at zero height
and using the second derivative bound of note 66. The
linear vertical equations conserve Z²+K²+D z²+k².
The absolute derivative of this sum is bounded by 10⁵ R
times itself. Since R is integrable, a positive initial sum
could not tend to zero.

More precisely along this decaying motion, for every t ≥ 0,

    |S(t)−b(t)v₋|, |B₀(t)| ≤ 10¹⁰ |b(t)|².                      (5)

Integrate the growing and oscillatory equations backwards
from infinity. Their backward kernels, including projection,
are bounded by 100. The terminal terms vanish, and by
(4) the remaining norm is at most

    100·10⁵·256 |b(t)|² ∫₀^∞ exp(−2s) ds.

Thus x p < 0 and y is nonzero by the components of v₋.
Collinear positions would give y = 0 since the motion is
planar and the first axis follows X. Neither collinear
positions nor motion out of the plane can therefore give
this exceptional behaviour. The code declines the remaining
planar case with x p < 0 and noncollinear positions.

There is at most one decaying state with each given b(0)
in this chart. For two such solutions let M be the supremum
over nonnegative time of the norm of their difference.
In (3) the difference of the nonlinearities is bounded by

    10⁶ · 16δ exp(−t) M.

Indeed their derivatives at zero vanish. The position force
has second derivative bounded by 10000. The extra terms
are products from Ω = (1−η(x t−y v))/r² and j²/r,
where t in this formula is the velocity component.
For R ≤ .001 the spin numerator has norm below two and
first and second derivative norms below one. The powers
r⁻²,r⁻³ and their first two derivatives are bounded by
2,4,13 respectively. Even the product rule bound 1000
on each extra second derivative suffices. Apply the mean
value inequality along the segment between the two states.

Integrate the difference of the stable parts forward from
zero initial difference of b, and all other parts backwards
as in (5). Each kernel including projection is bounded by
100. This gives M ≤ 200·10⁶·16δ M, hence M = 0.
Two decaying states with b of the same sign must therefore
lie on the same reduced orbit. Follow the larger |b| until
it equals the smaller, using monotone decay. This proves
the two-arc bound. Conversely if the motion decays as
described then it stays bounded with all gaps above the
floor. No count of rational points on the arcs follows.

## 5. Strict and critical rational examples

In calculation units take a small signed nonzero rational
a and put X = (1,0,0), W = (a,0,0). All initial distances
are rational. Set

    V = (P,1−ηa t,−ηa k),          U = (v,t,k).

Spin is exactly I times the third axis for all choices.
For P = v = t = 0 and k = a the energy is strictly below
the critical value for sufficiently small |a|. Indeed in
(1) the quadratic terms sum to (1−2D)a², since q = −a
and K is quadratic. These are genuinely spatial, since
the two velocity vectors have independent transverse parts
and the positions give the first axis. The tests check
both signs at |a| = 10⁻⁵⁰ and several scales.

At **exact equality** there are also spatial rational starts
with either outcome arbitrarily close to the rotating one.
For the same positions let B be the positive potential sum
and put c = 1+ηa². Completing the kinetic square, equality
requires

    P² + η v² + ηc [(t−a/c)² + k²] = 2 B/I − 1 − 1/c.

The right hand side is strictly positive by the preceding
strict example. Homogenize with a fifth variable. This is
a rational nondegenerate indefinite quadratic form in five
variables. By Meyer's theorem as stated above it has a
nonzero rational zero. The fifth coordinate cannot vanish
since the first four squares are positive definite.
Divide by it to get a point. If k vanishes, a line of
rational direction through that point meeting the ellipsoid
transversely with nonzero fourth component gives a second
rational point with k nonzero, by the quadratic formula
with one root already known. Every solution of the displayed
equation approaches the rotating data as a tends to zero,
because its right hand side tends to zero. Thus the theorem
applies with either sign of a at exactly the same spin and
energy as the rotating start. Restore the scale of note 65
to use the 1/1000 floor.

[b_euler_twins](../b_euler_twins.py) exhibits both outcomes
by exact integer identities without invoking Meyer. Set
r = ±10⁻⁴⁶ and a = 2r/(1−ηr²). Then √c = (1+ηr²)/(1−ηr²).
With P = 0 the target after division by η is a sum of
three rational squares. Multiply by its squared denominator.
The first integer in the sum is 2⁴⁶ times 526 or 838 for
positive or negative r respectively. For the remainder
divide by 2⁹⁰ and use a modular square root of −1 and the
Euclidean algorithm to propose the other two integers
before restoring the factor 2⁴⁵. The script checks the sum
exactly. No claim of primality is needed. The tests recompute
the energy, angular momentum and spatial rank on the scaled
rows and check that the classifier applies.

~~~sh
uv run pytest tests/test_b_euler_twins.py
uv run pytest tests/test_b_critical_energy.py tests/test_b_euler_cone.py tests/test_b_euler_energy.py
uv run chemlean --evidence three_bodies/b_euler_energy.chem.py
~~~
