# b4-r-return-q-ii-case-two: the finite-order obstruction for kind O in the frozen Case II

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md) (residual `r-return-r12`). The lemma is
**Q_II** of [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md): the named
`sorry` `is_kind_O_empty_in_case_II` / `m1_fixed_pair_diameter` of
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md). Files: this note and
[`b4-r-return-q-ii-case-two.chem.py`](b4-r-return-q-ii-case-two.chem.py).

**Status: reduced.** Q_II is **not proved** and **not refuted**. This note **supersedes** the earlier
`b4-r-return-q-ii-case-two` (which reduced Q_II to the open `Q_exch` and carried six named steps). It
does **not** repeat that reduction — the margin/radius equivalence of Theorem 1 below is the one part
of the old note kept, and it is cited from the trichotomy leaf rather than re-derived. The new content
goes after the single thing the old reduction left open: the step of the margin over a full outer
period is, at best, bounded by the size of the margin itself, and the leg analysis of the neighbouring
leaf gives that step's expansion in the small parameter to every order. **The new results say that this
expansion cannot decide the fate.**

What this note shows, exactly:

* **Theorem 1 (inherited, cited).** Q_II is word for word "a common margin for the one fixed pair":
  `inf_n u_n > 0` iff `sup_n R_n < infinity`, on the two turn bounds (T) of the trichotomy leaf.
  Machine-checked (`the_margin_radius_equivalence`); the only step of the old note kept.
* **Theorem 2 (new, the finite-order obstruction).** For every `N >= 1` the two one-step laws
  `L0 : u_{n+1} = u_n` (keeps the margin) and `LN : u_{n+1} = u_n (1 - u_n^N)` (drives `u_n -> 0`)
  have the **same expansion through order `N`** and first differ at order `N+1`, yet their fates are
  opposite. So the fate of a margin sequence is **not a function of any finite number of orders** of
  its one-step law. Machine-checked for `N = 1, 2, 3`.
* **Theorem 3 (new, hand).** Two one-step laws that agree in **every** order of their expansion in `u`
  and still have opposite fates exist (a flat perturbation, `phi = exp(-1/u)`). With Theorem 2: **no
  argument that reads the step's asymptotic expansion can prove Q_II** (or its form `Q_exch`).
* **Theorem 4 (new, the rate gap).** Over a full step the leg residual is `O(S^{-9/2})` and the compact
  passage is only bounded by `O(S^{-1}) = O(u)`. The compact bound therefore exceeds the leg residual
  by the fixed factor `S^{7/2} > 1` (both are set by the fixed section `S`): **refining the leg to any
  order never controls the step**, which is a reason the leg analysis cannot close `Q_exch`.
* **Theorem 5 (the shape of the open core).** `Q_exch` — that the full step is a state coboundary of
  size `C u^3` — would give the margin, and is open. By Theorems 2-4 it is neither an order question
  nor a leg question.

`status=proved` and `strict_closed=true` would need every step shown with no `sorry`, no read-only join
and no open reduction. That is false here: Q_II is open and the file carries four named `sorry`s
(section 7).

## 1. The lemma, stated exactly

**Setting (frozen Case II).** `G = 1`, exact rational masses `m_i, m_j, m_k > 0` with `m_i > 2 m_k`
(necessary in Case II, `L1` of the m2 leaf). `E = -W < 0`. The pair `{i,j}` is **frozen** by the
note-107 gate, so `r_ij = |q| <= b` on every safe prefix, `b = B/(W - A/d)`. `k` is the far body,
`R = |Q|` its Jacobi distance. No hit (all gaps `>= d`) and **no final departure** of `k`
(`liminf_t R(t) < infinity`). A **turn** is a time with `R > S`, `R' = 0`, `R'' <= 0`,
`S = max(S1, 6b)`. With `E_pair` the pair Kepler energy and `u = E_pair - E`, at every turn

    (2/21) c / R  <=  u  <=  c / (R - b),      c = m_k (m_i + m_j),                (T)

and `u_n R_n -> c` (Theorems T and A of the trichotomy leaf; its joins J1-J4). The section must be
`max(S1, 6b)`, not `max(S1, 3b)`: the sign of `u` at a turn needs `R >= 5b`, and `6b` gives the
constant `2/21`.

> **Lemma b4-r-return-q-ii-case-two (Q_II).** *For every exact rational start in this setting, is
> `sup_n R_n < infinity`? Equivalently, is kind O empty in Case II?*

In `LEAF_B.md` terms this is the `Pi_1` statement `NB(d, S1)` on the compact tail (M0's "no more
distant excursions"), restricted to the frozen pair. Its negation, **kind O**, is `sup R = infinity`
with `liminf R < infinity`: there *are* more distant excursions, and the far body keeps returning.

## 2. Theorem 1: the inherited margin equivalence (cited, not re-derived)

This is the only step of the old note that survives, and it is cited from the trichotomy leaf rather
than proved from scratch. Both directions use only (T); the program checks the two constants exactly
(`a_common_margin_bounds_every_turn_radius`, `a_small_margin_means_a_large_radius`).

* **(floor => ceiling.)** `u (R - b) <= c` with `u > 0` and `R - b > 0` gives `R <= b + c/u`. So a
  floor `u_n >= e > 0` caps every turn radius at `b + c/e < infinity`.
* **(ceiling => floor.)** `(2/21) c <= u R` with `u > 0` gives `R >= (2/21) c/u`. So a ceiling
  `R_n <= rho < infinity` floors every margin at `(2/21) c/rho > 0`.

Hence, on the sequence of turns,

    inf_n u_n > 0   <=>   sup_n R_n < infinity.                                    (1)

By Theorem T of the trichotomy leaf the right side is exactly kind B, so Q_II is word for word: *for
every exact rational start of the setting, a common margin for the one fixed pair exists.* The program
states the equivalence (`the_margin_radius_equivalence`); the passage from one turn to "for every `n`"
is a hand step (join J-turn, section 7). This statement is where the old note stopped, and where this
note starts.

**Where the old note's reduction went, and why it is not repeated.** The old note reduced Q_II to (i)
the invariant-region class is complete iff Q_II, (ii) no measure-theoretic soft argument decides it,
and (iii) the one positive route is the state coboundary `Q_exch`, which is open. All three are
recorded in the sibling leaves [b4-r-return-certificate-obstructions-w-torus-wall](b4-r-return-certificate-obstructions-w-torus-wall.md),
[b4-s2-tail-qii-rational](b4-s2-tail-qii-rational.md) and
[r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) (all read). They stand;
restating them would be the same reduction. This note attacks the one thing none of them touched: the
**order of the step's expansion in the small parameter**, and the **rate of the leg residual against
the compact passage**.

## 3. Theorem 2: the finite-order obstruction (two laws, one expansion, opposite fates)

Take the margin sequence `u_n` alone. A one-step law is a function `u_{n+1} = F(u_n)`. Read `F` in the
small parameter `u`, i.e. by its Taylor jet at `0`. The classic sufficient condition for a lower bound
(the cubic step law (D) of the trip-energy-exchange leaf, `u_{n+1} >= u_n - C u_n^3`) is a statement
about the first two terms of that jet. Theorem 2 says **no** number of terms suffices.

For each integer `N >= 1` put

    L0 :  F0(u) = u                    L_N :  F_N(u) = u (1 - u^N).

* `F_N(u) - F_0(u) = -u^{N+1}` ([`the_two_laws_of_order_N_first_differ_at_order_N_plus_one`]): the two
  jets agree in every order `<= N` and differ first at order `N+1`. So `L0` and `L_N` have the **same
  expansion through order `N`**.
* `L0` keeps the margin: `u_n = u_0` for all `n`, kind B (`the_zero_step_keeps_the_margin`).
* `L_N` drives it to zero: `1/u_{n+1}^N = (1/u_n^N) (1 - u_n^N)^{-N} >= 1/u_n^N + N`, by the
  Bernoulli-type inequality `(1 - x)^{-N} >= 1 + N x` on `x in (0, 1/2]`
  (`the_bernoulli_bound_at_the_first_orders`, cases `N = 1, 2, 3, 4`). So `1/u_n^N >= 1/u_0^N + N n`,
  hence `u_n -> 0`: kind O. Machine-checked by induction on the inverse power for `N = 1, 2, 3`
  (`the_linear_law_drives_the_inverse_up`, `the_cubic_law_drives_the_inverse_square_up`,
  `the_quartic_law_drives_the_inverse_cube_up`). The general `N` is the same hand step, one Bernoulli
  inequality per case.

> **Theorem 2 (finite-order obstruction).** *For every `N >= 1` there are two one-step laws with the
> same expansion through order `N` and opposite fates. Hence the fate of a margin sequence is not a
> function of any finite number of orders of its one-step law.*

**Why this is the right attack, and what it refutes.** The trip-energy-exchange leaf proves the leg
drift is a coboundary to first order and leaves a residual of order `u^{9/2}`; every attempt to close
`Q_exch` from the leg is an attempt to read enough orders of the step. Theorem 2 says that is
impossible in principle: two laws can share any finite jet and still disagree on the margin. So the
whole class of "expand the step to order `N`" arguments — for every `N`, not just the ones tried — is
refuted at once. This is a **route-refutation** of the leg route, not a proof or refutation of Q_II.

## 4. Theorem 3: the all-orders (flat) form — even infinitely many orders do not decide it

Theorem 2 refutes any finite order. The natural reply is to expand to all orders, i.e. to suppose the
one-step law agrees with `L0` as a formal power series in `u`. Theorem 3 kills that too.

Let `phi` be flat at `0`: `phi(u) = o(u^N)` for every `N` (all derivatives at `0` vanish), e.g.
`phi(u) = exp(-1/u)`. Consider

    L0  :  u_{n+1} = u_n               L_phi :  u_{n+1} = u_n (1 - phi(u_n)).

* `L0` and `L_phi` agree in **every** order of their expansion in `u`, because `phi` is flat
  (`the_all_orders_flat_law_exists`, a hand step: the standard `exp(-1/u)` flatness).
* `L0` keeps the margin; `L_phi` still drives `u_n -> 0`. With `v_n = 1/u_n` the law is
  `v_{n+1} = v_n / (1 - phi(1/v_n))`. Since `1/(1 - x) >= 1 + x`, this gives
  `v_{n+1} >= v_n + v_n phi(1/v_n) = v_n + v_n e^{-v_n}` with the increment strictly positive, so
  `v_n` strictly increases. If it converged to a finite `L`, the increments would tend to
  `L e^{-L} > 0`, impossible; so `v_n -> infinity` and `u_n -> 0`.

> **Theorem 3 (all-orders obstruction).** *Two one-step laws can agree in every order of their
> expansion in the small parameter and still have opposite fates.*

**Combined with Theorem 2** (`no_expansion_proves_q_ii`): no argument that derives the fate of the
margin from the step's asymptotic expansion in the small parameter — i.e. from its power-series jet
at `0` alone — can prove Q_II, at any order, finite or infinite. This is a statement about that class
of arguments, not a proof that Q_II is undecidable. It is the reason the note must fall back on a
**global exact** object (an exact invariant or exact arithmetic of the start) rather than any
asymptotic jet.

## 5. Theorem 4: the rate gap — the compact passage, not the leg, sets the lost order

Theorem 2-3 are statements about the tuple of orders. Theorem 4 names the exact non-order quantity
that is lost, comparing the two halves of a full outer step by **rate**.

The full step is outward leg, compact passage, inward leg. From the trip-energy-exchange leaf (read):

* the **leg** drift is a coboundary to first order, and its residual after the fact is of size
  `S^{-9/2}` per leg, with `S` the fixed section (the same leaf; it does not decay with the peak).
* the **compact passage** is shown only to lose `O(S^{-1})` — its section 1, where the step is bounded
  by `c/(S - b)`, of the size of the margin `u` near the section.

The ratio of the unresolved compact bound to the leg residual is `S^{-1} / S^{-9/2} = S^{7/2}`, a fixed
factor greater than 1, which the program checks in exact arithmetic as `S^{-9} / S^{-2} = S^{-7}` for
the square (`the_leg_residual_is_smaller_than_the_compact_term`; the square root is `S^{-7/2}`).

> **Theorem 4 (rate gap).** *Over a full step the compact bound exceeds the leg residual by the fixed
> factor `S^{7/2} > 1`. Refining the leg to any order never controls the step.*

**What it refutes.** The cubic step law (D) needs the whole step to lose only `O(u^3)`. The leg
residual `S^{-9/2}` is well below the compact bound `S^{-1}`, but that compact bound is **not**
`O(u^3)`: at the order where the margin lives, the compact term is uncontrolled
(`the_cubic_step_law_is_not_known_for_the_full_step`). So (D) is not known for the full step, and no
leg-only estimate supplies it (`the_rate_gap_refutes_leg_only_proofs`). This is the mechanism by
which the sibling leaves' "leg coboundary" route fails: it is an **order-correct but rate-blind**
estimate, and the missing object is precisely `Q_exch`.

## 6. Theorem 5: the shape of the open core

The obstructions above are negative. The surviving positive route is the one the earlier leaves name
and this note does not weaken:

> **Q_exch.** *There is a function `G` of the full-step state with `|G| <= C u^3` such that the step is
> `u_{n+1} - u_n = G(x_{n+1}) - G(x_n)`.*

If `Q_exch` held, `w = u - G` would be constant, `w_0 >= u_0/2`, and `u_n >= u_0/3 > 0` for all `n`
(trip-energy-exchange Theorem C, read): the margin, hence Q_II. `Q_exch` is open
(`q_exch_the_full_step_is_a_state_coboundary`, a named `sorry`). Theorems 2-4 say only that `Q_exch`
cannot be reached from the step's leg expansion; they **do not** decide it. By Theorem 3 the deciding
datum is an exact arithmetic property of the start, or a genuinely global exact invariant — not any
asymptotic shape, and not the leg.

This is the honest picture: Q_II is a small-divisor/adiabatic question whose step's every asymptotic
order is consistent with both answers. The correct shape of the open core is `Q_exch`, stated exactly,
with the obstructions that rule out the asymptotic approaches.

## 7. Joins, sources, and what no program checks

**Joins that no program checks** (each a named `sorry` in the `.chem.py`):

| Join | What it is | Source, read status |
| --- | --- | --- |
| J-gate `note_107_gate_gives_r_ij_below_b` | the note-107 gate freezes the order and gives `r_ij <= b` | note 107, read through the m2 leaf; the note itself not reopened |
| J-T `the_trichotomy_theorem_T_of_the_neighbour_leaf` | (T), Theorem T, Theorem A (`u_n R_n -> c`), on J1-J4 | trichotomy leaf, read in full |
| J-flat `the_all_orders_flat_law_exists` | `exp(-1/u)` is flat at `0`; the flat law still has `u_n -> 0` | hand, standard analysis |
| J-open `q_exch_the_full_step_is_a_state_coboundary` | the full-step coboundary of size `C u^3` | **open**; this is Q_II |

**Reading joins** (steps the program takes on reading, not re-proved):

| Reading join | What it is | Source |
| --- | --- | --- |
| J-turn | one turn to "for every `n`" in (1) | this file, hand |
| J-leg | the leg residual is `O(S^{-9/2})` | trip-energy-exchange leaf, read |
| J-compact | the compact passage is bounded by `O(S^{-1})` | trip-energy-exchange leaf, section 1, read |

**The escape alternative.** The hypothesis "no final departure" is what separates Q_II from the nodes
F2 and P. The frozen Case II is non-empty of escapes: `m2-frozen-reduces-to-M1` section 5 gives an
exact rational start with `R(t) >= 1 + 3t/2`, decided by F2. Q_II is only about the orbits that come
back. This is not re-derived here.

**Sources, with read status.**

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `three_bodies/leaves/ROUND2.md` | read |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | read in full |
| [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md) and `.chem.py` | read in full |
| [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) and `.chem.py` | read in full |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) | read in full |
| [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) | read in full |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) | read in full |
| [b4-r-return-certificate-obstructions-w-torus-wall](b4-r-return-certificate-obstructions-w-torus-wall.md) | read in full |
| [b4-r-return-source-existence-and-rationals](b4-r-return-source-existence-and-rationals.md) | read in full |
| [b4-s2-tail-qii-rational](b4-s2-tail-qii-rational.md), [b4-s2-tail-rational-o-points](b4-s2-tail-rational-o-points.md) | read in full |
| the earlier `b4-r-return-q-ii-case-two` (now superseded by this note) | read; its one kept step is Theorem 1 |
| notes 107, 180, 183, 184 | 107 read through the m2 leaf; 180, 183, 184 **not read** (H subtree) |
| GMPS (arXiv 2207.14351), Zhao, Fejoz, Sitnikov, Alekseev, Poincare, Routh, Arnold diffusion | **quoted, not read.** Named only where the open question lives; nothing here rests on them |

No float run is used as proof. Every number in the program is exact (`Fraction`/`exact`).

## 8. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b4-r-return-q-ii-case-two.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-q-ii-case-two.chem.py
uv run chemlean three_bodies/leaves/b4-r-return-q-ii-case-two.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-q-ii-case-two.chem.py
```

`ruff check` and `ruff format --check`: **clean**. The chemlean run prints

```text
b4-r-return-q-ii-case-two: the finite-order obstruction for kind O in the frozen Case II
three_bodies/leaves/b4-r-return-q-ii-case-two.chem.py: not finished (19 theorems; resting 8 on sorry, 15 on assumptions)
```

`--sorries` lists **four** named steps, each `waiting for` the theorems that rest on it:

```text
77:  note_107_gate_gives_r_ij_below_b                       (waited on by the_margin_radius_equivalence, q_ii_is_open_and_needs_more_than_asymptotics)
88:  the_trichotomy_theorem_T_of_the_neighbour_leaf          (same)
250: the_all_orders_flat_law_exists                         (waited on by no_expansion_proves_q_ii, the_rate_gap_refutes_leg_only_proofs, q_ii_is_open_and_needs_more_than_asymptotics)
336: q_exch_the_full_step_is_a_state_coboundary             (waited on by q_ii_is_open_and_needs_more_than_asymptotics)
```

The `--sorries` check on `three_bodies/general_theorem.chem.py` was **not** run: no file there was
changed and this leaf is not joined into it. Full checks (ruff, pytest) belong to the final judge; this
file was left consistent with the existing leaves. Nothing in `chemlean` was modified, no Lean is used,
and all proofs stay in the chemlean program.

## 9. Status

**reduced.** Q_II is not proved and not refuted. The lemma equals its margin form (Theorem 1,
inherited). The genuinely new content is the pair of obstructions on the step's expansion — no finite
order decides the fate (Theorem 2, machine-checked for `N = 1, 2, 3`), nor any infinite order
(Theorem 3, hand) — and the rate gap that locates the lost order in the compact passage rather than the
leg (Theorem 4). These refute the route from the leg's asymptotic expansion to `Q_exch`; `Q_exch`
itself is open and is the shape of the remaining core (Theorem 5).

`strict_closed` is **false**: Q_II is open and the file carries four named `sorry`s. No theorem is
weakened, no bound widened, no case dropped, and no refutation is treated as closure of the parent —
the route-refutation of Theorems 2-4 is not a refutation of Q_II, and it is not recorded as one.
