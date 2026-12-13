# r3-k3-twist-leaf-edit-list: which lines change once chart-split is accepted

Lemma `r3-k3-twist-leaf-edit-list` (serves k3-twist, kind reduction).
Checks: [r3-k3-twist-leaf-edit-list.chem.py](r3-k3-twist-leaf-edit-list.chem.py).

**Status: reduced.** The list is bookkeeping and is complete against the grep of section 6. Three of the
seven items, as the task states them, are **incomplete**. Section 1 gives the corrections. One new step
(section 3) is checked in chemlean: 7 theorems, 6 on assumptions, 1 on five named sorries.
Nothing about the twist itself is proved here.

## Joins made by reading (no program checks them)

* **J-premise.** Everything is conditional on [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md)
  (status: reduced, sorries N185-3, N185-4, S-osc, S-smooth). It is now in this tree and I read it in full.
  If it is refused, none of this applies.
* **J-chart.** Which leaf uses which chart is decided by my reading the lines quoted below.
* **J-centred.** The `O(p^4)` of the centred chart rests on N185-3 and N185-4 (I1, I2 of h63).
  This list does not remove them. "Resolved" below always means "resolved given those".
* **CS2-exact, U-size, B-kepler, F-drift, H41-rest.** The five named sorries of section 3. Each is read
  from note 185 or from the C8-centred leaf, or (H41-rest) not written out.

## Sources, and whether read

**Read in this pass**, at the lines quoted:
ROUND2.md lines 94, 105 to 106, 119, 129, 398 to 400, 412, 418 to 424, 435, 452;
r3-k3-twist-chart-split.md (all); r3-k3-twist-band-recentering.md (lines 1 to 60, 120 to 163);
r3-k3-twist-C8-centred-return-time.md (lines 1 to 190); r3-k3-twist-N185-3-smooth-slow-flow.md
(lines 190 to 212); r3-k6-herman-d-uniformity.md (lines 120 to 140, 210 to 240);
r2-g2-p0-ledger-h41-h43.md (lines 25 to 130, 176 to 181, 290 to 300);
r2-g2-corrected-interface-contract.md (lines 11, 96 to 101, 119 to 124, 192 to 198, 323, 397);
r2-g2-joint-regime-d-equals-p-to-s.md (lines 38 to 42, 63 to 67, 223 to 228);
r2-g2-scaled-secular-d-powers.md (lines 14, 192 to 196, 205, 239, 268 to 275);
r2-g6c-h64-width-exponent-choice.md (lines 40 to 50, 200 to 240);
h41-section-chart-uniform.md (lines 225 to 262, the proof of (B));
note 185 lines 1 to 120 (sections 1, 2 and the start of 3); note 183 lines 27 to 52 (notation, (1)).
**Not read:** the h43 leaves (known through the ledger and ROUND2 only); h63 beyond what the
C8-centred and chart-split leaves quote; note 184. Nothing in section 3 rests on them.
No paper is used. No float run is made.

## 0. The statement to insert (TWIST-CHART), corrected

> Twist of the F-omitted circuit map: `p^3 omega = (K/I^3)(rho/(2 D(t)))^(3/2) (1 + r)`.
> * **Centred chart** `t` (energy-anchored): `|| r ||_(C^8(j,z)) <= C p^4`, `C` free of `p` and `d`
>   (given N185-3, N185-4). If `Omega_0(t) = K (rho/(2t))^(3/2)` replaces the exact prefactor, the **value**
>   gains `O(p^2 (d + eta))`, where `|E + 1/2| <= eta p^2`; the `t`-**derivative** gains only `O(p^2 d)`,
>   since `I_inf^(3/2)` does not depend on `t`. (chart-split C1; C8-centred C3.)
> * **Physical chart** `t_B` (`D(t_B) = -rho B_phys/p^2`): relative error `O(p^4/d)`, attained with
>   coefficient `(3/2) nu p^4 W0^3/(1 - e^2)` at the periapsis section, **valid only for `d >= C0 p^4`**.
>   Below that, `t_B` is not a coordinate on a product band (chart-split C2; band-recentering (ii)).
> * The two do not conflict. They are about different `t`. The shift is `t_B - t = p^4 Theta/D'`, absolute.

## 1. What is wrong or missing in the task's seven items

**M1 (item 1, the `p^2 d`).** The task writes "plus `p^2 d` only if `Omega_0(t)` is used". With the
hypothesis `|E + 1/2| <= eta p^2` of note 185 this is `p^2 (d + eta)` for the value. Only the derivative
(the sign condition of h43) sees `p^2 d` alone. Exact algebra in chart-split, not new here.

**M2 (item 2, the ledger: the missing idea).** The task says: keep `p^4/d` in entry ii-b and TWIST-ERR,
label it `t_B`, drop "either 0 or `p^4/d`". That is not enough, and the dropped phrase is in fact right
once it is read as a chart dichotomy. The reason is entry **(i)**, which the task does not mention.

* Entry (i) is `2 C_B p^4 <= d`, from h41 (B). Its origin is the same as the `p^4/d` of the twist: the
  drift `rho |B - B0| <= C_B p^6` of the **physical** binding against a margin `d p^2`. The ledger
  itself says so ("They have the same origin", ledger line 97), and the joint-regime leaf (lines
  223 to 228) calls it CHART-centering. So (i) is a `t_B` fact too.
* The ledger's sentence "the disagreement between the two readings no longer matters to the ledger"
  (end of its section 2) and "The ledger does not care which" (line 298) are true **only** in the
  `t_B` chart, and only because (i) is `1/4` there anyway.
* In the centred chart both (i) and (ii-b) drop to grade 0 together. (ii-b) by the C8-centred leaf (its
  J6 check has no `d`). (i) by section 3 below. Then the shown entries no longer give `d^(1/4)`. The
  ledger's answer `p0(d) = c d^(1/4)` is the `t_B` answer, not a bound that the argument needs.
* This matters for the range. H6 asks for `exp(-a/p^3) <= d`. `t_B` only covers `d >= C0 p^4`
  (M3). So the ledger must be **re-based** on the centred chart, not only labelled. Labelling alone
  leaves the range `exp(-a/p^3) <= d < C0 p^4` with no ledger at all.

**M3 (item 3, the contract).** "Unchanged in the `t_B` chart" is right, but C0 is proved under
`4 C_B p^4 <= d` (contract lines 100, 124 and P1 at 397). The pointer to add must say both: REM_C8 holds with
`p^4` in the centred chart (C8-centred section 5: `a_R = 4`, `B_R = 19/2`), and C0 as written covers only
`d >= 4 C_B p^4`.

**Item 4** is right as stated. It matches chart-split C2: the ceiling `s < 4` is the range of `t_B`.
**Item 5** is right. **Item 6** is right, given N185-3, N185-4. **Item 7:** note 185 needs **no**
change. It already says it: "The centering is important. An O(p²) error in t could exceed the whole
interval" (line 36) and "At a general point the error in (2) can be much larger than d" (line 111). A
one-word gloss "(this is `t_B`)" after line 111 is optional.

**M4 (files the task's list misses).** Round 3 added leaves that still carry I2 as open:
r3-k6-herman-d-uniformity and r3-k3-twist-N185-3-smooth-slow-flow. They are items 8 and 9 below.
ROUND2 line 119 also needs a label (item 1).

## 2. The edit list

1. **ROUND2.md.**
   * 106: replace the sentence after the first by "The two figures are two charts: `O(p^4)` in the
     centred `t`, `O(p^4/d)` in `t_B` for `d >= C0 p^4` (TWIST-CHART, r3-k3-twist-chart-split)."
   * 119: after "is not the bottleneck", add "It is a `t_B` fact; in the centred chart (B) needs no
     power of `d` (r3-k3-twist-leaf-edit-list section 3)."
   * 129, 435, 452: "settle I2" becomes "I2 settled by chart (given N185-3, N185-4); each user states
     its chart, and h41/h43/ledger are re-based on `t`".
   * 400: "I2 disputed" becomes "I2 resolved as centred `O(p^4)` (given N185-3, N185-4)".
   * 412: "**I2 is unresolved** ... I do not settle this." becomes "I2 is resolved as centred `O(p^4)`;
     `O(p^4/d)` is the `t_B` reading." Keep the note 184 slip remark.
   * 421: "I2 (the twist error dispute)" becomes "I2 (now a chart choice; the open part is N185-3, N185-4)".
2. **r2-g2-p0-ledger-h41-h43.md.**
   * Table rows i (line 75) and ii-b (line 77): give two grades, "`1/4` in `t_B`; 0 in the centred
     chart (given section 3 of the edit-list leaf for i, C8-centred J6 for ii-b)". This keeps
     "either 0 or `p^4/d`", now as a chart label.
   * Lines 33, 97 to 107, 119 to 127: label every `p^4/d` "`t_B` chart". Line 33's "float evidence"
     becomes "attained in `t_B` (chart-split (b))".
   * The answer `e = 1/4`, `p0(d) = c d^(1/4)` (lines 7, 88 to 95, 282): mark it the `t_B` answer. Add the
     centred answer `e = max(0, e_kappa, e_cmp, b_fix/(N - a_fix))`, conditional on the same five
     sorries plus the section 3 sorries.
   * End of section 2 ("no longer matters") and line 298 ("does not care which"): true in `t_B` only.
     Replace by "In `t_B` both readings give 1/4 because (i) is 1/4; in the centred chart both give 0."
   * TWIST-ERR (lines 123, 297): keep `C (p + p^4/d)` as the `t_B` statement for `d >= 4 C_B p^4`.
     Add the centred form `C (p + p^4)`. Delete "Scaled-secular E2 decides between ...".
   * Lines 156, 178 to 180: label `t_B`. No other change.
3. **r2-g2-corrected-interface-contract.md.** Lines 11 and 98 to 101 (C0): add after 101 "This is the
   `t_B` chart and needs `4 C_B p^4 <= d`. In the centred chart REM_C8 holds with `a_R = 4`,
   `B_R = 19/2` (r3-k3-twist-C8-centred-return-time section 5)." Lines 119 to 124, 192 to 198, 323 and
   P1 at 397: label `t_B`.
4. **r2-g2-joint-regime-d-equals-p-to-s.md.** Lines 41 to 42 and 65 to 66: keep the withdrawal; add
   "an artefact of the chart `t_B`, not of the first pass's arithmetic, which is right in `t_B`. If `t_B`
   is used, the ceiling `s < 4` returns (chart-split C2)." Lines 223 to 228 already say this of (B) of
   h41. Add a pointer to section 3 here, which checks the bound-orbit step.
5. **r2-g2-scaled-secular-d-powers.md** line 195: after "holds only in an osculating chart" add "The
   h41/contract chart `t_B` is that chart (chart-split section 3: the same coefficient)." Line 14: no change.
6. **r2-g6c-h64-width-exponent-choice.md.** I2 (lines 44 to 47) is stated in the centred chart, with the
   exact prefactor. Mark it "resolved given N185-3, N185-4". Section 6 (lines 205 to 225) and item 1 of
   section 7 (line 231): the `d <= p^4` branch is the `t_B` branch. H64 uses `j = t/d` centred, so the
   branch is not taken. Keep the text as the record of why.
7. **notes/184, notes/185:** no change (section 1, item 7).
8. **r3-k6-herman-d-uniformity.md** lines 128 to 132, 217, 235: "I do not settle I2" becomes "In the
   centred chart (T) holds for `p <= p_T`, `d`-free (given N185-3, N185-4); the `d >= C p^4` floor is the
   `t_B` reading." Its claim that (T) is the only place I2 enters is unchanged.
9. **r3-k3-twist-N185-3-smooth-slow-flow.md** lines 201 to 205: "absorbed in the `p^4/d` term already in
   (C0)" is a `t_B` sentence. In the centred chart there is no `p^4/d` term to absorb it. Use instead
   that leaf's own caution (ii): with both ends near periapsis the endpoint cost is relative
   `d^(3/2) delta`, so the frame term is `O(p^4 d^(3/2))`, inside `O(p^4)`. Rewrite the sentence so.

Leaves already chart-labelled, **no change**: r3-k3-twist-chart-split, r3-k3-twist-band-recentering,
r3-k3-twist-C8-centred-return-time (lines 152, 186 already say `t_B`).

## 3. The new step: h41 (B) needs no power of d in the centred chart

This is what makes M2 more than a label. h41 (B) needs the outer orbit to stay bound over one arc.
In `t_B` it gets this from `-rho B >= d p^2 - C_B p^6 >= d p^2/2`, hence `2 C_B p^4 <= d`
(`the_t_b_floor_is_the_absolute_shift_against_the_margin`). In the centred chart:

1. With `F` omitted, `E = -1/(2I^2) + rho B + U` and `p^2 D = -1/(2I^2) - E`. So
   `-rho B = p^2 D + U` exactly (`the_binding_identity_in_the_centred_chart`).
2. CS2-exact: `t`, so `D`, is constant along the flow. So `D >= D(d) >= d/2` on the whole arc, with
   no drift term at all.
3. U-size: `|U| <= C_U p^6 xi^3 = C_U/R^3`, since `xi = 1/(p^2 R)`. B-kepler: `-B <= K/R`.
   Hence, with `x = 1/R`: `rho K x + C_U x^3 >= p^2 D`.
4. Put `x = y x*`, `x* = p^2 D/(2 rho K)` (`the_scaling_of_the_outer_bound_is_exact`). Then
   `y/2 + k y^3 >= 1` with `k = C_U (p^2 D)^2/(8 (rho K)^3)`. If `k <= 1/2` then `y >= 1`
   (`a_bound_orbit_needs_only_a_d_free_smallness`), that is `R <= 2 rho K/(p^2 D) <= 4 rho K/(p^2 d)`.
5. `k <= 1/2` reads `C_U p^4 D^2 <= 4 (rho K)^3`. On the band `D <= 7`, so `49 C_U p^4 <= 4 (rho K)^3`
   suffices (`the_condition_on_k_is_free_of_d_on_the_band`). This is a condition on `p` only.
6. With `F` restored: F-drift moves `t` by at most `G = C p^-5 exp(-b0/p^3)` per circuit. For
   `d >= exp(-a/p^3)` and `a < b0` this is `<= d/2` for small `p`
   (`the_centred_drift_condition_is_exponential_not_a_power`). The `F` term in step 1 is
   `O(exp(-b0/p^3) p^-6/R^3)` and joins `C_U` for small `p`. This is the width condition of h64, not a
   power of `d`.

Why the `t_B` floor appears and this one does not: `U` is of size `1/R^3`. It is `p^6` only near
periapsis, where `R ~ p^-2`. Where the bound matters (`R` near `2 rho K/(p^2 d)`), it is
`p^6 d^3`, relative `p^4 d^2` to the margin `p^2 d`. The `t_B` argument charges the periapsis size of the
drift against the apocentre margin. (The joint-regime leaf, lines 223 to 228, said the conclusion; this
is the check.)

What step 3 does **not** give: the rest of h41 (B), the inner drifts `O(p^3)` and the transverse return.
Those are mass-only conditions in h41 and use no `d`. That they carry over to the changed coordinates
is H41-REST, not written out. So ledger entry (i) in the centred chart is grade 0 **given** CS2-exact,
U-size, B-kepler, F-drift, H41-rest.

## 4. Sorries and what each stands for

* **CS2-exact.** With `F` omitted, `I` and `t` are exactly constant. C8-centred section 2, from CANON
  (read there from note 185 (1)).
* **U-size.** `|U| <= C_U/R^3`, `C_U` free of `p`, `d`. From note 185 (1): `U = -<Psi> + O(p^12 xi^3)`,
  bounds kept after extracting `xi^3`. Read, not rederived.
* **B-kepler.** `B >= -K/R` in the changed coordinates. Note 185 section 2 uses it for the physical `B`.
  That `B` is the same Kepler function of the changed coordinates is my reading.
* **F-drift.** One circuit moves `t` by at most `C p^-5 exp(-b0/p^3)`. Note 185 section 3. Quoted.
* **H41-rest.** As in section 3.

The `O(p^4)` itself (N185-3, N185-4) is not a sorry of this file. It is J-centred.

## 5. Corrected statement of the lemma

After chart-split is accepted, the leaves that use `t_B` (h41 (B), the contract C0, the ledger entries
(i) and (ii-b), TWIST-ERR) must be **labelled and re-based**, not only labelled. Labelled: their `p^4/d`
and `d^(1/4)` are `t_B` facts, valid for `d >= C0 p^4`. Re-based: in the centred chart the same entries
have grade 0, for (ii-b) by C8-centred J6 and for (i) by section 3, both conditional. Without the
re-basing the range `exp(-a/p^3) <= d < C0 p^4` of H6 has no p0 ledger. The line list is section 2.

## 6. Completeness check

`grep -n 'p^4/d\|p^4 + p^2 d' three_bodies/leaves/*.md three_bodies/notes/18[3-7]*.md` was run before
writing (I edit no other file, so not after). Every hit outside this file and chart-split is in items
1 to 9 or in the "no change" list: ROUND2 106, 129, 412, 435, 452; contract 11, 98, 100, 101, 192, 193,
195, 198; joint-regime 41, 65; ledger 33, 97, 104, 121 to 123, 156, 297, 298; scaled-secular 14, 195,
205, 239, 268, 269, 275 (the last five are centred and stay); h64 209, 214, 221, 231; C8-centred 72,
152, 186; N185-3 203, 204; band-recentering 23, 36, 85, 93, 136, 145; herman-d-uniformity 130, 217, 235.
A second grep for `d^(1/4)` gives ROUND2 119 and the ledger (7, 91, 282), both in the list. After the edits, the
first grep should return only lines that name a chart.

## 7. Checks run

`uv run chemlean three_bodies/leaves/r3-k3-twist-leaf-edit-list.chem.py`: "not finished (7 theorems;
resting 1 on sorry, 6 on assumptions)". `--sorries` lists exactly CS2-exact, U-size, B-kepler, F-drift,
H41-rest. No test suite, no ruff, no float run.
