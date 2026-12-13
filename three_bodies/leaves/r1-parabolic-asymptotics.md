# R1. Parabolic asymptotics of a final zero-speed departure

Serves node R of `LEAF_B.md`. Kind: textbook estimate, proved here by hand.
Status: **proved**, with three corrections to the statement as given
(section 0). The exact algebra is checked in
[the program](r1-parabolic-asymptotics.chem.py). The analysis is by hand.

## Joins made by reading, and sources

- Chazy 1922, Alekseev, Marchal-Saari (parabolic final motion): **not read.**
  Nothing here rests on them. They are named only as the place where the
  classical statement lives.
- [Note 41](../notes/41-b-matched-limits.md) section 1: read. I use its idea
  (r <= a by energy, speed bound V0, angular-momentum bound H, and
  R'' = -K/R^2 + O(R^-3)). I re-derive every bound below with my own
  constants. I do not quote its constants.
- [Note 132](../notes/132-b-integer-crossings.md) section 1, eq. (3): read.
  Its v^2 = 2K(1/R - 1/M) + O(R^-2) at M = infinity is part (c) here.
- [Note 16](../notes/16-b-radial-graph.md), `the_end_state.chem.py`: not
  re-read for this file. Nothing here depends on them.
- Hand joins in this file (no program checks them):
  (J1) the Taylor bounds on the tidal terms (section 2);
  (J2) the integration in R and the limits (sections 3 to 5);
  (J3) the concavity argument that the limiting spin is not zero (section 6);
  (J4) the extension from the plane to space (remark in section 7).
- The program checks only the identities named in section 8.
- No float run was used. Every number below is exact or a bound.

## 0. The statement, and what is corrected

Setting as given. G = 1. Masses m1, m2, m3 > 0. Total energy E < 0.
Centre frame. All three distances stay at least d > 0 for all t >= 0
(NOHIT). For t >= t0 the pair {1,2} is the nearest pair. R is the distance
from body 3 to the barycentre of the pair. R(t) -> infinity and R'(t) -> 0.

Three corrections to the claim as posed.

1. **The outer tidal acceleration is O(R^-4), not O(R^-3).** The pair has no
   dipole about its barycentre. The inner tidal acceleration is O(R^-3).
   The radial equation still has an O(R^-3) term, but it is the centrifugal
   term h^2/R^3 and not a tide. The posed claim is true but weaker than needed.
2. **The angle omega need not converge.** The vector A (the Laplace vector)
   converges. omega is its direction. It converges when e_inf > 0. When
   e_inf = 0 the limit of A is zero, and this proof says nothing about the
   direction. So (b) must read "A converges, and omega converges if e_inf > 0".
3. **The limit is never a collision orbit.** The statement left this out.
   Section 6 proves that the limiting spin s_inf is not zero and that
   e_inf < 1, so the limit is a true ellipse.

Corrected claim. Let K = m1 + m2 + m3, m = m1 + m2, kappa = m,
n = m1 m2 / m, f = m m3 / K, P = m1 m2 + m1 m3 + m2 m3,
a = P / |E|, V0^2 = 2P / (d min(n, f)).
Let h = Y x Y' (outer spin per reduced mass), s = q x u (inner spin per
reduced mass), A = u x s - kappa q / r, as in section 1.
Constants H, C_W, S, c_J are fixed in sections 1 to 3 and depend only on
m1, m2, m3, E, L, d.

- **(a)** For R >= S the speed obeys R' > 0 and
  |R R'^2 - 2K| <= c2 / R, with c2 = H^2 + C_W. Hence
  R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3))) = (9K/2)^(1/3) t^(2/3) + O(1).
  The constants in t also depend on the time t1 at which R >= S begins.
- **(b)** The outer Kepler energy eps = |Y'|^2/2 - K/R is O(R^-2). The inner
  energy E_in = n|u|^2/2 - m1 m2 / r obeys |E_in - E| <= c3 R^-2. The vectors
  s and A converge, with rate R^-3/2. The limiting spin s_inf is not zero,
  s_inf^2 >= kappa d^3 / a^2. The limiting inner orbit is an ellipse with
  a_inf = m1 m2 / (2|E|) and
  e_inf^2 = 1 - 2|E| s_inf^2 / (m1 m2 m) < 1.
  The outer spin h converges, with L = n s_inf + f h_inf.
- **(c)** |e(t) - e_inf| <= c4 R(t)^(-3/2), where e = |A| / kappa. Also
  |R R'^2 - 2K| <= c2 / R (so w = sqrt(R) R' -> sqrt(2K)),
  sqrt(R) |Y'_transverse| = |h| / sqrt(R) <= H / sqrt(R), and
  |Y'|^2 / 2 - K / R = O(R^-2).

## 1. Basic bounds (only energy, floor and angular momentum)

Write q = x2 - x1, u = q', Y = x3 - (m1 x1 + m2 x2)/m, V = Y'. In the
centre frame the kinetic energy is T = n|u|^2/2 + f|V|^2/2 and the
angular momentum is L = n q x u + f Y x V. (Program: the two splitting
theorems.)

Let U_pot = sum m_i m_j / rho_ij. Since all distances are >= d,
U_pot <= P / d. Since E = T - U_pot < 0, T < U_pot <= P/d. So
|u|, |V| <= V0 (take the smaller reduced mass).

Since the pair {1,2} is nearest for t >= t0, 1/rho_ij <= 1/r for all pairs, so
U_pot <= P / r. Also U_pot > |E|. So **r < a = P/|E|**. And r >= d.

Then |s| = |q x u| <= r|u| <= a V0, and from L = n s + f h:

    |h| <= H := (|L| + n a V0) / f.                                  (1.1)

The program checks the Lagrange identity |s|^2 + (q.u)^2 = r^2 |u|^2.

## 2. The two tidal terms (join J1)

Let F(x) = x/|x|^3. For R >= 2a, the points x3 - x1 = Y + (m2/m) q and
x3 - x2 = Y - (m1/m) q, and every point on the segment between them, have
length at least R - a >= R/2.

Outer equation. A direct computation gives
Y'' = -(K/m) [ m1 F(Y + (m2/m) q) + m2 F(Y - (m1/m) q) ].
Expand F at Y to second order. The zeroth order gives m F(Y). The first
order has coefficient m1 (m2/m) - m2 (m1/m) = 0 (program). The second
order remainder is at most (1/2) ||D^2 F|| |z|^2 with |z| <= a. The
operator norm is ||D^2 F(x)|| <= 6 / |x|^4. (This is the norm of the third
derivative of 1/|x|. On the unit direction n the form is
-15 (n.a)(n.b)(n.c) + 3[(a.b)(n.c) + (a.c)(n.b) + (b.c)(n.a)]; its
largest value on the diagonal is 6, at a = n.) So the remainder is at most
(1/2)(6)(2/R)^4 a^2 = 48 a^2 / R^4 per unit of pair mass. Hence

    Y'' = -K Y / R^3 + W,        |W| <= C_W / R^4,   C_W = 48 K a^2.   (2.1)

Inner equation. q'' = -kappa q / r^3 + U, where
U = m3 [F(x3 - x2) - F(x3 - x1)]. Since ||DF(x)|| = 2/|x|^3 and the
segment has length r <= a,

    |U| <= 2 m3 a / (R/2)^3 = 16 m3 a / R^3.                          (2.2)

Interaction energy. 1/|Y + z| has Taylor expansion with zero first-order
term after weighting by m1, m2 (same cancellation), and ||D^2(1/|x|)|| =
2/|x|^3. So with Phi := m3 (m1/rho13 + m2/rho23) - m3 m / R,

    |Phi| <= 8 m m3 a^2 / R^3.                                        (2.3)

Since f K = m m3 (program), the energy splits exactly:

    E = E_in + f eps - Phi,   E_in = n|u|^2/2 - m1 m2 / r,
    eps = |V|^2/2 - K/R.                                              (2.4)

## 3. The radial equation and the first integral in R

Write Y = R e. With h = Y x V, one has |e'| = |h|/R^2 and
e . Y'' = R'' - R |e'|^2. So

    R'' = -K/R^2 + h^2/R^3 + e.W.

By (1.1) and (2.1):

    | R'' + K/R^2 | <= H^2/R^3 + C_W/R^4.                              (3.1)

Let S = max(1, 2a, 2(H^2 + C_W)/K). For R >= S the right side of (3.1) is
at most K/(2R^2) (program: the error terms are below half the Kepler
term). So **R'' <= -K/(2R^2) < 0** whenever R >= S.

Because R -> infinity there is t1 >= t0 with R(t) >= S for all t >= t1.
On [t1, infinity), R' is strictly decreasing and tends to 0. If R'(t2) <= 0
for some t2, then R' is strictly negative and decreasing after t2, so its
limit is negative. That contradicts R' -> 0. **So R' > 0 on [t1, infinity).** R is then a strictly
increasing map onto [R(t1), infinity), and we may use R as the clock.

Let v(R) = R'(t). Then d(v^2)/dR = 2 R''. Since v -> 0 as R -> infinity,

    v^2(R) = - integral_R^infinity 2 R''(rho) d rho
           = 2K/R + theta(R),
    theta(R) = - 2 integral_R^infinity (h^2/rho^3 + e.W) d rho,

    |theta(R)| <= H^2/R^2 + 2 C_W / (3 R^3) <= c2 / R^2,   c2 = H^2 + C_W.   (3.2)

For R >= S we have c2/R <= K/2, so **3K/(2R) <= v^2 <= 5K/(2R)**.

## 4. Part (a): the time law

Put g = R^(3/2) and A0 = (3/2) sqrt(2K). Then g' = (3/2) sqrt(R v^2) =
(3/2) sqrt(2K + R theta). From (3.2), |R theta| <= c2 / R. For x > 0,
|sqrt(x + delta) - sqrt(x)| <= |delta| / sqrt(x). So

    | g' - A0 | <= (3/2) c2 / (R sqrt(2K)).                           (4.1)

By the first step of section 3, c2 / R <= K/2, so the right side is at most
A0/4 (program: the speed factor loses exactly a quarter). So
g' >= (3/4) A0, hence g(t) >= (3/4) A0 (t - t1) and
R(t) >= ((3/4) A0 (t - t1))^(2/3). Then

    integral_{t1}^t ds / R(s) <= 3 ((3/4) A0)^(-2/3) (t - t1)^(1/3)

(split the integral at the time where the bound R >= S is the binding one;
the early part is at most (t - t1)/S, which is absorbed in the constant).
Integrating (4.1):

    g(t) = A0 t + O(t^(1/3)),

with a constant depending on K, c2, and on t1, g(t1). Therefore
R = g^(2/3) = (A0 t)^(2/3) (1 + O(t^(-2/3))). And
A0^2 = 9K/2 (program), so (A0)^(2/3) = (9K/2)^(1/3). This is (a). The
leading constant depends only on K. **The correction term depends on the
orbit through t1 and R(t1).** This cannot be removed: shifting time shifts
the constant.

In the clock R the statement has no such dependence:
t(R) - t(R1) = integral dR / v, and 1/v lies in [sqrt(2R/(5K)), sqrt(2R/(3K))].

## 5. Part (b) and (c), the outer part

By (2.4) and (3.2), since |V|^2 = v^2 + h^2/R^2:

    eps = (v^2 + h^2/R^2)/2 - K/R = theta/2 + h^2/(2R^2),
    |eps| <= (c2 + H^2) / (2 R^2).                                    (5.1)

So the outer Kepler energy tends to 0, at rate R^-2. This is the
statement |V|^2/2 - K/R = O(R^-2) of (c); it uses only that h is bounded,
which (1.1) gives from L.

From (3.2): |R v^2 - 2K| <= c2/R, so w = sqrt(R) v obeys
|w^2 - 2K| <= c2 / R and w -> sqrt(2K). The transverse speed is |h|/R,
so sqrt(R) times it is |h|/sqrt(R) <= H/sqrt(R) -> 0.

Inner energy. By (2.4), (5.1), (2.3):

    |E_in - E| <= f|eps| + |Phi| <= c3 / R^2,                          (5.2)

where c3 = f (c2 + H^2)/2 + 8 m m3 a^2 (with R >= 1). So E_in -> E < 0.
This is the claim that the inner Kepler energy tends to E.

## 6. Part (b), the inner elements

Rate integral. For R >= S, 1/v <= sqrt(2R/(3K)). Hence

    integral_t^infinity dt' / R(t')^3 = integral_R^infinity d rho / (v rho^3)
        <= c_J R^(-3/2),     c_J = (2/3) sqrt(2/(3K)).                (6.1)

Time derivatives. From q'' = -kappa q / r^3 + U:

    s' = q x U,                         |s'| <= a |U|,
    A' = U x s + u x (q x U),           |A'| <= 2 a V0 |U|.

The Kepler part of A' cancels (program, planar check of both components).
With (2.2) and (6.1):

    |s(t) - s_inf| <= 16 m3 a^2 c_J R(t)^(-3/2),
    |A(t) - A_inf| <= 32 m3 a^2 V0 c_J R(t)^(-3/2).                   (6.2)

Both limits exist since the integrals converge (Cauchy criterion).
Then e = |A|/kappa gives |e(t) - e_inf| <= 32 m3 a^2 V0 c_J /kappa
R^(-3/2) with e_inf = |A_inf|/kappa. This is the rate in (c).

Exact relation. The identity |A|^2 = kappa^2 + 2 (E_in/n) s^2 holds for
every state (program). Pass to the limit with (5.2) and (6.2):

    e_inf^2 = 1 + 2 E s_inf^2 / (n kappa^2) = 1 - 2|E| s_inf^2/(m1 m2 m).

(n kappa^2 = m1 m2 m, program.) And E_in -> E gives the limit semi-major
axis a_inf = m1 m2 / (2|E|), by E_in = -m1 m2 / (2 a).

**s_inf is not zero (join J3).** For the inner distance r = |q|,
r'' = s^2 / r^3 - kappa / r^2 + q.U / r (program for the first two terms).
For all t, d <= r <= a. So

    r'' <= s^2 / d^3 - kappa / a^2 + |U|.

Suppose s_inf^2 < kappa d^3 / a^2. Then for t large the right side is at
most -c < 0 (use (6.2) and |U| -> 0). Then r' <= r'(T) - c (t - T) and r
becomes negative. This contradicts r >= d. So

    s_inf^2 >= kappa d^3 / a^2 > 0,

and therefore e_inf^2 <= 1 - 2|E| kappa d^3 / (a^2 m1 m2 m) < 1. The limit
orbit is a genuine ellipse with pericentre distance bounded away from 0.

Angle. In the plane, omega = arg A. If e_inf > 0 then A_inf is not zero,
and for |A - A_inf| <= |A_inf|/2 one has |omega - omega_inf| <=
(pi/2)|A - A_inf|/|A_inf|, so omega converges at rate R^(-3/2). If e_inf = 0
the vector A tends to 0 and **this proof gives nothing about omega.**

Outer spin. L = n s + f h is conserved, so h = (L - n s)/f converges, with
|h - h_inf| = (n/f)|s - s_inf| <= c R^(-3/2). So L_out = f h tends to a
finite limit. This is the last claim of (b).

## 7. What this gives later, and what it does not

- Every integer-radius record X(R) from note 132 has, for R >= S, the
  outer data above with explicit error: speed w = sqrt(2K) + O(1/R),
  transverse sqrt(R)|V_perp| = O(R^-1/2). So (3) of note 132 holds with the
  stated O-terms and with M = infinity. Note 132 gets (3) from note 41.
  This file proves it directly, with its own constants.
- It separates R2 and R5: e_inf > 0 is "noncircular". The circular case
  is exactly s_inf^2 = kappa a_inf (program). It is not excluded by
  anything here. The rate R^(-3/2) holds in both cases.
- **Not claimed.** Sharpness of R^(-3/2) (no lower bound is proved). Any
  statement about the inner phase (mean anomaly): it is not in Z and does not
  converge. Anything for positive-speed escapes (R' -> v_inf > 0), where
  the integral (6.1) is easier but the first integral (3.2) changes.
  Existence of such orbits (that is Chazy's class, not read).
- Hypothesis use. E < 0 gives r < a. NOHIT gives V0, H and the lower
  bound d for r. "Pair fixed for t >= t0" gives r <= a and the Jacobi
  split. R -> infinity and R' -> 0 give sections 3 and 4. Nothing else is
  used.
- Space (J4). For s, h, A as vectors in R^3 every formula in sections 1 to
  6 is the same, with cross products in three dimensions. The program checks
  the planar components only. The vector identities
  |s|^2 + (q.u)^2 = r^2|u|^2, A.q = |s|^2 - kappa r and
  |A|^2 = kappa^2 + 2 eps_in |s|^2 are standard and are the same
  computation in coordinates. This step is by hand. "omega" is replaced by
  the direction of A in space.

## 8. What the program checks

`uv run chemlean three_bodies/leaves/r1-parabolic-asymptotics.chem.py`
passes 14 theorems. `--sorries` lists none. They are:
Lagrange identity; A.q; |A|^2; both components of the Kepler cancellation;
the radial split (|u|^2 - r'^2)/r = s^2/r^3; dipole cancellation and
fK = m m3; the kinetic energy split; the angular momentum split (planar);
A0^2 = 9K/2; c/R <= K/2; the quarter-loss inequality; the error terms
below half the Kepler term; the circular condition s^2 = kappa a.
The planar program theorems use all given hypotheses (r > 0 and
r^2 = |q|^2); they say "resting on assumptions" for that reason.

## 9. What is left open

No sorry stands in this file. The three analytic facts that no program
checks, J1 (the constant 6 in ||D^2 F||), J2 (the integrations) and J3
(concavity), are written out above. The simplest one to re-check by machine
later is J1.
