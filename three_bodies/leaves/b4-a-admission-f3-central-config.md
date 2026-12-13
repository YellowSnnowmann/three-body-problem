# b4-a-admission-f3-central-config

Node A of `LEAF_B.md`. Program:
[`b4-a-admission-f3-central-config.chem.py`](b4-a-admission-f3-central-config.chem.py).

Covers residual **`a-admission-r32`** (central-configuration admission) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2, on the F3 (zero-energy) branch. It refines
[b4-a-admission-central-start-classification](b4-a-admission-central-start-classification.md)
(r25/r32), decides the **homothetic** central admission by a finite exact rational test, and
adjudicates Part C of [f3-cp-structure](f3-cp-structure.md) and the non-homothetic rational CP
case. The task's `all_part` test plays no role: it is refuted at every central configuration
([f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md)).

This is a **rewrite** of the first pass's leaf. The first pass over-claimed a headline; section 2
corrects it with a machine-checked counterexample. The two number-theory `sorry`s are re-framed
as **precise obstructions** (section 4), and one of them is shown to be *provably* not
chemlean-checkable. No old leaf is edited; this file supersedes only the first pass's leaf.

## 1. Status

**proved-conditional.** The homothetic central admission is decided (a finite exact rational
test), the Euler branch is decided *unconditionally* (no `sorry`), and the Lagrange branch is
empty for rational data given Claim A. Part C is settled **modulo Fenichel** with `C^infinity`
in place of "analytic". Strict closure is **false**: two textbook `sorry`s stand (the descent, the
`a1` square-root independence), one open statement is named (the non-homothetic rational CP set),
and four joins are quoted/read.

**The corrected headline.** The first pass concluded "F3 membership is decidable at the central
configurations." **That is not established; the first pass's decision procedure for it is
provably incomplete.** What is decided is the **homothetic** sub-family.
A rational `E = 0` start whose configuration *is* a central configuration but whose velocity is
not radial is non-homothetic; the program exhibits one (section 5), and its clearance is the open
non-homothetic question, so it is not decided. (Decidability at the central configurations is not
shown false either; it is *equivalent to* the open non-homothetic question, section 2.) The correct
statement is in section 2.

## 2. The correction: homothetic admission versus central admission

- The predicate `admit(X, V)` (homothetic) holds iff `X` is a central configuration, `V = mu X`
  with rational `mu > 0` (the expanding homothetic direction), and `E = 0`. It is a finite exact
  rational test, and (given the closed-form clearance of the sibling leaf) every accepted start is
  completely parabolic. So `admit` is **sound** and **decidable** (section 3).
- `admit` is **not complete** for "`E = 0` at a central configuration". A start can have `X`
  central and `E = 0` with `V` not parallel to `X`. Then the shape leaves the central
  configuration at once and the motion is non-homothetic.
- **Machine-checked instance** (`the_nonradial_euler_central_start_is_valid_but_not_admitted`):
  masses `1, 1, 1` at `X = (-10, 0, 10)` (an Euler central configuration, `kappa = 1/800`), with
  `V = (3/14, -4/7, 5/14)`. Then `sum m X = 0`, `sum m V = 0`, `X` is central, and
  `E = T - U = 1/4 - 1/4 = 0`, but `V` is not a multiple of `X`, so `admit` rejects it.
- These starts are **not a finite list**: at this scale `E = 0` is the conic
  `a^2 + a b + b^2 = 1/4` in the relative velocities, which has the rational point `(1/2, 0)` and
  so infinitely many rational points (`the_energy_zero_slice_is_a_rational_conic`, the
  parametrisation is a checked polynomial identity in `t`).
- So the first pass's sentence "the two questions are separate" is wrong: the non-homothetic
  rational CP question **contains** the non-radial central starts, which are a positive-dimensional
  rational family. Deciding F3 admission at central configurations is therefore equivalent to
  deciding the non-homothetic question on that slice, which is open (section 6).

What survives as a theorem: `admit` decides the homothetic central-starts sub-family exactly, and
the Euler **shape** membership (the Moulton quintic) exactly. What is open: the clearance of the
non-radial central starts.

## 3. The homothetic predicate is a finite exact rational test

Fix rational masses `m_i > 0`, `G = 1`. A start `(X, V)` has `X, V` rational, centre of mass at
rest, distinct `X_i`, and `E = T - U`.

**Proposition 1.** `admit` is decided by finite exact rational arithmetic.

*Proof.*

- Centre conditions: finitely many rational equalities.
- **Centrality.** By J1, `X` central iff equilateral or collinear.
  - *Equilateral:* the three squared distances are equal (finite rational comparison); an
    equilateral configuration is central for every mass triple, since
    `pull_i = -(M/L^3)(X_i - c)` (`equal_sides_make_the_pull_proportional_to_the_place`).
  - *Collinear:* the difference vectors have rank 1 over `Q`; project to a rational line
    parameter `t`. By J4 centrality is the scalar equation `P_i(t) = -lambda(t_i - t_c)`,
    `lambda > 0`, all rational.
  - Else not central (J1).
- **Radial velocity.** Solve `mu` from a nonzero coordinate of `X`; check `V_i = mu X_i` and
  `mu > 0`.
- **Energy.** By the `a1` zero test (section 4), `E = T - sum m_i m_j / sqrt(q_ij)` is a rational
  plus rational multiples of square roots of positive rationals; merge by squarefree part and test
  whether every coefficient vanishes. This decides `E = 0` for **any** rational data, with no need
  to assume `q_ij` is a square. `QED`, on J1, J2 and the `a1` zero test.

The program implements the Euler part (`admits_f3_euler`) and the equilateral test
(`is_equilateral_rational`); it accepts the symmetric start (`the_symmetric_euler_start_is_admitted`),
rejects wrong speed, contracting speed and non-central data
(`wrong_speed_or_non_central_data_is_rejected`), and accepts the quintic family for masses
`19, 19, 167` (`the_quintic_euler_family_is_admitted`).

**The Euler branch is unconditional.** On collinear rational data every squared distance
`(z_i - z_j)^2` is a rational square (it is `|z_i - z_j|^2`), so the energy filter is vacuous and
`admits_f3_euler` reduces to exact rational checks with **no** `a1` and **no** descent. This
sharpens the first pass, which cited Corollary B (`a1`) for the Euler completeness
(`rational_collinear_squared_distances_are_rational_squares`, checked on a grid, marked evidence;
the general fact is elementary).

**Soundness** holds by exact rational arithmetic. **Completeness** of `admit`: a true `admit`
passes centrality (J1/J4), radial velocity, and the energy test (the `a1` zero test finds the
coefficient zero). So `admit` is exact, not an enclosure.

## 4. The two textbook `sorry`s, as precise obstructions

Both are statements about the *integers*, not about the reals chemlean reasons over. Each is now
stated as an obstruction, with its exact status.

**O1 (the mod-3 descent).** No rational `y, z` with `y^2 + z^2 = 3` (equivalently, no whole
`a, b, c`, `c > 0`, with `a^2 + b^2 = 3 c^2`). The hand proof is complete: mod 3 gives
`3 | a, b`, a second mod 3 gives `3 | c`, so `(a, b, c) = 3(a1, b1, c1)` is a smaller solution,
against the well-ordering of the positive integers (see
[b4-f-foundations-mod3-descent](b4-f-foundations-mod3-descent.md) section 3, **read**).
**It is provably not chemlean-checkable.** `b4-f-foundations-mod3-descent` builds a ring
`R = K[t]` (`K = Q(sqrt 3)`, `t` above every number) satisfying the order, the residue tables and
Euclidean division, in which `a = sqrt(3) t, b = 0, c = t` is a solution with `c > 0`
(**read**, section 4 there; the "not a chemlean claim" obstruction is section 5 there). Any proof from those rules alone is also a proof about `R`, where the
statement is false, so no such proof exists; a proof needs the well-ordering (a new chemlean rule,
i.e. a chemlean pull request). Its one named `sorry` there is exactly well-ordering.

The program exhibits the same barrier concretely: over the reals the statement is **false**, since
`3 = (sqrt 3)^2 + 0^2` exactly (`three_is_a_sum_of_two_real_squares`, with `sqrt 3` written as
`turn(1/12) + turn(-1/12)`; this theorem rests on nothing but its own numbers). So chemlean's
real-arithmetic prover can neither state nor decide the rational statement, confirming the
obstruction.

The program still carries the elementary checks beside the descent: squares mod 3
(`squares_mod_three_leave_only_zero_zero`) and a finite search to `c = 120`
(`no_small_solution_of_a_squared_plus_b_squared_equals_three_c_squared`), then the named `sorry`
`three_is_not_a_sum_of_two_squares`.

**O2 (`a1`, square-root independence).** Square roots of distinct squarefree integers are
`Q`-independent. This is **proved by hand in full** in
[a1-sqrt-independence](a1-sqrt-independence.md) sections 2 to 5 (**read**); the `sorry`
`sqrt_independence_from_a1` in the program stands only for the absence of field theory in
chemlean. It is used only for the general (non-collinear) energy filter, Corollary B of section 3.

**Corollary B (on `a1`).** For rational data, `E = 0` forces all three distances rational: grouping
`U = sum m_i m_j / sqrt(q_ij)` by the squarefree part of `q_ij`, each group is a *positive* rational
times `sqrt(s)`, so only `s = 1` survives (`energy_zero_forces_rational_distances_on_the_examples`,
checked on three examples). This is what makes the general filter of Proposition 1 exact.

## 5. No rational equilateral start has E = 0 (Claim A)

**Claim A.** If `u, v in Q^3` give an equilateral triangle, `q = |u|^2` is not a square in `Q`.
Proof, by contradiction (checked algebra, one `sorry` = O1). Suppose `q` is a rational square,
`q = k^2` with `k in Q_{>0}`; this is what the scaling below needs.

1. Scale by `1/k` (rational) to `|u| = |v| = 1`, `u.v = 1/2`; `P = 2v - u` has `P.u = 0` and
   `|P|^2 = 3`
   (`the_equilateral_gram_matrix_gives_an_orthogonal_vector_of_norm_three`).
2. The rational reflection in `n = u - e1` sends `u` to `e1` and keeps lengths
   (`the_rational_reflection_in_u_minus_e1_sends_a_unit_u_to_e1`,
   `the_rational_reflection_keeps_lengths`); it maps `P` to `(0, y, z)` with `y^2 + z^2 = 3`.
3. No rational `y, z` solve `y^2 + z^2 = 3` — that is O1. So the scaled triangle cannot exist,
   and the supposition `q = k^2` fails: `q` is not a square.

(The case `u = e1` makes `n = 0` and the reflection degenerate, but then `P = 2v - e1` already
has first coordinate `2 v1 - 1 = 0`, so `(0, 2 v2, 2 v3)` gives `y, z` with `y^2 + z^2 = 3`
directly; step 2 is not needed there.)

**Corollary (conditional on O1).** All sides `sqrt(q)`, so
`U = Sigma / sqrt(q) = (Sigma / q) sqrt(q)`, `Sigma > 0`. By Claim A and J2, `sqrt(q)` is
irrational, `U` is a nonzero rational times an irrational, `T` is rational, so `E != 0`. Hence the
Lagrange branch of `admit` is always false for rational data
(`the_lagrange_branch_has_no_admitted_rational_start`). The program also separates a rational `T`
from `U = 3 sqrt 2 / 2` by an exact interval.

**Correction carried from the first pass.** The task sketch's "`<q, 3q>` embeds in `<1,1,1>` only
if `q in 2 (Q*)^2`" is **false**: the triangle `(0,0,0), (2,1,1), (1,-1,2)` has all squared sides
`6`, and `6` is not `2 k^2` (`the_side_squared_six_triangle_disproves_the_two_k_squared_claim`).
The statement needed is Claim A (`q` not a square), proved without Hasse-Minkowski; that criterion
is quoted, not read, and nothing rests on it.

## 6. The Euler branch: the Moulton quintic

Bodies at `0, 1, 1 + rho` (middle `k`, ends `i, j`), masses `(M_1, M_2, M_3) = (m_i, m_k, m_j)`.
Central iff `P(rho) = 0`, where

    P(rho) = M_1 rho^3 (rho^2 + 3 rho + 3) + M_2 (rho + 1)^2 (rho^3 - 1) - M_3 (3 rho^2 + 3 rho + 1).

The program checks the cleared identity `rho^2 (1 + rho)^2 [rho(A_1 - A_2) - (A_2 - A_3)] = P`
(`the_cleared_elimination_is_the_moulton_quintic`) and the coefficients
(`the_coefficients_of_the_quintic`). `P/rho^3` strictly increases on `(0, infinity)`
(`p_over_rho_cubed_goes_up_strictly`, an explicit sum of positive terms for every `h > 0`), so
there is **at most one positive root per ordering** (J11 gives existence). The rational root
theorem (J10) reduces the search to divisors of the constant and leading coefficients
(`q_fifth_times_p_of_p_over_q_is_the_integral_form`). Worked triples
(`at_most_one_positive_root_per_ordering`): masses `1,1,1` -> `rho = 1` for all three orderings;
`19,19,167` -> `rho = 2` for the unequal-pair orderings and `rho = 1` for the equal one;
`1,2,3` -> **no** rational shape (`masses_1_2_3_have_no_rational_euler_shape`). The rational Euler
shapes are a finite computable set (at most three per mass triple), so rational Euler **shape**
membership is decided exactly (section 2).

The symmetric family `m, mu, m` at `-a, 0, a` is central for every `m, mu, a > 0`
(`the_symmetric_euler_family_is_a_central_configuration`). With `kappa_1 = U(a)/I(a)`, the
admitted homothetic starts are `X = s a, V = lambda a`, `s = 2 kappa_1 u^2`, `lambda = 1/u`; the
program checks `kappa_1 = 533/36` for masses `19,19,167` with `E = 0`
(`the_quintic_euler_family_is_admitted`). The Euler clearance itself is
[f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md); its Euler-centrality `sorry`
`a_is_a_central_configuration` is supplied mathematically by the quintic, but that old file is not
edited, so its `sorry` still stands.

## 7. Part C of f3-cp-structure: decided, modulo Fenichel

Part C: the completely-parabolic (CP) `E = 0` states lie in a finite union of immersed
submanifolds of codimension at least 1, the stable manifolds of the rest points at infinity.

| Claim | Verdict | Basis |
| --- | --- | --- |
| Rest points at infinity are the CC rotation classes | TRUE (hand, J7) | `w = 0, w-dot = 0` is `grad_T U(s) = 0`; radial law machine-checked |
| CP set = `union_N W^s(N) x (0, inf)` | TRUE, given J5 | Fenichel (quoted) |
| Codimension 2 at Lagrange, 1 at Euler | TRUE, given J5 | Hessian signs, machine-checked |
| "analytic" | **NOT shown**; `C^infinity` only | J8; nothing in F3 needs it |
| Lebesgue-null | TRUE, given J5 and H3 | countable union of positive-codimension `C^1` pieces |
| Nowhere dense | TRUE, given J6 in general; without H4 in the collinear class | J12; the first pass's stated derivation is a non sequitur |
| "nowhere dense *because* a finite union of immersed manifolds" | **INVALID** | an irrational line on a torus is dense |

The linear block at a rest point `(s*, 0, nu*)` is `lambda^2 + (nu*/2) lambda - h = 0` on each
eigenvalue `h` of the shape Hessian. The program checks `h > 0` gives one positive and one negative
root (`positive_h_gives_one_unstable_and_one_stable_root`) and `h < 0` has no non-negative root
(`negative_h_gives_no_nonnegative_root`). The Lagrange Hessian is positive on both shape directions
and the Euler line Hessian is positive (checked here); the Euler bending direction is negative by
the `D > A B` identity of `f3-cp-structure` (its program: 11 theorems, no `sorry`; re-run here,
passes). So the codimension counts stand. The "Part C open" item of r32 is **the analytic form
only**, which is unused. The nowhere-dense conclusion is true with a corrected proof: in the
collinear class it is unconditional via the BP lemma of
[r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md), and in general it
needs J6 (Saari 1971).

## 8. The non-homothetic rational CP case: open, with its interface

At `E = 0`, `CP = union_N W^s(N) x (0, infinity)`, codimension 1 at Euler and 2 at Lagrange (J5).
A **non-homothetic** CP start is a point of `W^s(N) \ N`, so its shape is not constant.

- **Real points exist.** `W^s(N)` of a hyperbolic saddle contains more than `N` (the stable
  manifold is a curve or plane through it), so its reduced orbit is not constant. Needs only the
  elementary stable-manifold theorem for a hyperbolic point, conditional on J5.
- **Rational points: open.** Whether a rational `E = 0` start lies on some `W^s(N) \ N` is not
  known in either direction. `W^s` is null with no known algebraic description; the rationals are
  countable and dense, so measure theory says nothing. The float scan of r2-g7 section 6(d) is
  evidence only and was not kept.
- **These starts include central-configuration starts** (section 2), so this is the residue of
  r32, not a separate question.
- **The precise obstruction** (r2-g7, read): no *open-set* certificate can prove NOHIT at a
  collinear CP start (its Theorem A), so the only possible certificates are closed/exact equations
  on the stable curve, which are not known. Read as a total finite verdict for every `R0` start,
  `f3_clearance_of_parabolic_orbits` is equivalent to an r.e. statement about this null set (its
  Theorem E); it may be false or unprovable and must not be carried as a theorem.

The program names this as the `sorry` `non_homothetic_rational_cp_membership_is_open`.

## 9. What this does for node A, and what remains

- **Decided.** The homothetic central admission is a finite exact rational test (Proposition 1).
  The Euler branch is unconditional (no `sorry`); the Lagrange branch is empty for rational data
  given Claim A. The rational Euler **shapes** are decided by the Moulton quintic. Part C is
  settled modulo Fenichel, with the analytic form named open and the nowhere-dense proof corrected.
- **Corrected.** The first pass's headline ("F3 membership is decidable at the central
  configurations") is not established (and its decision procedure is incomplete): the non-radial
  central starts are an infinite rational family (section 2) whose clearance is the open
  non-homothetic question.
- **Not resolved.** (i) The non-homothetic rational CP set (section 8). (ii) The two textbook
  `sorry`s, now obstructions: O1 is provably not chemlean-checkable (needs a well-ordering rule);
  O2 is proved by hand in `a1-sqrt-independence`. (iii) The quoted joins J1, J5, J6. (iv) The Euler
  clearance `a_is_a_central_configuration` of `f3-exact-homothetic-clearance`, supplied by the
  quintic but not re-run there. (v) The F3 clearance for non-central starts, a different residual.

## 10. Joins made by reading, and sources

No program checks the following; each is marked where used.

- **J1 (CC classification).** Every three-body central configuration is Lagrange's equilateral
  triangle or one of Euler's three collinear ones. Textbook (Lagrange 1772, Euler); **quoted, not
  read**. The direct membership test is sound without it, complete with it.
- **J2 (`sqrt(q)`).** `sqrt(q)` is rational iff `q` is a rational square. Elementary; **quoted, not
  read**. Turns "`q` not a square" into "`U` irrational".
- **J3 (positivity).** A positive rational times an irrational is irrational; positive rational
  coefficients on distinct squarefree radicals do not cancel. The latter is O2 (`a1`).
- **J4 (collinear scalar reduction).** For rational collinear data with a rational line parameter
  `t`, centrality is the scalar equation `P_i(t) = -lambda (t_i - t_c)`, `lambda > 0`; the factor
  `|d|^-3` of the line direction is absorbed into `lambda`. Elementary hand step; the program
  checks the symmetric family and the quintic identity, not this reduction.
- **J5 (Fenichel).** Stable-manifold theorem for a compact normally hyperbolic manifold of
  equilibria. **Quoted, not read.** Needed for Part C.
- **J6 (Saari 1971).** Collisions at fixed energy are Lebesgue-null. **Quoted, not read.** Needed
  for "nowhere dense" in general.
- **J7 (rest-point reduction).** At `w = 0`, `w-dot = 0` is `grad_T U(s) = 0`, the CC equation.
  Hand derivation; only the radial law is machine-checked.
- **J8 (analyticity).** The proof gives `C^infinity`, not "analytic"; nothing in F3 needs the
  analytic form.
- **J9 (homothetic ansatz).** `x_i = S(t) a_i` solves Newton iff `a` is a CC and `S'' = -kappa/S^2`,
  with `S' > 0` on the expanding branch. Hand (and `f3-exact-homothetic-clearance` steps 1 and 4).
- **J10 (rational root theorem).** A rational root `p/q` in lowest terms satisfies `p | c_0`,
  `q | c_n`. The reduction identity is machine-checked; the divisibility step is hand.
- **J11 (limits and IVT).** `P(rho)/rho^3 -> -infinity` at `0` and `+infinity` at `+infinity`, and
  the intermediate value theorem, for the unique positive root. Hand; monotonicity machine-checked.
- **J12 (nowhere dense, corrected).** A finite union of immersed submanifolds need not be nowhere
  dense (an irrational line on a torus). The true reason is the open dichotomy `HE'` plus J6, or
  the collinear BP lemma of `r2-g7-f3-rational-cp-non-homothetic` (no J6).
- **J13 (non-homothetic CP).** Real non-homothetic CP points exist on the stable curve through a
  saddle; rational ones are not known to exist or not (J5 quoted).
- **J14 (rational conic parameterisation).** A rational conic with a rational point has infinitely
  many rational points (birational to a line); the identity itself is machine-checked.
- **J15 (well-ordering).** The positive whole numbers are well-ordered. This is the content of O1
  and the single `sorry` of `b4-f-foundations-mod3-descent`; not in chemlean.

**Sources, READ here:** `f3-no-rational-lagrange-cp.md`/`.chem.py`; `f3-cp-structure.md`/`.chem.py`;
`f3-lagrange-test-gap.md`; `f3-allpart-fails-at-any-central-config.md`;
`r2-g7-f3-rational-cp-non-homothetic.md`; `a1-sqrt-independence.md`;
`b4-f-foundations-mod3-descent.md`; `b4-a-admission-central-start-classification.md`/`.chem.py`;
`B-NONH-AUDIT.md`; `ROUND2.md`; `LEAF_B.md`; `CONTINUE.md`; `CORE-c1-drift.md`.

**Sources, NOT read:** Lagrange 1772, Euler, Moulton 1910, Saari 1971, Fenichel, Saari-Hulkower
1981, Moeckel, Wintner, Hasse-Minkowski, Shepherdson 1964. Nothing rests on any of them except
through a named join; `CORE-c1-drift.md` was read but is not used (c1 concerns M1 with nonzero pair
spin, while these central starts have zero angular momentum). No float run is used as proof.

## 11. Checks run

```sh
uv run chemlean            three_bodies/leaves/b4-a-admission-f3-central-config.chem.py
uv run chemlean --sorries  three_bodies/leaves/b4-a-admission-f3-central-config.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-a-admission-f3-central-config.chem.py
```

Recorded exactly:

- `chemlean`: `not finished (37 theorems; resting 6 on sorry, 2 on assumptions)`, no false claim.
  Printed: equal-mass shapes `[(0,1),(1,1),(2,1)]`; masses `(19,19,167)` shapes `[(0,2),(1,2),(2,1)]`;
  masses `(1,2,3)` shapes `[]`; `rho = 2` centred shape `(-104/41, -63/41, 19/41)` with
  `kappa_1 = 533/36`; the non-homothetic central `E = 0` start at `(-10,0,10)` with `V =
  (3/14,-4/7,5/14)`, admitted `False`, `E = 0`; symmetric Euler start admitted `True`.
- `--sorries` lists three, each naming its join: `three_is_not_a_sum_of_two_squares` (O1, the
  descent), `sqrt_independence_from_a1` (O2, `a1`), `non_homothetic_rational_cp_membership_is_open`
  (section 8).
- `--evidence`: the two on assumptions are `q_fifth_times_p_of_p_over_q_is_the_integral_form`
  (`given(qq > 0)`) and `negative_h_gives_no_nonnegative_root` (`given(x_blk >= 0, h_neg < 0)`);
  the four new theorems (`the_nonradial_euler_central_start_is_valid_but_not_admitted`,
  `the_energy_zero_slice_is_a_rational_conic`, `three_is_a_sum_of_two_real_squares`,
  `rational_collinear_squared_distances_are_rational_squares`) rest on nothing but their own
  numbers.
- Re-run: `uv run chemlean three_bodies/leaves/f3-cp-structure.chem.py` passes (11 theorems, no
  `sorry`), confirming the Hessian algebra cited in section 7.
- Not run here (deferred to the final judge): `ruff`, `pytest`, `--sorries` on
  `general_theorem.chem.py`. No file outside this leaf's two files was written or edited; nothing
  was committed.
