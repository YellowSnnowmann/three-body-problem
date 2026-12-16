# h4-k5. The minimal-jet rule for the formal tie of note 187

Serves k5 (the tie sign and the repair of note 187) and k9 (the order-ten level).
Kind: reduction (bookkeeping plus local algebra). Parent: node H7 through the
apsidal-reflection argument of [note 187](../notes/187-b-apsidal-reflection.md),
cores k5 and k9 of [H-ROUND3.md](H-ROUND3.md).

Program: [h4-k5-tie-minimal-jet-rule.totum.py](h4-k5-tie-minimal-jet-rule.totum.py).

**Status: reduced.** The four transitions MT-a to MT-d at a minimal jet are proved as
arithmetic statements given the named reads below and the two divisibility facts borrowed
from the r3 leaves (MT-c from
[r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md), MT-d from
[r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md)). The minimal-level
rule (Theorem 6) is proved given a per-level independence hypothesis **IH**. IH holds on the
leading set (difference below six), by the pole comparison of
[r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md)
section 6 and [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md).
IH is **open at difference seven and above**: the k9 leaves derive the order-seven and
order-ten rows but do not show that the two difference-seven functions R7c and O7 are
independent. So the induction built here is valid exactly where IH holds, and the tie is
not closed. No strict closure: read joins remain, and IH is an open statement, not a read
join. Status `proved`/`strict_closed` is not claimed.

This document discharges one obligation of k5: it defines the formal tie once, fixes the
order on candidate counterexamples, and proves the local transitions, so that the "premature
Q10" mistake (all difference-ten rows treated as lying at one level) cannot recur. It does
not prove the tie, and it does not prove IH above the leading set.

## Sources and joins, and how each was used

| Source | Status | Used for |
| --- | --- | --- |
| [note 187](../notes/187-b-apsidal-reflection.md) sections 1 to 5 | read in full | the tie, the two quadratics, the order-six step |
| [note 129](../notes/129-b-circular-transverse.md) sections 2 to 5, 7 | read | normal form, the row (3), the order count (2) |
| [note 130](../notes/130-b-near-circles.md) sections 1 to 4 | read | the difference table and the loss rule |
| [note 181](../notes/181-b-cubic-transition.md) section 2 | read | the three leading functions, "one extra derivative" |
| [note 126](../notes/126-b-four-derivatives.md) sections 1, 2 | read | the residue and the division by sigma i p |
| notes 74, 124, 127, 128, 177 | **quoted only**, through the read notes | nothing here rests on them beyond the named joins |
| [r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md) | read | leading-set independence and pole comparison |
| [r3-k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md) | read (md) | the count n = k, the pair factor 1 + q(-1)^N |
| [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md) | read | the radial scalar shape kappa_p e_1(t^p) |
| [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) | read | the A_a divisibility (C1) |
| [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) | read | the level ordering N(j)+4 = N(j+1)+1 |
| [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) | read | leading-set independence at a simple zero |
| [r3-k9-uc-ub-order-ten-pole-not-in-span](r3-k9-uc-ub-order-ten-pole-not-in-span.md) | read | the order-ten gap list |

Joins that no program checks (each is a read, or a hand step outside this file):

* **NF. The normal form.** The Hamiltonian normalises below the cutoff 7p/6 to
  H_i + Z_0 + H_1, the coefficients integral at p except for divisions by +-p. Note 129
  section 2, note 126 section 1. Read. This file does not rederive the integrality.
* **OR. The order rules and difference table.** A tide of degree l has order 2l+2; an inner
  bracket adds 0, an outer bracket 1, an f B bracket 3; Taylor degree a costs 5a; the jet
  degree k <= b + a; and a frequency obeys |h| <= (angular degree) + k. Note 130 section 1
  and note 129 (2). Read, not rederived. Gives the differences 4 + a d_σ (A_a) and
  5 + d_σ (B_1), and N(j) = 2p + 6 + 3j.
* **DIV. The A_a divisibility.** At every large selected prime and every a >= 1, the
  initial frequency-σp component of the r = 2 row of note 130 is 0 mod p, so that row has
  loss 1 and costs three more orders. Proved in
  [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) (its (C1)),
  given its joins J1 to J3. Read here.
* **RS. The radial shape.** The merged radial scalar is kappa_p e_1(t^p), kappa_p a unit
  times -i c (M_p/p) and e_1 the first binary-axis component of the outer position series.
  Proved in [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md)
  and [r2-g6b-cplus-minus-nonzero-A-a-B1](r2-g6b-cplus-minus-nonzero-A-a-B1.md) (its (★)),
  given five read joins. Read here.
* **PC. The pole comparison.** On the leading set of note 187 sections 3, 4, at a simple zero
  of G (or F) the function R^2/G^3 has a cubic pole, B_0(R/G) a double pole, and R^(2a-2)/G^a
  a pole of order a; at u = +-i the radial function -2 a u/R^3 has a pole of order exactly 3
  and every other leading-set function has order at most 1. Hand proof in
  [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) section 2
  (its sorries S1, S2 are textbook). Read here.
* **LV. The level argument.** At t-degree l(N(j)+4) the equation with j+1 net divisions is
  the difference-seven equation relative to j+1, and the single-tide Q10 row, with j
  divisions, is 0 there. Hand derivation in
  [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) section 3.2. Read here.
* **IH. Per-level independence.** At every (difference, level) reached by the induction, the
  row functions present are linearly independent modulo constants over the arc's number
  field, and this independence persists modulo p outside a finite set. **Proved on the
  leading set** (PC). **Open at difference seven and above** (R7c against O7). This is the
  one genuinely open input of this file.
* **AR, W0. The arc.** The descent produces an algebraic power-series arc e(t), z(t) over a
  number field with finitely many denominator primes (AR), on which w = Y.V = 0 holds as an
  identity (W0). Note 124 section 4, note 186, note 187 section 2. Read through the r3
  leaves. The Frobenius reduction acts on both columns alike because they lie in one
  F_p[[t]]. Read, not proved here.

## 1. The formal tie, complete

**Data.** Fix inner masses with unequal ratio, and an apsidal launch satisfying note 187
section 1: the direction N and the transverse direction P are orthonormal, k is the binary
normal, n = k.N, l = k.P, with fixed lower bounds |nl| >= mu_y > 0 and |n^2 - l^2| >=
mu_x > 0. The chart is

    R = 1 + u^2,      a T = u + u^3/3,
    G = A (1 - u^2) + 2 J u,     F = C (1 - u^2) - 2 D u,
    g_s = (1, -s i, 0)/2,        A = N.g_+,  C = N.g_-,  J = P.g_+,  D = P.g_-,

with A, C not zero, AD + JC = -nl/2 not zero, and G, F having two simple zeros each, none
at u = +-i and no common zero. B_0 is the outer Kepler generator, equal to +-(a/R) d/du on
functions of u; signs are immaterial to every count below.

**Row terms.** The reductions of note 129 (3), (4), note 181 section 2 and note 130 section
2 give the following complete list of row functions of u, together with the difference rho
(the exponent above the base order 2p + 3j of note 130 section 1) and the level j (the net
number of divisions by s i p):

| row | function | difference (read: join OR) | level | scalar kind |
| --- | --- | --- | --- | --- |
| 1 | R^2/G_s^3 | first order rho (<= 6) of 187 s.3 | j | fixed c_1, nonzero outside a finite set (181) |
| 2 | B_0(R/G_s) = (a/R) d(R/G_s)/du | same first order rho | j+1 | fixed c_2, nonzero outside a finite set (181) |
| radial | B_0(1/R) = -2 a u/R^3 | 5 (Frobenius: 5, or absent below 5 + p/l) | j+1 | merged kappa_p e_1(t^p) (RS) |
| A_a | R^(2a-2)/G_s^a | 4 + a d_s raw; 7 + a d_s after the loss-1 rule (DIV) | j | 0 mod p, a >= 1 (DIV) |
| B_1 | B_0(R/G_s) | 5 + d_s | j+1 | multiplier 1/2 mod p (130 s.2) |
| order six | D_* T, T = [A p~^2 + C m~^2]/R^5 | 6 | j | fixed D_* = 3 c M_(p+2)/4 |
| difference 7 | R7c = d^2/dT^2 R^-2 type, O7 (octupole, Duhamel) | 7 | j+1 | unknown, see k9 |
| difference 10 | Q10 = F10 single tide, L = p + 4 | 10 | j | fixed -c M_(p+4) |

Here p~ = n(1-u^2) + 2 l u, m~ = n(1-u^2) - 2 l u. The difference is measured from
2p + 3j, as in note 130 section 1. The higher rows are those enumerated by the budget (2)
of note 130; their shapes are in [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md)
sections 6 and 7.

**The system S.** For each jet j and each t-degree L <= l(N(j_max) + 10) (the truncation of
note 130 section 1), the formal energy identity reads

    S(L):   sum_iota C_iota(L) Phi_iota(u)  =  F_L(u),                      (1)

where the sum is over the row terms whose t-degree is L, C_iota(L) is the scalar of row iota
in F_p, Phi_iota is the row's fixed rational function of u, and F_L is the fixed part of
note 129 (4) (D_* T and its level shifts). Taking the first M Taylor derivatives at u = 0,
with M at least the maximum pole order plus one, gives a finite F_p-linear system. The
**tie** is the statement that the system (1), collected over all L up to the truncation, is
inconsistent. Note 187 sections 3 and 4 prove inconsistency on the leading set: the leading
row functions are independent modulo constants (PC), so their scalars all vanish, which
contradicts the fixed nonzero scalar (181 for rows 1, 2; D_* for order six).

**Remark 1 (no collapsed rows).** Each row carries its own difference and its own level.
Two rows of the same difference but different level lie at different powers of p, and are
kept apart. This is the point that the earlier pass missed: the difference-ten rows do not
all lie at one level (LV). The system (1) is written term by term, never as a single sum at
one t-degree with one p-power.

## 2. The grading and the lexicographic order

**Definition 2 (candidate counterexample).** A candidate counterexample is a triple
(A, p, C), where A is a formal arc (a pair of power series e(t), z(t) over a number field K,
from the descent of the launch family), p is a selected prime of K (i not in K, p split,
p outside the finite bad set of the arc), and C = (C_iota) is an assignment of scalars in
F_p to the row terms, such that at every t-degree L below the truncation the system (1)
holds. Equivalently, C defeats the leading-set comparison: no leading scalar is forced to
be nonzero, or the fixed nonzero scalar is absorbed by a lower-order term.

**Definition 3 (the order).** Write each row term with the data
(v_A, rho, j, mu_pole): v_A = (the minimal t-degree of a nonzero coefficient of the arc A, an
integer >= 0), rho = (the first difference at which a scalar of C is nonzero in F_p),
j = (the level, i.e. the net number of divisions by s i p, equivalently the p-adic digit of
the equation in which the term first appears), and mu_pole = (the maximal pole order of the
present functions at the critical points). Order candidate counterexamples lexicographically
by

    (v_A, rho, -j, -mu_pole),

smaller first: least arc valuation, then least difference, then greatest level (the equation
with the most divisions, MT-d), then greatest pole order.

**Lemma 4 (the order is well-founded on the finite grading).** Fix a truncation (note 130
section 1), a launch family, and a bound V on the arc valuation. On the set of candidate
counterexamples with v_A <= V, the order is a strict total order, and every nonempty subset
has a minimum. Hence a minimal-counterexample induction is legitimate: if any candidate
counterexample exists with v_A <= V, one exists with smallest (v_A, rho, -j, -mu_pole).

*Proof.* Each coordinate ranges over a finite set. v_A in {0,...,V}. rho lies in the finite
difference set {4 + a d_s, 5 + d_s, 5, 6, 7, 10, ...} below the truncation; the finiteness
uses the truncation and the bound a <= 2/lambda of note 130 section 1. j lies in
{0,...,J_max}, bounded because the base order N(j) = 2p + 6 + 3j cannot exceed the
truncation. mu_pole is bounded by the maximal pole order of the row functions (difference at
most 10, pole at most 9, k9 section 6). A finite lexicographic product of finite sets is
well-ordered, and lexicographic order on it is a strict total order; the minimum of a
nonempty subset is attained. QED. (Program: the order is a strict total order on a finite
grid, and the minimum is attained; the least-difference witness exists.)

**Remark 4a (direction of the third coordinate).** The least level is *not* taken first: by
MT-d the equation at the shared t-degree with the most divisions (level j+1) is the lower
p-power and is solved before the level-j equation. Ordering by -j (greatest level first)
matches the order in which the induction must solve the equations.

## 3. Exact transitions at a minimal jet

Let C be a minimal candidate counterexample, with data (v_A, rho, j, mu_pole). At the minimal
difference rho, by definition every scalar at a smaller difference is 0 in F_p, and some
scalar at rho is nonzero in F_p.

**MT-a (a present radial column is eliminated at difference five).**
Hypotheses: (i) the arc meets the apsidal family and the hypotheses of note 187 (join AR,
W0); (ii) the merged radial scalar is kappa_p e_1(t^p) (join RS); (iii) the pole data of PC.
Conclusion: the radial column contributes at difference exactly 5 with scalar kappa_p N_1,
where N_1 = e_1(0) is the first binary-axis component of the launch direction, or it is
absent at every difference below 5 + p/l. If it contributes (kappa_p N_1 not 0), then its
coefficient is forced to be zero: the radial function -2 a u/R^3 has a pole of order exactly
3 at u = +-i, and every other leading-set function has order at most 1 there, so the cubic
pole can be matched by no other term and the radial scalar is 0 — a contradiction with its
being present. Hence the radial column never survives at difference 5, and the minimal
difference rho cannot be 5 with the radial column as its witness.

*Proof.* (a) Presence: by RS the radial series is kappa_p e_1(t^p) = kappa_p sum_k
e_1^{(k)}(0)/k! t^{pk}. Its t-degrees are multiples of p. The constant term is kappa_p N_1;
the next is at t^p. So the radial column is present at t-degree 0 (difference 5) exactly
when kappa_p N_1 is not 0. (b) Elimination: the pole of -2 a u/R^3 = -2 a u/(u-i)^3(u+i)^3
at u = i has coefficient a/4 (from -2 a u = (a/4)(2u)^3 - 2 a u R, the remainder carrying a
factor R), which is not 0 by (H1) a not 0; at u = -i likewise. Every other leading-set
function is regular or has order at most 1 at u = +-i (PC). So the w^-3 coefficient in (1)
at u = i is (radial scalar)·a/4 and nothing else, forcing the radial scalar to 0. QED.
(Program: the Frobenius arithmetic and the pole orders of the leading set.)

**MT-b (a zero radial leading coefficient suppresses the column until t^p).**
Hypotheses: as in MT-a, and kappa_p N_1 = 0 in F_p. Conclusion: the radial column contributes
no term at any t-degree m with 0 < m < p, i.e. no difference in (5, 5 + p/l); for p > l it is
absent through difference 6. Its first possible term is at t-degree p (difference 5 + p/l),
with scalar kappa_p e_1'(0)/1! (the next Frobenius digit).

*Proof.* The series kappa_p e_1(t^p) has terms only at t-degrees that are multiples of p.
If N_1 = 0 the t^0 term is absent; the next possible degree is p. An integer m with
0 < m < p is not a multiple of p, so the coefficient is 0. QED. (Program: finite Frobenius
check.)

**MT-c (A_a cannot appear before 7 + lambda a).**
Hypotheses: (i) the r = 2 row of note 130 section 1 has difference 4 + a d_s (join OR);
(ii) its initial frequency-s p component is 0 mod p for every a >= 1, so the row has loss 1
and costs three more orders (join DIV); (iii) d_s >= lambda > 0 (note 130 section 1).
Conclusion: the A_a row first contributes at difference 4 + a d_s + 3 = 7 + a d_s >= 7 +
lambda a > 6. In particular no A_a appears at any difference at most 6, and A_a is never the
witness of a minimal difference rho <= 6.

*Proof.* Arithmetic: by (ii) the row's scalar is 0 mod p through difference 4 + a d_s; the
loss-1 rule (iii) of note 130 adds 3 (three f B brackets or their equivalent) so the scalar
is 0 until difference 7 + a d_s. Since d_s >= lambda and a >= 1, 7 + a d_s >= 7 + lambda a >
6. QED. (Program: 4 + a d + 3 = 7 + a d, and 7 + lambda a > 6 on a grid; the divisibility
itself is join DIV.)

**MT-d (the order-seven p^(j+1) equation precedes the Q10 p^j equation).**
Hypotheses: (i) N(j) = 2p + 6 + 3j (join OR, note 130 section 1); (ii) the single-tide row
Q10 (r = 1, L = p + 4) has cost N(j) + 4 and only j net divisions; (iii) the difference-seven
rows relative to j+1 (R7c and O7) have j+1 net divisions (join LV).
Conclusion: at t-degree L = l(N(j) + 4) the first equation that can be nonzero is the
p^(j+1) equation, which is the difference-seven equation relative to j+1; the Q10 row, with
j divisions, is 0 at the p^(j+1) level and enters only the next equation, for p^j. Therefore
the Q10 p^j equation exists only after the difference-seven scalars (R7c, O7) are shown to
vanish individually mod p. Treating all difference-ten rows as lying at one level is wrong.

*Proof.* Arithmetic: N(j) + 4 = 2p + 6 + 3j + 4 = 2p + 10 + 3j, and N(j+1) + 1 =
2p + 6 + 3(j+1) + 1 = 2p + 10 + 3j, so the two base orders coincide. At this t-degree the
terms present are those of base N(j+1) with difference 1 (i.e., difference seven relative to
j+1) and those of base N(j) with difference 4 (the single tide). A term at base N(j+1) with
j+1 net divisions contributes p^{-(j+1)} times an algebraic number after clearing p^{j+1};
a term at base N(j) with j net divisions contributes p^{-j}. Since j+1 > j, the equation for
p^(j+1) J is the lower power and must be solved first. The p^(j+1) equation contains exactly
the difference-seven rows (R7c, O7) relative to j+1. The single tide has only j divisions, so
its p^{-j} term is not in the p^(j+1) equation. QED. (Program: the two base orders coincide
and the p-power ordering j+1 > j.)

**Remark 5 (why individual vanishing, not a relation).** In MT-d, if the difference-seven
scalars satisfied only a relation sum_i c_i Phi_i = 0 mod p with some c_i not 0, then the
next (p^j) equation would contain (sum_i c_i Phi_i)/p, whose value depends on the next
p-adic digits of the functions, with no controlled shape (LV, section 3.2). So the induction
needs each c_i = 0 mod p separately. That is exactly the statement that the difference-seven
functions are independent modulo constants — hypothesis IH at difference seven.

## 4. The minimal-level rule

**Theorem 6 (the minimal-jet rule).** Assume MT-a to MT-d and hypothesis IH. Let C be a
minimal candidate counterexample, with data (v_A, rho, j, mu_pole) and minimal difference
rho.

* (No leading counterexample.) rho is not 5 or 6. At difference rho <= 6 the only present row
  functions are the leading set {row 1, row 2} together with B_1 (difference 5 + d_s). They
  are independent modulo constants (PC, IH on the leading set). Since rho is the first
  difference at which a scalar is nonzero in F_p, the equation (1) at difference rho would
  force that scalar to be 0 — a contradiction. So no minimal counterexample has rho <= 6.
* (The descent is one digit at a time.) At a shared t-degree the induction first solves the
  equation of greatest level (MT-d); if its scalars are 0 mod p it writes c_i = p c_i' and
  passes to the next equation, whose scalar is c_i' multiplying the fixed function
  Phi_i' = D Phi_i (one more time derivative). No linear combination sum_i c_i Phi_i is ever
  divided by p, provided the functions at the level are independent (IH).

*Proof.* (Leading case.) By MT-a the radial column is eliminated at difference 5 (or absent,
MT-b), so it is not the witness. By MT-c, A_a is absent at every difference at most 6, so it
is not the witness. By MT-b a zero radial leading coefficient suppresses the radial column
below 5 + p/l > 6. So the present functions at difference rho <= 6 are a subset of {row 1,
row 2, B_1}. The leading-set pole comparison (PC) shows {row 1, row 2} independent modulo
constants; B_1 has its double pole at the zeros of G (or F) where row 1 has a cubic pole,
so it is independent too. Hence (1) is inconsistent whenever some scalar is nonzero, which is
the definition of rho, a contradiction. So rho >= 7.
(Descent case.) At a shared t-degree, MT-d identifies the greatest level (j+1) as the
equation of lowest p-power, so it is solved first. If every scalar there is 0 mod p, then
c_i = p c_i' with c_i' in F_p, and the next equation (level j) is sum_i c_i' Phi_i' + (other
level-j terms) = fixed, with Phi_i' = D Phi_i fixed and p-integral. No combination is divided
by p: each c_i is divided once, and the fixed function Phi_i' absorbs the derivative (Remark
5). QED.

**Corollary 7 (no hidden division by p).** Under MT-a to MT-d and IH, the induction never
divides a linear combination sum_i c_i Phi_i by p. Each c_i is handled separately, through
c_i = p c_i' and Phi_i' = D Phi_i. A division of the combination would require IH to fail
(Remark 5).

**Corollary 8 (the premature-Q10 mistake cannot recur).** Under MT-d, no step of the
induction treats the order-ten row Q10 as lying at the same level as the difference-seven
rows. Q10 enters only at level j, and only after the difference-seven rows R7c, O7 are shown
to vanish individually.

**Remark 9 (where it stops).** If rho >= 7 and IH fails at difference 7 (R7c, O7 dependent
modulo constants), then C survives at difference 7 and the induction has no step. This is
exactly the state of the k9 programme: R7c and O7 are derived, their independence is not
shown. So Theorem 6 closes the tie through difference 6 unconditionally (given the leading
reads), and leaves difference 7 open.

## 5. What is proved, and what is open

Proved here (by hand, with the program for the arithmetic):

* Definitions 2 and 3, and Lemma 4 (the order is a well-founded strict total order on the
  finite grading).
* MT-a and MT-b (the radial Frobenius arithmetic and the leading-set pole at u = +-i), given
  RS and PC.
* MT-c (the A_a difference 7 + a d_s >= 7 + lambda a > 6), given OR and DIV.
* MT-d (the coincident base orders and the p-power ordering), given OR and LV.
* Theorem 6 and Corollaries 7, 8 (the dichotomy and the absence of a hidden division by p),
  given MT-a to MT-d and IH.

Open (named sorries in the program, and read joins above):

* **IH at difference seven and above.** The independence of R7c and O7 modulo constants is
  not shown. The k9 leaves derive both functions (poles 4 and 5 at u = +-i) but do not prove
  they are independent. Without it, MT-d's individual vanishing is not available, and the
  induction stops at difference 7.
* **NF, OR, DIV, RS, LV, PC, AR, W0.** Every one is a read join to a note or an r3 leaf;
  none is rederived here. In particular the difference table of note 130 section 1 and the
  radial Frobenius shape are read.
* **The transfer to F_p.** The pole comparison (PC) is proved in characteristic 0; the
  transfer to large prime fields, and "the rank persists mod p outside a finite set", is a
  read join (r3-k5-tie-wieferich-per-prime-audit, its J7).
* **Effectivity.** The bad set B(A) depends on the arc, and the order of choosing the arc
  and the prime (J4 of r3-k5-tie-wieferich-per-prime-audit) is not settled. The thresholds
  stay ineffective.
* `U_a` (`nl -> 0`), the exact `U_c` test, exact spin tracking and the distance floor on the
  surviving bounded set are outside this file (H-ROUND3, k5 obligations 7, 8).

By the strict rule this lemma is **not** closed: read joins remain, and IH is an open
reduction above the leading set. What it supplies is the bookkeeping: a single definition of
the tie, a legitimate order on counterexamples, and the four local transitions, so that a
valid minimal-counterexample induction can be run wherever IH holds.

## 6. Program and checks

`h4-k5-tie-minimal-jet-rule.totum.py` checks the arithmetic that the transitions and the
order rely on:

* the Frobenius shape: h(t^p) = sum_k a_k t^{pk} has no term at degree m with 0 < m < p;
* the radial dichotomy: present at difference 5 iff N_1 not 0, else absent below 5 + p/l;
* the leading-set pole orders at u = +-i (radial order 3; rows 1, 2 regular or at most order
  1 after clearing);
* the A_a difference 4 + a d + 3 = 7 + a d and 7 + lambda a > 6;
* the level ordering N(j) + 4 = N(j+1) + 1 and the p-power ordering j+1 > j;
* the independence step: an independent set of functions forces every scalar in a vanishing
  combination to be 0 (exact rank over the rationals);
* the lexicographic order is a strict total order on a finite grid and has a minimum.

The by-hand parts (the pole comparison PC, the difference table OR, the level argument LV,
the divisibility DIV, the radial shape RS) are the named joins above; the program does not
re-check them. It carries exactly two named `sorry` steps: the open independence
IH above the leading set, and the transfer of the pole comparison to F_p. `totum --sorries`
lists exactly these two. Float runs are not used.
