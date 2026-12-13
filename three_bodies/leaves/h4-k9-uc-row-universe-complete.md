# h4-k9-uc-row-universe-complete: the row census, its proved caps, and the filtration (k9-uc, U_b)

Program: [h4-k9-uc-row-universe-complete.chem.py](h4-k9-uc-row-universe-complete.chem.py)
(14 theorems, 26 assertions, **no `sorry`**; `uv run chemlean` says
`ok (26 assertions, 14 theorems; resting 4 on assumptions)`). Serves k9-uc, the `U_b` side of the
arithmetic route.

**Status: reduced. Strict closure false.** This is the **second repair pass** on the same claim.
The leaf proves the *finite* content and proves it tightly: the budget identity, the **proved**
coordinate caps plus an independent wider-box check that the box cuts no solution of the declared
system, the corrected census, the two named families as candidate rows, the corrected V1, the
settled V2/`R7c` reading, and the level *arithmetic*. It does **not** prove the *interpretation*
that makes the census the census of note 129's recursion: that every contribution has a data tuple
in it and satisfies the counting constraints is a reading (join R1, section 1). It does not prove
the named families are genuine terms (open round-3 leaves, section 7). It does not decide which
higher-digit rows are nonzero (section 7). It does not prove the p-adic **digit** label, which
needs an integrality statement note 129 does not give (section 5). So the lemma's clauses
"exhaustive census of every contribution" and "no surviving class is missing" are **read / open**,
not shown. A second agent has not checked the whole argument, so `strict_closed = false`.

This pass **corrects and sharpens** the earlier leaf on this node, which had reported 665 rows:

1. **The caps are proved, not observed** (section 3). Note 129 section 2 gives `Lp >= -(b+a)`; with
   every other term of `Delta` nonnegative this forces `b + 3a + 2r <= Delta`. Hence
   `r <= Delta/2`, `a <= Delta/3`, `b <= Delta`, `e <= Delta`, `3x <= Delta`. The loop bounds of
   `universe` are exactly these bounds at `Delta <= 10`. The earlier leaf only *observed* that its
   caps were not reached; this leaf derives them, and a second pass adds an independent enumeration
   of the same constraints over a deliberately wider box (`declared_system_rows`) that returns
   exactly the census, so the box cuts no solution of the declared system.
2. **`loss` is 0 or 1**, not `<= 3` (note 129 section 2: "If an extra factor p divides the initial
   component, write `loss = 1`, otherwise use zero"). The earlier window `loss <= 3` added six
   spurious rows at `Delta` 8, 9, 10 and gave 665. The census is **659**, by `Delta`
   `[0,0,1,1,4,12,23,47,97,170,304]`. The 665 verdict is withdrawn.
3. **The census is the exact solution set of the declared system** (soundness and exhaustiveness
   for the system), not merely a subset.
4. **The two inclusions are sharpened.** The odd mean-octupole family `Z3` is the rows with `e = 2`
   **and `k_e >= 1`** (the mean octupole is odd in `e` and acts through `d/de`): 87 rows, jet
   degrees 1..6. The tilt rows at `L = p+2` are exactly `TILT9`, `TILT10`.
5. **The obstruction is made precise** (section 7): coverage is the read S1-S3 of the notes;
   survivor identification is a `p`-dependent scalar question, open in three round-3 leaves.
   Neither is finite arithmetic, so the lemma is not closeable here.
6. **The named families are candidate rows, not proved terms** (section 6). That `Z3`, the tilt
   rows, `R7c` and `Q10` are genuine terms of the Neumann series rests on other leaves whose
   results are open (their sorries). This leaf shows only that their data tuples are in the census.
7. **The parity join is quantified** (section 2). Note 74 states the parity only for `k = 0`; the
   extension to `k_e > 0` is a hand sign calculation. Without it the census is 1203 rows at
   `Delta <= 10` (69 at `Delta <= 6`); the 544 excluded rows are listed by `Delta`, so what the
   join costs is explicit.
8. **The digit label is conditional** (section 5). The t-degree/truncation arithmetic is proved;
   calling a row the `m`-th p-adic digit also needs `p^j J` to be p-integral through `N(j)+s`,
   which note 129 gives only through `N(j)`. The label is a reading under that unproved hypothesis.

## 1. The recursion, the row data, and the budget (join R1)

Fix the `s^5` band of note 129 section 2 (initial inner perturbation of order `s^5`; the `s^3`
band of section 7 and the fractional band of note 130 section 1 change only the coefficient of
`a`). A **row** is a term of the Neumann recursion of note 129 section 2:

    chi = delta^-1 [ (1 - M) H1 + {Z0, chi} ],       f J = Z0 + M H1 - {Z0, chi}.

A row's **data** are `(r, b, a, Lp, k_e, k_n, loss, x, d, e)`:

| symbol | meaning (note 129 sec 2, read) |
|---|---|
| `r` | number of initial tide factors; their multipole degrees sum to `L = p + Lp` |
| `b` | number of remaining (mean) tides outside the initial term |
| `a` | Taylor degree in the launch perturbations `Q,U` (cost `5a`) |
| `k_e, k_n` | eccentricity and inclination ("tilt") jet degrees; `k = k_e + k_n` |
| `loss` | extra factor of `p` in the initial component, **0 or 1** |
| `x` | excess of `f B` brackets over `j + loss`: `x = J0 + b - j - loss >= 0` |
| `d` | outer brackets between two tide-bearing terms |
| `e` | surcharge of the remaining tides above quadrupoles, `e = 2 sum(l_i - 2) >= 0` |

Note 129 says a contribution **surviving multiplication by `p^j` and reduction** (nonzero mod `p`
in `p^j J`) requires `J0 + b >= j + loss` and, with `J0 = j + loss + x - b`,

    2L + 2r + 6b + 3 J0 + d + 5a + e <= 2p + 6 + 3j =: N(j).                        (B)

(A remaining tide of multipole `l` costs `2l + 2 = 6 + 2(l-2)`, so the true left side carries
`6b + e`.) **Join (R10):** note 129 writes `6b`, i.e. it counts each remaining tide as a
quadrupole (its section 3 later argues this is forced in the cases it treats). Replacing `6b` by
`6b + e` uses the general cost `2l+2` of a multipole of degree `l` (note 74 section 4) and is a
hand derivation from the note's counting, not a formula written in it: note 74 section 4's exact
order `d = 2L1 + 2n1 + 3j + delta` makes a tide of degree `l` cost `2l+2`. It is what admits the
octupole rows; the four inside the first-digit window die by the Legendre drop (section 6).

Write `ord := 2L + 2r + 6b + 3 J0 + d + 5a + e`. Substituting `L = p + Lp` and
`J0 = j + loss + x - b` and cancelling `3p + 3j` (program,
`delta_is_the_offset_of_the_t_degree_from_N`):

    ord = 2p + 3j + Delta,     Delta = 2Lp + 2r + 3b + 5a + 3 loss + d + e + 3x,
    ord - N(j) = Delta - 6.                                                        (D)

**The budget (B) is the first-digit window, not a bound on which rows exist.** Its own words
constrain "a contribution surviving multiplication by `p^j` **and reduction**", i.e. a term whose
coefficient in `p^j J` is nonzero mod `p`. With (D) the budget is exactly `Delta <= 6` (program,
`a_first_digit_term_has_delta_at_most_six`). A term with `Delta >= 7` is not a first-digit term;
it is a higher t-degree row of the same recursion, a higher p-adic digit if the integrality
hypothesis of section 5 holds. The window `Delta <= 10` is the lemma's, matching the order-ten
leaf's t-degree `N(j) + 4`.

## 2. The parity condition (hand, from the reversal symmetry)

Note 74 section 3 gives the counting rule (its (2)): a term at small-variable degree `k` and
multipole sum `L` has inner frequency `h` with `|h| <= L + k`, and **if `k = 0` then
`h ≡ L (mod 2)`.** The frequency of interest is `h = ±p`, so for `k = 0` this reads
`L ≡ p (mod 2)`. Note 74 states this only for `k = 0`; the generalisation to `k > 0` comes from
the inner reversal `σ : (q,u) → (-q,-u)`, a symmetry of the inner Kepler problem that sends
`θ → θ + π`:

* the eccentricity vector `e` is **odd** under `σ` (the periapsis direction reverses), so an
  eccentricity jet of degree `k_e` carries the sign `(-1)^{k_e}`;
* the plane normal `n = q × u` is **even** (`(-q) × (-u) = q × u`), so a tilt jet of degree `k_n`
  carries the sign `+1`;
* the `r` initial tides of degrees `l_i` carry the sign `(-1)^L`.

A term written `f(e,n) e^{i h θ}` reproduces under `σ` as `(-1)^{h + L + k_e} f(e,n) e^{i h θ}`.
The perturbative structure is `σ`-invariant, so the two signs agree:

    h ≡ L + k_e  (mod 2),     i.e.   L - p ≡ k_e  (mod 2)  since h = p.            (P)

The tilt degree `k_n` does **not** enter. Independent check: a tide of degree `L` on the circle has
frequencies `≡ L` (mod 2), and each power of eccentricity shifts the inner frequency by `±1`, so
`k_e` powers shift it by `k_e` (mod 2); the inclination is an orientation and shifts nothing. This
is why the `L = p+2` tilt rows exist: their `k = 1` is a pure tilt, `k_e = 0`, so `Lp = 2 ≡ 0`.
**Join:** the term-by-term `σ`-invariance of the recursion is a hand step of note 74 section 3
extended to jets; stated here, not machine-checked.

**What the parity join costs.** Note 74 section 3 states `h ≡ L (mod 2)` only for `k = 0`; the
`k_e` sign above is a hand argument, not read from the note. The census excludes every row with
`Lp ≢ k_e (mod 2)`, so if the extension were wrong those rows would be genuine candidates. The
program reports the exposure (`the_parity_join_removes_rows`): the same enumeration without the
parity filter has **1203** rows at `Delta <= 10` (69 at `Delta <= 6`), 544 more, by `Delta`
`[0,0,0,1,3,7,17,39,76,141,260]`. The census is the parity-restricted set; the wider set is the
fallback if the extension fails, and this leaf does not decide between them.

## 3. The proved caps (domain proved) — new

A **row** is enumerated by its data under the necessary conditions of note 129 section 2 read with
(P):

    r >= 1;  b, a, x, d >= 0;  0 <= loss <= 1;  e even, e > 0 only for b >= 1;
    k_e + k_n <= b + a;   Lp >= -(k_e + k_n);   Lp ≡ k_e (mod 2);
    0 <= d <= r + b - 1;   Delta = 2Lp + 2r + 3b + 5a + 3 loss + d + e + 3x <= 10.

**The caps are derived, not observed.** From `k_e + k_n <= b + a` and `Lp >= -(k_e + k_n)` we get
`Lp >= -(b+a)`. Every other term of `Delta` is nonnegative, so

    Delta >= 2Lp + 2r + 3b + 5a >= -2(b+a) + 2r + 3b + 5a = b + 3a + 2r,

and hence `b + 3a + 2r <= Delta <= 10`. Therefore

    r <= 5,   a <= 3,   b <= 10,   e <= Delta <= 10,   3x <= Delta,   0 <= loss <= 1.

These are exactly the loop bounds of `universe` (program, `delta_bounds_every_coordinate`,
`every_row_satisfies_the_counting_constraints_and_each_bound_holds`). `Lp` is determined by the
other coordinates (`Lp = (Delta - rest)/2`), so no cap on `Lp` is needed; `k_e, k_n <= b + a`
closes the loop. **Exhaustiveness for the declared system is checked, not just argued.** A second
enumeration `declared_system_rows` applies the same constraints over the deliberately wider box
`r <= 7, b <= 12, a <= 5, x <= 4, e <= 12`, using no derived cap as a loop bound, and returns
exactly the census: 659 rows (41 at `Delta <= 6`), program
`the_box_contains_every_solution_of_the_declared_system`. So the box cuts no solution of the
system. The largest coordinates actually attained are `r = 5, b = 8, a = 2, x = 2, d = 4, e = 6,
k_e + k_n = 8`; `r = 5` attains its bound `r <= 5`, `d = 4` attains `d = r+b-1` (at `r = 1, b = 4`)
and `k_e + k_n = 8` attains `b+a = 8`, while `b, a, x, e` are strictly inside theirs.

**Completeness over contributions is a read (R1).** Every enumerated row satisfies the counting
constraints, and the wider-box check shows every tuple satisfying them with `Delta <= 10` is
enumerated, so `U10` **contains** every row with `Delta <= 10` — *provided* the constraints are the
true necessary conditions for a term of the series. The constraints (B), (P), the jet bound, the
multipole bound and `0 <= d <= r+b-1` are read from note 129 section 2 and note 74 section 3
(joins R1, R2), and the parity extension to `k_e > 0` is a hand join (section 2). That reading is
the whole content of "exhaustive over contributions", and this leaf does not re-derive the series
by machine; the wider-box check above covers the declared system only. The census is therefore
**conditionally** complete over contributions, and **exactly** the solution set of the declared
system.

## 4. The exact census at Delta <= 10

The program (`universe`) enumerates the box by exhaustive nested loops with the proved caps. The
counts (independently reproduced, section 9):

    Delta :   0  1  2  3   4   5   6    7    8    9    10    TOTAL
    rows  :   0  0  1  1   4  12  23   47   97  170   304     659

First-digit window `Delta <= 6`: 41 rows, by `Delta` `[0, 0, 1, 1, 4, 12, 23]`.

**The earlier 665 is withdrawn.** The earlier leaf looped `loss` to 3. Note 129 section 2 defines
`loss` as a two-valued flag, so the six rows with `loss = 2` (at `Delta` 8, 9, 10, 10, 10, 10) are
not admissible. The corrected total is 659; the by-`Delta` list differs from the earlier one only
at `Delta` 8 (98 -> 97), 9 (171 -> 170) and 10 (308 -> 304).

**One refinement, not applied.** The per-`j` counting (tests `test_b_circular_orders`) also imposes
`d = 0` when `J0 = 0`. In the `j`-free census this removes nothing: a data tuple with
`b - loss - x >= 1` and `d > 0` is an admissible row at every level `j > b - loss - x` (there
`J0 > 0`), so it belongs to the union over `j`, which is what the census is. Applying `d = 0` when
`J0 = 0` as an extra row constraint would wrongly delete those rows.

## 5. The level filtration: t-degree against p-adic digit (arithmetic proved; reading joined)

A row of offset `Delta` has t-degree `ord = 2p + 3j + Delta = N(j) + (Delta - 6)` by (D). The
truncation at the higher level `j + m` is `N(j + m) = N(j) + 3m`. So the row lies inside level
`j + m` exactly when `Delta - 6 <= 3m`, and the **least** such `m` is `ceil((Delta-6)/3)`
(program, `a_term_of_offset_delta_sits_s_digits_above_N`,
`the_least_level_is_ceiling_s_over_three`). Hence

    Delta = 6        : m = 0  (the row's own level; the first-digit window);
    Delta = 7, 8, 9  : m = 1  (one truncation level up);
    Delta = 10,11,12 : m = 2  (two truncation levels up).

Equivalent bookkeeping (the form the round-3 leaves use): the *same physical row* re-expressed at
level `j+1` has `x` reduced by one and `Delta` reduced by `3`, while `J0` and `ord` are fixed. So a
`Delta_j = 7, 8, 9` row at level `j` is a `Delta = 4, 5, 6` row of level `j+1` in the t-degree
arithmetic, and the order-ten leaf's `N(j)+4 = N(j+1)+1` is this identity at `Delta = 10`.

**What is proved, and what is read.** The program checks only the arithmetic
`ord = N(j) + Delta - 6`, `N(j+m) = N(j) + 3m`, and the split into `m = ceil(s/3)`. That is all
the t-degree separation establishes. The **interpretation** — that the row is the `m`-th p-adic
digit of the level-`(j+m)` equation, i.e. its coefficient in `p^(j+m) J` is divisible by `p^m` and
not by `p^(m+1)` — needs an integrality statement the note does not give. Note 129 section 4 says
only "`p^j J` is integral through order `N` and vanishes modulo `p` below `N-1`", which is the
`s = 0` case; for `s = Delta - 6 > 0` the coefficient of `p^j J` at order `N(j)+s` may carry a `p`
in the denominator, so the digit label is **not established** by the note or here. It is a
conditional reading on the extra hypothesis "`p^j J` is p-integral through `N(j)+s`" (join R9),
not a theorem. The bookkeeping sentence above is therefore arithmetic about t-degrees, not a
statement that the row *is* the named digit.

**Second repair note.** The earlier version of this leaf called a `Delta = 7, 8, 9` row "the
second p-adic digit" without this caveat. The proved content is unchanged — the t-degree sits `m`
levels above the truncation — but the digit label is now stated as conditional, because the
integrality through `N(j)+s` is neither in note 129 nor proved here.

## 6. The two named families, V1, and V2/R7c

**The odd mean-octupole family `Z3`.** The mean octupole is odd in the eccentricity and acts
through `∂/∂e` (order-ten leaf section 5.2). So the `Z3` rows are the rows with `e = 2` (one
octupole among the remaining tides) **and `k_e >= 1`** (the eccentricity jet it needs). There are
**87**, by `Delta` `[0,0,0,0,0,1,2,4,12,24,44]`, spanning every jet degree `k_e + k_n = 1..6`
(program, `the_lemma_s_inclusions_are_in_the_census`, `the_octupole_and_tilt_distributions_by_delta`).
The cheapest member is `Z3_MIN = (5, 1, 1, 0, -1, 1, 0, 0, 0, 0, 2)` at `Delta = 5` (`r 1, b 1,
Lp -1, k_e 1`), followed by two `Delta = 6` rows; `O7 = (7, 2, 1, 0, -1, 1, 0, 0, 0, 0, 2)`
(`r 2, b 1, Lp -1, k_e 1`) is the `Delta = 7` member named later by the order-ten leaf, not the
cheapest. The wider family `e = 2` (all jet degrees, including the dead `k_e = 0` rows) has 126.
**Candidate rows only:** that a `Z3` row is a nonzero term (the octupole enters live) is the
order-ten leaf's open result, not shown here.

**The tilt rows at `L = p+2`.** These are exactly **two**: `TILT9 = (9, 1, 1, 0, 2, 0, 1, 0, 0, 0, 0)`
and its `d = 1` companion `TILT10 = (10, 1, 1, 0, 2, 0, 1, 0, 0, 1, 0)` — both pure tilt,
`k_e = 0`, consistent with (P). The order-ten leaf section 5.1 identifies the `L = p+2`, `k = 1`
row at `Delta 9` as a fixed-scalar lower row; its contribution there rests on that leaf's sorry
`arc_variations_of_lower_rows_add_no_pole_nine` (read). So `TILT9` and `TILT10` are candidate rows
here, not proved live terms. The tilt rows overall (`k_n >= 1`) number **334**.

**V1 (the even-tide assumption).** The earlier leaf claimed that at `Delta <= 6` every remaining
tide is a quadrupole, so V1's octupole correction was extraneous. That is false: the census at
`Delta <= 6` contains **four** octupole rows (`e = 2`), all with `r = 1, Lp <= 0, loss = 0`. They
die by the **Legendre drop** `P_l = P_(p-1-l) mod p` (leaf `r3-k9-uc-ub-lucas-drop-J3-proof`), not
by an even-tide assumption (program, `v1_the_even_tide_rule_fails_outside_delta_six`). Outside
`Delta <= 6` the octupole family is present (122 candidate rows with `e = 2` at `Delta >= 7`), so
V1's correction **was** needed. The earlier leaf's conclusion (no octupole among the first-digit
survivors) is right; its reason was wrong.

**V2 / R7c (`r = 2, L = p, k = 0`).** Both `loss` values give admissible candidate rows, at
different levels (program, `v2_r7c_both_readings_are_consistent`). With `loss = 0` the row is at
`Delta = 4`, inside the first-digit window, and dies by the Legendre drop. With `loss = 1` it is
`R7c`, at `Delta = 7`, at t-degree `N(j) + 1`; the order-seven leaf derives its time function
`B0(R^-2) = -4 a u R^-4`, a pole of order 4 (read). That leaf's "R7c is live" is its own open
sorry `the_scalar_of_r7c_modulo_p`, so here `R7c` is a candidate one-truncation-level-up row
consistent with the order-seven reading, not a proved live term. What is settled: the earlier
rule that removed **both** `loss` values is right only for the first-digit census.

**The first-digit survivors.** Restricting to `Delta <= 6` and applying the first-digit death rules
(Legendre/Lucas drop; V4; the mean-quadrupole ideal; the `Z3`-odd, no-e-jet rule; the complete
`a > 0` list), the survivors inside `Delta <= 6` are **exactly** note 129's rows `(3)` and `(4)`:

| Delta | row `(D,r,b,a,Lp,k_e,k_n,loss,x,d,e)` | note 129 |
|---|---|---|
| 5 | `(5,1,0,0,0,0,0,1,0,0,0)` | `(3)`: `r 1, L p, loss 1`, order `N-1` |
| 6 | `(6,1,0,0,2,0,0,0,0,0,0)` | `(4)`: `r 1, L p+2`, order `N` |
| 6 | `(6,3,0,0,0,0,0,0,0,0,0)` | `(4)`: `r 3, L p`, order `N` |

3 survivors out of 41 first-digit candidates, all with `e = 0` and `k_n = 0`. These death rules are
hand steps of notes 129/74 and the r2/r3 leaves (R1, R2, R5-R8); the program applies them, it does
not derive them. Note the death rules are **not** applied at `Delta >= 7` (the program returns
`"unjudged"` there).

## 7. The obstruction: what is not finite arithmetic

The lemma's clauses "a finite, exhaustive census of **every contribution**" and "**no surviving
class is missing**" have two logically distinct parts, and neither is a finite-arithmetic statement.

**(i) Coverage: `census ⊇ {contributions}`.** This rests on three hand arguments about the formal
Neumann series, none of which chemlean can check (it has no representation of the series):

* **S1 (frequency bound + parity).** `|h| <= L + k` with `h ≡ L + k_e (mod 2)`. Note 74 section 3;
  hand. Join R2.
* **S2 (bracket bookkeeping).** Each bracket differentiates at most once and needs a further tide,
  so `k <= b + a`. Note 74 section 4; note 129 section 2; hand. Join R1, R2.
* **S3 (exceptional-division count).** A contribution surviving `p^j`-reduction needs
  `J0 + b >= j + loss`, and its order is at least `2L + 2r + 6b + 3 J0 + d + 5a + e`. Note 129
  section 2; hand. Join R1.

Leaf `r3-k9-uc-ub-v4-outer-bracket-rule` sections 3.1-3.7 splits S2/S3 into a **tree model** (the
Jacobi split, S1-S3 closure of the operations, the tide content of generators, the chain shape, and
the counting `Jz + bz >= n_div >= j + loss`). Adopting that tree model as the *definition* of
"contribution" is the recommended alternative route: it would replace the read R1 by the V4 leaf's
narrower axioms (its joins R1-R5), which are already partly proved in chemlean. Until that is done,
coverage is a read.

**(ii) Survivor identification: which candidate rows are nonzero.** This is **not a function of the
data tuple.** A row's coefficient is a `p`-dependent scalar — `M_p/p`, or the `c7/p` of `R7c`, a
Fermat-quotient-type number that can vanish at selected primes (order-seven leaf section 5.1 says
showing `c7/p != 0` "looks as hard as known open questions on Wieferich primes"). So two settings
(e.g. two primes) with the same data tuple can differ in which rows survive. Deciding the survivors
at `Delta ∈ {7,8,9,10}` is precisely the content of the named sorries of three other leaves:

* `the_level_j_plus_one_vanishes_first` (leaf `r3-k9-uc-ub-order-ten-row-J5`),
* K4 and K5 (leaf `r3-k9-uc-ub-order-eight-nine-rows`),
* `the_order_eight_rows_on_the_exact_degenerate_set` and `the_scalar_of_r7c_modulo_p` (leaf
  `r2-g6b-order-seven-row`).

**Consequence.** The census *is* the finite combinatorial base — it is now the exact solution set
of the declared system, with the caps proved and the box checked against the system over a wider
box. But the two clauses that make it *the census of contributions* are strictly outside finite
arithmetic: coverage is the read S1-S3, and survivor identification is `p`-dependent and open
elsewhere. The named families `Z3`, `TILT9`/`TILT10`, `R7c` and `Q10` fall under (ii): this leaf
places their data tuples in the census, and the same three leaves' sorries decide whether they are
nonzero. **This is the precise obstruction, and it is why the lemma cannot be strictly closed in
this leaf.** A closure would need either a machine-checkable formalisation of the bracket-tree
series (not available in chemlean) or the higher-digit classification of the three leaves above.
The parity join (section 2) and the digit integrality caveat (section 5) are two further reads, not
obstructions of the same size, but they too must be discharged before the leaf counts as closed.

**Also open, and named for completeness.**

* **`a > 0` rows and the band.** The `Delta` of an `a > 0` row depends on the band: `5 + 3a`,
  `4 + 3a` in `s^5` (this census), `5 + a`, `4 + a` in `s^3` (note 129 section 7), `5 + λa`,
  `4 + λa` in `s^(2+λ)` (note 130 section 1). Note 130's complete `a > 0` list, mapped to `s^5` and
  restricted to `Delta <= 10`, gives the `A_1, B_1, A_2` shapes; the census contains these and many
  further `a > 0` data that the mean-quadrupole ideal kills. Which band the launch class realises is
  the quantifier question the parent must fix; this leaf does not fix it.
* **Quantifier order.** The census is "for each fixed `j`, all sufficiently large `p`" (note 129
  section 2). The arithmetic route's selected-prime transfer fixes `p` then ranges `j` and needs
  uniformity in `j`; this leaf states the census in the note's order but does not prove the
  uniformity the transfer needs.
* **Repair of note 187.** Note 187's hypotheses (fixed lower bounds on `|nl|` and `|n^2 - l^2|`)
  fail on `U_b` (its determinant `8i nl(n^2 - l^2)` vanishes there), so the order-six/seven route
  does not cover `U_b`; the second-digit route must, and it is unproved.

**A cross-leaf ambiguity resolved.** The order-seven leaf lists `R7b = (r=2, L=p, b=1, k=1)` as a
candidate; the census (program, `the_higher_digit_candidates_are_present_but_unjudged`) shows
`R7b` **with `k_n = 1`** is in `U10`, while `R7b` **with `k_e = 1`** is excluded by (P)
(`Lp = 0 !≡ k_e = 1`). So the parity decides the reading: `R7b` is a tilt row, or it is not a
candidate at all. Either way it is not a first-digit term.

## 8. Sources, read or quoted

Read directly by this leaf's earlier pass (the second repair pass's own re-reads are listed after
the list):

* **R1.** Note 129 sections 1 to 5, 7: the series `chi = delta^-1[(1-M)H1 + {Z0,chi}]`,
  `f J = Z0 + M H1 - {Z0,chi}`; the counts `r, L, k, b, J0, d, loss`; the budget (B);
  `N(j) = 2p+6+3j`; the section-4 rows `(3),(4)`; the section-3 ideal and Legendre drop; the
  section-5 lifting; the section-7 `s^3` rows.
* **R2.** Note 74 sections 1 to 4: the physical series, the frequency bound (2) and its parity
  argument `(q,u) -> (-q,-u)`, the exact order `d = 2L_1 + 2n_1 + 3j + delta`.
* **R3.** Note 130 sections 1 and 2: the `s^(2+lambda)` budget (2) and the `a > 0` rows `5 + lambda a`,
  `4 + lambda a`; the shapes `A_a, B_a`.
* **R4.** Note 187 sections 1 to 4: the apsidal chart, the determinant `8i nl(n^2-l^2)`, the window
  "a first order strictly below six above `2p + 3j`".
* **R5.** Leaf `r3-k9-uc-ub-lucas-drop-J3-proof` (read): `P_l = P_(p-1-l) mod p` for every odd prime.
* **R6.** Leaf `r3-k9-uc-ub-v4-outer-bracket-rule` (read in full): V4 (`b = 0, x = 0, d > 0`
  vanishes), and its tree-model counting S1 to S3.
* **R7.** Leaf `r3-k9-uc-ub-order-ten-row-J5` (read in full): the derivation of `Q10` at t-degree
  `N(j)+4`; `Z3` odd in `e`; its claimed live tilt row at `L = p+2`, `k = 1` (open there).
* **R8.** Leaves `r2-g6b-order-seven-row`, `r2-g6b-ub-seventh-pole-nonvanishing`,
  `r3-k9-uc-ub-order-eight-nine-rows` (read): `R7a`, `R7b`, `R7c`, `O7`, and the order-eight/nine
  census.

Quoted only, nothing rests on them: notes 126, 127, 128, 181 wherever cited inside 129/130/187;
`test_b_circular_orders.py` (read, but used only as a corroborating enumerator). No external paper
was used, so nothing rests on a paper only seen quoted. No float run anywhere. No number above is a
float or a numerical guess; every count is an exact integer enumeration.

**Second repair pass, what I re-read.** In this pass I re-read note 129 section 2 (lines 80-152:
the budget (B), the loss definition "write `loss = 1`, otherwise use zero", the parity line
`L ≡ p mod 2 if k = 0`), section 3 (lines 154-205: the Legendre drop and the mean-quadrupole
ideal), and section 4 (lines 207-264, including "`p^j J` is integral through order `N` and vanishes
modulo `p` below `N−1`"), and note 74 section 3 (lines 206-244, the frequency bound and the
`k = 0` parity). I also re-read the order-ten leaf `r3-k9-uc-ub-order-ten-row-J5` section 5.1 for
the `L = p+2`, `k = 1` row and its sorry `arc_variations_of_lower_rows_add_no_pole_nine`. The
other citations (note 130, note 187, and the r2/r3 leaves) were read in the earlier pass and are
listed above; nothing new here rests on them.

## 9. Checks run

    uv run chemlean three_bodies/leaves/h4-k9-uc-row-universe-complete.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-row-universe-complete.chem.py
    uv run ruff check three_bodies/leaves/h4-k9-uc-row-universe-complete.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k9-uc-row-universe-complete.chem.py

The first reports `ok (26 assertions, 14 theorems; resting 4 on assumptions)` and prints the domain
counts by `Delta`, the `Z3` and tilt distributions, the named rows, and the parity-free census
(1203 rows, 544 excluded), with no false claim. The second lists nothing (no `sorry`). `ruff check`
passes and `ruff format --check` reports it formatted.

**Checks added in the second repair pass.** `declared_system_rows` re-enumerates the declared
system over the wider box (r <= 7, b <= 12, a <= 5, x <= 4, e <= 12) and equals `U10` and `U6`
(659 and 41 rows, program `the_box_contains_every_solution_of_the_declared_system`); the
parity-free census is 1203 at `Delta <= 10` and 69 at `Delta <= 6`, 544 excluded by `Delta`
`[0,0,0,1,3,7,17,39,76,141,260]` (`the_parity_join_removes_rows`); `Z3_MIN` at `Delta = 5` is in
the `Z3` family and the family's least `Delta` is 5.

**Independent reproduction** (exact integer Python, `-I`, scripts in `/tmp/h4verify`, not in the
repo): `U10 = 659` by `Delta` `[0,0,1,1,4,12,23,47,97,170,304]`; `U6 = 41` `[0,0,1,1,4,12,23]`;
widening every loop cap (r to 9, b to 16, a to 6, x to 6, e to 16) leaves the set unchanged;
`loss <= 3` gives 665 and the six extra rows all have `loss = 2`; `Z3 (e=2, k_e>=1) = 87`,
octupole `(e=2) = 126`, tilt `(k_n>=1) = 334`; tilt `Lp=2` = `{TILT9, TILT10}`;
`2r + 3a + b <= Delta` for every row. A second repair-pass replication (`/tmp/h4repair2`,
`python3 -I`, not in the repo) confirms the wider-box equality (`659`, `41`), the parity-free
counts (`1203`, `69`, 544 excluded) and `Z3_MIN` at `Delta = 5`. All equal the program's values.

I did not run the full-repo `ruff`, `pytest`, or `--sorries` on `general_theorem.chem.py`; those
belong to the final judge. Only this leaf's two files were written; no round-1/2/3 leaf, note,
chemlean source, other worktree or the main checkout was touched; nothing was committed.
