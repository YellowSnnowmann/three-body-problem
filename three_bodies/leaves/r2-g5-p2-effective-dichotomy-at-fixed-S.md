# Effective dichotomy at fixed S (serves g5-p2)

Kind: new math. Status: **reduced.** Parts (a) and (c) of H16 are given explicit
numbers for one explicit family, from the cone argument of note 16, which is a
hand proof that needs review. The uniform-in-T bound `dF(T)/dv >= S^(-1/2)` of the
p2 leaf, section 6.2, is **not** obtained, and the cone argument cannot give it
(section 6). It is not needed for the dichotomy. It is needed for C^1 only.
Program: [the .totum.py](r2-g5-p2-effective-dichotomy-at-fixed-S.totum.py)
(22 theorems, 3 resting on sorry, see section 8).

## Joins by reading, and sources

- Note 16, sections 1 to 4 and 7 to 9: **read.** Hand proof, header says it needs
  review. Section 7 gives the explicit family and the cone constants. I re-derived
  the tidal constants of section 3 and the first-order drift bounds. I did **not**
  re-derive the angle and inverse-map bounds (`|Theta_c| <= 21`, `D <= 10(...)`,
  the `F`, `F_c`, `F_cc` bounds). They are quoted from note 16 section 7 and
  held in the sorry `the_cone_estimates_of_note_16_section_7_hold_with_the_stated_constants`.
- Note 15 (the pair-size and acceleration bounds `-2K/R^2 <= R'' <= -K/(2R^2)`):
  **read**, hand proof, used as H16(a) input. Not re-derived.
- [p2 leaf](p2-equality-is-stable-manifold.md) sections 1, 5.2, 6.2: **read.**
- [b_shot_bounds](../b_shot_bounds.totum.py): **read**, not re-run here.
- No outside paper was read or used.
- Hand joins in this file, no program checks them:
  - (E1) topology of the outcome sets and the existence of `v*` (section 4);
  - (E2) the continuation argument for the family bounds on the whole ascent (section 3);
  - (E3) the Taylor remainder bounds in section 2 (the triangle bound `24` for `|D^2 g|`);
  - (E4) the bookkeeping of Lemma M (section 5);
  - (E5) the cone closure of note 16 sections 3, 4 and 7 (the sorry).
- A float run was used once, as evidence only: the sup of `|D^2 g[a,b]|` over
  unit vectors is about 5.99 (300000 random samples). The proof uses the
  analytic bound 24, not this number.

## 1. What was asked, and what is ill-posed

The task asks for a compact family with energy in `[-e1,-e0]`, spin `>= s0`,
exact masses, and for every constant. Two points.

1. A **general** compact family needs the constant `B` of note 16 section 3 (norms
   of the Kepler flow and its first two derivatives on the family). It is "some
   constant" there. Computing it for a general eccentric family is a separate
   piece of work. I do not do it. I take instead the one family for which note 16
   section 7 already carries explicit numbers. That is the **corrected
   statement**: an effective S0 for the explicit family below. It does not cover
   the general family of H16.
2. The speed range `[0, 3/sqrt(S)]` is in units `K = 1`. With `K = GM = 6` the
   fast-escape threshold is `R'^2 = 4K/R = 24/S`, so the range is `[0, 5/sqrt(S)]`
   (`25 > 24`, and `0` turns). The program checks this.

(b) as posed ("`dF(T)/dv >= S^(-1/2)`") is stronger than uniqueness needs.
Uniqueness follows from the cone separation (section 4), which is also explicit.

## 2. The explicit family and its constants

Masses `m1, m2, m3 = 1, 3, 2`, `G = 1`. Then `K = 6`, `kappa = G(m1+m2) = 4`,
`n = 3/4`, `f = 4/3`. Jacobi: `q = x2 - x1`, offsets from the pair barycentre
`x1 - c = -(3/4) q`, `x2 - c = q/4`, weights `1/4, 3/4`. First moment 0, second
moment `3/16` (program).

**Family 𝔉** (planar, compact):

- inner state `y = (q, u)` with signed spin `|h - 2| <= 1/200` and eccentricity vector
  `|Ecc| <= 1/200`, any phase. (Note 15's start is `h = 2`, `Ecc = 0`.)
- outer direction `e` a unit vector in the plane, `b` perpendicular to `e` with `|b| <= 1`.
- section `R = S`, `Y = S e`, `V = v e + b/S`, `v` in `[0, 5/sqrt(S)]`.

**S0 = 10^16**, so `sqrt(S) >= 10^8` (the value of note 16 section 7).
`S^(3/2) >= 10^24`.

Define `T` (differential tidal acceleration), `g(X) = X/|X|^3`, and `Dg(X)` has
operator norm `2/|X|^3`. The triangle bound on the closed form of `D^2 g` gives
`|D^2 g[a,b]| <= 24 |a||b| / |X|^4` (15 + 3 + 3 + 3 for the terms
`15 (X.a)(X.b)X/|X|^7` and `3(a(X.b) + b(X.a) + (a.b)X)/|X|^5`). The true sup is 6
(float evidence). Pair separation `r <= 11/10`, nearest distance `>= R - (3/4) r`,
so a factor `1 + 10^-12` covers it at `R >= S0`.

| Symbol | Meaning | Explicit bound at R >= S0 |
| --- | --- | --- |
| `T` | `T = -m3 [g(Y+3q/4) - g(Y-q/4)]` | `|T| <= 9/(2R^3)` (exact `22/5`) |
| `T0` | leading part `-m3 Dg(Y) q`, the quadrupole | `|T0| <= 9/(2R^3)` |
| `T1 = T - T0` | octupole and higher | `|T1| <= 44/R^4` |
| `h'`, `Ecc'` | `h' = q x T`, `Ecc' = (T x h + u x (q x T))/4` | `|h'| <= 5/R^3`, `|Ecc'| <= 6/R^3` |
| `r4` | the part of `(h', Ecc')` beyond `R^-3 f` | `|r4| <= 59/R^4` |
| `T_theta` | `theta' = nu(b) + T_theta`, `T_theta = Theta_c . Ecc'` | `|T_theta| <= 126/R^3` |
| `W` | `Y'' = -K g(Y) + W`, `R'' = -K/R^2 + h_out^2/R^3 + e . W` | `|W| <= 17/R^4` |
| `h_out'` | `Y x W` | `<= 17/R^3` |

Where each comes from:

- `T`: `T = -m3 int_0^1 Dg(.) q ds`, length `r`, `|Dg| = 2/|X|^3`, so
  `|T| <= 2 m3 r/(R - 3r/4)^3 = 4.4/(...)^3`.
- `T1`: write `T - T0 = -m3 int_0^1 (Dg(Y_s) - Dg(Y)) q ds`, with
  `|Y_s - Y| <= (3/4) r`. So `|T1| <= m3 r (3/4) r * 24/R^4 = 43.6/R^4`.
- `W`: first moment zero, so only the second-order Taylor term survives:
  `|W| <= K (3/32) r^2 * 24/R^4 = 16.3/R^4`.
- `r4`: `q x T1` is at most `1.1 * 44 = 48.4`; `(|T1||h| + |u||q||T1|)/4` is at most
  `44 (2.01 + 3.3)/4 = 58.4`.
- `T_theta`: with `theta = Theta(Ecc, phi)` as in note 16 section 7, the exact
  identity `theta' = (-2 eps)^(3/2)/4 + Theta_c . Ecc'` holds, and
  `(-2 eps)^(3/2)/4` is `nu(b)`, a function of the osculating elements alone.
  So `T_theta = Theta_c . Ecc'` and `|Theta_c| <= 21` (quoted, E5).

These are **explicit values of the `r4`, `W`, `T` of the p2 leaf section 5.2**
for this family (orders `R^-4`, `R^-4`, `R^-3`).

The program checks the arithmetic of every number in the table.

## 3. Part (a): the family is kept on an unresolved ascent

**Lemma A.** For `S >= S0`, data in 𝔉, `v` in `[0, 5/sqrt(S)]`, on any prefix `[0, t]`
with `R' >= 0` and `R'^2 <= 24/R`:

1. `R >= S` (since `R' >= 0`).
2. `|h - 2| < 1/100`, `|Ecc| < 1/100`, so `9/10 <= r <= 11/10`, `|u| < 3`
   (program: extremes of `h^2/(4(1+c))` and `4(1+|Ecc|)/h`).
3. `-2K/R^2 <= R'' <= -K/(2R^2)` (note 15, with `r <= 11/10 <= a = 60/13`).
4. `int_0^t ds/R^2 <= (2/K)(R'(0) - R'(t)) <= (1/3) sqrt(24/S) <= 1.7/sqrt(S)`.
5. `R^(3/2) <= S^(3/2) + 3 sqrt(6) t`. Indeed `d(R^(3/2))/dt = (3/2) R^(1/2) R'
   <= (3/2) sqrt(24) = 3 sqrt(6)`. Write `a = S^(3/2)`, `b = 3 sqrt(6)`, `b^2 = 54`.
6. Total drift of `(h, Ecc)` over the prefix is at most
   `10 int dt/R^3 <= 10 * 1.7 / S^(3/2) = 17/S^(3/2) <= 17e-24`.
7. The outer spin satisfies `|h_out| <= |b| + 17e-24 * ... <= 1.01`, and the direction
   of `Y` moves by at most `1.01 * 1.7/sqrt(S) <= 2e-8`. Note 15's cruder
   `4H/sqrt(S)` is not needed.

*Proof.* Continuation (E2). At `t = 0` the box holds with room (start ball `1/200`).
While the box holds, item 3 holds by note 15, hence item 4, hence item 6, and
`1/200 + 17e-24 < 1/100` keeps the box. The set of times at which the box holds is
open and closed in `[0, t]`. Existence on the whole prefix follows since `r >= 9/10`
excludes collision and `R >= S` excludes the third body. QED (hand).

On the fast-escape branch (`R'^2 > 4K/R`, `R'` increasing) one has `R' >= 2 sqrt(K/R)`, so
`int dt/R^3 = int dR/(R^3 R') <= int R^(-5/2) dR/(2 sqrt(K))` is finite and below
`S^(-3/2)`. So the family bound and item 3 (the lower acceleration bound) persist
after the unresolved ascent ends in a fast escape. This is the reading of H16(a)
that the p2 leaf Theorem A needs. After a strict turn, the descent back to `R = S`
is covered by note 15 as H16(a) says.

## 4. Part (c): at most one unresolved speed

**Cone input (E5, quoted from note 16 sections 3, 4 and 7).** Two shots from the
same data with `0 < w0 = v2 - v1`, both unresolved on `[0, t]`, with
`z = (Y2 - Y1) . e`, `w = z'`, `Delta y` the inner difference and
`D = sup |Delta y|`. At `sqrt(S) >= 10^8` one has `D <= z/1000`, then

    z'' >= (31/16) beta z,   w >= w0,   z >= w0 t,   |p'| <= (w - w0)/5.

**The chain for `D <= z/1000`, recomputed here.** The quoted bounds are
`|Delta h|, |Delta Ecc| <= 400 (Z+D)/S^(3/2)`,
`|Delta theta| <= 400 (Z+D)/sqrt(S) + 40000 (Z+D)/S^(3/2)`,
`|Delta phi| <= 2(|Delta theta| + 21 |Delta Ecc|)`,
`D <= 10(|Delta phi| + |Delta Ecc| + |Delta h|)`. With `Z + D <= 1.001 Z`:

    D/Z <= 1.001 (8000/root + 10^6/root^3).

This is `<= 1/1000` for `root >= 8.01e6` (program: true at `8.01e6` and at `10^8`,
false at `8.0e6`). So **the chain closes already at `S >= 6.5e13`**. I keep
`S0 = 10^16` as the stated value, because the quoted constants are unaudited and the
margin costs nothing.

**Theorem U (uniqueness with a deadline).** At `S >= S0`, if two shots with
`w0 > 0` are both unresolved on `[0, t]` and `t >= a/b = S^(3/2)/(3 sqrt 6)`, then

    w0^3 t <= 1728 = 288 K.

*Proof.* `w0 t <= z <= R1 + R2 <= 2 (a + b t)^(2/3)`. Cube it:
`z^3 <= 8 (a + bt)^2 <= 8 (2bt)^2 = 32 b^2 t^2 = 1728 t^2`. (program) QED

Consequences, all explicit:

- **At most one speed is unresolved forever**, because `w0 > 0` forces `t <= 1728/w0^3`.
  This is H16(c) for 𝔉 at `S >= 10^16`. Here `a/b >= 1.36e23` (program).
- **Existence of `v*`** (E1): the turn set and the fast-escape set are open in `v`,
  disjoint, contain `0` and `5/sqrt(S)`. `[0, 5/sqrt(S)]` is connected, so the
  remainder is nonempty, hence one point `v*`. Then turn `= [0, v*)`,
  fast escape `= (v*, 5/sqrt(S)]`. This is p2 Theorem A with constants.
- **Deadline.** A shot at speed distance `g > 0` from `v*` is resolved (a strict turn
  or `R'^2 > 4K/R` on ascent) by time `max(S^(3/2)/(3 sqrt 6), 1728/g^3)`.
  So `Delta = v - v*` has a certifiable sign at every `v` with `g > 0`, in a computable
  time. Only equality `v = v*` is never certified by waiting (p2 P2 problem, unchanged).

`v*` is in the range: `1/sqrt(S) <= v* < 3/sqrt(S)` in `K = 1` units is the p2 statement
(H16(d)). For `K = 6` the physical estimate is `v*^2 = 2K/S + O(S^-2)`, so
`v* ~ 3.46/sqrt(S)` (p2 Proposition D, which rests on J4, not checked here).

## 5. Part (b) in finite form: F is strictly increasing in v

`F = |V|^2 - 2K/R` (twice the outer energy, equal to `R'^2 + h^2/R^2 - 2K/R`).

**Lemma M (hand, E4).** Two shots as in section 4, unresolved on `[0, t]`. Then

    F2 - F1 >= 11.8 z/(R1 R2) > 0,   so  F2 > F1,

more precisely `Delta F = Delta V . (V1+V2) + 2K rho/(R1 R2)`, `rho = R2 - R1`.

*Proof sketch with constants.*

1. `rho >= Delta Y . u1` with `u1` the unit vector of `Y1`. It is within `1/256` of `e`
   (and by item 7 of Lemma A within `2e-8` on the early part). With `|p| <= z/4`:
   `rho >= 0.99 z`. So `2K rho/(R1R2) >= 11.88 z/(R1R2)`.
2. `Delta V = w e + p'`. The term `w e.(V1+V2)` is `>= 0` at `t = 0` (exact, `e.b = 0`). Later
   `e . V_i >= -|V_i^perp| sin(angle)`, with `|V^perp| <= 1.01/R` and the angle at most
   `min(1/256, 1.03 t/S^2)`. Against the potential term this costs less than
   `0.01 z/(R1R2)` (for `t <= 3.4e-4 S` use the second bound, otherwise the first, since
   `R <= S + 5e-8 t`).
3. `p' . (V1+V2)`: `|p'| <= (5/16) int beta z <= 8 z/S^(3/2)`, and the part of `V` perpendicular
   to `e` is `<= 0.02/sqrt(S)`, so this is `<= 0.32 z/S^2 <= 0.01 z/(R1R2)`.
   (The cruder estimate with the full `|V|` is too big. The perpendicularity matters.)
4. Spin terms: `|Delta h_out| <= 400 z/S^(3/2)` (from `|Delta(Y x W)| <= 100 z/m^3`: item
   `1.25*17 + 60*1.25 + 30*0.001 <= 100`), so `Delta(h^2)/R2^2 + h1^2 (R2^-2 - R1^-2)`
   is at most `(808e-24 + 2.6e-16) z/(R1R2)`.
5. Net coefficient `>= 11.88 - 0.02 - tiny >= 11.8` (program).

Dividing by `w0` and letting `w0 -> 0` gives the pointwise form

    dF(t)/dv >= 11.8 t / R_max(t)^2 >= 11.8 t (a + b t)^(-4/3).

In units of `S^(-1/2)` and with `t = u a`, this is `g(u) = 11.8 u/(1 + b u)^(4/3)`
with `b <= 7.35`. The program checks `g(1/2) >= 0.69` (cube comparison), and that
`g(u)^3 <= 11.8^3/(b^4 u)`. So the bound is **about `0.7 S^(-1/2)` near
`t ~ S^(3/2)/2`**, which is the order of the p2 leaf claim but below `1` by a
constant, and it decays like `u^(-1/3)` for `T >> S^(3/2)`.

(Adding `2 R' w` with `R' >= R^(-1/2)` valid only for the critical shot gives
`2 (1+u)^(-1/3) + 1.6 u (1+u)^(-4/3)` in the same units. That exceeds `1` for `u` below
about 47. It needs `R' >= R^(-1/2)` for neighbours, which H16(d) gives only for the
critical shot. Not used.)

## 6. Why the uniform-in-T bound is not obtained

The p2 leaf claims `dF(T)/dv >= S^(-1/2)` on `J_T`, uniformly in `T`. Its route:
`dF(T)/dv = 2v + int_0^T d_v F' dt`, with `v ~ v* ~ 3.46/sqrt(S)` so `2v ~ 6.9/sqrt(S)`.
So the claim holds if

    | int_0^infty d_v F' dt | <= 5.9 / sqrt(S)          (U)

on a neighbourhood of the critical shot.

- The route is sound in outline. By heuristic scaling the integrand is `O(tau^-2)`, and (U)
  should hold with a margin of many orders. I have **not** proved it.
- The cone argument cannot prove it. It controls `z` from below only, with the crude
  upper clock `R <= (a + bt)^(2/3)`. The true `dF/dv` near the critical shot stays of order
  `S^(-1/2)` for all `T` because `w` grows like `t^(1/3)` while `R'` falls like `t^(-1/3)`.
  A lower bound on `w` with exponent `4/3` needs the sharp clock
  `R^(3/2) ~ (3/2) sqrt(2K) t`, from `|Q| <= C/R`, `Q = R R'^2 - 2K` (p2 section 6.1), and a
  Sturm comparison for `z'' = (4/9)(1 +- eps) z/tau^2`. The crude clock gives
  `z'' <= 12.1 z/(a + 1.5t)^2`, exponent `2.8`, and the integrand `w W ~ tau^(-0.87)` is not
  integrable. So the sharp clock is a real requirement.
- What (U) needs, stated precisely: a bound on `|d_v R|, |d_v R'|, |d_v y|` along
  the critical shot for all `t`, with explicit constants. That is Sublemma V of p2 with
  `C` computed. The p2 averaging step (section 5.2) is where the phase terms of `r4` enter.
  The values of `r4`, `W`, `T` in section 2 supply the inputs. The bootstrap itself is not
  computed here.

This is a reduction. It also shows that **the C^1 claim and the dichotomy are separate**:
Theorem U and the deadline do not use (U).

## 7. What this gives P2 and the IVT route

For a rational start whose data lie in 𝔉 at a rational `S >= 10^16`:

- the speed `v*` exists and is unique (Theorem U);
- `Delta = v - v*` has a strict sign at every `v != v*`, certified by a strict turn
  or a strict fast escape, within time `max(S^(3/2)/(3 sqrt 6), 1728/g^3)`;
- on the unresolved window `F` is strictly increasing in `v` (Lemma M), so two
  trial speeds cannot both be undecided unless they are within `(1728/t)^(1/3)`.

What is **not** given:

- any start outside 𝔉 (general eccentric or other mass families);
- any later crossing of the same orbit. The family at a later crossing is whatever the
  dynamics produce. 𝔉 is a small ball around a circular inner orbit; the later states need
  not lie in it. That is the gap named at the end of note 16 section 6, unchanged;
- the quantity `inf g` along crossings;
- equality `v = v*`.

A concern worth saying plainly: 𝔉 is a very small neighbourhood (`1/200`). The constant
`S0 = 10^16` is a proof bound (note 16 says so). A rational start with `R = 10^16`
and `T` of that size is far from anything that has been integrated. The numbers are
effective, not practical.

## 8. The program and the sorries

`uv run totum three_bodies/leaves/r2-g5-p2-effective-dichotomy-at-fixed-S.totum.py`:
22 theorems, 3 resting on sorry. `--sorries` lists exactly:

- `the_cone_estimates_of_note_16_section_7_hold_with_the_stated_constants` (E5);
- `the_derivative_of_F_in_v_is_at_least_S_to_the_minus_a_half_for_every_T` (section 6);
- `the_effective_dichotomy_at_S0_for_the_explicit_family`, which only waits on the first.

Everything else is exact fractions through `must`: the Jacobi weights, the box, every
number of the table in section 2, the clock, the deadline `1728`, the root threshold, the
net coefficient in Lemma M, and the decay of the cone-only bound. The program does not
check that the tables list every term (E3, E4). Not run: ruff, pytest, and `--sorries` on
`general_theorem.totum.py` (deferred by the task).

## 9. Verdict

| Item | Verdict |
| --- | --- |
| (a) family kept on unresolved ascent, explicit constants | Shown for 𝔉 at `S >= 10^16` (hand, E2, E3), using note 15 as input |
| (c) at most one unresolved speed, explicit deadline `1728/g^3` | Shown for 𝔉, conditional on the cone constants of note 16 section 7 (sorry E5) |
| strict monotonicity of `F` in `v` on a window | Shown by hand (Lemma M, E4), with coefficient `11.8` |
| `dF(T)/dv >= S^(-1/2)` for all `T` | Not obtained. Cone gives about `0.7 S^(-1/2)` near `t ~ S^(3/2)/2` and decays. Reduced to (U) |
| general compact family `[-e1,-e0]`, spin `>= s0` | Not done. Needs `B` of note 16 section 3 computed |
| tidal `r4`, `W`, `T` | `59/R^4`, `17/R^4`, `9/(2R^3)` (and `T_theta <= 126/R^3`) for 𝔉 |

The corrected statement of the lemma: **for 𝔉 and `S0 = 10^16` (the chain closes from
`6.5e13` if the quoted constants are right), (a) and (c) hold with the constants above.
(b) holds as strict monotonicity of `F` on the unresolved window and as the deadline
`1728/g^3`, not as a uniform lower bound on `dF(T)/dv`.**

## 10. What is left

1. Audit of the quoted constants of note 16 section 7 (the sorry E5): `|Theta_c| <= 21`,
   `|F_c| <= 3`, the inverse map `D <= 10(...)`, the closing of `z'' >= 31 beta z/16`.
2. (U): the integral bound with the sharp clock and the Sublemma V weights, constants computed.
3. A family 𝔉 larger than a ball, or a general one: compute `B` of note 16 section 3.
4. Admission of later crossings to 𝔉 (the gap of note 16 section 6), unchanged.
