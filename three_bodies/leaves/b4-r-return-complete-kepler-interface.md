# b4-r-return-complete-kepler-interface: the complete Kepler interface for node R

Serves node R of `LEAF_B.md` (residual `r-return-r28`, "a5 completeness for R"). Kind: interface /
reduction. Program:
[b4-r-return-complete-kepler-interface.chem.py](b4-r-return-complete-kepler-interface.chem.py)
(24 theorems; `--sorries` lists two, the H16 import and the reader-set prose join).

**Status: proved-conditional.** Every algebraic and branch step is shown, by hand and by program.
It rests upon two named items: the critical speed `v*` of [note 16](../notes/16-b-radial-graph.md)
(H16, a hand proof its own header says needs review), and the reader-set completeness join J4
(the node statements are prose). `strict_closed = false`: the two items are not machine-checked,
and the dynamical propagation is a statics statement with the dynamics left to S/R/M.

This leaf **supersedes the reading of [a5-kepler-state-table](a5-kepler-state-table.md)** for
node R, in the two places a5 flagged. It fixes a5 fault 2 (the `Y = 0` case) by routing it to the
compact-encounter (S2) branch with nearest-pair variables, instead of leaving an undefined
`Rdot`; and it closes a5 fault 1 (the centre-frame reduction) by proving the Jacobi map is a
complete bijection. It is the R-node counterpart of
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) (which served node A);
the two share the table and differ in which node's reads they certify.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` rows R, M0, M1, M2, S1, S2, P1-P3; the B table; D to Q | read |
| `general_theorem.chem.py` (the D tree, `what_is_left_is_open`) | read |
| `what_staying_rests_on.chem.py` (`at_a_turn_the_pair_keeps_back`, `a_pair_that_keeps_back_holds_the_third`) | read for those theorems |
| `what_could_be_kept_map.py` (`energy`, `_state`, `_row`; fields `u`, `v`, `R`, `r`, `lean`) | read for those functions |
| [a5-kepler-state-table.md](a5-kepler-state-table.md) and its `.chem.py` | read in full |
| [b4-a-admission-kepler-total-table.md](b4-a-admission-kepler-total-table.md) and its `.chem.py` | read in full |
| [r1-parabolic-asymptotics.md](r1-parabolic-asymptotics.md), [r2-g6-r-spin-slack-one-sided-leg.md](r2-g6-r-spin-slack-one-sided-leg.md) | read in full |
| [r2-hypotheses-at-later-crossings.md](r2-hypotheses-at-later-crossings.md), [m0-confinement-bound.md](m0-confinement-bound.md), [m0-dichotomy-last-trip.md](m0-dichotomy-last-trip.md) | read in full |
| [CORE-c3-p2.md](CORE-c3-p2.md), [b4-a-admission-global-p2-separation.md](b4-a-admission-global-p2-separation.md) | read in full |
| [b4-s1-excursions-l4-pair-interface.md](b4-s1-excursions-l4-pair-interface.md) | read in full |
| [a7-section-propagation.md](a7-section-propagation.md), [t1-invariant-set-induction.md](t1-invariant-set-induction.md) | read in full |
| note 16, [note 41](../notes/41-b-matched-limits.md), [note 132](../notes/132-b-integer-crossings.md), GMPS, BFM, McGehee | **note 16 quoted as H16, not re-proved; the rest not read.** Named only |
| `root(3)` irrationality | standard, not read here (J6) |

Joins no program checks:

* **J1.** Centre-frame energy. `what_could_be_kept_map.energy` uses the centre frame; the program
  checks the Jacobi algebra for all masses and states. That this is the energy the repo means is
  the read of `energy`/`_state`.
* **J2.** Kepler facts: `eps = |u|^2/2 - K/r`; the apsides solve `2 eps rho^2 + 2 K rho - h^2 = 0`;
  `e` is the length of the Laplace-Runge-Lenz vector. Textbook, not looked up.
* **J3.** The sign procedures a1 (sqrt independence), a2 (linear radical sign), a4 (tower sign),
  used as stated in their files; `radical_sign` is `b_radical_sign`.
* **J4.** The reader set. Nodes S, R, M, P are the four certificate families of `LEAF_B.md`. That
  their prose reads no scalar beyond the table is a hand join (section 3), the program's second
  `sorry`.
* **J5.** The critical speed `v*` is the limit of the flow of note 16 (H16); its value is not a
  start scalar. The program's first `sorry`.
* **J6.** `root(3)` is irrational (used only in the grid test, section 6).

## 0. The statement, and the a5 gap

Node R asks: for a launch reached by the orbit, **force a return, or already have a global radius
bound**; no last outward leg with no return. Its certificate reads the state at an outward
crossing `R = S` of a distant section and decides turn / return / fast escape. The a5 table
lists the scalars this needs but left two faults open.

1. **a5 fault 1.** a5 asserted the certificates are stated in the centre frame, but never showed
   the reduction `(x, v) -> (X, V_cm, q, u, Y, V)` loses nothing. Section 2 supplies this: the
   Jacobi map is a bijection and every lab scalar is a function of the Jacobi state.
2. **a5 fault 2.** a5 said that at `Y = 0` (far body at the inner pair's centre of mass) `Rdot`
   is undefined, and that all of S, R, M, P must treat the start as "no far body". That **drops
   the `R = 0` case** from the certifier. Section 4 corrects it: `Y = 0` is a compact
   configuration, not "no far body", and it is routed to the S2 branch with the correct nearest-pair
   variables.

The residual `r-return-r28` is exactly "a5 completeness for R": the read set is complete, `v*` is
supplied as an import, the inner-pair cases are decided, and `Y = 0` is resolved.

## 1. Setting

All inputs rational: masses `m`, `G`, positions `x`, velocities `v` in `Q^3` (space; nothing
planar is used). Fix one choice of far body `k`, inner pair `{i, j}`:

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,  f = m_k Mp / M   (rational)
    al = m_j / Mp,   be = m_i / Mp,  K = G Mp                            (rational)
    q = x_j - x_i,  u = v_j - v_i,   Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (...)/Mp

`x_k - x_i = Y + al q`, `x_k - x_j = Y - be q`. Swapping `i, j` sends `q -> -q, u -> -u`; every
square and dot product of `q, u` below is unchanged, so the labelling is immaterial. The three
choices of `k` permute the three gaps.

## 2. The centre-of-mass reduction is complete (closes a5 fault 1)

Proved by program, exactly, for all masses and all states:

* the inverse map reconstructs the lab positions componentwise, so `(X, q, Y)` is a bijection and
  `V_cm = 0` loses nothing;
* the three squared gaps read only `q, Y` (`r_ij^2 = |q|^2`, `r_ik^2 = |Y + al q|^2`,
  `r_jk^2 = |Y - be q|^2`), so the potential, and `E`, are functions of the Jacobi state;
* the lab kinetic energy is `(n/2)|u|^2 + (f/2)|V|^2` (the angular-momentum split `n (q x u) +
  f (Y x V)` is the same bilinear computation, proved in the sibling leaf).

So every lab scalar the R family reads is a function of the Jacobi state and the rational masses.
This is the R-node form of the reduction a5 asserted (J1).

## 3. The R-family read set lies in the Kepler table

The four families are the node rows of `LEAF_B.md`; the R row is the return / last-outward-leg
family. Reading the row and its carrying leaves (r1, r2-g6-r, r2-hypotheses, m0-dichotomy), the
R family reads:

| Scalar | Formula | Field | Routine |
| --- | --- | --- | --- |
| section radius `R = |Y|` | `sqrt(Y.Y)` | L1 (`Q(|Y|)`) | a2 |
| `R^2 = Y.Y` | rational | Q | rational |
| sign `Rdot` | `sign(Y.V)`, needs `Y.Y > 0` | Q | rational |
| `Rdot` | `(Y.V)/|Y|` | L1 | a2 |
| `Rdot^2` | `(Y.V)^2/(Y.Y)` | Q | rational |
| test value `R Rdot^2` | `(Y.V)^2/|Y|` | L1 | a2 |
| outer spin `h_out^2` | `|Y x V|^2` | Q | rational |
| total spin `L` | `n q x u + f Y x V` | Q (vector) | rational |
| kinetic `T` | `(n/2)u.u + (f/2)V.V` | Q | rational |
| energy `E` | `T - sum G m_a m_b/r_ab` | L1 | a2 |
| `w = -E` | `-E` | L1 | a2 |
| margin `u = E_in - E` | `-(f/2)V.V + G m_k(m_i/r_ik + m_j/r_jk)` | L1 | a2 |
| normalised `u_norm` | `u/w` | L1 | a2 |
| pair spin `v_norm` | `2 w L_in^2/(n (G m_i m_j)^2) - 1` | L1 | a2 |
| `h^2 = |q x u|^2`, `L_in^2 = n^2 h^2` | rational | Q | rational |
| `eps = u.u/2 - K/r` | linear in `1, r` | L1 | a2 |
| `e^2 = 1 + 2 eps h^2/K^2` | linear in `1, r` | L1 | a2 |
| `a = -K/(2 eps)` | field inverse | L1 | a2 |
| `e = sqrt(e^2)`, periapse, apoapse | one nested root | T2 | a4 |
| periapse floor test | section 5 | L1 | a2 |
| three squared gaps, floor `r_ab^2 >= d^2` | rational | Q | rational |
| `v* critical speed` | not a start scalar | NONALG | H16 (J5) |

The program checks the finite bookkeeping (`the_r_reader_table_is_finite_and_closed`,
`every_r_family_reader_is_covered`): the set is finite, no repeated name, every code in
`{Q, L1, T2, NONALG}`, exactly one non-algebraic entry (`v*`), and each of S, R, M, P appears.

**Closure of the table.** The operations the readers use are sum, product, quotient in a field,
and one square root of a proven non-negative element. These keep the code finite: `Q op Q` in `Q`;
`Q * sqrt` in `L1`; `L1 op L1` in `L1` (the field inverse of `Q(r)` is the conjugate);
`sqrt(L1 >= 0)` in `T2`. So no reader needs a scalar outside the table.

**Completeness (J4).** That the *prose* rows read no scalar beyond this list is a hand join: a
program cannot read a node statement. It is exhibited above, and is the program's second `sorry`.
If a row were found to read more, the new scalar is added and placed in a field by the same
method (the table is closed, so this is mechanical). This is the honest residue of the residual:
the reading is exhibited, not machine-checked.

The special reading of R is that it **only ever reads `Rdot` at an exterior crossing** `R = S`
with `S >= S1 > 0`. There `Y.Y = S^2 > 0`, so `Rdot` is defined and the test value lies in
`Q(|Y|)` (section 6). No R read occurs at `Y = 0`, because `R = 0 < S`; section 4 shows where
`Y = 0` goes instead.

## 4. `Y = 0` routed to the compact-encounter (S2) branch (corrects a5 fault 2)

This is the main new content. **If `Y = 0`, the chosen body `k` sits at the inner pair's centre
of mass.** Three facts, each proved by the program for all masses and states.

**(a) Gap ratios.** `xk = (m_i xi + m_j xj)/Mp` gives, componentwise,
`x_k - x_i = al (x_j - x_i)` and `x_k - x_j = -be (x_j - x_i)`. Hence the three gaps are

    r_ij = r,   r_ik = al r,   r_jk = be r,     r = |q|.

(`y_zero_pins_the_third_body_to_the_pair_centre`.)

**(b) The chosen inner pair is strictly the widest.** `0 < al, be < 1`, so `al r < r` and
`be r < r`. The pair `{i, j}` is **not** the nearest pair; the nearest pair is `{i, k}` if
`m_j <= m_i`, else `{j, k}`, with a genuine two-way tie when `m_i = m_j`. So the correct
nearest-pair variables differ from the chosen ones
(`y_zero_makes_the_chosen_inner_pair_strictly_the_widest`).

**(c) Compact and turning.** With `R^2 = Y.Y`, `(R^2)' = 2 Y.V` and
`(R^2)'' = 2|V|^2 + 2 Y.Y''`. At `Y = 0` the first vanishes and the second is `2|V|^2 >= 0`, so
`R = 0` is a (possibly degenerate) **local minimum** of the outer radius: a turning point, and
`0 < S` for every positive section size. The diameter equals the inner gap `r` alone, independent
of `S` (`y_zero_is_a_turning_point_of_the_outer_radius`,
`the_y_zero_state_is_compact_and_routes_to_the_compact_encounter_branch`).

**Routing.** By (c), a state with `Y = 0` is interior to the compact region; it is never on an
exterior section `R = S > 0`. So the R and P families, queried only at outward crossings, never
read `Rdot` there (`r_and_p_read_rdot_only_at_an_exterior_crossing`). By (b), the nearest pair is
one of the pairs involving `k`, so the state is relabelled into the nearest-pair Jacobi chart —
the `s2-jacobi-change-map` of
[b4-s1-excursions-l4-pair-interface](b4-s1-excursions-l4-pair-interface.md) — and handled by the
**S2 compact-encounter branch** (the bounded window and the compact tail). This is the "correct
nearest-pair variables" the task asks for, and it **keeps the `R = 0` case** rather than dropping
it. It also agrees with `m0-confinement-bound` (a compact configuration has diameter bounded by a
fixed `r`, not by `S`).

**Non-degeneracy across choices.** A body strictly inside the segment of the other two cannot
have a second body strictly inside its own segment of the remaining two: on a line that needs two
opposite orderings of the same three points
(`at_most_one_choice_of_far_body_degenerates`). So **at most one** of the three far-body choices
has `Y = 0`; for the other two `Rdot` is defined at every exterior section, and the certifier is
never short a chart.

## 5. The bound / unbound / parabolic inner-pair cases

For the inner pair, put `eps = u.u/2 - K/r`, `h^2 = |q x u|^2`. The apsis equation is
`q(rho) = 2 eps rho^2 + 2 K rho - h^2 = 0` (J2). Three cases, each decided by exact sign tests.

| Branch | Test (exact) | Apsides | Program |
| --- | --- | --- | --- |
| **bound** `eps < 0` | linear-radical sign (a2) | two: `rho_- <= rho_+`, vertex `a = -K/(2 eps)`; `q(rho) = 2 eps (rho - rho_-)(rho - rho_+)` | `the_apsis_equation_factorises_in_the_bound_case` |
| **parabolic** `eps = 0` | `eps` sign is `0` (a2) | one: `rho = h^2/(2K)`; `a` undefined | `the_parabolic_case_has_one_periapse_and_no_apoapse` |
| **unbound** `eps > 0` | linear-radical sign (a2) | one positive root `rho_+`; `q(0) = -h^2 <= 0`, `a = -K/(2 eps) < 0` | `the_unbound_case_has_one_periapse_and_no_apoapse` |

The floor test `rho_- >= d` is `d <= a` and `q(d) <= 0` in the bound case (a5 section 6); `q(d) <=
0` in the unbound case; and the rational test `h^2 >= 2 K d` in the parabolic case. All three are
`Q(r)` sign tests (a2). This closes a5 review gap 6a.

**The R-relevant corollary.** R and P read the **apoapse** only through the bound branch. With
`eps >= 0` there is no apoapse, so an "apoapse <= D" comparison is false (unbound) or undefined
(parabolic), and the certifier must use the energy sign instead
(`an_apoapse_test_is_vacuous_outside_the_bound_branch`). This is where the branch decision matters
to node R: it prevents an exterior-variable test from being evaluated where it has no value.

## 6. The critical speed `v*` and its exact sign tests

Fix a distant section `R = S` and the compact inner family of note 16 (H16). Vary only the
outward radial speed `v = R'`. H16 gives:

> there is exactly one speed `v*` for which `R -> infinity` with `R' -> 0`. Below it the outer
> body turns and re-enters; above it the outer body escapes with speed to spare; at `v = 0` it
> falls inward at once.

So `v*` is the critical speed, continuous in the data, and it separates turn from escape: the
three open outcomes partition the speed range
(`the_critical_speed_separates_turn_from_escape`, a finite three-way split).

**`v*` is not a start scalar.** It is a limit of the flow, not shown algebraic, and not an entry
of the finite-algebraic table. The table supplies only `Rdot` (and its square and sign); the test
"`Rdot = v*`" compares a start scalar with the imported critical value
(`the_critical_speed_is_not_a_start_scalar`, a named `sorry`). This is the single non-finite-
algebraic branch, and it is the residual carried here. The comparison itself is decided by the
global P2 decider of
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md), which shows the
equality is a separation problem, decidable iff a computable `phi` exists, and never decided by a
narrow bracket.

**Exact sign tests at a real crossing.** The practical tests use `R Rdot^2 = (Y.V)^2/|Y|`, an
element of `Q(|Y|)`: its square `(Y.V)^4/(Y.Y)^2` is rational and its sign is a linear-radical
sign (a2). The companion identity `Rdot^2 * (Y.Y) = (Y.V)^2` holds, so the table supplies
`Rdot^2` exactly and the test value is depth 1
(`the_turn_and_escape_test_values_are_rational_or_depth_one`). The turn test is `R Rdot^2 < 6`
and the fast-escape test is `R Rdot^2 > 24` (note 16 section 7); both are `Q(|Y|)` comparisons.

**The grid test is exact algebra.** For `K = 6` and `S = n^2` an integer square, the grid integer
`S p^2 - 12 q^2` equals `(n p)^2 - 3 (2 q)^2`, a pure identity for all reals. Were it zero,
`root(3) = n p/(2 q)` would be rational (J6), so the integer cannot vanish: its sign decides the
first excursion, positive for fast escape and negative for return, even below the uniqueness
threshold of H16 (`the_grid_test_is_exact_algebra`, note 16 section 8).

**Dependence on H16.** The existence, uniqueness and continuity of `v*` are H16's, imported
(J5); note 16's header says it needs review, so every statement above is conditional on it. The
start-side arithmetic (the test values, the grid identity, the three-way split) is proved here.

## 7. Admission and state propagation

**(a) Exact rational start.** At `t = 0` every table entry is rational, a depth-1 linear radical
sum, or a depth-2 tower, each with a sign routine (a1/a2/a4, J3). So admission at the start is a
finite exact decision: the floor tests are rational comparisons, the energy and margin signs are
linear-radical signs, and the periapse floor test is depth 1
(`an_exact_rational_start_is_decided`). No float and no interval enters.

**(b) Real later states.** Node R's invariance demand is a statement **over real states**: the
table entries are algebraic functions of the real Jacobi data `(q, u, Y, V)`, and the program
checks their identities symbolically, for all real vectors and all positive masses
(`a_real_later_state_recomputes_the_table`). So at any later real state the same table applies,
with the centre-frame reduction (section 2) making the recomputation lossless. This is the
correct form (t1, D1): `chi_K` is run once at the rational start; every later state is covered by
the universal statement, never by evaluating the test on the propagated orbit.

**(c) What is left to S/R/M.** That a later real state actually satisfies the floor `>= d` and
the margin `>= u0` is the dynamical obligation of S1/S2/R/M1/M2 and of the H invariant, not of
this statics. This leaf supplies the interface: the state at each crossing, in whichever chart,
carries exactly the scalars the reads need, each in a named field with a sign routine. The one
external dependency of node R on H is stated as the interface only: node R needs, for every safe
prefix in H's family, the diameter bound `H_invariant_theorem`; this leaf neither proves nor uses
it, and leaves it to the H fleet (as `b4-a-admission-total-predicate-assembly` section 7 does for
node A).

## 8. What is proved, conditional, and not shown

**Proved by program (exact, no float):** the Jacobi map is a bijection and every lab scalar is a
function of it; the three gaps read only `q, Y`; the kinetic split; the cross-square identity; the
reader table is finite, closed and covered; `Rdot` is defined exactly on `Y.Y > 0`; `Rdot^2`
rational and the test value depth 1; the `Y = 0` gap ratios `al, be`; `al, be < 1`; the turning
identity `(R^2)' = 2Y.V`, `(R^2)'' = 2|V|^2 + 2Y.Y''`; `Y = 0` compact; at most one far-body
choice degenerates; the bound / parabolic / unbound branch identities; the apoapse-test vacuity;
the grid identity; the three-way speed split; the rational-start decision; the real-state
recomputation.

**Conditional on:** J1 the read of `energy`/`_state`; J2 the Kepler facts (textbook); J3 the sign
procedures a1/a2/a4; J4 the reader-set completeness (hand join, section 3); J5 the H16 import of
`v*`; J6 `root(3)` irrational.

**Not shown:** that the node prose reads no scalar beyond the table (J4, read not proved); the
value of `v*` and the derivation of H16 (J5); that any particular later state satisfies the floor
and margin (the S/R/M dynamics); the H invariant bound (left to the H fleet).

## 9. Program, sorries, checks

```sh
uv run chemlean three_bodies/leaves/b4-r-return-complete-kepler-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-complete-kepler-interface.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-complete-kepler-interface.chem.py
```

Results.

* `chemlean ...chem.py` -> exit 0, `not finished (24 theorems; resting 2 on sorry, 18 on assumptions)`.
  No theorem is false.
* `--sorries` lists exactly two, both named in sections 3 and 6:
  `the_reader_set_is_the_complete_reading_of_the_node_prose` (J4) and
  `the_critical_speed_is_not_a_start_scalar` (J5, the H16 import). No other step is open; the 18
  "on assumptions" are the `given` domain hypotheses of the symbolic checks, not extra axioms.
* `ruff check` -> All checks passed; `ruff format --check` -> clean.

No float run is used for any claim. No outside source was read. No new proof rule is added;
chemlean was not modified. The full test suite, `ruff check .` and `--sorries` on
`general_theorem.chem.py` were not run (no file there changed); they belong to the final judge.

## 10. Residual coverage

* `r-return-r28` ("a5 completeness for R"): **covered** by sections 2 to 6 — the read set is
  exhibited and closed; the centre-frame reduction is complete; `v*` is imported with its exact
  sign tests; the inner-pair cases are decided; `Y = 0` is routed to S2. `strict_closed = false`
  (J4 prose join, J5 H16 import).
* Interface left open: node R's use of the H invariant bound (section 7c) is stated, not proved;
  `v*` equality is the global P2 separation problem, decided there, not here.
