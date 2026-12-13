# h4-k5-tie-total-doubles-no-row-independence

Leaf `h4-k5-tie-total-doubles-no-row-independence`, under node k5 (tie sign, note 187)
of [H-ROUND3.md](H-ROUND3.md). Kind: new-math. Program:
[h4-k5-tie-total-doubles-no-row-independence.chem.py](h4-k5-tie-total-doubles-no-row-independence.chem.py).

**Status: proved-conditional.** The hand proof of the total-doubles statement is complete
given the five reads of section 10 (ARC, ISO, OBJ, Id, `F = G`). They are reads of the
repository's own hand proposals, one imported definition, and one hypothesis that is open on a
named locus; no second agent has checked the whole argument. So **strict closure is not met**
and `strict_closed` is false. **Join I (row independence) is not used.** The program has one
theorem that lists the five reads; `--sorries` lists exactly those five. The per-row corollary
of section 8 does not use join I either: it uses the independence of the three *collapsed*
sign-free functions (note 181 section 5), on the read `Id`.

This is the second repair round as well as the second escalation pass. The repair round
corrects four defects an independent verdict found: the per-row claim (section 8, which was
backwards), the tilt/isotropic-span sentence (section 6, which asserted an implication it
did not argue), the description of what the program checks (section 8), and the `p^j` scaling
of T-parity and O(3)-invariance (section 4, Lemma S). It also adds the per-row coefficient
comparison to the program.

This pass goes beyond the first in six ways:

1. **The Sigma classification is not a premise.** The doubling needs only
   "(S) implies `T x = g x` for some orthogonal `g`", which is elementary over `R` and needs
   the nondegenerate-span hypothesis only over a complex arc. Which mirror or half turn `g`
   is (Sigma-leaf Theorems 2 and 3) is not used. The first pass listed the whole
   classification as a read; it is replaced here by the sharper **ISO**.
2. **T, K and the swap engine are imported proved theorems**, not reads, from
   [h4-k5-tie-frequency-swap](h4-k5-tie-frequency-swap.md) and
   [h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md).
3. **The per-row fork is settled, and the earlier obstruction withdrawn** (section 8). On
   Sigma the two frames tie because `Y.V = 0` is one of the Gram equations, so `G_+ = G_-`
   and the two signed row *functions* coincide. The first pass concluded that no row
   decomposition could be read off the total. That was backwards: after the collapse the
   sign-free functions are the three of note 181 section 5, which are *independent*, so the
   total identity `P = M` forces the per-row equality by coefficient comparison (on the read
   `Id`). Join I (independence of the two *signed* functions) is still not used; it fails on
   Sigma, and the collapse is exactly what lets the per-row upgrade go through. This is
   Corollary D of
   [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md) reached without
   join I.
4. **Refutation 2 is stated honestly** (section 9): the odd-net-count reading is consistent
   with the doubling identity only if the plus column vanishes; it cannot be refuted without
   the nonvanishing, which is the pole comparison. The first pass's unconditional "`N` is
   even" is withdrawn.
5. **The total form is exactly what note 187 sec 4 uses** (section 8): the single-quadratic
   comparison is an identity of the total, with the merging factor `2`; join I is off its
   critical path.
6. **The `p^j` scaling is explicit** (section 4, Lemma S): `p^j` is a nonzero rational
   constant, so multiplying by it preserves T-parity, O(3)-invariance and the frequency
   split. The `j`-dependence is no longer hidden inside the read `OBJ`.

## 1. The claim, exactly

Fix the clock `J`, the formal normal-form series of notes 122, 124, 126, T-even
(`J o T = J`) and O(3)-invariant (proved in
[h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md) and again in
[h4-k5-tie-frequency-swap](h4-k5-tie-frequency-swap.md), section 4). Write `J = sum_N J_N`
for its normal-form **order** (weight) decomposition; the order `N` part `J_N` has weight `N`
in `s = R^{-1/2}`. Let `p^j J` be the object of note 181 section 2, `N_j = 2p + 2 + 3j`, and
`D = b N_j + mu` the `t`-degree at which the descent reads its residue, `mu = min(3 nu, b + nu)`.
Here `p^j` is a nonzero rational constant (`p` prime, `j` an integer). Multiplication by a
nonzero constant commutes with the linear maps `T` and the O(3) action and with `delta`, so
`p^j J` is again T-even and O(3)-invariant, and its frequency split is `p^j` times that of
`J`. This is Lemma S in section 4; it is why the `j`-dependence is not a hidden read.

**Definition (the two signed columns).** Let `(p^j J) = sum_w (p^j J)_w` be the Kepler
frequency split, `delta = {., G0}`, `delta (p^j J)_w = i w (p^j J)_w`. The **plus column**
and **minus column** are

    P := (p^j J)_{+p},     M := (p^j J)_{-p},

viewed as functions of the state, hence as series in the arc parameter `t` on any arc
`x(t)` in Sigma. `P_D`, `M_D` are the coefficients of `t^D` in `P(x(t))`, `M(x(t))`.

**Theorem (total doubles, no row independence).** For every `j` and every arc `x(t)` in
Sigma (both branches; real, or complex with the nondegenerate-span hypothesis of section 6),
as series in `t`:

    M(x(t)) = P(x(t)),     hence     P(x(t)) + M(x(t)) = 2 P(x(t)).

At each fixed normal-form degree `D = b N_j + mu`, the coefficient of `t^D` in `P + M` is
twice the coefficient of `t^D` in `P`. This holds **without** assuming that the row functions
for the two signs are linearly independent (join I), **without** any count of divisions
(no join J3, no `n = k`), and **without** reading the note 127 row sums. On a real arc,
reality makes the common column real: `conj P = M = P`.

## 2. Objects, and the sources

Sigma is the symmetric set of
[r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md),
sections 4 to 7: `Sigma = Sigma_l u Sigma_n`, with
`Sigma_l = {Y.V = 0, l = 0, r.rdot = 0, N2 = 0}` and
`Sigma_n = {Y.V = 0, n = 0, r.rdot = 0, N2 = 0}`, under the tilt condition `n^2 + l^2 >= mu`
of note 186 (2). Its Theorem 1 says a state satisfies the four Gram equations

    (S)   r.rdot = 0,  Y.rdot = 0,  V.r = 0,  Y.V = 0

**iff** `T x = g x` for some `g` in O(3), and then `x(-t) = g^{-1} x(t)`. **I read this leaf,
sections 1 to 7.** Its Theorems 1 to 3 are proved there from the textbook joins J1 (Newton's
equations are O(3)-equivariant and time-reversal invariant, with local uniqueness) and J2
(equal Gram matrices on a spanning tuple give an element of O(3)).

Sources, with read / quoted status:

| Source | Status | Used for |
| --- | --- | --- |
| Sigma leaf, secs 1 to 7 | **read** | `(S) <=> T x = g x`; the `Y.V = 0` Gram equation; `G_+ = G_-`; the outer reflection and `D = -J` |
| note 187 secs 1 to 5 | **read** | the u-chart, the two quadratics, the single-quadratic comparison |
| note 181 secs 2 and 5 | **read** | the row table; the independence-by-pole-order argument |
| note 126 sec 1 | **read** | the frequency bound, "only `+-p` need be followed" |
| notes 122 sec 2, 124 sec 1 | **read** | the construction of `J`, the normalisation |
| note 127 secs 3, 4 | **only quoted** | the `h` powers; nothing here rests on them |
| Arnold-Kozlov-Neishtadt, Sanders-Verhulst-Murdock | **not read** | not used |

## 3. What is imported, and where it is proved

Three sibling leaves of this round supply facts the first attempt carried as reads. I read
them and ran their programs.

* **[h4-k5-tie-frequency-swap](h4-k5-tie-frequency-swap.md)** (status `proved`, no `sorry`;
  `chemlean` prints `ok (11 theorems; resting 5 on assumptions)`, `--sorries` lists nothing).
  It proves from the definitions: `T` is antisymplectic and `G0`-even (its Lemma 1); an
  O(3) rotation is symplectic and fixes `G0` (Lemma 2); `delta` flips T-parity and commutes
  with O(3) (Lemma 3); `delta` is diagonalisable on the clock algebra `A` with integer
  frequencies, so the frequency split exists and is unique (Lemmas 4 to 6); the clock
  coefficients lie in `A[[s]]` (Lemma 7, Corollary 8); and `J` is T-even and O(3)-invariant.
  Its **parts 1 to 3** are the swap engine: for a T-even, O(3)-invariant `F` with a unique
  frequency split,

      F_{-w}(x) = F_w(T x),      F_w(g x) = F_w(x)  (g in O(3)),      conj F_w(x) = F_{-w}(x)  (real x).

  This is the first attempt's joins T, O and K, discharged. No count `J3` and no row
  independence `I` appears.
* **[h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md)** (status
  `proved`, no `sorry`). The same T-evenness and O(3)-invariance of `J`, proved independently.
  I use the frequency-swap leaf and cite this one for agreement.
* **[h4-k5-tie-complex-arc-no-witt](h4-k5-tie-complex-arc-no-witt.md)** (status
  `proved-conditional`, no `sorry`). It replaces Witt and the Zariski-density quote by a rank
  computation. Theorem 1: `ker G_a = ker phi_a` iff the form is nondegenerate on the span.
  Corollary 5: equal Gram matrices plus a nondegenerate span give `g(t)` in `O(3,K)` with
  `T x(t) = g(t) x(t)`. Lemma 6 and Corollary 7: over a formally real field the form is
  anisotropic, so every subspace is nondegenerate and a **real** arc needs **no** spanning
  hypothesis at all. Its one hypothesis is nondegeneracy of the span for a **complex** arc;
  the complex isotropic locus `u, V` null is its open reduction R.

These are hand proofs in the repo, not second-agent checked, so they are **imported theorems**,
not closures. I use them and do not re-derive them here.

## 4. The order decomposition, and the degreewise reading

The clock is a formal series in `s = R^{-1/2}`. Write `J = sum_N J_N`, the order-`N`
coefficient of weight `N`, i.e. `s^N` times a polynomial in the generators.

**Lemma G.** `delta`, `T` and the O(3) action preserve the weight grading.

*Proof.* `delta = {., G0}` with `G0 = n(A - m)` inner (`A = r(u^2 + lambda)/2`, `r = |q|`),
so `{F, G0}` uses only inner derivatives of `F` and inner coefficients and leaves `s` fixed;
`T` fixes `Y` (so `R`, `s`); O(3) fixes `|Y|`. QED

**Lemma S (the `p^j` scale).** Multiplication by the nonzero constant `p^j` preserves
T-parity, O(3)-invariance and the frequency split.

*Proof.* `T` and the O(3) action are linear, so `(p^j J) o T = p^j (J o T) = p^j J` and
`(p^j J)(g x) = p^j J(g x) = p^j J(x)`. `delta` is linear too, so
`delta (p^j J_w) = p^j (i w J_w) = i w (p^j J_w)`. QED

Consequences. (i) `J` is T-even and O(3)-invariant (frequency-swap leaf, proved). Since `T`
and the O(3) action preserve the grading (Lemma G), comparing grades in `J o T = J` and
`J o g = J` gives `J_N o T = J_N` and `J_N o g = J_N` for each `N`: every order summand `J_N`
is itself T-even and O(3)-invariant. By Lemma S so is `p^j J_N`, and hence `F = p^j J` meets
the swap engine's hypotheses without a further read. The only imported item that remains is
the definition of `J` itself (`OBJ`). (ii) On an arc with
`s = t^b`, a weight-`N` element is a series in `t` starting at `t^{bN}`, and
the order decomposition is compatible with the frequency split,
`(p^j J)_w = sum_N p^j (J_N)_w` termwise, because `delta` preserves weight and the split is
the eigen-decomposition of `delta`. The theorem of section 5 is an equality of the **full**
series in `t`; the grading records how the same identity is read at the single degree
`D = b N_j + mu`.

## 5. The proof of the total doubling

**Step 1 (swap, imported).** Apply the swap engine to `F = p^j J`, T-even and O(3)-invariant
with a unique split. At `w = p`:

    (p^j J)_{-p}(x) = (p^j J)_p(T x),   i.e.   M(x) = P(T x),     for every state x.   (C)

(Summing the identity over the finitely many orders that contribute to a fixed `t`-degree
gives the full-frequency identity; by Lemma G the summands split.)

**Step 2 (isometry on Sigma).** Let `x(t)` be an arc in Sigma. At each point `(S)` holds, so
the tuples `(r, u, Y, V)` and `(r, -u, Y, -V)` have equal Gram matrices. Then there is
`g(t)` in O(3) with `T x(t) = g(t) x(t)`:

* **Real arcs.** For real vectors, an isometry of the span of the first tuple onto the second
  (well defined because the Gram matrices agree) extends to an orthogonal map of `R^3`: an
  orthonormal basis of the span is completed to an orthonormal basis of `R^3`. No spanning or
  nondegeneracy hypothesis is needed. This is the elementary form of the Sigma-leaf Theorem 1
  and the complex-arc leaf's Corollary 7.
* **Complex arcs.** By the complex-arc leaf's Corollary 5, equal Gram matrices plus a
  **nondegenerate span** give `g(t)` in `O(3, C)`. This is the one hypothesis carried on a
  complex arc; it is the read **ISO** of section 10 and is open on the isotropic-span locus.

**Step 3 (invariance).** Each frequency part `(p^j J)_{\pm p}` is O(3)-invariant, hence
invariant under `g(t)`. For a real arc `g(t)` is in `O(3, R)` and `F_w o g = F_w` is part 2 of
the frequency-swap leaf, read off the bracket table and the invariance of `G0, G1` as a
polynomial identity with rational coefficients. For a complex arc `g(t)` is in `O(3, C)` and
the same polynomial identity is extended from the real points `O(3, R)`, which are
Zariski-dense in `O(3, C)` (the standard read **W** of the reality-parity leaf). This
extension is used only on a complex arc and is part of the read **ISO**. In both cases
`P(g(t) x(t)) = P(x(t))`.

**Step 4 (conclusion).** Substituting in (C),

    M(x(t)) = P(T x(t)) = P(g(t) x(t)) = P(x(t)),

hence `P(x(t)) + M(x(t)) = 2 P(x(t))`. Taking the coefficient of `t^D`, `D = b N_j + mu`,
gives the total equals twice the plus column at that degree. This uses only the swap (C) and
O(3)-invariance, never join I, never a count of divisions, never the note 127 sums.

**Reality.** On a real arc, part 3 of the swap gives `conj P(x(t)) = M(x(t)) = P(x(t))`, so
`P(x(t))` is real and the total is `2 P(x(t))` with `P` real. This is the task's `M = conj P`,
now derived from the split, not assumed.

## 6. Both branches, and the degenerate launches

The proof uses only `T x(t) = g(t) x(t)` with `g(t)` in O(3) and O(3)-invariance. Both
`gamma_l = diag(1,-1,1)` and `gamma_n = diag(1,-1,-1)` lie in O(3) and both swap the signed
frame vectors (`gamma g_sigma = g_{-sigma}`, checked in the program), so O(3)-invariance
applies identically and no branch of Sigma is excluded. The doubling does not even need to
know **which** `g` is; any orthogonal `g` with `T x = g x` suffices, which is why the Sigma
classification is not a premise.

**Degenerate launches are not discarded.** The swap (C) is an identity of elements of the
clock algebra, valid at **every** state and every frequency; it does not involve the prime
`p`, the order `N`, or the multiplicity `N1`. So at any T-symmetric state the total doubles
pointwise; and on a **real** arc the elementary extension of Step 2 removes the spanning
hypothesis altogether, so the degenerate locus is covered there too. The launches
`U_a` (`nl -> 0`), `U_b` (`n^2 = l^2, N2 = 0`) and `U_c` (low-spin plunge) are **not all**
T-symmetric. On Sigma the tilt condition `n^2 + l^2 >= mu` of note 186 (2) holds, and this is
what defines the apsidal family's launch conditions; where these launches fail that condition
they lie outside Sigma and outside this leaf's scope. The tilt condition is a statement about
`k.N` and `k.P`; it says nothing by itself about the **complex isotropic span** (`u, V` null),
which is a different locus and stays open here (the complex-arc leaf's reduction R). This leaf
neither discards the degenerate launches nor claims the isotropic locus.

**The planar corner `n = l = 0`.** The four vectors need not span `R^3`; the corner-type arc
`r = Y = e1`, `u = V = (0, s, 0)` has a nondegenerate span `span{e1, e2}` and the reflection
`diag(1,-1,1)` carries the tuple to its reflection (the complex-arc leaf's
`nondegenerate_span_is_the_exact_hypothesis`). Real arcs need nothing at all. So the corner is
covered on a real arc and on any complex arc with a nondegenerate span; only the complex
isotropic locus stays open.

## 7. `N1 = 0`, Wieferich primes, and the radial column

The identity `M_D = P_D` is structural: it comes from time reversal and O(3)-invariance and is
independent of the radial scalar, of the launch component `N1`, and of the prime. This section
says exactly how far the radial row is, and is not, involved.

* **The radial row is not one of the two sigma-dressed rows.** The doubled columns `P_D` and
  `M_D` are the frequency `+p` and `-p` parts of `p^j J`. The two rows of note 181 sec 2 with
  nonzero multiplier are the `sigma`-dressed functions `R^2/G_sigma^3` and `B_0(R/G_sigma)`;
  these are the rows whose two `sigma` columns the total-doubles theorem ties. The third row
  `B_0(1/R)` carries no `sigma` (it is a single outer function of `1/R`): in note 187 sec 2 its
  two signed-time contributions are the two signs of the signed-time derivative and combine
  into one function `a d(1/R)/(R du)` whose scalar `c_3 = c_+ - c_-` is a **difference**, not a
  doubled plus (**read** in note 187 sec 2 and in
  [r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md): on the
  apsidal arc `c_+ - c_- = -i c (M_p/p) e_1(t^p)`). The theorem makes no claim about `c_3`;
  the single-quadratic comparison of note 187 sec 4 carries it as the merged scalar `c_3` of
  `f_3` (section 8), and the peeling of rows one and two does not need its value. This is why
  the total form is what sec 4 uses: the factor `2` is the structural doubling of rows one and
  two, and the radial row enters as one merged scalar whatever its sign.
* **`N1 = 0`.** With `N1 = 0` the radial scalar vanishes at every prime (r3-k5 order-six audit;
  **read**). Nothing in sections 4 and 5 uses `N1`; the doubling of rows one and two is
  structural on the whole of Sigma, and the leading cubic pole `f1 = R^2/G^3` (row one, nonzero
  multiplier by note 181) still forces `c1 = 0` and then `c2 = 0`.
* **Wieferich primes.** At a Wieferich prime the radial scalar vanishes (per-prime dichotomy;
  **read** in [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)).
  Again only the radial row is affected; the doubling of rows one and two and the peeling of
  `f1` are unchanged.

## 8. The per-row fork: the total is what note 187 sec 4 uses

Note 187 sec 2 writes the two quadratics in the u-chart as

    G = A(1-u^2) + 2 J u,        F = C(1-u^2) - 2 D u,

with `A = N.g_+`, `C = N.g_-`, `J = P.g_+`, `D = P.g_-`.

**On Sigma the two quadratics coincide.** The frames tie: `G_sigma = Y.g_sigma` and
`g_sigma = (X - sigma i P)/2` with `P = V/|V|` the outer velocity direction, so
`G_+ - G_- = -i (Y.P)`, and `Y.P = Y.V/|V| = 0` because `Y.V = 0` is exactly one of the Gram
equations `(S)`. Hence `G_+ = G_-`, which in the u-chart reads `A = C`. The companion
`D = -J` is the outer-arc reflection `Y(-T) = gamma Y(T)` of the Sigma leaf section 5
(**read**, not re-derived here); together they give `F = G`. The identity
`G_+ - G_- = -i (Y.P)` is a hand computation from the generators, not a polynomial identity in
unknowns; the program checks only its algebraic consequence `b - (-b) = 2b` and the vanishing
at `b = 0` (`sigma_collapse_is_the_vanishing_of_Y_dot_u`), and the tie `F = G` from
`A = C, D = -J` (`the_two_quadratics_coincide_on_sigma`). The reflection reading is part
of the read **ARC** of section 10; the doubling itself does not use `F = G`.

**Consequence: per-row follows on Sigma.** With `G_+ = G_-` the two signed row **functions**
of note 181 sec 2 coincide (`R^2/G_+^3 = R^2/G_-^3`, and `B0(R/G_+) = B0(R/G_-)` with note
187's real-time `B0` and the signed-time sign kept in the scalar multiplier, as note 187 sec 2
says it must be; the radial function is sign-free and its two columns are already merged into
one difference scalar `c_3`). So the six signed row functions collapse to the three sign-free
ones. Reading the two frequency columns through these rows (the read **Id**), write

    P = c1^+ f1 + c2^+ f2 + c3 f3,      M = c1^- f1 + c2^- f2 + c3 f3,

with `f1 = R^2/G^3`, `f2 = B0(R/G)`, `f3 = B0(1/R)`. Note 181 section 5 shows `f1, f2, f3`
are independent modulo constants (note 187 section 3 restates this after merging the radial
columns). The total theorem gives `M = P`, hence

    (c1^- - c1^+) f1 + (c2^- - c2^+) f2 = 0,

and independence forces `c1^- = c1^+` and `c2^- = c2^+`. This is the per-row statement, the
same conclusion as Corollary D of
[r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md), but reached from
the total identity and the independence of the *collapsed* functions rather than from join I.
The per-row corollary is conditional on the read `Id`; it is downstream of the doubling and is
not used by note 187 section 4.

**The earlier obstruction was backwards.** Join I is the independence of the two *signed*
functions. On Sigma it fails, because the signed functions coincide. The first pass read that
failure as an obstruction to the per-row statement. It is not: the signed functions are not
what the coefficient comparison needs. After the collapse the three sign-free functions are
distinct and independent, and that is exactly what separates the two columns of the total.
The program's toy `total_doubling_does_not_imply_per_row_doubling` puts two rows on **one**
common function `f`: the total doubles while a row does not, because those rows are the same
function and are not independent. It therefore models the failure of independence, not Sigma;
on Sigma the collapsed functions are distinct and independent (note 181 section 5), so the toy
does not apply. The program checks both the collapse
(`the_row_functions_coincide_once_the_quadratics_do`) and the coefficient comparison
(`independent_collapsed_functions_force_the_per_row_equality`, a 2x2 invertible value matrix
forcing both coefficient differences to zero).

**Off Sigma the signed functions are independent.** The program checks the polynomial identity

    A F - C G = -2 u (A D + C J),

so proportionality `A F = C G` forces `A D + C J = 0`. Note 187 sec 2 has `A D + J C = -nl/2`,
so off `nl = 0` the quadratics are coprime and `R^2/G_+^3` and `R^2/G_-^3` are linearly
independent; the same coprimality makes `B0(R/G_+)` and `B0(R/G_-)` independent (their poles
lie on the disjoint zero sets of the two coprime quadratics — the pole-order argument of note
181 sec 5, read). Thus join I holds on `{nl != 0}` and fails on `{nl = 0}`, which contains all
of Sigma; but the per-row statement is now obtained on Sigma by the *collapsed* independence,
not by join I.

**Why the total form is what note 187 sec 4 uses.** Note 187 section 3 (H772), and its
nearly-circular companion, form **one** identity per degree,

    2 c1 f1 + 2 c2 f2 + c3 f3 = const,     f1 = R^2/G^3,  f2 = (a/R) d(R/G)/du,
                                           f3 = a d(1/R)/(R du),

where `c1, c2` are the plus-column scalars of rows one and two (the factor `2` is the merging
supplied by the total-doubles theorem) and `c3` is the merged radial scalar — note 187 sec 2
keeps the sign difference of the two radial multipliers, and sec 4 uses that difference; the
two signed radial columns merge into the one function `f3` times the one scalar `c3`, which the
r3-k5 leaves show is a possibly-zero multiple of `phi`. The contradiction
is a **pole-order comparison on this total**: at a simple zero `u0` of `G`, `f1` has a cubic
pole, `f2` a double pole, and `f3` is regular; clearing `(u-u0)^3` and evaluating at `u0`
isolates `2 c1 rho` with `rho != 0`, giving `c1 = 0`; then the double pole gives `c2 = 0`; and
the cubic pole of `f3` at `u = i` gives `c3 = 0`. This peeling is a property of the **total**
and its pole orders, not of the six row functions for both signs. The program checks the
peeling algebra and the optionality of the radial column.

## 9. The two refutations, carried through

**Refutation 1 (a T-odd residue).** The round-2 first attempt read `r = (-1)^m` with `e = m`,
giving `c = -1` at odd `m`, i.e. a T-odd residue. A T-even clock `J` cannot have a nonzero
T-odd row: the swap gives `F_{-w} = -F_w` for a T-odd `F`, and reality then forces the real
part to vanish (the program checks `a_time_reversal_odd_quantity_would_cancel`). So that
reading is refuted. Its consequence for the parent: for `e = m` one gets
`r = kappa_-/kappa_+ = 1`, i.e. `kappa_- = kappa_+`, the per-row statement `K1`, which the
reality-parity leaf derives from join I; on Sigma section 8 obtains it from the collapsed
independence instead. For the **total** no refutation is needed, since the total is T-even by
construction.

**Refutation 2 (an odd net count).** The first-principles series of the single-convention leaf
has net count `N = n - k = 1` ("integral of a force"), which would cancel the row. The
doubling identity is unconditional: the total equals `2 P_D`. If the bookkeeping gave a net
count `N`, the total would read `(1 + q (-1)^N) S` with `q = 1` on Sigma; `N` odd gives `0`.
This is **consistent** with `2 P_D` exactly when `P_D = 0`. So the odd-count reading is
refuted **only together with the nonvanishing of the merged column**, which is the pole
comparison and the nonzero multiplier of note 181 — a separate open obligation (node G6b's
`c1, c2` not both zero). The program proves this precisely: `M = P` and `M = -P` force
`P = 0`. The first pass's unconditional "so `N` is even" is **withdrawn**: it silently used
`P_D != 0`. The count `J3` (`n = k`) is not used here at all; the doubling is structural.

## 10. What is proved, and what is not

**Proved by hand** (with the program for the scalar algebra):

* Lemma G: the weight grading is preserved by `delta`, `T` and O(3) (section 4).
* Lemma S: multiplication by the nonzero constant `p^j` preserves T-parity, O(3)-invariance
  and the frequency split, so `F = p^j J` meets the swap engine's hypotheses (section 4).
* The total-doubles theorem `M_D = P_D`, `P_D + M_D = 2 P_D` at each degree `D = b N_j + mu`,
  on both branches of Sigma (section 5), with no row decomposition.
* Reality: `P_D` is real on real arcs (section 5).
* The Sigma collapse `G_+ = G_-` from `Y.V = 0` (section 8), and the per-row corollary: the
  two signs' row functions coincide on Sigma, the collapsed functions are independent (note
  181 section 5), and coefficient comparison gives the per-row equality. The earlier claim
  that this was an obstruction is withdrawn; the per-row corollary is conditional on the read
  `Id`. The signed functions are independent exactly off `nl != 0`.
* The toy showing total doubling alone, without independence of distinct row functions, cannot
  be upgraded to per-row, and the honest statement of both refutations (sections 8 and 9).

**Proved elsewhere and imported** (section 3): T, K, the swap engine (frequency-swap leaf);
the isometry and the real-arc anisotropy (complex-arc leaf); T-evenness and O(3)-invariance
(clock leaf).

**Read, and named as `sorry` in the program:**

* **ARC**: the descent's algebraic arc carries the four Gram equations `(S)` as identities
  (read from the Sigma leaf section 4 and note 187 section 2).
* **ISO**: at every point of the arc `T x = g(t) x(t)` with `g(t)` orthogonal. Real arcs:
  elementary, no spanning hypothesis. Complex arcs: only under the nondegenerate-span
  hypothesis, open on the isotropic `u, V` locus (the complex-arc leaf's reduction R); the
  extension of `O(3, R)`-invariance to `O(3, C)` there is the standard polynomial/Zariski read.
* **F = G** (used only in the downstream note 187 sec 4 identification of section 8): the
  companion `D = -J` to `A = C` comes from the outer-arc reflection `Y(-T) = gamma Y(T)` of the
  Sigma leaf section 5. **Read**, not re-derived. The doubling theorem and its use of the total
  form do not need `D = -J`; only the identification of note 187's single quadratic with `F = G`
  does.
* **OBJ**: `J` is the object defined by the normal-form loop of notes 122/124/126 (an imported
  definition, not a claim; its parity and invariance are proved in the frequency-swap leaf).
* **Id** (downstream of the doubling; a premise of the per-row corollary): the descent residue
  at degree `b N_j + mu` is the frequency `+-p` part of `p^j J` (read from note 126 sec 1 and
  note 181 sec 2). **Not a premise** of the doubling identity; it identifies the frequency
  parts with the note-181 rows, whose collapsed functions are independent.

**Not proved, and not claimed:**

* That the doubled number is nonzero: the pole comparison and the nonzero multiplier of note
  181, which G6b needs anyway. This is why Refutation 2's stronger conclusion is withheld.
* The per-row statement is proved on Sigma only *conditionally*: it needs the read `Id` and the
  read independence of the collapsed functions (note 181 section 5). It is downstream of the
  doubling and is not needed by note 187 section 4.
* The complex isotropic-span locus (`u, V` null), where the isometry route provably cannot
  reach the tie (the complex-arc leaf's reduction R). This is the precise obstruction to
  extending the doubling to **all** arcs; no claim here needs it.
* Strict closure: the reads above are not re-derived against a source and no second agent has
  checked the whole argument, so `strict_closed` is false.

## 11. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-total-doubles-no-row-independence.chem.py`
prints

    tie total doubling: the swap and O(3)-invariance make the two columns equal
    on every arc in Sigma (real, or complex with nondegenerate span); reality
    makes the plus column real; the sigma-row functions collapse on Sigma, so
    no row independence (join I) is used; only the total form feeds note 187 sec 4
    three_bodies/leaves/h4-k5-tie-total-doubles-no-row-independence.chem.py: not finished
    (18 theorems; resting 1 on sorry, 15 on assumptions)

`uv run chemlean --sorries` on the same file lists exactly the five named reads of section 10
under `remaining_reads`. `uv run ruff check` on the program prints `All checks passed!`, and
`uv run ruff format --check` reports it already formatted. The "15 on assumptions" are the
`given` blocks of the algebra checks, i.e. their hypotheses, not sorries. No float run is
used; nothing rests on a paper only quoted.

## 12. Files

Wrote only `three_bodies/leaves/h4-k5-tie-total-doubles-no-row-independence.md` and
`three_bodies/leaves/h4-k5-tie-total-doubles-no-row-independence.chem.py`. No round-1/2/3
leaf, note, chemlean, the main checkout, or another worktree was touched; no commit was made.
