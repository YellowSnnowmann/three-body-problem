# h5-mech K7-I10a: the sign-split primitive of cos^2 t |sin t|

Lemma `h5-mech-k7-i10a`, row K7-I10 of the [K7 micro ledger](K7-MICRO-LEDGER.md). It supplies
the last integral input to **(6.3b)** of [h4-k7-clock-lifted-hit](h4-k7-clock-lifted-hit.md):
for a window `W` inside `[0, 2 pi]`,

    int_W cos^2 theta |sin theta| dtheta <= 4/3.

Checks: [h5-mech-k7-i10a.chem.py](h5-mech-k7-i10a.chem.py).

**Status: reduced, with the antiderivative step proved exactly; the integral statement is open,
blocked by the prover and not by the mathematics.** `strict_closed = false`. chemlean has no
term former for an integral, so no theorem can say `int_a^b f`. The program proves the two
sign-split derivative identities, the seam match at `st = 0`, the nonnegativity of the
integrand, the exact endpoint arithmetic and the final `part <= whole = 4/3` step. The two
statements that need an integral are named `sorry`, each with the exact missing certificate.
This leaf is not closed.

## 1. The obligation

Exact statement, from the task and from `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`
line 274:

> Where `st >= 0`, `d/dt(-ct^3/3) = ct^2 st = ct^2 |st|`; where `st <= 0`,
> `d/dt(ct^3/3) = ct^2 |st|`. By the symmetry `t -> 2 pi - t` and FTC2/additivity,
> `int_0^{2 pi} cos^2 t |sin t| dt = 2 int_0^pi cos^2 t sin t dt = 2 [-cos^3 t/3]_0^pi = 4/3`,
> hence `<= 4/3` on any subinterval.

The old `sorry` is `sorry_integral_of_cos_squared_times_abs_sin`.

## 2. What is checked

All numbers are exact rationals. No float is used.

| theorem | exact statement |
| --- | --- |
| `positive_half_has_the_stated_primitive` | `ct^2 + st^2 = 1` and `st >= 0` give `change(-ct^3/3, rates) = ct^2 |st|` |
| `negative_half_has_the_stated_primitive` | `ct^2 + st^2 = 1` and `st <= 0` give `change(ct^3/3, rates) = ct^2 |st|` |
| `the_two_halves_meet_in_derivative_at_the_seam` | `st = 0` gives the same derivative `ct^2 |st| = 0` from both halves |
| `the_integrand_is_not_below_zero` | `ct^2 |st| >= 0` for every `ct`, `st` (no hypothesis) |
| `the_primitive_takes_the_endpoint_values` | `-cos^3 t/3` is `1/3` at `pi` and `-1/3` at `0` |
| `the_endpoint_difference_is_two_thirds` | `1/3 - (-1/3) = 2/3` |
| `twice_the_half_period_is_four_thirds` | `2 * 2/3 = 4/3` (no hypothesis) |
| `a_nonnegative_part_is_at_most_the_whole` | `0 <= part <= whole = 4/3` gives `part <= 4/3` |

The rates below `change` are `[(st, ct), (ct, -st)]`, that is `st' = ct` and `ct' = -st`.
`change` is the exact chain rule for a polynomial in unknowns (`src/chemlean/prover.py`); it is
not a derivative of a function. With `st >= 0`, `abs(st)` is `sqrt(st^2)` and the checker
rewrites it to `st`; with `st <= 0` it rewrites it to `-st`. The algebra is then

    d/dt(-ct^3/3) = -ct^2 ct' = -ct^2 (-st) = ct^2 st = ct^2 |st|   (st >= 0),
    d/dt( ct^3/3) =  ct^2 ct' =  ct^2 (-st) = ct^2 |st|              (st <= 0).

The theorem is not vacuous. In a scratch copy I asked chemlean for the wrong sign on each
side: `change(-ct^3/3) = -ct^2 st` under `st >= 0`, and `change(ct^3/3) = ct^2 st` under
`st <= 0`. Each was refused (`2 ct^2 st == 0` and `-2 ct^2 st == 0` cannot be shown for every
case). I also asked for `abs(st) == st` under `st <= 0`, which was refused with the counterexample
`st = -1, ct = 0`. So the prover is not silently reading `abs(st)` as `st`.

The endpoint values `cos 0 = 1` and `cos pi = -1` are quoted as exact rationals
(`COS_AT_ZERO`, `COS_AT_PI`, from K7-A15). The program checks only the arithmetic that follows
from them. It does not prove those two values.

## 3. What is open, and the precise missing certificate

**The missing rule.** A definite-integral term former `int_a^b f` for a formula `f` in the
symbols, with

1. FTC part 2: if `F' = f` on `[a, b]` then `int_a^b f = F(b) - F(a)`;
2. additivity: `int_a^b f + int_b^c f = int_a^c f`;
3. monotonicity for a nonnegative integrand: if `f >= 0` on `[a, b]` then `int_a^b f >= 0`,
   hence a subinterval's integral is at most the whole period's;
4. the substitution `t -> 2 pi - t`, with `cos^2(2 pi - t) = cos^2 t` and
   `|sin(2 pi - t)| = |sin t|`.

This is item 1 of section 6 of [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md), the single
blocker of the lifted branch. Chemlean provably has none of it: `change` differentiates a
formula but cannot form an integral, and `certificates.py` has no integral step. The source
proof [no-integral-rule](h4-k7-clock-no-integral-rule.md) records the same boundary.

**What the two `sorry`s stand for.** They are exactly the two statements that use the missing
rule. Neither is a weakened form of the obligation.

| sorry | exact statement | why it is needed |
| --- | --- | --- |
| `sorry_full_period_integral_of_cos_squared_times_abs_sin` | `int_0^{2 pi} cos^2 t |sin t| dt = 4/3` | substitution `t -> 2 pi - t`, then FTC2 on `[0, pi]`, then the checked endpoint arithmetic |
| `sorry_subinterval_integral_is_at_most_four_thirds` | `int_a^b cos^2 t |sin t| dt <= 4/3` for `0 <= a <= b <= 2 pi` | additivity and monotonicity for the nonnegative integrand, then the checked `part <= whole = 4/3` step |

So the chain of I10 is: the derivative identities (checked), the sign split (checked, two
cases), the value at the ends (checked), the doubling (checked), and the definite-integral
steps (missing certificate). The obligation is left open at the tool boundary, in the same way
as the other integral rows K7-I01..I18. Nothing in the three-body argument is weakened: the
consuming bound is still `<= 4/3`.

## 4. Joins by reading

These are the joins that no program checks. They are also listed at the top of the `.chem.py`.

* **J1 (the only join of the proved identities).** `st` and `ct` are `sin t` and `cos t`, and
  the declared rates `st' = ct`, `ct' = -st` are their derivatives. This is K7-A15.
  Chemlean's `sin` and `cos` carry error bounds and cannot appear in an exact symbolic
  identity, so the link from the functions to the unknowns is by reading, not by the prover.
  What is machine-checked is the exact algebraic consequence of those rates.
* **J2 (the case split).** Every real `st` satisfies `st >= 0` or `st <= 0`; at `st = 0` both
  halves give derivative `0 = ct^2 |st|`. The program proves each half and the seam; the fact
  that the two halves cover every `t` is the order of the reals. No program is needed, and none
  is claimed.
* **J3 (the missing dependency, not a join).** The definite-integral certificate of section 3.
  It is missing from the prover. It is named as two `sorry`s, not assumed as an axiom and not
  hidden in a hypothesis.

## 5. Sources, and what was read

* [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 274 and
  [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) sections 6.3a-6.3b: **read**. The
  `sorry` and the use of `<= 4/3` in (6.3b) are from there. The `.md` quotes the bound and does
  not prove it.
* [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) row K7-I10 and section 3.4 of
  [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md): **read**. They give the exact statement and
  the classification `NONE: no integral construct`.
* [h5-k7-correlation-bound.chem.py](h5-k7-correlation-bound.chem.py): **read**. It consumes I10
  in the arithmetic of the sharp bound; it does not prove I10.
* `chemlean/docs/specs/language.md` (the `change` rule, `sin`/`cos` error bounds, `sorry`,
  `given`/`show`): **read**.
* `chemlean/src/chemlean/prover.py` (`change`, `Unknown.__abs__`, `square_root`): **read**, to
  confirm that `change` is a chain rule and that `abs(st)` is `sqrt(st^2)` rather than a
  silent rewriting.
* No external paper was used. No source rests on an unread work.

## 6. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k7-i10a.chem.py
# not finished (10 theorems; resting 2 on sorry, 4 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i10a.chem.py
# lists exactly the two sorries named in section 3

uv run ruff check three_bodies/leaves/h5-mech-k7-i10a.chem.py
# All checks passed!

uv run ruff format --check three_bodies/leaves/h5-mech-k7-i10a.chem.py
# 1 file already formatted
```

The four "on assumptions" theorems are the two sign halves, the seam theorem and the
`part <= whole` consequence. Their `given` hypotheses are the domain hypotheses of the lemma;
the `example` in each is a witness that the hypotheses are satisfiable, not an assumption. No
unproved step is hidden in them.

**What a second reader must confirm.** (i) That the declared rates are the trig derivatives
(J1). (ii) That `st >= 0` and `st <= 0` really do cover every `t`, including the seam. (iii)
That the definite-integral certificate of section 3 is the only missing rule, and that the two
`sorry` statements are exactly the uses of it. This leaf is not closed, and it does not claim
to be.
