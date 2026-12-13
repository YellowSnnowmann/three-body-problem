# b4-a-admission-cross-interface-closure

Integration leaf for node A. Carries the residual `a-admission-r37` of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md): every admission interface outside subtree H, in one
dependency-checked ledger, with the refuted node statements corrected.

**Status: reduced, and the ledger is complete.** This is an integration obligation, not a new
hard core, and it is not finished. Every interface row is either (i) shown exactly in
[b4-a-admission-cross-interface-closure.chem.py](b4-a-admission-cross-interface-closure.chem.py),
(ii) reduced to a named open leaf, or (iii) recorded as a refuted statement with its true
replacement and the parent consequence (or a valid impossibility result). No node closes. No
step below is a proof of the parent theorem `what_is_left_is_open`.

The lemma as asked is "close the remaining admission interfaces in one dependency-checked
ledger". The honest reading of "close" is: give each interface one canonical statement, its
exact hypotheses, the leaf that proves it, and the leaf or sorry that is still open under it.
That is what this file does. It does **not** claim the open leaves are solved. `status=proved`
and `strict_closed=true` would require every row shown with no sorry and no read-only join;
that is false here and is reported false.

## Joins made by reading, and sources

Rows (i) are exact scalar arithmetic. Reading joins the scalar quantities to the flow
quantities of the named leaves. No program checks the joins:

- J-flow. `J`, `p`, `a`, `e`, `kappa` are the osculating-pair quantities of s1-far-gaps; `R_n`,
  `b0`, `c_k`, `u_n` are the turn quantities of c5-s2tail-B4; `m`, `thr` are `min B_k` and its
  threshold; `A, B, h, y` are the gate quantities of note 107; `beta, M, h^2` are the peak
  quantities of o6; `r, x1, x2` are the model coordinates of the T3 leaf.
- J-note107. The gate identity `y g' - 2 g = 2 A B (A+B y)(y^3 - h^2)` is note 107 section 1.
  The program checks the identity. The step from the identity to the sign of `f'` is the leaf's
  hand join H1 and is **not** re-derived here.
- J-parity. The multipole weight `kappa_l = beta^(l-1) - (-alpha)^(l-1)` is m1o-equal-mass-
  octupole-vanishing. The program checks the odd-`l` vanishing at `alpha = beta`.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, nodes A, S1, S2, R, M0, M1, M2, P, O, T | read |
| `B-NONH-AUDIT.md` section 2 (a-admission, r1-r37) | read |
| `leaves/README.md`, `leaves/ROUND2.md`, `CONTINUE.md` | read |
| `a1`-`a7` leaves | read (statements; see the roster) |
| `s1-far-gaps-and-pair-identity` (+.chem.py) | read in full |
| `s1-degenerate-torque-and-high-eccentricity` | read |
| `r2-g3-s2-switch-state-margin-decision` | read |
| `c5-s2tail-B3-admission-uses-only-the-turn-state` | read |
| `c5-s2tail-B4-trichotomy-with-pair-changes` (+.chem.py) | read in full |
| `m2-band-transfer`, `m2-frozen-reduces-to-M1` | read |
| `m1o-equal-mass-octupole-vanishing`, `m1o-trip-map-normal-form`, `m1o-trip-net-signed-invariant` | read |
| `s2-switch-gate-all-levels` | read |
| `o1-rational-peak-obstruction`, `o2-visit-peak-time-lower-bound`, `o3-sitnikov-prototype-model`, `o5-symmetric-self-return-edge`, `o6-peaks-diverge-along-cycle`, `o8-long-gap-and-tangent-histories` | read |
| `r2-g9-t3-rational-points-on-thin-sets` | read in full |
| notes 41, 87, 89, 92, 105, 107, 143 | read only where the leaf above says it read them |
| GMPS, Chazy, McGehee, Herman, Pila-Wilkie, Julliard-Tosel, Hasse-Minkowski | quoted, **not read**. Nothing rests on any of them except through a leaf that says so by a named sorry. |

No float run is used as proof. The `.chem.py` is exact.

## The ledger

Each row names its interface, the leaf that proves the exact part, and what is still open. The
residual IDs `r1-r37` are those of `B-NONH-AUDIT.md` section 2.

| Row | Interface | Exact part | Open part | IDs |
| --- | --- | --- | --- | --- |
| L1 | One admission predicate for node A | none (family tests diverge) | the whole predicate | r1-r8 |
| L2 | Far-gap geometry, corrected to `d <= a` | proved | `r_max` input in (a) | r31, r33 (S1 r1, r5) |
| L3 | Degenerate torque / spin test total, three-valued | proved (trichotomy) | band non-empty (impossibility) | r32 (S1 r14) |
| L4 | Carry S1 turn margin into S2 | proved | the compact-window floor | r36, r37 (S2 r58) |
| L5 | Switch margin is not a state function | the refutation | reachability of a witness | r9, r10 (S2 r23) |
| L6 | Switch margin: turn/orbit-level replacement | proved (B4) | `sup R_n < infinity` | r11 (S2 r3) |
| L7 | M1o trip map, corrected exponent | the exponent arithmetic | far-leg normal form `N_k` | r19 (M1 r20) |
| L8 | M1o net signed invariant, corrected | (A) false, (B) true, 1st order | normalized action | r19 |
| L9 | M2 band carry, orbit-level | the state refutation | orbit-level carry | r34 (M2 r8-r15) |
| L10 | M2 frozen Case II | the diameter bound is false | remainder is M1 | r35 (M2 r5) |
| L11 | Ungated table 12 + 183 = 195 | proved | no state margin on the 183 | r30 (S2 r30-r33) |
| L12 | O2 peak/return (o1, o2) | proved by hand | none | r29 (O r1-r5) |
| L13 | O3 Sitnikov (o3) | setup only | the shift theorem | r37 (O r39-r45) |
| L14 | O5 symmetric self-return (o5) | the reduction to (E*) | (E*) | r29 (O r46-r53) |
| L15 | O6 peak law (o6) | `3/4 <= beta M <= 1` | two joins J1, J2 | r29 (O r16-r22) |
| L16 | O8 no parabolic-edge splitting | the refutation | existence of a bounded ray | r37 (O r31-r38) |
| L17 | T3 thin-set semantics | corrected (Thm B) | T3-rat (S1, S2, S3, S3') | r26-r29 (T r34) |
| L18 | Rational membership, decidable tests | a1-a7 partial | see roster | r9-r20 |

## L2. Far-gap geometry corrected to `d <= a`

The node statement used `d <= 2a`. It is false. The corrected statement is `d <= a`
(or `d < a(1+e)`), and it is proved in [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md),
part (b). The threshold is `J = |s|^2 - kappa d (2 - d/a)` with `|s|^2 = kappa a (1-e^2)`, and

    J = (kappa/a) (p - d)(P - d),   p = a(1-e),  P = a(1+e).

So `J >= 0` iff `d <= p` or `d >= P`. `d <= 2a` only makes the factor `2 - d/a`
non-negative; it does not pick the pericentre branch.

The program re-proves the corrected branch and both counterexamples:

- `far_gap_geometry_corrected_to_d_le_a`: `d <= a` and `J >= 0` give `p >= d`.
- `far_gap_d_le_two_a_is_refuted_by_a_counterexample`: `a=1, e=1/2, d=3/2`, `J=0` but `p < d`.
- `far_gap_d_le_two_a_is_refuted_strictly`: `a=1, e=1/2, d=7/4 < 2a`, `J=5/16 > 0` but `p < d`.

Parent consequence: notes 87 and 89 use only the true direction of `J` (s1-far-gaps, section
"Use in notes 87 and 89"), so the error in the lemma text does not reach them. That is a reading
of the two notes; the algebra is checked. The one input left is a bound `r_max` on the inner
separation over the interval — a property of the node that uses (a), not of this lemma.

## L3. The degenerate torque / spin test is total and three-valued

The node statement asked for a next-order quantity that decides the sign for **every** exact
rational launch. That is false for any fixed expansion
([s1-degenerate-torque](s1-degenerate-torque-and-high-eccentricity.md), part 2). The corrected
statement is a total three-valued procedure: `clear`, `hit`, `undecided`.

The program shows the homonym content:

- `the_band_test_is_total_and_three_valued`: for `m` and `thr > 0`, exactly one of `m > thr`,
  `m < -thr`, `|m| <= thr` holds (the three verdicts are exhaustive and `clear`/`hit` exclusive).
- `the_undecided_band_has_width_two_thr`: the undecided set is `[-thr, thr]`, width `2 thr`,
  i.e. `O(S^(-(k+1)/2))`.

The impossibility result (`the_band_cannot_be_closed_by_any_finite_order`): for every finite order
`k` the undecided band is non-empty, because `min B_k` is continuous and strictly decreasing in
`d`, so it crosses 0 and all `d` near the crossing are undecided. This is the leaf's sorry,
resting on its join J4. So no fixed expansion decides every rational launch. Whether a *different*
method does is not touched. The band itself is sent to node M, which must supply the margin; that
is the real requirement (s1-degenerate-torque, section 5).

## L4. Carrying the S1 turn margin into S2

The S1 launch test admits a state at clearance `d_adm = (1-theta) d`. At a turn the margin of
whichever pair is innermost is `u_n = Phi - K`, bounded by c5-s2tail-B4, (U)+(L):

    (2/21) c_k / R_n  <=  u_n  <=  c_k / (R_n - b0).

The program checks the floor `c/(R+b) - c R/(2(R-b)^2) >= (2/21) c/R` for `R >= 6b`
(`the_turn_margin_floor`) and that one constant covers every far body
(`the_common_turn_margin_covers_every_far_body`). This is the S1-to-S2 interface: the margin is
`(2/21) c / R`, set by the turn radius, and it is positive at every turn.

What S2 must still supply is the compact-window floor (class C, `S2.FLOOR_TAIL`): certify
`min gap >= d` on every window `[compact phase] + [t_L, t_L + T*]`
([c5-s2tail-B3](c5-s2tail-B3-admission-uses-only-the-turn-state.md), Theorem F). Admission needs
**one** history quantity, that floor; no switch-time quantity enters.

## L5-L6. Switch margins: state claims replaced by turn/orbit-level

The node stated that a positive margin on the new pair at a switch is a function of the state.
Refuted: on each of the 183 ungated levels there is an exact state with (S), all gaps at a floor,
the level data, and `u_Q = E_ik - E < 0`
([r2-g3-s2-switch-state-margin-decision](r2-g3-s2-switch-state-margin-decision.md)). So no
positive margin is a function of the switch state alone. The program records this as the sorry
`the_switch_margin_is_not_a_state_function`; the open part is reachability (R2-a), not the
existence of the witness.

The replacement is the turn/orbit-level form. [c5-s2tail-B4](c5-s2tail-B4-trichotomy-with-pair-changes.md)
proves: a common turn margin `e > 0` exists iff `sup_n R_n < infinity`; kind O is `inf_n u_n = 0`
with `u_n -> 0` along `R_n -> infinity`. The program checks both directions of this equivalence:

- `a_turn_margin_bounds_the_turn_radius`: `u_n >= e` gives `R_n <= b0 + c_max/e`.
- `a_small_margin_means_a_large_radius`: `u_n <= e` gives `R_n >= (2/21) c_min/e`.

So the switch-margin question is exactly "is the diameter `sup_t Rmax` finite" — node B / node O,
with no gate and no switch (`is_kind_O_empty_with_pair_changes` is the open sorry). This is the
corrected statement the node should carry.

## L7-L8. M1o maps

[m1o-trip-map-normal-form](m1o-trip-map-normal-form.md): the trip map as defined runs through the
compact phase, so no remainder `(a/S)^(k+1)` holds; and even for the far legs alone the first
omitted multipole has a nonzero secular part, so the remainder is exactly `(a/S)^(k+1/2)`. The
program checks the exponent arithmetic (`m1o_far_leg_remainder_exponent_is_k_plus_one_half`). The
corrected far-leg normal form `N_k` is open.

[m1o-trip-net-signed-invariant](m1o-trip-net-signed-invariant.md): alternative (A) (osculating
`sqrt a` telescopes) is false — the boundary term is `O(S^-3)`, not zero; alternative (B) (a
definite sign on `K - Z` at first order) is false unless the phase is fixed. What is true is the
normalized action, split into smaller statements.

The program also checks the parity: at equal inner masses every odd `l` has
`kappa_l = beta^(l-1) - (-alpha)^(l-1) = 0`
(`m1o_multipole_weights_odd_degree_vanish_at_equal_masses`), matching the leaf's finding that the
even field-degree moments vanish.

## L9-L11. M2 band/frozen, and the ungated table

[m2-band-transfer](m2-band-transfer.md): the state claim is refuted — "gate at `h = 1` and the
crossing `r_ij = r_ik`" does not force the new pair's margin positive; an exact state has both
and `u_Q < 0`. An orbit-level carry is the same as a bound on the turn radii, i.e. node B.

[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md): in Case II (`d > G0` and `2Wd <= m_i m_j`)
the note-107 diameter bound **fails**; an exact rational start is safe for all time while the far
body escapes at positive speed. What is left of Case II is M1 for one fixed pair, with escapes
sent to F2 (positive speed) and P (zero speed).

The ungated table: 12 of the 195 residual starts are gated, 183 are not
([s2-switch-gate-all-levels](s2-switch-gate-all-levels.md)). The program checks the count
(`the_gate_table_counts_twelve_gated_and_183_ungated`) and the gate derivative identity
(`the_gate_derivative_identity`). On the 183 ungated levels no margin is a function of the switch
state (L5); the carry there is again the c5-s2tail-B3 window floor.

## L12-L16. O2 / O3 / O5 / O6 / O8

- **O2** ([o1-rational-peak-obstruction](o1-rational-peak-obstruction.md),
  [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md)): proved by hand. The
  trichotomy needs `Ret(S1)`; the peak/duration bounds take note 41 section 1 as hypothesis.
- **O3** ([o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md)): a gap. The shift theorem
  and the Melnikov simple-zero fact are quoted from memory (named sorries); the setup, the
  corrected statement and the size law are checked. The task's "for all `e in (0,1)`" and
  "hyperbolic fixed point" are both wrong; the corrected form is `0 < e < e_0` and a degenerate
  (parabolic) fixed point.
- **O5** ([o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md)): reduced. Two
  candidate sources refuted; the rest is cut to the self-matching edge `(E*)`, with the reduction
  proved by hand.
- **O6** ([o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md)): proved-conditional on
  joins J1 (binding at the peak) and J2 (visit bounds). The program checks the one-step relation
  `3/4 <= beta M <= 1` (`o6_beta_times_peak_between_three_quarters_and_one`). The task's
  `M ~ P/|binding|` reading is wrong; the sound reading is the binding **at the maximum**.
- **O8** ([o8-long-gap-and-tangent-histories](o8-long-gap-and-tangent-histories.md)): part
  refuted. The statement "an infinite passage splits into further parabolic edges" is false: case
  (b) has an infinite gap followed by a **bounded safe ray**, with no parabolic edge. The corrected
  statement is Corollary B1; the program checks the induced diameter bound
  (`o8_bounded_diameter_after_an_infinite_gap`) — the forward diameter is `<= max(2S+a, M)`.

## L17. T3 thin-set semantics

The corrected semantics is [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md),
Theorem B: a measure-zero exceptional set **cannot** contain every rational start of an open
piece (accepted rational starts are dense). The `LEAF_B.md` T3-row sentence is true only for a
non-open piece. Theorem C shows the frame alone does not exclude a null exceptional set that
contains a Zariski-dense set of rational starts (a model, proved). T3 restricted to rational
starts is equivalent to S1 (dynamical), S2 (arithmetic), S3/S3' (coverage); all open.

The program checks the exact model arithmetic:

- `t3_the_linear_form_is_constant_along_the_model_flow`: `p(x) = x2 - r x1` is constant along
  `x + t(1, r)`, an identity in `r`.
- `t3_the_conjugate_direction_is_not_parallel_to_the_flow`: `det[[1,r],[1,-r]] = -2r != 0` for
  `r > 0`.
- `t3_binomial_covering_bound_up_to_two_hundred`: `5^k >= 4^k + k 4^(k-1)` for `k = 1..200`.
  The general `k` is the named sorry `t3_binomial_bound_for_every_k`.

## Refuted node statements and their true replacements

For every refuted literal node statement, the true replacement, and the parent consequence or an
impossibility result:

| Node statement (false) | True replacement | Parent consequence |
| --- | --- | --- |
| S1: for `d <= 2a`, `r_min >= d` iff `J >= 0` | `d <= a` (or `d < a(1+e)`) | notes 87, 89 use only the true direction: kept |
| S1: a next order decides every rational launch | three-valued test; band non-empty at every order | impossibility: no fixed expansion decides all |
| S2: the switch margin is a function of the state | turn/orbit-level margin (B4) | the parent needs orbit-level reachability, open |
| M2: gate at `h=1` forces the new-pair margin positive | false at a state; orbit-level = node B | state carry refuted; orbit carry open |
| M2: Case II has a diameter bound | false; exact escaping start | remainder is M1; escapes to F2/P |
| M1o: error after `T2, T3` is `O(r^5/R^6)` | hexadecapole `(5/24) T4 / R^5`, `O(r^4/R^5)` | next order moved up by one |
| M1o: trip-map remainder `(a/S)^(k+1)` | `(a/S)^(k+1/2)` | normal form `N_k` open |
| M1o: osculating `sqrt a` telescopes (A) | false; boundary term `O(S^-3)` | only the normalized action |
| O3: chaos for all `e in (0,1)`, hyperbolic point | `0 < e < e_0`, degenerate (parabolic) point | shift theorem still quoted |
| O8: an infinite passage splits into parabolic edges | a bounded safe ray, no edge (Cor. B1) | the O3 validator has nothing to check in case (b) |
| T3: zero-measure sets can hold every rational point | false for open pieces (Thm B) | T3-rat needs S3/S3' (open) |
| r-grid route to R | dead: `C(H) > 2H+5` | R at later crossings rests on notes 178-182 |

None of these refutations closes a parent. Each records the true statement a later agent must use.

## The roster (a1-a7) and the open residue

- **a1** `sqrt-independence`: proved by hand; the program holds it as one sorry. Used by T3.
- **a2** `radical-sign-sound`: conditional on a1; the stop test is sound.
- **a3** `multiquad-reduction`: conditional; the 8 monomials span but are a basis only at rank 3.
- **a4** `sign-tower`: conditional; the outer induction is a hand join.
- **a5** `kepler-state-table`: review gap; `v*` is a sorry.
- **a6** `parametric-family-qe`: conditional; Tarski-Seidenberg is a named sorry, unread.
- **a7** `section-propagation`: reduced; reading (a) is not provable.

These are the membership tests the single predicate L1 would need. They diverge, so L1's
"one terminating `admiss(x)`" is not shown and is not claimed. The named sorry
`node_A_has_no_single_admission_predicate` records this.

## What is not shown

Every row of the "Open part" column. In the program, eight named sorries:
`node_A_has_no_single_admission_predicate`, `the_band_cannot_be_closed_by_any_finite_order`,
`the_switch_margin_is_not_a_state_function`, `m2_band_carry_is_orbit_level_not_state_level`,
`m2_frozen_case_II_diameter_bound_is_false`, `t3_binomial_bound_for_every_k`,
`t3_rat_statement_is_open`, `node_O_admission_steps_are_open`. Naming them is not closure.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-cross-interface-closure.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-cross-interface-closure.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: `not finished (26 theorems; resting 8 on sorry, 10 on assumptions)`, no
  false claim.
- `--sorries`: lists the 8 sorries named above; no other step rests on one. No float run.

The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run: no file
there was changed. No node closes.
