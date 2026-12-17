# b4-s1-excursions-parent-assembly: the S1 parent theorem for one admitted launch

Node S1 of [LEAF_B.md](../../../LEAF_B.md) (group `s1-excursions`, residual
**s1-excursions-r1**: "parent S1 has no single proof"). This leaf is the assembly the group
asked for: **one theorem for every admitted outbound launch**, proved by composing the
existing S1 leaves into a single statement, with the complete grazing triage and the P2/P3
equality interface.

**Status: proved-conditional.** The assembly itself is a proven implication: given the
one-excursion drift DR (a theorem in the repo, conditional on the tidal theorem and the
Beta integral), every admitted launch keeps every gap above `d`, the pair stays nearest,
and the excursion ends at re-entry with a fresh margin or continues as a genuine final leg
with positive clearance. The residual nondeterminacy is the **grazing band** (an open named
`sorry` in the leaves) and the **P2/P3 equality case** (owned by node P). In the program
`b4-s1-excursions-parent-assembly.totum.py` the assembly `admitted_launch_assembly` rests on
**no `sorry`**; its unproved inputs enter only as theorem hypotheses. Since 2026-12-17 the two
inputs are also named there, for the tree: `the_drift_input_DR` calls `dr_uniform_in_B` of
[b4-m1-margin-c1-drift-uniform-in-b](b4-m1-margin-c1-drift-uniform-in-b.md) (join J-DR, §10),
and `the_grazing_band_input` is the one named `sorry` of the program.

## What is shown, in one paragraph

Behind every admitted launch there are three facts. (1) The corrected **`d <= a` pericentre
identity** `J = (kappa/a)(p-d)(Q-d)` picks the pericentre factor: with `d <= a` the factor
`Q-d >= 0`, so `J >= 0` forces `p >= d`, and with `Q <= 2a` it gives the gap
`p - d >= J/(2 kappa)`. (2) **A3** (`S >= 2 a_hi + d`) gives both far gaps `>= d` by the
reverse triangle inequality. (3) The pair stays **nearest** once `S >= 2 r_max`. The drift
DR degrades `J` by the additive `Loss <= C_L S^{-3/2}`, so at re-entry `J >= 3 j_l/4` and
the launch is admitted afresh. This is the whole one-excursion floor, with no sum over
trips. The **grazing triage** is the exact split `j_l > Loss` (clear) versus `j_l <= Loss`
(band); the **final-leg** case replaces re-entry by `t1 = infinity` with the same proof.
The **equality case** `J_infty = 0` is not an S1 statement and passes to P2/P3.

## 1. Setting and notation

Units: `G` absorbed into the masses. Masses `m1, m2, m3 > 0`; pair `(1,2)`, far body `3`
(any labelling, so all three far-body choices are covered). Put

```
kappa = m1 + m2,   m_tot = m1 + m2 + m3,
q = x2 - x1, r = |q|,   ctr = (m1 x1 + m2 x2)/kappa,   Y = x3 - ctr, R = |Y|,   N = Y/R,
u = q',  s = q x u,  eps = |u|^2/2 - kappa/r,  a = -kappa/(2 eps)   (the osculating pair axis),
e in [0,1) the osculating eccentricity,   p = a(1-e),   Q = a(1+e),
J = |s|^2 - 2 kappa d + kappa d^2 / a          (the launch margin of note 87 / s1-escape).
```

The equations of motion (join **J-set**, `s1-tidal-force-and-potential-bounds-general` §1)
are `q'' = -kappa q/r^3 + T` and `Y'' + m_tot N/R^2 = U`, with the tidal force `T` and outer
remainder `U`.

## 2. The parent theorem

**Admitted outbound launch at time `t0`.** Fix `d > 0`, an interval `d <= a_lo < a_hi`, a
launch margin `j_l > 0`, an eccentricity floor `eta in (0,1)`, and `h_max > 0`. Suppose at
`t0`:

* **(A0)** `R(t0) = S`, `R'(t0) >= 0`, and the pair `(1,2)` is the nearest pair. Let `t1` be
  the first time `R` returns to `S`, or `t1 = infinity`; `R >= S` on `[t0, t1]`.
* **(A1)** `a(t0) in [a_lo + da, a_hi - da]`, `e(t0) <= 1 - eta`, `|h(t0)| <= h_max`
  (`h = Y x Y'`).
* **(A2)** `J(t0) >= j_l`.
* **(A3)** `S >= S_0 := max( S*, 4 a_hi, 2 a_hi + d, (4 C_L / j_l)^(2/3) )`, where `S*`,
  `C_L` are the constants of DR below.
* **(DR)** the one-excursion drift: there are `da, ds >= 0`, depending only on
  `(kappa, a_lo, a_hi, eta, h_max)` and **not** on the turn radius `B = max_t R`, with
  `|a(t) - a(t0)| <= da` and `| |s|(t) - |s|(t0) | <= ds` for every `t in [t0, t1]`.

**Conclusion.** For every `t in [t0, t1]`, writing `Loss = 2 s_max ds + kappa d^2 da / a_lo^2`
with `s_max = sqrt(kappa a_hi)`:

1. **(inner gap)** `r(t) >= p(t) >= d + (j_l - Loss)/(2 kappa) >= d + 3 j_l/(8 kappa) > d`.
2. **(far gaps)** `r13(t), r23(t) >= R - 2 a_hi >= d`.
3. **(nearest pair)** `r(t) <= R(t)/2`, so `(1,2)` stays the nearest pair.
4. **(element persistence)** `a(t) in [a_lo, a_hi]`, `e(t) <= 1 - eta/2`, `|h(t)| <= 2 h_max`.
5. **(re-entry, `t1 < infinity`)** `J(t1) >= j_l - Loss >= 3 j_l/4`; the re-entry state is
   admitted afresh by (A1)-(A3) with margin `>= j_l/2`. The excursion is a genuine returning
   leg.
6. **(final leg, `t1 = infinity`)** the bounds 1-4 hold for all `t >= t0` with strict positive
   clearance, given the tail agreement hypothesis **TAIL** (defined in §5); the excursion is a
   genuine final departure leg.

## 3. Proof of items 1-4

**Item 1 (inner gap).** By (A2) and DR, `J(t) >= J(t0) - Loss` (§4). By the corrected
identity (join **J-kepler**, `s1-far-gaps-and-pair-identity`):

```
J(t) = (kappa/a(t)) (p(t) - d) (Q(t) - d).
```

Since `d <= a_lo <= a(t)` and `0 <= e(t) < 1`, the factor `Q(t) - d = a(t)(1+e) - d >= a(t) - d >= 0`,
and `Q(t) <= 2 a(t)`. So `J(t) <= 2 kappa (p(t) - d)`, i.e.

```
p(t) - d >= J(t)/(2 kappa) >= (j_l - Loss)/(2 kappa).
```

With `S >= (4 C_L / j_l)^(2/3)` we have `Loss <= C_L S^{-3/2} <= j_l/4` (§4), so
`p(t) - d >= 3 j_l/(8 kappa) > 0`. Finally `r(t) >= p(t)` because the position lies on its
own osculating ellipse (join **J-kepler**). This is `s1-far-gaps-and-pair-identity`
(the `d <= a` branch) composed with `s1-escape`'s `margin_from_J`.

**Item 2 (far gaps).** `r(t) <= Q(t) < 2 a_hi` (join **J-kepler**). The Jacobi gaps are
`x3 - x1 = Y + l1 q` and `x3 - x2 = Y - l2 q` with `l1 + l2 = 1` (join **J-set**). By the
reverse triangle inequality (join **J-vec**, `s1-far-gaps-and-pair-identity` part (a)) each
gap is `>= R - c r >= R - r >= S - 2 a_hi >= d`, using (A3) and `R >= S`. This is part (a)
of `s1-far-gaps-and-pair-identity`.

**Item 3 (nearest pair).** By item 2 the other two gaps exceed `R - 2 a_hi`, and
`R >= S >= 4 a_hi = 2 r_max` with `r_max = 2 a_hi`. So `r(t) <= r_max <= R/2 <= r13, r23`.
This is the nearest-pair step of `s1-compact-launch-set-interval-validation` §3 step 1, in
its general-mass form.

**Item 4 (element persistence).** `a(t) in [a_lo, a_hi]` is DR together with (A1). The
eccentricity and angular-momentum persistence are the closure of
`r2-g1-drift-bootstrap-nohit` §5: the spin floor `|s(t)|^2 >= kappa d + 3 j_l/4 > 0` gives
`1 - e(t)^2 >= d/a(t) >= d/a_hi`, hence `e(t) <= 1 - eta/2`; and `| |h(t)| - |h(t0)| | <= K_h c3 S^{-3/2} <= h_max/2`.

## 4. The drift degradation and the constants

DR is the theorem `r2-g1-drift-bootstrap-nohit` (first-failure bootstrap, exponent `3/2`,
**uniform in `B`**) with its `int R^{-3} dt <= c3 S^{-3/2}` leg bound. Its constants are
`c3 = 18/sqrt(m_tot)`; the Beta-type integral inside it is the proven bound
`int_{x0}^1 x^{-5/2}(1-x)^{-1/2} dx <= 9 x0^{-3/2}` of `b4-s1-excursions-beta-bootstrap`
(no `sorry`); the tidal theorem is `s1-tidal-force-and-potential-bounds-general`, re-derived
with explicit constants in `b4-s1-excursions-tidal-source-audit`. The explicit loss is the
two-line sum of `s1-escape` §3:

```
Loss = 2 s_max ds + kappa d^2 da / a_lo^2,   s_max = sqrt(kappa a_hi),
```

and `r2-g1-drift-pointwise-from-integrals` §4 gives `Loss <= (320 s_max + 1) S^{-3/2}`, so
`C_L = 320 s_max + 1`. The program checks the algebra: `S >= (4 C_L/j_l)^{2/3}` (i.e.
`T = S^{3/2} >= 4 C_L/j_l`) gives `Loss <= j_l/4`, hence re-entry margin `3 j_l/4`.

The point of DR is that **no term depends on the apogee `B` or the trip index**: the radial
clock `dt/R^2 = dw/Lambda` (with `Lambda >= 1 - 26/S > 0`) bounds the time integral by the
total change of `w = v0 - R'`, so a high ellipse costs nothing extra. This is why the
one-excursion floor is uniform and the assembly needs no sum over trips.

## 5. Re-entry, the final leg, and TAIL

**Item 5 (re-entry).** At `t1` (finite), items 1-4 hold by continuity, and `J(t1) >= 3 j_l/4`.
So (A1)-(A3) hold at `t1` with the smaller margin `3 j_l/4 >= j_l/2`; the launch test passes.
The state is a fresh admitted launch. This is `s1-escape-and-return-endpoint-hypotheses` §3
(`s1_hands_over_margin`).

**Item 6 (final leg).** Take `t1 = infinity`. The proof of items 1-4 uses DR on `[t0, t1]`
and nothing about the endpoint, so it applies on every `[t0, t]`. For the inner gap to be
`> d` for all time one replaces the fixed `Loss` by the **tail integral**

```
TAIL:  Loss(t) = 2 s_max T_s(t) + kappa d^2 T_a(t) / a_lo^2,
       T_a(t) = int_t^infty |da/dt'| dt',  T_s(t) = int_t^infty |d|s|/dt'| dt',
```

both finite and `-> 0`. If `j_l > Loss(t0)` then `r(t) - d >= (j_l - Loss(t0))/(2 kappa) > 0`
for all `t >= t0`: a genuine final departure with positive clearance. TAIL is the S1
statement of the final-leg integrability; it is not proved here (it needs the escape speed
growth of P1). This is `s1-escape` §5, with the `J = 0` equality case excluded.

## 6. The grazing triage (complete)

The launch test (A2) is a strict inequality. Exactly one of the following holds:

| Verdict | Condition | Status |
| --- | --- | --- |
| **CLEAR** | `j_l > Loss(S)` | certified by items 1-5: every gap `>= d + positive` |
| **BAND (graze)** | `j_l <= Loss(S)` | the one-excursion method gives only `J(t1) >= j_l - Loss <= 0`; no strict floor |
| **NOT ADMITTED** | fails (A1) or (A2) | not a launch of this node |

The **BAND** is the open named `sorry` `grazing_launch_band_outside_the_spin_margin`
(`s1-compact-launch-set-interval-validation` §5). It is not a case to drop: the drift can
have either sign and a hit can follow a grazing launch (note 87, quoted, not re-read here).
It coincides with the next-order band of note 87, `|J0| <= C S^{-5/2}`, which
`s1-degenerate-torque-and-high-eccentricity` shows **no finite order of the same expansion
closes** (the undecided set is a band of width `O(S^{-(k+1)/2})` in `d`). Two ways out are
recorded there and in `s1-compact` §5: node M supplies a uniform launch margin `|s0|^2 - g0(d) >= m`
independent of `S` and `S` is chosen with `Loss(S) < m`; or the band is decided another way
(a hit certificate, or note 87's averaged sign in its window). Either is a statement about
the set of launches M produces, not about S1.

So the triage is complete: every admitted launch is either CLEAR (closed here) or in the
BAND (handed to M). Nothing in between.

## 7. The P2/P3 equality interface

S1 supplies only **strictly positive** clearance. The equality case is the limit periapse
`p -> d` on a final departure, i.e. `J_infty = 0` at the critical radial speed `v*` of
note 16. The program's `equality_case_has_no_strict_margin` records that `J = 0` gives a
zero gap, never a positive one, so no `j_l - Loss > 0` argument covers it. This case is
**node P**, not S1:

* **P2**: prove the radial speed equals the critical value of note 16 (a departure with speed
  tending to zero), or give another proof of departure. Narrow brackets do not prove
  equality (`p2-equality-is-stable-manifold`, `p2-no-algebraic-certificate`).
* **P3**: verify the floor on the whole tail including equality at the limiting periapse
  (`p3-limit-periapse-equality`).

S1 hands P the exact crossing state at which P2/P3 are to be checked; it does not decide
them.

## 8. S = S1 + S2 remains open

This leaf closes the **S1 side**: given a fresh admitted launch with margin `j_l`, the whole
excursion (or final leg) is safe, uniformly in the apogee. **It does not close S.** The node
`S` of [LEAF_B.md](../../../LEAF_B.md) is the conjunction `S1 and S2`, and S2 is supplied by
a different group:

* S2 must deliver **at every re-entry** (the exit from each close encounter, not only the
  first) an admitted launch state, i.e. a uniform margin `j_* > 0`, a uniform interval
  `[a_lo, a_hi]`, and `R = S >= S_0`, all with one `j_*`, `a_lo`, `a_hi` for all trips
  (`r2-g1-drift-uniform-S-star` §4, obligations (O1)-(O4)).
* The re-entry margin this leaf produces is at most `3 j_l/4`, **strictly below** `j_l`; the
  encounter must restore it. No summable shortcut exists (`m1o-no-summable-shortcut`), and
  note 108 §5 shows the total loss over unbounded returns diverges.

Until S2 supplies the uniform `j_*` at every launch, **`S = S1 + S2` is open**. Also DR itself
is conditional (on the tidal theorem and, for its Beta integral, on the discharged bound
above), so item 1 is `proved-conditional`. And the grazing band is open (§6). Under the
strict closure rule this node is **not closed**.

## 9. Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes S, S1, S2), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` §3 | **read** |
| `s1-far-gaps-and-pair-identity` | **read** (the `d <= a` correction; part (a)) |
| `s1-escape-and-return-endpoint-hypotheses` | **read** |
| `s1-spin-and-energy-drift-whole-excursion` | **read** |
| `s1-compact-launch-set-interval-validation` | **read** |
| `s1-tidal-force-and-potential-bounds-general` | **read** |
| `s1-degenerate-torque-and-high-eccentricity` | **read** |
| `r2-g1-drift-bootstrap-nohit`, `r2-g1-drift-uniform-S-star`, `r2-g1-drift-pointwise-from-integrals` | **read** |
| `b4-s1-excursions-beta-bootstrap`, `b4-s1-excursions-tidal-source-audit` | **read** |
| `m0-pair-floor-from-spin`, `CORE-c1-drift` | **read** |
| `notes/87`, `notes/89`, `notes/108`, `notes/41`, `notes/16`, `notes/103` | **not read here**; quoted through the leaves above. Nothing in this leaf rests on them except through a leaf that marks them read or a named `sorry`. |

No outside paper is used. Every load-bearing constant is either re-derived in a leaf marked
read or enters as the hypothesis DR/TAIL.

## 10. Joins no program checks

The program checks scalar (real-arithmetic) facts only. The following are hand joins:

0. **J-DR (2026-12-17).** c1's `dr_uniform_in_B` is the (DR) of §2: the same admitted launch
   (A0), (A1) and `S >= S*` of (A3); it gives `da = C_a S^-3 <= C_L S^-3/2` and
   `ds = C_s S^-3/2`, free of the turn radius `B`, the launch speed and the trip index. Its
   constants depend on the three masses, not on `kappa` alone; the masses are data of the orbit.
   It needs no NOHIT. Its own joins (vector and Kepler facts, the first-failure argument, and
   J-clock for the time integral of `R^-3`) are relied on. TAIL (§5) is not part of this input.
1. **J-set.** Newton in Jacobi variables and the Jacobi gap formulae `x3 - x1 = Y + l1 q`,
   `x3 - x2 = Y - l2 q` (`s1-tidal-force-and-potential-bounds-general` §1).
2. **J-kepler.** `r` lies on its osculating ellipse: `r >= p`, `r <= Q`, `|s|^2 = kappa a(1-e^2)`.
   Textbook; not looked up.
3. **J-vec.** `Y.q >= -R r`, hence `|Y + c q| >= R - c r` for `0 <= c < 1`
   (`s1-far-gaps-and-pair-identity` part (a); checked by components there).
4. **J-int.** The Beta-type integral `int_{x0}^1 x^{-5/2}(1-x)^{-1/2} dx <= 9 x0^{-3/2}`
   (`b4-s1-excursions-beta-bootstrap`).
5. **J-ode.** The first-failure (continuation) argument of `r2-g1-drift-bootstrap-nohit` §5.
6. **Instantiation.** totum does not link the unknowns of different theorems; the assembly
   calls each part with the physical quantities (`s = |s|(t)`, `a = a(t)`, etc.), by reading.

## 11. Program and exact results

`three_bodies/leaves/b4-s1-excursions-parent-assembly.totum.py`:

* `uv run totum ...`: **`ok (19 theorems; resting 19 on assumptions)`**.
* `uv run totum --sorries ...`: **`ok (19 theorems; resting 19 on assumptions)`** — **no
  `sorry`**.
* 2026-12-17, totum 0.6.0, with the two inputs named: `not finished (21 theorems; resting 2 on
  sorry, 20 on assumptions)`, about 17 s with c1 loaded. `--sorries` lists c1's
  `calculus_segment_bounds` (waiting for `the_drift_input_DR`) and `the_grazing_band_input`.
  Since c1's merge (later on 2026-12-17) it lists the two sorries of
  `s1-tidal-force-and-potential-bounds-general` in place of c1's; about 30 s.
  `admitted_launch_assembly` still rests on no `sorry`.
* `uv run ruff check` and `ruff format --check`: clean.

The 19 theorems are the scalar content: the `J` factorisation, the `d <= a` pericentre floor
and margin, the spin floor and eccentricity cap, the drift degradation and its loss bound,
the re-entry margin, the inner-gap floor, the reverse-triangle/far-gap/nearest-pair bounds,
the grazing trichotomy (CLEAR / BAND), the final-leg positive clearance, the P2/P3 equality
case, and the `admitted_launch_assembly` that joins them. No float is used; every example is
an exact rational.

## 12. What is shown and what is left

**Shown.** The S1 parent theorem §2 for every admitted launch, conditional on DR and TAIL:
items 1-6, the complete grazing triage (§6), and the P2/P3 interface (§7). No `sorry` in the
program.

**Left, as strictly smaller statements.**

1. **Grazing band** (§6): `grazing_launch_band_outside_the_spin_margin`. Open; handed to M.
2. **TAIL** (§5): final-leg integrability from the escape speed of P1. Open.
3. **DR** (§4): proved in `r2-g1-drift-bootstrap-nohit`, itself conditional on the tidal
   theorem and (now discharged) the Beta integral. In the tree since 2026-12-17: c1's
   `dr_uniform_in_B` (J-DR), open only through its `calculus_segment_bounds`, now the two
   sorries of `s1-tidal-force-and-potential-bounds-general` (c1's J-tide).
4. **P2/P3** (§7): the `J_infty = 0` equality. Open; node P.
5. **S2's uniform `j_*` at every launch** (§8). Open; node S2/M1.

None of these is closed here. Under the strict rule (no `sorry`, no read-only join, no open
reduction, every leaf second-checked) this node remains **not closed**; the assembly is
`proved-conditional`.
