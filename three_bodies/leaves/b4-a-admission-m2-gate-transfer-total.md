# b4-a-admission-m2-gate-transfer-total: the M2 gate, its transfer and the 183

Node A of `LEAF_B.md`, residual `a-admission-r14` ("M2 gate", "later-crossing hypotheses").
Kind: computation, plus a refutation. Program:
[b4-a-admission-m2-gate-transfer-total.totum.py](b4-a-admission-m2-gate-transfer-total.totum.py).

**Status: reduced.** The exact gate and its classification over all 195 starts are proved and
recomputed here (0 frozen, 26 gate cases on 12 starts, 183 ungated). The note-107 section-1
mechanics is re-derived and mechanised (all algebra checked for every value); one standard-calculus
step is by hand. The **post-gate band transfer** is not shown: at the level of a state it is
**false** (recomputed here), and at the level of an orbit it is node B. A verdict for the **183
ungated starts** is not shown: it needs the orbit-level M1/M2 trichotomy, which is open (core c5).
Two named `sorry`s remain. `strict_closed = false`.

## Joins made by reading, and sources

No program checks these. The `.totum.py` checks only exact arithmetic: the algebra of the mechanics,
the closed forms, the decision over the 195 starts, and the state counterexample.

| Join | What it is | Status |
| --- | --- | --- |
| **J-gate-mech** | Note 107 sections 1, 2: the physical inequalities `L^2 <= 2 T I`, `W = U - T`, `MI <= p^2 (A y^2 + B h^2)`, `U <= (A/y+B)/p`. The programme re-proves the algebra from them; the two geometric facts are proved from the band (`max(r_ij,r_ik) <= h p`, `min = p`). | read (note 107), re-derived |
| **J-turn** | F_h has its turn at `h^{2/3}` (from the checked derivative identity), so on `[t, 1+h]` its maximum is at an endpoint. Standard calculus (monotone on each side of the turn). | hand, standard |
| **J-draw** | `draw("litmas", n)` is the start numbered `n` in `data/any_start_longer.csv`. The programme copies the same random calls, so a float fixes the scale and the start that comes out is exact. Not diffed row-by-row against `any_start_map.draw`. | read / copied |
| **J-mono** | The gate rises with W and G0 falls, so agreement of the class at `W_lo` and `W_hi` gives the exact class for the true W (an irrational in general). | hand (two lines) |
| **J-orbit** | The state of section 5 is not shown to lie on a hit-free orbit; the refutation is about states. | open (m2-band-transfer J-orbit) |
| **J-Lamb** | The Lagrange form `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2` of the moment of inertia about the centre of mass. | textbook |
| **J-sand** | The turn sandwich `0.74 w <= u <= 1.01 w`, `w = B_k/R`, at every turn beyond S1; rests on two `sorry`s and quoted hypotheses in `m2-turn-margin-formula`. Used only in section 6. | read (head) |

Sources:

| Source | Read status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md` | **read in full** (sections 1-5) |
| `three_bodies/leaves/m2-gate-exact-decision.md`, `.totum.py` | **read in full** |
| `three_bodies/leaves/m2-band-transfer.md`, `.totum.py` | **read in full** |
| `three_bodies/leaves/m2-frozen-reduces-to-M1.md` | read (head and statement) |
| `three_bodies/leaves/s2-switch-gate-all-levels.md` | read (head) |
| `three_bodies/leaves/m2-turn-margin-formula.md` | read (head) |
| `three_bodies/leaves/CORE-c5-s2tail.md` | read (section 1-2) |
| `three_bodies/leaves/B-NONH-AUDIT.md` (groups 2, 4, 7) | read |
| `LEAF_B.md` (node M2, node A) | read |
| GMPS, Chazy, McGehee, Herman | **quoted only, not read.** Named `sorry`s elsewhere; nothing here rests on their wording |

No outside paper is used. No float is used in any claim; the one float in `draw` chooses a start's
scale only, and the start it returns is exact rational.

## 1. The statement

Setting as in note 107, `G = 1`. For a start, positive masses `m_i, m_j, m_k`, `M = m_i+m_j+m_k`,
`W = -E > 0`, `L` the angular momentum, and

    A = m_j m_k,  B = m_i (m_j + m_k),  K = 2 W M L^2,  F_h(y) = (A/y + B)^2 (A y^2 + B h^2).

The lemma `b4-a-admission-m2-gate-transfer-total` asks to

1. build an exact interval gate from algebraic `W = -E`, with a proof that every frozen, gated and
   ungated case is classified;
2. recompute the repository table of 0 frozen, 26 gate cases on 12 starts, 183 ungated;
3. read and **prove** the note-107 mechanics and the post-gate band transfer;
4. for every one of the 183 starts, either certify the transfer and its margins or invoke the
   orbit-level M1/M2 trichotomy to decide it — necessary gate inequalities alone are not a verdict.

Items 1 and 2 are done (section 2-3). Item 3 is half done: the mechanics is re-derived and
mechanised (section 4); the transfer is refuted at the level of a state (section 5). Item 4 is not
done: both routes it names are open (section 6).

## 2. The exact gate and the classification (proved)

**Gate test.** On the band `max(r_ij, r_ik) <= h p`, note 107 section 1 gives `K <= F_h(y)`,
`y = r_jk/p`. Since `F_h` turns at `h^{2/3} >= 1` (checked derivative identity), on `[t, 1+h]` it
is at most `max(F_h(t), F_h(1+h))`. So if `K > F_h(t)` and `K > F_h(1+h)` for some `t in (0,1)`,
the band is empty. At `h = 1` this is `K > max((A+B)^3, (A/2+B)^2 (4A+B))`, both closed forms
checked. This is Lemma 1 of `m2-gate-exact-decision`, re-proved here (sections "the two ends").

**Everything is decided.** For each of the 195 starts and each middle body `i`, the programme
draws the exact row, computes `L^2` exactly and an outward rational `W in [W_lo, W_hi]` (width
about `2^-200`; the old programme used `2^-120`). The gate rises with `W` and `G0` falls, so the
class agrees at `W_lo` and `W_hi` — and it does, in all 585 cases — then it is the exact class for
the true `W`. Every `(start, i)` is therefore classified by exact arithmetic on outward bounds, not
by a float run.

## 3. The table, recomputed (0 / 26 / 183)

The programme re-implements the decision independently (its own `draw`, `w_interval`,
`angular_momentum_squared`, `classify`, at 200 bits) and proves:

* `every_start_and_middle_body_is_classified`: 585 cases, none `undecided`, none `open`.
* `no_start_is_frozen_at_the_floor_one_thousandth`: **0 frozen** at `d = 1/1000`.
* `the_gate_holds_in_26_cases_on_12_starts`: **26 gate cases on 12 starts**.
* `the_other_183_starts_are_ungated_for_every_middle_body`: **183 ungated** (559 `neither`).
* `the_binding_fraction_is_positive_in_every_gate_case`: `eta > 0` in all 26.
* `the_gate_cases_are_at_least_twenty_eight_times_the_floor_away_from_freezing`: the smallest
  lower bound of `G0` over the gate cases is above `28/1000`.
* `the_note_107_sampled_levels_are_recovered`: draws 101 (i=1), 551 (i=2), 1059 (i=0), 1561 (i=1).

Gate starts and middle bodies (`G`) agree with `m2-gate-exact-decision`:

| Start | 101 | 314 | 341 | 376 | 551 | 1059 | 1102 | 1320 | 1544 | 1561 | 1947 | 1987 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `i` gated | 1 | 0,1,2 | 0,1,2 | 0,1,2 | 2 | 0 | 0,1,2 | 0 | 0,1,2 | 1 | 0,1,2 | 0,1,2 |

That is `1+3+3+3+1+1+3+1+3+1+3+3 = 26`. With `d` fixed at 1/1000 no start is frozen; the
smallest lower bound of `G0` over the gate cases is above `28/1000` (draw 1320), 28 times the
floor. The recomputation shares one element with the old programme: the definition of the starts
(J-draw). It is independent in the arithmetic (its own code, 200 vs 120 bits). This is a
recomputation and robustness check, not a second method for `W` (which is irrational in general,
so an interval is the only exact route).

## 4. The note-107 mechanics, re-derived (section 1)

The mechanics is the chain, for `y = r_jk/p`, on the band with `p = min(r_ij,r_ik)`,
`r_ij, r_ik <= h p`, `h >= 1`:

    K = 2 W M L^2 = 2 (U - T) M L^2 <= 4 M T I (U - T) <= M I U^2 <= p^2 (A y^2 + B h^2) . U^2
      <= p^2 (A y^2 + B h^2) ((A/y + B)/p)^2 = F_h(y),

using `L^2 <= 2 T I` (step 1), `4 T (U - T) <= U^2` (step 2), `M I <= p^2 (A y^2 + B h^2)`
(step 3), and `U <= (A/y + B)/p` (step 4). Every algebraic step is checked for every value:

* `the_band_potential_is_at_most_the_far_pull` (step 4): from `r_ij, r_ik >= p`, the two far
  terms are at most `mi(mj+mk)/p` and `mj mk/r_jk = A/y / p`.
* `the_band_moment_of_inertia_is_bounded` (step 3): the Lagrange form (J-Lamb) with each distance
  at most `h p`; `m_j m_k r_jk^2` cancels against `p^2 A y^2`.
* `the_energy_gives_k_at_most_m_i_u_squared` (steps 1-2): the gap is
  `2 (U-T) M (2 T I - L^2) + M I (U-2T)^2`, both terms `>= 0`.
* `the_mechanics_puts_k_at_most_the_band_function`: the chain in one line (cleared of `y^2`).
* `the_band_function_has_the_note_107_derivative`: `y f' - 2 f = 2 A B (A+By)(y^3 - h^2)`.

**What is not mechanised** (J-turn): the step from the derivative's sign to "the maximum of `F_h`
on `[t, 1+h]` is at an endpoint". `F_h` is smooth on `(0, inf)`, strictly decreasing while
`y^3 < h^2`, strictly increasing after, so its only critical point is the minimum at `h^{2/3}`.
This is standard calculus, written by hand and **not** a `sorry` of the programme. It is a join the
file lists, so it is one reason the node is not strictly closed.

The three geometric facts (`max <= h p`, `min = p`) are properties of the band itself (J-gate-mech);
they are not assumptions about an orbit. The section-2 Cauchy step of note 107 (`C`, `z`) is **not**
re-derived here; only its two polynomial consequences are (`the_gap_bound_is_the_minimum_of_a_
quadratic_in_y`, `the_gap_bound_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared`). The
Cauchy step itself is a hand join of note 107 section 2 and is one more reason for no strict closure.

## 5. The post-gate band transfer: refuted at the level of a state

The lemma asks to carry the margin across a change of inner pair. As `m2-band-transfer` shows, the
claim is **false at the level of a state**, and the programme recomputes the witness exactly
(`the_counterexample_is_isoceles_with_a_rational_gap`,
`the_counterexample_has_the_gate_and_a_negative_new_margin`):

* Masses `(7/20, 21/100, 11/50)`; isosceles positions with `a = 100, b = 1`, so
  `r_ij = r_ik = 1`, `r_jk = 400/10001` (rational).
* The gate holds (`W > 0`, `K > max((A+B)^3, (A/2+B)^2 (4A+B))`), and yet `u_ij > 0` while
  `u_ik < 0`.

So no function of the exact data and the gate bounds the new pair's margin below: the gate bounds
`E_jk` from above, and gives no lower bound on `E_ik` (whose far kinetic energy `T_j` is unbounded
by the gate). The exact crossing identity `u_ij - u_ik = (m_k-m_j) m_i/p - (T_k-T_j)` (m2-band-
transfer section 2) shows the same. This is why item 4 of the task cannot be met by gate
inequalities. **This refutes the state-level transfer; it is not closure of the transfer (J-orbit),
and it is not closure of the parent M2.**

## 6. The 183 ungated starts: no verdict from the gate

The programme's `sorry a_verdict_for_the_183_ungated_starts` names the exact missing step: the
**orbit-level M1/M2 trichotomy**. On the 183 starts no `i` has a gate, so the note-107 route gives
no verdict — the test failing says nothing about whether the inner pair changes. `CORE-c5-s2tail`
section 1 records the three open pieces the trichotomy needs: the all-time spin floor `NB(d,S1)`
(sorry `spin_floor_for_all_time`), kind O in Case II (`is_kind_O_empty_in_case_II`), and the switch
margin on the 183 (there an exact switch state has `u_Q < 0`, the same phenomenon as section 5).
None is available here. The consequence (`m2-band-transfer` section 4): a level-uniform margin
floor `psi(e)` is equivalent to a bound on the turn radii (J-sand), i.e. to bounded diameter — node
B. So a total M2 verdict is exactly node B on the switch set, plus the c5 floor on the tail.

## 7. Verdict

* **Shown / recomputed (exact).** The gate test and its equivalence (Lemma 1); the note-107
  section-1 mechanics re-derived, its algebra checked for every value except the standard
  calculus maximum step (J-turn); the classification of all 585 `(start, i)` cases; the table
  `0 / 26 / 183`, the 12 gate starts, `eta > 0` in the gate cases; the state counterexample.
* **Refuted (sub-claim).** The band transfer as a function of the state and the gate.
* **Open.** The orbit-level transfer (node B); a verdict for the 183 (the c5 trichotomy / spin
  floor); the note-107 section-2 Cauchy step, left as a hand join.

No node closes. The parent `what_is_left_is_open` and node M2 remain open.

### Checks run

`uv run totum three_bodies/leaves/b4-a-admission-m2-gate-transfer-total.totum.py` — exit 0.
`uv run totum --sorries ...` — `not finished (19 theorems; resting 2 on sorry, 4 on
assumptions)`. The two `sorry`s are `the_band_transfer_across_a_change_of_pair` and
`a_verdict_for_the_183_ungated_starts`. The four resting on assumptions are the section-1
mechanics lemmas (they take the physical facts as `given`). The programme prints the 195-row table;
`@main report` summarises `frozen: 0`, `gate: 26`, `ungated starts: 183`. Full checks (ruff,
pytest, `--sorries` on `general_theorem.totum.py`) belong to the final judge.
