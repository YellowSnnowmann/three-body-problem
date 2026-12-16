# 18. The direction matters at escape speed

The outward comparison in [note 15](15-b-excursion.md) leaves an interval
of order S^−3 in specific energy around zero. We can locate the critical
energy within that interval, to error of order S^−4 for fixed masses and
bounded inner semimajor axis. The main term depends on the **whole**
inner ellipse. This gives examples at exactly the point-mass escape speed
where the next turn is decided just by changing the outgoing direction.

This is a hand proof. [b_kepler_mean](../b_kepler_mean.totum.py) checks
the polynomial primitive and [b_mean_error](../b_mean_error.totum.py)
checks the error constants. The Jacobi equations, vector identities,
norm estimates, integration by parts, and joins to the interval code are
by reading. I read the relevant parts of notes 15, [16](16-b-radial-graph.md)
and [17](17-b-diameter.md), [j_trip](../j_trip.totum.py) and
[b_shot_bounds](../b_shot_bounds.totum.py). No external paper is used.

## 1. The bound

Use physical units and Jacobi variables. Pair i,j has relative state q,u.
Write Y,V for the state of k relative to the pair centre, r = |q|,
R = |Y|, e = Y/R. Put

    κ = G(m_i+m_j),      μ = G m_k,      K = κ+μ,      ν = m_i m_j/(m_i+m_j)².

Let S be the initial R and assume the exterior size and safety tests of
note 15. We work up to a turn or the first fast threshold R'² = 4K/R,
starting with 0 < R' ≤ 2√(K/S). A parabolic ascent can last forever.
Throughout an unresolved ascent we have

    |V| ≤ 3√(K/R),     |V'| ≤ 2K/R²,     ∫ dt/R² ≤ 4/√(K S).

Indeed the transverse bound follows from |Y × V|² ≤ 3KR/8, and the outer
acceleration is a weighted sum with both distances ≥ 3R/4. Integrate
−R'' ≥ K/(2R²) for the last bound. The same estimates hold on descent
from a turn to S, by reversing time.

The inner Kepler energy per reduced mass ε = |u|²/2 − κ/r is negative.
Let a = −κ/(2ε) be the current semimajor axis. Take an upper bound A on
a throughout the leg. For instance A = G m_i m_j/W works by note 15 when
0 < W ≤ −E is the lower binding bound used there. Its pair size bound is
2A. Assume

    b = A/S ≤ 1/8,         z = √(K/κ) b^(3/2) ≤ 1/100.

Form the following vectors and symmetric matrix. A product of two vectors
denotes their symmetrized outer product.

    c = (a/r−1) q − (a/κ)(q·u) u,     X = q+c,      Z = r √(a/κ) u,
    M = (XX + ZZ)/2 + 2cc.

Here c is a times the eccentricity vector. The corrected specific energy is

    B = |V|²/2 − K/R,
    J = B − Kν [3 e·M e − tr M]/(2 R³).

For every prefix of this leg,

    |J(t)−J(0)| ≤ Kν A²/S³ (14400 b + 43000 z).                 (1)

For a full trip from S back to S, double the right side. The bound has
no time factor. It applies even when the ellipse is eccentric or inclined.

## 2. An exact primitive along a Kepler orbit

Temporarily remove the tide from the inner equation. Then a and c are
constant. For c, substitute |u|² = κ(2/r−1/a) into the derivative of
its formula. Write h = 1−r/a and g = −q·u/√(κa). Use the differential
operator D = r √(a/κ) d/dt along this unforced orbit. Direct substitution
of q' = u, u' = −κq/r³ gives

    DX = Z,      DZ = −X,      Dh = g,      Dg = −h,
    h X + g Z = c.

We will use |c|, |X|, |Z| ≤ a and |h|, |g| ≤ 1. Indeed
|c|² = a² − a |q × u|²/κ, |Z|² = 2ar−r² ≤ a² and
|X|² = a² − (a/κ)(q·u)², by expansion. Also
g² ≤ r² |u|²/(κa) = 1−h². None of these facts needs division by
eccentricity or angular momentum.

Take the symmetric matrix polynomial

    P = −XZ/2 + 2cZ + (cc−M)g − c(Xg+Zh)/2
        + (gXX + 2hXZ + 2gZZ)/3.

Then DM = 0 and DP = (1−h)(qq−M). To see the latter, test against a
fixed vector on both sides, so X,Z,c become the scalar projections
x,y,xh+yg. The scalar identity in b_kepler_mean is exactly this check.
It follows that

    W₁ = a^(3/2) P/√κ      satisfies      W₁' = qq−M.

This explains the time average M and supplies a bounded primitive for its
error. Only the local derivative identity is needed on the actual orbit.

## 3. What the true tide does to the primitive

Use the sum of singular values for matrix norms in this section, so
|XY| ≤ |X| |Y| and contraction with an operator costs at most its
operator norm times this norm. Denote the extra derivative from the
perturbation u' += T by a subscript p. Since R−r ≥ 3R/4, integrating
the derivative of the third body's field gives

    |T| ≤ 5 μ r/R³.        Put δ = 5 μ a^(3/2)/(√κ R³).

We get the following bounds by the product rule.

    |a'_p| ≤ 4aδ,       |c'_p| = |X'_p| ≤ 12aδ,     |Z'_p| ≤ 6aδ,
    |h'_p| ≤ 8δ,        |g'_p| ≤ 6δ.

In detail, |a'_p| ≤ 2a² |u| |T|/κ, with r|u| ≤ 2√(κa).
Differentiate c/a = (|u|²q−(q·u)u)/κ − q/r, written as
u × (q × u)/κ − q/r, to get |(c/a)'_p| ≤ 2r |u| |T|/κ ≤ 8δ.
The derivative of Z costs r√(a/κ)|T| plus |Z| |a'_p|/(2a).
Use r ≤ 2a also in h and g. Thus

    |M| ≤ 3a²,              |M'| ≤ 72a²δ,
    |W₁| ≤ 10 a^(7/2)/√κ,   |W₁' − (qq−M)| ≤ 420 a^(7/2) δ/√κ.

For P the sum of absolute coefficient bounds is at most
1/2 + 2 + 4 + 1 + 5/3 < 10, expanding M. Each monomial has at most
three factors and differentiating any factor costs at most 12δ times
its size bound. Differentiating a^(3/2) costs another 6δ times its bound.

## 4. Integrating the outer work

Write f(Y) = 1/R, and Q = Kν ∇²f(Y)/2. A colon between two matrices
means contraction. Thus J = B − Q:M. As in note 17, expand the outer
acceleration about Y. Its linear displacement term cancels, so

    B' = Q':qq + V·ρ,        |ρ| ≤ 1200 Kν A³/R⁵.

Indeed V' is K times the weighted gradient of f. The absolute third
moment of the offsets is at most ν(2A)³. The fourth derivative of f has
norm at most 204/(3R/4)⁵ on the segments. Divide by 6 for the Taylor
remainder. At Y use the Hessian and the next two derivative bounds of
note 17 to obtain in operator norm

    |Q| ≤ Kν/R³,     |Q'| ≤ 36 K^(3/2) ν/R^(9/2),     |Q''| ≤ 942 K²ν/R⁶.

Set D₁ = W₁'−(qq−M). The exact identity to integrate is

    J' = (Q':W₁)' − Q'':W₁ − Q':D₁ − Q:M' + V·ρ.

Here are the costs divided by Kν A²/S³. For each time integral keep
R^−2 for section 1 and bound remaining inverse powers by their values at S.
Use μ/K ≤ 1.

| Term | Cost at most |
| --- | --- |
| Both endpoints of Q':W₁ | 720 z |
| Integral of Q'':W₁ | 37680 z |
| Integral of Q':D₁ | 302400 z² |
| Integral of Q:M' | 1440 z |
| Integral of V·ρ | 14400 b |

Since z ≤ 1/100 this proves (1). The term proportional to b comes from
the next multipole. For equal inner masses the cubic moment vanishes,
though the displayed bound does not use that.

## 5. Signs and the critical speed

We have |Q:M| ≤ 3Kν A²/R³. At a turn, |V|² ≤ 3K/(8R), so

    −2K/R ≤ J < 0.

At the fast threshold J > 0. Reaching this threshold gives fast escape
since R'' > −2K/R² strictly from the outer distance bound. On an endless
unresolved ascent R grows without bound by concavity, so J tends to zero.
Consequently if J(0) exceeds the error in (1), we have escape with speed
to spare. If J(0) is below minus the error we have a return. In the latter
case, with gap = (−J(0)−error) S/K, the turn radius is ≤ 2S/gap.

At a critical speed of note 16,

    | S |V(0)|²/(2K) − 1 − ν [3e·M e − tr M]/(2 S²) |
        ≤ ν b² (14400 b + 43000 z).

The inner quantities here are all evaluated at the outward crossing. This
bounds the graph for a whole range of inner ellipses using a single
formula. At fixed S the error is positive. Neither this estimate nor
individual critical speed brackets control the smallest gap over all trips.

## 6. Exact tests at the two-body escape speed

Use G = 1 and the masses 1,3,2 from note 15. Initially the first pair
has separation 1 along the x axis, relative velocity 2 along the y axis
and centre at rest at the origin. Place the third body at S e with
velocity v e. Assume S ≥ 10^8, v > 0 and 6 ≤ S v² ≤ 24. The bounds in
b_shot_bounds use W = 13/10 and ensure safety at d = 1/1000. They depend
only on the pair spin and radial outer motion, so work in every direction.
We can take A = 3 since 3/W < 3. We have K = 6, ν = 3/16, z ≤ b and
M = diag(1/2,1/2,0). Write e₃ for the vertical component of e. In units
K/S, the corrected energy and an upper bound on its error are

    S v²/12 − 1 − 3(1−3e₃²)/(64 S²),          310000/S³.

Set S = 12 n² and v = 1/n. For every integer n ≥ 10000 these are
rational. So are the positions and velocities for rational unit vectors e.

* In the plane the correction makes the sign strictly negative. There is
  a turn and a return to R = S, with no hit on that trip.
* On the normal the sign is strictly positive. There is escape with
  positive limiting speed and no hit, despite the negative total energy.

The instantaneous quadrupole can even have the wrong sign. Sending the
third body along the y axis gives 3(q·e)²−r² = −1 at departure but a
positive mean of 1/2, and a return.

Now change the initial relative velocity to 5/2 along the y axis, so
a = 16/7 and c = (9/7,0,0). The entries of M in the plane are
(16²/2 + 2·9²)/7² and (16²−9²)/(2·7²), respectively. The quantity
3 e·M e − tr M is positive on the x axis and negative on the y axis.
The [tests](../../tests/test_b_kepler_mean.py) check the safety and
strict comparisons at n = 100000 with the actual energy enclosure for
this different binary. The two outcomes now occur **in the same plane**.

[The general test](../b_excursion_map.py) evaluates (1) using outward
rational enclosures, including the square roots. It uses 2A for the old
pair size and A for the semimajor axis. The faster
[shot test](../b_shot_orbit.py) uses the explicit planar formula for the
original circular pair. A speed inside the error interval can still give
no verdict. No finite collection of such tests decides whether every
later outward crossing returns with a uniform margin.

Run from the repository root.

```sh
uv run totum --sorries three_bodies/b_{kepler_mean,mean_error}.totum.py
uv run pytest tests/test_b_kepler_mean.py
```
