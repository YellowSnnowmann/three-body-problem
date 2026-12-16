# b4-m2-transfers-all-pair-trichotomy: the complete T/A/V package, and its Rmax form with pair changes

Group `m2-transfers`, residual ids **m2-transfers-r30** (the trichotomy) and **m2-transfers-r31**
(B4). Program:
[b4-m2-transfers-all-pair-trichotomy.totum.py](b4-m2-transfers-all-pair-trichotomy.totum.py).
Serves node M2 of [LEAF_B.md](../../LEAF_B.md) and the parent trichotomy.

**Status: proved-conditional.** The frozen Theorem T/A/V package and its Rmax form (the nearest
pair free to change) are proved, with the explicit section `S = max(S1, 6 b0, 2 b0/delta)` and no
gate and no switch hypothesis. Both outputs of the trichotomy are stated as certificates. Everything
rests on the hand joins `J1` to `J7` listed below; two open questions (`Q_II`, and whether any O
orbit exists) are named and not weakened. `strict_closed = false`: the joins are not machine-checked
and the two questions are open. No rational start is decided.

The program runs and reports `not finished (38 theorems; resting 15 on sorry, 26 on assumptions)`.
`--sorries` lists exactly nine: `J1` to `J7`, `is_kind_O_empty_Q_II`, and
`an_explicit_non_frozen_O_orbit`. No false claim; no float run.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Sections 1 to 4 (Theorem T), 8 (Theorems A, V) are Part I. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full.** Its Lemma B4 and Proposition B4' are Part II. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full.** Its facts B1-B4, Theorem 4.1 and Corollary 5.1 are Part III. |
| `b4-m2-transfers-section-and-kink-repair.md` (all) | **read in full.** Its Lemmas 3.1, 3.2, 4.1-4.3, 5.1-5.3 (the section and the kink exclusion) are used in Part II. |
| `b4-m2-transfers-uniform-turn-sandwich.totum.py` (all) | **read in full.** Its two turn sandwiches and the three-valued `B_min/B_max` form are the arithmetic of Part III. |
| `m2-frozen-reduces-to-M1.md` (all) | **read in full.** The frozen reduction, the Case I/II split, and the escaping Case II start. |
| `b4-r-return-diameter-trichotomy-assembly.md` (all) | **read in full.** Its pointwise sandwich (3) with the constant `104/441` is Part III. |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` (all) | **read in full.** Its Prop 2 (the dichotomy and the pinch) is the same statement as this file, at the parent level. |
| `CORE-c5-s2tail.md` (all) | **read.** The verdict on core c5; the open items `NB`, `Q_II`, `ID`. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` (group 7) | **read.** |
| `b4-m2-transfers-jacobi-chart-and-energy.md`, `...-dwell-and-reentry-interface.md` | **read (head).** The Jacobi change and the re-entry floor; nothing here rests on them. |
| note 107 (the gate), notes 183, 184, the O literature (Sitnikov, Chazy, Alekseev, Llibre-Simo, GMPS, Zhao, Fejoz, Herman) | **not read.** The gate is dropped here; the literature is named only where the open items live. Nothing rests on any of them. |

Joins that no program checks. `J1` to `J7` are the joins of the frozen leaf (`J2` to `J7` there),
with its `J2` split into the Jacobi equations (`J1` here) and the energy split (`J2` here), and its
gate `J1` dropped in the Rmax form and replaced by the energy bound Lemma 2.1. Every one is either
hand calculus, hand real analysis, or a reading.

1. **J1. The Jacobi equations.** `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`, `F(x) =
   x/|x|^3`, and `R R'' = |Q'|^2 - R'^2 + Q.Q''`. Hand calculus. Holds for every choice of far body
   and uses no gate.
2. **J2. The energy split.** With the centre of mass at rest, `E = E_pair + nu |Q'|^2/2 - Phi`, so
   `u = Phi - K`. Hand algebra.
3. **J3. Turns from maxima.** A local maximum of `Rmax = max_k R_k` is a local maximum of one `R_k`;
   an interior maximum of a `C^2` function of one variable has `R' = 0` and `R'' <= 0`. Hand real
   analysis.
4. **J4. Final departure.** "Final departure" means `Rmax -> infinity` (a limit speed that is
   positive or zero). Read from `the_end_state` and `fact_what_is_left`; section 4 of B4 shows it is
   the same as `Rmax -> infinity`.
5. **J5. The Jacobi split of `L` and `T`.** `L = mr q x q' + nu Q x Q'` and `Tk = mr |q'|^2/2 +
   nu |Q'|^2/2`; `L` and `E` are conserved. Hand.
6. **J6. The pair equation.** `q'' = -mu q/|q|^3 + tau`, the tide bound `|tau| <= 2 m_k |q|/(R -
   |q|)^3`, the far-force bound `|Q''| <= M/(R - b)^2`, and `e' = q'.tau`, `(q.q')' = 2 e + mu/|q| +
   q.tau`. Hand calculus.
7. **J7. The window.** Global existence under no hit; on `[t_n, t_n + R_n]` the Taylor remainder
   with integral form and a continuity argument keep `R >= 3 R_n/4`; integrating the pointwise
   bounds over the window closes the virial. Hand.

Two more items are joins made by reading: the definitions of `turn`, `Rmax`, `u`, `b0`, `delta`, `S`
(taken as B4 and section-and-kink-repair state them), and the two mechanical leaves
`b4-m2-transfers-uniform-turn-sandwich` and `b4-m2-transfers-section-and-kink-repair`, which
independently discharge the turn arithmetic and the section/kink facts. The facts used here are
re-derived in the program anyway, so nothing rests on an unread step.

## 1. Setting and notation

`G = 1`, masses `m_1, m_2, m_3 > 0`, centre of mass at rest, `E = -W < 0`. **NOHIT(d):** every gap
is `>= d > 0` for all `t`, so the motion is global, analytic and collision-free. **NFD:** no final
departure, `liminf_t diam(t) < infinity` (`diam` the largest gap). Put

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a / (m_a + m_b)   in (0, 1/2],
    S = max(S1, 6 b0, 2 b0/delta),   Rmax(t) = max over the three pairs {a,b} of R_ab(t).

For the pair `{i,j}` with third body `k`: `mu = m_i + m_j`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `c_k = m_k mu` (= `B_k`), `u = E_pair(i,j) - E`.

A **turn** is a time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`; `R_n = Rmax(t_n)`.
The **far body** of a turn is the third body of the strictly nearest pair (Lemma 2.2). `c_min`,
`c_max`, `B_min`, `B_max` are the extrema of `c_k = B_k` over the three choices of `k`. Note
`c_k = B_k` exactly, so the two names below are the same number.

## 2. Part I: the frozen T/A/V package (joins J1-J7)

Fix the pair `{i,j}` and far body `k`, with `r = r_ij <= b` and `R = R_k`. Write
`Phi = m_k(m_i/r_ik + m_j/r_jk)` for the pull of `k` on the pair, and `K = nu |Q'|^2/2` for the
outer kinetic energy.

**(U).** `E = E_pair + K - Phi`, so `u = Phi - K <= Phi`. Since `r_ik, r_jk` lie in `[R - b, R + b]`
(`|q| <= b`), `Phi <= c/(R - b)`. Hence `u <= c/(R - b)` (`the_upper_bound_u_le_c_over_R_minus_b`).

**(L).** At `R' = 0`, `R R'' = |Q'|^2 + Q.Q''`; with `R'' <= 0` and each force term
`F(x).Q <= R/|x|^2 <= R/(R - b)^2`, `|Q'|^2 <= M R/(R - b)^2`, so `K <= c R/(2 (R - b)^2)`. With `Phi
>= c/(R + b)`,

    u >= c/(R+b) - c R/(2 (R-b)^2) = c (R^2 - 5bR + 2b^2) / (2 (R+b)(R-b)^2) >= (2/21) c / R

for `R >= 6b` (`the_margin_at_a_turn_is_positive_from_six_b`). The numerator is positive from `5b`
(`the_numerator_is_positive_from_five_b`); the real root is `b(5 + sqrt 17)/2`, about `4.56 b`.

> **Theorem T.** In the frozen setting with `E < 0`, no hit and NFD, exactly one of:
> **B:** `sup R < infinity` (the diameter is bounded), and `u_n >= (2/21) c / sup R > 0` at every turn;
> **O:** `sup R = infinity`, there are infinitely many turns, `R_n` is unbounded along them, `u_n > 0`
> with `inf u_n = 0`, and `(2/21) c / R_n <= u_n <= c / (R_n - b)` at every turn.
> A common margin (some `e > 0` with `u_n >= e` at every turn) holds **iff** the orbit is B.

*Proof.* Exclusive and exhaustive: `sup R` is finite or not. (B gives a margin) every turn has
`R_n <= sup R`, so (L) gives `u_n >= (2/21) c/sup R`. (Margin gives B) `u_n >= e` and (U) give
`R_n <= b + c/e` (`a_margin_bounds_the_turn_radius`); if `sup R` were infinite, NFD and continuity
would produce a turn above `b + c/e` (J3), a contradiction. (O has the stated properties) the same
argument with no margin gives a turn above every bound; (U) gives `u_n -> 0` along `R_n -> infinity`,
and (L) gives `u_n > 0` always, so `inf u_n = 0` and a small margin forces a large radius
(`a_small_margin_means_a_large_radius`). QED

> **Theorem A.** Along any sequence of turns with `R_n -> infinity`, `u_n R_n -> c`. In particular an
> O orbit has `u_n = c/R_n (1 + O(1/R_n))`.

*Proof.* Lagrange's identity (`lagrange_identity_in_space`) with `R R' = Q.Q'` gives, at `R' = 0`,
`K = |Lo|^2/(2 nu R^2)` (`at_a_turn_the_outer_kinetic_energy_is_angular`), and `|Lo| <= Lam := |L| +
mr b V` (`the_outer_angular_momentum_is_bounded`, `the_pair_speed_is_bounded`). With `Phi` between
`c/(R+b)` and `c/(R-b)`, for `R >= 2b`, `c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b/R`
(`u_times_R_tends_to_c`). Both ends tend to `c`. QED

> **Theorem V.** At every turn with `R_n >= max(1, 4b, 32M, S)`, with
> `err_n = b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2`:
> `W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(2b) + mr err_n`.

*Proof.* On the window `[t_n, t_n + R_n]` the motion exists (J7) and stays far (`R >= 3 R_n/4`, so
the tide integral is at most `16 m_k b/R_n^2`). Integrating `(q.q')' = 2 e + mu/|q| + q.tau` (J6)
gives the pair virial (`the_pair_virial_over_a_window`); multiplying by `mr = m_i m_j/mu` and using
`u_n = W - mr(-e(t_n))` gives the stated window. In words: at a far turn the pair, averaged over a
window long for the pair and short for the outer orbit, has its Kepler axis `a_p = m_i m_j/(2|E_pair|)`
between `d` and `b`, up to `O(1/R_n)`. QED

## 3. Part II: the Rmax form (pair changes, no gate, no switch)

In this form the far body of a turn is not fixed in advance, and there is no gate. The one input
that replaces the gate is the energy bound below.

**Lemma 2.1 (nearest gap, (N)).** `K >= 0` and `E = -W` give `U >= W`; each term is at most
`m_a m_b/g` for the smallest gap `g`, so `U <= Sigma/g`, hence `g <= b0 = Sigma/W` at every time
(`the_nearest_gap_is_at_most_b0`). No gate, no hit distance, no history.

**Lemma 2.2 (strict far body).** Let `D delta > 2 b0` (`delta` in `(0,1]`). Then
`D - b0 > b0 + (1 - delta) D` (`the_far_body_is_strict_beyond_the_section`), so the far body's
Jacobi distance strictly exceeds the pair members': the nearest pair is unique and its third body is
the far body, and this is locally constant in time (section-and-kink-repair, Lemmas 4.3 and 5.1).

**Lemma 2.3 ((U') and (L') with `b0`).** At every turn `R_n > S >= 6 b0` the frozen (U) and (L)
hold with `b := b0` and `c := c_k`, using only the instantaneous facts. With `c_min <= c_k <= c_max`,

    (2/21) c_min / R_n <= u_n <= c_max / (R_n - b0),   in particular u_n > 0.

(`the_margin_with_b0_and_c_min_c_max`.) Nothing here refers to a previous time, a switch, an order of
gaps, or the hit distance.

> **Lemma B4 (pair changes).** Let `E = -W < 0`, no hit, NFD, with the nearest pair free to change,
> and `S`, `turn`, `R_n` as in section 1. Then exactly one of:
> **(B)** `sup_n R_n < infinity` (an empty turn set counts), and every turn has
> `u_n >= (2/21) c_min / sup_n R_n > 0`;
> **(O)** the `R_n` are unbounded (so there are infinitely many turns), every `u_n > 0`, and
> `inf_n u_n = 0`, with `u_n -> 0` along every subsequence with `R_n -> infinity`.
> A common turn margin holds **iff** (B).

*Proof.* Exclusive and exhaustive: `sup_n R_n` is finite or not. (B gives a margin) by Lemma 2.3,
`u_n >= (2/21) c_min / R_n >= (2/21) c_min / sup R_n`. (Margin gives B) `u_n >= e` and the upper
side of Lemma 2.3 give `R_n <= b0 + c_max/e` (`a_margin_bounds_the_turn_radius`). (O has the stated
properties) the same argument with no margin gives a turn above every bound; the upper side gives
`u_n <= c_max/(R_n - b0) -> 0` along `R_n -> infinity`, and `u_n > 0` for all `n` by Lemma 2.3, so
`inf u_n = 0`. QED

> **Proposition B4'.** Under the same hypotheses, `sup_n R_n < infinity` iff `sup_t Rmax(t) <
> infinity` (the diameter is bounded).

*Proof.* (Right to left) every turn radius is a value of `Rmax`. (Left to right) suppose `sup_t Rmax
= infinity`. NFD gives `C` with `Rmax < C` at arbitrarily late times; fix `M0 > max(C, S, R*)` above
`Rmax` on `[0, t_3]`; there are `t_1 > t_3` with `Rmax(t_1) > M0` and `t_2 > t_1` with `Rmax(t_2) <
C`, and the maximum of the continuous `Rmax` on `[t_3, t_2]` is interior, a turn (J3) with `R_n >
M0`. This contradicts the bound on `R_n`. QED

So the margin question for an orbit with pair changes is exactly "is `sup_t Rmax < infinity`" — the
diameter question the project already carries for M1 and M2. The switch and the gate are not needed:
a turn is a local maximum of `Rmax`, and at such a time the nearest pair is fixed by Lemma 2.1 and
Lemma 2.2. The section `S = max(S1, 6 b0, 2 b0/delta)` is finite from the masses and `W` alone, with
`delta` the explicit mass ratio and no all-time gap floor (section-and-kink-repair, Lemmas 3.1, 3.2).

## 4. Part III: the sharp pinch and the `c_k` limit

The constant `2/21` above is not tight. The sharp turn sandwich uses the strict nearest pair
`R_n >= 8 r_n` (which holds beyond a section `>= 8 b0`, the form of B5 and of the R-return leaf):

    Phi >= 8 B_k/(9 R_n),   K <= 32 B_k/(49 R_n),   so   u_n >= (8/9 - 32/49) B_k/R_n = 104 B_k/(441 R_n)

(`the_sharp_pinch_constant_is_104_over_441`, `the_pointwise_sharp_sandwich`). Combining with the
upper side `u_n <= B_k/(R_n - r_n)`:

> **Pinch.** For every far turn with `R_n >= 8 b0`:
> `104 B_min/441 <= u_n R_n` (pointwise, `the_pinch_lower_bound`), and
> `u_n R_n - B_max <= b0 B_max/(R_n - b0) -> 0` (`the_pinch_upper_tends_to_B_max`). Hence along turns
> with `R_n -> infinity`, `liminf_n u_n R_n >= 104 B_min/441` and `limsup_n u_n R_n <= B_max`.

> **Limit.** Along a subsequence of turns with the far body `k` fixed (so the pair is fixed),
> `u_n R_n -> c_k = B_k`: `|u_n R_n - c_k| <= (c_k b0 + Lam^2/(2 nu))/R_n -> 0`
> (`u_times_R_tends_to_c_k_along_a_fixed_pair_subsequence`). This is Theorem A in the Rmax form.

Because `u_n R_n` stays between two constants, no inequality on `u` alone separates `sup R_n <
infinity` from `sup R_n = infinity`. This is the sharper no-go of `CORE-c5-s2tail` section 4.

## 5. Part IV: the two certificates for a start with no hit and NFD

Combining Lemma B4 and Proposition B4', every such orbit returns **exactly one** certificate.

* **B certificate.** A finite number `D < infinity` with `sup_n R_n <= D`, hence `sup_t Rmax <= D`
  and `diam <= D + b0`. The common margin is `u* = (2/21) c_min/D > 0` (or the sharp
  `104 B_min/(441 D)`), the M1.MARGIN_COMMON value. If there are no turns the margin is vacuous. A
  compact forward-invariant set `J` with gaps `>= d` containing the start supplies `D = diam(J)`
  (`b4-r-return-diameter-trichotomy-assembly`, Lemma 6.1, free by compactness).
* **O certificate.** `sup_n R_n = infinity`; infinitely many turns with `R_n` unbounded;
  `inf_n u_n = 0`; the pinch `104 B_min/441 <= u_n R_n` and `limsup_n u_n R_n <= B_max`; and
  `u_n R_n -> c_k` along each fixed-far-body subsequence. This is the `EXT` hand-off of
  `b4-s2-tail-b4`: the orbit belongs to node O, and nodes O1-O3 must then decide it.

The split is total and exclusive (`the_B_O_split_is_total_and_exclusive`): on the patterns of
`(sup_n R_n, liminf_n R_n)` exactly one of B, O, P holds, and B is the bounded case. Deciding
*which* certificate a given rational start admits is the residual `Q_II` below.

## 6. Part V: the frozen Case-II exclusion, and the non-frozen O question

**The frozen Case-II exclusion (interface).** The preceding lemma
`r2-g3-s2-caseII-restated-trichotomy` (section 8.3, Corollary O-II) proves: if a **frozen** orbit
(`E < 0`, no hit, NFD, `r_ij <= b`) is of kind O, then `2 W d <= m_i m_j` (Case II). Equivalently,
in Case I (`2 W d > m_i m_j`) kind O is empty and the orbit is B with the explicit margin
`delta/2`, `delta = W - m_i m_j/(2d)`. That exclusion uses the pair virial (Theorem V) and the gate
`r_ij <= b`; it is stated and proved in the frozen leaf, not re-proved here. It concerns the frozen
pair only.

**The non-frozen O question (open, named).** This file does **not** assert that O is empty
globally, nor in the non-frozen case. What is known:

* No O orbit — frozen or with pair changes — is constructed here or found in the tree. The tree
  records no rational start of kind O (`CORE-c5-s2tail` section 2A: the real-start evidence is
  conditional on unread parts of GMPS and Zhao, and reaches no rational start).
* The obstruction is the same for frozen and non-frozen: the pinch of Part III says `u_n R_n` stays
  between two constants, so a margin cannot separate B from O. `m1o-no-summable-shortcut` shows no
  error-control argument closes it either.
* Whether a **non-frozen** O orbit exists is therefore open, exactly as the frozen `Q_II`
  (`is_kind_O_empty_in_case_II`). This file names both as sorries and asserts neither emptiness nor
  existence. An explicit non-frozen O example, if it exists, would be a rational start with
  infinitely many safe turns of unbounded radius and no final departure; identifying one is the job
  of node O (O1-O3), not of this lemma.

So the honest summary of Part V: the frozen exclusion is imported (a theorem of the frozen leaf); the
non-frozen O existence is left open and named, not hidden behind "O is empty".

## 7. Residual ids, and what is closed

| Item | Status |
| --- | --- |
| Theorem T, frozen, on joins J1-J4 | proved (algebra checked) |
| Theorem A, frozen, on J1, J5 | proved (algebra checked) |
| Theorem V, frozen, on J1, J5, J6, J7 | proved (algebra checked) |
| Lemma B4, Rmax form, on J1-J4 | proved (algebra checked) |
| Prop B4' (turn sup = diameter sup) | proved (algebra checked) |
| The pinch `104/441`, `B_max`, the `c_k` limit | proved (algebra checked) |
| The B/O partition, total and exclusive | proved (checked on the patterns) |
| Frozen Case-II exclusion (`2Wd <= m_i m_j` if O) | imported from the frozen leaf, not re-proved |
| `Q_II` (is O empty, frozen Case II?) | **open** (`is_kind_O_empty_Q_II`) |
| Existence of any non-frozen O orbit | **open** (`an_explicit_non_frozen_O_orbit`) |

**Covers m2-transfers-r30** (the trichotomy) and **m2-transfers-r31** (B4). **Does not close** node
M2 or the parent: the decision for a given start is `Q_II`, and the joins J1-J7 are not
machine-checked. **Interface to H:** where an outside-H theorem needs the H uniform bound, it enters
through the B certificate of Part IV (a finite `D`, hence `u* = 104 B_min/(441 D)`); H itself is left
to the H fleet and is neither used nor renamed here.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m2-transfers-all-pair-trichotomy.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-all-pair-trichotomy.totum.py
```

Both report:

    b4-m2-transfers-all-pair-trichotomy: T/A/V and the Rmax trichotomy checked; 9 named sorries (joins J1-J7, Q_II, the O-existence question).
    b4-m2-transfers-all-pair-trichotomy.totum.py: not finished (38 theorems; resting 15 on sorry, 26 on assumptions)

No false claim. `--sorries` lists exactly nine: `J1` to `J7`, `is_kind_O_empty_Q_II`,
`an_explicit_non_frozen_O_orbit`. The program checks the turn-sandwich constants `2/21` and
`104/441 = 8/9 - 32/49`; the two-sided (U) and (L) bounds; the margin/radius equivalences; Lagrange's
identity and the angular form of the kinetic energy; the `u_n R_n -> c` and pinch arithmetic; the
strict far-body inequality; the gap bound; the B/O partition on its patterns; and the `c_k` limit.
Every number is exact rational or a symbolic bound; no root is evaluated. No float run is used. Full
checks (ruff, pytest, `--sorries` on `general_theorem.totum.py`) were not run: no file there changed.
No other file was edited; nothing was committed.
