# o4: the derivative or sign test of note 143 is a finite check

Serves node O3 of `LEAF_B.md`. Kind: reduction. Status: **proved-conditional**, and the
statement as posed needs three corrections (section 1).

## Joins made by reading, and sources

- **Sources read.** `notes/143-b-infinite-matches.md` (all, sections 1 to 7). `notes/142-b-safe-matches.md`
  (lines 1 to 112: section 1, the fixed integrals and the charts). `notes/39-b-reentry.md` (lines 1 to 140:
  sections 1 and 2, the definition of beta and estimate 1). chemlean `docs/specs/language.md` (read).
- **Sources not read.** `notes/38-b-critical-time.md`, `notes/92-b-return-graph.md`: only cited. Nothing here
  rests on them beyond what note 143 and 142 say of them.
- **No outside source** was used. Validated numerics (Picard, Taylor models, interval Newton) are
  named as textbook methods. No book was opened. Nothing rests on a book.
- **Hand joins (no program checks them).**
  - J1. Soundness of validated integration of the three-body flow and its variational equation
    (section 3, T1 to T4). Named sorry `the_flow_tube_and_variational_enclosure_are_sound`.
  - J2. An explicit-constant enclosure of `d(beta)` at the two section states (hypothesis `Lam`,
    section 2). Named sorry `the_binding_covector_box_is_certified`.
  - J3. The symplectic duality of note 143 section 2, in dimension n. Named sorry
    `the_duality_in_dimension_n_is_note_143_section_2`. Only its 2-dimensional algebra is a theorem.
  - J4. The exact match `P(q) = R p` of note 143 section 6 is a hypothesis, not something a box proves.
  - J5. The edge itself (legs, section data at beta = 0) comes from note 92 and is not checked here.
    So does clearance on the infinite legs. This leaf covers the middle passage and the limiting
    pericentre only.
- A float run is evidence, not proof. This leaf runs none. The chem file uses exact fractions only.
- The 4x4 matrices in the chem file are made up. They test the checker and the isometry algebra.
  They say nothing about the real flow.

## 1. The statement, corrected

The task asks for a certificate of finitely many rational interval operations that proves, for one
transition, (a) clearance, (b) transversality, (c) the derivative or sign hypothesis of note 143.

Three things in the statement cannot hold as written.

1. **beta is not a finite-time function.** In note 39 section 1, `beta` at a section state is
   defined through the flow to the maximum radius, and extended C^1 to `beta = 0` through the
   limit of infinite time. So `d(beta_{i+1})/d(psi_i)` is not an output of a finite flow
   enclosure. A finite check can bound it only through an enclosure of the covector `d(beta)`
   with explicit constants. Note 39 estimate 1 gives `d(beta) = d(1 - x^2/2) + O(S^(-1/2))` with no
   constant. That constant is a missing input (hypothesis `Lam` below). Everything else is finite.
2. **The edge states are not rational points.** `q_i` and `p_{i+1}` are exact states with beta = 0.
   They are generally not rational, and `P_i(q_i) = p_{i+1}` is an exact equation. A finite check
   works on boxes. So the certificate proves the hypothesis at **every** point of a box, and the
   existence of the exact edge in the box is a separate input (J5, J4).
3. **"Positive values arbitrarily near theta0" is not finite.** A finite check gives witnesses at a
   fixed distance, or a derivative sign on a one-sided interval (section 5). Strict local minima
   with `g'(theta0) = 0` need an exact zero, which intervals cannot show.

## 2. The objects, and what is assumed

Set-up (note 143 sections 1, 2, 6; note 142 section 1). Fix E, L, d, S. `Sigma_in` is the section
at outer radius S where the incoming leg of edge i ends (the state q_i, start of the passage),
`Sigma_out` the section where the outgoing leg of edge i+1 starts (the state p_{i+1}). Both are
sections of the **fixed-E** level only, keeping all rotations, as in note 143 section 2: the
form `Omega` is nondegenerate there. (Inside the E,L level the form is degenerate, the kernel of
`Omega` on `T Z` would be two-dimensional, and the statement below would be false.) `a`, `b` and `DP a`
lie in the L-preserving subspace, so the final statement is the same at fixed E,L. `P : Sigma_in -> Sigma_out`
is the finite passage of the real flow, `P(x) = Phi_{tau(x)}(x)` with `tau` the section hitting time.

Intrinsic form of the hypothesis. Let `Z_in = {beta_in = 0}` and `Z_out = {beta_out = 0}`. By note
143 section 2 the kernel of the form `Omega` on `T Z` is a line, the phase line, call it `ell`.
Let `a` span `ell_in` at `q` and `b` span `ell_out` at `p' = P(q)`. Then

    d(beta_out)(DP a) != 0   <=>   Omega(DP a, b) != 0   <=>   Omega(a, DP^{-1} b) != 0
                              <=>   d(beta_in)(DP^{-1} b) != 0.             (D)

The first equivalence is J3 (pairing with the phase line gives a nonzero multiple of d(beta)).
The second holds because `P` preserves `Omega` (note 143 section 2, event-time terms add only flow
vectors). The condition does not depend on the chart or on the scale of `a`: it is
**chart-free**. In words: the phase line of `Z_in`, carried by `DP`, leaves the tangent plane of
`Z_out`. It fails exactly when the two phase lines `DP ell_in` and `ell_out` are Omega-orthogonal,
equivalently `DP ell_in` lies in `T Z_out`. Tangency of the hypersurfaces `P(Z_in)` and `Z_out` is
sufficient for failure (the phase lines then coincide) but, in more than one degree of freedom,
not necessary. Only in the 2-dimensional section are the two the same.

Hypothesis `Lam` (J2). A rational box `Lam_in` for `d(beta_in)` at the points of the box `B_in`,
a rational box `Lam_out` for `d(beta_out)` on `B_out`, and a rational interval vector `A_in`
containing the unit-scaled phase vector `a` at every edge point of `B_in`. A natural source: `A_in`
is the Hamiltonian field of `beta_in` projected to the tangent space of the level set of E, L and
the section, computed from `Lam_in` by interval arithmetic. All three come from one
explicit-constant version of note 39 estimate 1. It is not in the notes. It is the single
non-finite input.

## 3. The certificate

A certificate for one transition consists of the following rational data. The checker verifies each
item by finitely many exact rational interval operations. Interval ends are fractions. Square roots
are outward-rounded by integer square roots.

- **T1. Flow tube.** A rational box `B_in` in the section `Sigma_in`, times `0 = t_0 < ... < t_N`,
  and boxes `W_0 = B_in, W_1, ..., W_N` in phase space with `Phi_{t_{k+1}-t_k}(W_k) in W_{k+1}`,
  shown by a Picard or Taylor-model validation (an a-priori enclosure `W_k'` with
  `W_k + [0,h] f(W_k') in W_k'`). The right side is interval arithmetic on the field `f`.
  The field has only rational terms and `|r_ij|^{-3}`, and is analytic where the gaps are positive.
- **T2. Clearance.** For every k and every pair ij, the interval lower bound of the gap over the
  a-priori box `W_k'` is strictly above d: `lo(|r_ij|)(W_k') > d`. Exact rational test:
  `lo(|r_ij|^2) > d^2`. This covers all times in `[0, tau]`, since `W_k'` contains the flow
  on each step. It is the condition "all gaps stay strictly above d on P_i".
- **T3. Event and transversality.** The section function `s` on `Sigma_out` has `ds . f` in an
  interval excluding 0 on the last tube box (strict transversality). An interval Newton step on
  `t -> s(Phi_t(x))` shows a unique hitting time `tau(x)` in a rational interval for every x in
  `B_in`, and a box `B_out` with `P(B_in) in B_out`.
- **T4. Variational enclosure.** An interval matrix `DPhi` enclosing the derivative `D_x Phi_t` for
  **every** `t` in the hitting-time interval of T3 (not only at a fixed final time `t_N`; the tube
  must reach past the whole interval), from the variational equation validated the same way. Then
  `DP in (I - f (ds)/(ds . f)) DPhi` on the tangent space, as an interval matrix `DP`. The
  correction is the usual event-time term, all rational interval arithmetic.
- **T5. Pericentre.** The limiting binary at beta = 0 has specific energy `I = E/n` exactly (note 142
  eq. (2) at beta = 0). With `kappa` its mass fraction and `s = (L - f h)/n` taken as an interval
  over the slow-data box (the box `Z`-part of `B_in`, and likewise at `B_out`), the Kepler
  ellipse has `a = kappa/(2|I|)` and `e^2 = 1 - 2|I| s^2/kappa^2`. The pericentre is
  `q_peri = a (1 - e)`. Require E < 0 and `lo(e^2) >= 0` (a real bound ellipse; otherwise the square root and the formula
  are undefined), then `lo(q_peri) > d` at both ends, with `e` bounded above by an outward-rounded
  root of `hi(e^2)` and `a` bounded below. This is the "limiting binary
  pericentre strictly above d". The Kepler formulas are textbook. Note 142 section 1
  supplies the identification of `kappa, n, f, h, s` with the section data (read, join J5).
- **T6. The sign pair.** The scalar interval
  `Pi := Lam_out . DP . A_in` (a double sum of interval products) must **exclude 0**.

**Theorem O4 (conditional on J1, J2, J3).** If a certificate passes T1 to T6, then for every edge
match `(q, p')` with `q in B_in`, `P(q) = p'`, `beta_in(q) = 0 = beta_out(p')` and `d(beta) in Lam`:
(i) all three gaps stay strictly above d along `P`, with a positive margin, and the section crossings
are transverse; (ii) the limiting binary pericentres at `q` and `p'` are strictly above d;
(iii) `d(beta_out)(DP a) != 0`, which is the third hypothesis of note 143 section 1, and by (D) also
`d(beta_in)(DP^{-1} b) != 0`.

*Proof.* (i) T1 and T2: the true flow stays in the boxes (by induction on k from the inclusion
`Phi_h(W_k) in W_{k+1}`), and each gap is bounded below on the box. T3 is the implicit function
theorem on `s(Phi_t(x)) = 0`: the derivative in t is nonzero by transversality. (ii) T5 is the
Kepler pericentre, a monotone expression of the exact intervals, with outward rounding. (iii) The
true `DP` lies in the interval matrix (T4), the true covector in `Lam_out` and the true `a` in
`A_in`. Interval multiplication is inclusion monotone, so the true value
`d(beta_out)(DP a)` lies in `Pi`, and `0 not in Pi`. The last claim is (D). QED, given J1 to J3.

What is **not** shown: J1 (a program that runs the real flow), J2, J3 in dimension n.
The strict margins in T2 and T5 persist on a neighbourhood of the box by continuity. That gives the
"room on all sides" that note 143 section 3 needs. It needs no extra check.

## 4. One check serves all powers (the isometry of note 143 section 6)

Let `R` be a rotation about the L axis (in the plane, a rotation of the plane). It acts on phase
space by `x -> R x` (positions and momenta). Facts, all by direct computation:

- `R` preserves every gap `|r_ij|` and the energy E and the angular momentum L. The chem theorems
  `a_rotation_keeps_every_gap` and `a_rotation_keeps_the_angular_momentum` show this in the plane
  with `c^2 + s^2` kept symbolic.
- `R` commutes with the flow, preserves the sections `{outer radius = S}`, the form `Omega`
  (`the_form_is_invariant_under_a_rotation_of_the_plane`), the function beta (it is built from
  the flow, energy and gaps, none of which see `R`), and so its level sets `Z`.

**Lemma (repetition).** Let `P` be the passage with `P(q) = R p` where `(p, q)` is an edge, and
`(p_i, q_i) = (R^i p, R^i q)`. Then the transition i is `P_i = R^i P R^{-i}` from `q_i` to
`p_{i+1} = R^{i+1} p`. For every i:

1. the tube of `P_i` is the `R^i`-image of the tube of `P`, so T1 to T5 hold for i exactly when
   they hold for i = 0 (gaps and pericentres are `R`-invariant, and `R` maps `f` to `f`);
2. `d(beta_out)(R^{i+1}p)(DP_i a_i) = d(beta_out)(Rp)(DP a)`, where `a_i = DR^i a`. The value is the
   same number for every i, not merely nonzero.

*Proof.* By equivariance `Phi_t R^i = R^i Phi_t`, hence `P_i = R^i P R^{-i}` and
`DP_i = DR^i DP DR^{-i}`. beta is `R`-invariant, so `d(beta)(R^i x) DR^i = d(beta)(x)`. Then
`d(beta)(R^i x)(DP_i DR^i a) = d(beta)(R^i x) DR^i DP a = d(beta)(x) DP a`.
Because `ell` is defined from `Omega` and `Z` only, `DR^i` maps it onto the corresponding line, so
the chart (frame on the outer directions) does not matter. QED.

The chem theorem `one_check_serves_all_powers_of_the_rotation` runs this with an exact 3-4-5
rotation on a made-up symplectic 4x4 matrix: the pairing is the same fraction for i = 0..8.

Two limits of the lemma:

- The interval box for step i is the `R^i` image of the box for step 0. A rotation by a rational
  angle with exact sine and cosine maps boxes to boxes after a rational wrapping, or keep the
  certificate for i = 0 and use the exact lemma. The second is cleaner: nothing is rechecked.
- **Changes of pair.** `R` fixes every body label, so it never swaps the binary. If the pair
  changes inside `P`, the edge `(p, q)` must have the same pair at its two ends (it does: a
  common binary ellipse, note 142 section 1). A pair change **between** edges is then a cycle of
  length m: check m transitions `P_0..P_{m-1}` once each, and use `R^i` for the shift by whole cycles.
  So "all powers" means all powers of the cycle. For a pair-changing transition with `m = 1`
  there is nothing to add. For an edge sequence that is not periodic modulo an isometry, no
  finite check suffices. That case is outside this leaf.
- The exact matching `P(q) = R p` (J4) is an equation. Boxes give it only with an extra
  interval-Newton or Krawczyk step with an invertible Jacobian. That step is not done here.

## 5. The sign form (note 143 section 7)

`g(theta) = beta_in(P^{-1}(0, z0, theta))`, with `g(theta0) = 0` at the edge. The test asks for
`g > 0` at points tending to `theta0`. Finite versions:

- **S1 (derivative sign).** Certify `g' in (0, +inf)` on `[theta0, theta0 + delta]` from the
  intervals of section 3 applied to `P^{-1}` and `Lam_in` (positive instead of nonzero).
  Then `g > 0` on the half-open interval, since `g(theta0) = 0`. This is the one-sided sign form.
  It is a special case of the derivative test and adds nothing for `g'(theta0) = 0`.
- **S2 (tangent strict minimum).** `g(theta0) = 0 = g'(theta0)`, `g'' > 0`. Intervals cannot show
  `g'(theta0) = 0`. It needs an exact reason, such as a symmetry of the edge. If one is supplied
  (a hand join), certify `g'' > 0` on `[theta0, theta0 + delta]` with a second-order enclosure
  and `g' = 0` at `theta0`; then `g > 0` on the punctured interval. Not done here.
- **S3 (witnesses).** A witness `g(theta*) >= h > 0` at one `theta*` is one finite check, but it
  gives one point and not a sequence tending to `theta0`. Note 143 section 7 needs the sequence.
  Taken at fixed distance it gives nothing for the proof. Use S1.

Every positive value of g itself needs a lower bound of beta at a state, again from `Lam`
(zeroth order, with a constant). So S1 to S3 rest on J2 too.

## 6. Verdict

- **Statement as posed:** ill-posed in three points (section 1). Corrected as Theorem O4 with
  hypothesis `Lam`.
- **Proved here (by hand, section 3):** the reduction of clearance, transversality, pericentre and
  the derivative hypothesis to finitely many rational interval operations plus `Lam`, given
  validated-flow soundness (J1) and the duality (J3).
- **Proved exactly (chemlean):** the checker logic on made-up data (accept, refuse at a floor equal
  to the gap bound, refuse a zero-crossing interval, refuse a tangent pair), the two-dimensional
  duality identity, rotation invariance of gaps, angular momentum and the area form, and the
  repetition of the pairing under exact rotations.
- **Not shown:** J1, J2, J3 (n dimensions), J4, J5.

## 7. Smaller statements left

1. `Lam`: explicit constants in note 39 estimate 1, so that `d(beta)` at a section state lies in a
   rational box around `d(1 - x^2/2)`.
2. A program that validates the real three-body flow and variational equation on one passage
   (J1), producing T1 to T4 for one explicit transition.
3. The duality of note 143 section 2 in dimension n, as a chemlean theorem (J3).
4. Exact matching `P(q) = R p` by a Krawczyk box (J4).
5. A strict local minimum with `g'(theta0) = 0`: an exact structural reason (S2).
