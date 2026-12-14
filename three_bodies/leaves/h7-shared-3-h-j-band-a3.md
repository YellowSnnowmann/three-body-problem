# h7-shared-3-h-j-band-a3: the outer eccentricity lies in the fixed window `[d, 1-d]`

Shared join **H-J-BAND** (type **J-source, domain**) of the H cluster. Third independent
attempt (a3). It resolves the read step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in its header (lines 27 to 29) and in section 4: on the band the outer eccentricity
`e = |A_ecc|` lies in the fixed interval `[d, 1-d]` with `0 < d < 1/2`.

Program: [h7-shared-3-h-j-band-a3.chem.py](h7-shared-3-h-j-band-a3.chem.py).
`uv run chemlean` on it: `ok (8 theorems; resting 5 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean.

**Status: proved-conditional; not strictly closed.** The exact statement — containment of
`e` in the fixed window, together with every scalar consequence the consumer draws from it —
is proved by ordered-field arithmetic for free `d, e` and checked by the program. What is not
proved, and cannot be, is the *attainment* of both ends of the window: the listed sources
define `B(d, V)` by the constraint `d <= |A| <= 1 - d`, which is containment, while the
consumer's "runs over the fixed interval" needs `e` to actually take values across the window.
That is a separate premise about the slow data of the band, recorded here as **J-ATTAIN**
(section 5), not supplied by note 183 (1) or r3-k4-cnew-rows section 1. By
[H-CLOSURE](H-CLOSURE.md) strict closure also needs an independent second-agent check, which
this one-pass attempt does not have. There is no `sorry`, no open reduction, no missing case,
no analysis base and no float run.

**Joins made by reading (this file).** J-ATTAIN, the attainment of the window by the band's
eccentricity; and the definitional identification of the window with the domain `B(d, V)` of
r3-k4-cnew-rows section 1. Both are in section 5. Nothing else is read: the arithmetic is
checked for free reals.

## 0. What this third attempt adds, and the errors it avoids

The sibling proof [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) proved the same
arithmetic correctly, but I read it this pass and found three points to correct or sharpen. I
did not edit it.

1. **The sign of `c(d)` in the sibling's "range" paragraph is wrong.** h6-33 writes
   `c(d) = (1 - d^2)^(-3/2) - (d(2 - d))^(-3/2)` and then asserts `c(d) > 0`. But
   `f(e) = (1 - e^2)^(-3/2)` is strictly increasing and `d < 1 - d`, so `f(d) < f(1 - d)`;
   the displayed difference is **negative**. The consumer's own section 4 says "from
   `(1 - d^2)^(-3/2)` to `(1 - (1-d)^2)^(-3/2)`", which is the correct increasing order, so the
   consumer is right and h6-33's displayed formula is a sign slip (its *proved* inequality
   `d(2 - d) < 1 - d^2`, from which the positive order follows, is correct). This leaf writes
   the positive spread explicitly:

       c(d) := f(1 - d) - f(d) = (d(2 - d))^(-3/2) - (1 - d^2)^(-3/2) > 0.                  (0.1)

   The sign is not cosmetic: with h6-33's ordering the lower bound on `range(A)` is empty. The
   earlier h6-shared-join-34 leaf already flags the same ordering correction for the task
   statement, and this leaf agrees with h6-34.

2. **"The range reading is the definition of the domain" is not established.** h6-33 asserts
   that the consumer's `e` *runs over* the interval and that this is the definition of `B(d,V)`.
   The source definition (r3-k4-cnew-rows section 1) says only `d <= |A| <= 1 - d`: a
   constraint, not an attainment. A constraint does not imply that `e` takes every value of the
   window, and the consumer's spread argument needs exactly that. I state the gap as J-ATTAIN
   instead of absorbing it into the definition. This is the main substantive difference from
   the sibling.

3. **No vacuous placeholders.** Every claim in the program is a non-trivial inequality or an
   exact numeric identity. There is no `show(x == x)` and no claim restated from its own
   hypothesis.

## 1. Coordinates and the band

Coordinates of note 183 (1), (2). The **outer eccentricity vector** is

    A_ecc = X f + Y1 g,      e := |A_ecc| = sqrt(X^2 + Y1^2),      W = 1 + X x + Y1 y,

so `W = 1 + e cos(theta - theta_0)` with `X = e cos theta_0`, `Y1 = e sin theta_0`. Note 183
writes the vector as `A`; the consumer calls it `A_ecc` to keep it distinct from the circuit
advance `A = lam_1 - lam_0`. This leaf follows the consumer.

The **domain** `B(d, V)` is r3-k4-cnew-rows section 1: for `0 < d < 1/2` and `V > 0`,
`0 < b0 <= -B/p^2 <= b1 < K/2`, `|u| <= K`, `|v_new| <= V`, `0 < p <= p0(d, V)`, and

    d <= |A_ecc| = e <= 1 - d.                                                             (1.1)

The number `d` is a constant of the band, fixed independently of `p`, of `V` and of the slow
data. This is what "fixed interval" means in the statement. Note 183 section 1 gives only the
pointwise fringe hypothesis `0 < |A| < 1` on a fixed compact band; (1.1) is the precision that
r3-k4-cnew-rows section 1 adds so that row 3 may divide by `|A|^2`.

**HJB (h-j-band).** For every state of `B(d)` (`0 < d < 1/2`, `d <= e <= 1 - d`):

1. **(Window.)** `d < 1 - d`, `1 - 2d > 0`, and `0 < d <= e <= 1 - d < 1`; hence `0 < e < 1`.
2. **(Sub-band of note 183.)** Since `0 < e < 1`, note 183 section 1's `0 < |A| < 1` holds on
   `B(d)`: the uniform window is a sub-band, not a change of note 183's compact band.
3. **(Squares.)** `d^2 <= e^2 <= (1 - d)^2`, `e^2 > 0`, and `e^2 < 1`. Thus
   `|A_ecc|^2 = X^2 + Y1^2 >= d^2 > 0`, so `1/|A_ecc|^2 <= 1/d^2`; this is the uniform bound
   behind the division by `|A|^2` in row 3 of r3-k4-cnew-rows.
4. **(Kepler base.)** `1 - e^2 >= 1 - (1 - d)^2 = 2d - d^2 = d(2 - d) > 0`. The ellipse factor
   `(1 - e^2)^(-3/2)` is defined on the window and bounded above by `(d(2 - d))^(-3/2)`,
   uniformly in the band.
5. **(Weight.)** For every `t` with `-1 <= t <= 1` (in particular `t = cos(theta - theta_0)`),
   with `W = 1 + e t`:

       d <= 1 - e <= W <= 1 + e <= 2 - d,      in particular W >= d > 0.                   (1.2)

   So the outer radius `R = Q/W` of note 183 section 2 is regular, and the integrand `1/W^2`
   is at most `1/d^2`, on the window.
6. **(Endpoint bases.)** The base at `e = d` is `1 - d^2`; at `e = 1 - d` it is
   `1 - (1 - d)^2 = d(2 - d)`. For `0 < d < 1/2`,

       0 < d(2 - d) < 1 - d^2,      because (1 - d^2) - d(2 - d) = 1 - 2d > 0.            (1.3)

   Under the strictly increasing `f(e) = (1 - e^2)^(-3/2)` (join h-j-spread) this is the
   positive spread (0.1) the consumer uses.
7. **(Fixedness.)** `1 - 2d`, `d^2`, `d(2 - d)`, `1 - d^2` are functions of `d` alone; no step
   refers to `p`, `V` or the slow variables.
8. **(Boundary.)** At `d = 1/2` the two endpoint bases coincide (`d(2 - d) = 1 - d^2 = 3/4`),
   so the base spread is zero; this is why the domain takes `d < 1/2` strictly. It is a
   boundary sample, not a dropped case: the domain has `d < 1/2` by hypothesis.

Every item is ordered-field arithmetic in the free reals `d, e, t`. No square root is taken;
`e^2` is the primitive object. Items 1 to 7 hold for every `0 < d < 1/2` and every `e` in the
window, including both endpoints, uniformly and with no mass-ratio or small-`p` condition.

## 2. Hand proof

**A. Item 1.** `d > 0` and `d < 1/2` give `2d < 1`, so `d < 1 - d` and `1 - 2d > 0`. From
`e >= d > 0`, `e > 0`; from `e <= 1 - d` and `d > 0`, `e < 1`. This is
`the_window_is_a_nonempty_fixed_interval_inside_the_unit_interval`.

**B. Item 3.** From `0 <= d <= e`, squaring preserves order: `d^2 <= e^2`. From
`0 <= e <= 1 - d`, squaring gives `e^2 <= (1 - d)^2`, and `1 - d < 1` gives `e^2 < 1`. With
`d > 0`, `e^2 > 0`. This is `the_squared_eccentricity_is_bounded_away_from_zero`.

**C. Item 4.** `e <= 1 - d` and `0 <= e` give `e^2 <= (1 - d)^2`, hence
`1 - e^2 >= 1 - (1 - d)^2`; expanding, `1 - (1 - d)^2 = 2d - d^2 = d(2 - d)`, positive because
`d > 0` and `2 - d > 3/2 > 0`. So `1 - e^2 >= d(2 - d) > 0`. This is
`the_kepler_base_is_bounded_below_by_d_times_two_minus_d`.

**D. Item 5.** `t >= -1` and `e >= 0` give `e t >= -e`, hence `W = 1 + e t >= 1 - e`;
`t <= 1` and `e >= 0` give `W <= 1 + e`. From `e <= 1 - d`, `1 - e >= d` and `1 + e <= 2 - d`.
Chaining gives (1.2), and `d > 0` gives `W > 0`. This is
`the_weight_is_between_d_and_two_minus_d`.

**E. Item 6.** `d(2 - d) > 0` as in C. From (1.3), `(1 - d^2) - d(2 - d) = 1 - 2d > 0` by A,
so `d(2 - d) < 1 - d^2`; and `1 - d^2 > d(2 - d) > 0`. This is
`the_two_endpoint_kepler_bases_are_strictly_ordered`.

**F. Item 8.** With `d = 1/2`, `d(2 - d) = (1/2)(3/2) = 3/4` and `1 - d^2 = 3/4`, equal. This
is `the_boundary_d_half_has_zero_base_spread`.

**G. No case is missing.** A is uniform in `d in (0, 1/2)`; B to E are uniform in `e` in the
closed window, endpoints included. The program's exact sample `d = 1/4`, `e = 3/4`, `t = -1`
(`the_window_at_the_upper_end_exact_sample`) has `1 - e^2 = 7/16 = d(2 - d)` and `W = 1/4 = d`,
so the lower bounds in C and D are attained at the upper end of the window; the interior
sample `d = 1/3`, `e = 1/2`, `t = -1`
(`the_window_at_an_interior_exact_sample`) has `5/9 < 3/4 < 8/9` and `1/3 < 1/2 < 5/3`
strictly. No mass ratio, no `p`, and no sign of any slow variable enters.

**H. Fixedness (item 7).** `d` is chosen once for the band. Every bound above is a function of
`d` only. This is the "fixed" part of the claim, and it is what lets the consumer's constants
be `C(d, V)`, independent of the trajectory.

## 3. The window as a constraint, and what the consumer needs beyond it

The task states that `e` *lies in* `[d, 1-d]`; the consumer writes that `e` *runs over* the
fixed interval. These are two different strengths, and the listed sources supply only the
first.

* **Containment (HJB 1 to 8).** Proved: every band point has `d <= e <= 1 - d`.
* **Attainment (J-ATTAIN).** The consumer's section 4 needs band points at (or near) both ends
  of the window, so that `f(e)` — hence the advance `A = (2 pi/(p^3 sqrt K)) f(e)(1 + O(p^2))`
  — takes values differing by at least `(2 pi/(p^3 sqrt K)) c(d)`. That requires `e` to take
  values across the window on the band, at least an interval whose `f`-image has length
  `>= c(d)`. The domain definition `d <= |A| <= 1 - d` does **not** give this: a band on which
  `e` were constant in `[d, 1-d]` would satisfy the constraint and still give zero spread.

  Concretely, if `I_e = [e_-, e_+]` is the set of eccentricities actually realized, then
  containment says `[e_-, e_+]` is a subinterval of `[d, 1-d]`, so
  `f(1 - d) - f(d) >= f(e_+) - f(e_-)`: the window's `c(d)` is an **upper** bound on the
  realized `f`-spread, while the consumer needs it as a **lower** bound. Containment therefore
  cannot replace attainment; equality of the realized interval with the window is exactly what
  the consumer uses.

  Could one derive attainment from compactness? Note 183's band is compact and `e` is
  continuous there, so one can prove *some* uniform `d' in (0, 1/2)` with
  `d' <= e <= 1 - d'` (extreme value theorem), but the resulting window need not equal
  `[e_-, e_+]`: `d' = min(e_-, 1 - e_+)` is generally strictly smaller than `e_-`. That route
  also replaces the J-source with a real-analysis basis (the extreme value theorem), so it
  would not make the join strict either. It is not used.

The honest reading is therefore: **H-J-BAND as stated (containment) is discharged; the
consumer's range sentence rests on J-ATTAIN, a premise about the band's slow-data geometry
that neither listed source states.** This is recorded, not hidden, and the consumer is not
weakened: I claim exactly the containment it needs and name the extra premise it also needs.

## 4. Consumer

The single consumer named by the task is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
read in full this pass. Its header (lines 27 to 29) writes "on the band `e` runs over the fixed
interval `[d, 1-d]`, so `A` runs over `Theta(p^-3) >> pi`", and section 4 (line 248) writes
"The band constrains `e = |A_ecc|` to the fixed interval `[d, 1-d]`". The same `A_ecc`, the same
`e`, the same `d`.

Section 4 uses:

* `W = 1 + e cos(theta - theta_0)` and `int dtheta/W^2`: HJB(5) gives `W >= d > 0`, so the
  integrand is regular and bounded;
* `(1 - e^2)^(-3/2)`: HJB(4) gives the positive lower bound `d(2 - d)` for the base, hence an
  upper bound on the factor;
* the spread "from `(1 - d^2)^(-3/2)` to `(1 - (1-d)^2)^(-3/2)`": HJB(6) gives the correct
  base order `0 < d(2 - d) < 1 - d^2`; with h-j-spread's monotonicity this is (0.1);
* `A mod pi` covering all residues: this is the separate IVT join (h-j-ivt), not part of
  H-J-BAND.

Its program theorem `the_kepler_period_spread_makes_the_advance_spread_exceed_pi` takes
`c0 > 0` and `p^3 (2 pi) <= c0` and checks `c0/p^3 >= pi`; the positive `c0` is `c(d)` of
(0.1). Nothing in the consumer is weakened, no hypothesis is added, and no case is dropped.
The consumer's own gap is J-ATTAIN (section 3): its displayed "runs over" is stronger than the
constraint its sources state.

## 5. Joins made by reading (no program checks these)

* **J-ATTAIN.** The band's eccentricity realizes the window, so `f(e)` varies by at least
  `c(d)` across the band. Read status: **not read from any source** — neither note 183 (1) nor
  r3-k4-cnew-rows section 1 states it. This is the exact open premise the consumer's range
  sentence needs. It would follow from a geometric lemma that the slow section of `B(d, V)`
  contains, at fixed remaining slow entries, a curve on which `|A_ecc|` runs over
  `[d, 1-d]` (or over a subinterval with `f`-spread `>= c(d)`), for some `d`. No such lemma is
  proved in this tree that I found; I record it as an open hand join.
* **J-DOMAIN.** The identification of the window with the eccentricity constraint of `B(d, V)`
  in r3-k4-cnew-rows section 1. This is a definitional reading of the source (I read it in
  full), used once, and it supplies containment only.

The identification `A = A_ecc` is a renaming (note 183's `A` is the eccentricity vector; the
consumer's `A` is the advance), not a mathematical step.

## 6. Sources actually read

* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2: **read this pass**, section 1
  in full. Used: the compact band and `0 < |A| < 1` pointwise (section 1); the definitions
  `A = X f + Y1 g`, `N = x f + y g`, `W = 1 + X x + Y1 y`, `R = Q/W`, `Q = H^2/K` and the
  section `theta = 0 mod 2 pi` (section 2). Sections 3 and 4 were not needed.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), statement and section 1: **read in full this pass**.
  Used: the domain `B(d, V)` with `0 < d < 1/2` and `d <= |A| <= 1 - d`, and its sentence
  "Note 183 assumes `0 < |A| < 1` on a compact band, so this is a precision, not a change".
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full this pass**, including its program's band/advance section.
* [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md) and
  [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.md): **read this pass**, to avoid
  repeating their errors; the sign correction (0.1) and section 0 come from that reading.
  Nothing rests on either leaf: this leaf is self-contained.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (editable checkout at
  `/home/ubuntu/work/chemlean`): **read** before writing the program.
* No outside paper or textbook. No float run.

## 7. Exact blockers to `strict_closed`

1. **No independent second-agent check.** [H-CLOSURE](H-CLOSURE.md) requires one; this is a
   single-agent pass and cannot certify itself, exactly as for the sibling leaves.
2. **The window is a domain constraint, not a dynamical theorem.** `B(d, V)` is *defined* with
   `d <= |A| <= 1 - d`. There is no derivation from the flow here, and note 183 alone would
   give only pointwise `0 < |A| < 1`. This is the nature of a J-source.
3. **J-ATTAIN is open.** The consumer's "runs over" needs attainment of the window, which
   neither listed source states (section 3). This leaf proves containment and names the
   missing premise; it does not pretend the definition supplies it.

There is no `sorry`, no read-only join to a proved statement, no open reduction, no analysis
base and no missing case in the arithmetic. The exact statement is proved; the honest status
is `proved-conditional` with `strict_closed = false`.

## 8. Checks and exact outputs

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-3-h-j-band-a3.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-3-h-j-band-a3.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-3-h-j-band-a3.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-3-h-j-band-a3.chem.py

Exact outputs:

    h7-shared-3-h-j-band-a3.chem.py: ok (8 theorems; resting 5 on assumptions)
    h7-shared-3-h-j-band-a3.chem.py: ok (8 theorems; resting 5 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean lines exit 0 and `--sorries` lists no sorry. The five "resting on assumptions"
are the five implication theorems (window, squares, Kepler base, weight, endpoint order); `the_boundary_d_half_has_zero_base_spread`,
`the_window_at_the_upper_end_exact_sample` and `the_window_at_an_interior_exact_sample` are
exact evaluations and rest on nothing. `pytest` and `--sorries` on
`general_theorem.chem.py` were not run: this leaf imports no other program and edits no file
that program uses. No other file was edited, chemlean was not touched, and no commit was made.
