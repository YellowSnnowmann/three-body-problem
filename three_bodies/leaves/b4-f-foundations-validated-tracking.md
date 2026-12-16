# b4-f-foundations-validated-tracking: a validated finite-tracking theorem, and the boundary decision it cannot supply

Serves node F1 (the finite-tracking half: "exact sign and finite tracking") of
[`LEAF_B.md`](../../../LEAF_B.md), residual `f-foundations-r7` (the a7 validated
enclosure, the r5 to r9 block of the f-foundations inventory). Kind: computation /
new math. Tractable at 4/5.

Program: [`b4-f-foundations-validated-tracking.totum.py`](b4-f-foundations-validated-tracking.totum.py)
(28 theorems; 7 rest on a named `sorry`; `--sorries` lists exactly the 7 below).

**The assigned lemma is a conjunction, and its two halves have different verdicts.**

* **(E) enclosure convergence is proved-conditional.** For every finite horizon `T`
  with the orbit in a compact collision-free set, a validated interval/Taylor
  enclosure of the flow from a rational start has width `-> 0` as the precision
  grows. The proof rests on the named textbook inputs J1 to J5 (section 0) and a
  machine-checked discrete core (sections 1 to 3). It supplies the finite-tracking
  half of F1 / `f-foundations-r7`. It is not strict: those inputs are named. Section
  4 is an **extension beyond (E)'s hypothesis** (binary close approaches and the
  collision manifold); it adds J6 and is not part of the (E) proof.
* **(B) "boundary equality for transcendental images is soundly decided" is
  refuted as a total decision on unrestricted inputs; on the rational starts Leaf
  B uses it is open.** An enclosure of positive width around a boundary point has
  both signs (machine-checked), so no enclosure rule certifies equality; the exact
  algebra of `a1`-`a4` reaches only the **integral** faces of the boundary; and for
  the non-integral faces the decision is exactly a separation problem
  (`CORE-c3-p2` S2). On computable inputs equality is `Pi^0_1`-complete; on the
  rational starts of Leaf B it is the open statement `Z_Q`. The only sound
  procedure is one-sided (non-equality semi-decided, plus the exact integral
  branch). So the second half of the assigned conjunction is false on the
  **literal, unrestricted reading** the lemma is stated with, and open on the
  rational-start reading. The conjunction is **refuted only in the former sense**;
  on the rational starts it is open, not refuted. The machine-checked part of (B)
  is the scalar enclosure-rule core; the undecidability transfer is read (J7,
  `p2` N1/N3, which inherits `p2`'s H16) and rests on joins H5/H6.

`strict_closed = false`. There are 7 named `sorry`s, the close-approach chart rests
on a quoted source, and the boundary-equality case stays open. This leaf does not
close node F1 and does not decide any rational start. It supplies, honestly, the
finite-tracking content of `f-foundations-r7` and it replaces the half that fails
as literally stated with the statement that is true and that F1 actually needs.

**What is new against the earlier pass of this leaf.** The earlier pass read the
corrected width theorem from `r2-g10`/`b4-x` and left the induction order as a hand
join, and it refuted (B) by citing `p2` N1/N3 wholesale. Here the tracking proof is
self-contained: the mean-value and intermediate-value inputs are named explicitly
(the earlier pass hid them inside `r2-g10`), the preconditioned recursion is reduced
to the checked geometric recursion by a checked step (section 1), the plain box is
**machine-checked** to be non-convergent by Bernoulli (section 1), and the guarded
width induction is carried in the program rather than joined by reading (section 2).
The (B) enclosure-rule core is machine-checked (section 5); the undecidability
transfer is not — it is the read input J7 (`p2` N1/N3, carrying H16) identified with
the box test by join H5. The boundary detail is handed to the sibling
[`b4-f-foundations-threshold-equality-interface`](b4-f-foundations-threshold-equality-interface.md),
r47/r48, rather than re-deriving `p2`.

## 0. The statement, and the exact textbook inputs

Fix rational masses `m_i > 0` and `G > 0`, the state `y`, the collision-free
domain `D` (all gaps `> 0`), the Newtonian field `f : D -> R^n`, real-analytic on
`D`, and a rational start `y0 in Q^n cap D` with maximal flow `phi_t(y0)`.

**Lemma (as assigned).** (E) For every finite horizon `T` with the orbit in a
compact subset of `D`, a validated interval/Taylor enclosure of `phi_t(y0)` has
width `-> 0` as the precision grows. (B) Boundary equality for transcendental
images is soundly decided.

The proof uses seven named textbook results in all. **None is read; each is a
named `sorry`,** except J6, whose algebra is checked since 2026-12-16 (section 4). (E) proper uses J1 to J5; the close-approach extension of section
4 adds J6; (B) uses J7. Beyond these the proof assumes the six hand joins H1 to H6
of section 7, and the library rules `gronwall`, `repeats` and `for_each_n`.

| Input | Statement | Where used |
| --- | --- | --- |
| J1 `picard_lindelof_local_existence_and_uniqueness` | local existence/uniqueness for a Lipschitz field; `T*(y0) > T` on a compact window | sections 1, 3 |
| J2 `the_interval_value_contains_the_range` | the interval value contains the range | sections 1, 2 |
| J3 `taylor_remainder_with_integral_form` | Taylor with integral remainder | sections 1, 2 |
| J4 `mean_value_theorem_for_a_C1_crossing` | the mean value theorem | section 3 |
| J5 `intermediate_value_theorem_for_a_continuous_crossing` | a sign change gives a zero | section 3 |
| J6 `levi_civita_and_ks_regularize_a_binary_collision` | LC/KS regularity of a binary collision; **checked since 2026-12-16** (rests on J1) | section 4 |
| J7 `no_enclosure_rule_decides_a_transcendental_boundary_equality` | `p2` N1 with N3; inherits `p2`'s H16 | section 5 |

J4 and J5 are listed **explicitly** here; the earlier pass left them inside the
read theorem `r2-g10`. J1, J2, J3 and J6 are the four steps the task names.

## Sources, and whether they were read

Read for this leaf:

* [`a7-section-propagation.md`](a7-section-propagation.md) and its `.totum.py`: the
  three sorries (`validated_enclosure_converges`,
  `transversal_first_crossing_enclosure`,
  `boundary_equality_for_transcendental_images`), Theorem 1 (integral saturation)
  and Theorem 2 (conditional enclosure). Reading (a) is false there; U1 decides
  the integral faces exactly; U2 (H-bd) is the open non-integral face.
* [`r2-g10-textbook-validated-enclosure-width.md`](r2-g10-textbook-validated-enclosure-width.md)
  and `.totum.py`: the plain bound `exp(LT)(delta + N eps + C h^p T)` is false
  (exact counterexample); the corrected `guarded_gronwall_up_to_n` and the guard
  `exp(Lam T) theta <= rho` with `Lam = L + D h^p + K rho`. The guarded induction
  is re-proved here so this leaf does not rest on a read theorem for its order.
* [`r2-g10-textbook-interval-newton-crossing.md`](r2-g10-textbook-interval-newton-crossing.md)
  and `.totum.py`: T0 to T6, the containment `t* in N(X) cap X`, the halving, and
  the correction that `g' >= m > 0` must hold on the **whole** window.
* [`p2-no-algebraic-certificate.md`](p2-no-algebraic-certificate.md): N1 (no
  positive-width enclosure rule certifies equality), N3 (`Pi^0_1`-complete on
  computable inputs), N4 and `Z_Q` (open on rational inputs).
* [`CORE-c3-p2.md`](CORE-c3-p2.md): "S2. Barrier: P2 is a separation problem";
  membership is decidable iff a computable separation exists.
* [`b4-f-foundations-threshold-equality-interface.md`](b4-f-foundations-threshold-equality-interface.md):
  r47/r48, the C^1 hypersurface `{Delta = 0}`, the enclosure-rule obstruction, and
  `Z_Q`. This leaf defers the boundary detail to it.
* [`b4-x-integration-validated-flow.md`](b4-x-integration-validated-flow.md): the
  reusable kernel K1 to K5, in particular K3's **preconditioned** width recursion.
* [`b4-a-admission-validated-first-section.md`](b4-a-admission-validated-first-section.md)
  and [`b4-a-admission-section-propagation.md`](b4-a-admission-section-propagation.md):
  headers, for the shared J2/J3 and the open H-bd interface.
* `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, and the
  f-foundations section of [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md).

Quoted, **not read**:

* Picard-Lindelof / Cauchy-Lipschitz (Coddington-Levinson, Hartman); the
  mean value theorem and intermediate value theorem; Taylor's theorem.
* Gronwall (1919). The `gronwall` primitive is used as the library rule
  ([`docs/specs/growth.md`](../../../worktrees/totum/docs/specs/growth.md)).
* Moore, *Interval Analysis*; Neumaier; Lohner (AWA); Makino and Berz (Taylor
  models); Tucker (Validated Numerics).
* Levi-Civita (1920); Kustaanheimo-Stiefel (1965); Stiefel-Scheifele; McGehee
  (triple-collision compactification).

Nothing rests on an unread source beyond the statement a named `sorry` carries. No
float run is used; every number the program touches is exact.

## 1. (E), steps 1 and 2: existence, the Gronwall core, and the two recursions

**Local existence (J1).** `f` is analytic off collisions, hence locally Lipschitz;
on the compact window `[0,T] x K0` the Lipschitz constant `L` is finite and `T*(y0)
> T`. This makes `phi_{kh}(y0)` a single point a box must contain.

**Gronwall core (checked).** For two nearby solutions, `g = |phi_t(a) - phi_t(b)|^2`
obeys `g' <= 2L g + c`, whose solution is Gronwall's bound; the scalar test field
`x' = x`, `y' = y + d` gives `g' <= 3g + d^2` because `3g + d^2 - g' = (x-y+d)^2
>= 0`. The program's `two_trajectories_drift_by_at_most_the_gronwall_factor` calls
the library `gronwall` with `grows_by=3`, `adds=d^2` and the square as its hint. It
**proves** the inequality; it is not assumed.

**The two recursions (checked).** A one-step width gives `w_{k+1} <= A w_k + b`.
Cleared of division, its closed form
`(A-1) w_k <= (A-1) w_0 A^k + b(A^k - 1)` is the `repeats` induction
`the_width_recursion_has_the_geometric_closed_form`.

The two branches:

* **Plain box.** The factor is `(1 + L h)^N`. By Bernoulli,
  `the_plain_interval_factor_is_never_below_the_linear_growth` checks `(1+a)^n >=
  1 + n a` for `a >= 0`, i.e. `(1 + L h)^N >= 1 + L T`. So the plain factor is at
  least `1` and is never driven to `0` by taking `h` small. The earlier form
  `w_N <= exp(LT)(delta + N eps + C h^p T)` is **false** (`r2-g10` section 2 has an
  exact one-step counterexample). A plain interval box does not converge.
* **Preconditioned (Lohner / mean value).** With the guard `w_n <= rho`,
  `the_guard_makes_the_preconditioned_recursion_geometric` checks
  `(1 + K h w_n) w_n + b <= (1 + K h rho) w_n + b`, so the preconditioned recursion
  is dominated by the geometric recursion with `A = 1 + K h rho`. Then
  `(1 + K h rho)^N <= e^{K T rho}` and the accumulated remainder is a geometric sum
  that tends to `0` (`b h^p -> 0`, and the rounding term needs `eps = o(h)`).

## 2. (E), step 2b: the width bound and its guard, carried in the program

`the_guarded_induction_gives_the_preconditioned_width_bound` is the discrete core
of `r2-g10` Theorem 4, re-proved here rather than read: with `w' = G w + b - sl`,
`0 <= G <= E`, `0 <= sl <= G w + b` for `k < N`, it keeps
`w_k <= Q_k (w_0 + k b)` with `Q_k = E^k`, `Q_k R_k = E^N = QN`, `Q_k <= QN`. The
guard `w_k <= rho` follows from `QN (w_0 + N b) <= rho`, so **the induction order
is not a hand join** in this leaf. The constants are those of `r2-g10` /
`b4-x` K3: `A = exp(hL)(1 + D h^{p+1})`, `Kap = K h`, `b = eps + C h^{p+1}`,
`E = A + Kap rho <= exp(Lam h)`, `Lam = L + D h^p + K rho`. Every factor tends to
its limit: `e^{K T rho} -> 1`, `delta -> 0`, `N eps -> 0`, `b T h^p -> 0`, `T`
fixed. This is the reading that is now checked as far as exact algebra allows; the
identification of the step's constants with `r2-g10`'s is a reading (join H1).

## 3. (E), step 3: interval Newton isolates the crossing time

The section is `g = 0`, `Sigma = {g = 0, gdot > 0}`, `g` polynomial over `Q`
(the far-body Jacobi radius, squared). Along the orbit `G(t) = g(phi_t(y0))` is
`C^1`. With J4 (MVT) and J5 (IVT):

* if `G` changes sign and `Gdot >= m > 0` on the **whole** window (a certified
  lower bound from the flow enclosure), then `G` has exactly one zero `tau`, it is
  the first, and `tau in N(X) = c - G(c)/Ghat'(X)` for every `X` containing `tau`
  (T1). The containment algebra is checked:
  `the_interval_newton_operator_contains_the_root_right` and `..._left`;
* `N(X) cap X` lies in one half of `X`. Since `g(c) = s(c - tau)` with `s > 0`,
  the sign of `g(c)` picks the side of `c` that `tau` lies on, and every Newton
  image `c - g(c)/q` (`q > 0`) is on that side; with `X = [c - w, c + w]` about
  its midpoint `c`, the point of `N(X) cap X` therefore lies in `[c - w, c]` or
  `[c, c + w]` (`the_interval_newton_intersection_lies_in_one_half`, checked
  sign/side algebra). So the width halves at every step
  (`the_interval_newton_width_halves_at_every_step`) and
  `width(X_k) <= T/2^k -> 0` (`the_interval_newton_width_tends_to_zero`,
  Archimedes). That `X` is symmetric about `c` and `g(c) = s(c - tau)` are the MVT
  join (H3); the sign/side and width algebra is checked.

By uniform continuity of the flow on the compact window, the section box
`B_k = FlowBox_k(X_k)` contains `Phi(y0)` and `width(B_k) -> 0`. This is the `a7`
Theorem 2 convergence, now with the whole-window hypothesis that `a7` missed
(`g = (t-1)(t-2)(t-3)` on `[0,4]` is the counterexample; the program keeps the
`r2-g10` check `local_transversality_does_not_give_first_crossing` out of scope
here, since `a7` states the correction).

## 4. Extension beyond (E): close approaches need the LC/KS chart

(E) as stated assumes the orbit stays in a compact collision-free set, so all gaps
stay `>= d > 0`. This section is an **extension beyond that hypothesis**, not part
of the (E) proof; it treats a binary close approach (and, through the regularized
chart, the collision manifold itself). The (E) conclusion for the collision-free
case rests on sections 1 to 3 alone.

A binary close approach breaks the `>= d > 0` assumption.
The unregularized field with `rho_ij = 1/r_ij` adjoined has unbounded `L, D, K` as
`r -> 0`, so the preconditioned enclosure does not converge through a collision.
For the close pair use Levi-Civita (planar) or Kustaanheimo-Stiefel (spatial):

* planar: `x = u^2 - v^2`, `y = 2uv`, so `r = |u|^2`
  (`the_levi_civita_squared_map_preserves_the_radius_squared`);
* spatial: `x = L(u)u` with the 4x4 KS matrix `L(u)`. Its rows have common squared
  norm `|u|^2` and are pairwise orthogonal
  (`the_ks_matrix_rows_have_the_same_squared_norm`,
  `the_ks_matrix_rows_are_pairwise_orthogonal`), so `L^T L = |u|^2 I` and
  `|x| = |u|^2` (`the_ks_map_preserves_the_squared_length`).

Set `dt/ds = r = |u|^2`, positive for `u != 0`. The two-body field becomes analytic
at `u = 0` (J6), so J1 applies at the collision and the enclosure of steps 1 to 3
converges in `(u,s)`. **Transfer back:** on a compact tube `|u| <= R`,
`|LC(u) - LC(p)| <= 2R |u - p|`, from
`the_squared_modulus_of_a_difference_of_squares_factorizes` and
`the_sum_of_two_vectors_in_a_ball_stays_in_double_the_ball`; since `dt/ds = r` and
`r` is bounded on the tube, a physical-time bracket is recovered from `t = int r ds`.
A **boundary start** on the collision manifold (`u = 0`) is a regular point of the
regularized flow: this is the task's "boundary starts need the regularized chart".
**J6, checked (2026-12-16).** The regularized equations are written as rates in `s`
and checked with `change`: planar in `the_levi_civita_equation_gives_newton_with_the_tide`,
spatial in `spatial_kustaanheimo_stiefel_identities` of `p1-certified-prefix`. The rates
of `(u, w, h)` are polynomials (for the two-body field, `u' = w`, `w' = (h/2) u`,
`h' = 0`). Off a collision they give `x'' = -kappa x / |x|^3 + P` where the constraints
hold, and both constraints are kept. Read: a polynomial field is analytic and so
locally Lipschitz; the chain rule for `dt/ds = r`; a rate 0 keeps a value. J6 calls J1.

A *simultaneous* (triple) collision is not regularized by pairwise LC/KS; it needs
McGehee / Sundman (quoted, not read) and is reported, not claimed.

## 5. (B) is refuted on unrestricted inputs: the boundary decision, and its open core

Let `Omega` be semialgebraic over `Q` and `Phi(y0)` the first section image.

**(a) No enclosure rule certifies equality.** A box of positive width containing a
boundary point has points on each side (checked:
`a_positive_width_box_around_a_boundary_point_has_both_signs`), so it neither
proves `g = 0` nor `g != 0` (`a_box_containing_the_boundary_does_not_decide_equality`).
A box strictly on one side decides non-equality
(`a_box_strictly_on_one_side_decides_non_equality`), and a box at a margin beyond
its half-width keeps its side (`a_box_at_a_margin_from_the_boundary_keeps_its_side`)
— the positive interior/complement half. So no refinement of a box that contains
the equality settles it by enclosure. This is `p2` N1.

**(b) Exact algebra reaches only the integral faces.** `a1`-`a4` decide sign and
order in `Q(sqrt s_1, ..., sqrt s_k)`. For an exact integral `I` the value at the
image is the value at the start, `I(Phi(y0)) = I(y0)`; with `y0` rational, a face
`{E = E0}` or `{|L|^2 = c}` is then one exact comparison at the start. The
comparison part is checked on the planar-Kepler toy
(`an_integral_boundary_face_is_decided_at_the_rational_start`: `|L|^2 = (x w - y
u)^2 >= 0`, and the sign of `|L|^2 - c` is decided by exact arithmetic in two
exhaustive branches). What is **not** checked is the conservation `I(Phi(y0)) =
I(y0)`, which is join H5; the flow value at a non-integral face is a value of the
analytic flow and need not be algebraic, so the exact algebra does not reach it.

**(c) The total claim fails on unrestricted inputs; it is open on rational
starts.** No sound enclosure decider exists (a); no sound exact-algebraic decider
reaches a non-integral image (b). By `CORE-c3-p2` S2 the decision is exactly a
separation problem: `Z_sec` is decidable iff a computable `phi > 0` exists with
`Delta != 0 => |Delta| >= phi`. On computable inputs equality is `Pi^0_1`-complete
(`p2` N3); on rational inputs `Z_Q` is open (`p2` N4). Hence "boundary equality for
transcendental images is soundly decided" is **false as a total decision on
unrestricted inputs (false outright on computable inputs), and open on rational
inputs**. `no_enclosure_rule_decides_a_transcendental_boundary_equality` is the
named `sorry` carrying the `p2` N1/N3 input. Its contents are **read**, not checked
here: `p2` N1/N3 is that leaf's own sorry, it inherits `p2`'s H16 (note 16, a hand
proof under review), and the transfer from the box test to "a sound enclosure
rule" is join H5. The machine-checked core is the scalar dichotomy of (a) only.

**Corrected statement (B-sound).** Non-equality with a non-integral boundary is
semi-decided; equality is decided exactly on the integral faces; the non-integral
equality is the open statement `Z_Q` / H-bd. The boundary detail (the C^1
hypersurface, the enclosure-rule obstruction, `Z_Q`) is in
[`b4-f-foundations-threshold-equality-interface`](b4-f-foundations-threshold-equality-interface.md),
r47/r48; this leaf points to it instead of re-deriving `p2`. The alternative
reading — "boundary" = the section `g = 0` itself, decided by the polynomial test
`g(y0) = 0` — is true but is not `a7`'s sorry.

## 6. Status of the lemma, and the corrected pairing

| Half | Verdict | Basis |
| --- | --- | --- |
| (E) enclosure convergence | **proved-conditional** | named inputs J1 to J5; checked discrete core (sections 1 to 3) |
| (B) boundary equality decided | **refuted as a total decision on unrestricted inputs; open on rational starts** | section 5; `p2` N1/N3 (read, inherits H16); `Z_Q` open |
| the conjunction | **refuted on the literal unrestricted reading; open on rational starts** | (B) false only in the former sense |
| (E) `and` (B-sound) | **proved-conditional** | (E) with the one-sided boundary test and the exact integral branch |

So `f-foundations-r7` is **partially** resolved: the finite-tracking half is
supplied conditionally, and the boundary half is shown not to be a decision problem
with the claimed answer on unrestricted inputs, while it stays open on the rational
starts Leaf B uses. Node F1 is not closed; no rational start is decided.

## 7. Hand joins (no program checks them)

* **H1.** The constants of the preconditioned recursion (`A`, `b`, `L`, `D`, `K`,
  `rho`) and the guard `exp(Lam T) theta <= rho` are those of `r2-g10` Theorem 4 /
  `b4-x` K3 (read). The induction and its closed form are checked here.
* **H2.** The linear test field carries the exact Gronwall structure of two nearby
  solutions (`K = 3`, `c = d^2`); the general-field step `g' <= 2L g + c` is the
  same algebra with `L` in place of `1`. The scalar arithmetic is checked; the
  identification is by reading.
* **H3.** The interval-Newton step joins the checked sign/side and containment
  algebra to J4 (MVT) and J5 (IVT): that `G(c) = s (c - tau)` with `s in
  Ghat'(X)`, and that `X` is symmetric about its midpoint `c` so the half has
  width `w` (half of `2w`), are readings; the sign/side algebra and the
  containment are checked.
* **H4.** LC/KS physical transfer: the Lipschitz constant `2R`, and recovery of
  physical time from `dt/ds = r`. The two polynomial facts are checked; the
  continuity / IVT step is by reading.
* **H5.** The identification of the box test with "a sound enclosure rule" (a
  definition of enclosure soundness), the split of `bd Omega` into its integral
  and non-integral parts (`a7` U1/U2), and the conservation `I(Phi(y0)) = I(y0)`
  for an exact integral `I`. The exact comparison at the start is checked; the
  conservation is read.
* **H6.** A non-integral boundary gives a transcendental image (generic analytic
  flow value); not a transcendence theorem for every start, and the rational-start
  existence is exactly the open `Z_Q`.

## 8. Run

```sh
uv run totum three_bodies/leaves/b4-f-foundations-validated-tracking.totum.py
uv run totum --sorries three_bodies/leaves/b4-f-foundations-validated-tracking.totum.py
```

Since 2026-12-16 the first prints `not finished (29 theorems; resting 7 on sorry,
16 on assumptions)`: 6 `sorry`s are named inputs of section 0, J6 rests on J1, and
the regularized equations add two theorems under `r > 0`. Before, it printed
`not finished (28 theorems; resting 7 on sorry, 14 on
assumptions)`: the 7 `sorry`s were the named inputs of section 0, and the 14 on
assumptions are, one each, the single `gronwall` call plus the thirteen theorems
that are proved under a `given` (the `show`/`repeats` theorems with hypotheses,
reported once per theorem, not once per hypothesis). The second lists exactly:

* `picard_lindelof_local_existence_and_uniqueness` (J1);
* `the_interval_value_contains_the_range` (J2);
* `taylor_remainder_with_integral_form` (J3);
* `mean_value_theorem_for_a_C1_crossing` (J4);
* `intermediate_value_theorem_for_a_continuous_crossing` (J5);
* `no_enclosure_rule_decides_a_transcendental_boundary_equality` (J7 = `p2` N1/N3).

`ruff check` and `ruff format --check` pass on the program. This leaf adds no
theorem to `general_theorem.totum.py`. A run of
`uv run totum --sorries three_bodies/general_theorem.totum.py` gives
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` and lists the
one sorry `what_is_left_is_open` at line 328; the file is unmodified by this leaf.

## 9. Relation to the other leaves

* Supersedes `a7`'s `validated_enclosure_converges` by (E) with the corrected
  rate, replaces `transversal_first_crossing_enclosure` by the whole-window
  interval-Newton isolation, and keeps `a7`'s
  `boundary_equality_for_transcendental_images` as the **open** statement, now
  refuted as a total decision.
* Discharges the named sorry
  `enclosure_width_tends_to_zero_as_precision_grows` of
  [`b4-f-foundations-p1-computable-interface`](b4-f-foundations-p1-computable-interface.md)
  (conditionally), and the Gronwall join of
  [`b4-x-integration-validated-flow`](b4-x-integration-validated-flow.md).
* Agrees with [`b4-a-admission-validated-first-section`](b4-a-admission-validated-first-section.md)
  and [`b4-a-admission-section-propagation`](b4-a-admission-section-propagation.md)
  on J2/J3 and H-bd; adds the close-approach case (LC/KS) they exclude by
  compactness.
* Defers the boundary detail to
  [`b4-f-foundations-threshold-equality-interface`](b4-f-foundations-threshold-equality-interface.md)
  (r47/r48) and does not re-derive `p2`.
* Where a theorem would depend on H (the polar band), only the interface is
  stated. Nothing here uses H, H1 to H7, or H771 to H774.

## Hand joins and sorries (summary)

Hand joins: H1 to H6 above. Sorries: `picard_lindelof_local_existence_and_uniqueness`,
`the_interval_value_contains_the_range`, `taylor_remainder_with_integral_form`,
`mean_value_theorem_for_a_C1_crossing`,
`intermediate_value_theorem_for_a_continuous_crossing`,
`levi_civita_and_ks_regularize_a_binary_collision`,
`no_enclosure_rule_decides_a_transcendental_boundary_equality`. `strict_closed = false`.
