# m1-extract-r3-grid-approximation: mechanical micro-ledger for child r3-grid-approximation under parent R

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for the child
`r3-grid-approximation` under parent `R` of [`LEAF_B.md`](../LEAF_B.md). It is read-only: no
existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean can check as exact algebra, order, substitution, or
quotient/remainder steps. Nothing here closes `r3-grid-approximation`, `R` or `B`, and no row is
a self-declared strict closure.

## Sources and read status

- Read in full: this child, [`r3-grid-approximation.md`](r3-grid-approximation.md) and
  [`r3-grid-approximation.chem.py`](r3-grid-approximation.chem.py) (11 theorems; `--sorries`
  lists the five named rests below).
- Read in full: the one dependency ledger linked directly from the child's rows,
  [`three_bodies/notes/132-b-integer-crossings.md`](../notes/132-b-integer-crossings.md)
  (note 132, 199 lines). Its sections 1 to 4 are where the reconstruction and the (H132)
  hypothesis come from.
- Read to pin what is mechanical in the same five rests, not as a source of any proof:
  [`b4-r-return-r3-textbook-layer.md`](b4-r-return-r3-textbook-layer.md) and
  [`b4-r-return-elementary-height-table.md`](b4-r-return-elementary-height-table.md). Both
  cover the same five `sorry`s of this child. The second proves `product_difference` with no
  `sorry`; the first reduces the height theory to a single analytic primitive (the Mahler form).
- Read, used only to confirm the grid route is dead: [`r4-exponent-comparison.md`](r4-exponent-comparison.md)
  (states `C(H) > 2H + 5`, so `C(H) < H` is refused). Not a source of any eligible row.
- Not read, not used: notes 15, 41, 108, 122, 125, 126, 131; any paper. The one cited source the
  child itself quotes (Bombieri and Gubler; Waldschmidt) is **quoted, not read**, and nothing
  eligible rests on it.

## The exact remaining claim of the child

The child is **proved-conditional**. Its `Status` says the grid step and the contradiction step
are proved, the reconstruction heights are by hand from quoted height facts, and the use in node
R rests on `(CH): C(H) < H`, which note 132 does not settle. The five named rests are
`nearest_integer_exists`, `product_difference`, `weil_sum_product_inverse_root`,
`naive_height_from_weil`, `r3_reconstruction_height`.

So the claim to split is:

> (Part 1, rounding.) For `x` in `[-B, B]^k` and integer `Q >= 1` there is an integer `p` with
> `|x_i - p_i/Q| <= 1/(2Q)`, and each entry `p_i/Q` has degree `1` and note-123 height at most
> `(2B+1) Q`.
> (Part 2, contradiction arithmetic.) With `Q = ceil(R^C)` and `R^H >= 2(B+1) R^C`, the grid
> four-tuple is at distance `< R^-C` from `X(R)`, has degree `1 <= D` and height `<= R^H`, so it
> is an algebraic four-tuple allowed by note 132's conclusion; hence, given (H132), a
> contradiction.
> (Part 3, reconstruction and error, corrected.) Grid height and reconstruction error at the
> grid point.

Part 1 is arithmetic and is eligible. Part 2 is arithmetic **except** for two read-only inputs:
(H132) (note 132's own conclusion) and (CH). Part 3's height table needs the Weil-height theory
(a cited, unread source) and the note-132 formulas (a read join); only its scalar fragments are
eligible. The case table below covers every case of this claim; excluded pieces are in the
DROPPED section.

## Eligibility rule used

A row is eligible only if it is a single self-contained implication whose antecedents are exact
scalar or geometric hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no field theory, no cited source, no unproved read-only join, no
external analysis and no numerical evidence. A desired conclusion is never written as a
hypothesis. `sqrt`, `log`, `exp` and field degrees are not introduced except where a row below
says the symbol is only a name for a given square. In particular, no row uses `A06` (FTC2),
`A15` (symbolic trigonometry), or wave-integral composition.

## Case coverage of the child's claim

Every case below is either assigned eligible rows or entered in the DROPPED section. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C0 | rounding in one coordinate, `x_i` in `[-B,B]`, integer `Q >= 1` | R3G-01, R3G-02 |
| C1 | the `k` coordinates together (max-norm grid error) | R3G-02 |
| C2 | `B = 0` (degenerate box, `x = 0`, `p_i = 0`) | R3G-04 and its case note; the final `(2B+1)Q` bound holds |
| C3 | `0 < B < 1/2` | R3G-04 case note; the child's intermediate `max <= (B+1/2)Q` is not valid here, the final bound is |
| C4 | `B >= 1/2` | R3G-04 |
| C5 | entry `p_i/Q` nonzero, in lowest terms | R3G-03, R3G-04 |
| C6 | entry `p_i/Q = 0`, height `1` | subsumed by R3G-03/R3G-04 (max is `Q`, `1 <= Q`) |
| C7 | `Q = ceil(R^C)`, `R^C >= 2` | R3G-05, R3G-06 |
| C8 | `R^C` in `[1,2)` | R3G-05 (height part, `R^C >= 1`); the distance `R^-C` step needs `R^C >= 2` (R3G-06) |
| C9 | height part `|p|` below `R^H` | R3G-07 |
| C10 | height part `Q` below `R^H` | R3G-08 |
| C11 | max-norm height assembled below `R^H` | R3G-09 |
| C12 | degree `1 <= D` (`D >= 1`) | R3G-10 |
| C13 | V2 rational-degree case of the reconstruction | dropped, D4, D5, D6 |
| C14 | V1 algebraic-degree `<= 16 d_F` case | dropped, D4, D5, D6 |
| C15 | lower bound `|q'| >= q0/2` under a small grid error | R3G-13 order part; the reverse-triangle input dropped (D7) |
| C16 | V1 error from the radicand error | R3G-14 identity; the resulting bound dropped (D7) |
| C17 | contradiction given (H132) | dropped, D8 |
| C18 | `(CH): C(H) < H` | dropped, D9 |
| C19 | the returning-visit interval consequence `R0 <= R <= M^(1/C)` | dropped, D10 |
| C20 | "clipping is not used" / reconstruction error constants (section 5) | dropped, D7, D12 |

## Eligible ledger (R3G-01 to R3G-15, dependency order)

Legend: all variables are real; `Q`, `R`, `D` are integers in the stated ranges; "note-123
height" of a rational means the largest absolute coefficient of its primitive integer minimal
polynomial, which for `a/b` in lowest terms is `max(|a|, b)`. `show`/`exact` means the step is
an exact polynomial or rational identity/inequality; no row needs a new proof rule.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| R3G-01 | `Q > 0`; `e = x - p/Q`; `-1/2 <= Q e <= 1/2` | `-1 <= 2 Q e <= 1`; hence `|e| <= 1/(2Q)` | multiply both givens by `2`, then divide by `2Q > 0` |
| R3G-02 | `B >= 0`; `x` in `[-B,B]^k`; integers `p_i` with `|Q x_i - p_i| <= 1/2` for each `i`; integer `Q >= 1` | for every `i`, `|x_i - p_i/Q| <= 1/(2Q)` | apply R3G-01 to `e_i = x_i - p_i/Q`, once per coordinate |
| R3G-03 | integers `p, Q` with `Q >= 1`; `a/b` in lowest terms equals `p/Q`, `b > 0`, `gcd(|a|,b) = 1` | `max(|a|,b) <= max(|p|,Q)` | divide `p, Q` by `g = gcd(|p|,Q)`: `|a| = |p|/g <= |p|`, `b = Q/g <= Q` |
| R3G-04 | `|p| <= Q B + 1/2`; `Q >= 1`; `B >= 0`; note-123 height of `p/Q` is `max(|a|,b)` | height`(p/Q) <= (2B+1) Q` | `height <= max(|p|,Q) <= max((B+1/2)Q, Q) <= (2B+1)Q`, since `2B+1 >= 1` and `2B+1 >= B+1/2` for `B >= 0` |
| R3G-05 | `R >= 1`; `C > 0`; integer `Q` with `R^C <= Q <= R^C + 1` | `Q >= R^C`; `Q <= 2 R^C` | lower bound is a given; upper: `R^C + 1 <= 2 R^C` since `R^C >= 1` |
| R3G-06 | `R^C >= 2`; `Q >= R^C`; `|e| <= 1/(2Q)` | `|e| < R^{-C}` | `1/(2Q) <= 1/(2R^C) < 1/R^C` since `R^C > 0` |
| R3G-07 | `|p| <= Q(B+1/2)`; `Q <= 2 R^C`; `B >= 0`; `R^H >= 2(B+1) R^C` | `|p| <= R^H` | `|p| <= (B+1/2) 2 R^C = (2B+1) R^C <= 2(B+1) R^C <= R^H` |
| R3G-08 | `Q <= 2 R^C`; `B >= 0`; `R^H >= 2(B+1) R^C` | `Q <= R^H` | `Q <= 2 R^C <= 2(B+1) R^C <= R^H` |
| R3G-09 | note-123 height`(p/Q) <= max(|p|,Q)`; `|p| <= R^H`; `Q <= R^H` | height`(p/Q) <= R^H` | the maximum of two numbers each `<= R^H` is `<= R^H` |
| R3G-10 | `x = p/Q` rational with `p, Q` integers and `Q >= 1`; integer `D >= 1` | `deg_Q(x) = 1 <= D` | minimal polynomial `bX - a` (or `X` for `x = 0`) has degree `1`; `1 <= D` |
| R3G-11 | `a' = a + t`; `|t| <= d`; `|a| <= B`; `d >= 0` | `|a'^2 - a^2| <= d(2B + d)` | `a'^2 - a^2 = t(2a + t)`; `|t| <= d` and `|2a + t| <= 2B + d` |
| R3G-12 | `|q1|, |u2| <= B`; `|q1 - q1'| <= delta`; `|u2 - u2'| <= delta`; `delta >= 0` | `|q1 u2 - q1' u2'| <= delta(2B + delta)` | identity `a b - a'b' = a(b-b') + b'(a-a')`; `|b'| <= B + delta`; triangle inequality |
| R3G-13 | `|q'| >= |q| - sqrt(2) delta`; `|q| >= q0 > 0`; `sqrt(2) delta <= q0/2` | `|q'| >= q0/2` | substitute `|q| >= q0` and `sqrt(2) delta <= q0/2`, then `q0 - q0/2 = q0/2` |
| R3G-14 | reals `X, Y, A, B` with `X^2 = A`, `Y^2 = B` | `(X - Y)(X + Y) = A - B` | expand the product and substitute `X^2, Y^2` |
| R3G-15 | `0 < a <= 1` | `9 + 2a <= 11` | multiply `a <= 1` by `2` and add `9` |

### Notes on the rows that need care

- **R3G-04 and the child's intermediate line.** The child's section 2 writes
  `height <= max(|p|,Q) <= (B+1/2)Q`. The second inequality `max(|p|,Q) <= (B+1/2)Q` needs
  `B + 1/2 >= 1`, i.e. `B >= 1/2`; for `B < 1/2` the max is `Q` and the line fails (worst case
  `B = 0`, `Q = 1`, `p = 0`: the max is `1` but `(B+1/2)Q = 1/2`). The **final** claim,
  `height <= (2B+1)Q`, is true for every `B >= 0`, because `2B+1 >= 1` and `2B+1 >= B+1/2`. R3G-04
  proves the final claim and does not use the false intermediate. This corrects the displayed
  chain; it does not change Theorem R3's bound.
- **R3G-04 covers the zero entry.** For `p_i = 0` the reduced form is `0/1`, height `1`, and
  `max(|p|,Q) = Q >= 1`, so the max chain applies and `1 <= Q <= (2B+1)Q`. No separate row.
- **R3G-13 and R3G-14 are pure order/algebra fragments.** Their antecedents are exact scalar
  hypotheses. The derivations that produce those antecedents (a reverse-triangle bound on a
  planar norm; the estimate `V1' + V1 >= 2 sqrt(xi0)`) are dropped in D7, so these rows do not
  by themselves prove any physical error bound.

## Dropped pieces, with reasons

- **D1. `nearest_integer_exists` (the real floor).** "For every real `y` there is an integer `p`
  with `|y - p| <= 1/2`." The rational case is division with remainder; the **real** case is the
  Archimedean axiom / existence of the floor, a foundational existence statement outside the
  language and not a finite algebra step. The grid uses the real case (`X(R)` is real algebraic,
  only the rounded point is rational). Ineligible: unproved foundational existence. The scalar
  consequence it feeds, `|Q e| <= 1/2`, is the eligible antecedent of R3G-01.
- **D2. `weil_sum_product_inverse_root` (the Weil-height sum/product/inverse/root rules).**
  Cited source, **quoted not read** (Bombieri and Gubler; Waldschmidt). It also needs `log`,
  `exp` and places, which chemlean's certificate language does not contain (`exp` and `log` of
  an unknown are not in the language). Ineligible: cited source and inexpressible.
- **D3. `naive_height_from_weil` (Mahler form, `H(a) <= 2^deg M = (2 e^h)^deg`).** The Mahler
  form is an analytic identity (Jensen / product formula), cited source, quoted not read, and not
  expressible in chemlean. Ineligible: cited source. (Its unrelated finite combinatorial part
  `C(d,k) <= 2^d` is not an obligation of the child's claim by itself.)
- **D4. `r3_reconstruction_height` (the V1/V2 term table, section 4).** Every row uses the rules
  of D2, and the rows also rest on the note-132 reconstruction formulas (D6). Ineligible: cited
  source plus read-only join.
- **D5. The degree counts `d_F` for V2 and `16 d_F` for V1.** "V2 is in `F = Q(E,L)`; `|q|`,
  `a_1`, `a_2` are square roots of rationals and `V1` a further square root, so degree
  `<= 16 d_F`." This is algebraic number theory (degree of a compositum of quadratic extensions),
  not finite algebra, and its inputs `E, L` are only fixed algebraic numbers. Ineligible:
  external field theory.
- **D6. The reconstruction formulas themselves.** `V2 = (L - n(q1u2 - q2u1))/(fR)`, `Xi`, `V1`,
  `a_i`, `|q|` are read from note 132 section 2 (joins J1 and J3). Their correctness is note
  132's claim and is not checked by any program. Ineligible: unproved read-only join.
- **D7. The section-5 error chain (a) to (e).** The signed-angle identity, the bound
  `|q x u - q' x u'| <= delta(2B+delta)` and the resulting `V2` error, the four `Xi` part-errors,
  the bound `Lambda`, the radicand positivity `Xi' > 0`, and `|V1' - V1| <= Lambda delta/sqrt(xi0)`
  all need the reconstruction formulas (D6), a planar cross-product/norm analysis, the geometric
  inputs `a_i >= R/2` and `xi0 = K'/R` from note 132 (3). These are read-only joins and
  external/geometric analysis. Only the scalar fragments R3G-11 to R3G-14 are eligible; they do
  not prove the bound.
- **D8. (H132), note 132's conclusion, and the contradiction step that instantiates it.**
  "X(R) has distance greater than `R^-C` from every real algebraic four-tuple of entry degrees
  `<= D` and heights `<= R^H`." This is note 132's own result, itself conditional on first-leg
  results; it is an unproved read-only join. The logical assembly "grid tuple is such a tuple, so
  contradiction" is one-step logic but its hypothesis is D8, so the row is ineligible. (The bare
  order fact "`< R^-C` and `> R^-C` cannot both hold" is trivial and proves nothing on its own.)
- **D9. `(CH): C(H) < H` for some `H`.** The child says this is the real content and is not
  proved in note 132; the child's own adversarial note and `r4-exponent-comparison` give
  `C(H) > 2H + 5`, so `(CH)` is refused. Ineligible: open join, and in fact false on the available
  bound. Without it, section 3 gives no contradiction.
- **D10. The returning-visit interval consequence `R0 <= R <= M^(1/C)`.** It is the same
  contradiction at every integer in an interval, and so needs D8, D9, and the dynamics of visits
  (note 41 section 2, note 131). Ineligible: read-only joins and external dynamics.
- **D11. The `exact_grid_example` and the `sympy` sample (join J6).** A finite worked example
  and a float/symbolic sanity check over three masses and `R = 40, 100`. Numerical evidence is a
  guess, not a proof, and is not a case of the general claim. Ineligible: numerical evidence.
- **D12. Commentary that is not an obligation.** Correction C ("clipping is not used"), the
  reading of note 132's `C(H)` slope, and the R-free remark ("no R-free constants exist"). These
  are explanatory text about the child; none is a mathematical step to check. Ineligible as
  obligations.
- **D13. Any route through A06, A15, wave-integral composition, or a cited paper.** No eligible
  row uses the fundamental theorem of calculus, a trigonometric parametrisation, an averaged
  integral, or a published theorem. A route that imported any of these would be ineligible.

## What the eligible rows give, and what they do not

- They give **Part 1 in full**: the coordinatewise grid error (R3G-01, R3G-02), the reduced
  fraction height step (R3G-03), and the entry height bound `(2B+1)Q` for every `B >= 0`
  including the zero entry and the small-`B` case (R3G-04, and the correction note).
- They give **Part 2's arithmetic**: the ceiling two-sided bounds (R3G-05), the distance
  `< R^-C` (R3G-06), the two height-part bounds and their max assembly below `R^H`
  (R3G-07 to R3G-09), and the degree `1 <= D` (R3G-10). They do **not** give the contradiction,
  which needs (H132) and `(CH)` (D8, D9).
- They give the **scalar algebra** inside Part 3: `square_difference` (R3G-11, the child's
  `square_difference` made unconditional), `product_difference` (R3G-12, the child's
  `product_difference`, proved elsewhere with no `sorry`), the pure-order `q0/2` step (R3G-13),
  the difference-of-squares identity (R3G-14), and the exponent comparison `9 + 2a <= 11`
  (R3G-15). They do **not** give the reconstruction height table or any physical error bound;
  those are D2 to D7.
- They do **not** close `r3-grid-approximation`, node `R`, or node `B`. `(CH)` is not only open
  but refused, so the grid route to `R` supplies no contradiction. The eligible rows are the
  mechanical arithmetic only, recorded so a reviewer can see exactly what is left.
- **No strict closure.** `strict_closed` is not asserted. The child stays `proved-conditional`;
  the parent `R` stays OPEN.
