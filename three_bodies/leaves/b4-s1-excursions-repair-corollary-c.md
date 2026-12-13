# b4-s1-excursions-repair-corollary-c: Corollary C with an explicit constant for every launch speed

Node S1 (inner passages during an excursion). Kind: computation. Covers the inventory residual
**`s1-excursions-r5`**: *the note-87 section-4 constants were not recomputed when `v0` exceeds
`2/sqrt(S)`, and `s1-spin` claims only the shape of Corollary C, not the number.*

This leaf proves Corollary C with an explicit constant `C = 2*10^4` for **every** admitted launch
speed `v0 >= 0` (so including `v0 > 2/sqrt(S)`), and thereby **discharges the named `sorry`
`quartic_equals_true_integral`** of
[`s1-spin-and-energy-drift-whole-excursion.chem.py`](s1-spin-and-energy-drift-whole-excursion.chem.py)
(line 124). It edits no old leaf; it supersedes that `sorry` explicitly. It attacks the lemma as
stated, not a nearby weaker form.

**Status: proved-conditional; `strict_closed = false`.** Every step of the proof is shown here, and
its scalar content is machine-checked in
`b4-s1-excursions-repair-corollary-c.chem.py` (**17 theorems, no `sorry`**, `--sorries` empty,
ruff-clean). The leaf is *not* `proved` and *not* strictly closed for exactly one reason, isolated
in section 7: the statement quantifies over the far body's trajectory, i.e. over solutions of the
outer radial ODE (OD), and chemlean has no term for the flow of an ODE (no vectors, no integrals,
no limits, `exp`/`log` of an unknown not in the language). So (OD) enters as a hypothesis and the
one change of variable that consumes it is a read-only join. Section 7 states the obstruction
exactly. This is the same residue that keeps the sibling
[`b4-s1-excursions-b4-drift-outer-integrals-uniform`](b4-s1-excursions-b4-drift-outer-integrals-uniform.md)
and [`b4-s1-excursions-repair-source-inputs`](b4-s1-excursions-repair-source-inputs.md) conditional.

## 0. What this pass adds over the earlier attempt

The earlier pass had the right statement and the right number; its mathematics is re-derived here
and **no error was found**. Four things change, all checkable against the two owned files.

1. **The joins are reduced to one input.** The earlier pass listed six read-only joins J0-J5. Here
   the force bounds (its J0) are cited from the sibling
   [`b4-s1-excursions-repair-source-inputs`](b4-s1-excursions-repair-source-inputs.md) section 6,
   which re-derives them with **no `sorry`**; the launch-data bounds (its J5) and the outer clock
   (its J1) are re-shown in the program; and the change of variable, the elementary integral and
   the Gronwall estimate are the elementary calculus of sections 2-3. What remains is the single
   analytic input **(OD)** of section 1 plus one change of variable (section 7). This is the same
   reduction the source-inputs leaf makes, applied one level down.
2. **The general-height scaling is now proved, and it corrects a sibling.** The earlier pass
   asserted that the sibling
   [`b4-s1-excursions-sharp-drift-constants`](b4-s1-excursions-sharp-drift-constants.md) is wrong
   to call the Corollary C constant `H`-independent, but attributed the `rho^2` factor only to its
   pieces (i) and (iii). In fact **all three** pieces of `G - Q` carry `rho^2` — the radial piece
   (ii) does too, through `|1/Lambda - 1| <= 27 rho^2 y^2` (section 5). So `C(rho) = 2.2*10^4
   rho^2`, with `rho = max(1, (H+1)/5)`, and the sibling's section-7 general-`H` column (`14550`,
   no `rho`) is wrong for all three lines. The exponent and the statement are untouched.
3. **The exact note-87 section-4 recomputation is tabulated** (section 6): each of note 87's four
   lines is recomputed at the larger `v0`, so the reader can check the discharge line by line.
4. **The obstruction is stated precisely** (section 7), not left as "chemlean has no ODEs".

## 1. Setting, the one input, and the statement

Normalised units: `a0 = 1`, `G` times total mass `= 1`, so `kappa = m1 + m2 in [1/4, 1)` and
`mu = 1 - kappa`. Write `y = S^(-1/2)`, so `1/S = y^2` and `S >= 10^12` is `y <= 10^-6`. Inner pair
`q, u` (`r = |q|`, `s = q x u`, eccentricity vector `b`, `e = |b|`); far body `Y, V` (`R = |Y|`,
`N = Y/R`, `v = R'`, `h = Y x V`). Launch axes `i = b0/e0`, `k = s0/|s0|`, `j = k x i`.

**Admission (the note-87 section-1 range, with the launch strip dropped).** `kappa in [1/4, 1)`,
`a0 = 1`, `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S = R0 >= 10^12`. The pair is the nearest, so the
other two gaps exceed `R - 4`. The excursion starts at `R = S` with **any** `v0 >= 0`, and runs to
the first return of `R` to `S` (time `T`) or for all `t >= 0` if it does not return. (Note 87
required the strip `2000/S^2 <= v0 <= 2/sqrt(S)`; nothing below needs it.)

**The single analytic input.**

- **(OD).** With `Y'' = -N/R^2 + U` (Newton in Jacobi variables) and
  `Lambda = 1 - |h|^2/R - R^2 N.U`, the far body obeys `R'' = -Lambda/R^2`. While the element box
  `.5 <= a <= 2`, `.05 <= e <= .95`, `|h| <= 5` holds, `|Lambda - 1| <= 26 y^2`, `|h'| <= 60/R^3`,
  `|U| <= 60/R^4`. These are note-87 H1; they are re-derived with **no `sorry`** in
  [`b4-s1-excursions-repair-source-inputs`](b4-s1-excursions-repair-source-inputs.md) section 6
  (read), and the first-failure bootstrap that keeps the box for the whole excursion is
  `s1-spin-and-energy-drift-whole-excursion` section 3 (read).

**(OD) is the whole analytic residue.** Every other step is either shown below or is the one
change of variable `w = v0 - v(t)`, whose scalar content the program checks.

**The two objects.** `G(t) = int_0^t (N.i)(N.j) dt'/R^3` (the true outer integral), and
`A(t) = 15 mu |s0| e0^2 G(t)`; `P(w) = 1/S - v0 w + w^2/2`, `X = N0.i`, `Y1 = N0.j`,
`D = h0 x N0`, `F = X Y1`, `F1 = (D.i) Y1 + X (D.j)`, and the quartic integral
`Q(w) = int_0^w P(z)(F + z F1) dz`, with `w(t) = v0 - v(t)`.

**Corollary C (this leaf).** For every admitted launch and every `t` on the excursion,

        | A(t) - 15 mu |s0| e0^2 Q(w(t)) |  <=  2*10^4 S^(-5/2) = 2*10^4 y^5.                (C)

The constant is explicit: the three pieces below are `1200`, `350`, `50` (times `y^5`), their sum
is `1600`, and `15 mu |s0| e0^2 <= (15)(3/4)(9/10)^2 <= 243/20`, giving
`(243/20)(1600) = 19440 <= 2*10^4`. Because `A = 15 mu |s0| e0^2 G`, (C) is exactly
`|G(t) - Q(w(t))| <= 1600 y^5` times that prefactor. General `H` (section 5) replaces `1600` by
`1800 rho^2` and `2*10^4` by `2.2*10^4 rho^2`.

## 2. The outer clock for every `v0`, from (OD)

`Lambda >= 1 - 26 y^2 >= 1/2`, so `v' = -Lambda/R^2 < 0`: `v` strictly decreases, `R` is concave,
and `R` has at most one turn; each leg is monotone. From `v v' = -Lambda v/R^2 = Lambda d(1/R)/dt`
and `|Lambda - 1| <= 26 y^2`, the variation of `1/R` over one leg being `< 1/S` and over a full
trip `<= 2/S`,

        |v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^(-2) = 104 y^4.

Three cases cover every `v0 >= 0`:

- **No turn** (`v >= 0` throughout, `R -> infinity` allowed). `W <= v0` and
  `W (v0 + v_inf) = v0^2 - v_inf^2 <= 2 y^2 + 52 y^4`, hence `W v0 <= 2 y^2 + 52 y^4`; with
  `W^2 <= W v0`, `W <= (3/2) y`. (Theorem `escape_leg_speed_drop`.)
- **Turn, then return to `S`.** `v0^2 <= 2 y^2 + 52 y^4` gives `v0 <= (3/2) y`; at the return
  `v_r^2 <= v0^2 + 104 y^4`, so `v_r <= v0 + 11 y^2` and `W = v0 + v_r <= 3.2 y`.
- **Turn, read before the return.** `W(t) <= 3.2 y` as in the second case.

So for every `v0 >= 0`: `W <= (16/5) y` and `v0 W <= 5 y^2` (in the turn cases `v0 W <=
(3/2)(16/5) y^2 = 4.8 y^2`). (Theorem `speed_drop_uniform`.) This is the point versus note 87,
which needed `v0 <= 2/sqrt(S)`: `v0 W <= 5/S` holds for every `v0`, because a fast launch has a
small `W = W(v0)`. Finally `dt/R^2 = dw/Lambda`, so `I2 = int dt/R^2 <= W/(1 - 26 y^2) <=
(33/10) y`, and `R >= S` gives `I3 = int dt/R^3 <= y^2 I2 <= (33/10) y^3` (theorem
`clock_moments`). No apogee, no duration, and no launch strip appears.

## 3. The decomposition and the three pieces

By the change of variable `w = v0 - v(t)` (`dw/dt = Lambda/R^2 > 0`, so `w` reparametrises the arc
monotonically, `dt/R^3 = dw/(R Lambda)`),

        G(t) = int_0^{w(t)} phi(w) dw/(R Lambda),   phi(w) = (N(w).i)(N(w).j).

Adding and subtracting the quartic integrand `P(w)(F + w F1)`, and using
`1/(R Lambda) - P = (1/R - P) + (1/R)(1/Lambda - 1)`, gives the exact identity

        G(t) - Q(w(t)) = I_a + I_b + I_c,
        I_a = int_0^{w(t)} [phi(w) - (F + w F1)] dw/(R Lambda),
        I_b = int_0^{w(t)} (F + w F1)(1/R - P) dw,
        I_c = int_0^{w(t)} (F + w F1)(1/R)(1/Lambda - 1) dw.

This is the only place "the quartic equals the true integral" lives: `Q` is the integral of
`P(F + w F1)` in `w`, and the three differences are exactly the errors that note 87 section 4
bounds with the old strip. Throughout `w <= w(t) <= W <= (16/5) y`, `R >= S`, so `1/R <= y^2` and
`1/(R Lambda) <= 2 y^2` (`Lambda >= 1/2`).

### (a) The angle piece `I_a`

From `dN/dw = (h x N)/Lambda` and `D = h0 x N0`, put `M = N - N0 - w D`. Then

        dM/dw = w (h0 x D) + h0 x M + (h - h0) x N + (h x N)(1/Lambda - 1),

with `|h0 x D| <= |h0|^2 <= 16`, `|h0| <= 4`, `|h - h0| <= 60 I3 <= 198 y^3`, `|h| <= 5`,
`|1/Lambda - 1| <= 27 y^2`. So `|dM/dw| <= 16 w + 4 |M| + 135 y^2`, and Gronwall with
`e^{4w} <= 10001/10000` gives `|M| <= 84 y^2` (theorem `n_drift_gronwall`; this is the step note 87
section 4 does more crudely, with `1000/S`). Expanding `phi` about `N0`,

        phi - (F + w F1) = w^2 (D.i)(D.j) + (N0.i + w D.i)(M.j) + (M.i)(N0.j + w D.j) + (M.i)(M.j).

With `|D.i D.j| <= |D|^2/2 <= 8`, `|M| <= 84 y^2` and `w <= (16/5) y`,
`|phi - (F + w F1)| <= 300 y^2` (theorem `angle_product_bound`). Hence
`|I_a| <= 300 y^2 * int dw/(R Lambda) = 300 y^2 * I3 <= 300*(33/10) y^5 = 990 y^5 <= 1200 y^5`
(theorem `piece_a`).

### (b) The radial piece `I_b`

From `d(1/R)/dw = -(v0 - w)/Lambda` and `|1/Lambda - 1| <= 27 y^2`,

        1/R - P(w) = -int_0^w (v0 - z)(1/Lambda - 1) dz,   |1/R - P(w)| <= 27 y^2 int_0^w |v0 - z| dz.

The elementary integral: with `w <= W`, if `v0 >= w` it is `v0 w - w^2/2 <= v0 W <= 5 y^2`; if
`v0 < w` it is `v0^2/2 + (w - v0)^2/2 <= (v0 W)/2 + W^2/2 <= (5/2 + (16/5)^2/2) y^2 = 7.62 y^2`.
So the integral is `<= 7.62 y^2` (theorem `radial_hand_integral`), and `|1/R - P| <= 27*7.62 y^4 =
205.74 y^4 <= 210 y^4` (theorem `radial_remainder`). With `|F + w F1| <= |F| + W|F1| <= 1/2 +
(16/5) y * 8 <= 51/100` (theorem `F_wF1_bound`, using `|F| <= 1/2`, `|F1| <= 2|h0| <= 8`),

        |I_b| <= (51/100)(210 y^4) W <= (51/100)(210)(16/5) y^5 = 342.72 y^5 <= 350 y^5.

This is where the new `v0 W <= 5/S` enters: note 87 section 4 needed `v0 <= 2/sqrt(S)` here, and
`v0 W <= 5/S` holds for every `v0 >= 0` (section 2). (Theorem `piece_b`.)

### (c) The clock piece `I_c`

`|I_c| <= (51/100)(27 y^2)(1/S) W = (51/100)(27)(16/5) y^5 = 44.064 y^5 <= 50 y^5` (theorem
`piece_c`).

### Assembly

`|G(t) - Q(w(t))| <= 1200 + 350 + 50 = 1600 y^5` at every `t`. Multiplying by
`15 mu |s0| e0^2 <= 243/20` (theorem `prefactor_bound`) gives
`|A - 15 mu |s0| e0^2 Q| <= (243/20)(1600) y^5 = 19440 y^5 <= 2*10^4 y^5`, which is (C) (theorem
`quartic_equals_true_integral`). No apogee, no duration, no outer energy sign and no launch strip
appears: `w` enters only through `w <= W <= (16/5) y`, and `I3` through section 2.

## 4. What is shown, what is joined

**Shown (hand; scalar parts machine-checked).** The outer clock for every `v0` (section 2); the
exact decomposition `G - Q = I_a + I_b + I_c` (section 3); the three bounds `1200, 350, 50 y^5`;
the assembly (C). No `sorry`, no open reduction, no missing case.

**Joined by reading (elementary; no program checks them).** The force bounds (OD) — note-87 H1,
re-derived with no `sorry` in
[`b4-s1-excursions-repair-source-inputs`](b4-s1-excursions-repair-source-inputs.md) section 6; the
first-failure bootstrap that keeps the element box —
`s1-spin-and-energy-drift-whole-excursion` section 3; and the change of variable `w = v0 - v(t)`
(one line of calculus, `dw/dt = Lambda/R^2`, `dt/R^3 = dw/(R Lambda)`, `d(1/R)/dw = -(v0-w)/Lambda`,
`dN/dw = (h x N)/Lambda`). The last is the only step that consumes (OD). These are standard
analytic facts that no chemlean program can check; section 7 says why, and why that is irreducible.

**Sources, with read/quoted status.**

| Source | Read? | Used for |
| --- | --- | --- |
| `s1-spin-and-energy-drift-whole-excursion.md` s.0-5 | **read in full** | the model, the statement and shape of Corollary C, the `sorry` discharged here, Lemma I |
| `notes/87-b-grazing.md` s.1 and s.4 | **read** | `P, F, F1, D, i, j`; the section-4 constants recomputed in section 6 |
| `b4-s1-excursions-repair-source-inputs.md` s.5-6 | **read** | the force/kinematic bounds (OD) with no `sorry` |
| `b4-s1-excursions-sharp-drift-constants.md` | **read in full** | the sibling's Corollary C (`2.2*10^5`); its `H`-independence claim, corrected in section 5 |
| `b4-s1-excursions-b4-drift-dr-uniform-exponent.md` | **read in full** | the independent Corollary C (`2.2*10^5`) and the correct `C_C = O(rho^2)` |
| `b4-s1-excursions-b4-drift-h3-one-excursion.md` | **read** | H3 (no `sorry`), the other half of note 87 section 4 |
| `b4-s1-excursions-b4-drift-outer-integrals-uniform.md` | **read** | the outer-clock model; its program runs (`ok`, 24 theorems) |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` s.3 | **read** | the residual index (`s1-excursions-r5`) |
| `notes/18-b-kepler-mean.md` | **quoted only, not read** | not used: Corollary C is purely outer |

**Not claimed here.** The inner averaging that produces `A(t) = 15 mu |s0| e0^2 G` in the first
place (H3 of `s1-spin`, the `sorry` `averaging_remainder_note_87_section_3`); the sign of `A(t)`
and the hit decision (note 87 s.7-8); the re-entry state (S2); the multi-trip margin (M1) and
subtree H. Corollary C is only the outer-motion statement `G(t) = Q(w(t)) + O(S^(-5/2))`; it does
not by itself keep any gap.

## 5. General height: all three pieces carry `rho^2` (new)

Let `H` bound `|h0|` and `rho = max(1, (H+1)/5)`, so `H + 1 <= 5 rho`, `|h| <= 5 rho`, and
`S >= S*(H) := 10^12 rho^2`, i.e. `rho y <= 10^-6`. Then `H^2 <= 25 rho^2` and `H^2 + 1 <=
26 rho^2`, so `|Lambda - 1| <= 26 rho^2 y^2` and `|1/Lambda - 1| <= 27 rho^2 y^2` (theorem
`height_into_rho`). The outer clock is unchanged (`W <= (16/5) y`, `v0 W <= 5 y^2`, `I3 <=
(33/10) y^3`, all independent of `rho`). Redoing section 3 with `rho`:

- **`I_a`.** `|D.i D.j| <= |h0|^2/2 <= 25 rho^2/2`, and Gronwall with `|dM/dw| <= 25 rho^2 w +
  5 rho |M| + 135 rho^2 y^2` gives `|M| <= 129 rho^2 y^2` (theorem `general_H_gronwall`). Hence
  `|phi - (F + w F1)| <= 400 rho^2 y^2` (theorem `general_H_angle_bound`) and
  `|I_a| <= 400 rho^2 y^2 * (33/10) y^3 = 1320 rho^2 y^5 <= 1400 rho^2 y^5`.
- **`I_b`.** `|1/R - P| <= 27 rho^2 y^2 * 7.62 y^2 = 205.74 rho^2 y^4`, so
  `|I_b| <= (51/100)(205.74 rho^2 y^4)(16/5) y <= 350 rho^2 y^5`.
- **`I_c`.** `|I_c| <= (51/100)(27 rho^2 y^2)(y^2)(16/5) y <= 50 rho^2 y^5`.

(Theorems `general_H_pieces`.) So the total is `<= 1800 rho^2 y^5` and, with
`15 mu |s0| e0^2 <= 243/20`,

        | A(t) - 15 mu |s0| e0^2 Q(w(t)) |  <=  2.2*10^4 rho^2 S^(-5/2).                       (C_H)

**Correction to the sibling.** [`b4-s1-excursions-sharp-drift-constants`](b4-s1-excursions-sharp-drift-constants.md)
section 7 tabulates its Corollary C general-`H` value as `15 mu |s0| e0^2 * 14550` (times `y^5`),
i.e. with no `rho`, and its section 8 calls pieces (i) and (iii) `50` and `14000` with no `rho`.
That is wrong: pieces (i) *and (iii)* carry `rho^2` as it says elsewhere, and the radial piece
(ii) carries `rho^2` too, through the same `|1/Lambda - 1| <= 27 rho^2 y^2` that drives `1/R - P`.
The exponent and the statement are untouched; only the claimed `H`-independence of the number is
wrong. The sibling [`b4-s1-excursions-b4-drift-dr-uniform-exponent`](b4-s1-excursions-b4-drift-dr-uniform-exponent.md)
section 7 already records the correct `C_C = O(rho^2)`; this section is the proof.

## 6. The note-87 section-4 recomputation, line by line

Note 87 section 4 proves four lines under the strip `2000/S^2 <= v0 <= 2/sqrt(S)`. Recomputing each
at the larger `v0` (the strip is replaced by `v0 W <= 5/S`, valid for every `v0`):

| note 87 line | note-87 value | this leaf, every `v0` | where |
| --- | --- | --- | --- |
| `\|1/R - P(w)\|` | `216/S^2` | `210 y^4` | `radial_remainder` (s.3b) |
| `\|N - N0 - w D\|` | `1000/S` | `84 y^2` | `n_drift_gronwall` (s.3a) |
| `\|(N.i)(N.j) - (F + w F1)\|` | `4000/S` | `300 y^2` | `angle_product_bound` (s.3a) |
| `\|int product - int P(F+zF1)\|` | `30000 S^(-5/2)` | `1600 y^5` | s.3 assembly |

The note-87 conclusion `|J - B(w)| <= 10^6 S^(-5/2)` combines this with the inner averaging (H3)
and the `1/a` drift of `J`; those are other leaves (H3 is `b4-s1-excursions-b4-drift-h3-one-excursion`,
no `sorry`), and this leaf supplies exactly the outer piece `|G - Q| <= 1600 y^5`. The tighter
constants come from bounding the angle product term by term (990, not 14000) and the Gronwall `84`,
not `1000/S`.

## 7. The precise obstruction to strict closure

Strict closure needs a second-agent sound check with no `sorry`, no read-only join and no open
reduction. Here the single read-only join is the change of variable `w = v0 - v(t)` of section 3,
and it is irreducible under the current language, for a local reason:

- The statement (C) quantifies over the far body's trajectory, i.e. over the solution of the outer
  ODE (OD). chemlean's language contains no term for the flow of an ODE, no vectors or matrices, no
  integrals and no limits; per its spec `exp` and `log` of an unknown are not in the language, and
  `sqrt` of an unknown is inexact. So neither `R(t)`, `v(t)`, `N(t)` nor the integral `G(t)` can be
  written as a term, and (C) cannot be stated, let alone proved, in a program.
- chemlean's only rule for motion proves forward invariants; `w` is monotone increasing along the
  flow, so `w <= C y` (the drop bound) is not a forward invariant and `lasts` cannot reach it. The
  a-priori estimate is reached by integrating the energy first integral, which is an integral.

So the join cannot be removed by any argument inside these two files: a new rule of proof belongs
in chemlean, with its part in `certificates.py`, its tests and an ADR, and goes there as a separate
pull request. This is a limitation of the prover, not a gap in the argument and not a missing case.
It is the same obstruction the sibling source-inputs leaf records (its section 2).

## 8. Program and exact results

`three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py` checks, as exact rational
arithmetic: the outer clock for every `v0` (`escape_leg_speed_drop`, `speed_drop_uniform`,
`clock_moments`); the elementary integral `7.62` and the radial constant `210`
(`radial_hand_integral`, `radial_remainder`); the Gronwall constant `84` (`n_drift_gronwall`); the
angle constant `300` and `|F + w F1| <= 51/100` (`angle_product_bound`, `F_wF1_bound`); the three
pieces `1200, 350, 50` and the assembly `(243/20)(1600) <= 2*10^4` (`piece_a`, `piece_b`,
`piece_c`, `prefactor_bound`, `quartic_equals_true_integral`); and the general-`H` scaling
(`height_into_rho`, `general_H_gronwall`, `general_H_angle_bound`, `general_H_pieces`). Exact
results:

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py
  scalar content of b4-s1-excursions-repair-corollary-c checked; sorry discharged
  three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py: ok (17 theorems; resting 17 on assumptions)

uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py
  ... ok (17 theorems; resting 17 on assumptions)     # the --sorries list is EMPTY

uv run ruff check three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py  -> All checks passed!
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py  -> 1 file already formatted
```

17 theorems, **no `sorry`**. The 17 rest only on their `given` hypotheses (the clock data, the
piece bounds, the launch-data bounds); the program checks the scalar closure of every constant
(`(3/2) <= 16/5`, `v0 W <= 5 y^2`, `I2 <= (33/10) y`, `I3 <= (33/10) y^3`, the radial `7.62`, the
Gronwall `84`, the angle `300`, `|F + w F1| <= 51/100`, the pieces `1200, 350, 50`, the general-`H`
coefficients `129, 400, 1400, 350, 50`, and the totals `(243/20)(1600) <= 2*10^4`,
`(243/20)(1800) <= 2.2*10^4`). It sees no vectors, integrals or ODEs, which are the hand work
above.

## Files

`three_bodies/leaves/b4-s1-excursions-repair-corollary-c.md` (this file) and
`three_bodies/leaves/b4-s1-excursions-repair-corollary-c.chem.py`.
