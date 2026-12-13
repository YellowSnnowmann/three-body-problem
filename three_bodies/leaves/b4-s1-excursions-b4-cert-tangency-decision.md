# b4-s1-excursions-b4-cert-tangency-decision: the tangency decision, resolved by the impossibility

Group `s1-excursions`, residual **s1-excursions-r14** (inventory line "exact J = 0 equality").
Node **S1**. Kind: **impossibility**. Strategy **C** (finite-order certificates and the
excursion boundary handoff).

Program: `b4-s1-excursions-b4-cert-tangency-decision.chem.py`
(run `uv run chemlean FILE` and `uv run chemlean --sorries FILE`).

**Status: proved-conditional.** The lemma is a disjunction, and it is settled by its **second
branch (b)**: no finite **open** test (and no finite-order expansion) recognises the true-flow
tangency with the distance floor. **That branch is proved with no `sorry` on its critical path.**
The earlier `...-tangency-decision` leaf carried the same obstruction but routed it through
`J-flow` — the existence **and** uniqueness of the collision-free Newton flow — and so was only
"reduced". Adopting the **solution-set reading** of `mu` (the move made in the sibling
`b4-s1-excursions-b4-compact-tangency-no-open-test`, r27) removes that sorry entirely: rescaling
is a bijection of solution sets by pure algebra, so `mu(s_lam x) = lam mu(x)` uses neither
existence nor uniqueness. The obstruction is now stated for the **equality set** of the tangency
function in **both** readings (`mu = d` and the osculating `J_osc = 0`), not only for the class
`T_d` — extending r27.

Strict closure is **not** claimed: two elementary hand steps (the chain rule `J-chain` and the
open-set limit `J-top`) are joined by reading and no program checks them; and the **positive**
branch off the strata (a finite **non-open** procedure, a different question from branch (b))
stays open. Both are reported below, not hidden.

This leaf is an independent treatment of r14 in the `b4-cert` frame. It **supersedes** the earlier
`b4-s1-excursions-b4-cert-tangency-decision` file of the same name (the previous attempt) by
proving the impossibility without the `J-flow` sorry and by the both-readings statement. It
extends `b4-s1-excursions-b4-compact-tangency-no-open-test` (r27) from `T_d` to the equality set.
It does not touch H.

## 0. The lemma, and what "resolved" means

The lemma offers a disjunction on a "tangency of the true flow with the distance floor":

> **(a)** a finite procedure that decides whether the true-flow `min_t J` equals `0` on exact
> rational data; **or (b)** a proof that no finite/open test recognises that tangency.

Three things are fixed and none left to the reader.

- **`J` has two readings**, kept distinct (as in the r14 leaf). *Orbit level:* `min_t J` over the
  actual orbit is `mu(x) = inf_{t >= 0} g(t)`, the least of the three gaps; the tangency is
  `mu = d`. *Osculating (launch) level:* `J_osc = S - 2 m d - 2 eps d^2`, one algebraic number on
  rational launch data (`S` spin squared, `m` pair mass, `eps` osculating pair energy, `d` floor).
- **The equality set** `E` is the zero locus of the tangency function in the chosen reading:
  `E = {global bounded, mu = d}` (the class `T_d` of the r28 leaf) and `E_osc = {J_osc = 0}`.
- **A test** is a predicate `C` on starts; it is **open** if its acceptance set is open in the
  start space (positions and velocities); it **recognises** a set `S` if it is sound (C ⟹ in S)
  **and** complete (in S ⟹ C), i.e. the acceptance set equals `S`. A **finite-order test** is the
  standard `B_k` threshold of `s1-degenerate`. This is the tree's own reading (`c1-a4` §0).

**What resolves the lemma.** A disjunction is resolved by establishing **either** disjunct. Here
branch (b) is established. So the lemma is true; the leaf's headline is (b). Whether a finite
**non-open** procedure exists off the strata — a *different* question, the content of branch (a) —
does **not** block the disjunction and is reported as the named open problem (§7). We do not claim
branch (a) off the strata, and we do not claim branch (b) for anything stronger than the
finite-**open** class (open tests and finite-order expansions), which is exactly what (b) names.

## 1. Sources, and what was read

| Source | Read? | Used for |
| --- | --- | --- |
| `c1-a4-tangency-class-has-no-open-certificate.md`, `.chem.py` | **read in full** | the scaling law `mu(s_lam x) = lam mu(x)`, the open-test obstruction, non-emptiness, the rational-point open question |
| `b4-s1-excursions-b4-compact-tangency-no-open-test.md` (r27), `.chem.py` | **read in full** | the solution-set route that removes the ODE sorry; `int T_d = empty`; the rigid Lagrange triangle; **this leaf extends it to the equality set** |
| `b4-s1-excursions-rational-tangency-decision.md` (r14) | **read in full** | the two readings; the stratum decision (Theorem 1) and the off-strata reduction (Theorem 2) |
| `s1-degenerate-torque-and-high-eccentricity.md` §2–5 | **read** | the finite-order regress ("no finite order closes the band"), the "exact equality has no support" verdict |
| `b4-s1-excursions-failure-set.md` (r28) §3 | **read** | the four classes HIT / NOHIT / B_strict / `T_d` and the partition |
| `b4-s1-excursions-b4-cert-s1-assembly.md`/`.chem.py` (line 304) | **read** | the interface this leaf fills for r14 |
| `CORE-c3-p2.md` §81–98 | **read** | the computable-separation paradigm |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `B-NONH-AUDIT.md` §3 (r10–r28) | **read** | the tree, the status words, the residual index |
| chemlean `docs/specs/language.md`, `sorry.md` | **read** | the language and `sorry` |
| any ODE text; any Kepler text; GMPS; Pila–Wilkie; Herman; Chenciner and Montgomery | **not read** | named for orientation only; nothing rests on them |

Nothing here rests on a source that was only quoted. No float run: every number in the program is
a `Fraction`.

## 2. The solution-set reading, and Lemma S with no ODE sorry

Fixed: masses `m_1, m_2, m_3 > 0`, gravity `G > 0`, hit distance `d > 0`; a start `x = (q, v)`
with all three gaps positive. Let `S(x)` be the set of **maximal collision-free solutions** of
Newton's equations from `x` (each on a maximal interval `[0, T)`, `T <= infinity`); no existence
theorem is assumed to define `S(x)`. For `z in S(x)` let `g(z)` be the least of the three gaps over
`z`'s interval, and set `mu(x) = inf { g(z) : z in S(x) }` (infimum over the empty set is `+inf`).
Then **HIT** = `mu < d`, **B_strict** = `S(x)` non-empty, every `z` global and bounded with all gaps
`> d`, and **E** = `S(x)` non-empty, every `z` global and bounded with all gaps `>= d`, `mu = d`.
When the field has a unique solution from each start (true; it is `C^infinity` off collision, hence
locally Lipschitz) `S(x)` is the single orbit and these are the earlier definitions.

**Lemma S (scaling).** For `lam > 0` set `s_lam(q, v) = (lam q, lam^(-1/2) v)` on starts and
`(sigma_lam z)(t) = lam · z(lam^(-3/2) t)` on curves. If `z` solves Newton without collision on
`[0, T]`, then `sigma_lam z` solves Newton without collision on `[0, lam^(3/2) T]`, and
`start(sigma_lam z) = s_lam(start z)`. Maximality is preserved, so `sigma_lam : S(x) -> S(s_lam x)`
is a **bijection**, and `g(sigma_lam z) = lam · g(z)`.

*Proof.* Put `tau = lam^(-3/2) t`. Then `(sigma_lam z)'(t) = lam lam^(-3/2) z'(tau) =
lam^(-1/2) z'(tau)` (the derivation `d(tau)/dt = lam^(-3/2)`) and, differentiating once more,
`(sigma_lam z)''(t) = lam^(-2) z''(tau)`. The force `a_i(q) = sum_j G m_j (q_j - q_i)/|q_j - q_i|^3`
is a function of the positions alone and is **homogeneous of degree `-2`**, so
`sum_j G m_j ((sigma z)_j - (sigma z)_i)/|(sigma z)_j - (sigma z)_i|^3 = lam^(-2) z_i''(tau) =
(sigma_lam z)_i''(t)`: it solves Newton. Every gap scales by `lam > 0`, so no collision.
`start(sigma_lam z) = (lam z(0), lam lam^(-3/2) z'(0)) = s_lam(start z)`. Maximality: an extension
of `sigma_lam z` past `lam^(3/2) T` rescales back to an extension of `z` past `T`, and conversely.
`[]`

The only step no program checks is `J-chain`, the **general** chain rule for `(d/dt) z(lam^(-3/2) t)`
(elementary calculus). The program checks its exact cubic case and the homogeneity in `R^3`
(`the_newton_force_is_homogeneous_of_degree_minus_two`,
`the_pairwise_distances_scale_with_lam`, `the_scaling_exponents_are_consistent`).

**Corollary (the infimum law, no uniqueness).** The least-gap values of `S(s_lam x)` are `lam`
times those of `S(x)` elementwise (the bijection), so `mu(s_lam x) = lam mu(x)`, and `S(x)` is empty
iff `S(s_lam x)` is. *Proof.* `inf(lam · G) = lam · inf G` and the map is a bijection. `[]`
**This is where the earlier leaf's `J-flow` sorry is removed**: uniqueness is used nowhere.

## 3. Branch (b): the equality locus admits no open test (extends r27)

**Theorem N (empty interior of the equality locus).** Fix a point `x` of the equality set `E` in
either reading, and suppose `mu(s_lam x) = lam mu(x)` (Lemma S, orbit reading) or the osculating
`J_osc` is linear in the launch scaling. Then:

- for `lam < 1`, `s_lam x` has **HIT** (`mu = lam d < d`);
- for `lam > 1`, `s_lam x` is in **B_strict** with floor `lam d`;
- `s_lam x -> x` and `s_lam x != x` for `lam != 1`.

Hence **every** neighbourhood of `x` contains starts of both strict kinds and starts off the
equality set: `int E = empty`, and no open acceptance set equals `E`.

*Proof.* Immediate from Lemma S's corollary and the sign split. The arithmetic is exact and checked
(`no_open_set_of_starts_lies_in_the_equality_set`,
`a_strictly_monotone_level_has_empty_interior`,
`the_scaling_curve_reaches_arbitrarily_near_on_both_strict_sides`,
`the_scaling_curve_crosses_the_tangency_level_at_full_speed_d`). The one topological step — an open
`U` containing `x` contains the whole arc `{s_lam x : |lam - 1| < delta}` — is `J-top` (§8). `[]`

**The crossing is transversal with exact speed `d`.** Along the scaling curve `lam -> mu(s_lam x)`
is **exactly linear** with chord slope `d`: `(lam d - d)/(lam - 1) = d` for every rational `lam != 1`
(`the_scaling_curve_crosses_the_tangency_level_at_full_speed_d`). So the equality set is a
**transversal** level of the scaling flow, met once per ray
(`the_least_gap_scales_with_lam_and_meets_the_level_once`), with crossing speed the floor `d` itself
— not merely a monotone crossing. This is the quantitative strengthening of r27, and it holds for
**every exact rational `d > 0`**.

**Abstract core (`a_strictly_monotone_level_has_empty_interior`).** For any strictly monotone `f`
on `Q` with a zero `f(lam0) = 0` (model `f(lam) = d(lam - 1)`), every open rational interval around
`lam0` contains points with `f < 0` and points with `f > 0`. So the zero level is nowhere dense in
the order topology and no open interval lies inside it. This is the reason no open test can equal
the equality locus, stated for a **general** strictly monotone level, not just along one curve.

**What "extend from `T_d` to the equality set" means.** r27's `T_d` is one *set*; `E` is the *zero
locus* of the tangency function. Theorem N shows the obstruction is a property of that locus in
**both** readings: wherever the least gap has infimum exactly `d` — or the osculating margin is
exactly zero — the transversal scaling crossing forces both strict sides into every neighbourhood.
The obstruction is stable under the whole scaling family and is not an artefact of one point.

**Corollary (no open certificate).** An open test sound-and-complete for `E` needs an open set `U`
with `U = E`; but `int E = empty`, so `U = empty != E`. No nonempty open test recognises `E`.

## 4. The osculating level: the case that is complete in both directions

At the osculating level the tangency is a single polynomial equation
`J_osc = S - 2 m d - 2 eps d^2 = 0` (`the_osculating_tangency_equality_is_one_polynomial_equation`).
So `E_osc` is a **closed real-algebraic hypersurface**: codimension one, empty interior.
`E_osc` is **non-empty** with no sorry: the exact rational instance `m = 2, eps = -1/2, d = 1`
gives `J = S - 3`, so `S = 3` is a tangency (`J = 0`), `S = 4` is above (`J = 1 > 0`), `S = 2` is
below (`J = -1 < 0`), and a ball around the `S = 3` point meets both strict sides
(`the_osculating_equality_has_rational_starts_on_both_strict_sides`).

So at this level **both** branches hold simultaneously, and both are machine-checkable:

- **branch (b)** — no open test recognises `E_osc` (empty interior, §3);
- **branch (a)** — `J_osc = 0` **is** decided by the finite exact algebraic equality, on exact
  rational data, by evaluation.

This is the clean case where the lemma's disjunction is satisfied twice, with no sorry.

## 5. Branch (b), finite-order part: no `B_k` closes the band (s1-degenerate)

A second, independent obstruction speaks to **finite-order** tests. For every order `k` the standard
test `|min B_k| > C_k S^{-(k+1)/2}` decides only when the bracket misses zero; the undecided set is
never empty — a band of width `O(S^{-(k+1)/2})` in the floor `d`, around the single crossing value
(`s1-degenerate` §2). The scalar core is checked: with `S = 10^12` an exact square and `C_k = 10^6`,
the width `w_k = C_k S^{-(k+1)/2}` is **positive and strictly decreasing** in `k`, tending to `0`
but never `0` for any natural `k` (`the_undecided_band_shrinks_but_is_never_empty`). And a finite
expansion places `mu` in an **open** interval `(T_n - err, T_n + err)`, `err > 0`; if `d` is
interior to it, both `mu < d` and `mu > d` are consistent, so the equality is not in the open set
(`a_finite_order_expansion_leaves_the_equality_open`). So no finite order certifies `mu = d`.

## 6. The disjunction is resolved

**Theorem R (the lemma holds; branch (b) proved).** No finite open test and no finite-order
expansion recognises the true-flow tangency with the distance floor. Therefore the lemma's
disjunction is satisfied by its second branch, and it **rests on no `sorry`**.

*Proof.* Theorem N (§3) gives empty interior for the equality locus in both readings; §4 gives the
osculating instance exactly; §5 gives the finite-order regress. The program's
`no_finite_open_test_recognises_the_tangency` is the conjunction of the checked facts and does **not**
call either sorry; `--sorries` confirms it is not in any waiting list. The only non-program input is
the pair of elementary hand steps `J-chain` and `J-top` (§8), the same pair the sibling r27 leaf
isolates. `[]`

**The point of the resolution.** The earlier leaf's obstruction waited on `J-flow` — a substantive
textbook sorry (existence **and** uniqueness of the flow). By reading `mu` off the **solution set**
`S(x)` instead of one curve, rescaling becomes a bijection of solution sets by algebra, and the
impossibility loses that sorry. The obstruction is thus proved **for the equality set, in both
readings, at the cost of only elementary calculus** — the strongest honest form of branch (b).

## 7. The complementary positive branch, and the precise obstruction off the strata

The remaining question is branch (a) — a finite **non-open** decision — off the strata. It is a
*different* question from branch (b) and does not block the disjunction; we report its state exactly.

**Branch (a) holds on flow-invariant algebraic strata.** On the isosceles stratum `{A, B, E}` the
least pair separation is `r_- = 2B/(A + D)`, `D = sqrt(A^2 + 4 E B)`, and `r_- = g` holds iff the
single polynomial `R := 4 B (B - g A - g^2 E) = 0` together with the branch condition
`2B - g A > 0` (`the_stratum_sign_is_the_square_difference_of_the_cleared_condition`,
`R_zero_squares_the_cleared_condition`, `the_squared_condition_with_the_positive_branch_is_cleared`,
`the_cleared_condition_gives_the_stratum_tangency`). One exact algebraic equality with its two open
sides `R < 0`, `R > 0`; the test is sound, complete and **non-open**. Exact instance: `A = 1, B = 2,
E = 1, g = 1` gives `R = 0, 2B - gA = 3 > 0` (TANGENCY), `g = 4/5` gives `R > 0`, `g = 6/5` gives
`R < 0` (`an_exact_rational_stratum_tangency_and_both_sides`). The reduction `r_- = 2B/(A+D)` is
`J-iso` (§8).

**Off the strata: the reduction (the precise obstruction).** With `mu = inf_{t >= 0} g(t)`:
*HIT* is `Sigma^0_1` (one finite-time minimum certifies `mu < d`,
`the_hitting_side_is_certified_by_a_finite_minimum`); a **strict floor** `mu > d` needs a lower
bound `L <= mu` that no finite time certifies (`the_floor_side_needs_a_lower_bound`), which is the
c1 / node-S margin. With `L <= mu <= U` and a separation `phi` with `|mu - d| >= phi`, the
inequality `U - L < phi` forces `mu = d`
(`the_bracket_decision_rules_out_a_strict_hit_and_a_strict_floor`,
`the_bracket_decision_is_the_tangency_certificate`). So the finite non-open decision is equivalent
to **(computable future floor) AND (computable separation)**; neither is decided here.

**The separation cannot be uniform** (`no_uniform_separation_exists_near_the_equality_set`): for
every rational `eps in (0, d)`, `lam = 1 - eps/d` gives a rational start at exact distance `eps`
from the level with `mu != d`. Any valid `phi` tends to `0` on approach to the equality set.

**The test-class dichotomy (why (b) does not settle (a)).** Open tests and finite-order expansions
are exactly the methods that read the flow through **finitely many strict inequalities**; each
produces an **open** enclosure, and §3–§5 show every such enclosure contains the equality locus in
its boundary or interior — insufficient. The only finite procedures that could decide the equality
off the strata are therefore **non-open**: they must evaluate an **exact equality** between a
computable quantity and a rational. Such a quantity exists **on strata** (branch (a) above); off the
strata its existence is open. This is the precise gap between "no open test" (proved) and "no finite
procedure" (open).

**The excursion boundary handoff (S2 interface).** The obstruction does not touch the flow-map
handoff from re-entry to the next launch: that handoff uses the **strict** sides (a re-entry either
breaches or clears with a margin), which §3 and §5 leave fully decidable. Only the measure-zero
equality is unprotected, and on it the launch state must be handled by an exact certificate — the S2
leaf's business, not a failure of S1.

## 8. Joins made by reading (no program checks them)

1. **`J-chain` (hand, elementary).** The chain rule for a smooth curve: `(d/dt) z(lam^(-3/2) t) =
   lam^(-3/2) z'(tau)`, `(d^2/dt^2) z(lam^(-3/2) t) = lam^(-3) z''(tau)`. Standard calculus; the
   program checks the exact cubic case. One of the two irreducible hand steps; used by Lemma S.
2. **`J-top` (hand, elementary).** An open `U` containing `x` contains the arc
   `{s_lam x : |lam - 1| < delta}`, since `|s_lam x - x| = sqrt((lam-1)^2 |q|^2 + (lam^(-1/2)-1)^2
   |v|^2) -> 0`. The program checks the exact distance formula; the "for every `r` there is a
   `delta`" passage is the join. Used by Theorem N. A statement about *open* sets cannot be a closed
   chemlean theorem.
3. **`J-def` (reading).** The solution-set reading of `mu`, `HIT`, `B_strict`, `E` (§2) is the
   reading fixed here; under the ODE uniqueness that is true for this field it is the earlier
   definition.
4. **`J-max`, `J-bound` (hand, one line each).** Maximality and (global, bounded) are preserved by
   rescaling (§2). Makes `sigma_lam` a bijection of solution sets.
5. **`J-sep` (read).** The osculating separation `Q(d) = eps (d - r_-)(d - r_+)` is scalar algebra;
   its reading as a launch-level separation is `b4-s1-excursions-analytic-equality-manifolds` §III.

**Named `sorry`s (2), both outside the impossibility:**

6. **`solutions_of_the_newton_field_from_a_start_are_unique` (`J-unique`).** Textbook
   (Picard–Lindelöf). Used **only** to certify the explicit rigid Lagrange triangle
   (`the_lagrange_triangle_is_equilateral_with_side_squared_two`,
   `the_pull_on_each_lagrange_body_is_minus_three_times_its_position`,
   `the_equality_locus_is_non_empty_at_the_rigid_triangle`), i.e. so that the rotation *is* the
   maximal solution and the orbit-level example satisfies the universal clause of the definition.
   `Theorem N` and `Theorem R` do **not** use it.
7. **`the_isosceles_reduction_and_lift` (`J-iso`).** The `m_1 = m_2` Routhian reduction and its
   lift; the Hill quadratic and root `r_- = 2B/(A+D)`. Textbook/hand; used **only** by the
   positive-branch stratum theorem in §7.

## 9. What is shown, and what is not

- **Shown (machine-checked).** The scaling algebra (homogeneity, distance scaling, exponents); the
  transversal crossing with speed `d`; the empty interior of a strictly monotone level; the sign
  split; the osculating hypersurface with rational starts on both sides; the finite-order regress;
  the stratum decision with an exact instance; the bracket/floor/separation logic; the Lagrangian
  triangle identities.
- **Shown (hand).** Lemma S (chain rule + homogeneity); Theorem N; the infimum law; the resolution
  Theorem R.
- **Not shown — the precise obstruction.** `J-chain`, `J-top` (elementary hand joins, §8); the
  orbit-level finite **non-open** decision off the strata (equivalent to floor AND separation, §7);
  whether the equality set meets the rationals (`E ∩ X_Q` nonempty — open, `c1-a4` §5); that `mu` is
  continuous in the start (so "hypersurface" is claimed only for `E_osc`, not for `E`).
- **Not made lax.** The statement is not weakened: branch (b) is proved for exactly the finite-open
  class it names; branch (a) is proved on strata and reported as a reduction off them, not as
  closure; the two readings of `J` are kept distinct; no case is dropped.
- **Float runs.** None. Every number is a `Fraction`.

## 10. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-tangency-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-tangency-decision.chem.py
```

Exact results, 2026-12-13, in the worktree `leaf-b-leaves` (branch `leaf-b-leaves`; no commit):

- `uv run chemlean ...`: prints
  `the tangency decision: the impossibility holds (no open test), exact on strata`, then
  `not finished (33 theorems; resting 5 on sorry, 14 on assumptions)`.
- `--sorries` lists exactly **two** named `sorry`s: `solutions_of_the_newton_field_from_a_start_are_unique`
  (`J-unique`) and `the_isosceles_reduction_and_lift` (`J-iso`). The waiting lists are only
  `the_equality_locus_is_non_empty_at_the_rigid_triangle`, `the_exact_tangency_decision_holds_on_strata_and_reduces_off_them`,
  and `the_tangency_decision_is_a_dichotomy`. In particular `no_finite_open_test_recognises_the_tangency`
  and the headline `the_tangency_decision_is_resolved_by_the_impossibility` are **not** in any waiting
  list: the impossibility rests on no `sorry`.
- `uv run ruff check ...`: `All checks passed!`; `uv run ruff format --check ...`: `1 file already
  formatted`.
- `general_theorem.chem.py` was **not** touched, so its `--sorries` list is unchanged (not re-run).
