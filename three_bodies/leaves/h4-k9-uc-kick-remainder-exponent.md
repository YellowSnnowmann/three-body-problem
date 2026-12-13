# h4-k9-uc-kick-remainder-exponent: the two-sided kick bound, decoupled from the tracking remainder

Lemma `h4-k9-uc-kick-remainder-exponent` (serves core k9-uc, kind new-math, tractability 2/5).
Program: [h4-k9-uc-kick-remainder-exponent.chem.py](h4-k9-uc-kick-remainder-exponent.chem.py)
(13 theorems, 4 `sorry`; `uv run chemlean` says "not finished (13 theorems; resting 4 on sorry,
9 on assumptions)"; `--sorries` lists the four, sec 9).

**Status: reduced.** The lemma is **not proved and not refuted**. What this (fifth) pass adds is
one correction of the fourth pass's reading, one rigorous decoupling theorem, and a pinning of the
obstruction to one explicitly defined quantity, with two independent routes to it. Nothing here
closes the lemma; `strict_closed = false`. The changes:

1. **Correction (sec 0, 3): clause (b) is strictly weaker than clause (a), and the fourth pass
   conflated them.** The fourth pass wrote "both clauses of the lemma are the single uniform
   absolute remainder `o(A_1)`" and "clause (b) is not independent of (a)". That is too strong.
   Clause (a) needs `sup_phi |R| = o(A_1)` (`eta = 0`); clause (b) needs only a **finite ratio**
   `eta = limsup_P sup_phi |R| / A_1 < 1/(2 rho)`, i.e. the remainder may be the *same exponential
   order* as `A_1` with a bounded coefficient. A fixed ratio `eta = 1/(4 rho)` gives clause (b)
   (constant `1/(4 rho)`) while `eta` is bounded away from `0`, so clause (a) fails: the clauses
   are genuinely separate. This is the correction that matters to the parent (sec 7).
2. **New rigorous content (sec 3): the exact criterion and the two-phase form.** Clause (b) with a
   uniform constant holds **iff** `liminf_P M(P)/A_1 > 0`, `M(P) = sup_phi |delta(B)|`; it is
   implied by the ratio bound `RATIO(eta)`, `eta < 1/(2 rho)`, and by the weaker two-phase bound
   `|R(3 pi/2) - R(pi/2)| <= 2(1/rho - c) A_1`, which looks at the remainder at two phases only.
   All checked in chemlean.
3. **New: the obstruction is one scalar, reachable by two routes (sec 5).** Route (D) the Duhamel
   coupling series; route (P) the pinch/steepest-descent residue of the double integral `T_2` at
   the outer saddle. Both name the same number: the remainder coefficient ratio
   `kappa = limsup_P sup_phi |R| / A_1` at the outer exponent. `kappa = 0` is clause (a); the
   parent needs only `kappa < 1/(2 rho)` (sec 7).
4. **Repair pass (after the independent verdict).** The program's `Gamma`-recurrence step had the
   two signs flipped (`Gamma(-1/2) = +2 Gamma(1/2)` instead of `-2`): the conclusion was right but
   the hypotheses were false of the `Gamma` values. Fixed to the true recurrence, with a matching
   example. The program's join list now matches the markdown (J1 `rho = gamma/(K nu)`, J6
   fall-tracking, sources separate). The coefficient-ratio assumption behind any "`kappa > 0` at
   fixed coupling" reading, and the partial-cancellation robustness of the dichotomy, are now
   stated explicitly (sec 4, 5; C6). No claim was weakened or widened.

What is **kept** from the fourth pass, unchanged and correct: the exact exponent and prefactor
(sec 1), the `J_+` asymptotics with the half-residue term and its `O(x^(-1/2))` rate (sec 2), the
apocentre-tide removal in the kick regime (sec 4), the coupling order count (sec 4), and the two
corrections to `r3-k9-uc-uc-kick-formula-and-sign` (`J_+` rate; `Y_1 ~ -3e`). What is **withdrawn**
from the fourth pass: the claims "both clauses reduce to `(Rem)`" and "clause (b) is not independent
of `(a)`", and the over-reading "at `gamma = 1` a remainder comparable to `A_1` erases it" (only a
remainder above the *threshold* `A_1/(2 rho)` erases it; a smaller same-order remainder does not).

## 0. The lemma, its two clauses, and the central correction

The claim has two clauses, uniformly in the phases `(l0, varpi)` and at fixed coupling
`gamma = m3/(m1+m2)`:

* **(a) Tracking.** `delta(B)(phi) = -(1/rho) A_1 sin(phi) + R(phi)`, `phi = l0 + 2 varpi`, with
  `sup_phi |R(phi)| = o(A_1)` as `P -> infinity`, and
  `A_1 = gamma a^2 |Y_1(e)| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4) exp(-n P^(3/2)/(3 sqrt K))`.
* **(b) Two-sided lower bound.** `|delta(B)(phi)| >= c A_1` on a set of phases of positive measure,
  with `c > 0` and the exponent explicit.

Two readings fix the statement. First, the remainder is **absolute, not per-phase relative**:
`sin(phi)` vanishes at `phi = 0, pi`, so the only well-posed reading of (a) is the sup statement
above. Second, the coupling is **not small here**: at the repository masses `(3/4, 1/4, 1)`,
`gamma = 1`, `K = 1 + gamma = 2`, `nu = 3/16`, and `rho = gamma/(K nu) = 8/3`, so
`1/(2 rho) = 3/16`.

**The correction.** Clause (b) does **not** reduce to clause (a). Writing `eta := limsup_P
(sup_phi |R|)/A_1`, the two clauses are:

* clause (a): `eta = 0`;
* clause (b): implied by `eta < 1/(2 rho)` (sec 3), a **strictly weaker** requirement.

`(a) => (b)` (since `o(A_1)` implies any finite ratio), but `(b) => (a)` is **false**: a fixed
ratio `eta = 1/(4 rho) in (0, 1/(2 rho))` gives clause (b) with `c = 1/(4 rho)` while `eta` stays
bounded away from `0`, so clause (a) fails (sec 3, program
`clause_b_holds_but_clause_a_fails_at_a_fixed_ratio`). The fourth pass's "both clauses reduce to
the same remainder" is therefore corrected: they reduce to the same *object* `R`, but to different
*bounds* on it, and clause (b) is the weaker one.

## 1. The exact exponent and prefactor (kept, join J2)

The first-order energy change of the inner pair comes from the quadrupole tide
`Phi = -(gamma/4) r^2 R^-3 [1 + 3 cos(2 theta - 2 Theta)]`. With `d eps/dt = d_t Phi - d Phi/dt`
and the total-derivative term `O(gamma r^2/R^3)` between apocentres,

    delta(eps) = -(3 gamma/4) Re int r^2 e^(2 i theta) d_t g dt,   g = R^-3 e^(-2 i Theta).

Writing `r^2 e^(2 i theta) = a^2 e^(2 i varpi) sum_k Y_k e^(i k l)`, `l = l0 + n t`, and
integrating by parts, only `k = 1` matters for prograde motion. On the near-parabola
`e^(i Theta) = ((1 + i eta)/(1 - i eta))^sigma`, `sigma = +1` prograde, so

    G(n) = tau r_p^-3 J_+(n tau),   J_+(x) = int e^(i x (eta + eta^3/3)) (1 + i eta)^(-4) d eta,

and `delta(eps) = -(3 gamma/4) a^2 Y_1 n G(n) sin(l0 + 2 varpi)`. With `Y_1(e) < 0` (sec 9),
`delta(eps) = +A_1 sin(phi)`; by `rho delta(B) = -delta(eps)`, `delta(B) = -(A_1/rho) sin(phi)`.
The prefactor algebra is the chain `A0^4 K^5 = 4 n^6 P^3`, re-checked as
`exponent_is_n_P_three_halves_over_three_root_K`; the exponent is `(2 tau/3) n =
n P^(3/2)/(3 sqrt K)` when `tau^2 K = 2 r^3`, `r = P/2`. Retrograde replaces `|Y_1|` by
`|Y_{-1}|` by the mirror `(sigma, k) -> (-sigma, -k)`; the exponent is the same.

## 2. The first-order integral `J_+` and its rate (kept, join J3)

The saddle of `s(eta) = eta + eta^3/3` is `eta = +- i`, and the pole of `(1 + i eta)^(-4)` is at
`eta = i`, the same point. That coincidence is the whole content of the exponent: the nearest
complex singularity is the saddle, at imaginary time `(2/3) tau`.

**Theorem 1 (kept; modulo join J3).** As `x -> +infinity`,

    J_+(x) = (4 sqrt(pi)/3) x^(3/2) e^(-2x/3) - (pi/3) x e^(-2x/3) + O(x^(1/2) e^(-2x/3)).

The leading constant is `Gamma(-3/2) = (4/3) sqrt(pi)` (program
`gamma_recurrence_gives_the_leading_constant`); the half-residue term has relative order
`sqrt(pi)/4` (program `half_residue_ratio_is_root_pi_over_four`); the remainder is
`O(x^(-1/2) e^(-2x/3))`, i.e. relative `O(x^(-1/2))`. **Correction kept:** the r3 leaf states the
remainder as `O(1/x)`; the truth is `O(x^(-1/2))`. The leading constant and exponent are
unaffected, so the lemma's `(1 + o(1))` still holds, but the stated error order was wrong by
`x^(1/2)`.

## 3. Clause (b) from a ratio bound, and the separation (new, proved)

Let `M(P) = sup_phi |delta(B)(phi)|`. The set of extremal phases is where `|sin(phi)| = 1`; at
`phi = 3 pi/2` the kick is `Dp = A_1/rho + R(3 pi/2)` and at `phi = pi/2` it is
`Dm = -A_1/rho + R(pi/2)`.

**Theorem 2 (ratio criterion; proved).** Suppose `sup_phi |R| <= eta A_1` with `A_1 > 0`,
`rho > 0`, `2 rho eta < 1`. Then on the set `M_{1/2} = {|sin(phi)| >= 1/2}`, which has measure
`2/3` of the period, `|delta(B)| >= (1/(2 rho) - eta) A_1 > 0`. So clause (b) holds with
`c = 1/(2 rho) - eta` from a **ratio** bound, `eta > 0` allowed. Programs
`ratio_criterion_positive_sign`, `ratio_criterion_negative_sign`.

*Proof.* On `s := sin(phi) >= 1/2`, `delta = -(A_1/rho) s + R <= -(A_1/(2 rho)) + eta A_1 =
-A_1(1/(2 rho) - eta) < 0`, so `|delta| >= (1/(2 rho) - eta) A_1`; the case `s <= -1/2` is the
mirror. `M_{1/2}` is an arc of length `2 pi/3 > 0`. ∎

**Theorem 3 (two-phase criterion; proved).** `M(P) >= max(|Dp|, |Dm|) >= A_1/rho -
(1/2)|R(3 pi/2) - R(pi/2)|`. So clause (b) with constant `c` holds as soon as the remainder
difference at the two extremal phases obeys `|R(3 pi/2) - R(pi/2)| <= 2(1/rho - c) A_1` — a
condition on `R` at **two phases**, strictly weaker than a sup bound. Program
`two_phase_criterion`.

*Proof.* `max(|Dp|, |Dm|) >= |Dp - Dm|/2 = |2 A_1/rho + R(3 pi/2) - R(pi/2)|/2 >= A_1/rho -
|R(3 pi/2) - R(pi/2)|/2`, using `|x - y| <= |x| + |y| <= 2 max(|x|, |y|)` and the reverse triangle
inequality. ∎

**Theorem 4 (the exact criterion; proved given continuity in `phi`).** If `phi -> delta(B)(phi)`
is continuous, then clause (b) with a uniform constant holds **iff** `liminf_P M(P)/A_1 > 0`.
*Proof.* (Clause (b) implies the limit.) If a positive-measure set carries `|delta| >= c A_1` then
`M(P) >= c A_1`, so `liminf_P M(P)/A_1 >= c > 0`. (The limit implies clause (b).) Let
`liminf_P M(P)/A_1 = 2c' > 0`. Then for all large `P`, `M(P) >= c' A_1`; `|delta|` attains its
maximum `M(P)` at some `phi*`, and by continuity `|delta| >= c' A_1` on a neighbourhood of `phi*`,
of positive measure. ∎ (Continuity in `phi` is join J5; it is the only outside input.)

**Theorem 5 (separation; proved).** A fixed ratio `eta = 1/(4 rho)` satisfies `0 < eta < 1/(2 rho)`.
Take `R(phi) = eta A_1` (phase-independent). Then `sup|R|/A_1 = eta` is bounded away from `0`, so
clause (a) fails; and by Theorem 2 clause (b) holds with `c = 1/(2 rho) - 1/(4 rho) = 1/(4 rho) > 0`.
So clause (b) does not imply clause (a), and the two clauses are not the same statement. Program
`clause_b_holds_but_clause_a_fails_at_a_fixed_ratio`.

The fourth pass's "a remainder comparable to `A_1` erases the lower bound" is corrected: only a
remainder **above the threshold** `A_1/(2 rho)` erases it. A same-order remainder with a small
coefficient — say `0.05 A_1` — leaves clause (b) intact with `c = 1/(2 rho) - 0.05`, still positive.
So the escape route of the parent is not erased by a same-order second order in general; it is
erased only if the second-order coefficient exceeds roughly `1/(2 rho) = 3/16` at the repository
masses.

## 4. The apocentre tide and the coupling order count (kept, proved)

**Apocentre tide.** The energy change between apocentres carries the algebraic tide terms
`O(gamma r^2/R^3) = O(S^-3)`. In the regime where the kick is used, `A_1 >= c/S` (the kick beats
the binding `rho |B| ~ c/S`), so the relative size `C/(A_1 S^3) <= C/(c S^2) = o(1)`: the algebraic
tide is `o(A_1)` there. Program `tidal_at_apocentre_is_below_the_kick_in_the_kick_regime`. This
removes one algebraic competitor; it does not touch `R`.

**Order count.** Model the energy exchange as `X = a1 gamma + a2 gamma^2` with `1 <= a1, a2 <= 4`
and `0 < gamma <= 1`. The relative remainder `(a2/a1) gamma` lies in `[gamma/4, 4 gamma]`, bounded
away from `0` at fixed `gamma` and `Theta(1)` at `gamma = 1`. So a second-order term at the **same
exponent** gives a remainder `Theta(gamma A_1)`, i.e. `eta = Theta(gamma) > 0`: clause (a) fails at
fixed coupling, while clause (b) survives whenever `eta < 1/(2 rho)`. Program
`second_order_relative_size_is_the_coupling`. **The bounds `1 <= a1, a2 <= 4` are an assumption,
not proved:** they say that the algebraic coefficient ratio `a2/a1` is `Theta(1)` on the whole
eccentricity range `[e0, 1-e0]`. Together with the inner-singularity cancellation (sec 5, sorry 1)
this is one of the **two unproven steps** behind the reading "`kappa > 0` at fixed coupling"; the
scalar implication below is conditional on it. This is the quantitative form of the obstruction:
the question is not "is the remainder `o(A_1)`" but "is the coefficient ratio below `1/(2 rho)`".

## 5. The obstruction is one scalar, reachable by two routes

Write the exact coupling expansion of the energy change (Duhamel, joins J4):

    delta(B) = -(1/rho)(gamma T_1 + gamma^2 T_2 + gamma^3 T_3 + ...),   T_1 = int {E,h}(z_0) dt,
    T_2 = int d{E,h}(z_0(t)) . z_1(t) dt,   z_1 = int_{-inf}^t DPhi_0(t,s) X_1(z_0(s)) ds.

`T_1` is the first-order term of sec 1 (its amplitude is `A_1/gamma`). Define the **scalar**

    kappa := limsup_P ( sup_phi |R(phi)| ) / A_1      (the whole-remainder coefficient ratio).

Then `kappa = eta` of sec 0, `kappa = gamma ( |T_2 + gamma T_3 + ...| / |T_1| )`, and, when the
second order dominates, `kappa = gamma |T_2|/|T_1| (1 + O(gamma))`. So

* clause (a) holds **iff** `kappa = 0` (all second- and higher-order terms are `o(A_1)`);
* clause (b) holds **if** `kappa < 1/(2 rho)` (Theorem 2, with `eta = kappa`).

Two independent routes define and bound `kappa`:

* **(D) Duhamel.** `T_2` is the first-order response integral above. Its integrand carries the
  outer kernel `R^-3 e^{-2 i Theta}` directly (through `d{E,h}` and `X_1`), singular at the outer
  saddle `Im t = (2/3) tau`, and the inner Kepler-collision response (through `DPhi_0`), singular
  at `Im t = O(1)`. Whether the inner singularities cancel in the averaged term (Neishtadt
  averaging) and whether the outer residue survives decide `kappa`. Named `sorry`
  `real_orbit_kick_remainder_with_exact_exponent` is the statement `kappa = 0`; its negation is the
  hypothesis that makes clause (a) fail at fixed coupling.

* **(P) Pinch / steepest descent.** `T_2` is a double integral over `s <= t` with the outer saddle
  singularity present in both variables. Its exponential rate is set by the **pinch** of the two
  singularities. If the pinch sum is `2 (2/3)`, the rate is `(4/3) n tau` and `T_2 = o(T_1)`
  (`kappa = 0`, clause (a) true); if it is `(2/3)`, the rate equals the first order and
  `kappa = Theta(gamma)` (clause (a) false at fixed `gamma`). The rate is the residue of the outer
  kernel in the double integral — a concrete computation. Named `sorry`
  `second_order_outer_exponent_pinch_rate`.

Route (P) is the genuinely new reduction: it replaces the abstract "exact-constant splitting" of
the fourth pass by a specific computable exponent. Neither route is executed here. The two routes
agree on the definition of `kappa`; they differ only in how one would evaluate it, so a proof on
either closes the same gap.

**Partial cancellation does not rescue clause (a).** Route (D) asks whether the inner singularities
cancel; but the question is not all-or-nothing. If they cancel only partially, the uncancelled inner
contribution has rate `e^{-O(1)}` (the inner Kepler-collision singularity sits at `Im t = O(1)`,
bounded away from the outer saddle `(2/3) tau`, which grows with `P`). Relative to
`A_1 = O(e^{-n P^(3/2)/(3 sqrt K)})` that is `e^{+n P^(3/2)/(3 sqrt K) - O(n)}`, which diverges, so
the leading term would not be `-(1/rho) A_1 sin(phi)` and clause (a) fails. Full cancellation
leaves the outer residue, i.e. `Theta(gamma A_1)` by the order count (sec 4), which also makes
clause (a) fail (but not clause (b)). So a partial-cancellation case can only change the
coefficient `kappa`; it cannot make clause (a) true. This is a hand argument, not machine-checked;
the cancellation itself is sorry 1.

## 6. The circular inner pair (kept open)

For `e = 0`, `Y_1(0) = 0`, so `A_1 = 0` and clause (a)'s formula is empty; the leading kick is
second order in the tide, with amplitude proportional to the induced eccentricity times the outer
kernel. Float evidence (r3 leaf sec 8: rate `0.95` per unit `r_p^(3/2)`, against the first-order
`k = 1` rate `0.943` and the `k = 2` rate `1.886`) gives the outer rate, but a float run is
evidence, not proof. Whether the induced-eccentricity rate is algebraic (the reading) or
exponentially small is open, and the phase is not derived. Named `sorry`
`second_order_circular_amplitude_rate`. This is a **degenerate case of `U_c`** in the core list; it
is not closed.

## 7. What is decidable, and what the parent may use

The parent (`r3-k9-uc-uc-escape-open-set-and-refutation`, route `(R1)` of
`h4-k9-uc-exit-trapping-or-return`) consumes a **quantitative kick lower bound** — clause (b). By
sec 3 it needs only `RATIO(eta)` with `eta = kappa < 1/(2 rho)`; at the
repository masses `1/(2 rho) = 3/16`. So the escape open set is **not** conditional on the full
`o(A_1)` remainder of clause (a); it is conditional on the weaker statement "the same-exponent
second-order coefficient is below `3/16` of the first." The fourth pass's statement that route
`(R1)` is "conditional on the coupling threshold, itself unproven" is right about the
conditionality but demands more than is needed: it asks for the vanishing of the remainder
(`kappa = 0`), whereas the ratio bound `kappa < 1/(2 rho)` suffices. The parent must record this
weaker threshold.

Clause (a) itself, if false at fixed coupling (`kappa > 0`), does **not** by itself refute
`(R-bound)`: the refutation runs through clause (b), which survives `kappa > 0` up to the
threshold. So the honest status of the parent is: `(R-bound)` on `U_c-mid` fails if a case-1 launch
with the escape hypothesis exists, and the analytic route to such a launch needs only
`kappa < 1/(2 rho)` plus an effective `P0(mu, S, sense)`.

## 8. Corrections carried

* **C1 (new, this pass).** Clause (b) is strictly weaker than clause (a); the fourth pass's "both
  clauses reduce to the same remainder" is corrected (sec 0, 3, 7). Consequence: the parent's
  threshold is `kappa < 1/(2 rho)`, not `kappa = 0`.
* **C2 (kept).** The `J_+` remainder is `O(x^(-1/2) e^(-2x/3))`, not `O(x^(-1))`
  (r3 leaf's `first_order_integral_asymptotics`).
* **C3 (kept).** `Y_1 ~ -3 e`, not `-3 e/2` (r3 leaf sec 5). Float quadrature gives
  `Y_1 = -0.150` at `e = 0.05`; a float run is evidence, not proof.
* **C4 (kept from the fourth pass, retained).** The joint-limit form `4 K_R gamma <= 1` is a
  *conditional* statement on the unproven ratio bound `|R_2| <= K_R gamma A_1`; it is not an
  unconditional theorem. By C1 the right threshold for clause (b) is `kappa < 1/(2 rho)`.
* **C5 (kept).** The float runs at `gamma = 0.01`, `P = 8..12` are neutral on the exponent
  question: they cannot separate an `O(gamma^2)` term (relative `1e-4`) from the algebraic
  multipole and saddle scatter (relative `0.1` to `1`). They are not used as proof anywhere here.
* **C6 (new, this repair pass).** Relation to the sibling `h4-k9-uc-real-kick-noncircular`, which
  treats the same remainder as open ("neither proved nor refuted"). Both leaves leave the lemma
  unproved, so the "not closed" verdicts do not contradict each other. They differ only in that
  this leaf records a *conditional* route to clause (a) failing at fixed coupling (sec 4, 5),
  whereas the sibling stays neutral. Neither route is executed.

## 9. The four `sorry` (`--sorries`)

`uv run chemlean --sorries` lists exactly four. Nothing is hidden under another step.

1. `real_orbit_kick_remainder_with_exact_exponent` (program line 259): **clause (a)** — the
   uniform `o(A_1)` remainder, equivalently `kappa = 0`. Open; the exponentially-small-splitting-
   with-exact-constant problem for the planar Kepler-pair. Not needed for clause (b) (sec 3).
2. `second_order_outer_exponent_pinch_rate` (program line 273): **the pinch rate of `T_2`** — the
   concrete exponent of the double integral at the outer saddle. Open; the new route (P) of sec 5.
3. `first_hansen_coefficient_is_negative` (program line 283): `Y_1 < 0` on `(0,1)`; exact series
   `Y_1 = -3 e + (13/8) e^3 + (5/192) e^5 + ...`. Small; Bessel/residue series sign.
4. `second_order_circular_amplitude_rate` (program line 294): the circular case `e -> 0` (sec 6).
   Open.

`general_theorem.chem.py` was not changed and was not run with `--sorries` here (no file but this
pair was written).

## 10. Joins made by reading, and sources

Joins made by reading (no program checks them):

1. **J1** Units and symbols of note 95 sec 1, as read in `r2-g6b-low-spin-plunge-Uc` and
   `r3-k9-uc-uc-kick-formula-and-sign`: `G(m1+m2) = 1`, `K = 1 + gamma`, `E = eps + rho B - Psi`
   conserved, `P = H^2/K`, outer pericentre `r_p = P/2` on a near-parabola, `rho = gamma/(K nu)`.
   Not re-derived. `gamma = 1`, `rho = 8/3` at the repository masses.
2. **J2** The first-order energy-change integral for the quadrupole tide and the parabola
   parametrisation `R = r_p (1 + eta^2)`, `t = tau (eta + eta^3/3)`, `tau^2 = 2 r_p^3/K`. Hand
   derivation, re-given in sec 1.
3. **J3** The coalescing saddle-pole lemma: the steepest-descent contour for `J_+(x)` passes through
   `eta = i`, a saddle and a simple pole of the integrand (Watson's lemma at a saddle that is a
   pole); the half residue is used. Stated in sec 2, not re-proved. The leading constant
   `Gamma(-3/2) = 4 sqrt(pi)/3` IS checked; the half-residue coefficient `sqrt(pi)/4` is not
   machine-checked.
4. **J4** The Duhamel representation of the orbit correction, the coupling expansion
   `delta(B) = -(1/rho)(gamma T_1 + gamma^2 T_2 + ...)`, and the location of the second-order
   integrand's singularities (outer at `Im t = (2/3) tau`, inner Kepler collision at `Im t = O(1)`).
   Hand derivation, re-given in sec 5. The *cancellation* (or not) of the inner singularities, and
   the outer pinch, are the named `sorry`, not joins.
5. **J5** Continuity of `phi -> delta(B)(phi)` in the collision-free regime, and that `phi` sweeps a
   full turn over the launch family (so `phi = pi/2, 3 pi/2` are admissible phases). Read from
   `r2-g6b-low-spin-plunge-Uc` (the inner-phase rotation sweeps `phi`); used only in Theorem 4.
6. **J6** `r3-k9-uc-uc-fall-tracks-kepler` supplies the real orbit reaching pericentre near `P/2`
   with relative `O(P^-2)` for `P >= 3*10^4`, `S >= P^3`; used as the input curve for `G(n)`, not
   re-derived. The lemma states `S >= P^2`; the mismatch (`S >= P^3` needed) is carried.

Sources and read status:

* **Read**: `LEAF_B.md` sections H, H6, H7; `H-README.md`; `H-ROUND2.md` (k9); `H-ROUND3.md` (k9
  section); `CORE-H-k9-uc.md`; `r3-k9-uc-uc-kick-formula-and-sign.md` in full;
  `r2-g6b-low-spin-plunge-Uc.md` in full; `r3-k9-uc-uc-fall-tracks-kepler.md`;
  `r3-k9-uc-uc-escape-open-set-and-refutation.md` in full; `h4-k9-uc-exit-trapping-or-return.md` in
  full; `h4-k9-uc-kick-remainder-exponent.md` (the fourth pass, in full); the fourth pass's
  `h4-k9-uc-real-kick-noncircular`, `h4-k9-uc-circular-kick-extension`; `h4-k9-uc-kepler-fall-
  corrected.md` header and secs; `chemlean/docs/specs/language.md`.
* **Quoted only, not read; nothing rests on them**: Heggie 1975, Roy and Haddow 2003, Petrosky and
  Broucke (Kepler map), Neishtadt (averaging), Lazutkin, Gelfreich, Treschev (exponentially small
  splitting). The first-order formula is re-derived here from the quadrupole tide, so it does not
  rest on them. The theory of exponentially small splitting for *model maps* is exactly what would
  settle `kappa`; it is not read, and it is for maps, not for the planar Kepler-pair.
* **Float runs** (sec 6, C5): evidence, not proof. Quoted from the r3 leaves' scripts, not kept.

## 11. Program results and status

`uv run chemlean h4-k9-uc-kick-remainder-exponent.chem.py` reports
`not finished (13 theorems; resting 4 on sorry, 9 on assumptions)`, exit 0. The nine
assumption-based (non-sorry) theorems are: the exact exponent, the `Gamma` recurrence, the
half-residue ratio, the two sign-set ratio criteria, the two-phase criterion, the separation, the
apocentre-tide comparison, and the coupling order count. `uv run chemlean --sorries` lists exactly
the four of sec 9. No false claim was found; the program stops on none. `ruff check` and
`ruff format --check` on the program pass.

**Status: reduced.** Clause (a) is open (`sorry` 1) and its negation is a live possibility at fixed
coupling (`kappa > 0`); clause (b) — the one the parent needs — is strictly weaker and is implied by
`kappa < 1/(2 rho)` (new, sec 3, 7); the obstruction is pinned to the scalar `kappa`, reachable
by the Duhamel route (D) or the pinch route (P) (new, sec 5). Corrections carried: clause (b) is
weaker than clause (a) (C1, new); the `J_+` remainder is `O(x^(-1/2))` (C2); `Y_1 ~ -3 e` (C3); the
joint-limit form is conditional (C4); the float runs are neutral (C5); the sibling is neutral too
(C6). `strict_closed = false`.

Residuals, precisely (what blocks closure):

1. `kappa = 0` (clause (a), sorry 1): open. Whether the second- and higher-order coupling terms
   carry a strictly larger exponent than the first. No proof known; `kappa > 0` is live at fixed
   coupling. This is the exponentially-small-splitting problem for the planar Kepler pair, not for
   model maps.
2. The pinch rate of `T_2` at the outer saddle (sorry 2, route (P)): a concrete steepest-descent
   residue computation, not executed. It is the same scalar `kappa` by an independent method.
3. Clause (b) is only *implied* by `kappa < 1/(2 rho)`; the ratio criterion is sufficient, not
   proved necessary, and `kappa` is unknown. So clause (b) is not established unconditionally.
4. `Y_1(e) < 0` on `(0,1)` (sorry 3): float quadrature confirms it (`Y_1(0.05) = -0.1497969`,
   matching the series to `1e-13`; `Y_1(0.99) = -1.0648`), but a float run is evidence, not proof.
5. The circular inner pair `e = 0` (sorry 4): the first-order coefficient vanishes, the
   induced-eccentricity rate and phase are open. A degenerate case of `U_c`.
6. Any fixed-coupling failure of clause (a) rests on **two** unproven steps: the inner-singularity
   cancellation (sorry 1) and the `Theta(1)`-ness of the coefficient ratio `a2/a1` on
   `[e0, 1-e0]` (sec 4). Neither is proved; the leaf therefore does not claim a refutation.
7. Read joins J1-J4, J6 and the outside input J5; no independent second-agent recheck of this
   leaf yet. No file but the two owned files was edited in this repair pass.
