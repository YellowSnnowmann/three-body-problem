# b4-m2-transfers-a5-section-floor: the section constant and the hysteresis dwell

Group `m2-transfers` (M2 changes of the nearest pair), in the `mechanical-sandwich`
strategy. Residual ids **m2-transfers-r11** (the section constant `delta`) and
**m2-transfers-r21** (the hysteresis dwell time and switch count). Serves nodes M2 and S2
of [LEAF_B.md](../../LEAF_B.md). Program:
[b4-m2-transfers-a5-section-floor.chem.py](b4-m2-transfers-a5-section-floor.chem.py).

This file supplies the two finite constants the later compact-segment and transfer
arguments consume: the explicit `delta` that makes the section
`S = max(S1, 6 b0, 2 b0/delta)` finite, and the dwell `tau_h` with its switch count. It
does **not** prove B3's phase walk, bounded diameter, the S2 floor, or node M2.

This is a new version of this same leaf. It supersedes the previous version here, the
`r11` half of [b4-m2-transfers-section-and-kink-repair](b4-m2-transfers-section-and-kink-repair.md)
(Part A) and the `r21` half of
[b4-m2-transfers-dwell-and-reentry-interface](b4-m2-transfers-dwell-and-reentry-interface.md)
(Part A). Those older files are not edited. What is new against the previous version: the
**algebraic core of the Lipschitz bound is now machine-checked** (Cauchy–Schwarz, the
square-to-band step, and one division), where before `|g'| <= V` was a bare `given`; the
**far-body geometry algebra is machine-checked** given the two triangle inequalities; the
**pair-speed comparison is machine-checked**; and the **B3 threshold `S*` is separated out**
as a finite constant the section alone does not supply.

## 1. Status

**proved-conditional, `strict_closed = false`.**

* **Half A, the section constant.** Proved. The algebra is exact and machine-checked:
  `delta` is the mass ratio, `S` is finite, the far-body bounds give the strict order, and
  the separation margin `delta D - 2 b0` is positive. What is not machine-checked are the
  two triangle inequalities (J-triangle), the reading that B4's `delta` is this ratio (J-b4),
  and the continuity that makes the far-body identification locally constant in time (J-flow).
  It is also a correction of the wording: `delta` cannot be a distance "gap floor"
  (Lemma A.4); the dimension forces the mass ratio.
* **Half B, the dwell.** Proved up to the chain rule (J-chain) and the exact `t > 0`
  restriction. The speed constant, the pair-speed comparison, **the gap-rate band
  `-V <= g' <= V`** (Cauchy–Schwarz + square-to-band + division), the rate invariant
  `f(t) <= 2V t` (by chemlean's `lasts`), the dwell inequality and the count are all
  machine-checked. The one calculus join left is the chain rule `g g' = q.u`, which
  chemlean has no rule for; the first-change existence (J-ivt) is not used by the bound.
* **The B3 reduction.** A distinct obligation, named as the one `sorry`,
  `b3_admission_reduces_to_the_window_floor`. B3 proves it conditional on its four-phase
  sign walk J7, a hand step there. The finite section does not supply it: B3 needs its own
  finite threshold `S*`, and the section that serves both is
  `max(S1, 6 b0, 2 b0/delta, S*)` (Lemma A.3).

No rational start is decided. No node closes. No dependence on subtree H: every inequality
here uses only the energy, the masses, the hit distance and the section, and none uses the
polar band.

**Why strict closure is impossible here (the precise obstruction).** Three independent
reasons, none removable inside this leaf. (1) The statement as worded — a positive *distance*
gap floor — is false (Lemma A.4); only the dimensionless mass ratio exists. (2) The dwell's
enabling analytic fact `|g'| <= V` is a differentiability statement; chemlean has no
derivative rule, so the chain rule stays a hand join however much of the surrounding algebra
is checked. (3) B3's reduction rests on the four-phase sign walk of `J = r r'`, a
real-analysis argument about the outer radial equation, wholly separate from the section and
the dwell. So this leaf can be *conditional* at best; it is not a closed node.

## 2. Sources and joins

| Source | Read status |
| --- | --- |
| `c5-s2tail-B1-gap-bound-from-energy.md`, parts 1 to 3 | **read in full**. `gmin <= b0 = Sigma/W`, the `R` reading. |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md`, sections 6.1 to 6.6 | **read in full**. Theorem F, its `T*`, `S*`, the phase walk J7 and its `sorry`. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md`, sections 1 to 5 | **read in full**. `delta`, `S = max(S1, 6 b0, 2 b0/delta)`, the far-body geometry. |
| `s2-hysteresis-dwell-time.md`, sections 2 to 5 | **read in full**. The exact rule, `V`, `tau_h`, the count, the `t = 0` exception. |
| `b4-m2-transfers-section-and-kink-repair.md` (Part A) | **read in full**. Superseded here for `r11`. |
| `b4-m2-transfers-dwell-and-reentry-interface.md` (Part A) | **read in full**. Superseded here for `r21`. |
| `B-NONH-AUDIT.md`, group 7 (`m2-transfers`, r8-r22) | **read**. Fixes the residual ids r11, r21. |
| Note 107 | **not opened.** Quoted only through the leaves; nothing here rests on it. |
| Outside literature | **none** read or used. |

Joins no program checks. Each is a hand proof, not a quoted claim.

1. **J-chain.** Where `q != 0`, `g = |q|` is differentiable and `g g' = q.u`, and
   `d/dt (q.q) = 2 q.u`. This is the chain rule applied to `|q|^2 = q.q`. Standard calculus;
   chemlean has no derivative rule. Everything after the chain rule is machine-checked.
2. **J-triangle.** The two triangle inequalities of B4 section 3:
   `R_{k'} >= r_{k'i} - (m_j/mu) r_ij` and `R_i <= r_ij + (m_{k'}/(m_j+m_{k'})) r_{jk'}`.
   Standard geometry; the algebra they feed is checked.
3. **J-energy.** The Lagrange identity gives `|u_ab|^2 <= 2 U / mu_ab`, and `U <= Sigma/d`.
   Standard (one coordinate checked in the older leaves; the vector case is read). The
   `mu_ab >= mu_min` comparison below it is machine-checked.
4. **J-ivt.** The intermediate-value step for the first change time (well posedness of the
   rule): the set `{t >= t1 : g_Q >= h gmin}` is closed and misses a right neighbourhood of
   `t1`, so its first point, if any, is a change. Not used by the dwell bound.
5. **J-b4.** B4's `delta` is the mass ratio of Lemma A.1, and at a turn the far body is the
   third body of the strictly nearest pair. A reading of B4 sections 1 and 3; the algebra it
   feeds is checked.
6. **J-b3.** B3 Theorem F and its J7 phase walk. Carried as the named `sorry` below.
7. **J-start.** The `lasts` rate rule proves the invariant conditional on it holding at the
   start; the start value `f(t1) <= 0` is the hypothesis `Q` minimal at `t1`, given.
8. **J-flow.** With no collision the motion is continuous and each gap and Jacobi distance is a
   continuous function of time. The strict order `R_{k'} > R_i, R_j` of Lemma A.3 therefore
   persists on a neighbourhood, which is what makes the far-body identification `Rmax = R_{k'}`
   locally constant in time. Standard; the program checks only the algebra. The symmetric case,
   the largest gap being `r_{k'j}` rather than `r_{k'i}`, is the relabelling `i <-> j` and gives
   the same bounds.

## 3. Setting and notation

`G = 1`. Masses `m_1, m_2, m_3 > 0`. Energy `E = -W < 0`. Write
`Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `b0 = Sigma/W`. `S1` is the fixed section of
`the_end_state`, and `S*` is B3's threshold. For a pair `{i,j}` with third body `k`,
`mu = m_i+m_j`, `c_k = m_k mu`, `u = E_pair(i,j) - E`, and `R_k` is the distance from `x_k`
to the pair centre. A pair change is an event of the hysteresis rule of Part B.

    delta = min over ordered pairs (a,b) of  m_a / (m_a + m_b),
    S     = max(S1, 6 b0, 2 b0 / delta),   S_tot = max(S1, 6 b0, 2 b0/delta, S*).

In Part B: `d > 0` is the hit distance (every gap `>= d`), `g_P` is the gap of pair `P`,
`gmin = min_P g_P`, `h > 1` is the band factor, `V^2 = 2 Sigma/(d mu_min)` with `mu_min`
the least pair reduced mass.

---

## Part A. The section constant `delta`

### A.1 What the task asks, and the dimensional correction

The task asks for "a positive gap floor `delta > 0` on every level past S1". Taken as a
*distance* floor this is impossible, for two reasons.

1. **Dimension.** `S1` and `b0` are lengths. For `S = max(S1, 6 b0, 2 b0/delta)` to be a
   length, `2 b0/delta` must be one, so `delta` must be **dimensionless**. A distance floor
   would make `2 b0/delta` dimensionless and the `max` meaningless.
2. **No energy floor.** B1 gives only `gmin <= b0`, an *upper* bound on the smallest gap
   (Lemma A.4). No positive distance floor follows from the energy.

So `delta` is the dimensionless mass ratio (Lemma A.1), and the positive quantity the
section really buys is the separation margin `delta D - 2 b0 > 0` (Lemma A.5).

### A.2 Lemma A.1: `delta` is a positive mass ratio in `(0, 1/2]`

For one unordered pair `{i,j}` the two ordered ratios `m_i/(m_i+m_j)`, `m_j/(m_i+m_j)` are
positive and sum to `1`, so their minimum is positive and at most `1/2`. Taking the least
over the three pairs,

    delta = min_{a<b} min(m_a, m_b)/(m_a + m_b)  in (0, 1/2],

a positive rational fixed by the masses alone, independent of `W` and `S1`. Program:
`delta_is_a_positive_mass_ratio` (`ri > 0`, `rj > 0`, `ri + rj == 1`, `min(ri,rj) > 0`,
`min(ri,rj) <= 1/2`). QED

### A.3 Lemma A.2: the section is finite from the data, with or without `S*`

With `W, Sigma, delta, S1 > 0`: `b0 = Sigma/W > 0`, `6 b0 > 0`, `2 b0/delta > 0`, so
`S = max(S1, 6 b0, 2 b0/delta)` is positive, at least each argument, and a fixed rational.
Program: `the_section_is_positive_and_finite`. **Correction.** B3's own theorem (Theorem F)
holds past a *different* threshold `S*`, finite by B3 section 6.6 but not implied by the
three terms of `S`. The section that serves both the far-body geometry (`>= 2 b0/delta`) and
B3 (`>= S*`) is `S_tot = max(S1, 6 b0, 2 b0/delta, S*)`, again positive and finite from the
data. Program: `the_combined_section_is_finite`. So the finite section the task asks for
exists; the point is that B3's reduction is not a property of `S` alone.

### A.4 Lemma A.3: the far-body geometry algebra, and the strict order

At a turn with `Rmax = R > S`, the largest gap `D` obeys `D >= R > S >= 2 b0/delta`, so
`delta D > 2 b0`. From B4 section 3 (J-triangle), with `{i,j}` the nearest pair
(`r_ij <= b0`) and `k'` the third body:

    R_{k'} >= r_{k'i} - (m_j/mu) r_ij >= D - b0,
    R_i    <= r_ij + (m_{k'}/(m_j+m_{k'})) r_{jk'} <= b0 + (1 - delta) D.

The two bound *derivations* are machine-checked given the triangle inequalities and the
hypotheses `m_j/mu <= 1`, `r_ij <= b0`, `r_{jk'} <= D`, `share <= 1 - delta`: programs
`the_far_body_is_at_least_D_minus_b0` and `a_pair_member_is_at_most_b0_plus`. Then
`D - b0 > b0 + (1 - delta) D` (the difference is `delta D - 2 b0 > 0`), so
`R_{k'} > R_i, R_j`: program `the_separation_margin_is_positive_above_the_section`. Hence
`Rmax = R_{k'}` with `k'` the third body of the strictly nearest pair, locally constant in time
(J-flow). QED

### A.5 Lemma A.4: the energy bound is not a positive distance floor

B1 says `gmin <= b0 = Sigma/W`. For any proposed floor `f > 0`, take `W > Sigma/f`; then
`b0 < f`, and `gmin <= b0` is consistent with `gmin < f`. So no positive distance floor can
be read off the energy. The only distance floors available are `d` (NOHIT) and the S2
obligation `NB(d, S1)`. Program: `the_energy_bound_gives_no_positive_distance_floor`. QED

### A.6 Residual r11

Covered: the section constant is the explicit mass ratio `delta in (0,1/2]` (Lemma A.1),
positive on every level and past `S1`; the section is finite from the data (Lemma A.2), and
so is the combined section carrying B3's `S*`; the positive margin is `delta D - 2 b0 > 0`
(Lemma A.3); no distance "gap floor" is available or needed (Lemma A.4). The non-machine
steps are J-triangle (two triangle inequalities) and J-b4 (that B4's `delta` is this ratio).

---

## Part B. The exact hysteresis rule and the dwell `tau_h`

### B.1 The rule, and the `t = 0` exception

A state of the rule is the current pair `P`, taken at time `t_1`.

* The change time is the first `t >= t_1` with `g_P(t) = h gmin(t)`, if any.
* At a change the new pair `Q` is **any pair with `g_Q = gmin` at that time** (a global
  minimiser). "Changes when the ratio crosses the edge" is too loose: with two qualifying
  pairs the proof needs the global-minimiser rule.
* **At `t = 0`** the initial pair `P_0` is arbitrary. If `g_{P_0}(0) >= h gmin(0)` there is
  a change at `0`. Only the inequality `g_{P_0}(0) >= h g_Q(0)` is known at `t = 0`, not
  equality; so the band-edge statement (iii) of `s2-hysteresis` is claimed for `t > 0`
  only. Program: `the_t_zero_change_is_only_an_inequality`.

**Well posed (J-ivt).** If `P` changes to `Q` at `t_1 > 0`, then `g_Q(t_1) = gmin(t_1) <=
g_X(t_1)` for all `X` and `g_P(t_1) = h g_Q(t_1)`. Since `g_Q(t_1) > 0` and `h > 1`,
`g_Q(t_1) < h gmin(t_1)`, so the switch condition for `Q` fails strictly on a right
neighbourhood. The set `{t >= t_1 : g_Q(t) >= h gmin(t)}` is closed and misses a right
neighbourhood of `t_1`; its first point, if the set is nonempty, is `t_2 > t_1` with
`g_Q(t_2) = h gmin(t_2)`. This existence is J-ivt, not shown in the program, and **not
needed** by the dwell bound, which is about any such pair `t_1 < t_2`.

### B.2 Lemma B.1: the speed constant and the pair-speed bound

Put `u_a = v_a - v_{cm}`. The Lagrange identity gives `m_a|u_a|^2 + m_b|u_b|^2 >= mu_ab
|v_a - v_b|^2` with `mu_ab = m_a m_b/(m_a+m_b)`; the third body adds a nonnegative term, so
`T >= mu_ab |v_a-v_b|^2/2`. With `E = T - U < 0`, `T < U`, and each gap `>= d` so `U <=
Sigma/d`:

    |v_a - v_b|^2 <= 2 U / mu_ab <= 2 Sigma / (d mu_ab) <= 2 Sigma / (d mu_min) = V^2,

the last step because `mu_ab >= mu_min > 0`. Programs:
`the_speed_constant_is_two_sigma_over_d_mu_min` (the identity `V^2 d mu_min = 2 Sigma`,
`V > 0`) and `the_pair_speed_is_at_most_V` (the `mu_ab >= mu_min` comparison). The Lagrange
identity and `U <= Sigma/d` are J-energy. QED

### B.3 Lemma B.2: the gap rate is in `[-V, V]` (the Lipschitz bound, now algebra-checked)

Let `q` be a relative position (`g = |q| > 0`) and `u = q'` its velocity with `|u|^2 <= V^2`.
The chain rule (J-chain) makes the rate `w = g'` obey `g w = q.u`. Then, with `s = q.u`:

1. **Cauchy–Schwarz.** `s^2 <= (q.q)(u.u)`. Machine-checked as a sum of squares
   (`(q.q)(u.u) - s^2 = sum_{i<j}(q_i u_j - q_j u_i)^2 >= 0`).
2. **Scale.** `(q.q) = g^2` and `(u.u) <= V^2` give `s^2 <= (g V)^2`.
3. **Square to band.** `g V >= 0`, so `-g V <= s <= g V`.
4. **Divide.** `g w = s` with `g > 0` gives `-V <= w <= V`.

Steps 3 and 4 are the helper programs `squares_give_the_band` and
`a_positive_factor_keeps_the_bound` / `a_positive_factor_keeps_the_lower_bound`; the whole
chain is `the_gap_rate_is_between_minus_V_and_V`. So the gap rate is bounded by `V`, from
the energy and Cauchy–Schwarz, with only the chain rule assumed. QED

### B.4 Lemma B.3: the gap difference never rises faster than `2V`

Let `f = g_Q - g_X`, a difference of two gap lengths, with rates `w_Q = g_Q'`, `w_X = g_X'`.
By Lemma B.2, `|w_Q| <= V` and `|w_X| <= V`, so `f' = w_Q - w_X <= 2V`. Hence the clock
`2 V t - f` never falls; with `f(t_1) <= 0` at the start (`Q` minimal there), it stays
`>= 0`, i.e. `f(t) <= 2 V (t - t_1)` for all `t >= t_1`. Program:
`the_gap_difference_never_rises_faster_than_twice_the_speed`; the sign `2V - (w_Q - w_X)
>= 0` is shown, and the maintenance of `2 V t - f >= 0` is proved by chemlean's `lasts`
rate rule with the start `f(t_1) <= 0` as the given J-start. QED

### B.5 Lemma B.4: the dwell `tau_h`, and the count

Let `t_1 < t_2` be consecutive changes, `P -> Q` at `t_1` and `Q -> X` at `t_2`, where `X`
is a global minimiser at `t_2`. At `t_2`, `g_Q(t_2) = h g_X(t_2)`, so

    f(t_2) = g_Q(t_2) - g_X(t_2) = (h-1) g_X(t_2) >= (h-1) d.

By Lemma B.3, `f(t_2) <= 2 V (t_2 - t_1)`, hence `t_2 - t_1 >= tau_h = (h-1) d / (2V)`.
Program `the_dwell_time_follows_from_the_rate_bound`. If changes occur at `t_1 < ... < t_N`
in `[0,T]`, each consecutive pair is `>= tau_h` apart, so `t_N >= t_1 + (N-1) tau_h` with
`t_1 >= 0`, giving `N <= 1 + T/tau_h = 1 + 2 V T/((h-1) d)`. Program
`the_change_count_is_bounded_by_one_plus_T_over_tau`. For `T = infinity`, `t_n >= (n-1)
tau_h`: the change times are strictly increasing and tend to infinity, and every compact
`[0,T']` meets at most `1 + T'/tau_h` of them, so the sequence of Jacobi-variable changes is
well defined and **locally finite**; it may be infinite. QED

### B.6 Residual r21

Covered: the exact global-minimiser rule and its `t = 0` exception (B.1), the dwell
`tau_h = (h-1)d/(2V)` (B.5), the count `N <= 1 + 2VT/((h-1)d)` and local finiteness. The
speed constant, the pair-speed comparison, the **gap-rate band**, the rate invariant and the
dwell/count arithmetic are machine-checked; the only calculus join on this path is the chain
rule (J-chain). The bound is valid for `t > 0` in the band-edge sense; the dwell itself
holds between any consecutive changes at `t_1 >= 0`. The first-change existence (J-ivt) is
not on the bound's path.

---

## Part C. The B3 interface (an obstruction, not proved here)

The lemma's first half says the finite `S` makes "B3's admission test reduce to a
finite-window floor". That reduction is B3 Theorem F (B3 sections 6.1 to 6.7): there are
explicit `T* = max(T_ax, T_spin)` and `S*`, both finite, so that a launch state past `S*`
that keeps every gap `>= d` for time `T*` after the launch is admitted with clearance
`(1-theta) d`. The only non-state input is that window floor.

This leaf supplies the finite section `S` (Lemma A.2) and the combined section `S_tot`
carrying `S*`, and nothing more on that side. The reduction itself is **not** a consequence
of the section constant or the dwell: it is the four-phase sign walk of `J = r r'`, B3's
J7, a hand real-analysis argument about the outer radial equation. It is named here as the
program's one `sorry`:

    b3_admission_reduces_to_the_window_floor

so the dependency is visible and is not claimed as closed. The interpretation of the window
floor as the S2 obligation `NB(d, S1)` is also not proved here.

## 4. What this closes, and what it does not

**Supplies.** The explicit positive section constant `delta` (mass ratio in `(0,1/2]`), the
finite section `S` and the combined section carrying `S*`, the positive separation margin
`delta D - 2 b0 > 0`, the correction that the energy gives no distance floor, and the dwell
`tau_h` with its count and local finiteness. New against the previous version: the
Lipschitz bound's Cauchy–Schwarz core, the far-body geometry algebra, and the pair-speed
comparison are machine-checked.

**Does not.** It does not prove B3's phase walk (named `sorry`), hence not the reduction of
admission to the bounded window; not bounded diameter (`sup R_n < infinity`) or kind O
(B4's open Lemma B4); not the S2 all-time floor `NB`; not the pair identity `ID` at the next
launch; not node M2 or node S2. No rational start is decided. The exact interface is stated:
the section is finite, admission needs the gap floor on `[t_L, t_L + T*]` past `S*`, and
both `S*` and that floor are outside this leaf.

## 5. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-a5-section-floor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a5-section-floor.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a5-section-floor.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a5-section-floor.chem.py
```

Reported:

    b4-m2-transfers-a5-section-floor.chem.py: not finished (19 theorems; resting 1 on sorry, 18 on assumptions)

`--sorries` lists exactly one:

    theorem 'b3_admission_reduces_to_the_window_floor'
      to show: B3 Theorem F and its J7 four-phase sign walk: admission reduces to the gap
      floor on the bounded window [t_L, t_L + T*]; c5-s2tail-B3 section 6.4

The 18 "resting on assumptions" are the theorems taking their hypotheses as `given` (the
`lasts` rate bounds, the triangle inequalities, the chain rule, the section data); they are
not `sorry`s. `ruff check` and `ruff format --check` pass. No float is used: every number is
exact rational, and the speed and dwell constants are carried by their defining identities
(`V^2 d mu_min = 2 Sigma`, `tau_h 2V = (h-1) d`), so no root is taken. Full checks (ruff on
the repo, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final judge; no
file there changed.
