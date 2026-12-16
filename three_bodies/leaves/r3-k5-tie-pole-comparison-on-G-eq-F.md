# r3-k5: the pole comparison on Sigma, split from the tie sign

Leaf `r3-k5-tie-pole-comparison-on-G-eq-F` (serves G6b tie sign on Sigma; kind textbook).
Program: [r3-k5-tie-pole-comparison-on-G-eq-F.totum.py](r3-k5-tie-pole-comparison-on-G-eq-F.totum.py).

**Status: proved-conditional.** Part (i) is a complete hand proof (a Laurent argument). The
program shows every polynomial identity it uses (14 theorems). It leaves two steps as named
sorries (S1, S2), both textbook. Part (ii) is a table. It says what follows for each verdict on
the tie sign, and does not choose a verdict. `--sorries` on the program lists S1 and S2 only. I
did not run it on `general_theorem.totum.py`.

## Joins by reading, and sources

Joins that no program checks:

1. **S1, Laurent coefficients.** At a simple zero z of G, G(z+w) = w (G'(z) - A w) exactly
   (shown). The leading coefficients of `R^2/G^3` and `(a/R)(R/G)'` are read from that.
2. **S2, degree bound.** After clearing by `R^3 G^3` (degree 12), the numerator has degree at most
   12. A rational function with Taylor coefficients 1 to 12 zero at 0, and `R G` nonzero at 0,
   is constant. Textbook; the degree count 10, 8, 7 is read, not shown.
3. **Zero exists.** G has degree 2 since A is not zero, so it has a zero in the algebraic
   closure of the field (char 0).
4. **Sigma data.** A = C, D = -J, F = G, N2 = 0, A = N1/2, J = (P1 - i P2)/2 are from the Sigma
   leaf (section 5 there) and note 187 section 2. I read them and do not re-derive them.
5. **The three functions are the ones of note 187 section 3.** That the arc gives these three
   functions with scalar multipliers `eps_k c_k` is note 187 section 3 and the Sigma leaf
   section 6, taken as written. I do not re-derive the row sums of note 181.
6. **The finite derivative list.** I assume the list in the descent contains derivative orders
   1 to 12 at the base point (or is equivalent to them). That is what "full rank" means here.
   If the list is shorter, the pole argument gives independence of functions, not of a short list.

Sources.

* Sigma leaf `r2-g6b-sigma-symmetric-set-classification.md` (section 6) and its chem file: **read**.
* h772 leaf `r2-g6b-h772-disjoint-zero-pole-comparison.md` and its chem file: **read** (its
  pole-order table, and the identities `G'^2 + 4AG = 4(A^2+J^2)` and `W = -R G'` at a zero).
* Note 187 sections 2 and 3: **read**. Note 181: **only quoted** here (through the Sigma leaf
  and note 187: row one, row two with one extra derivative, and "at least one of c1, c2 is not
  zero"). Nothing here re-derives 181. Note 181's claim is a hypothesis of part (i).
* Pole-order and Laurent arguments: textbook complex analysis; no paper is used.

## 1. Setting and the statement

Work over a field K of characteristic 0 (complex numbers in practice). Put

    R = 1 + u^2,    G = A(1 - u^2) + 2 J u,    W = R'G - R G'.

On Sigma the second quadratic F equals G (Sigma leaf, section 5). Hypotheses on the data:

* (H1) a is not zero (the chart constant, `a T = u + u^3/3`).
* (H2) A is not zero.
* (H3) A^2 + J^2 is not zero.

On Sigma these hold. Sigma_l: A = N1/2 with N1^2 = 1 - n^2 >= mu, and 4(A^2+J^2) = -n^2, not
zero (`discriminant_on_sigma_l`; on that branch N1 P1 = 0 with N1 not zero gives P1 = 0, so
J = -i eps/2, `sigma_l_has_p1_zero`). Sigma_n: N1^2 = 1, 4(A^2+J^2) = l^2, not zero
(`discriminant_on_sigma_n`). Both rest on n not zero (resp. l not zero), which is the tilt
condition (2) of note 186 combined with l = 0 (resp. n = 0).

Write the three functions

    f3 = R^2/G^3,    f1 = (a/R)(R/G)' = a W/(R G^2),    f0 = a (1/R)'/R = -2 a u/R^3.

Let e1, e2, e3 be in {0, 2} and c1, c2, c3 be the row scalars. Put

    al = e1 c1,    be = e2 c2,    ga = e3 c3.

The Sigma identity of the Sigma leaf (section 6) is

    (*)   al f3 + be f1 + ga f0 = const.

## 2. Part (i): the comparison

**Lemma K5(i).** Under (H1) to (H3), if (*) holds in K(u), then al = be = ga = 0 and const = 0.
In particular, if al is not zero or be is not zero, then (*) is impossible.

(Equivalently: if e1 c1 or e2 c2 is not zero, the identity (*) cannot hold.)

*Proof.*

Step 0, the zero set.

* G has two zeros in the closure of K counted with multiplicity (H2, degree 2). Take one, z.
* z is simple: `G'^2 + 4 A G = 4(A^2 + J^2)` (shown, `a_zero_of_G_is_simple`) gives
  G'(z)^2 = 4(A^2+J^2), not zero by (H3). So G'(z) is not zero.
* z is not +-i: the identity `4(A^2+J^2) = G(u) G(-u) + R(u)(A^2(3-u^2) + 4J^2)` (shown,
  `a_zero_of_G_is_not_a_critical_point`) at a point with G = 0 and R = 0 gives A^2 + J^2 = 0,
  against (H3). Equivalently G(i) G(-i) = 4(A^2+J^2) (this is the "discriminant" of the Sigma
  leaf; its values on Sigma are -n^2 and l^2 above). So R(z) is not zero.
* G(i) and G(-i) are both not zero, from the same product.

Step 1, the cubic pole at z. Put w = u - z. Then G = w (G'(z) - A w) exactly (shown,
`local_form_at_a_zero`). So

* f3 = R^2/G^3 has a pole of order exactly 3, with coefficient R(z)^2/G'(z)^3, not zero.
* f1 = a W/(R G^2). At z, W = 2uG - R G' (shown, `second_row_numerator_at_a_zero`) equals
  -R(z) G'(z), not zero. So f1 has a pole of order exactly 2, with coefficient
  -a/G'(z), not zero by (H1).
* f0 has denominator R^3, and R(z) is not zero, so f0 is regular at z. A constant is regular.

The coefficient of w^-3 in (*) is al R(z)^2/G'(z)^3 and nothing else contributes. So al = 0
(cancel a nonzero factor, `cancellation_of_a_nonzero_coefficient`).

Step 2, the double pole at z. Now al = 0, and the coefficient of w^-2 is -be a/G'(z). So be = 0
by (H1).

Step 3, the cubic pole at u = i. Now (*) reads ga f0 = const. The remaining function f0 has the pole at +-i (f1 has a simple pole there too, W(i) = 2i G(i) not zero, but be = 0 already removed it; f3 is regular there since G(i) is not zero). In
`-2 a u = (a/4)(2u)^3 - 2 a u R` (shown, `radial_function_has_an_exact_cubic_pole_at_i`), the
remainder term has R as a factor. So at u = i the coefficient of (u - i)^-3 in f0 is a/4,
not zero. Hence ga = 0, and then const = 0.

Step 4, from derivatives to functions. S2: if the identity holds only as vanishing of
derivatives of order 1 to M at the base point, take M >= 12. Then h = al f3 + be f1 + ga f0
has `h - h(0) = N/(R^3 G^3)` with N of degree at most 12 and `h - h(0)` zero to order 13 at 0,
where `R^3 G^3` is nonzero (R(0) = 1, G(0) = A). So N = 0 and (*) holds in K(u). QED.

**What this does and does not claim.**

* Step 3 gives more than the task asks: a nonzero radial scalar alone is also impossible. The
  task reads the radial row as free. In the real argument it is set by the radial identity of
  note 187 section 2. Whether `c3` can be nonzero in the physical problem is not shown here.
  So part (i) is stated for al, be only, and Step 3 is a remark.
* The field is characteristic 0. Large prime fields (p > 12) work by the same steps; I did not
  check where the proof uses 2, 3 and 4 as units, so I do not claim it.
* The proof uses the three functions only through their poles. The Sigma leaf's sympy check
  (zeros -3i and -i/3 at N = (3/5, 0, 4/5), cubic coefficients 125i and -125i/81, coefficient
  1/4 at i) is evidence and agrees with Steps 0 to 3. I did not rerun it.

## 3. Part (ii): which tie patterns leave nothing to compare

Take (e1, e2) in {0,2}^2. By part (i), the comparison produces a contradiction exactly when
al or be is not zero:

| (e1, e2) | al = e1 c1, be = e2 c2 | pole comparison |
|---|---|---|
| (2, 2) | 2 c1, 2 c2 | decisive, since c1, c2 are not both zero (note 181) |
| (2, 0) | 2 c1, 0 | decisive iff c1 is not zero; else empty |
| (0, 2) | 0, 2 c2 | decisive iff c2 is not zero; else empty |
| (0, 0) | 0, 0 | empty: nothing to compare |

"Decisive" means (*) is impossible, so Sigma is not an exception to the descent. "Empty" means
(*) reads `ga f0 = const`; it holds with ga = 0, const = 0, and gives no contradiction by the
rows 1 and 2. In case (0,0), the only constraint left is the radial one, `e3 c3 = 0` (Step 3).
If note 181 gives c3 not zero, the radial row alone would contradict; this is not decided here.

The pattern (0, 0) is exactly "both rows cancel on the tie". It is the only pattern in which
rows 1 and 2 give nothing whatever the scalars are. A pattern with one 0 is empty only when
the surviving row's scalar happens to be zero, and since c1, c2 are not both zero, that is one
specific case (c1 = 0 with (2,0), or c2 = 0 with (0,2)), not a general one.

## 4. The conclusion for each verdict on the tie sign

The Sigma leaf leaves one question open: is the constant of each row even or odd in sigma (K1)?
Part (i) does not depend on the answer; the answer fixes (e1, e2, e3).

* **Verdict D (even constants: "double", the Sigma leaf's section 6 reading).** (e1, e2, e3) =
  (2, 2, 2). By part (i) and "c1, c2 not both zero" (181), (*) is impossible. Sigma is not an
  obstruction. G6b closes on Sigma, conditional on K1, K2 and the reading of notes 181 and 187.
* **Verdict C (all constants odd: every signed pair cancels).** (e1, e2, e3) = (0, 0, 0). (*) is
  `0 = const`; part (ii) says the comparison is empty. The descent produces no contradiction on
  Sigma, and Sigma is a genuine exception to the method of note 187. Nothing in this leaf rules
  that out. Section 7 of the Sigma leaf shows cancellation for a different set (N1 = 0).
* **Verdict M (the sigma in `-A/(sigma i)` is the chain-rule sigma: a signed derivative of order
  m contributes (-1)^m).** Row two carries one more derivative than row one (note 181 section 2,
  as the Sigma leaf quotes it), so e1 and e2 differ: exactly one of them is 0. Which one depends
  on the parity of the derivative order of row one, which I did not read from the sums of note
  127. If row one survives, (e1, e2) = (2, 0), decisive iff c1 is not zero. If row two
  survives, (0, 2), decisive iff c2 is not zero. In each case the surviving scalar can be zero
  only if 181 allows the other scalar to be the nonzero one; that is a statement about note 181,
  not decided here.

So the final G6b claim on Sigma is conditional on one thing: the parity of the constants.
Under D it holds. Under C it fails (no argument). Under M it holds exactly when the surviving
row scalar is nonzero. All three cases are written out above; none is left implicit.

## 5. What is proved and what is not

Proved, by hand with the program for the polynomial steps:

* Simple zeros, none at +-i, and the nonzero cubic and double pole coefficients, for one
  quadratic G with (H1) to (H3), over a field of characteristic 0.
* Part (i): the identity forces al = be = 0, so it is impossible when al or be is not zero.
* Part (ii): the table in section 3.

Not shown (named sorries or joins): S1, S2 (textbook); the Sigma data and the form of (*) as
read from the Sigma leaf and notes 181, 187 (joins 4 and 5); the parity of the constants
(the verdict); whether c3 can be nonzero; characteristic p.

I did not verify the Sigma leaf's claim that rows one and two have the scalars shown, nor the
claim "c1, c2 not both zero" (note 181, only quoted). Nothing here makes them stronger.
