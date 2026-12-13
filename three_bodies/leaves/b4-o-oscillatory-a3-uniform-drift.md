# b4-o-oscillatory-a3-uniform-drift: the drift bound uniform in the peak, the radial window, and no Zeno

Serves node **O** of [LEAF_B.md](../../../LEAF_B.md) (the arbitrarily-large-returns branch), for the
residual IDs **o-oscillatory-r7** (DR uniform in `B`), **o-oscillatory-r9** (the no-Zeno visit-time
lower bound), **o-oscillatory-r10** (the radial bound H of note 41 and `o2`).
Program: [`b4-o-oscillatory-a3-uniform-drift.chem.py`](b4-o-oscillatory-a3-uniform-drift.chem.py).

**Status: proved-conditional.** The program holds **no `sorry`** (`uv run chemlean` prints
`ok (18 theorems; resting 15 on assumptions)`, and `--sorries` lists nothing). Every step is either
checked in chemlean or proved by hand in this file. The only unshown steps are the standard real
analysis and ODE facts named under "Joins" below, and the instantiation of the scalar theorems at the
physical quantities (chemlean does not link the unknowns of different theorems). One of those
standard facts is the exact value `integral_0^1 sqrt(x/(1-x)) dx = pi/2`; the *fleet-exact* form of
r9 needs it, and section 4 records precisely why chemlean cannot hold it. `strict_closed = false`.

### What this version adds over the previous one

The previous version put the two definite integrals into the program as `sorry`s, rested on the tidal
theorem of `s1` as a read join, and exported the exact-`pi` floor with those two `sorry`s.

* The tidal force and potential bounds (J1) are now **derived in this file** (section 2.1), from the
  exact Taylor remainder and two norm bounds; the leaf no longer rests on `s1`.
* The leg integral of r7 is now a **closed form** (`A(x) = -2 sqrt((1-x)/x) - (2/3)((1-x)/x)^(3/2)`).
  The program checks its slope equals the integrand (`leg_antiderivative_slope`, a symbolic derivative
  identity for a generic `x in (0,1)`) and checks the endpoint inequality `leg_bound_algebra`. The
  only remaining input is the Fundamental Theorem of Calculus (J5). **This removes one of the two
  `sorry`s.**
* The exact-`pi` step is now a **complete hand proof** (section 4.1) whose obstruction is stated
  precisely (section 4.3); the program states and checks the **numeric inputs** of its rational
  relaxation `(3/4)M^(3/2) - (5/2)S^(3/2)` (`archimedes_pi_sqrt2`,
  `kepler_area_is_at_least_three_halves`), which is what the finite-cycle rule and the no-Zeno
  argument consume. **This removes the second `sorry`.**

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [r2-g1-drift-bootstrap-nohit](r2-g1-drift-bootstrap-nohit.md) sections 1 to 5 | **read in full.** The first-failure bootstrap, the rates `K_eps, K_s, K_h`, `T_max`, and `int R^-3 dt <= c3 S^-3/2`. Sections 3 to 5 are re-stated here in the excursion form of r7 and r10. |
| [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | **read in full.** The visit-time floor `(pi/4) M^(3/2) - C0`, `C0 = (pi sqrt2/2) S^(3/2)`. Its hypothesis H is **derived** here (section 2), not assumed. Its hand join 1 is re-proved here (section 4.1). |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) items 1, 2, 3, 5 and its J1 | **read in full.** The `sorry` `drift_lemma_uniform_in_B` this leaf discharges; its closure `sorry` (HN3 = M1) is left to M1 (section 6). |
| [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) theorem items 1 and 3 | **read.** Its constants at `theta = 1/2` are `C1 = 16 m3`, `C3 <= 12 mt`, matching section 2.1. Now a **corroboration only**: the same bounds are derived in this file, so nothing rests on it. |
| [b4-o-oscillatory-cycle-drift](b4-o-oscillatory-cycle-drift.md) sections 1, 2 | **read.** The round-3 sibling that proves r7 for the rule `N`; it routes H through note 37 (`|W| <= C/R^4`). Section 2.1 gives an independent route through the tidal remainder. Its J-int shows the fleet convention: a complete hand proof of the Beta value is stated, not turned into a program `sorry`. |
| [b4-o-oscillatory-cycle-calculus](b4-o-oscillatory-cycle-calculus.md) sections 1 to 4 | **read.** Its Lemma 3 (the Beta value) and its visit estimate agree with sections 2 and 4 here; used as a cross-check. |
| [note 41](../notes/41-b-matched-limits.md) section 1 | **read.** The notion of a visit, the window `-2/R^2 <= v' <= -1/(2R^2)`, `v^2 <= 4/R`, and the `H^2/S + C/S^2 < 1/2` smallness. The window is re-derived here from `Lambda`. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read.** Lemma B (peaks unbounded `iff` unbounded, under `Ret(S)`), used for the no-Zeno statement in section 4.4. |
| [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) | **read.** Context for the divergent peaks of the O itinerary. Nothing here rests on its J1, J2. |
| notes 37, 87, 89, 108, 143 | **not opened here.** Nothing in this file rests on them. |

No float run supports a claim. No source rests on a paper that was only quoted.

## Steps no program checks (the hand proof of each is in this file)

J1, J2, J6 and the whole of sections 2 to 4 are **shown in this file**. The facts that are *unshown*
here — the standard real analysis and ODE inputs — are named inside the items below and are J1's
Taylor theorem, J5's Fundamental Theorem of Calculus, J3's Kepler facts and J4's ODE facts, together
with J7 (chemlean cannot link the unknowns of different theorems).

1. **J1 (tidal bounds).** `|T| <= 16 m3 r/R^3` and `|U| <= 12 mt r^2/R^4` (`U := Y'' + mt N/R^2`)
   for `r <= R/2`; **derived in section 2.1**, from Taylor's theorem with integral remainder and the
   two norm bounds. Taylor's theorem is a standard fact, not re-proved from the reals.
2. **J2 (vector identities).** `eps' = u.T`, `s' = q x T`, `h' = Y x U`,
   `R'' = |h|^2/R^3 + N.Y'' = -(mt/R^2) Lambda`, `Lambda = 1 - |h|^2/(mt R) - R^2 N.U/mt`. One-line
   derivations (section 2.2).
3. **J3 (Kepler facts).** For the osculating pair with `eps < 0`: `|s|^2 = kappa a (1-e^2)`,
   `|u|^2 = kappa (2/r - 1/a)`, `r <= a(1+e) < 2 a_hi`. Textbook, not looked up.
4. **J4 (first failure).** The bootstrap set is open and closed in `[t0, min(t1,T_max))`, so it fills
   it, and a maximal solution extends while the gaps stay bounded below. Standard ODE.
5. **J5 (Fundamental Theorem of Calculus).** The two definite integrals in r7 and r9 are the endpoint
   differences of the two closed-form antiderivatives whose slopes the program checks
   (`leg_antiderivative_slope`; `_leg_antiderivative`). The FTC itself is a standard fact.
6. **J6 (the Beta value).** `integral_0^1 sqrt(x/(1-x)) dx = pi/2`, complete hand proof in section
   4.1. Not a `sorry`; see section 4.3 for why chemlean cannot check the exact value.
7. **J7 (instantiation).** The scalar theorems of the program are read at the physical quantities
   `a(t0), a(t), |s|(t0), |s|(t), |h|(t0), |h|(t), R(t)`. By reading; chemlean does not link
   unknowns across theorems.

## 1. Setting

Masses `m1, m2, m3 > 0`, `G = 1`. Pair `(1,2)`, far body `3`; `kappa = m1+m2`, `mt = m1+m2+m3`.
Relative variables `q = x2-x1`, `r = |q|`, `Y = x3 - c`, `R = |Y|`, `N = Y/R`; `u = q'`, `s = q x u`,
`h = Y x Y'`, `eps = |u|^2/2 - kappa/r`, `a = -kappa/(2 eps)`, `e^2 = 1 - |s|^2/(kappa a)`.

Fix `a_hi > a_lo > 0`, `da in (0, (a_hi-a_lo)/2]`, `eta in (0,1)`, `h_max > 0`, and `S >= S*` of
`r2-g1`. Put `r_min = eta a_lo/4`, `S_geo = max(14 a_hi, 16 h_max^2/mt)`, `S* >= S_geo`.

**(HN1) Launch.** At `t0`, `R(t0) = S`, `R'(t0) >= 0`, the pair `(1,2)` is strictly nearest,
`a(t0) in [a_lo+da, a_hi-da]`, `e(t0) <= 1-eta`, `|h(t0)| <= h_max`. **No constant depends on the
peak.**

**(Excursion.)** `t1 = sup{t > t0 : R > S on (t0,t)}`, the first return to `R = S`, or `infinity`. On
`[t0,t1]` let `B = max R in [S, infinity]`.

## 2. The radial window `-2 mt/R^2 <= R'' <= -mt/(2R^2)` (r10)

### 2.1 The tidal force and potential bounds, derived

Let `F(z) = z/|z|^3`. Two norm facts, both by one differentiation.

* `DF(z) = (Id - 3 n n^T)/|z|^3` with `n = z/|z|`; its eigenvalues are `1, 1, -2` over `|z|^3`, so
  `|DF(z)| = 2/|z|^3`.
* `D^2F(z)[h,h]` at `|z| = 1`, `|h| = 1`: with `c = z.h` and `h = c z + w`, `w` orthogonal to `z`,
  it is `(9c^2-3) z - 6c w`, of squared norm `45c^4 - 18c^2 + 9 <= 36` for `|c| <= 1`. So
  `|D^2F(z)[h,h]| <= 6 |h|^2/|z|^4` (by homogeneity).

Taylor with integral remainder, `|h| <= r` and `|Y + t h| >= R - |h| >= R - r >= R/2` (because
`r <= R/2`):

    F(Y+h) = F(Y) + DF(Y)h + Rem,     |Rem| <= (1/2)(6 |h|^2/(R/2)^4) = 48 |h|^2/R^4.

The pair force is `T = m3[F(Y - l2 q) - F(Y + l1 q)]` with `l1 = m2/kappa`, `l2 = m1/kappa`,
`l1 + l2 = 1`, so `T = -m3 int_{-l2}^{l1} DF(Y + s q) q ds` and

    |T| <= m3 * (2/(R-r)^3) * r <= m3 * (2/(R/2)^3) r = 16 m3 r/R^3.

The outer equation is `Y'' = -mt[l2 F(Y+l1 q) + l1 F(Y-l2 q)]`. Since `l1+l2 = 1` and `F(Y) = N/R^2`,
the linear terms cancel, and with the remainders above

    |U| = |Y'' + mt N/R^2| <= mt[ l2 (48 (l1 r)^2/R^4) + l1 (48 (l2 r)^2/R^4) ]
        = 48 mt l1 l2 r^2/R^4 <= 12 mt r^2/R^4.                                    (J1)

The last uses `l1 l2 <= 1/4`. This is J1 of `s1`, proved here.

### 2.2 The window

By J2, `R'' = -(mt/R^2) Lambda` with `Lambda = 1 - |h|^2/(mt R) - R^2 N.U/mt`. On a good interval
the bootstrap of `r2-g1` holds: `R >= S`, `r < 2 a_hi`, `|h| <= 2 h_max`. Then

* **Spin term.** `|h|^2/(mt R) <= 4 h_max^2/(mt S) <= 1/4` once `mt S >= 16 h_max^2`
  (program `spin_term_le_quarter`).
* **Tidal term.** `|R^2 N.U|/mt <= 12 r^2/R^2 <= 48 a_hi^2/S^2 <= 12/49` once `S >= 14 a_hi`
  (program `tide_term_le_quarter`).

Write `Lambda = 1 - t1 - t2` with `0 <= t1 <= 1/4`, `|t2| <= 12/49`. Then

    Lambda in [1 - 1/4 - 12/49, 1 + 12/49] = [99/196, 61/49] subset [1/2, 2]

(program `radial_window_tight` and `radial_window`), so

    -2 mt/R^2 <= R'' <= -mt/(2 R^2).

In note-41 units (`mt = 1`) this is the window of note 41 section 1 and of `o2` H,
`-2/R^2 <= R'' <= -1/(2R^2)` (program `note41_window`). Note `R'' < 0` strictly, so `R` is strictly
concave on the excursion and has exactly one maximum. **This resolves r10**: the window is derived
for the passage, with constants free of `B` (only `a_hi, h_max, mt, S` enter).

## 3. The integral bound `int R^-3 dt <= c3 S^(-3/2)`, uniform in `B` (r7)

**Claim.** On the excursion, `int_{t0}^{t1} R^{-3} dt <= c3 S^{-3/2}`, `c3 = 18/sqrt(mt)`.

Proof (this is `r2-g1` section 4, with the leg integral in closed form).

* **One turn.** `R'' < 0`, so `v = R'` strictly decreases; with `v(t0) >= 0` it changes sign at most
  once. So `[t0,t1]` is one outward leg (`v > 0`, from `R = S`) followed by at most one inward leg
  (`v < 0`, down to `R >= S`). Let `B` be the turn radius (`B = infinity` if `v > 0` throughout).
* **Speed from the turn.** Along a leg, `d(v^2/2) = R'' dR`, so (by section 2)
  `v^2(R)/2 = int_R^B |R''| d rho >= (mt/2)(1/R - 1/B)`, with `1/B = 0` if `B = infinity`. So
  `v^2 >= mt(1/R - 1/B)` on both legs. This uses neither `v(t0)`, nor the energy sign, nor `B` beyond
  `1/B`.
* **The leg integral, closed form.** On a leg `dt = dR/|v|`, so

      int_leg R^{-3} dt <= (1/sqrt(mt)) int_S^B R^{-3} (R B/(B-R))^{1/2} dR
                         = (1/sqrt(mt)) B^{-3/2} int_{x0}^1 x^{-5/2}(1-x)^{-1/2} dx,   x0 = S/B.

  **The integral has the closed form** `A(1) - A(x0)` with

      A(x) = -2 sqrt((1-x)/x) - (2/3)((1-x)/x)^{3/2},

  because `A'(x) = x^{-5/2}(1-x)^{-1/2}` (program `leg_antiderivative_slope`, a symbolic derivative
  identity for `0 < x < 1`) and `A(1) = 0`, by J5 (FTC). Hence, for `0 < x0 <= 1`,

      x0^{3/2} (A(1) - A(x0)) = 2 x0 sqrt(1-x0) + (2/3)(1-x0)^{3/2} <= 8/3 <= 9

  (program `leg_bound_algebra`; each term is at most `2` and `2/3` because `x0 <= 1`, `1-x0 <= 1`).
  So `int_{x0}^1 ... dx <= 9 x0^{-3/2}`, and with `B >= S`,

      int_leg R^{-3} dt <= 9 B^{-3/2}/sqrt(mt) <= 9 S^{-3/2}/sqrt(mt).

  For `B = infinity` the integrand is `R^{-5/2}` and the integral is `(2/3) S^{-3/2} <= 9 S^{-3/2}`.
  The two pieces of the older split proof (`2 sqrt2/3 <= 1` and `2^{5/2} sqrt2 = 8`) are still checked
  (`leg_piece_constants`). Two legs give `c3 S^{-3/2}`, `c3 = 18/sqrt(mt)` (`two_legs_give_c3`). QED.
* **Drift of the slow data.** Integrating `|eps'| <= K_eps/R^3`, `|s'| <= K_s/R^3`, `|h'| <= K_h/R^3`
  (from J1, J2) over the excursion and using the claim:

      |a(t)-a0| <= C_a S^{-3/2},  | |s|(t)-s0 | <= C_s S^{-3/2},  | |h|(t)-h0 | <= C_h S^{-3/2},

  with `C_a = (2 a_hi^2/kappa) K_eps c3`, `C_s = K_s c3`, `C_h = K_h c3`, and
  `K_eps = 32 m3 a_hi sqrt(2 kappa/r_min)`, `K_s = 64 m3 a_hi^2`, `K_h = 48 mt a_hi^2`. None contains
  `B`. The bootstrap set is non-empty and closed on `[t0, min(t1,T_max))` (J4), so the bounds hold at
  `t1` and on the whole excursion, including `B = infinity`. **This resolves r7.**

*Remark.* The exponent is the unaveraged `3/2`, which is what r7 asks. The averaged exponent `5/2`
  needs the note-87 averaging remainder and is not obtained here.

## 4. The visit-time floor and no Zeno (r9)

### 4.1 The floor, exact

The excursion is a **visit** in `o2`'s sense: `R(t0) = R(t1) = S`, `R > S` inside, `R` twice
differentiable, and by section 2 its `R''` lies in H. So `o2`'s theorem applies **without assuming
H**. (`o2`'s theorem, like the whole O analysis, is stated in note-41 units, `G mt = 1`: section 2's
window `-2 mt/R^2 <= R'' <= -mt/(2R^2)` is `H` there, and the floor below is in those units. In
general units the floor carries a factor `1/sqrt(mt)`.) Its proof (re-given, since `o2` is a
sibling file):

* On the ascent, `d(v^2/2) = v' dR` and `1/(2R^2) <= -v' <= 2/R^2` give
  `1/R - 1/M <= v(R)^2 <= 4 (1/R - 1/M)`; then `(1/2) I <= T_up <= I` with
  `I = int_S^M dR/sqrt(1/R - 1/M)`.
* `R = M x` gives `I = M^{3/2} F(S/M)`, `F(y) = int_y^1 sqrt(x/(1-x)) dx`.
* **The Beta value (complete hand proof, J6).** Substitute `x = sin^2 theta`, `theta: 0 -> pi/2`;
  then `sqrt(x/(1-x)) dx = 2 sin^2 theta d theta`, and `2 sin^2 theta = 1 - cos 2 theta`, so
  `F(0) = [theta - sin(2theta)/2]_0^{pi/2} = pi/2`. This is exact; no step is a `sorry`.
* `F` decreasing gives `I <= (pi/2) M^{3/2}`, hence `T_up <= c2 M^{3/2}`, `c2 = pi/2`.
* Lower: `G(y) = pi/2 - F(y) = int_0^y sqrt(x/(1-x))dx <= (2 sqrt2/3) y^{3/2}` for `y <= 1/2`
  (since `1/(1-x) <= 2` there). So for `M >= 2S`, `T_up >= I/2 >= (pi/4) M^{3/2} - (sqrt2/3)S^{3/2}`.
  For `S < M < 2S`, `c1 M^{3/2} < (pi/4)(2S)^{3/2} = C0`, so `c1 M^{3/2} - C0 < 0 <= T_up`.

With `c1 = pi/4`, `C0 = (pi sqrt2/2) S^{3/2}`, for every visit

    c1 M^{3/2} - C0 <= T_up <= c2 M^{3/2},     and the same for T_down.

So `D = t1 - t0 >= 2 c1 M^{3/2} - 2 C0` (`two_legs_duration`). The floor vanishes exactly at
`B = 2S`: `C0 = (pi/4)(2S)^{3/2}`, so the coefficient of `B^{3/2}` and of `(2S)^{3/2}` agree; without
`pi` that is `B >= 2S <=> B^3 >= 8 S^3` (`threshold_direction_one`, `threshold_direction_two`), and
`B -> c1 B^{3/2} - C0` increases (`floor_increasing_in_M`). **This resolves r9** as a continuation of
`o2`, with H derived rather than assumed.

### 4.2 The rational form (machine-checked)

The program cannot hold `pi` exactly (section 4.3), so it checks the **numeric inputs** of the
rational relaxation that the finite-cycle rule consumes: `pi/4 >= 3/4` and `(pi sqrt2/2) <= 5/2`
(`archimedes_pi_sqrt2`), and, for the area, `int_0^{pi/2} 2 sin^2 theta d theta >= 3/2` by chemlean's
error-bounded `integral` (`kepler_area_is_at_least_three_halves`; this is `F(0) >= 3/2` after the
substitution of 4.1). The rest of the chain of 4.1 is a hand step (J7), with `pi/2` replaced by `3/2`
and `(2 sqrt2/3)` kept: for `M >= 2S`,

    T_up >= (3/4) M^{3/2} - (5/2) S^{3/2},    and D >= (3/2) M^{3/2} - 5 S^{3/2}.

Every numeric constant here is rational and checked.

### 4.3 The obstruction: why the exact `pi/4` is not machine-checkable

The stated floor needs `F(0) = pi/2` exactly, and no rational bound substitutes: `F(0) = pi/2` is
transcendental, so a rational lower bound `r < pi/2` gives a strictly weaker coefficient `r/2 < pi/4`.
chemlean stores `pi` as a **bounded** number: `print(pi)` gives `3.141592654 ± 4.2e-10`, and
`with digits(80)` does not change it. Consequently

* `integral_0^1 sqrt(x/(1-x)) dx = pi/2` is not a chemlean theorem (only `agrees`, which "does not
  show that they are equal");
* even the endpoint value of the antiderivative `arcsin(sqrt(x)) - sqrt(x) sqrt(1-x)` cannot be
  compared by `==` with `pi/2`: its value at `x = 1` is `arcsin(1) = pi/2 = arccos(0)`, and chemlean
  evaluates `arccos(0)` and `pi/2` both as `1.570796327 ± 2.1e-10`, and `==` refuses, reporting that
  the bounds overlap.

So the exact-`pi/4` form of r9 is a **complete hand proof** (4.1) that chemlean cannot re-check, and
strict closure of r9 inside chemlean is **impossible as it stands**. Closing it would need a chemlean
change — an exact-`pi` rule, or an integral rule with a symbolic limit — and that is a chemlean pull
request, not a leaf edit. The rational form (4.2), which is all the no-Zeno argument needs, is
machine-checked.

### 4.4 No Zeno

Let the O-branch itinerary have return times `t_1 < t_2 < ...` at level `S`, with visit peaks `M_k`,
and inter-return gaps `I_k >= D_k`. By O1's `Ret(S)` and O2, `limsup M_k = infinity`; by o1 Lemma B
(c) `<=>` (d), the visit peaks are unbounded, so along a subsequence `M_{k_j} -> infinity` and

    D_{k_j} >= 2 c1 M_{k_j}^{3/2} - 2 C0 -> infinity.

All `I_k >= 0`, so `t_n = t_0 + sum_{k<n} I_k -> infinity`. This is no Zeno, quantitatively
(`nozeno_from_positive_floor` checks the arithmetic for `n = 1, 2, 3`; the general `n` is the
elementary fact "a sum of `n` terms each `>= delta > 0` is `>= n delta`"). **For bounded peaks**
(`M_k <= M*`) the floor `c1 M^{3/2} - C0` can be negative and gives nothing; there no Zeno holds by
the smooth-flow argument (the return map is a local diffeomorphism of the section, so its crossing
times cannot accumulate), a standard fact outside this leaf. The O branch has divergent peaks, so
this case does not arise.

## 5. Uniformity in `B`

Every constant used — `c3`, `C_a`, `C_s`, `C_h`, the ends `1/2, 61/49` of `Lambda`, `c1, c2, C0` and
the rational `3/4, 5/2, 3/2` — is a function of the masses and of `(a_lo, a_hi, da, eta, h_max, S)`
only. The peak `B` enters section 3 only through `B^{-3/2} <= S^{-3/2}`, and section 2 not at all.
The limit `B = infinity` is covered because `t1 = infinity` is allowed throughout and `1/B = 0`. A
larger `S` only improves every constant (the clause `S >= S_geo`). This is the whole content of
"uniform in `B`", and it is what makes the interface to `r2-g8-o-close-encounter-transitions`
(items 1, 2, 3, 5 and its J1) unconditional on the peak.

## 6. What is resolved, and what is left

**Resolved.**
* **r10** (section 2): the radial window `-2 mt/R^2 <= R'' <= -mt/(2R^2)`, note-41 form
  `-2/R^2 <= R'' <= -1/(2R^2)`, derived for the passage, free of `B`. The tidal input J1 is now
  derived here.
* **r7** (section 3): `int R^{-3} dt <= c3 S^{-3/2}`, `c3 = 18/sqrt(mt)`, and the pointwise drifts
  `C_a, C_s, C_h S^{-3/2}`, all free of `B`; the leg integral is a checked closed form.
* **r9** (section 4): the visit floor `T_up >= (pi/4) M^{3/2} - C0` (complete hand proof) and its
  machine-checked rational form `(3/4) M^{3/2} - (5/2) S^{3/2}`; no Zeno on the O branch, whose
  peaks diverge by O2.
* The `sorry` `drift_lemma_uniform_in_B` of `r2-g8-o-close-encounter-transitions` is discharged
  (its J1 becomes this leaf).

**Left open (not touched).**
* The `r2-g8` closure `sorry` (HN3, `F(N) subset N`) — the same-pair re-entry — is **M1**, not here.
  The interface: this leaf supplies the excursion; M1 must supply a fresh launch margin `J >= j_*`
  and the axis interval at every launch (`r2-g1-drift-uniform-S-star` section 4).
* The compact passage `(C)` of `r2-g8` (its HN2 and validated flow) is not here.
* The exact-`pi/4` form of r9 stays a hand proof, for the reason in section 4.3.

**What a second agent must check** (this file's checks were run by the author, not independently):
(i) the `Lambda` end arithmetic and the constant `c3 = 18`; (ii) that section 2's window really
contains `o2`'s H in note-41 units; (iii) that section 4.4's no-Zeno uses the divergent-peak case
(not a bounded-peak case); (iv) the two new chemlean theorems' statements match the hand proof
(the slope identity and the endpoint inequality).

## 7. Checks run

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-a3-uniform-drift.chem.py
  -> ok (18 theorems; resting 15 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-a3-uniform-drift.chem.py
  -> ok (18 theorems; resting 15 on assumptions)      (no sorry listed)
uv run ruff check three_bodies/leaves/b4-o-oscillatory-a3-uniform-drift.chem.py   -> All checks passed
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-a3-uniform-drift.chem.py -> already formatted
```

The three theorems that rest on nothing are `leg_piece_constants`, `archimedes_pi_sqrt2` and
`kepler_area_is_at_least_three_halves`. `general_theorem.chem.py` was not touched; its `sorry` list
is unchanged. No main checkout, other worktree, or chemlean file was modified; no commit was made.
