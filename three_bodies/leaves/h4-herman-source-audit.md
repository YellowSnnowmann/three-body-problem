# h4-herman-source-audit: the translated-graph application

Audit of [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md),
[h43-herman-normal-form](h43-herman-normal-form.md), and note 184 section 4.

**Verdict: the source-to-H43 application is proved below, conditional on the stated
normal-form and exactness joins. The constants in the old H43 file are not licensed.**
Herman's own theorem gives a *translated* graph without any intersection hypothesis.
The printed `(5.04,0.153)` pair conflicts with his displayed formulas; this audit uses the
recomputed conservative pair `(5,0.154)`. Exactness on that one output graph, with a one-signed
density on the whole swept region, forces the translation to vanish. Thus H43 does not
need the intersection property for every essential curve or smooth approximation of an
arbitrary Jordan curve. A `C^0` bound on `phi` is used only to keep the one output annulus
in the chart, not as a hypothesis of Herman's theorem. This is an application of Herman's
theorem, not a proof of it.

## Sources actually read

- M. R. Herman, *Sur les courbes invariantes par les diffeomorphismes de l'anneau*, volume
  II, **Asterisque 144 (1986)**, NUMDAM scan
  <https://numdam.org/item/AST_1986__144__1_0.pdf>. Read from the original scan and its
  text layer: VII.11.1--11.3 (printed pages 174--181), the strip condition on page 177,
  VII.11.10--11.11 (pages 187--190), and V.4.7 (page 36). In particular, the displayed
  formulas on the page images, not only OCR, were checked for the seminorm, translated-graph
  equation, constants, and `k`-vector.
- Lazzarini--Marco--Sauzin, arXiv:1507.02050, section 3.6, pages 68--69, and its application
  at the start of section 3.7. Read from <https://arxiv.org/pdf/1507.02050>.
- Note 184 sections 3--5 and the two H43 files named above: read in this worktree.
  [h42-exact-reduced-return](h42-exact-reduced-return.md) was read directly by the independent
  reviewer, including its canonical-lift/J6 argument; that claim is not taken from H43's old report.

The reference in the old H43 file and in LMS's bibliography to Asterisque 103--104 (1983)
is wrong for VII.11. That is volume I. The cited sections are in volume II, Asterisque 144
(1986). Herman's proof of VII.11.3 was **not** read in full and is **not** reproved here.
The theorem itself remains an external theorem join, now based on a first-hand reading of
its statement rather than on LMS's quotation.

## 1. What Herman actually states

Write `A_delta = T x [-delta,delta]`, and put

    N4(phi) = max over 1 <= i+j <= 4 of
              sup_(A_delta) |partial_theta^i partial_r^j phi|.

VII.11.1 calls this a **seminorm**. It has no `C^0` term. The theorem VII.11.3 says:
if `alpha` has Markoff constant

    g = inf_(q >= 1, p in Z) q |q alpha-p| > 0,

and `F : A_delta -> T x R` is a `C^4` embedding of the exact form

    F(theta,r) = (theta+alpha+r, r+phi(theta,r)),       phi in C^4(A_delta),

then there are `c,C2 > 0` such that `N4(phi) <= c g^2` implies the existence of
`mu in R` and `psi in W^(3,2)(T)` for which

    f = Id + psi + alpha,       rotation number(f) = alpha,
    F(theta,psi(theta)) = (f(theta), psi(f(theta)) + mu).       (T)

It also gives

    ||psi||_(W^(3,2)) <= C2 g^(-1) N4(phi),
    |mu| <= ||phi||_C0.

For `delta >= g`, the printed statement itself gives **c = 5.04, C2 = 0.153**. However,
VII.11.11 says `c` is rounded down and `C2` up, while the displayed VII.11.8--11.9 formulas
give the opposite inequalities at that pair. The exact certificate in
[r2-g4-herman-second-source](r2-g4-herman-second-source.md) proves both `C2 > 0.153` and
`5.04*C2 > 0.77` at Herman's `(x0,v0)=(0.77,5.04)`, even under the favourable reading of
`lambda_-`. Its independent reviewer read those formulas in the scan. This is a source discrepancy,
not a refutation of Herman's theorem. The formula chain and monotonicity join remain open.
No area preservation, exactness, or intersection property occurs in VII.11.3.
The image of `A_delta` need only lie in the cylinder `T x R`; it need not lie in `A_delta`
or in any smaller strip. The proof's side condition `delta/g >= 0.123` (page 177) keeps the
candidate graph in the domain, and is automatic when `delta >= g`.

V.4.7 independently states the same operational consequence used below: under the
intersection property, a translated graph is in fact invariant. The one-loop argument in
section 3 proves that consequence from exactness instead.

### What the numerical rows do and do not license

The pair `(14,0.097)` in LMS (3.6) is copied from VII.11.11.A.1. That row assumes both
`lambda = 1` and `k=(1/4,1/32,1/192)`. VII.11.1 allows the small `k`-vector for a function
**periodic in `r`**; for a general function on a bounded strip it allows only `k=(1,1,1)`.
The H43 normal-form `phi` is a difference of return-map quantities in the nonperiodic `r`
chart. Neither the normal-form file nor note 184 supplies `r`-periodicity. Hence the old
threshold `14 Gamma^2 = 7/8` has no support in the cited source.

Row A.2, `(5.8,0.081)`, uses the `lambda=1` formula. VII.11.10 remark 1 derives `lambda=1`
at the fixed point from the intersection property. That does **not** by itself show
`lambda=1` for every trial graph in the Schauder set used in the proof. This audit therefore
does not rely on A.2. The theorem's printed headline pair `(5.04,0.153)` needs neither the
periodic `k`-vector nor `lambda=1`, but its conflict with the displayed formulas means it is not
an uncontested licensed pair. Use instead the already recomputed conservative lambda-free pair
`(c,C2)=(5,0.154)`. This retains the formula transcription and monotonicity as named joins; it
does not assume the printed headline as an extra axiom.

LMS's last sentence in section 3.6 is consequently an unsupported application of A.1, not
a counterexample to Herman's theorem. Herman's constants are sufficient, not optimal; this
audit does not claim that `14` is false for every nonperiodic `phi`.

## 2. The golden-ratio strip meets the numerical hypotheses

Let `alpha = gamma0 = (sqrt(5)-1)/2`, `delta=1`, and let `g` be its exact Markoff constant.
The old H43 hand proof establishes `g >= 1/4`. Also `q=1,p=1` gives
`g <= 1-gamma0 = (3-sqrt(5))/2 < 1`. Set `Gamma=1/4`. Then

    delta >= g,       delta/g > 2.6 > 0.123,
    N4(phi) <= 5 Gamma^2  implies  N4(phi) <= 5 g^2.

At `Gamma=1/4` the conservative smallness demand is therefore

    N4(phi) <= 5/16 = 0.3125.                                    (S)

This replaces the unsupported `7/8`. It also implies
`|phi_theta|+|phi_r| <= 2 N4(phi) <= 0.625 < 1`, which is enough for the elementary
injectivity proof used by the later H4 seminorm leaf. Independently, H41's cylinder
homeomorphism and N2 give the embedding as in the old H43 file.

The normal-form file's form statement is exactly Herman's form: the first component is
`lambda+gamma0+r` with coefficient one and no further correction. Its R1--R3 estimates
make `N4(phi)` tend to zero, so (S) holds for sufficiently small `p` at fixed `d`.
No `r`-periodic extension is required.

For the output estimate, use `Gamma <= g`:

    ||psi||_W <= 0.154 g^(-1) N4(phi)
              <= 0.154*5 Gamma^2/g
              <= 0.77 Gamma.                                     (B)

The regularity is more than H43 needs. In one dimension `W^(3,2)` embeds in `C^2`, so the
output graph is `C^2`, and `f` is a `C^2` circle diffeomorphism, not merely `C^1`.

To see the graph's location without invoking an unread Sobolev source, use the Fourier
embedding checked in LMS comment 2 (and derivable directly by Parseval and
Cauchy--Schwarz):

    ||psi-mean(psi)||_C0 <= ||D^3 psi||_L2/(12 sqrt(210)).

Since `f=Id+psi+alpha` has rotation number `alpha`, `psi` has a zero. Indeed, if the
periodic function `psi` had a positive minimum `e`, telescoping the iterates would give
rotation number at least `alpha+e`; a negative maximum gives the opposite contradiction.
Consequently

    ||psi||_C0 <= ||psi||_W/(6 sqrt(210)).

With `Gamma=1/4`, (B) and `sqrt(210)>14` give

    ||psi||_C0 <= 0.1925/(6 sqrt(210)) < 0.1925/84 < 0.0023.     (G)

Thus the output graph and every vertical translate by `|mu| < 1/2` that matters below are
well inside `A_1` and the H43 chart `|r| <= 2`. The old, looser bound `0.0081` remains true.

## 3. The missing application implication, with all joins explicit

Assume the following, and nothing about arbitrary essential curves:

- **H.** Herman VII.11.3 as read in section 1, with the recomputed conservative pair `(5,0.154)`
  and the formula transcription/monotonicity joins named above.
- **N.** The H43 normal form on `A_1`: `F` is a `C^4` embedding of the exact form, and
  `N4(phi) <= 5/16`. The chart extends to `|r| <= 2` inside the working band. This is
  conditional on R1--R3 of the normal-form file and the invariant-surface construction.
  For the chart argument below, N also includes `||phi||_C0(A_1) <= 1/2`; the same R1--R3
  normal-form estimate supplies this after shrinking `p`.
- **E-one.** For the output loop `C` below, the section primitive `alpha_1` restricted to
  the invariant surface satisfies
  `integral_(F(C)) alpha_1 = integral_C alpha_1`.
  In the old notation this is the exactness join E, but only for one loop.
- **D.** On the open chart strip `|r| < 0.51`, `d alpha_1 = a dlambda ^ dr`, where `a`
  is `C^1` and has one sign. This strip contains the whole swept region `R` below, not merely a
  neighbourhood of `C`. Note 184's working-band estimate must supply this stronger statement.

Then `F` has an essential invariant `C^2` graph in `|r| < 0.0023`.

**Proof.** H and N give (T), (B), and (G). Let `C = {(theta,psi(theta))}`. By (T),
`F(C) = C_mu`, where `C_mu = {(theta,psi(theta)+mu)}`. If `mu=0`, surjectivity of the
circle diffeomorphism `f` gives `F(C)=C`, which is the desired conclusion.

Suppose `mu != 0`. The two graphs are disjoint and bound the elementary region

    R = {(theta, psi(theta)+s mu) : theta in T, 0 <= s <= 1}.

Herman's estimate `|mu| <= ||phi||_C0` and N give `|mu| <= 1/2`. Together with (G), this
puts `R` inside `|r| < 0.5023`, hence inside the chart. E-one says that the two boundary
integrals of `alpha_1` are equal. Stokes, or directly the fundamental theorem of calculus in the `(theta,s)`
coordinates, gives

    0 = mu * integral_R a(theta,psi(theta)+s mu) dtheta ds.

Since `mu != 0`, the double integral is zero. The integrand is continuous and nonzero of one sign,
while `R` has nonempty interior. This is impossible. Hence `mu=0`. QED.

Only the elementary change of variables above is used, not Jordan--Schoenflies, smoothing
of a continuous Jordan curve, the annulus between two arbitrary essential curves, or a
contraction-mapping argument. The cylinder separation argument after this step is the one
already written in H43: an essential compact graph separates the two ends, and a cylinder
homeomorphism preserving each end preserves the two complementary components.

### Alternative using the intersection property

If one instead assumes Herman V.4.7's intersection property, then (G) makes `C` an
admissible essential circle. Since `F(C)=C_mu`, the intersection property forces `mu=0`
immediately. This is shorter, but it keeps the difficult all-curves physical hypothesis.
The proof above is preferable for H43.

## 4. Chart and strip issues, settled

1. **Domain versus image.** Herman requires an embedding `A_delta -> T x R`, not a
   self-map of `A_delta`. The old file is right that no image-strip hypothesis is missing.
2. **Why the output equation makes sense.** The proof's `0.123` condition is precisely a
   graph-in-domain condition. Here it is also recovered quantitatively by (G).
3. **No `C^0` smallness in Herman.** `N4` excludes order zero. A vertical shift has zero
   seminorm and a nonzero translation `mu`, showing why (T) cannot in general be improved
   to invariance without exactness or intersection. H43 supplies exactness separately.
4. **The old larger-band fixes are unnecessary on the one-loop route.** No
   `|phi| <= 1/2` on `|r| <= 3/2`, and no smoothing into a larger band, is used. The
   weaker bound `|phi| <= 1/2` on `A_1` keeps the output annulus in the chart through
   `|mu| <= ||phi||_C0`. It is a join of this application, not a hypothesis of Herman.
5. **Regularity.** `C^4` suffices for Herman. The `W^(3,2)` output is `C^2`, and transport
   through the normal-form chart preserves that regularity.
6. **Area form.** Herman's existence theorem does not require one. The one-form and its
   nonzero two-form enter only after existence, to kill `mu`.

## 5. What remains open for H43 and H4

The unsupported A1/A2 constant applications are removed, and the printed A4 discrepancy is
bypassed by the conservative recomputation rather than treated as settled. The corrected
translated-to-invariant step is sound once D covers the whole swept region. The remaining joins
are real:

1. **Herman's theorem itself.** VII.11.3 is an external theorem whose proof was not
   reproved here. Nothing in this note changes that status.
2. **The physical normal form.** R1--R3, the invariant surface, the `C^4` estimate, and the
   chart remain hand/read joins. In particular they must yield the absolute bound (S) and
   the output-annulus bound `||phi||_C0(A_1) <= 1/2`, not merely an unexplained assertion
   that `phi` is small.
3. **Exactness on the output loop.** E-one is the sharp remaining dynamical input to
   invariance. Current H42 constructs a canonical real lift by integrating the turning rate and
   derives zero winding from it under J6, the nonzero component of the slice vector perpendicular
   to `L`. It does not carry the old re-rotation winding join J3. H42's other joins remain.
4. **Density.** The restricted two-form must be `C^1` and one-signed on the open strip
   `|r| < 0.51`, covering the whole swept region. This is still a hand estimate from note 184 and
   the graph approximation.
5. **H4's stronger uniformity and transport claims.** This fixed-`d` source audit does not
   prove `d`-uniform smallness, the exponential range in `d`, or transport from the graph
   map to the actual finite traverse. Those are separate open analytic obligations in the
   H4 core, not repaired by changing Herman's constants.

Accordingly, the old H43 conclusion is conditionally recoverable, but its stated reason
must change: use Asterisque 144 VII.11.3 with the recomputed `(5,0.154)`, threshold `5/16`, then
prove `mu=0` from one-loop exactness and the density sign on the whole swept region. Do not cite
LMS's `(14,0.097)`,
and do not describe Herman's theorem as reproved.

No chemlean file was added: the only new scalar checks are the displayed rational bounds,
and they do not justify a separate proof program. No existing proof was edited.
