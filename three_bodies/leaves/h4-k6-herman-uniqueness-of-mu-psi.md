# h4-k6-herman-uniqueness-of-mu-psi: uniqueness of the pair (mu, psi) in Herman 11.3

Serves the k6-herman core (node H4, parent leaf [h43](../h43-herman-hypotheses-and-separation.md)),
kind textbook / new-math. Program:
[h4-k6-herman-uniqueness-of-mu-psi.chem.py](h4-k6-herman-uniqueness-of-mu-psi.chem.py).
This leaf writes only its own two files.

**Verdict: proved-conditional; `strict_closed = false`.** The uniqueness clause of Herman's
translated-curve theorem -- *at most one pair* `(mu, psi)` in `R x W^{3,2}(T)` -- is proved for the
map the theorem is actually applied to, in two printed steps and one deep input. Step 1 (the two
graphs meet) is the printed `[H, III, 4.1.5]`. Step 2 (`lambda_1 = lambda_2`) is the printed 144
**4.7**: a plongement that translates a curve and has the *intersection property* only does so by
`lambda = 0`, so `lambda_1 = lambda_2 = 0` at once. One named join remains, **D (Denjoy)**, for
Step 3. This is one join, not two: the previous version's join **S** (the Schoenflies/collar
extension of [h4-k8](h4-k8-topology-end-preservation.md)) is **removed**, because it was only ever
needed for the source's *errant-annulus* route to `lambda_1 = lambda_2`, and that route is not the
route the theorem uses.

What this version changes against the previous one.

1. **Step 2 is now elementary, and join S is dropped.** The previous version reached
   `lambda_1 = lambda_2` only through the source's errant-annulus argument, which needs
   end-preservation of the *cylinder* map (join S) and the minimality of `F_1|_{C_1}` (Denjoy). But
   the theorem's hypothesis is the **essential-circle intersection property** (h43 / Lazzarini-Marco-
   Sauzin 3.6, quoted below, and 144 **11.2** pointing at **IV.5.3**). Under it, 144 **4.7** gives
   `lambda_i = 0` for each translated curve, with no errant annulus, no collar extension and no
   Denjoy. The errant-annulus route is kept as **Route B**, for the general twist map that lacks the
   intersection property; it is no longer the route used here.
2. **Step 1 is written from its own printed proof** (144/103-104's citation `[H, III, 4.1.5]`),
   namely `[H, III, 4.1.1]` (Arnold's strict monotonicity) plus `[H, III, 4.1.3]`, instead of only
   citing the statement. The corrected error of the previous draft is kept (Section 3).
3. **Step 3 names its precise input.** It is *equivalent* to the no-wandering-interval property of
   `f_1` (Section 5), which Denjoy supplies in the class `W^{3,2} subset C^{1+BV}`. The
   Poincare/Birkhoff ergodic route closes the orbit computation but nothing past it, and the reason
   is exact: the invariant measure is supported on the minimal set, inside the orbit closure, and
   sees nothing of the gaps.

## 1. Sources, and what was read

**Read as page images / OCR** (the main source).

- Herman, *Sur les courbes invariantes par les diffeomorphismes de l'anneau*, **Asterisque 103-104**
  (1983): **IV.5.10.1** (statement and the three-step proof, printed pp. 216-217; page image
  `hi220-220.png` and the OCR text layer), and **IV.5.10.3-5.10.4** (the example and the note that a
  translated curve depends on the choice of coordinates and of the translation direction; OCR).

**Read as text** (the crossing step and its proof, and the displacement facts).

- Herman, *Sur la conjugaison differentiable des diffeomorphismes du cercle a des rotations*,
  **Publ. Math. IHES 49** (1979), Numdam scan `pih49.pdf` through `pdftotext`:
  **II.2.4, II.2.5, II.2.6** (pp. 20-22) and **III.4.1.1, 4.1.2, 4.1.3, 4.1.4, 4.1.5** (pp. 34-35).
  Read: (2.5) the displacement bound; (2.6) the mean formula; (2.4) that `f - R_alpha` vanishes
  somewhere; 4.1.1 the strict monotonicity of `lambda |-> rho(R_lambda o f)` at `rho(f) = alpha in
  R - Q`; 4.1.3 the crossing lemma and its proof; 4.1.5 the corollary, and the proof sketch given
  with it.

**Read through the OCR text layer** (secondary; the intersection-property step, the recall).

- Herman, **Asterisque 144** (1986) (`AST_1986__144__1_0.pdf`, text `ast144.txt`):
  - **4.5** and **4.6** (printed pp. 35-36): the translated-curve definitions, the `C^{1+BV}` class,
    and the statement that a translated curve of irrational rotation number is unique (attributed to
    Denjoy, `[IV, 5.10]`).
  - **4.7** (printed p. 36): the intersection property; the closure and conjugacy-invariance of the
    property; and, the step used here, *"Si le plongement `F` a la propriete d'intersection et
    translate le graphe `C` d'une fonction `psi`, `C` est en fait invariant par `F`."*
  - **4.10 Remarque 1** (printed p. 40): by Birkhoff's theory, a `C^0` essential invariant curve is
    the graph of a Lipschitz function. (Used only to say the `psi_i` are Lipschitz; not needed.)
  - **5.4** "Unicite des courbes translatees" (printed p. 45): hypotheses (a)-(d) and the printed
    proof: `[H, III, 4.1.5]` gives `psi_1 - psi_2 = 0` somewhere; then `lambda_1 = lambda_2`; then
    Denjoy `[H, VI]` gives density; then `C_1 = C_2`. **The hypotheses do not include the
    intersection property** -- so 5.4's route to `lambda_1 = lambda_2` is the errant annulus.
  - **11.2, 11.3** (pp. 174-181): the translated-curve theorem; 11.2 says the theorem is used to
    deduce the invariant-curve theorem for a plongement **having the intersection property**
    (via IV.5.3).
  - **p. 208** (inside section 12.x): *"Il suit que le graphe de `S_1 o G` est translate par `F` et
    comme `F` a la propriete d'intersection, on a `c = 0`."* Here `c` is the graph-translation
    constant: the same step as 4.7, in a worked case.
  - **11.10 Remarque 1** (p. 187) and **13.1 Remarque 1** (p. 204): *"Si `F` a la propriete
    d'intersection, on a necessairement `lambda = 1`."* **This `lambda` is the multiplier of 9.3,
    not the graph translation**, and I do **not** use it; it is recorded so the two constants of 144
    named `lambda` are not confused.

**Read as statements, quoted** (nothing else rests on them).

- **Denjoy's theorem** `[H, VI]`: a `C^1` circle diffeomorphism whose derivative has bounded
  variation (in particular `C^2`), with irrational rotation number, is topologically conjugate to the
  rotation; hence minimal, hence with no wandering interval. **Not read**; standard. Join **D**, the
  named `sorry`.
- **Poincare.** A circle homeomorphism with irrational rotation number has a unique invariant
  probability measure. Standard; supplies the ergodic remark of Section 5, not the proof.

**Repo files read:** the previous version of this leaf; [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
(its Theorem and comment 1), which is where the intersection property is stated as a hypothesis of
the theorem actually used; [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md)
(sections 1 and 3: `mu` is the graph translation, and `mu = 0` follows from the intersection
property); [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) (header, Lemma B:
the collar extension, join S of Route B); CORE-H-k6-herman (sections 3 and 8) and H-ROUND3 (the k6
rows). Not read: the proofs of 10.3, 10.6, 11.8, IV.4.9-4.12.

## 2. The lemma, stated exactly

Let `alpha in R - Q`, `A_delta = T x [-delta, delta]` with `T = R/Z`, and let

    F(theta, r) = (theta + alpha + r, r + phi(theta, r)),   phi in C^4(A_delta),

be a **plongement** (embedding) of `A_delta` of that form with `||phi||_{C^4}` small, **having the
essential-circle intersection property**: every `C^0` embedded essential circle `C` in `A_delta`
meets `F(C)`. This is the hypothesis of the theorem actually used, h43 / Lazzarini-Marco-Sauzin 3.6;
144 11.2 refers to IV.5.3 for the reduction that uses it.

For a `1`-periodic `psi` put `C_psi := {(theta, psi(theta))}` and `f := Id + alpha + psi` (a lift
`R -> R`). A **translated invariant graph** of `F` with rotation number `alpha` is a pair
`(lambda, psi)`, `psi in W^{3,2}(T)`, `rho(f) = alpha` in `R` (the universal-cover rotation number,
not only mod 1), with

    F(C_psi) = C_psi + (0, lambda)        (equivalently  L_{-lambda} o F(C_psi) = C_psi).     (*)

Writing 11.3's equation (1) as `psi o f - psi = phi o G + mu` (`G(theta) = (theta, psi(theta))`),
(*) is `lambda = -mu`; the two are the same statement, and "the unique pair `(mu, psi)`" below means
the unique `(lambda, psi)` of (*). (`mu` is the graph translation, and `mu = -(mean of `phi` along
the graph against the invariant measure)`; r3-k6-herman-theorem-hypothesis-lambda-mu, section 1.)

**Lemma.** *Let `alpha` be irrational and `F` of the form above with the intersection property. Then
there is at most one pair `(lambda, psi)` with (*) and `rho(f) = alpha`.*

**Why `rho(f) = alpha` in `R` and not only in `R/Z`.** For `phi = 0`, `F(theta,r) = (theta+alpha+r,r)`
and every constant `psi = c` gives `f = Id + alpha + c`, `psi o f - psi = 0`, so `(lambda, psi) = (0,c)`
satisfies (*) for every `c in R`. Only `c = 0` has `rho(f) = alpha`. 103-104 states itself in the
universal cover exactly for this reason ("pour eviter des exemples comme `(theta,r) |-> (theta+r,r)`
puisque les courbes invariantes `{r=a}` et `{r=a+1}` ont le meme nombre de rotation mod 1").

**Reduction.** `psi in W^{3,2}(T)` embeds in `C^1(T)`, so `f = Id + alpha + psi` is `C^1` and
`Df = 1 + Dpsi > 0` because `|Dpsi| <= x gamma/(12 sqrt 5) < 1` (11.3, p. 176). So `f` is an
orientation-preserving circle **homeomorphism**, with lift satisfying `f(t+1) = f(t)+1`. Also
`psi'' in W^{1,2}(T) subset L^1(T)`, so `Df = 1 + psi'` is absolutely continuous, hence of bounded
variation: `f` lies in the class `C^{1+BV}` where Denjoy applies. Finally `|psi|_{C^0} < delta/2`, so
`C_psi subset A_delta` and `F(C_psi)` is defined (11.3 p. 177; r3-k6-herman-theorem-hypothesis-
lambda-mu, section 1).

**Route B (the general twist map).** If `F` is a homeomorphism of the whole cylinder `T x R` of the
form `F(theta,r) = (theta + r + b, r + phi(theta,r))` and is **not** assumed to have the intersection
property, the lemma still holds; the proof is the source's, with Steps 2 and 3 as in Sections 4B and
5 (joins S and D). 103-104 IV.5.10.1 states it under the extra hypothesis that `F_1|_{C_1}` is
`C^0`-conjugate to `R_alpha`; 144 5.4 discharges that hypothesis by Denjoy.

## 3. Step 1: the two graphs meet (printed, no join)

**Lemma MEET (`[H, III, 4.1.5]`, read).** *Let `f_1, f_2` be lifts of orientation-preserving circle
homeomorphisms with `rho(f_1) = rho(f_2) = alpha in R - Q`. Then `f_1 o f_2^{-1}` has a fixed point;
equivalently `f_1 = f_2` somewhere, so `C_1 cap C_2 != empty`.*

**Printed proof, in the source's two halves.**

- **4.1.1 (Arnold).** *If `f in D^0(T)` with `rho(f) = alpha in R - Q`, then `rho(R_lambda o f) =
  rho(f)` implies `lambda = 0`.* Together with 1.3 (`lambda |-> rho(R_lambda o f)` is continuous and
  non-decreasing, with `rho(R_lambda o f) -> +-inf`), the map `lambda |-> rho(R_lambda o f)` is
  **strictly increasing** across `alpha`, and `alpha` is attained once. Read.
- **4.1.3.** *If `f_1, f_2 in D^0(T)`, `rho(f_1) = rho(f_2) = alpha`, and `f_1` is `C^0`-conjugate
  to `R_alpha`, then `f_1 o f_2^{-1}` has a fixed point.* Proof: conjugate so `f_1 = R_alpha`; then
  `R_alpha o f_2^{-1}` has a fixed point iff there is `x` with `f_2(x) = x + alpha` -- which is
  `[H, II, 2.4]` for `f_2`. Read.
- **II.2.4.** *If `rho(f) = alpha` and `f` is a lift of an orientation-preserving circle
  homeomorphism, then `f(x) = x + alpha` for some `x`.* Proof: by (2.5), `|f - Id - alpha|_{C^0} <= 1`
  (a lift's displacement has oscillation `<= 1`); by (2.6), `alpha = rho(f) = int (f - Id) d mu` for
  the invariant probability `mu`, so `int (f - Id - alpha) d mu = 0`; a continuous `1`-periodic
  function of mean `0` vanishes somewhere. Read.
- **4.1.5, the corollary.** The printed proof: if `f_1 o f_2^{-1} - Id >= 0` and not `= 0`, then
  there is `lambda > 0` with `f_1 = R_lambda o f_2`, and `rho(f_1) = rho(R_lambda o f_2) = rho(f_2)`
  contradicts 4.1.1; the case `<= 0` is the same with `lambda < 0`. So `f_1 o f_2^{-1} - Id` changes
  sign, hence has a zero.

**Application.** For `f_i = Id + alpha + psi_i` with `rho(f_i) = alpha`, `f_1(theta_0) = f_2(theta_0)`
for some `theta_0`, i.e. `psi_1(theta_0) = psi_2(theta_0)`, so `C_1 cap C_2 != empty`. This is a
reading, not a join: the statement and both halves of its proof are printed, and the only outside
fact is (2.4)/(2.5)/(2.6), also printed.

**Correction of the previous draft (kept).** The previous version once asserted a self-contained
inequality `f_1^n(x) - f_2^n(x) >= n c` from `f_1 > f_2`. That claim is **false**: by (2.5) both
orbits stay within `1` of the line `x |-> x + n alpha`, so `f_1^n(x) - f_2^n(x)` stays in `[-2, 2]`
and cannot grow like `n c` (the scalar shadow is the program's
`the_difference_of_two_displacements_stays_bounded`). Order-comparable lifts of the same irrational
rotation number are not separated at rate `n`; the correct content is the printed 4.1.1/4.1.3 above.

## 4. Step 2: the translations agree (`lambda_1 = lambda_2`)

### Route A (the intersection property; elementary; no join)

**Fact (144 4.7, read).** *If the plongement `F` has the intersection property and translates the
graph `C` of a function `psi`, then `C` is invariant by `F`.*

*Proof.* `F(C) = C + (0, lambda) = graph(psi + lambda)`. The intersection property applied to the
essential circle `C` gives `C cap F(C) != empty`, i.e. `psi(theta) = psi(theta) + lambda` for some
`theta`, i.e. `lambda = 0`; then `F(C) = C`. ∎

**Application.** Each pair has `F(C_i) = C_i + (0, lambda_i)` and `C_i subset A_delta`, so the
intersection property gives `lambda_i = 0`. Hence `lambda_1 = lambda_2 = 0`. The worked case is 144
p. 208 (*"comme `F` a la propriete d'intersection, on a `c = 0`"*, `c` the graph translation). It is
the same fact as section 3 of
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md), applied
here to both curves at once. It needs no errant annulus, no end-preservation, no Denjoy. ∎

(This is why the 144 constants 11.10 Remarque 1 / 13.1 Remarque 1, whose `lambda` is the *multiplier*
`= 1`, are a different statement and are not used here; the multiplier is the constant of the
existence half, not of this uniqueness clause.)

This is exactly why the two toy maps of Section 6 that **fail** the intersection property are the
ones where `lambda` can be non-zero: the intersection property is what pins `lambda` to `0`.

### Route B (a general twist map without the intersection property; joins S and D)

This is the source's own route (103-104 IV.5.10.1), kept for the general statement. It is **not** the
route used above. Put `F_1 := L_{-lambda_1} o F`, so `F_1(C_1) = C_1` and
`F_1(C_2) = C_2 + (0, c)`, `c := lambda_2 - lambda_1`.

1. *If `c != 0` the graphs `C_2` and `F_1(C_2) = C_2 + (0,c)` are disjoint,* and the open annulus
   `A` they bound is claimed **errant** by `F_1` (`F_1^n(A) cap A = empty` for `n >= 1`). This is
   the one step the source states and does not prove. Write `U(Gamma)` for the component of
   `(T x R) - Gamma` above an essential circle `Gamma`. **End-preservation** of `F_1` gives
   `F_1(U(Gamma)) = U(F_1(Gamma))`; with `C^{(k)} := F_1^k(C_2)` the regions nest,
   `U(C^{(0)}) supsetneq U(C^{(1)}) supsetneq ...`, `A = U(C^{(0)}) - cl U(C^{(1)})`, and
   `F_1^n(A) = U(C^{(n)}) - cl U(C^{(n+1)}) subseteq U(C^{(1)})` is disjoint from `A` for `n >= 1`.
2. *`C_1 cap A = empty`.* Minimality of `F_1|_{C_1}` (join D) would send any nonempty open
   `C_1 cap A` back to meet `A`, contradicting errancy.
3. *Contradiction.* By Step 1, `d := psi_1 - psi_2` has a zero; and `F_1(C_1 cap C_2) subseteq
   C_1 cap (C_2 + (0,c))`, so `d = c` somewhere. `d` continuous on the connected circle then takes
   `c/2`, so `C_1 cap A != empty`, contradicting item 2. Exchanging `1, 2` gives `c = 0`.

**Where join S came from.** For 103-104's `F`, a homeomorphism of `T x R` of the form
`(theta + r + b, r + phi(theta,r))`, the second component `r + phi` tends to `+-inf` with `r`, so
**end-preservation is automatic from the form**; no collar is needed. 11.3 states `F` on the band
`A_delta` only, so the shells `C^{(k)}` leave the band and an extension is needed. That is join **S**
(the h4-k8 collar extension, Schoenflies), needed **only** if one insists on Route B for the band
map. Route A never leaves the band. So join S does not appear in this leaf's used proof.

## 5. Step 3: the graphs coincide (`C_1 = C_2`), and the precise input

With `lambda_1 = lambda_2 =: lambda` (Route A or B), both `C_1` and `C_2` are invariant under the
single map `F_1 = L_{-lambda} o F`. Take `p in C_1 cap C_2` (Step 1). Then `F_1^n(p) in C_1 cap C_2`
for every `n` (both are invariant). The theta-coordinate of `F_1^n(p)` is `f_1^n(theta_0)` read on
`C_1` and `f_2^n(theta_0)` read on `C_2`, hence those are **equal**, and the heights give
`psi_1(f_1^n theta_0) = psi_2(f_1^n theta_0)`. So `psi_1 = psi_2` on the `f_1`-orbit of `theta_0`,
and by continuity on its closure `Lambda := overline{f_1^n(theta_0) : n >= 0}`. (The scalar base step
is the program's `a_common_point_of_two_invariant_graphs_starts_a_common_orbit`.)

**The input is the no-wandering-interval property, and it is exactly equivalent.** Let
`Z := {theta : psi_1(theta) = psi_2(theta)}`, and `M` the (unique) minimal set of `f_1`. `Z` is
closed, nonempty, and `Z` contains `M`: `M` lies in the orbit closure of the common point `theta_0`,
on which `psi_1 = psi_2`; and `f_1(Z) subseteq Z`, because at `theta in Z` the invariance equations
`psi_i(f_i(theta)) = psi_i(theta) + phi(theta, psi_i(theta)) - lambda` have equal right sides, giving
`f_1(theta) = f_2(theta)` and `psi_1(f_1(theta)) = psi_2(f_2(theta))`, i.e. `f_1(theta) in Z`.

- If `f_1` has **no wandering interval** then `M = T`, so the orbit of `theta_0` is dense and
  `psi_1 = psi_2`. (If `M != T`, then `T - M` is nonempty open, and each component of `T - M` is a
  nonempty open interval whose `f_1`-images are pairwise disjoint, i.e. a wandering interval.)
- Conversely, if `psi_1 != psi_2` then `D := psi_1 - psi_2` is continuous and not identically zero, so
  some component `(a,b)` of `T - Z` carries a strict sign of `D`, with `D(a) = D(b) = 0`. Since
  `M subseteq Z`, `(a,b) cap M = empty`, so `(a,b)` lies inside a component `J` of `T - M`; and `J` is
  a **wandering interval** of `f_1`. So `psi_1 != psi_2` forces a wandering interval.

So `C_1 = C_2` holds **iff** `f_1` has no wandering interval. In the class of 11.3
(`psi in W^{3,2}`, `Df = 1 + Dpsi` of bounded variation), **Denjoy** supplies it: `f_1` is conjugate
to `R_alpha`, hence minimal, so `M = T`. That is join **D**, the named `sorry`, and it is the
only deep input of the whole proof.

**Why the Poincare/Birkhoff ergodic route does not replace Denjoy.** `f` is uniquely ergodic
(Poincare), so Birkhoff averages converge uniformly; the common orbit of Step 3 gives
`mu_1 = mu_2 =: mu` (the empirical measures of `theta_0` under `f_1` and `f_2` are the same sequence
of atomic measures and converge to both `mu_1` and `mu_2`). But `supp(mu) = M`, and the gaps of
`T - M` have `mu`-measure `0`: the ergodic argument sees `psi_1 = psi_2` on `M` (which the orbit
already gave) and **nothing on the gaps**. Hence unique ergodicity closes nothing past the
orbit computation; the gaps, i.e. the wandering-interval question, are genuinely the remaining
issue, and Denjoy is the input that settles it. This is the precise obstruction: uniqueness of the
translated curve, by this route, is the no-wandering-interval property.

## 6. Counterexamples, and what each pins down

1. **The end-swapper** `F(theta, r) = (theta + alpha + r, -r)`. It is a `C^inf` twist-form map,
   `F^{-1}(u,v) = (u - alpha + v, -v)`, homotopic to the identity **as a map**, but `det F = -1`,
   `g_r = -1 < 0`, and it swaps the two ends. Its translated curves are the circles `{r = a}`, with
   `lambda = -2a` and rotation number `alpha + a`; two share a rotation number only if `a` is equal,
   so it does not falsify the lemma -- it shows that **"homotopic to the identity" is the wrong
   hypothesis** for Route B (end-preservation is an input, join S), and it fails the intersection
   property (`{r = a}` meets `F({r = a}) = {r = -a}` only for `a = 0`), consistent with Route A.
2. **The drift toy** `F(theta, r) = (theta + alpha + r, r + eps)`, `eps > 0`. Area-preserving
   (`det = 1`), twist exactly one, and `T x {0}` is a translated essential graph with shift `eps`.
   But `F({r = a}) = {r = a + eps}` misses `{r = a}`, so the intersection property **fails** -- and
   indeed `lambda = eps != 0` here, showing Route A's hypothesis is exactly what forces `lambda = 0`.
   This is h43's toy; it also has no invariant essential curve (orbits drift `eps` a step).
3. **`phi = 0`, `psi = const`.** Lets every constant graph (`lambda = 0`) with rotation number
   `alpha + c`; only `c = 0` has `rho(f) = alpha`. Shows the universal-cover normalisation in the
   lemma is needed.

## 7. Joins made by reading (no program checks these)

- **D (Denjoy).** A `C^1` (hence `C^2`) circle diffeomorphism with derivative of bounded variation
  and irrational rotation number is conjugate to `R_alpha`; hence minimal, with no wandering
  interval. Read as a statement; quoted. Herman cites it as `[H, VI]`, and 144 4.5 and 5.4 derive the
  uniqueness of the translated curve from it, in the class `C^{1+BV}`. It supplies the density in
  Step 3. This is the named `sorry`.
- **T (reading of the sources).** 103-104 IV.5.10.1 (printed pp. 216-217, page images and OCR);
  Publ. IHES 49 II.2 and III.4 (pp. 20-22, 34-35, text); 144 4.5-4.7, 5.4, 11.2, 11.3, 11.10, 13.1
  (OCR). The proof above is a reconstruction to compare with the printed pages.
- **R (`R_alpha` is minimal).** Irrational rotations have dense orbits (Dirichlet); used to read
  "conjugate to `R_alpha`" as "minimal", and to name `M = T` in the no-wandering-interval case.
  Elementary; quoted.
- **S (the collar extension).** Only for Route B, and only for the band statement: the extension of
  the plongement to a whole-cylinder homeomorphism keeping the ends, of
  [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) (Lemma B; Schoenflies/Jordan/
  invariance of domain), read there. **Not used** by Route A, which is this leaf's proof.

## 8. What is not claimed

- The leaf does **not** prove Denjoy; it reduces the lemma to it and shows the reduction is exact
  (Section 5: `C_1 = C_2` iff no wandering interval). So the status is proved-conditional, not
  strictly closed.
- The leaf does **not** construct the "`=>`" direction: it does not exhibit a `C^1` (Denjoy-type)
  circle diffeomorphism with a wandering interval that is realised as a translated curve admitting a
  second distinct translated curve of the same rotation number. Whether `C^{1+BV}` (Denjoy) is
  *necessary* is the sharp open question; the sharp statement of the obstruction is Section 5.
- The existence half of 11.3 (Schauder-Tychonoff), the constants `(5, 0.154)`/`5/16`, `lambda = 1`,
  flux zero, and the transport to the exact return map are untouched. `mu = 0` is Step 2 of Route A
  here (the intersection property), the same fact as section 3 of
  [r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md).
- No earlier leaf, chemlean, or other worktree was touched; nothing was committed.

## 9. Checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-uniqueness-of-mu-psi.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-uniqueness-of-mu-psi.chem.py

The program's output (exact):

    Step 1 (graphs meet): printed [H,III,4.1.5] via 4.1.1 and 4.1.3; the previous draft's "gap >= n c" is FALSE
    Step 2 (lambda_1 = lambda_2): intersection property gives lambda_i = 0, elementary (join S dropped)
    Step 3 (C_1 = C_2): both graphs invariant; the orbit is dense unless f_1 has a wandering interval (Denjoy)
    uniqueness of (mu, psi): proved, conditional on Denjoy only
    h4-k6-herman-uniqueness-of-mu-psi.chem.py: not finished (15 theorems; resting 2 on sorry, 14 on assumptions)

and `--sorries` adds the single entry

    theorem 'denjoy_conjugacy_for_a_c1_bv_circle_diffeomorphism'
    to show: Denjoy: a C^1 circle diffeomorphism with derivative of bounded variation and irrational
    rotation number is conjugate to the rotation
    waiting for it: theorem 'uniqueness_of_mu_psi'

It stands for join **D**; join **S** is not used by this leaf's proof. No `sorry` was replaced by
finitely many cases; each names the step it stands for. No float run is used as proof. This leaf was
not run through the full-repo `ruff` / `pytest` / `general_theorem.chem.py --sorries` checks (the
final judge's).
