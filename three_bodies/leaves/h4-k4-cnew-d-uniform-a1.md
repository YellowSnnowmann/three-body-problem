# h4-k4-cnew-d-uniform-a1

Leaf of core k4-cnew, serving H4 (H41 to H44) and the H3 transfer. Kind: new-math. Round-3 leaf,
fifth pass (the second repair round, after the third-pass verification). Program:
[h4-k4-cnew-d-uniform-a1.chem.py](h4-k4-cnew-d-uniform-a1.chem.py).
`uv run chemlean` on it: `not finished (11 theorems; resting 1 on sorry, 10 on assumptions)`. The 10
"on assumptions" are the `given` hypotheses of the scalar checks. `--sorries` lists exactly
`H32`, `Jgraph`, `C-xi`, `S-xi`, `S-dyn`, `W-AMB`, `ENTRY`, `SCALE`, `S-graph` and nothing else.
This pass applies the verification's repairs: the entry node is separated from the central portion
(**ENTRY**), the coordinate/scaling identity is named (**SCALE**), and **S-dyn** is corrected to
match h332, which declines `d`-free constants.

## Verdict

**reduced.** A1 is not proved. This pass keeps A1 as posed (no claim is weakened), keeps the third
pass's correction of the second, and applies the verification's repairs: the entry node is
separated from the central portion (**ENTRY**), the coordinate/scaling identity is named
(**SCALE**), and **S-dyn** is corrected to h332's actual, `d`-dependent constants. It also keeps the
third pass's sharpening that locates the `d`-dependence of the power ceilings.

The task asks for H3's A1 — a fixed neighbourhood in the `xi`-weighted norm at the entry of the
traverse, constants free of `d = p^s` — via the note 185 exterior chart. Four things are
established:

1. **A1's norm is not pinned by the sources.** A1's norm is set by one number, the lower-left
   coupling block `b_sf` (slow rows fed by fast coordinates), through h44's balance
   `24 b_sf/a <= w <= a/(24 b_fs)`, `a = kappa p^5`. The sources give three readings of `b_sf`:
   `Theta(1)` (note 184 section 3's word "bounded") -> `w = Theta(p^-5)`; `Theta(p^2)` (note 183
   (2)'s row 4) -> `w = Theta(p^-3)`; and `b_fs, b_sf = O_d(p^12)` (note 184 section 3's own final
   form, `y+ = D(T)y + r(x,y)`) -> `w = O(1)` works. The first is an upper bound read as a lower one;
   the third is h44's own remark, which h44 quotes and then declines to reconcile. A textual reading
   **W-AMB** is needed to fix A1's norm. (T1, T2.)
2. **Reading U (final form).** In the norm of note 184's final form, A1's fast row is `|u - u_*| <=
   2r` and the slow rows are `|phi - phi_*|, |v - v_*| <= 2r` (H32's box and `u_* = O(p)`, and
   `u_* = 0` at the alignment). So A1 holds with the **fixed** radius `rho = 2r`, and the *radii* are
   free of `d` (T4). This is the `rho` that h44's A4 consumes.
3. **Reading U's `d`-uniformity is exactly H3's, and it is where the `xi`-weights bite.** A1 needs
   one `p1` for every `d = p^s`, but H32's threshold is `p*(d)`. This pass shows *why* `p*(d)` is
   `d`-dependent and which parts the exterior chart removes:
   (a) **H32's R1**, which comes from h311's condition `p^4 <= d/C`; that condition exists to keep
   the **unweighted** tide `C p^6` below the band level `d p^2`. In the exterior chart the same tide
   is `C_Psi p^6 xi^3` (note 185 (1)), and at the traverse `xi = Theta(d)`, so the comparison reads
   `C p^{4+2s} <= 1/2`, a bound on `p` alone for **every** `s > 0`. The unweighted reading
   `C p^{4-s} <= 1/2` is the `s < 4` ceiling. (T9, new here.)
   (b) **H32's row errors** `C1, C2, C4, C_u, K1, C_A` (note 184 section 1's `O_d` remainders).
   The exterior chart makes the **remainder** `C p^m xi^b` with `C` free of `d` (C-xi, note 185
   (1),(2)); at `xi = Theta(d)` that is a condition on `p` alone. The **slow rates** are different:
   h332's own `M1, M2` depend on `eps(d)` and h332 explicitly dropped the `d`-uniform claim, so
   **S-dyn is open**; the chart does not, in any source this leaf read, supply a `d`-free pair. The
   previous pass's assertion that the chart removes the dependence in both places was wrong on
   (b) and is corrected here.
   What is **left** in reading U is therefore not only J8's uniformity over traverses (h323
   section 8: the note's compactness argument for a single `p1_I(d, delta)`) but also **S-dyn**'s
   `d`-free slow rates, **ENTRY** (the box excludes the entry node `n1`) and **SCALE** (the box
   coordinates are note 183 (2)'s divided rows, which A1 must be read in). So A1 in reading U
   reduces to *(J8 uniformity) + (S-dyn) + Jgraph + ENTRY + SCALE*, with the R1 ceiling and C-xi's
   remainder shown to be removable; the uniformity over traverses and the slow-rate constants are
   not.
4. **Reading W (weighted).** If `b_sf = Theta(1)` the fast weight grows (`w -> oo`), A1's fast row
   is a pinning `|u - u_*| <= rho/w = o(p^0)`, and it does **not** follow from H3. The third pass
   proved the necessity direction: h44's growth is directional — a bound at a far node controls the
   **unstable** component at the entry (forward growth), and the **stable** component only
   **backwards**, i.e. it needs an earlier node, and the entry is the first. So A1 in reading W needs
   a bound on the **stable fast component at the entry** — the pre-traverse history — which no H3
   statement (all about the traverse, in unweighted norms) supplies. This is **S-graph** (T3, T5).
   The exterior chart does not reach it: the `xi`-weights are on H3's/H44's **error budget**, not on
   A1's coordinates at the entry.

Nothing is weakened and no case is dropped. A1 is stated exactly as h44's interface J1 states it,
in **both** norm readings. The load-bearing open statements are named.

## Sources, with read status

* [h44-tube-entry-growth](h44-tube-entry-growth.md) sections 1, 5, 6. **Read.** A1 (the neighbourhood
  owed to H3), A2 (the diagonal final form), A3, A4 (`|e_j| <= (a/4)m_j + delta`), the weight
  paragraph (`24 b_sf/a <= w <= a/(24 b_fs)`, `576 b_fs b_sf <= a^2`, "the weight `w` is of order
  `p^-5` at most", and the remark that with the note's `r`-form "no weight is needed"), and section 6
  ("H3 must supply the neighbourhood in that norm").
* [h44-shadow-and-crossing](h44-shadow-and-crossing.md) section 2. **Read.** Claim A, the
  zero-threshold decay, and its direction (from the ends toward the middle). At the entry (an end)
  the bound is the boundary value itself.
* [h323-diagonal-neighborhood](h323-diagonal-neighborhood.md) sections 1, 3, 4, 5, 7, 8. **Read.**
  The box `U(r)`, the quantifier order `r` then `d` then `p`, the membership proof, the finite list
  R0 to R7, and section 8's explicit "the uniformity of J8 over all traverses is not proved here".
* [h311-floor-small-eccentricity](h311-floor-small-eccentricity.md) sections 1 to 6. **Read (this
  pass).** The lemma `|b| <= 50 d p^2` under `p^4 <= d/C`, the tide bound `|Psi| <= C r^2/R^3 =
  O(p^6)` of its section 2, and its section 3, where `p^4 <= d/C` is taken so that `C p^6 <= d p^2`.
  This is the concrete source of H32's R1 and hence of the `s < 4` ceiling.
* [h332-section-rates](h332-section-rates.md) section 1. **Read.** Its `M1, M2` depend on
  `eps(d)`, not uniform in `d`; h332 drops the uniformity claim in review.
* [Note 184](../notes/184-b-polar-band.md) sections 1 to 3, 5. **Read.** The traverse, the
  divided-rows paragraph ("the remaining lower left block ... is bounded and can be made small by
  giving the fast coordinates a large fixed weight"), the final form (`y+ = D(T)y + r(x,y)`, `r` of
  `C^7` norm `O_d(p^12)`), and section 5.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4. **Read.** The rows (2), the fast
  equilibrium `u1 = 0, u2 = -w Y1/8`, `v = (C - sigma p)/p^2`, and the slow eigenvalues
  `+-p^2 sqrt(Lambda)|A|`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 3, 5. **Read.** `xi = 1/(p^2 R)`,
  `W = q0 xi`, the `xi`-powers (1), (2), section 3's uniformity claim, and section 5's re-run of
  note 184 section 2's alignment.
* Siblings, **read**: [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md)
  (its `S-xi`/`J-xi`, proved-conditional on `T-Cauchy`, `T-Flow`),
  [h4-k4-cnew-exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md),
  [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) (its `J-A1w`, which this leaf
  attacks), [h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md),
  [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) (its fixed-`d` H33 transfer),
  [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) (its J-conj section 1),
  [CORE-H-k4-cnew](CORE-H-k4-cnew.md) sections 4, 8, and [H-ROUND2.md](H-ROUND2.md) (G6c),
  [H-ROUND3.md](H-ROUND3.md) k2/k3/k4 sections, [LEAF_B.md](../../LEAF_B.md) H/H6/H7.
* [52-b-averaging.md](../notes/52-b-averaging.md) sections 1 to 3: **quoted only** by the sibling
  `xi`-weighted leaf, not read here. Nothing in this leaf rests on it.
* No outside paper. No float run.

## Joins made by reading (no program checks these)

Each is a named `sorry`. `d = p^s`, `s > 0`. `xi = 1/(p^2 R) = Theta(d)`, `t = (I - I_inf)/p^2`,
`u = b/p^2`, `v = (C - sigma p)/p^2`, `a = kappa p^5`.

* **H32.** The alignment box of [h323](h323-diagonal-neighborhood.md) J8: for every fixed `r` and
  every `d <= d_U = min(r/200, rho K/30, d0)` there is `p*(d, r)` with the central traverse in
  `U(r)`: `|u1|, |u2| < r`, `|v| < r`, `dist(phi, pi Z) < r`, in one component. Supplies A1's slow
  pair and T4's box. Its `p*` depends on `d`. **Read.** (Its `d`-dependence is *located* in section 4
  below; its uniformity over traverses is open, h323 section 8.)
* **Jgraph.** `u_* = O(p)`. Note 183 section 4 gives the fast equilibrium `u1 = 0`, `u2 = -w Y1/8`,
  and at the alignment `phi_* in pi Z` so `Y1* = 0` and `u_* = 0`; [h24](h24-lambda-assembly-and-saddle.md)
  section 2 gives the `O(p)` form, and only the upper bound is available. Used by T4. **Read.**
* **C-xi.** H44's A4 error budget in the exterior-chart norm: `eps_c, eps_t, eps_n <= a/24` with
  `a = kappa p^5`, each error `C p^m xi^b` with `C` **free of `d`**. Note 185 (1), (2) give
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, and the change `O(p^6 xi^3)`,
  `O(p^7 xi^4)`. **Read, not rederived.** It is note 184 section 3's `O_d(p^12)` remainder with the
  constant's `d`-dependence replaced by an explicit `xi`-power.
* **S-xi.** The exterior-chart change of note 185 (2), with `xi`-weights and constants free of `d`.
  Supplied proved-conditional by [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md)
  on two textbook inputs `T-Cauchy`, `T-Flow`. **Read, not rederived.**
* **S-dyn.** The exterior-chart slow rates `|D0 C| <= (M1 + eta) p^4` and
  `|D0 phi - (C - sigma p)| <= (M2 + eta) p^3`. h332 section 1 states `M1, M2` depend on `eps(d)`
  (through `|A| <= 1 - eps(d)`, `eps ~ d`) and **declines** the `d`-free claim:
  `M1, M2 ~ 1/W ~ 1/d` as `d -> 0`. Note 185 section 3 says only that the divided rows and a fixed
  number of their derivatives stay uniformly bounded through a circuit; it does not state a
  `d`-free pair `M1, M2`. So the `d`-free form is **not sourced by any leaf read here**; it is the
  open join S-dyn. (This corrects the previous pass's sorry text, which misquoted h332 as saying
  the constants are free of `d`.)
* **ENTRY.** h323's box `U(r)` holds on the central portion `n1 < n < n2` (its section 3), where
  `n1` is the last node with `t_{n1} >= 5d`. A1 as posed is at the entry, the node where `t` first
  reaches `5d`, which is `n1` (or adjacent to it) and is **not** in `n1 < n < n2`. Extending the
  box by that one node is not stated by h323; h44 section 6 says that if H3 supplies A1 only on a
  sub-prefix, H44 applies to that sub-prefix, so the central portion is usable, but the restriction
  must be named, not silently taken. **Read** (h323 section 3, h44 section 6).
* **SCALE.** h323's box coordinates `(u1, u2, phi, v)` are note 183 (2)'s divided rows (normal
  displacement, not divided by `p^12`). h44's A1 is "in the weighted eigenbasis at `t_j` and scaled
  as in note 184 section 3", and note 184 section 3 carries **two** scalings: the divided rows
  giving `(u1,u2,phi,v)`, and `T = t/p^12`, `y = (normal displacement)/p^12` for the final form.
  This leaf reads A1 in the **divided-row (v) units**, as the siblings
  [map-h33-transfer](h4-k4-cnew-map-h33-transfer.md) and
  [transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) do. If A1 were in the `p^12`-scaled `y`, a
  physical box `|u| < r` would give `|y| < r/p^12`, which does **not** imply A1 (`rho <= 1`), and
  T4 would fail. The identity is a reading join, not a derivation.
* **W-AMB.** Which norm h44 section 5 intends: its block paragraph gives the weighted reading, its
  own remark and note 184 section 3's final form give the unweighted reading. A textual reading, not
  a derivation. The two readings give different A1.
* **S-graph** (recorded, not used by this leaf). Reading W's entry condition
  `|u - u_*(t)| = O(p^6 xi^3)`, constants free of `d`. Not proved; no cited source states it. It is
  the necessary entry input of the weighted reading (T5); under the final-form reading it is not
  needed.

## 1. The target A1, and the two norms it can mean

Fix the masses (unequal inner masses) and a radius. A **traverse** is a stretch of a safe prefix on
which the centred action `t` runs from `5d` down to `2d`; its entry is the node where `t` first
equals `5d`. On the section the coordinates are the base `(lambda, t)` and the four normal
coordinates `(u1, u2, phi, v)` of note 183 (2)/note 184 section 3. Let `z_*(t)` be the approximate
invariant graph.

**A1 (h44's interface J1).** There is `p1 > 0`, depending only on the masses and the fixed radius,
such that for every `0 < p < p1` and every `d = p^s` in `(0, d0]`, every traverse entry satisfies

    m  :=  || v ||_w  :=  max( w |Delta(u1,u2)|,  |Delta phi|,  |Delta v| )  <=  rho,     (A1)

where `Delta` is the displacement from `z_*(t)`, `rho <= 1` is fixed and free of `d`, and `w` is
h44 section 5's fast weight. The content of A1 not fixed by its own statement is **the weight `w`
and its size**. Two readings:

* **Reading U (final form).** `w = O(1)`. A1's fast row is `|Delta u| <= Theta(1)`.
* **Reading W (weighted).** `w -> oo` (h44's "of order `p^-5`"). A1's fast row is
  `|Delta u| <= rho/w = o(p^0)` — a pinning.

## 2. The norm is fixed by one block, and the sources give three values

h44 section 5 balances the two fast/slow coupling blocks: with `a = kappa p^5`,

    24 b_sf / a  <=  w  <=  a / (24 b_fs),        so  w  needs  576 b_fs b_sf <= a^2.     (2.1)

`b_fs` is the upper-right block (fast rows fed by slow coordinates); note 184 makes it *zero to
leading order* by changing the fast coordinates. `b_sf` is the lower-left block (slow rows fed by
fast coordinates). **`w = Theta(p^-5)` iff `b_sf = Theta(1)`.** Three values appear:

* **(i) `b_sf = Theta(1)`.** Note 184's divided-rows sentence, read as `Theta(1)`. Then
  `w >= (24/kappa) p^-5`.
* **(ii) `b_sf = Theta(p^2)`.** In note 183 (2), before note 184's change, the slow row is
  `D0 v = D0 C/p^2 = p^4[T + O(p)]/p^2 = p^2[T + O(p)]`, and `T = Lambda X Y1 - w X u2/4 + ...`,
  so `partial(D0 v)/partial u2 = -p^2 w X/4 = Theta(p^2)`. Then `w >= (24/kappa) p^-3`.
* **(iii) `b_fs, b_sf = O_d(p^12)`.** Note 184 section 3's **final form** has all off-diagonal parts
  inside `r`, of `C^7` norm `O_d(p^12)`; the coupling is `C = partial_h r(x,0)`, norm `O_d(p^12)`.
  Then (2.1) holds for `p` below a fixed threshold, and `w = 1` works.

(T1 checks (i), (ii): the two weights differ by `p^2`. T2 checks (iii).) The sources do not decide
among them: note 184 writes (i) and (iii) **in the same section**, and h44 writes both readings
("The weight `w` is of order `p^-5` at most" beside the remark that with the `r`-form "no weight is
needed"). **W-AMB records this; it is a genuine join, not a derivation.**

## 3. Reading U: A1 is the box, and it follows from H32

h44's **stated** A2 is `v_{j+1} = D_j v_j + e_j` with `D_j` **diagonal**, and A4 is
`|e_j| <= (a/4) m_j + delta` — note 184 section 3's final form. Then `w = 1` and A1 is the
**unweighted** neighbourhood, supplied by H32's box:

**Proposition (A1 in reading U, on the central portion).** Assume H32 and Jgraph. At every node of
the central portion of the traverse (`n1 < n < n2`, equivalently `2d < t_n < 5d`), `m <= rho` in
the divided-row coordinates of note 183 (2), with `rho = 2r` and `r` free of `d`.

*Proof.* H32 gives `|u1| < r`, `|u2| < r`, `dist(phi, pi Z) < r`, `|v| < r`. Jgraph gives
`u_* = O(p) <= r`, so `|u - u_*| <= |u| + |u_*| <= 2r` (T4). For the slow pair
`|phi - phi_*| = dist(phi, pi Z) < r < 2r`, and `v_* = O(p)` from `D0 phi = p^2 v + O(p^3)` on the
graph with `phi_*` fixed, so `|v - v_*| <= r + O(p) < 2r`. `QED`

With `w = 1` this is A1 on the central portion, with radius `rho = 2r` free of `d`. So A1 in
reading U is **proved-conditional on H32 and Jgraph apart from three things: the `p`-threshold, the
node at the entry, and the coordinate identity.** (i) H32's box arrives with `p*(d)`, and A1 as
stated needs a single `p1` for every `d = p^s`; section 4 locates that threshold. (ii) The box is
stated by h323 for `n1 < n < n2`, which **excludes the entry node `n1`** where `t` first reaches
`5d`; A1 as posed is at the entry. Extending by the one node `n1` is not stated by h323. h44
section 6 allows H44 to apply to a sub-prefix on which A1 holds, so the central-portion
restriction is usable for H44, but it is a restriction of A1 as posed and is recorded as the join
**ENTRY**. (iii) The box is in note 183 (2)'s divided-row coordinates, while h44's A1 is "scaled as
in note 184 section 3", which also defines `y = (normal displacement)/p^12`; that A1 is read in the
divided-row (v) units, not the `p^12`-scaled `y`, is the join **SCALE**. If A1 were in `y`, the
physical box would not imply it, since `|y| < r/p^12` is not `<= rho <= 1`.

Section 4 locates the threshold.

## 4. Reading U's `d`-uniformity: the exterior chart removes H32's ceiling

H32's threshold is `p*(d) = min(R0..R7)` (h323 section 5). The `d`-dependent entries are R1 to R3
and R5 (row errors) and R0 (`p1_I(d, r/2)`). The exterior chart removes R1's power ceiling; it does
not by itself remove the `d`-dependence of the slow-rate constants, and R0 is a compactness
statement about traverses.

**(a) R1, from h311's `p^4 <= d/C`.** h311 (read) proves `|b| <= 50 d p^2` under the condition
`p^4 <= d/C`, and its section 3 says exactly why: the **unweighted** tide obeys `|Psi| <= C p^6`
(h311 section 2: `|Psi| <= C r^2/R^3 = O(p^6)`), and the inner-energy comparison
`x = (E+1/2) - rho B + Psi` needs `C p^6 <= d p^2` so that `x <= 8 d p^2`. For `d = p^s` that is
`C p^{4-s} <= 1`, a ceiling `s < 4`. In the **exterior chart** the same tide is `C_Psi p^6 xi^3`
(note 185 (1); J-tide of the pullback leaf), and on the traverse `xi = Theta(d) = Theta(p^s)`
(note 185: `-rho B_phys/p^2 = K xi - |zeta|^2/2 ~ d`). The comparison `C_Psi p^6 xi^3 <= d p^2`
reads `C_Psi p^4 xi^2 <= 1`, i.e. `C p^{4+2s} <= 1`, a bound on `p` alone for **every** `s > 0`
(T9). So the chart removes R1's ceiling; R1 becomes a `d`-free threshold. (This is the sharp point
of the task's "the unweighted norm of note 183 (1) on its fixed band cannot reach the `[2d,5d]`
band": the fixed-band tide `C p^6` is tested against `d p^2`, and only the `xi^3`-weighted tide
survives to `t = 0`.)

**(b) R2, R3, R5, and R0's `p1_I`.** These are note 184 section 1's row remainders, of the form
`C_i(d) p^{r_i}`: the drift of `t` per section (`C1`), `t` against the binding (`C2`), the binding's
per-revolution variation (`C4`), the normal-form-vs-physical `u` change (`C_u`), and the window
count (`K1`). In note 184 they carry `O_d` constants. The exterior chart turns the **remainder**
into `C p^m xi^b` with `C` free of `d` (C-xi, note 185 (1),(2)); at `xi = Theta(d)` each such bound
is a condition on `p` alone (T7 checks the case `C p^7 xi_max^4 <= kappa`). The **slow rates** are
not covered: h332's `M1, M2` depend on `eps(d) ~ 1/d` (h332 section 1, which explicitly dropped the
`d`-uniform claim; confirmed by its sibling read
[transfer-two-ends](h4-k4-cnew-transfer-two-ends.md)), and no source read here states a distinct
`d`-free pair. That is the open join **S-dyn**. So R2/R3/R5 are `d`-free only through C-xi's
remainder; the part of them that runs through the slow rates remains `d`-dependent.

**What is left is not only J8's uniformity over traverses.** R0's `p1_I(d, r/2)`
comes from h323's J8 (alignment, H321/H322/H331), and h323 section 8 says plainly: "The uniformity
of J8 over all traverses and sections ... is not proved here. If the notes' contradiction argument
does not give a single `p1_I(d, delta)`, then (3) of the lemma fails to be uniform and a weaker,
per-traverse form holds." The exterior chart only fixes the *sizes* of the errors; the *uniformity
over the sequence of traverses* is a compactness statement (note 184 section 2, note 100) that no
chart supplies. And the slow-rate constants (S-dyn) are not `d`-free in the sources. So A1 in
reading U reduces to

    (J8's uniformity over traverses) + (S-dyn: d-free slow rates)
        + (C-xi remainder, chart d-free) + Jgraph + ENTRY + SCALE.

The `d`-dependence that is R1's power ceiling and the remainder form is **removed**; the uniformity
over traverses and the slow-rate constants are **open**.

## 5. Reading W: A1 is a pinning, and the needed component is the stable one

In reading W, `w -> oo`, and A1's fast row is `|Delta u| <= rho/w = o(1)`. H32's box gives
`|Delta u| <= 2r` instead, a gap of relative size `1 - O(1/w)`; with `w >= 24 b_sf/a` and
`b_sf >= B`, the pinning radius is `(rho kappa/(24 B)) p^5` and the ratio to the box half-width `2r`
is `(rho kappa/(48 B r)) p^5 -> 0` (T3). So the box gives A1 in **no** reading W, at any `s`.

What input would? h44's growth argument is directional (its section 2):

* If the max-attaining row at node `j` is **unstable**, `m_{j+1} >= (1+a/2) m_j`. A bound
  `m_n <= rho` at the last node bounds the **unstable** component at the first node by
  `rho (1+a/2)^{-n}`.
* If the max-attaining row is **stable**, `m_{j-1} >= (1+a/2) m_j`. It bounds the **stable**
  component at node `j` only by a **larger earlier** value, i.e. it needs a node `j' < j`, and at
  the entry `j = 0` there is none.

T5 checks the model: a stable row carries `v_1 = (1-a) v_0 < v_0`, so a bound at node 1 does not
bound `v_0`; an unstable row carries `v_1 = (1+a) v_0 > v_0`, so the far-node bound bites. So A1 in
reading W requires a bound on the **stable component at the entry** — the pre-traverse history —
which no H3 statement supplies. **S-graph** is that statement, and it is **necessary** in reading W.
The exterior chart does not reach it: it weights the **error budget** (section 4), not A1's
coordinates at the entry, whose `xi` is not small.

## 6. Where the `xi`-weights live

The strategy asks for the note 185 exterior chart "with `xi`-weights and constants free of `d`", so
that the pullback and A1 are `d`-uniform "by construction". The weights are on the **error budget**,
in two places, and they settle only one of the two:

* **H44's A4**, `eps_c, eps_t, eps_n <= a/24 = kappa p^5/24`: note 184's `O_d(p^12)` remainder,
  re-expressed as `C p^m xi^b` with `C` free of `d` (C-xi). At `xi = Theta(d)` the condition becomes
  a bound on `p` alone (T7).
* **H32's row errors** (R1 to R3, R5): the tide `p^6 -> p^6 xi^3` of section 4(a) is re-expressed
  `d`-free by the chart; the slow-rate part is **not** (S-dyn), because h332's `M1, M2 ~ 1/d`.

The object is neither A1's norm nor h44's A2 form nor `S-graph`. The sibling `xi`-weighted leaf
supplies `S-xi` (the **change of variables**); the pullback leaf's `J-tide` supplies the **mean
tide**; `C-xi` supplies the **remainder of the section map**. `S-dyn`'s `d`-free rates are not
supplied by any leaf read here. This is the honest replacement of the second pass's `S-graph` in
reading U, with S-dyn left as an open join.

## 7. Assembly, and consequences for H4 and H3

* **Reading U (final form).** Given H32 (read on the central portion via ENTRY and in the
  divided-row coordinates via SCALE), Jgraph, C-xi's `d`-free remainder, and **S-dyn**, A1 holds
  with `rho = 2r` free of `d` (section 3), and H44's A4 and growth carry over with a `d`-free
  budget (section 4). So A1 and the H4 entry step are `d`-uniform modulo **J8's uniformity over
  traverses** (h323 section 8) **and S-dyn**, and `transfer-two-ends`'s `J-A1w` reduces to those
  plus the chart — not to `S-graph`. Since S-dyn is open, this is an open reduction, not a closure.
* **Reading W (weighted).** A1 needs the entry pinning (section 5): a bound on the stable fast
  component at the traverse entry, which H3 does not supply. The honest statement is that `J-A1w`
  then reduces to `S-graph`; its necessity is the third pass's, and it is a different obstruction
  from reading U's.
* **The `xi`-weighted exterior chart** makes H44's A4 **and** R1's tide `d`-free. In reading U the
  strategy's "so that ... A1 are `d`-uniform by construction" is true for those power ceilings; the
  uniformity over traverses and the slow-rate constants stay open.

Both readings appear in h44, and h44's own A2/A4 are the final form (reading U). On the evidence of
the sources (note 184 section 3's final form, h44 section 5's remark), reading U is the one h44's
stated lemma consumes; reading W is the one h44's auxiliary paragraph raises. **A1 is not
well-defined until `W-AMB` is settled**, by a reading of h44 section 5 against note 184 section 3 — a
step this leaf cannot make into a theorem and states as a join.

## 8. What is still open, precisely

1. **W-AMB.** Which norm h44 section 5 intends. A textual/structural reading. If reading U, A1
   reduces to J8-uniformity + S-dyn + C-xi + Jgraph + ENTRY + SCALE; if reading W, it needs the
   entry pinning of section 5.
2. **J8's uniformity over traverses.** In reading U this is the remaining `d`-uniformity of A1 that
   is a compactness statement (the R1 power ceiling is removed in section 4). h323 section 8 marks
   it open. It is the note 184 section 2 / note 100 compactness argument, not a chart statement.
3. **C-xi.** H44's A4 remainder in the exterior-chart norm, constants free of `d`. Supplied in form
   by note 185 (1), (2) and the sibling `xi`-weighted leaf; the `C^7` derivative count is note 184's
   hand argument.
4. **S-dyn.** The `d`-free slow rates `M1, M2`. h332 section 1 explicitly declines `d`-uniform
   constants (`M1, M2 ~ 1/W ~ 1/d`), and no leaf read here supplies a distinct `d`-free pair;
   note 185 section 3's "uniformly bounded derivatives" is not that statement. Open.
5. **ENTRY.** h323's box excludes the entry node `n1`; extending it to the entry is not stated.
   h44 section 6 permits H44 on a sub-prefix, which is a restriction of A1 as posed.
6. **SCALE.** A1 is read in the divided-row (v) units, not note 184's `p^12`-scaled `y`. Named as a
   reading, supported by the siblings' reading of A1.
7. **S-graph.** Reading W's necessary entry input. Not proved; no cited source states it. The same
   obstruction as H-ROUND2 G6c's `S4(EXCL)` and the siblings' `J-place`/`J-A1w` **when those are
   read in reading W**.
8. **Strict closure** additionally needs a second agent to check the whole argument, with no
   `sorry`, no read-only join, no open reduction and no missing case. Not met.

## 9. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-d-uniform-a1.chem.py`:
`not finished (11 theorems; resting 1 on sorry, 10 on assumptions)`. `--sorries` lists exactly
`H32`, `Jgraph`, `C-xi`, `S-xi`, `S-dyn`, `W-AMB`, `ENTRY`, `SCALE`, `S-graph`, all in
`joins_of_the_d_uniform_A1`, and nothing else. The 10 "on assumptions" are the `given` hypotheses of
T1 to T9. Scalar content: T1 the three readings of `b_sf` give `w = Theta(p^-5)`, `Theta(p^-3)`;
T2 the final-form reading needs no weight; T3 a fixed box leaves a `p^5` gap to the pinning; T4
reading U's A1 from the box; T5 the direction of h44's growth; T6 the `xi`-weight and `p^-5` agree
only at `s = 5/3`; T7 the exterior remainder is `d`-uniform with an `xi`-weight; T8 the finite
`d`-free budget; T9 (new) the exterior chart's `xi^3` tide removes the `s < 4` ceiling that the
unweighted `p^6` of h311's R1 imposes. Ruff `check` and `ruff format --check` are run on the
program. `--sorries` on `general_theorem.chem.py` was run as a whole-check: it reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` and lists exactly the general
theorem's own residual `open` (the three-body alternative) in `what_is_left_is_open`; this leaf
edits no file that program imports, so that list is unchanged. The full test suite belongs to the
final judge. No float run is used, and nothing rests on a paper that was only quoted.
