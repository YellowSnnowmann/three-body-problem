# h5-mech-k7-a05: FTC part 1 needs an integral term former

Serves **k7-clock**, ledger row **K7-A05**. This is the FTC part 1 row that
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) section 12
names `sorry_fundamental_theorem_of_calculus`. The old gap was the whole row; the proposed route
was NONE.

**Status: open (tool boundary).** The obligation is not proved here, and it cannot be stated in
chemlean's proof fragment. This leaf does not reduce the claim and does not state a weaker
version. It states the obligation exactly, shows why no existing construct reaches it, and names
the certificate that would be needed. That certificate does not exist, so the row stays open.
`h5-mech-k7-a05.chem.py` runs with one `sorry`, and `--sorries` lists it. The claims the program
does not check are the joins by reading, declared in section 5.

## 1. The obligation, exactly

Let `I` be an interval of real numbers, let `h : I -> R` be continuous on `I`, and let `a` be in
`I`. Define

    H(x) = int_a^x h(t) dt,    x in I.

Then `H` is `C^1` on `I`, and `H'(x) = h(x)` for every `x` in `I`.

This is FTC part 1 for a one-variable real function. Its proof needs the integral, continuity, and
the mean value theorem or the sup/inf estimate. It says nothing about three bodies.

## 2. What chemlean can say

The proof fragment is the editable chemlean checkout named in `pyproject.toml`: the language spec
`docs/specs/language.md` and the certificate checker `src/chemlean/certificates.py`. It has:

* atoms of exactly three kinds: `unknown`, `root`, `inverse` (`certificates.py` `_read_atoms`
  refuses any other kind);
* formulas that are exact polynomials in finitely many atoms;
* claims that compare such a polynomial with zero (`>`, `>=`, `==`, `!=`);
* 12 steps (`_STEPS`) and 9 rules (the `_check` dispatch).

`change(formula, rates)` is the exact chain rule along rates that the program declares. It maps a
polynomial in atoms to a polynomial in atoms. It never forms a function and never forms an
integral. No name on the surface denotes an integral. `sin` and `cos` of an unknown are refused,
so even a symbolic integrand cannot be written. The program beside this leaf witnesses the
integral part: no integral name, an integral atom refused by the reader, and `change` echoing a
declared rate. It also witnesses the other two missing pieces at the surface and the atom reader:
no name offers a function, an interval or a continuity predicate, and such atom kinds are refused.
That these are the fragment's only constructs is a join by reading, declared in section 5.

## 3. Why no existing construct reaches it

All routes below were tried and rejected.

1. **Declare `H` as an unknown with rate `h`.** `change(H, [(H, h)]) == h` is true, but it only
   returns the rate that was declared. Whether that rate is `H'` is the obligation itself. Using
   it as a rate assumes FTC part 1: that is a lax step, and it is forbidden.
2. **Use the library `integral`.** `src/lib/foundations/calculus.chem.py` has
   `integral(f, start, end)`, which sums a Taylor series of a Python callable and returns a number
   carrying an error bound; `fundamental_theorem` then checks it with `agrees`. That is a
   numerical bound check, not an exact identity. It cannot form `H` as a function, gives no
   derivative, and says nothing about an arbitrary continuous `h`. A float run is a guess, not a
   proof.
3. **Prove it for polynomials only.** A polynomial integral atom plus `change` could check the FTC
   instance for polynomial integrands. That is sound but strictly weaker than the obligation: a
   continuous `h` need not be a polynomial. Passing it as A05 would bend the claim.
4. **Mark it `sorry` and continue.** That is what this leaf does. A `sorry` is not a proof; it
   names the missing step. This is the honest result.
5. **Add the rule to chemlean.** This is the only repair. It is a chemlean pull request, since
   CLAUDE.md forbids making the checker laxer. Its shape is below.

## 4. The precise missing certificate

The ledger's "term former `int_a^b f` plus FTC part 1" is necessary but not sufficient for the
exact statement. Two pieces are missing.

### 4.1 A function sort with continuity, and intervals

The statement quantifies over an arbitrary continuous `h : I -> R`, and needs the predicates
"`h` is continuous on `I`" and "`a` is in `I`". The certificate language has no function type, no
set or interval type, and no predicate over a function; `given` takes only polynomial comparisons
among its atoms (unknowns, roots and inverses). A certificate for the exact statement must add:

* a function term of one variable, either an arbitrary sort with a continuity predicate, or an
  explicit polynomial/finite-series fragment;
* a sort for intervals and the membership `a in I`.

If only a polynomial/finite-series fragment is added, the result is FTC part 1 for that fragment,
not for every continuous `h`. That theorem is sound but is not this row.

### 4.2 The term former and the FTC rule

For a function term `f` and points `a <= b`:

* a new atom kind `integral`, written `I(a, b, f)`, read by `_read_atoms`, written by `_atom`,
  with the semantics of the definite integral;
* an FTC-1 rule for `f` in the fragment: `H(x) = I(a, x, f)` is `C^1` on the interval and
  `d/dx H(x) = f(x)`. In the certificate encoding this is a `change` rate for the integral atom
  equal to the integrand, plus a certified step. Soundness: the difference quotient of
  `int_a^x f` is the average of `f` near `x`, which tends to `f(x)` by continuity;
* an evaluation rule (FTC part 2), `I(a, b, f) = F(b) - F(a)` when `f = F'` for a term `F` in
  the fragment;
* for the arbitrary-continuous version, the FTC-1 rule schema with side conditions
  `continuous(f, I)` and `a in I`, deriving `C^1` and `H' = f`. This needs the function sort of
  4.1. It cannot be an axiom: it needs a soundness proof, its part in `certificates.py`, its
  tests, and an ADR.

The touched parts would be `certificates.py` (reader, writer, `_change`, `_STEPS`), the specs
`docs/specs/language.md` and `docs/specs/certificates.md`, the tests, and an ADR. Until that
lands, no chemlean program can state A05, so `--sorries` can never clear it and `--no-sorry` can
never either.

## 5. What is open, and what is joined by reading

Everything. The row is open at the tool boundary. No part of the claim is proved, no case is
dropped, and no hand join is hidden: the program's `sorry` stands for the whole obligation.

The machine-witnessed facts are about the tool, not about FTC part 1. They are the atom kinds the
reader is handed, the surface names, and the chain rule. The remaining claims rest on a read of
the checker and the language spec, so they are listed here rather than implied.

**Joins made by reading** (no program checks these).

* **R1. The fragment is exactly these constructs.** Atoms are exactly `unknown`, `root` and
  `inverse`; formulas are exact polynomials in them; claims compare such a polynomial with zero,
  in `>`, `>=`, `==`, `!=`; there are 12 steps and 9 rules. The program witnesses the reader
  accepting `unknown` and `root` and refusing `integral`, `function`, `interval` and `continuous`
  atoms. That there are no other kinds, forms, steps or rules is read from
  `src/chemlean/certificates.py` (`_read_atoms`, `_polynomial`, `_STEPS`, `_check`) and
  `docs/specs/language.md`.
* **R2. The exact statement cannot be encoded.** There is no function sort, no set or interval
  sort, no continuity predicate, and no quantification over functions, so `continuous(h, I)` and
  `a in I` cannot be written. The program witnesses that no surface name offers any of these and
  that the reader refuses such atom kinds; that no other construct in the fragment supplies them
  is read from the same two files.
* **R3. The library integral is numerical.** `src/lib/foundations/calculus.chem.py`'s `integral`
  sums a Taylor series of a Python callable and returns an error-bounded number checked by
  `agrees`. It cannot form `H` as a function, gives no derivative, and proves no exact identity.
  Read, and not used as proof.
* **R4. Sources and floats.** No paper was read and nothing rests on one. No float is used in
  either file.

## 6. Checks run

In `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-a05.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-a05.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k7-a05.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k7-a05.chem.py
```

`chemlean`: `not finished (6 theorems; resting 1 on sorry)`. `--sorries`: the same line, listing
`ftc_part_1_is_the_open_obligation` and its statement. `ruff` and format: pass.
