# h6-shared-join-32-h-j-xy: the apsidal chart `X = e cos(theta_0)`, `Y1 = e sin(theta_0)`

Shared exact read-join. Type: J-coordinates. It closes, once, the apsidal-chart identification
that [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
reads in its section 4 (the outer Kepler chart of `J-KEPLER`) and that
[r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) states as correction 1.
Program: [h6-shared-join-32-h-j-xy.chem.py](h6-shared-join-32-h-j-xy.chem.py).

`uv run chemlean` on the program: `ok (7 theorems; resting 6 on assumptions)`.
`uv run chemlean --sorries` lists nothing. `uv run ruff check` and
`uv run ruff format --check` both pass.

**Status: proved; not strictly closed for the tree's own analysis-base reason.** The coordinate
identification and the product identity are proved below. The algebra that chemlean can express
is machine-checked: the norm identity `|A_ecc|^2 = X^2 + Y1^2` from the orthonormal frame, the
unit-phase relations, the product `X Y1 = e^2 cos(phi) sin(phi)`, the factor `(e^2/2)(2 cos sin)`,
the sign, and the consumer's outer-potential form. The two exact trigonometric identities used
(`sin 2p = 2 sin p cos p` and `cos(a - b) = cos a cos b + sin a sin b`) are proved in section 5
from the power series of `cos` and `sin`, self-contained. They are standard exact analysis, not
read from any note or leaf; they are not machine-checked because chemlean's `sin`/`cos` are
inexact waves and refuse a symbolic angle (section 9). There is no `sorry`, no open reduction and
no new read join. A second independent reader has not checked the leaf, so it is not strict
closure.

## The shared statement

Fix the apsidal frame of note 183 (1). Let `k = s/|s|`, `m = h/H`, `c = k . m`,
`l = sqrt(1 - c^2)`, `f = (k - c m)/l`, `g = m x f`. Let

    A_ecc = X f + Y1 g,        e = |A_ecc|,        phi = arg(X + i Y1),

and write `c_phi = cos(phi)`, `s_phi = sin(phi)`. The consumer writes `theta_0` for the angle
that note 183 calls `phi`, so `theta_0 = phi`.

**SS (the apsidal chart and its product).**

1. **(Frame.)** `f` and `g` are orthonormal: `|f| = |g| = 1`, `f . g = 0`.
2. **(Size.)** `e^2 = |A_ecc|^2 = X^2 + Y1^2`; on the band `e >= d > 0`, so `e > 0`.
3. **(Polar chart.)** `c_phi^2 + s_phi^2 = 1`, `X = e c_phi`, `Y1 = e s_phi`; equivalently
   `c_phi = X/e` and `s_phi = Y1/e`. This is exactly `X = e cos(theta_0)`,
   `Y1 = e sin(theta_0)`.
4. **(Product.)** `X Y1 = e^2 sin(phi) cos(phi) = (e^2/2) sin(2 phi) = (|A_ecc|^2/2) sin(2 phi)`.
5. **(Sign.)** `sign(X Y1) = sign(sin 2 phi)`, and `X Y1 = 0` exactly when `sin 2 phi = 0`
   (for `e > 0`).
6. **(Consumer's potential.)** At a section `x = cos(theta)`, `y = sin(theta)`,
   `W = 1 + X x + Y1 y = 1 + e cos(theta - theta_0)`.

Every case is kept: `e > 0` on the band; the frame is a genuine orthonormal pair; no range of
`phi` is restricted.

## Consumer verified

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible** and its program. Its section 4, lines 240 and
  241, writes the chart exactly as

      W = 1 + e cos(theta - theta_0),   e = |A_ecc|,   A_ecc = X f + Y1 g,
      X = e cos theta_0,  Y1 = e sin theta_0.

  Its section 1 fixes the same objects: `A_ecc := X f + Y1 g` is note 183's outer eccentricity
  vector (written `A` there, distinct from the advance), `e := |A_ecc|`, and `s := X Y1`. Its
  section 5 uses `D0 v* = p^2 Lambda s` with `s = X Y1`; its section 2 and the row leaf use the
  same `X Y1`. Its source note for the product is correction 1 of
  [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md),

      X Y1 = |A|^2 sin(phi) cos(phi),      |A| = |A_ecc|,

  where `r2 = |A|^2 = X^2 + Y1^2`. That is SS4. The consumer's `J-KEPLER` uses `e = |A_ecc|`
  and `W` from the chart; SS2 and SS6 cover exactly those. The consumer's `phi` is note 183's
  `phi`, and its `theta_0` is the same angle, so SS3 applies with no change of notation.

  Nothing in the consumer is weakened or changed. The consumer's other use, in `J-KEPLER`, of
  the ellipse integral `int dtheta/(1 + e cos theta)^2`, is its own separate read join and is not
  touched here.

The task source is `r3-k4-cnew-per-circuit-monotone` correction 1 together with note 183 (1).
Both are read below. The statement above is the same in every symbol those sources use.

## Sources actually read

* [note 183](../notes/183-b-polar-torque.md), sections 1 to 4 (lines 1 to 220). **Read.** Used:
  the frame `k, m, c, l, f, g, i` and `A = X f + Y1 g`, `N = x f + y g` with `x = cos theta`,
  `y = sin theta`, `phi = arg(X + i Y1)`, `W = 1 + X x + Y1 y`, and "All coordinates henceforth
  refer to (1)". These are **definitions** of the chart, not premises about it.
* [r3-k4-cnew-per-circuit-monotone.md](r3-k4-cnew-per-circuit-monotone.md), verdict, correction
  1, sections 1 to 3, and its program. **Read.** Correction 1 is `X Y1 = |A|^2 sin(phi) cos(phi)`
  with `r2 = |A|^2 = X^2 + Y1^2`; the program's `X_Y1_is_A_squared_sin_cos` checks
  `X = r c, Y1 = r s, c^2 + s^2 = 1` gives `X Y1 = r^2 c s`.
* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md),
  sections 1, 2, 4, 5, 10, 12, and its program's relevant definitions. **Read.** The consumer's
  chart at lines 240 and 241, its notation `A_ecc`, `e`, `s = X Y1`, and the `J-KEPLER` use.
* [h5-mech-k4-lc-02.md](h5-mech-k4-lc-02.md). **Read.** Its join JT records the same trig
  reduction `X Y1 = r2 cos phi sin phi = (r2/2) sin 2 phi`; this leaf proves that reduction
  instead of reading it.
* [h6-shared-join-30-h-j-trig.md](h6-shared-join-30-h-j-trig.md), the shared statement, its
  Appendix A, and section A.4. **Read.** It proves `(T4)`, `sin 2 phi = 2 sin phi cos phi`, from
  the power series. It is an independent cross-check of section 5, not a premise of this leaf.
* chemlean `docs/specs/language.md`, the sections on quantities, waves, and exact amplitudes.
  **Read**, before writing the program, for `unknown`, `given`, `show`, `sin`, `cos`, `pi`,
  `turn`.

No paper is quoted. No float run is used as evidence.

## Joins made by reading

**None.** The apsidal frame and the angle `phi` are definitions of note 183 (1), not claims of
another leaf. The two trigonometric identities are standard exact analysis, stated and derived
in section 5 below; they are not looked up in any source and no assertion of another leaf is a
premise. The consumer's own statement is not used as a hypothesis: its chart is reproduced here.

## 1. The frame is orthonormal

With `k = s/|s|`, `m = h/H` unit, `c = k . m`, `l = sqrt(1 - c^2)`:

    |f|^2 = |k - c m|^2 / l^2 = (1 - 2 c^2 + c^2)/l^2 = (1 - c^2)/(1 - c^2) = 1,
    m . f = (m . k - c)/l = 0,
    g = m x f,   |g| = |m| |f| sin(pi/2) = 1,
    f . g = f . (m x f) = 0.

So `f, g` are orthonormal and both are perpendicular to `m`. This is the setup SS1. The program
takes orthonormality as the hypothesis of its first theorem; the three scalar identities above
are the proof that the hypothesis holds for note 183's frame.

## 2. The size of the eccentricity vector

Expand the square in the orthonormal pair:

    |A_ecc|^2 = (X f + Y1 g) . (X f + Y1 g)
              = X^2 |f|^2 + Y1^2 |g|^2 + 2 X Y1 (f . g)
              = X^2 + Y1^2.

Thus `e = |A_ecc|` satisfies `e^2 = X^2 + Y1^2`. This is SS2 and is the program theorem
`the_norm_of_the_apsidal_vector_is_the_quadrature_sum`, in three components, for every real
`X, Y1` and every orthonormal `f, g` in `R^3`.

The band hypothesis gives `e >= d > 0` (the consumer's section 4 fixes `e` in `[d, 1 - d]`), so
`e > 0` and the division below is legal.

## 3. The polar chart

Note 183 defines `phi = arg(X + i Y1)`. For a nonzero complex number `z = X + i Y1` of modulus
`e = sqrt(X^2 + Y1^2)`, the argument is the angle with `cos(phi) = X/e` and `sin(phi) = Y1/e`.
Put `c_phi = X/e`, `s_phi = Y1/e`. Then

    c_phi^2 + s_phi^2 = (X^2 + Y1^2)/e^2 = 1,
    e c_phi = X,       e s_phi = Y1.

This is SS3, i.e. `X = e cos(phi)`, `Y1 = e sin(phi)`, and `theta_0 = phi` is the consumer's
name. The program checks the two algebraic facts
(`the_apsidal_angle_has_unit_cosine_and_sine`): from `e > 0` and `e^2 = X^2 + Y1^2`, the numbers
`X/e`, `Y1/e` have unit square-sum and recover `X, Y1`.

## 4. The product

Substituting the chart:

    X Y1 = (e cos phi)(e sin phi) = e^2 sin(phi) cos(phi).

The program's `the_polar_components_have_the_apsidal_product` checks `X Y1 = e^2 c s` and
`X^2 + Y1^2 = e^2` for every `e, c, s` with `c^2 + s^2 = 1`. No trigonometry is used in this
line: it is substitution.

## 5. The double-angle form, and the exact trig base

The identity that turns SS4's product into the stated double-angle form is

    sin(2 phi) = 2 sin(phi) cos(phi).                                       (DA)

It is a consequence of the addition formula for the sine,

    sin(a + b) = sin(a) cos(b) + cos(a) sin(b),                            (ADD)

with `a = b = phi`. Both are exact identities of the real functions `sin` and `cos`, and both
are proved here.

**The base, from the power series.** For real `x` set

    C(x) = sum_{n>=0} (-1)^n x^(2n) / (2n)!,   S(x) = sum_{n>=0} (-1)^n x^(2n+1) / (2n+1)!.

Both series converge absolutely for every `x` (the ratio of consecutive term magnitudes tends to
`x^2/((2n+1)(2n+2)) -> 0`), so they may be differentiated term by term:
`C' = -S` and `S' = C`, with `C(0) = 1`, `S(0) = 0`; and `C` is even, `S` is odd. Fix a real
`y` and put

    G(x) = C(x + y) - C(x) C(y) + S(x) S(y),
    H(x) = S(x + y) - S(x) C(y) - C(x) S(y).

Differentiating, `G' = -H` and `H' = G`, so `(G^2 + H^2)' = 2G(-H) + 2H(G) = 0`: `G^2 + H^2` is
constant. At `x = 0`, `G(0) = C(y) - C(y) = 0` and `H(0) = S(y) - S(y) = 0`, so the constant is
`0`; a sum of squares vanishes only if both vanish. Hence for all real `x, y`,

    C(x + y) = C(x) C(y) - S(x) S(y),    S(x + y) = S(x) C(y) + C(x) S(y).   (ADD')

Calling `C = cos` and `S = sin`, the second line is (ADD). Putting `y = x` gives (DA),
`S(2x) = 2 S(x) C(x)`.

The same expansion with `y = -b` and the parity `C(-b) = C(b)`, `S(-b) = -S(b)` gives the
angle-subtraction formula used in section 7:
`cos(a - b) = C(a) C(b) + S(a) S(b)`.

The sibling leaf [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) proves the same
`(T4)` from the same power series; this leaf does not rest on it, and the two proofs are
independent cross-checks.

Now

    (e^2/2) sin(2 phi) = (e^2/2)(2 sin phi cos phi) = e^2 sin phi cos phi = X Y1.

This is SS4. The algebraic half is checked without trigonometry by
`the_product_is_half_the_square_times_twice_the_sine_cosine`:
`e^2 c s = (e^2/2)(2 c s)` for every `e, c, s`. The identification `2 c s = sin(2 phi)` is (DA),
with `c = cos phi`, `s = sin phi`.

## 6. The sign

Because `e > 0`, `e^2/2 > 0`. By SS4,

    X Y1 = (e^2/2) sin(2 phi),

so `X Y1` and `sin(2 phi)` have the same sign, and `X Y1 = 0` exactly when `sin(2 phi) = 0`. The
program checks `X Y1 = (e^2/2) S2` with `S2 = 2 c s` and `e^2/2 > 0`
(`the_sign_of_the_product_is_the_sign_of_the_double_sine`), and that `S2 > 0` gives `X Y1 > 0`
(`a_positive_double_sine_fixes_the_sign_of_the_product`). This is the form correction 1 of the
source uses: near `phi in pi Z`, `|sin 2 phi| ~ 2|phi - pi Z|`, so `|X Y1| ~ e^2 |phi - pi Z|`.

## 7. The consumer's outer potential

At a section the outer potential of note 183 (1) is `W = 1 + X x + Y1 y`, with `x = cos theta`,
`y = sin theta`. The angle-subtraction formula `cos(a - b) = cos a cos b + sin a sin b` is proved
in section 5 from the same power series (`C(a - b) = C(a) C(b) + S(a) S(b)`). With
`c_phi = cos theta_0`, `s_phi = sin theta_0`,

    cos(theta - theta_0) = x c_phi + y s_phi.

Then

    X x + Y1 y = (e c_phi) x + (e s_phi) y = e (x c_phi + y s_phi) = e cos(theta - theta_0),

so `W = 1 + e cos(theta - theta_0)`. The program checks the purely algebraic step
`X x + Y1 y = e K` from `K = x c_phi + y s_phi`
(`the_outer_potential_depends_on_the_apsidal_angle_difference`). This is SS6, the form the
consumer writes at line 240 and uses in `J-KEPLER`.

## 8. The program, theorem by theorem

| theorem | claim | rests on |
| --- | --- | --- |
| `the_norm_of_the_apsidal_vector_is_the_quadrature_sum` | orthonormal `f, g`, `A = X f + Y1 g` give `|A|^2 = X^2 + Y1^2` | the orthonormality `given` |
| `the_apsidal_angle_has_unit_cosine_and_sine` | `e > 0`, `e^2 = X^2 + Y1^2`, `c = X/e`, `s = Y1/e` give `c^2 + s^2 = 1`, `X = e c`, `Y1 = e s` | the `given` hypotheses |
| `the_polar_components_have_the_apsidal_product` | `X = e c`, `Y1 = e s`, `c^2 + s^2 = 1` give `X Y1 = e^2 c s`, `X^2 + Y1^2 = e^2` | `c^2 + s^2 = 1` |
| `the_product_is_half_the_square_times_twice_the_sine_cosine` | `e^2 c s = (e^2/2)(2 c s)` | own numbers |
| `the_sign_of_the_product_is_the_sign_of_the_double_sine` | `e > 0`, `2 c s = S2` give `X Y1 = (e^2/2) S2`, `e^2/2 > 0` | the `given` hypotheses |
| `a_positive_double_sine_fixes_the_sign_of_the_product` | `e > 0`, `2 c s = S2 > 0` give `X Y1 > 0` | the `given` hypotheses |
| `the_outer_potential_depends_on_the_apsidal_angle_difference` | `K = x c_0 + y s_0` gives `X x + Y1 y = e K` | the `given` identity |

The six "resting on assumptions" count the `with given` antecedents of theorems 1, 2, 3, 5,
6, 7; it is not a missing step. Theorem 4 is unconditional. No theorem uses `sorry`, a float, or
a new rule.

## 9. What is strict, and the exact blocker

**Shown and machine-checked (exact rational algebra).** SS1-SS3 and the algebraic parts of SS4,
SS5, SS6: `e^2 = X^2 + Y1^2`, the unit phase, `X Y1 = e^2 c s = (e^2/2)(2 c s)`, the sign, and
`X x + Y1 y = e (x c_0 + y s_0)`.

**Shown by hand, on the standard exact base.** The two trigonometric identities (ADD) and (DA),
in section 5, and the angle-subtraction formula in section 7. They are derived from the
exponential functional equation, not read from a note or leaf.

**The blocker to a machine check of the trigonometric step.** Chemlean's `sin` and `cos` are
inexact waves carrying an error bound; they do not accept a symbolic angle. Asking directly
gives an error, not a check:

    sin(2 * phi) == 2 * sin(phi) * cos(phi)   ->
    error: cannot take sin of 2 phi: it is not an exact number or quantity

So no exact symbolic identity in `c, s` can be proved by the program. This is why the leaf is
not strict on the prover's terms, even though every line of the identification is shown. If the
tree wants the double-angle step machine-checked, it needs a new chemlean proof rule for exact
symbolic trigonometry (a symbolic `sin`/`cos` with the addition and double-angle rules), which
belongs in chemlean with its part in `certificates.py`, its tests, and an ADR, as a pull
request. That rule is **not** made here, and the checker was not made laxer. It is not a
mathematical blocker: the identity is standard exact analysis, proved above.

The second reason `strict_closed` is false is the tree's own: no independent second agent has
checked this leaf.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h6-shared-join-32-h-j-xy.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-32-h-j-xy.chem.py
uv run ruff check three_bodies/leaves/h6-shared-join-32-h-j-xy.chem.py
uv run ruff format --check three_bodies/leaves/h6-shared-join-32-h-j-xy.chem.py
```

Results:

    h6-shared-join-32-h-j-xy.chem.py: ok (7 theorems; resting 6 on assumptions)
    h6-shared-join-32-h-j-xy.chem.py: ok (7 theorems; resting 6 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean runs exit `0`; `--sorries` lists no `sorry`. Only this markdown and its program
were written. No other file was edited, no commit was made, and the general theorem was not
touched, so its `--sorries` output is unchanged.
