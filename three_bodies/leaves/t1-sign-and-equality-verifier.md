# T1: exact sign and exact equality

Serves node T1 of `LEAF_B.md` (F1, F3, and what P2 may not reuse).
Program: `t1-sign-and-equality-verifier.totum.py`.

## Joins and sources

Joins made by reading (no program checks them):

* J1. The Python in the chem file is the algorithm of section 4. Read, not checked.
* J2. The independence theorem (section 3) is a hand proof here. In the
  program, `sqrt_independence_for_zero_test` calls `sqrt_independence` of
  a1-sqrt-independence (node A) since 2026-12-17: the same claim (the square
  roots of distinct squarefree integers are independent over Q, for every
  finite set), a named sorry there, so the step is listed once (J2-a1). That a
  nonzero merged sum is then nonzero is the merge of section 4: each square
  class is one squarefree integer (`split`). Read.
* J3. `isqrt(n)` is the floor of the square root (Python docs).
* J4. About P2: that the critical speed of note 16 has no algebraic
  characterisation is read from the definition in note 16, sections 1
  and 2. I read only those sections, not the whole note. Since 2026-12-18
  the program's `critical_speed_equality_is_not_algebraic` calls
  `the_critical_speed_is_not_in_the_table` of a5-kepler-state-table (node
  A), a named sorry there that records the same thing about the same v*:
  it is defined by a limit of the motion, may be irrational, and no
  formula or algebraic characterisation of it is shown. So the record is
  listed once (J4-a5). Read: "not shown to be algebraic; no formula is
  given" is "no closed form or algebraic characterisation is known"; the
  rest of the old text (note 16's definition, "need not be rational")
  describes v* and adds no claim.
* J5. Section 6 uses that real algebraic numbers have decidable
  arithmetic and sign (root isolation). Textbook, named, not read.

Sources:

* Besicovitch 1940 and Mordell 1953 on independence of square
  roots: named only, NOT read. Nothing rests on them. Section 3 proves
  the fact from scratch.
* Note 16 (`three_bodies/notes/16-b-radial-graph.md`), sections 1 to 3: read.
* `LEAF_B.md`, F1/F2 paragraph and table row P2: read.

## 1. Status

* Part A (sign and zero of E, F1 and F3): **proved**, every step shown,
  with the one hand-proved fact of section 3.
* Part B (P2 equality): the statement as given is **ill-posed**.
  The critical speed v* is not given by an algebraic identity, so
  "equality iff an algebraic identity holds" has nothing to state.
  Section 5 says what is true instead. Part B is **refuted as
  stated** and **reduced** to the corrected statements B1 to B3.

## 2. Setting

Data: rational masses m_i > 0, rational G > 0, rational positions x_i,
rational velocities v_i, with x_i distinct (no collision). The total
energy is

    E = sum_i (1/2) m_i |v_i|^2  -  G sum_{i<j} m_i m_j / r_ij.

Let q_ij = |x_i - x_j|^2. It is a positive rational, and r_ij = sqrt(q_ij).
Since 1/sqrt(q) = sqrt(q)/q,

    E = K + sum_{i<j} a_ij sqrt(q_ij),    K = kinetic part,
    a_ij = - G m_i m_j / q_ij.

K and every a_ij are rational. So E has the form
c_0 + sum_k c_k sqrt(x_k) with rational c_k and positive rational x_k.
This is the only form the algorithm needs. (If the velocity data were
themselves radicals, |v|^2 would still be a radical sum of the same
kind after squaring; not needed here.)

## 3. Independence of square roots (hand proof)

**Squarefree reduction.** Every positive rational x = n/d equals
s m^2 with s the squarefree part of n d (an integer) and
m = k/d, k^2 = n d / s. So sqrt(x) = m sqrt(s). Check: s m^2 = s k^2/d^2 = n d/d^2 = n/d.

**Theorem 1.** Let s_1, ..., s_N be distinct squarefree positive
integers (1 allowed). Then sqrt(s_1), ..., sqrt(s_N) are linearly
independent over Q.

*Proof.* Let p_1, ..., p_k be the primes dividing some s_i. Each s_i is
a product of a subset S of {p_1..p_k}. Write r_S = sqrt(prod of S).
Let K_j be the Q-span of the r_S with S inside {p_1..p_j}. We show by
induction on j: **(I_j)** the 2^j numbers r_S, S inside {p_1..p_j},
are linearly independent over Q.

j = 0: the single number 1. Fine.

Step j-1 to j, with p = p_j. Assume I_{j-1}.

(a) K_{j-1} is a field. It is closed under products: for S, T,
r_S r_T = g r_{S Δ T} where g = prod(S ∩ T), an
integer (the product of the primes in S ∩ T; it is not a square root,
since r_S r_T = sqrt(prod(S Δ T)) * prod(S ∩ T)). It contains 1, and has
finite dimension 2^{j-1} over Q. A finite-dimensional commutative
ring over Q with no zero divisors (it sits in R) is a field.

(b) Sign automorphisms. For a sign vector e in {+1,-1}^{j-1} put
chi_e(S) = product of e_i over p_i in S. Define tau_e on K_{j-1}
by tau_e(sum a_S r_S) = sum a_S chi_e(S) r_S. This is well
defined by I_{j-1} (unique coordinates). It is Q-linear and
multiplicative on the basis: tau(r_S r_T) = g chi(S Δ T) r_{S Δ T}
and chi(S) chi(T) = chi(S Δ T) chi(S ∩ T)^2 = chi(S Δ T). So tau_e is a ring map.

(c) sqrt(p) is not in K_{j-1}. Suppose x = sqrt(p) = sum a_S r_S in K_{j-1}.
Then x^2 = p, so tau_e(x)^2 = p, hence tau_e(x) = ± x for each e
(a field has at most two square roots of p). Pick S_0 with a_{S_0} ≠ 0.
Comparing the coefficient of r_{S_0} in tau_e(x) = ± x gives
chi_e(S_0) = ± 1 with the same sign for every S in the support:
chi_e(S) = chi_e(S_0) for all S with a_S ≠ 0 and all e. If some S ≠ S_0
in the support, some prime p_i lies in exactly one of them; take e
with e_i = -1 and all others +1; then chi_e(S) ≠ chi_e(S_0), contradiction.
So x = a r_{S_0}, p = a^2 prod(S_0), with a rational and S_0 inside
{p_1..p_{j-1}}. The prime p divides the left side to odd power and the
right side to even power (a^2 contributes an even power; prod(S_0) does
not contain p). Contradiction.

(d) I_j. Suppose sum over S in {p_1..p_j} of a_S r_S = 0. Split into sets
without p and with p: A + B sqrt(p) = 0 with A, B in K_{j-1}, where A
has coordinates (a_S) and B has coordinates (a_{S ∪ {p}}). If B ≠ 0
then sqrt(p) = -A/B is in K_{j-1} (field by (a)), contradicting (c). So
B = 0, then A = 0, and I_{j-1} gives every coordinate zero. ∎

Corollary: for distinct squarefree s_i and rationals c_i,
sum c_i sqrt(s_i) = 0 iff every c_i = 0.

## 4. The algorithm and its proof

Input: E = sum_k c_k sqrt(x_k), rational c_k, positive rational x_k
(including the rational part as x = 1).

1. For each k compute (s_k, m_k) by section 3. Replace the term by
   c_k m_k sqrt(s_k).
2. Merge: C_s = sum over k with s_k = s of c_k m_k.
3. If every C_s = 0, output E = 0. If not, go on.
4. For b = 8, 16, 32, ...: let t_s = isqrt(s 4^b). Then
   t_s <= 2^b sqrt(s) < t_s + 1. Form
   lo = sum_{C_s>0} C_s t_s + sum_{C_s<0} C_s (t_s+1),
   hi = sum_{C_s>0} C_s (t_s+1) + sum_{C_s<0} C_s t_s.
   Then lo <= 2^b E <= hi. If lo > 0 output +; if hi < 0 output -.

**Soundness.** Steps 1 and 2 do not change the value. Step 4 is a
rigorous enclosure, so an output sign is correct. Output 0 in step 3 is
correct because the value is a sum of zeros.

**Completeness and termination.** If some C_s ≠ 0 then E ≠ 0 by the
Corollary of Theorem 1 (the s are distinct and squarefree). The width
hi - lo = sum |C_s| is fixed, so the interval for E has width
(sum |C_s|)/2^b, which tends to 0. Once it is below |E|, the interval
misses 0 and one of lo > 0, hi < 0 holds. So the loop halts with the
sign of E. In particular **E = 0 is decided exactly by coefficient
vanishing**, and the sign is decided when E ≠ 0.

**Theorem 2 (Part A).** For rational m_i, G, x_i, v_i with distinct x_i,
the sign of E in {-1, 0, +1} is computable, by steps 1 to 4. ∎

Bound on the work: the number of classes is at most 4 (the rational part
and three pair terms). Termination bit count b is about
log2(sum|C_s| / |E|), so a tiny nonzero |E| costs many bits. That cost
is finite for each input, not uniform.

Example checks run in the chem file: 3-4-5 triangle with G = 30/47 and one
unit mass at speed 1 gives E = 0 exactly; the right isosceles triangle
(distances 1, 1, sqrt 2) has a sqrt 2 part, so E ≠ 0 for every rational
velocity and G; and K = 2.7071 vs 2.7072 against 2 + sqrt(1/2) has signs
-1 and +1.

What this settles for the tree: F1 (exact initial sign, including E = 0
for the F3 branch) needs no more than Theorem 2. Where a later
state is needed, Theorem 2 applies only if that state is again
rational (or algebraic, section 6). E is conserved, so the initial
sign serves for all time; no later exact energy is needed.

## 5. Part B: P2 equality

**The statement as given is ill-posed.** It asks: the radial speed at an
exact crossing equals the critical value of note 16 iff a stated algebraic
identity holds. Note 16 (sections 1 and 2) defines v*, for given
section data, as the unique outward speed v with R tending to infinity and
speed tending to zero. That is a property of the whole future flow. The
note says v* "need not be rational" and can be "bracketed to arbitrary
precision". No formula for v* is given, and none is known to me. Hence no
algebraic identity characterises v* = u. Also the energy does not
help: on the critical shot the total energy equals the inner Kepler energy
at infinity (outer speed tends to 0), which is negative and itself
depends on the flow, so it is not the zero-energy condition of F3.

What is true, with the data of note 16:

* **B1 (inequality is semi-decidable).** If u ≠ v*, then this is
  witnessed in finite time: note 16 section 2 says both outcomes (strict
  turn, or R'^2 > 4/R on ascent) are witnessed in finite time and persist
  under small change. (Read from note 16; its proof is a hand proof
  marked there as needing review. So B1 is conditional on note 16.)
* **B2 (equality is not semi-decidable by bracketing).** A bracket
  v_lo < u < v_hi is compatible with u = v* and with u ≠ v*. Only a
  proof (not a bracket) shows equality. This is the sentence in
  `LEAF_B.md` P2, "Narrow brackets do not prove equality", and it is
  correct. The theorem `critical_speed_equality_is_not_algebraic` of the
  program names exactly this: no characterisation is shown. It calls a5's
  record of the same fact (J4-a5).
* **B3 (decidable form).** If the claim is replaced by "u = g(state)"
  with g an explicit algebraic function of the algebraic state (for example
  a conservation-law value), equality is decided by section 6.

So the corrected P2 claim is: **the exact-zero test of Part A cannot
certify P2.** P2 needs a structural proof of "outward and tending to
speed zero" (for example a trapping argument), not an equality test.

## 6. When equality is decidable: algebraic states

**Theorem 3.** Let u and g be real numbers given as algebraic
expressions (sums, products, quotients, square roots of positive rationals,
more generally roots of rational polynomials with isolating intervals).
Then u = g is decidable and so is the sign of u - g.

*Proof.* Within iterated square roots of rationals, the same method works
after squaring out radicals step by step; in general, real algebraic
numbers form a real closed field with decidable equality and sign
(root isolation by Sturm sequences; textbook, J5). For
pure radical sums of section 2 it is Theorem 2. ∎ (The general case is
a join by reading, J5.)

**When is the crossing state algebraic?**

* At time 0 (rational data): yes, rational.
* After a flow time t > 0 of the three-body problem: in general **no**.
  Even the two-body Kepler flow has the transcendental Kepler equation,
  so positions at a typical time are not known to be algebraic, and a crossing
  time (where, e.g., R' changes sign or R hits a value) is in general a root of a
  transcendental equation. Then neither u nor any value derived from the
  flow is known to be algebraic, and equality is **not decidable by this
  method**. P2 cannot use it.
* Exceptions where an exact crossing is algebraic: specially chosen
  data such as exact apsides of an inner Kepler orbit when the
  third body is absent. These are not the situation of P2 in note 16,
  where the third body perturbs the pair.

## 7. Summary for the tree

| Item | Result |
|---|---|
| Sign of E, including E = 0, rational data | proved (Theorem 2, uses Theorem 1) |
| F1, F3 exact initial sign | covered by Theorem 2 |
| P2 as stated | ill-posed; no algebraic identity for v* |
| P2 corrected | B1 (conditional on note 16), B2, B3 |
| Equality at a transcendental flow time | not decidable by this method |

Remaining unshown, named:

* `sqrt_independence_for_zero_test`: shown by hand in section 3, not
  machine-checked. Since 2026-12-17 it is a call to a1's `sqrt_independence`
  (the same step, open under node A; J2-a1).
* `critical_speed_equality_is_not_algebraic`: a statement of absence of
  a characterisation, not a theorem. It marks what P2 lacks. Since
  2026-12-18 it is a call to a5's `the_critical_speed_is_not_in_the_table`
  (the same record, open under node A; J4-a5).
* J5 (decidability of real algebraic numbers): textbook, only for the
  general Theorem 3; Theorem 2 does not use it.
