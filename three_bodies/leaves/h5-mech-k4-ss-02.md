# h5-mech-k4-ss-02: the k4 between-section ripple amplitude bound, exact

Leaf of the k4 mechanical pass. It closes one elementary obligation that the source leaves
implicit: the amplitude of the section ripple between the sections. The old gap was split into
two pieces (`the_amplitude_is_largest_at_t_one_quarter` and
`one_plus_c_squared_is_at_most_one_plus_c_squared_the_square`) and never stated as one symbolic
inequality, though it feeds the section-shift leaf (3.4) and the definition of the ripple.

Companion program: [h5-mech-k4-ss-02.chem.py](h5-mech-k4-ss-02.chem.py).

Sources, read:

- [h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.md) sections 7 and 9.
  **Read.** `A0' = -2 (1 + c^2) x y`, `B0' = 2 c (y^2 - x^2)`; the exact identity for
  `A0'^2 + B0'^2`; the sentence "`sqrt(A0'^2 + B0'^2) <= 1 + c^2` with equality at `t = 1/4`",
  and `(1 + c^2) <= (1 + c)^2`. Its program checks the identity and the two separate pieces.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 3, including (3.4).
  **Read.** The between-sections amplitude `(3/8) P0 sqrt(A0'^2 + B0'^2)`, bounded by
  `(3/8) gamma W^3 p^6 (1 + c)^2 (1 + O(p))`.
- `chemlean/docs/specs/language.md`, the sections on `show`, `using`, and `sqrt`. **Read.**
- [h5-mech-k4-ss-01](h5-mech-k4-ss-01.md) sections 1 to 3. **Read.** It proves the identity
  `A0'^2 + B0'^2 = 4 [c^2 + x^2 y^2 (1 - c^2)^2]` for every `x, y, c`; this leaf restates the
  on-circle form and uses it to read off the bound.

No outside paper. No float run.

## 1. The obligation

For reals `c >= 0` and `x^2 + y^2 = 1`, with `A0' = -2 (1 + c^2) x y` and
`B0' = 2 c (y^2 - x^2)`, show

    sqrt(A0'^2 + B0'^2) <= 1 + c^2 <= (1 + c)^2,        (1.1)

and, equivalently, the squared form

    A0'^2 + B0'^2 <= (1 + c)^4.                          (1.2)

The task writes the two squares as `(2 (1 + c^2) x y)^2 + (2 c (x^2 - y^2))^2`. The task's
`B0` is the negative of the source's `B0'`, and likewise `A0'` is the negative of the task's
first factor. Only squares appear, so the two expressions are equal as numbers.

## 2. Statement of what is proved

**Status: proved exactly.** The program checks all of the following, with no `sorry`, no new
rule, no float, and no named join.

- `the_squared_amplitude_identity`: on `x^2 + y^2 = 1`,
  `A0'^2 + B0'^2 = 4 [c^2 + x^2 y^2 (1 - c^2)^2]`.
- `the_squared_amplitude_is_at_most_one_plus_c_squared_squared`:
  `A0'^2 + B0'^2 <= (1 + c^2)^2`.
- `the_amplitude_is_at_most_one_plus_c_squared`:
  `sqrt(A0'^2 + B0'^2) <= 1 + c^2`.
- `one_plus_c_squared_is_at_most_its_square`: `1 + c^2 <= (1 + c)^2` for `c >= 0`.
- `the_squared_amplitude_is_at_most_the_quartic`: `A0'^2 + B0'^2 <= (1 + c)^4`.
- `the_amplitude_is_at_most_the_square`: `sqrt(A0'^2 + B0'^2) <= (1 + c)^2`, which is (1.1).

Each theorem rests only on its own `given` hypotheses, `c >= 0` and `x^2 + y^2 = 1`. The program
reports "6 theorems; resting 6 on assumptions". `--sorries` lists nothing.

## 3. Proof

Write `s = x^2 + y^2` and `t = x^2 y^2`. Expanding the signed definitions,

    A0'^2 = 4 (1 + c^2)^2 t,     B0'^2 = 4 c^2 (y^2 - x^2)^2.

### 3.1 The identity

Since `(y^2 - x^2)^2 = s^2 - 4t`,

    A0'^2 + B0'^2 = 4 (1 + c^2)^2 t + 4 c^2 (s^2 - 4t)
                  = 4 c^2 s^2 + 4 t [ (1 + c^2)^2 - 4 c^2 ]
                  = 4 c^2 s^2 + 4 t (1 - c^2)^2.

On `s = 1` this is `4 [c^2 + t (1 - c^2)^2]`, which the program checks as
`the_squared_amplitude_identity`. This is the source's identity, restated for the signed
coefficients.

### 3.2 The bound by `(1 + c^2)^2`

The two-square certificate. Let `d = x^2 - y^2`. On `s = 1`,

    d^2 = s^2 - 4t = 1 - 4t,

so

    A0'^2 + B0'^2 + (1 - c^2)^2 d^2
        = 4 c^2 + 4 t (1 - c^2)^2 + (1 - c^2)^2 (1 - 4t)
        = 4 c^2 + (1 - c^2)^2
        = (1 + c^2)^2.

The last line is `1 + 2c^2 + c^4`. The middle term `(1 - c^2)^2 d^2` is a square, hence not
below zero, so `A0'^2 + B0'^2 <= (1 + c^2)^2`.

In the program this is the `using=[(1 - c**2) * (x**2 - y**2)]` argument: the prover is given the
formula `(1 - c^2) d` and uses its square. This is a proof-search hint, not an extra hypothesis;
the prover checks the completed-square certificate itself, and the theorem rests on no input but
the two `given` facts.

### 3.3 The root bound by `1 + c^2`

Both sides of `A0'^2 + B0'^2 <= (1 + c^2)^2` are not below zero, the left being a sum of
squares and `(1 + c^2)^2` a square. The prover's rule for a root in a comparison takes
`rest = 1 + c^2` and `part = -sqrt(A0'^2 + B0'^2)`; it checks `rest >= 0` and
`rest^2 - part^2 = (1 + c^2)^2 - (A0'^2 + B0'^2) >= 0`, and then gives
`rest >= |part|`. That is `sqrt(A0'^2 + B0'^2) <= 1 + c^2`. The extraction is checked, not
handed to the reader.

### 3.4 The comparison `1 + c^2 <= (1 + c)^2`

`(1 + c)^2 - (1 + c^2) = 2 c`, not below zero since `c >= 0`. The program checks it as
`one_plus_c_squared_is_at_most_its_square`.

### 3.5 The quartic form

Adding the square `(1 - c^2)^2 d^2` to the gap in (1.2) leaves

    (1 + c)^4 - (A0'^2 + B0'^2) = (1 - c^2)^2 d^2 + 4 c (1 + c + c^2).

Both terms are not below zero: the first is a square, and the second is `4c` times
`1 + c + c^2`, a product of non-negative factors for `c >= 0`. Hence (1.2). The program passes
the square as the formula `(1 - c^2) d` and the second term as the claim
`4 c (1 + c + c^2) >= 0`, which it shows first from `c >= 0`; then it verifies the sum.

### 3.6 The obligation

The same squared gap is used for `sqrt(A0'^2 + B0'^2) <= (1 + c)^2`. The prover's root rule
needs `(1 + c)^2 >= 0` and the squared gap above; it has both. This is
`the_amplitude_is_at_most_the_square`.

Every case of (1.1) and (1.2) is covered: the hypotheses are exactly `c >= 0` and
`x^2 + y^2 = 1`, and no sign of `x` or `y` is assumed.

## 4. Joins made by reading

| Item | Status |
| --- | --- |
| `A0'`, `B0'` definitions, h4 section 7 | read in full |
| identity and the two pieces, h4 section 9 | read in full |
| (3.4) and its use of the amplitude, r3 section 3 | read in full |
| identity for all `x, y, c`, h5-mech-k4-ss-01 | read in full; the on-circle form is restated here |
| sqrt comparison | **checked by the prover's root rule**, not a hand step |

There is no join that a program does not check. The two hypotheses are the task's existing
dependencies. The `using` entries are proof-search hints and claims: the prover checks every one
of them, and none is used as a premise without being shown.

## 5. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k4-ss-02.chem.py
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-ss-02.chem.py
uv run ruff check three_bodies/leaves/h5-mech-k4-ss-02.chem.py
uv run ruff format --check three_bodies/leaves/h5-mech-k4-ss-02.chem.py
```

`chemlean` reports "ok (6 theorems; resting 6 on assumptions)" and prints the program's summary
line. `--sorries` lists nothing. Both ruff commands pass.

## What is not shown

- The sizes `P0 = gamma p^6 W^3 (1 + O(p^2))`, the factor `(3/8) P0` of the amplitude, and the
  `O(p^8)` remainder. This leaf proves the elementary algebraic bound on `sqrt(A0'^2 + B0'^2)`
  only; the sizes belong to the parent leaves and are not touched here.
- The normal-form joins S-NF, S-H, S-band of the parent. None is used. This obligation is
  pointwise in `x, y, c` and depends on nothing but `c >= 0` and `x^2 + y^2 = 1`.
