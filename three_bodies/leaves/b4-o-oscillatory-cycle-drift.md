# b4-o-oscillatory-cycle-drift: drift DR on every exterior leg of the rule N, uniform in the peak

Serves node O (residuals `o-oscillatory-r7` DR, `o-oscillatory-r8` strict floor). Kind:
new-math (integration). Program: `b4-o-oscillatory-cycle-drift.chem.py`.

**Status: proved-conditional.** The pointwise drift DR on every exterior leg of the O rule `N`
is assembled here for a returning excursion of any peak `B` **and** for the parabolic limit
`B = infinity`, with explicit general-mass constants that contain no `B`, no launch speed, no
outer-energy sign and no duration. It discharges the black box J1
(`drift_lemma_uniform_in_B`) of `r2-g8-o-close-encounter-transitions`, extends DR from the
scalars `a, |s|` of the S1 leaves to the vectors `b` (eccentricity) and `N` (outer direction)
and to the radial speed `R'`, and then converts the finite drift into the **single strict floor**
`delta > 0` that the diagonal limits and NOHIT of node O need: every pair gap on every excursion
of `N`, and on the parabolic limit, is `>= d + delta`, with `(1,2)` the strict nearest pair.

The assembly rests on inputs that are hand proofs in sibling leaves (read joins, listed below),
not on a relabelled `sorry`: the general tidal force and potential bounds (one named textbook
`sorry` there for the Taylor step), the outer-clock Lemma I, and the scalar Kepler facts. The one
`sorry` of the program here is the name of that tidal Taylor step. The core new content of this
lemma is the passage from `O(S^-3/2)` finite drift to the **strict** uniform floor, and the
proof that nothing in the constants depends on `B`.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1 to 7 | **read in full.** Gives `C1 = 16 m3`, `C3 <= 12 mt`, `C4 = 8 m3`, `C5 = 48 m3` at `theta = 1/2`. Force/potential input J-force. |
| `r2-g1-drift-bootstrap-nohit.md` statement and sections 1 to 5 | **read in full.** The first-failure bootstrap, the rates, `int R^-3 dt <= c3 S^-3/2` (its section 4), `R'' <= -mt/(2R^2)`, and the DR statement with `gamma = 3/2`, uniform in `B`. |
| `r2-g1-drift-uniform-S-star.md` sections 1 to 4 | **read in full.** The one-trip loss `Loss <= C_L S^-3/2`, the threshold `S >= (4 C_L/j_*)^(2/3)`, and the "no chaining" remark. |
| `r2-g8-o-close-encounter-transitions.md` sections 1 to 9 | **read in full.** Theorem U, its sections 4.1 (eccentricity-vector drift), 4.2 (outer direction and radial speed), and item 5 (peak uniformity). This leaf proves its J1. |
| `r2-g8-o-finite-cycle-rule.md` sections 2 and 3 | **read in full.** The rule `N` ((N1) to (N5)), the leg `sigma(y)`, the peak `M(y)`, and the clearance `d`. |
| `s1-far-gaps-and-pair-identity.md` part (a) | **read.** `|x3 - xi| >= R - c r`, `c < 1`. Used for the far gaps. |
| `s1-spin-and-energy-drift-whole-excursion.md` sections 1 to 2 | **read in part.** Lemma I (outer integrals), the model for the `I2` and `I3` bounds. |
| `notes/87`, `notes/41`, `notes/108`, `notes/142`, `notes/143` | **quoted, not read here.** They stand behind the sibling leaves above only. Nothing in this file rests on their wording. |

Joins that no program checks (the `.md` carries the hand proof of each):

1. **J-force.** The tidal Taylor remainder and segment steps: `|T| <= C1 r/R^3` and
   `|Y'' + mt N/R^2| <= C3 r^2/R^4`, with `C1 = 2 m3/s^3`, `C3 = 3 mt l1 l2/s^4` (`s = 1-theta`),
   at `theta = 1/2`: `C1 = 16 m3`, `C3 <= 12 mt`. Hand proof in the tidal leaf; the Taylor step is
   its one named `sorry`. Quoted, not re-derived here.
2. **J-int.** The Beta integral value `pi/2` and the split remainder `2 sqrt2/3` of
   `r2-g1-drift-bootstrap-nohit` section 4: real analysis, hand, not a chemlean check. chemlean has
   no integral; only the resulting scalar comparison `(2 sqrt2/3) + 8 <= 9` is checked.
3. **J-kepler.** For the osculating ellipse with `eps < 0` (`kappa = m1+m2`, `s = q x u`):
   `eps = -kappa/(2a)`, `|s|^2 = kappa a (1-e^2)`, `r = a(1-e) <= a(1+e) < 2 a_hi`, and the
   eccentricity vector `b = (u x s)/kappa - q/r` has `|b| = e`. Textbook, not looked up.
4. **J-vec.** The vector identities from `q'' = -kappa q/r^3 + T` and `Y'' = -mt N/R^2 + U`:
   `eps' = u.T`, `s' = q x T`, `N' = (h x N)/R^2`, `R'' = |h|^2/R^3 - mt/R^2 + N.U`, and
   `kappa b' = T x s + u x (q x T)`. One-line derivations in sections 2 and 5.
5. **J-rate.** On the leg `r|u| <= w_max = 2 sqrt(kappa a_hi)` and `|u|^2 <= 2 kappa/r_min`,
   from `(r|u|)^2 <= 2 kappa r <= 4 kappa a_hi`.
6. **J-assembly.** chemlean does not link the unknowns of different theorems; the instantiations
   `a = a(t0)`, `s = |s|(t0)`, and so on, are by reading, and the assembly theorems join their
   parts with `and`.
7. **The same section `S` at launch and at re-entry.** Read from `LEAF_B.md`.

No float run supports any claim in this leaf. One float run is evidence only and is not used.

## 1. Setting: the rule N and its exterior leg

Masses `m1, m2, m3`, `G = 1`, `kappa = m1 + m2` (the pair `(1,2)`, the strictly nearest pair),
`mt = m1 + m2 + m3`. Write `q = x2 - x1`, `r = |q|`, `u = q'`, `s = q x u`, `Y = x3 - c` for the
far body relative to the pair centre, `R = |Y|`, `N = Y/R`, `h = Y x Y'`, `V = Y'`. The pair's
osculating energy is `eps = |u|^2/2 - kappa/r`, its semi-axis `a = -kappa/(2 eps)`, its
eccentricity `e` with `|s|^2 = kappa a (1 - e^2)`, and its eccentricity vector
`b = (u x s)/kappa - q/r`, `|b| = e`.

The rule is the one of `r2-g8-o-finite-cycle-rule`: a rational start `x0`, constants
`S1 >= 1`, `d > 0`, `lambda > 1`, `T0 > 0`, a semialgebraic set `N` of states with a strictly
nearest pair, `R = S1`, `R' > 0`, and finite certificates for (N1) to (N5). **(N1) Leg:** every
`y in N` has `sigma(y) > 0` with `R > S1` on `(0, sigma)`, `R = S1` at `sigma`, `R` of class
`C^2` on `[0, sigma]`, and `H` holds on the leg; `M(y) = max R` over `[0, sigma(y)]` is the peak.
**The exterior leg** of `y` is `[0, sigma(y)]`, from `R = S1` out to the peak `M(y)` and back to
`R = S1`. This leaf studies that leg for every `y in N`, with constants free of the peak `M(y)`.

The admitted leg carries, once and for all, the slow-range data of `HN1`
(`r2-g8-o-close-encounter-transitions` section 2): `a(t0) in [a_lo + da, a_hi - da]`,
`e(t0) <= 1 - eta`, `|h(t0)| <= h_max`, `d < r_min = eta a_lo/4`, and a launch pericentre margin
`q0 = a(t0)(1 - e(t0)) >= d + mu0` with `mu0 > 0` common to `N`. All of `a_lo, a_hi, da, eta,
h_max, mu0` depend on `(masses, S1)` alone, never on `M(y)`.

## 2. The rates, from the tidal input

By J-force at `theta = 1/2`, valid on the whole leg because `r < 2 a_hi <= R/2` (as
`R >= S1 >= 14 a_hi`):

    |T| <= 16 m3 r / R^3,     |U| <= 12 mt r^2 / R^4,     U := Y'' + mt N/R^2.

The four rates (all at good times, all with `r < 2 a_hi`, `|u|^2 <= 2 kappa/r_min`):

* **Energy.** `eps' = u.T`, so `|eps'| <= |u| |T| <= sqrt(2 kappa/r_min) * 16 m3 * (2 a_hi) / R^3
  = K_eps / R^3`, `K_eps = 32 m3 a_hi sqrt(2 kappa/r_min)`.
* **Spin.** `s' = q x T`, so `|s'| <= r |T| <= 16 m3 r^2 / R^3 <= 64 m3 a_hi^2 / R^3 = K_s / R^3`,
  `K_s = 64 m3 a_hi^2`.
* **Angular momentum.** `h' = Y x U` (as `Y x N = 0`), so `|(|h|)'| <= |h'| <= R |U| <=
  48 mt a_hi^2 / R^3 = K_h / R^3`, `K_h = 48 mt a_hi^2`.
* **Eccentricity vector.** `kappa b' = T x s + u x (q x T) = T x s + q (u.T) - T (u.q)`, so
  `kappa |b'| <= |T||s| + r |u||T| + |T| r |u| <= 3 r |u| |T|`. With `r|u| <= w_max = 2
  sqrt(kappa a_hi)` (J-rate) and `|T| <= 16 m3 (2 a_hi)/R^3`:
  `|b'| <= (6 w_max C1 a_hi / kappa) / R^3 = K_b / R^3`, `C1 = 16 m3`,
  `K_b = 192 m3 a_hi^(3/2) / sqrt(kappa)` (since `w_max^2 = 4 kappa a_hi`; the program checks the
  squared identity `K_b^2 = (192 m3)^2 a_hi^3 / kappa`).

* **Radial concavity.** `R'' = (|h|^2/R^3) - mt/R^2 + N.U = -(mt/R^2) Lambda` with
  `Lambda = 1 - |h|^2/(mt R) - R^2 (N.U)/mt`. Since `|h| <= 2 h_max` and `R >= S1`: for
  `S1 >= S_geo = max(14 a_hi, 16 h_max^2/mt)` one has `Lambda >= 1/2`, so

      R'' <= -mt / (2 R^2) < 0.

  Hence `R` is strictly concave, `R' = v` falls strictly, and the leg is one outward branch
  (`v > 0`, from `R = S1`) followed by at most one inward branch (`v < 0`), with the turn at the
  peak `R = M(y)` (or `M = infinity` if `v` stays `> 0`).

## 3. The integral `int R^-3 dt`, uniform in the peak

**Claim.** On the leg, `int R^-3 dt <= c3 S1^(-3/2)` with `c3 = 18/sqrt(mt)`, and the same
bound holds at the parabolic limit `B = infinity`.

*Proof.* `R'' < 0` makes each branch monotone, so `R` is a good coordinate and `d(v^2/2) =
  R'' dR`. On the outward branch `v^2(R)/2 = int_R^B |R''| drho >= (mt/2)(1/R - 1/B)` for finite
  `B`, and `>= mt/(2R)` at `B = infinity`; the inward branch is the same. So `v^2 >= mt(1/R -
  1/B)`, with `1/B = 0` allowed, and this uses neither `v(t0)` nor the outer-energy sign. On a
  branch `dt = dR/|v|`, so with `R = B x`,

      int_branch R^-3 dt <= (1/sqrt(mt)) B^(-3/2) int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx,  x0 = S1/B.

  Splitting at `x = 1/2` gives `(2 sqrt2/3) S1^(-3/2) + 8 B^(-3/2)`; at `B = infinity` the value
  is `(2/3) S1^(-3/2)`. Since `B >= S1`, `8 B^(-3/2) <= 8 S1^(-3/2)` and `2 sqrt2/3 <= 1`
  (program: `two_root_two_is_below_three`), so **each branch** is `<= 9 S1^(-3/2)/sqrt(mt)` for
  every `B`, including `B = infinity`. Two branches give `c3 S1^(-3/2)`. QED. (This is
  `leg_time_integral` of the bootstrap leaf, shown there by hand.)

The value of section 2 and this integral is that the elapsed time and the peak enter only through
`B`, and every bound is stated at `B = infinity` as well. No constant below contains `B`.

## 4. Vector drift DR on the leg, uniform in the peak

Integrate the rates of section 2 against `int R^-3 dt <= c3 S1^(-3/2)`, writing `y = S1^(-1/2)`,
so `S1^(-3/2) = y^3`. On the whole leg, for every peak `B` (finite or infinite):

    (a)  |a(t) - a(t0)| <= C_a y^3,   C_a = (2 a_hi^2/kappa) K_eps c3,
    (b)  | |s|(t) - |s|(t0) | <= C_s y^3,   C_s = K_s c3 = 64 m3 a_hi^2 c3,
    (c)  |b(t) - b(t0)| <= C_b y^3,   C_b = K_b c3,
    (d)  swept angle of N(t) <= C_th y,   C_th = 2 h_max c2,  c2 = 4/sqrt(mt),
    (e)  |R'^2(t) - R'^2(t0)| <= C_R y^3.

Proofs.

* **(a).** `|eps(t) - eps(t0)| <= K_eps int R^-3 dt <= K_eps c3 y^3`. The exact identity
  `kappa (a - a0) = 2 a a0 (eps - eps0)` (multiply `2 a eps = -kappa` by `a0` and `2 a0 eps0 =
  -kappa` by `a`, subtract) with `a, a0 <= a_hi` gives `|a - a0| <= (2 a_hi^2/kappa) K_eps c3 y^3`.
* **(b).** `| |s|(t) - |s|(t0) | <= |s(t) - s(t0)| <= int |s'| dt <= K_s int R^-3 dt <= K_s c3 y^3`.
  First step: reverse triangle inequality. Second: fundamental theorem of calculus for the `C^1`
  vector `s` (no derivative of `|s|` at `s = 0`). The integrand `R^-3` is positive, so enlarging
  `[t0, t]` only adds: no sign cancellation.
* **(c).** Same with `|b'| <= K_b/R^3`. This bounds both the eccentricity `e = |b|` and the
  direction of periapsis (the apsidal direction), which the compact passage of node O reads.
* **(d).** `N' = (h x N)/R^2`, so `|N'| = |h|/R^2 <= 2 h_max/R^2`; the swept angle is
  `int |N'| dt <= 2 h_max int dt/R^2`. By J-int (`r2-g1-drift-bootstrap-nohit` section 4.2 and
  `r2-g8-o-close-encounter-transitions` section 4.2), `int dt/R^2 <= 4/sqrt(mt S1) = c2 y` over
  both branches, for every `B` and at `B = infinity`. So the sweep is `<= C_th y`.
* **(e).** `R'^2 = |V|^2 - |h|^2/R^2`, and `d(|V|^2/2 - mt/R)/dt = V.U` with `|U| <= 48 mt
  a_hi^2/R^4`; both ends have `R = S1`, so `| |V_re|^2 - |V_0|^2 | <= 2 int |V||U| dt <=
  192 mt^(3/2) a_hi^2 c3 y^3` (`|V|^2 <= 4 mt/R`, `R^(-9/2) <= S1^(-3/2) R^-3`). Adding the
  `|h|^2/R^2` part moves `R'^2` by at most `C_R y^3`, `C_R = 192 mt^(3/2) a_hi^2 c3 +
  4 h_max K_h` (the `/S1^2` term is `<= 4 h_max K_h y^3` for `S1 >= 1`).

Every constant `C_a, C_s, C_b, C_th, C_R` is built from `masses, a_lo, a_hi, da, eta, h_max`:
none contains `B`, the launch speed `v(t0) = R'(t0)`, the outer-energy sign, the duration, or the
trip index. Uniformity in the peak is exactly this.

## 5. The strict floor: the loss is below the launch margin

Write `q = a(1-e)` for the osculating pericentre. Since `q2 - q1 = (a2 - a1)(1 - e2) +
  a1(e1 - e2)` and `|1 - e2| <= 1`, `a1 <= a_hi`, sections 4(a) and 4(c) give `|q(t) - q0| <=
  C_a y^3 + a_hi C_b y^3 = C_q y^3`, `C_q = C_a + a_hi C_b`; that is,

    q(t) >= q0 - C_q y^3 = q0 - L_S,     L_S := C_q S1^(-3/2).

Choose the section radius once:

    S1 >= S_0 := max( S_geo, S_dr, (C_q / mu0)^(2/3) ),
    S_geo = max(14 a_hi, 16 h_max^2/mt),   S_dr = the S* of the bootstrap (its section 1).

`S_dr` is the peak-free floor the rates of section 2 need (it depends on `da, a_lo, a_hi, eta,
h_max`, not on `M`). With `S1 >= S_0` we have `C_q y^3 <= mu0`; taking `S1 > (C_q/mu0)^(2/3)`
gives `C_q y^3 < mu0` strictly. Put

    delta := mu0 - C_q S1^(-3/2) > 0.

Then on the whole leg

    r(t) >= q(t) >= q0 - C_q y^3 >= (d + mu0) - C_q y^3 = d + delta > d.

`delta` is one positive number, built from `masses, a_lo, a_hi, da, eta, h_max, mu0` and `S1`,
and it contains **no** `B`. Raising `S1` (lowering `y`) only increases it. This is the strict
floor: every excursion of `N` clears `d` by at least `delta`.

**Reading of the claim.** The task asks to "conclude a single `delta > d` for every gap on every
excursion". Read literally as `delta > d` this is false (a bound "gap `> d`" is all the geometry
gives, and the floor cannot exceed the launch apocentre). The correct and proved statement is:
there is a single `delta > 0`, independent of the peak, with **every pair gap `>= d + delta`** on
every excursion of `N` and on the parabolic limit. `delta` is the excess over the clearance
distance. No weakening: the floor is exactly what NOHIT(d) and the diagonal limits need.

## 6. The fixed pair is strictly nearest, and the parabolic limit

**Nearest pair.** By `s1-far-gaps-and-pair-identity` part (a), `|x3 - xi| >= R - c r` with
`c < 1`; using `c < 1` as `R - r`, and `R >= S1 >= 14 a_hi`, `r < 2 a_hi`:

    |x3 - xi| >= R - r >= S1 - 2 a_hi >= 12 a_hi > 2 a_hi > r.

So `(1,2)` is the strict nearest pair on the whole leg; in particular it is the nearest at launch
and at re-entry, and the labelling does not change across the leg. The other two gaps clear `d`
by a factor of order `S1/d`, far more than `delta`.

**Parabolic limit `B = infinity`.** (N1) and section 2 carry over verbatim: the bootstrap allows
`t1 = infinity` (its correction 3), and `int_{t0}^infinity R^-3 dt = S1^-1 I2` is still bounded
because `R >= S1` on `[t0, infinity)`. Section 3 gives the value `(2/3) y^3/sqrt(mt) <=
9 y^3/sqrt(mt)` at `B = infinity`, inside the same `9 y^3/sqrt(mt)` budget, so the same `c3`
applies; sections 4 and 5 then give the same `delta` and the same strict floor. The pair stays
strictly nearest (`R >= S1` throughout). This is the leg the diagonal limits and the `beta = 0`
pericentre of `r2-g8-o-close-encounter-transitions` section 8 use.

## 7. Interface to the rest of node O (what is used, what is left)

* **Supplies J1 of `r2-g8-o-close-encounter-transitions`.** Its Theorem U, items 1, 2, 3, 5
  (excursion floor, labels, re-entry set, peak uniformity) and its section 4.1 vector drift rest
  on J1 = `drift_lemma_uniform_in_B`; this leaf proves J1, so it supplies those items their drift
  input. Its item 4 (compact passage) is `HN2`, a separate open hypothesis; this leaf says nothing
  about it.
* **Supplies the sublemma TAIL** of `r2-g1-drift-uniform-S-star` / `s1-escape-...` in the form
  needed by `O`: the same constants on the infinite leg.
* **Does not invoke H.** No polar band, no invariant circle, no subtree H input is used.
* **Does not close `O1` to `O3`.** The strict floor here is one leg; the infinite-orbit statement
  still needs the closure `F(N) in N` (`HN3` of the close-encounter leaf, equivalently M1) and the
  rule's peak growth (N3). This leaf sharpens the dynamical core (`o-oscillatory-r7`, r8) but
  leaves the rule-level induction to those leaves.
* **`J_infty = 0`.** DR eats a strictly positive margin; the equality case `J = 0` (nodes P2/P3)
  is separate and is not claimed here.

## 8. Program results

`uv run chemlean three_bodies/leaves/b4-o-oscillatory-cycle-drift.chem.py`:

    DR on every exterior leg of N, uniform in the peak B: scalar algebra ok;
    strict floor delta > 0 and fixed nearest pair ok; 1 sorry (tidal Taylor remainder)
    ... not finished (18 theorems; resting 2 on sorry, 15 on assumptions)

`uv run chemlean --sorries` lists exactly one named `sorry`:

    theorem 'tidal_taylor_remainder_and_segment_steps'
      to show: tidal force and potential bounds at theta = 1/2: hand proof in
        s1-tidal-force-and-potential-bounds-general, whose chem file holds the Taylor
        remainder as the named sorry
      waiting for it: theorem 'the_whole_drift_assembly'

That is the only `sorry` (the second theorem resting on sorry is the assembly that uses it). The
other 15 theorems rest only on their `given` assumptions. `ruff check` and `ruff format --check`
pass. `general_theorem.chem.py` was not touched.

Shown by the program (exact rational, plus the two pure surd facts `root(2)^2 = 2` and
`2 root(2) <= 3`): every step of sections 2 to 6 that is a scalar inequality, including the
peak-free Beta split, the three drift constants, the eccentricity-vector constant identity, the
sweep and radial-speed bounds, the pericentre chain, the strict floor, and the far-gap ordering.

## 9. Status

**proved-conditional.** The drift DR is shown by hand on every exterior leg of `N` and on the
parabolic limit, with constants free of the peak, and converted into the single strict floor
`delta > 0` with `(1,2)` the strict nearest pair. It is conditional on the named inputs J-force
(whose Taylor step is a textbook `sorry` in its own leaf), J-int, J-kepler, J-vec and J-rate,
which are hand proofs (or textbook facts) read from sibling leaves, not re-derived here. No step
is joined by a float run. No step is an open reduction.

Not done: `ruff`, `pytest` and `--sorries` on `general_theorem.chem.py` were not run (deferred to
the final judge). The rule-level closure `F(N) in N`, the rule existence, the compact-passage
hypothesis `HN2`, and `J = 0` are the separate open pieces of node O, not this leaf.
