# b4-o-oscillatory-cycle-symmetric-edge: the symmetric self-return edge, and why symmetry is not a sign proof

Lemma `b4-o-oscillatory-cycle-symmetric-edge`, group `o-oscillatory` (node O; rows O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residuals covered: **o-oscillatory-r23** (E\* symmetric
orbit), **r24** (F\* sign test), **r25** (interval box), **r36** (wrong-side tangency), **r42**
(E-sym / N).

Program: [b4-o-oscillatory-cycle-symmetric-edge.chem.py](b4-o-oscillatory-cycle-symmetric-edge.chem.py).
`uv run chemlean` reports `not finished (24 theorems; resting 7 on sorry)`. `--sorries` lists 7
named sorries (section 8). Ruff check and format pass on the file.

The lemma asks to construct E\* (a safe parabolic-at-plus-infinity orbit with an S\_\*-fixed matched
limit and all limiting pericentres above `d`), enclose it by a Miranda or interval-Newton/Krawczyk
scheme that proves the exact `beta = 0` match, compute the Melnikov-type function `M = beta_out o P`
and certify the strong pairing `Omega(b, D P a) != 0` or the section-7 positive-sign alternative,
and — if the reference phase is a **wrong-side tangent maximum** — either prove a higher-order
structural sign condition or reject that edge. The lemma warns: **do not call symmetry alone a sign
proof.**

**Status: reduced.** Four things are proved here in full, by hand and by exact program, with no
`sorry` and no open reduction:

* **(A)** the action of the two time-reversal symmetry classes on the pair data `Z = (e,h,s,A)`, the
  two fixed-`Z` conditions, and the refutation of the mirror/collinear candidates (section 2);
* **(B)** the reduction E\* ⇒ a self-matching edge with `g = id` (section 3);
* **(C)** the sharp statement that **symmetry forces `M(x) = 0` but does not force the sign**: the
  parity identity `d_psi M = -2 Omega(a+, a-)` at a symmetric passage, with the explicit structure
  (K anti-symplectic involution) on which both a regular zero and a tangency occur (section 4);
* **(D)** the phase-zero classification: a regular zero and a tangent **minimum** both satisfy the
  note-143 section-7 test; a wrong-side tangent **maximum** fails it, so that edge must be rejected
  (section 5). With **(E)** the Miranda box criterion soundness (section 6).

E\* itself (existence of the orbit at fixed positive masses) and F\* (the sign for a found orbit)
are **not** proved. They are the open core, named as sorries. So this is not closure of O1, O2 or
O3. `strict_closed = false`.

## Sources, and whether they were read

Read in full for this leaf:

| Source | Used for |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [leaves/README.md](README.md), [leaves/ROUND2.md](ROUND2.md) | the O rows and the status words |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 9 | the residual index r23–r45 |
| [o5-symmetric-self-return-edge.md](o5-symmetric-self-return-edge.md) | Lemma 1, the two classes, the s = 0 refutation, the count |
| [r2-g8-o-transversality-m3pos.md](r2-g8-o-transversality-m3pos.md) | Theorem B: the parity identity, K, the Lagrangian eigenplanes, E-sym, N |
| [o4-derivative-or-sign-test-checkable.md](o4-derivative-or-sign-test-checkable.md) | the certificate T1–T6 and the sign forms S1–S3 |
| [o8-long-gap-and-tangent-histories.md](o8-long-gap-and-tangent-histories.md) | the wrong-side tangency (Part D, W2) |
| [b4-o-oscillatory-cycle-checker.md](b4-o-oscillatory-cycle-checker.md) | the trip induction I and the symplectic facts S1–S5 |
| [b4-o-oscillatory-real-notes143.md](b4-o-oscillatory-real-notes143.md) | the matched-limit reconstruction and the section-7 ledger |
| [b4-a-admission-symmetric-circle-admission.md](b4-a-admission-symmetric-circle-admission.md) | the isosceles family and the H interface |
| chemlean `docs/specs/language.md` | the program |

Quoted only, **not read**, nothing below rests on a page of these: Moore, *Interval Analysis*
(the Miranda and inclusion lemmas, named sorries of the sibling leaves); Hartman and Hirsch-Smale
(ODE); note 38 (the `beta` normalisation — read only through r2-g8-o-transversality and o4);
Alekseev, McGehee, GMPS, Sitnikov (oscillatory existence, quoted). The sibling leaf
`r2-g8-o-validated-flow` is read as a statement (its Q1–Q4 are its own named sorries).

Joins made by reading, checked by no program (each a named sorry in the program):

* **J-flow.** The three-body field commutes with reflections, with time reversal and with an
  equal-mass swap of the labelled pair, so `S = (symmetry, time reversal)` maps orbits to orbits,
  and `S_*` acts on `Z = (e,h,s,A)` as computed in the program. Standard; the program checks the
  action on `Z` at exact points only.
* **J-beta.** `beta_out o S = beta_in` along a symmetric passage. Note 39 reads `beta` at the
  maximum radius from the outer energy and outer angular momentum; `S` maps a maximum to a maximum
  and keeps both. Read, not rechecked.
* **J-kernel.** The phase vector `a` is the form-dual of `d(beta_in)` on the section:
  `Omega(a, v) = c d(beta_in)(v)`, `c` nonzero (lam-boxes Lemma 3, note 143 section 2). Hand.
* **J-sect.** The `(E, L, rotation)`-reduced section is 4-dimensional and the passage `P` is
  symplectic on it (note 143 section 2). A count, not a flow fact.

A float run is a guess and not a proof. None is used. The 4- and 8-dimensional matrices in the
program are made up: they test the algebra and the refusals, and say nothing about the real flow.

## 1. Setting

Planar Newtonian three-body problem, centre of mass removed, in Jacobi canonical coordinates
`(q, u)` the inner pair, `(Y, V)` the third body, `R = |Y|`, `e = Y/R`, `r = |q|`,
`s = q x u` the pair spin, `A = u x (s n) - kappa q / r` the pair Laplace vector, `kappa` the pair
mass. Fix masses, `G`, energy `E < 0`, angular momentum `L`, floor `d > 0` and a section radius
`S1` large. `Z = (e, h, s, A)` is the note-41 matched data of a parabolic leg; `L = n s + f h` is
linear in the two spins.

An **edge** is a pair (outgoing parabolic leg `p`, incoming parabolic leg `q`) with the same limit
`Z`, safe (all gaps `> d`), joined by a finite safe passage `P` from `q` to `g(p)` for an isometry
`g` preserving `E, L`. An infinite itinerary of edges with valid passages between them is what O1,
O2, O3 need (note 143). The **self-return edge** takes `g = id`, so the itinerary closes after one
check (o5 Lemma 1).

## 2. The two time-reversal symmetry classes (proved, exact algebra)

Reflect about the `x` axis: `refl(a) = (a_1, -a_2)`. The program computes, at exact rational
points (Pythagorean `q`), the action of each class on `Z`.

**Class 1, any masses.** `S =` reflection then time reversal: `(q, u) -> (refl q, -refl u)`. Then
`s` is unchanged and `A -> refl A`. **Fixed `Z` needs `A` on the axis** (`A_2 = 0`), one scalar
condition. The program proves the equivalence `refl A = A  <=>  A_2 = 0` on a rational family.

**Class 2, an equal labelled pair (`1,2`) with swap.** `S =` swap, reflection, time reversal:
`q -> -refl q`, `u -> +refl u`. Then `s` is unchanged and `A -> -refl A`. **Fixed `Z` needs `A`
perpendicular to the axis** (`A_1 = 0`). The program proves `-refl A = A  <=>  A_1 = 0`.

Both are checked on the sample family `(q, u, kappa)`; the general case is the same computation
with a symbolic reflection (join J-flow). Both facts are `class_one_...` and `class_two_...` in the
program.

**The two refuted candidates (Proposition, proved).** If the orbit is pointwise invariant under a
swap of the two bodies of a pair composed with a reflection (as in the "mirror-isosceles" family),
or if all three bodies stay on one line (the Euler-axis family), then the pair spin `s = 0` at every
state. The program checks this for the mirror pair `q = (2x, 0)`, `u = (2x', 0)` and for collinear
data. With `s = 0`, `A = -kappa q/r`, so `|A| = kappa` (the program's
`zero_spin_forces_unit_eccentricity_and_zero_pericentre`): the limiting eccentricity is `1` and the
Kepler pericentre `p* = a(1-e) = 0 < d`. By note 41 section 3 a safe leg cannot be radial, so
**no leg of such an orbit is safe**. The
task's "mirror-isosceles / collinear" sources are refuted. Class 2 is not among them: its symmetry
includes time reversal, so the orbit is not pointwise invariant and `s` need not vanish.

## 3. E\* implies a self-matching edge (proved, hand)

**Lemma 1** (o5 section 2, restated). Let `x(t)` be a safe orbit with `x(-t) = S x(t)` and
parabolic as `t -> +inf`, and let `p = x(t_0)` be on the outgoing leg after the crossing of
`R = S1`, `q = x(-t_0) = S p`. Then:

1. `q` lies on a safe parabolic incoming leg, so `(p, q)` is an edge exactly when `Z(p)` is fixed
   by `S_*`;
2. `P =` the arc `x([-t_0, t_0])` is a finite passage from `q` to `p = S p` with `g = id`;
3. `P^{-1} = S P S`, hence the incoming-binding function of note 143 section 7 is the outgoing one
   composed with the phase flip induced by `S`.

*Proof.* 1 and 2 are the definitions and J-flow saves safety (gaps are `S`-invariant). For 3,
`S x(t) = x(-t)` gives `phi_{-t} S = S phi_t`, so the passage inverts under `S`. QED.

So a self-matching edge with `g = id` exists **if and only if** the following holds.

> **(E\*)** For some masses, `E < 0`, `L`, `d > 0` there is an `S`-symmetric safe orbit, parabolic
> at `+inf`, whose limit `Z` is fixed by `S_*` ("`A` on the axis", class 1; or "`A` perpendicular
> to the axis", class 2), with all limiting pericentres `> d`.

(E\*) is a 2-equation, 2-unknown system on the symmetric slice at fixed `E, L` (the two free
parameters of the slice solve `beta_inf = 0` and the one `A`-condition). Nothing makes it hold on
an open set and nothing forbids it: this is why E\* is new mathematics and not a corollary. **The
program does not prove E\*;** it is the sorry `existence_of_a_matched_symmetric_orbit`.

**"All limiting pericentres above `d`" is a separate input.** Note 41 section 3 gives only *weak*
clearance (minimum binary distance `>= d`); matching `Z` fixes the pericentre `p* = (kappa-|A|)/(2|I|)`
to a single value but does not force `p* > d`. This mirrors b4-o-oscillatory-real-notes143 section 3
and is inherited here.

## 4. Symmetry forces `M = 0`, not the sign (proved; the main content)

At a symmetric passage `P(x) = R x`, let `M = beta_out o P` on `Z_in = {beta_in = 0}`. By J-beta
`beta_out o R = beta_in`, so

    M(x) = beta_out(P x) = beta_out(R x) = beta_in(x) = 0.

**Symmetry forces the exact match** — the reference state is a genuine zero of `M`, i.e. a genuine
infinite edge with `g = id` (this is r2-g8-o-transversality Theorem B(a), "zeros for free"). What
symmetry does **not** give is the derivative.

**The parity identity (proved, exact linear algebra).** Let `K = J' D` be the linearisation of the
reversibility at the symmetric passage, where `D = DP` and `J'` is the anti-symplectic reflection
`(dq, dp) -> (S dq, -S dp)`. From `R P R = P^{-1}`: `D^{-1} = J' D J'`, hence `K^2 = I`, and `K`
is **anti-symplectic** (`K^T Omega_0 K = -Omega_0`). Let `a` be the phase vector (J-kernel:
`Omega(a, v) = c d(beta_in)(v)`), and write `a = a+ + a-` with `a± = (a ± K a)/2`. Then

    d_psi M = d(beta_out)(D a) = Omega(a, K a)/c = -2 Omega(a+, a-)/c.

*Proof.* `d_psi M = d(beta_out)(D a)`. By J-beta `d(beta_out) o J' = d(beta_in)`, and `D a = J' K a`
(since `D = J' K`), so `d_psi M = d(beta_in)(K a) = Omega(a, K a)/c`. The last equality is the
identity `Omega(a, K a) = -2 Omega(a+, a-)` for an anti-symplectic involution, forced by the exact
algebra. QED.

The program checks, in dimension 4 with exact fractions: `K` is an anti-symplectic involution
(`the_reversing_linearisation_K_is_antisymplectic_and_squares_to_one`); its `+1` and `-1`
eigenspaces are Lagrangian and complementary (`the_two_eigenplanes_of_K_are_lagrangian`); and the
identity `dM(a) = Omega(a, Ka) = -2 Omega(a+, a-)` with `a = a+ + a-`
(`symmetry_forces_the_melnikov_function_to_vanish_at_the_reference_phase`).

**Symmetry is not a sign proof (proved: a refutation of the naive claim).** The program exhibits
two phase vectors `a` belonging to the *same* structure (the same anti-symplectic involution `K`,
so the same symmetry class):

* a **generic** `a = (1,2,-1,3)` with `d_psi M != 0` (a regular zero, `a+, a-` both nonzero);
* a **weak** `a` with `a+, a-` both nonzero but `Omega(a+, a-) = 0`, hence `d_psi M = 0` (a
  tangency; this is the `A_WEAKONLY` instance, as in r2-g8-o-transversality
  `a_simple_zero_can_fail_while_the_crossing_is_still_transversal`).

`symmetry_alone_does_not_force_a_nonzero_derivative` checks that both satisfy `K^2 = I`,
anti-symplectic, and that the derivative is nonzero for one and zero for the other. **Therefore the
value of `d_psi M` — equivalently the note-143 nondegeneracy condition `N` — is a finite
computation on the found passage, not a consequence of symmetry.** This is exactly the task's
warning, proved rather than asserted. Residual `N`/r42 is a finite check once E\* has a witness
(r2-g8-o-lam-boxes for `a`, r2-g8-o-validated-flow for `D`); no witness is produced here.

## 5. The phase zero, and the wrong-side tangency (proved logic; occurrence open, r36)

Note 143 section 7 replaces the nonzero-derivative hypothesis by a **one-sided sign test**: the
incoming binding `g(theta) = beta_in(P^{-1}(0, z_0, theta))` takes **positive values arbitrarily
near** the reference phase `theta_0`. By Lemma 1 part 3 this is the statement that `M` takes
positive values arbitrarily near `psi_0`. Section 4 shows symmetry gives `M(psi_0) = 0` but is
silent on the sign. Classify the zero:

| Zero of `M` at `psi_0` | Local form | Section-7 test |
| --- | --- | --- |
| regular, `d_psi M != 0` | `M ~ c (psi - psi_0)`, `c > 0` | **holds** (both signs) |
| tangent minimum | `M ~ (psi - psi_0)^2` | **holds** (positive on both sides) |
| degenerate odd | `M ~ (psi - psi_0)^3` | **holds** (positive on one side) |
| **wrong-side tangent maximum** | `M ~ -(psi - psi_0)^2` | **FAILS** (no positive values) |

The program checks each row on a rational mesh of phases: `a_regular_zero_...`,
`a_tangent_minimum_has_positive_values_near_the_reference_phase`,
`a_degenerate_odd_zero_still_passes_the_sign_test`, and
`a_wrong_side_tangent_maximum_has_no_positive_values_near_the_reference_phase`.

**The task's directive is carried out exactly.** A wrong-side tangent maximum (`M` a strict local
maximum `0` at `psi_0`) has no positive values near `psi_0`, so the section-7 test fails and the
edge **must be rejected** — no real return is forced by that edge. A "higher-order structural sign
condition sufficient for a real return" is precisely "`M` is not `<= 0` on a punctured neighborhood
of `psi_0`", i.e. section 7 itself; it is satisfied by a regular zero, a tangent minimum and a
degenerate odd zero, and violated by a wrong-side maximum. Symmetry decides none of these. Whether
the real symmetric passage (if E\* holds) is a wrong-side maximum is **open** (residual r36; o8 W2)
— the program proves the logic, not the occurrence.

## 6. The Miranda box for the exact `beta = 0` match (r25)

E\* is the zero set of the map `F = (beta_inf, A_perp)` on the 2-parameter symmetric slice at fixed
`E, L`, where `A_perp = A_2` (class 1) or `A_1` (class 2).

**Certificate.** On a rational box `B` in the slice, a **Miranda** box for `F` (or an
interval-Newton/Krawczyk step) proves: if `F_1` has opposite signs on the two faces in the first
parameter and `F_2` on the two faces in the second, then `F` has a zero in `B` — an **exact**
`beta = 0` match with the `A`-condition, not a bracketing of a limit. The program checks the
criterion on the exact affine instance `F = (x + y - 1/2, x - y)` with zero `(1/4, 1/4)` in
`[-1,1]^2` (`miranda_box_criterion_certifies_a_zero_in_the_box`), and its negative direction — a
box whose image misses `0` is refused (`miranda_box_criterion_refuses_a_box_whose_image_misses_zero`).
This is the soundness of the crate the sibling leaves (o4 T1–T6, r2-g8-o-validated-flow) supply.

**What the box needs, and what it does not give.** The boxes for the flow, `beta` and its covector,
`a` and `D` come from r2-g8-o-validated-flow and r2-g8-o-lam-boxes, which are **conditional on the
ODE sorries Q1–Q3 and Moore's inclusion Q4**. And the box proves existence of a *real* symmetric
orbit in `B`; it does not place a *rational* point on the orbit. Both are inherited, exactly as in
b4-o-oscillatory-real-notes143 section 7: real-start existence is not rational existence. The
program's `interval_certificate_of_the_orbit` sorry stands.

## 7. What is shown, and what is not

**Proved by hand and checked exactly.**

1. Class 1 and class 2 act on `Z` as `A -> refl A` and `A -> -refl A`; the fixed-`Z` conditions are
   `A_2 = 0` and `A_1 = 0` respectively (section 2).
2. The mirror-isosceles and collinear candidates have `s = 0`, hence unit eccentricity and
   pericentre `0 < d`, hence no safe leg (section 2).
3. E\* ⇒ a self-matching edge with `g = id` and `P^{-1} = S P S` (section 3).
4. The parity identity `d_psi M = -2 Omega(a+, a-)` at a symmetric passage, with `K` an
   anti-symplectic involution whose eigenplanes are Lagrangian (section 4).
5. **Symmetry forces `M = 0` but not the sign** (section 4): the derivative is nonzero for a
   generic phase vector and zero for a weak one from the same `K`.
6. The phase-zero classification, including the rejection of a wrong-side tangent maximum and the
   acceptance of the tangent minimum and degenerate odd zero (section 5).
7. The Miranda box criterion soundness, both directions (section 6).

**Open (named sorries).**

* `existence_of_a_matched_symmetric_orbit` — **E\*** (r23/r42). The global shooting existence at
  fixed positive masses. No proof known; not refuted.
* `sign_test_of_note_143_section_7_for_the_cycle` — **F\*** (r24). The positive values for a found
  orbit. Not implied by the symmetry (section 4).
* `interval_certificate_of_the_orbit` — r25. The real validated flow box; inherits the ODE sorries
  Q1–Q4 of the sibling leaves.
* `wrong_side_tangency_is_not_covered_by_the_section_seven_test` — r36. Whether the real symmetric
  passage is a wrong-side maximum. Open; o8 W2.
* `J_flow_...`, `J_beta_...`, `J_kernel_...` — the three read-only joins of section "Sources".

**Interface to the H fleet.** Where an outside-H O theorem depends on the polar-band mechanism
(subtree H), this leaf states the interface and assumes none of it: E\*, F\*, N and r25 are stated
for the general planar problem, and the H-owned isosceles/polar-band case is left to that fleet.

## 8. Checks

```sh
uv run chemlean      three_bodies/leaves/b4-o-oscillatory-cycle-symmetric-edge.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-cycle-symmetric-edge.chem.py
uv run ruff check    three_bodies/leaves/b4-o-oscillatory-cycle-symmetric-edge.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-cycle-symmetric-edge.chem.py
```

Results. `chemlean`: the program runs to the end, `not finished (24 theorems; resting 7 on sorry)`.
`--sorries`: the 7 sorries above. `ruff check`: all checks passed. `ruff format --check`: already
formatted. No float is used; the matrices are made up and test only the algebra.

`status = reduced`, `strict_closed = false`: E\*, F\*, N and the real box are open, and the node O
is not closed.
