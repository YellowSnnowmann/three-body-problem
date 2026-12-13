# h5-mech-k3-k7-i02-i12: the |sin| period integral, its subinterval bound, and `u = tau - z`

Serves the two K7-MICRO-LEDGER rows **K7-I02** and **K7-I12**, and the old gap at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 254 — the named sorry
`sorry_integral_of_abs_sin_over_a_period` — together with the hand substitution of section 8 of
[h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md). The parent use
is the turn-integral bound `|delta| <= 156.8 lambda` and the integrated-twice bound of that
section.

**Status: stuck at the machine level; the obligation stays open.** The three claims cannot be
written as formulas of chemlean at all: the language has no definite-integral term former, no
FTC2, additive-interval, monotonicity or change-of-variables certificate, and no exact sine of a
variable. The companion program
[h5-mech-k3-k7-i02-i12.chem.py](h5-mech-k3-k7-i02-i12.chem.py) checks every exact fact the
language can state (18 theorems; **2** carried as named sorries, 7 conditional on their stated
`given` hypotheses, 9 resting on nothing but their own numbers; no float). The two unproved
steps are carried as named sorries with the task's exact statements; the K7-MICRO-LEDGER row
writes the same bound with the slightly wider `tau <= 2 pi`. Sections 2 to 4 give
the complete hand proofs, conditional only on the classical real-analysis facts listed as joins
in section 1. No claim is weakened and no rule is assumed as proved.

## 1. The obligation, and the joins

For real `t` and `tau`:

* **(I02a)** `int_0^{2 pi} |sin t| dt = 4`.
* **(I02b)** `0 <= tau <= 2 pi` implies `int_0^tau |sin t| dt <= 4`.
* **(I12)** `0 <= tau <= 2 pi` implies `int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du`.

The integrals are Riemann integrals of continuous functions; `|sin|` is continuous because it is
the composition of `sin` with `|.|`. All three claims are exact identities and inequalities of
real numbers. No value is a float, and no decimal approximation is used anywhere below.

**Range.** The task states (I02b) for `0 <= tau <= 2 pi`, and that is the statement carried here.
The K7-MICRO-LEDGER row writes `tau <= 2 pi`, which also admits `tau < 0`; there
`int_0^tau |sin t| dt = -int_tau^0 |sin t| dt <= 0 <= 4` by J-MONO, so the wider bound holds
too, but it is not one of the three obligations of this leaf. The old sorry at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 254 states the period
integral and, in addition, the bound over *any* interval of length at most `2 pi`; that extra
clause is a separate statement and is not claimed here. Nothing is dropped silently.

**Joins by reading.** No program checks these; they are classical one-variable real-analysis
theorems, not reads from any source paper. The source proof is read only for the statement and
the route.

* **J-FTC2** — if `F` is differentiable on `[a, b]` with `F' = f` continuous there (one-sided at
  the endpoints), then `int_a^b f = F(b) - F(a)`. This is K7-A06.
* **J-ADD** — `int_a^c f = int_a^b f + int_b^c f` for `a < b < c` and `f` integrable on
  `[a, c]`; the value at the single interior point is irrelevant.
* **J-MONO** — if `f >= 0` is integrable on `[a, b]`, then `int_a^b f >= 0`; hence the integral
  in its upper limit is non-decreasing for a nonnegative integrand. This is K7-I05.
* **J-COV** — the change-of-variables theorem for a definite integral: for `phi` of class `C^1`
  on `[a, b]` with `phi([a, b])` inside an interval where `f` is continuous,
  `int_a^b f(phi(z)) phi'(z) dz = int_{phi(a)}^{phi(b)} f(u) du` (oriented); and in absolute
  form, when `phi` is monotone, `int_a^b f(phi(z)) |phi'(z)| dz = int_{alpha}^{beta} f(u) du`
  over `alpha = min(phi(a), phi(b))`, `beta = max(phi(a), phi(b))`. This is K7-A05.
* **J-CIRC** — the exact circular values `cos 0 = 1`, `cos pi = -1`, `cos 2 pi = 1`. The first
  is exact in chemlean; the other two are inexact error balls, so in the program they enter only
  as `given`.
* **J-TRIG** — `sin` and `cos` are continuous on `R`, with `(sin)' = cos` and `(cos)' = -sin`.
* **J-C1** — `phi(z) = tau - z` is affine, hence `C^1`, with `phi'(z) = -1`.

The mathematical content of the missing certificates is exactly the joins J-FTC2, J-ADD, J-MONO
and J-COV above, together with the exact circular values of J-CIRC. What is missing is the
prover's ability to carry those facts, which is not something this leaf may assume as proved;
section 6 states the certificate that would let chemlean carry them.

## 2. Part (I02a): `int_0^{2 pi} |sin t| dt = 4`

**The sign split.** On `[0, pi]`, `sin t >= 0`, so `|sin t| = sin t`. On `[pi, 2 pi]`,
`sin t <= 0`, so `|sin t| = -sin t`. The two closed halves meet at the single point `pi`, where
`sin pi = 0` and `|sin pi| = 0`; a single point does not change a Riemann integral. The program
checks both sign identities exactly, as rational identities under the declared rates
`(sin)' = cos`, `(cos)' = -sin`
(`derivative_of_minus_cos_is_abs_sin_where_sin_is_nonnegative`,
`derivative_of_cos_is_abs_sin_where_sin_is_nonpositive`, `abs_sign_cases_agree_at_zero`).

**The antiderivatives.** Let `F1(t) = -cos t` and `F2(t) = cos t`. Then `F1' = sin = |sin|` on
the interior of `[0, pi]`, and `F2' = -sin = |sin|` on the interior of `[pi, 2 pi]` (J-TRIG).
Both extend continuously to the closed halves.

**FTC2 on each half (J-FTC2).**

    int_0^{pi} |sin t| dt     = F1(pi) - F1(0) = -cos pi + cos 0,
    int_{pi}^{2 pi} |sin t| dt = F2(2 pi) - F2(pi) = cos 2 pi - cos pi.

**Additivity at `pi` (J-ADD).**

    int_0^{2 pi} |sin t| dt = (-cos pi + cos 0) + (cos 2 pi - cos pi).

**The endpoint values (J-CIRC).** `cos 0 = cos 2 pi = 1` and `cos pi = -1`, so the sum is
`(1 - (-1)) + (1 - (-1)) = 2 + 2 = 4`. The program checks the arithmetic
`the_two_sign_pieces_give_the_endpoint_difference` and checks `cos(0) = 1` exactly
(`cos_zero_is_one`); it also witnesses that `cos(pi) == -1` and `cos(2 pi) == 1` are refused
because their error bounds overlap 1, so those two values are joins, not machine theorems.

This proves (I02a), conditional on J-FTC2, J-ADD, J-CIRC and J-TRIG.

## 3. Part (I02b): `int_0^tau |sin t| dt <= 4` for `0 <= tau <= 2 pi`

`|sin|` is continuous and nonnegative on `[0, 2 pi]`, hence integrable there (J-TRIG). For
`0 <= tau <= 2 pi`, J-ADD gives

    int_0^{2 pi} |sin t| dt = int_0^tau |sin t| dt + int_tau^{2 pi} |sin t| dt.

The second term is `>= 0` by J-MONO, because `|sin t| >= 0` on `[tau, 2 pi]`. Therefore

    int_0^tau |sin t| dt <= int_0^{2 pi} |sin t| dt = 4

by (I02a). The endpoints are included: `tau = 0` gives `int_0^0 = 0 <= 4`; `tau = 2 pi` gives
equality. The program checks the order step with a nonnegative accumulator
(`a_nonnegative_accumulator_is_bounded_by_its_full_period_value`): `J(tau) <= J(2 pi)` and
`J(2 pi) = 4` give `J(tau) <= 4`. It does not and cannot check that the running integral *is*
such a `J`; that is J-ADD plus J-MONO. This proves (I02b).

## 4. Part (I12): the substitution `u = tau - z`

**Claim.** For every real `tau >= 0` (in particular on the task's range `0 <= tau <= 2 pi`),

    int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du.

The proof needs only `tau >= 0`; it evaluates neither integral, so it uses no value of `pi`.

**The map.** Put `phi(z) = tau - z` on `[0, tau]`. It is affine, so `C^1`, with `phi'(z) = -1`
for every `z` (J-C1). It satisfies `phi(0) = tau` and `phi(tau) = 0`, and it is its own inverse,
`phi(phi(z)) = tau - (tau - z) = z`. Hence `phi` is a `C^1` bijection of `[0, tau]` onto itself,
decreasing, and its image is `[0, tau]`. The program checks the involution, the endpoint swap,
the invariance of the interval, the slope `-1`, the Jacobian magnitude `|phi'| = 1`, and the
cancellation of the two oriented minus signs
(`the_reflection_is_an_involution`, `the_reflection_swaps_the_endpoints`,
`the_reflection_keeps_the_interval`, `the_reflection_has_slope_minus_one`,
`the_jacobian_has_magnitude_one`, `the_two_sign_flips_of_the_substitution_cancel`).

**The integrand.** `f(u) = |sin u|` is continuous on `R` (J-TRIG), hence on the image `[0, tau]`.

**The substitution (J-COV), signed form.** With `a = 0`, `b = tau`, `phi(0) = tau`,
`phi(tau) = 0`,

    int_0^tau |sin(phi(z))| phi'(z) dz = int_tau^0 |sin u| du.

The left side is `int_0^tau |sin(tau - z)| * (-1) dz = -int_0^tau |sin(tau - z)| dz`. The right
side is `-int_0^tau |sin u| du`, because the oriented integral reverses sign when its bounds are
swapped. Hence

    -int_0^tau |sin(tau - z)| dz = -int_0^tau |sin u| du,

and multiplying by `-1` gives the claim. The two minus signs — the `-1` of `phi'` and the
reversal of the bounds — cancel, exactly as the program checks in
`the_two_sign_flips_of_the_substitution_cancel`.

**The unsigned route.** With `|phi'| = 1` and the image `[0, tau]` (the image does not depend on
orientation), J-COV in absolute form gives at once

    int_0^tau |sin(phi(z))| * 1 dz = int_0^tau |sin u| du,

which is the claim. Both routes are the same substitution; the signed one exhibits the two
cancellations separately.

**The corner `tau = 0`.** The interval is a point and both integrals are `0`; `phi` is the
identity on `{0}`. The claim holds.

This proves (I12), conditional on J-COV, J-TRIG and J-C1.

## 5. What the companion program checks

[h5-mech-k3-k7-i02-i12.chem.py](h5-mech-k3-k7-i02-i12.chem.py) reports
`not finished (18 theorems; resting 2 on sorry, 7 on assumptions)`.

| theorem | what it shows | rests on |
|---|---|---|
| `derivative_of_minus_cos_is_abs_sin_where_sin_is_nonnegative` | `st >= 0` gives `d(-ct) = st = abs(st)` | `given st >= 0` |
| `derivative_of_cos_is_abs_sin_where_sin_is_nonpositive` | `st <= 0` gives `d(ct) = -st = abs(st)` | `given st <= 0` |
| `abs_sign_cases_agree_at_zero` | `abs(st)` is `st` or `-st`, meeting at `0` | its own numbers |
| `cos_zero_is_one` | `cos 0 = 1` exactly | its own numbers |
| `the_two_sign_pieces_give_the_endpoint_difference` | `(1 - (-1)) + (1 - (-1)) = 4` | three `given`s |
| `a_nonnegative_accumulator_is_bounded_by_its_full_period_value` | `J(tau) <= J(2 pi) = 4` gives `J(tau) <= 4` | four `given`s |
| six reflection theorems | the algebra of `z |-> tau - z` (section 4) | `given`s / own numbers |
| `the_language_has_no_integral_term_former` | no integral name; `integral` atom refused | own numbers |
| `there_is_no_substitution_step_or_rule` | the twelve steps and five rules are exactly the documented ones; none is a change of variables | own numbers |
| `a_wave_of_a_variable_is_refused` | `sin(u)`, `cos(u)`, `abs(sin(u))` refused for an unknown `u` | own numbers |
| `cos_pi_and_cos_two_pi_have_no_exact_value` | `cos(pi) == -1` and `cos(2 pi) == 1` refused (bounds overlap) | own numbers |
| `sorry_integral_of_abs_sin_over_a_period` | (I02a) and (I02b), the old lifted-hit sorry | **sorry** |
| `sorry_substitution_u_eq_tau_minus_z` | (I12) | **sorry** |

The `given`-conditional theorems prove their implications for every value of the unknowns; the
`given` hypotheses are the premises stated in their docstrings, not extra axioms about the
problem. `--sorries` lists exactly the two sorries above, with their statements as written in
the task.

## 6. The precise missing certificate

The three claims are not formulas of the language. The program witnesses each boundary; the
certificate that would close them has five parts, and all are needed.

1. **A definite-integral term former `int_a^b f`.** An atom is `{"name": ...}`, `{"root": P}` or
   `{"inverse": P}` (chemlean `certificates.py`, `_read_atoms`); a formula is a polynomial in
   those. No atom, formula, claim, step or rule introduces an integral. An `integral` atom is
   refused with *"nothing is known of atoms of the kind integral"*. This is K7-A05.
2. **An FTC2 certificate step.** The step taking `d/dt F = f` on `[a, b]` to
   `int_a^b f = F(b) - F(a)` is `change` run backwards over an interval. `change` maps a formula
   to its rate along declared rates; it never recovers an interval total. This is K7-A06.
3. **Additive-interval and nonnegative-monotonicity rules.** Part (I02b) needs
   `int_0^{2 pi} = int_0^tau + int_tau^{2 pi}` and `int_tau^{2 pi} |sin| >= 0`. No step forms an
   integral over a subinterval, so neither additivity nor the order step can be stated. This is
   K7-I05.
4. **A change-of-variables (substitution) rule for the integral, distinct from FTC2.** Part
   (I12) needs `int_a^b f(phi(z)) |phi'(z)| dz = int f` over the image, with `phi` of class `C^1`.
   The twelve certificate steps and five motion rules are the closed lists the checker
   dispatches on, and neither list nor the vocabulary has a substitution. Part (3) therefore
   needs this second certificate even if parts 1 and 2 are added. This is K7-A05 again, in its
   substitution form.
5. **Exact circular endpoint values and an exact wave of a variable.** `cos(pi)` and `cos(2 pi)`
   are inexact error balls: the comparisons `cos(pi) == -1` and `cos(2 pi) == 1` are refused with
   *"their bounds overlap; use `agrees(a, b)`"*, and `agrees` is not a proof for every case.
   `sin(u)` for an unknown `u` is refused with *"not an exact number or quantity"*, and `turn`
   is exact only at a rational share of a whole turn, not at a symbolic angle. So neither
   integrand has a formula. This is K7-A15.

The smallest missing rule is thus: an integral atom `int_a^b f`, with certificate steps for
FTC2, additivity, nonnegative monotonicity, and change of variables, plus exact circle values at
rational multiples of `pi` and an exact sine of a variable. That is a change to chemlean, with
its part in `certificates.py`, its tests and an ADR, and it must go there as a pull request;
this leaf may not assume it. Until then K7-I02 and K7-I12 stay open, carried as the two named
sorries.

## 7. What this leaf does and does not do

* **Does:** machine-checks the exact algebraic skeleton of all three parts, with no float;
  proves all three parts by hand conditional on the classical joins of section 1; names the
  missing certificate precisely; keeps both ledger statements unchanged.
* **Does not:** close K7-I02 or K7-I12 at the machine level; weaken either equality or the
  inequality; add an axiom; hide a hand join as a checked step; use a float as a proof.

**Sources.** Read: section 8 of
[h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md) (the
statement, the turn-integral route and the `u = tau - z` substitution) and rows K7-I02 and
K7-I12 of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md). Also read:
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 254, the old sorry.
The classical real-analysis facts of section 1 are standard and are not read from a paper;
nothing rests on a quotation.
