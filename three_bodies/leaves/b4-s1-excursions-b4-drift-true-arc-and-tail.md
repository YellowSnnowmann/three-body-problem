# b4-s1-excursions-b4-drift-true-arc-and-tail: the true-arc drift clock and the final-leg tail

Serves node S1 of [`LEAF_B.md`](../../LEAF_B.md) (inner passages during an excursion, and the
final leg). Kind: new-math. Program: `b4-s1-excursions-b4-drift-true-arc-and-tail.chem.py`.
Covers the inventory residuals **`s1-excursions-r7`** (the true-outer-arc perturbation),
**`s1-excursions-r9`** (final-leg TAIL) and **`s1-excursions-r19`** (hyperbolic and zero-energy
arcs), all of group `s1-excursions` of [`B-NONH-AUDIT.md`](../B-NONH-AUDIT.md) section 3.

**Status: proved-conditional.** For the **true** outer equation `Y'' = -mt N/R^2 + G`,
`|G| <= C3 r^2/R^4`, with no Kepler approximation, the clock bounds `I_2 <= K S^(-1/2)`,
`I_3 <= K S^(-3/2)`, `I_4 <= K S^(-5/2)` are proved by hand for every one-turn excursion and
every final leg (`R -> infinity`), every launch speed `v0 >= 0`, every angular momentum and
every outer energy sign; so `E >= c S^(-2)` is not needed for the bounds and only fixes that
the arc is a genuine escape. The final-leg tail `T_tail(t) = int_t^infinity (|a'| +
|d|s|/dt|) dt` is proved finite with `T_tail(t) -> 0`, `Loss(t0) <= C_L S^(-3/2)`, and `(K)` is
proved to persist along the whole infinite tail, with `K = 56/sqrt(mt)`.

What keeps the leaf **conditional** is the swept-angle bound `Theta <= 2 pi < 7` (join J1) and
the two standard analytic facts J2, J5 of section 1. **This revision mechanises the rest:**
the vector identities of the true arc (the old join J0), the Kepler-element algebra and rates
(the old join J4) and the conic radius bound (the old join J3) are now checked by the program
(listed in section 1). The
remaining joins are exactly the ones the language has no rule for; section 6 states that
obstruction precisely. There is **no** `sorry` in the program, and no open reduction.

## 1. Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1-7 | **read in full.** Gives the sharp true-arc bound `|Y'' + mt N/R^2| <= C3 r^2/R^4`, `C3 = 3 mt l1 l2/s^4 <= 12 mt` (theta = 1/2), and the inner-force bound `|F| <= C1 r/R^3`, `C1 = 16 m3` (theta = 1/2). Taken here as the **hypotheses** `C3`, `C1` of the lemma; the leaves below need only that they are finite. |
| `b4-s1-excursions-true-outer-clock.md` and `.chem.py` | **read in full.** Its two-case clock proof, its `Lambda` floor and its `h` bootstrap are the model. Its two arithmetic slips are corrected here (section 4.2, section 4.1). |
| `b4-s1-excursions-repair-true-arc-and-tail.md` | **read.** The parallel repair; its two corrections agree with the ones made here. No content is taken from it. |
| `r2-g1-drift-hyperbolic-and-no-return.md` sections 1-9 | **read in full.** The exact-Kepler clock (its Theorem 1) and the TAIL corollary (its section 5) for `G = 0`. Its section 7 `sorry` is what this leaf discharges. |
| `s1-averaging-remainder-many-revolutions.md` sections 1-7 | **read in full.** The `Delta s - A` remainder and the `W` primitive; not needed for the clock, cited only for the interface (section 9). |
| `s1-escape-and-return-endpoint-hypotheses.md` sections 3-5 | **read.** The `Loss` form and the hand-over margin `>= (j_l - Loss)/(2 kappa)`. |
| `b4-s1-excursions-final-tail-p-interface.md` sections 1-5 | **read.** Its TAIL used the parabolic growth `R ~ t^(2/3)`; this leaf uses the clock bound `I_3`, which needs no growth asymptotics and covers `v_inf > 0`. |
| `m1o-reentry-same-pair-gap-floor.md` sections 1-3 | **read.** The `gamma`/leg-integral device and the sharp `S^(-3/2)` re-entry loss. |
| `r2-g1-drift-h-and-outer-bound-uniform.md` sections 1-5 | **read.** Theorem U: `|h| <= h_max` at launch, the launch hypothesis `|h(t0)| <= h_max`. |
| `notes/16`, `notes/87`, `notes/89`, `notes/108` | **not read.** Nothing below rests on them. |

**Joins that no program checks** (all read-only). Only three remain (J1, J2, J5); the old J0,
J4 and the old J3 are discharged by the program of this leaf.

1. **J1 (swept angle).** On one excursion, or on one final leg with `R -> infinity`, the polar
   angle of `Y` advances by at most `2 pi < 7`: `Theta := int |N'| dt = int |h|/R^2 dt =
   int dtheta <= 2 pi`. For the **exact** Kepler arc this is Kepler's second law plus the fact
   that the part of a conic outside a disc is a single arc about one apocentre, subtending
   `2(pi - nu_1) < 2 pi` with `cos nu_1 = (p/S - 1)/e`; textbook, no named source read. For the
   **true** arc it follows from the same by the apsidal-angle drift `O(S^(-3/2))` (the perturbation
   moves the endpoint angle by less than `1` once `S >= S_geo`). It is a genuine join: section 6
   shows the program cannot supply it.
2. **J2 (ODE extension).** The vector field is smooth where the inner gaps stay bounded below,
   so the maximal solution extends over the whole arc. Standard.
3. **J5 (limit).** The tail of the convergent integral `int_{t0}^infinity R^-3 dt` tends to `0`,
   so `T_tail(t) -> 0` and `Loss(t) -> 0`. Elementary real analysis; `settles` gives only that a
   limit exists, not that it is `0`, so it is not mechanised.

**Discharged joins (were J0, J3, J4).** The program now checks, with `change` over the rates of
the true equations of motion and with the one polynomial identity `|q x u|^2 <= |q|^2 |u|^2`:

* `radial_identity`: `R'' = |h|^2/R^3 - mt/R^2 + N.G`, the identity the whole clock rests on;
* `angular_momentum_rate`: `(Y x Y')' = Y x G`, hence `|h'| <= R |G|`;
* `polar_clock_split`: `|h|^2 = R^2 (|Y'|^2 - (R')^2)`, the polar clock `theta' = |h|/R^2`;
* `reduced_energy_rate`: `Phi' = v (|h|^2/R^3 + N.G)` for `Phi = v^2/2 - mt/R`;
* `element_eps_rate`, `element_s_rate`, `element_b_rate`: `eps' = u.F`, `(q x u)' = q x F`,
  `b' = (F x s + u x (q x F))/kappa`;
* `eccentricity_identity`, `semimajor_from_eccentricity`, `element_a_rate`: `|b|^2 = 1 +
  2 eps |s|^2/kappa^2`, `|s|^2 = kappa a (1-e^2)`, `a' = kappa eps'/(2 eps^2)`;
* `cauchy_schwarz_spin`, `radial_bound`: `|q x u|^2 <= |q|^2|u|^2` and hence `r <= a(1+e)`,
  the conic radius bound `r_max = 2 a_hi` of `(K)`.

So the earlier "read the vector identities, the Kepler element identities and the conic radius
bound" is gone from the join list. What is left is the polar-angle geometry (J1) and the two
standard analytic facts (J2, J5).

## 2. Setting and statement

`G = 1`. Masses `m1, m2, m3 > 0`; `M = m1 + m2 = kappa` (inner pair), `mt = kappa + m3` (total).
`q = x2 - x1`, `r = |q|`, `u = q'`. Inner osculating elements `a, e`, `p = a(1-e)`,
`eps = -kappa/(2a)`, `s = q x u`. Outer `Y`, `R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x Y'`.
True outer equation, with `U := G` the inner tidal force on body 3:

    Y'' = -mt N/R^2 + U,      |U| <= C3 r^2 / R^4,   C3 <= 12 mt (theta = 1/2).        (2.1)

**Admission `(K)`.** On the arc the pair is nearest, `a` in `[a_lo, a_hi]`, `e < 1`. Hence
`r <= r_max := 2 a_hi` (the checked conic bound `radial_bound`, section 5), `|s| <= s_max := sqrt(kappa a_hi)`, `p >= p_lo := delta a_lo > 0`,
`|u| <= u_max := sqrt(2 kappa/p_lo)`, and `|eps| >= kappa/(2 a_hi)`. All the `(a, e, s, u, r)`
bounds are `O(1)` in `R` and `S`.

**Section and arc.** Fix `h_max > 0` and `S_geo` (below). Let `S >= S_geo`. The arc `[t0, t1]`
(`t1` finite or `+infinity`) has `R(t) >= S`, `R(t0) = S`, `v(t0) = v0 >= 0`, `|h(t0)| <= h_max`,
and is one of: **(A)** a one-turn excursion (`t1 < infinity` the first return to `R = S`,
`R > S` inside, `R'' < 0` there); **(B)** a genuine final leg (`t1 = +infinity`,
`R(t) -> +infinity`). On a final leg `R` is nondecreasing and `v >= 0` (otherwise `R` would dip
below `R(t0) = S`).

**Energy (E).** `E >= c S^(-2)` for some fixed `c > 0`; used only to know that a case (B) arc is
a genuine escape (`E >= 0`), not by the clock estimates.

**Statement.**

* **Theorem 1 (clock bounds survive the true arc).** There is `K = 56/sqrt(mt)`, free of `v0`,
  the apogee `B`, `h`, `E` and `t1`, with, on every arc of case (A) or (B),

      I_2 <= K S^(-1/2),   I_3 <= K S^(-3/2),   I_4 <= K S^(-5/2).                    (2.2)

* **Theorem 2 (final-leg tail).** On a case (B) arc, with `C_T`, `C_L` finite and independent of
  `S`, `v0`, `h`, `E`,

      T_tail(t) := int_t^infinity (|a'| + |d|s|/dt|) dt <= C_T int_t^infinity R^-3 dt,  (2.3)

  finite, `T_tail(t) -> 0`, and `T_tail(t0) <= C_T K S^(-3/2)`, `Loss(t0) <= C_L S^(-3/2)`, where
  `Loss = 2 s_max T_s + kappa d^2 T_a / a_lo^2` with `T_a = int |a'| dt`, `T_s = int |d|s|/dt| dt`.

* **Lemma 3 `(K)` persists.** If `(K)` holds at `t0` with room `delta` (`a` in
  `[a_lo+delta, a_hi-delta]`, `e <= 1-delta`) and `S` is large, then `(K)` (even the `delta`-shrunk
  form) holds for every `t >= t0`.

* **Correction.** The near-circular bound leg with `R = S` forever and no return is **not** a final
  leg (section 7).

## 3. The perturbation join: the true arc replaces the Kepler arc (r7, r19)

`r2-g1-drift-hyperbolic-and-no-return` proved the clock and the TAIL for an **exact** Kepler arc
(`U = 0`) and left the passage to the true arc, its section 7, as the `sorry`
`true_outer_arc_perturbation_join`. Its worry was that at `E ~ 0` the energy can change sign and
case B (which it keyed to the Kepler energy sign) may bite. The repair is to **never use the
energy sign**. Cases A and B here split on `|h(t0)|^2` versus `mt S/16`, not on `sign(E)`:
case A needs no energy at all (it uses only `R'' < 0` and the reduced energy `Phi`), and case B
holds for any energy. The two halves meet at `|h(t0)|^2 = mt S/16` and so cover every launch; the
Kepler boundary `h^2 = mt S/2` falls in case B, which uses no energy. Hence:

* the exact-Kepler result is the special case `U = 0`, `C3 = 0` of Theorems 1 and 2;
* the hyperbolic and zero-energy arcs (r19) are case B (any energy, large `h`) with case A as the
  small-`h` alternative, again with no energy hypothesis;
* the true-arc perturbation (r7) is handled entirely inside the estimates of section 4, so the
  section 7 `sorry` of `r2-g1` is discharged (conditional only on the reads J1, J2, J5).

The radial identity that makes the split work is now **checked** (`radial_identity`, section 1):
with `Y'' = -mt N/R^2 + U` it gives `R'' = |h|^2/R^3 - mt/R^2 + N.U` exactly.

## 4. Proof of Theorem 1 (the true outer clock)

In every case `S >= S_geo`, where `S_geo` is the maximum of the finitely many thresholds used
below: `S >= 2 r_max` (for `r <= R/2`, to apply the tidal hypothesis), `C_U/(mt S^2) <= 1/4`
(for the `Lambda` floor), `C_U K <= sqrt(mt) S^2/8` (for the `h` bootstrap in both cases),
`4 C_U <= 3 mt S^2` (for `eps_Phi <= mt/S`), and `C_a K S^(-3/2), C_b K S^(-3/2) <= delta/2`
(for Lemma 3). All are `O(1)` in `S`, `B`, `v0`, `h`, `E`; `C_U := C3 r_max^2 = 12 mt r_max^2`
is finite. Write `y = S^(-1/2)`, so `S^(-3/2) = y^3`.

**Fact (h drift).** `h' = Y x U` (`angular_momentum_rate`, checked), so `|h'| <= R |U| <=
C_U R^-3` and

    |h(t) - h(t0)| <= C_U I_3(t) <= C_U K y^3.                                       (4.1)

This is the only place the true `U` enters the clock, and it is bounded uniformly.

### 4.1 Case A: `|h(t0)|^2 <= mt S/16`

By (4.1), with `C_U K y^3 <= sqrt(mt S)/4` (a `S_geo` threshold),

    |h(t)| <= sqrt(mt S)/4 + sqrt(mt S)/4 = sqrt(mt S)/2,   so   |h(t)|^2 <= mt S/4.    (4.2)

Then, by `radial_identity` (checked), with `R >= S`,

    Lambda := -(R^2/mt) R'' = 1 - |h|^2/(mt R) - (R^2/mt)(N.U)
           >= 1 - (mt S/4)/(mt S) - C_U/(mt S^2) >= 1 - 1/4 - 1/4 = 1/2.               (4.3)

So `R'' = -Lambda mt/R^2` with `Lambda >= 1/2`, hence `R'' < 0`: `v` strictly decreases and has
at most one sign change (one excursion). The clock identity `dt/R^2 = -dv/(Lambda mt)` gives

    I_2 = int dt/R^2 <= (1/(1/2)) (1/mt) int (-dv) = (2/mt) W,   W := v0 - v_end >= 0,  (4.4)

`v_end = v(t1)` or `v_inf` (if `v` never turns, use the escape bound (4.7)). This is
`dt/R^2 = dw/Lambda` of Lemma I, on the true `R''`; its scalar step is `case_A_clock_drop`
(checked).

**The reduced energy.** `Phi := v^2/2 - mt/R`. By `reduced_energy_rate` (checked),
`Phi' = v(|h|^2/R^3 + N.U)`, so with (4.2)

    |Phi'| <= |v| ( mt/(4 R^2) + C_U/R^4 ),   since |h|^2/R^3 <= (mt S/4)/R^3 <= mt/(4 R^2).

Integrating on each monotone leg (`|v| dt = |dR|`):

    int |Phi'| dt <= (mt/4) int |dR|/R^2 + C_U int |dR|/R^4 <= (mt/4)(2/S) + C_U (2/3) S^-3
                  = mt/(2 S) + (2/3) C_U S^-3 =: eps_Phi.                              (4.5)

(The `int |dR|/R^2` is the total variation of `R^-1`, at most `2/S`; the `int |dR|/R^4` is
`(1/3) TV(R^-3) <= (2/3) S^-3`.) **This is the corrected exponent:** the remainder `eps_Phi` is
`O(S^-1)`, dominated by the angular term `|h|^2/R^3`, not the `O(S^-3)` claimed by
`b4-s1-excursions-true-outer-clock` section 4.2 (which integrated the wrong weight). It still
beats `mt/S` for `S` large: once `4 C_U <= 3 mt S^2` (a `S_geo` threshold), `eps_Phi <= mt/S`,
which the program checks as `case_A_eps_Phi`.

`Phi` is smallest at the apocentre `B` (case A) or at `t1` (escape). As in `r2-g1` section 4.2,
comparing `Phi(t0) = v0^2/2 - mt/S` with the minimum via (4.5),

    v0^2/2 <= mt/S + eps_Phi <= mt/S + mt/S = 2 mt/S,   v0^2 S <= 4 mt,                   (4.6)

and the same at the return, `v_r^2 S <= 4 mt` (`v_r = -v(t1)`). Hence

    W = v0 + v_r <= 2 sqrt(4 mt/S),   W^2 S <= 16 mt.                                    (4.7)

Feeding (4.4): `I_2 <= (2/mt)(2 sqrt(4 mt/S)) = (4/mt) sqrt(4 mt/S)`, so

    I_2^2 mt S <= 64.                                                                    (4.8)

The steps (4.6)-(4.8) are the checked theorems `case_A_v0_square`, `case_A_W_square`,
`case_A_I2_square`. If `v` never turns (a final leg in case A), then `v_end = v_inf >= 0` and the
same comparison `Phi(t0) - Phi(t1) <= 2 mt/S + eps_Phi`, with `v0 - v_inf = (v0^2-v_inf^2)/(v0+v_inf)
<= v0`, gives `W = v0 - v_inf <= 2 sqrt(mt/S)`, no weaker than (4.7); the program's `case_A_W_square`
covers it because `v_r` may be `0`.

### 4.2 Case B: `|h(t0)|^2 >= mt S/16`

`|h(t0)| >= sqrt(mt S)/4`, and by (4.1), with `C_U K y^3 <= sqrt(mt S)/8` (a `S_geo` threshold),
`|h(t)| >= sqrt(mt S)/4 - sqrt(mt S)/8 =: h_lo = sqrt(mt S)/8` for all `t`. The polar clock
`theta' = |h|/R^2` — the checked identity `polar_clock_split` — gives `dt = R^2 dtheta/|h|`, so
for weight `R^-k`

    I_k = int R^(2-k) dtheta / |h| <= Theta S^(2-k) / h_lo.                              (4.9)

With `Theta <= 7` (J1): `I_2 <= 7 S^0 / h_lo = 56/sqrt(mt S)`, i.e.

    I_2^2 mt S <= (56)^2 = 3136.                                                         (4.10)

**This is the correction to the sibling:** the floor is the post-drift `h_lo = sqrt(mt S)/8`
(from (4.1)), giving `56`, not the launch floor `sqrt(mt S)/4` giving `28`. Its `.chem.py`
`case_B_I2_square` used `16 h^2 >= mt S` (the launch exponent), which is one power of two too
optimistic; the drift step (4.1) is what forces the extra factor. The program's
`case_B_I2_square` uses the corrected floor.

### 4.3 Assembly

Case A gives `I_2^2 mt S <= 64`; case B gives `<= 3136`. Every launch has `|h(t0)|^2 <= mt S/16` or
`>= mt S/16` (the cases overlap at equality), so in all cases `I_2^2 mt S <= 3136`, i.e.

    I_2 <= 56/sqrt(mt) S^(-1/2) = K S^(-1/2),    K := 56/sqrt(mt).                       (4.11)

Since `R >= S`, `I_3 <= S^-1 I_2` and `I_4 <= S^-2 I_2`, giving `I_3 <= K S^(-3/2)` and
`I_4 <= K S^(-5/2)` (`powers_from_I2`, checked). This proves (2.2), for every energy sign, with
constants free of `v0`, `B`, `h`, `E`, `t1`. QED.

## 5. Proof of Theorem 2 (final-leg TAIL, r9) and of Lemma 3

**Element-derivative rates** (all checked by the program; section 1's discharged list).
By `element_eps_rate`, `element_s_rate`, `element_b_rate` and `element_a_rate`, and the inner-force
hypothesis `|F| <= C1 r/R^3` with the `(K)` bounds,

    |eps'| = |u.F| <= u_max C1 r_max R^-3,
    |a'| = kappa |eps'|/(2 eps^2) <= C_a R^-3,   C_a := 2 u_max C1 r_max a_hi^2 / kappa,
    |d|s|/dt| <= |s'| = |q x F| <= C_s R^-3,   C_s := C1 r_max^2,                        (5.1)
    |b'| = |F x s + u x (q x F)|/kappa <= C_b R^-3,   C_b := (C1 r_max s_max + u_max r_max^2 C1)/kappa.

Each rate is `<= C R^-3` with `C` a function of `(masses, a_lo, a_hi, delta)` only. (The `|b|`
identity `|b|^2 = 1 + 2 eps |s|^2/kappa^2` and `|s|^2 = kappa a(1-e^2)` are checked; `eps^2 >=
kappa^2/(4 a_hi^2)` is the `(K)` lower bound; `element_rate_constants` checks the `C_a` algebra.)

**The tail.** On a case (B) arc `int_{t0}^infinity R^-3 dt = I_3(t0) <= K y^3` by (2.2). So

    T_tail(t) <= (C_a + C_s) int_t^infinity R^-3 dt =: C_T int_t^infinity R^-3 dt,        (5.2)

finite for every `t >= t0`; and `int_t^infinity R^-3 -> 0` (tail of a convergent integral, J5), so
`T_tail(t) -> 0` and `Loss(t) -> 0`. At the launch,

    T_tail(t0) <= C_T K y^3,   Loss(t0) <= (2 s_max C_s + kappa d^2 C_a/a_lo^2) K y^3
                                            =: C_L y^3 = C_L S^(-3/2).                    (5.3)

`C_T`, `C_L` are free of `S`, `v0`, `h`, `E` (`tail_constant`, `loss_constant`, checked). This is
the `TAIL` hypothesis of `s1-escape` section 5, now derived on the true arc instead of assumed. QED.

**Lemma 3 (`(K)` persists).** Let `(K)` hold at `t0` with room `delta`: `a(t0)` in
`[a_lo + delta, a_hi - delta]`, `e(t0) <= 1 - delta`. On the maximal interval `[t0, T*)` on which
the `delta`-shrunk `(K)` holds, `r <= 2 a_hi`, so `C_U` and `C_a, C_b` of (5.1) are fixed, (2.2)
applies, and

    |a(t) - a(t0)| <= C_a I_3(t0) <= C_a K y^3,   |e(t) - e(t0)| <= |b(t) - b(t0)| <= C_b K y^3

by the checked rates in (5.1) (with `e = |b|` and `|e(t)-e(t0)| <= |b(t)-b(t0)|`). Choose `S` with
`C_a K y^3 <= delta/2` and `C_b K y^3 <= delta/2` (a `S_geo` threshold). Then at `T*` the elements
are still `delta/2` inside the shrunk interval, so `(K)` extends past `T*`; hence `T* = +infinity`
and `(K)` holds for all `t >= t0`. The scalar room step is `keep_in_K_room` (checked). The
bootstraps for `h` (4.1) and for `a, e` are the same small-step argument and are consistent. QED.

## 6. The precise obstruction to a strict closure

A program-level strict closure needs every step of the leaf checked by the program. This revision
moves the vector identities (old J0), the Kepler-element algebra and rates (old J4) and the conic
radius bound (old J3) into the program. What is left is J1 (the swept angle), J2 and J5. J2 and J5
are standard analytic facts; neither is the mathematical content. The one genuine analytic step is
J1, and it cannot be mechanised in this language. The obstruction is exact:

For an **exact** Kepler arc, substituting `u = 1/R` and the radial energy relation
`R'^2 = 2E + 2 mt/R - h^2/R^2` into `I_2 = int dt/R^2` gives the identity `I_2 = Theta/|h|` with

    Theta = int dt |h|/R^2 = 2(pi - nu_1),   cos nu_1 = (p/S - 1)/e.                      (6.1)

So `Theta` is not a rational or radical expression of the data `(E, h, p, e, S)`; it is
`2(pi - arccos((p/S-1)/e))`, a value in `(0, 2 pi)` that tends to `2 pi` as the section radius
falls to the periapsis. The language's proof fragment is sums, products, quotients, whole
powers and roots, with monotone comparisons — it has no trigonometric or inverse-trigonometric
function of an unknown (`language.md`: "It has no waves, exponentials, or logarithms of an
unknown"), and no rule for the angle swept by a conic arc; and no single polynomial inequality in
`(R, R', h)` can carry the endpoint angle, since that angle is transcendental in `(p, e, S)`.
Hence J1 can be supplied only by (i) reading it from a source, which the
fleet's strict rule forbids as a "join made only by reading", or (ii) a **new proof rule** in
chemlean (arcs and their angles), which per [`CLAUDE.md`](../../CLAUDE.md) must go to chemlean as
a pull request with its part in `certificates.py`, its tests and an ADR — it cannot be added here,
and the checker must not be made laxer. Until then the honest status of this leaf is
**proved-conditional**, with J1, J2, J5 as the only joins.

This is a *precise* obstruction, not a gap in the argument: the mathematical content — the true
`R''` sign, the two-case clock with energy-sign-free constants, the `h` and `a, e` bootstraps, the
element rates, and the tail constants — is all present and, except for J1's endpoint geometry,
checked.

## 7. The corrected "no return": the near-circular bound leg is excluded

The lemma's hypotheses require a **final leg**, `t1 = +infinity` and `R(t) -> +infinity`. The
near-circular bound arc with `R = S` forever and no return to `S` satisfies neither "excursion"
nor "final leg": `R` is bounded, so it is not case (B); and it never returns, so it is not
case (A). It cannot be smuggled in as a final leg. Concretely, if `R(t) = S` on `[t0, t1]`, then
`int_{t0}^{t1} R^-3 dt = (t1 - t0) S^-3 = T y^6`, and the clock bound (2.2) forces `T y^3 <= K`,
i.e. `t1 - t0 <= K S^(3/2)`: the no-return leg has a finite clock, so an infinite such leg (the
near-circular case, `h^2 ~ mt S`) violates (2.2), and its drift integrals diverge (also
`f3-pair-tail-integrals`). This is the corrected reading of "no return" from `r2-g1` section 1:
**"no return" means "no return and `R -> +infinity`"**. A bound no-return path is routed to node R
(force a return or a global radius bound), not counted as a final leg. The scalar step is
`near_circular_excluded` (checked).

## 8. Checks

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-drift-true-arc-and-tail.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-drift-true-arc-and-tail.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-drift-true-arc-and-tail.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-drift-true-arc-and-tail.chem.py
```

Results (2026-12-13):

```
... ok (30 theorems; resting 27 on assumptions)   exit 0
... --sorries: (no sorry lines)   exit 0
ruff check: All checks passed
ruff format --check: 1 file already formatted
```

The 30 theorems split into: the four mechanised outer-arc identities (`radial_identity`,
`angular_momentum_rate`, `polar_clock_split`, `reduced_energy_rate`); the nine mechanised
inner-element and conic facts (`element_eps_rate`, `element_s_rate`, `element_b_rate`,
`eccentricity_identity`, `semimajor_from_eccentricity`, `element_a_rate`, `element_rate_constants`,
`cauchy_schwarz_spin`, `radial_bound`); the case-A scalar chain (`lambda_floor_case_A`,
`case_A_h_squared`, `case_A_eps_Phi`, `case_A_clock_drop`, `case_A_v0_square`, `case_A_W_square`,
`case_A_I2_square`); the case-B scalar chain (`case_B_h_floor`, `case_B_I2_square`); the assembly
(`powers_from_I2`, `two_case_constants`, `exact_kepler_specialization`); the tail and `(K)` steps
(`keep_in_K_room`, `tail_constant`, `loss_constant`); and the section-7 pair
(`near_circular_excluded`, `energy_escape`). The 27 "resting on assumptions" are the `given`
hypotheses of those theorems (the equation of motion, `R > 0`, the `(K)` bounds, the thresholds)
— as elsewhere in the fleet, a `given` is the lemma's own hypothesis, not a `sorry`. The
`--sorries` list is empty.

## 9. Interface with the rest of S1

Theorem 1 supplies the `I_2, I_3, I_4` of Lemma I to `r2-g1-drift-averaging-remainder-h3` and to
the DR assembly of [`b4-s1-excursions-dr-uniform`](b4-s1-excursions-dr-uniform.md) with the
constant `K = 56/sqrt(mt)` (its `c = 3.3` for `S = O(1)` is the same order). Theorem 2 supplies
the `TAIL` of `s1-escape` section 5 and removes the `true_outer_arc_tail_join` `sorry` of
[`b4-s1-excursions-final-tail-p-interface`](b4-s1-excursions-final-tail-p-interface.md) (its
section 3 used the asymptotic growth `R ~ t^(2/3)`; the clock route here needs no growth
asymptotics and covers `v_inf > 0`). Lemma 3 is the `keep_in_K_tail` sub-lemma listed by `r2-g1`
section 10. What remains for a strict closure of S1 is outside this leaf: the mechanisation of the
swept angle (J1, which is a chemlean change), the ODE extension (J2) and the limit (J5).
