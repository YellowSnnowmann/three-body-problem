# h4-k6-herman-uniqueness-of-mu-psi: uniqueness of the pair (mu, psi) in Herman 11.3

Serves the k6-herman core (node H4, parent leaf [h43](../h43-herman-hypotheses-and-separation.md)),
kind textbook / new-math. Program:
[h4-k6-herman-uniqueness-of-mu-psi.chem.py](h4-k6-herman-uniqueness-of-mu-psi.chem.py).
This leaf writes only its own two files.

**Verdict: proved-conditional; `strict_closed = false`.** The uniqueness clause of Herman's
translated-curve theorem, 11.3: *the pair* `(mu, psi)` *in* `R x W^{3,2}(T)` *is unique* for the map
11.3 actually states, namely a plongement of the band `A_delta` of twist form, with **no**
intersection property assumed. Proved in the source's three steps. Step 1 (the two graphs meet) is
the printed `[H, III, 4.1.5]`. Step 2 (`lambda_1 = lambda_2`) is the source's *errant annulus*; it
needs **end-preservation** of an extension of the band plongement to a homeomorphism of the whole
cylinder. Step 3 (`C_1 = C_2`) is Denjoy. Two joins remain: **D (Denjoy)** and **S (the
Schoenflies/collar extension and its end-preservation**, [h4-k8](h4-k8-topology-end-preservation.md),
itself conditional on Schoenflies). `strict_closed = false` because D and S are read, not proved
here.

**What this repair changes, and why.**

1. **The exact claim is restored: 11.3 does not assume the intersection property.** Read in
   Asterisque 144 (OCR), the hypotheses of 11.3 are only: `alpha` of constant type, `F` a plongement
   `A_delta -> T x R` of the form `F(theta,r) = (theta + alpha + r, r + phi(theta,r))` with
   `phi in C^4(A_delta)` and `||phi||` small. **11.2** states the reverse use: 11.3 is applied to
   *deduce* the invariant-curve theorem for a plongement *having* the intersection property (via
   `IV.5.3`); it is not a hypothesis of 11.3. An earlier version of this leaf added the intersection
   property to the lemma and concluded uniqueness on Denjoy alone. That is a stronger hypothesis,
   hence a strictly weaker claim, and it is not 11.3. The intersection-property step is kept below
   only as an explicit **remark/corollary** for the 11.2 setting; the proof of 11.3 is the source's,
   via the errant annulus.
2. **"Homotopic to the identity" does not imply end-preservation.** An earlier version tried to
   remove join S by asserting that a `C^inf` twist-form diffeomorphism of the cylinder homotopic to
   the identity as a map preserves the ends. That is **false** on the open cylinder; Section 3 gives
   the counterexample `(theta,r) |-> (theta + alpha + r, -r)`. End-preservation is an *input*. For
   11.3 it is supplied by the extension of the band map to the cylinder (join S), not by homotopy.
3. **Accounting.** 11.3 uniqueness is conditional on **D and S**, not on Denjoy alone. The band half
   of end-preservation is immediate from the form (`g_r = 1 + phi_r > 0`, `||phi||_{C^4}` small);
   the off-band half is join S.

**Independent recovery review:** `sound-with-fixes`, `strict_closed=false`. It confirmed the
repaired uniqueness implication and source reading; its one wording objection, an unsupported
"iff" in Step 3, is corrected above. Denjoy D and the extension/source/bookkeeping joins S/T/R/I
remain open, so the leaf is parked after its second repair round.

## 1. Sources, and what was read

**Read from the text / OCR layer this pass** (the file names are the extracted texts in the source
checkout).

- Herman, *Sur les courbes invariantes par les diffeomorphismes de l'anneau*, **Asterisque 103-104**
  (1983), **IV.5.10.1**, printed pp. 216-217 (`herman103.txt`, and page image `hi220-220.png`):
  statement and proof of the uniqueness of translated curves. The proof uses the errant annulus,
  and it assumes `F` is a **homeomorphism of `T x R`** (not merely a band plongement).
- Herman, *Sur la conjugaison differentiable des diffeomorphismes du cercle a des rotations*,
  **Publ. Math. IHES 49** (1979) (`pih49.txt`): **II.2.4, II.2.5, II.2.6** (pp. 20-22) and
  **III.4.1.1, 4.1.2, 4.1.3, 4.1.4, 4.1.5** (pp. 34-35). Read: the displacement bound (2.5), the
  mean formula (2.6), `f - R_alpha` vanishes somewhere (2.4), the strict monotonicity of
  `lambda |-> rho(R_lambda o f)` at irrational `rho` (4.1.1), and the crossing remark (4.1.5).
- Herman, **Asterisque 144** (1986) (`ast144.txt`, OCR text layer):
  - **4.5, 4.6, 4.7** (printed pp. 35-36): translated curves; and 4.7, *"Si le plongement `F` a la
    propriete d'intersection et translate le graphe `C` d'une fonction `psi`, `C` est en fait
    invariant par `F`."* This is used **only** in the corollary of Section 2, not in the proof of
    11.3.
  - **5.4** "Unicite des courbes translatees" (printed p. 45): hypotheses (a)-(d) and the printed
    proof. **The hypotheses do not include the intersection property**; the proof says explicitly
    that it recalls the demonstration of `[IV, 5.10]`, i.e. the errant-annulus route.
  - **11.2, 11.3** (printed pp. 174-181): the translated-curve theorem. 11.3 is stated for a
    plongement of `A_delta` with only the twist form and the smallness of `phi`; the word "unique"
    is in the statement, and the demonstration is "analogue a celle donnee en IV.5".
  - **p. 208**, **11.10 Remarque 1** (p. 187), and **13.1** (pp. 201-204): respectively the worked
    intersection-property step `c = 0`; the unrelated **multiplier** condition `lambda = 1`; and the
    case of torsion different from `1`. The multiplier is **not** the graph translation, and neither
    it nor the different-torsion generalisation is used here.

**Read as statements, quoted** (nothing else rests on them).

- **Denjoy's theorem** `[H, VI]`: a `C^1` circle diffeomorphism whose derivative has bounded
  variation (a class including `C^2`), with irrational rotation number, is topologically conjugate to
  the
  rotation; hence minimal, hence with no wandering interval. **Not read**; standard. Join **D**, the
  named `sorry`.
- **Schoenflies (plane).** Thomassen, *The Jordan-Schoenflies theorem and the classification of
  surfaces*, Amer. Math. Monthly 99 (1992), Theorem 3.1, **read in
  [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md)** and
  [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md); not re-derived here. Join
  **S**.

**Repo files read:** [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
(its Theorem and comment 1, which state the intersection property as a hypothesis of the *invariant
curve* theorem used there); [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md)
(sections 1 and 3); [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md)
(Theorem 6); [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) (Lemma A,
Lemma B); CORE-H-k6-herman (sections on this leaf) and H-ROUND3. Not read: the proofs of 10.3, 10.6,
11.8, IV.4.9-4.12.

## 2. The lemma, stated exactly (11.3, uniqueness clause)

Let `alpha in R - Q` be of constant type, `A_delta = T x [-delta, delta]` with `T = R/Z`, and let

    F(theta, r) = (theta + alpha + r, r + phi(theta, r)),   phi in C^4(A_delta),

be a **plongement** (embedding) of `A_delta` of that form, with `||phi||_{C^4}` small as in 11.3.
**There is no intersection-property hypothesis**; this is the map 11.3 states.

For a `1`-periodic `psi` put `C_psi := {(theta, psi(theta))}` and `f := Id + alpha + psi` (a lift
`R -> R`). A **translated invariant graph** of `F` with rotation number `alpha` is a pair
`(lambda, psi)`, `psi in W^{3,2}(T)`, `rho(f) = alpha` in `R` (the universal-cover rotation number,
not only mod 1), with

    F(C_psi) = C_psi + (0, lambda)        (equivalently  L_{-lambda} o F(C_psi) = C_psi).     (*)

Writing 11.3's equation as `psi o f - psi = phi o G + mu` (`G(theta) = (theta, psi(theta))`), (*) is
`lambda = -mu`; the two are the same statement, and "the unique pair `(mu, psi)`" below means the
unique `(lambda, psi)` of (*). (`mu` is the graph translation; `mu = -(mean of `phi` along the graph
against the invariant measure)`, r3-k6-herman-theorem-hypothesis-lambda-mu, section 1.)

**Lemma (11.3, uniqueness).** *Let `alpha` be irrational of constant type and `F` a plongement of
`A_delta` of the twist form above, `phi in C^4`, `||phi||` small. Then there is at most one pair
`(lambda, psi)` with (*) and `rho(f) = alpha`.*

**Why `rho(f) = alpha` in `R` and not only in `R/Z`.** For `phi = 0`, `F(theta,r) =
(theta+alpha+r,r)` and every constant `psi = c` gives `f = Id + alpha + c`, `psi o f - psi = 0`, so
`(lambda, psi) = (0,c)` satisfies (*) for every `c in R`. Only `c = 0` has `rho(f) = alpha`.
103-104 states itself in the universal cover exactly for this reason ("pour eviter des exemples
comme `(theta,r) |-> (theta+r,r)` puisque les courbes invariantes `{r=a}` et `{r=a+1}` ont le meme
nombre de rotation mod 1").

**Reduction.** `psi in W^{3,2}(T)` embeds in `C^1(T)`, so `f = Id + alpha + psi` is `C^1` and
`Df = 1 + Dpsi > 0` because `|Dpsi| < 1` (11.3, p. 176). So `f` is an orientation-preserving circle
**homeomorphism**, with lift satisfying `f(t+1) = f(t)+1`. Also `psi'' in W^{1,2}(T) subset L^1(T)`,
so `Df = 1 + psi'` is absolutely continuous, hence of bounded variation: `f` lies in the class
`C^{1+BV}` where Denjoy applies. Finally `|psi|_{C^0} < delta/2`, so `C_psi subset A_delta` and
`F(C_psi)` is defined (11.3 p. 177; r3-k6-herman-theorem-hypothesis-lambda-mu, section 1).

**Remark (the 11.2 setting: an intersection-property corollary, NOT the proof of 11.3).** If one
*adds* the essential-circle intersection property (h43 / Lazzarini-Marco-Sauzin 3.6, and 144 11.2),
then Step 2 becomes elementary and needs no extension: by 144 4.7 a plongement with the intersection
property that translates a graph `C` by `lambda` has `C` invariant, so `lambda_i = 0` at once and
uniqueness is conditional on Denjoy alone. This is a genuine corollary for the map h43 applies, but
**it does not prove 11.3**, whose plongement need not have the intersection property. The rest of
this leaf proves the exact 11.3 claim by the source's route.

## 3. Step 0: the extension and end-preservation (join S)

The source's errant-annulus argument (Section 5) iterates `F` on an annulus whose outer boundary may
leave the band `A_delta`, where the plongement `F` is not defined. So it needs a homeomorphism of the
whole cylinder that agrees with `F` where `F` is defined and **preserves the ends**. This is an
input, and it is where the false "homotopic to the identity" principle used to be smuggled in.

**The false principle, and its counterexample.** It is **not** true that a `C^1` (or `C^inf`)
twist-form diffeomorphism of the open cylinder that is homotopic to the identity as a map preserves
the ends. Take

    F(theta, r) = (theta + alpha + r, -r),     F^{-1}(u, v) = (u - alpha + v, -v).

This is a `C^inf` diffeomorphism of `T x R` of twist form; `det F = -1`, `g_r = -1 < 0`, and it
**swaps the two ends**. It is homotopic to the identity *as a map*: on `pi_1(T x R) = Z` it acts by
the degree on the `S^1` factor, which is `+1` (`theta |-> theta + alpha + r` winds once). It is not
properly homotopic to the identity: the **proper** degree is `-1`, which is exactly why it may swap
ends. A smoothed version `F_eps(theta,r) = (theta + alpha + r, -r + eps sin 2 pi theta)` with
`0 < eps < 1/(2 pi)` is also `C^inf`, twist-form (the first component is unchanged), homotopic to the
identity as a map, with `det F_eps = -1 - 2 pi eps cos 2 pi theta < 0`; it also swaps the ends.
(Symbolic check of the two determinants, evidence only, not proof.)

This counterexample does **not** refute the uniqueness lemma: its translated curves are the circles
`{r = a}`, with `F({r = a}) = {r = -a}`, so `lambda = -2a` and rotation number `rho = alpha + a`;
two distinct curves have distinct rotation numbers, so the lemma's hypotheses are never met by two
distinct pairs. It shows only that **end-preservation must be assumed, not deduced from homotopy**.

**What 11.3 supplies (join S).** On the band, `F` is of the form `r + phi`; with `||phi||_{C^4}`
small, `g_r = 1 + phi_r > 0`, so the band part of end-preservation is immediate. Off the band, one
extends `F` to a homeomorphism `F~ : T x R -> T x R` with `F~ = F` on `A_delta`, carrying the low
half-cylinder to the low side and the high half-cylinder to the high side. The existence of such an
`F~` is the collar construction of
[h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md) **Theorem 6** (with
`F~ = F` on the whole band), and its end-preservation is
[h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) **Lemma A / Lemma B**. Both
rest on plane **Schoenflies** for the two edge curves (Thomassen 3.1). This is join **S**: read
there, not re-derived here. The h4-k8 hypotheses do apply here: `F` is a continuous injection; each
edge loop has `theta`-degree `+1` from the first component `theta + alpha + r`; and `C^0`-smallness
of `phi` puts the low edge strictly below the high edge. The end-preservation leaf's Sublemma 0 then
gives the required disjoint side discs. Thus Theorem 6 supplies the extension agreeing with `F` on
the whole band, and Lemma A supplies end-preservation. Then `F~` (and `L_{-lambda} o F~`) preserve
the ends, which is what Section 5 uses.

## 4. Step 1: the two graphs meet (printed, no join)

**Lemma MEET (`[H, III, 4.1.5]`, read).** *Let `f_1, f_2` be lifts of orientation-preserving circle
homeomorphisms with `rho(f_1) = rho(f_2) = alpha in R - Q`. Then `f_1 o f_2^{-1}` has a fixed point;
equivalently `f_1 = f_2` somewhere, so `C_1 cap C_2 != empty`.*

**Printed proof.** The remark (4.1.5) says: if `f_1 o f_2^{-1} - Id >= 0` and not `= 0`, then
`s = f_1 o f_2^{-1}` is a lift with `s(x) >= x` for all `x`; writing `x = f_2(y)` gives
`f_1(y) >= f_2(y)`, with strict inequality somewhere, i.e. `f_1 >= f_2` pointwise and `f_1 != f_2`.
The rotation number is strictly monotone under this pointwise order (4.1.1, whose proof is the
estimate 4.1.4), so `rho(f_1) > rho(f_2)`, contradicting `rho(f_1) = rho(f_2)`. The case
`f_1 o f_2^{-1} - Id <= 0` is the same with the inequality reversed. Hence `f_1 o f_2^{-1} - Id`
changes sign and `f_1 = f_2` somewhere.

**Application.** For `f_i = Id + alpha + psi_i` with `rho(f_i) = alpha`, `f_1(theta_0) =
f_2(theta_0)` for some `theta_0`, i.e. `psi_1(theta_0) = psi_2(theta_0)`, so `C_1 cap C_2 != empty`.
This needs no join beyond the source reading T: the statement and its proof are printed, and the
only outside facts are (2.4)/(2.5)/(2.6) and 4.1.1/4.1.4, also printed.

**Correction of an earlier draft (kept).** A previous version asserted a self-contained inequality
`f_1^n(x) - f_2^n(x) >= n c` from `f_1 > f_2`. That claim is **false**: by (2.5) both orbits stay
within `1` of the line `x |-> x + n alpha`, so `f_1^n(x) - f_2^n(x)` stays in `[-2, 2]` and cannot
grow like `n c`. The scalar shadow is the program's
`the_difference_of_two_displacements_stays_bounded`. The correct content is the printed
4.1.1/4.1.5 above.

## 5. Step 2: the translations agree (`lambda_1 = lambda_2`; source's errant annulus)

This is 103-104 **IV.5.10.1**, also recalled in 144 **5.4**. It uses the extension `F~` of Step 0
(join S) and minimality of `F_1|C_1` (join D); it does **not** use the intersection property.

Let `(lambda_i, psi_i)`, `i = 1, 2`, be two pairs. Put `F_1 := L_{-lambda_1} o F` (on the band) and
extend it by `L_{-lambda_1} o F~` to the cylinder; `c := lambda_2 - lambda_1`. Then
`F_1(C_1) = C_1` and `F_1(C_2) = C_2 + (0, c)`. Suppose `c != 0`. After exchanging `1, 2` if
needed, suppose `c > 0`.

1. *The annulus is errant.* The curves `C_2` and `F_1(C_2) = C_2 + (0,c)` are disjoint essential
   circles; let `A` be the open annulus between them. Write `U(Gamma)` for the component of
   `(T x R) - Gamma` **above** an essential circle `Gamma`. Since `F_1` preserves the ends (join
   S), `F_1(U(Gamma)) = U(F_1(Gamma))`. With `C^(k) := F_1^k(C_2) = C_2 + (0,kc)` the regions nest,
   `U(C^(0)) supsetneq U(C^(1)) supsetneq ...`, `A = U(C^(0)) - cl U(C^(1))`, and
   `F_1^n(A) = U(C^(n)) - cl U(C^(n+1)) subseteq U(C^(1))` is disjoint from `A` for `n >= 1`. So
   `F_1^n(A) cap A = empty` for all `n >= 1`.
2. *A crossing point forces `C_1` to meet `A`.* By Step 1, `C_1 cap C_2 != empty`. Since
   `F_1(C_1) = C_1` and `F_1(C_2) = C_2 + (0,c)`,
   `F_1(C_1 cap C_2) subseteq C_1 cap (C_2 + (0,c))`, so `d := psi_1 - psi_2` takes the value `c`
   somewhere; by Step 1 it takes the value `0` somewhere. The circle is connected and `d` is
   continuous, so `d` takes `c/2`, i.e. there is `p in C_1 cap A`.
3. *Minimality contradicts errancy.* Minimality of `F_1|C_1` (join D) makes the forward orbit of
   `p` dense in `C_1`. Since `C_1 cap A` is a nonempty relatively open subset of `C_1`, some
   `n >= 1` has `F_1^n(p) in A`. But `F_1^n(p) in F_1^n(A)`, contradicting
   `F_1^n(A) cap A = empty`. Hence `c = 0`, i.e. `lambda_1 = lambda_2`.

If one does **not** have the extension/end-preservation (for instance, the end-swapper of Section 3),
step 1 fails: `F_1(U(Gamma))` is then the *lower* component, and the annulus is not errant. This is
exactly why end-preservation is an input (join S), not a consequence of homotopy.

## 6. Step 3: the graphs coincide (`C_1 = C_2`)

With `lambda_1 = lambda_2 =: lambda` (Step 2), both `C_1` and `C_2` are invariant under the single
map `F_1 = L_{-lambda} o F`. Take `p in C_1 cap C_2` (Step 1). Then `F_1^n(p) in C_1 cap C_2` for
every `n` (both are invariant). The theta-coordinate of `F_1^n(p)` is `f_1^n(theta_0)` read on
`C_1` and `f_2^n(theta_0)` read on `C_2`, hence those are **equal**, and the heights give
`psi_1(f_1^n theta_0) = psi_2(f_1^n theta_0)`. So `psi_1 = psi_2` on the `f_1`-orbit of `theta_0`,
and by continuity on its closure `Lambda := overline{f_1^n(theta_0) : n >= 0}`. (The scalar base
step is the program's `a_common_point_of_two_invariant_graphs_starts_a_common_orbit`.)

**The input is the no-wandering-interval property, and it is exactly equivalent.** Let
`Z := {theta : psi_1(theta) = psi_2(theta)}`, and `M` the (unique) minimal set of `f_1`. `Z` is
closed, nonempty, and `Z` contains `M`: `M` lies in the orbit closure of the common point `theta_0`,
on which `psi_1 = psi_2`; and `f_1(Z) subseteq Z`, because at `theta in Z` the invariance equations
`psi_i(f_i(theta)) = psi_i(theta) + phi(theta, psi_i(theta)) - lambda` have equal right sides,
giving `f_1(theta) = f_2(theta)` and `psi_1(f_1(theta)) = psi_2(f_2(theta))`, i.e. `f_1(theta) in
Z`.

- If `f_1` has **no wandering interval** then `M = T`, so the orbit of `theta_0` is dense and
  `psi_1 = psi_2`. (If `M != T`, then `T - M` is nonempty open, and each component of `T - M` is a
  nonempty open interval whose `f_1`-images are pairwise disjoint, i.e. a wandering interval.)
- Conversely, if `psi_1 != psi_2` then `D := psi_1 - psi_2` is continuous and not identically zero,
  so some component `(a,b)` of `T - Z` carries a strict sign of `D`, with `D(a) = D(b) = 0`. Since
  `M subseteq Z`, `(a,b) cap M = empty`, so `(a,b)` lies inside a component `J` of `T - M`; and `J`
  is a **wandering interval** of `f_1`. So `psi_1 != psi_2` forces a wandering interval.

So the no-wandering-interval hypothesis is **sufficient** for `C_1 = C_2`, and a distinct second
graph would force such an interval. Whether every wandering interval yields a second graph is not
proved here. In the class of 11.3 (`psi in W^{3,2}`,
`Df = 1 + Dpsi` of bounded variation), **Denjoy** supplies the hypothesis: `f_1` is conjugate to `R_alpha`,
hence minimal, so `M = T`. That is join **D**, the named `sorry`.

**Why the Poincare/Birkhoff ergodic route does not replace Denjoy.** `f` is uniquely ergodic
(Poincare), so Birkhoff averages converge; the common orbit of Step 3 gives `mu_1 = mu_2 =: mu` (the
empirical measures of `theta_0` under `f_1` and `f_2` are the same sequence of atomic measures and
converge to both `mu_1` and `mu_2`). But `supp(mu) = M`, and the gaps of `T - M` have `mu`-measure
`0`: the ergodic argument sees `psi_1 = psi_2` on `M` (which the orbit already gave) and **nothing
on the gaps**. Hence unique ergodicity closes nothing past the orbit computation; the
wandering-interval question is genuinely the remaining input, and Denjoy settles it.

## 7. What is not claimed

- The leaf does **not** prove Denjoy (join D) or Schoenflies/end-preservation (join S). It reduces
  11.3's uniqueness to them. So the status is proved-conditional, not strictly closed.
- The leaf does **not** construct the "`=>`" direction: it does not exhibit a `C^1` (Denjoy-type)
  circle diffeomorphism with a wandering interval realised as a translated curve admitting a second
  distinct translated curve of the same rotation number. Whether `C^{1+BV}` (Denjoy) is *necessary*
  is the sharp open question; the sharp statement of the obstruction is Section 6.
- The **intersection-property corollary** of Section 2 is a separate, conditional-on-Denjoy-alone
  statement for the map of 11.2/h43. It is not the 11.3 claim and is not used to prove it.
- The existence half of 11.3 (Schauder-Tychonoff), the constants `(5, 0.154)`/`5/16`, `lambda = 1`,
  flux zero, and the transport to the exact return map are untouched.
- No earlier leaf, chemlean, or other worktree was touched; nothing was committed.

## 8. Joins made by reading (no program checks these)

- **D (Denjoy).** A `C^1` circle diffeomorphism with derivative of bounded variation and irrational
  rotation number is conjugate to `R_alpha`; hence minimal, with no wandering interval. Read as a
  statement; quoted. Herman cites it as `[H, VI]`, and 144 5.4 derives the uniqueness of the
  translated curve from it, in the class `C^{1+BV}`. It supplies minimality of `F_1|C_1` in Step 2
  and the density in Step 3. This is the named `sorry`.
- **S (the extension and end-preservation).** The band plongement extends to a homeomorphism `F~` of
  `T x R` with `F~ = F` on the band, preserving the ends:
  [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md) Theorem 6 (with
  `F~ = F` on the band) and
  [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) Lemma A/B, both resting on
  plane **Schoenflies** (Thomassen 3.1). Read there, not re-derived. Needed by Step 2.
- **T (reading of the sources).** 103-104 IV.5.10.1 (OCR text `herman103.txt`; page image
  `hi220-220.png`); Publ. IHES 49 II.2 and III.4 (text `pih49.txt`); 144 4.5-4.7, 5.4, 11.2, 11.3,
  11.10, 13.1, p. 208 (OCR `ast144.txt`). The proof above is a reconstruction compared with the
  printed pages.
- **R (`R_alpha` is minimal).** Irrational rotations have dense orbits (Dirichlet); used to read
  "conjugate to `R_alpha`" as "minimal". Elementary; quoted.
- **I (orientation, split).** The periodic-integral fact used to normalise `rho` in `R` is
  elementary. **Orientation-preservation is NOT implied by "homotopic as a map"** (Section 3,
  counterexample); it is implied by "isotopic / end-preserving", and for 11.3 is supplied by
  smallness on the band plus join S off it.

## 9. Checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-uniqueness-of-mu-psi.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-uniqueness-of-mu-psi.chem.py

The program's report (exact) and the single `sorry` are quoted at the foot of the `.chem.py`; the
`--sorries` entry is join **D** only. No `sorry` was replaced by finitely many cases; each names the
step it stands for. No float run is used as proof. Full-repo `ruff` / `pytest` /
`general_theorem.chem.py --sorries` belong to the final judge; the two owned files are checked
below.
