# r3-k5. Per-prime audit of the radial scalar (note 187 sections 2 to 4, leaf h77)

Serves N1 = 0 and the Wieferich cases of note 187. Kind: reduction.
Program: [the chemlean file](r3-k5-tie-wieferich-per-prime-audit.chem.py). It runs: 15
theorems, 4 sorries (J1, J2/J3, J4, J5 below). I ran `--sorries` on this file only, not on
`general_theorem.chem.py`.

**Status: proved-conditional.** Given joins J1 to J5, the fixed-prime argument of note 187 uses
no statement "for all sufficiently large selected primes" about the radial scalar. One
selected prime above a bound that depends on the arc is enough, and no fact about Wieferich
primes is used. One point is **not** settled and is the real gap: J4, the order of choosing
the arc and the prime (section 5). The statement in the task, "p0 depending on the arc
but not on j", is ill-posed unless J4 holds. The corrected statement is in section 2.

## Joins made by reading (no program checks these)

* **J1. The shape of the radial scalar.** Modulo a selected prime p, the radial column's
  scalar series is kappa_p * psi_p(t^p) with kappa_p, and the coefficients of psi_p, in F_p.
  This is (star) of leaf `r2-g6b-cplus-minus-nonzero-A-a-B1`, whose join 4 is a sorry
  (`radial_scalar_is_frobenius_of_first_component`). Formula (3) of note 129 is read there, its
  derivation only quoted. I use only the **shape**, not the value of kappa_p. Sorry here.
* **J2. The order table.** A_a first at difference 4 + a*delta_sigma, B_a at 5 + a*delta_sigma,
  the radial term at 5, measured from 2p+3j. Notes 130 sections 1 and 3 and 129 section 3, read
  through the r2 leaf, not rederived.
* **J3. From independence to a finite rank statement.** Independence modulo constants of the
  present functions gives a finite derivative list of full column rank over the arc's number
  field, and full rank persists mod p for p outside a finite set. Note 187 section 3 and note 130
  section 3, read. Textbook linear algebra, not written out. Sorry here (shared with J2).
* **J4. Quantifier order.** The arc and its finite derivative list are fixed before p_j is
  chosen (section 5). Not shown. Sorry here.
* **J5. Infinitely many selected primes.** Dirichlet and Chebotarev. Textbook. Sorry here.
* **J7. The order-six step in characteristic p.** Section 4 item 2 takes the order-six argument
  of note 187 (determinant 8i nl(n^2 - l^2), then a finite annihilating combination) to hold
  mod p for p outside B(A). The leaf `r3-k5-tie-pole-comparison-on-G-eq-F` works in
  characteristic 0 only, so the transfer to F_p (pole orders of 1/R^3, 1/R^5 at u = +-i, p > 5,
  and the minor of the derivative list nonzero mod p) is read from note 187, not proved here.
  This lemma shows only that the radial column adds nothing at order six; it does not re-prove
  that step. Added in review.
* **J8. Large a.** The program peels for a, a' in 1..8. For a >= 3 the pole order a at the zeros
  of its quadratic is strictly above B_1's order 2 and above every other function there, so the
  same peel works for every a; the finite range is only the program's window, and a <= 2/lambda
  is finite for fixed lambda. Hand remark, not a theorem in the program. Added in review.
* **J6. The hypothesis "the equations lift at p_j".** That the finite derivative equations of
  the arc hold in F_{p_j} for the member S_j. This is the output of the descent of notes 125
  and 126 section 4 and 129 section 6. Quoted, I did not read those sections in full. It is the
  premise of the lemma, not something this lemma proves.

## Sources

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 5 | read |
| Note 186 sections 4 and 8 (arcs, selected primes, descent) | read in part (lines 150 to 260, 395 to 420) |
| Note 181 sections 1 and 2 (table of three functions, "list of j any fixed finite list") | read in part |
| Note 130 sections 2 to 3 (B_1 and independence) | read in part |
| Note 129 sections 2, 5, 6 (prime field, (3), (4), descent) | read in part |
| Leaf `r2-g6b-cplus-minus-nonzero-A-a-B1` (md and chem) | read |
| Leaf `r3-k5-tie-pole-comparison-on-G-eq-F` (md) | read; it works in characteristic 0 only |
| ROUND2.md lines 354 to 369 (radial scalar entry) | read |
| Dirichlet, Chebotarev | textbook, not proved here |
| Silverman (1988), abc implies infinitely many non-Wieferich primes | **quoted only; nothing rests on it** |
| Wieferich primes, finiteness or infinitude | open; **not used** |

## 1. Notation

Fix an arc A with constant point data (A, C, J, D, n, l, a, K) and a signed-time function
list. At a selected prime p and a first difference rho below six, the equations of note 187
section 4 read

    M_p s_p = 0,                                                        (E_p)

where the columns of M_p are finite derivative lists of the **present** functions, and s_p is
the vector of their scalars in F_p. The functions are the radial f_0, at most one A_a per sign,
B_1 per sign. The matrix M entries are algebraic numbers of the arc. The scalars come in two
kinds.

* **Non-radial** (A_a, B_1, and the H772 rows c_1, c_2 of note 181): a fixed algebraic number of
  the arc times a power-free reduction. By the order table (J2) the leading scalar of B_1 is
  (multiplier 1/2) * (e.g_sigma)(0) * E_sigma-leading, a fixed algebraic number, nonzero in
  characteristic 0 (proved in the r2 leaf section 2, given its join 3). It is nonzero mod
  every selected p outside a finite set P_1(A).
* **Radial**: kappa_p * psi_p(t^p) (J1), with kappa_p = -i c (M_p/p) up to a unit, and
  psi_p(0) = N1 (the binary-axis first component of the launch direction N) up to the same unit.

Write r_p = kappa_p psi_p(0) for the radial scalar at difference 5.

## 2. The statement, corrected

The task says: for each S_j there is a selected prime p_j >= p0, with p0 depending on the arc,
such that the finite derivative equations lift to F_{p_j}. As written, "p0 depending on the
arc" is ambiguous when the arc itself is produced after p_j. The precise forms are:

**(Q-fixed)** Given a sequence, an arc A (algebraic, over a number field K), and a finite list
of derivative orders, all chosen **without reference to a prime**. For each member S_j there is
a selected prime p_j, not dividing the finite bad set B(A), such that (E_{p_j}) holds.

**(Q-circular)** The arc A_j is chosen after p_j, from a truncation order depending on p_j.
Then p0(A_j) depends on p_j. This form gives nothing: "p_j >= p0(A_j)" can fail for every j.

Note 187 section 4 reads "fix the arc and an arbitrary sufficiently large selected prime", and
note 181 section 2 reads "the list of j can be any fixed finite list, with p large enough for the
whole list". Both are (Q-fixed). I prove the lemma for (Q-fixed). Whether the descent really
yields (Q-fixed) is J4 (section 5).

**Theorem (audit).** Assume (Q-fixed), J1 to J3. There is a finite set B(A) of primes,
depending on A and the list only, such that for **every** selected prime p outside B(A) the
following holds: if some non-radial function has a nonzero scalar below difference six, or
r_p is nonzero, then (E_p) fails. Hence (E_p) at p = p_j contradicts the existence of any
nonzero scalar below six. No statement about the radial scalar quantified over many primes is
used. In particular no use is made of "r_p != 0 for all large p", which is false (leaf r2, and
section 4 below).

## 3. Proof

**Step 1: the dichotomy for the radial term (needs J1).** At p, the radial series is
kappa_p psi_p(t^p). Its t-exponents are multiples of p
(`no_multiple_of_p_strictly_between_zero_and_p`). So exactly one holds:

* (a) r_p != 0 in F_p. The radial term is present at difference exactly 5, with scalar r_p.
* (b) r_p = 0 in F_p. The series has no term below t^p, that is below difference 5 + p/l. For
  p > l this is above six (`radial_dichotomy_orders`). The radial term is absent at every
  difference up to and including six.

This is a statement about one prime p. It is a dichotomy, not a nonvanishing claim. Case (b)
contains the case N1 = 0 for every prime, and the Wieferich primes of the mass ratio when
N1 != 0 (r2 leaf section 3.2).

**Step 2: the first order, in each case.** Let rho be the smallest difference below six at which
some scalar is nonzero in F_p, if one exists. The candidates are 4 + a delta, 5 + delta
(B_1), and 5 (radial, only in case (a)). Finite list: delta is finite, a <= 2/lambda
(join 2 of the r2 leaf).

* Case (a): rho <= 5 (`with_radial_present_the_first_order_is_at_most_five`). So no first
  order in (5, 6) occurs. B_1 is never first since 5 < 5 + delta
  (`b_one_never_precedes_radial`). A_a is first only if a delta < 1
  (`a_a_precedes_radial_iff_a_delta_below_one`), and then the radial column is not present at
  rho, as its first term is at 5 > rho.
* Case (b): the radial column is absent at every rho below six. Only A_a and B_1 are present.

**Step 3: independence at rho.** In either case the present functions are a subset of
{f_0, A_a, B_1 for each sign}. By the pole table recomputed in the r2 leaf section 4 (J2), the
poles separate them: f_0 has order 3 at u = +-i where the others have order at most 1 (taken
as 0, conservatively); A_a has order a, and B_1 order 2, at the zeros of its own quadratic. The
two zero sets are disjoint (note 187 section 2: AD + JC = -nl/2 is not zero). The program peels
the present functions one at a time, each time removing one with a strictly highest pole
order at some point. It does so for **every** subset, for a and a' from 1 to 8, with and without
the radial function (`every_present_subset_below_six_peels`,
`radial_function_is_free_in_the_independence`). The only subsets that do not peel are those
with A_2 and B_1 for the same sign, the tie at order 6. It is excluded below six
(r2 leaf section 1). So the functions present at rho are independent modulo constants, and a
finite derivative list has full column rank (J3). This holds whether or not f_0 is present.

**Step 4: the contradiction.** At rho the present scalars are nonzero by definition of rho. Full
column rank forces s_p = 0 on the present functions. Contradiction with (E_p). This uses
only: the non-radial scalars are nonzero outside the finite set P_1(A) (they are fixed algebraic
numbers), the matrix minors are nonzero outside a finite set P_2(A), and the dichotomy of Step 1
at the one prime p. Put B(A) = P_1 union P_2 union {p <= 6 l} union {primes dividing denominators
of the arc} union {primes dividing 2 n l (n^2 - l^2) A C}. The last set is needed only for
the order-six step (J7) and is finite since n, l, A, C are fixed nonzero numbers. ∎

**Where the radial scalar appears.** Only as a **possible** present function in case (a), and
then it helps, since its own cubic pole is a reason for coefficient zero. It never has to be
nonzero. This closes the Wieferich half of the gap and the N1 = 0 case in the same way.

## 4. The two places where "for all large p" would be needed, and why they are not

1. **A nonzero first scalar below six.** One needs some nonzero scalar below six to start. It
   is B_1 when delta_sigma < 1 is finite, whose multiplier is 1/2 mod p
   (r2 leaf section 2 (iv)). It does not contain M_p/p: it contains M_{p-1} = alpha gamma^(p-1) +
   gamma alpha^(p-1), which is 1 mod p by Fermat. The program checks it at every
   prime p = 1 mod 4 below 3000 for alpha = 1/3, including 1093
   (`b_one_scalar_does_not_contain_the_mass_quotient`). So the Wieferich question does not touch it.
2. **Order six.** After "no scalar below six" the order six step uses the unknown multiple of
   1/R^3, "any terms from the leading radial difference at this order have only the cubic pole
   because its lower coefficients vanished as a series" (note 187 section 4). The honest
   reading: in case (b) the radial series is **zero** below t^p, so there are no radial terms at
   order six at all. In case (a) rho <= 5, so the "all lower scalars vanish" premise of the order
   six step fails and that step is not reached. In both cases the statement of 187 is true, with
   a different reason. The determinant 8i nl(n^2 - l^2) is unchanged.

The window check `mass_quotient_cases_in_a_window` shows that among primes p = 1 mod 4 below 3000
and alpha = 1/3, the only case (b) prime is 1093 (when N1 != 0). That is evidence only. Whether
there are infinitely many Wieferich primes is open, and nothing here needs an answer.

## 5. The one open point: J4, the order of the choices

For the lemma to give a contradiction, the following chain must hold:

    arc A and list  ->  B(A)  ->  p_j not in B(A)  ->  (E_{p_j}) holds.

The coefficient in (E_p) sits at degree b(2p + 2 + 3j) + mu (note 181 section 2), so it depends
on p. Note 186 section 8 and 129 section 6 apply the descent to "(4)" with a fixed integer
truncation. If the truncation must be chosen **after** p_j so as to reach that degree, the
algebraic arc comes from a variety defined with p_j in its degree, and the set B(A) may
depend on p_j. Then "p_j not in B(A_j)" is not guaranteed by the infinitude of primes: the bad
set moves with the arc.

What I can say.

* If the arc is a single formal series arc (all Taylor coefficients are defined, and the
  equations (E_p) at each prime are the reduction of identities of the **one** arc), then
  (Q-fixed) holds, and by J5 there is a selected prime outside the finite set B(A). The
  infinitude of selected primes is used only here: to show that {p selected, p not in B(A)} is
  nonempty. It is not used to produce the lift (J6), which is a hypothesis of the sequence.
* If the arc depends on p_j, the lemma needs a uniform bound: the set B(A_j) is contained in
  {p <= P(S)} for a bound P polynomial in the data of the launch, while p_j can be chosen larger
  than P. Notes 186 and 187 do not state such a bound. I did not find it by reading.
  This is the strictly smaller statement still open.

I did not prove J4, and I do not claim it.

## 6. What to reword

Edits are not made here (I changed no other file). ROUND2.md line 369 already asks for the
first of these.

**Note 187 section 2, last sentence.** "The sign difference of the two scalar multipliers ...
therefore has to be kept when computing higher coefficients of the arc." Replace with: the
radial column's scalar mod p is the sum of the two p-th powers, kappa_p e_1(t^p). At each
selected prime it is either present with a nonzero scalar at difference exactly 5, or absent
below difference 5 + p/l. No claim is made that it is nonzero.

**Note 187 section 3.** "At least one of these rows must occur, and its scalar is nonzero at
sufficiently large selected primes by note 181." Say "at every selected prime outside a finite
set B(A) depending only on the arc". This is true for the first two rows, whose scalars are fixed
algebraic numbers. The third row (the radial, "unrestricted" in the table of note 181 section 2)
is not claimed nonzero. Also "the rank persists at sufficiently large selected primes" should read
"outside B(A)". The sentence "its scalar is nonzero" about **the radial** must not be added.

**Note 187 section 4.** Three sentences.

1. "For the radial term use the difference of its two scalar series as explained in section 2.
   At either critical point its order-three pole cannot cancel ..." Replace "the difference" by
   "kappa_p e_1(t^p)", and say that the radial function is present or absent; the
   independence argument is valid for each subset (Step 3).
2. "Apply the finite full-rank derivative lists to the first order with a nonzero scalar, after
   combining the common radial columns as series." Add: the radial column is absent
   below p/l in case (b), and in case (a) the first order is at most 5.
3. "Any terms from the leading radial difference at this order have only the cubic pole because
   its lower coefficients vanished as a series." Replace with the two-case reading of section 4,
   item 2: absent in case (b), not reached in case (a).

Also "sufficiently large selected prime" in section 4 should read "selected prime outside B(A)",
with B(A) fixed by the arc before the prime. The phrase "for an arbitrary sufficiently large
selected prime" is already correct in form, and needs only J4.

**Leaf h77-degenerate-apsidal-cases.** The leaf (229 lines) contains no claim of the form "c_+ - c_-
is nonzero at large primes"; I searched for "radial", "Wieferich", "scalar", "large", "difference".
Its lines 128 to 133 and 157 to 161 say the scalars of the arc are not a fixed linear system and
that A' needs the explicit scalars of note 130 section 2. Add one pointer: the radial scalar is
kappa_p psi(t^p) and enters only as a possible present column (this leaf). I did not read the
rest of h77 beyond those searches, so I cannot say it has no other use of the radial scalar.

**Also** note 129 section 5, which derives "M_p/p = 0 at all sufficiently large selected primes"
for the circular case from j = 1, 2. That is a derivation under the hypothesis that the
equations hold at **all** large selected primes (infinitely many, in the sense of its section 5).
It is a different quantifier from note 187's single prime and is not touched by this audit.

## 7. Summary of what is proved

* **Shown** (program and hand): the dichotomy given J1 (steps 1, 2), the peeling independence for
  every subset below six (step 3), the case analysis of the first order, the separation of the B_1
  multiplier from M_p/p (hand proof and checks at primes), and the logic of one usable prime.
* **Sorries**: J1 (radial shape), J2 and J3 (order table, pole orders, rank), J4 (arc fixed before
  prime), J5 (infinitely many selected primes).
* **Not shown**: J4, the descent hypothesis J6.
* **Verdict on the task**: the "no for all large p about the radial scalar" claim is correct, with
  the corrected reading of section 2. The "existence of a usable selected prime per arc follows from
  infinitude" claim holds only under (Q-fixed). Under (Q-circular) it does not follow from
  infinitude alone, and a polynomial bound on the bad set is the missing statement.
