# r3: U_b is outside note 187, and the strip needs order ten

Program: [r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.chem.py](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.chem.py)
(10 theorems, one `sorry`; `uv run chemlean` and `--sorries` run on this file only).

**Status: part (a) proved. Part (b) reduced.** The order-ten pole is *not* shown to be an
obstruction. The weakest exclusion that 187 needs is stated in section 4.

## Joins made by reading (no program checks them)

* **J1.** The hypotheses of 187 and its order-six pole condition: note 187 sec 1 and 4 (read).
  They give P+- = N1 x +- N2 y with x = n^2 - l^2, y = 2nl, and weights A = (N1 - i N2)/2,
  C = (N1 + i N2)/2. The phase convention of A, C is join J4 of the seventh-pole leaf. Not checked.
* **J2.** N, P are orthonormal and k is a unit vector with k.N = n, k.P = l. So
  N1^2 + N2^2 = 1 - n^2 and n^2 + l^2 <= 1. Elementary, but read from 186 and 187, not re-derived.
* **J3.** U_b = {n^2 = l^2, N2 = 0}, from leaf r2-g6b-ub-seventh-pole-nonvanishing (read).
* **J4.** Q10+- is the R^-9 pole pair of the order-ten single tide, with P_2 of note 129 (4)
  replaced by P_4. That is J5 of the seventh-pole leaf: nobody has computed the row in the series.
* **J5.** Rule V4: leaf r3-k9-uc-ub-v4-outer-bracket-rule proves V4 only inside a tree model of
  note 129 sec 2 (join M1 there, a sorry). So V4 is still open.

Sources. Read: note 187 (the parts I cite: sec 1, 2, 4, 5; a grep shows it never names Q7 or U_b),
leaves r2-g6b-ub-seventh-pole-nonvanishing and r2-g6b-order-seven-row, ROUND2.md, LEAF_B.md
section H, note 129 sec 3 through the first leaf. Quoted only: notes 74, 127, 186 (the
reductions of 186 are used through 187 and the leaves). Nothing rests on the quoted ones. No
float run.

## 1. What 187 asserts

187 sec 1: assume fixed positive lower bounds on |nl| and |n^2 - l^2|. Under these, sec 4
proves the order-six contradiction. The fixed function
[A (n(1-u^2)+2lu)^2 + C (n(1-u^2)-2lu)^2] / R^5 needs its R^-5 pole at u = +i and u = -i not to
vanish, and the two vanishing conditions are

    P+ = (n+il)^2 A + (n-il)^2 C = N1 x + N2 y,    P- = (n-il)^2 A + (n+il)^2 C = N1 x - N2 y.

The determinant of the pair is 8i nl(n^2 - l^2), and 187 says it is nonzero **by hypothesis**.
Note 187 never uses a seventh pole Q7, never mentions U_b, and says at the end of its sec 1 (note 187 line 47 to 48) that it
does not control launches with |nl| -> 0. The statement "Q7 is nonzero" belongs to the
treatment of U_b in h77, not to 187.

## 2. Part (a): U_b lies outside the hypotheses (proved)

On U_b, x = n^2 - l^2 = 0. So |x| >= m_x > 0 fails for every m_x
(`u_b_has_x_equal_zero_so_it_fails_the_hypothesis_of_187`). Hence a launch on U_b is not in the
family of 187, and the refutation of the Q7 claim (Round 2: the order-seven row is empty at
a = 0, so Q7 = 0 on all of U_b) does not touch any step of 187.

Stronger, and also proved: the hypothesis on x is exactly what is needed. The pair vanishes
only on U_b.

* `p_pair_is_the_two_products`: P+ = P- = 0 iff N1 x = 0 and N2 y = 0.
* `zero_set_of_p_pair_is_exactly_u_b_when_nl_is_nonzero`: if y != 0 and N1^2 + N2^2 > 0
  (true, since N1^2 + N2^2 >= l^2 > 0), then N2 = 0, then N1 != 0, then x = 0. So
  {P+ = P- = 0, nl != 0} = U_b (with nl != 0).

**Explicit constant (proved, with J1, J2).**
Take |x| >= m and |y| >= m (y = 2nl, so m = min(m_x, 2 m_y)). Then
y^2 = 4 n^2 l^2 <= 4 l^2 <= 4 (N1^2 + N2^2), so N1^2 + N2^2 >= m^2/4, and

    P+^2 + P-^2 = 2 [(N1 x)^2 + (N2 y)^2] >= 2 m^2 (N1^2 + N2^2) >= m^4/2,

so **max(|P+|, |P-|) >= m^2/2** (`order_six_pole_pair_has_an_explicit_lower_bound_under_187`,
`pair_square_sum_is_twice_the_sum_of_squares`). Order six alone, with no Q7, no order ten,
gives the quantitative lower bound on the whole family of 187.

**What the Round 2 refutation damaged.** Only this claim: that a bound
max(|P+|, |P-|, |Q7|) >= c(mu) holds on a closed region that reaches U_b. With Q7 = 0 there
it reduces to max|P+-| >= c, which is false at the witness n = l = 3/5, N = (4/5, 0, 3/5)
(`a_point_of_u_b_with_nl_equal_nine_over_twenty_five` in the seventh-pole leaf).

## 3. The strip [mu', mu) (reduction)

For any fixed mu' > 0 the strip {|x| >= mu'} is **inside** the family of 187 with m_x = mu'.
So for each fixed mu' the order-six bound of section 2 holds there, with m = min(mu', m_y),
and order ten is not needed at all.

What the strip cannot give is a constant that stays positive as mu' -> 0. On N2 = 0 we have
P+ = P- = N1 x, so max|P+-|^2 = N1^2 x^2 <= x^2
(`strip_bound_degrades_linearly_as_x_tends_to_zero`). Any bound from order six tends to zero
with |x|. So the order-six route covers every fixed strip and no neighbourhood of U_b with
uniform constants. A uniform statement down to and on U_b needs a pole of another order.

## 4. Part (b): order ten

**Proved (algebra, with J1, J2, J4).** Take only |nl| >= t > 0. This hypothesis includes U_b
and the whole strip. Then (`p_or_order_ten_pair_is_large_on_nl_at_least_t`, `l_squared_is_at_least_t_squared`):
if max|P+-| < t^2/2 then max|Q10+-| >= 3 t^3/2; so

    max(|P+|, |P-|, |Q10+|, |Q10-|) >= min(t^2/2, 3 t^3/2),

and on U_b, Q10+ = Q10- = -4 n^4 N1 != 0 (`order_ten_pole_pair_on_u_b`), with n^2 >= t. This
re-proves the bound of the seventh-pole leaf with each step in chemlean. The constant depends
only on t.

**Not shown: that Q10 is an obstruction.** This is the sorry
`order_ten_row_is_an_obstruction_near_u_b`. A nonzero Q10 gives a contradiction only if no
lower term of the series can cancel the R^-9 pole. That needs:

1. Rule V4 (outer bracket rule) for the order-ten Legendre row with P_4. Open (J5). The row
   uses the same V4 as the order-seven emptiness claim, and V4 itself rests on a tree model.
2. The fixed b = 1 rows at Delta = 9 and 10 either contradict or have pole order <= 8.
3. Rows with unknown scalars at Delta <= 10 have pole order <= 8 (weight count in the leaf).
4. Arc variations of lower rows add no order-nine pole.
5. J4: that the row is the P_4 version of 129 (4).

I did not prove any of 1 to 5 here. So I cannot say order ten gives a genuine pole obstruction.
Also the order-ten contradiction would only apply on an arc that stays in the region where the
reductions of 129 hold (a = 0 style rows); the exact U_b arc has E = O = 0, so the order-seven
t-reading gives nothing there either.

**The weakest explicit exclusion 187 needs.** None beyond its own hypotheses:

    |x| = |n^2 - l^2| >= m_x > 0   and   |nl| >= m_y > 0,

with constants m_x, m_y fixed in advance (187's threshold is ineffective anyway). A launch with
x = 0, or a sequence of launches with x -> 0, is outside it. If h77 or the general theorem
must also handle such launches, they are a separate case that waits on the sorry above.

## 5. Corrected statements

* (a) **True and proved.** U_b is disjoint from the hypotheses of 187; 187 does not use Q7;
  on 187's family max(|P+|, |P-|) >= min(m_x, 2 m_y)^2 / 2.
* (b1) **True and proved.** For every fixed mu' > 0 the strip {|x| >= mu'} is inside 187.
* (b2) **True, algebra only.** max(|P+-|, |Q10+-|) >= min(t^2/2, 3t^3/2) on {|nl| >= t}.
* (b3) **Open.** "Q10 is a pole obstruction on a neighbourhood of U_b with uniform constants",
  which needs V4 and items 2 to 5 of section 4. Do not cite it as proved.

## 6. Checks run

`uv run chemlean three_bodies/leaves/r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.chem.py`
reports: not finished (10 theorems; 1 resting on the sorry). `--sorries` lists exactly
`order_ten_row_is_an_obstruction_near_u_b`. I did not run `--sorries` on
`general_theorem.chem.py`, the test suite or ruff. No other file was edited.
