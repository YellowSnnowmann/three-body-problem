# h5-mech-k7-a07: the Leibniz obligation, and the certificate chemlean is missing

Serves **k7-clock**, through the integrated-twice step of
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) section 8. This
is ledger row **K7-A07** of [K7-MICRO-LEDGER](K7-MICRO-LEDGER.md).

**Status: open, and not expressible in chemlean.** This leaf does not prove K7-A07. It gives the
exact statement, a complete classical proof on paper, and the precise certificate a chemlean pull
request would have to add before the statement can even be written. The companion program
[h5-mech-k7-a07.chem.py](h5-mech-k7-a07.chem.py) has **no `sorry`** and no float; it machine-witnesses
the absence and the one circular route that could look like a proof. `uv run chemlean` says
`ok (8 theorems)`, and `--sorries` lists nothing.

Nothing in this leaf is evidence for a three-body claim. The obligation is left open, and the
parent's `sorry_fundamental_theorem_of_calculus` (Leibniz clause) stays open with it.

## 1. The exact obligation

Let `a < b` be real, `f : [a,b] -> R` continuous, and `phi` a `C^1` function on an open interval
that contains `[0, b-a]`. Define

    G(T) = int_a^T f(z) phi(T - z) dz,      T in [a,b].

Then `G` is `C^1` on `[a,b]` (one-sided at the endpoints), and for every `T` in `[a,b]`

    G'(T) = f(T) phi(0) + int_a^T f(z) phi'(T - z) dz.        (L)

This is the general form. The source proof uses the instance `phi(s) = 1 - cos s`, `f` the
forcing, `a = 0`, for which `phi(0) = 0`, `phi'(s) = sin s`; (L) is exactly the line in section 8
that turns `Gd'(T)` into `delta(T)`. The obligation is the general statement, not that instance.

Neither `phi` nor `phi'` is assumed integrable or bounded beyond what continuity gives: on the
compact interval these follow, and the proof below uses only that.

## 2. The classical proof (on paper, not machine-checked)

This is the mathematical content the missing certificate must carry. It is not a chemlean proof;
nothing below is checked by a program.

Define, on the triangle `a <= u <= T <= b`,

    Phi(T,u) = int_a^u f(z) phi(T - z) dz.

**Step 1, the upper limit.** Fix `T`. The map `z -> f(z) phi(T - z)` is continuous on `[a,b]`,
being a product of continuous functions. By the fundamental theorem of calculus (part 1),

    d/du Phi(T,u) = f(u) phi(T - u),   hence   d/du Phi(T,T) = f(T) phi(0).

**Step 2, the parameter.** Fix `u`. For `h != 0` with `T + h` in `[a,b]`,

    (Phi(T+h,u) - Phi(T,u)) / h = int_a^u f(z) [phi(T+h-z) - phi(T-z)] / h dz.

By the mean value theorem the bracket equals `phi'(xi)` for some `xi` between `T-z` and
`T+h-z`. On the compact interval `[0, b-a]` the continuous function `phi'` is uniformly
continuous: for every `eps > 0` there is `delta > 0` such that `|phi'(s) - phi'(t)| < eps`
whenever `|s - t| < delta`. Hence for `|h| < delta` the bracket differs from `phi'(T-z)` by less
than `eps` at every `z`, so the difference quotient differs from

    int_a^u f(z) phi'(T - z) dz

by at most `eps * sup|f| * (u - a)`. As `eps` is arbitrary, the partial derivative exists and
equals that integral. It is continuous in `(T,u)`: `f(z) phi'(T-z)` is continuous on the compact
triangle, so the integral over `[a,u]` depends continuously on `(T,u)`.

**Step 3, the chain rule.** `G(T) = Phi(T,T)`. Both partial derivatives are continuous on the
triangle, so `Phi` is `C^1` there; composing with the `C^1` map `T -> (T,T)` gives `G` `C^1` and

    G'(T) = d/dT Phi(T,T) + d/du Phi(T,T)
          = int_a^T f(z) phi'(T - z) dz + f(T) phi(0).

That is (L). At `T = a` the same argument gives the right-hand derivative, since `Phi_u(a,a)`
is read through the one-sided fundamental theorem on `[a,a]`. This completes the proof of the
obligation on paper.

The hypotheses are sharp for this proof: continuity of `f` makes the upper-limit integrand
continuous, `C^1` of `phi` gives the mean value theorem and uniform continuity of `phi'` on a
compact set. No further hypothesis is used, and none is dropped.

## 3. Why chemlean cannot express it: the precise missing certificate

The formulas of chemlean are polynomials in finitely many atoms, and an atom is an unknown, the
root of a polynomial, or one over such a polynomial (`certificates.py:134 _read_atoms`; the
refusal of any other kind is `certificates.py:146`). A claim compares such a polynomial with
zero (`_KINDS`, `certificates.py:41`). The proof steps are the twelve of `_STEPS`
(`certificates.py:514`), and the statement rules are the nine of the dispatch at
`certificates.py:704 _check`. None of these can mention an integral or a function of a variable.
Concretely, four certificates are missing.

**M1, a term former for the definite integral.** The language needs a formula that denotes
`int_a^T f(z) phi(T-z) dz`: a binder for the integration variable `z`, the ambient parameter `T`,
and the integrand `f(z) phi(T-z)` as a formula in them. The current grammar has no binder at all:
`_polynomial` (`certificates.py:59`) reads a polynomial in a fixed list of atoms. The minimal
addition is a new atom kind (say `{"integral": {...}}`) whose value is the integral, together with
the scope of `z` and substitution of the endpoints. Without M1 the left-hand side `G` of (L) is
not a term, so (L) cannot be stated.

**M2, terms and certificates for `phi` and `phi'`.** The obligation is about an arbitrary `C^1`
function. `unknown` is a single real number, not a function: `Unknown.as_quantity` returns `None`
(`prover.py:196`). There is no type of functions and no predicate saying `phi` is `C^1` or that
`f` is continuous. A certificate is needed that names `phi`, names `phi'`, and asserts `C^1` on
the interval `[0, b-a]`; the value `phi(0)` must be readable from it. This is the same boundary
ledger row **K7-A04** records.

**M3, the Leibniz rule itself.** A new statement rule (in the prover and, independently, in
`certificates.py`, since the checker may not trust the prover) must take the M2 certificates for
`f` and `phi`, the M1 term for `G`, and conclude both `G is C^1` and the identity (L). The rule
must *derive* the right-hand side from the integral's definition. In particular it is not enough
to let the caller declare `G'`; that is the circular trap of section 4.

**M4, the support rules.** The paper proof uses four facts, each absent for the same reason:
FTC part 1 for Step 1 (**K7-A05**); the mean value theorem for Step 2 (**K7-A11**); the chain
rule for a function of two variables for Step 3 (**K7-A10**); and continuity of `f` and of the
integrand, which is part of M2 (**K7-A04**). M3 may consume these as certificate arguments, but
it cannot be checked without them.

The repository rule says a new rule of proof belongs in chemlean with its part in
`certificates.py`, its tests, and an ADR, and goes there as a pull request. M1 to M4 are that
pull request. This leaf does not make it and does not edit chemlean.

## 4. The circular route, and why it is not a proof

`change(formula, rates)` is the chain rule of `prover.py:372`, exported at `prover.py:1891`. Its
`rates` argument is a *declaration*: every unknown not listed does not change, and every unknown
listed changes at exactly the rate given. It never derives a rate from a formula's definition.

So one can write `G = unknown("G")`, declare `G'` to be the right-hand side of (L), and ask
`change(G, [(G, rhs)]) == rhs`. The program does exactly this with an unknown `G` and any formula
`R` (`a_declared_rate_is_restated_not_derived`): the result is `R == R`. That checks the
declaration, not Leibniz. A rate key must be a single unknown, not a composite formula or a
number, and the rate must be a formula; `_rates` (`prover.py:1832`) refuses each of those, and the
program checks that it does, so the restatement is available exactly where the trap would be.
Using it as a proof would assume the conclusion, which the repository rule forbids. It is the only
route the current rules offer, and it is not a proof.

A second non-route is a special case: for constant `f` and polynomial `phi` the integral has a
polynomial closed form, and `change` can differentiate that closed form. But the obligation is
for every continuous `f` and `C^1` `phi`, and the special case checks only a known antiderivative;
it does not check differentiation under an integral sign. No such case is claimed here.

## 5. What the companion program checks

[h5-mech-k7-a07.chem.py](h5-mech-k7-a07.chem.py), eight theorems, no `sorry`, no float:

* `the_vocabulary_has_no_integral_or_leibniz_name`: none of the integral or generic-derivative
  names is in `chemlean.__all__`;
* `the_atom_kinds_are_three_and_refuse_an_integral`: `_read_atoms` reads only `unknown`, `root`,
  `inverse`, and refuses an `integral` kind with the exact message;
* `the_step_and_rule_sets_are_exactly_the_documented_ones`: `_STEPS` and `_MOTIONS` equal the
  documented lists, all nine rule checkers exist, and no step or rule names an integral or
  Leibniz;
* `an_unknown_is_one_number_and_there_is_no_function_type`: `Unknown.as_quantity` is `None`, and
  no function, continuity, `C^1` or integrability name is in the vocabulary;
* `there_is_no_integral_or_leibniz_name_to_call`: calling `integral` or `leibniz` is a
  `NameError`;
* `change_is_the_chain_rule_along_declared_rates`: `change(x**2, [(x,v)]) == 2 x v`, exactly;
* `a_declared_rate_is_restated_not_derived`: for an unknown `G` and any formula `R`,
  `change(G, [(G,R)]) == R`, the circularity of section 4; a composite key, a number key, a
  non-formula rate and a second rate are each refused, as `_rates` needs one unknown per rate;
* `an_undeclared_unknown_does_not_change`: `change(G, []) == 0`, so `change` sees only declared
  rates.

The program proves no three-body fact and no part of (L). It is an exact account of the surface
that would have to change.

## 6. Dependencies, and a correction to the stated ones

The task names **K7-A05** and **K7-A06** as the dependencies; the ledger row for A07 names
**K7-A05** and **K7-A04**. Reading the proof of section 2 settles the difference:

* **A05** (FTC part 1) is used, exactly for Step 1 and the boundary term `f(T) phi(0)`;
* **A06** (FTC part 2) is *not* used by (L). It is used later in the clock, to turn the integrated
  identity back into `t = int r`, but not by this statement;
* **A04** (continuity of the data) is used, as part of M2;
* **A10** (chain rule for a composition) and **A11** (mean value theorem) are used, in Steps 3
  and 2.

So the correct dependency set is `{A04, A05, A10, A11}`. All four are themselves open for the
same missing grammar. Adding M1 to M3 without them would leave (L) uncheckable.

## 7. Sources and joins

**Sources read.** `chemlean/docs/specs/language.md` (the whole "Vocabulary" and "Error bounds"
sections) and `src/chemlean/certificates.py` (the atom reader, `_STEPS`, the `_check` dispatch)
and `src/chemlean/prover.py` (`Unknown`, `change`, `_rates`, `show`, `given`), at chemlean commit
`4146822e2549f0246450a944471415f184ac6971`: **read**. The source proof
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) section 8 and
section 12: **read**. No paper was read and nothing rests on one. No float run is used.

**Joins made by reading** (no program checks them):

* **R0.** The running chemlean is that commit, and its surfaces are the ones the program inspects.
  The program checks the running module, not the text of `certificates.md`.
* **R1.** `_STEPS`, `_MOTIONS` and the nine rule names are the language's *whole* proof and
  statement surface. The program checks equality with the documented finite lists; that those
  lists are complete is the read.
* **R2.** The paper proof of section 2, and the claim that it is the content M3 must carry. This
  is the one part of the leaf that is mathematics outside any program, and it is labelled as such.

## 8. Checks run

`uv run chemlean three_bodies/leaves/h5-mech-k7-a07.chem.py`: `ok (8 theorems)`. `--sorries`: the
same line, lists nothing. `uv run ruff check` and `uv run ruff format --check` on the two owned
files: pass. The whole-repo `ruff check .` and `ruff format --check .` report no fault in either
of this leaf's files; the many faults they do report are in other leaves that other agents are
editing in this shared worktree, which this leaf does not touch. `uv run chemlean --sorries
three_bodies/general_theorem.chem.py` says `not finished (10 theorems; resting 1 on sorry, 9 on
assumptions)` and names `what_is_left_is_open` at line 328; that is the pre-existing open
obligation, and it is unchanged here. The full `uv run pytest` was started but did not finish in
the time available under heavy load from other agents' jobs; it is not reported as a pass.

## 9. What this closes, and what stays open

* **Not closed:** K7-A07. The statement (L) is not expressible, so it is not proved. The parent's
  Leibniz `sorry` stays open.
* **Reported precisely:** certificates M1 (integral term former), M2 (function and `C^1`
  certificates for `phi`), M3 (the Leibniz rule in prover and checker), M4 (FTC-1, MVT, two-variable
  chain rule, continuity). A chemlean pull request adding these closes the row; no change to this
  leaf's argument is needed.
* **No weakening:** no special case is claimed as the obligation, no axiom is added, and the
  circular `change` route is identified rather than used.
