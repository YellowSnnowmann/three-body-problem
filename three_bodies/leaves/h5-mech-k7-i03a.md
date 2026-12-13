# h5-mech-k7-i03a: the derivative and boundary kernel of `int |cos| = 4` and `int cos = 0`

Serves core `k7-clock`, row **K7-I03** of
[K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md). Kind: mechanical split of an analytic obligation; not
itself the obligation.

Status: **stuck — the prover cannot express the definite integral.** The polynomial, sign and
boundary-arithmetic kernel is proved exactly, with no float and no axiom. The two integral
equalities are left open as two named `sorry`s, and §5 gives the precise missing certificate. This
leaf does **not** close K7-I03 and does not claim to. `uv run chemlean` says "not finished
(12 theorems; resting 3 on sorry, 8 on assumptions)".

Joins by reading (no program checks these; also listed at the top of the companion program):

* **J1.** `st` and `ct` are `sin t` and `cos t`. In `change` they are separate unknowns. Their rates
  `dst/dt = ct`, `dct/dt = -st`, and the circle relation `ct^2 + st^2 = 1` are **K7-A15**. The file
  checks what those rates force; it does not derive the trig derivatives.
* **J2.** The sign of `cos t` on each of the four intervals — `>= 0` on `[0, pi/2]` and
  `[3 pi/2, 2 pi]`, `<= 0` on `[pi/2, pi]` and `[pi, 3 pi/2]` — is a trig fact. It is part of
  **K7-A15** and is not derived here.
* **J3.** `|ct|` is represented by an atom `act` with `act >= 0` and `act^2 = ct^2`. On the
  nonnegative piece it equals `ct`; on the nonpositive piece it equals `-ct`. That identification
  is the definition of absolute value, not an analytic input; given `act >= 0`, `act^2 = ct^2`
  and the sign of `ct`, the equalities `act = ct` and `act = -ct` are checked exactly in §3.
* **J4.** The endpoint values `sin(0) = 0`, `sin(pi/2) = 1`, `sin(pi) = 0`, `sin(3 pi/2) = -1`,
  `sin(2 pi) = 0` are hypotheses (`given`) of the boundary theorem. They are **K7-A15**, not proved
  here.
* **J5.** Reading `t` as the eccentric-anomaly angle, and `st`, `ct` as its sine and cosine, is the
  lifted-hit leaf's setup, not re-derived here.
* **J6.** `pi` is not an exact constant of chemlean. The program never needs its value: the quarter
  turns enter only through the A15 endpoint values of J4. Naming those angles `pi/2` and so on is
  part of J4.
* **J7.** The interval-to-antiderivative linkage: on `[0, pi/2]` and `[3 pi/2, 2 pi]` the integrand
  `|cos t|` is `cos t = d(st)/dt`; on `[pi/2, pi]` and `[pi, 3 pi/2]` it is
  `-cos t = d(-st)/dt`. Turning those four sign facts and the two derivatives into four integrals
  and adding them is A06's additivity at `pi/2`, `pi`, `3 pi/2` together with FTC2 on each piece.
  The boundary differences A06 produces are checked in §3; the integrals themselves cannot be
  written, so the linkage stays a join, not a theorem.
* No source was quoted without being read. The source proof
  ([h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py), line 261, and its `.md`) was
  read. The ledger rows K7-I03, K7-A05, K7-A06 and K7-A15 were read. The companion witnesses
  [h5-mech-k7-a05.md](h5-mech-k7-a05.md) and [h5-mech-k7-a06.md](h5-mech-k7-a06.md) were read and
  agree that one integral term former is the shared missing certificate.

## 1. What the row asks

K7-I03 of the ledger is

```
int_0^{2 pi} |cos t| dt = 4   and   int_0^{2 pi} cos t dt = 0.
```

The intended elementary proof, and the route this leaf follows, is the sign split:

* on `[0, pi/2]` and `[3 pi/2, 2 pi]`, `cos t >= 0`, so `d(sin t)/dt = cos t = |cos t|`;
* on `[pi/2, pi]` and `[pi, 3 pi/2]`, `cos t <= 0`, so `d(-sin t)/dt = -cos t = |cos t|`;
* FTC2 and additivity at `pi/2`, `pi`, `3 pi/2` turn the four pieces into
  `st1 - st0`, `-st2 + st1`, `-st3 + st2`, `st4 - st3`; with the A15 endpoint values
  `0, 1, 0, -1, 0` each piece is `1`, and the four sum to `4`;
* separately `d(st)/dt = ct` and `st(2 pi) - st(0) = 0 - 0 = 0` give `int_0^{2 pi} cos t dt = 0`.

## 2. One correction to the task text

The task writes "Separately `d(-st)/dt = ct`". With `st = sin t` — the source's lifted angle has
`Z = e sin theta`, so `st` is the sine — the correct identity is

```
d(st)/dt = ct,   equivalently   d(-st)/dt = -ct.
```

The antiderivative named in the same sentence, `st`, is right for `cos t`; only the sign of the
first identity is a slip. The program proves both `d(st)/dt = ct` and `d(-st)/dt = -ct`, and uses
`st` as the antiderivative of `cos`. Nothing is bent to match the text: this follows the
mathematics. The boundary arithmetic of `int cos = 0` uses `st(2 pi) - st(0)`, which is what the
task's own conclusion `st(2*pi) - st(0) = 0` names.

## 3. What the program proves exactly

All of the following are `@theorem`s closed by `show`/`given`, with exact rational arithmetic.

| theorem | statement checked |
|---|---|
| `d_sin_is_cos` | `change(st, [(st,ct),(ct,-st)]) == ct` |
| `d_minus_sin_is_minus_cos` | `change(-st, [(st,ct),(ct,-st)]) == -ct` |
| `on_the_nonnegative_piece_the_derivative_of_sin_is_abs_cos` | given `ct >= 0`, `act >= 0`, `act^2 = ct^2`: `change(st,...) == act`, i.e. `d(sin)/dt = cos = abs(cos)` |
| `on_the_nonpositive_piece_the_derivative_of_minus_sin_is_abs_cos` | given `ct <= 0`, `act >= 0`, `act^2 = ct^2`: `change(-st,...) == act`, i.e. `d(-sin)/dt = -cos = abs(cos)` |
| `abs_cos_equals_cos_where_cos_is_nonnegative` | given `ct >= 0`, `act >= 0`, `act^2 = ct^2`: `act == ct`, i.e. `abs(cos) = cos` |
| `abs_cos_equals_minus_cos_where_cos_is_nonpositive` | given `ct <= 0`, `act >= 0`, `act^2 = ct^2`: `act == -ct`, i.e. `abs(cos) = -cos` |
| `each_abs_cos_piece_is_one` | given `st0,st1,st2,st3,st4 = 0,1,0,-1,0`: `st1-st0 == 1`, `-st2+st1 == 1`, `-st3+st2 == 1`, `st4-st3 == 1` |
| `the_cos_integral_boundary_difference_vanishes` | given `sta = 0`, `stb = 0`: `stb - sta == 0` |
| `the_abs_cos_boundary_sum_is_four` | given `st0,st1,st2,st3,st4 = 0,1,0,-1,0`: `(st1-st0) + (-st2+st1) + (-st3+st2) + (st4-st3) == 4` |

The first two are polynomial identities of the chain rule. The next four are exactly the task's
"checkable now" route: `ct >= 0` gives `d(st)/dt = ct` and `act = ct`, hence `d(st)/dt = |ct|`;
`ct <= 0` gives `d(-st)/dt = -ct` and `act = -ct`, hence `d(-st)/dt = |ct|`. The last three are
the complete FTC2 boundary arithmetic for the two integrals, per piece and in total; they contain
no calculus, only substitution of endpoint values. J7 records the one link that no formula here can
state: A06's additivity turns the four sign pieces into four integrals before their boundary
differences are added.

There is no float and no numerical evaluation anywhere.

## 4. What the program does not prove, and why

The two definite integrals cannot even be **written** in chemlean at revision
`4146822e2549f0246450a944471415f184ac6971`, the editable checkout this worktree uses. The language
has:

* atoms of exactly three kinds, `unknown`, `root`, `inverse` (`certificates.py:134 _read_atoms`;
  any other kind is refused with "nothing is known of atoms of the kind …");
* twelve steps (`certificates.py:514 _STEPS`) and nine rules (`certificates.py:704 _check`);
* one derivative, `certificates.py:196 _change`: the chain rule on a **polynomial** along declared
  rates. It returns a polynomial.

None of these introduces `int_a^b f`. `change` differentiates a formula; nothing integrates one.
There is also no exact `sin u`/`cos u` of a **variable** `u`: `functions.py:32 _plain` calls
`as_quantity`, which gives `None` for an `unknown`, so a wave of a variable raises. The constant
`pi` is an inexact ball; `turn` is exact only at rational shares of a full turn, not at a symbolic
angle.

So K7-A05 and K7-A06 (FTC part 1, and FTC part 2 with additivity) and K7-A15 (trig rates and
quarter-turn endpoints) are genuine external obstacles. The ledger already marks them **BLOCKER**
(rows K7-A05, K7-A06 and K7-A15). They are not local gaps that a second pass can close, and they
are not assumptions this leaf may add.

## 5. The precise missing certificate

To close K7-I03, chemlean needs a pull request adding:

1. **A definite-integral term former** `int_a^b f`, carrying the integrand (a polynomial in atoms),
   the variable atom, and the two endpoints, and returning a formula.
2. **A certificate rule for FTC2**, in `certificates.py` `_STEPS` (the rules at the end of the
   file): if `F' = f` on `[a,b]` and `F` is continuous there, then `int_a^b f = F(b) - F(a)`.
3. **An additivity rule**: for `a < c < b`, `int_a^b f = int_a^c f + int_c^b f`. This is what the
   four-way split at `pi/2`, `pi`, `3 pi/2` needs.
4. **Exact trig atoms at a variable angle**, with the rate relations `(sin)' = cos`,
   `(cos)' = -sin` and the circle relation `sin^2 + cos^2 = 1`, together with exact values at the
   quarter turns `sin = 0, 1, 0, -1, 0` at `0, pi/2, pi, 3 pi/2, 2 pi`. These are K7-A15. An
   equivalent exact-`turn` representation at these angles would do, provided the variable-angle
   atoms and those values live in one exact field.
5. **An exact `pi`**, currently only a ball, to name `2 pi` and the quarter-turn bounds.

Items 1–3 alone do **not** suffice for this row: the integrand `|cos t|` has a variable angle and
changes sign at the quarter turns, so item 4 is independently necessary. This matches the earlier
finding of [h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md), whose three
boundaries B-I (no integral), B-T (no exact trig of a variable) and B-U (no formula names the
grammar) apply here unchanged.

**On the A05 dependency.** The ledger lists K7-I03's dependencies as A05, A06 and A15, while the
certificate above names A06 and A15. The difference is bookkeeping, not a dropped case. A05 is FTC
part 1 (`H(x) = int_a^x h` is C1 with `H' = h`); the companion witness
[h5-mech-k7-a05.md](h5-mech-k7-a05.md) shows it needs the same integral term former as A06, and the
A06 row is recorded as depending on A05. A05 is not applied independently to this row: the
antiderivatives `st` and `-st` are exhibited explicitly, so evaluating a fixed definite integral of
an exhibited derivative uses FTC2 (A06) alone. One integral term former serves both rows, which is
why item 1 is the shared certificate. No additional certificate is hidden under A05.

Per `CLAUDE.md`, such a rule belongs in chemlean as its own pull request, with its part in
`certificates.py`, its tests, and an ADR. The checker must never be made laxer to let a proof pass.
This leaf does not propose such a change and does not work around it.

## 6. What the two open steps are, and that there is no third

The two `sorry`s are exactly the two integral evaluations:

* `sorry_abs_cos_integral_needs_an_integral_term_former` — `int_0^{2 pi} |cos t| dt = 4`, needing
  items 1–5 above;
* `sorry_cos_integral_needs_an_integral_term_former` — `int_0^{2 pi} cos t dt = 0`, needing items
  1–3 and the A15 endpoints `sin(0) = sin(2 pi) = 0`.

`I03_assembled` conjoins the nine checked kernels with the two open steps, so `--sorries` reports
exactly these two and the row's dependence is visible. Between the checked kernels and the two
`sorry`s there is no hidden third step: the derivative, the two absolute-value identifications,
the per-piece and total endpoint subtraction are all explicit theorems in the program. What
remains is only the analytic step that chemlean cannot state: the A06 linkage of J7, which turns
each checked derivative on its sign interval into a definite integral.

## 7. Checks run

```
uv run chemlean three_bodies/leaves/h5-mech-k7-i03a.chem.py
  -> not finished (12 theorems; resting 3 on sorry, 8 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i03a.chem.py
  -> the two named sorries above, each listed as "waiting for it: theorem 'I03_assembled'"

uv run ruff check three_bodies/leaves/h5-mech-k7-i03a.chem.py
  -> All checks passed!

uv run ruff format --check three_bodies/leaves/h5-mech-k7-i03a.chem.py
  -> 1 file already formatted
```

`resting 8 on assumptions` counts the seven conditional kernels (the two derivative sign lemmas,
the two absolute-value identifications, the two boundary-arithmetic lemmas, and the per-piece
lemma) and `I03_assembled`. Their hypotheses are the A15 endpoint values and the absolute-value
definition, named in J3 and J4; they are not extra axioms, and the kernels are conditional
statements about them.

## 8. Verdict

The **checkable part of K7-I03 is done**: both derivative identities, both sign pieces, both
absolute-value identifications, and the per-piece and complete boundary arithmetic of the two
integrals, exactly and with no `sorry`. The **integral equalities themselves are not done and
cannot be done with the current prover.** The obligation stays open, reduced to the missing
certificate of §5: an integral term former with FTC2 and additivity (A06, sharing the term former
with A05), plus exact variable-angle trig with quarter-turn values and an exact `pi` (K7-A15).
Status: **stuck**, strict closure false.
