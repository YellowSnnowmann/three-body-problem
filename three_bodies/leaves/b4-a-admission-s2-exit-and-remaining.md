# b4-a-admission-s2-exit-and-remaining: S2 exit on the continuous section, and D2

Serves node A of [`LEAF_B.md`](../LEAF_B.md) at residuals **a-admission-r29**
(tail-sufficient-invariant), **a-admission-r33** (transversal exit), **a-admission-r37** (the
remaining node-own residuals), and the S2 admission interface of
[`s2-transversal-exit-section.md`](s2-transversal-exit-section.md). Program:
[`b4-a-admission-s2-exit-and-remaining.chem.py`](b4-a-admission-s2-exit-and-remaining.chem.py).

**Status: proved-conditional, `strict_closed = false`.** This is the escalation of the first pass.
The first pass left the S2 exit theorem conditional on five hypotheses: (H-jump), (H-lab),
(H-simple), D2 and D3. This pass proves the theorem on the **continuous label-free section**
`rho = sqrt(I)`, which removes three of the five: (H-jump), (H-lab) and (H-simple) are *not
hypotheses* of it (Section 3). D2 is **obstructed** in its uniform-family form and **relocated**
(Section 4): it is not an S2 obligation (S2's certificate is per state) but an M1 obligation, and it
is false for the ambient family. What remains for the theorem is four textbook analytic facts
(Section 5, named `sorry`), so the open *dynamical* content of the S2 exit interface is now zero.
No node closes and the parent `what_is_left_is_open` is untouched.

## Joins made by reading, and sources

No program checks these. The `.chem.py` checks exact scalar cores and finite bookkeeping only.

- **J-mean.** `R_j` (far-body radius), `rho = sqrt(I)`, the gaps `g_ab`, the Jacobi coordinates and
  the margins are the flow quantities of nodes S1/S2 and of note 107. That the program's scalar
  quantities equal the flow quantities is read.
- **J-flow.** The field is real analytic off collisions, so the flow is real analytic in `(t, x0)`;
  hence `rho(x(t))` is real analytic on the collision-free window. Textbook, **not read**; named
  `sorry` `the_flow_is_real_analytic_off_collisions`.
- **J-ift.** The analytic implicit function theorem. Textbook, **not read**; named `sorry`.
- **J-count.** A nonzero real analytic function has finitely many zeros on a compact interval; a
  countable exhaustion makes the critical values countable. Textbook, **not read**; named `sorry`.
- **J-painleve.** The only finite-time singularities are collisions. **Quoted, not read**; named
  `sorry`.
- **J-rule.** The hysteresis rule and its dwell time `tau_h = (h-1) d / (2 V) > 0` from
  [`s2-hysteresis-dwell-time.md`](s2-hysteresis-dwell-time.md) section 3. Read.
- **J-box.** The box transversality certificate of
  [`r2-g3-s2-box-transversality-certificate.md`](r2-g3-s2-box-transversality-certificate.md): the
  cell test (C) gives one `S` transversal for a whole box, with explicit Lipschitz constants. Read;
  quoted for the D2 effective form of Section 4.
- **J-sibling.** [`b4-a-admission-effective-transversal-exit.md`](b4-a-admission-effective-transversal-exit.md)
  proves the same continuous-section repair. Read; the proof of Section 2 is re-derived here so the
  result does not rest on that leaf alone.
- **J-bridge.** The section `rho = S` (equivalently `I = S^2`) is **not** the far-body section
  `R_{j} = S`; from `I = S` one gets only `R <= sqrt(S/MY)`. Identifying the exit state on the
  `rho`-section with the S2 launch condition is a hand join, not shown here.
  [`r2-g3-s2-box-transversality-certificate.md`](r2-g3-s2-box-transversality-certificate.md) item 6
  (read) says exactly this. The Section 2 theorem is stated on `rho` and does not rest on the
  identification; the identification is only what joins it to S2's far-body launch condition.
- **J-energy.** On a compact, gap-floored family the far-body speed floor `v^2 >= 2 delta/M3` gives
  the section-derivative floor `rho' >= c_0 sqrt(2 delta/M3)` only after bounding the inner-pair
  term below by a compactness constant `c_0`. That bound is a hand step **inside the open D2
  obligation**; the program checks the speed floor only, not the step to `rho'`.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | read |
| `B-NONH-AUDIT.md` sections 2-4 | read |
| `s2-transversal-exit-section.md` | read in full |
| `s2-hysteresis-dwell-time.md` (the actual rule, dwell time) | read |
| `a7-section-propagation.md` (the per-state margin note, section 6) | read in full |
| `b4-a-admission-effective-transversal-exit.md` | read in full |
| `r2-g3-s2-box-transversality-certificate.md` | read in full |
| `b4-a-admission-cross-interface-closure.md` | read (header, residual rows) |
| `s2-tail-sufficient-invariant.md`, `s1-far-gaps-and-pair-identity.md`, `s2-switch-gate-all-levels.md`, `s2-switch-certificate-carry.md`, `s2-compact-tail-omega-limit.md`, `m1o-trip-net-signed-invariant.md`, `m1o-reentry-same-pair-gap-floor.md`, `m2-band-transfer.md`, `m2-frozen-reduces-to-M1.md`, `o3-sitnikov-prototype-model.md`, `o5-symmetric-self-return-edge.md`, `o8-long-gap-and-tangent-histories.md`, `t3-negative-energy-zero-measure-exceptional-set.md` | as the first pass read them; the register below quotes their corrected statements |
| notes 38, 39, 41, 143, 183, 184, 187 | **not read**; nothing here rests on them |
| Painleve, Cauchy-Kovalevskaya, analytic IFT, Sard, Herman, GMPS, Pila-Wilkie, Moore | **quoted**, never read here; each use is a named `sorry` in its own leaf |

No float run is used as proof. The program is exact.

## 1. Setting

Fix a non-collision orbit `x(t)`, `t in [0, T*)`, `E < 0`, `L != 0`. Let
`I(x) = sum_a m_a |x_a - x_cm|^2` be the moment of inertia about the centre of mass and
`rho = sqrt(I)`. `I` is a global polynomial in the positions (program
`the_moment_of_inertia_is_the_mass_weighted_sum_of_squared_gaps`), and equals the Jacobi form
`mu r^2 + M3 R^2` for whichever pair is inner (`the_moment_of_inertia_splits_into_inner_and_outer_jacobi_parts`).
The section is `Sigma_S = { rho = S }` for a fixed `S > 0`.

The assigned far-body radius `R_{j(t)}` of the S2 leaf is **not** used here. That is the whole
repair: `R_{j(t)}` is discontinuous under hysteresis, `rho` is not.

## 2. The S2 exit theorem on the continuous section

**Theorem (S2 exit theorem).** Fix the orbit. Let
`B = { S > 0 : exists t in [0, T*) with rho(t) = S and rho'(t) = 0 }` be the set of critical values
of `rho`. Then:

1. `B` is countable, so `[S1, 2 S1] \ B` is nonempty (indeed uncountable).
2. For `S` outside `B`, every crossing of `Sigma_S` is a **transversal** crossing (`rho' != 0`), it
   is not a jump crossing, and one such `S` works for **every** trip of the orbit.
3. For an inward crossing at `t0` (`rho(t0) = S`, `rho < S` just after `t0`), define
   `T_out = inf { t > t0 : rho(t) = S }`, `inf` of the empty set `= T*`. Then exactly one holds:
   (a) finite transversal exit `T_out < T*`, with `rho'(T_out) > 0`; (b) compact tail
   `T_out = T* = infinity`; (c) collision `T_out = T* < infinity`.
4. Near a start with finite `T_out`, the exit time and the exit state are real analytic, with
   `d tau . v = -(grad rho . D_y Phi(T_out) v) / rho'(T_out)`.

*Proof.* (1) Exhaust `[0, T*)` by compacts `[0, T_n]`. On `[0, T_n]`, `rho` is real analytic (J-flow
/ J-mean). If `rho` is constant there, it contributes one critical value. Otherwise `rho'` is
analytic and not identically zero, so its zero set is finite on `[0, T_n]` (J-count); since
`rho > 0`, `rho' = 0` exactly at those zeros (`the_critical_points_of_rho_are_the_critical_points_of_I`),
so the critical values on `[0, T_n]` are finite. A countable union of finite sets is countable.

(2) A crossing at value `S` outside `B` has `rho' != 0` by definition of `B`. `rho` is a single
continuous function, so the crossing is a genuine crossing, not a jump (Section 3). `B` is a
property of the orbit, not of a trip, so the one choice of `S` covers every trip.

(3) `T_out` is one extended number in `(t0, T*]`: either below `T*`, or equal to `T*`, and `T*`
finite or infinite. Case (a): on `(t0, T_out)` `rho < S`, so `rho'(T_out) >= 0`; since `S` is not
critical, `rho'(T_out) != 0`, so `rho'(T_out) > 0`. Case (b): the return set is empty, `rho < S`
forever. Case (c): by J-painleve a finite `T*` is a collision. Program
`the_section_crossing_split_is_three_way` checks the scalar model `I(t) = t^2 - 2t + 3`.

(4) `F(t, y) = rho(Phi(t, y)) - S` is real analytic near `(T_out, x0)` (J-flow), `F = 0` and
`F_t = rho'(T_out) > 0`. By J-ift there is a neighbourhood `U` of `x0` and a real analytic `tau`
with `F(tau(y), y) = 0`. First-crossing persistence: on the compact `[t0 + delta, T_out - delta]`,
`rho <= S - eta` for some `eta > 0`, and the sign of `rho'` is fixed near the ends by
transversality; by continuity of the flow the same holds for `y` in a smaller `U`, so `tau` is the
first return time. The exit state `P(y) = Phi(tau(y), y)` is analytic, `DP = D_y Phi + (d/dt Phi)(d tau)`;
the derivative formula is the IFT derivative of `rho(Phi(tau(y), y)) = S`. QED.

**The exit pair (replaces (H-simple)).** Downstream, the inner pair named at an exit is the pair of
minimal gap. That pair is well defined and a continuous function of the state off the codimension-one
tie set `{g_ab = g_cd}`, which is an exact equality, decided at a rational state by a1/a2 (program
`the_exit_pair_is_the_minimal_gap_pair_or_a_decidable_tie`). No simplicity of a hysteresis switch is
needed at the exit.

## 3. The three hysteresis hypotheses are eliminated, not assumed

**(H-jump).** On the `R_{j}` section the assigned radius jumps at a switch and every `S` in the open
interval between the branch values is crossed with no derivative (program
`a_jump_crosses_the_open_interval_and_not_the_endpoints`; this is the r33 defect). On the `rho`
section there are **no** jump values: `rho` is a single continuous function, and the two label
branches agree at a switch. Program `the_two_label_branches_agree_on_the_section_function` proves
`I_12 == I_13` symbolically (both equal the one global `I`), and
`the_rho_section_has_no_jump_values` records the contrast: a fixed `S` inside the `R_j` jump interval
is crossed *by the jump*, while `rho` takes the single value `S` there. So on the used section the
jump-value set is empty, `[S1, 2 S1]` is not covered by it, and **(H-jump) holds vacuously**; it is
not a hypothesis of the theorem. The `R_j`-section statement is left as the record
`a_jump_crosses_the_open_interval_and_not_the_endpoints` and is not used.

**(H-lab).** A property of the *label*: switch times are zeros of `g_P - h g_Q`, failing exactly at a
constant gap ratio `h`. For a collinear configuration `x1 < x2 < x3`,
`g13 - h g23 = 0` identically iff `(h-1) x3 = h x2 - x1` (program
`h_lab_fails_exactly_at_a_constant_gap_ratio_h`, the instance `h=2, x1=1, x2=2 => x3=3`). The
`rho`-section carries no label, so this is not a hypothesis of the theorem; it is recorded because
downstream reads the pair.

**(H-simple).** A property of the *label*: a switch is a simple zero of `g_P - h g_Q` iff its
derivative is nonzero (program `h_simple_is_a_nonzero_derivative_of_the_switch_function`). The
`rho`-section carries no label, so this is not a hypothesis of the theorem; downstream it is
replaced by the exit-pair statement above.

**Consequence.** The theorem of Section 2 rests on no dynamical hypothesis about the far-body label.
The escalation over the first pass is exactly this: the first pass's five-hypothesis conditional
`(H-jump) + (H-lab) + (H-simple) + D2 + D3` becomes, on the `rho` section, `D2' + D3`, where `D2'`
is the relocated per-state/finite-cover form of Section 4.

## 4. D2: the obstruction, the exact characterization, and the relocation

D2 in its uniform-family form: *for the downstream launch family, one `S` with
`inf |rho'| > 0` at every exit, equivalently a uniform positive energy margin `thr - u >= delta > 0`
over the family.* Three results.

**Obstruction A (the ambient family is not uniformly transversal).** At the section, `rho' = (mu r.r'
+ M3 R.R') / rho` with `rho > 0`. The velocity is free; choosing the far-body radial velocity to
cancel the inner term, `mu r.r' + M3 R.R' = 0`, gives `rho' = 0` (program
`a_section_state_admits_a_zero_radial_speed`). So the ambient family of states on `Sigma_S` contains
a grazing member, and `inf |rho'| = 0` over it. D2's uniform claim is **false** for the ambient
family; it needs the family to be grazing-free, which is not a consequence of `E < 0`, `L != 0` or
the gap floor `d`.

**Obstruction B (the fold; why the box certificate does not close it).** For the family
`I_c(t) = (t-1)^2 + c` the unique critical point is `t = 1`, critical value `c`; as `c` runs over
`[0, 1]` the bad sets `B(c) = {c}` cover the whole interval `[0, 1]` (program
`a_one_parameter_family_of_parabolas_covers_an_interval_with_its_critical_values`). This is the fold
of `(t, y) -> I(Phi(t, y))`. The cell test (C) of
[`r2-g3-s2-box-transversality-certificate.md`](r2-g3-s2-box-transversality-certificate.md) is
*exactly* "no fold inside the band" (its section 4: a fold inside the band makes (C) fail), and that
leaf states that nothing there says finitely many boxes suffice for a launch set. So D2 is not
dischargeable from the geometry of the section alone.

**Exact characterization and effective form.** On a **compact** family, a uniform margin is
equivalent to grazing-freeness, and the margin is exactly the energy margin: `thr - u >= delta > 0`
gives `v^2 >= 2 delta / M3` hence `rho' >= c_0 sqrt(2 delta/M3)`, while `thr - u = 0` is the graze
`v = 0` (programs `a_uniform_margin_excludes_a_graze_and_a_graze_forces_a_zero_infimum`,
`a_uniform_energy_margin_is_a_uniform_exit_speed_floor`). The step from the speed floor to the
derivative floor is the hand join **J-energy** (the bounded inner-pair term); the program checks the
speed floor only, and this step lies inside the open D2 obligation. Effective form: a compact
grazing-free family is finitely certified by a finite box cover, each box carrying the cell test
(C), giving one `S` and explicit Lipschitz constants `Lip tau <= G/epsX`,
`Lip P <= Lam + Fmax G/epsX` (J-box, read).

**Relocation (the escalation).** S2 gets **one** admitted inward crossing (or one initial compact
state) and returns a certificate for the **next** launch. That certificate is a single state with the
single positive number `rho'(T_out) > 0` for that state, verified finitely on the finite segment
`[t0, T_out]` (Section 5). A set of states carries its own margins `c_1, c_2, ... > 0`, each finite
and positive, reached by a dovetailed search by code length; no common `delta` is needed (program
`s2_launch_certificate_is_per_state_not_a_uniform_family_bound`). So D2's uniform-family bound is
**not an S2 obligation**. This is the margin note of
[`a7-section-propagation.md`](a7-section-propagation.md) section 6, read: *a uniform margin is
required only when the certificate is propagated through infinitely many returns (M1)*. D2-uniform
is therefore an **M1** obligation; it is kept as the one open named `sorry` of this leaf, with the
sharpened statement above, and it stands as residual `r37.D2`.

## 5. D3: effectivity

A dovetailed search cannot use "exists `S` outside a countable set". It needs a specific `S` and a
finite check.

- **Finite segment.** A verified lower bound `rho' >= c0 > 0` at an actual crossing by interval
  arithmetic certifies transversality there (program
  `a_verified_rational_lower_bound_certifies_transversality`); the box certificate (J-box) supplies
  it with explicit constants. Hand join: the enclosure must be a sound validated computation (node
  T2).
- **All time.** There is no finite algorithm in sight to confirm `S` not in `B` for the whole future:
  grazing `S` is a critical value, has empty interior (c1-a4, read), and admits no open (interval)
  test; it is decided exactly only at a given rational state by a1/a2, which does not scan a
  continuum of times.

So D3 is **finite-segment**, and the all-time statement stays open in the same form as before; it is
a node T2/T3 obligation, not a new-math one.

## 6. The residual register (r29, r33, r37)

Each row is a residual this leaf must locate. "Corrected statement" is what any assembled admission
predicate may assume; a raw statement where refuted is **not** a premise. No row is closed. Program
`no_recorded_residual_is_closed` checks that none is `closed` and
`the_register_covers_the_required_residual_families` checks completeness.

| Residual | Source leaf | Corrected statement | Status |
| --- | --- | --- | --- |
| r29 tail-sufficient-invariant | `s2-tail-sufficient-invariant` | Q-robust: no strict barrier (Theorem 2); Q-torus and Q-wall open | reduced |
| r33 transversal exit | `s2-transversal-exit-section` | S2 exit on the `rho`-section: decided modulo the 4 textbook facts; (H-jump)/(H-lab)/(H-simple) eliminated; D2 relocated; D3 finite-segment | proved-conditional |
| r37 s1 far gaps | `s1-far-gaps-and-pair-identity` | threshold `d <= a` (or `d < a(1+e)`), not `d <= 2a` | refuted then proved |
| r37 switch gate/carry | `s2-switch-gate-all-levels`, `s2-switch-certificate-carry` | gate excludes `ij -> ik` on gated levels; carry needs a summable loss | proved-conditional |
| r37 compact tail | `s2-compact-tail-omega-limit` | forward-invariant set in `{g >= d}` containing the state at `T0`, not `Omega` alone | refuted then proved |
| r37 trip net | `m1o-trip-net-signed-invariant` | osculating action does not telescope; normalized action open | reduced |
| r37 re-entry | `m1o-reentry-same-pair-gap-floor` | loss `S^{-3/2}`, next launch is S2 | refuted then proved |
| r37 band transfer | `m2-band-transfer` | state-level carry false; orbit-level carry open | refuted then reduced |
| r37 frozen Case II | `m2-frozen-reduces-to-M1` | diameter bound false in Case II; Case II = M1 minus escapes | refuted then reduced |
| r37 o3 | `o3-sitnikov-prototype-model` | corrected statement only; shift theorem quoted unread | gap |
| r37 o5 | `o5-symmetric-self-return-edge` | reduced to (E*); two candidate sources refuted | reduced |
| r37 o8 | `o8-long-gap-and-tangent-histories` | Part A structure theorem; "splits into parabolic edges" false | reduced |
| r37 t3 negative energy | `t3-negative-energy-zero-measure-exceptional-set` | semialgebraic scheme with empty-interior fate; KAM exceptional set not null | refuted then reduced |
| r37 D2 family margin | `s2-transversal-exit-section` D2; `r2-g3-s2-box-transversality-certificate` | false for the ambient family; true on a compact grazing-free family, finitely certified by a box cover; an M1 obligation | relocated |

**r29 (tail-sufficient-invariant).** The two offered ways out are neither exclusive nor exhaustive.
Corrected: **Q-robust** — no set cut out by finitely many smooth inequalities with a strict inward
flow on its boundary exists in a regular level `E < 0` (planar; Theorem 2 of that leaf, proved up to
its joins); **Q-torus** — an invariant torus through a rational start with a floor (open); **Q-wall**
— an invariant compact hypersurface of the level inside `{g_min >= d'}` (Herman's question, open).
This is the same "no robust certificate" impossibility the D2 obstruction A/B has: a continuum of
shapes cannot be excluded by an open test.

**r33.** Claim A and Part B are false as written for the `R_j` section (jumps cross the open
interval; Section 3). The corrected statement is the theorem of Section 2; the raw "R is analytic"
is false for `R_{j(t)}`, true per branch and for `rho`.

**r37 items.** Corrected statements are the table above; the substantiation of each is in its source
leaf, read or quoted as the first pass recorded. Two of them carry an exact scalar core re-checked
here, not the full statement: the s1 far-gap threshold (program
`the_far_gap_threshold_is_d_leq_a_not_d_leq_2a` shows the counterexample that kills `d <= 2a`; the
corrected `d <= a` form is the source leaf's) and the `S^{-3/2}` re-entry exponent (program
`the_reentry_loss_exponent_is_three_halves_not_two` checks the arithmetic `S^{-3/2} > S^{-2}`; the
exponent itself is the source leaf's).

## 7. What this does to the assembled admission predicate

Node A's job is one terminating `admiss(x)`. This leaf supplies the **S2 exit interface** and the
**residual register**, not closure. Concretely, an assembled predicate may now:

- use the **`rho`-section** and treat the S2 exit as decided modulo the four textbook analytic facts
  — **(H-jump), (H-lab) and (H-simple) may be dropped from the hypothesis list**;
- name the exit pair as the strict-minimal-gap pair (decidable tie), not via a hysteresis simplicity;
- treat the per-state exit margin as a finite-segment certificate (D3), not as a uniform family bound;
- treat **D2-uniform as an M1 obligation** (residual `r37.D2`), with the corrected statement that it
  holds exactly on a compact grazing-free family and is false for the ambient family;
- **not** assume closed any of r29, r33, `r37.D2`, or the eleven other `r37` items.

The register records that none is closed. So no assembled admission predicate in this fleet may take
any of them as a proved premise.

## 8. Verdict, sorries, checks

**Proved here (hand, plus exact scalar cores).** The S2 exit theorem on the continuous label-free
section (Section 2, from the four textbook facts); the two label branches agree on the section
function (`I_12 == I_13`), so (H-jump) holds vacuously on the used section; (H-lab) and (H-simple)
are not hypotheses of it and fail only at the collinear homothetic ratio `h`; the three-way dichotomy
and the analytic exit map; the exit pair is the minimal-gap pair (decidable tie); **Obstruction A**
(the ambient family has a graze, `inf |rho'| = 0`) and **Obstruction B** (a one-parameter family of
parabolas has an interval of critical values — the fold); the exact characterization D2 ⟺ compact
grazing-free, equal to a uniform energy margin (with the hand step **J-energy** from the speed floor
to the derivative floor); the per-state relocation of D2; the corrected s1
threshold and the sharp `S^{-3/2}` exponent; the register.

**Not shown, named:**
- `uniform_transversality_bound_for_the_family_of_launches` — the D2 family margin, now stated as a
  compact grazing-free family with a finite box cover. **An M1 obligation, open**; obstructed for the
  ambient family. This is the only open dynamical step; it is no longer a hypothesis of the S2 exit
  theorem.
- Textbook, not read: analytic flow and analytic section function; the analytic IFT; finitely many
  zeros of a nonzero analytic function on a compact interval; Painleve.

**Chemlean results (exact).** Commands:

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-s2-exit-and-remaining.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-s2-exit-and-remaining.chem.py
```

The first prints `done` and `not finished (27 theorems; resting 5 on sorry, 7 on assumptions)`. The
second lists exactly the five sorries: `the_flow_is_real_analytic_off_collisions`,
`the_analytic_implicit_function_theorem`,
`a_nonzero_analytic_function_has_finitely_many_zeros_on_a_compact_interval`,
`the_only_singularities_are_collisions`, `uniform_transversality_bound_for_the_family_of_launches`.
`uv run ruff check` passes and `ruff format --check` reports one file already formatted. No float run
is used. `general_theorem.chem.py` and chemlean are untouched; only the two owned files were written.

**Status: proved-conditional, `strict_closed = false`.** On the `rho`-section the S2 exit theorem
has no open dynamical hypothesis of its own: (H-jump), (H-lab) and (H-simple) are eliminated, the
four remaining steps are textbook `sorry`s, and the D2 family margin is relocated to M1. This holds
modulo the disclosed read joins, in particular **J-mean** and **J-bridge**: the `rho = S` section is
not S2's far-body launch section, and identifying them is a hand join
(`r2-g3-s2-box-transversality-certificate.md` item 6, read). The parent `what_is_left_is_open` is
untouched and no node closes.
