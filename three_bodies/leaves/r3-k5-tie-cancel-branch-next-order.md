# r3-k5: the tie-cancel branch on Sigma, what survives

Lemma `r3-k5-tie-cancel-branch-next-order` (serves G6b tie sign on Sigma, kind new-math).
Program: [r3-k5-tie-cancel-branch-next-order.chem.py](r3-k5-tie-cancel-branch-next-order.chem.py).

**Status: reduced.** The premise of the task is corrected (section 3). The next
surviving order and its scalar are **not** determined here. Two named sorries stay
(S_count, S_next), and section 6 states them as smaller precise statements. Nothing
here proves that note 187 closes on Sigma in the cancel branch, and nothing refutes it.

The program has 10 theorems. `chemlean` prints "not finished (10 theorems; resting 1 on
sorry, 1 on assumptions)". `--sorries` lists S_count and S_next, both inside one theorem.
I did not run `--sorries` on `general_theorem.chem.py`, the test suite or ruff.

## Joins by reading, and sources

Joins that no program checks:

* **F. Form of a signed term.** At the constant point a row is, for each sign sigma,
  `kappa_sigma (sigma i)^e D^m Phi_sigma(0)`. Here e is the number of divisions by the
  inner frequency, m the number of real-time derivatives, and `kappa` is real and equal
  for the two signs on Sigma (the scalars h, E and e.g are real and tie on Sigma). Read
  from notes 129 (3), (4), 181 sec 2 and the leaves r2-g6b-sigma-symmetric-set-classification
  sec 5-6 and r3-k5-tie-single-convention-derivation sec 2-5.
* **M. Mirror.** On Sigma, `Phi_-(T) = Phi_+(-T)` for rows that carry G_sigma, and
  `Phi_- = Phi_+` with `Phi_+` even for the radial row and the order-six row. This is
  Theorem 1-3 and sec 5 of the Sigma leaf (proved there from Newton's equations, uniqueness
  and the Gram condition). I use it, I do not redo it.
* **P. Pole data.** The functions R^2/G^3, B0(R/G), A_a, B_1, B0(1/R) and
  D Y3^2/R^5 and their pole orders are as in notes 130 sec 3 and 187 sec 2-4.
* **E. The enumeration.** That the list in note 130 sec 1 (the table of (r, b, k, L, J0,
  loss, difference)) and note 129 sec 4 is complete up to difference 6.

Sources:

| Source | Status |
| --- | --- |
| Notes 129 sec 3-5 and sec 7, 130, 181, 187 | read |
| Leaves r2-g6b-sigma-symmetric-set-classification, r2-g6b-order-seven-row (headers and statements), r3-k5-tie-single-convention-derivation, r3-k5-tie-reality-parity-principle | read |
| Note 127 sums, notes 74, 124, 126, 128 | only quoted through the above. Nothing rests on them beyond F and E |
| Murray and Dermott, Arnold-Kozlov-Neishtadt | not read, not used |

An exact sympy check (scratch space, not committed) is **evidence, not proof**. It is in
section 2.

## 1. Setting and the question

Take a launch on Sigma = Sigma_l u Sigma_n. The task supposes the verdict of the
convention leaves is: the signed terms of rows 1 and 2 cancel, so their eps is 0 on Sigma
(the sum factor is 1 + (-1)^(e+m) = 0). It asks for the first difference above 2p+3j at
which a non-cancelling contribution with a nonzero scalar occurs, its function, and
whether the pole comparison of note 187 sec 3-4 closes. It also says the order-six pole
8A(n^2-l^2) does not depend on the tie.

## 2. Theorem 1 (the parity law for every row), proved from F and M

For every row of the lists of notes 129 sec 4, 130 sec 1-2, 181 sec 2 and 187 sec 2-4, on
Sigma the minus term is `(-1)^(e+m)` times the plus term, and the pair sum is

    (1 + (-1)^(e+m)) * kappa_+ (i)^e D^m Phi_+(0).

*Proof.* Rows with G: `Phi_-(T) = Phi_+(-T)`, so `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`.
The division factors are `(-i)^e` and `i^e`, ratio `(-1)^e`. Rows with an even function:
`Phi_- = Phi_+`. Then `D^m Phi_+(0) = 0` for odd m, so only even m count, and for even m
the ratio `(-1)^e` equals `(-1)^(e+m)`. (Chem:
`pair_factor_of_a_row_with_G`, `pair_factor_of_an_even_row`.) QED

The sum depends only on the parity of e + m (for e = m + c, only on c mod 2), and not on
the row, the function or the harmonic (`no_row_is_special_when_all_rows_have_e_equal_m`).

*Exact check (evidence).* Sigma_l with A = 3/5, J = -2i/5, n = 4/5, l = 0, a = 1.
The pair sums of `(s i)^e D^m Phi_s (0)` for m = 0..4 were computed with sympy over
the rationals:

| function | e = m | e = m + 1 |
| --- | --- | --- |
| R^2/G^3 | 250/27, -1000/27, 8500/81, -14000/243, -566000/243 | all 0 |
| 1/R | 2, 0, 4, 0, 80 | all 0 |
| Y3^2/R^5 | 32/25, 0, 448/25, 0, 23552/25 | all 0 |
| B0(R/G) with m extra derivatives | all 0 | -40/9, -40/27, 640/27, ... |

B0(R/G) already contains one derivative, so its total count is m + 1, and its row is
doubling at e = m + 1 as the law says. The numbers agree with the parity law and with the
earlier leaf. They do not say which of e = m or e = m + 1 the physics has.

## 3. The premise corrected: cancel cannot be partial

**Task premise (false as stated).** "Rows 1 and 2 cancel, yet the order-six term
8A(n^2-l^2)/R^5 survives with a coefficient that does not depend on the tie."

By Theorem 1 the pair factor is 1 + (-1)^(e+m) for the order-six row too. In the notes
the order-six row has e = m = j (note 129 (4): `(-1/(sigma i))^j B0^j`), and rows 1, 2 have
e = m as well. So:

* if the notes' count holds, rows 1 and 2 **double**, the order-six row doubles, and
  there is nothing to repair (this is the verdict of the leaf
  r3-k5-tie-single-convention-derivation, conditional on J3);
* if the true count is one off (e = m + 1 for all of them), rows 1, 2 cancel **and so do
  the radial row, A_a, B_a and the order-six row**.

A split (rows 1, 2 cancel, order-six survives) needs a different (e, m) parity for the
order-six row than for rows 1 and 2. Nothing in the notes gives one. All of them count
one division per B0, and the order-six function arises by the same bracket-and-division
steps as the rest (note 129 sec 4, "each acts by -B0 ... each division is by sigma i p").

**The order-six pole in the cancel branch.** With Y3(u) = n(1-u^2) + 2lu at u = i,
`Y3(i)^2 = 4(n^2-l^2) + 8i nl` and `Y3(-i)^2` is its conjugate. With weights A = C:

* doubling: sum = 8A(n^2-l^2) (real), the pole of leaf r2 sec 6;
* cancelling: difference = 16 i A nl, **which is zero on Sigma** since nl = 0
  (Chem: `order_six_pole_sum_and_difference`,
  `cancelling_convention_kills_the_order_six_pole_on_sigma`).

So "the coefficient does not depend on the tie" is **false**. The coefficient 8A(n^2-l^2)
holds only in the doubling convention. In the cancelling convention it is
16 i A nl = 0 on Sigma. This is also what the sympy table gives for Y3^2/R^5 with
e = m + 1.

**Corrected statement.** Let c = e - m mod 2 be the common parity class of all rows in
the lists of 129, 130, 181. Then either (c even) every listed row doubles and note 187 sec
3-4 runs on one quadratic G = F with its listed scalars, or (c odd) every listed row
cancels on Sigma and the notes' list of contributions through difference 6 is **empty**
on Sigma. The two cases are a single sign, and it is the open join S_count.

## 4. What a survivor must look like in the cancel branch

Suppose c is odd for the notes' list. A term survives on Sigma only if its true
(e, m) has e + m even. Compared with the cancelled listing there are exactly two ways:

1. **One more derivative, the same number of divisions.** The function is B0 applied to a
   listed function (the table below). The extra B0 is not tied to a division, so it
   does not cost three orders as a division does. But the notes (181 sec 4) show such a
   derivative without a division comes with the factor B, which is zero at the radial-
   energy point z^2 = 2K, or with an inner bracket of cost two or four. I did not
   settle what multiplies it.
2. **One fewer division, the same number of derivatives.** The function is a listed
   function. The order is then lower by a multiple of three, so such a term would sit in
   a place where the notes' enumeration has no entry (all listed entries have e = m + 1
   in this branch, and there is no cheaper entry). If it existed it would already be in
   the enumeration (E). So this way adds nothing.

Hence (given E), the only survivors are of the first kind. Their functions on Sigma, with
pole orders. Here u1, u2 are the two simple zeros of G (G = F on Sigma, none at u = +-i),
R = 1 + u^2, B0 = (alpha/R) d/du:

| survivor function | pole order at u1 | pole order at +-i |
| --- | --- | --- |
| B0(R^2/G^3) | 4 | none (R^2 vanishes to order 2 at +-i, one B0 gives a pole of order at most 1 if the derivative at +-i is nonzero) |
| B0^2(R/G) | 3 | 3 (B0(R/G) has a simple pole there, each B0 adds 2) |
| B0(R^(2a-2)/G^a) | a + 1 | none for a >= 2, from the zero of order 2a-2 at +-i |
| B0^2(1/R) | none | 5 |
| B0(Y3^2/R^5) | none | 7 (but see the next paragraph) |

The entries at +-i for the first and third rows are bounds, not exact orders. The load-
bearing data are the orders at u1 (Lemma PC, section 5) and the radial row. Section 4 is
hand reasoning from the lists of the notes, not a proof: the claim "type 2 adds nothing"
uses that the enumeration E is complete, which is the join E.

**On the order-six term specifically.** Under c odd there is no order-six survivor of
type 1 at difference 6. The first possible shifted order-six term is B0(Y3^2/R^5), with
a pole of order 7 at +-i. It is odd in T on Sigma (Y3^2/R^5 is even), so its pair sum
vanishes at the constant point as well (an odd derivative of an even function). So it
does not survive either, and the order-six family has no representative in the cancel
branch at all. Only the functions with a G (not the even ones) can survive the shift.

## 5. Pole comparison for a survivor, proved conditionally

**Lemma PC (proved, char 0).** On Sigma let u1 be a simple zero of G with R(u1) != 0 and
G'(u1) != 0. For f_a = R^(2a-2)/G^a and k >= 0, `B0^k f_a` has a pole of exact order
a + k at u1 with leading coefficient

    c_a (-alpha/R(u1))^k a (a+1) ... (a+k-1)  (nonzero).

*Proof.* Induction on k: B0 = (alpha/R) d/du turns `c (u-u1)^(-q)` into
`(-q) c (alpha/R(u1)) (u-u1)^(-q-1) + ...`. (Chem: `pole_ladder_at_a_simple_zero_of_G`.)
The same line for B0(R/G) and for R^2/G^3 (the case a = 3, no R power cancellation since
R(u1) != 0). At u = +-i: `B0^k (1/R)` has order 1 + 2k, by the recursion of
`pole_ladder_at_the_critical_points`. QED

**Consequence (proved).** In any finite relation `sum c_i S_i = constant` among
survivors S_i of section 4, those with maximal pole order at u1 are compared first. If
the top order at u1 is attained by exactly one S_i with nonzero scalar, that coefficient
vanishes, and then the next. The same holds at u = +-i for the radial row. This is the
argument of 187 sec 3, using only that the survivor's scalar is nonzero. So **the pole
comparison closes for the survivors of section 4 provided** (i) at least one survivor has
a nonzero scalar at all sufficiently large selected primes, and (ii) the active survivors
do not share both pole orders (u1 and +-i) in a way that allows a cancellation. (ii) holds
for any set with distinct leading orders. A set with two survivors of the same top order at u1 (for example B0(A_a) and A_(a+1),
both of order a + 1) must be separated by their data at +-i, which I did not compute.

Neither (i) nor the order at which a survivor first occurs is established here.

## 6. Smaller precise statements

* **S_count.** On Sigma, for the rows 1, 2, radial, A_a, B_a and the order-six row of
  notes 129-130, 181 the number e of divisions by sigma p and the number m of real-time
  derivatives satisfy e - m even. It is a join by reading (J3 in
  r3-k5-tie-single-convention-derivation). To settle it, rederive the row-one and row-two
  sums of note 127 sec 3-4 with the division count kept, not quoted. If true, this lemma
  is **vacuous** (rows double and 187 runs on the single quadratic). If false, the cancel
  branch holds for all listed rows including the order-six row at once (section 3).
* **S_next.** In the cancel branch, enumerate the terms of inequality (2) of note 130
  (and the extra columns r = 2 with a bracket d1, or b >= 1) above difference 6, with
  their (e, m) parity from the bracket count, and find the first one with e - m even
  and nonzero scalar. Its function is then B0 of a listed function, by section 4. I did
  not run this: it needs the bracket tables of note 126 and the sums of note 127.
* **PC for the survivors.** Given S_next gives a survivor with a nonzero scalar, Lemma PC
  and the consequence of section 5 give the closing of the pole comparison, with the
  extra B0 changing only the pole orders.

## 7. What is proved and what is not

Proved (by hand, with chemlean for each finite or polynomial step):

* Theorem 1, the pair factor 1 + (-1)^(e+m) on Sigma for G-rows and even rows, given F, M.
* The cancel branch is **uniform**: it kills rows 1, 2, radial, A_a, B_a and the
  order-six row together (given the notes' parity-class equality). The task's claim that
  the order-six pole survives and is independent of the tie is false. In the cancel
  branch it is 16 i A nl = 0 on Sigma.
* Lemma PC, the pole ladder at u1 and +-i.

Not shown:

* S_count (the sign itself) and S_next (the first survivor, its order and scalar).
* The answer to "first difference above 2p+3j" in the cancel branch: **not determined**.
  The notes' enumeration up to difference 6 has no survivor on Sigma in that branch, so
  the first survivor, if any, is at difference 7 or higher.

Corrected form of the task statement: if the tie cancels, note 187 has no argument on
Sigma through difference 6 and no survivor of the listed type exists there (the order-six
pole does not rescue it). The repair needs S_next. If the tie doubles, the lemma is
vacuous, and the Sigma leaf's single-quadratic comparison stands. The two cases are
decided by S_count.
