# h7-shared-3-h-j-band: the outer eccentricity lies in a fixed window `[d, 1-d]`

Synthesis of shared join **H-J-BAND** (type **J-source, domain**) of the H cluster, from the
three independent attempts a1, a2, a3 and the prior h6 review leaves
[h6-shared-join-33](h6-shared-join-33-h-j-band.md),
[h6-shared-join-34](h6-shared-join-34-h-j-spread.md) and
[h6-shared-join-35](h6-shared-join-35-h-j-ivt.md). It resolves the read step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in its header (lines 27 to 29) and in section 4: on the band the outer eccentricity
`e = |A_ecc|` lies in the fixed interval `[d, 1-d]` with `0 < d < 1/2`.

Program: [h7-shared-3-h-j-band.chem.py](h7-shared-3-h-j-band.chem.py).
`uv run chemlean` on it: `ok (15 theorems; resting 10 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, no sorry listed, exit 0.
`uv run ruff check` and `uv run ruff format --check`: both clean.

**Status: proved-conditional; not strictly closed.** The exact statement — containment of `e`
in a fixed window of positive length strictly inside `(0,1)` — is proved in two independent
ways and every scalar consequence the consumer draws is checked by the program. It is not
strictly closed, for three reasons, and the first is mathematical, not procedural:

1. **J-ATTAIN is open.** The consumer's stronger sentence, that `e` *runs over* the whole
   interval, needs attainment of the window. Containment does not give it. This is the precise
   blocker for the consumer's spread use (section 5).
2. **The derived route rests on named reads.** Route 2 below derives the window from note 183
   section 1's quantitative energy band, but uses the Kepler identity, the angular-momentum
   asymptotic and the normal-form remainder as reads (section 4).
3. **No independent second-agent check.** [H-CLOSURE](H-CLOSURE.md) requires one, and a single
   synthesis pass cannot supply it.

There is no `sorry`, no open reduction, no missing case and no float run. The window itself is
never derived from the flow; it is either the domain clause (route 1) or a consequence of the
energy band modulo reads (route 2).

## 1. The exact statement

Use the coordinates of note 183 (1), (2). The **outer eccentricity vector** is

    A_ecc = X f + Y1 g,      e := |A_ecc| = sqrt(X^2 + Y1^2),      W = 1 + X x + Y1 y,

with `f, g` the orthonormal outer frame and `x = cos theta`, `y = sin theta`; hence
`W = 1 + e cos(theta - theta_0)` with `X = e cos theta_0`, `Y1 = e sin theta_0`. Note 183 writes
the vector `A`; the consumer writes `A_ecc` to keep it distinct from the advance
`A = lam_1 - lam_0`. This leaf follows the consumer.

The domain `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1 is, for `0 < d < 1/2`
and `V > 0`:

    0 < b0 <= -B/p^2 <= b1 < K/2,   |u| <= K,   d <= |A_ecc| <= 1 - d,
    |v_new| <= V,   0 < p <= p0(d, V).                                              (1.1)

The number `d` is a constant of the band, fixed independently of `p`, of `V` and of the slow
data. This is what "fixed interval" means in the statement.

**HJB (h-j-band).** For every state of `B(d, V)`:

1. **(Window.)** `d < 1 - d`, `1 - 2d > 0`, and `0 < d <= e <= 1 - d < 1`; hence `0 < e < 1`.
2. **(Sub-band of note 183.)** Since `0 < e < 1`, note 183 section 1's pointwise hypothesis
   `0 < |A| < 1` holds on the band: the uniform window is a sub-band, not a change of it.
3. **(Squares and reciprocal.)** `d^2 <= e^2 <= (1 - d)^2`, `e^2 > 0`, and
   `1/e^2 <= 1/d^2`. This is the uniform bound behind the division by `|A|^2` in row 3 of
   r3-k4-cnew-rows.
4. **(Kepler base.)** `1 - e^2 >= 1 - (1 - d)^2 = d(2 - d) > 0`. The factor
   `(1 - e^2)^(-3/2)` is defined on the window and bounded above by `(d(2 - d))^(-3/2)`.
5. **(Weight.)** For every `t` with `-1 <= t <= 1` and `W = 1 + e t`,
   `d <= 1 - e <= W <= 1 + e <= 2 - d`, so `W >= d > 0`; the radius `R = Q/W` of note 183
   section 2 is regular and `1/W^2 <= 1/d^2`.
6. **(Endpoint bases.)** At `e = d` the base is `1 - d^2`; at `e = 1 - d` it is
   `1 - (1 - d)^2 = d(2 - d)`. For `0 < d < 1/2`,

       0 < d(2 - d) < 1 - d^2,      because (1 - d^2) - d(2 - d) = 1 - 2d > 0.

   The monotonicity of `u -> u^(-3/2)` that turns this base order into a spread is the
   consumer's own step, supplied in [h6-shared-join-34](h6-shared-join-34-h-j-spread.md).

Every item is ordered-field arithmetic in the free reals `d, e, t`; no square root is taken,
because `e^2` is the primitive object. Items 1 to 6 hold for every `0 < d < 1/2` and every `e`
in the window, endpoints included, uniformly in `p` and with no mass-ratio condition.

## 2. Route 1: the window as the domain clause (J-source)

The exact containment is true on `B(d, V)` by unpacking the definition: the domain is defined
with `d <= |A_ecc| <= 1 - d`, so `d <= e <= 1 - d`, and `d` is fixed because it is a parameter
of the domain. Taking an introduced domain hypothesis as the premise is the content of a
J-source, not a join made by reading a proved claim. This is the shape of the independently
strict [h6-shared-join-24](h6-shared-join-24-h-start-energy-band.md): its fixed band is the
counterexample's initial-condition hypothesis (a J-source), its joins section says "None", and
its independent review returned `strict_closed = true`. Route 1 has no read join and no
analysis base; it proves the implication from the window and does not claim a state exists.

The whole arithmetic of HJB items 1 to 6 is checked by the program for free reals, so route 1
has no gap in the exact statement. What it does not supply is attainment: the domain clause is
a constraint on `e`, not a statement that `e` takes every value of the window. That distinction
is section 5.

## 3. Route 2: the window derived from note 183's quantitative band

Attempt a2's route is stronger in content and is retained here as an independent derivation. It
does not take `d <= |A| <= 1 - d` as a definition; it derives a fixed `d` from note 183 section
1's quantitative band.

Note 183 section 1 states

    0 < b0 <= -B/p^2 <= b1 < K/2,       H = sqrt(K)/p + O(1),                        (3.1)

with `B` the outer Kepler energy and `H = |h|` the outer angular momentum. The Kepler ellipse
invariant is

    e^2 = 1 + 2 B H^2 / K^2,                                                        (3.2)

the `K`-normalized Laplace-Runge-Lenz relation; it is the exact identity
`B = K^2(|A|^2 - 1)/(2|h|^2)` of note 95 section 2 line 112 and KI 2 of
[h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md).

Write `B = -c p^2` with `b0 <= c <= b1`. By (3.1), `H^2 = K/p^2 + r` with `|r| <= C_H/p` for
`0 < p <= 1`. Substituting in (3.2):

    e^2 = 1 - 2c/K - 2 c p^2 r/K^2 = 1 - 2c/K + eps,      |eps| <= 2 b1 C_H p/K^2.    (3.3)

Choose `eta > 0` with `eta <= (1/2) min(1 - 2 b1/K, 2 b0/K)`. Both margins are positive by
`b1 < K/2` and `b0 > 0`. Choose `p0 > 0` with `2 b1 C_H p0/K^2 <= eta`. For `0 < p <= p0`,

    0 < L := 1 - 2 b1/K - eta <= e^2 <= 1 - 2 b0/K + eta =: U < 1.                   (3.4)

Any `d` with `0 < d < 1/2`, `d^2 <= L`, `(1 - d)^2 >= U` exists because `0 < L <= U < 1`, and
then `d <= e <= 1 - d`. The derived `d` depends only on `b0, b1, K, C_H`, not on `p`.

This is a genuine derivation, and it shows the window is consistent with note 183's compact
band rather than imposed on it. It is nevertheless **conditional on reads**: the Kepler
identity (3.2), the asymptotic `H = sqrt(K)/p + O(1)`, the normal-form remainder absorbed in
`eps`, the threshold `p0`, and the existence of `d` from `L, U`. None is a `sorry`; none is
machine-checked by chemlean. Section 6 lists them. The program checks the exact ordered-field
steps: the margins, the correction budget, the Kepler-invariant window, the passage from
squared bounds to containment, and that the strict ends are load-bearing.

## 4. Proof by theorem

The companion program has fifteen theorems. Ten rest on `given` antecedents (the window or band
hypotheses); five are exact evaluations resting on nothing.

* **Route 1, item 1** is `the_window_is_fixed_nonempty_and_inside_the_unit_interval`:
  `d > 0`, `d < 1/2` give `2d < 1`, hence `d < 1 - d`, `1 - 2d > 0`, and
  `e >= d > 0`, `e <= 1 - d < 1`.
* **Item 3** is `the_squared_eccentricity_is_bounded_away_from_zero`: squaring preserves the
  two non-negative bounds and `e > 0` gives `1/e^2 <= 1/d^2`.
* **Item 4** is `the_kepler_base_has_the_uniform_floor_d_two_minus_d`:
  `1 - (1 - d)^2 = 2d - d^2 = d(2 - d) > 0`.
* **Item 5** is `the_weight_stays_between_d_and_two_minus_d`: `e t >= -e` and `e t <= e` give
  `1 - e <= W <= 1 + e`, and `e <= 1 - d` gives `d <= 1 - e`, `1 + e <= 2 - d`.
* **Item 6** is `the_endpoint_kepler_bases_are_strictly_ordered`:
  `(1 - d^2) - d(2 - d) = 1 - 2d > 0`.
* **Boundary** is `the_excluded_endpoint_d_half_has_zero_base_spread`: at `d = 1/2` both
  endpoint bases equal `3/4`, so the spread collapses; this is why `d < 1/2` is strict.
* **Route 2 margins** is `the_band_margins_are_positive`;
  **correction budget** is `a_correction_budget_below_both_margins_is_admissible`;
  **Kepler window** is `the_kepler_invariant_puts_squared_eccentricity_in_the_window`;
  **containment** is `the_squared_window_gives_the_containment`;
  **load-bearing ends** is `the_strict_band_ends_are_load_bearing` (if `b1 = K/2` then
  `L = -eta < 0`; if `b0 = 0` then `U = 1 + eta > 1`).
* **Samples** are `the_window_at_the_upper_end_exact_sample` (`d = 1/4`, `e = 3/4`, `t = -1`,
  all bounds tight), `the_window_at_an_interior_exact_sample` (`d = 1/3`, `e = 1/2`), and
  `the_derived_window_at_an_exact_sample` (`K = 1`, `b0 = 1/4`, `b1 = 2/5`, `eta = 1/10`,
  `d = 1/8`).
* **Consumer hand-off** is `the_positive_spread_hands_off_as_the_consumer_uses_it`:
  `c0 > 0`, `p > 0`, `PI > 3`, `p^3 (2 PI) <= c0` imply `c0/p^3 >= PI` and `c0/p^3 >= 2 PI`.

No theorem is vacuous and none restates its own hypothesis.

## 5. Consumer, and the precise blocker J-ATTAIN

The single consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
read in full this pass. Its header (lines 27 to 29) writes "on the band `e` runs over the fixed
interval `[d, 1-d]`, so `A` runs over `Theta(p^-3) >> pi`". Section 4 (line 248) writes "The
band constrains `e = |A_ecc|` to the fixed interval `[d, 1-d]`". Then, at lines 249 to 253, it
forms `c(d)` as the difference of the Kepler factor at the two ends and concludes
`range(A) >= (2 pi/(p^3 sqrt K)) c(d) (1 - o(1))`.

**What H-J-BAND supplies.** Containment (HJB 1), the regularity of `W` (HJB 5), the positive
Kepler floor (HJB 4), the base order (HJB 6), and the consumer's final arithmetic hand-off.
These are exactly the scalar facts its section 4 uses.

**What it does not supply.** The consumer's sentence that `e` *runs over* the interval is the
range reading. It needs `e` to attain values near both ends of the window, so that the
`f`-spread is at least `c(d)`. The domain definition `d <= |A| <= 1 - d` is a constraint, not
an attainment, and neither note 183 (1) nor rows section 1 states that every value of the
window is realized. This is the open hand join **J-ATTAIN**:

> On the band `B(d, V)`, with the remaining slow entries free, `e = |A_ecc|` realizes an
> interval whose `f`-image has length at least `c(d)` (ideally the whole window).

Containment alone cannot replace it. If `I_e = [e_-, e_+]` is the set of eccentricities
realized, containment gives `I_e` contained in `[d, 1-d]`; since `f` is increasing,
`f(e_+) - f(e_-) <= f(1-d) - f(d) = c(d)`. So `c(d)` is an *upper* bound on the realized
`f`-spread, while the consumer needs it as a *lower* bound. A band on which `e` were constant
would satisfy the constraint and give zero spread. This is a real gap, not a sign convention.

**Natural repair, recorded and not used.** If `b1 > b0`, then (3.3) shows that as `c` runs over
`[b0, b1]`, `e^2` runs over an interval of length about `2(b1 - b0)/K`, so `e` has a fixed
positive range and the advance has spread `Theta(p^-3)` from the actual range. But "`c` runs
over `[b0, b1]`" is itself an attainment premise on the energy variable, no source states it,
and if `b1 = b0` (a single binding energy level, allowed by note 183) the spread can vanish at
this order. So the repair points at the right mechanism and does not close J-ATTAIN.

The consumer is not weakened, no hypothesis is added to it, and no case is dropped. The leaf
states the containment exactly and names the extra premise the consumer's range sentence needs.

## 6. Joins made by reading (no program checks these)

Route 1 has **no read join**; its only input is the introduced domain hypothesis of `B(d, V)`.

Route 2 has the following reads, all band-fixed and uniform in `p`, none machine-checked:

* **J-KEPLER-ID.** `e^2 = 1 + 2 B H^2/K^2`. Read from note 95 section 2 line 112 and
  [h6-shared-join-8](h6-shared-join-8-h-kepler-ellipse-invariant.md) KI 2. In note 183 (1)
  coordinates it holds to leading Kepler order; the `O(p^6)` deviation is absorbed in `eps`.
* **J-H-ASYMP.** `H = sqrt(K)/p + O(1)` with a band-fixed constant, read from note 183 section
  1; hence `H^2 = K/p^2 + r`, `|r| <= C_H/p`, for `0 < p <= 1`.
* **J-NF-REM.** The normal-form change of note 183 (1) perturbs the outer Kepler data by
  `O(p^6)`/`O(p^7)`, absorbed by the fixed budget `eta`, read from note 183 section 1.
* **J-P0.** The threshold step: `2 b1 C_H/K^2` is fixed positive, so some `p0 > 0` makes
  `2 b1 C_H p/K^2 <= eta` for `0 < p <= p0`.
* **J-D-EXISTS.** From `0 < L <= U < 1`, a `d` with `0 < d < 1/2`, `d^2 <= L`,
  `(1 - d)^2 >= U` exists (take `min(1/2, sqrt(L)/2, (1 - sqrt(U))/2)`).

**J-ATTAIN**, section 5, is an open hand join: it is not read from any source and is not
proved in this tree as far as this pass found. It is the blocker for the consumer's range use.

## 7. Correction to the prior h6 leaf

[h6-shared-join-33](h6-shared-join-33-h-j-band.md) writes
`c(d) = (1 - d^2)^(-3/2) - (d(2 - d))^(-3/2)` and asserts `c(d) > 0`. Since
`f(e) = (1 - e^2)^(-3/2)` is increasing and `d < 1 - d`, one has `f(d) < f(1 - d)`, so the
displayed difference is **negative**. The positive quantity the consumer uses is

    c(d) = f(1 - d) - f(d) = (d(2 - d))^(-3/2) - (1 - d^2)^(-3/2) > 0.                (7.1)

The base order `0 < d(2 - d) < 1 - d^2` that h6-33 proves is correct and is HJB item 6; the
sign slip is only in the displayed difference. The consumer's own section 4 displays the
correct increasing order. [h6-shared-join-34](h6-shared-join-34-h-j-spread.md) already records
the same correction. Nothing is weakened: the magnitude is unchanged.

Attempt a3 makes the same correction and additionally isolates J-ATTAIN. Attempt a1 argues the
J-source blocks nothing under the join-24 precedent, which is accepted for route 1 here;
attempt a2 supplies route 2. This synthesis keeps route 1 (no reads, exact containment), keeps
route 2 as a conditional derivation, keeps the sign correction, and keeps J-ATTAIN as the
precise open premise rather than hiding it in the word "definition".

## 8. Sources actually read

* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2: **read in full this pass**.
  Used: `0 < b0 <= -B/p^2 <= b1 < K/2`, `0 < |A| < 1`, `H = sqrt(K)/p + O(1)`, the normal form
  (1); the frame `f, g`, `A = X f + Y1 g`, `W = 1 + X x + Y1 y`, `R = Q/W`, `Q = H^2/K`.
  Sections 3 and 4 were not needed.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), the statement and section 1: **read in full**. Used:
  the domain `B(d, V)` with `0 < d < 1/2`, `d <= |A| <= 1 - d`, and the remark that the window
  is a precision of note 183's compact band, not a change.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, including header lines 27 to 29, section 4 lines 235 to 260, and its
  program theorem `the_kepler_period_spread_makes_the_advance_spread_exceed_pi`.
* [h6-shared-join-33](h6-shared-join-33-h-j-band.md): **read in full**; its J-source reading,
  its range paragraph, and the sign slip corrected in section 7.
* [h6-shared-join-34](h6-shared-join-34-h-j-spread.md) and
  [h6-shared-join-35](h6-shared-join-35-h-j-ivt.md): **read in full**; the positive `c(d)`,
  the monotonicity, the range bound, and the use of the range reading.
* [h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md)
  and [note 95](../notes/95-b-forced-pair.md) section 2, line 112: **read** for the Kepler
  identity.
* [h6-shared-join-24-h-start-energy-band](h6-shared-join-24-h-start-energy-band.md): **read**
  for the J-source precedent.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule.
* Chemlean's `docs/specs/language.md` (editable checkout at `/home/ubuntu/work/chemlean`):
  **read** before writing the program.
* No outside paper or textbook. No float run.

## 9. Strictness and exact blockers

Under [H-CLOSURE](H-CLOSURE.md) the leaf is `proved-conditional` with `strict_closed = false`:

1. **J-ATTAIN is open** (section 5). The exact statement is containment and is proved; the
   consumer's "runs over" is stronger and is not discharged. This is the one mathematical
   blocker.
2. **Route 2's named reads** (section 6) bar it from strictness; route 1 does not use them, but
   route 1 is a domain hypothesis and supplies no attainment.
3. **No independent second-agent check** has been made of this synthesis. A second agent must
   check the assembled argument, including the J-ATTAIN blocker and the sign correction.

There is no `sorry`, no open reduction, no missing case, and no analysis base in route 1. The
prior h6 leaf's claim that the range is "definitional" is not established: the domain gives a
constraint, and constraint is not attainment.

## 10. Checks and exact outputs

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-3-h-j-band.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-3-h-j-band.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-3-h-j-band.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-3-h-j-band.chem.py

Exact outputs:

    h7-shared-3-h-j-band.chem.py: ok (15 theorems; resting 10 on assumptions)
    h7-shared-3-h-j-band.chem.py: ok (15 theorems; resting 10 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean lines exit 0 and `--sorries` lists no sorry. The ten "resting on assumptions" are
the `with given(...)` antecedents of the implication theorems (the window or band hypotheses
are the antecedent of each); the five exact-evaluation theorems rest on nothing. `pytest` and
`--sorries` on `general_theorem.chem.py` were not run: this leaf imports nothing and edits no
file that program uses. Only the two owned files were written; no other file was edited;
chemlean was not touched; nothing was committed.
