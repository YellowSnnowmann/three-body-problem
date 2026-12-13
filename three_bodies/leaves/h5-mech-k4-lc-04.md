# h5-mech-k4-lc-04: the polar identity and the sign of `X Y1`

Leaf of k4-cnew. It is the elementary polar step of
[h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 5, Prop D(ii), and
of [h5-mech-k4-lc-02](h5-mech-k4-lc-02.md), which closed the numeric Jordan factor and left the
sign claim explicitly unclaimed. Program:
[h5-mech-k4-lc-04.chem.py](h5-mech-k4-lc-04.chem.py).

`uv run chemlean` on it: `not finished (16 theorems; resting 1 on sorry, 10 on assumptions)`.
`--sorries` lists exactly one theorem, `the_trigonometric_sign_rule_is_the_open_obligation`, and
the certificate it names. Ruff check and format pass.

**Status: open. Half proved, half not expressible in chemlean as it stands.** The identity
`X Y1 = r^2 c s` is exact algebra, checked from the definition J1 alone; its rewrite as
`X Y1 = (r2/2) sin 2 phi` is checked with the double angle J2 carried as a letter. The sign
claim `sign(X Y1) = sign(delta)` for `phi = pi n + delta`, `|delta| < pi/2`, cannot be stated
in chemlean: it needs an exact sine and cosine of a symbolic real angle with a sign rule on an
interval, and the language has none. The algebraic remainder of the sign claim is checked, the
exact missing certificate is named in section 4, and the obligation is neither weakened nor
closed. `strict_closed = false`.

## 0. The obligation, exactly

Source, section 5, Prop D(ii):

> `X = r cos phi`, `Y1 = r sin phi`, `r = |A|`, so `s = r2 sin phi cos phi = (r2/2) sin 2 phi`.
> With `phi = pi n + delta`, `sin 2 phi = sin 2 delta`, so `s = (r2/2) sin 2 delta` and
> `sign(s) = sign(delta)` for `|delta| < pi/2`.

In full, with `r = |A| > 0`, `X = r cos phi`, `Y1 = r sin phi` and `r2 = X^2 + Y1^2`:

    (a)  X Y1 = (r2/2) sin 2 phi;
    (b)  if phi = pi n + delta with n a whole number and |delta| < pi/2,
         then sign(X Y1) = sign(delta).

**One needed hypothesis, and why it is not a weakening.** Part (b) is false at `r = 0`: then
`X = Y1 = 0`, so `X Y1 = 0`, while `delta = pi/4` has a nonzero sign. The exact statement must
carry `r > 0`. This is not a change of claim: the parent uses (b) only under
`Lambda |s| >= 2 M_r p > 0` (Prop D(i)), which already forces `s != 0`, hence `r != 0`. The
program records the failure at `r = 0` in
`with_r_zero_the_product_vanishes_for_every_angle`, so the missing hypothesis is visible rather
than silently dropped.

## 1. The identity (a), checked

The source's checked theorem `X_Y1_is_A_squared_sin_cos` proves `X Y1 = r^2 c s` from
`c^2 + s^2 = 1`. This leaf restates and completes it.

1. `X_Y1_is_r_squared_times_sine_cosine`: with `c = cos phi`, `s = sin phi`, `c^2 + s^2 = 1`,
   `X = r c`, `Y1 = r s`, it shows `X Y1 = r^2 c s`.
2. `r2_is_r_squared_on_the_circle`: it shows `r2 = X^2 + Y1^2 = r^2` and
   `r^2 (c^2 + s^2) = X^2 + Y1^2`.
3. `X_Y1_is_half_r2_times_sine_two_phi`: with `sin2phi = 2 c s` (the double angle, J2) it shows
   `X Y1 = (r2/2) sin2phi = r^2 c s`.

Nothing else enters. The first two theorems use only J1; the third also uses J2. The identity
holds for every `r`, including `r = 0`. The program writes `sin2phi` as its own letter because
chemlean cannot write `sin(2 phi)` for a symbolic `phi`; the equality `sin2phi = 2 c s` is J2,
a trigonometric identity of the same kind the source reads, and it is a `given` of the third
theorem, not a checked step. So the `sin 2 phi` display of (a) is conditional on J2; the
`(c, s)` form is not.

## 2. The sign (b), algebraic part, checked

Write `cd = cos delta`, `sd = sin delta`. For `phi = pi n + delta`, the half-turn parity (J3) is

    cos phi = e cd,   sin phi = e sd,   e = (-1)^n,   e^2 = 1.

The factor `e` cancels in `X Y1`, so the quadrant of `phi` does not matter. The program checks:

1. `X_Y1_is_epsilon_squared_r2_sin_delta_cos_delta`: from `cd^2 + sd^2 = 1` and `e^2 = 1`,
   `X Y1 = r^2 sd cd` and `X^2 + Y1^2 = r^2`.
2. `X_Y1_is_half_r2_times_sine_two_delta`: with `sin2delta = 2 sd cd` (J2 in `delta`),
   `X Y1 = (r2/2) sin2delta`. This is the source's display `s = (r2/2) sin 2 delta`.
3. `sign_X_Y1_is_sign_of_delta_when_delta_is_positive`: with `delta > 0`, `sd > 0`, `cd > 0`,
   `e^2 = 1` and `r > 0`, it shows `X Y1 > 0`.
4. `sign_X_Y1_is_sign_of_delta_when_delta_is_negative`: the same with `sd < 0`, giving
   `X Y1 < 0`.
5. `X_Y1_vanishes_when_delta_is_zero`: with `sd = 0`, `X Y1 = 0`.

Theorems 3 to 5 are the three cases of `sign(X Y1) = sign(delta)`, **conditional** on the facts
`cd > 0` and `sign(sd) = sign(delta)` (J4, J5) and on the identification of `sd, cd` with
`sin delta, cos delta`. Those facts are the missing certificate of section 4; they are not
derived here and are not assumed silently: each is a `given` of its theorem, and `--evidence`
lists it.

## 3. The sign rule in the half-angle parameter: its algebraic core, checked

The sign rule of a sine on an interval is polynomial once the angle is written by its half-angle
tangent. With `u` the half-angle parameter,

    c = (1 - u^2)/(1 + u^2),   s = 2u/(1 + u^2).

The program checks:

1. `one_plus_u_squared_is_positive`: `1 + u^2 > 0`, resting on nothing.
2. `half_angle_point_is_on_the_circle`: `c^2 + s^2 = 1` for every `u` (the parametrisation
   misses only `(-1, 0)`).
3. `half_angle_sign_is_the_sign_of_u_positive`: for `r > 0` and `0 < u < 1`, `c > 0`, `s > 0`
   and `X Y1 > 0`.
4. `half_angle_sign_is_the_sign_of_u_negative`: for `r > 0` and `-1 < u < 0`, `c > 0`, `s < 0`
   and `X Y1 < 0`.

This is the whole polynomial content of `sign(X Y1) = sign(u)` on `|u| < 1`. It is **not** the
obligation: choosing `u = tan(delta/2)` and using `sign(u) = sign(delta)` is J6, a trigonometric
fact, and it is not checked. Section 3 shows only that once the angle is parametrised, nothing
transcendental is left.

## 4. The precise missing certificate

**The syntax that is missing.** A term former `sin(theta)` and `cos(theta)` for a symbolic real
angle `theta`, so that equalities and comparisons about them can be written at all. chemlean's
`sin` and `cos` read their argument as an exact number or a quantity with a bound; an unknown is
neither. The program witnesses this:

- `a_wave_refuses_a_symbolic_angle`: `sin(2 delta)` and `cos(delta)` for an unknown `delta`
  raise `not an exact number or quantity`;
- `the_surface_has_no_interval_or_quantifier_name`: a finite check of a named list finds no
  interval type, no real-interval quantifier and no monotonicity predicate on `chemlean.__all__`.
  The same theorem records that the surface does carry `for_each_n`, a quantifier over the
  naturals, and `rising` and `gronwall`, which are dynamical rules: none of them is a sign rule
  for a wave. The claim is about that checked list, not a claim about every name by inspection.

**The rule that is missing.** Given that syntax, the sign half needs one analytic rule on a real
interval, plus the elementary angle laws it is stated with:

- **TRIG-SIGN.** On `0 < theta < pi/2`, `sin(theta) > 0` and `cos(theta) > 0`.
- **J2, double angle.** `sin 2 theta = 2 sin(theta) cos(theta)`.
- **J3, half-turn parity.** `sin(pi + theta) = -sin(theta)`, `cos(pi + theta) = -cos(theta)`,
  hence `sin(pi n + delta) = (-1)^n sin(delta)` and the same for `cos`.
- **J5, oddness.** `sin(-theta) = -sin(theta)`, so TRIG-SIGN gives `sign(sin(theta)) =
  sign(theta)` on `|theta| < pi/2`.
- **J6, half-angle.** For `|delta| < pi/2`, `u = tan(delta/2)` satisfies `-1 < u < 1`,
  `sign(u) = sign(delta)` and `cos(delta) = (1-u^2)/(1+u^2)`, `sin(delta) = 2u/(1+u^2)`.

TRIG-SIGN is the only genuinely analytic input: a sine is transcendental, so no polynomial
argument can give it a sign. The other four are elementary angle laws. With them, section 2
(or section 3) proves the claim for every `delta` with `0 < |delta| < pi/2`.

This is a **smaller** missing rule than the one [h5-mech-k4-lc-01](h5-mech-k4-lc-01.md) names
for Jordan's inequality. LC-01 needs a quantitative lower bound, `sin x >= 2x/pi`; LC-04 needs
only the qualitative sign `sin x > 0`. But it is outside chemlean for the same reason: the
language has no exact wave of a variable, and a sign rule on an interval is not a polynomial
statement. A wave atom with its defining laws and this sign rule belongs in chemlean, with its
part in `certificates.py`, its tests and an ADR, and goes there as a pull request. This leaf
invents no lax rule and does not replace the obligation by a finite sample of angles: the
`example=` entries only witness that each `given` set is consistent, and no computed sine, no
sample and no float enters any claim.

## 5. Joins made by reading (no program checks them)

* **J1.** `X = r cos phi`, `Y1 = r sin phi`, `r2 = X^2 + Y1^2`, and the Pythagorean identity
  `cos^2 phi + sin^2 phi = 1`. The definition, and the standard identity. Taken as `given` in
  the identity theorems.
* **J2.** The double-angle identity `sin 2 theta = 2 sin theta cos theta`. Taken as `given`.
* **J3.** The half-turn parity of `sin` and `cos`. Taken as `given` through `e^2 = 1`.
* **J4.** `cos(delta) > 0` on `|delta| < pi/2`. Taken as `given`.
* **J5.** `sign(sin(delta)) = sign(delta)` on `|delta| < pi/2`. Taken as `given`.
* **J6.** The half-angle parametrisation and `sign(tan(delta/2)) = sign(delta)`. Not used as a
  hypothesis; it explains why section 3 is the polynomial core.

No other join is made. In particular the identity (a) uses only J1 and J2 (J1 for the `(c, s)`
form, J2 for the `sin 2 phi` display), and the sign cases use J2 to J5. Each join is a
`given` of the theorem that uses it, so `--evidence` names every theorem conditional on it.

## 6. Sources, read or not

* [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 5, Prop D(i),
  D(ii). **Read.** The display `s = (r2/2) sin 2 delta`, the threshold, and the sign step.
* Its program `h4-k4-cnew-covariance-and-sign.chem.py`, theorem `X_Y1_is_A_squared_sin_cos` and
  the threshold theorems. **Read.** The identity in the `(c, s)` form.
* [h5-mech-k4-lc-01](h5-mech-k4-lc-01.md) and its program. **Read.** The Jordan chord, the
  exact boundary of `sin`, `cos`, `pi`, `turn`, and the reason a wave of an unknown is refused.
* [h5-mech-k4-lc-02](h5-mech-k4-lc-02.md). **Read.** The numeric factor `2/pi >= 1/2`, and its
  explicit statement that the sign claim is *not* claimed there and is left to this leaf.
* [h5-mech-k4-lc-03](h5-mech-k4-lc-03.md). **Read.** The pattern of an open leaf: a named
  `sorry` for the one certificate, the checked part before it, and `strict_closed = false`.
* chemlean `docs/specs/language.md`, `docs/specs/certificates.md`, `docs/specs/sorry.md`.
  **Read.** The wave surface, the proof steps and rules, and the meaning of `sorry`.
* No outside paper. No float run. The trigonometric identities J1 to J5 are textbook. They are
  quoted, and the checked theorems rest on them as named `given`s: the `(c, s)` identity on J1,
  the `sin 2 phi` display on J1 and J2, and the sign cases on J2 to J5. Only TRIG-SIGN is not a
  textbook identity but an analytic sign rule, and it is the open obligation.

## 7. What is proved, what stays open

**Checked (exact, no float), conditional on the named joins.** The identity `X Y1 = r^2 c s`
from J1, and `r2 = r^2` on the circle; `X Y1 = (r2/2) sin 2 phi` with the double angle J2
carried as a letter; the product `X Y1 = r^2 sd cd` and `X Y1 = (r2/2) sin 2 delta` under the
half-turn parity J3; the three sign cases conditional on J2 to J5; and the polynomial core of
the sign rule in the half-angle parameter.

**Open.** TRIG-SIGN, with J2, J3, J5, J6: an exact symbolic sine and cosine with the sign rule
`sin > 0`, `cos > 0` on `(0, pi/2)` and the elementary angle laws. It cannot be stated in
chemlean, so the sign half of Prop D(ii) is not proved, refuted, or reduced in the prover. The
theorem `the_trigonometric_sign_rule_is_the_open_obligation` is the named gap, and `--sorries`
lists it.

**Effect on the parent.** The parent may use the identity (a) on J1 and J2, two elementary read
joins; with no trigonometric input at all, the `(c, s)` form `X Y1 = r^2 c s` needs only J1. It
may use the sign (b) only on this certificate: the algebra is checked, and the analytic sign
rule is the exact open piece. Together with [h5-mech-k4-lc-02](h5-mech-k4-lc-02.md) (the numeric
Jordan factor) this leaf completes the *algebra* of Prop D(ii) and isolates its *analysis* to one
named rule; it does not close Prop D(ii), and it does not touch the covariance half of
h4-k4-cnew-covariance-and-sign.

## 8. Checks

```text
uv run chemlean three_bodies/leaves/h5-mech-k4-lc-04.chem.py
  not finished (16 theorems; resting 1 on sorry, 10 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-lc-04.chem.py
  one gap: the_trigonometric_sign_rule_is_the_open_obligation (TRIG-SIGN)
uv run ruff check three_bodies/leaves/h5-mech-k4-lc-04.chem.py
  All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k4-lc-04.chem.py
  1 file already formatted
```

The 10 "on assumptions" are the `given` hypotheses of the theorems that carry J1 to J5
(Pythagoras, the double angle, `e^2 = 1`, `cd > 0`, `sd` of a fixed sign, `r > 0`, and the
fixed sign of `delta`). They are hypotheses of conditional theorems, not new axioms. No theorem
rests on `sorry` except the named gap, and no float appears.
