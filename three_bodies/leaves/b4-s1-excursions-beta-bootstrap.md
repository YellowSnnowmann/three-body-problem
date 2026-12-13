# b4-s1-excursions-beta-bootstrap: the Beta-type integral bound of the one-excursion bootstrap

Node S1 of `LEAF_B.md` (group `s1-excursions`, residual `s1-excursions-r21`).
Kind: textbook. Status: **proved** (complete elementary proof; two read-only
calculus joins named below, so not strictly closed).

Claim, exactly as in the group text:

> For `0 < x0 <= 1`,
> `int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx <= 9 x0^(-3/2)`.

This discharges the named `sorry` `leg_time_integral` of
[`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md), sec 4 step 3. The
proof is the split at `x = 1/2` with rational majorants; every scalar inequality is an
exact rational fact, checked in `b4-s1-excursions-beta-bootstrap.chem.py`. No float
extremum is used. The float supremum `2 sqrt2 / 3 ~ 0.9428` reported in the bootstrap
leaf is evidence only and is not used.

## 1. Notation and the two elementary facts used

Write
`F(x0) = int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx`, on `0 < x0 <= 1`.

The integrand `x^(-5/2)(1-x)^(-1/2)` is positive and continuous on `(0,1)`, so `F(x0)`
is finite for `x0 > 0`.

**J1 (FTC, elementary calculus; read-only).** For a power,
`d/dx ( -(2/3) x^(-3/2) ) = x^(-5/2)`, and `d/dx ( -2 (1-x)^(1/2) ) = (1-x)^(-1/2)`.
Hence, by the fundamental theorem of calculus, for `0 < a < b < 1`,
`int_a^b x^(-5/2) dx = (2/3)(a^(-3/2) - b^(-3/2))` and
`int_a^b (1-x)^(-1/2) dx = 2(1-a)^(1/2) - 2(1-b)^(1/2)`.

**J2 (monotone integral; read-only).** If `0 <= f <= g` on `[a,b]`, then
`int_a^b f <= int_a^b g`.

Both are standard; nothing here rests on an unread source. They are named joins because
chemlean has no integrals and does not check them (section 5).

## 2. Proof of the bound

### Case A: `0 < x0 <= 1/2`

Split at `1/2`: `F = T1 + T2` with `T1 = int_{x0}^{1/2}`, `T2 = int_{1/2}^{1}`.

*On `[x0, 1/2]`.* Here `0 < x <= 1/2`, so `1 - x >= 1/2` and therefore
`(1-x)^(-1/2) <= (1/2)^(-1/2) = sqrt 2`. By J2,
`T1 <= sqrt 2 * int_{x0}^{1/2} x^(-5/2) dx`. By J1 this is
`sqrt 2 * (2/3)(x0^(-3/2) - (1/2)^(-3/2))`.
Since `(1/2)^(-3/2) = 2^(3/2) = 2 sqrt 2`, and
`(2 sqrt 2 / 3) * (2 sqrt 2) = (2/3) * 4 = 8/3`, we get

    T1 <= (2 sqrt 2 / 3) x0^(-3/2) - 8/3.

*On `[1/2, 1]`.* Here `x >= 1/2`, so `x^(-5/2) <= (1/2)^(-5/2) = 2^(5/2)`. By J2,
`T2 <= 2^(5/2) * int_{1/2}^{1} (1-x)^(-1/2) dx`. By J1 this is
`2^(5/2) * ( 2(1-1/2)^(1/2) - 0 ) = 2^(5/2) * 2/sqrt 2 = 2^(5/2) * sqrt 2 = 2^3 = 8`.

Adding, `F <= (2 sqrt 2 / 3) x0^(-3/2) - 8/3 + 8 = (2 sqrt 2 / 3) x0^(-3/2) + 16/3`.

Put `z = x0^(-3/2)`. Since `0 < x0 <= 1`, `z >= 1`. Let `c = 2 sqrt 2 / 3`. Then
`F <= c z + 16/3`. The two rational majorants are:

* `c <= 1`, because `c > 0`, `c <= 1` iff `c^2 = 8/9 <= 1` iff `8 <= 9`;
* `16/3 <= 8`, because `16 <= 24`.

With `z >= 1`, `16/3 <= 8 <= 8 z`, so

    F <= 1 * z + 8 z = 9 z = 9 x0^(-3/2).

### Case B: `1/2 < x0 <= 1`

On the whole interval `[x0, 1]`, `x >= x0`, so `x^(-5/2) <= x0^(-5/2)`. By J2,
`F <= x0^(-5/2) * int_{x0}^{1} (1-x)^(-1/2) dx`. By J1 this is
`x0^(-5/2) * 2(1-x0)^(1/2)`.

Now `x0 > 1/2` gives `1 - x0 < 1/2`, so `2(1-x0)^(1/2) < 2/sqrt 2 = sqrt 2`; and
`x0^(-5/2) = x0^(-3/2) * x0^(-1) = z * x0^(-1) < 2 z` (since `x0 > 1/2`). Hence

    F < 2 z * sqrt 2 = 2 sqrt 2 * z <= 9 z,

the last step because `2 sqrt 2 <= 3` (iff `8 <= 9`) and `3 <= 9`. So `F <= 9 x0^(-3/2)`.

Both cases give the claim. The only irrational constant ever needing a check is
`2 sqrt 2` / `2 sqrt 2 / 3`, and each reduces to the single rational fact `8 <= 9`. QED.

## 3. Insertion into the first-failure bootstrap

This is where the bound is used; it makes the bootstrap of
[`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md) unconditional on the
integral step.

On a good interval the radial acceleration is bounded below in magnitude
(`r2-g1-drift-bootstrap-nohit`, sec 3): `R'' <= -mt / (2 R^2) < 0`, so `v = R'` is
strictly decreasing and there is at most one turn `B` (or `B = infinity`). On each
monotone leg, `v^2(R)/2 = int_R^B |R''| d rho >= (mt/2)(1/R - 1/B)`, i.e.
`v >= sqrt(mt (1/R - 1/B))`. Since `dt = dR / v` on the leg,

    int_leg R^(-3) dt <= (1/sqrt(mt)) int_S^B R^(-3) ( R B / (B - R) )^(1/2) dR
                       = (1/sqrt(mt)) B^(-3/2) int_{x0}^{1} x^(-5/2) (1-x)^(-1/2) dx,

with the substitution `R = B x`, so `x0 = S / B in (0, 1]`. By the bound of section 2
this is at most `(1/sqrt(mt)) B^(-3/2) * 9 x0^(-3/2)`. Since `x0 = S/B`, i.e.
`x0^(-3/2) = (B/S)^(3/2) = B^(3/2) S^(-3/2)`, the two powers of `B` cancel:

    int_leg R^(-3) dt <= 9 S^(-3/2) / sqrt(mt),      independent of B.

Two legs give `c3 S^(-3/2)` with `c3 = 18 / sqrt(mt)`.

With `delta := c3 S^(-3/2)`, the bootstrap drifts are: energy
`|eps - eps0| <= K_eps delta`, hence (by `axis_drift_from_energy_drift`)
`|a - a0| <= (2 a_hi^2 / kappa) K_eps delta =: delta_a`; spin
`| |s| - |s0| | <= K_s delta =: delta_s`. Choosing `S >= S*` so that
`delta_a <= min(da/2, a_lo/9)` and `delta_s <= sqrt(kappa a_lo eta)/20`, the closure
gives:

* the element box persists: `a in [a_lo + da/2, a_hi - da/2] subset [a_lo, a_hi]`
  (weak condition W1 holds strictly on `[t0, t1]`);
* the no-hit condition persists: `|s| >= (19/20)|s0|`, so
  `1 - e(t)^2 >= eta - eta^2/4`, giving `e(t) <= 1 - eta/2 < 1`; hence
  `r >= a(1-e) >= eta a_lo / 2 = 2 r_min > 0` (condition W2 holds strictly).

The first-failure argument (sec 5 of that leaf) then closes on all of `[t0, t1]`: the
good set is closed and open, so no failure occurs, and the bootstrap's conclusions hold
with no `sorry` on the integral. The proof of `9` (and therefore of `c3 = 18/sqrt(mt)`)
is the content of section 2 here; before this leaf it was the named `sorry`
`leg_time_integral`.

## 4. Sources, with read status

| Source | Status |
| --- | --- |
| [`r2-g1-drift-bootstrap-nohit`](r2-g1-drift-bootstrap-nohit.md) and its `.chem.py` | **read in full**. Sec 4 step 3 is the statement this leaf proves; sec 3 and 5 give the insertion context. |
| `LEAF_B.md` (node S1), `leaves/README.md`, `CONTINUE.md` | **read**. Provide the node, the status words, and the residual `s1-excursions-r21`. |
| `s1-tidal-force-and-potential-bounds-general` | **not read here.** The bootstrap's tidal theorem is its own join; this leaf does not use it. |
| `s1-far-gaps-and-pair-identity`, `s1-escape-and-return-endpoint-hypotheses`, `s2-hysteresis-dwell-time`, `s1-spin-and-energy-drift-whole-excursion` | **not read here.** Used by the parent, not by this leaf. |
| `notes/87`, `notes/89`, `notes/108` | **not read here.** Nothing here rests on them. |

The mathematics of sections 1 to 3 is elementary calculus and needs no source; the
only quoted number (`2 sqrt2 / 3`) is a float supremum, which is not used.

## 5. Joins no program checks

1. **J1** — the two antiderivatives and their evaluation (FTC for a power): elementary,
   stated in section 1. chemlean has no integrals, so this is a read-only join. It is
   the whole of the "analysis" content.
2. **J2** — monotonicity of the Riemann integral (`f <= g` on `[a,b]` implies
   `int f <= int g`): elementary, stated in section 1. Read-only join.
3. **J3** — the substitution `R = B x` and the algebraic cancellation of `B^(±3/2)` in
   the bootstrap leg integral (section 3). This is parent-leaf bookkeeping; it is exact
   algebra and only restated here.

No other step is left open. The scalar and rational content is checked by the program
(section 6); J1, J2 and J3 are the joins, and each is elementary.

## 6. Program and exact results

`b4-s1-excursions-beta-bootstrap.chem.py` checks, exactly and with no float:

* the rational cruxes `8 <= 9` and `16 <= 24`;
* the exact value `(turn(1/8) + turn(-1/8))^2 = 2` (so `sqrt 2` is exact) and
  `2 sqrt 2 <= 3`;
* `z = x0^(-3) >= 1` for `0 < x0 <= 1`;
* the two case closures: `c z + 16/3 <= 9 z` for `c <= 1`, `z >= 1` (case A) and
  `d z <= 9 z` for `d <= 3`, `z >= 0` (case B);
* the two-leg constant `2 * 9 = 18 = c3 * sqrt(mt)`, i.e. `c3 = 18/sqrt(mt)`.

Results of `uv run chemlean` and `uv run chemlean --sorries` on the program are stated
in the return value of this task; the program has **no `sorry`**.

## 7. What is shown, what is left

Shown: the integral bound `F(x0) <= 9 x0^(-3/2)` for all `0 < x0 <= 1`, by the split at
`1/2` and rational majorants, with every scalar inequality exact.

Left, as smaller statements (none needed for this bound):

1. **J1, J2** — the elementary FTC and integral-monotonicity steps. These are read-only
   joins, so this leaf is `proved` but not strictly closed.
2. The bootstrap's other joins (tidal force theorem, Kepler facts, ODE extension) are
   the concerns of `r2-g1-drift-bootstrap-nohit`, not of this leaf.
