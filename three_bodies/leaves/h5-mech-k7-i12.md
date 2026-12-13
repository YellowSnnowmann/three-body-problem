# h5-mech-k7-i12: the substitution `u = tau - z` in the `|sin|` integral

Obligation, from `K7-MICRO-LEDGER.md` row **K7-I12** and section 8 of
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md), where the old
gap is `hand; substitution`:

> For real `tau` with `0 <= tau <= 2 pi`,
> `int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du`.

Dependencies named by the task: **K7-A05** (a definite-integral term former) and **K7-A06**
(FTC part 2). Both stay joins. Nothing here rests on a new rule.

Status: **proved by hand, conditional on the three read joins; the obligation stays open at the
machine level.** The identity is proved completely and exactly by hand in section 2, and an
independent review of that section found no missing case, no unjustified hypothesis and no gap.
It cannot be written in chemlean at all: the language has no definite integral and no exact sine
of a variable. The companion program [h5-mech-k7-i12.chem.py](h5-mech-k7-i12.chem.py) checks the
exact algebra of the substitution, machine-witnesses the two refusals, and carries the identity
as one named `sorry`, so the leaf is not strictly closed.

Nothing is weakened. The obligation is `0 <= tau <= 2 pi`, and the `sorry` states exactly that;
the hand argument in section 2 needs only `tau >= 0`, a hypothesis weaker than the obligation's
and so covering it. The proof evaluates neither integral and so needs no value of `pi`.

## 1. What chemlean checks exactly

The checker has an exact chain rule, `change(formula, rates)`, and exact rational arithmetic.
Within that fragment the program proves, for every value of the unknowns:

* `the_reflection_is_an_involution`: `tau - (tau - z) == z`. The reflection `R(z) = tau - z` is
  its own inverse, so it is a bijection of the line; for `tau >= 0` it carries `[0, tau]` onto
  itself.
* `the_reflection_swaps_the_endpoints`: `tau - 0 == tau` and `tau - tau == 0`. The substitution
  sends the bounds `0, tau` to `tau, 0`.
* `the_reflection_keeps_the_interval`: `0 <= z <= tau` gives `0 <= tau - z <= tau`. The image
  of `[0, tau]` is `[0, tau]`.
* `the_reflection_has_slope_minus_one`: `change(tau - z, [(z, 1)]) == -1`. This is the
  `dz = -du` factor.
* `the_jacobian_has_magnitude_one`: the slope `-1` has `|slope| = 1`, so the substitution's
  factor `|phi'|` is `1`.
* `the_two_sign_flips_of_the_substitution_cancel`: the image of `[lo, hi]` has oriented length
  `(tau - hi) - (tau - lo) = lo - hi`; times the slope `-1` it is `hi - lo`, the oriented length
  of the source. The minus from `dz = -du` and the minus from swapping the bounds are the same
  minus, and they cancel.

These are exact, for every real value of the unknowns, with no float. They are the whole
algebraic skeleton of the substitution. They are not the substitution theorem: that theorem is
an analytic statement about integrals, and section 3 names it as the missing certificate.

The program also machine-witnesses the two boundaries, not as theorems of chemlean's rule set
but as Python-level facts about the running tool:

* `the_language_has_no_integral_term_former`: no name of `chemlean.__all__` is an integral, and
  an atom of kind `integral` is refused with *"nothing is known of atoms of the kind integral"*.
* `there_is_no_substitution_step_or_rule`: `_STEPS` and `_MOTIONS` are exactly the documented
  twelve steps and five motion rules, and neither list, nor the vocabulary, has a substitution
  or a change of variables. So an integral term former alone would not give this identity:
  substitution is a second missing certificate, not FTC2.
* `a_wave_of_a_variable_is_refused`: `sin(u)`, `cos(u)` and `abs(sin(u))` for an unknown `u` are
  refused with *"not an exact number or quantity"*. Neither integrand has a formula.

## 2. The complete proof by hand

**Theorem.** For every real `tau >= 0`,
`int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du`.

**The map.** Put `phi(z) = tau - z` on `[0, tau]`. Then `phi` is affine, `phi(0) = tau`,
`phi(tau) = 0`, and `phi'(z) = -1` for every `z`, so `phi'(z) != 0` and `|phi'(z)| = 1`. It is
its own inverse, `phi(phi(z)) = z` (section 1), so `phi` is a `C^1` bijection of `[0, tau]` onto
itself, decreasing.

**The integrand.** `f(u) = |sin u|` is the composition of the continuous function `sin` with the
continuous function `|.|`, so it is continuous on `R`, hence Riemann-integrable on every compact
interval, in particular on `[0, tau]` and on `phi([0, tau]) = [0, tau]`.

**The substitution theorem.** Let `phi` be `C^1` on `[a, b]` with `phi'` never zero, and let `f`
be continuous on the interval between `phi(a)` and `phi(b)`. Then the change-of-variables
formula for a definite integral holds:

    int_a^b f(phi(z)) |phi'(z)| dz = int_{alpha}^{beta} f(u) du,

where `alpha = min(phi(a), phi(b))` and `beta = max(phi(a), phi(b))`; with `phi` increasing this
is `phi(a), phi(b)`, and with `phi` decreasing it is `phi(b), phi(a)`. Equivalently, in signed
form,

    int_a^b f(phi(z)) phi'(z) dz = int_{phi(a)}^{phi(b)} f(u) du,

where the integral on the right is oriented, so it is negative when `phi(a) > phi(b)`.

**Apply it.** With `a = 0`, `b = tau`, `phi(0) = tau` and `phi(tau) = 0`, the signed form gives

    int_0^tau |sin(phi(z))| phi'(z) dz = int_tau^0 |sin u| du.

The left side is `int_0^tau |sin(tau - z)| * (-1) dz = -int_0^tau |sin(tau - z)| dz`. The right
side is `-int_0^tau |sin u| du`, by the orientation `int_tau^0 = -int_0^tau`. Hence

    -int_0^tau |sin(tau - z)| dz = -int_0^tau |sin u| du,

and multiplying by `-1` gives the claim. This is the same cancellation the program checks in
`the_two_sign_flips_of_the_substitution_cancel`: the `-1` of `phi'` and the reversal of the
bounds are two minus signs, and neither survives.

**The unsigned route, for comparison.** Without the signed convention, use the first form with
`|phi'| = 1` and the image `[0, tau]` (the image does not depend on orientation):

    int_0^tau |sin(phi(z))| * 1 dz = int_0^tau |sin u| du,

which is the claim at once. Here the `-1` of `phi'` has become `+
1` under the absolute value, and the reversal is absorbed into the image. Both routes are the
same substitution; the signed route exhibits the two cancellations explicitly, which is why the
program checks them.

**The corner `tau = 0`.** The interval `[0, 0]` is a point and both integrals are `0`. Every
step above holds for `tau = 0`: `phi` is the identity on `{0}`, the substitution theorem
applies to the degenerate interval, and both sides are `0`.

This proves K7-I12, conditional on the joins `J-COV`, `J-TRIG`, `J-C1` of section 5.

## 3. The precise missing certificate

The statement cannot be built in chemlean. The program witnesses both halves; the certificate
that would close it has two parts, and both are needed.

1. **An integral term former with a change-of-variables rule.** `K7-A05` supplies the term
   former: a new atom kind `integral` with fields `(integrand, lower, upper)`, or an equivalent
   formula former, so that `int_0^tau |sin(tau - z)| dz` denotes a number. Substitution is then
   a separate law, not FTC2 (`K7-A06`): for a `C^1` map `phi` with `phi'` never zero on `[a, b]`
   and a continuous `f`, it must conclude

       int_a^b f(phi(z)) |phi'(z)| dz = int_{min(phi(a),phi(b))}^{max(phi(a),phi(b))} f(u) du,

   or the signed form `int_a^b f(phi) phi' = int_{phi(a)}^{phi(b)} f`. The rule needs the
   orientation and the absolute Jacobian built in; here `phi' = -1` and `|phi'| = 1`, so the
   general rule immediately gives the claim. No step of the documented twelve is this law
   (`there_is_no_substitution_step_or_rule`), so the term former alone is not enough.
2. **An exact sine, and absolute value, of a real variable.** The integrands are
   `|sin(tau - z)|` and `|sin u|`, and `tau`, `z`, `u` are symbolic reals. `sin` of an unknown
   is refused, and `sin` of a number is an error-bounded quantity, so neither side is a formula
   (`a_wave_of_a_variable_is_refused`). The rule needed is that `sin` (with `abs`, the addition
   and period laws, and continuity) is exact at a variable, not only `turn` at a rational share
   of a whole turn. Integrability of `|sin|` on `[0, tau]` follows from continuity, which is
   part of the same missing analytic layer.

So the smallest missing certificate is the pair **(integral atom + change-of-variables step,
exact wave of a variable)**. It is not the integral rule alone, and not FTC2.

## 4. What the program reports

```
uv run chemlean three_bodies/leaves/h5-mech-k7-i12.chem.py
    -> not finished (10 theorems; resting 1 on sorry, 3 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i12.chem.py
    -> the same line, listing sorry_substitution_for_the_abs_sine_integral
```

The "resting on assumptions" count is the chains that use `example=` witnesses of non-vacuity
in `given`; no theorem rests on a new rule or on a float. The `sorry` is the ledger's K7-I12
statement itself, not a weaker replacement.

## 5. Status, joins by reading

**Checked exactly, for every value of the unknowns:** the reflection is an involution, swaps the
endpoints, keeps `[0, tau]`, and has slope `-1` and Jacobian magnitude `1`; the two sign flips
of the substitution cancel in the oriented interval length. The two tool boundaries are
machine-witnessed.

**Proved by hand in section 2:** the identity itself, from the substitution theorem for a
definite integral.

**Open at the machine level:** the integral and the exact wave of a variable, per section 3.
This leaf therefore does not close K7-I12 on its own; it lands the algebra and the proof, and
keeps the analytic certificate open.

**Independently reviewed.** A second reader checked section 2 against the algebra the program
checks, looking for missing cases, unjustified hypotheses and gaps between the checked step and
the analytic substitution, and found none: the involution, endpoint swap, interval map, slope
and sign cancellation are exact, and the signed substitution is applied with the correct
orientation and modulus, with the `tau = 0` corner handled. The one correction was wording about
the range, made in the header above.

Joins by reading, which no program here checks:

* **J-COV.** The change-of-variables theorem for a definite integral, as stated in section 2.
  This is the K7-A05 term former plus the substitution rule; K7-A06 (FTC2) is neither of these.
* **J-TRIG.** Exact `sin` and `|sin|` at a real variable, and the continuity of `|sin|` on `R`,
  hence its Riemann-integrability on `[0, tau]`.
* **J-C1.** `phi(z) = tau - z` is `C^1` on `[0, tau]` with `phi' = -1` and is its own inverse;
  the program checks the algebra, the `C^1` reading is J-COV's hypothesis.

## 6. Sources read

* `three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.md`, section 8 (the source step,
  and the turn-integral context): read.
* `three_bodies/leaves/K7-MICRO-LEDGER.md`, rows K7-A05, K7-A06, K7-I12: read.
* `three_bodies/leaves/h4-k7-clock-no-integral-rule.md` and its program: read; they
  machine-witness the same integral and exact-wave boundaries used here.
* `three_bodies/leaves/h5-mech-k7-i09a.md` and its program: read; the same pattern of a checked
  derivative identity plus a named integral sorry.
* chemlean `docs/specs/language.md`, `docs/specs/certificates.md`, `src/chemlean/certificates.py`
  (`_STEPS`, `_MOTIONS`, `_read_atoms`), `src/chemlean/functions.py` (`sin`, `cos`, `_plain`),
  `src/chemlean/prover.py` (`change`, `Unknown.__abs__`): read at the checkout the project names.
* No paper was used. No float is used. Every number in the program is exact.
