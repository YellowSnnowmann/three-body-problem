# b4-s1-excursions-b4-drift-outer-integrals-uniform: the outer-clock integrals, uniform in the launch speed

Node S1 of `LEAF_B.md` (group `s1-excursions`, inventory residual **r21**, the
`leg_time_integral` / outer-clock family). Kind: computation. Program:
`b4-s1-excursions-b4-drift-outer-integrals-uniform.chem.py`.

**Status: proved-conditional, not strictly closed.** The lemma is proved in full, with explicit
constants, for every launch speed `v0 >= 0` and every outer energy (bound, parabolic,
hyperbolic), by hand in sections 4 to 6. The program checks every scalar step and, in addition,
**mechanises the exact-Kepler specific-energy integral** and **certifies that the drop bound is
not a forward invariant** (sections 7.1). Two inputs are not shown here:

* **H1-out** — the outer force bound `R'' = -Lambda/R^2`, `|Lambda - 1| <= 26/S` of
  `notes/87-b-grazing.md` section 2 (read there; its derivation needs the note 87 first-failure
  bootstrap and the inner-force estimates, so it is an input to this leaf, not a consequence);
* **RA-1, RA-2** — the real-analysis content: the energy identity, the radial clock
  `dt/R^2 = dw/Lambda`, the bounded-variation drift, and the Beta evaluations (section 2).

No `sorry`. `strict_closed = false`, and the reason is **precise and local** (section 7.3): the
drop bound is an *a-priori* estimate reached by integrating the energy first integral over the
excursion, and `w` is *monotone increasing* along the flow, so `w <= C y` is not a forward
invariant; chemlean's only rule for motion, `lasts`, proves forward invariants only. So this one
step is irreducible under the current language, and no other rule reaches it.

This is Lemma I of `s1-spin-and-energy-drift-whole-excursion` section 2, re-derived for every
launch speed (its section 2, and `r2-g1-drift-averaging-remainder-h3` section 2), together with
the one-leg Beta bound proved in `b4-s1-excursions-beta-bootstrap`; this file gathers them into
one statement with explicit constants. It is what removes the normalised condition
`v0 <= 2/sqrt(S)` of note 87 section 2, and it supplies the `I_k` inputs to H3 and DR.

## 1. Sources, with read status

| Source | Status |
| --- | --- |
| `notes/87-b-grazing.md` sections 1 and 2 | **read** (whole file). Gives the range, the outer force `Y'' = -N/R^2 + U`, `|U| <= 60/R^4`, and the outer coefficient `w' = Lambda/R^2`, `Lambda = 1 - |h|^2/R - R^2 N.U`, `|Lambda - 1| <= 26/S`. Taken as H1-out. |
| `s1-spin-and-energy-drift-whole-excursion.md` sections 1, 2 | **read in full.** Its Lemma I is the model; this file is its standalone, mechanised form. |
| `r2-g1-drift-bootstrap-nohit.md` sections 1 to 8 | **read in full.** Its section 4 step 3 is the Beta bound; its correction 3 is the empty-excursion (`v0 = 0`) convention. |
| `r2-g1-drift-averaging-remainder-h3.md` section 2 | **read.** Its Lemma I is the same statement with constants `1.42 y`, `2.84 y`, `2.9 y`; this file gives explicit constants and the mechanisation. |
| `b4-s1-excursions-beta-bootstrap.md` sections 1 to 7 | **read in full.** The complete proof of the Beta bound by the split at `x = 1/2`; reproduced in section 6. |
| `b4-s1-excursions-dr-uniform.md` | **read in full.** The sibling that consumes these `I_k`; it uses `w <= 3.2 y`, `I2 <= 3.3 y`, `I3 <= 3.3 y^3`, `TV(R^-3) <= 2 S^-3`. |
| `LEAF_B.md` (node S1), `leaves/README.md`, `B-NONH-AUDIT.md` section 3, `CORE-c1-drift.md` | **read.** Node, status words, the `s1-excursions` residual index (r21 = Beta integral), and the hard-core verdict. |
| `chemlean/docs/specs/language.md` and `every-case.md` | **read.** The rule set used in section 7.3. |
| `notes/18-b-kepler-mean.md`, `notes/89`, `notes/108` | **not read here.** Nothing here rests on them. |

Nothing rests on a source that was only quoted: the single imported force input, H1-out, was
read in note 87 section 2 and is stated as a hypothesis below.

## 2. The two inputs and the joins no program checks

Units of note 87 (`a0 = 1`, `G` times total mass `= 1`). Fix the section radius `S`, write
`y = S^(-1/2)`, so `1/S = y^2`, `S^(-3/2) = y^3`, `S^(-3) = y^6`.

**H1-out** (note 87 section 2, read). While `R >= S`,

    R'' = -Lambda/R^2,     Lambda = 1 + lambda,     |lambda| <= 26/S.

Hence `Lambda >= 1 - 26/S > 0`.

**RA-1 (real analysis).** The two differential identities and the drift bound. With `v = R'`
and `R'' = -Lambda/R^2`, the chain rule gives `(v^2/2)' = v v' = -Lambda v/R^2 = Lambda (1/R)'`,
i.e. `d(v^2/2) = Lambda d(1/R)`; and with `w = v0 - v`, `w' = -v' = Lambda/R^2`, i.e.
`dt/R^2 = dw/Lambda`. Integrating and using `TV(1/R) <= 2/S` (the bounded variation of `1/R`,
monotone on each leg) gives, exactly,

    | v(t)^2 - v0^2 - 2(1/R(t) - 1/S) | <= 104/S^2.                              (RA-1)

**RA-2 (real analysis).** The Beta evaluations `int x^(-5/2) dx = -(2/3) x^(-3/2)` and
`int (1-x)^(-1/2) dx = -2(1-x)^(1/2)` (FTC), integral monotonicity, and the substitution
`R = B x` of the one-leg bound.

**Why the coefficient bound is needed, not optional.** RA-1 *alone* does not bound `w`: with
`Lambda = L` constant the same integration gives `w_inf (v0 + v_inf) = 2 L/S`, so `C` would be
`sqrt(2 L)`, depending on `sup Lambda` (program `two_identities_alone_need_a_constant`). The
bound `|Lambda - 1| <= 26/S` of H1-out is what makes `C` absolute.

chemlean has no integral symbol and no rule that integrates an a-priori estimate, so RA-1 and
RA-2 are read-only joins. Section 7 makes this precise and mechanises what can be mechanised.

## 3. Statement

**Excursion.** Start at `R = S`, `v(0) = v0 >= 0`. Run until the first time `T` at which `R`
returns to `S` from above, or for all `t >= 0` if it does not. The outer orbit may be a bound
ellipse of any apogee, a parabola, or a hyperbola of any excess speed. `R >= S` throughout.

**Lemma (outer integrals, uniform).** Assume H1-out and RA-1. For every `v0 >= 0`, every outer
energy, and every `t` on the excursion,

    (i)   w := v0 - v(t) <= (16/5) S^(-1/2);
    (ii)  I2 := int_0^t dt/R^2 <= (33/10) S^(-1/2);
    (iii) I3 <= (33/10) S^(-3/2),  I4 <= (33/10) S^(-5/2),  I5 <= (33/10) S^(-7/2);
    (iv)  TV(R^-3) := total variation of R^-3 over [0,t] <= 2 S^(-3).

None of the constants depends on the apogee `B`, on `v0`, on the sign of the outer energy, or
on the elapsed time. With the single constant `C = 33/10`, (i) to (iii) are
`w, I2 <= C S^(-1/2)`, `I3 <= C S^(-3/2)`, `I4 <= C S^(-5/2)`, `I5 <= C S^(-7/2)`.

## 4. Proof of the lemma

### 4.1 The case split

`v' = -Lambda/R^2 < 0` (as `Lambda >= 1 - 26/S > 0`), so `v` falls strictly, `R` has at most one
turn, and each leg is monotone in `R`. Hence exactly one of two cases holds: **N** (no turn,
`v > 0` throughout, `R -> infinity`), or **T** (a turn: `v(t_1) = 0` at `R = B = max R`, and `R`
returns to `S`). Reading case T at a time before the return uses the same estimates.

### 4.2 The speed drop (i)

By RA-1, `v(t)^2 = v0^2 + 2(1/R(t) - 1/S) + rho(t)` with `|rho(t)| <= 104/S^2`. Since
`R(t) >= S`, `1/R(t) - 1/S <= 0`, so `v(t)^2 <= v0^2 + 104/S^2`.

**Case N.** `v(t) >= 0`, so `w(t)(v0 + v(t)) = v0^2 - v(t)^2 = 2(1/S - 1/R(t)) - rho(t) <= 2/S + 52/S^2`
(the escape is monotone, so `TV(1/R) = 1/S` and `|rho| <= 52/S^2`). As `v0 + v(t) >= v0 - v(t) = w(t) >= 0`,

    w(t)^2 <= w(t)(v0 + v(t)) <= 2/S + 52/S^2 = (2 + 52/S) y^2.

For `S >= 10^12`, `2 + 52/S <= 2 + 52.10^-12 < (8/5)^2 = 2.56`, so `w(t) <= (8/5) y`. This is the
parabolic and the hyperbolic escape, for every `v0`, including a fast launch (`w <= 2/(S v0) y^2`).

**Case T.** At the turn, `v(t_1) = 0` and `R(t_1) = B >= S`, so
`v0^2 = 2(1/S - 1/B) - rho(t_1) <= 2/S + 52/S^2 < (8/5)^2/S`, giving `v0 <= (8/5) y`. For any `t`
on the excursion, `v(t)^2 <= v0^2 + 104/S^2 <= (2 + 156/S)/S < (8/5)^2/S`, so `|v(t)| <= (8/5) y`
and `w(t) = v0 - v(t) <= v0 + |v(t)| <= (16/5) y`.

(The degenerate `v0 = 0` is the empty excursion: `R''(0) < 0`, so `R < S` just after, `w = 0`.)

Both cases give `w(t) <= (16/5) y`. This is (i).

### 4.3 The moments (ii), (iii)

By RA-1, `dt/R^2 = dw/Lambda` and `Lambda >= 1 - 26/S`. Since `w` is nondecreasing, `int_0^t dw = w(t)`,
and `w(t) <= (16/5) y` by (i). So

    I2 = int_0^t dt/R^2 = int_0^{w(t)} dw/Lambda <= (16/5) y / (1 - 26/S).

As `S >= 1000`, `1 - 26/S >= 487/500`, so `(16/5)/(1 - 26/S) <= (16/5)/(487/500) = 3.2854 <= 33/10`.
Hence `I2 <= (33/10) y`. This is (ii).

By `R >= S`, `I_k <= S^-(k-2) I2 = y^(2(k-2)) I2` for `k >= 2` (the integrand is positive, so
enlarging the power only shrinks it). With `I2 <= (33/10) y`:

    I3 <= y^2 (33/10) y = (33/10) y^3,   I4 <= (33/10) y^5,   I5 <= (33/10) y^7.

This is (iii).

### 4.4 The total variation (iv)

`R^-3` is monotone on each leg: it equals `S^-3` at `R = S`, falls to `B^-3` at the turn (`B = infinity`
in case N, where it falls once to `0`), and rises back. So

    TV(R^-3) <= 2 (S^-3 - B^-3) <= 2 S^-3 = 2 y^6.

This is (iv). Companion fact, used by Theorem A: `int |v| dt/R^4 = (1/3) int |d R^-3| <= (2/3) S^-3`,
finite on the final leg too (program `radial_integral_leg`).

## 5. The constants, and why every case is covered

The two cases are exhaustive: `v` is strictly decreasing, so `{v > 0}` is an interval on which `R`
rises and `{v < 0}` an interval on which `R` falls; there is at most one turn. Case N is no turn;
case T is a turn, read at or after the return (reading before the return uses the same `v0` and `|v|`
bounds). The four numbers `(8/5), (16/5), (33/10), 2` survive, each an exact rational inequality
checked in the program:

* `2 + 52/S <= (8/5)^2`: `52 y^2 <= 0.56` for `y <= 10^-6`;
* `2 + 156/S <= (8/5)^2`: `156 y^2 <= 0.56`;
* `(16/5)/(1 - 26/S) <= 33/10`: `26 y^2 <= 1/33`;
* `(16/5) <= 33/10` and `(8/5) <= 16/5`.

The only dependence on the outer energy is through which case occurs; the bounds are the same in
all three. The only dependence on `v0` is through the case split, which covers every `v0 >= 0`.
This is the point where note 87 needed `v0 <= 2/sqrt(S)`; that condition is gone.

## 6. The one-leg Beta bound

**Claim.** For `0 < x0 <= 1`, `F(x0) := int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2)`.

**Case `x0 <= 1/2`.** Split at `1/2`. On `[x0,1/2]`, `(1-x)^(-1/2) <= sqrt2`, so by RA-2
`T1 <= sqrt2 (2/3)(x0^(-3/2) - 2 sqrt2) = (2 sqrt2/3) x0^(-3/2) - 8/3`. On `[1/2,1]`,
`x^(-5/2) <= 2^(5/2)`, so `T2 <= 2^(5/2) . 2(1/2)^(1/2) = 8`. Adding,
`F <= (2 sqrt2/3) x0^(-3/2) + 16/3`. With `z = x0^(-3/2) >= 1`, `2 sqrt2/3 <= 1` (as `8 <= 9`) and
`16/3 <= 8 <= 8z`: `F <= z + 8z = 9z`.

**Case `x0 > 1/2`.** `x^(-5/2) <= x0^(-5/2)` and `int_{x0}^1 (1-x)^(-1/2) = 2(1-x0)^(1/2) < sqrt2`,
so `F <= x0^(-5/2) sqrt2 = sqrt2 z / x0 < 2 sqrt2 z <= 9 z` (as `2 sqrt2 <= 3`). QED.

Every irrational constant reduces to the single rational fact `8 <= 9`; the program checks it
and the two closures. The float supremum `2 sqrt2/3 ~ 0.9428` reported in the parent leaf is
evidence only and is not used.

## 7. What chemlean checks, and the obstruction to strict closure

### 7.1 The exact-Kepler invariant is mechanised; the drop bound is not a forward invariant

Chemlean has no integral symbol, but it *does* have `lasts`, which proves forward invariants of an
ODE. For the exact-Kepler radial flow `R' = v`, `v' = -1/R^2` (the case `Lambda = 1`), the program
proves with `lasts`:

* `kepler_energy_integral_is_kept`: `v^2/2 - 1/R` equals the constant `v0^2/2 - 1/S` at every
  moment while `R >= S`. So the first half of RA-1 (the conservation) is *certified by chemlean*,
  not read.
* `the_drop_never_decreases`: `v0 - v` never falls, i.e. `w = v0 - v` is monotone increasing along
  the flow (`w' = 1/R^2 > 0`).

The second is the obstruction. The claim (i), `w <= (16/5) y`, is the assertion that `(16/5) y - w >= 0`
*never falls*; but `d/dt((16/5) y - w) = -1/R^2 < 0`, so the claim is **not** a forward invariant and
`lasts` cannot produce it. The program's scalar theorems then close (i) *from* the invariant:
`no_turn_drop_from_energy`, `turn_launch_speed_from_energy`, `turn_drop_from_energy` and
`drop_to_constant` check, given the conserved energy, the exact rational deductions
`w^2 <= 2/S` (case N), `v0^2 <= 2/S` (case T), `w^2 <= 8/S` (case T), and `w <= (16/5) y`.

### 7.2 The force bound is load-bearing

`two_identities_alone_need_a_constant` checks that, with `Lambda = L` constant, the two identities
give only `w^2 <= 2 L y^2`. So the constant must exceed `sqrt(2 L)`, and dropping H1-out makes the
lemma false for large `L = sup Lambda`. H1-out is not a convenience.

### 7.3 The precise obstruction

RA-1 and RA-2 are irreducible under chemlean's current rule set, and the reason is local, not
diffuse. The rules and why each cannot reach the drop bound:

* **`lasts`** proves claims that *last* (forward invariants). By 7.1 the drop bound is not one:
  `w` strictly increases. This is certified in the program.
* **`show` / `given`** decide semialgebraic facts about the current unknowns. They have no access
  to the ODE solution, so they can only check the *consequences* of the integral inputs — which is
  exactly what the program does (`no_turn_drop_bound` etc.).
* **`reaches` / `arrival`** follow a motion in steps with a per-step error bound; they need numeric
  boxes and a bounded number of steps, and give no bound uniform in `S` over the unbounded excursion.
* **`settles`** gives the existence of a limit of a one-directional formula (`w -> w_inf`) but no
  bound on that limit; it cannot bound `w` at finite time.
* **`repeats` / `for_each_n`** are discrete induction; there is no time continuum.

So the bound is reached only by *integrating the first integral* `d(v^2/2) = Lambda d(1/R)` over the
excursion and bounding the drift `int (Lambda - 1) d(1/R)` by the bounded variation of `1/R`. That is
an a-priori estimate, not a forward invariant, and no current rule produces it. A rule that does —
"integrate a stated first integral over an interval, with a bounded-variation remainder" — would be a
new proof rule and a chemlean pull request (out of scope here, per the repo rules). Hence this leaf
is `proved-conditional`, `strict_closed = false`, and the missing step is named and localised: **RA-1
(the energy identity plus the bounded-variation drift) and RA-2 (the Beta calculus)**, nothing else.

## 8. Coverage and the residual index

* **r21** (Beta integral / `leg_time_integral`): proved here (section 6), the same proof as
  `b4-s1-excursions-beta-bootstrap`, which discharges the named `sorry` `leg_time_integral` of
  `r2-g1-drift-bootstrap-nohit`.
* **r17** (pointwise inputs) and **r19** (hyperbolic arcs): proved here for every `v0` and every
  energy. The bounds are free of `B`, `v0`, the outer energy and the duration, which is what
  `r2-g1-drift-averaging-remainder-h3` and `b4-s1-excursions-dr-uniform` need for "constants free of
  `B`, `v0`, outer energy". Case N is exactly the hyperbolic/parabolic arc.
* **Feed to H3 and DR.** (i) gives the radial clock a bounded total, so `I2` is bounded; (ii) to (iv)
  are the `I2, I3, I4, I5` and `TV(R^-3)` that the averaging remainder H3
  (`r2-g1-drift-averaging-remainder-h3`) and the drift DR (`b4-s1-excursions-dr-uniform`) consume.
  Neither is closed here; this leaf is their outer input.

Not covered here: **r15** (the compact Kepler primitive `W`), **r16** (the note 87 force constants,
taken as H1-out), **r20** (uniform `|h|`, a downstream bound on `h' = Y x U`), and **r22** (the Kepler
scaling to physical units, done in `r2-g1-drift-scaling-general-range`). The four Strategy-A named
`sorry`s (`averaging_remainder_note_87_section_3`, `compact_primitive_W`, `note87_force_bounds_H1`,
`quartic_equals_true_integral`) are **not** closed by this leaf; it supplies only the outer-clock input.

## 9. Program and exact results

`uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-outer-integrals-uniform.chem.py`:

    outer-clock lemma: energy integral mechanised; drop, moments, TV, Beta checked
    ok (24 theorems; resting 20 on assumptions)

The 24 theorems split as: 4 resting on nothing (`sqrt2_square`, `two_sqrt2_le_three`,
`sixteen_over_three_le_eight`, `single_constant`); 17 scalar theorems resting only on their `given`
assumptions; the 2 `lasts` theorems (`kepler_energy_integral_is_kept`, `the_drop_never_decreases`),
resting on their `throughout`/`given`; and the assembly `outer_integrals_uniform`.

`uv run chemlean --sorries ...` lists **no** `sorry`: every theorem rests only on its assumptions.
`uv run ruff check` -> `All checks passed!`; `uv run ruff format --check` -> `1 file already formatted`.
Markdown is under 500 lines. No float run supports any claim here; the one float (`2 sqrt2/3`) is
evidence only. `uv run chemlean --sorries three_bodies/general_theorem.chem.py` belongs to the final
judge and is unaffected by this leaf (no shared file edited).
