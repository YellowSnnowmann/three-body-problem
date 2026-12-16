# b4-m2-transfers-labelled-state-and-grazing

Group m2-transfers, residual `m2-transfers-r28`. Serves node M2 (changes of the nearest pair)
and node S2. Kind: new-math (tractability 2/5). Program:
`b4-m2-transfers-labelled-state-and-grazing.totum.py` (13 theorems, no `sorry`, `--sorries` lists none).

**Status: reduced.** Three things are settled and three are not. Settled: the hybrid Liouville
statement is **proved**; the physical (unlabelled) orbit closure is **proved** forward invariant; the
exact signed telescoping is restated. Not settled: forward invariance of the *labelled* closure is
**not proved in general and its failure mechanism is exhibited** (it needs a no-graze hypothesis,
which nothing in the tree supplies); the `u = 0` orbit question is **reduced** to the same open core
as `c5`/Q_II; and no forward-invariant `Omega` with a positive turn-floor is exhibited for any
non-symmetric rational start. This resolves none of the three state-function sorries as *closure*;
it says exactly which part of each is a new theorem and which part is the open core.

## Sources, and the joins made by reading

| Source | Status |
| --- | --- |
| `leaves/r2-g3-s2-margin-as-state-function.md` | read in full. The three sorries `S-inv`, `S-orb`, `S-liou`; the exact `u = 0` state; (N1) and the Liouville remark. |
| `leaves/s2-hysteresis-dwell-time.md` | read in full. The exact switch rule, the dwell time `tau_h = (h-1)d/(2V)`, locally finite switches. |
| `leaves/s2-switch-certificate-carry.md` | read in full. The gate; "carry needs a summable loss"; minimal sub-lemmas C1 to C3. |
| `leaves/s2-compact-tail-omega-limit.md` | read in full. `Omega` nonempty/compact/invariant when `inf g > 0`; Theorem R (a robust certificate gives an open set); the Liouville null-set argument. |
| `leaves/CORE-c5-s2tail.md` | read in full. T = `spin_floor_for_all_time`; Q_II; the B4/B5 dichotomy; the two-sided pinch `u_n R_n ~ const`. |
| `leaves/m2-turn-margin-formula.md` | read in full. `u = U - T` at a turn; the sandwich; the two named calculus `sorry`s (not used here). |
| `leaves/b4-m2-transfers-uniform-turn-sandwich.totum.py` | read. The pinch constants `c = 275/686`, `C = 345/343`, `c B_min <= u_n R_n <= C B_max`. |
| `leaves/s2-jacobi-change-map.md`, `m2-band-transfer.md`, `m2-frozen-reduces-to-M1.md` | headers / status rows only (quoted). Nothing rests on them. |
| `three_bodies/the_end_state.totum.py`, `what_staying_rests_on.totum.py` | **not read here.** The Liouville and histogram remarks of `r2-g3-s2` are used as that leaf states them. |
| Any outside paper | none read and none used. |

Hand joins (no program checks these; each is textbook or elementary):

* **J-liou.** Liouville: the Newtonian three-body flow preserves Lebesgue measure `dx dv` (a
  Hamiltonian flow). Textbook; **not** read from any source in this leaf. Used once, in section 2.
* **J-flow.** On the collision-free set `{gaps >= d > 0}` the three-body flow is analytic, hence
  continuous; used for the physical closure. Textbook, elementary.
* **J-comp.** A bounded orbit with `gaps >= d` lies in a compact set of the ordinary phase space
  (`r2-g3-s2` section 2, Proposition 1). Used in section 3.
* **J-two.** The switch rule: the current label is the pair that was nearest; the switch fires when
  its gap reaches `h` times the least gap, to a pair attaining the least gap
  (`s2-hysteresis-dwell-time` section 3). Read from that leaf, not re-proved.
* **J-3body.** Whether a bounded no-hit hysteresis orbit realises a grazing `omega`-limit point
  (section 1, H-graze) is **not decided here**. This is the only new open dynamical input; it is
  named again below.

No float run is used as proof anywhere. The single numerical fact (`u` at the tie state) is exact.

## 0. The labelled hybrid system

`G = 1` unless written. State `z = (x, P)`: `x = (x_1, x_2, x_3, v_1, v_2, v_3)` in the physical
phase space `X` (centre of mass fixed), and `P` a pair label in `L = {12, 13, 23}`. All gaps are
`>= d > 0` on the objects below, so `X` is the collision-free set and every `g_P` is smooth.

**Flow.** Between switch times the state moves by the Newtonian flow `phi_t` on `X`, the label held.
`phi_t` is defined by `x_i' = v_i`, `v_i' = sum_j (x_j - x_i)/|x_j - x_i|^3`.

**Switch.** Fix `h > 1`. Let `gmin = min(g_12, g_13, g_23)`. With the current label `P` taken at time
`tau_P`, the switch time is the first `t >= tau_P` with `g_P(t) = h gmin(t)`. At a switch the physical
state is unchanged and the label becomes a pair `Q` with `g_Q = gmin`.

Two features of the surface `Sigma_P = {z : g_P = h gmin}` are the subject here.

* **Tie.** At a state where two pairs attain `gmin`, the rule "a pair `Q` with `g_Q = gmin`" has two
  answers. The rule as read (J-two) is a *set-valued* choice at a tie; a deterministic reading must
  add a tie-break (say lexicographic).
* **Grazing.** On the orbit, let `phi_P(t) = g_P(t) - h gmin(t)`. The switch fires at a zero of
  `phi_P`. The zero is simple (the orbit crosses `Sigma_P` transversally) if `phi_P' != 0` there, and
  non-simple (grazing) if `phi_P' = 0`. Since `gmin` is a min of three smooth gaps, `phi_P` is only
  Lipschitz, and its zeros can be non-simple even when the individual gaps have simple crossings.

The margin is the state function of `r2-g3-s2`: `u(x, P) = E_P(x) - E = U_P(x) - T_P(x)`, with
`E_P` the energy of the pair `P`, `E = -W` the total energy. `u` is continuous on
`X x L` restricted to `{gaps >= d}` (both `U_P` and `T_P` are bounded there).

## 1. Grazing, ties, and forward invariance of the labelled closure

Let `O = O(z_0) = {Phi_t(z_0) : t >= 0}` be the labelled forward orbit of the hybrid flow `Phi`, and
`Omega = closure(O)`. The leaf's sorry `S-inv` claims `Omega` is forward invariant. This is the
object that turns "margin `>= eps` on `Omega`" into "margin `>= eps` forever", so it is load-bearing.

**Lemma 1 (physical closure is forward invariant).** `pi(Omega) = closure{x(t) : t >= 0}` is forward
invariant under `phi_t`, where `pi` forgets the label.

*Proof.* Let `y = lim x(t_n)` with `t_n -> infinity` and `t_n` chosen so the limit exists (compactness,
J-comp). By J-flow `phi_s` is continuous, so `phi_s(y) = lim phi_s(x(t_n)) = lim x(t_n + s)`, which
lies in `closure{x(t)}`. □

So the *physical* closure never fails. The only possible failure is the label, and the next lemma
exhibits it.

**Lemma 2 (label–limit mismatch).** Suppose `z* = (x*, P) in Omega` with `x* in Sigma_P`, and `z*` is
a limit of orbit states carrying label `P` (some `t_n -> infinity`, `Phi_{t_n}(z_0) -> z*`, label at
`t_n` equal to `P`). Then `g_P(x*) = h gmin(x*) > gmin(x*)` (as `h > 1`), so `P` is **not** a minimiser
at `x*`, and the rule fires at `z*` at time `0`. With `Q` any minimiser (`Q != P`),
`Phi_s(z*) = (phi_s(x*), Q)` for every small `s > 0`. If the closure carries **only** label `P` in a
neighbourhood of `x*`, then `Phi_s(z*) !in Omega`.

*Proof.* At `z*`, `g_P = h gmin` exactly, so the first time `t >= 0` with `g_P = h gmin` is `t = 0`;
the label jumps to a minimiser `Q`. Since `h > 1`, `g_P(x*) = h gmin(x*) > gmin(x*)`, so `Q != P`.
The physical coordinate is `phi_s(x*)`. Near `x*` the orbit has label `P` only (hypothesis), so no
orbit point (nor a limit of them) is `(phi_s(x*), Q)`, which has label `Q != P`. □

**Consequence (the claim `S-inv` is not available unconditionally).** If the orbit realises a `z*` as
in Lemma 2, then `Omega` is not forward invariant and `S-inv` is false for that orbit. This is exactly
the failure the leaf describes as "the limit of the flows need not be the flow of the limit": at a
grazing limit, `lim_s Phi_s(z*)` read as `Phi_s(lim z*)` carries the wrong label. The mechanism is
therefore real and needs a hypothesis. Nothing in the tree excludes it.

**The needed hypothesis, and the positive result.** Call the orbit **grazing at `x*`** if `x* in
Sigma_P` is an `omega`-limit point of the orbit carrying the pre-switch (non-minimising) label `P`,
*and* no minimiser-label is carried by `Omega` at phase `x*` — equivalently, the orbit never crosses
`Sigma_P` after the times that approach `x*`. Either feature alone (a non-simple zero, or a tie with a
deterministic tie-break) can produce it. Call the orbit otherwise **regular** (in particular, a
transversal crossing, where the minimiser-label *is* carried just after the crossing, is regular).

**Lemma 3 (regular closure is invariant).** If the orbit is not grazing, then `Omega` is forward
invariant. In particular a transversal orbit has forward-invariant labelled closure.

*Proof.* Let `z = (y, P) in Omega`. Cases on `y`.
1. `y` not in `Sigma_H` for any pair `H`. Then `Sigma_P` is closed and `y` is in its complement, an
   open set; the label is locally constant at `y`, so `Phi_s(z) = (phi_s(y), P)` for small `s`, and by
   Lemma 1's argument `(phi_s(y), P) = lim (x(t_n + s), P(t_n + s)) in Omega`. (For large `n` no switch
   lies in `[t_n, t_n + s]`, as the switch surface is disjoint from a neighbourhood of `y` and
   `x(t_n) -> y`.)
2. `y in Sigma_P` with `P` a **minimiser** at `y` (so `g_P(y) = gmin(y) < h gmin(y)`): the rule does
   not fire at `z`, so `Phi_s(z) = (phi_s(y), P)`, an orbit point, in `Omega`. ✓
3. `y in Sigma_P` with `P` **non-minimising** (`g_P(y) = h gmin(y)`). If the minimiser-label is not
   carried by `Omega` at `y`, the orbit is grazing at `y` and this is excluded. Otherwise the
   minimiser-label `Q` is realised at `y`: either `(y, P)` is passed at a finite time (a transversal
   switch time `t_k`), where the orbit just after `t_k` has label `Q`, so
   `Phi_s(z) = (phi_s(y), Q) = lim_{t -> t_k^+} Phi_t(z_0) in Omega`; or `(y, Q) in Omega` directly.
   ✓
□

So `S-inv` is **proved for regular orbits and not otherwise**; the grazing alternative is a genuine
counterexample mechanism (Lemma 2). The next item is the one missing dynamical statement.

**Named sorry.**

* `grazing_limit_point_exists`: whether a bounded no-hit orbit of the hysteresis three-body flow
  realises a grazing `omega`-limit point on a switch surface (Lemma 2's hypothesis), or a proof that
  none does. Not a textbook fact; a dynamical question about the flow, undecided here. (J-3body.)

## 2. The hybrid Liouville statement (proved)

The leaf's sorry `S-liou` asks for Liouville for the hybrid flow with labels.

**Theorem (hybrid Liouville).** Let the base flow `phi_t` preserve Lebesgue measure `dx dv` on `X`
(J-liou) and let switch times be locally finite (from J-two and the dwell time, section 5 below).
Put on `Z = X x L` the product measure `mu = (dx dv) x (counting measure on L)`. Then the hybrid flow
`Phi_t` preserves `mu`: `mu(Phi_t A) = mu(A)` for every `mu`-measurable `A` and every `t >= 0`.

*Proof.* Split `[0, t]` at the (finitely many, by local finiteness) switch times `0 < t_1 < ... < t_N < t`
of the orbit through `A`. On each open interval `(t_k, t_{k+1})` the flow is `(phi_s, id_L)`, which
preserves `mu` because `phi_s` preserves `dx dv` and the label is held. At a switch time `t_k` the
map is `R : (x, P) -> (x, Q(x, P))`, fixing the physical coordinate and sending `P` to a minimiser
`Q`. The physical coordinate does not move, and `R` is a bijection of the finite label set `L` (for
each `x`, the map `P -> Q(x,P)` is a map on three labels; read as the graph of a relation it sends
the measure `(dx dv) x delta_P` to `(dx dv) x delta_Q`, and the pushforward of the counting measure is
again the counting measure). A finite set has no volume, so the switch times contribute nothing: the
composition `Phi_t` preserves `mu`. □

The measure-theoretic content beyond J-liou is only "the reset permutes a finite label set at fixed
`(x, v)`", which the program checks as finite arithmetic
(`the_reset_permutes_the_three_labels_and_keeps_the_count`). Hence `S-liou` **is proved**, reducing
to J-liou (textbook) and local finiteness (already proved in `s2-hysteresis-dwell-time`).

**Corollary (no one-way wall; `Omega` is a union of whole orbits).** If a compact `Omega` is forward
invariant and `mu(Omega) > 0`, then `mu(Omega \ Phi_t Omega) = 0`, so `Omega` is invariant up to null
sets and its interior is a union of whole orbits — the statement `r2-g3-s2` quotes from
`the_end_state.totum.py`. This is the same argument as `s2-compact-tail-omega-limit` Theorem R. □

## 3. The `u = 0` state: what is decidable, and the label dependence

**The exact state.** `r2-g3-s2` section 3 gives an exact rational state (equal masses `1`, positions
`0, 1, 2` on a line, `E = -3/4`) with `u = 0` for the label `12`. The program here recomputes it and
adds the decisive fact: the gaps are `1, 1, 2`, so this is a **tie** of the two nearest pairs `12`
and `23`, and the three labels give three different margins at the *same* physical state:

    u(12) = 0,   u(23) = 21/16,   u(13) = 17/16.       (chem `..._three_different_margins_...`)

So "the orbit approaches `u = 0`" is **not a label-free statement**: at a tie the admissible nearest
labels are `12` (margin `0`) and `23` (margin `21/16`). Whether a floor `eps > 0` holds at a tie
depends on the tie-break. This is the arithmetic content of Lemma 2 specialised to `u`.

**Proposition (floor is equivalent to avoiding the bad set).** Let `z_0` be a start with `E < 0`, no
hit, bounded (`R(t) <= S_1` for all `t >= 0`), so `Omega` is compact (J-comp). Then

    inf_{Omega} u > 0   <=>   Omega cap {u <= 0} = empty.

*Proof.* `u` is continuous on `Omega` (section 0) and `Omega` is compact, so `inf u` is attained;
`inf u > 0` holds iff no point of `Omega` has `u <= 0`. □

Since `Omega = closure of the orbit` and `u` is continuous, `inf_{Omega} u = liminf_t u(Phi_t z_0)`.
Hence:

* **Approaching `u = 0`** (`Omega cap {u = 0} != empty`) is exactly **no positive floor**
  (`inf_Omega u <= 0`). "Construct a bounded orbit approaching `u = 0`" and "prove the floor fails"
  are the same sentence.
* "Prove an exclusion yielding positivity on compact tail closures" is exactly `inf_Omega u > 0`,
  i.e. the compact tail floor `NB(d, S_1)` of `CORE-c5-s2tail` (T = `spin_floor_for_all_time`).

So `S-orb` is **reduced** to the open core, not a smaller statement: the exact state exists, but
whether its orbit (or any orbit) stays compact through or toward `u = 0` is the `c5` floor question.
Nothing here decides a rational start.

**One unconditional exclusion (the boundary is not a trap).** On the bar of `{u >= 0}` the inward rate
is `du/dt = mu w . D` between switches (`r2-g3-s2` (5)), and at fixed positions and fixed `u` the
substitution `w -> -w` keeps `E_P`, `T`, `u` and flips the sign of `mu w . D`. So `{u >= 0}` alone is
**not** forward invariant (Nagumo fails on an open subset of its boundary). Any forward-invariant
`Omega` inside `{u >= 0}` must carry a second kept quantity or phase constraint (the spin, or a KAM
invariant). This is a hand remark (it is `r2-g3-s2` (N1)); the program does not formalise it.

## 4. An `Omega` with a turn-floor, or the oscillatory alternative via signed telescoping

Let `e_n = u` at the `n`-th turn (a local maximum of `R_max` beyond `S_1`), and `c_k = e_k - e_{k+1}`
the **signed** change from turn `k` to `k+1`.

**Telescoping (proved, chem).** `e_n = e_0 - (c_0 + ... + c_{n-1})` exactly. So

    inf_n e_n > 0   <=>   sup_n (c_0 + ... + c_{n-1}) < e_0.       (∗)

The criterion is on the partial sums of the **signed** losses, not on `sum |c_k|`. The program's
`a_positive_floor_does_not_require_summable_losses` gives a margin `3/2, 1/2, 3/2, ...` with
`inf e = 1/2 > 0` while `sum |c_k| = N` after `N` steps; and `a_positive_row_with_no_positive_floor`
shows the converse extreme (`inf = 0` with every term positive). So **summability is sufficient, never
necessary**, and the oscillatory alternative must be stated on (∗).

**The exact dichotomy (turn sandwich).** Beyond `S = max(S_1, 6 b_0, 2 b_0/delta)` the nearest pair is
strict and the far body of the change is a smooth turn (`b4-m2-transfers-section-and-kink-repair` and
`b4-m2-transfers-uniform-turn-sandwich`). At every such turn with `R >= 8 r`,

    c B_min <= e_n R_n <= C B_max,     c = 275/686,  C = 345/343,       (T)

`B_min, B_max` the least and greatest of the three `B_k = m_k (M - m_k)`. Because `c > 0`, (T) gives

* (compact / floored) `sup_n R_n = R* < infinity` `<==>` `inf_n e_n >= c B_min / R* > 0`;
* (oscillatory / no floor) `sup_n R_n = infinity` `<==>` `inf_n e_n = 0`.

This is the `CORE-c5-s2tail` B4/B5 dichotomy, and the program checks the pinch algebra
(`the_turn_sandwich_pinches_u_times_R`). It is a **pinch**: no inequality on `u` alone can rule out the
oscillatory branch, which is why a pure absolute-loss estimate cannot decide the tail.

**What this delivers, and what it does not.** The floored branch would supply the required `Omega`:
take `Omega = closure` of the labelled orbit of the tail. By Lemma 3 it is forward invariant *provided*
the orbit is regular, and by (T) it lies in `{u >= c B_min/R*}`. So

    (regular) + (sup_n R_n < infinity)  ==>  an Omega with a positive turn-floor exists,

and conversely the oscillatory branch `sup_n R_n = infinity` is the no-floor alternative. Neither
branch is decided for any non-symmetric rational start: the floored branch needs `sup_n R_n < infinity`
(the open M0/Q_II content) and regularity (the sorry of section 1); the oscillatory branch
needs an unbounded excursion. This is the same open core, not a smaller problem. So the request
"exhibit the forward-invariant `Omega` with a positive turn-margin floor, or derive the oscillatory
alternative" is answered as: **the alternative is proved equivalent to `sup_n R_n = infinity` (equivalently
`inf_n e_n = 0`), stated on the signed telescoping (∗); the floored `Omega` is exhibited only
conditionally, on no-graze + bounded turn radii.**

## 5. Locally finite switches (used in section 2)

From `s2-hysteresis-dwell-time`: with `V^2 = 2 Sigma/(d mu_min)`, consecutive switch times obey
`t_{k+1} - t_k >= tau_h = (h-1) d/(2V) > 0`, so `[0, T]` meets at most `1 + T/tau_h` switch times and
the switch sequence is locally finite (may be infinite over `[0, infinity)`). The program re-checks
`tau_h > 0` and the count algebra (`the_dwell_time_is_positive_so_switches_are_locally_finite`). This
is what makes the hybrid flow a genuine semigroup with finitely many resets per compact time interval.

## 6. What is proved, what is refuted, what is left

Proved (exact, hand plus chem):

1. Physical orbit closure is forward invariant (Lemma 1), unconditionally.
2. Hybrid Liouville holds (section 2): `Phi_t` preserves `dx dv x (counting on L)`, reducing to
   J-liou and local finiteness. **This closes the sorry `S-liou`.**
3. The label–limit mismatch (Lemma 2): the failure mechanism for the *labelled* closure is explicit.
4. Under regularity (in particular transversal switches) the labelled closure is
   forward invariant (Lemma 3).
5. The exact state is a **tie**; the three labels give margins `0, 21/16, 17/16` at one physical state
   (chem). So a floor is not label-free at a tie.
6. `inf_Omega u > 0` iff `Omega cap {u <= 0} = empty` (Proposition); hence "approach `u = 0`" iff
   "no positive floor".
7. The signed telescoping (∗) and the exact turn dichotomy (T): floored iff bounded turn radii,
   oscillatory iff unbounded, with the pinch constants `c, C`.
8. Locally finite switches and the dwell-time arithmetic.

Refuted / not available as stated:

* `S-inv` is **not** a theorem as stated. The labelled closure is forward invariant only under no
  grazing `omega`-limit point (Lemma 3); Lemma 2 exhibits the counterexample mechanism. It is not
  claimed that a three-body orbit realises it (sorry `grazing_limit_point_exists`).

Named sorries (not shown):

* `grazing_limit_point_exists` — does a bounded no-hit hysteresis orbit realise a grazing
  `omega`-limit point on a switch surface (Lemma 2's hypothesis), or not? (J-3body.)
* `S-orb` (`an_orbit_through_a_zero_margin_state_stays_compact`) — kept open, reduced to the `c5`
  tail floor by section 3.

Joins by reading: J-liou, J-flow, J-comp, J-two (section 0). The `u = 0` orbit's compactness and the
existence of `Omega` with a floor are **not** readers' joins; they are open.

## 7. Checks

```sh
uv run totum three_bodies/leaves/b4-m2-transfers-labelled-state-and-grazing.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-labelled-state-and-grazing.totum.py
```

Both report `ok (13 theorems; resting 5 on assumptions)`; `--sorries` lists **none**. The five
"resting on assumptions" are the theorems stated under a `given` hypothesis (the dwell time, the
pinch, the loss telescoping, the floor model), which is how a conditional identity is written. No float
run is used. The program writes no file and commits nothing.
