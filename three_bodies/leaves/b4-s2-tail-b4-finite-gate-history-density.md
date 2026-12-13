# b4-s2-tail-b4-finite-gate-history-density: the finite gate substrate and the history interface

Serves node S2, compact encounters and infinite tails. Residuals **s2-tail-r30** (183 ungated
levels), **s2-tail-r31** (gate table), **s2-tail-r35** (note 107 mechanics), **s2-tail-r36**
(infinite switches / DENS). Program: `b4-s2-tail-b4-finite-gate-history-density.chem.py`
(`uv run chemlean`, then `--sorries`). It runs clean: 20 theorems, 3 named `sorry`s, 8 theorems
rest on assumptions (`given`), which is how a general statement is proved here.

**Status: proved-conditional.** The finite substrate is proved, from the configuration geometry of
note 107 as hypotheses: the note 107 sections 1-2 mechanics are re-derived (G1-G5), the gate
carries on **every** band passage, the exact 12/195 gate table is reproduced, and the switch-time
jk bound (transit time) is proved. The three items that stay open are the all-time interface, each
a named `sorry`: reachability of a witness from an admitted launch (**R2-a**), the history lower
bound (**R2-b**), and DENS. R2-a and R2-b are the same question, and DENS is not derivable from
NOHIT/NFD; the parent trichotomy is nonetheless exhaustive without DENS. No node closes.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` sections 1-2 | read in full. Its mechanics are **re-derived** here (G1-G5), not quoted. |
| `leaves/m2-infinite-switches-time.md` | read in full. The transit lemmas, V, and DENS are from it; re-proved here. |
| `leaves/s2-switch-gate-all-levels.md` | read in full. The 12/195 table is **re-derived** here, not quoted. |
| `leaves/r2-g3-s2-switch-state-margin-decision.md` | read in full. The witness construction and the identity `u_Q = U_j - T_j` are used; the 183 witnesses come from it. |
| `leaves/s2-switch-certificate-carry.md` | read in full. The rule (S) `r_ij = h r_ik, r_jk >= r_ik` and Theorem A are taken from it. |
| `b_handover_gate.py`, `b_handover_gate.chem.py` | read. Cross-check of the gate at `t = k/20` below. |
| `data/what_staying_needs.csv`, `any_start_map.draw("litmas", n)`, `energy`, `angular_momentum_squared` | read in use. The 195 numbers and each level's rows come from them (same join as the sibling leaves). |
| Any outside paper | none. Note 107 uses no external paper. |

Hand joins, none checked by a program:

* **H1** (G2). Cauchy-Schwarz `L^2 <= 2 T I` in the centre frame. Textbook.
* **H2** (G3). The configuration bounds `M I <= p^2 (A y^2 + B h^2)` and `U <= (A/y + B)/p` in the
  band. Note 107 section 1; the product algebra is G3, checked; the geometry is hand.
* **H3** (G5). The Cauchy step `L^2 <= 2(y T_1 + T_2)(n l^2/y + f |Y|^2)` of note 107 section 2.
  Hand.
* **H4** (transit). On a safe prefix `r_ab >= d > 0`, `r_ab' = v_ab . e_ab` and `|r_ab'| <= |v_ab|`
  a.e. (chain rule; derivative of a norm). Analysis, hand.
* **H5** (data). `what_staying_needs.csv` lists the 195 starts; `draw("litmas", n)` is the row of
  start `n`; `-energy(rows).hi` bounds `W` from below (outward rounding; monotone, so the decision
  at the rounded `W` is the decision at the true `W`, as the sibling leaves argue).
* **H6** (rule). (S) is the hysteresis switch: the new pair is a global minimum, so at a change
  `(ij;k) -> (ik;j)` one has `r_ij = h r_ik`, `r_jk >= r_ik`. Read from `s2-hysteresis-dwell-time`.

No float run decides anything. Floats appear only to print.

## 1. Setting

`G = 1`, positive masses `m_i, m_j, m_k`, centre of mass at rest, `E = -W < 0`, angular momentum of
size `L`, hit floor `d`. Write `m = m_j + m_k`, `M = m_i + m`, `A = m_j m_k`, `B = m_i m`,
`n = A/m`, `f = B/M`, `K = 2 W M L^2`, `S = A + B`, and for the shape `p = min(r_ij, r_ik)`,
`l = r_jk`, `y = l/p`. The band of height `h >= 1` is `Band(h) = {max(r_ij, r_ik) <= h p}`. A gate
for `(i, h)` is a rational `t` in `(0,1)` with

    K > (A/y + B)^2 (A y^2 + B h^2)   at both y = t and y = 1 + h,   and   eta > 0,   (1)

where `z = min(t, M/(2 m_i))`, `C = B h^2 + n(M z - m_i z^2)`, `eta = 1 - (A + B)^2 C / K`.

## 2. Note 107 sections 1-2, re-derived

**G1 (Cauchy, H1).** `L^2 <= 2 T I`, with `T` the centre-frame kinetic energy and `I` the moment of
inertia. *[H1.]*

**G2 (K <= MIU^2).** `W = U - T`, and `4 T (U - T) <= U^2` because `(U - 2T)^2 >= 0`. With G1,
`K = 2 W M L^2 <= 4 (U - T) M T I <= M I U^2`. Checked over nonnegative unknowns
(`k_is_at_most_the_product_of_inertia_and_potential_squared`).

**G3 (band bound).** In the band `M I <= p^2 (A y^2 + B h^2)` and `U <= (A/y + B)/p` *[H2]*. Then
`MI U^2 <= p^2 (A y^2 + B h^2) (A/y + B)^2 / p^2 = (A/y + B)^2 (A y^2 + B h^2)`. With G2,

    K <= (A/y + B)^2 (A y^2 + B h^2) =: R(y)      in the band.            (G3)

The elimination of `p` is the exact product identity checked in
`the_band_bound_forces_k_below_the_ratio_polynomial`.

**G4 (the band excludes `y >= t`).** `R(y) = g(y)/y^2` with `g = (A + B y)^2 (A y^2 + B h^2)`, and
`y g' - 2 g = 2 A B (A + B y)(y^3 - h^2)`, checked as a pure polynomial identity
(`the_ratio_polynomial_has_the_note_derivative`). So `R'` has the sign of `y^3 - h^2`: `R` falls on
`(0, h^{2/3})` and rises on `(h^{2/3}, infinity)`. Since `h >= 1`, `h^{2/3} >= 1 > t`, so on
`[t, 1+h]` the function `R` is decreasing then increasing, and its maximum is at an endpoint. The
test (1), `K > R(t)` and `K > R(1+h)`, gives `K > R(y)` on all of `[t, 1+h]`, contradicting (G3).
Hence `y < t` throughout the band. (The step from the sign of the identity to `R' < 0` on `(0,1]`
is the hand step; the identity itself is checked, and `R` is checked monotone at exact rational
samples.)

**G5 (binding the third pair).** With `T_1 = n|q'|^2/2`, `T_2 = f|Y'|^2/2` (`q` the relative
position of `j,k`, `Y` the position of `i` to their centre), Cauchy on the two angular momenta
*[H3]* gives `L^2 <= 2(y T_1 + T_2)(n l^2/y + f|Y|^2)`. The second factor is at most `p^2 C/M`,
using the identity `y^2 A + M n (y - y^2) = n (M y - m_i y^2)`, checked with `n m = A`,
`M = m_i + m` (`the_mass_weighted_quadratic_identity`), and the value `z = min(t, M/(2 m_i))` where
the bracket is maximized. Also `y A / l = A / p`. So

    -W >= (1 - y) E_jk + M L^2/(2 C p^2) - (A + B)/p >= (1 - y) E_jk - C (A + B)^2/(2 M L^2),

minimizing the quadratic in `x = 1/p` (the completion checked in
`the_section_two_quadratic_completes_its_square`: `M L^2 (M L^2 x^2 - 2 C (A + B) x) =
(M L^2 x - (A + B) C)^2 - (A + B)^2 C^2`). Rearranged, `(1 - y) E_jk <= -eta W`, and `eta > 0`
with `0 < y < 1` forces `E_jk < 0` (`the_margin_bound_follows_from_positivity_of_eta`). Hence

    E_jk <= -eta W / (1 - y) < -eta W      on every band passage.          (G5)

**What this proves.** G1-G5 give note 107 sections 1-2 from the configuration joins H1-H3 alone.
The derivations that the three gate leaves carried as a `sorry` (`note_107_mechanics`,
`the_gate_itself_is_note_107`, `jacobi_split`) are now shown, modulo H1-H3.

## 3. The gate carries on every band passage

The gate (1) is a statement about the **closed** band, and G5 is applied at each time the shape lies
in `Band(h)`. It uses no floor `d` and no history. So the set of band times is contained in
`B = { t : E_jk(t) < -eta W }`, at every visit, however many. This is
`the_gate_holds_on_every_band_passage`. The carry across a switch (Theorem A of
`s2-switch-certificate-carry`) uses only `y < t < 1`: on the 12 gated levels a change of the pair
sharing the gated body cannot happen at all; on the 183 ungated levels the gate gives nothing.

## 4. The exact 12/195 gate table (reproduced)

The program re-decides, for every start, every middle body `i`, and `h in {1, 501/500}`, whether
(1) holds for **some** `t in (0,1)`, using only the reduction:

1. `f(y) = (A + B y)^2 (A y^2 + B h^2)` has `f' = [y g' - 2 g]/y^3`, sign of `y^3 - h^2`; for
   `0 < y < 1 <= h` it is negative, so `f` is strictly decreasing on `(0,1]` and `f -> infinity` at
   `0`.
2. If `f(1+h) >= K` no `t` works. Else, `f(t) < K` for some `t in (0,1)` iff `f(1) < K`, and then
   `{t : f(t) < K}` is an interval `(t*, 1)`.
3. `C(t)` is nondecreasing in `t`, so `eta` is nonincreasing; the best `t` is `t -> t*`.
4. `t*` is bracketed by 50 exact bisections on `f = K`; `eta(t_hi) > 0` proves a gate, `eta(t_lo)
   <= 0` proves none. No case is unresolved.

Result (exact, both `h`): **12 of 195** starts have a gate for some middle body, and the sets agree
at `h = 1` and `h = 501/500`:

    101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987.

The other **183** fail at the large-`y` test `f(1+h) >= K` for **every** `t`, i.e. (1) fails at
`y = 1+h` for every `t in (0,1)`, not just on a grid. This is
`exactly_12_levels_have_a_gate_at_both_h_values` and
`the_183_ungated_levels_fail_at_the_large_y_test`, and it matches the quoted table of
`s2-switch-gate-all-levels` and `m2-gate-exact-decision`. A cross-check at `t = k/20`
(`the_gate_table_agrees_with_the_library_gate_on_a_grid`) agrees with `b_handover_gate.gate` on
every (start, middle, excess, t).

## 5. The switch-time jk bound

Re-proved from `m2-infinite-switches-time`, which had it conditional on the gate as a join. Write
`D = r_ij - r_ik`, `V^2 = 2 S/(d mu_min)`, `mu_min = min(mu_ij, mu_ik)`.

* **V.** On a safe prefix, `mu_ab |v_ab|^2 <= 2 T < 2 U <= 2 S/d` (Jacobi split; `U <= S/d`). So
  `|v_ij|, |v_ik| <= V`, and `|D'| <= 2 V` (H4).
* **Half transit.** If `D(s) = 0` then `|D(t)| < (h-1) d` for `|t - s| < (h-1) d/(2V)`: the orbit
  stays in `Band(h)` there.
* **Full transit (Lemma 2).** If `D(s_a) > 0 > D(s_b)` with both outside the band, there is
  `[a,b]` in `[s_a, s_b]` with `|D| <= (h-1) p` on it and `2 V (b-a) >= (h-1)(p(a)+p(b)) >=
  2(h-1)d`, so `b - a >= (h-1) d / V =: c`. Checked as
  `the_transit_time_arithmetic`; `V^2 d mu_min = 2 S` is `the_speed_constant_squared_is_the_note_value`.
* **Count.** `N(T)` sign changes of `D` outside the band give `N(T)` pairwise disjoint intervals of
  length `>= c`, each in `B`. So `|B(T)| >= N(T) c` and `N(T) <= T/c`
  (`switches_at_the_same_length_are_disjoint_and_give_linear_time`).

This is the switch-time jk bound: each switch costs at least `c = (h-1) d / V` of time with
`E_jk < -eta W` (residual s2-tail-r36, the bound half).

## 6. Reachability and the history bound: the open interface

**R2-a (open).** On each of the 183 ungated levels, `r2-g3-s2-switch-state-margin-decision` builds
an exact state with (S), energy `-W`, angular momentum of size `L`, all gaps `>= d`, and margin
`u_Q = E_ik - E = U_j - T_j < 0` (the identity is `the_margin_identity_on_exact_collinear_states`
there). Nothing shows such a state lies on the forward orbit of an **admitted launch**. A validated
forward enclosure from the compact launch set, or a backward enclosure of the switch state, would
decide it; no such orbit is constructed here. Named `sorry`
(`the_witness_is_not_known_to_be_reachable`).

The identity `u_Q = U_j - T_j` says the margin is a function of the **full state**, and the witness
shows it is **not** a function of the coarse data `(m, E, L, h, eta, t, G0)` alone: with those data
fixed, `r2-g3-s2` exhibits a state with `u_Q < 0` beside the background state. So no lower bound in
the coarse data exists on any of the 183 (residual s2-tail-r30, the "no state-only margin" half).

**R2-b (open).** A history lower bound `u_Q >= f(e_prev, elapsed)` from the **previous turn** margin
`e_prev` would need the far-body kinetic energy `T_j = U_j - u_Q` bounded above by something built
from `e_prev` and the elapsed time. By the identity, `T_j` is exactly the quantity that the coarse
data fail to bound (R2-a). So R2-b **is** R2-a: a bound on the reachable set of switch states. This
is the exact two-history content: two histories reaching the same switch state give the same `u_Q`
(it is state-determined); only the reachable **set** of switch states is unknown. Named `sorry`
(`the_history_bound_R2b_is_open`).

**Consequence for the parent.** The parent margin on the ungated levels cannot come from the state
at the switch. It must come from (i) history, i.e. R2-b above, which is R2-a, or (ii) a global
argument that the orbit is in kind O or bounded. That is what the trichotomy supplies, section 7.

## 7. DENS: not derivable, and not needed for exhaustiveness

The transit bound gives `N(T) <= T/c` but no lower bound on `N(T)`. Infinitely many switches make
`|B(infinity)| = infinity` (infinitely many disjoint length-`c` intervals), but say nothing about
density. The extra hypothesis of `m2-infinite-switches-time` is

    DENS:  limsup_{T -> infinity} N(T)/T > 0.

**DENS is not a consequence of NOHIT and NFD.** Every switch costs time `>= c` (a lower bound); no
bound on the time between switches from above is available, because the orbit can sit out of the
band, on one side, for as long as it likes. So the switch set can be arbitrarily sparse. The exact
non-DENS model: switches at the times `2^k`, `k = 0, 1, 2, ...`. Then `N(2^m) = m`, and
`N(2^m)/2^m = m/2^m -> 0`, so `limsup N(T)/T = 0` (`sparse_switches_have_zero_upper_density` checks
`m^2 <= 2^m` for `m = 4, 9, 16, 25`). This sequence is consistent with the gate mechanics (each
inter-switch gap exceeds `c`); a three-body orbit realising it is **not** constructed here (named
`sorry`, `the_dens_hypothesis_is_not_derivable_from_nohit_and_nfd`).

**The trichotomy stays exhaustive without DENS.** The B4/B5 dichotomy is: bounded turn radii `<=>`
bounded diameter `<=>` a common margin `(2/21) c_min/sup R_n`, and otherwise kind O with
`inf u_n = 0`. This uses neither DENS nor the gate:

* If the turn radii are bounded, the margin is positive regardless of how many switches occurred
  (bounded orbit). DENS is irrelevant.
* If the turn radii are unbounded, the orbit is kind O, classified by `inf u_n = 0`. Infinitely many
  switches give `|B(infinity)| = infinity`
  (`infinitely_many_sparse_switches_still_give_infinite_band_time`), which is a necessary feature of
  the kind-O regime but not its definition.

So the revised infinite-switch route to kind O is: unboundedness of the turn radii, not switch
density. DENS is a sharpening of the picture (where the bound `jk` intervals sit in time), not a
needed input. The parent trichotomy remains exhaustive. Residual s2-tail-r36 is thus closed on the
"bound" side and reduced to the DENS question of whether sparse switching is realizable, which no
orbit here exhibits.

## 8. Corrected parent theorem, recorded either way

The parent statement, with the finite substrate in place:

> **S2 finite engine.** For `S >= S*`, given the gate mechanics G1-G5 (from H1-H3):
> (a) On the 12 gated levels, no change of the pair sharing the gated body occurs after time `0`;
> the far body is fixed, and M2 reduces to M1. On the 183 ungated levels the switch margin is not a
> function of the state, so the parent margin is a **history** quantity or the orbit is in kind O.
> (b) Every switch costs time `>= c = (h-1)d/V` with `E_jk < -eta W`; infinitely many switches give
> `|B(infinity)| = infinity`.
> The remaining inputs to S2(a) admission are the gap floor on one bounded window (B3 Theorem F) and
> **ID** (the nearest pair at the next launch). The remaining input to S2(b) is **R2-a = R2-b**,
> which is the all-time floor `NB(d, S1)`.

This is the corrected parent: the switch history is out of the *state* interface (r2-g3-s2) but the
parent margin still needs the history (R2-b) or kind O. Nothing here closes the all-time floor.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-gate-history-density.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-finite-gate-history-density.chem.py
```

Both exit 0. `--sorries` lists exactly three: `the_witness_is_not_known_to_be_reachable`,
`the_history_bound_R2b_is_open`, `the_dens_hypothesis_is_not_derivable_from_nohit_and_nfd`.
`chemlean` reports 20 theorems, 3 resting on `sorry`, 8 on assumptions (`given`). Full tests and
ruff are deferred by instruction; no program was edited except this leaf's own two files.
