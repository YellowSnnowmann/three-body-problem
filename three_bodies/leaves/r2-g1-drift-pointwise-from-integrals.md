# r2-g1-drift-pointwise-from-integrals

Serves node `g1-drift` (S1). Kind: computation.

**Status: proved-conditional.** DR is derived in full from three inputs that are quoted from
the spin leaf, not shown here: H1/H2 (the tide bounds), Lemma I (the outer integral) and
Theorem A (the energy drift). All scalar steps after them are checked in
`r2-g1-drift-pointwise-from-integrals.totum.py`. `--sorries` lists exactly those three.
No averaging is used. The statement is true as given, with the small corrections in section 5.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-escape-and-return-endpoint-hypotheses.md` s.1, s.3, s.6 item 2 | read in full |
| `s1-spin-and-energy-drift-whole-excursion.md` s.1 to s.4 (H1 to H3, Lemma I, Theorems A, B) | read in full |
| `s1-spin-and-energy-drift-whole-excursion.totum.py` (scalar theorems for I2, I3, Theorem A) | read; run, 9 theorems, 2 sorries (not the ones used here) |
| `notes/87-b-grazing.md` s.2 (source of H1, H2: `|s'| <= 48/R^3`, `|eps'| <= 240/R^3`, tidal potential) | **quoted, not re-read**. Everything rests on it through the spin leaf. |
| `LEAF_B.md` | read |

Joins that no program checks:

1. **H1, H2** hold on `[t0, t]` (named sorry `tide_bounds_H1_H2`). They need `R >= S` and the
   element bounds; the spin leaf closes those by a first-failure argument (its s.3). I
   re-read that argument and take it as given.
2. **Lemma I**: `I2 := int dt/R^2 <= 3.3 S^(-1/2)` on every excursion (named sorry
   `outer_integral_I2`). Its proof is in the spin leaf s.2. Its scalar steps are checked
   there. I re-read it. The case split (no turn, turn and return, read before return) is complete.
3. **Theorem A**: `|eps(t) - eps(t0)| <= 270 S^-3` (named sorry `energy_drift_A`). Hand proof
   in the spin leaf s.4, via the tidal potential H2. Not re-derived.
4. **Vectors to magnitudes** (section 2). Triangle inequality and the fundamental theorem of
   calculus for the `C^1` vector `s(t)`. Hand.
5. **Kepler**: `eps = -kappa/(2a)` for the osculating ellipse, and `s^2 = kappa a (1 - e^2)`.
   Textbook, not looked up.
6. **Units.** The constants 48, 240, 3.3, 270 belong to the normalised range of the spin leaf:
   `a0 = 1`, `kappa >= 1/4`, `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S >= 10^12`. For other ranges
   the numbers change and the shape does not. This is the same reading the spin leaf makes.
7. The chem file joins its parts with `and`. The instantiation of its unknowns
   (`e = eps(t)`, `e0 = eps(t0)`, `a = a(t)`, `a0 = a(t0)`, `y = S^(-1/2)`) is by reading.

## 1. Statement (DR, pointwise)

Setting of the S1 leaf: the pair is the nearest pair on `[t0, t1]`, `R(t0) = S` with `R' >= 0`,
`R >= S` on `[t0, t1]`. The end `t1` is the first return to `S`, or `t1 = infinity` (no return,
including the hyperbolic case). Assume H1, H2 on the interval. Let `delta_eps = 270 S^-3`,
`c = 3.3`.

**DR.** For **every** `t` in `[t0, t1]` (a sup bound over the whole interval, not an endpoint bound):

* (a) `|eps(t) - eps(t0)| <= 270 S^-3`.
* (b) If `a(t0) <= a_hi` and `a(t) <= a_hi`: `|a(t) - a(t0)| <= da := 2 a_hi^2 * 270 S^-3 / kappa = 540 a_hi^2 S^-3 / kappa`.
* (c) `| |s|(t) - |s|(t0) | <= ds := 48 c S^(-3/2) = 158.4 S^(-3/2)`, and `ds <= 160 S^(-3/2)`.

Exponents: `gamma_a = 3`, `gamma_s = 3/2`. The constants do not contain the turn radius
`B`, the launch speed `v0`, the outer energy or the elapsed time. They contain only `kappa`
and `a_hi`. This is the uniformity in `B` that the S1 leaf asked for in its section 6, item 4.

## 2. Proof of (c): from `|s'| <= 48/R^3` to a pointwise bound

Fix `t` in `[t0, t1]`. The vector `s = q x u` is `C^1` while the inner pair does not collide
(NOHIT on the excursion; the leaf reads DR under NOHIT). Then

    | |s|(t) - |s|(t0) |  <=  |s(t) - s(t0)|  <=  int_{t0}^{t} |s'| dt'  <=  48 int_{t0}^{t} R^-3 dt'  <=  48 I3.

First step: reverse triangle inequality. It needs no derivative of `|s|`, so the point
`s = 0` is not a problem. Second step: the fundamental theorem of calculus for the vector.
Third step: H1. Last step: the integrand `R^-3` is **positive**, so enlarging `[t0, t]` to
`[t0, t1]` only adds, and `int |s'|` is bounded by the integral of the **absolute value**
bound. No sign cancellation is used. This is the point the task asked to recheck: the
quantity bounded in the spin leaf is `I_k = int dt/R^k`, a positive integrand. The signed
`G(t) = int (N.i)(N.j) dt/R^3` appears only in Theorem B, where `|G| <= I3/2`. It is not needed here.

**The integral.** `R >= S` gives `R^-3 <= S^-1 R^-2` pointwise, so `I3 <= S^-1 I2 = y^2 I2`
(`y = S^(-1/2)`). Lemma I gives `I2 <= 3.3 y`. So `I3 <= 3.3 y^3 = 3.3 S^(-3/2)`
(theorem `spin_integral_from_I2`). Hence

    ds = 48 * 3.3 S^(-3/2) = 158.4 S^(-3/2) <= 160 S^(-3/2).

Lemma I holds for every `v0 >= 0`, every outer energy, bound or not (spin leaf s.2: `R` is
strictly concave, `W = v0 - v(t) <= 3.2 y` in all three cases, and `dt/R^2 = dw/Lambda`).
`I2` is a time integral of a positive function and its bound is independent of how long the
orbit stays out. At a time `t` before the return, `W(t) <= W(T)` since `w` increases, so the
bound is pointwise in `t`.

## 3. Proof of (a) and (b): from `eps` to `a`

(a) is Theorem A. It does not follow from integrating `|eps'| <= 240/R^3`: that gives only
`240 * 3.3 S^(-3/2) = 792 S^(-3/2)`, exponent 3/2. The exponent 3 comes from writing
`eps' = u . grad_q Psi*`, so that `eps - Psi*` has the derivative `-grad_Y Psi* . V`, which
is `O(R^-4)` with the radial part integrated exactly as `dR` (spin leaf s.4, constants
`64 + 200 + 5*3.3...` checked in `energy_drift_constant`). So:

* **With Theorem A:** `gamma_a = 3`, `delta_eps = 270 S^-3`.
* **Without it** (crude only, from H1 and Lemma I): `delta_eps = 792 S^(-3/2)`, `gamma_a = 3/2`.
  This is enough for the margin argument below, since the spin term is `S^(-3/2)` anyway.

**Exact identity** (theorem `axis_difference_identity`). With `eps = -kappa/(2a)` and
`eps0 = -kappa/(2 a0)`:

    kappa (a - a0) = 2 a a0 (eps - eps0).

(Multiply `2 a eps = -kappa` by `a0`, `2 a0 eps0 = -kappa` by `a`, and subtract.)

**Bound** (theorem `axis_drift_bound`). If `a, a0 <= a_hi` then `a a0 <= a_hi^2`, so

    |a - a0| <= 2 a_hi^2 |eps - eps0| / kappa <= 2 a_hi^2 * 270 S^-3 / kappa.

This is `da` of the task. The factor `kappa` cancels later (section 4).

**Why `a(t) <= a_hi` is not circular.** The bound (b) assumes `a(t) <= a_hi`. In the S1
hand-over this is part of the shrunk interval `a_lo + da <= a(t0) <= a_hi - da`, but then
`a(t)` is used to prove it. Remove the circle (theorem `axis_stays_negative_energy`): if
`4 a(t0) * delta_eps <= kappa`, then `eps(t) <= eps0 + delta_eps <= -kappa/(4 a0) < 0`, so the
orbit stays bound, `a(t)` exists, and `a(t) <= 2 a(t0)`. Then (b) holds with `a_hi := 2 a(t0)`,
that is `da <= 4 a(t0)^2 delta_eps / kappa`: a factor of 2 worse, no extra assumption. The
condition `4 a0 delta_eps <= kappa` is `S^3 >= 1080 a0 / kappa`, true for `S >= 10^12`.

## 4. The loss

With `s_max` an upper bound for `|s|` on the excursion (`s^2 = kappa a (1 - e^2) <= kappa a_hi`,
so `s_max = sqrt(kappa a_hi)` works), `a_lo <= a(t)` and `d <= a_lo`:

    Loss(S) = 2 s_max ds + kappa d^2 da / a_lo^2.

Insert the constants (theorem `loss_explicit`, with `kappa da = 540 a_hi^2 S^-3`
and `d^2/a_lo^2 <= 1`):

    Loss(S)  <=  320 s_max S^(-3/2)  +  540 a_hi^2 S^-3.

So `Loss(S) = O(S^(-3/2))`, and the spin term dominates. Once `a_hi^2 S^(-3/2) <= 1/540`:

    Loss(S) <= (320 s_max + 1) S^(-3/2).

With `s_max = sqrt(kappa a_hi)`, this is `(320 sqrt(kappa a_hi) + 1) S^(-3/2)`. The axis term
is third order in `1/S^(1/2)` smaller and contributes only the "+1". The constants depend
on `kappa, a_hi` only: **independent of `B`**, as asked.

This gives the exponent `gamma = 3/2` for the S1 hand-over, not the `5/2` the earlier task
text hoped for. `5/2` would need the averaging of Theorem B on the **signed** change of `|s|`,
which is a different (and conditional) statement. The hand-over needs only `Loss < j_l`,
and any `gamma > 0` does that.

## 5. Corrections to the statement as given

1. The `270 S^-3` is Theorem A, not the integral of `|eps'| <= 240/R^3` (the latter gives
   `792 S^(-3/2)`). With the crude bound `gamma_a` would be `3/2`, not 3. Both are correct and
   both give `Loss = O(S^(-3/2))`.
2. `ds = 48 c S^(-3/2)` with `c = 3.3` gives 158.4, written `<= 160`. This agrees with
   the spin leaf (`|s - s0| <= 48 I3 <= 160 S^(-3/2)`).
3. `da` requires `a(t) <= a_hi`, not only `a(t0) <= a_hi`. It is supplied with a factor 2
   (section 3), or by the shrunk interval of the hand-over.
4. The `5/2` exponent is not obtained (section 4). It was a goal, not a requirement.

## 6. What is shown and what is left

Shown (chem file, assumptions only): the exact identity for `a - a0`; the `da` bound; the
no-circle lemma `a <= 2 a0`; `I3 <= 3.3 y^3` and `48 I3 <= 160 y^3`; the constants `540`
and `Loss <= (320 s_max + 1) S^(-3/2)`. The pointwise and sup-over-`[t0,t1]` form follows by
section 2, with no averaging.

Left, as sublemmas (all quoted from the spin leaf, not shown here):

* **H1/H2** (note 87 s.2, not re-read by me) and the element bootstrap, for the exact
  constants 48 and 240. `sorry` `tide_bounds_H1_H2`.
* **Lemma I** for `I2 <= 3.3 y`. `sorry` `outer_integral_I2`. Hand proof read, scalar steps checked in the spin leaf.
* **Theorem A** for `270 S^-3`. `sorry` `energy_drift_A`. Needed only for `gamma_a = 3`.
* **Other ranges** (`kappa < 1/4`, `e0` near 0 or 1, large `|h0|`): modified constants.

Net: `drift_over_excursion` of the S1 leaf is **reduced** to these three quoted inputs.
It is not a new open problem. Nothing in it needs the inner phase to average out.

## Files

* `three_bodies/leaves/r2-g1-drift-pointwise-from-integrals.totum.py`. Runs: 10 theorems, 4 resting
  on sorry (the 3 named and the combined `drift_pointwise`), 7 on assumptions.
