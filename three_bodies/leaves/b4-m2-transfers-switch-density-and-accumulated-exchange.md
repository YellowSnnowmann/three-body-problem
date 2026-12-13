# b4-m2-transfers-switch-density-and-accumulated-exchange

Serves node M2 of [LEAF_B.md](../../LEAF_B.md). Group m2-transfers. Residual IDs covered:
**m2-transfers-r16** (switch count and density) and **m2-transfers-r18** (summable loss and the
accumulated exchange). Kind: new math. Program:
[b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py](b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py)
(21 theorems; `--sorries` lists 4, all named below).

**Status: reduced.** No node closes. The residual DENS is **decided against** for the proved
hypotheses: it is not implied by them, and the density consequence is abandoned unless the extra
return-time hypothesis R-TIME holds. The accumulated exchange is an **exact identity** (drift plus
jump), and the necessary-and-sufficient criterion is the **signed-partial-sum bound**
`sup_N S_N <= u_0 - eps`, not the summability of the losses. Summability is sufficient and not
necessary; the per-trip bounds `c R^-p <= |Delta| <= C R^-3` give **no** summable dominating
sequence. What is left open is the realisation of the sparse / oscillatory itinerary by an actual
rational orbit and the bounded-radius trap, both of which are node B and S2.

The strategy (switch-aware histories, compact return maps) is followed where it bites: the
transfer is studied on the labelled orbit history between turns, with exact jumps and the signed
accumulated exchange, and the density question is settled on the count of switches against the time
T.

## Joins made by reading, and sources

Joins that no program checks:

* **J1 (GATE).** The handover gate of note 107 sections 1 and 2, and the transit length
  `c = (h-1) d / V` and the linear count `N(T) c <= T` of
  [m2-infinite-switches-time](m2-infinite-switches-time.md). Read there, not re-derived.
* **J2 (dwell).** The hysteresis dwell bound `t_{n+1} - t_n >= tau`, `tau = (h-1) d / (2V)`, is the
  proof of section 2 of [r2-g4-ledger-K4](r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md).
  Read, not re-derived. It is a **lower** bound on the inter-switch time.
* **J3 (margin state function).** `u_P = E_P - E = E_P + W = U - T`, the tidal power
  `du/dt = mu w.D` between switches, and the exact jump `u_Q - u_P = E_Q - E_P` at a switch, are
  [r2-g3-s2-margin-as-state-function](r2-g3-s2-margin-as-state-function.md) sections 0 and 5.
  Read in full.
* **J4 (abstract class).** The class `c R_n^-p <= |Delta_n| <= C R_n^-3` and its divergent member
  `Delta_n = -C/(n+n_0)` are the counterexample of
  [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md) section 2. Read in full. Used only as
  stated (an abstract class), never as a statement about the true flow.
* **J5 (margin iff diameter).** The turn margin `u_k = B_k/R - f h^2/(2R^2) + tau` and the sandwich
  `0.74 w <= u_k <= 1.01 w`, `w = B_k/R`, are section 1 and section 3 of
  [m2-turn-margin-formula](m2-turn-margin-formula.md). Read in full. Used in section 5 below.
* **J6 (carry is diameter).** A margin floor `psi` on all later turns is equivalent, up to a factor,
  to a ceiling on the turn radii, [m2-band-transfer](m2-band-transfer.md) section 4 (C1 to C3).
  Read in full.
* **J7 (open nodes).** Bounded diameter is node B, open, and the infinite compact tail is S2 (T),
  open: read from the heads of [CORE-c2-m1](../CORE-c2-m1.md) and
  [CORE-c5-s2tail](../CORE-c5-s2tail.md).
* **J8 (arithmetic).** That the arithmetic in the program is the arithmetic of sections 1 to 6 below.

Sources:

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` | read via m2-infinite-switches-time and m2-band-transfer; not read here |
| `leaves/m2-infinite-switches-time.md` | read in full |
| `leaves/r2-g4-ledger-K4-...md` | read in full |
| `leaves/r2-g3-s2-margin-as-state-function.md` | read in full |
| `leaves/m1o-no-summable-shortcut.md` | read in full |
| `leaves/m2-turn-margin-formula.md` | read in full |
| `leaves/m2-band-transfer.md` | read in full |
| `leaves/CORE-c2-m1.md`, `leaves/CORE-c5-s2tail.md` | read, heads |
| GMPS (arXiv:2207.14351), Chenciner-Montgomery, Zhao | **quoted from the leaves above, not read here**; nothing below rests on them |

No float is used in any claim. The only finite numerical runs are exact `Fraction` sums in the
program.

## 0. Setting

`G = 1`, masses `m_i, m_j, m_k > 0`, centre of mass at rest, energy `E = -W < 0`. On a safe prefix
`[0,T]` with floor `d > 0` all three gaps are `>= d`, so the motion is real analytic. Write
`S = m_i m_j + m_i m_k + m_j m_k`, `mu_min` the least pair reduced mass,
`V^2 = 2 S / (d mu_min)`, and `tau = (h-1) d / (2V)`.

A **switch sequence** on `[0,T]` is times `s_0 < s_1 < ... < s_N <= T`, all outside the band
`|D| <= (h-1) p` (`D = r_ij - r_ik`, `p = min(r_ij, r_ik)`), with `D(s_k)` of alternating sign.
`N(T)` is the largest such `N`. It counts changes of the nearest pair of `{i,j}` and `{i,k}`; by
Theorem 4 of [m2-infinite-switches-time](m2-infinite-switches-time.md) every order change of
`r_ij, r_ik` passes through such a switch and costs time at least `c`, so `N(T)` also counts the
order changes up to a factor.

The **margin** of a pair `P` is the state function `u_P = E_P - E = E_P + W` (J3), where `E_P` is
the instantaneous two-body energy of `P` and `E = -W` is the total energy. `u_P > 0` is exactly the
pair being bound. The end state uses the margin at a **far turn** (`R' = 0` beyond `S1`); the
launch margin `e_n` below is that quantity.

The two residuals: **r16** is "the switch count `N(T)` versus far-turn times: does the count have
positive density (DENS)?", and **r18** is "carry one margin across the switches: a summable loss, or
no such sequence". Sections 1 to 4 answer r18; sections 5 and 6 answer r16.

## 1. The accumulated exchange is exact: drift plus jump

Between switches the energy `E` is conserved, so `du_P/dt = dE_P/dt = mu_P w_P . D_far`, the tidal
power (J3). Over one inter-switch interval `[t_k, t_{k+1}]` with the held pair `P_k`,

    drift_k = u_{P_k}(t_{k+1}^-) - u_{P_k}(t_k) = E_{P_k}(t_{k+1}) - E_{P_k}(t_k).     (1)

At a switch from `P_k` to `P_{k+1}` at `t_{k+1}` the state does not move, so

    jump_k = u_{P_{k+1}}(t_{k+1}) - u_{P_k}(t_{k+1}) = E_{P_{k+1}}(t_{k+1}) - E_{P_k}(t_{k+1}). (2)

**Proposition 1 (telescoping).** With `e_k = u_{P_k}(t_k)` the launch margins,

    e_n = e_0 + sum_{k<n} (drift_k + jump_k),                                          (3)

an identity, with no accumulated error and no Lipschitz constant. Chem:
`the_launch_margin_telescopes_through_drift_and_jump`, `one_step_change_is_drift_plus_jump`,
`the_drift_is_a_difference_of_pair_energies`, `the_jump_is_a_difference_of_pair_energies`.

*Proof.* Each step is `e_{k+1} = e_k + drift_k + jump_k` by (1), (2); sum. [] (This is equation (3)
of J3 written with the switch summed in: the signed partial sums, not their absolute values.)

There is no estimate here. Both `drift_k` and `jump_k` are read off the orbit, exactly. The one
place a bound enters is `|jump_k| < 2 S/d` (both pair energies lie in `(-S/d, S/d)`, K4 B4), and
that bound is not small by itself.

## 2. The criterion is a signed-partial-sum bound

Write `c_k = -(drift_k + jump_k)` for the **signed loss** of the `k`-th step, so that by (3)
`e_n = e_0 - S_n` with `S_n = sum_{k<n} c_k`.

**Proposition 2 (exact criterion).** For `eps > 0`,

    inf_n e_n >= eps   iff   sup_n S_n <= e_0 - eps.                                   (4)

Chem: `a_margin_floor_is_a_bound_on_the_cumulative_loss`,
`a_bound_on_the_cumulative_loss_is_a_margin_floor`.

*Proof.* `e_n = e_0 - S_n`. Then `e_n >= eps` for all `n` iff `S_n <= e_0 - eps` for all `n`. []
This is the criterion named **K4-B6**, here shown to be an identity rather than an estimate: what
must be bounded is the **signed** partial sum `S_n`, not the sum of the absolute losses.

**Proposition 3 (summability is sufficient).** If `c_k <= eps_k` with `sum_{k<N} eps_k <= s` and
`s <= e_0 - eps`, then `e_N >= eps`. Chem:
`a_summable_dominating_loss_keeps_the_margin_positive`. *Proof.* `S_N <= s <= e_0 - eps`; apply
(4). [] So a summable dominating sequence is one way to satisfy (4).

## 3. Summability is not necessary: an exact oscillatory certificate

**Proposition 4 (the gap).** There is an exact sequence with `inf_n e_n = 1/2 > 0` and
`sum_{k<N} |c_k| = N`, so the losses do not sum, yet the margin survives. Chem:
`summability_is_not_necessary_an_exact_oscillation` (2000 terms),
`an_alternating_pattern_keeps_the_margin_above_a_floor`.

*Proof.* Take `e_n = 3/2` for even `n`, `1/2` for odd `n`. Then `c_k = e_k - e_{k+1} = +1` for even
`k`, `-1` for odd `k`. The partial sums `S_n` are `1, 0, 1, 0, ...`, so `max_n S_n = 1` and
`inf_n S_n = 0`; `inf_n e_n = 1/2`, and `sum |c_k| = N`. The unit in the program shows the same in
closed form for `c = +a, -a`. []

So summability is **sufficient, not necessary**. The necessary-and-sufficient object is the signed
partial sum of (4). This corrects the wording of K4 case (B), which offered only "summable loss".

## 4. The per-trip bound gives no summable dominator

The task warns: do not infer the criterion from `c R^-p <= |Delta| <= C R^-3`. Here is why.

**Proposition 5 (no summable dominator).** Fix `c = C = 1`, `p = 3`, `R_n = n + 1 -> infinity`.
The member `Delta_n = -1/(n+1)` (a step of the divergent kind, all of one sign) is in the abstract
class, and its cumulative loss `S_N = sum_{n<N} 1/(n+1)` diverges: each dyadic block
`(N, 2N]` sums to at least `N/(2N) = 1/2`. Chem:
`each_dyadic_block_of_the_divergent_member_sums_to_at_least_a_half`,
`the_divergent_member_has_no_summable_dominating_sequence`. *Proof.* For `n` in `(N, 2N]`,
`1/n >= 1/(2N)`; there are `N` terms; so the block is `>= 1/2`. Infinitely many blocks give
`S_N -> infinity`. [] (This is J4, restated; the program checks the block inequality to `N = 256`
and that `S_100 > 4`.)

So **inside the class `c R^-p <= |Delta| <= C R^-3` alone, no summable dominating sequence exists**
for the sharp member, and the criterion (4) fails there (`sup_n S_n = +infinity`). Any proof of the
criterion must supply a growth rate for the `R_n` **or** a sign pattern (section 6). The per-trip
bounds pick out the sign of the loss not at all; proposition 5 is the abstract witness.

## 5. The density decision (DENS)

The switch count obeys two bounds, both **linear**:

* (upper) `N(T) c <= |B(T)| <= T`, so `N(T) <= T/c` (J1; chem `the_switch_count_is_linear_in_time`);
* (lower, on the time of the `n`-th switch) `t_n >= t_1 + (n-1) tau`, so `N(T) <= 1 + T/tau` (J2).

Both are upper bounds on the count. Neither gives density. The exact statement is:

**Proposition 6 (density is exactly a gap bound).** Let the switch times `s_k` obey
`s_{k+1} - s_k <= M < infinity`. Then `s_k <= s_0 + kM`, so at least `floor((T-s_0)/M)` switches
lie in `[0,T]`:

    N(T) + 1 >= (T - s_0)/M,   hence   N(T)/T >= 1/M - (s_0 + M)/(M T) -> 1/M > 0.    (5)

Conversely, if the gaps are unbounded the density can be 0. Chem:
`a_bounded_inter_switch_gap_gives_positive_density` (the finite step `(N+1) M >= T - s_0`).

So **DENS (liminf N(T)/T > 0) is exactly the hypothesis R-TIME**: `sup_k (s_{k+1} - s_k) <
infinity`. R-TIME is a genuinely new hypothesis, not one of the proved bounds (which are lower
bounds on the gaps, J1, J2).

**Proposition 7 (the count hypotheses admit zero density).** The count hypotheses alone (gaps
`>= c > 0`, so dwell and transit, and a linear count `N(T) <= T/c` or `<= 1 + T/tau`) are satisfied
by the sparse itinerary `s_k = 2^k c`: the gaps `2^k c` grow, and at `T = 2^m c` the count is `m+1`
with density `(m+1)/2^m`, which is decreasing and below `1/1000` at `m = 21`. Chem:
`a_sparse_itinerary_has_zero_upper_density`, `the_count_hypotheses_do_not_decide_density`.

So the count hypotheses **do not decide DENS**: the uniform itinerary `s_k = k c` has density `1/c`,
the sparse one has density 0, and both satisfy dwell, transit and a linear count. **Every density
consequence is abandoned.** The density statement of [m2-infinite-switches-time](m2-infinite-switches-time.md)
(its Theorem 3) stands only under DENS, and DENS is not available. The correct hypothesis name is
R-TIME; it is not proved, because it is equivalent to a return-time bound along the orbit, which is
node B (J5, J6, J7).

**Finite versus infinite itinerary.** The dichotomy the strategy names is decided here by the count.
If `sup_T N(T) < infinity` (finitely many switches), the held label is eventually fixed; the margin
from then on is the fixed-pair margin, and M2 reduces to M1 for that pair
([m2-infinite-switches-time](m2-infinite-switches-time.md) section 6(d);
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md)). If `sup_T N(T) = infinity`, sections 1 to 4
govern the margin and section 5 governs the count. So the genuinely new case is the infinite one,
and that is where the density question (R-TIME) and the criterion (4) both live.

**The comparison with far-turn times.** At a turn `R' = 0` the margin is
`u_k = B_k/R - f h^2/(2R^2) + tau` and the sandwich `0.74 B_k/R <= u_k <= 1.01 B_k/R` holds (J5),
so a floor `psi` on the turn margins is a ceiling `R <= 101 B_k/(100 psi)` on the turn radii and
back (J6). A switch happens inside a trip, between two turns, and no proved bound relates its time
to the turn times beyond the transit length `c`. R-TIME (bounded inter-switch gaps) is therefore not
implied by bounded diameter alone: a bounded orbit can dwell. Neither bound is proved here, so
r16 is not closed; it is **decided against** for the proved hypotheses (no density follows) and
referred to R-TIME / node B.

## 6. Deciding the criterion: a bounded-radius or an oscillatory certificate

The task requires the criterion (4) to be decided by a bounded-radius or an oscillatory
certificate, not by the per-trip bounds. Both are exhibited; neither is realised here.

* **Bounded-radius certificate (trap).** If a compact forward-invariant set `Omega` with gaps `>= d`,
  `I <= S` and `u >= eps` contains the tail, then `e_n >= eps` for all `n` and no loss is summed.
  This is Lemma T of J3; its finite form is chem
  `a_bounded_radius_trap_gives_the_margin_at_every_launch`. By J3 Converse C, this is *equivalent*
  to `inf_n e_n > 0` on the orbit (given the grazing semicontinuity J3-J5), so it does not make the
  problem smaller: it is the same tail question. Its existence for a rational start is node B (P)
  and S2 (T).
* **Oscillatory certificate.** If the signed losses follow the pattern `c_{2k} = +a`,
  `c_{2k+1} = -a`, then `S_{2k+1} = a`, `S_{2k} = 0`, so `max_n S_n = a` and, with `e_0 > a`, the
  criterion (4) holds although `sum |c_k| = infinity`. Chem:
  `an_oscillatory_certificate_decides_the_criterion_without_a_trap`. This is strictly weaker than a
  trap and strictly weaker than summability.

The per-trip bounds decide neither (proposition 5). So the criterion is decidable **given** either
certificate, and the per-trip bounds alone decide nothing; this is exactly the correction the task
asks for.

## 7. Parent margin consequence when summability fails

The parent claim is M2: one margin carried across every change of the nearest pair, feeding the
margin at every far turn of the end state. Its consequence here:

* If R-TIME holds (section 5), the switch count has positive density and the in-band time
  `|B(T)| >= c N(T)` has density at least `c/M`; a compact far turn persists on a set of positive
  upper density (m2-infinite-switches-time Theorem 3). This is the density branch.
* If R-TIME fails, no density consequence follows (section 5), and **the margin across the switches
  is governed by the signed-partial-sum criterion (4)**, not by summability (sections 2 to 4). The
  per-trip bounds cannot supply a summable dominator (proposition 5). The margin survives all
  switches iff `sup_n S_n < e_0 - eps`; this is decided by a bounded-radius or oscillatory
  certificate (section 6) or is left open. When the criterion fails, the margin is driven to
  `-infinity` by the divergent member's mechanism (proposition 5): the parent claim is then false
  for that orbit, and M2 must report the orbit, not a loss bound.

So K4 case (B) should be restated with (4) in place of "summable loss": **the necessary-and-
sufficient condition is `sup_n S_n <= u_0 - eps` on the signed partial sums.** K4's B3 is the
sufficient half (proposition 3); its missing necessary half is proposition 4's oscillation.

## 8. Interfaces

* **To S2 / r2-g3-s2.** The margin is the state function `u = E_P + W = U - T`; the criterion (4) is
  their equation (4). Their three named sorries (labelled-closure invariance, the zero-margin orbit,
  Liouville) are the same three obstacles that block the bounded-radius certificate here. No new
  dependency is created.
* **To M1 / m1o.** Proposition 5 is J4 read as a statement about the abstract class; it is not a
  statement about the true flow. The true-flow question ("does the averaged map `T0` realise the
  divergent member?") is m1o section 6, open, and is not touched here.
* **To R and B (bounded diameter).** R-TIME (section 5) and the bounded-radius trap (section 6) both
  reduce to a diameter/return bound, which is node B; [m2-band-transfer](m2-band-transfer.md)
  section 4 gives the exact constants. Left to node B.
* **To H.** Nothing here uses the polar band. Where H supplies a uniform bound on `R` and on the
  margin, R-TIME and the trap would hold; that dependency is left to the H fleet.

## 9. What is proved, what is open, and the checks

Proved exactly (hand plus chem, no `sorry` in the steps):

1. Proposition 1: `e_n = e_0 + sum (drift_k + jump_k)`, drift and jump each an exact difference of
   pair energies (section 1).
2. Proposition 2: the criterion (4), `inf e_n >= eps` iff `sup S_n <= e_0 - eps`.
3. Proposition 3: a summable dominating loss is sufficient.
4. Proposition 4: an exact oscillatory sequence with non-summable losses and `inf e_n = 1/2 > 0`.
5. Proposition 5: the per-trip bounds admit the divergent member; no summable dominator; checked to
   `N = 256` and `S_100 > 4`.
6. Proposition 6: DENS is exactly R-TIME (the finite step `(N+1)M >= T-s_0`).
7. Proposition 7: the count hypotheses admit zero density; DENS is not decided by them.

Named `sorry`s (the genuinely open steps):

* `the_launch_times_are_bounded_above` — R-TIME, equivalently a diameter bound at the turns (node B,
  J7). Needed to turn proposition 6 into an unconditional density statement.
* `a_real_orbit_realises_the_sparse_itinerary` — a safe rational orbit with zero switch density is
  not exhibited.
* `a_real_orbit_realises_the_oscillatory_signed_pattern` — a rational orbit whose signed losses
  follow the `+a, -a` pattern (section 6) is not exhibited. The five-turn oscillation of
  r2-g4-ledger-K6 is one orbit, not a family.
* `a_compact_forward_invariant_margin_trap_exists` — a forward-invariant set inside `{u >= eps}`
  (node B / S2) is not exhibited.

Checks:

~~~sh
uv run ruff check three_bodies/leaves/b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py
uv run chemlean three_bodies/leaves/b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-switch-density-and-accumulated-exchange.chem.py
~~~

Result: ruff "All checks passed", format already formatted. `chemlean` reports 21 theorems;
`--sorries` reports "not finished (21 theorems; resting 4 on sorry, 9 on assumptions)" and lists
exactly the four named `sorry`s above (lines 278, 286, 295, 304). The "9 on assumptions" are the
nine `given`-based linear theorems; their steps are the exact algebra stated in sections 1, 2, 5.
No float run is used.

**Strict closure:** not reached. status = **reduced**. No step is a read-only join wrongly presented
as proof (the joins J1 to J7 are named and bounded), but the lemma is not closed: R-TIME / node B
and the two realisations are open, so no node closes.
