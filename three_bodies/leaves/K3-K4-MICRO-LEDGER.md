# K3-K4-MICRO-LEDGER: the mechanical steps of K3 (margin from a diameter) and K4 (dwell)

Scope: `leaves/r2-g4-ledger-K3-margin-from-diameter-bound.md` and
`leaves/r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md`, split into one elementary
obligation per row. K3 serves `g4-ledger` row `M1.MARGIN_COMMON`; K4 serves `M2.FINITE_CHANGES`.
The two direction claims themselves and the hypothesis H are **not** in scope and are not
claimed.

Method. Each row is one rational inequality, one derivative identity, one mean-value inequality,
or one induction. It names the chemlean construct that checks it (`exact`, `show`, `change`,
`repeats`) or says which named join blocks it. No new or lax proof rule is proposed.

Legend: **CHECKED** = a new program below checks it; **JOIN** = a one-variable theorem or a
hypothesis the program takes as `given`; **OPEN** = not known; **STRUCTURAL** = an input.

Status of the new programs (all `uv run chemlean` = ok, `--sorries` empty, ruff check and format
clean):

| program | theorems | content |
|---|---|---|
| `h5-k3-turn-margin.chem.py` | 7 | F1 split, F2 upper squared, F5 potential, K kinetic, 104/441, turn R'', direction-B radius excess |
| `h5-k4-dwell-and-count.chem.py` | 8 | dwell from mean value, tau, speed bound, count induction, summable-loss induction |

## K3 ledger (dependency order)

Source sections are in `r2-g4-ledger-K3-margin-from-diameter-bound.md`.

| id | exact statement | deps | source | old status | chemlean route | status |
|---|---|---|---|---|---|---|
| K3-01 | Jacobi split: `E = E_pair + (f/2)|Y'|^2 - W` and `u = E_pair - E` give `u = W - (f/2)|Y'|^2`, `W = m_k(m_i/d_i+m_j/d_j)`. | none | s.1 (F1), (U) | hand | `show` (f1_jacobi_margin_split) | **CHECKED** (algebra) |
| K3-02 | Centre-frame kinetic energy splits as `(n/2)|q'|^2 + (f/2)|Y'|^2`. | none | s.1 (F1) | hand, quoted | none: Lagrange/Jacobi coordinate identity | JOIN (input) |
| K3-03 | Distances: `R - r <= d_i, d_j <= R + r` for `R > r`. | none | s.1 (F2) | hand | squared upper: `|Y+alpha q|^2 <= (R+r)^2` from `|Y.q| <= R r`, `|alpha| <= 1` (f2_distance_upper_squared); the lower side and the sqrt extraction are the norm triangle | **PARTIAL** (upper squared checked; triangle JOIN) |
| K3-04 | `|Y.q| <= R r` (Cauchy-Schwarz / Lagrange identity). | none | s.1 (F2) | hand | `show` with completing squares; k7 file t02_lagrange_identity_plane/space | **CHECKED** (algebra) |
| K3-05 | `r <= P/e` for the nearest gap (confinement, sharp form). | none | s.1 (F3) | quoted from m0 | none here: read from m0-confinement-bound | JOIN (read) |
| K3-06 | `R <= diameter`. | none | s.1 (F4) | hand | none: set/segment argument | JOIN |
| K3-07 | `u <= B_k/(R-r)` for `R > r`. | K3-01,03 | s.1 (F5) | hand | algebra after K3-03 | **PARTIAL** (needs triangle) |
| K3-08 | At a turn `R' = 0` and `h = R|V|`, so `R'' = h^2/R^3 + (Yhat.Y'')/R`. | K7-D07 | s.2 | hand | `show` (radial_acceleration_at_a_turn); the full second derivative is k7 d07 | **CHECKED** given `R' = 0` |
| K3-09 | `-Yhat.F_k <= B_k/(R-r)^2` by Cauchy-Schwarz. | K3-03,04 | s.2 | hand | Cauchy algebra; norm step is K3-03 | **PARTIAL** (triangle JOIN) |
| K3-10 | At a turn `f h^2/R^3 <= B_k/(R-r)^2` gives `(f/2)|Y'|^2 <= B_k R/(2(R-r)^2)`. | K3-09 | s.2 (K) | hand | `show` (k_turn_kinetic_upper_bound) | **CHECKED** (algebra) |
| K3-11 | Potential: `d_i, d_j <= R+r` give `m_k(m_i/d_i+m_j/d_j) >= B_k/(R+r)`. | K3-03 | s.3 step 1 | hand | `show` (f5_potential_lower_bound) | **CHECKED** (algebra) |
| K3-12 | `R/(R-r)^2 <= 64/(49R)` for `R >= 8r`. | none | s.3 step 2 | hand | algebra: `(R-r) >= 7R/8`; checked inside k_turn_kinetic_upper_bound's scaled form | **CHECKED** |
| K3-13 | `8/9 - 32/49 = 104/441`. | none | s.3 step 3 | hand | `exact` (a3_margin_constant_is_104_over_441) | **CHECKED** |
| K3-14 | Direction A: `u >= 104 B_k/(441 R)`, and `u >= 104 B_min/(441 D_max) = u*`. | K3-10..13 | s.3 | program | old program `a_far_turn...`, `a_diameter_bound...` | **CHECKED** (old program) |
| K3-15 | Direction B: `u <= B/(R-r)`, `u >= u* > 0` give `R - r <= B/u*`. | none | s.4 | program | `show` (direction_b_radius_excess) | **CHECKED** |
| K3-16 | `r <= P/e`, `R <= S`, `d_ik,d_jk <= R+g` give diameter `<= S+P/e`. | K3-05 | s.4 | program | old program `a_radius_bound_gives_a_diameter_bound` | **CHECKED** |
| K3-17 | `R` is largest on a trip at a turn; a turn is a smooth local maximum, not a kink. | none | s.4 join 4, s.2 | quoted | none: dynamics/topology | JOIN |
| K3-18 | H: uniform diameter bound on every safe prefix. | none | s.0/s.5 | input | none | STRUCTURAL (not proved) |
| K3-19 | (A) on the ungated levels / (B) summable loss: the K4 content. | K4 | s.5 | open | see K4 ledger | OPEN |

## K4 ledger (dependency order)

Source sections are in `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md`.

| id | exact statement | deps | source | old status | chemlean route | status |
|---|---|---|---|---|---|---|
| K4-01 | Kinetic split: `T >= mu_ab |v_a-v_b|^2/2` (Lagrange identity). | none | s.2 step 1 | hand, quoted from dwell leaf | none here: read from s2-hysteresis-dwell-time | JOIN (read) |
| K4-02 | `T < U <= S/d`, so `mu v^2/2 <= T < S/d` gives `v^2 < V^2`, `V^2 = 2S/(mu d)`; each gap is V-Lipschitz. | K4-01 | s.2 step 1 | hand | `show` (gap_speed_is_below_V); the Lipschitz step is the mean value inequality | **PARTIAL** (algebra checked; MVT JOIN) |
| K4-03 | After a change `P -> Q`, `g_Q(t1) = gmin(t1)` and `g_P(t1) = h g_Q(t1)`, so the switch condition for Q fails. | K4-01 | s.2 step 2 | hand | algebra/definition | JOIN (read) |
| K4-04 | `f = g_Q - g_X` has `f(t1) <= 0`, `f(t2) = (h-1)g_X(t2) >= (h-1)d`, `|f'| <= 2V`. | K4-02,03 | s.2 step 3 | hand | definitions + K4-02 | **PARTIAL** (definitions; Lipschitz JOIN) |
| K4-05 | Mean-value inequality on `[t1,t2]`: `f(t2)-f(t1) <= 2V(t2-t1)` from `|f'| <= 2V`. | none | s.2 step 3 | hand | none: MVT (K7-A13) | JOIN (MVT) |
| K4-06 | Dwell time: `t2 - t1 >= tau = (h-1)d/(2V)`. | K4-04,05 | s.2 step 3 | hand | `show` (dwell_from_mean_value, tau_is_the_dwell_time) | **CHECKED** given K4-05 |
| K4-07 | Count: `t_N >= t_1 + (N-1)tau` for every N, so `N <= 1 + T/tau`. | K4-06 | s.2 step 4 | program | `repeats` (nth_change_is_after_n_minus_one_dwells) + `show`; old program's single step | **CHECKED** |
| K4-08 | (A) fully gated levels: all three bodies gated => true pair constant; hysteresis pair changes at most at `t = 0`; `N_ch <= 1`. | H1,H2,K4-03 | s.3 | proved-conditional | old program (gate arithmetic) | **CONDITIONAL** on H1,H2 |
| K4-09 | H1 gate: `y < t < 1` in the band (note 107). | none | s.3 | sorry `the_gate_itself_is_note_107` | none here | JOIN (read, named sorry in old program) |
| K4-10 | H2 table of 12 gated levels (7 fully gated: 314,341,376,1102,1544,1947,1987). | none | s.3 | quoted | none: quoted from s2-switch-gate-all-levels | JOIN (quoted) |
| K4-11 | (A) one-gated levels and 183 ungated levels: F is open. | none | s.4 | open | none | OPEN |
| K4-12 | (A) universal form is false (figure-eight: six nearest-pair changes a period). | none | s.4 | quoted + float | none: quoted theorem + float evidence | JOIN (quoted; float is evidence only) |
| K4-13 | B1: infinitely many changes imply `t_n -> infinity` at least linearly: `t_n >= (n-1)tau`. | K4-06,07 | s.5 | proved | `repeats` + `show` | **CHECKED** |
| K4-14 | B3: if `u_i >= u_{i-1} - eps_i`, `eps_i >= 0`, partial sums `<= S`, and `u_0 > S`, then `u_i >= u_0 - S > 0` for every i. | none | s.5 | arithmetic | `repeats` (summable_loss_keeps_the_margin...) + `show` | **CHECKED** |
| K4-15 | B4: `-S/d < E_P < S/d`, so the jump `|J_i| < 2S/d`. | none | s.6 | program | old program `a_pair_energy...`, `the_jump...` | **CHECKED** (old program) |
| K4-16 | B5: the drift between changes is at most `C_E (t_{i+1}-t_i)`, not summable. | none | s.6 | open | none: needs a decay of the tidal power | OPEN |
| K4-17 | B6: exist `eps_i >= 0` with `sum eps_i < u_0` covering the jump and drift. | K4-15,16 | s.6 | sorry `a_summable_loss_over_the_changes_of_an_ungated_pair` | none | OPEN |
| K4-18 | K4-kink: under H, a turn at a pair change has no local maximum of R, or `u >= j`. | K3,H | s.6 (B7) | not proved | none | OPEN |

## What remains

- **K3.** Every algebraic and scalar step is checked except the norm triangle of K3-03 (which
  gives the lower distance side and the sqrt extraction). The Cauchy-Schwarz/Lagrange identity
  and the upper squared bound are checked. The remaining inputs are the centre-frame split
  (K3-02), the norm triangle (K3-03), confinement `r <= P/e` (K3-05), the turn convention
  (K3-17), and H (K3-18). None is a calculus rule chemlean could carry with `change`; the
  triangle and H are the smallest missing certificates for K3.
- **K4.** The dwell and count arithmetic and the two inductions are checked. The mean-value
  inequality (K4-05) is the one missing analytic rule behind the dwell time. Case (A) is open on
  183 ungated levels and on the one-gated levels; its universal form is false (K4-12). Case (B)
  is open at B5/B6.
- **Strict closure.** None of the verified rows above is a closure of K3 or K4. They are the
  mechanical part, checked and recorded so a reviewer can see exactly what is left.
