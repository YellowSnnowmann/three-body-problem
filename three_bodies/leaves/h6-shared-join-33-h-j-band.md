# h6-shared-join-33-h-j-band: the outer eccentricity lies in the fixed band `[d, 1-d]`

Shared join **33** (type **J-source, domain**) of the H cluster. It closes, once, the read step
that [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in its header (lines 27 to 29) and in section 4: on the band the outer eccentricity
`e = |A_ecc|` lies in the fixed interval `[d, 1-d]` with `0 < d < 1/2`. The statement is a
parameter range of the domain `B(d, V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1, not a dynamical claim. No consumer statement
changes, no bound is widened, and no case is dropped.

**Status: proved; not strictly closed.** The implication from the window `0 < d < 1/2`,
`d <= e <= 1-d` to every exact consequence the consumer uses is ordered-field arithmetic, checked
for free `d, e` by the companion program. There is no `sorry`, no open reduction, no missing case,
no analysis base and no float run. The window itself is the J-source this leaf introduces: note 183
section 1 gives only `0 < |A| < 1` on a compact band, and the uniform window is the eccentricity
domain of `B(d, V)` in r3-k4-cnew-rows section 1. Taking that domain as the premise is the content
of a J-source, not a join to a proved claim. What remains is the tree's independent second-agent
check (and the definitional nature of a J-source), not a gap in the arithmetic.

Program: [h6-shared-join-33-h-j-band.chem.py](h6-shared-join-33-h-j-band.chem.py).

## The shared statement

Use the coordinates of note 183 (1), (2). The **outer eccentricity vector** is

    A_ecc = X f + Y1 g,      e := |A_ecc| = sqrt(X^2 + Y1^2),      W = 1 + X x + Y1 y,

so also `W = 1 + e cos(theta - theta_0)` with `X = e cos theta_0`, `Y1 = e sin theta_0`. In note
183 the vector is written `A`; this leaf and the consumer write `A_ecc` to keep it distinct from
the advance `A = lam_1 - lam_0`. Fix a constant `d` with `0 < d < 1/2`. The **band** `B(d)` is
the sub-band of note 183 section 1 on which the eccentricity window is

    d <= e <= 1 - d.

(This is the eccentricity part of the consumer domain `B(d, V)` of r3-k4-cnew-rows section 1; that
leaf also fixes `|u| <= K`, `|v_new| <= V`, `0 < p <= p_0(d, V)` and the energy band. `d` is a
constant of the band, independent of `p`, of `V` and of the slow data.)

**HJB (h-j-band).** For every state of `B(d)`:

1. **(Window.)** `d < 1 - d` and `1 - 2d > 0`; and `0 < d <= e <= 1 - d < 1`. Hence `0 < e < 1`.
2. **(Sub-band of note 183.)** Since `0 < e < 1`, note 183 section 1's hypothesis `0 < |A| < 1`
   holds on `B(d)`: the uniform window is a sub-band of note 183's compact band, not a change of
   it.
3. **(Squares.)** `d^2 <= e^2 <= (1 - d)^2` and `e^2 >= d^2 > 0`. In particular
   `|A_ecc|^2 = X^2 + Y1^2 > 0`, so `1/|A_ecc|^2 <= 1/d^2`; this is the bound behind the division
   by `|A|^2` in row 3 of r3-k4-cnew-rows.
4. **(Kepler base.)** `1 - e^2 >= 1 - (1 - d)^2 = d(2 - d) > 0`. The ellipse factor
   `(1 - e^2)^(-3/2)` is defined on the window and bounded above by `(d(2 - d))^(-3/2)`,
   uniformly in the band.
5. **(Weight.)** For every `t` with `-1 <= t <= 1` (in particular `t = cos(theta - theta_0)`),
   with `W = 1 + e t`:

       d <= 1 - e <= W <= 1 + e <= 2 - d,      in particular W >= d > 0.

   So the outer radius `R = Q/W` of note 183 section 2 is regular on the window.
6. **(Endpoint bases.)** The Kepler base at `e = d` is `1 - d^2`, and at `e = 1 - d` it is
   `1 - (1 - d)^2 = d(2 - d)`. For `0 < d < 1/2`,

       0 < d(2 - d) < 1 - d^2,      because (1 - d^2) - d(2 - d) = 1 - 2d > 0.

   This is the exact arithmetic behind the positive spread of the Kepler period factor across the
   window.

Every item is ordered-field arithmetic in the free reals `d, e` (and `t`). No square root is
taken in the proof; `e^2` is the primitive object. Items 1 to 6 hold for every `0 < d < 1/2` and
every `e` in the window, not only for small `p` or for a particular mass ratio.

## The window as a range, not only containment

The task states that `e` *lies in* `[d, 1-d]`; the consumer writes that `e` *runs over* the fixed
interval. These are the same object, read at two strengths:

* **Containment** is HJB(1): `d <= e <= 1-d`.
* **Range** is the domain reading: `B(d, V)` is defined by the eccentricity constraint
  `d <= |A_ecc| <= 1-d`, with the scalar slow variables free subject to the other band
  constraints. Thus the window is the admissible eccentricity interval of the domain, and its two
  ends are the values across which the consumer measures the period spread. This is how every
  consumer uses the band, and it is the definition of the domain, not a dynamical attainment
  theorem.

The distinction matters for one downstream step. The consumer's section 4 forms
`c(d) = (1 - d^2)^(-3/2) - (d(2 - d))^(-3/2)` as the difference of the factor *at the two ends
of the window*. HJB(6) proves the base order that makes `c(d) > 0` once the monotonicity of
`u -> u^(-3/2)` is used. If the sources were read as containment only, the endpoint difference
would be an upper bound on the spread of `e` over the band, not a lower bound; the range reading
is what the consumer needs and what the domain definition supplies. This leaf records the window
as the domain definition and flags the distinction here; it does not claim a dynamical theorem
that the physical band attains both ends.

## Consumer

Only one consumer is listed in the task.

* **h4-k4-cnew-physical-per-circuit-impossible** (read in full this pass). Its header (lines 27 to
  29) and section 4 write: "on the band `e` runs over the fixed interval `[d, 1-d]`, so `A` runs
  over `Theta(p^-3) >> pi`", and "The band constrains `e = |A_ecc|` to the fixed interval
  `[d, 1-d]` (note 183 (1), rows section 1)." That is HJB(1) with the same `A_ecc = X f + Y1 g`
  and the same `d`.

  Section 4 and (4.1) use:
  * `W = 1 + e cos(theta - theta_0)` and the integral `int dtheta / W^2`: HJB(5) gives
    `W >= d > 0`, so the integrand is regular on the window;
  * the factor `(1 - e^2)^(-3/2)`: HJB(4) gives the positive lower bound `d(2 - d)` for the base,
    hence an upper bound on `(1 - e^2)^(-3/2)`;
  * the spread across the window: HJB(6) gives `0 < d(2 - d) < 1 - d^2`, the exact base order.
    The consumer's own sentence "smooth and strictly increasing in `e` on `[d, 1-d]`, from
    `(1 - d^2)^(-3/2)` to `(1 - (1-d)^2)^(-3/2)`" is its elementary calculus step; this leaf does
    not re-prove the monotonicity of `u -> u^(-3/2)` and does not change it.

  Its program theorem `the_kepler_period_spread_makes_the_advance_spread_exceed_pi` takes
  `c0 > 0` and `p^3 (2 pi) <= c0` as hypotheses and checks only the arithmetic
  `c0 / p^3 >= pi`. The positive `c0` is `c(d)` of section 4, whose base data are HJB(3), (4), (6);
  the program's hypothesis is exactly the resulting positive constant. Nothing in the consumer is
  weakened, no hypothesis is added, and no case is dropped.

## Sources actually read

* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4: **read in full this pass**. Used:
  the band `0 < |A| < 1` on a fixed compact band and the constants depending on it (section 1);
  the definitions `A = X f + Y1 g`, `N = x f + y g`, `W = 1 + X x + Y1 y`, `R = Q/W`,
  `Q = H^2/K` and the section `theta = 0 mod 2 pi` (section 2); the Kepler limit in section 1.
  Sections 3 and 4 were read but nothing here rests on them.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), the statement and section 1: **read in full this pass**,
  and sections 3 and 4 for the constants. Used: the domain `B(d, V)` with `0 < d < 1/2` and
  `d <= |A| <= 1 - d`; the sentence "Note 183 assumes `0 < |A| < 1` on a compact band, so this is
  a precision, not a change"; the dependence of the `O`-constants on `d`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, and its program **read** at the header and at the band/advance section.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (editable checkout at
  `/home/ubuntu/work/chemlean`): **read** before writing the program.
* No outside paper or textbook. No float run.

## Proof

Items 1 to 6 are the theorems of the companion program. The algebra, in order:

**A. Item 1.** `d > 0` and `d < 1/2` give `2d < 1`, i.e. `d < 1 - d`, and `1 - 2d > 0`. Then
`e >= d > 0` gives `e > 0`; `e <= 1 - d` and `d > 0` give `e <= 1 - d < 1`. So
`0 < e < 1`. This is `the_window_has_positive_length_and_lies_below_one` and
`the_window_is_a_sub_band_of_note_183`.

**B. Item 3.** From `e >= d >= 0`, squaring preserves the inequality: `e^2 >= d^2`. From
`0 <= e <= 1 - d` and `1 - d > 0`, squaring gives `e^2 <= (1 - d)^2`. With `d > 0` this is
`d^2 <= e^2 <= (1 - d)^2` and `e^2 > 0`. This is
`the_squared_eccentricity_is_positive_and_bounded`. Since `e^2 = X^2 + Y1^2`, the same bound is
the lower bound on `|A_ecc|^2`.

**C. Item 4.** `1 - e^2 >= 1 - (1 - d)^2` by B. Expanding,
`1 - (1 - d)^2 = 2d - d^2 = d(2 - d)`, and `d(2 - d) > 0` because `d > 0` and `2 - d > 3/2 > 0`.
Hence `1 - e^2 >= d(2 - d) > 0`. This is
`the_kepler_base_is_at_least_d_times_two_minus_d`.

**D. Item 5.** `t >= -1` and `e >= 0` give `e t >= -e`, hence `W = 1 + e t >= 1 - e`. Similarly
`t <= 1` gives `W <= 1 + e`. From `e <= 1 - d`, `1 - e >= d` and `1 + e <= 2 - d`. Chaining,
`d <= 1 - e <= W <= 1 + e <= 2 - d`, and `d > 0`. This is
`the_weight_is_between_d_and_two_minus_d`.

**E. Item 6.** `d(2 - d) > 0` as in C. `(1 - d^2) - d(2 - d) = 1 - 2d > 0` by A, so
`d(2 - d) < 1 - d^2`; and `1 - d^2 > d(2 - d) > 0`. This is
`the_two_endpoint_bases_are_ordered`.

**F. No case is missing.** The proof is uniform in `d in (0, 1/2)` and in `e` in the closed
window, including both endpoints `e = d` and `e = 1 - d` (the exact sample `d = 1/4`, `e = 3/4`
checks the upper endpoint, where `1 - e^2 = 7/16 = d(2 - d)` and `W = d` at `t = -1`). No mass
ratio, no `p`, and no sign of any slow variable enters.

**G. Fixedness.** `d` is a constant of the domain `B(d, V)`, chosen once for the band; `1 - 2d`,
`d^2`, `d(2 - d)` and `1 - d^2` are functions of `d` alone. No step above refers to `p` or to the
slow data. Thus the window and its constants are fixed in the sense the consumer's `c(d)` uses.

## What is a definition and what is not

1. **`A_ecc = X f + Y1 g`, `e = |A_ecc|` and `W = 1 + X x + Y1 y`** are definitions from note 183
   section 2. `e^2 = X^2 + Y1^2` is the definition of the norm.
2. **`0 < |A| < 1`** is read from note 183 section 1 as the fringe hypothesis on its fixed compact
   band. HJB(2) checks that the uniform window lies inside it; the uniform window is a sub-band,
   not a weakening of `0 < |A| < 1`.
3. **The uniform window `d <= |A| <= 1 - d`** is the domain `B(d, V)` of r3-k4-cnew-rows section 1.
   This is the J-source this leaf introduces. It is not derived here, and note 183 alone does not
   give it: note 183's compact band gives pointwise `0 < |A| < 1`, and a uniform window would
   follow only with a compactness/continuity argument (the extreme value theorem) that this leaf
   does not use and does not need, because every consumer already works on `B(d, V)`. The leaf
   proves the implication from the window.
4. **The range reading** of the window (eccentricity section) is part of introducing `B(d, V)`,
   as explained above. The exact arithmetic of the interval is proved; the domain's nonemptiness
   and the fact that its eccentricity window is the full interval are the definition of the band,
   not a dynamical theorem.
5. **Every algebraic step** is checked by the companion program for free reals; nothing is read
   from another leaf except the window itself.

## Joins made by reading

The only reading is the J-source itself: the uniform eccentricity window of `B(d, V)`, read from
r3-k4-cnew-rows section 1 and identified with note 183's `0 < |A| < 1` band. It is the object this
leaf introduces, not a join to a proved claim. There is no other premise, no `sorry`, and no open
reduction. The identification `A = A_ecc` is a renaming (note 183's `A` is the eccentricity
vector; the consumer calls it `A_ecc` to avoid the advance `A`), not a mathematical step.

## Exact blocker to `strict_closed`

1. **Second-agent check.** [H-CLOSURE](H-CLOSURE.md) requires an independent check of the
   assembled argument; this is a single-agent pass, so it cannot certify itself. This is the same
   bar that leaves [h6-shared-join-17](h6-shared-join-17-h-physical-energy-lower-bound.md) and
   [h6-shared-join-24](h6-shared-join-24-h-start-energy-band.md) not strictly closed.
2. **The J-source is a domain definition.** The window is introduced, not proved from the
   dynamics. H-CLOSURE bars a join made only by reading. That is the nature of a J-source: after
   this leaf the consumer no longer carries the window as a loose sentence, but the window is
   still a definition of the band, not a theorem about it.

There is no analysis base, no `sorry`, no read-only join to a proved statement, no open reduction
and no missing case. The honest status is `proved` for the exact statement and its consequences,
with `strict_closed = false`.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-33-h-j-band.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-33-h-j-band.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-33-h-j-band.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-33-h-j-band.chem.py

Exact outputs:

    h6-shared-join-33-h-j-band.chem.py: ok (7 theorems; resting 6 on assumptions)
    h6-shared-join-33-h-j-band.chem.py: ok (7 theorems; resting 6 on assumptions)
    All checks passed!
    1 file already formatted

The two chemlean lines exit `0`; `--sorries` lists no sorry. The six "resting on assumptions" are
the `with given(...)` hypotheses of the six consequence theorems (the window bounds are the
antecedent of each); the exact-sample theorem rests on nothing. `pytest` and `--sorries` on
`general_theorem.chem.py` were not run: this leaf imports nothing and edits no file that program
uses. No other file was edited, chemlean was not touched, and no commit was made.
