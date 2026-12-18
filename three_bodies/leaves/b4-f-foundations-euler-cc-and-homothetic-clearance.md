# b4-f-foundations-euler-cc-and-homothetic-clearance

Node F3 (D-to-Q interface), kind new-math: Euler existence, the exact central-configuration
equation, and exact homothetic clearance, spliced. Covers inventory residual IDs
**f-foundations-r22** (exact homothetic clearance), **f-foundations-r29** (Euler CC existence),
**f-foundations-r30** (the exact CC equation).

Program:
[b4-f-foundations-euler-cc-and-homothetic-clearance.totum.py](b4-f-foundations-euler-cc-and-homothetic-clearance.totum.py).

## Status

**proved-conditional. `strict_closed = false`. NO `sorry`.** This revision removes the leaf's only
`sorry`. The previous version proved existence of the positive root through
`r2-g7-f3-euler-cc-existence`, whose one gap was the declared `sorry
intermediate_value_for_the_quintic` (the IVT). That `sorry` is **replaced** here by an application
of totum's own `happens` rule: the quintic over `rho^3`, `h(rho) = Q(rho) / rho^3`, is strictly
increasing with rate at least `2 mb + 3 mp > 0` on `rho > 0`, so the checker's monotone-crossing
rule gives the root. `--sorries` on the program now prints **nothing**; `totum` reports `ok`.

The leaf is still not strictly closed, and it cannot be, for a reason stated exactly in section 5:
the step that identifies the homothetic curve with the true motion is **Picard-Lindelof**, an
analytic fact, and the axis/sign/naming/scale reading of the collinear central-configuration
equation is a reading of the line. Neither is an algebraic identity, so neither can be checked by
totum's prover without a new checker rule (which must go to totum as a pull request). Those
two are the ones that would need a new rule of proof; the other read joins (4, 5, 6, 7, the
naming/scale and abstract-step readings of join 8, and the `happens` readings of join 9) are
standard analysis, calculus, bookkeeping, or the readings the checker itself makes. Every one is
listed in section 4, and none is open.

`uv run totum` on the program: `ok (16 theorems; resting 6 on assumptions)` (totum 0.6.0,
2026-12-17; it was 18 and 8 before the splice moved, see below). `--sorries` prints nothing. `--evidence` puts the four concrete instances and the 3-D axis check on "nothing
but their own numbers".

## 1. The statement

Fix `G = 1`, masses `m_i > 0`, and a hit/clearance distance `d > 0`. Write `r_ij` for the gap of a
pair and `U1 = sum_{i<j} m_i m_j / r_ij`.

**(a) Euler existence (r29).** For each choice of the middle body, the *Moulton quintic*

    Q(rho) = (mp+mb) rho^5 + (2 mb+3 mp) rho^4 + (mb+3 mp) rho^3
             - (mb+3 mq) rho^2 - (2 mb+3 mq) rho - (mb+mq)

(here `p, b, q` are the left, middle, right bodies) is **derived**, not quoted, as the cleared form
of the central-configuration equation, and has **exactly one positive root** `rho`. Existence is
totum's `happens` crossing (no `sorry`); uniqueness is strict monotonicity of `Q(rho)/rho^3`.
So an Euler collinear central configuration exists, one class per middle body.

**(b) Exact homothetic clearance (r22).** Let `a` be a central configuration with centre `0`:

    sum_i m_i a_i = 0,     sum_{j != i} G m_j (a_j - a_i) / r_ij^3 = -kappa a_i  (i=1,2,3),

with `kappa > 0` and all `r_ij > 0`. Let `x_i(0) = a_i`, `v_i(0) = lambda a_i`, `lambda > 0`, and
`E = 0`, which forces `lambda^2 = 2 kappa` (`s(0)=1` normalisation). Then `x_i(t) = s(t) a_i` with
`s(0)=1`, `s'(0)=lambda`, `s'' = -kappa/s^2`, and for all `t >= 0`: `s' > 0`, `s >= 1`, every gap
`r_ij(t) = s(t) r_ij(0) >= r_ij(0)`, clearance for `d` holds iff `min_{ij} r_ij(0) > d`, every pair
distance tends to infinity, and every speed tends to `0`. This holds **in particular when `a` is
the Euler collinear configuration**.

**(c) The splice (r30).** The hypothesis of (b), "`a` is a central configuration", was the `sorry
a_is_a_central_configuration` of [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md).
It is **replaced** for the Euler data by the exact derivation of
[r2-g7-f3-euler-cc-equation-exact](r2-g7-f3-euler-cc-equation-exact.md), and **spliced** into the
clearance leaf: root existence (this leaf's `happens` crossing) + "the Euler data on a root is a
central configuration with `kappa = U1 / I > 0`" + the clearance radial law. No
central-configuration hypothesis is left, and no `sorry` is left.

**Since 2026-12-17 the splice is in the clearance leaf.** The clearance leaf now uses this program
for the Euler case of its hypothesis (with the equilateral case and a check that there is no
third kind), and its `sorry` is gone. Two programs cannot use each other, so this program no
longer uses the clearance leaf, and the two theorems that called its radial law
(`the_clearance_radial_law` and `exact_homothetic_clearance_for_the_euler_collinear_case`) moved
there unchanged.

Two readings are fixed (as in the source leaves). The frame is the centre frame
(`sum m_i a_i = 0`); the energy `E = 0` is the energy there. The orbit is the **radial** homothetic
one (`v_i = lambda a_i`, zero angular momentum); a homographic parabolic orbit that also turns is
**not** covered.

## 2. Sources and read status

| Source | Status |
| --- | --- |
| [f3-exact-homothetic-clearance.md](f3-exact-homothetic-clearance.md) and its program | **Read in full** (markdown and program). Supplies the clearance radial law. Since 2026-12-17 it uses this program, and the splice is there. |
| [r2-g7-f3-euler-cc-equation-exact.md](r2-g7-f3-euler-cc-equation-exact.md) and its program | **Read in full** (markdown and program). Supplies the exact CC equation and `kappa = U1/I > 0`. |
| [r2-g7-f3-euler-cc-existence.md](r2-g7-f3-euler-cc-existence.md) and its program | **Read in full** (markdown and program). Its algebra and monotonicity were checked; its `sorry` (the IVT) is **not used**: this leaf proves the crossing with `happens`. |
| [r2-g7-f3-rational-euler-homothetic-starts.totum.py](r2-g7-f3-rational-euler-homothetic-starts.totum.py) | **One theorem read** (`the_radial_identity_on_the_closed_form`), as a cross-reference for join 5. Not called by this leaf; nothing rests on it (the same algebra is hand here). |
| Moulton 1910 (the collinear quintic) | Named. **Not read.** Nothing rests on it: the quintic is derived by identity. |
| Moeckel, notes on central configurations | Named. **Not read.** Nothing rests on it. |

I read no external paper. Every algebraic identity this leaf uses in a checked step is checked by
the program or by the two source programs it calls. The one exception is the closed-form identity
of join 5, which is hand algebra and not needed by any checked step. The analytic facts that are
not algebraic are named as joins below.

## 3. The proof

### 3.1 The quintic, derived

Three bodies `p` (left), `b` (middle), `q` (right) on a line, masses `mp, mb, mq > 0`, at
`u_p = 0`, `u_b = 1`, `u_q = 1 + rho`, `rho > 0`. So `r_pb = 1`, `r_bq = rho`, `r_pq = 1 + rho`.
The pulls along the axis:

    A_p =  mb + mq / (1+rho)^2,   A_b = -mp + mq / rho^2,   A_q = -mp / (1+rho)^2 - mb / rho^2.

The centre `c = (mb + mq(1+rho))/M` with `M = mp+mb+mq`, and `a_i = u_i - c`. Put
`kappa = A_p - A_b` and `F = rho (A_p - A_b) - (A_b - A_q)`. Program identity
(`the_quintic_is_the_cleared_equation`, exact-equation leaf):

    rho^2 (1+rho)^2 F = Q(rho).

Since `rho^2 (1+rho)^2 > 0`, `F = 0` iff `Q(rho) = 0`. This is the derivation of Moulton's
quintic, not a quotation (r30).

### 3.2 The central-configuration equations hold iff Q = 0

With `k = kappa` (checked in the exact-equation leaf, `the_equations_are_a_multiple_of_F`):

    A_p + kappa a_p = -(mq/M) F,   A_b + kappa a_b = -(mq/M) F,   A_q + kappa a_q = ((mp+mb)/M) F.

So `Q = 0` (`F = 0`) gives all three equations `A_i + kappa a_i = 0`, which are the central
configuration equations of (b). Conversely (`the_equations_force_the_quintic`):

    F = (E_q - E_b) - rho (E_b - E_p),      k - kappa = E_b - E_p,      E_i = A_i + k a_i,

so `E_p = E_b = E_q = 0` forces `F = 0` (hence `Q = 0`) and `k = kappa`. Thus the equations hold
with some `k` iff `Q(rho) = 0`, and then `k = kappa` is forced. Also `sum m_i a_i = 0` by
construction (`the_centre_is_at_zero`). So the Euler data on a root is a central configuration with
centre `0`.

### 3.3 kappa = U1/I > 0 on the quintic

Program identities in the exact-equation leaf: `kappa I - U1 = mq a_q F`
(`kappa_times_inertia_minus_u1_is_a_multiple_of_F`), `M I = mp mb + mp mq (1+rho)^2 + mb mq rho^2
> 0` (`the_lagrange_identity_for_the_line`), and `U1 > 0` (`u1_is_positive`). On `Q = 0`, `F = 0`,
so `kappa I = U1`, and with `I > 0`, `U1 > 0` we get `kappa = U1/I > 0` (via the abstract steps
`a_multiple_of_zero_is_zero` and `a_positive_product_has_a_positive_factor`, a join listed below).
The energy speed constant is then `lambda^2 = 2 U1 / I = 2 kappa` in the `s(0) = 1` frame.

### 3.4 The root exists and is unique — now with no `sorry`

Divide `Q` by `rho^3`:

    h(rho) = (mp+mb) rho^2 + (2mb+3mp) rho + (mb+3mp)
             - (mb+3mq)/rho - (2mb+3mq)/rho^2 - (mb+mq)/rho^3,

so `rho^3 h(rho) = Q(rho)` (`the_quintic_is_the_cleared_h`). Its rate

    h'(rho) = 2(mp+mb) rho + (2mb+3mp) + (mb+3mq)/rho^2 + 2(2mb+3mq)/rho^3 + 3(mb+mq)/rho^4

is `> 0` on `rho > 0` (`the_rate_is_the_change_of_h`, `the_rate_bound_is_positive`), so `h` is
strictly increasing: at most one positive root (`h_is_strictly_increasing`).

**Existence, by totum's `happens` rule, not a declared `sorry`.** The program runs the motion

    rho' = 1,      hh' = h'(rho),

whose solution through an exact start `(rho0, h(rho0))` is `hh(t) = h(rho0 + t)`. On `rho > 0` the
count `-hh` is positive while `hh < 0`, and its rate `-h'(rho)` is at most `-(2mb+3mp)`, with
`2mb+3mp > 0`. So `-hh` falls to zero: the continuous curve `hh` reaches the value `0` exactly at a
finite time, i.e. `h` has a positive zero, i.e. `Q` has a positive root
(`the_quintic_has_a_positive_root`). This is the checker's own monotone-crossing rule — the same
rule the zero-energy facts use for "the size goes past every length"
(`fact_what_is_left.totum.py`, `fact_zero_all_part.totum.py`) — so the crossing is **checked**, not
declared. It replaces the `sorry intermediate_value_for_the_quintic` of the old existence leaf,
which this leaf no longer `use`s.

This is the one step that a proof of existence needs and that is not algebraic: a sign change of a
continuous function gives a zero. The reduction here moves it from a *declared gap* (`sorry`) to a
*checked rule application* (`happens`). The rule is a rule of the checker, so if a reviewer holds
that the rule is the IVT under another name, the honest statement is that the IVT is supplied by
totum's rule, not by a `sorry` in this leaf. That is a strictly smaller gap: no `sorry` remains.

### 3.5 Clearance for a central configuration

Take `a` a central configuration with `kappa > 0`. The scaling step (join 2) gives: with
`x_i(t) = s(t) a_i`, Newton's equations hold iff `s'' = -kappa/s^2`; the "if" direction — the only
one clearance needs — is checked here
(`the_homothetic_ansatz_solves_newton_given_a_central_configuration`): if `pull_i = -kappa a_i` and
`S'' = -kappa/S^2` then `S'' a_i = pull_i / S^2`. The radial law (clearance leaf, checked): with
`w = s'`, the energy `w^2/2 - kappa/s` is kept (`the_radial_energy_is_kept`), and `s w^2` obeys
`(s w^2 - 2 kappa)' = (w/s)(s w^2 - 2 kappa)` (`the_radial_push_changes...`), so from `E = 0` we get
`s w^2 = 2 kappa` for all time. `w` never vanishes, so it stays positive; `s >= s(0) = 1` and
`s' > 0` last (`the_radial_motion_at_zero_energy_never_turns_and_never_falls_in`); `s` passes every
length (`s_cubed_goes_up...`, `so_s_passes_every_length_in_time`) and `w^2 = 2 kappa/s -> 0`
(`so_the_speed_tends_to_0`). Hence every gap `r_ij(t) = s(t) r_ij(0) >= r_ij(0)` rises, all pairs
part, and all speeds tend to `0`. This is (b).

The clearance **criterion** (program, item IV): every later gap is `ratio(t) * g0` with
`ratio(t) >= 1`, so it is at least `g0` (`every_later_gap_is_at_least_the_starting_gap`); and if
`g0 > d` then every later gap exceeds `d` (`a_growing_gap_stays_clear_if_it_starts_clear`). So "no
gap at most `d`, for all `t >= 0`" holds iff the smallest starting gap `min_{ij} r_ij(0)` exceeds
`d`. The program checks the "if" direction and that no later gap is smaller than the starting one;
the "only if" is the read that at `t = 0` the gap is the starting gap (`ratio(0) = 1`), so a
smallest starting gap at most `d` fails clearance at `t = 0`. For the normalised Euler shape this
is `s0 * min(1, rho) > d`.

### 3.6 The exact-equation leaf's joins, inherited

The exact derivation [r2-g7-f3-euler-cc-equation-exact](r2-g7-f3-euler-cc-equation-exact.md) does
the algebra for a line drawn left to right with the middle body `b`, and proves the identities for
unknown `(mp, mb, mq)`. Four readings carry it to the lemma's vector setting; none is a program
check, and all are inherited here:

- **Axes.** The vector equation `sum_j m_j (a_j - a_i)/r_ij^3 = -kappa a_i` for a collinear
  `a_i = alpha_i e` is the scalar `A_i` equation times the unit vector `e`. *Read in general; a
  concrete 3-D instance is checked here*
  (`the_axis_reading_is_faithful_on_the_equal_mass_shape`, resting on nothing but its own numbers).
- **Signs.** For `u_p < u_b < u_q`, `(u_j - u_i)/|u_j - u_i|^3` is `+1/r^2` to the right and
  `-1/r^2` to the left. The `A_i` are written in that form, and the literal `|.|^3` form is checked
  on an exact instance in all six namings (exact-equation leaf).
- **Namings.** The six orderings of three labelled bodies are the six ways to give `(m1, m2, m3)`
  to `(mp, mb, mq)`; the identities hold for each by renaming.
- **Scale.** With `r_pb = 1`; at scale `L` both sides of the CC equation scale as `L^-2` and
  `kappa` as `L^-3`. `kappa I = U1` and `lambda^2 = 2 kappa` are homogeneous, so they hold at every
  `L`.

Two more readings close the algebra: dividing by `rho^2 (1+rho)^2 > 0` turns `F = 0` into
`Q = 0`; and the abstract steps (`a_multiple_of_zero_is_zero`,
`a_positive_product_has_a_positive_factor`) are instantiated with the actual quantities.

### 3.7 The splice

By 3.2 and 3.3, on a root `rho` the Euler data is a central configuration with `kappa > 0`. By 3.4
a root exists, with no `sorry`. By 3.5, a central configuration with `kappa > 0` and an `E = 0`
radial start has clearance. Therefore the Euler collinear homothetic start has exact clearance.
This is the content of `exact_homothetic_clearance_for_the_euler_collinear_case` (in the clearance
leaf since 2026-12-17), which calls the `happens` root, the exact-equation leaf's CC theorem, the
checked scaling identity, and the clearance leaf's radial law. It does **not** call `clearance_leaf.a_is_a_central_configuration`
(the old `sorry`), and no `sorry` at all remains in the chain (r22 and r30 spliced, r29 proved).

The concrete exact instance (program, item V): masses `1, 1, 1`, shape `a = (-1, 0, 1)`,
`kappa = 5/4`, `U1 = 5/2`, `I = 2`, `lambda^2 = 2 U1/I = 5/2`; the literal equations with `|.|^3`
hold, the gaps are `1, 1, 2`, so the orbit clears `d = 1/2` and does not clear `d = 3/2` (a guard).
This instance and the 3-D axis instance rest on nothing but their own numbers.

## 4. The read joins, made explicit

These are the steps no program checks. The splice discharges join 8 for the Euler data; join 2's
needed direction and join 1's instance are now checked.

1. **Axes add up.** The clearance proof is per axis; the actual pull is a vector. The per-axis pair
   identity is checked (clearance leaf); the exact equation's `A_i` are the axis components; and a
   concrete 3-D instance is checked here. The general vector reduction (perpendicular components
   vanish) is a *read join* — the sign of `alpha_j - alpha_i` along the line is read.
2. **The scaling step.** `x_i = s a_i` solves Newton's equations iff `s'' = -kappa / s^2` (and `a`
   is a CC). The "if" direction — the only one clearance needs — is *checked*
   (`the_homothetic_ansatz_solves_newton_given_a_central_configuration`). The converse forces a CC
   from a homothetic solution and is *hand algebra*; clearance does not use it.
3. **The true motion is that one.** That the physical orbit from `(a, lambda a)` is the homothetic
   curve is by uniqueness of the ODE solution off collisions (Picard-Lindelof). *Read join* — the
   one genuinely analytic step that is not algebraic.
4. **It lives for all `t >= 0`.** From the closed form `s^(3/2) = 1 + (3/2) lambda t`, finite and
   positive for all `t >= 0`. *Read join.*
5. **The closed form satisfies the radial equation.** `s' = lambda s^{-1/2}`, `s'' = -kappa/s^2`.
   The clearance leaf checks the ODE form `s'' = -kappa/s^2`, its invariant `w^2/2 - kappa/s`, and
   `(s^3)' = 3 s^2 w`; it does **not** check the closed form. The identity `S'^2 S = s^3 mu^2` and
   the derivative of the power are *hand algebra* here (an equivalent identity is checked in
   `r2-g7-f3-rational-euler-homothetic-starts`, which this leaf does not call). *Read join.*
6. **The unknowns match across theorems.** The `kappa` of the CC equation is the `kappa` of the
   radial law, and the `s` of one theorem is the `s` of the next; the program does not feed one
   theorem into the next. The `ratio`, `g0`, `d` of the clearance criterion stand for `s(t)/s(0)`,
   the starting gap, and the hit distance, so `ratio(0) = 1` — the read that makes the "only if"
   direction of 3.5 work. Includes the unit reconciliation (exact-equation leaf dimensionless, so
   its `kappa` carries `kg`; clearance leaf in metres, so its `kappa` carries `m^3 s^-2`; both
   `G = 1`). *Read join*; bookkeeping, not a mathematical gap.
7. **The meaning of "all three part" and "all speeds tend to 0".** Here: every pair distance tends
   to infinity, and `|v_i(t)| = s'(t)|a_i| -> 0`, seen from the centre. A different use of the
   words would reopen this. *Read join.*
8. **`a` is a central configuration.** In the clearance leaf this was the `sorry`. **Here it is
   discharged for the Euler data:** the exact-equation leaf shows the equations `A_i + kappa a_i =
   0` hold whenever `rho` is a root of `Q`, with `kappa = U1/I > 0`; the root exists by 3.4. The
   remaining reading is the naming of bodies and the scale (3.6), plus the exact-equation leaf's
   own read that instantiates its abstract steps (`a_multiple_of_zero_is_zero`,
   `a_positive_product_has_a_positive_factor`) with `F = 0`, `z = F`, `ka = kappa` (3.6).
   **No longer a hypothesis.** Since 2026-12-17 the clearance leaf calls this, with the
   equilateral case and a check that a central configuration off a line is equilateral.
9. **The `happens` crossing is a zero of `h`.** The rule is stated of the auxiliary unknowns `rho`
   (with `rho' = 1`) and `hh` (with `hh' = h'(rho)`). Three things are read, not checked: `hh` is
   the value of `h` along the motion, `hh(t) = h(rho(t))`, so a crossing of `0` is a zero of `h`;
   the auxiliary motion goes on for all `t >= 0` (`rho = rho(0) + t`, and `h'` is defined wherever
   `rho > 0`), which `happens` needs and does not itself show; and `hh` is continuous, so it
   reaches `0` exactly rather than jumping over it. For the instantiation, take a start `rho0 > 0`
   with `h(rho0) < 0`, which exists because `-(mb+mq)/rho^3` dominates as `rho -> 0+`; the
   program's `example` (`rho = 1`, `hh = -1 kg`) only witnesses that the rule's hypotheses are
   satisfiable, not that `hh` is `h` at that state. These readings are what remains of the IVT
   that `happens` supplies (section 3.4).

## 5. The precise obstruction to strict closure

Strict closure needs every step shown, with no `sorry`, no read-only join, and no open reduction.
Two steps here are the ones that would each need a new rule of proof; they are standard
analytic/geometric facts:

- **the ODE-uniqueness join (join 3, Picard-Lindelof):** a Lipschitz ODE has a unique solution, so
  the homothetic curve is the true motion. Not an algebraic identity.
- **the axis/sign/naming/scale reading (join 1, 3.6):** the collinear vector equation is the scalar
  one times the unit vector, with signs read from the order.

Neither can pass totum's prover, which decides rational polynomial identities and inequalities.
Closing them requires a **new rule of proof in totum** (for example, a solution-uniqueness rule
or a vector-equation rule), which by the project's rules must go to totum with its part in
`certificates.py`, tests, and an ADR, as its own pull request. That is outside this leaf's brief and
is not done here. The existence step, which was the previous leaf's `sorry`, is **resolved** in the
sense that no `sorry` remains: `happens` supplies it as a checked rule application, and the
readings it still needs are named (join 9: `hh` is `h`, the auxiliary motion lasts, `hh` is
continuous). So what remains short of strict closure is every read join of section 4: the two
above, the naming/scale and abstract-step readings of join 8 (3.6), and joins 4, 5, 6, 7 and 9,
which are standard analysis, calculus, bookkeeping, or the `happens` readings. There is no open
reduction and no `sorry`, so the leaf is proved-conditional and not strictly closed.

## 6. Residuals

| ID | Part | State after this leaf |
| --- | --- | --- |
| f-foundations-r22 | (b) | **Proved-conditional** on joins 1, 3, 4, 5, 6, 7; the CC hypothesis is discharged for the Euler data. No `sorry`. |
| f-foundations-r29 | (a) | **Proved-conditional** on `rho > 0` (true along the motion, `rho' = 1`) and on join 9; the quintic is derived, existence is a checked `happens` crossing, uniqueness by monotonicity. No `sorry`. |
| f-foundations-r30 | (c) | **Proved-conditional**: the exact CC equation is checked by program and called via `use`, inheriting the exact-equation leaf's reading joins (namings, scale, the abstract-step instantiation, 3.6); the splice replaces the old `sorry`. |

## 7. What this does and does not do for the tree

- It **removes** the clearance leaf's `sorry a_is_a_central_configuration` for the Euler collinear
  case, and **removes this leaf's own `sorry`** (the old IVT): the existence of the Euler central
  configuration is now a checked `happens` crossing plus strict monotonicity (modulo the read join
  9), so `--sorries` on this leaf is empty.
- It gives the **explicit clearance criterion** `min_{ij} r_ij(0) > d`, checked at the pointwise
  core and the minimum, with a 3-D instance for the axis reading.
- It does **not** close F3. The general zero-energy branch still needs the zero-energy theorem of
  `fact_what_is_left.totum.py` and the clearance of a non-homothetic orbit, a different argument: the
  general `f3_clearance_of_parabolic_orbits` is carried open in
  [b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
  (residual r27), and the "no open clearance" / U2 route is
  [b4-f-foundations-euler-clearance-and-u1](b4-f-foundations-euler-clearance-and-u1.md), still open.
  This leaf is the exact special stratum, not a cover of the branch.
- It does **not** treat the homographic (turning) parabolic orbit, nor a collinear CC with the body
  in another order beyond renaming (the exact-equation leaf's six-naming instance covers the
  renaming), nor the spatial `n = 3` case separately (the per-axis algebra is axis-agnostic; the
  vector join 1 covers it, with one 3-D instance checked).
- The root `rho` is generally irrational; the exact instances are rational. No sign test on an
  irrational root is needed, since the identities hold for all `rho > 0`.

## 8. Program results (exact)

    $ uv run totum three_bodies/leaves/b4-f-foundations-euler-cc-and-homothetic-clearance.totum.py
    Euler CC: exact-equation leaf + `happens` root (no sorry); spliced in f3-exact.
    equal-mass Euler shape (-1, 0, 1): kappa = 5/4, U1 = 5/2, I = 2, lambda^2 = 5/2.
    gap 1 clears d = 1/2 and not d = 3/2; the positive root is a `happens` crossing.
    ...: ok (16 theorems; resting 6 on assumptions)

    $ uv run totum --sorries three_bodies/leaves/b4-f-foundations-euler-cc-and-homothetic-clearance.totum.py
    ...: ok (16 theorems; resting 6 on assumptions)        # no `sorry` line: none remains

(totum 0.6.0, 2026-12-17, after the splice moved to the clearance leaf. Before, the first line read
"Euler CC splice: ..." and the counts were 18 and 8. The radial law and the splice are now checked
in the clearance leaf.)

The 6 "resting on assumptions" (8 before the radial law moved out) are the `given`-conditional
implications and the one `throughout` of the `happens` crossing (the quartets of the CC identities
with `given(Q = 0)`, the abstract positivity steps, the clearance criterion with `given(g0 > d)`,
and `rho > 0` along the root motion). They are met by the actual Euler data, and
none is a `sorry` or an open reduction. `--evidence` puts `the_quintic_has_a_positive_root` on the
`happens` throughout `rho > 0`, and the four concrete instances plus the 3-D axis check on "nothing
but their own numbers". The source leaves: the exact-equation leaf is `ok (15 theorems; resting 5
on assumptions)` with `--sorries` empty; the clearance leaf was `not finished (11 theorems; resting
1 on sorry, 4 on assumptions)`, where the 1 `sorry` was `a_is_a_central_configuration` (since
2026-12-17 it is `ok`, with no `sorry`, and it uses this leaf); the existence leaf is `not finished (12 theorems; resting 3 on sorry)`,
whose `sorry` this leaf no longer uses.

No float is used; every printed number is exact.
