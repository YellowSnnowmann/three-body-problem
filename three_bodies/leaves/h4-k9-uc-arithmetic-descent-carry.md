# h4: carrying the characteristic-zero U_b exclusion to the rational launch

Leaf `h4-k9-uc-arithmetic-descent-carry` (serves k9-uc and H774). Kind:
reduction/assembly. Program:
[h4-k9-uc-arithmetic-descent-carry.chem.py](h4-k9-uc-arithmetic-descent-carry.chem.py)
(19 theorems, no false claim; three named `sorry` inside one assembly theorem;
the new first-digit theorems are pure polynomial identities, mutation-checked).

**Status: reduced, not strictly closed.** The descent core (note 125) and the
no-arc theorem (`D4`) are read; `D4` is itself an open reduction, so the carry is
capped by it. What this pass adds is that the arc reaches exact `U_b` by the
**first digit alone** (section 2), so two read steps the earlier pass used — the
height lemma and the boundary leaf's `N2`-free extension — are no longer needed,
and the census `S1b` is confined to the second digit.

* **New: the first-digit identity forces exact `U_b`.** The first-digit identity
  `(5)` of note 129 section 5 is a **finite, two-unknown** assembly (note 129:
  "a linear system in the same two unknowns `C_+, C_-`"), so it does **not** use
  the census. Its numerator `Phi(u) R(u)^5` is a degree-four polynomial; the
  identity `Phi(u) = const` makes it even, and its odd part is
  `4 nl D (alpha_+ - alpha_-) u (1-u^2)` (section 1). The odd part therefore
  forces `alpha_+ = alpha_-`, and the even part forces `l^2 = n^2` (section 2).
  With the launch-weight convention `alpha_+ - alpha_- = i N2` (J5) this says
  `N2 = 0`, so the arc lies in exact `U_b = {N2 = 0, n^2 = l^2}`.
* **Consequences.** (i) The height lemma (`q1 = n^2-l^2 = 0`, J7) is no longer
  needed: the first digit gives `n^2 = l^2` without rationality or height.
  (ii) The boundary leaf's `N2`-free extension is no longer needed: the first
  digit gives `N2 = 0`. (iii) `D4` need only cover arcs **already in exact `U_b`**.
  (iv) The census `S1b` is needed only for the **second** digit.
* **The carry is not note 125 verbatim, and cannot be.** Every no-arc route in
  notes 125, 126 and 129 needs the outer radial velocity `w = e.z` bounded away
  from zero; the `U_b` family is **apsidal**, `Y.V = 0`, which forces `w = 0`
  (section 4). So the apsidal set is exactly the degenerate locus of those notes,
  and the carry runs the chart-free engine of note 125 sections 2 to 6 with the
  characteristic-zero theorem `D4` as its no-arc input.
* **The reciprocal bookkeeping (`eps = 0`) is proved, not read** (section 6). The
  order-nine route adjoins only `1/nl`, `1/(1-n^2)` and `1/rho^2`, all bounded on
  `U_b`, and **not** `1/(n^2-l^2)`.

**The precise obstruction.** The carry is exactly note 125's descent with `D4`
restricted to arcs in exact `U_b`; its status is capped by `D4`'s. `D4` reduces
(via the h4 leaves) to the lift `K5'`, whose census `S1b` — the same finite
second-digit shape vocabulary for **every** index `n` — is open and is a
statement about the `n`-indexed family, not a consequence of the first digit, the
family algebra or any reciprocal bookkeeping (section 7). That is the obstruction:
the only non-structural input is `D4`, the parent's open reduction, unchanged.

This leaf proves no dynamical conclusion. It connects one analytic contradiction
to the rational data `D` feeds the solver. It does not settle the note-187
order-six route, `U_a`, `U_c`, `Sigma`, or any effectivity question.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 125 sections 1 to 6 (read in full): `F = sum s^j J_j` with `J_j`
  of degree `O(j+1)`; the least algebraic set `A_0`; the completion finite over
  `k[[s]]`; the Claim that `F` is a unit in `Ohat[1/s]`; the failed Claim giving a
  convergent algebraic arc with `F = 0` to all orders; the dimension drop; the
  final polynomial count. Sections 2 to 6 are chart-free commutative algebra;
  only their four inputs (D1 to D4, section 5) are chart-specific.
* **J2.** Note 126 section 4 and note 129 section 6 (read): adjoining a bounded
  reciprocal "in place of `1/g`", the subpower substitution, and the invariance of
  `eps*kappa` under `s = sigma^m`.
* **J3.** Note 186 sections 1, 4 and note 187 sections 1, 2, 4 (read in full): the
  family hypotheses; the apsidal chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`,
  `aT = u+u^3/3`, `Y3 = n(1-u^2)+2lu`; the signed-time derivative `+a/R d/du` for
  the plus branch and `-a/R d/du` for the minus branch; the order-six determinant
  `8 i nl (n^2-l^2)`.
* **J4.** Note 128 sections 2 and 3, note 129 sections 4, 5, 7 (read): the chart
  `Y = B(1-U^2, 2U)`, `R = B(1+U^2)`; "evaluate the `sigma` term at time
  `sigma T`"; the two branches differ by `T -> -T`, so the branch at time `-T` has
  parameter `-u` and third component `Y3(-u)`. The r3 leaf states the same
  (`L_sigma(T) = g (ell_sigma(sigma T) - ell_sigma(0)) H_sigma(sigma T)`). The
  sibling's correction that "the minus-branch **quadratic** is `F(u)`, not
  `F(-u)`" concerns `G_sigma`, not `Y3`; both readings are `G_sigma(sigma T)`.
* **J5 (reading).** Note 187 section 2 (read): the launch weights are
  `A = N.g_+` and `C = N.g_-` with `g_+ = (1,-i,0)/2`, `g_- = (1,i,0)/2`, so
  `alpha_+ - alpha_- = i N2`; and on exact `U_b` `A = C = N1/2`. The launch phase
  convention is h77 join 3, "not checked"
  ([h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md) J8). Named
  reading: `alpha_+ = alpha_-` if and only if `N2 = 0`.
* **J6.** Leaves [h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md),
  [h4-k9-uc-ub-boundary-and-a-positive](h4-k9-uc-ub-boundary-and-a-positive.md),
  [h4-k9-uc-characteristic-zero-lift](h4-k9-uc-characteristic-zero-lift.md),
  [h4-k9-uc-logarithm-descent-assembly](h4-k9-uc-logarithm-descent-assembly.md) and
  [h4-k9-uc-degree-one-obstruction](h4-k9-uc-degree-one-obstruction.md) (read): the
  monodromy hypothesis list (H1) to (H4); the fixed tide coefficient vanishing
  exactly on `{Dbar = 0} u {n = l = 0}`; the no-arc theorem `D4` and its named
  steps (the lift `K5'` with the census `S1b`, uniform in `n`; the row calculus
  K4); the `U_b` collapse of the first-digit numerator (degree-one leaf
  Propositions 1 to 3).
* **J7.** Leaf [h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md)
  section 1 (read): Lemma 1, the height lemma. Kept as an **alternative** route to
  `q1 = 0`; no longer needed by the carry.
* **J8.** The chart transport (by hand, the load-bearing interface): the descent is
  run with the apsidal identities and `w = Y.V = 0`.
* **J9 (reading).** The descent's arc satisfies the first-digit identity `(5)` at
  **each** of its points, not only at its constant point. Justification: the arc is
  the locus where the tie series `F` vanishes to all orders, and `(5)` is the
  first-digit content of the order-`N` equations that `F = 0` supplies. This is
  the one reading the new result rests on; with it the first digit localizes the
  arc to exact `U_b`. Note 129 states `(5)` at the constant point; the extension to
  the whole arc is the reading.

Sources, with read or quoted status:

| Source | Status |
| --- | --- |
| Notes 125, 126, 128 (secs 1-3), 129, 186, 187 | **read** |
| Leaves J5, J6, J7; H-README, H-ROUND2, H-ROUND3, LEAF_B (H/H6/H7) | **read** |
| Notes 74, 122, 124, 127, 130, 181, 185 | quoted only, through 125/126/129/186/187 |
| r3-k9-uc-ub-order-eight-nine-rows, r2-g6b-order-seven-row, r2-g6b-uniform-reciprocal-bound-descent | quoted only (status and joins) |
| Stacks 10.115.4, 10.116.1 (Noether normalization, dimension formula) | quoted only; used by note 125 |

No outside paper is used. No float run appears anywhere in this leaf. Every
number below is exact.

## 0. The lemma, stated exactly

Fix rational inner masses `alpha, gamma > 0` with `alpha + gamma = 1` and
`alpha != gamma`, a mass scale `c > 0`, `K = 1+c`, and fixed `mu, B > 0`. The
**`U_b` family** is the apsidal family of note 186 section 1 / note 187 section
1: exact rational data of height at most `S^B`; all distances exceed one;
`E <= -1/4`; `Y.V = 0`; `mu <= T` with `T = |N x z|^2`; `mu <= rho^2` with
`rho^2 = 1-(k.m)^2`; `|z| <= 1/mu`; and `|nl| >= mu`. Put

    N = Y/|Y|,  P = V/|V|,  n = k.N,  l = k.P,  m = N x P,  N1 = N.e1,  N2 = N.e2,
    rho^2 = n^2 + l^2 = 1-(k.m)^2 >= mu.

**Exact `U_b`** is the locus `n^2 = l^2`, `N2 = 0`. A **near-tie sequence** is a
sequence in the family with `q1 = n^2-l^2 -> 0` and `q2 = N2 -> 0`, and with
`J_<k = O_k(s^k)` for every fixed `k` (the descent hypothesis; `s = 1/S`). Here
`J = sum s^j J_j` is the apsidal tie series whose vanishing is the tie.

> **C1 (the carry).** There is **no** near-tie sequence in the `U_b` family with
> `J_<k = O_k(s^k)` for every fixed `k`.

The carry runs note 125's descent (J1) with the characteristic-zero no-arc
theorem `D4` as its no-arc input; sections 1 and 2 supply the two `U_b`
conditions the arc needs.

## 1. The first-digit numerator and its odd part (new)

The first-digit identity `(5)` of note 129 section 5 is

    Phi(u) = sum_sigma (e.g_sigma) [ C_sigma/R^3 + D Y3^2/R^5 ](sigma T) = constant,   (5)

with `D = 3c alpha gamma (alpha^2-gamma^2)/4` in characteristic zero. The branch
`sigma` is evaluated at time `sigma T`; the branch at time `-T` has parameter `-u`
and third component `Y3(-u)` (J4). Writing `R(u) = 1+u^2`, `Y3(u) = n(1-u^2)+2lu`
and `alpha_sigma` for the weights, the numerator is the degree-four polynomial

    Phi(u) R(u)^5 = alpha_+ [C_+ R(u)^2 + D Y3(u)^2] + alpha_- [C_- R(u)^2 + D Y3(-u)^2].

**Proposition 1 (odd part).** `Phi(u) R(u)^5 - Phi(-u) R(-u)^5 = 8 nl D (alpha_+ - alpha_-)(u - u^3)`,
i.e. the odd part is `4 nl D (alpha_+ - alpha_-) u (1-u^2)`.
(`the_first_digit_numerator_odd_part_is_the_weight_difference`, a pure identity;
its mutant `(alpha_+ + alpha_-)` is rejected.)

This is the weight difference times the fixed germ `4 nl D (u-u^3)` of the sibling
leaves (the `u`-coefficient `4 nl D` of `C_+ R^2 + D Y3^2`). It is exactly the
"order-five pole proportional to the weight difference" of the degree-one leaf's
Proposition 3, read off the odd part instead of the pole.

**Proposition 2 (collapse off `U_b`).** At equal weights `alpha_+ = alpha_- = al`,

    Phi(u) R(u)^5 = al[(C_+ + C_-) + 2 D n^2] R(u)^2 + 8 al D u^2 (l^2 - n^2).

On `l^2 = n^2` the last term drops and this is the degree-one leaf's collapse
(its Proposition 2); off it, the correction is exactly `8 al D u^2 (l^2-n^2)`.
(`the_equal_weight_first_digit_numerator_collapses_off_u_b`; mutant factor `4` is
rejected.)

## 2. The first-digit identity forces exact `U_b` (new)

**Proposition 3.** `Phi(u) = constant` forces `alpha_+ = alpha_-`.

*Proof.* `Phi(u) = const` makes `Phi` even, so `Phi(u) R(u)^5 = Phi(-u) R(-u)^5`.
By Proposition 1 the difference is `8 nl D (alpha_+ - alpha_-)(u-u^3)`, which
vanishes identically only if `alpha_+ = alpha_-` (evaluated at `u = 2` with
`nl != 0`, `D != 0`). QED. (`the_first_digit_identity_forces_equal_weights`; its
mutant `alpha_+ = -alpha_-` is rejected.)

**Proposition 4.** `Phi(u) = constant` forces `l^2 = n^2`.

*Proof.* `Phi(u) R(u)^5` is a degree-four polynomial and `Phi(u) = const = c` says
it equals `c R(u)^5` (degree ten); the coefficient of `u^10` forces `c = 0`, so
`Phi(u) R(u)^5` is identically zero. By Proposition 2 (at equal weights) this is

    al S R(u)^2 + 8 al Y u^2 = 0,   S = (C_+ + C_-) + 2 D n^2,   Y = D (l^2 - n^2).

Evaluating at `u = 0, 1, 2` and using `al != 0` gives `28 S = 8 Y` and
`3100 S = 32 Y`, whose only solution is `S = 0`, `Y = 0`; with `D != 0` the second
is `l^2 = n^2`. QED. (`the_const_condition_reduces_to_two_equations`,
`the_two_equations_force_the_tie`; mutants rejected.)

> **Theorem 5 (the first digit localizes the arc).** Under the reading J9 the
> descent's arc lies in exact `U_b = {N2 = 0, n^2 = l^2}`: Proposition 3 gives
> `alpha_+ = alpha_-`, which by J5 is `N2 = 0`, and Proposition 4 gives
> `n^2 = l^2`.

Every input is the two-unknown first-digit assembly; the census is not used. So
the arc's two `U_b` conditions are read off the first digit, with no rationality,
no height and no `N2`-free extension.

**What this removes.** The earlier pass obtained `q1 = n^2-l^2 = 0` from the height
lemma (J7: `q1` is a rational of polynomial height, hence `0` or at least `S^{-c}`)
and obtained `N2 = 0` only by invoking the boundary leaf's `N2`-free extension. Both
are now consequences of `(5)`: `n^2 = l^2` by Proposition 4, `N2 = 0` by
Proposition 3 and J5. The height lemma remains a valid **alternative** route to
`q1 = 0` and is kept in J7; nothing here depends on it.

## 3. The carry cannot be note 125 verbatim: the apsidal family is its degenerate locus

Every no-arc route available in the notes needs the outer radial velocity
`w = e.z` bounded away from zero:

* note 125 (1): `sqrt(K) <= e.z <= sqrt(3K)`;
* note 126 (5): the nonvanishing product carries the factor `w`;
* note 129 section 5: the product `w(3w^2-K)(2K-3w^2)(3K-w^2)` must be nonzero;
* note 186 (1): `mu <= |w|`.

The `U_b` family is **apsidal**, `Y.V = 0`. With `Y = S N` and `z = sqrt(S) V` one
has `(Y.V)^2 = S w^2`; the apsis `Y.V = 0` and `S > 0` give `w = 0`. The program
checks this (`the_apsidal_launch_has_zero_radial_outer_velocity`) and that the
note-129 nonvanishing product is then zero
(`the_note_129_nonvanishing_product_vanishes_at_the_apsis`). So the apsidal set is
**precisely** the degenerate locus those notes set aside, and the carry must use
the characteristic-zero theorem `D4` of the h4 leaves as its no-arc input. This is
the interface join J8.

## 4. The carry is note 125 with `D4` in place of note 124

Read as a proposition, note 125 sections 2 to 6 are pure commutative algebra of a
finitely generated `Q`-domain `A_0` with a distinguished non-unit `s`; no step
mentions the clock chart or the apsidal chart. Its chart-specific inputs are:

> **D1.** every coordinate of the descent, adjoined reciprocals included, is
> bounded;
> **D2.** `F = sum s^j J_j` with `J_j` of degree `O(j+1)` in the coordinates;
> **D3.** the coordinates have polynomial height; and
> **D4.** there is no convergent algebraic arc through the limit set with `F = 0`
> to all orders.

D1 is the family's boundedness (note 186 (1), (2); note 187 section 1) together
with section 6; D3 is the height descent (note 186 section 4, note 129 section 6);
D2 is the degree bound; D4 is the no-arc theorem. Note 125 uses D4 exactly once —
the failed Claim of its section 3 produces the arc of its section 4 — and there
replaces note 124's prime-based no-arc property. So the carry is: **run note 125
with `D4` as its no-arc input**, and by Theorem 5 `D4` need only cover arcs already
in exact `U_b`.

**Theorem 6 (C1).** Assume S1 (note 125 sections 2 to 6 as a chart-free
proposition), S2 (D2 for the apsidal series), and S3 (`D4` restricted to `U_b`).
Then there is no near-tie sequence in the `U_b` family with `J_<k = O_k(s^k)` for
every fixed `k`.

*Proof.* Suppose such a sequence exists. Its arc lies in exact `U_b` (Theorem 5,
reading J9) with `nl != 0` and `D != 0`. Let `A_0` be the least closed algebraic
set over `Q` containing infinitely many of its points, one irreducible component.
By Theorem 5, `A_0 ⊆ U_b`, and by D1, D2, D3 it is a domain of the kind S1 needs.
If the Claim of S1 failed at some minimal prime `P` over `s`, S1's step 4 would
give a convergent algebraic arc in `U_b` with `J = 0` to all orders and the
apsidal identities; S3 excludes it. So the Claim holds at every such `P`, and S1's
steps 5 and 6 give the contradiction with the minimality of `A_0`. Hence no such
sequence exists. QED.

## 5. The U_b constant-point algebra and the reciprocal bookkeeping

The following are exact algebra on `U_b`, program-checked.

**Proposition 7.** With `Q = P2^2`, the relations `N1^2+n^2 = 1`, `P1^2+Q+l^2 = 1`,
`N1 P1 + nl = 0`, `l^2 = n^2` give `N1^2 Q = 1 - 2 n^2`. Hence `n^2 <= 1/2` and
`N1^2 = 1-n^2 >= 1/2`. (`ub_projection_square`,
`ub_n_squared_is_at_most_one_half`.)

**Proposition 8.** On `l^2 = n^2` with `rho^2 = n^2+l^2`, `nl^2 = rho^4/4` and
`n^2 = l^2 = rho^2/2`; since `rho^2 >= mu`, `|nl| = rho^2/2 >= mu/2`, with no
dependence on the sign of `n` or `l`.
(`on_the_tie_locus_the_half_density_is_the_normal_product`.)

**Lemma 9 (`eps = 0`).** The order-nine descent adjoins exactly the reciprocals of
its nonvanishing hypotheses — `1/nl`, `1/(1-n^2)`, `1/rho^2` — and no others
(`nl != 0`, `1-n^2 >= 1/2`, `rho^2 >= mu`; the mass constant `D != 0` is fixed).
Each is bounded: `1/nl^2 <= 1/mu^2`, `1/(1-n^2) <= 2`, `1/rho^2 <= 1/mu`
(`the_family_floor_caps_the_reciprocals`). Every coordinate therefore has size
exponent `0`, so `eps = 0`, `eps(delta+gamma) = 0 < 1` (Statement R,
`eps_zero_gives_statement_r`), and `s = sigma^m` sends `eps*kappa` to `0`
(`rescaling_is_vacuous_at_eps_zero`). The r2 toy's borderline `eps*gamma = 1` is
attained only by a **growing** reciprocal (`a_growing_reciprocal_attains_the_borderline`).

**Lemma 10 (which reciprocal each route adjoins).** The order-six route of note
187 adjoins `1/(n^2-l^2)`, the quantity that vanishes on `U_b`
(`the_order_six_determinant_dies_on_u_b`: the determinant `8 i nl (n^2-l^2)` is
zero on `l^2 = n^2`), so note 187's family does not contain `U_b`. The order-nine
route's distinguishing coefficient `4 D nl` does not see `q1` and is nonzero on
`U_b` (`the_order_nine_separating_constant_ignores_q1`); the minus-branch value
`F(u0) = nl u0/A` at a zero `u0` of `G` is nonzero
(`the_minus_branch_value_at_a_root_of_g_is_nonzero`).

## 6. The endpoint `n^2 = 1/2`, and the closed range

**Proposition 11.** On the closed `U_b` family `|nl| >= mu` the constants are
nonzero: `N1^2 >= 1/2` (Proposition 7), `nl != 0` and `nl^2 = rho^4/4 >= mu^2/4`
(Proposition 8), and `D != 0` (`alpha != gamma`). The endpoint `n^2 = 1/2` is
interior: there `N1^2 = 1/2`, `nl^2 = 1/4`, all nonzero, and no separate case is
needed. Nothing uses `N2 = 0`.

## 7. The precise obstruction

**Observation 12.** Theorem 6 has no input other than S1, S2, S3, and the only one
that is not a statement about the apsidal family's algebra is S3 = `D4` on `U_b`.
Hence C1's status is capped by `D4`'s. No work on the first digit (section 2), on
`eps = 0` (Lemma 9) or on the range (Proposition 11) can change this: section 2
*proves* the arc is in `U_b` and section 5 shows the descent spends nothing, so
both are statements about the **same** identity set as `D4`.

**What `D4` needs, and why it is separate from D1 to D3.** By the h4 leaves, `D4`
is proved by the monodromy of the lifted second-digit identity; the lift `K5'`
(h4-k9-uc-characteristic-zero-lift) reduces it to four named steps, of which the
census `S1b` is the open core: for **every** index `n`, the second-digit equation
uses the same finite shape vocabulary and the same `K`-unknowns, with no
`n`-dependent scalar. `S1b` is not among D1 to D3 and is not produced by the first
digit: the first digit is a two-unknown system (`C_+, C_-`) and its assembly is
finite, which is exactly why Theorem 5 is census-free; the second digit's
amplitudes are not, and their `n`-independence is the census. D1 to D3 are
hypotheses about a single compact family and contain no quantifier in `n`.

The obstruction is precise and not a rejection: the statement that must be proved
is `S1b` (or a rewrite of `D4` that avoids the census), and it is the parent's open
reduction, unchanged. This pass's contribution is to remove the two read steps the
carry previously needed (the height lemma and the `N2`-free extension) and to show
the first digit already places the arc in exact `U_b`; the census survives, now
confined to the second digit.

## 8. Sorries, residuals, checks

Named `sorry` steps (the `--sorries` output, exact):

* **S1 (descent core).** Note 125 sections 2 to 6 as a chart-free proposition:
  from D1 to D4 to "no sequence has `F_<k = O_k(s^k)` for every `k`". Read.
* **S2 (degree growth).** `J_j` of degree `O(j+1)` for the apsidal series, the same
  induction of note 129 section 1. By hand; not written out.
* **S3 (no-arc theorem, `D4`).** No convergent algebraic arc in `{n^2 = l^2}`
  through exact `U_b` with `nl != 0`, `D != 0` has `J = 0` to all orders. Read;
  conditional on the lift `K5'` (census `S1b`, uniform in `n`) and the row
  calculus K4.

Residuals outside the lemma:

* **R1.** The order-six route's `1/(n^2-l^2)` bookkeeping and its order-ten
  replacement (r3-k5 part (b), r2 `S5`): separate, open.
* **R2.** `U_a` (`nl -> 0`), `Sigma` (`nl = 0`), `U_c`: excluded here by
  `|nl| >= mu`; separate open cases.
* **R3.** The parent leaves' own read joins (note 129 sections 4, 5, 7; note 187
  section 2; the selected-prime leaf) are inherited, not re-derived.
* **R4.** The readings J5 (launch phase) and J9 (`(5)` on the whole arc) are
  joins; J9 is what lets the first digit act away from the constant point. J4 (the
  branch's third component `Y3(sigma u)`) is shared with the sibling leaves.
* **R5.** `D4` rests on `S1b`, whose reduction is open; no threshold here is
  effective.
* **R6.** A second agent has not checked the whole argument.

Checks run (branch `h-polar-leaves`):

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-arithmetic-descent-carry.chem.py
First-digit identity forces exact U_b (equal weights and n^2 = l^2); U_b
closed-range algebra, apsidal degeneracy and the zero-loss bookkeeping checked
three_bodies/leaves/h4-k9-uc-arithmetic-descent-carry.chem.py: not finished
(19 theorems; resting 1 on sorry, 16 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-arithmetic-descent-carry.chem.py
<same line> and exactly three "to show:" entries: S1, S2, S3, all on theorem
'arithmetic_descent_carry'.

$ uv run ruff check three_bodies/leaves/h4-k9-uc-arithmetic-descent-carry.chem.py
All checks passed!
$ uv run ruff format --check three_bodies/leaves/h4-k9-uc-arithmetic-descent-carry.chem.py
1 file already formatted
```

Mutation checks: flipping the odd-part sign to `(alpha_+ + alpha_-)`, changing the
collapse correction `8` to `4`, changing Proposition 3's conclusion to
`alpha_+ = -alpha_-`, and changing Proposition 4's conclusion to `l^2 = 2n^2` are
each rejected by `chemlean` with a counterexample. So the new first-digit theorems
are genuinely checked. The `16 on assumptions` are the `given` blocks (the `U_b`
relations, the family floors and the const-condition evaluations), not hidden
steps. I did not run pytest or `--sorries` on `general_theorem.chem.py`; those
belong to the final judge. I wrote only the two files of this leaf; no round-1/2/3
leaf, no note and no other worktree was edited. Nothing was committed.

**Strict closure: no.** Theorem 6 is complete given S1 to S3, but S1 is a read
external descent, S2 is by hand, S3 carries the open census `S1b`, the readings J5
and J9 are joins, and no second agent has checked the whole argument.
