# h4-k5-tie-refutation-carried-to-parent

Lemma id `h4-k5-tie-refutation-carried-to-parent`. Kind: **impossibility, carried to the
parent** — the exact consequence for node H77 (H771 to H774 of [LEAF_B.md](../../LEAF_B.md),
note 187) **if the sigma-symmetric tie cancels**, and the two refutations this carries. Program:
[h4-k5-tie-refutation-carried-to-parent.chem.py](h4-k5-tie-refutation-carried-to-parent.chem.py).

**Joins made by reading, no program checks them** (stated in full in section 3): **M** (the
mirror law on `Sigma`), **NF** (the normal-form pairing and the displayed `(e, m)` pairs), **N**
(`n l = 0` on `Sigma`), **P** (`A = C` on `Sigma`), **E** (the list through difference 6 is
complete), **Z** (the pole data of note 187 sec 2-4), **B4** (note 181 sec 4: each class-flipping
mechanism carries `B = z^2/2 - K`), **Z2K** (note 129 sec 5: `z^2 = 2K` at the constant point,
where `B = 0`). These are reads of the repository's own notes and leaves, not rederived against
any outside source.

**Status: proved-conditional.** The program checks the order-six algebra in both conventions, the
note-187 determinant, the pair-factor law of the three row types, the tautological count table
and the parent arithmetic (18 theorems; `--sorries` lists exactly two named steps, `S_next` and
`M`, both inside the theorem `open_inputs`). It proves:

* **the count is resolved**: the tie sign is *not* the raw count `e - m` (that question is
  ill-posed); the invariant is the **tie parity** `tau = e + m + mu`, where `mu` is the mirror
  parity of the row function, and `tau` is **even for every displayed row**, so no displayed row
  cancels (section 2);
* the implication *if `tau` is odd then C1, C2, C3* (the lemma's core), for either parity of the
  count; and
* C3: the order-six coefficient **does depend on the tie** — the doubling column gives the real
  `8 A (n^2 - l^2)`, the cancelling column the purely imaginary `16 i A n l`, and on `Sigma`
  (`n l = 0`) the cancelling one is `0`.

**What this pass repairs.** The previous pass left `S_count` ("is `e - m` even?") as a raw-count
`sorry` and treated `c = e - m` as the arbiter, with the two note displays differing by one factor
`(sigma i)`. Section 2 shows that question had no answer because it omitted the mirror parity: the
display that books `e = m - 1` is the **mirror-odd** vector row of note 126 (3) / 177 (1), and its
pair factor is `1 - (-1)^(e+m) = 2`, not `0`. So `e - m` is `0` for the apsidal rows and `-1`
(odd) for the vector row, while `tau` is even for all of them. `S_count` is thereby **not a
convention** but a false dichotomy, and the `S_count` `sorry` of the previous pass is gone.

**What this pass does not repair.** The first survivor at difference `>= 7` (`S_next`) is still
open, and the mirror law `M` is still a read. No closure is claimed.

## 1. The claim, exactly

Fix the apsidal family of [note 187](../notes/187-b-apsidal-reflection.md) sec 1. Write
`n = k.N`, `l = k.P`, `R = 1+u^2`, `p(u) = n(1-u^2) + 2 l u`, `m(u) = n(1-u^2) - 2 l u`,
`G = A(1-u^2) + 2 J u`, `F = C(1-u^2) - 2 D u`, with `A = N.g_+`, `C = N.g_-`, `J = P.g_+`,
`D = P.g_-`, `g_s = (1,-s i,0)/2` and `AD + JC = -nl/2`. For a listed row let `e` be the number of
divisions by the inner frequency `sigma p`, `m` the number of real-time derivatives `B0 = D`, and
`mu` the **mirror parity** of the row's base function: `mu = 0` if `Phi_(-sigma)(T) = +Phi_sigma(-T)`
(up to `sigma`-free even factors) and `mu = 1` if the sign is `-`. Put
`tau = e + m + mu` (the **tie parity**).

**The lemma (the implication).** Assume the cancel branch is realised, i.e. `tau` is odd. Then:

* **C1.** On `Sigma` every listed row's pair factor is `0`, so its two signed terms cancel. In
  particular the order-six fixed function **contributes `0`** and its fifth-order pole is absent.
* **C1'.** Separately, the cancelling column of the order-six row at `u = i` is the difference
  combination `A p(i)^2 - C m(i)^2 = 4(A-C)(n^2-l^2) + 8 i (A+C) n l` (section 4); on `Sigma` it is
  `16 i A n l`, and `n l = 0` there, so it vanishes. The note-187 sec 4 determinant
  `8 i n l (n^2-l^2)` vanishes there too.
* **C2.** Note 187 sec 3 and sec 4 produce **no contradiction on `Sigma` through difference 6**:
  the identity of sec 3 reduces to `0 = const`, and the order-six fixed fifth-order pole is
  absent. The first contribution that could survive is at difference `>= 7`.
* **C3.** The statement "the coefficient `8 A (n^2 - l^2)` does not depend on the tie" is
  **false**: the doubling column's `8 A (n^2 - l^2)` and the cancelling column's `16 i A n l` are
  a real and a purely imaginary number, equal only when both vanish.

The two refutations carried are: **(r1)** the refutation of "note 187 closes on `Sigma`"
(conditional on `tau` odd, C1-C2), and **(r2)** the refutation of "the order-six coefficient does
not depend on the tie" (C3), which holds regardless of parity. Section 6 states what H774 needs in
branch (r1). **The realised branch, by section 2, is `tau` even**: the cancel branch is the
counterfactual, and note 187 keeps its argument on `Sigma`.

## 2. The count resolved: the tie parity, not the raw count

This is the pass's main content. The previous pass asked "is `e - m` even?", found the two note
displays disagreeing by one factor `(sigma i)`, and left a `sorry`. That question is ill-posed.

**Three row types, three pair factors (program).** On `Sigma` the scalars are real, so the scalar
ratio is `q = 1`, and the pair factor of a row is decided by the two functions `Phi_+`, `Phi_-` and
the divisions:

* **G-rows** (row 1 `R^2/G_s^3`, row 2 `B0(R/G_s)`, `A_a = R^(2a-2)/G_s^a`, `B_a`): the base
  function carries `G_sigma`, and `G_(-sigma)(Y(T)) = G_sigma(Y(-T))`, so
  `D^m Phi_(-sigma)(0) = (-1)^m D^m Phi_sigma(0)`; the division ratio is `(-1)^e`; the pair factor
  is `1 + (-1)^(e+m)` (`pair_factor_of_a_g_row`). `mu = 0`, `tau = e + m`.
* **`sigma`-free even rows** (the radial row `B0^m(1/R)`; the `D Y3^2/R^5` part of the order-six
  row): the same function for both signs, even in `T`, so `D^m Phi(0) = 0` for odd `m` and only
  even `m` give a nonzero row; the pair factor is `1 + (-1)^e = 1 + (-1)^(e+m)` for even `m`
  (`pair_factor_of_a_sigma_free_even_row`). `mu = 0`, `tau = e + m`.
* **The vector row** of note 126 (3) and note 177 (1), `g_sigma . B0^m V`: on `Sigma`
  `g_(-sigma) = gamma g_sigma` and `V(-T) = -gamma V(T)`, so `Phi_(-sigma)(T) = -Phi_sigma(-T)`; the
  derivative ratio is `-(-1)^m`, the pair factor is `1 - (-1)^(e+m) = 1 + (-1)^(e+m+1)`
  (`pair_factor_of_the_vector_row`). `mu = 1`, `tau = e + m + 1`.

**The displays and their `tau` (program, `no_listed_display_cancels`).** Reading the displayed
`(e, m)` pairs:

| display | row | `e` | `m` | `mu` | `tau` |
| --- | --- | --- | --- | --- | --- |
| note 129 (3) | radial `B0^(j+1)(1/R)` | `j+1` | `j+1` | 0 | `2j+2` |
| note 129 (4) | `D Y3^2/R^5` (order six) | `j` | `j` | 0 | `2j` |
| note 127 (1) | `B0^j Q_sigma` | `j` | `j` | 0 | `2j` |
| note 126 (3) / 177 (1) | `g_sigma . B0^j V` (companion display; **not** a note-187 row) | `j-1` | `j` | 1 | `2j` |

Every `tau` is even. So **every displayed row doubles and none cancels**. The note-187 rows are the
mirror-even ones (`mu = 0`), all booked with `e = m`; the last table row is the mirror-odd companion
of note 126 (3) / 177 (1), which the sibling
[h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md) records as
**outside** note 187's list (used here only to show that `e - m` alone is not the invariant). The raw
count is `0` for the apsidal rows and `-1` (odd) for the vector row; the one-factor-`(sigma i)`
discrepancy between the note 127/129 family (`e = m`) and the note 126/177 family (`e = m - 1`) is
exactly the mirror-parity offset, `e - m = mu (mod 2)`.

**Why the raw count is not the invariant (program, `the_raw_count_is_not_the_invariant`).** Take
any row with `e - m` odd. If it is a G-row its pair factor `1 + (-1)^(e+m)` is `0`: it cancels. If
it is the mirror-odd vector row its pair factor `1 - (-1)^(e+m)` is `2`: it doubles. The same raw
count gives the opposite verdict on the two types, so `e - m` alone does not decide the tie. The
displays with `e - m` odd are exactly the mirror-odd ones, and there `mu` restores `tau` even. This
is the precise sense in which the previous pass's `S_count` "convention" was a false dichotomy: the
display with `e = m - 1` is a *different* row type, and its extra `(sigma i)` is the mirror sign.

**Consequence.** `tau` is even on every listed row, so the cancel branch `tau` odd is **not
realised**: every listed row doubles, and note 187 sections 3-4 keeps its argument on `Sigma`. This
is the strategy's first outcome, "confirms `S_count = even`, making strategy 1 useful", in its
well-posed form. The resolution rests on the mirror law **M** (section 3) and on the displayed
`(e, m)` pairs (**NF**); it is not a free choice of convention. It agrees with the count-free
reality-parity route (section 7) and with the sibling
[h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md), which derives the
same `e = m` for the mirror-even rows and records the mirror-odd companion.

## 3. Sources, with read / quoted status

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 5 | **read in full** |
| Note 129 sections 1 to 7 | **read in full** |
| Note 130 sections 1 to 4 | **read** (the row table, `A_a`/`B_a`, the differences `4+a delta`, `5+a delta`) |
| Note 181 sections 2, 4 and 5 | **read** (the row table; "one extra derivative and its factor `-A/(sigma i)`"; the `B`-carrying mechanisms) |
| Note 126 sections 1 and 2 | **read** (the recurrence, the bracket count, the `(sigma i)^(1-j)` display) |
| Note 127 section 1 | **read** (formula (1), `(-A)^j (sigma i)^(-j) B0^j Q_sigma`) |
| Note 177 section 1 | **read** (the `(sigma i)^(-j)` display and `v_j = B0^j V`) |
| Notes 74, 122, 124, 125, 128, 185, 186 | **only quoted**, through the leaves below |
| `r2-g6b-sigma-symmetric-set-classification`, `r3-k5-tie-single-convention-derivation`, `r3-k5-tie-reality-parity-principle`, `r3-k5-tie-cancel-branch-next-order`, `r3-k5-tie-pole-comparison-on-G-eq-F`, `r3-k5-tie-n1-zero-order-six-audit`, `r3-k5-tie-wieferich-per-prime-audit`, `h4-k5-tie-division-count-rederivation`, `h4-k5-tie-cancel-branch-survivor`, `h4-k5-tie-first-survivor-pole-ladder`, `h4-k5-tie-clock-t-even-intrinsic`, `h4-k5-tie-frequency-swap`, `h4-k5-tie-symmetry-verdict` | **read** |
| H-ROUND3.md, H-README.md, LEAF_B.md H/H6/H7 | **read** |
| Murray and Dermott, Arnold-Kozlov-Neishtadt, Herman | **not read**, not used |

### The joins (reads)

* **M. The mirror law on `Sigma`.** `Y(-T) = gamma Y(T)`, `V(-T) = -gamma V(T)`, `g_- = gamma g_+`,
  `h_- = h_+` (Sigma leaf sec 2 Theorem 1 for the classification, sec 5 for `Y(-T) = gamma Y(T)` and
  `G_sigma(-T) = G_{-sigma}(T)`; the leaf's own header marks its tie *decision* a round-2 gap, and
  only the mirror identity, not that decision, is used here). Hence for a base function carrying
  `G_sigma`,
  `Phi_(-sigma)(T) = Phi_sigma(-T)` (mirror-even); for `g_sigma . V`, `Phi_(-sigma)(T) =
  -Phi_sigma(-T)` (mirror-odd); for a `sigma`-free even function, `Phi_- = Phi_+`. The **sign** in
  each case is the `mu` of section 2.
* **NF. The normal-form pairing.** The residue is the normal-form solution
  `chi = delta^-1[(1-M)H_1 + {Z_0,chi}]`, `f J = Z_0 + M H_1 - {Z_0,chi}` (note 126 sec 1, note 129
  sec 2, 4), in which each `f B` bracket is one division and one real-time derivative; the displayed
  `(e, m)` pairs of section 2 are read from notes 129 (3),(4), 127 (1), 126 (3), 177 (1), 181 sec 2.
* **N. `n l = 0` on `Sigma`.** `Sigma = Sigma_l u Sigma_n`, `Sigma_l = {Y.V=0, l=0, r.rdot=0,
  N2=0}`, `Sigma_n = {Y.V=0, n=0, r.rdot=0, N2=0}` (classification leaf sec 4).
* **P. `A = C` on `Sigma`.** `A = C` is exactly `N2 = 0`, a defining equation of both branches
  (note 129 (4), note 187 sec 4, classification leaf sec 5-6).
* **E. The enumeration.** The list of note 130 sec 1 / note 129 sec 4 is complete through
  difference 6.
* **Z. The pole data.** The functions `R^2/G^3`, `B0(R/G)`, `1/R`, `A_a`, `B_a`, `D Y3^2/R^5` and
  their pole orders are as in notes 130 sec 3 and 187 sec 2-4. The radius is even in time on the
  central inverse-square solution with `Y.V = 0` initially (`R = 1+u^2` with `u+u^3/3` odd, note 187
  sec 2), so `D^m Phi(0) = 0` for odd `m` on the `sigma`-free even rows.
* **B4. The `B`-carrying class flips.** Note 181 sec 4: an inner `Z_2` or inner `Z_4` cancels its
  division and costs two or four extra orders, and an outer `Z_4` costs two extra; "all three
  carry `B`", and `B` is zero at the radial-energy point `z^2 = 2K`. So a class-flipped survivor of
  section 6 carries `B`.
* **Z2K. `z^2 = 2K` at the constant point.** Note 129 sec 5: if `J` vanishes, the leading order
  forces `z^2 = 2K` at the constant point of the apsidal arc. Hence `B = z^2/2 - K = 0` there.

## 4. The order-six coefficient in both conventions (program)

`p(i) = 2 n + 2 i l`, `m(i) = 2 n - 2 i l`, so `p(i)^2 = 4(n^2-l^2) + 8 i n l` and
`m(i)^2 = 4(n^2-l^2) - 8 i n l` (`order_six_values_at_the_critical_points`). The two signed
columns of the order-six row are weighted by `A = N.g_+` and `C = N.g_-`:

* **doubling column** (the two signs add, `sum_combination_at_i`):
  `A p(i)^2 + C m(i)^2 = 4(A+C)(n^2-l^2) + 8 i (A-C) n l`; on `Sigma` (`A = C`) this is the real
  `8 A (n^2-l^2)` (`sum_combination_on_sigma_is_8_A_n2_minus_l2`), nonzero when `A != 0` and
  `n^2 != l^2` (`pair_sum_survives_on_sigma`).
* **cancelling column** (the two signs subtract, `difference_combination_at_i`):
  `A p(i)^2 - C m(i)^2 = 4(A-C)(n^2-l^2) + 8 i (A+C) n l`; on `Sigma` this is the purely imaginary
  `16 i A n l` (`difference_combination_on_sigma_is_16_i_A_nl`), which is `0` because `n l = 0`.

**Correction over the previous pass.** The previous pass reached `16 i A n l` by specialising the
doubling formula `4(A+C)(n^2-l^2) + 8 i (A-C) n l` to `C = -A`. That is one of two readings; the
correct object is the **difference column**, valid for every `A, C`, and it is the one the cancel
branch carries. Both readings happen to give `16 i A n l` (at `C = -A` the sum column has zero real
part and imaginary part `16 i A n l`; at `A = C` the difference column does), but the difference
column is the derivation.

**C3 (`order_six_coefficient_depends_on_the_tie`).** `8 A (n^2-l^2)` is real and `16 i A n l` is
purely imaginary; they are one complex number only if both vanish. With `A != 0` the second forces
`n l = 0`, and then the first forces `n^2 = l^2`, hence `n = l = 0`, excluded by the tilt bound
`rho^4 = (n^2-l^2)^2 + (2nl)^2 >= mu^2` (note 187 sec 1). So "the coefficient `8 A (n^2-l^2)` does
not depend on the tie" is false: the real coefficient is exactly what doubling buys, and the cancel
branch replaces it by `16 i A n l`, dead on `Sigma`.

**The determinant (`note_187_determinant_is_8_i_n_l_n2_minus_l2`).** Note 187 sec 4 avoids the
fifth-order pole at both `u = +-i` by solving `(n+i l)^2 A + (n-i l)^2 C = 0`,
`(n-i l)^2 A + (n+i l)^2 C = 0` (these are the two critical-point values of the sum column, since
`p(i)^2 = 4(n+i l)^2`, `m(i)^2 = 4(n-i l)^2`). The determinant is `(n+i l)^4 - (n-i l)^4`. With
`(n +- i l)^4 = re +- i im`, `re = n^4 - 6 n^2 l^2 + l^4`, `im = 4 n l (n^2-l^2)`, the real parts
cancel and the determinant is `2 i im = 8 i n l (n^2-l^2)`, as the note states. It **vanishes on
`Sigma`** (`n l = 0`, `determinant_and_difference_vanish_on_sigma`): `Sigma` is exactly the boundary
where note 187's hypothesis `|n l| >= m_y > 0` fails, and the determinant, not the pole
coefficient, is what that hypothesis protects.

## 5. The uniform cancel and C2 (program)

By the pair-factor law of section 2, a listed row on `Sigma` cancels iff `tau` is odd and doubles
iff `tau` is even, and `tau` has a single parity class shared by rows 1, 2, radial, `A_a`, `B_a` and
the order-six row (**NF**, **E**). So if `tau` is odd every listed row contributes `0` on `Sigma`
at once (`cancel_branch_kills_every_listed_row`). Then the identity of note 187 sec 3,
`c_1 R^2/G^3 + c_2 (a/R) d(R/G)/du + c_3 a d(1/R)/(R du) = const`, becomes `0 = const`, and at order
six the fixed fifth-order pole is absent (C1, C1'). Therefore

    note 187 sections 3-4 produce NO contradiction on Sigma through difference 6.   (C2)

The first contribution that could survive is at difference at least 7 (`S_next`).

## 6. What H77 (H774) requires in the cancel branch

The parent is H77 (note 187): the inverse-power lower bound at launch and the sec 5 sign/limit
alternatives, driven by the contradiction of note 187 sec 3-5.

* **Realised branch (`tau` even, section 2).** The tie doubles on `Sigma`; the identity of note 187
  sec 3 keeps its nonzero row scalars; the order-six pole is `8 A (n^2-l^2)`, nonzero. The pole
  comparison runs on the single quadratic `G = F` (classification leaf sec 6;
  [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md), a complete
  characteristic-0 hand proof given its textbook sorries `S1`, `S2`). So **H774 needs no survivor**;
  it still needs the nonzero row scalar (`c1, c2` not both zero, note 181) and the transfer to
  `F_p`. Reality/parity makes this branch the realised one (section 7), and the tie doubles because
  the clock is `T`-even.
* **Counterfactual (`tau` odd).** C2 removes the engine on `Sigma` through difference 6, so H774
  would require **one of**:
  1. **A survivor at difference `>= 7` with a nonzero scalar.** By
     [r3-k5-tie-cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md) sec 4 the survivor
     is `B0` of a listed function. It is a **G-row** class flip (one more derivative, the same
     divisions): a `sigma`-free even row cannot be it, since its `D^m Phi(0) = 0` for the odd `m`
     the flip produces (section 2). By note 181 sec 4 each cheap class-flipping mechanism (inner
     `Z_2`, inner `Z_4`, outer `Z_4`) **carries the binding `B = z^2/2 - K`**, which is `0` at the
     constant point `z^2 = 2K`
     (`class_flipped_survivor_carries_B_and_dies_at_the_constant_point`). So the natural survivor
     **dies exactly where note 187 compares poles**. The exact difference (`7`, `8`, `9` or `10`;
     inequality (2) of note 130 bounds the listed rows by difference `6`,
     `first_survivor_is_at_difference_at_least_seven`) and leading scalar are `S_next`. The exact
     missing input is thus either a survivor with a nonzero scalar at the constant point — which
     the `B`-carrying mechanism does not give — or a different comparison point.
  2. **A different symmetry.** A set, or an argument, on which the signed pair does not cancel.
     The reality/parity principle is exactly such an argument: it fixes the tie sign as the
     `T`-parity of the clock, `+1`, so the rows double independently of the count. This is why the
     counterfactual is not the realised branch.

**Do not claim closure.** In the realised branch the order-six step stands, but the pole
comparison's nonzero-scalar input and the transfer to `F_p` are read, not re-derived here. In the
counterfactual the parent is open until `S_next` is discharged. Nothing here proves or refutes the
physical H77 assertion; a formal obstruction on `Sigma` would refute note 187's **method**, not the
physical orbit statement (symmetry-verdict leaf sec 9).

## 7. `N1 = 0`, Wieferich, pole comparison, reality / parity, degenerate launches

* **`N1 = 0` is not on `Sigma`.** On `Sigma`, `N2 = 0` and `N1^2 = 1 - n^2 >= mu`, so `N1 != 0`.
  The phase `N1 = 0` is h77's second phase; there the order-six numerator is `8 i A n l` at
  `u = i`, with the fifth-order pole `n l N2/(4i) != 0` at both `u = +-i` **provided
  `n l N2 != 0`** ([r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md)
  sec 3, whose claim carries exactly that hypothesis). The order-six contradiction survives there
  for any radial multiple; the tie sign is bypassed. This does not change the cancel-branch
  consequence on `Sigma`; the degenerate launch set around `U_a` (`n l -> 0`) stays open and is
  **not** discarded.
* **Wieferich primes.** The radial column's scalar is `kappa_p e_1(t^p)` at a selected prime
  ([r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)). The round-2
  claim "`c_+ - c_-` is nonzero at all large primes" is **false**: `N1 = 0` makes the radial scalar
  zero at every prime, and Wieferich primes (`p = 1093` for `alpha = 1/3`) make it zero when
  `N1 != 0`. **Consequence:** the radial column is optional; the order-six pole is the fixed term
  `8 A (n^2-l^2)` (or `n l N2/(4i)` at `N1 = 0`), independent of the radial scalar, so note 187
  survives this refutation (r1 does not follow from it). A zero or Wieferich radial scalar does not
  touch the tie parity `tau` (section 2), which is structural.
* **Pole comparison.** On `Sigma`, `F = G` with two simple zeros, neither at `u = +-i`; the cubic
  and double pole coefficients are nonzero. The order-six fifth-order pole `8 A (n^2-l^2)` is
  nonzero. This is the pole-comparison leaf's part (i), a complete characteristic-0 hand proof
  given its textbook sorries and the `Sigma` identity. In the cancel branch the survivor's pole
  ladder is Lemma PC of
  [h4-k5-tie-first-survivor-pole-ladder](h4-k5-tie-first-survivor-pole-ladder.md), but it is
  inactive at the constant point (section 6).
* **Reality / parity.** The clock `J` is `T`-even and `O(3)`-invariant, so `J_{N,-p} = J_{N,p} o T`
  ([h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md),
  [h4-k5-tie-frequency-swap](h4-k5-tie-frequency-swap.md),
  [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md)); at a symmetric
  launch `T x0 = g x0`, hence `J_{-p}(x0) = J_p(x0)` and reality makes the pair `2 J_p(x0)`. So the
  **complete residue doubles for every order and every derivative count**, with no count at all.
  This agrees with `tau` even (section 2) and is the "different symmetry" of section 6(2).
* **Degenerate launches are kept.** Every statement above holds on all of
  `Sigma = Sigma_l u Sigma_n`, including the corner cases `l = 0` (`Sigma_l`), `n = 0` (`Sigma_n`)
  and the apsidal corners; the mirror law `M` holds on all of `Sigma`. The degenerate sets that are
  **not** `Sigma` — `U_a` (`n l -> 0`, `N1 = 0`), `U_b` (`n^2 = l^2`, `N2 = 0`) and `U_c`
  (low-spin plunge) — are not covered by this leaf and are **not** discarded; they are named open in
  H-ROUND3 k5/k9. In particular the corner `{n l = 0, N1 = 0}` is the one phase the sibling
  [h4-k5-tie-cancel-branch-survivor](h4-k5-tie-cancel-branch-survivor.md) sec 7 identifies as a
  genuine cancel phase, where a G-degree parity `(-1)^(p+d)` replaces `tau`; note 187's hypothesis
  `|n l| >= mu` fails there, so the parent is outside note 187 rather than closed or refuted at
  that corner, and it stays open. Nothing here supposes a launch is non-degenerate.

## 8. What is proved, and what is not

**Proved (hand plus program).**

* The tie-parity law: a listed row on `Sigma` doubles iff `tau = e + m + mu` is even, cancels iff
  odd, with the three row types' pair factors `1 + (-1)^(e+m)`, `1 + (-1)^e`, `1 - (-1)^(e+m)`
  (`pair_factor_of_a_g_row`, `pair_factor_of_a_sigma_free_even_row`,
  `pair_factor_of_the_vector_row`).
* The count resolved: `tau` is even for every listed display, so no listed row cancels
  (`no_listed_display_cancels`); the raw count `e - m` is not the invariant, because the mirror-odd
  vector row has `e - m` odd yet doubles (`the_raw_count_is_not_the_invariant`).
* The order-six algebra in both conventions, the determinant `8 i n l (n^2-l^2)` and the vanishing
  of both on `Sigma` (`sum_combination_at_i`, `difference_combination_at_i`,
  `sum_combination_on_sigma_is_8_A_n2_minus_l2`, `difference_combination_on_sigma_is_16_i_A_nl`,
  `note_187_determinant_is_8_i_n_l_n2_minus_l2`, `determinant_and_difference_vanish_on_sigma`).
* C3 (`order_six_coefficient_depends_on_the_tie`) and the survival of the doubling pole
  (`pair_sum_survives_on_sigma`).
* C2: under `tau` odd every listed row contributes `0` on `Sigma`
  (`cancel_branch_kills_every_listed_row`).
* The class-flipped survivor carries `B` and dies at `z^2 = 2K`
  (`class_flipped_survivor_carries_B_and_dies_at_the_constant_point`); inequality (2) bounds the
  listed rows by difference 6, so the survivor sits at difference at least 7
  (`first_survivor_is_at_difference_at_least_seven`).

**Not shown (reads and open statements; the two program sorries are named).**

* **`S_next`** (program sorry): the first survivor at difference `>= 7`, its `(e, m)` parity and
  leading scalar. By the siblings it is `B0` of a listed function, carries `B`, and dies at the
  constant point; moot if `tau` is even, which section 2 shows it is.
* **`M`** (program sorry): the mirror law on `Sigma` and the sign it fixes in each row type. Read
  from the Sigma leaf, not rederived here. Section 2's count resolution rests on `M` and on the
  displayed `(e, m)` pairs (**NF**).
* **NF** and the joins `N`, `P`, `E`, `Z`, `B4`, `Z2K` are reads, not re-derived against an
  outside source.
* The reality-parity route is cited, not re-derived here.
* The pole comparison's nonzero row scalar (`c1, c2` not both zero), its transfer to `F_p`, and the
  `H6` shrinking barrier of note 185 (needed by H77 sec 5) are read only.

Under the strict closure rule this leaf is **not closed**: the joins are read (`M`, `NF`, `N`, `P`,
`E`, `Z`, `B4`, `Z2K`) and `S_next` is open. The honest position: the count is resolved (`tau` even for every
listed row), so the cancel branch is the counterfactual; the implication "if `tau` is odd then C1,
C2, C3" is proved; and if `tau` were odd, note 187 would lose on `Sigma` through difference 6, the
first survivor being `B0` of a listed function at difference `>= 7` that carries `B` and dies at the
constant point, with the exact missing input a survivor with a nonzero scalar at the constant point
or the time-reversal symmetry.

## 9. Program and checks

```sh
uv run chemlean     three_bodies/leaves/h4-k5-tie-refutation-carried-to-parent.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-refutation-carried-to-parent.chem.py
```

`chemlean` prints `not finished (18 theorems; resting 1 on sorry, 4 on assumptions)`. `--sorries`
lists exactly two steps, both in the theorem `open_inputs`: `S_next` (the first survivor at
difference `>= 7`, its parity and leading scalar) and `M` (the mirror law on `Sigma` and the sign
it fixes). The four theorems resting on assumptions are the `given` hypotheses of the algebra
(`order_six_coefficient_depends_on_the_tie`, `pair_sum_survives_on_sigma`,
`determinant_and_difference_vanish_on_sigma`,
`class_flipped_survivor_carries_B_and_dies_at_the_constant_point`); these are the hypotheses of the
algebra, not new gaps. `--sorries` on the previous pass listed `S_count` and `S_next`; `S_count` is
now resolved (section 2) and no longer a sorry.

Ruff on this one file reports only `E741` (`l` as a math variable, matching every sibling leaf), and
the file is `ruff format` clean. Negative controls: flipping the sign of the vector row's pair
factor, or of the difference column's `(A-C)` coefficient, makes chemlean report the corresponding
theorem false. No float arithmetic appears in the program (exact rational/symbolic only); no float
run is used as proof. `--sorries` on `general_theorem.chem.py`, the full test suite and repo-wide
ruff were not run; those belong to the final judge. Only the two owned files were written; no
round-1/2/3 leaf, chemlean, or other worktree was touched; nothing was committed.
