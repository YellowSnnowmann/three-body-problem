# h4-k9-uc: the order-seven rows and their sequential vanishing on U_b

Leaf `h4-k9-uc-order-seven-sequential-vanishing` (serves k9-uc, the U_b obligation; consumed
by note 129's apsidal identity `J = 0` and H772/H773).
Program: [h4-k9-uc-order-seven-sequential-vanishing.chem.py](h4-k9-uc-order-seven-sequential-vanishing.chem.py).
`uv run chemlean` prints `not finished (16 theorems; resting 4 on sorry, 6 on assumptions)`;
`--sorries` lists exactly three steps, named in section 6.

Status: **proved-conditional.** This pass resolves the previous pass's crux, the sign of
`O7`'s `x^{-5}` unit on `U_b`, by stating one reflection with all its factors. The previous
pass computed the relative factor of the `sigma=-1` branch as `(wbar/w)^{2m}(-1)^k`, dropping
the `(-1)^{-q}` from reflecting the pole. Taken literally that rule makes the order-six
sibling row ADD and survive on `U_b`, contradicting that order six DIES; the sign was in
effect calibrated to the sibling rows. Restoring `(-1)^{-q}` gives, for a plain row with an
even `Y3` numerator (or the integral `O7`), `R`-power `k` and pole order `q`, the relative
factor `(-1)^{-k}(-1)^{-q}(wbar/w)^{2m} =
(-1)^{k+q}(wbar/w)^{2m}`, so the collision unit is `A w^2 + C s wbar^2` with `s = (-1)^{k+q}`.
Order six `(5,5)` gives `s = +1` (ADD); `Q10` `(9,9)` is read to ADD (J5); `O7` `(6,5)`
gives `s = -1` (SUBTRACT), so its `x^{-5}` unit on `U_b` is
`A w^2 - C wbar^2 = 2 i N1 n l != 0`. So `O7` **survives** on `U_b` and forces
`s_O7 = 0`, then `R7c` forces `c7/p = 0`. The count
`e - m = T` (`h4-k5-tie-division-count-rederivation`) gives the same sign as a
**corroboration** (`(-1)^{k+q} = (-1)^{e+m} = (-1)^T`, with `T = 1` for `O7`), but the sign
used here rests on the direct reflection, not on the count. The lemma holds given the three
reads `C1`, `C3`, `R`; it is not strictly closed. `strict_closed = false`.

## 1. The claim

Fix the series of note 129 [read], on the apsidal family of note 187 section 2 [read]. Let
`j >= 0` and `N(j) = 2p + 6 + 3j`. At the collision point `u = +i` (a simple zero of
`R = 1 + u^2`), consider the coefficient of `p^(j+1)` in the expansion of `J` at `t`-degree
`l(N(j) + 4)`, written as the sum of the rows that live at that degree and that power,

    E := s_O7 * Phi_O7  +  (c7/p) * Phi_R7c  +  a_1 * Phi_A1   (= const(t) mod t^(kappa+1)).

Claim: at a selected prime `p` outside the finite bad set `B(A)`, the `x^{-5}` coefficient of
`E` forces `s_O7 = 0 mod p`, and then its `x^{-4}` coefficient forces `c7/p = 0 mod p`.

The live rows at `Delta = 7`, `a = 0` are (program section 1, J5 sec 5-7 [read])

* **O7**, the octupole row `(r, b, L-p, k, loss, x, d) = (2, 1, -1, 1, 0, 0, 0)`, pole 5;
* **R7c**, the even row `(2, 0, 0, 0, 1, 0, 0)`, pole 4, unit `a N1 / 4`;
* **A_1**, the `a > 0` row `(2, 0, -1, 1, 0, 0, 0)`, pole 0.

Since the pole orders are `5 > 4 > 0`, the `x^{-5}` layer sees `O7` alone and the `x^{-4}`
layer sees `R7c` alone. So the forcing is not a question of the linear independence of
`Phi_O7` and `Phi_R7c` as functions of `T` (they are independent anyway, having distinct pole
orders 5 and 4 at `u = +i`): it is exactly whether `O7`'s `x^{-5}` **unit is nonzero on
`U_b`**. That single number is the crux, and this pass fixes it.

## 2. Level, census, pole orders (program: sections 1, 4; read C3)

* **Level.** `N(j) + 4 = N(j+1) + 1`: the top `t`-degree `l(N(j)+4)` is one order above the
  index-`(j+1)` leading equation. (r3-k9-uc-ub-order-ten-row-J5 sec 3.2, [read].)
* **Census (C3, read).** The cost `Delta0 = 2(L-p) + 2r + 3b + 5a + 3 loss + d + e` gives
  exactly the three rows above at `Delta0 = 7`, and nothing at `Delta0 = 4`. The layer
  `x = 1` would need `Delta0 = 4`, so `a = 0` kills it. The rules V0, V1, V2, V4, V5, the
  octupole rule and note 130's `a > 0` list are read from notes 129 sec 3, 130 sec 1 and
  J5 sec 5.1, 7.
* **Pole orders.** `R = (u-i)(u+i)`. `O7` is a Duhamel integral whose integrand has pole 6,
  so its integral has pole **5** (J5 sec 7); `R7c` is `B0(R^{-2}) = -4 a u R^{-4}`, pole
  **4**; `A_1 = 1/G_sigma` with `G_sigma(i) != 0`, pole **0**.

The two unknowns are the row scalars `s_O7` and `c7/p`; each row's contribution is linear in
its scalar, so a pole layer that carries only that row kills only that scalar.

## 3. The chart, the weights, and the units on U_b (program: sections 1, 3)

Write `w = n + i l`, `wbar = n - i l`, `Y3(u) = n(1-u^2) + 2 l u`, `R = 1+u^2`. At `u = +i`,
`Y3(i) = 2 w`; at `u = -i`, `Y3(-i) = 2 wbar`. The weights are `A = N.g_+`, `C = N.g_-`, with
`A = (N1 - i N2)/2`, `C = (N1 + i N2)/2` (h77 join 3, phase convention; the same convention
behind r2-g6b-phase-convention-N1-N2 [read]).

On `U_b`, `N2 = 0`, so `A = C = N1/2` and the branch scalar ratio `q = kappa_-/kappa_+ = 1`
(program `on_u_b_the_two_weights_are_equal`). Also `n^2 = l^2`, so

    w^2 = n^2 - l^2 + 2 i n l = 2 i n l,        wbar^2 = -2 i n l = -w^2.

Hence the two branch combinations are

    A w^2 + C wbar^2 = (N1/2)(w^2 + wbar^2) = 0          (the row DIES on U_b);
    A w^2 - C wbar^2 = (N1/2)(w^2 - wbar^2) = 2 i N1 n l != 0   (the row SURVIVES).

`N1 != 0` (the adjoined squared projection `N1^2 + N2^2 = 1 - n^2 >= l^2 = n^2 > 0`) and
`n l != 0` on `U_b` (`|nl| >= mu`). So the two combinations are `0` and a nonzero number.
Which one a row takes is decided by the relative sign of its two branches.

## 4. The branch sign: one reflection, with all its factors (program: sections 2, 3)

The previous pass framed the crux as a **tension** between two conventions:

* **rule S** — the relative branch factor is the geometric `(-1)^{k+q}`, `k` the `R`-power
  and `q` the pole order;
* **the real-time convention** — the relative factor is `(-1)^{e+m}`, `e` divisions and `m`
  real-time derivatives, "fixed" by the pair-factor law `1 + q(-1)^{e+m}`.

It then claimed these differ at `O7` (giving SUBTRACT versus ADD). They do **not** differ,
but rule S is only right when every factor is kept.

**(a) The reflection, with the dropped factor.** The `sigma=-1` term is the row profile at
parameter `z = -u` (note 187 sec 2 [read]; the join R of section 6). For the **integral**
row the pole at `u = +i` is transported from the opposite collision point `z = -i`. Three
factors multiply:

* the **pole coordinate**: `(z+i)^{-q}` at `z = -u` is `(-(u-i))^{-q} = (-1)^{-q}(u-i)^{-q}`;
* the **`R`-power**: `R(z)^{-k} = ((z-i)(z+i))^{-k}`; the local factor at `z = -i` is
  `(-2i)^{-k}`, against `(2i)^{-k}` at `z = +i`, a ratio `(-1)^{-k}`;
* the **numerator**: `f(z) = Y3(z)^{2m}`, with `f(-i)/f(i) = (wbar/w)^{2m}`.

So the relative factor is

    (-1)^{-k} (-1)^{-q} (wbar/w)^{2m} = (-1)^{k+q} (wbar/w)^{2m},

and the collision unit is `A w^2 + C s wbar^2` with `s = (-1)^{k+q}` (the common
`w^{2m}(2i)^{-k}` factored out and absorbed into `w^2`).

**(b) Plain and integral rows.** For a **plain** row `f(u)/R^k`, `R` is even, so
`R(-u) = R(u)` carries no transport sign; the numerator alone gives `(wbar/w)^{2m}`, and
`k = q` makes `(-1)^{k+q} = +1`, so `s = +1`. Order six `(5,5)`, with numerator `Y3^2`
(`m = 1`), is plain: its unit is `A w^2 + C wbar^2`, and its fixed function
`[A Y3(u)^2 + C Y3(-u)^2]/R^5` (note 187 sec 4 [read]) is exactly this, and it dies on
`U_b`. `Q10` `(9,9)` is plain and read to ADD (J5 sec 5.1). The integral row `O7` has
`k = 6`, and the integral lowers the pole to `q = 5`, so
`s = (-1)^{11} = -1`: its unit is `A w^2 - C wbar^2 = 2 i N1 n l != 0` on `U_b`. The
explicit factors are `(-1)^{-6} = +1` and `(-1)^{-5} = -1`; the `(-1)^{-q}` is exactly the
factor the previous pass dropped, and keeping it turns order six (ADD) and `O7` (SUBTRACT)
out of **one** rule instead of calibrating the sign to the sibling rows.

**(c) The count agrees (corroboration, read NF).** The corpus's sharpened invariant
(`h4-k5-tie-division-count-rederivation` sec 4-5 [read]) is `e - m = T`, the number of
static-tide brackets: `e = J` total brackets, `m = J - T` the `fB` brackets. Since
`e + m = (e - m) + 2m`, `(-1)^{e+m} = (-1)^T`. For the shapes here `k - q = T`: a plain row
has `k = q`, `T = 0`; the integral `O7` has `k = q + 1`, `T = 1`. So
`(-1)^{k+q} = (-1)^T = (-1)^{e+m}` (program `the_count_gives_the_branch_parity`). This is a
second route to the same sign; it is read and corroborates, but the sign used in section 5
rests on the direct reflection of (a), not on the count. `O7` has `T = 1` (the mean
octupole `Z3` is its one static-tide bracket).

**(d) Direct computation of `O7` (the check of the rule).** The `O7` profile is
`P_sigma(z) = (1/G_sigma(z)) int_0^z G_sigma(y)(5 Y3(y)^2 - R(y)^2) R(y)^{-6} dy` (J5 sec 7
[read]). The two branches are the profile at the parameters `u` and `-u` (join R). At
`u = +i`:

* the `+` branch, `P_+(u)`, has its pole from `y -> i`: leading coefficient
  `5(2w)^2 (2i)^{-6} / (-5) = (w^2/16)(u-i)^{-5}` (the `G_+(i)` of the prefactor cancels the
  `G_+(i)` of the integrand);
* the `-` branch, `P_-(-u)`, has its pole from `y -> -i`: leading coefficient
  `5(2wbar)^2 (-2i)^{-6} (z+i)^{-5}/(-5)` with `z = -u`, so `(z+i)^{-5} = (-(u-i))^{-5} =
  -(u-i)^{-5}`; the net is `-(wbar^2/16)(u-i)^{-5}`.

The relative factor is `-(wbar/w)^2 = (-1)^{k+q}(wbar/w)^{2m}` with `k = 6`, `q = 5`,
`m = 1`, the same sign as (a); the reflected-coordinate factor `(-1)^{-q} = (-1)^{-5} = -1`
and the `R`-power factor `(-1)^{-6} = +1` are its two pieces. The unit is
`A w^2/16 + C(-wbar^2/16) = (A w^2 - C wbar^2)/16 != 0` on `U_b`.

**(e) The launch point is not the collision.** The pair factor `1 + q(-1)^{e+m}` of
`r3-k5-tie-single-convention-derivation` is the coefficient at the launch point `u = 0`,
where both branches take the same value and only the constant sign survives; on `U_b` with
`q = 1` it is `1 + s`, so it vanishes for `O7` (`s = -1`) and is `2` for the `T = 0` rows.
That is a
different quantity from the collision coefficient at `u = +i`, which carries
`(wbar/w)^{2m}` and is the nonzero unit above. The same global sign evaluated at two
points; the two are not conflated (program `the_pair_factor_law_on_sigma`).

**(f) `R7c` is read, not derived.** Eq. (7) of `r2-g6b-order-seven-row` gives
`Phi7(u) = (c7/p) i (A0 + C0) B0(R^{-2}) = -4 i a (c7/p) N1 u / R^4`: pole 4, leading
coefficient `a N1 c7/(4p)` at `u = +i` (and its negative at `u = -i`). The `sigma i`
division factors and the odd `u` combine so the effective signed sum is `A0 + C0` (ADD), and
its unit is `a N1/4 != 0`. This row is read; only its nonvanishing is used.

**(g) The cancel-branch poles.** On `U_b`, the ADD pole is `8 A (n^2 - l^2) = 0` and the
SUBTRACT pole is `16 i A n l != 0` — exactly the two poles of
`r3-k5-tie-cancel-branch-next-order` sec 3 [read] (`8A(n^2-l^2)` versus `16iAnl`). `O7` is
the SUBTRACT row, so its `x^{-5}` unit is the nonzero one (program
`the_two_branch_poles_on_u_b`, `the_reflection_arithmetic`, `the_row_coefficient_rule`).

## 5. The sequential forcing

Because the pole orders are `5 > 4 > 0` (section 2), the `x^{-5}` Laurent coefficient of the
`p^(j+1)` equation at `t`-degree `l(N(j)+4)` is `unit5 * s_O7` with `unit5 = A w^2 - C wbar^2
= 2 i N1 n l != 0`; the identity `E = const(t) mod t^(kappa+1)` forces `s_O7 = 0 mod p`.
Substituting `s_O7 = 0`, the `x^{-4}` coefficient is `unit4 * (c7/p)` with `unit4 = a N1/4 !=
0`, forcing `c7/p = 0 mod p`. The two layers see disjoint rows, so the vanishing is sequential
and independent (program `a_nonzero_unit_forces_its_unknown_scalar_to_vanish`,
`the_two_pole_layers_see_disjoint_rows`).

This is the level-`(j+1)` "vanishes-first" step: at the shared `t`-degree `l(N(j)+4) =
l(N(j+1)+1)` the equation of greatest level (the `p^(j+1)` order-seven equation) is the lower
p-power and is solved first, before the `p^j` order-ten (`Q10`) equation exists
(r3-k9-uc-ub-order-ten-row-J5 sec 3.2, h4-k5-tie-minimal-jet-rule MT-d [both read]).

## 6. What is proved, what is read (the three named sorries)

`uv run chemlean --sorries` lists exactly three steps:

1. **C1** `the_rows_assemble_into_one_identity` — the `Delta <= 7` rows lift to one analytic
   identity in `(t, T)` (join 6 of `r2-g6b-order-seven-row`; note 129 sec 5 and 7). Read, not
   rederived.
2. **C3** `the_census_death_rules_are_hand_steps` — the census death rules V0, V1, V2, V4,
   V5, the octupole rule and note 130's `a > 0` list. Read from notes 129 sec 3, 130 sec 1,
   J5 sec 5.1 and 7.
3. **R** `the_reflection_convention_is_read` — the `sigma=-1` term is the row profile at
   parameter `sigma*u`, its pole coefficient carrying `R^{-k}` (note 187 sec 2, "the two
   signs of time are described by parameters `u` and `-u`"; note 129 (5)). It is calibrated
   by the program-checked order-six row (which must die on `U_b`) and corroborated by the
   direct `O7` computation and by the count `NF`, but not re-derived from the Neumann
   recursion. The sign used below rests on it. This replaces the previous pass's sorry NF;
   the count `NF` is a read corroboration (section 4 c, section 7), not a load-bearing
   sorry.

Derived here (no sorry): the `U_b` weight/parity algebra (section 3), the reflection
arithmetic `(-1)^{-k}(-1)^{-q}(wbar/w)^{2m} = (-1)^{k+q}(wbar/w)^{2m}` and the per-row
verdicts (section 4 a-b), the direct reflection of the `O7` integral (section 4 d), the
cancel-branch pole comparison (section 4 g), and the sequential forcing (section 5). The
count `e - m = T` (NF) is read and only corroborates (section 4 c).

## 7. Joins made by reading

* **Note 129 sec 2-5, 7** (budget (2); merged forms (4), (5); saturated forms of sec 7): read.
* **Note 187 sec 2, 4** (chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `Y3(+-i) = 2(n +- i l)`,
  "the two signs of time are parameters `u` and `-u`", the order-six fixed function): read.
* **Note 130 sec 1, 2** (the `a > 0` table, `A_a`, `B_a`): read (through the leaves).
* **Note 181 sec 2** ("jth derivatives ... with time replaced by sigma times time"; "one
  extra derivative and its factor `-A/(sigma i)`"): read.
* **Note 126 sec 1, 2** ("with `k` brackets there are `k` divisions in total"; the division by
  `sigma i p`): read.
* **r2-g6b-order-seven-row** sec 1-6 (the R7c row (7), the moving-chart pole comparison, the
  signed sum of the odd function `B0(R^{-2})`): read.
* **r2-g6b-phase-convention-N1-N2** sec 5 (`A w^2 + C wbar^2`, determinant `8 i n l
  (n^2-l^2)`, phase convention): read.
* **r3-k9-uc-ub-order-ten-row-J5** sec 3.2, 4, 5.1, 7 (the level identity, the Q10 pole pair,
  the octupole census, the O7 pole-5 Duhamel integrand): read.
* **r3-k5-tie-single-convention-derivation** sec 2-5 (the division factor `(-1/(sigma i))^e`,
  the pair factor `1 + q(-1)^N`): read.
* **h4-k5-tie-division-count-rederivation** sec 4-8 (the sharpened invariant `e - m = T`, the
  order-count `T = 0` for the listed rows, the bare-primitive `T = 1`, the pair factor
  `1 + q(-1)^(e+m)`, the cancel-branch poles): read. **NF.** It corroborates the sign
  (section 4 c); the sign itself comes from the direct reflection (section 4 d) on the read
  `O7` profile.
* **h4-k5-tie-minimal-jet-rule** (join LV: the difference-seven rows have `j+1` net
  divisions; MT-d; IH open at difference seven): read.
* **r3-k5-tie-cancel-branch-next-order** sec 3 (the cancel-branch poles `8A(n^2-l^2)` versus
  `16iAnl`): read.
* **C1, C3, R**: read (section 6). **NF** (the division count) is read and corroborates
  (section 4 c).

## 8. Sources

| Source | Status |
| --- | --- |
| notes 129 sec 2-5, 7; 187 sec 2, 4; 130 sec 1-2; 181 sec 2; 126 sec 1-2 | read |
| leaves r2-g6b-order-seven-row, r2-g6b-phase-convention-N1-N2 | read |
| leaves r3-k9-uc-ub-order-ten-row-J5, r3-k9-uc-ub-order-eight-nine-rows | read |
| leaf r3-k5-tie-single-convention-derivation | read |
| leaves h4-k5-tie-division-count-rederivation, h4-k5-tie-minimal-jet-rule, r3-k5-tie-cancel-branch-next-order | read |
| note 127 sums, notes 74, 124, 128, 177, 185, 186 | quoted through the read notes; nothing rests on them beyond C1, C3, R (and the corroborating read NF) |
| Murray and Dermott ch. 2 (Hansen expansion) | not read (not needed here) |

No float literal, no float run. The `w`-algebra, the reflection arithmetic
`(-1)^{-k}(-1)^{-q}` and every unit check are exact (program `Frac`/`C` only). Nothing here
rests on a paper seen only quoted.

## 9. Checks run

* `uv run chemlean three_bodies/leaves/h4-k9-uc-order-seven-sequential-vanishing.chem.py`:
  `not finished (16 theorems; resting 4 on sorry, 6 on assumptions)`. No theorem and no
  assertion is false; the program prints
  `O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b`.
* `uv run chemlean --sorries ...`: lists exactly the three steps of section 6 (C1, C3, R).
* `uv run ruff check ...` -> All checks passed; `uv run ruff format --check ...` -> already
  formatted.
* Independent exact recheck (outside chemlean): with `n = l = 1`, `N1 = 1` on `U_b`, the
  `O7` branch coefficients are both `i/8` (`A w^2/16 + C(-wbar^2/16) = (A w^2 - C wbar^2)/16
  = N1 i/8 != 0`); the `16 i A n l` SUBTRACT pole is `8 i != 0` and the `8 A(n^2-l^2)` ADD
  pole is `0`; the `R7c` lead `-4 i (i)(2i)^{-4} = 1/4 = a N1/4`; `(-1)^{-5} = -1`,
  `(-1)^{-6} = +1`. This is exact arithmetic, a check of the numbers, not a new proof.
* Not run (belong to the final judge): the full test suite, full-repo ruff, `--sorries` on
  `general_theorem.chem.py`.
* Wrote only this file and its program; no round-1/2/3 leaf, note, chemlean source or other
  worktree was touched; nothing was committed.
