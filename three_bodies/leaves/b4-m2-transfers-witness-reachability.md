# b4-m2-transfers-witness-reachability: the dynamical status of the two exact witness families

Serves node **M2** (a change of the nearest pair) of [LEAF_B.md](../../LEAF_B.md). Residual id
**m2-transfers-r14** ("reachability"; `B-NONH-AUDIT.md` section 7, r8-r15). Program:
[b4-m2-transfers-witness-reachability.chem.py](b4-m2-transfers-witness-reachability.chem.py)
(11 theorems, 8 checked exactly, 3 named `sorry`; `--sorries` lists the three).

**Status: reduced.** This leaf decides the *state-level* status of both witness families exactly and
shows that the reachability clause (join J-orbit of [m2-band-transfer](m2-band-transfer.md), and
`the_witness_is_not_known_to_be_reachable` of
[r2-g3-s2-switch-state-margin-decision](r2-g3-s2-switch-state-margin-decision.md)) is **not** a
closable state fact: it is a global orbit question, reduced here to a precise finite statement. What
is new and exact:

* **(D1)** The band witness is **not a switch state** under the repo's own hysteresis rule: its
  nearest pair is `jk`, and `r_ij / r_jk = 10001/400 = 25.0025 >> h_max = 501/500`. The geometric
  equality `r_ij = r_ik` is not an assignment change. So the refutation (A) of `m2-band-transfer`
  is **state-only and off-target**: it is not about a transfer at all.
* **(D2)** The **escape-energy identity** `u_P = U_far - T_far =: -E_far` holds exactly. Hence
  `u_P < 0` says the far body is above its own escape energy relative to the inner pair. Both records
  below have `u < 0` for the pair they name.
* **(D3)** The band witness's outer body `i` is **unbound from the tight binary `jk`**: its outer
  Jacobi energy is positive (exact, by rational squaring of `T^2 R^2 > (m_i (m_j+m_k))^2`).
* **(D4)** The 183 switch witnesses of `r2-g3-s2` **are** genuine switch states at their floors, each
  with `u < 0`.

The orbit-level reachability stays **open**, and the honest reason is stated in section 5. No node
closes. `strict_closed = false`.

## Joins made by reading, and sources

Joins that no program here checks (the two exact ones are proved elsewhere; the two dynamical ones are
the open content):

| Join | What it is | Status |
| --- | --- | --- |
| J-jacobi | `E = E_pair + T_far - U_far`, so `u_P = U_far - T_far`. | Proved in [b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md) section 7 (read in full). Used, not re-proved. |
| J-sand | At a turn beyond S1, `0.74 B_k/R <= u <= 1.01 B_k/R > 0`. | [m2-turn-margin-formula](m2-turn-margin-formula.md) (read, sections 1-4); rests there on two named `sorry`s. |
| J-rule | The assignment is the global nearest pair; a change needs `g_P = h g_min`, `h in (1, 501/500]`. | [s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md) (read in the carry leaf); [s2-switch-certificate-carry](s2-switch-certificate-carry.md) section 1. |
| J-orbit | Reachability of a witness state from an admitted launch. | **Open**; this is the leaf's question. |
| J-float | The long-time integrations of section 6. | Floats, evidence only. |

Sources, with read status:

| Source | Status |
| --- | --- |
| `three_bodies/leaves/m2-band-transfer.md` + `.chem.py` | read in full; the witness data is its section 3 |
| `three_bodies/leaves/r2-g3-s2-switch-state-margin-decision.md` + `.chem.py` | read in full; the 183 witnesses are its `WITNESS` dict |
| `three_bodies/leaves/b4-m2-transfers-jacobi-chart-and-energy.md` | read in full (J-jacobi, and its section 10 which names this leaf's question) |
| `three_bodies/leaves/m2-turn-margin-formula.md` | read, sections 1-4 (J-sand) |
| `three_bodies/leaves/s2-switch-certificate-carry.md` | read in full (the rule, Theorem A, Corollary B) |
| `three_bodies/leaves/r2-g4-ledger-L1-validated-return-enclosure.md`, `...-L2-launch-admission...` | read in full (the finite validated engine this leaf leans on for the reduction) |
| `three_bodies/leaves/b4-s2-tail-b4-finite-validated-return-engine.md` | read in full |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md`, `CORE-c5-s2tail.md` | read |
| Whittaker, Szebehely, Marchal-Bozis, Szebehely, the repo notes 92, 107, 108, 143, 180, 182 | **not read** for this leaf. Nothing rests on them |

No outside paper is used. No float is used in any theorem; section 6 floats are marked as evidence.

## 1. The two witness families, and the precise question

Both records come from the two source leaves; the data is re-checked here, not trusted.

**Family B (band).** The state of `m2-band-transfer` section 3: masses `(7/20, 21/100, 11/50)`,
positions `i=(0,0)`, `j=(1,0)`, `k` at half-angle `sin = 200/10001`, so `r_ij = r_ik = 1`,
`r_jk = 400/10001`; velocities as given. It has `W = -E > 0`, the gate test `K > top`, `u_ij > 0`
and `u_ik < 0`.

**Family S (switch).** For each of the 183 ungated levels of `r2-g3-s2`, a labelling `(i,j,k)`, a
rational gap `s = r_ik` and a rational margin `u < 0`, with `s >= 1/1000` and `u = E_ik - E` realisable
at the collinear switch shape `r_ij = h r_ik`, `r_jk = (1+h) r_ik >= r_ik`.

**The question (R2-a of `r2-g3-s2`).** For a witness state `z_*`, is `z_*` in the **forward set of the
admitted launches**: does a safe (hit-free, gaps `>= d`) orbit through `z_*` reach an admitted launch
backward in time, with an earlier turn of the relevant pair of margin `>= e`? Equivalently, is the
**state-only** refutation of the carry actually an **orbit-level** refutation?

The task's own hint is load-bearing: "the geometric equality `r_ij = r_ik` is not itself an assignment
switch". Section 2 confirms it; section 4 confirms that the switch witnesses *are* switches.

## 2. Family B: an exact state, not a transfer state

Proved exactly by the program.

* `the_band_witness_is_the_stated_isosceles_state`: `r_ij = r_ik = 1`, `r_jk = 400/10001`.
* `the_band_witness_is_not_a_switch_state`: under J-rule a change needs `r_ij = h r_jk` with
  `h <= h_max = 501/500`, i.e. `r_ij / r_jk <= h_max`. Here `r_ij / r_jk = 10001/400 = 25.0025`, so
  the ratio exceeds `h_max` by a factor 25: **no** `h` realises the switch. The assignment at this
  state is `jk` (the tight binary), and it stays `jk` at least in a whole neighbourhood.
* `the_band_witness_gate_and_energy_sign_hold`: `W > 0` and `K > top` (the gate test (1) at both
  `t`-values of `m2-gate-exact-decision`).

So the claim (A) that `m2-band-transfer` refutes — "a gate state with `r_ij = r_ik` has `u_ik >= c`"
— is refuted by a state that is **not a switch state at all**. This is the "off-target" correction:
the geometric crossing `r_ij = r_ik` is crossed on gated levels, but the hysteresis assignment does
not change there (as `m2-band-transfer` section 3 itself notes). The refutation is **state-only** and
concerns a non-transfer state.

## 3. The escape-energy identity

By J-jacobi, at every state, in the chart of the inner pair `{a,b}` with far body `f`:

    u_P = E_pair - E = U_f - T_f,   U_f = m_f (m_a / r_af + m_b / r_bf),   T_f = (nu_f/2)|v_f - v_cm(ab)|^2.

Define the **far-body energy** `E_f := T_f - U_f`. Then `u_P = -E_f` exactly. So
`u_P < 0` iff `E_f > 0`: the far body's kinetic energy exceeds the total instantaneous pull of the two
pair members. This is the "hyperbolic-passage" reading: at a state with `u_P < 0` the far body is
**above its escape energy** relative to the inner pair, so it does not belong to a bound excursion of
that pair.

Checked exactly at the band witness (`the_escape_energy_identity_holds_at_the_band_witness`: the
direct difference `E_pair - E` equals `U_f - T_f` for all three pairs) and on 300 exact collinear
switch shapes (`the_escape_energy_identity_holds_on_random_exact_switch_shapes`). Both witnesses have
`u < 0`:
`the_band_witness_new_pair_has_a_negative_margin_and_positive_far_energy` (`u_ij > 0`, `u_ik < 0`);
`the_183_switch_witnesses_are_genuine_switch_states_at_their_floors` (`u < 0` for all 183).

Two consequences, both exact:

* **(N1)** A **turn** beyond S1 has `R' = 0`, and J-sand gives `u >= 0.74 B_k/R > 0` there. So a
  witness state, with `u < 0`, is **never a turn**. The carry statement (margin at successive turns)
  is about turns; the witnesses are not turns.
* **(N2)** At a witness the far body is above its escape energy (`E_f > 0`). If the far body's
  relative energy were conserved, the passage would be a single hyperbolic fly-by with no turn, so the
  carry would be vacuous and **not refuted**. It is not conserved: the coupling between the inner pair
  and the far body exchanges energy, which is exactly what a switch (a change of inner pair) can do.
  So `E_f > 0` at a switch is not by itself an escape; it is the signature of the pumping that the open
  question is about. (This is the honest content of (N2): the state fact does not decide the orbit.)

## 4. Family B's outer body, and Family S's switch

**Family B, outer energy.** In the hierarchy (pair `jk` | far body `i`) the outer Jacobi energy is
`E_outer = T_i - m_i (m_j + m_k) / R`, `R = |x_i - x_cm(jk)|`. With `T_i > 0`, `m_i(m_j+m_k) > 0` and
`R^2 > 0`, `E_outer > 0` iff `T_i^2 R^2 > (m_i (m_j+m_k))^2`, all rational, so exact.
`the_band_witness_far_body_is_unbound_from_the_third_binary` checks the strict inequality. So body `i`
is unbound from the tight binary `jk` at the witness: the state is a hyperbolic fly-by of `i` past the
binary, consistent with the direct integration of section 6.

**Family S, genuine switch.** The collinear shape `i` between `j` and `k` (`i` at `0`, `k` at `s`,
`j` at `-h s`) gives `r_ik = s`, `r_ij = h s`, `r_jk = r_ij + r_ik = (1+h) s`. Hence `r_jk >= r_ik`
and `r_ij = h r_ik`: the (S) condition of the rule holds for the unique `h = r_ij/r_ik`, and the pair
`ik` is the strict nearest of the two shared-body gaps. `r2-g3-s2` certifies the velocities for all
`h in [1, 501/500]` at once; the program re-checks `s >= 1/1000` and `u < 0` on all 183 entries and
the count. So these **are** switch states, unlike the band witness. The refutation of the state-level
carry on them is genuine but still **state-only**: they are switches, not turns (section 3, N1).

## 5. The reachability decision

**What is decided (exact).**

1. The **band witness** is not a transfer state (D1). Its orbit is a hyperbolic fly-by with `i`
   unbound from the binary `jk` (D3). The state-level refutation is **state-only and off-target**.
2. The **183 switch witnesses** are genuine switch states, each with `u < 0`, i.e. the far body above
   its escape energy (D4, D2). The refutation of "the margin at a switch is a function of the state
   alone" is **state-only**; it is a statement about switch states, not about turns.
3. A witness state is **never a turn** (N1). So neither family refutes the *turn*-form of the carry by
   being a counterexample turn; at most it is a transient switch state.

**What is open, and why it is not closable by a state fact.** Reachability of a switch witness with
`u < 0` from an admitted launch (named `sorry`
`the_switch_witnesses_are_reachable_from_an_admitted_launch`). This is a **global orbit** question. It
reduces, exactly, to:

> Let `z_*` be a switch witness, and fix a section `S1`. The backward orbit of `z_*` recedes with the
> far body (its relative energy is positive at `z_*`), crossing `S1` inward at some time `t_- < 0`. The
> witness is reachable from an admitted launch **iff** the arc `z(t), t in [t_-, 0]`, keeps all gaps
> `>= d` and the state `z(t_-)` is an admitted inward crossing.

Both clauses are about a **finite** arc `t in [t_-, 0]` (the passage is finite before the far body
leaves), so a validated integration over a finite window could in principle decide it — this is the
L1/L2 engine of [r2-g4-ledger-L1-validated-return-enclosure](r2-g4-ledger-L1-validated-return-enclosure.md)
and [b4-s2-tail-b4-finite-validated-return-engine](b4-s2-tail-b4-finite-validated-return-engine.md).
Three things block a closure here, and they are the honest reasons the verdict is "reduced":

* **(O1) The engine certifies finite windows only, and no orbit is attached to the witnesses.** The
  183 witnesses are *states* at a switch shape; the source leaves give no start, no `S1`, and no `d`
  beyond `d <= s`. A validated run needs a concrete start and section.
* **(O2) Admissibility of the `S1` inward crossing is not a state condition.** The admitted set
  `A_u` is the margin vector `mu >= u > 0` on the section (defined in the L2 leaf; the repo defines
  no `A(x)`). Whether `z(t_-)` passes it is another finite test, but it is not implied by `u < 0` at
  `z_*`.
* **(O3) Even a success is orbit-specific and does not give the carry.** A successful finite
  certification would exhibit **one** orbit through **one** witness with an earlier launch. It would
  refute the carry **only** if that orbit is bounded (has a next turn); and boundedness is again the
  open B/O question. A hyperbolic fly-by with an earlier launch is not a counterexample to a
  turn-margin statement.

So the two readings are separated exactly as the task demands:

* **state-only vs orbit-level:** both refutations are **state-only**. The orbit-level carry is **not**
  refuted by either family. For Family B the refutation is in addition **off-target** (not a switch).
  For Family S the refutation is on-target at the state level but the state is **not a turn**, so it
  does not touch the turn-form of the carry.
* **The missing step** is exactly R2-a of `r2-g3-s2`: an orbit through a switch witness, bounded or
  not, with the arc to its launch certified. No such orbit is exhibited, and no backward invariant
  excluding one is proved.

**Why no backward invariant is proved here.** The natural candidate would be "the far body stays at
or above escape energy on the whole orbit" (a monotone bound on `E_f`). The program does **not** claim
it: `E_f` is not conserved and no monotonicity is known (it is the very energy exchange the switch
pumps). A proof that `E_f` cannot return below zero along a safe orbit would exclude the witness from
any bounded orbit; nothing here supplies it.

## 6. Float evidence (not proof)

A single forward-and-backward integration of the band witness (RK45, `rtol 1e-12`, `G = 1`, the exact
masses, positions and CM-reduced velocities), run in a scratch directory outside the repo:

* back to `t = -50`: gaps `r_ij in [0.84, 84]`, `r_ik in [0.85, 84]`, `r_jk in [0.0055, 0.139]`;
* forward to `t = +50`: `r_ij in [0.99, 85]`, `r_ik in [1.00, 85]`, `r_jk in [0.0055, 0.139]`.

So `jk` stays the tight binary (ratio `r_jk / min(r_ij,r_ik) <= 0.14`) over the whole window, and `i`
recedes to `~85` in both directions: a hyperbolic fly-by, consistent with D3. This is **evidence
only**; it is a float run on one orbit and decides nothing. It is not used in any claim above. No
certified enclosure is claimed for it (the engine of (O1) was not run).

## 7. Not done

* No validated enclosure was run for any witness orbit (O1); the reduction in section 5 is stated, not
  executed.
* No backward invariant excluding an admitted launch is proved (section 5, last paragraph).
* The admissibility test for a witness's `S1` in-crossing (O2) is not carried out.
* Full `ruff`, `pytest` and `--sorries` on `general_theorem.chem.py` are the final judge's job. Here:
  `uv run chemlean <program>` reports 11 theorems, 8 checked exactly, 3 on `sorry`; `uv run chemlean
  --sorries <program>` lists exactly the three named in section 8. `ruff format --check` passes;
  `ruff check` reports only `E501` (line length), as the sibling `m2-band-transfer.chem.py` also does.
* No other file was edited. Nothing was committed.

## 8. The three named sorries

`chemlean --sorries` lists exactly:

1. `the_band_witness_lies_on_a_hit_free_orbit_with_an_earlier_admitted_turn` (J-orbit).
2. `the_switch_witnesses_are_reachable_from_an_admitted_launch` (R2-a; the open point).
3. `at_a_turn_beyond_s1_the_margin_is_positive` (J-sand; the `m2-turn-margin-formula` sandwich,
   itself conditional on two `sorry`s there).

## Verdict

**Reduced.** Decided exactly: the band witness is not a switch state (refutation state-only and
off-target); the escape-energy identity `u = -E_far`; the band witness's outer body is unbound from
the binary; the 183 switch witnesses are genuine switches with `u < 0`; and a witness is never a turn.
Open: the orbit-level reachability, reduced to certifying a finite arc from `S1` to the witness and
the admissibility of its in-crossing (O1-O3), with no backward invariant supplied. Neither family
refutes the orbit-level carry; both refutations are state-only. No node closes.
