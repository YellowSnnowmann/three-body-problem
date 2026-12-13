# h7-effective-threshold-or-impossibility. Can the thresholds in H6 and H7 be made effective?

Serves H7. Kind: new math. Result: **reduced**. The question splits into an
arithmetic half and a dynamical half. The arithmetic half is made computable
by a hand argument that is short but new (section 4). The dynamical half is
ineffective as written and is cut down to three explicit statements (section 6).
Nothing here is proved in full. Program:
[the chemlean file](h7-effective-threshold-or-impossibility.chem.py). It checks
exponent arithmetic only; its four sorries are named in section 8.

## Joins made by reading (no program checks these)

1. **The structure of the arithmetic step.** From [note 186](../notes/186-b-rational-returns.md)
   sections 3 and 4, and [note 187](../notes/187-b-apsidal-reflection.md) section 5:
   each fixed order k gives an estimate "sum of orders below k is O_k(x^k)"
   for two series (physical and clock), and the contradiction is by the
   descent of notes 125, 126 and 129. I take their statements as written.
2. **The descent.** I read [note 125](../notes/125-b-exterior-descent.md) in
   full, and [note 126](../notes/126-b-four-derivatives.md), [note 124](../notes/124-b-prime-clock.md)
   and [note 129](../notes/129-b-circular-transverse.md) sections 5 and 6.
   I did **not** check their algebra. They are hand proposals.
3. **Notes 130 and 181.** Read only at section 3 of 130 (the pole table), and
   not at all for 181. Their no-arc claims are quoted.
4. **Heights.** Every lifted coordinate has height at most c_h log S + c_h',
   with c_h, c_h' fixed (note 125 section 1, note 126 section 4). D is the
   degree of the number field that holds the coordinates of one input. It is
   at most 2^m for m adjoined square roots. Both are quoted from the notes, not recomputed.
5. **Liouville.** For a nonzero algebraic number a of degree at most D,
   |a| >= exp(-D h(a)) with h the absolute log height. Textbook (I checked
   it from the minimal polynomial: the product of the roots is at least 1/|leading
   coefficient|). The bound h(P(x)) <= log T + h(coefficients) + deg(P) max h(x_i)
   for a polynomial with T terms is also textbook.
6. **Dynamics.** Notes 183 to 185 are not reread for this leaf. Section 6 lists
   from [note 185](../notes/185-b-shrinking-band.md) only the sentences that
   say or imply an unspecified constant (found by search, then read).

## Sources

| Source | Status |
| --- | --- |
| Note 186 sections 1 to 8 | read |
| Note 187 section 5 | read |
| Notes 124, 125, 126 | read; algebra not checked |
| Note 129 sections 5, 6 | read; not checked |
| Note 130 section 3 | read in part |
| Notes 181, 183, 184 | not read here |
| Note 185 | searched for constants; sections 5 and 7 read |
| Stacks Lemma 10.115.4 and 10.116.1, cited by note 125 | quoted from note 125, not opened |
| Liouville inequality, Bezout, Hilbert function, Siegel lemma | textbook, not opened |

## 1. What "effective" means here

H7 says: for B > 0, mu > 0 there are eta and S0 such that, for exact rational
input of height at most S^B with (1) of note 186 and S >= S0, the conclusions
hold under NOHIT. The question is whether S0 (and the eta, and the order k
used in (4) of note 186) is a **computable function** of B, the masses and mu,
and whether an explicit formula can be given.

There are three nested answers.

* **Explicit.** A closed formula N(B, masses).
* **Computable.** An algorithm that, given the parameters, halts with S0.
* **Certifiable per input.** An algorithm that, given one input x, either
  halts with a proof that x is good, or runs forever. This needs no S0.

Section 2 shows the first fails for the method of note 129 section 6.
Section 4 gets the second for the arithmetic half only. Section 5 gets the
third for the arithmetic half with no new idea.

## 2. The naive route (i) fails: Liouville alone is too weak

Height descent is meant to turn "nonzero" into "not too small". Try it with
the simplest possible lower bound. Put s = S^(-1/2) and L = log(1/s), so log S = 2L.

* The truncation error at order K is s^(K-2), that is exp(-(K-2) L).
* The term s^K in the series is a nonzero algebraic number whose height is at
  least K h(s). Since s^2 = 1/S and S^2 is a rational of numerator or
  denominator at least S^2 (the radius is the length of a rational vector),
  h(s) >= (1/2) log S = L. So h(s^K) >= K L.
* Liouville then gives exp(-D K L) at best. With D >= 1 this is **smaller**
  than the error exp(-(K-2) L). It cannot exclude a value below the error.

The program checks the inequality D K > K-2 and the per-order version
(`liouville_alone_misses_the_truncation_exponent`,
`liouville_exponent_per_order_is_at_least_the_series_exponent`). Adding the
degree in the inner coordinates only makes the Liouville exponent bigger.

So no explicit exponent N(B, masses) comes from Liouville alone, for any B.
This is not a defect of constants. The size of s^j and its height are the
same order, so the lower bound has no room, and the shortfall is already
there at one monomial. I mean it as a statement about the method, and it is a
hand argument. It does not say effectivity is false.

(There is a related point. B >= 1 up to o(1) is forced, since the radius S is the
length of a rational vector with height at most S^B. So no small-B regime
rescues the naive route.)

The note 125 trick is what replaces Liouville. It builds an auxiliary
polynomial P of degree l that is O(s^k) with k = (C+1) l + 1, against the
Liouville bound s^(C l). The gap is l+1 orders
(`the_descent_polynomial_beats_liouville_by_one_order_per_degree`).
Here C = 2 D c_h + (terms from the height of P) is linear in B
(`exponent_C_is_linear_in_the_height_exponent_B`).

## 3. Where the notes make the arithmetic ineffective

In note 125 sections 1 and 2 one takes a **sequence** of failures, one for
each order, then a closed algebraic set A0 of least dimension that contains
infinitely many of them. Section 6 ends: P is nonzero in A0, so it
vanishes at only finitely many sequence points, yet by (4) it vanishes at all
late ones. Contradiction.

The ineffectivity is in exactly two places.

* **E1.** A0 is chosen from the sequence. Its degree, and the constants that
  follow (the exponent b of section 5, the finite set of primes, the length
  l of section 6), have no bound given in advance.
* **E2.** "Finitely many exceptions" has no bound.

Everything else in the arithmetic is effective once A0 is given: Hilbert
function counts, Gröbner division, Siegel-type linear algebra, Liouville.
The proof of the claim that F is a unit in the completed local ring
(note 125 section 3) goes through Noether normalization and complex arcs.
That is a proof that b exists. Given A and the polynomials J_j, b is found
by trying b = 0, 1, 2, ... in the local ring, and the claim says this halts.

The step "no algebraic arc" (notes 124, 126, 129, 130, 181) proves a
statement about every irreducible Q-variety in the adjoined variety at once.
It does not use the sequence. This is the observation that makes section 4 work.

## 4. New step: replace the minimal set by a tree (hand proof)

Notation. W is the variety of note 125 section 1: the lifted coordinates with
the identities (3) and the adjoined reciprocals. Its dimension is at most
n_W. Let x be a rational input in the family and **bad at order K** if

    |F_<K(x)| <= s^(K-3)   (or more generally  |F_<k(x)| <= E_k s^k for k <= K).   (V)

(V) is the shape that (4) of note 186 gives for each fixed order, with the
constants E_k of statement D1 below.

**Step 0. From one point to all lower orders.** If |F_<K(x)| <= s^(K-3) then for
each k <= K-3 we have F_<k(x) = F_<K(x) - sum over k <= j < K of s^j J_j(x). The J_j
are bounded on the compact domain by explicit constants M_j (they are
polynomials found by the finite recurrence of note 122). So |F_<k(x)| <= (1 + sum_j M_j) s^k.
This is (2) of note 125, for **one** point and **explicit** constants. A sequence
was never needed for it.

**Step 1. One node.** Let A be an irreducible closed Q-subvariety of W of dimension d >= 1,
with s not constant on A. Run sections 3 to 6 of note 125 on A in place of A0.

* Section 3 (the unit claim) and sections 4 (specializing) use only that A is
  irreducible and defined over Q, and that no algebraic arc of A has
  F = 0. The last is the no-arc claim, which holds on all of W, so on A.
* Section 5 gives b, finitely many primes of dimension d-1, and polynomials d_1, h.
  These depend on A and F, not on points. Computable by search for b, then
  saturation in the local ring.
* Section 6 gives l by counting. The number of monomials of degree at most l
  modulo I(A) is at least a l^d with a = deg(A)/d! up to lower terms. The
  number of linear conditions is at most about r (C+2)(1 + C_1 (C+2)) l^(d-1),
  where r bounds the dimension of the remainders in A/(s,h) in degree
  at most (1 + C_1 (C+2)) l, divided by l^(d-2). So l exceeds
  l_0(A) = b_A / a_A suffices, with b_A of degree d-1 in C
  (`dimension_three_count_closes_above_a_threshold_linear_in_the_ratio`
  for d = 3, and `threshold_in_b_is_quadratic_in_C_when_dimension_is_three`).
* The polynomial P_A of degree l, nonzero modulo I(A), has P_A(x) = O_A(s^k) at
  every x of A that satisfies (V) for orders up to K_A = b + k + 3 here
  k = (C+1) l + 1. The constants in O_A are explicit.
* Liouville (join 5) with the height of P_A and of the coordinates gives
  P_A(x) = 0 or |P_A(x)| >= kappa_A s^(C l). Since k > C l, for
  s < s_A (explicit) we get P_A(x) = 0.

So **every bad point of A with s < s_A lies in A ∩ V(P_A)**. This is a union
of Q-irreducible components of dimension at most d-1 (Bezout; the program has
this as a sorry, `bezout_lowers_dimension_and_multiplies_degree`), of total degree at
most deg(A) l.

**Step 2. The edge cases.**

* d = 1. Then A/(s,h) is the zero ring. The decomposition P = sU + hV with
  h = O(s^k) gives, for P = 1, the bound 1 = O(s). So there is s_A with no bad point
  of A below it. (This is the case where note 125 says P cannot be a
  nonzero constant: here it can, and it is the contradiction.)
* d = 0. A is a finite set of algebraic points. The values of s on it are
  finitely many numbers. Take s_A below the smallest positive one.
* s constant on A. Same as d = 0.
* s = 0 never meets A (a unit in the coordinate ring). Then b = 0 and
  h = 0 and the count is vacuous; s^(-1) is a polynomial in bounded
  coordinates, so s is bounded below on A, explicitly.

**Step 3. The tree.** Start at A = each Q-irreducible component of W.
Apply Step 1 to get the components of A ∩ V(P_A), and recurse. The depth is at most
n_W + 1 and the width at each node is finite. All the data (b, l, k, s_A, K_A) at each
node are computable from the node. Put

    K_0 = max over nodes of K_A,       s_0 = min over nodes of s_A.

Every input of height at most S^B with S >= S_0 := s_0^(-2) and bad at order
K_0 lies in some leaf, hence is in no leaf. So there is none.

**Conclusion (EA, hand).** Given the explicit E_k of D1, the pair (K_0, S_0) is
a computable function of (B, masses, mu). The proof is by algorithm and has no
sequence and no limit.

**The order k as a function of B.** At a node of dimension d, k = (C+1) l + 1 with
C = c_0 B + c_1, c_0 = 2 D c_h. The count gives l_0 of degree d-1 in C, so

    k = O_A(B^d)     and     K_A = b_A + k + 3.

For a node of dimension 3 this is the cubic in the last theorem of the
program. The constants (a_A, r_A, b_A, C_1) depend on the node, so this is a
shape and **not** a formula. For the physical series, the node data
come from a variety of dimension at most n_W, so degree in B at most n_W.

**What EA does not give.** There is no closed form: b_A comes from a search with no
a priori bound, and the nodes are found by running the algorithm. So (i) holds in
the second sense of section 1 (computable) and fails in the first
(explicit). No polynomial bound on S_0 in B is claimed.

**Weak spots, stated.**

1. The notes 124 to 130 and 181 are hand proposals. If the no-arc claim fails
   for one arc type, the tree has a node it cannot close.
2. Step 1 asserts that sections 3 to 5 of note 125 never use minimality. I checked
   the text. Section 2 says "every nonzero element of A0 vanishes on only
   finitely many retained points" and I find that used only at the end of
   section 6. I did not verify all of the algebra in sections 3 and 4.
3. The height of the lifted coordinates (join 4) must hold for every point of
   the family, including the coordinates adjoined for H73 (the ratios H_c/x_c
   and so on). The notes say "at most subpower growth", and I use polynomial.
4. The fractional-order variant of note 130 section 5 and the exponent eps
   need the same tree with a fixed root adjoined. Not rewritten.

## 5. Per-input certificates need no threshold

Take x in the family. Compute F_<k(x) exactly in the number field, for each k
in turn, and a rigorous bound on the remainder of the series (the finite error of
note 122 section 3 is computed, not just O(.)). If |F_<k(x)| exceeds twice the
remainder bound for some k, the arithmetic half of H73 holds at x,
and the search halts. This halts on **every** x outside a finite set, but
there is no bound on that set unless section 4 holds.

So for the recognition test of T2 and T3, the arithmetic part gives a
**one-sided test with a certificate**, without any S0. What is missing without
EA is totality (a bound on where it must halt). With EA it is total above S_0.

## 6. The dynamical half: three explicit statements still needed

The arithmetic tree consumes (V) with explicit E_k. The notes do not give E_k
and also use contradiction sequences in the dynamics. I list the places
where an unspecified constant or limit enters.

* **D1. Truncation constants.** Note 186 section 3: "the truncation through
  order l changes by O_l(x^(l-2))". Needed: explicit E_k, say E_k <= c^k (k!)^a,
  from the explicit formula for the derivative bound in note 122. This is a computation
  of the same type as the formal series, and needs a bound on the growth of the J_j.
* **D2. The exponential cutoff and the circle.** Note 185 section 3 ("exp(-a/p^3)"),
  section 5 ("one sufficiently large fixed M"), and the invariant circle of H4. Needed:
  explicit a, explicit M and explicit smallness of the C^4 error in the circle
  theorem. Effective invariant circle theorems of this kind exist in the
  literature (KAM with explicit constants), but I did not open any, so I make
  no claim that they apply here.
* **D3. The two sign arguments and the limit statements.** Notes 186 section 5
  ("tends to"), section 8 ("take a sequence with eta tending to zero")
  and 187 section 5 use limits. Each needs a rate. The proofs use
  drift estimates that are quantitative in form, so I expect these to be effective
  with work, but the notes do not state rates.

H7 needs all three. With D1 to D3 and EA the thresholds eta, S_0 are
computable. Without them EA is a statement about the arithmetic only.

## 7. Is the contradiction structure inherent?

**No for the arithmetic.** Section 4 removes it, if it is right. The sequence
and the minimal set A0 were presentation: Noetherian induction on explicit
subvarieties does the same work.

**Not shown for the dynamics.** D1 to D3 are not obviously inherent. I have no
argument that no computable S_0 exists, and I do not believe there is one. This
leaf does not claim impossibility in any part.

**An analogy, not a proof.** The arithmetic content is "a rational point cannot
approximate a formal arc to better than the Liouville exponent divided by about
2 D B". Results of that shape (Thue, Siegel, Roth) are ineffective in general.
Here the tree works because the target is not one algebraic number but the whole
adjoined variety, and every point with a fixed small order of approximation is
cut by a **computed** polynomial. If this fails somewhere, the failure will be at
Step 1: an A where the claim "F unit in the completed local ring" is not
known.

## 8. What the program checks, and the sorries

| Theorem | What it shows |
| --- | --- |
| `liouville_alone_misses_the_truncation_exponent` | D K > K-2 |
| `liouville_exponent_per_order_is_at_least_the_series_exponent` | no room per order |
| `the_descent_polynomial_beats_liouville_by_one_order_per_degree` | k - C l = l+1 |
| `exponent_C_is_linear_in_the_height_exponent_B` | k increases with B |
| `dimension_three_count_closes_above_a_threshold_linear_in_the_ratio` | count for d = 3 |
| `threshold_in_b_is_quadratic_in_C_when_dimension_is_three` | quadratic in C |

Four sorries, each named. Bezout for a variety and a hypersurface; the descent
on every irreducible subvariety (section 4, new, by hand); no algebraic arc
(notes 124 to 130, 181); explicit dynamical constants (D1 to D3). I did not run
`--sorries` on `general_theorem.chem.py`, since I changed nothing it uses.

## 9. The statements that remain, precisely

* **EA.** Run the tree of section 4 on W for each series of H73 (physical;
  clock with adjoined ratios; fractional-order variant). Check, with the real
  algebra of notes 124 to 130 and 181, that each node closes. Output: computable
  K_0, S_0 from E_k.
* **D1.** An explicit bound E_k for the truncation error of both series.
* **D2.** Explicit a, M and circle-theorem thresholds in notes 184 and 185.
* **D3.** Rates in the limit statements of notes 186 section 5, 186 section 8
  and 187 section 5.
* **Not asked, but the next question.** An a priori bound on the search for b_A
  in EA. Without it the threshold is computable but not known to be of any size.

The corrected form of the original question is therefore: the thresholds in
H6 and H7 are not given by Liouville alone and cannot be got that way. They are
computable if EA, D1, D2 and D3 hold. Explicit formulas are not claimed.
