# r3: is the order-ten top pole on U_b outside the span of the lower terms?

Program: [r3-k9-uc-ub-order-ten-pole-not-in-span.chem.py](r3-k9-uc-ub-order-ten-pole-not-in-span.chem.py)
(12 theorems, 4 asserts. Four named `sorry`s. `uv run chemlean` and `--sorries` run on this file only.)

**Status: reduced.** The algebra is proved. The claim that the pole is an obstruction is
not. It splits into four precise gaps (section 4). One of them, the two `b = 1, d = 1` rows
at Delta = 10, may turn the answer to "no" and has not been computed.

## Joins made by reading (no program checks them) and sources

* **J1.** Note 187 sec 4 and note 129 sec 5 (read). The contradiction is a comparison of
  the top pole at u = +-i between one function with a fixed nonzero scalar and a span of
  functions whose poles there are lower. The "span of all lower pole terms and constants"
  is the S of the task.
* **J2.** Leaf `r2-g6b-ub-seventh-pole-nonvanishing` (read in full): budget Delta, rules
  V1 to V5, the function F10 = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9), and
  Q10+- = -4 n^4 N1 on U_b. Its joins stay open: J3 (Legendre drop, checked only for
  p <= 23), J4 (phase of A, C), J5 (the order-ten row has the shape (4) of note 129 with
  P_4 for P_2; nobody computed it in the series).
* **J3 (new, by hand, a guess).** Each bracket (a mean quadrupole b, an f B bracket x, an
  outer derivative d) adds at most 2 to a row's pole order at the simple zero of R. Only
  the bracket-free case rests on a reading (leaf sec 4 item 2). This is the sorry
  `pole_estimate_for_rows_with_brackets`.
* **J4.** Rule V4 (outer bracket rule). Open. Leaf `r3-k9-uc-ub-v4-outer-bracket-rule`
  proves it only inside a tree model that is itself a sorry.
* **J5.** The pole order of a bracket-free row (r, L = p+m) is r + 2m. By hand, from the
  weight count G_sigma^p R^(-2p) times a form of degree m over R^(2m+r).

Sources read: the three notes and leaf above (as read by me in this session: notes 129 sec
4, 5 and 187 sec 4 in full; the seventh-pole leaf in full; leaf `r3-k5-tie-ub-excluded-...`
sec 1 to 4). Quoted only, nothing rests on them: notes 74, 127, 130, 186. No float run.

## 1. What "not in S" means

The equation of note 187 sec 4 is a function identity in the chart variable u: a sum of
row functions, with unknown scalars C_+, C_- on some and fixed scalars (D, M_(p+4)) on
others, equals a constant. A pole at u = +-i of order k can be matched only by terms
that have a pole of order at least k there. So "F10 is not in S" is the statement:

> (P) On U_b, the R^-9 coefficient of F10 is nonzero, and every other term of the equation
> (all unknown-scalar rows, all fixed rows, arc variations, the other branch) has pole
> order at most 8 at u = +-i.

If (P) holds, comparing the R^-9 coefficient gives c = 0 with c = -105 N1 n^4, which is
false on U_b. So (P) is a pole-order statement, not a linear-algebra one. It splits into
two parts. The first is proved. The second is not.

## 2. Part one: the coefficient is nonzero, with an explicit bound (proved)

On U_b, l^2 = n^2 and N2 = 0, so A = C = N1/2 and l = +-n. A direct sympy check, and the
leaf program, give

    A F10(u) + C F10(-u) = (N1/64) [ (9 - 90 n^2 + 105 n^4) R^-5
                                      + 1680 n^4 (R-1)(R-2)^2 R^-9 ].

At R = 0 the factor (R-1)(R-2)^2 is -4, so the R^-9 coefficient is 1680 (-4)/64 = -105
times N1 n^4 (`top_coefficient_of_f10_on_u_b`). The pole pair in the normalisation of the
earlier leaf is Q10+ = Q10- = -4 n^4 N1. Both are nonzero together. Proved in chemlean:

* `u_b_has_n_squared_at_most_one_half`: n^2 + l^2 <= 1 and l^2 = n^2 give n^2 <= 1/2, so
  N1^2 = 1 - n^2 >= 1/2.
* `q10_on_u_b_is_at_least_two_root_two_n_to_the_fourth`: (4 n^4 N1)^2 = 16 n^8 N1^2
  >= 8 n^8. So

      4 n^4 |N1| = 4 n^4 sqrt(1 - n^2) >= 2 sqrt(2) n^4          (n^2 <= 1/2).

  This is the bound asked for. It holds on all of U_b, with no hypothesis on |nl|.
* `q10_on_u_b_beats_the_general_bound`: on U_b, |nl| = n^2, so |nl| >= mu gives n^4 >= mu^2
  and |Q10+-| >= 2 sqrt(2) mu^2. The general bound min(mu^2/2, 3 mu^3/2) of the earlier
  leaf is far weaker there (both squares are checked: 8 mu^4 >= mu^4/4 and
  8 mu^4 >= 9 mu^6/4 for mu <= 1/2). The general bound is for the region around U_b, where
  N2 and x can be nonzero. For exact U_b the sharper bound is the one to use.
* `top_pole_cannot_be_matched_by_lower_pole_terms`: the coefficient comparison itself.

The task said "|nl| >= mu yields a contradiction". That is true only after (P): with (P)
the contradiction needs only c != 0, and c != 0 holds for any mu > 0.

## 3. Part two: the pole orders of everything else (reduced, not proved)

A finite enumeration (the budget and rules V1 to V5 of the seventh-pole leaf, a = 0,
Delta from 5 to 10) lists every surviving row. Using J5, which gives r + 2m, with no
brackets (b = x = d = 0):

* The single tide (r = 1, L = p+4) has pole 9. It is the **only** bracket-free row at
  Delta <= 10 with pole >= 9 (assert in the program).
* Every other bracket-free row, unknown or fixed, has pole at most 7.
  So with no brackets, (P) holds. This matches the weight count of the earlier leaf (4, 7
  and 5 for r = 4, r = 3 with L = p+2, r = 5).

With J3 (each of b, x, d adds 2), three rows reach 9, all at Delta = 10:

    (r, b, L-p, k, loss, x, d)   = (1, 0, 4, 0, 0, 0, 0)    the single tide, fixed scalar
                                   (1, 1, 2, 0, 0, 0, 1)    order-six tide, one b, one d
                                   (1, 1, 2, 1, 0, 0, 1)    same, k = 1

The last two are fixed-scalar rows (D, M_2), so they are not in the unknown span. They
can cancel F10's pole only by coincidence of coefficients, and nobody has computed them.
They are the real risk. If they have a pole of order 9 with a coefficient that is not
proportional to N1 n^4 on U_b, (P) holds with a changed constant. If the total R^-9
coefficient vanishes on U_b, order ten gives nothing and the obstruction is lost. This
is the first thing to compute.

Two more items sit outside the enumeration: rows with a > 0 (not enumerated here), and
arc variations of lower rows (gap G2 of the order-seven leaf, a hand proof resting on its
join 6).

## 4. What is left, as four precise statements

1. **`pole_estimate_for_rows_with_brackets` (J3).** For every surviving row with brackets,
   pole order <= r + 2m + 2(b + x + d). By hand, a guess. Without it the enumeration of
   section 3 covers only bracket-free rows.
2. **`two_b_one_d_one_rows_do_not_cancel_f10`.** For the rows (1,1,2,k,0,0,1) with k = 0, 1:
   compute the R^-9 coefficient of their sum with F10 on the apsidal orbit through a U_b
   point. It must be nonzero. This needs the time integral Phi of the order-seven leaf
   (3.1), which may carry log or arctan terms. Not computed. A zero here makes the
   lemma false.
3. **`a_positive_rows_and_arc_variations_add_no_order_nine_pole`.** Rows with a > 0 at
   Delta <= 10 have pole order <= 8; arc variations of lower rows add no order-9 pole.
4. **`order_ten_row_enters_as_note_129_four_and_v4`.** V4 and J5 hold, and the fixed
   scalar M_(p+4) = alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2) mod p enters like D
   (the scalar is nonzero for alpha != gamma, proved in the earlier leaf).

`order_ten_top_pole_not_in_span` composes the four gaps with the proved coefficient. It
waits on all four.

## 5. Answer to "is it an obstruction?"

Not shown, and not refuted. On U_b the order-ten top coefficient is nonzero, with
|Q10+-| = 4 n^4 |N1| >= 2 sqrt(2) n^4, and no bracket-free row can cancel it (proved
as a finite enumeration, given J5). Whether the b = 1, d = 1 rows or an a > 0 row do is
open, and item 2 of section 4 could go either way. So the statement as asked, "the top
pole is not in S", is the corrected form (P) with gaps 1 to 4. The "unknown-scalar span"
is clean: no unknown-scalar row reaches pole 9. The danger is the fixed rows, not the
unknown ones.

What I ran: `uv run chemlean` and `--sorries` on the program only. I did not run the test
suite, ruff, or `--sorries` on `general_theorem.chem.py`. No other file was edited.
