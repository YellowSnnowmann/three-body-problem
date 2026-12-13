# h5-mech-k3-k7-i14: integration by parts for `M1`

Obligation **K7-I14** in [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), the named sorry
`sorry_integration_by_parts_for_M1` at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 287, used by
[h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) section 6.3, equation (21):

> Let `W = [theta0, 2 pi k]` and let `e = e(theta)` be `C^1` on `W`, with
> `e(theta0) = e0` and `sin(2 pi k) = 0`. Then
>
>     M1 = int_W (e - e0) cos t dt = - int_W (de/dt) sin t dt.

Program: [h5-mech-k3-k7-i14.chem.py](h5-mech-k3-k7-i14.chem.py).

**Status: complete hand proof; machine-checked reduction to the certificate layer.**
The program checks the pointwise product rule, both boundary values, their
cancellation, `sin(2 pi k) = 0` at `k = 0, 1, 2, 3`, and — as one theorem — the
whole analytic reduction: from FTC part 2, the two vanishing boundary values, and
linearity, the two integrals sum to zero and the conclusion `A = -B` follows. That
reduction is now checked, not joined. What remains is only the certificate layer
that would let an integral be written at all: chemlean has no definite-integral
term former, no FTC part 2 certificate, and no linearity certificate, so the
reduction's hypotheses cannot be *stated* as terms. That layer is the single named
`sorry`. Section 5 states it precisely. No claim is weakened, no axiom is added, no
hand join is hidden, and no float is used as proof. Strict closure is **not** met:
one `sorry` remains for the certificate layer, and the reading joins below are
unshown by the program.

**Joins by reading (no program checks them):**

* **K7-A09, the product rule** read through `change`: the rate operator gives the
  derivative of the formula `(e - e0) sin t` once the rates of `e` and of `sin t`
  are declared.
* **The reduction's hypotheses mean the certificates.** The checked reduction reads
  `int_W F' = F(b) - F(a)` as FTC part 2 (K7-A06); `F(b) = 0` and `F(a) = 0` as the
  boundary values; and `int_W F' = A + B`, with `A = int_W (e - e0) cos t` and
  `B = int_W (de/dt) sin t`, as linearity. The program checks that these imply
  `A = -B`; it cannot certify that the integrals exist as terms.
* **K7-A15, the trig circle**: `(sin t)' = cos t`, `(cos t)' = -sin t`, and
  `sin(2 pi k) = 0` for a whole number `k` (the program checks only `k = 0..3`; for
  every other `k` the obligation supplies `sin(2 pi k) = 0` as a hypothesis).
* **Names**: `st = sin t`, `ct = cos t`, and `e0` is the constant `e(theta0)`.

## 1. The exact statement and its hypotheses

Let `e` be `C^1` on the closed interval `W = [theta0, 2 pi k]`, let `e(theta0) = e0`,
and let `k` be a whole number with `sin(2 pi k) = 0`. Then

    M1 := int_W (e - e0) cos t dt = - int_W (de/dt) sin t dt.

Nothing else is assumed. In particular `e` need not be positive, bounded away from
zero, or periodic; `e0` is just the value at the lower end. The order of the ends
does not matter: the integral is oriented, and the argument below gives
`F(2 pi k) - F(theta0) = 0` whichever of the two endpoints is larger. (In the
source, `k` is the least integer with `2 pi k > theta(0)`, so `2 pi k > theta0`.)

## 2. The proof, in full

**The primitive.** Put

    F(t) = (e(t) - e0) sin t,     t in W.

`e` is `C^1` on `W`, the constant `e0` is `C^1`, `sin` is `C^1`, and a product of
`C^1` functions is `C^1`. So `F` is `C^1` on `W`.

**Its derivative.** By the product rule (K7-A09) and `(sin t)' = cos t` (K7-A15),
for every `t` in `W`,

    F'(t) = (de/dt)(t) sin t + (e(t) - e0) cos t.                                (1)

This is the complete derivative obligation. The program checks exactly this
identity, written with `st = sin t`, `ct = cos t`, `edot = de/dt` and the declared
rates `de/dt = edot`, `dst/dt = ct`, `dct/dt = -st`, with `e0` fixed:
`change((e - e0) st, [(e, edot), (st, ct), (ct, -st)]) == (e - e0) ct + edot st`.
`change` is the exact rate operator, so the check is a rational identity, not a
measurement or a finite-difference approximation.

**FTC part 2.** `F` is `C^1` on the closed interval `W`, so (K7-A06)

    int_W F'(t) dt = F(2 pi k) - F(theta0).                                       (2)

**The boundary term vanishes.** At the lower end,

    F(theta0) = (e(theta0) - e0) sin(theta0) = (e0 - e0) sin(theta0) = 0,        (3)

using `e(theta0) = e0`. At the upper end,

    F(2 pi k) = (e(2 pi k) - e0) sin(2 pi k) = (e(2 pi k) - e0) * 0 = 0,         (4)

using the hypothesis `sin(2 pi k) = 0`. Hence

    int_W F'(t) dt = 0 - 0 = 0.                                                   (5)

The program checks (3) as `boundary_term_vanishes_at_theta0`, (4) as
`boundary_term_vanishes_at_two_pi_k`, and their combination `F(b) - F(a) = 0` as
`boundary_terms_cancel`.

**Split the integral.** Linearity of the definite integral and (1) give

    int_W F'(t) dt = int_W (de/dt) sin t dt + int_W (e - e0) cos t dt.             (6)

**Conclusion.** By (5) the sum on the right of (6) is `0`. Writing `A` for the
second integral and `B` for the first, `A + B = 0` gives `A = -B`, that is

    int_W (e - e0) cos t dt = - int_W (de/dt) sin t dt.

The program checks the whole chain (2)-(5)-conclusion as one theorem,
`by_parts_reduction_from_ftc2_and_linearity`: from `int_W F' = F(b) - F(a)`,
`F(b) = 0`, `F(a) = 0`, and `int_W F' = A + B`, it derives `A = -B`. The
hypotheses of that theorem are exactly (2), the boundary values (3)-(4), and the
split (6); only their existence as integrals is outside the language.

This is a complete proof. It uses only the product rule, `(sin t)' = cos t`,
FTC part 2, linearity, and the two endpoint facts. No case is dropped, no bound is
needed, and the argument covers every `C^1` `e` and either order of the ends.

## 3. What the program checks exactly

| theorem | statement | how |
| --- | --- | --- |
| `product_rule_for_the_boundary_primitive` | `d/dt ((e - e0) st) = (e - e0) ct + edot st` | `change`/`show`, exact, unconditional |
| `boundary_term_vanishes_at_theta0` | `e_a = e0` gives `(e_a - e0) st_a = 0` | exact, from `given(e_a == e0)` |
| `boundary_term_vanishes_at_two_pi_k` | `st_b = 0` gives `(e_b - e0) st_b = 0` | exact, from `given(st_b == 0)` |
| `boundary_terms_cancel` | both give `F(b) - F(a) = 0` | exact, from both `given`s |
| `by_parts_reduction_from_ftc2_and_linearity` | `int F' = F(b)-F(a)`, `F(b)=0`, `F(a)=0`, `int F' = A + B` give `A = -B` | exact, from the four `given`s of FTC2, the boundary, and linearity |
| `endpoint_sine_vanishes_at_whole_turns` | `sin(2 pi k) = 0` at `k = 0, 1, 2, 3` | `turn(k).im == 0`, exact |
| `the_language_has_no_integral_term_former` | six integral names absent from `__all__` and `dir`; `integral`/`area`/`quadrature` atoms refused | name absence plus `_read_atoms` refusal |
| `waves_of_a_symbolic_angle_are_refused` | `sin(unknown)` and `cos(unknown)` are refused | both raise "not an exact number or quantity" |
| `sorry_integration_by_parts_for_M1` | the missing definite-integral certificate layer | named `sorry`, stated below |

Check output, exact:

```text
$ uv run chemlean three_bodies/leaves/h5-mech-k3-k7-i14.chem.py
three_bodies/leaves/h5-mech-k3-k7-i14.chem.py: not finished (9 theorems; resting 1 on sorry, 4 on assumptions)
$ uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-i14.chem.py
three_bodies/leaves/h5-mech-k3-k7-i14.chem.py: not finished (9 theorems; resting 1 on sorry, 4 on assumptions)
  three_bodies/leaves/h5-mech-k3-k7-i14.chem.py:222: theorem 'sorry_integration_by_parts_for_M1'
    to show: a definite-integral term former with FTC part 2, linearity, and symbolic sin/cos, for an arbitrary C^1 e
$ uv run ruff check three_bodies/leaves/h5-mech-k3-k7-i14.chem.py
All checks passed!
$ uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-i14.chem.py
1 file already formatted
```

The four "on assumptions" are the two single-end boundary theorems, their
combination, and the reduction theorem; their `given`s are exactly the hypotheses
of the obligation and of the certificates it consumes. The product-rule theorem,
the whole-turn sine theorem, and the two language witnesses are unconditional. The
single `sorry` is the certificate layer.

## 4. Why the integral equality is not checked

Chemlean's checker works with exact rational formulas in unknowns (`unknown`,
`root`, `inverse`). A derivative at a point can be checked because `change` is a
rational identity in the unknowns and their declared rates. A definite integral is
not such an identity, and the language has no term former for it:

* `integral`, `integrate`, `antiderivative`, `quadrature`, `primitive`, and `area`
  are absent from the public surface `chemlean.__all__` and from `dir(chemlean)`, so
  a program cannot even name `int_W (e - e0) cos t dt`, let alone equate it to
  something. The certificate atom reader agrees: `_read_atoms` refuses an atom of the
  kind `integral`, `area`, or `quadrature` ("nothing is known of atoms of the kind
  ..."), so the term cannot be smuggled in as an atom either.
* `sin` and `cos` accept an exact number or quantity, not an unknown angle. So
  `sin(t)` and `cos(t)` at the integration variable, and `sin(2 pi k)` for a
  symbolic `k`, cannot be built as terms. `turn(k).im` is exact only at concrete
  whole turns, which is why the program checks `k = 0, 1, 2, 3` and not all `k`.

The library program `calculus` (`src/lib/foundations/calculus.chem.py`) does have
`integral(f, start, end)` and `fundamental_theorem(f, start, end)`, but neither
carries this obligation. `integral` evaluates a **concrete callable** returning a
numeric Taylor series around a point, piece by piece, and returns a number (a
`Quantity`) with a guaranteed numeric bound on the omitted tail. `fundamental_theorem`
is a `@law` checked by `agrees`, that is, by numeric agreement within bounds. Both
need concrete coefficients and concrete endpoints. Here `e` is an arbitrary `C^1`
function with no formula, `k` is symbolic, and the claim is an exact identity for
every such `e`. A finite collection of numeric instances would be a reduction or a
sample, not a proof of the universal statement, and the task forbids either.

## 5. The precise missing certificate

The single missing certificate is a **definite-integral construct** in
`src/chemlean/certificates.py` (and its reading in `witness.py`):

1. **An `integral` atom**, `int(f, a, b)`, a real-valued term of the certificate
   language, along the lines of the existing `unknown`, `root`, and `inverse`
   atoms. It must carry the oriented-interval convention: `int_a^b = -int_b^a`
   and `int_a^a = 0`.
2. **FTC part 2 (K7-A06).** From a checked pointwise rate identity
   `change(F, [(x, 1), ...]) == f`, with `F` known `C^1` on `[a, b]`, conclude
   `int(f, a, b) == F(b) - F(a)`. This is the only step that turns the checked
   derivative (1) into an integral value.
3. **Linearity.** `int(f + g, a, b) == int(f, a, b) + int(g, a, b)` and
   `int(c * f, a, b) == c * int(f, a, b)` for an exact constant `c`.
4. **Symbolic trig (K7-A15).** `sin` and `cos` of a variable, with the exact
   derivatives `(sin)' = cos` and `(cos)' = -sin`, and `sin(2 pi k) == 0` for a
   symbolic whole number `k`, so that the integrands and the endpoint value are
   formulas rather than names.

With (1)-(3) and the already-checked product rule and boundary arithmetic, the
proof of section 2 composes exactly, and the composition is itself machine-checked:
`by_parts_reduction_from_ftc2_and_linearity` takes `int_W F' = F(b) - F(a)` (this is
(2)), `F(b) = 0`, `F(a) = 0` (this is (3)-(4)), and `int_W F' = A + B` (this is (6))
as its four hypotheses and derives `A = -B`, which is the obligation. So the
reduction is no longer a join: only the existence of the integrals as terms is
outside the language. Integration by parts then *is* a derived rule here (product
rule plus FTC2 plus linearity); a separate primitive by-parts rule is not needed,
and the smallest missing layer is (1)-(3) together with the trig layer (4). Until
that certificate exists, the obligation is open at the machine level and is recorded
as the named `sorry`, which now stands for exactly the certificate layer:

    sorry_integration_by_parts_for_M1

## 6. Dependencies, and what is not used

* The ledger row K7-I14 lists `A06, A09, A15, D10`. This leaf uses **A06** (FTC2),
  **A09** (product rule), and **A15** (trig circle and `sin(2 pi k) = 0`).
* **D10** is the later bound `sup |de/dt| <= 4.113 lambda`, consumed by the
  downstream correlation bound; it is not part of the identity and is not used here.
* **K7-A07** (Leibniz, differentiation under an integral sign) is **not** used:
  integration by parts here is the product rule plus FTC2.
* The scalar consequence `|M1| <= 19.22 lambda` is checked in
  `h5-k7-correlation-bound` and is not repeated here. This leaf proves only the
  identity that the bound consumes.

## 7. Status, and what a second reader must check

* Pointwise product rule and boundary arithmetic: **checked exactly**.
* `sin(2 pi k) = 0`: checked at `k = 0, 1, 2, 3`; for other `k` it is the join
  K7-A15 and is written as a hypothesis (`st_b == 0`) in the boundary theorems.
* The analytic reduction from FTC2 plus the boundary plus linearity to the
  conclusion `A = -B`: **checked exactly**, as
  `by_parts_reduction_from_ftc2_and_linearity`.
* The integral equality itself: **proved by hand** in section 2. It stays a named
  `sorry` only because the language cannot form an integral, so the reduction's four
  certificate hypotheses cannot be stated as terms.
* Strict closure (no `sorry`, no read join, no open reduction) is **not** met: the
  certificate layer is missing.

A second reader must (i) confirm the product-rule identity is the derivative of
`F` under exactly the stated rates; (ii) confirm the two endpoint evaluations and
that neither uses anything beyond `e(theta0) = e0` and `sin(2 pi k) = 0`;
(iii) confirm that the four hypotheses of `by_parts_reduction_from_ftc2_and_linearity`
are exactly FTC2, the two boundary values, and linearity, and that no boundedness,
positivity, or periodicity of `e` is silently used; and (iv) confirm that the
missing certificate layer of section 5 is the smallest one, not a weakening.

## 8. Sources

* [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) section 6.3, equation
  (21) and the paragraph "The sharp bound on `M1`": **read**. It states the
  by-parts step and its vanishing boundary, and names
  `sorry_integration_by_parts_for_M1`.
* [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) lines 283-290:
  **read** (the source `sorry`).
* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), rows K7-A06, K7-A09, K7-A15, K7-I14:
  **read**.
* [h5-mech-k7-i14.md](h5-mech-k7-i14.md) and
  [h5-mech-k3-k7-d09-rem.md](h5-mech-k3-k7-d09-rem.md): **read** as the model for
  the derivative-checked, integral-open split. This leaf does not copy their
  conclusions; it re-derives the identity and states the certificate afresh.
* chemlean `docs/specs/language.md` and `docs/specs/every-case.md`: **read**.
* chemlean `src/chemlean/prover.py` (`change`, `Unknown.change`),
  `src/chemlean/__init__.py` (`__all__`), and `src/chemlean/certificates.py`
  (`_read_atoms`, the three atom kinds): **read**.
* chemlean `src/lib/foundations/calculus.chem.py`: **read**. Its `integral` is a
  numeric area with a bound for a concrete callable and its `fundamental_theorem`
  a numeric `@law`; neither is a symbolic certificate for an arbitrary `C^1` `e`.
* No paper is quoted, and nothing rests on an unread source.
