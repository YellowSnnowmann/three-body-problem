# h5-mech-k4-lc-02: the Jordan factor `2/pi >= 1/2` in Prop D(ii)

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on K4. It closes the old gap recorded
against [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 5,
Prop D(ii): the numeric factor `2/pi >= 1/2` was folded into the hand Jordan step and never
separately checked. Companion program:
[h5-mech-k4-lc-02.chem.py](h5-mech-k4-lc-02.chem.py).

**Status: proved**, up to the three read joins named in section 2 (the quoted PI-UP, Jordan's
inequality JM, and the trig reduction JT). The program has 7 theorems, **no `sorry`**, no float,
and no new rule; `--sorries` lists nothing. Five theorems rest on the `given` hypotheses that
state those joins. `strict_closed` is false: the joins are read, PI-UP is quoted rather than
derived here, and no independent second reader has checked this pass.

`uv run chemlean` on the program: `ok (7 theorems; resting 5 on assumptions)`.
`uv run chemlean --sorries` lists no `sorry`. `uv run ruff check` and
`uv run ruff format --check` on the program both pass.

## 1. The obligation, exactly

Let `pi > 0` with `pi <= 4`; in particular PI-UP gives `pi < 31416/10000 < 4`. Then

    2/pi >= 1/2.

Let `s = X Y1`, `r2 = |A|^2 = X^2 + Y1^2`, and `delta = phi - pi n`, with the integer `n`
chosen so that `|delta| <= pi/2`. On `|delta| <= pi/4`, with `q = |sin 2 delta|` and
`d = |delta|`,

    |s| = (r2/2) q >= (r2/2) (4 d/pi) = 2 r2 d/pi >= r2 d/2.                (LC)

The last step is exactly `2/pi >= 1/2`. Finally, with the threshold

    (T)   |delta| >= 4 M p / (Lambda r2),

that is `Lambda r2 d >= 4 M p`, and `Lambda > 0`, (LC) gives `Lambda |s| >= 2 M p`, the premise
of Prop D(i). No bound is widened and no case is dropped.

The sign statement `sign(s) = sign(delta)` for `|delta| < pi/2` is part of the same trig step in
the source; it is not a numeric inequality and is not claimed here. This leaf closes only the
numeric factor and the magnitude chain (LC).

## 2. Sources, and what was read; joins by reading

Read this session:

- [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md), section 5, Prop D(i),(ii)
  and its corrections 1 to 4. **Read.** The statement of (LC), the Jordan step, and the note that
  the threshold uses `|A|^2`.
- [h4-k4-cnew-covariance-and-sign.chem.py](h4-k4-cnew-covariance-and-sign.chem.py),
  `threshold_on_phase_distance_gives_threshold_on_X_Y1` and
  `with_A_in_place_of_A_squared_the_threshold_is_too_weak`. **Read.** The downstream arithmetic
  the corollary of section 4 reproduces with the factor discharged.
- chemlean `docs/specs/language.md` and `docs/specs/every-case.md`. **Read.**

The joins below are read, not proved by the program. None is a paper result; all are elementary,
and each is stated as an explicit hypothesis so that the program reports what rests on it.

- **PI-UP (quoted).** `pi < 31416/10000`. This is the quoted upper bound already carried as a
  dependency; it is not derived here. Only its consequences `31416/10000 < 4` and the resulting
  factor are checked.
- **JM (Jordan's inequality).** `sin x >= 2x/pi` on `0 <= x <= pi/2`. Proof, one line: `sin` is
  concave on `[0, pi]`, so its graph lies above the chord from `(0,0)` to `(pi/2,1)`, which is
  `y = 2x/pi`. For `d = |delta| <= pi/4`, `x = 2d` lies in `[0, pi/2]`, hence
  `q = |sin 2 delta| = sin(2d) >= 4d/pi`.
- **JT (trig reduction).** With `X = r cos phi`, `Y1 = r sin phi`, `r = |A|`, `r2 = r^2`, and
  `phi = pi n + delta`: `s = X Y1 = r2 cos phi sin phi = (r2/2) sin 2 phi`, and
  `sin 2 phi = sin(2 pi n + 2 delta) = sin 2 delta`; hence `|s| = (r2/2) |sin 2 delta|`.

Nothing else is read. In particular the arithmetic from JM and JT to (LC) is checked exactly.

## 3. The numeric factor

**Lemma (factor).** For every real `pi > 0` with `pi <= 4`, `2/pi >= 1/2`.

*Proof.* `pi <= 4` and `pi > 0` give `1/pi >= 1/4`, so `2/pi >= 1/2`. Equivalently, multiply
`pi <= 4` by the positive number `2/pi`: `2 <= 8/pi`, i.e. `4/pi >= 1`. Both forms are checked
(`two_over_pi_is_at_least_one_half_when_pi_is_at_most_four`). QED.

**Lemma (quoted instance).** `31416/10000 < 4`, and `2/(31416/10000) >= 1/2`.

*Proof.* `31416 < 40000` gives the first. And `2/(31416/10000) = 20000/31416`, which is at least
`1/2` exactly when `40000 >= 31416`; both comparisons are exact rational arithmetic over Q
(`the_quoted_pi_bound_is_below_four`,
`two_over_pi_at_the_quoted_bound_is_at_least_one_half`). The composed statement, from
`pi <= 31416/10000` to `2/pi >= 1/2`, is
`two_over_pi_is_at_least_one_half_from_the_quoted_bound`. No decimal or float is used. QED.

## 4. The chain (LC), exactly

Grant JM and JT. Put `q = |sin 2 delta| >= 0`, `d = |delta| >= 0`, `r2 >= 0`, and
`a = |s| = (r2/2) q`. Then:

1. JM is `q >= 4d/pi`, i.e. `q pi >= 4d` since `pi > 0`. Multiplying by `r2/2 >= 0`,
   `(r2/2) q >= (r2/2)(4d/pi)`, i.e. `a >= (r2/2)(4d/pi)`.
2. The factor identity `(r2/2)(4d/pi) = 2 r2 d/pi = (2/pi) r2 d` holds in any field.
3. The factor lemma gives `2/pi >= 1/2`; multiplying by `r2 d >= 0`, `2 r2 d/pi >= r2 d/2`.
4. Together, `a = |s| >= r2 d/2`, which is (LC).

Each line is a `show` in `the_jordan_factor_gives_the_squared_A_bound`, with all four listed as
one chain; the program checks every case of the hypotheses, not finitely many instances.

**Corollary (the parent's threshold step).** Add `Lambda > 0`, `M > 0`, `p > 0`, and (T) in the
form `Lambda r2 d >= 4 M p`. Multiplying (LC) by `Lambda > 0` gives
`Lambda |s| >= Lambda r2 d/2 >= 2 M p`. This is
`the_threshold_step_follows_with_the_jordan_factor_discharged`; it is the source theorem
`threshold_on_phase_distance_gives_threshold_on_X_Y1` with its hypothesis `a >= r2 d/2` no longer
assumed but derived from JM, JT, and the factor lemma. An explicit `example` witnesses that the
combined hypotheses have a case.

## 5. The program, theorem by theorem

| theorem | claim | rests on |
| --- | --- | --- |
| `the_quoted_pi_bound_is_below_four` | `31416/10000 < 4` and `31416 < 40000` | own numbers |
| `two_over_pi_at_the_quoted_bound_is_at_least_one_half` | `2/(31416/10000) >= 1/2`, `40000 >= 31416` | own numbers |
| `two_over_pi_is_at_least_one_half_when_pi_is_at_most_four` | `pi > 0`, `pi <= 4` imply `2/pi >= 1/2` and `4/pi >= 1` | `given pi <= 4` |
| `two_over_pi_is_at_least_one_half_from_the_quoted_bound` | `pi > 0`, `pi <= 31416/10000` imply `pi <= 4`, `2/pi >= 1/2` | PI-UP as `given` |
| `the_jordan_factor_identity` | `(r2/2)(4d/pi) = 2 r2 d/pi = (2/pi) r2 d` | `r2 >= 0`, `d >= 0` |
| `the_jordan_factor_gives_the_squared_A_bound` | JM and JT give `|s| >= r2 |delta|/2` | JM, JT as `given` |
| `the_threshold_step_follows_with_the_jordan_factor_discharged` | (LC) and (T) give `Lambda |s| >= 2 M p` | JM, JT, (T) as `given` |

The first two are unconditional exact rational comparisons. The third and fourth are the
factor lemma with `pi` symbolic, so they hold for every `pi`, not only the quoted value. The last
three carry the read joins explicitly and never silently.

## 6. What this closes

This closes the old gap "the numeric factor in Prop D(ii) is folded into the hand Jordan step and
never separately checked". The factor `2/pi >= 1/2` is now a named, machine-checked consequence of
`pi <= 4`, and the exact quoted instance `2/(31416/10000) >= 1/2` is checked as rational
arithmetic. The chain from Jordan's inequality to `|s| >= r2 |delta|/2`, and on to
`Lambda |s| >= 2 M p`, is checked with the two classical steps (JM, JT) stated as hypotheses.

What still stands outside the program is only those classical inputs: JM (concavity of `sin`),
JT (the trig reduction), and the quoted PI-UP. The downstream sign statement `sign(s) =
sign(delta)` is untouched by this leaf. `strict_closed` is false for those reasons and because no
independent second reader has reviewed this pass.
