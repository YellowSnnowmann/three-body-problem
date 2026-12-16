# r3-k6-herman-qualitative-suffices: explicit constants are not needed

Round 3 leaf, serves k6-herman, kind reduction. Program:
[r3-k6-herman-qualitative-suffices.totum.py](r3-k6-herman-qualitative-suffices.totum.py)
(13 theorems, none false, 3 named `sorry`, 9 theorems resting on `given` assumptions).

**Verdict: proved-conditional, with three corrections to the task.** The reduction is true and short.
It rests on one published theorem (a `sorry`: its statement was read, its proof was not), on the
intersection property (open, unrelated to constants) and on an order-5 estimate (hand, not shown).
The task as worded is wrong in three places (section 5). This leaf edits no other file.

## Joins made by reading, and sources

Read means: I read the printed text of the statement. It does not mean I read or checked the proof.

| Source | Status | What was read |
|---|---|---|
| Herman, Asterisque 103-104 (1983), ch. IV, 5.1 to 5.4 | **statement read** from page images (PDF pages 200, 201; printed 197, 198) and OCR text. **Proof not read.** | Theorem 5.4 and Scolie 5.3 (sec 2). Intro p. 139 to 140; sec 3.5 (Markoff constant). |
| Herman, Asterisque 144 (1986), VII.11.3 | statement read in the leaves r2-g4-herman-statement-read (via arXiv 1507.02050 sec 3.6) and r2-g4-herman-second-source (page images). Not re-read here. Proof not read. | Form (3.54) to (3.56), C^4. |
| Yoccoz, Bourbaki 754 (Asterisque 206, 1992), sec 1.4 | statement read from OCR text (numdam). Digits garbled. | Translated curve theorem and its remark 2. Not relied on. |
| Fayad-Krikorian, Ann. ENS 42 (2009), Thm 3 and remarks 1 to 4 | statement read from the extracted text of the paper. Proof not read. | Sec 3. Not applicable. |
| Fejoz, *Introduction to KAM theory with a view to celestial mechanics* (2015/16), Thm 1 | statement read from the PDF. Proof not read. | Sec 3. Not applicable. |
| Fejoz 2004 (Ergodic Th. Dyn. Sys. 24) | **not read.** Seen only as a reference in the 2015 paper. | Nothing rests on it. |
| Moser 1962; Moser 1973; Russmann 1970 | **not read.** Quoted only through Herman's remarks (sec 3). | Nothing rests on them. |

Joins no program checks:

* **J1.** Herman 103-104 theorem 5.4 is true as printed (sorry `herman_translated_curve_theorem`).
* **J2.** The intersection property of the exact return map (sorry `intersection_property_of_the_return_map`; h43 joins E, A).
* **J3.** `||phi||_{C^5(A_1)} <= K p` for p <= 1 (sorry `phi_is_small_in_c5`; R1 to R3 of h43-herman-normal-form plus the order-5 case of the composition bound).
* **J4.** Hand step: the `beta`-Holder seminorm of `D^4 phi` is at most `2 ||phi||_{C^5}` (sec 4, step 3). The program checks the scalar case split only.
* **J5.** The OCR of Herman is accurate where I read digits. I checked the printed page image for 5.4 (the hypotheses `k >= 4`, `C1, C2 <= 1`, `2 >= delta >= gamma`). I did not re-check every other line.

## 1. The reduction, stated exactly

Let F_p be the return map in the chart (lambda, r) of h43-herman-normal-form:

    F_p(theta, r) = (theta + gamma0 + r, r + phi_p(theta, r)) on A_1 = T x [-1, 1],

gamma0 = (sqrt 5 - 1)/2.

**Lemma Q (qualitative).** Let T be any statement of this form:

> there is eps0 > 0, depending only on (gamma0, delta = 1, the class of F), such that if
> `||phi||_X <= eps0` and F has the intersection property on A_1, then F leaves invariant an essential
> circle which is a graph.

Suppose `||phi_p||_X <= K p` for 0 < p <= 1, with K independent of p. Then for
`p <= p0 := min(1, eps0/K)` the conclusion of T holds for F_p.

*Proof.* `K p <= eps0` (program: `a_qualitative_threshold_in_p`). One needs only the case e = 1 of
`p^e`, so no monotonicity of powers is used. For the real bound `phi = O(p^(N-3))` (sec 5), take N = 4. QED.

The lemma is trivial. All the content is in which theorems T exist, and with which norm X. That is
sections 2 to 4.

## 2. What Herman 103-104 IV.5.4 says

Printed page 198 (page image read). Notation: A_delta = T x [-delta, delta], T = R/Z.

> k >= 4 an integer, 0 < beta < 1, alpha of constant type with Markoff constant gamma, where
> gamma = inf over p/q, q >= 1 of q^2 |alpha - p/q| (sec 3.5, p. 160).
> There are constants C1, C2 <= 1, depending only on k + beta, such that: if 2 >= delta >= gamma and
> F(theta, r) = (theta + r + alpha, r + phi(theta, r)) on T x [-delta, delta] is of class C^(k+beta) with
> `||phi||_{C^(k+beta)(A_delta)} <= C1 gamma^2`, then there are a circle C, the graph of
> psi in C^(k-1+beta)(T), and lambda in R, such that F translates C by lambda, with
> `||psi||_{C^(k-1+beta)} + |lambda| <= C2 gamma^-1 ||phi||_{C^(k+beta)}`
> and the rotation number of L_(-lambda) o F on C is alpha.

Here "F translates C by lambda" means (5.1) `L_(-lambda)(F(C)) = C`, with `L_mu(theta, r) = (theta, r + mu)`.

Facts that matter:

1. **The form is exactly ours.** The first component is `theta + r + alpha` with no correction. The twist
   is exactly 1. No area form. Same shape as in h43.
2. **The norm includes order 0 and the Holder seminorm of order k.** It is not the "orders 1 to 4" norm of
   the LMS statement. `phi` must be small in sup norm too. h43 gives that (N1: C^4 norm including C^0).
3. **C1 and C2 are not given numerically.** They exist, depend only on k + beta, and are at most 1.
   So `eps0 = C1 gamma^2` is positive but unknown. This is what decouples G4 from the 0.2 to 0.6 percent
   gap of Herman 144: no table is used.
4. **The theorem does not use the intersection property.** It gives a *translated* circle. Herman's
   Scolie 5.3 b (sketch only) and the step below turn it into an invariant one.
5. **Required smoothness is k >= 4.** The introduction (p. 139) says "C^(3+beta)" and "r >= 3". Theorem 5.4
   as printed says `k >= 4`. The two disagree by one. I use the printed theorem: `phi` in `C^(4+beta)`.

**From translated to invariant (shown by hand and in the program).** F(C) is the graph of psi shifted by
lambda: F(C) = {(t, psi(t) + lambda)}. If F has the intersection property on A_delta and C lies in A_delta,
then F(C) meets C, so psi(t) + lambda = psi(t) for some t. So lambda = 0 and F(C) = C. Program:
`a_translated_graph_that_meets_its_image_is_invariant`.

**C lies in the strip.** `||psi||_C0 + |lambda| <= C2 gamma^-1 C1 gamma^2 = C1 C2 gamma <= gamma <= delta`,
using C1, C2 <= 1. Program: `the_circle_and_the_shift_stay_in_the_strip`. In the application the bound is
much smaller, since `||phi||` is tiny.

**The Markoff constant of gamma0, exactly.** With s = sqrt 5, `inf q^2 |gamma0 - p/q| = (3 - s)/2`,
about 0.382, attained at q = 1, p = 1. Proof: for q = 1 see `markoff_constant_of_the_golden_number_for_q_equal_one`.
For q >= 2 take the nearest p, so e = |q gamma0 - p| <= 1/2. Let v = |q gamma0' - p|, with
gamma0' = -(1 + s)/2. Then v <= e + q s, and `e v = |p^2 + p q - q^2|` is an integer, at least 1. So
`q e >= q/(1/2 + q s) >= 2/(1/2 + 2 s) > (3 - s)/2` (program:
`markoff_constant_of_the_golden_number_for_q_at_least_two`). The program uses only the interval
2.236 < s < 2.237, because the prover wants rational cases (`the_square_root_of_five_is_pinned`). The identity
`|p^2 + p q - q^2| = e v` is a hand step. (If p is not the nearest integer, e >= 1/2 and q e >= 1/2 > 0.382.)
This is sharper than the 1/4 of h43, which is a lower bound. Herman's theorem is printed with the exact
Markoff constant, so I use the exact one and avoid asking whether a lower bound is allowed.
Also `delta = 1` satisfies `2 >= delta >= gamma` (program: `the_strip_condition_delta_at_least_gamma_holds`).

## 3. The other statements, one by one

Each entry says whether it has the form of Lemma Q with finite smoothness.

**(a) Herman 144, VII.11.3 (LMS form).** Yes. `phi` in `C^4`, norm of orders 1 to 4 only, threshold
`c1 Gamma^2`, intersection property required. Finite smoothness `C^4`, the smallest of all. Its numerical
constants are disputed (r2-g4-herman-second-source), but Lemma Q does not use them: only `c1 > 0`.
It is the same author as (b). Its proof is unread. Statement read in two leaves, not here.

**(b) Herman 103-104, IV.5.4 with the step above.** Yes. `C^(4+beta)`, full norm. Constants existential.
Needs the extra step of sec 2 (translated to invariant). A genuine second statement: different theorem,
different proof (Schauder-Tychonoff fixed point, per Herman's intro p. 140; not read), no table.

**(c) Moser 1962, Russmann 1970, Moser 1973.** Not read. Herman's text (read, p. 139 and the chapter I
remark near p. 36) says: Russmann's translated curve theorem holds in `C^(3+beta)`; Moser's invariant curve
theorem follows from it; Moser's 1962 theorem, with Douady's thesis, is "the best possible"; and
`C^(3-beta)` fails (Herman ch. II, III). I recall that Moser 1962 first needed `C^333`. **I did not verify
that number, and nothing rests on it.** The classical Moser form is for *area-preserving* maps close to an
integrable twist map. Ours preserves a form `a(lambda, r) d lambda ^ d r` with `a` not constant, and the
first component loses its pure form if one normalises `a` to a constant. So the classical form needs an
extra step that h43 does not need, and it is not shown here. Not usable as it stands.

**(d) Fayad-Krikorian 2009, Theorem 3.** **No.** `F` is C^infinity. And it assumes that the circle
`T x {0}` is **already invariant** with Diophantine rotation number. G4 must prove that an invariant circle
exists, so this assumes the conclusion. Its remark 4 has the right shape (an `eps` uniform for
`||F - S_alpha||_k <= 1`, with `k` depending only on the Diophantine data) but still presupposes `Gamma_0`.
Their "nonzero twist" passage, which recovers Moser's twist theorem, I saw only as a quoted paragraph. Not read. Nothing rests on it.

**(e) Fejoz 2015, Theorem 1 (Herman's twisted conjugacy).** **No.** Real analytic Hamiltonian germs along a
torus, "H close enough to K^o", no return map, no strip, no intersection property. Our `phi` is `C^8` at
best (R1) and not shown analytic. Its smooth version is in Fejoz 2004, not read.

**(f) Yoccoz, Bourbaki 754, sec 1.4.** A neighbourhood of a completely integrable twist `L` in the `C^k`
topology, `k > 2 tau + 3` in remark 2 (OCR garbled). Form yes in spirit. But the normalisation of `tau`
is lost, so for the golden number `k` could be 4 or 6. If 6, it is out of reach (sec 4). It does not say
which topology on the non-compact annulus. **Unresolved. Nothing rests on it.**

So the list in the task shrinks to two usable statements, (a) and (b). (c) needs an unshown normalisation,
(d) and (e) do not apply, (f) is unresolved.

## 4. The weakest smoothness actually used

* **Route (a):** `phi` in `C^4(A_1)`, small in the norm of orders 1 to 4. This is what
  r3-k6-herman-c4-estimates-explicit provides (order 4, shown there by hand).
* **Route (b):** `phi` in `C^(4+beta)(A_1)` for one beta in (0, 1), small in the full norm.

Route (b) follows from `||phi||_{C^5}` small. *Step 3 (hand):* let g be a derivative of order 4 of
`phi`, and x, y two points of the strip at distance d (lift to R^2, which is convex). If d <= 1, then
`|g(x) - g(y)| <= ||Dg||_C0 d <= ||phi||_{C^5} d^beta`, since d <= d^beta for d <= 1 and beta <= 1. If d > 1,
`|g(x) - g(y)| <= 2 ||g||_C0 <= 2 ||phi||_{C^4} d^beta`. So the Holder seminorm is at most
`2 ||phi||_{C^5}`. Program: `the_holder_seminorm_of_the_fourth_derivative_is_bounded_by_the_c5_norm`
(scalar case split, with `d <= d^beta` given).

Is `C^5` available? From h43-herman-normal-form: `tau` and `b` are `O(p^N)` in `C^5`, `W = p^3 omega` is
`C^5` with bounded norm, the inverse chart is bounded in `C^5`, and the graph is controlled in `C^5`
(R3). `phi = p^-3 [W(lambda_+, T + tau) - W(lambda, T)]` is a composition of `C^5` maps. So `C^5` is
expected, with the one factor `p^-3`. But the composition bound is shown only to order 4 in
r3-k6-herman-c4-estimates-explicit. **The order-5 case is the sorry `phi_is_small_in_c5`.** The same
induction should do it; I did not do it. R1 gives `C^8`, so the binding limit is R3 (graph in `C^5`), not the
return map.

**Conclusion.**
* Route (a) uses `C^4`; route (b) uses `C^5` (one more derivative, plus the sup norm).
* Neither needs more than R3 provides, once the order-5 bound is done.
* The published optimum is `C^(3+beta)` (Herman, quoted; I could not read a statement with k = 3, and
  5.4 prints k >= 4). So there is slack of at least one derivative in what we use.
* Only the intersection property of the *one circle that comes out* is used in the lemma. h43 asks it of
  all essential curves, which is more than needed.

## 5. Corrections to the task

1. **"phi = O(p^N) for every N" is not what the chart gives.** `phi` carries one factor `p^-3` in the
   r-displacement (r3-k6-herman-c4-estimates-explicit sec 0, item 4): `||phi||_{C^4} <= C p^(N-3)`.
   It is still small for every `N >= 4`, which is all Lemma Q needs.
2. **"Any version of the twist theorem suffices" is false.** Of the six statements named, two apply
   directly (sec 3 a, b), one needs an unshown normalisation (c), two do not apply (d, e) and one is
   unresolved (f). A statement of the quoted form with `eps0` depending only on
   `(Gamma, delta, class of F)` does suffice, by Lemma Q. Few published ones have that form *and* give existence.
3. **Smoothness is not "C^4 for every route".** Route (a) needs `C^4`. Route (b) needs `C^(4+beta)`, and the
   `C^4` estimates of the earlier leaf do not give it.
4. **The intersection property is not qualitative.** It is not implied by smallness: the toy map
   `(lambda + gamma + r, r + eps)` has no invariant circle at all, however small `eps` is. G4 still
   needs h43 joins E and A and the flux join. Lemma Q only removes the constants.

## 6. What this leaf gives G4

* G4 can rest on a statement that has been read, with no numerical constant: Herman 103-104 IV.5.4
  plus the translated-to-invariant step (route b), or Herman 144 VII.11.3 with only `c1 > 0` (route a).
  The choice of `5.8, 0.081` or `14, 0.097` stops mattering.
* This is a second statement, but **not** an independent author. Both are Herman. Independence from
  Herman would need Russmann 1970 (not read).
* What stays open: J1 (proof of the theorem, unread), J2 (intersection property), J3 (order-5 estimate).

`--sorries` of this program lists three: `herman_translated_curve_theorem`,
`intersection_property_of_the_return_map`, `phi_is_small_in_c5`. I did not run `--sorries` on
`general_theorem.totum.py`, since no existing file changed.
