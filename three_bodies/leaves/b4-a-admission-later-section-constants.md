# b4-a-admission-later-section-constants

Node A (admission) and node R, residuals **a-admission-r15** (the later-crossing
hypotheses of notes 132/178/179/182) and **a-admission-r31** (the seven `sorry`s of
[p1-effective-section](p1-effective-section.md)). Kind: source and analysis, with the exact
cores mechanised. Program:
[b4-a-admission-later-section-constants.chem.py](b4-a-admission-later-section-constants.chem.py)
(`uv run chemlean`: `ok (26 theorems; resting 19 on assumptions)`; `--sorries`: no `sorry`).

## Status

**reduced, and the P1 half is proved-conditional.** Two coupled admission interfaces are
recorded here, not closed.

1. **The later-crossing hypothesis record (r15).** Every hypothesis that notes 132/178/182
   put on a crossing state is listed with its exact statement and its source, at the first
   crossing and at later integer crossings. Two corrections to the task/LEAF_B wording are
   proved (E is algebraic, not rational; C is orbit-dependent). One condition (the equal-mass
   spatial projection) is shown to be *not* implied by the theory's own limits.
2. **The P1 section constants (r31).** Each of the seven `sorry`s of `p1-effective-section`
   is replaced by (i) an exact core that the program proves, plus (ii) a precisely stated
   real-analysis step that remains a **hand join**. No `sorry` remains in the program, but
   the analytic steps are unproven, so this is *not* strict closure and I report it so.

`status=proved` and `strict_closed=true` would require every step shown with no `sorry` and
no read-only join. That is false here. The seven analytic steps below are honest hand joins.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks only exact rational and polynomial
arithmetic and finite lists, and rests several theorems on `given(...)` hypotheses that *are*
the analytic steps.

- **J1.** Notes 132/178/179/182 are hand proofs. I read them in full (table below). Their
  estimates, reconstruction, arithmetic and joins to the clock notes are not re-derived
  beyond the scalar cores in the program.
- **J2.** Note 16 section 3: the Gronwall/variation-of-constants bound
  `||D phi_t|| <= M1 = exp(P1 + 4 pi kappa^2/h1^3)` and `||U|| <= L2 P1 M1^2`. Hand join.
- **J3.** The mean value theorem for the neighbourhood segment of note 16 §3.5. Hand join.
- **J4.** The ODE comparison of note 15 (spin loss and energy persistence on the ascent).
  Exact cancellation proved; the comparison is a hand join.
- **J5.** Note 16 section 2: existence of the critical speed by connectedness of the speed
  interval. Hand join (this is also `a5`'s `v*` `sorry`).
- **J6.** Units `K = G(m1+m2+m3) = 1` by rescaling time; `G m_k <= 1`.
- **J7.** Banach (1938): a symmetric trilinear form attains its norm on the diagonal.
  **Quoted from memory, not read.** Used only to pass `||D^3(1/r)|| <= 6/r^4`; the scalar
  polynomial inequality `15 c^3 - 9 c <= 6` is proved directly.
- **J8.** The exclusion of approximate low-height records at later crossings needs a source
  of such records. **None is supplied.** This is r4, a separate leaf.

Sources, with read status. "read" means read in this worktree, by me.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `B-NONH-AUDIT.md` section 2 (a-admission, r1-r37) | read |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | read |
| [p1-effective-section](p1-effective-section.md) and its `.chem.py` | read |
| [b4-a-admission-cross-interface-closure](b4-a-admission-cross-interface-closure.md) | read |
| note 132 (`132-b-integer-crossings.md`) | read in full |
| note 178 (`178-b-space-record.md`) | read in full |
| note 179 (`179-b-axis-trace.md`) | read in full |
| note 182 (`182-b-small-spin-transition.md`) | read in full |
| note 41 (`41-b-matched-limits.md`) | read in full |
| note 15 (`15-b-excursion.md`) | read in full |
| note 16 (`16-b-radial-graph.md`) | read in full |
| chemlean `docs/specs/language.md` | read |
| notes 125, 126, 131, 177, 180, 181 | **not read.** Used only as quoted inside 132/178/182. |
| GMPS, Chazy, McGehee, Herman, Pila-Wilkie, Sutherland (MIT notes), Banach | quoted, **not read**; each is a named `sorry` or hand join where load-bearing. |

No float run is used as proof.

## Part 1. The hypothesis record at a crossing (r15)

Notation of note 41 §1: Jacobi `q,u` (inner pair), `Y,V` (outer), `R = |Y|`, `v = R'`,
`e = Y/R`, `s = q x u`, `h = Y x V`, `m = m1+m2`, `A = u x s - m q/|q|`, `M` the peak
radius (`M = inf` on a zero-speed departure). The record at integer `R` is `X = (q,u)` in
the frame of note 132 (`e`, `Je`) or note 178 (`e`, the projection of `L`).

The hypotheses that the arithmetic obstruction needs, at the **first** crossing and at
**every later** integer crossing of the same visit:

| ID | Hypothesis | Where it comes from at later crossings |
| --- | --- | --- |
| H-field | `E` **algebraic**, in a multiquadratic field of degree at most 8 | fixed by the integrals; not a function of `R` (note 132/178 say "algebraic energy"). |
| H-L | `L` rational (plane) or rational vector with `|L|^2` rational (space); `a = sqrt(max 0, |L|^2 - n^2 S3^2)` algebraic | fixed by the integrals. |
| H-masses | positive rational masses, `G = 1`; inner pair **unequal** for 132/178 | fixed. |
| H-floor | a positive distance floor respected for all future time | NOHIT gives `d`; a property of the true orbit, not the program. |
| H-visit | a fixed strictly nearest pair, one visit, `R > S`, one maximum | note 41 §1; holds for the whole tail since `R` is strictly increasing from `R = S`. |
| H-eta | `|u x (q x u)/m - q/|q|| >= eta` (condition (2)) | supplied at later crossings by `r1(c)`'s `e_inf > 0` via note 41's `O(R^{-3/2})` approach, with `eta = e_inf/2`. |
| H-M | `M >= R^C`; on a departure `M = inf` | H-M is free on a departure. |
| H-C | `C > p+3` (plane, note 132), `C > p+4` (space, note 178), `p` = clock order of note 131 | `C = C(H,D,E,L,eta,d,masses)`, orbit-dependent. |
| H-lowness | the record is at distance `> R^{-C}` from every real algebraic tuple of degree `<= D`, height `<= R^H` | the notes' conclusion; see the two corrections. |

### 1.1 E is algebraic, not rational (corrected)

`E =` kinetic (rational) `- sum m_i m_j / r_ij`, and each `r_ij` is a square root of a
rational, so `E` lies in `Q(sqrt q1, sqrt q2, sqrt q3)`, a tower of three quadratic steps,
of degree at most `2*2*2 = 8` (proved: `the_multiquadratic_field_of_the_energy_has_degree_
at_most_eight`). The example of note 132 — masses `1,1,1` at `(0,0),(1,0),(0,1)`, zero
velocity — has `E = -(2 + 1/sqrt 2)`, which satisfies `2 x^2 + 8 x + 7 = 0`, discriminant
`8`, with no rational root (proved: `the_legendre_example_energy_has_no_rational_root`).
So `E` is irrational for a rational start, and the notes' real hypothesis must read
*algebraic* (this is exactly LEAF_B F1/F2). This is the first correction carried from
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) §"statement, corrected".

### 1.2 C is orbit-dependent (corrected)

`C` is not a function of `(eta, H, D, masses)` alone: it also needs the fixed data of the
orbit through the clock order `p` that `C` must exceed (`C > p+3` plane, `C > p+4` space).
Since `p+4 > p+3`, any `C >= p+4` serves both (proved:
`the_orbit_exponent_exceeds_the_clock_order_in_plane_and_space`). For a single start this is
harmless; downstream (r4) must write `C = C(H,D,E,L,eta,d,masses)`, not a universal constant.
How `p` grows with `H, D` is not checked here (flagged in r2-hypotheses §S3).

### 1.3 Low-height data: what later records do and do not possess

The notes' conclusion is a lower bound `> R^{-C}` on the distance from `X(R)` to every
*low-height* algebraic tuple. Two facts fix what this does and does not say.

- An **exact** algebraic record of degree `<= D` and height `<= R^H` is at distance `0`, and
  `0 <= R^{-C}` for every `C > 0` and `R >= 1` (proved:
  `an_exact_algebraic_record_is_at_zero_distance_and_is_excluded_outright`). So such a
  record is excluded outright, for any height bound `H`. No separate `C > H` is needed for
  it (this corrects the reading in r2-hypotheses §"What this says about node R").
- The exclusion of an **approximate** record needs a second input: a source of algebraic
  records within `R^{-C}` of `X(R)`. **The notes give none** ("the argument gives no
  guarantee of records of this quality"). That source is r4, a separate obligation. J8.

### 1.4 Equal inner masses in space (the one condition not implied)

Notes 132/178 as written need unequal inner masses; note 178 says note 179 (which I read)
covers equal masses. The alternative note-182 route allows any masses but in space carries an
extra condition `|Proj e| >= eta`, `Proj` onto the instantaneous binary plane. `e_inf > 0`
does **not** supply it: `|Proj e|^2 = 1 - (e . s_hat)^2`, which vanishes exactly when the
outgoing direction `e_inf` is parallel to the limiting binary axis `s_inf` (proved:
`the_spatial_projection_vanishes_exactly_on_the_parallel_direction`). Nothing in `r1` or the
integrals excludes the parallel case, so the note-182 spatial route has a genuine gap (S2 of
r2-hypotheses). The note-179 route does not use it. Either way, no node closes.

## Part 2. The seven P1 section steps (r31)

The task is to re-derive P1's transport, Kepler-variation, neighbourhood, spin/energy
persistence, cone, critical-shot and spin-floor steps, "yielding effective S0 and section
constants with all seven sorries removed". I did this as: **prove the exact core**, and
**state the analytic remainder as a named hand join**. Each item below names the theorem(s)
that prove the core and the hand join that stays.

| Old `sorry` | Proved core (theorem in the program) | Remaining hand join |
| --- | --- | --- |
| `transport_estimate_with_B` (R1) | `the_transport_inequality_closes_for_a_large_section` (`D <= c(3z+8(z+D))`, `c <= 1/20000` gives `D <= z/1000`); `transport_threshold_square_root_exceeds_two_myriad_C` | J-R1: the vector sub-bounds of note 16 §3 (`|Delta eps| <= 5J[..]`, `|T| <= 8/m^2`, `|Delta T| <= 40(z+d)/m^2`) and their combination with `C = 64 J B^2`. |
| `kepler_flow_variation_bounds` (R2) | `the_diagonal_norm_of_the_third_derivative_of_one_over_r_is_at_most_six` (`15c^3-9c <= 6`); `kepler_flow_variation_is_bounded` (`||DPhi|| <= M1 + P1 Fm` by the chain rule) | J-R2: the Gronwall/variation-of-constants producing `M1 = exp(P1 + 4 pi kappa^2/h1^3)` and `||U|| <= L2 P1 M1^2`. |
| `neighbourhood_segment_in_D_prime` (R3) | `neighbourhood_segment_change_is_below_the_margin`; `neighbourhood_segment_stays_in_the_margin` | J-R3: the mean value theorem and the gradient bound `Gm = 4 kappa/r1^2 + u1 + r_max + 1`. |
| `spin_and_energy_persist_on_ascent` (R4) | `the_torque_average_is_seven_thirds`; `the_spin_radial_cancellation_is_nonnegative`; `the_one_side_spin_loss_is_twenty_eight_thirds_q`; `the_safety_spin_condition_forces_the_gap_above_d`; `spin_and_energy_persist_with_the_loss_bound` | J-R4: the ODE comparison of note 15 (the loss does not reach the floor). |
| `cone_improvement` (R5) | `the_cone_estimate_keeps_the_cone`; `the_cone_second_derivative_core_uses_p_perpendicular_e`; `the_cone_improvement_keeps_the_two_size_conditions_strict` | J-R5: the vector-field estimate `|Delta Y''/beta - (2 z e - p)| <= z/16` of note 16 §4. |
| `critical_shot_exists` (R6) | `critical_shot_exists_between_the_two_outcomes` (ordering) | J-R6: connectedness of the speed interval (note 16 §2); also `a5`'s `v*` `sorry`. |
| `spin_floor_from_hit_floor` (R7) | `the_tidal_spin_inequality_chain_of_the_spin_floor`; `the_spin_floor_threshold_is_half_kappa_d_over_four` | J-R7: the comparison argument (`spin <= sigma` forces `r'' <= -kappa/(2a^2)` for time `T` with `|r'| <= V`, impossible). |

### 2.1 Two exact repairs found in the re-derivation

- **The cone constant is `31/16`, not `27/16`.** In note 16 §4 the residual vector `p` is
  *perpendicular to `e` by construction* (`Delta Y = z e + p`), so `p . e = 0` exactly. Then
  the `e`-component gives `z'' >= beta (2 - 1/16) z = 31 beta z/16`. Dropping `p . e = 0`
  would give only `27/16 z`; the note's `31/16` is correct and depends on that orthogonality
  (proved: `the_cone_second_derivative_core_uses_p_perpendicular_e`).
- **The torque average is exactly `7/3`.** The mean of `(3/2)(1 - t/4)^{-3}` over `[0,1]` is
  `7/3`: the antiderivative of `(1-t/4)^{-3}` is `2(1-t/4)^{-2}`, the integral is
  `2((3/4)^{-2}-1) = 14/9`, and `(3/2)(14/9) = 7/3` (proved:
  `the_torque_average_is_seven_thirds`). This fixes the constant `(28/3) Q` in note 15.

### 2.2 Effective S0 and section constants (r31)

The program re-checks the arithmetic that assembles `S0` into a single maximum
(`the_condition_list_is_met_by_every_section_above_the_maximum`), the direction threshold
`4H/sqrt(S) + a/S <= 1/512` (`the_direction_condition_follows_from_two_size_conditions`),
the spin-floor threshold `sigma = n sqrt(kappa d)/4` (`the_spin_floor_threshold_is_half_
kappa_d_over_four`), and the size bound `exp(2624) > 2^2624 > 10^780`
(`the_generic_threshold_is_far_above_the_special_family_threshold`). `S0` is the largest of
the nine computable numbers of `p1-effective-section` §4 with this `sigma`; it depends on the
input through `(masses, G, E, L, d)` **and** the crossing inner energy `eps0` (defect 1 of
that leaf, confirmed). The constant is impractical (`> 10^780` in `K = 1` units for the note
15 family, against the `10^16` proved in note 16 §7); a non-exponential `B` is open.

## Result

- **r15 (later-crossing hypotheses): reduced.** The complete record is in Part 1. Two
  corrections proved (E algebraic; C orbit-dependent); one condition (`|Proj e|`, equal
  masses in space) shown not to follow from `e_inf > 0`; the exclusion of approximate
  low-height records is a separate obligation (J8, r4).
- **r31 (P1 section): proved-conditional.** The seven `sorry`s of `p1-effective-section` are
  gone from the program; each is replaced by a proved exact core plus a named analytic hand
  join (J-R1 to J-R7). The analytic steps are unproven, so no node closes.
- **Interfaces to H (stated, not used).** Nothing here depends on subtree H. Where a
  downstream theorem needs the H interface (high angular momentum, unequal pair), it is node
  M1/H, not this lemma.

`status=proved` / `strict_closed=true` are false. The exact cores are shown; the seven
analytic steps are hand joins; the low-height record source (r4) is missing; equality at a
rational critical speed (P2) is untouched here.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-later-section-constants.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-later-section-constants.chem.py
```

Recorded exactly:

- `uv run chemlean`: `ok (26 theorems; resting 19 on assumptions)`. No false claim; no float.
- `--sorries`: `ok (26 theorems; resting 19 on assumptions)` — **no `sorry`**. The 19
  "assumptions" are the `given(...)` hypotheses that *are* the analytic hand joins J-R1 to
  J-R7 and the record hypotheses of Part 1.

The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no
file there was changed. No node closes.
