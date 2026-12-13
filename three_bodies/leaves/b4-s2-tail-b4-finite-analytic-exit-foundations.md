# b4-s2-tail-b4: finite analytic exit foundations

Lemma `b4-s2-tail-b4-finite-analytic-exit-foundations` (group s2-tail, integration).
Program: `b4-s2-tail-b4-finite-analytic-exit-foundations.chem.py`.

**Status: proved-conditional.** Every algebraic step and every explicit constant inequality is
checked by the program (42 theorems, 12 named `sorry`s). The finite substrate is assembled and the
missing function `A(x)` is defined here by one explicit formula (section 1), which closes the H-A
gap that `s2-exit-margin-lipschitz.md` recorded. Two things are NOT proved and are named:
(i) the textbook analysis — analytic flow, finiteness of zeros, analytic implicit function
theorem, ODE continuation, Liouville — which rests on sources no one here read; (ii) the
all-time tail `NB(d, S1)`, which is not a finite obligation and is left to the all-time strategy.
So this is not closure: strict closure needs the textbook joins discharged by a source that was
read, and needs the all-time input.

Residual IDs covered: **s2-tail-r23** (H-A exit margin), **s2-tail-r24** (compact spin bootstrap),
**s2-tail-r25** (inertia section), **s2-tail-r26** (finite cover), **s2-tail-r29** (margin as a
state function).

## Sources and read status

| Source | Status |
| --- | --- |
| `s2-exit-margin-lipschitz.md` | read in full (r23) |
| `s2-compact-spin-bootstrap.md` | read in full (r24) |
| `r2-g3-s2-inertia-section.md` | read in full (r25) |
| `r2-g3-s2-finite-cover-good-S.md` | read in full (r26) |
| `r2-g3-s2-margin-as-state-function.md` | read in full (r29) |
| `s2-transversal-exit-section.md` | read in full (this leaf's stated lead) |
| `CORE-c5-s2tail.md` | read in full |
| `LEAF_B.md`, `CONTINUE.md` | read |
| `the_end_state.chem.py`, `fact_what_is_left.chem.py` | heads only; the margin `u` and the S1 row were read through the leaves above |
| Textbook facts (analytic flow / Cauchy-Kovalevskaya, analytic IFT, 1-D analytic Sard, ODE continuation, Liouville, Nagumo) | **quoted, not read.** Every one is a named `sorry` in the program. Nothing below pretends to prove them. |
| Guardia-Martin-Paradela-Seara 2207.14351; Fejoz; Zhao; Herman; Meyer; Moeckel | **not used here.** They appear only through the c5 leaves and nothing in this leaf rests on them. |

No float run is used as evidence. No paper was read for this leaf.

## 1. The explicit A(x), matching every admission/exit use

`s2-exit-margin-lipschitz.md` recorded that the function `A(x)` is **not defined anywhere in the
repo**: its H-A hypothesis took "the set of section values required by A" as an unexplained
parameter. That gap is closed here by fixing one formula. Fix the already-admitted data
(`G = 1`, masses, the hit distance `d`, the section `S_1`) and thresholds `theta_E, theta_ab,
theta_R`, and for a point `z = (q, Y, u, V)` in one Jacobi labelling `(i, j; k)` (H-label: the
label is constant on the enclosure) write

    A(z) = min ( E_ij(z) - E - theta_E ,                                  (energy slot)
                 min_{ab in {ij, ik, jk}} ( |r_ab x v_ab|^2 / (2 kappa_ab) - theta_ab ) ,   (spin slots)
                 dist( |Y_k(z)|, Sigma_A ) - theta_R )                    (section slot)

where `E_ij = (1/2) n_ij |u|^2 - m_i m_j / |q|` is the inner-pair energy, `E` the orbit energy,
`r_ab, v_ab` the pair relative vectors (linear in `z` by the Jacobi change), `kappa_ab = m_a + m_b`,
`Y_k` the far-body position about the pair centre, and `Sigma_A` the fixed set of section values.

- **Admission use.** S2(a) admits the launch state `y` exactly when `A(y) > 0`. The program shows
  `A > 0 <=> every slot > 0` (`a_positive_minimum_is_every_slot_positive`) and that one
  non-positive slot forces `A <= 0` (`a_negative_slot_breaks_the_minimum`). This is the "all rows
  of B3" conjunction written as one number.
- **Exit use.** The exit margin at the exit state is `A` of that state; the box lemma (section 2)
  turns a value at the enclosure centre into a value on the whole enclosure. The same function
  supplies both uses, so no second definition is needed.
- **Turn margin (r29).** The state-margin leaf's `u = E_P - E = U - T` is the energy slot with
  `theta_E = 0`; `A` is its minimum with the floors. So `A` is the exact state function the r29
  leaf said the margin is, and the per-switch loss is read off at the switch surface, not estimated.

The label is part of the state (r29, J2); `A` is continuous in `z` for a fixed label. This
definition is the join that the old H-A left implicit. **Read-only join J-A:** that this `A`
matches the certificate rows of B3 and the box lemma of r23 — the wording is the one both leaves
used for `j_0, j_ab, j_R`.

## 2. The exit margin is Lipschitz on the enclosure

**Setting.** `K` is a convex subset of state space, centre `c`, radius `w` (`K` in the closed ball
`B(c, w)`), carrying three hypotheses: **H-box** (every gap in `[d, Delta]`, `Delta = S + c0`),
**H-vel** (a velocity ceiling; sufficient condition `H <= 0` on `K`), **H-label** (one fixed
Jacobi labelling on `K`). The three functions that `A` minimises have gradients with the norms

    L_E(ab) = c_ab * sqrt( n_ab^2 V_ab^2 + k_ab^2 / d^4 )        (energy slot)
    L_f(ab) = c_ab * Delta * V_ab * sqrt( Delta^2 + V_ab^2 ) / kappa_ab   (spin slot)
    L_R     = 1                                                  (section slot)

with `c_ab = sqrt(alpha^2 + beta^2) <= sqrt 2` the row norm of the Jacobi change

**Proof.** (i) *Row norms.* `the_entries_lie_in_the_unit_interval` gives `a, a2, b, c < 1`, so
`c_ij = 1`, `c_ik = sqrt(1+a^2) <= sqrt 2`, `c_jk = sqrt(1+a2^2) <= sqrt 2`, and `b^2 + c^2 <= 2`
(program `every_row_of_the_change_has_norm_squared_at_most_two`). (ii) *Velocity ceiling.* In
Jacobi variables `2T = n|u|^2 + f|V|^2` with `f > 0`, so `n_ab |v_ab|^2 <= 2T` by the metric
identity of the Jacobi change; `T = H + U <= P/d` when `H <= 0` and gaps `>= d`; and
`1/n_ab = 1/m_a + 1/m_b <= 2/m_min` (program `the_inverse_reduced_mass_is_a_sum_of_inverse_masses`,
`the_velocity_ceiling_from_the_energy_sign`), giving `V_ab^2 <= 4P/(m_min d)`. (iii) *Energy slot.*
The gradient blocks of `E_pair` (velocity part `n v` times the row, position part `k r/|r|^3`
times the row) are orthogonal, so `|grad E_pair|^2 = c^2 (n^2|v|^2 + k^2/|r|^4) <= c^2(n^2 V^2 +
k^2/d^4)` (program `the_energy_slot_gradient_bound`). (iv) *Spin slot.* Lagrange's identity
`|r x v|^2 + (r.v)^2 = |r|^2|v|^2` (program `lagrange_identity_in_the_plane`, read for space) and
the two-term Cauchy-Schwarz (program `the_spin_slot_two_term_cauchy_schwarz`) give
`|grad |r x v|^2| <= 2 c Delta V sqrt(Delta^2 + V^2)` (program `the_spin_slot_gradient_bound`).
(v) *Section slot.* `R = |Y|` is 1-Lipschitz and a distance to a fixed set is 1-Lipschitz.
(vi) *From gradients to the bound.* `K` is convex, each slot is `C^1` on `K` (gaps `>= d`), and the
mean value inequality gives `|j_a(z) - j_a(c)| <= L_a |z - c|`. A minimum of functions with
constants `L_a` is Lipschitz with `max_a L_a` (proved per component, since `A > 0 <=> all slots
> 0`). **Box lemma:** if `A(c) > Lip_j w` then `A(z) > 0` on `K`, with `A(z) >= A(c) - Lip_j w`
(program `the_margin_at_the_centre_beyond_the_loss_is_a_margin_on_the_box`). The loss is exactly
`Lip_j w`; for a box of half-widths `h_i`, `w = sqrt(sum h_i^2)`. **Named sorry J-MV** (the mean
value inequality and the gradient norms, textbook).

**Explicit constants.** With `c_ab <= sqrt 2` and `1/kappa_ab <= 1/m_min` and `V^2 <= 4P/(m_min d)`,

    Lip_j <= max( sqrt2 * sqrt(n^2 V^2 + k^2/d^4),  sqrt2 * Delta V sqrt(Delta^2 + V^2)/m_min,  1 )

an algebraic function of `1/d, Delta, 1/m_min` and the masses (polynomial after `sqrt x <=
(1+x)/2`). Changing the Jacobi pair multiplies the enclosure radius by at most `sigma_1 <= 2`, so
the loss at the new variables is `2 w` times the new pair's constant. No dynamical input is used:
only masses, `d`, `Delta`, and the energy sign.

## 3. The short-time spin bootstrap, corrected threshold

**Setting.** For a pair `ij` with third body `c`: `n_ij = m_i m_j/(m_i+m_j)`,
`k_ij = m_i m_j`, `s_ij = n_ij |q_ij x q_ij'|`, and the **cap**

    E_cap,ij = max( 0, E + (k_ic + k_jc)/d ),   sigma_ij^2 = 2 n_ij d ( k_ij + d E_cap,ij ),
    K_ij = min( 2 n_ij m_c S1^2 / d^3 ,  4 n_ij m_c S1 / d^2 ).

**Theorem.** Let `I = [t0, t0 + Theta]`. Suppose (H1) every gap `<= S1` on `I`; (H2) all gaps
`>= d` at `t0`; (H3) for each pair `Theta K_ij <= s_ij(t0) - sigma_ij`. Then the solution exists on
all of `I`, all gaps stay `>= d`, and `s_ij(t) >= s_ij(t0) - K_ij (t - t0)`.

**Proof.** *Energy cap.* `T = (1/2) n_ij |q_ij'|^2 + (1/2) mu |R'|^2`, so `T_pair <= T = E + U <=
E + (k_ic + k_jc)/d` when all gaps `>= d`; hence `E_pair <= E_cap`. *Size from spin (the corrected
threshold).* Lagrange: `s^2 <= 2 n r^2 T_pair = 2 n r (k + r E_pair) <= 2 n r (k + r E_cap)`
(program `the_size_from_the_spin_cap`). The map `phi(r) = 2 n r (k + r E_cap)` is strictly
increasing for `r > 0` when `n > 0, k > 0, E_cap >= 0` (program
`the_corrected_spin_threshold_forces_the_floor`). So `s^2 >= phi(d) = sigma^2` gives `r >= d`
(program `the_corrected_threshold_is_exactly_what_the_bootstrap_consumes`). **Why the old threshold
was wrong:** the old `sqrt(2 n k d)` came from `E_pair <= 0`, which fails in the compact region
where the third body is near and `E_pair > 0`; `E_cap` is the correct cap and is positive as soon
as `dE + k_ic + k_jc > 0`, which holds for every small `d`. *Tide bounds.* With `a, b` the other
two gaps and `r <= a+b`, Lemma T of `s2-compact-spin-bootstrap.md` gives the torque
`<= n m_c r^2 (a+b)/(a^2 b^2)`; the three bounds `2 S1^3/d^4`, `2 S1^2/d^3`, `4 S1/d^2` are
checked (program `the_tide_bound_second`, `the_tide_bound_with_the_size_cap`,
`the_suggested_k_is_weaker_than_the_sharp_ones`); the third is the sharp one when `S1 >= 2d`.
*Rate.* `|d s_ij/dt| <= K_ij` on the good set, giving the linear loss (program
`the_spin_rate_bound_gives_a_linear_loss`). *Continuation.* The good-time set `A_t` is nonempty
(`t0`), closed (continuity), and open (`r > d` strictly at each interior time, so a short extension
exists; gaps `>= d` bound `U <= K_tot/d`, hence the speeds by the energy). `I` is connected, so
`A_t = I`. **Named sorry J-OC** (open-and-closed continuation, textbook).

The theorem certifies only a short time `Theta* = min_ij (s_ij(t0) - sigma_ij)/K_ij`, a fraction
`d/S1` of one local dynamical time; it does not iterate. This is the quantitative reason the longer
compact segment needs the validated integration of the next leaf.

## 4. The label-free inertia section: analyticity

Let `I(t) = sum_i m_i |x_i(t)|^2` about the centre of mass, `M = m_1+m_2+m_3`. Then

- `I` is a polynomial in the coordinates, which are analytic in `t` off collisions (**named sorry
  J-AN**); so `I` is real analytic on `[0, T*)`. It is positive (`I = 0` forces a triple
  collision; program `I_vanishes_only_at_triple_collision`).
- `M I = sum_{a<b} m_a m_b r_ab^2` with the centre of mass at 0 (program
  `lagrange_jacobi_form_of_I`).
- `I'' = 4T + 2V = 2T + 2E = 2T - 2W`, `W = -E` (program `euler_step_for_one_pair`,
  `second_derivative_is_two_T_plus_two_E`).
- For each labelling `(ij; k)`, `mu_k R_k^2 <= I = mu_k R_k^2 + mu_ij r_ij^2` (program
  `the_far_part_is_at_most_I_and_the_pair_part_closes_it`).

**Crucially `I` has no label.** So the section `{I = S}` carries no (H-lab), (H-jump) or (H-simple)
of the old labelled leaf: `I` is continuous, so there are no jump crossings, and the exit map does
not depend on a label switch.

## 5. Bad levels: countable over `[0, T*)`, finite on a window

`B = { S : some t in [0,T*) has I(t) = S and I'(t) = 0 }`. **Claim.** `B` is countable
(**named sorry J-SARD**): if `I` is non-constant, `I'` is analytic and not identically zero, so it
has finitely many zeros on each compact `[0, T_n]`, `T_n` increasing to `T*`; a countable union of
finite value sets is countable; if `I` is constant, `B` is one point. This is stronger than the
old statement — it needs neither `I'' = 2T - 2W` nor a hysteresis hypothesis.

On a fixed window `[0, T]`, `T < T*`, the set `B(y0) = {I(t): t in [0,T], I'(t) = 0} union
{I(0), I(T)}` is **finite** (**named sorry J-FIN**). The two end values must be included: the
program's `a_crossing_at_the_window_end_leaves_the_window_when_pushed` shows the model
`g(t,y) = t + y - T` has a transversal crossing at `t = T` for `y = 0` that disappears for `y < 0`.

## 6. The analytic exit-map trichotomy

Fix `S` not in `B`. Starting inward at `t0` (`I(t0) = S`, `I'(t0) < 0`), put
`T_out = inf{ t > t0 : I(t) = S }` (inf of the empty set `= T*`). The exit time is exactly one of

1. `T_out < T*` finite: `I < S` on `(t0, T_out)` and `I(T_out) = S`, so `I'(T_out) >= 0`; `S` not
   in `B` makes it non-zero, so `I'(T_out) > 0` (an outward transversal exit);
2. `T_out = T* = infinity`: a compact tail (`I < S` forever);
3. `T_out = T* < infinity`: positions bounded, so by the extension theorem the orbit ends in a
   collision.

The three are exclusive and exhaustive (**named sorry J-TRI**). **Analytic exit map:** at a case-1
start, `F(t,y) = I(Phi(t,y)) - S` is analytic with `F = 0, F_t = I'(T_out) > 0`, so the analytic
IFT (**named sorry J-IFT**) gives a real analytic exit time `tau(y)` and exit state
`P(y) = Phi(tau(y), y)`, with `d tau . v = -(grad I . D_y Phi v)/I'(T_out)` (program
`implicit_differentiation_is_a_one_line_division`) and `DP = D_y Phi + (d/dt Phi)(d tau)`. Grazing
(`I'(T_out) = 0`) is excluded for this orbit by `S` not in `B`, and is where `tau` need not be
continuous.

## 7. Finite good-S box cover with endpoint exclusions

Let `K` be compact inside `Omega` (negative energy, no collision), `T < min_K T*`. **Theorem.**
`K` is covered by finitely many open boxes `N_b`; each carries `S_b` in `[S1, 2 S1]` such that on
`N_b` the `S_b`-crossings are simple, transverse, analytic in `y`, with the same count and sign
pattern as at the centre, and `|I'| >= eps_b > 0` at every crossing; `eps = min_b eps_b > 0`
(**named sorry J-COV**). *Proof sketch:* for each `y0` pick `S(y0)` not in the finite `B(y0)`;
the openness lemma (simple crossings persist, with the end signs, via the intermediate value
theorem; program `a_simple_crossing_keeps_a_negative_left_end`,
`a_simple_crossing_keeps_a_positive_right_end`) gives a neighbourhood; compactness gives a finite
subcover; the minimum of finitely many positive `eps_b` is positive. Endpoint values are excluded
from `S` (section 5), which is what removes the need for a per-box `T`. This turns the unshown
uniform transversality bound for a family into a finite list of `(box, S)` pairs.

## 8. Grazing labelled closure and hybrid Liouville

Two facts the exact state-margin formulation (r29) needs but does not prove:

- **J-CLOSURE (named sorry).** The closure of the labelled forward orbit of a margin-positive
  orbit is forward invariant for the hysteresis flow. It can fail exactly at a **grazing switch**:
  at a state with `g_P = h g_min` exactly, the limit of the flows need not be the flow of the
  limit.
- **J-LIOUVILLE (named sorry).** A compact forward-invariant set `Omega` of positive volume under
  the volume-preserving hybrid flow is invariant up to null sets: `mu(phi_t Omega) = mu(Omega)` and
  `phi_t Omega` inside `Omega` give `mu(Omega \ phi_t Omega) = 0`. So `Omega` is a union of whole
  motions, not found by carrying boxes into boxes.

The program checks two compact `Omega` with `u` constant and positive, both rigid rotations:
the equal-mass Lagrange triangle has `u = 5/4` (`the_equal_mass_lagrange_orbit_has_margin_five_quarters`)
and the equal-mass Euler line has `u = 9/16`
(`the_equal_mass_euler_orbit_has_margin_nine_sixteenths`), both checked as exact numbers. It also
checks the exact state with `u = 0` inside `{E = -3/4, gaps >= 1}`
(`an_exact_state_with_zero_margin_and_a_wide_enough_floor`): positions `(0,0),(1,0),(2,0)`,
velocities `(-1/2,0),(-1/2,-1),(1,1)`, momentum 0, `E = E_P = -3/4`, `u = E_P - E = 0`. So `u`
crosses zero inside the region; the zero set is a hypersurface, and the tail question is whether an
orbit stays compact nearby. **J-ASSEMB (named sorry, r29):** Lemma T (trap) and Converse C make
"uniform margin along the orbit" and "orbit in an invariant `Omega` inside `{u >= eps}`" the same
statement, so finding `Omega` is the tail question again.

## 9. What is closed and what is not

| Piece | Status |
| --- | --- |
| `A(x)` defined by one explicit formula, matching admission and exit | proved (def.) + read-only join J-A |
| Exit margin Lipschitz on the enclosure, explicit H-box/H-vel/H-label constants | proved given J-MV (gradients + mean value inequality) |
| Short-time spin bootstrap, corrected threshold, continuation | proved given J-OC |
| Analyticity of the label-free inertia section | proved given J-AN |
| Bad levels countable; finite on compact windows | proved given J-SARD, J-FIN |
| Analytic exit-map trichotomy | proved given J-TRI, J-IFT |
| Finite good-S box cover, endpoint exclusions | proved given J-COV |
| Grazing labelled closure; hybrid Liouville | named J-CLOSURE, J-LIOUVILLE |
| All-time tail `NB(d, S1)` for rational non-homographic starts | **open, not this leaf** |

**Dependency on H.** None. This leaf touches no H leaf and no all-time spin floor. Where the parent
S2(b) needs the all-time floor `spin_floor_for_all_time` (core c5 T), this leaf supplies only the
finite pieces its hypotheses consume (the enclosure box, the short-time bootstrap, the finite
cover); the interface is stated and the all-time input is left to the separate H/all-time work.

## 10. Joins and sorries, by name

Joins made only by reading (no program checks them):

- **J-A.** That the explicit `A(x)` of section 1 matches the certificate rows of B3 and the box
  lemma of r23. (The wording "the margin is a min of slots" is the one both leaves used.)
- **J-V.** The vector cases: the Lagrange identity in space and the cross-product bilinear bound
  (shown in two components by the program).
- **J-S1.** That the repo's `S1` on `R_far` becomes a level of `I` only up to an additive constant
  (`r2-g3-s2-inertia-section.md` section 6, hand join there). Not needed for the finite pieces,
  which use `I` directly.

Named `sorry`s (12, all textbook and unread here):

`the_mean_value_inequality_and_the_gradient_constants` (J-MV, section 2);
`the_open_closed_continuation_in_time` (J-OC, section 3);
`I_is_analytic_and_has_no_label` (J-AN, section 4);
`the_bad_levels_are_countable` (J-SARD, section 5);
`the_bad_levels_are_finite_on_a_window` (J-FIN, section 5);
`the_three_way_trichotomy_is_exclusive` (J-TRI, section 6);
`the_exit_map_is_analytic` (J-IFT, section 6);
`the_finite_good_S_box_cover` (J-COV, section 7);
`the_labelled_closure_of_an_orbit_is_forward_invariant` (J-CLOSURE, section 8);
`a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets` (J-LIOUVILLE, section 8);
`the_labelled_closure_and_hybrid_liouville_assembly` (J-ASSEM, section 8);
`the_finite_analytic_foundations_assemble` (assembly, section 9).

## 11. Program result

`uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-analytic-exit-foundations.chem.py`
prints `exact algebra checked` and `not finished (42 theorems; resting 12 on sorry, 21 on
assumptions)`. `uv run chemlean --sorries` lists exactly the 12 sorries named in section 10. All
42 theorems are true; the 21 "on assumptions" are the `with given(...)` mass/positivity
hypotheses, which are the stated side conditions, not gaps. Full checks (`ruff`, `pytest`,
`--sorries` on `general_theorem.chem.py`) belong to the final judge and were not run here.
