# h4-k5-tie-first-survivor-pole-ladder

Lemma `h4-k5-tie-first-survivor-pole-ladder` (serves the k5 tie sign on `Sigma`, the cancel
branch of the repair of note 187; kind computation, tractability 3/5).
Program: [h4-k5-tie-first-survivor-pole-ladder.chem.py](h4-k5-tie-first-survivor-pole-ladder.chem.py).

**Status: proved-conditional.** `strict_closed = false`. Lemma PC is proved in full (an induction
with the exact nonzero leading coefficient), the named tie `{B0(A_a), A_(a+1)}` and the two
cross-family `u1`-ties are separated by the data at `u = +-i`, and the core survivor family of the
cancel branch is **independent modulo constants**, so the pole comparison **closes given the
enumeration `E`**. The **sign of the listed rows** is computed (they have `e = m`, so the cancel
branch is not realised on the notes' own displays), and a **degeneracy** of the naive `+-i`
functional is recorded and proved. The remaining reads are `E` and `S_row`. No second agent has
checked the whole argument, so `strict_closed = false`.

## What changed

Earlier attempts proved Lemma PC and reduced the closing to the read `E`. The sign of the
listed rows is now computed (section 7): notes 129 (3),(4) and 130 sec 1 have `e = m`, so the
class `e - m` is even and the cancel branch is not realised on those rows; this is the read
`S_row`, not a rederivation from Newton's equations. The closing is redone (section 6): the
`i`-value functional alone reads both `B0(R^2/G^3)` and `B0(A_2)`, so the tied triple is
settled by the `u1` and `i` coefficient equations together, and the family is
machine-checked independent.

This repair round makes the order claims themselves machine-checked rather than arithmetic on
their formulas: the Laurent orders at `u = i` are computed exactly in Gaussian rationals, and
the `u1` orders at the rational-zero instance `A = 3/5, J = 4/5` (`orders_at_the_critical_points_are_as_claimed`,
`u1_orders_and_the_cross_family_ties`). It also records the bare listed `B_1 = B0(R/G)`: it
ties `B0(A_1)` at both `u1` and `u = +-i`, is separated by the leading coefficients, and merges
with `B0(A_1)` exactly at `J = 0` (section 4.3). This leaf writes only itself and its program.

## Why this lemma exists

On `Sigma` the two quadratics coincide, `F = G` (so note 187 section 3's argument "at each of
the *disjoint* quadratic zero sets compare first the cubic and then the double pole" no longer
applies as written). The sibling leaves
[r3-k5-tie-cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md) and
[r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) repair this: if the
listed rows **double** on `Sigma`, one quadratic carries the comparison and note 187 runs; if they
**cancel**, the notes' contributions through difference 6 vanish on `Sigma`, and the first
survivor, if any, sits at difference `>= 7`. This leaf is the cancel-branch analogue of the
single-quadratic comparison: it supplies the pole ladder (Lemma PC) for the first survivor and
closes the comparison, *provided* such a survivor exists.

## What is asked, and what is proved

Prove, for the first survivor of the cancel branch:

* **Lemma PC (a).** For `f_a = R^(2a-2)/G^a` and `k >= 0`, `B0^k f_a` has a pole of exact order
  `a+k` at a simple zero `u1` of `G` (with `R(u1) != 0`), with leading coefficient
  `c_a (-alpha/R(u1))^k a(a+1)...(a+k-1)`, where `c_a = R(u1)^(2a-2)/G'(u1)^a != 0`.
* **Lemma PC (b).** `B0^k (1/R)` has a pole of exact order `1+2k` at `u = +-i`.
* **The separation.** Every tied pair of survivors is separated by its data at `u = +-i`,
  including the task's named tie `{B0(A_a), A_(a+1)}`.
* **The closing.** The survivor family is independent modulo constants, so the identity
  `sum c_i S_i = constant` forces every `c_i = 0`, and the pole comparison closes given `E`.

All are proved below. The inputs that stay read are `E` and (for the sign) `S_row`.

## Joins made by reading, and sources

Joins that no program checks (`E` is the one named `sorry`; the rest are reads the program does
not derive):

* **E (`S_enum`).** The survivor list of the cancel branch: which functions occur at a fixed
  difference. The survivor *functions* used below are `B0` of a listed function, cross-read from
  the sibling leaf r3-k5-tie-cancel-branch-next-order sec 4 (its table of `B0` of a listed
  function) against notes 129 sec 4, 130 sec 2, 187 sec 2-4. Completeness and existence are not
  rederived. If the cancel branch is empty, this lemma is vacuous (Lemma PC still holds).
* **F. Row form.** A listed row is `B0^k f` with `f` one of `R^2/G^3`, `R/G`, `1/R`,
  `A_a = R^(2a-2)/G^a`, `Y3^2/R^5`, times a scalar, with `B0 = (alpha/R) d/du`. Read from note 129
  sec 4 and note 187 sec 2.
* **Z. The zero set.** `G` has two simple zeros `u1, u2`, none at `u = +-i`, and `R(u1) != 0`:
  from `G'(z)^2 + 4AG = 4(A^2+J^2)` and `G(i)G(-i) = 4(A^2+J^2) != 0` (hypothesis `A^2+J^2 != 0`).
  Read from the pole-comparison leaf and the Sigma leaf, and restated in the program.
* **S_row. The sign read.** The listed rows of notes 129 (3),(4) and 130 section 1 carry as many
  divisions `e` as real-time derivatives `m`. Read from the displayed factors
  `(-1/(sigma i))^(j+1)` with `B0^(j+1)` and `(-1/(sigma i))^j` with `B0^j`; the same count is the
  subject of [h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md)
  (its join NF). Not rederived from Newton's equations here.
* **U. The order-six row.** `B0(Y3^2/R^5)` is odd in `T` on `Sigma`, so it does not survive.
  Read from r3-k5-tie-cancel-branch-next-order sec 4.
* **Sigma_l zeros.** On `Sigma_l` the zeros are `u = iy` with `(N1 y + eps)^2 = n^2`, purely
  imaginary. Read from the Sigma leaf
  [r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md) sec 5.

Sources, with what was actually read:

| Source | Status |
| --- | --- |
| Note 187 secs 1-5 | **read** |
| Note 129 secs 1-7 (rows (3), (4), the one-bracket-per-division count) | **read** |
| Note 130 secs 1-5 (the `A_a`, `B_a` families, their differences) | **read** |
| Note 181 secs 2, 4, 5 (the `A_a`, `B_1` rows, the class-flip mechanisms, the three-function independence) | **read** |
| Leaves r3-k5-tie-cancel-branch-next-order, r3-k5-tie-pole-comparison-on-G-eq-F, h4-k5-tie-cancel-branch-survivor, h4-k5-tie-division-count-rederivation, r3-k5-tie-single-convention-derivation (header), r2-g6b-sigma-symmetric-set-classification (sec 5-6), H-ROUND2/3 (k5 sections), CORE-H-k5-tie | **read** |
| Notes 126, 127, 74, 122, 124, 128, 177 | **quoted only**; nothing here rests on them |
| Murray and Dermott; Arnold-Kozlov-Neishtadt; Herman | **not read**; not used |
| Complex analysis (Laurent expansion, partial fractions, Liouville) | textbook; no paper |

An exact rational computation is **evidence, not proof** where the program does not run it; the
program is proof of the scalar, polynomial and rank algebra, and the analytic statements are the
hand proof below. The rank computations run inside the program (exact rationals). The imaginary-`J`
and `Sigma`-locus instances (which the program cannot hold, since chemlean has no Gaussian field)
were checked in a separate exact-rational scratch script over the Gaussian rationals; those checks
are recorded as evidence, not proof.

## 1. Setting

Work over a field `K` of characteristic 0 (in practice `C`). Put

    R = 1 + u^2,        G = A(1 - u^2) + 2 J u,        B0 = (alpha / R) d/du,

with `alpha != 0`, `A != 0`, and `A^2 + J^2 != 0`. Then `G` has two simple zeros `u1, u2`, and
neither is at `u = +-i`; also `u1 u2 = -1`, so `u2 = -1/u1` and `R(u2) = R(u1)/u1^2`. Write

    f_a = R^(2a-2) / G^a   (a >= 1),     A_a := f_a,     c_a := R(u1)^(2a-2) / G'(u1)^a.

The notes also list the function `B_1 = B0(R/G)` (note 130 sec 1, note 129 sec 7). It is a
*listed* function, not a survivor of the core table; it appears in the fuller reading and
is treated in section 4.3.

The local form at a simple zero is exact: `G(u1 + w) = w (G'(u1) - A w)`, so
`f_a = c_a (u-u1)^(-a) (1 + O(u-u1))` with `c_a != 0` (program `leading_coefficient_ca_is_nonzero`).

The survivor functions of the cancel branch (join `E`) are the survivor list of the sibling leaf:
`B0(R^2/G^3)`, `B0^2(R/G)`, `B0^2(1/R)`, and `B0(A_a)`. The task's named tie is
`B0(A_a) = B0 f_a` against `A_(a+1) = f_(a+1)`.

## 2. Lemma PC (a): the pole ladder at a simple zero of `G`

**Lemma PC (a).** Let `u1` be a simple zero of `G` with `R(u1) != 0` and `G'(u1) != 0`. For every
`a >= 1` and `k >= 0`, `B0^k f_a` has a pole of exact order `a+k` at `u1`, and its leading
coefficient is

    lambda_(a,k) = c_a (-alpha/R(u1))^k a(a+1)...(a+k-1) != 0.

*Proof.* Induction on `k`. For `k = 0`, section 1 gives `f_a = c_a (u-u1)^(-a) + O((u-u1)^(-a+1))`.
For the step, if `B0^k f_a = lambda (u-u1)^(-(a+k)) + O((u-u1)^(-(a+k)+1))` with `lambda != 0`, then
`d/du` gives `-(a+k) lambda (u-u1)^(-(a+k)-1) + O(...)`, and `B0 = (alpha/R) d/du` with `R`
regular and nonzero at `u1`, so `B0^(k+1) f_a = [-(a+k)(alpha/R(u1)) lambda](u-u1)^(-(a+k+1)) + O(...)`.
The order rises by exactly one and the new coefficient is nonzero. Unrolling,

    lambda_k = c_a prod_(t=0)^(k-1) (-(a+t) alpha/R(u1)) = c_a (-alpha/R(u1))^k a(a+1)...(a+k-1).

The rising factorial is a product of positive integers, hence nonzero. QED

The program checks the recursion and its closed form for `a = 1..6`, `k = 0..5`
(`ladder_recursion`), the integer factor (`rising_factorial_is_nonzero`), and `c_a != 0`
(`leading_coefficient_ca_is_nonzero`). A sign flip of the recursion makes the program fail.

## 3. Lemma PC (b): the radial ladder at `u = +-i`

**Lemma PC (b).** `B0^k (1/R)` has a pole of exact order `1+2k` at `u = i` and at `u = -i`; at
`u = i` the leading coefficient is `mu_k = (1/(2i)) prod_(t=0)^(k-1) (-(1+2t) alpha/(2i)) != 0`,
and at `u = -i` the same with `2i` replaced by `-2i`.

*Proof.* At `u = i`, write `v = u - i`, so `R = v(v + 2i)`, and `1/R = v^(-1) phi(v)` with
`phi(0) = 1/(2i) != 0`. `B0 = (alpha/R) d/dv = alpha/(v(v+2i)) d/dv` maps `mu v^(-q)` to order
`q+2` with coefficient `-q alpha/(2i) mu`. So `B0^k(1/R)` has order `1+2k` and nonzero coefficient.
The same line at `u = -i` uses `2i -> -2i`. This matches note 187 sec 2 ("order three at `u = i`",
`k = 1`). The program checks the recursion and `mu_k != 0` for `k = 0..7`
(`radial_ladder_order_and_coefficient`), and the order `1+2k` exactly from the rational functions
at `u = i` (`orders_at_the_critical_points_are_as_claimed`). QED

## 4. Separating the ties at `u = +-i`

### 4.1 The task's named tie `B0(A_a)` versus `A_(a+1)`

At `u1` both functions have a pole of exact order `a+1`: `B0(A_a)` by Lemma PC (a) with `k = 1`
(coefficient `-a alpha c_a/R(u1) != 0`), and `A_(a+1) = f_(a+1) = R^(2a)/G^(a+1)`. So the `u1`
comparison alone ties them. Their data at `u = +-i` differ.

**Computation at `u = i`.** Put `v = u - i`, `R = v(v+2i)`, `G(i) != 0`, and
`P(v) = (v+2i)^(2a-2)/G^a`, analytic with `P(0) = (2i)^(2a-2)/G(i)^a != 0`.

* `A_(a+1) = R^(2a)/G^(a+1) = v^(2a)(v+2i)^(2a)/G^(a+1)`, a zero of exact order `2a`.
* `A_a = R^(2a-2)/G^a = v^(2a-2) P(v)`, so
  `B0(A_a) = alpha/(v+2i) [(2a-2) v^(2a-4) P + v^(2a-3) P']`. For `a >= 3` this is a zero of exact
  order `2a-4`; for `a = 2` the value is `alpha/(2i) 2 P(0) != 0` (order `0`); for `a = 1` the
  first term dies and `B0(A_1) = alpha/(v+2i) v^(-1) P'` with `P = 1/G`, `P'(0) = -G'(i)/G(i)^2`,
  a simple pole (order `-1`, nonzero coefficient since `G'(i) = 2(J-Ai) != 0`, as `J = Ai` would
  give `A^2 + J^2 = 0`).

Hence at `u = i` (and the same at `u = -i`),

    order of B0(A_a)  =  2a-4 (a >= 3),  0 (a = 2),  -1 (a = 1);
    order of A_(a+1)  =  2a.

The orders differ for every `a >= 1`. So the functional that reads the coefficient of
`(u-i)^(2a-4)` (for `a >= 2`) or of `(u-i)^(-1)` (for `a = 1`) **isolates `B0(A_a)`**: `A_(a+1)`
vanishes at `u = i` to strictly higher order, so its coefficient there is `0`. Program:
`named_tie_orders_differ_at_the_critical_points`.

### 4.2 The cross-family ties

Under the enumeration `E`, a survivor is `B0` of a listed function. Two `B0` images of the *same*
family never tie at `u1` (`B0(A_a)` and `B0(A_b)` tie iff `a = b`), so every `u1`-tie is *across*
families. The base functions with their `u1` pole order and their `u = i` order are

| function | `u1` order | `i` order |
| --- | --- | --- |
| `B0(R^2/G^3)` | 4 | 0 |
| `B0^2(R/G)` | 3 | -3 |
| `B0(A_a)` | a+1 | 2a-4 (a>=3), 0 (a=2), -1 (a=1) |
| `B0^2(1/R)` | 0 | -5 |
| `B_1 = B0(R/G)` (fuller reading) | 2 | -1 |

The `u1` orders are Lemma PC (a) and the `B0` shift (`R(u1) != 0` makes `R^2/G^3` have order 3,
`R/G` order 1, and `1/R` order 0 at `u1`); the `i` orders are computed exactly from the rational
functions at `A = 3/5, J = -2/5` by Gaussian-rational Laurent expansion
(`orders_at_the_critical_points_are_as_claimed`). The `u1` orders are computed exactly at the
rational-zero instance `A = 3/5, J = 4/5`, whose zeros are `u1 = 3` and `u2 = -1/3`
(`u1_orders_and_the_cross_family_ties`).

Among these functions the only cross-family `u1`-ties are `{B0(A_3), B0(R^2/G^3)}` (both order 4;
`i` orders 2 vs 0) and `{B0(A_2), B0^2(R/G)}` (both order 3; `i` orders 0 vs -3). Both are
separated at `u = +-i`: `B0^2(R/G)` has a **pole** at `u = i` (order 3) that `B0(A_2)` does not,
so the functional `L_(i,-3)` isolates it; and `B0(A_3)` vanishes at `u = i` to order 2 while
`B0(R^2/G^3)` is regular there with a nonzero value. `B0^2(1/R)` has `u1` order 0 and never ties
an `A`-image. So, *given `E`*, every `u1`-tie of the core table is separated by the
critical-point data. Program: `cross_family_ties_are_separated_by_i_orders`,
`u1_orders_and_the_cross_family_ties`.

### 4.3 The bare `B_1` and its tie with `B0(A_1)`

The listed function `B_1 = B0(R/G)` is not a survivor of the core table: under `E` a survivor is
`B0` applied to a listed function (sibling leaf r3-... sec 4), and the image of `B_1` is
`B0^2(R/G)`, already in the table. A bare listed function (the sibling's "type 2") is excluded by
`E`, which has no entry with one fewer division at the same difference. If a bare `B_1` is
admitted -- the fuller reading, where the program's `B0(B_a)` with `a = 1` is exactly `B_1` -- it
ties `B0(A_1)` at `u1` (both order 2) **and** at `u = +-i` (both order -1). The tie is settled by
the leading coefficients, not by an order: their ratio is `R(u1)` at `u1` and `2` at `u = i`
(program `the_bare_B1_tie_and_the_J_zero_merge`). Two coefficient equations therefore separate
them unless `R(u1) = 2`. Exactly at `R(u1) = 2` they merge: at `J = 0`, `R - 2 = -(1 - u^2)` and
`G = A(1 - u^2)`, so `(R - 2)/G = -1/A` is constant and `B_1 = 2 B0(A_1)` as functions (the
program checks the difference is the zero rational function at `A = 3/5, J = 0`). This is a
genuine dependence, so the **fuller** family is dependent at `J = 0` (a separate exact-rational
rank check, scratch evidence, gives nullity 2), although the **core** table, which omits `B_1`,
stays independent there (the same scratch check, nullity 0); the `J = 0` closing uses the core
table and the `u1` equations. It is recorded here rather than left as a possible omission in `E`.

## 5. The `u1/u2` determinant, its previous-attempt error, and when it vanishes

The first attempt separated the named tie by the `2 x 2` determinant of the leading coefficients of
`{B0(A_a), A_(a+1)}` at `u1` and `u2`. It wrote the leading coefficients

    kS = -a alpha R(u1)^(2a-3)/G'(u1)^a,     kSp = R(u1)^(2a)/G'(u1)^(a+1),

and then its `2 x 2` determinant as `-a alpha rho^(4a-3)(g1-g2)/(g1^(a+1)g2^(a+1))` with
`rho = R(u1) = R(u2)`. **That equality is false.** From `A u^2 - 2Ju - A = 0` one has `u1 u2 = -1`,
so `u2 = -1/u1` and `R(u2) = R(u1)/u1^2`, equal only if `u1^2 = 1`. Writing `rho1 = R(u1)`,
`rho2 = R(u2)`, `g1 = G'(u1)`, `g2 = G'(u2)`, the correct determinant is

    det = a alpha rho1^(2a-3) rho2^(2a-3) (rho1^3 g2 - rho2^3 g1) / (g1^(a+1) g2^(a+1)).

The program checks this identity for `a = 1..6` (`corrected_u1_u2_determinant`) and shows the old
formula agrees only in the equal-data case (`previous_formula_holds_only_if_rho1_equals_rho2`).

Two consequences.

* The old formula is not the determinant; the first attempt's Proposition 5.1 as written is
  unsound, though its conclusion can be recovered.
* The determinant is **not always nonzero**: `det = 0` iff `rho1^3 g2 = rho2^3 g1`. Along
  `G(u1) = 0` we have `u2 = -1/u1`, `rho2 = rho1/u1^2` and `g1 = -g2 = -A rho1/u1`, so the
  condition is `g2 rho1^3 (1 + u1^(-6)) = 0`, i.e. `u1^6 = -1` (as `rho1 = R(u1) != 0` and
  `g2 != 0`). On `Sigma_l` the zeros are `u = iy` (join Sigma_l), so `u1^2` is real and
  `u1^6 = -1` would force `u1^2 = -1`, i.e. `u1 = +-i`, impossible: **the determinant does not
  vanish on `Sigma_l`**. On `Sigma_n`, `u1` need not be purely imaginary; whether `u1^6 = -1`
  can occur there is not decided here, and the closing below does not use this determinant. At
  `J = 0` the zeros are `u1 = +-1`, so `u1^6 = 1` and the determinant is **nonzero**; `J = 0`
  is instead the equal-data case `R(u1) = R(u2)` in which the previous attempt's formula
  happens to be correct (not a vanishing of the determinant).

The closing below does **not** rest on the determinant: where the naive `+-i` functional
degenerates (section 8), the core family is still independent at `J = 0` (section 6).

## 6. Closing the comparison: the survivor family is independent

**The comparison.** The arc gives one identity `sum_(i in active) c_i S_i = constant`, with the
`S_i` the survivor functions that occur and the `c_i` the row scalars (joins F, E). The pole
comparison shows the identity is impossible by forcing every `c_i = 0`. It does so exactly when
`{S_i} u {1}` is linearly independent as functions, i.e. when no nonzero combination
`sum c_i S_i` is a constant. So the comparison closes iff the active survivor family is
**independent modulo constants**.

### 6.1 The peeling, corrected

Let `S = {F3, G2, R2} u {A_a = B0(A_a) : a in I}`, with `F3 = B0(R^2/G^3)`, `G2 = B0^2(R/G)`,
`R2 = B0^2(1/R)`, and `I` contained in `{1, ..., a_max}`. Orders, from Lemma PC and the local
forms: at `u1`, `F3` order 4, `G2` order 3, `R2` order 0, `A_a` order `a+1`; at `u = i`, `F3`
order 0, `G2` order -3, `R2` order -5, `A_a` order `2a-4` (a>=3), `0` (a=2), `-1` (a=1).
Peel in two phases.
1. **`i`-poles.** At `u = i`, `R2` (order -5), `G2` (order -3) and `B0(A_1)` (order -1) are each
   the **unique** function of that `i`-order. So `L_(i,-5)`, `L_(i,-3)`, `L_(i,-1)` give
   `c_R2 = c_G2 = c_A1 = 0`. (Nothing else has an `i`-pole: `A_a` for `a >= 2` has `i`-order
   `>= 0`.)
2. **`u1`-top.** The remaining functions are `F3`, `A_a` (`a >= 2`), and the constant. For
   `a >= 4` the orders `a+1 >= 5` are distinct singletons, so peeling from the largest down gives
   `c_Aa = 0` for every `a >= 4`. (The functions with larger order than a given `A_a` are already
   `0`; lower orders do not enter the coefficient of `(u-u1)^(-(a+1))`.)

**The tied triple.** The remaining unknowns are `c_F3`, `c_A3`, `c_A2`, and the constant `d`. The
previous attempt claimed the `i`-value functional isolates `F3` from `A3`; that is **not
complete**: `B0(A_2)` also has `i`-order `0` with a nonzero value, so the `i`-value reads `F3`
*and* `A2`. The correct closing uses the `u1` and `i` coefficient equations together. Since
`h = c_F3 F3 + c_A3 A3 + c_A2 A2 - d` is identically `0`, every coefficient of its Laurent
expansion at `u1` and at `i` vanishes. In particular

    (u-u1)^(-4):   k_1 c_F3 + k_2 c_A3 = 0,                    k_1, k_2 != 0  (Lemma PC: A3 = B0(A_3));
    (u-u1)^(-3):   f_3 c_F3 + a_3 c_A3 + g_3 c_A2 = 0;
    (u-i)^0:       F3(i) c_F3 + A2(i) c_A2 = d,                A3(i) = 0;
    (u-i)^1:       F3'(i) c_F3 + A2'(i) c_A2 = 0,              A3'(i) = 0.

The pair of `(u-i)^1` equations at `u = i` and `u = -i` is a `2 x 2` system in `(c_F3, c_A2)`
whose determinant is `D2 = F3'(i) A2'(-i) - F3'(-i) A2'(i)`; when `D2 != 0` it gives
`c_F3 = c_A2 = 0`, then `(u-u1)^(-4)` gives `c_A3 = 0`, then `(u-i)^0` gives `d = 0`. When
`D2 = 0` (section 8) the remaining `u1` equation `(u-u1)^(-3)` together with the `i`-order-`2`
equation `F3''(i)/2 c_F3 + A2''(i)/2 c_A2 + s c_A3 = 0` (`s = A3`'s `(u-i)^2` coefficient, `!= 0`)
supplies the missing separation; the family is independent there (machine-checked).

**Proposition 6.1.** `S u {1}` (the core family) is independent modulo constants for every
`a_max`, for the instance `A = 3/5`, `J = -2/5`, `alpha = 1`, and for the `J = 0` and
imaginary-`J` instances.

The machine proof accompanies the peel: the program computes the exact rank over the rationals of
the value matrix of `S u {1}` at 40 points and finds nullity `0` for every `a_max = 1..7`, and also
with the base functions `A_a` and `1/R` added (`survivor_family_is_independent_mod_constants`).
The `J = 0` and imaginary-`J` (the `Sigma` range `J = +-i/2`) instances were checked in a separate
exact-rational scratch script (Gaussian rationals) with nullity `0` in every case, for the **core**
family `S u {1}`; the closed formula for `B0(R^2/G^3)` at `J = 0` is
`2 alpha u(5+u^2)/(A^3(1-u^2)^4)` (section 8). The peel is a hand proof and the rank computation
is machine-checked; together they give Proposition 6.1.

### 6.2 The fuller family (the task's tie lives here)

The task's tie `{B0(A_a), A_(a+1)}` carries the **bare** `A_(a+1)`. The program also checks the
fuller family -- the four families above together with the bare `A_a` (`a <= 6`), the `B0(B_a)`
(`a <= 4`, so `B_1 = B0(R/G)` is present at `a = 1`) and `1/R` -- has nullity `0` at the same
instance (`full_survivor_family_is_independent`). So the closing holds for the fuller reading of
the survivor list **at `A = 3/5`, `J = -2/5`**; the task's tie is separated at `+-i` (section 4.1)
and the rank closes the rest. At `J = 0` this fuller family is **not** independent: `B_1 = 2 B0(A_1)`
exactly (section 4.3), and an exact scratch rank check gives nullity 2 there. The `J = 0` closing
therefore uses the core table, which omits `B_1`, and was checked independent (Proposition 6.1);
this scope is stated rather than overclaimed.

### 6.3 The obstruction: the row form alone is not enough

The previous attempt's claim that the whole family assembled from `F` (without `E`) is independent
is **false as a statement about the row form**. Over `Q`, with `A = 3/5`, `J = -2/5` and `alpha = 1`
(so `B0 = R^(-1) d/du`), the ten functions `f3 = R^2/G^3`, `f1 = R/G`, `r = 1/R`, `A1 = 1/G`,
`A2 = R^2/G^2`, `B0 f1`, `B0 A1`, `B0 A2`, `B0^2 f1`, `B0^2 A1` satisfy the exact relation

    -2808 f3 - 4050 f1 + 6500 r + 8100 A1 - 1215 A2 + 8125 B0 f1 - 22750 B0 A1
    - 4875 B0 A2 - 12675 B0^2 f1 + 25350 B0^2 A1 = 3375.

The program checks this as a polynomial identity in `u` (`two_free_derivative_family_is_dependent`).
The larger family of the previous attempt (24 functions, two free derivatives) has **nullity 2**
modulo constants (`larger_row_form_family_is_dependent`). So independence is **not** a consequence
of the row form `F`.

But this family is not the survivor set: it contains `B0^2(R^2/G^3)` and the `B0^2(A_a)`, two free
derivatives past the listed rows. The survivor set is `B0` of a listed function, whose family *is*
independent (6.1). So the previous attempt's separate input `C` ("the survivor set is independent")
is not independent of `E`: it follows from `E` by Proposition 6.1.

### 6.4 The closing, stated

**Proposition 6.2 (the comparison closes, given `E`).** Under joins E, F, Z, and on `Sigma`, the
survivor family is independent modulo constants (Proposition 6.1 with the machine checks). Hence
the identity `sum c_i S_i = constant` forces every `c_i = 0`: the pole comparison closes. QED

If `E` instead gave a *larger* set -- for example the two-free-derivative images of 6.3 -- the
closing can fail, and that would have to be met by the `E`-specific computation. That is the one
place the closing is conditional, and it is exactly the read `E`.

## 7. The sign: the listed rows have `e = m`, so the cancel branch is not realised

The cancel branch is the premise `e - m` odd (there `1 + (-1)^(e+m)} = 0` and every listed row
cancels; see the sibling leaf r3-k5-tie-cancel-branch-next-order sec 2-3). This pass reads the
displays directly. Note 129 section 4 gives, at the constant point,

    (3)  -c (M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z);
    (4)  sum_sigma (-1/(sigma i))^j (e.g_sigma)^p [B0^j (C_sigma/R^3 + D Y3^2/R^5)](e,z).

Row (3) has the division factor `(-1/(sigma i))^(j+1)` and the derivative `B0^(j+1)`: `e = m = j+1`.
Row (4) has `(-1/(sigma i))^j` with `B0^j`: `e = m = j`. Note 130 section 1's table gives, for the
extra `A_a`, `B_a` rows, bracket counts `J0 = j+1` (r = 1, function `B_a`, "retaining one extra
derivative") and `J0 = j` (r = 2, function `A_a`), with one division per bracket (note 129 section
4, "one bracket with Z0 per division"), so `e = J0 = m` there too. Hence

**Proposition 7.1.** For every listed row of notes 129 (3),(4) and 130 section 1, `e = m`, so the
parity class `e - m` is `0` mod 2.

The program encodes these rows and checks `e == m` and `(e+m) % 2 == 0`
(`the_listed_rows_have_e_equal_to_m`); the count itself is the read `S_row`.

**Consequence for the parent.** Given `S_row`, the cancel branch is **not realised** on the notes'
own rows: every listed row doubles on `Sigma`, and the comparison runs on the single quadratic
`G = F` with its listed scalars
([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md), forcing the row
scalars to `0`, contradicted by note 181 sec 5). So **note 187 sections 3-4 keeps its argument on
`Sigma`**, and this leaf's closing is the cancel-branch analogue that is not needed there. This
resolves the tension the previous attempt recorded: it no longer "works inside the task's granted
framing"; it computes the sign and finds the cancel branch empty. If instead the true convention
were `e = m + 1` (the "one off" reading of r3-k5-tie-single-convention-derivation), the cancel
branch would hold, and section 6's closing would apply, but note 187 would then have no argument
on `Sigma` through difference 6 and the first survivor would be sought at difference `>= 7`.

## 8. The `+-i` first-derivative functional degenerates at `J = 0`

At `J = 0` the quadratic `G = A(1-u^2)` is even and `R = 1+u^2` is even. A direct computation gives

    B0(R^2/G^3) = alpha (2 R' G - 3 R G')/G^4,     B0(A_2) = 2 alpha (R' G - R G')/G^3,

and `R' G - R G' = 4 A u`, `2 R' G - 3 R G' = 2 A u (5 + u^2)`: both are **odd** in `u`, while `G`
is even. So `B0(R^2/G^3)` and `B0(A_2)` are **odd** functions of `u`, and their derivatives at
`u = +i` and `u = -i` agree (`f'(-u) = f'(u)` for odd `f`). Hence

    D2 = F3'(i) A2'(-i) - F3'(-i) A2'(i) = F3'(i) A2'(i) - F3'(i) A2'(i) = 0.

So the first-derivative functional at `+-i` does **not** separate `B0(R^2/G^3)` from `B0(A_2)` at
`J = 0`; the closing there needs the `u1`-coefficient equations (section 6.1, the second bullet).
The two polynomial identities and the oddness are checked exactly
(`the_first_derivative_functional_is_degenerate_at_J_zero`); the quotient-rule step is the hand
line above. This is a correction to the idea that the `+-i` data alone separates every tie.
(Away from `J = 0` the determinant is nonzero at the tested instances; e.g. at `A = 3/10`,
`J = -i/2` the ratios `F3'/A2'` at `+i` and `-i` differ, so the `+-i` route works there.)

## 9. What is proved, what stays conditional, what is open

**Proved by hand, with the program for the scalar, polynomial and rank algebra.**

* Lemma PC (a): the ladder `B0^k f_a`, exact order `a+k`, exact nonzero coefficient.
* Lemma PC (b): the radial ladder `B0^k(1/R)`, exact order `1+2k`.
* The named tie `{B0(A_a), A_(a+1)}` is separated at `u = +-i` by an isolating functional
  (`2a-4`/`0`/`-1` against `2a`); the cross-family ties too. The orders are computed exactly
  from the rational functions (Gaussian rationals at `u = i`; rational zeros at the instance
  `A = 3/5, J = 4/5`), not read off their formulas.
* The bare `B_1 = B0(R/G)` ties `B0(A_1)` at `u1` and at `u = +-i`, is separated by the leading
  coefficients (ratio `R(u1)` at `u1`, `2` at `i`), and merges with `B0(A_1)` exactly at `J = 0`.
* The corrected `u1/u2` determinant identity, and that the first attempt's formula assumed the
  false `R(u1) = R(u2)`; the true determinant vanishes only when `u1^6 = -1` (not at `J = 0`,
  where it is nonzero), and cannot vanish on `Sigma_l`.
* The closing: the **core** survivor family is independent modulo constants at `A = 3/5,
  J = -2/5`, at `J = 0` and at imaginary `J`; the fuller family is independent at `A = 3/5,
  J = -2/5` but dependent at `J = 0` (`B_1 = 2 B0(A_1)`). So the comparison closes given `E`.
* The obstruction: the two-free-derivative row-form family is dependent modulo constants, so the
  closing is not a consequence of the row form -- but it is a consequence of `E`.
* Proposition 7.1: the listed rows have `e = m`, class even, cancel branch not realised.
* The `J = 0` degeneracy of the `+-i` first-derivative functional.

**Conditional (read, not rederived).** Join `E` (`S_enum`, the survivor list); the row form F; the
zero set Z; the sign read `S_row`; the order-six row U; the `Sigma_l` zeros.

**Open, and not claimed closed.**

* The sign is the read `S_row` (notes 126, 129): rederiving the normal-form recursion from Newton's
  equations would settle it. It is the same read as the sibling division-count leaf's NF.
* The enumeration `E` is not rederived from notes 126, 127.
* The general-field nonvanishing of the independence determinant is machine-checked at instances
  (real, `J = 0`, imaginary `J`, the `Sigma` locus `J = +-i/2`), not proved symbolically over the
  general field: an explicit proof of the tied-triple determinant's nonvanishing for all `(A, J)`
  with `A^2 + J^2 != 0` is not given. The peel plus the machine rank is the honest statement.
* The characteristic-`p` transfer of Lemma PC and of the rank computation is a hand join (the steps
  use only the integers `2, ..., a+k` as units and exact rational arithmetic).
* No independent second agent has checked the whole argument; `strict_closed = false`.

Degenerate launches are **not** discarded. Lemma PC needs only `u1` a simple zero of `G` and
`R(u1) != 0`, which holds on all of `Sigma` including `Sigma_l` (`l = 0`) and `Sigma_n` (`n = 0`)
and the `N1 = 0` and Wieferich sub-cases; those enter only through the scalars, not through the
pole ladder or the independence. The `nl = 0` and `n^2 = l^2` corners, the low-spin plunge and the distance floor stay open in the sibling leaves and are not claimed here.

## 10. Checks

```
uv run chemlean three_bodies/leaves/h4-k5-tie-first-survivor-pole-ladder.chem.py
  -> h4-k5-tie-first-survivor-pole-ladder: Lemma PC, the tie separations, the independence
     of the survivor families, the even sign of the listed rows, and the J=0 degeneracy of
     the naive functional checked (the closing closes given E)
     not finished (18 theorems; resting 1 on sorry, 5 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-first-survivor-pole-ladder.chem.py
  -> ...:800: theorem 'the_comparison_closes'
       to show: S_enum: the survivor list of the cancel branch (which functions occur at a
       fixed difference), read from notes 129 sec 4, 130 sec 2, 187 sec 2-4
```

Both were run in this pass, and `uv run ruff check` and `uv run ruff format --check` pass. "resting
1 on sorry" is the assembly theorem holding the named sorry `S_enum`; "5 on assumptions" is the
`given` nonvanishing hypotheses (`R1 != 0`, `alpha != 0`, `ca != 0`, `rho_i, g_i != 0`,
`A != 0`/`u` base points). No float appears; every program check is exact rational or integer.
Negative controls: changing the expected nullity `0 -> 1` in a scratch copy makes chemlean reject
`survivor_family_is_independent_mod_constants` and `full_survivor_family_is_independent`; changing
the degeneracy theorem's instance from `J = 0` to `J = 1/5` makes chemlean reject
`the_first_derivative_functional_is_degenerate_at_J_zero`; adding `1` to an expected order makes
it reject `orders_at_the_critical_points_are_as_claimed`; and changing the `i`-ratio `2 -> 3`
makes it reject `the_bare_B1_tie_and_the_J_zero_merge`. The rank, order and oddness checks are
load-bearing. Full-repo checks (ruff on the repo, pytest, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here.
