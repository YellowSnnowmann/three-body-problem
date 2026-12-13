# b4-m1-margin-positive-08-global-turn-m2: the global-turn theorem on all 195 levels

Group `m1-margin`, residual id **m1-margin-r27** (the pair-change part of node M1). Program:
[b4-m1-margin-positive-08-global-turn-m2.chem.py](b4-m1-margin-positive-08-global-turn-m2.chem.py).
Serves node M1 of [LEAF_B.md](../../LEAF_B.md) outside subtree H, and the parent
`what_is_left_is_open` through node D.

**Status: proved-conditional for the theorem; reduced for the core.** The global-turn theorem
(the equivalence "common margin iff bounded turn radii iff bounded diameter", and the kind-O
pinch) is proved for all masses, planar or spatial, equal or unequal inner masses, with the inner
pair free to change. It uses **no gate and no finite switch count**. It replaces the K4 route
(`M2.FINITE_CHANGES`) on the path of D. The per-start decision (which of B, O, P holds for a given
exact rational start) is **open** and named; no rational start is decided. `strict_closed = false`:
the theorem rests on named hand/reading joins, and the core is open.

## 0. Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full.** Its Lemma B4 and Prop B4' are the Rmax form used here. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full.** Its facts B1-B4, Theorem 4.1 and Corollary 5.1 are Part III of the pinch. |
| `b4-m2-transfers-all-pair-trichotomy.md` (all) | **read in full.** Its Rmax trichotomy and sharp pinch `104/441` are re-derived here for M1. |
| `b4-m2-transfers-uniform-turn-sandwich.md` (all) | **read in full.** Its turn sandwich and the `B_min/B_max` form are the arithmetic of Parts B-D. |
| `b4-m2-transfers-section-and-kink-repair.md` (all) | **read in full.** Its Lemmas 3.1, 3.2, 4.3, 5.1 are the section and no-kink facts of Part E. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (all) | **read in full.** The frozen (fixed-pair) equivalence; the M1 special case of Part C. |
| `c2-m1-c4-rescope-node-m1.md` (all) | **read in full.** The per-start trichotomy and the "no open certificate" bar (Part IV). |
| `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` (all) | **read in full.** The route this leaf retires. |
| `s2-switch-gate-all-levels.md`, `m2-gate-exact-decision.md` (tables) | **read, lines 1 to 99.** The 12 gated levels and the 195 count. |
| `CORE-c5-s2tail.md` (all), `CORE-c2-m1.md`, `CORE-c1-drift.md` | **read.** The verdicts on the cores this leaf touches. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (group 6) | **read.** |
| GMPS (arXiv:2207.14351), Chenciner-Montgomery (figure-eight), Melnikov, Herman | **quoted, not read.** Named only where the open items live. Nothing rests on any of them. |
| Note 107 (the handover gate) | **not used.** The point of the global-turn form is that the gate is not needed. |

Joins that no program checks. Each is hand calculus, hand real analysis, or a reading.

1. **J1. The Jacobi equations.** `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`,
   `F(x) = x/|x|^3`, and `R R'' = |Q'|^2 - R'^2 + Q.Q''`. Hand calculus. Every far body, no gate.
2. **J2. The energy split.** With the centre of mass at rest, `E = E_pair + nu |Q'|^2/2 - Phi`, so
   `u = Phi - K`, `K = nu |Q'|^2/2 >= 0`, `Phi = m_k(m_i/r_ik + m_j/r_jk)`. Hand algebra.
3. **J3. Turns from maxima.** A local maximum of `Rmax = max_k R_k` is a local maximum of one
   `R_k`; a `C^2` interior maximum has `R' = 0`, `R'' <= 0`. Hand real analysis.
4. **J4. Final departure.** "No final departure" (NFD) means `liminf_t Rmax(t) < infinity`. Read
   from `the_end_state` and `fact_what_is_left`, as B4 states it.
5. **J5. Distance geometry.** `r_ik, r_jk in [R - b0, R + b0]` (triangle inequality and
   `r_ij <= b0`); `R - b0 <= diam <= R + b0` at a turn; the strict far-body inequality of Part E.
   Hand.
6. **J-seq.** The step from the pointwise pinch to `sup`, `inf`, `liminf`, `limsup` of the turn
   sequence, including the empty and finite cases. Hand.
7. **J-turn-existence.** That a far turn occurs at all, or a final departure, is node R/M0 and is
   **not** claimed here. The theorem is vacuous when there are no turns but a final departure.

## 1. Setting and statement

`G = 1`, masses `m_1, m_2, m_3 > 0`, centre of mass at rest, `E = -W < 0`. **NOHIT(d):** every gap
is `>= d > 0` for all `t`, so the motion is global, collision-free and analytic. **NFD:**
`liminf_t diam(t) < infinity` (`diam` the largest gap). Put

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a/(m_a + m_b)   in (0, 1/2],
    S = max(S1, 6 b0, 2 b0/delta),   Rmax(t) = max over the three pairs {a,b} of R_ab(t).

For the pair `{i,j}` with third body `k`: `mu = m_i + m_j`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `c_k = B_k = m_k mu`, `u = E_pair(i,j) - E`.

A **turn** is a time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`; `R_n =
Rmax(t_n)`. The **far body** of a turn is the third body of the strict nearest pair (Part E). The
turn **margin** is `u_n`. `c_min`, `c_max` are the extrema of `c_k` over the three choices of `k`.

> **Global-turn theorem.** Under the hypotheses above, with the inner pair free to change:
> **(a)** A common turn margin (some `e > 0` with `u_n >= e` at every turn) holds **iff**
> `sup_n R_n < infinity` **iff** the diameter is bounded (`sup_t Rmax(t) < infinity`).
> **(b)** If `sup_n R_n = infinity` (kind O) then there are infinitely many turns, `R_n` is
> unbounded along them, `inf_n u_n = 0` with `u_n -> 0` along every `R_n -> infinity`, and the
> **two-sided pinch** holds at every turn:
>
>     104 B_min / 441  <=  u_n R_n  <=  B_max / (1 - b0/R_n) ,   (2/21) c_min <= u_n R_n <= (6/5) c_max.
>
> No hypothesis of a finite switch count, of a summable switch loss, or of the note-107 gate
> appears anywhere. The section `S` is a finite number fixed by the masses and `W` alone.

Parts (a) and (b) are the M1 reading of B4, B4' and B5 Theorem 4.1/Corollary 5.1, restricted to
the same pair at consecutive turns when the pair does not change, and extended to pair changes.

## 2. The pinch at a turn (Part B)

Fix a turn. By J2, `u = Phi - K`. By J5, `r = r_ij <= b0`, so `r_ik, r_jk in [R - b0, R + b0]`,
hence `c_k/(R + b0) <= Phi <= c_k/(R - b0)`. By J1 and `R'' <= 0`, `|Q'|^2 <= M R/(R - b0)^2`,
so `K <= c_k R/(2 (R - b0)^2)`. Therefore

    c_k/(R + b0) - c_k R/(2 (R - b0)^2) <= u <= c_k/(R - b0).

For `R >= 6 b0` the left side is `c_k (R^2 - 5 b0 R + 2 b0^2)/(2 (R + b0)(R - b0)^2) >= (2/21) c_k / R`
(the numerator is positive from `5 b0`; the root is `b0(5 + sqrt 17)/2 ~ 4.56 b0`). With
`c_min <= c_k <= c_max`,

    (2/21) c_min / R_n  <=  u_n  <=  c_max / (R_n - b0)  <=  (6/5) c_max / R_n.         (P-soft)

**Checked:** `the_soft_pinch_at_a_far_turn` (all masses, no gate, no order of gaps, no history).

The sharp form uses the strict nearest pair `R_n >= 8 b0`: `Phi >= 8 c_k/(9 R_n)` and
`K <= 32 c_k/(49 R_n)`, so `u_n >= (8/9 - 32/49) c_k / R_n = 104 c_k/(441 R_n)`.
**Checked:** `the_sharp_pinch_at_a_far_turn` and
`the_sharp_lower_constant_is_eight_ninths_minus_thirty_two_over_forty_nine`.

## 3. The two equivalences (Parts C and D)

**Margin floor <=> radius ceiling.** `u_n R_n >= c_lo c_min` and `R_n <= D` give
`u_n >= c_lo c_min/D`. Conversely `u_n R_n <= c_hi c_max` and `u_n >= e` give
`R_n <= c_hi c_max/e`. **Checked:** `a_radius_ceiling_gives_a_margin_floor`,
`a_margin_floor_gives_a_radius_ceiling`.

**Turn radius <=> diameter.** At a turn `R - b0 <= diam <= R + b0` (J5). So `sup_n R_n < infinity`
iff `sup_t Rmax < infinity`. **Checked:**
`the_turn_radius_and_the_diameter_differ_by_at_most_b0`.

**Kind O.** If `sup_n R_n = infinity` then (P-soft) gives `u_n <= c_hi c_max/R_n -> 0` along
`R_n -> infinity`, and `u_n > 0` always, so `inf_n u_n = 0`. **Checked:**
`a_large_radius_forces_a_small_margin`, `kind_o_has_the_two_sided_pinch`. The upper side is the
"pinch": `u_n R_n` stays between two constants, so **no inequality on `u` alone** can separate kind
B from kind O. This is the sharper no-go of `CORE-c5-s2tail` section 4.

Assembled: **Checked:** `margin_iff_bounded_turn_radii_iff_bounded_diameter`.

The empty and finite turn sequences are handled by J-seq (as in `b4-m2-transfers-uniform-turn-sandwich`
section 6): `sup` over the empty set is `0 < infinity`, so the bounded branch and a vacuous margin
hold; a finite sequence has a finite maximum.

## 4. No turn is a kink (Part E)

Beyond the section `S` the maximizing body is strictly unique. Write `D` for the largest gap. At a
time with `Rmax > S >= 2 b0/delta` one has `D >= Rmax > 2 b0/delta`, i.e. `D delta > 2 b0`, and
then `D - b0 > b0 + (1 - delta) D` (algebra: both sides reduce to `delta D > 2 b0`). With the far
body's distance `R_{k'} >= D - b0` and each pair member's `R_i <= b0 + (1 - delta) D`, this gives
`R_{k'} > R_i` and `R_{k'} > R_j` strictly. So `Rmax` is locally a single smooth `R_k`, and a turn
is a genuine apocentre `R' = 0`, `R'' <= 0` of one body. **Checked:**
`the_far_body_is_strict_beyond_the_section`, `no_turn_is_a_kink`.

Consequences for the task's "no unexamined kink or hysteresis/true-change identification":

* **Kink turns.** The Rmax-turn definition would include a turn that sits on a pair change (a corner
  of `Rmax`); beyond `S` there are none (just shown), and between turns the far body may change,
  which the definition absorbs (each turn is a local max of `Rmax`, its far body read off at that
  instant). So no corner case is dropped. This closes, for M1/M2, the kink that K3 left to M2
  (`r2-g4-ledger-K3`, join 3), via `b4-m2-transfers-section-and-kink-repair` Lemma 5.1.
* **Hysteresis vs true changes.** K4 distinguishes the hysteresis rule (note-107/H3) from "true
  changes" (times two gaps are equal and minimal). The global-turn theorem uses **neither**: a turn
  is a local maximum of `Rmax`, a property of the flow alone. There is no monitoring rule to
  identify, and no switch state to read. So the "hysteresis/true-change identification" is not left
  open — it is not an input.

## 5. All 195 levels, and gate-independence (Part F)

The tree counts 195 levels of `data/what_staying_needs.csv`. By the switch-gate table, 12 are gated
and 183 are not; of the 12, 7 have all three middle bodies gated (`314, 341, 376, 1102, 1544, 1947,
1987`) and 5 have exactly one (`101, 551, 1059, 1320, 1561`). **Checked:**
`the_level_count_is_195` (`7 + 5 + 183 = 195`).

The global-turn theorem's hypotheses are the masses, `E < 0`, NOHIT and NFD; its conclusion is a
statement about `sup_n R_n`, `u_n`, `c_min`, `c_max`. **None mentions the gate, a switch count, or
the hysteresis rule.** So every one of the 195 levels — the 7 fully gated, the 5 one-gated and the
183 ungated — satisfies the same dichotomy and the same pinch, with no separate case. **Checked:**
`the_theorem_is_gate_independent`.

The gated cases are therefore **subsumed**, and verified separately only as a consistency check:

* The 7 fully gated levels: K4 proved `N_ch <= 1` there, conditional on the gate mechanics H1, H2.
  The global-turn theorem gives the margin on these levels without H1/H2; the finite count is not
  needed for the margin.
* The 5 one-gated levels: K4 left changes through the third pair open. The global-turn theorem
  covers them (the pair is free to change), so nothing is left open here.
* The 183 ungated levels: K4 was open; the global-turn theorem covers them.

## 6. Why this replaces K4 (the point of the leaf)

K4 (`M2.FINITE_CHANGES`) asked for one of: **(A)** a finite switch count `N_ch(x)` computable from
`x`; or **(B)** a summable loss `eps_i` with `sum eps_i < u_0` and a margin above the sum. K4 showed
that (A) is **false** for real data (the figure-eight changes the nearest pair six times a period,
so infinitely often; quoted Chenciner-Montgomery, not read), and that (B) is open and, on the
ungated levels, blocked by the fact that the drift between switches is not summable.

The global-turn theorem needs **neither (A) nor (B)**. The margin is read off `sup_n R_n`; it does
not accumulate per-switch losses, and it does not count switches. The figure-eight is irrelevant to
it for two reasons: it has `L = 0`, so it is not a bounded-radius example that the pinch would
need to bound (`u_n R_n` is bounded by the pinch regardless of how often the pair changes); and,
more basically, the theorem does not assert a finite count, so an orbit with infinitely many changes
is not a counterexample to it. The figure-eight is used here only as a **warning** against the old
universal finite-switch requirement, not as a premise.

So D's margin obligation, for the same-pair and the pair-change cases alike, is **exactly** the
bounded-diameter statement `sup_n R_n < infinity`. That is the residual `m1-margin-r27`, and it is
the same statement as the bounded half of the trichotomy (node M1/M2 and `Q_II`).

## 7. Per exact start: the two certificates (Part IV)

Combining Parts C, D and G, every start with `E < 0`, NOHIT and NFD returns **exactly one**
certificate. **Checked:** `the_B_O_P_split_is_total_and_exclusive`.

* **B certificate (bounded alternative).** A finite `D < infinity` with `sup_n R_n <= D`, hence
  `diam <= D + b0`, and the common margin `u* = (2/21) c_min/D` (or the sharp `104 B_min/(441 D)`).
  Equivalently a **compact forward-invariant set `J`** through `x0` with every gap `>= d`
  (`b4-r-return-diameter-trichotomy-assembly`, Lemma 6.1). This is the structural
  invariant/certificate the task asks to supply on the bounded branch. Per `c2-m1-c4`, `J` must be a
  **non-open, per-start** certificate: no certificate open in the start can exist unless a compact
  forward-invariant set with interior exists (an open set of non-wandering points), and near the
  GMPS set it cannot exist at all. A periodic orbit, an exact torus through `x0`, or a hyperbolic
  set with an explicit bounded part are the shapes of `J`.
* **O certificate.** `sup_n R_n = infinity`, infinitely many turns with `R_n` unbounded, `inf u_n =
  0`, and the pinch `104 B_min/441 <= u_n R_n <= B_max/(1 - b0/R_n)`. Hand the start to node O
  (O1-O3).
* **P certificate.** `liminf_n R_n = infinity` (final departure), for a fixed inner pair or with
  changes. Hand the start to node P (P1-P3). Under P the pinch is not the issue (the diameter is
  unbounded for a different reason).

**The remaining open step** is deciding *which* certificate a given exact rational start admits.
This is named `Q_II` (frozen Case II) and its P and non-frozen forms. No rational start is decided
by this leaf or by any leaf in the tree; the real-start kind-O evidence is conditional on unread
parts of GMPS (Part 8, S3).

## 8. Relation to c1, c2, and the other m1-margin leaves

* **c1 (drift and one margin for all trips).** c1's obstruction is that each trip loses a constant
  times `S^-3/2`, so summing the losses diverges. The global-turn theorem uses **no summing**: the
  margin is a function of `sup_n R_n`, not of a sum of per-trip losses. So the global-turn route
  removes c1 from the path of D in the same way it removes K4. What c1 becomes is the bounded-radius
  statement `sup_n R_n < infinity`, which is `Q_II`.
* **c2 (structural argument for M1).** The global-turn theorem **is** the structural statement for
  M1: the margin is equivalent to bounded diameter, for the same pair and with pair changes. c2's
  open core is unchanged: no invariant, Lyapunov function or monotone quantity is found; the
  equivalence does not prove boundedness. This leaf sharpens c2 rather than closing it.
* **Same pair on consecutive trips (M1 proper).** When the pair does not change, `c_k = B_k` is
  fixed and the theorem reduces to `c2-m1-a1` (frozen sandwich `(275/686) B <= uR <= (345/343) B`),
  with the pinch constants the same. `c2-m1-a1` is the frozen special case of Part C.
* **Planar and equal-inner-mass cases.** Nothing in Parts B-D uses `m_i != m_j` (`alpha beta <= 1/4`
  is the worst case) or the dimension (`J-tri`, the Hessian/tide bounds and the Jacobi split hold in
  any dimension). So both are covered. The oscillatory **counterexamples** are, however, unequal-pair
  for GMPS and equal-pair only conditionally (`c2-m1-b5`, Melnikov).
* **GMPS joins.** GMPS give real planar starts with a fixed unequal inner pair and `liminf u = 0`
  (kind O), so M1 does not hold for all real starts. This is quoted (S3), conditional on unread
  parts of GMPS Propositions 6.4-6.5, and reaches no rational start.
* **The M2 interface.** This leaf is the M1 reading of `b4-m2-transfers-all-pair-trichotomy`; the
  two agree word for word on the Rmax form. The S2 gap-floor interface `NB(d, S1)` and the pair
  identity `ID` at the next launch are **different** nodes and are not touched here.

## 9. Sorries, and what stays unshown

`--sorries` on the program lists exactly four:

* `which_alternative_holds_for_a_rational_start` — **open (the core).** The per-start B/O/P
  decision; `Q_II` and its forms. No rational start decided.
* `a_finitely_given_invariant_certificate_for_the_bounded_branch` — **open.** Node A / Herman's
  question: a finitely-given `J` for a general non-symmetric rational start.
* `the_gmps_oscillatory_real_starts_populate_kind_o` — **quoted.** GMPS and the equal-mass Melnikov
  leaf; unread parts of GMPS.
* `the_turn_sandwich_and_trichotomy_are_imported` — **cited.** The turn sandwich and Rmax trichotomy
  of the m2-transfers leaves; their calculus sorrys (Taylor remainder, mean-value inequality) stand.

The first two are genuine open problems. The last two are imports of checked (or quoted) material
from sibling leaves. Hand joins J1-J7 and J-seq are listed in section 0.

## 10. Summary

* **Proved (conditional on J1-J7 and J-seq), checked by chemlean:** the soft and sharp turn pinch;
  the equivalence "common margin iff bounded turn radii iff bounded diameter" for all masses,
  planar or spatial, equal or unequal inner masses, with pair changes; the kind-O two-sided pinch;
  the strict far body and no-kink fact beyond `S`; the 195-level bookkeeping and gate-independence;
  the total and exclusive B/O/P split.
* **Retired from D's path:** the K4 finite-switch requirement (A) and the summable switch loss (B),
  and the note-107 gate. The hysteresis/true-change identification is not an input.
* **Open:** the per-start B/O/P decision (`Q_II`), and the finitely-given invariant certificate
  (node A). No rational start is decided. `strict_closed = false`.

## 11. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-08-global-turn-m2.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-08-global-turn-m2.chem.py
```

Both report:

    b4-m1-margin-positive-08-global-turn-m2: the global-turn theorem on all 195 levels checked;
    4 named sorries (the per-start B/O/P decision, the finitely-given invariant certificate, the
    quoted GMPS/Melnikov oscillatory starts, the imported turn sandwich and trichotomy).
    b4-m1-margin-positive-08-global-turn-m2.chem.py: not finished (20 theorems; resting 5 on sorry,
    11 on assumptions)

No false claim; no float run. Full checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`)
were not run: no file there changed. No other file was edited; nothing was committed.
