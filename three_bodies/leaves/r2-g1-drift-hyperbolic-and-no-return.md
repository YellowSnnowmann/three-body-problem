# r2-g1-drift-hyperbolic-and-no-return: hyperbolic and zero-energy outer legs, and TAIL

Serves g1-drift. Kind new-math. Program: `r2-g1-drift-hyperbolic-and-no-return.chem.py`.

**Status: proved-conditional.** For an **exact Kepler outer arc** with outer energy `>= 0`
(zero energy and hyperbolic, any launch radial speed `v0 >= 0`, any angular momentum) every
step is shown by hand, and the scalar steps are checked by program. Two joins stay open and
are named sorries: the analysis of the averaging primitive (inherited from the sibling leaf)
and the passage from the Kepler outer arc to the true perturbed one. The statement as given
is ill-posed in one corner (section 1), and the corrected statement is in section 2.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-averaging-remainder-many-revolutions.md` | **read in full** (it was only quoted by the task). Its sections 5 and 7 are reused. |
| `s1-escape-and-return-endpoint-hypotheses.md`, lines on `TAIL`, `Loss` | read in part (the grep of `TAIL`, `Loss(t)`, section 3). Not re-read in full. |
| `notes/108-b-tail-work.md` section 5 | **not re-read.** I looked at the header only. The `t^(2/3)` growth is proved here from scratch for Kepler arcs. |
| `r2-g1-drift-uniform-S-star.md` | read (top 60 lines). |
| `f3-pair-tail-integrals.md` | status line only (README). Used only for the remark that the spin tail diverges for a bound near-circular leg. |

Joins that no program checks:

1. The outer arc is an exact Kepler arc of mass `m = G(m1+m2+m3)` (Jacobi reduction). The
   true arc differs by `|Y'' + m N/R^2| <= C3 r^2/R^4` (sibling leaf `s1-tidal-force...`,
   read through the averaging leaf, not re-checked). Section 7 gives the join. It is a sorry.
2. `dt = R^2 dtheta / h` and `R'^2 + h^2/R^2 - 2m/R = const` (textbook Kepler).
3. For outer energy `>= 0`, one open conic sweeps a total angle `< 2 pi < 7`, and `R'` changes
   sign at most once. Textbook.
4. The averaging primitive `W`, its bounds on the compact set `K`, and the bounds
   `|eps'|, |s'|, |a'| <= C R^-3` on `K` (sibling leaf sections 5 and 7). Sorry
   `analysis_steps_without_V`.
5. The float run (section 8) is evidence, not proof.

`uv run chemlean` on the file: 11 theorems, 9 not resting on sorry, 2 resting on sorry.
`--sorries` lists exactly two: `analysis_steps_without_V` and `true_outer_arc_perturbation_join`.

## 1. What was asked, and what is ill-posed

Asked: `O(S^-5/2)` for the oscillating terms for every `v0 >= 0` and every energy.

* `v0` is read as the radial speed at the section `R = S` (the launch speed). The strip
  `2000/S^2 <= v0 <= 2/sqrt(S)` of the earlier leaf is a strip in this `v0`.
* **"Every energy" is false in one corner.** Take a near-circular bound outer leg with
  `R >= S` for all time, e.g. `v0 = 0`, `h^2 = m S` (exactly circular). Then `R = S` forever,
  `int dt/R^4 = infinity`, and the sibling leaf's `I_4` bound fails. This leg never returns
  to `R = S` and never escapes. Its drift integrals diverge (also `f3-pair-tail-integrals`).
  So "no return" must be read as **"no return and `R -> infinity`"**, that is outer energy `>= 0`.
  A bound leg with `R >= S` for an infinite time is outside the lemma and outside TAIL.
* Bound legs of finite duration are covered only when `h^2 <= m S/2` (case A below), where
  `R` cannot stay above `S` for more than one excursion.

## 2. Statement

Notation as in the sibling leaf: `K` the admitted inner set, `r <= 2 a_hi`, `R >= S >= S0 = 4 a_hi`,
`m = G(m1+m2+m3)`, `h = |Y x V|`, `v0 = R'(t0)>= 0` where `R(t0) = S`, and `Delta s`, `A` as there.

**Hypotheses.** (K) inner pair in `K` on the trip `[t0, T]`, `T <= infinity`. The outer arc is
exact Kepler of mass `m`. Either
* (A) `h^2 <= m S/2` (any energy; the trip is a single excursion), or
* (B) `h^2 > m S/2` and the outer energy `E >= 0`.

**Theorem 1 (clock integrals, uniform in `v0`, `h`, `E`).** There is `K_I = 7 sqrt(2)/sqrt(m)` with

    I_4 := int_{t0}^T dt/R^4  <=  K_I S^(-5/2),
    I_3 := int_{t0}^T dt/R^3  <=  K_D S^(-3/2),     K_D = 7 sqrt(2)/sqrt(m).

**Theorem 2 (averaging remainder without (V)).** Replace (V) of the sibling leaf by

    (W)   int_{t0}^T |R'| R^-4 dt + int_{t0}^T (|N'|/R^3) dt  <=  K_W S^-3.

Then `|Delta s - A| <= C S^(-5/2)`, with `C` depending on `m_i, a_lo, a_hi, delta, K_I, K_W`
and **not** on `v0`, `h`, `E`, `T`, or the number of inner revolutions. Under (A) or (B),
(W) holds with `K_W = 2/3 + 7` and `I_4` is bounded by Theorem 1.

**Corollary (TAIL, no return).** Let the final leg satisfy (K), (A) or (B) with `T = infinity`
(so `R -> infinity`). Then
    T_tail(t) := int_t^infinity (|a'| + |d|s|/dt|) dt  <=  C_T int_t^infinity R^-3 dt,
this is finite, `-> 0` as `t -> infinity`, and at the launch `T_tail(t0) <= C_T K_D S^(-3/2)`.
So `Loss(t) = 2 s_max T_s + kappa d^2 T_a/a_lo^2 -> 0`, and `Loss(t0) <= C_L S^(-3/2)` with
`C_L` free of `v0`, `h`, `E`. That is DR with exponent 3/2, for the Kepler arc.

## 3. Proof of Theorem 1

Write `w = -R'`. The Kepler radial equation is `R'' = -m/R^2 + h^2/R^3`.

**Case A (`h^2 <= m S/2`).** On `R >= S`: `2 h^2 <= m S <= m R`, so `h^2/R^3 <= m/(2R^2)`
(theorem `radial_acceleration_is_negative_in_case_A`). Hence `R'' <= -m/(2R^2) < 0`:
`R'` is strictly decreasing, `R` concave. Since `R'(t0) = v0 >= 0`, and `R >= S` (so `R'`
cannot stay negative on an infinite trip), `R' >= 0` on an infinite trip. Then
`int dt/R^2 <= (2/m) int (-R'') dt = (2/m)(v0 - R'(T)) <= (2/m) v0` when `R'(T) >= 0`.
For a finite trip with `R'(T) < 0` the same line gives `(2/m)(v0 + |R'(T)|)`, and the energy
integral bounds the end speed: `R'(T)^2 <= v0^2 + h^2/S^2 <= v0^2 + m/(2S)`.

Sub-case A1: `v0^2 S <= 4 m`. Then `v0 <= 2 sqrt(m/S)` and `|R'(T)|^2 <= 4.5 m/S`, so
`|R'(T)| <= 2.13 sqrt(m/S)`. So `int dt/R^2 <= (2/m)(4.13) sqrt(m/S) = 8.26/sqrt(m S)` and
`I_4 <= S^-2 int dt/R^2 <= 8.26 S^(-5/2)/sqrt(m) <= K_I S^(-5/2)`. (The scalar core of the
step is `v0^2 S <= 4m`, theorem `slow_launch_I4_square`; the arithmetic of `2.13^2 >= 4.5` and `2(2+2.13) <= 8.26` is theorem `end_speed_constants_A1`.)

Sub-case A2: `v0^2 S >= 4m`. The energy integral gives
`R'^2 = v0^2 + h^2 (1/S^2 - 1/R^2) - 2m (1/S - 1/R) >= v0^2 - 2m/S`
(theorem `radial_speed_squared_floor`, no condition on `h`), and `v0^2 - 2m/S >= v0^2/2`
(`fast_launch_keeps_half_speed`). By continuity `R' >= v0/sqrt2 > 0` while `R >= S`, so `R`
is monotone, and with `dt = dR/R'`:
`I_4 <= (sqrt2/v0) int_S^infinity R^-4 dR = sqrt2/(3 v0 S^3)`.
Squared times `S^5`: `2/(9 v0^2 S) <= 1/(18 m)` (`fast_launch_I4_square`).
So `I_4 <= S^(-5/2)/(sqrt(18 m))`.

**Case B (`h^2 > m S/2`, `E >= 0`).** `dt = R^2 dtheta/h`, so
`I_4 = int R^-2 dtheta/h <= Theta/(h S^2)` where `Theta < 2 pi < 7` is the swept angle.
With `S m <= 2 h^2` (`angular_case_I4_square`): `Theta^2 S/(h^2) <= 2 Theta^2/m <= 98/m`, so
`I_4 <= 7 sqrt(2) S^(-5/2)/sqrt(m)`. This covers `v0 = 0` (periapsis at `R = S`) and every
hyperbolic or parabolic arc with large angular momentum.

`K_D`: same three cases for `I_3 = int dt/R^3`. A1: `I_3 <= S^-1 int dt/R^2 <= 8.26 S^(-3/2)/sqrt m`.
A2: `I_3 <= (sqrt2/v0) int R^-3 dR = sqrt2/(2 v0 S^2) <= sqrt2/(4 sqrt(m)) S^(-3/2)`.
B: `I_3 = int R^-1 dtheta/h <= Theta/(h S) <= 7 sqrt2 S^(-3/2)/sqrt(m)`
(`angular_case_drift_square`). QED.

## 4. Proof of Theorem 2: (V) is not needed

The sibling proof uses (V) at exactly two places: the weight variation in term 2, and the
clock integral `I_4` in terms 1 and 3 (through `I_4 <= K_I S^(-5/2)`, now Theorem 1).

Weight variation. `B = (3 m3/R^3)(Q N) x N`. So
`|B'| <= 3 m3 (3 |R'| R^-4 + 2 |N'| R^-3)`. Its integral against the bounded `W`:

* `int |R'| R^-4 dt`: on a monotone piece of `R` it equals `int dR R^-4 <= 1/(3 S^3)`.
  For energy `>= 0` (case B) or case A, `R'` changes sign at most once: at most 2 pieces.
  So `<= 2/(3 S^3)` (`monotone_piece_integral`).
* `int |N'| R^-3 dt`: `N` is the direction of `Y`, `|N'| = h/R^2` (angular rate). So
  `int |N'| R^-3 dt <= S^-3 int dtheta = Theta S^-3 <= 7 S^-3`. In case A the swept angle is also
  bounded by `< 2 pi`, since the trip is a part of one open or one-excursion arc (a finite arc
  with `h^2 <= mS/2` has periapsis `<= S/2 < S`, so it lies inside one apoapsis excursion
  and sweeps `< 2 pi`).

So (W) holds with `K_W = 2/3 + 7` in both cases (the numerical factors 3 and 2 of `|B'|` go into `C`), with no
assumption on `|V|`. This is the whole difference from the sibling leaf, where (V) was used to
get `|B'| <= C R^(-9/2)` and then `I_4`. The rest (boundary term `<= 6 m3 C_W S^-3`, perturbed
flow term `<= C S^-2 I_4`, octupole term `<= C I_4`) is as there. Therefore
`|Delta s - A| <= C (S^-3 + K_W S^-3 + S^-2 I_4 + I_4) <= C' S^(-5/2)`.

Where the exponent `5/2` comes from. It is `I_4`, dominated by the octupole term
`int q x F1`, as in the sibling leaf. Nothing smaller is claimed.

## 5. Proof of the Corollary (TAIL, no return)

On `K`: `eps = -M/(2a)`, `|eps'| = |u . F| <= |u| C1 r/R^3`, `|u|^2 <= M(2/r - 1/a) <= 2M/p_lo`,
`|a'| = M |eps'|/(2 eps^2) <= C R^-3`, and `|d|s|/dt| <= |s'| = |q x F| <= r |F| <= C R^-3`
(`|F| <= C1 r/R^3`, sibling leaf). So `T_tail(t) <= C_T int_t^infinity R^-3`.

Finite: Theorem 1 at `t0` gives `int_{t0}^infinity R^-3 <= K_D S^(-3/2)`. The tail of a
convergent integral goes to 0, so `T_tail(t) -> 0` and `Loss(t) -> 0`. Concretely, once past
the turning point, `R(tau) >= R(t)` and `int_t^infinity R^-3 <= R(t)^-1 (2/m) R'(t)` (case A),
which has the explicit rate `R(t)^-1 R'(t) <= v0/R(t)`; for hyperbolic arcs `R ~ v_inf t`, so the tail is
`~ 1/(2 v_inf^3 t^2)` (an earlier draft had `v_inf^2`, which has the wrong units); for zero energy `R ~ (9 m/2)^(1/3) t^(2/3)` and `R^-3 ~ t^-2`, tail `~ 1/t`.
(These two asymptotic forms are textbook Kepler, read as such, not proved here.)

This is the `T_tail` hypothesis of `s1-escape-and-return-endpoint-hypotheses` section 5. It is
now **derived** from (K) and Kepler data for the Kepler outer arc instead of assumed. It
requires `R -> infinity`. It is **not** a statement about bound legs.

## 6. What this does and does not give for the escape leaf

Gives (for an exact Kepler outer arc, outer energy `>= 0`, any `v0 >= 0`, any `h`):
`Loss(t0) <= C_L S^(-3/2)` uniformly, and `Loss(t) -> 0`; and the spin averaging remainder
`C S^(-5/2)` with no strip condition. So the hand-over of `s1-escape` holds on the final leg
whenever `j_l > C_L S^(-3/2)`, conditional on (K) and on section 7.

Does not give: (i) bound legs with `R >= S` forever (excluded, section 1); (ii) the true
perturbed arc (section 7); (iii) that (K) persists (hypothesis, as in the sibling leaf, H3);
(iv) that the final leg exists. The leaf does not prove R (the `no return` node of the tree).

## 7. The perturbation join (named sorry, sketch only)

The true outer arc has `Y'' = -m N/R^2 + G`, `|G| <= C3 r^2/R^4 <= 4 a_hi^2 C3/R^4`. A bootstrap
should close it, but I did **not** prove it. The sketch:

1. `h' = (Y x G)`-component, so `|h'| <= C R^-3`; hence `|h(t) - h(t0)| <= C S^-1 int R^-2`.
2. `R'' = -m/R^2 + h^2/R^3 + O(R^-4)`; for `S` large the `O(R^-4)` term is `<= m/(4R^2)`,
   so case A holds with `m/(4)` in place of `m/2` as long as `h^2 <= mS/2`.
3. `int R^-2` is controlled by the same monotone-`R'` argument, which closes a continuity
   argument on `h`. The energy `R'^2 + h^2/R^2 - 2m/R` is conserved up to
   `O(int R^-3 |R'|) = O(S^-2)`, so the floor `R'^2 >= v0^2 - 2m/S - O(S^-2)` of A2 survives.
4. The near-borderline `h^2 ~ m S/2` and `E ~ 0` in case B is where it may bite: `E` can change sign
   by `O(S^-2)`, and then case B has `E < 0` slightly. The swept angle is still `< 2 pi + small`
   if the arc leaves `R >= S` for good, but a near-circular outer orbit can fail. This is the same
   corner as section 1 and may require `E >= c S^-2` instead of `E >= 0` in the true system.

Because step 4 may change the hypothesis, the statement for the true arc is **not** claimed.
Sorry `true_outer_arc_perturbation_join` stands for steps 1 to 4.

## 8. Float evidence (not proof)

DOP853, rtol 1e-11, exact Kepler outer arc, `m = 1`, `S` in {1e2, 1e4, 1e6},
`v0 sqrt(S)` in {0, 0.1, 1, 1.4, 2, 10} plus `v0 = 1`, `h/sqrt(S)` in {0, 0.3, 0.7, 1, 3},
integrated until `R = 1e5 S` or return to `S`; grid points with `E < 0` and `h^2 > mS/2`
excluded. They are the bound legs with `h^2 > mS/2`: the near-circular ones (section 1) have an
unbounded integral, and the finite returning ones are simply outside (A) and (B), so untested. Result: `sup I_4 S^(5/2) = 0.934` and `sup I_3 S^(3/2) = 1.41`, the same for all three
`S`, so no growth in `S`. These are far below the proved `K_I`, `K_D`; the constants are not
sharp. The run was a scratch script (not in the repo). It is a guess, not a proof. Note the run
stops at `R = 1e5 S`, so the integrals are truncated: the proof shows the remaining tail is
`<= S^(-5/2)/(3 e5)` times a constant, so this does not change the sup.

## 9. What is and is not shown

Shown by hand, for an exact Kepler outer arc:
1. `I_4 <= K_I S^(-5/2)` and `I_3 <= K_D S^(-3/2)` uniformly in `v0 >= 0`, `h`, and `E >= 0`
   (also all finite case A arcs). The `7` for the swept angle is crude: for `E >= 0` the outgoing sweep is `< pi`.
2. (V) is not needed for the averaging remainder: it is replaced by the swept-angle bound (W).
3. TAIL for the final leg with `Loss(t) -> 0` and `Loss(t0) <= C_L S^(-3/2)`.
4. The ill-posed corner and its correction (section 1).

Not shown:
* Sorry `analysis_steps_without_V`: the primitive `W` and the `R^-3` force bounds on `K` (sibling).
* Sorry `true_outer_arc_perturbation_join`: the perturbed arc (section 7).
* Hypothesis (K) along the trip, and the existence of the final leg.

## 10. Sub-lemmas for the next leaf

1. `perturbed_kepler_clock`: Theorem 1 for the true outer arc, with `E >= c S^-2` (section 7).
2. `keep_in_K_tail`: (K) along an infinite tail, from `int R^-3 < infinity` (the drift of
   `a`, `e` is then summable, so (K) with room to spare persists).
