# Join J3 for every odd prime: the Legendre drop and the Lucas congruence

Lemma `r3-k9-uc-ub-lucas-drop-J3-proof` (serves k9-uc). Kind: textbook.
Program: [r3-k9-uc-ub-lucas-drop-J3-proof.chem.py](r3-k9-uc-ub-lucas-drop-J3-proof.chem.py).

**Status: proved, by hand, for every odd prime p.** Every step is written below. The program
checks the same statements only for primes up to 61 (drop) and 47 (Lucas), plus one algebraic
step for k up to 6. The step "for every p" is a named `sorry` in the program, and it stands for
sections 2 and 3 here. So the all-p claim is a hand proof, not a machine-checked one.

**Result, a correction to the statement.** The sign is always +1:

    P_l = P_(p-1-l)  mod p       for every integer 0 <= l <= p-1.

The range (p-1)/2 < l < p is not needed, and the sign s = -1 never occurs. The leaf
`r2-g6b-ub-seventh-pole-nonvanishing` wrote "+-P"; that is true and weaker. Also, for
0 <= m < p: P_(p+m) = X^p P_m mod p.

## Sources and joins

* Note 127 was **never read**, and nothing here uses it. This proof replaces it.
* `r2-g6b-ub-seventh-pole-nonvanishing.md` sections 1 and 4: **read**. They state J3 and Lucas.
* Lucas' theorem for binomial coefficients: textbook, **not read from a source**. Section 1 proves
  it in two lines, so nothing rests on a quote.
* The explicit formula P_l(X) = sum_k C(l,k) C(l+k,k) ((X-1)/2)^k: textbook, **not read from a
  source**. It is a standard form of the hypergeometric series for P_l. I take it as the
  definition of the integer-coefficient polynomial in this lemma (hand join H1 below).

Hand joins in this lemma (no program checks them for every p):

* **H1.** The formula above agrees with the P_l of notes 127 and 129. This is the Legendre
  polynomial; I did not re-derive that the formula gives it. The program does not check it
  against recurrence either. If a reader defines P_l another way, this join is the whole risk.
  (A quick check: l = 1 gives 1 + 2 (X-1)/2 = X, and l = 2 gives 1 + 6 y + 6 y^2 with
  y = (X-1)/2, which is (3X^2 - 1)/2. Both are right.)
* **H2.** Sections 2 and 3: the all-p algebra. Written out; not run for every p.
* **H3.** The use of J3 inside the seventh-pole leaf (a degree in q drops from l to p-1-l) is
  that leaf's own step, and I did not re-check it. See section 4.

## 0. Setting

Let R = Z_(p), the rationals whose denominator is prime to p. Since p is odd, 2 is a unit in R,
so y = (X-1)/2 lies in R[X]. Define

    c(l,k) = C(l,k) C(l+k,k)        (an integer; zero when k > l),
    P_l    = sum_(k=0)^(l) c(l,k) y^k   in R[X].

Reduction mod p is the ring map R[X] -> F_p[X]. "P_l = Q mod p" means equality of the images.
Since the denominators are powers of 2, this is the coefficientwise statement in the task:
the coefficients of P_l have denominators prime to p, and we compare them mod p.

For all integers l, k >= 0 write

    N(l,k) = prod_(j=1)^(k) (l+j)(l-j+1)  = (l+k)! / (l-k)!   when k <= l.

Then c(l,k) = N(l,k) / (k!)^2 for **all** l, k >= 0. For k <= l this is the definition. For k > l
the factor j = l+1 of N(l,k) contains (l-j+1) = 0, so N(l,k) = 0 = c(l,k).

## 1. Lucas for binomials, in two lines

Over F_p, (1+t)^p = 1 + t^p. So for 0 <= a < p and b >= 0:
(1+t)^(a+pb) = (1+t)^a (1+t^p)^b. Compare the coefficient of t^(k0+pk1), with 0 <= k0 < p:
the first factor only has exponents below p, so only k0 comes from it, and the rest comes from
the second factor. Hence

    C(a + pb, k0 + p k1) = C(a, k0) C(b, k1)  mod p        (0 <= a, k0 < p).    (L)

(The program checks a product form of (L) in `lucas_binomial_factorisation`, p <= 31.)

## 2. The drop: P_l = P_(p-1-l) mod p

Fix 0 <= l <= p-1 and put m = p-1-l, so 0 <= m <= p-1 and l = p-1-m.

**Step 2.1 (symmetry of N).** As polynomials in an integer variable x,

    N(-1-x, k) = N(x, k).

Proof. The j-th factor at -1-x is (-1-x+j)(-1-x-j+1) = (j-1-x)(-x-j) = (x-j+1)(x+j), which is
the j-th factor at x. Product over j = 1..k. (Program: `term_symmetry_for_small_k_with_unknown_l`
proves it with l unknown, for k = 1..6, as a polynomial identity. The all-k proof is the one
line above.)

**Step 2.2 (compare mod p).** l = p-1-m is congruent to -1-m mod p. N(., k) has integer
coefficients, so N(l,k) = N(-1-m,k) = N(m,k) mod p, by Step 2.1 with x = m.

**Step 2.3 (divide by k!^2).** For 0 <= k <= p-1, k! is prime to p, so (k!)^2 is a unit in R and

    c(l,k) = c(m,k)  mod p       (0 <= k <= p-1).

For k >= p we have k > l and k > m (both are at most p-1), so both sides are zero.
Hence c(l,k) = c(m,k) mod p for **all** k >= 0. (Program: `termwise_symmetry_mod_p`, p <= 61.)

**Step 2.4 (sum).** P_l = sum_k c(l,k) y^k, and the sum may be taken over all k >= 0 since
c(l,k) = 0 for k > l. Reduce mod p termwise and use Step 2.3:

    P_l = sum_k c(m,k) y^k = P_m   mod p.

A remark on why the terms with m < k <= l vanish: for those k, c(m,k) = 0 as an integer,
and c(l,k) is divisible by p, because C(l+k,k) = (l+k)!/(l! k!) has l+k >= p > l, k, so p divides
the numerator once and the denominator not at all. (Program:
`terms_above_the_small_index_vanish`.) This is a check on Step 2.3, not an extra step.

**Step 2.5 (the sign is +1 and only +1).** The leading term of P_m is c(m,m) 2^(-m) X^m, and
c(m,m) = C(2m,m). If m < p/2 then 2m < p, so p does not divide C(2m,m), and
P_m is nonzero in F_p[X]. Then P_l = +P_m, and -P_m = P_m would force 2 P_m = 0, which is
false since p is odd. So s = +1 is the only sign. For l in the task's range,
m = p-1-l < (p-1)/2, and this applies. (Program: `sign_is_unique`, p <= 61;
`legendre_drop_with_sign_plus` checks the whole identity P_l = P_(p-1-l) for p <= 61, with the
polynomials built from the explicit formula, independently of Steps 2.1 to 2.4.)

This proves the drop for every odd prime p (even for p = 2 the step 2.1 to 2.4 work with y a
formal variable, but 2 is not a unit, so I do not claim p = 2).

## 3. Lucas: P_(p+m) = X^p P_m mod p for 0 <= m <= p-1

Let l = p+m. Every k with c(l,k) != 0 has k <= p+m <= 2p-1. Write k = k0 + p k1 with
0 <= k0 <= p-1 and k1 in {0, 1}.

**Step 3.1 (first binomial).** By (L) with a = m, b = 1:
C(p+m, k) = C(m, k0) C(1, k1) mod p. If k0 > m this is zero. Take k0 <= m from now on.

**Step 3.2 (second binomial).** l + k = p + m + k0 + p k1 = p (1 + k1) + (m + k0), and
0 <= m + k0 <= 2p-2.

* If m + k0 <= p-1: by (L) with a = m + k0, b = 1 + k1,
  C(l+k, k) = C(m+k0, k0) C(1+k1, k1) mod p, and C(1+k1, k1) = 1 + k1.
* If m + k0 >= p: write l + k = p (2 + k1) + (m + k0 - p). The low digit a = m + k0 - p is
  below k0 (because m < p), so (L) gives C(a, k0) = 0 and C(l+k, k) = 0 mod p. On the other
  side, C(m+k0, k0) = (m+k0)!/(m! k0!) is divisible by p, because m + k0 >= p > m, k0. So
  both C(l+k,k) and (1+k1) C(m+k0,k0) are 0 mod p, and the formula of the first case still
  holds.

**Step 3.3 (the coefficient).** Multiply 3.1 and 3.2. For 0 <= k0 <= m and k1 in {0,1},
C(1,k1) = 1, so

    c(p+m, k0 + p k1) = C(m,k0) (1+k1) C(m+k0,k0) = (1 + k1) c(m,k0)   mod p.

For k0 > m the left side is zero (Step 3.1) and c(m,k0) is zero too. For k1 = 1 and k0 <= m we
have k = p + k0 <= p + m = l, so these terms lie inside the sum.

**Step 3.4 (sum).** Therefore, mod p,

    P_(p+m) = sum_(k0 = 0)^(m) c(m,k0) y^(k0) (1 + 2 y^p) = P_m (1 + 2 y^p).

**Step 3.5 (the factor).** In F_p[X], y^p = (X-1)^p / 2^p = (X^p - 1) / 2, using (X-1)^p =
X^p - 1 (p odd) and 2^p = 2 (Fermat). So 1 + 2 y^p = X^p.

Hence P_(p+m) = X^p P_m mod p. (Program: `lucas_for_legendre_small_primes`, p <= 47, all m;
`lucas_for_the_pure_power_case`, m = 0, p <= 61; `lucas_binomial_factorisation` checks
Steps 3.1 to 3.3 in one product, p <= 31.) The case m = 2 is the one note 129 uses, and the case
used for L = p+4 in the leaf is m = 4 (needs p > 4, so p >= 5).

## 4. What this changes in the seventh-pole leaf

* J3 (the drop) no longer rests on note 127. It holds for every odd prime, with sign +1.
  The check "p <= 23" in `legendre_drop_small_primes` is now evidence for a proved statement.
* J5's Lucas congruence P_(p+4) = X^p P_4 mod p holds for every p >= 5, and the leaf's hand
  proof by generating function is not needed. (Both are true. The generating-function proof in
  the leaf sketches "coefficients agree below degree p" and I did not check it.)
* **Not covered, and not changed.** The leaf's step from "P_l = P_(p-1-l) mod p" to "the angular
  degree in q drops" is H3. A reading of it: r^l P_l(Y.q / (|Y||q|)) is a sum over i of
  a_i (Y.q)^i (|Y|^2 |q|^2)^((l-i)/2), with i of the parity of l. The identity replaces the sum
  by the same shape with i <= p-1-l, and p-1-l has the parity of l since p-1 is even. So
  mod p the form has circle frequencies only up to p-1-l. This is the leaf's own join. It
  needs the identity in R[X] mod p, which is what was proved here, but I did not re-check the
  rest of the leaf's "loss" argument.
* The leaf's remark that the pair (p, 2) is not covered by the drop is unaffected: this
  lemma gives the drop for 0 <= l <= p-1 and Lucas for l in [p, 2p-1], and (p,2) has L = p+2,
  with P_p P_2 = X^p P_2 mod p, which keeps degree p+2. No change.
* The drop also holds for the small l (l <= (p-1)/2), where it is a trivial reflection:
  P_l = P_(p-1-l) mod p says the polynomial P_l reappears in degree p-1-l >= l. Not used.

## 5. What is not shown

* H1: that the explicit formula is the Legendre polynomial of the notes. Two small cases are
  checked above by hand; no general proof here.
* H2: sections 2 and 3 are hand proofs. The program covers finite ranges and one symmetry
  with an unknown for k <= 6.
* The identity is over F_p, for odd primes p. Nothing is claimed for p = 2, for prime powers,
  or for l >= 2p. (Lucas for P_(p^2 + m) would iterate; not needed.)
* Nothing here is a float run. All numbers in the program are exact integers.

## 6. Checks run

    uv run chemlean three_bodies/leaves/r3-k9-uc-ub-lucas-drop-J3-proof.chem.py
    uv run chemlean --sorries three_bodies/leaves/r3-k9-uc-ub-lucas-drop-J3-proof.chem.py

The first reports "not finished (9 theorems; resting 1 on sorry)", and no false claim. The second lists the one sorry, `drop_for_every_odd_prime`, whose text says that the
all-p step is the hand proof in sections 2 and 3.
