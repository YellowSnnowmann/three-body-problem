# b4-m2-transfers-b5-interface-completion: finish B5 as an actual interface

Group `m2-transfers`, residual **m2-transfers-r32** ("B5"). Serves node M2 (and the S2/M2
interface) of [LEAF_B.md](../../LEAF_B.md). Kind: integration. Program:
[b4-m2-transfers-b5-interface-completion.totum.py](b4-m2-transfers-b5-interface-completion.totum.py).

**Status: proved-conditional, and the four B5 sorries are placed.** The two technical `sorry`s of
B5 (`far_set_components` = J1, `jacobi_radial_equation_at_a_turn` = J2) are proved by hand here
(sections 2 and 3); the two open `sorry`s (`NB(d,S1)`, `ID`) are identified exactly with the
**exact-tail lemma** and the **next-launch lemma** (section 5): they are not B5-specific gaps, they
are the tail decision and the pair identity, owned by the S2 leaves. With J1 and J2 supplied, the
equivalence `MG <=> BR <=> bounded diameter` holds under NOHIT and NFD, **with the NFD constant
`L` retained** (Theorem 4.1); and the S1 drift/admission compatibility is checked: every S1
consumer is fed by the turn margin `u*` and the bounded-window floor, and none needs a carried
launch margin (section 6). So `per_switch_loss_c` and (Sw) are retired as inputs to `D`
(section 7).

`strict_closed = false`: J1, J2 are hand proofs (no program checks the topology or the calculus),
the compatibility rests on DR and J-peri (named S1 steps), and `NB`/`ID` are open. The
equivalence is a relabelling of `sup R_n < infinity`, not a proof of it: to know `u*` one must
already know `Sigma` (section 4).

## 1. Sources, and joins made by reading

| Source | Read status |
| --- | --- |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` and `.totum.py` | **read in full.** Facts B1-B4, the far set (section 3), Theorem 4.1 with `L`, Corollary 5.1, the §7 proviso. |
| `CORE-c5-s2tail.md` | **read in full.** The three open pieces, the §2B net, the §6 open items. |
| `b4-m2-transfers-section-and-kink-repair.md` and `.totum.py` | **read in full.** The `delta` section, the far-set facts 5.1-5.3, the B3 constants. |
| `b4-s2-tail-b4-finite-turn-margin-no-carry.md` and `.totum.py` | **read in full.** The two-sided pinch (2/21 form), the dichotomy, the state-function lemma, J-open, J-S1. |
| `b4-s2-tail-b4-finite-continuous-exit-and-pair-id.md` and `.totum.py` | **read in full.** ID reduced to `next_launch_pair_is_the_s2_all_time_conclusion`. |
| `b4-s1-excursions-fresh-common-margin.md` and `.totum.py` | **read in full.** (FM) <=> (BS); the fresh launch margin; the S2 input (i-c). |
| `b4-s1-excursions-window-admission.md` and `.totum.py` | **read in full.** Theorem F: admission reads one window floor; `d_adm = (1-theta) d`. |
| `b4-s1-excursions-dr-uniform.md` and `.totum.py` | **read in full.** DR, uniform in `B`; loss `C_L S^{-3/2}`. |
| `b4-s1-excursions-jperi-and-launch.md` and `.totum.py` | **read in full.** J-peri; the *fresh* launch margin `J >= (3/4) kappa (1-d/a_lo) delta`. |
| `b4-m2-transfers-dwell-and-reentry-interface.md` and `.totum.py` | **read in full.** `tau_h`, the count, the inbound box, the handoff to the next-launch lemma. |
| `b4-m2-transfers-jacobi-chart-and-energy.totum.py` | **read in full.** The exact Jacobi change and the energy split, no `sorry`. |
| `b4-m2-transfers-uniform-turn-sandwich.totum.py` | **read in full.** The turn sandwich `c B_min <= u_n R_n <= C B_max`, `c = 275/686`, `C = 345/343`. |
| `b4-s1-excursions-l4-pair-interface.md` (head), `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` (head), `b4-s1-excursions-final-tail-p-interface.md` (head) | **read at head/status level.** Names the S2 conclusion. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` (§7) | **read.** The tree, the hard-core verdict, residual r32. |
| totum `docs/specs/language.md` | **read.** |
| note 107, GMPS 2207.14351, Zhao, Fejoz, Herman | **quoted only, not read. Nothing here rests on them.** |

Joins that no program checks. J1 to J5 are hand proofs in the sections named; J6 to J8 are readings.

1. **J1. The far set (topology).** Section 2: `F = {t : Rmax > S}` is open; the nearest pair is
   locally constant on `F`, hence constant on each component (an interval); a bounded component
   has `Rmax = S` at both ends. By hand. (B5 join J1, `far_set_components`.)
2. **J2. The Jacobi radial identity.** Section 3: with `R^2 = Q.Q` and `R > 0`,
   `R R'' + R'^2 = Q.Q'' + |Q'|^2`; at a turn `R' = 0`. Hand calculus. (B5 join J2,
   `jacobi_radial_equation_at_a_turn`.)
3. **J3. Calculus.** An interior maximum of a `C^2` function has `R' = 0` and `R'' <= 0`; a
   continuous function on a closed interval with an interior value above both ends has an interior
   maximum. Textbook, by hand. (B5 join J3.)
4. **J4. Definitions.** NOHIT(`d`), NFD (`liminf diam < infinity`), turn, far turn, `R_n`, `u_n`,
   `Sigma`. By reading of `the_end_state` and B4/B5. NFD is `liminf diam < infinity`.
5. **J5. The code against the theorems.** The program checks the exact algebra; that its unknowns
   are the quantities of section 1 is read. (Same join as every sibling leaf.)
6. **J-far.** The far-turn bounds `r = g <= P/e` (B5 B1) and the pinch (B5 B2, B4) are taken from
   the leaves above; the program re-checks the arithmetic (`a_far_time_has_a_strict_nearest_pair`,
   `the_turn_margin_is_pinched_between_two_over_R_laws`).
7. **J-S1.** The S1 consumers DR, J-peri, (FM), Theorem F are read in section 6; their constants
   are used as named in those leaves, not re-derived.
8. **J-NB, J-ID.** The exact-tail lemma and the next-launch lemma are read from
   `r2-g3-s2-tail-floor-invariant` and `r2-g4-ledger-L4`; section 5 states them exactly.

Float evidence: none. Every number is exact (`Fraction`).

## 2. The far set has no kinks (J1, the far-set topology)

`G = 1`, masses `m_1, m_2, m_3 > 0`, `E = -e < 0`, `P = m_1 m_2 + m_1 m_3 + m_2 m_3`,
`b_0 = P/e`, `delta = min over ordered pairs (a,b) of m_a/(m_a+m_b) in (0, 1/2]`, and the section

    S = max(S1, 6 b_0, 2 b_0/delta),   S1 = 8 P/e.

For a pair `{i,j}` with third body `k`: `q = x_j - x_i`, `r = r_ij = |q|`, `c = (m_i x_i + m_j
x_j)/(m_i+m_j)`, `Q = x_k - c`, `R = R_k = |Q|`, `Rmax(t) = max over the three pairs of R_ab(t)`,
`D(t)` the largest gap.

**Lemma 2.1 (at a far time the nearest pair is strict).** Let `{i,j}` be a nearest pair at time
`t` with `R := R_ij > S`. Then the nearest gap is `g = r_ij <= P/e <= R/8`, the two other gaps are
`>= R - g >= 7 R/8 > g`, so `{i,j}` is the **unique** nearest pair.

Proof. `K >= 0` and `E = T - U = -e` give `U >= e`; each term `m_a m_b/r_ab <= m_a m_b/g`, so
`e <= U <= P/g`, hence `g <= P/e`. With `R > S >= S1 = 8 P/e`, `R >= 8 P/e >= 8 g`, so
`g <= R/8` and `R - g >= 7 R/8 > g`. The gap `r_{ik} = |x_i - x_k| >= |x_k - c_{ij}| - |x_i -
c_{ij}| = R - (m_j/(m_i+m_j)) g >= R - g`, and likewise `r_{jk} >= R - g`; both exceed `g`, so the
nearest pair is strict. Program: `a_far_time_has_a_strict_nearest_pair`,
`the_far_gaps_are_at_least_seven_eighths_of_R`. QED

**Remark.** `R_ij <= D` (the largest gap) for every pair (`b4-m2-transfers-section-and-kink-repair`
Lemma 4.1), and when `Rmax > S` the maximiser is the far body of the strict nearest pair, so
`Rmax = R_ij` (`b4-m2-transfers-section-and-kink-repair` Lemma 4.3, read). So beyond `S` the
nearest-pair radius of Lemma 2.1 *is* `Rmax`.

**Corollary 2.2 (F is open, the pair is locally constant).** `Rmax` is continuous (`max` of three
continuous functions, the flow continuous under NOHIT), so `F = Rmax^{-1}(S, infinity)` is open.
At `t in F` the strict inequalities of Lemma 2.1 persist on a neighbourhood (continuity), so the
nearest pair is locally constant. On a component (an interval) one pair `{i,j}` is fixed,
`Rmax = R_{k}` for its third body, and `R_k` is smooth there (`R_k > 0`, analytic flow).

**Lemma 2.3 (a bounded component ends at Rmax = S).** Let `(a,b)` be a component of `F`. If `a > 0`
then `Rmax(a) = S`; if `b < infinity` then `Rmax(b) = S`.

Proof. On `(a,b)` the pair is fixed (Cor 2.2), so `Rmax = R_k` is continuous, and `Rmax(t) > S`
gives `Rmax(a) >= S`. If `Rmax(a) > S` then Lemma 2.1 applies at `a`, so `a in F`, and `F` open
makes `a` not a left end of a component — contradiction. So `Rmax(a) = S`. Same at `b`. QED

**Lemma 2.4 (every relevant maximum is a smooth turn).** Let `s_1 < s_2` lie in the closure of one
component of `F` (with `Rmax(0)` at `t = 0` if the component starts there). If the maximum of
`Rmax` on `[s_1, s_2]` is larger than `max(Rmax(s_1), Rmax(s_2))` and larger than `S`, it is
attained at an interior time, which is a **smooth** turn of one fixed pair.

Proof. The maximum exceeds both end values, so it is attained at an interior time `t_0`; it exceeds
`S`, so `t_0 in F`, and by Cor 2.2 `Rmax = R_k` for a fixed pair on a neighbourhood, with `R_k`
smooth. An interior maximum of a smooth function has `R' = 0`, `R'' <= 0` (J3). QED

This is B5 section 3 (Lemmas 3.1-3.3), re-derived in the `delta` form of
`b4-m2-transfers-section-and-kink-repair` section 5. It closes K3's switch-kink exclusion: beyond
`S` no maximiser switches, so no maximum of `Rmax` sits on a change of the nearest pair.

## 3. The Jacobi radial identity at a turn (J2)

**Lemma 3.1.** Let `Q(t)` be `C^2` with `R = |Q| > 0` on an interval. Then
`R R'' + R'^2 = Q.Q'' + |Q'|^2`, and at a turn (`R' = 0`, `R'' <= 0`) the outer kinetic energy is
`(f/2)|Q'|^2 <= f h^2/R^2`, where `h = |Q x Q'|` and `f = m_k (m_i + m_j)/M`.

Proof. `R^2 = Q.Q`. Differentiate: `2 R R' = 2 Q.Q'`, so `R R' = Q.Q'`. Differentiate again:
`R' R' + R R'' = Q'.Q' + Q.Q''`, i.e. `R R'' + R'^2 = |Q'|^2 + Q.Q''`. At a turn `R' = 0`, so
`R R'' = |Q'|^2 + Q.Q''`. The Lagrange identity `|Q x Q'|^2 + (Q.Q')^2 = R^2 |Q'|^2` (join
`b4-m2-transfers-uniform-turn-sandwich` B2) gives `|Q'|^2 >= h^2/R^2`; combined with the radial
equation of the outer body (K3 section 2, B5 join J2) `f R'' = f h^2/R^3 + Yhat.F_k`, this yields
the stated kinetic bound. Programs of the sibling leaves check the scalar algebra
(`b4-m2-transfers-uniform-turn-sandwich` B2, A3). QED

The radial equation `f R'' = f h^2/R^3 + Yhat.F_k` is read from K3 section 2 (B5 join J2); the
identity `R R'' + R'^2 = Q.Q'' + |Q'|^2` is the hand calculus above. Together they are the whole
content of the `sorry` `jacobi_radial_equation_at_a_turn`; no program checks them, so they stay a
hand join, but they are no longer a bare `sorry`.

## 4. The equivalence, with the NFD constant L retained

**Definition.** A **far turn** is a time `t_n` with `Rmax(t_n) > S` that is a local maximum of
`Rmax`. `R_n = Rmax(t_n)`, `u_n = u(t_n)` with `u = E_pair - E`. `Sigma := sup_n R_n` (sup over
the empty set is `S`).

* **BR (bounded turn radii):** `Sigma < infinity`.
* **MG (the margin):** some `u* > 0` with `u_n >= u*` at every far turn.

**Theorem 4.1.** Assume `E < 0`, NOHIT(`d`), NFD (`liminf_t diam(t) < infinity`), and the section
`S = max(S1, 6 b_0, 2 b_0/delta)`. Then

(a) **BR => MG.** If `Sigma < infinity` then `u_n >= u* := 104 B_min/(441 Sigma) > 0` at every
    far turn.
(b) **MG => BR.** If `u_n >= u* > 0` at every far turn then `R_n <= P/e + B_max/u*`, so
    `Sigma < infinity`.
(c) **BR => bounded diameter.** If `Sigma < infinity` then for every `L` with
    `liminf_t rho(t) <= L` (where `rho(t) = R` of a nearest pair at `t`),

        diam(t) <= max(S, R(0), Sigma, L) + P/e  for all t >= 0.

(d) **bounded diameter => BR.** `R_n <= diam(t_n)`, so a diameter bound bounds every `R_n`.

So under NOHIT and NFD, `MG <=> BR <=> bounded diameter`, and no switch, gate or pair label
appears in any of them. The NFD constant `L` is retained in (c).

Proof. **(a)** At a far turn, `R_n >= S >= 8 P/e >= 8 r_n`, so `r_n <= R_n/8` and the far-turn
pinch (B5 B2, re-checked as `the_turn_margin_is_pinched_between_two_over_R_laws`) gives
`u_n R_n >= 104 B_min/441`. With `R_n <= Sigma`, `u_n >= 104 B_min/(441 Sigma) = u* > 0`
(`bounded_turn_radii_give_a_common_margin`).

**(b)** The pinch (U) gives `u_n (R_n - r_n) <= B_max`; with `u_n >= u* > 0` and `r_n <= P/e`,
`R_n - r_n <= B_max/u*`, so `R_n <= P/e + B_max/u* =: R* < infinity`
(`a_common_margin_bounds_the_turn_radii`).

**(d)** `R_n = Rmax(t_n) <= diam(t_n)`.

**(c)** For any nearest pair at `t`, `rho(t) <= diam(t) <= rho(t) + g(t)` with `g = gmin <= P/e`
(B5 section 4). So it suffices to bound `rho`. Claim: `rho(t) <= M := max(S, R(0), Sigma, L)` for
all `t`. Suppose some `T >= 0` has `rho(T) > M`. Then `T` is far (`rho(T) > S >= S1`), in a
component `C` of `F`. Let `s_1` be the left end of `C`: then `s_1 = 0` with `rho(0) = R(0)`, or
`s_1 > 0` and `Rmax(s_1) = S` (Lemma 2.3), so `rho(s_1) <= max(R(0), S) <= M`. Choose `s_2 > T`:

* if `C` has a right end `s_2`, then `Rmax(s_2) = S` (Lemma 2.3), so `rho(s_2) <= S <= M`;
* if `C` is unbounded, it contains every time after `T`, so it contains `s_2 > T` with
  `rho(s_2) <= L` (NFD: `liminf rho <= L`), and `L <= M`.

In both cases `rho(s_1), rho(s_2) <= M < rho(T)`, so the maximum of `Rmax` on `[s_1, s_2]`
exceeds both end values and exceeds `S` (as `rho(T) > M >= S`). By Lemma 2.4 it is a far turn with
`R_n >= rho(T) > Sigma`, contradicting `Sigma = sup R_n`. Program:
`an_interior_maximum_above_the_turn_bound_is_a_turn`,
`the_nfd_constant_L_is_retained_in_the_diameter_bound`,
`the_diameter_bound_inverts_to_a_radius_bound`. Hence `rho <= M`, and
`diam <= M + P/e`. QED

**Remark 4.2 (the equivalence is a relabelling).** (a) and (b) are the two directions of
`MG <=> BR`; (c) and (d) are `BR <=> bounded diameter`. None of (a)-(d) assumes `BR` as a
premise except to state the conclusion of the other side. In particular (a) needs `Sigma` to
produce `u*`: to know the margin one must already know the bound. So this is the same open
statement as the bounded half of the trichotomy, not a smaller problem. (This is B5 section 7(i).)

**Corollary 4.3 (kind O).** Under `Sigma = infinity` there are infinitely many far turns with
`R_n -> infinity`, and then `104 B_min/441 <= u_n R_n` and `limsup u_n R_n <= B_max`: `u_n` is of
order `1/R_n` from both sides, with pair-independent constants. So no inequality on `u` alone can
separate kind B from kind O (B5 Corollary 5.1).

## 5. Discharging the four B5 sorries

B5 rests on four `sorry`s: `far_set_components` (J1), `jacobi_radial_equation_at_a_turn` (J2),
`NB(d,S1)`, `ID`. They are placed as follows.

* **J1 (`far_set_components`).** Proved by hand in section 2 (Lemmas 2.1-2.4). No program checks
  the topology; the arithmetic is mechanised (`a_far_time_has_a_strict_nearest_pair`). It is a
  hand join, no longer an unproved `sorry`.
* **J2 (`jacobi_radial_equation_at_a_turn`).** Proved by hand in section 3 (Lemma 3.1). Hand join.
* **NB (`NB(d,S1)`): the exact-tail lemma.** Let `y` be an admitted start whose forward orbit is an
  infinite compact phase (`R <= S` for all `t >= 0`, no launch). Exactly one of:

  (i) a **hit**: some gap `< d` at a finite time (a finite witness);
  (ii) `NB(d,S1)(y)`: every gap is `>= d` for all `t` (a `Pi_1` statement).

  Under (ii) the nearest pair `P` is defined for all time, and its spin obeys
  `|ell_P(t)| >= sigma_0 > 0` for all `t` (`r2-g3-s2-tail-floor-invariant`). The **exact-tail
  lemma** ET is the statement that this decision is certified by the exact invariant
  `|ell_P| >= sigma_0 > 0`, not by a robust strict barrier. **`NB` is clause (ii) of ET**: it is
  exactly the tail decision, owned by the S2 / tail leaves, not a B5-specific gap.
* **ID: the next-launch lemma.** The nearest pair at the next outward crossing of `R = S` after
  the compact phase is a definite pair `p*`; equivalently the map from the re-entry box to `p*` is
  well-defined. This is `next_launch_pair_is_the_s2_all_time_conclusion`
  (`r2-g4-ledger-L4`, `b4-s2-tail-b4-finite-continuous-exit-and-pair-id`). **`ID` is exactly this
  lemma**: B5 removes the margin from the interface, not the pair identity.

Program: `NB_is_the_exact_tail_lemma`, `ID_is_the_next_launch_lemma` (the two remaining `sorry`s).

**What this does not do.** ET's clause (ii) and ID are open. Placing them does not prove them; it
says the B5 interface is completed by two named obligations of the S2 node, not by two new ones.

## 6. The S1 drift/admission compatibility (the B5 §7 proviso, checked)

B5 §7 left unchecked whether the S1 drift leaves can be fed by the turn margin `u*` instead of a
carried launch margin. The S1 consumers, read in full:

* **DR** (`b4-s1-excursions-dr-uniform`): a *per-excursion* drift bound
  `|a(t)-a(t0)| <= C_a S^{-3}`, `||s|(t)-|s|(t0)| <= C_s S^{-3/2}`, uniform in the turn radius `B`,
  the launch speed, the outer energy, the duration and the **trip index**. DR is an *input*, not a
  consumer of any margin; it asks for nothing but NOHIT and the outer data.
* **J-peri / launch margin** (`b4-s1-excursions-jperi-and-launch`): from a strict floor `delta` on
  the next inner period it produces a **fresh** launch margin
  `J >= (3/4) kappa (1 - d/a_lo) delta`, and the constant carries no trip index.
* **(FM)** (`b4-s1-excursions-fresh-common-margin`): clause (i-a) consumes `u*` at far turns;
  (i-b) is the fresh launch margin of J-peri; (i-c) is the bounded-window floor.
* **Theorem F** (`b4-s1-excursions-window-admission`): a launch with every gap `>= d` on the
  compact phase and `[t_L, t_L + T*]` is admitted with clearance `d_adm = (1-theta) d`; **only the
  window floor is read**, no launch margin and no switch count.

**Claim 6.1 (compatibility).** Every S1 consumer above is fed by the turn margin `u*` and the
bounded-window floor; **none needs a carried launch margin.**

Proof. (i-a): `u_n >= u*` gives `R - r <= B_max/u*`, a trip-index-free bound
(`the_turn_margin_feeds_the_radius_bound`). (i-b): the launch margin is read *fresh* from the exit
state by J-peri, `J >= (3/4) kappa (1-d/a_lo) delta`, a number with no `n`
(`the_fresh_launch_margin_has_no_trip_index`, `the_fresh_launch_margin_has_no_sum`). (i-c) and
Theorem F read only the bounded-window floor (`admission_reads_only_the_window_floor`). A carried
margin `j_{n+1} >= j_n - Loss`, `Loss = C S^{-3/2} > 0`, would run out: `j_n <= 0` once
`(n-1) Loss >= j_1` (`a_carried_margin_runs_out`). Since no consumer carries, none runs out.
QED

**What is still assumed.** (i) the bounded-window floor must be certified — that is the S2 input
(class C of the t1 ledger; the all-time version is `NB` / ET, section 5); (ii) DR and J-peri
themselves are named S1 steps (their constants are not re-derived here). Neither is a *carried
margin*; so the proviso "can the S1 leaves use the turn margin" is answered: **yes, for the turn
radius and the admission; the launch margin is fresh, and the residual is the floor (NB), not a
carry.**

## 7. Retirement of per_switch_loss_c and (Sw)

Because the compatibility of section 6 holds, no consumer of the margin that `D` needs carries a
per-switch quantity. Hence:

* **`per_switch_loss_c` is retired as an input to `D`.** The finite-segment switch budget
  (`r2-g3-s2-finite-segment-switch-budget`) counts switches, `N <= 1 + 2 V tau/((h-1)d)`, and that
  counting bound stays true; its per-switch loss `c` is simply not on the margin path
  (`b4-m2-transfers-dwell-and-reentry-interface` section A.6-A.7 gives the dwell `tau_h` and the
  count with hypotheses). The margin is read at turns (Theorem 4.1), not carried across switches.
* **(Sw) is retired as an input to `D`.** The 183 ungated levels (`s2-switch-gate-all-levels`,
  `m2-gate-exact-decision`) remain true facts about switch states: on each one some switch state has
  `u_Q < 0`. They are no longer on `D`'s path, because `D` reads `u` at far turns, and the turn
  state determines `R_n`, the pair, and `u_n` (Lemma 2.1 and Theorem 4.1), with no switch state
  entering.
* **Kept explicit.** What stays open is `NB` (ET) and `ID` (section 5), and DR / J-peri's
  constants (section 6). These are the exact residual inputs; `per_switch_loss_c` and (Sw) are not
  among them.

**Honest caveat.** Retiring these does not make kind B easier (Remark 4.2): the margin core is one
dichotomy, and the remaining piece is the bounded half of the trichotomy. The retirement moves the
route, not the difficulty. If a future consumer is found that *does* carry a margin, `per_switch_
loss_c` and (Sw) must be kept explicit for it; none is known among the S1, S2, M1, M2 consumers
read here.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m2-transfers-b5-interface-completion.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-b5-interface-completion.totum.py
```

Results, recorded exactly:

    b4-m2-transfers-b5-interface-completion: pinch, equivalence (L retained) and the S1
    compatibility checked; NB and ID named as the exact-tail and next-launch lemmas.
    ...: not finished (18 theorems; resting 2 on sorry, 15 on assumptions)

`--sorries` lists exactly two, both named in section 5:

    theorem 'NB_is_the_exact_tail_lemma'   NB(d,S1) = exact-tail lemma ...
    theorem 'ID_is_the_next_launch_lemma'  ID = next-launch lemma ...

No false claim; the 15 "resting on assumptions" rest on their `given` hypotheses, not on `sorry`.
J1, J2, J3, J4, J5 and J-S1 are hand or reading joins (section 1). No float run; every number is
exact. `general_theorem.totum.py` was not touched, so its `--sorries` check was not run. No node
closes; **`strict_closed = false`**.

## 9. Residual and summary

**Residual m2-transfers-r32 ("B5"): covered.** B5 is finished as an interface: the two technical
sorries J1, J2 are proved by hand (sections 2, 3); the equivalence `MG <=> BR <=> bounded
diameter` holds under NOHIT and NFD with the NFD constant `L` retained (Theorem 4.1); the two open
sorries `NB` and `ID` are identified exactly with the exact-tail lemma and the next-launch lemma
(section 5); the S1 drift/admission compatibility is checked (section 6); and `per_switch_loss_c`
and (Sw) are retired as inputs to `D` (section 7).

**Proved (conditional on J1-J5):** the far set has no kinks (Lemmas 2.1-2.4); the Jacobi radial
identity at a turn (Lemma 3.1); `MG <=> BR <=> bounded diameter` with `L` (Theorem 4.1);
kind-O pinch (Corollary 4.3); the S1 compatibility (Claim 6.1); the carry runs out, the fresh
margin does not (section 6 arithmetic).

**Not proved, and named:** `NB` / ET and `ID` (the open S2 core); DR and J-peri's constants; the
`S1`, `S2`, M1, M2 nodes stay open. The equivalence does not prove boundedness for any rational
start.
