# h4-k5-tie-p-adic-jet-tree: one universal residue-ideal certificate for the tie repair

Leaf `h4-k5-tie-p-adic-jet-tree` (serves k5, the tie sign and the repair of note 187; kind
computation, tractability 2/5).
Program: [h4-k5-tie-p-adic-jet-tree.chem.py](h4-k5-tie-p-adic-jet-tree.chem.py).

**Status: reduced.** This leaf replaces the leaf-by-leaf readings of the tie repair with one
object, a tree of *jet levels* ordered lexicographically by (arc order, difference above
`2p+3j`, p-adic digit, pole order). It constructs the tree, proves the finite and algebraic parts
of the certificate at `U_b`, and reduces the lemma to five named open statements: the level step
(individual vanishing), the difference-nine logarithm (K4/K5), the difference-ten single tide
(V4 and the `b = 1, d = 1` rows), the `a > 0` and arc-variation rows, and the cancel branch.
None of the five is proved here. So the lemma is **not closed**: it is not shown that the tree
terminates in a nonzero fixed Laurent/monodromy coefficient, and no explicit infinite tie is
constructed. The two known refutations are carried through to the parent in section 10.

The program prints the lines above its `@main`. `uv run chemlean` reports
`not finished (11 assertions, 15 theorems; resting 5 on sorry, 6 on assumptions)`, and
`--sorries` lists exactly the five sorries named in section 11.

## Joins made by reading (no program checks them)

* **J1.** Note 129 sec 2 to 5 and 7 (**read in full**): the budget (2); the Neumann series
  `chi = delta^-1[(1-M)H1 + {Z0, chi}]`; that each `f B` bracket acts by `-B0` and each
  exceptional division is by `sigma i p`; the ideal rule of sec 3 (mean tides preserve the ideal
  of functions vanishing at zero eccentricity); the weight-saturation shapes of sec 4 and sec 7.
* **J2.** Note 187 sec 2 to 4 (**read**): the chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u + u^3/3`, the two quadratics `G = A(1-u^2)+2Ju` and `F = C(1-u^2)-2Du`, `AD+JC = -nl/2`,
  and the order-six pole comparison. The phase convention of `A, C` is **not** checked (its own
  leaf join J4).
* **J3.** Leaf `r3-k9-uc-ub-order-ten-row-J5` (**read in full**): at `U_b` the Delta-7 top pole is
  O7 (pole 5), above R7c (pole 4); the Delta-10 single tide has `Q10+- = -4 n^4 N1` and `R^-9`
  coefficient `105 c M_(p+4) n^4 N1`; the level identity `N(j)+4 = N(j+1)+1`; rules V1 to V5.
* **J4.** Leaf `r3-k9-uc-ub-order-eight-nine-rows` (**read in full**): the Delta-9 second p-adic
  digit is the logarithm `L_sigma = g (log G_sigma - log G_sigma(0)) H_sigma`, branching only at
  a zero of `G`; K4 (no other term branches there) and K5 (the second-digit system lifts to
  characteristic zero). This leaf's own refutation is conditional on K4, K5 and the sorry
  `arc_variations_are_meromorphic`.
* **J5.** Leaf `r3-k5-tie-cancel-branch-next-order` (**read in full**): on Sigma with odd parity
  every listed row cancels, and no survivor of the listed type occurs below difference 7.
* **J6.** Leaf `r3-k5-tie-pole-comparison-on-G-eq-F` (**read in full**): the characteristic-0 pole
  comparison on one quadratic `G = F`, and the descent of note 187 sec 3.
* **J7.** Leaves `r3-k5-tie-single-convention-derivation`, `r3-k5-tie-reality-parity-principle`
  (**read in full**): the tie sign on Sigma in one convention (section 8).
* **J8.** Leaf `r3-k5-tie-radial-scalar-frobenius-join` (**read in full**): the radial scalar
  `kappa_p e_1(t^p)` and its Wieferich dichotomy (section 8).

## 1. The universal residue ideal

Fix an exact rational launch and an algebraic arc `t -> (e(t), z(t))` produced by the descent of
notes 186 and 187 (join AR of J8). At an order `N` the normal-form equation of note 129 reads, as
a function of the chart variable `u`,

    (fixed part) + sum_i c_i phi_i = const,                                            (E)

where the `phi_i` are the *row functions* (radial `1/R`, `A_a = R^(2a-2)/G^a`, `B_1 = B0(R/G)`,
row 1 `R^2/G^3`, row 2 `B0(R/G)`, the order-six `Y3^2/R^5`, and the order-ten tide `F10`) and the
`c_i` are the row scalars, some unknown, some fixed.

Define the **universal residue ideal** `I` of the launch to be the ideal generated, over the
launch's number field, by all leading Laurent coefficients of the row functions at the critical
points `u = +-i` and at the zeros of `G` and `F`, together with the Taylor coefficients of their
finite derivative lists at `u = 0`. The **minors** are the maximal minors of the finite
derivative-list matrix `M = [ d^k phi_i / du^k ]`. The equation (E) is decided by:

* **(F, full rank)** if `M` has full column rank on the present rows, then all `c_i = 0`
  (section 6);
* **(T, termination)** if the fixed part's leading coefficient at some critical point is nonzero
  and outside the span of the present rows' leading coefficients and the constants, then (E) is
  inconsistent (section 6).

This is the "compute the residue ideal and its minors directly" of the strategy. The program
checks the scalar-peeling form (F) and the linear form (T); the rank of `I` at every level is read
from note 129 sec 3 and J6.

## 2. The lexicographic jet order

A **jet level** is a tuple `(arc, diff, digit, pole)`: `arc` is the t-degree (the launch order),
`diff` the difference above `2p+3j`, `digit` the p-adic digit index, `pole` the pole order at the
critical points. Order levels lexicographically.

```text
R7c  = (0, 7,  0, 4)     Delta-7 row R7c, pole 4
O7   = (0, 7,  0, 5)     Delta-7 row O7, pole 5
LOG9 = (0, 9,  1, 0)     Delta-9 logarithm, second digit, no pole at +-i
Q10  = (0, 10, 0, 9)     Delta-10 single tide, pole 9 at +-i
```

The program (`the_jet_order_is_lexicographic_and_total`) checks that on these levels the order is
strict, total and transitive, that the minimal nontrivial level is `R7c` and the maximal is `Q10`.
So the tree has a unique minimal successor at each node — the "p-adic minimal jet".

## 3. The finite certificate at U_b (proved)

**3.1 The level identity.** `N(j) = 2p + 3j` (note 129 sec 4), so `N(j) + 4 = N(j+1) + 1`
(program `order_plus_four_equals_next_order_plus_one`). Consequence: the Delta-10 single tide of
index `j` sits at the same t-degree as the Delta-7 rows of index `j+1`. The Delta-10 equation
(power `p^j`) exists only after the Delta-7 scalars vanish modulo `p` at digit `j+1` — one by one
(section 4).

**3.2 The Delta-7 pole comparison.** At `U_b` the top pole at Delta 7 is O7's, of order 5, one
above R7c's order 4 (J3; program `o7_pole_beats_r7c_pole`). So the lexicographically minimal
nontrivial pole at `U_b` is 5, not 4, and Delta 7 is the first nonempty level. (Round 2 had
R7c alone, pole 4; O7 was missing.)

**3.3 The Delta-10 scalar.** With `w = n + il`, `Re w^4 = -4n^4` on `U_b` (`l^2 = n^2`), so
`Q10+ = Q10- = -4 n^4 N1` (`q10_scalar_on_u_b`). It is nonzero: `N1^2 = 1 - n^2 >= 1/2` and
`n^2 >= mu > 0` give `(4 n^4 N1)^2 = 16 n^8 N1^2 >= 8 n^8 > 0`
(`q10_is_not_zero_on_u_b`). The `R^-9` coefficient `105 c M_(p+4) n^4 N1` is nonzero for
`alpha != gamma` and `p` outside the finite set of J3.

**3.4 The Delta-9 monodromy coefficient.** The Delta-9 fixed term is
`g D-bar A (log G - log G(0)) H_+` with `H_+ = (C_+ R^2 + D-bar Y3^2)/R^5` (J4). Write
`Y3(u) = n(1-u^2) + 2 l u`. The u-coefficient of `Y3^2 + c R^2` is `4 n l` for **every** `c`,
because the only first-power term is `4 n l u (1-u^2)` (program `log_coefficient_is_nonzero`,
verified by a centred difference). So `H_+` is not the zero function when
`D-bar != 0` (`alpha != gamma`), `A != 0` and `n l != 0`. The monodromy of `H_+ log G` about a
zero of `G` is then nonzero — **provided** the log is really in the equation (K4/K5, section 5).

## 4. The level step: individual vanishing (sorry)

**Claim.** At t-degree `l(N(j)+4)` the `p^(j+1)` equation (order seven for index `j+1`) forces the
scalars of R7c and O7 to vanish mod `p` **one by one**, not merely as a relation
`sum_i c_i Phi_i = 0 mod p`.

**Why one by one.** A mere relation leaves `(sum_i c_i Phi_i)/p` in the `p^j` equation, bringing
in the next p-adic digits of `Phi_i` with no controlled shape. When each `c_i = p c_i'`, the `p^j`
equation gets `c_i' Phi_i'` with `Phi_i'` one more `d/dT`; this is how the `x = 1` exceptional
rows enter at higher differences. So the tree branches only if the scalars vanish individually.

The program's `top_pole_forces_its_scalar_to_vanish` proves the scalar-peeling form: if `s_1` has a
pole of order `k` at `z` with nonzero leading coefficient `a_1` and no other term carries
`(u-z)^-k`, then comparing `(u-z)^-k` coefficients gives `c_1 a_1 = 0`, hence `c_1 = 0`. The
induction over the rows is the sorry `individual_vanishing_at_every_level` (= the sorry
`the_level_j_plus_one_vanishes_first` of J3): it needs the residue ideal to be full rank at
**every** level, for every `j`, which is read from note 187 sec 3 and J6, not derived here.

## 5. Difference nine: the logarithm, with full K4/K5 (sorry)

The J4 leaf derives that the second p-adic digit at order `N(j+1)` contains
`B0^n[G^p R^(-2p) H] = g[B0^n H + p sum_m C(n,m) B0^m(log(G/R^2)) B0^(n-m)H] mod p^2`
(exact check for `p = 13, 17, 19`, `n <= 4`). Over `n` its generating function is
`L_sigma(T) = g (log G_sigma(sigma T) - log G_sigma(0)) H_sigma(sigma T)`. At a zero `u0` of `G`,
continuing about a small loop gains `2 pi i (mult) g A H_+`, which must vanish; but `H_+ != 0`
(section 3.4). So `J = 0` fails at Delta 9, **below** the single tide Q10 at Delta 10.

This is the sorry `difference_nine_log_is_the_first_monodromy_obstruction`. It rests on:

* **K4.** Every other valuation `-j` term at that degree is meromorphic at the zeros of `G, F`.
  Its arc-variation part is the outline sorry `arc_variations_are_meromorphic` (J4 sec 6.3 item 4).
* **K5.** The second-digit system lifts to characteristic zero (J4 sec 6.4).
* The two quadratics have disjoint zeros, `AD + JC = -nl/2 != 0`, and avoid `u = +-i`.

The scalar identity `H_+ != 0` itself is proved (section 3.4). What is open is that the log really
appears with this coefficient (K4/K5), i.e., that no other term branches at `u0`.

## 6. The obstruction criterion and termination (proved)

The program proves the two decisive forms of (E):

* `full_rank_forces_all_scalars_to_vanish`: a strictly-triangular leading system `a_ii c_i = 0`
  with `a_ii != 0` gives every `c_i = 0`. This is (F); its rank-persistence over `F_p` is J3 of
  the Wieferich audit (read).
* `fixed_leading_coefficient_outside_the_span_is_a_contradiction`: if the fixed part's leading
  coefficient `g_k` at `z` is unmatched by the present rows, the coefficient comparison reads
  `g_k = 0`. Given `g_k != 0`, (E) is inconsistent. This is (T).

Together with section 3 these give: at Delta 7 the top pole 5 (O7) or the pole 4 (R7c) forces its
scalar first (peeling); at Delta 9 the log term, if present, forces a contradiction; at Delta 10
the single tide enters only after the Delta-7 scalars vanish.

## 7. The dichotomy (proved combinatorially; the branches are open)

**Lemma (dichotomy).** The tree is finitely branching at every node (finitely many rows at each
level) and its levels strictly increase in the lexicographic order. So either the descent reaches a
level whose residue ideal has a fixed nonzero Laurent/monodromy coefficient outside the span
(section 6: termination, a contradiction), or it never does, and the levels give an explicit
infinite formal tie with all coefficients constructed.

The program states this (`the_jet_tree_terminates_or_has_an_infinite_tie`); König's lemma is the
standard combinatorial join (textbook). Neither branch is decided: section 5 would decide it for
termination at Delta 9, section 8 for the cancel branch, and section 9 keeps the rest open. The
sorries `individual_vanishing_at_every_level`, `difference_nine_...`,
`difference_ten_...`, `a_positive_...` and `cancel_branch_...` are exactly the open inputs.

## 8. The tie sign in one convention (from J7, conditional)

On Sigma the two signed terms add. Two independent readings agree:

* **Single convention (J7).** Every signed term is `kappa_s D^k phi_s`, a real-time derivative
  with the division factor `(-1/(s i))^n = (s i)^n`. The ratio `kappa_-/kappa_+ = (-1)^n q`, with
  `q = 1` on Sigma. With the read count `n = k` (J3 of that leaf; the radial-row case is proved
  in the Frobenius leaf J8), every row doubles. **If the count were `n = k+1`, every row would
  cancel.**
* **Reality-parity (J7).** The clock `J` is `T`-even and `O(3)`-invariant (Lemma R, hand). Time
  reversal swaps the two Kepler frequencies, so `J_{N,-p}(x0) = J_{N,p}(x0)` at a symmetric
  launch, and reality makes the pair `2 J_{N,p}(x0)`. Verdict: rows one, two and radial all
  double, independent of the count.

So the "computed parity" of a Sigma branch is **even** (doubling) under the read count `n = k`,
and **odd** (cancelling) if that count is off by one. The tree starts from `R7c, O7` on either
parity: the cancelling branch (J5) has no listed survivor below difference 7, so its first
nontrivial level is the same Delta-7 level.

**N1 = 0 and Wieferich (J7, J8).** For `N1 = 0` the order-six term is `8 n l A u(1-u^2)/R^5`,
an odd function with a nonzero fifth-order pole `n l N2/(4i)` at both `u = +-i`, for **any**
radial multiple (zero or not) and under both relative-sign readings. The Wieferich case: the
radial scalar is `kappa_p e_1(t^p)`, present at difference exactly 5 or absent below `5 + p/l`;
no statement "nonzero at all large `p`" is used. Degenerate launches (`U_a`, `U_c`, exact spin
tracking, the distance floor on the surviving bounded set) stay open and are **not** discarded.

## 9. The a > 0 and arc-variation rows (sorry)

For `a > 0` note 129 sec 7 introduces factors `1/G_sigma` whose time integrals could branch at a
zero of `G` — a case not covered by the `a = 0` analysis of J4. Whether these rows add a level
below the named ones, or carry a competing logarithm, is not shown. This is the sorry
`a_positive_and_arc_variation_rows_add_no_new_level` (= the sorries
`rows_with_a_positive_are_not_treated` and `arc_variations_of_lower_rows_add_no_pole_nine` of J3,
and gap G2 of the order-seven leaf). The lexicographic order places them above the `a = 0` rows,
but their existence is not excluded.

## 10. Consequences of both refutations (carried to the parent)

1. **Order nine, not order ten, is the first obstruction on U_b** (J4, conditional on K4/K5).
   Consequence for the parent: the Q10 route of `r3-k9-uc-ub-order-ten-row-J5` computed the
   wrong *level*. Q10 is not the leading obstruction; the order-ten equation exists only after the
   Delta-7 scalars vanish individually at digit `j+1`. The strategy's tree repairs this by
   ordering levels lexicographically instead of treating every Delta-10 row as one level. Until
   K4/K5 are written, the order-nine refutation is a warning, not a result.
2. **The quantitative U_b bound is false** (round 2, reaffirmed by
   `r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten` and J8). The claim
   `max(|P+|, |P-|, |Q7|) >= c(mu)` on a region reaching `U_b` fails at `U_b` (where `Q7 = 0`).
   The replacement, honestly stated: `U_b = {n^2 = l^2, N2 = 0}` has `x = n^2-l^2 = 0` and is
   **outside** note 187's hypotheses; on 187's family `max(|P+|, |P-|) >= min(m_x, 2 m_y)^2/2`;
   on `{|nl| >= t}` the algebra gives `max(|P+-|, |Q10+-|) >= min(t^2/2, 3 t^3/2)`.

Both must be carried: note 187's U_b case is a **separate case** that waits on sections 4 to 9,
and the general theorem must not cite Q10 as a uniform obstruction.

## 11. What is proved and what is not

**Proved (program):** the lexicographic jet order on the named levels; the level identity
`N(j)+4 = N(j+1)+1`; the Delta-7 pole comparison O7 (5) over R7c (4); the Q10 scalar
`-4 n^4 N1` and its nonvanishing on `U_b`; the monodromy-coefficient identity `4 n l != 0`; the
peeling and full-rank obstruction criteria (F, T); the termination dichotomy.

**Proved by the source leaves (read, not re-derived here):** the tie sign on Sigma (J7, J8); the
order-six pole for `N1 = 0`; the radial Wieferich dichotomy; the order-nine log refutation (J4);
the cancel branch's emptiness below difference 7 (J5); the characteristic-0 pole comparison (J6).

**Named sorries** (`uv run chemlean --sorries` lists exactly these five):

1. `individual_vanishing_at_every_level` — the residue ideal is full rank at every level, so the
   Delta-7 scalars vanish one by one before the next digit.
2. `difference_nine_log_is_the_first_monodromy_obstruction` — K4 and K5 of J4.
3. `difference_ten_single_tide_after_predecessors` — V4 and the `b = 1, d = 1` rows' `R^-9`
   coefficients.
4. `a_positive_and_arc_variation_rows_add_no_new_level` — the `a > 0` rows and gap G2.
5. `cancel_branch_has_no_survivor_below_difference_seven` — S_count and S_next of J5.

**Strict closure: no.** Strict closure needs every step shown, with no `sorry`, no join made only
by reading, no open reduction and no missing case. This leaf has five `sorry`, the read joins
J1 to J8, and an open reduction (the `a > 0` rows). Conditional progress is not closure.

## 12. Sources, with read/quoted status

**Read in full:** notes 129, 187; leaves `r3-k9-uc-ub-order-ten-row-J5`,
`r3-k9-uc-ub-order-eight-nine-rows`, `r3-k9-uc-ub-order-ten-pole-not-in-span`,
`r3-k5-tie-cancel-branch-next-order`, `r3-k5-tie-single-convention-derivation`,
`r3-k5-tie-reality-parity-principle`, `r3-k5-tie-pole-comparison-on-G-eq-F`,
`r3-k5-tie-radial-scalar-frobenius-join`, `r3-k5-tie-n1-zero-order-six-audit`,
`r3-k5-tie-wieferich-per-prime-audit`, `r3-k5-tie-a-a-b1-leading-scalars`,
`r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten`, `r3-k5-tie-exact-finite-model-check`;
`H-README.md`, `H-ROUND2.md`, `H-ROUND3.md`, `LEAF_B.md` sec H/H6/H7.

**Quoted only, nothing rests on them beyond the named join:** notes 74, 124, 126, 127, 128, 130,
177, 181, 185, 186.

**Textbook, proved or used in place:** Lucas and Fermat, the Legendre generating function,
Frobenius and `(x+y)^p = x^p + y^p mod p`, the Neumann series and Duhamel's formula, König's
lemma, Witt's theorem, antisymplectic time reversal.

No float run is used anywhere. The program is exact.

## 13. Checks run

`uv run chemlean three_bodies/leaves/h4-k5-tie-p-adic-jet-tree.chem.py` prints the lines above
its `@main` and reports `not finished (11 assertions, 15 theorems; resting 5 on sorry, 6 on
assumptions)`.
`uv run chemlean --sorries ...` lists the five sorries of section 11. I did not run the test
suite, ruff, or `--sorries` on `general_theorem.chem.py`. I wrote only the two files named in the
task and edited no other file.
