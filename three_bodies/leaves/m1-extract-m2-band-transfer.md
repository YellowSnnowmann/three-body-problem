# m1-extract-m2-band-transfer: mechanical micro-ledger for child m2-band-transfer under M2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m2-band-transfer` of row `M2` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this file is
new, no existing leaf, program or ledger is edited, and no proof program is written. It extracts
only elementary obligations that current totum could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes `m2-band-transfer`, `M2` or `M`.
No row is a self-declared strict closure.

## The exact remaining claim of child m2-band-transfer

`LEAF_B.md` row `M2` (read): **"A change of the nearest binary: carry the same margin across
every change, or rule the changes out."** The child's own statement, corrected in its sections 1
and 6, has three parts:

1. **State-level transfer.** Given gate (1) at `h = 1`, a safe prefix, and a crossing
   `r_ij = r_ik = p`, constants `c, T > 0` from exact data with the new pair's margin
   `u_ik >= c`, whenever the old margin `u_ij >= e` at the earlier turn. The child **refutes**
   this at the level of a state (section 3) and proves the exact identity `(X)` (section 2).
2. **Margin floor vs radius ceiling.** A floor `psi(e) > 0` on later turns is equivalent, up to
   `101/74`, to a ceiling on the turn radii (section 4). Conditional on the sandwich `J-sand`.
3. **Orbit-level carry.** A map `e -> psi(e)` bounded below along every sequence of switches.
   Shown equivalent to the bounded-diameter claim for the orbit; open (section 6, `C-orbit`).

The eligible rows below are the exact scalar algebra of those three parts: the crossing identity
and its sign consequences, the exact rational witness, the margin/radius conversions, the gate and
band arithmetic, and the vacuous case. Every dynamical, analytic, sourced, numerical, orbit-level
or open piece is in DROPPED.

## Read basis

- [`m2-band-transfer.md`](m2-band-transfer.md) and
  [`m2-band-transfer.totum.py`](m2-band-transfer.totum.py), the whole child (16 theorems, 5 named
  `sorry`s).
- The directly linked dependency ledger needed for the blockers:
  [`m2-turn-margin-formula.md`](m2-turn-margin-formula.md) (the Jacobi split `(F)` and the
  sandwich `(S)`, sections 1 to 4) and [`m2-gate-exact-decision.md`](m2-gate-exact-decision.md)
  (the gate arithmetic test, sections 1 and 2). Their `.totum.py` files were read for the algebra
  already checked.
- [`m1-extract-m2.md`](m1-extract-m2.md), the parent extraction, for notation and the M2 row
  inventory. Rows there that cover the same algebra are cross-checked; the IDs here are fresh.
- `notes/107-b-handover-gate.md`, `notes/108-b-tail-work.md`, `notes/92-b-return-graph.md`,
  `s2-switch-certificate-carry.md`, Hill stability and every other source: **quoted through the
  child, not read here**. Nothing below rests on any of them.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion: a join's *conclusion*
may appear only as an antecedent of a one-step implication, and the join itself is in DROPPED. No
bound is widened and no case is dropped.

Conventions. `u_ij = E_pair(ij) - E` is the margin of pair `{i,j}` with far body `k`, and `(F)` is
the far-body form `u_ij = m_k(m_i/r_ij + m_j/r_jk) - T_k`; `u_ik` is the same with `j` and `k`
exchanged. `p = r_ij = r_ik`. `w = B_k/R`, `B_k = m_k(m_i+m_j)`, `G = 1`. Every row is one step;
`show` means `unknown(...)` with `given(...): return show(...)`.

## Eligible ledger

### Group X: the crossing identity and the sign of the new margin (sections 2 and 6)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2BT-01 | `u_ij = m_k(m_i/p + m_j/r_jk) - T_k`, `u_ik = m_j(m_i/p + m_k/r_jk) - T_j`, `p > 0` | `u_ij - u_ik = (m_k - m_j)*m_i/p - (T_k - T_j)` | subtract the two `(F)` forms; the common `m_j*m_k/r_jk` term cancels |
| M2BT-02 | M2BT-01 identity, `m_j = m_k` | `u_ij - u_ik = T_j - T_k` | substitute `m_j = m_k`; the mass term `(m_k-m_j)*m_i/p` is zero |
| M2BT-03 | `u_ij - u_ik = (m_k - m_j)*m_i/p - (T_k - T_j)` | `u_ik = u_ij + (T_k - T_j) - (m_k - m_j)*m_i/p` | add `u_ik` and subtract the right side across the identity |
| M2BT-04 | `u_ik = u_ij + B - A`, `A = (m_k-m_j)*m_i/p`, `B = T_k - T_j`, `u_ij >= e`, `B - A >= 0` | `u_ik >= e` | `u_ik = u_ij + (B-A) >= e + 0` |
| M2BT-05 | `u_ik = u_ij + B - A`, `A = (m_k-m_j)*m_i/p`, `B = T_k - T_j`, `u_ij > 0`, `A - B > u_ij` | `u_ik < 0` | `u_ik = u_ij - (A-B) < 0`; a positive old margin does not force a positive new one |
| M2BT-06 | `u_ik = P_j - T_j`, `P_j = m_j(m_i/p + m_k/r_jk)`, `c > 0` | `u_ik >= c` iff `T_j <= P_j - c` | rearrange; the bound on the new margin is exactly a bound on `T_j` |

### Group E: the exact rational witness of section 3 (values taken as data)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2BT-07 | `a = 100`, `b = 1`, `s = 2*a*b/(a*a+b*b)`, `r_jk = 2*s` | `s = 200/10001`, `r_jk = 400/10001` | substitute `a, b`, then multiply by 2 in exact rationals |
| M2BT-08 | `s = 200/10001`, `c = (a*a-b*b)/(a*a+b*b)`, `s^2 + c^2 = 1`, `x_k = (1 - 2*s^2, 2*s*c)`, `x_i = (0,0)` | `(x_k - x_i)` has squared length `1` | expand `(1-2s^2)^2 + (2sc)^2`; use `s^2 + c^2 = 1` |
| M2BT-09 | `r_jk = 400/10001` | `r_jk < 1` | exact rational comparison |
| M2BT-10 | `K = 55240871609096212431318665781/5410163524501632540800000000000`, `top = 157889417/15625000000` | `K > top` | exact rational comparison of the two stated fractions |
| M2BT-11 | `u_ij = 22489313/20800000`, `u_ik = -286713/12350000` | `u_ij > 0` and `u_ik < 0` | exact rational comparison of each fraction with 0 |
| M2BT-12 | `c > 0`, `u_ik = -286713/12350000` | `u_ik < c` | `u_ik < 0 < c`; no positive constant bounds this state from below |
| M2BT-13 | `T_j = 618404577/494000000`, `P_j = (21/100)*(7/20 + (11/50)/r_jk)`, `r_jk = 400/10001` | `T_j > P_j` and `T_j - P_j = -u_ik` | substitute `r_jk` and the masses; exact rational comparison |

### Group R: margin floor and radius ceiling are inter-convertible (section 4, C1 to C3)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2BT-14 | no hypotheses (exact rationals) | `74/100 = 1 - 1/4 - 1/100`, `37/50 = 74/100`, `101/100 = 1 + 1/100` | exact rational arithmetic |
| M2BT-15 | `u <= 101*w/100`, `u >= psi`, `psi > 0` | `w >= 100*psi/101` | `psi <= u <= 101w/100`; multiply by `100/101 > 0` |
| M2BT-16 | `w = B_k/R`, `w >= 100*psi/101`, `B_k > 0`, `psi > 0`, `R > 0` | `R <= 101*B_k/(100*psi)` | substitute `w`; `B_k/R >= 100psi/101`, then multiply by `101R/(100psi) > 0` |
| M2BT-17 | `u >= 74*w/100`, `w >= c` | `u >= 74*c/100` | substitute the second bound; `74/100 > 0` |
| M2BT-18 | `u >= 74*B_k/(100*R)`, `R <= Sigma`, `B_k >= B_min`, `R > 0`, `Sigma > 0` | `u >= 74*B_min/(100*Sigma)` | `B_k/R >= B_min/Sigma`; multiply by `74/100 > 0` |
| M2BT-19 | `u >= psi`, `u <= 101*B_k/(100*R)`, `B_k <= B_max`, `R > 0`, `psi > 0` | `R <= 101*B_max/(100*psi)` | `psi <= 101*B_k/(100R) <= 101*B_max/(100R)`; multiply by `R/psi` |

### Group G: the gate and the band arithmetic (sections 1 and 5)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2BT-20 | `r_jk = y*p`, `y < t`, `t < 1`, `p > 0` | `r_jk < p` | substitute `r_jk = y*p`; multiply `y < t` and `t < 1` by `p > 0` |
| M2BT-21 | `K > B^2*D`, `D > 0`, `K > 0` | `1 - B^2*D/K > 0` | divide `B^2*D < K` by `K > 0` |
| M2BT-22 | `G0 = A/(W*z)`, `0 < z < 1`, `W > 0`, `A > 0` | `G0 > A/W` | `1/z > 1`; multiply by `A/W > 0` |

### Group V: the vacuous (gated) case (section 6, C-gated)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2BT-23 | the set of pair changes is empty, `c > 0`, `u` any margin | for every change in the empty set: `u >= c` | empty universal quantification is true |

## Coverage of every case of the child's claim

| Case of the child | Eligible rows | Dropped pieces |
|---|---|---|
| Crossing identity `(X)` (section 2) | M2BT-01, M2BT-02, M2BT-03 | D-01 |
| Sign of the new margin not forced (section 3, T-state) | M2BT-04, M2BT-05, M2BT-06 | D-01, D-12 |
| No constant `c` from exact data at state level (A) | M2BT-06, M2BT-11, M2BT-12, M2BT-13 | D-01, D-04, D-05 |
| The exact rational witness state | M2BT-07 to M2BT-13 | D-05, D-06, D-14 |
| Equal masses `m_j = m_k` | M2BT-02 | D-01 |
| Margin floor `<->` radius ceiling (C1, C2) | M2BT-14 to M2BT-17 | D-03 |
| Uniform floor/ceiling at each turn (C3) | M2BT-18, M2BT-19 | D-03, D-07 |
| Bounded diameter / no unbounded returns (C4) | none beyond the pointwise rows | D-07, D-10 |
| Band stretch, gate gives strict nearest | M2BT-20 to M2BT-22 | D-02, D-11 |
| Gated / vacuous case | M2BT-23 | D-09 |
| Orbit-level carry (C-orbit, the B step) | none | D-08, D-13 |
| Map `e -> psi(e)` along every switch | M2BT-15 to M2BT-19 conditional | D-07, D-13 |
| A Lyapunov function `J` (C-lyap) | none | D-10 |

Every clause is either a row or a named dropped piece. No row states the conclusion as a
hypothesis: M2BT-04's `B - A >= 0` and M2BT-05's `A - B > u_ij` are explicit gap conditions, and
M2BT-15 to M2BT-19 take the sandwich as an antecedent and conclude a radius bound.

## DROPPED (ineligible), with the exact reason

- **D-01. The Jacobi energy split and the margin formula `(F)` (`J-jacobi`).** A coordinate
  identity read from the wrapper leaves, not derived; it carries the unbounded `T_j` far kinetic
  term. Used only as an explicit antecedent in M2BT-01 to M2BT-06. Ineligible: unproved
  read-only join.
- **D-02. Note-107 gate mechanics (`J-gate`).** That inequality (1) excludes the band
  `y in [t, 1+h]`, and `l <= G0` there, from `L^2 <= 2TI`, `K <= MIU^2` and Cauchy. Cited note,
  read through leaves only, named `sorry`. M2BT-20 takes `y < t < 1` as an antecedent; that a
  real level supplies it is dropped. Ineligible: cited source and unproved join.
- **D-03. The turn sandwich `0.74 w <= u <= 1.01 w`, `w = B_k/R` (`J-sand`).** Comes from
  `m2-turn-margin-formula` section 3 and rests there on a Taylor integral remainder and a
  Hessian norm bound (`A06`), and on quoted `R >= 8r`, `R >= 2h^2/(GM)`. Used only as explicit
  antecedents in M2BT-15 to M2BT-19. Ineligible: `A06`, cited source and unproved join.
- **D-04. `J-orbit`: the witness state lies on a hit-free orbit with an earlier turn of pair
  `ij` and margin `>= e`.** Not integrated backward. Ineligible: unproved read-only join and
  external analysis. M2BT-11/M2BT-12 keep only the final rational comparisons.
- **D-05. The 200000-draw seed-3 exact search and the float pre-search.** The source of the
  witness masses and velocities. Ineligible: numerical evidence. The exact rational values of
  M2BT-07 to M2BT-13 are stated as data, not derived by search.
- **D-06. The 400 exact random states and "the identity holds for all states".** A finite check
  is numerical evidence; the general implication is M2BT-01. Ineligible: numerical evidence and
  a hand proof (two lines, `J-jacobi`).
- **D-07. Section 4 consequences (C3, C4): the reading that a floor on all later turns is the
  bounded-diameter claim, that it forbids unbounded returns, and the link to node O.** External
  analysis of an orbit and an open problem. Only the pointwise arithmetic M2BT-18/M2BT-19 is
  eligible.
- **D-08. The orbit-level carry `C-orbit` / the B step of `the_end_state`.** "The margin at the
  next turn of the other binary through the whole compact stretch, for one given orbit" is open.
  Ineligible: open external analysis. The child's five named `sorry`s are exactly this and
  D-01 to D-04.
- **D-09. `C-gated` vacuity via Theorem A of `s2-switch-certificate-carry` and the seven
  all-gated levels.** A recalled theorem and a quoted table from a sibling leaf. Ineligible:
  unproved read-only join and cited table. M2BT-23 keeps only the empty quantification.
- **D-10. `C-lyap`: a function `J` with `J(next) >= J(this)` across a change, or a summable
  decrease.** The wanted object is node B itself. `m1o-no-summable-shortcut` and the first-five-
  turn oscillation of `r2-g4-ledger-K6` are quoted, not derived. Ineligible: open external
  analysis.
- **D-11. Section 5 note-107 band facts:** the instantaneous bound `E_jk <= -eta W/(1-y)`, the
  gap `l <= G0`, the passage time `>= (h-1)d/(2V)`, and "nothing bounds the energy of the pair
  that leaves the band". Cited note, read through leaves. Ineligible: cited source and external
  analysis. M2BT-21/M2BT-22 are the arithmetic of `G0` only.
- **D-12. The meta-arguments of section 1 (faults 1, 3, 4):** that a crossing is in the middle
  of a stretch and not the start of an excursion, that "depending only on exact data" is false
  orbit-level and stronger than node B, and that "not a sum of per-switch losses" asks for an
  invariant. Arguments about the form of the claim, not finite implications. The scalar content
  is in M2BT-04 to M2BT-06 and M2BT-12.
- **D-13. The orbit-level claim as stated:** a `c, T > 0` from exact data with `u_ik >= c` for
  every safe orbit, and a `psi(e)` bounded below along every sequence of switches. Refuted only
  at state level, open orbit-level, equivalent to node B. Ineligible: open external analysis.
- **D-14. Every float, `Decimal`, seeded random, grid, CSV or finite integration** (the 200000
  draws, the 400 random states, the float infimum of `u_ik/W`, the L1/L2 return enclosures,
  the 195-start table). Numerical evidence; decides nothing.
- **D-15. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule; no eligible row uses
  one.
- **D-16. Every cited source:** notes 92, 107, 108, `s2-switch-certificate-carry`,
  `m2-turn-margin-formula`, `m2-gate-exact-decision`, and Hill stability (Marchal-Bozis,
  Szebehely, from memory). Quoted through the child or the leaves; none read for this extraction.

## Hypothesis audit

No desired conclusion is placed among the hypotheses. M2BT-04's `B - A >= 0` and M2BT-05's
`A - B > u_ij` are the exact gap conditions of the identity `(X)`, and the transfer conclusion
`u_ik >= e` is proved, not assumed. M2BT-06's threshold `T_j <= P_j - c` is a rearrangement, not
the missing bound on `T_j`. M2BT-15 to M2BT-19 take the sandwich and a per-turn bound as
antecedents. Nothing assumes the gate mechanics, the sandwich's derivation, orbit existence,
summability, or an invariant.

## Boundary

This ledger is a mechanical decomposition, not a proof of `m2-band-transfer`. It proves no
dynamical fact: no orbit-level carry, no margin floor along switches, no gate mechanics, no
existence of a witness orbit. It decides no start and closes no node. Every eligible row is a
single exact implication, conditional on the dropped joins and child conclusions named above.
`--sorries` on `general_theorem.totum.py` is unchanged. `strict_closed = false`; no strict closure
is claimed.
