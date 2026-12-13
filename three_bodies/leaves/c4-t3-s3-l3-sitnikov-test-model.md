# c4-t3-s3-l3: the Sitnikov problem as a test model for the rational-point question

Serves core problem c4-t3 (T3), strategy S3 (coincidence route), lemma 3.
Program: `c4-t3-s3-l3-sitnikov-test-model.chem.py` (`uv run chemlean FILE` passes: "not finished (28 theorems;
resting 16 on sorry, 13 on assumptions)"; `--sorries` lists twelve named sorries).

## Status

**reduced.** Part (a) is true for small e and is **proved-conditional** (Moser's twist theorem, not read). Part (b)
is not decided. It is cut into strictly smaller statements, and one exact case is solved.

What is shown, by hand unless said otherwise:

1. **e = 0 is complete** (Theorem 1). All three kinds are decided by one rational comparison. The rational
   points of the parabolic curve are exactly `(0, +-2)`. This uses Fermat's theorem on `x^4 - y^4 = w^2`
   (named sorry, textbook, not read). An exhaustive search for `q < 1500` agrees.
2. **No box trap can certify boundedness** (Theorem 2). The section map preserves area, so no finite union of
   boxes `K` has `P(K)` inside `int K`. Certificates of B must be of invariant-curve type.
3. **Hyperbolic escape has an exact finite certificate for every e in [0, 1)** (Theorem 3, Lemma E), and the
   certificate is complete.
4. **Part (a)** (Theorem 4): the bounded set has interior for every e in `[0, e1)`, with `e1 > 0` not
   explicit. Herman's analogue is false in the model. The rational starts inside a certified circle are
   accepted by a bounded certificate. No such circle is certified here for any named e.
5. **Part (b)**: the model splits the rational starts into an open part, that is decided, and a thin
   part that no open certificate reaches (Theorem 5). The whole question is then the arithmetic of the thin
   part, which is a Mahler-type question. No mechanism is found. The obstruction is named (section 7).
6. **New in this round: the e = 0 coincidence breaks at first order** (Theorem 7, section 7.7). On the axis
   `z = 0` the primary parabolic branch is `v_0(e) = 2 + c e + o(e)` with `c = 1 - I/8` and a Melnikov
   integral `|I| <= 10/3`, so `7/12 <= c <= 17/12`. So the rational start `(0, 2)` leaves that branch for
   small `e > 0`, and the arithmetic core on the axis becomes one sharp question: **does the countable set
   `v_0^{-1}(Q)` contain a rational `e`?** (N7). Conditional on J7 and a hand Melnikov step J8. Float bisection
   gives `c` about `0.93`, the Melnikov quadrature gives `0.925`.

What is not shown: that any rational start lies in the thin part, or that none does. The statement of the
task needs two corrections (section 9).

## Joins made by reading, and sources

Hand joins that no program checks:

* **J1.** Fermat: `x^4 - y^4 = w^2` has no solution in positive integers. Recalled, **not read.**
  Named sorry `fermat_quartic_descent`.
* **J2.** Moser's twist theorem, in the form of section 5. Recalled, **not read.** Named sorry
  `moser_twist_theorem_for_the_stroboscopic_map`.
* **J3.** Alekseev III Theorems 8 and 9, as **read as text** in
  [r2-g8-o-sitnikov-statement](r2-g8-o-sitnikov-statement.md). I did not re-read them here. I use them only
  in Theorem 5 (hyperbolic invariant sets with bounded symbols, and escape orbits).
* **J4.** The a posteriori KAM theorem of Figueras, Haro, Luque (arXiv:1601.00084, Theorem 2.5): the statement was
  read in `c1-b5`. The proof was not checked there and not here. The complex-strip gap of `c1-b5` (its J6) applies.
* **J5.** The area argument (Theorem 2), the Jordan-curve step (section 5.3), the bootstrap of Lemma E and its
  converse (Theorem 3), the analyticity of the section map in `e` (section 1). All by hand, in this file.
* **J6.** McGehee: parabolic infinity has a stable set that is a real-analytic arc. As read in
  `r2-g8-o-sitnikov-statement` (OCR text, formulas garbled). Used only in section 7.
* **J7.** The parabolic stable arc depends analytically (C^1 is enough) on `e` near the `e = 0` orbit of
  `(0, 2)`, stays transverse to the axis, and separates first-excursion escape (above) from return (below). Recalled from McGehee's method, **not read** in this form.
  Named sorry `parabolic_stable_arc_is_analytic_in_e`.
* **J8.** The first-order Melnikov step of section 7.7 (exchange of `d/de` and the integral over `[0, inf)`).
  By hand, sketched, not written in full. Named sorry `first_order_melnikov_for_the_axis_parabolic_speed`.

Sources and their status.

| Source | Status |
| --- | --- |
| `r2-g8-o-sitnikov-statement.md` (Alekseev III, Sitnikov 1960, McGehee 1973 as read there) | read (this file) |
| `c1-b5-certified-invariant-circle-encloses-start.md`, headers and Theorem A | read (header, J-list) |
| `t2-finite-checkability-of-witnesses.md`, Theorem 5 and Corollary 5.1 | read (statements) |
| `r2-g9-t3-rational-points-on-thin-sets.md`, `r2-g9-t3-parabolic-witness-L5prime.md` | read (headers) |
| `c4-t3-s1-l1`, `c4-t3-s1-l2` (interior of B or O is nonwandering) | read (headers, section 9 of l1) |
| Gorodetski and Kaloshin, Hausdorff dimension of oscillatory motions, Sitnikov example (webapps.math.uci.edu) | **quoted**, search snippet only: abstract, Theorem 2 and 4 as printed. **Not read.** Nothing rests on it. |
| Martinez Alfaro and Chiralt, Celest. Mech. 1993, invariant rotational curves in Sitnikov's problem | **quoted**, abstract only. **Not read.** Nothing rests on it. |
| Scholarpedia "Sitnikov problem" (Dvorak, Lhotka) | **quoted**, snippet: the first critical value near 0.544. Float run agrees (section 8). Nothing rests on it. |
| Moser, Stable and Random Motions; Pila and Wilkie 2006 | **not read.** Pila-Wilkie only as a count heuristic in section 7. |

Floats: section 8 gives a few float runs. They are evidence, never proof. Each says so.

## 0. The model, the kinds, the words

Equation (units of `r2-g8-o-sitnikov-statement`, primaries of mass 1/2, period 2 pi):

    z'' = - z / (z^2 + r(t)^2)^(3/2),     r(t) = (1 - e cos E)/2,     E - e sin E = t,     0 <= e < 1.

e is **rational**. At `t = 0` we have `E = 0` and `r(0) = (1 - e)/2`, rational. So a rational start
`(z, v)` at `t = 0` is exact data. Later `r(t)` is not rational (Kepler's equation).

* `P = P_e`: the stroboscopic (time 2 pi) map on the plane `(z, v)`, `v = z'`.
* `h = v^2/2 - (z^2 + r^2)^(-1/2)`. Only for `e = 0` is it constant.
* **Kinds.** B: `sup |z(t)| < inf` over `t >= 0`. O: `limsup |z| = inf` and `liminf |z| < inf`. Escape: `|z| -> inf`.
  Escape is **hyperbolic (H)** if `|v|` tends to a limit above 0, and **parabolic (P)** if `v -> 0`. These four cover
  every start (section 1). There is no hit: `r > 0`.
* **BV witness** (t2 Theorem 5): a box `Y` and an invariant real algebraic variety `V` with `x` in `Y` and
  `Y cap V` inside the answer set. Here is the case that matters: `V` is everything, and the witness is an
  **open box inside the answer set**. Then `x` lies in the interior of the answer set.
* **Herman's analogue** for the model: the set B has empty interior. (Herman's question is about the
  full problem. In the model it is only a statement to test.)
* **Z**, the special strata: here only the origin `(0, 0)`, the solution `z = 0`. Others are named when used.
* **X** is the set of starts that are **not** hyperbolic escapes: B, O, P.

## 1. Elementary facts (shown)

**F1. Global flow.** `|z''| <= |z| / r_min^3` with `r_min = (1 - e)/2`. So solutions cannot blow up in finite time
(Gronwall), and `P` is a homeomorphism of the plane, real analytic. The field is analytic in `(z, v, t, e)` for
`|e| < 1`: `E(t; e)` solves `E - e sin E = t`, with `1 - e cos E > 0`, so the implicit function theorem gives
analyticity (sorry `the_stroboscopic_map_is_analytic_in_e_near_zero`, a one-line join).

**F2. Area.** The equation is Hamiltonian with `H(z, v, t) = v^2/2 - (z^2 + r(t)^2)^(-1/2)`, so `det DP = 1`.
`P` preserves Lebesgue area.

**F3. Symmetries.** `r` is even in `t` and the field is odd in `z`, so (i) `S(z, v) = (-z, -v)` commutes with `P`;
(ii) `R(z, v) = (z, -v)` is a reversor: `R P R = P^(-1)`. So B, O, H, P are `S`-invariant, and `R`
swaps forward and backward kinds.

**F4. The energy law.** `h' = r r' / (z^2 + r^2)^(3/2)`. Check: `d/dt[v^2/2] = - z v (z^2 + r^2)^(-3/2)` and
`d/dt[-(z^2 + r^2)^(-1/2)] = (z v + r r')(z^2 + r^2)^(-3/2)`. Also `r' = (e/2) sin E / (1 - e cos E)`, so
`|r r'| = (e/4) |sin E| <= e/4`, and so

    |h'| <= (e/4) |z|^(-3).                                              (F4)

**F5. The four kinds cover all starts.** If `liminf |z| = inf` then `|z| -> inf`, and `z` has a fixed sign
eventually. By F4 `h` converges when `|z|` grows linearly, so `v^2 = 2h + 2 (z^2 + r^2)^(-1/2)` has a limit. The
speed limit is zero or positive. Bounded between stroboscopic times means bounded: the sup of `|z|` over one
period is continuous in the start.

## 2. Theorem 1: the case e = 0 is decided, and its rational parabolic points are two

For `e = 0`, `r = 1/2`, and `h` is a first integral. For rational `(z, v)`:

* **B** iff `h < 0` iff `v^4 (4 z^2 + 1) < 16`.
* **P** iff `h = 0` iff `v^4 (4 z^2 + 1) = 16`.
* **H** iff `h > 0` iff `v^4 (4 z^2 + 1) > 16`.
* O is empty.

Proof. Let `s = sqrt(z^2 + 1/4) > 0`. For `v > 0`: `h < 0` iff `v^2 s < 2` iff `v^4 s^2 < 4` iff
`v^4 (4 z^2 + 1) < 16`. Both directions are checked for all reals by the program
(`e0_energy_negative_iff_quartic_below_16`). For `v = 0`, `h < 0`. For `v < 0` use `S` and `R`. If `h < 0` then
`z^2 + 1/4 < 1/h^2`, so the orbit is bounded. If `h = 0` then `v^2/2 = (z^2+1/4)^(-1/2) > 0`, so `v` never
vanishes, `z` is monotone, `z -> +-inf`, `v -> 0`. If `h > 0` the speed has a positive limit. QED.

**Rational points with `h = 0`.** Write `v = p/q` in lowest terms, `p, q > 0`. Then `p^4 (4 z^2 + 1) = 16 q^4`.
Put `u = 2 z p^2`. Then (program: `e0_energy_zero_in_integers`)

    u^2 + p^4 = (2 q)^4.

`u` is a rational with integer square, so an integer (`u >= 0` by sign). Fermat: `x^4 - y^4 = w^2` has no
positive integer solution. So `u = 0` (as `p > 0`). Then `z = 0` and `p^4 = 16 q^4`, `p = 2q`, `q = 1`. So `v = 2`.

**Corollary.** At `e = 0` the rational points of the parabolic curve are `(0, 2)` and `(0, -2)` and no
others. The relation that a rational point on the stable set forces is **algebraic**, `v^4 (4 z^2 + 1) = 16`, and it
has a Fermat-type quartic form. Both points are on the axis `z = 0`, a special stratum. So at `e = 0` the
answer to the S3 dichotomy for P is "no rational point off Z". T3 holds at `e = 0`: every rational start has a
certificate (the sign of a rational number), and no dovetail is needed.

Status: proved, except J1. Float cross-check: exhaustive search over `v = p/q`, `q < 1500`, found
only `(p, q) = (2, 1)`.

## 3. Theorem 2: no box can trap, so certificates of B are invariant-curve certificates

**Theorem 2.** Let `P` be an area-preserving homeomorphism of the plane and `K` a finite union of closed boxes. Then
`P(K)` is not contained in `int K`.

Proof. `K` is compact and the closure of its interior. Suppose `P(K) subset int K`. `P(K)` is compact, so
`K \ P(K)` is relatively open in `K`. It contains every boundary point of `K`, and there is one. Near a boundary
point `x`, `K` has interior points, and the open set `R^2 \ P(K)` contains `x`. So `K \ P(K)` contains a
nonempty open set, of positive area. Then `area(P(K)) < area(K) < inf`. This contradicts F2. QED (sorry
`no_finite_union_of_boxes_traps_strictly`, shown here by hand).

**Consequence.** A validated enclosure with outward rounding gives `Enc(P(K)) superset P(K)`. The test
`Enc(P(K)) subset int K` is the one an interval method can pass for a strict margin, and it cannot pass. The
weak test `Enc(P(K)) subset K` forces `Enc(P(K)) = K` by the same argument, which means no overestimate at all.
So **boundedness of a start in an island cannot be certified by a box trap.** The certificate must be a
**closed invariant curve** (exact or validated) with the start inside it, as in `c1-b5`.

**Theorem 2'.** Let `C` be a Jordan curve with `P(C) = C`, and `x` in `Int C`. Then `P^n(x)` stays in the
bounded set `Int C` for all `n`, so `x` is in B. Proof: `P` maps the plane homeomorphically onto itself,
so it maps the bounded component of `R^2 \ C` onto a bounded component of `R^2 \ P(C) = R^2 \ C`, which is
`Int C`. Jordan's theorem and invariance of domain are textbook (sorry
`an_invariant_jordan_curve_encloses_a_bounded_invariant_disc`).

## 4. Theorem 3 (Lemma E): hyperbolic escape has an exact complete certificate

**Theorem 3.** Let `0 <= e < 1`. Let `(z, v)` be the state at some time `T >= 0`, with `a = z > 0` (the case `a < 0`
is the image under `S`). Suppose there is a rational `w > 0` with

    v > w     and     v^2 > w^2 + 2/a + e / (4 w a^2).                          (E)

Then `z -> +inf` and `v -> v_inf` with `v_inf > w > 0`. So the start is H.
Conversely, every start of kind H passes (E) at all large enough `T`, for `w = v_inf / 2`.

Proof. Let `s0 = (a^2 + r^2)^(-1/2)`, so `0 < s0 <= 1/a`, and `eta = h(T) = v^2/2 - s0`. The program shows
(`lemma_e_threshold_is_met_at_the_start`), for all reals under the hypotheses of (E),

    2 eta - e/(4 w a^2) > w^2.                                                (1)

*Bootstrap.* Let `tau = sup{ t >= T : v > w on [T, t] }`. It is above `T` as `v(T) > w`. Suppose `tau < inf`. On
`[T, tau)`, `z(t) >= a + w (t - T)`. By F4

    h(t) >= eta - (e/4) integral_T^t z^(-3) >= eta - (e/4) (1/(2 w a^2)) = eta - e/(8 w a^2),

because the antiderivative of `(a + w s)^(-3)` is `-(a + w s)^(-2)/(2 w)` (the program checks that the closed form
stays below its bound, `lemma_e_integral_of_the_decay_rate`). Then `v^2 = 2 h + 2 (z^2+r^2)^(-1/2) > 2h >= 2 eta - e/(4 w a^2) > w^2`
by (1). By continuity `v(tau)^2 > w^2`, but `v(tau) = w` on the boundary. Contradiction. So `tau = inf`, `v > w`
for all `t >= T`, `z -> inf`. By F4 `h` has a limit `h_inf >= eta - e/(8 w a^2)`, and `v^2 -> 2 h_inf`. So
`v_inf^2 = 2 h_inf >= 2 eta - e/(4 w a^2) > w^2 > 0`.

*Converse.* If `z -> +inf` and `v -> v_inf > 0`, take `w = v_inf/2`. At large `T`: `v(T) -> v_inf > w`, `a -> inf`,
so `2/a + e/(4 w a^2) -> 0` and `v^2 -> v_inf^2 > w^2 = v_inf^2/4`. QED (hand; sorry
`lemma_e_bootstrap_and_converse`).

**Reading.** The condition uses only the state at one time, and the test uses `(z^2 + r^2)^(-1/2) <= 1/z`, so it is a
polynomial inequality in rationals. At a stroboscopic time `T = 2 pi n` the state is the image under `P^n`, whose
rational enclosure comes from validated flow (`r2-g8-o-validated-flow`, `t2` Theorem 1). So the set H is the union
over `n` of preimages of an **open** semialgebraic set. It is open, and **every rational start of kind H has a finite
certificate, for every e.** This is the "positive-speed escape" part of D in the model. A float run
(section 8) found (E) satisfied on escaping starts, as it should.

## 5. Part (a): the bounded set has interior; Herman's analogue is false in the model

### 5.1 At e = 0 (shown)

`B_0 = {h < 0}` is open and contains the origin. At `e = 0` every start in the open set `{v^4(4 z^2 + 1) < 16}`
is bounded, and this is decided by Theorem 1. So `int B_0 = B_0 != empty`.

### 5.2 For small e (conditional on J2)

At `e = 0` the origin is a fixed point of `P_0` that is elliptic. The linear frequency is `w0 = 2 sqrt 2`
(`z'' = -8 z`, because `r = 1/2` and `r^-3 = 8`). It is irrational, so there is no resonance of any order.

The expansion `(z^2 + 1/4)^(-3/2) = 8 (1 + 4 z^2)^(-3/2) = 8 - 48 z^2 + ...` gives

    z'' + 8 z - 48 z^3 + O(z^5) = 0.

This is a softening Duffing equation, `z'' + w0^2 z + b z^3 = 0` with `b = -48`. The standard amplitude law is
`w(A) = w0 + 3 b A^2 / (8 w0) + O(A^4)`, so `w(A) = 2 sqrt 2 - (9/sqrt 2) A^2 + O(A^4)`. The slope
`-9/sqrt 2` is nonzero: `(3b/(8 w0))^2 = 81/2` (program, `e0_duffing_coefficients`). So `P_0` is a **twist
map** near the origin: the rotation angle `2 pi w` changes with the amplitude at a nonzero rate.

Float check (evidence, not proof): the period of a start `(A, 0)` at `e = 0`, `A = 0.02, 0.05, 0.1`, gave
`w = 2.82588, 2.81252, 2.7664`, against the formula `2.82588, 2.81252, 2.76479`. The last gap is the `A^4` term.

**Theorem 4 (conditional on J2).** There is `e1 > 0` such that for every `e in [0, e1)`, rational or not,
`P_e` has an invariant analytic Jordan curve `C_e` around the origin. Hence (Theorem 2') every start in
`Int C_e` is of kind B and `int B_e` contains `Int C_e`. In particular **Herman's analogue is false for the
model at these e**.

Proof. `P_e` is analytic in `(e, z, v)` (F1) and area preserving (F2). It fixes the origin. In action and angle
coordinates on an annulus `A` around the origin (between amplitudes `A1 < A2`), `P_0` is `(theta + 2 pi w(I), I)` with
`w' != 0`. For small `e`, `P_e` is an analytic perturbation of size `O(e)`. Moser's twist theorem (J2,
the form in the program) gives invariant analytic circles of Diophantine rotation number in `A`. Each one is a graph over the angle, so it winds once around the hole of `A`. The hole contains the origin,
so the circle encloses it (hand join; the standard statement of the theorem gives circles homotopic to the
core circle). QED. `e1` is **not effective** in this form. The remark in Scholarpedia that closed curves are replaced by
islands and chaos as `e` grows, and that the origin is parabolic near `e = 0.544`, is quoted, not read.

### 5.3 Rational starts inside a circle, and what is not shown

**Claim (a2), conditional.** If a circle `C` is certified for a **named rational** `e` by an a posteriori
KAM theorem (J4) from a validated approximate curve, then every rational start in `Int C` has a finite BV witness for B,
and the witness is **open**: it accepts a whole box around the start.

What the reduction needs, none of which is done here:

1. A validated approximate parametrisation `K` of an invariant circle for `P_e`, with a computed defect `E`.
2. A Diophantine rotation number, exact: a quadratic irrational (as in `c1-b5`, part 1).
3. A bound on the complex strip. `c1-b5` records this as a gap (its J6): the validated flow there is real.
4. The constants of FHL Theorem 2.5, not transcribed in `c1-b5`.

So: **for no named rational e has a circle been certified here.** What exists is an existence theorem for small
`e` (Theorem 4) and float evidence (section 8). The corrected form of (a) is therefore: "for every rational
`e < e1` the set of starts with a finite open B-certificate is nonempty in principle, and equals the
set of starts inside certifiable circles". It is not a proof for any given `e`.

**What (a) does not give.** Whether every point of `int B_e` lies inside a *certifiable* analytic circle. A
bounded open chaotic region with no invariant circle inside it would not. Open: sorry
`interior_coverage_of_the_bounded_set`.

**What (a) says about S3.** In the model X has interior (Herman fails), so the rational starts in `Int C_e`
are points of X off Z, but they are accepted by perturbation-stable certificates. The "Yes" branch of S3
does not bite there. Only the thin part of X matters (section 6). Limit of the model: with one degree of
freedom plus time, invariant circles are barriers; in the full problem they are not (Arnold diffusion).

## 6. Theorem 5: the open part and the thin part

Let `U_cert` be the union of interiors of certifiable circles (section 5.3), assumed in `int B_e`. Put

    H_e = { starts of kind H },     T_e = X \ int B_e = (B \ int B) cup O cup P.

By Theorem 3, `H_e` is open and every rational point of it has a finite certificate. The rest of the plane is
`int B_e cup T_e`.

**Theorem 5 (conditional on J3, J6).** Let `0 < e < e0` (Alekseev III, Theorem 9). Then:

1. `B_e \ int B_e` contains an uncountable Cantor set `Lambda`. Proof: by Alekseev Theorem 8 as read, for
   `N` large every doubly infinite sequence of integers `>= N` bounded by `M` is realised. Those solutions have
   zeros in a bounded set, so are in B. Their closure contains solutions whose symbols are unbounded and
   solutions whose path ends at an exit with speed `u > 0` (the graph allows every transition, Definition 4). Those are H.
   So every neighbourhood of a point of `Lambda` meets H. (given J3; not re-read here.)
2. P has empty interior: it lies in `W^s`, an analytic arc (J6), whose images under `P^-n` are analytic arcs.
3. **No open certificate accepts a start in `T_e` of kind B or P.** An open certificate accepts a box inside the
   answer set, so the start is in the interior of the answer set. By 1 the points of `Lambda` are in no such
   interior; by 2, P has none.
4. For kind O: an open O-certificate needs `int O != empty`. That is open (not shown): it would be
   an open set of oscillatory motions, which contradicts Kolmogorov's conjecture. It is **not** known.
   `c4-t3-s1-l2` shows only that `int O` would lie in the nonwandering set.

**So the finite certificates of the kind T3 needs for a rational start in `T_e` cannot be open ones.** They
would have to be exact. By t2 Theorem 5, an exact witness is an invariant real algebraic variety through the start.
In the model the lifted system has dimension 3 (`z, v, E`), and the invariant varieties are the orbit curve and
invariant surfaces. A surface cuts the section in an invariant algebraic curve of `P_e`. I **do not** show that
there is none for `e > 0` (the circles of Theorem 4 are analytic and, one expects, not algebraic). That is a
precise open statement: unproved, named **N1** in section 10.

## 7. Part (b): the thin part, the arithmetic core, and the obstruction

The task: outside every certified island, decide whether a rational `(z, v)` at `t = 0` can be bounded or
oscillatory; or show that a rational point on the stable manifold of parabolic infinity forces an algebraic
relation; or name the obstruction.

### 7.2 The three thin pieces and their arithmetic

`T_e` has three pieces. For each, the question is whether `T_e cap Q^2` is empty.

| Piece | Description | Complexity of "x is in it" | What is known |
| --- | --- | --- | --- |
| `Lambda`, `B \ int B` | bounded, but limit of escapes | `Pi_1` per radius, so `Sigma_2` for B | uncountable Cantor set (Thm 5). Rational point: unknown |
| P | parabolic stable set `W^s_e` | analytic arcs `P^-n(gamma)` | empty interior, measure zero. Rational point: unknown |
| O | oscillatory | `Pi_2`-type | Hausdorff dimension 2 for a residual set of e in an open set N (quoted, not read). Rational point: unknown |

A rational start in any piece has no open certificate (Theorem 5). A semidecision that is continuous in
the input (the standard model of computable analysis) accepts an open set, so it cannot accept such a start.
A procedure that uses the exactness of the rational input is the only chance.

### 7.3 A rational point on W^s forces an algebraic relation: true at e = 0, no mechanism at e > 0

At `e = 0` the stable set is the curve `v^4 (4 z^2 + 1) = 16` (Theorem 1). It is algebraic, and its rational
points form a finite set found by Fermat's descent. This is the model of an "f3-style" arithmetic obstruction:
a rational point on the set solves a Diophantine equation, and the equation has few solutions.

At `e > 0`, `W^s_e` is the union of `P^-n(gamma)` for the germ `gamma` at infinity, each an analytic arc, and
its equation is an analytic function `F_e(z, v) = 0` obtained as a limit of ODE flows. Nothing here makes it
algebraic. I looked for an argument that it **cannot** lie in a real algebraic curve `C0`: by Alekseev there are
infinitely many homoclinic points `W^s cap W^u` (one for each excursion length `m >= N`), with `W^u = R(W^s)`.
If `W^s subset C0` then these points lie in `C0 cap R(C0)`, which is finite unless `C0` and `R(C0)` share a
component (Bezout). A shared component is not excluded by this alone. So this does **not** give a proof, and I
do not claim `W^s_e` is transcendental. Unproved, **N2** in section 10.

What a count can say (quoted, not read, nothing rests on it): for a compact analytic arc that is definable in a
tame structure, the Pila-Wilkie count says the rational points of height at most `H` on the **transcendental part**
number `O(H^eps)` for every `eps > 0`. That bounds how many there can be. It does not forbid one.
Each `P^-n(gamma)` is a compact analytic arc, but the union over `n` is not tame: it accumulates on itself
(infinite transverse homoclinic intersections). So the count applies arc by arc and gives nothing for the union.

### 7.4 The Mahler-type form

Fix a branch. The symmetric homoclinic starts, those with `v = 0` at `t = 0` and lying in `W^s`, are, for `e` in a
small interval, real-analytic functions `z_k(e)` as long as the intersection of `W^s` with the line `v = 0` is
transverse (the regular points of Alekseev are at `tau = 0` and `tau = pi`, so t = 0 is a regular phase). Then

    "a rational start on W^s at t = 0 with v = 0"  <=>  "z_k(e) is rational for a rational e".

This is the question of rational points on the graph of an analytic function of one variable, the exact form
of the Mahler problem for a function defined by an ODE. At `e = 0` the branch has gone to infinity. The tools
(Schneider-Lang, Siegel-Shidlovskii, Bombieri-Pila) need the function to satisfy a **linear** differential equation with
rational coefficients, or to be an E-function. `z_k(e)` is the value of a **nonlinear** flow whose coefficients
involve the solution of Kepler's equation, a Bessel series in `e`. None of these tools applies.

### 7.5 The obstruction, named

For a rational start in `T_e cap Q^2`: no **open** certificate exists (Theorem 5, given J3, J6); a **variety**
certificate needs an invariant algebraic curve of `P_e` through it, none known (N1); a **decision by
arithmetic** needs an algebraic relation forced by membership, as at `e = 0`, none known for `e > 0` (N2). The
model gives no mechanism. It shows the S3 question lives in `T_e`, which has empty interior.

### 7.6 The decidability statement the model does give

**Theorem 6 (conditional).** Let `e` be rational, `0 < e < e0`. A dovetail of the open certificates (Theorem 3 and
section 5.3) halts on every rational start if and only if

    T_e cap Q^2 = empty  and  every rational point of int B_e is inside a certifiable circle (a rational form of N0).

Proof sketch. If both hold, a rational start is in H_e (Lemma E halts), or in `int B_e`, covered by a circle (a
certificate halts), or it is in none, which is impossible. Conversely, if the dovetail halts on every rational start with
open certificates, every rational start is in `H_e cup int B_e`, so `T_e cap Q^2 = empty`. (The converse
uses that halting certificates are open: Theorem 5.3.) This is a restatement; it shows exactly what T3 means
in the model: **T3 for the Sitnikov test model is the arithmetic statement `T_e cap Q^2 = empty` together with
N0.** Whether non-open certificates (exact orbit varieties) could rescue a point of `T_e` is N1.

### 7.7 Theorem 7: the axis branch, and the e = 0 coincidence breaks at first order

The line `z = 0` is fixed by the reversor `S R (z, v) = (-z, v)` (F3). At `e = 0` the parabolic curve
`v^4 (4 z^2 + 1) = 16` crosses it at `(0, 2)` transversally (its slope `dv/dz` is 0 there). Given J7, for
`|e| < e2` the time-0 stable arc near `(0, 2)` is a graph `v = g(e, z)`, and `v_0(e) := g(e, 0)` is analytic
with `v_0(0) = 2`. This is the **primary axis branch**: escape on the first excursion with zero limit speed.

**Theorem 7 (conditional on J7, J8).** `v_0(e) = 2 + c e + O(e^2)` with

    c = 1 - I/8,     I = int_0^inf sin(t) (z0(t)^2 + 1/4)^(-3/2) dt,     7/12 <= c <= 17/12,

where `z0` is the `e = 0` orbit of `(0, 2)`. So `v_0(e) > 2` for small `e > 0`, and the rational start `(0, 2)`
is **not** on the primary branch: its first excursion turns back (it is below the escape speed).

Proof. (i) *Expansion of `r`.* `E = t + e sin t + O(e^2)`, so `r = 1/2 - (e/2) cos t + O(e^2)`,
`r' = (e/2) sin t + O(e^2)`, `r r' = (e/4) sin t + O(e^2)`.
(ii) *Energy balance.* On the parabolic orbit of `(0, v_0(e))`, `h -> 0`, so with F4
`0 = h(0) + int_0^inf h' dt`, and `h(0) = v_0^2/2 - 2/(1 - e)` because `r(0) = (1 - e)/2`. At first order the
integral is `(e/4) I`, evaluated on `z0` (J8: the tail is dominated by `(e/4) z^{-3}` with
`z0 ~ (9/2)^(1/3) t^(2/3)`, so the integrand is `O(t^-2)` uniformly). Differentiating at `e = 0`:
`2 v_0'(0) - 2 + I/4 = 0`, so `c = 1 - I/8` (program: `axis_first_order_energy_balance`).
(iii) *Bound on `I`.* `|I| <= K := int_0^inf (z0^2 + 1/4)^(-3/2) dt`. On `z0`, `h = 0` gives
`v = sqrt 2 (z^2 + 1/4)^(-1/4) > 0`, so change the variable to `z`, then `z = u/2`:
`K = 2 J`, `J = int_0^inf (1 + u^2)^(-5/4) du` (program: `axis_change_of_variables_constant`). The integrand is
`<= 1` on `[0, 1]` and `<= u^(-5/2)` on `[1, inf)` (program, fourth powers), so `J <= 1 + 2/3 = 5/3` and
`|I| <= 10/3`. Then `7/12 <= c <= 17/12` (program: `axis_parabolic_slope_is_between_7_12_and_17_12`). QED.
(Float, not used: `J = (sqrt(pi)/2) Gamma(3/4)/Gamma(5/4) = 1.198`.)

**What this gives.**

1. **The Fermat mechanism does not persist.** At `e = 0` both rational parabolic points sit on the axis.
   For small `e > 0` neither lies on the primary branch (the point `(0, -2)` by the symmetry `S`).
2. **The sharpest form of the arithmetic core in the model.** On the axis the question "is there a rational
   start in P" restricted to the primary branch is: **is `v_0(e)` rational for some rational `e`?** The set
   `{e : v_0(e) in Q}` is countable and dense near 0 (`v_0` is a local diffeomorphism since `c != 0`). Whether
   it meets `Q` is a Mahler-type question about one real-analytic germ. No tool decides it: `v_0` comes from
   a nonlinear flow with Kepler's equation in the coefficients (7.4). This is N7.
3. **Why soft arguments cannot settle it.** For each rational `rho` near 2, `e_rho = v_0^{-1}(rho)` is a
   computable real (Theorem 3 and the returning test give a bisection). "`e_rho` is a given rational" is a
   `Pi_1` statement. So "N7 has a solution" is `Sigma_2`, and any finite computation only excludes
   rationals of bounded height. A positive answer would be a rational `e` with an exact, non-open proof of
   parabolicity, the "perturbation-unstable" proof the S3 "Yes" branch predicts.
4. **What the program checks.** The bounds on `J`, `K`, `c` and the linear step. The expansion and the
   exchange of limits (J8) and the analytic branch (J7) are named sorries.

## 8. Float evidence (not proof)

All runs are double precision, DOP853, `rtol = 1e-12`, with the eccentric anomaly as the independent variable
(`dt/dE = 1 - e cos E`). Each statement is a guess about the true system.

| Run | Result |
| --- | --- |
| Trace of the monodromy of `z'' + r^-3 z = 0` at `e = 0, 0.05, 0.1, 0.25, 0.5, 0.54, 0.6` | `0.946, 0.959, 0.999, 1.270, 1.961, 1.9995, 1.913`. Elliptic (`|tr| < 2`) at each rational `e` here. Equal to 2 near `e = 0.5445`. At `e = 0.8558625` the trace is `-2.0000`. |
| Starts `(z, 0)` at `e = 1/10`, 150 periods | bounded (max `|z|` below 1.9, but 8.4 at `z = 1.5` and 5.6 at `z = 2.5`) for `z = 0.1 ... 2.5` |
| Starts `(z, 0)` at `e = 1/4`, 150 periods | bounded for `z <= 0.8`. Escapes (`|z| > 30`) after 61 to 115 periods for `z = 1.0, 1.2, 1.5, 1.8, 2.0, 2.5` |
| Lemma E at `e = 1/4`, starts `(1.0, 0)` and `(2.0, 0)` | condition (E) first met at stroboscopic step 58 and 55, with `w = 0.327` and `0.599`. `v > w` held for 30 more periods |
| `(0, 2)` at `e = 0, 0.001, 0.01, 0.1, 0.25` | all pass `|z| = 200` or sit near 37 after 400 periods. **No conclusion** about the fate for `e > 0` (parabolic at `e = 0` is a slow escape) |

| Melnikov integrals of 7.7, RK4 `h = 1e-3` to `t = 3000` along the `e = 0` orbit of `(0, 2)` | `I = 0.5994`, `K = 2.3962`; quadrature of `2J` gives `2.3963`. So `c = 1 - I/8 = 0.9251` |
| Axis parabolic speed `v_0(e)` by bisection (first excursion reaches `z = 60` with `h > 0`), RK4 with Kepler solved by Newton | `e = 0.005, 0.01, 0.02`: `v_0 = 2.00464, 2.00932, 2.01878`; `(v_0 - 2)/e = 0.929, 0.932, 0.939`. Agrees with `c = 0.925` plus an `O(e)` term |

At `e = 0.1` the origin's rotation number is `0.16669`, near the resonance `1/6` (float remark).

## 9. Corrected statements

1. **(a)** needs `e < e1`, with `e1` non-explicit (Theorem 4). Near `e = 0.5445` (float) the origin is parabolic
   (quoted, Martinez Alfaro and Chiralt; not read). Corrected claim: **for every rational `e` in `[0, e1)`,
   `int B_e != empty`.** No named `e` gets a certificate here (N5).
2. **(b)** as posed asks whether a rational start in the thin part exists, which is open. Decided: H
   (Theorem 3), `e = 0` (Theorem 1), the open B-part (conditional). What remains is Theorem 6 with N1 to N3, N7.
3. **"forces an algebraic relation".** True at `e = 0` (Theorem 1). At `e > 0` not known; Bezout on homoclinic
   points leaves a gap (7.3). Theorem 7: the `e = 0` rational points leave the primary branch, and the axis
   question takes the one-variable form N7.

## 10. What is left, as strictly smaller statements

* **N0 (coverage of the island).** `int B_e` is the union of the interiors of analytic Diophantine invariant
  circles. Equivalent to: no bounded open chaotic region without an invariant circle inside it. Open.
* **N1 (no exact variety).** For rational `e in (0, e0)`, `P_e` has no invariant real algebraic curve
  except the origin, and the lifted flow has no invariant algebraic surface. If true, BV witnesses are exactly open
  boxes plus the origin, and `T_e cap Q^2` has no certificate of that kind. Open.
* **N2 (transcendence of `W^s_e`).** `W^s_e` is not contained in a real algebraic curve for `0 < e < e0`. The Bezout
  idea of section 7.3 reduces it to: `C0` and `R(C0)` share no component through the homoclinic points. Open.
* **N3 (rational points of the thin set).** `T_e cap Q^2 = empty` for rational `e`, or a rational point. This
  is the arithmetic core. Open. Split: (i) `Lambda cap Q^2`, (ii) `W^s_e cap Q^2`, (iii) `O_e cap Q^2`.
* **N4 (interior of O).** `int O_e = empty`. Open (Kolmogorov-type, not known).
* **N5 (certify one rational e).** A validated invariant circle with FHL constants for one named rational `e`, e.g. `1/10`.
  This is computation: a validated monodromy and a complex-strip enclosure. Not done.
* **N6 (effective e1).** An explicit `e1` in Theorem 4. Equivalent to an effective Moser theorem for this map.
* **N7 (axis Mahler question).** Is there a rational `e` in `(0, e2)` with `v_0(e)` rational (section 7.7)?
  A "no" for all small rational `e` is a statement about one analytic germ; a "yes" gives a rational start in
  P off the stratum Z, the first rational point of the thin set. Open. Named sorry
  `rational_e_with_rational_axis_parabolic_speed`.
* **N8 (the start (0, 2) for small e > 0).** Theorem 7 puts it off the primary branch, on the returning side.
  Its kind (B in `Lambda`, O, P on a later branch, or a later H) is open.

## 11. The program

`c4-t3-s3-l3-sitnikov-test-model.chem.py`. Run `uv run chemlean FILE`: it ends "not finished (28 theorems; resting 16 on
sorry, 13 on assumptions)". The thirteen are the `given` blocks of the inequality lemmas, which are shown for all
reals under their hypotheses. Exact checks without a sorry:

* `e0_energy_negative_iff_quartic_below_16`: both directions of the sign test.
* `e0_energy_zero_gives_the_fermat_form` and `e0_energy_zero_in_integers`.
* `the_centre_start_is_on_the_parabolic_curve`: the quartic at `(0, 2)`, `(3/4, 2)`, `(3/4, 1)`.
* `lemma_e_threshold_is_met_at_the_start`: inequality (1).
* `lemma_e_integral_of_the_decay_rate`, `e0_duffing_coefficients`.
* Theorem 7: `axis_change_of_variables_constant`, `axis_integrand_below_one_on_the_unit_interval`,
  `axis_integrand_below_the_power_tail`, `axis_parabolic_slope_is_between_7_12_and_17_12`,
  `axis_first_order_energy_balance`.

`--sorries` lists the twelve named sorries quoted in the joins and in sections 2 to 7. Four are open, not
hand-shown: `a_posteriori_kam_certificate_for_a_given_rational_e`, `rational_point_on_the_stable_manifold_for_e_positive`,
`interior_coverage_of_the_bounded_set`, `rational_e_with_rational_axis_parabolic_speed`.

Not run, as instructed: the test suite, ruff, `general_theorem.chem.py`. No other file was edited.
