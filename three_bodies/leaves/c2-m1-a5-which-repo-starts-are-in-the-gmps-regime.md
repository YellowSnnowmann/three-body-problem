# c2-m1 a5: which repo starts are in the GMPS regime

Serves core problem c2-m1, strategy A. Kind: a decision on exact data, plus a reduction.
Program: `c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.chem.py` (15 theorems: 5 algebra
theorems proved, 6 exact computed checks over the 195 starts, 4 sorries for the joins below).

**Status: reduced.** Every number about the starts is now exact and checked by the program. No
script join is left. What is left are four joins made by reading GMPS and the repo tables. The task
is ill-posed in three places (section 1). An earlier version of this leaf used the wrong size
quantity, and one of its claims was false (section 1, point 4).

## Sources, and what was read

| Source | Status |
| --- | --- |
| GMPS: Guardia, Martin, Paradela, Seara, *Hyperbolic dynamics and oscillatory motions in the 3 body problem*, arXiv:2207.14351 | **read** in part: sections 1, 3.1, 3.2, 4.1, and the statements of Prop 4.2 and Thm 4.3, 4.5, 4.7. Text via `pdftotext`. Pages 14 and 19 were also read as images, to check eq. (8) and Prop 4.2. |
| GMPS sections 5 to 13 and the appendices (the proofs, and the constants behind each Theta*) | **not read** |
| `three_bodies/any_start_map.py` (`draw`) | read. The program imports it and draws each start. |
| `data/any_start_longer.csv` (the 195 numbers, answers) and `data/b_anypair_cases.csv` (float far bodies) | read as data, not rerun |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md` (J-G) | read earlier; only cited |

## Joins made by reading (no program checks them)

| Join | Content | Sorry |
| --- | --- | --- |
| J-level | GMPS work on one energy level K = -nu/(2 L0^2) of (14)/(16), with L0 fixed in [1/2, 2]. The total angular momentum Theta = G + Gamma (13) is a parameter. The scaling of section 3.1 leaves Gamma and G alone and divides H by c = mu2 m2^2 (m0+m1)^2. So an X built at (L0, Theta) lies on the physical level E = -mu1 (m0 m1)^2 / (2 L0^2) with that Theta. | `gmps_size_is_the_energy_level_invariant` |
| J-nu | From (6) and the scaling, H_El = mu1 (m0 m1)^2 (z~^2/2 + Gamma^2/(2 rho~^2) - 1/rho~), so c nu = mu1 (m0 m1)^2 and nu = mu1 m0^2 m1^2 / (mu2 m2^2 (m0+m1)^2). Eq (8) as printed (checked on the page image) is nu = mu1 m0 m1 / (mu2 m2 (m0+m1)), without the squares. I read that as a misprint. Nothing else here uses (8). | part of J-level |
| J-star | Prop 4.2, Thm 4.3, 4.5 say only "there exists Theta* >> 1" (4.7: "take Theta >> 1 large enough"). No number is given for Theta*, rho*, kappa~0, M(kappa~), or the constants C(i, j), C(i, j, k) of Prop 4.2. Theta* may depend on L0 and on the masses. | `gmps_statements_have_no_effective_theta_star` |
| J-ecc | On every orbit of X the osculating pair is bound, with `|eta| Theta^(3/2) <= rho*` at every time, not only on the domain D~ of Thm 4.5. Not read. Used only in Theorem A2. | `osculating_eccentricity_stays_small_on_X` |
| J-tab | The answers (hit, leaves, late, waiting) and the float far bodies are the repo columns. Used only for counts and remarks, never in Theorems A1 and A2. | `repo_answers_and_float_far_bodies` |
| J-rho | "0 < rho* << 1" is read as rho* <= 1. Used only in A2. | (in the statement of A2) |

`uv run chemlean --sorries` on the program lists exactly the four sorries above. `general_theorem.chem.py`
was not run, and it does not use this file.

## 1. The question, made precise

GMPS (read): the planar problem, m0 != m1, the pair {0, 1} nearly circular, body 2 far and nearly
parabolic, total angular momentum Theta >= Theta*. Thm 1.4 gives an invariant set X of a Poincare map,
homeomorphic to N^Z x T, which holds oscillatory and bounded orbits.

**Ill-posed parts of the task, and the corrected forms.**

1. "In the regime" cannot mean "on X". X is a thin set, and GMPS give its existence only. They say
   nothing about whether a given point, let alone a rational one, lies on it. The right object is the
   set of starts that pass the **necessary conditions** of the hypotheses. A start that fails them is
   not on X. A start that passes them is not known to be on X.
2. "Kept at the turns" is a fact about the whole orbit. Exact arithmetic at the start cannot decide
   it. Exact arithmetic gives, for each far body k, the pair, whether its masses differ, and its data.
   Which pair is kept at the turns is known only from the float runs (evidence, not proof).
3. "The outer angular momentum Theta" mixes two things. In GMPS, Theta is the **total** angular
   momentum, Theta = G + Gamma (13). G is the outer one, and G0 = Theta - L0 + eta0 xi0. The table
   gives both.
4. **Correction to the earlier version of this leaf.** It measured Theta against the osculating pair
   action L at the start (`That = Theta / L_osc`). But GMPS fix L0 by the **energy level**. The
   physical problem has the scaling x -> lam x, t -> lam^(3/2) t, which sends Theta to lam^(1/2) Theta and
   E to E / lam. So the size of an orbit in GMPS units is
   `Theta_GMPS = L0 * TE`, with `TE^2 = 2 |E| Theta^2 / (mu^3 M^2)`
   (mu, M: reduced and total mass of the pair). TE is **conserved**. That_osc is not, and it differs a
   lot from TE (start 1777, k = 1: That_osc 3.74, TE 7.49). The earlier Theorem A ("none for Theta* > 7.48")
   is **false** with the right quantity: start 341, k = 1 has 2 TE = 7.76 and passes every other test,
   so it is not excluded for Theta* in (7.48, 7.76]. Theorem A2 below replaces it.

## 2. Part (i): exact facts about the 195 starts

The program draws each start with `any_start_map.draw("litmas", n)` (exact fractions) and moves to the
centre of mass. Square roots are enclosed in rational intervals whose ends are checked by squaring
(30 digits). Every check below is a computed theorem of the program.

* **Planarity** (`there_are_195_starts_30_planar_165_spatial`): rank of the six vectors of places and
  velocities. 30 starts have rank 2, 165 rank 3, none rank 1. GMPS is a theorem about the planar
  problem, so the 165 spatial starts are outside it for every Theta* and rho*. Whether a spatial
  analogue exists is not claimed.
* **Energy** (`every_start_has_energy_below_zero`): E < 0 for all 195, now exact. It no longer rests on a table.
* **Equal pairs** (`fifteen_starts_hold_an_equal_pair_and_none_two`): 15 starts have one equal pair
  (317, 341, 431, 497, 626, 805, 829, 906, 1146, 1211, 1558, 1664, 1749, 1783, 1917). None has two. So
  **every start has at least two unequal pairs**, and only the one pair with equal masses is outside GMPS.
* **Bound or not** (`every_pair_is_decided_bound_or_not`): for all 585 (start, far body) pairs the
  sign of the pair's Kepler energy at the start is decided.
* **Unequal pair kept at the turns (float evidence only, J-tab).** 70 starts have one far body at all
  float turns. In all 70 the kept pair has unequal masses. 15 of them are planar: 98, 192, 262, 317, 726,
  979, 1098, 1101, 1185, 1394, 1743, 1772, 1777, 1783, 1916. Three of the 70 hold an equal pair
  (317, 431, 1783), and in each the float far body leaves the unequal pair kept. 94 starts have more than
  one float far body. In some of them (497, 626, 805, ...) the equal pair is kept at some turns. 31 starts
  have no float far body.

### Theorems A1 and A2

Write R(Theta*, rho*) for the set of planar starts with an unequal pair {i, j} that pass the
necessary conditions: some L0 in [1/2, 2] with `L0 TE >= Theta*(L0)`, and (for A2) the pair bound with
`|eta_G|^2 Theta_G^3 <= rho*^2` at the start. In level units this last quantity is
`L0^4 s TE^4 / That_osc`, where `s = 1 - sqrt(1 - e^2)` (`the_circle_test_in_the_level_units`).

**Theorem A1 (needs only J-level).** If Theta*(L0) > 1653 for every L0 in [1/2, 2], no planar start
of the 195 lies on an orbit of X, for any of its unequal pairs.
Proof: `theorem_A1_by_conserved_quantities_only` checks `4 TE^2 < 1653^2` for every planar start and
unequal pair (largest: start 726, k = 0, TE about 826.5). Since L0 <= 2, `Theta_GMPS = L0 TE < 1653`.
TE is conserved, so this holds at **every point of the orbit**, not only at the start. QED, given J-level.

**Theorem A2 (adds J-ecc and J-rho).** If Theta*(L0) > 7.77 for every L0, and rho* <= 1, then no
planar start lies on an orbit of X.
Proof: `theorem_A2_with_the_circle_test`. A pair unbound at the start, or with
`s TE^4 / (16 That_osc) > 1` (lower end of an exact interval), fails J-ecc at the start. That leaves
34 candidate pairs in 26 planar starts. All have `2 TE < 7.77`. The largest is start 341, k = 1
(TE 3.8800 rounded up, a late start). QED, given J-level, J-ecc, J-rho.

The size condition of A1 is the only test that holds along the whole orbit without J-ecc. That is why
A1 is much weaker. The pairs with large TE are mostly light pairs, with the heavy body counted as "far"
(mu^3 in the denominator). Their pair is unbound at the start (726, k = 0) or far from circular.

**What A1 and A2 do not say.** They are only as good as the reading of "Theta* >> 1". For a smaller
Theta*, the 34 candidates of A2 are not decided. A candidate passes necessary tests only.

## 3. Part (ii): Theta* is not effective

**Claim (J-star, read).** In Prop 4.2 and Thm 4.3, 4.5, 4.7, every threshold is existential: Theta*,
rho*, kappa~0, M(kappa~), and the constants C(i, j), C(i, j, k) that bound the remainders R0, R1 and
the higher harmonics of the Melnikov potential. A search of the text for a numeric threshold on Theta
finds none.

**What follows (proved, in the program).**

* Monotone (`a_larger_theta_star_only_shrinks_the_set`): a larger Theta* only removes starts. The
  statement "some Theta* exists" holds with Theta* = 7 if it holds at all, and also with Theta* = 10^6.
  For start 341 (k = 1, 2 TE = 7.76) the two choices give opposite answers to "passes the necessary tests". So the statements
  decide no exact start. The test `L0 TE >= Theta*` has an unknown right side, and so does the rho test.
* The size condition is scale-free (`the_conserved_size_does_not_change_under_scaling`). So an effective
  version must give one number per mass triple, `inf over L0 of Theta*(L0) / L0`. No choice of units
  can make a given start pass.

**Mass dependence (read, not rested on).** Prop 4.2 gives the first Fourier coefficient of the
Melnikov potential as `nu~ exp(-nu~ (Theta~ + eta0 xi0)^3 / (3 L0^3)) [ (N3/32) sqrt(pi/2) L0^6 Theta~^(-1/2)
- 3 (N2/4) sqrt(pi) L0^(7/2) Theta~^(3/2) eta0 + R1 ]`, with `N3 = m2^6 (m0+m1)^7 (m1 - m0) / (m0^5 m1^5)` and
`R1 = O(Theta^-1, |eta0|, |eta0|^2 Theta^(5/2))`. The constant in R1 is not given. If it does not vanish
with m1 - m0, then for the N3 term to beat the Theta^-1 part of R1 one needs Theta^(1/2) >> C / |N3|.
Any Theta* from this argument would then blow up as m0 -> m1. That is a remark about how the proof
works, not about the theorem. Nothing above rests on it.

**What is not shown (named).** That no effective Theta* can be extracted. To extract one, one must make
every `O(.)` and "large enough" of sections 5 to 13 explicit. That means the exponentially small
splitting of Thm 4.3, the remainders R0 and R1 with C(i, j), and the isolating block of Thm 4.7 with
M(kappa~). I did not read those sections, and I do not exhibit an effective Theta*.

## 4. Consequence for node M and for D

* The GMPS counterexample refutes M1 as a lemma over all inputs, for every unequal inner pair, if the
  translation into S1, turns, u_n and NOHIT(d) goes through (a5-4, not done here). It reaches **none**
  of the 195 starts if Theta* > 7.77 (A2) or Theta* > 1653 (A1, fewer joins). The 165 spatial starts
  are outside it by rank.
* Node M must stay a **per-start certificate**. A regime test cannot replace it: (a) Theta* is not
  given, (b) passing the necessary tests is not being on X, (c) no rational start is known to lie on X.
* The other direction is not available either. Nothing here shows that a start outside R keeps its
  margin. Starts with large TE and large e, such as 1098 (k = 1: TE 121, e 0.84), are simply far from
  the circular regime of GMPS. That does not make them safe.
* For D: the open starts keep their status. This leaf moves none of them.

## 5. Smaller statements left

| Id | Statement | Status |
| --- | --- | --- |
| a5-1 | Theorem A as a chemlean program with exact intervals | **done here** (A1, A2) |
| a5-2 | Read GMPS sections 5 to 13 and the appendices. Extract explicit Theta*(L0, m), rho*, kappa~0, M, or name the first constant that is not effective. | open, long |
| a5-3 | J-ecc: the pair stays bound with `|eta| <= rho* Theta^(-3/2)` along a whole X orbit | open (see c5-s2tail-A1 J-G) |
| a5-4 | Translate the GMPS orbits into the repo's S1, turns, u_n and NOHIT(d) | not done here |
| a5-5 | A spatial analogue of GMPS (for the 165 spatial starts) | not claimed |
| a5-6 | J-level: check against sections 5 to 9 that X lies on the level K = -nu/(2 L0^2) for the L0 of the statement, and confirm the misprint in (8) | open, short |

## 6. The table of the 195 starts

Printed by the program's `@main`. Columns: number, rank (2 planar, 3 spatial), answer (J-tab),
float far bodies (J-tab, `-` none), then one cell for each far body k = 0, 1, 2 (the pair is the
other two). Codes: `eq` equal masses; `unb` pair unbound at the start; `C` candidate (bound, not
excluded by the circle test of A2); `x` excluded by it. Numbers are upper ends rounded up to two places:
`TE/GE/That_osc/e`, where TE = Theta / L_E (total angular momentum in level units, conserved),
GE = |outer angular momentum| / L_E (at the start), That_osc = Theta / L_osc, and e is the pair
eccentricity at the start. An `unb` cell gives only TE/GE.

| n | rank | answer | far | k = 0 | k = 1 | k = 2 |
| --- | --- | --- | --- | --- | --- | --- |
| 35 | 3 | leaves | 2 | unb 162.04/117.35 | x 44.01/39.83/6.38/0.39 | C 0.65/0.12/0.64/0.84 |
| 61 | 3 | leaves | 01 | C 0.53/0.53/0.49/0.66 | C 2.66/4.20/0.73/0.62 | x 13.88/14.83/2.40/0.75 |
| 68 | 3 | leaves | 0 | unb 12.62/12.14 | C 0.18/0.01/0.14/1.00 | unb 132.66/141.73 |
| 71 | 3 | late | 2 | unb 2.32/0.09 | x 13.63/11.09/4.76/0.43 | x 6.30/6.03/6.22/0.97 |
| 89 | 2 | late | 012 | x 477.67/461.65/19.29/0.77 | x 3.12/2.60/2.98/0.88 | x 2.37/0.38/0.68/0.83 |
| 98 | 2 | late | 0 | C 2.17/2.54/2.14/0.94 | C 1.43/0.53/0.20/0.97 | unb 32.84/66.69 |
| 100 | 3 | late | - | C 1.06/0.55/0.88/0.06 | C 2.98/3.40/1.66/0.55 | unb 168.26/135.59 |
| 101 | 3 | late | - | C 1.45/0.08/0.83/0.61 | unb 64.05/57.76 | x 13.82/12.88/10.36/0.61 |
| 124 | 3 | late | 012 | C 0.88/0.30/0.34/0.91 | unb 101.33/87.80 | C 2.46/3.02/2.20/0.71 |
| 179 | 3 | late | 2 | C 1.02/0.14/0.28/0.97 | unb 181.49/167.29 | x 7.00/6.68/6.47/0.38 |
| 192 | 2 | late | 0 | x 11.86/13.14/8.84/0.30 | unb 363.33/280.21 | C 0.82/0.09/0.54/0.81 |
| 199 | 3 | leaves | 12 | unb 9.27/8.76 | C 2.55/2.39/2.18/0.98 | x 0.89/0.25/0.04/1.00 |
| 220 | 3 | late | 02 | C 0.92/0.08/0.84/0.48 | unb 2532.11/2220.59 | x 16.88/17.80/6.76/0.82 |
| 237 | 3 | late | 012 | C 1.01/1.04/0.51/0.59 | unb 191.71/237.04 | C 0.72/1.15/0.62/0.78 |
| 262 | 2 | late | 2 | C 2.21/6.07/0.55/0.31 | unb 139.96/157.80 | C 0.20/0.35/0.20/0.86 |
| 263 | 3 | leaves | 012 | x 21.50/16.65/3.45/0.39 | C 0.42/0.22/0.30/0.98 | C 0.50/0.34/0.34/0.99 |
| 280 | 3 | leaves | - | C 1.74/0.66/0.63/0.89 | unb 2.72/1.54 | x 4.87/4.47/1.19/0.87 |
| 292 | 3 | late | 0 | C 2.73/3.16/2.30/0.84 | C 1.50/0.41/0.77/0.44 | unb 57.45/49.54 |
| 299 | 3 | leaves | 12 | C 0.92/0.17/0.79/0.76 | unb 115.49/107.27 | x 5.18/4.27/2.59/0.87 |
| 300 | 3 | late | 012 | x 57.13/55.10/24.81/0.30 | C 1.02/0.03/0.88/0.53 | unb 440.81/433.33 |
| 306 | 3 | late | 01 | C 1.00/0.29/0.88/0.62 | x 6.04/5.45/2.83/0.57 | unb 551.31/477.02 |
| 314 | 3 | hit | - | C 1.47/0.07/0.92/0.28 | x 24.73/25.17/18.43/0.94 | x 103.88/104.79/14.81/0.87 |
| 317 | 2 | late | 1 | C 2.15/0.49/0.88/0.74 | C 2.15/1.66/1.95/0.90 | eq unb 195.57/88.18 |
| 318 | 3 | leaves | 012 | unb 369.63/356.36 | C 0.67/0.10/0.61/0.85 | x 9.64/8.56/3.95/0.83 |
| 341 | 2 | late | - | unb 3.88/0.30 | C 3.88/2.95/3.66/0.48 | eq x 15.91/13.60/5.16/0.67 |
| 350 | 3 | late | 12 | unb 209.05/224.93 | x 4.92/6.18/2.99/0.49 | C 0.80/0.24/0.63/0.63 |
| 376 | 2 | late | - | unb 4.86/5.31 | x 11.26/20.95/0.83/0.71 | x 3.88/4.58/3.75/0.74 |
| 379 | 3 | late | 012 | unb 531.15/435.90 | C 0.49/0.08/0.46/0.87 | x 7.11/7.95/2.61/0.93 |
| 380 | 3 | late | 1 | unb 1.86/1.02 | C 1.26/1.35/1.26/0.73 | unb 31.99/43.10 |
| 386 | 3 | late | 1 | unb 72.48/75.69 | x 12.04/11.53/11.09/0.63 | C 1.39/0.09/0.40/0.92 |
| 394 | 3 | hit | 12 | x 12.05/11.82/5.06/0.99 | x 4.31/1.96/1.42/0.40 | C 1.65/0.73/1.31/0.54 |
| 403 | 3 | leaves | 0 | x 13.28/13.44/8.73/0.96 | C 0.82/0.03/0.59/0.81 | unb 379.66/364.32 |
| 415 | 2 | leaves | - | x 23.54/25.61/2.24/0.99 | C 0.37/0.09/0.34/0.91 | x 6.59/8.13/2.26/0.86 |
| 421 | 3 | leaves | 12 | unb 1441.18/1394.28 | C 1.00/0.02/0.96/0.32 | x 148.62/146.69/38.74/0.62 |
| 422 | 3 | late | 012 | unb 681.56/636.68 | C 0.57/0.03/0.50/0.87 | x 4.48/4.57/2.17/1.00 |
| 431 | 3 | leaves | 0 | C 1.62/1.34/1.46/0.65 | eq unb 19.46/9.55 | C 1.62/0.95/0.41/0.94 |
| 443 | 3 | leaves | 2 | C 1.34/0.29/0.93/0.64 | unb 254.76/248.90 | x 3.75/3.08/2.66/0.80 |
| 460 | 3 | late | - | C 1.19/0.07/0.95/0.35 | x 24.81/24.73/14.98/0.52 | unb 740.04/627.52 |
| 470 | 3 | late | 012 | unb 313.27/242.55 | x 4.78/5.28/2.14/0.52 | C 0.61/0.24/0.54/0.81 |
| 473 | 3 | leaves | 012 | C 2.80/2.33/2.69/0.75 | unb 1.53/0.36 | unb 94.88/89.52 |
| 479 | 3 | leaves | 1 | x 39.81/33.51/4.04/0.59 | C 0.47/0.08/0.46/0.92 | unb 211.77/207.59 |
| 489 | 3 | hit | 2 | C 1.62/0.36/0.50/0.90 | unb 26.10/16.26 | C 3.90/3.64/3.40/0.57 |
| 497 | 3 | hit | 012 | C 0.47/0.66/0.40/0.97 | C 0.47/0.30/0.24/0.95 | eq x 22.50/16.97/2.09/0.59 |
| 510 | 3 | hit | - | x 6.89/7.09/5.40/0.51 | unb 5.04/2.06 | C 2.60/0.76/1.34/0.12 |
| 524 | 3 | leaves | 0 | C 0.41/0.02/0.39/0.93 | x 32.09/29.89/6.69/0.37 | x 30.04/31.19/6.97/0.62 |
| 530 | 3 | late | 1 | unb 10.33/7.46 | C 1.94/2.03/1.90/0.42 | unb 3.09/1.26 |
| 551 | 3 | leaves | 12 | x 4.31/1.26/0.50/0.94 | C 2.41/1.57/2.23/0.62 | unb 31.64/23.19 |
| 554 | 3 | late | 0 | C 0.52/0.37/0.46/0.70 | unb 46.84/38.65 | C 3.18/5.03/1.19/0.51 |
| 595 | 3 | hit | 0 | x 124.97/124.91/48.93/0.97 | C 0.74/0.01/0.68/0.74 | unb 3663.56/3550.59 |
| 599 | 3 | leaves | - | C 0.94/0.35/0.79/0.45 | unb 472.78/495.18 | C 4.84/5.49/2.56/0.36 |
| 626 | 3 | leaves | 012 | C 1.75/0.56/1.20/0.39 | eq unb 815.05/746.85 | C 1.75/1.35/1.28/0.92 |
| 646 | 3 | late | - | x 45.83/45.29/22.03/0.86 | unb 630.97/614.45 | C 1.02/0.02/0.88/0.50 |
| 660 | 3 | leaves | 1 | unb 34.99/60.37 | C 0.78/0.68/0.71/0.68 | C 1.56/1.48/0.62/0.86 |
| 663 | 3 | late | - | unb 298.71/251.20 | C 1.77/0.65/1.24/0.17 | C 3.25/2.58/2.30/0.54 |
| 680 | 3 | leaves | 0 | x 7.86/7.03/7.42/0.52 | unb 97.68/107.82 | C 1.02/0.09/0.12/1.00 |
| 689 | 3 | leaves | 12 | x 700.42/695.84/67.06/0.82 | C 0.81/0.04/0.78/0.67 | x 78.70/75.13/17.23/0.58 |
| 707 | 3 | late | 2 | unb 15.79/9.84 | unb 87.36/77.28 | C 0.91/0.39/0.90/0.80 |
| 722 | 3 | late | 01 | x 2.47/0.31/0.62/0.78 | x 4.31/3.64/3.38/0.63 | x 11.74/11.52/3.92/0.38 |
| 726 | 2 | late | 2 | unb 826.49/512.32 | x 6.72/0.90/0.59/0.87 | C 1.55/1.34/1.54/0.98 |
| 785 | 3 | late | 1 | unb 42.17/27.93 | C 1.92/1.99/1.76/0.98 | C 2.51/0.29/0.90/0.35 |
| 798 | 3 | leaves | 02 | C 0.53/0.14/0.49/0.85 | unb 3.16/2.23 | unb 1.83/2.12 |
| 799 | 2 | hit | 02 | C 0.10/0.65/0.09/0.85 | C 0.60/2.67/0.17/0.47 | unb 3.58/38.01 |
| 805 | 3 | hit | 012 | C 1.06/0.40/0.70/0.90 | C 1.06/0.68/0.79/0.96 | eq x 221.15/210.27/14.57/0.43 |
| 816 | 2 | hit | 01 | C 0.41/0.04/0.37/0.95 | x 32.27/28.83/8.60/0.41 | x 15.85/14.12/4.26/0.89 |
| 829 | 3 | late | 012 | C 1.26/0.44/0.76/0.72 | eq unb 63.09/50.23 | C 1.26/1.17/1.00/0.94 |
| 837 | 3 | late | - | unb 1794.44/1870.45 | C 3.34/3.31/1.75/0.31 | C 1.18/0.65/1.01/0.11 |
| 845 | 3 | hit | 02 | C 1.28/1.71/0.74/0.93 | unb 366.01/493.54 | C 0.46/0.25/0.38/0.87 |
| 858 | 3 | hit | 1 | C 1.16/1.06/0.23/0.98 | C 0.83/0.79/0.81/0.68 | unb 144.32/152.34 |
| 862 | 3 | leaves | 12 | unb 71.89/88.18 | x 2.20/2.44/0.62/0.89 | C 0.79/0.59/0.74/0.55 |
| 878 | 3 | hit | 2 | x 3.02/0.83/0.52/0.85 | x 4.68/2.65/1.52/0.48 | C 2.40/2.55/1.99/0.67 |
| 882 | 3 | late | 01 | x 8.21/9.90/1.45/0.87 | C 0.37/0.13/0.36/0.91 | unb 617.18/423.21 |
| 893 | 3 | late | 012 | C 0.93/0.11/0.79/0.72 | unb 762.55/670.12 | x 7.37/6.53/3.80/0.90 |
| 900 | 3 | hit | 012 | x 5.69/4.20/2.55/0.57 | x 26.22/25.44/12.49/0.91 | C 1.38/0.32/0.88/0.69 |
| 906 | 3 | hit | 012 | C 1.42/0.77/0.96/0.87 | eq unb 357.09/274.05 | C 1.42/0.74/1.04/0.83 |
| 909 | 3 | leaves | 01 | C 1.64/0.17/0.80/0.65 | x 3.08/1.99/1.45/0.83 | x 2.69/2.44/1.93/0.98 |
| 912 | 3 | hit | 01 | C 0.90/0.02/0.84/0.56 | x 133.80/133.10/45.83/0.20 | unb 1452.28/1466.23 |
| 939 | 3 | hit | 2 | unb 571.98/563.62 | C 0.90/0.01/0.81/0.61 | x 456.41/455.98/176.23/0.91 |
| 963 | 3 | leaves | - | C 2.32/0.73/1.42/0.22 | C 3.32/2.25/2.56/0.56 | unb 195.07/172.85 |
| 979 | 2 | hit | 1 | unb 2.61/0.39 | x 3.24/2.97/3.19/0.97 | unb 15.07/5.45 |
| 992 | 3 | leaves | 12 | unb 1225.29/1351.85 | C 0.87/0.04/0.78/0.66 | x 15.97/15.65/7.15/0.95 |
| 1004 | 3 | leaves | 02 | C 0.10/0.09/0.07/1.00 | unb 10.44/20.56 | C 0.80/1.21/0.53/0.90 |
| 1029 | 3 | leaves | - | x 40.53/40.75/6.88/0.96 | C 2.27/1.51/1.57/0.55 | C 2.00/0.97/1.28/0.41 |
| 1059 | 3 | late | 2 | unb 656.48/591.05 | C 1.58/0.04/0.67/0.76 | x 8.13/7.92/7.31/0.99 |
| 1072 | 3 | late | 012 | C 0.98/0.50/0.53/0.97 | unb 73.04/65.04 | C 1.36/0.69/1.11/0.82 |
| 1086 | 3 | hit | 1 | C 1.09/0.02/0.82/0.58 | x 35.60/35.46/22.19/0.97 | unb 249.85/234.89 |
| 1098 | 2 | late | 1 | C 1.12/0.13/0.82/0.70 | x 121.36/122.13/87.02/0.84 | unb 30.91/25.68 |
| 1101 | 2 | late | 1 | unb 36.05/137.17 | C 1.19/1.57/1.19/0.93 | unb 7.88/10.99 |
| 1102 | 3 | late | - | x 11.15/10.39/10.21/0.73 | x 1.98/0.02/0.21/0.98 | x 50.28/49.01/9.77/0.97 |
| 1126 | 3 | late | - | C 1.06/0.02/1.01/0.07 | x 153.93/152.99/45.23/0.66 | x 1780.32/1776.58/75.54/0.48 |
| 1129 | 3 | late | 02 | C 1.53/0.70/0.71/0.88 | x 25.83/23.33/2.49/0.12 | C 0.30/0.20/0.27/1.00 |
| 1144 | 3 | leaves | 0 | unb 1.58/0.32 | C 4.02/3.50/3.08/0.32 | unb 7.00/6.27 |
| 1146 | 3 | leaves | 012 | C 1.83/1.17/1.47/0.72 | eq unb 178.13/178.24 | C 1.83/0.86/1.06/0.73 |
| 1147 | 3 | late | 2 | x 2.81/1.28/0.76/0.74 | unb 132.05/69.21 | C 0.80/0.72/0.77/0.95 |
| 1149 | 3 | late | 1 | x 961.84/955.55/78.13/0.67 | x 386.56/387.32/136.02/0.91 | C 0.88/0.01/0.81/0.59 |
| 1152 | 3 | leaves | 012 | x 22.49/19.88/5.13/0.46 | x 72.58/73.47/5.49/0.96 | C 0.90/0.12/0.83/0.64 |
| 1154 | 3 | leaves | 02 | unb 0.70/0.05 | unb 57.65/59.20 | x 7.58/7.22/7.44/0.80 |
| 1171 | 2 | leaves | 012 | C 1.21/0.03/0.74/0.66 | unb 19.80/18.53 | C 1.18/1.13/0.90/1.00 |
| 1181 | 3 | late | 1 | x 18.02/17.66/4.38/0.42 | C 0.84/0.09/0.73/0.69 | x 26.44/25.89/9.11/0.31 |
| 1185 | 2 | late | 1 | unb 56.74/54.07 | C 0.33/0.69/0.32/0.94 | C 1.69/1.95/0.30/0.77 |
| 1206 | 3 | leaves | 0 | C 0.87/1.42/0.81/0.79 | C 1.60/1.04/0.28/0.91 | unb 8.76/4.25 |
| 1209 | 3 | leaves | 012 | x 3.24/2.92/1.96/0.87 | unb 233.26/217.17 | C 0.97/0.24/0.77/0.73 |
| 1211 | 3 | leaves | 12 | eq unb 69.16/74.15 | C 2.28/0.80/0.95/0.75 | C 2.28/1.48/1.93/0.65 |
| 1238 | 3 | leaves | - | C 3.26/3.42/2.52/0.44 | C 1.17/0.42/0.60/0.77 | unb 54.80/52.91 |
| 1242 | 3 | leaves | - | unb 169.04/148.87 | C 1.35/0.17/0.85/0.66 | x 8.89/7.85/6.66/0.46 |
| 1252 | 3 | leaves | - | C 2.83/2.71/2.10/0.55 | unb 18.81/16.65 | C 1.93/0.61/0.96/0.26 |
| 1265 | 3 | late | 12 | unb 992.37/993.20 | x 10.12/9.64/9.08/0.84 | C 0.91/0.06/0.38/0.94 |
| 1278 | 2 | leaves | 12 | unb 3.17/1.39 | unb 2.66/0.83 | C 1.18/1.55/1.09/0.94 |
| 1288 | 3 | late | 2 | unb 9.74/11.93 | unb 18.69/18.78 | C 0.57/0.36/0.56/0.75 |
| 1292 | 3 | leaves | 1 | unb 545.21/524.33 | C 0.48/0.01/0.47/0.89 | x 227.97/227.51/35.13/1.00 |
| 1296 | 3 | late | 12 | unb 39.88/19.25 | C 2.44/2.42/1.70/0.77 | C 1.10/0.45/0.78/0.69 |
| 1306 | 3 | late | - | C 1.38/0.36/1.21/0.25 | x 5.43/4.36/2.57/0.75 | unb 1088.38/1038.72 |
| 1307 | 3 | leaves | 01 | C 2.39/2.53/1.65/0.77 | C 0.89/0.36/0.62/0.86 | unb 13.22/2.72 |
| 1319 | 3 | leaves | 012 | unb 803.16/821.45 | x 63.88/63.37/11.29/0.98 | C 0.79/0.01/0.78/0.64 |
| 1320 | 3 | late | 1 | unb 733.83/622.70 | x 9.72/9.47/7.80/0.96 | C 1.67/0.06/0.99/0.26 |
| 1329 | 3 | late | 1 | C 0.58/0.01/0.50/0.88 | x 136.24/134.34/63.85/0.08 | unb 3238.86/3222.66 |
| 1334 | 3 | leaves | 012 | x 69.05/61.53/4.75/0.79 | C 2.88/1.73/1.59/0.74 | C 1.52/0.61/1.21/0.66 |
| 1360 | 3 | leaves | 012 | C 1.68/0.34/0.93/0.66 | unb 75.77/106.34 | C 0.95/0.74/0.78/0.99 |
| 1372 | 3 | hit | 01 | C 0.92/0.23/0.71/0.61 | x 2.58/2.90/1.62/0.93 | unb 214.10/198.11 |
| 1377 | 3 | leaves | 1 | unb 5.57/5.72 | C 0.53/0.17/0.68/0.81 | unb 3.02/2.13 |
| 1390 | 3 | late | 012 | unb 14.02/14.29 | C 2.42/0.87/0.79/0.47 | C 1.44/1.35/1.23/0.94 |
| 1394 | 2 | leaves | 0 | C 0.93/0.03/0.86/0.56 | x 48.26/52.56/3.06/0.97 | unb 26.71/22.88 |
| 1400 | 3 | leaves | 12 | unb 261.51/248.02 | x 28.43/28.95/11.94/0.27 | C 0.71/0.05/0.63/0.78 |
| 1425 | 3 | leaves | 02 | C 2.68/4.00/1.22/0.52 | unb 41.54/12.34 | C 0.38/0.25/0.33/0.89 |
| 1426 | 3 | leaves | 02 | C 0.77/0.42/0.68/0.91 | unb 78.42/82.58 | x 3.88/2.29/1.48/0.51 |
| 1452 | 3 | late | - | C 1.15/0.18/0.95/0.41 | x 10.89/10.42/5.99/0.37 | unb 654.92/662.39 |
| 1455 | 3 | leaves | 12 | unb 298.89/304.75 | x 4.68/4.17/2.29/0.89 | C 0.59/0.12/0.52/0.89 |
| 1460 | 3 | leaves | 1 | x 42.30/43.16/9.10/0.83 | C 0.81/0.05/0.79/0.61 | unb 484.44/457.61 |
| 1479 | 3 | leaves | 2 | unb 9.89/13.27 | x 2.85/1.39/1.01/0.71 | C 1.26/0.77/1.12/0.51 |
| 1481 | 3 | hit | 12 | unb 165.81/65.33 | C 1.97/1.29/0.83/0.78 | C 1.16/0.89/1.05/0.75 |
| 1484 | 2 | late | 02 | C 0.26/1.43/0.09/0.93 | unb 68.87/930.50 | C 0.04/0.15/0.04/0.99 |
| 1489 | 3 | leaves | 2 | C 1.88/3.21/0.28/0.68 | x 1.91/0.80/0.37/0.95 | C 0.61/1.40/0.56/0.65 |
| 1492 | 3 | late | - | unb 714.97/687.16 | C 1.55/0.52/1.16/0.47 | C 4.37/3.32/2.85/0.31 |
| 1500 | 2 | hit | 012 | x 7.40/7.05/4.05/0.99 | unb 21.51/24.80 | C 1.20/0.11/0.75/0.58 |
| 1502 | 3 | late | 1 | unb 1346.04/1218.38 | x 30.38/30.82/26.37/0.76 | C 0.98/0.03/0.48/0.88 |
| 1505 | 2 | late | - | C 1.15/0.02/0.72/0.70 | unb 314.68/536.78 | x 22.06/20.76/16.90/0.15 |
| 1522 | 3 | late | 012 | unb 79.61/27.07 | C 1.39/0.65/0.70/0.38 | C 0.91/1.23/0.78/0.93 |
| 1532 | 3 | late | 0 | x 5.20/6.06/3.93/0.76 | C 1.41/0.24/0.84/0.26 | unb 22.85/17.59 |
| 1544 | 3 | late | - | unb 2.48/0.09 | x 40.88/33.49/1.84/0.94 | x 5.55/5.29/5.39/0.94 |
| 1557 | 3 | late | 0 | C 0.92/0.01/0.92/0.42 | unb 4315.23/4313.46 | unb 11689.06/11687.49 |
| 1558 | 3 | hit | 12 | eq unb 80.84/116.11 | C 0.61/0.49/0.37/0.98 | C 0.61/0.34/0.48/0.93 |
| 1561 | 2 | hit | 012 | C 1.30/0.07/0.81/0.65 | unb 169.77/106.78 | x 20.19/19.78/15.79/0.95 |
| 1564 | 3 | late | 1 | C 0.73/0.03/0.25/0.98 | x 127.42/126.95/110.17/0.91 | unb 81.51/76.18 |
| 1569 | 3 | leaves | 012 | unb 124.34/144.30 | C 0.50/0.22/0.44/0.97 | x 3.08/1.69/1.29/0.81 |
| 1593 | 3 | leaves | - | C 2.97/2.29/1.94/0.60 | unb 146.06/97.61 | C 1.39/0.58/1.05/0.60 |
| 1609 | 3 | late | 012 | x 4.18/4.41/3.62/0.94 | unb 543.82/517.19 | C 0.81/0.09/0.40/0.92 |
| 1614 | 3 | late | 0 | C 0.81/0.15/0.81/0.35 | unb 65.75/71.68 | unb 66.39/79.35 |
| 1619 | 3 | leaves | 0 | C 0.39/0.28/0.37/0.94 | x 3.42/3.71/1.16/0.51 | unb 50.40/18.14 |
| 1620 | 3 | hit | 012 | C 1.52/0.99/0.94/0.52 | C 0.99/0.90/0.78/0.87 | unb 340.88/395.66 |
| 1625 | 3 | late | 02 | C 0.58/0.21/0.35/0.97 | unb 58.82/126.85 | C 0.80/0.54/0.64/0.97 |
| 1639 | 3 | late | 12 | unb 139.44/114.19 | x 5.19/4.88/4.06/0.52 | C 0.36/0.08/0.24/0.98 |
| 1641 | 3 | late | 0 | C 0.77/0.07/0.77/0.68 | unb 789.23/736.50 | unb 409.65/401.28 |
| 1649 | 3 | leaves | 012 | C 0.42/0.55/0.36/0.99 | C 0.98/0.75/0.34/0.86 | unb 7.82/12.95 |
| 1652 | 3 | late | 012 | x 11.18/10.78/4.99/0.68 | unb 1126.43/1079.77 | C 1.01/0.15/0.90/0.51 |
| 1664 | 3 | leaves | 01 | C 0.61/0.68/0.19/0.98 | C 0.61/0.69/0.58/0.82 | eq unb 24.02/39.35 |
| 1665 | 3 | waiting | 1 | unb 466.43/294.33 | C 1.25/0.49/1.11/0.71 | x 4.44/2.82/2.03/0.62 |
| 1680 | 3 | waiting | - | unb 752.11/715.48 | x 4.19/3.87/3.02/0.69 | C 1.49/0.36/1.03/0.32 |
| 1694 | 3 | leaves | 012 | x 361.20/362.64/63.53/0.77 | C 0.72/0.01/0.71/0.71 | unb 4762.33/4607.80 |
| 1710 | 3 | leaves | 012 | C 0.84/0.02/0.73/0.68 | x 28.57/29.22/14.37/0.95 | unb 612.93/547.56 |
| 1712 | 3 | hit | 0 | C 3.00/2.98/2.54/0.85 | C 1.64/0.35/0.85/0.54 | unb 249.79/185.99 |
| 1720 | 3 | hit | 01 | C 1.70/1.17/1.21/0.73 | C 0.93/0.53/0.62/0.90 | unb 90.35/122.64 |
| 1721 | 3 | leaves | 02 | x 61.74/61.65/8.89/0.59 | unb 270.40/274.92 | C 0.74/0.06/0.73/0.68 |
| 1725 | 3 | leaves | 1 | unb 231.06/223.18 | x 23.91/24.91/13.99/0.50 | C 0.80/0.06/0.60/0.79 |
| 1739 | 3 | waiting | 012 | C 0.30/0.30/0.28/0.94 | x 2.95/3.71/0.77/0.68 | unb 66.52/104.57 |
| 1743 | 2 | waiting | 2 | unb 133.76/123.45 | C 1.29/0.04/0.42/0.91 | x 19.98/20.43/17.92/0.92 |
| 1746 | 3 | leaves | 1 | C 1.95/1.70/1.20/0.98 | C 0.28/0.03/0.21/0.99 | x 2.83/2.38/0.50/1.00 |
| 1749 | 3 | waiting | 012 | C 1.63/0.54/1.21/0.50 | eq unb 89.17/85.49 | C 1.63/1.14/1.06/0.94 |
| 1769 | 3 | waiting | 12 | unb 118.05/52.58 | x 6.39/6.21/4.53/0.85 | C 0.73/0.10/0.51/0.88 |
| 1772 | 2 | waiting | 2 | unb 394.43/385.83 | C 0.92/0.01/0.69/0.73 | x 102.32/100.99/63.55/0.57 |
| 1777 | 2 | leaves | 1 | unb 17.91/14.86 | x 7.49/5.83/3.74/0.57 | C 0.99/0.16/0.20/0.99 |
| 1783 | 2 | leaves | 0 | C 0.41/0.61/0.35/0.52 | eq unb 231.46/380.03 | C 0.41/1.01/0.22/0.95 |
| 1790 | 3 | waiting | 2 | unb 984.75/1058.57 | x 42.01/40.93/6.06/0.64 | C 0.97/0.12/0.96/0.35 |
| 1798 | 2 | hit | 012 | x 4.63/3.84/3.49/0.81 | C 1.65/0.27/1.06/0.46 | x 252.75/244.88/24.00/0.67 |
| 1799 | 3 | waiting | 2 | C 0.70/0.01/0.55/0.84 | unb 627.10/619.40 | x 100.74/100.42/55.15/0.71 |
| 1806 | 3 | leaves | 02 | x 2.70/1.88/1.19/0.86 | x 14.82/16.94/3.71/0.61 | C 0.40/0.14/0.35/0.97 |
| 1835 | 3 | waiting | 012 | C 0.63/0.16/0.52/0.92 | C 1.76/1.35/0.96/0.97 | unb 125.95/134.78 |
| 1852 | 3 | leaves | 01 | C 0.91/0.26/0.70/0.82 | C 1.65/1.36/1.02/0.96 | unb 85.78/84.00 |
| 1862 | 3 | hit | 01 | C 1.30/0.16/0.92/0.24 | x 4.44/4.64/2.98/0.88 | unb 44.53/44.33 |
| 1867 | 3 | waiting | 01 | C 1.32/0.99/1.00/0.94 | C 1.70/0.40/0.92/0.62 | x 11.80/10.87/2.69/0.72 |
| 1880 | 3 | hit | - | x 4.62/4.09/3.21/0.72 | unb 15.71/12.37 | C 1.75/0.28/1.04/0.24 |
| 1893 | 3 | hit | - | x 18.20/16.95/9.52/0.73 | x 28.20/28.15/23.74/0.42 | unb 1.21/0.02 |
| 1903 | 3 | leaves | 01 | C 0.99/0.06/0.94/0.40 | x 62.16/60.78/18.34/0.06 | unb 2292.48/2229.08 |
| 1916 | 2 | waiting | 0 | C 0.40/0.11/0.40/0.87 | unb 198.56/308.34 | x 61.57/71.72/3.58/0.81 |
| 1917 | 3 | hit | 012 | C 2.07/1.30/1.44/0.82 | eq unb 420.14/396.37 | C 2.07/0.82/1.45/0.40 |
| 1922 | 3 | waiting | 012 | x 4.48/4.50/2.45/0.85 | C 0.80/0.13/0.52/0.85 | x 20.22/18.22/5.17/0.66 |
| 1925 | 3 | leaves | 0 | C 4.21/3.74/4.02/0.38 | unb 0.94/0.20 | unb 24.41/21.99 |
| 1944 | 2 | leaves | 012 | x 24.98/24.62/20.88/0.96 | unb 190.85/145.39 | C 1.10/0.04/0.61/0.82 |
| 1947 | 3 | waiting | - | x 2.91/0.54/0.42/0.89 | x 4.95/5.24/4.74/0.78 | unb 25.75/22.01 |
| 1949 | 3 | leaves | 02 | C 0.44/0.06/0.32/0.96 | unb 258.09/259.85 | x 9.59/8.42/6.30/0.54 |
| 1951 | 3 | leaves | 012 | C 0.33/0.44/0.29/0.87 | C 0.70/1.19/0.32/0.92 | unb 40.19/64.00 |
| 1955 | 3 | waiting | 2 | unb 30.30/16.72 | C 1.85/1.05/0.58/0.50 | C 0.99/1.47/0.92/0.88 |
| 1965 | 3 | waiting | 2 | unb 7.36/5.10 | unb 1.95/0.56 | C 5.73/5.37/5.46/0.37 |
| 1967 | 3 | leaves | 012 | C 1.13/0.28/0.83/0.70 | C 5.41/4.59/3.09/0.34 | x 20.87/16.62/2.41/0.78 |
| 1987 | 2 | waiting | - | x 6.72/5.48/2.24/0.92 | unb 9.05/3.55 | x 3.42/2.95/3.37/0.89 |
| 1991 | 3 | waiting | 2 | x 80.24/68.76/4.95/0.36 | x 12.59/7.78/2.20/0.19 | C 0.63/0.26/0.61/0.92 |
| 1996 | 3 | waiting | 01 | C 0.41/0.10/0.38/0.94 | x 7.42/7.00/2.47/0.83 | unb 494.17/599.59 |

## Checks

```sh
uv run chemlean three_bodies/leaves/c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.chem.py
uv run chemlean --sorries three_bodies/leaves/c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.chem.py
```

Both print "not finished (15 theorems; resting 6 on sorry, 7 on assumptions)" after the table. The
six are the four joins and A1, A2, which use them. No theorem is false.
