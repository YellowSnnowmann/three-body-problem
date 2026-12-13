# b4-m2-transfers-a7-band-reachability: the band gate polynomial, and the backward orbit of the witness

Serves node **M2** (a change of the nearest pair) of [LEAF_B.md](../../LEAF_B.md). Residual ids
**m2-transfers-r15** (band gate) and **m2-transfers-r14** (reachability), of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 7. Program:
[b4-m2-transfers-a7-band-reachability.chem.py](b4-m2-transfers-a7-band-reachability.chem.py)
(18 theorems, 1 named `sorry`, 8 resting on `given` assumptions; `--sorries` lists the one).

**Status: r15 proved; r14 reduced, its state-level question decided.**

* **(1) The gate polynomial has one turn, and the two checks cover the band (r15).** For every
  `A, B > 0`, `h >= 1`, `0 < t < 1`: `y^3 F_h'(y) = 2 A B (A + B y)(y^3 - h^2)`, so `F_h` falls
  while `y^3 < h^2` and rises while `y^3 > h^2`; the single turn is at `y = h^(2/3) >= 1`. The two
  checks `K > F_h(t)` and `K > F_h(1+h)` therefore exclude `F_h` on all of `[t, 1+h]` (Lemmas 2
  and 3). The **geometry of note 107 section 1** is now hand-proved, not assumed: it gives
  `K <= F_h(y)` in the band, against the checks, so the band has `y < t`. The previous version of
  this leaf carried the geometry as the named `sorry` `note_107_geometry`; that sorry is **gone**,
  replaced by machine-checked algebra (`the_gate_quotient_*`) plus the hand proofs of section 3.
* **(2) The band witness is off-target, and its backward orbit is a fly-by (r14).** The witness of
  `m2-band-transfer` section 3 is not a switch state under the repo rule (`r_ij / r_jk = 25.0025 >
  h_max = 501/500`), and its outer body `i` is **unbound** from the binary `jk` (positive outer
  Jacobi energy, exact). A converged float integration of its backward orbit (evidence only) shows
  a hyperbolic fly-by with a **single** closest approach and no apocentre over the whole window
  `[-300, 0]`. So the witness has **no earlier turn in that window**, the state-level refutation
  does **not** lift to the orbit level, and the reachability clause is unsupported by the
  dynamics there. The all-time question is not decided by the finite run (see section 5). The
  literal orbit claim is the named `sorry` `the_witness_backward_orbit_has_an_earlier_turn`.

No node closes. `strict_closed = false`.

## Joins made by reading, and sources

Joins that no program checks:

| Join | What it is | Status |
| --- | --- | --- |
| J-geom | The three inequalities of note 107 section 1 — `L^2 <= 2 T I`, `M I <= p^2(A y^2+B h^2)`, `U <= (A/y+B)/p` — for the actual configuration. | **Hand-proved here** (section 3), from the Cauchy-Schwarz inequality, the Jacobi identity and the triangle inequality. Not a `sorry`; no outside claim. |
| J-cover | A function that falls then rises on `[t, 1+h]` has its maximum at an endpoint. | The **decreasing** half is machine-checked (`the_checks_exclude_the_band_below_the_turn`); the **increasing** half is the same two-line transitivity with `(1+h)^2` in place of `t^2`, hand. |
| J-jacobi | `E = E_pair + T_far - U_far`, so `u_P = U_far - T_far`. | Proved in [b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md) (read). Used only to read the margin; the witness numbers are computed directly, not from it. |
| J-turn | A turn is an apocentre of the far body beyond a section `S1`: `R' = 0`, `R'' <= 0`, `R >= S1`. | [b4-m2-transfers-orbit-level-carry](b4-m2-transfers-orbit-level-carry.md) (read); matches `LEAF_B.md`. |
| J-orbit | Reachability of the witness from an earlier turn. | **Open**; the leaf's r14 question. Evidence (section 4) says there is no such turn. |
| J-float | The adaptive RK45 integration of section 4. | Floats, evidence only. Not used in any theorem. |

Sources, with read status:

| Source | Status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md` | read in full (sections 1 to 4) |
| `three_bodies/leaves/m2-gate-exact-decision.md` + `.chem.py` | read in full (Lemma 1 is the same derivative identity) |
| `three_bodies/leaves/m2-band-transfer.md` + `.chem.py` | read in full (the witness is its section 3) |
| `three_bodies/leaves/m2-infinite-switches-time.md` | read, sections 2 and 3 |
| `three_bodies/leaves/b4-m2-transfers-witness-reachability.md` + `.chem.py` | read in full (the off-target finding D1) |
| `three_bodies/leaves/b4-m2-transfers-orbit-level-carry.md` | read in full (J-turn) |
| `three_bodies/leaves/b4-m2-transfers-jacobi-chart-and-energy.md` | read in full (J-jacobi) |
| `three_bodies/leaves/s2-hysteresis-dwell-time.md`, `s2-switch-certificate-carry.md` | read (the switch rule) |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` | read |
| Whittaker, Szebehely, Marchal-Bozis, notes 92, 108, 180, 182 | **not read** for this leaf. Nothing rests on them |

No outside paper is used. No float enters any theorem; section 4 floats are marked as evidence.

## 1. The gate polynomial and its single turn (r15)

Notation of note 107, `G = 1`: masses `m_i, m_j, m_k`, `M = m_i+m_j+m_k`, `W = -E > 0`,
`L` the angular momentum, `A = m_j m_k`, `B = m_i(m_j+m_k)`, `K = 2 W M L^2`, `p = min(r_ij, r_ik)`,
`l = r_jk`, `y = l/p`, and

    F_h(y) = (A/y + B)^2 (A y^2 + B h^2).

The gate is the pair of arithmetic checks `K > F_h(t)` and `K > F_h(1+h)` for some `0 < t < 1`,
`h >= 1`. Write `f(y) = (A + B y)^2 (A y^2 + B h^2)`, so `F_h = f/y^2`.

**Lemma 1 (derivative identity).** `y^3 F_h'(y) = y f'(y) - 2 f(y) = 2 A B (A + B y)(y^3 - h^2)`.
Checked for all values (`the_ratio_polynomial_has_the_derivative_of_note_107`). So `F_h'` has the
sign of `y^3 - h^2`.

**Lemma 2 (single turn).** `F_h` strictly decreases while `y^3 < h^2` and strictly increases while
`y^3 > h^2`; the turn is at `y = h^(2/3)`, and since `h >= 1`, `h^(2/3) >= 1`.

*Proof.* The two monotonicity inequalities are checked as polynomial inequalities, cleared of the
positive denominators:

* before the turn, for `0 < t <= y` and `y^3 <= h^2`: `f(y) t^2 <= f(t) y^2`, i.e. `F_h(y) <= F_h(t)`
  (`the_ratio_polynomial_is_strictly_decreasing_before_the_turn`);
* after the turn, for `h^2 <= y^3` and `y <= 1+h`: `f(y)(1+h)^2 <= f(1+h) y^2`, i.e.
  `F_h(y) <= F_h(1+h)` (`the_ratio_polynomial_is_strictly_increasing_after_the_turn`).

The turn location is `the_turn_of_the_ratio_polynomial_is_at_or_above_one`: from `h >= 1` and
`y^3 = h^2`, `y >= 1`. []

**Lemma 3 (the two end checks cover the band).** If `K > F_h(t)` and `K > F_h(1+h)` for `0 < t < 1`
and `h >= 1`, then `K > F_h(y)` for every `y` in `[t, 1+h]`.

*Proof.* `F_h` falls then rises with a single interior minimum at `h^(2/3) ∈ [1, 1+h]`, so its
maximum on `[t, 1+h]` is at an endpoint. Equivalently, by the trichotomy of the reals, either
`y^3 <= h^2` (then `F_h(y) <= F_h(t) < K` by Lemma 2) or `y^3 >= h^2` (then
`F_h(y) <= F_h(1+h) < K`).

The decreasing side is machine-checked: from `y >= t`, `y^3 <= h^2`, the decreasing inequality and
`K > F_h(t)`, `the_checks_exclude_the_band_below_the_turn` shows `K y^2 > f(y)` (i.e. `K > F_h(y)`).
The increasing side is the identical transitivity with `(1+h)^2` in place of `t^2`: from
`f(y)(1+h)^2 <= f(1+h) y^2` and `K(1+h)^2 > f(1+h)`, `f(y)(1+h)^2 < K(1+h)^2 y^2`, and dividing by
the positive `(1+h)^2` gives `F_h(y) < K`. This last step is hand join J-cover (the chemlean search
does not chain the two large polynomial inequalities). []

At `h = 1` the two numbers are `F_1(1) = (A+B)^3` and `F_1(2) = (A/2+B)^2 (4A+B)`, checked in
`at_h_equal_one_the_two_end_checks_are_the_task_numbers`. So the gate holds iff
`K > max((A+B)^3, (A/2+B)^2(4A+B))`, the task's statement.

## 2. The band gives `K <= F_h(y)` (r15, the algebra)

The program decomposes the quotient bound into three blocks. With `P = A y^2 + B h^2` and
`Q = A + B y`, set

    B1 = P (Q^2 - U^2 y^2 p^2),   B2 = U^2 y^2 (p^2 P - M I),   B3 = M y^2 (U^2 I - 2 (U-T) L^2).

**Lemma 4 (identity).** `Q^2 P - 2 (U-T) M L^2 y^2 = B1 + B2 + B3`
(`the_gate_quotient_identity`, a polynomial identity checked for all values).

**Lemma 5 (the blocks are nonnegative).** For `A, B, M, p, y, U, I, T, L > 0`, `h >= 1`,
`W = U - T >= 0` and the three geometry inequalities of section 3:

* `B1 >= 0` (`the_gate_quotient_left_block_is_nonnegative`) from `U y p <= Q`, the cleared form of
  `U <= (A/y+B)/p`;
* `B2 >= 0` (`the_gate_quotient_middle_block_is_nonnegative`) from `M I <= p^2 P`;
* `B3 >= 0` (`the_gate_quotient_right_block_is_nonnegative`) from `L^2 <= 2 T I`, because
  `U^2 I - 2 (U-T) L^2 = I (U-2T)^2 + 2 (U-T)(2 T I - L^2) >= 0`.

Hence `B1 + B2 + B3 >= 0` (`the_gate_quotient_sum_is_nonnegative`), and by Lemma 4

    K y^2 = 2 (U-T) M L^2 y^2 <= Q^2 P = (A + B y)^2 (A y^2 + B h^2),

i.e. `K <= F_h(y)`. (The last substitution, `B1+B2+B3 = Q^2 P - K y^2`, is the identity of Lemma 4;
it is one line and is the only join between Lemmas 4 and 5.)

**Conclusion of r15.** In the band `y <= 1+h` (section 3). If also `y >= t` then `y ∈ [t, 1+h]`,
where Lemma 3 gives `K > F_h(y)`, against `K <= F_h(y)` from Lemma 5. So `y < t` throughout the band,
which is the gate `the_gate_forces_y_below_t_in_the_band` of `m2-band-transfer`.

## 3. The geometry of note 107 section 1, hand-proved (J-geom)

In the centre frame (`G = 1`), with `I = Σ m_a |r_a|^2`, `T = Σ m_a |v_a|^2/2`,
`U = Σ_{a<b} m_a m_b / r_ab` (positive), `L` the angular momentum, `W = -E = U - T` (negative
energy, so `W > 0`), and the band `max(r_ij, r_ik) <= h p`, `p = min(r_ij, r_ik)`, `l = r_jk = y p`:

1. **`L^2 <= 2 T I`.** `L = Σ m_a (r_a × v_a)`, so `|L| <= Σ m_a |r_a| |v_a| <= (Σ m_a |r_a|^2)^{1/2}
   (Σ m_a |v_a|^2)^{1/2} = (I · 2T)^{1/2}`: the triangle inequality for the cross product, then
   Cauchy-Schwarz. Square.
2. **`M I = Σ_{a<b} m_a m_b r_ab^2`.** The Jacobi identity. In the centre frame `Σ m_a r_a = 0`, so
   `Σ_{a<b} m_a m_b |r_a-r_b|^2 = Σ_a m_a |r_a|^2 (M - m_a) + Σ_a m_a^2 |r_a|^2 = M I`. (The cross
   term `-2 Σ_{a<b} m_a m_b r_a·r_b = -|Σ m_a r_a|^2 + Σ_a m_a^2 |r_a|^2 = Σ_a m_a^2 |r_a|^2`.)
3. **`M I <= p^2 (A y^2 + B h^2)`.** By 2, `M I = m_i m_j r_ij^2 + m_i m_k r_ik^2 + m_j m_k r_jk^2`.
   The band gives `r_ij, r_ik <= h p`, and `r_jk = l = y p`, so `M I <= m_i(m_j+m_k) h^2 p^2 +
   m_j m_k y^2 p^2 = p^2 (B h^2 + A y^2)`.
4. **`U <= (A/y + B)/p`.** `r_ij, r_ik >= p` and `r_jk = y p`, so `U <= (m_i m_j + m_i m_k)/p +
   m_j m_k/(y p) = (A/y + B)/p`.
5. **`y <= 1+h`.** `r_jk <= r_ij + r_ik` (triangle); if `r_ij = p` then `r_ik <= h p` and
   `l <= (1+h) p`, so `y <= 1+h`; the case `r_ik = p` is symmetric.

Then `K = 2 W M L^2 <= 2(U-T) M (2 T I) = 4 M I T (U-T) <= M I U^2 <= p^2 (A y^2+B h^2)
((A/y+B)/p)^2 = F_h(y)`, where `4 T (U-T) <= U^2` is `(U-2T)^2 >= 0`. These five facts are J-geom;
they are proved above, so they are **not** a `sorry`. In the program they enter Lemma 5 as `given`
hypotheses (the three inequalities), exactly as displayed.

## 4. The band witness, exactly (r14)

The witness of `m2-band-transfer` section 3, re-checked here (not trusted). Masses
`(i, j, k) = (7/20, 21/100, 11/50)`. Half angle `sin(th/2) = 200/10001`, `cos(th/2) = 9999/10001`,
so `i = (0,0)`, `j = (1,0)`, `k = (cos th, sin th)`. Velocities
`v_i = (-13/10, -103/50)`, `v_j = (53/100, 161/100)`, `v_k = (-28/25, -197/100)`, before removing
the centre of mass.

Exact results (each checked by the program, no float):

| Quantity | Exact value | Decimal (to read) |
| --- | --- | --- |
| `r_ij = r_ik` | `1` | 1 |
| `r_jk` | `400/10001` | 0.039996 |
| `E` | `-132727/2600000` | -0.05105 |
| `E_ij` | `1648269/1600000` | 1.0302 |
| `u_ij = E_ij - E` | `22489313/20800000` | 1.0812 |
| `E_ik` | `-56441/760000` | -0.07426 |
| `u_ik = E_ik - E` | `-286713/12350000` | -0.02322 |
| `E_jk` | `-5510043/17200000` | -0.32035 |
| `u_jk = E_jk - E` | `-60216037/223600000` | -0.26930 |

* The nearest pair is `jk` (`r_jk = 0.04 < 1`), and `i` is the far body at distance about 1 from
  both. This is the only self-consistent hierarchy: `E_jk < 0` (a bound pair) while `E_ij > 0` and
  `E_ik < 0` are inconsistent as a pair with a far body.
* **The outer body is unbound.** The outer Jacobi energy of `i` relative to the binary `jk` is
  positive: `T_i^2 R_i^2 > B_i^2` with `B_i = m_i(m_j+m_k)` (checked exactly,
  `the_outer_body_is_unbound_from_the_binary_at_the_witness`). The third body `k` is instead bound
  to the pair `ij` (`T_k^2 R_k^2 < B_k^2`).
* `u_ij > 0` and `u_ik < 0` at the same state: the state-level refutation (A) of `m2-band-transfer`
  is reproduced exactly.
* **The witness is not a switch state.** Under the repo hysteresis rule a change of the nearest
  pair needs `r_ij = h r_jk` with `h ∈ (1, h_max]`, `h_max = 501/500`
  ([s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md), [s2-switch-certificate-carry](s2-switch-certificate-carry.md)
  section 1). Here `r_ij / r_jk = 10001/400 = 25.0025 > 501/500`, so no such `h` exists
  (`the_witness_is_not_a_switch_state`). The geometric equality `r_ij = r_ik` is **not** a change of
  the nearest pair. This is the exact obstruction of r14: the state-level refutation is
  **off-target** — it is not about a transfer at all.

## 5. The backward orbit: a fly-by, no earlier turn (r14)

A float integration of the exact centre-frame start (adaptive Dormand-Prince RK45, `rtol 1e-12`,
`atol 1e-14`, `G = 1`), run in a scratch directory outside the repo. This is **evidence only**; it
is not used in any theorem. Time is reversed (`s = -t`), so the run starts at the witness and goes
into the past.

* **Backward to `s = 300` (`t = -300`).** `824983` steps; energy drift `1.05e-8`. All three gaps
  stay above `0.005506 > d = 1/1000` (the `jk` pericentre of the tight binary). The distance `R_i`
  of `i` from the `jk` centre has **exactly one** critical point: a minimum `R_i = 0.84374` at
  `t = -0.279`. It decreases from `1` to that minimum and then increases monotonically to `502.30`
  at `t = -300`. The derivative `dR_i/ds` changes sign **once** in the whole window. So there is
  **no apocentre** of the far body `i` — no turn — anywhere in `[-300, 0]`.
* The two other candidate hierarchies are not inner pairs: `r_ij` tracks `R_i` (both about `1` at
  `t = 0`, both receding), so `r_ij` is never small against `R_k`; and `r_ik` likewise. The only
  pair that is hierarchically close is `jk`, whose far body is `i`.

So the backward orbit is a hyperbolic fly-by of `i` past the binary `jk`: `i` comes in from
infinity, has a single closest approach at `t = -0.279`, and recedes again. There is no excursion
structure, hence no earlier turn of any inner pair, hence no earlier turn of positive margin. This
is consistent with the exact fact that `i` is unbound at the witness.

**Consequence.** The state-level refutation (A) of `m2-band-transfer` is **off-target**: the witness
is not a switch state (section 4, exact), and its own backward orbit is a fly-by with no turn in the
window `[-300, 0]`. So it
does not refute the orbit-level reading of the task. This agrees with the off-target finding (D1) of
[b4-m2-transfers-witness-reachability](b4-m2-transfers-witness-reachability.md), now with the
correct dynamics, a converged integration, and the window to `t = -300`.

**What is not proved.** The claim "the state lies on a safe orbit having an earlier turn of margin
`e > 0`" is **not proved**. The finite-window run shows no such turn in `[-300, 0]`, but it does
not decide the all-time question: the run stops at `t = -300`, and the total energy is negative, so
the long-time behaviour (in particular whether `i` turns around at a large radius) is not settled
by the window. A **validated** (interval) backward
integration was **not** run: the repo's engine
([b4-s2-tail-b4-finite-validated-return-engine](b4-s2-tail-b4-finite-validated-return-engine.md))
is itself conditional on named `sorry`s, and even a validated run over a finite window would
certify the **absence** of a turn there, not its presence; and the all-time statement (no turn at
all, or a turn beyond `t = -300`) needs the escape of `i` from `jk` to persist, which is nodes R and
O. So residual r14 is reduced to that all-time statement, and the finite evidence points to "no
turn". The named `sorry` `the_witness_backward_orbit_has_an_earlier_turn` records it.

## 6. What is proved, and the corrected statements

* **(P1, proved, r15).** Lemmas 1 and 2: the derivative identity, one turn at `h^(2/3) >= 1`, the
  two monotonicity inequalities, the `h = 1` numbers. Machine-checked for all values.
* **(P2, proved, r15).** Lemma 3, the decreasing half machine-checked, the increasing half by the
  same transitivity (J-cover). So the two checks cover `[t, 1+h]`.
* **(P3, proved, r15).** Lemmas 4 and 5: `K <= F_h(y)` in the band, from the geometry. The algebra
  is machine-checked; the geometry is hand-proved in section 3 (J-geom). Hence `y < t` in the band.
* **(P4, proved, r14).** The exact geometry and sign facts of the witness, and that it is **not a
  switch state** (off-target). Machine-checked.
* **(P5, not proved, r14).** The existence of a safe backward orbit with an earlier turn of positive
  margin. The finite-window evidence (section 5) shows no such turn in `[-300, 0]`; the all-time
  question is open. Corrected statement: *the witness is off-target; the state-level refutation does
  not lift to the orbit level, and the orbit-level reachability is unsupported by the finite-window
  dynamics but not decided.*

## 7. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a7-band-reachability.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a7-band-reachability.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-a7-band-reachability.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-a7-band-reachability.chem.py
```

`uv run chemlean` reports `not finished (18 theorems; resting 1 on sorry, 8 on assumptions)` and
exit 0; the `@main` output is

```text
E    = -132727/2600000
E_ij = 1648269/1600000   u_ij = 22489313/20800000
E_ik = -56441/760000   u_ik = -286713/12350000
E_jk = -5510043/17200000   u_jk = -60216037/223600000
outer body 0: T^2 R^2 > B^2 is True
outer body 1: T^2 R^2 > B^2 is True
outer body 2: T^2 R^2 > B^2 is False
not a switch state: r_ij > (501/500) r_jk is True
```

`--sorries` lists exactly:

1. `the_witness_backward_orbit_has_an_earlier_turn` (r14; the open point).

The `note_107_geometry` sorry of the previous version of this leaf is **gone**. `ruff check` passes;
`ruff format --check` passes. Float integrations (evidence only, scratch dir outside the repo,
adaptive Dormand-Prince RK45, `G = 1`, `rtol 1e-12`, `atol 1e-14`): backward to `s = 300`, energy
drift `1.05e-8`, min gap `0.0055063`, `R_i` single minimum `0.84374` at `t = -0.279` then monotone to
`502.30`, one sign change of `dR_i/ds`. Full `ruff`, `pytest` and `--sorries` on
`general_theorem.chem.py` are the final judge's job. Only the two assigned files were written;
nothing was committed.
