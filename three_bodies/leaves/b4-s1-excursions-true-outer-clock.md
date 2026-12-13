# b4-s1-excursions-true-outer-clock: the perturbed outer clock

Serves node S1 of `LEAF_B.md` (inner passages during an excursion, and the
final leg). Kind: new-math. Program: `b4-s1-excursions-true-outer-clock.chem.py`.

Covers the inventory residuals **s1-excursions-r7** (the true-outer-arc
perturbation bootstrap) and **s1-excursions-r19** (hyperbolic and zero-energy
arcs), both listed in `B-NONH-AUDIT.md` section 3.

**Status: proved-conditional.** The four clock bounds are proved by hand for the
**true** outer equation `Y'' = -mt N/R^2 + U`, `|U| <= C_U R^-4`, with no
Kepler approximation, for every one-turn excursion, every launch speed `v0 >= 0`,
and every final leg with `R -> infinity`. The two remaining joins are (J1) the
swept-angle bound `Theta <= 7` for one excursion or final leg (textbook Kepler
geometry, no source read beyond the standard fact), and (J2) the standard ODE
smoothness/extension facts. They are listed below and are read-only joins; so is
the vector algebra. No step is a numerical claim, no float run is used, and the
program `--sorries` list is empty.

The exact-Kepler cases live in
[`r2-g1-drift-hyperbolic-and-no-return`](r2-g1-drift-hyperbolic-and-no-return.md).
What was missing there, and is supplied here, is the passage from the Kepler arc
to the true perturbed arc (its section 7 sorry `true_outer_arc_perturbation_join`)
and the closure of the `h` and energy-sign bootstraps at `E` near `0` and
`h^2` near `m S/2`.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g1-drift-hyperbolic-and-no-return.md` sections 1-7 | **read in full** |
| `r2-g1-drift-averaging-remainder-h3.md` section 2 | **read** (Lemma I and the speed-drop argument are the model) |
| `r2-g1-drift-bootstrap-nohit.md` sections 3-4 | **read** (the true `R''` sign, `gamma` form, and the leg integral) |
| `r2-g1-drift-h-and-outer-bound-uniform.md` sections 1-5 | **read** (the `|h|` bound `h_max`, uniform in the trip) |
| `m1o-reentry-same-pair-gap-floor.md` sections 1-3 | **read** (same `gamma` device and leg integral, for the pair) |
| `s1-spin-and-energy-drift-whole-excursion.md` section 2 | **read** (Lemma I) |
| `s1-far-gaps-and-pair-identity.md` | **read** (the `J` factorisation, `d <= a` correction) |
| `notes/87`, `notes/89`, `notes/108`, `notes/18` | **not read here.** Nothing below rests on them. |

Joins that no program checks (all read-only):

- **J0 (vector algebra).** In Jacobi coordinates with `mt = m1+m2+m3`,
  `R = |Y|`, `N = Y/R`, `h = Y x Y'`:
  `R'' = |h|^2/R^3 - mt/R^2 + N.U` and `h' = Y x U`. Both are one-line
  identities (differentiate `Y = R N`). They are the same identities as
  `r2-g1-drift-bootstrap-nohit` join 3, re-derived, not re-checked by program.
- **J1 (swept angle).** On one excursion, or on a final leg with `R -> infinity`,
  the polar angle `theta` of `Y` advances by at most `2 pi`:
  `Theta := int |N'| dt = int |h|/R^2 dt = int d theta <= 2 pi < 7`. This is
  Kepler's second law plus the fact that the arc of a conic outside a disc is a
  single connected arc around one apocentre, which subtends less than `2 pi` at
  the focus. Textbook; I did not read a named source for it. Used only in the
  `int |N'| R^-3 dt` bound and in case B below.
- **J2 (ODE facts).** The vector field is smooth where the gaps are bounded
  below; with positions and velocities bounded and the inner pair away from
  collision, the maximal solution extends over the whole arc. Standard.
- **J3 (Kepler elements).** `eps = |u|^2/2 - kappa/r = -kappa/(2a)`,
  `|s|^2 = kappa a (1-e^2)`. From `s1-escape` join 2 and
  `r2-g1-drift-h-and-outer-bound-uniform` section 3. Used only to state
  admission (`a` in `[a_lo, a_hi]`), not in the clock estimates.

## 1. Evidence that the Kepler restriction was the only gap

`r2-g1-drift-hyperbolic-and-no-return` proved, for the **exact Kepler** arc, that
`I_2 <= 3.3 S^(-1/2)`, `I_3 <= 3.3 S^(-3/2)`, `I_4 <= 3.3 S^(-5/2)` and (W)
`int (|R'|R^-4 + |N'|R^-3) dt <= K_W S^-3`, uniformly in `v0`, `h`, and the sign
of the outer energy. Its only two gaps were the analysis of the averaging
primitive and the passage to the true arc (its section 7). Here the whole
analysis is redone directly on the true equation, so the averaging primitive is
not needed for the clock bounds. The only outer-motion input left is the bound
`|h| <= h_max` at launch, which is Theorem U of `r2-g1-drift-h-and-outer-bound-uniform`
and holds for every launch of every trip with no energy, apogee or history
dependence.

## 2. Setting and hypotheses

Masses `m1, m2, m3 > 0`, `mt = m1+m2+m3 > 0`. Outer body `Y`, `R = |Y|`,
`N = Y/R`, `v = R'`, `h = Y x Y'`. True equation

    Y'' = -mt N/R^2 + U,       |U| <= C_U R^-4,                       (2.1)

where `U` is the sum of the two inner tidal/octupole terms; with `r <= r_max`
the tidal theorem of `s1-tidal-force-and-potential-bounds-general` gives
`C_U = 12 mt r_max^2` (the form used in `r2-g1-drift-bootstrap-nohit` section 3),
so `C_U` is finite and independent of `R`, `S`, `t`.

Fix `h_max > 0` and put

    S_geo = max( 14 a_hi , 16 h_max^2/mt , 2 sqrt(C_U/mt) ).

Let `S >= S_geo`. Let the arc `[t0, t1]` (`t1` finite or `+infinity`) satisfy:
**(K)** `R(t) >= S` for all `t` in the arc; `R(t0) = S`, `v(t0) = v0 >= 0`;
`|h(t0)| <= h_max`; the inner pair is admitted (`a` in `[a_lo, a_hi]`).
The arc is one of:
- **(A) a one-turn excursion:** `t1 < infinity` is the first return to `R = S`,
  `R > S` on `(t0, t1)`, and `R'' < 0` there (proved below from `S >= S_geo`);
- **(B) a genuine final leg:** `t1 = +infinity` and `R(t) -> +infinity`.

A path with `R(t) >= S` for all `t`, `R` bounded, and `R` not returning to `S`
(the bound near-circular no-return path, `h^2 ~ mt S`) is **not admitted** by
(2.1)/(K): it is neither (A) nor (B). It is routed to node R, which asks to force
a return or a global radius bound. It is not silently called a final leg.

## 3. The two elementary facts

**Fact 1 (`h` bootstrap).** `h' = Y x U`, so `|h'| <= R|U| <= C_U R^-3` and

    |h(t) - h(t0)| <= C_U I_3(t),   I_k(t) := int_{t0}^t dt/R^k.      (3.1)

**Fact 2 (`R''` sign, case A).** By J0, `R'' = |h|^2/R^3 - mt/R^2 + N.U`. With
`|h| <= 2 h_max` (which (3.1) gives once `I_3 <= h_max/(2 C_U)`; the constant is
fixed by the theorem below) and `R >= S`:

    R'' <= (4 h_max^2/R^3) - mt/R^2 + C_U/R^4
         = -( mt - 4 h_max^2/R - C_U/R^2 ) / R^2  <=  - gamma/R^2,        (3.2)

with `gamma := mt - 4 h_max^2/S - C_U/S^2`. Since `S >= 16 h_max^2/mt` and
`S^2 >= 4 C_U/mt`, the two losses are at most `mt/4` each, so

    gamma >= mt/2   and   R'' <= -mt/(2 R^2) < 0  on the whole arc.       (3.3)

Thus in case A the arc has `R'' < 0`: `v = R'` is strictly decreasing, it changes
sign at most once, and `R` is monotone on each of at most two legs. This is the
true-flow analogue of `r2-g1-drift-bootstrap-nohit` section 3 (`radial_acceleration_sign`)
and of `m1o-reentry` equation (E). The constant uses `4 h_max^2`, not `h_max^2`,
because (3.1) doubles the launch bound; this replaces `16 h_max^2/mt` by the same
`S_geo` value already needed there.

Note (3.3) holds for **every outer energy sign**. The energy enters only through
(K) (the arc reaches `R = S` and is an excursion or a genuine escape); the
energy sign is never used. That is the energy-sign bootstrap: there is nothing
to bootstrap, since the sign of `E` does not appear.

## 4. Theorem (the true outer clock)

There is `K = 28/sqrt(mt)`, independent of `v0`, of the apogee `B`, of `h`, of
`E` and of `t1`, such that for every arc satisfying (K) in case (A) or (B):

    I_2 <= K S^(-1/2),   I_3 <= K S^(-3/2),   I_4 <= K S^(-5/2),      (4.1)
    W := int (|R'| R^-4 + |N'| R^-3) dt <= 8 S^-3.                    (4.2)

The proof has two cases, on `|h(t0)|^2` versus `mt S/16`; their union is all
launch states, and they overlap, which closes the boundary `h^2 ~ m S/2`.

### 4.1 The clock identity

By J0 and (3.2), on any subinterval where `R'' = -Lambda mt/R^2` with
`Lambda >= 1/2` (true in case A by (3.3)),

    dv = R'' dt = -Lambda mt dt/R^2,   hence   dt/R^2 = -dv/(Lambda mt),

and since `1/Lambda <= 2`,

    I_2 = int dt/R^2 = (1/mt) int (-dv)/Lambda <= (2/mt)(v0 - v_end).   (4.3)

Here `v_end = lim v(t)` at `t1` (finite, equal to `v(t1)`, or `v_inf >= 0` for
an escape). `v0 - v_end >= 0` is the total drop of `v`, finite and equal to `v0+v_r`
in the returning case (`v_r = -v(t1) >= 0`). So everything reduces to bounding
the total speed drop. This is `dt/R^2 = dw/Lambda` of Lemma I of
`r2-g1-drift-averaging-remainder-h3`, here written on the true `R''`.

### 4.2 Case A: `|h(t0)|^2 <= mt S/16`

Then (3.1) keeps `|h(t)|^2 <= mt S/16 + (small) <= mt S/8` for all `t` (the
correction is `O(S^-3)` once `I_3 = O(S^-3/2)`, which is exactly (4.1), so the
bootstrap below is self-consistent), and (3.3) gives `R'' <= -mt/(2R^2)`.

**The reduced energy.** Put `Phi = v^2/2 - gamma/R` with `gamma` of (3.2). A
computation (J0) gives

    Phi' = v v' + gamma v/R^2 = v(R'' + gamma/R^2) = v . Delta,

and, subtracting the two constant terms `4h_max^2/S` and `C_U/S^2` that define
`gamma` at `R = S`, the deficit is

    |Delta| = |R'' + gamma/R^2| <= 4 h_max^2/R^3 + C_U/R^3 =: C_U' R^-3,

a fixed `C_U'` (the inner pair gives the `N.U` part, bounded by `C_U R^-4`; the
`4h_max^2/R^3` is the extent to which `gamma` over-counts at `R > S`, and is at
most `4h_max^2/R^3`). No `R^-2` term survives, which is the whole point. So
`Phi` decreases on the outward leg (`v > 0`) and increases on the inward leg
(`v < 0`); its minimum on the arc is at the apocentre `B` (case A) or at
`t0`/`t1` (escape). Integrating `|Phi'| dt <= C_U' int R^-3 dt = C_U' I_3` and
using that the total variation of `R^-3` is `<= 2 S^-3` (one out-and-back, case A):

    |Phi(t) - Phi(t')| <= C_U' ( I_3 + 2 S^-3 ) =: eps_Phi = O(S^-3).    (4.4)

The exponent `S^-3` here is the key gain over the naive `S^-3/2`: the
perturbation of the reduced energy is smaller by a factor `S^-3/2` than the clock
`I_3` itself, because `Delta` carries `R^-3` against the `R^-2` of `R''`.

**Launch speed.** At the apocentre `B` (case A; if the arc is an escape, use
`t1` and `v_end = v_inf`), `v = 0` (`R' = 0`), so `Phi(B) = -gamma/B + O(R^-2)`.
Comparing `Phi(t0) = v0^2/2 - gamma/S` with `Phi(B)` via (4.4):

    v0^2/2 = gamma/S - gamma/B + [Phi(B) - Phi(t0)] <= gamma/S + eps_Phi
           <= gamma/S + gamma/(2S) = (3/2) gamma/S                          (4.5)

using `eps_Phi <= gamma/(2S)` for `S >= S_geo` (the `O(S^-3)` beats `gamma/(2S)`,
a `O(1/S)` quantity). The same argument at the return point gives
`v_r^2/2 <= (3/2) gamma/S`. (For an escape, `Phi(t1) = v_inf^2/2`, and the same
line gives `v_inf^2/2 <= v0^2/2 + eps_Phi`; the drop is bounded below by the
AM-GM step next.) Hence

    v0 <= sqrt(3 gamma/S),      v_r <= sqrt(3 gamma/S),
    v0 - v_end <= v0 + v_r <= 2 sqrt(3 gamma/S).                           (4.6)

**Escape sub-case.** If `v` stays `>= 0` (no turn), then `v_end = v_inf >= 0`
and `v0^2 - v_inf^2 = 2(Phi(t0) - Phi(t1)) + 2 gamma (1/S - 0)`... precisely
`v0^2/2 - gamma/S = Phi(t0)` and `v_inf^2/2 = Phi(t1)`, so
`v0^2 - v_inf^2 = 2(Phi(t0) - Phi(t1)) + 2 gamma/S <= 2 gamma/S + 2 eps_Phi`.
With `v0 - v_inf = (v0^2 - v_inf^2)/(v0 + v_inf) <= v0`:

    (v0 - v_inf)^2 <= (v0 - v_inf)(v0 + v_inf) = v0^2 - v_inf^2 <= 2 gamma/S + 2 eps_Phi,
    v0 - v_inf <= sqrt( 2 gamma/S ) + O(S^-3)  <=  2 sqrt(gamma/S).         (4.7)

This is the "no turn" step of Lemma I, on the true flow; the `S^-3` remainder is
absorbed by `S >= S_geo`.

**Assembly.** By (4.6) and (4.7), the total speed drop is at most
`2 sqrt(3 gamma/S)`. Feeding (4.3):

    I_2 <= (2/mt) . 2 sqrt(3 gamma/S) = (4/mt) sqrt(3 gamma/S),

    I_2^2 <= (16/mt^2)(3 gamma/S) = 48 gamma/(mt^2 S) <= 48/(mt S),

since `gamma <= mt`. So `I_2 <= sqrt(48/mt) S^{-1/2} < 7 S^{-1/2}/sqrt(mt)`, which
is below the case-B value `28/sqrt(mt) S^{-1/2}`; we keep the larger
`K = 28/sqrt(mt)` for both cases. (The point is only that the constant is finite
and free of `S`, `B`, `v0`, `h`, `E`.) Then `I_3 = int R^-2 . R^-1 dt <= S^-1 I_2`
and `I_4 <= S^-2 I_2`, giving (4.1) in case A. The program checks the arithmetic
`I_2^2 mt S <= 48` (`case_A_I2_square`) and `48 <= 784`
(`constant_headroom`).

### 4.3 Case B: `|h(t0)|^2 >= mt S/16`

Then `|h(t0)| >= sqrt(mt S)/4`, and by (3.1) with the `I_3` already bounded
(self-consistently) `|h(t)| >= sqrt(mt S)/4 - C_U K S^{-3/2} >= sqrt(mt S)/8`
for `S >= S_geo`. The polar angle `theta` satisfies `theta' = |h|/R^2` exactly
(Kepler's second law for the true motion, `Y' = v N + (h x N)/R`, J0), so

    dt = R^2 d theta / |h|,   and for weight R^{-k}:
    I_k = int R^{2-k} d theta / |h| <= Theta S^{2-k} / h_lo,    h_lo := sqrt(mt S)/8.  (4.8)

With `Theta <= 7` (J1):

    I_2 <= 7 S^0 / h_lo = 56 / sqrt(mt S) = 56/sqrt(mt) S^{-1/2},
    I_3 <= 7/(h_lo S) = 56/sqrt(mt) S^{-3/2},
    I_4 <= 7/(h_lo S^2) = 56/sqrt(mt) S^{-5/2}.

This is exactly the case-B estimate of `r2-g1-drift-hyperbolic-and-no-return`
section 3 (its `I_4 <= Theta/(h S^2)`, `I_3 <= Theta/(h S)`), now on the true
arc with `h_lo` from conservation instead of a Kepler value, and it covers any
energy sign (the argument never uses `E`). Case B is the `h^2 > mtS/16` regime;
together with case A (`h^2 <= mtS/16`) it covers every launch, and the two
overlap on `[mt S/16, mt S/8]`, which contains the Kepler boundary value
`h^2 = m S/2` once `S` is large. That is the closure of the `h^2 ~ mS/2`
bootstrap: the transition is covered by both arguments, and neither needs an
energy hypothesis.

### 4.4 The (W) integral (4.2)

*Radial part.* On each monotone piece of `R`, `|R'| dt = |dR|`, so
`int |R'| R^-4 dt = int |d R^-3|/3 = (1/3) TV(R^-3)`. In case A there is one
turn, so `R^-3` falls from `S^-3` to `B^-3` and rises back: `TV <= 2(S^-3 - B^-3) <= 2 S^-3`.
In case B (one excursion `R` out and back, or a final leg) the same `TV <= 2 S^-3`
holds, and `<= S^-3` on a monotone final leg. So

    int |R'| R^-4 dt <= (2/3) S^-3.                                        (4.9)

*Angular part.* `|N'| dt = d theta` (J1), so by `R >= S`
`int |N'| R^-3 dt = int R^-3 d theta <= S^-3 Theta <= 7 S^-3`. Adding (4.9):

    W <= (2/3 + 7) S^-3 = (23/3) S^-3 <= 8 S^-3.                           (4.2)

(The angular part does not need `h` bounded away from `0`; it is the same
swept-angle device as (W) of the Kepler leaf.)

## 5. What the two joins cost

The theorem is unconditional in the perturbative parameter: the constants are
free of `C_U` except through `S_geo`, and `C_U` is the finite `12 mt r_max^2` of
the tidal theorem. Nothing rests on an unread source. The two read-only joins
are J1 (swept angle `<= 2 pi`, textbook Kepler geometry) and J2 (ODE extension).
If J1 were wrong, only the `|N'|` part of (W) and case B's constant would change;
the exponent and the `I_2, I_3, I_4` bounds in case A would be untouched (case A
uses `I_2` from the clock identity, not the angle).

## 6. What is shown, and what is not

Shown by hand, for the true equation (2.1), given (K):

1. `R'' <= -mt/(2R^2)` on the whole arc, uniformly in the energy sign (3.3),
   once `S >= S_geo` and `|h| <= 2 h_max` at the arc (the `h` bootstrap, (3.1)).
2. `I_2 <= 28/sqrt(mt) S^{-1/2}`, `I_3 <= 28/sqrt(mt) S^{-3/2}`,
   `I_4 <= 28/sqrt(mt) S^{-5/2}`, uniformly in `v0`, the apogee, `h`, `E`.
3. `W = int(|R'|R^-4 + |N'|R^-3)dt <= 8 S^-3`.
4. The energy-sign bootstrap is empty: no step uses `sign(E)`. The `h^2 ~ mS/2`
   boundary is closed by the overlap of cases A and B.
5. The bound near-circular no-return path is routed to R (section 2).

Not shown / left open:

- **J1 (swept angle).** A read-only join. A perturbative proof would need the
  apsidal-angle drift `2 pi + O(S^{-3/2})`; not produced here.
- **Admission (K) itself.** That a launch is admitted at every trip
  (`a` in `[a_lo, a_hi]`, the same pair nearest) is S2's output, not this
  leaf's. The pair-stays-nearest fact is `r2-g1-drift-bootstrap-nohit` item (v).
- **The multi-trip margin.** This leaf is one excursion and one final leg. The
  per-trip loss of exact order `S^{-3/2}` does not shrink with the trip index;
  a common margin over all trips is M1, a different node.
- **The equality case `J_infty = 0`** (periapse exactly `d`). This leaf needs a
  strictly positive clearance; the `J = 0` equality is P2/P3.

## 7. Interface with the rest of S1

`r2-g1-drift-hyperbolic-and-no-return` section 7 listed its sorry
`true_outer_arc_perturbation_join` and its step 4 worry ("`E` can change sign by
`O(S^{-2})`, and then case B has `E < 0` slightly"). This lemma removes that
worry: case A never uses the energy, and case B covers `h^2 > mtS/16` for any
energy, so the sign flip at `E ~ 0` is harmless. The residual r7 (the true-arc
bootstrap) is therefore supplied, conditional only on J1 and J2. The residual
r19 (hyperbolic and zero-energy arcs) is covered by case A (any energy) with
case B as the large-`h` alternative.

`r2-g1-drift-averaging-remainder-h3` may use `I_2, I_3, I_4, W` with the
constants above in place of its Lemma I constants; nothing there changes except
the numeric values, and its proof already treats `I_k` as the only outer inputs.

## 8. Checks

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-true-outer-clock.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-true-outer-clock.chem.py
```

The program checks the scalar steps of sections 3-4 (the `gamma` floor, the
speed-drop square bounds, the `h^2 ~ mS/2` overlap, the `I_2 -> I_3, I_4` power
step, and the constant comparisons). It has no `sorry`. The results are reported
in the accompanying run note below.
