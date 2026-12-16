# r2-g4-herman-statement-read: Herman's theorem, read, with the hypotheses as printed

Round 2 leaf for gap G4, serving [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md).
Kind: textbook. Program: [r2-g4-herman-statement-read.totum.py](r2-g4-herman-statement-read.totum.py)
(12 theorems, none false, 1 sorry: S).

**Verdict: reduced.** The statement is pinned and the four facts (i) to (iv) hold as read, with
one correction to (iv) taken from the sibling leaf. Every step that is ours is shown, in the
program or by hand below. One sorry is left: S, the theorem itself, whose proof was not read.

This pass goes further than the first in four ways:

1. **H1 (shown by hand).** The step "f - gamma has a fixed point", which LMS quote from Herman
   1979, is an elementary lemma. It is proved in section 4. It holds under either reading of
   "rotation number gamma".
2. **H2 (shown by hand).** The embedding constant 1/(12 sqrt 210) after (3.55), which LMS quote
   from Herman's IV.3.7, is exactly the Fourier constant. Euler's sum of k^-6 gives it. A cruder
   constant, 0.0067, needs only pi > 3 and it is enough for every use here.
3. **H3 (shown by hand).** Without the intersection property the theorem is **false**, however
   small phi is in C^0. A constant shift has no invariant graph at all. So fact (i) is not a gap
   in the hypotheses: the intersection property is what controls the C^0 part of phi.
4. **The constants.** The sibling leaf [r2-g4-herman-second-source](r2-g4-herman-second-source.md)
   read Herman's own table. It found that c1 = 14, C2 = 0.097 are Herman's entry A.1, which needs
   phi periodic in r. For a general phi Herman prints c1 = 5.8, C2 = 0.081 (A.2). I did not
   re-read Herman. I record this as a join by the sibling's reading. The checklist below carries it.

## Joins by reading, and sources

- Lazzarini, Marco, Sauzin (LMS), arXiv:1507.02050, section 3.6, pages 67-68: the theorem,
  comments 1 and 2, (3.53) to (3.56), and the bibliography entries [He01], [He02]. **Read** in this
  round, from the PDF text extracted with `pdftotext`. The proof is not in that paper.
- Herman, *Sur les courbes invariantes par les difféomorphismes de l'anneau*, chapter VII, 11.3 and
  11.11 A.1. **Not read by this leaf.** LMS cite it as "[He02] Vol. 2, Asterisque 103-104 (1983)".
  The sibling leaf r2-g4-herman-second-source read Asterisque 144 (1986, vol. 2). It reports that
  chapter VII is there and that "103-104" is a slip in LMS's bibliography. Its reading of the table
  11.11 A is quoted in section 6. Nothing here rests on that reading except the correction to the
  constants, which is marked so.
- Herman, Publ. Math. IHES 49 (1979), [He01], cited by LMS for "f - gamma has a fixed point":
  **not read.** Nothing rests on it any more, because H1 proves the step.
- Herman [He02] IV.3.7, cited by LMS for the embedding W^{3,2} in C^0: **not read.** Nothing rests on
  it any more, because H2 proves the step.
- Textbook facts, **not looked up**: Parseval's identity and Cauchy-Schwarz for Fourier series on
  T; the Hermite-Hadamard inequality (a convex g on [a, b] has g((a+b)/2) at most its mean); pi > 3;
  the intermediate value theorem; and, only for the exact LMS constant, Euler's sum
  1 + 2^-6 + 3^-6 + ... = pi^6 / 945.

Joins no program checks: **S** (the theorem is true as printed), **R1** (the meaning of
"embedding", section 3), and the hand steps **H1**, **H2**, **H3** (sections 4 and 5). The program
checks the scalar step of each.

## 1. The statement as read

Notation: T = R/Z, A = T x R, A_delta = T x [-delta, delta].

> **Theorem (Herman [He02]).** Assume delta > 0 and set A_delta = T x [-delta, delta]. Let
> gamma in R and Gamma > 0 satisfy
> 0 < Gamma <= inf over q >= 1, p in Z of q |q gamma - p|. (3.53)
> Then there exist two constants c1 > 0 and C2 >= 0 such that for any embedding
> F : A_delta -> A of the form F(theta, r) = (theta + gamma + r, r + phi(theta, r)),
> with phi in C^4(A_delta), satisfying the essential circle intersection property and
> max over 1 <= i+j <= 4 of ||d_r^i d_theta^j phi||_{C^0(A_delta)} <= c1 Gamma^2, (3.54)
> there is an **unique** function psi in W^{3,2}(T) and a diffeomorphism f in C^1(T) with
> rotation number gamma such that F(theta, psi(theta)) = (f(theta), psi(f(theta))), and we have
> ||psi||_{W^{3,2}(T)} <= C2 Gamma^{-1} max over 1 <= i+j <= 4 of ||d_r^i d_theta^j phi||_{C^0(A_delta)}. (3.55)
> If delta/Gamma >= 0.123 then c1 = 14 and C2 = 0.097 are suitable for any gamma
> satisfying (3.53).

LMS introduce it with: "The following statement is taken from [He02], VII.11.3 and VII.11.11.A.1."

Comment 1 (LMS): F has the **essential circle intersection property** when each simple essential
curve C in A_delta (homotopy equivalent to the circle {r = 0}) has F(C) meeting C. LMS add that
for their map this holds because it is symplectic and fixes a point. That is a remark about
their map, not a hypothesis.

Comment 2 (LMS): W^{3,2}(T) is the set of psi in L^2 with D^k psi in L^2 for 0 <= k <= 3, with norm
(||D^3 psi||_{L^2}^2 + |mean psi|^2)^{1/2}. It embeds in C^0, with
||psi - mean psi||_{C^0} <= ||D^3 psi||_{L^2} / (12 sqrt 210). "Since here f(theta) = theta + gamma +
psi(theta) is a diffeomorphism of the circle with rotation number gamma, one can prove that
f - gamma has a fixed point (see [He01])." So psi vanishes somewhere, and (3.56):
||psi||_{C^0} <= ||psi||_{W^{3,2}} / (6 sqrt 210).

## 2. The checklist (paragraph for the leaf h43)

*Replaces "statement read, not studied" in h43-herman-hypotheses-and-separation.*

**Statement read from Lazzarini-Marco-Sauzin 3.6 (proof not read; quoted there from Herman,
chapter VII, 11.3 and 11.11 A.1, which is in Asterisque 144 (1986), not 103-104 as LMS print).**
Hypotheses: delta > 0 and A_delta = T x [-delta, delta]; gamma real; 0 < Gamma <= inf over q >= 1,
p in Z of q|q gamma - p| (so gamma is of constant type and Gamma <= 1/2); F : A_delta -> A an
embedding of the exact form F(theta, r) = (theta + gamma + r, r + phi(theta, r)) with phi in
C^4(A_delta); F has the essential circle intersection property (every simple essential curve C in
A_delta has F(C) meeting C); and the maximum over 1 <= i+j <= 4 of ||d_r^i d_theta^j phi||_{C^0} is
at most c1 Gamma^2. Conclusion: a unique psi in W^{3,2}(T) and a C^1 circle diffeomorphism f of
rotation number gamma with F(theta, psi(theta)) = (f(theta), psi(f(theta))), and ||psi||_{W^{3,2}}
<= C2 Gamma^{-1} times that maximum. LMS print c1 = 14, C2 = 0.097 whenever delta/Gamma >= 0.123.
Herman's table, as read in the sibling leaf, gives these for phi periodic in r; for a general phi
use c1 = 5.8, C2 = 0.081 (same ratio 0.123), so the threshold at Gamma = 1/4 is 29/80, not 7/8.
Facts: (i) the C^0 norm of phi itself (i+j = 0) is not in the smallness hypothesis, and no C^0
bound could replace the intersection property: the shift (theta + gamma + r, r + c), c != 0, meets
(3.54) and has no invariant graph at all (H3); (ii) the twist coefficient is exactly 1 and the first
slot has no correction; (iii) no area form or symplecticity is assumed, only the intersection
property; (iv) phi in C^4 with derivatives of orders 1 to 4 at most c1 Gamma^2 is the whole
smoothness requirement; we keep C^0 smallness of phi only to stay in the chart. The graph then lies
in the strip: |psi| <= 0.0182 Gamma <= 0.148 delta, for any of Herman's three pairs of constants
(H1, H2).

## 3. The facts, checked against the text

**(i) No C^0 norm of phi.** The maximum in (3.54) runs over 1 <= i+j <= 4: orders 1, 2, 3, 4
(14 index pairs, program `the_derivative_orders_counted_in_the_maximum`). The pair (0, 0) is left
out. So (3.54) puts no bound on the size of phi itself. Section 5 (H3) shows the intersection
property is what does that job, and that nothing weaker would do.

**(ii) Exact form.** The first slot is theta + gamma + r: the coefficient of r is 1 (twist exactly
1), the shift gamma is exact, and no other term in theta or r appears. A map not of this shape must
first be conjugated to it. That is the job of the normal form leaf, not of the theorem.

**(iii) No area form.** The word "symplectic" appears only in comment 1, about LMS's own map. The
hypotheses have no two-form, no area, no exactness. They are: F is an embedding of the given form,
phi in C^4, the intersection property, and (3.54). For our map the intersection property must come
from area preservation with zero flux; that is the leaf r2-g4-stokes-intersection, not this one.
**R1** (by reading): "embedding" is not defined in the section. I read it as an injective map that
is a homeomorphism onto its image, C^4 because phi is. Nothing below uses more than injectivity
and continuity.

**(iv) C^4 and the threshold.** The only regularity named is phi in C^4(A_delta). The only size
condition is (3.54). No C^k with k > 4 and no analyticity. With LMS's numbers the threshold at
Gamma = 1/4 is 14/16 = 7/8; with Herman's A.2 numbers it is 5.8/16 = 29/80 (program
`the_threshold_for_the_note_gamma`).

**Other points the text settles.**

- **Gamma <= 1/2.** (3.53) at q = 1 and p the nearest integer gives it (program
  `gamma_capital_is_at_most_one_half`). So c1 Gamma^2 <= 7/2 always. Gamma > 0 forces gamma irrational.
- **Quantifiers.** Read literally, "there exist c1, C2" comes after delta, gamma and Gamma are
  fixed, so those constants may depend on them. Only the last sentence (delta/Gamma >= 0.123 gives
  fixed numbers for every gamma with (3.53)) is uniform. Anything we use must go through that
  sentence, so through delta >= 0.123 Gamma.
- **Uniqueness.** The statement says unique psi, among W^{3,2} functions. The old leaf dropped the
  word. Uniqueness among invariant curves of other regularity is not in this text.
- **f is better than C^1.** psi in W^{3,2} has D^2 psi continuous (the Cauchy-Schwarz step of H2,
  now with weights |k|^-2, shows that k^2 a_k is absolutely summable), so f is C^2. LMS say C^1. We use only C^1.

## 4. H1: f - gamma vanishes somewhere (the step LMS quote from Herman 1979)

**Lemma.** Let g : R -> R be continuous with g(x + 1) = g(x) + 1, and suppose that for some x the
limit rho = lim (g^n(x) - x)/n exists. Then h(x) = g(x) - x - rho has a zero.

*Proof.* h is continuous and 1-periodic, so it has a minimum and a maximum. Suppose h > 0
everywhere. Then h >= e for some e > 0. Put x_k = g^k(x). Then g^n(x) - x is the sum over
k < n of (g(x_k) - x_k) = rho + h(x_k), so it is at least n(rho + e). Dividing by n and letting
n grow gives rho >= rho + e, which is false (program `the_rotation_lemma_telescopes`). The case
h < 0 everywhere is the same with signs turned. So h takes both signs or is zero somewhere, and
the intermediate value theorem gives a zero. No monotonicity of g is used.

**Use.** The conclusion's first slot gives f(theta) = theta + gamma + psi(theta). psi is a
function on T, so g(x) = x + gamma + psi(x) satisfies g(x + 1) = g(x) + 1. psi is continuous by
H2. The rotation number is part of the conclusion, so the limit exists.

- If "rotation number gamma" means the rotation number of this lift g, the lemma gives psi(x0) = 0
  for some x0. That is the fixed point of f - gamma.
- If it is meant only mod 1, then g has rotation number gamma + m for an integer m, and psi - m
  vanishes at some x0. Then |m| <= |psi(x0) - mean psi| + |mean psi| <= K ||D^3 psi|| + ||psi||_W
  <= (1 + K) ||psi||_W. With K <= 0.0067 (H2), ||psi||_W <= 1.358 Gamma (section 6) and Gamma <= 1/2,
  |m| < 0.684, so m = 0 (program `the_lift_integer_is_zero`). Both readings give psi(x0) = 0.

Herman 1979 is no longer needed for (3.56).

## 5. H2: the embedding constant, and H3: no invariant graph under a shift

**H2.** Let psi be in W^{3,2}(T), with Fourier coefficients a_k. D^3 psi has coefficients
(2 pi i k)^3 a_k, so Parseval gives ||D^3 psi||^2 = sum over k of (2 pi |k|)^6 |a_k|^2. By
Cauchy-Schwarz, sum over k != 0 of |a_k| <= ||D^3 psi|| K, where K^2 = sum over k != 0 of
(2 pi |k|)^-6 = 2 S / (2 pi)^6 and S = sum over k >= 1 of k^-6. The Fourier series then converges
absolutely and uniformly to a continuous function equal to psi almost everywhere. Use it as psi.
So |psi(x) - mean psi| <= K ||D^3 psi|| for all x.

- With Euler's S = pi^6/945: K^2 = 2/(945 * 64) = 1/30240 = 1/(144 * 210), so K = 1/(12 sqrt 210),
  exactly LMS's constant (program `euler_sum_gives_the_lms_embedding_constant`).
- Without Euler: x^-6 is convex, so k^-6 is at most its mean over [k - 1/2, k + 1/2]. Hence the
  sum over k >= 3 is at most the integral of x^-6 from 5/2 on, which is (2/5)^5/5 = 32/15625. So
  S <= 1 + 1/64 + 32/15625 <= 1.018 (program `the_sum_of_inverse_sixth_powers_is_below_1_018`). With
  2 pi >= 6, K^2 <= 2.036/46656 and K <= 0.0067 (program `a_crude_embedding_constant`). LMS's
  constant is 0.00575, which fits under this bound.

**Graph in the strip.** The conclusion writes F(theta, psi(theta)), but F is only defined on
A_delta, and the text never says |psi| <= delta. It follows. By H1, psi(x0) = 0, so |mean psi| <=
K ||D^3 psi||, and ||psi||_{C^0} <= 2 K ||D^3 psi|| <= 2 K ||psi||_W. By (3.54) and (3.55),
||psi||_W <= C2 c1 Gamma. For all three of Herman's pairs (14, 0.097), (5.8, 0.081), (5.04, 0.153)
that is at most 1.358 Gamma. So ||psi||_{C^0} <= 0.0182 Gamma. With delta >= 0.123 Gamma this is at
most 0.148 delta < delta (program `the_invariant_graph_is_inside_the_strip_by_the_stated_constants`).
The sibling leaf reports that Herman's own reason for the ratio 0.123 is the same: to keep the
graph in the strip.

**H3. The intersection property cannot be dropped or replaced by C^0 smallness.** Take
F(theta, r) = (theta + gamma + r, r + c) with c != 0. Every derivative of phi = c is zero, so (3.54)
holds for every c1. Suppose a continuous psi and a homeomorphism f gave F(theta, psi(theta)) =
(f(theta), psi(f(theta))). Then psi(f(theta)) = psi(theta) + c for all theta. If c > 0, take theta0
where psi is largest. Then psi(f(theta0)) = max psi + c > max psi, which is impossible. If c < 0, use
the minimum (program `a_constant_shift_has_no_invariant_graph`). So the conclusion fails for every
c != 0, however small. This F also fails the intersection property: it moves each circle r = s to
r = s + c (program `a_constant_shift_has_no_essential_circle_intersection`). The theorem stays true;
the example shows that the intersection property is a real hypothesis. It carries the C^0 part
of phi that (3.54) leaves out. This matches what the sibling leaf reads in Herman: 11.3 without the
property gives a graph translated by mu, with |mu| <= ||phi||_{C^0}, and his 4.7 uses the property
to get mu = 0.

## 6. The constants: what LMS print and what Herman's table licenses

From the sibling leaf r2-g4-herman-second-source (its reading of Asterisque 144, 11.11 A, from page
images; **not re-read here**):

| Herman's case | needs | c1 | C2 | c1 C2 |
|---|---|---|---|---|
| A.1, r = 1 | phi Z-periodic in r, intersection property | 14.0 | 0.097 | 1.358 |
| A.2, r = 1 | general phi, intersection property | 5.8 | 0.081 | 0.470 |
| A.4, r = 1 | general phi, translated graph only | 5.04 | 0.153 | 0.771 |

All are for delta/Gamma >= 0.123 (A.4 is quoted for delta >= Gamma in 11.3). LMS print the first
line for any phi. In h43 the phi comes from a normal form on a strip and is not periodic in r. So
the checklist above says: use 5.8 and 0.081. The smallness then reads: derivatives of orders 1 to 4
at most 5.8 Gamma^2 (29/80 at Gamma = 1/4). Everything in sections 4 and 5 was checked for all three
lines, so the strip and the lift arguments do not depend on which line is right.

Is c1 = 14 false for a general phi? I found no counterexample, and have no reason to think there
is one. Herman's constants are sufficient, not sharp. But no source read supports it, so nothing
should rest on it.

## 7. What is not shown

- **S.** The theorem is true as printed, with c1 = 5.8, C2 = 0.081 for general phi (or 14 and 0.097
  for phi periodic in r). The proof is Herman's. Neither this leaf nor, by its own account, the
  sibling leaf read it. This is the only sorry in the program.
- **R1.** The meaning of "embedding" (section 3). Harmless: only injectivity and continuity are used.
- The step from the three-body return map to these hypotheses (normal form, intersection property
  from area and flux) belongs to h43 and its other leaves, not to this one.

`uv run totum three_bodies/leaves/r2-g4-herman-statement-read.totum.py`: not finished, 12
theorems, 1 resting on sorry, 7 on assumptions, none false. `--sorries` lists only
`herman_theorem_is_true_as_read` (S). Two changed bounds were tried in a scratch copy
(K <= 0.0065, |m| < 0.683). Both were rejected, as they should be.

## 8. Effect on the ranked gaps

Gap G4 (exact statement and the C^k needed) is closed as to the statement. The theorem needs C^4,
derivative orders 1 to 4, a threshold c1 Gamma^2 with c1 = 5.8 for our kind of phi, delta >= 0.123
Gamma, no area form, no C^0 smallness of phi, and the intersection property, which cannot be dropped
(H3). The two side steps LMS quote from other Herman texts are now proved here: the vanishing of
psi (H1) and the embedding constant (H2). So the graph lies in the strip by our own argument. G4
stays open only as to S, the proof of Herman's theorem.
