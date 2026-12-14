# h773. Independence of F6 at order six

Serves H771 to H773. Kind: computation. Result: **proved, given the joins
below** (reviewed; joins 4 and 5 added). The determinant step is shown by a program. The span step and the
transfer to Taylor data at u = 0 and to large primes are shown by hand, below,
and are standard linear algebra. Program:
[the chemlean file](h773-fifth-pole-determinant-independence.chem.py).

## Joins made by reading (no program checks these)

1. **The form of F6.** F6(u) = [A P+(u)² + C P−(u)²] / R⁵, with
   P± = n(1−u²) ± 2lu, R = 1+u², is taken from
   [note 187](../notes/187-b-apsidal-reflection.md) section 4. It rests on
   note 129 (4), which I did not read. The scalar D in front of it in 187 is
   nonzero and is absorbed into the unknown coefficient of F6.
2. **The span.** Let V be the span of the constant 1, the function 1/R³ and
   every lower-pole function that can occur at order six in 187 section 4
   (the radial difference, each A_a, and B₁, for both signs). The joins are
   that V is finite dimensional and that every g in V has a pole of order at
   most 4 at u = i and at u = −i. Note 187 gives order at most 3. I use only
   at most 4. The functions A_a and B₁ have poles at the zeros of the two
   quadratics G, F. Those zeros are not ±i (section 3 below).
3. **The scalars.** n, l, A, C are numbers in one number field K at the
   constant point of the arc, and K contains i (Q_i uses it). A and C are not both zero (187 says both are
   nonzero; only "not both zero" is used). n·l ≠ 0 and n² − l² ≠ 0.
4. **The quadratics.** G = A(1−u²)+2Ju and F = C(1−u²)−2Du have
   G(0) = A, F(0) = C, and A²+J² ≠ 0, C²+D² ≠ 0 (187 section 2, read). Section
   3 and D₀(0) ≠ 0 rest on this. It is read, not checked.
5. **The primes.** "Sufficiently large selected primes" means the primes of
   the ring of S-integers of K in which all the denominators used below are
   units, and 2 is a unit. If the point is only in a finitely generated field and not in a
   number field, the same argument holds for the primes whose residue field
   keeps the minor nonzero. That case is not argued here.

## Sources

| Source | Status |
| --- | --- |
| Note 187 section 4 and section 2 | read |
| `b_apsidal_reflection.chem.py` (determinant theorems) | read, not run; its two determinant theorems are redone here |
| Notes 129 (4) and 130 | not read, cited by 187; nothing here rests on them beyond join 1 |
| Cramer's rule, finite bad primes | textbook, used as stated in section 5 |

## 1. The two fifth-order coefficients

R = (u−i)(u+i). At u = i: 1−u² = 2 and 2lu = 2il, so P+(i) = 2(n+il) and
P−(i) = 2(n−il). At u = −i: P+(−i) = 2(n−il), P−(−i) = 2(n+il). Put

    Q_i  = (n+il)² A + (n−il)² C,
    Q_−i = (n−il)² A + (n+il)² C.

The numerator at u = i is 4 Q_i and at u = −i is 4 Q_−i. Since
(u+i)⁵ = (2i)⁵ = 32i at u = i and (u−i)⁵ = (−2i)⁵ = −32i at u = −i,

    coefficient of (u−i)⁻⁵ in F6  =  Q_i / (8i),
    coefficient of (u+i)⁻⁵ in F6  = −Q_−i / (8i).

These are the two numbers in 187, up to the factor 1/(8i).

## 2. The determinant (shown by program)

Write x = n² − l² and y = 2nl, so (n+il)² = x+iy. Then

    Q_i  = x(A+C) + iy(A−C),
    Q_−i = x(A+C) − iy(A−C).

So Q_i + Q_−i = 2x(A+C) and Q_i − Q_−i = 2iy(A−C). The matrix of the
two conditions in (A, C) has determinant (x+iy)² − (x−iy)² = 4ixy
= 8i·nl·(n²−l²). The program checks this, and the split into four real
equations (A = a1+i·a2, C = c1+i·c2):

* `determinant_is_eight_i_nl_times_n2_minus_l2`: 4xy = 8nl(n²−l²).
* `the_two_pole_coefficients_split_into_sum_and_difference`: the real and
  imaginary parts of Q_i ± Q_−i are as displayed.
* `both_fifth_order_poles_vanish_only_if_A_and_C_vanish`: with x² > 0,
  y² > 0, all four real parts zero gives a1 = a2 = c1 = c2 = 0.

**Claim D.** If nl ≠ 0 and n² ≠ l², then Q_i = Q_−i = 0 forces A = C = 0.
Hence, as A, C are not both zero, **at least one** of Q_i, Q_−i is nonzero.
(This is a little stronger than 187 needs: A ≠ 0 and C ≠ 0 separately are not
used. Complex numbers are not a chemlean type, so the program works with the
real and imaginary parts. This is a join of presentation, not of substance.)

Scope of the program. It treats n, l (so x, y) as real, since it splits A, C
into real and imaginary parts. If n, l are non-real numbers of K, the program
does not cover that case. The hand argument does, over any field containing i
and with 2 invertible: Q_i + Q_−i = 2x(A+C) and Q_i − Q_−i = 2iy(A−C) are
identities, so both vanish give x(A+C) = 0 and y(A−C) = 0, hence A+C = 0 =
A−C and A = C = 0 as x, y ≠ 0 (x = n²−l², y = 2nl, nonzero by hypothesis).
No real structure is used there.

## 3. Only F6 has a fifth-order pole at ±i

The quadratic G = A(1−u²) + 2Ju has G(i) = 2(A+iJ), G(−i) = 2(A−iJ), so
G(i)G(−i) = 4(A²+J²). The program checks
`quadratic_zero_is_at_i_only_if_discriminant_vanishes` (the identity with
s = u² = −1). Since A² + J² ≠ 0 (note 187, the squared projection), G has no
zero at ±i. The same holds for F with C and D. So the denominators G^a and
F^b of A_a and B₁ do not vanish at ±i, and their poles at ±i come only from
powers of R, of order at most 4 by join 2.

**Claim E.** Let g be in V and c a number. The function g + c·F6 has a pole of
order exactly 5 at u = i if c·Q_i ≠ 0, and at u = −i if c·Q_−i ≠ 0.
Proof: g has order at most 4 there, and F6 has exact order 5 where its
coefficient (section 1) is nonzero. ∎

Thus the order-5 poles at ±i can be hit only by F6, and with Claim D at least
one of the two points is hit.

## 4. F6 is not in the span

Suppose F6 = g with g in V. Then g − F6 = 0 has no pole at i or −i. By Claim E
with c = −1 and Claim D, one of the two orders is exactly 5. This is a
contradiction. So F6 is not in V, and also not in V plus the constants and
1/R³ (already in V). More: V + K·F6 has dimension dim V + 1.

## 5. A finite family of Taylor coefficients at u = 0

Everything is over K. Take a basis v₁, …, v_r of V and put f = F6. All of
them are rational functions with denominators dividing one fixed product

    D₀ = R⁵ · G^a · F^b  (finite powers a, b),

and D₀(0) = G(0)^a F(0)^b = A^a C^b. We need D₀(0) ≠ 0. This is a join:
the active G and F have A ≠ 0 and C ≠ 0, which 187 gives. If a function with
zero value at u = 0 for G were wanted, shift the base point to any regular
point; nothing else changes.

Each w in W = V + K·f has the form w = P_w / D₀ with deg P_w ≤ d for a fixed d.
Let t_k(w) be the Taylor coefficient of u^k at 0, and τ_N(w) = (t_0, …, t_N).

**Injectivity.** Take N = d. If τ_N(w) = 0 then P_w = D₀·w vanishes mod
u^{N+1} in the coefficients of degree at most d, since D₀ is a polynomial. So
P_w = 0 and w = 0. Thus τ_N is injective on W (dimension r+1).

**The functional.** The (N+1) × (r+1) matrix M with columns τ_N(v₁), …,
τ_N(v_r), τ_N(f) has rank r+1. Choose r+1 rows I with a nonzero minor
Δ = det M_I. Define, for any g,

    L(g) = det [ τ_I(v₁) … τ_I(v_r) τ_I(g) ],

where τ_I is the vector of the chosen Taylor coefficients. Then:

* L is a finite linear combination of Taylor coefficients at 0 with entries
  that are minors of M, hence algebraic (in K).
* L(v_j) = 0 for every j (a repeated column), so L annihilates V.
* L(f) = Δ ≠ 0.

So the finite family {t_k : k in I} annihilates V and not F6. This is the
required construction. Taylor coefficients, not derivatives, are used: the
k-th derivative at 0 is k!·t_k, so they differ by an invertible factor
once p > N.

## 6. Persistence modulo large primes

The entries of M_I and the denominators lie in the ring O of S-integers of K,
where S contains the primes dividing A, C, nl(n²−l²), the denominators of the
coefficients of the v_j and f, and the primes ≤ N. Then:

* D₀(0) = A^a C^b is a unit in O, so each w has a Taylor series mod any prime
  𝔭 of O and the reduction commutes with τ_N.
* Δ is a nonzero element of O. It lies in only finitely many primes. Take any
  prime 𝔭 not containing Δ (all but finitely many).
* Modulo 𝔭, L still has entries in O/𝔭, still kills the reductions of
  v_1, …, v_r, since that is a polynomial identity (a repeated column), and
  L(f) ≡ Δ ≢ 0.

The same prime also keeps Claim D valid directly: Q_i, Q_−i reduce to elements
whose determinant 8i·nl·(n²−l²) is a unit. So the set of bad primes is the
finite set of primes dividing Δ and the finite set above. This is Cramer's
rule: a nonzero minor stays nonzero except modulo its finitely many prime
divisors. Hence the contradiction with the "tie" in 187 holds at every
sufficiently large selected prime.

## 7. What is not shown by a program

The chemlean file has one `sorry`, named
`taylor_functionals_separate_span_from_F6`. It stands for sections 4 to 6
above. Those are shown here by hand, without gaps, but chemlean has no
rational-function or reduction-mod-p step. `--sorries` on this file lists
only that one. I did not run `--sorries` on `general_theorem.chem.py`, since I
changed no file it uses.

## 8. Corrections and limits

* The determinant is more than needed. Only "(A, C) ≠ (0, 0)" is used, and
  then nl(n²−l²) ≠ 0. The case n = 0 or l = 0 or n = ±l is not covered:
  there Q_i and Q_−i can both vanish for a nonzero (A, C), and F6 may then be
  in the span. This is the same limit that 187 section 1 states.
* The claim depends on join 2: pole order at most 4 at ±i for every other
  function at order six. If any lower function had an order 5 pole there,
  Claim E fails. Note 187 says the radial function has order 3 and all others
  at most simple or none at ±i, so there is room, but that is read, not run.
* The claim does not say the span includes every function that can occur.
  That list is from note 187 and note 130 (not read).
* A float run was not used. Nothing here is a numerical guess.

## 9. Feature retry: vectors, integers, series and explicit finite sets

At chemlean `ba63d6b4` I retried the file against vectors and small matrices (ADR 42), whole
numbers (ADR 39), series bounds and explicit finite sets (ADRs 40 and 44). Probes and exact
outputs are in
[h773-fifth-pole-determinant-independence.ba63d6b4-retry.md](h773-fifth-pole-determinant-independence.ba63d6b4-retry.md).

* **Vectors and `det` help the determinant.** The four real forms L1 to L4 are the rows of a
  4 by 4 matrix M whose columns are the coefficients of a1, a2, c1, c2. A probe shows
  `det(M) == 16*x^2*y^2` for every x, y, and `det(M) > 0` from `x^2 > 0`, `y^2 > 0`. This is
  `4ixy` squared in modulus, the real form of Claim D over the whole real family, not a finite
  example. It is a second program form of what T1 to T3 already check.
* **But `det` stops at 6 by 6**, a matrix size cannot be an unknown, and a complex entry such as
  `turn(1/4)` is refused. The Taylor matrix has size r+1 with r the symbolic dimension of V, and
  its entries are Taylor coefficients of rational functions.
* **Integers do not reach the prover.** `integer("n")` marks an unknown as whole for a turn, but
  the whole-number rules are checker-only; a probe of `n > 0` giving `n >= 1` fails.
* **Series give bounds, not coefficients.** `power_series_tail` bounds a tail for any number of
  terms and says the result cannot be used by `show`; it does not extract the exact Taylor
  coefficients that form the minor.
* **Finite sets are written out.** `least`/`greatest` take one list whose length is a Python
  integer. There is no set type, no indexed family of symbolic length, no `forall i < r`.

So the span and mod-`p` step still has no chemlean vocabulary: rational functions, pole orders at
`i`, a basis of symbolic length, the Taylor matrix, and prime reduction are all outside the
language. The `sorry` `taylor_functionals_separate_span_from_F6` stays, and its three joins and
the analytic and prime-reduction blockers are unchanged. No closure is claimed.
