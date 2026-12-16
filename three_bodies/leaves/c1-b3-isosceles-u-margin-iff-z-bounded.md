# c1-b3: in the isosceles class, the u-margin is exactly the boundedness of one coordinate

Serves c1-drift, strategy B. Program: `c1-b3-isosceles-u-margin-iff-z-bounded.totum.py` (runs; its one
`sorry` is the open core of section 8).

**Status: proved-conditional, and the lemma as worded is ill-posed.** Two corrections.

1. "u-margin uniform" alone does **not** give `sup |z| < infinity`. An orbit with `E < 0` can leave along
   the axis and never turn (section 6, exact start). The right statement needs RETURN, as in K3 and
   `LEAF_B.md` ("R and M together"). With RETURN it is true, and it is shown by hand below.
2. "Diameter bounded iff `sup |z|` bounded" is easy and needs no far-pair argument: the pair radius is
   bounded by `E` and `c` alone, at all times (section 2). The claimed bound "`r <= r_max` when `|z|` is
   large" holds, with a sharper constant, and `varpi` is not needed for it.

What is new and useful: in this class the K3 margin at a turn is **exact**, `u = B/s`. The Jacobi split,
the tide bounds and the constants of K6 are not needed. And the far turns are exactly the zeros of `z'` off
the plane, all of them strict maxima of `|z|`.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `LEAF_B.md` (u, turn, R and M, node M1) | read |
| `ROUND2.md` (ranked hard core, K rows) | read |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` and `.totum.py` | read in full (K3, directions A and B, joins 1 to 4) |
| `r2-g4-ledger-K6-...md` (Theorem S, Corollary E) | read to section 4. Only the statements are used. |
| `c1-b1`, `c1-b2` | **do not exist in this worktree.** Not read. Nothing here uses them. |
| Literature (KAM, Sitnikov, spatial isosceles three-body problem) | **not searched, not read.** Section 8 mentions KAM only as a pointer. Nothing rests on it. |

Joins that no program checks (hand proofs below):

- **J1.** The isosceles set is invariant, with the equations of section 1. Reason: symmetry of the force
  law under rotation by pi about the axis plus uniqueness of solutions. Section 1.
- **J2.** Lemma T (section 4): a sign argument on `zeta'` and a monotone limit. By hand.
- **J3.** Global existence of the flow when `c != 0` (section 2). By hand from the integrals.
- **J4.** "Turn" of K3 (`R' = 0`, `R'' <= 0`, far body 3, nearest pair {1,2}) is `zeta' = 0`, `zeta != 0`,
  `|zeta|` large (section 3). By hand.
- The program checks algebra only (energy split, the quadratic, the constants, the exact start). It checks
  no dynamics. A float run is not used anywhere.

## 1. Setting

`G = 1`. Masses `m, m, m3`, all positive, `M = 2m + m3`. Positions: body 1 at `(rho, z)`, body 2 at
`(-rho, z)`, body 3 at `(0, 0, z3)` with `2 m z + m3 z3 = 0` (centre of mass at the origin).
`rho` is a plane vector, `r = |rho|`, so the pair gap is `2r`. Put

    zeta = z - z3 = (M/m3) z        (height of the pair centre above body 3; Y = -zeta e_z in K3)
    s = sqrt(r^2 + zeta^2)          (gap between body 3 and each of 1 and 2)
    B = 2 m m3,   f = 2 m m3 / M,   Pi = m^2/2 + 2 m m3,   c = 2 m r^2 theta'.

The three gaps are `2r, s, s`. K3's `R` is `|zeta|`, its `B_k` is `m3 (m + m) = B`, its nearest pair is
{1,2} when `s > 2r`. The pair (1,2) has `M_p = 2m`, and K3's `P = m^2 + 2 m m3 = Pi + m^2/2`.

Forces. Body 3 feels `2 m m3 zeta/s^3` along `+z`. Body 1 feels `-m m3 zeta/s^3` along `z`. So
`zeta'' = -(M zeta)/s^3`, i.e. `f zeta'' = -B zeta/s^3`. Horizontally,
`rho'' = -(m/4 r^-3 + m3 s^-3) rho`. The motion of `rho` is central, so `c` is conserved. The set is
invariant by J1: rotation by pi about the axis maps a solution of this form to a solution with the same
data, so by uniqueness the form is kept. Energy (the program checks the `z` part):

    E = m r'^2 + c^2/(4 m r^2) + (f/2) zeta'^2 - m^2/(2r) - B/s .             (1)

Checked: `m z'^2 + (m3/2) z3'^2 = (f/2) zeta'^2`
(`the_vertical_kinetic_energy_is_half_f_zeta_dot_squared`). By hand: `dE/dt = 0` from the equations above.
The reduced system is `(r, zeta, p_r, p_zeta)`, two degrees of freedom, with `E` and `c` as parameters.

Standing assumptions, `E < 0` (`e = -E`) and `c != 0`. The case `c = 0` allows a collision of bodies 1 and 2
(`r -> 0`) and is left out.

## 2. Floors and ceilings from the integrals alone

Drop the nonnegative terms `m r'^2` and `(f/2) zeta'^2` in (1). Use `s >= r`, so `-B/s >= -2mm3/r`:

    c^2/(4 m r^2) - Pi/r <= E = -e   ,   i.e.   e r^2 - Pi r + c^2/(4m) <= 0.

So `r` lies between the roots `r_-` and `r_+` of this quadratic, at all times:

* **(2a) Ceiling.** `r <= r_+ <= Pi/e`. Checked: `the_pair_radius_lies_between_the_roots_of_a_quadratic`.
* **(2b) Floor.** `r >= c^2/(4 m Pi) > 0`. Same theorem. All three gaps are at least `r`. So NOHIT holds for
  all time with an explicit floor, for every orbit with `c != 0`.
* **(2c) Global existence (J3).** Velocities are bounded by (1) and `-B/s >= -B/r >= -B/r_-`, and the
  vector field is analytic on `r > 0`. So no finite time blow-up. The flow exists for all `t`.
* **(2d) Pair bound when body 3 is far.** Let `s >= S0 := 4 m m3/e`. Then `B/s <= e/2`, so
  `e' = e - B/s >= e/2`, and (1) with `zeta'` term dropped gives
  `c^2/(4 m r^2) - m^2/(2r) <= -e'`, hence `r <= m^2/(2 e') <= m^2/e`. Checked:
  `when_body_3_is_far_the_pair_radius_is_at_most_m_squared_over_e`. This is the `r_max(E, varpi, alpha)` of the
  task, in the sharper form `m^2/e`. It does not use `c`, and it is the Kepler bound of the two-body problem
  with the third body's binding taken off.
* **(2e) A Hill barrier that bounds `s` outright.** The pair energy
  `E_pair = m r'^2 + c^2/(4 m r^2) - m^2/(2r)` has the floor `-k`, `k = m^5/(4c^2)`, because
  `c^2/(4mr^2) - m^2/(2r) + k = (c^2 - m^3 r)^2/(4 m c^2 r^2) >= 0` (the circular pair, `r = c^2/m^3`).
  From (1), `E >= -k - B/s`. So `B/s >= e - k`. **If `e > k`, that is `E < -m^5/(4c^2)`, then
  `s <= B/(e - k)` for all time.** Checked: `the_pair_energy_has_a_floor_set_by_c`,
  `below_the_circular_pair_energy_the_gap_s_is_bounded_for_all_time`. This proves boundedness outright for
  that part of the parameter space, with no KAM. It is a **J-barrier**, and the strategy's u-margin there
  is free. For `E >= -m^5/(4c^2)` nothing here bounds `zeta`. Check with section 6: the escape start has
  `e = 0.2329 < 1/4 = k`, outside this region, as it must be.

All of section 2 is a Hill-type barrier on the pair radius and holds for the whole orbit, not at turns.

## 3. Turns, and the margin at a turn

**Definition (K3).** A turn is a time with `R' = 0` and `R'' <= 0`, for the far body and the nearest pair at
that time. Here the far body is 3 and `R = |zeta|`.

**(3a) Far means the pair {1,2} is nearest and `R >= 8 r`.** Let `|zeta| >= S1 := 8 P_K3/e`, `P_K3 = m^2 + 2mm3`.
By (2a), `r <= Pi/e <= P_K3/e`, so `|zeta| >= 8 r` and `s >= |zeta| > 2r`. Checked:
`far_means_the_pair_12_is_nearest_and_R_is_at_least_8_r`. So the far body is 3, the nearest pair is {1,2},
and there is no pair change while `|zeta| >= S1`.

**(3b) Every stationary point of `zeta` off the plane is a strict maximum of `|zeta|`.** From
`f zeta'' = -B zeta/s^3`: `zeta zeta'' = -(B/f) zeta^2/s^3 < 0` for `zeta != 0`. So wherever `zeta' = 0` and
`zeta != 0`, `R = |zeta|` has `R' = 0` and `R'' < 0`. Checked:
`every_stationary_point_of_zeta_off_the_plane_is_a_strict_apocentre_of_abs_zeta`. Conversely, a turn of
K3 with `R > 0` has `R' = sgn(zeta) zeta' = 0`. So

    far turns  =  { t : zeta'(t) = 0, |zeta(t)| >= S1 },  each a strict local maximum of |zeta|.

There is no pericentre-type turn off the plane (K6's remark on a "hyperbolic flyby"). A crossing of the
plane `zeta = 0` is a kink of `R`, not a turn. This is J4, and it gives K3's joins 3 and 4 for this class.
Join 4 ("R is largest on a trip at a turn") is Lemma T below.

**(3c) The margin is exact.** The pair energy is `E_pair = m r'^2 + c^2/(4mr^2) - m^2/(2r)`. By (1),
`E - E_pair = (f/2) zeta'^2 - B/s`, so K3's margin is `u = E_pair - E = B/s - (f/2) zeta'^2`. At a turn
`zeta' = 0`:

    u = B / s = 2 m m3 / sqrt(r^2 + zeta^2)  >  0.                              (2)

Checked: `at_a_turn_of_zeta_the_margin_is_exactly_B_over_s`. No tide estimate and no `sorry` in the
Jacobi step: the geometry gives it. Bounds on `s`: `|zeta| <= s <= r + |zeta|`
(`the_gap_s_is_squeezed_between_Z_and_r_plus_Z`). With `r <= r_max` and a turn height `Z = |zeta|`:

    B/(r_max + Z)  <=  u  <=  B/Z .

Checked: `the_margin_at_a_turn_and_the_turn_height_bound_each_other`, and the two one-way versions
`a_uniform_margin_bounds_every_turn_height` (`u >= u*` gives `Z <= B/u*`) and
`a_bound_on_turn_height_gives_a_uniform_margin` (`Z <= Zbar` gives `u >= B/(r_max + Zbar)`).

**Comparison with K3 and K6.** At a far turn, `s^2 <= (65/64) R^2`, so `u R/B >= 0.992`. Checked:
`the_exact_margin_beats_the_k3_constant`. K3 proves `104/441 = 0.236` and K6 proves `0.484`. Both hold, with room,
in this class. K6's Theorem N (no far apocentre has `u <= 0`) is exact here: `u = B/s > 0` at every turn.

## 4. Lemma T: the turn dichotomy for `zeta`

Fix `E < 0`, `c != 0`, `t >= 0`. Let `Z_sup = sup_t |zeta|` and `ZT_sup` the sup of `|zeta|` over turns
(zeros of `zeta'` with `zeta != 0`; `sup` of the empty set is 0).

**Lemma T.** If `Z_sup = infinity`, exactly one of these holds.

* **(O)** `ZT_sup = infinity`: there are turns of arbitrarily large height. (Then `u_n = B/s_n <= B/|zeta_n|`
  tends to 0 along them.)
* **(P)** `ZT_sup < infinity`: then there is `T1` with `zeta zeta' > 0` for all `t >= T1`, and
  `|zeta| -> infinity` monotonically. This is a last outward leg with no turn.

*Proof by hand (J2).* Suppose `ZT_sup < infinity`. Put `Z2 = max(ZT_sup, |zeta(0)|) + 1`. Since
`Z_sup = infinity` some `t_a` has `|zeta(t_a)| > Z2`. Let `t_0 = sup{ t < t_a : |zeta(t)| <= Z2 }`. This set
contains `0`, so `t_0` exists, `|zeta(t_0)| = Z2`, and `|zeta| > Z2` on `(t_0, t_a]`. Let `J = (t_0, t_1)` be the
maximal interval from `t_0` on which `|zeta| > Z2`. On `J`, `zeta` has constant sign, say `+`. `zeta'` has no
zero on `J` (it would be a turn above `ZT_sup`). So `zeta'` has one sign on `J`. It cannot be negative: `zeta`
would fall from `Z2` at `t_0` to below `Z2`. So `zeta' > 0` on `J`, and `zeta` increases on `J`. If
`t_1 < infinity` then `zeta(t_1) = Z2 < zeta(t_a)`, contradicting growth. So `J = (t_0, infinity)` and
`zeta zeta' > 0` there. Last, the limit is infinite. If `zeta -> zeta_inf < infinity`, then on `J`
`s <= r_+ + zeta_inf` by (2a), so
`zeta'' = -(M/s^3) zeta <= -M Z2/(r_+ + zeta_inf)^3 =: -kappa < 0`. Then `zeta' -> -infinity`, which
contradicts `zeta' > 0`. []

The two cases are exclusive: (O) and (P) differ on `ZT_sup`. Together they say what a diverging orbit does.
The same argument, with `Z2` any level above `ZT_sup`, shows join 4: on a trip (a maximal interval with
`|zeta| >= S1`) that has an interior maximum, the maximum is at a turn, and `|zeta|` has no interior minimum
off the plane.

## 5. The theorem (corrected statement)

Setting: `E < 0`, `c != 0`, masses `m, m, m3`, isosceles start, `t >= 0`, `S1 = 8 P_K3/e`.
Write `D = sup_t` of the largest gap.

* **RETURN.** There is no `t1` with `|zeta(t1)| >= S1` and `zeta zeta' > 0` on `[t1, infinity)`.
  (No last outward leg beyond `S1`.)
* **MARGIN.** `u* := inf { u(t) : zeta'(t) = 0, |zeta(t)| >= S1 } > 0`, with `inf` of the empty set `+infinity`.
  By (2), `u(t) = B/s(t)`.

> **Theorem.** The following are equivalent.
> (a) `sup_t |zeta| < infinity`.
> (b) `D < infinity`.
> (c) RETURN and MARGIN.
>
> Quantitatively: `max(|zeta|) <= D <= max(2 Pi/e, Pi/e + sup|zeta|)`. If (a) holds with `|zeta| <= Zbar`, then
> `u >= B/(r_+ + Zbar)` at every turn. If MARGIN holds with `u*` and RETURN holds, then
> `sup |zeta| <= max(S1, |zeta(0)|, B/u*)`.

*Proof.*
(a)<=>(b): the gaps are `2r <= 2 Pi/e` and `s <= r + |zeta|`, and `s >= |zeta|`. By (2a). Trivial.
(a)=>RETURN: an outward leg `zeta zeta' > 0` for all `t >= t1`, with `|zeta|` bounded, has a finite limit,
and the argument at the end of Lemma T gives `zeta' -> -infinity`. Contradiction.
(a)=>MARGIN: by (2) and `s <= r_+ + Zbar`, `u >= B/(r_+ + Zbar)`.
(c)=>(a): suppose `sup |zeta| = infinity`. By Lemma T, (O) or (P). In (P), the leg from `T1` has
`|zeta| -> infinity` and `zeta zeta' > 0`, so `|zeta| >= S1` from some time, which breaks RETURN. In (O),
there are turns with `|zeta| > Z` for any `Z`, and `u <= B/Z` there by (2). So `u* = 0`, which breaks MARGIN.
The quantitative bound: for `|zeta| > max(S1, B/u*, |zeta(0)|)` the time is on a trip beyond `S1`. If `|zeta|`
reached `B/u* + 1` there, the trip has a maximum at a turn (join 4, section 4) with `u <= B/(B/u* + 1) < u*`,
or never turns, which breaks RETURN. []

The u-margin of K3 is therefore a function of **one coordinate**: `u_n = B/s_n`, with `s_n` the gap at the
`n`th turn of `zeta`. Boundedness of `sup |zeta|`, over turns, is the whole of it. This is K3 and
Corollary E of K6 in this class, with exact constants and without `sorry`.

## 6. Why RETURN cannot be dropped: an exact escaping start

`m = m3 = 1`. So `M = 3`, `B = 2`, `f = 2/3`, `Pi = 5/2`. Start at `r = 1`, `r' = 0`, `theta' = 1/2`
(`c = 2 m r^2 theta' = 1`), `zeta0 = 20200/201`, `s0 = 20201/201` (`s0^2 = 1 + zeta0^2`), `zeta'0 = 1/3`.
Everything is rational except the value of `E` printed below. The program checks:

* `E = 1/4 - 1/2 + 1/27 - 402/20201 = -508039/2181708 = -0.2329 < 0`.
* `W0 = (f/2) zeta'0^2 - B/zeta0 = 1/27 - 201/10100 > 0` (0.0171).

The monotone quantity: `W = (f/2) zeta'^2 - B/zeta` for `zeta > 0`. Then `W' = zeta'(f zeta'' + B/zeta^2)`
`= B zeta'(1/zeta^2 - zeta/s^3) >= 0` while `zeta' > 0`, since `s >= zeta` (checked:
`the_monotone_quantity_W_does_not_decrease_on_an_outward_leg`). So while `zeta' > 0`, `(f/2) zeta'^2 >= W0 + B/zeta > 0`,
so `zeta'` cannot reach 0. It stays `>= sqrt(2 W0/f)`, `zeta -> infinity` linearly. By (2c) the orbit exists
for all time.

So: `E < 0`, `c != 0` (no hit ever), the diameter is infinite, **no turn at any time**. MARGIN holds
vacuously (empty set, `inf = +infinity`). RETURN fails. This is the P-type orbit of `LEAF_B.md`:
body 3 leaves, the pair keeps `E_pair = E - (f/2) v_inf^2 < E`. The statement
"u-margin uniform iff `sup|z| < infinity`" is therefore **false as worded**, and its corrected form is the
Theorem of section 5. In the all-time sense the flow is reversible (`rho' -> -rho'`, `zeta' -> -zeta'`),
so the reversed orbit is a capture orbit. A statement over `t in R` needs RETURN in both directions.

Also: this start has `e = 0.2329 < k = m^5/(4c^2) = 1/4`, outside the barrier region of (2e), as it must be.

## 7. What this does for the strategy

* The u-margin, in the isosceles class, is the single scalar condition `sup_n |zeta_n| < infinity` over turns,
  plus RETURN. `u* = B/(sup s_n)`. There is no loss to estimate and nothing to sum over trips, so the K1
  divergence (`S^-3/2` per trip) never enters. This matches the strategy's claim.
* The gap floor `r >= c^2/(4 m Pi)` and the ceiling `r <= Pi/e` are exact and for all time (2a, 2b). So the
  J-margin of strategy B is free, as the task says. Also the nearest pair is {1,2} on all far trips.
* **A region where the u-margin is free as well:** `E < -m^5/(4 c^2)` (2e). Then `s <= B/(e - k)` always
  and `u = B/s >= e - k` at every turn. That is a margin from an integral alone.
  In this region no KAM is needed. It excludes P and O by an exact barrier. It is a measure-positive set of
  isosceles starts, and still symmetric and measure zero in the full problem.
* Outside it, for `E >= -m^5/(4c^2)`, the lemma says only: the u-margin is `sup |zeta_n|`. The 2D section map
  has to bound that.

## 8. What is not shown

* **The open core** (named `sorry` in the program): for a given start with `E >= -m^5/(4c^2)`,
  `sup_t |zeta| < infinity`. Nothing here proves it, and nothing here says it is false. Isosceles orbits of
  type P exist (section 6), and type O (oscillatory, Sitnikov-like, `zeta` unbounded with returns) is not
  excluded by anything here. That orbits of type O exist in the isosceles class with `E < 0` was **not read**
  and is not used.
* **Link to the section map.** Suppose the start lies inside an invariant circle of the area-preserving
  return map on a section. For this to bound `sup_t |zeta|`, you need the time between returns, and the
  `zeta`-excursion between them, bounded on the enclosed disc. A natural section is `zeta = 0`,
  `zeta' > 0`, coordinates `(r, p_r)`. Between two crossings, `zeta` makes one excursion with
  turn height `Z` fixed by the crossing data through (1) and `u = B/s`, i.e. `Z` is a continuous function of
  `(r, p_r)` on the section, bounded on a compact disc. But the crossing of `zeta = 0` may never recur (type
  P), and the enclosed disc must be compact and avoid orbits that never return. Not shown. That belongs to
  c1-b1 and c1-b2, which are not in this worktree.
* RETURN is a separate hypothesis. It is implied by (a), not by MARGIN.
* J1 to J4. J1 (invariance) and J3 (global existence) are standard; the proofs above are short but are
  written by hand and not checked by a program.
* The time direction: only `t >= 0`. The case `c = 0` is left out.
* No `E >= 0` claim. Only `E < 0` is used.
* Float: no float run was made.

## Reduced statements

1. **(Proved by hand, joins J1 to J4)** Theorem of section 5: (a) iff (b) iff (c).
2. **(Proved by hand)** Counterexample to the unconditioned lemma: section 6.
3. **(Proved by hand and checked)** Barrier region: `e > m^5/(4c^2)` gives `s <= B/(e - m^5/(4c^2))` for all `t`.
4. **(Open)** `sup_t |zeta| < infinity` for a given start with `E >= -m^5/(4c^2)`; equivalent by 1 to
   RETURN and MARGIN. This is the one thing the section map must supply.
