# b4-s1-excursions-b4-drift-dr-uniform-exponent: the one-excursion drift with true exponents, and Corollary C

Node S1 (inner passages during an excursion), group `s1-excursions`. Covers the inventory
residuals **r2** (DR uniform in the turn radius `B`, the one named `sorry` of
`r2-g1-drift-uniform-S-star`), **r17** (the three pointwise inputs: the tidal force/potential
bounds, the outer-clock `I2`, the energy drift), **r18** (the true exponent of the spin drift:
`3/2` attained, pointwise `5/2` false) and **r5** (Corollary C, the named `sorry`
`quartic_equals_true_integral` of `s1-spin-and-energy-drift-whole-excursion`). Kind: new-math
(integration). This is the second pass on the same lemma; it re-derives and corrects the first
pass, and it does not repeat its reduction.

**Status: proved-conditional. `strict_closed = false`.** The lemma holds for **every** excursion —
every launch speed `v0 >= 0`, every outer energy (bound, parabolic, hyperbolic), every duration,
and the final leg — with constants free of the turn radius `B`, of `v0`, of `v_inf`, of the outer
energy, of the duration and of the trip index. All scalar and polynomial algebra is mechanised in
the program, which has **no `sorry`**. Strict closure fails, and the reason is precise and
mechanised (section 9), not a missing case: the drift is an integral of a first integral along the
flow of an ODE, and the present chemlean has no rule that integrates an a-priori estimate over an
unbounded interval. `lasts` proves only forward invariants, and the drop bound is **provably not
one** (its drop is monotone increasing; this is checked in the program). The four named `sorry`s of
the S1 chain are discharged by four sibling leaves carrying no `sorry`; this file assembles them,
corrects one coefficient, proves Corollary C directly, and pins the obstruction.

## 0. What this pass changes, and the sources

**Two corrections of the first pass.**

1. **The general-mass spin-force coefficient.** `s = q x u` gives `s' = q x T`, so
   `|s'| <= r |T|`; with `|T| <= C1 r/R^3` this is `|s'| <= C1 r^2/R^3` — **two** powers of `r`,
   coefficient `CF = C1 r_+^2 = 4 C1 a_hi^2`, `r_+ = 2 a_hi`. The first pass wrote `|s'| <= C1 r_+`.
   That is valid only for `r <= 1`; the box numbers are unaffected (`CF = 48` is quoted directly),
   which is why only the general-mass constant changes. The same correction was found independently
   in `b4-s1-excursions-repair-dr-uniform` s.2; this file adopts it and supersedes its own s.2/s.4.
2. **The Corollary-C dependency set.** Corollary C is a statement about the **outer clock and the
   far-body direction only**; it uses input I and the `h'` bound of input II, and it uses **neither
   H3 (input IV) nor the primitive `W` (input III)**. The first pass implied otherwise. Its content
   is: the exact algebraic split (section 6.1), the substitution `dt/R^3 = dw/(R Lambda)`, the two
   deviations J7, J8, and three scalar bounds.

Two smaller doc repairs: the (c') constant `17000` is now derived two consistent ways (section 4),
and the axis bound is stated with its true exponent `3`.

Sources, and whether I actually read them (read in this pass):

| Source | Read? | Used for |
| --- | --- | --- |
| `LEAF_B.md` (nodes S, S1), `CONTINUE.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` s.3, `leaves/ROUND2.md` s.`g1-drift`, `leaves/CORE-c1-drift.md` s.1 | **read** | the node, the status words, and the residual index r2/r5/r17/r18 |
| `b4-s1-excursions-b4-drift-h3-one-excursion.md` (+`.chem.py`) | **read** | input IV: H3, `| |s|^2 - |s0|^2 - A | <= C_H3 S^{-5/2}`, with the `|s0|`-scaled arithmetic of its s.7 step 4 |
| `b4-s1-excursions-b4-drift-force-mean-recompute.md` (+`.chem.py`) | **read** | input II: general-mass `|T|,|T-T0|,|U|,|Psi*|,|grad_Y Psi*|,|s'|,|h'|,|Lambda-1|`, no `sorry` |
| `b4-s1-excursions-explicit-kepler-primitive.md` (+`.chem.py`) | **read** | input III: the primitive `W`, `L W = g`, `|W| <= C_W`, `|D_u W| <= C_W'`, `Lip_K(Mbar) <= L_M`; no `sorry` |
| `b4-s1-excursions-b4-drift-outer-integrals-uniform.md` (+`.chem.py`) | **read** | input I: the outer clock `w, I2, I3, I4, TV(R^-3)`, for every `v0`; no `sorry` |
| `b4-s1-excursions-repair-dr-uniform.md` | **read** | the identical correction `CF = C1 r_+^2`; the r2 loss/threshold assembly |
| `b4-s1-excursions-sharp-drift-constants.md` (+`.chem.py`) | **read** | the matched box constants `270, 7950, 17000, 2.2*10^5`; its program still rests on two `sorry`s (its own inputs, not mine) |
| `s1-spin-and-energy-drift-whole-excursion.md` s.0-4 | **read** | the model: Theorems A and B, Lemma I, Corollary C and its named `sorry` |
| `r2-g1-drift-pointwise-from-integrals.md`, `r2-g1-drift-true-exponent-sharp.md`, `r2-g1-drift-uniform-S-star.md` | **read** | the DR split, the sharp `3/2` lower bound and the falsity of `5/2`, the one-trip threshold |
| `three_bodies/notes/87-b-grazing.md` s.1-5, s.7 | **read** | the model `P, F, F1, M0`, the ranges; its constants are the *targets*, re-derived in the siblings |
| `three_bodies/notes/18-b-kepler-mean.md` | **not read** | quoted only, through input III; nothing here rests on it |

No external paper is used or quoted. No float run supports any claim; every example is exact.

## 1. Setting, statement, joins

Normalised units of note 87: `a0 = 1`, `G` times total mass `1`, inner mass fraction `kappa`,
`mu = 1 - kappa`. Inner pair `q, u` (`r = |q|`, `s = q x u`, `eps = |u|^2/2 - kappa/r`,
`a = -kappa/(2 eps)`); far body `Y, V` (`R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x V`). Launch axes
`i = b0/e0`, `k = s0/|s0|`, `j = k x i`. Write `y = S^(-1/2)`; `S^(-3) = y^6`, `S^(-3/2) = y^3`,
`S^(-5/2) = y^5`. Let `H` bound `|h0|`, `rho = max(1,(H+1)/5)`, so `|h| <= 5 rho` on the excursion
and `S >= S*(H) := 10^12 rho^2` (`rho y <= 10^-6`). In the box `kappa in [1/4,1)`, `e0 in
[1/10,9/10]`, `|h0| <= 4`, one has `|s0|^2 = kappa(1-e0^2) >= (1/4)(19/100)`, so
`|s0| >= s_min := 1/5` (note 87 s.5 uses this).

**Excursion.** Start at `R = S`, `v0 = R'(0) >= 0`; run until the first return of `R` to `S` from
above, or for all `t >= 0` (the final leg) if it does not. The outer orbit may be a bound ellipse
of any apogee `B`, a parabola, or a hyperbola of any excess speed; `R >= S` throughout.

**Lemma (drift DR, uniform in B; true exponents).** There are constants `C_e, C_a, C_s, C_'`,
depending only on `(kappa; mu, a_hi/a_lo, 1/(1-e_max), rho)`, such that for **every** excursion and
**every** `t` on it

    (a)  |eps(t) - eps0|                        <= C_e S^-3,
    (b)  |a(t) - a0|                            <= C_a S^-3,
    (c)  | |s|(t) - |s0| |                      <= C_s S^(-3/2),

and, two-sided, with `A = 15 mu |s0| e0^2 G(t)`, `G(t) = int_0^t (N.i)(N.j) dt'/R^3`:

    (c') | |s|(t) - |s0| - (15/2) mu e0^2 G(t) | <= C_' S^(-5/2).

The constants depend on none of `B, v0, v_inf`, the outer energy, the duration, or the trip index.
In the box: `C_e = 270`, `C_a = 540 a_hi^2/kappa`, `C_s = 160`, `C_' = 17000` (also `20000`; s.4).

**Sharpness.** The exponent `3/2` in (c) is **attained**: for a radial launch (`h0 = 0`) with
`m = mu e0^2 |c0| > 0`, `c0 = (N0.i)(N0.j)`, every excursion with `B >= 2S` has
`| |s|(T) - |s0| | >= 3 m S^(-3/2)`. Hence the pointwise exponent `5/2` is **false** for the net
change: for every `C`, `C S^(-5/2) < 3 m S^(-3/2)` once `S > (C/(3m))^2`.

**Corollary C.** With `w(t) = v0 - v(t)`, `P(z) = 1/S - v0 z + z^2/2`, `F = (N0.i)(N0.j)`,
`F1 = (D.i)(N0.j) + (N0.i)(D.j)`, `D = h0 x N0`, and `Q(w) = int_0^w P(z)(F + z F1) dz`,

    | A(t) - 15 mu |s0| e0^2 Q(w(t)) | <= C_C S^(-5/2),  C_C = 2.2*10^5  (box),

for **every** `v0 >= 0` and every outer energy.

**Joins (standard analytic facts; no program checks them; none is a note-87/18 constant).**

* **J1 (Newton in Jacobi variables).** `q'' = -kappa q/r^3 + T`, `Y'' = -N/R^2 + U`; hence
  `s' = q x T`, `eps' = u.T`, `R'' = -Lambda/R^2`, `Lambda = 1 - |h|^2/R - R^2 N.U`, and the exact
  identity `kappa (a - a0) = 2 a a0 (eps - eps0)`.
* **J2 (outer identities).** `d(v^2/2) = Lambda d(1/R)`, `dt/R^2 = dw/Lambda`,
  `d(1/R)/dw = -(v0-w)/Lambda`, `dN/dw = (h x N)/Lambda`. Chain rule from J1.
* **J3 (transverse identity).** `V = v N + (h x N)/R`, so `|N'| = |h|/R^2` exactly.
* **J4 (vectors to magnitudes).** `| |s|(t) - |s0| | <= |s(t) - s0| <= int |s'|`: reverse triangle
  inequality and the FTC for the `C^1` vector `s` (no derivative of `|s|` at `s = 0`).
* **J5 (first-failure bootstrap).** The continuation argument (input II s.1, `h3` s.4) keeping the
  inner elements in `K` for the whole excursion, so inputs I-IV hold on it.
* **J6 (clock integral).** `int_0^w dz/R = int Lambda dt/R^3`, and `P <= 1/R + o(1)`, so
  `int P dz <= I3(1+o(1))`.
* **J7 (radial deviation).** From `d(1/R)/dw = -(v0-w)/Lambda`, `|1/Lambda-1| <= 27 rho^2 y^2` and
  `v0 W <= 5/S` one gets `|1/R - P| <= 135 y^4`. (Derived in section 6.)
* **J8 (angular deviation).** `N - N0 - w D = int_0^w [(h x N)/Lambda - h0 x N0] dz`, bounded by
  `C_N y^2` (box `C_N <= 4000`). (Derived in section 6.)
* **H1-out (the outer coefficient).** `|Lambda - 1| <= 26 rho^2 y^2` (from input II), used as a
  named hypothesis.

## 2. The four inputs, from sibling leaves (no `sorry` in any)

**I. Outer clock** (`b4-s1-excursions-b4-drift-outer-integrals-uniform`). For every `v0 >= 0` and
every outer energy: `w := v0 - v(t) <= (16/5) y`, `I2 := int dt/R^2 <= (33/10) y`,
`I3 <= (33/10) y^3`, `I4 <= (33/10) y^5`, `int |v| dt/R^4 <= (2/3) y^6`, `TV(R^-3) <= 2 y^6`, and
`v0 W <= 5/S`. That leaf also mechanises the exact-Kepler energy invariant and the non-invariance
of the drop bound (its s.7.1); section 9 re-does the latter for this lemma.

**II. Force and potential** (`b4-s1-excursions-b4-drift-force-mean-recompute`), general masses,
`Rr = R - r >= R/2`, `r <= 2 a_hi =: r_+`:

    |T| <= 2 m3 r/Rr^3,   |T - T0| <= 3 m3 r^2/Rr^4,   |U| <= (3/4) m_tot r^2/Rr^4,
    |Psi*| <= m3 r^2/Rr^3,   |grad_Y Psi*| <= 3 m3 r^2/Rr^4,
    |s'| <= 2 m3 r^2/Rr^3,   |h'| <= (3/4) m_tot r^2 R/Rr^4,
    |Lambda - 1| <= H^2/S + 48 a_hi^2/S^2.

In labelled units (`m_tot = 1`, `Rr >= R/2`, `r <= r_+`): `|T| <= C1 r/R^3`, `|Psi*| <= C4 r^2/R^3`,
`|grad_Y Psi*| <= C5 r^2/R^4`, `|s'| <= C1 r^2/R^3` (**two** powers), `|h'| <= C_h r/R^3`, with
`C1 = 2 m3/s^3`, `s = 1 - theta`. **This is the corrected form** (section 0).

**III. Kepler primitive** (`b4-s1-excursions-explicit-kepler-primitive`). On
`K = {a_lo <= a <= a_hi, 0 <= e <= 1-delta}`, `g = q q^T - Mbar` has a primitive `W` with `L W = g`,
`|W| <= C_W`, `|D_u W| <= C_W'`, `Lip_K(Mbar) <= L_M`; along the true motion
`d/dt W(x(t)) = g + D_u W . T`.

**IV. Averaging remainder H3** (`b4-s1-excursions-b4-drift-h3-one-excursion`). For every excursion
and every `t`: `| |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= 7950 y^5`. Its own arithmetic
(s.7 step 4) gives the refinement `<= (7921 |s0| + 25091 y) y^5` used in section 4.

Every constant above is free of `B`, `v0`, `v_inf`, the outer energy and the duration.

## 3. The energy and axis drifts (exponent 3)

**H1-out.** By input II, `|Lambda - 1| <= H^2/S + 48 a_hi^2/S^2 <= 26 rho^2 y^2`
(`H^2 + 1 <= 26 rho^2`). Hence `Lambda >= 1 - 26 rho^2 y^2 >= 1/2 > 0`: `v` falls strictly, `R` has
at most one turn, each leg is monotone, and input I's case split covers every `v0` and every energy.

**Energy (a).** Along the true motion `eps' = u.T` and `T = grad_q Psi*` (input II), so
`d/dt Psi*(q,Y) = u.T + grad_Y Psi* . V`, and exactly
`eps(t) - eps0 = Psi*(t) - Psi*(0) - int_0^t grad_Y Psi* . V dt'`. With `|Psi*| <= C4 r_+^2 R^-3`,
`|grad_Y Psi*| <= C5 r_+^2 R^-4`, J3 (`|V| <= |v| + |h|/R`), and input I's
`int |v| dt/R^4 <= (2/3) y^6`, `int |h| dt/R^5 <= H y^4 I3 <= H (33/10) y^7`:

    |eps(t) - eps0| <= C_e S^-3,  C_e = 2 C4 r_+^2 + (2/3) C5 r_+^2 = 270 (box).

This is the **exact** identity route (exponent `3`); the crude `|eps'| <= 240/R^3` gives only `3/2`.

**Axis (b).** With `eps = -kappa/(2a)` the exact identity J1, `kappa (a - a0) = 2 a a0 (eps - eps0)`,
plus `a, a0 <= a_hi`, gives `|a(t) - a0| <= 2 a_hi^2 |eps - eps0|/kappa <= C_a S^-3`,
`C_a = 2 a_hi^2 C_e / kappa = 540 a_hi^2 / kappa` (box). **The axis exponent is 3**, the same as the
energy. The task text writes `C_a S^(-3/2)`; since `S^-3 <= S^(-3/2)` this holds a fortiori, and the
sharper `3` is the true exponent (it is the exact identity `r2-g1-drift-pointwise-from-integrals`
uses). `a(t) <= a_hi` is not circular: if `4 a_0 C_e S^-3 <= kappa` then `eps(t) < 0`, so the pair
stays bound and `a(t) <= 2 a(t0)`, i.e. `C_a <= 4 a_0^2 C_e / kappa`, a factor 2 worse, no extra
hypothesis (`S >= 10^12` covers it).

## 4. The spin: upper bound `S^-3/2`, and the two-sided residual `S^-5/2`

**Upper (c).** `s' = q x T`, so by input II (`|s'| <= C1 r^2/R^3`) and J4:

    | |s|(t) - |s0| |  <=  |s(t) - s0|  <=  int_0^t |s'| dt'  <=  CF I3,   CF = C1 r_+^2 = 4 C1 a_hi^2.

With input I, `I3 <= (33/10) y^3`. In the box `CF = 48` (note 87 s.2 quotes `|s'| <= 48/R^3`
directly), so `C_s = (33/10)(48) = 158.4 <= 160`. The integrand `R^-3` is positive, so enlarging
`[t0,t]` only adds: **no cancellation is used and the bound is pointwise in `t`**.

**Two-sided (c').** Input IV gives `|x - A| <= C_H3 y^5`, `x = |s|^2 - |s0|^2`, `C_H3 = 7950`. Put
`|s| = sqrt(|s0|^2 + x) = |s0| + A/(2|s0|) + rho_2` with

    |rho_2| <= |x-A|/(2|s0|) + (|x-A| + |A|)^2/(2|s0|^3),   A/(2|s0|) = (15/2) mu e0^2 G.

Two consistent derivations of the constant (both verified in the program, theorem
`two_sided_residual`, and stated in the md; the first pass's wording used only the flat H3):

* **Sharp (|s0|-scaled) H3.** H3's arithmetic is `|x-A| <= (7921 |s0| + 25091 y) y^5` (sibling
  IV s.7 step 4). Then `|x-A|/(2|s0|) <= (7921/2) y^5 + (25091/2) y^6/|s0|`, and the square term
  `<= (25 y^3)^2 |s0|^2/(2|s0|^3)` (`|A| <= 25 |s0| y^3`). With `|s0| >= y`,
  `(7921/2 + (25091/2 + 625/2) y) y^5 <= 16818.5 y^5 <= 17000 y^5`. So `C_' = 17000`.
* **Flat H3.** With the flat `|x-A| <= 7950 y^5` and the true floor `|s0| >= s_min = 1/5`:
  `|x-A|/(2|s0|) <= 7950 y^5/(2 s_min) = 19875 y^5`, and the square term `<= 338 y^6/s_min < y^5`.
  So `C_' = 20000` also holds. (The flat H3 with only `|s0| >= y` would give the weaker `O(y^4)`;
  `|s0|` is in fact bounded below by the constant `s_min`, not by `y`.)

This is (c'), and it is the statement that makes `3/2` the **only** `S^-3/2` term: what survives
averaging is exactly the secular quadrupole `(15/2) mu e0^2 G`.

## 5. Sharpness: `3/2` attained, `5/2` false

Grant (c') and input I. Take `h0 = 0` (exactly radial) with `c0 = (N0.i)(N0.j) != 0` and a turn
radius `B >= 2S` (such excursions exist: `v0^2 = 3/(2S)` gives a turn at `R = 4S`).

* **Speed cap.** A turn occurs, so `v0^2 <= 2/S + 52/S^2`; J2 gives `v^2 <= v0^2 + 104 y^4`, hence
  `|v| <= 1.52 y` on the whole excursion (and `v0 <= sqrt(2) y`).
* **`I3` lower bound.** On each monotone leg `dt = dR/|v|`; each crosses `[S,2S]`, so
  `I3 >= 2 int_S^{2S} dR/(R^3 . 1.52 y) = 2 (3/8) S^-2/(1.52 y) >= 0.49 y^3`. With input I's upper
  bound, `I3` is of **exact** size `S^(-3/2)`.
* **`G` has the sign of `c0`.** With `h0 = 0`, `|h| <= 60 I3 <= 200 y^3`, so `|N - N0| <= 660 y^4`,
  whence `|(N.i)(N.j) - c0| <= 1320 y^4`; for `m = mu e0^2 |c0| >= 10^6 y^2` the integrand has the
  sign of `c0` everywhere, so `|G| >= 0.49 y^3 (|c0| - 1320 y^4)`.
* **Spin.** By (c'), `| |s|(T) - |s0| | >= (15/2) mu e0^2 |G| - 3*10^5 y^5 >= 3 m y^3` for
  `y <= 10^-6`, `m >= 10^6 y^2` (the remainders are dominated).

So the net change is `>= 3 m S^(-3/2)`, and for any `C` and `S > (C/(3m))^2`,
`C S^(-5/2) < 3 m S^(-3/2)`: no bound `C S^(-5/2)` holds for (c), and the `5/2` of the earlier task
text is **false** for the net change. What holds at `5/2` is exactly the **residual** (c').

## 6. Corollary C, for every `v0` (hand)

**6.1 The exact split.** By J2, `dt/R^3 = dw/(R Lambda)`, so `G(t) = int_0^{w(t)} (N.i)(N.j) dw/(R Lambda)`
and `Q(w) = int_0^w P(z)(F + z F1) dz`. Put `D = G(t) - Q(w(t)) = int_0^w [ (N.i)(N.j)/(R Lambda) - P(F + z F1) ] dz`
and split the integrand, with `A1 + A2 + A3` equal to

    [ (N.i)(N.j) - (F + z F1) ] / (R Lambda),   (F + z F1)(1/R - P)/Lambda,   (F + z F1) P (1/Lambda - 1).

The decomposition is **algebraically exact**, `A1 + A2 + A3 = (N.i)(N.j)/(R Lambda) - P(F + z F1)`
(mechanised: theorem `shift_decomposition_identity`). So no error is introduced by the split itself;
only the three deviations below. Write `w <= W <= (16/5) y`. Since `N = N0 + z D + O(1/S)` and
`|(N.i)(N.j)| <= 1/2` (with `N` unit and `i, j` orthonormal), `|F + z F1| <= 1/2 + O(y^2)`.

**(i) Clock `1/Lambda -> 1`.** `|1/Lambda - 1| <= 27 rho^2 y^2`; `0 <= P <= 1/S = y^2` (concave
profile, positive on `[0,W]`); `int_0^w P dz <= I3(1+o(1)) <= (33/10) y^3` (J6). So
`int |A3| dz <= 27 rho^2 y^2 (1/2)(33/10) y^3 <= 50 rho^2 y^5` (box `<= 50 y^5`).

**(ii) Radial `1/R -> P`.** J7 gives `|1/R - P| <= 135 y^4`; `int_0^w dz = w <= W`; so
`int |A2| dz <= (1/2) 135 y^4 W <= (1/2) 135 (16/5) y^5 = 216 y^5 <= 500 y^5`.

**(iii) Angle `(N.i)(N.j) -> F + z F1`.** J8 gives `|a(z)| <= C_N y^2`, `a := N - N0 - z D`; the
difference is `z^2 (D.i)(D.j) + (X + z D_i) a_j + (Y1 + z D_j) a_i + a_i a_j`, bounded by
`4000 y^2` (box). With `int_0^w dz/R = int Lambda dt/R^3 <= (33/10) y^3`, `int |A1| dz <= 14000 y^5`.

**J7 derived.** `d(1/R)/dw = -(v0-w)/Lambda`; `P(w) = 1/S - v0 w + w^2/2` is the exact-Kepler
`1/R(w)` (from `v^2 = v0^2 + 2(1/R - 1/S)`); the two differ by `int (1/Lambda - 1) d(1/R)`, which is
`<= 27 y^2 . TV(1/R) <= 27 y^2 . 2/S = 54 y^4 <= 135 y^4`.

**J8 derived.** `dN/dw = (h x N)/Lambda`, so
`N - N0 - w D = int_0^w [(h x N)(1/Lambda - 1) + (h - h0) x N + h0 x (N - N0)] dz`. By input II
`|h - h0| <= C_h r_+ I3`, `|N - N0| <= |h| I2` (J3 integrated); with `|h| <= 5 rho`,
`|1/Lambda - 1| <= 27 rho^2 y^2` and `int_0^w dz <= W`:

    |N - N0 - w D| <= W [135 rho^3 y^2 + C_h r_+ I3 + 25 rho^2 I2] <= C_N y^2,  C_N <= 4000 (box).

**Assembly.** `|D| <= int (|A1|+|A2|+|A3|) dz <= 14550 y^5`; `A - 15 mu |s0| e0^2 Q = 15 mu |s0| e0^2 D`
and `15 mu |s0| e0^2 <= 15`, so
`|A - 15 mu |s0| e0^2 Q(w)| <= 15 . 14550 y^5 = 218250 y^5 <= 2.2*10^5 S^(-5/2)`. This is Corollary
C, for **every** `v0` (the only `v0`-dependence is `v0 W <= 5/S` and `W <= (16/5) y`, both from
input I for every `v0`) — and, unlike note 87 s.4, with no restriction on `v0`. The endpoint
matching of note 87 s.4 is **not** used: the statement is at every `t`, i.e. for every `w(t)`.

**Dependency (the correction of s.0.2).** Corollary C uses J2 (substitution), J4-style positivity,
J6, J7, J8 (needs input II's `|h'|` bound) and input I. It uses **neither H3 nor the primitive W**.

## 7. Uniformity in `B, v0, v_inf`, the duration and the trip index

Every constant in sections 3-6 (`2, 16/5, 33/10, 2/3, 5, 26, 27, 135, 4000, 14550`, and the force
constants `C1, C4, C5, C_h`, `C_W, C_W', L_M`, `C_H3`) is independent of the apogee `B`, `v0`,
`v_inf` and the elapsed time. The only `t`-dependence is the explicit `w(t)` (and the `G(t)`, `A(t)`
built from it); the moments `I2, I3, I4` and `W` are bounded by the total clock drop, at most
`(16/5) y` whatever the apogee, launch speed and outer energy (input I). Hence
`C_e = C_e(kappa; mu, r_+, 1/delta, rho)`, `C_a = 2 a_hi^2 C_e/kappa`, `C_s = (33/5) C1 a_hi^2`,
`C_' = C_'(...)`, `C_C = O(rho^2)`, each an explicit nondecreasing function of those data, with
threshold `S*(rho) = 10^12 rho^2`. The box fixes the numbers, not the exponents or the independence.

**The vector form at `e0 = 0`.** At `e0 = 0` the axes `i = b0/e0` are undefined, but the leading term
is polynomial in `b0, s0`: `|s0| e0^2 (N.i)(N.j) = (N.b0)(N.(s0 x b0))`, which vanishes at `e0 = 0`.
So (c') and Corollary C hold for all `e0 in [0,1)` with no division by `e0`.

## 8. Interface to H, and to M1 / core c1

**Interface to H (stated, not used).** None. DR and Corollary C are single-excursion estimates in
the sense of note 87 (H3); they make no appeal to the polar band or to H1-H7, and no H leaf depends
on them. H3 (`b4-s1-excursions-b4-drift-h3-one-excursion` s.9) states the same.

**Interface to M1 / core c1 (stated, not used).** The one-trip loss and threshold (r2 as the named
`sorry` of `r2-g1-drift-uniform-S-star`) are assembled in `b4-s1-excursions-repair-dr-uniform`,
which uses exactly the (a)/(b)/(c) of this lemma. That loss is a fixed `C_L S^(-3/2)` per trip and
does not shrink with the trip index, so the sum over trips diverges and a fresh margin is needed at
every launch: node M1 / `m1o-no-summable-shortcut`, verdict in `CORE-c1-drift.md` s.1. That is not
this lemma. This file is the one-excursion drift alone.

## 9. The precise obstruction to strict closure, mechanised

Strict closure requires no read-only join. DR is an estimate about the flow of an ODE, and its proof
must **integrate a first integral along the flow**: the outer energy identity `d(v^2/2) = Lambda d(1/R)`
(input I), the exact `eps - Psi*` identity (a), the torque primitive `g = dW/dt - D_u W.T` integrated
by parts (H3), and, for the sharp `3/2`, the two-sided H3. The obstruction is local, and the program
makes it **checkable** rather than asserted:

* **`kepler_energy_integral_is_kept`.** chemlean *does* prove the exact-Kepler specific energy
  `v^2/2 - 1/R` is a genuine forward invariant (via `lasts`); so the conservation half of input I is
  certified, not joined.
* **`the_drop_never_decreases`.** `w = v0 - v` never falls (`w' = 1/R^2 > 0`). Hence `w <= C y` is
  **not** a forward invariant, and `lasts` cannot reach it; the bound is reached only a priori, by
  integrating the invariant. The same holds for the spin drift, whose accumulator `int |s'|` only
  grows. `lasts`, `reaches`, `settles`, `repeats` are the only motion rules, and none produces an
  a-priori bound over an unbounded excursion (input I's s.7.3 enumerates them).
* **`two_identities_alone_need_a_lambda`.** With `Lambda = L` constant the identities give a drop
  constant `sqrt(2 L)`, unbounded in `L = sup Lambda`; so H1-out (`|Lambda - 1| <= 26/S`) is
  load-bearing, not a convenience. The sibling found the same fact.

Therefore the one missing ingredient is a **single proof rule** — "integrate a stated first integral
over an interval, with a bounded-variation remainder" — whose absence is a property of the present
chemlean language, not a gap in the mathematics and not a missing case. Adding it is a chemlean pull
request (out of scope; repo rules). Until then, the four named `sorry`s of the S1 chain
(`averaging_remainder_note_87_section_3`, `compact_primitive_W`, `note87_force_bounds_H1`,
`quartic_equals_true_integral`) are discharged by inputs I-IV (this file supplies IV's role and
Corollary C directly), and the chain rests on the read-only joins J1-J8 and H1-out — each a standard
analytic fact proved in place in a cited leaf, none a note constant, none a `sorry`.

## 10. Program and exact results

`three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.chem.py` checks, as exact
rational/polynomial arithmetic: the axis identity and the `eps -> a` constant `540 a_hi^2`; the
**corrected** spin-force bound `|s'| <= C1 r_+^2/R^3` and `CF = 4 C1 a_hi^2`; the spin upper bound
`(33/10)(48) = 158.4 <= 160`; the two-sided residual constant `17000`; the sharpness arithmetic
(`5/2` false, `3/2` attained, the `I3` lower constant `0.49`); the **exact Corollary-C split**
`A1 + A2 + A3 = (N.i)(N.j)/(R Lambda) - P(F + z F1)`; the three pieces `50, 500, 14000` and the total
`15 . 14550 = 218250 <= 2.2*10^5`; the radial and angular deviations J7 and J8; the exponent
bookkeeping `y^6 <= y^3`; and the **mechanised obstruction** (the dropping/monotone facts). It has
**no `sorry`**.

    $ uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.chem.py
    drift with true exponents and Corollary C: scalar algebra and the obstruction checked
    three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.chem.py: ok (27 theorems; resting 25 on assumptions)

    $ uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.chem.py
    drift with true exponents and Corollary C: scalar algebra and the obstruction checked
    three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.chem.py: ok (27 theorems; resting 25 on assumptions)

`--sorries` lists **no** `sorry`: no theorem rests on one (the 25 "assumptions" are the `given`
ranges of the scalar theorems, or the `throughout`/`lasts` bounds). `uv run ruff check` ->
`All checks passed!`; `uv run ruff format --check` -> `1 file already formatted`. Dependency
programs re-run to confirm no `sorry`: `b4-s1-excursions-b4-drift-h3-one-excursion` ok (21
theorems), `b4-s1-excursions-b4-drift-force-mean-recompute` ok (45), `b4-s1-excursions-b4-drift-outer-integrals-uniform`
ok (24), `b4-s1-excursions-explicit-kepler-primitive` ok (15). No float run supports any claim.

## 11. Files

This leaf: `three_bodies/leaves/b4-s1-excursions-b4-drift-dr-uniform-exponent.{md,chem.py}`.
Inputs: `b4-s1-excursions-b4-drift-h3-one-excursion`, `b4-s1-excursions-b4-drift-force-mean-recompute`,
`b4-s1-excursions-explicit-kepler-primitive`, `b4-s1-excursions-b4-drift-outer-integrals-uniform`.
Related and superseded/corrected: `b4-s1-excursions-repair-dr-uniform` (same `CF` correction; r2
assembly), `b4-s1-excursions-sharp-drift-constants`, `b4-s1-excursions-dr-uniform`,
`r2-g1-drift-pointwise-from-integrals`, `r2-g1-drift-true-exponent-sharp`,
`r2-g1-drift-uniform-S-star`.
