# m1-extract-f3: mechanical micro-ledger for child F3 under parent F

Scope: child **F3** ("zero-energy classification and clearance") of parent **F** in
[LEAF_B.md](../../LEAF_B.md), as carried by
[b4-f-foundations-f3-clearance-of-parabolic-orbits.md](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
and its program. Read for this extraction: those two files, the child list in
[m1-micro-inventory.md](m1-micro-inventory.md) (F3 under F), and only the dependency
sections needed to name the blockers (`b4-f-foundations-rational-cp-and-pericentre.md`
sections 2g and 3f for r37 and r38/O1; `f3-verdict-semantics-cp.md` for the F-a/F-b/F-c
and STAY conventions). No other leaf was opened.

Method. Each eligible row is one elementary obligation with exact hypotheses, an exact
conclusion, and **one** proof step: total order, substitution, one rearrangement, one
addition of inequalities, one sign division, or one closed rational computation. The rows
are the mechanical core of the child's comparison claim (Theorem P item 2 and the
collision case of Theorem R), the exact arithmetic witnesses in sections 4 and 6 of the
leaf, and the scalar energy-split implication. They do not close F3.

Legend. **ELIGIBLE** = a self-contained order/substitution/arithmetic implication that an
existing chemlean construct can check (`exact`, `@theorem`, `show`, `given`/`show`).
**DROPPED** = excluded from the eligible list; the reason is one of the task's triggers
(A06/A15/wave integral, cited source, unproved read-only join, external analysis, numerical
evidence) or an open question.

No float appears anywhere in F3 or in this ledger. No row needs A06 (FTC/integral), A15
(symbolic trigonometry), or wave-integral composition; those triggers do not apply to any
piece of F3.

## Eligible obligations

| id | exact hypotheses | exact conclusion | one proof step | deps | source (checked by) |
|---|---|---|---|---|---|
| F3-O1 | `m`, `d` are real (rational) scalars. | `m > d` or `m <= d`. | total order / excluded middle. | none | md §3 item 2, §5; order dichotomy |
| F3-O2 | `g`, `m`, `d` real; `g >= m`; `m > d`. | `g > d`. | transitivity of `<`. | none | md §3 item 2; program `a_gap_at_least_the_minimum_clears_the_distance` |
| F3-O3 | `g`, `m`, `d` real; `g = m`; `m <= d`. | `g <= d`. | substitute `m` for `g`. | none | md §3 item 2, boundary remark; program `the_attained_minimum_at_most_the_distance_is_a_hit` |
| F3-C1 | `g` is a gap at a finite time `t`; `g = 0`; `d > 0`. | `g <= d`. | substitute and `0 <= d`. | none | md §5, collision case |
| F3-C2 | `m = 0`; `d > 0`. | not `(m > d)`. | substitute: `0 > d` is false. | none | md §5, collision case |
| F3-A1 | none; `gaps = (1, 1, 2)`. | `min(gaps) = 1` and `min(gaps) <= 10`. | evaluate a finite minimum and one rational comparison. | none | md §4; program `the_small_homothetic_parabolic_orbit_hits_distance_ten` |
| F3-A2 | none; `gaps = (10, 10, 20)`. | `min(gaps) = 10` and `min(gaps) > 9`. | evaluate a finite minimum and one rational comparison. | none | md §4; program `the_clearing_homothetic_start_has_minimum_gap_ten` |
| F3-A3 | none. | `(1/2) * ((1/2)^2 + 0^2 + (1/2)^2) = 1/4`. | exact rational arithmetic. | none | md §4; program `both_homothetic_directions_have_energy_zero` |
| F3-A4 | none. | `1/10 + 1/10 + 1/(2*10) = 1/4`. | exact rational arithmetic. | none | md §4; program `both_homothetic_directions_have_energy_zero` |
| F3-A5 | none. | `1/4 - 1/4 = 0`. | exact rational arithmetic. | none | md §4; program `both_homothetic_directions_have_energy_zero` |
| F3-A6 | none. | `5/(2*10) = (1/2)^2`. | exact rational arithmetic. | none | md §6 item 2; program `the_collapsing_start_is_parabolic_and_hits_at_forty_thirds` |
| F3-A7 | none. | `(3*(40/3)/2)^2 * (5/2) = 10^3`. | exact rational arithmetic. | none | md §6 item 2; program `the_collapsing_start_is_parabolic_and_hits_at_forty_thirds` |
| F3-A8 | `mu` is one of `1, 2, 10`. | `(3*((40/3)*mu^3)/2)^2 * (5/2) = (10*mu^2)^3`. | substitute each `mu` and expand. | none | md §6 item 2; program `the_scaling_family_hits_after_any_horizon` |
| F3-A9 | none. | `(40/3) * 2^3 = 8 * (40/3)`. | exact rational arithmetic. | none | md §6 item 2; program `the_scaling_family_hits_after_any_horizon` |
| F3-E1 | `w > 0`; `V > 0`; `w <= V`. | `w^2 <= V^2`. | squaring is monotone on nonnegative reals. | none | md §6 item 1; program `escape_forces_a_negative_pair_energy` |
| F3-E2 | `0 = mu*h + mu3*V^2/2 + U`. | `mu*h = -(mu3*V^2/2) - U`. | subtract the other two terms. | none | md §6 item 1; same program |
| F3-E3 | `-m3*M/Lam <= U`. | `-U <= m3*M/Lam`. | multiply by `-1`, reversing the order. | none | md §6 item 1; same program |
| F3-E4 | `A <= B`; `C <= D`. | `A + C <= B + D`. | add the two inequalities. | none | md §6 item 1; same program |
| F3-E5 | `mu > 0`; `mu3 > 0`; `w > 0`; `V > 0`; `m3 > 0`; `M > 0`; `Lam > 0`; `0 = mu*h + mu3*V^2/2 + U`; `-m3*M/Lam <= U`; `w <= V`. | `mu*h <= -(mu3*w^2/2) + m3*M/Lam`. | rewrite by E2, replace `V^2` by `w^2` downward (E1 scaled by `-mu3/2`), use E3, then add (E4). | F3-E1, F3-E2, F3-E3, F3-E4 | md §6 item 1; program `escape_forces_a_negative_pair_energy` first `show` |
| F3-E6 | `mu3*w^2/2 > m3*M/Lam`. | `-(mu3*w^2/2) + m3*M/Lam < 0`. | move the positive difference to the other side. | none | md §6 item 1; same program |
| F3-E7 | `mu > 0`; `mu*h <= -(mu3*w^2/2) + m3*M/Lam`; `mu3*w^2/2 > m3*M/Lam`. | `h < 0`. | E6 makes the bound negative; transitivity gives `mu*h < 0`; divide by `mu > 0`. | F3-E6 | md §6 item 1; program `escape_forces_a_negative_pair_energy` second `show` |

## What these rows cover, and what they do not

- **Comparison claim (Theorem P item 2).** F3-O1 makes the split `m > d` / `m <= d`
  exhaustive. F3-O2 is the CLEAR direction; F3-O3 is the HIT direction, including the
  boundary `m = d`. These three order facts are the whole mechanical content of
  "CLEAR(`d`) iff `m(x) > d`"; the remaining inputs are the attainment of `m(x)` and the
  definitions of CLEAR/HIT, both dropped below.
- **Collision case of Theorem R.** F3-C1 and F3-C2 are its order content: a zero gap is at
  most `d`, and `m = 0` fails `m > d`. The `noCOLL` case is not covered here; it is the
  F-b read join, dropped.
- **Counterexample arithmetic.** F3-A1 to F3-A5 are the exact finite values used by the
  strong-reading refutation and the clearing example. Only the arithmetic is kept; the
  geometric reading is dropped.
- **Timeout arithmetic.** F3-A6 to F3-A9 are the exact rational identities behind the two
  hit-time computations and the scaling law. Only the arithmetic is kept; the general
  timeout statement is dropped.
- **Escape energy split.** F3-E1 to F3-E7 are one self-contained scalar implication: from
  the stated energy equation and bounds, `mu*h < 0`. The physical reading ("the pair is
  bound") and the certificate conclusion are dropped.
- **No closure.** No row is a proof of F3, and no row claims strict closure. The effective
  decision `m(x) > d` for rational starts, the attainment of `m(x)`, the read joins, and
  the geometric readings are all absent from the eligible list.

## Dropped (ineligible) pieces

Each line names the piece and the trigger that makes it ineligible.

| dropped piece | why ineligible |
|---|---|
| D1. Theorem P item 1: `m(x)` is attained at a finite time and `m(x) > 0`. | External real analysis: continuity on `[0, infinity)`, `r_ij -> infinity`, compactness/EVT, and an infimum over an interval. chemlean has no function, limit or compactness term former. |
| D2. `F-b` (`what_is_left_at_zero_energy`): `E = 0`, no collision, not `ESC` give `ALLPART`. | Unproved read-only join (J1/J2): the repo theorem's body was not re-run, and the hypothesis match is read. |
| D3. `F-a` (`at_zero_energy_the_size_grows_for_ever`). | Unproved read-only join (J1): stated conclusion taken by reading, not checked here. |
| D4. `F-c` (`at_zero_energy_all_speeds_shrink_with_the_distances`). | Unproved read-only join (J1/J2): same reason. |
| D5. Theorem R, `noCOLL` branch: `E = 0`, noCOLL, not `ESC` give CP, then Theorem P gives the comparison. | Depends on D2 and D1, i.e. a read-only join plus external analysis. |
| D6. Theorem R as the statement "on every not-`ESC` start the verdict is the single comparison `m(x)` vs `d`". | Depends on D2, D5 and the case split over `noCOLL`; the `noCOLL` half is a read join. |
| D7. Report soundness (clause (i), section 9): `CP(x)` is a true implication. | Depends on D2 and D4 and on the read hypothesis matching J2. The logical form alone is empty; the content is the join. |
| D8. Boundedness at zero energy (section 7): `STAY` is false for every exact start. | Depends on D3 for the `noCOLL` case, on the read convention J4 (`STAY` = exists for all time and bounded) for the collision case, and on the semantics of "all-time solution". |
| D9. Strong-reading refutation as a geometric claim: the expanding Euler homothetic start is completely parabolic and hits distance 10. | Needs the homothetic ansatz and scaling law J3 (read from `f3-exact-homothetic-clearance` and its Euler splice), the physical definitions of `E`, `T`, `U`, parabolic and HIT, and the assertion that all gaps tend to infinity. Only its arithmetic survives as F3-A1 to F3-A5. |
| D10. Clearing example as a geometric claim: the scaled homothetic start has minimum gap 10 and clears every `d < 10`. | Same J3 join and physical reading as D9. Only F3-A2 to F3-A5 survive. |
| D11. Timeout refutation as a general statement: for every horizon some exact `E = 0` start hits later. | Quantifies over all horizons, needs the homothetic family J3 to be actual solutions, and needs the unboundedness of `(40/3) mu^3`. Only the exact instances F3-A6 to F3-A9 survive. |
| D12. "An escape certificate is not a NOHIT certificate" (section 6 item 1). | Needs Claim K of `f3-no-open-clearance-near-euler-cp` (read-only join) and the leaver-test semantics J5. Only the scalar algebra F3-E1 to F3-E7 survives. |
| D13. The residual decision `f3_clearance_of_parabolic_orbits`: decide `m(x) > d` for every exact rational `E = 0` start with not `ESC`. | Open. It is the child's unclosed claim, and it reduces to r38/O1 plus r37 (D14, D15). No method is known. |
| D14. r38/O1: a rational completely parabolic (`m(x) > 0`) start, or a proof none exists. | Open question about rational points of the real-analytic stable manifold `W^s(N) \ N`; cited leaf `b4-f-foundations-rational-cp-and-pericentre` section 3f. External analysis plus an unproved read-only join. |
| D15. r37: the rational boundary tie `m(x) = d` with `m(x) > 0` not attained at `t = 0`. | Open; a codimension-one arithmetic/transcendental condition on the limiting periapse, with a rational-square obstruction. Cited leaf, external analysis. |
| D16. Homothetic ansatz and scaling law J3: `x_i = s(t) a_i` solves Newton for a central configuration; `x -> mu^2 x`, `v -> v/mu`, `t -> mu^3 t`. | Cited source, read only; no program checks that the ansatz is a solution. |
| D17. `STAY` convention J4: exists for all time and bounded. | Read convention from `f3-verdict-semantics-cp` section 3 and `LEAF_B.md`; a choice of words, not a checked implication. |
| D18. Leaver-test table and circularity J5: "one leaves for good unless two of them hit"; `fact_zero_one_leaves` assumes no hit; Kepler pericentre `q <= c^2/mu`. | Read-only join from `for_ever_parting.chem.py` and `f3-no-open-clearance-near-euler-cp`; an unproved read join. |
| D19. Hypothesis matching J2 between the report/Theorem R and F-b/F-c. | Read, not checked. |
| D20. HIT/CLEAR naming convention: HIT means "some gap at most `d`", CLEAR means "every gap greater than `d`". | Repository definition read from `general_theorem.chem.py` top. The inequality content is already eligible as F3-O2, F3-O3; the naming is a read convention. |
| D21. Sources: Marchal and Saari 1976 (quoted, not read); Chazy 1922, McGehee 1974, Fenichel, Saari 1971, Hirsch-Pugh-Shub, Moulton (quoted through other leaves). | Cited mathematical sources, marked as not read. Nothing eligible rests on them. |
| D22. Numerical or float evidence. | The F3 program uses no float. The float scans mentioned in the r37/r38 dependency leaf are evidence only and are not used here. No float is admitted into the ledger. |
| D23. Parent-interface statement (section 8): the program returns the report and `UNKNOWN` for clearance; `HYP-F3` passed to T1. | Program semantics and an interface promise, not a mathematical implication; depends on D6 and D13. |
| D24. A06/FTC, A15/symbolic trigonometry, wave-integral composition. | Not used anywhere in F3. No integral, no symbolic angle, and no wave integral occurs in the child's claim; these triggers apply to no row above. |

## Note on the directly linked dependency

[m1-micro-inventory.md](m1-micro-inventory.md) lists F3 as one of the three non-strict
children of F, with the evidence line "zero-energy classification and clearance; clearance
open". The blockers that make F3 non-strict are exactly D1, D2, D13, D14 and D15: the
unproved attainment, the read join to the zero-energy classification, and the two open
questions r37 and r38/O1. The eligible rows above are the order, substitution and arithmetic
steps that sit beneath those blockers; they neither discharge them nor claim to.
