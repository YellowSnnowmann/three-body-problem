# h5-mech-k4-sa-03: the circle-mean identity `A{K,G} = {K, A G}`

Serves **k4-cnew**, through the S-avg step of
[h4-k4-cnew-row12-hamiltonian-derivation](h4-k4-cnew-row12-hamiltonian-derivation.md) section 7
and the JA sorry of
[h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md); it is the identity
named there and in [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) sections 2
and 3.

**Status: open, and not expressible in chemlean.** This leaf does not prove the identity. It
gives the exact statement, a complete proof on paper, the precise certificate a chemlean pull
request would have to add before the statement can even be written, and a machine-checked
algebraic slice and exact model. The companion program
[h5-mech-k4-sa-03.chem.py](h5-mech-k4-sa-03.chem.py) has **no `sorry`** and **no float**;
`uv run chemlean` says `ok (20 theorems)` and `--sorries` lists nothing. The obligation stays
open, and the parent's S-avg (JA) stays open with it.

## 1. The exact obligation

Let `M` be a phase space with a Poisson bracket `{.,.}`. Let `phi_t` be the flow of a canonical
(Hamiltonian) vector field, a one-parameter group of canonical maps, with `t` on the circle
`R / 2 pi Z`. Let `G` be a smooth function of the state, and define the circle mean

    A G = (1 / 2 pi) int_0^{2 pi} G(phi_t) dt.

Let `K` be a first integral of the flow:

    K(phi_t) = K     for every t.

Then, for every `G`,

    A{K, G} = {K, A G}.                                              (S-avg)

This is exact, not an approximation in any small parameter. The hypotheses used are that the
bracket and the integrands are continuous on the compact circle, so that the integral exists and
`{K, .}` passes through it; nothing about three bodies enters.

Two forms are used in the sources, and they are the same identity by skew-symmetry. If `K` is
invariant, then

    A{K, G} = {K, A G}                    (the first-slot form, proved here),

and, exchanging the two slots and using `{F, K} = -{K, F}`,

    A{F, K} = {A F, K}                    (the second-slot form).

The second-slot form is the one written in r2-g5 section 2 as
`A{F, rho B} = {A F, rho B}` and `A{F, Psi_bar} = {A F, Psi_bar}`. Nothing weakens if only the
first-slot form is proved; the second-slot form is a corollary.

## 2. Sources, and what was read

- [h4-k4-cnew-row12-hamiltonian-derivation](h4-k4-cnew-row12-hamiltonian-derivation.md),
  section 7. **Read.** It states "The identity `A{K, G} = {K, A G}` is exact", gives the
  first-order averaging estimate by hand in the same section, and records that it stays a program
  `sorry` "only because chemlean has no averaging theorem". This leaf examines that claim
  precisely and does not contradict it.
- [h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md), the join **JA**.
  **Read.** JA is "the secular flow of the inner vectors is the average over the fast inner angle
  of the exact Poisson flow": the exact flow is derived there, the averaging step is read.
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md), sections 2 and 3. **Read.** Its
  "two facts on the mean", `A{F, rho B} = {A F, rho B}` and `A{F, Psi_bar} = {A F, Psi_bar}`, and
  its degree-one conclusion, "the mean of the `eps^1` part is `-Psi_bar` at every step". These are
  the consequences whose algebraic core this leaf isolates.
- [h5-mech-k4-cn-01](h5-mech-k4-cn-01.md) and [h5-mech-k4-cn-02](h5-mech-k4-cn-02.md). **Read.**
  Sibling mechanical leaves; they fix the house style for a strictly closed algebraic leaf, which
  this one cannot be.
- chemlean `docs/specs/language.md`, and `src/chemlean/certificates.py` (the atom reader
  `_read_atoms`, the step list `_STEPS`, the rule dispatch `_check`) and `src/chemlean/prover.py`
  (`Unknown`, `change`, `show`). **Read.**
- No outside paper. No float run. Nothing here rests on a source that was not read.

## 3. The proof, on paper

For each `t`, the pullback along `phi_t` is a Poisson-algebra isomorphism, because `phi_t` is
canonical. Hence

    {K, G}(phi_t) = {K(phi_t), G(phi_t)} = {K, G(phi_t)},

where the second equality is the hypothesis `K(phi_t) = K`. Average both sides over `t`:

    A{K, G}
      = (1 / 2 pi) int_0^{2 pi} {K, G}(phi_t) dt
      = (1 / 2 pi) int_0^{2 pi} {K, G(phi_t)} dt
      = { K, (1 / 2 pi) int_0^{2 pi} G(phi_t) dt }
      = {K, A G}.

The third equality is the only analytic step: for fixed `K`, the map `G -> {K, G}` is linear
over the reals and continuous in the smooth topology (it is a derivation, so additive and
`R`-linear), so it commutes with the integral of the continuous family `t -> G(phi_t)` on the
compact circle. That is the whole proof. Its content is exactly two structural facts:

1. **canonical pullback is a Poisson automorphism:**
   `{F, G}(phi_t) = {F(phi_t), G(phi_t)}`;
2. **the mean is linear:** it commutes with `{K, .}` in the second slot.

Neither fact is a three-body fact, and neither is an approximation.

The second-slot form follows as described in section 1.

## 4. The consequence: the degree-one mean is exactly `-Psi_bar` at every step

This is the use made of the identity in the averaging, r2-g5 section 3 and row12 section 7. In
the scheme of r2-g5, after step `s` the degree-one part of the energy is

    H0 + rho B - Psi_bar + Z_s^(1),        Z_s^(1) = {rho B, G_s},

where `G_s = chi(Z_s)` is a generator chosen with zero mean (`A chi f = 0` for every `f`, with
`A f = 0`; r2-g5 section 2). The unperturbed part `H0 + rho B` is invariant under the fast
circle action, so `A(H0 + rho B) = H0 + rho B`, and `A Psi = Psi_bar`. The one term that could
move the mean is the degree-one addition. Here `G_s` has zero mean, but it is not invariant, so
the second-slot form does not apply with `G_s` as the invariant partner. The first-slot form does
apply, because `rho B` is invariant. With `K = rho B` invariant and `G = G_s`,

    A Z_s^(1) = A{rho B, G_s} = {rho B, A G_s} = {rho B, 0} = 0.

The intermediate step `{A rho B, G_s}` is *not* equal to `{rho B, A G_s}` here: `G_s` is not
invariant, so in general `A{rho B, G_s}` is not `{A rho B, G_s}`. The program exhibits this
(theorem `the_second_slot_step_needs_the_invariant_in_the_second_slot`).

Therefore the mean of the degree-one part is `H0 + rho B - Psi_bar`, that is, relative to the
unperturbed mean it is exactly `-Psi_bar`, at every step and to all orders in `p` (not only below
weight 12). This is statement (a) of r2-g5 section 3; the identity is what makes it exact.

The program checks the algebraic core of this in the model on a nondegenerate zero-mean
generator: with `F = ((x1^2 - y1^2)/2) y2` one has `A F = 0` but `{K, F} != 0`, and
`A{K, F} = {K, A F} = 0` (theorem
`the_mean_bracket_vanishes_when_the_second_argument_has_zero_mean`).

## 5. Why chemlean cannot express it: the precise missing certificate

**The surface.** A chemlean formula is a polynomial in finitely many atoms, and an atom is an
unknown, the root of a polynomial, or one over such a polynomial
(`certificates.py:134 _read_atoms`; the refusal is `certificates.py:146`). A claim compares such
a polynomial with zero (`_KINDS`, `certificates.py:41`). The proof steps are the twelve of
`_STEPS` (`certificates.py:514`), and the statement rules are the nine of
`certificates.py:704 _check`. There is no function type: `Unknown.as_quantity` returns `None`,
so an `unknown` is one real number (`prover.py:196`). There is no flow, no pullback, no Poisson
bracket, and no integral term.

So neither `A G` nor `{K, G}` is a term of the language. The identity cannot be stated, let
alone proved. The program machine-witnesses this: the atom reader refuses `flow` and `mean`
atoms, the step and rule lists contain no mean or flow rule, the vocabulary has no flow, mean,
bracket or function name, and calling `mean`, `flow` or `bracket` is a `NameError`.

**The missing certificate.** The smallest rule that would carry this obligation, following the
proposed route, has four parts. C1 and C4 realize the "circle-mean operator certificate"; C2 is
the "canonical-flow bracket invariance"; C3 is the rule that joins them. The proposed operator
property `A(f o phi_t) = A f` (translation invariance of the mean) belongs to C1; note that the
displayed proof of section 3 does not need it, only linearity in the second slot, but it is a
true property of the same operator and helps identify it.

- **C1, a term former for the flow and the circle mean.** A function/expression type with a
  parameter, and a term `mean(phi, G)` denoting `(1/2 pi) int_0^{2 pi} G(phi_t) dt`, where
  `phi_t` is a one-parameter group of maps. This needs a notion of function of the state, a flow
  parameter `t`, composition `G(phi_t)`, and the definite integral over the circle. The current
  grammar has no binder for `t` and no integral at all.
- **C2, flow and invariance certificates.** A certificate that `phi_t` is canonical (its pullback
  is a Poisson-algebra automorphism) and a certificate that `K(phi_t) = K` for every `t`. These
  are predicates on terms of the function type; chemlean has no predicate for either.
- **C3, the commuting rule.** A statement rule, in the prover and independently in
  `certificates.py`, that takes C1, C2 and bracket linearity and derives (S-avg). Its
  mathematical content is the three lines of section 3. It must *derive* the identity; it may not
  let the caller declare `A{K,G}` or `A G` (section 7).
- **C4, the support rules.** A Poisson-bracket term former on the function type, with bilinearity
  and the derivation rule in each slot; linearity of the mean over functions, i.e. the
  commutation of the derivation `{K, .}` with the integral; and real linearity in each slot.
  These are exactly what the program checks on a concrete polynomial model, but the language has
  no term former to attach the rules to.

The repository rule says a new rule of proof belongs in chemlean, with its part in
`certificates.py`, its tests, and an ADR, and goes there as a pull request. C1 to C4 are that
pull request. This leaf does not make it and adds no axiom or lax rule.

**What is *not* missing.** The algebra is elementary and is checked here: bilinearity, the
derivation rule, skew-symmetry, and the exact integral in a nondegenerate model. The missing
piece is grammar and a certificate, not a mathematical idea.

## 6. What the program checks, theorem by theorem

The program has 20 theorems, all exact, no `sorry`. Grouped:

**Absence (5).**

- `the_vocabulary_has_no_flow_mean_bracket_or_function_name`
- `the_atom_kinds_are_three_and_refuse_a_flow_or_mean_atom`
- `the_step_and_rule_sets_are_exactly_the_documented_ones`
- `an_unknown_is_one_number_and_there_is_no_function_type`
- `there_is_no_flow_mean_or_bracket_name_to_call`

**The algebraic slice (4).** In a four-variable polynomial ring over `Q` with the standard
bracket `{f,g} = f_x1 g_y1 - f_y1 g_x1 + f_x2 g_y2 - f_y2 g_x2`:

- `the_bracket_is_bilinear_on_every_monomial_pair_up_to_degree_three` checks
  `{K, aG + bH} = a{K,G} + b{K,H}` and its first-slot form for every monomial triple of total
  degree at most 3, with `a = 2/3`, `b = -5/2`;
- `the_bracket_is_a_derivation_in_its_second_argument_on_monomials` checks
  `{K, GH} = {K,G}H + G{K,H}` on the same basis;
- `the_bracket_is_skew_symmetric_and_kills_constants_on_monomials`;
- `a_large_exact_instance_of_the_bilinear_slice` checks one nonzero instance with coefficients
  `11/4` and `-3/8`, so the checks are not all vacuous.

These are the "only algebraic slice checkable" named in the task. The basis is finite (35
monomials); the passage from the basis to all polynomials is by bilinearity, a hand step.

**The exact R^4 model (9).** On `R^4` the flow rotates the `(x1, y1)` plane and fixes
`(x2, y2)`. Its circle mean is computed in closed form from
`(1/2 pi) int cos^m(t) sin^n(t) dt`, so the model uses the actual integral, not a quadrature.
`K = x2` and `K = x2^2 + y2^2` are independent first integrals of the flow.

- `the_first_plane_rotation_is_the_hamiltonian_flow_of_half_the_radius_squared` shows the flow
  is generated by `H = (x1^2 + y1^2)/2` on a monomial basis, so it is canonical;
- `the_quarter_turn_preserves_the_bracket_on_monomial_pairs` checks canonicality at `t = pi/2`;
- `the_independent_first_integrals_are_fixed_by_the_flow` checks `K(phi_t) = K`;
- `the_circle_mean_of_the_model_flow_is_linear_and_normalised` checks `A 1 = 1`, `A x1 = 0`,
  `A x1 y1 = 0`, `A x1^2 = (x1^2 + y1^2)/2`;
- `the_continuous_mean_identity_for_K_equals_x2` checks (S-avg) for every monomial `G` of total
  degree at most 3;
- `the_continuous_mean_identity_for_K_equals_x2_squared_plus_y2_squared` checks it for the second
  independent first integral on the same basis;
- `the_mean_identity_is_not_trivial_on_the_model` exhibits monomials on which both sides are
  nonzero and equal. This matters: in two dimensions every first integral is a function of the
  Hamiltonian, so `{K, .}` is a multiple of the flow derivative and the mean of `{K,G}` is
  always zero. The 4-D model avoids that degeneracy; 8 of the 35 monomials of degree at most 3
  have both sides nonzero.
- `the_mean_bracket_vanishes_when_the_second_argument_has_zero_mean` is the consequence of
  section 4, on a nondegenerate zero-mean generator `F = ((x1^2 - y1^2)/2) y2` for which `A F = 0`
  but `{K, F} != 0`.
- `the_second_slot_step_needs_the_invariant_in_the_second_slot` exhibits the false intermediate
  step `{A rho B, G_s}` and shows it differs from `{rho B, A G_s}`, while the correct first-slot
  chain vanishes, matching section 4.

**The circular route (2).** `a_declared_rate_is_restated_not_derived` and
`an_undeclared_unknown_does_not_change`.

The model is an **instance**, not the theorem. It has one flow and two first integrals, and the
monomial basis is bounded. It shows the exact integral behaves as the identity requires and that
the identity is not vacuous; it does not close S-avg, and it is not offered as a proof of it.

## 7. The circular route, and why it is not a proof

`change(formula, rates)` is the chain rule along *declared* rates (`prover.py:372`); it never
derives a rate from a formula's definition. So one can introduce an unknown `G`, declare its
rate, or introduce a mean and declare the identity, and `change` will restate the declaration.
The program checks this: for arbitrary `G` and `R`, `change(G, [(G, R)])` is `R`, and an
undeclared unknown does not change. Using that as a proof would assume the conclusion. It is the
only route the current rules offer, and it is not a proof.

A `sorry` naming S-avg would also not help: a `sorry` marks an unshown step, it does not show it.
This leaf adds no `sorry` because it does not claim the theorem.

## 8. Joins made by reading (no program checks them)

- **R0.** The running chemlean is the editable checkout named by `pyproject.toml`; the program
  inspects the running module's surfaces, not the text of a specification.
- **R1.** `_STEPS`, `_MOTIONS` and the nine rule names are the language's *whole* proof and
  statement surface. The program checks equality with the documented finite lists for steps and
  motions, and reads the rule set exactly: the keys of `_check`'s dispatch dict, taken from the key
  tuple in its own code object, and checked behaviourally (each documented rule is accepted, and
  `mean`, `flow`, `bracket` and other non-rules are refused). That this dispatch dict is the only
  place a rule may be accepted is read.
- **R2.** The paper proof of section 3, and the claim that the `R^4` model is an instance of the
  statement with the actual circle mean. The gap between the model and the general statement is
  exactly the missing rule C1 to C4; no program closes it.
- **R3.** The degree-one consequence of section 4 uses the averaging scheme of r2-g5 section 3
  and the zero-mean generator `G_s = chi(Z_s)`; those are read from r2-g5, not derived here.

## 9. Checks run

`uv run chemlean three_bodies/leaves/h5-mech-k4-sa-03.chem.py`:
`ok (20 theorems)`. `--sorries` on the same file: `ok (20 theorems)`, lists nothing.
`uv run ruff check` and `uv run ruff format --check` on the program: pass. The full repository
test suite and the general theorem's `--sorries` check were not run; they belong to the final
judge.

## 10. What this closes, and what stays open

- **Not closed:** S-avg (JA). The identity is not machine-proved, and cannot be stated in the
  current language. The parent's `sorry` stays open with it.
- **Reported precisely:** certificates C1 (flow and mean term former), C2 (canonical-flow and
  first-integral certificates), C3 (the commuting rule, derived in prover and checker), C4
  (bracket term former and mean linearity). A chemlean pull request adding these makes the
  statement writable; section 3 is the proof it must carry.
- **No weakening:** no special case is claimed as the obligation, no axiom or lax rule is added,
  and no float is used. The `R^4` model is labelled an instance throughout.
