# h4-k7-clock-counterexample-propagation

Lemma `h4-k7-clock-counterexample-propagation` (kind: reduction; serves core `k7-clock`
through node H1 of [LEAF_B.md](../../LEAF_B.md) and the inner-eccentricity consumers h14
and h311). It settles the one question the apoapsis counterexample raises: **is the window
clause in h14 and h311 necessary, or is it only where one proof stopped?**

**Answer: necessary.** A single explicit, fully rational state — given in section 3 — satisfies
every hypothesis of h14 except J4 and of h311 except J3, yet has `e = 3/5` while
`15 d p^2 < 6e-6` and `50 d p^2 < 2e-5`. So **h14 without J4 and h311 without J3 are false**;
the window clause is not removable. Because the counterexample is one explicit state, the
refutation needs **no** dynamical estimate — no Gronwall bound, no distance bootstrap, no
asymptotic family. That is the advance on the previous attempt.

**Status: proved-conditional, not strictly closed.** The refutation and the arithmetic are
program-checked (exact rationals). Five named steps are read, not shown: the note-95
definitions `DEF`, the elementary safe-prefix existence `SAFE`, the two consumer statements
`H14`, `H311`, and the (now complete) consumer survey `CONSUMERS`. A reading is not a program
check, so under the strict rule of [H-README](H-README.md) the leaf is **not closed**. Section 9
records exactly what a second agent must confirm.

Program: [h4-k7-clock-counterexample-propagation.chem.py](h4-k7-clock-counterexample-propagation.chem.py).
`uv run chemlean` says `not finished (32 theorems; resting 5 on sorry, 18 on assumptions)`;
`--sorries` lists exactly the five named steps. Every number is exact; no float is used.

## What changed against the previous attempt

* **An explicit counterexample replaces the r3 family for the necessity.** The previous leaf
  reached the band only along the r3 sequence `R = kappa theta^2/p^2 -> infinity`, which rests on
  r3's two unverified dynamical steps (a Gronwall bound and an outer-distance bootstrap). Section
  3 exhibits **one** rational state with everything exact, so those steps leave the critical path.
* **The orientation join `PI/2` is gone.** The explicit state has `q` perpendicular to `Y` by
  construction (`q = (0, 8/5)`, `Y = (10^7, 0)`), so no rotation-invariance argument is needed.
* **Corrigendum 2 of the previous leaf is withdrawn.** It claimed h311's J3 constant `14` was
  short of `2W` and had to be `40` (or `20`). That is a units error: h311's `14` and `7` are both
  *inner* units, so `14 = 2 x 7 = 2W` exactly. Section 6 shows this and states the one real (and
  harmless) nit in h311's prose.
* **The consumer survey is completed.** Section 7 reads every leaf that cites h14 or h311 and
  finds no unwindowed use of the eccentricity bound.

## Joins by reading, and sources

Each item is **read**, not machine-checked, unless marked.

* **R. The apoapsis counterexample.** [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  **read in full.** Its statement and its three hand steps (a Gronwall bound, an outer-distance
  bootstrap, the Jacobi form) are read. Used in section 2 for part (1) only; **not** needed in
  section 3, which exhibits its own state.
* **DEF. The definitions.** [note 95](../notes/95-b-forced-pair.md) section 1 (the maps
  `(q,u,Y,V) -> r,R,s,h,eps,B,Psi,L,p,x,Delta,e`) and [note 183](../notes/183-b-polar-torque.md)
  section 1: **read**. The same notation as h14's J2 and h311's Definitions.
* **SAFE. The safe prefix.** Local existence of the smooth solution through the explicit state and
  continuity of the three gaps (all `> 1` there): standard ODE theory, **not read** from a source.
* **H14.** [h14-inner-eccentricity-band](h14-inner-eccentricity-band.md), **read in full** — its
  statement, hypothesis (H), join J4, and step 3 to step 4. H14's status is proved-conditional.
* **H311.** [h311-floor-small-eccentricity](h311-floor-small-eccentricity.md), **read in full** —
  its statement, the section 4 window sentence, and section 5 (J3).
* **CONSUMERS.** h14, h311, [h15](h15-traverse-selection.md) section 6,
  [h323](h323-diagonal-neighborhood.md) J5 and section 7,
  [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 3,
  [h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md), and the `r2-g6a-*` sources:
  **read** (section 7). Complete list in section 7.
* [note 89](../notes/89-b-binary-clock.md) sections 1 to 5, [note 184](../notes/184-b-polar-band.md)
  section 1, [note 185](../notes/185-b-shrinking-band.md) section 2: **read**.
* [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md) sections 4 and 6: **read** (fixes "20" and
  "seven axis units").
* note 95 sections 2 to 5, note 183 sections 2 to 3: **quoted** only, through h14, h311, note 184.
* No outside paper was read, and nothing rests on one. No float run is used as proof.

## 1. The lemma, made precise

Work in note-95 units (floor `1`, inner gravitational parameter `1`). Write
`x = -rho B/p^2`, `Delta = (E+1/2)/p^2`, `eps` the osculating inner energy, `a = -1/(2 eps)` the
osculating axis, `e = |b|` the osculating eccentricity, `psi = Psi/p^2`, and
`W(t) = 7 a(t)^{3/2}`. The h14/h311 band is

    (H)   d <= x <= 6d        and        |Delta| <= d.

> **Lemma.** (1) For `0 < b0 < min(eta, lambda/2)` the statement "there is `C_e` with
> `e(t) <= C_e p^2` at every `t` of every safe prefix satisfying h12's data" is **false**.
> (2) **The window clause is necessary**: the band statement "there is `C` with
> `e(t) <= C d p^2` at every point of the safe prefix satisfying (H)" is **false** — so removing
> J4 from h14 (or J3 from h311) makes it false. (3) With the window present, h14 and h311 are the
> honest statements (their `e`-bounds come from note 89 (3)'s contrapositive on a window; one
> units reading in section 6). (4) On a safe prefix `[0,T]` no use of `e` at a time with
> `T - W(t) < t < W(t)` is licensed; for fixed `W`, that set is `(T - W, W)`, empty iff `T >= 2W`.

Parts (1) and (2) are shown in sections 2 and 3, part (3) in sections 4 to 6, part (4) in
section 7.

## 2. Part (1): the unconditional form is false

**What R proves.** Fix masses and `0 < b0 < min(eta, lambda/2)`. There is a sequence `p_n -> 0`
and starts satisfying h12's hypotheses at `t = 0` — pair 12 closest, all gaps `>= 1`,
`|E + 1/2| <= eta p_n^2`, `-rho B >= b0 p_n^2` — with `R = kappa theta^2/p_n^2` of order
`1/p_n^2`, a safe prefix `[0,4]`, and `e(0) = 1/2` exactly. Hence for every `C_e`,
`e(0) = 1/2 > C_e p_n^2` once `p_n^2 < 1/(2 C_e)` (program theorem
`e_half_exceeds_any_constant_times_p_squared`). This refutes the statement about **h12's data
alone**. The restriction `b0 < lambda/2` is necessary (R section 3). It says nothing yet about
h14's or h311's lemmas, which add the band (H); that is section 3.

## 3. Part (2): the window clause is necessary — an explicit state

**The state.** Masses `m1 = m2 = 1/2`, `m3 = 1`; so `alpha = beta = 1/2`, `nu = 1/4`, `K = 2`,
`gamma = 1`, `lambda = gamma/nu = 4`, `rho = lambda/K = 2`. Take

    inner:   q = (0, 8/5),   u = (1/2, 0);        outer:   Y = (10^7, 0),   V = (0, 501/25000000).

Here `(q,u)` is the inner relative state and `(Y,V)` the third body relative to the pair centre;
any such data is a genuine three-body state (choose the pair centre at rest).

**What it is.** In note-95 units:
`r = |q| = 8/5`, `|u|^2 = 1/4`, `eps = |u|^2/2 - 1/r = -1/2` (so `a = 1`),
`s = q x u = -4/5`, `|s|^2 = 16/25`, and `e^2 = 1 + 2 eps |s|^2 = 1 - 16/25 = 9/25`
(h311 section 1(a) proves this identity), so **`e = 3/5` exactly**. Further
`h = Y x V = 1002/5`, `L = s + rho h = -4/5 + 2004/5 = 400`,
`p^2 = rho^2 K / L^2 = 8/400^2 = 1/20000`,
`B = |V|^2/2 - K/R = -249748999/1250000000000000`, and

    x = -rho B / p^2 = 249748999/31250000000 =: X0  (about 0.00799197).

Every one of these is a program theorem
(`the_inner_state_is_a_kepler_ellipse_of_axis_one_and_eccentricity_three_fifths`,
`the_explicit_outer_state_gives_h_L_p_squared_and_the_binding_x`).

**The band holds with `d := X0`.**

* `x = d`, so `d <= x <= 6d` (program `the_explicit_state_lies_in_the_band_with_d_equal_x`).
* `d = 0.007992 <= d1 = 1/60` (same theorem).
* `kappa1 p^4 = 1516544 / (20000^2) = 0.003791 <= d` (same theorem; `kappa1 = 1516544` for
  these masses by h14's own formula `kappa1 = gamma(1024 S_0^2 + 1286144)`, `S_0 = 15`).
* `0 < p <= p1`. `p^2 = 1/20000 <= 1/120` (h14 section 3) and `p^2 <= 841/2812500`, i.e.
  `p <= 0.58/(15 sqrt 5)`, h14's binding section-3 condition `p <= 0.29 rho sqrt(K)/S`; and h14
  section 4's conditions hold too, since `p = sqrt(2)/200` makes `sqrt(K) p = 1/100` exactly, so
  `1/(16 p^2) - 28 sqrt(K) p - 2.04 = 31192/25 > 0`, with `6272(1+gamma) p^4 < 1/1000` and
  `8192 gamma p^6 < 1/1000` (programs `the_explicit_p_satisfies_h14s_section_three_conditions`
  and `the_explicit_p_satisfies_h14s_section_four_conditions`). So `p <= p1`.
* `|Delta| <= d`. By the definitions `Delta = -x - psi`. The pair is perpendicular to the outer
  body: `q . Y = 0`, and each of `|Y + beta q|, |Y - alpha q|` has square `R^2 + 16/25 > R^2`,
  so both exceed `R` and `Psi = 4[1/sqrt(R^2+16/25) - 1/R] < 0` exactly (program
  `the_pair_is_perpendicular_to_the_outer_body`, and the general lemma
  `the_tide_is_negative_when_the_pair_is_perpendicular`). And `|Psi| <= 8 lambda nu / R^2 = 8/R^2`
  (r3 section 3), so `|psi| = |Psi|/p^2 <= (8/R^2) x 20000 = 1/625000000`
  (program `the_tide_over_p_squared_is_below_the_binding_at_the_explicit_state`). Since
  `1/625000000 < x` and `psi < 0`, we get `-x < Delta < 0`, hence `|Delta| < d = x`
  (program `the_delta_is_within_the_band`).
* **Point of a safe prefix.** `r = 8/5 > 1`, and `d13^2 = d23^2 = R^2 + 16/25 > 1`, so all gaps
  exceed `1` and pair 12 is closest, with a margin. The smooth solution exists and, by continuity,
  keeps all gaps `>= 1` on a small interval through the point. So the point is a point of a safe
  prefix. (Named `SAFE`; this replaces r3's Gronwall and distance-bootstrap estimates.)

**The conclusion fails.** `15 d p^2 = 15 X0 / 20000 < 6 x 10^-6` and `50 d p^2 < 2 x 10^-5`,
both far below `e = 3/5` (program `the_conclusion_of_h14_and_h311_fails_at_the_explicit_state`).
So:

> At this point every hypothesis of h14 holds **except J4**, and the conclusion `|b| <= 15 d p^2`
> is false. Likewise for h311 except J3 (its hypotheses `|E+1/2| <= d p^2` and
> `d p^2 <= -rho B <= 6 d p^2` hold, with `-rho B = x p^2 = d p^2` at the lower end), and
> `e = 3/5 > 50 d p^2`. **h14 without J4 and h311 without J3 are false.**

**Why this is sound and not circular.** The state is written down and its quantities are computed
from the definitions; no orbit is integrated. The argument re-derives nothing about r3. The band
pins `a = 1 + O(d p^2)` but leaves `e` free (the Kepler identity `e^2 = 1 - |s|^2/a` allows every
`e` at fixed `eps`), so the only extra input that can bound `e` is the window.

**No window is present (interpretation).** `a = 1`, so `W = 7 a^{3/2} = 7`. The inner orbit is
the Kepler ellipse with `a = 1`, `e = 3/5`; its `r >= 1` only on the arc through apoapsis, of
one-sided duration `pi/2 + e < 11/7 + 3/5 < 7` in inner units (program
`the_kepler_arc_with_r_at_least_one_is_shorter_than_the_window`; `pi < 22/7`). The tide here is
`|T| <= 2 gamma r/D^3 <= 3.2 x 10^-21`, so the actual safe prefix keeps `r >= 1` only within about
`2.17` inner units of the start, in one direction or the other — shorter than `W = 7`. Hence no
point of it owns a one-sided window of length `W`, exactly where h14 step 3 and h311 J1 want one.
This is a reading (the tide-correction estimate), not a program check, and it is *not* needed for
the refutation of section 3.

**Reading of h14's statement.** h14 says "take a point of a safe prefix (pair 12 closest, all
gaps `>= 1`) with `d <= x <= 6d`, `|Delta| <= d`, and with a safe window ... (J4)". The
parenthetical defines a safe prefix as a segment where the two displayed facts hold; the point
need not be an interior point of a *long* traverse. If h14 were instead read as requiring a
traverse of length `>= 2W`, then J4 would be automatic and not an extra hypothesis — but the text
keeps J4 as a separate hypothesis, which is the reading used here.

## 4. Part (3): h14 — the units of "20 physical"

h14's lemma has the window as a hypothesis (J4: "a safe window of **20 physical time units** on
one side"), and its step 3 applies note 89 (3)'s contrapositive on that window to get
`|b| <= 15 d p^2`. The window note 89 (3) needs is `W(t) = 7 a(t)^{3/2}` in note-95 units. On
h14's band `a <= 2` (its eq (5)), so `W^2 = 49 a^3 <= 392 < 400` and `W < 20` (program
`the_window_is_below_twenty_when_the_axis_is_at_most_two`); a one-sided window of `20` therefore
contains `[t, t+W]` (program `a_one_sided_window_of_twenty_contains_the_window_of_w`). The phrase
"20 **physical** time units" is read as **20 note-95 time units**, settled by
[r2-g6a-units-dictionary](r2-g6a-units-dictionary.md) section 6 correction 1 ("`20` means
`20 sqrt(d^3/mu)`"), which also settles the O4 worry of the r3 window leaf: `20` note-95 units is
exactly `20 sqrt(d^3/mu)` physical, with **no** `sqrt(kappa)` factor. h14's own parenthetical
("seven axis units is at most `7 x 2^{3/2} < 20` physical units") says the same.

**Rate.** h14 J4 quotes `|dx/dt| = O(p^7)` and concludes a traverse of length `>= d/p^7 >> 40`.
That rate follows from h311 J2': `rho B' = V . grad Psi`, with `|V| = O(p)` and
`|grad Psi| = O(p^8)`, so `(rho B')^2 = O(p^18)` and `|dx/dt| = |rho B'|/p^2 = O(p^7)` (program
`the_rate_of_x_is_order_p_to_the_seventh`, the same derivation as h15 section 6). Every point of a
traverse of length `L >= 2W` has one side free (program `a_traverse_of_two_windows_has_one_side_free`),
and `d/p^7` exceeds `2W` for `p` small depending on `d` (program
`a_traverse_exceeds_two_windows_for_small_p`).

## 5. Part (3): h311 — the window, one units reading

h311's lemma takes the window (J3) as a hypothesis and its section 4 states the window as "7 inner
time units (7 a^{3/2} in physical time)". So h311 also invokes `e` only at a windowed time.
**Corrigendum 1 (kept).** "7 inner units" is `7 a(t)^{3/2}` physical (`W(t)`). h311's own bound
`a <= 2` gives `W < 20`; with the extra smallness `C p^2 <= 13/200`, `a <= 1.26` and `W < 10`
(program `the_window_is_below_ten_when_the_axis_is_at_most_one_point_two_six`).

**Corrigendum 2 of the previous attempt is withdrawn (units error).** The previous leaf claimed
h311's J3 constant `14` "must be `2W`, i.e. `40` (or `20`), not `14`". That treats the `14` as
physical time while the window `7` is in inner time. In fact h311's J3 says, verbatim, "the traverse
lasts longer than **14 inner time units**", and the window is "**7 inner units**" — the same
units. So `14 = 2 x 7 = 2 W` exactly, and `L >= 2W` is satisfied as stated: on `[0,L]`, a point at
`s` has `max(s, L-s) >= L/2 >= 7 = W`, so at least one side carries a window (program
`a_traverse_of_two_windows_has_one_side_free`). The only real nit is in h311 section 5's *prose*:
it writes "the traverse takes at least `c d p^{-7}` time units. For fixed `d` and `p` small this
exceeds `14`", comparing a physical length to the number `14` (inner units). The comparison should
be to `14 a^{3/2}` physical, which holds a fortiori since `c d p^{-7}` is enormous for small `p`.
So **h311's J3 is correct as written**; no constant needs changing.

## 6. Part (4): the no-window region

For a safe prefix `[0,T]` and fixed `W`, a time `t` has no one-sided window iff `t + W > T` and
`t - W < 0`, i.e. `T - W < t < W` (programs `no_window_means_inside_the_open_interval`,
`inside_the_open_interval_means_no_window`). It is nonempty exactly when `T < 2W`; if `T < W`, no
time has a window (program `a_prefix_shorter_than_one_window_has_no_window`). Section 3's state
sits exactly here: `a = 1`, `W = 7`, one-sided prefix length `< 7`. On this set **no** bound on
`e` is licensed.

## 7. The consumers (complete survey)

Every leaf that cites h14 or h311 was read. Those that **use** the eccentricity bound all supply a
window; the rest are sources or cite only the counterexample.

| Leaf | Role | Window |
|---|---|---|
| h14 | source | J4: one-sided 20 (>= `W < 19.8`) |
| h311 | source | J3: `W(t) = 7 a^{3/2}` (< 20; < 10 with the extra smallness) |
| [h15](h15-traverse-selection.md) section 6 | uses `e` | traverse `>= d/p^7 >> 2W`, one side free |
| [h323](h323-diagonal-neighborhood.md) J5, section 7 | uses `e` | "seven-unit window ... lies in the traverse" |
| [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 3 | uses `e` | via note 185 section 2 ("at least 20 units ... more than seven after rescaling") |
| [h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md) | uses `e` through h323 | inherits h323's window |
| [r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md), the other `r2-g6a-*` | **source** of h14/h311 | n/a |
| the `h4-k7-clock-*` siblings | cite the counterexample / restate the window clause | n/a |

No leaf uses `e` without a window. So the `CONSUMERS` step is no longer an open audit item: it is
a complete reading. (It is still a reading, so the leaf is not closed.)

## 8. Consequence for the parent H1/H

Node H1 uses `e` through note 184 section 1, h14 and h311, at interior points of a long traverse,
where a window of length `W` is available (note 184 section 1: "the orbit has at least seven inner
time units to use in one direction at every interior point of a long traverse"; the consumers
supply it). By section 3 the window is **necessary**, not optional: drop it and the statement is
false. So the counterexample is respected, not dodged. The parents must keep the window (a) as J4
in h14 and J3 in h311, and (b) h14's "20 physical" read as 20 note-95 units. Nothing here changes
H1's other open joins (note 89 (3), the tide, the a priori bounds, h15 J1 to J6).

## 9. Why strict closure cannot be reached here (precise obstruction)

Two distinct walls, recorded rather than argued away.

1. **The prover's language.** A chemlean claim is a comparison of polynomials (with roots) in
   named real unknowns, checked by a decision procedure; the language has **no quantifier over a
   flow**, **no derivative or integral operator**, and **no existential over an infinite family**.
   Hence (i) the core's calculus layer — Duhamel, the twice-integrated identity, the turn
   integrals, the regularised clock, the continuation — can never be a sorry-free program: those
   are statements about a flow, not polynomial comparisons. This is a tool limitation, not a
   missing argument. And (ii) the *existence* of a counterexample state cannot be a program
   theorem, because it is an existential. Section 3 removes this second wall as far as it can by
   exhibiting the state: what remains is only the note-95 definitions (definitional) and the
   existence of the safe prefix (topological).
2. **Readings.** `H14`, `H311`, `CONSUMERS` are statements about *other files*. No program can
   check them, and this is a propagation leaf, so it cannot supply them. The honest status is
   `proved-conditional`.

## 10. Named `sorry` steps and what stays open

The five program `sorry` steps are: `DEF` (the note-95 definitions), `SAFE` (the explicit state is
a point of a safe prefix), `H14`, `H311`, `CONSUMERS` (complete). Open items this leaf does **not**
settle: r3's three hand steps (only used for part (1)), the windowed eccentricity lemma itself
(the forward hit theorem and the direct anchor theorem), h14's and h311's remaining joins (note 89
(3), the tide, the a priori bounds), and h15's J1 to J6. What is newly settled: the window clause
is necessary (an explicit counterexample), the r3 dynamical steps are off the critical path, and
h311's J3 is correct as written (the previous "Corrigendum 2" was a units error).

## 11. What a second reader must check

* that the explicit state's quantities are as computed (program-checked), and that they satisfy
  h14's hypotheses except J4 and h311's except J3 (sections 3, 5, 6);
* that `Delta = -x - psi` with `psi < 0` and `|psi| < x` gives `|Delta| < x = d` (program-checked);
* that the point is a point of a safe prefix (`SAFE`: `r = 8/5 > 1`, other gaps `R^2 + 16/25 > 1`,
  continuity);
* that the safe prefix has no window of length `7` (the Kepler arc `pi + 2e < 7` plus the tiny
  tide), and that this is not needed for the refutation;
* that h311's `14` and `7` are both inner units, so `14 = 2W` and J3 is correct as written;
* that the consumer survey (section 7) is complete for every leaf citing h14 or h311.

Until a genuinely independent agent checks these, the leaf is proved-conditional and **not**
strictly closed.

## Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-counterexample-propagation.chem.py`:
`not finished (32 theorems; resting 5 on sorry, 18 on assumptions)`.
`uv run chemlean --sorries` on the same file lists exactly `DEF`, `SAFE`, `H14`, `H311`,
`CONSUMERS`. `uv run ruff check` and `uv run ruff format --check` pass. Full-repo checks (pytest,
`--sorries` on `general_theorem.chem.py`) belong to the final judge and were not run here. No
other file was edited; no round-1, round-2 or round-3 leaf, no chemlean, and no other worktree was
touched.
