# h5-mech-k7-a15: the trig circle at a symbolic angle (left open, one certificate named)

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K7 direct clock. Serves
core **k7-clock**, ledger row **K7-A15** of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), and
the `sorry_angle_addition_and_polar_parametrization` of
[h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md) section 12.
Companion program: [h5-mech-k7-a15.chem.py](h5-mech-k7-a15.chem.py).

**Status: stuck. The obligation is left open.** `strict_closed = false`. chemlean cannot
even *state* this obligation, so this leaf does not prove it and does not weaken it. The
program carries the whole statement as one named `sorry`, machine-witnesses the boundary
that makes it unavoidable, and proves the two exact fragments that do exist. No axiom is
added, no hand join is hidden, and no float is used as a proof.

## Joins made by reading, which no program here checks

* **R0 (the tool identification).** The term and rule grammars, the numeric wave code and
  the exact `turn` are those of the running `chemlean` checkout at commit `4146822e`,
  reached through `pyproject.toml` as `/home/ubuntu/work/chemlean`. The program checks
  identity with the running module, not with its documentation.
* **R1 (semantics).** An `unknown` denotes one real number; a formula denotes the
  polynomial in those numbers; a claim is a comparison to zero; `change` is the chain rule
  along declared rates; `lasts` propagates a motion whose rates are declared.
* **R2 (the obligation text).** The clauses are read from the source proof section 12, the
  ledger row K7-A15, and the task. The task's own note is part of the reading: downstream,
  the derivative rows are used only as *declared rates* `st' = ct`, `ct' = -st` and as the
  endpoint values `cos(2*pi*k) = 1`, `sin(2*pi*k) = 0`.
* **R3 (the closed surface).** That the twelve steps, five motions and nine rules are the
  language's whole proof surface is read from `docs/specs/certificates.md` and
  `certificates.py`; the program checks the documented finite lists and that no trig name
  is among them. That the surface names are exhaustive is read from `chemlean.__all__`.
* **R4 (the `turn` vocabulary).** `turn(share)` is the point of a unit circle at that share
  of a whole turn, so `turn(q).re` and `turn(q).im` are the cosine and sine of `2*pi*q`.
  This identification is a reading of `docs/specs/language.md` "Exact amplitudes"; the program
  checks the algebra of the turns, not that they are the trigonometric point. It is the
  join that makes the rational-share fragment (section 4) relevant to the obligation.

## 1. The obligation, exactly

At a real angle \(t\), with the usual radian functions:

1. **(D)** \((\cos)' = -\sin\) and \((\sin)' = \cos\).
2. **(C)** \(\cos^2 t + \sin^2 t = 1\).
3. **(A)** \(\cos(s+t) = \cos s\cos t - \sin s\sin t\) and
   \(\sin(s+t) = \sin s\cos t + \cos s\sin t\), for all real \(s,t\).
4. **(P)** period \(2\pi\): \(\cos(t+2\pi) = \cos t\) and \(\sin(t+2\pi) = \sin t\).
5. **(E)** \(\cos 0 = \cos(2\pi k) = 1\) and \(\sin 0 = \sin(2\pi k) = 0\) for every
   integer \(k\).
6. **(U)** every unit vector is \((\cos t,\sin t)\) for some \(t\) (equivalently
   \(t \mapsto (\cos t,\sin t)\) maps onto the unit circle).

This is the exact claim. It is not reduced to a weaker one, and no clause is dropped.

## 2. What the prover's exact fragment can hold

* **Atoms** (`certificates.py` `_read_atoms`): an `unknown` (one real, optionally bounded),
  a `root` of a polynomial, an `inverse` of a polynomial. Any other kind is refused:
  `nothing is known of atoms of the kind <kind>`.
* **Formulas** are polynomials in finitely many atoms. There is no function, angle, vector,
  set or solution type. `Unknown.as_quantity` returns `None`.
* **Claims** are `>`, `>=`, `==`, `!=` of a formula to zero.
* **Steps, motions, rules** are the finite documented lists; the program checks them. None
  is trigonometric.
* **Derivative** (`change`): the chain rule for a *polynomial formula* along *declared*
  rates. It differentiates no named function and inverts no derivative. Given a rate row
  for each unknown, every identity it returns is exact ring arithmetic.
* **Waves.** `sin` and `cos` read their argument through `as_quantity`
  (`functions.py`), which is `None` for an `unknown`; a symbolic angle is therefore
  refused before a formula is built. Of a nonzero exact number they return a `Quantity`
  carrying a guaranteed error ball, so an equality is an error unless the bounds settle
  it; at the exact number 0 they are exact, `cos 0 = 1` and `sin 0 = 0` (section 4, F3).
  `pi` is such a ball. `phase(angle)` also carries a bound.
* **Exact circle.** `turn(share)` is an exact `Algebraic` at a rational share of a turn
  (at most 256 steps around the circle); it refuses a share it cannot hold exactly. The
  share is a count of steps, not an angle.

## 3. Why the obligation cannot be stated (clause by clause)

| clause | in this language |
|---|---|
| **(D)** derivative rows | No term former for the derivative of the builtin `sin`/`cos`. `change` can restate declared rates for a polynomial formula (checked in section 4), but it cannot *derive* `(cos)' = -sin` for the builtins, and it cannot bind the builtins to the rate pair. |
| **(C)** circle | `cos(theta)` and `sin(theta)` for a symbolic angle are refused (witnessed); at a nonzero numeric angle they are error balls, so `cos(1)^2 + sin(1)^2 == 1` is an error, not a theorem (witnessed); at 0 they are exact (F3). |
| **(A)** addition | Same: the equality is at symbolic angles, where waves do not exist; at numeric angles the bounds overlap. |
| **(P)** period \(2\pi\) | `pi` is an error ball (witnessed), so `2*pi` is inexact and `cos(2*pi) == 1` is an error (witnessed). There is no exact `2*pi` symbol; only `turn` holds it, at rational shares. |
| **(E)** endpoints | `cos(0) = 1` and `sin(0) = 0` are exact and checked. For \(k \ne 0\), `2*pi*k` is inexact, so the value is not checkable; only the `turn(k) = 1` form at whole turns is exact. |
| **(U)** parametrisation | No function/angle/vector type, no quantification over real angles, and no intermediate-value or surjectivity rule. This is row K7-A16 as well, and is outside the exact fragment twice over. |

The obstruction is boundary **B-T** of
[h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md) section 3, re-derived and
machine-witnessed here for this exact obligation.

## 4. The exact fragments (proved, and not the obligation)

The program proves these exactly. None is offered as K7-A15.

**F1. Concrete rational shares, through `turn`.** For the shares \(1/2, 1/3, 1/4, 1/5,
1/6, 1/7, 2/5, 3/8\): `turn(q).re^2 + turn(q).im^2 == 1` (circle). For the pairs
\((1/7,2/7)\), \((1/3,1/6)\), \((1/5,3/10)\): `turn(a) * turn(b) == turn(a + b)`
(addition). For \(q = 0, 1/7, 1/3, 2/5\): `turn(q + 1) == turn(q)` and
`turn(q + 3) == turn(q)` (period). For \(k = 0, 1, 2, 7, -1, -5\): `turn(k) == 1`,
`turn(k).re == 1`, `turn(k).im == 0` (endpoints at whole turns). Every check is exact ring
arithmetic in the cyclotomic field, no ball.

*What F1 is not.* It is a finite list of shares, not every rational share (the language
cannot quantify over a symbolic share), not an arbitrary real angle, and it carries no
derivative. It is the exact endpoint and rotation arithmetic of the source's sections 7 and
8; the arbitrary-angle identities that those sections also use are not reached.

**F2. The declared-rate ODE fragment.** With `ct` and `st` unknowns and rates
`ct' = -st`, `st' = ct`: `change(ct, ...) == -st` and `change(st, ...) == ct` (the rate
rows, restated); `change(ct^2 + st^2, ...) == 0` (the circle rate is zero); and `lasts`
shows the circle is invariant under those rates from a circle start. Also
`(a c - b s)^2 + (a s + b c)^2 = (a^2 + b^2)(c^2 + s^2)`, so a rotation preserves the
circle. This is the ODE form of the circle, machine-checked.

*What F2 is not.* It is a conditional about an abstract rate pair. The rates are declared,
not derived; the pair is not the builtin `cos`/`sin`; and the invariance needs a start
condition (the `given`). It is exactly the form the downstream clock leaves use, and the
identification with the builtins remains a join (R4 and section 5).

**F3. The exact endpoint at zero.** `cos(0) == 1` and `sin(0) == 0` hold exactly. This is
the only symbolic endpoint in the obligation that the exact fragment reaches.

**The vacuity witness.** Giving \(c^2 + s^2 = 1\) and showing it back passes, resting on its
assumption. It is labelled vacuous and proves nothing. It is there to show that the one
route the language leaves for the circle at a symbolic angle is to assume the conclusion.

## 5. The precise missing certificate

One new proof rule makes the obligation statable and derivable: a **trig-circle
certificate**. A chemlean pull request would add, in `certificates.py` with its tests and
an ADR:

1. **A symbolic-angle atom and its pair.** An atom kind `{"angle": n}` for a real angle,
   and, for each angle atom \(\theta\), the atoms `{"cos": theta}` and `{"sin": theta}`,
   accepted by the atom reader, formula builder and printer. This is the object the
   language lacks: a wave of a variable that is a *term*, not a ball.
2. **The circle relation, available to the prover.** For each pair, the checker records
   \(c^2 + s^2 - 1 = 0\) as an exact polynomial fact, so the search may use it without a
   new step. This is the only fact that is not ring algebra.
3. **The addition step.** For angle atoms \(\theta, \phi\), the checker accepts
   \(\cos(\theta+\phi) = c_\theta c_\phi - s_\theta s_\phi\) and
   \(\sin(\theta+\phi) = s_\theta c_\phi + c_\theta s_\phi\), checked as an exact
   polynomial identity in the four letters and the two circle relations. The checker's
   existing ring arithmetic suffices; no analytic content is trusted.
4. **Period and endpoints through the exact turn.** A distinguished full-turn angle, or
   the rational-share specialization \(\cos(2\pi q) = \mathrm{Re}\,\mathrm{turn}(q)\),
   \(\sin(2\pi q) = \mathrm{Im}\,\mathrm{turn}(q)\) for rational \(q\), exact against the
   existing `Algebraic`; with \(\cos 0 = 1\), \(\sin 0 = 0\) and
   \(\cos(\theta + 2\pi k) = \cos\theta\), \(\sin(\theta + 2\pi k) = \sin\theta\).
5. **The rate rows for `change` and `lasts`.** \(c' = -s\,\theta'\) and
   \(s' = c\,\theta'\), exposed to the prover's declared-rate machinery so that any
   polynomial in the pair can be differentiated and a circle invariant can be propagated.
   For a closed-form value of the circle at an angle (rather than along a motion), the
   certificate must also carry the zero-rate-to-constant step, which is K7-A11/A12, or
   take the `lasts` route that is already present.
6. **The link to the builtins and to `(U)`.** Either `sin`/`cos` return the exact
   certificate term when their argument is a symbolic angle (the numeric evaluator stays
   as it is for numbers), or a new exact `wave(angle)` term is added. Clause **(U)** —
   every unit vector is \((\cos t,\sin t)\) — additionally needs an angle/vector type and a
   surjectivity or intermediate-value certificate; that is K7-A16, and a trig-circle
   certificate alone does not supply it.

The certificate must be *checked* by exact arithmetic, not assumed: each of items 2 to 5 is
a polynomial identity in the pair, and item 4 is checked against the existing exact `turn`.
A rule that merely let a `given` discharge the obligation would be an axiom and is
unacceptable. Adding the certificate is a change to `chemlean`, not to this leaf, and under
this repo's rules belongs in `certificates.py` with its tests and an ADR, as a pull request.

**Why one certificate, and why nothing smaller.** The derivative rows cannot be derived
from the circle alone (they need the rate rows); the circle cannot be derived from the
addition law alone without an initial value; the period needs the exact full turn; and the
rational-share values need the link to `turn`. Each of these is a separate face of the same
object, the trigonometric circle, and the present language has no term for any of them. One
certificate that introduces the object and its laws closes all of them at once; no existing
construct reaches any of them.

## 6. Sources, and how they were read

**Read.** [language.md](https://github.com/tinyhumansai/chemlean/blob/main/docs/specs/language.md)
in full; `docs/specs/certificates.md` in full; `src/chemlean/certificates.py` (`_read_atoms`,
`_STEPS`, `_MOTIONS`, `_check`); `src/chemlean/functions.py` (the opening description and
`_plain`); `src/chemlean/prover.py` (`change`, `Unknown.as_quantity`);
`src/chemlean/turns.py` (the exact `Algebraic` and its limits, the first half of the file).

**Read.** [h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md)
section 12 (the sorry this row replaces); [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) rows
K7-A15, K7-A16 and the smallest-missing-certificates list;
[h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md) section 3 (boundary B-T)
and section 6 (the remedy list); [h4-k7-clock-calculus-base.md](h4-k7-clock-calculus-base.md)
section 5; [h5-mech-k7-i01a.md](h5-mech-k7-i01a.md) (join J-A15) and
[h5-mech-k7-i02a.md](h5-mech-k7-i02a.md), the two siblings that use this row.

**Not read.** No outside textbook or paper. Nothing rests on one. No float run is used.

## 7. Checks run

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-a15.chem.py
    -> not finished (22 theorems; resting 1 on sorry, 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-a15.chem.py
    -> the same line, and it lists one sorry:
       'sorry_trig_circle_at_a_symbolic_angle', the whole of K7-A15
uv run ruff check three_bodies/leaves/h5-mech-k7-a15.chem.py            -> pass
uv run ruff format --check three_bodies/leaves/h5-mech-k7-a15.chem.py   -> pass
```

The two assumption-resting theorems are the vacuity witness and the `lasts` invariance,
whose `given` is the circle at the start; both are open about that `given`. Every other
theorem rests on nothing but its own numbers.

## 8. What is open, and what would close it

* **Open:** K7-A15 itself. The obligation is not proved here, because it cannot be stated
  in chemlean. This is a tool boundary, not a missing mathematical step: the trig circle is
  standard and not in doubt.
* **Blocked by:** the trig-circle certificate of section 5, items 1 to 6; clause **(U)**
  additionally needs an angle/vector type and an intermediate-value certificate (K7-A16).
* **What closes it:** a chemlean PR adding that certificate, with its part in
  `certificates.py`, its tests and an ADR. Then K7-A15 can be stated and checked; the
  derivative rows, the circle, the addition formulae, the period and the endpoint values
  follow from the certificate's own exact identities.
* **Strict closure:** false. A second agent has not read this argument, and the tool
  identification R0 is a reading. Nothing in the ledger moves: K7-A15 stays the same open
  row, and the two siblings that join it carry it as an open dependency.
