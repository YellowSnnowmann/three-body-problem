# r2-g4-herman-second-source: Herman's theorem, its constants recomputed, and the pair LMS quote

Round 2 leaf for [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md),
kind textbook. Program: [r2-g4-herman-second-source.chem.py](r2-g4-herman-second-source.chem.py)
(17 theorems, none false, 2 `sorry`, 7 resting on `given` assumptions).

**Verdict: reduced.** G4 no longer rests on one quotation. The source is Herman, *Asterisque 144*
(1986), chapter VII. I read the statement 11.3 and the formula pages 7.1 to 7.7, 8.1, 9.3 to 9.6, 10.2
to 10.6 and 11.1 to 11.11. This pass goes past the first one in one main way: **the constants are no
longer only quoted.** The program evaluates Herman's printed formulas for c and C2 (11.8 and 11.9)
with exact fractions and bounded roots, exponentials and pi. What is left unshown is Herman's proof
that those formulas really bound C2 (join P), plus one short step (mu = 0 from the intersection
property). What the recomputation found:

1. **14.0 and 0.097 (A.1) are reproduced.** They follow from the printed formulas. But they need
   k = (1/4, 1/32, 1/192), which holds only when phi is periodic in r (11.1). LMS's phi is not
   periodic in r. **So LMS's c1 = 14 is still not licensed for their phi.** Herman's method cannot
   give it either: the best c over a float grid with k = (1, 1, 1) is about 5.87.
2. **5.8 and 0.081 (A.2, general phi, intersection property) are reproduced.** Proved in the program.
3. **The pair 5.04 and 0.153, printed in the statement 11.3 itself for "every case", is NOT
   reproduced.** This is the pair that needs no intersection property (A.4). The printed formulas
   give C2 > 0.153 and c < 5.04 at Herman's own point (x0, v0) = (0.77, 5.04). That holds even under
   the reading most favourable to Herman (program, `row_a4_is_not_given_by_the_printed_formulas`).
   The float value is c = 5.018. The best float value over a grid is 5.034. The gap is small, about
   0.4 per cent. Either Herman slipped in the arithmetic, or I misread a formula (join R). I give a
   replacement pair, **c = 5, C2 = 0.154**, and the program checks it from the printed formulas.
4. **Four misprints in the formula pages.** None of them changes a table entry I checked. See section 3.
5. **Effect on h43.** The thresholds become 29/80 with the intersection property, or 5/16 without
   it, in place of 7/8. The graph stays in |r| < 0.0045. h43 needs only some absolute threshold, so
   its conclusion stands.

A second source by a different author was **not** found and read. See the source list.

## Joins by reading, and sources

**Read in this run.** I fetched the numdam scan `AST_1986__144__1_0.pdf` again and read these pages
as images at 110 and 200 dpi.

- Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*, vol. 2, Asterisque 144
  (1986). Read:
  - 7.1 to 7.7 (inequalities; l_gamma);
  - 8.1 (gamma <= (3 - sqrt 5)/2, with its short proof);
  - 9.3, statement and proof, pages 156 to 158;
  - 9.4 (the formulas (14) and (15) for C1);
  - 9.5, 9.6 and the proof of 9.6;
  - 10.2 and 10.3 (statement only);
  - 10.4 and 10.5 (h0, H_y, c2, c3);
  - 10.6 (with its proposition), 10.7 to 10.9;
  - 11.1 to 11.11, pages 174 to 191.
- **Not read:** the proof of 10.3 (pages 164 to 167), sections 1 to 6 of chapter VII (only 3.8
  and 4.7 as statements, in the first pass), 11.12, 12 and 13, and chapters V (except 6.6 and 7.10,
  first pass), VI and VIII.
- Lazzarini, Marco, Sauzin (LMS), arXiv:1507.02050, section 3.6: read in the first pass, not again.

**Quoted only. Nothing rests on these.**

- Russmann 1970. Herman (11.11) says Russmann's constants cover the case delta >= gamma,
  lambda = 1, k = u, and are much worse than his. Not read.
- Moser 1962 and 1973. Not read.
- Fayad-Krikorian 2009 and Fejoz 2015: search snippets only, in the first pass.
- Fejoz's 2004 Asterisque text: not found.
- **So the theorem still has one author.** What changed is that its constants now follow from his
  printed formulas by a program.

**Joins no program checks.** These are also at the top of the program.

- **P.** Herman's proof that the chain 11.8 and 11.9 bounds C2, and the Schauder-Tychonoff step of
  11.3. The proofs of 9.3, 9.6 and 10.6 were read. The proofs of 10.3, 3.3 to 3.8 and 7.1 to 7.7
  were read in part or not at all. This is sorry `herman_formulas_of_11_8_and_11_9_are_valid_bounds`.
- **H.** h0 <= h2, the least fixed point above 1 of H_y (10.3 with 10.5). Part of P.
- **R.** My transcription of the formulas from the page images into `herman_chain`. Evidence that
  it is right: in floats it reproduces 15 of the 17 entries I tried to within Herman's rounding,
  and the other two to within 0.6 per cent (section 2).
- **M.** Monotone substitution. Every quantity in 11.9 grows when f0, y, h0, b0, A, A', J, C1 or d2
  grows (with d2 < 1), and grows when lambda_- shrinks. So upper bounds may be put in their place. I
  checked this by reading the formulas. Each one is a sum or a product of positive increasing terms;
  the exceptions are 1/(1 - h0 y/s), 1/(1 - d2) and 1/(1 + lambda_-), which also move the right way.
- **G.** The value at gamma = (3 - sqrt 5)/2 and r = 1 is valid for every number of constant type.
  - gamma <= (3 - sqrt 5)/2 is Herman 8.1, proof read.
  - r = sin(pi||alpha||)/(2||alpha||) >= 1 is 8.2, elementary.
  - C2 and d2 grow with gamma and fall as r grows. Herman says so on p. 180, and the formulas show
    it (M). Each side condition also gets easier for smaller gamma and larger r.
  - Herman's 11.4, remark 5, says the opposite for r and for k. That is a misprint (section 3).
- **I.** Herman 4.7: with the intersection property, a translated graph is invariant (mu = 0). This
  is sorry `no_area_form_needed_but_intersection_property_gives_mu_zero`.

## 1. The statement (11.3, Ast. 144 p. 175-176), as read

Let delta > 0 and A_delta = T x [-delta, delta]. Let alpha be of constant type, with Markoff constant
gamma = inf over p/q of q^2 |alpha - p/q|. Let F : A_delta -> T x R be a C^4 embedding of the form
F(theta, r) = (theta + alpha + r, r + phi(theta, r)).

If ||phi||_{C^4} <= c gamma^2, there is a unique pair (mu, psi) in R x W^{3,2}. The rotation number of
f = Id + psi + alpha is alpha, and F(theta, psi(theta)) = (f(theta), psi(f(theta)) + mu). Also
||psi||_{W^{3,2}} <= C2 gamma^{-1} ||phi||_{C^4} and |mu| <= ||phi||_{C^0}. "If delta >= gamma, one may
take, in every case, c = 5.04 and C2 = 0.153."

||phi||_{C^k} is the **seminorm** sup over 1 <= i+j <= k (11.1). It has no C^0 term. The twist is
exactly 1. No area form is assumed. The intersection property is not assumed in 11.3. It enters
only through 4.7 (mu = 0) and through 11.10, remark 1 (lambda = 1, which allows the better formula
(15) for C1).

**How c is built (11.9).** Fix x > 0 (a bound ||D^3 psi||_{L2} <= x gamma), v > 0 (||phi||_{C^4} <=
v gamma^2), gamma, r and k. The steps are:

1. f0 <= (1 - x gamma / (12 sqrt 5))^{-1}, and y <= l_gamma(x).
2. h0 comes from iterating H_y(t) = (s - t y)/(s - y (t + t^{5/2})), with s = 16 pi sqrt 3 r.
3. Then K and H, then A, A' and J (11.8), then z = A' H and b0 <= e^{z/s}.
4. C1 by 9.4: (14) for any lambda, or (15) if lambda = 1.
5. d2 = ((h0 - 1)/2 + 1/sqrt 3) A H C1, and C2 = C1 h0^{1/2} H J / (1 - d2).
6. Finally **c = inf(x/C2, v)**.

The side conditions (11.10) are x <= c3, x gamma/(12 sqrt 5) + k3 v gamma^2 < 1, and d2 < 1. The strip
condition is automatic if delta/gamma >= 0.123.

## 2. The recomputation

`herman_chain` in the program is the chain above, written out term by term from the page images. In
the program it runs on chemlean's exact and bounded numbers. For the float survey below it ran in
plain Python floats, which give evidence, not proof. The float script was a scratch file and is
not kept in the repo. Its rows:

| Row (11.11) | k | lambda | gamma, r | (x0, v0) | printed c, C2 | float c, C2 (my reading) |
|---|---|---|---|---|---|---|
| A.1 | u | 1 | g0, 1 | (1.35, 14.1) | 14.0, 0.097 | 14.004, 0.0964 |
| A.1 | u | 1 | g0, 1.22 | (1.65, 19) | 18.9, 0.088 | 18.846, 0.0876 |
| A.1 | u | 1 | 0.25, sin-r | (2.1, 29.3) | 29.2, 0.072 | 29.14, 0.0721 |
| A.1 | u | 1 | 0.1, sin-r | (2.85, 47.6) | 47.5, 0.060 | 47.52, 0.0600 |
| A.1 | u | 1 | 0.01, sin-r | (3.55, 66.55) | 66.5, 0.053 | 66.53, 0.0534 |
| A.2 | 1 | 1 | g0, 1 | (0.47, 5.8) | 5.8, 0.081 | 5.80, 0.0808 |
| A.2 | 1 | 1 | g0, 1.22 | (0.51, 6.16) | 6.16, 0.083 | 6.129, 0.0832 |
| A.2 | 1 | 1 | 0.25, sin-r | (0.83, 13.3) | 13.3, 0.063 | 13.25, 0.0627 |
| A.2 | 1 | 1 | 0.1, sin-r | (2.33, 39.5) | 39.5, 0.059 | 39.44, 0.0591 |
| A.3 | u | free | g0, 1 | (1.35, 13.7) | 13.6, 0.099 | 13.62, 0.0991 |
| A.3 | u | free | g0, 1.22 | (1.58, 18.4) | 18.3, 0.087 | 18.26, 0.0865 |
| A.3 | u | free | 0.1, sin-r | (2.77, 46.45) | 46.4, 0.060 | 46.39, 0.0597 |
| A.3 | u | free | 0.01, sin-r | (3.45, 65.2) | 65.1, **0.063** | 65.10, 0.0530 |
| A.4 | 1 | free | g0, 1 | (0.77, 5.04) | **5.04, 0.153** | **5.018, 0.1535** |
| A.4 | 1 | free | g0, 1.22 | (0.61, 5.5) | 5.5, 0.111 | 5.481, 0.1113 |
| A.4 | 1 | free | 0.1, sin-r | (2.25, 32.4) | 32.4, 0.070 | 32.36, 0.0695 |
| A.4 | 1 | free | 0.01, sin-r | (3.44, 64.65) | 64.6, 0.054 | 64.64, 0.0532 |

Notes on the table:

- g0 = (3 - sqrt 5)/2. "sin-r" means r = sin(pi gamma)/(2 gamma).
- The "lambda free" rows use lambda_- with x gamma (section 3, point 1). With the printed x they come
  out lower still: A.3 gives 13.35 and A.4 gives 4.92.
- The pattern: my c is equal to or up to 0.6 per cent below Herman's printed value, and C2 agrees to
  the printed digits. Herman says c is rounded *down* (11.11), so a printed value above the formula's
  value is a slip, either his or mine.
- The rows that matter here, A.1 and A.2 at (g0, 1), reproduce exactly. The A.3 entry 0.063 at
  gamma = 0.01 is clearly a misprint for 0.053, given the rest of that column.

**Proved in the program.** chemlean's bounded arithmetic settles these:

- `row_a2_universal_is_reproduced`: at (0.47, 5.8), every side condition holds, C2 < 0.0808 and
  x0/C2 > 5.8. **So c = 5.8, C2 = 0.081 follow from the printed formulas.**
- `row_a1_universal_is_reproduced`: at (1.35, 14.1), C2 < 0.0965 and x0/C2 > 14. **So 14.0 and 0.097
  follow, for k = u.**
- `a_pair_without_the_intersection_property_c_5_and_c2_0_154`: lambda free, formula (14), the printed
  (conservative) lambda_- with x, at (0.77, 5). Every side condition holds, C2 < 0.154 and x >= 5 C2.
  **So c = 5, C2 = 0.154 is a valid replacement for A.4.**
- `the_least_fixed_point_of_h_y_at_the_a4_point_exceeds_1_0094`, then
  `row_a4_is_not_given_by_the_printed_formulas`. No h0 bound from 11.9, step 1, can fall below
  1.0094. With that bound, and with lambda_- using x gamma (the reading most favourable to Herman),
  C2 > 0.153 and 5.04 C2 > 0.77. By join M, any larger h0 bound only makes C2 bigger. **So 11.9 does
  not give (5.04, 0.153) at Herman's own point.** One step here is by hand: a decreasing function
  that is positive at the right end of an interval is positive on all of it.
- `herman_c2_of_10_5_over_r_is_6_7865` checks Herman's printed c2/r = 6.7865..., a check on my reading.

Each h0 upper bound Z is certified the same way: Z > 1, Z lies below the pole of H_y, and H_y(Z) < Z.
Since H_y(1) > 1, H_y has a fixed point in (1, Z), so h2 < Z. With join H this gives h0 < Z.

**Grid search (float, evidence only).** I stepped x by 0.01 up to 4 and solved for the v at which
x/C2 = v.

| Case | Best c | At x |
|---|---|---|
| k = 1, lambda = 1 (A.2), r = 1 | 5.874 | 0.63 |
| k = u, lambda = 1 (A.1), r = 1 | 14.05 | 1.43 |
| k = 1, lambda free (A.4), r = 1 | 5.034 | 0.76 |

So Herman's method gives at most about 5.9 for a phi that is not periodic in r, at any x, v. The
14 of LMS is out of its reach.

## 3. Misprints found in the formula pages

1. **lambda_- (p. 179 and 186)** is printed as 1 - x/(12 sqrt 5) - k3 v gamma^2. The derivation on
   p. 179 gives 1 - x gamma/(12 sqrt 5) - k3 v gamma^2, because |D psi| <= x gamma/(12 sqrt 5). The
   tables A.3 and A.4 match the x gamma version. The printed x version is smaller, so it is still a
   valid (more cautious) bound, and the replacement pair (5, 0.154) uses it.
2. **J3' (p. 185).** The first line is 1 + 4X/(2pi)^2 + 6X^2/((2pi)^2 12sqrt5) + ..., with X = x gamma.
   It is followed by "= (3 sqrt 5/pi^2)(1 + X/(12 sqrt 5))^4". The terms of order 1 and up agree, but
   the constant terms are 1 and 3 sqrt 5/pi^2 < 0.68, so the second line is smaller and is not an
   upper bound (program: `printed_j3_prime_identity_is_not_an_upper_bound`). The tables match only
   the first line. With the second line, C2 would drop by about 25 per cent (float). So the
   misprint did not enter the tables.
3. **11.4, remark 5 (p. 182)** says c(x, v, gamma, r, k) is "decreasing in gamma and r and increasing
   in the k_i". Page 180 says that d2 and C2 grow with x, v, gamma and the k_i and fall as r grows.
   That makes c = inf(x/C2, v) decreasing in gamma and k and *increasing* in r. The formulas, the
   tables (5.8 < 14 as k goes from 1 to u) and the remark after the A.1 table (smaller gamma and
   larger r give larger c) all agree with p. 180. Remark 5 is wrong for r and for k. Join G uses the
   p. 180 version.
4. **10.4 (p. 168)** says h1 decreases and h1' increases with y. Since G_y grows with y, it is the
   other way round: the two fixed points meet at y = c0. This does no harm: 11.9 uses only the
   iterate z_n, which stays above h2.

## 4. The comparison asked for

| Source | Read? | Smoothness of F | Closeness norm | Constants | Area form / intersection property | Twist 1? |
|---|---|---|---|---|---|---|
| Herman, Ast. 144, VII 11.3, 11.8-11.11 | statement, formula pages and tables read; proofs of 10.3 and the inequalities of ch. 3 and 7 not read | C^4 (phi in C^4(A_delta)) | C^4 seminorm, 1 <= i+j <= 4, sup on A_delta, no C^0 term; limit c gamma^2 | recomputed in this leaf: 14.0/0.097 (phi periodic in r), 5.8/0.081 (lambda = 1), **5/0.154** in place of the printed 5.04/0.153 (any lambda) | none in 11.3; intersection property only for mu = 0 (4.7) and lambda = 1 | yes |
| Herman, Ast. 144, V 7.10 | statement (first pass) | C^3, exact symplectic, A_{2 delta} | C^3, eta not explicit | none | area-preserving and exact assumed | any integrable twist |
| LMS arXiv:1507.02050 3.6 | read (first pass) | C^4 | as Herman | c1 = 14, C2 = 0.097, delta/Gamma >= 0.123 | intersection property assumed | yes |
| Russmann 1970 | not read (quoted by Herman 11.11: delta >= gamma, lambda = 1, k = u, worse constants) | C^{4+eps} (snippet) | - | worse (Herman) | - | - |
| Moser 1962, 1973; Fayad-Krikorian 2009; Fejoz 2004, 2015 | not read / snippet only | - | - | none | - | - |

**On LMS's c1 = 14 and C2 = 0.097 with delta/Gamma >= 0.123.**

- The numbers are Herman's A.1, and they follow from his formulas (proved here).
- But A.1 needs phi periodic in r, and LMS's phi, defined on |r'| <= delta, is not. The program's
  example phi = e r shows that k1 = 1/4 fails.
- For a general phi the formulas give at most about 5.9 (float grid).
- **So "c1 = 14" is a misapplication of the table, not a misprint.** It is not shown false as a
  statement about the theorem; Herman's constants are sufficient, not sharp.
- The ratio 0.123 is checked (`herman_strip_ratio_0_123_follows_from_the_ball_radius_10_67`). With
  Gamma <= gamma, the hypothesis and the conclusion pass from gamma to Gamma, but the strip condition
  does not. That is harmless for h43, where delta = 1 and gamma <= 0.382.

## 5. What this does to h43

h43 used Gamma = 1/4, delta = 1, c1 = 14, C2 = 0.097, the threshold 7/8, and the graph in
|r| <= 0.0081. The replacements:

- **With the intersection property (h43 has it, join E):** c = 5.8, C2 = 0.081, threshold 29/80.
  This rests on P, R, M, G and I.
- **Without using it for the constants:** c = 5, C2 = 0.154, threshold 5/16. This rests on P, R, M
  and G. I is then needed only for mu = 0.
- In both cases sup |psi| <= C2 c Gamma/(6 sqrt 210) < 0.0045 for Gamma <= 1/2. The program checks
  this in `graph_sup_bound_with_the_checked_pairs`. h43's |r| <= 0.0081 stays true.
- The rest of h43 uses only "the derivatives of order 1 to 4 of phi tend to 0", which lies below any
  absolute threshold.

h43's join S should now read: "Herman, Ast. 144, VII 11.3. The constants (5.8, 0.081) or (5, 0.154)
are recomputed from the printed formulas 11.8 and 11.9 by the program r2-g4-herman-second-source.
That those formulas bound C2 is Herman's proof, which was not read in full." I did not make that edit:
this leaf edits no other file.

## 6. Sorries

    uv run chemlean three_bodies/leaves/r2-g4-herman-second-source.chem.py
    -> not finished (17 theorems; resting 2 on sorry, 7 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/r2-g4-herman-second-source.chem.py

The second lists:

1. `herman_formulas_of_11_8_and_11_9_are_valid_bounds` (P, H): Herman's proof of the chain and the
   fixed-point argument of 11.3.
2. `no_area_form_needed_but_intersection_property_gives_mu_zero` (I): 4.7.

The first pass's sorry `table_constants_not_recomputed` is gone. The constants are now computed from
the formulas, and only the formulas' validity (P) is left. Its sorry
`intersection_property_gives_lambda_one_a_posteriori` is gone too: the pair (5, 0.154) uses formula
(14), which holds for every lambda (9.3 proof read: (10) and (11) need only 1/b0 <= A <= b0, which
also holds at lambda = 1).

I did not run `--sorries` on `general_theorem.chem.py`, and I changed no file there. I did not run
ruff or the test suite (the task said not to).

## 7. Next steps, smallest first

1. Find the term where my reading and Herman's computation part (0.2 to 0.6 per cent; it shows most
   in the lambda-free rows and the r = 1.22 rows). If it is Herman's slip, report the corrected A.4
   pair as above.
2. Read the proof of 10.3 (pages 164 to 167) and the inequalities 3.3 to 3.8 and 7.1 to 7.7, to
   shrink P to the Schauder-Tychonoff step.
3. Find a second author's quantitative statement: Russmann 1970 (Herman calls it weaker), or a
   modern explicit KAM-with-constants paper. A different proof would remove the single-author
   dependence.
4. Edit h43 and the README as in section 5.
