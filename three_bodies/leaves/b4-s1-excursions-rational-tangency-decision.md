# b4-s1-excursions-rational-tangency-decision: the exact, non-open tangency decision

Group s1-excursions, residual `s1-excursions-r14` (inventory line "exact J = 0 equality").
Node S1. Kind: new-math (exact strata) plus a reduction.

Program: `b4-s1-excursions-rational-tangency-decision.chem.py`
(run `uv run chemlean FILE` and `--sorries`).

**Status: reduced.** The tangency decision is **proved on every exact flow-invariant algebraic
stratum** (Part 1): there the minimum of the tangency function is an explicit algebraic
function of the invariants, so `min_t J = 0` reduces to finitely many exact algebraic signs plus
one closed equality, and the resulting test is sound, complete and non-open. **Off the strata**
(Part 2) the orbit-level decision `mu(x) = d` is shown to be **equivalent** to two named open
problems — a computable future floor (exactly node S / c1) and a computable separation (the
arithmetic content) — and neither is decided here. This is an explicit reduction to those
problems, not an openness appeal. It is **not** a closure of S1.

## 0. What the lemma asks, and the two readings of "min_t J = 0"

The task fixes a gap function on a launched pair. Two objects wear the name `J`:

- **Osculating (launch) tangency.** At a launch the pair has exact osculating energy `eps`,
  spin squared `S = |s|^2`, mass `m`, and the hit distance `d`. Define
  `J = S - 2 m d - 2 eps d^2`. This is the launch margin of the parent assembly
  (`b4-s1-excursions-parent-assembly`, `J = (kappa/a)(p-d)(Q-d)`) in the periapse form. Then
  `J = 0` is "the pair periapse grazes `d`".
- **Orbit (infimum) tangency.** For a start `x`, let `g(t)` be the least of the three gaps and
  `mu(x) = inf_{t >= 0} g(t)`. Then `T_d = {x : global, bounded, mu(x) = d}` (the reading of
  `b4-s1-excursions-failure-set` section 3). `min_t J = 0` over the actual orbit is `mu = d`.

The two readings coincide at the grazing event: the osculating `J` is the on-orbit margin whose
zero is the periapse grazing, and the orbit-level `mu = d` is the same tangency held for all
time. The osculating `J` is a single algebraic condition on rational launch data (Part 1); the
orbit-level `mu` is an infimum over infinite time (Part 2). The lemma is run at both levels.

## 1. Sources, and what was read

| Source | Read? | Used for |
| --- | --- | --- |
| `c1-a4-tangency-class-has-no-open-certificate.md` sections 5, 6 | **read** | the scaling law `mu(s_lam x) = lam mu(x)`; non-emptiness of `T_d`; the rational-point open question |
| `CORE-c3-p2.md` (sections 81 to 98, the judge note) | **read in full** | the computable-separation paradigm; "`Z_sec` decidable iff a computable `phi` exists" |
| `c3-p2-s2-l1-decidable-iff-computable-separation.md` | **read** | the exact equivalence in the graph case (`Delta` computable); transplanted here to the infimum case |
| `b4-s1-excursions-analytic-equality-manifolds.chem.py` | **read** | the osculating tangency identity `J = -2 Q(d)` and the exact separation off the set; used, not duplicated |
| `b4-s1-excursions-tangency-open-barrier.md` (r27) | **read** | the no-open-certificate barrier; `int T_d = empty` |
| `b4-s1-excursions-failure-set.md` (r28) | **read** | `T_d = {bounded global, mu = d}`; the failure table |
| `b4-s1-excursions-isosceles-flow.md` section 6 | **read** | the Hill quadratic `q(r) = E r^2 + A r - B` and its root `r_- = 2B/(A+D)` |
| `LEAF_B.md`, `B-NONH-AUDIT.md` section 3 | **read** | the tree, the residual index (`r10`-`r14`) |
| chemlean `docs/specs/language.md` | **read** | the language |
| van der Hoeven, McGehee, Pila-Wilkie, GMPS | **not read** | named for orientation only; nothing rests on them |

Nothing here rests on a source that was only quoted. No float run is used.

## 2. Part 1. The decision on an exact flow-invariant algebraic stratum (PROVED)

An **exact flow-invariant algebraic stratum** is a set given by fixed values of conserved
quantities, on which the orbit is an algebraic curve and the least pair separation is an
explicit algebraic function of those values. The model stratum is the isosceles family
(`m_1 = m_2`, `b4-s1-excursions-isosceles-flow` sections 4, 6).

**Setting.** In the isosceles reduction let `E` be the total energy, `ell` the pair spin,
`A = G m (m/2 + 2 m_3) > 0`, `B = m ell^2 > 0`. The pair separation `rho` obeys the Hill
quadratic `q(rho) = E rho^2 + A rho - B >= 0`, whose smaller positive root is
`r_- = 2B/(A + D)` with `D = sqrt(A^2 + 4 E B)`.

**Theorem 1 (stratum decision).** On the stratum `{A, B, E}` the least pair separation over the
orbit is `r_-`, and for a chosen gap coordinate `g > 0` the tangency `r_- = g` holds iff the
single polynomial `R := 4 B (B - g A - g^2 E)` satisfies `R = 0` together with the branch
condition `2B - g A > 0`. This is one exact algebraic equality; its two strict sides (`R < 0`,
`R > 0`) are the two open sides. The test is therefore **sound, complete and non-open**.

*Proof (the program checks the algebra, steps 0 to 3 of section II).*

1. `D^2 = A^2 + 4 E B` gives the square identity
   `(2B - gA)^2 - g^2 D^2 = 4 B (B - gA - g^2 E)` (`the_stratum_sign_is_the_square_difference_...`).
   So `R = 0` and `(2B - gA)^2 = g^2 D^2` are the same condition.
2. `R = 0` is `B - gA - g^2 E = 0`, i.e. `B = g(A + gE)`; substituting into `D^2` gives
   `D^2 = (A + 2 gE)^2`, hence `(2B - gA)^2 = g^2 D^2` (`R_zero_squares_the_cleared_condition`).
3. `2B - gA > 0`, `g > 0`, `D > 0` make both sides of `(2B - gA)^2 = g^2 D^2` positive square
   roots of the same number, so `2B - gA = g D` (`the_squared_condition_with_the_positive_branch_...`).
4. `2B - gA = gD` is `2B = g(A + D)`, i.e. `r_- = 2B/(A + D) = g`
   (`the_cleared_condition_gives_the_stratum_tangency`). QED.

**Non-openness, and the boundary case.** The equality `R = 0` is included and decidable exactly
(rational/algebraic equality); it is not an open condition. An exact rational instance
(`an_exact_rational_tangency_instance_and_both_sides`): `A = 1, B = 2, E = 1, g = 1` gives
`R = 0`, `2B - gA = 3 > 0`, so `r_- = g = 1`: TANGENCY. Moving `g` to `4/5` gives `R = 8*(14/25) > 0`
(floor above the gap: no tangency); moving `g` to `6/5` gives `R = 8*(-11/25) < 0` (floor below the
gap: crossed `d`). The two neighbours of the tangency lie on the two open sides, so no open test
decides it (consistent with r27's barrier).

**The osculating level is the same shape.** At a rational launch the tangency is `J = 0` with
`J = S - 2 m d - 2 eps d^2 = -2 Q(d)`, `Q(r) = eps r^2 + m r - S/2`
(`the_launch_tangency_function_is_minus_twice_the_turning_quadratic`). `J` is an exact rational
(or algebraic) number built from the launch data, so `J = 0` is a finite exact algebraic
equality; off it, `(d - r_-) = -J/(2 eps (d - r_+))` is a nonzero computable rational
(`the_osculating_separation_is_exact`, after `b4-s1-excursions-analytic-equality-manifolds`
section III). Thus **`min_t J = 0` on exact rational launches is decidable on any stratum**, by
finitely many algebraic signs and one closed equality. This is the "finite certificate" the task
asks for on strata; it is non-open.

**Scope.** The stratum test is complete for the osculating periapse grazing. It is **not** by
itself the orbit-level `T_d`: the osculating elements drift, so a single launch's `J = 0` is not
sufficient for `mu = d` over all time, and the orbit can graze `d` at a re-entry. That gap is
Part 2.

## 3. Part 2. Off the strata: the orbit-level decision and its exact reduction (REDUCED)

Fix rational `d > 0` and the set `X_Q` of exact rational starts. For `x in X_Q` write
`mu(x) = inf_{t >= 0} g(t)`; `HIT = {mu < d}`; `B_strict = {global bounded, mu > d}`;
`T_d = {global bounded, mu = d}`.

**Fact A (HIT is c.e.; `mu` is right-c.e.).** `Phi_t` is computable on compact time intervals by
a validated integrator (join J-int, the tree's `a7`/`J3`), and `g(Phi_t x) < d` is open in `t`,
so `{(x, t) : g(Phi_t x) < d}` is c.e. Hence `HIT` is c.e. Equivalently, each finite minimum
`U_n(x) = min_{t in sample_n} g(t)` is a computable **upper** bound with `U_n ↓ mu(x)`: `mu` is
upper semicomputable. This is the program's `the_hitting_side_is_certified_by_a_finite_minimum`.

**Fact B (NOHIT is co-c.e.).** `NOHIT = {mu >= d}` is the complement of `HIT`.

**Fact C (arithmetic complexity).** `mu >= d` is the `Pi^0_1` sentence `for all t, g(t) >= d`;
`mu <= d` is the `Pi^0_2` sentence `for all n there is t with g(t) < d + 1/n`. So `T_d` is
`Pi^0_2` (intersected with the global-bounded condition). `T_d` has empty interior (r27), so no
open test decides it.

**Step A' (the missing ingredient).** The graph case (`c3-p2-s2-l1`) proved "decidable iff a
computable separation exists" **given** that `Delta` is a computable real. The analogue here is:

> **Step A'.** `mu` has a computable **two-sided** approximation on `X_Q`: computable
> `L_n(x) <= mu(x) <= U_n(x)` with `U_n(x) - L_n(x) <= 2^{-n}`.

The upper side is Fact A. The lower side — a computable `L_n(x) <= mu(x)` — is a **future floor**:
a finite certificate that the whole future stays at or above `L_n`. This is exactly node S / the
c1 margin problem (`LEAF_B.md` c1; `b4-s1-excursions-failure-set` F1: a strict floor `> d`
exists off `O ∪ P ∪ T_d`). It is the program's `the_floor_side_needs_a_lower_bound`, and its
non-certifiability by finite time is the reason the equality is not open.

**Theorem 2 (decision equivalence, proved).** Assume Step A'. Then
`T_d ∩ X_Q` is decidable **iff** there is a computable separation `phi : X_Q -> Q_{>0}` with
`mu(x) != d => |mu(x) - d| >= phi(x)`.

*Proof.* (<=) On input `x`: compute `phi(x)` (`phi` computable). Pick `n` with `2^{-n} < phi(x)/4`.
Compute `L_n, U_n` (Step A'), so `U_n - L_n <= 2^{-n} < phi(x)/2`. Answer HIT if `U_n < d`, answer
B_strict if `L_n > d`, else answer TANGENCY. Correctness: `mu <= U_n` gives `U_n < d => mu < d`; and
`L_n <= d <= U_n` with `U_n - L_n < phi(x)` rules out both strict sides — if `mu > d` then
`phi(x) <= mu - d <= U_n - L_n < phi(x)`, contradiction; if `mu < d` then
`phi(x) <= d - mu <= U_n - L_n < phi(x)`, contradiction — so `mu = d`
(`the_bracket_decision_rules_out_a_strict_hit`, `..._a_strict_floor`,
`the_bracket_decision_is_a_tangency_certificate`). The machine halts on every input.
(=>) Run the decider `M`; then for `x` with `M = "not in T_d"` search the first `n` with
`|A_n(x)| > 2^{-n}`, `A_n` the midpoint of `[L_n, U_n]`, and set `phi(x) = |A_n(x)| - 2^{-n} > 0`;
the search halts and `phi(x) <= |mu(x) - d|` (the `c3-p2-s2-l1` Step C argument, unchanged). QED.

**Corollary (the explicit reduction).** `T_d ∩ X_Q` is decidable **iff** (Step A': computable
future floor) **and** (a computable separation). Step A' is the c1 floor problem; the separation
is an arithmetic statement about the Newtonian flow. So **no sound-and-complete decision method
exists unless the c1 future-floor problem is solved** — an explicit reduction to a named open
problem, not an appeal to non-openness.

**The separation cannot be uniform (J-flow).** By the scaling law `mu(s_lam x) = lam mu(x)`
(c1-a4 section 2), a rational start with `mu = d` scalings to rational starts with `mu = lam d`,
at distance `(1 - lam) d` from `d`. For every rational `eps in (0, d)`, `lam = 1 - eps/d` is
rational with `(1 - lam) d = eps` exactly
(`scaling_multiplies_the_infimum`, `no_uniform_positive_separation_near_tangency`). So any valid
`phi` must tend to `0` on approach to `T_d`: no uniform, modulus-continuous separation exists.
The separation, if it exists, is pointwise and vanishes at the tangency set — the same shape as
`Sigma` in c3-p2.

**Finite `B_k` expansions cannot be the equality certificate.** A finite-order expansion gives
`mu` only inside an open interval `(T_n - err, T_n + err)`, `err > 0`. If `d` lies in its
interior, both `mu < d` and `mu > d` are consistent with the enclosure
(`a_finite_expansion_leaves_the_equality_open`): the two endpoints are the strict sides and the
equality is not in the open set. So `B_k` can semidecide the strict sides but never certify
`mu = d`. This matches r27's barrier.

## 4. Joins made by reading (no program checks them)

1. **J-flow (named sorry).** The scaling law `mu(s_lam x) = lam mu(x)` (c1-a4 section 2;
   `b4-s1-excursions-tangency-open-barrier` section 3). Chain rule plus homogeneity degree `-2`.
2. **J-iso (named sorry).** The `m_1 = m_2` isosceles Routhian reduction and the lift back to a
   global three-body solution; the Hill quadratic and its root (`b4-s1-excursions-isosceles-flow`
   sections 4, 6, 7). Textbook/hand.
3. **J-def (named sorry).** `mu(x) = inf_{t>=0} g(Phi_t x)` is the definition of `T_d`
   (`b4-s1-excursions-failure-set` section 3); no finite sampling attains it in general.
4. **J-int (c.e. of the hit; not a sorry, listed).** The flow is computable on compact time
   intervals with validated enclosures (tree `a7`/`J3`), so `{(x, t) : g(Phi_t x) < d}` is c.e.
   This is the standing assumption of the P2 open searches, used by Fact A.
5. **J-sep (read).** The osculating separation `Q(d) = eps (d - r_-)(d - r_+)` is scalar algebra;
   its reading as a launch-level separation is `b4-s1-excursions-analytic-equality-manifolds`
   section III. Restated, not re-derived.
6. **J-comp.** The arithmetical-hierarchy positions (Fact C) are standard; the reading "the
   `for all t` in `mu >= d` is `Pi^0_1`" is a join.

## 5. What is shown, and what is not

* **Shown.** Part 1: the stratum decision (Theorem 1), the exact osculating tangency `J = -2 Q(d)`,
  the exact separation off the set, the rational boundary instance, and non-openness — all in
  symbols for the isosceles family, on the exact invariants. Part 2: HIT c.e. and `mu` right-c.e.
  (Fact A); the decision equivalence (Theorem 2) and the reduction corollary; the non-uniformity
  of the separation by scaling; the open-truncation fact for `B_k`.
* **Not shown.** Step A' (the computable future floor) is **not** proved here — it is the c1
  margin problem. Whether a valid computable separation `phi` exists is **not** decided — it is the
  arithmetic content, the analogue of the c3-p2 generic case. Neither is the rational point
  question: whether `T_d ∩ X_Q` is empty is open (c1-a4 section 5; r27 section 6).
* **Not made lax.** No theorem is weakened. The two readings of `J` are kept distinct and the
  osculating test is stated as complete only at the osculating level. The reduction is reported as
  a reduction, not as a closure. The conditional impossibility is stated conditionally.
* **Float runs.** None. Every number in the program is a `Fraction`.

## 6. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-rational-tangency-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-rational-tangency-decision.chem.py
```

Reports `19 theorems; resting 3 on sorry, 12 on assumptions`. `--sorries` lists exactly
`the_flow_scaling_law` (J-flow), `the_isosceles_reduction_and_lift` (J-iso), and
`mu_is_the_infimum_of_the_gap_over_infinite_time` (J-def) — all textbook/hand, none carrying the
stratum or equivalence results (those rest only on the stated `given` hypotheses).
`general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged.
