# H5 mechanical leaf K7-I01a: the antiderivative behind the turn integral

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K7 direct clock. Serves row
K7-I01 of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) and section 8 of
[h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md).
Companion program: [h5-mech-k7-i01a.chem.py](h5-mech-k7-i01a.chem.py), which passes
`chemlean`, `chemlean --sorries`, `chemlean --no-sorry`, and `chemlean --proofs` with no
sorry (4 theorems; the two conditional non-integral lemmas rest on their stated `given`
hypotheses, and the strict integral theorem rests on the chemlean wave-integral rule).

## 1. The obligation

For real `a`, `b` and the real angle `u`, the obligation is the pair

    (D)  d/du (u + a*sin u - b*cos u) = 1 + a*cos u + b*sin u,
    (I)  int_0^{2 pi} (1 + a*cos u + b*sin u) du = 2 pi.

(D) is the derivative step that the parent program
`h4-k7-clock-direct-sundman-oscillator.chem.py`
(`turn_integral_of_the_linear_combination`) left to hand; that program checked only the
endpoint arithmetic of (I). (I) is the K7-I01 turn integral itself.

## 2. Statement of what is proved

- **(D) is proved exactly, by the program.** `derivative_of_F0_is_the_integrand` checks
  `change(F0, [(u,1),(a,0),(b,0),(st,ct),(ct,-st)]) == 1 + a*ct + b*st` as an exact
  rational identity in the five letters. It holds for arbitrary `st`, `ct`; **no
  Pythagoras is needed** and none is used. A second theorem carries the same identity
  with `st^2 + ct^2 = 1` in force, to record the route written in the ledger; the
  hypothesis is redundant there too. Both are non-integral lemmas: the second is
  conditional on its stated hypothesis.
- **(I) is proved exactly, by the program.** `turn_integral_of_the_linear_combination`
  exhibits `F0(u) = u + a*sin(u) - b*cos(u)` and takes chemlean's wave-aware definite
  integral of its exact change along `u' = 1`, from `0` to `whole_turn(k)`:

      integral(F0, [(u,1)], by=u, start=0, end=whole_turn(k)) == whole_turn(k).

  The checker recomputes, from the certificate, both the derivative of `F0` and the value
  `F0(whole_turn(k)) - F0(0)`. At `k = 1`, `whole_turn(1)` is the exact `2 pi`, so this
  is exactly (I). The statement is made for every whole `k`, so `k = 1` is one covered
  case, not a special assumption.
- **The endpoint arithmetic is also proved conditionally, by the program.**
  `F0_at_two_pi_minus_F0_at_zero_is_two_pi` checks
  `F0(2 pi) - F0(0) = 2 pi` from `sin 0 = sin 2 pi = 0`, `cos 0 = cos 2 pi = 1`. The
  angle `2 pi` is carried as a symbolic unknown, not as chemlean's `2 * pi`, which is an
  inexact error ball. This is retained as a non-integral lemma for the parent's route;
  the strict integral theorem does not call it and rechecks the same cancellation itself.

Status: **(D) and (I) are both closed exactly by the program.** The former A06 (FTC2)
and A15 (symbolic trigonometry) read joins for this row are supplied by chemlean's
wave-integral rule (ADRs 33, 34 and 35), merged in chemlean main at `0269143d`, which
recomputes the derivative and the endpoint value and is rechecked by
`certificates.py`. No `sorry`, no read join, and no open reduction remains in the
strict result. This closes row K7-I01 only; the parent's other turn integrals and the
rest of its calculus base are separate rows.

## 3. Proof

### 3.1 The derivative step (D)

The rate list declares `u` as the variable (`du = 1`), `a` and `b` as fixed (`da = db = 0`),
and the templates `st`, `ct` as the sine and cosine of that same `u` (`dst = ct`,
`dct = -st`). The chain rule that `change` applies is exact and total on formulas in
unknowns, so

    d/du (u + a*st - b*ct)
      = 1 + a*(dst/du) - b*(dct/du)
      = 1 + a*ct - b*(-st)
      = 1 + a*ct + b*st.

The third line is ordinary arithmetic; `change` produces the second line and `show` checks
the equality of the first and third as a rational identity in the five letters. This is the
whole of (D). It is a formal identity: the only content imported is the declared rates.

### 3.2 The endpoint step at a whole turn

With `F0(u) = u + a*sin u - b*cos u` and the exact whole-turn values from ADR 34

    sin(whole_turn(k)) = sin 0 = 0,   cos(whole_turn(k)) = cos 0 = 1,

we have

    F0(whole_turn(k)) - F0(0)
      = (whole_turn(k) + a*0 - b*1) - (0 + a*0 - b*1)
      = whole_turn(k).

The `-b*1` cancels against `-b*1` and the `a*0` against `a*0`; the cancellation uses no
property of the angle beyond that the same angle is addressed at both ends. At `k = 1`
this is `2 pi` and reproduces the endpoint arithmetic of section 2. Nothing is
approximated and no case of `k` is dropped: the identity is exact for every whole `k`.

The program also keeps the symbolic-angle form of this step,
`F0_at_two_pi_minus_F0_at_zero_is_two_pi`, as a conditional non-integral lemma. It does
not need the literal `2 * pi`: chemlean's `pi` is an inexact error ball and an equality
between two error balls is refused (`their bounds overlap; use agrees`). Carrying the
angle symbolically is not a weakening, because the cancellation uses no property of the
angle; the identity holds for every angle, `2 pi` included.

### 3.3 The integral step (I)

The strict theorem exhibits the antiderivative and asks the wave-aware definite-integral
rule to check the pair (derivative, value):

1. `F0 = u + a*sin(u) - b*cos(u)`, with `u = angle("u")` and fixed ordinary unknowns
   `a`, `b`. The rate map is exactly `[(u, 1)]`, which the rule requires. The exact waves
   satisfy `(sin u)' = cos u` and `(cos u)' = -sin u`, so
   `change(F0, [(u,1)]) = 1 + a*cos(u) + b*sin(u)`; the term `-b*cos(u)` contributes
   `+b*sin(u)`.
2. The rule evaluates the value at the ends itself:
   `F0(whole_turn(k)) - F0(0) = (whole_turn(k) - b) - (-b) = whole_turn(k)`, using the
   exact whole-turn sine and cosine. It retains no serialized integral value and no
   auxiliary endpoint value, so there is nothing extra to trust.
3. At `k = 1`, `whole_turn(k)` is exactly `2 pi`, which is (I).

The independent checker in `certificates.py` rechecks the atom from its data: the exact
rate map, the wave kinds and angles, the derivative identity, and the endpoint
substitution. `chemlean --proofs` writes the certificate and checks it again; it passes.

No inequality is weakened and no case is dropped: the derivative and endpoint identities
are exact equalities for all `a`, `b`, and every whole `k`, and (I) is their FTC2
evaluation, performed by the rule rather than by hand.

## 4. What the strict result rests on

The strict theorem `turn_integral_of_the_linear_combination` rests only on the chemlean
wave-integral rule:

- **The wave-aware FTC2 certificate (ADRs 33, 34 and 35).** This is a proof rule in
  chemlean, merged at `0269143d`, with its certificate checker in `certificates.py`, its
  tests, and its ADRs. It recomputes the derivative and the endpoint value instead of
  trusting a cached one. `chemlean --evidence` reports that the theorem "rests on the
  trig circle", which is this exact-wave rule (ADR 34); that is a checked language rule,
  not a read join, a sorry, or an open reduction.
- **No other dependency.** In particular, the theorem does not call either conditional
  non-integral lemma, and it assumes nothing about `a`, `b` or `k` beyond `a`, `b` being
  fixed ordinary unknowns and `k` a whole number.

The non-integral lemmas are explicit and conditional, and are not used by the strict
result:

- `derivative_of_F0_is_the_integrand` uses `change` and rests on nothing but its own
  numbers.
- `derivative_of_F0_is_the_integrand_under_pythagoras` rests on its stated
  `st^2 + ct^2 = 1` hypothesis (there redundant).
- `F0_at_two_pi_minus_F0_at_zero_is_two_pi` rests on its four stated endpoint values.

Of the A15 content, only the derivative pair and the zero and whole-turn endpoint values
are used, and the rule checks both. A15's angle-addition, period, and
unit-vector-parametrization parts do not enter (I), so no part of A15 is assumed without
being checked.

## 5. The representation limit

The literal `2 * pi` cannot be written in chemlean: `pi` is an inexact error ball, and
`show` refuses an equality between error balls. The exact end is `whole_turn(k)`, which
is `2 * pi_angle * k` with `pi_angle` the exact pi. At `k = 1` that is the exact `2 pi`.
Carrying the end as a whole turn and stating the value for every whole `k` is therefore
the exact statement: it is a difference of spelling, not a widened bound and not a
dropped case. This is the same representation limit recorded in the design note, and it
is not a hidden proof join.

## 6. Scope and remaining work

This leaf closes K7-I01a: the exact linear-combination full-turn integral and its
derivative and endpoint steps. It does not close any parent on its own. The parent
`h4-k7-clock-direct-sundman-oscillator` still rests on its other integral rows (the
absolute-value turn integrals, Duhamel, the integrated-twice identity), on the rest of
its calculus base, and on the independent second read its status records. Those are not
obligations of I01a and are not claimed here.

The wave-integral rule is narrow: it admits only polynomials in the parameter, `sin` and
`cos` of that same parameter, fixed ordinary coefficients, and ends that are zero, one
fixed ordinary angle, or a whole turn. It does not integrate absolute values, change
variables, integrate by parts, or perform generic substitution, so it does not reach the
other K7 integral rows by itself.

## 7. Sources

- `K7-MICRO-LEDGER.md`: **read**.
- `h4-k7-clock-direct-sundman-oscillator.chem.py`, and its `.md` sections 8 and 12:
  **read**.
- chemlean `docs/specs/language.md` (the `integral`, `change`, and wave rows) and
  `docs/specs/integrals.md`: **read**.
- chemlean `docs/adr/0033-definite-integrals-and-ftc.md`,
  `docs/adr/0034-exact-waves-at-a-symbolic-angle.md`, and
  `docs/adr/0035-wave-aware-ftc-composition.md`: **read**.

No outside paper was read, and no source is merely quoted. Every number in the program is
exact; no float appears; the program states no `sorry`.
