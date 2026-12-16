# Leaf s1-spin-and-energy-drift-whole-excursion: energy and spin over a whole excursion

**Status: proved-conditional.** The new part (the outer motion, for every launch speed and
every outer energy) is shown here by hand, with its scalar arithmetic checked in
`s1-spin-and-energy-drift-whole-excursion.totum.py` (7 theorems checked, plus 2 named `sorry`: `averaging_remainder_note_87_section_3` and `quartic_equals_true_integral`). It rests on
the inner-force estimates of note 87, which are read and re-used, not re-derived. Those are
named as hypotheses H1 to H3 below.

## Joins made by reading, and sources

- `notes/87-b-grazing.md` sections 1 to 5: **read in full**. Sections 2 and 3 are the base.
  Its estimates for the tidal field, the tidal potential, `s'`, `b'`, `h'`, `M`, `W1` are taken
  as given (H1 to H3). Not re-checked line by line here.
- `notes/18-b-kepler-mean.md`: **read the header and section 1 only**. The tensors `M`, `W1`
  that note 87 uses come from its sections 2 and 3, which I did not read. Quoted via note 87.
- `notes/41-b-matched-limits.md`: **read section 1 only**. Used for the constants `V0`, `H`.
- `notes/108-b-tail-work.md`: **read the header and section 1 start**. Not used in a step.
- `notes/15-b-excursion.md`: **read the header only**. Not used in a step.
- `LEAF_B.md` node S1: read. No outside source used.
- Hand joins (no program checks them): the Newtonian equations in Jacobi variables; the
  identity `d(v^2/2) = Lambda d(1/R)`; the bootstrap (first failure) argument; the
  Taylor step for the square root (it is checked as a scalar identity only).
- Scalar arithmetic is checked in the `.totum.py`. It does not see vectors or integrals.
- No float run was made. Nothing here is a numerical claim.

## 0. What the statement needs fixing

The statement as given is true, with three corrections of form. None weakens it.

1. **Spin is stated for `|s|`, but the clean estimate is for `|s|^2`.** Note 87 works with
   `J = |s|^2 - kappa d (2 - d/a)`. I prove the estimate for `|s|^2` first. Then `|s|` follows
   (Theorem B). The constant depends on a lower bound for `|s0|`, which is a bound on `1-e0`.
2. **"The explicit quartic of note 87" is the polynomial in `w`.** In note 87 it is built from
   the parabolic profile `P(w)`. For a general launch the primary object is the true integral

        G(t) = int_0^t (N.i)(N.j) dt / R^3        (true outer motion)

   The quartic `int P(z)(F + z F1) dz` equals `G(t)` up to `C S^(-5/2)`. I give this as
   Corollary C. It is hand-argued (Section 5), with the same steps as note 87 section 4.
3. **Constants depend on the masses, on `H` with `|h0| <= H`, and on `e0` staying in a compact
   subset of `(0,1)`.** They do not depend on the apogee `B`, on `v0`, on the outer energy,
   or on the duration. I fix the normalised range of note 87 section 1 and say "modified
   constants" outside it, as that note does.

## 1. Setting and statement

Units: `a0 = 1`, `G` times total mass `= 1`. Use `q,u` (inner), `Y,V` (third body), `r,R`,
`N = Y/R`, `v = R'`, `h = Y x V`, `s = q x u`, `b = u x s/kappa - q/r`, `e = |b|`, and
`eps = |u|^2/2 - kappa/r = -kappa/(2a)`. These are the symbols of note 87.

**Range.** `kappa >= 1/4`, `1/10 <= e0 <= 9/10`, `a0 = 1`, `|h0| <= 4`, `S = R0 >= S* = 10^12`.
There is **no** hypothesis on `v0 >= 0` and none on the outer energy. The pair is the nearest
pair, so the other two gaps exceed `R - 4`.

**Excursion.** Start at `R = S`, `v0 >= 0`. Run until the first time `R` returns to `S`
from above (time `T`), or for all `t >= 0` if it does not return. The outer orbit may be a
bound ellipse of any apogee, a parabola-like orbit, or a hyperbola.

**Theorem A (energy).** For all `t` on the excursion

        |eps(t) - eps(0)| <= 270 S^(-3).

**Theorem B (spin).** Put `A(t) = 15 mu |s0| e0^2 G(t)` with `mu = 1 - kappa`. For all `t`

        | |s(t)|^2 - |s0|^2 - A(t) | <= 10^5 S^(-5/2),
        |s(t)| >= |s0| + (15/2) mu e0^2 G(t) - 3*10^5 S^(-5/2).

The same holds with `<=` and `+`, so the bound is two-sided. Also `|G(t)| <= (33/20) S^(-3/2)`.

**Corollary C.** With `w(t) = v0 - v(t)`, `|A(t) - 15 mu |s0| e0^2 int_0^{w(t)} P(z)(F + z F1) dz| <= C S^(-5/2)`
for all `t`, where `P, F, F1` are as in note 87 equation (1). The same estimate gives the
`J` of note 87 for **every** `v0`, not only the strip `2000/S^2 <= v0 <= 2/sqrt(S)`.
(Hand. See Section 5. Constant not tracked.)

**Hypotheses read from note 87, used as given.**

- **H1** (force). While `R >= S` and the element bounds
  `.5 <= a <= 2`, `.05 <= e <= .95`, `|h| <= 5` hold: `Y'' = -N/R^2 + U`, `|U| <= 60/R^4`;
  `Lambda := 1 - |h|^2/R - R^2 N.U` satisfies `|Lambda - 1| <= 26/S`;
  `|h'| <= 60/R^3`, `|s'| <= 48/R^3`, `|b'| <= 7680/R^3`, `|eps'| <= 240/R^3`. (Note 87 s.2.)
- **H2** (tidal potential). There is `Psi*(q,Y)` with `grad_q Psi* = T` (the exact tidal
  acceleration), `|Psi*| <= 32/R^3`, `|grad_Y Psi*| <= 300/R^4`. (Note 87 s.2.)
- **H3** (averaging). Note 87 section 3 turns the linear change of `|s|^2` into
  `15 mu |s0| e0^2 G` plus a remainder. Its cost is bounded by explicit multiples of
  `I2, I3, I4`, of `|h| I2` and of the total variation of `R^-3`, where `I_k = int dt/R^k`.
  I re-read its bookkeeping and find that these are the only outer-motion inputs. The inner
  tensors `M, W1` are bounded on the inner state space, so no phase accumulates in time.
  (Note 87 s.3, quoting note 18.)

## 2. Why note 87 does not already cover the case, and what is new

Note 87 section 2 proves `|v| <= 2/sqrt(S)`, `w <= 4/sqrt(S)`, `int dt/R^2 <= 8/sqrt(S)` and
`|V| <= 3/sqrt(S)` from `2000/S^2 <= v0 <= 2/sqrt(S)`. Everything after that is a function of
the integrals `I_k`. So the whole lemma reduces to one statement about the outer motion alone.

**Lemma I (outer integrals, new).** Assume H1 on `[0,t]`. For every `v0 >= 0` and every outer
energy:

- (I0) `R` is strictly concave. It rises to a maximum (or forever) and falls to `S`. Each leg is monotone.
- (I1) `int |v| dt / R^4 <= 2/(3 S^3)`.
- (I2) `W := v0 - v(t) <= 3.2 S^(-1/2)` and `I2 = int dt/R^2 <= 3.3 S^(-1/2)`.
- (I3) `I3 <= 3.3 S^(-3/2)`, `I4 <= 3.3 S^(-5/2)`, `I5 <= 3.3 S^(-7/2)`.
- (I4) total variation of `R^-3` is at most `2 S^(-3)`.

None of these depends on the apogee or the time spent.

### Proof of Lemma I

(I0) `R'' = -Lambda/R^2` and `Lambda >= 1 - 26/S > 0`. So `v' < 0`. A strictly decreasing
`v` starting at `v0 >= 0` crosses zero at most once. So `R` has at most one turn.
If `v0 = 0` the excursion is empty.

(I1) On each monotone leg `|v| dt = |dR|`. So `int |v| dt/R^4 = int dR/R^4`. The outward leg
gives at most `1/(3 S^3)`, and the inward leg the same. Total `<= 2/(3 S^3)`.

(I2) Use `v v' = -Lambda v/R^2 = Lambda d(1/R)/dt`. So `d(v^2/2) = Lambda d(1/R)`. Write
`Lambda = 1 + lambda`, `|lambda| <= 26/S`. Over `[0,t]`

        v^2/2 = v0^2/2 + (1/R - 1/S) + int lambda d(1/R).

On an outward leg `1/R` falls by less than `1/S`. On a full trip the variation of `1/R` is
at most `2/S`. So the last term is at most `52/S^2` in absolute value, and

        |v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^(-2).       (J2)

The speed drop is `W = v0 - v(t)`, and `w' = Lambda/R^2 > 0`. So `W` is the total
increase of `w`. There are three cases, which cover everything.

*No turn* (`v >= 0` throughout, including `R -> infinity`). Then `W <= v0`. At the end
`v_inf^2 >= v0^2 - 2/S - 52/S^2`, so `W (v0 + v_inf) = v0^2 - v_inf^2 <= 2/S + 52/S^2`.
Hence `W v0 <= 2 y^2 + 52 y^4` with `y = S^(-1/2)`, and `W^2 <= W v0`. The theorem
`escape_leg_speed_drop` gives `W <= (3/2) y`. This holds for every `v0`, small or large.

*A turn, then return to `S`.* The turn needs `v = 0` somewhere, so `v0^2 <= 2/S + 52/S^2`
(from J2 at the turn). Theorem `return_leg_launch_speed`: `v0 <= (3/2) y`. At the return
`1/R = 1/S`, so `v_r^2 <= v0^2 + 104 y^4` where `v_r = -v(T) >= 0`. Theorem
`return_leg_speed_drop`: `v_r <= v0 + 11 y^2` and `W = v0 + v_r <= 3.2 y`.

*Turn, and the excursion is read at a time before the return.* Then `v(t) >= -v_r(t)` with
the same bounds, so `W(t) <= 3.2 y`.

Finally `dt/R^2 = dw/Lambda`, so `I2 <= W/(1 - 26/S) <= 3.3 y` (theorem `angular_integral_bound`).

(I3) `R >= S` gives `I_k <= S^-(k-2) I2`. (I4) `R^-3` is monotone on each leg, so its
variation is `2 (S^-3 - Rmax^-3) <= 2 S^-3`. QED.

This is the point where note 87 needed `v0 <= 2/sqrt(S)`. The speed bound `W <= 3.2 y`
holds for **all** `v0 >= 0` because a fast launch gives a small `W`: `W <= min(v0, 2.1/(S v0))`.
The long time on a high ellipse does not enter at all. Time enters only through
`dt/R^2 = dw/Lambda`, which is bounded by the total change of `w`.

## 3. The bootstrap closes

Let `t*` be the first time one of `.5 <= a <= 2`, `.05 <= e <= .95`, `|h| <= 5`, fails
(or `R` fails to stay `>= S`). On `[0,t*]` H1 and Lemma I hold. Then

- `|h - h0| <= 60 I3 <= 200 S^(-3/2)`, so `|h| <= 4.001`.
- `|b - b0| <= 7680 I3 <= 2.6*10^4 S^(-3/2) <= 3*10^-14`. So `e` stays in `[.0999, .9001]`.
- `|eps - eps0| <= 240 I3 <= 800 S^(-3/2)` (the weak bound; Theorem A gives better). So `a` stays in `[.99, 1.01]`.

At `t*` one of the bounds would be at its edge, which these exclude. So `t* = infinity`
within the excursion. (The inner pair stays nearest because the other gaps are at least `R - 4`.)

## 4. Proofs of Theorems A and B

### Theorem A

Along the true motion `eps' = u . T` (the Kepler part drops out), and `T = grad_q Psi*`
(H2). So

        d/dt Psi*(q,Y) = u.T + grad_Y Psi* . V,

and `eps(t) - eps(0) = Psi*(t) - Psi*(0) - int grad_Y Psi* . V dt`. Hence

        |eps(t) - eps(0)| <= 64 S^(-3) + 300 int |V| dt / R^4.

Now `|V| <= |v| + |h|/R` exactly, since `V = v N + (h x N)/R`. By (I1)
`int |v| dt/R^4 <= 2/(3 S^3)`. By (I3) with `|h| <= 5`:
`int |h| dt/R^5 <= 5 S^-3 I2 <= 16.5 S^(-7/2)`. The sum is at most `270 S^-3`
(theorem `energy_drift_constant`, with `y <= 10^-6`). No apogee, no duration appears. QED.

Note the contrast with note 87 equation (3), which has `7300 S^-3` using `|V| <= 3/sqrt(S)`.
The new constant is smaller because the radial part is integrated exactly, as `dR`.

### Theorem B, the `|s|^2` estimate

By H3, Lemma I supplies each integral that note 87 section 3 uses, with a constant at least as
good as the one it had (`I2 <= 3.3 y` against `8 y`; `|s - s0| <= 48 I3 <= 160 S^(-3/2)`;
`int |N'| dt = |h| I2 <= 17/sqrt(S)` against `40/sqrt(S)`; variation of `R^-3` the same
`2/S^3`). So note 87's chain gives, in `S^(-5/2)` units and from its own constants,

- force remainder in `s'`: `<= 2|s0| * 19200 S^(-5/2)` in `|s|^2` (with `|s0| <= 1`);
- quadratic term `|s - s0|^2 <= 160^2 S^-3`;
- replacement of `qq^T` by its mean and by `M0`, and `W1` by parts: `<= 6 mu * 10^6 S^-3`.

The sum is at most `10^5 S^(-5/2)` for `S >= 10^12`. What stays is
`6 mu int s0 . ((M0 N) x N) dt/R^3`. In the axes `i, j` the diagonal moments of `M0` are
`1/2 + 2 e0^2` and `(1 - e0^2)/2`; their difference is `(5/2) e0^2`. So this equals
`15 mu |s0| e0^2 G(t) = A(t)`. This is the claimed `|s|^2` estimate.

The size of `G`: `|(N.i)(N.j)| <= 1/2` and `I3 <= 3.3 S^(-3/2)` give `|G| <= (33/20) S^(-3/2)`.
Then `|A| <= 15 * .9 * .81 * (33/20) S^(-3/2) <= 21 S^(-3/2)`.

**Why no phase error grows with the duration.** The only place a long time could hurt is the
mean value `M` and the corrector `W1`. Note 87 uses `W1` as a function of the inner phase
state, bounded by 240, and `M' <= 10^4/R^3`. So the drift of `M` over the whole excursion is
`10^4 I3 <= 3.3*10^4 S^(-3/2)`, which is summable by Lemma I, and the inner mean anomaly
never appears. This is the step to audit first (see Hand joins).

### Theorem B, from `|s|^2` to `|s|`

Put `x = A + rho` with `|rho| <= 10^5 S^(-5/2)`. Then `|x| <= 22 S^(-3/2) << |s0|^2/2`, as
`|s0|^2 >= .25 * .19`. Theorem `sqrt_lower_bound`:

        |s| >= |s0| + x/(2|s0|) - x^2/(2|s0|^3).

Now `A/(2|s0|) = (15/2) mu e0^2 G`. The error is `|rho|/(2|s0|) + x^2/(2|s0|^3)`. With
`|s0| >= 1/5` (indeed `>= .217`), theorem `spin_constant` bounds it by `3*10^5 S^(-5/2)`.
QED.

## 5. Corollary C, the quartic with the true motion (hand)

Use `w` as variable: `dt/R^3 = dw/(R Lambda)` and `d(1/R)/dw = -(v0 - w)/Lambda`.

1. `1/Lambda` for `1`: cost `(27/S) * (1/2) * I3 <= 50 S^(-5/2)`.
2. `1/R` for `P(w)`: `|1/R - P| <= (27/S)(v0 w + w^2/2)`. By I2 and the case split of
   Section 2, `v0 W <= 5/S` and `W^2 <= 10.3/S`. So `|1/R - P| <= 300 S^-2` and the cost in
   `G` is `<= (1/2) 300 S^-2 W <= 500 S^(-5/2)`.
3. `(N.i)(N.j)` for `F + w F1`: `N - N0 - w D = O(1/S)` follows as in note 87 section 4
   from `|h - h0| <= 200 S^(-3/2)` and `|N - N0| <= |h| I2 <= 17/sqrt(S)`. For large `v0`
   `w <= W` is still `<= 3.2/sqrt(S)`. The cost is `4000/S * I3`-type `<= 1.4*10^4 S^(-5/2)`.

The new feature versus note 87 section 4 is only that `v0 W <= 5/S` replaces
`v0 <= 2/sqrt(S)` and `w <= 4/sqrt(S)`. I did not recompute all its constants. I claim the
shape of the estimate, not the number. The endpoint matching of note 87 (the predicted
final `w` versus the true one) is **not** needed for a statement at every time `t`.
It is needed only to turn this into a statement about the minimum of `B` on `[0, W]`.

## 6. What is not claimed

- No claim on the next close encounter, or on the state at re-entry beyond what H1 gives.
  This lemma is the first half of S1. The re-entry state is S2's input.
- Two-sided in `|s|` and `eps`, but the **sign** of `A(t)` is not controlled. That is the
  problem of note 87 sections 7 and 8 (it can be negative, and a hit follows).
- The hit decision itself: `J(t) > 0` iff `|s|^2 > kappa d (2 - d/a)`. The `1/a` term is
  controlled by Theorem A (`|Delta(1/a)| <= 2*270 S^-3/kappa`). So `J(t) = J0 + A(t) + O(S^(-5/2))`
  holds on the whole excursion. A positive lower bound `> C S^(-5/2)` on `J0 + A(t)` for
  all `t` then keeps all gaps `> d`. Note 87 sections 2 and 5 turn this into gaps.
- Hypotheses H1 to H3 come from note 87 and are used as given. If any constant there is wrong,
  the numbers change, not the argument. I did not re-derive them.
- The case `e0` near 1 or near 0: `|s0| >= 1/5` is used. Near `e0 = 1` the constant degrades
  like `1/sqrt(1 - e0^2)`. This is a limit of the method, not a counterexample.

## 7. What is left (sub-statements)

All are about inputs, not about the outer motion:

1. **H3-audit.** Re-derive note 87 section 3 with `I_k` as the only outer inputs, and check
   the `M, W1` bounds (note 18 sections 2 and 3, not read here). Hand.
2. **Corollary C constants.** Recompute note 87 section 4 with `v0 W <= 5/S`.
3. **Outside the normalised range.** General masses, `e0` near the ends, `|h0|` large:
   modified constants, same proof.

## Files

`three_bodies/leaves/s1-spin-and-energy-drift-whole-excursion.totum.py` (runs; 2 named sorries, matching H3 and Corollary C).
