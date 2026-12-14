# h7-shared-3-h-j-band-a2: the outer eccentricity lies in a fixed band `[d, 1-d]`

Shared join **H-J-BAND**, independent attempt 2 of 3. Exact statement: on the band the outer
eccentricity `e = |A_ecc|` lies in a fixed interval `[d, 1-d]` with `0 < d < 1/2`. Consumer:
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).

Program: [h7-shared-3-h-j-band-a2.chem.py](h7-shared-3-h-j-band-a2.chem.py).
`uv run chemlean` on it: `ok (7 theorems; resting 5 on assumptions)`, exit 0.
`uv run chemlean --sorries`: the same line, and no sorry listed. `uv run ruff check` and
`uv run ruff format --check`: both clean.

**Status: proved-conditional; not strictly closed.** This attempt takes a different route from
the previous leaf [h6-shared-join-33](h6-shared-join-33-h-j-band.md). That leaf introduced the
window as a J-source (the domain `B(d, V)` of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 1) and proved only its ordered-field consequences.
Here the window is **derived** from note 183 section 1's quantitative band on the outer Kepler
energy, using the Kepler ellipse invariant and the stated angular-momentum asymptotic. The
derived `d` is a function of the fixed band constants `b0, b1, K` only, independent of `p`. The
exact statement and its ordered-field consequences are proved. Strict closure is still barred by
named read joins (the Kepler identity and the angular-momentum asymptotic) and by the
second-agent rule of [H-CLOSURE](H-CLOSURE.md). No `sorry`, no open reduction, no case dropped.

## What was wrong with the previous route

h6-shared-join-33 proved that once one *assumes* `d <= e <= 1-d`, every consequence the consumer
uses follows. That is correct but incomplete. Its own "what is a definition" section admits the
window is a J-source, not derived: note 183 gives only pointwise `0 < |A| < 1`, and the leaf says
a uniform window "would follow only with a compactness/continuity argument that this leaf does
not use and does not need." Its "window as a range" paragraph then reads the consumer's "`e` runs
over the fixed interval" as supplied by the domain definition.

Two things are wrong or incomplete there.

1. **Containment is not a proof of a uniform bound.** Note 183's `0 < |A| < 1` is pointwise. A
   pointwise condition alone cannot give a fixed `d`. The sequence `|A_n| = 1/n` satisfies the
   pointwise condition for every `n` and has no positive uniform lower bound. So if the join is
   read as "derive the uniform window from note 183's pointwise `0 < |A| < 1`," it is false. The
   missing ingredient is the *quantitative* band `b0 <= -B/p^2 <= b1` with `b0 > 0` and
   `b1 < K/2`, which this leaf uses.
2. **Containment does not imply attainment.** A set satisfying `d <= e <= 1-d` may have its
   eccentricity confined to a proper sub-interval, in which case `e` does not "run over"
   `[d, 1-d]` and the consumer's endpoint spread `f(1-d) - f(d)` is not the actual spread. The
   previous leaf's "range reading" is a property of the declared product domain, not of the
   inequalities. This is a real distinction; see the residual note below.

Attempt 2 therefore does not repeat the J-source. It derives containment from the band.

## The shared statement and the derivation

Use the coordinates of note 183 (1), (2). The outer eccentricity vector is

    A_ecc = X f + Y1 g,      e := |A_ecc|,      e^2 = X^2 + Y1^2,

written `A` in note 183 and here renamed to avoid the advance `A = lam_1 - lam_0`. Note 183
section 1's band is

    p small,   E = -1/2 + O(p^2),   inner ellipse near circular,
    0 < b0 <= -B/p^2 <= b1 < K/2,   0 < |A| < 1,                                  (B)

with `K = 1 + gamma > 0` and `b0, b1` fixed band constants. Here `B = |V|^2/2 - K/R` is the
outer Kepler energy and `H = |h|` the outer angular momentum (note 95 sections 1, 2). Note 183
section 1 states

    H = sqrt(K)/p + O(1)                                                          (H)

with a constant depending only on the fixed band.

**The Kepler ellipse invariant.** For the outer Kepler problem with parameter `K`, energy `B`
and angular momentum `H`, the eccentricity obeys

    e^2 = 1 + 2 B H^2 / K^2.                                                      (KI)

This is the exact identity `B = K^2(|A|^2 - 1)/(2|h|^2)` of note 95 section 2
(line 112), equivalently KI 2 of
[h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md).
It is the Laplace-Runge-Lenz relation `e^2 = 1 + 2 E L^2/mu^2` with `E = B`, `L = H`, `mu = K`.

**Derivation of the window.** Write `B = -c p^2` with `c := -B/p^2`, so by (B)

    b0 <= c <= b1,      b0 > 0,      b1 < K/2.                                    (1)

By (H), for `0 < p <= 1` there is a band-fixed constant `C_H` with

    H^2 = K/p^2 + r,      |r| <= C_H/p.                                           (2)

Substitute into (KI):

    e^2 = 1 + 2 B H^2/K^2 = 1 + 2(-c p^2)(K/p^2 + r)/K^2
        = 1 - 2c/K - 2 c p^2 r / K^2
        = 1 - 2c/K + eps,        |eps| <= 2 b1 C_H p / K^2.                       (3)

The correction `eps` collects both the `O(1/p)` part of `H^2` and the normal-form remainder of
note 183 (1); both are `O(p)` or smaller with band-fixed constants, because the normal-form
change is `O(p^6)` in the inner and `O(p^7)` in the scaled outer variables (J-NF-REM below).

Choose the correction budget

    eta > 0,      eta <= (1/2) min(1 - 2 b1/K, 2 b0/K).                            (4)

Both margins are positive: `b1 < K/2` gives `1 - 2 b1/K > 0`, and `b0 > 0` gives `2 b0/K > 0`.
Then choose `p0 > 0` with `2 b1 C_H p0 / K^2 <= eta`; for `0 < p <= p0`, (3) and (4) give

    0 < L := 1 - 2 b1/K - eta  <=  e^2  <=  1 - 2 b0/K + eta =: U < 1.            (5)

The upper bound is strict because `eta <= b0/K` gives `U <= 1 - b0/K < 1`; the lower bound is
strict because `eta <= (1/2)(1 - 2 b1/K)` gives `L >= (1/2)(1 - 2 b1/K) > 0`.

Finally choose `d` with

    0 < d < 1/2,      d^2 <= L,      (1 - d)^2 >= U.                              (6)

Such a `d` exists: `0 < L <= U < 1`, so one may take
`d = min(1/2, sqrt(L)/2, (1 - sqrt(U))/2)`, which is positive and strictly below `1/2`. Then (5)
and (6) give

    d^2 <= e^2 <= (1 - d)^2,      e >= 0,      d > 0,      1 - d > 0,

hence `d <= e <= 1 - d`. Since `d` depends only on `b0, b1, K, C_H` through `eta`, and not on
`p`, this is the fixed interval the statement asks for, with `0 < d < 1/2`. This is
`the_squared_window_gives_the_containment` together with
`the_window_is_fixed_and_has_positive_length` in the program.

**Exact arithmetic that the program checks.** The program never takes a square root. It checks:

* `the_band_margins_are_positive`: `1 - 2 b1/K > 0` and `2 b0/K > 0` from `0 < b0 <= b1 < K/2`.
* `a_correction_budget_below_both_margins_is_admissible`: for `eta` obeying (4), the ends (5)
  satisfy `0 < L <= U < 1`.
* `the_kepler_invariant_puts_squared_eccentricity_in_the_window`: from `b0 <= c <= b1` and
  `|eps| <= eta`, `L <= 1 - 2c/K + eps <= U`. This is the exact content of (3).
* `the_squared_window_gives_the_containment`: from `d^2 <= e^2 <= (1-d)^2` with `d > 0`,
  `d < 1`, `e >= 0`, `1 - d >= 0`, conclude `d <= e <= 1 - d`.
* `the_window_is_fixed_and_has_positive_length`: `0 < d < 1/2` gives `d < 1-d` and `1-2d > 0`.
* `the_strong_hypotheses_are_load_bearing`: `b1 = K/2` gives `L = -eta < 0`; `b0 = 0` gives
  `U = 1 + eta > 1`.
* `the_window_at_an_exact_sample`: `K = 1`, `b0 = 1/4`, `b1 = 2/5`, `eta = 1/10` give
  `L = 1/10`, `U = 3/5`; with `d = 1/8`, `d^2 = 1/64 <= 1/10` and `(1-d)^2 = 49/64 >= 3/5`, so
  the window `[1/8, 7/8]` contains every `e` with `e^2` in `[1/10, 3/5]`.

The five theorems "resting on assumptions" are implications with the displayed `given`
antecedents; the sample rests on nothing.

## Adversarial counterexample search

Before accepting the derivation I looked for a counterexample to the exact statement. The
searches and their outcomes:

**(S1) Pointwise `|A|` without a quantitative band.** Take `e_n = 1/n`. Then `0 < e_n < 1` for
every `n`, but for every `d > 0` some `n` has `e_n < d`. So `0 < |A| < 1` alone, with no
compactness and no binding band, gives no fixed `d`. This is not a counterexample to the exact
statement (which is about *the band*, and the band includes `b0 > 0`), but it shows the previous
route's J-source was not removable from the pointwise condition alone. The quantitative band (1)
is what supplies `d`.

**(S2) A band touching a degenerate end.** Drop `b0 > 0` (`b0 = 0`, parabolic outer orbit): then
`U = 1 + eta > 1` and no `d < 1/2` can satisfy `(1-d)^2 >= U` together with the containment
requirement. Drop `b1 < K/2` (`b1 = K/2`): then `L = -eta < 0` and no positive lower end exists.
So both strict inequalities are load-bearing; neither can be weakened. The program proves the
two algebraic failures (`the_strong_hypotheses_are_load_bearing`).

**(S3) Can the `O(p)` correction push `e` out of a fixed window?** No. The margins
`1 - 2 b1/K` and `2 b0/K` are fixed positive numbers, independent of `p`, and the correction
budget `eta` is chosen below half of each by the threshold `p0`. A correction of size `O(p)`
therefore cannot exhaust a fixed margin. This is the reason the derivation is uniform in `p`,
and it would fail if the band constants themselves depended on `p`.

**(S4) Does containment force attainment?** No, and this is the one genuine correction to the
previous route. A set of states satisfying `d <= e <= 1-d` may have `e` confined to a proper
sub-interval; then containment holds and the spread is smaller than the endpoint difference.
So the exact statement (containment) is proved, but the consumer's "`e` runs over the whole
interval" does not follow from containment alone. See the residual note.

**Conclusion.** No counterexample to the exact statement exists on the actual band: the
derivation above gives the fixed `d`. The counterexamples only delimit what the sources do and do
not supply, and they show why the quantitative band, not compactness or pointwise positivity, is
the right input.

## Sources actually read

* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** Section 1: the units,
  `L = s + rho h`, `p = rho sqrt(K)/|L|`, `K = 1 + gamma`, `H = |h|`, `Q = H^2/K`,
  `H = sqrt(K)/p + O(1)`, the band `0 < b0 <= -B/p^2 <= b1 < K/2`, `0 < |A| < 1`, "constants in
  error estimates may depend on the compact band", "a revolution takes `O(p^-3)` time", and the
  normal form (1) with its `O(p^6)`/`O(p^7)` change and `p^12 D` remainder. Section 2: the frame
  `f, g`, `A = X f + Y1 g`, `phi = arg(X + i Y1)`, `W = 1 + X x + Y1 y`, `R = Q/W`, the section
  `theta = 0 mod 2 pi`. Sections 3 and 4 were read but nothing here rests on them.
* [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2. **Read.** The definitions
  `B = |V|^2/2 - K/R`, `h = Y x V`, `A = V x h/K - N`, `K = 1 + gamma`, and the exact identity
  `B = K^2(|A|^2 - 1)/(2|h|^2)` (line 112), which is (KI).
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), the statement and section 1. **Read.** The domain
  `B(d, V)` with `0 < d < 1/2`, `0 < b0 <= -B/p^2 <= b1 < K/2`, `d <= |A| <= 1-d`,
  `|u| <= K`, `|v_new| <= V`, `0 < p <= p0(d, V)`; and its remark that note 183 assumes
  `0 < |A| < 1` on a compact band, so the window is a precision, not a change.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md).
  **Read in full** this pass, all twelve sections and the checks. Header lines 27 to 29, section
  4 (the `A = 2pi/(p^3 sqrt(K)(1-e^2)^(3/2))(1+O(p^2))` advance and the `[d,1-d]` sentence), and
  the program theorem `the_kepler_period_spread_makes_the_advance_spread_exceed_pi`.
* [h6-shared-join-33-h-j-band](h6-shared-join-33-h-j-band.md). **Read in full.** The J-source
  admission, the ordered-field consequences, and the "range" paragraph.
* [h6-shared-join-34-h-j-spread](h6-shared-join-34-h-j-spread.md), header and shared statement.
  **Read.** Its H-BAND hypothesis (the consumer's "runs over") is the extra range premise flagged
  in S4.
* [h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md),
  the shared statement KI. **Read.** Corroborates (KI) and its `1 - e^2 = L^2/(mu^2 a)` form.
* [H-CLOSURE](H-CLOSURE.md), the strict-closure rule and the second-agent requirement. **Read.**
* Chemlean's `/home/ubuntu/work/chemlean/docs/specs/language.md`. **Read** before writing the
  program.
* No outside paper or textbook. No float run.

## Joins made by reading (no program checks these)

* **J-KEPLER-ID.** `e^2 = 1 + 2 B H^2/K^2` for the outer Kepler problem. Read from note 95
  section 2 (line 112) and
  [h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.md)
  KI 2. In the normal-form coordinates of note 183 (1) this holds at the leading Kepler order;
  the deviation is `O(p^6)` and is absorbed in `eps` of (3). This is a join to a proved tree
  theorem, but that theorem itself rests on a standard analysis base.
* **J-H-ASYMP.** `H = sqrt(K)/p + O(1)` with a band-fixed constant. Read from note 183 section 1.
  Its consequence (2), `H^2 = K/p^2 + r` with `|r| <= C_H/p` for `0 < p <= 1`, is elementary
  squaring.
* **J-NF-REM.** The normal-form change of note 183 (1) perturbs the outer Kepler data by
  `O(p^6)` (inner) and `O(p^7)` (scaled outer), hence perturbs `e^2` by at most a band-fixed
  multiple of `p^6`, absorbed in `eps`. Read from note 183 section 1.
* **J-P0.** The threshold step: because `2 b1 C_H/K^2` is a fixed positive number, there is
  `p0 > 0` with `2 b1 C_H p / K^2 <= eta` for `0 < p <= p0`. An elementary order argument, not
  machine-checked.
* **J-D-EXISTS.** The real square roots of `L` and `U` exist because `0 < L <= U < 1`; the
  choice `d = min(1/2, sqrt(L)/2, (1 - sqrt(U))/2)` satisfies (6). Elementary order argument,
  not machine-checked. The program checks instead the implication from (6) to the containment.

There is no `sorry`, no open reduction, and no missing case.

## Consumer

Only one consumer is listed.

* **h4-k4-cnew-physical-per-circuit-impossible**, header lines 27 to 29 and section 4. It writes
  "on the band `e` runs over the fixed interval `[d, 1-d]`" and "The band constrains
  `e = |A_ecc|` to the fixed interval `[d, 1-d]` (note 183 (1), rows section 1)." The exact
  statement proved here is the second sentence (containment) with a derived fixed `d`. Its
  section 4 uses:
  * the regularity of `W = 1 + e cos(theta - theta_0)`: containment in `[d, 1-d]` gives
    `W >= d > 0`;
  * the positivity of the Kepler base `1 - e^2`: `e <= 1-d < 1` gives
    `1 - e^2 >= d(2-d) > 0`;
  * the spread across the window: here the consumer's "runs over" is stronger than containment;
    see the residual note.

No consumer statement is weakened and no hypothesis is added to it. What changes is the status
of the window: it is no longer only a definition; it is derived from the band with a fixed `d`.

## Residuals and what blocks strict closure

1. **Second-agent check.** [H-CLOSURE](H-CLOSURE.md) requires an independent check of the
   assembled argument. This is a single-agent pass, so it cannot certify itself.
2. **Named read joins.** J-KEPLER-ID, J-H-ASYMP, J-NF-REM, J-P0 and J-D-EXISTS are reads or
   elementary order steps that chemlean cannot check. They are band-fixed and uniform in `p`,
   but they are not machine proofs, so the leaf is `proved-conditional`, not strict.
3. **Containment versus range (a correction, not a weakening of this statement).** The exact
   statement is containment. The consumer additionally uses that `e` attains the window's ends so
   that `f(1-d) - f(d)` is a lower bound on the spread of the Kepler factor. Containment does not
   give that (S4). What the present derivation does give is a *different* lower bound: if
   `b1 > b0`, then as `c = -B/p^2` runs over `[b0, b1]` the identity (3) shows `e^2` runs over an
   interval of length at least `2(b1 - b0)/K - 2 eta` (monotone decreasing in `c`), so `e` has a
   fixed positive range and the advance spread is `Theta(p^-3)` from the actual range, not from
   the endpoint difference `f(1-d) - f(d)`. If `b1 = b0` the band is a single binding level and
   the spread claim can fail at this order; note 183 allows this degenerate case. So
   h6-shared-join-34's H-BAND premise should be replaced by `b1 > b0` (or by an explicit
   attainment hypothesis). This does not affect the exact statement proved here, but it is a
   real residual for the consumer's spread use.
4. **Which `d`.** The derived `d` depends on `b0, b1, K, C_H`. The domain `B(d, V)` of
   r3-k4-cnew-rows treats `d` as a free parameter chosen first. The consumer needs only the
   existence of a fixed `d`, so it may take the derived one (or any smaller positive
   `d <= min(sqrt(L), 1 - sqrt(U))`). If a larger `d` is chosen, the binding band need not obey
   the window; that is a constraint on the domain, not a counterexample to the existence claim.

## Checks

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-3-h-j-band-a2.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-3-h-j-band-a2.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-3-h-j-band-a2.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-3-h-j-band-a2.chem.py

Exact outputs:

    h7-shared-3-h-j-band-a2.chem.py: ok (7 theorems; resting 5 on assumptions)
    h7-shared-3-h-j-band-a2.chem.py: ok (7 theorems; resting 5 on assumptions)
    All checks passed!
    1 file already formatted

The two chemlean lines exit 0; `--sorries` lists no sorry. The five "resting on assumptions" are
the `given(...)` antecedents of the five implication theorems; the exact sample rests on nothing.
`pytest` and `--sorries` on `general_theorem.chem.py` were not run: this leaf imports nothing and
edits no file that program uses. Only the two owned files were written; no other file was edited;
chemlean was not touched; nothing was committed.
