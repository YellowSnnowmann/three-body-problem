# r2. Is |h| bounded at every launch, uniformly in the trip?

Serves `g1-drift` (the drift lemma DR and the uniform common margin). Kind: textbook,
with one reduction.

## Status

**proved-conditional.** The bound on |h| at every launch is shown, with a short hand
proof that uses only conservation of angular momentum and an exact identity for the
inner pair. The statement as given needs two corrections (section 1). One step is a
named `sorry`: the constants of the s1 theorems are proved only for the range
|h0| <= 4, and s1 does not track how they depend on that bound.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `s1-spin-and-energy-drift-whole-excursion.md`, sections 0 to 3 (range, H1 to H3, Lemma I, bootstrap) | **read** |
| `s1-spin-and-energy-drift-whole-excursion.totum.py`, the head and the `sorry`s | read |
| `s1-escape-and-return-endpoint-hypotheses.md`, lines on the S1 radius convention and the iteration item | read in part (grep and the iteration item). Not re-checked. |
| `LEAF_B.md` nodes S1, S2, R, M1 | read |
| `r2-hypotheses-at-later-crossings.md`, sections 1 to 4 | read. Not used in a step. |
| notes 87, 18, 41 | **not read here.** Only what s1 quotes from them. |

Joins made by reading, not checked by any program:

* **J1.** Total angular momentum about the centre of mass is conserved. Newtonian
  gravity, central pair forces. Textbook. The three bodies are point masses with no
  hit, so the equations hold for all time.
* **J2.** The Jacobi split of the angular momentum (section 2). One component
  (z) is checked by the program. The others are the same identity with the axes
  permuted. The triangle inequality for vectors is read.
* **J3.** Osculating elements: `eps = |u|^2/2 - kappa/r = -kappa/(2a)` and `e = |b|`
  with `b = u x s/kappa - q/r`. These are definitions. The identity of section 3 is
  checked in components.
* **J4.** H1 of s1: `|U| <= 60/R^4`, quoted from note 87, not re-derived. I use
  only that this bound does not involve `h`. I read H1 as saying that, and the
  `|h| <= 5` in its hypotheses is used by s1 only for the `Lambda` line (section 5).
* **J5.** Unit change (section 6). Hand scaling argument.
* **J6.** The statement of the launch: a launch is a time with `R = S`, `R' > 0`, and
  the inner pair bound (`eps < 0`) with osculating `a` in `[a_lo, a_hi]`. This is the
  admission of the task. I take it as given, and it must be what S2 hands over.

The program `r2-g1-drift-h-and-outer-bound-uniform.totum.py` checks scalar and
component identities only. It does not see vectors, flows or integrals. It has
14 theorems, 1 `sorry`, and 10 theorems resting on their stated assumptions.
No float run was made. Nothing here is a numerical claim.

## 1. The statement, corrected

As given: at every launch, `|h| <= h_max`, with `h_max` depending on `L`, `E`, the
masses and `(a_lo, a_hi)`. The outer Kepler energy and apogee need no bound. Then the
estimates `|Lambda - 1| <= 26/S` and the `R'^2` identities hold uniformly.

Two corrections. Neither weakens the result.

1. **`E` is not needed.** The bound depends on `|L|`, the masses and `a_hi` only.
   `a_lo` enters only in the unit change (section 6).
2. **`26/S` is not uniform in `L`.** The number 26 is `25 + 1`, which is the case
   `|h| <= 5`. For a given orbit, `h_max` may be larger than 5 (if `|L|` is large),
   and then `|Lambda - 1| <= (h_max^2 + 1)/S` is the true bound, and the radius
   `S` must be chosen after `L`, with `S >= S*(h_max)`. Likewise "`|h0| <= 4`" of s1
   is a hypothesis on the data (small `|L|`) and cannot hold for every orbit. The
   right statement is: the range of s1 is enlarged from `4` to `H := h_max`
   with the same proofs, and `S*` depends on `H`. That dependence is the one named `sorry`.

So the corrected theorem is:

> **Theorem U.** Let `m = m1 + m2` be the inner pair, `m3` the far body, `M = 1`,
> `mu_in = m1 m2/m`, `mu_out = m m3`, `kappa = m`. Let `L` be the conserved total
> angular momentum about the centre of mass. At any time when the inner pair has
> `eps < 0` and osculating `a <= a_hi`, in the Jacobi variables of that pair,
>
>     |h| = |Y x V|  <=  h_max(pair) := ( |L| + mu_in sqrt(kappa a_hi) ) / mu_out.
>
> No bound on the outer energy, the apogee, the time, the trip index or the history
> is used. For the three choices of the far body, take the maximum of the three
> values `h_max(pair)`.

## 2. Angular momentum split (J1, J2)

In the centre-of-mass frame, with `q` and `u = q'` the inner Jacobi pair and `Y`, `V = Y'`
the outer, the total angular momentum is

    L = mu_in (q x u) + mu_out (Y x V) = mu_in s + mu_out h,

with `mu_in = m1 m2/m`, `mu_out = m m3/M`. This is the classical decomposition. The
program checks it in one component, for the general case where body 3 is eliminated
by the centre-of-mass condition (theorem `angular_momentum_split_z`). Hence,

    mu_out |h| = |L - mu_in s| <= |L| + mu_in |s|     (triangle inequality, read).

The identity holds at every time, so the bound on `|h|` is a bound on `|s|`, and
conversely. This is the whole mechanism. Nothing depends on the history of
the trips.

## 3. The inner spin is bounded by the energy bound alone

**Claim.** For `eps < 0`: `|s|^2 = kappa a (1 - e^2) <= kappa a`.

Proof. Put `s = q x u`, `b = (u x s)/kappa - q/r`. Since `u . s = 0`,
`|u x s|^2 = |u|^2 |s|^2` (program: `cross_cross_norm`). And
`(u x s) . q = |s|^2` (program: `cross_cross_dot_q`). So

    |b|^2 = |u|^2 |s|^2/kappa^2 - 2 |s|^2/(kappa r) + 1
          = 1 + 2 eps |s|^2/kappa^2        (program: `laplace_runge_lenz_norm`).

With `eps = -kappa/(2a)` this is `|b|^2 = 1 - |s|^2/(kappa a)`, so
`|s|^2 = kappa a (1 - |b|^2) <= kappa a` (program: `spin_below_kappa_a`). This is
an identity for every state with `eps < 0`. It needs no bound on `e`. QED.

Then `|s| <= sqrt(kappa a_hi)` (program: `sqrt_step`). Together with section 2
(program: `h_bound_from_conservation`) this proves Theorem U.

Notes.

* The task suggested `|s| <= sqrt(kappa a_hi)`. It is exactly right, with `a`
  the osculating value at the launch.
* Where the inner pair is not bound, `|s|` may be large, and the bound fails. But the
  admission of a launch includes `a <= a_hi`, which is a statement about a bound pair.
  So Theorem U applies at every launch, and not necessarily at every time.
  **This is why the claim is at launches.** Inside an excursion, `h` changes by at
  most `int |h'| dt <= 60 I3 <= 200 S^(-3/2)` (s1, section 3, `|h'| <= 60/R^3`), small.
  That is also seen from `|s|` staying near its launch value (Theorem B of s1).

## 4. Why the outer energy and apogee need no bound

Two separate facts.

(a) `h_max` does not contain them. Theorem U's proof uses `L` (conserved), `mu`s and
`a_hi`. The program theorem `bound_does_not_use_energy_or_apogee` is only the
scalar form of this.

(b) The downstream estimates do not contain them. s1 Lemma I was proved "for every
`v0 >= 0` and every outer energy", with the apogee not entering. I re-read the proof
for the places where `|h|` enters. They are exactly these:

* `Lambda = 1 - |h|^2/R - R^2 N.U`, in the first line of (I0) and (I2);
* `|h| I2` in the averaging remainder (H3), and `int |h| dt/R^5` in Theorem A.

Everything else uses `|U| <= 60/R^4`, `|h'| = |Y x U| <= 60/R^3`, and the leg monotonicity
from `Lambda > 0`. So the only dependence on the outer orbit is through `h`, and it is
bounded by section 3. Note: the claim "no bound on outer energy" is s1's, and I
re-read its proof to see that `h` is the only quantity of the outer orbit that enters;
I did not re-derive the estimates.

A caution (not a gap): "`v0` arbitrary" in s1 allows launches faster than parabolic.
For this lemma it does not matter. The launch is still characterised by `eps < 0`,
`a <= a_hi` for the inner pair.

## 5. `Lambda` and the `R'^2` identities, for any bound on `|h|`

Exact identity. From `Y'' = -N/R^2 + U`, `R'' = (|V|^2 - v^2)/R + N.Y''`, and
`|V|^2 - v^2 = |h|^2/R^2`:

    R'' = |h|^2/R^3 - 1/R^2 + N.U = -Lambda/R^2,
    Lambda = 1 - |h|^2/R - R^2 N.U.

(Program: `radial_equation_identity`. The first equality is read, J2 type.)

**Estimate.** If `|h|^2 <= Hh`, `|N.U| <= 60/R^4`, `R >= S >= 60`, then

    |Lambda - 1| <= Hh/S + 60/S^2 <= (Hh + 1)/S.

(Program: `lambda_estimate_for_any_h`.) With `Hh = 25` it is the `26/S` of s1.
For `(Hh + 1)/S <= 1/2`, `Lambda >= 1/2 > 0`, so `R'' < 0` and every leg is
monotone with at most one turn (program: `lambda_is_positive`). The program only
shows that for `Hh > 25` the bound `(Hh+1)/S` exceeds `26/S`
(`s1_literal_constants_need_h_at_most_five`). That the literal 26 is then actually
false is a hand step: at a state with `N.U = 0`, `R = S`, `|h|^2 > 26`, the identity
gives `|Lambda - 1| = |h|^2/S > 26/S`, provided such a state is admitted (not checked).
Either way the proof of 26 used `|h| <= 5`, so the correction in section 1 is needed.

The identities of s1 Lemma I that rest on `Lambda`:

* `d(v^2/2) = Lambda d(1/R)`, hence (J2) of s1:
  `|v^2 - v0^2 - 2(1/R - 1/S)| <= 4 (Hh + 1) S^(-2)`, where s1 has 104 = 4 * 26.
  (The variation of `1/R` on a full trip is at most `2/S`.) This is a one-line
  change in the constants. I did not carry it through the later arithmetic.
* `dt/R^2 = dw/Lambda` with `w' = Lambda/R^2`, so `I2 <= W/(1 - (Hh+1)/S)`.

Both hold uniformly in the trip, since `S`, `Hh` do not depend on the trip.

## 6. Units. The one place a trip could matter

s1 works in units `a0 = 1`, where `a0` is the launch value of `a`. If a trip
has a different `a0`, rescaling `lengths -> lengths/a0` and time by `a0^(3/2)`
(`G M = 1` fixed) sends `h` to `h/sqrt(a0)`. So the normalised bound is

    |h~0| <= h_max / sqrt(a_lo)          (program: `normalised_h_bound`)

and the normalised radius is `S~ = S_glob/a0 >= S_glob/a_hi`. So with a global
`S_glob >= a_hi S*(H)` the hypotheses of the s1 range hold at every trip, with
`H := h_max/sqrt(a_lo)`. Also s1 takes `.5 <= a <= 2` inside H1; with a0 in
`[a_lo, a_hi]` this wants `a_hi/a_lo <= 4` at the level of
the bootstrap, as the `modified constants` of s1 remark. **This is a join by
reading (J5) and a hypothesis on `(a_lo, a_hi)`.** If the admission gives a wider
band, the s1 proofs would need to be run with the wider band.

## 7. What this does and does not show

Shown (hand, with checked scalar parts):

1. Theorem U: `|h| <= h_max` at every launch of every trip, depending on `|L|`, masses, `a_hi`.
2. No outer energy, apogee, history or trip index enters, in the bound or in the
   s1 Lemma I.
3. `|Lambda - 1| <= (h_max^2 + 1)/S` for `R >= S >= 60`, a clean replacement for `26/S`.

Not shown:

* **Sorry `s1_constants_as_function_of_H`.** The s1 theorems A and B, Lemma I and the
  bootstrap with `|h0| <= H` in place of 4, `S*(H)` in place of `10^12`, and
  the constants (270, `10^5`, 3.3, ...) as explicit functions of `H`. From reading,
  each depends monotonically on `H` through the line items of section 4(b), and the
  bootstrap line `|h| <= 4.001` becomes `|h| <= H + 200 S^(-3/2)`. Not recomputed.
  If `H` could be made arbitrarily large this is a statement about how `S*` grows
  with `H`. For one orbit `H` is one number, so `DR` is uniform over trips and the
  constants may depend on `L`.
* Constants of s1 that need `|s0| >= 1/5`, `e0` in `[.1,.9]`, `kappa >= 1/4` are
  conditions of admission. Not touched here.
* The pair changes (S2, M2): Theorem U is for each Jacobi choice separately, and the
  max over three choices is finite. Whether a launch after a switch is admitted
  with `a <= a_hi` for the new pair is S2's job. I assume it (J6).

## 8. Verdict

The statement is true after the two corrections of section 1. In short: **`|h|` is
controlled by conservation of `L` and by the exact identity `|s|^2 = kappa a (1 - e^2)`.
No trip can degrade it.** The remaining cost for DR is only bookkeeping inside s1:
constants for `|h0| <= H` with `H` set by `L`, which is `s1_constants_as_function_of_H`.
