# r2-g9-t3: which thresholds a verifier must be able to read

Node g9-t3 (T3 of [LEAF_B.md](../../LEAF_B.md)), kind reduction. Program:
[r2-g9-t3-effective-thresholds.chem.py](r2-g9-t3-effective-thresholds.chem.py)
(21 theorems; 3 rest on sorry, 10 on assumptions; `--sorries` lists two).

## Status

**Reduced.** The statement as posed is stronger than T3 needs. Section 1 corrects it, and
sections 2 and 3 prove the corrected statement (hand proof, one textbook sorry). Round 3 adds
three things.

1. **A correction to round 2.** Round 2 marked four soundness thresholds "no" (ineffective).
   That label was too strong. "No" would mean that no computable majorant exists. By Theorem 2
   that is a claim about the dynamics, and nobody has shown it for any row. What was shown is
   weaker: the proof gives no value. The label is now **PI** (proof-ineffective). PI rows are open.
2. **Theorem 5 (section 4).** Take a constant whose only proof is "a continuous function on a
   compact set is bounded". If the function is an explicit expression (in `+ - * /` and square
   roots) defined near a rational box, the constant is effective. The bound has a decidable
   certificate, a finite box cover checked in rational interval arithmetic. That such a cover
   exists is shown by compactness, but this is on the completeness side, where existence is
   enough (Theorem 3).
3. **H-AVG reduced (section 5).** The Kepler primitive `W` of the averaging leaves has a closed
   form. It is a trigonometric polynomial of degree 3 in the eccentric anomaly, checked by exact
   algebra for every `e`. So `W` is an algebraic function of the phase point `(q, u)`, and
   Theorem 5 applies to `C_W`, `C_W'` and `L_M`. `C_W <= 196` is computed and checked. Note that
   `C_W` was never the obstacle: `|W| <= (P/2) sup|g|` already gives a value. `C_W'` and `L_M` are
   effective by Theorem 5 and the closed form, given the hand joins J9 and J10. Their values are
   not computed. H-AVG is no longer ineffective. What remains is a finite computation.

The table (section 6) classifies thresholds. It is a reading of other leaves, not a proof about
the dynamics: a "yes" row is only as good as the leaf it points to, and I did not audit those
proofs. Nothing here shows that a certificate exists for any start. That is the open half of T3.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. Theorem 2 (section 3) is a dovetail argument. In the program it is the sorry
  `computable_majorant_iff_covering_recogniser`. Textbook recursion theory.
* J2. The threshold formula of `r2-g1-drift-bootstrap-nohit` section 1 is copied into the program.
  That it is a threshold for the drift lemma is that leaf's claim (sorry
  `bootstrap_S_star_is_a_threshold`).
* J3. Every row of the table in section 6 is by reading, and says what the cited leaf says.
* J4. "Domain", "witness" and "V decidable" are as in t2-finite-checkability section 4 and Theorem 6.
  A witness is a finite list of rationals, and V halts on every pair with an explicit bound.
* J5. `W = (P/2 pi)(G(l0) - mean_l G)`, with `G` a primitive in the mean anomaly `l` of
  `g = q q^T - Mbar`. Integration by parts, section 5. A float quadrature at `e = 0.3, 0.6, 0.9`
  agrees to 1e-10 (a guess, not a proof).
* J6. Kepler's orbit in the eccentric anomaly: `q = a (cos E - e, beta sin E)` in the perifocal
  frame, `beta = sqrt(1 - e^2)`, `dl = (1 - e cos E) dE`. Textbook.
* J7. The charts `t = tan(E/2)` and `u = cot(E/2)` on `[-1, 1]` cover the circle
  (`E` in `[-pi/2, pi/2]` and `[pi/2, 3 pi/2]`).
* J8. The completeness half of Theorem 5 (compactness, section 4) is by hand. The program
  implements only the soundness half, the verifier.
* J9. Rotation equivariance: `W(R x) = R W(x) R^T`, and the same for `D_u W`. So the norms
  depend only on `(a, e, E, kappa)`.
* J10. The elements `(a, b, s, cos E, sin E)` are algebraic in `(q, u)` with nonzero
  denominators on K (section 5). Standard formulas, not checked by a program.

Sources and read status.

| Source | Status |
| --- | --- |
| LEAF_B.md, T3 row and the table of "P, O and termination" | read |
| three_bodies/leaves/README.md | read |
| t2-finite-checkability-of-witnesses.md: status, sections 2, 4, 6, 7, 8 | read |
| r2-g9-t3-coverage-reduction.md: sections 1 to 5 | read. Its J3 (Chazy trichotomy) is a hypothesis there. |
| r2-g9-t3-flow-computable.md: status, joins, section 0 | read. Proofs of sections 2 to 7 not read. |
| t2-dovetail-semidecision.md: header and statement of D | read. Not used beyond the schedule. |
| t1-hypothesis-ledger.md | grep only. Not read. Nothing rests on it. |
| r2-g1-drift-bootstrap-nohit, r2-g1-drift-uniform-S-star | statement and constants read. Proof of the bootstrap not read. |
| r2-g1-drift-averaging-remainder-h3 sections 1, 4, 5, 7, 8 | read (round 3). Its notation `b`, `s`, K and range are used in section 5. |
| s1-averaging-remainder-many-revolutions section 5 | read |
| r2-g6-r-spin-slack-one-sided-leg (status, section 7), r2-g6-r-ch-exponent-chain (status, section 8) | read in part |
| r2-g5-p2-equality-as-exact-energy-integral section 1, p3-strict-limit-clearance sections 1 to 4 | read |
| r2-g8-o-sitnikov-statement (Q1), r2-g8-o-lam-boxes (header, section 0) | read in part |
| p3-limit-binary-exists, o6, r1, s1-spin | header and the lines quoted. Proofs not read. |
| Notes 125, 132, 143, 39, 38, 87 | **not read.** Quoted only through the leaves above. |
| Moore (interval analysis), Moser, Alekseev, Kohlenbach (proof mining), Kreisel | **not read, not used.** Named only to place the problem. Theorem 5 is proved here, not taken from Moore. |

Floats: the grid guesses in section 5 and the quadrature of J5 are guesses. No float is compared
in the program.

## 1. The statement, and what is wrong with it

Asked: for each format (S, R, M, P1 to P3, O1 to O3), "for every x in the domain there exist
constants computable from x (radii, margins, step counts)". Also, every "for all sufficiently
large or small delta" in a soundness proof has an explicit threshold or a finite recognising
procedure.

Two things are mixed. They have different answers.

* **Completeness side.** "For every x in K there is a witness w with V(x,w)", where V is a decidable
  predicate that reads the constants *from w* and checks them. The constants may come from a
  compactness argument. They need not be computable. By Theorem 3 they are computable from x
  anyway, by search, once V is decidable and the claim is true.
* **Soundness side.** "If V accepts (x,w) then the conclusion holds." A threshold here is part of
  the code of V. If it is not computable, V is not a program, and nothing is certified.

So the requirement is right for the soundness side. As an extra demand on the completeness side
it is **ill-posed**: there it asks for a computable modulus (a bound on the size of w in terms of
x). A modulus gives a running time, but it is not part of Sigma_1 membership. T3 needs only that
the search halts on every x of the kind.

**Corrected statement.** For each format F with verifier V_F:

* (E1, soundness) every threshold delta* that the soundness proof of V_F needs has a computable
  majorant rho (a partial computable function with rho(d) >= delta*(d) on the data d that V_F
  reads), and V_F tests delta >= rho(d). Equivalent forms are in Theorem 2.
* (E2, completeness) nothing beyond existence. A computable modulus, if wanted, is a separate
  statement (a time bound).

## 2. What recognition needs

Data d is a finite string of rationals (masses, a_lo, a_hi, da, eta, h_max, ...).
W(d, delta) is the statement "the conclusion holds for d at level delta". All soundness lemmas in
the repo have the shape of the lemma below, so W is monotone in delta.

**Lemma (shape).** If W(d, delta) and delta' >= delta then W(d, delta'). The threshold is
delta*(d) = inf of the delta with W(d, delta), when W(d,.) is non-empty.

**Theorem 1 (a computable majorant gives a decidable sound test).** Let rho be partial computable
with rho(d) >= delta*(d) for d in Y. Let V(d, delta, n) say: rho halts on d within n steps with
value at most delta. Then V is decidable. If V(d, delta, n) then W(d, delta). For every d in Y
there are (delta, n) with V(d, delta, n).

*Proof.* Step-bounded runs of a fixed program are decidable. If V holds then
delta >= rho(d) >= delta*(d), so W(d, delta) by monotonicity. For d in Y, rho(d) halts in some n
steps, and delta = rho(d) does it. QED. (Fuel n is carried in the witness, as in t2 Theorem 6.)

## 3. No free lunch, and no cost on the completeness side

**Theorem 2.** Let Y be a set of data on which delta* is defined. These are equivalent.

* (a) There is a partial computable rho, defined on Y, with rho(d) >= delta*(d).
* (b) There is a recursively enumerable relation R(d, delta) with R(d, delta) implying W(d, delta),
  and for every d in Y some delta with R(d, delta).

*Proof.* (a => b) is Theorem 1. (b => a): enumerate R by a fixed dovetailing; rho(d) is the delta
of the first pair (d, delta) listed. It halts on Y. W(rho(d)) holds, so rho(d) >= delta*(d). QED (J1).

*Reading.* If the threshold of a soundness lemma has no computable majorant on Y, then no verifier
can certify the conclusion for every d in Y, proof-carrying or not. *Conversely, and this is the
point of round 3*: "the proof uses compactness" does **not** mean "no computable majorant". The
true threshold may have one even if the proof does not show it. To mark a row "no" one must
prove that no r.e. sound recogniser covers Y. That has not been done for any row.

**Theorem 3.** Let V be decidable and K a set of starts. These are equivalent.
(a) For every x in K there is a w with V(x, w). (b) There is a partial computable w_K, defined on
K, with V(x, w_K(x)) for x in K.

*Proof.* (b => a) is clear. For (a => b), let w_K(x) be the first w, in a fixed order, with
V(x, w). Each test ends, and the search halts on K by (a). QED.

**Proposition 4 (rational tests).** Cube roots and square roots in a threshold cost nothing.
The program proves `S >= D^(2/3)` iff `S^3 >= D^2` (for S, D >= 0), and
`S >= (4 C_L / j)^(2/3)` iff `S^3 j^2 >= 16 C_L^2` (the S_0 of r2-g1-drift-uniform-S-star). A sound
test may replace a root in a numerator by a rational above it and one in a denominator by a
rational below it. On a sample, the rounded threshold of r2-g1-drift-bootstrap-nohit gives a test
that accepts S = 10^12 and refuses S = 14 at precisions 10^-6 and 10^-12. This checks only that
the arithmetic runs. Whether 10^12 is large enough is that leaf's claim (J2).

## 4. Theorem 5: compactness constants of explicit functions are effective

**Expressions.** Built from variables, rational constants, `+`, `-`, `*`, `x^2`, `1/x` and
`sqrt`. Let B be a box with rational corners. The expression f is *defined near B* if there is an
open U containing B on which every `1/x` has a nonzero argument and every `sqrt` a positive one.

**Natural interval extension.** F_k(X) for a rational box X evaluates f in interval arithmetic:
exact rational intervals for `+ - * x^2 1/x`, with `1/Y` refused if 0 is in Y. `sqrt` rounds
outward to the grid 10^-k and is refused if the lower end is not positive.

**The verifier.** Cert(f, B, c, w) holds when w is a finite bisection plan of B together with a
precision k, every leaf box X of the plan has F_k(X) defined, and F_k(X) lies inside [-c, c]. The
boxes are rebuilt from the plan, so they cover B by construction. Cert is decidable: it takes
finitely many rational operations.

**Theorem 5.** (i) *Soundness.* If Cert(f, B, c, w) then |f| <= c on B.
(ii) *Completeness.* If f is defined near B and c > max_B |f|, then some w has Cert(f, B, c, w).
(iii) So the threshold "c >= sup_B |f|" has a computable majorant: search w and c in a fixed
order (Theorem 3). It halts on every such f by (ii).

*Proof of (i).* Inclusion: if F_k(X) is defined, then f(X) is inside F_k(X). This is by induction
on f. Sums and squares are direct. Products: x y lies above the least of the four corner
products (theorem `interval_product_encloses`, which takes cases on the signs). The upper bound
is the same argument applied to -y. Reciprocals: for `0 < yl <= y <= yh`, `1/yh <= 1/y <= 1/yl`
(theorem `interval_reciprocal_encloses`, and the mirror case). Square roots: outward rounding
keeps the true root between the rounded ends. The leaf boxes cover B. QED.

*Proof of (ii)* (J8, by hand). Step 1, convergence: for each x in B and each eps > 0, there are
r > 0 and k0 such that, for every box X inside the sup-norm ball of radius r about x and every
k >= k0, F_k(X) is defined and lies in [f(x) - eps, f(x) + eps]. By induction on f. For a
variable, X lies in [x - r, x + r]. For `+`, `*` and `x^2`, the interval ends are sums and products
of the argument ends, and these are continuous, so they tend to the value at x. For `1/y`, the
value y(x) is nonzero (x is in U). So for small r the argument interval misses 0, and its ends
1/yh, 1/yl tend to 1/y(x). For `sqrt`, y(x) > 0, so the lower end is eventually positive. The
rounded ends are within 10^-k of the true roots of the ends, and the root is continuous.
Step 2, compactness: put eps = (c - max_B |f|)/2. The open balls of radius r_x/2 about each x in
B cover B. Take a finite subcover x_1, ..., x_m, and put lambda = min r_i/2 and k = max k0_i. Let X
be a box in B of sup-diameter below lambda, and y a point of X. Then y lies within r_i/2 of some
x_i, so X lies within r_i of x_i. So F_k(X) lies in [-|f(x_i)| - eps, |f(x_i)| + eps], inside
[-c, c]. Bisect B uniformly until every box has diameter below lambda. That plan passes. QED.

*What this does.* lambda is found by compactness and need not be computable. That does not
matter: (ii) is a completeness statement about the certificate, and Theorem 3 needs only
existence. The verifier uses (i) alone. So a constant of the form "sup of an explicit expression
over a rational box" is effective, whatever its proof. This settles every compactness row of the
table whose function can be written as such an expression. That is why the closed form of
section 5 matters. Before it, `W` was defined through the Kepler flow `Phi_tau`, an ODE solution,
and Theorem 5 did not apply to it.

*Limits.* (a) The expression must be defined *near* B, not just on B. A constant whose function
blows up at the edge of the box (as `D_u W` does at `e = 1`) is not covered. (b) Nothing bounds the
size of the cover: no modulus. (c) Theorem 5 is not a statement about perturbative thresholds
(Moser) or descent arguments (note 125). Those are not the sup of one explicit function.

The program implements the verifier for trigonometric polynomials in `E`, with coefficients
polynomial in `e` and `beta`, using the charts J7 (`box_cover_check`). It also has a search that
finds plans (`find_plan`), and the verifier rechecks every plan the search returns. As a check of
the verifier, it refuses a bound below the float guess of the supremum.

## 5. H-AVG: the Kepler primitive in closed form

Setting of r2-g1-drift-averaging-remainder-h3 section 4: K is `a in [1/2, 2]`, `e in [1/20, 19/20]`,
`kappa in [1/4, 1]`. Also `g = q q^T - Mbar`, `W(x) = (1/P) int_0^P tau g(Phi_tau x) dtau`, and
`P = 2 pi sqrt(a^3/kappa)`.

**Step 1 (J5).** Let `theta = 2 pi tau / P`, and let G be a primitive of g in `l`. Then
`int_0^(2 pi) theta G'(l0 + theta) dtheta = 2 pi G(l0) - int G = 2 pi (G(l0) - mean_l G)`.
Here G is periodic because g has mean zero. So `W = (P/2 pi)(G(l0) - mean_l G)`, and any
constant added to G cancels.

**Step 2 (J6, program).** In the perifocal frame with `a = 1`, put `x = cos E - e` and
`y = beta sin E`. Write `h_ij = (q_i q_j - Mbar_ij)(1 - e cos E)`. In `Q[e, beta]`, with
`beta^2 = 1 - e^2`, so for every `e`, the program checks the following.

* The time means are `Mbar = diag(1/2 + 2 e^2, (1 - e^2)/2)`, with zero off the diagonal
  (`time_means_of_the_kepler_orbit`). This confirms the mean tensor that the h3 leaf quoted from
  note 87.
* `h` has no constant term, it has degree 3, and the primitive below differentiates back to `h`
  (`integrand_has_zero_mean_and_primitive_is_exact`):

      G_xx = (e^3 - 9e/4) sin E + (1/4 + e^2/2) sin 2E - (e/12) sin 3E
      G_xy = (5/4) e beta cos E - (beta/4)(1 + e^2) cos 2E + (e beta/12) cos 3E
      G_yy = (1 - e^2) [ (e/4) sin E - (1/4) sin 2E + (e/12) sin 3E ]

* `mean_l G` is zero except `mean_l G_xy = -(5/8) e^2 beta` (`mean_of_the_primitive`).

So, with `Phat = b/e` and `Qhat = shat x Phat`:

    W = sqrt(a^3/kappa) a^2 [ G_xx Phat Phat^T + (G_xy + (5/8) e^2 beta)(Phat Qhat^T + Qhat Phat^T)
                              + G_yy Qhat Qhat^T ].

**Step 3: C_W, explicit.** `|cos kE|, |sin kE| <= 1`, `0 <= beta <= 1`, and
`|G(l0) - mean G| <= 2 sup |G|`. The Frobenius norm bounds the operator norm. Also
`sqrt(a^3/kappa) <= sqrt(32) <= 6` and `a^2 <= 4`. Together these give
`C_W = 48 (B_xx + 2 B_xy + B_yy)`, where B is a bound on sup |G|. There are two ways to get B.

* Coefficient sums at `e <= 19/20` give `C_W <= 401` (`explicit_C_W`, exact).
* A checked box cover proves `sup|G_xx| <= 7/4`, `sup|G_xy| <= 1` and `sup|G_yy| <= 1/3` on all of
  K, and so `C_W <= 196` (`sharper_bounds_by_a_checked_cover`, `sharper_C_W`). Float grid guesses
  of these sups are 1.728, 0.933 and 0.292.

Honest note: the trivial bound `|W| <= (P/2) sup|g| <= pi sqrt(32) * 6.5 * 4` (about 460, using
`|g| <= r^2 + |Mbar| <= a^2 ((1+e)^2 + 1/2 + 2 e^2)`) was always explicit. So, for `C_W` alone,
"not explicit" in the averaging leaves was an omission, not an obstacle. Also, `W` stays bounded
as `e -> 1` (the coefficient sums at `e = 1` are finite: 49/12, 11/6 and 7/6). What fails at
`e = 1` is smoothness, so the trouble is in `D_u W`, not in `W`.

**Step 4: C_W' and L_M are effective (J9, J10).** On K the elements are algebraic in `(q, u)`:

* `r = sqrt(q.q)`, `1/a = 2/r - u.u/kappa`, `s = q x u`, `b = u x s/kappa - q/r`, `e = sqrt(b.b)`;
* `cos E = (1 - r/a)/e`, `sin E = (q.u)/(e sqrt(kappa a))`, `Phat = b/e`, `shat = s/sqrt(s.s)`.

The denominators are `r >= 1/40`, `e >= 1/20`, `a >= 1/2`, `kappa a >= 1/8` and
`|s|^2 = kappa a (1 - e^2) >= 39/3200` on K. Each stays nonzero on a neighbourhood of K. By Step 2,
`W` is a polynomial in these. So `D_u W` is an explicit expression in the sense of section 4 (formal
differentiation keeps the class: `d sqrt(y) = dy / (2 sqrt(y))`). By J9, `sup_K |D_u W|` is the sup
of that expression at the normal-form points `q = a (cos E - e, beta sin E, 0)`,
`u = sqrt(kappa/a) (-sin E, beta cos E, 0)/(1 - e cos E)`. In the charts J7 this is a box in
`(a, e, t, kappa)`, and `1 - e cos E >= 1/20` there. Theorem 5 applies, so `C_W'` has a decidable
certificate. The same holds for `L_M`: by Step 2,
`Mbar = a^2 [ (1/2)(I - shat shat^T) + 2 b b^T - (1/2)(shat x b)(shat x b)^T ]`, a polynomial in
`(a, b, shat)` (checked here only in the perifocal frame, by Step 2). Its derivative is bounded on
a box around K by Theorem 5. Whether the h3 leaf's path stays where that box bound applies is
that leaf's business.

**Result.** H-AVG as stated in round 2 ("today only existence, by compactness") is **resolved as
effective**: the averaging constant C has a computable majorant. That rests on J5, J9, J10, and on
the h3 leaf's own assembly being explicit arithmetic in `C_W, C_W', L_M` and the note-87 constants
(read there). What is not done is evaluating `C_W'` and `L_M`. That is a finite job: a 4-dimensional
box cover of `|D_u W|`, which the verifier of this file would check once the expression is coded.
It is listed as a sub-lemma.

## 6. The table

Columns: **format** (node of LEAF_B.md); **threshold**; **side** (S soundness, C completeness);
**effective** (yes, PI, open; "n/a" when the item is not a threshold of V); **where**.
PI means that the proof gives no value, and effectivity is open. "Proved" means proved in the
cited leaf, to the status that leaf gives.

| Format | Threshold | Side | Effective | Where proved or stated |
| --- | --- | --- | --- | --- |
| A (start) | sign of E; equality test | S | yes | a1 (hand), a2, a4: decidable. No bit-size bound (a4). |
| S1 | section radius S* of the drift lemma DR, single trip, three far bodies | S | yes, if the leaf is right | r2-g1-drift-bootstrap-nohit section 1, explicit. Rational test in Prop. 4. Bootstrap proof not read. |
| S1 | S* = 10^12 of s1-spin in its range | S | yes (in range) | s1-spin-and-energy-drift (Range line). |
| S1 | S*(H) for general h bound, general range | S | open | r2-g1-drift-h-and-outer-bound-uniform; may be closed by h_max in bootstrap-nohit. Not reconciled. |
| S1 | `C_W` of the averaging primitive | S | **yes, value 196** | here, section 5 (exact algebra and a checked cover; J5, J6, J7). |
| S1 | `C_W'`, `L_M`, hence C of `C S^-5/2` | S | **yes (Theorem 5); value not computed** | here, section 5 Step 4 (J9, J10). Was "no" in round 2. |
| S1 | tidal force and potential constants | S | yes | s1-tidal-force-and-potential-bounds-general (one Taylor sorry). |
| S1 | launch-set test; grazing band | S | yes; band fails the test | s1-compact-launch-set-interval-validation (index). |
| S2 | validated chain constants M, C, D, h, B | C | PI, not needed; Theorem 5 would apply if the vector field bound is on a box | t2 Theorem 2. V checks the chain (t2 Theorem 6). |
| S2 | window T and level S of the finite cover | C | PI, not needed | r2-g3-s2-finite-cover-good-S. |
| S2 | change-of-pair constant | S | yes | s2-jacobi-change-map (golden ratio). |
| S2 | hysteresis dwell time | S | yes | s2-hysteresis-dwell-time. |
| S2 | tail barrier exists for the compact tail | C | open (existence) | t2 L3. |
| S2 | flow computable, uniformly in x | C | yes (semi); modulus open | r2-g9-t3-flow-computable section 0 (c). |
| R | tail constants of the zero-speed departure | S | yes | r1 (hand, own constants). |
| R | spin slack on a one-sided leg | S | yes (given r1 tail facts) | r2-g6-r-spin-slack-one-sided-leg. |
| R | e_inf > 0 (feeds eta = e_inf/2) | S | open | same leaf section 7. A P3-type tail claim. H-EINF. |
| R | clock order p, R_0, exponent C(H) of note 132 | S | PI | r2-g6-r-ch-exponent-chain (note 125: no effective p, R_0). Route blocked anyway: C(H) > 2H + 5. H-CLK. |
| M0 | confinement bound S1 + 2P/(-E) | S | yes | m0-confinement-bound. |
| M1 | S_0 = max(S*, (4 C_L/j*)^(2/3), 2 a_hi + d), one trip | S | yes given DR | r2-g1-drift-uniform-S-star (DR its sorry `DR_uniform_in_B`). |
| M1 | one margin j*, one S for all trips | C | open (existence) | t1 ledger class K; m1o-no-summable-shortcut. |
| M2 | gate: which levels switch | S | yes | s2-switch-gate-all-levels. |
| M2 | number of switches, time cost | C | open | m2-infinite-switches-time (DENS). |
| P1 | certified prefix: steps, box widths | C | yes (check); modulus open | p1-certified-prefix; t2 Theorem 6. |
| P1 | a last outward crossing at finite time | C | n/a | definition of kind P; search finds it. |
| P2 | S* = max(1, 2a, 2 c2/K) of the energy integral | S | yes, given (H) | r2-g5-p2-equality-as-exact-energy-integral section 1. (H) needs its own certificate. H-H2. |
| P2 | equality Delta = 0 | S | n/a: no finite certificate off invariant varieties | r2-g5-p2-no-open-certificate-for-equality; t2 Theorems 7, 8, L5'. |
| P3 | T_tail = max(T0, 2K/delta) | S | yes given K, T0, delta | p3-strict-limit-clearance sections 2, 3. |
| P3 | K, T0 of H_conv; H_R | S | open | p3-strict-limit-clearance sorries 1, 2. H-CONV. |
| P3 | delta <= rho_inf - d, delta > 0 | C | yes, carried in w | p3-strict-limit-clearance section 1 item 2. Absent at rho_inf = d. |
| O1 | return times, uniform estimates as b -> 0 | S | open | t2 L6. |
| O1 | e_0 and m(e) of Moser's theorem (Sitnikov) | S | PI | r2-g8-o-sitnikov-statement Q1 (no source gives a value). H-MOS. Not a sup of one function, so Theorem 5 does not apply. |
| O2 | window `3/4 <= beta M <= 1`, M > 2 H^2 | S | yes, conditional | o6 (two sorries). |
| O2 | time of a visit against its peak | S | yes, conditional | o2 (note 41 bounds as hypothesis). |
| O3 | constant of note 39 estimate 1 | S | open (not written; not known to be PI) | r2-g8-o-lam-boxes (H-C). H-LAM. If it is a sup of an explicit remainder on a box, Theorem 5 makes it effective. Note 39 not read. |
| O3 | diagonal limit that builds a start (note 143) | C | PI, not needed; yields no rational start | o4, o6. |
| O3 | change-of-pair map on each transition | S | yes | s2-jacobi-change-map. |
| T | Chazy trichotomy B, P, O | n/a | n/a | r2-g9-t3-coverage-reduction J3. Totality only. |

Count. Round 2 had four "no" rows on the soundness side. Now none is "no". The averaging
constant is yes. Clock order and Moser are PI. The note-39 constant is open. Three PI rows on the
completeness side do not matter (Theorem 3). Open on the soundness side: S*(H), e_inf, P2's (H),
P3's K and T0, O1 uniform estimates, the note-39 constant.

## 7. Named hypotheses (what is left)

* **H-AVG** (round 2): **discharged as effective** (section 5). Left as a computation:
  sub-lemma `DuW-cover` below.
* **H-CLK.** An effective clock order p_eff(H, D, d_F, masses, eta) for note 125. Without it note
  132's exponent is not a function. With it, the grid argument still fails, since C(H) > 2H + 5. The
  R route is spin slack, which needs only H-EINF.
* **H-EINF.** A certified rational eta <= e_inf/2 for the limit orbit of a P-start. It is an input,
  not a threshold.
* **H-MOS.** A rational e_0 > 0 and a computable m_bar(e) >= m(e) with Moser's theorem holding
  there. Needed only if an O-verifier is built on that theorem.
* **H-LAM.** The constant C of note 39 estimate 1, `|d(beta) - d(1 - x^2/2)| <= C S^(-1/2)`,
  computable from the box.
* **H-CONV.** Rationals K, T0, S0 with `rho(t) >= rho_inf - K/t` for t >= T0, and R(t) >= S0, from
  the certified crossing tube.
* **H-H.** S*(H) computable for every bound H on the outer angular momentum.
* **H-H2.** A certificate of P2's hypothesis (H), `r <= a` and `|h| <= H` along the orbit.

## 8. What this does for T3

* A soundness proof is a computable test exactly when its thresholds have computable majorants
  (Theorem 2). For the "yes" rows the verifier is a program, conditional on the cited leaves.
* Theorem 5 removes the commonest source of ineffectiveness in the repo, "compactness gives a
  constant". It does so whenever the function is written in closed form, and that is a writing
  job, not a mathematical gap. The S1 averaging chain is now effective end to end on paper, given
  the h3 leaf's H1 and the joins listed.
* P2 and O still have no threshold-free route: P2 needs (H) and a finite certificate of equality
  (L5'). O needs H-MOS or H-LAM, and the family estimates (L6).
* Completeness is not helped or hurt by ineffective existence (Theorem 3). The open half of T3 is
  the existence of a certificate for every start of each kind.
* A time bound for the dovetail needs moduli. None is proved for any format. Theorem 5 gives none
  either: the size of the cover depends on a Lebesgue number.

## 9. What is not shown, and sub-lemmas

Not shown:

* No row was checked against the proof in its leaf (except the h3 leaf's section 4, now replaced).
* Theorem 2 treats one monotone threshold. Several variables, or non-monotone conditions, are not done.
* Theorem 5's completeness half is by hand (J8). Inclusion for sums, squares and square-root
  rounding is by hand; for products and reciprocals it is in the program.
* The `Mbar` formula in `(a, b, shat)` is checked only in the perifocal frame, through J9.
* Whether proof mining (Kohlenbach, not read) extracts p_eff from note 125 is not studied.

Sub-lemmas for the next leaf:

1. `DuW-cover`: code `|D_u W|` and `|D Mbar|` as expressions in `(a, e, t, kappa)` (section 5 Step 4)
   and find a box cover. That gives explicit `C_W'` and `L_M`, and with the h3 assembly an explicit C.
2. `note39-shape`: read note 39 estimate 1 and decide whether its constant is the sup of an explicit
   expression on a box. If so, H-LAM falls to Theorem 5.
3. `bootstrap-audit`: reconcile r2-g1-drift-uniform-S-star (DR a sorry) with
   r2-g1-drift-bootstrap-nohit (explicit S*). Then check H-H.
4. H-EINF, H-CONV, H-H2 as stated in section 7.
5. A modulus for one format. With none, the T2 dovetail has no running-time bound.

Sorries listed by `uv run chemlean --sorries` on the program: `bootstrap_S_star_is_a_threshold`
(J2) and `computable_majorant_iff_covering_recogniser` (J1). Ruff was run on the program file only.
The full test suite and `general_theorem.chem.py --sorries` were not run: no file outside this
leaf changed.
