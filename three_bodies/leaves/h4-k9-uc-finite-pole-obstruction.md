# h4-k9-uc-finite-pole-obstruction

Lemma of k9-uc (serves U_b under H7 and note 187). Kind: computation plus hand
argument.

Program: [h4-k9-uc-finite-pole-obstruction.chem.py](h4-k9-uc-finite-pole-obstruction.chem.py).
`uv run chemlean` says "not finished (3 assertions, 14 theorems; resting 5 on
sorry, 3 on assumptions)". `--sorries` lists exactly the five named steps of
section 7. Exact arithmetic only. No float run.

**Status: reduced.** The finite Laurent filtration is written down and the
R^-9 functional is proved to isolate the single tide from every **free**
(unknown-scalar) column and from every other **bracket-free** row at level
Delta <= 10, at the level of the base row functions (the passage from the
base function to the row equation is the read join J7 below). The full
obstruction is **not proved**: it reduces to five named open steps. The
parent U_b case therefore stays open. This leaf does **not** claim that U_b
is excluded.

## The lemma, read exactly

After the Delta-7 (order-seven) scalars have been removed, assemble the p^j
equation at t-degree `l (N(j)+4)` and compute its finite Laurent filtration in
`x = u - i`. Prove that some fixed Laurent functional at level Delta <= 10 is

* nonzero on the single-tide contribution `105 c M_(p+4) n^4 N1`, and
* zero on every unknown-scalar (free) term.

Start with the R^-9 (equivalently x^-9) coefficient; if the variation terms
cancel it, continue through the lower computed coefficients rather than
declaring success or dropping the row.

The phrase "unknown-scalar term" is read as a column whose scalar is a free
launch coefficient (the `C_+, C_-` radial column and its p-adic digits). Rows
whose scalar is a fixed function of the masses and the arc (D-bar, `M_(p+4)`,
the three- and five-tide products, `c7/p`, the octupole residue) are **not**
free. Sections 3 and 4 show the free/ determined split is the load-bearing one: the
literal separation from free columns is what the finite computation proves;
the determined rows are the remaining risk, and the lemma must be read together
with them.

## Joins made by reading (no program checks them)

* **J1.** Note [129](../notes/129-b-circular-transverse.md) sec 2 to 5 and 7
  (**read in full**): the budget (2), the Neumann series
  `chi = delta^-1[(1-M)H1 + {Z0,chi}]`, that each bracket with f B acts by
  `-B0` and each exceptional division by `sigma i p`, the ideal rule of sec 3,
  and rows (3), (4) of sec 4-5.
* **J2.** Note [187](../notes/187-b-apsidal-reflection.md) sec 2 and 4
  (**read in full**): the chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `Y3 = n(1-u^2)+2lu`, `aT = u+u^3/3`, and weights `A = (N1-iN2)/2`,
  `C = (N1+iN2)/2`. The phase convention of `A, C` is unchecked (h77 join 3).
* **J3.** The tide of multipole L is
  `-c M_L |q|^L P_L(Y.q/(|q|R)) / R^(L+1)` up to a factor common to all L;
  checked only against `D = 3c M_(p+2)/4` of note 129. Not re-derived from
  note 74.
* **J4.** The order-ten single tide enters the equations of order `N+4` as (4)
  of note 129 enters order N, with `P_2` replaced by `P_4` and fixed scalar
  `M_(p+4)`. Read from
  [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) sec 3.1 and
  4.
* **J5.** The row list, the budget and rules V1 to V5 are those of
  [r2-g6b-ub-seventh-pole-nonvanishing](r2-g6b-ub-seventh-pole-nonvanishing.md)
  sec 4. V4 (an outer bracket needs an f B) is proved-conditional in
  [r3-k9-uc-ub-v4-outer-bracket-rule](r3-k9-uc-ub-v4-outer-bracket-rule.md) on
  reads R1 to R5.
* **J6.** The two-point exact Laurent result for the `b = 1, d = 1` rows is
  [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) sec 8. This
  leaf does not redo it; it is used only as evidence at two points.
* **J7 (K2).** The equations at successive `j` are the Taylor coefficients in
  signed time of one analytic function of `T` (K2 of
  [r2-g6b-order-seven-row](r2-g6b-order-seven-row.md)), so the pole order that
  matters is that of the base row function, not of `B0^j` applied to it. Read,
  not re-derived. Without this join the phrase "pole order of a row" below
  would have no fixed meaning across `j`.

Sources **read**: notes 129 and 187 in full; the leaves named in J4, J5, J6 and
sec 3.2 to 4 of the order-ten-row leaf; LEAF_B.md sections H/H6/H7;
H-README.md; H-ROUND2.md (G6b section). **Quoted only, nothing rests on them**:
notes 74, 126, 127, 128, 130, 181. Fermat's little theorem, Lucas'
generating-function step and Duhamel's formula are textbook and are proved or
used by hand in the cited leaves; nothing here re-derives them.

## 1. The finite Laurent filtration

Write `x = u - i` and `R = 1+u^2 = 2i x (1 - i x/2)`. A row function is a
finite sum of terms `R^(-k)` times a polynomial in `u` (and in `Y3, Y`), so its
Laurent expansion at `x = 0` is rational. Define the **pole order** at `u = i`
(or `u = -i`) as the largest `k` with a nonzero `R^(-k)` or, equivalently, the
most negative exponent in `x`. The reflected sign uses `u -> -u`, which acts on
`x` by `x -> -x - 2i` and keeps the pole order.

Fix `j >= 1`, `N(j) = 2p+6+3j`. The budget of note 129 sec 2 is
`2r + b + 3a + 2(L-p+b+a) + 3 loss + d + 3x <= 6` (the `x` term is the
extra f B cost, and `e` in the enumeration below is the surcharge 2 of an
octupole remaining tide). Its cost counts the number of exceptional
divisions. Two facts, the second proved in the program:

* **Level identity.** `N(j)+4 = N(j+1)+1`. At t-degree `l (N(j)+4)` the most
  divided terms have `j+1` net divisions. Their equation is the Delta-7
  (order-seven) equation for `j+1`. It is the coefficient of `p^(j+1)`.
* **Next level.** The order-ten single tide has only `j` divisions. It is the
  coefficient of `p^j`, one level down, and it appears in the same t-degree
  only after the `p^(j+1)` coefficient has been shown to vanish mod p.

Write the equation at this t-degree as an identity of functions of `(t, T)`.
The `p^j` equation is p-integral **iff** every `p^-(j+1)` term is `0 mod p`.
With Delta-7 rows `c_i Phi_i` this needs `c_i = 0 mod p` **one by one**, not a
single relation `sum c_i Phi_i = 0 mod p`: a relation would leave
`(sum c_i Phi_i)/p` in the `p^j` equation and bring in the next p-adic digits of
the functions with no controlled pole shape. Once each `c_i = p c_i'`, the
`p^j` equation receives `c_i' Phi_i'`, where `Phi_i'` is `Phi_i` with one more
`d/dT` (the index shifts by one). This is the repair of the old Q10 route: the
order-ten row is **not** leading; it is reached only after the Delta-7
filtration.

On U_b the Delta-7 rows are R7c, `(2,0,0,0,0,1,0,0,0)` with pole 4 and
`c7/p` unknown, and O7, the octupole row `(2,-1,0,0,0)` with pole 5 and an
unknown p-dependent scalar (order-ten-row leaf sec 3.2 and 7). The order-seven
branches force O7's scalar first (top pole 5) and then R7c's (pole 4), provided
the two time functions and the arc terms are independent on U_b. That
independence is **not** checked (sorry 1). The order-six D row's pole-5 arc
variation vanishes on exact U_b because `E' = n^2 - l^2 = 0` identically
(order-seven leaf sec 3, 5.1).

## 2. The functional and the single-tide value

Take `F` to be the coefficient of `R^-9` at `u = +i`; since `R^-9` has leading
term `(2i x)^-9`, this differs from the `x^-9` coefficient by the nonzero
constant `(2i)^-9`, so either is a fixed Laurent functional.

On U_b, `l^2 = n^2`, `N2 = 0`, so `A = C = N1/2` and `l = +-n` give the same
`w^4 = -4 n^4` (`w = n+il`, `Re w^4 = -4 n^4`). With
`F10 = (9R^4 - 90Y3^2 R^2 + 105Y3^4)/(64 R^9)`, the program checks the exact
polynomial identity in `(u,n)`:

```
A F10(u) + C F10(-u)
  = (N1/64) [ (9 - 90 n^2 + 105 n^4) R^-5
              + 1680 n^4 (R-1)(R-2)^2 R^-9 ].
```

The `R^-9` coefficient is `(N1/64) * 1680 n^4 * (-4) = -105 N1 n^4`, because
`(R-1)(R-2)^2` has constant term `-4` (program:
`single_tide_identity_on_u_b`, `r_minus_nine_coefficient_is_minus_105_n1_n_fourth`).
The row also carries the tide factor `-c M_(p+4)`, so

```
F(single tide) = 105 c M_(p+4) n^4 N1.
```

On U_b, `n^2 + l^2 <= 1` and `l^2 = n^2` give `n^2 <= 1/2`, hence
`N1^2 = 1 - n^2 >= 1/2`. So `(105 c M_(p+4) n^4 N1)^2 > 0` for `n^2 > 0`
(program: `u_b_bounds`, `the_row_coefficient_is_nonzero`). The mass moment
`M_(p+4) = alpha(-gamma)^(p+4) + gamma alpha^(p+4)` reduces mod p to the fixed
nonzero number `a g (a-g)(a^2+g^2)/m^5` off the finite excluded set
`p | m a g (a-g)(a^2+g^2)` and `p <= 7`; the program checks the reduction and
the two excluded examples `p = 5` for `alpha = 1/3` and `p = 13` for
`alpha = 2/5` (`mass_moment_reduction_examples`). So `F(single tide) != 0` at
every selected prime off that set.

## 3. What `F` annihilates: free columns (proved)

The only free launch column at `a = 0` is the radial one `C_sigma R^-3`
(note 129 sec 5). Its base function has pole 3 at `u = +-i`. The `B0^j` time
differentiation is common to this column and to the rows it competes with and
is absorbed by the generating function over `j` (K2 of the order-seven leaf),
so the comparison of section 2 is at the level of the base functions (join
J7); pole `3 < 9` gives `R^-9` coefficient zero
(`free_radial_column_has_pole_three`). At the base-function level this part of
the lemma needs no bracket estimate and no V4; the passage to the row equation
is the read join J7.

The higher p-adic digits of the free column enter only through the level shift
of section 1 and are carried by sorry 1, not by this arithmetic.

## 4. What `F` annihilates: determined rows (reduced)

A finite enumeration at `a = 0`, `Delta <= 10`, with the budget and rules V1 to
V5 (join J5), gives the determined rows and their pole estimates. The
program's assertions reproduce the cited enumeration.

* **Bracket-free rows** (`b = x = d = 0`). The weight count of note 129 sec 4
  is `pole = r + 2(L-p)`. The program checks by exhaustive enumeration that the
  single tide `(1,0,4,0,0,0,0,0)` is the **only** bracket-free row with pole
  `>= 9` at `Delta <= 10`, and every other bracket-free row has pole `<= 7`
  (`only_three_rows_reach_pole_nine`). So `F` annihilates all of them.
* **Bracket rows.** With the bracket rule "each of `b, x, d` adds at most 2"
  (the pole leaf's J3, **not** proved: sorry 5), exactly three rows reach pole
  `>= 9` at `Delta <= 10`: the single tide and the two `b = 1, d = 1` rows
  `(1,1,2,0,0,0,1,0)` and `(1,1,2,1,0,0,1,0)` of the order-six tide, both at
  `Delta = 10`. These are the only determined rows that could carry an `R^-9`
  coefficient. The exact Laurent computation of join J6 (two points: one on
  U_b, one generic) finds `x^-12 .. x^-9` vanishing and `x^-8 != 0`, so their
  pole is `<= 8` and `F` annihilates them at those two points. For **every**
  point this is sorry 2. This is the one soft spot that can decide the route:
  if the general pole were 9 with an uncancelled coefficient, `F` would see an
  extra fixed number and the order-ten obstruction could fail.
* **`a > 0` rows.** Not enumerated; sorry 3.
* **Arc variations** of lower rows. Carried by the moving-chart comparison and
  the `(t,T)` assembly; sorry 4.

## 5. The assembly, stated exactly

Combining sections 1 to 4 gives a conditional theorem. Assume:

1. **(Level / order seven)** at t-degree `l(N(j)+4)` the Delta-7 scalars of
   R7c and O7 vanish mod p one by one (their time functions and the arc terms
   independent on U_b);
2. the two `b = 1, d = 1` rows have pole `<= 8` at every point of U_b;
3. the `a > 0` rows at Delta <= 10 have pole `<= 8`;
4. the arc variations add no `x^-9` term;
5. V4, J3 and the order-ten row shape (join J4).

Then on U_b, at a selected prime off the excluded set, the `R^-9` coefficient
of the p^j equation reads

```
105 c M_(p+4) n^4 N1 + 0 = 0,
```

because the single tide is the only surviving row with an `R^-9` coefficient.
By section 2 the first term is nonzero. Contradiction. This is
`finite_pole_obstruction_conditional` in the program.

The word "conditional" is not cosmetic. Only item 1's *statement* and items
2 to 5 are used; each is a named sorry or a read join. The program proves the
algebra that remains when they hold.

## 6. Honest verdict for the parent U_b case

**What this leaf does not do.** It does not prove that U_b is excluded. The
order-ten finite-pole obstruction is a *candidate* obstruction whose core
algebra is now fixed, and it can be completed only if items 1 to 5 are shown.
In particular:

* The old route that treated Q10 as the leading pole is **wrong** and is not
  repeated. Order ten sits one level below the Delta-7 equation; the
  sequential filtration of section 1 is the correct setting.
* The single-tide coefficient `105 c M_(p+4) n^4 N1` is a fixed nonzero number.
  That is what makes order ten a possible contradiction, unlike order seven,
  where O7's scalar and `c7/p` are unknown (and `c7/p` nonzero looks as hard as
  known open questions on Wieferich primes).
* The literal lemma (separation from free columns) is **proved**. The full
  obstruction additionally needs the determined-row bounds.

**What decides the route.** The first computation to do is sorry 2: the
`R^-9` coefficient of the two `b = 1, d = 1` rows at a general point of U_b.
The two-point evidence says it vanishes (pole `<= 8`). If it vanishes at every
point, the route survives with the single-tide constant unchanged (the
other rows contribute zero). If it does not, order ten gives
nothing and, on the strength of this leaf, the U_b route through the
order-ten single tide must be abandoned. The same question for the `a > 0`
rows (sorry 3) and the arc variations (sorry 4) is secondary but needed.

**Consequence for H7/H773.** Nothing in LEAF_B.md, H-README.md, H-ROUND2.md or
H-ROUND3.md is upgraded by this leaf. The k9 audit's verdict stands: exact
`U_b` exclusion is open. This leaf narrows the open content of the order-ten
sub-route to items 1 to 5 and proves the filter itself.

## 7. The five named sorries (exact statements)

1. `delta_seven_scalars_vanish_one_by_one` — the `p^(j+1)` equation forces the
   scalars of R7c (pole 4) and O7 (pole 5) to `0 mod p` one by one; needs their
   time functions independent of each other and of the arc variations on U_b.
2. `b_one_d_one_rows_have_pole_at_most_eight_everywhere` — the two
   `b = 1, d = 1` rows at Delta 10 have pole `<= 8` at every point of U_b
   (exact Laurent computation exists at two points only).
3. `a_positive_rows_have_pole_at_most_eight` — the `a > 0` rows at Delta 10
   have pole `<= 8`; not computed.
4. `arc_variations_add_no_order_nine_pole` — the arc variations of the
   Delta <= 9 rows add no `x^-9` term at the order-ten t-degree; needs the
   moving-chart comparison and the `(t,T)` assembly.
5. `v4_j3_and_tide_normalisation` — V4 (proved-conditional on reads R1 to R5),
   J3 (tide normalisation, not re-derived from note 74), and the order-ten row
   shape read from the order-ten-row leaf.

No sorry is a disguised "all cases": each names one precise missing statement.
No claim was weakened to make the program pass. The program's `given` blocks are
three chart/budget assumptions only (the u-chart relation `R = 1+u^2`, the
example values in the positivity steps, and the level identity), matching the
`given` blocks of the cited leaves.

## 8. Checks run

```
uv run chemlean three_bodies/leaves/h4-k9-uc-finite-pole-obstruction.chem.py
  => not finished (3 assertions, 14 theorems; resting 5 on sorry, 3 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-finite-pole-obstruction.chem.py
  => lists exactly the five sorries 1 to 5 above.
```

The program checks: the single-tide polynomial identity in `(u,n)`; the `R^-9`
coefficient `-105 N1 n^4` and `105 c M_(p+4) n^4 N1`; the U_b bounds
`n^2 <= 1/2`, `N1^2 >= 1/2`; the mass-moment reduction on examples; the free
column's pole 3; the exhaustive `Delta <= 10` enumeration (ranked as in the
cited leaf); and the level identity `N(j)+4 = N(j+1)+1`. Full-repo checks
(ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final
judge and were not run.

## 9. Files and non-edits

Wrote only this file and its `.chem.py`. Did not edit any round-1, round-2 or
round-3 leaf, the notes, chemlean, or `general_theorem.chem.py`. The parent
`r2-g6b-ub-seventh-pole-nonvanishing` still carries its stale "V4 is a sorry"
line and lacks O7; `r2-g6b-order-seven-row` lacks O7 and the Delta-9 rows.
Those corrections belong to those files' owners, not to this leaf.