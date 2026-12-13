# K7 I09: the antiderivative of `cos t |sin t|`

Obligation, from `K7-MICRO-LEDGER.md` row **K7-I09** (line 90) and the source named sorry
`sorry_integral_of_cos_times_abs_sin` at `h4-k7-clock-lifted-hit.chem.py` line 267:

> Let `F9(t) = (1/2) sin t |sin t|`.  Where `sin t != 0`, `dF9/dt = cos t |sin t|`;
> both sides are 0 at `sin t = 0`.  With FTC2 on `W = [theta0, 2 pi k]` and
> `sin(2 pi k) = 0`,
> `int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|`.

Dependencies named by the task: **K7-A15** (trig rates and the endpoint `sin(2 pi k) = 0`)
and **K7-A06** (FTC part 2).  In the ledger both are BLOCKER rows.  This leaf takes the trig
rates as input to `change`; it does not derive them, and it cannot state an integral at all.

## Status

**Stuck, and the obligation stays open at the machine level.**  Three parts are machine-checked
exactly, with no float, each within its stated hypotheses: the pointwise derivative identity
away from `sin t = 0`, the value agreement at `sin t = 0` for a symbolic `st`, and the endpoint
at concrete whole turns.  The
integral value is proved by hand in section 4 from FTC2 and the endpoint, but it cannot be
written in chemlean at all, so the leaf cannot close K7-I09 on its own.  The program carries
the ledger's exact statement as one named `sorry`, and section 5 names the missing
certificate.  Nothing is weakened and no assumption is added.

## 1. What chemlean checks exactly

The checker has an exact chain rule, `change(formula, rates)`, and `abs(st)` is
`sqrt(st * st)`.

* `the_antiderivative_has_the_right_derivative`: with `ct * ct + st * st == 1` and
  `st != 0`, and the trig rates `(st, ct), (ct, -st)`,
  `change((1/2) * st * abs(st), rates) == ct * abs(st)`.
  The checker expands the rate as
  `(1/2 st^2 ct + 1/2 ct sqrt(st^2)^2) / sqrt(st^2)`, which is `ct sqrt(st^2) = ct |st|`.
* `the_two_sides_vanish_where_st_is_zero`: with the symbolic hypothesis `st == 0` and
  `ct * ct + st * st == 1`, both `(1/2) * st * abs(st) == 0` and `ct * abs(st) == 0`.
  This covers every case with `sin t = 0`, not the single value `0 = 0`.  That the derivative
  itself exists at the corner is still `J-C1`; see section 3.
* `the_endpoint_sine_is_zero_at_whole_turns`: `turn(k).im == 0` for `k = 0, 1, 2, 3`.
  `turn(k)` is the exact point `(cos 2 pi k, sin 2 pi k)`, so this says `sin(2 pi k) = 0`
  at those whole turns.  `turn` is exact at every rational share of a whole turn, but a
  symbolic integer `k` is not a chemlean object, so this cannot be one theorem for all `k`.

`K7_I09_assembled` chains these three checked theorems with the named sorry, so the whole
obligation is stated as one theorem.  It rests on the same one sorry and on the `given`
hypotheses of the two conditional parts.

These checks are exact.  No float appears.  The `given` hypotheses are `st != 0` and
`ct^2 + st^2 = 1`; nothing is weakened.

## 2. Why `st != 0` is the right split

`abs(st)` is `sqrt(st^2)`, and the exact root rule is the rate `(st^2)' / (2 sqrt(st^2))`.
That rate is defined only where `st != 0` (the checker refuses the division otherwise).
At `st = 0` the two sides of the derivative identity both take the value `0`, which section 1
checks symbolically.  That the derivative exists at the corner, with value `0`, is not a limit
statement the program can make; it is the join `J-C1`, proved by a difference quotient in
section 3.  So the machine part is the identity away from the corner plus the values at the
corner, and the corner differentiability is read.

## 3. The corner: `F9` is `C1` (join `J-C1`, by hand)

Let `g(s) = (1/2) s |s|` on `R`.

* If `s > 0`: `g(s) = s^2/2`, so `g'(s) = s = |s|`.
* If `s < 0`: `g(s) = -s^2/2`, so `g'(s) = -s = |s|`.
* If `s = 0`: the difference quotient is
  `(g(h) - g(0)) / h = ((1/2) h |h|) / h = (1/2) |h|`, which tends to `0 = |0|`.

The pieces agree at `0`, and `s -> |s|` is continuous, so `g` is `C1` on `R` with
`g'(s) = |s|` everywhere.  This is `J-C1`, and it is a hand join: chemlean has no difference
quotient or limit rule.  Then `F9(t) = g(sin t)` and `sin` is `C1`, so the chain rule gives
`F9'(t) = |sin t| cos t` for every `t`, including where `sin t = 0`.  That the trig rates are
the derivatives of `sin` and `cos` is `J-RATE` (K7-A15).

## 4. The integral, proved by hand

The inputs are the checked derivative identity, `J-C1` (`F9` is `C1`), `J-RATE` (trig
rates), FTC2 (`J-FTC2`, K7-A06) and the endpoint (`J-TURN`, K7-A15).

**FTC2 on `W`.**  `F9` is `C1` on the closed interval `W = [theta0, 2 pi k]`.  By FTC part 2,
`int_W cos t |sin t| dt = int_W F9'(t) dt = F9(2 pi k) - F9(theta0)`.

**The endpoint.**  By `J-TURN` (K7-A15), `sin(2 pi k) = 0` for a whole number of turns `k`.
Hence `F9(2 pi k) = (1/2) * 0 * |0| = 0`, and
`F9(theta0) = (1/2) sin(theta0) |sin(theta0)|`.

**Conclusion.**

    int_W cos t |sin t| dt = 0 - (1/2) sin(theta0) |sin(theta0)|
                          = -(1/2) sin(theta0) |sin(theta0)|.

This proves K7-I09, conditional on the calculus joins `J-C1`, `J-RATE`, `J-TURN`, `J-FTC2`.

## 5. The exact missing certificate in chemlean

The value above is proved by hand because the statement cannot be written in chemlean.  Two
constructs are missing, and the program witnesses both.  These witness theorems are evidence
about the language, not steps of the K7-I09 proof.

1. **An integral term former and an FTC2 rule.**  `integral`, `integrate` and
   `antiderivative` are not names in `chemlean.__all__`, and the certificate atom kinds are
   exactly `unknown`, `root` and `inverse`: reading an `integral` atom fails with
   *"nothing is known of atoms of the kind integral"* (`the_language_has_no_integral_term_former`).
   What is needed in `certificates.py` is a new atom kind `integral` with fields
   `(integrand, lower, upper)`, and a rule that, from a pointwise `change(F, rates) == f`
   identity that holds across an interval and from `F` being `C1`, concludes
   `integral(f, a, b) == F(b) - F(a)` (FTC part 2).  No such step is in the documented rule
   set, so an integral cannot even be formed, let alone checked.  This is K7-A06.
2. **Exact trig at a symbolic angle.**  `sin(t)` and `cos(t)` of an unknown `t` are refused
   with *"not an exact number or quantity"* (`a_wave_of_an_unknown_angle_is_refused`).  So the
   integrand `cos t |sin t|` and the value `(1/2) sin(theta0)|sin(theta0)|` have no formula.
   This is K7-A15.

Even given (1), the endpoint `sin(2 pi k) = 0` for symbolic `k` would still need (2) or an
integer type with a periodicity rule.  So the missing certificate is the pair
`(integral atom + FTC2 step, exact trig atom)`, not the integral rule alone.

## 6. Status of this leaf

* Pointwise derivative identity `dF9/dt = cos t |sin t|` where `sin t != 0`: **checked
  exactly** (`the_antiderivative_has_the_right_derivative`).
* Value agreement at `sin t = 0`: **checked exactly for every such case**
  (`the_two_sides_vanish_where_st_is_zero`).  Corner differentiability is `J-C1`, by hand.
* Endpoint `sin(2 pi k) = 0`: checked exactly at the whole turns `k = 0,1,2,3`
  (`the_endpoint_sine_is_zero_at_whole_turns`); the symbolic `k` is `J-TURN`.
* The integral value: **proved by hand** in section 4, conditional on `J-C1`, `J-RATE`,
  `J-TURN`, `J-FTC2`.  It remains a named sorry at the machine level because chemlean cannot
  state an integral, so the leaf does not close K7-I09 on its own.

Joins by reading, restated for the leaf index: `J-C1` (`g` is `C1`), `J-RATE` (trig rates),
`J-TURN` (`sin(2 pi k) = 0`), `J-FTC2` (FTC part 2, K7-A06).  No float is used as proof.

## 7. Sources read

* `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, lines 260-268 (the source sorry):
  read.
* `three_bodies/leaves/K7-MICRO-LEDGER.md`, rows K7-A06 (line 57), K7-A15 (line 66),
  K7-I09 (line 90): read.
* `three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py`: read; it machine-witnesses the
  same two language boundaries this leaf uses.
* chemlean `docs/specs/language.md` and `docs/specs/certificates.md`: read.
* `src/chemlean/prover.py` (`change`, `Unknown.change`, `__abs__`, `square_root`) and
  `src/chemlean/certificates.py` (`_read_atoms`, `_STEPS`): read at chemlean commit
  `4146822`.

## 8. Checks and files

* `uv run chemlean three_bodies/leaves/h5-mech-k7-i09a.chem.py` ->
  `not finished (7 theorems; resting 2 on sorry, 3 on assumptions)`.  The two resting on
  sorry are the named step and `K7_I09_assembled`, which uses it; the three resting on
  assumptions are the two `given` theorems and the assembled theorem that calls them.
* `uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i09a.chem.py` lists exactly one
  named sorry, `sorry_integral_of_cos_times_abs_sin`, with the ledger's exact statement.
* `uv run ruff check` passes; `uv run ruff format --check` reports the file already formatted.
* Only this `.md` and its `.chem.py` were edited.  The worktree also shows many modified
  `h4-*` files; those changes were there before this leaf and were not touched or committed.
