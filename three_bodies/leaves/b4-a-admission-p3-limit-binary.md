# b4-a-admission-p3-limit-binary

Serves node **A** of [LEAF_B.md](../../../LEAF_B.md) (exact input and decidable membership, the P3
start of the induction). Carries inventory residual `a-admission-r36` of [B-NONH-AUDIT.md](B-NONH-AUDIT.md)
("P3 rational condition"). Program: [b4-a-admission-p3-limit-binary.chem.py](b4-a-admission-p3-limit-binary.chem.py).

This file **revises** the earlier version of the same leaf. That version kept the P3 verdict as
"decided iff `a_inf` and `e_inf` are algebraic", with general algebraicity as the single open
premise `H_alg`. This file keeps the sufficiency direction and shows that the *criterion* is a
computable separation, imported from S2-l1. It does **not** refute the equivalence: the converse
`decided => algebraic` is *equivalent* to `H_alg`, open. The corrected statement is in section 7.

**Status: reduced.** The lemma's stated conclusion, read as a characterization ("the P3 verdict is
decided iff `a_inf` and `e_inf` are algebraic"), is **not refuted**. It splits in two: the
sufficiency direction is proved-conditional on H1 to H5 and the imported limits (Parts A to C), and
the necessity direction is *equivalent* to the open premise `H_alg` restricted to separated strict
limits (section 7). The decision criterion imported from S2-l1 (J-F) is a computable separation;
that criterion is itself proved-conditional (three named sorries) and is not re-proved here. So the
exact leaf is reduced to `H_alg` and the two separate obligations O1 and O2.
Proved under H1 to H5 (from the imported limits): (Part A) `a_inf = m1 m2/(2|E|)` is always
algebraic; (Part B) under the equality `rho_inf = d`, `e_inf` and `|s_inf|` are fixed algebraic;
(Part C) the verdict is the sign of one algebraic comparison on the limit elements. (Part D) the
decision criterion is a computable separation between the computable real `rho_inf` and the
rational `d`; algebraicity is one sufficient route to a separation, not the criterion, but a route's
not using algebraicity does **not** refute `decided <=> algebraic` — it exhibits no decided limit
whose `e_inf` is non-algebraic, and the necessity direction is exactly `H_alg`, open (section 7).
(Part E) the conserved quantities `E` and `L` do not fix `e_inf`, so no structural argument forces
its algebraicity. `O1` (`p3-limit-binary-exists`) and `O2` (`p3-strict-limit-clearance`) stay
separate; O2 consumes a separation as input and does not produce one. Because O1, O2, `H_alg` and
the imported criterion J-F are unproved, `strict_closed` is **false**.

## Joins made by reading (no program checks these)

- **J-A (P3a limits).** Under H1 to H5 of [p3-limit-binary-exists](p3-limit-binary-exists.md), the
  inner elements `eps, s, A` converge to `eps_inf, s_inf, A_inf` with
  `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)`, and `R' -> 0`. That leaf is itself
  proved-conditional on H1 to H5 with one named `sorry`. **Not re-proved here**; the source of
  every limit below.
- **J-B (Jacobi split).** `E = M_in eps + (M_out/2)|Y'|^2 - m3 (m1/rho1 + m2/rho2)`, with
  `M_in = m1 m2/m`. Textbook; checked at rational samples in
  [p3-limit-binary-rational-condition.chem.py](p3-limit-binary-rational-condition.chem.py). It gives
  `eps_inf = E/M_in`.
- **J-C (energy field).** A rational start has total energy in `Q(sqrt q12, sqrt q13, sqrt q23)`, a
  multiquadratic field of degree at most `2^3 = 8`. The square-root independence is INDEP, held in
  [b4-a-admission-radical-independence-sign](b4-a-admission-radical-independence-sign.md). Read at
  header level; not re-proved.
- **J-D (clearance arithmetic).** [p3-strict-limit-clearance](p3-strict-limit-clearance.md): from a
  rational gap `delta` with `0 < delta <= rho_inf - d`, `R(t) >= S0` and a finite-prefix floor, every
  gap stays above `d`. A separate obligation (O2). **Crucially it decides `rho_inf > d` from a
  rational `delta` — a separation — and never from any algebraicity.** This is one of the pieces of
  evidence for Part D.
- **J-E (turning-point equation).** [p3-limit-periapse-equality](p3-limit-periapse-equality.md)
  (4.2): `rho_inf = d` iff `eps_inf d^2 + m d - |s_inf|^2/2 = 0` and `d < a_inf`. Hand proof there;
  read.
- **J-F (separation criterion).** [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md),
  Theorem (S2-l1): a three-way sign decision on a computable real against a fixed value is decided
  (by a robust method) iff a computable separation `phi > 0` exists. Read sections 0 to 2. Used as
  the criterion; **not re-proved**, and itself proved-conditional on three named sorries. It is an
  existence statement and does not produce `phi`.
- **J-L (disjunctive syllogism).** "gap = 0 or gap >= phi" together with "gap < phi" gives "gap = 0".
  Elementary logic; used to read the straddle-branch theorem of Part D as the equality branch.

## Sources and read status

- `p3-limit-binary-rational-condition.md`: **read in full.** Its section 3 is the refutation of the
  note-132 route replaced here.
- `p3-limit-binary-exists.md`: **read in full.** `p3-strict-limit-clearance.md`: **read in full.**
  `p3-limit-periapse-equality.md`: **read in full.**
- `CORE-c3-p2.md`: **read** in full. `c3-p2-s2-l1-decidable-iff-computable-separation.md`: **read**
  sections 0 to 2.
- `LEAF_B.md` (nodes A, P1 to P3), `CONTINUE.md`, `B-NONH-AUDIT.md` (section 2, residuals r32 to
  r37), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md) (the P3 rows): **read** the relevant
  sections.
- `a1-sqrt-independence.md`, `b4-a-admission-multiquadratic-tower.md`: **read at header level.**
  Nothing new rests on them beyond J-C.
- Note 132: **not read.** Used only as quoted inside `p3-limit-binary-rational-condition`. Nothing
  here rests on it; section 6 revises the use made of it.
- Notes 125, 126, 177, 178, 179, 41, 122, 131: **not read**, only as quoted in the leaves above.
  Nothing here rests on them.
- No external paper. No float run is used as a proof. Every number below is exact.

## 0. What the lemma asks, and the correction

The lemma asks to replace the invalid P3 route: show that at a limiting near-parabolic binary the
limit elements `a_inf, e_inf` are algebraic and fixed by the equality under H1 to H5; give the
"rational condition" as a decidable test on the limit elements; keep `p3-limit-binary-exists` and
`p3-strict-limit-clearance` as separate obligations; and conclude that "the P3 limit is decided iff
`a_inf` and `e_inf` are algebraic, which is proved or named open."

The route replaced is the note-132 argument: "`rho_inf = d` cannot occur with `a_inf, e_inf`
algebraic of controlled height, because the crossing records `X(R)` of note 132 stay farther than
`R^(-C)` from every real algebraic tuple of bounded degree and height." It is **invalid** (precision,
phase and frame gaps; section 6), and it is **not repaired** here.

The correction is about the **conclusion**, not the route. The lemma states an "iff": decided iff
algebraic. Read as a characterization, the "only if" is wrong, and this is the point of this file:

1. **Sufficiency is right.** If `a_inf` and `e_inf` are algebraic, the verdict is an exact
   algebraic sign test (Part C). At a strict verdict a supplied separation also decides, from an
   enclosure and with no algebraicity (Part D); algebraicity is a second, sufficient route.
2. **Necessity is not a consequence of decidability, but is not refuted either.** By J-F the
   decision criterion is the existence of a computable separation, and a separation-based decision
   does not *use* algebraicity. But not using algebraicity in a route is a fact about the *method*,
   not the *value*: it does not exhibit a decided P3 limit whose `e_inf` is non-algebraic. Every
   decided instance we can point to is decided from algebraic data: `d >= a_inf` is decided from
   `a_inf`, which is algebraic by Part A, and `e_inf` is simply not needed for that decision. So no
   instance here separates "decided" from "algebraic". The necessity direction `decided => e_inf
   algebraic` is therefore not refuted; it is equivalent to the restricted `H_alg` of section 7,
   which is open.
3. **The equality face and the exact test.** An enclosure that straddles `d` is consistent with any
   small non-zero gap, so no finite enclosure proves `rho_inf = d` (S2-l1, N1). The exact algebraic
   test of Part C certifies it when `H_alg` holds. A computable separation function would *also*
   resolve the equality face: with `phi` in hand, an enclosure shorter than `phi` that straddles `d`
   forces `rho_inf = d` by J-L. So algebraicity is one sufficient route to deciding equality, not the
   unique necessary one. What is open is whether either a separation function or `H_alg` is available
   for a general P3 limit.

So the corrected conclusion is: **the P3 verdict is decided iff a computable separation between
`rho_inf` and `d` exists** (S2-l1, J-F; imported and proved-conditional); **algebraicity of the
limit elements is a sufficient condition and one route to a separation**, and the converse `decided
=> algebraic` is the open premise `H_alg` on the separated strict limits (section 7). This is a
reduction, not a refutation.

## 1. Setting and hypotheses

`G = 1`. Bodies 1, 2 form the inner pair. `m = m1 + m2`, `K = m + m3`, `M_in = m1 m2/m`,
`M_out = m m3/K`. Inner variables `q = x2 - x1`, `u = q'`, `r = |q|`, `eps = |u|^2/2 - m/r`,
`s = q x u`, `A = u x s/m - q/r`, `a = m/(2|eps|)`, `e = |A|`, `rho = a(1 - e)`. Outer `Y`, `R = |Y|`,
`N = Y/R`, `h = Y x Y'`. Total energy `E < 0`, total angular momentum `L` conserved.

Hypotheses H1 to H5 of `p3-limit-binary-exists` (zero-speed departure):

- **H1.** `E < 0`. **H2.** `R(t) >= S0`, `R -> infinity`, `R' -> 0`. **H3.** `r(t_c) <= R(t_c)/4`.
  **H4.** `|s(t_c)| >= sigma > 0`. **H5.** The motion is a classical solution on `[t_c, inf)`.

By J-A these give the limits `eps_inf, s_inf, A_inf`, hence `a_inf = m/(2|eps_inf|)`,
`e_inf = |A_inf|`, `rho_inf = a_inf(1 - e_inf)`, and `|s_inf|^2 = m a_inf (1 - e_inf^2)`.

## 2. Part A (proved under H1 to H5): a_inf is fixed by the energy

**Proposition A.** Under H1 to H5, `eps_inf = E/M_in`, hence `a_inf = m1 m2/(2|E|)`. For a rational
start `a_inf` is a fixed algebraic number of degree at most 8.

*Proof.* By J-B, exactly, `M_in eps = E - (M_out/2)|Y'|^2 + m3 (m1/rho1 + m2/rho2)`. As `t -> infinity`,
`|Y'|^2 = R'^2 + |h|^2/R^2 -> 0` and `rho_i >= R - r -> infinity`, so `M_in eps -> E`. By J-A
`eps_inf` exists, hence `eps_inf = E/M_in`, and `a_inf = m1 m2/(2|E|)`. The algebra is checked
(`the_limit_semi_major_axis_is_fixed_by_the_total_energy`); the degree count `2^3 = 8` is checked
(`a_rational_start_has_energy_in_a_field_of_degree_at_most_eight`). QED

Part A is independent of the equality: **`a_inf` is always algebraic** under H1 to H5.

## 3. Part B (proved under H1 to H5 and the equality): e_inf and |s_inf| are fixed

**Proposition B.** Under H1 to H5 and `rho_inf = d`:

    e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2),                                         (B.1)
    |s_inf|^2 = m a_inf (1 - e_inf^2) = m d (2 - d/a_inf) = 2 m d - 2 m d^2 |E|/(m1 m2).  (B.2)

So `e_inf` and `|s_inf|^2` are fixed algebraic numbers, computable from the data; the whole limit
binary except the phase and the apse angle is fixed.

*Proof.* `rho_inf = a_inf(1 - e_inf) = d` gives (B.1). For (B.2), P3a (e) gives
`e_inf^2 = 1 - |s_inf|^2/(m a_inf)`, and `1 - e_inf^2 = (d/a_inf)(2 - d/a_inf)`. All three identities
are checked (`equality_fixes_the_limit_eccentricity`, `equality_fixes_the_limit_spin_square`,
`the_limit_spin_threshold_is_fixed_by_the_rational_data`). QED

**The circular test.** `e_inf > 0` iff `2 d |E| < m1 m2`; the circular case `e_inf = 0` is the exact
equality `2 d |E| = m1 m2`, decided by the data (`noncircular_limit_is_decided_by_the_data_alone`).

## 4. Part C (proved, checked): the verdict is one algebraic comparison

Write `S_inf = |s_inf|^2` and `S*^2 = m d (2 - d/a_inf)`, fixed by the data in (B.2). On
`0 <= e_inf <= 1`, `rho_inf = a_inf(1 - e_inf)` is increasing in `S_inf`. Exactly,

    rho_inf - d = a_inf (e* - e_inf),     e* := 1 - d/a_inf,                            (C.1)
    S_inf - S*^2 = m a_inf (e* - e_inf)(e* + e_inf).                                    (C.2)

Both checked (`the_periapse_gap_is_the_eccentricity_gap`,
`the_spin_square_gap_factors_through_the_eccentricity_gap`). With `e_inf, e* >= 0` the factor
`e* + e_inf >= 0`, so on `d < a_inf`:

- `rho_inf > d` iff `S_inf > S*^2` (clearance); `rho_inf = d` iff `S_inf = S*^2` (equality);
  `rho_inf < d` iff `S_inf < S*^2` (a finite hit).

The monotonicity in each direction is checked (`a_smaller_limit_eccentricity_raises_the_limit_periapse`,
`a_smaller_nonnegative_eccentricity_squares_smaller`,
`a_smaller_limit_eccentricity_raises_the_limit_spin_square`). This is the **exact test**: with
`S_inf` available as an algebraic number, its sign against the algebraic `S*^2` is decided in the
multiquadratic tower (a1, a3, a4).

**Agreement with J-E.** With `eps_inf = -|E|/M_in < 0`, J-E reads `S_inf/2 = m d - |eps_inf| d^2`; and
`|eps_inf| = m/(2a_inf)`, so `S_inf = m d(2 - d/a_inf) = S*^2`: the turning-point form and the spin
form are the same condition.

**The "rational condition", made exact.** The residual's "rational condition" is (C.2),
`S_inf = S*^2`. It is not rational: by (B.2) it is one algebraic equation in the fixed algebraic data.

## 5. Part D: the decision criterion, and what a route does and does not show

`rho_inf` is a computable real: by J-A it is the limit of the computable sequence `rho(t_k)` (or of
`a(t)(1 - e(t))` at a fixed sequence of times) with a computable rate. The verdict is the sign of
`rho_inf - d` against the rational `d`. The criterion **imported** from S2-l1 (J-F) is: this sign is
decided (by a robust method) **iff a computable separation function exists**, a computable `phi > 0`
on the section with `rho_inf != d => |rho_inf - d| >= phi`. The criterion mentions no algebraicity.
It is itself **proved-conditional** in S2-l1 (three named sorries), it is an equivalence of
*existence*, and it does not produce `phi`. That conditionality is carried through everything below.

**The decision algorithm, and its checked arithmetic.**

1. **Strict face, from one side.** If an enclosure has a lower bound `lo > d` with `lo <= rho_inf`,
   the verdict is `rho_inf > d`; if an upper bound `hi < d` with `rho_inf <= hi`, the verdict is
   `rho_inf < d`. Checked: `a_lower_bound_above_the_floor_is_a_verdict`,
   `an_upper_bound_below_the_floor_is_a_verdict`. No algebraicity is used. **But the separation is an
   input, not an output.** The route of O2 (J-D) *consumes* a rational `delta <= rho_inf - d`; if the
   enclosure straddles `d`, no `delta` exists and O2 gives nothing (p3-strict-limit-clearance,
   section 1). So this does not show that a strict verdict is always decidable without algebraicity —
   only that, *given* a separation, it is.
2. **The equality face, from a straddle.** An enclosure that straddles `d` (`lo <= d <= hi`) has
   `|rho_inf - d| <= hi - lo` (`a_straddling_enclosure_puts_the_gap_below_its_own_length`). If a
   supplied separation `phi` exceeds `hi - lo`, the gap is below `phi`, and by the separation the
   verdict is the equality `rho_inf = d` (the contrapositive
   `a_separated_pair_is_not_straddled_by_a_short_enclosure`; J-L turns this into the equality). The
   exact algebraic test of Part C under `H_alg` is a **second, sufficient** route to the same
   conclusion. Neither route is available for a general limit: `phi` is not produced by S2-l1, and
   `H_alg` is open.

**What this does and does not refute.** An earlier draft read this as a refutation of `decided <=>
algebraic`, arguing that a strict verdict is decided "without algebraicity". That argument is not
sound and is withdrawn:

- It confuses the *method* with the *value*. Showing that a route does not consult algebraicity does
  not exhibit a decided P3 limit whose `e_inf` is non-algebraic. No such instance is given anywhere;
  `H_alg` is open.
- The case `d >= a_inf` (`the_floor_at_or_above_the_limit_axis_needs_no_limit_eccentricity`) decides
  `<` from `a_inf` alone: `rho_inf = a_inf(1 - e_inf) <= a_inf <= d`. But `a_inf` is algebraic by
  Part A, and `e_inf` is simply not needed for *this* decision; the case says nothing about whether
  `e_inf` is algebraic. It is not a counterexample to the necessity direction.
- O2 consumes a separation rather than producing one (point 1), so it too cannot serve as a decided
  strict instance with no algebraicity.

Hence `decided <=> algebraic` is **not shown false**. What is shown is the sufficiency
`algebraic => decided` (Parts A to C) and that the imported criterion is a separation; the converse
`decided => algebraic` is equivalent to the restricted `H_alg` (section 7), open. This is a
**reduction**, not a refutation.

## 6. Part E (new): the obstruction — E and L do not fix e_inf

`e_inf^2 = 1 - |s_inf|^2/(m a_inf)`, and `eps_inf = E/M_in` is algebraic (Part A). So `e_inf` is
algebraic iff `|s_inf|` is. The only conserved quantities are the scalar `E` (used in Part A) and the
vector `L = M_in s_inf + M_out h_inf`. In the plane these are **two scalars for the two unknown limit
scalars** `s_inf, h_inf`, and they do not determine `s_inf`: the shift `s_inf -> s_inf + M_out t`,
`h_inf -> h_inf - M_in t` leaves `L` unchanged (checked:
`the_angular_momentum_does_not_fix_the_spin_shift`), and is non-trivial for `t != 0` (checked:
`a_nonzero_spin_shift_changes_the_spin`). So the conserved quantities leave a free direction in
`s_inf` and hence in `e_inf`. This is the precise obstruction: **no argument from the conserved
quantities can give general algebraicity of `e_inf`; `H_alg` is an extra premise, not a consequence
of the structure.** It does not refute `H_alg` (a transcendental flow can have an algebraic limit),
and it does not make `H_alg` needed for the decision (Part D). The same freedom is why
[p3-limit-periapse-equality](p3-limit-periapse-equality.md) section 9 finds a continuum of limit
directions with different `e_inf`.

## 7. The corrected conclusion

> **The P3 verdict is decided iff a computable separation between `rho_inf` and `d` exists** (S2-l1,
> J-F; imported and proved-conditional). The algebraicity of `a_inf` and `e_inf` is a *sufficient*
> condition — the exact-arithmetic route of Part C, and one route to a separation — and the converse
> `decided => algebraic` is the open premise `H_alg` on the separated strict limits. **This is a
> reduction, not a refutation.**

- **`a_inf` algebraic: proved** (Part A), always. **`e_inf` algebraic under the equality: proved**
  (Part B). **`e_inf` algebraic in general: open, and not forced by `E` and `L`** (Part E).
- **Sufficiency (proved-conditional).** Algebraic `a_inf, e_inf` make `rho_inf` algebraic, hence
  separated from the rational `d` (`S_inf` vs `S*^2` is an exact algebraic sign test), hence decided
  (Part C).
- **The criterion is imported.** "decided iff a computable separation exists" is S2-l1, itself
  proved-conditional on three named sorries; it is not established here. It is an existence statement
  and does not produce `phi`, and at a strict face O2 consumes a separation rather than producing one.
- **Necessity is exactly `H_alg`, not decidability.** "decided => `e_inf` algebraic" for all P3
  limits is *equivalent* to "every separated strict P3 limit has algebraic `e_inf`", because the
  equality faces already have algebraic `e_inf` (Part B). That equivalence is the honest content of
  the old "only if": it is not implied by the decision machinery, and it is the open premise `H_alg`
  in its restricted form. `H_alg` (general `|s_inf|` algebraic) is stronger and also open.
- **The equality face is named open.** `rho_inf = d` cannot be certified from an enclosure alone
  (S2-l1, N1). It is certified *either* by the exact test under `H_alg` *or* by a supplied separation
  `phi` plus a short straddling enclosure (section 5). Both routes are unavailable for a general
  limit, so the equality verdict is proved-conditional.

So the lemma's conclusion is **reduced, not refuted**: its sufficiency holds, and its necessity
direction is exactly the open premise `H_alg`.

## 8. Why the note-132 route is still not used

The invalid route asked for a contradiction between "`a_inf, e_inf` algebraic of controlled height"
and note 132's exclusion of crossing records near algebraic tuples. It fails on three gaps
(re-stated from `p3-limit-binary-rational-condition` section 3, read):

1. **Precision.** Note 132 uses `R^(-C)` with `C >= 3`; the elements are known only to `R^(-3/2)`.
   With `x = R^(-1/2) in (0,1)`, `R^(-C) = x^(2C) <= x^6 < x^3 = R^(-3/2)`, so the algebraic limit is
   *farther* than `R^(-C)` from the state, not nearer (checked:
   `the_note_132_distance_is_below_the_known_element_error`).
2. **Phase.** The crossing record carries the mean anomaly at the crossing time, transcendental in
   general and unconstrained by the equality.
3. **Frame.** The record is in the frame `e = Y/R`, and `N` converges only at rate `R^(-1/2)`.

## 9. The two separate obligations

- **O1, `p3-limit-binary-exists`.** Under H1 to H5: `eps, s, A` converge with
  `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)` and `R' -> 0`; itself proved-conditional with one
  `sorry`. Consumed here as J-A; this leaf supplies the exact algebraic limit in return.
- **O2, `p3-strict-limit-clearance`.** Given a rational `delta <= rho_inf - d` (a separation),
  `a(t) <= a_hi`, `R(t) >= S0` and a finite-prefix floor, every gap stays above `d` for large `t`;
  itself proved-conditional with four `sorry`s. This leaf supplies its limit input (the algebraic
  `rho_inf` test of Part C, when algebraic). Note O2 decides from the **separation** `delta` as
  *input*; it does not produce one, so it does not by itself establish the criterion (section 5).

## 10. Checks

`uv run chemlean three_bodies/leaves/b4-a-admission-p3-limit-binary.chem.py` gives
`not finished (22 theorems; resting 3 on sorry, 17 on assumptions)`. `uv run chemlean --sorries ...`
lists exactly three: `the_general_limit_spin_algebraicity_is_open`
(H_alg), `p3_limit_binary_exists_is_a_separate_obligation` (O1),
`p3_strict_limit_clearance_is_a_separate_obligation` (O2). The 17 assumptions are the `given`
hypotheses of the checked theorems, not sorries. Checked exactly: `a_inf = m1 m2/(2|E|)`; `2^3 = 8`;
(B.1), (B.2) and the data-only threshold; the circular test; the factorisations (C.1), (C.2) and
their monotonicity; the two strict-verdict rules; the straddle bound `|rho - d| <= hi - lo < phi`;
the separated-no-short-straddle bound `hi - lo >= phi`; the `d >= a_inf` data decision; the angular
momentum shift and its non-triviality; `x^6 < x^3`. Not checked (joins/sorries): the limits J-A, the
convergence O1, the tail arithmetic O2, the separation criterion J-F, and `H_alg`.

## 11. What is not claimed

- No claim that a zero-speed departure exists for any rational start (P2 is open). Everything is
  conditional on H1 to H5.
- No claim that `S_inf` is algebraic off the equality (`H_alg` is open); Part E shows `E` and `L` do
  not force it, but does not refute it.
- No refutation of `decided <=> algebraic`. Its sufficiency is proved-conditional; its necessity is
  the restricted `H_alg`, open. No claim that separation is "strictly weaker" than algebraicity, which
  would need a decided limit with non-algebraic `e_inf`, not supplied here.
- No proof of O1 or O2; both are separate proved-conditional leaves, used through their interfaces.
- No re-proof of the separation criterion J-F; it is imported from S2-l1 and is itself
  proved-conditional (three sorries).
- No claim that `rho_inf = d` is impossible, or possible, for a given start. It is the face that
  needs either a supplied separation or the exact test under `H_alg`; both are open in general.
