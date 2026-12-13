# r3-k4-cnew-h3-transfer

Round 3 leaf, serves k4-cnew. Kind: reduction.
Program: [r3-k4-cnew-h3-transfer.chem.py](r3-k4-cnew-h3-transfer.chem.py).
`uv run chemlean` on it: "not finished (13 theorems; resting 1 on sorry, 13 on assumptions)". The 12
scalar theorems pass. `--sorries` lists five items, S-avg, S-rem, S-shift, S-dir and J23, and nothing else.

This is the second pass on this leaf. The first pass could not read `r3-k4-cnew-definition` and
`r3-k4-cnew-section-shift` (they were not yet in the tree), so it left two joins open (its J-D, J-E)
and hedged on which function h332 is about. Both leaves are now read. The hedge is settled, the
constant of the section shift is named, and the phi join is shown to be not needed for H33.

## Verdict

**reduced.** H33 holds for `C_new`. Every step of h331 carries over word for word. The statement of
the task is true, but it puts the cost on the wrong side, and it is sharper than stated:

1. **h332 is a proof about `C_new`, not about the physical `C_old`.** This is now a fact, not a
   reading. h332's key formula (3.1) is false for `C_old` at the section (section 2, checked).
   So h332 C1, C2 hold for `C*` (the formula `C` in the coordinates of (1)) with h332's own `M1, M2`.
2. **For `C_new` the constants change only by an arbitrarily small `eta`:**
   `|D0 C_new| <= (M1 + eta) p^4`, `|D0 phi_new - (C_new - sigma p)| <= (M2 + eta) p^3`.
   The task's `M1 + K'/a0` is also true for `C_new` (it is weaker), but the term `K'/a0` belongs to
   `C_old`: `|D0 C_old| <= (M1 + nu K (1 + A1)^3/(2 pi gamma) + eta) p^4`. That extra term is the
   ledger's `J`. So `K' = Kd/pi`, `Kd = (3 nu sqrt K/8)(1 + A1)^3`.
3. **The phi shift (first pass J-E, audit leaf PHI_SHIFT) is not needed for H33.** h331 uses the
   alignment of `phi` only through "travel at most `2 eps`". Moving alignment from physical to new
   coordinates costs `eps -> eps + d(p)` with any `d(p) -> 0`. Note 184 gives `d = O_d(p^6)`.
4. **The physical `v_old` obeys h331's bound in exactly the same form**, with `c1` replaced by
   `c1 + eta`: `v_old^2 <= 8 M eps + 2 M (c1 + eta) lambda p`. The first pass had a factor 2 and
   a `p^10` term. That was true and is now sharpened.
5. The refutation of ROUND2 (`D0 C_old - D0 C_new = p^4 J`) does not damage H33. It changes the
   structure of `D0 C` at order `p^4`, not the size bound, and H33 uses only the size.

## Sources, with read status

- [h331](h331-spin-mismatch-vanishes.md), all of it. **Read in full** this pass.
- [h332](h332-section-rates.md), sections 1 to 9. **Read in full** this pass.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), all of it. **Read.** Taken from it: `C* `, the
  formula `C` in the coordinates of (1); `C_new = C* + R`, `|R| <= K0 p^12` (its sorry S-rem);
  `Phi` maps new coordinates to old; `L o Phi = L` exactly.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), all of it. **Read.** Taken from it:
  (5.1), the section difference with its constant, and its section 5 (the slope of `C_old` at the
  section has a `p^4` oscillation). Both rest on its five sorries.
- [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md), the h331, h332, H64 rows and PHI_SHIFT. **Read
  by grep** (those lines only). Its rows agree with this leaf; section 4 says where this leaf goes further.
- [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md), S3. **Read** that item only.
- [ROUND2.md](ROUND2.md), the G5 refutation and ranked list. **Read** those lines.
- [Note 184](../notes/184-b-polar-band.md) section 2 (the alignment and `c = O(p)` paragraphs, and
  the sentence "The coordinate change in note 183 alters these directions by O_d(p^6) or less").
  **Read.** That sentence is the only source for S-dir. It is a claim in the note, not a proof.
- [Note 183](../notes/183-b-polar-torque.md): **grep only**, for the definition `phi = arg(X + i Y1)`
  and the rows (2). Nothing else rests on it beyond what h331 and h332 already take from it.
- No outside paper. No float run.

## Joins made by reading (no program checks these)

Each is a named `sorry` in the program. `D0` is the increment between consecutive sections divided by
`Delta = 2 pi a0 p^3`. `A1 < 1` is the bound `|A| <= A1` of the graph region (J-domain of the definition leaf).

- **S-avg.** h332's joins J1 to J5 are statements in the coordinates of the normal form (1) of note 183.
  Hence h332 C1, C2 hold for `C*` and `phi_new`, on the sections `theta_new = 0`, with h332's `M1, M2`
  and in the setting S(M) read in new coordinates. Section 2 gives the reason; it is a reading of h332, so
  it is a join. It replaces the first pass's J-A and J-B.
- **S-rem.** `C_new = C* + R` with `|R| <= K0 p^12` on the band. The definition leaf, its sorry S-rem.
- **S-shift.** At the sections of the true flow,
  `C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8)`, `W = 1 + X`.
  The section-shift leaf (5.1), with its sorries S-torque, S-ripple, S-other, S-spin, S-cross. This names
  the first pass's `Kd`: for `p <= p0`, `|C_old - C_new| <= (Kd + eta) p^7` with `Kd = (3 nu sqrt K/8)(1 + A1)^3`.
  Needed only for statements about `C_old`, `v_old`.
- **S-dir.** The change of coordinates moves `c`, `|b|`, `I` and the angle `phi` by `O_d(p^6)` at the
  sections. Note 184 section 2, one sentence. What this leaf uses is much weaker: `c` moves by `O(p^2)`
  (so the setting S(M) and h331 J2 pass to new coordinates with `M + eta`), and `phi` moves by `o(1)`.
- **J23.** h331 J2 (`c = O(p)`) and J3 (alignment of `phi` within `eps` of `pi Z` on the window), as note 184
  argues them. Note 184 runs the alignment "on the physical chi clock", so J3 is a physical statement.

## 1. The statement

`C*`: the formula `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` in the coordinates of (1). `C_new = C* + R`.
`phi_new = arg(X + i Y1)` read in the same coordinates, `phi_old` the physical one.
`v_new = (C_new - sigma p)/p^2`, `v_old = (C_old - sigma p)/p^2`.
Sections: `theta_new = 0` for new quantities, `theta_old = 0` for physical ones. Each physical section has
a partner new section on the same circuit (section-shift leaf section 5: the crossing shift is `O(p^12)` in `C`).

**Lemma T.** Assume the five joins. Fix `M`, `d`, and let `M1, M2, p0(d)` be h332's constants. For every
`eta > 0` there is `p1(d, eta) <= p0(d)` such that for `p <= p1` in the setting S(M):

* **(C1new)** `|D0 C_new| <= (M1 + eta) p^4`.
* **(C2new)** `|D0 phi_new - (C_new - sigma p)| <= (M2 + eta) p^3`.
* **(C1old)** `|D0 C_old| <= (M1 + nu K (1 + A1)^3/(2 pi gamma) + eta) p^4`, at physical sections.
* **(H33new)** Put `M' = M1 + eta`, `c1' = M2 + 2 eta`. Let `lambda > 0`. If
  `eps + Kf p^6 <= M' lambda^2/16` (`Kf` of S-dir), `p <= M' lambda/(4 c1')` and J3 holds (physical `phi`, within `eps`) on every
  section of a window of `s`-length `>= lambda`, then at every section of that window
  `v_new^2 <= 8 M' eps + 2 M' c1' lambda p`.
* **(H33old)** At every physical section of such a window, for `p` small (depending on `eta`, `lambda`),
  `v_old^2 <= 8 M' eps + 2 M' (c1' + eta) lambda p`.

So h331's claim holds for both functions, in its own form, with constants changed by `eta` only.

**Corrections to the task as posed.**

1. "`|D0 C_new| <= M1 p^4` with `M1 + K'/a0`": true, but not sharp. The sharp constant for `C_new` is
   `M1 + eta`. The cost `K'/a0`, `K' = Kd/pi`, is paid by `C_old`. Read as a statement about `C_old`, it is
   (C1old). If `K'` bounds `D0 delta` itself (the task's words), the constant is `M1 + K'` with no `a0`.
2. "Same `M2`": true up to an arbitrarily small `eta` (from `R`), not literally.
3. "The physical `v_old` satisfies the same bound up to the shift": true, and in the same form (H33old).
4. "Its proof must be run with `C_new`, since J1 is the input": right, and now for a checked reason
   (section 2): J1 is false for `C_old` in the pointwise form h332 uses to prove it.

## 2. h332 is about C_new: the averaged slope is false for C_old

h332 section 3 derives, from J2 (`dH/dt = d_theta <Psi>/rho`, the **mean** potential) and J5,

    dC/dtheta = Lambda(theta) W x y,   up to a relative error O(p^4).                 (3.1 of h332)

At the section `y = 0` this gives `|dC/dtheta| <= K p^7` for some `K`. The section-shift leaf, section 5,
computes for the physical `C_old` (from the instantaneous torque, its join S-torque) an oscillating part at
`y = 0`:

    2 a0 p^3 W c sin 2 lam = (3 nu/4) W p^4 sin 2 lam      (c = sigma p, a0 sigma = 3 nu/8).

When `sin 2 lam` is near 1 this exceeds `K p^7` as soon as `K p^3 < 3 nu W/4`. (Checked:
`the_averaged_slope_is_false_for_C_old_at_the_section`, both the identity and the inequality.) So (3.1)
cannot be a statement about `C_old` along the true flow. It is the averaged system, the coordinates of (1),
where the oscillating part `Psi_osc` has been removed by the generators and the function is `C*`.
The rest of h332 agrees: J1 is the remainder of "the normal form (1)", and the in-plane rates of J3 are
circle means. So the first pass's "Reading 2" (h332 proves C1, C2 for the physical `C`) would make h332's
J2 false. Only Reading 1 is left: **h332 C1, C2 are statements about `C*`, `phi_new`, `theta_new` sections.**

This rests on two joins: S-avg (that every join of h332 is read in new coordinates) and S-torque of the
section-shift leaf (that the instantaneous torque gives the `p^4` term). If S-torque failed, Reading 2 would
not be excluded, but then the first pass's Lemma covers it anyway (its constants are larger and still additive).

The setting S(M) of h332 must hold in new coordinates: `|c_new| <= M p`, `|b_new| <= M p^2`,
`|I_new - 1| <= M p^2`. By S-dir these differ from the physical ones by `O_d(p^6)`, so S(M) physical gives
S(M + eta) new for small `p`. h332's constants depend on `M` continuously (section 3 bootstrap, `B` from `M`),
so this costs nothing beyond `eta`, absorbed by taking `M1, M2` for `M + 1` from the start.

## 3. Proof of (C1new), (C2new), (C1old)

**(C1new).** By section 2, `|D0 C*| <= M1 p^4`. At two sections `|R| <= K0 p^12`, so
`|D0 C_new - D0 C*| <= 2 K0 p^12/(2 pi a0 p^3) = (K0/(pi a0)) p^9 <= eta p^4` once `K0 p^5 <= pi a0 eta`.
Add. (Checked: `the_remainder_R_is_invisible_in_both_rows`, `C1_with_an_additive_constant`.)

**(C2new).** `D0 phi_new - (C_new - sigma p) = [D0 phi_new - (C* - sigma p)] - R`. The bracket is at most
`M2 p^3` (section 2), and `|R| <= K0 p^12 <= eta p^3` once `K0 p^9 <= eta`. (Checked:
`C2_with_a_tiny_addition`.) No phi shift enters: `phi_new` is the angle h332 itself is about.

**(C1old).** By S-shift, at the two physical sections bounding a circuit,
`C_old - C_new = k W^3 p^7 cos 2 lam_i (1 + O(p)) + O(p^8)`, `k = 3 nu sqrt K/8`, where each `C_new` is taken
at the partner new section (crossing shift `O(p^12)`, inside the `O(p^8)`). Divide the difference by `Delta`
and use `a0 sqrt K = 3 gamma/4`:

    D0 C_old - D0 C_new = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0] p^4 + O(p^5).

This is the ledger's `J` (with the sign fixed by the section-shift leaf). Its size is at most
`(nu K/(2 pi gamma)) W^3 p^4 <= (nu K (1 + A1)^3/(2 pi gamma)) p^4`. (Checked:
`the_cost_of_going_to_C_old_is_the_ledger_J`.) Add to (C1new). The variation of `W` over a circuit
(`O(p^4)`, h332 section 3) is inside the `O(p^5)`.

Note `Kd/(pi a0) = (3 nu sqrt K/8)(1 + A1)^3 * 4 sqrt K/(3 pi gamma) = nu K (1 + A1)^3/(2 pi gamma)`: the
first pass's `M1 + Kd/(pi a0)` is exactly the (C1old) constant.

(C2) for `C_old` and `phi_old` would also need PHI_SHIFT (`phi_old - phi_new = O(p^6)` at sections; a shift of
`p^6` gives `p^3` in `D0`, which changes `M2` by a constant, not by `eta`). H33 does not need it (section 4).

## 4. Proof of (H33new): steps (a), (b), (c) use only sizes

h331 section 2, with `C = C_new`, `phi = phi_new`, `v = v_new`.

**(a) `|v_new| = O(1/p)`.** h331 uses the exact algebra `C = c S + (S^2 - 1)/(2 rho H)` (h332 (I2)). It holds in
new coordinates for `C*`, `c_new`, `S_new`, because `|L|` is the same (`L o Phi = L`). With `c_new = O(p)` (S-dir,
J23) it gives `C* = O(p)`, and `C_new = C* + O(p^12)`. No row of `D0` is used.

**(b) Lipschitz.** `v_{n+1} - v_n = Delta D0 C_new/p^2`, so by (C1new) `|v_{n+1} - v_n| <= M' p^2 Delta`, and
`p^2 Delta` is the `s`-step. Summed: `|v_{n+m} - v_n| <= M' (s_{n+m} - s_n)`, so `D0 v_new` is Lipschitz in `s`
with constant `M' = M1 + eta` (checked: `D0_v_is_lipschitz_in_s`). This uses the **size** of `D0 C_new` only.
No sign, no `T`, no `Lambda X Y1`.

**(c) The phi slope.** `phi_{n+m} - phi_n = sum Delta (p^2 v_j + r_j)` with `|r_j| <= (M2 + eta) p^3` by (C2new).
So `|E| <= (M2 + eta) p (s_{n+m} - s_n)` (checked: `the_phi_error_is_c1_p_per_unit_s`).

**The refined row is never used.** The refined row is `D0 C = p^4 [Lambda X Y1 + O(p)]`, or `p^4 [T + O(p)]`.
h332 explicitly does not claim it (h332 section 1, last paragraph). h331 does not mention it. The ROUND2
refutation is exactly that this row differs between `C_old` and `C_new` by `p^4 J`. It touches no step above.

**The lift (h331 section 3).** One step is `|phi_{n+1} - phi_n| <= Delta (p^2 |v| + (M2 + eta) p^3) = O(p^4)` by (a).
Far less than `pi - 2 eps'`, so the lift is unambiguous, as in h331.

**Alignment in new coordinates.** J3 is physical: `|phi_old - j pi| <= eps` at each physical section. By S-dir,
`|phi_new - phi_old| <= Kf p^6` at partner sections. So `|phi_new - j pi| <= eps + Kf p^6 =: eps'` (checked:
`the_alignment_moves_into_new_coordinates`). By the lift, `phi_new` stays near one fixed `j pi`, and its travel on
any sub-window is at most `2 eps'`. **Only `Kf p^6 -> 0` is used.** If the shift were as large as `O(p)` the proof
would still go through, with `c1` increased by a constant.

**The argument (h331 section 4)** is unchanged with `M = M'`, `c1 = M2 + eta`, `eps'` for `eps`, `lam = lambda/2`.
Case A gives `v_new^2 <= 8 M' eps' + 2 M' (M2 + eta) lambda p` (checked: `final_bound_in_lambda`). Then
`8 M' Kf p^6 <= 2 M' eta lambda p` once `4 Kf p^5 <= eta lambda`, which moves the shift into `c1' = M2 + 2 eta`
(checked: `the_alignment_shift_is_absorbed_into_c1`). Case B (`V > 2 M' lam`) is excluded once
`eps' <= M' lam^2/4` and `c1' p <= M' lam/2` (checked: `case_B_is_excluded_by_explicit_thresholds`). In `lambda`:
`eps + Kf p^6 <= M' lambda^2/16` and `p <= M' lambda/(4 c1')`. h331 said
only "small enough". The granularity remark of h331 (one section lost, `O(p^5)` in `s`) is unchanged.

## 5. Proof of (H33old)

At a physical section, by S-shift, `|v_old - v_new| <= (Kd + eta) p^5`, with `v_new` at the partner section,
which lies in the same window. From (H33new), `v_new^2 <= B` with `B <= B0 := 8 M' eps0 + 2 M' c1' lambda p0`,
so `|v_new| <= b0 := sqrt(B0)`. Then

    v_old^2 <= B + 2 b0 (Kd + eta) p^5 + (Kd + eta)^2 p^10 <= B + 2 M' eta lambda p

once `p^4 (2 b0 (Kd + eta) + (Kd + eta)^2 p^5) <= 2 M' eta lambda` (checked:
`the_physical_v_obeys_the_same_form_of_bound`). That is (H33old). It is a bound for the physical `v` in h331's
own form, so **h331's statement for `v` stays true as written**, read for either `C`.

Why not run h331 directly on `v_old`? One could: (C1old) gives Lipschitz with a larger constant, and (C2)
for `C_old` would need PHI_SHIFT. Both are transfers of J1, which is a statement in new coordinates. The route
here does one transfer, at the end, where it costs `O(p^5)` in `v` and nothing in the form of the claim.
`v_old` is not monotone per circuit (section-shift leaf section 7). H33 needs only Lipschitz, so this does not matter.

## 6. What this does to H33's standing

- H33's claim is unchanged. Its proof is a proof in new coordinates. The text of h331 J1 should say:
  "the rates of note 183 (2), for `C = C*` (or `C_new`) and `phi` in the coordinates of (1); see h332 section 2 of
  r3-k4-cnew-h3-transfer". h332 section 3 should say "(3.1) is a statement about `C*`; for the physical `C` it is
  false at order `p^4` at the section". I may not edit them; this is the text.
- The refutation of ROUND2 touches the refined row only. H33 never used it. So the refutation does no damage.
- PHI_SHIFT of the audit leaf is not needed by H33. It is needed only if someone wants C2 for the physical
  pair `(C_old, phi_old)`.

## 7. The text H64 S3 should carry

The S3 hypothesis of [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) reads
"`D0 C = O(p^4)` and `D0 phi = C - sigma p + O(p^3)` ... Source: note 183 (2)". It should read:

> **S3 (L4 rates, for C_new).** With `C = C_new` and `phi` read in the coordinates of (1), at the sections
> `theta_new = 0`: `|D0 C_new| <= (M1 + eta) p^4` and `|D0 phi - (C_new - sigma p)| <= (M2 + eta) p^3` on
> `j in [2, 5]` for `d >= h*`, with `M1, M2` of h332 and any `eta > 0` for `p <= p1(d, eta)`.
> For the physical `C` only `|D0 C_old| <= (M1 + nu K (1 + A1)^3/(2 pi gamma) + eta) p^4` holds.
> Sources: h332 (read as a proof in coordinates (1)), r3-k4-cnew-h3-transfer.

With this S3 is about the same function as the barrier of k4-cnew. H64 itself was not edited.

## 8. What remains (strictly smaller statements)

1. **S-avg.** That every one of h332 J1 to J5 is a statement in the coordinates of (1). Section 2 shows that
   Reading 2 contradicts the section-shift leaf, so only the confirmation of J2 for the mean potential with
   relative `O(p^4)` error (h22 J3) remains, as it stood in h332.
2. **S-rem.** `|R| <= K0 p^12` in `C^0`. Definition leaf, sorry S-rem. Any `|R| = o(p^7)` would do here.
3. **S-shift.** Section-shift leaf (5.1), sorries S-torque, S-ripple, S-other, S-spin, S-cross. Only for
   (C1old) and (H33old). (H33old) needs only `|C_old - C_new| = o(p^3)` at sections; the named `p^7` is far more.
4. **S-dir.** `|c_new - c_old| = O(p^2)` and `|phi_new - phi_old| = o(1)` at sections. Note 184 claims `O_d(p^6)`
   without proof. The section-shift leaf section 4 shows the frame turns by `O(p^7)` at sections (S-spin), which
   gives the frame part of the phi shift; the move of `A` itself (outer momentum moved by `dG/dY`) is not computed.
5. **J23.** As in h331: hand arguments of note 184.

None of these is new work for H33. Items 2 to 4 are asked of other leaves, and they are asked here in a weaker form
than those leaves state.

## 9. What was checked and what was not

Checked by chemlean (12 theorems, no failure): the contradiction of section 2; the cost of `R` in both rows; the
additive transfer of C1; the ledger `J` and its bound in closed form; C2 with `eta`; the Lipschitz step; the phi
error per unit `s`; moving the alignment; absorbing its shift into `c1`; excluding Case B with explicit thresholds;
the bound in `lambda`; the physical `v` in the same form. The theorem `h3_transfer_to_C_new` collects them and
rests on the five sorries above. All dynamics is by hand and conditional. No float run was used.
`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file it imports. Ruff check and the
test suite were not run, as instructed; `ruff format` was applied to this leaf's program only.
