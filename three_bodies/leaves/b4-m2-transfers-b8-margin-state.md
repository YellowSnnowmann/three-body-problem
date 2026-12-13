# b4-m2-transfers-b8-margin-state: the margin state function, and Q_exch as a margin floor

Group `m2-transfers`, residual ids **m2-transfers-r28** (the margin as a state function; the
reduction to a forward-invariant set) and **m2-transfers-r29** (Q_exch, the compact-passage
exchange as a state coboundary). Serves node M2 of [LEAF_B.md](../../LEAF_B.md) in the
**bounded-diameter** form of the group strategy. Program:
[b4-m2-transfers-b8-margin-state.chem.py](b4-m2-transfers-b8-margin-state.chem.py) (32 theorems;
`--sorries` lists 5 named steps).

**Status: reduced — and the reduction is now exact, not a relabelling.** The two structural routes
are shown to *be the conclusion*, not levers toward it:

* **r28.** The margin `u = E_P - E` is an exact state function of the labelled state, and its actual
  losses telescope exactly. The "reduce to a forward-invariant `Omega`" form of the request is
  **either vacuous or strictly stronger**: without the volume clause it is the trivial statement
  that the orbit's own point set is forward invariant (no closure, no join needed); *with* the
  volume clause it asks for a positive-measure essentially-invariant set on which `u >= eps`, which
  Liouville says must be (essentially) invariant and which is a KAM-level demand, unattained for any
  non-symmetric exact start.
* **r29.** Q_exch — a single state function `G` with `|G| <= C u^3` making `u - G` invariant over
  the whole step — is **proved equivalent, orbit by orbit, to a margin floor** `inf_n u_n > 0`, hence
  (with the turn sandwich J4) to the orbit being **kind B**. The constant is explicit: a floor `u_*`
  gives `C = 1/u_*^2`. So Q_exch does not route around Q_II; it *is* Q_II on the B side. The
  sharpest step the known bounds do not certify is the compact passage, where even a single step
  can break the equivalence's two-point bound; the non-decaying leg residual is a second
  uncertified part (section 4).

Nothing here weakens a theorem, widens a bound or drops a case. Kind O is not treated as closed.

## Sources, and whether they were read

| Source | Read status |
| --- | --- |
| [CONTINUE.md](../../CONTINUE.md), [LEAF_B.md](../../LEAF_B.md) | **read in full.** The M, M2 rows; "R and M together are equivalent to bounded diameter"; the hard-core c1/c2/c5 items. |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 7 | **read.** Residual register r23-r29 (…, margin as state function, Q_exch). |
| [ROUND2.md](ROUND2.md) | **read** (M2 rows and the refutation list). |
| [r2-g3-s2-margin-as-state-function.md](r2-g3-s2-margin-as-state-function.md) and `.chem.py` | **read in full.** r28's frozen statement, the trap/converse, the zero-margin state, the Lagrange/Euler Omegas, the Liouville remark. Re-derived here. |
| [r2-g3-s2-caseII-trip-energy-exchange.md](r2-g3-s2-caseII-trip-energy-exchange.md) | **read in full.** r29's frozen statement, Theorem C, the no-sign theorem, the twist-map refutation, the leg/compact-passage bounds. |
| [r2-g3-s2-caseII-restated-trichotomy.md](r2-g3-s2-caseII-restated-trichotomy.md) | **read in full.** Theorem T (B/O, margin iff B), Theorem A/V, Case I/II. |
| [c2-m1-a1-margin-iff-bounded-apocentres.md](c2-m1-a1-margin-iff-bounded-apocentres.md) | **read in full.** The three-valued sandwich `275/686 <= u_n R_n/B <= 345/343`. |
| [b4-m2-transfers-all-pair-trichotomy.md](b4-m2-transfers-all-pair-trichotomy.md), [b4-m2-transfers-b5-interface-completion.md](b4-m2-transfers-b5-interface-completion.md) | **read in full.** Lemma B4 / Prop B4', the B/O partition, Theorem 4.1 `MG <=> BR <=> bounded diameter`, the far-set lemmas. |
| [b4-m2-transfers-case-two-exchange-decision.md](b4-m2-transfers-case-two-exchange-decision.md), [b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md](b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md), [b4-m2-transfers-uniform-turn-sandwich.md](b4-m2-transfers-uniform-turn-sandwich.md) | **read in full.** The frozen r29 decision, the (F)/(B)/(O) verdict, the turn sandwich. |
| [b4-m2-transfers-jacobi-chart-and-energy.md](b4-m2-transfers-jacobi-chart-and-energy.md), [b4-m2-transfers-exit-margin-defined-and-lipschitz.md](b4-m2-transfers-exit-margin-defined-and-lipschitz.md) | **read (head).** The Jacobi change and the exit function; nothing here rests on them. |
| chemlean `docs/specs/language.md` | **read in full.** |
| note 107, GMPS (arXiv 2207.14351), Zhao, Fejoz, Herman, Sitnikov, Chazy, Alekseev | **quoted only, not read.** Nothing here rests on them. |

No outside paper is used. No float run is used as proof; every number in the program is exact.

## Joins made by reading or by hand (no program checks them)

1. **J1. The Jacobi energy split.** `E = E_P + T - U`, `T` the far-body kinetic energy and `U` its
   pull. Textbook; the split algebra is checked in the sibling `b4-m2-transfers-jacobi-chart-and-energy`.
2. **J2. The labelled hysteresis flow.** `P` (the nearest pair) is part of the state; `u` is
   continuous in `x` per label and labels are discrete. Read from `r2-g3-s2-margin-as-state-function`
   (which reads `s2-hysteresis-dwell-time`).
3. **J3. Hybrid Liouville.** Volume is kept between switches and the state is not moved at a switch.
   Read from `the_end_state.chem.py` (docstring). Named `sorry`
   `a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets`.
4. **J4. The turn sandwich and its sup/inf passage.** `c_lo B_k <= u_n R_n <= c_hi B_k` beyond `S`
   with `c_lo = 275/686`, `c_hi = 345/343`. Read from `b4-m2-transfers-uniform-turn-sandwich` /
   `c2-m1-a1` (two calculus sorries there). This is what turns `inf_n u_n > 0` into **kind B**.
5. **J5. The reversing symmetry.** `rho(x,v) = (x,-v)` commutes with the flow, maps the turn map
   `Phi` to `Phi^-1` and keeps `u`. Hand proof, section 4. Named `sorry`
   `the_reversing_symmetry_of_the_turn_map`. Used only for sign-blindness.
6. **J6. The Archimedean join.** If `|H| <= eps + C eps^3` for every `eps > 0` then `H = 0`; and
   `inf_n u_n = 0` iff some subsequence `u_{n_k} -> 0`. Elementary real analysis; used in the
   necessity half of the equivalence (section 3).
7. **J7. The frozen step bounds.** The whole step satisfies only `|Delta_n| < c/(S-b)` (the size of
   `u`), and the leg residual is `S^{-9/2}`, not a coboundary. Read from
   `r2-g3-s2-caseII-trip-energy-exchange` sections 1 and 5.

The numbering is this leaf's own. The previous leaf carried a join it also called J4
(labelled-closure forward invariance at grazing states); that join is **retired** — it was needed
only for the *closure* form of `Omega`, which section 2 shows is unnecessary — and no join here is
it (the number J4 below is the turn sandwich).

## 0. Setting

`G = 1`, exact masses `m_1, m_2, m_3 > 0`, `E = -W < 0`, hit distance `d > 0`, section
`S = max(S1, 6 b_0, 2 b_0/delta)`. For a pair `P = {i,j}` with far body `k`: `mu = m_i+m_j`,
`q = x_j-x_i`, `Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `c_k = m_k mu`, `B_k = c_k`. The
**margin** is

    u_P(x) = E_P(x) - E,   E_P = (1/2) mr |q'|^2 - m_i m_j/|q|,   mr = m_i m_j/mu.

A **labelled state** is `(x, v, P)`. A **turn** is a local maximum of `Rmax = max_k R_k` above `S`;
`R_n = Rmax(t_n)`, `u_n = u_{P_n}(t_n)`. The **turn map** `Phi` sends turn `n` to turn `n+1`, and
`F(x) := u(Phi x) - u(x)` is the step function, which for the actual orbit is `Delta_n`.

## 1. r28, part one: `u` is an exact state function

S1 to S4 are exact algebra, checked in the program.

* **(S1)** `u = E_P + W` (`the_margin_is_the_pair_energy_plus_the_binding`).
* **(S2)** `E = E_P + T - U` (J1) gives `u = U - T`; at a turn `u = Phi - K`
  (`the_margin_is_the_far_pull_minus_the_far_motion`).
* **(S3)** Two equal labelled states have equal margins: no trip index, no accumulated error
  (`the_margin_is_a_function_of_the_labelled_state_only`).
* **(S4)** The switch jump is exact, `u_Q - u_P = E_Q - E_P` at the switch state, and between
  switches `du/dt = mu w.D`, the tidal power
  (`the_jump_of_the_margin_at_a_switch_is_a_difference_of_pair_energies`,
  `the_rate_of_the_margin_is_the_tidal_power`). No Lipschitz constant and no Jacobi map.

With `e_n = u_n` and signed changes `c_k = e_k - e_{k+1}`,

    e_n = e_0 - (c_0 + ... + c_{n-1})   exactly,                (T)

so `inf_n e_n > 0` iff the partial sums of the **signed** losses stay below `e_0`. **Summability of
the losses is sufficient, never necessary** (`a_margin_can_stay_positive_with_losses_that_do_not_sum`:
`e_n` alternating `3/2, 1/2, ...` has `inf e = 1/2` and `sum|c_k| = N` after `N` steps).

## 2. r28, part two: the reduction is vacuous or strictly stronger

**Trap lemma (orbit form).** Let `Omega` be forward invariant and `u >= eps` on `Omega`. Then every
margin of an orbit that starts in `Omega` is `>= eps` — the state at every later time lies in
`Omega`, and **no loss is summed**. No volume and no measure enters
(`the_trap_lemma_needs_no_invariant_volume`).

**The reduction is an identity.** For one orbit `x_0 -> x_1 -> ...`, let `Omega := {x_n : n >= 0}`.
This point set is forward invariant (by construction) and lies in `{u >= eps}` iff `inf_n u_n >= eps`.
So *"the orbit has `inf_n u_n >= eps`"* and *"the orbit lies in a forward-invariant `Omega` inside
`{u >= eps}`"* are the same sentence, with `Omega` the orbit itself. **No closure, no
semicontinuity and no closure join are needed**; the previous leaf's closure/converse machinery was
unnecessary.

**Adding positive volume is a strictly stronger demand.** Suppose `Omega` has positive Lebesgue
volume and is forward invariant. Then `phi_t Omega` is contained in `Omega` and
`mu(phi_t Omega) = mu(Omega)` (J3), so `mu(Omega \ phi_t Omega) = 0`
(`liouville_forces_positive_volume_sets_to_be_invariant_up_to_null_sets`, exact arithmetic). Hence a
forward-invariant set of positive volume is **invariant up to null sets** (J3). So the
"positive-volume" reading of the request asks for

    a positive-measure essentially-invariant set Omega on which  u >= eps > 0,   (PV)

which is *not* the single-orbit margin problem: it demands a whole invariant set, a positive-measure
family of kind-B orbits with one common floor `eps`. This is exactly the KAM-type object the frozen
leaf lists as unattained. The only instances written down in the tree are the symmetric rigid
rotations (Lagrange, `u = 5/4`; Euler, `u = 9/16`), where the pair label never changes and `u` is
**constant** (read from `r2-g3-s2-margin-as-state-function` section 4, whose arithmetic is checked
there). No positive-volume `Omega` is produced for an exact rational start, and none can come from a
Nagumo/box argument: the frozen leaf records that `{u >= eps}` alone is not forward invariant
(`w -> -w` flips the sign of `du/dt`; `r2-g3-s2-margin-as-state-function` section 5, a hand remark
there).

**What this establishes for r28.** The invariant-set route is *either* a tautology (orbit point set)
*or* (PV), which is at least as strong as the bounded half of the trichotomy; it supplies no margin
that the trichotomy does not already contain. No theorem is weakened: `u` really is an exact state
function, and its losses really do telescope; the point is only that neither fact, expressed as a
forward-invariant set, is a lever.

## 3. r29: Q_exch is exactly a margin floor

Fix an orbit `x_0 -> x_1 -> ...`, `u_n := u(x_n) > 0`. The **strong** Q_exch with constant `C > 0`
is: there is `G` with `G(x_{n+1}) - G(x_n) = u_{n+1} - u_n` and `|G(x_n)| <= C u_n^3` for all `n`.
(That `F = u∘Phi - u` is a state function is automatic; the *content* is the size bound, exactly as
the frozen leaf says.)

**(A) The coboundary is the two-point bound.** The coboundary telescopes:
`G(x_n) = G(x_0) + u_n - u_0`, so `g_0 := G(x_0)` must lie in every interval
`I_n = [u_0 - u_n - C u_n^3, u_0 - u_n + C u_n^3]`, and `I_m ∩ I_n != ∅` iff
`u_n - u_m <= C(u_m^3 + u_n^3)`. The program proves one direction exactly:
membership of `g_0` in `I_0` and `I_1` gives both ordered bounds at the pair `(0,1)`
(`the_coboundary_is_exactly_the_two_point_bound`). The converse is the interval/Helly fact (a family
of intervals in `R` has nonempty intersection iff it is pairwise intersecting — hand join). So

    strong Q_exch with C  <=>  for all m, n :  u_n - u_m <= C(u_m^3 + u_n^3).      (2P)

The condition is symmetric in `m <=> n`, hence **sign-blind and reversal-invariant**
(`the_coboundary_condition_is_sign_blind`): it constrains a magnitude, never a sign.

**(B) A floor gives the coboundary, with `C = 1/u_*^2`.** If `u_n >= u_* > 0` for all `n`, set
`G(x) := u(x) - u_*`. This is a state function and the step is a coboundary. Its size:
`|G(x_n)| = u_n - u_* <= u_n <= u_n (u_n/u_*)^2 = u_n^3/u_*^2`, using `u_n >= u_*`. So `C = 1/u_*^2`
works (`a_margin_floor_gives_a_state_coboundary`, `the_shifted_margin_is_a_state_coboundary`).

**(C) The coboundary gives a floor.** `h := u - G` is invariant, so `u_n = H + G(x_n)` with
`H = h(x_0)`, and `|G(x_n)| <= C u_n^3`. If `u` came arbitrarily near `0`, then at a state with
`u_n` small, `H = u_n - G(x_n)` has `|H| <= u_n + C u_n^3`, forced to `0` by J6; then
`u_n = G(x_n) <= C u_n^3`, i.e. `u_n^2 >= 1/C`. The program checks this kernel exactly
(`a_state_coboundary_forces_a_margin_floor`: from `u = H + G`, `H <= 0`, `G <= C u^3`, `u > 0`, it
shows `u^2 >= 1/C`; the limit `H = 0` satisfies `H <= 0`, so no separate case is needed). So
`inf_n u_n > 0`: the coboundary forces a floor.

**Conclusion (the exact equivalence).**

    orbit-level strong Q_exch  <=>  inf_n u_n > 0.                                   (E)

`(B)` gives `<=`; `(C)` gives `=>`. With the turn sandwich (`inf_n u_n > 0 <=> sup_n R_n < infinity`
under NOHIT and NFD, J4 and the trichotomy leaf), **(E) says Q_exch is, orbit by orbit, exactly the
statement that the orbit is kind B.** So Q_exch is not an independent route to the margin: it
*implies* a margin and is *implied* by one; it is the conclusion in disguise. The earlier Theorem C
(`a_state_coboundary_gives_a_margin`: `Q_exch => u_n >= u_0/3`) is the one-sided version; `(B)` is
the missing converse, with the explicit constant.

**Global form.** One `G` and one `C` for every orbit of the section implies Q_II: by `(C)` it forces
`inf_n u_n > 0` on every orbit, so every orbit is kind B, i.e. kind O is empty. So **global Q_exch
`=>` (kind O empty) `=` Q_II**, and cannot be established without deciding Q_II. This is the precise
obstruction: the state-coboundary route is not weaker than the target.

## 4. Where the obstruction sits, and the "so" corrected

**Two parts of the step, failing differently.** By `(2P)` the whole step must satisfy
`|Delta_n| <= C(u_n^3 + u_{n+1}^3)` for every pair of turns, not only consecutive ones. The known
bounds do not certify this in two places, and the source records both (J7).

* *The compact passage — one step, super-cubic.* The frozen step bound is only
  `|Delta_n| < c/(S-b)` (J7), the size of `u` itself, which is **super-cubic**: the program's
  `a_compact_passage_step_can_break_the_coboundary` shows that a passage raising the margin from
  `1/100` to `1/10` gives `Delta = 9/100` while `u_0^3 + u_1^3 = 1001/10^6`, so no `G` with
  `|G| <= u^3` makes that single step a coboundary. This is the sharpest obstruction: a single
  passage step already breaks `(2P)`.
* *The leg residual — sub-cubic per step, but accumulating.* Over a leg the first-order drift is a
  genuine coboundary `g_E - g_L` of size `S^{-3}` (the order of `u^3` at radius `S`), but a residual
  of `S^{-9/2}` per leg remains (J7). That residual is sub-cubic *per step* (`S^{-9/2}` is below
  `S^{-3}`), yet it does not decay with the peak, so over many legs it accumulates and is not a
  state coboundary: the source records that summing it by the rate theorem with `p = 9/2` gives
  only `R_n = O(n^{2/7})`. So the leg argument stops short of Q_exch as well; it is a second
  uncertified part, not a certified one.

Hence the known bounds stop short in two places, and the passage is where `(2P)` fails already at
one step. This is why Q_exch is open, and it shows *where* the open content is: chiefly in the
compact passage, with the summed leg residual as a second stop. The twist-map proposal for this
step is already refuted (frozen leaf section 6: the return map is four-dimensional and the passage
is not near the identity).

**The weak form is not a route.** The frozen leaf also allows a *summable* residual
`eps_n := u_{n+1} - u_n - (G_{n+1} - G_n)` with `sum |eps_n| < infinity`. This form does not
encode a floor. The program's `a_polynomial_kind_o_margin_has_a_summable_step` takes `u_n = 1/n^2`, a
kind-O-style margin (`u_n -> 0`, i.e. `R_n ~ n^2`), and shows `sum_n |u_{n+1} - u_n| < 1`: with `G = 0`
the residual is summable, so the weak form holds on a sequence whose margin goes to zero. Hence the
weak form is compatible with kind O and cannot decide Q_II; only the strong form `(2P)` is the exact
equivalence `(E)`. This refutes the weak clause as a lever.

**The task's "so."** The task says: "prove Q_exch … *so* the exchange cannot accumulate a step-local
sign." Two distinct statements, and the implication does not hold in either direction:

* **No step-local sign** is the reversal fact (J5): `rho Phi rho = Phi^{-1}`, `u o rho = u`, so
  `Delta(rho Phi x) = -Delta(x)` and a one-sided law forces `Delta = 0`
  (`reversal_turns_a_step_into_its_negative`, `a_one_signed_law_forces_zero_step`). Proved.
* **Q_exch** is the size bound / two-point condition; by `(B)`/`(C)` in section 3 it is exactly a
  *magnitude* (floor) condition, symmetric and reversal-invariant. A magnitude condition neither
  needs nor yields a sign law.

*Hand proof of J5 (for completeness).* With `rho(x,v) = (x,-v)` and Newtonian `X(z) = (v, a(x))`
(`a` a function of positions only), `X(rho z) = (-v, a(x)) = -rho(v, a(x)) = -rho X(z)`. So
`rho phi_t rho = phi_{-t}`. The turn section `{R' = 0, R'' <= 0}` is `rho`-invariant: `R' = Q.Q'/R`
changes sign with `Q'`, and at `R' = 0` the identity `R R'' = |Q'|^2 + Q.Q''` has both terms even in
`Q'` (`Q''` depends on positions only), so `R''` is unchanged. And `u = E_pair - E` is even in the
velocities. Hence `rho Phi rho = Phi^{-1}` and `u o rho = u`. []

So the honest column is: no-step-local-sign is proved (J5); Q_exch is proved equivalent to a margin
floor; the "so" is replaced by the correct tie, sign-blindness of `(2P)`. I did not relabel one as
the other.

## 5. The bounded-diameter assembly and the parent interface

By the group strategy, M2 is the B side of the B/O trichotomy and is not a separate summability
problem. Assembled from the siblings (all read):

* **radius ceiling gives one common margin.** If `R_n <= Sigma` at all turns then
  `u_n >= u* := c_lo B_min / Sigma > 0`, whatever the pair label and however often the pair changed
  (`a_turn_radius_ceiling_gives_one_common_margin`). No carried quantity, no per-switch loss.
* **common margin gives a radius ceiling.** If `u_n >= u*` then `R_n <= c_hi B_max / u*`
  (`a_common_margin_gives_a_turn_radius_ceiling`).

Hence `MARGIN_ACROSS_CHANGES <=> sup_n R_n < infinity`
(`the_margin_across_changes_is_bounded_diameter`; B4 Lemma B4, B5 Theorem 4.1, verdict leaf
Theorem 3.1-3.2). The three-valued sandwich of `c2-m1-a1` is label-independent (only `B_min`, `B_max`
enter), which is why a change of pair needs no new constant
(`the_sandwich_constants_are_ordered`).

**The gate supplies only Case I.** In Case I (`2 W d > m_i m_j`) the pair virial gives a diameter
bound and an explicit margin, so kind O is empty. In Case II (`2 W d <= m_i m_j`) the static bounds
are all consistent with `u_n -> 0`; Case II is exactly Q_II (`is_kind_O_empty_in_case_II`, open).

**The refined parent interface.** M2 supplies to the parent `M` the implication "bounded diameter
`=>` one margin for every turn and every pair change", and conversely turns a common margin into a
diameter bound. It does **not** supply, and this leaf does not claim:

* the boundedness of any orbit (that is Q_II / the bounded half of the trichotomy) — and section 3
  shows Q_exch cannot supply it either, being equivalent to it;
* `NB` or `ID` (the S2 tail and next-launch obligations, owned elsewhere);
* any conclusion about kind O (routed to node O1-O3, not closed here);
* any dependence on subtree H: where a bounded-diameter certificate is to come from H, the interface
  is only the finite bound `D` in `u* = c_lo B_min/D`, and H itself is left to the H fleet.

## 6. What is proved, what is left, and the residual register

| Item | Status |
| --- | --- |
| `u = E_P + W = U - T` a state function; exact jump and tidal rate (S1-S4) | proved (algebra; S2 on J1) |
| `e_n = e_0 - sum c_k`; summability sufficient not necessary (T) | proved (algebra) |
| Trap lemma needs no volume and no closure; the reduction is an identity | proved (one line; algebra check) |
| Liouville: positive-volume invariant set is invariant up to null sets | proved (arithmetic; J3) |
| Positive-volume `Omega` (= a positive-measure invariant kind-B set) | **not produced**; a KAM-level demand (section 2) |
| Coboundary `<=>` two-point bound (2P); sign-blind | proved (algebra; Helly hand join) |
| `inf_n u_n = u_* > 0 =>` coboundary with `C = 1/u_*^2` | proved (algebra) |
| Coboundary `=>` floor (kernel `u^2 >= 1/C`) | proved (algebra; infimum by J6) |
| **orbit-level Q_exch `<=>` `inf_n u_n > 0` `<=>` kind B** | **proved** on J4, J6 |
| Global Q_exch `=>` Q_II (kind O empty) | proved (section 3); implies Q_II |
| No step-local sign (reversal) | proved (algebra) on J5 |
| Weak form (summable residual) does not encode a floor | proved (algebra: `1/n^2`) |
| The compact passage (one step, super-cubic) and the summed leg residual (sub-cubic per step, accumulating) are the two uncertified parts | read from J7 / frozen leaf |
| `MARGIN_ACROSS_CHANGES <=> sup_n R_n < infinity` | proved on J4 |
| Gate supplies Case I only; Case II is Q_II | imported from frozen leaf; open |
| `Q_II`, non-frozen O existence | **open** (named `sorry`s) |

**Residual ids.** **m2-transfers-r28** is covered: the margin is an exact state function whose losses
telescope, and the "forward-invariant `Omega`" form of the request is shown to be either an identity
(orbit point set) or a strictly stronger positive-volume demand (PV); the joins J2, J3 are named, and
the previous leaf's J4 is retired. **m2-transfers-r29** is covered: Q_exch is *characterised*, not
merely reduced — the strong form is equivalent, orbit by orbit, to a margin floor and hence to kind B
`(E)`, with the constant `1/u_*^2`; the weak form is shown not to encode a floor; the sharpest
obstruction is localised to the compact passage, with the summed leg residual a second uncertified
part. Both residuals therefore reduce **exactly** to Q_II, which is the
single remaining open statement, with no case dropped and no theorem weakened.

**`strict_closed = false`:** there is no second-agent sound check; the leaf rests on the hand/reading
joins J1-J7; and the parent Q_II (equivalently, whether the compact-passage exchange is cubic) is
open. What is new is that the two routes no longer stand as separate open problems: they are the
conclusion, and that is now proved.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b8-margin-state.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b8-margin-state.chem.py
```

Recorded exactly:

    b4-m2-transfers-b8-margin-state: the state coboundary is exactly a margin floor; Q_exch = Q_II
    ...: not finished (32 theorems; resting 5 on sorry, 20 on assumptions)

`--sorries` lists exactly five: `a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets`
(J3), `the_reversing_symmetry_of_the_turn_map` (J5), `the_compact_passage_exchange_is_a_state_coboundary`
(open r29, now characterised), `is_kind_O_empty_in_case_II` (Q_II), `an_explicit_non_frozen_O_orbit`.
The 20 "resting on assumptions" rest on their `given` hypotheses, not on `sorry`. No false claim; no
float; all numbers exact. `ruff check` and `ruff format --check` pass on the program. The `--sorries`
check on `three_bodies/general_theorem.chem.py` was not run: no file there changed and this leaf is not
joined into it.
