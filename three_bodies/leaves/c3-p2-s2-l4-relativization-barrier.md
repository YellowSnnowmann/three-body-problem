# c3-p2-s2-l4. A relativization barrier for equality in P2

Serves core problem c3-p2, strategy S2, lemma l4. Kind: impossibility, over an
abstract class.
Status: **proved-conditional, with a corrected statement.** The barrier is proved for an
explicit class `C` of fields (axioms A1 to A4). It is not shown that the real Newtonian
field lies in `C`, and the claim "any proof must use the Newtonian algebraic form" is
**too strong as worded**; the corrected form is in section 5.
Program: [the program](c3-p2-s2-l4-relativization-barrier.chem.py) (7 theorems, 4 sorries).

## Joins by reading, and sources

- Sibling lemma "l3" named in the task: **no file by that name exists** in this
  repository. "Each U_M satisfies l3" is read as "satisfies H16 with the same constants".
  Since H16 is a hand note about the true system, I replace it by the explicit axioms
  A1 to A4 below. That replacement is a definition, not a theorem.
- [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md): **read** (N1 to N5,
  Z_Q, H16 as summarised there). Its N3 is the model for the reduction here.
- Graca, Zhong, Buescu, arXiv 1201.0164, and Graca, Zhong, TOCS 2015: abstract and an
  excerpt **seen**, not the proofs. They treat non-computability for analytic systems.
  **Analogy only. Nothing rests on them.**
- Hand joins that no program checks:
  - (J1) Class `C` (A1 to A4) is non-empty and has a member with rational `(d0, v0)`
    on `Sigma` (section 2 says exactly what is needed).
  - (J2) Halting is Pi^0_1-complete; trisection on a strictly monotone computable
    function; the second incompleteness theorem. Textbook, not formalised.
  - (J3) In section 4, that the theory `T` formalises the reduction of section 3.
- No float run is used.

## 1. What the task asks, and what is wrong with it

The task wants a computable map `M -> U_M`, `U_M = eps0 U + sum_n 2^-n [M halts at n]
delta_n U'`, every `U_M` in the H16 class with the same constants, and a fixed rational
point on `Sigma(U_M)` iff `M` never halts.

Three corrections.

1. **Sum.** Since `M` halts at most once, the sum has at most one term. It is a finite
   sum of analytic functions, so `U_M` is analytic. No convergence issue arises.
2. **`eps0` "by trisection".** Trisection needs a sign change that is a single crossing.
   A computable continuous function with a sign change need not have a *computable*
   root unless its roots are isolated (a Specker-type example exists for non-monotone
   functions; I state this from memory, not proved here). So I add strict monotonicity
   (A3) and use trisection (plain bisection would have to decide `v*(mid) = v0`; see
   section 2). Without A3 the construction is not shown to be computable.
3. **"Same constants".** I cannot check H16 for `U_M`, because H16 is a note about the real
   system. I define `C` so that A1 asserts it, with slack.

## 2. The class C

Fix `U` (an analytic tidal potential), a rational section data `d0`, and a rational
`v0`. Write `v*(eps)` for the unique outward speed of H16 for the field `eps U` at data
`d0`. Let `Sigma(eps U) = {Delta = 0}`, the graph of `v*` (as in p2-no-algebraic-certificate).

- **A1 (H16 on a window).** For all `eps` in a window `W = [e_lo, e_hi]`, the field
  `eps U` satisfies H16 with constants independent of `eps`.
- **A2 (computability).** `eps -> v*(eps)` is computable on `W`, uniformly (H16 section 5).
- **A3 (strict monotonicity).** `v*` is strictly increasing in `eps` on `W`, and `v*(e_lo) < v0 <
  v*(e_hi)`.
- **A4 (analytic, computable fields).** Each `eps U`, `eps` computable, is a real-analytic
  field given by a program.

By A2, A3 and trisection, there is a **computable** `eps0` in the interior of `W` with
`v*(eps0) = v0`. (Trisection step: on `[a,b]` pick `a<c<d<b`; since `v*(c) < v*(d)`,
one of `v*(c) < v0` or `v*(d) > v0` holds, and dovetailing the two semi-decisions finds
one; discard `[a,c]` or `[d,b]`. Plain bisection would need to decide `v*(mid) = v0`,
which is not possible.) Put `kappa = min(eps0 - e_lo, e_hi - eps0)`.

**J1, what C needs to be useful.** A non-empty `C` with a rational `v0` in the range of
`v*`. Rational `v0` in the range exists whenever `v*` is continuous and non-constant
(intermediate values). Axiom A3 for the true Newtonian tidal family is **not shown**.
Because `eps` here is a coupling, not a mass, it is not even clear which parameter of the
real problem plays the role of `eps`.

## 3. The construction and its proof

For a machine `M` let `t_M = kappa * 2^-n` if `M` halts at step `n >= 1`, else `0`.
(Equivalent to the task's sum with `U' = U`, `delta_n = kappa`. Taking `U' = U` is allowed
by the task, and A3 then gives the strict shift. A general `U'` would need its own
monotonicity.) Define `U_M = (eps0 + t_M) U`.

**Lemma 1 (computable map).** `M -> t_M` is a computable real, uniformly in `M`: to
precision `2^-k` run `M` for `k` steps; any later halt changes `t_M` by at most
`kappa 2^-k`. So `U_M` is given uniformly by a program, and A4 holds.

**Lemma 2 (window).** `0 <= t_M <= kappa/2`, so `eps0 + t_M` is in `W`; A1 holds with the
same constants. (Program: `halting_shift_stays_in_the_allowed_window`.)

**Lemma 3 (the equivalence).** `(d0, v0)` lies on `Sigma(U_M)` iff `M` never halts.
- If `M` never halts, `t_M = 0`, `U_M = eps0 U`, `v*(eps0) = v0`. On `Sigma`.
  (Program: `non_halting_keeps_the_start_on_sigma`.)
- If `M` halts, `t_M > 0`, so by A3 `v*(eps0 + t_M) > v0`. The start with speed `v0` is
  not on the graph; it is off the graph, hence off `Sigma`. (The dynamical reading, that it lies below the
  graph and the outer body returns, is not used and not shown here.)
  (Program: `a_strict_increase_moves_the_exact_speed`, in the linear model.) []

**Corollary 1 (uniform undecidability).** No algorithm takes a program for a field in `C`
and decides whether `(d0, v0)` lies on its `Sigma`. Membership is Pi^0_1-complete over
`C`: it is co-r.e. by H16 (non-membership has a finite witness, section 5 of
p2-no-algebraic-certificate), and hard by Lemma 3 and Lemma 1. In particular it is not
semidecidable.

**What is new against N3.** N3 fixed the field and varied `v` over computable reals. Here
`(d0, v0)` is a fixed rational and the field varies. Formally the two are the same
reduction through the monotone reparametrisation `eps <-> v*`, so the gain is in the
setting, not in the mathematics. I say so plainly.

## 4. The proof-theoretic form

A statement about "proofs that use only structure" needs a formal reading.

**Corollary 2.** Let `T` be a consistent, r.e. theory containing arithmetic and axioms A1
to A4, and proving Lemma 3 as a theorem about programs (J3). Then there is a machine `M_T`
that never halts, such that `T` does not prove "`(d0, v0)` on `Sigma(U_{M_T})`".

*Proof.* Let `M_T` search for a `T`-proof of `0 = 1`. It never halts since `T` is
consistent. If `T` proved "on `Sigma(U_{M_T})`", then by Lemma 3 inside `T` it would prove
that `M_T` never halts, which is `Con(T)`. Second incompleteness theorem. []

This says: for any fixed consistent `T` as above, some **non-halting** member `U_{M_T}`
of `C` (one that does satisfy the conclusion; halting members do not) is out of reach of
`T`. So no single `T` proves the conclusion for all members that satisfy it, whatever
its strength. Each `T` has its own `M_T`; there is no one machine good against all `T`. A proof for one
specific `U_M` is still possible when `T` knows more about `M`.

## 5. What this does and does not give, and the corrected claim

The task claims: any proof must use the exact Newtonian algebraic form, which points to
S1. Three limits on that.

1. **The barrier is uniform.** It rules out one procedure over `C`. It does not rule out a
   proof for the single field `eps0 U` with rational data. Each member `U_M` is a field
   for which a proof may exist.
2. **"Newtonian form" is not the right dividing line.** If `eps` were a Newtonian
   parameter (a mass ratio, say) and A3 held, then the same construction with a *computable
   real* mass parameter lives inside the exact Newtonian family and gives the same
   barrier. This is N3 again. What the real problem has that `C` lacks is that its
   data are **rational** (or algebraic). `eps0` is computable and not
   shown to be rational or algebraic (it makes `v*(eps0) = v0` rational; nothing here
   decides what kind of number it is).
   So the right corrected claim is:

   > **(Corrected R, conditional on a family in `C`, not shown for the real problem.)**
   > No proof of decidability of `Sigma`-membership, or of its
   > non-existence, can be uniform over computable-real parameters of an analytic
   > H16-type family. A proof must use that the data are rational (or algebraic) *and* the
   > exact algebraic form of the field.

   The last clause is a heuristic reading, not a theorem: the barrier does not show that
   rational data escape it.

3. **Existence of `C` with the real field is open.** Whether the Newtonian problem has
   the parameter `eps` with A1 to A3 is not shown. Z_Q is untouched.

## 6. Part (iii), record for D

The task asks for the honest `D'`: decide every rational start outside `Z`, diverge on
`Z`. I do not prove it here because its proof uses leaves that I have not read for this
lemma (the open-search leaves `r2-g5-p2-open-searches-halt-off-sigma` and
`r2-g5-p2-no-open-certificate-for-equality` are listed in ROUND2.md, which says: both
conditional on H16). The consequence this lemma contributes is the *limit*: `D'` cannot
be improved to "decide membership of `Z`" by any procedure uniform over `C`
(Corollary 1). Whether `D'` is attainable on the real field with rational data is the
part (iii) statement, left to the sibling leaf, and it is not proved here.

## 7. Sublemmas, strictly smaller than the statement

1. **A3 for the real family.** A one-parameter analytic deformation of the Newtonian
   field, with a rational `d0` and `v*` strictly monotone in the parameter. (Open; needs H16.)
2. **A general `U'`.** A monotonicity-in-`t` condition so that `U'` other than `U` works.
3. **A computable `eps0` without monotonicity.** Whether a sign change plus analyticity
   gives a computable root. (Not needed if A3 holds.)
4. **Step from Corollary 2 to specific `U_M`.** Non-uniform proofs may exist; which
   members of `C` have a proof is the real question.
5. **H16 review.** Everything rests on it through A1.

## Checks

```sh
uv run chemlean three_bodies/leaves/c3-p2-s2-l4-relativization-barrier.chem.py
uv run chemlean --sorries three_bodies/leaves/c3-p2-s2-l4-relativization-barrier.chem.py
```

The first checks 7 theorems with no failure. `--sorries` lists four:
`class_c_axioms_and_eps0`, `membership_is_pi_one_hard_over_c`,
`sound_theory_misses_a_nonhalting_machine`, `the_real_three_body_field_lies_in_c`.
`general_theorem.chem.py --sorries` was not run. No other file was edited.
