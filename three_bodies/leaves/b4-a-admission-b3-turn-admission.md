# b4-a-admission-b3-turn-admission: admission is a decidable launch-state predicate; the window floor is a strictly weaker alternative; the phase walk proved

Serves node A admission, residual **a-admission-r10** (the B3 turn-admission history), and the B3
subtree of [c5-s2tail-B3-admission-uses-only-the-turn-state](c5-s2tail-B3-admission-uses-only-the-turn-state.md).
Kind: **correction with a rigorous alternative**, plus one proved lemma (the four-phase walk) and one
checked certificate. Program:
[b4-a-admission-b3-turn-admission.chem.py](b4-a-admission-b3-turn-admission.chem.py)
(`uv run chemlean`: 26 theorems; `--sorries` lists one, the validated-enclosure input, scoped to the
crude-drift band where row 3 fails).

## Status

**proved-conditional; `strict_closed = false`.** This version **corrects the framing** of the
previous one. The previous version kept B3's statement "admission is decided by the single history
quantity, the infimum of the gap floor over the window". That is a **sufficient, not necessary**,
route, and it is not the decider. What is shown:

* **(C1) Admission is a decidable predicate of the launch state.** The S1 test row 3 (the spin
  slack) is **exactly one threshold** on the launch-state osculating parabola,
  `P_0(d) < Delta_s^2 - 2 h_0 Delta_s - 2 Delta_eps d^2` (section 2, both directions checked). All
  of `P_0(d), Delta_s, Delta_eps, h_0` are launch-state or data quantities. So a finite, exact
  certificate for admission needs **no window and no sorry**. This is the rigorous alternative to
  the window-floor route.
* **(C2) The window floor is a strictly weaker, intermediate route.** `test3(d) => floor(d,window)
  => test3(d_adm)` (section 3). The inclusion `test3(d) >_{strict} floor(d,window)` is strict: the
  escaping launch of [b4-a-admission-s1-launch-set](b4-a-admission-s1-launch-set.md) section 6
  fails `test3(d)` yet its whole excursion is safe, so its window floor holds. So the floor route
  admits a strictly larger set than the exact launch test, but only at the reduced clearance
  `(1 - theta) d`; it is not equivalent to admission.
* **(C3) The floor is certified by the launch state wherever row 3 holds.** S1's Step 6 (section 4,
  checked): row 2 (`-2 eps_bar d <= kappa`) plus row 3 (`|s_0| > Delta_s`, `(|s_0| - Delta_s)^2 >
  g(d)`) give the floor on the whole excursion. Row 3 is the launch-state threshold of section 2,
  so the floor has a **finite, exact launch-state certificate** at full clearance. So the residual's
  "no finite certificate for the infimum" is answered where the exact S1 test holds; only the
  crude-drift band where row 3 fails is left to the flow (J6).
* **(C4) The four-phase sign walk of `J = r r'`** (B3's program `sorry`
  `the_phase_walk_reaches_the_floor_within_T_spin`) is proved by hand with its four analytic lemmas
  W1 to W4 and the finite phase graph checked (section 5). So B3's `sorry` is discharged.
* **(C5) The infimum certificate, when needed, is a semidecision.** The Lipschitz-sampling bound
  certifies strict margins; the exact boundary `inf g = d` admits no robust certificate at any
  mesh (section 6, checked). This is the honest residue of the floor route.

Exactly these keep it from strict closure, and none is a gap in the new results:

* **J1 to J4** (B1 / B1' / B2, the pair calculus, the tidal and outer bounds, the drift estimates)
  are read from other leaves, not re-derived.
* **J3** (S1 section 2) is read: that the S1 test is the admission predicate, and that it is a
  launch-state test. C1 checks only the algebraic form of its row 3.
* **J5** (the phase-walk assembly) is a hand sign/first-time argument on the continuous flow.
* **J6** (validated-enclosure soundness, a7 J2) is the program's one `sorry`, scoped to the
  crude-drift band where row 3 fails (section 4).

No node closes. No rational start is decided. No float run is used as proof.

## Joins made by reading, and sources

Hand joins (no program checks them), repeated in the program header:

* **J1.** B1 / B1' / B2: at every time the smallest gap is `<= rho0`; while `R >= 12 rho0` the
  nearest pair is fixed and `r <= rho0`; at a turn with `R >= 6 rho0`, `(2/21) c/R <= u <=
  c/(R - rho0)`. Read from the two named leaves; used as names.
* **J2.** Pair calculus `q'' = -kappa q/r^3 + T`, `s' = q x T`, `eps' = u . T`, Lagrange's identity
  `|q x u|^2 + (q . u)^2 = r^2 |u|^2`; tidal `|T| <= 2 m_k r / z^3`; outer
  `|Q''| <= M/(R - rho0)^2`. From the S1 launch leaf (its J1, J2, J6).
* **J3.** The admission test of [s1-compact-launch-set-interval-validation](s1-compact-launch-set-interval-validation.md),
  section 2; `Delta_s = 12 G m3 rho^2 v*/(K S)`, `Delta_eps = 12 G m3 rho vm v*/(K S)`,
  `v* = sqrt(3K/S)`: launch-state + data constants, falling like `S^(-3/2)`.
* **J4.** The drift estimates of B3 section 6.1: on `[0,T*]`, `R >= S/2`, `|h'| <= tau`,
  `|eps'| <= tau_e`, `|a_t'| <= kappa tau_e / (2 eps_min^2)`, all `O(S^-3)` for fixed `T*`. Hence
  `|eps_t - eps_0| <= tau_e` on the window, and `eps(t) <= eps_bar` for the whole excursion.
* **J5.** The phase-walk assembly (section 5): a sign/first-time argument on the continuous flow.
  W1 to W4 are its analytic lemmas; the program checks them.
* **J-strict.** The escaping launch of b4-a-admission-s1-launch-set section 6: fails `test3(d)`,
  safe over its whole excursion. Read; it makes the inclusion of section 3 strict.
* **J6.** Validated Taylor-model integration (a7 J2). The program's one `sorry`; open.
* **J7.** `L = Lp + Lo`, `E = E_pair + K - Phi`: standard.

| Source | Status |
| --- | --- |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` and `.chem.py` | **read in full** |
| `c5-s2tail-B1-gap-bound-from-energy.md`, `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | **read in full** |
| `CORE-c5-s2tail.md` | **read in full** |
| `s1-compact-launch-set-interval-validation.md` | **read in full** |
| `b4-a-admission-s1-launch-set.md` and `.chem.py` | **read in full** |
| `b4-a-admission-b3-bounded-history-total.md` | **read in full** |
| `b4-a-admission-tail-spin-boundary.md`, `a7-section-propagation.md` | read: headers, joins |
| `B-NONH-AUDIT.md` (section 2), `LEAF_B.md`, `CONTINUE.md`, `README.md`, `ROUND2.md` | read |
| GMPS (2207.14351), Zhao, Fejoz, Herman, Lohner/Makino-Berz/Tucker | **quoted by the sources, not read by me.** Nothing here rests on them |

No paper is used. No float run.

## 1. Setting and the corrected statement

`G = 1`, exact rational masses, exact rational start, `E = -W < 0`. Near pair `{a,b}`, far body `k`.
`kappa = m_a + m_b`, `Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `rho0 = Sigma/W`, `M = m_1 + m_2 + m_3`.
For `q = x_b - x_a`, `u = q'`, `r = |q|`, `eps = |u|^2/2 - kappa/r`, `h = |q x u|`,
`J = q . u = r r'`. The osculating parabola and its vertex (the axis) are

    P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2,   J(t)^2 = P_t(r(t)),   a_t = kappa/(2|eps_t|).

Fix `d > 0` and `theta` in `(0,1]`; put `d1 = (1 - theta/2) d`, `d_adm = (1 - theta) d`.

**Admission is the S1 launch test (J3):** (1) `E < 0`, gaps `>= d`, `r12 <= 2 rho0`, `R = S >= S1`,
`R' >= 0`; (2) `eps_bar < 0` and `2|eps_bar| d <= kappa`; (3) `|s_0| > Delta_s` and
`(|s_0| - Delta_s)^2 > g(d)`, `g(x) = 2 kappa x + 2 eps_bar x^2`, `eps_bar = eps_0 + Delta_eps`.

**The corrected statement.** Admission at a launch is a predicate of the **launch state** and the
data alone: rows (1) and (2) are launch-state or B1 rows, and row (3) is the single launch-state
threshold of section 2. The **window floor** `min gap >= d` on `[t_L, t_L + T*]` is a *sufficient
alternative* that certifies admission at the reduced clearance `d_adm`, admitting a strictly larger
set; it is not equivalent to admission, and it is not a separate input that admission needs. No
condition refers to a switch time.

## 2. Row 3 is one threshold on the launch parabola (admission is a launch-state predicate)

The launch identity is `h_0^2 = 2 eps_0 d^2 + 2 kappa d - P_0(d)`. Substituting it into row 3,
`(h_0 - Delta_s)^2 > g(d) = 2 kappa d + 2 (eps_0 + Delta_eps) d^2`, cancels the `2 kappa d +
2 eps_0 d^2` and leaves

    (***)   P_0(d) < Delta_s^2 - 2 h_0 Delta_s - 2 Delta_eps d^2.

Program: `test_three_is_a_threshold_on_the_launch_parabola_forward` (row 3 gives `(***)`) and
`test_three_is_a_threshold_on_the_launch_parabola_backward` (with the identity, `(***)` gives row
3). So **row 3 is exactly a one-sided threshold on the launch-state quantity `P_0(d)`**.

`P_0(d) = 2 eps_0 d^2 + 2 kappa d - h_0^2`, and `eps_0 = |u_0|^2/2 - kappa/r_0`, `h_0 = |q_0 x u_0|`
are read off the launch state. `Delta_s`, `Delta_eps` are data constants (J3). Hence:

**Corollary 2.1.** Admission is a boolean function of the launch state. The critical comparison
`(***)` is decided in exact arithmetic (rationals and the single square root `r_0 = |q_0|`; clearing
`r_0` makes it rational plus one radical, decided by the multiquadratic sign, a1/a2). Program:
`admission_is_decided_by_the_launch_state`.

**This answers the residual's "one program sorry stands" and "no finite certificate" as objections
to admission.** The certificate for admission is `(***)`, a finite exact launch-state check; the
window infimum is not needed for it. What B3 §7 shows (an exact collinear `S = 2000` launch fails
row 3 and collides) is that rows (1)-(2) alone do not decide admission: **row 3 is an independent
launch-state row**, not a switch-time or history quantity. That is the precise correction of the
residual's "the spin slack is not a state function": the spin slack **is** a launch-state function;
it is not a function of the *turn* state, or of B1 and B2, which every launch satisfies.

**Scope of C1.** C1 is essentially definitional: admission is *defined* as the S1 test (J3), and
every S1 row reads the launch state or the data, so calling admission a launch-state predicate
restates the definition rather than proving a new theorem. The content here is (i) the exact
algebra `(***)` in both directions and (ii) the consequence that the window floor is not what
decides admission. C1 does not reprove the sufficiency of the S1 test; that is J3.

## 3. The window floor is a strictly weaker, intermediate route

Three inclusions, up to the factor `1 - theta`:

* `test3(d) => floor(d, window)`: S1's theorem (J3) certifies `r12 > d` for the **whole** excursion
  of an admitted launch, hence on the window.
* `floor(d, window) => test3(d_adm)`: Theorem F (B3 section 6). The proof is the phase walk of
  section 5 with part (A); it is proved-conditional on J1 to J5.
* `test3(d) => test3(d_adm)`: the algebraic skeleton, checked. Program:
  `the_launch_test_at_d_is_at_least_the_launch_test_at_d_adm`: from `-2 eps_bar d <= kappa`,
  `eps_bar < 0`, `0 <= d_adm <= d`, one has `g(d_adm) <= g(d)`.
  "test3" in the theorem name denotes the full S1 test, but the program checks only its margin row
  `g`; rows (1) and (2) at `d_adm` follow from those at `d` by `d_adm <= d` (`gaps >= d` gives
  `gaps >= d_adm`) and `eps_bar < 0` (so `2|eps_bar| d_adm <= 2|eps_bar| d <= kappa`). That
  transport is a reading, not a program check. So the chain is checked for the margin skeleton; the
  remaining rows move only because the bounds are monotone in `d`.

So `test3(d) => floor(d,window) => test3(d_adm)`, and the outer inclusions are strict:

* **`test3(d)` is strictly stronger than `floor(d,window)`.** The escaping launch of
  b4-a-admission-s1-launch-set section 6 (J-strict) fails `test3(d)` yet is safe over its whole
  excursion, so `floor(d,window)` holds while `test3(d)` fails.
* **`floor(d,window)` may be strictly stronger than `test3(d_adm)`**, since it certifies the floor
  at level `d`, not at `d_adm`.

So the window floor is a genuinely **intermediate** condition, sufficient for admission at reduced
clearance and implied by the exact launch test at full clearance. It is not the decider, and it is
not equivalent to admission. The previous version's "decided by the single history quantity"
overstates it: the floor is one **sufficient** route, and B3's construction is its proof of
sufficiency, not of necessity.

## 4. The floor is certified by the launch state wherever row 3 holds

The floor route would need, in principle, the flow on `[t_L, t_L + T*]`. This section shows it does
**not** when row 3 holds: row 2 plus row 3 give the floor directly.

**Floor core (S1 Step 6, checked).** Put `g(x) = 2 kappa x + 2 eps_bar x^2`, with `eps_bar` the
**upper** energy bound (`eps(t) <= eps_bar` on the excursion, J4). Row 2, `-2 eps_bar d <= kappa`,
says `g'(d) = 2 kappa + 4 eps_bar d >= 0`, so `g` increases on `[0,d]`. At any time `t` of the
excursion, Lagrange (`|s|^2 <= r^2|u|^2 = 2 eps(t) r^2 + 2 kappa r`) and `eps(t) <= eps_bar` give
`|s|^2 <= g(r)`; row 3 plus the spin drift give `|s|^2 > g(d)`. If `r <= d` then `g(r) <= g(d) <
|s|^2 <= g(r)`, a contradiction, so `r > d`. Program:
`the_spin_and_energy_put_the_pair_beyond_d` (the same core is
s1-compact-launch-set-interval-validation Step 6).

**Corollary 4.1 (floor from the launch state).** Row 2 and row 3 are launch-state/data conditions
(row 3 is the threshold of section 2), and the spin drift and `eps(t) <= eps_bar` are J4. So **row 3
implies the floor** on the whole excursion, hence on the window, with **no window data and no
sorry**. The floor route's certificate at full clearance is the launch-state threshold itself.

This is the honest answer to "no finite certificate for the infimum": whenever the exact S1 test
holds, it certifies the floor from the launch state, so the infimum is not what a verifier needs.
Note the direction: row 3 is a *stronger* condition than the floor (section 3), so certificate 4.1
covers the full-clearance region.

**Where the residual's objection survives (the crude-drift band).** Row 3 subtracts
`Delta_s = O(S^-3/2)`. The escaping launch of b4-a-admission-s1-launch-set section 6 (J-strict)
clears the *exact* osculating pericentre (`|s_0|^2 - g_0(d) > 0`) yet fails row 3, because the crude
drift `Delta_s` is larger than the true `O(S^-2)` drift over an escaping leg; its floor holds but
is not certified by row 3. So the band where the floor route needs the flow (J6) is the crude-drift
shell of width `O(S^-3/2)` around row 3, not a `O(S^-3)` shell. Inside that shell, the floor route
needs a validated enclosure; outside it, section 4 closes the floor with no sorry. This localizes
the residual precisely.

**Remark (the osculating route does not work).** One might try to certify the floor with the true
osculating parabola `P_t(d) < 0` instead of the S1 curve `g`. That needs `a_t >= d` (else `P_t(d) < 0`
means `d` is *above* the band, so `r < d`). Row 2 gives `a_bar = kappa/(2|eps_bar|) >= d`, but
`a_t <= a_bar`, so `a_t >= d` is not implied by row 2 (it needs the launch axis `a_0 >= d` plus the
drift). The S1 curve `g` avoids this by using `eps_bar`, the upper energy, so `a_bar >= d` is
exactly enough. This is why section 4 uses `g`, not `P_t`.

## 5. The four-phase sign walk, proved (B3's sorry discharged)

This is B3 section 6.4, now proved. `t = 0` is the launch and **(NH)** is the hypothesis: every gap
`>= d` on `[0, T_spin]`. Put `G_theta = theta^2 d^2 eps_min`, `gamma* = G_theta/2`,
`j* = sqrt(gamma*/2)`.

**Claim.** Under (NH) on `[0, T_spin]`, `P_0(d1) < gamma*`. Suppose not, `P_0(d1) >= gamma*`. By
drift (J4) `P_t(d1) >= 3 gamma*/4` on the window for `S` large. Choose `sigma` in `(0,1]` with
`kappa a_max sigma^2 <= gamma*/4`, `a_max = kappa/(2 eps_min)`, and put `b_t = (1+sigma) a_t`.

**W1: on `[d1, b_t]`, `|J| >= j*`.** Part (A) of B3 (the axis lemma, carried) gives `a_t >= d1` on
the window, so `d1 <= a_t < b_t`. `P_t` is concave with vertex `a_t`; on `[d1,b_t]` it is at least
the smaller of `P_t(d1), P_t(b_t)`. And `P_t(b_t) = P_t(a_t) - kappa a_t sigma^2 >= P_t(d1) -
gamma*/4 >= gamma*/2` (using `P_t(d1) <= P_t(a_t)`, as `a_t` is the vertex and `d1 <= a_t`), while
`P_t(d1) >= 3 gamma*/4 >= gamma*/2`. So `P_t(x) >= gamma*/2 = j*^2` on `[d1,b_t]`, i.e.
`|J| >= j*`. Program: `a_little_past_the_axis_the_parabola_falls_by_at_most_the_axis_step`,
`the_axis_step_is_at_most_a_quarter_gamma`, `w1_the_chord_clears_the_band`,
`w1_the_spin_clears_jstar_on_the_band`.

**W2: beyond `b_t`, `J' <= -beta`, so `J` has at most one zero.** For `r >= b_t`,
`kappa/r <= kappa/b_t = 2|eps_t|/(1+sigma)`, so `2 eps_t + kappa/r <= eps_t sigma` (using
`sigma <= 1`). With the tidal bound `q.T <= tau <= |eps_t| sigma/2`, `J' <= eps_t sigma/2 <=
-eps_min sigma/2 = -beta`. Since every zero of `J` has `r > b_t` (W1) and there `J' <= -beta < 0`,
`J` crosses zero only from `+` to `-`, at most once. Program:
`w2a_beyond_b_the_virial_rate_without_the_tide_is_at_most_eps_sigma`,
`w2_beyond_b_the_virial_rate_is_below_minus_beta`.

**W3: the side of `r` against `b_t` is one-way per sign of `J`.** Take `S` large so
`delta := j*/b_max > |b_t'|`, where `b_max` bounds `b_t` on the window (`b_t <= (1+sigma) a_max =
b_max`). At `r = b_t`, `r' = J/r`; if `J > 0` then `r' >= j*/r >= j*/b_max = delta > b_t'`, so
`r - b_t` crosses zero upward; if `J < 0` then `r' <= -delta < b_t'`, downward. So while `J > 0`
the side crosses only upward, while `J < 0` only downward. Program:
`w3a_the_spin_dominates_jstar`, `w3_at_the_band_edge_the_radius_outruns_the_axis`.

**W4: the four phase lengths.** With phases `(sign of J, side of r vs b_t)`, P1 `(+,<=)`:
`|r'| >= delta`, `r` rises in `[d,b_t]`, length `<= b_max/delta =: A1`; P2 `(+,>)`: `J` falls at
rate `>= beta` from `|J| <= rho0 vm =: h_max`, length `<= h_max/beta =: B1`; P3 `(-,>)`:
`J <= -beta(t-t_1)`, so `r' <= -beta(t-t_1)/rho0` and `r` falls by at most `rho0`, length
`<= rho0 sqrt(2/beta) =: L3m`; P4 `(-,<=)`: `|r'| >= delta`, `r` falls to `d1`, length `<= A1`, and
it ends at `r = d1` with `r' < 0`, so `r < d1 < d` just after. So
`T_spin = 2 A1 + B1 + L3m + 1`. Program: `w4_the_four_corrected_phase_lengths_fit_in_T_spin`.
(The older `rho0^2/j*` form is equally valid, since B1' gives `r <= rho0` on the window; the two
constants are equivalent, and nothing depends on which is used.)

**The walk (J5, hand), and the contradiction.** W2 forbids `P2 -> P1` and makes `P2 -> P3` happen at
most once; W3 forbids `P2 -> P1` and `P4 -> P3` via the side, allowing only `P1 -> P2` and
`P3 -> P4`. Hence, from any starting phase, the visited phases are a strictly increasing suffix
`P_k, ..., P4`, no phase repeats, and the walk reaches P4 (so `r = d1`, `r' < 0`) within the sum of
the four lengths `<= T_spin`. The boundary `J(0) = 0` is not a phase, but is covered: then `r(0)` is
a root of `P_0`, and since `P_0(d1) >= gamma* > 0` (the supposition) with `r(0) >= d > d1`, it is the
apocentre `q_0`; W1 gives `P_0 > 0` on `[d1, b_t]`, so `q_0 > b_t`, and W2 gives `J' <= -beta < 0` at
`0`, so the walk enters P3 just after `0` and still reaches P4. Program:
`the_phase_walk_is_monotone_and_ends_at_the_floor` (exhaustive over the four starting phases) and
`the_failure_is_reached_inside_the_window_not_at_an_endpoint`. The differential step "the continuous
trajectory realises this phase sequence" is the hand join J5. The failure is met at an interior time,
contradicting (NH); hence `P_0(d1) < gamma*`. **QED for the claim.** B3's one `sorry`,
`the_phase_walk_reaches_the_floor_within_T_spin`, is discharged.
[b4-a-admission-b3-bounded-history-total](b4-a-admission-b3-bounded-history-total.md) section 3
proves the same walk independently with the `rho0` constant; the two agree. They differ only in
framing: that leaf's section 2 states the spin slack "is **not** a function of the launch state"
and "the history is exactly the floor (NH)". The first is an overstatement, since row 3 is the
launch-state threshold `(***)` of section 2 here; the second is the sufficient-not-necessary point
of section 3. The disagreement is in labelling, not in the shared checked mathematics (the phase
walk and Theorem F).

**Closing test 3 (B3 6.5, carried).** `P_0(d1) < gamma*` and part (A) give `h_0^2 -
g(d_adm) >= gamma*` up to the S1 drift; with `2 Delta_eps d_adm^2 + 2 h_0 Delta_s < gamma*` this is
`(h_0 - Delta_s)^2 > g(d_adm)`, i.e. row 3 at `d_adm`. Program:
`theorem_F_test_3_holds_at_d_adm_from_the_deficit_at_d1`. So `floor(d,window) => test3(d_adm)`, the
central inclusion of section 3.

## 6. The infimum certificate, when needed: strict margins yes, exact boundary no

Let `g(t) = min` over the three gaps on the closed window `[0,T]`. `g` is continuous; from a
validated enclosure it is `L`-Lipschitz with a rational `L`. A partition with mesh `<= h` has
samples `v_i = g(t_i)`, `m = min_i v_i`.

* **6.1 Sampling bound (checked).** `g(t) >= g(t_i) - L(t - t_i) >= m - L h`, so `inf g >= m - L h`.
  Program: `lipschitz_sampling_bounds_the_infimum_below_by_the_samples`.
* **6.2 Strict margins are certified (checked).** If `inf g >= d + delta`, all samples are
  `>= d + delta`, so with `h <= delta/L` the bound is `>= d`. Program:
  `a_strict_margin_is_certified_by_a_fine_enough_mesh`.
* **6.3 The exact boundary is not robustly certifiable (checked impossibility).** If `inf g = d`
  exactly, the minimiser is within `h/2` of a grid point, so `m <= d + L h/2`, hence
  `m - L h <= d - L h/2 < d` for every `h > 0`. No mesh certifies `inf g >= d` at the exact
  boundary. Program: `an_exact_boundary_infimum_admits_no_robust_lipschitz_certificate`. This is the
  same measure-zero grazing phenomenon as P2 exact equality.

So the floor route is a **semidecision** even with a7: it confirms strict margins and not exact
equality. Admission itself is not limited this way, because section 2 gives it an exact launch-state
threshold.

## 7. The ledger, and where the one sorry lives

The program's `CONDITIONS` table gives each admission row one kind. The spin slack appears twice,
correctly: once as the launch-state threshold (LOCAL) and once as the sufficient floor route
(FLOOR). The floor route is sufficient, not equivalent (section 3): it certifies the row only at
the reduced clearance `d_adm`.

| Kind | Rows |
| --- | --- |
| DATA | `E < 0` |
| LOCAL (launch state, choice of `S`) | gaps `>= d`; `R = S >= S1`, `R' >= 0`; **spin slack `(***)`**; strict Case II axis; STAY "a turn exists"; `L2` slot `j_R`, `tau > 0` |
| B1 | pair identity; `eps_bar < 0` |
| B2 | STAY margin `u_n >= e` |
| FLOOR (`[t_L,t_L+T*]`, or `[t_L,t_L+T_ax]` for the axis rows) | Case I axis; boundary axis; spin slack via the floor route |
| DROPPED | `j_0`; `j_ik`, `j_jk` |

Program: `every_admission_condition_is_data_local_b2_or_the_window_floor`. No row reads a switch. The
FLOOR rows need the floor on nested bounded windows; by section 3 they are a sufficient route at the
reduced clearance, and by section 4 the floor is certified by the launch state wherever row 3 holds.

**The one open input, scoped.** The program's single `sorry`, `validated_enclosure_converges` (a7
J2), is needed **only in the crude-drift band where row 3 fails** (width `O(S^-3/2)`). It is not
needed for admission (section 2) and not for the row-3 floor certificate (section 4).

## 8. What is proved, and what stays open

**Proved (shown, or shown up to the named joins):**

1. Admission is a decidable launch-state predicate; row 3 is the threshold `(***)` on `P_0(d)`
   (section 2, checked both ways).
2. `test3(d) => floor(d,window) => test3(d_adm)`, with the first inclusion strict (section 3, J3 +
   J-strict + the checked `g` skeleton).
3. The floor from the launch state wherever row 3 holds: S1's Step 6 core, checked (section 4).
4. The four-phase walk, B3's `sorry` discharged (section 5, checked core + J5).
5. The infimum certificate dichotomy, strict vs exact boundary (section 6, checked).

**Open / read only:**

* J1 to J4 flow joins, J5 the walk assembly, J7 standard.
* The crude-drift band `O(S^-3/2)` where row 3 fails: J6 (a7), the program's one `sorry`.
* The infinite compact tail (`NB(d,S1)`) is the separate TAIL branch, not an admission input.

`strict_closed = false` because J1 to J4 are read joins, J5 is a hand assembly, and J6 is a `sorry`.
The **correction**, not a gap: the previous version presented the window floor as the decider of
admission; it is a sufficient alternative, and admission is decided by the launch state.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-b3-turn-admission.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-b3-turn-admission.chem.py
```

`uv run chemlean` reports `not finished (26 theorems; resting 1 on sorry, 23 on assumptions)` and no
false claim. `--sorries` lists exactly one, `validated_enclosure_converges` (J6). The phase walk
carries no `sorry`. The 23 on assumptions are the physical `given` hypotheses of the scalar lemmas
(including the numeric `example` of section 2). `uv run ruff check` and `uv run ruff format --check`
on this file pass. No file in `general_theorem.chem.py` was changed; its `--sorries` baseline is
unchanged and lists one, `what_is_left_is_open` (its D parent sorry, line 328). No float run.
