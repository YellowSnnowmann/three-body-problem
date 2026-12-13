# b4-o-oscillatory-b5-interval-enclosure: the symmetric-orbit enclosure reduces to a finite-section sign datum

Lemma `b4-o-oscillatory-b5-interval-enclosure`, group `o-oscillatory` (node O; rows O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residual covered: **o-oscillatory-r25** ("interval box",
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9). Kind: new-math. Tractability 2/5.

Program: [b4-o-oscillatory-b5-interval-enclosure.chem.py](b4-o-oscillatory-b5-interval-enclosure.chem.py).
`uv run chemlean` runs to the end: **26 theorems, 5 resting on `sorry`**. `--sorries` lists exactly the
five named steps of section 9. Ruff check and format pass. No float literal.

The lemma asks to **enclose the symmetric orbit by a Miranda / interval-Newton box scheme — not merely a
bracketing — using the validated flow of b1 and the chart of b2, giving a real validated enclosure of the
passage.** It resolves r25, the obligation named `interval_certificate_of_the_orbit` in
[o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md), where o5 says *bracketing alone cannot
certify; a Miranda scheme needs a sign-change-on-boundary condition which must be exhibited, not assumed.*

**Status: reduced — but a strictly sharper reduction than the earlier `b5`.** The earlier leaf proved the
soundness of the certificate and left the open core `E*` as *"exhibit black-box finite-window enclosures of
`beta_inf` and `a`"*. This leaf does **not** re-derive that. It adds three things, and keeps the earlier
soundness by reference:

* **(R) the finite-time reduction (new, proved).** Note 39 estimate 1, now **read**, identifies the
  finite-window object explicitly: `beta_inf` differs from *`1 - x^2/2`* (with `x` the radial-speed
  coordinate *at the section* `R = S1`) by `O(S1^(-1/2))`, and the `A`-condition datum differs from
  `A_section . axis` by `O(S1^(-3/2))`. So the infinite-time limit is discharged by a tail (explicit for
  the `A`-part, non-explicit for the `beta`-part) and the certificate needs the validated flow of b1 on a
  **finite** interval only. The face signs need **no chart b2** at all (section 2).
* **(I) the exact saturation threshold (new, proved).** The face signs are visible from the finite-section
  model once the box half-width `delta` exceeds `eps/slope`; a box with `delta < eps/slope` cannot
  resolve the sign, and the margin `2 eps` that the certificate (C1)-(C2) needs is reached at
  `delta >= (2 eps)/slope`. This is the *quantitative* form of the earlier leaf's "not complete at fixed
  S1" (section 4); it is *not* the same statement as the earlier *tangential* obstruction (residual r31),
  which fails the face test at every scale (section 4).
* **(C) the two-scale completeness (new, proved).** Fixing the box at fixed `S1` was the earlier leaf's
  admitted gap. Choosing the half-width `delta = 3 eps/slope` *together with* `S1` restores the margin,
  so the coupled certificate is **complete in principle** along the diagonal `S1 -> infinity` (section 5).

The residual is now `E*-fin` (section 9): a **finite-section** sign datum, which b1 can supply, instead of
the earlier infinite-time one. It is still not produced for any masses, so this is not closure of O1, O2,
O3. `strict_closed = false`.

## Sources, and whether they were read

Read in full for this leaf:

| Source | Used for |
| --- | --- |
| [notes/39-b-reentry.md](../notes/39-b-reentry.md) sections 1-3 (lines 1-180) | **estimate 1**: the section-to-maximum map `(E,x,w,theta) -> (E,beta,Z,theta)` differs from `(E,1-x^2/2,w,theta)` by `O(S^(-1/2))` in C^1; the section variables `E,x,w,theta`; the outer eccentricity vector `A` and its rate `O(S^(-3/2))` |
| [notes/41-b-matched-limits.md](../notes/41-b-matched-limits.md) (all) | the matched-limit data `Z = (e,h,s,A)`; bound (2) `8H/sqrt(B)` for `e`, `256 a^2 V_0 / B^(3/2)` for `A`, giving the tail rates |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 | the residual index r23-r38; r25 = "interval box", r31 = HN2, r32 = HN3 |
| [LEAF_B.md](../../LEAF_B.md), [leaves/README.md](README.md), [CONTINUE.md](../../CONTINUE.md) | the O rows, the status words |
| [o5-symmetric-self-return-edge.md](o5-symmetric-self-return-edge.md) (+ `.chem.py`) | the symmetric slice, the two classes, `interval_certificate_of_the_orbit` |
| [o4-derivative-or-sign-test-checkable.md](o4-derivative-or-sign-test-checkable.md) | the certificate T1-T6, the sign forms S1-S3 |
| [r2-g8-o-validated-flow.md](r2-g8-o-validated-flow.md) | Theorem S, the finite flow-tube/variational enclosure (J-b1) |
| [r2-g8-o-lam-boxes.md](r2-g8-o-lam-boxes.md) | the chart, the covector box `Lam`, the verified solve (not needed for the sign path) |
| [b4-o-oscillatory-b4-symmetric-orbit.md](b4-o-oscillatory-b4-symmetric-orbit.md) | the parity law, the 2x2 nondegeneracy algebra, E*/F* |
| [b4-o-oscillatory-b6-hn2-compact-certificate.md](b4-o-oscillatory-b6-hn2-compact-certificate.md) | the T2/saturation framework; the sibling's collision obstruction |
| [b4-o-oscillatory-b7-hn3-closure.md](b4-o-oscillatory-b7-hn3-closure.md) | HN3, the "one target, not swallowed" convention |
| chemlean `docs/specs/language.md` | the program |

Quoted only, **not read**; nothing below rests on a page of these: Moore, *Interval Analysis*, and
Neumaier (the Miranda, inclusion and Krawczyk theorems, named `sorry`s); any ODE text (Hartman,
Hirsch-Smale) for J1 of r2-g8-o-validated-flow. Notes 142, 143 and 38 are named only through the leaves
above; **I did not open them for this leaf**. Alekseev, McGehee, GMPS, Sitnikov quoted through the audit.

Joins made by reading, checked by no program. The two that the program carries as named `sorry`s are
J-n39 and J-b1; the rest are read statements used in the hand proofs of sections 2-3 and 7.

* **J-n39.** Note 39 estimate 1: `beta_inf(t) = (1 - x(t)^2/2) + eta_1(t)` with `|eta_1| <= eps`,
  `eps = C S1^(-1/2)`, uniformly on compact boxes; `x` the section radial-speed coordinate. **Read**
  (note 39 lines 73-86). This is the reduction.
* **J-b1.** The validated **finite-section** flow and variational enclosure of r2-g8-o-validated-flow
  (Theorem S, T1-T4), on the finite interval up to `R = S1`, conditional there on Q1-Q4. **Read.**
* **J-flow.** The three-body field commutes with reflections, with time reversal and with an equal-mass
  swap, so `S` maps orbits to orbits; `beta_out o S = beta_in` on a symmetric passage (o5 section 2).
  **Read.**
* **J-cont.** The limit data `beta_inf` and `A_inf` (hence `F = (beta_inf, a)`) depend continuously on the
  slice parameter `t`, so `F` is continuous on `B` and Poincare-Miranda applies. The C^1 flow estimate of
  note 39 estimate 1 through o4 section 1. **Read as a statement.**
* **J-tail-A.** The `A`-rate `O(S1^(-3/2))` from note 41 section 2 bound (2). **Read.**
* **PM, BAN.** Poincare-Miranda and Banach, textbook, **quoted**.

A float run is a guess and not a proof. None is used. The functions in the program are made up; they test
the criterion, the thresholds and the refusals, and say nothing about the real flow.

## 1. Setting

Planar Newtonian three-body problem, centre of mass removed, Jacobi coordinates `(q,u)` the inner pair and
`(Y,V)` the third body; `R = |Y|`, `r = |q|`, `s = q x u`, `A = u x (s n) - kappa q / r` the pair Laplace
vector, `kappa` the pair mass. Fix masses, `G`, energy `E < 0`, angular momentum `L`, floor `d > 0`, and a
section radius `S1` large.

The **symmetric slice** `Sigma_sym = Fix(S) ∩ {H = E, L = L}` for one of the two time-reversal classes of
o5 section 3; it is 2-dimensional, written by rational parameters `t = (t_1,t_2)` over a rational box
`B`. At `t` the state `x_0(t) ∈ Sigma_sym` at time 0 determines the whole orbit by `x(t,-tau) = S x(t,tau)`.

**The shooting map.** Flow from `x_0(t)` to the outgoing crossing of `R = S1` (a finite time). Let `x(t)`
be the scaled radial speed there and let `A_sec(t)` be the outer eccentricity vector there. Define the
finite-section model and the limit map

    phi(t) = ( 1 - x(t)^2/2 ,  A_sec(t) . axis_perp ),      F(t) = ( beta_inf(t), a(t) ),
    a(t)   = A_inf(t) . axis_perp,                          beta_inf(t) = the note-39 outer binding at +inf.

Then **E\*** holds at `t` iff `F(t) = 0` and the orbit is safe (`gaps > d`) and the limiting pericentres
are `> d`; the last two are the interval checks T2 and T5 of o4 and are separate.

## 2. The finite-section reduction (Theorem R)

**Theorem R.** There is a constant `C_R` with: for every `t in B`,

    | beta_inf(t) - (1 - x(t)^2/2) |  <=  eps,   | a(t) - A_sec(t).axis_perp |  <=  eps,   eps = C_R S1^(-1/2).

*Proof.* `beta_inf` is the note-39 binding `beta`, extended C^1 to `beta = 0`. By estimate 1 the map from
the section data to `beta` differs from `1 - x^2/2` by `O(S^(-1/2))` in C^1, uniformly on a compact box:
taking the box in the *slice* (fixed, independent of `S1`) and evaluating at the section gives the first
bound with `eps = C S1^(-1/2)` (J-n39). For `a`: `A_inf` is the limit at infinity of `A`; on the leg above
radius `S1` the change is at most `256 a^2 V_0 / S1^(3/2)` (note 41 section 2, bound (2)), which is
`< eps` for `S1 >= 1` (J-tail-A). QED, given J-n39, J-tail-A.

The `A`-part constant `256 a^2 V_0` is explicit (note 41 section 1 chooses `a`, `V_0`). The `beta`-part
constant is **not written down** in note 39: estimate 1 is a generic `O(S^(-1/2))`, so `eps` is a
non-explicit constant, not an explicit rational datum. An explicit-constant version of estimate 1 is a
missing input, recorded as such in [o4](o4-derivative-or-sign-test-checkable.md) sections 1-2 (its
hypothesis `Lam`). The reduction below uses only the *existence* of `C_R`; the *certificate* needs its
value, so it inherits that missing input. This is one reason `E*-fin` is not produced.

**Why this is the reduction.** The earlier leaf needed enclosures of the *limits* `beta_inf` and `A_inf`
— infinite-time objects. Theorem R replaces them by the **finite-section** quantities `1 - x^2/2` and
`A_sec . axis_perp`, with a tail `eps` (explicit for the `A`-part, non-explicit for the `beta`-part). Both
finite-section quantities are evaluated from the state at the crossing of `R = S1`, a **finite time**,
which is exactly the domain of b1 (J-b1). In particular the *sign* path uses neither the chart `gamma` nor
the covector box `Lam` of b2, which the earlier leaf carried on the sign path as well.

## 3. The certificate and its soundness (Theorem M, kept)

The certificate data: a rational mass triple, `E, L, d, S1`; a rational box `B` in the slice; rational
enclosures of `phi_1 = 1 - x^2/2` on the four faces and of `phi_2 = A_sec . axis_perp` on the four faces;
and the tail `eps` of Theorem R, such that, for one orientation,

    (C1)  sup_{t_2} [phi_1](B_1^lo, t_2) <= -2 eps   and   inf_{t_2} [phi_1](B_1^hi, t_2) >= +2 eps,
    (C2)  sup_{t_1} [phi_2](t_1, B_2^lo) <= -2 eps   and   inf_{t_1} [phi_2](t_1, B_2^hi) >= +2 eps,

and the safety/pericentre checks T2, T5 of o4 pass on the box.

**Theorem M.** *If (C1)-(C2) hold, then `F` has a zero `t* ∈ B`: an `S`-symmetric orbit, parabolic at
`+inf`, whose limit `Z` is fixed by `S_*`; and if T2, T5 pass it is safe with all gaps and pericentres
above `d`.* (Earlier `b5` section 3; proof unchanged.) The margin `2 eps` is exactly the tail resolution:
`beta_inf <= phi_1 + eps <= -eps < 0` on the low face and `>= eps` on the high face, uniformly in `t_2`;
symmetrically for `a`. With `F` continuous (J-flow) Poincare-Miranda gives `t*`.

The program checks the threshold exactly: `the_finite_section_model_witnesses_the_limit_sign`,
`a_face_value_below_minus_two_eps_is_strict_after_the_tail`,
`the_reduction_is_a_bounds_identity_not_a_new_assumption`, and the coupled accept
`the_coupled_face_signs_certify_an_interior_zero`, `the_face_signs_hold_with_a_strict_margin`.

**Bracketing alone cannot certify (kept, refuted).** The earlier refutation stands and is re-checked here:
on `[-1,1]^2` the map `F_shift = (x+y, x+y-1/2)` has every component changing sign on the boundary with
**no** zero (two parallel disjoint lines); the coupled test refuses exactly that box
(`per_component_bracketing_over_accepts_on_a_box_with_no_zero`,
`the_coupled_miranda_test_refuses_that_box`, `the_two_zero_curves_are_parallel_and_disjoint`). The matched
face condition is what forces the common zero; it must be *exhibited*, which is (C1)-(C2).

## 4. The exact saturation threshold (Theorem I)

**Theorem I.** *Let the finite-section model be affine, `phi_1 = slope . (t_1 - t_1*)`, so its value on
the two faces of a box of half-width `delta` is `-slope.delta` and `+slope.delta`.*

* *(invisible) if `delta < eps/slope`, then the model value on each face lies in `[-eps,eps]`; adding the
  tail, `beta_inf`'s interval straddles `0` and **no sign is certified**;*
* *(visible) if `delta >= 2 eps/slope`, the model reaches `-2 eps`, the tail is beaten, and the sign is
  certified.*

*Proof.* On the low face `beta_inf ∈ [-slope.delta - eps, -slope.delta + eps]`. If `slope.delta < eps` the
upper end is `> 0`, so the interval contains `0`; if `slope.delta >= 2 eps` the upper end is
`<= -eps < 0`. QED. (Program: `a_box_narrower_than_the_tail_cannot_resolve_the_sign`,
`the_saturation_threshold_is_four_times_the_half_width_of_no_help`.)

This is the **quantitative form of the earlier leaf's "not complete at fixed S1"**, but it is a
*different obstruction* from the earlier leaf's Proposition T. There the face test fails at every scale,
because the model `F_1 = x^2 >= 0` does not change sign across the face (a *tangential* zero). Here the
model does change sign, but once `delta < eps/slope` its face value is smaller than the tail `eps`, so the
sign is masked (a *resolution* failure). The program checks the two refusals side by side
(`the_tangential_zero_is_the_limit_of_the_narrow_box`); it does not derive one from the other. So "no
certificate exists" is not a property of tangency alone: at fixed `S1` it is also a property of the
**scale** `delta` relative to the tail `eps`, and the visibility threshold `eps/slope` is exact.

## 5. Two-scale completeness (Theorem C)

The earlier leaf's own admitted gap was: *"not complete at fixed `S1`, because the tail `eps` does not
shrink with the box."* Correct — but it shrinks with `S1`. Fix the box shape and let `S1` grow; the model
margin is `O(delta)` (fixed) while `eps = O(S1^(-1/2))` falls, so for `S1` past a threshold the
criterion (C1)-(C2) holds — not an explicit number, since the `beta`-part constant is not written
down (section 2). We may equally shrink `delta` as `eps` falls.

**Theorem C.** *Let `slope` bound the two model gradients away from zero on `B`. The choice
`delta(S1) = 3 eps(S1)/slope` gives face margins `3 eps >= 2 eps`, so (C1)-(C2) hold along the diagonal
`S1 -> infinity`. The required half-width is monotone in `eps` (a larger tail needs a wider box).*

*Proof.* Face model value `slope.delta = 3 eps >= 2 eps`; the certified interval is
`[-3 eps - eps, -3 eps + eps] = [-4 eps, -2 eps]`, strictly negative. Monotonicity: `eps |-> 3 eps/slope`
is increasing. QED. (Program: `choosing_the_box_with_the_tail_beats_the_incompleteness`,
`the_two_scale_choice_is_monotone_in_the_tail`.) **So the scheme is complete in principle; the earlier
"not complete at fixed `S1`" is now a statement about the diagonal, not about the scheme.**

## 6. Interval-Newton / Krawczyk, existence and uniqueness (Theorem K, kept)

The Miranda test gives existence. For uniqueness use the same data plus a Jacobian enclosure. With centre
`c`, an approximate inverse `R`, `K(B) = c - R F(c) + (I - R [JF])(B - c)`; if `K(B) ⊆ int B` then `F`
has exactly one zero in `B` (Newton-Kantorovich / Banach). Program:
`krawczyk_inclusion_gives_a_unique_zero`, `the_contraction_factor_is_below_one`,
`krawczyk_refuses_when_the_jacobian_box_contains_zero` (a box whose interval Jacobian determinant
contains `0` refuses — the regime of section 4's narrow box).

## 7. The sign is not a consequence of the symmetry (Proposition S, kept and made exact)

The parity identity of the sibling leaves: at a symmetric passage, with `K` the anti-symplectic
involution of the reversibility and `a = a_+ + a_-` the phase vector,

    dM(a) = Omega(a, K a) = -2 Omega(a_+, a_-).

**Proposition S.** *This forces `M(psi_0) = 0` but not its sign: for the generic phase vector `a = (1,2)`
the value is `-4 != 0` (a regular zero) while for the degenerate `a = (1,0)` from the **same** `K` it is
`0` (a tangency).* Program: `the_reversing_linearisation_is_an_antisymplectic_involution`,
`symmetry_forces_the_melnikov_zero_but_not_the_sign`. Hence the face sign is a finite computation on the
found passage, matching section 4: the sign is decided by the *finite-section model*, not by the symmetry.

## 8. The phase-sliced remedy

At a degeneracy, restrict to the slice where the degenerate direction is removed: in the model
`F = (x^2, y - 1/2)`, on `x = 0` the first equation holds identically and the second is a 1-dimensional
IVT (`the_phase_slice_reduces_the_coupled_test_to_one_ivt`). In the three-body setting the slice is the
residual involution of `Sigma_sym` (o5 section 3). The closure of that family over the itinerary (the
analogue of HN3, residual r32) is **its own target** ([b4-o-oscillatory-b7-hn3-closure](b4-o-oscillatory-b7-hn3-closure.md)),
not swallowed here. The tangential obstruction itself: `a_tangential_zero_escapes_the_miranda_face_test`.

## 9. What is shown, and what is not

**Proved by hand and checked exactly (sections 2-8).**

1. **Theorem R** — the reduction of the infinite-time limit to the finite-section model `(1 - x^2/2,
   A_sec . axis_perp)` with a tail `eps = O(S1^(-1/2))` (explicit for the `A`-part, non-explicit for the
   `beta`-part), so the certificate uses b1 on a finite interval and no chart b2 on the sign path. *This
   is the new content.*
2. **Theorem I** — the visibility threshold `eps/slope` (and the certificate's margin threshold
   `2 eps/slope`): a box narrower than `eps/slope` cannot resolve the sign. *New.*
3. **Theorem C** — two-scale completeness, closing the earlier leaf's "not complete at fixed `S1`". *New.*
4. **Theorem M** — the coupled-sign certificate is sound (kept from the earlier leaf).
5. **The refutation** that per-component bracketing over-accepts (kept).
6. **Theorem K** — Krawczyk existence and uniqueness (kept).
7. **Proposition S** — symmetry forces `M = 0`, not the sign (made exact on `K = diag(1,-1)`).

**Not shown (named `sorry`s in the program).**

* `poincare_miranda_theorem` — **PM.** Textbook topology; quoted, not read. The one topological input.
* `contraction_mapping_principle` — **BAN.** Textbook; quoted, not read.
* `the_binding_estimate_of_note_39` — **J-n39.** Note 39 estimate 1, **read**, not re-proved.
* `the_finite_section_flow_enclosure_exists` — **J-b1** (r26). r2-g8-o-validated-flow Theorem S on the
  finite interval, conditional on its Q1-Q4. Read, not reproduced.
* `the_finite_section_sign_datum` — **E\*-fin** (r25). **THE OPEN CORE**, now **finite-time**: a rational
  box of the symmetric slice on which the model `(1 - x^2/2, A_sec . axis_perp)` has the coupled face
  signs with margin `2 eps`. This is strictly smaller than the earlier leaf's infinite-time `E*` — it can
  in principle be checked by running b1 on a finite passage — but it is **not produced for any masses**.
  Real-start existence is not rational existence.

**Interface to H.** Everything is stated for the general planar problem; `F`, `beta`, `A` are general
objects. The isosceles/polar-band case where an outside-H O theorem meets H is left to the H fleet; no
H-owned file is used.

## 10. Verdict

* **Status: reduced.** The certificate is proved sound (M), unique (K), necessary (the bracketing
  refutation), and its data obligation is reduced from an **infinite-time** one to a **finite-time** one
  (R), with the exact scale at which it stops being visible (I) and a complete two-scale version (C). The
  open core `E*-fin` (r25) is not decided for any masses.
* `strict_closed = false`: `E*-fin` plus the two textbook inputs and J-n39/J-b1 remain.
* **Why this is not a repeat of the earlier reduction.** The earlier leaf left `E*` as "exhibit
  black-box finite-window enclosures"; this leaf *identifies* the finite-window object explicitly as the
  section model `(1 - x^2/2, A_sec . axis_perp)` (via note 39, now read), proves the tail rate, and thus
  removes the chart b2 from the sign path; and it adds the threshold I and the completeness C.
* **Why it is not closure of O1-O3.** O1/O2/O3 need the orbit, its itinerary and its transitions at a
  real start. This leaf supplies the enclosure *method* (conditional on b1 finitely and the two textbook
  inputs) but no orbit and no rational start.

## 11. Checks

```sh
uv run chemlean               three_bodies/leaves/b4-o-oscillatory-b5-interval-enclosure.chem.py
uv run chemlean --sorries     three_bodies/leaves/b4-o-oscillatory-b5-interval-enclosure.chem.py
uv run ruff check             three_bodies/leaves/b4-o-oscillatory-b5-interval-enclosure.chem.py
uv run ruff format --check    three_bodies/leaves/b4-o-oscillatory-b5-interval-enclosure.chem.py
```

Results. `chemlean`: the program runs to the end, `not finished (26 theorems; resting 5 on sorry)`.
`--sorries`: the five steps of section 9 (`poincare_miranda_theorem`, `contraction_mapping_principle`,
`the_binding_estimate_of_note_39`, `the_finite_section_flow_enclosure_exists`,
`the_finite_section_sign_datum`). `ruff check`: all checks passed. `ruff format --check`: already
formatted. No float is used.
