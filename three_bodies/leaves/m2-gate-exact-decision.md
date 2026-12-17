# M2 gate decision for every exact input and every middle body

Node M2 of [LEAF_B.md](../../LEAF_B.md). Kind: computation. Program:
[m2-gate-exact-decision.totum.py](m2-gate-exact-decision.totum.py).

**Status: proved-conditional (adversarially re-checked: sound, table digits corrected).** The decision is exact arithmetic and the
algebra is checked for all values. The mechanics of note 107 (sections 1 and 2) are shown
since 2026-12-17 for every state in space by
[m2-note-107-gate](m2-note-107-gate.totum.py), which `note_107_mechanics` calls.

## Joins by reading, and sources

Joins no program checks:

1. **The mechanics (shown).** That (1) of note 107 excludes the
   band `y in [t, 1+h]`, and that (2) `l <= G0` holds in the band, are
   `the_gate_excludes_the_band` and `the_gap_is_at_most_G0` of
   `m2-note-107-gate`, for every state in space. Read are only its joins
   J1 (its unknowns are note 107's state, in Jacobi arrows of the centre
   frame), J2 (p = min(r_ij, r_ik) and the other named unknowns) and J3
   (modus ponens from its checked theorems).
2. **Frozen order from d > G0.** A change of order of `r_ij`, `r_ik`
   passes through `r_ij = r_ik`. That is the band at h = 1. There
   `l <= G0 < d`, against a gap of at least d on a safe prefix. This is
   note 107 section 4, by reading.
3. **The copy of the draw.** The program copies `any_start_map.draw`
   (same random calls) so it stands alone. I did not diff the rows with
   the original. The four starts of note 107 section 3 come out again
   with the same bounds, which is a check but not a proof of equality.
4. **The list of 195.** The numbers come from
   `data/any_start_longer.csv` (195 rows, read by the program).

Sources:

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` | read in full |
| `b_handover_gate.py` | read in full (not run) |
| `b_handover_gate.totum.py` | read (four polynomial steps) |
| `notes/13-j-hill.md` | not read. Nothing rests on it. |
| `LEAF_B.md` | read, node M2 only |

No outside paper. A float is used only inside `draw`, to choose the
scale of a start, as in the original. The start that comes out is exact.
Every number in the tables is exact rational arithmetic.

## 1. Statement, and what is wrong in it

Notation as in note 107, h = 1 for the decision below:
`A = m_j m_k`, `B = m_i (m_j + m_k)`, `M = m_i + m_j + m_k`,
`K = 2 W M L^2`, and
`F_h(y) = (A/y + B)^2 (A y^2 + B h^2)`.

Three points in the task text need a correction.

1. **W is not rational in general.** `W = -E`, and E contains square
   roots of pair distances. W is exact only as an algebraic number. "W
   exact from the start" holds only when every pair distance is
   rational. The program takes rational `W_low <= W <= W_high` (width
   about 2^-118). Gate and freezing are both monotone in W: K and the
   gate grow with W, and G0 falls. So if the answers at `W_low` and
   `W_high` agree, that is the exact answer for the true W. They agree
   in all 585 cases. No error term enters beyond this one outward
   rounding, as the task says.
2. **"(1) holds for some t" is a test, not a theorem about the orbit.**
   The equivalence below is about that arithmetic test only. That a
   failed test means the band can be reached is not claimed.
3. **Frozen order needs two things, not one.** The gate and `d > G0`.
   The gate alone (K above both numbers) does not freeze anything.

## 2. The arithmetic equivalence (proved)

**Lemma 1.** Let A, B > 0, h >= 1, K > 0. The following are equivalent.

* (a) There is `t` in (0, 1) with `K > F_h(t)` and `K > F_h(1+h)`.
* (b) `K > F_h(1)` and `K > F_h(1+h)`.

And for any such t, `K > F_h(y)` on all of `[t, 1+h]`.

*Proof.*

* Let `f(y) = (A + B y)^2 (A y^2 + B h^2)`, so `F_h = f / y^2`. Then
  `y^3 F_h' = y f' - 2 f = 2AB (A + B y)(y^3 - h^2)`. This identity is
  checked for all values by
  `the_ratio_polynomial_has_the_derivative_of_note_107`.
  So `F_h' < 0` for `y^3 < h^2` and `F_h' > 0` for `y^3 > h^2`.
  Since `h >= 1`, we have `h^(2/3) >= 1`, so `F_h` strictly decreases on
  `(0, 1]` and has no interior maximum: `F_h` is decreasing and then
  increasing on `(0, infinity)`. (The turn is at `h^(2/3)`.)
* On `[t, 1+h]` such a function is at most `max(F_h(t), F_h(1+h))`.
  That gives the last sentence of the lemma, and (a) implies the
  statement about the whole interval.
* (a) => (b). `K > F_h(1+h)` is in both. For t < 1, the strict
  decrease gives `F_h(t) > F_h(1)`. The program checks this directly,
  for all A, B, t, h with h >= 1, in
  `below_one_the_ratio_polynomial_exceeds_its_value_at_one`.
  So `K > F_h(t) > F_h(1)`.
* (b) => (a). `F_h` is continuous and `K > F_h(1)`, so some t < 1,
  close to 1, has `K > F_h(t)`. Take that t. `K > F_h(1+h)` is given. []

(The step "decreasing on (0,1]" is used through the checked sign of the
derivative. The final mean-value step from sign to monotone is
elementary calculus, by hand. It is not a `sorry`: it is standard and
nothing in the program depends on it for the 195.)

**At h = 1** the two numbers are `F_1(1) = (A+B)^3` and
`F_1(2) = (A/2 + B)^2 (4A + B)`. Checked for all A, B in
`at_h_equal_one_the_two_ends_are_the_closed_forms_of_the_task`.
So **the gate holds iff `K > max((A+B)^3, (A/2+B)^2 (4A+B))`.** This is
the task's statement, proved. The same holds for `h > 1` with
`F_h(1)` and `F_h(1+h)`.

**Corollaries, all checked for every value.**

* If (1) holds at t then `1 - B^2 D / K > 0`, `D = B + A t^2`. Reason:
  `(A/t + B)^2 > B^2`, so `K > F(t) >= B^2 D`. See
  `a_gate_at_t_makes_the_gap_denominator_positive`.
  So `G0` is well defined whenever the gate holds.
* `G0 = A / (W (1 - B^2 D / K))`, and the quadratic step behind (2) is
  an exact identity, in
  `the_gap_bound_is_the_minimum_of_a_quadratic_in_y`.
  `W (1 - B^2 D/K) = W - B^2 D/(2 M L^2)` is checked too.
* `G0` rises with t (D rises with t). So the best choice of t is as
  small as the gate allows. The feasible set is an open interval
  `(t_min, 1)`, where `t_min` is the root in (0,1) of `F_1(t) = K`. It
  exists, since `F_1 -> infinity` at 0 and `F_1(1) < K`.
* Hence: **order frozen at floor d iff the gate holds and
  `d > G0(t_min)`.** Strictness: the feasible set is open and G0 is
  continuous, so some feasible t has `G0(t) < d` exactly when
  `G0(t_min) < d`. (This is the freezing criterion. It also needs the
  mechanics join 1 and join 2 above.)
* If `L = 0` then `K = 0` and the gate fails. A one-dimensional start
  is always 'neither'. None of the 195 is one-dimensional.

## 3. The decision program

For each start number in the table of the 195 and each `i`:

1. Draw the exact rows. Get `W_low`, `W_high` and exact `L^2`.
2. For `W` in both: compute `K`, `top = max((A+B)^3, (A/2+B)^2 (4A+B))`.
   If `K <= top` the class is **neither**.
3. Else bisect `F_1(t) = K` to 2^-100 on `(0, 1)`. Take `t_high`
   (feasible) and `t_low` (not). `G0(t_high)` bounds `G0(t_min)` from
   above, and `G0(t_low)` from below. G0 and the denominator stay
   positive at `t_low`, since D only shrinks.
4. Class **frozen** if `G0(t_high) < d`. Class **gate** if
   `G0(t_low) >= d`. Otherwise 'open' (it did not happen).
5. `eta = 1 - (A+B)^2 C / K` at `t_high`, `z = min(t, M/(2 m_i))`.

d is the floor 1/1000 of the study (note 107 section 4).

## 4. Result on the 195 starts (exact)

Checked by theorems in the program, all passing:

* All 585 cases (195 starts, 3 choices of i) are decided. The answers
  at `W_low` and `W_high` agree each time.
* **Order frozen: 0 cases.** At d = 1/1000 no start and no i has
  `d > G0`. The smallest `G0` over the gate cases is 0.0283 (draw 1320,
  i = 0). That is 28 times the floor. So the freezing route, and with it
  the reduction `m2-frozen-reduces-to-M1`, applies to none of the 195.
* **Gate proven (not frozen): 26 cases on 12 starts.**
* **Neither: 559 cases.** Of the 195 starts, 183 have 'neither' for all
  three i. These are the open core of M2 for the method of note 107.
* **eta > 0 in all 26 gate cases.** So on every visit to the band the
  jk pair has `E_jk < -eta W`: a bound pair, as note 107 says.
* **Note 107 section 3 is found again.** Draws 101 (i=1), 551 (i=2),
  1059 (i=0), 1561 (i=1): `eta` and `G0` meet the table's bounds.
* **Heaviest i is not necessary.** Of the 26 gate cases, i is the
  heaviest in 12, the middle mass in 7, the lightest in 7. Note 107 had
  only the heaviest.

By start (G = gate, N = neither; columns i = 0, 1, 2):

| Start | Dim | i=0 | i=1 | i=2 |
| --- | --- | --- | --- | --- |
| 101 | 3 | N | G | N |
| 314 | 3 | G | G | G |
| 341 | 2 | G | G | G |
| 376 | 2 | G | G | G |
| 551 | 3 | N | N | G |
| 1059 | 3 | G | N | N |
| 1102 | 3 | G | G | G |
| 1320 | 3 | G | N | N |
| 1544 | 3 | G | G | G |
| 1561 | 2 | N | G | N |
| 1947 | 3 | G | G | G |
| 1987 | 2 | G | G | G |

The other 183 starts are N, N, N. The program prints all 195 rows with
the ratio `K / top` (`@main`). A ratio above 1 is the gate.

The 26 gate cases, rounded (ratio `K/top`, eta, upper bound of G0; the
program has the exact fractions):

| Start | i | mass rank (0 = heaviest) | K/top | eta | G0 below |
| --- | --- | --- | --- | --- | --- |
| 101 | 1 | 0 | 1.014 | 0.0728 | 0.6535 |
| 314 | 0 | 2 | 1.150 | 0.6033 | 1.1900 |
| 314 | 1 | 1 | 1.123 | 0.3137 | 0.3455 |
| 314 | 2 | 0 | 1.277 | 0.2694 | 0.1302 |
| 341 | 0 | 1 | 1.077 | 0.4816 | 0.6807 |
| 341 | 1 | 2 | 1.077 | 0.4816 | 0.6807 |
| 341 | 2 | 0 | 1.249 | 0.3731 | 0.3152 |
| 376 | 0 | 1 | 1.183 | 0.5129 | 0.1285 |
| 376 | 1 | 0 | 1.297 | 0.4478 | 0.0797 |
| 376 | 2 | 2 | 1.175 | 0.5345 | 0.1446 |
| 551 | 2 | 0 | 1.009 | 0.0945 | 0.4831 |
| 1059 | 0 | 0 | 1.027 | 0.0117 | 0.1567 |
| 1102 | 0 | 1 | 1.209 | 0.4524 | 0.6230 |
| 1102 | 1 | 2 | 1.234 | 0.6273 | 1.4583 |
| 1102 | 2 | 0 | 1.445 | 0.3851 | 0.2251 |
| 1320 | 0 | 0 | 1.225 | 0.1880 | 0.0283 |
| 1544 | 0 | 2 | 1.044 | 0.5067 | 1.1081 |
| 1544 | 1 | 0 | 1.298 | 0.3090 | 0.2356 |
| 1544 | 2 | 1 | 1.028 | 0.4219 | 0.7624 |
| 1561 | 1 | 0 | 1.018 | 0.0353 | 0.1806 |
| 1947 | 0 | 2 | 1.086 | 0.5197 | 0.5316 |
| 1947 | 1 | 1 | 1.081 | 0.4652 | 0.4112 |
| 1947 | 2 | 0 | 1.315 | 0.3578 | 0.1578 |
| 1987 | 0 | 1 | 1.230 | 0.4932 | 0.1970 |
| 1987 | 1 | 0 | 1.275 | 0.4706 | 0.1659 |
| 1987 | 2 | 2 | 1.194 | 0.5549 | 0.2822 |

The digits in this table were first taken from a scratch run. In review
each cell was re-computed from the program's own output. Two cells were
off and are corrected (draw 101 G0 0.6536 -> 0.6535, draw 1987 i=2 eta
0.5545 -> 0.5549). Digits are rounded to the places shown, not outward;
the program has the exact fractions. The counts and class of every cell
are proved by the program.

## 5. What this does and does not give M2

* **Order frozen** (M2 vacuous, reduces to M1): proved for none of the
  195 at d = 1/1000. For d above 0.0283 draw 1320 would freeze at
  i = 0, but d is fixed by the problem.
* **Gate holds** (a change of the nearest pair needs an interval with
  jk bound): 12 starts, 26 cases. This is the input of
  `m2-band-transfer`. The conclusion `E_jk < -eta W` is only
  instantaneous, as note 107 says. It does not say jk stays bound
  after leaving the band.
* **Neither**: 183 starts, for the method of note 107 at h = 1. This
  is the genuinely open core. It says only that the test fails, not
  that a change of pair occurs. I did not run the test with h > 1.

## 6. Remaining smaller statements

1. **`note_107_mechanics`**: done 2026-12-17, by `m2-note-107-gate`
   (note 107 sections 1 and 2 for every state in space).
2. **`m2-band-transfer`** (named in the program as the other `sorry`,
   `what_is_left_after_the_gate_is_not_shown_here`): carry the margin
   across a change of pair through a jk-bound interval, for the 12
   starts.
3. **The 183 'neither' starts**: a gate with a different energy
   test, or another way to rule out changes of pair. Nothing here
   proves or refutes that changes occur for them.
4. **Equality of the copied draw** with `any_start_map.draw` on all 195
   (join 3). A one-line test in the original, left for later.

Checks run: `uv run totum` on the program passes with exit 0.
`--sorries` lists the two `sorry` theorems above. I did not run the
full test suite or ruff, as told. I did not run `--sorries` on
`general_theorem.totum.py`.
