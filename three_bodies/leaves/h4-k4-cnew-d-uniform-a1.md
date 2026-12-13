# h4-k4-cnew-d-uniform-a1

Leaf of core k4-cnew, serving H4 (H41 to H44) and the H3 transfer. Kind: new-math. Round-3 leaf,
third pass. Program: [h4-k4-cnew-d-uniform-a1.chem.py](h4-k4-cnew-d-uniform-a1.chem.py).
`uv run chemlean` on it: `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`. The 9
"on assumptions" are the `given` hypotheses of the scalar checks. `--sorries` lists exactly
`H32`, `Jgraph`, `C-xi`, `S-xi`, `S-dyn`, `W-AMB`, `S-graph` and nothing else.

## Verdict

**reduced.** A1 is not proved. This pass keeps A1 as posed (no claim is weakened) and corrects the
second pass on its two central steps. The second pass read one paragraph of
[h44](h44-tube-entry-growth.md) section 5 as **forcing** the fast weight `w = Theta(p^-5)`, called
A1 a pinning to order `p^5`, and reduced it to a new dynamical statement **S-graph**. Three things
are now established:

1. **The weight is not forced; the sources give three values for the block that fixes it.** A1's
   norm is determined by one number, the lower-left coupling block `b_sf` (slow rows fed by fast
   coordinates), through h44's balance `24 b_sf/a <= w <= a/(24 b_fs)`, `a = kappa p^5`. The second
   pass took `b_sf = Theta(1)` from note 184 section 3's word **"bounded"** and concluded
   `w = Theta(p^-5)`. "Bounded" is an upper bound (`O(1)`), not a lower one, and note 184's **own
   final form in the same section** puts every off-diagonal part inside `r` with `C^1` norm
   `O_d(p^12)`. The sources therefore give at least three readings: `b_sf = Theta(1)` ->
   `w = Theta(p^-5)`; `b_sf = Theta(p^2)` from note 183 (2)'s row 4 -> `w = Theta(p^-3)`; and
   `b_fs, b_sf = O_d(p^12)` -> `w = O(1)` works with no weight at all. (T1, T2; the third reading
   is h44's own remark, which the second pass quoted and then did not use.)
2. **In the final-form reading, A1 is not a pinning and it follows from H3.** h44's stated A2 is
   the final form (`v_{j+1} = D_j v_j + e_j`, `D_j` diagonal, coupling inside `e_j`), and its A4 is
   derived from note 184's `r`-norm `O_d(p^12)`. In this norm A1's fast row is `|u - u_*| <= 2r`
   and the slow rows are `|phi - phi_*|, |v - v_*| <= 2r`, using H32's box and `u_* = O(p)`
   (Jgraph, and `u_* = 0` at the alignment by note 183 section 4). So A1 holds with the **fixed**
   radius `rho = 2r`, free of `d`, **given H32** (T4).
   The second pass's reading of h44 that "H31 does not supply the fast row, at any `s`" is correct
   for the *weighted* reading only; in the final-form reading the box supplies it at every `s`.
3. **The pinning reading needs which component? The stable one at the entry, and H3's box is
   forward.** If a reading makes the fast weight grow (`w -> oo` as `p -> 0`), A1's fast row is
   `|u - u_*| <= rho/w`, a pinning, and it is **not** a consequence of H3. This pass proves the
   **necessity** direction the second pass lacked: h44's growth argument is directional — a bound
   at a far node controls the **unstable** component at the entry (forward growth), and a bound at
   a node controls the **stable** component only **backwards**, i.e. it needs an earlier node. The
   entry is the first node. So A1 in the weighted reading needs an input about the **pre-traverse
   history** (the stable component of the entry), which no statement of H3 — all of them statements
   about the traverse in unweighted norms — supplies. The second pass showed S-graph **suffices**;
   it is here shown to be **necessary** in that reading (T3, T5).
4. **The xi-weights live on h44's error budget, not on A1's coordinates.** The strategy's point is
   right and the second pass placed it wrongly. On the band `[2d, 5d]` every remainder of note 184
   section 3 is `O_d`; the exterior chart of note 185 makes it `C p^m xi^b` with `C` **free of
   `d`**, and at the actual `xi = Theta(d)` the condition `eps <= a/24` becomes a bound on `p`
   alone. This is a new named statement **C-xi**, distinct from `S-xi` (which is the *change of
   variables*, not h44's remainder) and distinct from `S-graph`. It, not `S-graph`, is the
   `d`-uniformity content of the exterior-chart route of the strategy text (T7).

Nothing is weakened and no case is dropped. A1 is stated exactly as h44's interface J1 states it,
in **both** norm readings, and the positive half of reading U (item 2) is *proved-conditional on
H32 and Jgraph*. The load-bearing open statements are named.

## Sources, with read status

* [h44-tube-entry-growth](h44-tube-entry-growth.md) sections 1, 5, 6. **Read.** A1 (the neighbourhood
  owed to H3), A2 (the diagonal final form), A3, A4 (`|e_j| <= (a/4)m_j + delta`), the weight
  paragraph (`24 b_sf/a <= w <= a/(24 b_fs)`, `576 b_fs b_sf <= a^2`, "the weight `w` is of order
  `p^-5` at most", and the primitive that with the note's `r`-form "no weight is needed"), and
  section 6 ("H3 must supply the neighbourhood in that norm"). This is the target's norm and the
  target's tension.
* [h44-shadow-and-crossing](h44-shadow-and-crossing.md) section 2. **Read.** Claim A, the
  zero-threshold decay, and its direction (from the ends toward the middle). At the entry (an end)
  the bound is the boundary value itself. This is what makes the entry the weak point.
* [h323-diagonal-neighborhood](h323-diagonal-neighborhood.md) sections 1, 3, 4, 5, 7. **Read.** The
  box `U(r)`, the quantifier order `r` then `d` then `p`, the membership proof, and correction 2.
* [Note 184](../notes/184-b-polar-band.md) sections 1 to 3, 5. **Read.** The traverse, the
  divided-rows paragraph ("the remaining lower left block ... is bounded and can be made small by
  giving the fast coordinates a large fixed weight"), the final form (`y+ = D(T)y + r(x,y)`,
  `r` of `C^7` norm `O_d(p^12)`, the graph iteration with `O_d` constants), and the shadow.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4. **Read.** The rows (2), the fast
  equilibrium `u1 = 0, u2 = -w Y1/8`, `v = (C - sigma p)/p^2`, and the slow eigenvalues
  `+-p^2 sqrt(Lambda)|A|`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 3. **Read.** `xi = 1/(p^2 R)`,
  `W = q0 xi`, the `xi`-powers (1), (2), and section 3's uniformity claim.
* [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md) all of it. **Read.** The
  proof of `S-xi` (`J-xi`), proved-conditional on `T-Cauchy` and `T-Flow`; it states the sizes of
  the **change of variables**, not h44's remainder.
* [h4-k4-cnew-exterior-chart-identification](h4-k4-cnew-exterior-chart-identification.md) sections
  5 to 8. **Read.** "The chart changes the norm and not the object"; `W = q0 xi`. This is the
  licence for measuring h44's estimates in the exterior chart.
* [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) sections 1, 3, 5. **Read.** Its
  `J-A1w` ("the weighted A1 neighbourhood for every admitted `d`"), which this leaf attacks, and
  its section 3 ("the tube has radius `2 p^M` in the weighted normal coordinates").
* [h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md) sections 1, 6. **Read.** Its
  `J-place`, the weighted reading of h323's unweighted box.
* [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md), [h332-section-rates](h332-section-rates.md)
  section 1. **Read.** The fixed-`d` H33 transfer, and h332's explicit refusal of `d`-uniform
  constants (`M1, M2 ~ 1/W ~ 1/d`).
* [CORE-H-k4-cnew](CORE-H-k4-cnew.md) sections 4, 8. **Read.** The judge's record that this leaf was
  "reduced, S-graph the load-bearing statement".
* [H-ROUND3.md](H-ROUND3.md) k2/k3/k4 sections and [LEAF_B.md](../../LEAF_B.md) H/H6/H7. **Read.**
  "The H3 transfer is fixed-`d`"; S4(EXCL) is the H6 graph item; the `xi`-weighted chart is the
  `d`-uniform route.
* [52-b-averaging.md](../notes/52-b-averaging.md) sections 1 to 3: **quoted only** by the sibling
  `xi`-weighted leaf, not read here. Nothing in this leaf rests on it.
* No outside paper. No float run.

## Joins made by reading (no program checks these)

Each is a named `sorry`. `d = p^s`, `s > 0`. `xi = 1/(p^2 R) = Theta(d)`, `t = (I - I_inf)/p^2`,
`u = b/p^2`, `v = (C - sigma p)/p^2`, `a = kappa p^5`.

* **H32.** The alignment box of [h323](h323-diagonal-neighborhood.md) J8: for every fixed `r` and
  every `d <= d_U = min(r/200, rho K/30, d0)` there is `p*(d, r)` with the central traverse in
  `U(r)`: `|u1|, |u2| < r`, `|v| < r`, `dist(phi, pi Z) < r`, in one component. Supplies A1's slow
  pair and the box of T4. Its `p*` depends on `d`. **Read.**
* **Jgraph.** `u_* = O(p)`. Note 183 section 4 gives the fast equilibrium `u1 = 0`,
  `u2 = -w Y1/8`, and at the alignment `phi_* in pi Z` so `Y1* = 0` and `u_* = 0`; [h24](h24-lambda-assembly-and-saddle.md)
  section 2 gives the `O(p)` form, and only the upper bound is available. Used by T4. **Read.**
* **C-xi.** h44's A4 error budget in the exterior-chart norm: `eps_c, eps_t, eps_n <= a/24` with
  `a = kappa p^5`, each error being `C p^m xi^b` with `C` **free of `d`**. Note 185 (1), (2) give
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, and the change `O(p^6 xi^3)`,
  `O(p^7 xi^4)`. **Read, not rederived.** It is note 184 section 3's `O_d(p^12)` remainder with the
  constant's `d`-dependence replaced by an explicit `xi`-power. This is the `d`-uniformity content
  of h44's A4, and this leaf is where it is named.
* **S-xi.** The exterior-chart change of note 185 (2), with `xi`-weights and constants free of `d`.
  Supplied proved-conditional by [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md)
  on two textbook inputs `T-Cauchy`, `T-Flow`. **Read, not rederived.**
* **S-dyn.** The exterior-chart slow rates `|D0 C| <= (M1 + eta) p^4` and
  `|D0 phi - (C - sigma p)| <= (M2 + eta) p^3` with `M1, M2` free of `d` (h332 re-based by
  [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md); note 185 section 3 asserts the uniformity).
  **Read.**
* **W-AMB.** Which norm h44 section 5 intends: its block paragraph gives the weighted reading, its
  own remark and note 184 section 3's final form give the unweighted reading. A
  textual/structural reading, not a derivation. The two readings give different A1.
* **S-graph** (recorded, not used). The pinning reading's entry condition
  `|u - u_*(t)| = O(p^6 xi^3)`, constants free of `d`. Not proved; no cited source states it. It is
  the necessary entry input of the weighted reading (T5); under the final-form reading it is not
  needed.

## 1. The target A1, and the two norms it can mean

Fix the masses (unequal inner masses) and a radius. A **traverse** is a stretch of a safe prefix on
which the centred action `t` runs from `5d` down to `2d`; its entry is the node where `t` first
equals `5d`. On the section the coordinates are the base `(lambda, t)` and the four normal
coordinates `(u1, u2, phi, v)` of note 183 (2)/note 184 section 3. Let `z_*(t)` be the approximate
invariant graph of note 184 section 3.

**A1 (as h44's interface J1 states it).** There is `p1 > 0`, depending only on the masses and the
fixed radius, such that for every `0 < p < p1` and every `d = p^s` in `(0, d0]`, every traverse
entry satisfies

    m  :=  || v ||_w  :=  max( w |Delta(u1,u2)|,  |Delta phi|,  |Delta v| )  <=  rho,     (A1)

where `Delta` is the displacement from `z_*(t)`, `rho <= 1` is fixed and free of `d`, and `w` is
h44 section 5's fast weight. The whole content of A1 that is not fixed by its own statement is
**the weight `w` and its size**. Two readings are in the sources:

* **Reading U (final form).** `w = O(1)`. Then A1's fast row is `|Delta u| <= Theta(1)`.
* **Reading W (weighted).** `w -> oo` as `p -> 0` (h44's "of order `p^-5`"). Then A1's fast row is
  `|Delta u| <= rho/w = o(p^0)` — a pinning.

The second pass fixed reading W (`w = Theta(p^-5)`) from one paragraph and then attacked A1 there.
Both readings are h44's. Sections 2 and 3 show what each makes of A1; section 4 shows where the
strategy's `xi`-weights actually enter.

## 2. The norm is fixed by one block, and the sources give three values

h44 section 5 balances the two fast/slow coupling blocks: with `a = kappa p^5`,

    24 b_sf / a  <=  w  <=  a / (24 b_fs),        so  w  needs  576 b_fs b_sf <= a^2.     (2.1)

`b_fs` is the "upper right block" (fast rows fed by slow coordinates); note 184 makes it *zero to
leading order* by changing the fast coordinates, so its size is free to be small. `b_sf` is the
"lower left block" (slow rows fed by fast coordinates). **`w` is `Theta(p^-5)` if and only if
`b_sf = Theta(1)`.** The second pass's T1 took `b_sf >= B > 0` from note 184 section 3's sentence

> "The remaining lower left block in the divided rows is bounded and can be made small by giving the
> fast coordinates a large fixed weight."

"Bounded" in that sentence is `O(1)` (an upper bound); the sentence says the *weight* makes the
block small, which is exactly the case where `b_sf` is not known to be `Theta(1)`. The sources give
three different values:

* **(i) `b_sf = Theta(1)`.** Note 184's divided-rows sentence, read as `Theta(1)`. Then
  `w >= (24/ kappa) p^-5`.
* **(ii) `b_sf = Theta(p^2)`.** In note 183 (2)'s rows, before note 184's change of the fast
  coordinates, the slow row is `D0 v = D0 C/p^2 = p^4[T + O(p)]/p^2 = p^2[T + O(p)]`, and
  `T = Lambda X Y1 - w X u2/4 + ...`, so `partial(D0 v)/partial u2 = -p^2 w X/4 = Theta(p^2)`.
  Then `w >= (24/kappa) p^-3`.
* **(iii) `b_fs, b_sf = O_d(p^12)`.** Note 184 section 3's **final form**
  `y+ = D(T)y + r(x,y)`, whose `r` has `C^7` norm `O_d(p^12)` and holds all off-diagonal parts;
  the coupling is `C = partial_h r(x,0)`, of norm `O_d(p^12)`. Then (2.1) holds for `p` below a
  fixed threshold, and `w = 1` works.

(T1 checks (i) and (ii): the two weights differ by `p^2`. T2 checks (iii): with
`b_fs = C p^12`, `b_sf = C1 p^12` the product condition `576 C C1 p^14 <= kappa^2` is a condition
on `p` alone.) The three readings give `w = Theta(p^-5)`, `Theta(p^-3)` or `O(1)`; the sources do
not decide among them. Note 184 writes (i) and (iii) **in the same section**, and h44 writes both
readings and declines to reconcile them ("I did not check that the two forms of the note are the
same coordinates"). So the premise of the task's lemma — that A1 "lives in the `xi`-weighted norm"
— is not a statement the sources settle: A1's norm is underdetermined, and the two extreme
readings U and W give A1 different content. **`W-AMB` records this and it is a genuine join, not a
derivation.**

## 3. Reading U: A1 is the box, and it follows from H32

h44's **stated** A2 is `v_{j+1} = D_j v_j + e_j` with `D_j` **diagonal**, and its A4 is
`|e_j| <= (a/4) m_j + delta`. That is the final form of note 184 section 3 (`D` diagonal, coupling
inside `e`), and h44 derives A4 from note 184's `r` with `C^7` norm `O_d(p^12)` (its section 5:
"Note 184 gives `r` a `C^7` norm `O(p^12)` in the scaled coordinate, which is far smaller than
`a`"). In this norm `w = 1` and A1 is the **unweighted** neighbourhood. Then A1 is supplied by
H32's box outright:

**Proposition (A1 in reading U).** Assume H32 and Jgraph. At every node of the central portion of
the traverse (`2d < t_n < 5d`, h323), and in particular at its first node, `m <= rho` in the
unweighted eigenbasis norm, with `rho = 2r` and `r` free of `d`.

*Proof.* H32 gives `|u1| < r`, `|u2| < r`, `dist(phi, pi Z) < r`, `|v| < r`. Jgraph gives
`u_* = O(p)`, so `|u_*| <= r` for `p` small. Hence `|u - u_*| <= |u| + |u_*| <= 2r`
(T4). For the slow pair, `|phi - phi_*| = dist(phi, pi Z) < r < 2r`; and `v_* = O(p)` from
`D0 phi = p^2 v + O(p^3)` on the graph with `phi_*` fixed, so `|v - v_*| <= r + O(p) < 2r`. `QED`

With `w = 1` this is exactly A1 **on the central portion** of the traverse. Its radius `rho = 2r`
and every constant other than the threshold are free of `d`. The `p`-threshold, however, is H32's
own `p*(d)`: h323's finite list R0 to R7 contains `d`-dependent entries `C(d) p^r < d` (R1, R2, R3,
R5), so `p*(d)` is not free of `d`. A1 as h44's J1 and section 1 state it — one `p1` for every
`d = p^s` — therefore does **not** follow from H32 for every `s`; the `d`-uniformity of that
threshold is H32's open item (section 7, item 2). So A1 in reading U holds **for each fixed `d`**
(for `p < p*(d)`), conditional on H32 and Jgraph; a single `d`-free `p1` is precisely what is not
delivered. The second pass's claim that "no bound on `|u|` alone, and no fixed box, can give A1's
fast row" is true only after the weight `w` (reading W) is inserted; it is not a property of A1 as
h44's own A2/A4 state it.

**The `d`-uniformity that remains in reading U is in H32's threshold `p*(d)` and in the constants
of A4.**
h44's A4 needs `eps_c, eps_t, eps_n <= a/24`. In note 184's final form these are `O_d(p^12)` — the
constant depends on `d` — so `A4` holds for `p <= p1(d)`, a `d`-dependent threshold, and the entry
step `rho >= m_n >= (1+a/2)^(n-j) p^M` is `d`-uniform only if the whole budget `p1` is. Section 5
gives the form the exterior chart must supply.

## 4. Reading W: A1 is a pinning, and the needed component is the stable one

In reading W, `w -> oo`, and A1's fast row is `|Delta u| <= rho/w = o(1)`. H32's box gives
`|Delta u| <= 2r` instead, so the box leaves a gap of relative size `1 - O(1/w)`; with
`w >= 24 b_sf/a` and `b_sf >= B` the pinning radius is `(rho kappa/(24 B)) p^5`, and the ratio to
the box half-width `2r` is `(rho kappa/(48 B r)) p^5 -> 0` (T3). So in reading W the box does
**not** give A1 at any `s`: this is the second pass's true point, and T1/T2 show it is a point about
reading W.

What input would? This pass proves the **necessity** direction. h44's growth argument (its section
2, [h44-tube-entry-growth](h44-tube-entry-growth.md)) is directional:

* If the max-attaining row at node `j` is **unstable**, `m_{j+1} >= (1+a/2) m_j` (forward growth).
  So a bound `m_n <= rho` at the last node bounds the **unstable** component at the first node by
  `rho (1+a/2)^{-n}` — h44's entry count.
* If the max-attaining row is **stable**, `m_{j-1} >= (1+a/2) m_j` (backward growth). It bounds the
  **stable** component at node `j` only by a **larger earlier** value, i.e. it needs a node
  `j' < j`, and at the entry `j = 0` there is none.

T5 checks the model: a stable row carries `v_1 = (1-a) v_0 < v_0`, so a bound at node 1 does not
bound `v_0`; an unstable row carries `v_1 = (1+a) v_0 > v_0`, so the far-node bound bounds the
unstable part. Consequently A1 in reading W requires a bound on the **stable component at the
entry**, and that is a statement about the **pre-traverse history**: just before the entry
(`t > 5d`) the orbit may be far from `z_*(t)`, and every one of H3's statements (H31, H32, H33) is
about the traverse, in unweighted norms. This is exactly why the second pass's `S-graph` is not
merely sufficient: it (or its equivalent) is **necessary** in reading W, and no cited source
states it. The pass's claim that "the entry is an end, so the shadow gives no pinning there"
([h44-shadow-and-crossing](h44-shadow-and-crossing.md) Claim A) is the same obstruction in the
shadow's language.

## 5. Reading U's uniformity: where the `xi`-weights live (`C-xi`)

The strategy text asks for the note 185 exterior/shrinking-band chart "with `xi`-weights and
constants free of `d`", so that the pullback and A1 are `d`-uniform "by construction". The second
pass read the "`xi`-weight" as a weight on A1's **coordinates** (its `A1_xi`), computed the inner
weight as `xi^-3 = p^(-3s)`, and correctly found that it equals h44's auxiliary fast weight `p^-5`
only at `s = 5/3` (T6). The conclusion it drew — that the `xi`-weighting is therefore not A1's
— is the error. The `xi`-weights are on h44's **error budget**:

* h44's A4 needs `eps_c, eps_t, eps_n <= a/24 = kappa p^5/24`.
* Note 184's final form gives these as `O_d(p^12)`, a `d`-dependent constant; there is no explicit
  `xi`-power, so `p <= p1(d)`.
* The exterior chart gives the same estimates as `C p^m xi^b` with `C` **free of `d`** (note 185
  (1), (2): the remainder is `O(p^12 xi^3)`, the change `O(p^6 xi^3)` for inner entries and
  `O(p^7 xi^4)` for `N, zeta`, `O(p^7 xi^5)` for `xi`). At the actual `xi = Theta(d)`, `xi <=
  xi_max` fixed, the condition `C p^m xi^b <= kappa p^5/24` reduces to `p^{m-5} xi_max^b <= kappa/(24 C)`,
  a bound on `p` alone. T7 checks the case at hand: with `24 C p^7 xi_max^4 <= kappa`, the A4
  condition `24 C p^12 xi^4 <= kappa p^5` holds, and the hypothesis is free of `d`.

So the object the exterior chart supplies is the **error budget** `C-xi`, and it is what makes the
A4 constants `d`-free, exactly as the strategy says. It is neither A1's norm (the second pass's
finding) nor h44's A2 form (which is the final form in reading U) nor `S-graph`. The sibling
`xi`-weighted leaf supplies `S-xi`, the sizes of the **change of variables**; the pullback leaf's
`J-tide` supplies the **mean tide**; `C-xi` is the third piece — the **remainder of the section
map** in the exterior-chart norm — and it is what h44's A4 consumes. It is not stated by any single
leaf; it is the honest replacement of the previous pass's `S-graph` in reading U.

## 6. Assembly, and consequences for H4 and H3

* **Reading U (final form).** Given H32, Jgraph and C-xi, A1 holds with `rho = 2r` free of `d`
  (section 3), and h44's A4, A4-tube and growth carry over with a `d`-free budget `p1` (section 5).
  So A1 and the H4 entry step are `d`-uniform for every `s > 0`, and `transfer-two-ends`'s `J-A1w`
  reduces to **H32's `d`-uniformity** (the `p*(d)` of h323) plus **C-xi** — not to `S-graph`.
* **Reading W (weighted).** A1 needs the entry pinning (section 4): a bound on the stable fast
  component at the traverse entry, which H3 does not supply. The honest statement is that `J-A1w`
  then reduces to `S-graph` (or an equivalent entry condition), as the second pass said — but the
  necessity of it is new here, and it is **not** the same obstruction as the second pass's other
  leaves (`J-place`, `J-A1w` of transfer-two-ends) unless those are also read in reading W.
* **The `xi`-weighted exterior chart** makes h44's A4 constants `d`-free (C-xi); it neither
  supplies nor obstructs A1's fast row. The strategy's "so that ... A1 are `d`-uniform by
  construction" is true in reading U, through C-xi.

Which reading closes the parent? Both readings appear in h44, and h44's own A2/A4 are the final
form (reading U). On the evidence of the sources, reading U is the one h44's stated lemma consumes;
reading W is the one h44's auxiliary paragraph raises. **The task's and the strategy's A1 are not
well-defined until `W-AMB` is settled**, by a reading of h44 section 5 against note 184 section 3 —
a step this leaf cannot make into a theorem and states as a join.

## 7. What is still open, precisely

1. **`W-AMB`.** Which norm h44 section 5 intends. A textual/structural reading. If reading U, A1
   closes on H32 + Jgraph + C-xi; if reading W, it needs the entry pinning of section 4.
2. **H32's `p*(d)`.** In reading U this is the whole `d`-uniformity of A1: h323's box has a
   `d`-free radius but a `d`-dependent threshold. This is the known h323/h332-h3-transfer item
   (`M1, M2 ~ 1/W ~ 1/d`), not a new statement.
3. **C-xi.** h44's A4 remainder in the exterior-chart norm, with constants free of `d`. Supplied in
   form by note 185 (1), (2) and the sibling `xi`-weighted leaf, but not stated by any leaf as
   h44's remainder; the `C^7` derivative count is note 184's hand argument.
4. **S-graph.** Reading W's necessary entry input. Not proved; no cited source states it. It is the
   same obstruction as H-ROUND2 G6c's `S4(EXCL)`, [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
   and the siblings' `J-place`/`J-A1w` **when those are read in reading W**.
5. **Strict closure** additionally needs a second agent to check the whole argument, with no
   `sorry`, no read-only join, no open reduction and no missing case. Not met.

## 8. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-d-uniform-a1.chem.py`:
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`. `--sorries` lists exactly
`H32`, `Jgraph`, `C-xi`, `S-xi`, `S-dyn`, `W-AMB`, `S-graph`, all in
`joins_of_the_d_uniform_A1`, and nothing else. The 9 "on assumptions" are the `given` hypotheses of
T1 to T8. The scalar theorems and their content: T1 the three readings of `b_sf` give
`w = Theta(p^-5)`, `Theta(p^-3)`; T2 the final-form reading needs no weight; T3 a fixed box leaves a
`p^5` gap to the pinning; T4 reading U's A1 from the box; T5 the direction of h44's growth; T6 the
`xi`-weight and `p^-5` agree only at `s = 5/3`; T7 the exterior remainder is `d`-uniform with an
`xi`-weight; T8 the finite `d`-free budget. Ruff `check` and `ruff format --check` are run on the
program. `--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that
program imports. The full test suite belongs to the final judge. No float run is used, and nothing
rests on a paper that was only quoted.
