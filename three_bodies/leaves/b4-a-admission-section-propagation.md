# b4-a-admission-section-propagation: the section map at the first return

Serves node A of `LEAF_B.md`. Residual `a-admission-r7` (a7 section
propagation: its three conditional steps and the boundary join). Kind:
reduction, with a corrected positive part. Program:
`b4-a-admission-section-propagation.chem.py` (17 theorems; `--sorries`
lists 3).

**Status: proved-conditional.** Kept and proved: the integral saturation
`Omega*` propagates to **every** section return (Theorem P), and the first
crossing is **localised to any precision by an explicit**
**separation-free modulus** (Theorem L), under a hypothesis strictly weaker
than the whole-window monotonicity the sibling leaf uses. Named as the
honest obstruction: the localisation is a **semi-decision**, not a decision
(Obstruction O1), and the exit state and the boundary test are decided **iff**
a positive separation is certified, with the equality the open statement H-bd
(Obstruction O2). Strict closure is **not** claimed: two named `sorry` steps
of standard analysis stand and one statement (H-bd) is open.

This leaf does not close node A and does not decide any rational start.

## What the previous attempt got wrong (the attack)

The previous version of this leaf reached the same high-level verdict but
made three claims that are corrected here. The task says not to repeat its
reduction, so the corrections are the point.

1. **It called the whole procedure "a semi-decision in the separation
   `delta`".** That is wrong for the crossing *geometry*. Its own sections
   3.3 and 3.4 decide the crossing time and the section point at an explicit
   count `k = ceil(log2(...))` that mentions **no** `delta`: the geometry is
   decided, not semi-decided. Only the Omega-membership and the graze are
   semi-decided, and the search for the crossing is semi-decided for a
   *second, geometric* reason (`tau` finite), which it missed. So the
   obstruction has two independent halves, O1 (this leaf) and O2.

2. **It mapped the wrong a7 sorry.** Its section 4 says a7's
   `boundary_equality_for_transcendental_images` is replaced by its
   transversality/grazing separation. But that a7 sorry is about
   `Phi(x0) in bd Omega` (a7's (U2)); the grazing `g'(tau) = 0` is a7's
   (U3), a different degeneracy (a7 keeps them apart). This leaf separates
   them: the exit state (graze) is section 5.1 below; the boundary test is
   sections 5.2 and 5.3.

3. **It inherited whole-window monotonicity and reported it as needed.** It
   used the sibling leaf's (H2) `g' >= m > 0` on the whole window. That is
   strictly stronger than necessary: a certified **negative prefix** plus a
   sign change suffices (a7's own route). Section 3 gives a concrete witness
   where (H2) is false and the crossing is still localised.

It also carried a `sorry` for real analyticity of the flow. That step is
**not** needed for the box convergence: soundness and the width come from
J2, the bracket comes from J3, and the time-Lipschitz bound `wB <= M wX` is
elementary. The sorries drop from four to three.

## Joins made by reading, and sources

Read for this leaf:

- `a7-section-propagation.md` (read in full): Theorem 1 (integral
  saturation), Theorem 2 (conditional enclosure), the three sorries
  `validated_enclosure_converges`, `transversal_first_crossing_enclosure`,
  `boundary_equality_for_transcendental_images`, and the split of the
  undecided boundary into (U1) integral (exact at the start), (U2)
  transcendental (H-bd), (U3) infinite or tangential.
- `b4-a-admission-section-propagation.md` (the previous version of this
  leaf, read in full): its Theorems P and S and the three corrections above.
- `r2-g10-textbook-validated-enclosure-width.md` (read in full): the
  **corrected** width estimate (Theorem 4, Corollary). The naive bound
  `w_N <= exp(LT)(delta + N eps + C h^p T)` is **false** there (an exact
  counterexample); the usable form carries `exp(T(D h^p + K rho)) -> 1` and
  needs `N eps -> 0`. This is J2.
- `r2-g10-textbook-interval-newton-crossing.md` (read in full): T0-T6, and
  the correction that `g' >= m > 0` must hold where uniqueness is claimed.
  Its T1-T6 only need the bound on the current bracket, which is why J3
  below is stated for the bracket. This is J3.
- `b4-a-admission-validated-first-section.md` (read): the trichotomy, the
  first-section test, and its proof that the box convergence needs only
  continuity. Its (H2) whole-window hypothesis is corrected in section 3.
- `p2-no-algebraic-certificate.md` (read): N1 (no positive-width enclosure
  rule certifies equality). This is the scalar core of O2.
- `CORE-c3-p2.md` (read, "S2. Barrier"): membership is decidable iff a
  computable separation `phi` exists. That is the shape of O2.
- `b4-a-admission-tight-invariant-admission.md` (read, sections 1 to 6):
  the integral-saturation theorem and the exact membership test of kind (V).
  This leaf does not re-prove them; section 5 cites them for the integral
  part of the boundary.
- `a6-parametric-family-qe.md`, `a1-sqrt-independence.md` (read): the exact
  membership test and the zero test, used as stated.
- `LEAF_B.md` (rows A, S1, S2, M1), `CONTINUE.md`, `leaves/README.md`,
  `ROUND2.md`.

**Not read** for this leaf: Lohner, Makino-Berz, Tucker, Neumaier, Moore.
No float run is used. Nothing rests on an unread source beyond the statement
a named `sorry` carries. (a1-a4 and a6 are read as files, not re-proved.)

## 1. Setting

Fix rational masses and `G`, a rational start `x0`, and the collision-free
flow `phi_t` on `[0, T*(x0))`. The section is `g = 0` with `g` a polynomial
over `Q` (the squared far-body Jacobi radius), `Sigma = {g = 0, gdot > 0}`.
Let `I = (I_1, ..., I_k)` be polynomial first integrals (for three bodies:
the energy `E` and the angular momentum `L`), and let `Omega subset Sigma`
be semialgebraic over `Q`. Define the saturation

    Omega* = { c in R^k : for every y in Sigma with I(y) = c, y in Omega }.

`Omega*` is semialgebraic over `Q` by a6 (a "for all y" formula). A start
`x0` with `g(x0) < 0` has `tau(x0) = inf { t > 0 : g(phi_t x0) = 0 }` (maybe
infinite) and `Phi(x0) = phi_{tau}(x0)`.

## 2. Theorem P: the integral saturation propagates to every return

**Theorem P.** If the orbit meets `Sigma` at `y_0 = Phi(x0), y_1, y_2, ...`
(each an outward crossing of `g = 0`), and `I(x0) in Omega*`, then
`y_n in Omega` for every `n`.

Proof. `I` is a first integral, so `I(y_n) = I(x0) = c` for every `n`. Each
`y_n in Sigma` by definition. By the definition of `Omega*`, every `y in
Sigma` with `I(y) = c` lies in `Omega`; take `y = y_n`. QED.

No dynamics beyond conservation of `I` and no enclosure is used. The test
`I(x0) in Omega*` is exact and is decided at the **start**: `I(x0)` is a
value at a rational point (a5: `E`, `L`, `|L|^2` are exact), and `Omega*` is
given by a6. The program checks that a value of a first integral and the
truth of a test that reads only that value are carried unchanged through
every return (`the_invariant_and_its_test_are_carried_through_every_return`,
a `repeats`), and the toy saturation `{|L|^2 >= 4}` decided at a rational
start (`the_toy_saturation_is_decided_at_the_start`).

**Limit (not proved here).** The Leaf-B certificates (the gap floor `d`, the
margin `u` = inner pair energy minus `E`) use the inner pair energy, which is
**not** an exact integral, so `Omega*` is expected to be empty or far
smaller (a7 section 2). Emptiness is not shown; it is the interface J4, left
open and named (a7.1 below).

## 3. Theorem L: separation-free localisation of the first crossing

### 3.1 The corrected hypothesis

The sibling leaf assumes `g' >= m > 0` on the **whole** window (its (H2)),
following r2-g10's correction that local transversality does not give the
*first* crossing. The whole-window bound is sufficient but not necessary.
a7's own route is weaker and sufficient:

**(Hyp-L).** On a certified collision-free window `[0, T]`:

1. `g` is certified `< 0` on the closed prefix `[0, t-]` (a finite cover by
   sound enclosures of `g`);
2. `g(t+) >= d > 0` for some rational `t+ <= T`, `d > 0`;
3. `g' >= m > 0` on the bracket `[t-, t+]`, `m > 0` (a sound enclosure of
   `g'` over the bracket).

Items 1 and 2 give a sign change on `[t-, t+]`, and because `g < 0` on all
of `[0, t-]` the change brackets the **first** zero `tau in [t-, t+]`: no
monotonicity on the window is used, so a critical point of `g` inside the
window is allowed. Item 3 is the extra input interval Newton (J3) needs on
the **bracket** (not the whole window); together with items 1 and 2 it is
strictly weaker than the sibling leaf's (H2) `g' >= m > 0` on `[0, T]`.

The program checks the scalar logic
(`a_certified_negative_prefix_pins_the_first_crossing`: from `gpre <= -d` and
`gtp >= d`, `d > 0`, conclude `gpre < 0` and `gtp > 0`).

### 3.2 A witness that the sibling's hypothesis is strictly stronger

Take `g(t) = t^3 - 3t - 1` on `[0, 2]`. Then `g(0) = -1 < 0`, the critical
point `t = 1` has `g(1) = -3 < 0` and slope `0`, `g` is convex there
(`g'' = 6t >= 0`), `g(7/5) = -307/125 < 0`, and `g(2) = 1 > 0`. So `g < 0` on
`[0, 7/5]` and the first zero lies in `[7/5, 2]`, yet `g'` vanishes at
`t = 1` inside the window, so **no** `m > 0` has `g' >= m` on `[0, 2]`. The
whole-window hypothesis is false here; the localisation of (Hyp-L) still
holds. All values are exact rationals
(`a_critical_point_before_the_crossing_kills_whole_window_monotonicity`).

### 3.3 The crossing-time and section-point moduli

By J3, interval Newton on a bracket `[t-, t+]` that contains the first zero,
with `g' >= m > 0` on the **bracket**, gives `tau in X_k` and
`width(X_k) <= (t+ - t-)/2^k`. With count `ck = 2^k`, `w ck <= T` and
`xi ck >= T` give `w <= xi` (`the_crossing_time_modulus_needs_no_separation`):
the count `k = ceil(log2(T/xi))` localises `tau` to within `xi`. The
section-point box is Lipschitz in the time bracket, `wB <= L wX` with
`L = M` the speed bound; from `wX ck <= T` and `xi ck >= L T` follows
`wB <= xi` (`the_section_point_modulus_needs_no_separation`). So the first
crossing **time** and the first **section point** are decided to any
requested precision at an explicit rational count. Neither claim mentions
`delta` or the boundary of `Omega`: the crossing geometry is decided
**separation-free**. The existence of the count is Archimedes
(`the_limiting_width_is_zero`, a `for_each_n`).

### 3.4 The box modulus (the corrected width, J2)

By J2 (`r2-g10-textbook-validated-enclosure-width` Theorem 4, read), with
step `h = T/N`, order `p`, per-step rounding `eps`, start width `delta0 = 0`,
and `Lam = L + D h^p + K rho`, under the guard `exp(Lam T) theta <= rho` with
`theta = N eps + C h^p T`:

    w(X_N) <= Gamma theta,   Gamma = exp(Lam T) = exp(L T) exp(T(D h^p + K rho)).

Take `eps = h^2 = T^2/N^2`. Then `theta(N) = T^2/N + C T^{p+1}/N^p`, and for
`N >= 1`, `p >= 1`, `N^p >= N`, so `theta(N) <= (T^2 + C T^{p+1})/N`. The
guard holds for large `N`; on it `rho <= r/2`, `h <= 1`, so
`Gamma <= Gbar := exp(T(L + 2D + K r))`. Hence
`N*(xi) = max(N_guard, ceil(2 Gbar (T^2 + C T^{p+1})/xi))` gives `w <= xi`
for `N >= N*(xi)`, an explicit computable modulus. The sound enclosure, its
width, and the time-Lipschitz bound `wB <= M wX` are the content of the J2
`sorry`; nothing else is assumed. The naive bound is **not** used (it is
false in r2-g10).

## 4. Obstruction O1: the localisation is a semi-decision

The procedure over windows `T = 1, 2, 3, ...` is:

    run the validated integration to the window T and ask whether (Hyp-L)
    holds; if it does, output the crossing box and stop; else raise T.

It halts when a crossing is certified in a finite window
(`a_crossing_in_a_window_survives_every_larger_window`: a crossing in
`[0, T1]` survives every larger window). It **never** halts on "no crossing
ever": a window with `g < 0` throughout has no crossing, yet a crossing at
`tau in (T1, T2]` still holds
(`a_failed_window_does_not_forbid_a_later_crossing`). So the crossing
existence `tau(x0) < infinity` is **semi-decided** from the positive side and
not from the negative. This is exactly the whole-future compact-tail
question (S2, M0, `m0-tail-spin-floor`), and it is the geometric half of the
obstruction the previous attempt missed. The previous attempt's "semi-decision
in `delta`" is therefore incomplete: there are **two** independent
semi-decisions, this one and O2.

## 5. Obstruction O2: the exit state and the boundary test are a decision iff a separation exists

### 5.1 The exit state

The first crossing is a section point (`Sigma = {g = 0, gdot > 0}`) precisely
when the crossing is **transversal**, `g'(tau) > 0`; a grazing
`g'(tau) = 0` is a7's (U3), a different degeneracy from the boundary of
`Omega`. If the enclosure of `g'` has a lower bound `m > 0` on the bracket,
then `g'(tau) >= m > 0`: the crossing is transversal and cannot be a graze
(`transversality_margin_separates_from_grazing`: any box of width `wd < m`
keeps a strict positive sign). If `g'(tau) = 0` or the enclosure does not
separate, nothing decides it. So the exit state is decided **iff** a positive
transversality margin is certified.

### 5.2 The boundary test

The boundary test is `Phi(x0) in bd Omega`. By CORE-c3-p2 (S2-l1) such a
membership is decided **iff** a computable separation `phi` exists with
`Delta != 0 => abs(Delta) >= phi`. The scalar core: at a positive separation
a box of width below it decides one side (a6 reads membership); at
`Phi(x0) in bd Omega` **every** box of positive width has both sides
(`separation_puts_the_box_on_one_side`,
`a_box_around_the_boundary_straddles_it`, the core of p2-N1), so no enclosure
decides equality. The equality is the open statement **H-bd**.

### 5.3 The integral part of the boundary is decided at the start

If the relevant face of `bd Omega` is given by an exact integral (`{E = E0}`
or `{|L|^2 = c}`), the test `I(x0) in bd Omega*` is exact at the rational
start (Theorem P plus a6 and the a1-a4 zero test). This is a7's (U1) and the
(B1) half of the sibling leaf; the tight-invariant leaf proves the
integral-saturation and the kind-(V) membership tests (its sections 5, 6),
and this leaf does not re-prove them. The **non-integral** boundary is H-bd.
So the boundary test is: exact at the start on the integral part, decided at
a positive separation, and open at a transcendental equality.

## 6. Reduced statements a7.1-a7.4

- **a7.1** (exhibit one real B certificate `Omega` and decide whether
  `Omega*` is nonempty). Still open; the interface J4. Not decided.
- **a7.2** (H-bd). Open, named exactly as
  `transcendental_boundary_equality_is_open`; the integral part is exact.
- **a7.3** (are (H1), (H2) implied by S1, S2?). Answered in the negative
  for the old (H2): the corrected (Hyp-L) replaces whole-window monotonicity
  and separates the crossing geometry (separation-free) from the exit state
  (a positive margin). The existence of the crossing is a separate
  dovetailed branch, as a7 allowed.
- **a7.4** (J2 for the three-body field with the checker's rounding rules).
  Open; the box modulus of section 3.4 is stated in terms of J2's width
  estimate, the named `sorry`.

## 7. What is proved, and what is conditional

**Proved by hand (with exact-arithmetic checks):** Theorem P (propagation to
every return); the corrected localisation hypothesis (Hyp-L) and the witness
that it is strictly weaker than whole-window monotonicity; the **arithmetic**
of the separation-free crossing-time and section-point moduli of section 3.3
(their geometric input is J3, conditional below); the **arithmetic** of the
box modulus `N*(xi)` of section 3.4 (its input is J2, conditional below); the
transversality separation; the boundary dichotomy (a positive separation
decides, equality does not); the branch by the sign of the separation; the two
semi-decision facts O1; the limiting width is zero.
**Conditional on named steps (standard analysis):**

- J2, `the_section_box_localisation_modulus`: the corrected width (r2-g10
  Theorem 4, read) and the time-Lipschitz bound. Its own S0, S1, S3, J4 are
  the sorries of `r2-g10-textbook-validated-enclosure-width`.
- J3, `interval_newton_localises_the_first_crossing`: interval Newton on the
  bracket (r2-g10 T0-T6, read). Its MVT and IVT are its sorries.
- a1-a4 and a6, used as stated in their leaves.

**Open (a named `sorry`, no proof offered):**

- `transcendental_boundary_equality_is_open` (H-bd): whether a rational start
  can have a transcendental boundary equality or a tangential first crossing.

**Not claimed:** closure of node A; that any given Leaf-B certificate is
decidable (depends on `Omega*` nonempty, a7.1); that `tau` is finite for any
start; any decision of a rational start.

## 8. Relation to a7 and the sibling leaves

- Keeps a7's Theorem 1 and extends it from one application of `Phi` to every
  return (Theorem P). No new dynamics.
- Supersedes a7's `validated_enclosure_converges` by the box modulus of
  section 3.4 (on the corrected width of r2-g10), and **drops** the separate
  analyticity `sorry`: soundness (J2) plus the bracket (J3) plus the
  elementary time-Lipschitz bound give the convergence.
- Supersedes a7's `transversal_first_crossing_enclosure` by the
  separation-free moduli of section 3.3, with the weaker hypothesis (Hyp-L)
  rather than whole-window monotonicity; it corrects the sibling leaf's (H2).
- Replaces a7's `boundary_equality_for_transcendental_images` by: the exit
  state (graze) of section 5.1, the boundary dichotomy of section 5.2, the
  exact integral part of section 5.3, and the named open statement H-bd. It
  corrects the previous leaf's mis-mapping of that sorry onto the grazing
  separation.
- Agrees with `b4-a-admission-validated-first-section` and
  `b4-a-admission-tight-invariant-admission` on J2/J3, on H-bd, and on the
  integral-boundary decidability; it does not re-prove their integral
  saturation, and it corrects their whole-window hypothesis.

## 9. Run

    uv run chemlean three_bodies/leaves/b4-a-admission-section-propagation.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-a-admission-section-propagation.chem.py

The first: `not finished (17 theorems; resting 3 on sorry, 11 on
assumptions)`. The 11 on assumptions are the `given` hypotheses of the
`show`/`for_each_n` theorems. The second lists exactly the 3 named sorries of
section 7 (J2, J3, H-bd). Two negative controls confirm the prover enforces
the claims: the false strengthening `w <= xi/2` from the crossing-time givens
is rejected (a counterexample), and `lo > b` for a box on the boundary is
rejected. `ruff check` and `ruff format --check` both pass on the program.

## Hand joins and sorries (summary)

Hand joins (no program checks them): J2 and J3 as stated in their read
leaves; the a1-a4 and a6 arithmetic; the identification of the modulus
constants `Gbar`, `N*(xi)` with certified upper bounds (r2-g10); the
reading that a Leaf-B certificate uses the inner pair energy (a7); the
reading that the integral-boundary test is a6 on the "for all y" formula of
`Omega*`. Sorries: `the_section_box_localisation_modulus` (J2),
`interval_newton_localises_the_first_crossing` (J3),
`transcendental_boundary_equality_is_open` (H-bd).
