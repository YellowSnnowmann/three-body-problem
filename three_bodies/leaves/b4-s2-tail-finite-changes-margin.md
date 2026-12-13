# b4-s2-tail-finite-changes-margin: the finite-accounting route for S2's tail

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers residual ids
**s2-tail-r37** (turn-margin formula / m2 sandwich), **s2-tail-r38** (K3), **s2-tail-r39** (K4
ledger, finite pair changes or a summable loss). Program:
[b4-s2-tail-finite-changes-margin.chem.py](b4-s2-tail-finite-changes-margin.chem.py).

**Status: refuted (for K4), proved-conditional (for M2f and K3).** The lemma bundles K4 with the
turn-margin formula (M2f) and K3. M2f and K3 are exact and are kept (sections 3-4). The work of this
rewrite is a **precise obstruction for K4** in place of the earlier reduction (section 5):

* Route A (a computable finite `N_ch`) is **false** as a universal statement (the figure-eight).
* Route B (a summable loss at the changes) is **not a smaller obligation**: read at the turns it is
  **equivalent to the margin dichotomy** `MG <=> BR`; read at the changes with the loss clamped it is
  **false** (the figure-eight drops its pair energy at every change, recurrently).

So neither disjunct serves, and the lemma's premise ("only exact finiteness or summability can
serve") is itself false: both fail. The correct replacement for the ledger row `M2.FINITE_CHANGES` is
the margin dichotomy `MG <=> BR` (B4/B5), which is the open core `Q_II = BR = P = Herman`. Proving
route B **is** proving the core, not a route around it (checked in
`route_b_bounds_every_turn_radius`).

Nothing here is strict-closed: J-split and J-taylor are hand joins, the figure-eight is quoted, its
jump and no-turn facts are float evidence, H and RETURN are unproved, and the core is open.

## 1. The lemma, made precise

Setting (G = 1). Masses `m_a > 0`, exact rational start, `E = -W < 0`, NOHIT(d): every gap `>= d > 0`
for all `t >= 0`, so the motion is analytic and global; NFD: `liminf diam < infinity`.
`Sigma = m1 m2 + m1 m3 + m2 m3`, `b0 = Sigma/W`. For a nearest pair `{i,j}` with far body `k`:
`q = x_j - x_i`, `r = |q|`, `M_p = m_i + m_j`, `n = m_i m_j/M_p`, `f = m_k M_p/M`, `alpha = m_j/M_p`,
`beta = m_i/M_p`, `Y = x_k - cm_ij`, `R = |Y|`, `d_i = |Y + alpha q|`, `d_j = |Y - beta q|`,
`B_k = m_k M_p`, `u = E_pair(i,j) - E`. A **turn** is a time with `R > S` that is a local maximum of
`Rmax = max_k R_k`. `R_n = Rmax(t_n)`, `u_n = u(t_n)`.

The three claims, in the words of the task.

**(M2f) The turn-margin formula.** "`u` between two multiples of the Kepler term `c/R` (Jacobi energy
split plus Taylor remainder)." For the far body `k`, `c = B_k`: `(37/50) B_k/R <= u <= (101/100) B_k/R`.

**(K3) A diameter bound gives a common margin, and back.** A bound `R_n <= D` gives one `u_* > 0` at
every turn; a common `u_*` gives a bound on every `R_n`. The kink case (a maximum on a change of the
nearest pair) is closed beyond `S1` by the strict-pair fact.

**(K4) Finite changes, or a summable loss.** "A computable bound `N_ch` on the number of pair changes
from `E`, NOHIT and the masses, **or** a summable loss at the changes." Caveat: no *soft*
finite-changes bound exists (the figure-eight), so only exact finiteness or summability can serve.

Two marginal definitions are used below, and the distinction matters.

* **MG.** A common turn margin: some `u* > 0` with `u_n >= u*` at every turn.
* **BR.** `sup_n R_n < infinity`. By the B4/B5 dichotomy, `MG <=> BR <=> bounded diameter`.

## 2. Sources, read or quoted

| Source | Status |
| --- | --- |
| `m2-turn-margin-formula.md` | **read in full.** Sections 1-4 are the split and the tide. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read in full.** Directions A and B; the pair floor is not used. |
| `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` | **read in full.** The figure-eight refutation, the gated-level count, B1-B7. |
| `b4-s1-excursions-k3-turn-margin.md` | **read in full.** K3 with the kink case closed; `104/441`. |
| `b4-s2-tail-b4-finite-turn-margin-no-carry.md` | **read in full.** The margin as a state function; `MG <=> BR`. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md`, `c5-s2tail-B5-what-is-left-of-the-margin-core.md` | **read in full.** The pinch and the `MG <=> BR <=> bounded diameter` dichotomy. |
| `CORE-c5-s2tail.md`, `CONTINUE.md`, `LEAF_B.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | **read.** The tree, the c5 verdict, the s2-tail residual index (r30-r39). |
| Chenciner and Montgomery, figure-eight | **quoted from memory, not read.** The existence, the period, and the six pair changes a period. |
| GMPS, Zhao, Fejoz, Herman, Mather | **quoted only**, where a leaf names them. Nothing here rests on them. |

The float run in section 6 is **evidence, not proof**; it is recorded so the reader can see the
figure-eight numbers, and it is a `sorry` where it is used.

## 3. The turn-margin formula (M2f) — proved, on J-split and J-taylor (r37)

At a nearest pair with far body `k`, in the centre frame,

    E = E_pair + (f/2)|Y'|^2 - Phi,   Phi = m_k (m_i/d_i + m_j/d_j),   u = E_pair - E = Phi - (f/2)|Y'|^2.

Split the pull as `Phi = B_k/R + tau`, where `tau = B_k [beta (1/d_i - 1/R) + alpha (1/d_j - 1/R)]` is
the tide. **J-split** (hand) gives the identity; at a turn `R' = 0`, so `|Y'| = h/R` and the outer
kinetic term is `Tout = f h^2/(2 R^2)`. **J-taylor** (hand): the Hessian of `1/|x|` has operator norm
`2/|x|^3`, so `|tau| <= B_k alpha beta r^2/(R - rho r)^3 <= B_k r^2/(4 (R - r)^3)`.

Under `R >= 8r` (beyond `S1`): `r^2/(R-r)^3 <= 8/(343 R)`, so `|tau| <= 2 B_k/(343 R) <= B_k/(100 R)`.
Under `R >= 2 h^2/(G M)`: `Tout <= B_k/(4 R)`. Then, with `w = B_k/R`,

    u = w + tau - Tout,   so   (1 - 1/100 - 1/4) w <= u <= (1 + 1/100) w,   i.e.   37/50 w <= u <= 101/100 w.

The program checks every constant exactly: `the_lower_and_upper_multiples_are_exact` (`37/50`,
`101/100`), `the_tide_is_within_a_hundredth_of_the_kepler_term` (`8/343`, `2/343 <= 1/100`),
`the_turn_margin_is_between_two_multiples_of_the_kepler_term` (the linear sandwich from the given
`|tau| <= w/100`, `0 <= Tout <= w/4`), and `the_turn_margin_formula_sharpens_the_k3_edge`
(`37/50 >= 104/441`, `101/100 <= 8/7`: M2f is the tighter pinch). `37/50 = 0.74`, `101/100 = 1.01`,
so the margin is pinned to within `101/74`. This is the "two multiples of the Kepler term `c/R`".

## 4. K3, both directions, with the sharper constants (r38)

**Direction A (a diameter bound gives a common margin).** At every turn `u R >= (37/50) B_min` by M2f
with `B_k >= B_min`; if also `R_n <= D` then `u_n >= (37/50) B_min/D =: u_* > 0`. Program:
`a_diameter_bound_gives_the_common_margin`. This uses only the turn state and the diameter bound; no
gate, no switch, no pair floor.

**Direction B (a common margin gives a radius ceiling).** At every turn `u <= (101/100) B_k/R` by M2f,
so a common `u_n >= u_* > 0` gives `R_n <= (101/100) B_k/u_* <= (101/100) B_max/u_*`. Program:
`a_common_margin_gives_the_radius_ceiling`. The tide form has **no additive `b0` term**; K3's own
ceiling `R_n <= b0 + B_max/u_*` (from the cruder `u <= B_k/(R-r)`) is a valid alternative.

**The kink case (J-kink).** Beyond `S1 = 8P/e` the nearest gap is `r <= P/e <= R/8`, so the nearest
pair is **strict** and locally constant, and `Rmax` equals one smooth `R` there; a maximum of `Rmax`
on a change of the nearest pair does not arise. This is B5 section 3 / K3 Lemma 5.1, a join by
reading. So direction B needs no fixed-pair convention.

**Interfaces, left to the H fleet.** K3 rests on **H** (one `D_max`, uniform over safe prefixes) and
**RETURN** (every excursion beyond `S1` turns). Neither is proved here; the program names them.

## 5. K4: the obstruction (r39)

K4 offers a disjunction. Route A: a map `x -> N_ch(x)`, computable from `E`, NOHIT and the masses,
bounding the number of pair changes. Route B: a loss charged at each change, summable, with the
margin above its sum. The caveat says no *soft* bound exists, so "only exact finiteness or
summability can serve". The obstruction is that **neither disjunct serves**.

### 5.1 Route A is false as a universal statement

The figure-eight of Chenciner and Montgomery (equal masses, `G = 1`) is periodic, collision-free,
`E < 0`, so NOHIT holds; the middle body passes from one pair to the other six times a period, so the
nearest pair changes infinitely often. Hence **no** computable `N_ch` from `E < 0`, NOHIT and the
masses bounds the changes of every orbit. Program: `the_figure_eight_has_six_pair_changes_a_period`,
a **quoting** sorry (the theorem was not read; the float run is evidence only). Route A is true on the
7 fully gated levels (`N_ch <= 1`, the note-107 gate forbidding a change between a gated body's two
pairs) and open on the other 188; that classification is unchanged here.

### 5.2 Route B, read at the turns, is exactly the open core

Read at the turns, route B is: a carried lower bound `U` for the turn margin with `U + S = u_0`
(`S` the total loss), `0 <= S <= s_max < u_0`. Then

* **route B ⟹ MG.** `theorem route_b_keeps_the_margin_positive`: `u = u_0 - S >= u_0 - s_max > 0` at
  every turn, so `u* := u_0 - s_max > 0` is a common margin.
* **MG ⟹ route B.** `theorem a_positive_margin_is_a_one_step_summable_loss`: charge `eps = u_0 - u*`
  once (`eps >= 0`, `eps < u_0` because `u* > 0`); the carried value is `u_0 - eps = u* <= u` at every
  turn, so a loss with sum `u_0 - u* < u_0` exists.

Together these are the equivalence **route B <=> MG**. Since `MG <=> BR` (B4/B5), route B is
equivalent to `BR = Q_II =` statement P `=` Herman — the open core. The program makes the direction
that matters concrete: `route_b_bounds_every_turn_radius` shows that route B (via
`route_b_keeps_the_margin_positive`) plus the upper half of M2f gives `R_n <= (101/100) B_max/u*`, the
bounded-turn-radius half of the dichotomy. **Proving route B is proving the core.** So route B is not
a "surviving smaller form"; closing it and closing `Q_II` are the same act.

### 5.3 Route B, read at the changes with a clamped loss, is false

Route B is written at the changes (K4 section 6, B6): eps_i >= max(0, J_i) + (drift of the held
pair's margin over the interval from t_i to t_{i+1}), with sum eps_i < u_0, where J_i = E_old - E_new
so `max(0, J_i)` is the downward jump. Read with the loss *clamped* to the downward part (the reading
in which it is an additive loss accounting), the change-frame route B requires

    sum_i max(0, J_i)  <  u_0.

On the figure-eight every change lowers the pair energy, `J_i > 0`, and the changes recur each period
(section 6), so `sum_i max(0, J_i)` **diverges** and no such `eps` exist. Program:
`a_period_of_negative_jumps_has_a_positive_clamped_sum` (a period of `p >= 1` positive jumps has
clamped sum `>= p * j > 0`) and `a_recurrent_loss_uses_up_the_margin` (`for_each_n`: a loss `>= c > 0`
at each of `count` changes drives the running loss `s >= u_0`, i.e. the carry `u_0 - s <= 0`).

### 5.4 Why route B's truth depends on the reading, and B6 is ill posed

If the drift term in B6 is taken **signed**, then over one period of a periodic orbit it telescopes to
`-sum_i J_i`, and the period sum of the requirement is `sum_i max(0, J_i) - sum_i J_i`, which equals
`sum_i max(0, -J_i)`, the total of the *rises*. When every jump drops the margin (the figure-eight),
that is `0`: route B holds, and it is exactly MG (§5.2). If the drift is **clamped** to the downward
part, the period sum is `sum_i max(0, J_i) > 0` and diverges (§5.3): route B is false. So B6 as
written is **not well posed** — its truth is an artifact of an unstated sign convention — and in the
reading that makes it a loss it is false. Program: `the_loss_sum_over_the_changes_is_summable` is
the named sorry that records this, marked ill posed rather than open.

### 5.5 So the disjunction is empty, and the specimen is a textbook orbit

Route A is false (universally). Route B is either the open core (§5.2) or false (§5.3). A route that
supplies a finite total loss when there are finitely many changes is `route_a_implies_route_b`
(`s <= N_max L_max < infinity`), so route A is a special case of route B; a disjunction whose first
disjunct is false and whose second is false-or-the-core cannot serve the lemma. The correct
replacement for `M2.FINITE_CHANGES` is the state-function margin `(2/21) c_min/R_n` and the dichotomy
`MG <=> BR`, which `b4-s2-tail-b4-finite-turn-margin-no-carry.md` and the m0-ledger-join leaf already
record; the margin is read at the turn state alone
(`the_margin_is_read_at_the_turn_state_alone`) and needs no change count. K4 survives only for the
pair identity at the next launch (ID), a different consumer, owned by the S2 all-time core.

## 6. The figure-eight numbers (float evidence, not proof)

Simo's initial data (eight digits), equal masses 1, `G = 1`; `scipy` DOP853, rtol and atol `1e-13`.
Run in the scratchpad, not stored in the repo.

| Quantity | Value |
| --- | --- |
| `E` | `-1.28714199` |
| pair changes | 5 or 6 a period (a change sits on the period boundary); 23 in 4 periods |
| `J = E_old - E_new` at a change | `+1.9e-5` to `+4.9e-5`, **all positive** (every change drops the margin) |
| clamped period loss `sum max(0, J_i)` | `~1.3e-4` a period, recurring |
| carried margin `E_pair - E` at a change | `~1.1968` (positive, bounded) |
| `Rmax` over a period | `[1.500, 1.622]`, below any admissible section `S >= S1` |

Two consequences. (i) The clamped change-frame loss diverges
(`every_figure_eight_change_drops_the_pair_margin`, a float-evidence sorry). (ii) The figure-eight has
**no turns** (its `Rmax` stays below the section), so the turn-margin machinery is **vacuous** on it
(`the_figure_eight_never_reaches_the_section`, float evidence). The figure-eight therefore sits in the
*unturned* compact tail — exactly S2's open case (b) — and shows that the turn margin cannot stand in
for the tail certificate even on a textbook orbit. This is the honest wedge between the margin route
(which handles turned excursions) and the tail floor `NB(d, S1)` (which is still needed).

## 7. Joins made by reading, and every sorry

Hand joins no program checks:

* **J-split.** The Jacobi energy split at a turn. Hand; `m2-turn-margin-formula` section 1, B4 J1/J2.
  Sorry `the_jacobi_energy_split_at_a_turn`.
* **J-taylor.** The Taylor remainder of the tide. Hand; `m2-turn-margin-formula` section 2. Sorry
  `the_taylor_remainder_of_the_tide`.
* **J-kink.** Beyond `S1` the nearest pair is strict, so `Rmax` is smooth and a maximum is a turn of
  one `R`. B5 section 3 / K3 Lemma 5.1. Used, not a separate sorry.
* **H5.** The figure-eight has six pair changes a period. **Quoted**, not read. Sorry
  `the_figure_eight_has_six_pair_changes_a_period`.
* **H6.** The figure-eight drops its pair margin at every change, recurrently. **Float evidence.**
  Sorry `every_figure_eight_change_drops_the_pair_margin`.
* **H-no-turn.** The figure-eight never reaches the section. **Float evidence.** Sorry
  `the_figure_eight_never_reaches_the_section`.
* **B6.** The loss sum over the changes. Shown ill posed, not merely open. Sorry
  `the_loss_sum_over_the_changes_is_summable`.
* **H, RETURN.** The K3 interfaces. Unproved. Sorry `uniform_safe_prefix_diameter_and_return`.
* **J-open.** The bounded-turn-radius core `sup_n R_n < infinity` (`Q_II = BR = P = Herman`). **Open.**
  Sorry `the_bounded_turn_radius_core`; it is the half route B is equivalent to.

No pair floor is used. Every number checked in the program is an exact `Fraction`; no float enters a
claim.

## 8. Residuals covered

| ID | Statement | Status here |
| --- | --- | --- |
| s2-tail-r37 | turn-margin formula / m2 sandwich | **proved** on J-split and J-taylor (section 3): `37/50 w <= u <= 101/100 w`. |
| s2-tail-r38 | K3 | **proved-conditional** on H, RETURN (section 4), with the sharper constants; kink by J-kink. |
| s2-tail-r39 | K4: finite changes or summable loss | **refuted as a disjunction** (section 5): A false universally (figure-eight, quoted), B equivalent to the open core (turn reading) or false (change reading, float evidence); the ledger row is replaced by `MG <=> BR`. |

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-finite-changes-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-finite-changes-margin.chem.py
```

Result: `not finished (22 theorems; resting 8 on sorry, 10 on assumptions)`, no false step.
`--sorries` lists exactly the eight named in section 7. The "assumptions" are the `given` hypotheses
of the arithmetic theorems. `ruff check` and `ruff format --check` pass on the file. No other file was
edited; chemlean was not modified; the main checkout and other worktrees were not touched; nothing was
committed.

## 10. Summary

* **Proved (exact, on J-split and J-taylor):** M2f `37/50 w <= u <= 101/100 w`, the tighter pinch
  (`37/50 >= 104/441`, `101/100 <= 8/7`); K3 both directions with these constants (on H, RETURN).
* **Proved (exact), the new content:**
  `route_b_keeps_the_margin_positive` and `a_positive_margin_is_a_one_step_summable_loss`: route B,
  at the turns, is **equivalent to MG**; with `MG <=> BR` it is the open core.
  `route_b_bounds_every_turn_radius`: route B implies the bounded-turn-radius half — no route around
  the core. `a_period_of_negative_jumps_has_a_positive_clamped_sum` and
  `a_recurrent_loss_uses_up_the_margin`: the clamped change-frame loss has a positive period sum and
  diverges. `route_a_implies_route_b`: route A is a special case of route B.
* **Refuted / evidence:** route A is false universally (figure-eight, quoted). The figure-eight drops
  its pair margin at every change, recurrently (float evidence). The figure-eight has no turns (float
  evidence), so the turn margin is vacuous there.
* **Obstruction.** K4's disjunction is empty: A is false, B is the open core or false. The lemma's
  premise ("only finiteness or summability can serve") is false; the ledger row `M2.FINITE_CHANGES`
  must be replaced by `MG <=> BR`, already recorded by the B4/B5 leaves. K4 is needed only for ID.
* **No node closes.** Strict closure would need the figure-eight read (not quoted), H and RETURN
  proved, the core settled, and a second-agent check.
