# b4-m2-transfers-exit-margin-defined-and-lipschitz

Leaf `b4-m2-transfers-exit-margin-defined-and-lipschitz` (group m2-transfers, residual
`m2-transfers-r24`, "exit Lipschitz"). Program:
[b4-m2-transfers-exit-margin-defined-and-lipschitz.totum.py](b4-m2-transfers-exit-margin-defined-and-lipschitz.totum.py).

**Status: proved-conditional.** This leaf does the two things the lemma asks for that its predecessor
`s2-exit-margin-lipschitz.md` could not: it **defines the admission function `A(x)` by one explicit
formula**, and it **replaces the undefined symbol H-A by a fixed, state-independent section set
`Sigma_A` whose Lipschitz constant is 1**. The exact algebra of the definition, of the per-slot
gradient bounds, of the minimum-of-Lipschitz-functions step and of the one-launch implication is
checked by the program (25 theorems). Three steps are named `sorry`s and done by hand: the gradient
formulas together with the mean value inequality (J-MV), the 1-Lipschitz property of the distance to
an arbitrary fixed set (J-DIST), and the reduction of H-box/H-vel/H-label to finitely many exact
inequalities on a rational box (J-BOX). None of the three rests on a source read for this leaf. So
this is **not strict closure**.

Relationship to the older leaves. `s2-exit-margin-lipschitz.md` (I read it in full) proved the
Lipschitz bound and the box implication but left `A(x)` undefined and carried it as the hypothesis
H-A; it also treated the Lipschitz constant of the section slot as `1 + (Hausdorff constant of A's
required set)`, an unexplained parameter. This leaf supersedes both points: `A` is now a formula, and
the required set is a fixed set, so the section constant is exactly 1. `b4-s2-tail-b4-finite-analytic-
exit-foundations.md` (read in full) also writes an `A(x)` (its section 1) and the same Lipschitz
assembly (its section 2); this leaf is the m2-transfers-node statement of that content, with the
Jacobi transfer interface stated for M2 and the assembly steps machine-checked. Where the two files
overlap they agree; this file adds the explicit machine check of the section-slot constant for the
interval encoding and of the minimum step.

## Sources and read status

| Source | Read status |
| --- | --- |
| `three_bodies/leaves/s2-exit-margin-lipschitz.md` | **read in full** (the lemma being closed) |
| `three_bodies/leaves/s2-exit-margin-lipschitz.totum.py` | read in full |
| `three_bodies/leaves/b4-s2-tail-b4-finite-analytic-exit-foundations.md` | **read in full** (parallel A definition) |
| `three_bodies/leaves/m2-turn-margin-formula.md` | read in full |
| `three_bodies/leaves/s2-jacobi-change-map.md`, `.totum.py` | read (rows of the map, the metric identity) |
| `three_bodies/leaves/s2-transversal-exit-section.md` | read in full |
| `three_bodies/leaves/b4-a-admission-m2-gate-transfer-total.md` | read in full |
| `three_bodies/leaves/m0-pair-floor-from-spin.md` | read (the floor identity) |
| `three_bodies/the_end_state.totum.py` | read (docstring, the leaf theorems, the reduction) |
| `three_bodies/leaves/CORE-c5-s2tail.md` | read (sections 1, 2, 4) |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` | read |
| `notes/93-b-state-errors.md`, `notes/107-b-handover-gate.md`, `notes/108-b-tail-work.md` | **not read here.** Nothing rests on them; note 107 is used only at the level of its gate rows, which `b4-a-admission-m2-gate-transfer-total.md` re-derives. |

No paper was read for this leaf. GMPS, Zhao, Fejoz, Herman, Moeckel: not used, not quoted.
No float run is used as evidence. No source read here is load-bearing at a point I did not restate.

## Joins made by reading, not checked by a program

- **J-A.** That the formula for `A` below (its slots) is the conjunction of certificate rows the
  admission node A, the turn-margin leaf and the box lemma of the predecessor all use. The wording
  "the margin is the minimum of its slots" is common to those files; I did not machine-check that the
  rows coincide. This is the same join the parallel leaf calls J-A.
- **J-V.** The vector cases: the Lagrange identity in space and the cross-product bilinear bound. The
  program checks the two-component (planar) forms only.
- **J-DEF.** That `A` as defined is continuous in `z` for a fixed label, which the mean value step
  needs. It is a minimum of `C^1` functions on the fixed-label region; the label is part of the state,
  so no continuity in the label is claimed or needed (the label is fixed on `K` by H-label).

## 1. The gap, and its two parts

The predecessor recorded that `A(x)` is not defined anywhere in the repo, and that its H-A hypothesis
took "the set of section values required by A" as an unexplained parameter with an unexplained
Lipschitz constant `1 + (Hausdorff constant)`. The lemma needs both made explicit:

1. an explicit definition of `A` and of its required section set;
2. the Lipschitz shell around `A`: the per-slot gradient bounds, the minimum step, and the exact
   one-launch implication.

Section 3 defines `A` and `Sigma_A`; sections 4 to 7 are the shell; section 8 states the M2 transfer
interface.

## 2. Setting and notation

Units `G = 1`. Masses `m_i, m_j, m_k > 0`, `kappa = m_i + m_j`, `P = m_i m_j + m_i m_k + m_j m_k`,
`m_min` the least mass, dimension `D_s = 2` or 3. A state is `z = (q, Y, u, V)` in Jacobi variables of
the labelling `(i, j; k)` (centre of mass removed), `u = q-dot`, `V = Y-dot`, Euclidean norm
`|z|^2 = |q|^2 + |Y|^2 + |u|^2 + |V|^2`. The three pair relative vectors are linear in `z`
(`s2-jacobi-change-map.md`):

    pair   r = alpha q + beta Y     v = alpha u + beta V     (alpha, beta)
    ij     q                        u                        (1, 0)
    ik     Y + a q                  V + a u                  (a, 1),   a  = m_j/kappa
    jk     Y - a2 q                 V - a2 u                 (-a2, 1), a2 = m_i/kappa

Row norm `c_ab = sqrt(alpha^2 + beta^2)`: `c_ij = 1`, `c_ik = sqrt(1+a^2)`, `c_jk = sqrt(1+a2^2)`.
Since `a, a2 < 1` (program `the_jacobi_entries_lie_in_the_unit_interval`), every row norm obeys
`c_ab <= sqrt 2` (program `every_row_of_the_change_has_norm_squared_at_most_two`). Pair data
`n_ab = m_a m_b/(m_a+m_b)`, `k_ab = m_a m_b`, `kappa_ab = m_a + m_b >= m_min`.

## 3. The definition of A and of Sigma_A

Fix the admitted data once: the masses, the hit distance `d`, the section constants `S_1 < S_hi`, and
the thresholds `theta_E, theta_ab, theta_R`. Fix a labelling `(i,j;k)`. For `z` in that fixed-label
region write

    j_E(z)      = E_ij(z) - E - theta_E            E_ij = (1/2) n_ij |u|^2 - k_ij/|q|,   E the orbit energy (a constant)
    j_f^{ab}(z) = |r_ab x v_ab|^2 / (2 kappa_ab) - theta_ab     one slot per pair ab in {ij, ik, jk}
    j_R(z)      = dist( |Y_k(z)| , Sigma_A ) - theta_R
    A(z)        = min( j_E(z), min_ab j_f^{ab}(z), j_R(z) ).

The **required section set** is the fixed admission band

    Sigma_A = [ S_1 , S_hi ]      (a fixed interval of reals, part of the admitted data).

Two facts about the definition, both checked by the program:

- `A(z) > 0` exactly when every slot is `> 0` (`a_positive_margin_is_every_slot_positive`), and one
  non-positive slot makes `A(z) <= 0` (`a_nonpositive_slot_makes_the_margin_nonpositive`). So the
  single number `A` is the whole admission conjunction: **admission of a launch state `y` is the test
  `A(y) > 0`**, and the exit margin at an exit state is `A` of that state. The same function serves
  both uses.
- `Sigma_A` is **state-independent**: it is fixed by the admitted data before any enclosure is taken
  and does not move with `z`. This is the whole content that H-A lacked. Because the set is fixed,
  `dist(., Sigma_A)` is 1-Lipschitz (section 5), and the section constant is exactly 1, not
  `1 + (Hausdorff constant)`.

The turn-margin leaf's state margin `u = E_P - E` is the energy slot at `theta_E = 0`. So `A` is the
exact state function that leaf identified, read off at the switch surface rather than estimated
(join **J-A**).

## 4. H-box, H-vel, H-label on the convex fixed-label enclosure K

Let `K` be a convex subset of state space, centre point `c` in `K`, radius `w`: `K` is contained in
the closed Euclidean ball `B(c, w)`. The three hypotheses are asked of `K` (not of the level set
`Sigma`, which need not be convex):

- **H-box.** Every gap `d <= |r_ab(z)| <= Delta := S_hi + c_0` for `z` in `K`, all three pairs.
- **H-vel.** `|v_ab(z)| <= V_ab` for `z` in `K`, all three pairs. Sufficient condition: `H(z) <= 0`
  on `K` (`H` the total energy); then `V_ab^2 <= 2P/(n_ab d)` (section 5) and with `1/n_ab <=
  2/m_min`, `V_ab^2 <= 4P/(m_min d)`. Both steps are checked
  (`the_velocity_ceiling_from_the_energy_sign`, `the_speed_ceiling_squares_to_the_data_bound`).
- **H-label.** The far label, hence the Jacobi triple and `R = |Y_k|`, is the same at every point of
  `K`. Equivalently (program `the_label_chamber_keeps_the_chosen_label`) the label margin
  `g_j := min_i (R_j - lambda R_i)` obeys `g_j >= eps > 0` on `K` for the hysteresis threshold
  `lambda >= 1`; then `R_j > R_i` throughout `K`, so the label cannot switch inside `K`.

Why convex fixed-label, and why this is honest. `Sigma` (a level or a section) is not convex, so a
chord between two admitted states can leave it; a box is convex, so the mean value chord stays inside.
And a label switch makes `R` jump (`s2-transversal-exit-section.md`), destroying Lipschitz continuity;
H-label removes exactly the switches from `K`. The hypotheses are asked of `K`, and section 9's J-BOX
is the finite check that turns them into exact inequalities on the rational box describing `K`.

## 5. Per-slot gradient estimates

Write the gradient in `z = (q, Y, u, V)`.

**(5.1) Energy slot.** `j_E = (1/2) n |v|^2 - k/|r|` with `r, v` linear in `z`. Its gradient blocks
are `n v alpha` and `n v beta` (velocity blocks, norm `n|v| c`), and `k r/|r|^3 alpha`,
`k r/|r|^3 beta` (position blocks, norm `k c/|r|^2`). The blocks are orthogonal, so

    |grad j_E|^2 = c^2 ( n^2 |v|^2 + k^2 / |r|^4 ) <= c^2 ( n^2 V^2 + k^2 / d^4 ) =: L_E^2,   L_E = c * sqrt(n^2 V^2 + k^2/d^4).

The inequality is checked (`the_energy_slot_gradient_bound`); the gradient formula and the block
orthogonality are J-MV (hand).

**(5.2) Spin-floor slot.** Put `w_ab = r x v`; then `j_f = |w_ab|^2/(2 kappa) - theta`. Lagrange's
identity `|r x v|^2 + (r.v)^2 = |r|^2 |v|^2` (`lagrange_identity_in_the_plane` in the plane, read for
space, J-V) gives `|w_ab| <= |r||v| <= Delta V`. The bilinear map `B(r,v) = r x v` obeys
`|B(r,v)| <= |r||v|`, so `d|w|^2 = 2 w . (B(dr,v) + B(r,dv))`, `|d|w|^2| <= 2|w|(|dr||v| + |r||dv|)`.
With `dz = (dq,dY,du,dV)`, `s_1 = |(dq,dY)|`, `s_2 = |(du,dV)|`, `s_1^2 + s_2^2 = |dz|^2`, and
`|dr| <= c s_1`, `|dv| <= c s_2` (row norm). The two-term Cauchy-Schwarz
(`the_spin_slot_two_term_cauchy_schwarz`) gives `|v| s_1 + |r| s_2 <= sqrt(|r|^2+|v|^2)|dz|`. Hence

    |grad j_f| <= 2 c |w| sqrt(|r|^2+|v|^2) / (2 kappa) <= c Delta V sqrt(Delta^2+V^2)/kappa =: L_f.

The last inequality squared is checked (`the_spin_slot_gradient_bound`); the gradient and the
conditional-expectation-free bound are J-MV and J-V.

**(5.3) Section slot.** `R = |Y_k(z)|` is 1-Lipschitz in `z` (`| |Y| - |Y'| | <= |Y-Y'| <= |z-z'|`),
and `dist(., Sigma_A)` is 1-Lipschitz in `R` for the fixed set `Sigma_A`. For the interval
`Sigma_A = [S_1, S_hi]`, the identity `dist(R, Sigma_A) = max(0, S_1 - R, R - S_hi)` is checked and
the constant 1 is machine-checked (`the_section_slot_is_one_lipschitz`); the composition
(`the_section_slot_composes_to_one`) gives

    |grad j_R| <= 1 =: L_R.

No gap bound is needed for `j_R`. The general fixed-set case is J-DIST (section 9).

## 6. The Lipschitz assembly

**(6.1) Mean value.** For `z, z'` in `K`, the segment lies in `K` (convex). Each slot is `C^1` on `K`
(gaps `>= d`), so the mean value inequality on the segment gives

    |j_a(z) - j_a(z')| <= sup_K |grad j_a| * |z - z'| <= L_a |z - z'|.

This is part of J-MV (hand, textbook).

**(6.2) Minimum of Lipschitz functions.** If `|j_a(z) - j_a(z')| <= Lip_j |z-z'|` for each slot and
`Lip_j` bounds every `L_a`, then `A = min_a j_a` obeys `|A(z) - A(z')| <= Lip_j |z-z'|`. The program
checks the algebraic step in the two- and three-slot forms
(`a_minimum_of_two_lipschitz_slots_is_lipschitz`, `a_minimum_of_three_lipschitz_slots_is_lipschitz`),
and `a_slot_bound_uses_the_maximum_constant` handles the passage from `L_a` to `Lip_j`. The five slots
of the definition assemble as two nestings of the three-slot theorem (group the three spin floors,
then the three groups `j_E, j_f-group, j_R`).

**(6.3) The constant.** With `c_ab <= sqrt 2`, `1/kappa_ab <= 1/m_min`, `V^2 <= 4P/(m_min d)`,

    Lip_j = max( L_E, max_ab L_f, 1 ) <= max( sqrt2 * sqrt(n^2 V^2 + k^2/d^4),  sqrt2 * Delta V sqrt(Delta^2+V^2)/m_min,  1 ).

This is an algebraic function of `1/d`, `Delta = S_1 + c_0`, `1/m_min` and the masses (polynomial
after `sqrt x <= (1+x)/2`). No dynamical input is used: only masses, `d`, `Delta` and the energy sign.

## 7. The exact one-launch implication

Let `c` be the exact centre of `K`, `w = sqrt(sum h_i^2)` for a box of half-widths `h_i`, and let
`mu_low <= A(c)` be a proved lower bound at the centre. The program
(`the_one_launch_implication`) checks: if `mu_low > Lip_j w`, then for every `z` in `K`

    A(z) >= A(c) - Lip_j |z - c| >= mu_low - Lip_j w > 0.

So `A(z) > 0` on all of `K`, with the exact loss `Lip_j w` and no hidden constant. Per slot,
`j_a(c) > L_a w` gives `j_a(z) > 0` on `K`. This turns a margin value at one exact rational point
into a certified margin on the whole enclosure. **The loss is `Lip_j w` and this is one launch.** No
uniform per-switch constant is inferred and nothing is iterated here; the iteration of the loss over
trips is the separate switch-history obligation (the predecessor's section 7; `CONTINUE.md` core c1).

## 8. The M2 transfer interface (stated, not proved here)

A change of the nearest pair `(i,j;k) -> (i,k;j)` acts by `z' = (A (x) I) z` with
`A = [[a,1],[b,-c]]` on `(q,Y)` and the same `A` on `(u,V)` (`s2-jacobi-change-map.md`). On `K`
inside one label chamber, H-label holds and section 7 applies with the constant of that label. Across
a switch, `R` jumps, so the enclosure must be re-taken in the new Jacobi variables: the map `A` sends
a radius `w` to at most `sigma_1 w`, `sigma_1 = sqrt((F^2 + sqrt(F^4-4))/2)`, `F^2 = 1+a^2+b^2+c^2`,
and `a,b,c < 1` gives `sigma_1 <= 2` (the same row-norm facts checked above). Hence the loss at the new
variables is at most `2w` times the new pair's constant, and the mass-weighted norm
`n|q|^2 + f|Y|^2` is carried exactly. **What is left to M2** is not any of the above finite algebra but
the orbit-level statement that a common margin survives the switches; that is the parent M2
obligation, open, and is the separate switch-history work. This leaf supplies the finite
Lipschitz/enclosure object the transfer strategy consumes; it does not settle the transfer.

## 9. What is not shown (named sorries and joins)

Three program `sorry`s (all textbook, none resting on a source read here):

- **J-MV** (`the_gradient_formulas_and_the_mean_value_inequality`). The chain rule for `grad E_pair`
  and `grad |r x v|^2`, the block orthogonality, `|grad R| = 1`, and the mean value inequality along
  the chord in the convex `K`. The algebraic content of the bounds is checked above; the passage from
  the formulas to the bounds is by hand.
- **J-DIST** (`the_distance_to_a_fixed_set_is_one_lipschitz`). `dist(., Sigma_A)` is 1-Lipschitz for
  any fixed nonempty set (triangle inequality for an infimum). The interval case is machine-checked;
  the general case is the hand line.
- **J-BOX** (`the_label_and_box_checks_are_finite`). H-box (gap bounds), H-vel and H-label reduce to
  finitely many exact inequalities on the rational box describing `K` (min/max of `|linear|` on a box;
  `H <= 0` on `K`; `min_K (R_j - lambda R_i) >= eps > 0`). Finiteness is clear; the interval-arithmetic
  passage is written out by hand.

Joins by reading: **J-A** (the slot list is the certificate rows), **J-V** (vector cases),
**J-DEF** (fixed-label continuity of `A`).

Not claimed: sharpness of the constants for every `K` (the `E` bound is attained in the limit);
the all-time tail `NB(d, S1)`; any iteration of the loss over trips.

## 10. Program result

`uv run totum three_bodies/leaves/b4-m2-transfers-exit-margin-defined-and-lipschitz.totum.py`
prints `not finished (25 theorems; resting 3 on sorry, 20 on assumptions)` and exits 0. All 25
theorems are true; the 20 "on assumptions" are the `with given(...)` mass/positivity/positivity
side conditions, which are the stated side conditions, not gaps. `uv run totum --sorries` lists
exactly the three sorries named in section 9: `the_distance_to_a_fixed_set_is_one_lipschitz`,
`the_gradient_formulas_and_the_mean_value_inequality`, `the_label_and_box_checks_are_finite`.
`uv run ruff check` on the file passes. Full checks (`ruff` repo-wide, `pytest`, `--sorries` on
`general_theorem.totum.py`) belong to the final judge and were not run here.

## 11. Verdict

- **Defined (new).** The admission function `A` and its fixed section set `Sigma_A` (section 3),
  closing the H-A gap: `A` is one explicit formula and the section constant is exactly 1.
- **Proved (given the three textbook sorrys).** The per-slot gradient bounds, the
  minimum-of-Lipschitz-functions step, and the exact one-launch implication `A(z) >= mu_low - Lip_j w`
  on the convex fixed-label enclosure `K` (sections 5 to 7), with all algebraic steps machine-checked.
- **Not proved.** The three hand steps J-MV, J-DIST, J-BOX; and the M2 transfer and the all-time tail,
  which are outside this lemma.

`status = proved-conditional`, `strict_closed = false`. No node is closed.
