# r2-g7-f3-gate-holds-at-E0-escape

Kind: reduction. Status: **proved-conditional**. Part (a) is proved, with the hand joins below, and
in a **stronger form** than asked. Part (b) is proved for the gate `q < 0`. The claim "the spin floor
is not needed" is **only half true**: the floor for `q > 0` (S-a, S-b) is not needed, but the floor
`p > 0` with `p^2 > 2 q d^2 + 2 g d` still is. The corrected statement is in section 6.

Checked by `r2-g7-f3-gate-holds-at-E0-escape.chem.py` (`uv run chemlean <file>`): the algebra of
sections 2, 3, 5. Two named sorries remain (`--sorries`): the joins J1 to J6 by reading, and the open
spin floor.

## Joins made by reading, and sources

- J1. Energy split. In Jacobi coordinates with the centre of mass at rest,
  `E = mu h + mu3 V^2/2 + U`. Here `mu = m1 m2/M`, `mu3 = m3 M/(M + m3)`, `M = m1 + m2`, `h` is the
  pair energy per reduced mass, `V` the speed of the leaver about the pair's centre, and `U` the
  leaver-pair interaction. Derived in section 1 by hand. No program checks it.
- J2. `U >= -m3 M / L` with `L = R - r`. From `e_i >= R - r` (the leaver's distance to each body).
  Read in `f3-never-near-without-negative-pair-energy.md` (J7) and in `for_ever_parting`'s join list.
- J3. `V >= R'`, since `R' = X . X'/R` and `R = |X|`. By hand.
- J4. Polar split `|x'|^2 = r'^2 + c^2/r^2`, so `2 h r^2 = r^2 r'^2 + c^2 - 2 g r` (`r > 0`). By hand.
- J5. Rates, from `f3-pair-tail-integrals.md` section 2 (read, hand proofs there): tidal bound
  `|f| <= 2 m3 r/L^3`; `h' = x' . f`; `|spin vector|' <= r |f|`. New here: `|X''| <= (M + m3)/L^2`.
  Proof: `X'' = a3 - a_cp`. Each is at most `M/L^2` and `m3/L^2`. And `R'' = (V^2 - R'^2)/R + X . X''/R >= -|X''|`.
- J6. Calculus: the bootstrap by continuity (section 4), the integrals of the primitives (checked as
  identities of fractions in the program).
- Sources. `for_ever_parting.chem.py`: **read in part** (top docstring, `never_this_near`).
  `fact_what_is_left.chem.py`: **not read**. `f3-never-near-without-negative-pair-energy.md`,
  `f3-pair-tail-integrals.md`, `f3-verdict-semantics-cp.md`: read in part. Nothing here rests on an unread
  source. No float run is used.

## 1. Setting and the energy split

G = 1 (a mass stands for G times it). No collision, centre of mass at rest, `E = 0`. Pair bodies 1, 2,
`x = x1 - x2`, `r = |x| > 0`, `g = M`, `c = |x cross x'|`, `h = |x'|^2/2 - g/r`. Leaver 3 with
`X = x3 - (m1 x1 + m2 x2)/M`, `R = |X|`, `V = |X'|`, `L = R - r`.

Kinetic energy splits as `mu |x'|^2/2 + mu3 |X'|^2/2` (centre of mass at rest). Potential energy is
`-m1 m2/r - m3 m1/e1 - m3 m2/e2`, and `m1 m2 = mu M`. So

    0 = E = mu h + mu3 V^2/2 + U,     U = -m3 (m1/e1 + m2/e2).        (E0)

By J2, `U >= -m3 M/L`, and `U < 0`. By J3, `V >= R'`.

## 2. The hypotheses, stated exactly

Fix numbers `w > 0` and `Lam > 0`. Put `K = M + m3` and

    L_* = 2 m3 M/(mu3 w^2),   q = ( -mu3 w^2/2 + m3 M/Lam ) / mu,   rho = M/(-q).

- (H0) No collision at any time `t >= t0`. `E = 0`. Centre of mass at rest.
- (H1) `Lam > L_*`. Then `q < 0` (program: `the_pair_energy_has_an_explicit_negative_ceiling`).
- (H2) At `t0`: `L(t0) >= Lam`, `R(t0) > Lam + rho` (strict), and `R'(t0) > w + K/(w Lam)`.

These are the task's hypotheses with the constants made explicit: the pair bound (`h(t0) < 0` is a
consequence, see below), the leaver speed to spare, and the separation `L0 = Lam`. The extra
`R(t0) > Lam + rho` only says t0 is late. The condition `u < w` and the cover `r <= A + u t` are **not**
assumed. They come out of the proof with `u = 0`.

## 3. Theorem

Under (H0), (H1), (H2), for all `t >= t0`:

1. `R'(t) >= w` and `L(t) >= Lam + w (t - t0)`.
2. `h(t) <= q < 0`. In particular `h(t0) < 0`, and the old gate holds from t0 on with this explicit q.
3. `r(t) <= rho = M/(-q)`. The pair stays bounded, with a bound that does not depend on t0.
4. `h_inf = lim h(t)` exists and `h_inf <= -mu3 w^2/(2 mu) < 0`.
5. `V(t)^2 -> -2 mu h_inf/mu3`. So the leaver speed tends to `sqrt(2 mu |h_inf|/mu3)`, and this is at
   least `w`. Note the factor `mu/mu3`, which is not 1.
6. The spin vector `Lvec = x cross x'` has a limit, so `c_inf = lim c` exists.

## 4. Proof

**Step 1 (the ceiling, given the bootstrap hypotheses).** Let `S` be the set of `tau >= 0` such that on
`[t0, t0 + tau]` both `R' >= w` and `L >= Lam`. On `S`, (E0), J2, J3 give

    mu h = -mu3 V^2/2 - U <= -mu3 w^2/2 + m3 M/L <= -mu3 w^2/2 + m3 M/Lam,

which is `h <= q` (program: `the_pair_energy_is_below_minus_the_leaver_energy`, `..._negative_ceiling`).
Notice what was used: only (E0), `V >= w`, and `L >= Lam`. No integral and no lower bound for `r`.

**Step 2 (bounded pair).** On `S`, J4 and `r'^2 >= 0`, `c^2 >= 0` give `2 h r^2 >= -2 g r`, so `h r >= -g`,
and `q r >= h r >= -g` since `r > 0` and `h <= q`. As `q < 0`: `r <= g/(-q) = rho`
(program: `a_negative_ceiling_bounds_the_pair_separation`). This holds for every t on S, and S does not
use `u`.

**Step 3 (bootstrap closes).** On S, `R(t0 + s) >= R(t0) + w s`, so
`L = R - r >= R(t0) + w s - rho >= Lam + w s`, by (H2). By J5, `R'' >= -K/L^2 >= -K/(Lam + w s)^2`, hence
`R'(t0 + s) >= R'(t0) - K/(w Lam) > w` (program: `the_tail_primitives_...` and `the_leaver_keeps_its_speed`).
Both inequalities are strict, and at `tau = 0` they hold by (H2). `S` is closed (R, L, R' are continuous
as there is no collision), and by the strict inequalities it is open in `[0, infinity)`. So `S` is
everything. This proves 1, 2, 3. The step is by continuity (J6), by hand. Openness at `tau = 0` needs `L(t0) > Lam` strictly, which the strict `R(t0) > Lam + rho` gives (`r(t0) <= rho` as `0` is in `S`); with `>=` the degenerate case `r(t0) = rho`, `R(t0) = Lam + rho` would leave `S = {0}` unexcluded.

**Step 4 (the limit of h).** By J5 and `|x'|^2 = 2h + 2g/r <= 2g/r` (item 2),

    |h'| <= |x'| |f| <= sqrt(2g/r) . 2 m3 r/L^3 <= 2 m3 sqrt(2 g rho)/(Lam + w s)^3.

The right side is integrable, with integral `m3 sqrt(2 g rho)/(w Lam^2)`. So `h` is Cauchy and `h_inf`
exists. By (E0), item 1 and `U -> 0` (as `L -> infinity`): `mu3 V^2/2 = -mu h - U`, so
`V^2 -> -2 mu h_inf/mu3`. And `V >= R' >= w` gives `-2 mu h_inf/mu3 >= w^2`. This is 4 and 5.

**Step 5 (the spin).** `|Lvec'| <= r |f| <= 2 m3 rho^2/(Lam + w s)^3`, integrable. So `Lvec` has a limit
and `c_inf` exists. Also, for every `t >= t0`,

    c(t) >= c(t0) - m3 rho^2/(w Lam^2).                              (spin tail)

This is item 6. QED, up to J1 to J6.

## 5. What this says about the old gate and about the log divergence

- The gate `q < 0` is **not a hypothesis** here. It is a consequence of `E = 0` and `V >= w`. A bound
  pair at `E = 0` with a leaver of speed to spare has `h` below `-mu3 w^2/(2 mu) + m3 M/(mu Lam) < 0`
  from the moment `Lam > L_*`. So the old bootstrap "assume `h <= 0`, then prove it" is replaced by an
  identity. That is the claim (b), and it holds for large t0 because (H2) holds for large t0 whenever
  `R -> infinity` with speed to spare.
- The explicit `Q` of `f3-pair-tail-integrals` needs `r >= rmin` (its H3) and a speed bound `sv`. This
  proof needs neither. If one still wants the code's number `h(t0) + G m3 sqrt(2 g A)/(w L^2)` of
  `never_this_near`, it is a valid ceiling too, with `A = rho` (Step 4 gives exactly this integral). The
  repo's test passes when it is below 0. Since `h(t0) -> h_inf <= -mu3 w^2/(2 mu)` and the tail
  `-> 0` as `Lam -> infinity` (while `rho` stays bounded for `Lam >= 2 L_*`), the test passes for late t0.
  That is "found some day", for the energy half only.
- The log divergence of the spin tail (`f3-never-near...md`, Part C, and `f3-pair-tail-integrals.md`, 4)
  came from `r <= A + u t` with `u > 0`. At `E = 0` item 3 gives `u = 0`, the spin tail is finite and
  explicit: `m3 rho^2/(w Lam^2)`. This is the convergent case of the earlier leaf, and it is what
  `never_this_near` uses for `p`.
- A remark that explains the picture. At `E = 0`, `h <= |U|/mu -> 0` always once `L -> infinity`. So
  `h_inf > 0` cannot happen. The hard branch `q > 0` of the earlier leaf (S-a, S-b) is a branch of
  positive total energy (where `E = 0` is replaced by `E > 0` and `h_inf` can be `> 0`), as the task
  says. At `E = 0` the only alternative to item 4 is `h_inf = 0`, which is `V -> 0`: the leaver is
  parabolic. That is the zero-speed escape. It is excluded here by `R' > w > 0`, and it is the open
  case of F3, **not** covered by this leaf.

## 6. What still has to hold in `never_this_near`, and what does not

`never_this_near` asks (code and docstring): `L > d`, `p > 0`, `q < 0`, and `2 q d^2 + 2 g d < p^2`,
where `p = c - m3 A^2/(w L^2)`, `q = h + m3 sqrt(2 g A)/(w L^2)`.

| Hypothesis | At E = 0 with speed to spare |
| --- | --- |
| `q < 0` (the old gate) | **Holds.** Explicit `q` of section 2. Not needed as an input. |
| `L > d` | Holds for `Lam > d`. |
| `r <= A + u t`, `u < w`, `rmin`, `sv` | **Not needed.** `r <= rho` and `u = 0`. |
| `p > 0` | **Still to hold.** It is `c(t0) > m3 rho^2/(w Lam^2)`. |
| `p^2 > 2 q d^2 + 2 g d` | **Still to hold, but cheaper.** See below. |

Because `q < 0`: `2 q d^2 + 2 g d <= g^2/(-2 q)` for every `d` (program:
`a_negative_ceiling_makes_the_distance_test_cheap`, from `(g + 2 q d)^2 >= 0`). So `p^2 > g^2/(-2 q)`
passes for every d at once, and for `d >= g/(-q)` any `p > 0` passes. With `q` from section 2 that is
`p^2 > M^2 mu/(2 (mu3 w^2/2 - m3 M/Lam))`, which is an explicit constant.

**The spin floor is a fact about the orbit's spin and not about its energy.** The identity (E0) says
nothing about `c`. Step 5 gives that `c_inf` exists, so a floor `p > 0` at a late `t0` follows if and
only if `c_inf > 0`, up to the vanishing tail. Precisely, a **sufficient** condition:

    c_inf^2 > 2 g d + 2 h_inf d^2.                                  (SF)

Proof sketch. Pick `q' = h_inf + eps` with `eps` small, and `t0` late so that `h(t) <= q'` on `[t0, inf)`
(item 4, as h converges) and `c(t0) - m3 rho^2/(w Lam^2) > c_inf - eps`. The test of Part A of
`f3-never-near-without-negative-pair-energy.md` (proved there) then gives that `r > d` for ever, once
`r(t0) > d`. This step is by reading Part A and by hand. It is not checked by a program.

**Not shown, and not excluded:** (SF) for the orbit at hand. `c_inf = 0` is not ruled out by anything
above. It would give near collisions of the pair (osculating periapsis `~ c^2/(2g)`), without a hit.
Whether such an `E = 0` orbit with speed to spare exists is not settled here. This is the named sorry
`the_spin_floor_at_positive_pair_separation_is_not_derived`.

## 7. Verdict on the task's statement

- (a) **True, and stronger.** `h_inf` exists, `h_inf <= -mu3 w^2/(2 mu) < 0`, and `V^2 -> -2 mu h_inf/mu3`.
  Not "up to the reduced-mass factor" but exactly with the factor `mu/mu3`. Only (H0), (H1), (H2) are
  used. The pair separation is bounded by `rho`, not assumed bounded.
- (b) **True.** The gate `q < 0` holds from t0 on, with the explicit `q` of section 2, for any t0 with
  (H2). The route "`h(t0) + Q < 0`" works too (section 5) but is not needed.
- "The spin floor is not needed" is **ill-posed as written**. Not needed: the floor for `q > 0`
  (S-a, S-b), since `q > 0` cannot occur at `E = 0` with speed to spare, and the log-divergent spin
  tail (now finite). Needed and open: `p > 0` and `p^2 > 2 q d^2 + 2 g d`, that is (SF) in the limit.
- Status of the leaf's own open items in the README: S-a and S-b are **moved to positive total energy**.
  The spin floor `p > 0` for the E = 0 escape stays open as `c_inf > 0`.

Hand joins are J1 to J6 above; the large one is the continuity bootstrap (section 4, step 3).
Checks run: `chemlean` on the program, and `--sorries`. Full tests and ruff were not run.
