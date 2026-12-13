# h4-k9-uc: the order-seven rows and their sequential vanishing on U_b

Leaf `h4-k9-uc-order-seven-sequential-vanishing` (serves k9-uc, the U_b obligation; consumed
by note 129's apsidal identity `J = 0` and H772/H773).
Program: [h4-k9-uc-order-seven-sequential-vanishing.chem.py](h4-k9-uc-order-seven-sequential-vanishing.chem.py).
`uv run chemlean` prints `not finished (14 theorems; resting 4 on sorry, 6 on assumptions)`;
`--sorries` lists exactly three steps, named in section 6.

Status: **proved-conditional.** This pass resolves the previous pass's crux — the sign of
`O7`'s `x^{-5}` unit on `U_b` — by correcting a single count. The previous pass read the
level-`(j+1)` rows as having `e = m` (divisions equal derivatives) and concluded that the
"real-time convention" gives `O7` the ADD sign, in tension with the geometric rule S. The
corpus's sharpened invariant is `e - m = T`, the number of static-tide brackets
(`h4-k5-tie-division-count-rederivation`, fourth attempt), and `O7` has `T = 1` (the mean
octupole `Z3` is one static-tide bracket: `O7` is an integral of a force, whose bare
primitive has one more division than derivative). Hence `e + m` is **odd**, the two signed
branches of `O7` differ by `(-1)^{e+m} = -1` (they SUBTRACT), and `O7`'s `x^{-5}` unit on
`U_b` is `A w^2 - C wbar^2 = 2 i N1 n l != 0`. So `O7` **survives** on `U_b` and forces
`s_O7 = 0`, then `R7c` forces `c7/p = 0`. The previous pass's "tension" was spurious: rule S
and the count give the **same** sign for every row (`(-1)^{k+q} = (-1)^{e+m} = (-1)^T`), and
the only error was the miscount of `O7`'s `(e, m)`. The lemma holds given the three reads
(C1, C3, NF); it is not strictly closed. `strict_closed = false`.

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

## 2. Level, census, pole orders (program: sections 1, 4; reads C3, NF)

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

## 4. The branch sign: one count, not two conventions (program: sections 2, 3)

The previous pass framed the crux as a **tension** between two conventions:

* **rule S** — the relative branch factor is the geometric `(-1)^{k+q}`, `k` the `R`-power
  and `q` the pole order;
* **the real-time convention** — the relative factor is `(-1)^{e+m}`, `e` divisions and `m`
  real-time derivatives, "fixed" by the pair-factor law `1 + q(-1)^{e+m}`.

It then claimed these differ at `O7` (giving SUBTRACT versus ADD). They do **not** differ.

**(a) The count is `e - m = T`.** The corpus's sharpened invariant
(`h4-k5-tie-division-count-rederivation` sec 4-5 [read]) is exact:

    e = J (total brackets),   m = J - T (the fB brackets),   hence   e - m = T,

where `T` is the number of brackets whose `Z0`-factor is a **static tide** (a multiplication,
not a derivative) — the "tide brackets". The `b = d = 0` rows have `T = 0`, hence `e = m`.
But `O7` has `b = 1`: it carries one remaining tide, the mean octupole `Z3`, so `T = 1`.
Equivalently, `O7` is an **integral of a force** (the Duhamel profile of J5 sec 7), and the
bare primitive `integral(E F) = E sum_m (-1)^m (i w)^{-(m+1)} F^(m)` has `m+1` divisions and
`m` derivatives — the odd count `T = 1` (division-count leaf sec 6 [read]).

**(b) The parity of `e + m` is the parity of `T`.** Since `e + m = (e - m) + 2m`, always
`e + m = e - m = T (mod 2)`. So `(-1)^{e+m} = (-1)^T`, independent of the row and of `j`
(program `the_count_gives_the_branch_parity`). For `O7`, `T = 1`, so `e + m` is **odd**.

**(c) The two conventions are one sign.** For a **plain** row `f(u)/R^k` (a differential row,
`T = 0`), the pole order is `q = k`, so `k + q = 2k` is even. For an **integral** row
`(1/G) int f R^{-k} dt` (`T = 1`), the integral lowers the pole by one, `q = k - 1`, so
`k + q = 2k - 1` is odd. Hence `k - q = T` for both shapes, so

    (-1)^{k+q} = (-1)^{e+m} = (-1)^T   for every row

(program `every_row_has_k_plus_q_congruent_to_e_plus_m`,
`a_plain_row_has_k_equal_q_an_integral_row_has_k_equal_q_plus_one`). Rule S and the count are
therefore the **same** parity; the previous pass's "tension" was an artefact of reading
`O7`'s level-`(j+1)` data as `e = m = j+1`, whereas the count gives `e = j+1`, `m = j`.

**(d) The per-row verdicts.** `order six` `(5,5)` plain, `Q10` `(9,9)` plain, `R7c` `(4,4)`
plain all have `T = 0` and ADD (`+1`); `O7` `(6,5)` is integral with `T = 1` and SUBTRACT
(`-1`). So on `U_b`:

* order six `A Y3(u)^2 + C Y3(-u)^2` (the note-187 fixed function [read]) -> `A w^2 + C
  wbar^2 = 0`; this is what defines `U_b` by dying;
* `O7` -> `A w^2 - C wbar^2 = 2 i N1 n l != 0`; `O7` survives.

**(e) Direct corroboration (the reflection of the integral).** The `O7` profile is
`P_sigma(z) = (1/G_sigma(z)) int_0^z G_sigma(y)(5 Y3(y)^2 - R(y)^2) R(y)^{-6} dy` (J5 sec 7
[read]). The two branches are the profile at the parameters `u` and `-u` (note 187 sec 2
[read]: "the two signs of time are described by parameters `u` and `-u`"). At `u = +i`:

* the `+` branch, `P_+(u)`, has its pole from `y -> i`: leading coefficient
  `5(2w)^2 (2i)^{-6} / (-5) = (w^2/16)(u-i)^{-5}` (the `G_+(i)` of the prefactor cancels the
  `G_+(i)` of the integrand);
* the `-` branch, `P_-(-u)`, has its pole from `y -> -i`: leading coefficient
  `5(2wbar)^2 (-2i)^{-6} (z+i)^{-5}/(-5)` with `z = -u`, so `(z+i)^{-5} = (-(u-i))^{-5} =
  -(u-i)^{-5}`; the net is `-(wbar^2/16)(u-i)^{-5}`.

The reflected-coordinate factor `(-1)^{-q} = (-1)^{-5} = -1` (and the `R`-power factor
`(-1)^{-6} = +1`) is exactly the `(-1)^T` of (b): the integral's endpoint reflection **is**
the odd count. So the direct computation gives the **same** relative sign `-1` as the count,
with no compounding. (This is the "geometric factor" the previous pass derived; the new
content is that it is not a separate convention but the same `T = 1`.)

**(f) The cancel-branch poles.** On `U_b`, the ADD pole is `8 A (n^2 - l^2) = 0` and the
SUBTRACT pole is `16 i A n l != 0` — exactly the two poles of
`r3-k5-tie-cancel-branch-next-order` sec 3 [read] (`8A(n^2-l^2)` versus `16iAnl`). `O7` is
the SUBTRACT row, so its `x^{-5}` unit is the nonzero one (program
`the_two_branch_poles_on_u_b`).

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
3. **NF** `the_normal_form_recursion_pairs_each_bracket_with_one_division` — the recursion
   `chi = delta^-1[(1-M)H1 + {Z0,chi}]`, `fJ = Z0 + M H1 - {Z0,chi}`, so that every bracket
   sits inside one `delta^-1` (one division) and every `fB` bracket is one `-B0` (one
   derivative), giving `e - m = T`. Read from notes 74, 126 sec 1 and 129 sec 2-4, through
   `h4-k5-tie-division-count-rederivation`. This is the read the count cannot supply for
   itself, and it is what fixes `O7`'s `T = 1` (the octupole is a static tide). It replaces
   the previous pass's sorry R.

Derived here (no sorry): the `U_b` weight/parity algebra (section 3), the count-to-parity
identity and the `(k+q) = (e+m) = T` equivalence (section 4 a-c), the per-row verdicts
(section 4 d), the direct reflection of the `O7` integral (section 4 e), the cancel-branch
pole comparison (section 4 f), and the sequential forcing (section 5).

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
  `1 + q(-1)^(e+m)`, the cancel-branch poles): read. **This is the read that resolves the
  crux.**
* **h4-k5-tie-minimal-jet-rule** (join LV: the difference-seven rows have `j+1` net
  divisions; MT-d; IH open at difference seven): read.
* **r3-k5-tie-cancel-branch-next-order** sec 3 (the cancel-branch poles `8A(n^2-l^2)` versus
  `16iAnl`): read.
* **C1, C3, NF**: read (section 6).

## 8. Sources

| Source | Status |
| --- | --- |
| notes 129 sec 2-5, 7; 187 sec 2, 4; 130 sec 1-2; 181 sec 2; 126 sec 1-2 | read |
| leaves r2-g6b-order-seven-row, r2-g6b-phase-convention-N1-N2 | read |
| leaves r3-k9-uc-ub-order-ten-row-J5, r3-k9-uc-ub-order-eight-nine-rows | read |
| leaf r3-k5-tie-single-convention-derivation | read |
| leaves h4-k5-tie-division-count-rederivation, h4-k5-tie-minimal-jet-rule, r3-k5-tie-cancel-branch-next-order | read |
| note 127 sums, notes 74, 124, 128, 177, 185, 186 | quoted through the read notes; nothing rests on them beyond C1, C3, NF |
| Murray and Dermott ch. 2 (Hansen expansion) | not read (not needed here) |

No float literal, no float run. The `w`-algebra, the reflection arithmetic `(-1)^{-k}` and
every unit check are exact (program `Frac`/`C` only). Nothing here rests on a paper seen only
quoted.

## 9. Checks run

* `uv run chemlean three_bodies/leaves/h4-k9-uc-order-seven-sequential-vanishing.chem.py`:
  `not finished (14 theorems; resting 4 on sorry, 6 on assumptions)`. No theorem and no
  assertion is false; the program prints
  `O7 is an integral row (T=1): its unit is A w^2 - C wbar^2 = 2 i N1 n l != 0 on U_b`.
* `uv run chemlean --sorries ...`: lists exactly the three steps of section 6 (C1, C3, NF).
* `uv run ruff check ...` -> All checks passed; `uv run ruff format --check ...` -> already
  formatted.
* Not run (belong to the final judge): the full test suite, full-repo ruff, `--sorries` on
  `general_theorem.chem.py`.
* Wrote only this file and its program; no round-1/2/3 leaf, note, chemlean source or other
  worktree was touched; nothing was committed.
