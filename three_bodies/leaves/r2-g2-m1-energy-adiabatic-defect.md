# r2-g2-m1-energy-adiabatic-defect: the energy drift on the outer leg

Node M1 of `LEAF_B.md`, kind computation. Status: **refuted as stated, and
replaced by a corrected statement that is proved up to named hand joins**.

What is wrong with the statement as given:

- **F1. Sign.** K := I + <W2> is wrong. The identity gives I - W2 as the
  nearly conserved part, so the right object is I - W2 + <W2>, which is
  I - g with g := W2 - <W2>. K - (I - g) = W2, so in a frozen leg (g = 0)
  K = I + <W2> moves by Delta<W2>, while I - g does not move.
- **F2. Boundary.** Even with the sign fixed, K = I - <W2> does not move by
  S^-9/2. It differs from I - g by W2 - 2<W2> = g - <W2>, which is O(S^-3) at
  the end points (in a frozen leg, g = 0, it moves by -Delta<W2>). The S^-9/2
  claim is true for I - g, not for I - <W2>.
- **F3. The bracket.** u_{n+1} - u_n = -(<W2>_in - <W2>_out) + O(S^-9/2) is
  false. The first-order drift of one leg is g_E - g_L, where g depends on the
  inner phase at the two ends. It is not a difference of averages, and it is
  not a function of the turning of N alone.
- **F4. Telescoping.** Re-entry n to re-entry n+1 contains the compact phase
  (R < S), which no estimate here reaches (node S2). What does telescope is
  the dressed margin u - g, and then only the first-order part (section 6).
- **F5. Summation.** The S^-9/2 residual per leg does not decay with the peak
  of the leg, so N legs give N S^-9/2 (section 7). It is not summable by
  this leaf, with or without the Lyapunov leaf, unless it is shown to be a
  boundary difference too (a sorry, section 7).

What is true: on one outer leg, I - g changes by at most C S^-9/2
(Theorem 1). Hence the first-order S^-3 drift of u per leg is a coboundary
g_E - g_L. The abstract divergent example d_n = -C/x_n is **not realised by the
outer legs at first order**. It must come from the compact phase or from the
S^-9/2 residuals.

## Joins by reading and sources

- Read: `LEAF_B.md`, `leaves/README.md`, `m1o-reentry-same-pair-gap-floor.md`
  (all sections; the identity of section 2, Theorem A, Lemma L, Lemma AV),
  `m1o-no-summable-shortcut.md`, the order count of
  `r2-g2-m1-planar-slow-reduction.chem.py` (section 6, read, not rechecked),
  `chemlean/docs/specs/sorry.md`.
- Not read: notes 105 to 109, 183, 184. Nothing here rests on them.
- No outside source. Legendre series and averaging are textbook, re-derived.
- HAND JOIN J-AV: Lemma AV for q^(k), k = 2, 3 (constants by compactness, not computed).
- HAND JOIN J-LEG: the assembly of Theorem 1 from the four bounds in section 3.
- HAND JOIN J-NOCOMPACT: the compact phase is not treated.
- The exponent S^-9/2 was a guess in the task. It is derived in section 3. It
  is sharp for the method (every piece is of exact order S^-9/2 or smaller),
  but sharp for the true residual is **not** claimed (section 4).
- The chem file checks algebra and exponent bookkeeping only: 13 theorems,
  4 named `sorry`s (J-AV, J-LEG, the compact phase, the order-N strengthening).
- **Float run (evidence, not proof).** Reviewed round 2: constants
  and wording of F1, F2 and section 4 corrected; the scratch script is gone, so the table is not reproducible from the repo. Section 4. Scratch script
  `/tmp/claude-1000/s/537481961806/scratchpad/ad/run.py`, not kept in the repo.

## 1. Setting and the exact identity

As in `m1o-reentry-same-pair-gap-floor`: G = 1, q = x_j - x_i, u = q',
Y the third body from the pair centre, R = |Y|, N = Y/R, h = |Y x Y'|.
kappa = m_i + m_j, mu = m_k, M0 = kappa + mu, alpha = m_j/kappa,
beta = m_i/kappa. I = |u|^2/2 - kappa/r.

W(q, Y) = mu [1/(beta |Y - beta q|) + 1/(alpha |Y + alpha q|)], F = grad_q W,
and **W2 := W - W(0, Y)** (the whole tide, not only the quadrupole; this is the
W2 of that leaf). Then

    I' = u . F = dW2/dt - grad_Y W2 . Y'                           (1)

(chain rule: dW2/dt = grad_q W2 . u + grad_Y W2 . Y', and grad_q W2 = F).

**Series.** 1/|Y - c q| = sum_k (c r)^k P_k(cos g)/R^(k+1), g the angle of
(Y, q). So W2 = sum_{k >= 2} W_k, with

    W_k = mu r^k R^-(k+1) P_k(cos g) [beta^(k-1) + (-1)^k alpha^(k-1)].

The coefficient is 0 at k = 1, 1 at k = 2, beta - alpha at k = 3 (zero for
equal inner masses). Checked exactly in the chem file (Legendre generating
identity, coefficient table). W_k is a homogeneous polynomial of degree k in
q, and degree -(k+1) in Y.

**Dressing.** Let <.> be the average over the mean anomaly of the osculating
Kepler orbit of the pair state z = (q, u) (Kepler flow periodic, I < 0).
Put

    g := W2(q, Y) - <W2>(z; Y),     Ibar := I - g.

## 2. Hypotheses

Theorem A box of `m1o-reentry-same-pair-gap-floor`: data B, S >= S_0(B), one
outer leg from a launch L (R = S, R' > 0) to the first return E (R = S).
On the leg: |I - I0| <= DI, |A - A0| <= De, h <= H_B, r <= 4 a0,
r >= d' > 0, R'^2 >= 2 gamma (1/R - 1/M). So the pair state stays in a
compact set Z of I < 0 and sigma > 0, which Lemma AV needs. Also
L := int R^-3 dt <= (16/(3 sqrt M0)) S^-3/2, and
|F| <= 2 mu r/(theta R)^3, |W2| <= mu r^2/(theta R)^3 (theta >= 1/2).

## 3. Theorem 1 (leg residual, S^-9/2)

**Theorem 1.** Under section 2 there is C_Z (compactness, not computed) with

    |Ibar(E) - Ibar(L)| <= C_Z S^-9/2.

Equivalently I(E) - I(L) = g(E) - g(L) + O(S^-9/2), and |g| <= C S^-3.

**Proof (hand join J-LEG).** From (1), since <W2> depends on (z; Y):

    I(E) - I(L) = [W2]_L^E - int grad_Y W2 . Y' dt.

Split grad_Y W2 . Y' = sum_k w_k(Y, Y') [q^(k)], where w_k is a tensor with
|w_k| <= C R^-(k+2) |Y'|. Write q^(k) = f_k, and f_k-bar its Kepler mean.

*(a) Tail k >= 4, absolute.* |Y'| <= |R'| + h/R. So
int R^-(k+2)|Y'| dt <= 2 int_S^inf R^-(k+2) dR + H_B int R^-(k+3) dt
<= C S^-(k+1) + C S^-(k+3) L. For k = 4 this is S^-5. The series
tail beyond a fixed k is bounded by the Taylor bound of section 1 of the
parent leaf with r/(theta R) <= 1/15 (geometric). Exponent >= 5 > 9/2.

*(b) k = 2, 3, averaged.* Here the absolute bound has exponent k + 1 = 3, 4,
both below 9/2 (checked in the chem file). So average:

    w_k [f_k] = w_k [fbar_k] + w_k [f_k - fbar_k].

First piece: w_k [fbar_k(z(t))] = d<W_k>/dt - D_z<W_k> . z' , since
<W_k> = T_k(Y)[fbar_k(z)] and its Y-derivative at fixed z is exactly
w_k [fbar_k]. Because X_K fbar_k = 0 (the Kepler flow preserves the mean),
D_z<W_k> . z' = D_z<W_k> . F. So

    int w_k [fbar_k] dt = [<W_k>]_L^E - int D_z<W_k> . F dt.

Bound: |D_z<W_k>| <= C R^-(k+1) (compactness), |F| <= C R^-3. The integral
is at most C int R^-(k+4) dt <= C S^-(k+1) L. For k = 2: S^-3 S^-3/2 = S^-9/2.

Second piece, by Lemma AV (parent leaf, section 5) with weight w = w_k:

    int w (f - fbar) dt = [w G] - int w' G dt - int w (D_u G . F) dt.

- boundary: |w| <= C R^-(k+2)|Y'| <= C S^-(k+2) S^-1/2. For k = 2 this is S^-9/2.
- bulk: |w'| <= C (R^-(k+3) |Y'|^2 + R^-(k+2) |Y''|) <= C R^-(k+4), using
  |Y''| <= 2 M0/R^2 and |Y'|^2 <= 4 M0/R. So <= C S^-(k+1) L. For k = 2: S^-9/2.
- last: |w||F| <= C R^-(k+5) |Y'|... smaller, exponent >= 6.

*(c) Sum.* Total: int grad_Y W2 . Y' dt = [<W2>]_L^E + O(S^-9/2). Put in:

    I(E) - I(L) = [W2 - <W2>]_L^E + O(S^-9/2) = [g]_L^E + O(S^-9/2). QED

**Why the two scales agree.** eps = S^-3 is the tide, delta = S^-3/2 is the
adiabatic ratio R'/(R n), and the leg time is T = S^3/2. Then eps delta = S^-9/2
(the boundary and time-dependence terms) and eps^2 T = S^-6 S^3/2 = S^-9/2 (the
second-order secular term), because eps T = delta. This is exact bookkeeping
in the chem file. The two sources of S^-9/2 are different terms of one order.

**Remark (octupole).** The octupole W_3 would give an absolute drift S^-4,
larger than S^-9/2. It is removed only because it is averaged (it vanishes at
equal inner masses, but the proof does not need that). In `K = I - <W2>` or
any form that leaves k = 3 unaveraged the claim fails at S^-4.

## 4. Float evidence (not proof)

Planar, masses (m_i, m_j, m_k) = (1, 2, 1.5), a0 = 1, e0 = 1/2, pericentre
start, radial launch with R'^2 = 0.999^2 M0/S, DOP853 with rtol 1e-13,
integrated from R = S outward to the first inward return to R = S. g is
computed with the exact tide (all orders) and a 96-point mean-anomaly
quadrature on the osculating orbit at each end.

| S | I(E) - I(L) | g(E) - g(L) | residual |
| --- | --- | --- | --- |
| 25 | 1.026e-4 | 0.993e-4 | 3.3e-6 |
| 50 | 1.558e-5 | 1.555e-5 | 2.7e-8 |
| 100 | -1.025e-6 | -1.025e-6 | -1.6e-10 |
| 200 | -1.585e-7 | -1.579e-7 | -6.2e-10 |
| 400 | -5.7e-9 | -3.7e-9 | -2.0e-9 |

Reading. The first-order drift I(E) - I(L) is S^-3 or larger in size up to
S = 100 and is matched by g_E - g_L to better than 0.1 percent. That is the
coboundary claim. The residual is below S^-9/2 (which is 1.0e-9 at S = 100) only at
S = 100. At S = 25 and 50 it is above S^-9/2 (5.1e-7 and 2.2e-8) by factors
about 6.5 and 1.2, and it falls faster than S^-9/2 between 25 and 100
(roughly S^-7), so it is consistent with C S^-9/2 for C of order 7 and no more. At S = 200 and 400 the residual (1e-9 level) is of the order of the
integration error over thousands of inner orbits, so these two rows do not
measure the residual. The run is evidence that the residual is at most of
the order S^-9/2. It does **not** show the residual is not smaller, and it
does not test other eccentricities, orientations or masses.

## 5. The statement in the task, item by item

1. "K := I + <W2>" : false by sign (F1). The conserved combination is
   I - W2 + <W2>.
2. "|K(t_out) - K(0)| <= C S^-9/2" : true for Ibar = I - g (Theorem 1), false
   for I + <W2> and for I - <W2>.
3. "u_{n+1} - u_n = -(<W2>_in - <W2>_out) + O(S^-9/2), bracket depends only on
   the turning of N" : false. Leg drift = g_E - g_L. A frozen-average leg with
   <W>_in = <W>_out still has I(E) - I(L) = g_E - g_L, which can be of
   size S^-3 (the chem file shows the arithmetic, and the table in section 4 shows
   that g_E - g_L accounts for I(E) - I(L); it does not tabulate <W2>, so it
   does not show <W2> equal at both ends). Also
   <W2>_E - <W2>_L is O(S^-3 x turning) where the turning is h S^-1/2 for
   h <= H_B, so it is not O(S^-9/2) either.
4. "sum of the W2 boundary terms is O(max |W2|)" : true in the following
   sense and no other (section 6).

## 6. Corrected telescoping

Define for every state with R >= S the dressed margin ut = u - g, with
g evaluated at that state. Then at any re-entry E_n

    u_n = ut_n + g_n,     |g_n| <= G := C S^-3, uniformly in n.

Per full trip (leg from L_n to E_n, then the compact phase to L_{n+1}, then the leg
to E_{n+1}):

    ut(E_{n+1}) - ut(E_n) = [ut(E_{n+1}) - ut(L_{n+1})] + [ut(L_{n+1}) - ut(E_n)]
                         =  O(S^-9/2)  (Theorem 1)  +  kappa_n  (compact phase).

So

    u_N - u_0 = (g_N - g_0) + sum_n kappa_n + sum_n O(S^-9/2).

- The first term is bounded by 2G = O(S^-3), uniformly in N. **This is the
  telescoping the task asked for**, but it is across the dressed variable, with
  g at the same type of point (E) at both ends.
- kappa_n, the dressed jump over the compact phase, is not controlled here
  (hand join J-NOCOMPACT). The identity (1) still holds there, but the tide
  is not small, so none of the bounds is available.
- The third term is not bounded uniformly in N (section 7).

Consequence for `m1o-no-summable-shortcut`: the S^-3 per-trip drift of
the abstract class splits into a coboundary g_{n+1} - g_n (harmless) and
kappa_n + O(S^-9/2). The divergent member d_n = -C/x_n needs |kappa_n| of
size S^-3 with a fixed sign, or residuals of order S^-9/2 that add up. The
leaf does not exclude either. It does exclude the **first-order outer-leg
secular drift**: there is none.

The exact chem check `dressed_margin_telescopes_the_first_order_drift` uses
a model chain with kappa = 0 and no residual: u_n - u_0 stays within
2G + G for 40 trips although g_E and g_L alternate and do not cancel leg by leg.

## 7. What cannot be summed

Each leg spends time of order S^3/2 in S <= R <= 2S whatever its peak
M (Lemma L of the parent leaf), so int R^-6 dt over the leg is at least
c S^-9/2 with c independent of M. The proof of Theorem 1 gives an upper
bound with the same dependence. So the Theorem 1 bound alone gives
N C S^-9/2 over N legs. The task said that the residuals "need the Lyapunov
leaf for summation". That is correct, and it is the whole of the open part: the
Lyapunov leaf (`r2-g2-m1-moser-trapping-planar`) has to give a bound on
sum_n of the residuals, or the residuals must themselves be shown to be
coboundaries.

**Proposed strengthening (sorry, not claimed).** The order-2 dressing g2 of
size S^-9/2 would make the leg residual
g2_E - g2_L + O(S^-(3(N+1)/2 + 3/2)) for a Lie series of order N. Then the
residual also telescopes, to O(S^-9/2) in aggregate, and the only
non-coboundary part of the margin drift is the compact phase kappa_n. The
order count in `r2-g2-m1-planar-slow-reduction` (section 6: each further step
gains S^-3/2, with the Cauchy estimates as hand join J-OC) is the support.
That leaf covers the autonomous slow variables, not the form (1) with
the time-dependent Y(t). The step is named
`higher_order_averaging_gives_leg_residual_as_a_boundary_difference`.

## 8. Sublemmas left

1. `lemma_av_for_the_tide_series` (J-AV): Lemma AV for k = 2, 3 with
   explicit C_Z.
2. `leg_residual_bound_nine_halves` (J-LEG): write out the assembly of
   section 3 with constants.
3. `compact_phase_dressed_jump_is_not_controlled`: node S2. This carries all
   of the first-order uncertainty that remains.
4. `higher_order_averaging_gives_leg_residual_as_a_boundary_difference`:
   the residual as a coboundary, so that only kappa_n remains.
5. A float test of the dressed telescoping across a **full trip** (leg,
   compact phase, leg) for a non-hierarchical start, to see the size of kappa_n.
   Not done here.

## 9. Verdict

**Refuted as stated** (sign, boundary, bracket, telescoping across the compact
phase), and **replaced by**: Theorem 1 (I - g changes by at most C S^-9/2 on
a leg, hand proof with two named joins), the corrected telescoping of
section 6 (first-order drift of u is a coboundary), and the open pieces
kappa_n and the summation of the S^-9/2 residuals.
