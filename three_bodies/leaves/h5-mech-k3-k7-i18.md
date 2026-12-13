# h5-mech-k3-k7-i18: the turn integral `int_0^{2 pi} |sin(2 tau - a)| = 4` needs a definite-integral certificate

Serves **k7-clock**, ledger row **K7-I18**. This is the turn integral **J3** of
[h4-k7-clock-binet-timing.md](h4-k7-clock-binet-timing.md), named there
`sorry_turn_integral_abs_cos` and used by `(N1)`/`(N2)` in section 6 of that leaf. The old
gap was the whole row; the proposed route was NONE.

**Status: open (tool boundary).** The obligation is not proved here, and it cannot be stated
in chemlean's proof fragment. This leaf does not reduce the claim and does not state a
weaker version. It states the obligation exactly, gives the classical proof so a reader can
see the identity is true, shows why no existing construct reaches it, and names the
certificate that would be needed. That certificate does not exist, so the row stays open.
[h5-mech-k3-k7-i18.chem.py](h5-mech-k3-k7-i18.chem.py) runs with one `sorry`, and
`--sorries` lists it.

## 1. The obligation, exactly

For every real `a`,

    int_0^{2 pi} |sin(2 tau - a)| d tau = 4.                                   (K7-I18)

The integration variable is `tau`; `a` is a fixed real phase. The integrand is the absolute
value of a wave of the bound variable `tau`, and the value is the exact integer `4`,
independent of `a`.

## 2. The classical proof, stated by hand

Write `f(tau) = |sin(2 tau - a)|`. The substitution `u = 2 tau - a` has `d tau = du / 2`
and sends `tau = 0, 2 pi` to `u = -a, 4 pi - a`. Therefore

    int_0^{2 pi} |sin(2 tau - a)| d tau = (1/2) int_{-a}^{4 pi - a} |sin u| du.

The function `|sin u|` has period `pi`. An interval of length `4 pi` holds exactly four
periods, so

    int_{-a}^{4 pi - a} |sin u| du = 4 int_0^{pi} |sin u| du.

On `[0, pi]`, `sin u >= 0`, so `int_0^{pi} |sin u| du = int_0^{pi} sin u du = [-cos u]_0^{pi}
= 2`. Hence the last display is `4 * 2 = 8`, and the desired integral is `8 / 2 = 4`.

Equivalently, `|sin(2 tau - a)|` has period `pi / 2` in `tau`; the interval `[0, 2 pi]` holds
four of them, and each has integral `(1/2) * 2 = 1`.

This is a correct hand proof of a true identity. It is **not** a chemlean proof: every step
in it (the substitution, the periodic shift, the antiderivative of `sin`, and the exact
ridge value `2`) is outside the proof fragment, as sections 3 and 4 show.

## 3. What chemlean can say

The proof fragment is the editable chemlean checkout named in `pyproject.toml`: the language
spec `docs/specs/language.md` and the certificate checker `src/chemlean/certificates.py`. It
has:

* atoms of exactly three kinds: `unknown`, `root`, `inverse` (`_read_atoms` refuses any other
  kind, with "nothing is known of atoms of the kind integral");
* formulas that are exact polynomials in finitely many atoms;
* claims that compare such a polynomial with zero (`>`, `>=`, `==`, `!=`);
* 12 steps (`_STEPS`) and 5 motions (`_MOTIONS`), none of them an integral rule;
* `change(formula, rates)`, the exact chain rule along declared rates, which maps a polynomial
  in atoms to a polynomial in atoms and never forms a function or an integral;
* `sin`, `cos`, `pi` as inexact quantities carrying error balls, and `sin`/`cos` of an
  `unknown` refused outright by `functions.py` `_plain` ("not an exact number or quantity");
* `abs` of a nonnegative formula, which is the exact root atom `sqrt(formula^2)`.

The companion program machine-witnesses each of these boundaries. It is careful about the
last one: `abs` of a formula does exist, so the obstacle is **not** `abs`. The obstacle is
that the wave inside `abs` cannot be formed at a bound variable, and that no integral term
former exists to put around it.

It also checks the exact algebraic skeleton of the substitution and periodicity, without
claiming the integral rules themselves: `u = 2 tau - a` has chain-rule slope `2 > 0` and
absolute Jacobian `2`; the interval holds four periods (`(4 P) / P = 4` for a positive
period `P`); and four periods of value `1` give `(1/2) * 4 * 2 = 4`. These are exact
rational identities. They are the arithmetic around the missing certificate, not a proof of
K7-I18.

## 4. Why no existing construct reaches it

All routes below were tried and rejected.

1. **Declare `F` as an unknown with rate `|sin(2 tau - a)|`.** `change(F, [(F, h)]) == h`
   returns only the declared rate. Whether that rate is `F'` is the obligation itself, and
   declaring it is the antiderivative step the proof needs. Using it as a rate assumes the
   conclusion: a lax step, forbidden by the repository rules.
2. **Use the library `integral`.** `src/lib/foundations/calculus.chem.py` has
   `integral(f, start, end)`, which sums a Taylor series of a Python callable piece by piece
   and returns a quantity with an error bound; `fundamental_theorem` then checks it with
   `agrees`. That is a numerical bound check, not an exact identity. It cannot quantify over
   every real `a`, cannot form a function of `tau`, gives no substitution or periodicity
   rule, and `agrees` is strictly weaker than equality. A run of it is a guess, not a proof.
3. **Use the `Series`/Taylor layer.** `src/lib/foundations/calculus.chem.py` defines a
   `Series` type with `variables`, `sine`, `cosine`, `derivative`, `integral`, and
   `fundamental_theorem`. It cannot state the obligation either. A series is a truncated
   expansion around a numeric centre, not an exact wave of a bound variable, so the integrand
   still cannot be formed as an exact function of `tau`; `integral(f, start, end)` takes
   numeric limits and returns a quantity with an error bound, checked with `agrees`, which is
   strictly weaker than an exact identity; and the layer cannot quantify over every real `a`.
   A run of it is a guess, not a proof.
4. **Prove finitely many values of `a`.** Checking `a = 0`, `a = 1`, ... proves nothing about
   "for every real `a`", and even one value needs the integral and the wave-of-a-variable, so
   the special cases are not reachable either. Passing a finite set as K7-I18 would bend the
   claim.
5. **Mark it `sorry` and continue.** That is what this leaf does. A `sorry` is not a proof; it
   names the missing step. This is the honest result for the current fragment.
6. **Add the rule to chemlean.** This is the only repair. It is a chemlean pull request, since
   `CLAUDE.md` forbids making the checker laxer. Its shape is below.

## 5. The precise missing certificate

The ledger's "NONE" means there is no route in the present fragment. The smallest missing
rule is a **definite-integral certificate with a linear substitution and a periodicity
rule**. Concretely, five pieces are needed, and the first two are needed before the
obligation can even be *written*.

### 5.1 A definite-integral term former and atom kind

Add a term `I(a, b, f)` denoting `int_a^b f`, with:

* a bound integration variable and an integrand term in it (a function sort), so that `tau`
  ranges over the interval while `a` stays a parameter;
* a new atom kind `integral` in `_read_atoms` and `_atom`, with the usual semantics;
* no term former exists today, so the statement has no formula at all. `integral` is an
  undefined name on the surface, and the reader refuses an `integral` atom.

### 5.2 An exact integrand layer: a wave of a bound variable, and `abs`

`sin` and `cos` of an `unknown` are refused, and waves of numbers are inexact. So the term
form of 5.1 must come with an exact `sin`/`cos` at a bound symbolic angle. `abs` of a formula
already exists as the root atom `sqrt(f^2)`, so no new `abs` gap remains once the wave is a
term; the program checks both facts.

### 5.3 FTC parts 1 and 2

To evaluate the base integral one needs `d/dx int_a^x f = f(x)` and
`int_a^b F' = F(b) - F(a)`. These are ledger rows **K7-A05** and **K7-A06**, themselves open
blockers in the fragment. They must land first.

### 5.4 A linear substitution rule

For the linear map `u = 2 tau - a` (`du = 2 d tau`, increasing, so the absolute value is not
needed on the Jacobian):

    I(alpha, beta, tau |-> g(2 tau - a)) = (1/2) I(2 alpha - a, 2 beta - a, u |-> g(u)).

The ledger names this K7-I12 ("no change-of-variable construct"). It needs a soundness proof:
the Riemann sums along the affine reparametrisation agree, with the factor `1/2`.

### 5.5 A periodicity/translation rule and the ridge value

For `f` with period `P`, `I(c, c + P, f) = I(0, P, f)`. Applied with `P = pi` to `|sin u|`
(or with `P = pi / 2` to the `tau` form), it turns the integral over an interval of length
`4 pi` into four copies of `int_0^{pi} |sin u| du`. Then FTC-2 with the sign-split
antiderivative `-cos u` on `[0, pi]` gives `int_0^{pi} |sin u| du = 2`, and the arithmetic
`4 * 2 / 2 = 4` is exact. The ledger names this K7-I13 ("substitution plus periodicity").
Soundness rests on the periodic-shift count and the exact ridge evaluation.

### 5.6 What a certificate must carry

The touched parts would be `certificates.py` (reader, writer, `_change`, `_STEPS`, and a
`_check_integral` rule), the specs `docs/specs/language.md` and `docs/specs/certificates.md`,
the tests, and an ADR. It cannot be an axiom: each rule needs its soundness argument, its part
in `certificates.py`, and its tests. Until that lands, no chemlean program can state K7-I18,
so `--sorries` can never clear it and `--no-sorry` can never either.

## 6. What is open

Everything. The row is open at the tool boundary:

* the statement `int_0^{2 pi} |sin(2 tau - a)| d tau = 4` has no formula in the fragment;
* the substitution `u = 2 tau - a`, the periodicity shift, the base ridge value `2`, and the
  exact final `4` all rest on certificates 5.1-5.5; none exists;
* the dependencies the ledger names for this row (`K7-A05`, `K7-A06`, `K7-A15`) are themselves
  open blockers, and the program checks that the step grammar contains no integral rule.

No part of the claim is weakened, no case is dropped, and no hand join is hidden: the
program's `sorry` stands for the whole obligation. The checked facts are about the tool, not
about the integral.

**Joins made by reading: none about three bodies.** The claim that the language has no
integral term former, no wave of a variable and no integral step is read from
`certificates.py` and `language.md` and machine-witnessed by this leaf's program. The identity
`int_0^{2 pi} |sin(2 tau - a)| d tau = 4` is proved by hand in section 2, not by any program.
No paper was read and nothing rests on one. No float is used.

## 7. Checks run

In `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h5-mech-k3-k7-i18.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-i18.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k3-k7-i18.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-i18.chem.py
```

`chemlean`: `not finished (15 theorems; resting 1 on sorry)`, exit 0. `--sorries`: the same
line, naming `sorry_turn_integral_abs_cos` and its statement. `ruff` and format: pass.
