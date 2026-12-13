# b4-s1-excursions-b4-cert-s1-assembly: node S1 assembled, the floor proved up to one hand input

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md) (group `s1-excursions`, residual
**s1-excursions-r1**: "parent S1 has no single proof"). Strategy **C** (finite-order
certificates and the excursion boundary handoff), tractability 2/5.

Program: [`b4-s1-excursions-b4-cert-s1-assembly.chem.py`](b4-s1-excursions-b4-cert-s1-assembly.chem.py).

**Status: proved-conditional, for a sharpened statement.** The assembly is a proven implication. It
separates the two things S1 is made of, which the earlier assembly ran together:

* **S1-floor** (the LEAF_B conclusion): an admitted launch keeps every gap `>= d` up to re-entry,
  or for the whole final leg. This is proved, with one named input, and that input is a **hand
  proof that already exists** (`s1-tidal-force-and-potential-bounds-general.md` sections 2 to 6,
  read). It is a `sorry` in the program only because chemlean cannot check vector analysis. So the
  floor's residual is one hand-proved input, not eight open ones.
* **S1-admission** (which launches are admitted): the finite-order certificate. This is **node A's**
  obligation, not the floor's. Its inputs are the regress/r12, the tangency decision/r14 (with
  J-conv), and the node-M margin. The floor does not consume them.

`strict_closed = false`: the floor's hand proof rests on the read joins J1-J6 (vector calculus, the
mean value theorem, and the reading joins), no second agent has run the sound check, and the parent
S still needs S2. But the load-bearing conditionality is now one hand-proved input plus the
admission interface, not eight open problems.

This leaf **supersedes** both the earlier version of this same file (which named eight open inputs,
several of them misclassified) and the assembly of
[`b4-s1-excursions-parent-assembly.md`](b4-s1-excursions-parent-assembly.md). Neither old text is
edited elsewhere.

## 0. What is new here, in one list

1. **The floor is proved.** `s1-compact-launch-set-interval-validation.md` sections 2 and 3 contain
   a complete hand proof (Steps 1 to 7) that an **admitted** launch keeps every gap `> d` on its
   whole excursion or final leg. Its only named `sorry` is the **grazing band**, which is the
   *completeness* of the launch test (which launches pass), i.e. **node A**, not the floor. The
   earlier assembly charged the band, the regress and the tangency decision to S1's conditionality;
   they are node A's, not the floor's.
2. **The tidal input r8 is hand-proved, and is not an open problem.** The earlier assembly named it
   as an open `sorry` and said its analytic half was "not read". That analytic half is the complete
   hand proof in `s1-tidal-force-and-potential-bounds-general.md` sections 2 to 6, which the DR leaf
   — the earlier assembly's own cited source — read in full. (The earlier remark that "no such `.md`
   exists" was about `b4-drift-taylor-remainder`, a different file.) r8 stays a `sorry` only because
   chemlean cannot check the vector analysis.
3. **A missing link is now closed.** The floor is quantified over **admitted** launches, and the DR
   route needs `J(t0) >= j_* > 0` at the launch. The earlier assembly *assumed* `J(t0) >= j_*`. The
   program now proves the bridge: rows T2 and T3 of the launch test force `J(t0) > Delta_s^2 > 0`
   (`the_launch_margin_from_admission`). Admission produces a margin; it is not a free input.
4. **The trichotomy is now general.** The earlier program checked the trichotomy on seven rationals.
   The program now states it for every real `x` (`the_grazing_trichotomy`,
   `the_trichotomy_branches_are_pairwise_disjoint`), as `b4-s1-excursions-grazing-complete-triage`
   does.
5. **The band-to-tangency map needs J-conv.** The triage is explicit that the undecided band equals
   the tangent set only if the order expansion **converges** (`grazing-complete-triage` section 6).
   The earlier assembly did not list that input. It is restored in `b4_cert_tangency_decision`.
6. **The isosceles margin is vacuous.** The scalar margin `J >= (kappa/a_hi)(varpi2 - d)^2` is
   checked here, but its instance is empty: `isosceles-exact-margin` reports that for `E < E*(L)`
   the class contains **no launch**. The program now states the vacuity in the theorem docstring, so
   it is visible in the program and not only the `.md`.

## 1. What S1 is, and what it needs

`LEAF_B.md` line 107: *S1 — an admitted exterior launch keeps all gaps `>= d` up to re-entry, or for
the entire final leg; a spin value at one endpoint does not suffice.* An **admitted** launch is one
that passes the compact launch test of `s1-compact-launch-set-interval-validation.md` section 2:

* **T1 (local).** `E < 0`, every gap `>= d`, `r12 <= 2 rho0`, `R = S >= S1`, `R' >= 0`.
* **T2 (bound).** `eps_bar < 0` and `2 |eps_bar| d <= kappa`.
* **T3 (spin).** `|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`.

So **S1 = soundness of the test**: admitted `=>` floor. The failed test set (T2 or T3 fails) is the
**grazing band** `G`; deciding `G` is **completeness**, which is node A. The floor for admitted
launches needs neither.

> **S1-floor.** Fix the data (masses, `G`, `d > 0`), the section `S >= S1`, and the admitted range
> `d <= a_lo <= a <= a_hi`. Let the launch be admitted. Then over the whole excursion, or the whole
> final leg: every gap `>= d`; the pair `{1,2}` stays nearest; and at re-entry the state is admitted
> afresh with margin `>= 3 j_*/4`.

## 2. Sources, with read status

| Source | Read? | Gives |
| --- | --- | --- |
| `LEAF_B.md` (nodes S, S1, S2), `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read | the node, the status words, the tree |
| `B-NONH-AUDIT.md` section 3 (34 residuals, r1..r34) | read | residual ids r1, r8, r9, r10, r11, r12, r13, r14, r23, r25, r27, r29, r30, r31, r32, r34 |
| `s1-compact-launch-set-interval-validation.md` | **read in full** | the launch test T1-T3 and the complete floor proof (Steps 1 to 7) |
| `s1-tidal-force-and-potential-bounds-general.md` | **read in full** | the hand proof of the tidal bounds (items 1 to 6), constants `C1 = 2 m3/s^3`, `C4 = m3/s^3`, `C5 = 3 m3/s^4` |
| `b4-s1-excursions-dr-uniform.md` | read in full | DR pointwise, `Loss <= C_L S^-3/2`, the re-entry margin `3 j_*/4`, one `sorry` (sharpness only) |
| `b4-s1-excursions-b4-drift-h3-one-excursion.md`, `b4-drift-taylor-remainder.chem.py` | read | H3 (one-excursion averaging remainder); the scalar half of r8 (no `sorry`) |
| `b4-s1-excursions-grazing-complete-triage.md` | read in full | the exhaustive trichotomy, the strict-branch certificates, the regress, and the J-conv caveat (r11) |
| `b4-s1-excursions-b4-cert-finite-order-regress.md` | read in full | r13 proved; r12 reduced (the next-order uniform remainder) |
| `b4-s1-excursions-rational-tangency-decision.md` | read in full | the exact tangency decision; strata proved (r14) |
| `b4-s1-excursions-b4-compact-tangency-no-open-test.md` | read in full | `int T_d = empty`; the flow scaling law (r27) |
| `b4-s1-excursions-isosceles-exact-margin.md` | read in full | the exact J margin AND the reported vacuity (r29) |
| `b4-s1-excursions-b4-compact-isosceles-gap-floor.md`, `-invariance.md` | read | the isosceles gap floor (r29, proved) and the invariant subspace (r30) |
| `b4-s1-excursions-b4-compact-launch-j-from-floor.md` | read in full | the one-period launch J from a floor, both corrections (r25) |
| `b4-s1-excursions-b4-compact-margin-iff-diameter.md` | read in full | the margin/diameter equivalence; H is direction A (r34) |
| `b4-s1-excursions-b4-cert-launch-reentry-map-ck.md` | read | the C^k launch-to-re-entry map (r23) |
| `b4-s1-excursions-b4-cert-pair-identity-l4.md`, `-admission-history-quantity.md` | read in full | the S2 conclusion (r32) and Theorem F (r31) |
| `b4-s1-excursions-final-tail-p-interface.md` | read in full | the final-leg TAIL and the P2/P3 interface (r9, r10) |
| `CORE-c1-drift.md`, `CORE-c5-s2tail.md` (judges) | read | the c1 margin problem and the S2 obligation |

Outside papers: **none used.** No web search. No float run anywhere; every example in the program
is an exact rational. Nothing rests on a source that was only quoted.

## 3. The floor, Route A: the launch test is sound (hand proof, cited)

`s1-compact-launch-set-interval-validation.md` section 3 proves, from T1, T2, T3 alone:

* **Step 1.** The pair `{1,2}` stays nearest, and the far gaps clear `d` (using `d <= rho0`).
* **Step 2.** The radial speeds: with a turn `W = v0 + |R'(t)| <= 2 v*`; with no turn `W <= v*`, for
  every launch speed.
* **Step 3.** The outer integral `int_0^t dt/R^3 <= 4 v*/(K S)` for every `t` of the excursion. No
  apogee, no duration.
* **Step 4.** The tidal pull `|T| <= 3 G m3 r/R^3` (J2, from the tidal leaf).
* **Step 5.** The drifts `|s(t) - s0| <= Delta_s` and `|eps(t) - eps0| <= Delta_eps`.
* **Step 6.** `|s(t)|^2 >= (|s0| - Delta_s)^2 > g(d)` and `|s|^2 <= g(r)`, with `g` rising at `d` by
  T2, so `r > d`. This is the floor.
* **Step 7.** Continuity closes: `t_f` is the end of the excursion, or infinity.

So S1-floor holds for every admitted launch, on the hand joins J1-J6 (the inner-pair equations, the
tidal mean-value bound, and the vector-to-scalar steps). The only named `sorry` in that leaf is the
**grazing band** (the failed-test set), which is completeness. **This is the shortest route to
S1-floor, and it does not use H3, DR, the regress, the tangency decision, S2, or H.**

## 4. The floor, Route B: the DR chain, and the re-entry margin

Route A gives the floor but not the quantitative re-entry margin. The DR chain gives both, and it is
what the S1 → S2 handoff consumes.

```
tidal source (s1-tidal, hand)              r8
   -> H3  (b4-drift-h3-one-excursion)      r3
   -> DR  (b4-s1-excursions-dr-uniform)    r2
   -> loss + threshold + re-entry margin
```

Per-link status, checked against each file (not its header):

* **s1-tidal / `s1-tidal-force-and-potential-bounds-general.md`** (r8). **proved by hand, read.** The
  whole theorem (items 1 to 6) is proved in sections 2 to 6: the operator norms `||DF|| = 2/rho^3`,
  `|D^2F[h,h]| <= 6 |h|^2/rho^4`, `|D^3F| <= 24 |h|^3/rho^5`, the segment cone, and the five bounds
  with explicit constants. The scalar half is `b4-drift-taylor-remainder.chem.py` (no `sorry`). The
  earlier assembly named r8 as an open `sorry` and left this hand proof uncited; it is complete, and
  the DR leaf (its own source) read it in full.
* **H3 / `b4-drift-h3-one-excursion`** (r3). proved-conditional, no `sorry`: `|H3| <= C S^(-5/2)`
  for one excursion, constant free of the apogee.
* **DR / `b4-s1-excursions-dr-uniform`** (r2). proved-conditional. The pointwise bounds
  `|a(t) - a(t0)| <= C_a S^-3` and `||s|(t) - |s|(t0)| <= C_s S^(-3/2)` hold for every `t` on the
  excursion **and** on the final leg, with constants free of `B`, `v0`, the outer energy and the
  duration. The single program `sorry` is `two_sided_spin_sharpness_H3` (**sharpness only**); the
  upper bound S1 consumes has **no `sorry`**.

Route B's scalar content is exactly the program's sections 2 to 5, all exact algebra:

* **Launch margin.** `J_factorisation`: `J = (kappa/a)(q_p - d)(Q - d)`; the corrected `d <= a`
  pericentre identity. `the_pericentre_floor_from_J`: `q_p - d >= J/(2 kappa)`. The far-gap claim
  `d <= 2a` is **false** (audit refutation); the true form is `d <= a`.
* **Admission bridge.** `the_launch_margin_from_admission` (new; section 5 below).
* **Loss and re-entry.** `the_loss_is_below_a_quarter_margin`: `Loss = 2 s_max ds + kappa rho2 da`,
  `ds <= C_s y^3`, `da <= C_a y^3`, `C_L = 2 s_max C_s + kappa C_a` give `Loss <= C_L y^3`; with
  `4 C_L y^3 <= j_*`, `Loss <= j_*/4`. `the_reentry_margin_persists`: `J(t0) - Loss >= 3 j_*/4`.
  `y = S^(-1/2)` makes `y^3 = S^(-3/2)`.
* **Exponents.** `the_drift_exponents_are_comparable`: `y^6 <= y^3`, both relax to `S^(-3/2)`. The
  exponent `5/2` is **false** (audit refutation; `dr-uniform` section 7).
* **Far gaps / nearest pair.** `far_gaps_and_nearest_pair`, `the_pair_stays_nearest`.

## 5. The admission bridge (the link the earlier assembly assumed)

The floor is quantified over **admitted** launches; the DR route consumes `J(t0) >= j_* > 0`. The
earlier assembly passed `J(t0) >= j_*` to `the_reentry_margin_persists` as a `given`, without ever
deriving it from admission. `the_launch_margin_from_admission` closes this. With `eps0 = -kappa/(2a0)`
and `g0(d) = 2 kappa d + 2 eps0 d^2`, the launch margin is `J(t0) = |s0|^2 - g0(d)`. Row T3 gives

    (|s0| - Delta_s)^2 > g(d) = g0(d) + 2 Delta_eps d^2,

so `J(t0) > 2 Delta_eps d^2 + Delta_s (2 |s0| - Delta_s)`. Since `|s0| > Delta_s > 0`, the second
term exceeds `Delta_s^2`, and `2 Delta_eps d^2 > 0`. Hence **`J(t0) > Delta_s^2 > 0`**: an admitted
launch carries the explicit margin `j_* = Delta_s^2`, decided by exact algebra. T2 is not needed by
the bridge alone (the launch-set leaf uses it only to place `d` inside the rising branch of `g`); it
is stated for fidelity. This is a genuine new step, not a relabelling.

## 6. The grazing trichotomy, and the admission interface (node A)

The trichotomy is the **decidability** half of Strategy C. `the_grazing_trichotomy` and
`the_trichotomy_branches_are_pairwise_disjoint` state it for every real `x = min_w B_k` against
`c = C_k S^(-(k+1)/2) > 0`: exactly one of `x > c`, `x < -c`, `|x| <= c`. The two strict branches
are sound certificates (`a_strict_clear_forces_the_flow_positive`,
`a_positive_J_puts_the_pair_above_the_floor`, and the hit mirrors). The undecided branch is
genuinely nonempty (the regress, r13) and maps to the tangent set `{min J = 0}`.

Two inputs govern the triage, and **both are node A's, not the floor's**:

* **r12 / the regress.** The regress (r13) is **proved** in `b4-cert-finite-order-regress`: no finite
  order closes the band. What stays open is the next-order uniform remainder `|R5| <= C S^-3`.
* **r14 / the tangency decision, with J-conv.** On exact strata the decision is proved; off them it
  is reduced to a computable floor plus a computable separation. **J-conv** (the order expansion
  converges) is needed to identify the undecided band with the tangent set; the triage says so and
  the earlier assembly omitted it. Without J-conv the undecided branch can be larger than `T_d`.

Neither r12 nor r14 is needed for S1-floor. They decide which launches are admitted, i.e. they
belong to node A and core c3.

## 7. The decidable isosceles class, and its vacuity

The equal-inner-mass isosceles family is flow-invariant (`b4-compact-isosceles-invariance`: ok, no
`sorry`), so the pair spin is conserved exactly and the margin is read with no drift:

* `the_isosceles_gap_floor` (r29, `b4-compact-isosceles-gap-floor`: **proved**, no `sorry`): the
  Hill quadratic gives `r >= r_min` and every gap `>= r_min/2`; membership in "no hit for all time"
  is two exact signs `q(2d) < 0`, `q'(2d) > 0`.
* `the_isosceles_exact_J_margin` (r29, `b4-s1-excursions-isosceles-exact-margin`): the scalar margin
  `J >= (kappa/a_hi)(varpi2 - d)^2 = j_* > 0` for `varpi2 > d`. **The scalar content is checked
  here; non-vacuity is NOT claimed.** That leaf reports that for `E < E*(L)` the third-body distance
  `R` is bounded (c1-b4 Theorem A), so for the section `S` the class contains **no launch**. The
  earlier assembly noted this vacuity in its `.md` but still carried the margin as an assembly
  component; the program now states the vacuity in the theorem docstring.

The class lies in the polar band (`Theta = 0`), which is subtree H's domain; the floor is proved
from the integrals with no use of H.

## 8. The named inputs, reclassified

`--sorries` lists exactly eight named items. They split into one floor input and seven interfaces:

**The one floor input.**

* `s1_tidal_bounds_and_taylor_remainder` (r8). **HAND-PROVED** in
  `s1-tidal-force-and-potential-bounds-general.md` sections 2 to 6 (read); scalar half in
  `b4-drift-taylor-remainder.chem.py`. A `sorry` only because chemlean cannot check the vector
  analysis. Not an open problem.

**The seven interfaces (not the floor).**

* `b4_cert_finite_order_regress` (r12): the **admission** input (node A). The regress r13 is proved;
  the next-order remainder is open.
* `b4_cert_tangency_decision` (r14): the **admission-completeness** input (node A / core c3), with
  the J-conv input restored.
* `s2_next_launch_and_losses`, `s2_pair_identity_L4` (r32), `s2_admission_history_quantity` (r31):
  the **S2** interface (the c5 fleet), consumed by the parent S, not by S1-floor.
* `equal_periapse_interface` (r10): the **P2/P3** boundary at `J_infinity = 0`. S1-floor is a strict
  floor at every finite time; the limiting equality is node P's.
* `diameter_bound_hypothesis_H` (H): the **M1** interface, a hypothesis only. Used in direction A of
  `b4-compact-margin-iff-diameter` (`u_* = 104 B_min/(441 D_max)`); S1-floor does not use it.

The program's `the_s1_floor_assembly` consumes only the tidal input; `the_s1_assembly` (the full
node) additionally joins the admission interface. The parent **S = S1 and S2** stays open until the
c5 fleet supplies S2 and the equality case closes.

## 9. Joins made by reading (no program checks them)

chemlean has no vectors and does not link the unknowns of different theorems; each assembly joins by
`and`, and the reading step is that the named quantities are the same ones.

* **J-set (instantiation).** The program's scalars `kappa, a, d, q_p, J, s_max, ds, da, C_s, C_a,
  C_L, y, j_*, Loss, R, r, S, varpi2, |s0|, Delta_s, Delta_eps` are the physical quantities of the
  chain (as in `b4-compact-launch-j-from-floor` join J4).
* **J-test.** The launch test T1-T3 is the reading of `s1-compact-launch-set-interval-validation`
  section 2; the bridge's `eps0 = -kappa/(2a0)` and `g0(d) = kappa d(2 - d/a0)` are its section 2
  remark.
* **J-kepler.** `q_p = a(1-e)`, `Q = a(1+e)`, `|s|^2 = kappa a(1-e^2)` (textbook).
* **J-vec.** Each scalar theorem is one component or one squared gap; the identification with the
  Jacobi gaps and vectors is read (`s1-far-gaps-and-pair-identity`).
* **J1-J6 (the floor hand proof).** The inner-pair equations, the tidal mean-value bound, the
  vector-to-scalar step, the nearest-pair bootstrap, the instantiation, and the `fact_what_is_left`
  rows — read from `s1-compact-launch-set-interval-validation` section 0.
* **J-ode.** H3's calculus/ODE joins J1-J8 (outer integrals, Kepler primitive, tidal bounds) — read
  from `b4-drift-h3-one-excursion`.
* **J-flow.** `min_t J` continuous and `mu(s_lam x) = lam mu(x)`, so no open test decides a graze
  (`b4-compact-tangency-no-open-test`).
* **J-conv.** The order expansion converges on the admitted set — read from
  `grazing-complete-triage` join 2; needed for the band-to-tangency map.
* **J-def.** The definitions of HIT / NOHIT / `T_d` / open test are the reading of `c1-a4` and
  `b4-s1-excursions-failure-set`.
* **J-margin.** The loss `Loss` and the threshold `S >= (4 C_L / j_*)^(2/3)` are DR's (read); the
  fresh `j_*` at re-entry is S2's.

## 10. What the program checks, and the exact results

The program checks **scalar rational algebra only**: the `J` factorisation and the `d <= a`
pericentre floor; the admission bridge `J(t0) > Delta_s^2 > 0`; the loss / threshold / re-entry
margin; the drift-exponent comparison; the far-gap and nearest-pair bounds; the general trichotomy
and its disjointness; the four strict clear/hit chains; the isosceles gap floor and exact `J`
margin, with the vacuity reported in the docstring; the two-sign exactness.

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean           three_bodies/leaves/b4-s1-excursions-b4-cert-s1-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-s1-assembly.chem.py
uv run ruff check         three_bodies/leaves/b4-s1-excursions-b4-cert-s1-assembly.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-s1-assembly.chem.py
```

Exact results (2026-12-13):

* `chemlean`: prints `b4-s1-excursions-b4-cert-s1-assembly: S1 assembled; floor proved up to the
  hand tidal input and the admission/S2/P/H interfaces`, then `not finished (27 theorems; resting 10
  on sorry, 18 on assumptions)`. No false theorem or assertion; exit 0. The `10` are the eight named
  sorries plus `the_s1_floor_assembly` and `the_s1_assembly`; the `18` are the conditional scalar
  theorems that take their hypotheses as `given`.
* `--sorries`: lists **exactly the eight** named items; `s1_tidal_bounds_and_taylor_remainder` is
  the only one `waiting for` `the_s1_floor_assembly`; the other seven wait only for
  `the_s1_assembly`.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed (the full suite
  belongs to the final judge). No float run is used; every example is an exact fraction. No other
  file was edited. Nothing was committed.

## 11. The precise obstruction to strict closure

Strict closure of this leaf needs a second-agent sound check with **no `sorry`, no read-only join,
no open reduction and no missing case** (CONTINUE.md). Three things block it, and none is a missing
case of the floor:

1. **The floor's hand proof is a hand proof.** Route A rests on the read joins J1-J6 (the inner-pair
   equations, the mean value theorem along the segment, the vector-to-scalar steps). chemlean cannot
   check them, so the floor is "proved up to hand joins", which the strict rule counts as
   conditional. Route B replaces the hand joins by DR but rests on H3, whose sharpness `sorry` is
   separate and whose own joins are hand. Either way the floor is proved-conditional, not closed.
2. **The admission decision is genuinely open.** Deciding which launches are admitted is node A: it
   needs r12 (the next-order uniform remainder) and r14 (the exact equality `min J = 0`), and the
   equality is core c3, where no rational start is decided either way and no interval verifier can
   accept a tangent start. This is a precise obstruction, not a gap in the floor: the floor is
   conditional on admission, and admission is decidable iff a computable separation exists.
3. **The parent needs S2 and the M1 margin.** S = S1 and S2. S2 (the c5 fleet) is reduced to one
   question (is every rational all-time-floor start homographic?); H is a hypothesis. Neither is
   S1's, but without them parent S stays open.

**No case of S1-floor is dropped.** Clear, hit, undecided; excursion, final leg; isosceles and
general: each is covered, with the undecided branch mapped exactly to the tangent set (under
J-conv).

## 12. Verdict

* **S1-floor is proved** for every admitted launch, by the launch-set hand proof (Route A) and by
  the DR chain (Route B). Its conditionality is **one hand-proved input** (r8), the standard joins
  J1-J6, and the read step that the scalars are the physical quantities.
* **The admission interface is node A's**, and it rests on r12, r14 (with J-conv), and the node-M
  margin. The floor does not consume them; the earlier assembly charged them to the floor.
* **Nothing bent.** No theorem weakened, no bound widened, no case dropped. The `d <= 2a` far-gap
  claim is refuted and corrected to `d <= a`; the spin exponent `5/2` is refuted (`3/2` sharp); the
  regress r13 is proved, not a `sorry`; the isosceles vacuity is reported, not hidden; the band is
  neither dropped nor a free case; the missing admission-to-margin link is proved, not assumed.
* **`status = proved-conditional`, `strict_closed = false`.** S1-floor is proved up to hand joins;
  node A and parent S stay open.
