# r2-g4-ledger-K1: per-trip margin loss on the true flow

Serves g4-ledger (M1.TRIP), kind new-math. Status: **refuted as stated (spin/margin part by hand proof conditional on Theorem A and B; energy-only part and the zero-drift existence rest on named sorries), with a corrected
statement that is proved-conditional.** The corrected statement rests on the hand proof of
Theorem A of `m1o-reentry-same-pair-gap-floor.md`, which I read and re-did arithmetic for,
but did not re-derive in full.

**Adversarial review notes (added).**

- What is refuted with a hand proof (conditional on Theorem A and B of the reentry leaf): the
  margin `J` (spin and pericentre) does not lose `O(R_n^-q)` for any `q > 0` in the apocentre
  `R_n`. The refutation of `C R_n^-3` for the **energy** `u = I - E` alone rests on the named sorry
  `energy_drift_not_decaying` and on float rows. So for `u` alone the upper-bound refutation is
  **evidence, not proof**. The `C S^-3` upper bound (K1-up) is the proved-conditional part.
- The exact zero of section 5 is a zero of the **excursion** drift only. It does not refute a
  lower bound for the full map `u_{n+1} - u_n`, since the compact phase (section 7) can add a
  drift. It refutes the per-excursion lower bound, which is the form `m1o-no-summable-shortcut`
  takes (it treats `d_n` as an excursion-energy change).
- The float runs use `S = 30` (sections 4 and 5). Condition (b) of Theorem A needs
  `S >= 2 (H_B^2 + 32 M0 a0)/M0`, about 100 for those data (`H_B` about 8, `M0 = 2.6`), so these
  launches are **not** admitted by Theorem A. The reflection symmetry of section 5 is exact for
  any `S`. That the symmetric orbit is also in Theorem A's box needs `S` large, and the existence
  of such an orbit is the sorry `symmetric_excursion_exists`. K1-zero is therefore
  conditional on that sorry, as K1-sharp is on its own.
- Checked and found right: the constants 2304, 16384, 4096/3, the sub-excursion integral bound
  (`R = M sin^2` gives at most `4/sqrt(M0) rho^-3/2 <= 16/(3 sqrt(M0)) rho^-3/2`, no `M`), Lemma L
  for launch speeds `R'(0)^2 = 2 Gamma (1/S - 1/B)` (the signs of `psi` agree with Lemma L), and
  the quadrupole coefficient `(alpha + beta) = 1`.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/README.md` | read |
| `m1o-no-summable-shortcut.md` (sections 1 to 6) | read |
| `m1o-reentry-same-pair-gap-floor.md` (all, incl. Theorem A, Theorem B, Lemma L) | read. The arithmetic of its constants is rechecked here. The bootstrap proof is trusted. |
| `s1-escape-and-return-endpoint-hypotheses.md` | read (the DR statement and the `Loss` formula) |
| `s1-tidal-force-and-potential-bounds-general.md`, `s1-averaging-remainder-many-revolutions.md` | headers and statements only |
| `notes/109-b-work-power.md` | read sections 1 to 3 (statement (1), the grid) |
| `notes/105`, `106`, `107`, `108` | **not read**. Note 108 is known to me only through the leaves. |
| Outside papers | none used |

Joins that no program checks:

1. **Definition of the trip.** The task says the trip map goes from launch `z_n` to launch
   `z_{n+1}`. That map contains the compact phase (node S2), which is inside `R < S` where the
   tide is not small. I treat only the **excursion** part, from the outward crossing of
   `R = S` to the inward crossing of `R = S`. The compact part is a named sorry (section 7).
2. **Margin.** I use the inner pair's Kepler energy `I`, the eccentricity vector `A` and the
   spin `s` along the excursion. The `u` of `LEAF_B.md` (inner energy minus total energy at
   a turn) equals `I - E`, and `E` is conserved, so a change of `u` is a change of `I`.
   The pericentre margin `J` of `s1-escape` changes by the `Loss` of its section 3, which
   is a function of the changes of `a` and `|s|`. Both readings are by hand.
3. Theorem A and Theorem B of the reentry leaf are hand proofs there (their hand joins 1 to 3).
   They are used here as read. Their float run is evidence only.
4. Sections 3 to 5 below are hand proofs. The program checks only the arithmetic, the
   reflection symmetry of the force law, and the divergent sum of a constant bound.
5. The float runs in sections 4 and 5 are **evidence, not proof**.

Program: `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.totum.py`.

## 1. The statement as given, and what is wrong with it

> There are `C, c, p > 0`, depending only on masses, `d`, `S`, such that for the trip map
> `|u_{n+1} - u_n| <= C R_n^{-3}` and `c R_n^{-p} <= |u_{n+1} - u_n|` (R_n the apocentre).

Four defects.

1. **The upper bound is controlled by the section, not the apocentre.** On an excursion from
   `R = S` the energy change is of order `S^{-3}` and does not decay with the turn radius
   `R_n` (sections 3 and 5). So `C R_n^{-3}` with `R_n` the apocentre is false for fixed `S`.
   The true form is `C S^{-3}`, uniform in `R_n`. The `R^{-3}` law holds for the part of the
   excursion above radius `rho`: the bound is `C rho^{-3}` (section 3).
2. **The spin and eccentricity drifts have exponent 3/2, not 3.** Only the energy has 3. The
   margin of the pericentre (`J`) needs the spin, so the margin loss is `S^{-3/2}`, and that
   is sharp (section 4).
3. **The lower bound is false per trip.** There are admitted excursions with exactly zero
   net drift (section 5). Note 109 does not say otherwise (section 6).
4. **The full trip map is not covered.** The compact phase has no small parameter (section 7).

## 2. Setting (from the reentry leaf)

`G = 1`. Pair `(i, j)`, third body `k`. `kappa = m_i + m_j`, `mu = m_k`, `M0 = kappa + mu`,
`alpha = m_j/kappa`, `beta = m_i/kappa`. Jacobi: `q = x_j - x_i`, `u = q'`, `r = |q|`,
`Y = x_k - centre`, `R = |Y|`, `g(w) = w/|w|^3`:

    q'' = -kappa q/r^3 + F,    F = mu [g(Y - beta q) - g(Y + alpha q)] = grad_q W,
    Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)].

`I = |u|^2/2 - kappa/r`, `s = q x u`, `A = u x s/kappa - q/r`, `e = |A|`. The exact identity:
`I' = d/dt W2 - grad_Y W2 . Y'` with `W2 = W - W(0, Y)`. Total angular momentum `J_tot`
is conserved, so `H_B = (|J_tot| + m_red sqrt(2 kappa a0))/mu_o` is the same for every trip of
one orbit. Data B and the conditions (a) to (d) on `S` are those of Theorem A of the
reentry leaf. `S_0(B)` is the least `S` meeting them.

## 3. The corrected upper bound (K1-up)

**Statement K1-up.** Let a launch at `R = S >= S_0(B)` satisfy Theorem A. Let the excursion run
until the first return to `R = S`. For `rho >= S` let `J_rho = {t : R(t) >= rho}`.

1. `R'' < 0` on the excursion, so `J_rho` is one interval (a single peak, reentry leaf section 3).
2. For all `t, t'` in `J_rho`:

       |I(t) - I(t')| <= 2 DI(rho),   DI(rho) = mu a0^2 rho^{-3} (2304 + 16384 H_B M0^{-1/2} rho^{-1/2}),
       |A(t) - A(t')| <= 2 De(rho),   De(rho) = (4096 sqrt2 / 3) mu a0^{3/2} (kappa M0)^{-1/2} rho^{-3/2}.

3. The constants depend on `(masses, a0, e0, H_B)` only. They do **not** depend on the peak `M`
   (the turn radius) or on the trip index. The bound holds at **every** time of `J_rho`, not
   only at its ends.
4. For `rho = S` this is the drift lemma DR of `s1-escape` with `gamma = 3/2` for `A` and
   `gamma = 3` for `I`. In particular `5/2` is not what the true flow gives for `A`, and 3
   is not what it gives for the spin.

*Proof (hand join).* Theorem A gives the box (B1) to (B3) on the whole excursion, with
`r <= r+ = 4 a0`, `theta >= 1/2`, `gamma >= M0/2`. Repeat its drift estimates on `J_rho`
instead of `[0, T]`.

* **The radial speed.** On each leg `phi = R'^2/2 - gamma/R` is monotone (falls while `R' > 0`,
  rises while `R' < 0`). So `|R'| >= sqrt(2 gamma (1/R - 1/M))` with `M` the peak. Hence
  `L_rho := int_{J_rho} R^{-3} dt <= (16/(3 sqrt(M0))) rho^{-3/2}`. The substitution is
  `R = M sin^2`. It is the one of the reentry leaf. The bound does not contain `M`.
* **Boundary terms.** `|W2| <= mu r^2/(theta R)^3 <= 128 mu a0^2 rho^{-3}` at both ends of `J_rho`
  (with `theta = 1/2`, `r+ = 4a0`: `mu 16 a0^2 8 = 128 mu a0^2`). Two ends: 256.
* **Integral term.** `|grad_Y W2| <= 12 mu r^2/(theta R)^4`, `|Y'| <= |R'| + h/R`, and
  `int_{J_rho} R^{-4}|R'| dt = 2 int_rho^M R^{-4} dR <= (2/3) rho^{-3}`. Also
  `h int R^{-5} dt <= H_B rho^{-2} L_rho`. With `12 r+^2 theta^{-4} = 3072 a0^2` this adds
  `2048 mu a0^2 rho^{-3} + 16384 mu a0^2 H_B M0^{-1/2} rho^{-7/2}`.
* **Sum.** `256 + 2048 = 2304`. This matches the constant in the reentry leaf. (Checked in the program.)
* **`A`.** `|A'| <= 2 sqrt(2 kappa r)|F|/kappa` and `|F| <= 2 mu r/(theta R)^3` give
  `|A(t) - A(t')| <= 4 mu sqrt(2/kappa) r+^{3/2} theta^{-3} L_rho`, which is `De(rho)`.
  With `4 * 8 * 8 * 16/3 = 4096/3` the constant matches. (Checked.) QED, as a hand join.

The bounds for `rho = S` and for the whole excursion are the ones the reentry leaf has. The
new content is the form on `J_rho` with the `rho` freely above `S`. It uses only that the
estimates are integrals over `R >= rho`, and that the box of Theorem A holds on all of the trip.

**Consequence for the exponent R^{-3}.** If the observer wants a bound by `R^{-3}`, then `R` is
the **lower** end of the stretch observed, `rho`, not the apocentre.

**What the margin loses.** By `s1-escape`, section 3, the margin `J` of the pericentre test
loses `Loss = 2 s_max ds + kappa d^2 da / a_lo^2`. Here `da` is of order `DI` (so `S^{-3}`) and `ds`
is of order `De` (so `S^{-3/2}`). So `Loss = O(S^{-3/2})` and the spin term governs. This is
the pointwise drift, over the whole excursion, with the true exponent 3/2.
(Passing from `(I, e)` to `(a, |s|)` is by `|s|^2 = kappa a (1 - e^2)`, hand.)

## 4. The loss `S^{-3/2}` does not decay with the turn radius (K1-sharp)

Theorem B of the reentry leaf has `M ~ 2S`. Its proof extends to every turn radius.

**Claim.** In Theorem B's family with the radial launch speed changed to
`R'(0)^2 = 2 Gamma (1/S - 1/B)`, any `B >= 2S` (with `1/S - 1/B` bounded below as in its section 7), one has

    L = int R^{-3} dt >= S^{-3/2} / (4 sqrt(2 Gamma)),

so the pericentre falls by at least `c' S^{-3/2}` with `c' = 9 sqrt2/40 * mu a0^2 e0 |s0|/(kappa sqrt Gamma)`
(half of the full coefficient `(18/5)/(4 sqrt2)`), independent of `B`.

*Proof (hand).* Outward leg: `R'` falls and `R' <= R'(0) <= sqrt(2 Gamma/S)`, so the time spent
in `[S, 2S]` is at least `S^{3/2}/sqrt(2 Gamma)`. Inward leg: `psi = R'^2/2 - Gamma/R` is
non-increasing on it (Lemma L), so `R'^2 <= 2 Gamma/S` on `[S, 2S]`, and the same time. On
`[S, 2S]` `R^{-3} >= (2S)^{-3}`. So `L >= 2 (2S)^{-3} S^{3/2}/sqrt(2 Gamma) = S^{-3/2}/(4 sqrt(2 Gamma))`.
The rest of Theorem B uses `L` only through its steps 4 and 5, and the bound
`|N - N0| = O(S^{-2})` of its step 3, which is uniform in `M` (it uses `int R^{-2} dt`
and `h`). So it carries over. Constants in step 7 change; the arithmetic of the two
coefficients is checked in the program. This is a hand join, as the reentry leaf's own hand
joins 2 and 3 are hand joins. QED.

So K1-up is sharp in `S` for the spin side, **uniformly in the turn radius**. A bound
`C R_n^{-q}` with any `q > 0` and `R_n = M` is false for the spin and for the margin.

For the energy side, the claim needs one more fact (named sorry `energy_drift_not_decaying`):
`|I_ret - I_launch| >= c S^{-3}` for a sequence of turn radii `M_k -> infinity`. The argument is
by the exact identity. The leading part of `I_ret - I_launch` is the boundary term

    W2(ret) - W2(launch) = (mu/(2 S^3)) [ (3 (q.N)^2 - r^2)(ret) - (3 (q.N)^2 - r^2)(launch) ].

The mean (inner-averaged) parts of the integral term cancel between the outward and the
inward leg, up to a relative `S^{-3/2}`. The inner phase at the return is
`phase(launch) + n T(M)` with `T(M) ~ pi M^{3/2}/sqrt(2 gamma)`, which is unlocked from the launch
phase as `M` varies. So the boundary difference is non-zero for a set of `M` of positive density.
This is a sketch. The averaging step is the lemma AV of the reentry leaf and is not redone.

**Float evidence (not proof).** DOP853, rtol 1e-12, masses `m_i, m_j, m_k = 1, 0.6, 1`,
`a0 = 1`, `e0 = 1/2`, `S = 30`, radial launch, `B` the turn radius from the launch speed.
The scratch script is `/tmp/claude-1000/s/537481961806/scratchpad/k1/run.py`; it is not kept.
`(I_ret - I_launch) S^3` for two inner phases at launch (0 and 1 rad):

| B | phase 0 | phase 1 |
| --- | --- | --- |
| 90 (= 3S) | -0.502 | -0.084 |
| 300 (= 10S) | +1.466 | +1.296 |
| 900 (= 30S) | +1.272 | +0.040 |

A decay like `B^{-3}` would have made the later rows tiny (about 1e-3 or less). The values
are of order one and change sign with the phase, as the boundary-term picture predicts. The row
B = 3000 did not finish.

## 5. The lower bound is false per trip

**Claim (exact zero).** Planar motion. Let the state at an apocentre `t_a` of an excursion be
collinear and perpendicular to the velocities:

    Y = (R_a, 0),  V = (0, V_y);   q = (q_1, 0),  u = (0, u_2).

Then the whole excursion is time-symmetric, `I(t_a + tau) = I(t_a - tau)`, `|s|`, `|A|` and
`R` too, and so the launch and the return have `I_ret - I_launch = 0`, `|s|_ret = |s|_launch`,
`|A|_ret = |A|_launch`. All the margins of K1 return exactly.

*Proof.* Let `Sigma = diag(1, -1)` act on every position and velocity. The force law is
invariant: `|Sigma w| = |w|`, so `g(Sigma w) = Sigma g(w)`, so
`a(Sigma x) = Sigma a(x)`. (Checked on rational points in the program, with the norms shared.)
If `x(t)` solves the equations, so does `x~(t) = (Sigma x(-t), -Sigma v(-t))`. The data above
is a fixed point of `(x, v) -> (Sigma x, -Sigma v)` (checked in the program). By uniqueness
`x~ = x`. All the scalars `I, |s|, |A|, R` are invariant under `(x, v) -> (Sigma x, -Sigma v)`
(`s = q x u -> (Sigma q) x (-Sigma u) = q x u`). QED.

**Existence of an admitted member (join J-sym).** The data must also give an orbit that
descends, backward in time, from `R_a` to `R = S` with the pair intact, `S >= S_0(B)`. Take `q_1 = a0 (1 + e0)`,
`u_2 = sqrt(kappa (1 - e0)/(a0 (1 + e0)))` (pair at apocentre) and `V_y` small so the outer
periapsis is below `S`. The bootstrap of Theorem A, run from the apocentre in reversed time,
gives the box. I did not write that out. It is a named sorry (`symmetric_excursion_exists`).

**Float evidence.** `S = 30`, `R_a = 300`, `a0 = 1`, `e0 = 1/2`, `V_y = 0.02`, DOP853 rtol 1e-12. Forward
and backward runs hit `R = 30` at the same time 3642.351 and give
`(I_fwd - I_back) S^3 = 0.0` (to double precision), `I = -0.79996` at both, `|s| = 1.0973` at both.

**Consequence.** Take the symmetric family. Perturb the inner phase at the apocentre: the drift
`d(phi)` is smooth and vanishes at `phi = 0`. So no bound `|d| >= c R^{-p}` can hold on an open
set of admitted launches, because a continuous `d` with a zero cannot be bounded below near it.
The lower bound that `m1o-no-summable-shortcut` takes per trip is false for the true flow.

## 6. Notes 105 to 109 and the join in m1o-no-summable-shortcut

Note 109, statement (1): **each pair** has `max |eps(t2) - eps(t1)| >= c/R^p` with both times
from a **fixed finite grid in the next unit of time**. That is a lower bound on the oscillation
over a short window. It is not a lower bound on the net change over a trip. The two are
independent: an oscillation of size `R^{-3}` over a window, with equal values at the two ends of
a trip, is allowed. Section 5 shows it happens.

Effect on `m1o-no-summable-shortcut`:

* Its theorem (section 2) stays true. The class `A(R, c, p, C)` is only narrowed by the lower
  bound. Drop it: the class gets larger, the divergent member is still in it. So the
  conclusion "no argument that uses only the per-trip upper bound closes M1" is stronger, not weaker.
* Its model of the sequence is wrong in one way. It takes `|d_n| <= C R_n^{-3}` with `R_n -> infinity`
  and then asks whether `sum R_n^{-3}` is finite. The true bound is `C S^{-3}`, constant in `n`
  (section 3), whose sum is infinite for any `R_n`. So for the true flow the summability route
  is closed **before** any growth rate enters. (Check: sum of a constant diverges, in the program.)
  This says the available bound has no decay. It does not say the true drift has none. The
  true net drift over many trips may be smaller, by cancellation of the boundary terms. That
  is the open question.
* "Taken per trip" for note 109 is a join that does not hold. This file marks it.

## 7. The full trip map: the compact phase

`F` is the excursion followed by the passage inside `R < S` to the next outward crossing.
In that passage the third body is within `S` of the pair. The tide is not small. The
reentry leaf (section 8) says the same: "No estimate of this lemma reaches that state."
The energy exchange there is a function of the re-entry box. It is not small by any power
of `R_n`, and a bound `C R_n^{-3}` for `u_{n+1} - u_n` is not available from the excursion.

What the box does give: at the inward crossing, `|I - I0| <= DI(S)`, `|A - A0| <= De(S)`,
`h <= H_B`, the speed `R'` is fixed up to `O(S^{-3})` by the total energy, the same pair is
nearest. So the re-entry state is within `S^{-3/2}` of the one that Kepler outer motion
and the launch data predict. S2 must carry this through the compact phase
(`the_compact_phase_changes_the_margin` in the program, a named sorry).

**One regime where the trip is the excursion.** If the outer pericentre exceeds `S_0(B)`
throughout (the high angular momentum regime of subtree H, which is handled elsewhere), the
third body never enters `R < S_0`. Then a whole outer revolution is one excursion, and
K1-up gives `|I_next - I| <= 2 DI(R_min)`, where `R_min` is the outer pericentre radius, again
not the apocentre. This is a pointer, not a claim about H.

## 8. What is shown, and the corrected lemma

**Corrected lemma K1 (proved-conditional).** Let `S >= S_0(B)`.

* (K1-up) for every `rho >= S`, on `J_rho`: `|I - I'| <= 2 DI(rho) = O(rho^{-3})`,
  `|A - A'| <= 2 De(rho) = O(rho^{-3/2})`, constants uniform in the turn radius and in `n`.
  Hence the margin `J` loses at most `C_J rho^{-3/2}`.
* (K1-sharp) the exponent 3/2 for the spin and eccentricity is attained, for a family with
  any `B >= 2S`. The exponent 3 for the energy is expected sharp, with one sorry.
* (K1-zero) the net drift of an excursion can be exactly zero. So no `c R^{-p}` per trip.
* (K1-trip) nothing here bounds the compact phase.

**Hand joins and named sorries** (all in the program):

1. `sub_excursion_drift_bounds` : section 3, the repeat of Theorem A on `J_rho`.
2. `loss_lower_bound_uniform_in_turn_radius` : section 4, the carry of Theorem B.
3. `energy_drift_not_decaying` : section 4, the averaging sketch.
4. `symmetric_excursion_exists` : section 5, the backward bootstrap.
5. `the_compact_phase_changes_the_margin` : section 7.

**Sublemmas left, each strictly smaller:**

* Prove 3 above (needs lemma AV with explicit constants, which the reentry leaf does not give).
* Prove 4 above (reversed-time Theorem A).
* A bound for the **net** drift over many consecutive excursions that uses the boundary-term
  structure `W2(ret) - W2(launch)` instead of the absolute bound. This is the replacement for
  the abstract class `A` of `m1o-no-summable-shortcut`, and is the only form in which an
  estimate on `I` can help M1 (the individual drifts do not decay, so a sum of their sizes cannot).
* S2: the compact phase with a margin.

Nothing in the proofs depends on the float rows.
