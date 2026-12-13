# b4-m2-transfers-general-fate-assembly: the general-fate verdict for every exact start at energy 0 or below

Group **m2-transfers** (node M2 and its cross-node assembly), residual id **m2-transfers-r41**
(the parent `the_end_state` turn step and the general theorem). Kind: integration (a routing
theorem, up to named hand joins). Files: this note and
[`b4-m2-transfers-general-fate-assembly.chem.py`](b4-m2-transfers-general-fate-assembly.chem.py)
(12 theorems; `--sorries` lists the three named steps below).

**Status: proved-conditional.** The routing is a proven case logic: for every exact start at
energy 0 or below, exactly one of five verdicts holds, and the cross-node implications are
stated exactly. Every node obligation it uses is **open**. `strict_closed` is **false**: the
node outputs enter as interface hypotheses (section 5), and three unshown steps stay named
`sorry` (T3 coverage, the frozen Case-II remainder, the H interface). **No node closes, and no
rational start is decided.**

The point of this leaf: an M2 reduction (`m2-frozen-reduces-to-M1`, `m2-band-transfer`) or an O
refutation is **not** a closure of the general theorem. B, P and O are separate nodes; a diameter
bound on a subfamily is not the trichotomy; and the frozen Case-II exchange is a distinct deep
subproblem. This file assembles the whole verdict so that no such partial result can be
misreported as D.

## 1. Statement

Fix `G = 1`, exact rational masses `m_1, m_2, m_3 > 0`, an exact rational start with the centre
of mass at rest, the hit distance `d > 0` and the section `S1` of
[`the_end_state`](../../the_end_state.chem.py). The forward solution is defined until a hit;
`NOHIT(d)` means every gap is `>= d` for all `t >= 0`. `E` is the total energy and
`diam(t)` the largest of the three gaps.

> **Theorem (general-fate assembly).** For every exact start with `E <= 0`, exactly one of the
> five verdicts below holds. Each verdict is decidable in finite time **given** the node
> outputs of section 5; the routing itself is proved here.

| Verdict | Meaning | Where it comes from |
| --- | --- | --- |
| **HIT** | some two come within `d` at some time | F2 (general theorem part 3) |
| **ESC+** | no hit, one body leaves the other two with speed `>= v* > 0` | F2 (general theorem part 3) |
| **B** | no hit, no ESC+, `sup_t diam(t) < infinity` | A, S1/S2, R, M0/M1/M2 |
| **P** | no hit, no ESC+, `sup diam = infin` and `liminf diam = infin` | P1/P2/P3, F3 at `E = 0` |
| **O** | no hit, no ESC+, `limsup diam = infin` and `liminf diam < infin` | O1/O2/O3 |

The verdict is the general theorem's own classification
([`what_goes_on_for_ever_is_one_of_three_kinds`](../../general_theorem.chem.py), part 4), with
its two positive answers (`HIT`, `ESC+`) separated first and the residual three (`B`, `P`, `O`)
split by the order of `diam`. The statement is exactly `what_is_left_is_open`'s request, made
total and exclusive.

## 2. The energy trichotomy, and the terminal verdicts

By F1 (exact sign of `E`), every start is `E > 0`, `E = 0`, or `E < 0`, exclusively. `E > 0` is
**out of scope** here: the general theorem part 2 already ends for every such start
(`above_zero_energy_the_method_ends`). So the lemma is stated at `E <= 0`, i.e. `E = 0` or
`E < 0` (program `A1`).

`HIT` and `ESC+` are **terminal**: both are decided from the motion alone, by F2
(`by_any_time_there_is_an_answer`, `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`),
at any energy, and both are incompatible with `NOHIT`, which the other three require. So the
order is: a hit ends it; a leaver with speed to spare ends it; otherwise `NOHIT` and no
speed-to-spare, and the energy is `<= 0` (program `A2`, `A3`).

A positive-speed departure forces `sup diam = infin` (a gap grows at least as `v* t`), so `B` is
disjoint from `ESC+`; and `B` is disjoint from `P` and `O` by the definition of `sup diam`
(program `A3`).

## 3. Totality and exclusivity (the partition)

Write the limit pattern `(sup diam, liminf diam)` in `[0, infin]`. Since `liminf <= sup`, the
admissible patterns are `(finite, finite)`, `(infinite, finite)`, `(infinite, infinite)`.
Define `B = (sup diam finite)`, `O = (sup diam infinite and liminf diam finite)`,
`P = (liminf diam infinite)`. Exactly one holds for each pattern — this is pure order logic on
three patterns (program `A2`, mirroring
[`b4-r-return-diameter-trichotomy-assembly`](b4-r-return-diameter-trichotomy-assembly.md)
section 5). Adding `HIT` and `ESC+` as terminal branches makes the five-way split total and
exclusive (program `A2`, `A5`).

The identification with the general theorem's kinds is section 5 of the R assembly and is not
repeated here: `B <=>` `RETURN and inf_n u_n > 0`, `P <=>` `not RETURN`, `O <=>` `RETURN and
inf_n u_n = 0`, under `NOHIT` and no speed-to-spare.

## 4. Zero energy

At `E = 0` the bounded case is empty: `fact_what_is_left.what_is_left_at_zero_energy` shows the
size grows without bound and no one leaves with speed to spare. So an `E = 0` start with no hit
and no `ESC+` has `sup diam = infin`, i.e. its verdict is `P` or `O`, never `B` (program `A4`,
`A5`). The clearance at `E = 0` is F3's obligation and is **open**
(`f3_clearance_of_parabolic_orbits`, section 5); the assembly states the exact interface but
does not discharge it.

## 5. The cross-node implications, and the interfaces

Each node output enters as an interface hypothesis. None is proved here. The exact statement of
each is what the corresponding fleet must deliver.

| Node | Interface (what it must output for this start) | Status |
| --- | --- | --- |
| **F1** | the exact sign of `E` (rational radical test) | open; a1–a7 |
| **F2** | hit detection and positive-speed-leaver detection | open; general theorem part 3 |
| **F3** | at `E = 0`: no hit and no speed-to-spare `=>` grows without bound, with clearance | open (`f3_clearance_of_parabolic_orbits`) |
| **A** | admission of the start into whatever invariant family is used | open; no single `admiss(x)` |
| **S1/S2** | the gap floor `>= d` on every excursion and on the compact tail | open; DR, spin floor, Q_II |
| **R** | no last outward leg with no return, or a global radius bound | open; grid route dead |
| **M0/M1/M2** | one common margin on all turns (M2: across pair changes) | open; hard cores c1/c2 |
| **P1/P2/P3** | locate the last outward leg, exact equality at the escape threshold, clearance | open; hard core c3 |
| **O1/O2/O3** | infinitely many safe returns with a divergent peak subsequence, transitions validated | open; O is `Pi_2` |
| **T1/T2** | every accepted certificate is sound and checked in finite time | open; ledger |
| **T3** | every rational input has such a certificate | **open; hard core c4** |

**The implication `A ∧ S1 ∧ S2 ∧ R ∧ M0 ∧ M1 ∧ M2 => B`.** This is section 2 of
[b4-r-return-diameter-trichotomy-assembly](b4-r-return-diameter-trichotomy-assembly.md)
(the bounded-diameter equivalence, direct, no H) together with the admission and floor of
A, S1 and S2. The M2 part is **not an extra obstruction**: by CORE-c5-s2tail B2/B4/B5 the switch
drops out of the margin interface, so the M2 carry is the same dichotomy as M1 (section 6).

**The implications for P and O.** `P1 ∧ P2 ∧ P3 => P` and `O1 ∧ O2 ∧ O3 => O` are the node
outputs; the assembly only routes them. `P` needs the equality at the escape threshold (no open
test certifies it — `p2-no-algebraic-certificate`) and `O` needs a rational start in the
oscillatory set, which no leaf produces (`CORE-c5-s2tail`, `o7`).

## 6. The M2 content: the gate-free turn dichotomy and the frozen Case-II exchange

This is why the lemma sits under group m2-transfers.

**(a) The gate-free turn dichotomy (B4/B5).** Beyond `S1` the nearest pair is strict and locally
constant (`b4-r-return-diameter-trichotomy-assembly` section 3, from CORE-c5-s2tail B5). So no
maximum of `R` sits on a switch, and the switch state is out of the margin interface. At every
turn the sandwich of
[b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md) (E1, E2) gives

    c B_min <= u_n R_n <= C B_max,   c = 275/686,   C = 345/343,

independent of the pair label. Hence `sup_n R_n < infinity <=> inf_n u_n > 0`, i.e. bounded turn
radii `<=>` a common margin `<=>` `B` (program `A7`). **M2 adds no independent obstruction beyond
R and O**: the strategy "decide bounded turn radii versus kind O directly" is exactly the split
`B` versus `O`, with `P` as the third node.

**(b) The frozen Case-II exchange is a distinct deep subproblem.**
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) shows that in Case II
(`d > G0` and `2 W d <= m_i m_j`) the diameter bound of note 107 section 4 **fails**: the exact
start `m = (1, 1, 1/100)`, `d = 1/1000`, collinear, is safe for all time with `R(t) >= 1 + 3t/2`
and pair gap in `(1/500, 1/250)`. Its verdict is therefore **ESC+**, not `B` — no inequality on
`(masses, W, L, d, gate)` alone bounds its diameter (program `A6`). Case II also needs a heavy
middle body: `d > G0` and `2 W d <= m_i m_j` force `m_i > 2 m_k` (program `A6`). What remains of
Case II after the escaping orbits are removed is **M1 for one fixed pair** — the named open step
`m1_fixed_pair_diameter`, together with `Q_II` ("is kind O empty in Case II?", `CORE-c5-s2tail`).
Both are named `sorry` here (`S2`). This is the group's genuine deep core, and the assembly
leaves it open rather than absorbing it into a routing case.

**(c) Handover gates.** The note-107 gate freezes the order of the two inner gaps; on the gated
levels the ij-to-ik change never happens as a change of assignment
(`s2-switch-certificate-carry` Theorem A), so M2 is vacuous there; on the 183 ungated levels no
state-function margin exists, which is why the sandwich (a) reads the radius, not the switch
state. Neither affects the routing: the verdict depends on `sup diam`, not on the gate outcome.

## 7. Termination and coverage

T1 (soundness of every accepted certificate) and T2 (finite checking, dovetail) are node
outputs; given them, the routing is finite: at most one sign test (F1), then a hit test, then a
speed test (F2), then the order of `diam` (program `the_assembly_routes_every_start_to_one_verdict`).
T3 — that such a certificate exists for **every** exact rational start — is the hard core c4 and
stays **open**, named `S1`. The assembly proves the routing is total **given** T3; it does not
supply T3.

## 8. The H interface (left open)

H is used **only** through its exact stated interface: H supplies a family of starts and a
number `D_max` with `sup_t diam <= D_max` on the family. Given that, section 2 (direction `=>`)
of the R assembly gives the margin `u* = 104 B_min/(441 D_max) > 0` at every far turn and
`RETURN`, hence the verdict `B` on the family. The interface is named `S3` and is **open**,
owned by the H fleet (`worktrees/h-polar-leaves`). Nothing here closes H, and H does not supply
S, T2 or T3 (`LEAF_B.md`). No obligation of this lemma is left open by leaving H to that fleet;
the only other open items are `S1` and `S2`.

## 9. Sources, with read status

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (whole tree), `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (§7, §11) | read |
| `general_theorem.chem.py` lines 1–120, 250–347 (the four parts, the kind definitions, the sole `sorry`) | read |
| `m2-turn-margin-formula.md`, `m2-frozen-reduces-to-M1.md`, `m2-band-transfer.md`, `m2-infinite-switches-time.md`, `s2-jacobi-change-map.md` | read in full |
| `b4-m2-transfers-uniform-turn-sandwich.md` / `.chem.py`, `b4-m2-transfers-orbit-level-carry.md`, `b4-r-return-diameter-trichotomy-assembly.md` / `.chem.py` | read in full |
| `CORE-c2-m1.md`, `CORE-c5-s2tail.md` | read in full |
| chemlean `docs/specs/language.md` | read in full |
| GMPS (arXiv 2207.14351), Zhao (CPAM), Fejoz 2002, Herman (ICM 1998), Chazy, Marchal–Saari 1976, Sitnikov, Alekseev, Moeckel | **quoted, not read.** Named only where an open item lives (sections 5, 6). Nothing here rests on them. |
| notes 107, 108, 92, 180, 41, 37, 183, 184, 187 | **quoted, not read here**; taken over through the leaves above that mark them read or hold them as a named `sorry`. |

No outside paper is used. No float run is used in any claim.

## 10. Joins no program checks

chemlean checks only exact scalar arithmetic and finite case logic. The following are hand joins:

1. **J-def.** The verdicts, `diam`, `NOHIT`, `RETURN`, `u`, `turn`, `S1` are as `LEAF_B.md` and
   the R assembly define them.
2. **J-F.** The node outputs of section 5 are the facts the general theorem and the node fleets
   deliver (F1/F2/F3, A, S1/S2, R, M0/M1/M2, P, O, T). The program takes them as the hypotheses
   of `the_assembly_routes_every_start_to_one_verdict`.
3. **J-map.** The general theorem's kinds (part 2) and its part-4 split map onto the five
   verdicts as in section 5. By reading the docstrings of `above_zero_energy_someone_leaves`,
   `what_goes_on_for_ever_is_one_of_three_kinds` and `fact_what_is_left`.
4. **J-seq.** The step from the pointwise statements to `sup`, `inf`, `limsup`, `liminf` of
   `diam`, including the empty and finite cases (R assembly section 5).
5. **J-H.** The H interface of section 8; the diagonal identification `diam = R` on the family.

## 11. What the program checks, and its exact results

```
$ uv run chemlean three_bodies/leaves/b4-m2-transfers-general-fate-assembly.chem.py
assembly: ok
...: not finished (12 theorems; resting 3 on sorry, 2 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-general-fate-assembly.chem.py
assembly: ok
...: not finished (12 theorems; resting 3 on sorry, 2 on assumptions)
  S1_T3_every_rational_start_has_a_verdict   (T3 coverage; open)
  S2_the_frozen_case_two_remainder_is_M1     (m1_fixed_pair_diameter and Q_II; open)
  S3_the_H_interface_family_diameter_bound   (H family; open, H fleet)
```

Checked exactly, no `sorry`: the energy trichotomy at `E <= 0` (`A1`); the five verdicts total
and exclusive over the finite order patterns, with HIT/ESC+ terminal (`A2`,
`the_assembly_routes_every_start_to_one_verdict`); bounded excludes speed-to-spare (`A3`); zero
energy is never bounded (`A4`); the general-theorem outcome table maps onto the five verdicts
(`A5`); the frozen Case-II start's exact constants (`A6`); and the gate-free turn-dichotomy
constants `275/686`, `345/343` with both division directions (`A7`). No float is used; every
example is an exact rational. `ruff check` and `ruff format --check` are clean.

## 12. What closes, and what remains

**Shown.** The routing: for every exact start at `E <= 0`, exactly one of HIT, ESC+, B, P, O holds;
the terminal character of HIT and ESC+; the zero-energy exclusion of B; the general-theorem
mapping; the M2 turn dichotomy; and the frozen Case-II escape.

**Open, named.** `S1` T3 coverage (every rational start has a certificate — c4); `S2` the frozen
Case-II remainder (`m1_fixed_pair_diameter`, `Q_II`); `S3` the H interface. All node outputs of
section 5 are open. **No node closes; no rational start is decided.** Under the strict rule (`no
sorry`, `no read-only join`, `no open reduction`, every leaf second-checked) this node is **not
closed**; the assembly is `proved-conditional`. The residual id covered is `m2-transfers-r41`.

**Why this matters for the group.** `m2-frozen-reduces-to-M1` reduces Case II to M1, and
`m2-band-transfer` shows an orbit-level margin carry is at least as strong as node B and node O.
Neither closes D, and neither closes M2. This file records that explicitly: the M2 verdict is one
of five, produced by the routing, with the frozen exchange as a separate open subproblem and H as
an exact, still-open interface.
