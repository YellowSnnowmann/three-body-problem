# CORE-H-k7-clock: judge's verdict on the original core

Worktree `worktrees/h-polar-leaves`, branch `h-polar-leaves`, HEAD `e3fcd35`.
This is the strict Sonnet judge for the original core **k7-clock / G6a-note89** (node
H1 of [LEAF_B.md](../../LEAF_B.md); the clock lemma of
[note 89](../notes/89-b-binary-clock.md), its consumer
[h12-nearest-pair-trapped](h12-nearest-pair-trapped.md) parts (i)/(ii)/(b'), and the
inner floor of the H-ROUND3 k7 chain). I read the actual `.md` and `.chem.py` files and
the cited r2/r3/note dependencies; the JSON verdicts were not trusted.

**VERDICT: closed = false.** The core is **true** and now has a complete **hand proof** in
the direct family ([direct-input-packet](h4-k7-clock-direct-input-packet.md),
[direct-first-exit](h4-k7-clock-direct-first-exit.md),
[direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md),
[direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md),
[direct-global-floor](h4-k7-clock-direct-global-floor.md),
[direct-windowed-eccentricity](h4-k7-clock-direct-windowed-eccentricity.md)); every read
join of the old chain is re-derived inside the family, and the programs carry **no
`sorry`**. But the core is **not strictly closed**: (1) the whole chain rests on a named,
unshown one-variable-analysis base (FTC, chain/product rule, MVT/mean-value inequality,
IVT, inverse function theorem, Fubini, Duhamel's uniqueness/energy identity, the polar
angle, `pi < 3.1416`) that chemlean provably cannot carry; (2) no **independent second
agent** has checked the six direct leaves — each states so itself, and they were not in
this run's audited set; (3) one of the two `(3*)` proofs has a circular write-up of
`T* > 2 pi`. No open *mathematical* input remains beyond the analysis base.

## 1. The original core, stated exactly

Note-95 units: pair floor `d = 1`, `G M = 1`, energy `G m1 m2 / d`; free masses
`m1, m2, m3 > 0`, `M = m1 + m2`, `gamma = m3/M > 0`, `c = max(m1,m2)/M in (0,1)`. With
`q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - X`, `R = |Y|`, `w = Y·V/R`,
`s = q x u`, `eps = |u|^2/2 - 1/r`, `w = -eps`, `a = 1/(2w)`, `rho = 2/r - |u|^2 = 1/a`.
Fix note 89's setting and its hypothesis (1):

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma)/(2 D^2),   lambda = 2 gamma/D^3 <= 1/1000,
    rho(0) = 2/r0 - |u0|^2 = 1.

Prove, for **every safe prefix** `[0,T]` (all three mutual distances `>= 1` at every `t`)
and every `0 < p < p0` (`p0` explicit, mass- and eta-only):

**(I) the periapsis hit test (3)/(3\*).** There is `t_m <= 6.53` (axis time) with
`r(t_m) <= 1 - e0 + 157 lambda`, `e0 = sqrt(1 - |s0|^2)`; equivalently, at any
forward-windowed anchor, `a(1-e) >= 1 - theta` with `theta = 2512 gamma a^4/R^3`,
`theta <= C0 p^3`, `C0 = 321536 gamma / c1^3`.

**(II) the inner energy floor (b').** `eps(t) >= -1/2 - C' p^2` on every safe prefix of
every length `T >= 0`, with `C' = C0 + eta + C + (199/10) K3`,
`K3 = 128 gamma C1 sqrt(2 kappa)/c1^3`; plus `rho B(t) <= C'' p^2` and `I = sqrt(a) >= 1 - C' p^2`.

**(III) the window-conditioned eccentricity form.** At every `t` whose one-sided window of
length `W(t) = 7 a(t)^{3/2}` lies in `[0,T]`, `e(t) <= (3/2)(4 C p^2 + theta) <=
(3/2)(4 C + C0) p^2`; coverage `T >= 39.8`, or `T >= 20` once `C p^2 <= 13/200`.

Obligations: (a) respect the **apoapsis counterexample** — the unconditional
"`e <= C_e p^2` at every time of a short safe prefix" is **false** for
`0 < b0 < min(eta, lambda/2)`; (b) never use the refuted `tau1 = 40`, the refuted
"`min(0,w0)` covers the reversed window", or the strict-false "`T* >= 2 pi`" form;
(c) strict closure.

## 2. What was checked

Read in this worktree: note 89 (all five sections); note 95 section 1; LEAF_B.md H/H6/H7;
H-README.md; H-ROUND3.md section k7; the six direct leaves in full; and the k7 h4/r3
siblings named below. Programs run with `uv run chemlean` (all exit 0; `ok` = no `sorry`):

| Program | Result |
|---|---|
| direct-input-packet | ok (9 assertions, 19 theorems; 19 on assumptions) |
| direct-first-exit | ok (16 theorems; 9 on assumptions) |
| direct-sundman-oscillator | ok (5 assertions, 14 theorems; 13 on assumptions) |
| direct-anchor-conversion | ok (reported clean; `--sorries` empty per the leaf; program is slow) |
| direct-global-floor | ok (5 assertions, 35 theorems; 33 on assumptions) |
| direct-windowed-eccentricity | ok (21 theorems; 16 on assumptions) |

Every direct program has `--sorries` empty; none contains a `sorry` (the only hits are
docstring words). Not run here (final judge's job): full `pytest`, repo-wide `ruff`,
`--sorries` on `general_theorem.chem.py`.

## 3. Strategy 1 (Sundman-clock closure): the winning route

The six direct leaves are a single self-contained chain. Each removes the read joins the
r3 chain left open.

- **direct-input-packet: proved.** Derives the Jacobi identities `E = eps + rho B - Psi`,
  `L = s + rho h` and `rho' = -2 u·T` from Newton (sections 2-3); re-proves h12 (i)
  trapping (`r <= C1`, pair 12 closest at every time, `d13,d23 >= c1/p - C1`) and h12 (ii)
  (`R >= c1/p - 2 C1`, `|s| <= C_s`, `|Psi| <= C_Psi p^2`, `rho B >= -C_B p^2`,
  `eps <= -1/2 + C p^2`, `a <= 2`) **without** h12 (b'); derives the axis bounds
  `1/2 <= a <= 2`, the axis-unit dictionary, condition (1) in the **`-7|w'|` form** at
  `D = R'/2` with margin `5/2 - 2.04 = 0.46 > 0`, and `lambda <= 1/1000` for small `p`.
  This discharges the global-floor J1 (Jacobi) and J2 (h12 (i),(ii)) joins.
- **direct-first-exit: proved.** From Newton, the sharp field bound
  `|DG(W)v| <= 2|v|/|W|^3` (constant sharp, Lagrange gap machine-checked), the segment
  hypothesis **derived** (`r < 2.04`, `R >= D + 2.04c` => segment distance `> D`), the
  closed-set first-exit with **no floor `d`**, giving `|rho-1| <= 14.112 lambda < 15 lambda`,
  `r < 2.04`, `r|u| < 1.008`, `|T| <= lambda r`, `|B| <= lambda r^2`, `|Y''| <= (1+gamma)/D^2`
  on `[0,7]`. Discharges global-floor J3 (S3).
- **direct-sundman-oscillator: proved-conditional (on the analysis base).** The clock
  `tau = int ds/r`, `dt/dtau = r`, the regularised oscillator `r_tautau + r = 1 + f`,
  `f = (1-rho)r + rB`; `|f| < 39.2 lambda`; Duhamel; `|delta| <= 157 lambda`; the
  integrated-twice identity; the turn integrals; and, **via the correct `tau1 = min(T*,2pi)`
  device**, `t(tau1) <= 2pi(1+39.2 lambda) < 6.53 < 7` hence `T* > 2 pi`; then the polar
  minimum `r(tau_m) <= 1 - e0 + 157 lambda`. No read join.
- **direct-anchor-conversion: proved.** `(3*)` and the note-95 conversion: `rho_ax = 1`,
  `theta = 157 a lambda = 2512 gamma a^4/R^3`, `a(1-e) >= 1 - theta`, `theta <= C0 p^3`
  (`8·2512·16 = 321536`), the energy floor for every `theta >= 0`, and the physical
  periapsis/spin inequalities (`2512`, `5024`). `pi < 3.1416` is proved in-file (Machin).
  This is the home of the windowed-eccentricity join A.
- **direct-global-floor: proved-conditional (J1,J2,J3 read, all discharged by the three
  leaves above).** The kinetic bound `|u|^2 <= 2 kappa`, the segment tide `|T| <= K p^3`
  (`K = 128 gamma C1/c1^3`), the drift `eps' = u·T`, the anchor bound A1 (sections 6-7),
  and the exhaustive three cases (`t+19.9<=T`; `T>=19.9, t>T-19.9`; `T<19.9`) giving
  `(b')`: `eps(t) >= -1/2 - C' p^2` for every `t` of every `T >= 0`, plus
  `rho B <= (eta+C+C')p^2` and `I >= 1 - 2C' p^2` (the core's sharper `1 - C' p^2` also
  follows from `1/sqrt(1+2x) >= 1-x`). Non-circularity is shown: no hypothesis uses `(b')`.
- **direct-windowed-eccentricity: proved-conditional (one join, A, discharged above).**
  The reversal is proved from Newton (position-only forces); the anchor theorem is applied
  in **either** direction using the `-7|w|` form; the coverage and its exact complement
  `(T-W, W)` are stated; and no claim is made in the no-window region.

**Strategy 1 outcome: the core is proved.** Given hypothesis (1) and a classical safe
prefix, the chain proves (I), (II), (III) with the exact constants, respects the apoapsis
counterexample, and uses `T* > 2 pi` strictly. Its only unshown input is the analysis base.

## 4. Strategy 2 (two-clock, angle reparametrisation): redundant, and partly open

- [element-tube](h4-k7-clock-element-tube.md): **proved, strict_closed = true** (the one
  leaf a second agent certified). The element drifts `|s-s0| <= 29 lambda`, `|e-e0| <= 29 lambda`
  on `[0,7]` via the sharp `r <= 400/197` (the literal `7·2.04^2 < 29` is **false**).
- [lifted-hit](h4-k7-clock-lifted-hit.md): **reduced / gap.** The turn-time bound
  `t_m <= 6.517 < 6.53` is **circular** as written (the pointwise bound needs `[0,6.53]`,
  the integral over the turn needs `t_m <= 6.53`); the maximal-prefix repair needs
  `T_m >= 7` and gives `6.5273 < 6.53`, but that is a hypothesis change, not made.
- [binet-timing](h4-k7-clock-binet-timing.md): **reduced.** The unconditional
  "periapsis for every phase" is **false** (an admissible forcing with a single maximum);
  only a turning point is forced for `e0 > ~3 M lambda`, and a periapsis only for
  `e0 > ~20.5 M lambda`. The crude fixed-`h` comparison cannot reach `6.53`.
- [two-clock-cover](h4-k7-clock-two-clock-cover.md): **proved-conditional**; shows the
  dichotomy is exhaustive but **not needed**, because the single Sundman clock already
  supplies `(3*)` for every spin.

**Strategy 2 outcome: no alternative to Strategy 1.** Its constants (`44, 45 < 157`) fold
into the same `theta`; its Binet timing is open; the core does not use it.

## 5. Strategy 3 (obstruction and separation): scope and the tool boundary

- [no-integral-rule](h4-k7-clock-no-integral-rule.md): **proved-conditional (metatheorem).**
  Every chemlean formula is a field-and-sqrt expression of finitely many atoms
  (`unknown/root/inverse`); no rule introduces a derivative or integral. So the calculus
  layer (Duhamel, the turn integrals, the Binet elimination, the lifted angle) is not a
  derivable chemlean theorem. This is why every k7 program that touches analysis carries a
  named `sorry` in the r3 chain — and why the direct leaves' analysis lives in prose.
- [calculus-base](h4-k7-clock-calculus-base.md): **refuted** as literally stated (the list
  `L` omits the integral order laws, angle addition, periodicity, `pi`, Fubini, the
  mean-value inequality, (H3)). Corrected: the minimal core is `{completeness of R;
  chain/product + FTC/Leibniz + IFT; the trig circle}`, with the mean-value family,
  `pi < 22/7`, the trig addition formulas and IVT derived from it.
- [calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md): **proved-conditional.**
  One finite base `B1..B9` is sufficient for the whole clock layer, each item proved once
  in prose; `D6` (Fubini) and `D7` (integration by parts) are derived.
- [section3-section5-separation](h4-k7-clock-section3-section5-separation.md):
  **proved (with a corrected bullet).** Note 89 (2), section 3's lifted clock and section
  5's general `a`-bound are used by **no** leaf of the `(3)/(b')` chain; the one-clock core
  does not need them. (Corrected: two-clock-cover rests on the one clock, not the lifted
  branch.)
- [counterexample-propagation](h4-k7-clock-counterexample-propagation.md):
  **proved-conditional.** Turns the window clause into a **proven necessity**: the
  `r3` family at fixed binding `b` lies inside h14's/h311's band with `e(0) = 1/2`, safe
  prefix `[0,4] < W = 7`, so h14-without-J4 and h311-without-J3 are false. Carries the
  window clause to its consumers.

## 6. Refutations and their parent consequences

1. **The unconditional eccentricity bound is false** (apoapsis counterexample). Consequence:
   `h14` (`|b| <= 15 d p^2`) and `h311` (`e <= 50 d p^2`) **must** invoke `e` only at times
   with a one-sided window of length `W(t) = 7 a^{3/2}`; no use of `e` within `W` of the
   start or end of a prefix shorter than `2W` is licensed. Carried by
   counterexample-propagation; the direct chain already states `(III)` windowed.
2. **`tau1 = 40`** (round-2 refutation stands): no lower bound on `T` is needed; the
   three-case tiling replaces it.
3. **`min(0,w0)` does not cover the reversed window**: exact witness
   (`gamma=1, c=1/2, D=20, R0=22, w0=1`); the `-7|w|` form is used and implies both signs.
4. **`T* >= 2 pi` (non-strict) is not used**: the chain proves `T* > 2 pi` strictly.
5. **The calculus-base lemma `L` is incomplete** (refuted); the corrected minimal core is
   the `{completeness, derivative rules + FTC/Leibniz + IFT, trig circle}` above.
6. **lifted-hit's turn-time bound is circular** and **binet-timing's every-phase periapsis
   is false**; neither is needed by the core (Strategy 2 is redundant), but they must not be
   cited as closing it.
7. **Note 89 section 5's general `a`-bound and statement (2) are outside the core** and are
   not proved by any `(3)/(b')` leaf; "close note 89" must be read as `(3)+(b')` only.

## 7. Verified unconditional results

- **`(I)`, `(II)`, `(III)` as hand proofs** in the direct family, with the exact constants
  `157`, `2512`, `321536`, `128`, `C' = C0 + eta + C + (199/10) K3`; every program
  `--sorries` empty; `14.112 < 15`, `39.089664 < 39.2`, `156.8 <= 157`, `2pi(1+39.2/1000)
  < 6.53` all machine-checked.
- **The `d`-free first-exit tube** `|rho-1| < 15 lambda`, `r < 2.04`, `r|u| < 1.008`,
  `|T| <= lambda r`, `|B| <= lambda r^2` on `[0,7]` from condition (1) alone (no floor `d`).
- **The element tube** `|s-s0| <= 29 lambda`, `|e-e0| <= 29 lambda` (element-tube, second-
  agent verified) — Strategy 2, not needed for the core.
- **The one-place base** `B1..B9` suffices for the clock layer (calculus-base-one-place).
- **The metatheorem** that chemlean cannot state or derive the calculus layer
  (no-integral-rule).
- **Scope**: note 89 (2)/section 3/section 5 are not premises of the core
  (section3-section5-separation).
- **Window clause necessary** for h14/h311 (counterexample-propagation).

## 8. Remaining blockers (mathematical)

1. **The analysis base is the sole unproven input of the core, and it is not a
   machine-checkable step.** The direct chain invokes, in named prose: the FTC and Leibniz
   rule; the chain and product rules; the mean value theorem / mean value inequality;
   "zero derivative on an interval is constant"; the inverse function theorem; Fubini; the
   Duhamel uniqueness/energy identity `(w')^2 + w^2` const; the existence of the polar angle
   of a nonvanishing planar vector; and `pi < 3.1416`. No leaf re-derives these from a
   source and chemlean cannot express them (blocker 1 of
   [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md)). Under the strict rule
   ("no `sorry`, no hand join that is only read, no open reduction, no missing case") this is
   an unresolved condition on every leaf of the chain.
2. **No independent second-agent check of the six direct leaves.** Each of the six states in
   its closing section that the required second-agent check has **not** been performed; the
   direct leaves were not among this run's audited set. The `strict_closed = true` claimed by
   [element-tube](h4-k7-clock-element-tube.md) is for one Strategy-2 leaf only and does not
   cover the core chain.
3. **A concrete write-up defect in one of the two `(3*)` leaves.** direct-anchor-conversion
   section 3d writes `t(2 pi) = 2 pi + int_0^{2pi} delta` and concludes `T* > 2 pi` from it
   *before* it knows `2 pi in [0, T*]`; as written the step is circular (the identical slip
   was fixed in direct-windowed-eccentricity section 4). The conclusion is true and is
   obtained correctly by the `tau1 = min(T*, 2 pi)` device in direct-sundman-oscillator
   section 9 and direct-global-floor section 6, so the conjunction is not broken — but the
   family is not audit-clean.
4. **The redundant Strategy-2 branch retains open/refuted pieces** (lifted-hit circular;
   binet-timing reduced; osculating-calculus-base refuted as stated). They do not block the
   core but must not be read as closing it.

No other open mathematical input remains: every read join (global-floor J1/J2/J3;
windowed-eccentricity join A) is discharged inside the direct family, and the core's
quantifiers and constants match the leaves.

## 9. Quantifiers and degenerate cases

- **Every `T >= 0`**: the three cases exhaust `[0,T]` for all `T` (including `T = 0`,
  `T = 19.9`, `T = 39.8`); case 1 vs case 2 split at `t = T - 19.9`.
- **`gamma = 0`**: excluded by `m3 > 0` (needed for the strict `|rho-1| < 15 lambda`); the
  direct leaves state this.
- **`e0 = 0`** (circular inner state): `k = 1`; the polar minimum still gives
  `r <= 1 + 157 lambda`.
- **`|s0| = 0`** (radial): `e0 = 1`; the polar angle `(cos,sin) = -(r0-1, y0)/e0` exists.
- **Both signs of `w0`**: covered by the `-7|w|` form; the `min(0,w0)` form is refuted.
- **The apoapsis counterexample** (`a = 1`, `e(0) = 1/2`, safe prefix `[0,4] < W = 7`): no
  time of it has a window, so A1 is vacuous there and it falls under global-floor case 3
  (`T < 19.9`), anchored at `t = 0` with the h12 `t = 0` data — consistent, not dodged.
- **No claim in the no-window region** `(T - W, W)`: `(III)` is asserted only at windowed
  times, and the unconditional bound there is false.

## 10. Verdict and the one highest-value next step

**closed = false.** The original core `(I)+(II)+(III)` is true and is now a complete hand
proof in the six-leaf direct family, with every read join discharged inside the family and
no program `sorry`. It is not strictly closed: the proof rests on the unshown one-variable
analysis base that chemlean provably cannot carry, no independent second agent has checked
the direct chain, and one of the two `(3*)` write-ups (`T* > 2 pi`) is circular as written.
No genuine open *mathematical* input remains beyond the analysis base — this is the nearest
core in the whole H subtree.

**Highest-value next step.** Have an independent second agent re-derive the six-leaf direct
chain end to end — direct-input-packet -> direct-first-exit -> direct-sundman-oscillator ->
direct-anchor-conversion -> direct-global-floor -> direct-windowed-eccentricity — after
fixing direct-anchor-conversion section 3d to the `tau1 = min(T*, 2 pi)` form already used
in direct-sundman-oscillator section 9 and direct-global-floor section 6, and record the
analysis base `B1..B9` of
[h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md) once as the
accepted ambient input. That is the only remaining condition between the current
"proved but unaudited" state and strict closure; if strict closure is read to forbid any
unshown analytic step, then no program can meet it and closure would require a chemlean PR
adding derivative and integral rules (the obstruction of
[h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md)).
