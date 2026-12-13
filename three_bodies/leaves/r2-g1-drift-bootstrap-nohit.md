# r2-g1-drift-bootstrap-nohit: the first-failure bootstrap for the drift lemma

Serves `g1-drift` (S1). Kind: reduction. Status: **proved-conditional**.

The statement holds, with explicit `S*`, with exponent `3/2`, and it is well posed once three
corrections are made (section 1). Every step is written out. The one input that is not
re-proved here is the tidal force theorem of
[`s1-tidal-force-and-potential-bounds-general`](s1-tidal-force-and-potential-bounds-general.md)
(hand proof there, one named `sorry` in its chem file for the Taylor step). Nothing here uses
note 87, so none of note 87's normalisations (`a0 = 1`, `kappa >= 1/4`, `S >= 10^12`) enter.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `leaves/s1-tidal-force-and-potential-bounds-general.md` (theorem, items 1 and 3, `theta = 1/2`) | **read in full**. Used as a black box: `abs(T) <= 16 m3 r / R^3` and `abs(Y'' + mt N / R^2) <= 12 mt r^2 / R^4` when `r <= R/2`. |
| `leaves/s1-far-gaps-and-pair-identity.md` part (a) | **read**. Far gaps `>= R - c r`, `c < 1`. |
| `leaves/s1-escape-and-return-endpoint-hypotheses.md` (DR, join 7, section 6) | **read**. This lemma proves DR. |
| `leaves/s2-hysteresis-dwell-time.md` sections 2 to 5 | **read**. Used only for the no-switch corollary (section 7). |
| `leaves/s1-spin-and-energy-drift-whole-excursion.md` section 1, 2 | **read in part**. Its Lemma I (outer integrals) is the model for section 4, redone here in general constants. |
| `notes/87`, `notes/89`, `notes/108` | **not read here.** Nothing rests on them. |

Joins no program checks:

1. The tidal theorem above (hand proof in its leaf). Its hypothesis is `r <= theta R`, `theta = 1/2`.
2. Kepler facts for the osculating ellipse with `eps < 0` (`kappa = G(m1+m2)`, `s = q x u`):
   `|s|^2 = kappa a (1-e^2)`, `|u|^2 = kappa (2/r - 1/a)`, `a(1-e) <= r <= a(1+e)`. Textbook, not looked up.
3. Vector identities from `q'' = -kappa q/r^3 + T`: `eps' = u.T`, `s' = q x T`. And with
   `h = Y x Y'`, `Y'' = -mt N/R^2 + U`: `h' = Y x U`, `R'' = |h|^2/R^3 - mt/R^2 + N.U`.
   One-line derivations are in section 3. The chem file does not see vectors.
4. The first-failure (continuity) argument and extension of a maximal solution while the gaps
   stay bounded below. Standard ODE facts, by hand (section 5).
5. The Beta-type integral bound (section 4, step 3) is shown by hand and is the one named
   `sorry` `leg_time_integral` in the chem file.
6. Instantiating the scalar theorems of the chem file at the physical quantities is by reading.
   `uv run chemlean` on it: "not finished", 12 theorems, 1 resting on sorry, 11 on assumptions.
   `--sorries`: only `leg_time_integral`.

Program: `r2-g1-drift-bootstrap-nohit.chem.py`. No float run supports a claim. One float
check, the sup of `x0^(3/2) int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx` is `0.9428 = 2 sqrt(2)/3`,
is only evidence that the constant 9 below is not too small. It is not used.

## 1. Statement, corrected

Notation. `G` is absorbed. `m1, m2` are the pair, `m3` the far body. `kappa = m1 + m2`,
`mt = m1 + m2 + m3`. `q = x2 - x1`, `r = |q|`, `Y` the far body relative to the pair centre,
`R = |Y|`, `h = Y x Y'` (its norm `|h|`), `u = q'`, `s = q x u`, `eps = |u|^2/2 - kappa/r`,
`a = -kappa/(2 eps)`, `e^2 = 1 - |s|^2/(kappa a)`.

Corrections to the statement as given.

1. **`S*` depends on `da`, and not on `d`.** The hypothesis "`a(t0)` in `[a_lo + da, a_hi - da]`"
   has a free `da > 0`. The conclusion `a in [a_lo, a_hi]` holds only if the drift is `<= da`,
   so `S*` must depend on `da`. The floor `d` does not enter `S*`. The argument for `S*` uses
   only `r >= a(1-e) >= eta a_lo / 2`.
2. **NOHIT is not needed for the bounds.** On the maximal solution the bootstrap itself gives
   `r >= eta a_lo / 2` and the far gaps `>= R - 2 a_hi`, so the solution exists on all of
   `[t0, t1]`. NOHIT is kept as a hypothesis only if one wants "all gaps `>= d`" as a
   conclusion. That conclusion holds when `d <= eta a_lo / 2`, and it is not part of this
   lemma. `d <= a_lo` is not used either.
3. **`t1` when `R'(t0) = 0`.** Then `R''(t0) < 0` (section 4), `R < S` just after, and the
   excursion is empty: `t1 = t0`. Define `t1 = sup{ t > t0 : R > S on (t0, t) }`. It is the first
   return, or `infinity`. The conclusions hold trivially at `t0` in the empty case.

**Lemma.** Fix `m1, m2, m3 > 0`, `a_hi > a_lo > 0`, `da in (0, (a_hi - a_lo)/2]`, `eta in (0,1)`,
`h_max > 0`. Let `mt = m1 + m2 + m3`. Put

    r_min = eta a_lo / 4,            c3 = 18 / sqrt(mt),
    K_eps = 32 m3 a_hi sqrt(2 kappa / r_min),   K_s = 64 m3 a_hi^2,   K_h = 48 mt a_hi^2,

    S_geo = max( 14 a_hi , 16 h_max^2 / mt ),

    D* = c3 * max(  (2 a_hi^2 / kappa) K_eps * max(2/da, 9/a_lo) ,
                    20 K_s / sqrt(kappa a_lo eta) ,
                    2 K_h / h_max ),

    S* = max( S_geo , (D*)^(2/3) ).

Let `S >= S*`. Let `t0` be a time with `R(t0) = S`, `R'(t0) >= 0`, the pair `(1,2)` the nearest,
`a(t0) in [a_lo + da, a_hi - da]`, `e(t0) <= 1 - eta`, `|h(t0)| <= h_max`. Let `t1` be as in
correction 3 and take the maximal solution. Then it exists on `[t0, t1]` (all of `[t0, infinity)`
if `t1 = infinity`), and for every `t` there:

* (i) `R >= S`;
* (ii) `|a(t) - a(t0)| <= da/2`, so `a in [a_lo + da/2, a_hi - da/2] subset [a_lo, a_hi]`;
* (iii) `|s(t)| - |s(t0)|` is at most `K_s c3 S^(-3/2)` in absolute value, and `e(t) <= 1 - eta/2`;
* (iv) `| |h(t)| - |h(t0)| | <= h_max / 2`, so `|h| <= 2 h_max`;
* (v) the other two gaps are `>= R - 2 a_hi >= 10 a_hi`, strictly larger than `r < 2 a_hi`,
  so the pair stays strictly the nearest.

The constants depend on masses, `a_lo, a_hi, da, eta, h_max`. They do not depend
on `B = max R`, on `R'(t0)`, or on the sign of the outer energy.

Also DR (the `s1-escape` hypothesis) holds with `gamma = 3/2`: `|a(t) - a(t0)| <= C S^(-3/2)`
and `| |s|(t) - |s|(t0) | <= C S^(-3/2)` with `C` as above.

## 2. The weak bootstrap set

Say that `t` is *good* if on `[t0, t]` all of these hold (the weak form):

* W1 `a in [a_lo, a_hi]` (so `eps < 0` and the elements are defined);
* W2 `1 - e >= eta/4` (so `e < 1`, `s != 0`);
* W3 `|h| <= 2 h_max`;
* W4 `R >= S`.

At `t0` all four hold strictly in W1 to W3: `a(t0)` is interior, `1 - e(t0) >= eta > eta/4`,
`|h(t0)| <= h_max < 2 h_max`; and `R(t0) = S`.

**Consequences of W1, W2 (pointwise).** By join 2:

* `r <= a(1+e) < 2 a_hi`, and `r >= a(1-e) >= a_lo eta / 4 = r_min`.
* `|u|^2 = kappa (2/r - 1/a) <= 2 kappa / r_min`.
* `r < 2 a_hi <= R/2` since `R >= S >= 14 a_hi >= 4 a_hi`. So the tidal theorem applies at `theta = 1/2`.
* Far gaps: by far-gaps part (a), `|x3 - xi| >= R - c r >= R - 2 a_hi > 0` with `c < 1`.
  So only the pair gap `r >= r_min` can be small, and it is not. No collision happens on a good interval.

## 3. The force bounds, with the constants

By the tidal theorem at `theta = 1/2` (`C1 = 16 m3`, `C3 <= 12 mt`):

    |T| <= 16 m3 r / R^3,        |U| <= 12 mt r^2 / R^4,     (U := Y'' + mt N/R^2).

Derivations of the rates, all at good times:

* `eps' = u.q'' + kappa (q.u)/r^3 = u.(-kappa q/r^3 + T) + kappa (q.u)/r^3 = u.T`. So
  `|eps'| <= |u||T| <= sqrt(2 kappa / r_min) * 16 m3 * 2 a_hi / R^3 = K_eps / R^3`.
* `s' = u x u + q x q'' = q x T`. So `|s'| <= r |T| <= 16 m3 r^2 / R^3 <= 64 m3 a_hi^2 / R^3 = K_s / R^3`
  (as `r^2 < 4 a_hi^2`).
* `h' = Y' x Y' + Y x Y'' = Y x U` (as `Y x N = 0`). So `| |h|' | <= |h'| <= R |U| <= 12 mt (4 a_hi^2) / R^3 = K_h / R^3`.
* Radial: `R'' = |h|^2 / R^3 + N.Y''` (from `|Y'|^2 - R'^2 = |h|^2 / R^2`). So
  `R'' = -(mt / R^2) Lambda`, `Lambda = 1 - |h|^2/(mt R) - R^2 N.U / mt`.
  `|R^2 N.U| / mt <= 12 (4 a_hi^2) / R^2 = 48 a_hi^2 / R^2`. With `|h| <= 2 h_max`:
  `Lambda >= 1 - 4 h_max^2/(mt S) - 48 a_hi^2/S^2 >= 1/2` once `mt S >= 16 h_max^2` and `S >= 14 a_hi`
  (chem: `radial_acceleration_sign`). This is the content of `S_geo`.

So on a good interval **`R'' <= -mt / (2 R^2) < 0`**.

## 4. The time integral `int R^(-3) dt`, uniform in the turn radius

**Claim.** On a good interval `[t0, tau]`: `int_{t0}^{tau} R^(-3) dt <= c3 S^(-3/2)`, with `c3 = 18/sqrt(mt)`.

*Step 1: one turn.* `R'' < 0` so `v = R'` strictly decreases. With `v(t0) >= 0` it changes sign at
most once. So `[t0, tau]` is one outward leg (`v > 0`, from `R = S`) followed by at most one inward
leg (`v < 0`, down to `R >= S`). (If `v(t0) = 0` there is no outward leg and `R < S` at once.)
Let `B` be the turn radius, `B = infinity` if `v > 0` throughout.

*Step 2: speed from the turn.* Along a leg `R` is a good coordinate, and `d(v^2/2) = R'' dR`.
On the outward leg for `B < infinity`: `v^2(R)/2 = int_R^B |R''| d rho >= (mt/2)(1/R - 1/B)` (using
`|R''| >= mt/(2 rho^2)`). For `B = infinity`: `v` decreases and stays `> 0`, so it has a limit
`v_inf >= 0`, and `v^2(R)/2 = v_inf^2/2 + int_R^infinity |R''| d rho >= mt/(2R)`. The same
holds on the inward leg (it is `v^2(R)/2 = int_R^B |R''| d rho`). So on both legs

    v^2 >= mt (1/R - 1/B),        with 1/B = 0 if B = infinity.        (chem: speed_square_lower_bound)

This does not use `v(t0)`, so it is uniform in `R'(t0)`, and it does not use the energy sign.

*Step 3: the integral.* On a leg, `dt = dR / |v|`, so

    int_leg R^(-3) dt <= (1/sqrt(mt)) int_S^B R^(-3) (R B / (B - R))^(1/2) dR
                       = (1/sqrt(mt)) B^(-3/2) int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx,   x0 = S/B,

(substituting `R = B x`). For `B = infinity` the integrand is `R^(-5/2)` and the integral is
`(2/3) S^(-3/2) / sqrt(mt)`. For finite `B`:

* If `x0 <= 1/2`: split at `1/2`. On `[x0, 1/2]`, `(1-x)^(-1/2) <= sqrt 2`, giving
  `sqrt 2 * (2/3) x0^(-3/2)`. On `[1/2, 1]`, `x^(-5/2) <= 2^(5/2)` and `int (1-x)^(-1/2) = 2 sqrt(1/2)`,
  giving `2^(5/2) * sqrt 2 = 8`. Multiply by `B^(-3/2)`: `<= (2 sqrt 2 / 3) S^(-3/2) + 8 B^(-3/2) <= 9 S^(-3/2)`.
* If `x0 > 1/2`: `x^(-5/2) <= x0^(-5/2) <= 2^(5/2)` and `int_{x0}^1 (1-x)^(-1/2) dx = 2 sqrt(1 - x0) <= sqrt 2`, giving `<= 8 B^(-3/2) <= 8 S^(-3/2)`.

So each leg gives `<= 9 S^(-3/2)/sqrt(mt)`, and two legs give `c3 S^(-3/2)`. A partial leg is smaller.
(In the bootstrap the interval is `[t0, tau]` with `tau` good, so the turn may not have happened
yet. If `tau` is on the outward leg, `v(tau) > 0` and `d(v^2/2) = R'' dR` give
`v^2(R) >= mt (1/R - 1/R(tau))` for `R <= R(tau)`. This is the same bound with `B := R(tau) >= S`,
so step 3 applies verbatim with that `B`. If `tau` is on the inward leg, the turn `B` lies in
`[t0, tau]` and the full bound holds.)
(Here `B >= S` so `B^(-3/2) <= S^(-3/2)`.) QED. This is the content of the sorry
`leg_time_integral`, shown by hand. No term depends on `B`.

## 5. Closure and the first-failure argument

Let `delta := c3 S^(-3/2)`. Since `S >= (D*)^(2/3)` we have `c3 S^(-3/2) <= c3 / D*`, and each condition
in the max defining `D*` becomes a bound on `delta` times a constant `<= 1`. At a good time `t` the
drifts are:

* **Energy and axis.** `|eps(t) - eps(t0)| <= int |eps'| <= K_eps delta`. Since `a = -kappa/(2 eps)`,
  `a - a0 = 2 a a0 (eps - eps0)/kappa` (chem: `axis_drift_from_energy_drift`), and `a, a0 <= a_hi`:
  `|a - a0| <= (2 a_hi^2/kappa) K_eps delta =: delta_a`. By `D*`: `delta_a <= min(da/2, a_lo/9)`.
  So (ii): `a in [a_lo + da/2, a_hi - da/2]`, strictly inside W1.
* **Spin.** `| |s| - |s0| | <= K_s delta =: delta_s <= sqrt(kappa a_lo eta)/20`. At launch
  `|s0|^2 = kappa a0 (1 - e0^2) >= kappa a_lo (2 eta - eta^2) >= kappa a_lo eta`
  (chem: `launch_spin_square_floor`), so `delta_s <= |s0|/20`, and `|s| >= (19/20)|s0| >= 0`.
* **Eccentricity.** Now `at = a(t) <= (1 + 1/9) a0` since `delta_a <= a_lo/9 <= a0/9`. So
  `|s|^2 / (kappa a) >= (19/20)^2 / (10/9) * (1 - e0^2) >= (3/4)(1 - e0^2)` (chem: `eccentricity_closure`,
  `0.8122 >= 3/4`), and `(3/4)(2 eta - eta^2) >= eta - eta^2/4` (chem: `required_shrink_factor`).
  So `1 - e(t)^2 >= eta - eta^2/4`, which gives `e(t) <= 1 - eta/2` (chem: `eccentricity_from_spin_square`).
  This is (iii), and `1 - e >= eta/2 > eta/4`: **strictly better than W2**.
* **Angular momentum.** `| |h(t)| - |h0| | <= K_h delta <= h_max/2`, so `|h| <= 3 h_max / 2 < 2 h_max`: strictly better than W3.
* **R.** W4 holds on a good interval by definition of `t1` (outside `(t0, t1)` we stop).

**First failure.** Let `T_good = sup { tau in [t0, min(t1, T_max)) : every t in [t0, tau] is good }`,
where `T_max` is the end of the maximal solution. The set of good `tau` contains `t0`. It is closed in
`[t0, min(t1, T_max))` because W1 to W4 are closed conditions (and the elements are continuous: `r >= r_min > 0`). It is open there: at a good `tau` the closure above gives *strict*
inequalities in W1 to W3 at `tau`, hence a neighbourhood. So all of `[t0, min(t1, T_max))` is good.

*The solution does not end early.* On `[t0, T_max)` with `T_max <= t1`, good gives `r >= r_min` and
far gaps `>= R - 2 a_hi > 0`, and the speeds are bounded by the energy integral (kinetic energy = potential + the constant energy, and the
potential is bounded because all gaps are bounded below). With positions and
velocities bounded and the gaps bounded below, the vector field is bounded and Lipschitz on the
orbit, so the solution extends past `T_max`. This contradicts maximality unless `T_max > t1`
(if `t1 = infinity`: `T_max = infinity`). So the solution exists on all of `[t0, t1]`, and by
continuity the closed bounds hold at `t1` too. QED for (i) to (iv).

(v) Far gaps: `R - 2 a_hi >= 12 a_hi > r` as `S >= 14 a_hi` (chem `nearest_pair_and_hysteresis`, with `H = 1`).

## 6. How this settles what the other leaves left open

* **`s1-escape` DR.** DR is proved here under its own hypotheses, uniformly in `B`, with `gamma = 3/2`,
  `C = max(K_s, (2 a_hi^2/kappa) K_eps) c3`. It is the unaveraged exponent that leaf guessed. The
  `5/2` of the task text is **not** obtained here. It needs averaging over the inner phase
  (note 87 section 3, a different leaf).
* **NOHIT.** Section 5 shows the bootstrap produces the solution and the pair gap bound
  `r >= eta a_lo / 2`. NOHIT is not an input. DR can be read with NOHIT dropped (join 7 of that leaf
  becomes unnecessary), as long as the maximal solution is meant.
* **Iteration over trips.** One application gives `a, e, h` drifts `O(S^(-3/2))` from the launch values. Over
  many trips these may add. This lemma does not prevent that. A uniform common margin across trips is the
  M1 / T1 problem and is not claimed. The hypotheses at the next launch must be supplied by S2 afresh.

## 7. Link to the hysteresis rule

The rule of `s2-hysteresis-dwell-time` abandons the current pair `P` only when `g_P = Hhyst * gmin`
with `Hhyst > 1`. If `P = (1,2)` at `t0`, then by (v) `g_P = r` is the strict minimum on `[t0, t1]`, so
`gmin = g_P` and `g_P = Hhyst g_P` is impossible for `g_P > 0`. No switch happens on the excursion, and
nothing about `Hhyst` enters `S*`. Further, the other gaps exceed `Hhyst * r` as soon as
`S >= 2 a_hi (1 + Hhyst)` (chem: `nearest_pair_and_hysteresis`), if a later leaf needs that margin
(for example to switch to the other pair at a re-entry). That `P = (1,2)` is the current binary at `t0`
is a hypothesis read from the S2 hand-over. The gap Lipschitz constant `V` of that leaf is not used.

## 8. What is shown, what is left

Shown: the lemma with explicit `S*`, for all three choices of the far body (the tidal theorem is
labelling free), all `B`, both outer energy signs, `R'(t0) >= 0` of any size.

Left, as strictly smaller statements:

1. **Tidal force theorem** (items 1 and 3, `theta = 1/2`): hand proof in its own leaf, with its Taylor step a
   `sorry` in that chem file. This lemma is proved-conditional on it.
2. **Kepler joins** (join 2) and the standard ODE extension (join 4): textbook, not looked up.
3. **Beta integral** (section 4, step 3): shown here by hand (split at `x = 1/2`, two bounds). It is a
   `sorry` in the chem file only because chemlean has no integral.
4. **Exponent `5/2`**: needs the averaging remainder H3 (note 87 section 3). Not here.
5. **Multi-trip margin**: not here (section 6).
6. **`J = 0` equality case and TAIL (final departure)**: not here. The same bootstrap with `t1 = infinity` covers the
   outward leg of an unbounded excursion; the equality case is P2/P3.
