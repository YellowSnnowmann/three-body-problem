# b4-s1-excursions-repair-pointwise-inputs-and-exponent

Group `s1-excursions`, node S1 (inner passages during an excursion). Kind: repair. Inventory
residuals: **s1-excursions-r17** ("pointwise inputs") and **s1-excursions-r18** ("Theorem B /
Lemma I inputs") of `B-NONH-AUDIT.md` section 3.

**Status: proved-conditional. `strict_closed = false`.** The pointwise drift DR and the sharp
spin exponent `3/2` are proved here from exactly **two** inputs, both outside chemlean's
language. This replaces the earlier version of this leaf, which cited **five** sibling leaves
and left their proofs unread. The five inputs (H1/H2, Lemma I, Theorem A, Theorem B/H3) are now
re-derived in sections 3 to 6 from Input C and Input O below; the join set drops from five to
two. Section 7 gives the precise obstruction; the one piece of it chemlean can host, the
exact-Kepler conservation, is mechanised in the program (`lasts`), so it is *shown*, not read.

Claim: the pointwise spin-drift exponent is exactly `3/2`, **attained** (`| |s|(T) - |s|(0) | >=
3 m S^(-3/2)`), and `5/2` is **false**. Every scalar step is checked in
`b4-s1-excursions-repair-pointwise-inputs-and-exponent.chem.py`, with no `sorry`.

## 1. Setting and the exact hypotheses

Normalised units of note 87 section 1: `a0 = 1`, `G` times total mass `= 1`, `kappa = M1` in
`[1/4, 1)`, `mu = 1 - kappa`, `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S = R0 >= S* = 10^12`. Write
`y = S^(-1/2)`, so `S^(-3/2) = y^3`, `S^-3 = y^6`, and `y <= 10^-6`. Inner pair `q, u`
(`r = |q|`, `eps = |u|^2/2 - kappa/r`, `e`, `s = q x u`, `b = u x s/kappa - q/r`); far body
`Y, V` (`R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x V`). Launch axes `i = b0/e0`, `k = s0/|s0|`,
`j = k x i`, `c0 = (N0.i)(N0.j)`, and `G(t) = int_0^t (N.i)(N.j) dt/R^3`.

**Excursion.** Start at `R = S`, `v0 >= 0`. Run until the first time `T` of return of `R` to `S`
from above, or for all `t >= 0` if it does not. `R >= S` on the whole interval. No hypothesis on
`v0`, on the outer energy, or on the turn radius `B = max R`.

**DR (pointwise).** For **every** `t` on the excursion,

```
(a) |eps(t) - eps(0)|  <= 270 S^-3,
(b) |a(t) - a(0)|      <= 540 a_hi^2 S^-3 / kappa   when a <= a_hi,
(c) | |s|(t) - |s|(0)| <= 160 S^(-3/2).
```

Constants free of `B`, `v0`, the outer energy and the duration. DR is read under NOHIT on
`[t0, t1]` (the pair stays nearest). The sup form follows from the pointwise form by section 6,
`sup_from_pointwise`: every integrand is a positive function of `R`.

## 2. The reduction: two irreducible inputs

The five named `sorry`s the two drift leaves left open
(`tide_bounds_H1_H2`, `outer_integral_I2`, `energy_drift_A`, `theorem_B_two_sided_input`,
`lemma_I_inputs`) all follow from two inputs. Nothing else is used.

**Input C (multivariable calculus).** For a `C^3` map on an open set of `R^n`: the chain rule and
product rule, the fundamental theorem of calculus on a segment, and Taylor's theorem with
integral remainder, `f(x+h) = f(x) + Df(x)h + int_0^1 (1-t) D^2 f(x+th)[h,h] dt`, the next order
carrying `(1/2) D^2 f(x)[h,h]` and `int_0^1 (1-t)^2 D^3 f(x+th)[h,h,h] dt`. Instantiated at
`F(z) = z/|z|^3` on `{z != 0}` this gives the derivative norms
`||DF|| = 2/rho^3`, `|D^2 F[h,h]| <= 6|h|^2/rho^4`, `|D^3 F[h,h,h]| <= 24|h|^3/rho^5`, the tidal
bounds H1/H2, and the outer energy identity `d(v^2/2) = Lambda d(1/R)` with its bounded-variation
remainder.

**Input O (Kepler-flow regularity).** On `Omega = {negative Kepler energy, s != 0}` the Kepler
flow is complete, `C^infinity` in `(state, time)`, and periodic with a `C^infinity` period
`P = 2 pi sqrt(a^3/kappa)`. This gives the compact bounded primitive `W`, `L W = q q^T - M`, the
mean tensor `M`, and the corrector `W1` — i.e. the averaging remainder H3.

The first failure bootstrap (which keeps the element bounds `.5 <= a <= 2`, `.05 <= e <= .95`,
`|h| <= 5`, so C and O apply all along) needs only H1 and Lemma I: `|h - h0| <= 60 I3 <= 200 y^3`,
`|b - b0| <= 7680 I3 <= 3*10^-14`, `|eps - eps0| <= 240 I3 <= 800 y^3`, all far inside the bounds,
so no first failure happens. Hence C and O hold on the whole excursion.

## 3. Input (1): the tide bounds H1/H2

**Claim.** While `R >= S` and the element bounds hold: `q'' = -kappa q/r^3 + T`,
`R'' = -Lambda/R^2` with `|Lambda - 1| <= 26/S`, and `|s'| <= 48/R^3`, `|h'| <= 60/R^3`,
`|b'| <= 7680/R^3`, `|eps'| <= 240/R^3`; also `|T - T0| <= 300/R^4` with
`T0 = mu (3 N N^T - Id) q/R^3`, and a potential `Psi*` with `grad_q Psi* = T`, `|Psi*| <= 32/R^3`,
`|grad_Y Psi*| <= 300/R^4`.

**Proof (Input C).** `T = m3 [F(Y - l2 q) - F(Y + l1 q)]`. The mean-value/remainder form of C on
the segment `Y + s q` gives `|T| <= 2 m3 r/(R-r)^3` and `|T - T0| <= 3 m3 r^2/(R-r)^4`. Define
`Psi*(q, Y) = int_0^1 T(t q, Y) . q dt`; since `d_q T` is symmetric (two inverse-distance
potentials, C), `grad_q Psi* = T`; then `|Psi*| <= m3 r^2/(R-r)^3` and
`|grad_Y Psi*| <= 3 m3 r^2/(R-r)^4`. Redoing this in note 87's normalisation (`m_tot = 1`,
`m3 = mu <= 1`, `a_hi <= 2`, `r <= 4`, `r/R <= 4/S <= 1/10`) gives exactly the constants
`12, 300, 60, 48, 240, 7680, 26` as explicit monotone functions of `(masses, a_hi, theta, H)`.
This is the whole of `b4-s1-excursions-repair-source-inputs` sections 4 to 6, re-derived here
from C; no note-87 or note-18 constant is quoted. The program checks the scalar shapes:
`tide_constant_shape` (`48 I3 <= 160 y^3`) and `bootstrap_shape` (`60 I3 <= 200 y^3`).

## 4. Input (2): Lemma I, `I2 <= 3.3 S^(-1/2)`, every excursion

**Claim.** For every `v0 >= 0` and every outer energy: `w = v0 - v(t) <= 3.2 y`,
`I2 = int dt/R^2 <= 3.3 y`, `I_k <= S^{-(k-2)} I2`, `TV(R^-3) <= 2 S^-3`,
`int |v| dt/R^4 <= (2/3) S^-3`.

**Proof (Input C).** `v' = -Lambda/R^2 < 0`, so `v` falls strictly and `R` has at most one turn;
each leg is monotone. From the energy identity (C) `(v^2/2)' = Lambda (1/R)'`, integrating with
the bounded variation of `1/R` gives `|v^2 - v0^2 - 2(1/R - 1/S)| <= 104/S^2`. The speed drop `w`
is bounded in the three exhaustive cases (no turn: `w <= 1.6 y`; turn then return: `w <= 3.2 y`;
turn read before the return: the same), for every `v0 >= 0`, because a fast launch gives a small
`w <= 2/(S v0) y^2` and a slow one a small `v0`. Then `dt/R^2 = dw/Lambda` and `Lambda >= 1-26/S`
give `I2 <= 3.3 y`. This is `b4-s1-excursions-b4-drift-outer-integrals-uniform` sections 4 to 6,
re-derived here from C. The program checks `lemma_I_moment` (`I3 <= y^2 I2 <= 3.3 y^3`, hence
`48 I3 <= 160 y^3`), the constant of DR (c).

## 5. Input (3): the energy drift, Theorem A

**Claim.** For all `t` on the excursion `|eps(t) - eps(0)| <= 270 S^-3`.

**Proof (Input C).** Along the true motion `eps' = u . T` (the Kepler part `|u|^2/2 - kappa/r`
cancels), and `T = grad_q Psi*` (section 3), so `d/dt Psi*(q,Y) = u.T + grad_Y Psi* . V` and,
exactly,

```
eps(t) - eps(0) = Psi*(t) - Psi*(0) - int grad_Y Psi* . V dt,
|eps(t) - eps(0)| <= 64 S^-3 + 300 int |V| dt/R^4.
```

`V = v N + (h x N)/R` exactly, so `|V| <= |v| + |h|/R`; with `int |v| dt/R^4 <= (2/3) S^-3`
(section 4) and `int |h| dt/R^5 <= 5 S^-3 I2 <= 16.5 S^(-7/2)`, the bracket is
`64 y^6 + 300 (2/3 y^6 + 16.5 y^7) <= 270 y^6` for `y <= 10^-6`. The exponent `3` (not `3/2`)
comes from the exact telescoping of `Psi*`; the crude integral of `|eps'| <= 240/R^3` would give
only `792 y^3`. The program checks the constant: `theorem_A_input`
(`64 + 300(2/3 + 5*3.3 y) <= 270`).

## 6. Inputs (4) and (5): the two-sided Theorem B, Lemma I and the bootstrap

**Theorem B (two-sided), with `A(t) = 15 mu |s0| e0^2 G(t)`, `|G(t)| <= (33/20) S^(-3/2)`.**
For all `t`,

```
| |s(t)|^2 - |s0|^2 - A(t) | <= C S^(-5/2),
|s(t)| >= |s0| + (15/2) mu e0^2 G(t) - C' S^(-5/2),
```

and the same with `<=`/`+`, so the `|s|` estimate is two-sided.

**Proof (Inputs O and C).** Write `s' = q x T0 + q x T1` and `q x T0 = B[q q^T]`,
`B[Q] = (3 mu/R^3)(Q N) x N`. Replacing `q q^T` by `M + W1' - D1` (`D1 = W1' - (q q^T - M)`)
and `M` by its launch value `M0 = diag(1/2 + 2 e0^2, (1 - e0^2)/2, 0)` in the axes `(i, j, k)`,
then integrating `B[W1']` by parts (`L W1 = q q^T - M`, Input O) with the compact primitive `W`
and the endpoint/variation terms of section 4, the surviving term is
`6 mu int phi(M0, N) dt/R^3 = 15 mu |s0| e0^2 G(t)`, because the diagonal moment gap of `M0` is
`(5/2) e0^2`. Every error is `O(S^(-5/2))`, since it is a multiple of `I_k` (`k >= 4`), of
`|h| I2` (`<= 17 y^3`) or of `TV(R^-3) = 2 S^-3`, and the inner tensors `M, W1` are bounded on
the compact set `K` (Input O) so no phase accumulates. The `|s|^2` estimate passes to `|s|` by a
square-root step: with `|x| <= 22 y^3` and `|s0| >= 1/5`, the error is
`|rho|/(2|s0|) + x^2/(2|s0|^3) <= 3*10^5 y^5`. This is the spin leaf section 4 with the
remainder H3 of `r2-g1-drift-averaging-remainder-h3`. The program checks the square-root
arithmetic: `two_sided_input` (`10^5 y^5/(2 s0) + 484 y^6/(2 s0) <= 3*10^5 y^5` for
`s0 >= 1/5`).

**Lemma I and the bootstrap** are sections 4 and 2; they feed the constant of DR (c) through
`lemma_I_moment`, `tide_constant_shape`, `bootstrap_shape`.

## 7. The precise obstruction (why not strictly closed)

The reduction terminates at Inputs C and O, and neither can be discharged in these two files.
chemlean's language (`docs/specs/language.md`) proves polynomial identities in named unknowns and
rational inequalities, with `change` for a polynomial directional derivative. Per its own Limits
section it has **no real numbers beyond the rationals, no vectors, no matrices, no integrals, no
limits**, and "`exp` and `log` of an unknown are not in the language". So:

* **C cannot be stated.** `F(z) = z (z.z)^{-3/2}` and its first three derivatives contain
  `(z.z)^{-1/2}`, which is not a polynomial, and the Taylor remainders are integrals of those.
  The derivative-norm polynomials of `F` are scalar algebra, machine-checked in the sibling
  `b4-s1-excursions-repair-source-inputs`; the formulas themselves, and the deduction from them,
  are C.
* **O cannot be stated.** The Kepler flow solves a rational ODE but is not a polynomial in
  `(state, time)`, and its period `P = 2 pi sqrt(a^3/kappa)` contains `sqrt` of an unknown.
* **The pre-a-priori estimate of Lemma I is not a forward invariant.** This is local and
  checkable, and the program witnesses it: `kepler_energy_integral_is_kept` proves with `lasts`
  that the exact-Kepler energy `v^2/2 - 1/R` *is* a forward invariant (so chemlean itself certifies
  the conservation half of C's outer identity, not a read); but `the_drop_never_decreases` proves
  `w' = 1/R^2 > 0`, so `w` strictly increases and `w <= C y` is **not** a forward invariant.
  `lasts` is chemlean's only rule for motion, and it proves forward invariants only. The drop
  bound is reached by *integrating the first integral over the interval* and bounding the drift by
  the bounded variation of `1/R` — an a-priori estimate no current rule produces. The other rules
  (`show`/`given`, `reaches`/`arrival`, `settles`, `repeats`, `gronwall`) cannot reach it either:
  `gronwall` needs a fixed `K` and `c` and gives a bound growing in `t`, while `I2` is bounded
  although the time is unbounded.

A new rule of proof — a real-analysis layer for Taylor/FTC, an ODE-flow layer for completeness and
period, and a rule that integrates a stated first integral over an interval with a
bounded-variation remainder — belongs in chemlean, with its part in `certificates.py`, its tests
and an ADR, and goes there as a **separate pull request**. This leaf may touch only its own two
files. So the obstruction is exact: the leaf is complete as a reduction to C and O and *cannot*
be a strict closure until chemlean gains those layers. It is not a gap in the argument and not a
missing case.

**Why no cheaper route to the exponent.** The upper bound `ds <= 160 y^3` (DR c) is compatible
with `ds = 0`; only the *averaged* lower bound rules that out. A purely algebraic argument from
H1/H2 and Lemma I cannot reach attainment: it needs the secular torque `A(t)` that Input O
produces and the fast inner phase cancels. So the sharpness is irreducibly conditional on O.

## 8. DR assembled, and the loss

* **(a)** is Theorem A: `|eps - eps0| <= 270 S^-3`.
* **(b)** from `eps = -kappa/(2a)`, `eps0 = -kappa/(2 a0)`: multiplying `2 a eps = -kappa` by `a0`
  and `2 a0 eps0 = -kappa` by `a`, then subtracting, gives the exact identity
  `kappa (a - a0) = 2 a a0 (eps - eps0)` (`axis_difference_identity`). With `a, a0 <= a_hi`,
  `|a - a0| <= 2 a_hi^2 |eps - eps0| / kappa = 540 a_hi^2 S^-3 / kappa`
  (`axis_drift_bound`, `axis_constant`).
* **(c)** `| |s|(t) - |s|(0) | <= |s(t) - s(0)| <= int |s'| dt <= 48 I3 <= 160 S^(-3/2)`, by
  reverse triangle inequality, the FTC for the `C^1` vector `s`, H1 (section 3) and Lemma I
  (section 4) (`lemma_I_moment`, `tide_constant_shape`). No derivative of `|s|` is taken at
  `s = 0`.

The clause `a(t) <= a_hi` is not circular (`axis_stays_negative_energy`): if
`4 a0 * 270 S^-3 <= kappa` then `eps(t) <= eps0 + 270 S^-3 < 0`, so the pair stays bound, `a(t)`
exists and `a(t) <= 2 a0`; the condition is `S^3 >= 1080 a0/kappa`, true for `S >= 10^12`.

**The loss.** With `ds <= 160 y^3`, `kappa da <= 540 a_hi^2 y^6`, `s_max = sqrt(kappa a_hi)` and
`d <= a_lo`,

```
Loss = 2 s_max ds + kappa d^2 da/a_lo^2 <= 320 s_max y^3 + 540 a_hi^2 y^6 <= (320 s_max + 1) y^3
```

once `a_hi^2 y^3 <= 1/540` (`loss_explicit`). So `Loss = O(S^(-3/2))`, the energy term two powers
smaller, and the constants depend on `(kappa, a_hi)` only: **independent of `B`**. `Loss < j_l`
holds once `S >= (4 C_L/j_l)^(2/3)` with `C_L = 320 s_max + 1`.

## 9. The exponent: `3/2` attained, `5/2` false

**Upper.** Section 8 (c) is `ds <= 160 S^(-3/2)`: the exponent is at most `3/2`.

**Attained** (`spin_lower_bound_sharp`). Take an exactly radial launch `h0 = 0` with
`m = |mu| e0^2 |c0| > 0` and `S >= 10^6/m`. By Lemma I the speed is capped (`|v| <= 1.52 y`), and
each of the two monotone legs crosses `[S, 2S]` since `B >= 2S`, so `I3 >= 0.49 y^3`. With
`|h0| = 0`, `|N - N0| <= 660 y^4`, so `(N.i)(N.j)` has the sign of `c0` and
`|G| >= 0.49 (|c0| - 1320 y^4) y^3`. The two-sided Theorem B then gives

```
| |s|(T) - |s|(0) | >= (15/2) m y^3 - 3*10^5 y^5 - 4851 y^7 >= 3 m y^3
```

for `m >= 10^6 y^2`. Such excursions exist (section 10).

**`5/2` is false** (`five_halves_is_false`). For any `C`, `C y^2 < 3 m` gives `C y^5 < 3 m y^3`,
so no bound `ds <= C S^(-5/2)` holds on the radial family. Averaging removes only the fast inner
phase; the surviving secular torque `A(t)` is genuinely of size `S^(-3/2)`. What does hold at
`5/2` is the **residual** after subtracting the leading term:
`| |s|(t) - |s0| - (15/2) mu e0^2 G(t) | <= C S^(-5/2)`. For the energy, `da` has exponent `3`;
the crude integral of `|eps'| <= 240/R^3` gives only `3/2`, which already suffices for `Loss`.

## 10. Exact hypotheses and the finite certificate

**Radial family (existence).** `h0 = 0`, `v0^2 = 1.5/S`. The energy identity at `R = 3S` gives
`v^2 >= 1.5/S + 2/(3S) - 2/S - 104/S^2 > 0`, while at `R = 5S` it would give
`v^2 <= 1.5/S + 0.4/S - 2/S + 104/S^2 < 0`, impossible; so `v` reaches `0` inside `(3S, 5S)`: a
turn with `B >= 2S`. The lower-bound theorem covers every excursion with `B >= 2S`, so no
continuity claim on `v0 -> B` is needed for the lower bound (that would be a hand join, recorded
and unused). The same launch geometry for every `S` keeps `e0, c0, m` fixed, so `m >= 10^6 y^2`
is the single condition `S >= 10^6/m`.

**Finite certificate.** The launch test is the exact inequality
`J(t0) = |s0|^2 - 2 kappa d + kappa d^2/a0 >= j_l` with `a0 in [a_lo + da, a_hi - da]` (all exact
rationals when the start is rational), and the threshold
`S >= max(2 a_hi + d, S*, (4 C_L/j_l)^(2/3))`. Every symbol is an exact rational or an explicit
algebraic function of `(masses, a_lo, a_hi, d, j_l)`. No equality case is claimed: `Loss > 0`
eats an arbitrarily small margin, so `j_l > Loss` is required (the `J = 0` case is node P2/P3).

## 11. Joins by reading, and sources

Only two joins are made by reading, both textbook and both irreducible (section 7): **Input C**
(multivariable calculus) and **Input O** (Kepler-flow regularity). Every other step is either
shown by hand in sections 3 to 6 or checked in the program.

| Source | Read? | Supplies |
| --- | --- | --- |
| `b4-s1-excursions-repair-source-inputs.md` (s.1-11) | **read in full** | H1/H2 with explicit constants, the `M, W1` bounds, the H3 audit, the compact primitive `W`; its Inputs C, O are the same two as here |
| `b4-s1-excursions-b4-drift-outer-integrals-uniform.md` (s.1-9) | **read in full** | Lemma I for every `v0` and energy; RA-1, RA-2 and the local obstruction (s.7.3) |
| `s1-spin-and-energy-drift-whole-excursion.md` (s.1-7) | **read in full** | Theorem A, Theorem B (`|s|^2` then `|s|`), Lemma I, the bootstrap |
| `r2-g1-drift-averaging-remainder-h3.md` (s.1-8) | **read in full** | the H3 averaging chain in `|s|^2` with the bounded primitive, for every launch speed |
| `r2-g1-drift-pointwise-from-integrals.md` (s.1-6) | **read in full** | the three named `sorry` inputs and the `da, ds` constants this leaf repairs |
| `r2-g1-drift-true-exponent-sharp.md` (s.1-7) | **read in full** | the exponent-`3/2` lower bound and the failure of `5/2` |
| `s1-escape-and-return-endpoint-hypotheses.md` (s.1-2) | **read** | the DR statement (the `5/2` guess is not used) |
| `B-NONH-AUDIT.md` s.3, `LEAF_B.md` node S1, `CONTINUE.md`, `CORE-c1-drift.md` | **read** | residuals r17, r18; the status words; the hard-core verdict (DR stays open) |
| `chemlean/docs/specs/language.md`, `every-case.md`, `growth.md` | **read in full** | the rule set quoted in section 7 |
| `b4-s1-excursions-sharp-drift-constants.md`, `r2-g1-drift-scaling-general-range` | **quoted only, not read here** | the matched constants `270, 7950, 17000` and the scaling to physical units; nothing here rests on their wording |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | **quoted only, not read here** | note-87/18 constants, only through the sibling leaves above; nothing rests on their wording |

No float run is used; nothing here is a numerical claim.

**Supersedes.** This leaf restates with the analysis re-derived in-leaf, and supersedes, the input
half of `r2-g1-drift-pointwise-from-integrals` and of `r2-g1-drift-true-exponent-sharp`, and the
earlier version of this leaf. It does not edit them.

## 12. What is shown and what is left

**Shown (hand, scalar parts machine-checked).** The five named `sorry`s are supplied by proved
sibling leaves, now reduced to Inputs C and O; no `sorry` remains. The exact identity for
`a - a0`; the `da` bound and the no-circle lemma; `I3 <= 3.3 y^3` and `48 I3 <= 160 y^3`;
`I2 <= 3.3 y`; Theorem A's constant `270`; the two-sided `|s|` step; the loss
`Loss <= (320 s_max + 1) S^(-3/2)`; and the exponent `3/2` attained, `5/2` false. The
exact-Kepler conservation is mechanised (`lasts`). So residuals **r17** and **r18** are covered
(reduced to C and O).

**Left, and not supplied here.** The inputs C and O are read, not re-derived (section 7); a wrong
constant there changes the numbers, not the exponents. The bare normalised range is a hypothesis;
outside it the constants change (r20, r22). Not touched: the sign of `A(t)` and the hit decision
`J(t) > 0`; the `J = 0` equality case (P2/P3); the re-entry state (S2); `da`'s exponent `3` is
used but not claimed sharp.

## Files

* `three_bodies/leaves/b4-s1-excursions-repair-pointwise-inputs-and-exponent.chem.py`. No `sorry`.
