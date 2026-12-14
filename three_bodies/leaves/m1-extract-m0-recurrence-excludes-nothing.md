# m1-extract-m0-recurrence-excludes-nothing: mechanical micro-ledger for child `m0-recurrence-excludes-nothing` under parent `M0`

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m0-recurrence-excludes-nothing` of parent `M0` in [`LEAF_B.md`](../LEAF_B.md). It is read-only:
no existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `M0`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

`LEAF_B.md`, row `M0` (read): **"No subsequent passage beyond S₁ -- Prove confinement for all
later times and still prove S2. Silence from an event search does not prove this case."**

The leaf [`m0-recurrence-excludes-nothing`](m0-recurrence-excludes-nothing.md) is an
*impossibility* statement about two tools, not about the orbit. Its corrected remaining claim
(section 5, read) is:

> There are rational starts with `E < 0` that are confined for all time (section 4), so M0 is not
> empty. Neither recurrence nor the virial identity can distinguish them from any other start.
> Both tools take the same value on a confined and an unconfined orbit: recurrence is silent on a
> null set that may contain every rational start, and the identity `I'' = 4E + 2U` holds for all
> orbits.

The claim has four case groups, all covered below: (a) recurrence gives no certificate (section 2,
four reasons); (b) the virial identity gives no upper bound on `I` (section 3, four sub-claims);
(c) the explicit confined rational Euler starts (section 4); (d) the semi-algebraic carried-set
exclusion (section 5). Every piece that fails the eligibility rule appears in DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order, substitution,
or quotient/remainder, with no field theory, no cited source, no read-only join, no external
analysis and no numerical evidence. Weakening a conclusion, widening a bound, or assuming the
desired conclusion as a hypothesis is not done. A parametric family is written with its parameter
range (`t` rational, `t != 0`) so that no limit, topology or Archimedean step is smuggled in.

## Setting used by the Euler rows

Three unit masses `m_1 = m_2 = m_3 = 1`, `G = 1`, plane coordinates. Fix rational `t != 0`, put
`a = 5 t^2` and `omega = 1/(10 t^3)`. Positions
`x_1 = (-a,0)`, `x_2 = (0,0)`, `x_3 = (a,0)`. Velocities `v_i = omega * (-y_i, x_i)`, the quarter
turn of `x_i` scaled by `omega`. `r_ij = |x_i - x_j|`. `T = (1/2) sum m_i |v_i|^2`,
`U = sum_{i<j} m_i m_j / r_ij`, `E = T - U`, `I = sum m_i |x_i|^2`, `I' = 2 sum m_i x_i . v_i`.
All quantities are exact rationals.

## Eligible ledger (M0R-01 to M0R-31, dependency order)

Legend: `Q` = rational. `show`/`exact` means the one step is an exact rational or polynomial
identity or inequality; no new proof rule is needed. Rows `M0R-27..31` are set/order/truth-table
steps, not arithmetic.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| M0R-01 | `t` in `Q`, `t != 0`; `a = 5 t^2`; `omega = 1/(10 t^3)` | `omega^2 a = 5/(4 a^2) = 1/(20 t^4)` | substitute `a,omega`: `omega^2 a = (1/(100 t^6))(5 t^2) = 1/(20 t^4)`, and `5/(4 a^2) = 5/(4*25 t^4) = 1/(20 t^4)` |
| M0R-02 | unit masses at `(-a,0),(0,0),(a,0)`, `a > 0`, `G = 1`; `acc_i` the sum of `1*(x_j-x_i)/r_ij^3` over `j != i` | `acc_1 = (5/(4a^2),0)`, `acc_2 = (0,0)`, `acc_3 = (-5/(4a^2),0)` | body 3 gets `-1/a^2` from body 2 and `-1/(4a^2)` from body 1, sum `-5/(4a^2)`; body 2 gets `-1/a^2 + 1/a^2 = 0`; body 1 is the mirror of body 3 |
| M0R-03 | M0R-01 and M0R-02; positions `x_1,x_2,x_3` of the Setting | `acc_i = -omega^2 x_i` for `i = 1,2,3` | `acc_2 = 0 = -omega^2 * 0`; for `i = 1,3` substitute M0R-01 into M0R-02, e.g. `(5/(4a^2),0) = omega^2(a,0) = -omega^2 x_3` |
| M0R-04 | Setting; `v_i = omega (-y_i, x_i)` | `v_1 = (0,-1/(2t))`, `v_2 = (0,0)`, `v_3 = (0,1/(2t))`; `|v_i|^2 = omega^2 |x_i|^2` | the quarter turn preserves the norm; `omega a = 5t^2/(10t^3) = 1/(2t)` |
| M0R-05 | M0R-04; `T = (1/2) sum |v_i|^2` | `T = omega^2 a^2 = 1/(4 t^2)` | two nonzero speeds equal `omega a`, so `T = (omega a)^2`; `(omega a)^2 = (1/(2t))^2` |
| M0R-06 | Setting; `U = sum_{i<j} 1/r_ij` | `U = 5/(2a) = 1/(2 t^2)` | `r_12 = r_23 = a`, `r_13 = 2a`; `1/a+1/a+1/(2a) = 5/(2a)`; `a = 5t^2` |
| M0R-07 | M0R-05, M0R-06; `E = T - U` | `E = 1/(4t^2) - 1/(2t^2) = -1/(4 t^2) < 0` | subtract over `4t^2`; `-1/(4t^2) < 0` since `t != 0` |
| M0R-08 | Setting | `sum_i x_i = 0`, `sum_i v_i = 0`, and every position `y`-coordinate is `0` | add the components: `-a+0+a = 0`, `-1/(2t)+0+1/(2t) = 0` |
| M0R-09 | Setting; `I = sum |x_i|^2` | `I = 2 a^2 = 50 t^4` | `|x_1|^2 = |x_3|^2 = a^2`, `|x_2|^2 = 0` |
| M0R-10 | integers `n,k`; `c = (n^2-k^2)/(n^2+k^2)`, `s = 2nk/(n^2+k^2)` | `c^2+s^2 = 1`, and `c,s` are rational | `(n^2-k^2)^2 + (2nk)^2 = (n^2+k^2)^2`; clear the common positive denominator; integer quotients are rational |
| M0R-11 | real `c,s` with `c^2+s^2 = 1`; `R = [[c,-s],[s,c]]`; `y` in `R^2` | `|R y|^2 = |y|^2` | expand `(cy_1 - s y_2)^2 + (s y_1 + c y_2)^2 = (c^2+s^2)(y_1^2+y_2^2)` |
| M0R-12 | Setting; `c,s` as M0R-10; `x'_i = R x_i`, `v'_i = R v_i` | `|x'_i-x'_j| = |x_i-x_j|`, `|v'_i| = |v_i|`, so `T,U,E` are unchanged (`E = -1/(4t^2)`); `x'_i, v'_i` are rational | apply M0R-11 to `x_i-x_j` and to `v_i`; every distance and speed is preserved; rationality is M0R-10 |
| M0R-13 | Setting; `R` as M0R-11; `x'_3 = R x_3` | `|x'_3 - x_3|^2 = 2 a^2 (1-c) = 50 t^4 (1-c)` | `x'_3 = (ca, sa)`, difference `(a(c-1), as)`; expand `a^2((c-1)^2+s^2) = a^2(2-2c)`; `a^2 = 25t^4` |
| M0R-14 | `c` as M0R-10 | `1 - c = 2k^2/(n^2+k^2)` | `(n^2+k^2) - (n^2-k^2) = 2k^2` over the common denominator |
| M0R-15 | integers `0 < n_1 < n_2`, fixed `k`; `c_i` from `n_i`; `d_i^2 = 2a^2(1-c_i)` | `d_2^2 < d_1^2` (the rotated start comes strictly nearer as `n` grows) | M0R-14: `1-c_i = 2k^2/(n_i^2+k^2)`; `n_2^2+k^2 > n_1^2+k^2 > 0`, so the quotient strictly decreases |
| M0R-16 | a time set `T`; maps `R_t` with `|R_t y| = |y|` for all `t`; `x_i(t) = R_t x_i(0)` with `x_i(0)` of the Setting | `|x_i(t)| = |x_i(0)|` for all `i,t`; `I(t) = 2a^2 = I(0)`; `max_i |x_i(t)| = a` | apply norm preservation to each `x_i(0)`, sum the squares, read the maximum; `|x_1| = |x_3| = a`, `|x_2| = 0` |
| M0R-17 | `T = (1/2) sum m_i |v_i|^2` | `2 sum m_i |v_i|^2 = 4T` | multiply the definition of `T` by two, then by two again |
| M0R-18 | `I'' = 2 sum m_i |v_i|^2 + 2S`; M0R-17 | `I'' = 4T + 2S` | substitute `2 sum m_i|v_i|^2 = 4T` |
| M0R-19 | M0R-18; `S = -U` | `I'' = 4T - 2U` | substitute `S = -U` |
| M0R-20 | `E = T - U` | `4T - 2U = 4(T-U) + 2U = 4E + 2U` | add and subtract `2U`: `4T-2U = 4T-4U+2U` |
| M0R-21 | M0R-19, M0R-20; `I'' = 4E + 2U`; `U > 0` | `I'' > 4E` | `2U > 0`, so `4E+2U > 4E` |
| M0R-22 | `E < 0` | `4E < 0` | multiply the inequality by the positive `4` |
| M0R-23 | `E < 0`; `U < -2E` | `4E + 2U < 0` (so `I'' < 0` whenever `I'' = 4E + 2U`) | `4E+2U = 2(2E+U)` and `2E+U < 0` by `U < -2E` |
| M0R-24 | `g > 0`; `U = 1/g + Z` with `Z >= 0` | `U >= 1/g` | add the nonnegative `Z` to `1/g` |
| M0R-25 | `0 < g < g'` | `1/g > 1/g' > 0` | the reciprocal is strictly decreasing on positive reals |
| M0R-26 | `E < 0`; `g > 0`; `(-2E)g < 1`; `U >= 1/g`; `I'' = 4E + 2U` | `I'' > 0` | `(-2E)g < 1` and `g > 0` give `-2E < 1/g`, so `2E + 1/g > 0`; then `I'' = 4E+2U >= 4E+2/g = 2(2E+1/g) > 0` |
| M0R-27 | `X` a set, `N` a subset of `X`, `x_0` in `N`, and "`P(z)` for every `z` in `X` minus `N`" | no instance of the universal applies at `x_0`; in particular `P(x_0)` is not implied | `x_0` is not in `X` minus `N`, so the quantified domain excludes it |
| M0R-28 | time set `{0,1,2}`, prefix `T = 1`, `P(0) = P(1) = true`, `P(2) = false` | "`P(t)` for all `t` in `[0,T]`" is true and "`P(t)` for all `t >= 0`" is false; a finite-prefix statement does not imply the all-time statement | evaluate the two universals on the stated finite model |
| M0R-29 | time set `N`; `near(n) = true` for every `n`; `beyond(1) = true` and `beyond(n) = false` for `n != 1`; `S1` a fixed threshold | "`near` holds infinitely often" is true and "no `beyond` at any time" is false; recurrence-type return does not exclude an excursion beyond `S1` | read the two predicates off the stated set model |
| M0R-30 | unit masses; positions `x_1 = (-1,0)`, `x_2 = (0,0)`, `x_3 = (1,0)`; state `A`: `v_1 = (-3/2,0)`, `v_2 = 0`, `v_3 = (3/2,0)`; state `B`: `v_1 = (3/2,0)`, `v_2 = 0`, `v_3 = (-3/2,0)`; `I' = 2 sum m_i x_i . v_i` | both states have `U = 5/2`, `T = 9/4`, `E = -1/4`; `I'_A = 6 > 0` and `I'_B = -6 < 0` | exact substitution: `I' = 2(x_1.v_1 + x_3.v_3) = 2(3/2+3/2) = 6` for `A`, `2(-3/2-3/2) = -6` for `B`; `T = (1/2)(9/4+9/4)`, `U = 1+1+1/2` |
| M0R-31 | given `I'' = 4E + 2U` (M0R-20); state `C`: `x = (0,0),(20/3,0),(40/3,0)`, `v_1 = (1/2,0)`, others `0`; state `D`: `x = (0,0),(10/3,0),(20/3,0)`, `v_1 = (1,0)`, others `0`; unit masses | `C`: `U = 3/8`, `T = 1/8`, `E = -1/4`, `I'' = -1/4 < 0`; `D`: `U = 3/4`, `T = 1/2`, `E = -1/4`, `I'' = 1/2 > 0` | exact distances `C: 20/3,20/3,40/3` and `D: 10/3,10/3,20/3`; sum the reciprocals; `E = T-U`; substitute `4E+2U` |

## Coverage of every case of the child's claim

| Case of `m0-recurrence-excludes-nothing` | Covered by | Status of the case |
| --- | --- | --- |
| (a) reason 1: "every rational start is a null set / almost every says nothing at one point" | M0R-27 (logical core) | the *logical* exclusion is eligible; the measure/countable-null step is D1 |
| (a) reason 2: a return near `x0` is consistent with an excursion beyond `S1` | M0R-29 | predicate independence only; the physical realization is D12 |
| (a) reason 3: no bound on the return time; a finite run cannot decide all later `t` | M0R-28 | finite-prefix vs all-time, eligible as a truth table |
| (a) reason 4: recurrence is the wrong object (no `J` of whole motions) | none | D12 (conceptual/read join) |
| (a) Poincare theorem and finite invariant measure hypothesis | none | D2 (cited source, measure theory) |
| (b) Lagrange-Jacobi statement `I'' = 4E + 2U` | M0R-17, M0R-18, M0R-19, M0R-20 | algebraic substitution only, conditional on `S = -U`; the derivation of `S = -U` is D4 |
| (b) lower bound only: `U > 0` gives `I'' > 4E`, and `4E < 0`; `I'' < 0` is attainable | M0R-21, M0R-22, M0R-23, M0R-31 | order and exact witnesses |
| (b) no upper bound: `U >= 1/g`, `U` large when a pair is tight, circularity | M0R-24, M0R-25, M0R-26 | the order content is eligible; "circular" is D7 |
| (b) `I'' > 0` persists when a pair is tight | M0R-26 | eligible order step from `(-2E)g < 1` and `U >= 1/g` |
| (b) time average argument | none | D6 (external analysis, assumes confinement) |
| (c) force balance and `E < 0` of the Euler start | M0R-01 to M0R-07 | eligible exact algebra |
| (c) centre of mass, momentum, collinearity, moment of inertia | M0R-08, M0R-09 | eligible exact algebra |
| (c) rational rotation family, rotational invariance, rationality | M0R-10 to M0R-12 | eligible exact algebra |
| (c) rotational starts come nearer (`1-c`, decreasing gap) | M0R-13, M0R-14, M0R-15 | exact formula and strict decrease; "arbitrarily near / dense" is D10 |
| (c) the Euler start is a rigid rotation for all time, hence confined | M0R-16 (kinematic part) | the norm-preserving bound is eligible; "is a rigid rotation for all time" is D3 |
| (d) `I, I', U` give no carried semi-algebraic set | M0R-30, M0R-31 (sign witnesses) | sign non-constancy at exact states is eligible; the carried-set exclusion is D8/D9 |
| (d) "no never-left bounded set from `I,I',U`" heuristic | none | D8 (hand argument, not a proof) |
| Section 6 open items: unstable rational start, recurrence failure | none | D13, D14 |

No case of the child is omitted: the eligible rows are the mechanical part of each case that
survives the rule; every other part appears in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | Reason 1's measure step: rational starts are countable, a countable set is null for every atomless measure, so the Poincare exceptional set may contain every rational start | measure theory; chemlean has no measure term (the child's section 6.3 says the step "can be moved into chemlean once chemlean has a measure term"); hand join 1; not finite algebra. Only the set-instantiation core M0R-27 is kept |
| D2 | Poincare recurrence theorem itself; finite invariant Liouville measure; completeness of the flow; invariance and non-compactness of `{E=e}` | cited textbook (not read); measure theory and dynamical systems; named `sorry` `recurrence_needs_a_finite_invariant_measure_that_is_not_shown` |
| D3 | "The Euler start is a rigid rotation for all time, so confined for all time": rotation-equivariance of the force plus ODE uniqueness; the program checks only the `t=0` acceleration | hand join 1; external ODE analysis. Only the kinematic norm-preserving bound M0R-16 is kept; the dynamical antecedent is dropped, so "M0 is not empty" is NOT concluded here |
| D4 | Derivation of `I' = 2 sum m x.v` and `I'' = 2 sum m|v|^2 + 2 sum m x.a` (product rule on an abstract trajectory), and `S = sum m x.a = -U` (Euler homogeneity of the degree-`-1` potential) | hand join 2; calculus and a homogeneity/chain-rule step, external analysis. Only the algebraic substitution M0R-17 to M0R-20, conditional on `S = -U`, is kept |
| D5 | Integrating `I'' >= 4E` to `I(t) >= I(0) + I'(0)t + 2E t^2`, and the limit `t -> infinity` going to `-infinity` for `E < 0` | external analysis (integration, limits); not a finite algebraic step |
| D6 | The long-time average of `I''` tends to `0`, so the mean of `U` is `-2E` | external analysis and it assumes confinement, which is the conclusion (section 3.4 calls it "the conclusion, not a tool") |
| D7 | "To bound `I` above one needs an upper bound on `U`; the argument is circular" | a proof-strategy/dependency statement, not a single elementary implication. Only the order facts M0R-24 to M0R-26 survive |
| D8 | Section 5: `I, I', U` carry no semi-algebraic barrier; "no never-left bounded set" | explicitly a hand argument, "not a proof: no non-confined orbit with the same `(E,I,I',U)` at a point is exhibited"; hand join 5; relies on the `the_end_state` "edge of whole motions" read |
| D9 | "A barrier `p(x,v) <= 0` is carried only if `p` is kept or trapping with `p' <= 0` on its level set" | requires differentiating along the flow on a level set, external dynamical analysis; not finite algebra |
| D10 | The rotated confined starts "come arbitrarily near" and are "dense in a continuum" | limit and topology (Archimedean choice of `n`, continuum density); only the exact gap formula and strict decrease M0R-13 to M0R-15 are kept |
| D11 | Section 3.1 line "`I'' > 4E` with `E < 0`, so `I` is not even convex" | not a valid implication as stated: `I'' > 4E` with `4E < 0` does not force `I'' < 0`. Replaced by the exact order row M0R-23 and the exact witnesses M0R-31, which show `I'' < 0` is attainable and `I'' > 0` is attainable at `E = -1/4` |
| D12 | Reason 2's physical excursion, and reason 4 (recurrence is the wrong object; no `J` of whole motions with a margin at each turn) | the physical realization needs an orbit existence statement (external dynamics); the `J`-object mismatch is a read join on `the_end_state.chem.py`. Only the predicate independence M0R-29 is kept |
| D13 | The named `sorry` `a_rational_start_that_is_not_confined_exists_next_to_a_confined_one`: a rational start near the Euler start that provably leaves `R <= S1` | open; needs an instability result for the Euler orbit (literature, not read) and an exact rational unstable direction; nothing is exhibited and nothing is refuted |
| D14 | "Every rational start recurs / some rational start does not recur" | open; beyond a finite-measure argument and beyond exact algebra |
| D15 | Cited sources: Poincare recurrence, Lagrange-Jacobi textbook form, Chazy/Alekseev `E<0` ejection, Euler-orbit instability, Bruns | cited mathematical sources, not read in repo form; nothing may rest on them |
| D16 | Euler starts are collinear equal-mass (symmetric), so they "do not serve as an instance of M0 for the open leaf" | a read join about `the_end_state.chem.py` (needs no symmetry); conceptual, not a mathematical obligation |
| D17 | The chem-file samples: 200 exact random states for the LJ identity, three exact gaps for the tight-pair check, five Pythagorean rotations | exact-sample checks, not proofs of the general identities; numerical/sample evidence, not elementary obligations. (There is no float run in this file; all numbers are Fractions) |
| D18 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition and any integral or trig atom | explicitly ineligible by the round rule. The rotation rows use polynomial identities `c^2+s^2=1` and norm preservation, not `A15`; no route may import `A06` or wave-integral composition |
| D19 | The three named sorries of the chem file: `recurrence_needs_a_finite_invariant_measure_that_is_not_shown`, `every_rational_start_is_in_a_null_set`, `a_rational_start_that_is_not_confined_exists_next_to_a_confined_one` | the first two rest on a measure/set-theoretic join not in chemlean (D1, D2); the third is the open statement of D13 |
| D20 | The child's headline "M0 is not empty" as a completed claim | depends on D3 (the all-time rigid rotation). Only the conditional kinematic bound M0R-16 is kept; no row asserts nonemptiness |
| D21 | Hand joins 1-6 listed at the top of the child `.md` (countable null, LJ proof, all-time confinement, corrected "nearby" statement, exclusion of `I,I',U`, collinear-only LJ sample) | unproved read-only joins; ineligible by the rule |

## Boundary

This ledger is a mechanical decomposition, not a proof of `m0-recurrence-excludes-nothing` or of
`M0`. It proves neither nonemptiness nor confinement for all later times; it proves no carried-set
exclusion. Every eligible row is a single exact implication; every piece that needs measure
theory, a cited source, a read join, external ODE/analysis, integration, a limit, `A06`/`A15`/
wave-integral composition, or sample evidence is named in DROPPED. `--sorries` on
`general_theorem.chem.py` is unchanged, and no row is a self-declared strict closure.
