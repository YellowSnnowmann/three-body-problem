# b4-s1-excursions-repair-h3-remainder: the H3 averaging remainder for one excursion

Serves node S1 (inner passages during an excursion), group `s1-excursions`. Kind: repair /
new-math. Program: `b4-s1-excursions-repair-h3-remainder.chem.py` — `uv run chemlean` reports
`ok (22 theorems; resting 15 on assumptions)`; `--sorries` reports the same, with **no `sorry`**.

**Covers residual `s1-excursions-r3` (H3).**

**What this pass does, and what it repairs.** It proves H3 for one excursion with an explicit
constant, by the integration-by-parts method of
[`r2-g1-drift-averaging-remainder-h3`](r2-g1-drift-averaging-remainder-h3.md), but with **two
repairs** to the first attempt:

1. **The outer clock is corrected.** The first attempt wrote `W = v0 - v <= (3/2) y` "for every
   `v0` ... in all three cases". That is wrong: it is only the *no-turn* case. On a turn-and-return
   leg the speed drop is `W = v0 + |v| <= 2.84 y`. The true uniform bound is `W <= (16/5) y`, and
   it still gives `I_2 <= (33/10) y`. The proof and the program use `(16/5) y`; the final constant
   is unchanged. (This is the same repair
   [`b4-s1-excursions-b4-drift-h3-one-excursion`](b4-s1-excursions-b4-drift-h3-one-excursion.md)
   makes.)
2. **The primitive is the explicit algebraic one.** The first attempt used the compact primitive
   `W` and its constant `C_W'`, which is a Gronwall bound `M_Phi = exp(Lambda_w P_max)` — finite but
   astronomically large and never evaluated. This pass uses the **algebraic Kepler primitive**
   `W1 = a^(3/2) P/sqrt(M1)` of
   [`b4-s1-excursions-repair-source-inputs`](b4-s1-excursions-repair-source-inputs.md) §7, a
   polynomial in the inner state with `|W1| <= 227` and derivative defect `d1/R^3 <= 268800/R^3`.
   **No `exp` and no Gronwall constant enters**, so `C` is a short explicit rational and the open
   point "`C_W'` not evaluated" of the first pass is resolved.

It thereby discharges the `s1-spin` named sorry `averaging_remainder_note_87_section_3` (r3): the
`10^5` of note 87 becomes the explicit `C = 7950`, and the force bounds H1 are the re-derived ones
of source-inputs §4-§6. `r2-g1`'s sorry `compact_primitive_W` is *replaced* by the algebraic
primitive `W1` (source-inputs §7), which is a polynomial identity along the Kepler flow (Input C),
not a compactness/Gronwall argument.

**Status: proved-conditional. `strict_closed = false`.** The hand proof is complete — every step is
shown, there is **no `sorry`, no open reduction and no missing case**, and every scalar line is
machine-checked. It is **not strictly closed**, and is labelled conditional, because it rests on
joins the program cannot check (§6): the equations of motion in Jacobi variables (J1), elementary
vector algebra and one integration by parts (J2-J3), and the reading-dependency J4-J8 on the proved
siblings source-inputs and s1-spin / b4-drift-h3-one-excursion. §7 gives the precise obstruction.

## 1. Sources, with read/quoted status

| Source | Read? | Used for |
| --- | --- | --- |
| `r2-g1-drift-averaging-remainder-h3.md` | **read in full** | the integration-by-parts proof of H3, its four terms, the outer clock Lemma I |
| `b4-s1-excursions-repair-source-inputs.md` (§0, §4-§8, §10) | **read in full** | the algebraic primitive `W1`, `\|W1\| <= 227`, `d1 <= 420 a^{7/2} delta/sqrt(kappa)`, the `M` bounds, the re-derived H1/H2 |
| `b4-s1-excursions-sharp-drift-constants.md` (§2-§5, §7-§9) | **read in full** | the matched H3 statement `7950 y^5`, the `H`-monotone height `rho`, the `e0 = 0` vector form |
| `s1-spin-and-energy-drift-whole-excursion.md` (§0-§4) | **read in full** | H1-H3, Lemma I, the bootstrap, the sorry `averaging_remainder_note_87_section_3` |
| `b4-s1-excursions-b4-drift-h3-one-excursion.md` | **read in full** | the second pass on the same lemma; the corrected clock `W <= (16/5) y`; no gap found |
| `notes/87-b-grazing.md` (§1-§4) | **read in full** | the original force bounds and the averaging (H3) |
| `LEAF_B.md` (S1 row), `CONTINUE.md`, `B-NONH-AUDIT.md` §3, `CORE-c1-drift.md` | **read** | the residual index `s1-excursions-r3`, the S1 obligation, the c1 boundary |
| `notes/18-b-kepler-mean.md` | **quoted only, via source-inputs** | the mean tensor `M` and primitive `W1`; source-inputs re-derives both, so nothing rests on the note |

No external paper is used. No float run supports any claim; every number is exact rational.

## 2. Statement

Normalised units (`a0 = 1`, `G` times total mass `= 1`): `kappa = M1 in [1/4, 1)` is the inner mass
fraction, `mu = 1 - kappa`; inner pair `q, u` (`r = |q|`, `s = q x u`,
`eps = |u|^2/2 - kappa/r = -kappa/(2a)`, `b = u x s/kappa - q/r`, `e = |b|`); far body `Y, V`
(`R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x V`). Launch axes `i = b0/e0`, `k = s0/|s0|`, `j = k x i`.
Let `y = S^(-1/2)`, so `1/S = y^2`, `S^(-5/2) = y^5`, and `S >= 10^12` is `y <= 10^-6`. Let
`rho = max(1, (H+1)/5)`, so `|h| <= 5 rho` and `rho y <= 10^-6`. Put
`G(t) = int_0^t (N.i)(N.j) dt'/R^3` along the true outer motion.

**Range.** `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S = R0 >= 10^12`, `v0 >= 0` **arbitrary**; no
hypothesis on the outer energy.

**Excursion.** From `R = S` outward, until the first return of `R` to `S`, or for all time. This
includes a bound orbit of any apogee `B`, a parabola, and a hyperbola with any `v_inf`.

**Lemma (H3, one excursion).** There is a constant `C`, depending only on the mass ratios and on
kappa's range, such that for every such excursion and every `t` on it

    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) |  <=  C S^(-5/2).                       (H3)

`C` does not depend on the apogee `B`, on the launch speed `v0`, on `v_inf`, or on the duration.
Explicitly (§5) `C = 7950` at the range above.

**Hypotheses H1** (note 87 §2, re-derived in source-inputs §4-§6). While `R >= S` and
`1/2 <= a <= 2`, `1/20 <= e <= 19/20`, `|h| <= 5 rho`:

    q'' = -kappa q/r^3 + T,   T = T0 + T1,   T0 = mu (3 N N^T - Id) q/R^3,
    |T| <= 12/R^3,   |T1| <= 300/R^4,   |s'| <= 48/R^3,   |h'| <= 60/R^3,
    |eps'| <= 240/R^3,   |b'| <= 7680/R^3,   R'' = -Lambda/R^2,   |Lambda - 1| <= 26 rho^2 y^2,
    r <= 4,   Rr = R - r >= R/2.

The first-failure bootstrap (s1-spin §3; re-stated in b4-drift-h3-one-excursion §4) shows no bound
can be the first to fail: `|h - h0| <= 60 I3 <= 200 y^3`, `|b - b0| <= 7680 I3 <= 2.6e4 y^3`,
`|eps - eps0| <= 240 I3`, all `<<` the margins once `S >= 10^12`. So H1 holds on the whole
excursion, and the pair stays inner-nearest (other gaps `>= R - 4`).

## 3. Joins made by hand or by reading (no program checks these)

- **J1 (textbook, hand).** The Newtonian equations in Jacobi variables; `eps = -kappa/(2a)`;
  `b = u x s/kappa - q/r`, `e = |b|`, `|s|^2 = kappa a (1-e^2)`.
- **J2 (hand algebra).** `q x T0 = B[q q^T]` with `B[Q] = (3 mu/R^3)(Q N) x N`; `V = v N + (h x N)/R`,
  hence `|N'| = |h|/R^2` **exactly**; `d(v^2/2) = Lambda d(1/R)`.
- **J3 (hand, calculus).** With `g = q q^T - M(x)` and `W1` the algebraic primitive,
  `g = (W1)' - D1` with `D1 = W1' - g = D_u W1 . T` (the total derivative along the true flow), so
  `int B[g] dt = [B[W1]]_0^t - int B'[W1] dt - int B[D1] dt` (`B'` = `dB/dt` holding the tensor
  argument fixed).
- **J4 (reading, source-inputs §7).** The algebraic primitive `W1 = a^(3/2) P/sqrt(M1)` (`P` the
  fourth-degree polynomial of note 18), a polynomial in the inner state with `W1' = q q^T - M`
  along the **Kepler** flow and `|W1| <= 10 a^(7/2)/sqrt(kappa) <= 227` on `K`. No compactness and
  no Gronwall factor.
- **J5 (reading, source-inputs §7).** Under the tide `|W1' - (q q^T - M)| <= 420 a^(7/2) delta /
  sqrt(kappa)` with `delta = 5 mu a^(3/2)/(sqrt(kappa) R^3)`, i.e. `|D1| <= d1/R^3`,
  `d1 = 2100 mu a_hi^5/kappa <= 268800`.
- **J6 (reading + hand, source-inputs §7).** `M` is Lipschitz on `K`: `|d_a M| <= 8.48`,
  `|d_b M| <= 21.6`, `|d_s M| <= 80`; with the element rates of H1 this gives
  `|d/dt M(x(t))| <= (8.48*7680 + 21.6*7680 + 80*48)/R^3 <= 234855/R^3`.
- **J7 (reading, source-inputs §4-§6).** The force bounds H1 with the constants `12, 300, 48, 60,
  240, 7680, 26`, re-derived there by Taylor with integral remainder and machine-checked.
- **J8 (reading + hand, s1-spin §2, b4-drift-h3-one-excursion §5).** The outer clock: `W <= (16/5) y`
  for every `v0` and every energy, `I2 <= (33/10) y`, `I3 <= (33/10) y^3`, `I4 <= (33/10) y^5`,
  `int |v| dt/R^4 <= (2/3) y^6`, `int dt/R^5 <= (33/10) y^7`, `TV(R^-3) <= 2 y^6`; uniform in
  `B`, `v0`, `v_inf`, duration.

## 4. The outer clock, uniform in the excursion (J8, re-stated and corrected)

`Lambda >= 1 - 26 rho^2 y^2 > 0`, so `v' = -Lambda/R^2 < 0`: `v` falls strictly and `R` turns at
most once, so each leg is monotone. From `(v^2/2)' = Lambda d(1/R)` (J2), on `[0,t]`

    |v^2 - v0^2 - 2(1/R - 1/S)| <= 4 * 26 rho^2 y^4 = 104 rho^2 y^4,

the variation of `1/R` being at most `2/S` per excursion. Two cases cover everything.

- **No turn.** `v >= 0` throughout; `W = v0 - v_inf` and `W (v0 + v_inf) = v0^2 - v_inf^2 <= 2 y^2 +
  52 rho^2 y^4`. With `W <= v0` this gives `W^2 <= W v0 <= 2 y^2 + 52 rho^2 y^4 <= (8/5 y)^2`
  (`52 rho^2 y^2 <= 52 * 10^-12 << 14/25`), so `W <= (8/5) y`. A fast launch has small `W`; a slow one
  has small `v0`.
- **Turn, then return to `S` (or read early).** At the turn `v = 0`, so `v0^2 <= 2 y^2 + 52 rho^2
  y^4`. On the leg, `R(t) >= S` and `v(t)^2 <= v0^2 + 2/S + 104 rho^2 y^4 <= 2 y^2 + 156 rho^2 y^4`.
  So `(v0 + |v|)^2 <= 2 v0^2 + 2 v^2 <= 8 y^2 + 416 rho^2 y^4 <= (16/5 y)^2`, and
  `W = v0 + |v| <= (16/5) y`.

Hence `W <= (16/5) y` in every case. Then `dt/R^2 = dw/Lambda` gives `I2 <= (16/5) y / (1 - 26 rho^2
y^2) <= (33/10) y`; `R >= S` gives `I_k <= S^-(k-2) I2`, so `I3 <= (33/10) y^3`, `I4 <= (33/10) y^5`,
and `int dt/R^5 <= S^-3 I2 <= (33/10) y^7`. On a monotone leg `|v| dt = |dR|`, so
`int |v| dt/R^4 <= 2/(3 S^3) = (2/3) y^6`. **No dependence on `B`, `v0`, `v_inf`, or the duration
appears.** This is Lemma I of the s1-spin leaf; the `(3/2) y` of the first attempt is only its
no-turn branch.

## 5. Proof of (H3)

Everything is on the excursion, with H1, the outer clock and the bootstrap in force. Write
`B[Q] = (3 mu/R^3)(Q N) x N`, `T = T0 + T1`, `M(x) = <q q^T>` (the Kepler mean), `M0 = M(x(0))`.
Since `s' = q x T` and `q x T0 = B[q q^T]` (J2),

    Delta s := s(t) - s0 = int_0^t B[q q^T] dt' + int_0^t q x T1 dt'.                       (5.1)

**Step 1, octupole and higher.** `|q x T1| <= r |T1| <= 4 * 300/R^4`, so (J8)

    |int q x T1 dt| <= 1200 I4 <= 1200 * (33/10) y^5 = 3960 y^5.

**Step 2, the quadrupole, integrated by parts with the algebraic primitive.** `q q^T = M(x(t)) + g`.
By J3, `int B[g] dt = [B[W1]]_0^t - int B'[W1] dt - int B[D1] dt`. Each piece:

- *Boundary.* `|B[W1]| <= 3 mu R^-3 |W1| <= 3 mu C1 y^6`, `C1 <= 227`; two ends give
  `| [B[W1]] | <= 6 mu C1 y^6 <= 6 * 227 y^6 <= 2724 * 10^-6 y^5` (J4, `mu <= 1`, `y <= 10^-6`).
- *Weight.* `B'` differentiates `R^-3` (giving `3 |v| R^-4`) and `N` twice (`|N'| = |h|/R^2 <= 5 rho
  /R^2`, J2), so `|B'[W1]| <= 3 mu C1 (3 |v| R^-4 + 10 rho R^-5)`. Then (J8)
  `int |B'[W1]| dt <= 3 mu C1 (3*(2/3) y^6 + 10 rho * (33/10) y^7) = 3 mu C1 (2 y^6 + 33 rho y^7)
  <= 681 (2 * 10^-6 + 33 * 10^-12) y^5`. **No bound on `|V|` and no hypothesis (V) is used:** `|v|`
  enters only as `|dR|`.
- *Correction.* `|B[D1]| <= (3 mu/R^3) d1 R^-3 = 3 mu d1 R^-6`, so `int <= 3 mu d1 S^-4 I2 <=
  9.9 d1 y^9 <= 3 * 268800 * (33/10) * 10^-24 y^5` (J5, J8).

Hence `int B[g] dt = O(y^5)`, and by (5.1)

    Delta s = int_0^t B[M(x(t'))] dt' + E1,   |E1| <= C_{E1} y^5,

with `C_{E1} = 3960 + 2724*10^-6 + 681(2*10^-6 + 33*10^-12) + 3*268800*(33/10)*10^-24`.

**Step 3, freezing the elements.** `M` depends on `x` through the elements `(a, b, s)`, with the
partial bounds of J6; the elements drift at `|a'| <= 2 a^2 |eps'|/kappa <= 7680/R^3`,
`|b'| <= 7680/R^3`, `|s'| <= 48/R^3` (H1). So `|d/dt M(x(t))| <= 234855/R^3`, giving
`|M(x(t)) - M0| <= 234855 I3` and, by `|B[Q]| <= 3 mu R^-3 |Q|`,

    |int B[M(x) - M0] dt| <= 3 * 234855 * I3^2 <= 3 * 234855 * (33/10)^2 * 10^-6 y^5
                          = 7.673 y^5.                                                      (5.2)

So `Delta s = int B[M0] dt + E2`, with `|E2| <= C_{E2} y^5`, `C_{E2} = C_{E1} + 7.673`.

**Step 4, the surviving term is `G`, and assemble.** In the launch axes (`k = s0/|s0|`, `M0` has
diagonal moments `alpha = 1/2 + 2 e0^2` and `beta = (1 - e0^2)/2`),

    s0 . (M0 N) x N = (alpha - beta)(N.i)(N.j) |s0| = (5/2) e0^2 |s0| (N.i)(N.j),

so `2 s0 . int B[M0] dt = 2 * 3 mu * (5/2) e0^2 |s0| G(t) = 15 mu |s0| e0^2 G(t)`. Finally
`|s|^2 - |s0|^2 = 2 s0 . Delta s + |Delta s|^2`, and `|Delta s| <= 48 I3 <= 48 * (33/10) y^3`, so
`|Delta s|^2 <= (48 * 33/10)^2 y^6 = 25090.56 y^6 <= 25100 * 10^-6 y^5`. With `|s0| <= 1`,

    | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= 2 C_{E2} y^5 + 25100 * 10^-6 y^5
                                                 = 7935.38 y^5 <= 7950 y^5.                QED

## 6. The constant `C`, and why it is explicit and small

    C = 2 ( 3960 + 2724*10^-6 + 681(2*10^-6 + 33*10^-12) + 3*268800*(33/10)*10^-24
            + 3*234855*(33/10)^2 * 10^-6 ) + 25100*10^-6 = 7935.38 <= 7950.

Every constant in it is an explicit finite function of the masses and of kappa's range only:

- `C1 = 10 a_hi^(7/2)/sqrt(kappa) <= 10 * (283/25) * 2 = 226.4 <= 227` (J4; `a_hi <= 2`,
  `kappa >= 1/4`, and `2^(7/2) <= 283/25` since `(283/25)^2 = 80089/625 >= 128`; machine-checked
  `c_w1_bound`).
- `d1 = 2100 mu a_hi^5/kappa <= 2100 * 1 * 32 * 4 = 268800` (J5; machine-checked `d_one_bound`).
- `Mrate = 8.48*7680 + 21.6*7680 + 80*48 = 234854.4 <= 234855` (J6; machine-checked
  `element_rate_weighted`, with the partial bounds of `lipschitz_M_explicit`).
- the H1 force constants `12, 300, 48, 60, 240, 7680, 26` of source-inputs §4-§6.

**No `exp`, no `log`, no Gronwall factor appears.** The first attempt's constant was
`178199 + 237.6 C_W' + 1006760 L_M` with `C_W'` a Gronwall bound `exp(Lambda_w P_max)` of size about
`10^(2*10^6)`. The algebraic primitive removes it entirely; `C = 7950` is the same order as the
matched constant of [`b4-s1-excursions-sharp-drift-constants`](b4-s1-excursions-sharp-drift-constants.md)
§5, which this leaf now supplies the primitive and force inputs for.

**The constant is deliberately crude; the exponent is sharp.** The two genuine `y^5` terms are the
octupole `2*3960 = 7920` and (through the `2 s0 .` factor) the squared increment; the boundary,
weight, correction and freezing terms are `y^6`, `y^7`, `y^9` and contribute `15.4` in total. The
exponent `5/2` is the true order of the octupole torque; it is attained, and `5/2` is false for the
*net* change (sharp-drift-constants §9).

## 7. What is shown, what is joined, what is open

**Shown (hand; every scalar line machine-checked in the program, no `sorry`).** (H3) with the
explicit `C = 7950`, valid for one excursion with **any** launch speed `v0 >= 0`, **any** outer
energy (bound, parabolic or hyperbolic), **any** duration, and **any** apogee `B`; the term-by-term
budget (octupole `3960`, boundary `2724*10^-6`, weight `681(2*10^-6 + 33*10^-12)`,
correction `~2.7*10^-18`, freezing `7.673`, squared `25100*10^-6`, in `y^5` units); the corrected
outer clock `W <= (16/5) y`; the explicit `C1 <= 227`, `d1 <= 268800`, `Mrate <= 234855`.

**Joined (no program checks these).** J1-J8 of §3. J4-J8 are results of source-inputs and of the
s1-spin leaf / b4-drift-h3-one-excursion, taken by reading. J1-J3 are elementary calculus and
algebra.

**Discharged / replaced.** `r2-g1-drift-averaging-remainder-h3`'s sorry `note87_force_bounds_H1`
(now the re-derived H1 of source-inputs §4-§6, conditional only on Input C) and its sorry
`compact_primitive_W` (now the **algebraic** primitive `W1` of source-inputs §7, a polynomial
identity, no compactness and no Gronwall); and the s1-spin sorry
`averaging_remainder_note_87_section_3` (its `10^5` becomes `C = 7950`).

**Precise obstruction to strict closure.** `strict_closed` requires no read-only join. H3 is an
integral identity over the flow of an ODE: its proof must (i) take the equations of motion in Jacobi
variables (J1), (ii) use vector algebra and the fundamental theorem of calculus with one integration
by parts along the flow (J2-J3), and (iii) use Taylor's theorem with integral remainder and the
Kepler substitution behind `W1`, `d1` and H1 (J4-J7). chemlean proves polynomial identities and
rational inequalities over finitely many unknowns; it has no reals beyond the rationals, no vectors,
no matrices, no integrals or limits, and no term for the flow of an ODE (`exp` and `log` of an
unknown are not in its language; see its spec). There is no finitely checkable certificate for J1-J3
in the present language, so **no strictly closed proof of H3 exists under it**. This is not a gap in
the mathematics: it is why the sibling analytic leaves (source-inputs, b4-drift-h3-one-excursion)
are also `proved` with `strict_closed = false`.

**Open / not claimed.**
- The **sign** or mean of the averaged torque `A(t) = 15 mu |s0| e0^2 G(t)` (the hit decision
  `J(t) > 0`, note 87 §7-§8) is a separate step; H3 is an absolute-value bound and does not need it.
- Heights `|h| > 5`: the box is `|h0| <= 4`; a general height `H` needs `rho = max(1,(H+1)/5)` and
  the larger threshold `S*(H) = 10^12 rho^2` (sharp-drift-constants §7). The proof and the constant
  carry this with no change beyond `rho y <= 10^-6`.
- The `e0 -> 1` end: the constant degrades through `|s0| >= 1/10`; this is a limit of the method,
  not a counterexample.
- Nothing here is summed over trips: `C y^5` per excursion is the per-trip loss, and its
  accumulation is the separate problem `c1-drift` (CORE-c1).
- **Interface to H.** None. This leaf uses no H leaf, and no H leaf uses it.

## 8. Files

`three_bodies/leaves/b4-s1-excursions-repair-h3-remainder.chem.py` (runs; 22 theorems, no `sorry`;
resting on 15 assumptions, the scalar `given` boxes). Related: `r2-g1-drift-averaging-remainder-h3`,
`b4-s1-excursions-repair-source-inputs`, `b4-s1-excursions-sharp-drift-constants`,
`s1-spin-and-energy-drift-whole-excursion`, `b4-s1-excursions-b4-drift-h3-one-excursion`.
