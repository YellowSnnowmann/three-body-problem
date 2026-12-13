# h5-mech-k3-k7-i06: the turn integral `int_0^{2 pi} (1 - e cos t) dt = 2 pi`

Program: [h5-mech-k3-k7-i06.chem.py](h5-mech-k3-k7-i06.chem.py).

Source obligation: row **K7-I06** of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), the named sorry
`sorry_integral_of_u_over_a_turn` at [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py)
line 236. It is also J3 of [h4-k7-clock-binet-timing.md](h4-k7-clock-binet-timing.md), where
`int_0^{2 pi}(1 - cos) = 2 pi` is listed as a named sorry. The parent needs it as the return-time
base of the boundary term `f(L) = L - e0 sin L` at `L = 2 pi`.

## The claim

For every real `e`,

    int_0^{2 pi} (1 - e cos t) dt = 2 pi,

with antiderivative `F(t) = t - e sin t` and the endpoint values `sin(0) = sin(2 pi) = 0`.

## Status: the mathematics is complete; chemlean cannot state it

The proof below is complete and elementary. There is no mathematical gap. But the equality
cannot be written in chemlean's certificate language, so it cannot be proved there. The program
checks the two exact pieces of the proof that the language can carry, then machine-witnesses the
three independent reasons the integral itself cannot be formed. The obligation stays **open** at
this tool boundary, and the parent's named sorry stays in place. This is not a reduction: nothing
here says the claim is true in chemlean, and nothing replaces the obligation with a weaker one.

## The complete elementary proof

Let `F(t) = t - e sin t`. Then `F` is continuously differentiable on `[0, 2 pi]`, with

    F'(t) = 1 - e cos t.

This is the derivative of `t` plus `(-e)` times the derivative of `sin t`. The fundamental
theorem of calculus, part 2, says that if `F` is `C^1` on `[a, b]`, then
`int_a^b F'(t) dt = F(b) - F(a)`. Taking `a = 0`, `b = 2 pi`, and `F' = 1 - e cos t`,

    int_0^{2 pi} (1 - e cos t) dt = F(2 pi) - F(0).

Now `sin(0) = 0` and `sin(2 pi) = 0`, so

    F(2 pi) = 2 pi - e * 0 = 2 pi,     F(0) = 0 - e * 0 = 0,

and therefore `F(2 pi) - F(0) = 2 pi`. Together with the previous line this is the claim. It
holds for every real `e`, with no case split and no bound on `e`. That is the whole obligation.

## What the program checks, exactly

Three `@theorem`s carry the parts of this proof that are formulas in the language.

1. `derivative_of_t_minus_e_sin`. It runs

       change(t - e*st, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 1 - e*ct

   inside `given(ct*ct + st*st == 1)`. `change` is the prover's exact chain rule over the
   unknowns: the sum of the partials times the declared rates. The result is the rational
   identity `1 - e ct`. Declaring `dst = ct` is the read statement that `st` is `sin t`; the
   program consumes that rate, it does not derive it.

2. `boundary_terms_vanish_at_zero_sines`. Inside `given(sta == 0, stb == 0)` it runs

       show((tb - e*stb) - (ta - e*sta) == tb - ta)

   This is the integral-free boundary arithmetic of FTC part 2: once the two endpoint sines are
   zero, `F(b) - F(a) = b - a`. With `a = 0`, `b = 2 pi` it gives `F(2 pi) - F(0) = 2 pi`, and
   `F(0) = 0`. The integral symbol is not part of the statement; this is the exact subtraction
   that FTC part 2 would leave.

3. `full_and_zero_turn_amplitudes_have_zero_imaginary_part`. It checks
   `turn(0).im == 0` and `turn(1).im == 0`, exactly, with no error bound. A `turn` is the exact
   complex point at a rational share of a whole turn, so these are exact algebraic values. The
   join that reads their imaginary parts as the real numbers `sin 0` and `sin 2 pi` is stated
   under joins below. It is what supplies the two endpoint zeros exactly, without a float.

The other six theorems witness the tool boundary. They are Python-level facts about the running
prover, the same kind of check as [h4-k7-clock-no-integral-rule.chem.py](h4-k7-clock-no-integral-rule.chem.py);
they are not theorems of chemlean's rule set, and none of them is evidence for a three-body
claim. They check: no attribute of the chemlean module, exported or internal, is an integral or
antiderivative; the source of the certificate atom reader has a single `kind in (...)` dispatch
admitting exactly `root` and `inverse` beside `name` atoms, and it refuses `integral`; the
certificate steps are exactly the twelve documented ones and none is an integral rule; `sin` and
`cos` of an unknown are refused; `pi` and `sin(2 pi)` are inexact bands and `sin(2 pi) == 0` is an
error; and the equality fails at three independent boundaries at once.

Output:

    h5-mech-k3-k7-i06: derivative half and FTC2 boundary arithmetic checked; integral stays open
    three_bodies/leaves/h5-mech-k3-k7-i06.chem.py: ok (9 theorems; resting 2 on assumptions)

`--sorries` on this program lists nothing: the program makes no unproved claim. The obligation
itself remains open in the parent file's `sorry_integral_of_u_over_a_turn`.

## The three independent tool boundaries

**(1) No integral term former, step, or rule.** A certificate formula is a polynomial in atoms.
The atom reader `_read_atoms` in `chemlean/src/chemlean/certificates.py` has a single `kind in
(...)` dispatch, accepting exactly `root` and `inverse` beside `name` atoms, and refuses any other
with `nothing is known of atoms of the kind integral`. The program checks this from the reader's
source and by running it, so the exclusivity does not rest on a sample atom list. The twelve steps
and nine rules of `certificates.md` contain no definite integral, antiderivative, or net change
over an interval. So `int_0^{2 pi} ... dt` cannot even be named. This is the smallest missing rule
below.

**(2) No wave of the integration variable.** `sin` and `cos` accept only an exact number, an
inexact number, or a quantity; applied to an unknown they raise
`cannot take cos of t: it is not an exact number or quantity`. The integrand `1 - e cos t` has a
wave of the variable `t`, so the integrand cannot be built. The only exact circular values are
`turn(share)` at rational shares, a countable set, not the continuous angle the integral needs.

**(3) No exact `2 pi`.** `pi` carries an error band, so `2 pi` is not an exact certificate
number, and `sin(2 pi)` is a band around zero whose bounds overlap `0`; comparing it to zero is
an error, not a proof. There is no exact `pi` atom in the certificate language, which holds only
rationals. Point (3) is independent of (1): the exact turn amplitudes do give `sin(0) = sin(2 pi)
= 0` as exact imaginary parts at shares 0 and 1, but that still does not give the real number
`2 pi` on the right-hand side, nor the wave of a variable inside the integral.

A fourth boundary bears on the derivative half. `change` differentiates a polynomial in unknowns
with **declared** rates. It does not differentiate a transcendental function. The facts
`(sin)' = cos` and `(cos)' = -sin` are therefore declared here (K7-A15), not proved. Even with
the integral former, a trig-derivative certificate would be needed to discharge that declaration.

## The precise missing certificate

One new certificate, in chemlean, with its part in `certificates.py`, its tests, and an ADR, and
going there as a pull request:

* **Atom.** A new atom kind `integral`: `{"integral": ...}` denoting `int_a^b f(t) dt`, with the
  integrand a formula in earlier atoms and a bound variable, and the limits formulas. `_read_atoms`
  must parse it, and the polynomial machinery must know that such an atom is a single real
  number of its own.
* **Step / rule.** A step that adds `int_a^b f = F(b) - F(a)` given that `F` is `C^1` on `[a,b]`
  and `f = F'` there (FTC part 2; the dual FTC part 1 is the natural companion, `H(x) =
  int_a^x f` with `H' = f`). The step needs a way to certify `F' = f` for a transcendental `F`,
  which in turn needs `(sin)' = cos` and `(cos)' = -sin` as certificate facts at a variable angle.
* **Exact constant.** An exact atom for `pi` or `2 pi`, or an extension of the `turn` semantics
  that relates an exact rational share to the real angle. The turn amplitudes supply the endpoint
  zeros; a rule `sin(2 pi k) = 0` for integer `k` would be the minimal form.
* **Semantics.** A bound variable and a function type. The language has no function, set, or
  quantifier type today, so this part is larger than a term former: it is the reason the
  language.md spec has no noun for an integral.

With this certificate and the trig-circle certificate supplied, the three checked theorems are
the whole rest of the proof of K7-I06: the derivative identity, one FTC-2 application, then the
exact boundary arithmetic. There is no third local obligation between them. This is the blocker
recorded as item 1 of [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) section 6, and as rows
K7-A05, K7-A06 and K7-A15 of the ledger.

## Joins made only by reading (no program checks them)

* **J-A15.** `st' = ct` and `ct' = -st`, the circle identity `st^2 + ct^2 = 1`, and the reading
  of `st`, `ct` as `sin t`, `cos t`. The rates are declared in `change`; the theorem is
  conditional on them. This is the trig-circle certificate, which does not exist in chemlean.
* **J-A06.** FTC part 2, `int_a^b F' = F(b) - F(a)` for `C^1 F`. Applied between the two
  theorems by hand, because no integral term former exists.
* **J-turn.** The imaginary part of the exact amplitude `turn(share)` at a rational share equals
  the real sine at that angle. This identifies `turn(0).im` and `turn(1).im` with `sin 0` and
  `sin 2 pi`. No program here checks it.
* **J-setup.** `t` is the eccentric-anomaly angle and `e` the eccentricity, from the lifted-hit
  leaf's setup. Not re-derived here.

## What is not checked, and why

The integral equality itself: not expressible, per the three boundaries above. The derivative of
`sin` and `cos`: declared rates, per J-A15. FTC part 2: applied by hand, per J-A06. The reading
of turn amplitudes as real sines: per J-turn. No float is used anywhere in the program, and no
numeric check stands in for any of these.

## Sources, and whether they were read

* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), rows K7-A05, K7-A06, K7-A15, K7-I06: **read**.
* [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md), section 6 item 1 and section 7 item 5: **read**.
* [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) lines 229-236: **read**.
* [h4-k7-clock-binet-timing.md](h4-k7-clock-binet-timing.md): **read in full**; its J3 names this
  integral as a sorry.
* [h4-k7-clock-no-integral-rule.chem.py](h4-k7-clock-no-integral-rule.chem.py): **read in full**;
  the boundary checks here are the same kind, aimed at this one obligation.
* `chemlean/docs/specs/language.md` and `docs/specs/certificates.md`: **read** (Vocabulary,
  Quantities, Error bounds, atoms, steps, rules).
* `chemlean/src/chemlean/certificates.py` `_read_atoms`, and `prover.py` `change`: **read**.
* No outside paper was read, and nothing rests on one. There are no numeric probes.

## Checks run

    uv run chemlean three_bodies/leaves/h5-mech-k3-k7-i06.chem.py
    uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-i06.chem.py
    uv run ruff check three_bodies/leaves/h5-mech-k3-k7-i06.chem.py
    uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-i06.chem.py

All pass. The program exits 0 with no sorry. Also attempted here, and still running past a
multi-minute cap in this worktree: full `pytest` (reached 92 percent with no failure before the
cap) and `--sorries` on `general_theorem.chem.py` (no output before the cap). Repo-wide ruff was
not run on unrelated files.
