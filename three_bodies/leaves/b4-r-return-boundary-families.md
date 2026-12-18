# b4-r-return-boundary-families: the two boundary families of node R, classified as far as they go

Serves node R of `LEAF_B.md` (residual ids `r-return-r25`, the isosceles strategy, and
`r-return-r26`, the tangency class `T_d`). Files: this note and
[`b4-r-return-boundary-families.totum.py`](b4-r-return-boundary-families.totum.py).
No old leaf is edited. This note supersedes nothing; it classifies two sets that the
existing leaves left open.

**Status: reduced, with two proved lemmas.** The two boundary families are `T_d` (the tangency
class, `c1-a2`/`c1-a3`/`c1-a4`) and `U` (the isosceles undecided set, `c1-b6`). For `T_d` this
note proves the scaling classification afresh (Lemma 1), the rational-ray alternative (Lemma 2),
and a cross-family exclusion against any floored family, in particular the isosceles family
(Lemma 3). For `T_d ∩ M1`, and for both properties asked of `U` (interior and rational
membership), the honest status is **reduced**: the questions are cut to precise open statements
and **not decided**. `strict_closed` is **false**: no second agent has run the soundness check,
and the `sorry`s below are not machine-checked.

## Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (R and M0 rows, the B table, the H section) | read |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` (all) | read |
| `c1-a3-failure-set-is-O-P-or-tangency.md` (all) | read |
| `c1-a4-tangency-class-has-no-open-certificate.md` (all) | read. Its scaling theorem is re-derived here, not quoted |
| `c1-b6-isosceles-coverage-limits.md` (all) | read. Its isosceles reduction and floor are re-derived here |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (all) | read. Holds the turn sandwich (`turn_sandwich_of_c2_m1_a1`) |
| `r2-g9-t3-chazy-partition.md` (all) | read. Holds the far-body facts (`far_body_facts_of_g9`) |
| `m0-confinement-bound.md` (all) | read. Its radius bound is the M0 mechanism |
| `c2-m1-c2-two-dimensional-invariant-subsystems.md` section 6 (the cone argument) | read at the level `c1-b6` reports; **not re-audited** |
| Chazy, GMPS, Alekseev, Moeckel, Chenciner-Montgomery, KAM/Herman | **quoted, not read.** Nothing here rests on them; where a leaf reports them they are marked |

Joins made by reading (no program checks them):

1. **J-def.** The definitions of HIT, NOHIT, `B_strict`, `T_d`, `mu(x)`, the size `S`, the least
   gap `g`, M1, `S1`, a launch and a turn (`c1-a3` section 1, `c1-a4` section 0). They are
   taken as the repo reads them; the "hit" convention is `g < d` (`c1-a4` J4).
2. **J-scale.** The flow scaling law `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)` and the
   corollary `mu(s_lam x) = lam mu(x)`. Hand, section 2. Since 2026-12-17 no longer a named
   `sorry`: the program checks, for every place, mass, `G` and `lam = mu^2 > 0`, that each pull
   term scales by `lam^(-2)` and that the scaled motion has Newton's rates, and it calls J1 of
   `b4-f-foundations-validated-tracking` (Picard-Lindelof, a named `sorry` there) for
   uniqueness. Read: the motion read at `t / mu^3` changes at `1 / mu^3` times its rates (the
   chain rule for a change of time by a constant factor); Newton's pull on a body is the sum of
   the pull terms of the other two; the field is locally Lipschitz off collisions, so J1
   applies; and the maximal intervals match (scale back by `1 / lam`).
3. **J-iso.** The isosceles Routh reduction to `(rho, zeta)` with integrals `E, L`, the pair
   threshold `E* = -G^2 m^5/(4 L^2)`, and the all-time floor `rho >= A/B` (`c1-b6` sections 1, 3).
   Hand there; the algebra is re-checked here. The continuous-time floor uses `c1-b6`'s J2
   (global existence) and J1 (invariance), which are **not** re-proved here.
4. **J-kepler.** Kepler orbits exist, are periodic, and pass every phase. Since 2026-12-18 no
   longer a named `sorry` here: the program checks the ellipse by its eccentric anomaly for every
   `mu, A > 0` and `0 <= e < 1`, and calls J1 (Picard-Lindelof) and J4 (the mean value theorem) of
   `b4-f-foundations-validated-tracking` (named `sorry`s there, open under F1). Read: section 12.
   The continuous dependence of the finite-time flow that this join named before is not claimed:
   no theorem here and no caller uses it; section 8 (`X` is open) takes it from `c1-b6`'s own J3.
5. **J-sand.** `turn_sandwich_of_c2_m1_a1`: `(275/686) B <= u R <= (345/343) B` at a far turn.
   Discharged by reference in section 6, not re-derived.
6. **J-far.** `far_body_facts_of_g9`: `R'' <= -K/(2R^2) < 0`, `R' >= 0` eventually, the
   spin bound, for `R >= S1`. Discharged by reference in section 6, not re-derived.
7. **J-mo.** That the later-crossing hypotheses at a fixed `S1` do not depend on the orbit's
   later history. `m0-confinement-bound` flags this as unchecked; it is also **not** checked here.

No float run is used as proof. Nothing here rests on a source that was not read.

## 0. What is asked

`LEAF_B.md` node R: *exclude a last outward leg with no return, or prove a global radius bound*;
node M0: *no more distant excursions*. The two **boundary families** are the sets the existing
leaves could not decide:

* **`T_d`** (tangency class): bounded global orbits with `mu(x) = d`, `d` the hit distance.
  The failure set of the strict gap floor (`c1-a2` section 6, `c1-a3` Theorem 1).
* **`U`** (isosceles undecided set): in the spatial isosceles family `(m, m, M)`, the closed set
  `N' \ (H ∪ A ∪ X)` of starts that are neither Hill-bounded, nor enclosed by a certified
  invariant circle, nor found escaping (`c1-b6` sections 4, 5).

The task asks, without using H: for the isosceles strategy decide whether `U` has interior and a
rational start, and on `U` produce a radius bound or an exact unbounded witness; for `T_d` decide
`T_d ∩ M1` and rational membership, discharge the two named inputs, and supply the exact non-open
certificate or HIT/launch alternative at every rational `T_d` start; and keep the
floor-augmented margin UM distinct from the turn margin. This note answers each.

## 1. Setting

Fixed masses `m_1, m_2, m_3 > 0`, gravity `G > 0`, hit distance `d > 0`. A start `x = (q, v)`
has all three gaps positive. `g(t)` is the least gap along the orbit; `mu(x) = inf_{t>=0} g(t)`;
`S(t)` is the largest gap.

    HIT(x):     mu(x) < d.
    B_strict(x): orbit global, bounded, mu(x) > d.
    T_d:        orbit global, bounded, mu(x) = d.

`B, O, P` are the three cases of the limsup / liminf of `S` (`r2-g9` section 2). `T_d ⊆ B`,
disjoint from `O` and `P` (`c1-a3` section 1). M1 (`c1-a3` section 1) means: one fixed nearest
pair `{i, j}` on every excursion with `R >= S1`, where `R` is the distance of the far body from
the pair's centre and `S1` is a fixed threshold. `u = E_pair - E` at a far turn.

## 2. T_d, Lemma 1: the scaling classification (proved)

For `lam > 0` put `s_lam(q, v) = (lam q, lam^(-1/2) v)`.

**Lemma 1 (scaling).** (i) `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)` wherever either side
exists. (ii) `mu(s_lam x) = lam mu(x)`. (iii) `s_lam x` is global and bounded exactly when `x`
is. (iv) `T_d` meets the ray `{s_lam x : lam > 0}` in at most the point `lam = 1`.

*Proof.* (i) is the chain rule on `y(t) = lam q(lam^(-3/2) t)`: `y'(t) = lam^(-1/2) q'(tau)` and
`y''(t) = lam^(-2) q''(tau)` with `tau = lam^(-3/2) t`, and the Newton force is homogeneous of
degree -2 in the positions, so `y` solves the equations from the start `s_lam(q, v)`; uniqueness
(J1 of validated-tracking, Picard-Lindelof) identifies it with `Phi_t(s_lam x)`. Checked for
every case since 2026-12-17: `the_scaled_gap_is_lambda_times_the_gap`,
`each_pull_scales_by_lambda_to_the_minus_two` and `the_scaled_motion_has_the_rates_of_the_flow`
(`lam = mu^2`, in space, every mass and `G`); the older
`the_force_is_homogeneous_of_degree_minus_two` checks sample rational data only. (ii) Gaps scale by `lam` at matched
times, and `t = lam^(3/2) tau` runs over all `t >= 0` as `tau` does, so the set of gap values is
scaled by `lam`; the infimum scales (`the_least_gap_scales_...`). (iii) is immediate from (i),
(ii) and positions scaling by `lam`. (iv) `mu(s_lam x) = lam d` equals `d` only at `lam = 1`,
and `lam -> lam d` is strictly increasing (`the_least_gap_scales_...`). `QED`

**Corollary 1 (empty interior; no open test).** `int T_d = ∅`. For `x in T_d`, no open
certificate is sound for HIT, for NOHIT, for `B_strict`, or for `T_d` at `x`: every
neighbourhood of `x` contains the HIT starts `s_lam x` (`lam < 1`) and the `B_strict` starts
`s_lam x` (`lam > 1`).

*Proof.* By Lemma 1(iv) `T_d` is transverse to every scaling ray. An open set containing `x`
contains `s_lam x` for `lam` near 1, and those are not in `T_d`; so `x` is not interior. The
soundness statement is the same fact read for each answer: `s_lam x` with `lam < 1` has
`mu = lam d < d`, a `lam > 1` one has `mu = lam d > d`, and neither is in `T_d`. `QED`

This is `c1-a4` Theorem 1 and Corollary 2, re-derived. It needs no derivative hypothesis and no
estimate. In particular the posed "non-degenerate derivative" hypothesis of the task is
unnecessary, matching `c1-a4` section 4.

## 3. T_d, Lemma 2: the rational-ray alternative (proved, conditional on existence)

**Lemma 2.** If `lam = mu^2` with `mu` rational, then `s_lam` sends rational starts to rational
starts. Hence if `T_d` contains a rational start `x`, then every neighbourhood of `x` contains
rational HIT starts (`mu < 1`) and rational `B_strict` starts (`mu > 1`).

*Proof.* A rational `x = (q, v)` maps to `(mu^2 q, v / mu)`, still rational
(`a_square_scale_keeps_rational_velocities`). By Lemma 1(ii) the scaled starts have
`mu = mu^2 d`, below `d` for `mu < 1` and above `d` for `mu > 1`; and they are global bounded
exactly when `x` is. Continuity in `mu` at 1 puts them in every neighbourhood. `QED`

**The "exact non-open certificate or HIT/launch alternative".** The task asks for the
alternative at every rational `T_d` start. Lemma 2 gives it: along the rational scaling ray
through a rational `T_d` start, the answers **below** and **above** `lam = 1` are decided by the
floor and are rational; the point `lam = 1` itself is decided only by a **non-open** test
(Corollary 1). So a rational start that is genuinely in `T_d` is not distinguishable from its
rational HIT and `B_strict` neighbours by any open computation: the certificate must be exact
(a closed identity), as in `c1-a4` section 6, or the verifier must return "undecided".

**Caveat, stated as it is.** Lemma 2 is **conditional**: it says *if* a rational `T_d` start
exists, then its rational neighbours are decided. Whether `T_d` contains a rational start is
**not decided** here (it is the same `Sigma`-like arithmetic-equality question as in P2;
`c1-a4` section 5). In `c1-a4`'s Example 1 the Lagrange family is `T_d` but its positions need
`sqrt(3)`, and the rational case is open there. So the rational-membership half of the task's
`T_d` request is **reduced**, not closed.

## 4. T_d inside a floored family: the isosceles exclusion (proved)

**Lemma 3.** Let `F` be a family of starts such that for every `x in F` the orbit is global,
collision-free, and `inf_t g(Phi_t x) >= g_F` for a constant `g_F > 0`. Then `T_d ∩ F = ∅`
whenever `d < g_F`.

*Proof.* `T_d` requires `inf_t g = d`. The floor gives `inf_t g >= g_F`. If `d < g_F` then
`d < g_F <= inf_t g`, contradicting `inf g = d`. `QED` (checked as an exact implication,
`t_d_inside_a_floored_family_needs_d_at_least_the_floor`).

**Application to the isosceles family.** In the isosceles family `(m, m, M)` with `E <= 0`,
`L != 0`, `c1-b6` section 3 gives the all-time floor: pair gap `>= 2 A/B`, third gap `>= A/B`,
so the least gap `>= A/B`, with

    A = L^2 / (4 m),   B = G m (m/2 + 2 M),   A/B = L^2 / (G m^2 (2 m + 8 M)).

The closed form and the `min(2A/B, A/B) = A/B` step are checked (`the_gap_floor_closed_form`).
By Lemma 3, `T_d ∩ iso = ∅` for every `d < L^2 / (G m^2 (2 m + 8 M))`. For rational `L, m, M, G`
this is an **exact rational comparison**. So the tangency boundary of the isosceles family can
occur only at the single value `d = A/B`; the generic hit distance `d < A/B` gives no `T_d` in
the family at all. This is the one place the two boundary families meet: `T_d` and `U` are both
subsets of the isosceles level set only when `d = A/B`, and `U ⊆ T_d` fails (`U` may hold
escape and chaotic starts, `T_d ∩ iso = ∅` for `d < A/B`). The two are **distinct** at every
`d != A/B`.

This uses `c1-b6`'s floor, which rests on the isosceles reduction J-iso and is **not** H.

## 5. T_d ∩ M1: reduced

`T_d` is bounded, so `sup_t S =: Smax < infinity`. Two cases for M1, which the task asks to
decide.

**(a) `Smax <= S1`.** The orbit has no excursion reaching `S1`, so it has no launches through
`S1`. Under `c1-a3`'s reading M1 is then **vacuous**, and `c1`'s margin conditions (i-a), (i-b)
are also vacuous. So this is not the M1 regime `c1` cares about, and `T_d ∩ M1` here means only
"vacuously in M1"; no margin is asked.

**(b) `Smax > S1`.** Then M1 for `x` is the statement that the nearest pair is the same on every
excursion with `R >= S1`. This is the binding case. What is proved here:

**Reduction 5.1.** `x in T_d` (with `Smax > S1`) has M1 **iff** there is a fixed pair `{i, j}`
and a sequence `t_n -> infinity` with `R(t_n) >= S1`, `g(t_n) -> d`, on which `{i, j}` is the
nearest pair. By `c1-a3` Theorem 3 (which needs `E < 0`, `g > d`, and NOHIT(d)), `x in T_d`
implies `omega(x)` is compact and meets `{g = d}`; the near-`d` times `t_n` accumulate on a state
with the pair gap equal to `d`. So M1 for `x in T_d` is equivalent to: the pair of those
accumulating near-`d` states is a single pair, and it is the nearest pair at the times `t_n`.

Nothing here shows `T_d ∩ M1 = ∅` or `!= ∅`. Both are open. `c1-a3` section 5 shows that an
open subset of `T_d` would force open families of orbits whose `omega`-limits touch `{g = d}`
from the safe side (grazing orbits), and finds no contradiction from volume preservation or
recurrence; `c1-a3` section 6 guesses such tori exist, unproved. So:

> **Open (T_d ∩ M1).** Does there exist a bounded global orbit with a single nearest pair on
> its excursions and `mu = d`? Note `c1-a4` Example 1 puts a whole elliptic Lagrange orbit in
> `T_d`, and within it the nearest pair is fixed (all gaps are equal, so "nearest" is a tie);
> but it is **not** in M1's sense if M1 needs a strict nearest pair at launches. Whether the
> Lagrange orbit (the only proved non-empty instance of `T_d`) lies in the M1 regime of section
> (b), with `S1 < Smax`, is not checked.

The task also asks to keep the floor-augmented margin **UM** distinct from the turn margin
(**UM'**). Section 7 does this.

## 6. Discharge of the two named inputs

Both inputs are used by `c1-a3` as black boxes; they are discharged here **by reference** to the
leaves that prove them, not re-derived.

* **`turn_sandwich_of_c2_m1_a1`.** Stated: at every far turn (`R' = 0`, `R'' <= 0`,
  `R >= 8 r`) with a fixed inner pair, `(275/686) B <= u R <= (345/343) B`,
  `B = G m_k (m_i + m_j)`. Proved in `c2-m1-a1` sections 2 to 4 (Jacobi split, tide bound T1,
  outer acceleration from the first derivative, the sandwich). It rests on three **textbook**
  `sorry`s (`symmetric_norm_is_sup_of_quadratic_form`, `taylor_second_order_remainder`,
  `mean_value_inequality_for_a_vector`), each with a hand proof there. Its constant `275/686` is
  `c2-m1-a1`'s (K6 had `2325/4802`; the proof needs only positivity). It is used at section 7
  below and in `c1-a3` Fact 2.2. **Discharged**: no separate `sorry` remains; the input is the
  named theorem there.
* **`far_body_facts_of_g9`.** Stated (for `R >= S1`, pair `{i,j}` within `2a`): (i)
  `R'' <= -K/(2R^2) < 0` with `K = G M`; (ii) the far-body spin per reduced mass is bounded and
  `R'' + K/R^2 <= C/R^3`; (ii-spin) a `d`-free spin bound. Proved in `r2-g9` sections 3 to 5,
  resting on two **textbook** `sorry`s (`a_connected_half_line_has_one_close_pair`,
  `the_jacobi_split_of_the_energy`). It is used to route `P` (a final outward leg) and to get
  `R' >= 0` eventually, hence the `(b) => not P` half of node R. **Discharged**: no separate
  `sorry` remains.

Neither input uses H. Both are used only through their statements; the proofs are in the cited
leaves and were read here.

## 7. UM and the turn margin are distinct (T_d separates them)

Keep the two margins apart, exactly as `c1-a3` sections 1 and 2 do. For `eps > 0`:

* **(a)** strict floor `g(t) >= d + eps` for all `t`;
* **(b)** no last outward leg (every launch is followed by a turn, node R);
* **(c)** turn margin `u >= eps` at every turn (node M).

`UM = (a) ∧ (b) ∧ (c)`; `UM' = (b) ∧ (c)`. Then (`c1-a3` Theorems 1, 2):

* For `x in T_d`: **(a) fails** (`inf g = d`, no strict floor); **(c) holds** with
  `eps = (275/686) B / Smax` by the turn sandwich (section 6), since `T_d ⊆ B`; **(b) holds**
  (no `P`). So **`T_d` satisfies UM' but not UM.**
* For `x` bounded with `inf g > d`: UM holds, by the same sandwich and `eps = min(inf g - d,
  (275/686) B / Smax)`.
* UM fails exactly on `O ∪ P ∪ T_d`; UM' fails exactly on `O ∪ P`.

So `T_d` is precisely the set that separates UM from UM'. A refutation of the **turn** margin
cannot use `T_d`; only the **floor-augmented** margin fails there. This is the task's
"keep UM distinct from the turn margin", made exact.

## 8. U, the isosceles undecided set: reduced

In the isosceles family `(m, m, M)`, `c1-b6` section 4 fixes `N'` (the part of the level set
over the interior Hill region), and defines `H`, `A`, `X`, `U`. For `E*(L) < E < 0` the set `H`
is empty on `N'`, so

    U = N' \ (A ∪ X),    A = certified-circle discs (open),   X = escape test set (open).

`A` is open (`c1-b6` section 4, J4), `X` is open (`c1-b6` section 4). So **`U` is closed**.

**Non-emptiness.** `U != ∅` for `E*(L) < E < 0` (`c1-b6` section 5): `X` is a non-empty proper
open subset of the connected `N'`, so `∂X ∩ N'` is non-empty and lies in `U`. That proof is a
hand topological argument (its joins are `c1-b6`'s J3), not re-audited here.

**8a. Interior of U.** Since `A ∪ X` is open, `int U = N' \ cl(A ∪ X)` exactly. Hence

> **`int U != ∅`** iff `A ∪ X` is **not dense** in `N'`.

This is exact and proved here (it is the identity `int(N' \ W) = N' \ cl(W)` for `W = A ∪ X`
open). But whether `A ∪ X` is dense in `N'` is **not decided**: `X` is the escape set, `A` the
union of certified discs, and their closed union is expected to miss the chaotic sea outside the
last certified circle (`c1-b6` section 7), which would make `int U != ∅`; nothing here proves
the non-density. The task's "decide whether `U` has interior" is therefore **reduced** to the
density of the escape-and-circle union in the isosceles level set. The support for non-density
(and for non-empty interior) is the **quoted, unread** picture of `c1-b6` J5/Alekseev-Moeckel;
nothing rests on it.

**8b. Radius bound or unbounded witness on U.** The task asks for one of the two. The honest
answer:

* An **independent radius bound on all of `U` is false** if `U` contains any type-`O`
  (oscillatory) start: those are unbounded by definition and lie in `U` (`c1-b6` section 7).
  The existence of such starts is **quoted (J5, unread)**, so this is not a proof.
* An **exact rational unbounded witness in `U`** is **not produced** here, and the family makes
  it delicate. `c1-b6` section 7 lists "zero-speed escape (type P)" as in `U` "for certain",
  because the test `X` needs `e = zeta'^2/2 - kappa/zeta > 0`. But `e` is **non-decreasing**
  while `zeta' >= 0`: `e' = zeta' kappa (g^3 - zeta^3)/(zeta^2 g^3)` and
  `g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2)/(g + zeta) >= 0` (checked,
  `the_escape_energy_is_non_decreasing`). So any orbit that escapes the family does so with `e`
  increasing to a limit `>= 0`; the two sub-cases are `e -> 0+` (parabolic, the test `X` holds at
  every late time, so the orbit is **in X**, not in `U`) and `e -> e_inf > 0` (hyperbolic, also
  in `X`). This suggests that, in the isosceles family with `L != 0`, the escape set `X` may
  cover **every** escaping start, so `U` may contain **no** escaping orbit — and then `U` would
  be bounded unless it contains oscillatory starts. Whether `X` covers every escaping start is
  **not decided** here (it needs global existence and a comparison argument, J-iso). This is a
  **correction** to `c1-b6` section 7's parenthetical that a zero-speed escape is "in `U` for
  certain": by the monotonicity above, a zero-speed escape has the test pass eventually and is in
  `X`.

> **Open (U).** (i) Is `A ∪ X` dense in `N'`? (ii) Does `U` contain a rational start? (iii)
> Does `U` contain an unbounded orbit, and is it exactly the set of non-escaping, non-H,
> non-circle starts? All three are open. (ii) is a Diophantine condition on the escape boundary
> `∂X` (expected a hypersurface, `c1-b6` section 5) that a rational point may or may not meet.

**8c. Rational start in `U`.** Not decided. What is true and exact: the family has rational
starts (a rational axis and a rational point of the circle, e.g. `(cos, sin) = (3/5, 4/5)`,
checked), and `c1-b6`'s `N'` is defined algebraically; but whether any rational start avoids
both the open escape set `X` and every certified disc is the open question 8b(ii). No rational
point of `U` is exhibited.

## 9. Routing, and the H interface (stated, not used)

Where an outside-H result would need H, the interface is: `c1-b6` section 6 and `c2-m1-c2`
section 6 (the cone argument) place the **whole isosceles family in the polar band `Z_delta`**,
so the classification of `U` is a two-degree-of-freedom section-map question in H's domain. This
note does **not** invoke H; section 8 stops at the density question and marks it open. `T_d`
lives in the full three-body space and is outside H. No H leaf is imported, and no H result is
assumed.

For node R and M0:

* **R** ("no last outward leg with no return"): the exclusion of a last leg beyond `S1` is the
  `(b) => not P` half, supplied by the far-body facts (section 6) — a launch with no turn forces
  `R -> infinity`, i.e. `P`. What is **not** supplied here is that a given launch's orbit is
  bounded; that is the same as `B`, and `T_d ⊆ B` is exactly the bounded-with-floor boundary of
  it. A global radius bound is `m0-confinement-bound`'s (`diameter < S1 + 2P/(-E)`); its use
  needs M0's `R <= S1` from `t0` on, which this note does **not** establish.
* **M0** ("no more distant excursions"): untouched beyond the radius bound above. No timeout and
  no silence from an event search is used as proof anywhere here.

## 10. Checks, sorries, joins

`uv run totum three_bodies/leaves/b4-r-return-boundary-families.totum.py` prints

    the boundary family algebra checks ok (no named sorry here; Kepler rests on J1 and J4)
    ... : not finished (28 theorems; resting 13 on the trig circle, 2 on sorry, 15 on assumptions)

`uv run totum --sorries ...` (totum 0.6.0, 2026-12-18) lists exactly two, both of
`b4-f-foundations-validated-tracking` and open under F1:

1. `picard_lindelof_local_existence_and_uniqueness` (J1 there), which
   `the_flow_scales_with_the_start` calls for uniqueness (J-scale), and
   `kepler_orbits_exist_and_are_periodic_for_each_eccentricity` for the motion of the anomaly
   (J-kepler).
2. `mean_value_theorem_for_a_C1_crossing` (J4 there), which the Kepler step calls to make the
   rate of the anomaly Lipschitz (J-kepler).

The program has no named `sorry` of its own. Check time 4.9 s before 2026-12-18, about 25 s
after (the Kepler section: the slope bound takes about 14 s).

The program checks, on exact fractions: the force homogeneity of degree -2; the least-gap scaling
and its strict monotonicity along a ray; `lam = mu^2` rationality; the isosceles reduction
constants; the pair threshold `E*` as a perfect-square minimum; the floor closed form
`A/B = L^2/(G m^2(2m+8M))`; the `T_d`-versus-floor implication (Lemma 3); the escape-energy sign
identity; a rational point of the unit circle; and the Lagrange triangle force identity. With
unknowns and totum's exact waves at a symbolic angle (the trig circle), for every case: the
scaling law's pulls and rates (J-scale), and the Kepler ellipse of section 12.

**Strict closure.** `strict_closed` is **false**. J-kepler rests on J1 and J4 of
validated-tracking (named `sorry`s there) and its reading (section 12); J-scale rests on
J1 of validated-tracking (a named `sorry` there) and its reading; J-iso, J-sand, J-far and J-mo
are joins made by reading; Lemma 2 is conditional on the
existence of a rational `T_d` start; and `T_d ∩ M1`, `int U`, and rational membership of `U` are
open reductions, not closures. No node is closed.

## 11. What moved, in one line

`T_d` is classified: empty interior, no open certificate, a rational HIT/`B_strict` alternative
along every rational scaling ray, and empty inside the isosceles family for every
`d < L^2/(G m^2(2m+8M))`; UM and UM' differ exactly on `T_d`. The isosceles `U` is a closed set,
non-empty, with `int U != ∅` **iff** the escape-and-circle union is not dense — both properties
reduced, not decided; the same for `T_d ∩ M1` and for rational membership in either family.

## 12. J-kepler: the Kepler ellipse by its eccentric anomaly (2026-12-18)

**Claim** (`kepler_orbits_exist_and_are_periodic_for_each_eccentricity`). For `mu > 0`, `A > 0`
and `0 <= e < 1` the planar Kepler problem `q'' = -mu q / |q|^3` has a motion, for all `t >= 0`,
that runs on the ellipse with half long axis `A` and eccentricity `e` about the centre, has a
period `T = 2 pi / n` with `n = sqrt(mu / A^3)`, has pericentre `A (1 - e)` and apocentre
`A (1 + e)`, and passes every phase.

**Checked, for every case** (unknowns, and totum's exact waves at a symbolic angle `E`). Put
`b = sqrt(1 - e^2)`, `f(E) = n / (1 - e cos E)`, `q(E) = (A (cos E - e), A b sin E)` and
`v(E) = (-A n sin E, A b n cos E) / (1 - e cos E)`.

1. `each_pull_and_half_axis_give_a_mean_motion`: `n > 0` and `n^2 A^3 = mu`.
2. `the_ellipse_point_moves_by_newtons_pull`: along `E' = f(E)`, `q` changes at `v` and `v` at
   `-mu q / r^3`, `r = A (1 - e cos E)`.
3. `the_ellipse_point_is_at_the_distance_r`: `r^2 = |q|^2`, `A (1 - e) <= r <= A (1 + e)`,
   `A (1 - e) > 0`, `b > 0`, and `q` is on the ellipse `((x + A e)/A)^2 + (y/(A b))^2 = 1`.
4. `the_anomaly_rate_lies_between_two_rates`: `n / (1 + e) <= f <= n / (1 - e)`.
5. `the_anomaly_rate_has_a_bounded_slope` (with the two sine bounds): `f' = -n e sin E /
   (1 - e cos E)^2` and `|f'| <= n e / (1 - e)^2`.
6. `keplers_equation_is_kept` (`lasts`): from `E = t = 0`, `E - e sin E = n t` at every later
   time, so `|E - n t| <= 1`.
7. `each_phase_is_reached` (`hits`) and `each_phase_is_passed_at_its_kepler_time` (`joined`, from
   `E = t = 0` with `sin E = 0`, `cos E = 1`): for every `phi > 0` there is a moment with `E = phi`
   and `n t = phi - e sin phi`.
8. `the_waves_at_zero_a_half_turn_and_a_turn`, `the_ellipse_point_is_back_after_a_whole_turn`,
   `the_ends_of_the_long_axis`: `sin 0 = 0`, `cos 0 = 1`, `sin pi = 0`, `cos pi = -1`,
   `sin 2 pi = 0`; `f`, `q`, `v` are the same at `E + 2 pi`, and `E - e sin E` is `2 pi` more;
   `r = A (1 - e)` at `E = 0`, `r = A (1 + e)` at `E = pi`.

**Read (the join; nothing else is used).**

* *The anomaly moves for ever.* `f` is C^1 (its slope in 5 is a quotient of waves whose bottom
  is above 0). By 5 and J4 (the mean value theorem, a named `sorry` of validated-tracking),
  `|f(a) - f(c)| <= (n e / (1 - e)^2) |a - c|`: `f` is Lipschitz on the line. By J1 (Picard-Lindelof, a named `sorry` there) `E' = f(E)` has one maximal motion from
  `E = 0`. By 6 it stays in `[-1, n T' + 1]` up to any time `T'`, a compact set, so by J1's
  second clause it lasts past every `T'`.
* *It is a Kepler motion.* What `change` gives along `E' = f` is the time derivative along that
  motion (the chain rule). So by 2 and 3, `q(E(t))` has the velocity `v(E(t))` and the pull
  `-mu q / |q|^3`, with `|q| = r >= A (1 - e) > 0`: no collision, and it runs on the ellipse.
* *Every phase.* By 7 (whose start `sin E = 0`, `cos E = 1` at `E = 0` is 8) the motion is at the
  phase `phi` at `t = (phi - e sin phi) / n`, for every `phi > 0`, and at `0` at `t = 0`: each
  phase of a turn is passed.
* *The period.* At `phi = 2 pi` (`pi > 0`: totum's exact `pi` has no value of its own, so this is
  read), 7 and 8 give `E(T) = 2 pi` at `T = 2 pi / n`. `E(t + T) - 2 pi` solves `E' = f(E)` (a
  shift in time keeps a solution of a field that has no time in it, and `f` has the period
  `2 pi` by 8), and it is `0` at `t = 0`. By J1's uniqueness `E(t + T) = E(t) + 2 pi` for every
  `t >= 0`, so by 8 `q` and `v` are back after each `T`.
* *Pericentre and apocentre.* By 3, `r` lies in `[A (1 - e), A (1 + e)]`; by 8 it is `A (1 - e)`
  at `t = 0` and `A (1 + e)` at the phase `pi`, passed at `t = pi / n` (7 and 8).

The motion is the one of the repo's uses (forward in time: `T_d` and the Lagrange family of
`c1-a4`). Nothing here is a float run.
