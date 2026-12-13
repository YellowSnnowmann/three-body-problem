# r2-g6a-constants-rational-check

Status: proved for the arithmetic; the derivations behind it are not re-proved here.

## Joins by reading, and sources

- Source: note 89 sections 2, 3, 4, 5 (three_bodies/notes/89-b-binary-clock.md). Read in full.
- J1. The derivations of note 89 are not checked here: |T| <= lambda r, rho' = -2 u.T,
  |s'| <= lambda r^2, the b' formula, the circle identity, the clock formulas. Only the
  numbers they feed into constants are checked.
- J2. pi < 3.1416 is classical and quoted, not proved here. The check also passes with
  pi < 22/7 (Archimedes), so nothing hangs on the fourth decimal.
- J3. That each inequality below is the one the sentence of note 89 needs is read by hand
  (the "Reading" column).
- No float is used in the proof. A small float run was used once as a sanity look only.
- Program: r2-g6a-constants-rational-check.chem.py. `chemlean` says ok (14 theorems).
  `--sorries` lists none. "Resting on 2 assumptions" are the two theorems with `given`
  (r > 0, rho > 0; a > 0, R > 0), which are the stated hypotheses. A negative control
  (changing 157 to 156) was rejected, so the checker does look at these constants.

## Setting

lambda <= 1/1000, |rho - 1| <= 15/1000 (so .985 <= rho <= 1.015), d <= 1/2.

## Results

Every claim of the task holds, with the constants as written in note 89.

| Claim | Exact check | Reading |
|---|---|---|
| r <= 2/rho < 2.04 | 2 < 2.04 * .985 (2.04*.985 = 2.0094) | note 89 s.2 |
| r\|u\| <= 1/sqrt(rho) | rho(2r - rho r^2) = 1 - (1 - rho r)^2 <= 1, proved for all r, rho > 0 | max of 2r - rho r^2 |
| 1/sqrt(rho) < 1.008 | 1 < 1.008^2 * .985 (= 1.00086...) | s.2 |
| \|rho'\| <= 2.016 lambda | 2 * 1.008 = 2.016 | rho' = -2 u.T, \|T\| <= lambda r |
| 7 * 2.016 < 15 | 14.112 < 15 | keeps \|rho-1\| < 15 lambda to time 7 |
| 7 r^2 < 29 | 7 * 4 < 29 * .985^2 (28.859... < 29) | s.2, \|s - s0\| <= 29 lambda |
| 15*2.04 + 2.04^3 < 39.2 | = 39.089664 < 39.2 | s.4 |
| same < 157/4 | 39.089664 < 39.25 | s.4 |
| 4 * 39.2 < 157 | 156.8 < 157 | s.4, so the two forms agree |
| 2 pi (1 + 39.2 lambda) < 7 | 2*3.1416*1.0392 = 6.5295 < 7; also with 22/7: 6.5316.. < 7 | s.4 |

So 39.09... < 39.2 is true, and 39.2 < 157/4 is true. None fails and none needs a
different constant.

## Extra checks that note 89 states without arithmetic

These sit in the same chain and were checked too.

- Section 3, the 14 lambda bound. With l = sqrt(rho) <= 1.0075 (1.0075^2 >= 1.015) and
  sqrt(.985) >= .9924: |l'| <= 2.016 lambda/(2*.9924) = 1.0157 lambda. Then
  a = |l'||y| + l|B| <= 5.24 lambda (the exact value is about 5.18 lambda) and
  b = |rho'| r <= 4.12 lambda (about 4.093 lambda). And 5.24^2 + 4.12^2 = 44.43 < 47.06 =
  (14 * .49)^2. True.
- e > .49: e > 1 - rho d >= 1 - 1.015/2 = .4925. True. (Needs d <= 1/2, as stated in (2).)
- The clock denominator: rho^(3/2) - 14 lambda rho r >= .968 - .028 = .94, using
  .985^3 >= .968^2 and rho r <= 2. True.
- One turn: 4 * 29 lambda = .116 (the integral of 29 lambda |cos| over 2 pi is 4*29 lambda),
  and (2 pi + .116)/.94 < 7 since 6.3992 < 6.58. True.
- Section 5 scaling: with D = R/(2a), lambda = 2 gamma/D^3 = 16 gamma a^3/R^3 (proved
  symbolically), 157 * 16 = 2512, and 2 * 2512 = 5024. So the constants 2512 and 5024 in
  h14 and h311 are exactly 157*16 and 157*32. True.

## What is not claimed

- Whether the quantity a, b, y, B is bounded as note 89 says (J1).
- Whether 157 is the best constant. It is only a valid one.
- One wording point, not an error: "r|u| <= 1/l < 1.008" uses the lower end rho >= .985 for
  the second step and the identity r^2|u|^2 = 2r - rho r^2 for the first. Both hold on the
  stated range. The note's "Here rho r <= 2" follows from r <= 2/rho.

## Verdict

Proved (arithmetic). The chain of constants in note 89 s.2-5 has no failing inequality.
The 2512 = 157 * 16 in h14 and h311 is correct given note 89 (3) as written.
