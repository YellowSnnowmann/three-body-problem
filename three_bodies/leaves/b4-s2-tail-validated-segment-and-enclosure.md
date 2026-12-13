# b4-s2-tail-validated-segment-and-enclosure: the finite certificate, and the corrected bridge to the launch

Serves node S2 of `LEAF_B.md` (the finite half, case (a)). Kind: computation / tractability.
Program: `b4-s2-tail-validated-segment-and-enclosure.chem.py`.

Covers the four residuals **s2-tail-r21** (validated segment floor), **s2-tail-r25** (label-free
inertia section), **s2-tail-r26** (finite cover by good-S boxes) and **s2-tail-r27** (box
transversality certificate) of `B-NONH-AUDIT.md` section 4. The same four are carried piecewise by
`b4-s2-tail-b4-finite-validated-return-engine.md` (r21, r27) and
`b4-s2-tail-b4-finite-analytic-exit-foundations.md` (r25, r26); this file is the single
consolidated statement for those four and supersedes them for that purpose.

**Status: proved-conditional, with the bridge reduced and one exact obstruction.** What changed
from the earlier version of this file, and why it is not the same reduction:

1. The I-vs-R bridge is **reduced from one unshown join to a smaller one**. It splits into (A) a
   **level alignment** proved *given the geometric join J4* and (B) a **proved sign obstruction**,
   with an exact rational witness (section 9). The earlier reading ("carry the additive constant
   `mu_ij rho0^2`") fixed the *level* but not the *sign*; the constant alone does not make the
   label-free section a launch section. J4 itself (the far body's complementary pair is the closest
   pair, hence `r_ij <= rho0`) is a join, disclosed and not proved here.
2. Two literal clauses are corrected: "covering grazing exits" (section 8) and "good `S_i` in
   `[S1, 2 S1]`" (section 9, A) — the second is misaligned by a square.
3. The optional spatial Kustaanheimo-Stiefel `sorry` is dropped: Form 1 (Cartesian) covers `D = 3`
   verbatim (section 2), so the regularised form is not needed. Seven named textbook `sorry`s
   remain (section 13); the bridge's level and sign arguments (section 9 A, B) use none of them.

`strict_closed = false`, and the reason is now located exactly: the seven `sorry`s are real-analysis
facts about the *true continuum flow* (Picard, Lagrange remainder, analytic flow and IFT, finite
zeros of an analytic function, interval Newton, the compactness constants). No chemlean program can
prove them, because they are not polynomial identities; they are the bridge from finite rational
interval checks to the actual orbit. Every step that is neither one of those facts nor the
disclosed geometric join J4 is now shown.

## Joins made by reading, and sources

Read in full this session: `CORE-c5-s2tail.md`, `r2-g3-s2-inertia-section.md`,
`r2-g3-s2-box-transversality-certificate.md`, `r2-g3-s2-finite-cover-good-S.md`,
`s2-validated-segment-floor.md`, `b4-s2-tail-next-launch-id.md`, `b4-s2-tail-cross-node-assembly.md`,
`B-NONH-AUDIT.md` (section 4, the r18-r29 index), `LEAF_B.md` (head and the S2 row), and
`chemlean/docs/specs/language.md`. Grepped only: `the_end_state.chem.py`, `fact_what_is_left.chem.py`
(the `S1` definition and the STAY reduction). Named but **not read** this session:
`s2-exit-margin-lipschitz.md`, `s2-transversal-exit-section.md`, the two siblings named above (used
only as the source leaves cite them), and the earlier version of this file.

Joins made only by reading (no program checks them; the bridge, once a join, is now section 9):

* **J1** the three-body field is real analytic off collisions, so the flow `Phi(t,y)` is real
  analytic on its open domain, and so is `R_k = |x_k - (m_i x_i + m_j x_j)/(m_i+m_j)|`. Textbook,
  **quoted from memory, not read**.
* **J2** the augmented `(x,v,rho)` system on the constraint surface `c = 0` projects to Newton's
  equations, read across from `s2-validated-segment-floor.md` Part A rather than re-derived; the
  invariance identity is re-stated and checked in the program.
* **J3** the admission/margin rows (`j_0, j_ab, j_R`) and the S1 row were read through
  `s2-exit-margin-lipschitz.md` and the cross-node leaf, not from the bodies of `the_end_state`
  or `fact_what_is_left`.
* **J4** `rho0 = 3 max_{a<b}(m_a m_b)/W` bounds the **closest** pair; read from
  `r2-g3-s2-inertia-section.md` section 6. The second half used in section 9, A — that the pair
  complementary to the far body is the closest pair beyond `S1` — is **not** in that source: section
  6 says the repo's far body, chosen by hysteresis, is "possibly not the complement of the closest
  pair", and that "whether it equals rho0 or a different explicit size was NOT checked". That
  identification is therefore a **join resting on the repo's own far-body structure**
  (`fact_what_is_left.chem.py`: `far_body_cannot_change`, at size `>= 20 rho0`; the near pair is
  within `2 rho0`, not `rho0`, over the excursion), which was **grepped, not read** this session.
  J4 is a join, not proved here.

The textbook facts used (all **quoted from memory and NOT read**; each a named `sorry` in section 13):
**T1** Picard-Lindelöf a priori enclosure; **T2** the Lagrange remainder of a vector Taylor series;
**T3** the real-analytic flow and the analytic implicit function theorem; **T4** finitely many zeros
of a non-zero real analytic function on a compact interval; **T5** the Moore-Krawczyk interval Newton
step with the interval enclosure of the derivative (whose soundness is the mean value inequality on a
convex set). Nothing in the bridge (section 9) depends on them beyond T3 (analyticity of `R_k`).

No outside paper was read. Guillemin-Pollack, Sard, Levi-Civita, Kustaanheimo-Stiefel, Moore, Lohner,
Makino-Berz, GMPS, Fejoz, Zhao and Herman are named only as where the textbook facts live; nothing
rests on any of them. No float run is used; nothing here is a float result.

## 1. The corrected lemma, one statement

Setting: `G = 1`, exact rational masses `m_i > 0`, `M = m_1+m_2+m_3`, hit distance `d > 0`, and the
launch-size threshold `S1` of `fact_what_is_left` (a **distance**). Write `z = (x,v)`, gap
`r_ij = |x_i - x_j|`, and `I(z) = sum_i m_i |x_i|^2` about the centre of mass. Let `K` be a compact
set of exact starts with a common window `[0,T]` (`T < min_K T*`), no gap below `d` there, each
leaving the section outward and transversally before `T`.

**Unified finite lemma (corrected).** Given the joins and the textbook facts, there is one finite,
exactly checkable certificate object for `K` with four exclusive parts:

* **(a)** a rational step list `0 = s_0 < ... < s_N = T`, a priori boxes `D_j` with
  `Phi([s_{j-1},s_j] x K) subset D_j` and `lowgap_{ab}(D_j) > d`; and an exit box `B_exit` of any
  chosen width `eps > 0` containing the first outward crossing state;
* **(b)** the crossing as an *enclosure at a nearby time*: the analytic exit time `tau` and state `P`
  obey `Lip tau = G/epsX` and `Lip P = Lam + Fmax G/epsX` (section 5), with `tau` enclosed by the
  Moore-Krawczyk step with explicit contraction `q = hi/lo - 1 < 1` (section 6);
* **(c)** a finite cover of `K` by open boxes `N_b`, each with a good **I-level** `S_b` and a uniform
  `eps_b > 0` on `|I'|` at the crossings (section 7). The I-levels are **not** in `[S1, 2 S1]`; for a
  launch radius `S1` the level is `mu_k S1^2 + mu_ij rho0^2` (section 9, A);
* **(d)** `I` is real analytic and label-free, with countably many bad levels over `[0,T*)` and
  finitely many on `[0,T]` (section 8).

The four parts are exclusive jobs, not four proofs of one thing. A fifth obligation, **not** part of
the certificate, is the bridge to the labelled launch section `R_k = S1`; it is settled in section 9.

## 2. Part A. The augmented polynomial field

Add `rho_ij`, meant to equal `1/r_ij`. With `w = x_i - x_j` and `z' = v_i - v_j`,

    x_i' = v_i,   v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i),   rho_ij' = - rho_ij^3 (w . z').

No division, no singularity. **Degree.** `x_i'` is degree 1; `v_i'` is degree `3+1 = 4`; `rho_ij'` is
degree `3+1+1 = 5`. The field is polynomial of degree **5**, not 4 as the two source leaves state;
only finiteness of the degree matters for the Taylor step. **Constraint.** With `A = rho`, `B = w.w`,
`C = w.z'`, `c = A^2 B - 1` has `c' = -2 A^2 C (A^2 B - 1) = -2 rho^2 (w.z') c` (checked,
`the_inverse_gap_constraint_is_invariant`). So `c(0) = 0` gives `c = 0`, and `rho = +1/r` (sign fixed
by continuity; `rho` never reaches 0 in finite time because `rho'` is polynomial in bounded
variables). A solution of the augmented system on `c = 0` projects to Newton's equations with gaps
`1/rho > 0` (join J2).

**3D.** Form 1 works in `R^3` verbatim: same field, and the gap test of Part B is done on the three
Cartesian components. So Form 1 covers the spatial claim **without** regularisation. The planar
Levi-Civita system is derived and checked in `s2-validated-segment-floor.md` Part F; the spatial
Kustaanheimo-Stiefel form is optional and is **not** written or needed here (its `sorry` is dropped).

## 3. Part B. The validated gap floor

**(B1) A priori enclosure.** If a box `D` with `B subset D` satisfies `B + [0,h] F(D) subset D`
(exact rational interval arithmetic), then for every start in `B` the solution exists on `[0,h]` and
stays in `D` (Picard; named `sorry`). `D` contains the trajectory over the whole step.

**(B2) Taylor step.** `z(s_j+s) = sum_{k<p} s^k z^{(k)}(s_j)/k! + s^p z^{(p)}(xi)/p!`, `xi in
[s_j, s_j+s]`, and `z^{(k)}` is a fixed polynomial of the state, so it lies in its box value
(Lagrange remainder; named `sorry`).

**(B3) Gap floor over the step.** For pair `ab` and coordinate `a`, let `g_a` be the distance from
`0` to the interval of `w_a = x_a(A) - x_a(B)` over `D`. Then `Gsq = sum_a g_a^2` is a rational lower
bound of `|w|^2` over `D`, and `Gsq >= d^2` implies the true gap `>= d`. **No square root is taken.**
Proved (`a_positive_lower_end_...`, `a_negative_upper_end_...`,
`the_sum_of_component_floor_squares_...`, `the_box_gap_test_implies_the_true_gap_above_d`). A gap
minimum that falls strictly inside the step — including a grazing tangential minimum — needs no
special case: it is bounded, not located.

**(B4) Step control.** Halve `h` until (i) the Picard inclusion holds, (ii) each position coordinate
box has width `<= eta/(16 M_F)` (`eta = m - d`), and (iii) the remainder width `<= tau h / T0`.
Halving terminates for small `h` (field bounded on a compact tube).

**(B5) Width recursion and Gronwall.** Interval evaluation of `F` on a box of width `w` has width
`<= lambda w`, so `width(Z_{k+1}) <= (1+(L+eta)h) width(Z_k) + C h^{p+1}`. Unrolling `N = T0/h`
steps gives `width(Z_N) <= e^{(L+eta)T0} (delta + C T0 h^p)`, `delta` the input box width (any
chosen width; 0 for an exact start). `h -> delta + C h^p` is increasing
(`a_positive_integer_power_is_increasing`), any target `> delta` is met
(`the_taylor_step_bound_can_be_made_arbitrarily_small`), and the factor is finite
(`the_gronwall_factor_is_finite_on_a_bounded_window`). So for every `eps` there is `h` with the bound
`< eps`. The existence of `L, C, T0` is compactness (named `sorry`); the arithmetic of choosing `h`
is checked.

**Proved given Picard:** the box floor is a true floor; the step bound is monotone in `h`; the width
can be pushed below any `eps`. **Named `sorry`s:** Picard inclusion, Lagrange remainder, compactness
constants.

## 4. Part C. The box transversality certificate, with explicit constants

Let `F = f - S` be the crossing function of the section `{f = S}` (`f = I` in the label-free reading,
`f = R_k` in the labelled reading, section 9), `J = F_t = grad f . field`. Cover `[0,T] x K` by
finitely many boxes `X_k` (from Part B) with `J(X_k)` a definite-sign interval.

**Cell test (C).** For each `k`, either `f(X_k)` misses `[S-delta, S+delta]` (type A), or
`J(X_k) subset [eps, inf)` (B+), or `J(X_k) subset (-inf, -eps]` (B-). Plus **(X0)**
`f(Phi(0,y)) < S - delta`, **(X1)** `f(Phi(T,y)) > S + delta` for all `y in K`.

**Lemma (corrected).** Under (C), every crossing of `{f = S}` is transversal (`|J| >= eps`),
alternates in sign, and numbers at most `1 + floor(T Jmax/(2 delta))`. Under (C), (X0), (X1), for
every `y in K` the first zero `tau(y)` exists, is upward, `J >= eps` there, `tau` and `P(y)` are
real analytic, and

    |tau(y) - tau(y')| <= (G/epsX) |y - y'|,   |P(y) - P(y')| <= (Lam + Fmax G/epsX) |y - y'|,

with `epsX = inf J` on the enclosure over `X_tau`, `G >= sup |D_y Phi^T grad f|`,
`Lam >= sup ||D_y Phi||`, `Fmax >= sup |field|`. Also `D P = (Id - f grad f^T / J) D_y Phi`, so
`grad f . DP = 0`.

**Proof (seven hand steps, from `r2-g3-s2-box-transversality-certificate`).** (1) On the closed band
each point lies in a B cell, so `|J| >= eps`, and the sign is well defined. (2) Consecutive zeros
have opposite `J`. (3) Between zeros `J` has a zero with `f > S + delta`, giving the count bound.
(4) Under (X0),(X1) a zero exists, and before the first zero `J >= 0`. (5) `F` is analytic with
`F_t = J >= eps`; the analytic IFT gives analytic `tau`, shown to be the first zero by a three-window
argument. (6) Differentiating gives `d tau = -(grad f . D_y Phi)/J` and the two Lipschitz bounds.
(7) The mean value theorem gives the interval-Newton image.

**The proof uses only that `F` is analytic with `F_t >= eps > 0` on the band.** It never uses
`f = I` beyond that. So the certificate applies verbatim to the **labelled** section `f = R_k - S1`
(join J1 makes `R_k` analytic off collision); only the two explicit constants change. This is the
route the bridge takes in section 9. The transfer is a **reading of Steps 1-7** (they mention `f` only
as an analytic function with `F_t >= eps`, and `I` enters only through `f`), not a separate theorem;
the program checks only the trivial arithmetic that the Lipschitz form is monotone in the gradient
bound (`the_certificate_transfers_to_the_labelled_section`).

**Explicit constants (the part the task asked to make explicit).** The energy-slot gradient splits by
orthogonality into `c k/r^2` and `c n v`, so `|grad E_pair|^2 = c^2(k^2/r^4 + n^2 v^2)`
(`the_energy_slot_gradient_splits_by_orthogonality`); `G/epsX` and `Lam + Fmax G/epsX` are checked
(`the_exit_time_lipschitz_constant`, `the_exit_state_lipschitz_constant`); and `P` lands on the
hypersurface (`the_exit_state_lies_on_the_section_hypersurface`). The constants are explicit but not
sharp.

## 5. Part D. Interval Newton, made explicit

With `X = [m-e, m+e]`, `fm = f(m) >= 0`, `f'(xi) in [lo,hi]`, `0 < lo <= hi < 2 lo`: the mean value
root lies in `[m - fm/lo, m - fm/hi]` (`the_mean_value_root_lies_in_the_newton_image`), the Newton
image has width `<= e(hi/lo - 1) < e` and factor `q = hi/lo - 1 < 1`
(`the_newton_image_contracts_...`); with `q = 1/8`, `n = 8` gives
`(1/8)^8 = 1/16777216 < 1/10^7` (`the_newton_iteration_reaches_any_eps`). Grazing (`J = 0` in the
band) makes (C) fail, and then this step has no conclusion (section 8). The derivative enclosure is
the named `sorry` `the_interval_extension_of_the_derivative_brackets_the_mean_value_slope` (T5).

## 6. Part E. The finite cover by good-I-boxes

Let `Omega` be the negative-energy collision-free set, `K subset Omega` compact, `T < min_K T*`. Put
`B(y0) = { I(t,y0) : I' = 0, t in [0,T] } union {I(0,y0), I(T,y0)}`.

**Lemma 1 (finite bad set).** `B(y0)` is finite (`I'` analytic; if not identically zero it has
finitely many zeros on `[0,T]` by T4, plus the two end values; if `I` is constant, one value).

**Lemma 2 (good `S` is open in `y`).** Let `S` not in `B(y0)`. There is a neighbourhood `N` of `y0`,
an integer `m >= 0`, and analytic `tau_1 < ... < tau_m` on `N` such that for every `y in N` the
`S`-crossings are exactly `tau_1(y), ..., tau_m(y)`, all simple, with `|I'| >= eps > 0` and the same
sign pattern and count as at `y0`. Proof: zeros at `y0` are simple; small end-sign intervals persist
under perturbation (checked: `a_simple_crossing_keeps_its_sign_at_the_left_end`,
`a_simple_crossing_keeps_its_sign_at_the_right_end`); the rest of `[0,T]` keeps `|g| >= eta > 0`;
IVT gives the crossings, monotonicity makes them unique, the analytic IFT makes `tau_k` analytic.

**Theorem (finite cover).** `K` is covered by finitely many open boxes `N_b`, each with an I-level
`S_b` good on `N_b`, a count `m_b` and a bound `eps_b > 0`; then `eps = min_b eps_b > 0` is a uniform
floor on `|I'|` at every crossing
(`the_minimum_of_finitely_many_positive_cell_bounds_is_positive`). Proof: choose `S(y)` in the
allowed I-range outside `B(y)` (Lemma 1 shows the bad set is finite), take `N(y,S(y))`, extract a
finite subcover by compactness. Named `sorry` `the_finite_good_S_box_cover`.

**Limits.** (i) `S_b` and `eps_b` come from an existence argument; the cover is a mathematical
existence, not an algorithm. (ii) The end values `I(0,y0)`, `I(T,y0)` must be excluded from `S`.
(iii) The cover is on **I**-levels; the bridge to **R**-levels is section 9.

## 7. Part F. The label-free inertia section

* **Analytic, positive.** `I` is a polynomial in the positions, which are analytic off collisions, so
  `I` is real analytic on `[0,T*)`. `I = 0` forces a triple collision, excluded.
* **Lagrange-Jacobi form.** `sum_{a<b} m_a m_b (x_a-x_b)^2 = M sum_i m_i |x_i|^2 - |sum_i m_i x_i|^2`;
  at the centre of mass the last term vanishes (`the_lagrange_jacobi_form_of_I`,
  `the_lagrange_jacobi_form_at_the_centre_of_mass`).
* **Second derivative.** `I'' = 4T + 2V = 2T + 2E = 2T - 2W` (`the_pair_kernel_does_the_euler_step`,
  `the_second_derivative_is_two_T_plus_two_E`).
* **Split.** For each labelling `(ij;k)`, `I = mu_ij r_ij^2 + mu_k R_k^2` (checked concretely,
  `the_far_part_is_at_most_I_and_the_pair_part_closes_it`), the identity the bridge uses.
* **Bad levels.** The set `{S : I(t)=S, I'(t)=0}` is countable; on a window it is finite (Lemma 1).
* **No label.** `I` is one number, the same in every labelling, so `{I = S}` carries no (H-lab),
  (H-jump) or (H-simple). This is the convenience of the label-free section.

## 8. Grazing: what "covering grazing exits" can and cannot mean

The assigned statement says the enclosure covers "3D and grazing exits". It is half true:

1. **A grazing gap minimum is covered.** A tangential gap minimum still satisfies `lowgap > d`
   (Part B, B3): the minimum is bounded, not located.
2. **A grazing section exit is NOT covered.** A crossing with `J = 0` is not transversal: the cell
   test fails, interval Newton has no `lo > 0`, and `tau` need not be continuous. This is the
   boundary where `Q` splits between the compact tail NB and the collision/escape alternatives
   (node T3), not this finite certificate.

So the literal clause is corrected to: "covering 3D, and a grazing gap minimum; transversal section
exits only, grazing section exits excluded."

## 9. The I-vs-R bridge: level alignment (given J4) and sign obstruction (proved)

The finite cover (Part E) is on levels of the label-free `I`, but the S2 launch condition is the
labelled `R_far = S1` crossing. The earlier version of this file called this an unshown hand join,
repairable by "carrying the additive constant `mu_ij rho0^2`". **That reading is incomplete.** The
bridge is two independent questions:

### A. The level alignment (proved given join J4)

For the labelling `(ij;k)`, the source identity is `I = mu_k R_k^2 + mu_ij r_ij^2` for the same
number `I` (Part F). Let `rho0 = 3 max_{a<b}(m_a m_b)/W`, `W = -E > 0`; the pair complementary to the
far body is the closest one beyond `S1`, so `r_ij <= rho0` (join J4). Then

    I >= mu_k S1^2 + mu_ij rho0^2  and  r_ij^2 <= rho0^2
      ==>  mu_k R_k^2 = I - mu_ij r_ij^2 >= I - mu_ij rho0^2 >= mu_k S1^2  ==>  R_k >= S1.

This is a proved inequality **given the join J4** (`the_level_that_forces_the_launch_radius`); the
hypothesis `r_ij <= rho0` is the join, so the level alignment is not gate-free either. So the correct
I-level for a launch radius `S1` is `S = mu_k S1^2 + mu_ij rho0^2`, **not** `S1`.

**Correction of the `[S1, 2 S1]` clause.** The literal clause "good `S_i` in `[S1, 2 S1]`" is thus
misaligned by a square: for equal masses `mu_k = 2/3`, `mu_ij = 1/2`, the required level
`(2/3) S1^2 + (1/2) rho0^2` exceeds `2 S1` for `S1 >= 4`
(`the_aligned_level_lies_outside_the_S1_doubling`). Conversely a level genuinely in `[S1, 2 S1]`
forces `R_k >= sqrt((S1 - mu_ij rho0^2)/mu_k) ~ sqrt(S1/mu_k)`, not `R_k >= S1`. The clause must be
stated on `I`, roughly `[mu_min S1^2, 2 mu_max S1^2 + mu_pair rho0^2]`, not `[S1, 2 S1]`.

### B. The sign obstruction (proved)

The level is not the only mismatch. For masses `(1,1,1)` and labelling `(12;3)`, `mu_ij = 1/2`,
`mu_k = 2/3`, so `I = (1/2) r^2 + (2/3) R^2` and, differentiating, the exact identity

    I' = r r' + (4/3) R R'          (the_kinematic_identity_for_three_equal_masses).

The section `I = S` is label-free, but its derivative mixes the inner-pair term `r r'` with the
far-body term `(4/3) R R'`: the **sign of `I'` is not the sign of `R'`.**

**Exact rational witness** (`the_exact_state_has_a_rising_I_and_a_falling_launch_radius`). Masses
`(1,1,1)`, centre of mass at rest in position **and** velocity:

    x1 = (-5/6, 0)  v1 = (-1/3, 0)
    x2 = ( 1/6, 0)  v2 = ( 2/3, 0)
    x3 = ( 2/3, 0)  v3 = (-1/3, 0)

Then `r_12 = 1`, `r_12' = 1`, `R_3 = 1`, `R_3' = -1/2`, `I = 7/6`, `I' = 1/3`. So `I' = 1/3 > 0`
(an **upward** tempo on the label-free section) while `R_3' = -1/2 < 0` (the far body is still
**falling**). An upward `I`-crossing therefore does **not** certify an outward `R`-trip.

**The obstruction is not a small-level accident.** Scaling every position by `lam > 0` and keeping
the velocities gives `I -> lam^2 (7/6)`, `I' -> lam/3 > 0`, `R' -> -1/2`
(`the_sign_mismatch_survives_any_level`). So for **every** level `S > 0` there is an exact state
(`lam = sqrt(6 S/7)`; the coordinates are rational exactly when `lam` is rational, and the base state
`lam = 1` is rational) with `I = S`, `I' > 0`, `R' < 0`. No choice of `S` makes an upward
`I`-crossing the same as an outward `R`-trip. (For `lam > 11` the scaled state has `E > 0`; the base
witness is the one with `E = -10/3 < 0`, so the obstruction already holds inside the negative-energy
set.)

**Inequality form** (`an_upward_crossing_bounds_the_launch_rate_only_from_below`). With `I' >= 0` and
`r r' <= B`, `(4/3) R R' = I' - r r' >= -B`, i.e. `R' >= -(3/4) B / R`. An upward `I`-crossing
bounds `R'` only from **below** by a possibly negative number; it never forces `R' >= 0`. The sign
mismatch is exact, not a rounding.

### C. The corrected interface

Two honest routes, either of which repairs the bridge:

1. **Label the section.** Apply the box transversality certificate (Part C) directly to the labelled
   section `f = R_k - S1`. The seven-step proof uses only analyticity and `F_t >= eps`, so it
   transfers verbatim (section 4); `R_k` is analytic off collision (join J1). Only the constants
   change. The label `k` is a discrete, locally constant datum beyond `S1` (the nearest pair is
   strict there, B5), so no (H-jump) is introduced.
2. **Keep the label-free section and add a second gate.** Certify the `I`-crossing of level
   `S = mu_k S1^2 + mu_ij rho0^2` (part A) **and** `R_k' >= 0` at the crossing (a second cell test on
   the labelled `R_k`). Part A gives `R_k >= S1`; the second gate gives the outward direction. The
   label-free advantage (no (H-jump)) is thus not free: it costs a second gate that reads the label.

**What is now established.** The bridge is not a gate-free conversion. With the additive constant
alone, one has only `R_k >= S1` at an upward `I`-crossing if one ignores the direction, and the
direction can fail (exact witness above). The finite certificate is a valid certificate about
**I**-crossings; to certify the **labelled launch** one adds (route 1 or route 2 above).

## 10. What the four pieces give S2, and what they do not

**Give.** For a compact `K` of exact starts whose orbits keep every gap `>= d` on a common window and
exit outward transversally: a finite, exactly checkable certificate of (i) the gap floor over the
window, (ii) an exit box of any chosen width with the exit time and state Lipschitz in the start,
(iii) a uniform `eps > 0` on `|I'|` at the crossings, and (iv) the analytic label-free section with
finitely many bad levels. With section 9 this becomes a launch certificate on `K` after route 1 or 2.

**Do not give.**

* **Case (b), the infinite compact tail.** `NB(d, S1)` for a rational non-homographic start is
  untouched; that is `spin_floor_for_all_time` and `is_kind_O_empty_in_case_II` of `CORE-c5-s2tail.md`.
* **A cost bound or `N`.** The certificate exists for one fixed `K`; `N`, `eps_b`, `S_b` are not
  bounded as functions of the data. `K` may shrink without limit.
* **T3.** No witness for every rational input; a semi-decision on a window, not a decision.
* **Completeness at a grazing crossing** (section 8).
* **Effectivity of the cover** (section 6) and **unqualified label-freeness of the launch** (section 9).
* **Chaining windows.** The box width multiplies by a Gronwall factor per window; that is node K/M1.

## 11. What is proved, what is conditional, what is not shown

| Piece | Kind | Where |
| --- | --- | --- |
| Augmented field polynomial, degree 5, constraint invariant | proved, checked | section 2 |
| Box gap floor is a true floor, any D | proved, checked | section 3 |
| Step bound monotone in h; width pushable below eps | proved, checked | section 3 |
| Picard inclusion; Lagrange remainder; compactness constants | named textbook sorry | section 3 |
| Box transversality: analytic upward crossing, count bound | proved by hand (7 steps) | section 4 |
| The certificate transfers from `f = I` to `f = R_k` | reading of Steps 1-7 (trivial arithmetic checked) | section 4, 9 C |
| Explicit Lipschitz constants `G/epsX`, `Lam + Fmax G/epsX` | proved, checked | section 4 |
| Interval Newton containment and contraction | proved, checked (given T5) | section 5 |
| Finite good-I box cover | proved by hand (given T3, T4) | section 6 |
| Inertia section analytic, label-free, finite bad levels on a window | proved (given T3, T4) | section 7 |
| Grazing gap minimum covered; grazing section exit excluded | proved / boundary | section 8 |
| **Bridge (A): the level that forces `R_k >= S1`** | **proved, checked, given the join J4** | section 9 A |
| **Bridge (B): upward `I`-crossing does not force `R_k' >= 0`** | **proved, checked, exact witness** | section 9 B |
| Two routes to repair (labelled section, or second gate) | stated | section 9 C |

## 12. The precise obstruction to strict closure

`strict_closed = false`, and this is now located, not hand-waved. The single obstacle is that the
finite certificate is a statement about the **true continuum orbit**, while chemlean checks only
polynomial and rational-arithmetic identities. The bridge from finite rational interval checks to the
true orbit is exactly the seven named `sorry`s (section 13): Picard-Lindelöf's a priori enclosure;
the Lagrange remainder; the compactness constants; the real-analytic flow and the analytic IFT; the
finitely-many-zeros fact for a non-zero analytic function; and the Moore-Krawczyk interval Newton
with its derivative enclosure. None is a polynomial identity, so no chemlean program can prove one,
and no amount of interval arithmetic replaces them — they are what makes an accepted interval check a
statement about a real solution. Everything not on that list apart from the disclosed join J4 is
shown: in particular the bridge, the one non-textbook step the earlier version carried as a join, is
now the sign obstruction proved with an exact witness plus the level alignment proved given J4
(section 9).

## 13. Program result and sorries

`uv run chemlean three_bodies/leaves/b4-s2-tail-validated-segment-and-enclosure.chem.py` prints
`not finished (39 theorems; resting 7 on sorry, 24 on assumptions)`. The 24 "on assumptions" are the
`given(...)` side conditions (hypotheses, not gaps). `--sorries` lists exactly these seven:

1. `picard_a_priori_enclosure_gives_existence_and_inclusion` (textbook; Part B).
2. `lagrange_remainder_encloses_the_taylor_step` (textbook; Part B).
3. `validated_enclosure_convergence` (constants by compactness; Part B).
4. `analytic_flow_and_implicit_function_theorem` (textbook; Parts C, F, and the bridge).
5. `analytic_finite_zeros_on_a_compact_interval` (textbook; Part F).
6. `the_interval_extension_of_the_derivative_brackets_the_mean_value_slope` (textbook; Part D).
7. `the_finite_good_S_box_cover` (compactness + sorries 3, 5; Part E).

The joins made only by reading are listed in the header (J1-J4). The one that is a mathematical step
and not a textbook fact was the I-vs-R bridge; its sign half is now proved (exact witness), and its
level half is proved given the smaller geometric join J4 (the far body's complementary pair is the
closest pair, hence `r_ij <= rho0`). J4 itself is still a join, so the bridge is not fully
gate-free.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-validated-segment-and-enclosure.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-validated-segment-and-enclosure.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-validated-segment-and-enclosure.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-validated-segment-and-enclosure.chem.py
```

The first reports 39 theorems, 7 on `sorry`, 24 on assumptions; the second lists the seven above;
ruff passes and the file is formatted. No float run. No other file was edited. Nothing was committed.
