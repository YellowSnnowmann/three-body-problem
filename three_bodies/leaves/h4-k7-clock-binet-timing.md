# h4-k7-clock-binet-timing: the window narrows; the previous obstruction is not an obstruction to this method

Serves the core `k7-clock` (note 89), the **spin-bounded-below** branch `|s0| >= 1/2`, where
`e0 = sqrt(1 - |s0|^2) <= sqrt(3)/2` and the true-anomaly clock `phi_dot = |s|/r^2` is genuine.
The leaf asks whether a **genuine periapsis** — a radial turning point `y = q.u = 0` with
`X = 1 - rho r = +e` — occurs by time `t <= 6.53`. Program:
[h4-k7-clock-binet-timing.totum.py](h4-k7-clock-binet-timing.totum.py).

**Status: reduced** (window narrowed; the previous obstruction corrected). Two things change:

1. **(C1) The previous obstruction is not an obstruction to this method.** The earlier draft's
   `(W)` exhibited a forcing with `|f| <= M lambda` and no periapsis by `6.53` and concluded that
   "Strategy 2 is blocked". That counterexample (and every resonant one like it) is **inadmissible**
   for this leaf's own reduction: the leaf's forcing bound `|f| <= (15 * 2.04 + 2.04^3) lambda` is
   *derived* from `rho(0) = 1` and `|B| <= lambda r^2`, and at `tau = 0` these force
   `|f(0)| = |r0 B(0)| <= lambda r0^3 <= 8.49 lambda`, far below the `M lambda = 39.2 lambda` a
   resonant forcing needs. Section 5.
2. **(N1)/(N2) The window narrows by a rigorous factor.** For **every** forcing consistent with the
   leaf's bounds — `(1 - rho)(0) = 0`, `|1 - rho| <= 15 lambda`, `|(1 - rho)'| <= 2.016 lambda`,
   `|B| <= lambda r^2` — one has `int_0^{2 pi} f cos tau dtau >= -76 lambda` (section 6). Hence a
   genuine periapsis occurs **before `tau = 2 pi`**, i.e. by `t < 6.53`, for every phase with
   `e0 sin a > 76 lambda`. The window shrinks from `e0 sin a <= 156.8 lambda` to `e0 sin a <= 76 lambda`.

The genuinely open gap is now the narrow residual `e0 sin a <= 76 lambda` (section 7); numerical
evidence (the maximal admissible forcing) puts the periapsis there at `t <= 6.35 < 6.53`, so the
method is **not** blocked. `(T)` and `(CV)` of the previous draft are kept. Nothing is weakened.

## 0. What this leaf changes

The previous draft was `reduced`: `(CV)` closed every phase but `a in (2 pi/3, pi)`, and `(W)`
claimed the window was impassable for any argument using only `|f| <= M lambda`. This rewrite keeps
`(CV)` and **refutes `(W)` as an obstruction to this method** (it ignores the energy-drift bound the
leaf itself uses), and **narrows the window** from `e0 sin a <= 156.8 lambda` to `e0 sin a <= 76 lambda`
by a rigorous by-parts bound on `int f cos tau dtau`. It does not close the residual.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`; `M = m1 + m2`, `mu_i = m_i/M`, `gamma = m3/M > 0`, `c = max(mu1, mu2)`.
Units: length is the initial osculating inner semimajor axis, time `sqrt(a^3/(G M))`, so `G M = 1`.
Write `q = x1 - x2`, `u = q'`, `r = |q|`, `s = q x u`, `h = |s|`, `y = q.u`, `Y = x3 - xc`,
`R = |Y|`, `w0 = Y(0).V(0)/R(0)`, and

    rho = 2/r - |u|^2,   lambda = 2 gamma / D^3.

**Hypotheses** (as in [h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md)):

* (H1) condition (1) of note 89 holds and `lambda = 2 gamma / D^3 <= 1/1000`;
* (H2) `rho(0) = 1`;
* (H3) a classical solution exists on `[0, 7]` (all distances positive);
* (H4) the spin is bounded below, `|s0| >= 1/2`, so `e0 = sqrt(1 - |s0|^2) <= sqrt(3)/2`.

Put `tau(t) = int_0^t ds/r(s)`, `T* = tau(7)`, `t(tau)` its inverse,
`f = (1 - rho) r + r B`, `B = q.T`, `k = 1 + (r0 - 1) cos tau + y0 sin tau`, `delta = r - k`,
`M = 39.2`, `r0 - 1 = e0 cos a`, `y0 = e0 sin a`, and `tau_m = (a + pi) mod 2 pi`.

**Statements** under (H1)-(H4).

1. **(T)** `t(2 pi) = int_0^{2 pi} r d tau <= 2 pi (1 + M lambda) < 6.53`, and `T* > 2 pi`; the
   angular action `int r^2/h d phi` over that period equals `t(2 pi)`. (Previous draft; kept.
   This is a read join **J9** to
   [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md) parts (d), (e):
   the timing uses the integrated-twice identity, and `T* > 2 pi` is what makes `t(2 pi)` defined.
   Only the final rational comparison is machine-checked, by `time_of_one_turn`.)
2. **(CV)** if `e0 > 392 lambda` and `a not in (2 pi/3, pi)`, a genuine periapsis occurs by
   `t <= t(2 pi) < 6.53`. (Previous draft; kept.)
3. **(C1)** at `tau = 0` every admissible forcing obeys `|f(0)| <= lambda r0^3 <= 8.49 lambda < M lambda`.
   A forcing with `|f(0)| = M lambda` (in particular the resonant `f = -M lambda cos tau`) is therefore
   **not** admissible. *(new)*
4. **(N1)** for every admissible forcing, `int_0^{2 pi} f cos tau d tau >= -76 lambda`. *(new)*
5. **(N2)** if `a in (0, pi)`, `e0 > 4 M lambda`, and `e0 sin a > 76 lambda`, then a genuine periapsis
   occurs in `(a + pi/2, 2 pi)`, hence by `t < 6.53`. The one phase window not covered by `(CV)`,
   `(N2)` together is `a in (2 pi/3, pi)` with `e0 sin a <= 76 lambda`. *(new)*

## 2. Sources, and whether they were read

* [note 89, sections 2, 3, 4](../notes/89-b-binary-clock.md): **read in full**. Section 2 is the
  drift bounds `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda`, `|rho - 1| < 15 lambda`,
  `|rho'| <= 2.016 lambda`, `|B| <= lambda r^2`, `r < 2.04`; section 3 is the lifted angle; section 4
  is the tau clock `r_tautau + r = 1 + f`, `|f| < 39.2 lambda`, `t = int r d tau`.
* [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md): **read in full**.
  Its (a)-(f) are the clock inversion, the forcing bound, Duhamel, the integrated-twice identity
  `(d)`, `t(2 pi) < 6.53` and `T* > 2 pi` `(e)`. Taken as **read proved inputs** (J-osc, J9). In
  particular the timing `(T)` and the definition of `t(2 pi)` rest on (d), (e), not on anything
  re-proved here.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md): **read in full**;
  the first-exit bootstrap and `e^2 = 1 - rho h^2` are theirs (J1, J2).
* [h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md): **read in full**. Its sections 2, 4,
  5 give the element tube and the periapsis constant `r <= (1 - e0 + 29 lambda)/(1 - 15 lambda) <=
  1 - e0 + 45 lambda`; its **O1** is the timing step attacked here.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md), [H-README.md](H-README.md),
  [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md), `LEAF_B.md` sections H/H6/H7: **read**.
* Stiefel-Scheifele: **NOT read**; nothing rests on it. No outside paper was read. Numeric probes
  (section 7) are **evidence only**, marked so.

## 3. Joins made only by reading (no program checks them)

* **J1.** Newton in units `G M = 1`: `q'' = -q/r^3 + T`, `|T| <= lambda r`, `rho = 2/r - |u|^2`,
  `rho' = -2 u.T`, `B = q.T`, `|B| <= lambda r^2` — [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md), read.
* **J2.** first-exit bootstrap on `[0, 7]`: `|rho - 1| < 15 lambda`, `|rho'| <= 2.016 lambda`,
  `r < 2.04`, `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda` — same, read.
* **J-osc.** the tau-clock facts (a)-(f) of [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md):
  `dt/dtau = r`, `r_tautau + r = 1 + f`, `|f| <= 39.089664 lambda < M lambda`, `delta'' + delta = f`,
  `|delta|, |delta_tau| <= 4 M lambda`, `t(2 pi) < 6.53`, `T* > 2 pi`, `(r0 - 1)^2 + y0^2 = e0^2`. Read.
* **J3.** `int_0^{2 pi}|sin| = int_0^{2 pi}|cos| = 4` and `int_0^{2 pi}(1 - cos) = 2 pi` (FTC,
  periodicity); also `int_0^{2 pi}|sin(2 tau - a)| d tau = 4`. Named sorry `sorry_turn_integral_abs_cos`.
* **J4.** IVT/convexity give the crossing and the min-is-`+e` (sections 4, 6). Named sorry
  `sorry_crossing_and_min_is_plus_e`.
* **J9.** `T* > 2 pi`, and the integrated-twice identity
  `int_0^T delta = int_0^T f(s)(1 - cos(T - s)) ds` (whence `|int_0^T delta| <= 2 pi M` for
  `0 <= T <= 2 pi`) — [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md)
  parts (e) and (d), read. These are what `(T)` uses: without `T* > 2 pi`, `t(2 pi)` is not defined;
  and the sharp timing is the integrated-twice identity, not the pointwise `|delta| <= 4 M lambda`
  bound (which alone gives only `2 pi (1 + 4 M lambda) = 7.27 > 6.53`).

## 4. The kept facts: (T), (CV), and the tau clock

The tau clock and `(T)` are exactly the previous draft's section 4 (read J-osc, J9): `dt/dtau = r`,
`r_tautau + r = 1 + f`, `|f| <= M lambda`, `delta'' + delta = f` with zero data,
`|delta|, |delta_tau| <= 4 M lambda`, `t(2 pi) < 6.53`, `T* > 2 pi`. The last two are the read join
J9: `(T)` is not independent of the Sundman leaf, and its `t(2 pi)` needs `T* > 2 pi`. `(CV)` is the previous draft's
section 6: on `J = {|tau - tau_m| <= pi/3}` (where `cos(tau - a) <= -1/2`) `r_tautau >= e0/2 - 196 lambda > 0`
for `e0 > 392 lambda`, so `r` is strictly convex there and `r_tau` has a unique `-`-to-`+` crossing;
at that crossing `r_tautau > 0` and `X = r_tautau - r B >= -lambda r^3 >= -8.49 lambda`, so `X = +e`
(the alternative `X = -e` needs `e <= 8.49 lambda < e0 - 29 lambda`). Both are unchanged here.

## 5. (C1) the previous obstruction is inadmissible

The previous `(W)` produced a forcing `f` with `|f| <= M lambda` and no periapsis by `6.53`; a
representative is the single resonant mode `f(tau) = -M lambda cos tau` (closed form, section 7),
whose value at `tau = 0` is `f(0) = -M lambda`, so `|f(0)| = 39.2 lambda`.

But the leaf's forcing is **not** an arbitrary `|f| <= M lambda`. By J1, `f = (1 - rho) r + r B`, and
by (H2), `rho(0) = 1`. Hence at `tau = 0`,

    f(0) = (1 - rho(0)) r0 + r0 B(0) = r0 B(0),    |f(0)| = r0 |B(0)| <= r0 * lambda r0^2 = lambda r0^3,

using `|B| <= lambda r^2` (J1). With `r0 < 2.04` (J2),

    |f(0)| <= lambda (2.04)^3 = 8.489664 lambda < 39.2 lambda = M lambda.                (C1)

So any forcing with `|f(0)| = M lambda` — the resonant modes and the previous `(W)` witness — violates
the leaf's own bounds at `tau = 0` and is **not a forcing this leaf admits**. `(W)` therefore refutes
only the crudest "bound-only" reading (`|f| <= M lambda`), not the reduction the leaf actually uses.
The check `8.489664 < 39.2` is machine-checked (`f0_bound_is_below_M`).

## 6. (N1)/(N2) the window narrows to `e0 sin a <= 76 lambda`

Throughout let `g = 1 - rho`. On `[0, 7]` (J2): `g(0) = 0`, `|g| <= 15 lambda`, `|g'| <= 2.016 lambda`,
`|B| <= lambda r^2`, `r < 2.04`, `|delta| <= 4 M lambda`.

**(N1) The resonant component of `f` is bounded.** With `r = k + delta = 1 + e0 cos(tau - a) + delta`,

    int_0^{2 pi} f cos tau dtau = int_0^{2 pi} g r cos tau dtau + int_0^{2 pi} r B cos tau dtau,   (6.1)
    int_0^{2 pi} g r cos tau dtau = int g cos tau + e0 int g cos(tau - a) cos tau + int g delta cos tau.

Each piece is bounded by the **slow variation** of `g` (`g(0) = 0`, `|g'| <= 2.016 lambda`), by parts:

* `int_0^{2 pi} g cos tau dtau = [g sin tau]_0^{2 pi} - int g' sin tau dtau`, and the boundary term
  vanishes (`sin 2 pi = sin 0 = 0`), so `|int g cos tau| <= 2.016 lambda * 4 = 8.064 lambda`;
* `int_0^{2 pi} g dtau <= int_0^{2 pi} 2.016 lambda tau dtau = 2.016 lambda (2 pi)^2/2 < 39.8 lambda`,
  using `|g(tau)| <= 2.016 lambda tau` (from `g(0) = 0`, `|g'| <= 2.016 lambda`);
* `|int_0^{2 pi} g cos(2 tau - a) dtau| <= (1/2) 2.016 lambda * 4 = 4.032 lambda` (same by parts);
* `|int_0^{2 pi} g delta cos tau| <= 15 lambda int |delta| <= 15 lambda * 2 pi * 4 M lambda < 14.8 lambda`
  (at `lambda <= 1/1000`);
* `|int_0^{2 pi} r B cos tau dtau| <= lambda r_max^3 * 4 = 4 (2.04)^3 lambda = 33.96 lambda`.

Combining, and using `|cos a| <= 1` and `e0 <= sqrt(3)/2`,

    int_0^{2 pi} f cos tau dtau >= -[8.064 + e0 (19.9 + 2.016) + 14.8 + 33.96] lambda
                                >= -[8.064 + 18.98 + 14.8 + 33.96] lambda = -75.8 lambda > -76 lambda.   (N1)

The check `8.064 + 0.866*21.916 + 14.8 + 33.96 < 76` and its exact-rational pieces are machine-checked
(`resonant_component_bound`). This is the exact sense in which the previous `(W)` is not an obstruction:
its witness needs `int f cos tau dtau = -pi M lambda = -123.2 lambda`, which `(N1)` forbids.

**(N2) A periapsis before `2 pi` when `e0 sin a > 76 lambda`.** Let `a in (0, pi)`, `e0 > 4 M lambda`.
Three values of `y = r_tau = -e0 sin(tau - a) + delta_tau`:

* `y(0) = e0 sin a > 0` (increasing);
* at `tau = a + pi/2 in (pi/2, 3 pi/2) subset (0, 2 pi)`: `y = -e0 + delta_tau <= -e0 + 4 M lambda < 0`
  (J-osc, `e0 > 4 M lambda`);
* `y(2 pi) = e0 sin a + int_0^{2 pi} f cos tau dtau >= e0 sin a - 76 lambda > 0` by (N1).

So the continuous `y` is `+` at `0`, `-` at `a + pi/2`, and `+` at `2 pi`: it has a `-`-to-`+`
crossing `tau* in (a + pi/2, 2 pi)`, a strict local minimum of `r`. At it `r_tautau >= 0`, so
`X = r_tautau - r B >= -lambda r^3 >= -8.49 lambda`; the alternative `X = -e` needs
`e <= 8.49 lambda < e0 - 29 lambda` (`e0 > 4 M lambda > 37.5 lambda`), so `X = +e`: a **genuine
periapsis**. It is at `tau* < 2 pi`, and `t` is increasing, so `t(tau*) < t(2 pi) < 6.53` by `(T)`.

Therefore, with `(CV)` for `e0 > 392 lambda` and `(N2)`, the only phase not covered is

    a in (2 pi/3, pi)  and  e0 sin a <= 76 lambda.                                          (6.2)

The window has narrowed from `e0 sin a <= 4 M lambda = 156.8 lambda` (previous draft) to
`e0 sin a <= 76 lambda` (machine-checked `window_narrowed`).

## 7. The residual, and the numerical evidence that the method is not blocked

The residual (6.2) is `a` within `~76 lambda / e0` of `pi` (so the start is essentially at a periapsis,
`y0 = e0 sin a` small, `r0 = 1 + e0 cos a ~ 1 - e0`). Here `(N2)` does **not** apply: its hypothesis
`e0 sin a > 76 lambda` fails, and a failed hypothesis proves nothing about the other case. In
particular it is wrong to read `(N2)` as showing there is no periapsis before `2 pi`: the `tau`
window `[0, 2 pi]` maps under `t` to `[0, t(2 pi)]` with `t(2 pi) < 6.53`, so a periapsis slightly
past `tau = 2 pi` can still lie before `t = 6.53`. Whether the first minimum of `r_tau` falls in
`[0, 2 pi]`, or in the short stretch `(2 pi, t^{-1}(6.53))`, is precisely what is not settled; the
crude slope bound `r_tautau >= e0/2 - 5 M lambda` degenerates at `e0 = 392 lambda`, so the `(N2)`
time bound does not extend past the window. This is the honest open gap: it needs the post-window
location of the minimum, not just the `[0, 2 pi]` computation.

**Evidence (not proof) that the residual is also fine.** The most adversarial admissible forcing
respecting every drift bound is the maximal slow ramp `g(tau) = min(2.016 lambda tau, 15 lambda)`,
`B = 0` (this maximises `int g dtau`, hence the resonant push `int g r cos tau dtau`). For this forcing
the first genuine periapsis is found at

    e0      a = pi - 0.001   a = pi - 0.1   a = pi - 0.2
    0.4     t = 6.343        t = 6.282      t = 6.219
    0.6     t = 6.343        t = 6.302      t = 6.259
    0.8     t = 6.343        t = 6.322      t = 6.299

(closed form and an independent RK4 agree; a random search over 60 slowly-varying `g` with `|g'| <=
2.016 lambda`, `g(0) = 0`, plus a small `B`, gives worst `t = 6.31`). In every case `t < 6.53`, with
margin `> 0.18`. So the admissible forcing space does **not** break `6.53`, and the previous
"Strategy 2 is blocked" conclusion is **retracted**. The earlier counterexample `f = -M lambda cos tau`
(full window sweep) does break `6.53` (`t = 6.598` at `e0 = 0.4`, `a = pi - 0.001`), but it is
inadmissible by (C1) and (N1). These are float runs; they are evidence only, named
`sorry_numeric_residual`.

## 8. What is open, and the parent

* **Open: the narrow residual (6.2)**, `a in (2 pi/3, pi)` with `e0 sin a <= 76 lambda`. Whether every
  **admissible** forcing (hence every real orbit on the branch) has a genuine periapsis by `6.53` there
  is not proved; the evidence of section 7 says yes with margin `> 0.18`. The `[0, 2 pi]` computation
  does not decide it: the first minimum may lie just past `tau = 2 pi` but still at `t < 6.53`, so a
  proof must locate that minimum, not only show the window `[0, 2 pi]` has no minimum.
* **Not a refutation of the lemma.** No admissible counterexample is exhibited; the resonant one is
  inadmissible. So the lemma is neither proved nor refuted for real orbits.
* **Parent.** The parent [h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md)
  consumes only "there is `t_m in [0, 6.53]` with `r(t_m) <= 1 - e0 + 157 lambda`", proved
  unconditionally by the direct Sundman clock. The residual costs the sharper `45 lambda` constant, not
  that statement.

## 9. Named sorries

The program's `--sorries` lists exactly three steps; none is a claim about this problem:

* `sorry_turn_integral_abs_cos` — `int |sin|, |cos| <= 4` and `int_0^{2 pi}(1 - cos) = 2 pi` (J3);
* `sorry_crossing_and_min_is_plus_e` — IVT on the continuous `y` between its three signs, the local
  minimum is a genuine periapsis (sections 4, 6);
* `sorry_numeric_residual` — the section-7 float runs (the ramp and the random search) are evidence,
  not proof.

`(C1)`, `(N1)`, `(N2)` and the narrow window are otherwise fully shown, conditional only on the read
joins J1, J2, J-osc, J9 and the two calculus sorries.

## 10. Program, and the checks run

`uv run totum three_bodies/leaves/h4-k7-clock-binet-timing.totum.py` prints

    h4-k7-clock-binet-timing: window narrowed to e0 sin a <= 76 lambda; (W) inadmissible
    ...: not finished (15 theorems; resting 3 on sorry, 2 on assumptions)   [exit 0]

and `--sorries` lists exactly the three steps of section 9. The program checks, with exact rationals
and no float: `(2.04)^3 = 132651/15625 = 8.489664 < 39.2` (C1); the `(N1)` pieces `2.016 * 4 = 8.064`,
`(1/2) * 2.016 * 4 = 4.032`, `2 * 2.016 * (31416/10000)^2 < 39.7945`, `15 * 2 * pi * 4 * 39.2 / 1000 < 14.779`,
`4 (2.04)^3 = 33.958656`, and the sum `8.064 + (867/1000)*21.91325 + 14.778 + 33.958656 = 75.799 < 76`; the
narrow window `76 < 156.8 = 4 M`; and the `(CV)`/`(T)` thresholds of the previous draft (`392 lambda`,
`2 pi (1 + 39.2 lambda) < 6.53`). Two theorems rest on `given` hypotheses (the scalar implications),
discharged in the prose. `uv run ruff check` and `uv run ruff format --check` on the program: pass.
Not run (final judge): full `pytest`, repo-wide ruff, `--sorries` on `general_theorem.totum.py`.
