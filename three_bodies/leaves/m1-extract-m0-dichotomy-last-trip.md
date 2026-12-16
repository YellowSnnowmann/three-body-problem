# m1-extract-m0-dichotomy-last-trip: mechanical micro-ledger for child m0-dichotomy-last-trip under M0

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m0-dichotomy-last-trip` of parent `M0` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this
file is new, no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current totum could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes `m0-dichotomy-last-trip`, `M0`,
`M`, `B`, `S2` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

`LEAF_B.md` row `M0` (read): **"No subsequent passage beyond S₁. Prove confinement for all later
times and still prove S2. Silence from an event search does not prove this case."**

The child leaf [`m0-dichotomy-last-trip.md`](m0-dichotomy-last-trip.md) (read in full) reduces the
dichotomy part of that to a trichotomy in three cases and a conditional confinement. Its exact
remaining claim, in its own notation:

> `E < 0`; `NOHIT(d)` on `[0, infinity)`; `S1` fixed as in `fact_what_is_left`; `U = {t >= 0 :
> R(t) > S1}` with `R` the far-body distance of the nearest pair; a **trip** is a maximal interval
> of `U`; a **turn** is a time in `U` with `R'(t) = 0`; `N` is the number of turns. Then exactly one
> of: **(i)** `N` infinite; **(ii)** `N` finite and some trip is not bounded above; **(iii)** `N`
> finite and every trip is bounded above. In case (iii), each trip is the opening leg or has a turn,
> so there are at most `N + 1` trips; with `T0` the largest right end, `R(t) <= S1` for all
> `t >= T0`; with `S = max_n R_n` the largest turn radius and `B = min_k m_k(m_i + m_j)`, the
> margin `e = B / (4 S) > 0` satisfies `E_pair(n) >= E + e` at every turn; and with `a > P / (-E)`
> the tail diameter is `< S1 + a`, giving a size bound `S* = max(sup_{[0,T0]}, S1 + a)`. **STAY in
> case (iii)** follows given `NOHIT`.

The child's section 5 says the real node-`M0` gap is not the margin but a forward-invariant tail
and `S2`. That gap is `D18` and `D19` below.

## Read basis

- Read in full: [`m0-dichotomy-last-trip.md`](m0-dichotomy-last-trip.md) (135 lines) and
  [`m0-dichotomy-last-trip.totum.py`](m0-dichotomy-last-trip.totum.py) (57 lines; one `sorry`,
  `the_trip_facts`; `finitely_many_turns_give_a_margin` checks the margin arithmetic).
- Read in full, the one directly linked dependency ledger needed for the blockers:
  [`m0-confinement-bound.md`](m0-confinement-bound.md) (its statement (a) `g < a`, (b)
  `diameter < S1 + a`, and its hand joins).
- Read at the named theorem statements only, to pin hypotheses and the `S1` definition, not as a
  source of any proof: `three_bodies/what_staying_rests_on.totum.py`
  (`at_a_turn_the_pair_keeps_back`) and `three_bodies/fact_what_is_left.totum.py`
  (`the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`,
  `a_far_body_in_a_bounded_stretch_turns_back`,
  `a_far_body_that_has_turned_back_comes_below_S1`, `a_far_body_goes_out_or_turns_back`,
  `the_spin_of_the_far_body_is_bounded`).
- Not read, not used: any paper, any note, `the_end_state.totum.py` in full, `fact_what_is_left`
  in full, and the other M0 sub-leaves. No eligible row below rests on them. No float run is used.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion. A join's conclusion
may appear only as an antecedent of a one-step implication, and the join itself is in DROPPED. No
conclusion is weakened and no bound widened.

Notation. Masses `m_1, m_2, m_3 > 0`; `E < 0`; `e = -E > 0`; `P = m_1 m_2 + m_1 m_3 + m_2 m_3`;
`S1 > 0` fixed; at a far turn body `k` is far from pair `{i,j}`, `B_k = m_k(m_i + m_j)`,
`B = min(B_1, B_2, B_3)`; the finitely many turn radii are `R_1, ..., R_N > 0` and
`S = max_n R_n` (`S = S1` when `N = 0`); `E_pair(n)` is the pair energy at turn `n`; `g` is the
nearest gap; `a = P / e`; `R` is the far distance, `r` the pair gap; `d_ab = |x_a - x_b|`;
`c` is the mass-weighted centre of the nearest pair; `D_0 = sup_{[0,T0]} diameter`;
`S* = max(D_0, S1 + a)`. `show` means `unknown(...)` with `given(...): return show(...)`.

## Case coverage of the child's claim

Every case of the child's claim is either assigned eligible rows or entered in DROPPED. No case is
omitted. Most have both an eligible arithmetic part and a dropped dynamical part.

| case | exact case | disposition |
| --- | --- | --- |
| C0 | Setting: `E < 0`, `NOHIT(d)`, `S1` fixed, `U`, trip, turn, `N` | definitions and joins dropped (D1, D7); positivity rows M0D-01 to M0D-04 |
| C1 | F1, at most one turn per trip | dropped (D6); the counting use is D12 |
| C2 | F2, a bounded trip ends at `S1` and has a turn | dropped (D7) |
| C3 | F3, an unbounded trip has no turn and `R` goes to infinity | dropped (D8, D24) |
| C4 | F4, the opening leg, and at most one opening leg | dropped (D9) |
| C5 | (i) `N` infinite | out of scope, other M leaves (D10) |
| C6 | (ii) `N` finite, some trip unbounded | dropped (D11) |
| C7 | (iii) `N` finite, every trip bounded: `R(t) <= S1` for `t >= T0` | conditional order rows M0D-20, M0D-22; derivation dropped (D13) |
| C8 | (iii): at most `N + 1` trips | dropped, counting (D12) |
| C9 | (iii): the margin `e = B/(4S) > 0` and `E_pair(n) >= E + e` | eligible: M0D-01 to M0D-10 |
| C10 | (iii): `N = 0` (no turn, `S = S1`, no margin to meet) | eligible definitional substitution M0D-10 |
| C11 | (iii): `a > P/(-E)` and diameter `< S1 + a` | eligible conditional order M0D-11 to M0D-17; inputs dropped (D14) |
| C12 | (iii): the size bound `S* = max(sup_{[0,T0]}, S1 + a)` | eligible finite-max rows M0D-18, M0D-19; the sup is dropped (D16) |
| C13 | Exhaustiveness and exclusivity of the trichotomy | eligible boolean truth table M0D-21 |
| C14 | "STAY holds in case (iii) given NOHIT" | assembled conclusion dropped (D17); the real gap is `M0`-tail, D18, and S2, D19 |
| C15 | Far-body index `k` in `{1,2,3}`; `B_k` and `B` bookkeeping | eligible finite min rows M0D-02, M0D-03 |
| C16 | Section 3 analyticity remark | dropped (D20) |
| C17 | Section 5 wording corrections, opening-leg exception | meta, dropped (D21) |
| C18 | Margin "depends on the orbit; no help to a prover" | meta, dropped (D22) |

## Eligible obligations

### Group Z: positivity of the named scalars

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| M0D-01 | `m_k > 0`, `m_i > 0`, `m_j > 0`, `B_k = m_k(m_i + m_j)` | `B_k > 0` | product of a positive and a positive sum |
| M0D-02 | `B_1 > 0`, `B_2 > 0`, `B_3 > 0`, `B = min(B_1, B_2, B_3)` | `B > 0` | the least of three positive numbers is positive |
| M0D-03 | `B = min(B_1, B_2, B_3)`, `k` in `{1, 2, 3}` | `B <= B_k` | definition of the three-element minimum, one case per `k` |
| M0D-04 | `B > 0`, `S > 0` | `B / (4 S) > 0` | positive numerator over positive denominator; `4 > 0` |

### Group M: the margin for finitely many turns

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| M0D-05 | `R_n > 0`, `S > 0`, `R_n <= S` | `1 / R_n >= 1 / S` | reciprocal reverses a positive order |
| M0D-06 | `B <= B_n`, `S > 0` | `B / (4 S) <= B_n / (4 S)` | multiply the order by `1 / (4 S) > 0` |
| M0D-07 | `E_pair >= E + B_n / (4 R_n)`, `B_n / (4 R_n) >= B_n / (4 S)`, `B_n / (4 S) >= B / (4 S)` | `E_pair >= E + B / (4 S)` | two transitivity steps on the right-hand chain |
| M0D-08 | `S = max_n R_n` over the finite nonempty list `R_1, ..., R_N` | `S >= R_n` for every `n` | defining property of a finite maximum |
| M0D-09 | `S >= R_n`, `R_n > 0` (for one `n`, hence for `N >= 1`) | `S > 0` | transitivity `S >= R_n > 0` |
| M0D-10 | `N = 0`, `S = S1`, `S1 > 0` | `S > 0` (and the turn condition is vacuous) | substitute `S = S1`; an empty turn list has no conjunct to meet |

The step from `R_n` to `S` is exactly what `finitely_many_turns_give_a_margin` already checks in
the child's program. M0D-05 to M0D-07 split its two `using` comparisons into their elementary
parts; M0D-04 and M0D-09 supply the strict positivity the program takes from its `above=0` data.

### Group K: confinement arithmetic in case (iii), conditional on `R <= S1`

The hypothesis `R <= S1` is the case-(iii) tail conclusion, not a free fact; its derivation is
DROPPED in D13. It appears here only as the exact antecedent of the diameter bound, as in the
parent ledger's M0-03/M0-04.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| M0D-11 | `P > 0`, `e > 0`, `a = P / e` | `a > 0` | positive over positive |
| M0D-12 | `d_ij = g`, `g < a`, `S1 >= 0` | `d_ij < S1 + a` | add `S1` to both sides of `g < a` |
| M0D-13 | `d_ik <= abs(x_i - c) + abs(x_k - c)`, `abs(x_i - c) <= g`, `abs(x_k - c) = R`, `R <= S1` | `d_ik <= S1 + g` | substitute the two bounds into the sum |
| M0D-14 | `d_ik <= S1 + g`, `g < a` | `d_ik < S1 + a` | add `S1` and use `g < a` |
| M0D-15 | `d_jk <= abs(x_j - c) + abs(x_k - c)`, `abs(x_j - c) <= g`, `abs(x_k - c) = R`, `R <= S1` | `d_jk <= S1 + g` | substitute the two bounds into the sum |
| M0D-16 | `d_jk <= S1 + g`, `g < a` | `d_jk < S1 + a` | add `S1` and use `g < a` |
| M0D-17 | `d_ij < S1 + a`, `d_ik < S1 + a`, `d_jk < S1 + a` | `max(d_ij, d_ik, d_jk) < S1 + a` | the finite maximum is one of the three |
| M0D-18 | `S* = max(D_0, S1 + a)` | `S* >= S1 + a` | defining property of a two-element maximum |
| M0D-19 | `S* = max(D_0, S1 + a)` | `S* >= D_0` | defining property of a two-element maximum |

The triangle inequalities in M0D-13 and M0D-15, and the bound `abs(x_i - c) <= g`, are explicit
geometric antecedents only. Their derivations are D14.

### Group T: the tail set-membership step and the case split

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| M0D-20 | `b_1, ..., b_m` are the finitely many trip right ends, `T0 = max_j b_j` | `b_j <= T0` for every `j` | defining property of a finite maximum |
| M0D-21 | `F` is "N is finite", `G` is "some trip is unbounded above" | `(not F) or (F and G) or (F and not G)`, and the three disjuncts are pairwise exclusive | four-row truth table over `(F, G)` |
| M0D-22 | `U = {t : R(t) > S1}`, `t >= T0`, `t` not in `U` | `R(t) <= S1` | `not (R(t) > S1)` is `R(t) <= S1`, trichotomy of the order |

M0D-22 is the last step only. The input "`t >= T0` implies `t` is in no trip" is a boundary and
maximal-interval fact, and it is DROPPED in D13.

## DROPPED (ineligible), with the exact reason

- **D1. The setting, the definitions, and join J4.** `U = {R > S1}`, "trip is a maximal interval
  of `U`", "turn is a time in `U` with `R' = 0`", and that trip indices range over the orbit's
  history. These are definitions and a structural reading of maximal intervals, not finite
  algebra. The eligible rows use the vocabulary as given. Ineligible: structural/definitional.
- **D2. Join J1.** "Beyond `S1`, `R` is `C^2` with `R'' <= -K / (2 R^2) < 0`", and the join that
  the `R` of the nearest pair is that function. The inequality is the conclusion of
  `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` (a read source); the
  function identification is a read-only join. Ineligible: cited source and unproved join.
- **D3. Join J2.** `R` is continuous across `R = S1`, and the nearest pair is unique for
  `R >= S1 / 2` (needs the width bound `rho` and `S1 >= 8 rho`). Read-only join, not re-derived.
  Ineligible: unproved join.
- **D4. Join J3.** Rolle's theorem and the mean value theorem. Cited mathematical source, not
  derived here. Ineligible.
- **D5. Join J7.** `S1` and `C` depend only on the start (spin `L`, energy, `d`) and not on later
  history. Read-only join. Ineligible.
- **D6. F1, "a trip has at most one turn".** Strict concavity is `R'' < 0` (D2); "a strictly
  falling `R'` has at most one zero" is calculus/external analysis. Ineligible.
- **D7. F2, "a bounded trip ends at `S1` and has a turn".** Needs continuity (D3), `R'' < 0`
  (D2), and Rolle (D4). External analysis and cited sources. Ineligible.
- **D8. F3, "an unbounded trip has no turn and `R` goes to infinity".** Uses
  `a_far_body_that_has_turned_back_comes_below_S1` and
  `a_far_body_in_a_bounded_stretch_turns_back` (read sources), the concavity of D2, and the
  continuity of D3. External analysis and cited sources. Ineligible.
- **D9. F4, the opening leg and "at most one".** The Rolle-free argument that `R'` reaches `0`
  once, and that `R'` is continuous, are external real analysis. Ineligible.
- **D10. Case (i), `N` infinite.** By the child's own statement this is "M's other leaves"; it is
  not an obligation of this child. Out of scope; belongs to the recurrence and infinite-turn
  leaves.
- **D11. Case (ii), the unbounded last trip.** "It is the last trip, has no turn, and `R` goes to
  infinity; some gap is at least `R`; this refutes STAY and is case P." All of this is dynamics
  (D2, D6, D8) plus the escape analysis. Also the line "some gap is at least `R`" is imprecise:
  the pair-end distances satisfy `d_ik >= R - r` with `r` bounded, so it needs the pair-end
  sandwich (a read join) and the correct conclusion is `d_ik` unbounded, not `>= R`. Ineligible.
- **D12. "At most `N + 1` trips."** A finite counting/injection argument from "every bounded trip
  is the opening leg or has a turn" and "at most one turn per trip", itself resting on D6, D7 and
  D9. Finite set cardinality and pigeonhole are not a single algebra step, and the premises are
  dropped. Ineligible as one obligation.
- **D13. `T0` the largest right end and "`t >= T0` implies `t` is in no trip".** A maximal
  interval of the open set `U` has a right end that is a boundary point not in `U`; `T0` as the
  maximum of the finitely many right ends then makes every `t >= T0` outside `U`. That is a
  set/topology and maximal-interval join. Only the finite-max order M0D-20 and the final
  substitution M0D-22 are eligible; the derivation of "`t >= T0` implies `t` not in `U`" is not.
  Ineligible: unproved read-only join and external analysis.
- **D14. The confinement inputs `g < a`, `abs(x_i - c) <= g`, and the triangle inequalities.** In
  `m0-confinement-bound.md` these are hand joins (`a` from the energy bound, `c` on the segment,
  triangle inequality). Only their arithmetic consequences M0D-12 to M0D-16 are eligible; the
  inputs themselves are unproved read-only joins. Ineligible as facts.
- **D15. Compactness of `X0` and its matching to `J` of `the_end_state`.** Closed-and-bounded
  gives compact, the velocity bound gives boundedness in phase space, and the set correspondence
  is read. Topology and a read-only join. Ineligible.
- **D16. `sup_{[0,T0]} diameter` is finite and `S*` exists.** Continuity on a compact interval,
  hence the extreme value theorem, is external analysis. Only the finite-max bookkeeping M0D-18
  and M0D-19 is eligible. Ineligible as a fact.
- **D17. "STAY holds in case (iii) given NOHIT" as one assembled conclusion, and the section-5
  equivalence "(STAY and NOHIT) is equivalent to NOHIT alone".** Logical and dynamical assembly
  over D2 to D16. It is not a single elementary implication, and taking it as a hypothesis would
  be the desired conclusion. Ineligible as one obligation.
- **D18. The `M0`-tail forward-invariant set `Y` inside `X0`, containing the state at `T0`, with
  `R <= S1` on `Y` and `NOHIT` on `Y` for all time (section 6.1).** The child calls this open; it
  is the real remaining `M0` gap. It needs a new dynamical argument and external analysis.
  Ineligible.
- **D19. `S2`, the compact-encounter and transfer floor.** `M0`'s row requires "still prove S2".
  S2 is another open node (compact encounters and transfers, with an infinite compact tail when
  there is no launch). Ineligible here: open and external analysis.
- **D20. The section-3 analyticity remark.** "Turn times cannot gather at a finite time because
  `R - S1` would have accumulating zeros; a collision-free motion is analytic." A textbook join
  the child did not prove; it also decides whether case (i) lies in `M`. Cited source and
  external analysis. Ineligible.
- **D21. The section-5 wording corrections and the opening-leg exception.** "The statement is
  loosely put"; "the end-state phrase must count the opening leg as an exception." These are
  wording and bookkeeping remarks, not mathematical obligations. The underlying fact is D9.
  Ineligible as an obligation.
- **D22. The strategic remarks: the margin depends on the orbit, is no help to a prover, and `M0`
  needs no margin but a forward-invariance proof.** Meta-remarks about proof strategy, not
  claims with hypotheses and a conclusion. Ineligible as an obligation.
- **D23. Join J6.** `a_far_body_that_has_turned_back_comes_below_S1` is stated "if the size stays
  out of reach"; F3 applies it on a trip with `R > S1` and one nearest pair throughout. Whether
  that hypothesis is exactly what a trip gives is a read-only join, unverified. Ineligible.
- **D24. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any integral
  or trigonometric atom.** Explicitly excluded by the round rule. No eligible row uses one; the
  only route that would is the far-body energy/escape analysis of D8. Ineligible.
- **D25. Numerical or float evidence for the dichotomy on sample starts.** A float run is a guess
  and not a proof. The child says it uses none; excluded as numerical evidence.
- **D26. Cited mathematical sources.** No eligible row cites one. Any appeal to a published
  theorem for Rolle, concavity, analyticity, or the far-body escape is ineligible as a source not
  shown here.

## What the eligible rows give, and what they do not

- They give the **margin arithmetic** (M0D-01 to M0D-10): `B_k > 0`, `B <= B_k`, `1/R_n >= 1/S`,
  `E_pair(n) >= E + B/(4S)`, and `e = B/(4S) > 0`, including the `N = 0` vacuous case. This is
  the part the child's program already checks.
- They give the **conditional confinement arithmetic** (M0D-11 to M0D-17): from `R <= S1` and
  `g < a`, the diameter is `< S1 + a`, given the explicit triangle inequalities as antecedents.
- They give the **finite bookkeeping** (M0D-18 to M0D-20): `S*` and `T0` are at least each of
  their defining entries, and the three cases are exhaustive and exclusive (M0D-21).
- They give the **last tail step** (M0D-22): once a time is outside `U`, `R <= S1`.
- They do **not** prove the trichotomy's dynamical content (F1 to F4), the identification of the
  `R` function, continuity, coverage of case (i), case (ii)'s escape, the at-most-`N+1` counting,
  the derivation that `t >= T0` is outside `U`, compactness, or `STAY` as a whole. The missing
  inputs are exactly D2 to D26.
- The child's own section 5 is right: case (iii) cannot be assumed by a prover, and the real
  `M0` gap is the forward-invariant tail (D18) plus `S2` (D19). The margin arithmetic does not
  substitute for either.
- **No strict closure.** `strict_closed` is not asserted. `m0-dichotomy-last-trip` remains
  `proved-conditional` and `M0` remains OPEN. The eligible rows are the mechanical part only,
  recorded so a reviewer can see exactly what is left. `--sorries` on `general_theorem.totum.py`
  is not run here and is unchanged by this read-only extract.
