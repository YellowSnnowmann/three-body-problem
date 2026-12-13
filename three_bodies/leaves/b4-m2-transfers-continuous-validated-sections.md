# b4-m2-transfers-continuous-validated-sections

Group `m2-transfers`, residuals **m2-transfers-r22** (transversal exit) and
**m2-transfers-r23** (validated segment/cover). Program:
[b4-m2-transfers-continuous-validated-sections.chem.py](b4-m2-transfers-continuous-validated-sections.chem.py).

**Status: proved-conditional. `strict_closed = false`.** The lemma replaces the discontinuous
labelled-R exit section of `s2-transversal-exit-section` by a label-free continuous analytic section
(the polar moment of inertia `I`), and proves the analytic structure of that section, the finite
`(box, S)` cover, the explicit box radius and window of D2/D3, and the first-exit interval-Newton
enclosure with widths going to zero. It then proves that the full-state Gronwall chain **cannot**
certify the all-time tail, and gives the sound chaining criterion (a contraction of the section
return map) that would. Five named `sorry`s remain: two textbook facts (J1-J3), two open
interfaces (the effective crossing-derivative bound and the validated-enclosure hand proof), and the
optional Kustaanheimo-Stiefel spatial form. No step is a hidden case split; every unshown step is
named.

The two residuals this covers: r22 = "transversal exit" (the section must be transversal at every
crossing it uses), r23 = "validated segment/cover" (the finite list of boxes and the gap floor over
each whole step). Both are finite-object questions. They are settled here as finite objects; the
all-time tail they do **not** reach is routed (Part 5) to the invariant-tail strategy (core c5).

## Sources, and what was read

| Source | Read status |
| --- | --- |
| `three_bodies/leaves/s2-transversal-exit-section.md` | **read in full** |
| `three_bodies/leaves/s2-validated-segment-floor.md` | **read in full** |
| `three_bodies/leaves/r2-g3-s2-finite-cover-good-S.md` | **read in full** |
| `three_bodies/leaves/r2-g3-s2-finite-cover-good-S.chem.py` | **read in full** |
| `three_bodies/leaves/s2-validated-segment-floor.chem.py` | **read in full** |
| `three_bodies/leaves/b4-a-admission-m2-gate-transfer-total.md` | **read** (gate, table, state refutation) |
| `three_bodies/notes/107-b-handover-gate.md` | **read in part** (sections 1, 3-5) |
| `LEAF_B.md` (nodes S2, M2), `three_bodies/leaves/README.md`, `CONTINUE.md` | **read** |
| Analytic dependence, Weierstrass/identity theorem, analytic IFT, interval Newton, Gronwall, Levi-Civita, KS | **quoted only, not read.** These are the named `sorry`s/joins J1-J4; nothing else rests on them |

No paper is used. No float is used in any claim. The one source marked "read in part" is note 107;
nothing here rests on its unread sections.

## Joins made by reading (no program checks them)

* **J1.** The three-body vector field is real analytic off collisions, so the flow `Phi(t, y)` is
  real analytic on its open domain `D ⊂ R × Omega`, and `f(t, y) = I(Phi(t, y))` is real analytic.
  (Textbook: analytic dependence on initial data, Cauchy-Kovalevskaya.)
* **J2.** A real analytic function of one variable on a compact interval, not identically zero, has
  finitely many zeros. (Weierstrass: an infinite zero set has an accumulation point there, and the
  identity theorem makes the function identically zero.) A non-constant analytic `f(.,y0)` therefore
  has finitely many critical values on a window; a constant one has a single value.
* **J3.** The analytic implicit function theorem; the intermediate value theorem; a compact set has a
  finite subcover.
* **J4.** `I` is the polar moment of inertia about the centre of mass; the Lagrange identity
  `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2` gives the Jacobi form
  `I = n r_ij^2 + f rho^2` used in Part 1.

## Part 1. The label-free continuous analytic section

### 1.1 Why the labelled section fails

In `s2-transversal-exit-section` the section is `R = S`, where `R = R_{j(t)}` is the distance of the
hysteresis-assigned far body `j(t)`. The leaf shows Claim A is **false**: at a switch `g_ij = R_i -
lambda R_j = 0`, the label `j` jumps and `R` jumps from `a = R before` to `b = R after`. Every `S`
strictly between `a` and `b` is crossed by the jump, yet `S` equals neither end value, so counting
zeros of `R - S` misses it. The program checks the model fact (`a < S < b` gives `a != S` and
`b != S`): the old Case (ii) excluded only the two end values. Repairing the labelled section needs
the extra hypothesis (H-jump); the cleaner repair, used here, is to change the section function.

### 1.2 The section `I = s`

Let `x_1, x_2, x_3` be the positions in the centre-of-mass frame and

    I(x) = m_1 |x_1|^2 + m_2 |x_2|^2 + m_3 |x_3|^2 .

`I` is a **polynomial** in the state, hence real analytic on the whole phase space; it is **positive
off triple collision**; and it carries **no label** — there is no `j(t)` and no switch rule. Its rate
along the flow (`x_i' = v_i`) is

    I' = 2 (m_1 x_1 . v_1 + m_2 x_2 . v_2 + m_3 x_3 . v_3),

checked componentwise by `inertia_rate_is_twice_the_weighted_dot_product`. So a crossing of `I = s`
is transversal exactly where `I' != 0`, i.e. off the set `{sum m_i x_i . v_i = 0}`, which is
measure zero and, at a fixed level and on a compact window, has finitely many times (J2).

The Jacobi form (J4) for the pair `(i, j)` and third body `k`, with `n = m_i m_j/(m_i + m_j)` and
`f = (m_i + m_j) m_k / M`, is `I = n r_ij^2 + f rho^2`, where `rho = |x_k - centre of ij|`. On a
launch of `k` at `rho = S` with the inner pair bounded, `r_ij <= d_0`, the level constant lies in
`[f S^2, n d_0^2 + f S^2]` (`the_inertia_level_pins_the_launch_radius_to_a_band`). So the `I`-level
constant is pinned to an explicit band of launch radii: the section detects a far excursion exactly
when `k` reaches that band, with an explicitly computed constant. This is the meaning of "replace
the labelled section", and it introduces no new hypothesis.

`Rmax = max(r_ij, r_ik, r_jk)` is also label-free, but it is only **Lipschitz**, not analytic: it
has a kink on the surface where two distances are equal, so a proof about it needs a case split
exactly at the diagonal. `I` avoids that, which is why it is the section used.

### 1.3 Analytic dependence and finiteness of critical values (J1, J2)

Fix a start `y_0` in `Omega` (negative energy, no collision) and a window `[0, T]` inside the
domain. `f(t, y_0) = I(Phi(t, y_0))` is analytic in `t` (J1). Define the bad set of the orbit

    B(y_0) = { f(t, y_0) : t in [0,T], d_t f(t, y_0) = 0 }  union  { f(0, y_0), f(T, y_0) } .

**Lemma 1.** `B(y_0)` is finite. If `f(., y_0)` is constant, `B` is that one value; otherwise
`d_t f(., y_0)` is analytic and not identically zero, so it has finitely many zeros on `[0,T]` (J2),
hence finitely many critical values, plus the two end values. `QED`.

So for each `y_0` all but finitely many `S` in any interval are *good*: every `S`-crossing of the
orbit in the window is simple (on a single branch, `I' != 0`), and `S` is not an end value. Both
failure modes are excluded: the **grazing** crossing (`d_t f = 0`, a critical value) and the
**window-end / launch-on-section** cases (`S = f(0,y_0)` or `f(T,y_0)`), by adding them to `B`.
This is the corrected Claim A, stated for the label-free `I`: no (H-jump), no (H-lab), no
(H-simple) is needed, because `I` has no label and no jump.

### 1.4 The analytic exit map and the finite cover (J3)

Let `S` be good for `y_0`. Then every zero of `g = f - S` in `[0,T]` is simple and interior. At a
zero `t_k`, `g = 0` and `d_t g = I' != 0`, so the analytic implicit function theorem (J3) gives an
analytic crossing time `tau_k(y)` near `y_0`, unique in a small interval, with the same count, sign
pattern and a uniform lower bound `|d_t g| >= eps_k > 0`. The exit map is `tau_k`, real analytic.

**Theorem (finite cover).** Let `K ⊂ Omega` be compact with each orbit defined on `[0,T]`
(`T < min_K T*`; the floor `min_K T* > 0` exists because `T*` is lower semicontinuous on the open
domain `D`). Then `K` is covered by finitely many open boxes `N_1, ..., N_p`, each with its own
`S_b` in `[S1, 2 S1]`, on which the crossing count, sign pattern and a uniform `|I'| >= eps_b > 0`
hold, with the crossing times analytic.

*Proof.* For each `y` in `K` choose `S(y)` outside the finite set `B(y)` (Lemma 1) and the box
`N(y, S(y))` of §1.4. These are open and cover `K`; take a finite subcover (J3). Take
`eps = min_b eps_b > 0`. `QED`

This is exactly the finite list of `(box, S)` pairs that `r2-g3-s2-finite-cover-good-S` states, now
for the label-free `I`, so it inherits none of the labelled-section hypotheses.

## Part 2. Effectivity: explicit box radius, window, and the honest gap (D2/D3)

The cover above is an existence argument: the sizes `N_b`, the numbers `eps_b`, the window `T`, and
the count come from compactness and are not computed. Making them effective is D2/D3.

**Window.** `T < min_K T*` is explicit once a rational lower bound of `T*` on `K` is known; a
positive floor exists by lower semicontinuity. `s2-validated-segment-floor` supplies the floor for a
single orbit; a uniform floor over `K` needs the same machinery on the compact tube.

**Box radius.** The analytic data give a Lipschitz bound `L_g = sup_{[0,T]×N} |D_y g| <= L_I e^{L T}`
on a tube, where `L` bounds the field's Jacobian and `L_I` bounds `|grad I|`. If `g` has a `2 eta`
margin away from the simple crossings (`|g| >= 2 eta` there), then by the mean value inequality the
box of radius `delta = eta / L_g` keeps the sign of `g`, so no crossing is created or destroyed.
This is checked in both signs (`a_box_of_radius_eta_over_L_keeps_a_negative_margin`,
`..._positive_margin`), and `delta > 0` (`the_box_radius_is_the_transversality_floor_over_the_
lipschitz_bound`). So the box size is `delta = eta / L_g`, explicit in the margin and the Lipschitz
bound.

**Lower bound on the crossing derivative — the honest gap.** To certify that `S_b` is *good* for a
box, one needs `|I'| >= eps_b > 0` at the actual crossings, a **rational** lower bound. `I'` at a
crossing is a specific real number (the orbit is not rational), so the only exact route is the
validated enclosure of the orbit up to the crossing, which gives a rational interval for `I' = 2 sum
m_i x_i . v_i`; if that interval excludes `0`, it yields `eps_b`. This is precisely the interface to
`s2-validated-segment-floor`, whose Part D already produces the crossing-box. It is **not**
available unconditionally here, and it is the named `sorry`
`effective_lower_bound_for_the_crossing_derivative`. So D2/D3 is *reduced* to that enclosure; it is
not closed by compactness alone. This is the real content of residual r23.

## Part 3. First-exit interval-Newton enclosure, widths going to zero

Let `f` be the crossing function on the active (single) branch, transversal at `T*`: `f(T*) = s`,
`f'(T*) > 0`. On the last step take the Taylor model `f(x(t_{N-1}+s)) = P(s) + R(s)` with `P` a
polynomial and `R` the Lagrange remainder. For small step and width, `P' - |R'| > 0` on `[0,h]`, so
`P - s + R` has exactly one zero there; interval Newton on that interval converges.

The Newton update on a step with `f' >= p > 0` and `|f''| <= Q` has width

    w' <= (Q / (2 p)) w^2 .

If `(Q / (2 p)) w <= 1/2` then `w' <= w/2`; the width at least halves each step
(`a_half_width_condition_halves_the_newton_interval`). Hence `w_k <= w_0 / 2^k`, and no positive
`eps` is a floor on all `w_k`, so the widths tend to zero
(`the_newton_widths_come_arbitrarily_close_to_zero`, by Archimedes: `eps 2^k <= w_0` cannot hold for
all `k`). The exit time `T*` lies in the nested intervals and the exit box has width `<=` (state-box
width) `+ |x'| (s^+ - s^-)`, both tending to zero. This is the first-exit enclosure with width
tending to zero. The convergence of the validated step (Part E of `s2-validated-segment-floor`,
Gronwall with a mean value form) is the named `sorry`
`validated_enclosure_convergence_and_exit_box`; it is a hand proof there, not mechanised here.

## Part 4. The Cartesian spatial enclosure

Form 1 of `s2-validated-segment-floor` (Part A: add `rho_ij = 1/r_ij`, get a polynomial field
`x_i' = v_i`, `v_i' = sum_j m_j rho_ij^3 (x_j - x_i)`, `rho_ij' = -rho_ij^3 (x_i - x_j).(v_i-v_j)`)
is **dimension-independent**: the dots are `R^d` inner products and every identity is componentwise.
The inverse-distance constraint `c' = -2 rho^2 (d.e) c` is the same scalar identity in any dimension,
so the polynomial field and the enclosure proof cover `R^3` verbatim. The **regularised**
Kustaanheimo-Stiefel form is *optional*; it is retained here only as a statement, and its explicit
spatial system is the named `sorry` `spatial_ks_equations_with_third_body`. Form 1 does not depend on
it, so the spatial enclosure claim does not rest on KS.

## Part 5. Chaining: the criterion, and why the Gronwall chain cannot certify the tail

Two questions, both answered.

**(a) The sound chaining criterion (positive).** Let `P` be the section return map of one window,
and `D P` its derivative. If on the transversal the expansion factor is `rho < 1`, i.e.
`|D P| <= rho`, then `w_k <= rho^k w_0 -> 0`, and the chain certifies a uniform tail. This is the
criterion the all-time bound needs, and by the same Archimedes argument as Part 3 (`rho^k -> 0`) it
gives widths tending to zero. **The hypothesis `rho < 1` is not supplied here**; supplying it is the
invariant-tail obligation.

**(b) The full-state Gronwall chain cannot certify the tail (negative).** The mean-value form over a
window of length `T_0`, with field Lipschitz constant `L > 0`, multiplies the state-box width by at
least `A = e^{L T_0} > 1` per window: `w_{k} >= w_0 A^{k}`. If a fixed bound `C` held for all `k`,
then `w_0 A^{k} <= C` for every `k`; since `A^{k}` passes every number (Archimedes), this forces
`w_0 <= 0`. So a positive start width cannot be bounded by the chain
(`a_positive_start_width_cannot_stay_below_a_fixed_bound_under_per_window_growth`). The Gronwall
chain's per-window factor is `>= e^{L T_0} > 1` and cannot be lowered below `1`, so **this method
cannot certify the all-time tail**. The tail is therefore routed to the invariant-tail strategy:
a Lyapunov function, an invariant circle/barrier, or a contraction `rho < 1` of the section return
map — i.e. the H / core-c5 obligation. See `CORE-c5-s2tail.md`.

So the finite objects here are sound (the section, the cover, the box radius, the exit enclosure),
and they carry no false all-time claim: the finite segment is explicitly not the all-time result.

## Interface to H (dependency left to the H fleet)

Outside the polar band, an outside-H M2 theorem depends on H only through the all-time tail bound of
Part 5(b). The exact interface: the invariant-tail argument (H21-H5, and core c5) must supply the
contraction factor `rho < 1` of the section return map (or the equivalent diameter bound), and the
spin floor for all time. Given `rho < 1`, the criterion of Part 5(a) closes the tail. The H leaves
`h-*`, `r3-*`, `h4-*`, `CORE-H-*` are **not** touched here, and nothing here proves or assumes H.

## What is proved, and what is not

Proved (hand proof on J1-J4; the program checks the algebra):

* Part 1: the label-free `I`-section is real analytic and has no label; `I' = 2 sum m_i x_i.v_i`;
  the launch-radius band; the old labelled section's jump failure; finiteness of critical values
  (Lemma 1) including the constant-branch and endpoint cases; the analytic exit map; the finite
  `(box, S)` cover with a uniform `|I'| >= eps`.
* Part 2: the explicit box radius `delta = eta / L_g` and window `T < min_K T*`; the reduction of D3
  to the validated crossing enclosure.
* Part 3: the interval-Newton quadratic/halving contraction and widths tending to zero.
* Part 4: Form 1 is dimension-independent, so the Cartesian enclosure covers `R^3`.
* Part 5: the sound chaining criterion `rho < 1`; and the proof that the full-state Gronwall chain
  cannot certify the tail.

Not proved (named):

* `analytic_flow_and_isolated_zeros` (J1, J2) — textbook, not read;
* `implicit_function_and_compactness_for_the_cover` (J3) — textbook, not read;
* `effective_lower_bound_for_the_crossing_derivative` — needs the validated enclosure; interface to
  `s2-validated-segment-floor`;
* `validated_enclosure_convergence_and_exit_box` — hand proof in `s2-validated-segment-floor`;
* `spatial_ks_equations_with_third_body` — optional; Form 1 covers `R^3`.

Not claimed: a bound on the number of steps or boxes as a function of the data; that `rho < 1` holds
(that is H / c5); that any rational start is decided either way.

## Hand joins and sorries

Hand joins (no program checks them): J1, J2, J3, J4 above; that the section return map's transverse
derivative exists and is what the chaining criterion bounds; that `I` is the intended section.

Sorries (`--sorries`, the five named above).

## Checks run

`uv run chemlean three_bodies/leaves/b4-m2-transfers-continuous-validated-sections.chem.py` —
exit 0. `uv run chemlean --sorries ... ` — `not finished (14 theorems; resting 5 on sorry, 9 on
assumptions)`. The five sorries are named above; the nine resting on assumptions are the conditional
algebra lemmas (they take their `given` hypotheses as told). Full checks (ruff, pytest, `--sorries`
on `general_theorem.chem.py`) belong to the final judge.
