# h4-k7-clock-counterexample-propagation

Lemma `h4-k7-clock-counterexample-propagation` (kind: reduction; serves core `k7-clock`
through node H1 of [LEAF_B.md](../../LEAF_B.md) and the inner-eccentricity consumers h14
and h311). It settles the one question the apoapsis counterexample raises: **is the window
clause in h14 and h311 necessary, or is it only where one proof stopped?**

**Answer: necessary.** Explicit, fully rational families of states — given in sections 2 and 3 —
satisfy every hypothesis of h14 except J4 and of h311 except J3, yet have `e = 3/5` while
`15 d p^2` and `50 d p^2` go to zero. So **h14 without J4 and h311 without J3 are false**;
the window clause is not removable. Because each counterexample is one explicit state with
exact rational parameters, the refutation needs **no** dynamical estimate — no Gronwall
bound, no distance bootstrap, no asymptotic integration. That is the advance on the previous
attempt.

**Status: proved-conditional, not strictly closed.** The refutation and the arithmetic are
program-checked (exact rationals). Six named steps are `sorry`, not shown: the note-95
definitions `DEF`, the elementary safe-prefix existence `SAFE`, the two consumer statements
`H14`, `H311`, the consumer survey `CONSUMERS`, and the elementary density step `E`. All six
are readings or standard facts, and none is a program check. A reading is not a program check,
so under the strict rule of [H-README](H-README.md) the leaf is **not closed**. Section 9
records exactly what a second agent must confirm.

Program: [h4-k7-clock-counterexample-propagation.chem.py](h4-k7-clock-counterexample-propagation.chem.py).
`uv run chemlean` says `not finished (35 theorems; resting 6 on sorry, 26 on assumptions)`;
`--sorries` lists exactly the six named steps. Every number in a proof is exact; the few
decimals below are shown for orientation only.

## What changed against the previous attempt

* **The single fixed state is now a one-parameter rational family.** The band family (section
  3, parameter `n >= 1000`) has the same inner state and outer direction, with `R = n^3`,
  `L = n`, `p^2 = 8/n^2`. Because `n` is free it meets h14's and h311's **every** smallness
  ceiling `p <= p1` (their `p1` is not computed) and h311's `p^4 <= d/C`, which a single fixed
  `p` could not do.
* **Part (1) also has a family, with no r3 step.** Section 2 uses `Y = (c u^2, 0)`,
  `V = (0, 1/(c u))`, with `c` rational and `u -> infinity`; its `x` tends to
  `xinf(c) = (4c-1)/(2c^2)`, whose range on `c > 1/2` is `(0, 2) = (0, lambda/2)`. The
  elementary density step `E` chooses `c`. r3's Gronwall bound and outer-distance bootstrap
  are used only as an alternative reading, not on the critical path.
* **The orientation join `PI/2` is gone.** The inner state has `q` perpendicular to `Y` by
  construction (`q = (0, 8/5)`, `Y = (R, 0)`), so no rotation-invariance argument is needed.
* **Corrigendum 2 of the previous leaf is withdrawn.** It claimed h311's J3 constant `14` was
  short of `2W` and had to be `40` (or `20`). That is a units error: h311's `14` and `7` are
  both *inner* units, so `14 = 2 x 7 = 2W` exactly. Section 5 states the one real (and
  harmless) nit in h311's prose.
* **The consumer survey was completed.** Section 7 checks the citations of every file that
  cites h14 or h311 and finds no unwindowed use of the eccentricity bound.

## Joins by reading, and sources

Each item is **read**, not machine-checked, unless marked.

* **DEF. The definitions.** [note 95](../notes/95-b-forced-pair.md) section 1 (the maps
  `(q,u,Y,V) -> r,R,s,h,eps,B,Psi,L,p,x,Delta,b,e`) and [note 183](../notes/183-b-polar-torque.md)
  section 1: **read**. The same notation as h14's J2 and h311's Definitions.
* **SAFE. The safe prefix.** Local existence of the smooth solution through each family state
  and continuity of the three gaps (all `> 1` there; the outer gap grows with the parameter):
  standard ODE theory, **not read** from a source.
* **H14.** [h14-inner-eccentricity-band](h14-inner-eccentricity-band.md), **read in full** — its
  statement, hypothesis (H), join J4, and step 3 to step 4. H14's status is proved-conditional.
* **H311.** [h311-floor-small-eccentricity](h311-floor-small-eccentricity.md), **read in full** —
  its statement, the section 4 window sentence, and section 5 (J3).
* **CONSUMERS.** Every file in `three_bodies/leaves` that cites h14 or h311 was checked at its
  citations (section 7). The users of the eccentricity bound all supply a window.
* **E. The density step.** For `0 < b0 < min(eta, 2)` there is a rational `c > 1/2` with
  `b0 < (4c-1)/(2c^2) < eta`; the map is continuous and strictly decreasing on `(1/2, infinity)`
  with range `(0, 2)`, and the rationals are dense. Standard, **not read** from a source.
* **R (alternative for part 1 only).** [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md),
  **read in full.** Its statement and its three hand steps (a Gronwall bound, an outer-distance
  bootstrap, the Jacobi form) are read. Its J2a and h12 section 4 (**read**) say h12's
  `T >= tau1 = 20` is a part-(b') hypothesis, so section 2's short prefix is admissible. R is
  **not** needed for either part: section 2 supplies the unconditional refutation directly, and
  section 3 the necessity.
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
> `e(t) <= C_e p^2` at every `t` of every safe prefix (of any length) whose start satisfies
> h12's `t = 0` data" is **false**.
> (2) **The window clause is necessary**: the band statement "there is `C` with
> `e(t) <= C d p^2` at every point of the safe prefix satisfying (H)" is **false** — so removing
> J4 from h14 (or J3 from h311) makes it false. (3) With the window present, h14 and h311 are the
> honest statements (their `e`-bounds come from note 89 (3)'s contrapositive on a window; one
> units reading in section 5). (4) On a safe prefix `[0,T]` no use of `e` at a time with
> `T - W(t) < t < W(t)` is licensed; for fixed `W`, that set is `(T - W, W)`, empty iff `T >= 2W`.

Parts (1) and (2) are shown in sections 2 and 3, part (3) in sections 4 and 5, part (4) in
section 6.

## 2. Part (1): the unconditional form is false — the `(c,u)` family

Masses `m1 = m2 = 1/2`, `m3 = 1`, as in section 3, so `alpha = beta = 1/2`, `nu = 1/4`,
`K = 2`, `gamma = 1`, `lambda = gamma/nu = 4`, `rho = lambda/K = 2`. Keep the inner state

    q = (0, 8/5),   u = (1/2, 0)      (so r = 8/5, eps = -1/2, e = 3/5; section 3),

and take the outer state `Y = (c u^2, 0)`, `V = (0, 1/(c u))`, with `c` a rational `> 1/2`
and the real parameter `u > 1`. Then `h = Y x V = u`, `L = s + rho h = 2u - 4/5`, and
`p^2 = rho^2 K/L^2 = 8/(2u - 4/5)^2 -> 0` (program
`the_unconditional_family_outer_state_gives_L_and_p_squared`). Also
`B = 1/(2 c^2 u^2) - 2/(c u^2)`, so

    x = -rho B/p^2 = (4c-1)(2u - 4/5)^2/(8 c^2 u^2)
      = xinf(c) (1 - 2/(5u))^2,        xinf(c) = (4c-1)/(2c^2),

and `x < xinf(c)` (program `the_unconditional_family_binding_tends_to_xinf`). On `c > 1/2` the
map `xinf` is strictly decreasing with range `(0, 2) = (0, lambda/2)` (program
`the_unconditional_family_xinf_stays_below_half_lambda_when_c_exceeds_a_half`).

Given `0 < b0 < min(eta, 2)`, choose a rational `c > 1/2` with `b0 < xinf(c) < eta` (step `E`).
For `u` large, `x >= b0`, the tide satisfies `|psi| -> 0`, and `x + |psi| <= eta`; since the inner
state has `eps = -1/2` exactly, `E + 1/2 = -(x + psi) p^2`, so `|E + 1/2| <= eta p^2` and
`E <= -1/4`. All gaps exceed `1` (`r = 8/5`, the outer gap `c u^2 > 8/5` for large `u`), pair 12
is closest, and the point is a point of a safe prefix (`SAFE`). The hypotheses of h12's data hold
(program `the_unconditional_family_meets_the_h12_binding_and_energy_ceilings`), with `p` below
h12's `p0` because `p -> 0`. Yet `e = 3/5` and `p -> 0`, so for every `C_e` and `u` with
`p^2 < 3/(5 C_e)`, `e = 3/5 > C_e p^2` (program `the_unconditional_form_e_is_false_for_every_C_e`).
Hence the unconditional form, about **h12's data alone**, is false.

The restriction `b0 < lambda/2 = 2` is necessary: `xinf(c) < 2` always (R section 3 makes the
same point). This part says nothing yet about h14's or h311's lemmas, which add the band (H);
that is section 3.

**Short prefixes are admitted, and that is the form the consumers use.** The family's inner state
has `a = 1`, `e = 3/5`, so its Kepler orbit has `r >= 1` for at most `pi + 2e < 7`
(one-sided `pi/2 + e`), and its safe prefix is short. h12's hypotheses list also writes
`T >= tau1 = 20`, but that clause is used only in its part (b') (`epsilon >= -1/2 - C p^2` over a
long prefix), not in the instantaneous data; h12 section 4 and r3's J2a say so, **read**. The
statement refuted here is the one h14 and h311 consume — `e` at a point of a safe prefix, of any
length — and a reading that demanded `T >= 20` would make the statement vacuous on this state
instead of false. Either way it does not bound `e` as the consumers need.

## 3. Part (2): the window clause is necessary — the band family `(n)`

**The family.** Masses `m1 = m2 = 1/2`, `m3 = 1`; so `alpha = beta = 1/2`, `nu = 1/4`,
`K = 2`, `gamma = 1`, `lambda = gamma/nu = 4`, `rho = lambda/K = 2`. Take

    inner:   q = (0, 8/5),   u = (1/2, 0);        outer:   Y = (n^3, 0),   V = (0, (5n+4)/(10 n^3)).

Here `(q,u)` is the inner relative state and `(Y,V)` the third body relative to the pair centre;
any such data is a genuine three-body state (choose the pair centre at rest). The integer `n`
runs over `n >= 1000`.

**What it is.** In note-95 units: `r = |q| = 8/5`, `|u|^2 = 1/4`,
`eps = |u|^2/2 - 1/r = -1/2` (so `a = 1`), `s = q x u = -4/5`, `|s|^2 = 16/25`, and
`e^2 = 1 + 2 eps |s|^2 = 1 - 16/25 = 9/25` (h311 section 1(a) proves this identity), so
**`e = |b| = 3/5` exactly**, for every `n`. Further `h = Y x V = (5n+4)/10`,
`L = s + rho h = -4/5 + 2(5n+4)/10 = n`, `p^2 = rho^2 K/L^2 = 8/n^2`, and, with
`w = |V| = (5n+4)/(10 n^3)`, `B = w^2/2 - 2/n^3`, so

    x = -rho B/p^2 = (400 n^3 - 25 n^2 - 40 n - 16)/(800 n^4) =: xf(n).

Every one of these is a program theorem
(`the_inner_state_is_a_kepler_ellipse_of_axis_one_and_eccentricity_three_fifths`,
`the_band_family_outer_state_gives_L_equal_to_n_and_p_squared_8_over_n_squared`,
`the_band_family_binding_and_its_band_placement`).

**The band holds with `d := xf(n)`.**

* `x = d`, so `d <= x <= 6d`; `d <= 1/60`; and `kappa1 p^4 <= d` for `n >= 1000`
  (program `the_band_family_binding_and_its_band_placement`). Here `kappa1 = 1516544` for these
  masses by h14's own formula `kappa1 = gamma(1024 S_0^2 + 1286144)`, `S_0 = 15`.
* `0 < p <= p1`. `p^2 = 8/n^2 <= 1/120` (h14 section 3), `p^2 <= 841/2812500`, i.e.
  `p <= 0.29 rho sqrt(K)/S` (h14's binding section-3 condition, `S = 15 sqrt 10`); h14 section
  4's conditions hold too, since `sqrt(K) p = 4/n` makes
  `n^2/128 - 112/n - 51/25 > 0`, with `6272(1+gamma) p^4 < 1/1000` and
  `8192 gamma p^6 < 1/1000`. Also `p <= p1` for **every** ceiling `p1`, because `p^2 = 8/n^2`
  and `n` is free (programs
  `the_band_family_satisfies_h14s_section_three_and_four_conditions_for_every_n_ge_1000`,
  `the_band_family_meets_every_p_ceiling_p1`). Finally h311's extra condition `p^4 <= d/C`, for
  a `C` depending only on the masses, holds for every `C` once `n^3 >= 129 C`, since
  `p^4/d = 51200/(400 n^3 - 25 n^2 - 40 n - 16) <= 129/n^3` (program
  `the_band_family_meets_every_h311_p4_over_d_ceiling`). So the family meets h311's `p, d`
  conditions as well as h14's.
* `|Delta| <= d`. With `eps = -1/2` exactly, `Delta = -x - psi`. The pair is perpendicular to
  the outer body: `q . Y = 0`, and each of `|Y + beta q|, |Y - alpha q|` has square
  `R^2 + 16/25 > R^2` with `R = n^3`, so both exceed `R` and
  `Psi = 4[1/sqrt(R^2+16/25) - 1/R] < 0` exactly (program
  `the_pair_is_perpendicular_to_the_outer_body_for_every_outer_radius`). And
  `|Psi| <= 2 c / R^3 = 32/(25 R^3)` with `c = 16/25` (program
  `the_tide_of_a_perpendicular_state_is_at_most_the_const_over_R_cubed`), so
  `|psi| = |Psi|/p^2 <= (32/(25 n^9))(n^2/8) = 4/(25 n^7) < x` (program
  `the_band_family_tide_is_below_the_binding_for_every_n_ge_1000`). Since `psi < 0` and
  `psi > -2d`, the generic lemma `the_delta_is_within_the_band` gives `|Delta| < d`.
* **Point of a safe prefix.** `r = 8/5 > 1`, and `d13^2 = d23^2 = n^6 + 16/25 > 1`, so all gaps
  exceed `1` and pair 12 is closest, with a margin (program
  `the_band_family_gaps_are_safe_for_every_n_ge_1000`). The smooth solution exists and, by
  continuity, keeps all gaps `>= 1` on a small interval through the point. So the point is a
  point of a safe prefix (`SAFE`).

**The conclusion fails.** At the member `n = 1000`,
`15 d p^2 < 6 x 10^-8` and `50 d p^2 < 2 x 10^-7`, both far below `e = 3/5`; in general
`d p^2 < 4/n^3` and `15 d p^2 < 60/n^3`, `50 d p^2 < 200/n^3` (program
`the_band_family_conclusion_of_h14_and_h311_fails_for_every_n_ge_1000`,
`the_band_family_at_n_equal_1000_shows_the_numbers`). So:

> At this point every hypothesis of h14 holds **except J4**, and the conclusion `|b| <= 15 d p^2`
> is false. Likewise for h311 except J3 (its hypotheses `|E+1/2| <= d p^2` and
> `d p^2 <= -rho B <= 6 d p^2` hold, with `-rho B = x p^2 = d p^2` at the lower end, as do its
> `p, d` conditions above), and `e = 3/5 > 50 d p^2`. **h14 without J4 and h311 without J3 are
> false.**

Moreover no constant works: for every `C > 0` some member has `e = 3/5 > C d p^2`, so not only
h14's 15 and h311's 50 but **every** constant fails on this band without a window (program
`no_constant_whatsoever_bounds_the_band_family_eccentricity_without_a_window`).

**Why this is sound and not circular.** Each state is written down and its quantities are
computed from the definitions; no orbit is integrated. The argument re-derives nothing about r3.
The band pins `a = 1` exactly here (the inner state has `eps = -1/2`), but leaves `e` free at
fixed `eps` (the Kepler identity `e^2 = 1 - |s|^2/a` allows every `e`), so the only extra input
that can bound `e` is the window.

**No window is present (interpretation).** `a = 1`, so `W = 7 a^{3/2} = 7` for every member. The
inner orbit is the Kepler ellipse with `a = 1`, `e = 3/5`; it has `r >= 1` only on the arc through
apoapsis, of one-sided duration `pi/2 + e < 11/7 + 3/5 < 7` in inner units (program
`the_kepler_arc_with_r_at_least_one_is_shorter_than_the_window`; `pi < 22/7`; from Kepler's
equation the one-sided duration is exactly `pi/2 + e`). The tide is negligible, so the actual safe
prefix keeps `r >= 1` only within at most about `2.17` inner units of the start, in one direction
or the other — shorter than `W = 7`. Hence no point of it owns a one-sided window of length `W`,
exactly where h14 step 3 and h311 J1 want one. This is a reading (the tide correction is an
estimate), not a program check, and it is *not* needed for the refutation.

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
`the_window_of_seven_axis_units_is_seven_a_to_the_three_halves`); a one-sided window of
`20` therefore contains `[t, t+W]` (program `a_one_sided_window_of_twenty_contains_the_window_of_W`).
The phrase "20 **physical** time units" is read as **20 note-95 time units**, settled by
[r2-g6a-units-dictionary](r2-g6a-units-dictionary.md) section 6 correction 1 ("`20` means
`20 sqrt(d^3/mu)`"), which also settles the O4 worry of the r3 window leaf: `20` note-95 units is
exactly `20 sqrt(d^3/mu)` physical, with **no** `sqrt(kappa)` factor. h14's own parenthetical
("seven axis units is at most `7 x 2^{3/2} < 20` physical units") says the same.

**Rate.** h14 J4 quotes `|dx/dt| = O(p^7)` and concludes a traverse of length `>= d/p^7 >> 40`.
That rate follows from h311 J2': `rho B' = V . grad Psi`, with `|V| = O(p)` and
`|grad Psi| = O(p^8)`, so `(rho B')^2 = O(p^18)` and `|dx/dt| = |rho B'|/p^2 = O(p^7)` (program
`the_rate_of_x_is_order_p_to_the_seventh`, the same derivation as h15 section 6). Every point of a
traverse of length `L >= 2W` has one side free (program
`a_traverse_of_two_windows_has_one_side_free`); that `d/p^7` exceeds `2W` for `p` small depending
on `d` is elementary arithmetic (it keeps h14's J4 consistent, and is not used by the refutation).

## 5. Part (3): h311 — the window, one units reading

h311's lemma takes the window (J3) as a hypothesis and its section 4 states the window as "7 inner
time units (7 a^{3/2} in physical time)". So h311 also invokes `e` only at a windowed time.
**Corrigendum 1 (kept).** "7 inner units" is `7 a(t)^{3/2}` physical (`W(t)`). h311's own bound
`a <= 2` gives `W < 20`; with the further smallness `C p^2 <= 13/200` used by the sibling
[h4-k7-clock-osculating-window-closure](h4-k7-clock-osculating-window-closure.md), `a <= 1.26`
and `W < 10` (program
`the_window_of_seven_axis_units_is_below_ten_when_the_axis_is_at_most_one_point_two_six`).

**Corrigendum 2 of the previous attempt is withdrawn (units error).** The previous leaf claimed
h311's J3 constant `14` "must be `2W`, i.e. `40` (or `20`), not `14`". That treats the `14` as
physical time while the window `7` is in inner time. In fact h311's J3 says, verbatim, "the
traverse lasts longer than **14 inner time units**", and the window is "**7 inner units**" — the
same units. So `14 = 2 x 7 = 2 W` exactly, and `L >= 2W` is satisfied as stated: on `[0,L]`, a
point at `s` has `max(s, L-s) >= L/2 >= 7 = W`, so at least one side carries a window (program
`a_traverse_of_two_windows_has_one_side_free`). The only real nit is in h311 section 5's *prose*:
it writes "the traverse takes at least `c d p^{-7}` time units. For fixed `d` and `p` small this
exceeds `14`", comparing a physical length to the number `14` (inner units). The comparison should
be to `14 a^{3/2}` physical, which holds a fortiori since `c d p^{-7}` is enormous for small `p`.
So **h311's J3 is correct as written**; no constant needs changing.

## 6. Part (4): the no-window region

For a safe prefix `[0,T]` and fixed `W`, a time `t` has no one-sided window iff `t + W > T` and
`t - W < 0`, i.e. `T - W < t < W` (programs `no_window_means_inside_the_open_interval`,
`inside_the_open_interval_means_no_window`). It is nonempty exactly when `T < 2W`; if `T < W`, no
time has a window (program `a_prefix_shorter_than_one_window_has_no_window`). Section 3's states
sit exactly here: `a = 1`, `W = 7`, and the one-sided prefix has length `< 7`. On this set **no**
bound on `e` is licensed.

## 7. The consumers (survey)

Every file in `three_bodies/leaves` that cites h14 or h311 was checked at its citations. Those
that **use** the eccentricity bound all supply a window; the rest are sources or cite only the
counterexample.

| Leaf | Role | Window |
|---|---|---|
| h14 | source | J4: one-sided 20 (>= `W < 20`) |
| h311 | source | J3: `W(t) = 7 a^{3/2}` (< 20; < 10 with the extra smallness) |
| [h15](h15-traverse-selection.md) section 6 | uses `e` | traverse `>= d/p^7 >> 2W`, one side free |
| [h323](h323-diagonal-neighborhood.md) J5, section 7 | uses `e` | "seven-unit window ... lies in the traverse" |
| [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) section 3 | uses `e` | via note 185 section 2 ("at least 20 units ... more than seven after rescaling") |
| [h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md) | uses `e` through h323 | inherits h323's window |
| [h4-k4-cnew-d-uniform-a1](h4-k4-cnew-d-uniform-a1.md) | uses h311 only for `p^4 <= d/C` | n/a (no use of `e`) |
| [r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md), the other `r2-g6a-*` | **source** of h14/h311 | n/a |
| the `r3-k7-*` leaves | sources / counterexample | n/a |
| the `h4-k7-clock-*` siblings | cite the counterexample / restate the window clause | n/a |

No file uses `e` without a window. So the `CONSUMERS` step is a complete citation survey, not an
open audit item. (It is still a reading, so the leaf is not closed.)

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

1. **What the leaf can and cannot program.** The scalar claims this leaf needs are comparisons of
   polynomials (with roots) in named real unknowns, checked by a decision procedure. The prover
   also has motion rules (`change`, `lasts`, `gronwall`, `reaches`, `arrival`), so it is **not**
   true that it cannot reason about a flow; but using them would mean building the three-body world
   and importing the other leaves' hypotheses, which this static propagation leaf does not do. Its
   job is a static refutation: the counterexample is data, not an orbit, and its arithmetic is
   exactly what the program checks. What remains outside the program is that the data is realised
   by the smooth three-body flow through the point (`SAFE`, local existence and continuity) and
   that the state's quantities are note 95's quantities (`DEF`, definitional). The *existence* of a
   counterexample is an existential; section 3 removes that wall as far as it can by exhibiting the
   state and its parameter, leaving only the local realisation `SAFE` and the definitional match
   `DEF`; `H14`, `H311`, `CONSUMERS` and `E` are separate readings or standard steps. A longer
   traverse and the windowed eccentricity lemma are other leaves' work, not this one's.
2. **Readings.** `H14`, `H311`, `CONSUMERS` are statements about *other files*. No program can
   check them, and this is a propagation leaf, so it cannot supply them. `E` and `SAFE` are
   standard facts (density, local existence) that are not written as chemlean rules here. The
   honest status is `proved-conditional`.

## 10. Named `sorry` steps and what stays open

The six program `sorry` steps are: `DEF` (the note-95 definitions, read), `SAFE` (each family state
is a point of a safe prefix; local existence and continuity), `H14` (h14's statement and J4, read),
`H311` (h311's statement and J3, read), `CONSUMERS` (the citation survey, read), and `E` (the
rational `c`, a standard density step). These are not "exactly the reads": the prose above also
records further joins by reading (note 89, the units dictionary, note 184, note 185) that are not
program `sorry`s. Open items this leaf does **not** settle: the windowed eccentricity lemma itself
(the forward hit theorem and the direct anchor theorem), h14's and h311's remaining joins (note 89
(3), the tide, the a priori bounds), and h15's J1 to J6. What is newly settled: the window clause
is necessary (explicit families), the r3 dynamical steps are off the critical path, and h311's J3
is correct as written (the previous "Corrigendum 2" was a units error).

## 11. What a second reader must check

* that each family's quantities are as computed (program-checked), and that the band-family member
  satisfies h14's hypotheses except J4 and h311's except J3 (section 3), including h311's
  `p^4 <= d/C` for its own mass-dependent `C`;
* that `Delta = -x - psi` (using `eps = -1/2`) with `psi < 0` and `|psi| < x` gives
  `|Delta| < x = d` (program-checked);
* that each member is a point of a safe prefix (`SAFE`: `r = 8/5 > 1`, other gaps
  `n^6 + 16/25 > 1`, continuity);
* that h12's `T >= tau1 = 20` is a part-(b') hypothesis (h12 section 4, r3 J2a), so part (1)
  legitimately refutes the short-prefix form the consumers use;
* that the safe prefix has no window of length `7` (the Kepler arc lasts `pi + 2e < 7`, one-sided
  `pi/2 + e < 7`, plus the tiny tide), and that this is not needed for the refutation;
* that h311's `14` and `7` are both inner units, so `14 = 2W` and J3 is correct as written;
* that the consumer survey (section 7) covers every file citing h14 or h311.

Until a genuinely independent agent checks these, the leaf is proved-conditional and **not**
strictly closed.

## Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-counterexample-propagation.chem.py`:
`not finished (35 theorems; resting 6 on sorry, 26 on assumptions)`.
`uv run chemlean --sorries` on the same file lists exactly `DEF`, `SAFE`, `H14`, `H311`,
`CONSUMERS`, `E`. `uv run ruff check` and `uv run ruff format --check` pass. Full-repo checks
(pytest, `--sorries` on `general_theorem.chem.py`) belong to the final judge and were not run
here. No other file was edited; no round-1, round-2 or round-3 leaf, no chemlean, and no other
worktree was touched.
