# h5-mech-k7-a06: FTC part 2 and finite additivity (left open, certificate named)

Serves core **k7-clock**, ledger row **K7-A06**. Dependency: **K7-A05** (FTC part 1), which is
the same missing certificate.

**Status: stuck. The obligation is left open.** `strict_closed = false`. chemlean cannot state
this obligation, so this leaf does not prove it and does not weaken it. It names the exact
missing certificate, shows with exact checks that no existing construct reaches the statement,
and records the two encoded forms that are vacuous. No axiom is added and no claim is bent. The
program carries one `sorry`, standing for the whole obligation, so `--sorries` on this file
reports it; as with K7-A05, the gap is machine-visible, not only prose.

Joins made by reading, which no program here checks:

* **R0 (the tool identification).** The term and rule grammars are those of the running
  `chemlean` checkout at commit `4146822`, reached through `pyproject.toml` as
  `/home/ubuntu/work/chemlean`. The program checks identity with the running module, not with
  its documentation.
* **R1 (semantics).** Each `unknown` denotes one real number; a formula denotes the polynomial
  in those numbers; a claim is a comparison to zero.
* **R2 (the obligation text).** The FTC-2 statement and the `C^1([a,b])` hypothesis are read from
  the ledger row K7-A06, the task, and the `sorry_fundamental_theorem_of_calculus` that
  `h4-k7-clock-direct-sundman-oscillator.md` section 12 names. The additivity statement is read
  from the task; section 8 (turn iv) of the same file uses it (`int_0^tau k <= int_0^{2 pi} k`
  by additivity). The ledger row itself states only FTC-2, not additivity. The program does not
  restate any of this as a formula, because it cannot.
* **R3 (the closed surface).** That no sixth wave, integral or function name exists is read from
  `chemlean.__all__` and the vocabulary of `docs/specs/language.md`; the program checks the
  relevant names are absent, not that the list is exhaustive.

## 1. The obligation, exactly

For \(F\in C^1([a,b])\), scalar or vector-valued componentwise,

* **(FTC-2)** \(\int_a^b F'(t)\,dt = F(b) - F(a)\);
* **(add)** for \(a<b<c\), \(\int_a^b g + \int_b^c g = \int_a^c g\) for an integrable \(g\).

For a vector \(F=(F^1,\dots,F^n)\), both statements are applied to each component; the vector
identity then holds componentwise, with no extra analytic input. This is the exact claim. It is
not reduced to a weaker one, and no bound or case is dropped.

K7-A06 needs **K7-A05** (FTC part 1): the additivity and FTC-2 rules are the two halves of the
same definite-integral certificate, so A05 and A06 stand or fall together. A05 is also marked
`BLOCKER` in `K7-MICRO-LEDGER.md`.

## 2. What the prover's language can hold

The prover is a checker for exact polynomial (and square-root) comparisons in finitely many
real unknowns. Its whole surface, at the pinned checkout, is:

* **Atoms** (`certificates.py:134 _read_atoms`): `unknown` (one real, optionally bounded),
  `root` of a polynomial, and `inverse` of a polynomial. Any other kind is refused:
  `nothing is known of atoms of the kind <kind>`.
* **Formulas:** polynomials in finitely many atoms. There is no function, set, solution or proof
  type. `Unknown.as_quantity` returns `None`: an unknown is one number.
* **Claims:** `>`, `>=`, `==`, `!=` of a formula to zero.
* **Steps** (`certificates.py:514 _STEPS`): exactly `given, moving, above, exists, sum, absurd,
  equal, nonzero, factors, square, use, kept`.
* **Motions** (`certificates.py:44 _MOTIONS`): exactly `lasts, happens, settles, joined,
  reaches`.
* **Rules** (`certificates.py:704 _check`): nine, namely `numbers, cases, each_n, lasts,
  happens, settles, repeats, joined, reaches`.
* **Derivative** (`certificates.py:196 _change`, `prover.py:1891 change`): the chain rule along
  **declared** rates for a polynomial formula. For a root \(r\) of \(p\) it returns
  \(r'=p'/(2r)\); for an inverse \(i=1/D\) it returns \(i'=-i^2D'\); otherwise the rate is the
  one supplied. It never differentiates an arbitrary function and never inverts a derivative.

There is no term former that takes an integrand and endpoints and yields a number. There is no
name `integral`, `derivative` or `antiderivative` in `chemlean.__all__`, the checker's surface;
calling one there is a `NameError`. An integral atom kind is refused by the atom reader. A
conclusion about an integral has no step and no rule that can derive it.

The library module `src/lib/foundations/calculus.chem.py` does define `derivative(f, *by)` and
`integral(f, start, end)`. They are not a counterexample to the boundary: `derivative` consumes
and returns a truncated `Series` around a point, and `integral` sums Taylor pieces and adds a
remainder times an unknown sign, returning an error-bounded `Quantity`; its `fundamental_theorem`
then compares with `agrees`, which only says that no difference was found. Section 5 lists the
program checks that witness this. A bounded quadrature over a smooth Python callable is not an
exact identity, supplies no `F'` term and no arbitrary `C^1` function.

## 3. Why each existing construct fails to reach the obligation

* **`exact`, `assert`, `@theorem`, `unknown`+`given`+`show`.** These check exact arithmetic and
  polynomial identities. They can hold the *symbol* `I` for an integral as an unknown, but the
  equality \(I=F(b)-F(a)\) is then a hypothesis, not a consequence. Section 5 witnesses this.
* **`change(formula, rates)`.** This is a forward derivative with rates supplied by hand.
  `change(x**2, [(x, v)]) == 2 x v` is a real, exact check. It cannot produce
  \(\int_a^b F'\): there is no inverse operation, and applying `change` to `F'` returns a second
  derivative, not an integral.
* **`lasts`, `gronwall`, `happens`, `settles`, `joined`, `reaches`.** These propagate a declared
  rate: from `r <= M` and a start value they bound the motion. `gronwall` is the integral form
  of the mean-value inequality *assuming* the rate bound; it does not construct the integral of
  an exhibited derivative. None of them has a term for \(\int_a^b F'\).
* **`sin`, `cos`, `pi`, `phase`, `turn`.** Irrelevant to the equality but useful as contrast:
  a wave of a variable is refused and a wave of a number is inexact, so the prover's exact
  fragment has no analytic function of a variable at all.
* **Treating the definite integral as an `unknown`.** The one route left in the exact fragment.
  It proves nothing, because the obligation becomes the `given`. Section 5 shows both halves.
* **The library calculus (`src/lib/foundations/calculus.chem.py`).** This module does define
  `derivative`, `integral` and `fundamental_theorem`, so it must be checked against the
  obligation rather than passed over. `derivative` consumes and returns a truncated `Series`
  around a point, so it needs the Taylor coefficients of a smooth Python callable.
  `integral(f, start, end)` is a piecewise Taylor quadrature with a remainder times an unknown
  sign; it returns an error-bounded `Quantity`. `fundamental_theorem` compares that quadrature
  with `f(end) - f(start)` using `agrees`, which only says no difference was found. None of the
  three forms `F'` as a term, takes an arbitrary `C^1` `F`, or yields an exact identity; a float
  run would be a guess in any case. Section 5 checks each of these facts exactly.

No construct reaches the statement, the library's quadrature included. The gap is a tool
boundary, not a missing case of the mathematics: FTC-2 and finite additivity are true, standard,
and not in question.

## 4. The precise missing certificate

What a chemlean pull request would have to add, stated as the smallest certificate that makes
A06 derivable (and, with A05, the same family closes the integral rows of the ledger):

1. **An integral term former.** For a scalar or vector integrand \(g\) and endpoints \(a\le b\),
   a term \(\int_a^b g\), componentwise for vectors, with orientation
   \(\int_b^a g = -\int_a^b g\). This is the object the language lacks: a new atom/formula kind
   that the atom reader, the formula builder and the printer all accept.
2. **FTC part 1 (A05).** For continuous \(h\) on \([a,b]\), `H(x) = int_a^x h` is \(C^1\) with
   \(H'=h\). This is the certificate half that supplies the integrand's antiderivative; A06
   depends on it. It may be supplied either as a rule or as the pair of a term former and the
   statement `change(H) == h`.
3. **FTC part 2.** For \(C^1\) \(F\), \(\int_a^b F' = F(b)-F(a)\). The certificate must carry
   the \(C^1\) hypothesis and the exhibited derivative \(F'\); scalar first, then componentwise.
4. **Finite additivity.** For \(a<b<c\), \(\int_a^b g+\int_b^c g=\int_a^c g\). With the
   orientation of item 1 this also gives the signed form for any ordering of \(a,b,c\).
5. **The function/derivative type the rules quantify over.** Items 2–4 take a function \(F\),
   its derivative \(F'\), and a regularity hypothesis \(C^1([a,b])\). The present language has
   no function type (boundary **B-U** of `h4-k7-clock-no-integral-rule.md`), so these cannot be
   arguments. A minimal certificate needs at least a name for an exhibited \(C^1\) function and
   its derivative, even if full uniform quantification is not added.

Items 1–4 are the definite-integral certificate named in `K7-MICRO-LEDGER.md`; item 5 is the
type that lets that certificate be stated. Adding them is a change to `chemlean`, not to this
leaf: under this repo's rules it belongs in `certificates.py` with its tests and an ADR, as a
pull request. A rule that merely let a `given` discharge the equality would be adding an axiom
and is not acceptable.

## 5. The program's witnesses (one named `sorry`, the rest exact)

* `ftc_two_and_additivity_are_the_open_obligation` — the one `sorry`, and it stands for the
  whole obligation: FTC-2 for `C^1` `F` componentwise, plus finite additivity. It is not a case
  or a reduction. `--sorries` lists it.
* `the_vocabulary_has_no_integral_or_arbitrary_derivative` — no integral or derivative name on
  the checker's surface, `chemlean.__all__`.
* `an_integral_term_is_a_name_error_not_a_formula` — `integral(x, 0, 1)` raises `NameError`.
* `the_atom_reader_refuses_an_integral_atom` — the atom reader refuses kind `integral`.
* `the_step_and_motion_sets_are_closed_and_contain_no_integration` — the twelve steps and five
  motions are exactly the documented ones and contain no integration step.
* `the_library_derivative_acts_on_a_truncated_series` — the library `derivative` consumes and
  returns a `Series`; it needs the Taylor coefficients of a smooth callable.
* `the_library_integral_is_a_bounded_quadrature` — the library `integral` returns a `Quantity`
  with a nonzero error and only `agrees` with `log 2`.
* `the_library_fundamental_theorem_is_agreement_within_error` — the library FTC check returns an
  `agrees` test, not an equality.
* `agrees_permits_an_inexact_value` — a quantity with error 1/100 agrees with 1, so `agrees` is
  weaker than `==`.
* `change_is_the_chain_rule_along_declared_rates` — `change(x**2, [(x, v)]) == 2 x v`.
* `a_C1_function_and_its_endpoints_are_not_values_of_the_language` — an unknown is one number.
* `no_function_or_proof_type_is_named` — no function, set or proof name on the surface.
* `assuming_ftc_two_is_vacuous` — giving \(I=F(b)-F(a)\) and showing it back proves nothing.
* `assuming_additivity_is_vacuous` — giving \(I_{ac}=I_{ab}+I_{bc}\) and showing it back
  proves nothing.
* `the_two_equalities_are_not_identities_of_independent_reals` — independent reals violate both,
  so neither is derivable from the ring laws alone.

The two `assuming_...` theorems rest on their hypotheses, by construction, and the two library
`agrees` checks rest on agreement; the run line reports both kinds. They are labelled vacuous or
bounded and are not offered as a proof of A06. Every other theorem rests on nothing but its own
numbers.

## 6. Sources and their status

* **Read in full:** `chemlean/docs/specs/language.md`; `src/chemlean/certificates.py`
  (`_read_atoms`, `_change`, `_STEPS`, `_MOTIONS`, `_check`); `src/chemlean/prover.py`
  (`change`, `Unknown.as_quantity`); `src/chemlean/units.py` (`Quantity`, `agrees`);
  `src/chemlean/__init__.py` (`__all__`); `src/lib/foundations/calculus.chem.py` (header,
  `Series`, `derivative`, `integral`, `fundamental_theorem`), to check the library route and to
  confirm it is quadrature with a bound, not an exact identity.
* **Read:** [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) (the three-boundary
  impossibility, boundaries B-I and B-U used here); [K7-MICRO-LEDGER](K7-MICRO-LEDGER.md) row
  K7-A06 and the smallest-missing-certificates list; [h4-k7-clock-calculus-base-one-place]
  (h4-k7-clock-calculus-base-one-place.md) item B2, which states FTC-1, FTC-2 and additivity as
  one base item; [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md)
  section 12, the `sorry_fundamental_theorem_of_calculus` this row replaces.
* **Not read:** any outside textbook or paper. Nothing rests on one. No float is used.

## 7. Checks run

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-a06.chem.py
    -> not finished (15 theorems; resting 2 on agreement, 1 on sorry, 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-a06.chem.py
    -> the same line, then theorem 'ftc_two_and_additivity_are_the_open_obligation'
       and its whole statement
uv run ruff check three_bodies/leaves/h5-mech-k7-a06.chem.py            -> pass
uv run ruff format --check three_bodies/leaves/h5-mech-k7-a06.chem.py   -> pass
```

The one `sorry` is the whole obligation. The two assumption-resting theorems are the section-5
vacuity witnesses; their `given` is the obligation, stated openly. The two agreement-resting
theorems are the library `agrees` checks, which are bounded, not exact. Every other theorem rests
on nothing but its own numbers.

## 8. What is open, and what would close it

* **Open:** K7-A06 itself. The obligation is not proved here, because it cannot be stated in
  chemlean. This is not a missing mathematical step; the mathematics is standard and is not in
  doubt. The program's one `sorry` records the whole obligation, so a parent's `--sorries`
  sees that this row is open.
* **Blocked by:** the same definite-integral certificate as K7-A05 (section 4). A05 and A06
  close together or not at all.
* **What closes it:** a chemlean PR adding the integral term former, FTC-1/FTC-2, finite
  additivity, and the minimal \(C^1\)-function/derivative type they quantify over, with its
  tests and ADR, per the repo's rule for a new proof rule. Then A06 can be stated and checked,
  scalar first and componentwise for vectors.
