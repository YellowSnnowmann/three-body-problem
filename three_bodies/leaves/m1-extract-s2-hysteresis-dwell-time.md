# m1-extract-s2-hysteresis-dwell-time: mechanical micro-ledger for child s2-hysteresis-dwell-time under parent S2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for the child
`s2-hysteresis-dwell-time` (the leaf [`s2-hysteresis-dwell-time`](s2-hysteresis-dwell-time.md)
and its program `s2-hysteresis-dwell-time.chem.py`) under parent `S2` of
[`LEAF_B.md`](../../LEAF_B.md). It is read-only: no existing leaf, program or ledger is edited,
and no proof program is written. It splits the child's remaining claim into one-step obligations,
returns only the ones that are self-contained elementary implications current chemlean can check,
and lists every excluded piece with its reason. Nothing here closes `S2`, `M2` or the child, and
no row is a self-declared strict closure. The child stays non-strict.

## Sources, and what is joined by reading

Read in full for this extract:

- `three_bodies/leaves/s2-hysteresis-dwell-time.md` (167 lines) and
  `three_bodies/leaves/s2-hysteresis-dwell-time.chem.py` (35 lines, three theorems).
- `LEAF_B.md`: the tree line for `S2`, the `S2` row, the `M2` row, and the checks section.
- `three_bodies/leaves/m1-micro-inventory.md`: the `S2` child table and the row naming this child
  (`S2 leaf; non-strict`).
- The `S2` portion of `three_bodies/leaves/m1-extract-s.md` (rows S-30 to S-37 and drops D9,
  D17, D18), the sibling ledger for parent `S`, to avoid contradicting it and to reuse its
  already-dropped analytic steps. That ledger keeps the dwell arithmetic as S-36 with the
  mean-value output as an explicit hypothesis.

Not read, and nothing below rests on them: `three_bodies/notes/107-b-handover-gate.md` and notes
92, 93, 94. The child reports note 107 read in full; this extract does not re-read it. Its use in
the child is join J2, a cited source and read-only join, and is dropped in full (HD-06, HD-18).
No outside paper was read. No float run is used; neither the child nor this ledger states a
numerical result.

Joins made by reading, checked by no program:

- **JE-1.** That the child's remaining claim is exactly (i) the dwell bound, (ii) the count and
  local finiteness, and (iii) the band membership at a change, with the three corrections in
  section 1 of the child. Read from the child's sections 1, 3, 4 and 5; no program checks the
  reading.
- **JE-2.** That each eligible row below is a mechanical part of a named proof step, and that the
  rows together cover the algebra of those steps. The mapping proof-step to row is by reading;
  chemlean will check each row, not this mapping.
- **JE-3.** That `S = m1 m2 + m1 m3 + m2 m3` and the least reduced mass `mu_min` are the
  constants in `V^2 = 2S/(d mu_min)`, and that this is the child's correction 1. Read from the
  child's section 1.
- **JE-4.** That "two distinct pairs share exactly one body" is the shared body `i` used in the
  band statement. The finite fact is HS-25; its use against note 107 is dropped (HD-06).

## 1. The exact remaining claim

The child proves the following under the section-2 hypotheses: three bodies, masses
`m1, m2, m3 > 0`, `G = 1`, a solution on `[0, T]` (`T` may be infinity) with energy `E < 0` in the
centre-of-mass frame, gaps `g12, g13, g23 >= d > 0` on `[0, T]`, and a fixed `h > 1`. With
`gmin(t) = min(g12, g13, g23)(t)` and `V^2 = 2S/(d mu_min)`, `S = m1m2 + m1m3 + m2m3`,
`mu_min` the least pair reduced mass:

- **(i)** for consecutive changes `t1 < t2`, `t2 - t1 >= tau_h = (h-1)d/(2V)`.
- **(ii)** for changes at `t_1 < ... < t_N` in `[0, T]`, `N <= 1 + T/tau_h = 1 + 2VT/((h-1)d)`;
  for `T = infinity` the change times are strictly increasing, tend to infinity, and every
  compact interval meets finitely many of them.
- **(iii)** at every change at `t1 > 0`, `max(g_P, g_Q) = h min(g_P, g_Q)` with the third gap at
  least the minimum; at `t = 0` only `g_P0 >= h gmin` is known, so (iii) is not claimed there.

The child's corrections are part of the claim: (0) (iii) only for `t1 > 0`; (1) the speed constant
is `V^2 = 2S/(d mu_min)` with no maximum of `A, B`; (2) the rule must switch to a minimizing pair.
The claim is a calculus statement. Its mechanical residue is the finite algebra and order below.

## 2. Case coverage

Every case of the claim is either assigned eligible rows or entered in the dropped list. No case is
omitted.

| case | exact case | rows | disposition |
| --- | --- | --- | --- |
| C1 | two consecutive changes at `0 < t1 < t2` | HS-11 to HS-20 | dwell arithmetic kept; the mean-value step that supplies its increment hypothesis is dropped (HD-03) |
| C2 | the first change is at `t1 = 0`, next at `t2 > 0` | HS-11, HS-14 to HS-20 | Step 4 needs only `g_Q(0) = gmin(0) <= g_X(0)`, true at a 0-change (HS-16); dwell applies from 0 |
| C3 | at `t2` the minimizing pair `X` is the old pair `P` | HS-14 to HS-19 | same rows; `X = P` is allowed |
| C4 | at `t2` `X` is the third pair | HS-14 to HS-19, HS-24 | same rows; the third gap is `>=` the minimum |
| C5 | the shared body `i` in {1,2,3} | HS-25 | finite pair-sharing only; the note-107 use is dropped (HD-06) |
| C6 | finite `T`, finitely many changes `t_1 < ... < t_N` | HS-21, HS-22 | telescoping and count kept |
| C7 | `N = 0` or `N = 1` changes | HS-22 | count is vacuous or `N <= 1`; no separate obligation |
| C8 | `T = infinity`, possibly infinitely many changes | HS-22 on each `[0, T']` | the passage to the infinite sequence and local finiteness is dropped (HD-05) |
| C9 | a change at `t = 0` with `g_P0 > h gmin` | HS-13 | shows the state can lie outside the band edge; (iii) is not claimed |
| C10 | a change at `t = 0` with `g_P0 = h gmin` | HS-23 | the equality holds algebraically; (iii) is still not claimed at 0 |
| C11 | any `h > 1` | HS-12, HS-15, HS-19, HS-20, HS-23 | all rows use only `h - 1 > 0`; `h = 1` is outside the rule (HD-07) |
| C12 | equal or arbitrary positive masses | HS-01 to HS-09 | rows are symbolic in the masses; no mass case split |
| C13 | two pairs qualify at a change | HS-11, HS-12, HS-24 | the chosen `Q` is minimizing; the tie-break rule itself is dropped (HD-07) |
| C14 | no change at `t = 0` because `g_P0 < h gmin` | - | definitional; the first change is then C1 (HD-17) |

Parts of the claim map as: (i) C1, C2; (ii) C6, C7, C8; (iii) C1, C2, C5, C9, C10, C13.

## 3. Eligibility rule used

A row is eligible only if it is one self-contained implication whose antecedents are exact scalar
or geometric hypotheses and whose single step is finite algebra, order, substitution, or finite
case/quotient reasoning that current chemlean can check. No row uses `A06` (the definite integral
and FTC2), `A15` (symbolic trigonometry), wave-integral composition, a cited mathematical source,
an unproved read-only join, external analysis, or numerical evidence. A desired conclusion is
never placed among a row's hypotheses: the mean-value increment bound, the gap-rate bounds and the
telescoped sum are used only as scalar hypotheses of arithmetic rows, and the rows conclude the
dwell time, the count or the band equality. Rows HS-10, HS-18 and HS-19 are explicitly conditional
on outputs of dropped analytic steps; they do not prove those steps.

## 4. Eligible obligations

**Notation.** `m1, m2, m3 > 0`; `G = 1`; pairs are `12, 13, 23`; `g_ab = |x_a - x_b|`;
`u_a = v_a - v_cm`; `T = (1/2)(m1|u1|^2 + m2|u2|^2 + m3|u3|^2)`;
`U = m1 m2/g12 + m1 m3/g13 + m2 m3/g23`; `E = T - U < 0`;
`S = m1 m2 + m1 m3 + m2 m3`; `mu_ab = m_a m_b/(m_a + m_b)`;
`mu_min = min(mu_12, mu_13, mu_23)`; `h > 1`; `d > 0`; `g_ab >= d`; `V^2 = 2S/(d mu_min)`.
Rows are in dependency order. "Route" names the existing chemlean construct or the child's existing
theorem; no new or lax rule is proposed.

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| HS-01 | reals `m_a, m_b, u_a, u_b` (one coordinate) | `(m_a+m_b)(m_a u_a^2+m_b u_b^2) = m_a m_b (u_a-u_b)^2 + (m_a u_a+m_b u_b)^2` | expand both sides and collect like monomials | `show`; existing `the_pair_kinetic_energy_splits_with_the_reduced_mass` |
| HS-02 | vectors `u_a, u_b` in `R^n`; HS-01 holds in each coordinate | `(m_a+m_b)(m_a|u_a|^2+m_b|u_b|^2) = m_a m_b|u_a-u_b|^2 + |m_a u_a+m_b u_b|^2` | sum HS-01 over the coordinates and use `|u|^2 = sum_i u_i^2` | `show` by component expansion |
| HS-03 | `m_a, m_b > 0`; `mu_ab = m_a m_b/(m_a+m_b)` | `m_a|u_a|^2 + m_b|u_b|^2 >= mu_ab |u_a-u_b|^2` | divide HS-02 by `m_a+m_b > 0`; the remaining term `|m_a u_a+m_b u_b|^2/(m_a+m_b)` is a square, hence `>= 0` | `show` with `given(m_a>0, m_b>0)` |
| HS-04 | `T` as in the notation; HS-03 for the pair `(a,b)`; the third body's kinetic term `>= 0` | `T >= (1/2) mu_ab |u_a-u_b|^2` | split `T` into the pair half plus the third half; apply HS-03 to the pair half and `>= 0` to the third | `show` + order |
| HS-05 | `E = T - U`; `E < 0` | `T < U` | add `U` to both sides of `T - U < 0` | `show` |
| HS-06 | `m1,m2,m3 > 0`; `d > 0`; `g12,g13,g23 >= d`; `U, S` as in the notation | `U <= S/d` | each `1/g_ab <= 1/d` (positive denominators, `g_ab >= d`); multiply by `m_a m_b > 0` and add the three | `show` with `given(g_ab >= d, d > 0)`; order/quotient |
| HS-07 | HS-04 pair bound; HS-05; HS-06; `mu_ab > 0` | `|u_a-u_b|^2 <= 2S/(d mu_ab)` | `(mu_ab/2)|u_a-u_b|^2 <= T < U <= S/d`; multiply by `2/mu_ab > 0` | `show`; order/quotient |
| HS-08 | `mu_12, mu_13, mu_23 > 0`; `mu_min` is the least of the three | `mu_min > 0` and `mu_min <= mu_ab` for each pair `ab` | three cases, one per least reduced mass; positivity and the comparison hold in each | finite three-case check (`mu_min` as `-max(-mu_12,-mu_13,-mu_23)`); no symbolic `min` rule assumed |
| HS-09 | HS-07 for pair `ab`; HS-08; `S > 0`; `d > 0`; `V^2 = 2S/(d mu_min)` | `|u_a-u_b|^2 <= V^2` and `V > 0` | `mu_ab >= mu_min > 0` gives `2S/(d mu_ab) <= 2S/(d mu_min)`; transitivity; the quotient is positive | `show`; order/quotient |
| HS-10 | `x, v` in `R^n` | `(x.v)^2 <= (x.x)(v.v)` | the Lagrange identity in `R^3` (and the sum of squares in `R^n`) writes `(x.x)(v.v)-(x.v)^2` as a sum of squares, hence `>= 0` | `show`; completing the square. Support only: no derivative is asserted; its use is dropped (HD-01) |
| HS-11 | `gmin = min(g12,g13,g23)` | `gmin <= g_X` for each `X` in `{12,13,23}` | three cases, one per minimizing gap | finite three-case check; no symbolic `min` rule assumed |
| HS-12 | `t1 > 0`; `P, Q` distinct pairs; `g_P(t1) = h g_Q(t1)`; `g_Q(t1) = gmin(t1)`; `h > 1`; `g_Q(t1) > 0` | `g_P(t1) = h gmin(t1)` and `g_Q(t1) < h gmin(t1)` | substitute `gmin = g_Q`; `h g_Q - g_Q = (h-1) g_Q > 0` | `show` + order |
| HS-13 | `t = 0`; `gmin(0) = g_Q0(0)`; `g_P0(0) > h g_Q0(0)`; `h > 1`; `g_Q0(0) > 0` | `max(g_P0, gmin) > h min(g_P0, gmin)` | `g_P0 > h g_Q0 > g_Q0`, so `max = g_P0` and `min = g_Q0`; the strict inequality is the conclusion | `show` with `max` + order |
| HS-14 | `f(t) = g_Q(t) - g_X(t)`; `g_Q(t2) = h g_X(t2)` | `f(t2) = (h-1) g_X(t2)` | substitute `g_Q(t2)` and collect | `show`; existing `the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap` |
| HS-15 | HS-14; `g_X(t2) >= d`; `h > 1` | `f(t2) >= (h-1)d` | multiply `g_X(t2) >= d` by `h-1 > 0`; substitute HS-14 | `show`; order |
| HS-16 | `f(t1) = g_Q(t1) - g_X(t1)`; `g_Q(t1) <= g_X(t1)` | `f(t1) <= 0` | subtract `g_X(t1)` from both sides | `show` |
| HS-17 | HS-15; HS-16 | `f(t2) - f(t1) >= (h-1)d` | subtract `f(t1) <= 0` from `f(t2) >= (h-1)d` | `show`; order |
| HS-18 | `f' = g_Q' - g_X'`; `|g_Q'| <= V`; `|g_X'| <= V` | `|f'| <= 2V` | `|a-b| <= |a|+|b|`, then add the two bounds | `show`; conditional on the rate bounds, which are dropped (HD-01) |
| HS-19 | `h > 1`; `d > 0`; `V > 0`; `t1 < t2`; `f(t1) <= 0`; `f(t2) >= (h-1)d`; `f(t2)-f(t1) <= 2V(t2-t1)` | `t2 - t1 >= (h-1)d/(2V)` | `(h-1)d <= f(t2)-f(t1) <= 2V(t2-t1)`; divide by `2V > 0` | `show`; order/quotient. Conditional on the increment bound, which is dropped (HD-03) |
| HS-20 | `h > 1`; `d > 0`; `V > 0`; `tau = (h-1)d/(2V)` | `tau > 0` and `tau * (2V) = (h-1)d` | positive quotient; multiply out | `show`; existing `the_dwell_time_is_the_gap_change_over_twice_the_speed` |
| HS-21 | `N >= 1` integer; reals `z_1 <= ... <= z_N`; `z_{j+1}-z_j >= tau > 0` for `j = 1,...,N-1` | `z_N >= z_1 + (N-1) tau` | induction on `N`: each step adds one gap bound | `repeats` |
| HS-22 | `tau > 0`; `z_1 >= 0`; `z_N >= z_1+(N-1)tau`; `z_N <= T`; `N >= 1` | `N <= 1 + T/tau` | `(N-1)tau <= z_N - z_1 <= z_N <= T`; divide by `tau > 0`; add 1 | `show`; order/quotient |
| HS-23 | `g_P, g_Q > 0`; `g_P = h g_Q`; `h > 1` | `max(g_P,g_Q) = h min(g_P,g_Q)` | `g_P > g_Q`, so `max = g_P` and `min = g_Q`; substitute `g_P = h g_Q` | `show` with `max` + order |
| HS-24 | `gmin = min(g12,g13,g23)`; `gmin = g_Q`; `g_R` the remaining gap | `g_R >= gmin` | HS-11 with `X = R` | `show`; order |
| HS-25 | `P, Q` distinct pairs from `{12,13,23}` | `P` and `Q` share exactly one body | enumerate the three unordered pairs; each pair of distinct pairs meets in exactly one index | finite three-case check |

## 5. What the rows give, and what they do not

- **Dwell (i).** HS-01 to HS-09 give the speed bound `V` and its positivity; HS-11 to HS-20 give
  the gap-difference bookkeeping and the arithmetic `(h-1)d <= 2V(t2-t1)`. The rows do not supply
  the two analytic inputs: the gap-rate bound `|g'| <= V` (HD-01) and the mean-value increment
  `f(t2)-f(t1) <= 2V(t2-t1)` (HD-03). With both dropped, HS-19 is conditional.
- **Count (ii).** HS-21 and HS-22 give the finite-window count from separated change times. The
  strict increase of the change times, their existence, and the passage to `T = infinity` are
  dropped (HD-04, HD-05).
- **Band (iii).** HS-12, HS-23, HS-24 and HS-25 give the algebraic band equality at `t1 > 0`, the
  third-gap order, and the shared body. The statement that this is the hypothesis of note 107
  section 1 is join J2 and is dropped (HD-06).

The desired conclusions are never hypotheses: HS-19 assumes the MVT increment, not the dwell
bound; HS-18 assumes rate bounds, not `|f'| <= 2V`; HS-22 assumes the telescoped inequality, not
the count. No row weakens a bound or widens a hypothesis.

## 6. DROPPED (ineligible), with the exact reason

- **HD-01. The gap Lipschitz bound.** `g = |x_a-x_b|` is `C^1` with `g' = (x_a-x_b).(v_a-v_b)/g`,
  and `|g'| <= |v_a-v_b| <= V`. Ineligible: external analysis (differentiation of the norm and
  the chain rule). HS-10 keeps only the algebraic Cauchy-Schwarz/Lagrange core; the derivative
  identity and the rate bound are not proved here. This is the same drop as D9 of
  `m1-extract-s.md`.
- **HD-02. The second-derivative bound `|g''| <= C2`.** Ineligible: external analysis and the
  force law; the child marks it unused, and no row uses it.
- **HD-03. The mean-value step `f(t2)-f(t1) <= 2V(t2-t1)` from `|f'| <= 2V`.** Ineligible: the
  mean value theorem / FTC2, an `A06`-class analytic rule, and external analysis. HS-19 takes the
  increment bound as an explicit scalar hypothesis only. This is D9 of `m1-extract-s.md`.
- **HD-04. Well-posedness of the switch.** Right-neighbourhood continuity of `g_Q - h gmin`, the
  closedness of `{t >= t1 : g_Q(t) >= h gmin(t)}`, the existence of its first point `t2`, the
  strictness `t2 > t1`, and the intermediate-value equality `g_Q(t2) = h gmin(t2)`. Ineligible:
  continuity and the intermediate value theorem, external analysis.
- **HD-05. The infinite compact tail.** For `T = infinity`, that the change times are strictly
  increasing, tend to infinity, and every `[0, T']` meets at most `1 + T'/tau` of them. The finite
  count is HS-22; the passage from finite windows to the infinite sequence and local finiteness is
  an external compactness/sequence argument. Ineligible: external analysis.
- **HD-06. The note-107 band join (child's J2).** That the band equality at a change satisfies the
  hypothesis of note 107 section 1, with `K = 2WML^2`, and that note 107 section 2 gives
  `E_jk < -eta W`. Ineligible: a cited source and an unproved read-only join; note 107 was not
  read for this extract.
- **HD-07. The hysteresis rule and its tie-break.** The definition of a state, the choice of the
  first crossing time, the switch-to-the-smallest-gap convention when two pairs qualify, "abandon
  only when another gap is smaller by the factor `h`", and the band `[1/h, h]` restatement.
  Structural/definitional, not a mathematical obligation; only the algebraic consequences
  (HS-11, HS-12, HS-23, HS-24) are retained. The `h = 1` case is outside the rule.
- **HD-08. The sharpness claim.** "The dwell time `(h-1)d/(2V)` is sharp for this method; it is a
  lower bound, not the true minimum." Ineligible: an unproved meta-claim about the method; no
  elementary implication and no proof in the child.
- **HD-09. The no-hysteresis counterexample (child's section 6).** `f(t) = a cos(w t)` has zeros
  `pi/w` apart with `a w^2 <= C2`, so a bounded second derivative gives no separation.
  Ineligible: A15-class symbolic trigonometry and external analysis; a remark, not part of the
  lemma.
- **HD-10. Real-analytic finiteness.** "For an actual orbit the gaps are real-analytic, so on
  `[0, T]` the zeros of `g_P - g_Q` are finite unless the two are identical on an interval."
  Ineligible: a cited/standard analytic fact, external analysis; not part of the lemma.
- **HD-11. Existence of an actual orbit realizing such a function with gaps `>= d`.** The child
  explicitly does not show it. Ineligible: an open dynamical statement, not finite algebra.
- **HD-12. The `S2`/`M2` parent use and the Jacobi-variable transfer.** "This is the statement `S2`
  and `M2` need" and the transfer using the new Jacobi variables. Ineligible: parent assembly and
  a read-only join to another child; not this child's arithmetic.
- **HD-13. The note-107 notation reconciliation.** `S = A + B`, so "`A_max, B_max` is just `S`",
  and the correction that no maximum is needed. Read from note 107's notation; no row rests on it.
  Ineligible as a cited-source statement; the arithmetic `S = m1m2+m1m3+m2m3` is a definition.
- **HD-14. Numerical or float evidence.** The child uses no float run. Any grid or sample check of
  the dwell bound is evidence only and not a proof. Excluded as numerical evidence.
- **HD-15. Any route through `A06`, `A15` or wave-integral composition.** No eligible row uses a
  definite integral, an antiderivative, a trigonometric parametrisation or an averaged/wave
  integral. HD-03 is exactly the `A06`-dependent step; HD-09 is the `A15`-dependent remark.
- **HD-16. The physical derivation of `E = T - U` and the potential.** That kinetic energy in the
  centre-of-mass frame is `sum m_a|u_a|^2/2`, that `U` is the gravitational potential, and that
  `G = 1` are the setting's model assumptions. Ineligible as a derivation/read join; the rows take
  the definitions of `T`, `U`, `E < 0` and `g_ab >= d` as hypotheses.
- **HD-17. The `t = 0` bookkeeping.** The initial pair is arbitrary; a change at `t = 0` counts as
  a change; if `g_P0 < h gmin` there is no change at 0. Definitional/structural; HS-13 keeps only
  the order consequence that a strict overshoot lies outside the band.
- **HD-18. The `y < t` contradiction read from note 107.** "If (1) holds for the shared body `i`
  with some `t < 1`, then `y < t < 1` contradicts `y >= 1`, so no change through that body."
  Ineligible: read from note 107 (same source join as HD-06); the child marks it not needed.
- **HD-19. Continuity and attainment of `gmin`.** That `gmin` is continuous, and that a minimizing
  pair is attained at every time. Finite attainment of the minimum of three values is HS-11;
  continuity is external analysis and is dropped.

## 7. What this does not close

No row here proves the child. The blocking pieces are exactly HD-01 (gap Lipschitz), HD-03 (mean
value increment), HD-04 (intervallic well-posedness) and HD-05 (infinite tail); (iii) additionally
needs HD-06 (note 107). The eligible rows are the finite algebra and order that any future proof
must contain, not the calculus that surrounds them. The child remains non-strict under `S2`, and
`S2` remains blocked. No strict closure is declared.
