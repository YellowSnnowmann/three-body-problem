# K7 I09: the antiderivative of `cos t |sin t|`

Obligation, from `K7-MICRO-LEDGER.md` row **K7-I09** and the source named sorry
`sorry_integral_of_cos_times_abs_sin` at `h4-k7-clock-lifted-hit.chem.py` line 267:

> Let `F9(t) = (1/2) sin t |sin t|`.  Where `sin t != 0`, `dF9/dt = cos t |sin t|`;
> both sides are 0 at `sin t = 0`.  With FTC2 on `W = [theta0, 2 pi k]` and
> `sin(2 pi k) = 0`,
> `int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|`.

Dependencies named by the task: **K7-A15** (trig rates and the endpoint `sin(2 pi k) = 0`)
and **K7-A06** (FTC part 2).  Both stay joins here; nothing rests on a new rule.

The file `h5-mech-k7-i09a.chem.py` proves one part exactly in chemlean and leaves the
integral itself as the named sorry it already was.  This section says which is which.

Status: **stuck, and the obligation stays open at the machine level.**  The pointwise derivative
identity and the zero at the corner are machine-checked exactly, for every case, with no float.
The integral value is proved by hand below (section 3) from FTC2 and the endpoint, but it cannot
be written in chemlean at all, so the leaf cannot close K7-I09 on its own.  The program carries
the ledger's exact statement as one named `sorry`, and section 4 names the missing certificate.
Nothing is weakened and no assumption is added.

## 1. What chemlean checks exactly

The checker has an exact chain rule, `change(formula, rates)`, and `abs(st)` is
`sqrt(st * st)`.  So the pointwise derivative identity is a rational identity, and the
program proves it:

* `the_antiderivative_has_the_right_derivative`: with `ct * ct + st * st == 1` and
  `st != 0`, and the trig rates `(st, ct), (ct, -st)`,
  `change((1/2) * st * abs(st), rates) == ct * abs(st)`.
  The checker expands the rate as
  `(1/2 st^2 ct + 1/2 ct sqrt(st^2)^2) / sqrt(st^2)`, which is `ct sqrt(st^2) = ct |st|`.
* `the_derivative_agrees_at_st_zero`: `abs(0) == 0` and `ct * abs(0) == 0`, so both sides
  are 0 at the corner.
* `the_endpoint_sine_is_zero_at_whole_turns`: `turn(k).im == 0` for `k = 0, 1, 2, 3`.
  `turn(k)` is the exact point `(cos 2 pi k, sin 2 pi k)`, so this says `sin(2 pi k) = 0`
  at those whole turns.

These are exact.  No float appears.  The `given` hypotheses are `st != 0` and
`ct^2 + st^2 = 1` / `ct^2 = 1`; nothing is weakened.

## 2. Why `st != 0` is the right split

`abs(st)` is `sqrt(st^2)`, and the exact root rule is the rate `(st^2)' / (2 sqrt(st^2))`.
That rate is defined only where `st != 0` (the checker refuses the division otherwise).
At `st = 0` the identity is not a limit statement: `F9` is actually `C1` there, so both
sides are 0.  Section 3 proves that, and it is the join `J-C1`.

## 3. The integral, proved by hand

This is the complete proof of the obligation.  The only inputs are the checked derivative
identity, the join `J-C1` that `F9` is `C1`, the trig rates `J-RATE`, FTC2 (`J-FTC2`,
K7-A06) and the endpoint (`J-TURN`, K7-A15).

**`g` is `C1` with `g'(s) = |s|`.**  Let `g(s) = (1/2) s |s|` on `R`.

* If `s > 0`: `g(s) = s^2/2`, so `g'(s) = s = |s|`.
* If `s < 0`: `g(s) = -s^2/2`, so `g'(s) = -s = |s|`.
* If `s = 0`: the difference quotient is
  `(g(h) - g(0)) / h = ((1/2) h |h|) / h = (1/2) |h|`, which tends to `0 = |0|`.

The pieces agree at `0`, and `s -> |s|` is continuous, so `g` is `C1` on `R` and
`g'(s) = |s|` everywhere.  This is join `J-C1`.

**`F9` is `C1` with `F9'(t) = cos t |sin t|`.**  `F9(t) = g(sin t)` and `sin` is `C1`, so
the chain rule gives

    F9'(t) = g'(sin t) * (sin t)' = |sin t| * cos t = cos t |sin t|,

for every `t`, including where `sin t = 0` (both factors give 0).  This is join `J-RATE`
for `(sin t)' = cos t`.  Together with section 1 this is the whole derivative identity, now
on all of `R` rather than only `sin t != 0`.

**FTC2 on `W`.**  `F9` is `C1` on the closed interval `W = [theta0, 2 pi k]`.  By FTC part 2
(`J-FTC2`, K7-A06),

    int_W cos t |sin t| dt = int_W F9'(t) dt = F9(2 pi k) - F9(theta0).

**The endpoint.**  By `J-TURN` (K7-A15), `sin(2 pi k) = 0` for a whole number of turns `k`.
Hence

    F9(2 pi k) = (1/2) * 0 * |0| = 0,

and

    F9(theta0) = (1/2) sin(theta0) |sin(theta0)|.

**Conclusion.**

    int_W cos t |sin t| dt = 0 - (1/2) sin(theta0) |sin(theta0)|
                          = -(1/2) sin(theta0) |sin(theta0)|.

This proves K7-I09, conditional on the calculus joins `J-C1`, `J-RATE`, `J-TURN`, `J-FTC2`.

## 4. The exact missing certificate in chemlean

The value above is proved by hand because the statement cannot be written in chemlean.  Two
constructs are missing, and the program witnesses both:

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
   `turn` is exact only at exact rational shares of a whole turn, not at a symbolic `theta0`
   or a symbolic `2 pi k`.  This is K7-A15.

Even given (1), the endpoint `sin(2 pi k) = 0` for symbolic `k` would still need (2) or an
integer type with a periodicity rule.  So the missing certificate is the pair
`(integral atom + FTC2 step, exact trig atom)`, not the integral rule alone.

## 5. Status of this leaf

* Pointwise derivative identity `dF9/dt = cos t |sin t|` (and both sides 0 at `st = 0`):
  **checked exactly** in `h5-mech-k7-i09a.chem.py`.
* Endpoint `sin(2 pi k) = 0`: checked exactly at the whole turns `k = 0,1,2,3`; the symbolic
  `k` is the join `J-TURN`.
* The integral value: **proved by hand** in section 3, conditional on `J-C1`, `J-RATE`,
  `J-TURN`, `J-FTC2` (K7-A06, K7-A15).  It remains a named sorry at the machine level because
  chemlean cannot state an integral, so the leaf does not close K7-I09 on its own.

Joins by reading, restated for the leaf index: `J-C1` (`g` is `C1`), `J-RATE` (trig rates),
`J-TURN` (`sin(2 pi k) = 0`), `J-FTC2` (FTC part 2, K7-A06).  No float is used as proof.

## 6. Sources read

* `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, lines 260-268 (the source sorry): read.
* `three_bodies/leaves/K7-MICRO-LEDGER.md`, rows K7-A06, K7-A15, K7-I09: read.
* `three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py`: read; it machine-witnesses the
  same two language boundaries this leaf uses.
* chemlean `docs/specs/language.md` and `docs/specs/certificates.md`: read.
* `src/chemlean/prover.py` (`change`, `Unknown.change`, `__abs__`, `square_root`) and
  `src/chemlean/certificates.py` (`_read_atoms`): read at chemlean commit `4146822`.
