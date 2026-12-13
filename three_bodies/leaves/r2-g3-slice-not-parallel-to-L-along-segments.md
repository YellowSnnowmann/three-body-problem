# r2-g3: the spin is not parallel to L along a whole circuit

Round 2 leaf. It serves J6 of
[h42-exact-reduced-return](h42-exact-reduced-return.md) (exactness, J3
of the H42 list). Kind: computation. Program:
[r2-g3-slice-not-parallel-to-L-along-segments.chem.py](r2-g3-slice-not-parallel-to-L-along-segments.chem.py).

**Verdict: proved-conditional.** The statement is true and the proof
does not need averaging. The worry in the task, that short-period terms
of the unaveraged flow may move c = k.m by more than O(p^3), has a
short answer: they cannot. c depends only on the two vectors s and h.
Their exact rates are O(p^6) per unit time, by Newton's law, with no
oscillating part of size O(p). Over a circuit (time of order p^-3)
that gives O(p^3). The proof is a continuity argument with explicit
constants. What stays open is only the list of band hypotheses G1 to
G5 (read from notes 183 and 184) and the chart join J-chart.

## Joins by reading, and sources

Status of each source: **read** means I opened it in this worktree;
**quoted** means I only repeat what another file says.

- Note 95, section 1 (units, definitions of q, u, Y, V, s, h, b, A, B,
  L, E, Psi, and the exact formulas for 1/R and B in terms of A): read.
- Note 183, sections 1 and 2 (definitions of p, C, sigma, the claim
  c = sigma p + p^2 v + O(p^3)): read. The claim is not used as a
  premise. Section 2 below re-derives what is needed from the exact
  identity for c. Only the *definition* of the band (G3) is taken from it.
- Note 184, section 1 (the band: |E + 1/2| <= eta p^2, -rho B/p^2 in
  [d, 6d], |b| <= C d p^2): read. The bound on b there quotes note 89 (3),
  which I did **not** read. It enters only through G2.
- [h42-exact-reduced-return](h42-exact-reduced-return.md), J6 and
  section 6: read.
- Hessian of 1/|x|: textbook, from memory. Not looked up. The leaf
  [h312](h312-closest-pair-trap.md) uses the same bound.

Joins (nothing checks these):

- **G1.** |eps0 + 1/2| <= eta1 p^2 at the start x, where eps is the
  pair energy |u|^2/2 - 1/|q|. Source: note 184 band, with
  eps = E - rho B + Psi, |B| <= 6d p^2/rho, Psi = O(p^6). So
  eta1 = eta + 6d + small. Quoted.
- **G2.** |b0| <= C_b p^2 (inner eccentricity vector). Note 184
  section 1, quoting note 89 (3). Quoted, not read.
- **G3.** |C - sigma p| <= V p^2 on U, with
  C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), sigma = nu sqrt(K)/(2 gamma).
  This is the meaning of "v bounded" in note 183 section 2 ("use bounded
  u1, u2, v"). The task speaks of "C_sigma"; here C_sigma = sigma
  exactly. If the working band has a wider range of C, G3 must be
  restated with the new V; the final condition changes only in V.
- **G4.** |A0| <= a_max < 1. From the band: |A|^2 = 1 + 2 P B/K and
  -rho B/p^2 >= d give a_max^2 <= 1 - 2d/(rho K) + O(p). Quoted from the
  band, with the O(p) not written.
- **G5 (one circuit).** Between x and its return the angle chi
  (d chi/dt = H/R^2) grows by at most 4 pi. Note 183 section 2 has
  d theta/d chi = 1 - Omega, Omega = O(p^4), and the return is one turn
  of theta. Quoted; Omega not rechecked.
- **J-chart.** U lives in the averaged chart; the physical start point
  differs by the time-one maps of note 183 section 1, O(p^6) in the inner
  variables. So G1 to G4 hold for the physical point with the same form
  and slightly larger constants. Not written out.

Not used: J2, J5, J7 of the h42 leaf. J6 here needs no averaging at all.

## 1. Statement

Notation of note 95. L = s + rho h is conserved, |L| = rho sqrt(K)/p.
Put k = s/|s|, m = h/H, c = k.m, P = H^2/K, pi0 = P0^(-1/2) where P0 is
P at x. Let phi^t be the flow and tau = tau(x) the return time.

**Theorem.** Assume G1 to G5. Put a_+ = (1 + a_max)/2 and

    C1 = 1.7e4 * gamma / ( sqrt(K) (1 - a_+)^2 ).

There is an explicit list of smallness conditions (P1 to P5, section 5)
on p, depending on the masses and on d, eta1, C_b, V, a_max. If
p <= p1 satisfies them then for every x in U and every r in [0, tau(x)]:

1. |s(r)| >= 0.93 and H(r) >= H0 - C1 pi0^3/rho > 0. So s != 0, h != 0.
2. |s(r) - s(0)| <= C1 pi0^3 and |h(r) - h(0)| <= C1 pi0^3/rho.
3. |c(r) - c(0)| <= 2.21 C1 pi0^3 <= 2.56 C1 p^3.
4. |c(0)| <= sigma p (1 + z p^2) + V p^2 (1 + z p^2) + w p^3,
   where z = 2 eta1/(1 - 2 eta1 p1^2) + C_b^2 p1^2 and
   w = 1.5 z/(rho sqrt(K)).
5. Hence |c(r)| <= sigma p + D(p), D(p) = sigma z p^3 + V p^2 (1 + z p^2)
   + w p^3 + 2.56 C1 p^3, and D(p) = O(p^2).

**The numeric condition.** If C_sigma p1 = sigma p1 <= 1/4 and
D(p1) <= 1/4, then |c| <= 1/2 on the whole segment. Since D = O(p^2),
the only condition that is not a plain smallness condition in p1 is
sigma p1 < 1/4, that is

    p1 < 1/(4 sigma) = gamma / (2 nu sqrt(K)).

For J6 as used in the h42 leaf (only |c| < 1, |s| > 0, |h| > 0) it is
enough that sigma p1 < 1/2 and D(p1) <= 1/4 (chemlean:
`circuit_bound_with_only_crude_slice`).

**The scale of D.** The terms are not all small in absolute size for
moderate p1: V p1^2 and the constants in C1 may be large. D(p1) <= 1/4
is a real condition on p1, not a consequence of sigma p1 < 1/4. I give
no numeric value to it because V, d, eta1 are not fixed in the notes.

**Which c (review remark).** The leaf proves the statement for
c = k.m with m = h/H, h = Y x V the *outer* angular momentum (note 95;
the task text calls h the inner pair's, which is a slip). This is the
quantity J6 of the h42 leaf needs, since s x L = rho s x h and
|s x L|^2 = rho^2 (|s|^2 H^2 - (s.h)^2). It is not k.n with n = L/|L|:
k.n = (|s| + rho H c)/|L| differs from c by O(p). A bound on |k.n|
would need this extra step (|k.n| <= |c| rho H/|L| + |s|/|L|), which is
not written here and nothing uses it.

## 2. c is a function of s and h only, and c at the start

Exact identity (chemlean: `c_is_a_function_of_the_two_lengths_only`).
From L = s + rho h,

    |L|^2 = |s|^2 + 2 rho |s| H c + rho^2 H^2,
    so   2 rho H |s| c = |L|^2 - |s|^2 - rho^2 H^2.

Compare the definition of C: 2 rho H C = |L|^2 - 1 - rho^2 H^2. Then
(chemlean: `c_at_the_start_is_C_plus_a_small_term`)

    c0 = C/|s0| + (1 - |s0|^2)/(2 rho H0 |s0|).                  (2.1)

This re-derives c = C + O(p^3) of note 183 without using it, once |s0|
is close to 1. Exact facts: |b|^2 = 1 + 2 eps |s|^2 (for the pair
energy eps and the eccentricity vector b of note 95). With a = -1/(2 eps)
this is |s|^2 = a (1 - |b|^2). From G1 and G2,

    1 - z p^2 <= |s0|^2 <= 1/(1 - 2 eta1 p^2),

so |1 - |s0|^2| <= z p^2 for z as in the theorem, and 1/|s0| <= 1 + z p^2
when z p^2 <= 1/2 (check: (1-x)^(-1/2) <= 1 + x on [0, 1/2]).

Next, H0. We have rho H0 >= |L| - |s0| = rho sqrt(K)/p - |s0|. Take
|s0| <= 1.05 (P1 below). If 1.05 p <= rho sqrt(K)/21 then

    pi0 = sqrt(K)/H0 <= p/(1 - 1/21) = 1.05 p,   pi0^3 <= 1.158 p^3,
    rho H0 >= |L| - |s0| >= 22.05 - 1.05 = 21 >= 20,
    rho H0 >= rho sqrt(K)/(2p),   1/(2 rho H0) <= p/(rho sqrt(K)).

(Here rho sqrt(K)/p >= 21 * 1.05 = 22.05 by P1. Review fix: an earlier
draft chained rho H0 >= rho sqrt(K)/(2p) >= 20, which does not follow
from P1, since that only gives rho sqrt(K)/(2p) >= 11. The direct bound
|L| - |s0| >= 21 is the correct route.)

(chemlean: `pi_versus_p`.) Put into (2.1) and use G3:

    |c0| <= (sigma p + V p^2)(1 + z p^2)
            + z p^2 (1 + z p^2) p/(rho sqrt(K))
         <= sigma p (1 + z p^2) + V p^2 (1 + z p^2) + w p^3.

This is item 4.

## 3. The exact rates

Hamilton's equations for H = eps + rho B - Psi with form
u.dq + rho V.dY (J1 of the h42 leaf) read

    q' = u,                u' = -q/r^3 + grad_q Psi,
    Y' = V,                V' = -K Y/R^3 + grad_Y Psi/rho.

Hence, exactly,

    s' = q x u' = q x grad_q Psi,
    eps' = u.u' + (q.u)/r^3 = u . grad_q Psi,
    rho h' = -s'.

The last line is conservation of L. So the *whole* motion of s and h,
short-period part included, is driven by the tidal gradient.

**Tidal bounds.** Let phi(x) = 1/|x|. Write
Psi = lambda [alpha phi(Y + beta q) + beta phi(Y - alpha q) - phi(Y)],
lambda nu = gamma. Then

    grad_q Psi = gamma [grad phi(Y + beta q) - grad phi(Y - alpha q)].

(The terms alpha beta and beta alpha have the same size, so the factor
is lambda alpha beta = gamma.) The two points differ by
(alpha + beta) q = q and lie within |q| of Y. If 2r <= R, every point of
the segment has |x| >= R/2. The Hessian of phi is
(3 x x^T/|x|^2 - I)/|x|^3 with eigenvalues 2, -1, -1 over |x|^3
(J-hess: textbook), so its norm is at most 2/|x|^3 <= 16/R^3. Thus

    |grad_q Psi| <= 16 gamma r/R^3,    |s'| <= r |grad_q Psi| <= 16 gamma r^2/R^3.

The same Taylor argument one order lower gives (the linear term cancels
because alpha beta + beta (-alpha) = 0)

    |Psi| <= (gamma/2) r^2 * 16/R^3 = 8 gamma r^2/R^3.

(Same bound as in the h312 leaf.)

## 4. The bootstrap

Let G(t1) be the statement that on [0, t1] all of the following hold.

- (i) eps <= -0.45. Then r <= 1/|eps| <= 2.23 < 5/2. (Because
  eps >= -1/r when |u|^2 >= 0.)
- (ii) |s| >= 0.93. Then r >= |s|^2/2 >= 0.43 >= 0.405. (Because
  |s| <= r|u| and |u|^2 <= 2(eps + 1/r) <= 2/r gives |s|^2 <= 2r.)
- (iii) |A| <= a_+.
- (iv) 0.9 P0 <= P <= 1.1 P0.

At t = 0 these hold with room: (i) from G1, (ii) from section 2, (iii)
from G4 and a_max < a_+, (iv) trivially.

**Consequences of G(t1).**

*Distances.* Exact formulas of note 95 (chemlean:
`outer_energy_identity_for_the_eccentricity_vector`,
`outer_distance_is_squeezed_by_the_eccentricity`):

    |A|^2 = 1 + 2 P B/K,    1/R = K(1 + A.N)/H^2,

so P/(1 + |A|) <= R <= P/(1 - |A|). With (iii) and (iv),
R >= P/2 >= 0.45 P0 and R <= P/(1 - a_+) <= 1.1 P0/(1 - a_+). For
P0 >= 25 (follows from P1) we get R >= 11 > 2 r, so section 3 applies.

*Time.* d chi/dt = H/R^2 >= sqrt(K) (1 - a_+)^2 P^(-3/2). By G5,
chi <= 4 pi on [0, tau], so on [0, t1]

    t1 <= 4 pi (1.1 P0)^(3/2) / (sqrt(K)(1 - a_+)^2)
       <= 15 P0^(3/2) / (sqrt(K)(1 - a_+)^2) =: T.

(chemlean: `constants_of_the_time_and_rate_integration`: 4 pi <= 12.6,
1.1^(3/2) <= 1.154, 12.6 * 1.154 <= 15.)

*Rates.* With r <= 5/2, 2R >= P, section 3 gives (chemlean:
`tidal_bounds_at_the_bootstrap_limits`)

    |s'| <= 16 gamma (25/4) 8/P^3 = 800 gamma/P^3.

With |u|^2 <= 2/r <= 2/0.405 < 2.23^2 (chemlean:
`speed_bound_in_the_bootstrap`),

    |eps'| <= |u| |grad_q Psi| <= 2.23 * 16 * 2.5 * 8 gamma/P^3 <= 714 gamma/P^3.

Use P >= 0.9 P0 and 0.9^(-3) <= 1.372. Rate times T:

    |s(t) - s(0)| <= 800 * 1.372 * 15 gamma/(sqrt(K)(1-a_+)^2) pi0^3 <= C1 pi0^3,
    |eps(t) - eps(0)| <= 714 * 1.372 * 15 (...) pi0^3          <= C1 pi0^3.

(Here P0^(-3/2) = pi0^3.) Also rho |h(t) - h(0)| = |s(t) - s(0)|.
This is item 2.

**Improving (i) to (iv).** Smallness conditions on p (all at p <= p1):

- (P1) 1.05 p <= rho sqrt(K)/21, so pi0 <= 1.05 p; z p^2 <= 1/2;
  |s0| <= 1.05; P0 >= 25.
- (P2) eta1 p^2 + C1 (1.05 p)^3 <= 0.05 and C1 (1.05 p)^3 <= 0.02.
  Then eps(t) <= -0.5 + eta1 p^2 + C1 pi0^3 <= -0.45 and
  |s(t)| >= |s0| - C1 pi0^3 >= 0.98 - 0.02 = 0.96 > 0.93.
  (|s0| >= 0.98 needs z p^2 <= 0.04; put this in P2 as well.) So (i)
  and (ii) hold with strict room.
- (P3) 2.1 C1 pi0^4/(rho sqrt(K)) <= 0.05. Indeed |H - H0| <= C1 pi0^3/rho,
  so |P - P0| = |H^2 - H0^2|/K <= 2.1 H0 C1 pi0^3/(rho K), and with
  H0 = sqrt(K P0) = sqrt(K)/pi0 this is 2.1 C1 pi0^2/(rho sqrt(K)) =
  (2.1 C1 pi0^4/(rho sqrt(K))) P0. So |P - P0| <= 0.05 P0 under
  P3, and (iv) holds with room.
- (P4) For (iii): B = (E - eps + Psi)/rho, so
  |B(t) - B0| <= (C1 pi0^3 + |Psi(0)| + |Psi(t)|)/rho, and
  |Psi| <= 8 gamma (25/4) 8/(0.45 P0)^3 <= 4400 gamma pi0^6 (0.45^3 = 0.0911). Require
  4400 gamma * 2 pi0^3 <= C1 so the Psi part is at most C1 pi0^3.
  Then |B - B0| <= 2 C1 pi0^3/rho. Also |B0| <= K/(2 P0). Therefore

      |P B - P0 B0| <= |P - P0| |B| + P0 |B - B0|
                     <= (2.1 C1 pi0^2/(rho sqrt(K))) (K pi0^2/2 + 2C1 pi0^3/rho)
                        + 2 C1 pi0/rho
                     <= 3 C1 pi0/rho,

  provided the first term is at most C1 pi0/rho, that is
  2.1 pi0^3 (K/2 + 2 C1 pi0/rho)/sqrt(K) <= 1 (this is the explicit
  content of P4; the first term is O(pi0^4) against the O(pi0) last
  term, so it is a plain smallness condition in p).
  Then |A|^2(t) <= |A0|^2 + 6 C1 pi0/(rho K), and (iii) improves
  to strict inequality if
  6 C1 (1.05 p)/(rho K) < (1 - a_max)(1 + 3 a_max)/4 = a_+^2 - a_max^2
  (chemlean: `margin_of_the_eccentricity_bootstrap`). This is (P5).

**Continuity.** Let t* = sup{t1 in [0, tau] : G(t1)}. G(0) holds. On
G(t1) the right sides above are below the limits in (i) to (iv) with
room, so by continuity of the solution G holds on a neighbourhood of t1
inside [0, tau]. (The solution exists: r in [0.405, 2.5] and R >= 11
mean no collision and no escape on [0, t1].) The set of good t1 is also
closed. So t* = tau. This proves items 1 and 2.

## 5. Item 3 and the conclusion

Vector lemma (J-lip, hand): for nonzero x, y,
|x/|x| - y/|y|| <= |x - y|/|x| + |y| |1/|x| - 1/|y||
<= |x - y|/|x| + | |y| - |x| |/|x| <= 2 |x - y|/|x|.

Apply to s and to h with the bounds of item 2:

    |k(t) - k(0)| <= 2 C1 pi0^3/|s0|,
    |m(t) - m(0)| <= 2 C1 pi0^3/(rho H0).

Then, using |k| = |m| = 1,

    |c(t) - c(0)| <= |k(t) - k(0)| + |m(t) - m(0)|
                  <= 2 C1 pi0^3 (1/0.95 + 1/20) <= 2.21 C1 pi0^3

(chemlean: `change_of_c_over_the_segment`; |s0| >= 0.95 and rho H0 >= 20
from section 2). With pi0^3 <= 1.158 p^3, 2.21 * 1.158 = 2.56. That is
item 3. Items 4 and 3 give item 5. The numeric condition follows
(chemlean: `final_numeric_condition`).

For the claim of the task: |c| <= 1/2, |s| > 0, |h| > 0 on all of
[0, tau(x)] for all x in U. Done, under G1 to G5.

## 6. What this says about the question asked

- **Short-period oscillation of c.** There is none at order p or p^2.
  c = (|L|^2 - |s|^2 - rho^2 H^2)/(2 rho H |s|) is exact. s and h move
  at O(p^6) per unit time at every instant, not only on average. The
  fast inner angle never enters except through |q| <= 2.5 and the tidal
  bound. The whole variation of c over a circuit is at most 2.56 C1 p^3.
  Note 183's "c changes by O(p^3) within one circuit" is therefore
  true for the true flow, with this proof. (The note wrote it for the
  averaged variables.)
- **Float evidence, not proof.** I integrated the exact three-body
  equations above in floats (alpha 0.6, gamma 1, c0 = 0.15, outer
  eccentricity 0.5, one full outer period, p = 0.2, 0.14, 0.1). The
  largest |c - c0| over the circuit divided by p^3 was 0.695, 0.695,
  0.694. So the true constant is below 1, while C1 here is of order
  10^4: the bound is correct in order, very crude in size. This run
  is a guess about the size, not a proof of anything.
- **What is not shown.** G1 to G5 and J-chart are read, not derived.
  In particular the band bound |b| <= C_b p^2 rests on note 89 (3),
  which I did not read. If G2 is replaced by the weak statement
  |b0| <= 0.3, items 1 to 3 still hold (only |s0| >= 0.95 is used
  there), but item 4 loses its p^3 error: c0 = C + O(1) * p only,
  and the final condition needs sigma p + (the b term) <= 1/2 instead.
- **Constants.** The explicit constants (1.7e4 etc.) are safe round
  numbers. I did not try to optimise them.

## 7. Open points, smaller than the task

1. G4 with its O(p) correction written out (a_max from the band).
2. G5 from note 183 section 2 (Omega = O(p^4), return after exactly
   one turn of theta). The proof above only needs chi <= 4 pi.
3. G2: note 89 (3), unread.
4. The statement for the averaged chart, J-chart.
5. A value for V. The band for C in note 184 is a band of -rho B/p^2
   in [d, 6d]; the translation to |C - sigma p| <= V p^2 and the
   resulting V(d) is not written. It is needed to turn D(p1) <= 1/4
   into a number.

## 8. Checks run

`uv run chemlean r2-g3-slice-not-parallel-to-L-along-segments.chem.py`
passes (13 theorems); `--sorries` lists two named steps: J-hess
(Hessian norm 2/|x|^3, textbook) and J-boot (the continuity argument,
shown in section 4 above, not a program step). Everything else in the
program is exact algebra or exact arithmetic. The float run in
section 6 is a script outside the repo and is evidence only.
