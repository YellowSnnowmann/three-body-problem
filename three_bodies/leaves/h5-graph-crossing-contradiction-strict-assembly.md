# h5-graph-crossing-contradiction-strict-assembly: why the child cannot be closed

Date: 2026-12-14. Assembly author's report for the canonical child
**h5-graph-crossing-contradiction** of parent **H5**. **No consumer program is
written.** The child cannot be made strict by composing existing strict results,
so a `.chem.py` here would be a fake consumer. This file classifies the child
exactly and lists what remains. No existing proof, program, ledger or chemlean
file was edited; no new chemlean rule is used; nothing is committed.

## Classification: `math-open`

The child is **not** `strict`, and it is not closable by a missing chemlean
feature alone. The exact classification is `math-open`.

- [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md) line 240 tags the child
  `EH EL SJ OT`: events-happen, exp-log, source-join, other.
- The same map lists it at lines 76 and 106 under "Still blocked by
  `math-open`/`other` even if filled". So filling the named chemlean features
  would not close it.
- [H-README.md](H-README.md) line 185 records the leaf as `proved-conditional`
  with two `sorry`, joins Z1 to Z6 and P1 to P5, and calls Z4 the weakest.
- The child `.md` says the same in its header: every step is shown **from the
  hypotheses** Z1 to Z6 and P1 to P5, and those hypotheses are statements of
  notes 184 and 185 that no program checks.

The child is therefore open mathematics and open reading, not merely an
unavailable chemlean rule.

## The exact child statement

From [h5-graph-crossing-contradiction.md](h5-graph-crossing-contradiction.md)
section 1, and [m1-extract-h5-graph-crossing-contradiction.md](m1-extract-h5-graph-crossing-contradiction.md)
section 0:

> **Lemma.** Assume Z1 to Z6 and P1 to P5. There are constants `C`, `c2`, `d0`,
> `p1` and `a > 0` such that for `0 < p < p1`, the following holds for every safe
> prefix of length at least 80 that satisfies P5.
>
> 1. **(Exclusion, 185 s1.)** With `h_* = exp(-a/p^3)` and `h_* <= d <= d0`, no
>    segment of the prefix has `t(start) = 5d` and `t(end) = 2d`, nor the reverse.
> 2. **(Conversion, 185 s6.)** If the prefix has a radial maximum of radius `M`
>    with `1/(p^2 M) >= C h_*`, then every point has `R <= C M`, so
>    `diam <= C M + C_b`.

Part 1 is sections 3 to 4 of the child (the crossing contradiction). Part 2 is
sections 5 and 6 (the conversion) and uses part 1 only through `d >= h_*`.

## Strict micro-leaves that feed this child

**No row of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) names
`h5-graph-crossing-contradiction` as its consumer.** The only `H5` registry row,
`g1725`, belongs to the sibling child `h5-hyperbolic-max-step`, not to this one.

The strict leaves that touch the child's clauses are these. None can be composed
into the child by `using`/`where`.

| Strict leaf | Clause it touches | Why it cannot be composed |
|---|---|---|
| [h4-k8-topology-graph-separation-elementary.md](h4-k8-topology-graph-separation-elementary.md) | Step 4: the invariant graph separates the cylinder into two sides, and each side is pinned to an end | Its program checks only real-order algebra. Its own header says "chemlean cannot state continuity, connectedness or a homeomorphism, so the topology is the words below and not a program `sorry`." The separation is a hand proof in words, not a chemlean theorem. |
| [h6-shared-join-17-h-physical-energy-lower-bound.md](h6-shared-join-17-h-physical-energy-lower-bound.md) | P3: `B_phys >= -K/R_phys`, hence `-rho B_phys/p^2 <= rho K xi_ph` | It is a strict scalar theorem, but it is stated for another consumer (`h4-k4-cnew-traverse-end-energy-tests`), and the child's own program already proves its scalar use. It supplies no non-scalar step. |
| [h6-shared-join-20-h-monotonicity-g.md](h6-shared-join-20-h-monotonicity-g.md) | P2: the factor `g` is bounded below and above by positive constants | It proves `3/4 <= g <= 5/4` only on the square `|x-1|, |y-1| <= 1/20`. The child assumes only that `g` lies between two positive constants, not that its arguments are near 1. The hypotheses do not match, so it cannot be substituted. |

The other leaves that touch the child are non-strict and cannot be imported:

- [h4-k8-topology-global-barrier-endpoint.md](h4-k8-topology-global-barrier-endpoint.md)
  is `proved-conditional`, with two program `sorry` and four read inputs.
- [h4-k8-topology-shadow-impossible.md](h4-k8-topology-shadow-impossible.md) is
  `proved-conditional`, with read joins of section 2 and no second-agent check.
- [h4-k6-herman-direct-band-separation.md](h4-k6-herman-direct-band-separation.md)
  is `proved-conditional` on joins J1 to J4.
- [h4-k8-topology-herman-circle-is-a-graph.md](h4-k8-topology-herman-circle-is-a-graph.md)
  supplies Z4's location and graph form but is `proved-conditional` on J-CENTRED
  and J-NF.

The child's own program contains 18 scalar theorems (CHECKED rows H5G-02 to
H5G-26 of the extract). They are not separate registry micro-leaves, and the
program also holds 2 `sorry`.

## Why no consumer can be strict

chemlean checks scalar real arithmetic, order and a small set of motion forms.
The child needs four kinds of step that no strict leaf states:

1. **Continuity and the intermediate value theorem.** Claim T (child section 2,
   `sorry` `a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d`)
   needs `t` continuous on the prefix and the IVT on a continuous real curve.
   Continuity of a curve is not a chemlean object. F6 also needs the chart
   smoothness that makes `t` continuous.
2. **Topology of the cylinder.** Step 4 (child section 3, `sorry`
   `the_circle_separates_the_two_ends_of_the_extended_cylinder`) needs an
   invariant graph, the two open sides, connectedness, and side preservation.
   The strict topology leaf proves this in words, not in chemlean.
3. **Shadow, tube and step estimates.** Z1 is the conclusion of
   [h5-two-sided-zero-threshold-decay.md](h5-two-sided-zero-threshold-decay.md),
   which is non-strict (joins J1 to J6). Z2 is the tube entry of note 185, a
   hand analysis. Z5 is an ODE estimate over one circuit. Z3 is a reading of the
   weighted metric. None is a scalar theorem.
4. **Outer conversion joins.** P1 confinement, P2 relation (2), P4 the outer
   equation with a quadrupole remainder `<= c_Q R^-4`, and the constant choices
   are hand analysis from notes 184 and 185, with ineffective constants.

A consumer would have to pass these in as `given` hypotheses or rename the two
`sorry` strings. That is disguised composition, not composition, and the project
rule forbids it. This is why the classification is `math-open`.

There is also a stated defect inside the conditional argument. F3 of the child
says Z4 is stated for a strip and used on the whole cylinder, and "I did not
construct" the extension. The H4 topology leaves offer a bounded-displacement or
end-preservation route, but they are non-strict, so the defect is not discharged
by a strict result.

## Remaining clauses

Every clause is named here with its current status and owner. The full ledger of
28 dropped pieces is in
[m1-extract-h5-graph-crossing-contradiction.md](m1-extract-h5-graph-crossing-contradiction.md)
section 3 (D01 to D28).

### Part 1, exclusion

| Clause | Status | Owner or needed step |
|---|---|---|
| Claim T: a traverse with `2d < t < 5d` exists between a time with `t >= 5d` and a time with `t <= 2d` | open, program `sorry` | IVT on the continuous curve `t`; needs a continuity notion in chemlean. |
| F6: `t` is continuous on the prefix | read join | Smooth chart of note 185 s2 (P1). |
| Node sampling: one node per circuit, and the first and last node lie within one step `s` of 5 and 2 | read join | Discrete dynamical reading of Z5. |
| Trim is non-empty after `L` nodes leave at each end | scalar, checked | H5G-03; but rests on Z2. |
| Trimmed ends still start above 4 and end below 3 | scalar, checked | H5G-02; but rests on Z2. |
| Z2: tube entry trims `L <= C p^-5 log(1/eps)` nodes | open hand analysis | Note 185 s5 and note 100 angular windows. |
| Z1 and Z3: a graph orbit within `delta <= C eps^9/p^5` in the weighted metric | open, non-strict dependency | Conclusion of `h5-two-sided-zero-threshold-decay`, which has joins J1 to J6. |
| Graph orbit starts above and ends below the circle | scalar, checked | H5G-01, H5G-04; but the error bound is Z1. |
| Z4: invariant circle `3.3 < c < 3.7`, its graph form, and an end-preserving homeomorphism of the whole cylinder | open read join plus cited theorem | Herman type theorem quoted, not read; F3 extension not constructed. |
| Step 4: the circle separates the two sides and the map preserves each | open topology, program `sorry` | Hand proof in `h4-k8-topology-graph-separation-elementary`; not chemlean-expressible. |
| Reverse direction `2d -> 5d` | by reading | Exchange `U+` and `U-`, or apply the argument to `G^-1`. |

### Part 2, conversion

| Clause | Status | Owner or needed step |
|---|---|---|
| P1: confinement `R >= c0 p^-2`, `xi_ph <= xi_max`, inner separation and offset `O(1)` | open read join | Note 185 s2; also the F1 lower bound on `M`. |
| P2: `D(t) = -rho B_ph/p^2 + O(p^4 xi_ph^3)`, with `g` between positive constants | open read join | Note 185 (2); `g` from its definition. |
| P3: `B_ph >= -K/R` | strict scalar content | `h6-shared-join-17-h-physical-energy-lower-bound`; the child program also has the action sign. |
| P4: outer equation `R'' = H^2/R^3 - K/R^2 + a_r`, `|a_r| <= c_Q R^-4` | open analysis | Taylor expansion of `f(y) = y/|y|^3` and a `D^2 f` bound; no exact scalar certificate. |
| Exact central binding formula, spin ratio, quadrupole `4/3`, third of `K/M` | scalar, checked | H5G-10 to H5G-15. |
| Tidal error small, turn action `>= c1 xi`, choice of `d`, `d >= h_*` | scalar, checked | H5G-16 to H5G-23. |
| `t <= C1 xi_ph` from `D <= A xi_ph` | scalar, checkable | H5G-24; needs P2 and P3. |
| `t > 2d` everywhere on the prefix | open | Claim T plus part 1 (D12, D23). |
| Radius bound `R < C1 M/(2 c2)` and `diam <= C M + C_b` | scalar, checked | H5G-26 and D21 constant absorption; needs the previous clauses. |
| P5 family and existence of a safe prefix | structural | Hypothesis of note 185 s1; not an implication. |

## Needed chemlean features, insufficient alone

From [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md):

- **events-happen**: a first-hit and IVT form for a continuous real function on
  an interval. This would state Claim T and the `t > 2d` conclusion.
- **ode-flow**: propagation of the shadow error along the comparison orbit (Z1)
  and the step size over one circuit (Z5).
- **exp-log**: the exponential step `s <= C p^-5 exp(-(b0-a)/p^3)` (Z5) and the
  choice of `a` in Z6.
- **series, taylor-mvt, vectors**: the quadrupole Taylor remainder (P4) and the
  relation (2) error (P2).
- **topology primitives, outside the named feature list**: continuity,
  connectedness, a homeomorphism of `R x S^1`, and the separation by a graph.
  The gap map calls this `other`. The strict topology leaf is a hand proof, so
  even a filled feature set would need a rule, not a citation.

Even with all of these, the child would still need the Herman invariant-curve
theorem (quoted, not read), and the hand analyses Z1, Z2, Z5, P1, P2 and P4.
That is why the exact classification is `math-open`, not
`missing-chemlean-feature`.

## Sources and read joins

Read in this pass: the child `.md` and `.chem.py` in full; the extract
`m1-extract-h5-graph-crossing-contradiction.md` in full; `M2-PARENT-INVENTORY.md`;
`M2-STRICT-REGISTRY.md`; `CHEMLEAN-GAP-MAP.md`; the H5 and H4 sections of
`H-README.md`; the H4 topology leaves named above (headers and the strict
separation leaf in full); the two shared-join strict leaves.

Notes 184 and 185 were **not** read at first hand. Their content reaches this
report only through the child's own quotations. The invariant-curve theorem is
**quoted, not read**, as the child records. Nothing here rests on either.

## Checks run

- `uv run chemlean three_bodies/leaves/h5-graph-crossing-contradiction.chem.py`:
  exit 0, `not finished (20 theorems; resting 2 on sorry, 16 on assumptions)`.
- `uv run chemlean --sorries three_bodies/leaves/h5-graph-crossing-contradiction.chem.py`:
  lists exactly the two named gaps,
  `the_circle_separates_the_two_ends_of_the_extended_cylinder` (line 166) and
  `a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d` (line 172).
- No new program was written, so there is no new program to check. Ruff 0.17.7 on
  the untouched child program reports four pre-existing `E501` lines and would
  reformat it; neither is introduced here. The worktree-wide ruff baseline is
  not clean because of unrelated scratch files.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py` was started
  but did not finish inside the run window. No proof was changed, so the standing
  result stands: only `what_is_left_is_open` at line 328.

## What is not claimed

No strict closure. No consumer is written and no fake composition is offered.
The child remains open on the two program `sorry`, the joins Z1 to Z6 and P1 to
P5, and the F2 and F3 corrections.
