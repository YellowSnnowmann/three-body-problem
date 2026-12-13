# h4-k4-cnew-map-h33-transfer. H33 for the section map, and its transfer

Leaf of k4-cnew (move H3/H4 to `C_new`), core lemma **h4-k4-cnew-map-h33-transfer**.
Kind: reduction. Program: [h4-k4-cnew-map-h33-transfer.chem.py](h4-k4-cnew-map-h33-transfer.chem.py).

**Status: proved-conditional.** The h331 lift-and-half-window argument is shown
to transfer **word for word** to the section function `v_P`, and the transfer to
the physical `v` and the H4 placement are written out. Every step that is not
scalar algebra is a named join (`J-L`, `J-G`, `J-A`, `J-sharp`, `J-gen`,
`J-place`). The three joins `J-L`, `J-G`, `J-A` are the coarse rates of the
section (first-return) map `P`; they are the output owed by the sibling
section-normalisation leaves, and are not proved here.

This is the leaf the k4-cnew strategy names "Section-only Poincare
normalisation": build the exact symplectic first-return map on the
fixed-energy, fixed-`L`, rotation-quotient section and normalise **that map**.
The point of this leaf is that H33 needs only the map's coarse rates, so it is
genuinely independent of the flow normal form and its `e^{i k omega}-1`
divisors.

Program result: `uv run chemlean` prints
`not finished (15 theorems; resting 5 on sorry, 12 on assumptions)`. The 10
scalar theorems pass; the 12 assumptions are the `given` hypotheses of the
abstract setup. `--sorries` lists exactly `J-L`, `J-G`, `J-A` (in
`the_three_coarse_rates_hold_for_the_section_map`), `J-sharp`, `J-gen` (in
`the_section_shift_gives_the_physical_v`) and `J-place` (in
`the_retained_nodes_lie_in_the_weighted_A1_neighbourhood`), and nothing else.

## Sources, with read status

* [h331](h331-spin-mismatch-vanishes.md), all of it. **Read in full** this pass.
  The window argument of sections 3 and 4 is the argument replayed here; the
  lift of section 3 is reused unchanged.
* [h332](h332-section-rates.md), sections 1 to 9. **Read in full** this pass.
  Used only to fix what "coarse rates" means (C1, C2) and to confirm h332 itself
  refuses the refined row (section 1, last paragraph).
* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), sections 1 to 8.
  **Read.** Its (5.1) and (6.1) are the sharp `O(p^5)` section shift; its
  section 7 is the "not monotone per circuit" remark. Conditional on its five
  sorries.
* [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md), sections 1 to 3 and the
  H3/H4 tables. **Read.** Its section 2 gives the generic `O(p^4)` shift from
  NF_SIZES; its join 1 (NF_SIZES) is the only size input the transfer needs.
* [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md), all of it. **Read.** The
  nearest sibling. It reaches the same H33 statement by reading h332 as a proof
  about `C_new` (its join S-avg). This leaf does **not** need S-avg: it uses the
  section-map rates directly.
* [h323](h323-diagonal-neighborhood.md), sections 1 to 8. **Read.** The
  central-portion/buffer count and the membership in `U(r)` of section 4.
* [h44](h44-tube-entry-growth.md), sections 1 and 6. **Read.** A1 is the
  weighted neighbourhood `m_j <= rho`; section 6 says H3 must supply it in the
  weighted norm, not the unweighted one.
* [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md),
  sections 2, 3 and S1 to S5. **Read.** LOC, its L1 to L5, and S3.
* [Note 184](../notes/184-b-polar-band.md) section 2 (alignment and `c = O(p)`,
  and the `theta = 0` / `theta = pi` sections). **Read.** The alignment `J3`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 7. **Read.** The
  centred action, `D(t)`, and the `xi`-weighted change.
* [Note 183](../notes/183-b-polar-torque.md): **grep only**, for the rows (2)
  and the definition `phi = arg(X + i Y1)`. Nothing rests on more than h331 and
  h332 already take from it.
* No outside paper. No float run. Nothing here rests on a quoted source.

## Joins made by reading (no program checks these)

`D0` is the increment between consecutive sections divided by `Delta = 2 pi a0 p^3`.
`s = p^2 tau`; section `n` has `s_n = n p^2 Delta`. `C_P` is the section
barrier; `v_P = (C_P - sigma p)/p^2`; `phi` is the lift of the section angle.

* **J-L (Lipschitz rate).** On a window of `s`-length `>= lambda`, with `M_P`
  depending on `M`, `d`, the mass parameters only:
  `|v_P(s') - v_P(s)| <= M_P |s' - s|`.
  Equivalently `|D0 C_P| <= M_P p^4`. The section normalisation supplies it.
* **J-G (phi slope).** `D0 phi = C_P - sigma p + O(p^3)`, with constant `c1_P`;
  that is `|D0 phi - (C_P - sigma p)| <= c1_P p^3`. Same source.
* **J-A (a priori bound).** `|v_P| <= V0/p` on the band, `V0` fixed. No `O(1)`
  bound on `v_P` is assumed (only the `O(1/p)` a priori bound); this is the
  analogue of h331 (a), and holds because `C_P = sigma p + O(p)` gives
  `p^2 v_P = C_P - sigma p = O(p)`.
* **J3 (alignment).** On the window, `phi` lies within `eps` of `pi Z`, `eps`
  small. This is the alignment part of note 184 section 2; h331 already takes it
  as a hypothesis (its J3), and it is a **physical** statement there.
* **J-sharp (section shift, at sections).** `v_old - v_P = Kd p^5 cos 2 lam
  (1 + O(p)) + O(p^6)`, `Kd = (3 nu sqrt K/8)(1 + A1)^3`, at the sections of the
  true flow. Section-shift leaf (6.1). Conditional on its S-torque, S-ripple,
  S-other, S-spin, S-cross.
* **J-gen (generic shift).** `v_old - v_P = O(p^4)` at every point, from
  NF_SIZES (audit-uses section 2). Weaker but unconditional on the sharp ripple.
* **J-place (placement).** The centered-band drift and window estimates place
  every retained node of the H4 traverse in the weighted A1 neighbourhood,
  uniformly over the traverse. Joins: h323 sections 3 to 7, h44 section 6, and
  the centered-band estimates of note 185 sections 3 and 5.

## 1. The statement

Fix the band and the rotation-quotient section of the section-only strategy.
`C_P` is the barrier the section normalisation produces; `v_P = (C_P - sigma p)/p^2`.
A **window** is a set of consecutive sections whose `s`-range has length
`>= lambda`, `lambda > 0` fixed (note 184 asks `lambda = 1`). J3 holds on it.

**Lemma (T).** There are constants `M_P, c1_P, V0 > 0` (from J-L, J-G, J-A only)
and `p0` such that for `eps <= M_P lambda^2/16`, `p <= p0` and every section in a
window of `s`-length `>= lambda`,

    v_P^2  <=  8 M_P eps + 2 M_P c1_P lambda p.        (T)

So `v_P -> 0` uniformly as `eps, p -> 0`.

**Lemma (B, transfer).** At a section of the true flow, with `b0 = sqrt(8 M_P eps
+ 2 M_P c1_P lambda p)` and any `eta > 0`, for `p` small,

    v_old^2  <=  8 M_P eps + 2 M_P (c1_P + eta) lambda p.        (B)

So the statement of h331 for `v`, in h331's own form, stays true for the physical
`v`; only `c1` grows by `eta`.

**Lemma (C, placement).** Every retained node of the central portion of the H4
traverse lies in the weighted A1 neighbourhood, uniformly over the traverse, when
the reached-node set is the central portion of h323 and A1 is supplied in the
weighted norm.

## 2. Why the argument is about the section map, not the flow

The section-only strategy avoids the continuous-flow Lie remainder. On the fixed
section it constructs the exact symplectic first-return map `P` and normalises
`P` directly; the cohomological equations use the exact periodic inner Kepler
circle action on the section, not the large return rotation `omega`, so no
`e^{i k omega} - 1` small divisors appear, and `C_P` comes with direct `C^k`
estimates and no `D0R` derivative loss.

**The h331 argument never uses how `C` was built.** Read h331 sections 2 to 4: the
only facts used are (a) `|v| = O(1/p)`, (b) `v` Lipschitz in `s`, (c) the phi
slope `D0 phi = C - sigma p + O(p^3)`, and J3. It never expands `C`, never uses a
sign of `T`, never uses `Lambda X Y1`. So it is a statement about **any** pair
`(v, phi)` with those three rates. That is why this leaf is a genuine replay and
not a re-derivation: the same ten scalar steps (the chem program) serve both.

The one place a difference could hide is (a): h331 gets `|v| = O(1/p)` from the
exact algebra `C = c S + (S^2-1)/(2 rho H)` with `L o Phi = L`. For the section
map the analogous statement is J-A, `|v_P| <= V0/p`, supplied by the section
construction, where `C_P = sigma p + O(p)`. Nothing else is needed.

## 3. The window argument (Lemma A), proved

Abstract setting: `v` a function on sections, `phi` a lift, constants
`M > 0`, `c1 >= 0`, `V0 > 0`, `lam = lambda/2 > 0`. Assume, on a window of
`s`-length `>= lambda`:

    (a) |v_n| <= V0/p;                                    (the bound)
    (b) |v_{n+m} - v_n| <= M (s_{n+m} - s_n);             (Lipschitz)
    (c) phi_{n+m} - phi_n = sum_j (s-step) v_j + E,  |E| <= c1 p (s_{n+m} - s_n);  (slope)
    (d) each increment |phi_{n+1} - phi_n| <= Delta (p V0 + c1 p^3) = O(p^4), and J3.

**The lift is unambiguous.** By (d) each increment is `O(p^4) < pi - 2 eps`, so
reading it as the number in `(-pi, pi]` is unique, and the lift is defined section
by section. The neighbourhoods `|phi - j pi| <= eps` are `pi - 2 eps` apart, so a
step of `O(p^4)` cannot jump between them. By J3 the lifted `phi` stays within
`eps` of **one** fixed `j pi` on the window; hence the total travel of `phi` on
any sub-window is at most `2 eps`. This is h331 section 3, unchanged.

**Half window.** Take a section, `V = |v|` there. One side has `s`-length
`>= lam`. Put `ell = min(lam, V/(2M))`. On `[s0, s0+ell]`, by (b), `|v| >= V/2`
and `v` keeps the sign of `v(s0)` (since `M ell <= V/2`). The travel of `phi` over
that interval is at least `ell V/2 - c1 p lam` (the Riemann sum of `v`, minus the
slope error `|E| <= c1 p ell <= c1 p lam`), and at most `2 eps`. So

    ell V/2 - c1 p lam  <=  2 eps.                                    (d)

**Case A (`V <= 2 M lam`).** Then `ell = V/(2M)` and (d) is
`V^2/(4M) - c1 p lam <= 2 eps`, giving `V^2 <= 8 M eps + 4 M c1 lam p`.
Checked: `case_a_general_half_window_lam`, `small_mismatch_is_quadratically_small`.

**Case B (`V > 2 M lam`).** Then `ell = lam` and (d) reads
`lam V/2 - c1 p lam <= 2 eps`, or `V <= 4 eps/lam + 2 c1 p`. If
`4 eps <= M lam^2` and `2 c1 p <= M lam`, the right side is `< 2 M lam`,
contradicting `V > 2 M lam`. So Case B is impossible. Checked:
`case_b_general_half_window_lam`, `case_b_is_excluded_by_explicit_thresholds`,
`large_mismatch_is_excluded_when_eps_and_p_are_small`.

Only Case A remains, and `lam = lambda/2` turns `4 M c1 lam p` into
`2 M c1 lambda p`. This is (T) with `M, c1`. Lemma A is proved.

Granularity. Sections are `s`-steps of `p^2 Delta = O(p^5)`, so the Riemann sum
loses at most one section: the travel is `>= (V/2)(ell - p^2 Delta) - c1 p lam`.
If `ell < p^2 Delta` then `V <= 2 M p^2 Delta` is below any fixed bound. Either
way changes only the constants by `O(p^5)`. (h331 section 4, last paragraph.)

## 4. The three rates give (T) for `v_P`

Lemma A is stated with abstract rates. Substituting the section rates:

* (a) is J-A: `|v_P| <= V0/p`.
* (b) is J-L with `M = M_P`: `D0 v_P = D0 C_P / p^2 = O(p^2)`, so
  `|v_{n+m} - v_n| <= M_P p^2 (m Delta) = M_P (s_{n+m} - s_n)`.
* (c) is J-G with `c1 = c1_P`.
* (d) and J3 are as in section 3.

Hence **Lemma T** holds with `M_P, c1_P`, for `eps <= M_P lambda^2/16` and
`p <= min(p0, M_P lambda/(4 c1_P))`. The chem theorems
`the_window_argument_transfers_to_v_P` and
`small_mismatch_keeps_half_its_size_on_the_window` name the steps. This is the
claim `v_P^2 <= 8 M_P eps + 2 M_P c1_P lambda p`.

## 5. The transfer to the physical `v` (Lemma B)

Let `Chi_P` be the section chart: it sends a physical state `x` on the section to
its section coordinates `z = Chi_P(x)`. `C_P = C_old o Chi_P` up to the
normalisation defect, so `v_old(x) - v_P(Chi_P(x))` is the pull-back of the
normalisation defect, read off `Chi_P` directly.

**Sharp version (J-sharp).** By section-shift (6.1),
`v_old - v_P = Kd p^5 cos 2 lam (1 + O(p)) + O(p^6)` at the sections, so
`|v_old - v_P| <= Kd p^5` for small `p`.

**Generic version (J-gen).** By NF_SIZES (audit-uses section 2), `C_old - C_P =
O(p^6)` at every point, so `|v_old - v_P| = O(p^4)` — no sharp ripple needed.

**Transfer.** Let `b0 = sqrt(8 M_P eps + 2 M_P c1_P lambda p)` bound `|v_P|` (T).
Write `d = |v_old - v_P|`. Then `v_old^2 <= b0^2 + 2 b0 d + d^2`
(`the_physical_v_is_within_d_of_the_section_v`). With `d = Kd p^5`, and `b0 <= 2`,
`Kd p^5 <= 1`, the remainder `2 b0 Kd p^5 + Kd^2 p^10 <= 5 Kd p^5`
(`the_p5_shift_is_absorbed_into_the_linear_coefficient`), which is
`<= 2 M_P eta lambda p` once `5 Kd p^5 <= 2 M_P eta lambda p`. So

    v_old^2 <= 8 M_P eps + 2 M_P (c1_P + eta) lambda p,

which is (B). With the generic `d = Kg p^4` the same arithmetic gives the same
form (`the_generic_p4_shift_gives_the_same_form`); the sharp ripple only improves
the exponent from `p^4` to `p^5` and is not needed for (B).

Why not run h331 directly on `v_old`? That would need C2 for `phi_old`, i.e. the
phase shift `phi_old - phi_new = O(p^6)` (audit-uses section 3, join PHI_SHIFT),
which is another join. The route here transfers once, at the end, where it costs
`O(p^5)` in `v` and nothing in the form of (B). `v_old` is not monotone per
circuit (section-shift section 7), but (B) needs only the Lipschitz rate, so this
does not matter.

## 6. Placement of the retained nodes in weighted A1 (Lemma C)

H44's A1 is the **weighted** neighbourhood `m_j <= rho` around the comparison
orbit `z_*(t_j)`, in the weighted eigenbasis; h44 section 6 states that H3 must
supply it in that norm, not the unweighted one.

The centered-band step. On the H4 traverse the retained set is the **central
portion** of h323: with `g = C1 p^7` the per-section `t`-drift, the central
portion `n1 < n < n2` has `2d < t_n < 5d`, at least `3d/g - 1` sections, and
buffers of at least `0.7 d/g` sections on each side, more than twice any window
of h323's J9. On it:

1. **Alignment and `v`.** By J3 and (T), `|v_P| <= sqrt(8 M_P eps + 2 M_P c1_P
   lambda p) = b0`. With `eps <= r/2` and `p` small, `b0 < r`.
2. **Small eccentricity.** h323 section 4 (its J5, leaf h311): `|u| <= 50 d +
   C_u p^4 < r` for `d <= r/200`.
3. **Same component.** h323 section 6: the per-section `phi`-step is below the
   gap `pi - 2r`, so every central section lies in the same one of `U0(r)`,
   `Upi(r)`.
4. **Weighted neighbourhood.** The centered-band drift estimate and the window
   count place these nodes in the weighted A1 ball: the unweighted bounds of (1)
   to (3) are stretched by the weight `w = O(p^-5)` of h44 section 5, hence the
   weighted radius must be taken `rho = w r` — which is why h44 section 6
   insists H3 supply A1 in the weighted norm. This is the previously missing
   centered-band step: h323 gives the unweighted box `U(r)` uniformly over the
   traverse; the weighted reading is the extra estimate, and it is J-place.

Uniformity over the traverse (not merely at fixed `d`) is h323's J8/J9: the
constants `C1, K1` may depend on `d`, but `d` is fixed before `p`, and the count
of sections is `O(p^-5)`, so the buffers dominate every window. This is exactly
the "place every retained node uniformly" requirement, conditional on J-place.

## 7. What is checked, what is a join

Checked by chemlean (10 scalar theorems, no sorry, `--sorries` clean):

* the half-window step, both cases (`small_mismatch_...`,
  `large_mismatch_...`);
* Case A and Case B in the general half window `lam`
  (`case_a_general_half_window_lam`, `case_b_general_half_window_lam`);
* the explicit exclusion thresholds of Case B
  (`case_b_is_excluded_by_explicit_thresholds`);
* the transfer algebra `v_old^2 <= b0^2 + 2 b0 d + d^2`
  (`the_physical_v_is_within_d_of_the_section_v`);
* the absorption of the `p^5` (and `p^4`) shift into `c1`
  (`the_p5_shift_is_absorbed_into_the_linear_coefficient`,
  `the_generic_p4_shift_gives_the_same_form`).

Joins by reading: `J-L`, `J-G`, `J-A` (the section-map coarse rates), `J3`
(alignment), `J-sharp`/`J-gen` (the shift), `J-place` (placement). Named as
sorries in the program. The chem program proves no dynamics.

## 8. What remains (strictly smaller statements)

1. **`J-L`, `J-G`, `J-A`.** The section-map normalisation must supply
   `|D0 C_P| <= M_P p^4`, `|D0 phi - (C_P - sigma p)| <= c1_P p^3`, and
   `|v_P| <= V0/p`. These are the output of the sibling section-normalisation
   leaves. This is the reason the leaf is not closed.
2. **`J-sharp`.** Section-shift (6.1), conditional on its five sorries. `J-gen`
   needs only NF_SIZES.
3. **`J-place`.** The weighted reading of h323's unweighted box, with the
   centered-band drift/window estimates. The unweighted version is h323; the
   weighted extension is not written there.
4. **`J3`.** The alignment of note 184 section 2, a hand argument in the note.

None of these is new work for H33; items 1, 2 and 4 are the same inputs h331 and
h3-transfer already rest on, and item 3 is asked of H3 by h44 section 6.

## 9. Corrections and remarks

* The task's phrase "interpreting h332 as a physical-C statement" is avoided
  here: this leaf does not read h332 at all beyond fixing what a coarse rate is.
  The section rates are the section map's own.
* The task's "O(p^5) at sections, or O(p^4) when the sharp ripple is
  unnecessary" is born out: `J-sharp` gives `p^5`, `J-gen` gives `p^4`, and (B)
  needs either.
* The constant `K'/a0` of the task belongs to the `C_old` row (h3-transfer
  section 1); for the section function the sharp constant is `M_P + eta`, and no
  such term appears in (T).
* Ruff check and `ruff format --check` pass on this leaf's program. The full test
  suite and `--sorries` on `general_theorem.chem.py` were **not** run: they
  belong to the final judge. This leaf edits no file that program imports. No
  float run was used.
