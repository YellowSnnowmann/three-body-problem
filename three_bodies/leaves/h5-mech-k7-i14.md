# K7 I14: integration by parts for `M1`

Obligation, from `K7-MICRO-LEDGER.md` row **K7-I14** and the source named sorry
`sorry_integration_by_parts_for_M1` at `h4-k7-clock-lifted-hit.chem.py` line 287:

> Let `e` be `C^1` on `W = [theta0, 2 pi k]`, with `e(theta0) = e0` and
> `sin(2 pi k) = 0`.  Then
> `int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt`.

Program: `three_bodies/leaves/h5-mech-k7-i14.chem.py`.  The value `t_m <= 6.5275 < 6.53`
that consumes `M1` is checked in `h5-k7-correlation-bound.chem.py` and is not repeated here.

## 1. The proof, in full

Put

    F(t) = (e(t) - e0) sin t.

The hypotheses are exactly the two this uses.

**`F` is `C^1` on `W`, with the derivative below.**  `e` is `C^1`; `sin` is `C^1`;
`e0` is a constant; so `t -> e(t) - e0` is `C^1`, and a product of `C^1` functions is
`C^1`.  By the product rule (K7-A09) and `(sin t)' = cos t` (K7-A15),

    F'(t) = (de/dt)(t) sin t + (e(t) - e0) cos t      for every t in W.

This is the complete derivative obligation.  The program checks the same identity as
an exact chain-rule identity `change((e - e0) st, rates) == edot st + (e - e0) ct`,
with `st = sin t`, `ct = cos t` and the declared rates `de/dt = edot`, `dst/dt = ct`,
`dct/dt = -st`, `de0/dt = 0`.

**FTC part 2.**  `F` is `C^1` on the closed interval `W`, so (K7-A06)

    int_W F'(t) dt = F(2 pi k) - F(theta0).

**The boundary term vanishes.**  At the upper endpoint,

    F(2 pi k) = (e(2 pi k) - e0) * sin(2 pi k) = (e(2 pi k) - e0) * 0 = 0,

using `sin(2 pi k) = 0` (K7-A15).  At the lower endpoint,

    F(theta0) = (e(theta0) - e0) * sin(theta0) = (e0 - e0) * sin(theta0) = 0,

using `e(theta0) = e0`.  Hence

    int_W F'(t) dt = 0 - 0 = 0.

The program checks this boundary arithmetic exactly: `whole_boundary_term_vanishes`
shows `(e_b - e0) st_b - (e_a - e0) st_a = 0` from `e_a = e0` and `st_b = 0`, and the
two single-endpoint theorems split the same fact.

**Split the integral.**  Linearity of the definite integral gives

    int_W F' = int_W (de/dt) sin t dt + int_W (e - e0) cos t dt.

**Conclusion.**  The sum of the two integrals is `0`, so

    int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt.

The program checks the last algebraic rearrangement as
`rearrangement_gives_the_minus_sign`: from `A + B = 0`, `A = -B`.

This is a complete proof of K7-I14.  It uses only: (i) the product rule and
`(sin t)' = cos t`, (ii) FTC part 2 for a `C^1` function, (iii) linearity of the
integral, (iv) `e(theta0) = e0` and `sin(2 pi k) = 0`.  Nothing is weakened, no case is
dropped, and the interval order does not matter: for `b < a` the oriented integral is
`F(b) - F(a)` and the same two endpoint facts give `0`.

## 2. What the program checks exactly

| theorem | statement | how |
| --- | --- | --- |
| `product_rule_for_the_boundary_primitive` | `d/dt ((e - e0) st) = (e - e0) ct + edot st` | `change`/`show`, rational identity, no assumption |
| `boundary_term_is_zero_at_theta0` | `e_a = e0` gives `(e_a - e0) st_a = 0` | exact, from a `given` |
| `boundary_term_is_zero_at_two_pi_k` | `st_b = 0` gives `(e_b - e0) st_b = 0` | exact, from a `given` |
| `whole_boundary_term_vanishes` | both give `F(b) - F(a) = 0` | exact, from two `given`s |
| `rearrangement_gives_the_minus_sign` | `A + B = 0` gives `A = -B` | exact, from a `given` |
| `the_endpoint_sine_is_zero_at_whole_turns` | `sin(2 pi k) = 0`, `k = 0,1,2,3` | `turn(k).im == 0` |

Check output, exact:

```
h5-mech-k7-i14.chem.py: not finished (9 theorems; resting 1 on sorry, 4 on assumptions)
```

The four "on assumptions" are the three boundary theorems and the rearrangement, whose
`given`s are the two hypotheses of the obligation and the plain rearrangement.  The
remaining four theorems are unconditional: `product_rule_for_the_boundary_primitive`,
`the_endpoint_sine_is_zero_at_whole_turns`, and the two language witnesses
`the_language_has_no_integral_term_former` and `a_wave_of_an_unknown_angle_is_refused`.
`--sorries` lists the
single named sorry below.  `ruff check` and `ruff format --check` pass.

## 3. Why the integral itself is not checked

The program also witnesses the two language boundaries:

* `the_language_has_no_integral_term_former`: `integral`, `integrate`, `antiderivative`
  and `primitive` are not names, and reading an `integral` atom fails with
  *"nothing is known of atoms of the kind integral"*.  So `int_W (e - e0) cos t dt`
  cannot be built as a term.
* `a_wave_of_an_unknown_angle_is_refused`: `sin` and `cos` of a symbolic angle raise
  *"not an exact number or quantity"*.  `turn` is exact only at rational shares of a
  whole turn, so `sin(t)` and `cos(t)` for the integration variable `t`, and
  `sin(2 pi k)` for a symbolic `k`, are not exact objects.

The derivatives are nevertheless checkable because a derivative at a point is a
rational identity in the unknowns and their declared rates; an integral is not, because
the language has no term for the operation.

## 4. The precise missing certificate

The single missing certificate is a **definite-integral construct** in
`src/chemlean/certificates.py`:

1. **An `integral` atom** `int(f, a, b)`, read as an atom of a new kind, alongside
   `unknown`, `root` and `inverse`.
2. **FTC part 2** (K7-A06): from a pointwise identity `change(F, rates) == f` that holds
   across `[a, b]`, and `F` being `C^1` there, conclude
   `int(f, a, b) == F(b) - F(a)`.
3. **Linearity**: `int(f + g, a, b) == int(f, a, b) + int(g, a, b)` and
   `int(c * f, a, b) == c * int(f, a, b)`.
4. **Exact trig at a symbolic angle** (K7-A15): `sin`, `cos` of a variable, and
   `sin(2 pi k) = 0` for a symbolic whole number `k`, so the integrands and the endpoint
   have formulas.

With (1)-(3), the checked product rule and the checked boundary arithmetic compose into
the obligation exactly as section 1 shows; nothing else is missing at this step.  The
trig layer (4) is the same K7-A15 already named by the ledger for I06-I11.  Until this
certificate exists, the obligation stays open and is recorded as the named sorry:

    sorry_integration_by_parts_for_M1

## 5. Note on the dependency list

The ledger row gives `A06, A09, A15, D10`.  The task's list is `K7-A06, K7-A07, K7-A15`.
This obligation does **not** use K7-A07 (Leibniz, differentiation under an integral
sign): integration by parts here is the product rule plus FTC part 2.  It does use
K7-A09 (the product rule), which the ledger names and this program checks for the
particular product.  `D10` is the later bound on `sup |de/dt|`, not part of the identity.

## 6. Status

* Pointwise product rule and boundary arithmetic: **checked exactly**.
* Endpoint `sin(2 pi k) = 0`: checked at `k = 0,1,2,3`; symbolic `k` is the join K7-A15.
* The integral equality: **proved by hand** in section 1, conditional on K7-A06
  (FTC2 + linearity) and K7-A15.  It remains a named sorry at the machine level because
  chemlean cannot state an integral.  The leaf does not close K7-I14 on its own.
* No float is used as proof.  No claim is weakened and no rule is added.

## 7. Sources read

* `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, lines 283-290 (the source sorry): read.
* `three_bodies/leaves/K7-MICRO-LEDGER.md`, rows K7-A06, K7-A09, K7-A15, K7-I14, K7-I17: read.
* `three_bodies/leaves/h5-mech-k7-i06a.chem.py` and `.md`, `h5-mech-k7-i09a.chem.py` and
  `.md`: read, as the model for the derivative-checked, integral-open split.
* `three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py`: read; its language witnesses
  are reused here.
* chemlean `docs/specs/language.md` and `docs/specs/certificates.md`: read.
* `src/chemlean/prover.py` (`change`, `Unknown.change`) and
  `src/chemlean/certificates.py` (`_read_atoms`): read at chemlean commit `4146822`.
