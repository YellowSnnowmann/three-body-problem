# Leaf r2-g1-drift-true-exponent-sharp: the spin drift is of exact size S^(-3/2)

**Status: proved-conditional.** The claim is true, as stated, once the two-sided Theorem B of
`s1-spin-and-energy-drift-whole-excursion` is granted. That theorem rests on the note 87
averaging remainder (H3), which is a `sorry` there and is not shown here. Every other step is
shown, by hand below and in `r2-g1-drift-true-exponent-sharp.totum.py` (scalar arithmetic).
So the exponent `gamma = 5/2` in DR of `s1-escape-and-return-endpoint-hypotheses` is **false**
for the spin change `ds`, and `3/2` is sharp.

## Joins made by reading, and sources

- `three_bodies/leaves/s1-spin-and-energy-drift-whole-excursion.md`: **read in full.** Used as
  given: Lemma I (all of (I0) to (I4), including (J2): `|v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^-2`,
  and `v0 <= (3/2) S^(-1/2)` when a turn occurs), the bootstrap of its section 3, and
  Theorem B (two-sided). I did not re-derive any of them.
- `three_bodies/leaves/s1-escape-and-return-endpoint-hypotheses.md`: **read** sections on DR
  and section 6 item 2 (the exponent). Quoted for the claim `gamma = 5/2`.
- `three_bodies/leaves/README.md` and `LEAF_B.md`: read for status and context.
- Note 87 and note 18: **not read here.** They stand behind H3 only through the leaf above.
- Hand joins (no program checks them):
  1. Theorem B itself (two-sided, with the sign of `A(t)` as written). It is conditional on H3.
  2. `|N'| = |h|/R^2` for `N = Y/R`, `h = Y x V` (a vector identity: `N' = (h x N)/R^2`).
  3. The axes `i, j` in `A(t)` are the launch axes (fixed at `t = 0`), as in note 87's `M0`.
  4. `|mu| <= 1`, `e0 <= 1`, `|c0| <= 1/2` (true: `kappa` in `(0,1)`, `|N.i N.j| <= 1/2`).
- A float run was made for one number only: `I3 S^(3/2)` for a pure radial Kepler leg
  (see section 5). It is **evidence**, not proof. The proof does not use it.

## 1. Statement, and what it needs fixed

The task statement is well posed with these readings.

- **Admitted launch.** The range of Theorem B: `kappa` in `(0,1)`, `mu = 1 - kappa != 0`,
  `a0 = 1`, `1/10 <= e0 <= 9/10`, `|h0| <= 4`, `S = R0 >= S*`, with `S* >= 10^12`.
  Time `t0 = 0` at `R = S`; `t1 = T` is the first return to `R = S`.
- **Turn radius** `B` is the maximum of `R` on the leg. The excursion has a turn, so `B > S`.
  The claim is for `B >= 2S`.
- `c0 := (N0.i)(N0.j)`, with `N0 = N(0)`, and `i, j` the launch axes of Theorem B.
- The claim "`c` independent of `B`" is read as: `c` depends on `mu, e0, c0` only. It cannot
  be independent of those, since for `mu = 0` or `c0 = 0` the leading term is zero.

**Theorem (sharp exponent).** Take a launch as above with `h0 = 0` (exactly radial), or with
`|h0| <= S^(-1)` (near radial), and `c0 != 0`. Put `m = |mu| e0^2 |c0|`. Assume `S >= 10^6/m`
(with `S >= 10^12`). Then for every excursion whose turn radius is `B >= 2S`

        | |s|(T) - |s|(0) |  >=  3 m S^(-3/2)   (for h0 = 0),

and `>= 2.9 m S^(-3/2)` for `|h0| <= 1/S`. Also, for every `t` on the excursion
`| |s|(t) - |s|(0) | <= 21 S^(-3/2) + 3*10^5 S^(-5/2)` (pointwise, from the two-sided Theorem B: `|s| - |s0|` is `(15/2) mu e0^2 G` up to the remainder, and `(15/2) * 0.81 * (33/20) <= 10.1`, so `21` is safe; note `|A| <= 21` bounds `|s|^2`, not `|s|`),
so the pointwise exponent is `3/2` and it is attained at `t = T`.

Existence: such excursions exist for every `S`, see section 4.

## 2. Proof

Write `y = S^(-1/2)`, `I3 = int_0^T dt/R^3`, `G = G(T) = int (N.i)(N.j) dt/R^3`.

**Step 1 (speed cap).** A turn occurs, so Lemma I gives `v0 <= (3/2) y`. J2 with
`1/R <= 1/S` gives `v^2 <= v0^2 + 104 y^4`, so `|v| <= 1.52 y` for the whole excursion.
(Theorem `speed_cap_on_excursion`.)

**Step 2 (lower bound on `I3`).** On each of the two monotone legs `dt = dR/|v|`. Since
`B >= 2S`, each leg crosses `[S, 2S]`. Then

        I3 >= 2 int_S^{2S} dR / (R^3 * 1.52 y) = 2 (3/8) S^-2 / (1.52 y) >= 0.49 y^3.

(Theorem `i3_lower_constant`.) Lemma I (I3) gives the upper bound `I3 <= 3.3 y^3`. So
`I3` is of **exact** size `S^(-3/2)`, uniformly in `B >= 2S`. The constant `0.49` is crude.

**Step 3 (`N` is nearly constant).** `|N'| = |h|/R^2`. With `h0 = 0`, Lemma I and the
bootstrap give `|h| <= |h - h0| <= 200 y^3`; and `I2 <= 3.3 y`. So
`|N - N0| <= 200 y^3 * 3.3 y = 660 y^4`. With `|i| = |j| = 1` and `|N| = |N0| = 1`,

        |(N.i)(N.j) - c0| <= 2 |N - N0| <= 1320 y^4.

For `|h0| <= y^2` the same gives `<= 1320 y^4 + 2*3.3 y^3 <= 7 y^3`, which is
still `<< |c0|` once `y^2 <= m/10^6`; then replace `1320 y^4` by `7 y^3` below (the final
constant drops from `3` to `2.9`, as the arithmetic has room; this variant is not in
the program, only the `h0 = 0` case is).

**Step 4 (`G` has the sign of `c0` and exact size).** Since `|mu| e0^2 <= 1` gives `|c0| >= m >= 10^6 y^2 > 1320 y^4`,
the integrand has the sign of `c0` everywhere, so

        |G| >= (|c0| - 1320 y^4) I3 >= 0.49 y^3 (|c0| - 1320 y^4).

**Step 5 (spin).** Theorem B (two-sided): `|s|(T) = |s0| + (15/2) mu e0^2 G + rho`,
`|rho| <= 3*10^5 y^5`. Hence

        | |s|(T) - |s0| | >= (15/2) |mu| e0^2 |G| - 3*10^5 y^5.

With `7.5 * 0.49 = 3.675`: this is at least `3.675 m y^3 - 4851 y^7 - 3*10^5 y^5`. From
`y^2 <= m/10^6` we get `3*10^5 y^5 <= 0.3 m y^3`. From `y <= 10^-6` and `m >= 10^6 y^2`
we also get `0.3 m y^3 >= 3*10^5 y^5 >= 4851 y^7` (as `y^2 <= 10^-12`). So the difference is at least `3 m y^3`. (Theorem `net_drift_lower_bound`.)

**Step 6 (pointwise).** `|(15/2) mu e0^2 G(t)| <= 10.1 y^3` (Theorem B, `|G| <= (33/20) y^3`; `|A| <= 21 y^3` is for `|s|^2`). The same Theorem B gives the
upper bound. Step 5 shows it is attained at `t = T`. QED, conditional on Theorem B.

Note: `|G(t)|` is monotone in `t` for exactly radial motion (sign-definite integrand),
so the net change at `T` is also the **maximum** over the excursion, up to `3*10^5 y^5`.

## 3. Why the "5/2" in `s1-escape` cannot hold

`s1-escape` asks that `da, ds <= C S^-gamma` with `gamma = 5/2`. By the theorem, `ds` over a
radial excursion with `mu c0 != 0` is `>= 3 m S^(-3/2)`. For any `C`, take
`S > (C/(3m))^2`: then `C S^(-5/2) < 3 m S^(-3/2)`. So **DR with `gamma = 5/2` is false for
`ds`** on these launches. The leaf's own guess (`3/2`, "unaveraged") was right, and the
averaging does **not** gain two powers on the net change. Averaging only removes the
fast inner phase. What is left, `A(t)`, is a slow secular quadrupole torque.

What does hold with `5/2` is the **residual** after subtracting the leading term (Theorem B):

        | |s|(t) - |s0| - (15/2) mu e0^2 G(t) | <= 3*10^5 S^(-5/2).

And for the energy, Theorem A gives `|da|` of order `S^-3`, better than `3/2`. The
exponent `3` for `da` is not claimed sharp here.

**Corrected DR.** `da <= C S^-3`, `ds <= C S^(-3/2)` (sharp), and
`ds - (15/2) mu e0^2 G <= C S^(-5/2)`, where `G` is the explicit integral along the true motion.
Where `mu = 0` or `c0 = 0` along the whole leg, the leading term vanishes and `5/2` is then
the claim; that is a special case, not the general one.

## 4. Existence of admitted excursions

Take `h0 = 0`, `v0^2 = 1.5/S`. J2 at `R = 3S` gives `v^2 >= 1.5/S + 2/(3S) - 2/S - 104/S^2 > 0`,
while `v^2` at `R = 5S` would be `<= 1.5/S + 0.4/S - 2/S + 104/S^2 < 0`, impossible. So `v`
reaches 0 inside `(3S, 5S)`: a turn with `B >= 2S`. The theorem covers **every** excursion
with `B >= 2S`, so no more is needed. Whether every value of `B` in `[2S, infinity)` is
reached as `v0` varies is a continuity statement (the turn is transversal since `v' < 0`);
I record it as a hand join, not shown, and the theorem does not use it.

## 5. Float evidence (not proof)

Pure radial Kepler leg (`Lambda = 1`, no inner perturbation), `S = 1`:
`I3 S^(3/2) = 2 int_S^B dR / (R^3 sqrt(2(1/R - 1/B)))`.

| B / S | I3 S^(3/2) |
| --- | --- |
| 2 | 1.3333 |
| 3 | 1.2830 |
| 10 | 1.0733 |
| 100 | 0.9568 |
| 10^4 | 0.9430 |

The limit `B -> infinity` is `(2 sqrt 2 / 3) = 0.9428`. These are bounded between `0.94` and
`1.34`, as Steps 2 and (I3) say, with room against the crude `0.49`. The numbers for the
`|s|` change were **not** computed (no inner integration was run).

## 6. Consequences for the margin chain M1 and for S*

1. The hand-over loss `da, ds` cannot be made smaller than `S^(-3/2)`. Any margin argument
   that needs `loss <= C S^(-5/2)` is chasing something false.
2. A margin `J0 > 0` survives the excursion if `J0 > 22 S^(-3/2) + O(S^(-5/2))`. So
   `S* >= (22/J0)^(2/3)`. This is a **smallness argument that works only for margins of fixed
   size.** Launches with `|J0| = O(S^(-3/2))` (a thin band around the hit boundary
   `|s|^2 = kappa d (2 - d/a)`) are **not** decided by smallness, since `A(t)` is of the same
   size as `J0`. There the sign of `mu c0` and the value of `G(t)` decide it. Note 87
   sections 7 and 8 treat that sign, per the leaf; not read here.
3. So M1 needs a different mechanism near the boundary: use the explicit `G(t)`
   (exact, sign-definite on a radial leg) instead of an `O(S^-gamma)` drift bound. In that
   band the claim can only be "the sign of `J0 + A(t)` is as computed", never
   "`J0` is unchanged".
4. The sign of `A(T)` on a radial leg is the sign of `mu c0`, and a hit is possible when it
   is negative and `J0` is within `S^(-3/2)` of the boundary. That matches the note 87
   remark quoted in the leaf (section 6).

## 7. What is left (smaller statements)

- **(a)** Theorem B, two-sided, without H3: re-derive note 87 section 3 (hand). The whole
  result rests on this. If H3 fails with a constant `K S^(-3/2)` the conclusion changes.
- **(b)** Continuity and monotonicity of `v0 -> B` (hand; section 4).
- **(c)** Near-radial case `|h0| <= 1/S` in the program (only `h0 = 0` is checked; the
  change is one line in Step 3).
- **(d)** Which axes `i, j` Theorem B uses for later times (`b` moves by `<= 3*10^-14`;
  for the launch axes, no change).

## Files

`three_bodies/leaves/r2-g1-drift-true-exponent-sharp.totum.py` (6 theorems; 2 named sorries:
`theorem_B_two_sided_input` and `lemma_I_inputs`).
