# r2-g6-r-circular-below-threshold-obstruction

Serves node R (gap g6-r). Kind: impossibility, here **reduced**. Program:
`r2-g6-r-circular-below-threshold-obstruction.chem.py` (`uv run chemlean FILE` prints "not
finished", 26 theorems, 5 resting on sorry; `--sorries` lists five).

## Status

**Reduced. Neither (a) nor (b) is proved.** The question as posed is slightly mis-aimed: the
eccentricity exponent is not the real obstacle. What is shown:

1. Notes 132, 178, 182 do not extend as written (section 2). That much is exact.
2. The exponent is not what blocks the nearest tool. Note 130 already allows `e <= C R^(-1-eps)`,
   which contains `R^(-5/2)` and `R^(-3)`. What blocks every first-leg note is that a zero-speed
   departure has **bounded outer angular momentum, so the outer motion is radial** (section 3).
3. The corrected open statement is P (section 5): a first-leg test for radial outer motion with
   **no** eccentricity lower bound. It is the join of notes 130/181 and note 182, and it is not in
   the notes.
4. On a radial orbit the final step of the circular descent of note 129 degenerates (section 4).
   This is a reason the existing proof does not carry over. It is not a proof that P is false.
5. Even if P holds, the transfer gives `C = p + 4` (planar) or `p + 5` (space) with `p`
   ineffective, so there is no explicit loss in `C(H)`, and by
   `r2-g6-r-ch-exponent-chain` such a `C` exceeds `2H + 5`. The extension would have the same
   weak standing as the `e_inf > 0` case (section 6).
6. Option (b) in the strong form (an algebraic curve of true records) cannot be settled by
   necessary conditions. Section 7 says what can be said.

## Reading, joins, sources

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/README.md` | read |
| note 132, all | read |
| note 178, all | read |
| note 182, all | read |
| note 131, all | read |
| note 129, sections 1 to 7 (statement, sections 2 to 5, start of 7) | read. Section 7 is read only to its first rows. Not audited line by line. |
| note 130, all | read, not audited |
| notes 128, 126, 59, 74, 75, 180, 181 | statements and opening sections only (about 40 lines each) |
| notes 122, 125, 41 | **not read** here. Only as quoted in 129, 131, 132, 182, and in the sibling leaves |
| `r6-forced-eccentricity.md` | read in full |
| `r7-soft-exclusion-impossible.md` | read in full |
| `r2-hypotheses-at-later-crossings.md` | first 80 lines read |
| `r2-g6-r-ch-exponent-chain.md` | status and sections 0 to 1 read (45 lines) |
| `r2-g6-r-note179-sec5-...md`, `r2-g6-r-circular-sorry{A,B,C}-...md` | headers and status read |
| Any paper outside the repo | none read, none used |

Joins made by reading, checked by no program:

* J1. The statements of notes 129, 130, 181, 182 as I read them, in particular that the tilt
  conditions (1) of note 129 hold "for some beta > 0" with the proof taking `beta -> 0`.
* J2. The shape of (3), (4), (5) in note 129 sections 4 and 5, as quoted in section 4 below.
  I did not re-derive them.
* J3. The outer angular momentum of a zero-speed departure is bounded, so
  `|e x z|^2 = |H0|^2 / R` with `z = V/s`, `s = R^(-1/2)`. This is note 132 section 1, line (3)
  and the line after it, plus the definition of `z`. Bounded `|Y x V|` is stated there.
* J4. Note 41 gives `|e - e_inf| = O(R^(-3/2))` (quoted in 132 section 4 and 182 section 3).
  Named sorry `note_41_rate_for_e_inf_zero`.
* J5. r6's order `R^(-5/2)` and its coefficient rest on r6's sorries A, B (and C for equal masses).
  Nothing below uses more than their orders as upper bounds, except where it says so.
* J6. Float runs: none here.

## 1. The statement, and what is ill-posed in it

1. "Weaker bound `e >= R^(-5/2-eps)` for all large integer R" is not available as a hypothesis.
   In the circular limit `e(R) = C R^(-5/2) (1 + o(1))` only when `d != 0` (r6, conditional),
   and `e(R) = O(R^(-3))` at equal masses with no lower bound proved. At equal masses the
   oscillation (3.3) of r6 gives `e >= 1.5 mu3 (a/R)^3` (r6 section 6.1, planar), but that rests on
   sorry C of r6, which `r2-g6-r-circular-sorryC` reduces but does not close. So the weaker bound
   is a statement about the true orbit, not a free hypothesis. As a hypothesis it is fine; as a
   consequence it is conditional.
2. "Explicit loss in `C(H)`" is ill-posed. `C(H) = p(H) + 4` and `p` comes from a descent
   that gives no bound (note 125, quoted). See `r2-g6-r-ch-exponent-chain`.
3. "Zero-speed departures whose limit binary is circular" is two cases, planar and spatial.
   In space, circular also needs the tilt and polar data of section 3.
4. The orbit has a circular limit but `e(R) != 0` at every finite `R` (r6 section 6). So the
   hypothesis needed is a lower bound on `e(R)` or none at all. Section 5 chooses none.

## 2. The three notes, hypothesis by hypothesis (exact)

Write `s = R^(-1/2)`. A record has `e(R) = s^x` up to a constant. The program checks the
arithmetic of this table (section 1 of the program).

| Note | Needs | Circular limit gives | Verdict |
| --- | --- | --- | --- |
| 132, 178 | `e >= eta` fixed, i.e. `x = 0` | `x = 5/2` or `3`, in any case `x >= 3/2` | fails by exponent `>= 3/2` |
| 182 | `e >= R^(-1/2-delta)`, `0 < delta < 1/2` (it "may be taken smaller than 1/2") | `x = 5/2` or `3` | fails by `2 - delta > 3/2`, or `5/2 - delta > 2` |
| 182, via note 41 only | same | `x >= 3/2` (note 41, no r6) | fails by `1 - delta > 1/2` |
| 130 | inner error `<= C R^(-1-eps)` | `x >= 3/2` | **holds** for `eps <= 1/2` (and for `eps <= 3/2` with r6) |

So by exponent alone the circular limit is **inside** note 130's ceiling and below note 182's
floor. The two are the two ranges that note 181 joins, but note 181 joins them only for tilted
outer motion. Note 182 section 3, last paragraph, says only that "the new threshold still does not
cover that regime"; it does not mention note 130.

Check of what `H` means at a record. Note 182 section 3 uses `H >= m e - O(R^-2)`. With the
exactly parabolic outer orbit the true error is smaller (the outer energy is `O(R^-3)` plus the
angular term), but I do not need this: the table uses `e`.

## 3. Why note 130 does not simply apply: the outer orbit is radial

Hypothesis (1) of note 129 asks `|e x z|^2 >= R^(-beta)`, and `beta` is fixed and positive. The
proofs of notes 128, 129, 181 take `beta -> 0` along a diagonal sequence of failures (note 129
section 6, note 181 section 1). So the theorems say "there exists `beta > 0`". Note 128 says it in
those words ("there exist alpha > 0").

On a zero-speed departure `e x z = sqrt(R) (e x V) = H0 / sqrt(R)`, with `H0 = Y x V` bounded
(J3). So `|e x z|^2 = |H0|^2 / R`, and (1) needs `beta >= 1` (unless `H0 = 0`, when it fails
for every `beta`). Whether `beta >= 1` is allowed is **not** in the notes. This is the named sorry
`beta_may_be_taken_at_least_one_in_129_and_181`.

This is also why note 182 exists at all: it treats "the constant outer orbit is now radial,
`w^2 = 2K` at zero" (182 section 1). Its price is the lower bound `H >= s^(1+gamma)`.

Corrected picture of what is covered, for unequal masses, first leg, away from the pole:

| Outer motion | Inner `H` | Covered by |
| --- | --- | --- |
| non-radial, `\|e x z\|^2 >= R^-beta` small `beta`, tilted | any `H >= 0` | 129 (`H <= s^5`), 130 (`H <= s^(2+lambda)`), 181 (joined) |
| radial, bounded `H0`, `\|Proj e\| >= eta` | `H >= s^(1+gamma)` | 182 |
| radial, bounded `H0` | `0 <= H < s^(1+gamma)` | **nothing in the notes** |
| any, coplanar (note 129 section 6) | circular | **nothing** (note 129 says so) |
| any, equal masses, circular | circular | **nothing** (note 129 says so; 179 only for `H != 0`) |

Every zero-speed departure with a circular limit falls in the third, fifth or last row. That is
the true remainder of node R after `e_inf > 0`, and it is stated as P in section 5.

## 4. What breaks in note 129 on a radial orbit (exact, but about a quoted shape)

By J2, the circular descent ends with the order-`N` coefficient (4) of note 129:

    sum over sigma of (e.g_sigma) [ C_sigma / R^3 + D Y3^2 / R^5 ] (sigma T)  =  constant.   (5)

Here `C_sigma` is unknown (it can depend on `p`), and `D` is a fixed nonzero number exactly
when the masses are unequal: `D = 3 c alpha gamma (alpha^2 - gamma^2) / 4`. The contradiction is a
pole of order five at a simple zero of `R`, which the pole of order three cannot cancel. The proof
needs `Y3 / R` **not constant** in time along the outer parabola. Note 129 supplies this from
the tilt: the sum of squares of the projections of the third axis on the outer-plane basis is
`1 - (e x z)_3^2 / (e x z)^2`, nonzero.

**Proposition D (degeneracy).** On a radial outer orbit `Y = R e` with `e` constant,
`Y3^2 / R^5 = e3^2 / R^3`. It is the same function as `C_sigma / R^3`. So (5) is solvable with
unknowns `C_sigma + D e3^2`, and no contradiction arises at this order.

*Proof.* Substitute `Y3 = R e3`. ∎ (Trivial; the program shows it as the `x = 0` case.)

**Proposition D'.** On an outer Kepler parabola with semi-latus rectum `p` and orbital-plane
projection `n = (n1, n2)` of the inner normal, `R^3 Y3^2 / R^5 = (n2 sin x - n1 cos x)^2`
with `x = pi - f`, `x = sqrt(2p/R) (1 + O(p/R))`. Expanding,

    n1^2  -  2 n1 n2 x  +  (n2^2 - n1^2) x^2  +  (4/3) n1 n2 x^3 + ...

(checked exactly in the program for `n = (3/5, 4/5)`, coefficients through `x^3`). So the two pole
functions are independent only from relative order `x = s sqrt(2p)`, one power of `s` later, with
leading coefficient `-2 n1 n2 sqrt(2p)`, where `p = |H0|^2 / K`. The relation `x = sqrt(2p/R)` is
read from the sorry-B leaf (`pi - f = sqrt(2p/R)`), checked there as a leading term.

**Reading of D and D'.** To separate the functions on a bounded-angular-momentum departure one
must go one order beyond the end of note 129's descent, and at that order other multipoles
enter (the `L = p + 1` and `L = p + 3` rows, and first-order terms of the transverse velocity `d`
of note 182). I did not compute that order. Note 182 section 2 does the analogous count for
`H >= s^(1+gamma)`. The needed new count is for `H` of order `s^5` or smaller.

### Order bookkeeping (program section 2)

In note 182 the target degree is `b N_j + 3 nu` with `H ~ t^nu`, `s = t^b`. The H-dependent
competitors have degrees `3 nu`, `b + nu`, `2b + nu`, `b + 2nu`, `2b + 2nu`. For the forced
circular `H`: `nu = 5b` (unequal masses) or `6b` (equal). Then every listed degree is `>= 6b`
(checked on `nu = 5b, 6b, 7b, 10b`), with equality only for `b + nu` at `nu = 5b`. And
`3 nu >= 6b` as soon as `nu >= 2b`. So **for `H <= s^2` the cubic term that drives note 182 is
already at or beyond the last order that the circular descent reaches.** The target must switch
from "cubic in `H`" to "`H`-independent", which is note 129's regime. There `D Y3^2` degenerates
(Proposition D). Both descents fail to apply for radial motion at `s^2 >= H`, so the gap in the
table of section 3 is a gap in the methods and not only in the statements.

This is a **plausible reading**, not a theorem. The descents are hand arguments I did not audit.

### Equal masses (program section 4)

At equal masses `M_l = alpha(-gamma)^l + gamma alpha^l = 0` for odd `l` (checked exactly for
`l <= 13` and `101`). The source of the circular descent is the odd multipole `L = p` at frequency
`p`, with `M_p` divisible by `p` (Fermat; checked on `p <= 19` for `alpha = 1/4`). At equal masses
it vanishes, so the circular descent has no `H`-independent term at all, as note 129 section 6
states. Only terms linear in the eccentricity entries remain, which on the forced circle are of
order `s^5` or `s^6`, and the lowest one, `A_1` of note 130 section 3, sits at difference
`2 + x`: this is difference 7 or 8 when `x = 5` or 6 in `s`-units. That is beyond difference 6
where the descent closes. This agrees with the sorry-C leaf: at equal masses the mean of `E` is
zero beyond every finite order, so there is not even a secular `H`-source. **I did not prove that
the equal-mass circular descent fails.** The counting only shows that no known term supplies it.

## 5. The corrected statements

**P (radial circular first leg; open).** Unequal inner masses, compact family with spin slack, the
velocity box of note 125, polynomial input height, outer data with `|e x z|^2 = O(1/R)`, and (in
space) `|Proj e| >= eta` and `e3 != 0`. **No** lower bound on `H`. Then one fixed clock order
separates permanent fast escape from a turn and re-entry for all large `R`.

Equal masses: **P-eq**, the same with `alpha = gamma`. By section 4 P-eq has no available source
in the descent at `H = 0`, so it is the harder of the two, and may be false as a statement about
formal arcs.

**Theorem T (conditional, transfer).** Assume P (planar: also its planar form, which the notes
exclude by section 6 of note 129, so P in the plane is a stronger assumption than P in space).
Then for every zero-speed departure with `e_inf = 0`, away from the pole, and every `D, H`, there
are `C` and `R0` such that for integer `R >= R0` (also real algebraic `R`), the record
has maximum-norm distance `> R^(-C)` from every real algebraic tuple of entry degrees `<= D` and
heights `<= R^H`. Here `C > p + 3` (planar), `C > p + 4` (space), `p` the order of P.

*Proof (sketch, by reading).* The proof of note 132 section 3 with P in place of the eccentric
theorem. Where note 132 used the eccentricity hypothesis (2) to get the first-leg family, P needs
none. What is still needed and not shown: (i) the spin slack for the reconstructed data, which
`r2-g6-r-spin-slack-one-sided-leg` closes in the proved-conditional form; (ii) the passage from
rational to bounded-degree algebraic inputs, which the descent needs
(`r2-g6-r-note179-sec5-...` section 5, by hand, modulo note 123, unread); (iii) the algebraic
degree of `e` itself, which is `<= 2` over the mass field because `e^2 = C^2 R^-5` is rational
(program section 5; this is only a remark, not a step). ∎ (conditional on P, (i), (ii))

No explicit loss: `C = p + 4` and `p` is existential. No claim of the form `C(H) <= alpha H + beta`.

## 6. Even a full extension would not close R

By `r2-g6-r-ch-exponent-chain` (its status line and section 1, read), `C(H) > 2H + 5`, so the
exclusion distance `R^(-C)` is smaller than the distance `R^(-H)` that rational grids already
reach. So the obstruction never contradicts the existence of algebraic records at height
`R^H`; it only forbids the very close ones. This holds for the `e_inf > 0` case and would hold
equally for the circular one. So the question "can the obstruction be extended" has weak
consequences either way. This is a reading of that leaf's status, not a re-derivation.

By `r7`, nullness cannot exclude rational starts either. So the circular limit, which is
codimension two among departures if the departure map is a submersion (r6, not shown), is not
removed by measure. Only arithmetic can remove it, and arithmetic is what this lemma asks about.

## 7. What can be said for option (b)

Option (b) asked for an algebraic curve of records with `e(R) = C R^(-5/2)` consistent with all
the necessary conditions. I cannot exhibit a curve of **true** records, and cannot decide that one
exists. What is true:

* **Necessary conditions are open or low-codimension.** Those used in note 132 section 1 to 3
  (negative energy, the signed `L`, the floor, spin slack, positive radicand `V1^2 >= K/R`) are
  open conditions on `X` at fixed `R`. They hold at the true record with slack. The prescription
  `e = C R^(-5/2)` is one more real equation. So the necessary conditions do not forbid algebraic
  `X'` with these properties; there are rational ones of height `R^(O(1))` by density.
* **That is not the question.** The obstruction concerns `X'` within `R^(-C)` of the *true*
  record, which lies on the exact parabolic locus (a hypersurface in `X`, "Delta = 0" of
  `p2-equality-is-stable-manifold`). Whether that locus carries algebraic points near the true
  record is an arithmetic statement about it, not a consequence of the necessary conditions.
  Hence **no obstruction can follow from the necessary conditions alone**, in the circular
  case or any other. It must come from a nonvanishing statement of the form of P.
* **The exact locus is transcendental in general.** Sitnikov-type exact orbits (equal masses,
  polar, `e = 0` identically) have parabolic data on a curve defined by a transcendental
  equation; polar starts belong to subtree H, which I do not treat. I give this only as the reason
  I do not expect a free algebraic curve, not as a proof.

So (b) in its literal form is "not decidable by these methods": the methods supply an obstruction
exactly when a descent like P exists, and nothing else. This is the status of the question.

## 8. What is shown, and what is not

Shown exactly by the program: the exponent table (section 1 of the program); the order
bookkeeping of section 4 (program section 2); Propositions D and D' to order `x^3`
(program section 3); the odd-moment vanishing and the sampled Fermat divisibility (program
section 4); the sample values of `C^2` and the rationality of `e^2` (program section 5).

Shown by hand here: the case table of section 3, Theorem T as a conditional.

Not shown (named sorries; `--sorries` lists five):

* `radial_circular_first_leg`: statement P. **The open core.**
* `note_41_rate_for_e_inf_zero`: note 41 quoted, not read.
* `beta_may_be_taken_at_least_one_in_129_and_181`: whether the tilt exponent in 129/181 may be
  `1` or more. If yes, tilted non-radial departures with a circular limit would be covered after
  the transfer, but the departure is radial by J3, so the case would still not apply unless
  `H0 != 0` and the tilt condition holds; in that sub-case the transfer would give the extension.
  This is a smaller precise sub-statement.
* `transfer_of_the_first_leg_statement_to_records`: the steps of Theorem T.
* `clock_order_is_existential`: no explicit loss.

## 9. Strictly smaller statements left

1. **P** and **P-eq** (section 5). The next count is the order after the end of note 129's
   descent on a radial orbit, including the transverse term `d` of note 182.
2. **Beta.** In notes 129 and 181, is `beta >= 1` allowed? If yes, the tilted spatial departures with
   `H0 != 0` and `H_inf` not parallel to the inner normal are covered by Theorem T with no new
   descent. This needs `beta` to be tracked through the diagonal argument, which I did not do.
3. **Transfer.** The algebraic-degree extension of the descent for notes 129/130 (the sibling leaf
   did it for 125/126/177/179 only).
4. **Planar circular.** Note 129 section 6 states coplanar circular launches are not covered. A
   planar P needs a different source than `D Y3^2 / R^5`, which is zero in the plane
   (`Y3 = 0`); only the unknown `C_sigma / R^3` remains at that order.
5. **Whether any of this matters.** Section 6: with `C(H) > 2H + 5`, an extension does not
   contradict grid approximations.

The hand statement that the exponent `R^(-5/2)` is "below the threshold of 182" is true and
exact. The corrected statement is that it is the radial outer motion, not the exponent, that no
first-leg note covers.
