# b4-m2-transfers-b9-switch-carry

Group `m2-transfers`. Residual ids **m2-transfers-r20** (the certificate carry across a switch,
the sorry `the_margin_across_a_compact_segment_with_switches`) and **m2-transfers-r32** (B5, what
is left of the margin core). Kind: integration (Theorem A + the segment carry + the B/O
reduction). Program:
[b4-m2-transfers-b9-switch-carry.totum.py](b4-m2-transfers-b9-switch-carry.totum.py)
(42 theorems; `--sorries` lists the eight named inputs of section 11).

**Status: proved-conditional. `strict_closed = false`.** Theorem A and the compact-segment carry
are shown from stated inputs; the trichotomy `MAC <=> BR <=> BD` holds for every pair history; and
the B5 margin core is reduced to `{J-rad, J-acc, J1, NB, ID}`. Three things are new since the
previous pass, and they are the answer to "resolve the missing steps":

1. **The imported opaque `the_far_turn_sandwich` sorry is gone.** The program checks the
   algebraic pieces with exact arithmetic: the exact second-difference identity (A1), the crude
   bounds (A2-A4), and the constant arithmetic (A7-A8), with `c = 3759/10976`, `C = 225/224` in
   place of `275/686`, `345/343`. It does **not** check one sandwich inequality end to end: the
   assembly `u = w - motion + tide` is the reading join J-split, the motion bound uses the hand
   J-rad and the reading J-acc, and combining the two terms is arithmetic (A7). So the sandwich is
   proved from J-split, J-rad and J-acc, with the algebra and constants machine-checked. Nothing in
   the equivalence needs the sharp constants, so the change is harmless.
2. **The far-set step `Rmax = R_k` is proved** (section 5, b3). This is what makes `u_n` well
   defined at a far turn and what the `BR => BD` argument needs; the previous pass left it as a
   hand wave.
3. **The sandwich's dependence on the outer radial equation J2 is replaced by the weaker,
   elementary J-rad** `R R'' = |Y'|^2 + Y.Y''` (differentiate `R^2 = Y.Y` twice). J2 is not
   needed for the margin.

**The delivered core is not the assigned core.** The assigned B5 core is
`{J2, far_set_components, NB, ID}`, where J2 is c5's `jacobi_radial_equation_at_a_turn` (the outer
radial equation). This leaf delivers `{the_jacobi_radial_identity_at_a_turn, J-acc,
far_set_components, NB, ID}`: it retires c5's J2 and delivers instead the weaker kinematic J-rad
plus the reading input J-acc. This is a legitimate alternative reduction — the motion bound
`|Y'|^2 = R R'' - Y.Y'' <= R |Y''|` needs only J-rad and J-acc — but it is not the assigned set: it
trades one hand input (J2) for one hand input (J-rad) plus one reading input (J-acc). The program's
`--sorries` names `the_jacobi_radial_identity_at_a_turn`, **not** c5's J2; this leaf does not prove
J2.

The note-107 gate, J-rad, J-acc and J1 are hand/reading inputs; `NB(d,S1)`, `ID`, `Q_II` and the
two routes are open. **No rational start is decided, kind O is not closed, and no node closes.**
This leaf supersedes, as the combined interface,
[exact-compact-switch-carry](b4-m2-transfers-exact-compact-switch-carry.md) (r17, r20),
[b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) (r32) and
[b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md) (r1, r38); those files remain
valid and are read below.

Strategy **bounded-diameter**. M2 is the B side of the B/O trichotomy. By the c2-m1-a1
three-valued far-turn sandwich and the B5 far-set lemma, `M2.MARGIN_ACROSS_CHANGES` is equivalent
to `sup_n R_n < infinity`, the bounded-diameter side. M2 is **not** a separate summability
problem. The note-107 gate supplies only Case I (`2 W d > m_i m_j`); Case II is exactly `Q_II`.
This leaf states and proves the trichotomy for all pair histories and reduces M2 to bounded
diameter. It does **not** prove `NB(d,S1)` and does **not** treat kind O as closed.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| [note 107](../../three_bodies/notes/107-b-handover-gate.md) (the handover gate) | **read in full this pass.** §1 the shape constraint and the test (1), §2 the binding of the third pair, §3-4 the sampled levels. Its derivation is a hand join there. |
| [s2-switch-certificate-carry](s2-switch-certificate-carry.md) | **read in full.** Theorem A, the three faults of the statement as given, the additive-loss failure, C1-C3. |
| [c5-s2tail-B5-what-is-left-of-the-margin-core](c5-s2tail-B5-what-is-left-of-the-margin-core.md) | **read in full.** Facts B1-B4, the far set (section 3), Theorem 4.1 with `L`, Corollary 5.1, the §7 proviso. |
| [exact-compact-switch-carry](b4-m2-transfers-exact-compact-switch-carry.md) / `.totum.py` | **read in full.** The exact jump (X), the signed telescoping (T), the segment floor, Theorem A, the routing. |
| [b5-interface-completion](b4-m2-transfers-b5-interface-completion.md) / `.totum.py` | **read in full.** The far-set hand proof (section 2), the Jacobi identity (section 3), the equivalence with `L`, NB/ID placement, S1 compatibility. |
| [b1-carry-iff-diameter](b4-m2-transfers-b1-carry-iff-diameter.md) / `.totum.py` | **read in full.** `MAC <=> BR <=> BD`, the empty/finite turn cases, and the algebraic sandwich (its §3, A0-A8) and the `Rmax = R_k` step (its §4, B1-B3) adopted here. |
| [uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md) / `.totum.py` | **read in full.** The constants `275/686`, `345/343` and the two calculus `sorry`s C1, C2 that section 3 removes. |
| [all-pair-trichotomy](b4-m2-transfers-all-pair-trichotomy.md) | **read in part (head, joins, residual ids).** The T/A/V package, the Rmax form, the B/O partition, the frozen Case-II exclusion, `Q_II`. |
| [general-fate-assembly](b4-m2-transfers-general-fate-assembly.md) | **read in part (head, sections 1-2).** The five-verdict routing and the exact M2 cross-node interface. |
| [CORE-c5-s2tail](CORE-c5-s2tail.md) | **read in full.** The three open pieces (`spin_floor_for_all_time`, `is_kind_O_empty_in_case_II`, `(Sw)`), the §6 open items. |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) §7, [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md) | **read.** Residual ids r20, r32; node M2; "M2 reduces to bounded diameter = Q_II". |
| totum `docs/specs/language.md` | **read in full.** |
| ROUND2.md | **not read this pass.** Nothing rests on it. |
| GMPS arXiv:2207.14351, Zhao, Fejoz, Herman, Sitnikov, Chazy | **not read, not used.** Nothing rests on any of them. |

No outside paper is used. No float appears in any claim; every number in the program is exact.

**Joins that no program checks.** J-gate (the note-107 mechanics, read); J-rad (the Jacobi radial
identity, hand, section 3); J-acc (the Jacobi acceleration `Y'' = -G M (beta F(D_1) + alpha
F(D_2))`, reading, from c2-m1-a1 §3.3 / uniform-turn-sandwich A2); J-split (the exact Jacobi
energy split `u = w - motion + tide`, reading, checked in c2-m1-a1 §3.1 / uniform-turn-sandwich
A1, A3); J1 (the far-set topology, hand,
section 5); J-NFD (the diameter step, hand, section 6); J-def (definitions of turn, `Rmax`, `u`,
`S`); J-seq (pointwise to sup/inf); J-code (the program's unknowns are the quantities below).

## 1. Setting and notation

`G = 1`, masses `m_1, m_2, m_3 > 0`, energy `E = -W < 0`. `P = m_1 m_2 + m_1 m_3 + m_2 m_3`,
`b_0 = P/W`, `delta = min over ordered pairs (a,b) of m_a/(m_a+m_b) in (0, 1/2]`, and

    S = max(S1, 6 b_0, 2 b_0/delta),   S1 = 8 b_0.

`NOHIT(d)`: every gap is `>= d > 0` for all `t >= 0`, so the motion is global and analytic.
`NFD`: `liminf_t diam(t) < infinity` (no final departure).

For a nearest pair `{i,j}` with far body `k`: `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/(m_i+m_j)`, `R_k = |Q|`, `Rmax = max_k R_k`,
`B_k = m_k (M - m_k)` with `M = m_i+m_j+m_k`, `B_min = min_k B_k`, `B_max = max_k B_k`, and the
**margin** `u = E_pair(i,j) - E`.

A **far turn** `t_n` is a time with `Rmax(t_n) > S` that is a local maximum of `Rmax`;
`R_n = Rmax(t_n)`, and `u_n` is the margin of the nearest pair at `t_n` (well defined: beyond `S`
the nearest pair is strict and `Rmax = R_k` for its far body, section 5). A **switch** is a change
of the nearest pair at a hysteresis time, rule of
[s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md): `g_P = h gmin` for the old pair `P`, the
new pair `Q` has `g_Q = gmin`, and `h > 1`.

Three statements about one orbit, with pair changes allowed:

* **MAC** (`M2.MARGIN_ACROSS_CHANGES`): some `u* > 0` with `u_n >= u*` at every far turn.
* **BR**: `Sigma := sup_n R_n < infinity` (bounded turn radii).
* **BD**: `sup_{t >= 0} diam(t) < infinity` (bounded diameter).

## 2. Theorem A: a gated shared body forbids `ij <-> ik` at `t > 0`

**The gate (note 107, read).** With `A = m_j m_k`, `B = m_i(m_j+m_k)`, `m = m_j+m_k`, `M = m_i+m`,
`K = 2 W M L^2`, and `0 < t < 1`, the test

    K > (A/y + B)^2 (A y^2 + B h^2)   at both y = t and y = 1+h                     (1)

excludes `y = r_jk/p` from `[t, 1+h]`, where `p = min(r_ij, r_ik)`. Hence throughout the band
`max(r_ij, r_ik) <= h p` one has `r_jk < t p`. This is J-gate, the named input
`the_gate_mechanics_of_note_107`; note 107 is read here, and its derivation (the four inequalities
`L^2 <= 2 T I`, `K <= M I U^2`, `M I <= p^2(A y^2+B h^2)`, `U <= (A/y+B)/p`, and the unimodality of
the right side, whose derivative has the sign of `y^3 - h^2`) is a hand join there.

**Theorem A.** On a safe prefix of a level with the gate for the shared body `i` at some `hg >= h`,
no change between `ij` and `ik` (either direction) happens at any time `t_1 > 0`.

*Proof.* At a change the hysteresis rule gives the switch state

    r_ij = h r_ik,    r_jk >= r_ik = p.                                       (S)

The second inequality uses that the new pair is a **global** nearest of all three (the dwell-time
rule), so the third pair is at least the minimum. Then `max(r_ij, r_ik) = h r_ik <= hg p` since
`h <= hg`, so the state is in the gate band. The gate gives `r_jk < t p < p` (as `t < 1`). But
`(S)` gives `r_jk >= p`. Hence `p <= r_jk < t p < p`, a contradiction. The other direction is the
same with `j` and `k` exchanged. `[]`

The program checks the arithmetic: `the_switch_state_is_in_the_gate_band` (`h <= hg`, `p > 0` give
`h p <= hg p`); `the_gate_forbids_the_shared_body_switch` (`0 < t <= 1`, `p > 0`, `r_jk >= p` give
`r_jk >= t p`, the negation of the strict gate); and `the_gate_alone_allows_a_third_pair_below_p`
(`r_jk < t p` with `t < 1` gives only `r_jk < p`, so the global-minimum step `r_jk >= p` is
essential). Without it the gate does not contradict `(S)` and Theorem A is false; see
s2-switch-certificate-carry section 2.

**Corollary A (the seven fully gated levels).** Any two pairs of three bodies share exactly one
body (`every_pair_of_pairs_shares_exactly_one_body`). So on a level gated for **all three** bodies,
every pair-transition shares a gated body, and by Theorem A no change of binary happens at any
`t > 0`. The far body is fixed for the whole orbit by the initial rule, and M2 reduces to M1 (same
pair). The gate table gives exactly seven such levels: **314, 341, 376, 1102, 1544, 1947, 1987**.
The counts `7 + 5 + 183 = 195` are checked (`the_gate_table_counts`,
`the_all_gated_levels_have_no_change`). On the five one-body levels exactly one transition is
excluded; on the 183 ungated levels Theorem A says nothing.

**The gate supplies only Case I.** The frozen virial excludes kind O only when
`2 W d > m_i m_j` (Case I); then the orbit is B with margin `delta/2 = W - m_i m_j/(2d) > 0`
(all-pair-trichotomy Part V, imported). The complementary case `2 W d <= m_i m_j` (Case II) is
exactly `Q_II`, left open. The two cases are complementary by the order on the reals
(`the_gate_excludes_kind_O_only_in_case_I`). So Theorem A / the gate does **not** close M2 on the
ungated levels or in Case II.

## 3. The far-turn sandwich: algebraic pieces in the program, assembly by hand/reading

The previous pass imported `the_far_turn_sandwich` as an opaque sorry. It is not needed. With
`Y = Q`, `R = |Y|`, `r = |q|`, `rho = max(alpha, beta) <= 1`, `w = B_k/R`, and
`u = w - motion + tide` (the exact Jacobi split, J-acc/J-split), both terms are bounded by algebra.

**The tide (no Taylor integral).** Put `b = |Y + t q|`, `s = Y.q`, `g(t) = 1/b`, and
`e(t) = g(t) - g(0) - t g'(0) = 1/b - 1/R + t s/R^3`. From `b^2 = R^2 + 2 t s + t^2 r^2`, `s`
eliminates:

    e(t) = ( (b-R)^2 (b+2R) - b t^2 r^2 ) / ( 2 R^3 b ).                         (A1)

Given `|b - R| <= |t| r` (reverse triangle) and `b >= 7R/8` (true as `R >= 8r`, `rho <= 1`),
`|e(t)| <= (8/7) t^2 r^2 / R^3` (A2-A4), and with `alpha beta <= 1/4`, `r <= R/8`,
`|tide| <= B_k (8/7) alpha beta r^2/R^3 <= w/224` (A4b). **Checked:** `a1`-`a4b`. This replaces the
Taylor integral remainder C1 by one algebraic identity and two inequalities.

**The motion (no mean-value inequality).** At a turn `R' = 0` and `R'' <= 0`. J-rad gives
`R R'' = |Y'|^2 + Y.Y''`, so `|Y'|^2 = R R'' - Y.Y'' <= -Y.Y'' <= R |Y''|`. By J-acc,
`|Y''| <= G M/(R - rho r)^2`, so `2 motion = f |Y'|^2 <= B_k R/(R - rho r)^2 = w (R/(R-rho r))^2`
and, with `R >= 8r`, `motion <= (32/49) w`. **Checked:** `a5`, `a6`. This replaces the mean-value
inequality C2.

**The sandwich.** `u = w - motion + tide` with `motion <= 32w/49` and `|tide| <= w/224` gives, at
every far turn,

    c B_k <= u_n R_n <= C B_k,   c = 1 - 32/49 - 1/224 = 3759/10976,  C = 1 + 1/224 = 225/224.

**Checked:** `a7`, `a8` (`0 < c < 1 < C`). The two calculus `sorry`s of uniform-turn-sandwich are
off the path. The derivation rests on J-rad (hand, below) and J-acc (reading), not on the outer
radial equation J2.

**J-rad (hand).** With `R = |Y| > 0`, `R^2 = Y.Y`. Differentiate: `2 R R' = 2 Y.Y'`, i.e.
`R R' = Y.Y'`. Differentiate again: `R'^2 + R R'' = |Y'|^2 + Y.Y''`. At a turn `R' = 0`, so
`R R'' = |Y'|^2 + Y.Y''`. This is elementary calculus and needs no outer radial equation. `[]`

## 4. The carry across a compact segment that contains switches (r20)

This section replaces the sorry `the_margin_across_a_compact_segment_with_switches`. The statement
as originally posed asked for `e'' >= e' - loss` across a segment with switches; that form is
withdrawn because the loss is not a data constant and an additive loss runs out (the signed
telescoping `(T)` below). The
correct statement is local and is proved here.

**Definition.** A **compact segment** is a time interval `[0, T]` on a `NOHIT(d)` orbit. Its
ceiling is `D_seg := max_{t in [0,T]} Rmax(t)`, finite because `Rmax` is continuous on the compact
interval (J-def, J-gate-free).

**Theorem B (the segment carry).** At every far turn `t_n` of a compact segment `[0,T]`,

    u_n >= (3759/10976) B_min / D_seg  =:  c_seg(T) > 0,

and this floor is the same at every far turn of the segment, **regardless of how many switches the
segment contains**.

*Proof.* A far turn has `R_n > S >= S1 = 8 b_0 >= 8 r_n`, so the sandwich of section 3 applies:
`c B_k <= u_n R_n <= C B_k`, `B_min <= B_k <= B_max`. From the left side,
`u_n >= c B_k/R_n >= c B_min/R_n`. And `R_n <= D_seg`. Hence `u_n >= c B_min/D_seg = c_seg(T) > 0`.
Nothing in this step refers to the previous turn, the pair label history, the number of switches, or
a carried number: `u_n` is read from the state at `t_n`. `[]` Program:
`a_bounded_segment_gives_a_uniform_margin`.

**Corollary B (no additive loss; the switch drops out).** Across the switches of a compact segment
the certificate is carried in either of two equivalent ways, and neither loses a constant per
switch.

1. **Re-read at each turn.** `u_n` is an exact state function (`u = E_pair - E`), and the floor
   `c_seg(T)` uses only `B_min` and `D_seg`. No number is propagated by summing, so there is no
   per-switch loss to bound. This is `(F)` of
   [exact-compact-switch-carry](b4-m2-transfers-exact-compact-switch-carry.md) section 3, restated
   as the carry.
2. **Carry a Jacobi enclosure.** If one insists on propagating an enclosure through the change of
   Jacobi chart, the **weighted** norm `n|q|^2 + f|Y|^2` makes the change map an isometry
   (`A^T W' A = W`, [s2-jacobi-change-map](s2-jacobi-change-map.md)), so the weighted width is
   preserved **exactly**: the per-switch enclosure loss is `0`, and the total over any number of
   switches is `0` (`the_weighted_norm_change_map_has_zero_enclosure_loss`). In the Euclidean norm
   the width can grow by the golden ratio per switch, so that reading has no constant loss and is
   not used.

**The exact evolution of the margin.** Across a switch at `r_ij = r_ik = p`, the two far-body forms
share the term `m_j m_k/r_jk`, which cancels:

    u_ij - u_ik = (m_k - m_j) m_i/p - (T_k - T_j) =: J,                        (X)

the signed jump (`the_exact_per_switch_jump_identity`). Between switches `E` is conserved and
`du/dt = dE_pair/dt` is the signed tide work `W`; so over a labelled history

    u_N - u_0 = sum_n J_n + sum_n W_n,                                        (T)

a **signed telescoping** sum (`the_accumulated_exchange_is_a_signed_telescoping_sum`). An additive
loss `e - N c` is not what the orbit does: the signed alternating sum `c - c` stays bounded while
its absolute sum `2c` grows (`an_additive_loss_runs_out_while_the_signed_sum_stays_bounded`). This
is the failure in s2-switch-certificate-carry section 4 and the reason the original sorry is
withdrawn, not merely replaced.

**The switch count is finite on a compact segment.** Consecutive switches are at least
`tau_h = (h-1)d/(2V)` apart, so `[0,T]` holds at most `1 + 2VT/((h-1)d)` switches
(`the_switch_count_on_a_compact_segment_is_finite`, dwell-time leaf). A compact segment's labelled
itinerary is a finite word; the infinite-word case is the infinite compact tail, section 7.

**What is *not* claimed.** The floor `c_seg(T)` depends on the segment through `D_seg = D_seg(T)`.
It is positive on every fixed `[0,T]`, but it need not admit a `T`-independent positive lower bound.
Such a uniform lower bound is exactly `MAC`, and by Theorem C that is exactly `BR`. So the
compact-segment carry is true segment by segment; the *uniform* carry is `Q_II`. This is the honest
correction: the residual is not a per-segment loss, it is bounded diameter.

## 5. The far set and `Rmax = R_k` (J1 + the new b3)

**b3 (the far body of the strict nearest pair is the maximiser).** Let `{i,j}` be the strict
nearest pair, `g = r_ij <= b_0`, `k'` the third body, `D` the largest gap, and suppose `delta D >
2 b_0` (which holds when `Rmax > S >= 2 b_0/delta`, as `D >= Rmax`). Then
`R_{k'} >= D - g >= D - b_0` and `R_i <= g + (1-delta) D <= b_0 + (1-delta) D`; since
`delta D > 2 b_0` gives `D - b_0 > b_0 + (1-delta) D`, we get `R_{k'} > R_i` (and `R_j`): **
`Rmax = R_{k'}`**, realised by the third body of the strict nearest pair. **Checked:** `b1`, `b2`,
`b3` check the arithmetic (`g <= b_0`; `D - g > g`; and `delta D > 2 b_0` gives
`D - b_0 > b_0 + (1-delta) D`). The two geometric inequalities `R_{k'} >= D - g` and
`R_i <= g + (1-delta) D` are the hand step of J1 (section 5), not in the program. This is the step
the previous pass left as a hand wave; it is what makes `u_n` well defined.

**J1 (hand, the far set has no kinks).** Let `{i,j}` be a nearest pair at a far time,
`R := R_{ij} > S`. `U >= W` and `U <= P/g` give `g <= b_0 <= R/8`; the other two gaps are at least
`R - g >= 7R/8 > g`, so the nearest pair is **strict** and, by continuity, locally constant. Hence
`F = {t : Rmax > S}` is open and the nearest pair is constant on each component. A bounded
component `(a,b)` has `Rmax(a) = Rmax(b) = S`: if `Rmax(a) > S` the strict-pair argument would put
`a` in `F`, contradicting `F` open. On a component one `R_k` is smooth, so an interior maximum of
`Rmax` above both ends is a smooth turn (`R' = 0`, `R'' <= 0`), and by b3 `Rmax = R_k` there.
Therefore **no far turn sits on a change of the nearest pair**: the far-set kink is closed beyond
`S`. `[]`

## 6. The trichotomy for all pair histories; M2 reduces to bounded diameter

**Theorem C.** Assume `E < 0`, `NOHIT(d)`, `NFD`, with the nearest pair free to change and **no
gate**. Then

    MAC  <=>  BR  <=>  BD.

Moreover the split is exhaustive and exclusive, and in kind O the pinch holds.

*Proof.* **(MAC => BR).** `u_n >= u* > 0` and the right side of the sandwich,
`u_n R_n <= (225/224) B_max`, give `R_n <= (225/224) B_max/u* < infinity`
(`a_common_margin_bounds_every_turn_radius`). **(BR => MAC).** `u_n R_n >= (3759/10976) B_min`,
`R_n <= Sigma` and `u_n >= 0` give `u_n >= (3759/10976) B_min/Sigma =: u* > 0`
(`bounded_turn_radii_give_a_common_margin`). **(BD => BR).** `R_n = Rmax(t_n) <= diam(t_n) <= D`
(`a_diameter_bound_bounds_every_turn_radius`). **(BR => BD), NFD.** This is J-NFD. For a nearest
pair `rho(t) = R <= diam(t) <= rho(t) + g(t)` with `g = gmin <= b_0`, so it suffices to bound
`rho`. Let `L >= liminf_t rho` be the NFD constant and `M = max(S, R(0), Sigma, L)`. If some `T`
has `rho(T) > M`, then `Rmax(T) >= rho(T) > S`, so `T` is in a component `C` of `F`; on `C` the
nearest pair is fixed and, by b3, `Rmax = rho` (so the component radius is the turn radius — this
is the footing b3 supplies). The left end has `rho <= max(R(0), S) <= M`, and one can pick a right
point `s_2 > T` with `rho(s_2) <= M` (a right end, where J1 gives `Rmax = S`, or NFD inside an
unbounded component). The maximum of `Rmax` on `[s_1, s_2]` is then interior and above both ends,
hence by J1 a smooth far turn with value `R_n >= rho(T) > M >= Sigma`, contradicting
`Sigma = sup R_n` (`the_nfd_order_kernel` checks the order kernel). Hence `rho <= M` and
`diam <= M + b_0`. This is B5 Theorem 4.1(c-d) with the NFD constant `L` retained. `[]`

Everything uses only the turn state `(R_n, r_n, B_k)`, the three constants `B_k`, and the orbit's
own ceiling `Sigma` (and `L`). No gate, switch count, or pair history enters; the section `S1 = 8b_0`
and the certificate `u* = c B_min/Sigma` are functions of the masses, `G`, `W`, `Sigma` alone
(`the_certificate_is_pair_and_history_free`). So the equivalence holds identically on the 12 gated
and the 183 ungated levels.

**The B/O partition and kind O.** `bdd = 1` iff `BR`; `isB = bdd`, `isO = 1 - bdd`, so
`isB + isO = 1` and `isB*isO = 0` (`the_B_O_partition_is_exhaustive_and_exclusive`). Under
`Sigma = infinity` there are infinitely many far turns with `R_n -> infinity` along a subsequence,
and the pinch `c B_min <= u_n R_n <= C B_max` holds along them, so `u_n -> 0` along it and no
positive common margin exists. This is kind O; it is **not** closed here. The empty and finite turn
sets are on the B side with a vacuous or positive margin.

**The single open case.** Whether a given exact start has `BR` is `Q_II` ("is kind O empty in Case
II?", all-pair-trichotomy Part V; `CORE-c5-s2tail`). `MAC`, `BR`, `BD` are one statement; M2 is the
B side of the B/O trichotomy, not a smaller or separate problem. This is the exact content of
residual r20 as an orbit-level carry.

## 7. The B5 reduction: what is left of the margin core (r32)

Sections 3 and 4 remove the switch and the gate from the margin path, and section 3 removes the
outer radial equation J2 (the sandwich needs only J-rad and J-acc). After that, the margin core is
exactly the following items.

* **J-rad (hand, proved in section 3).** `R R'' = |Y'|^2 + Y.Y''` at a turn. Elementary calculus.
* **J-acc (reading).** The Jacobi acceleration `Y'' = -G M (beta F(D_1) + alpha F(D_2))`, from
  c2-m1-a1 §3.3 / uniform-turn-sandwich A2; it bounds `|Y''|` and so the motion. No longer J2's
  outer radial equation, which is not needed.
* **J1 (hand, proved in section 5).** The far-set topology, with b3 the arithmetic of `Rmax = R_k`.
* **`NB(d, S1)` (open).** On the infinite compact tail `R <= S1` for all `t`, every gap `>= d`. A
  `Pi_1` statement; the exact-tail decision is certified by the exact spin invariant
  `|ell_P(t)| >= sigma_0 > 0`, or fails at a finite hit/launch. Open (S2/tail leaves).
* **`ID` (open).** The nearest pair at the next outward crossing of `R = S` after the compact phase
  is a definite pair `p*`. B5 removes the margin from the interface, not the pair identity. Open (L4).

**The reduction table.**

| Item | Before B5 | After B5 |
| --- | --- | --- |
| The margin D needs | `u` at a switch, a function of the switch state | `u_n` at far turns, from the turn state alone |
| The far-turn sandwich | an imported opaque `sorry` | proved by algebra (section 3), resting on J-rad and J-acc |
| The outer radial equation J2 | a named `sorry` | not needed; J-rad + J-acc suffice |
| The 183 ungated levels, `u_Q < 0` | an obstruction | untouched: D does not use `u` at a switch |
| `per_switch_loss_c` (g3 finite-segment budget) | named `sorry`, needed for `N` switches | **retired** as an input to D; the counting bound stays true |
| Hypothesis `(Sw)` of the trichotomy | present | **dropped** from the S2 interface |
| Margin part of S2 and M2 | three open pieces | `BR`, by Theorem C |
| K1 (constant per-trip loss, sum diverges) | the reason carry fails | not used; not contradicted |

So the margin core is exactly `{J-rad, J-acc, J1, NB, ID}`. The first three are hand or reading
inputs; the last two are open. The margin core is **not smaller** than the bounded half of the
trichotomy: to know `u*` one must already know `Sigma` (Theorem C (BR => MAC) uses `R_n <= Sigma`).

## 8. The two open routes

M2 is closed per orbit by either route; neither is supplied here.

* **Route B, a per-orbit bounded-diameter certificate.** To prove kind B for a given start, supply
  one of: (a) a spin floor `|ell_P(t)| >= sigma_0 > 0` for all time (this is `NB`/ET); (b) a
  re-entry gap floor on the compact tail; (c) an `ID` handoff to a compact forward-invariant set
  `J` with gaps `>= d`, giving `D = diam(J) < infinity` and `u* = c B_min/D`. Given any one, `BR`
  holds and M2 is discharged (`the_per_orbit_bounded_certificate_is_open`).
* **Route O, an exact rational kind-O start.** To refute kind B for a given start, supply an exact
  rational start with infinitely many safe returns, `R_n -> infinity`, and no final departure. No
  such start is constructed or found in the tree (`the_exact_rational_kind_O_start_is_open`). This
  refutes B for one orbit; it is not a proof that kind O is empty and not a proof of `NB`.

## 9. Parent assembly

This leaf's exact interfaces, and nothing more:

* **M2 -> B.** Given `A`, `S1`, `S2`, `R`, `M0`, `M1`, this leaf supplies the M2 part of
  `A and S1 and S2 and R and M0 and M1 and M2 => B` as Theorem C: on any start with `BR`, the
  margin `u* = c B_min/Sigma` holds at every far turn across every change; on a start with `NFD`
  and no `BR`, the orbit is kind O and routes to node O. M2 adds **no independent obstruction**
  beyond `R`/`O`.
* **Off the 7 fully gated levels, Theorem A is unused.** The routing depends on `sup diam`, not on
  the gate outcome; on the seven gated levels M2 reduces to M1 (`Corollary A`).
* **The exact residual of M2.** `Q_II` (BR for the start), `NB(d,S1)` and `ID`. These are owned by
  the S2/tail and R fleets; this leaf names them and does not hide them.
* **H interface.** Where a theorem needs the H uniform bound, it enters only as a family with a
  finite diameter `D_max`; then Theorem C (BR => MAC) gives `u* = c B_min/D_max` and `RETURN`. H
  itself is left to the H fleet; it is neither used nor renamed here.

## 10. Edge cases

* **Empty turn set.** `Sigma = 0 < infinity`; `MAC` holds vacuously; `BR` and `BD` both hold.
* **Finite nonempty turn set.** `Sigma = max_n R_n < infinity`; `u* = c B_min/max R_n > 0`.
* **Grazing turn (`R'' = 0`).** Still an apocentre (`R' = 0`, `R'' <= 0`); both sides of the
  sandwich apply.
* **Ties.** Beyond `S` the nearest pair is strict (J1), so no far turn is a tie.
* **Equal inner masses.** `B_min`, `B_max` over the three choices of far body cover the equal case;
  nothing assumes distinct masses.
* **`E = 0`.** `b_0 = P/W` is not finite and this section's `S` does not exist; the bounded branch
  is empty at zero energy (F3), and M2 is silent. With the generic far-turn hypotheses `R >= 8r` the
  sandwich of section 3 holds for any energy, so Theorem C holds for any orbit with such far turns;
  only the explicit finite section needs `W > 0`.
* **Final departure (kind P).** Excluded by NFD. Without NFD, `BR` can hold while `BD` fails (a
  monotone outward leg with no turn); this is why the `BR => BD` direction needs NFD.

## 11. Checks, and what is named

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m2-transfers-b9-switch-carry.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-b9-switch-carry.totum.py
```

Recorded results, exact (the first line is wrapped here for width; it is one line when printed):

    b4-m2-transfers-b9-switch-carry: Theorem A, the algebraic turn sandwich, the segment carry
    and the B/O reduction checked; eight named inputs (the note-107 gate, J-rad, the far set,
    NB, ID, Q_II and the two open routes).
    three_bodies/leaves/b4-m2-transfers-b9-switch-carry.totum.py: not finished
    (42 theorems; resting 8 on sorry, 30 on assumptions)

`--sorries` lists exactly the eight named inputs:

    the_gate_mechanics_of_note_107              (Theorem A input; note 107 read)
    the_jacobi_radial_identity_at_a_turn        (J-rad, hand, section 3)
    far_set_components                          (J1, hand, section 5)
    NB_the_floor_on_the_compact_tail            (open)
    ID_pair_identity_at_the_next_launch         (open)
    Q_II_bounded_diameter_for_a_start           (open decision)
    the_per_orbit_bounded_certificate_is_open   (open route B)
    the_exact_rational_kind_O_start_is_open     (open route O)

The 30 "resting on assumptions" rest on their `given` hypotheses, not on `sorry`. `ruff check` and
`ruff format --check` pass on the program. No float run; every number is exact.
`general_theorem.totum.py` was not touched, so its `--sorries` check was not run. Full checks
(pytest, the general theorem) belong to the final judge.

**What the machine check does and does not do.** The program verifies the algebraic identities and
inequalities of sections 3-5 and the constant arithmetic. It does not establish the stated content
on its own. Several theorems are arithmetic wrappers over their givens:
`the_weighted_norm_change_map_has_zero_enclosure_loss` is `wout - win == 0` from `wout == win`;
`the_gate_table_counts` is `7 + 5 + 183 = 195`; `the_B_O_partition_is_exhaustive_and_exclusive` is a
0/1 partition. The substantive content — the isometry claim, the level table, the orbit partition —
rests on the reading joins named above, and the sandwich's assembly rests on J-split, J-rad and
J-acc, not on a single machine-checked inequality.

**Hand joins not machine-checked:** J-gate, J-rad, J-acc, J-split, J1, J-NFD, J-def, J-seq,
J-code. **Hand
proofs given here:** J-rad (section 3), J1 (section 5), NFD (section 6), b3 (section 5). **Read:**
note 107. **Open:** `NB`, `ID`, `Q_II`, the two routes. `strict_closed = false`.

## 12. Residual coverage and summary

**r20 (certificate carry) covered.** Theorem A (gated shared body forbids `ij <-> ik`; the seven
fully gated levels have no change) and Theorem B with Corollary B (a compact segment carries one
floor `c_seg(T)` across all its switches; no additive loss; the weighted Jacobi change map has zero
enclosure loss; the exact carry is the signed telescoping `(T)`). The sorry
`the_margin_across_a_compact_segment_with_switches` is withdrawn and replaced by `c_seg(T)` plus the
sandwich; the uniform carry is `BR`.

**r32 (B5) covered.** The margin core is reduced to `{J-rad, J-acc, J1, NB, ID}` — not the
assigned `{J2, J1, NB, ID}`: c5's outer radial equation J2 is retired in favour of the weaker
J-rad plus the reading J-acc (see the Status note above), and `per_switch_loss_c` and `(Sw)` are
retired as inputs to D; `Q_II` is the single remaining decision (bounded diameter). The far-set
step `Rmax = R_k` (b3) is proved, so the `BR => BD` argument is footing and not a hand wave.

**Proved (conditional on the named inputs):** Theorem A; the algebraic pieces of the far-turn
sandwich and its constants `3759/10976`, `225/224` (the assembly is J-split, and the motion bound is
J-rad + J-acc); the compact-segment carry; the far-set step `Rmax = R_k`; the
trichotomy `MAC <=> BR <=> BD` for all pair histories with the NFD constant `L` retained; the B/O
partition; the gate-supplies-only-Case-I split; that the certificate is pair- and history-free; and
the hand proofs of J-rad and J1.

**Not proved, and named:** `NB(d,S1)`, `ID`, `Q_II`, and both routes (a per-orbit bounded
certificate; an exact rational kind-O start). **No rational start is decided, kind O is not closed,
and no node closes.**
