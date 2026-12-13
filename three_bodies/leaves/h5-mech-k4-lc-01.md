# h5-mech-k4-lc-01: Jordan's inequality (left open, one certificate named)

Leaf of [LEAF_B.md](LEAF_B.md), mechanical pass on the k4 sign step. Serves core
**k4-cnew**, source [h4-k4-cnew-covariance-and-sign.md](h4-k4-cnew-covariance-and-sign.md)
section 5, **Prop D(ii)**, and the same step in map-covariance-sign section 6. Companion
program: [h5-mech-k4-lc-01.chem.py](h5-mech-k4-lc-01.chem.py). Family: the trig boundary of
[h5-mech-k7-a15.md](h5-mech-k7-a15.md) (K7-A15), but strictly larger, section 6 below.

**Status: stuck. The obligation is left open.** `strict_closed = false`. chemlean cannot
even *state* this obligation, so this leaf does not prove it and does not weaken it. The
program carries the whole statement as one named `sorry`, machine-witnesses the boundary
that makes it unstatable, proves the exact endpoint, sample and threshold fragments that do
exist, and shows why no existing construct reaches the chord. No axiom is added, no hand
join is hidden, and no float is used as a proof.

## Joins made by reading, which no program here checks

* **J1 (the tool identification).** `sin`, `cos`, `pi`, `turn` and `phase` in the running
  chemlean checkout are the real radian sine, cosine and pi, and the exact unit-circle point,
  as the language spec describes them. The program checks their *behaviour* (refusal,
  error balls, exactness of `turn`), not that they are the mathematical functions.
* **J2 (the obligation text).** The claim is read from the source proof section 5 and the
  task: Jordan's inequality, and the doubled-angle consequence with the constant 4/pi. The
  source program's own header already lists this step as "shown by hand in the markdown".
* **J3 (the use).** Prop D(ii) writes `s = X Y1`, `r = |A|`, `X = r cos phi`,
  `Y1 = r sin phi`, so `s = (r2/2) sin 2 delta` with `r2 = |A|^2`; and it consumes the chord
  as `|s| >= (2 r2/pi)|delta| >= (r2/2)|delta|`. The last algebraic step is checked in the
  program; the two trigonometric equalities and inequalities are not.
* **J4 (the closed surface).** That the twelve steps, five motions and nine rules are the
  language's whole proof surface, and the atom kinds are exactly `unknown`, `root`,
  `inverse`, is read from `docs/specs/certificates.md` and `certificates.py`; the program
  checks the documented finite lists against the running module.

## 1. The obligation, exactly

For real x, with the usual radian functions:

1. **(J)** Jordan's inequality: `sin x >= (2/pi) x` for `0 <= x <= pi/2`.
2. **(C)** Consequently `|sin 2 delta| >= (4/pi) |delta|` for `|delta| <= pi/4`.

The source proves (J) by concavity: `sin` is concave on `[0, pi]`, so its graph lies above
the chord from `(0,0)` to `(pi/2,1)`; that chord is `y = 2x/pi`. Then (C) uses oddness and
`2|delta| <= pi/2`: `|sin 2 delta| = sin(2|delta|) >= (2/pi)(2|delta|) = (4/pi)|delta|`.

Neither clause is reduced here, and no clause is dropped. The sign consequence that Prop
D(ii) also uses, `sign(sin 2 delta) = sign(delta)` for `|delta| < pi/2`, is a third
trigonometric fact of the same kind, and is likewise outside the language.

## 2. What the prover's exact fragment can hold

* **Atoms** (`certificates.py` `_read_atoms`): an `unknown` (one real, optionally bounded),
  a `root` of a polynomial, an `inverse` of a polynomial. Any other kind is refused:
  `nothing is known of atoms of the kind <kind>`.
* **Formulas** are polynomials in finitely many atoms. There is no function, angle, interval
  or solution type. `Unknown.as_quantity` returns `None`.
* **Claims** are `>`, `>=`, `==`, `!=` of one formula to zero, at one point. There is no
  quantifier over a real interval, so `for all x in [0, pi/2]` cannot be written even with a
  symbolic sine.
* **Steps, motions, rules** are the finite documented lists; none is trigonometric,
  interval-valued, concave or monotone.
* **Derivative** (`change`): the chain rule for a *polynomial formula* along *declared*
  rates. It differentiates no named function. In particular it cannot derive `(sin)' = cos`
  or `(sin)'' = -sin` for the builtins.
* **Waves.** `sin` and `cos` read their argument through `as_quantity` (`functions.py`),
  which is `None` for an `unknown`; a symbolic angle is refused before a formula is built.
  Of a nonzero exact number they return a `Quantity` carrying a guaranteed error ball; at
  zero they return an exact `Fraction` with no ball (`sin 0 = 0`, `cos 0 = 1`). `pi` is
  such a ball. `phase(angle)` also carries a bound.
* **Exact circle.** `turn(share)` is an exact `Algebraic` at a rational share of a turn,
  when the number of steps is at most `2*256^2 = 131072` and its cyclotomic degree is at
  most 256; it refuses a share it cannot hold exactly, such as 1009 steps. The share
  is a count of steps, not an angle.

So the only exact trigonometric values are `turn` at rational shares and the exact points
`sin 0 = 0`, `cos 0 = 1`. An order inequality over a continuum needs strictly more.

## 3. Why the obligation cannot be stated (clause by clause)

| clause | in this language |
|---|---|
| **(J)** chord over `[0, pi/2]` | No exact wave of a variable (`sin(unknown)` is refused, witnessed), no quantifier over a real interval, no concavity or mean-value rule, and no second derivative of a named function. The claim cannot be written. |
| chord at the left end | `sin 0 = 0` is exact and checked. |
| chord at the right end | `sin(pi/2) = 1` is exact only through `turn(1/4).im`; the numeric `sin(pi/2) == 1` is *not* settled (the bounds overlap 1, witnessed). |
| **(C)** doubled angle | `sin(2*delta)` for an unknown `delta` is refused at the sine (witnessed). |
| `sign(sin 2 delta) = sign(delta)` | Same: an order statement about a symbolic angle. |
| the constant `4/pi` | `pi` is a ball, so `4/pi` is inexact; the *rational* comparisons `pi < 4`, `4/pi >= 1`, `2/pi >= 1/2` are settled and checked, but they are numeric facts, not the chord. |

The obstruction is the trig-analytic boundary of K7-A15, extended by clause **(J)** from
identities at an angle to an order inequality over an interval.

## 4. The exact fragments (proved, and not the obligation)

The program proves these exactly. None is offered as Jordan's inequality.

**F1. The two ends of the chord.** `sin(0) = 0` exactly; and the quarter turn is the exact
point `(0,1)`, so `turn(1/4).re = 0` and `turn(1/4).im = 1`. These are the endpoint data
`(0,0)` and `(pi/2,1)` of the chord, and the only two points of it the exact fragment
reaches.

**F2. The right end is out of reach numerically.** `sin(pi/2) == 1` is an error (the bounds
overlap 1); `agrees(sin(pi/2), 1)` is only consistency. So the endpoint is exact through
`turn`, not through the numeric sine. This is why a numeric route cannot even pin the chord
at its end.

**F3. The rational weakening.** `pi < 4`, hence `4/pi >= 1` and `2/pi >= 1/2`. This is the
step that turns `|sin 2 delta| >= (4/pi)|delta|` into `|sin 2 delta| >= |delta|`, hence
`|s| >= (r2/2)|delta|`. The comparison is settled by the bound on `pi`; the chord itself is
still missing.

**F4. A finite sample.** `sin x >= 2x/pi` at `x = 0, 1/8, 1/4, 1/2, 3/4, 1, 5/4, 3/2` (all at
most `pi/2`), and `|sin 2 delta| >= (4/pi)|delta|` at `delta = 0, 1/8, 1/4, 1/3, 1/2, 3/4`
(all at most `pi/4`). Each comparison is settled by exact ball arithmetic on the numeric
sine. This is a finite list, not the continuum; it is the same kind of evidence as a float
run, only with outward-rounded balls, and it is not a proof.

**F5. The threshold step that consumes the chord.** With nonnegative letters, the exact
algebra

    a >= r2 d / 2   and   L r2 d >= 4 M p     ==>     L a >= 2 M p

is checked (all of `L, r2, d, M, p, a` given with the stated signs). This is Prop D(ii)'s
last step, with the chord's conclusion written as the rational, non-transcendental
hypothesis `a >= r2 d / 2` obtained from F3. It shows the chord is *sufficient* for the
threshold; it does not supply the chord.

**F6. The vacuity witness.** Giving `a >= r2 d / 2` and showing it back proves only the
hypothesis. This is the one route the present language leaves for the chord's conclusion: to
assume it. The theorem is labelled vacuous and rests on its assumption.

## 5. The precise missing certificate

One new proof rule makes the obligation statable and derivable: a **trig-convexity
certificate**. A chemlean pull request would add, in `certificates.py` with its tests and an
ADR:

1. **Symbolic-angle terms.** The atoms of K7-A15 items 1 to 4: `{"angle": n}` for a real
   angle, and, for each angle atom `theta`, the atoms `{"cos": theta}` and
   `{"sin": theta}`, accepted by the atom reader, formula builder and printer; the circle
   relation `c^2 + s^2 - 1 = 0` recorded as an exact polynomial fact; the angle-addition
   identities; and the exact rational-share link `cos(2 pi q) = Re turn(q)`,
   `sin(2 pi q) = Im turn(q)`, checked against the existing `Algebraic`.
2. **The rate rows.** `c' = -s theta'` and `s' = c theta'` exposed to `change` and `lasts`,
   so that `(sin)' = cos` and `(sin)'' = -sin` can be *restated* for a symbolic angle and
   differentiated polynomially (K7-A15 item 5).
3. **A quantified interval claim.** A claim form
   `for all x with a <= x <= b: P(x) >= 0`, where `x` is an angle atom (or a subset of an
   angle), or equivalently a `concave` predicate on a symbolic function over an interval.
   This is the genuinely new object: every present claim is a single comparison of a
   polynomial to zero at one point, and no present step has a quantifier.
4. **A concavity-to-chord step, checked exactly.** From the second-derivative row of item 2
   and `sin x >= 0` on `[0, pi]` (an instance of item 3), the checker accepts
   `sin((1-t)a + t b) >= (1-t) sin a + t sin b` for `a, b` in `[0, pi]` and `0 <= t <= 1`.
   Its algebraic content is checked by ring arithmetic once `sin a`, `sin b` are known; the
   only analytic input is the sign of `sin` on the interval and the concavity principle,
   which must be a *stated checked rule* with a proof obligation in the ADR, not a `given`.
   Alternatively the rule may take the mean-value form: `f'` non-increasing on `[a,b]`
   implies the chord bound.
5. **The endpoint values.** `sin 0 = 0` (already exact), `sin(pi/2) = 1` and
   `cos(pi/2) = 0` through `turn(1/4)` (already exact).

With items 1 to 5, clause **(J)** follows by taking `a = 0`, `b = pi/2`, and clause **(C)**
follows from oddness and `2|delta| <= pi/2`. The sign clause follows from the same data. A
rule that merely let a `given` or an axiom discharge `sin x >= 2x/pi` is unacceptable under
this repo's rules and is not what is proposed: every item above is a checked identity or a
stated analytic rule with an obligation, not an assumption of the conclusion.

**Why nothing smaller.** The symbolic-trig identities of K7-A15 are *equalities* of algebraic
functions of `(c, s)` at one angle. No equality of that kind implies the order inequality
`sin x >= 2x/pi`, whose two sides are different functions of the angle; the missing
information is analytic (concavity), not algebraic. Numeric evaluation cannot replace it:
F2 shows the ball does not even settle the endpoint, and a finite sample (F4) does not cover
the interval. The Taylor/Sturm alternative is *larger*, not smaller: it needs a rigorous
series remainder for `sin` (a new analytic rule), univariate polynomial positivity on an
interval (a Sturm or Positivstellensatz certificate, also absent), and a rational bound on
`pi`. So the concavity certificate of items 1 to 5 is the smallest extension that states and
derives the obligation.

## 6. Relation to K7-A15

[h5-mech-k7-a15.md](h5-mech-k7-a15.md) names the missing **trig-circle certificate**:
symbolic-angle atoms, the circle relation, addition, the `turn` link and the rate rows. That
certificate turns trigonometric *identities* into checkable facts. It does not turn an
*order* statement into one. What this leaf needs in addition is exactly items 3 and 4: a
quantifier over a real interval and a concavity-to-chord rule. So this obligation has the
smallest missing certificate *above* the K7-A15 one; the K7-A15 certificate alone leaves
clause **(J)** unstatable.

## 7. Sources, and how they were read

**Read.** [h4-k4-cnew-covariance-and-sign.md](h4-k4-cnew-covariance-and-sign.md) section 5
(Prop D, its (i) to (iv), the corrections, and the sentence proving (J) by concavity) and
the header of its program, which lists this step as shown by hand.
[h5-mech-k7-a15.md](h5-mech-k7-a15.md) and its program, in full: the boundary witnesses and
the missing trig-circle certificate.
[language.md](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/language.md) in
full; `docs/specs/certificates.md` in full; `src/chemlean/certificates.py` (`_read_atoms`,
`_STEPS`, `_MOTIONS`); `src/chemlean/functions.py` (`sin`, `cos`, `_sine_or_cosine`,
`_wave`); `src/chemlean/prover.py` (`Unknown.as_quantity`); `src/chemlean/turns.py` (the
exact `Algebraic` and its limits).

**Not read.** No outside textbook or paper. Nothing rests on one. No float run is used; the
numeric checks are outward-rounded ball arithmetic and are labelled as a finite sample.

## 8. Checks run

```text
uv run chemlean three_bodies/leaves/h5-mech-k4-lc-01.chem.py
    -> not finished (18 theorems; resting 1 on agreement, 1 on sorry, 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-lc-01.chem.py
    -> the same line, listing one sorry:
       'sorry_jordans_inequality_and_the_doubled_angle_bound', naming (J), (C) and the
       sign clause: the whole of the obligation
uv run ruff check three_bodies/leaves/h5-mech-k4-lc-01.chem.py            -> pass
uv run ruff format --check three_bodies/leaves/h5-mech-k4-lc-01.chem.py   -> pass
uv run chemlean --sorries three_bodies/general_theorem.chem.py
    -> not finished (10 theorems; resting 1 on sorry, 9 on assumptions), listing only
       'what_is_left_is_open' (the open finite-calculation question); this leaf is not
       imported by that program and changes nothing it lists.
```

The two assumption-resting theorems are F5 and F6, both open about their `given`
(`a >= r2 d / 2`); the agreement-resting theorem is F2 (`agrees`). Every other theorem rests
on nothing but its own numbers.

## 9. What is open, and what would close it

* **Open:** clause **(J)** and clause **(C)**, and the sign clause of Prop D(ii). They are
  not proved here, because they cannot be stated in chemlean. This is a tool boundary, not
  a missing mathematical step: the chord is standard and not in doubt.
* **Blocked by:** the trig-convexity certificate of section 5, items 1 to 5; its item 3
  (interval quantifier) and item 4 (concavity-to-chord) are the parts K7-A15 lacks.
* **What closes it:** a chemlean PR adding that certificate, with its part in
  `certificates.py`, its tests and an ADR. Then (J), (C) and the sign clause can be stated
  and checked, and Prop D(ii) no longer rests on a hand trig step.
* **Strict closure:** false. A second agent has not read this argument, and join J1 is a
  reading. The source leaf's verdict is unchanged; this leaf supplies the exact shape of the
  gap, not a proof of it.
