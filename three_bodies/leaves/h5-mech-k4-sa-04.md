# h5-mech-k4-sa-04: the zero-mean primitive on the circle

Round 5 mechanical leaf. Serves core **k4-cnew**. Sources: the **Primitive** step of
[r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 2, and
[h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 2 (the zero-mean
primitive and its uniqueness). Kind: analysis, not computation.

Program: [h5-mech-k4-sa-04.chem.py](h5-mech-k4-sa-04.chem.py).

**Status: stuck at the prover boundary. The obligation is true and is proved exactly by hand
here; chemlean cannot state it, so it is left open with four named `sorry`s.**
`strict_closed = false`. No axiom is added, no claim is weakened, and no float is used. The
program checks the exact arithmetic kernel that the missing rule would consume, and
machine-witnesses that the running prover has no integral term former and no function type.

`uv run chemlean` says "not finished (23 theorems; resting 5 on sorry, 12 on assumptions)".
`--sorries` lists exactly the four open steps and nothing else; the assembled obligation waits
on those four. `uv run ruff check` and `uv run ruff format --check` both pass.

## Joins made by reading

No program checks these. They are also listed at the top of the program.

1. **J1 (the circle action).** `g_s` is the one-parameter group of the source leaf, with
   `g_0 = id`, `g_{2 pi} = id`, and `f(g_{s+t} z) = f(g_s(g_t z))`. The program carries the
   values `f(g_s z)` as unknowns; the group law and the period are read, not derived.
2. **J2 (zero mean).** `(A f)(z) = (1/2 pi) int_0^{2 pi} f(g_s z) ds = 0` for every `z`.
   This is a hypothesis of the obligation, not a conclusion.
3. **J3 (the sup norm and `C^1`).** `|f| <= a` means the sup of `|f|` over the phase space, with
   `a >= 0`; and `f` is `C^1`. The regularity is made explicit here as a hypothesis: neither
   source leaf states it, and the analytic steps 3.2 and 3.3 need it.
4. **J4 (pi as a symbol).** The program carries `pi` as a positive unknown `P`. The identities
   are rational-function identities in `P`; the value of `pi` is never used. That the real
   `pi` is the half turn is needed only to read the answer `pi/2`.
5. **J5 (the analytic steps).** A definite-integral term former, FTC2, additivity,
   differentiation under the integral, integration by parts, Fubini, translation invariance of
   the mean, the triangle inequality for integrals, and exact `pi`. These are the missing
   certificate of section 5. They are named `sorry`s, not assumed as axioms.
6. **J6 (the tool identification).** The modules the program inspects (`_STEPS`, `_MOTIONS`,
   `_read_atoms`) are those of the running chemlean at commit
   `4146822e2549f0246450a944471415f184ac6971`, the editable checkout this worktree uses. The
   barrier theorems are facts about that tool, not about three bodies.

## 1. The obligation, exactly

Let `f` be a `C^1` function on the phase space, with zero mean along the orbits of `g_s` and
`|f| <= a`. Put

    chi f(z) = -(1/2 pi) int_0^{2 pi} (pi - s) f(g_s z) ds.

Prove:

    (P1)  d/ds (chi f)(g_s z) = f(g_s z),
    (P2)  A chi f = 0,
    (P3)  |chi f| <= (1/2 pi) |f| int_0^{2 pi} |pi - s| ds = (pi/2) |f|,

with `int_0^{2 pi} |pi - s| ds = pi^2`, so `M = pi/2` with no loss of width.

The `C^1` regularity is a hypothesis of the obligation, not something derived here: the
differentiation under the integral sign in 3.2 and the integration by parts on `[0, 2 pi]` are
statements about `C^1` functions. Neither source leaf states it, so it is made explicit here;
it is part of certificate C6 below.

The statement is correct. The source's parenthetical mechanism is not (section 2), and the
task's phrase "the constants `pi^2` and `pi/2` are exact rationals" is not (section 2). Neither
correction changes the claim.

## 2. Three corrections, none of which changes the claim

**(a) `pi^2` and `pi/2` are not rationals.** They are irrational. What is exact and rational is
the *coefficient arithmetic* that produces them: the two halves of the weight integral are each
`pi^2/2`, their sum is `pi^2`, and `(1/(2 pi)) pi^2` is `pi/2`. Carried with `pi` as a positive
symbol, these are exact rational-function identities, and the program checks them as such. No
decimal is used, and no approximation is made.

**(b) The boundary terms in the source do not cancel; the mean term vanishes.** The source
says "integrate by parts, the boundary terms cancel because the mean is zero". The exact
computation is below. With `phi(t) = (chi f)(g_t z)` and periodicity
`f(g_{2 pi + t} z) = f(g_t z)`,

    phi'(t) = -(1/2 pi) int_0^{2 pi} (pi - s) d/ds [ f(g_{s+t} z) ] ds
            = -(1/2 pi) { [ (pi - s) f(g_{s+t} z) ]_0^{2 pi}
                          + int_0^{2 pi} f(g_{s+t} z) ds }
            = -(1/2 pi) { -2 pi f(g_t z) + 2 pi (A f)(g_t z) }
            = f(g_t z) - (A f)(g_t z).

So the two boundary values combine to `-2 pi f(g_t z)`; they do not cancel. The interior term
is `2 pi (A f)(g_t z)`, and it is the zero mean `A f = 0` that removes it. The conclusion
`phi' = f` is unchanged. The program checks the exact scalar identities: the boundary term
normalises to `f`, the interior term to `-(A f)`, and their sum with `A f = 0` is `f`.

**(c) The proposed route is necessary but not sufficient.** The task proposes "a
definite-integral certificate (FTC both ways + integration by parts)". That core is needed, but
by itself it does not reach the obligation. The certificate must also provide: a term former
for the integral (so the statement can be written at all), differentiation under the integral
sign, Fubini plus translation invariance of the circle mean (for `A chi f = 0`), the triangle
inequality `|int f| <= int |f|` and monotonicity (for the bound), a function type with the sup
norm and quantification over `f`, and exact `pi` to name `[0, 2 pi]`. Section 5 lists the
bundle; only its first two items are the task's FTC-and-IBP core. This is why the leaf reports
the precise missing certificate rather than a single rule.

## 3. The complete exact proof

All steps are exact. No float, no approximation, no asymptotic.

### 3.1 The weight integral

Split at `s = pi`. On `[0, pi]`, `|pi - s| = pi - s`, and `d/ds (pi s - s^2/2) = pi - s`. On
`[pi, 2 pi]`, `|pi - s| = s - pi`, and `d/ds (s^2/2 - pi s) = s - pi`. By FTC2,

    int_0^pi (pi - s) ds = [pi s - s^2/2]_0^pi = pi^2 - pi^2/2 = pi^2/2,
    int_pi^{2 pi} (s - pi) ds = [s^2/2 - pi s]_pi^{2 pi}
                              = (2 pi^2 - 2 pi^2) - (pi^2/2 - pi^2) = pi^2/2.

By additivity, `int_0^{2 pi} |pi - s| ds = pi^2/2 + pi^2/2 = pi^2`. The two halves meet in
derivative `0` at `s = pi`, the value of `|pi - s|` there.

### 3.2 The derivative (P1)

This is the computation of section 2(b). The one-parameter group gives
`d/dt f(g_{s+t} z) = d/ds f(g_{s+t} z)`. Integration by parts on `[0, 2 pi]` with
`u = pi - s`, `dv = d[f(g_{s+t} z)]`, and periodicity give

    phi'(t) = f(g_t z) - (A f)(g_t z).

By J2, `(A f)(g_t z) = 0`. Hence `phi'(t) = f(g_t z)`, which is (P1) with `t = s`.

### 3.3 Zero mean (P2)

Average `chi f` over the circle:

    A(chi f)(z) = (1/2 pi) int_0^{2 pi} (chi f)(g_t z) dt
                = -(1/2 pi) int_0^{2 pi} (pi - s)
                      [ (1/2 pi) int_0^{2 pi} f(g_{s+t} z) dt ] ds.

The inner bracket is `(A f)(g_s z)` by translation invariance of the circle mean, and it is
`0` by J2. Both integrals are over a finite interval and the integrand is continuous, so Fubini
applies. Hence `A(chi f)(z) = -(1/2 pi) int_0^{2 pi} (pi - s) * 0 ds = 0`.

### 3.4 The bound (P3)

For each `z`,

    |chi f(z)| <= (1/2 pi) int_0^{2 pi} |pi - s| |f(g_s z)| ds
               <= (1/2 pi) a int_0^{2 pi} |pi - s| ds
               = (1/2 pi) a pi^2
               = (pi/2) a.

The first inequality is the triangle inequality `|int phi| <= int |phi|` and linearity; the
second is monotonicity of the integral and `|f| <= a`; the value is section 3.1; the last step
is `(1/(2 pi)) pi^2 = pi/2`. This is (P3) with `a = |f|`, the constant `pi/2` exactly, no
width lost.

## 4. What the program checks exactly

Every row is a `@theorem` closed by `show`/`given` in exact rational arithmetic, with `pi`
carried as the positive symbol `P`. The `given` rows rest on their stated hypotheses only.

| theorem | exact statement |
| --- | --- |
| `the_weight_is_P_minus_s_on_the_first_half` | `s <= P`, `w >= 0`, `w^2 = (P-s)^2` give `change(P s - s^2/2, [(s,1)]) = w` |
| `the_weight_is_s_minus_P_on_the_second_half` | `s >= P`, same atom give `change(s^2/2 - P s, [(s,1)]) = w` |
| `the_two_pieces_meet_in_derivative_at_the_seam` | at `s = P` both derivatives are `0` |
| `the_two_halves_of_the_weight_integral_are_each_half_P_squared` | the FTC2 endpoint differences are each `P^2/2` and sum to `P^2` |
| `the_weight_takes_the_endpoint_values_zero_P_two_P` | `|P-0| = P`, `|P-P| = 0`, `|P-2P| = P` |
| `the_normalisation_of_the_weight_integral_is_P_over_two` | `(1/(2 P)) P^2 = P/2` |
| `the_boundary_contribution_normalises_to_f` | the IBP boundary term `-2 P f` normalises to `f` |
| `the_interior_contribution_normalises_to_the_mean` | the IBP interior term `2 P M` normalises to `-M` |
| `the_boundary_and_the_zero_mean_give_exactly_f` | with `M = 0`, both terms normalise to `f` |
| `a_zero_mean_kills_every_weighted_interior_value` | `M = 0` gives `(P-s) M = 0` |
| `the_circle_mean_of_the_primitive_reproduces_the_mean_of_f` | `(1/(2 P)) (2 P) = 1` |
| `the_bound_constant_is_P_over_two` | `(1/(2 P)) P^2 a = (P/2) a` |

The barrier rows machine-witness that the running prover cannot state the obligation:

| theorem | checked fact |
| --- | --- |
| `the_vocabulary_has_no_integral_name` | no name in `chemlean.__all__` is an integral or primitive |
| `the_proof_surface_has_no_integral_step` | `_STEPS`, `_MOTIONS` equal the documented surface |
| `the_atom_reader_knows_no_integral_atom` | `_read_atoms([{"integral": []}])` is refused |
| `an_unknown_is_one_number_not_a_function` | `Unknown.as_quantity(x) is None`; an atom is one number |
| `the_vocabulary_has_no_function_or_quantifier_name` | no function, set or quantifier name exists |
| `pi_carries_an_error_in_chemlean` | `chemlean.pi` is an inexact quantity, not an exact fraction |

The kernel rows are not vacuous. In scratch copies outside the repo I removed `s <= P`, changed
the sign of the absolute value, replaced the endpoint `P^2/2` by `P^2`, replaced the
normalisation `P/2` by `P`, changed the sign of the boundary term, and changed the bound
constant to `P`. Each mutated theorem was refused by `chemlean`, several with a counterexample.

## 5. What is open: the precise missing certificate

The obligation cannot be *written* in chemlean, let alone proved. The prover's atoms are single
real numbers of three kinds, `unknown`, `root`, `inverse`; there is no function, set, solution or
proof type, no quantifier over functions, and no term former for a definite integral. The
barrier rows of section 4 witness this in the running module. A complete machine proof needs
the following bundle, in the order in which the proof consumes it.

1. **C1 (the term former).** `int_a^b phi` for a formula or function `phi`, as a real number,
   including an integrand that depends on a parameter and on `g_s`. Today no atom kind, step or
   rule introduces it. The language cannot even state `chi f`.
2. **C2 (the integral laws).** FTC1 and FTC2, additivity over subintervals, linearity,
   monotonicity (`phi >= 0` implies `int phi >= 0`), and the triangle inequality
   `|int phi| <= int |phi|`.
3. **C3 (differentiation under the integral).** The Leibniz rule for
   `int_0^{2 pi} (pi - s) f(g_{s+t} z) ds` in `t`, for `C^1` `f`, and the group identity
   `d/dt f(g_{s+t} z) = d/ds f(g_{s+t} z)`.
4. **C4 (integration by parts).** On `[0, 2 pi]` for `C^1` functions, with periodicity
   `g_{2 pi} = id`, so `f(g_{2 pi + t} z) = f(g_t z)`.
5. **C5 (Fubini and translation invariance).** Swapping the two circle integrals, and
   `A(f o g_t) = (A f) o g_t`, for `A chi f = 0`.
6. **C6 (functions and the sup norm).** Quantification over a `C^1` function `f`, the sup norm
   `|f|`, and the hypotheses `A f = 0`, `|f| <= a`.
7. **C7 (exact pi).** An exact `pi` to name the interval `[0, 2 pi]`. chemlean's `pi` is an
   error ball and a wave of a variable is refused, so B-T of
   [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md) applies here too.

The task's "definite-integral certificate (FTC both ways + integration by parts)" is C1-C4;
C5-C7 are additional and are each used by a different one of P1-P3.

The four open steps, exactly as named in the program:

| sorry | exact statement | uses |
| --- | --- | --- |
| `sorry_the_weight_integral_is_P_squared` | `int_0^{2 pi} |pi - s| ds = pi^2` | C1, C2, C7; the sign split and endpoint arithmetic are checked |
| `sorry_the_primitive_differentiates_to_f` | `d/ds (chi f)(g_s z) = f(g_s z)` | C1, C2, C3, C4, C6, C7; the boundary/mean coefficients are checked |
| `sorry_the_primitive_has_zero_mean` | `A chi f = 0` | C1, C2, C5, C6, C7; the mean coefficient is checked |
| `sorry_the_primitive_bound_is_pi_over_two` | `|chi f| <= (pi/2) a` | C1, C2, C6, C7; the normalisation and constant are checked |

`the_primitive_obligation_assembled` states P1-P3 and calls the twelve kernel rows and the four
`sorry`s, so `--sorries` reports the four and no fifth obligation. None of the four is a special
case of the obligation; each stands for the whole universal statement.

The missing rule is not a lax rule and is not invented here. Adding it to chemlean would be a
pull request with its part in `certificates.py`, its tests, and an ADR, as CLAUDE.md requires.
No checker is made laxer, and no `sorry` is replaced by finitely many cases.

## 6. What the programs report

```
uv run chemlean three_bodies/leaves/h5-mech-k4-sa-04.chem.py
    -> not finished (23 theorems; resting 5 on sorry, 12 on assumptions)   [exit 0]
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-sa-04.chem.py
    -> the same line, then the four named sorries of section 5          [exit 0]
uv run ruff check ...                     -> All checks passed
uv run ruff format --check ...            -> 1 file already formatted
```

The leaf edits no file that `general_theorem.chem.py` imports, so the general theorem's
`--sorries` list is unaffected by it. The full `general_theorem.chem.py` run exceeds the time
limit in this pass and was not used as evidence for anything above.

## 7. Sources, with read status

- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 2, the **Primitive**
  paragraph and the two facts on the mean. **Read.** The formula for `chi f`, the properties
  P1-P3 and the constant `M = pi/2` are taken from it. Its parenthetical "integrate by parts,
  the boundary terms cancel because the mean is zero" is corrected in section 2(b); the
  conclusion is not changed.
- [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 2 (the zero-mean
  primitive `S0`, its uniqueness Lemma U, and the use of the primitive along the inner flow).
  **Read.** It supplies the setting and the name "zero-mean primitive"; nothing here rests on
  its covariance argument.
- chemlean `docs/specs/language.md`. **Read** in full. `docs/specs/certificates.md` and
  `src/chemlean/certificates.py` (`_read_atoms`, `_STEPS`, `_MOTIONS`). **Read.**
- [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md), the no-integral boundary.
  **Read.** Its B-I and B-T boundaries are the same two that block this obligation.
- [h5-mech-k7-i03a](h5-mech-k7-i03a.md), [h5-mech-k7-i10a](h5-mech-k7-i10a.md),
  [h5-mech-k7-i01a](h5-mech-k7-i01a.md). **Read** as precedents: sign-split weights, FTC2
  endpoint arithmetic, and the "checked kernel plus named integral step" form.
- No outside paper was read or quoted. Nothing rests on one. No float run is used.

## 8. What is settled, and what is not

**Settled.** The obligation P1-P3 is a true elementary theorem and the hand proof of section 3
is complete and exact, with `M = pi/2` and no loss of width. The arithmetic kernel that the
missing rule consumes is machine-checked for every case. The prover boundary is
machine-witnessed: no integral term former, no function type, no exact `pi`.

**Not settled.** The machine proof. The obligation stays open as the four named `sorry`s, and
`strict_closed` is `false`. That is a boundary of the running tool (commit `4146822`), not a gap
in the mathematics. The exact missing certificate is the bundle C1-C7 of section 5; a pull
request naming only FTC and integration by parts is necessary but not sufficient.
