# h4-k5-tie-reversible-sign-radial

Leaf `h4-k5-tie-reversible-sign-radial`, under node k5 (tie sign, note 187) of
[H-ROUND3.md](H-ROUND3.md). Kind: new-math. Program:
[h4-k5-tie-reversible-sign-radial.chem.py](h4-k5-tie-reversible-sign-radial.chem.py).

This leaf finishes the reversible-normal-form and Laurent-pole programme the r3 leaves began, and
adds the missing prime-quantifier and degenerate-launch arguments. It is one coherent argument that
uses the two independent structural indications of doubling (reality/parity, and the single
convention count) and proves their inputs, and that treats the radial column as an **optional**
column rather than a required nonzero one.

**Status: proved-conditional.** The hand proof is complete given the named joins below. Eleven
joins are read or quoted and are not machine-checked (T, K, Id, W, K2, I, NF, OR, ID, AR, W0). One
of them (I, row independence) is needed only for the per-row form; the total per degree does not
use it. The program lists exactly these eleven, and nothing else. **Strict closure is not met**: the
joins are reads, so `strict_closed` is false.

## 1. The statement, split

For every finite clock order N:

1. **J_N real, O(3)-invariant, time-reversal even, with a unique finite Kepler-frequency
   decomposition.** (Lemma R, sections 4 and 5.)
2. **The frequency swap on arcs.** On every real or complex algebraic arc with the Gram symmetry
   (S), with nondegenerate span handled by a Witt / Zariski-density step and the planar corner
   treated separately, `J_{N,-w} = J_{N,w}` as series. (Theorem A, Corollaries B and C, section 6.)
3. **The radial recurrence.** Derive it independently and show its signed-time expression is
   `c_+ - c_- = -i c (M_p/p) e_1(t^p)`, while its real-time even rows double and its odd rows
   vanish by parity. (Section 7.)
4. **Conclusion.** Rows one and two double on Sigma; the radial "cancellation" is precisely the
   optional-column dichotomy, not a counterexample to time-reversal doubling. (Section 8.)

The task wording about "covering N1 = 0 and Wieferich cases", "pole comparison", "reality/parity"
and "the consequences of both refutations" is addressed in sections 7, 8 and 9.

## 2. The objects, and what is read

Write the regularised Hamiltonian of notes 122 and 124 in normalised units (lambda = 1),

    G1 = G0 + f r B + r U,     G0 = n (A - m),     B = V^2/2 - K/R,     U = W - f B.

Here q, u are the inner relative position and velocity, r = |q|, Y, V the outer ones, R = |Y|,
A = r(u^2 + lambda)/2, D = q.u, P = r u, C = (lambda - u^2) q/2 + D u. The clock J is built in
note 122 section 2 and note 124 section 1: split each order with `X = delta M/(lambda k^2)`,
`chi <- chi - X`, `M <- M + delta X`, transform by `exp({., s^j chi})`, and put

    T_comp G1 = G0 + Z,   delta Z = 0,   J = lambda T_comp^{-1} Z / (f m),   delta = {., G0}.

Its leading term is `s^2 (A/m)(z^2/2 - K)` with `s = R^{-1/2}`, `z = V/s`. Note 126 section 1 adds
the high orders with `chi = delta^{-1}((1 - M)H + {Z, chi})`. I **read** note 122 sections 1 to 2,
note 124 sections 1 to 4, note 126 sections 1 to 4, note 129 sections 2 to 5 and note 181 sections
2 and 5 for these constructions. I did **not** re-derive the integrality of the chart, the row sums
of note 127 behind the `h` powers, or notes 74, 127, 128, 130, 186; nothing here rests on them
beyond the joins named in section 3.

Time reversal is `T: (q, u, r, Y, V) -> (q, -u, r, Y, -V)`. It fixes X = q - C and r - A and
negates P = r u and D = q.u (since C is invariant under u -> -u, D -> -D). It is an antisymplectic
linear involution: `{F o T, H o T} = -{F, H} o T`. The Kepler flow obeys `T Phi^theta = Phi^{-theta} T`.

Call F **even** if `F o T = F`, **odd** if `F o T = -F`.

## 3. Joins made by reading, and sources

Joins that no program checks. Each is a named `sorry` in the program.

* **T. Reversibility (textbook, read).** `T` is antisymplectic, `G1` is `T`-even and
  `O(3)`-invariant (each term is a polynomial in r, A, z^2, e.q, q^2 and dot products), and
  `T Phi^theta = Phi^{-theta} T`. Notes 122 section 2, 124 section 1: **read**. The bracket facts
  are textbook.
* **K. Kepler frequency decomposition (textbook, read).** `delta = {., G0}` acts on bounded-degree
  polynomials as a diagonalisable operator with integer eigenvalues i k; `g_sigma, h_sigma` have
  frequency sigma; frequencies are bounded by the degree (note 122 section 2, "no frequencies above
  the degree"). Notes 122 section 2, 124 sections 2 to 3, 126 section 1: **read**.
* **Id. The sigma-term (read).** The residue is the frequency `sigma p` part of `p^j J`; other
  frequencies give no denominator p (note 126 section 1, "only +-p need be followed"; note 181
  section 2). **Read.**
* **W. Witt and Zariski density (textbook, quoted).** Two lists of vectors in C^3 with equal Gram
  matrices and a nondegenerate span differ by an element of O(3, C); an O(3, R)-invariant polynomial
  is O(3, C)-invariant. **Quoted**, not proved. Used only for complex arcs.
* **K2. The descent imposes (S) (read).** The descent of notes 186 and 187 can impose the Gram
  symmetry equations (S) as identities on the arc, the same way note 187 section 2 imposes w = 0.
  **Read**, not rederived.
* **I. Row independence (read).** The six row functions of note 181 section 2 (rows one, two and
  radial, both signs) are independent on states, so a T-even total splits row by row. Note 181
  section 5, **read**, not rederived. Needed only for the per-row form.
* **NF, OR, ID, AR, W0** are the five reads of leaf
  [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md) that the
  radial count needs: the normal-form scheme and its integrality below the cutoff (NF), the order
  rules and rotation frequency bound (OR), the vanishing of the one b > 0 row (ID), the arc being
  algebraic over a number field with i (AR), and `w = Y.V = 0` identically on the apsidal arc (W0).
  I **read** the underlying note passages (74, 124 section 4, 126, 129 section 3, 187 section 2)
  except note 74, which I read only through the radial leaf. Nothing here makes them stronger.

Sources. Notes 122, 124, 126, 129, 181, 187 and 177 section 1: **read**. Leaf
`r2-g6b-sigma-symmetric-set-classification` (sections 1 to 7): **read**. Leaves
r3-k5-tie-reality-parity-principle, r3-k5-tie-single-convention-derivation and
r3-k5-tie-radial-scalar-frobenius-join: **read** (md), and the programs of the first and third:
**read and run**. Notes 127, 128, 130, 177 (beyond section 1), 186, 89, 95, 100, 101, 74: **not
read here**; nothing rests on them beyond the named joins. Notes 122, 124, 126, 129, 181, 187 are
themselves hand proposals of this repository.

## 4. Lemma R: the clock J_N is T-even and O(3)-invariant (hand proof)

The program checks the three algebraic steps; the induction is by hand.

1. **delta exchanges the parities.** `G0 o T = G0` (join T), so
   `(delta F) o T = {F, G0} o T = -{F o T, G0} = -delta(F o T)`.
2. **The split keeps M even and chi odd.** Start M = F even, chi = 0. If M is even then delta M is
   odd, so `X = delta M/(lambda k^2)` is odd, `chi <- chi - X` stays odd, and `M <- M + delta X`
   (delta X even) stays even. On nonzero frequencies `delta^{-1}` maps even to odd. By induction
   this holds through the loop of note 122 section 2.
3. **A generator odd in chi commutes with T.** If chi is odd then
   `{F, chi} o T = -{F o T, chi o T} = {F o T, chi}`, so `L(F) = {F, chi}` commutes with `o T`;
   so does `exp(L)`, and so do `T_comp` and its inverse.
4. **The preliminary step of note 124 section 1** is `exp(L_chi0)` with `chi0 = D tau(B)`. D = q.u
   is odd and tau(B) is even (B is quadratic in z), so chi0 is odd and step 3 applies. Note 124
   shows the result is the same J.
5. **G1 is even (join T).** So `T_comp G1 = G0 + Z` is even, Z is even, and `J = lambda T_comp^{-1}
   Z/(f m)` is even. The high orders of note 126 run the same steps: `(1 - M)H` is even, `{Z, chi}`
   is even when Z is even and chi odd, so `delta^{-1}` of it is odd; `s` is T-invariant. Every
   order `J_N` is even.
6. **O(3)-invariance** goes the same way, with "commutes with g" in place of "anticommutes", since
   g is symplectic and G1, G0 are invariant.

A check, not a proof: the leading term `s^2 (A/m)(z^2/2 - K)` is even (`leading_term...`), and so
are the four residues of note 126 (3) (`note126_pairs_...`).

## 5. The finite Kepler-frequency decomposition (join K)

By join K the bounded-degree polynomials decompose into frequency eigenspaces of `delta`, with
integer frequencies, finitely many of them per degree; the split `F = sum_w F_w` with
`delta F_w = i w F_w` is unique. The generators `g_sigma = (X - sigma i P)/2`, `h_sigma = ((r - A)
- sigma i D)/2` carry frequency sigma (the program checks `delta g_sigma = i sigma g_sigma` from
`delta q = P`, `delta P = C - q`, `delta C = 0`). T acts on the monomial `g_+^a g_-^b h_+^c h_-^d`
by swapping the signs, and flips its frequency (the program checks the integer identity on a window
of exponents, and that `delta(F o T) = -(delta F) o T`).

## 6. Theorem A, and the swap on arcs

**Theorem A.** Let F be T-even and O(3)-invariant, `F = sum_w F_w` its frequency split. Then for
every w and every state x,

    F_{-w}(x) = F_w(T x),        F_w(g x) = F_w(x)   for g in O(3).        (A)

*Proof.* By step 1 of Lemma R, `delta(F_w o T) = -(delta F_w) o T = -i w (F_w o T)`, so `F_w o T`
has frequency -w. Since `F = F o T = sum_w F_w o T` and the split is unique, comparing the
frequency -w parts gives `F_{-w} = F_w o T`. The O(3) part is the same comparison with g in place
of T. QED

**Reality.** If F has real coefficients then delta is a real operator, so `conj F_w(x) = F_{-w}(x)`
for real x. This is the task hypothesis `term_- = conj term_+`, now derived from the split.

**Corollary B (real symmetric launch).** Let x0 be real with (S) of the Sigma leaf, so `T x0 = g x0`
for some g in O(3) (Sigma leaf Theorem 1). Apply (A) to `F = J_N` at w = p:

    J_{N,-p}(x0) = J_{N,p}(T x0) = J_{N,p}(g x0) = J_{N,p}(x0).

With reality, `J_{N,p}(x0)` is real and the sigma-pair sums to `2 J_{N,p}(x0)`. Doubling, for every
N and every frequency. A pair can cancel at a symmetric point only if the quantity is T-odd; the
clock J is not (Lemma R).

**Corollary C (arcs in the symmetric set).** Let x(t) be a real or complex algebraic arc on which
(S) holds identically (join K2), with nondegenerate span at t = 0. Then as series in t,
`J_{N,-p}(x(t)) = J_{N,p}(x(t))`. Indeed (S) says the lists (q, u, Y, V) and (q, -u, Y, -V) have
equal Gram matrices; by Witt (join W) there is `g(t)` in O(3, C) with `T x(t) = g(t) x(t)`; and
`J_{N,p}` is O(3, R)-invariant, hence O(3, C)-invariant (Zariski density, join W). Then (A) gives
the identity at each small t, and the series agree.

The program checks the finite part of the Witt reduction: the Gram equality of the two lists is
equivalent to the four orthogonality conditions (S) (`gram_equality_...`), and the mirror
`gamma = diag(1, -1, 1)` (respectively `diag(1, -1, -1)`) sends `g_sigma` to `g_{-sigma}`
(`the_mirror_...`). Witt's theorem itself and Zariski density are quoted (join W).

**The planar corner n = l = 0.** The lean proof of Corollary C uses Witt's nondegeneracy
hypothesis. At n = l = 0 the span is two-dimensional (the outer vectors lie in the binary plane),
so uniqueness of g fails and the complex Witt step needs care. The **doubling** conclusion is
unaffected: Corollary B is a real statement and holds with `g` an element of O(2) extended to O(3).
The **complex-arc** form of Corollary C is what the corner obstructs; I record it as open for the
corner and note that note 187's hypotheses (fixed positive lower bounds on |nl| and |n^2 - l^2|)
exclude the corner, and the r2 Sigma leaf handles it separately by A = C and the order-six pole
`8 A (n^2 - l^2)`. No result here rests on the corner.

## 7. The radial row (hand proof, with the program for the algebra)

The radial row is the function `B_0^m(1/R)` with m = j + 1, `B_0 = V.d_Y - K Y/R^3 . d_V` the
generator of the outer Kepler flow (so `B_0 = D`, the outer time derivative, with no sign
ambiguity). It carries no sigma; the only sigma dependence is the coefficient.

**Parity (point 3, first half).** On u = 1/R, h = Y.V, v = V.V the derivation acts by
`D u = -h u^3`, `D h = v - K u`, `D v = -2 K h u^3`. Each rule flips the h-parity, so every
monomial of `D^m(1/R)` has h-degree `== m mod 2`. Hence on the apsidal arc, where `h = Y.V = 0`
identically (join W0), `D^m(1/R) = 0` for m odd and is nonzero for m even. The program checks the
parity for m <= 12 and the identities `D^2(1/R) = 3w^2 - K`, `D^3(1/R) = 5w(2K - 3w^2)` of note 129.

**The recurrence (point 3, second half).** The normal-form recurrence of notes 126 and 129 is
`chi = delta^{-1}((1 - M)H + {Z, chi})`. On `e^{i sigma p theta}` the operator delta multiplies by
`i sigma p`; a bracket with f B acts by `-f B_0`; and the last bracket contributes `-{Z, chi}/f`.
Solving by induction gives, for the row with j + 1 brackets,

    residue = -(bracket sign)^{j+1} f^j (delta sign . i sigma p)^{-(j+1)} B_0^{j+1} H,

so there are **j + 1 divisions by (i sigma p) and j + 1 flow derivatives**: n = k = j + 1. The
program verifies this closed form over Gaussian rationals for both sign conventions of delta and of
the bracket, both sigma, j = 0 to 5, and two choices of H. This proves the count J3 of leaf
r3-k5-tie-single-convention-derivation for the radial row, and refutes the naive "integral of a
force" count n = k + 1 (which would give the odd net count N = 1 and cancel).

**Sign and the signed-time expression (point 3, third part).** With `h_sigma = (e.g_sigma)^p` and
`G_sigma = Y.g_sigma`, the radial residue is, up to a unit common to both columns,

    -c (M_p/p) i^m [h_+ + (-1)^m h_-] D^m(1/R).

For m odd this is 0 (parity). For m even it is `-c (M_p/p) i^m (h_+ + h_-) D^m(1/R)`. In signed
time, `d^j/dT^j f(sigma T) = sigma^j f^{(j+1)}(sigma T)`; the scalar of `f'(sigma T)` in column
sigma is `c_sigma = -c (M_p/p) i sigma h_sigma`. At an apsis f is even, so `f'(sigma T) =
sigma f'(T)`, and

    c_+ f'(T) + c_- f'(-T) = (c_+ - c_-) f'(T),   c_+ - c_- = -i c (M_p/p)(h_+ + h_-)
                            = -i c (M_p/p) e_1(t^p).

The last step is Frobenius: reduction is a ring map, so the reduction of `(e.g_sigma)^p` is the
p-th power of the reduction of `e.g_sigma`, and in F_p[[t]] `h(t)^p = h(t^p)`; since
`g_+ + g_- = (1, 0, 0)`, `h_+ + h_- = e_1(t^p)`. The program checks the signed-time identity and
the projection identity in F_p, and Frobenius `h(t)^p = h(t^p)`.

## 8. The optional-column dichotomy, and rows one and two (point 4)

Let `kappa_p = -c (M_p/p)` in F_p and `N_1 = e_1(0)`. The radial scalar `kappa_p e_1(t^p)` has
terms only at t-degrees 0, p, 2p, ... . Exactly one of two cases holds.

* (a) `kappa_p N_1 != 0`. Then there is a term at t-degree 0, i.e. difference exactly 5.
* (b) `kappa_p N_1 = 0`. Then there is no term below t^p, i.e. none below difference `5 + p/l`,
  which exceeds 6 for p > l.

So the radial column is **present at difference 5 or absent through (5, 6]**; it is optional. Two
further cases make it optional for reasons independent of the launch:

* **N1 = 0** (note 187). If `N_1 = 0` exactly, case (b) holds at every prime: the scalar starts at
  `t^{p . ord e_1}` or is zero. This is the `N1 = 0` case of note 187 (order-six audit) and is
  consistent with it: no radial term is first in (5, 6].
* **Wieferich primes.** `kappa_p = 0` iff `q(a_1) = q(a_2) mod p`, i.e. p is Wieferich to base
  `a_1/a_2`. Then case (b) holds at that prime. This is per prime; the round-2 claim "`c_+ - c_-`
  nonzero at all large primes" is **false** and is replaced by this dichotomy. The program checks
  that `M_p/p = 0 mod p` iff p is Wieferich to the base, and finds the named cases 1093 and 3511.

**Rows one and two on Sigma.** The program's `time_reversal_doubling_on_sigma` combines Lemma R
and Theorem A: J_N is T-even, so its frequency-p and frequency-(-p) parts are equal and real at a
real symmetric launch and as series on an arc in the symmetric set. Rows one and two of note 181
(the functions `R^2/G_sigma^3` and `B_0(R/G_sigma)`) therefore double with scalar 2 and never 0.
The per-row splitting uses join I; without it the total of all rows at each degree still doubles,
which is what the single-quadratic pole comparison of the r2 Sigma leaf and of
[r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) uses.

**Why the radial row is not a counterexample.** The radial real-time function is even/odd by parity
(it has no sigma), so its two signed columns are equal as functions and the "difference" `c_+ - c_-`
is the Frobenius series, not a genuine nonzero even column that cancels. On Sigma the even rows
double and the odd rows vanish identically. The set where the radial row truly "cancels" is the
antisymmetric phase `{nl = 0, N1 = 0}` of the r2 Sigma leaf section 7, which is **not** a symmetry
of the flow (`T x != g x`); it lies in U_a of note 187, outside Sigma and outside note 187's
hypotheses. So radial "cancellation" is exactly the optional-column dichotomy.

## 9. The two indications, their inputs, and the consequences of both refutations

The two independent structural indications of doubling are now inputs, not assumptions.

* **Reality/parity.** Lemma R (J_N T-even, O(3)-invariant) is proved from the Hamiltonian and the
  homological split; Theorem A then forces the pair to double. This removes the earlier reliance on
  the join K1 (the sigma-parity of the row constants): T-evenness **forces** that parity.
* **Single convention.** The r3 leaf r3-k5-tie-single-convention-derivation reduces the tie to the
  count `n = k` (its J3) with an even scalar `q`. Section 7 proves that count for the radial row
  from the recurrence; and Corollary D of r3-k5-tie-reality-parity-principle recovers it per row
  given join I. The two routes agree.

Consequences of the two refutations.

1. **Refutation of `r = (-1)^m` with `e = m`.** That reading (the round-2 first attempt) gives
   `c = -1` at odd m, i.e. a T-odd residue. A T-even clock cannot have a nonzero such row, so the
   reading is refuted and `r = kappa_-/kappa_+ = (-1)^(e+m)` is forced; for `e = m` this is `r = 1`,
   that is `kappa_- = kappa_+` (K1). The program shows `dropping_the_sigma_of_the_division_factor_...`
   gives the imaginary residue `-i a` for j = 2, which reality forbids.
2. **Refutation of the count `n = k + 1`.** The first-principles "integral of a force" count would
   give `N = n - k = 1` and cancel the rows. Section 7 proves `n = k = j + 1` from the recurrence,
   so the naive count is refuted and the rows double. This is the same count the single-convention
   leaf called its one read join J3; here it is derived for the radial row.
3. **Refutation of "`c_+ - c_-` nonzero at all large primes".** Replaced by the per-prime
   dichotomy of section 8 (Wieferich, N1 = 0). The radial column is optional.

## 10. What is proved, and what is not

**Proved by hand** (with the program for the polynomial and integer steps):

* Lemma R: J_N real, O(3)-invariant, T-even (sections 4, 5).
* Theorem A, Corollary B: the frequency parts are equal and real at a real symmetric launch
  (section 6).
* The radial parity, the recurrence count n = k = j + 1, the signed-time expression
  `c_+ - c_- = -i c (M_p/p) e_1(t^p)`, and the optional-column dichotomy (sections 7, 8).
* The two refutations of section 9 and their consequences.

**Proved given the named joins** (section 3): Corollary C on complex arcs (needs W, K2); the
per-row form (needs I); the radial row count at order N - 1 (needs NF, OR, ID; and AR, W0 for the
arc).

**Not proved, and not claimed.**

* Strict closure. The joins T, K, Id, W, K2, I, NF, OR, ID, AR, W0 are reads or quotations; none is
  re-derived against an outside source here. In particular Witt's theorem and Zariski density are
  quoted, and the normal-form integrality is read.
* The complex-arc form of Corollary C at the planar corner n = l = 0 (section 6).
* That the doubled number is nonzero: that is the pole comparison
  ([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)) and the "nonzero
  multiplier" of note 181, which G6b needs anyway.
* The `1/|nl|` descent, U_a, U_b order ten, U_c, exact spin tracking and the distance floor: still
  open for D.

**Result for the lemma as posed.** Doubling holds for rows one, two and the radial row, with the
radial row optional (present at difference 5 or absent below 6). The tie sign is settled on Sigma
given T, K, Id, K2 (and W for arcs); the per-row form additionally needs I; the zero/nonzero
determination is the pole comparison, not the sign.

## 11. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-reversible-sign-radial.chem.py` prints

    h4-k5-tie-reversible-sign-radial.chem.py: not finished (33 theorems; resting 15 on sorry,
    6 on assumptions)

`uv run chemlean --sorries` on the same file lists exactly eleven: T
(`reversibility_is_textbook_and_read`), K (`kepler_frequency_decomposition`), Id
(`sigma_term_is_the_frequency_sigma_p_part`), W (`witt_and_zariski_density_for_complex_arcs`), K2
(`descent_imposes_the_gram_symmetry_as_an_identity`), I (`per_row_split_needs_row_independence`),
NF, OR, ID, AR, W0. The "6 on assumptions" are the two-path `given(s*s = 1)` and symmetric-point
blocks of the doubling checks, as in the r3 reality-parity leaf. I ran the program and `--sorries`
on this file only; I did not run the test suite, ruff, or `--sorries` on `general_theorem.chem.py`,
as the task instructs. A float run is evidence only and is not used.

## 12. Files

Wrote only `three_bodies/leaves/h4-k5-tie-reversible-sign-radial.md` and
`three_bodies/leaves/h4-k5-tie-reversible-sign-radial.chem.py`. No round-1/2/3 leaf, note, the
main checkout, or chemlean was touched.
