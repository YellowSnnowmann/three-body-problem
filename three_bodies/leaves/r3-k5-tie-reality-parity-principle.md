# r3-k5: a reality and parity principle for the tie on Sigma

Leaf `r3-k5-tie-reality-parity-principle` (serves G6b tie sign on Sigma; kind new-math).
Program: [r3-k5-tie-reality-parity-principle.chem.py](r3-k5-tie-reality-parity-principle.chem.py).
This is the second attempt. It replaces the first, which reduced the lemma to the join K1.

**Status: proved-conditional, with the statement corrected.**

* The missing idea is to use time reversal T **alone, at every state**, not
  only the mirror tau = T o gamma at symmetric states. The clock J is T-even
  (Lemma R, a hand proof). So its Kepler frequency parts obey
  `J_{-w} = J_w o T` everywhere (Theorem A). At a symmetric launch this gives
  `term_- = term_+`. Reality gives `term_- = conj term_+`. So term_+ is real
  and the tie **doubles**: the sum is `2 term_+`.
* This holds for the whole sigma-pair at once. It uses no counts e, m, r and
  no reading of how sigma enters the multipliers. **K1 is not needed** for the
  tie sign.
* The parity is not "computed from m and the mode". It is the time-reversal
  parity q_J of the quantity whose coefficient is taken. q_J = +1 for the
  clock J, so eps = +1 for every row. In the language of the first attempt,
  `eps = r (-1)^(e+m)`, and T-evenness **forces** this product to be +1. The
  m and mode factors are cancelled by r. For e = m this gives r = +1, which is
  K1 itself, now derived (Corollary D, per row, which also needs join I).
* Verdict: rows one, two and radial all **double**. None cancels.

What stays open is not about the sign. Whether the doubled number is nonzero
is the pole comparison of the Sigma leaf sec 6, and is not touched here.

The program has 9 theorems and one named sorry (join I, used only for the
per-row form). `uv run chemlean` on it: "not finished (9 theorems; resting
1 on sorry, 6 on assumptions)". `--sorries` lists only I. A negative control
(scratch, not committed) checked that the prover rejects the j = 2 reality
claim without the symmetric-point conditions.

## Joins by reading, and sources

Joins that no program checks:

* **T (reversibility, textbook and read).** `T: (q, u, r, Y, V) -> (q, -u, r,
  Y, -V)` is an antisymplectic linear involution: `{F o T, H o T} = -{F, H} o T`.
  The regularised Hamiltonian `G1 = G0 + f r B + r U` of note 122 sec 2 is
  T-even and O(3)-invariant: each term is a polynomial in r, A, z^2, e.q, q^2
  and dot products. O(3) acts linearly and symplectically and commutes with T.
  The bracket facts are textbook. The form of G1 is read in note 122 sec 2.
* **K (the Kepler operator, read).** `delta = {., G0}` acts on the polynomials of
  each bounded degree as a diagonalisable operator with eigenvalues `i k`, for
  integer k. The eigenspace of k is "frequency k". Read in note 122 sec 2
  ("no frequencies above the degree", and the split step `X = delta M/(lambda k^2)`)
  and in note 126 sec 1 (`M`, `delta^-1` on nonzero frequencies). The
  generators g_sigma and h_sigma have frequency sigma (checked by
  `kepler_generators_have_frequency_one` in eccentric-anomaly form, with the
  normalisation lambda = 1 of note 124 taken from there).
* **Id (which part is the sigma-term, read).** In note 126 (3) and in the table
  of note 181 sec 2, the sigma-term is the frequency `sigma p` part of `p^j J`.
  The other frequencies give no denominator p, so they vanish in the residue.
  Read in note 126 sec 1: "all frequencies here have absolute value <= p+6 <
  2p. Only +-p need be followed". The weights agree with the displayed rows:
  `h^3 G^p G^-3`, `h G^p G^-1`, `G^p` (and `h^(p-1) g` in note 126) all have
  degree p in the sigma generators.
* **W (complex arcs only, textbook, quoted).** Witt's theorem: two lists of
  vectors in C^3 with equal Gram matrices and a nondegenerate span differ by an
  element of O(3, C). Also: a polynomial invariant under O(3, R) is invariant
  under O(3, C) (Zariski density, textbook). Only Corollary C uses these.
* **K2 (read, from the Sigma leaf).** The descent can impose the symmetry
  equations (S) as identities on the arc.
* **I (per-row form only; the one sorry).** The row functions of note 181
  sec 2, for both signs, are linearly independent as functions on states.
  Read from note 181 sec 5 ("the three functions are independent") and the
  frequency split; not re-derived.

Sources:

* Sigma leaf `r2-g6b-sigma-symmetric-set-classification.md`, sections 1 to 7:
  **read**. Its Theorem 1 (symmetric states, x(-t) = gamma x(t)) is used.
* Note 187 sec 2 (even radius, the two reflected quadratics): **read** in the
  first attempt; used here only through the Sigma leaf.
* Note 181 secs 2 and 5: **read**. Note 126 secs 1 and 2: **read** (formula (3)
  and the bracket count). Note 124 sec 1 head and note 122 sec 2 (the
  construction of J): **read**.
* Note 127 secs 3, 4 (the row sums): **only quoted** through note 181. Nothing
  here rests on them. That is the point of this attempt.
* Leaf `r3-k5-tie-pole-comparison-on-G-eq-F.md`: not used.
* Antisymplectic time reversal, Fourier and eigenspace splitting, Witt's
  theorem: textbook. Witt's theorem is quoted, not proved.

## 1. Why the first attempt was stuck, and the missing idea

The first attempt used the mirror tau only at a symmetric launch x0. There
tau fixes x0. So tau-invariance of J says nothing new about J(x0). All it gives
is a relation between the two signed terms, `N_- = eps N_+`, with an unknown
sign eps = r (-1)^(e+m). A row with eps = -1 is odd and would just vanish.
Nothing at x0 tells the two cases apart.

The missing idea is to apply time reversal T at **general** states x, where
`T x != x`. T swaps the two Kepler frequencies (it runs the inner phase
backwards). So T maps the + term at x to the - term at Tx. If J is T-even,
this fixes the ratio of the two terms, at every state. At a symmetric launch,
`T x0 = g x0` with g in O(3), and O(3)-invariance then compares the two terms
at the same point. The ratio is the T-parity of J, and nothing else.

## 2. Lemma R: the clock J is T-even and O(3)-invariant (hand proof)

J is built in note 122 sec 2: split each order with `X = delta M/(lambda k^2)`,
`chi <- chi - X`, `M <- M + delta X`; transform by `exp({., s^j chi})`; at the
end `T_comp G1 = G0 + Z` with `delta Z = 0`, and `J = lambda T_comp^-1 Z/(f m)`.
(T_comp is the composite transform. I write it so to keep it apart from T.)
Note 126 sec 1 adds the high orders with `chi = delta^-1((1 - M) H + {Z, chi})`.

Call F **even** if `F o T = F` and **odd** if `F o T = -F`.

1. delta maps even to odd and odd to even. Indeed G0 o T = G0 (join T), so
   `(delta F) o T = {F, G0} o T = -{F o T, G0} = -delta(F o T)`.
2. The split keeps M even and makes chi odd. Start with M = F even, chi = 0.
   If M is even then delta M is odd, so X is odd, chi stays odd, and delta X
   is even, so M stays even. By induction this holds through the loop.
   delta^-1 on nonzero frequencies also maps even to odd, by step 1 applied to
   the inverse.
3. If chi is odd, `L(F) = {F, chi}` commutes with T: `{F, chi} o T =
   -{F o T, chi o T} = {F o T, chi}`. So `exp(L)` commutes with `o T`, and so does
   the composite T_comp and its inverse.
4. The preliminary transformation of note 124 sec 1 is `exp(L_chi0)` with
   `chi0 = D tau(B)`. D = q.u is odd and tau(B) is even (B is quadratic in
   z), so chi0 is odd and step 3 applies. (The first draft of this proof did
   not name this step. Added in review; note 124 sec 1 read.) Note 124 shows
   the result is the same J.
5. G1 is even (join T). So `T_comp G1 = G0 + Z` is even, Z is even, and
   `J = lambda T_comp^-1 Z/(f m)` is even. The same steps run for the high
   orders of note 126: `(1 - M) H` is even, `{Z, chi}` is even when Z is even
   and chi odd, so delta^-1 of it is odd. s is T-invariant (it is a power of
   1/R), so every order J_N is even.
6. O(3)-invariance goes the same way, with "commutes with g" in place of
   "anticommutes", since g is symplectic and G1, G0 are invariant.

A check, not a proof: the leading term `s^2 (A/m)(z^2/2 - K)` is even, and so
are the four residues of note 126 (3) (section 5).

## 3. Theorem A: time reversal swaps the frequencies (hand proof)

Let F be a polynomial that is T-even and O(3)-invariant. Write `F = sum_w F_w`
with `delta F_w = i w F_w` (join K). Then for every w and every state x:

    F_{-w}(x) = F_w(T x),        F_w(g x) = F_w(x)  for g in O(3).      (A)

*Proof.* By step 1 of Lemma R, `delta(F_w o T) = -(delta F_w) o T = -i w (F_w o T)`.
So `F_w o T` lies in frequency -w. Now `F = F o T = sum_w F_w o T`, and the
frequency split is unique. Comparing the parts at frequency -w gives
`F_{-w} = F_w o T`. For g in O(3), g commutes with delta and F o g = F, so the
same comparison gives `F_w o g = F_w`. QED

**Reality.** If F has real coefficients then delta is a real operator, so
`conj(F_w(x)) = F_{-w}(x)` for real x. Here this is the task's hypothesis
`term_- = conj term_+`, now derived from the frequency split.

**Corollary B (a real symmetric launch).** Let x0 be real with (S) of the
Sigma leaf, so `T x0 = g x0` for some g in O(3) (Sigma leaf Theorem 1). Apply
(A) to `F = J_N`, any order N, at `w = p`:

    J_{N,-p}(x0) = J_{N,p}(T x0) = J_{N,p}(g x0) = J_{N,p}(x0).

With reality, J_{N,p}(x0) = conj J_{N,p}(x0). So `J_{N,p}(x0)` is **real**, and
the sigma-pair sums to `2 J_{N,p}(x0)` (`even_quantity_doubles`). This holds for
every N, every frequency, and every derivative count. The only way a pair can
cancel at a symmetric point is for the quantity to be T-odd
(`odd_quantity_cancels`). The clock J is not.

**Corollary C (an arc in the symmetric set).** Let x(t) be an algebraic arc on
which (S) holds identically (join K2), whose constant point x(0) is a real
launch whose vectors (q, u, Y, V) span R^3. (This is needed for the Gram
kernel to equal the linear relations at nearby complex t. On the corrected
Sigma of the Sigma leaf sec 4 it holds: Sigma_l needs n != 0, Sigma_n needs
l != 0, both in the hypotheses of note 186 (2). The planar corner n = l = 0 is
not covered for complex arcs.) Then for every N, as series in t,

    J_{N,-p}(x(t)) = J_{N,p}(x(t)).

*Proof.* (S) says that the lists (r, rdot, Y, V) and (r, -rdot, Y, -V) have
equal Gram matrices. Near t = 0 their span is nondegenerate, since it is at
t = 0. By Witt (join W) there is `g(t)` in O(3, C) with `T x(t) = g(t) x(t)`.
J_{N,p} is O(3, R)-invariant, hence O(3, C)-invariant (join W). So (A) gives
the identity at each small t. The series converge, so they agree. QED

For a real arc, Theorem 1 of the Sigma leaf replaces Witt.

## 4. The tie on Sigma, for rows one, two and radial

By join Id, the residue that the descent reads is

    p^j J at degree b N_j + mu  ==  (frequency p part) + (frequency -p part),

modulo p, and the sigma-term is the frequency `sigma p` part. On an arc in Sigma,
Corollary C makes the two parts equal **as series**. So at every degree, and in
particular at the degrees of all three rows, the minus column equals the plus
column. The residue is twice the plus column. Rows one, two and radial all
**double**.

This is the merging that the Sigma leaf's pole comparison needs, with scalar 2
and never 0. It needs no reading of note 127 and no sign convention.

**Corollary D (per row; K1 recovered).** Suppose in addition (join I) that the
row functions for both signs are independent. Write the row's sigma-term, as
in the first attempt, as `kappa_sigma (sigma i)^(-e) Psi_sigma^(m)` with
real-time derivatives B0. Under T: g_sigma and h_sigma go to g_{-sigma} and
h_{-sigma}, and `(B0 F) o T = -B0(F o T)` (one line: `V -> -V` flips both terms of
`B0 = V.d_Y - K Y/R^3 . d_V`). So `term_sigma(T x) = c_sigma term_{-sigma}(x)` with

    c_sigma = (kappa_sigma / kappa_{-sigma}) (-1)^(e+m).

Theorem A and join I give `(c_+ - 1) term_- = 0` row by row, so c_+ = c_- = 1
(`time_reversal_forces_unit_ratio`). Hence `r = kappa_-/kappa_+ = (-1)^(e+m)` for
every row with a nonzero multiplier (`counts_are_then_forced`). With the counts
that note 181 sec 2 states in plain words, e = m (the removed factor i^-j and
"time replaced by sigma times time"), this is `kappa_- = kappa_+`. That is K1.
So K1 is a theorem, given join I.

The reading of the first attempt, `r = (-1)^m` with e = m, gives c = -1 at odd
m. A T-even J cannot have such a row unless the row is zero. So that reading is
refuted, and not by a choice of convention. Dropping the sigma of the division
factor also breaks reality: for j = 2 it would give the imaginary residue `-i a`
(`dropping_the_sigma_breaks_reality`).

## 5. A check on the one formula that is written out

Note 126 (3) gives the residue at order N_j as a constant times

    sum_sigma h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j,   v_j = B0^j V,

and note 126 sec 2 reads the sums as `X.v_1, -P.v_2, -X.v_3, P.v_4`, with
`g_sigma = (X - sigma i P)/2`, X = q - C, P = r u. Here e = j - 1 and m = j + 1,
so e + m is even, as Corollary D requires. The program checks, for j = 1..4:

* `note126_residue_is_time_reversal_even`: `term_sigma(T x) = term_{-sigma}(x)`
  as polynomials, at every state. This is Theorem A for this formula.
* `note126_pairs_are_equal_and_real_at_a_symmetric_point`: at a launch on
  Sigma, gamma fixes X, negates P and gives `gamma v_j = (-1)^(j+1) v_j`. Then
  `term_+ = term_-`, and both are real.

The factor `h_sigma^(p-1)` is the same for both signs on Sigma (D = 0), and is
1 after reduction (note 126 sec 2). These checks confirm the principle where
the sigma-structure is explicit. They do not replace Lemma R.

## 6. The task statement, corrected

The task asked for `eps(m, row)` computed "from m and the parity of the Fourier
mode alone", with S = 2 Re term_+ or 2 i Im term_+.

* With `term_- = conj term_+` the sum is always `2 Re term_+`. The "2 i Im" case
  is the cancelling case, and it is the number 0.
* The parity is **not** a function of m and the mode. The right statement:

> **Theorem (reality-parity principle).** Let Q be a real polynomial on states,
> O(3)-invariant, with T-parity q_Q = +1 or -1, and let Q_{+-w} be its parts at
> Kepler frequency +-w. At every real symmetric launch x0,
> `Q_{-w}(x0) = q_Q Q_w(x0)` and `Q_{-w}(x0) = conj Q_w(x0)`. So the pair doubles,
> `Q_w(x0) + Q_{-w}(x0) = 2 Q_w(x0)` with Q_w(x0) real, if q_Q = +1. It cancels,
> with Q_w(x0) purely imaginary, if q_Q = -1. The same holds as series on arcs
> in the symmetric set (Corollary C).

  (For q_Q = -1 run Theorem A with `F o T = -F`; the same comparison gives
  `F_{-w} = -F_w o T`.)
* For the clock J, q_J = +1 (Lemma R). So the tie doubles for rows one, two and
  radial. "Doubles iff term_+ at the constant point is real" is true, and
  term_+ **is** real there. "Cancels iff purely imaginary" is true and never
  happens for J.
* In row data, `eps = r (-1)^(e+m)`. m and the mode sign enter through
  `(-1)^m` and `(sigma i)^(-e)`, but r adjusts to them. Their product is q_J.

The statement no longer depends on the join K1 of note 181. It depends on
Lemma R and the joins T, K, Id (and W for complex arcs).

## 7. What this changes in the Sigma leaf

1. **The tie sign is settled** on the symmetric set, given T, K, Id, K2 (and
   W). The status "gap" of the Sigma leaf's tie decision can rest on this leaf
   in place of K1.
2. **The "invariance check" of the Sigma leaf sec 6 is a theorem.** It said a
   row is invariant iff its constant is even in sigma. Theorem A says more:
   the constant is forced to have the parity that makes the row T-even.
3. **Its merging lemma holds**, in its own signed-time convention
   (`kappa_- = kappa_+`), by Corollary D, given join I. Without join I the
   merging still holds for the total of all rows at each degree (section 4),
   which is what its single-quadratic pole comparison uses.
4. **Its section 7** (the phase with N1 = 0, not a symmetry) is untouched.
   There `T x != g x` for every g, so Theorem A says nothing at that point.

## 8. What is proved, and what is not

Proved by hand (sections 2, 3), with the polynomial steps in chemlean:

* Lemma R: J is T-even and O(3)-invariant, from joins T and K and the
  construction in notes 122 and 126.
* Theorem A and Corollary B: at a real symmetric launch the two frequency
  parts of every order are equal and real.
* Corollary C: the same as series on arcs in the symmetric set (needs W for
  complex arcs).
* Section 4: the tie doubles for rows one, two and radial (needs Id).
* The check of note 126 (3) for j = 1..4 (section 5).

Proved given join I (the one sorry): Corollary D, the per-row ratio, and K1.

Not proved, and not claimed:

* That the doubled number is nonzero. That is the pole comparison and the
  "nonzero multiplier" of note 181, which G6b needs anyway.
* The joins themselves: T and K are textbook plus reading; Id and I are
  read from notes 126 and 181; W is a quoted textbook theorem.
* The full reduction modulo p. Corollary C is an identity of series over the
  algebraic numbers. Reduction keeps it, since both sides are reduced in the
  same way. The steps after the split (h^(p-1) = 1, evaluation of pth powers)
  act on both columns alike. This last remark is a hand join.

**Result for the lemma as posed.** The intended conclusion (one sign forced by
structure, the other by reality) is proved in a corrected form. The parity is
the T-parity of J, not a function of m and the mode. The verdict is doubling
for all three rows, independent of K1.
