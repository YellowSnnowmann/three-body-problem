# h4-k5-tie-refutation-consequences

The final dichotomy of the repair of [note 187](../notes/187-b-apsidal-reflection.md): the exact
consequences of the proof and of the refutation of its method. Lemma id
`h4-k5-tie-refutation-consequences`. Kind: **reduction of the whole tie programme to one
dichotomy**, with the two branches and their consequences proved by hand.
Program: [h4-k5-tie-refutation-consequences.chem.py](h4-k5-tie-refutation-consequences.chem.py).

**Status: proved-conditional.** The dichotomy statement and the map from a lost contradiction to
one of `H771` to `H774` are proved by hand (sections 3 and 4), given the read joins J1 to J9. The
program checks the scalar, arithmetic and boolean core (17 theorems; `--sorries` lists exactly four
named steps, all in `the_dichotomy_with_its_consequences`). `strict_closed = false`: the joins are
read and not re-derived against a source; the antecedent of branch A (`no complete formal arc` and
`U_c classified`) is open; the realisation in branch B is open. This leaf produces no counterexample
family and no non-existence proof. It writes only itself and its program; it changes no other file.

## Why this lemma exists

The sibling leaves build the machinery: the formal tie space and its exactness
([full-formal-tie-space](h4-k5-tie-full-formal-tie-space.md)), the minimal-counterexample
induction ([minimal-jet-rule](h4-k5-tie-minimal-jet-rule.md)), one determinantal certificate
([determinantal-prime-certificate](h4-k5-tie-determinantal-prime-certificate.md)), the quantifier
order `Q-fixed` ([arc-before-prime](h4-k5-tie-arc-before-prime.md)), the finite Laurent functionals
([finite-laurent-cover](h4-k5-tie-finite-laurent-cover.md)), and the assembly of the orbit outcome
([universal-outcome-assembly](h4-k5-tie-universal-outcome-assembly.md)). This leaf states the one
**dichotomy** those leaves leave implicit, proves it, and fixes what each branch implies for the
parent. Its job is to make a refutation of the method as usable as a proof: a counterexample shows
exactly which of `H771` to `H774` fails, and a proof yields exactly the bound of `H77` section 1 and
the section-5 alternatives.

## Joins made by reading, and sources

Nothing here is checked by a program.

* **J1. The formal tie space `F`.** The apsidal family, the two quadratics `G, F`, the row
  functions `f_0, f_1, A_a, B_1`, the order-six fixed term `T`, the difference table and the row
  data `(r, b, a, k, L, J0, loss, d)`. Leaf
  [h4-k5-tie-full-formal-tie-space](h4-k5-tie-full-formal-tie-space.md) sections 1 to 6, given its
  own J1 to J12. **Read.**
* **J2. The tie sign on `Sigma`.** Rows one, two and radial **double**: `J_{-p} = J_p` by the
  time-reversal reality-parity principle, and the single-convention count `kappa_-/kappa_+ =
  (-1)^n q` with `q = 1` on `Sigma`, `n = k` (the read count `J3`). Leaves
  [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md) and
  [r3-k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md) section 6.
  **Read.**
* **J3. The pole comparison and its transfer to `F_p`.** `Lemma K5(i)`: under `a != 0`, `A != 0`,
  `A^2+J^2 != 0`, the identity `al f_3 + be f_1 + ga f_0 = const` forces `al = be = ga = 0`.
  Leaf [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) (its S1, S2
  textbook) and [h4-k5-tie-finite-laurent-cover](h4-k5-tie-finite-laurent-cover.md) stages A to C.
  **Read.** The transfer to `F_p` is read (J12 of the space leaf).
* **J4. The radial scalar shape.** Modulo the selected prime, the merged radial scalar is
  `kappa_p e_1(t^p)`, present at difference exactly 5 or absent below `5 + p/l`. Leaf
  [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md) section 8 and
  [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md) sections 3, 4.
  **Read.**
* **J5. The `A_a` refutation.** The `r = 2` row is `== 0 mod p`, so no `A_a` occurs below difference
  seven. Leaf [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) sections 2 to
  5, given its J1 to J3. **Read.**
* **J6. `U_b` is outside note 187.** `U_b = {n^2 = l^2, N2 = 0}` fails `|n^2-l^2| >= m_x`; and on
  its family `max(|P+|, |P-|) >= m_x^2/2`. Leaf
  [r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.md)
  parts (a), (b1). **Read.** Part (b3) (order-ten obstruction) is open and not used.
* **J7. The `N1 = 0` and cancel cases.** The order-six pole survives `N1 = 0`
  ([r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md)); the cancel branch is
  uniform and the first survivor is at difference at least 7
  ([r3-k5-tie-cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md) sections 3, 4). **Read.**
* **J8. The descent, the two series, and the `H6` barrier.** Note 186 sections 3, 4, 8 and note 187
  section 5, read; the shrinking barrier of **note 185** (H61 to H66) is an **external dependency,
  read only through note 186 and section 5 of note 187, not proved here.** Leaf
  [h4-k5-tie-universal-outcome-assembly](h4-k5-tie-universal-outcome-assembly.md) sections 5 to 8.
  **Read (note 185 itself: quoted only).**
* **J9. The angle contradiction and `U_c`.** Leaf
  [h774-apsidal-angle-contradiction](h774-apsidal-angle-contradiction.md) (its own sorry is note 100
  alignment, read) and [h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md) section 4.
  **Read.**

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 5 | **read** |
| Note 186 sections 1, 3, 4, 5, 6, 8 | **read** |
| Notes 129, 130, 181 section 2, 125, 126, 124 | **read in part**, through the sibling leaves |
| Note **185** (the H6 barrier, H61 to H66) | **quoted only**; read through note 186 and note 187 section 5 |
| Note 100 sections 2, 3 (alignment) | **read** through `h774` |
| Notes 95, 89, 127, 128, 177 | **quoted only**; nothing rests on them beyond the named joins |
| Sibling `h4-k5-tie-*` and `r3-k5-tie-*` leaves, `h77`, `h771` to `h774` | **read** |
| Herman, Arnold-Kozlov-Neishtadt, Murray-Dermott, Silverman (1988) | **not read**; nothing rests on them |
| Wieferich finiteness / infinitude | open; **not used** |

## 1. Setting

Fix the apsidal family of [note 187](../notes/187-b-apsidal-reflection.md) section 1: unequal
rational inner masses summing to one, floor one, `E <= -1/4`, launch radius `S`, `p^2 = K/(S T)`,
`Y.V = 0`, and fixed positive lower bounds

    |nl| >= mu_y > 0,        |n^2 - l^2| >= mu_x > 0,        T >= mu > 0.

Let `W` be the descent variety of the space leaf (J1). Its elements are algebraic apsidal arcs; a
**complete formal arc** is an irreducible `A` in `W` of positive dimension on which the finite
derivative equations `(E_p)` of note 187 sections 3 and 4 hold identically (equivalently, on which
the closed identity `(*)` of section 3 holds as an identity of series in the arc parameter). Write
`F_ord` for the ordinary part (both projections bounded below) and `U_a`, `U_b`, `U_c` for the
degeneracies of [h77](h77-degenerate-apsidal-cases.md) section 5:

    U_a = {|nl| -> 0}                          (two quadratics approach),
    U_b = {n^2 = l^2, N2 = 0}                  (order-six determinant vanishes),
    U_c = {Y.V = 0, S T <= C0 (ln S)^(2/3)}    (low-spin plunge).

All three lie **outside** section 1: `U_a` fails `|nl| >= mu_y`, `U_b` fails `|n^2-l^2| >= mu_x`,
`U_c` fails `T >= mu` (since `S T <= C0 (ln S)^(2/3)` and `T >= mu` would give `S T >= mu S`).

## 2. The four loss modes, exactly

Define four conditions on a launch and an arc over it.

**(L771) the tie cancels.** For every listed row the signed pair combines with factor zero,
`1 + q(-1)^(e+m) = 0`, so the pair sum of every row of the notes' list vanishes on `Sigma`, and the
identity `(*)` reduces to `c_3 f_0 = const` (radial only). The net count `n - k` is odd. This is the
content of the section `H771` ("reflect the two signed-time branches into one chart"): if the two
branches carry opposite signs, the reflection produces `0`, not a nonzero combination.

**(L772) the quadratics are not disjoint.** `nl = 0`, so by `A F - C G = nl u` (program,
`the_quadratics_share_a_zero_exactly_when_nl_vanishes`) the two quadratics `G` and `F` share their
zero set up to a nonzero scalar, and the two signed rows have coincident poles. This is the `U_a`
degeneracy and the content of `H772` ("compare poles at distinct quadratic zeros"): with no distinct
zeros there is nothing to separate.

**(L773) the order-six determinant vanishes.** `nl (n^2 - l^2) = 0`, so the order-six fixed term
`T = [A p(u)^2 + C m(u)^2]/R^5` has vanishing fifth-order pole coefficient at both `u = +-i`. The
two pole numerators are `P+- = N1 (n^2-l^2) +- N2 (2nl)` (program,
`order_six_pair_splits_into_two_real_products`), whose common vanishing is exactly
`(n^2-l^2) N1 = 0` and `nl N2 = 0` (program,
`both_order_six_poles_vanish_only_on_a_codimension_two_set`), i.e. `U_b` (program,
`on_u_b_the_order_six_pair_vanishes`). This is the content of `H773` ("compare the highest poles at
both shared critical points").

**(L774) the dynamics fail.** The two sign arguments and the alignment/limit argument of section 5 of
note 187 fail: concretely the `U_c` low-spin plunge, whose pericentre is `r_p = S T/(2K - T) =
O((ln S)^(2/3))` (program, `the_u_c_plunge_radius_identity`) — a power of `ln S`, not of `S`, so the
normal form's hierarchy at pericentre and the `p -> 0` expansion do not apply. This is the content of
`H774` ("carry the power margin back to the orbit").

**Lemma 2.1 (exhaustiveness).** The sections 3 to 5 argument of note 187 uses exactly four facts:
(i) that the rows combine with a definite nonzero factor (the tie is decisive); (ii) `nl != 0`, so
the two quadratics have distinct zero sets, none at `u = +-i`; (iii) `nl(n^2-l^2) != 0`, so the
order-six fixed term has a nonzero fifth-order pole at `u = +-i` and is not in the lower-pole span;
(iv) the two sign/limit arguments of section 5. It derives the contradiction iff all four hold; if it
fails, at least one of (i) to (iv) fails, i.e. one of `L771` to `L774` holds.

*Proof.* Sections 3 and 4 of note 187 consist of: the pole comparison at the zeros of `G` and `F`
(uses (i), (ii), and produces `Lemma K5(i)` of J3); and the order-six comparison at `u = +-i` (uses
(i), (iii)). Section 5 consists of the negative-sign and positive-sign arguments (uses (iv) and the
external `H6`). If (i) to (iv) all hold, J3 (`Lemma K5(i)`) forces every row scalar to vanish, while
the row scalars `c_1, c_2` are not both zero (note 181) and the fixed order-six scalar `D != 0`
(unequal masses) — a contradiction. If any of (i) to (iv) fails, the corresponding step produces no
contradiction. The program checks the boolean identity over the 16 cases
(`the_method_succeeds_exactly_when_no_loss_mode_holds`). QED

**Lemma 2.2 (distinctness).** `L772`, `L773`, `L774` are algebraically distinct, each realizable
with the others false: `nl = 0, n^2 != l^2` (witness `n = 0, l = 1/2`); `n^2 = l^2, nl != 0`
(witness `n = l = 3/5`); `U_c` is a condition on `S, T` (witness `S T = 1/10`). `L771` is a sign,
independent of the geometric quantities. (Program, `the_four_loss_conditions_are_algebraically_distinct`.)
QED

## 3. The dichotomy

**Theorem (final dichotomy).** Exactly one of the following holds.

**(A) No complete formal arc.** `W` contains no irreducible positive-dimensional arc over `F_ord`
on which the finite equations `(E_p)` hold. Then the method of note 187 sections 3 to 5 is valid: for
every launch of `F_ord` it derives the contradiction, and hence (given the external `H6`) the
inverse-power lower bound on the corrected binding coordinate at launch and the section-5
alternatives hold.

**(B) A complete formal arc exists.** `W` contains an irreducible arc `A` over `F_ord` on which
`(E_p)` holds. Then the method is invalid on the stratum through `A`; the invalidity is witnessed by
at least one of `L771` to `L774`; and the first surviving equation is at the first difference
`rho*(A)` at which a term with a nonzero scalar survives on `A`.

*Proof.* The two branches are complementary by definition of a complete formal arc. In branch (A),
every arc is empty, so the descent of note 186 section 8 produces a contradiction for every launch
of `F_ord`; this is the method working. In branch (B), take a nonempty arc `A`. Run the minimal-jet
induction of [minimal-jet-rule](h4-k5-tie-minimal-jet-rule.md) on `A`. The induction stops exactly
when the present functions at some difference are not independent modulo constants, i.e. when the
pole comparison produces no contradiction; by Lemma 2.1 this requires one of `L771` to `L774`. The
first difference at which the induction stops is `rho*(A)`. QED

**Remark 3.1 (the antecedent is open).** Neither branch is decided. The determinantal certificate
and the Laurent cover prove the finite equations are inconsistent **provided the tie is decisive on
`F_ord`** (i.e. `L771` false) and the launch is in `F_ord`; the tie-decisiveness on `F_ord` is J2/J3,
a read join, and the degeneracies `U_a, U_b, U_c` are open. So the current state is: the method
closes on the sub-stratum `{not L771} cap F_ord cap {U_c excluded}`, and is open on the rest. This is
the `proved-conditional` status of this leaf.

## 4. Which of H771 to H774 loses its contradiction

The four loss modes correspond exactly to the four sections of the parent.

| Loss mode | Condition | Section that loses | First surviving equation |
| --- | --- | --- | --- |
| L771 | tie pair factor `1 + q(-1)^(e+m) = 0` | **H771** (reflect the branches into one chart) | difference `rho* >= 7` |
| L772 | `nl = 0` (quadratics merge) | **H772** (compare poles at distinct zeros) | the merged-quadratic identity, no pole separation at difference <= 6 |
| L773 | `n^2 = l^2` (determinant `8 i nl(n^2-l^2) = 0`) | **H773** (highest poles at the shared critical points) | the order-six fixed term is in the lower span; next jet at difference >= 7 |
| L774 | `U_c` (`S T <= C0 (ln S)^(2/3)`) | **H774** (carry the power margin to the orbit) | no algebraic equation: the dynamics fail before the descent |

*Proof of the table.* (L771) The section `H771` is the reflection of the two signed-time branches
into one chart; it supplies the definite sign of the pair. When the pair factor is zero the
reflection gives the zero combination, so `H771`'s conclusion (a nonzero row scalar) is lost; the
remaining contributions through difference 6 are empty (note 129 (4) gives `e = m = j` for all listed
rows, so the cancel is uniform) and the first survivor is at difference at least 7 (cancel-branch
leaf, J7). (L772) With `nl = 0`, `A F - C G = 0`, so `G` and `F` share their zero set; `H772`'s
"distinct quadratic zeros" is lost, and the dot-product identity `AD + JC = -nl/2` degenerates. (L773)
With `n^2 = l^2` or `nl = 0` the determinant `8 i nl (n^2-l^2)` (program,
`the_order_six_determinant_is_the_product_of_the_two_degenerations`) vanishes; `H773`'s shared-pole
comparison of the order-six fixed term is lost, and the next obstruction is at difference seven or ten
(`r3-k9-uc-ub-*`). (L774) The `U_c` plunge has no perturbative hierarchy, so section 5's sign and
limit arguments do not apply; `H774` is lost, and no algebraic equation is produced at all. QED

**Remark 4.1.** `L772`, `L773` are the `U_a`, `U_b` degeneracies; both are **outside** note 187
section 1 (Remark 1). `H772`, `H773` are therefore not "steps that fail inside the theorem"; they are
the theorem's stated exclusions. `L771` is the only loss mode **inside** section 1, and it is the
genuine tie-sign question. `L774` (`U_c`) is outside section 1 on `T >= mu` and is a separate
non-perturbative problem.

## 5. Branch A: the bound and the section-5 alternatives

Assume branch (A). Then the method of note 187 sections 3 to 5 is valid on `F_ord`, so for every
launch of `F_ord` under NOHIT the contradiction is derived. Carrying it through note 186 section 8
and note 187 section 5 (join J8):

* The corrected binding coordinate at launch has an **inverse-power lower bound** in `S`:
  `|t_launch| >= S^(-m)` for some fixed integer `m` (the two-series power margin of note 186
  section 8).
* **Negative sign** (`t_launch < -h_*`): the changed-clock angular motion is confined to less than
  `4 pi` (note 185 section 7), `B_physical` tends to a strictly positive value, and the bounded outer
  spin gives **permanent departure with positive limiting outward speed**; the whole future uses less
  than 16 radians of the physical angle integral.
* **Positive sign** (`t_launch > 5 h_*`): with `d = min(d0, t_launch/5)` the `H6` barrier gives the
  **all-time diameter bound** `R <= C/(p^2 d)`, a fixed power of `S`.
* With the extra launch bound `|B_physical| <= eta p^2`, the two searches of part 3 of the general
  theorem cannot both run forever: **at least one terminates** (a strict breach or a positive-speed
  departure).

Every step beyond the method itself is join J8 (the descent and the `H6` barrier). The `H6` barrier
is the **external dependency**: note 185 (H61 to H66) is read only through note 186 and note 187
section 5 and is not proved here. The thresholds are ineffective.

## 6. Branch B: the first surviving equation, and the withdrawal

Assume branch (B), with arc `A` and first surviving difference `rho*(A)`.

* If `L771` holds, `rho*(A) >= 7` (cancel-branch leaf): the notes' list through difference six is
  empty on `Sigma` and the order-six pole is `16 i A nl = 0` there (program,
  `on_sigma_the_order_six_pair_difference_vanishes`). **Withdraw** the power-margin proof of note 187
  section 1 **on the tie-cancel stratum only**; the surviving equation is the first one at difference
  `>= 7` (the `O7`/`R7c` rows of `r3-k9-uc-ub-order-ten-row-J5`), whose independence modulo constants
  is open ([minimal-jet-rule](h4-k5-tie-minimal-jet-rule.md), hypothesis `IH`).
* If `L772` holds (`nl = 0`), the first surviving equation is the merged-quadratic identity; the
  missing input is `(A')`, the quantitative independence of two near-coincident quadratics (h77
  section 3). Withdraw the proof on the `U_a` stratum.
* If `L773` holds (`n^2 = l^2`), the order-six fixed term is in the lower-pole span, so there is no
  contradiction at difference six; the next obstruction is at difference seven or ten. Withdraw the
  proof on the `U_b` stratum.
* If `L774` holds (`U_c`), there is no algebraic equation: the descent does not apply.

In every case **keep `H7` open** rather than bending the claim: the correct response to a loss mode is
to report the stratum on which the method fails, not to weaken the bound or drop the case.

## 7. A formal arc refutes the method, not the orbit

The distinction the task requires. A **complete formal arc** is an algebraic object: a power series
over a number field, produced by the descent from a putative sequence. Its existence refutes the
**method** of note 187 (the descent does not contradict the finite equations). It does **not** refute
the **physical** assertion of `H77` section 1, because:

* the arc need not contain infinitely many **rational** points of height `<= S^B`, and even if it
  does, they need not be **NOHIT** and need not reach the angular windows the argument uses; and
* the physical assertion quantifies over exact rational launches, whereas the arc is a
  characteristic-zero algebraic curve (its reduction at `p` is the `(E_p)` of the descent, a
  different statement).

**Consequence.** Only two things refute the physical `H77` assertion:

1. a **realized rational NOHIT launch sequence** on which the finite series vanish below every fixed
   order (a counterexample family with explicit rational inputs), or
2. an **actual `U_c` recurrent orbit** whose return map is verified (the decision problem `KM`).

Neither is exhibited here. Symmetrically, only branch (A) **with the external `H6`** closes the
physical `H77` assertion. So this leaf's verdict is: **the tie programme is reduced to one dichotomy,
neither branch of which is decided; no physical claim is refuted or proved.**

## 8. The recorded refutations and the external `H6` dependencies

**Radial refutation (recorded).** "The radial scalar `c_+ - c_-` is nonzero at all large primes" is
**false** (J4). Modulo the selected prime it is `kappa_p e_1(t^p)`, present at difference exactly 5
or absent below `5 + p/l`. The program checks the Frobenius arithmetic
(`the_radial_scalar_has_no_term_between_degree_zero_and_p`). **Consequence:** the pole comparison
must not require the radial column; it is an optional column, present-or-absent, and the
`N1 = 0`/Wieferich cases are covered at the single prime (J7).

**`A_a` refutation (recorded).** "At most one `A_a` for each sign below six" is **false**; in fact
`A_a` never occurs below difference seven: the `r = 2` row is `== 0 mod p`, so its loss is one and it
first appears at `7 + a d >= 7 + lambda a > 6` (J5). The program checks the arithmetic
(`no_a_a_occurs_below_difference_seven`, `a_a_divisibility_at_named_primes`). **Consequence:** note
187 section 4's "at most one `A_a`" must read "no `A_a`"; the functions below six are the radial
term and `B_1^+-`.

**External `H6` dependencies (recorded).** Branch (A) needs the shrinking barrier of **note 185**
(H61 to H66), read only through note 186 and section 5 of note 187 and **not proved here**; the
`H6` weakest link is the `d`-uniform graph `S4(EXCL)` (`H-ROUND3.md`). The angle contradiction needs
note 100 sections 2 and 3 (read through `h774`, its own sorry) and, through it, notes 95 and 89
(quoted only). If `H6` fails, the arc-level contradiction of branch (A) still rules out a formal arc,
but the passage to the radius bound is not available.

## 9. What is proved, and what is not

**Proved (program plus hand).**

* `Lemma 2.1` (the sections 3 to 5 argument uses exactly four facts) and `Lemma 2.2` (the four loss
  modes are algebraically distinct).
* The final dichotomy (section 3): branch (A) valid and branch (B) invalid, complementary.
* The `H771` to `H774` loss map (section 4).
* The scalar core: `A F - C G = nl u`; the order-six pair `P+- = N1 x +- N2 y` and its vanishing set;
  the determinant `8 i nl(n^2-l^2)` vanishing and its two factors; the pair factor `0 or 2`; the
  Frobenius arithmetic; the `A_a` difference `7 + a d > 6` and its named-prime divisibility; the `U_c`
  plunge identity; the exact witnesses.
* The consequence structure of branch (A) (section 5) and branch (B) (section 6), as implications.

**Not shown (named sorries, open reductions, read joins).**

* The four named sorries of the program: `L771` for the whole family (the tie sign on `F_ord` rests
  on the read count `J3`); `L772/L773/L774` (the degeneracies `U_a, U_b, U_c` are outside section 1
  and their exact exclusion is open); the branch (A) antecedent; the branch (B) realisation.
* The joins J1 to J9, all read; none re-derived against a source.
* The `H6` barrier (note 185), read only.
* The quantifier gap `Q-fixed` (arc-before-prime leaf) and the `F_p` transfer (J3).
* The physical realisation in branch (B) (section 7).

Under the strict closure rule this leaf is **not closed**: the joins are read, and the antecedent of
branch (A) and the realisation in branch (B) are open. The honest position: the tie programme is
reduced to one dichotomy, with the exact loss map and the exact consequences of each branch; the
remaining obstructions are the tie sign on `F_ord`, the degenerate sets `U_a, U_b, U_c`, the
quantifier gap `Q-fixed`, and the external `H6`.

## 10. Program and checks

```sh
uv run chemlean three_bodies/leaves/h4-k5-tie-refutation-consequences.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-refutation-consequences.chem.py
```

Both were run in this pass. `chemlean` prints
`not finished (17 theorems; resting 1 on sorry, 8 on assumptions)`; `--sorries` lists exactly four
steps, all inside `the_dichotomy_with_its_consequences`: `L771 for the whole family`, `L772/L773/L774`,
`branch A antecedent`, `branch B realisation`. The 8 assumptions are the `given` nonvanishing and
ordering hypotheses of the identities. No float run is used as proof. `--sorries` on
`general_theorem.chem.py`, the full test suite and ruff were not run; those belong to the final judge.
No other file was edited.
