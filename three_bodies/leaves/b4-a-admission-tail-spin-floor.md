# b4-a-admission-tail-spin-floor: M0 admission is NOHIT on the tail, without the bound-pair hypothesis

Serves node A residual **r30** (M0 tail spin) and the M0 row of `LEAF_B.md`. Kind: new math
(equivalence + impossibility). Program:
[b4-a-admission-tail-spin-floor.chem.py](b4-a-admission-tail-spin-floor.chem.py)
(`uv run chemlean` passes: 17 theorems, resting 3 on `sorry` and 8 on `assumptions`).

This is a second pass. The first pass reduced M0 admission to NOHIT **on the bound-pair class**,
leaving `the_pair_energy_is_nonpositive_on_the_tail` open. This pass removes that sorry: the
spin-floor ⇒ gap-floor direction does not need the pair to be bound. The compact-tail energy
bound `E < 0` substitutes, and gives a computable constant. The two other named sorries of the
first pass (`the_tail_spin_floor_is_exactly_the_nohit_statement`,
`the_tidal_force_is_bounded_over_a_whole_excursion`) are also gone, resolved or retired.

## Status

**proved-conditional.** The equivalence half of the lemma is now shown: on the compact tail, the
predicate `∃σ_0 > 0 : SF(σ_0)` (a positive spin floor at every periapse) and the predicate
`∃d > 0 : NOHIT(d)` (some positive gap floor holds for all time) are **equivalent**. This is an
equivalence of the two existential predicates, not the equality of `SF(d)` and `NOHIT(d)` for one
fixed `d`: the constants that translate one to the other are per-pair and, in general, algebraic
(section 1). Nothing is weakened, no bound is widened, no case is dropped.

The three obstructions to an explicit computable bound `f` are kept and made unconditional where
they can be: O1 (bare existence is NOHIT — a finite set identity, no join), O3 (a continuous lower
bound vanishes where hits accumulate — elementary, no regularisation join), and O2 (no strict
barrier — its finite counting form is unconditional, its continuum form uses Liouville). One more
scaling observation (the tidal spin drift has no summable per-encounter bound on a bounded tail)
suggests, without proving, that the floor behaves like a history functional. The **open residual is
unchanged: NOHIT itself** (`the_open_core`), which is statement P of `CORE-c5-s2tail`.
**`strict_closed = false`.**

What the first pass got wrong, and this pass repairs:

* It claimed the spin floor ⇒ gap floor **needs** `eps <= 0` (its `D2`: "off it, `s` says
  nothing"). **False.** With the third body at distance `> rho/2` and total energy `E < 0`, the
  pair energy is bounded by `eps < A` with `A` a per-pair constant (rational once `rho` is replaced
  by a rational lower bound), and then a spin floor forces a periapse gap floor with no sign
  condition on `eps` (section 3).
* Its Lemma 3 wrote the apoapse as `q_ap = -kappa/eps`. **Wrong**: `-kappa/eps = 2a` is the major
  axis, not the apoapse. The conclusion `s^2 >= kappa d` still holds, by the conic fact `p >= q_p`
  (section 4), which is what the repair uses.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1. Liouville.** The flow keeps the microcanonical measure on a regular level of the reduced
  space, positive on open sets. Textbook, **not read**. Named `sorry`
  `liouville_measure_is_invariant`. Used only by obstruction O2.
* **J2. Conic geometry at a periapse.** The osculating two-body conic of the close pair at a
  periapse is an ellipse with `q_p = a(1-e)`, semi-latus rectum `p = a(1-e^2)`, specific spin
  `s^2 = kappa p`, `0 <= e < 1`. Standard Kepler geometry; the algebra `p >= q_p` is checked in
  the program. Used only by the `<=` direction (section 4).
* **J3. Lemma S and Lemma S'.** The moment-of-inertia floor `I >= iota` and its corollary — a
  close pair is isolated, the third body at distance `> rho/2`, `rho = sqrt(M iota/mu_s)` — are a
  hand proof in [`m0-tail-spin-floor`](m0-tail-spin-floor.md) section 5. **Read**, not re-derived.
  The tidal rate `|ds/dt| <= 16 a^2/R^3` (note 41, via
  [`m0-pair-floor-from-spin`](m0-pair-floor-from-spin.md)) is **quoted, not re-derived**; only its
  arithmetic (section 8) is checked.
* **J4. Painlevé** (a non-continuable three-body solution ends in a collision). Textbook, **not
  read**. Now used only as a remark on the closedness of `J*`, not by the program and not by the
  equivalence.

Sources and read status.

| Source | Status |
| --- | --- |
| `m0-tail-spin-floor.md`, `m0-tail-spin-floor.chem.py` (`the_open_core`) | read |
| `CORE-c5-s2tail.md` | read |
| `b4-a-admission-tail-spin-boundary.md` (predecessor), `m0-pair-floor-from-spin.md` | read |
| `m0-confinement-bound.md` (the size bound `R <= S1`) | read |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | read |
| Note 41 (tidal rate) | quoted through `m0-pair-floor-from-spin`, **not read** |
| Liouville, Painlevé | textbook, **NOT read** (named joins J1, J4) |
| Sundman 1912, Bruns | **quoted from memory, not read**; nothing rests on them |

No float run is used. Every number in the program is exact.

## 1. The statement, and what it reduces to

**Setting.** `G = 1`, exact rational masses, an exact rational start `x0` of negative energy in
the planar three-body problem, centre of mass at rest, `L != 0`, and confined: `R(t) <= S1` for
`t >= t0` (the compact tail). `gmin(t)` is the least gap and `d` the fixed hit distance; "all gaps
`>= d` for all `t >= t0`" is **NOHIT(d)**. A near-encounter is a passage in which a close pair is
binary (Lemma S'), at separation `q_p` and with specific spin `s = q_p |v|`, perpendicular to the
separation; the point of least separation is a periapse.

Write **SF(σ_0)** for: at every periapse of every pair along the tail, `|s| >= σ_0 > 0`.

The M0 target is to certify the tail floor for every such rational start. The lemma says this is
exactly NOHIT. The correct exact form proved here is:

> **(C)** On the compact-tail class, the two predicates `∃σ_0 > 0 : SF(σ_0)` and `∃d > 0 :
> NOHIT(d)` are **equivalent**. The witnessing constants are per-pair and, in general, algebraic
> rather than a single rational. One way, from NOHIT(d) take `σ_0 = sqrt(κ_min d)` with
> `κ_min = min_{pairs} G(m_i + m_j)`. The other way, from SF(σ_0), take
> `d = min(rho/2, min_{pairs} d_star^{ij}(σ_0))`, where `d_star^{ij}(σ_0)` is the positive root of
> `2 A_{ij} q^2 + 2 κ_{ij} q = σ_0^2` and `A_{ij} = 2 G m_k (m_i + m_j)^2 / (rho m_i m_j)` with
> `k` the third body (section 3). `A_{ij}` is rational once `rho` is replaced by a computable
> rational lower bound (`m0-tail-spin-floor` section 5; a smaller `rho` only enlarges the bound and
> keeps `d_star > 0`). If either predicate holds, a **rational** witness exists too, because the
> rationals are dense: take a rational below `κ_min d` under its square root one way, and a
> rational below `min(rho/2, min_{pairs} d_star^{ij})` the other. Neither direction needs
> `eps <= 0`. This is an equivalence of the two existential predicates; it is not the equality
> `SF(d) = NOHIT(d)` for one fixed `d`.

Consequently M0 admission is one `Pi_1` statement on the compact tail, and no smaller than that.
The three obstructions (sections 5–7) say no explicit computable state function `f` supplies it.

## 2. The periapse dictionary (exact algebra)

**Lemma 1 (periapse identity).** At a perpendicular passage with `q_p > 0`, specific spin `s`, pair
energy `eps = |v|^2/2 - kappa/q_p`, `kappa = G(m_i+m_j)`:

    s^2 = 2 q_p (kappa + eps q_p).                                         (D)

*Proof.* `eps = s^2/(2 q_p^2) - kappa/q_p`; multiply by `2 q_p^2`. [] Program:
`the_periapse_spin_energy_identity_holds`, exact for all `q_p, s, kappa`.

The identity holds for **any** sign of `eps`. The pair is bound when `eps < 0`, parabolic at
`eps = 0`, hyperbolic when `eps > 0`. The first pass used only the bound case; section 3 does not.

**Lemma 2 (bound pair ⇒ periapse outside the critical radius).** If `eps <= 0` then
`s^2 <= 2 q_p kappa`, i.e. `q_p >= s^2/(2 kappa)`. *Proof.* `s^2 = 2 q_p kappa + 2 q_p^2 eps <=
2 q_p kappa`. [] (Subsumed by section 3.)

## 3. The new step: a spin floor gives a gap floor, with no bound-pair hypothesis

The first pass's gap. The tidal third body cannot make `eps` large while the close pair is deep,
because the total energy bounds the available kinetic energy.

**Lemma 3 (compact-tail energy bound).** At a periapse of the close pair `{i,j}`, third body `k` at
distance `> rho/2` from both, total energy `E < 0`, reduced mass `mu = m_i m_j/(m_i+m_j)`:

    eps < A := 2 G m_k (m_i + m_j)^2 / (rho m_i m_j) = 2 m_k kappa/(rho mu).   (A)

*Proof.* The pair's kinetic energy is `T_pair = mu |v|^2/2`, so `eps = T_pair/mu - kappa/q_p`. The
energy splits as `T = T_pair + T_rest` with `T_rest >= 0`, so `T_pair <= T`. And `E = T - U < 0`
gives `T < U`, where the potential is
`U = G m_i m_j/q_p + G m_i m_k/r_ik + G m_j m_k/r_jk = mu kappa/q_p + outer` (using
`G m_i m_j = mu kappa`). So `T_pair < mu kappa/q_p + outer`, and

    eps = T_pair/mu - kappa/q_p < kappa/q_p + outer/mu - kappa/q_p = outer/mu.

The `kappa/q_p` term **cancels**: this is the whole point, and it is why no sign condition on `eps`
is needed. With `r_ik, r_jk > rho/2`, `outer <= m_k(m_i+m_j)/(rho/2) = 2 m_k kappa/rho`, so
`eps < 2 m_k kappa/(rho mu) = A`. [] Program: `the_pair_energy_is_at_most_the_outer_potential_
over_the_reduced_mass` (the cancellation) and `the_pair_energy_is_below_the_compact_tail_energy_
bound` (the constant).

**Lemma 4 (spin floor ⇒ gap floor, unconditional).** If `eps <= A`, `s^2 = 2 q_p(kappa+eps q_p)`,
and `|s| >= σ_0 > 0`, then

    2 A q_p^2 + 2 kappa q_p >= σ_0^2,   hence   q_p >= d_star(σ_0) := (-kappa + sqrt(kappa^2 + 2 A σ_0^2))/(2 A) > 0.

*Proof.* `σ_0^2 <= s^2 = 2 q_p(kappa + eps q_p) <= 2 q_p(kappa + A q_p) = 2 A q_p^2 + 2 kappa q_p`.
The map `g(q) = 2 A q^2 + 2 kappa q` is strictly increasing for `q > 0` (`g'(q) = 4 A q + 2 kappa > 0`),
and `g(0) = 0`, so `g(q_p) >= σ_0^2 = g(d_star)` gives `q_p >= d_star`. [] Program:
`a_spin_floor_gives_the_gap_floor_from_the_energy_bound` (the quadratic inequality) and
`the_gap_floor_is_the_positive_root_of_the_threshold_quadratic` (`g` increasing ⇒ `q_p >= d_star`).

**Consistency with the first pass.** As `A -> 0` (the third body recedes, `rho -> infinity`),
`d_star -> σ_0^2/(2 kappa)`, the bound-pair constant of the first pass. So Lemma 4 is the correct
generalisation, and it reduces to the old one in the limit. For a fixed pair `{i,j}`, two cases give
the periapse gap floor, with the case split that makes Lemma 3's hypothesis (`rho/2`) available: if
`q_p >= rho/2` the floor `rho/2` already holds; if `q_p < rho/2` then Lemma S' puts the third body
at distance `> rho/2`, so Lemma 3 applies and Lemma 4 gives `q_p >= d_star`. Either way
`q_p >= min(rho/2, d_star^{ij})`. The constant is per-pair: `κ_{ij} = G(m_i+m_j)` and
`A_{ij} = 2 G m_k κ_{ij}/(rho mu_{ij})` depend on the pair and its third body. There are only three
pairs, so `d := min(rho/2, min_{pairs} d_star^{ij}) > 0` is a single positive floor.

**Lemma 7 (the min-gap step; elementary, not a join).** If every periapse of every pair has
separation `>= d > 0`, then every gap is `>= d` for all time, i.e. NOHIT(d). *Proof.* The least gap
over the compact tail has a least value, attained at a separation `r_ij` that is minimal there. At
a local minimum of a pair separation the radial velocity `r_ij'` vanishes, and by the definition in
section 1 a passage with zero radial velocity is a periapse, with `q_p` equal to that separation.
The periapse floor gives `q_p >= d`, so the least gap is `>= d`. A genuine collision is the
degenerate periapse `q_p = 0`, where `s = q_p |v| = 0 < σ_0` violates `SF(σ_0)`. Hence `SF(σ_0)`
forces every gap `>= d`. [] This uses only that a local least separation has zero radial velocity
(so it is a periapse); it needs no Lemma S or tidal input and is **not** part of join J3. **This
retires `the_pair_energy_is_nonpositive_on_the_tail`: it is no longer a premise.**

## 4. The other direction: NOHIT gives the spin floor

**Lemma 5 (conic fact, join J2).** At a periapse, if the osculating conic is an ellipse
(`eps < 0`), then `q_p = a(1-e)`, `p = a(1-e^2)`, `s^2 = kappa p`, `0 <= e < 1`, and `p =
q_p(1+e) >= q_p`. [] Program: `the_bound_periapse_semilatus_rectum_clears_the_periapse`.

**Lemma 6 (NOHIT ⇒ spin floor).** NOHIT(d) gives `q_p >= d` at every periapse (a periapse is a gap).
Then:

* `eps >= 0`: `s^2 = 2 q_p(κ_{ij} + eps q_p) >= 2 κ_{ij} q_p >= 2 κ_{ij} d`, so
  `|s| >= sqrt(2 κ_{ij} d)`.
* `eps < 0`: by Lemma 5, `s^2 = κ_{ij} p >= κ_{ij} q_p >= κ_{ij} d`, so `|s| >= sqrt(κ_{ij} d)`.

So NOHIT(d) ⇒ SF(sqrt(κ_min d)), with `κ_min = min_{pairs} G(m_i+m_j) <= κ_{ij}`, whatever the sign
of the pair energy. [] Program:
`nohit_puts_a_floor_on_the_periapse_spin_at_any_pair_energy` (the `eps >= 0` branch, identity only)
and `nohit_puts_a_floor_on_the_periapse_spin_on_a_bound_pair` (the `eps < 0` branch, using the
conic fact `p >= q_p`).

Together Lemmas 4, 6 and 7 are (C): the two existential predicates `∃σ_0 SF(σ_0)` and
`∃d NOHIT(d)` are **equivalent**, with the per-pair, algebraic constants of section 1
(`σ_0 = sqrt(κ_min d)` one way; `d = min(rho/2, min_{pairs} d_star^{ij}(σ_0))` the other). The
only inputs are the periapse identity (Lemma 1), the compact-tail energy bound (Lemma 3), Lemma S'
(join J3), the elementary min-gap step (Lemma 7), and the conic fact (join J2). **No bound-pair
hypothesis, no Painlevé, no regularisation.**

## 5. Obstruction O1: bare existence is NOHIT

**Theorem A.** `J*(d) = { x : the orbit of x is defined for all t >= 0 and gap >= d along it }` is
forward invariant, contains every forward-invariant `J` with gaps `>= d`, and `x0 in J*(d)` iff
NOHIT(d)(x0).

*Proof.* The largest forward-invariant subset of the floored region. The program checks the set
identities exhaustively on `Z_3`, for all `27` self-maps and `8` safe sets
(`the_maximal_forward_invariant_floored_set_is_the_nohit_core`), and they hold on every state
space by the same induction. (The further fact that `J*` is closed in the level is Painlevé, join
J4; it is **not** used for the equivalence.) [] Program:
`a_forward_invariant_floored_set_exists_iff_the_orbit_is_hit_free`.

**Obstruction O1.** By Theorem A, "there is a forward-invariant floored `J` containing `x0`" and
"NOHIT(d)(x0)" are the **same predicate**, with no loose end and **no textbook join**. So the bare
demand "find `J`" is answered by `J*(d)`, and the real content is only the finite class in which
`J` is to be recognised (T3, open). Existence alone gives no explicit `f`.

## 6. Obstruction O2: no strict barrier (Lyapunov collapse)

**Theorem B' (Corollary B' of `m0-tail-spin-floor`).** Let `J` be compact, forward invariant, gaps
`>= d`, with microcanonical measure `mu(J) > 0` (join J1), and `B: J -> R` continuous with
`B(Phi_t x) <= B(x)`. Then `B(Phi_t x) = B(x)` for `mu`-almost every `x` and on the support of
`mu` on the invariant core: on positive measure `B` is a first integral.

*Proof.* `F = arctan` is bounded and strictly increasing, so `F(B) - F(B o Phi_t) >= 0` integrates
to `int_J F(B) - int_{Phi_t J} F(B) = 0` (the flow keeps `mu`, J1; `J` minus `Phi_t J` is null).
It vanishes a.e.; `F` injective gives `B o Phi_t = B` a.e., and a relatively open null set misses
the support. [] Program: `no_strict_barrier_exists_on_positive_measure`, whose finite counting form
`a_non_increasing_function_on_a_permutation_is_constant_on_each_cycle` is unconditional
(exhaustive over `5!` permutations and `3^5` maps `B`). **Obstruction O2:** an `f` of barrier or
ranking type, strictly falling along the flow on positive measure, cannot exist. The floor is not
certified by a funnel. This is the only place a textbook join (Liouville, J1) is still needed.

## 7. Obstruction O3: a continuous lower bound vanishes at accumulated hits

**Theorem E.** Let `X` be compact in the level, `g` the tail min-gap (`0` on `Hit`), and `f: X -> R`
continuous with `f <= g`. Then `f <= 0` on `closure(Hit)`; a safe start `z` (`g(z) > 0`) that is a
limit of hitting starts has `f(z) <= 0`.

*Proof.* On `Hit`, `f(x) <= g(x) = 0`; for `z = lim x_n` with `x_n in Hit`, continuity gives
`f(z) = lim f(x_n) <= 0`. [] This is **elementary**: it uses only continuity of `f` and that a hit
has gap zero. The first pass named a **regularisation** `sorry` here; it is **not needed**.
Program: `a_lower_bound_for_the_gap_is_nonpositive_where_hits_accumulate`, exact on `x_n = 2^-n`,
`f(x_n) = -x_n`. **Obstruction O3:** a continuous `f` is positive only off `closure(Hit)`.
Whether a given rational start is off it is hypothesis (W) of `m0-tail-spin-floor`, part of T3,
open.

## 8. The tidal-excursion step: retired from the equivalence, and no uniform bound

The first pass named `the_tidal_force_is_bounded_over_a_whole_excursion` as an unshown `sorry`,
needed to turn a per-encounter spin recurrence into an all-time floor. Two remarks resolve its
status here.

1. **It is not needed for the equivalence.** (C) takes the spin floor as a **hypothesis** at every
   periapse and derives NOHIT. It is a statement *about* the floor, not a way to *prove* the
   floor. The tidal-excursion step is needed only to prove `the_open_core` itself, so it belongs
   to that open step and to the separate H/core fleet, not to this lemma's claim.
2. **The step has no uniform per-excursion bound, so it does not make `the_open_core` easier.**
   The tidal acceleration is bounded by `8 G m_k/rho^2` (third body `> rho/2`), but the accumulated
   spin change over one excursion is bounded only by `q_max * (8 G m_k/rho^2) * T_e`, the lever arm
   times the bounded force times the duration. For a bound pair of semimajor axis `a` this is of
   order `a * a^{3/2} = a^{5/2}`, unbounded in `a`. Checked exactly (with `a = n^2`, `a^{5/2} =
   n^5`, strictly increasing): `no_uniform_per_excursion_tidal_bound`. So this scaling gives no
   easier route than the all-time floor.

**The fourth observation: a heuristic scaling remark, not a theorem (history, not state).** The
tidal rate is at most `16 a^2/R^3` per unit time (join J3-quoted). On a bounded tail `R <= R_max`
the accumulated drift over `N` encounters is `N * 16 a^2/R_max^3`, **linear in `N` and divergent**;
a growing tail `R_n = 2^n` is summable with partial sums below `16 a^2 (1/8)/(1 - 1/8)`. The
program checks only this arithmetic (`no_summable_tidal_drift_on_a_bounded_tail`, exact). The
inference drawn from it is a **heuristic scaling remark, not a proved theorem**: it says a naive
per-encounter error budget does not close on a bounded tail. It does **not** prove that no state
function `f` exists; it only suggests that the all-time spin floor behaves like a history
functional and that a certificate may need to carry the history (a finite description of the
invariant floored set, i.e. Theorem A's class). The impossibility results that *are* proved are
O1–O3 (sections 5–7); this section adds evidence, not a fourth theorem.

## 9. Verdict

* **M0 admission = NOHIT on the tail.** The equivalence (C) is proved, **with no bound-pair
  hypothesis**: `∃σ_0 SF(σ_0) ⟺ ∃d NOHIT(d)`. The spin-floor ⇒ gap-floor direction uses the
  compact-tail energy bound (Lemma 3) and needs no conic input; the converse uses the periapse
  identity and the conic fact (Lemma 5).
* **No explicit computable `f` survives**, in three proved senses plus one heuristic indication:
  (O1) existence alone is the predicate, so only a described class is content; (O2) no strict
  barrier exists on positive measure; (O3) any continuous lower bound vanishes on `closure(Hit)`.
  Section 8 adds a heuristic indication, not a proof, that no state function suffices: the tidal
  drift on a bounded tail has no summable per-encounter bound. So the request "give a computable
  `f` of exact data" is ill-posed for the state-function reading, and for the history reading is
  exactly the open tail question.
* **The residual is unchanged:** NOHIT on the compact tail (`the_open_core`), which is statement P
  / `spin_floor_for_all_time` of `CORE-c5-s2tail`. The parent consequence is recorded: M0 cannot
  close by a robust or continuous certificate; it closes only by a finite description of the
  invariant floored set (T3), which is open.

No theorem was weakened, no bound widened, no case dropped. A refutation of NOHIT is not claimed;
an impossibility of one natural certificate class is proved.

## 10. What the program shows, and the sorries

`uv run chemlean three_bodies/leaves/b4-a-admission-tail-spin-floor.chem.py` runs **17 theorems**,
resting 3 on `sorry` and 8 on `assumptions`. Shown by exact algebra (`given`/`show`), exact finite
check, or exact arithmetic:

* `the_periapse_spin_energy_identity_holds` — exact algebra (Lemma 1).
* `the_pair_energy_is_at_most_the_outer_potential_over_the_reduced_mass`,
  `the_pair_energy_is_below_the_compact_tail_energy_bound` — exact algebra (Lemma 3, the
  cancellation and the constant `A`).
* `a_spin_floor_gives_the_gap_floor_from_the_energy_bound`,
  `the_gap_floor_is_the_positive_root_of_the_threshold_quadratic` — exact algebra (Lemma 4).
* `the_bound_periapse_semilatus_rectum_clears_the_periapse`,
  `nohit_puts_a_floor_on_the_periapse_spin_on_a_bound_pair`,
  `nohit_puts_a_floor_on_the_periapse_spin_at_any_pair_energy` — exact algebra (Lemmas 5, 6).
* `the_maximal_forward_invariant_floored_set_is_the_nohit_core`,
  `a_forward_invariant_floored_set_exists_iff_the_orbit_is_hit_free` — exhaustive over `27` maps
  and `8` safe sets (O1, Theorem A).
* `a_non_increasing_function_on_a_permutation_is_constant_on_each_cycle` — `5!` permutations,
  `3^5` maps (O2 finite form).
* `a_lower_bound_for_the_gap_is_nonpositive_where_hits_accumulate` — exact arithmetic (O3).
* `no_summable_tidal_drift_on_a_bounded_tail`, `no_uniform_per_excursion_tidal_bound` — exact
  arithmetic (section 8).

The `assumptions` are the `given` hypotheses of the algebra lemmas: the physical hypotheses of each
step (`q_p > 0`, `E`-driven `eps <= A`, the conic parametrisation, `|s| >= σ_0`). The chain
discharges them: `eps <= A` is supplied by Lemma 3, `q_p >= d` by NOHIT, and so on. They are the
side conditions, not new assumptions about the dynamics.

**Two** named `sorry`s, both listed by `--sorries`, neither hidden:

1. `liouville_measure_is_invariant` (join J1) — used only by obstruction O2
   (`no_strict_barrier_exists_on_positive_measure` waits for it).
2. `the_open_core` — the all-time periapse spin floor = NOHIT on the tail. Open.

The first pass had six `sorry`s. Only one of them survives unchanged
(`liouville_measure_is_invariant`, used by O2); the open core that was
`the_tail_spin_floor_is_exactly_the_nohit_statement` is renamed `the_open_core`, its equivalence
half now proved (Lemmas 4 and 6), its NOHIT content still open. The other four are retired:
`the_pair_energy_is_nonpositive_on_the_tail` (Lemma 3's energy bound replaces it),
`the_tidal_force_is_bounded_over_a_whole_excursion` (not needed for the equivalence, and no uniform
bound, section 8), `min_gap_is_continuous_through_collision` (not needed for O3), and
`only_collisions_stop_the_flow` (Painlevé, not needed for the equivalence). The program is exact;
no float is used.
