# b6-focus-r-statement-p-a1: the exact circular first-leg separator, its computable decision, and the nonvanishing blocker

Parent R of [LEAF_B.md](../../LEAF_B.md) (row R). Child **Statement P**: the sub-threshold
circular first-leg separator. Exact residual assigned here: *prove the exact circular first-leg
separator with a computable decision, not only an enclosure.* Independent Sonnet attempt 1/3.

Program: [b6-focus-r-statement-p-a1.chem.py](b6-focus-r-statement-p-a1.chem.py). `uv run
chemlean` prints `ok (18 theorems; resting 5 on assumptions)`; `--sorries` lists **no sorry**.
The five assumptions are the `given(...)` hypotheses of the symbolic steps, not missing proofs.

**Status: reduced. Not closed. `strict_closed = false`.** What this attempt supplies:

1. **The exact separator, and an exact decision.** The first-leg fate is the sign of the outer
   energy limit `B_inf` (Section 2). At a section,
   `B_s = (z^2/2 - K)/R` exactly, and `|B_inf - B_s| <= C_W/(3R^3)`, where `|W| <= C_W/R^4`
   is the tidal acceleration. So the sign of `B_inf` is decided exactly, with no enclosure
   uncertainty, by comparing the exact rational `B_s` with the exact rational tail bound
   (Theorem 1, checked symbolically). This is the "computable decision" the residual asks for.
2. **The uniform fixed-order separator is equivalent to one scalar nonvanishing condition.**
   On a compact launch family `K`, with a uniform `C_W`, a fixed clock order with a uniform
   margin exists **iff `inf_K |B_inf| > 0`** (Theorem 3). When it holds, the launch-energy order
   already works. This replaces the sibling leaf's residual R1 ("the deciding order may be
   unbounded; it needs a no-algebraic-arc descent") by an exact condition (Section 6).
3. **The velocity box does not meet that condition.** At its two ends the launch energy is at
   most `-7K/(16R)` and at least `K/(2R)`; the tail cannot flip either. By continuity and the
   intermediate value theorem the box contains a launch with `B_inf = 0` (Theorem 4, the
   arithmetic checked, the IVT a named join). So P is **false for the full velocity box**, and
   no proof can use the box alone; the record family's avoidance of the separator is a genuine
   input.
4. **The exact residual.** `K` misses the separator `{B_inf = 0}`, i.e. `inf_K|B_inf| > 0`.
   By reading, that separator is the critical-shot surface of node P2. So the child is reduced
   to the P2 recognition core in its energy form (Section 7).

Nothing here decides a rational start, and no record family is shown to avoid the separator.
No statement below is weakened, no bound widened, no case dropped.

## 0. What was read, and what is joined

| Source | Read status |
| --- | --- |
| [b4-x-integration-r-node.md](b4-x-integration-r-node.md) and its `.chem.py` header | **read in full** |
| [b4-r-return-statement-p-radial-circular.md](b4-r-return-statement-p-radial-circular.md) and its `.chem.py` | **read in full** |
| [r2-g6-r-circular-below-threshold-obstruction.md](r2-g6-r-circular-below-threshold-obstruction.md) | **read in full** |
| `LEAF_B.md` rows R, P, P1, P2, O2, T3; `CONTINUE.md` R rows | **read** |
| [CORE-c3-p2.md](CORE-c3-p2.md) sections 2 and 3 | **read** |
| [b6-focus-p-p2-a1.md](b6-focus-p-p2-a1.md) sections 0 to 2 | **read** |
| [b6-focus-p-p1-a1.md](b6-focus-p-p1-a1.md) | **read in full** (sibling style and the class-B counterexample) |
| `chemlean/docs/specs/language.md`, `every-case.md`, `cases.md`, `sorry.md` | **read** |
| notes 125, 129, 130, 131, 132, 178, 180, 181, 182, 41 | **not read directly this pass.** Used only through the leaves above, which say they read them. Nothing here rests on any note beyond the sibling leaf's stated content. |
| any paper outside the repo | **none read, none used** |

Joins made by reading, checked by no program. They are the whole analytic content of the leaf.

* **J1 (model).** On the outward leg the outer body obeys `Y'' = -K Y/R^3 + W`, `K = m + m3`,
  `G = 1`, with `W` the tidal acceleration and `|W| <= C_W/R^4` for a circular inner pair whose
  size stays near `a_inf`. This is the standing model of the sibling leaf (its J1 and J2); the
  quadrupole force is `R^-4` and the octupole average is zero there. Also `dB/dR = W` for
  `B = R'^2/2 - K/R + h^2/(2R^2)`.
* **J2 (continuity and the IVT).** `B_inf` is continuous in the launch data on a compact set:
  the tidal field and the flow are continuous, and the improper integral `int_R^inf W dR` is
  uniformly small by J1. The intermediate value theorem is the textbook one.
* **J3 (tail).** `int_R^inf C_W rho^-4 d rho = C_W/(3R^3)`; the error of `B_s` against `B_inf`
  is at most that. Checked in the program.
* **J4 (coefficients).** `b6 = -C(1 - 3e3^2)`, `C = G m3 mu a^2/(4 mu3)`, and the order-nine
  coefficient `Psi` are the sibling's formulas, cited, not re-derived from the multipoles. The
  program re-checks their sign structure and the tie sets.
* **J5 (P2 identity).** By [b6-focus-p-p2-a1](b6-focus-p-p2-a1.md) Lemma 2 and the p2 leaves it
  cites, the critical-shot surface `Delta = 0` is the zero-speed-departure surface; the outer
  energy of that surface is `B_inf = 0`. Used only to name the separator, never as a proof.
* **J6 (records).** The "compact family" of P is the closure of the launch data of the records
  as `R -> infinity`, in the variables of the sibling leaf. This is a reading of P's words, not
  a dynamical claim.

## 1. The exact identity and the tail bound

Per unit `mu3`, with `e = Y/R`, `s = R^(-1/2)`, `z = V/s`, `w = e.z`, `h = Y x V`, the outer
energy is

    B = R'^2/2 - K/R + h^2/(2R^2) = V^2/2 - K/R.

At any section, `R' = w s`, `V^2 = z^2/R`, and `h^2 = |e x z|^2 R`, so

    B_s = (z^2/2 - K)/R.                                     (1.1)

This is exact and checked (`launch_energy_is_z_squared_over_two_minus_K_over_R`). Along the
outward branch, `dB/dR = W` (J1). Define the asymptotic energy by

    B_inf := B_s + int_R^inf W dR,   |B_inf - B_s| <= C_W/(3R^3).   (1.2)

On an escaping branch this is `lim B`. The bound is exact arithmetic
(`the_tail_of_the_tidal_work_is_C_over_three_R_cubed`).

**The trichotomy, exact.** `B_inf > 0` gives `R'^2 -> 2B_inf > 0`, a fast escape. `B_inf < 0`
gives `R'^2 < 0` for every large `R`, so a turn at the larger Kepler root. `B_inf = 0` is the
parabolic (zero-speed) case. This is the sibling's dichotomy; the program re-checks the two
ends. The **exact separator** is `Z = {B_inf = 0}`.

## 2. Theorem 1 (exact computable decision)

**Theorem 1.** Let the launch data and a section `R` be given, and let `C_W` bound `|W|` on the
leg. If `|B_s| > C_W/(3R^3)` then `sign(B_inf) = sign(B_s)`, and the return value is exact: the
sign is never wrong. If `B_s > C_W/(3R^3)` the conclusion is `B_inf > 0`; if
`B_s < -C_W/(3R^3)` it is `B_inf < 0`.

*Proof.* `|B_inf - B_s| <= C_W/(3R^3) < |B_s|` puts `B_inf` on the same side of zero as `B_s`.
Both directions are shown symbolically in
`positive_launch_energy_above_the_tail_keeps_the_sign_of_B_inf` and
`negative_launch_energy_below_minus_the_tail_keeps_the_sign_of_B_inf`. The threshold is
`R^3 > C_W/(3|B_s|)`, checked (`the_positive_margin_is_R_cubed_above_C_over_three_Bs`). ∎

This is an exact decision, not an enclosure: the comparison is between exact rationals, and a
passed test certifies the sign of the limit. The decision **fails** only when
`|B_s| <= C_W/(3R^3)`, i.e. in the boundary layer where the tide competes with the launch
energy. There the test is refined by the next tidally accumulated term, below.

**Refinement at a fixed record radius.** The sibling leaf's orders are the successive
refinements: `S_6 = B_s + b6/R^3` has tail `O(R^{-9/2})`; `S_9 = S_6 + Psi/R^(9/2)` has tail
`O(R^{-5})`. The margin test at each order is the same as (1.2) with the smaller tail. The
program checks the exponent bookkeeping (`the_decision_order_grows_as_the_margin_shrinks`) and
three exact scenarios (`the_exact_decision_on_three_exact_scenarios`): the launch-energy order
decides a generic launch; it fails and order 6 decides the boundary layer with `|B_inf|` of order
`R^-3`; order 6 fails and order 9 decides the tie set `Phi = 0`.

## 3. Theorem 2 (the separator is a closed set, and is not empty on the box)

`Z = {B_inf = 0}` is closed, because `B_inf` is continuous (J2). On a connected launch family
whose ends have opposite signs of `B_inf`, `Z` meets the family: the intermediate value theorem.
Theorem 4 below is the exact instance for the velocity box.

## 4. Theorem 3 (uniform fixed order iff a positive lower bound)

Let `K` be a compact launch family, and let `C_W` bound `|W|` uniformly on its legs (J1 on a
compact set).

**Theorem 3.** The following are equivalent.

(a) One fixed clock order decides every launch of `K` for all large `R`, with a uniform positive
margin.
(b) `inf_K |B_inf| > 0`.
(c) `K` does not meet `Z`.

When they hold, the launch-energy order already works: for `R^3 > 2C_W/(3m)`, `m = inf_K|B_inf|`,
the test of Theorem 1 passes for every launch.

*Proof.* (b) `=>` (a): `|B_s| >= |B_inf| - C_W/(3R^3) >= m - C_W/(3R^3) > C_W/(3R^3)` once
`C_W/(3R^3) < m/2`. The two signs are
`a_positive_lower_bound_on_B_inf_gives_a_uniform_margin` and
`a_negative_upper_bound_on_B_inf_gives_a_uniform_margin`. (a) `=>` (b): suppose a fixed order
`k` had a uniform margin `e > 0`, so `|S_k| >= e`, with the uniform remainder
`|S_k - B_inf| <= E_k(R) -> 0`. If `inf|B_inf| = 0`, pick a launch with `|B_inf| < e/2`; then
`|S_k| <= |B_inf| + E_k(R) < e` for large `R`, a contradiction. This is
`a_vanishing_margin_cannot_be_certified_by_a_fixed_order`. (b) `<=>` (c): a continuous function
on a compact set is bounded away from zero exactly when it never vanishes. ∎

**Correction to the sibling's R1.** The sibling leaf states the residual as "the deciding order
is not bounded over the compact family; this needs the notes' no-algebraic-arc descent." That
conflates two things. Once `B_inf` is bounded away from zero, a fixed order exists at once
(the launch-energy order above); no algebraic-arc descent is needed for boundedness. Conversely, if `inf|B_inf| = 0`,
**no** fixed order has a uniform margin at any order, algebraic arc or not. So the genuine
residual is the scalar condition (b), not the boundedness of an abstract order. Moreover the
analogous no-arc input is reported false in the model for the inner ladder
([CORE-c3-p2.md](CORE-c3-p2.md) section 3 item 5; its S3-l3 row keeps "no semialgebraic arcs"
open and records the proposed main input as false), so it is not a foundation this leaf can
rest on. It is also unnecessary here. This is the main new content of the attempt.

## 5. Theorem 4 (the velocity box contains the separator, so P is not universal)

Write `w = e.z`, `q = |e x z|^2`, and `B_s = (w^2 + q)/(2R) - K/R`. The box is
`K <= w^2 <= 3K` with `q <= K/8`; the bound uses only `q <= K/8`, so it covers the radial
scaling `q = O(1/R)` as well.

* At `w^2 = K`: `B_s <= (K + K/8)/(2R) - K/R = -7K/(16R) < 0`.
* At `w^2 = 3K`: `B_s >= (3K)/(2R) - K/R = K/(2R) > 0`.

The tail bound cannot flip either end once `R^2 > 16C_W/(21K)` (the low end) and
`R^2 > 2C_W/(3K)` (the high end); both are checked exactly
(`the_box_ends_have_opposite_launch_energy`, `the_tail_cannot_flip_either_box_end`,
`the_box_ends_bracket_a_zero_of_B_inf`). With continuity of `B_inf` in `w` (J2), the
intermediate value theorem gives a launch in the box with `B_inf = 0`.

**Consequence.** The literal claim "no first parabolic departure over the velocity box" is
**false**, for every large `R` and every fixed admissible choice of the remaining data. The box
hypotheses of P are not enough: the box always straddles the separator. So the record family
must avoid `Z` for a reason beyond the box; that avoidance is the input (b) of Theorem 3. The
zero-speed departure the family must recognise is exactly this critical launch. This is a
corrected reading of P, not a weakening: P as a universal statement over all compact families in
the box is refuted; P as a statement about a specific record family remains open.

## 6. The precise residual

By Theorem 3, the child is equivalent to `inf_K|B_inf| > 0` for the record family `K`, i.e.
`K` misses the separator `Z`. By J5, `Z` is the critical-shot surface of node P2: the launch
with `Delta = 0` at which the last outward leg turns into a zero-speed departure. So the
residual is exactly:

> **RP.** No accumulation point of the record launch data is exactly parabolic: the records
> keep a positive lower bound on `|B_inf|` (and so, by the margin, a uniform fixed-order
> decision).

RP is not proved here. It is not a measure or category statement (the sibling
[r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) rules those out; cited through
the sibling, not read this pass). It is the arithmetic recognition core of P2 in its energy form. The candidate
routes and their state:

* the box route: **dead** by Theorem 4;
* a fixed-order cascade route at a single record radius: **sound**, and exact per launch, but it
  cannot give uniformity without RP (Theorem 3), so it is not a route to P;
* a no-algebraic-arc descent: **not needed** for Theorem 3, and reported false in the model for
  the inner ladder, so not a usable input here;
* the P2 recognition route (any proof that no exact record is the critical shot): **sufficient**,
  and by the equivalence in Theorem 3, also necessary.

## 7. What a proof of the child still needs

1. RP in one of its forms: `inf_K|B_inf| > 0`; or `K` misses the critical-shot surface; or no
   record is exactly parabolic. Each is the same condition (Theorem 3, J5).
2. The two measurable inputs used above: J1 (the model and `|W| <= C_W/R^4`) and J2 (continuity
   plus the IVT). Both are standard and are stated, not hidden.
3. For the finite record radius (as opposed to "for all large `R`"), the higher-order
   coefficients `b6` and `Psi` of the sibling are needed; they are cited (J4) and their sign
   structure and tie sets are re-checked. This leaf does not re-derive them.

## 8. Status of each exact residual in the task

| Residual | Status in this attempt |
| --- | --- |
| exact separator | **supplied**: `Z = {B_inf = 0}`; the trichotomy is exact (Sections 1-3) |
| computable decision | **supplied**: Theorem 1, exact rational comparison, never wrong; refined at fixed `R` by the order-6 / order-9 terms |
| not only an enclosure | **proved**: a passed margin test certifies the sign of the limit, not just a bracket |
| uniform fixed order | **characterised**: iff `inf_K|B_inf| > 0` (Theorem 3) |
| uniform fixed order on the box | **refuted**: the box contains `Z` (Theorem 4) |
| RP on the record family | **open**; the precise blocker |

## 9. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-statement-p-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-statement-p-a1.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-statement-p-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-statement-p-a1.chem.py
```

Recorded exactly (run 2026-12-13 in this worktree):

```text
b6-focus-r-statement-p-a1.chem.py: ok (18 theorems; resting 5 on assumptions)
b6-focus-r-statement-p-a1.chem.py: ok (18 theorems; resting 5 on assumptions)
All checks passed!
1 file already formatted
```

`--sorries` lists **no sorry**. The five assumptions are the `given(...)` hypotheses of
the two directions of Theorem 1, the two uniform-margin directions and the vanishing-margin
step; they are conditional implications, not missing steps. `general_theorem.chem.py --sorries` was **not**
run: no file it depends on changed. `uv run pytest` and whole-tree ruff were not run, per the
task's scope.

## 10. What is shown, and what is not

**Shown.** The exact launch-energy identity and the exact tail bound. The exact, computable
decision (Theorem 1) and its finite-radius refinements at orders 6 and 9, with the tie sets
`e3^2 = 1/3` and `Phi = 0`. The equivalence "fixed-order separator iff `inf_K|B_inf| > 0`"
(Theorem 3), which replaces the sibling's no-algebraic-arc residual by a scalar nonvanishing
condition. The refutation of the universal box reading by the IVT (Theorem 4), with the endpoint
arithmetic exact. The precise residual RP and its identity with the P2 critical-shot core.

**Not shown, and not claimed.** RP. That any record family avoids `Z`. That a rational start is
or is not in the parabolic set. Any bound on the deciding order for the record family beyond
Theorem 3. Any closure of node R or P. The r6 order `R^(-5/2)` (which rests on r6's sorries A
and B) is not used. No float run is used as proof; every number in the program is an exact
rational. No sibling leaf is edited; where a sibling is sharper it is cited, and the one
correction (R1 is nonvanishing, not bounded order) is stated against the text, not against a
recovered draft.
