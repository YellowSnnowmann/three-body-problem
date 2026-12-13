# 139. Varying both the phase and the velocity perturbation

Use the unequal masses and rational launches of
[note 113](113-b-euler-phase.md) and the same floor 1/1000.
The inputs are eccentricity e, phase parameter t, velocity
perturbation parameter h and slope s. Let F(e,t,h) be the
separating slope of that note. Here are three proposed
conclusions.

1. For every rational 0 < e ≤ 10⁻⁶⁰ one can fix **the
   positions, energy, spin and slope**, and get a strict
   hit at h = 1/1000 and permanent safe escape at h = 1/100.
   At least one real intermediate h gives safe bounded
   motion. For sufficiently small e in this family there
   is exactly one such h between those endpoints.
2. For each e and s, even with **both t and h free**, only
   a bounded number of pairs can remain undecided under
   the arithmetic conditions below. This is a bound over
   the whole table, independent of the heights.
3. For small enough phase height, outside a fixed finite
   set of phases, the finite test decides **every h and s**
   allowed by the height bounds. There is no prescribed
   perturbation law. More generally, one can use low
   coefficient equations on e,t with a fixed polynomial
   exception.

I read [notes 68](68-b-stay-graph.md), 113,
[114](114-b-phase-reversal.md),
[115](115-b-bounded-phase-count.md),
[137](137-b-moving-amplitude.md) and
[138](138-b-euler-refinement.md). For the arithmetic
argument of note 137 I read the statement and remark
of Schmidt's Subspace Theorem in [Evertse's notes,
Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I did not check its proof. The dynamical comparisons,
derivatives of the graph, elimination and application
of the arithmetic bound are by hand.
[Exact tests](../../tests/test_b_euler_phase_jet.py)
check the three quartic constants and two sample
eccentricities. They do not prove the uniformity in e.

## 1. Two amplitudes at one position

Use t = 2/3, so c = cos θ = 5/13 and v = sin θ = 12/13.
Use the rational s from `critical_slope(e)` in
[b_euler_phase_jet](../b_euler_phase_jet.py). Thus

    s₀ = −2λ/(λ²+D−1),           0 ≤ s₀−s ≤ e².

The claim on the common data follows immediately from
note 113 section 1. In particular it is the direction
(s,1) of the shape velocity that is held fixed. The
common radial velocity also changes to preserve energy.

Write P = e v, a = η h²(1+s²) and W for the quadratic
form of note 114 on the nongrowing coordinates. Let
B(y,z) = W(y+z)−W(y)−W(z). For the first two coordinate
vectors e₁,e₂ and z₀ = (0,0,0,0,2s₀,2) put

    C = B(−e₁,z₀),     D₁ = B(e₂,z₀),      J = W(z₀).

The exact comparisons give

    .258 < C < .259,     −.116 < D₁ < −.115,     .927 < J < .928.

Write z(s) for the nongrowing projection of (0,0,0,0,2s,2).
Thus z(s₀) = z₀. The projected launch vector is

    e y + P h z(s)/(1+a),
    y = −c e₁/(1+ec) + v (1−a) e₂/(1+a).

The common block alone gives W = 0. Consequently the
signed graph difference A₀ satisfies

    (1+a) A₀/(e P h)
       = c C + v [ (1−a) D₁ + h J ]/(1+a) + error,               (1)
    |error| < 10⁻⁶.

Indeed by note 114 equation (2), the graph remainder
after this scaling is at most (1+a) 10⁴⁰ e. The linear
term costs at most 2e by note 113 section 5. For the
quadratic term use |z(s)−z₀| ≤ 28e², |z(s)| ≤ 3,
|y| ≤ 2 and |c/(1+ec)−c| ≤ 2e. The bound
|B(y,z)| ≤ 200 |y| |z| from note 114 suffices. In (1)
we retain the h term even at a fixed small e.

Here a < .000011 at both amplitudes by η < .051 and
|s| ≤ 1. For h = 1/1000, multiplying the main expression
by 13 gives at most

    5·.259 + 12 [−.115(1−.000011) + .001·.928]/1.000011 < −.07.

For h = 1/100 the numerator in the bracket is negative
and the corresponding lower bound is

    5·.258 + 12 [−.116 + .01·.927] > .009.

This proves the two signs and the existence of an
intermediate zero by continuity. The zero gives STAY
by note 68.

## 2. How the separating slope moves

On 1/2 ≤ t ≤ 1 and 0 ≤ h ≤ .01 the following first
order expansion holds, including the first derivatives
in t,h, as e decreases to zero:

    F(e,t,h) = s₀ − e [ c C + v L(h) ] / b + o(e),
    L(h) = [(1−a₀) D₁ + h J]/(1+a₀),     a₀ = η h² (1+s₀²),
    b = (λ²+D−1)/(λ(λ²+ω²)) > 0.                                (2)

Here h = 0 uses continuous extension of the separating
slope after dividing out the perturbation. At h = 0
itself the physical launch is the Euler motion.

We justify differentiating because an error estimate on
values alone would not suffice. Near the common plane
write the graph difference as lY−G(ΠY) as in note 114.
The projected common vector e y has G(e y) = 0 for all
the small common data used here. With zero shape it
describes a nearby Kepler orbit with unit common spin.
Indeed its radial energy above the circular minimum is
(Pᵣ²+(1/r−1)²)/2 where Pᵣ is the actual radial speed,
so both radial errors stay O(e) and the orbit stays
inside the cutoff. The graph characterization applies.

Subtract this zero before dividing by P h. The nonlinear
part of (1+a) A₀/(P h) is exactly

    −∫₀¹ DG(e y + τ P h z(s)/(1+a)) z(s) dτ.

By note 68, G is C² and DG(0) = 0. Its quadratic term
on the relevant planar kernel is −W by note 114's
second variation integral. Equivalently, differentiate
note 68 equation (2) twice at zero. The linear response
is the nongrowing linear orbit and the forcing is the
second derivative of the nonlinear field on that orbit,
giving the integral of note 114. Thus DG may be replaced
in this integral by −DW with error o(e) in value and
in its t,h,s derivatives. For derivatives use continuity
of the Hessian and the O(e) derivatives of the argument.
All bounds are uniform on the compact box of parameters
near s₀. The linear part of the divided expression is
exactly b(s−s₀). Its derivative stays positive after
adding the O(e) terms. Solving for the root and using
implicit differentiation proves (2).

Throughout the interval L < 0, and

    L′ = [J(1−a₀) − 4η h (1+s₀²) D₁]/(1+a₀)² > .9.

Thus F decreases strictly with h for sufficiently small e.
It increases strictly with t since c′ C + v′ L =
2(−v C + c L)/(1+t²) < −.2. Both derivative magnitudes
are bounded below by a fixed positive multiple of e.
This proves uniqueness for the example in section 1.
On either a fixed-t or a fixed-h slice at fixed e,s, a
sufficiently narrow slope window therefore admits at
most one rational parameter of a given height bound,
using the reciprocal square spacing. This argument on
slices alone would allow a long list as both parameters
vary.

## 3. Free amplitudes with a uniform bound per slope

Fix 1/2 < γ ≤ 1 and an integer B ≥ 1. Let H be the
height of e. Use the whole table

    0 < e ≤ H^(−γ),    1/2 ≤ t ≤ 1,    0 < h ≤ .01,    |s| ≤ 2,
    heights of t,h,s ≤ Hᴮ.

Height bounds the absolute numerator and positive denominator
in lowest terms. Take H sufficiently large. For the test
of note 138 take bits equal to the **square of the bit
length of H**. This is polynomial time per launch. Let a
candidate be a launch returning None.

There is a constant N, independent of e and s, such that
for each e and s at most N pairs (t,h) are candidates.
In fact there are **two fixed nonzero integer polynomials**

    R(T,Z,t),         U(T,Z,h)

such that on every candidate R(e,s,t) = U(e,s,h) = 0,
with neither polynomial becoming identically zero in its
last variable. Thus at each e the total candidate count
over all three varying parameters is

    O(1 + e H^(2B)).

For the count, by note 113 section 5 all candidates
satisfy |s−s₀| = O(e) and distinct slopes are separated
by at least H^(−2B). The estimate of note 115 gave a
bounded count for each h separately. Here h need not
be fixed across the table.

To prove the equations use section 2 of note 137. The
output guarantee of note 138 gives |s−F| smaller than
every fixed power of e eventually, since e ≥ 1/H. We
have the expansion (2) of note 137 through each fixed
order uniformly for the table. To check uniformity
when h does not tend to zero, the series denominators
from note 115 section 1 are powers of 1+a₀ and the slope
of the divided linear expression is b/(1+a₀), bounded
away from zero. The argument bounding the graph orbit
there uses the initial size ≤ 2e and h ≥ H^(−B). It
applies for the whole interval of note 113 section 5.
Alternatively the Taylor residual of the divided
equation is uniform by its rational denominators, and
the exact difference slope bound 1/4 in that section
converts it to a slope error. The factor Hᴮ for division
by h is absorbed by taking a higher fixed order.

Construct the two coprime polynomials in T,t,h,Z of
note 137 section 2, with γ C > 1+3B in that construction.
The independence assumption there was used only **after**
elimination. Both equations vanish on candidates by the
same height comparison. Eliminate h to get R and eliminate
t to get U. When an equation is already independent of
the eliminated variable, use it as it stands. Otherwise
take the resultant. Coprimality gives nonzero polynomials
and a common finite root forces vanishing, also where
leading coefficients drop. The construction is by finite
linear algebra and polynomial operations over number
fields, using the transcendence result of note 115.

For any fixed nonzero polynomial Q(T,Z) over ℚ, only
bounded H can give Q(e,s) = 0 at a candidate. Otherwise
pass to a sequence with H tending to infinity. We have
s−s₀ = O(e) and s algebraic over ℚ(e) in the sequence
field of note 137 section 1, since e takes infinitely
many values. This contradicts section 4 of that note
with k = ℚ. This argument uses precisely the condition
γ > 1/2 and the four conjugates of s₀. Apply it to
one nonzero coefficient in each of R,U viewed in the
last variable. For all sufficiently large H neither
specialization vanishes identically. The product of
their last-variable degrees bounds the number of pairs,
which proves the assertion. The constants controlling
the last exceptional H are ineffective.

## 4. When the phase has a short description

Fix also a positive integer L. There are η₁ > 0 and
a nonzero polynomial D(T,t) with integer coefficients
such that, for sufficiently large H in section 3, there
is **no candidate** if both of the following hold.

* Some nonzero integer polynomial of degree ≤ L with
  maximum absolute coefficient ≤ H^η₁ vanishes at (e,t).
* D(e,t) ≠ 0.

Take D to be any one nonzero coefficient of R(T,Z,t)
as a polynomial in Z. In particular when the height of
t is ≤ H^η₁, decreasing η₁ if necessary, there is only
a fixed finite list of possible exceptional phases.
Take L = 1 for this consequence. The list is obtained
from D by removing common powers of T and taking the
rational roots in the interval at T = 0.

Indeed if the two conditions admitted candidates for
arbitrarily large H for every positive η₁, choose a
sequence with η₁ tending to zero. Use the sequence field
of note 137 with the small coefficient tuples of the
phase equations. Over the resulting field k, e is
transcendental and t algebraic over k(e). Since D(e,t)
is nonzero, R gives s algebraic over k(e,t), and thus
over k(e). This is impossible by note 137 section 4.

For the finite list, if a sequence with phase height
H^o(1) and D(e,t) = 0 avoided the list, the leading
coefficient at T = 0 after division by the common
power would be a nonzero rational of magnitude at
least H^(−o(1)) at each of those phases. All remaining
terms total O(e), a contradiction. Taking the exponent
small enough therefore suffices. The assertions do
not require detecting that an input has passed the
ineffective threshold. The test at the specified bits
still computes a valid bound or fate at smaller H
within its explicit domain.

In particular, for e = 1/N and a fixed rational phase
outside the finite list, eventually **all** allowed
perturbations and slopes give strict hits or permanent
safe escape. The varying phase condition complements
the varying amplitude law of note 137. It does not
rule out every rational point in the free table or
give a global test for Leaf B.

## 5. A concrete table across the STAY boundary

Take positive integers N tending to infinity, write n for
the bit length of N, and put

    e = 1/N,      t = 2/3 + 1/n²,      s = critical_slope(e).

Fix any B ≥ 3. For all sufficiently large N the following
hold simultaneously.

* There is exactly one real h* in [1/1000,1/100] giving
  STAY. Smaller h in this interval give strict hits and
  larger ones permanent safe escapes.
* Every rational h in this interval with height ≤ Nᴮ
  gives a definite hit or escape answer from
  `refine(e,t,h,s,n**2)`. Thus if h* is rational along
  an infinite subsequence, its height grows faster than
  every fixed power of N there.
* In fact there is a constant K depending on B such that
  every one of these rational h satisfies |h−h*| > N^(−K).

Indeed t tends to 2/3 and (s−s₀)/e tends to zero. In fact
the two endpoint signs already hold for N ≥ 10⁶⁰. Then
n ≥ 200, so the change in t from section 1 is at most
1/40000. At fixed s,h the derivative of the main term
of (1) in t has magnitude below one by |c′|,|v′| ≤ 2
and the three quartic bounds. The error estimate of
(1) is uniform in this interval by the same calculation,
so the strict margins persist. The derivative signs prove uniqueness and
the side assignments. In particular h* tends to the
unique root in the interval of 5 C + 12 L(h) = 0.
By bisection in note 114 the height of s is at most
2N², and t has height O(n²). Each fixed phase occurs
only finitely often, so eventually no member of the
finite list occurs. Section 4 proves the second assertion.

For the third assertion suppose the claimed K did not
exist. Choose N tending to infinity and rational h of
the allowed height with |h−h*| ≤ N^(−j) at index j.
By the upper derivative bound in (2), |s−F| is then
smaller than every fixed power of e eventually. This
is the only property of the candidate test used in
the construction and specialization of R,U in section 3.
In particular R(e,s,t) = 0. Since t has subpower height,
D(e,t) ≠ 0 eventually by the finite-list argument, and
the field argument of section 4 with t itself as the
slowly varying coefficient gives the same contradiction.

The sequence avoids having to compute the list of phases.
It gives no height bound for a rational STAY parameter
at a specified N and does not decide equality for such
an input outside the stated promise.
