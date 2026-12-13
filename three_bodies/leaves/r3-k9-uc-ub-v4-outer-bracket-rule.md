# r3: rule V4 (the outer bracket rule) for the order-seven row on U_b

Program: [r3-k9-uc-ub-v4-outer-bracket-rule.chem.py](r3-k9-uc-ub-v4-outer-bracket-rule.chem.py)
(15 theorems, 8 asserts, **no `sorry`**; `uv run chemlean` says "ok (8 assertions, 15 theorems;
resting 11 on assumptions)", and `--sorries` on the file lists nothing.)

**Status: proved, conditional on the joins by reading R1 to R5 below.** No step is a `sorry`.
The joins are readings of note 129's own series and budget, which the task takes as the setting
("in the series of notes 129/187", "fix the budget and rules V1 to V3"). The hand steps are
written out in full here.

This is the second pass. The first pass rested on one named `sorry`, the "tree model" (its M1
and M2). This pass splits that model into smaller pieces and shows each one:

* "V enters only through f B" is now **proved** (Jacobi coordinates, in chemlean, sec 3.1).
* "Velocity-free inputs give velocity-free outputs" is a short hand lemma (S2, sec 3.3).
* "Each Z0 factor holds an f B or a tide" is sharpened and proved by hand: the only tide-free
  terms of Z0 are f B itself, and every low generator holds a tide (S3, sec 3.4).
* The chain shape of a contribution is derived by hand from the chi equation of 129 (sec 3.5).
* For the a > 0 row, "G_sigma has no zero at u = +-i" is now **proved** in chemlean from
  n l != 0 and Y.V = 0 (sec 4). The first pass only quoted 187 for it.

The task's wording of V4 is slightly off (sec 1). No counterexample row exists.

## Joins made by reading (no program checks them)

* **R1. The series of 129 sec 2.** After normalising below the cutoff 7p/6 (no exceptional
  division there), the result is Hi + Z0 + H1. The high generators satisfy
  chi = delta^-1 [(1-M) H1 + {Z0, chi}], and before the low generators are undone
  f J = Z0 + M H1 - {Z0, chi}. Read in 129 sec 2. 129 says this is "as in note 126"; 126 is
  quoted only, and nothing here uses it beyond what 129 states.
* **R2. The counts and the budget.** r, L, k = tides, multipole sum and jet degree of the initial
  term; b = the number of the other tides; J0 = brackets with f B in the whole expression;
  d = outer brackets between two terms that both hold tides; loss; and "a surviving contribution
  needs J0 + b >= j + loss", which comes from needing n_div >= j + loss exceptional divisions.
  Read in 129 sec 2. The budget and rules V1 to V3 are those of leaf `r2-g6b-order-seven-row`
  (the task fixes them; that leaf's asserts reproduce 129 sec 4).
* **R3. The Hamiltonian.** H = Hi + f B + tides, B = V^2/2 - K/R, f = c/K, K = 1 + c, masses
  alpha, gamma, c with alpha + gamma = 1, q, u inner and Y, V outer Jacobi position and velocity.
  Read in 129 sec 1 (note 74 is quoted only). What is used from it is proved in sec 3.1.
* **R4. Row two of 129 sec 7** has function E/G_sigma, with G_sigma = Y.g_sigma. Read in 129
  sec 7, not re-derived.
* **R5. The chart of 187 sec 2:** G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du with A = N.g+,
  J = P.g+, C = N.g-, D = P.g-, g_sigma = (1, -sigma i, 0)/2 in the binary axes, n = N3,
  l = P3, Y.V = 0 at launch (so N.P = 0), and |nl| bounded below. Read in 187 sec 1 and 2.

Sources. Read: `r2-g6b-ub-seventh-pole-nonvanishing.md` (sec 1, joins J1 to J5, its program's
rules); `r2-g6b-order-seven-row.md` (joins, budget identity, its program's `rows`); note 129 in
full; note 187 sec 1 and 2. Quoted only, nothing rests on them: notes 74, 126, 127, 130 (130
sec 1 has the sentence "an outer bracket within the initial two tides would be a bracket of
static terms, hence zero", seen only through the order-seven leaf). No float run.

## 1. What is claimed, stated exactly

The task says: a row with an outer f B bracket (x >= 1) costs above the budget. That is true
(sec 2), but it is not V4, and it is not what removes the extra row. The seventh-pole program
removes rows by

    V4:  d > 0, b = 0, x = 0   is empty,

with x = J0 + b - (j + loss) (the order-seven leaf's budget identity). So V4 is about rows with
**no** extra f B bracket. The statements are:

* **(A)** Every row alive under V1 to V3 with x >= 1 has Delta >= 8.
* **(B) = V4.** With b = 0 and x = 0, every term with d > 0 is zero.
* **(C)** At a = 0, Delta = 7 the rows are exactly R7a (r=1, L=p+1, b=1, k=1) and R7b (r=2,
  L=p, b=1, k=1). The one a > 0 row at Delta = 7 has no pole at u = +-i.

Without (B), V1 to V3 leave one more row at Delta = 7, a = 0:

    R7x:  r = 3, L = p, b = 0, loss = 0, x = 0, d = 1,     cost 2*3 + 1 = 7

(`at_difference_seven_and_a_zero_the_rows_are_r7a_r7b_and_one_extra_row`). So (B) is exactly
what is needed, and only for R7x.

## 2. Proof of (A)

Let a = 0 and Delta <= 7. A row costs 2m + 2r + b + 3 loss + 3x + d (+ e), m = L-p+b >= 0
(V1). Take x >= 1, so the cost is at least 3 + 2r.

* r = 1. V3 needs loss = 1 (cost >= 3+2+3 = 8) or L-p >= 1. If b = 0 then k = 0, so L-p is
  even and at least 2: cost >= 3+2+4 = 9. If b >= 1, then m >= 1 and 2m+b >= 3: cost >= 8.
* r = 2. The cost is at least 7, with equality only at m = b = loss = d = 0. Then L = p, k = 0,
  which V2 removes.
* r >= 3. The cost is at least 9.

So Delta >= 8. The program checks the same by enumeration, and finds the first such row,
(r=1, L=p, loss=1, x=1), at Delta 8 (`x_at_least_one_costs_at_least_eight`).

## 3. Proof of (B)

### 3.1 The tides do not hold V, and the bracket splits (chemlean)

Put the centre of mass at rest, q = x2 - x1, Y = x3 - (alpha x1 + gamma x2), and u, V the same
combinations of the velocities.

* `jacobi_bilinear_form_splits`: for any two vectors v, w obeying the centre-of-mass relation,
  sum m_k v_k w_k = alpha gamma u.u' + (c/K) V.V'. With w = v this is the kinetic energy. With
  w a displacement it is the Liouville form sum p_k dx_k = alpha gamma u.dq + (c/K) V.dY. So
  (q, alpha gamma u) and (Y, (c/K) V) are canonical pairs. The Poisson bracket is
  {F,G} = {F,G}_i + {F,G}_o, where {,}_i uses only d/dq, d/du and {,}_o only d/dY, d/dV.
* `jacobi_distances_are_positions_only`: x3 - x1 = Y + gamma q and x3 - x2 = Y - alpha q. So
  every pair distance, hence the whole potential and the tides
  c/R - c alpha/|Y + gamma q| - c gamma/|Y - alpha q|, is a function of q and Y only.
* `f_B_is_the_outer_kepler_part`: f B = (c/K) V^2/2 - c/R. So f B is the outer kinetic energy
  minus c/R, and H = Hi(q,u) + f B(Y,V) + T(q,Y).

So the only term of H that depends on V is f B. This was join M1 of the first pass. It is now
shown, given R3.

### 3.2 Lemma S1 (algebra, chemlean)

{F,G}_o = (K/c) sum_i (dF/dY_i dG/dV_i - dF/dV_i dG/dY_i). If neither F nor G depends on V,
each summand has a zero factor, so {F,G}_o = 0
(`outer_bracket_of_two_velocity_free_functions_is_zero`; the constant K/c does not matter).

### 3.3 Lemma S2 (closure, by hand)

Call F *V-free* if dF/dV = 0. Each operation the series uses maps V-free inputs to V-free
outputs:

1. sums, products and scalar multiples: clear;
2. the inner bracket {,}_i: it differentiates only in q, u, and d/dV commutes with these;
3. the outer bracket of two V-free functions: zero by S1;
4. delta^-1, the mean M, and the projection to frequency sigma p: they act on the inner mean
   longitude lambda with Y, V as parameters, and delta is a function of the inner action only;
   so they commute with d/dV;
5. the inner chart changes and the Taylor jets in Q, U: changes of inner variables only;
6. evaluation at Y = e, V = z comes after all differentiation (129 sec 4, "the differentiation
   here precedes evaluation"), so it does not enter.

By induction on the tree of operations: **a term built from Hi and tides alone is V-free.**
(The leaves Hi and T are V-free by 3.1.)

### 3.4 Lemma S3 (tide content, by hand)

Hi depends on the inner action only, and f B on Y, V only. So both are free of lambda, (1-M)
kills both, and {Hi, f B} = 0.

*Claim.* In the normalisation below the cutoff, every generator holds at least one tide leaf,
and every term of the partly normalised Hamiltonian other than Hi and f B holds at least one
tide leaf.

*Proof.* Induction on the order. A term of the transformed Hamiltonian is either a leaf (Hi,
f B or a tide) or a leaf with nested brackets by generators. A generator at a given order is
delta^-1 (1-M) applied to the non-mean part of the terms at that order, after brackets with Hi
are replaced by the homological equation. The terms at that order are leaves or contain a
generator of lower order. Leaves Hi and f B are removed by (1-M). Every other term is a tide or
contains a lower generator, which holds a tide by induction. So the new generator holds a tide.
Then every non-leaf term contains a generator, hence a tide. QED.

*Consequence.* The tide-free part of Z0 is exactly f B (Hi is order zero and not in Z0).

### 3.5 The shape of a contribution (by hand, from R1)

At frequency sigma p every division is exceptional, since {Z0, .} keeps frequency (Z0 has
frequency zero). Iterating the chi equation of R1 gives the Neumann sum

    chi = sum_{n >= 0} (delta^-1 ad_Z0)^n delta^-1 (1-M) H1,

finite at each order. So a term of -{Z0, chi} at frequency sigma p is: an initial term T_init
of H1 at frequency sigma p, then n_div divisions, each followed by one bracket {Z0-term, .}
(the last one being the outer {Z0, chi}). Undoing the low generators then adds brackets with
low generators. By S3 each low generator holds a tide, and that tide is outside T_init, so it
counts in b.

### 3.6 Counting (chemlean)

Let Ji, Jz, Jr be the f B leaves inside T_init, inside the Z0 factors of the chain, and
elsewhere; bz, br the tides inside the Z0 factors and elsewhere outside T_init. Then
J0 = Ji + Jz + Jr, b = bz + br, and by S3 each Z0 factor holds an f B or a tide, so
Jz + bz >= n_div >= j + loss (R2). Hence x >= Ji, and x = 0 gives Ji = 0 and Jr + br = 0
(`extra_bracket_count_is_at_least_the_fB_leaves_inside_the_initial_term`,
`x_zero_forces_no_fB_leaf_inside_the_initial_term`).

### 3.7 Proof of V4

Take b = 0 and x = 0.

1. b = 0: no tide outside T_init. So by S3 every Z0 factor of the chain is f B itself, and by
   3.5 there are no brackets with low generators after T_init.
2. So each chain node is {f B, .}. One operand, f B, holds no tide, so the node is not counted
   in d. Every node counted in d lies inside T_init, with both operands subtrees of T_init.
3. x = 0 gives Ji = 0 (3.6): T_init has no f B leaf. It is built from Hi and tides only, so by
   S2 both operands of every node inside it are V-free.
4. By S1 the outer part of each such node is zero. A term that uses it is zero.

So with b = 0 and x = 0 no nonzero term has d > 0. This is V4 (`rule_v4_in_the_tree_model`).
It is the sentence of 129 sec 7, "the two static tides cannot have a nonzero outer bracket
before any f B bracket", with the bookkeeping made explicit.

**Both hypotheses are used.** With b >= 1 a Z0 factor can be a mean tide; a chain node then
pairs the chain (which holds f B after the first step, so depends on V) with a tide term, is
counted in d, and can be nonzero. With x >= 1 an f B can sit inside T_init and make an outer
bracket there nonzero. So neither hypothesis can be dropped.

## 4. Consequence (C)

**a = 0.** After V1 to V3 and V4, at Delta = 7 exactly R7a and R7b remain
(`with_v4_exactly_r7a_and_r7b_remain_at_a_zero`). V4 removes nothing at Delta 5 and 6, so the
tables of 129 sec 4 are unchanged (asserts). R7a and R7b are then removed by rule V5 of the
seventh-pole leaf (parity, and the Legendre drop mod p whose all-p proof is leaf
`r3-k9-uc-ub-lucas-drop-J3-proof`; not redone here).

**a > 0.** With Taylor cost 5 (as in the seventh-pole leaf), the only row at Delta = 7 is
(r=2, b=0, a=1, L-p=-1, k=1, loss=0, x=0, d=0), row two of 129 sec 7
(`the_a_positive_row_is_the_second_row_of_note_129_sec_7`). It has d = 0, so V4 is not used.
By R4 its function is E/G_sigma. It has a pole at u = +-i only if G_sigma (or, on the reflected
branch, F) vanishes there. In the chart R5 (`g_and_f_at_plus_and_minus_i`, exact, complex numbers
as pairs of real unknowns):

    G(i)  = (N1+P2) + i(P1-N2),       G(-i) = (N1-P2) - i(P1+N2),
    F(i)  = (N1+P2) + i(N2-P1),       F(-i) = (N1-P2) + i(N2+P1).

N and P are real. A zero at u = i means N1 = -P2 and N2 = P1; at u = -i, N1 = P2 and N2 = -P1.
In both cases N.P = N3 P3, and Y.V = 0 gives N.P = 0, so n l = N3 P3 = 0
(`a_zero_of_g_or_f_at_plus_i_forces_nl_zero`, `..._minus_i_...`). That contradicts |nl| > 0
(187 sec 1). So 1/G_sigma is regular at u = +-i and the row has no pole there
(`the_a_positive_row_has_no_pole_at_plus_minus_i`). This replaces the quotation of 187 sec 2
("none at u = +-i") used in the first pass by a proof, given R4 and R5.

If the Taylor cost were 3 (the s^3 band of 129 sec 7), more a > 0 rows would sit at Delta <= 7.
That is not the setting of the seventh-pole leaf, and is not treated here.

## 5. What is and is not shown

By the program (exact): the Jacobi split and the position-only tides (3.1), S1, the counting
(3.6), the enumeration of rows at Delta 5 to 8 before and after V4, the unique a > 0 row, and
the values of G, F at +-i with the conclusion n l = 0.

By hand, here: S2 (closure), S3 (tide content of generators and of Z0), the Neumann shape
(3.5), the node argument (3.7), the case analysis of (A).

By reading: R1 to R5. Of these, R1 and R2 are the setting the task fixes; R4 is the function of
the a > 0 row; R5 is the chart of 187.

**Where a counterexample would have to come from.** Not from the counting. A counterexample
row at Delta = 7, a = 0 would need a V-dependent operand inside T_init that does not come from
an f B leaf. By 3.1 and S2 that would need an operation of the series that is not on the list
in S2, or a series not of the form R1. Neither occurs in 129 as read.

**Caveats added by the adversarial check.**

* The counts b, d, J0 are read as in 129 sec 2: b = all tides not in the initial term, so the
  tide of a low generator (3.5) lies in b. If b were read as only the "remaining" tides of H1
  and not those inside generators, step 1 of 3.7 would need redoing. This reading is join R2.
* V2 as fixed by the task (and as in the seventh-pole program) removes the row r = 2, L = p,
  k = 0 for both values of loss. The second pass of `r2-g6b-order-seven-row` (its sec 2.3)
  argues that this row with loss = 1 is live at Delta = 7. That dispute is not settled here.
  Result (C) holds only with V2 as fixed; it is V2, not V4, that carries this.
* "No pole at u = +-i" for the a > 0 row means 1/G_sigma is regular in u there. Time
  derivatives in T carry factors 1/R (dT/du = R), so derivatives of the row can still have
  poles at u = +-i. How the pole of the row counts against Q7 is as in the seventh-pole leaf,
  and is not re-derived here.

**Not claimed.** No claim about Q7 beyond its rows. This leaf closes the V4 gap, named
`outer_bracket_rule_v4` in the seventh-pole leaf, given R1 to R5. The parameter e of the
seventh-pole program (even, only for b >= 1) is not defined in the notes I read; it only adds
cost, so it changes nothing here.

**Checks run.** `uv run chemlean` on the program: "ok (8 assertions, 15 theorems; resting 11 on
assumptions)". `--sorries` on the program lists nothing. `--sorries` on
`general_theorem.chem.py` (unchanged by this leaf) lists one sorry, `what_is_left_is_open`
(line 328). The test suite and ruff were not run.
