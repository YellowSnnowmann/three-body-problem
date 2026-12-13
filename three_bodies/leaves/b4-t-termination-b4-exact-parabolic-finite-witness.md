# b4-t-termination-b4-exact-parabolic-finite-witness

The **P half** of T3: a finite, decidable certificate for every rational start of kind P
(zero-speed parabolic departure), and the semidecision of P relative to the promise `X`.
Serves node T (T1/T2/T3) and the c4-t3 specialization. Kind: new-math. Program:
[b4-t-termination-b4-exact-parabolic-finite-witness.chem.py](b4-t-termination-b4-exact-parabolic-finite-witness.chem.py)
(`uv run chemlean` passes: 22 theorems; resting 7 on `sorry`, 5 on `given`; `--sorries` lists
the 7).

Residual IDs covered: `t-termination-r12` (finite checking / L5'), `r18` (t1 Part B: equality
with `v*`), `r20` (Q_P/Q_T), `r32` (the barrier Q), `r33` (S-J1/S-N16/S-FAM/S-M), `r38`
(Q1/Q2), `r55` (P semidecision), `r56` (P2 separation), `r58` (P2 no open certificate).

## Status

**reduced.** P coverage is **not resolved**, and T3 is **not implied**. What is proved here:

1. **The master equivalence** (Section 3). Relative to `X`, kind P is r.e. iff a computable
   *separation function* `phi` for `Delta = v - v*` exists on the rational section states iff
   `Sigma_sec` is decidable iff a complete finite certificate scheme exists. This is assembled
   from `c3-p2-s2-l1` (Corollary C1) and `t3-necessary-semidecidability` (Thm 1, Cor 2); its
   finite core is re-checked in the program. The "two strategies" of the task (a separation `phi`
   versus an invariant variety `V`) are therefore **the same strategy**, not two.
2. **The exact geometry** (Section 4). The parabolic equality is exactly "zero radial speed at
   the periapse"; it is the quadratic `eps_inf d^2 + m d - S/2 = 0`, with the circular limit as
   its double root. Checked exactly (program, Group A). The escape corridor `C*_b = O_b ⊔ Z_b`
   and the finite tail floor are re-checked (Group B) and match `r2-g9-t3-parabolic-sigma1`.
3. **Q_P/Q_T replaced in the section regime** (Section 5). On the section `R = S`, Q_P becomes
   the proved graph property `Sigma = {v = v*}` (H16) and Q_T becomes the `C^1` regularity of
   that graph; both are the *replacement*, not the McGehee/GMPS statements. The named sorries
   keep the analytic inputs open.
4. **The empty-rational-P case** (Section 6) is proved **in the model** by a genuine arithmetic
   exclusion (irrationality of the critical speed, by a mod-4 descent; program Group C). For the
   three-body field it is open, and the f3-style predicate route to it is **blocked** by the
   Zariski density of P (Prop 7 of L5').
5. **No narrow bracket, no energy equality** (Section 7). Any enclosure-based certificate is
   sound only off `Sigma`, and cannot accept a P point; this is program Group D plus
   `p2-no-algebraic-certificate` N1.

The last three lemmas the task names (the structural invariant variety, the arithmetic exclusion
for the field, and the `phi` for all rational states) are **research-level** and are reported as
open reductions, not as statements that close T3.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-a7.** The crossing map `start -> k-th outward crossing state` is computable on the promise
  (validated integrator; leaf `a7-section-propagation`, read in status/joins), so `P ∩ X` is
  r.e. iff the section zero set `Sigma_sec` (k = 1) is r.e. Used in Theorems A, B.
* **J-T1.** `t3-necessary-semidecidability` Thm 1, Cor 2 (read): T3 for all kinds iff one total
  decision method on `X` iff `B, P, O` each `Sigma_1` rel `X`. Used in Theorem A.
* **J-C1.** `c3-p2-s2-l1` Corollary C1 and Steps B, C (read): `Z_sec` decidable iff a computable
  separation `phi` exists iff a complete certificate scheme exists. Used in Theorem A; its finite
  core is re-checked here.
* **J-T2.** `t2-finite-checkability-of-witnesses` Theorems 4 to 8, Corollary 5.1 (read): a P
  witness forces `2 <= dim V_x <= n-3` and a relative P-neighbourhood. Used in Theorem B(ii).
* **J-Prop7.** `r2-g9-t3-parabolic-witness-L5prime` Proposition 7 and Theorem 6 (read): P is
  Zariski dense (blocks the predicate route to the empty case); real P starts with a witness are
  null. Used in Theorem C.
* **J-r1.** `r1-parabolic-asymptotics` and `b4-x-integration-parabolic-geometry` (read): the
  r1 asymptotics, H_conv, H_R, and the tail-floor arithmetic. Restated, not re-run.
* **J-sigma.** `r2-g9-t3-parabolic-sigma1-via-limit-binary` Theorems A to E (read): `C*_b`
  splits as `O_b ⊔ Z_b`; `Z_b` is the boundary; open acceptance sets miss P. Used in Section 7.

Sources. **Read** in this repo: the leaves named above; `LEAF_B.md`; `CONTINUE.md`;
`three_bodies/leaves/README.md`; `CORE-c3-p2.md`; `CORE-c4-t3.md` (sections 1, 2, 4, 6);
`B-NONH-AUDIT.md` section 10. **Quoted, not read**: McGehee 1973; Robinson 1984; Baldoma,
Fontich, Martin; Moeckel 2007; Guardia, Martin, Paradela, Seara 2022 (Q_P, Q_T); Herman (ICM
1998); Pila-Wilkie; Julliard-Tosel; van der Hoeven. Nothing here rests on an unread source: each
load-bearing one is a named `sorry`. No float is used; every number in the program is exact.

## 1. The claim

`LEAF_B.md` node P/T3. Fix `G = 1`, hit distance `d > 0`, masses and rational data. `X` is the
promise: `E < 0`, NOHIT for all `t >= 0`, no escape with positive limit speed. By the Chazy
trichotomy `X = B ⊔ P ⊔ O`. Kind P is the zero-speed escape: `R(t) -> infinity`, `R'(t) -> 0`.

The lemma asks: for **every** rational P start, a finite decidable certificate of zero-speed
departure and clearance — either a `Q`-defined invariant variety `V` of codimension at least two
in the full integral level, with a relative P-neighbourhood and a one-sided barrier inside the
true future corridor `C*_b`, or another decidable structural certificate — settling L5', Q1/Q2
and the barrier Q; equivalently a computable pointwise separation `phi` for `Delta` at every
rational section state; and then P r.e. relative to `X`, including the empty-rational-P case by a
genuine arithmetic exclusion.

The honest result is that this is a **reduction to one arithmetic statement**, proved exactly,
with the three research-level sub-lemmas kept open. No part of it settles T3.

## 2. Setting and notation

Write `R = R_p` for a fixed pair `{1,2}` and the third body, `r = r_p` the pair distance,
`a = P/e` the outer comparison scale, `h` a bound on the outer angular momentum, and fix
`b >= max(4a, 10 h^2/M, S0)`. Region `G_b = {r <= a, R >= b}`. The section at `R = S >= S0` has
data `d = x'` (the inner state, in the compact family `K`) and the outward speed `v = R'`. The
critical speed `v*(x', S)` is defined by note 16 (H16). Put

    Delta(x', S, v) = v - v*(x', S),   Sigma = {Delta = 0}.

By H16 and `r2-g9-t3-parabolic-sigma1` Theorem A, `Delta` is negative exactly for turns, positive
exactly for fast escapes, zero exactly on the local stable set `W^s_loc(N)`. Let `Z_sec` be
`Sigma` restricted to rational section states with `0 < v <= vmax`. A **separation function** is a
computable `phi > 0` on the domain with `Delta != 0` implying `|Delta| >= phi`; its values on
`Z_sec` are arbitrary.

## 3. The master equivalence

**Theorem A (assembled; proved on J-a7, J-T1, J-C1).** The following are equivalent, relative to
the promise `X`:

(a) kind P is r.e. (i.e. `Sigma_1` rel `X`);
(b) `Z_sec` is decidable on the rational section states;
(c) there is a computable separation function `phi` for `Delta`;
(d) there is a complete, sound, decidable certificate scheme for `Z_sec`.

*Proof.* (a) <=> (d): a semidecision of P is exactly a scheme that halts on `W^s_loc ∩ Q`; by
J-a7 the crossing map carries it to `Z_sec`. (d) <=> (b) <=> (c) is J-C1: `Z_sec` is c.e. (search
the certificate), its complement is c.e. (the open TURN/FAST searches halt off `Sigma`, J-sigma),
so both c.e. give decidable; decidable gives a scheme; and Steps B/C of J-C1 convert a decision
into a valid `phi` and back. QED

**Consequence (the strategy warning).** (c) and (d) are the same statement. So "a computable
separation function" and "a complete finite structural certificate" are **not two routes**; the
invariant-variety route and the separation route answer the same question. This is why the task's
equivalence is not a loose analogy.

The program re-checks the two nontrivial directions of (b) <=> (c) in a finite model: a valid
separation reconstructs the decision (`a_valid_separation_reconstructs_the_decision`, Group D,
Step B shape), and a decision reconstructs a valid separation
(`the_decision_reconstructs_a_valid_separation`, Step C shape).

## 4. The exact geometry, checked

**Theorem (P2 equality = zero radial periapse).** The parabolic equality is exactly "the radial
speed is zero at the periapse", and in the section data it is
`eps_inf d^2 + m d - S/2 = 0` with `S = |s_inf|^2`, `m = m1 + m2`, `eps_inf < 0`.

*Proof.* At a periapse the relative speed is transverse only, `|u| = s/r`, so the inner energy is
`eps = s^2/(2r^2) - m/r`; clearing `2r^2` gives `2 eps r^2 + 2 m r - s^2 = 0`, which at `r = d`
is the stated quadratic. The program proves both the clearing identity and the quadratic form
exactly (`the_equality_is_zero_radial_speed_periapse`,
`the_equality_condition_is_the_stated_quadratic`). QED

**Theorem (circular limit is the double root).** With `eps_inf = -m/(2 a_inf)` the discriminant is
`m^2 + 2 eps_inf S = m^2 - (m/a_inf) S`. It is `>= 0` iff `S <= m a_inf`, and equality (the
double root `d = a_inf`, i.e. `e_inf = 0`) is the circular limit. Checked exactly
(`the_periapse_discriminant_is_m_squared_plus_two_eps_S`,
`the_real_periapse_needs_a_nonnegative_discriminant`, `the_circular_limit_is_the_double_root`).
This matches L5' Corollary 5.1's window `2 <= dim V_x <= n-3`: the circular limit (`e = 0`) is
the boundary where the inner orbit is not generic.

**Theorem (corridor and tail floor).** `Phi = R'^2 - 4/R` has `Phi' = 2 R'(R'' + 2/R^2)`; on
`G_b` with `R'' <= 0` a receding radius reaches the floor in finite time `(R0 - b)/w`; and with
`|rho(t) - rho_inf| <= K/t` and `rho_inf = d + delta` the strict floor `rho(t) >= d + delta/2 > d`
holds for all `t >= 2K/delta`. Checked exactly (`the_corridor_quantity_has_the_stated_derivative`,
`a_receding_radius_reaches_the_floor_in_finite_time`, `the_strict_tail_floor_clears_the_hit_distance`).
This is the S-J1 / radial-bound / finite-tail-floor substrate of `r33`, re-checked here.

These are the exact, decidable pieces of the certificate: the departure geometry (Section 4) and
the clearance geometry (`b4-x-integration-parabolic-geometry` sections 4 and 5). What remains is
not arithmetic; it is the arithmetic of `v*` itself (Sections 6 and 7).

## 5. Q_P and Q_T, replaced in the exact regime

Q_P (McGehee, Robinson, Baldoma-Fontich-Martin) and Q_T (Moeckel; GMPS) are the quoted
limit-set and transversality theorems of the parabolic infinity and its stable-manifold sheets.
They are **not read** and cannot be used as written. In the section regime they are **replaced**
by:

* **Q_P'.** `Sigma = {v = v*}` is the graph of the single critical speed and equals the local
  stable set (`H16`), so a zero-speed departure is exactly a section state on `Sigma`. Proved
  conditionally on H16 (`h16_the_section_graph_and_c1_of_sigma`); the graph and `C^1` facts are
  the analytic input.
* **Q_T'.** `Sigma` is `C^1` and its sheets do not carry an open piece of P in the level `M`
  (L5' Theorems 7, 8, read in the level of all integrals). This is what rules out an invariant
  algebraic *hypersurface* through a P point.

The replacement is exact and named: on the section, Q_P/Q_T reduce to the graph property and its
`C^1` regularity, both open analytic inputs. The program records them as the sorries
`q_p_the_stable_manifold_is_the_zero_speed_escape_set`,
`q_t_the_sheets_of_the_stable_manifold_march`, `h16_the_section_graph_and_c1_of_sigma`. The
t2 F_P / finite-barrier tail certificate on `V_x` is the remaining P-specific piece (Section 7).

## 6. The empty-rational-P case

**Theorem B (master dichotomy).** For the section problem exactly one of the following holds.

(i) **Empty.** `Sigma_sec ∩ Q = empty`. Then `P ∩ Q = empty`; P is r.e. (the empty set);
and the search `phi` of J-C1 Step C is computable. Proving this for the field needs a **genuine
arithmetic exclusion**: that `v*(x', S)` is irrational (or transcendental) at every rational
section state, so `Sigma` meets no rational point.

(ii) **Nonempty.** `Gamma = Sigma_sec ∩ Q != empty`. Then `Gamma` is countable and P is r.e. rel
`X` iff every point of `Gamma` carries a finite decidable structural certificate — a `Q`-defined
invariant variety `V` of codimension at least two in the full integral level, a relative
P-neighbourhood, and a one-sided barrier in `C*_b` — or, equivalently, iff a computable `phi`
exists (Theorem A).

*Proof.* Case (i): `P ⊆ W^s_loc`, and on the section `W^s_loc = Sigma`; if `Sigma` has no
rational point then no rational start is in P, so P is empty and r.e. Case (ii): Theorem A (d)
says a scheme exists iff P is r.e.; J-T2 says a scheme must be an invariant variety of dimension
`2 <= dim V_x <= n-3` with a relative P-neighbourhood; J-sigma says the barrier must be one-sided
inside `C*_b`. QED

**Theorem C (the predicate route to (i) is blocked).** There is no f3-style arithmetic exclusion
of P: no non-trivial polynomial with rational coefficients vanishes on all of P. Hence case (i),
if true for the field, cannot be proved from `x ∈ P` by a congruence; it must be a transcendence
or Diophantine statement about the specific `v*`. Proved by J-Prop7 (Prop 7 of L5'), recorded as
the sorry `p_is_zariski_dense_in_the_level`.

**The model case (i), proved.** In the model where the critical speed is `v* = sqrt 2`, `Sigma`
meets no rational. The program proves the exclusion exactly: for integers `p, q`, `p^2 - 2q^2 = 0
mod 4` forces `p` and `q` both even (finite residue check
`no_integer_square_is_twice_a_square_mod_four`); a primitive solution then halves forever
(`the_descent_halves_a_primitive_solution`), so `sqrt 2` is irrational
(`the_model_critical_speed_is_irrational`). The single hand step is the infinite descent, the
named sorry `the_descent_halves_a_primitive_solution`. This is a **genuine arithmetic exclusion**
of exactly the shape case (i) would need. For the three-body field the analogous statement is
open: `v*` is defined by a transcendental equation (note 16), and whether it is rational at any
rational section state is not known (L5' section 7; `c4-t3-s3-l3` N7, a Mahler-type question about
one analytic germ). Recorded as the sorry
`a_computable_separation_phi_exists_for_all_rational_states`.

**The model case (ii), combinatorial.** If `Sigma` meets the rationals, the constant "no" scheme
fails and a structural certificate is needed; the program checks the finite shadow of the
coverage criterion (`the_empty_sigma_has_a_trivially_complete_scheme`). The nonempty structural
certificate itself is the sorry `every_rational_sigma_point_has_a_structural_certificate`
(Section 7).

## 7. The nonempty case: the structural certificate, and no open certificate

In case (ii) the certificate at a rational `x` on `Sigma` cannot be an enclosure. Two exact
obstructions, both already in the fleet and used here:

* **No narrow bracket.** `p2-no-algebraic-certificate` N1: no rule that reads a finite enclosure
  of a state concludes `Delta = 0`. The program makes the quantitative point exact: no uniform
  separation exists (`no_uniform_separation_exists_near_sigma`) — for every rational `eps > 0`
  there is a rational state with `0 < |Delta| < eps` — so any fixed bracket width fails near
  `Sigma`, and `phi` must be pointwise and tend to `0` (J-C1 section 6.5).
* **No open acceptance set.** `r2-g9-t3-parabolic-sigma1` Theorem B: every certificate whose
  accepting set is open misses `Z_b`; the strict barrier test `L(x) < 0` cannot certify a P point
  (Theorem E). So the certificate must be **non-open**: either a `phi` (a quantitative gap proved
  from outside the enclosure, Theorem A(c)), or a `Q`-invariant variety through the whole orbit
  (L5' Theorem 3 and Corollary E.1, the Darboux device).

By Theorem A these two are the same scheme. So the single remaining P obligation is:

> **Obligation P\*.** For every rational section state `x'`, either `v*(x')` is irrational
> (case (i)), or there is a computable pointwise `phi` valid at `x'` (case (ii)). Equivalently,
> `Z_sec` is decidable.

By Theorem A, `P*` is **exactly** T3-for-P; it is not weaker. Its two halves are the sorries
`a_computable_separation_phi_exists_for_all_rational_states` and
`every_rational_sigma_point_has_a_structural_certificate`. `P*` is open. No source supplies it,
and the program does not check it.

## 8. Sorries (the program lists exactly these seven)

| name | content | kind |
| --- | --- | --- |
| `q_p_the_stable_manifold_is_the_zero_speed_escape_set` | Q_P: zero-speed escapes are the stable manifold of the parabolic infinity | quoted, not read |
| `q_t_the_sheets_of_the_stable_manifold_march` | Q_T: the stable-manifold sheets converge without meeting the local hypersurface | quoted, not read |
| `h16_the_section_graph_and_c1_of_sigma` | H16: `v*` single, `C^1`, `Sigma = {v = v*}` a graph | open analytic input (note 16) |
| `the_descent_halves_a_primitive_solution` | the infinite descent for `p^2 = 2 q^2` | hand step in the model exclusion |
| `a_computable_separation_phi_exists_for_all_rational_states` | Obligation P\*, the `phi` half | open (the arithmetic core) |
| `every_rational_sigma_point_has_a_structural_certificate` | Obligation P\*, the variety half (L5', Q1/Q2, barrier Q) | open |
| `p_is_zariski_dense_in_the_level` | Prop 7: P is Zariski dense, blocking the f3 predicate route | quoted base (L5') |

The `5 on given` are the `given(r > 0, ...)` side conditions of the symbolic identities (Group A,
B), the analogue of the r1/p3 vehicle programs' assumption steps.

## 9. What the program checks, exactly

`uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-parabolic-finite-witness.chem.py`:
`not finished (22 theorems; resting 7 on sorry, 5 on assumptions)`. No theorem is false.
`--sorries` lists the seven names above. `ruff check` and `ruff format --check` pass.

Checked without sorry: the periapse/energy identity and the quadratic form (Group A); the
discriminant, the circular double root and the real-periapse condition (Group A); the corridor
derivative, the finite-time receding radius and the strict tail floor (Group B); the mod-4
residue exclusion and its exhaustion over small primitive pairs (Group C); the finite-model
separation-reconstructs-decision and decision-reconstructs-separation directions (Group D); and
the no-uniform-separation and empty-sigma combinatorial facts (Group D). The program proves **no
three-body dynamical fact**; those are the seven named sorries.

## 10. Summary

* **Proved.** The master equivalence (P r.e. <=> `phi` <=> decidable `Sigma_sec` <=> certificate
  scheme), that the separation and invariant-variety strategies coincide, the exact P2 geometry,
  the corridor/tail-floor arithmetic, and the model arithmetic exclusion of the empty case.
* **Open reductions.** Obligation P\* (the arithmetic core): the field irrationality/exclusion of
  case (i), or the pointwise `phi` / structural variety of case (ii). H16 and the Q_P/Q_T
  replacement inputs.
* **`strict_closed = false`.** No rational start is decided either way; T3 is not implied. The
  three research-level sub-lemmas (structural invariant variety, field arithmetic exclusion,
  global `phi`) are reported open, not closed.
