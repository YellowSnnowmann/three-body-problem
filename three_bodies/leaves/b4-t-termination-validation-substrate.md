# b4-t-termination-validation-substrate: the validated-enclosure substrate

Node T of [LEAF_B.md](../../LEAF_B.md) (`T1` soundness, `T2` finite checking, `T3` coverage).
Group `t-termination`. Inventory residuals **r57** (the P1 certified prefix) and **r62** (the
T2 / S2 validated step). Program:
[b4-t-termination-validation-substrate.totum.py](b4-t-termination-validation-substrate.totum.py).

It supplies once, for the leaves below, the three things they each leave open:

* **A. a uniform lower bound on `|D'|` at an exit, for a family of launches** — the D2 / D3 gap of
  `s2-transversal-exit-section`;
* **B. exact propagation from the rational start to the section, boundary starts included** — the
  boundary gap of `a7-section-propagation` and the review fixes of `p1-certified-prefix`;
* **C. the P1 certified prefix `CERT`** (`p1-certified-prefix`): a certified floor `> d`, a counted
  number of passes, soundness, and the completeness route.

## Status

**proved-conditional. `strict_closed = false`.** Every step that is exact rational arithmetic, a
polynomial identity, a Lipschitz bookkeeping, or a `repeats` / `for_each_n` induction is
machine-checked (30 theorems; 7 rest on `sorry`, 21 on `given`-assumptions; `--sorries` lists
9 steps: the 6 named textbook steps below, and J2, J4 and J5 of `b4-f-foundations-validated-tracking`,
on which the interval-Newton step rests since 2026-12-17, J-IN). This leaf closes no node, decides
no rational start, and
does not move `T3`. The remaining steps are textbook analysis, each named as a `sorry` with its hand
proof or textbook name here and in the program.

This pass is an **audit** of the previous pass on the same two files. It corrects four defects and
does not repeat the previous assembly. It also states, as a **precise obstruction**, why part A
cannot be closed unconditionally here (§3): the uniform family bound is a coverage statement of the
same shape as `T3`.

## What this pass changed (the audit)

1. **The width story was inconsistent and on a refuted route.** The previous pass machine-checked
   `w' = A w + b` with `A > 1` and the growth closed form `w_k <= w_0 A^k + b (A^k - 1)/(A - 1)`
   (its `C3`), then read `A >= 2` as "the width halves each step" (its `C4`). These contradict: an
   `A > 1` *grows* the width. *Fix.* The growth direction is stated exactly
   (`a_growing_recursion_does_not_shrink_the_width`) and the "halving" remark is retracted. The
   width section is replaced by the corrected **guarded** recursion (see 2).
2. **The `exp(L T)` width bound is refuted; it was cited as if proved.** The previous markdown
   attributed `w_N <= exp(L T)(eps_0 + C h^p T)` to "a hand proof in `p1`". The literal form is
   **refuted** (`r2-g10-textbook-validated-enclosure-width`, read), and `p1`'s own §4.5 says the
   enclosure-width step is a **gap**, not a hand proof. *Fix.* The width route is the corrected
   guarded recursion: one step is `w' = G w + b - sl` with `G = A + kap w` (the interval-width
   coefficient `kap` times the box radius), `A = exp(hL)(1 + D h^(p+1))`, `b = eps + C h^(p+1)`;
   with the guard `w <= rho`, `G <= E = A + kap rho`, and `w_k <= E^k (w0 + k b)`. The decay to zero
   comes from `b -> 0` at a bounded guard, **not** from a constant factor. The discrete core is
   machine-checked in the `C4` group; the fact that the *computed* enclosure has this guarded order
   is the one named `sorry` `the_validated_step_width_has_the_guarded_order`.
3. **The section identity was written wrong.** The previous hand join wrote "`D = r_k = |x_k - c_ij|`",
   conflating the largest **pairwise** gap `D = max(r_12, r_13, r_23)` with the **Jacobi** radius
   `Phi_k = |x_k - c_ij|`. These are different functions. *Fix.* With `{i,j,k} = {1,2,3}`,
   `c_ij = (m_i x_i + m_j x_j)/(m_i + m_j)`, and `kappa = m_i + m_j`, one has the exact relation
   `Phi_k = (m_i/kappa)(x_k - x_i) + (m_j/kappa)(x_k - x_j)`, hence `Phi_k <= max(r_ik, r_jk) <= D`,
   and (with `r_ik <= (m_j/kappa) r_ij + Phi_k` and its mirror) `D <= Phi_k + r_ij` (all in
   `b4-m2-transfers-a9-exit-section`, read). In the strict far chamber `r_ij < S < D` the two
   sections `{D = S}` and `{Phi_k = S}` detect the same launch **up to the inner gap `r_ij`**; they
   are not the same function, and `D` is the one of the two far gaps that is larger there (its
   kink where `r_ik = r_jk` is the only loss of smoothness).
4. **The certificate "Proposition A'" was vacuous, and it hid an obstruction.** The previous
   "Proposition A'" ("a certificate lying in `(-inf, -v0] union [v0, inf)` IS such a floor") is a
   restatement of the floor it certifies. The real content is whether a floor exists **uniformly over
   a family**, and that is not shown. *Fix.* Only the *checkable* half is kept (a finite cover of
   certified boxes carries one uniform floor, `A5`); the existence half is stated as the obstruction
   of §3, and no unconditional bound is claimed.

## Sources and read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (T, T1-T3 rows), `CONTINUE.md`, `CORE-c4-t3.md`, `three_bodies/leaves/README.md` (T rows), `three_bodies/leaves/ROUND2.md` (T nodes) | **read** in the T-relevant sections |
| `s2-transversal-exit-section.md` | **read in full** (Claim A false under label jumps; (H-jump); the Part B trichotomy; D1/D2/D3) |
| `a7-section-propagation.md` | **read in full** (reading (a) false as posed; Theorem 1 saturation; (H); H-bd open) |
| `p1-certified-prefix.md` | **read in full** (the corrected statement; §4.4 step count; §4.5 the width gap; §5 what it gives P2/P3) |
| `b4-m2-transfers-a9-exit-section.md` | **read in full** (the label-free `D` vs Jacobi radius `Phi_k`; the convex-combination and `D <= Phi_k + r_ij` relations; (H-jump) discharged) |
| `s2-validated-segment-floor.md` | **read** in the header/joins (the planar Levi-Civita algebra is checked there, not here) |
| `r2-g10-textbook-validated-enclosure-width.md` | **read in full** (the literal `exp(L T)` bound refuted in the plane; the corrected `exp(T(L + D h^p + K rho))` form) |
| `b4-t-termination-b4-exact-validation-substrate.md` + `.totum.py` | **read** (the guarded recursion `invariant_stays_in_the_guard`, `the_guard_gives_the_growth_factor`, `guarded_width_recursion_up_to_n`, `rounding_alone_forces_n_eps`; reused in the `C4` group) |
| `t2-dovetail-semidecision.md`, `t2-finite-checkability-of-witnesses.md` | **read in part** (the interfaces r11, r57, r62) |
| totum `docs/specs/language.md`, `each-n.md`, `every-case.md`, `orbits.md` | **read** (each-n.md and orbits.md in full; language.md and every-case.md in the relevant sections) |
| Moore, *Interval Analysis*; Lohner 1987; Tucker 2011; Neumaier 1990; Hartman; Coddington-Levinson; Levi-Civita; Kustaanheimo-Stiefel | **named, not read.** Nothing rests on their wording; the facts used are the named `sorry`s |

No float run is used; no value here is a float guess. Nothing rests on a source only quoted.

## Joins made by reading (no program checks them)

* **J1 (correction of the previous join).** The section may be taken label-free as the largest
  pairwise gap `D = max(r_12, r_13, r_23)`, continuous and unchanged by a hysteresis relabelling, so
  the jump intervals of `s2-transversal-exit-section` are **empty** and its hypothesis `(H-jump)` is
  not needed (a9, read). For the exit *derivative* and interval Newton one uses the fixed-binary
  Jacobi radius `Phi_k = |x_k - c_ij|`, which is smooth and equals `D` up to the inner gap `r_ij`
  (defect 3 above). These are two functions for two jobs, not one function.
* **J2.** The three-body field is real analytic off collisions, so `Phi(t,y)` and the exit
  time/state are analytic at a transversal exit, with `dtau.v = -(grad D . DPhi . v)/D'` (analytic
  implicit function theorem). Textbook. Named `sorry`.
* **J3.** On a compact collision-free tube the flow is Lipschitz with a finite `G` and speeds are
  bounded by `V`. Textbook (mean value / Gronwall). Named `sorry`.
* **J4.** A continuous positive function on a compact set has a positive minimum (extreme value
  theorem), and transversality is open. Used in Proposition A. Textbook.
* **J5.** Each gap `r_ij` is `1`-Lipschitz in the state, so `D = max` of the three gaps is
  `1`-Lipschitz in the state; where `D` is smooth, `|grad D| <= 1`. (The max-in-gaps Lipschitz is
  checked in a9; the gap-in-state step is elementary.)
* **J6.** Picard-Lindelof box existence, interval-extension soundness, the corrected guarded width
  recursion, and KS regularisation: textbook, named `sorry`s below.
* **J-IN (2026-12-17).** `interval_newton_isolates_the_crossing_time` calls the theorem of the same
  name and claim in `p1-certified-prefix-crossing-time`, which calls section 3 of
  `b4-f-foundations-validated-tracking` (checked) and its J2, J4, J5 (named `sorry`s there). Read:
  the crossing function is `g = rho - S0^2` with `rho = R^2`, so `g' = rho'` (one function, two
  names in the docstring); the certified positive sign of `g'` is the bound `lo > 0` of its
  enclosure on the step; the crossing step is the one where the enclosure of `g` changes sign (B,
  "exact propagation, assembled").

## A. The uniform transversality bound on the exit of a family

Setting. A launch `y` has an outward crossing of `D = S0` at time `T_out(y)`, transversal:
`D'(T_out(y)) > 0`. (Inward crossings are the same with `D' < 0`; the interval test certifies either
sign, so write `|D'| >= v0`.)

**Proposition A (uniform bound, conditional).** Let `K` be a compact convex set of launches (a box)
and `T` a finite horizon such that for every `y` in `K`: the first `S0`-crossing of `y` lies in
`[0, T]`; the crossing depends continuously on `y` (J2); and no `y` in `K` grazes
(`D'(T_out(y)) != 0`, J2). Then `v0 := min_{y in K} |D'(T_out(y))| > 0` (J4), and the exit-time and
exit-state maps are Lipschitz on `K`:

    |tau(y1) - tau(y2)| <= (G / v0) |y1 - y2|,
    |P(y1)   - P(y2)|   <= (G + V G / v0) |y1 - y2|,

with `G` the flow's Lipschitz constant and `V` the speed bound (J3).

*Proof of the constants.* `dtau.v = -(grad D . DPhi . v) / D'` (J2). `|grad D| <= 1` (J5),
`|DPhi . v| <= G |v|` (J3), `|D'| >= v0`, so `|dtau.v| <= (G / v0) |v|`. The exit state is
`P = Phi(tau(y), y)`, so `dP.v = DPhi.v + (d/dt Phi)(dtau.v)`, and `|d/dt Phi| <= V` gives
`|dP.v| <= G |v| + V (G / v0) |v|`. The machine-checked cores are `A1` (the derivative floor), `A2`
(the time response `|dD| / D' <= G / v0`) and `A3` (the state response `|dP| <= G + V T` from
`dP = dPhi + dY dtau`). QED.

**A4 (why a uniform floor is a real hypothesis).** A model family with exit derivative `1/k`
(`k = 1, 2, ...`) has `D' = 1/k > 0` at every member, but no `v0 > 0` lies below every `1/k`:
`v0 k <= 1` all `k` would need `k <= 1 / v0` for every whole number `k` (machine-checked). This is
the correct reading of the D2 gap: positivity at each member of a family whose grazing points
accumulate is not a uniform floor. Positivity alone gives nothing uniform.

**A5 (the checkable half).** If a family is covered by finitely many boxes and box `k` is certified
with a floor `>= v0 > 0`, the running minimum of the floors is `>= v0` (`repeats`, machine-checked):
a finite cover carries one uniform rational floor, checked in finitely many exact operations.

## 3. The obstruction: the uniform family bound is a coverage statement

Proposition A is **conditional on its hypotheses**, and the hypothesis that does the work is "no `y`
in `K` grazes". For a box `K` this is *not* automatic: the grazing launches are the zeros of the
continuous function `y -> D'(T_out(y))`, typically a codimension-one set, and a box that meets it has
`v0 = 0` (A4 illustrates exactly this). So a uniform floor over `K` is equivalent to `K` avoiding the
grazing set, and to check that over a **continuum** `K` one must decide a continuum of positivity
tests. That is the same shape as `T3` itself (`LEAF_B.md` T3 row: an ineffective threshold needs a
separate effective way to recognise a certificate). Therefore:

* the family bound **cannot be closed unconditionally** by an argument of this kind; A4 is a
  counterexample to the general principle, not only to one route;
* what *can* be closed, and is (`A5`), is the finite-cover arithmetic once per-box floors are in
  hand;
* the residual r62 family obligation is thereby **reduced to a coverage question**, not settled. It
  is not claimed here, and it is not the same obligation as deciding a single rational start.

This is the honest replacement for the previous "D3 effectivity gap resolved by A'": A' was a
restatement, and the effectivity gap is the coverage question above.

## B. Exact propagation from the rational start to the section

**B1 / B2 (the corrected gap loss).** With state box component radius `delta`, one coordinate of a
relative position changes by at most `2 delta` (B1). The relative displacement `w` therefore has
`|w|^2 <= 3 (2 delta)^2 = 12 delta^2 = (2 sqrt(3) delta)^2` (B2), so every gap `r_ij` moves by at most
`2 sqrt(3) delta`. This is the review fix of `p1-certified-prefix`; the earlier `delta^{3/2}` claim
stays withdrawn there and is not used.

**B3 (the Picard inclusion).** `X_n` has component radius `eps` and contains the true state; `|f|`
is at most `F` on the box `B` of radius `rho`; `B` is invariant when `eps + h F <= rho`. With
`h F <= rho` alone it can fail, because the start box already spends `eps` (machine-checked).

**B4 / B5 / B6 (floor, radial rates, the pass count).** A gap the enclosure leaves above `d` is a
true gap above `d` (B4). `rho = |q|^2` has `rho' = 2 q.v` and `rho'' = 2(|v|^2 + q.a)`
(machine-checked by `change`), so a periapse is a zero of `rho'` with `rho'' > 0`, an exact
polynomial condition. If `rho'' >= c > 0` on a step then `rho'` is strictly increasing there and has
at most one zero (B6): the pass count counts **radial periods** (minima of `r`), not angular
revolutions. This is the second review fix of `p1-certified-prefix`.

**B7 (boundary starts are exact on the radial section).** A boundary start has `R(0)^2 = S0^2`, so
`R(0) = S0 > 0` (a squared section keeps the root out). Since `R' R = Y.V`, the direction is
`sign R'(0) = sign(Y.V)`, and `Y.V` is rational because the start is. So the boundary start is
**decided by exact rational arithmetic**: outward (`Y.V > 0`), inward (`Y.V < 0`), or grazing
(`Y.V = 0`), all three machine-checked. The grazing case is **decided but not resolved** here: no
transversal crossing exists at it, and the branch that handles it (S2 / M0) is not built in this
leaf. This closes the "boundary starts are undecided" reading of the a7 gap for the radial section;
it does **not** touch a7's `Omega`-boundary `H-bd` (the image `Phi(x0)` on a boundary of `Omega` not
given by integrals), which remains open there.

**Exact propagation, assembled.** For a rational start compute `R_k(0)^2 - S0^2` in exact rationals.
If negative, the start is inside the section; the validated chain of C advances the enclosure with
the floor B4, the crossing is isolated by interval-Newton (J-IN), and B7 handles the case
`R_k(0)^2 = S0^2` exactly. So the finite prefix from the rational start to the section is total **for
the covered kind** and checked in finitely many operations; whether the first crossing exists at all
for a given start remains `P` / `S2`, not claimed here.

## C. The P1 certified prefix `CERT`

`CERT(T, B_0..B_N, J_1..J_K, n_ij)` asserts a floor `r_ij > d` on `[0, T]`, the transversal crossing
intervals with `R_k' > 0`, and the per-pair periapse counts; it asserts nothing past `T`.

**C1 (floor soundness over the prefix).** The running minimum of the certified step floors stays
above `d` (`repeats`; machine-checked). With B4 on each step, the true floor holds on the whole
prefix.

**C2 (the count is exact).** The pass counter advances by exactly one per certified periapse
(`repeats`, machine-checked), and each step carries at most one periapse by B6. So `n_ij` is a finite
integer, exactly counted, with no assumption beyond the run completing.

**C3 (retraction).** The bare recursion `w' = A w` with `A >= 2` keeps `w >= w_0`
(machine-checked): an `A > 1` *grows* the width. The previous pass's "with `A >= 2` the width halves"
is withdrawn.

**C4 (the corrected guarded width recursion).** The one-step width map is `w' = G w + b - sl` with
`G = A + kap w` (the interval-width coefficient `kap` times the box radius `w`), not a constant `A`.
The machine-checked core: `invariant_stays_in_the_guard` (the invariant `w <= Q (w0 + n b)`, with
`QN (w0 + N b) <= rho`, gives `w <= rho`); `the_guard_gives_the_growth_factor` (`w <= rho` gives
`A + kap w <= A + kap rho = E`); `guarded_width_recursion_up_to_n` (`w_k <= E^k (w0 + k b)` over all
`N` steps, `repeats`); and `rounding_alone_forces_n_eps` (a fixed per-step widening `e >= 0` gives
`w_n >= w0 + n e`, so any fixed `n eps` cannot be tolerated — the reason the prefix runs in exact
rationals, `eps = 0`). The decay to zero is `b = eps + C h^(p+1) -> 0` at a bounded guard `E`, i.e.
`w_N <= exp(T (L + D h^p + K rho))(delta + N eps + C h^p T)` with `N eps -> 0`.

**C5 (finiteness).** A step floor `h > 0` covers `[0, T]` in at most `T / h + 1` steps
(machine-checked): every accepted chain is a finite object, so `CERT` is finitely checkable (T2).

**What `CERT` does not give.** It gives only brackets for the exit state; it cannot by itself prove
equality at the critical speed (node P2), and it says nothing about `t > T`. Both are inherited from
`p1` and stated so no reader mistakes a prefix for a decision. Completeness of the `HIT` search is
**not** claimed.

## Named `sorry`s and hand joins

Named `sorry`s (all textbook; unshown here; `--sorries` lists these 6, and J2, J4, J5 of
validated-tracking through J-IN):
`validated_step_existence_and_inclusion` (Picard-Lindelof on a box);
`the_interval_extension_encloses_the_range` (interval analysis);
`the_validated_step_width_has_the_guarded_order` (the corrected guarded Gronwall / Taylor-model
form of C4, **not** the refuted literal `exp(L T)` form);
`the_flow_is_lipschitz_on_a_compact_collision_free_tube`;
`the_analytic_implicit_function_theorem_gives_the_exit_map`;
`spatial_kustaanheimo_stiefel_regularisation` (KS, spatial; the planar Levi-Civita algebra is checked
in `s2-validated-segment-floor`). None is a research problem; each is a fact of analysis.

Hand joins (no program checks them): J1 (label-free `D` for the section; Jacobi radius `Phi_k` for
the derivative), J2 (analytic IFT and the exit-map derivative), J3 (flow Lipschitz and speed bound),
J4 (EVT and openness of transversality), J5 (`D` is `1`-Lipschitz), J6 (the textbook facts held as
`sorry`s), J-IN (the interval-Newton step is the claim of `p1-certified-prefix-crossing-time`).

## What this closes, and the parent interfaces

* **r57 (P1 certified prefix).** C1 to C5 give the floor, the exact count, the finite certificate,
  and the corrected completeness route; the six textbook steps and J-IN are named. Completeness of the
  `HIT` search is **not** claimed (as in `p1`).
* **r62 (T2 / S2 validated step).** B1 to B4 and C1 to C5 give the validated-step arithmetic and the
  finitely checkable certificate; the family part is **reduced to a coverage question** (§3), not
  closed.
* **s2-transversal-exit-section.** The `(H-jump)` gap is discharged by J1 (label-free `D`, read from
  a9); the D2 gap is stated as the obstruction of §3 (no unconditional family bound; A4); the D3
  effectivity gap is the coverage question, with only the finite-cover half (A5) closed.
* **a7-section-propagation.** The boundary gap for the section crossing is closed by B7 for the
  radial section; a7's non-integral boundary `H-bd` and the grazing resolution stay open.
* **p1-certified-prefix.** The review fixes (B3, B1/B2, B5/B6) are the corrected statements; the
  width gap is the one named `sorry` `the_validated_step_width_has_the_guarded_order`.
* **H interface.** Nothing here depends on subtree H. If an H barrier (an invariant circle giving a
  diameter bound) is joined, it would supply a uniform positive margin on all turns; this leaf then
  supplies the finite certificate once the orbit exists. That dependency belongs to the H fleet and
  is not used here.

## Checks run

```
uv run totum <program>
  -> b4-t-termination-validation-substrate: mechanical substrate checked
     not finished (30 theorems; resting 7 on sorry, 21 on assumptions)   [exit 0]
uv run totum --sorries <program>     (totum 0.6.0, 2026-12-17)
  -> lists 9 steps: J2, J4, J5 of b4-f-foundations-validated-tracking (waiting for
     interval_newton_isolates_the_crossing_time, J-IN), and
     validated_step_existence_and_inclusion (Picard-Lindelof),
     the_interval_extension_encloses_the_range,
     the_validated_step_width_has_the_guarded_order (guarded Gronwall form),
     the_flow_is_lipschitz_on_a_compact_collision_free_tube,
     the_analytic_implicit_function_theorem_gives_the_exit_map,
     spatial_kustaanheimo_stiefel_regularisation   [exit 0]
uv run ruff check <program>          -> All checks passed!
uv run ruff format --check <program> -> 1 file already formatted
```

Full checks (ruff on the whole tree, pytest, `--sorries` on `general_theorem.totum.py`) belong to the
final judge and were not run here. Markdown is under 500 lines. No file outside this leaf was
edited; no commit was made.
