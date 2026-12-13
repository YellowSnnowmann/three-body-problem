# r3-k6-herman-constants-rewrite: h43 section 7 redone with Herman's constants

Round 3 leaf. It serves k6-herman and is of kind computation. Program:
[r3-k6-herman-constants-rewrite.chem.py](r3-k6-herman-constants-rewrite.chem.py)
(22 theorems, none false, 3 named `sorry`, 12 resting on `given` assumptions).

**Verdict: reduced, with one correction to the task.**

- Every scalar step of (a) to (d) is proved in exact arithmetic. That covers 29/80, 0.11745 < 0.1175,
  the bound 0.0046 on the graph, the ratio check and 5/16.
- **Correction 1 (the pair to cite).** The task asks for a `given` with A.2 = (5.8, 0.081) and calls
  (5, 0.154) a fallback. The sibling leaf
  [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md), section 5,
  finds that A.2 needs the lambda = 1 constant on **every** psi_1 of the Schauder set K_x. The
  intersection property gives lambda = 1 only at an invariant graph, and lambda < 1 off the rotation
  even for phi = 0. So A.2 rests on two unshown steps and (5, 0.154) on one. **h43 should cite the
  threshold 5/16.** Then the hypothesis of both pairs holds, since 5/16 < 29/80. The graph lies in
  |r| < 0.0046 under either pair. This is not a weakening, because 5/16 is the stronger demand on phi.
  The A.2 numbers are still proved, as a conditional branch.
- **Correction 2 (which ratio).** Herman's side conditions (delta/gamma >= 0.123, and delta >= gamma)
  are about gamma, the Markoff constant of alpha. They are not about the lower bound Gamma. Since
  Gamma <= gamma, the check delta/Gamma = 4 >= 0.123 of item (c) does not imply the condition by
  itself. The right check is delta/gamma = 1/g0 = (3 + sqrt 5)/2 > 2.6, with g0 = (3 - sqrt 5)/2. It
  passes. So (c) is true, but for a different reason than the one the task gives.
- **Sharper, for the record.** The Markoff constant of gamma0 is exactly g0, about 0.382. The proof
  here is a short one that needs no nearest-integer step. Herman's own hypothesis c gamma^2 is then
  above 0.846 (A.2) and above 0.729 (5, 0.154). The thresholds at Gamma = 1/4 are sufficient. They
  are not the best ones.
- **N4 check (left open by the last attempt).** |r| <= 0.0046 lies inside |r| <= 1. The chart is a
  bijection, so the T-window of the smaller set lies in the T-window of the larger one, and N4 puts
  that inside (2d, 5d). Closed, up to the chart join (W).

## Joins by reading, and sources

| Source | Status | Used for |
|---|---|---|
| Herman, Asterisque 144 (1986), VII 11.3, 11.8 to 11.11 (A.2, A.4) | **Not read by me.** Read as page images in [r2-g4-herman-second-source](r2-g4-herman-second-source.md), which recomputed 5.8/0.081 and the replacement 5/0.154 from the printed formulas. I read that leaf. | the pairs, as sorries (H) and (F) |
| Herman, Ast. 144, VII 9.3, 9.4, 11.3 proof, 11.10 remark 1, V 6.6 | Not read by me. Read through the OCR layer in [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md). I read that leaf, sections 1 to 6. | the lambda gap, sorry (L) |
| Lazzarini-Marco-Sauzin, arXiv:1507.02050, sec 3.6 | Statement read in [r2-g4-herman-statement-read](r2-g4-herman-statement-read.md). Not read by me. Proof not read by anyone. | the shape (3.54) to (3.56), join (S) |
| [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md) and its program | **read** (whole file) | the list in section 4; Gamma = 1/4, delta = 1 (D) |
| [h43-herman-normal-form](h43-herman-normal-form.md) | read sec 6 and 7, and grepped whole | section 4 |
| [r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) sec 4 and 5 | read | the power p^(K-3), join (P) |
| [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) sec 2 | read | a second proof that the Markoff constant is g0 |
| zeta(6) = pi^6/945; Fourier and Cauchy-Schwarz | textbook, quoted only | consistency check (Z); nothing rests on it, because (3.56) is taken from (S) |

**Joins no program checks.**

- **H.** Herman's proof that the chain 11.8 to 11.9 bounds C2, at the A.2 point. Sorry `herman_theorem_a2_pair`.
- **L.** A.2 may use formula (15) (lambda = 1) for every psi_1 in K_x. Sorry
  `a2_needs_lambda_one_on_all_of_k_x`. This step was looked for and not found.
- **F.** The same chain with formula (14), lambda free, gives c = 5, C2 = 0.154. Sorry
  `herman_theorem_replacement_pair_5_0_154`. This rests on Herman's proof and on r2-g4's reading
  of the formulas (its joins P, R, M, G).
- **S.** The shape of the theorem: ||psi||_W <= C2 gamma^-1 M if M <= c gamma^2, and
  sup|psi| <= ||psi||_W / (6 sqrt 210).
- **Z.** That 6 sqrt 210 is the Fourier constant. Only the arithmetic is shown.
- **D.** Gamma = 1/4 and delta = 1. Proved in h43.
- **P.** M <= C p^(K-3). From the C^4 leaf. "p^e <= p for 0 < p <= 1, e >= 1" is one hand line.
- **Int.** |p^2 + pq - q^2| = u v q^2 is a nonzero integer. This is the hand step already in h43.
  The substitution s^2 = 5 in g0 (g0 + s) = (9 - s^2)/4 = 1 is also by hand. chemlean finds no
  rational case with s^2 = 5, so the program proves the identity and the inequality separately.
- **W.** The chart (lambda, T) -> (lambda, r) is a bijection on the band (h43 N2).
- **I.** mu = 0 needs the intersection property and sup|psi| <= delta. It is proved by hand in the
  lambda-mu leaf, section 3. Here only sup|psi| < 0.0046 < 1 is supplied.

No float run was used. Every number below is exact or a proved bound.

## 1. The statement used

Herman 11.3, in the shape of (S). Let alpha have Markoff constant gamma = inf q|q alpha - p|. Let
F(theta, r) = (theta + alpha + r, r + phi) on A_delta. Put

    M := max over 1 <= i+j <= 4 of ||d_r^i d_theta^j phi||_C0.

If M <= c gamma^2, there is psi with ||psi||_W <= (C2/gamma) M and sup|psi| <= ||psi||_W/(6 sqrt 210).
The task's 2/(12 sqrt 210) is the same number. A.2 is (c, C2) = (5.8, 0.081). The replacement for A.4 is
(5, 0.154). Herman's side conditions are delta/gamma >= 0.123 and delta >= gamma.

**From gamma to Gamma** (`the_lms_form_with_gamma_one_quarter_is_licensed_by_hermans_form`). Take
0 < Gamma <= gamma. If M <= c Gamma^2, then M <= c gamma^2, so the hypothesis holds. The conclusion
gives W <= (C2/Gamma) M <= C2 c Gamma. So the LMS form with Gamma = 1/4 follows from Herman's form.
The side conditions do **not** carry over this way. See section 2(c).

## 2. The numbers (all proved in the program)

**(a) Threshold.** c Gamma^2 = 5.8/16 = 29/80 = 0.3625 (`threshold_is_29_over_80`). This is 29/70 of
the old 7/8. Every C^0 norm of orders 1 to 4 of phi on A_1 must be at most 29/80.

*With p* (`margin_in_p_power_form`). Suppose M <= C p^e with e = K - 3 >= 1, and
p <= p0 = min(1, 29/(80 C)). Then M <= C p^e <= C p <= 29/80. The same holds with 5/16 and
p0 = min(1, 5/(16 C)). Any K >= 4 works. The C^4 leaf gives K = 9, so e = 6. No margin below the
threshold is asked of phi.

**(b) Graph** (`w_norm_of_psi_below_0_1175`, `sup_norm_of_psi_below_0_0046`).

- 0.081 x 5.8 = 0.4698 exactly, so ||psi||_W <= 0.4698/4 = 0.11745 < 0.1175.
- sqrt 210 > 14, since 196 < 210, so 6 sqrt 210 > 84.
- So sup|psi| < 0.1175/84 < 0.0014 < 0.0046 < delta = 1.

The bound 0.0046 asked for holds, and 0.0014 is sharper. The program also checks the arithmetic of
(Z): 945 x 64/2 = 30240 = 4 x 7560 and 36 x 210 = 7560
(`the_factor_6_sqrt_210_is_twice_the_zeta_6_constant`). This is the sum over k != 0 of (2 pi k)^-6,
which equals 1/30240. It is doubled because psi has a zero.

**(c) Regime.** As the task words it, delta/Gamma = 4 >= 0.123
(`the_pair_is_in_the_regime_delta_over_gamma`). That is the wrong ratio. Herman's gamma is the Markoff
constant, and Gamma <= gamma makes delta/gamma the smaller ratio. The correct check:

- `the_markoff_constant_of_the_golden_number_is_exactly_g0`: inf q|q gamma0 - p| = g0 = (3 - sqrt 5)/2.
  *Proof.* Let u = |gamma0 - p/q| and v = |gamma0' - p/q|, with gamma0' = -(1 + sqrt 5)/2. Then
  v <= u + sqrt 5, and u v q^2 >= 1 (join Int). Put w = g0 + sqrt 5. Then g0 w = (9 - 5)/4 = 1.
  If u >= g0, then q^2 u >= g0. If u < g0, then v < w, so q^2 u w > q^2 u v >= 1 = g0 w, so q^2 u > g0.
  Equality holds at q = p = 1, since 1 - gamma0 = g0. This is cleaner than the q >= 2 route of the
  qualitative-suffices leaf, and agrees with it.
- `hermans_ratio_is_delta_over_the_markoff_constant`: with sqrt 5 in (2.23606, 2.23607)
  (`the_square_root_of_five_is_pinned`), delta/gamma = 1/g0 > 2.6 >= 0.123. Also delta = 1 >= g0, and
  g0 > 1/4 = Gamma.

The r value of Herman's table is sin(pi ||alpha||)/(2 ||alpha||). Here it is about 1.22, which is
>= 1, so the universal row at (g0, r = 1) applies (r2-g4 join G).

**(d) The pair (5, 0.154).** The threshold is 5/16 = 0.3125 < 29/80, so M <= 5/16 meets both
hypotheses (`threshold_fallback_is_5_over_16`). Then ||psi||_W <= 0.154 x 5/4 = 0.1925 and
sup|psi| < 0.1925/84 < 0.0023 (`fallback_pair_sup_norm_below_0_0023`). Under either pair the graph
is in |r| < 0.0046 (`the_window_0_0046_holds_for_either_pair`, from C2 c <= 0.77).

**(e) Sharper thresholds, for the record** (`thresholds_with_the_exact_markoff_constant`). With
gamma = g0 itself: 5.8 g0^2 > 0.846 and 5 g0^2 > 0.729. Nothing downstream needs these.

**(f) The old values.** 14/16 = 7/8 and 0.097 x 14 = 1.358 (`old_values_for_the_record`). They are
Herman's A.1, which needs k = (1/4, 1/32, 1/192), that is, phi periodic in r. Our phi is not
periodic in r, so these values are not licensed.

## 3. Which pair h43 may cite, and why the task's priority is reversed

| Pair | Threshold at Gamma = 1/4 | sup|psi| | Unshown steps |
|---|---|---|---|
| A.2: 5.8, 0.081 | 29/80 | < 0.0014 | H (Herman's proof) **and** L (lambda = 1 on all of K_x) |
| A.4 replacement: 5, 0.154 | 5/16 | < 0.0023 | F (Herman's proof, formula (14)) |
| A.1 (LMS): 14, 0.097 | 7/8 | < 0.0081 | not licensed: needs phi periodic in r |

`the_numbers_with_the_a2_pair` collects the task as posed and rests on H and L.
`the_numbers_h43_should_cite` rests on F only. Both use the intersection property, but only for
mu = 0 (join I). A.2 would also need it for lambda = 1, and that use is the gap L.

The program's (a) to (c) for A.2 are exactly the task's items. The deliverable "a `given` for
Herman's theorem with exactly these numbers" is the sorry `herman_theorem_a2_pair`. I add L
beside it, because without L the A.2 licence is not what the printed proof shows (per the
lambda-mu leaf, which I read but did not recheck against Herman's pages). If L is later shown,
29/80 becomes usable. Nothing downstream needs it, because only some absolute threshold is used.

## 4. Sentences that still say 14, 0.097, 7/8 (or numbers derived from them)

I grepped for `14`, `0.097`, `7/8`, `0.0081`, `0.0162` and `1.358`, and checked each hit by eye.
Line numbers are those of the committed files on branch h-polar-leaves.

**h43-herman-hypotheses-and-separation.md**

| Line | Text now | Replace by |
|---|---|---|
| 20-23 | source "Asterisque 103-104 (1983), VII.11.3 and VII.11.11.A.1: not read" | Asterisque 144 (1986); A.4 replacement (5, 0.154) recomputed in r2-g4; proof not read |
| 62 | quote "If delta/Gamma >= 0.123, then c1 = 14 and C2 = 0.097 are suitable." | keep as a quote of LMS; add: "A.1, licensed only for phi periodic in r; the ratio is delta/gamma, gamma the Markoff constant" |
| 145 | "delta/Gamma = 4 >= 0.123" | "delta/gamma = (3 + sqrt 5)/2 >= 0.123, and delta >= gamma" (sec 2(c)) |
| 146 | "so c1 = 14 and C2 = 0.097 are suitable. The threshold is c1 Gamma^2 = 14/16 =" | "so c = 5 and C2 = 0.154 are suitable (A.2, 5.8 and 0.081, needs join L). The threshold is c Gamma^2 = 5/16" |
| 147 | "7/8 (program: ...)" | "5/16"; program theorem renamed values |
| 148 | "so are below 7/8 for p small" | "below 5/16" |
| 149 | "an absolute constant, 7/8" | "5/16" |
| 153 | "Since sqrt 210 > 14" | **keep**: this 14 is a bound on sqrt 210, not c1 |
| 154 | "below 1.358/84 < 0.0162. With Gamma <= 1/2" | "0.77/84 < 0.0092. With Gamma = 1/4" |
| 155 | "sup norm of psi is below 0.0081 < delta" | "below 0.0023 < 0.0046 < delta" |
| 219 | "Gamma = 1/4, c1 = 14, under N1 to N4" | "c = 5, C2 = 0.154" |
| 227 | "C lies in |r| <= 0.0081" | "|r| <= 0.0046" |
| 292 | "C lies in |r| <= 0.0081, so" | "0.0046" |
| 293 | "T-window of |r| <= 0.0081 around T*; by N4 this" | "0.0046" (sec 2, N4 check: still inside (2d, 5d)) |
| 305 | "delta = 1, c1 = 14, C2 = 0.097, with the threshold ..." | "c = 5, C2 = 0.154" |
| 306 | "1 to 4 of phi being 7/8, not small" | "5/16, not small" |
| 310 | "inside |r| <= 0.0081" | "0.0046" |
| 322 | "Gamma = 1/4 and the threshold 7/8; the graph is" | "5/16" |
| 323 | "inside |r| <= 0.0081." | "0.0046" |

Line 145 does not say 14, 0.097 or 7/8. I list it because it carries the wrong ratio (Correction 2).
Lines 20-23 are listed because "A.1" is the source of 14 and 0.097.

**h43-herman-hypotheses-and-separation.chem.py**

| Line | Text now | Change |
|---|---|---|
| 35-36 | `the_closeness_threshold_for_gamma_one_quarter`: 14/16 = 7/8 | 5/16 (or 29/80 with L) |
| 41-42 | `the_regime_delta_over_gamma_is_allowed`: "c1 = 14 and C2 = 0.097", delta/Gamma | the delta/gamma check of this leaf |
| 47-51 | docstring of `the_graph_lies_inside_the_strip`: 0.0162, 1.358, 0.0081 | 0.77/84, 0.0023 |
| 55 | `show(s > 14)` | **keep** (sqrt 210 > 14) |
| 57-58 | `(exact("0.097") * 14) * G / (6 * s)`, `0.0162 * G` | `exact("0.154") * 5`, `0.0092 * G` |

**h43-herman-normal-form.md and its program**: no hit for 14 as c1, 0.097, 7/8, 0.0081, 0.0162 or
1.358. Lines 214 to 218 (section 7, "Where the form stops") say the size needed "depends on the
constant of that theorem and on the 1/4 of part 4. Both are read nowhere here." This stays true. It
can now point to this leaf: the constant is 5/16 at Gamma = 1/4 (29/80 with L).

**Elsewhere** (outside the task; history files say it on purpose): ROUND2.md, r2-g2-p0-ledger-h41-h43,
r2-g3-graph-map-embeds-band, r2-g4-herman-statement-read, r2-g4-threshold-float-sanity and a few more
contain "7/8", "0.097" or "c1 = 14". ROUND2 line 206 also says "threshold becomes 29/80". After the
lambda-mu leaf, that should read 5/16 (29/80 with L).

## 5. What is left

1. **L** (`a2_needs_lambda_one_on_all_of_k_x`). Show that 11.3 can be run with formula (15) for
   every psi_1 in K_x, or else drop A.2 for good. This is the only thing between 5/16 and 29/80.
   Nothing in H needs it.
2. **F** (`herman_theorem_replacement_pair_5_0_154`). Herman's proof of 11.8 and 11.9 with formula
   (14), with r2-g4's transcription R. This is the one sorry the recommended form rests on.
3. **H** (`herman_theorem_a2_pair`). The same for A.2. It matters only if L is shown.
4. The edits of section 4, in h43 and its program. This leaf edits no other file.

Run:

    uv run chemlean three_bodies/leaves/r3-k6-herman-constants-rewrite.chem.py
    -> not finished (22 theorems; resting 5 on sorry, 12 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/r3-k6-herman-constants-rewrite.chem.py

The "5 on sorry" are the three sorries and the two collecting theorems. `--sorries` lists
`herman_theorem_a2_pair` and `a2_needs_lambda_one_on_all_of_k_x` (waited for by
`the_numbers_with_the_a2_pair`) and `herman_theorem_replacement_pair_5_0_154` (waited for by
`the_numbers_h43_should_cite`). I did not run `--sorries` on `general_theorem.chem.py`, ruff or the
test suite. The task said not to, and no file there was touched.
