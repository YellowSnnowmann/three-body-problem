# b6-focus-r-claim-w-a3: Claim W is the route target, not a lemma

Serves node **R** of [`LEAF_B.md`](../../LEAF_B.md) (group x-integration, residual **r46**).
This is attempt 3 of 3 at the child **Claim W**: "the non-circular departure arithmetic
approximant at the exclusion exponent". The parent is [b4-x-integration-r-node](b4-x-integration-r-node.md);
the record arithmetic is [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md);
the closest sibling is [b4-r-return-ap-height-at-records](b4-r-return-ap-height-at-records.md).

Files: this note and [b6-focus-r-claim-w-a3.chem.py](b6-focus-r-claim-w-a3.chem.py)
(`uv run chemlean` prints `ok (18 theorems; resting 18 on assumptions)`, no `sorry`).

**Status: refuted as a lemma.** The residual's warning is correct, and sharper than stated.
Claim W is not an open arithmetic fact that a proof could supply. Take the exponent `A` at
which W is claimed and the exponent `C_ex` of any exclusion the route can certify for the
record. There are two horns, and they exhaust the exponents:

* **A >= C_ex:** W and the exclusion are contradictory at every common radius. Since the
  exclusion holds on a tail and W asks for infinitely many radii, W is **false** for any
  realising non-circular departure. Proving W would prove that no departure exists.
* **A < C_ex:** W may be true, but it does **not** contradict the exclusion, so proving it
  excludes nothing. The route needs `A >= C_ex` (the corrected dichotomy).

The nominal W is stated at the exclusion exponent itself, `A = C(H,D) = C_ex`: it is horn 1,
so **W is false for the departure's record**. Thus the child is the parent: a proof of W is a
proof of node R, and no independent proof of W exists. This is a refutation of the child as a
lemma, not a proof of the parent.

`strict_closed = false`: the program checks all the exponent arithmetic with no `sorry`, but
the quantifier step (a tail exclusion kills an infinitely recurrent approximant) and the
standing exclusion of note 132 are hand joins, named J1 and J7 below.

## Joins that no program checks

* **J1 (the exclusion).** Note 132, as a standing hand theorem: for each `H, D` there are
  `C = C(H,D) > 1` and `R0` such that the record `X(R)` of a crossing meeting the first-leg
  hypotheses satisfies `dist(X(R), A_{R^H}) > R^-C` for every integer `R >= R0`. Read through
  [r3-grid-approximation](r3-grid-approximation.md) sections 2-3,
  [r4-exponent-comparison](r4-exponent-comparison.md) section 1 and
  [b4-r-return-ap-height-at-records](b4-r-return-ap-height-at-records.md) section 1. Note 132
  itself was **not read here as a file**; it is a proposed hand proof, and this note treats it
  as the route's standing input.
* **J2 (the chain bounds).** `C(H,D) > 2H+5` (planar), `> 2H+6` (space), and `> 2H+7+2 delta`
  with the note-182 eccentricity `R^(-1/2-delta)`:
  [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) sections 2 and 6, read; the
  small-eccentricity shift from the ap-height leaf section 2, read.
* **J3 (the count).** The degree-`D` Borel-Cantelli threshold `(D+1)H+1`, and its `D = 1`
  value `2H+1`: [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md)
  section 5, read.
* **J4 (the structural form and the two models).** `X(R) = Gamma(M(R)) + rho(R)`,
  `|rho| <= R^-1/2`, with a free phase; models (P) and (N) share it and disagree on W:
  note 41 as quoted, and the ap-height leaf section 4, read.
* **J5 (monotonicity).** `t -> R^-t` is decreasing for `R > 1`. Textbook. It turns the
  exponent comparisons checked here into distance comparisons.
* **J6 (Borel-Cantelli and null unions).** Quoted, standard. They make the model statements of
  section 4; nothing about the one true record rests on them.
* **J7 (the tail quantifier).** "Ex(C) holds for every integer `R >= R0`" and "W asks for
  infinitely many integers `R`" together imply that at least one of W's radii is `>= R0`.
  This is elementary quantifier logic over the integers, not checked by a program.

## 1. Claim W, exact, with all cases

Setting: positive rational masses, `G = 1`, `E < 0`, `L`, a positive floor `d` (NOHIT), and a
putative zero-speed final departure with non-circular limiting inner binary, `e_inf > 0`. Let
`R(t)` be its radius, strictly increasing with `R -> infinity` and `R' -> 0`, crossing every
integer `R >= R0` once. Let `X(R)` in `[-B,B]^4` be the note-132 four-tuple at the integer
radius `R`. For `D, H >= 1` let `A_{R^H}` be the set of real algebraic four-tuples whose
entries have degree at most `D` and height at most `R^H` (note 123/132 height: the largest
absolute coefficient of the primitive minimal polynomial), with the max norm.

Write

* **Ex(C):** `dist(X(R), A_{R^H}) > R^-C` for every integer `R >= R0`;
* **W(A):** for infinitely many integers `R`, `dist(X(R), A_{R^H}) < R^-A`.

**Claim W (r46; tradeoff leaf section 6, record coordinates ap-height section 5).** There are
`H, D` such that `W(C(H,D))` holds:

> for infinitely many integers `R >= R0`, there is a real algebraic four-tuple of entry degree
> at most `D` and entry height at most `R^H` within `R^(-C(H,D))` of `X(R)`.

The quantifiers matter. `H, D` are chosen existentially; `C(H,D)` is the exclusion constant
of note 132 for that same `H, D`; the approximation must recur for infinitely many `R`, not
just one. The statement is about the record of the *putative* departure, so it is meaningful
only in a world where that departure exists.

The tradeoff leaf section 6 writes the weaker **single-`R` form** ("there is an integer
`R >= R0`"), while the parent and the record-arithmetic leaf write the infinite form used
here. The infinite form implies the single-`R` form, so everything below refutes both: if Ex
holds on the tail, one good radius is already impossible, and infinitely many is a fortiori
impossible.

**The three non-circular cases.** The exclusion exponent depends on the case (J2):

| Case | Certified by | Lower bound on `C(H,D)` |
| --- | --- | --- |
| planar, `e_inf > 0` | the chain | `> 2H+5` |
| spatial, `e_inf > 0` | the chain | `> 2H+6` |
| spatial, eccentricity `R^(-1/2-delta)` | note 182, delta > 0 | `> 2H+7+2 delta` |

All three are the same statement of W at that case's exponent. Section 5 checks the exponents
in every case.

## 2. The dichotomy: W cannot be both true and sufficient

Fix `H, D`. Let `C_ex` be any exponent for which the route can certify `Ex(C_ex)` for the
record. Note 132 supplies one (J1), and the chain gives `C_ex > 2H+5` or the case's larger
bound (J2). Let `A` be the exponent at which W is claimed. The corrected dichotomy of the
parent note (checked in `b4-x-integration-r-node.chem.py`, Theorems 3.1-3.4, and again in
Part 2 of the program here) says: `W(A)` and `Ex(C_ex)` are contradictory at a common radius
**iff `A >= C_ex`**; at `A = C_ex` the strict inequalities `dist < R^-C_ex` and
`dist > R^-C_ex` already conflict.

**Proposition 2.1 (horn 1, refutation).** If `A >= C_ex`, then `W(A)` is false for the
record.

*Proof.* Suppose `W(A)`. It gives an integer `R >= R0` with `dist(X(R), A_{R^H}) < R^-A`
(J7: infinitely many radii, only finitely many below `R0`). Since `R > 1` and `A >= C_ex`,
`R^-A <= R^-C_ex`. Hence `dist < R^-A <= R^-C_ex < dist`, a contradiction; the last inequality
is `Ex(C_ex)`. So no such `R` exists. The program checks the exponent step
(`a_claim_w_at_or_above_the_certified_exclusion_reaches_it`) and the boundary
(`the_boundary_exponent_a_equal_to_c_is_refuted`). QED.

**Proposition 2.2 (horn 2, insufficiency).** If `A < C_ex`, then `W(A)` is consistent with
`Ex(C_ex)` and excludes nothing. The route needs `A >= C_ex` to close node R.

*Proof.* At `A < C_ex`, `R^-C_ex < R^-A`, so the open interval `(R^-C_ex, R^-A)` is nonempty
and both inequalities can hold; no contradiction. The corrected dichotomy makes conflict
equivalent to `A >= C_ex`, so `W(A)` supplies no exclusion of the departure. The program
checks `not (A >= C_ex)`
(`a_claim_w_below_the_certified_exclusion_does_not_reach_it`). QED.

**Theorem 2.3 (the child fails on both horns).** No exponent `A` makes `W(A)` both true for the
record and sufficient for node R.

*Proof.* The exponents split into `A >= C_ex` and `A < C_ex`. On the first, 2.1 makes W false;
on the second, 2.2 makes W insufficient. The route's nominal claim is `A = C(H,D) = C_ex`, the
boundary of horn 1: W is false there. Therefore the child cannot be supplied as a lemma about
an existing departure. A proof of W would be a proof that the departure does not exist, which
is node R. QED.

**What this corrects in the parent.** The parent leaf treats W as an open arithmetic fact and
says "proving (W) proves node R". The parent's own Theorem 3.4 already contains the
contradiction; the missing observation is that it is a *contradiction with a standing
theorem*, not an open question. Given `Ex(C_ex)` for the record, W at `A >= C_ex` is not
undecided: it is false. W at `A < C_ex` is a different, weaker statement that the route cannot
use. So there is no gap to fill between "W is open" and node R; W *is* node R's arithmetic
form. This is exactly what residual r46 records and what the task's residual line warns about.

**Relation to attempts 1 and 2.** The sibling attempts in this folder
([a1](b6-focus-r-claim-w-a1.md), [a2](b6-focus-r-claim-w-a2.md)) conclude *stuck, precise
blocker*: the child is not proved, and the count makes it generically false at degree one but
does not settle it for large degree. This attempt agrees with that bookkeeping and draws one
further consequence from it. The sibling analyses stop at "W contradicts Ex, so W implies the
departure is absent", and leave W open. But the implication is two-sided in the only world
where W is meaningful: a non-circular departure *gives* Ex(C) (J1), and Ex(C) with W at the
same exponent is a contradiction. So for a realising departure W is not open; it is **false**.
The conservative reading of the siblings ("not refuted for the true orbit, because the orbit is
unknown") is correct only in the sense that no start is known to realise a departure at all.
Conditional on realisation, W is refuted. The honest verdict is therefore refutation of the
child as a lemma, not an open gap awaiting a Diophantine theorem.

**If note 132 were wrong.** The dichotomy does not need note 132 to be true. If no exclusion
is available at any exponent, the route has nothing for W to contradict, and W closes nothing
(horn 2 with `C_ex` absent). If an exclusion is available at some exponent, horn 1 or horn 2
applies with that exponent. The route always needs an exclusion at or below W's exponent, and
at that point W is false.

## 3. Why counting cannot supply W

The only known source of low-height approximants is the degree-`D` count (J3). It is a
measure statement about a family of phases, not an existence statement about one record.

* **Threshold.** For degree `D` and height `R^H`, the bad phase set at radius `R` has measure
  at most `c R^((D+1)H - C)` (one coordinate suffices, so this is an upper bound for the
  four-tuple). Borel-Cantelli gives that for almost every phase only finitely many `R` carry
  an approximant whenever `C > (D+1)H + 1`.
* **Degree one.** At `D = 1` the threshold is `2H+1`. Every non-circular case has
  `C > 2H+5` or more, so the count margin is 4 (planar), 5 (space) or `6+2 delta` (small
  eccentricity). The program checks all three
  (`all_three_non_circular_bounds_exceed_the_degree_one_count`,
  `the_degree_one_count_margins_are_four_five_and_six_plus_two_delta`). So at degree one the
  count makes W **generically false**, never true.
* **Higher degree.** For `D >= 2` and `H >= 4`, `(D+1)H+1 >= 3H+1 >= 2H+5`, so the threshold
  can meet or exceed the planar bound; the count is then inconclusive, not favourable
  (`for_degree_two_and_height_four_the_count_threshold_reaches_the_planar_bound`). No degree
  gives existence.
* **The worst-case box is weaker still.** The deterministic common-denominator grid gives only
  exponent `H` (`the_grid_reaches_only_exponent_h_below_even_the_degree_one_count`), which is
  below even the degree-one count threshold `2H+1`, itself below the exclusion. So neither the
  box nor the count reaches the exclusion exponent.

In one line: counting says "almost no phase has W", and W asks for the one true phase to be
exceptional. It cannot supply that. Even if it did, section 2 says the supplied W at the
exclusion exponent contradicts the exclusion.

## 4. The available structure cannot imply W either

The structural facts every read leaf supplies are only `X(R) = Gamma(M(R)) + rho(R)` with
`|rho(R)| <= R^-1/2`, `Gamma` the algebraic limit Kepler curve and `M(R)` a fast phase (J4).
Two models satisfy this and disagree on W:

* **Model (P):** `X(R)` is the common-denominator grid point of `Gamma(M(R))`. It is rational
  of degree 1 and height `<= R^H` for large `R`, inside the slack: outcome (a) holds and so W
  at every exponent holds.
* **Model (N):** `X(R) = Gamma(M(R))` exactly. For almost every free phase, only finitely many
  `R` carry a low-height approximant of the curve, so W fails at degree one. The bad phase
  measure at radius `R` is `O(R^-(H+6))`, summable because `H+6 > 1` (program
  `model_n_bad_phase_measure_is_summable`).

Both models lie inside the same slack `R^-1/2` (program
`the_two_models_share_the_transverse_slack`), so the structure does not decide W. This is
Theorem M of the ap-height leaf, read; it is restated here because it rules out any proof of W
from r1, the tradeoff leaf and r2 alone. A proof of W would have to use the true transverse
term `rho(R)`, which no note constrains.

## 5. The case table, with the exact exponents

| Case | `C_ex` lower bound | Count threshold `2H+1` (D=1) | Verdict |
| --- | --- | --- | --- |
| planar `e_inf > 0` | `2H+5` | `2H+1` | W false at `C_ex`; count margin 4 |
| spatial `e_inf > 0` | `2H+6` | `2H+1` | W false at `C_ex`; count margin 5 |
| spatial, `R^(-1/2-delta)` | `2H+7+2 delta` | `2H+1` | W false at `C_ex`; margin `6+2 delta` |

For `D >= 2` the count threshold is `(D+1)H+1`; at `H >= 4` it reaches the planar bound, so
counting is inconclusive there. The dichotomy of section 2 does not depend on `D`: for every
`H, D` the nominal W uses `A = C(H,D)`, which is horn 1. All cases have the same verdict.

## 6. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [b4-x-integration-r-node.md](b4-x-integration-r-node.md), [b4-r-return-record-arithmetic.md](b4-r-return-record-arithmetic.md) | **read in full** this session |
| [b4-r-return-ap-height-at-records.md](b4-r-return-ap-height-at-records.md) | **read in full** this session; Theorem M and the D=1 correction are its content |
| [r2-g6-r-ch-use-of-degree-and-height-tradeoff.md](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) | **read in full** this session |
| [r3-grid-approximation.md](r3-grid-approximation.md) | **read**, sections 1-4 and the statement |
| [r2-g6-r-ch-exponent-chain.md](r2-g6-r-ch-exponent-chain.md) | **read**, sections 1-4 |
| [r4-exponent-comparison.md](r4-exponent-comparison.md) | **read**, sections 0-3 |
| [CORE-c3-p2.md](CORE-c3-p2.md), `LEAF_B.md` (node R row, line 109) | **read**, the parts cited |
| note 132 | **not read as a file.** It is the route's exclusion, via J1; used as a standing input |
| note 41 | **not read as a file.** Used only as quoted in the tradeoff and ap-height leaves |
| Khinchin, Borel-Cantelli, Hermite-Lindemann | **quoted from memory, not read.** Only in the model remarks of section 4 |

No external paper is used as a premise. No float run is used anywhere; every number in the
program is exact.

## 7. What is shown, and what is not

**Shown (program, exact arithmetic, no `sorry`).**

* The three non-circular bounds and their margins to the degree-one count threshold 4, 5 and
  `6+2 delta` (Part 1, 5 theorems).
* Horn 1: W at `A >= C_ex` is refuted by the exclusion; the boundary `A = C_ex` is refuted
  (Part 2). Horn 2: W at `A < C_ex` does not reach the exclusion (Part 2).
* The degree-`D` count threshold `(D+1)H+1`, its `D = 1` value `2H+1`, the large-degree
  inconclusiveness, and the grid exponent `H` below both (Part 3).
* The model-(N) bad-measure summability `H+6 > 1` and the shared slack `R^-1/2` (Part 4).
* The chain bounds above the grid (Part 5).

**The refutation, in one paragraph (hand, J1 + J7).** Given a non-circular departure meeting
the note-132 hypotheses, `Ex(C_ex)` holds on a tail. W at the same exponent asks for
`dist < R^-C_ex` at infinitely many radii, at least one of them on the tail, contradicting
`dist > R^-C_ex`. Hence W is false. A proof of W at a lower exponent is possible but, by the
corrected dichotomy, excludes nothing, so it cannot close node R. The two horns exhaust the
exponents. This is why the child is the route target, not a minor arithmetic lemma.

**Not shown, and not claimed.** That node R holds; that the departure does not exist; that the
record is exceptional or generic; any upper bound on `C(H,D)`; any exact rational witness; any
statement about the true transverse term `rho(R)`; that note 132 is correct. No `sorry` is
used, so `--sorries` lists none. `strict_closed` is **false** because J1 and J7 are hand joins
and the conclusion is a refutation, not a proof of the child.

## 8. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-claim-w-a3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-claim-w-a3.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-claim-w-a3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-claim-w-a3.chem.py
```

Recorded: `uv run chemlean` prints `ok (18 theorems; resting 18 on assumptions)`;
`--sorries` prints the same line and lists no `sorry`; ruff reports `All checks passed!` and
`1 file already formatted`. No other file in the repository was changed. No node closes.
