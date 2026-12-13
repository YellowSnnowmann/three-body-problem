# b4-o-oscillatory-b8-gate-pairchange: the gate, pair changes, and the next-launch pair

Serves group `o-oscillatory`, node O (rows O1, O2, O3 of `LEAF_B.md`), the transition side.
Kind: **reduction + new proof**. Program: `b4-o-oscillatory-b8-gate-pairchange.chem.py`
(`uv run chemlean`: 44 theorems; resting 2 on sorry, 34 on assumptions; `--sorries` lists
**one**). Markdown is under 500 lines.

**Inventory residuals covered:** `o-oscillatory-r33` (note-107 gate), `o-oscillatory-r34`
(changes of nearest pair / L4 next-launch pair identity), `o-oscillatory-r36` (wrong-side
tangency at a return).

**Status: proved-conditional, `strict_closed = false`.** The note-107 gate `r_jk < t p` (r33)
is now **proved** from the geometric configuration down to a single hardware join, `L^2 <= 2 T I`
(Cauchy-Schwarz). The one-factor / no-additive-loss Jacobi bookkeeping (r34) is **proved**
outright. The r36 *logic* (the section-7 test rejects a wrong-side tangent maximum) is
**proved**; the r36 *occurrence* is the single named `sorry`, and it is gated by the open
existence `E*` (r23), so it is not an independent residual. No float run is used.

## What changed from the previous attempt, and why

The previous version left the whole note-107 derivation as one `sorry`
(`note_107_gate_derivation`) and rested its "key reduction" (a *label-free* floor over the
phase-saturated re-entry set) on `HN2`. Both are now fixed:

1. **The gate is proved.** The chain `K <= g(y)` is closed in chemlean, and the two
   geometric inputs the note asserts are now *derived*: the far-position identity and the
   potential bound (section 2), the identity and the inertia bound in their general
   whole-band form. The band-maximum step (the maximum of `g` on
   `[t, 1+h]` is at an endpoint) is proved by two monotonicity theorems, not assumed.
2. **The `HN2` dependence is retracted and corrected.** The sibling leaf
   `b4-o-oscillatory-b6-hn2-compact-certificate` (read) shows `HN2` fails **exactly when** the
   phase-saturated `Q` meets the collision set (`Q ∩ Sigma_c ≠ ∅`, its Theorem B), so no finite
   T1-to-T6 certificate exists over such a `Q` (its Theorem A', Corollary A', Theorem C); and it
   shows `HN2` *holds* in the wide regime (`m_Q > d`, plus a passage-level inner floor and the
   exit, its Theorem W2). Which side the rule's own `Q` lies on is not decided there (it needs
   `J-cross`). So a saturated certificate is not *available* here, and the previous "label-free
   floor over the saturated set" cannot rest on it. The correct object is the *statewise*
   certificate on the box of the **actual** re-entry point `y_k` (b6 Theorem E'), whose T2
   bounds all three gaps; that floor is label-free and needs no pair identity, and its
   existence is the orbit's safety (O1), not a uniform-over-phase statement. This removes a
   premise that is not established, and puts the r34 reduction on a correct footing.
3. **The r36 occurrence is localised.** It is not a self-contained question: it is the `F*`
   sign question (r24) on the `E*` orbit (r23). Stated as a precise obstruction, not as an
   open reduction.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` sections 1-3 | **read** (full). The band `max(r_ij,r_ik) <= h p`, the four estimates `L^2<=2TI`, `K<=MIU^2`, `MI<=p^2(Ay^2+Bh^2)`, `U<=(A/y+B)/p`, and the level table. The estimates are now **derived** (section 2); the table is quoted. |
| `b_handover_gate.chem.py` | **read.** Reused: the identity `y g' - 2 g = 2 A B (A + B y)(y^3 - h^2)`. |
| `leaves/b4-o-oscillatory-b6-hn2-compact-certificate.md`, `.chem.py` | **read** (full). The conditional failure of HN2 when `Q` meets the collision set (Theorem A', C), the wide route where HN2 holds (Theorem W2), and the correct phase-local replacement (Theorem E'). Cited for the r34 correction. |
| `leaves/s2-jacobi-change-map.md`, `.chem.py` | **read.** The map `q' = Y + (m_j/kappa) q`, `Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y`; `A^T W' A = W`; the Euclidean factor `<= phi`. |
| `leaves/s2-switch-certificate-carry.md`, `s2-switch-gate-all-levels.md` | **read.** Theorem A (a gated shared body forbids the ij<->ik switch); the additive-loss divergence; the table (12 of 195 levels, 26 level-body pairs). |
| `leaves/r2-g4-ledger-L4-reentry-pair-identity-handoff.md`, `.chem.py` | **read** (both). The three-way routing, the rational start `a=(-8,0), b=(8,0), c=(0,15)`, `S=15`, the tied re-entry, the isosceles criterion `3 r^2 >= 4 R^2`. |
| `leaves/r2-g8-o-close-encounter-transitions.md` | **read** (full). Items 1-5 of Theorem U; HN1, HN2, HN3; sec 6 (pair change) and sec 7 (HN2 may be false). |
| `leaves/b4-o-oscillatory-cycle-symmetric-edge.md` section 5 | **read.** The note-143 section-7 sign test and the four local forms of the phase zero; the r36 occurrence stated open. |
| `leaves/README.md`, `LEAF_B.md`, `B-NONH-AUDIT.md` sections 9, 11 | **read.** Node O rows and the residual index. |

No outside paper is used or quoted. Notes 143, 39 and 41 are used only as read through the
leaves above; nothing here rests on them directly.

Hand joins (no program checks them; each is named below or in the program docstring):

* **J-inertia.** `L^2 <= 2 T I` for the centre-frame angular momentum `L`, kinetic energy `T`
  and moment of inertia `I`. Cauchy-Schwarz on `L = sum m_a x_a x v_a`. Standard, textbook;
  the program takes it as the `given` hypothesis of `the_energy_split_bounds_K_by_the_inertia`.
  This is the **only** hardware join of the gate.
* **J-contra.** The one-line logical step closing r33: the chain gives `K <= g(y)` and the band
  theorem gives `g(y) < K` for every `y` in `[t, 1+h]`; the actual ratio has `y <= 1+h`
  (triangle inequality `r_jk <= r_ij + r_ik <= (1+h) p`), so it cannot lie in `[t, 1+h]`, hence
  `y < t`. No program checks the contrapositive; the two halves are checked.
* **J-tie.** The nearest pair is continuous in time, so a change needs a tie `r_ij = r_ik = p`
  with `r_jk >= p`. Standard; the program checks the arithmetic of the contradiction.
* **J-chan.** The change map and its two metric identities are `s2-jacobi-change-map` (read);
  the vector case follows from the scalar quadratic forms by polarisation.
* **J-route.** The three-way routing of `r2-g4-ledger-L4` (read): the launch pair is certified
  strictly nearest at launch, so no tie involves it; a tie is between two other pairs and goes
  to the M2 gate.
* **J-HN2.** The correction of the floor argument is the conditional replacement of
  `b4-o-oscillatory-b6` (read). The statewise certificate is b6's Theorem E'.
* **r36-occ.** The single `sorry` below.

The earlier product join **J-product** is no longer a hand join: the product of the inertia and
potential bounds is the proved theorem `the_product_of_the_inertia_and_potential_bounds`.

## 1. The statement, made precise

Fix the exact rational rule of the O-fleet: masses, the section radius `S1`, the hit distance
`d`, the note-107 constants `(t, eta, G0)` for the gated levels. Let `y` be a state at an
inward re-entry `R = S1`, `R' <= 0`, and let the **compact passage** run from `y` to the next
outward launch `R = S1`, `R' > 0`.

> **(1) Gate (r33).** On the band `max(r_ij, r_ik) <= h p` (`h >= 1`, `p = min(r_ij,r_ik)`,
> `i` the shared body) with `g(y) = (A/y+B)^2 (A y^2 + B h^2)` and `K = 2 W M L^2`, if
> `g(t) < K`, `g(1+h) < K` and `eta(t) > 0`, then `r_jk < t p` throughout the band.
>
> **(2) No gated switch.** If the gate holds for the body `i`, then the two pairs `ij`, `ik`
> never exchange nearest status on the passage. (12 gated levels, 26 level-body pairs.)
>
> **(3) One factor, no additive loss (r34).** On all 195 levels, a change of nearest pair
> inside the compact passage does not affect the gap floor: the certificate on the actual
> re-entry box bounds all three gaps, so the floor is label-free. The label enters only at the
> exit `R = S1`, where the state is rewritten by the fixed rational Jacobi map `A`: weighted
> width is preserved exactly, Euclidean width grows by at most one mass-only factor `< 2`,
> applied **once** in the description of the exit box and **not** carried to the next passage.
> No additive loss accumulates. (The uniform-over-phase form of this is not established; see
> section 4.)
>
> **(4) Next-launch pair (L4).** The gap floor does not require the pair identity at the next
> launch. For the exhibited rational start (masses 1, 1, 1; `a=(-8,0)`, `b=(8,0)`, `c=(0,15)`;
> `S=15`) the re-entry has two equal smallest gaps, so no enclosure decides the pair; but the
> tie does not involve the launch pair `{a,b}`, so routing sends it to the M2 gate and the
> label-free floor still covers it.
>
> **(5) Wrong-side tangency (r36).** At a return the passage edge is a zero `psi_0` of the
> matching function `M`. The note-143 section-7 test (`M > 0` arbitrarily near `psi_0`) holds
> for a regular zero, a tangent minimum and a degenerate odd zero, and **fails exactly** for a
> wrong-side tangent maximum `M ~ -(psi-psi_0)^2`. So the wrong-side tangency is excluded by
> the exact finite sign test "`M` is not `<= 0` on a punctured neighbourhood of `psi_0`".

Nothing is weakened. The `beta = 0` limit is not a passage and is not claimed to be. The O3
claims about itineraries, matched limits and arithmetic approximations are outside this
lemma; this lemma supplies the gate and the pair-change bookkeeping of the transition.

## 2. Part A: the gate chain (r33), proved

Put `l = r_jk`, `p = min(r_ij,r_ik)`, `y = l/p`, `A = m_j m_k`, `B = m_i m`,
`M = m_i + m_j + m_k`. The band is `max(r_ij,r_ik) <= h p`, and `y <= 1+h` (triangle).

    g(y) = (A/y+B)^2 (A y^2 + B h^2),    K = 2 W M L^2.

The note asserts `K <= g(y)` on the band through four estimates, and all four are now proved
here.

**Energy split (proved, `the_energy_split_bounds_K_by_the_inertia`).** With `W = U - T > 0` and
`L^2 <= 2 T I` (J-inertia),

    K = 2 W M L^2 <= 2 W M (2 T I) = 4 M I T (U - T) <= M I U^2,

the last step being `4 T (U-T) <= U^2`, i.e. `(U - 2T)^2 >= 0`. The program proves the whole
chain from `W == U - T` and `L2 <= 2 * T * I`.

**Far-position identity (proved, `the_far_position_identity`, and its general form
`the_far_position_identity_general`).** Put body `i` at the origin; then
`Y = -(m_j x_j + m_k x_k)/m` with `m = m_j + m_k`. With the actual gaps `|x_j| = r_ij`,
`|x_k| = r_ik`, `|x_j - x_k| = l` and `D = x_j.x_k = (r_ij^2 + r_ik^2 - l^2)/2` (law of cosines),

    m^2 |Y|^2 = m_j^2 r_ij^2 + m_k^2 r_ik^2 + 2 m_j m_k D,

hence the exact identity `|Y|^2 + (m_j m_k/m^2) l^2 = (m_j r_ij^2 + m_k r_ik^2)/m`, which holds
at **every** state of the band, not only at the band endpoints. Setting `r_ij = p`, `r_ik = h p`
recovers the endpoint form `p^2 (m_j + h^2 m_k)/m`.

**Inertia band bound (proved, `the_inertia_is_at_most_the_band_value`, and its general form
`the_inertia_is_at_most_the_band_value_general`).** With the Jacobi inertia
`I = n l^2 + f |Y|^2`, `n = A/m`, `f = B/M`, one has `M I = A (M/m) l^2 + B |Y|^2`. Then

    M I - A l^2 = m_i [ (m_j m_k/m) l^2 + m |Y|^2 ] = m_i (m_j r_ij^2 + m_k r_ik^2)
                <= m_i h^2 p^2 (m_j + m_k) = B h^2 p^2,

using the general identity and the two band bounds `r_ij <= h p`, `r_ik <= h p`. So the bound
holds on the **whole** band, not only at its boundary `r_ij = p`, `r_ik = h p`. Hence
`M I <= A l^2 + B h^2 p^2 = p^2 (A y^2 + B h^2)`.

**Potential bound (proved, `the_potential_is_at_most_its_band_value`).** `p = min(r_ij,r_ik)`
gives `r_ij, r_ik >= p`, and `l = y p`:

    U = A/l + m_i m_j/r_ij + m_i m_k/r_ik <= A/l + (m_i m_j + m_i m_k)/p = (A/y + B)/p.

**Squaring, product and transitivity (proved, `the_square_of_an_upper_bound`,
`the_product_of_the_inertia_and_potential_bounds`, `the_chain_gives_K_at_most_g`).**
From `U <= (A/y+B)/p` with `U > 0`: `U^2 <= ((A/y+B)/p)^2`. Multiplying this by
`M I <= p^2 (A y^2 + B h^2)` (both sides nonnegative) gives

    M I U^2 <= p^2 (A y^2 + B h^2) . (A/y+B)^2 / p^2 = (A/y+B)^2 (A y^2 + B h^2) = g(y),

and then `K <= M I U^2` gives `K <= g(y)`. The multiplication itself is now a theorem, not a
hand step.

This is the whole note-107 chain. The program proves each line (`the_note_107_gate_chain`).

**The band maximum (proved, `the_gate_function_is_decreasing_before_its_minimum`,
`the_gate_function_is_increasing_after_its_minimum`, `the_band_values_of_the_gate_function_are_all_below_K`).**
`y g' - 2 g = 2 A B (A + B y)(y^3 - h^2)` (checked), so `g'` has the sign of `y^3 - h^2`: `g`
falls to its minimum at `y = h^(2/3)` and rises after. Since `0 < t < 1 <= h`, `t^3 < h^2 <=
(1+h)^3`, so the minimum lies in `(t, 1+h]` (`the_critical_point_lies_inside_the_band`). Two
monotonicity theorems are proved on the two pieces; the case split then gives: for every `y` in
`[t, 1+h]`, `g(y) < K` whenever `g(t) < K` and `g(1+h) < K`. (The two monotonicity theorems are
exact-rational and rest only on `t <= y`, `y^3 <= h^2` / `y^3 >= h^2`, `h >= 1`.)

**Conclusion (r33, join J-contra).** The chain says `K <= g(y)` for the actual state; the band
theorem says `g(y) < K` for any `y` in `[t, 1+h]`. They are incompatible, so the actual ratio
does not lie in `[t, 1+h]`; with `y <= 1+h` always, `y < t`, that is `r_jk < t p`
(`the_note_107_gate_band_assembly`). The one unshown step is the contrapositive J-contra; the
product step is the proved theorem `the_product_of_the_inertia_and_potential_bounds`, and the
only physical join is J-inertia.

**No gated switch (2).** A swap of the nearest pair between `ij` and `ik` needs a tie
`r_ij = r_ik = p` with `r_jk >= p` (J-tie). The gate gives `r_jk < t p < p` for `t < 1`,
contradicting `r_jk >= p` (`a_gated_tie_is_impossible`,
`a_gate_forbids_the_switch_through_the_gated_body`). So on a gated level the two pairs through
the gated body never swap. This matches Theorem A of `s2-switch-certificate-carry` and the
table of `s2-switch-gate-all-levels`: 12 gated levels, 26 level-body pairs; on the 7 levels
gated for all three bodies no swap of any kind happens, and on the 5 levels gated for one body
only the swaps through the gated body are excluded.

## 3. Part B: one Jacobi factor, no additive loss (r34)

Write `r_ij = |q|`, `r_ik = |q'|`, `r_jk = |Y - (m_i/kappa) q|`. The exit state is written in
the new pair by the fixed rational map of `s2-jacobi-change-map`:

    q' = Y + (m_j/kappa) q,    Y' = (m_i M / (kappa kappa')) q - (m_k/kappa') Y.

**One factor, exactly.** With `n = m_i m_j/kappa`, `f = kappa m_k/M` and the primed weights,
`n q^2 + f Y^2 = n' q'^2 + f' Y'^2` (`the_change_map_carries_the_weighted_form`), equivalently
`A^T W' A = W` (`the_weights_satisfy_the_matrix_identity`). So the map is an **isometry** of
the weighted forms: a weighted-width enclosure keeps its width exactly. In the Euclidean norm
the factor is the spectral norm `sigma_1` of `A`, and `sigma_1 <= sqrt 3 < 2` for every choice
of masses (`the_frobenius_square_is_at_most_two` gives `a^2+b^2+c^2 <= 2`, so `F^2 <= 3`, hence
`sigma_1^2 <= 3`; `the_euclidean_factor_is_below_two`).

**No compounding.** The factor is applied once, when the exit box is described in the new
chart. The next passage starts from the stored set `N` (a fixed set of the rule), not from the
image box, so the factor is not applied again. Were it carried, `k` applications would multiply
by `sigma_1^k`, strictly more than `sigma_1` for `k >= 2`
(`one_application_is_one_factor_and_two_would_compound`).

**No additive loss.** The floor at the next launch is the floor of `N` (HN1's constants), a
function of the state alone, not of the previous re-entry floor. The additive alternative
`floor_{k+1} = floor_k - c` (`c > 0`) is unusable: after `m = ceil(floor_0/c)` changes the
floor is `<= 0` (`an_additive_per_change_loss_uses_up_any_margin`; the same computation as
`s2-switch-certificate-carry` section 4). So the state-function form is the one in use and
nothing accumulates.

## 4. The floor is label-free, but only statewise (the HN2 correction)

The previous version argued the floor is label-free **because** a certificate exists over the
phase-saturated re-entry set `Q` (HN2). That premise is not established: `b4-o-oscillatory-b6`
shows `HN2` fails exactly when `Q` meets the collision set, holds in the wide regime, and does
not decide which side the rule's own `Q` lies on. The sibling leaf
`b4-o-oscillatory-b6-hn2-compact-certificate` (read) proves:

* (its Theorem A) a certified piece whose a-priori tube contains a collision has no strict
  floor `> d`, for any `d`;
* (its Corollary A') therefore **no finite T1-to-T6 certificate exists over any `Q` that meets
  the collision set**, and (its Theorem C) neither does any finite partition of such a `Q`;
* (its Theorem W2) whenever the passage stays wide in both gaps (`m_Q > d` plus a
  passage-level inner floor and the exit) `HN2` **holds**;
* (its Theorem E') the correct object is the certificate on a box about the **actual** re-entry
  point `y_k`, which exists iff `y_k` is not a colliding state — i.e. iff the orbit's compact
  passages are safe.

So the honest statement is: the T2 floor bounds all three gaps on the box of the actual
re-entry point, hence is **label-free** and needs no nearest-pair identity — including at the
next launch — but its **existence** is exactly the orbit's safety (O1), not a uniform-over-phase
statement. The label enters only where the section and the Jacobi variables are defined, at the
exit, which section 3 handles with one factor. Parts (1)-(3) therefore hold on all 195 levels,
with the floor taken statewise; the gate adds the extra exclusion of part (2) on the 12 gated
levels. Nothing here is carried from a saturated certificate.

## 5. Part C: L4 and the exhibited rational start (r34)

`r2-g4-ledger-L4` splits the request into (I) the pair **at re-entry** and (II) the pair **at
the next launch**, and leaves (II) as the sorry `next_launch_pair_is_the_s2_conclusion`. For
the gap floor, (II) is not needed, and (I) does not block the floor on the exhibited start.

**Routing is sound (J-route).** At launch the pair `L` is certified strictly nearest
(`mu_L > 0`), so `r_L < r_o`
(`the_launch_pair_certified_strictly_nearest_has_no_tie_involving_it`); no relation `r_L = r_o`
holds, and every tie is between two other pairs. If some other pair `o` has `U_o < L_L` then
`r_o < r_L`
(`route_marks_the_launch_pair_not_nearest_when_an_upper_bound_is_below_its_lower`). If the two
smallest gaps are exactly equal, no enclosure decides (`a_tie_is_never_certified`). So `route`
outputs M1, M2 (with candidates) or "undecided", and all are sound.

**The exhibited start (checked).** Masses 1, 1, 1; `a=(-8,0)`, `b=(8,0)`, `c=(0,15)`. At
launch `r_ab^2 = 256 < 289 = r_ca^2 = r_cb^2`, so `{a,b}` is strictly nearest with squared
margin 33, and `E = 4/25 + 1/7500 - 1/16 - 2/17 < 0`
(`the_rational_start_launches_the_pair_ab_strictly_nearest`,
`the_rational_start_has_negative_energy`). The configuration is isosceles, so `r_ca = r_cb`
exactly; the equal far gaps are the two smallest exactly when `3 r_ab^2 >= 4 R^2`
(`the_isosceles_tie_is_below_the_third_gap_iff_three_r2_ge_four_R2`). On the leg `r_ab >= 19`
with `R = S = 15` (r2-g4-L4), so `3 r_ab^2 > 4 R^2`
(`at_the_re_entry_the_two_smallest_gaps_are_equal_and_below_the_third`). Hence at the inward
re-entry the two smallest gaps are equal and `decide` is "undecided" for every enclosure.

**Consequence.** The tie is between `{c,a}` and `{c,b}`; it does not involve the launch pair
`{a,b}` (J-route), so `route` returns M2 with both candidates. The label-free statewise floor
of section 4 covers exactly this state. Therefore (4): the pair identity at the next launch is
not needed for the transition certificate, and the exhibited rational start is covered. This
dissolves r34 for the floor objective; the pair identity itself remains the S2 conclusion (II),
which this lemma does not claim.

## 6. Part D: the wrong-side tangency (r36)

At a return the passage edge is a zero `psi_0` of the matching function `M` (the difference of
binding values, note 143). The note-143 section-7 test replaces `d_psi M != 0` by: `M` takes
**positive values arbitrarily near** `psi_0`. Classify the zero:

| Zero of `M` at `psi_0` | Local form | Section-7 test |
| --- | --- | --- |
| regular | `c psi`, `c > 0` | **holds** |
| tangent minimum | `psi^2` | **holds** |
| degenerate odd | `psi^3` | **holds** |
| wrong-side tangent maximum | `-psi^2` | **FAILS** |

Each row is witnessed on a rational mesh of phases
(`a_regular_zero_passes_the_section_seven_sign_test`, ... ,
`a_wrong_side_tangent_maximum_fails_the_section_seven_sign_test`), and the combination
`the_wrong_side_tangency_is_the_only_local_zero_that_fails` shows that `-psi^2` is the only
one of the four with no positive value on a punctured neighbourhood. The sign facts are also
proved for **every** phase, not only the mesh: `-psi^2 <= 0` for all `psi` and `-psi^2 < 0` off
`psi_0` (`a_wrong_side_tangent_maximum_has_no_positive_value_at_all`,
`a_wrong_side_tangent_maximum_is_strictly_negative_off_the_reference_phase`), `psi^2 > 0` for
`psi != 0` (`a_tangent_minimum_is_positive_off_the_reference_phase`), `c psi > 0` for `c > 0`,
`psi > 0` (`a_regular_zero_is_positive_on_the_incoming_side`) and `psi^3 > 0` for `psi > 0`
(`a_degenerate_odd_zero_is_positive_on_one_side`). So the section-7 test is exactly the finite
condition "`M` is not `<= 0` on a punctured neighbourhood of `psi_0`", and it **excludes** the
wrong-side tangency. (The one step the mesh and the sign theorems share, from "positive at some
`psi != 0`" to "positive arbitrarily near `psi_0`", is the elementary scaling of `psi`.)

**The occurrence (r36-occ), and why it is not independent.** Whether the real symmetric passage
is such a maximum is the single named `sorry`
(`the_real_symmetric_passage_is_not_a_wrong_side_maximum`). It is **not** a self-contained
residual:

* Without `E*` (the existence of a symmetric matched orbit, r23,
  `b4-o-oscillatory-cycle-symmetric-edge` and `o5-symmetric-self-return-edge`) there is no
  symmetric passage at all, so r36 has no content.
* With `E*`, the occurrence is exactly the `F*` sign question (r24): symmetry forces `M(psi_0)
  = 0` but not the sign of `d_psi M` (the parity identity of `b4-o-oscillatory-cycle-symmetric-edge`
  section 4), so whether the zero is a minimum or a maximum is a finite computation on the found
  orbit, not a consequence of symmetry.

So r36 is subordinate to r23/r24 and cannot be closed here; the program proves the logic and
records the occurrence as the one `sorry`. When it occurs, a wrong-side maximum is rejected: no
real return is forced by that edge, so it is not a transition of the itinerary and cannot cause
a change of pair at a return.

## 7. What is open

1. `the_real_symmetric_passage_is_not_a_wrong_side_maximum` (**r36-occ**). Gated by `E*` (r23)
   and equal to the `F*` sign question (r24); not independent.
2. **J-inertia** (`L^2 <= 2 T I`, Cauchy-Schwarz). A read join, not a `sorry`; the only unshown
   input of the gate.
3. **J-contra** and the other read joins above.

The interface with H is stated only: no polar-band mechanism is assumed. The closure HN3
(`F(N) in N`, the next trip) is not used by the one-transition claims of this lemma and is left
to the M1 fleet.

## 8. Checks

`uv run chemlean three_bodies/leaves/b4-o-oscillatory-b8-gate-pairchange.chem.py` reports

    not finished (44 theorems; resting 2 on sorry, 34 on assumptions)

`--sorries` lists exactly one: `the_real_symmetric_passage_is_not_a_wrong_side_maximum`
(the assembly rests on it, making two theorems resting on sorry). `uv run ruff check` and
`ruff format --check` pass. A float was used nowhere; all numbers are Fractions. The 34
theorems "resting on assumptions" are those with `given` hypotheses (positivity of the masses,
the branch conditions, J-inertia), as in `s2-jacobi-change-map`.

## 9. Verdict

**proved-conditional, `strict_closed = false`.** Proved with exact algebra:

* **r33 (gate).** The note-107 chain `K <= g(y)` on the band, closed from the geometry: the
  energy split, the far-position identity, the inertia band bound, the potential bound, the
  squaring, the product step and the transitivity, the identity and the inertia bound on the
  whole band; and the band-maximum step by two monotonicity theorems. The gate `r_jk < t p`
  follows, modulo the single physical join J-inertia and the contrapositive J-contra.
* **r33 (no gated switch).** The tie obstruction on the 12 gated levels.
* **r34 (pair change).** The one-factor / no-compounding / no-additive-loss bookkeeping, and
  the correction that the label-free floor is statewise: HN2 fails when `Q` meets the collision
  set and holds in the wide regime (b6), so the statewise certificate replaces it.
* **r34 (L4).** The routing soundness and the exhibited rational start: launch pair, negative
  energy, tied re-entry; the next-launch pair identity is not needed for the floor.
* **r36 (logic).** The phase-zero classification and the exclusion of the wrong-side tangency
  by the exact finite sign test, witnessed on the mesh and proved for every phase.

Left open: the r36 occurrence, as the single `sorry`, gated by `E*` (r23). Strict closure is
not claimed: one named `sorry` and the read joins above. The parent node O still needs O1/O2
(the itinerary and the divergent peaks) and the rational start `x0`, which this lemma does not
supply.
