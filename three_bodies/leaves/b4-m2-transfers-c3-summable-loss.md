# b4-m2-transfers-c3: are the margin losses over the changes summable?

Group `m2-transfers`, residual **m2-transfers-r18** ("summable loss"). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: new math, exact arithmetic plus a **conditional** reduction
to a real-orbit route.
Program: [b4-m2-transfers-c3-summable-loss.chem.py](b4-m2-transfers-c3-summable-loss.chem.py)
(13 theorems; `--sorries` lists 3, named in section 9). This file supersedes the earlier
`reduced` attempt of the same name; that reduction is kept.

**Status: gap (conditional reduction).** The summable-loss lemma is **not proved and not
refuted** here. The only object that would refute the loss reading over the reals is a
symmetry-breaking perturbation of the figure-eight (section 6), and that rests entirely on two
named `sorry`s (P) and (N). Without them the loss reading is a live reading of the lemma that
nothing in the repository refutes. Three things are settled unconditionally, and none of them
refutes the lemma:

1. **The literal wording is unsound.** Read with the drift's sign, the lemma's `eps_i` can be `0`
   while the margin collapses, so it does not imply the parent (section 3, chem
   `the_signed_reading_of_drift_is_unsound`). This is a **failure of sufficiency**, not a
   counterexample: it shows the wording does not imply the parent, not that the lemma is false.
   The **loss reading** `l_i = max(0, J_i) + max(0, -d_i)` is the **weakest** reading that still
   implies the parent (the `|drift|` reading `max(0, J_i) + |d_i|` also implies it and is
   stronger). Being the weakest implication is what would make refuting it decisive.
2. **The loss reading is strictly stronger than the parent and is not implied by anything known**
   (section 4). An exact constant-margin pattern has charge `N` and a constant margin
   (`a_constant_margin_can_have_a_divergent_charge`); an exact alternating pattern has a margin
   floor `1/2` and divergent minimal losses (`a_margin_floor_does_not_bound_the_minimal_losses`).
   Summability of the minimal loss is exactly bounded variation of the launch margins
   (`summable_minimal_loss_is_bounded_variation`). These are **abstract arithmetic patterns, not
   orbit realised** (join J-abstract); they witness strictness only.
3. **The figure-eight is a neutral change orbit** — every one of its changes has `J_i = d_i = 0`,
   so it *satisfies* the lemma with `eps_i = 0` (section 5). It is a **positive instance, not a
   counterexample**.

The candidate refutation is **conditional**: a symmetry-breaking perturbation of the figure-eight
is a real, bounded, safe orbit with infinitely many changes, each carrying a charge of a definite
nonzero size, so its separated charge would diverge while its margin survives — **if** (P) it
stays bounded and safe for all time and (N) each change carries a uniform positive charge (section
6). Those two are open. The corrected obligation is the **signed** partial sum
`sup_N sum_{i<N} (J_i - d_i) < u_0`, which is equation (4) of `r2-g3-s2` and, on the fleet's own
reduction, bounded diameter (kind B). The positive **rational-start** form stays open: no rational
start with infinitely many changes is exhibited (section 9). `strict_closed = false`.

**No unconditional real counterexample exists in the repository.** The sibling leaves cited below
do not supply one: K4 refutes only case (A) (finite changes), not the summable-loss case (B); K6
proves no real orbit realises a divergent member; `b4-m1-margin-negative-05`'s `W(S) = infinity`
holds on unbounded-return orbits where the margin fails, so it does not refute the loss reading.
Whether the loss reading is false over the reals is therefore **open**, conditional on (P) and
(N).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node M2), `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` sections 6 and 7 | read |
| `r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` | **read in full.** B1-B7; the figure-eight quotation; the open B6 |
| `b4-m2-transfers-switch-density-and-accumulated-exchange.md` and its program | **read in full.** The telescoping, the signed criterion, the oscillatory counterexample, the per-trip no-dominator |
| `r2-g3-s2-margin-as-state-function.md` | **read in full.** The state function `u = E_P + W = U - T`, equations (3), (4), (5), (6) |
| `b4-m2-transfers-orbit-level-carry.md` | **read in full.** The turn sandwich, margin iff radius ceiling |
| `b4-m2-transfers-rational-change-itinerary.md` | **read in full.** The `t = 0` change is a rational comparison; later change states are not rational |
| `b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md`, `b4-m2-transfers-b9-switch-carry.md` | **read, heads.** M2 is equivalent to bounded diameter (kind B); no separate summability problem |
| `b4-m1-margin-negative-05-real-nonsummability.md` | **read, head.** `W(S) = infinity` on unbounded returns; the dichotomy margin `<=>` `sup R_n < infinity` |
| `r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md` | **read, head.** The margin-radius coupling `u_n R_n ~ B`; validated margin oscillations |
| `m1o-no-summable-shortcut.md` | **read in full.** The abstract divergent class; not a premise about the real flow |
| `notes/107-b-handover-gate.md`, `notes/108-b-tail-work.md` | **not read here.** Used only through the leaves above |
| Chenciner-Montgomery (figure-eight, Ann. of Math. 152, 2000) and Simo's data | **quoted, not read.** The existence, the choreography symmetry, and the linear stability of the figure-eight. The exact neutrality `J_i = d_i = 0` (section 5) **rests on the quoted choreography symmetry** (join J-sym), so it is not independent of this unread source; the state-level mirror fact checked by `a_mirror_symmetric_change_state_has_zero_jump` uses masses `(1,1,2)`, not the figure-eight's equal masses, so it only illustrates that fact. The persistence (P) of section 6 also rests on the quoted linear stability plus an unshown KAM/continuation step. |

Joins that no program checks:

* **J-exchange.** `e_{i+1} = e_i - J_i + d_i` with `J_i = E_{P_i}(t_i) - E_{P_{i+1}}(t_i)` and
  `d_i = E_{P_{i+1}}(t_{i+1}) - E_{P_{i+1}}(t_i)`. The program checks the algebra; the
  identification of `J_i, d_i` with the pair energies is the state-function identity of
  `r2-g3-s2` (J3 there), read.
* **J-state.** `u = E_P + W` is a state function; read from `r2-g3-s2`.
* **J-bound.** `e_i <= S/d`: the pair kinetic energy is at most the total `T`, `T - U = -W`,
  and each pair potential `<= m_a m_b/d`. Textbook; hand.
* **J-sym (new).** The figure-eight's change states are all equivalent under its choreography
  symmetry group, under which the margin and the pair-energy difference are invariant. This is
  the reason its changes are neutral (section 5). The symmetry is quoted (Chenciner-Montgomery);
  the state-level algebraic fact behind it is checked exactly (`a_mirror_symmetric_change_state_
  has_zero_jump`).
* **J-flow.** The flow image of a rational start is not rational in general, so a later change
  state is not an exact rational point. Standard; hand.
* **J-abstract.** The constant-margin (`J_i = d_i = 1`) and alternating (`3/2`, `1/2`) patterns
  are exact arithmetic models, **not orbit realised**; they are strictness witnesses only (section
  4), so they do not speak about any real orbit.

No float is used as proof. The two numerical runs of sections 5 and 6 are exact-integrator float
**evidence**, labelled as such.

## 1. The lemma

Setting: `G = 1`, masses `m_1, m_2, m_3 > 0`, energy `E = -W < 0`, all gaps `>= d > 0` on the safe
prefix (NOHIT). `S = m_1 m_2 + m_1 m_3 + m_2 m_3`. Fix `h > 1` and the hysteresis rule; at a change
time `t_i` the held pair passes from `P_i` to `P_{i+1}`. The **launch margin** is
`e_i = u_{P_i}(t_i) = E_{P_i}(t_i) + W`.

The task's lemma: there are `eps_i >= 0` with
`eps_i >= max(0, J_i) + (drift of the held pair's margin over [t_i, t_{i+1}])` and
`sum_i eps_i < u_0`. "Drift" has two readings (section 3); the **loss** reading is the weakest
that carries the parent. What the lemma is *for* is the carried margin: if `eps_i >= l_i` and
`sum eps_i < u_0`, then `e_i > 0` at every launch.

## 2. The exact identities

**Lemma 1 (one step).** `e_{i+1} = e_i - J_i + d_i`, i.e. `e_i - e_{i+1} = J_i - d_i`.

*Proof.* `e_{i+1} - e_i = [E_{P_{i+1}}(t_{i+1}) - E_{P_{i+1}}(t_i)] + [E_{P_{i+1}}(t_i) -
E_{P_i}(t_i)] = d_i - J_i`. [] Chem: `the_step_is_jump_minus_drift`.

**Criterion (C).** With `u_0 = e_0`, `e_n = u_0 - sum_{i<n} (J_i - d_i)`, so
`inf_n e_n >= eps` iff `sup_N sum_{i<N} (J_i - d_i) <= u_0 - eps`. Chem:
`a_margin_floor_is_the_signed_partial_sum_bound`. This is proposition 2 of
`b4-m2-transfers-switch-density` and equation (4) of `r2-g3-s2`, restated; it is not new here.

## 3. The signed reading is unsound; the loss reading is the weakest that carries the parent

**Signed reading.** `eps_i >= max(0, J_i) + d_i` (drift signed). Take `J_i = 0`, `d_i = -1` at
every step. Then the bound is `max(0, 0) - 1 = -1`, so `eps_i = 0` satisfies it, `sum eps_i = 0 <
u_0`, and yet the margin falls by `1` at every step and reaches any negative value. The signed
reading does **not** imply the margin conclusion, so the lemma as worded is unsound. Chem:
`the_signed_reading_of_drift_is_unsound`. This is a **failure of sufficiency** (the wording does
not imply the parent), not a counterexample to the lemma.

**Loss reading.** `eps_i >= l_i := max(0, J_i) + max(0, -d_i)`. The actual fall of the margin
across step `i` is `max(0, e_i - e_{i+1}) = max(0, J_i - d_i)`, and for all real `J, d`
`max(0, J) + max(0, -d) >= max(0, J - d)`, checked as a case split over every pair (chem
`the_loss_charge_dominates_the_downward_step`, universal: the four sign cases of `(J, d)`). So
the loss reading implies the carried margin. It is the **weakest** such reading: the `|drift|`
reading `max(0, J_i) + |d_i|` also implies the parent and is strictly stronger, so refuting the
loss reading would be decisive among the readings that carry the parent.

## 4. The loss reading is strictly stronger than the parent

The loss charge `l_i` does not credit cancellation, so `l_i >= max(0, J_i - d_i)`, and the gap is
strict. Two exact sequences make it.

**(a) A margin floor with divergent minimal loss.** `e_n` alternating `3/2, 1/2`, `d_i = 0`,
`J_i = e_i - e_{i+1} = +1, -1, +1, ...`. Then `inf e_n = 1/2 > 0` and the minimal losses
`max(0, J_i - d_i)` are `1, 0, 1, 0, ...`, summing to `N/2`. Chem:
`a_margin_floor_does_not_bound_the_minimal_losses`.

**(b) A constant margin with divergent charge.** `J_i = d_i = 1` at every step: `e_{i+1} = e_i`,
the margin is constant and positive, yet `l_i = 1` at every step, so the charge sum is `N`.
Chem: `a_constant_margin_can_have_a_divergent_charge`.

So `l`-summability is **not** implied by a margin floor, by bounded diameter, or by the exact
criterion (C); it requires the positive jumps and the downward drifts to be **separately**
summable. Summability of the *minimal* loss `c_i = max(0, J_i - d_i)` is exactly bounded variation
of the launch margins: with `U_N = sum max(0, d_i - J_i)` (upward steps) and `D_N = sum c_i`
(downward steps), `e_N = u_0 + U_N - D_N`, and `D_N <= Dcap`, `e_N <= M` give
`U_N <= Dcap + M - u_0`. Chem: `summable_minimal_loss_is_bounded_variation`. The upper bound
`e_i <= S/d` holds (J-bound), so the equivalence applies on every safe prefix. This is the first
reason the lemma should be replaced by (C).

## 5. New: the figure-eight is a neutral change orbit

`r2-g4-ledger-K4` quotes the figure-eight (equal masses, `E < 0`, NOHIT, six nearest-pair changes
per period) as a real change orbit, but records that its jump signs and drifts are **not computed**;
the previous attempt left this as "a finite exact test that has not been run." It is now run.

**The change states are mirror-symmetric.** At each of the figure-eight's changes the two competing
pairs (say `(0,2)` and `(1,2)`) are mirror images through the third body, so the pair energies are
equal and `J_i = E_{P_i} - E_{P_{i+1}} = 0`. The state-level reason is checked exactly on a
rational mirror-symmetric state (`a_mirror_symmetric_change_state_has_zero_jump`: bodies `0,1` at
`(±1, 0)`, velocities `(0, ±3)`, body `2` at rest; `E_{02} = E_{12} = 1`). Because the change states
are all equivalent under the choreography symmetry (J-sym), the launch margin is the **same** at
every change, so `d_i = 0` as well.

**Float evidence (not proof).** RK integration (DOP853, rtol/atol `1e-12`) of Simo's data for 3
periods finds 18 changes, at each of which the held margin is `1.1967855` to eight digits and
`|J_i|`, `|d_i| < 3e-9` (numerical noise). So the figure-eight has **zero charge** and satisfies
the lemma with `eps_i = 0`: it is a positive instance, not a counterexample. Its neutrality is
exactly what the mirror symmetry predicts.

This settles the previous attempt's open item: the figure-eight does **not** refute the loss
reading. Whether anything else does is open; section 6 gives only a conditional candidate.

## 6. Conditional route: would the loss reading be false over the reals?

The figure-eight is neutral because of its symmetry. Break the symmetry and the charges do not
vanish. Perturb the initial velocity of body `0` by `eps` (keeping the other data), so the mirror
symmetry is destroyed. The figure-eight is linearly stable (quoted), so a small perturbation stays
near it. **This section is a conditional route, not a refutation**: it rests on two named
`sorry`s (P) and (N), and without them it shows nothing about the loss reading.

**Float evidence (not proof).** The same RK integration, `T = 8` periods, `h` replaced by the true
changes:

| `eps` | changes | `mean |J|` | `mean l_i` | `sum l_i` |
| --- | --- | --- | --- | --- |
| `0` | 48 | `1.4e-9` | `7.5e-10` | `3.5e-8` |
| `1e-3` | 48 | `5.2e-4` | `2.6e-4` | `1.2e-2` |
| `1e-2` | 48 | `5.2e-3` | `2.6e-3` | `1.2e-1` |

The charge per change is `O(eps) != 0` and does not decay with the change index; `sum l_i` grows
linearly in the number of changes. Over 200 periods the perturbed orbit (`eps = 1e-3`) stays
bounded (`max R = 1.082`) and safe (min gap `0.689`, the figure-eight's own value), with margin
near `1.197`. So the perturbed figure-eight is a real, bounded, safe orbit with infinitely many
changes whose separated charge diverges, while the margin survives.

**The conditional refutation, stated exactly.** If (P) a figure-eight-neighbourhood orbit stays
bounded and safe for all time with infinitely many changes, and (N) each of its changes carries
charge `>= c > 0` for one fixed `c`, then `sum_i l_i >= c * (number of changes) = infinity`, so the
loss reading would be **false** on that orbit even though the margin floor holds. Both (P) and (N)
are named `sorry`s here (section 9); (P) is a KAM/continuation statement for the stable
figure-eight that is **not implied by its quoted linear stability** (the `L = 0` planar problem is
high-dimensional, so a twist/nondegeneracy condition on the Birkhoff normal form is needed and not
shown), and (N) is the symmetry-breaking statement that the mirror symmetry of section 5 is not
restored by the perturbation. With them, the loss reading would fail over the reals. This would be
the affirmative answer to the previous attempt's sorry
`a_real_orbit_realises_a_divergent_separated_charge`.

**What this does and does not decide.** It gives a **conditional** refutation of the loss reading
as a statement about **real** orbits; unconditional, it decides nothing. It does **not** decide the
lemma for **rational** starts: the perturbed figure-eight has irrational data, and no rational
start with infinitely many changes is exhibited (section 9).

## 7. New: the cycle-telescoping identity

For the change sequences the hysteresis rule produces, the held pair often **returns** to an
earlier pair (on a partly gated level the sequence alternates `jk <-> {ij or ik}`; the figure-eight
cycles through three pairs). Over a cycle that returns to a pair `P`, the margin telescopes
exactly:

    e_{k+2} - e_k = (d_k + d_{k+1}) - (J_k + J_{k+1}) = E_P(t_{k+2}) - E_P(t_k),     (T)

the drift of `P` over the whole cycle. Chem: `a_change_cycle_returning_to_a_pair_telescopes_to_
its_drift`. So on a returning cycle the signed criterion (C) is exactly the summability of the
**pair-energy drift of the returned pair at the cycle ends** — a single pair, not the two jumps.
On the figure-eight the two ends are symmetry-equivalent, so (T) gives `0` (section 5). A repeated
nonzero charge on a returning cycle diverges: `N a` after `N` cycles (chem
`a_repeated_nonzero_charge_diverges`).

## 8. The corrected obligation, and where the loss reading does hold

Replace the summable clause by the exact criterion:

    (r18-corrected)  sup_N sum_{i<N} (J_i - d_i) < u_0,  equivalently  inf_i e_i > 0.

This is the state-function floor of `r2-g3-s2`, and by the fleet's reduction
(`b4-m2-transfers-m2-bounded-or-oscillatory-verdict`, `b4-m2-transfers-b9-switch-carry`) it is
**bounded diameter**, kind B — not a separate summability problem. The loss form is a sufficient
certificate valid only on a margin trap (no loss summed) or after a separate decay of `max(0, J_i)`
and `max(0, -d_i)`, and by section 6 it would be false off the trap over the reals (conditional on
(P) and (N); not established).

Where the loss reading is vacuous-true: on the 7 fully gated levels the true nearest pair never
changes and the hysteresis pair changes only at `t = 0` (`r2-g4-ledger-K4` Theorem A, conditional
on its H1, H2); the tail change set is empty and the sum is `0 < u_0`. Also, if every change has
`J_i <= 0` and every drift has `d_i >= 0`, then `l_i = 0`. Neither covers an ungated pair with
infinitely many changes, which is the case section 6 would refute conditionally on (P),(N).

## 9. What is proved, what is open, and the checks

Proved exactly (hand, and the arithmetic by program, no `sorry` in the steps):

1. Lemma 1 and the criterion (C) (restated from the siblings).
2. The loss charge dominates the actual step loss; the signed reading is unsound (section 3).
3. The loss reading is strictly stronger; the constant-margin and alternating patterns (section 4);
   minimal-loss summability is bounded variation of the launch margins.
4. The mirror-symmetric change state has zero jump (section 5).
5. The cycle-telescoping identity (T) and divergence of a repeated charge (section 7).
6. The figure-eight is a neutral change orbit, so it satisfies the loss reading with `eps_i = 0`
   (section 5; float evidence plus J-sym, and J-sym rests on the quoted choreography symmetry).
7. The loss charge dominates the step loss for **every** real pair `(J, d)` (section 3; case split,
   not representatives).

Conditional (not proved, not refuted):

* The real refutation of the loss reading, **if** (P) and (N) hold (section 6; float evidence only).

Named `sorry`s (the genuinely open steps):

* `a_perturbed_figure_eight_orbit_is_bounded_and_safe` — (P): persistence of the bounded safe
  orbit. A KAM/continuation statement for the stable figure-eight, not implied by its quoted
  linear stability alone; not shown here.
* `the_perturbed_change_charge_is_bounded_below` — (N): the symmetry breaking gives a uniform
  positive charge per change. Not shown here.
* `every_rational_start_has_summable_charge` — the positive form for rational starts. Open: no
  rational start with infinitely many changes is exhibited; without (P),(N) nothing refutes it over
  the reals either.

Checks:

~~~sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-c3-summable-loss.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-c3-summable-loss.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-c3-summable-loss.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-c3-summable-loss.chem.py
~~~

Result: chemlean reports `not finished (13 theorems; resting 3 on sorry, 4 on assumptions)`;
`--sorries` lists exactly the three named `sorry`s above (lines 225, 237, 249 of the program). The
four "on assumptions" are the `given`-based linear theorems; their steps are the exact linear
arithmetic of sections 2 to 7. ruff: "All checks passed"; format already formatted. Full tests and
the general theorem's `--sorries` are the final judge's. No files outside the two assigned were
written; nothing was committed.

**Strict closure: not reached.** status = **gap (conditional reduction)**, `strict_closed = false`.
The lemma is neither proved nor refuted: its loss reading would be false over the reals only
conditionally on the two named `sorry`s (P),(N) (section 6); the literal wording is unsound (section
3); the correct obligation is the signed criterion (section 8); the rational-start positive form
stays open. No node closes.
