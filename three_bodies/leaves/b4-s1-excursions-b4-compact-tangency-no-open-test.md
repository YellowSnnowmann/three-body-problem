# b4-s1-excursions-b4-compact-tangency-no-open-test: the tangency class admits no open test

Group `s1-excursions`, residual **s1-excursions-r27** (inventory line "T_d no open certificate"),
in its `b4-` form under **Strategy B (compactness and exact rational instances)**. Node S1, the c1
failure set. Kind: impossibility.

Program: `b4-s1-excursions-b4-compact-tangency-no-open-test.chem.py`
(run `uv run chemlean FILE` and `uv run chemlean --sorries FILE`).

**Status: proved-conditional.** The barrier (`the_tangency_class_admits_no_open_test`) **rests on no
`sorry`.** This is a different, strictly sharper reduction than the earlier leaves
(`c1-a4`, `b4-s1-excursions-tangency-open-barrier`), which put the whole barrier on "J-flow = the
existence AND uniqueness of the collision-free Newton flow". Here the barrier needs **neither**:

- it works at the level of the **solution set** `S(x)` (all maximal collision-free solutions from
  `x`), where rescaling `s_lam` is a **bijection** `S(x) -> S(s_lam x)` whose preservation is pure
  algebra (chain rule plus the degree-`-2` homogeneity of the force), so `mu(s_lam x) = lam mu(x)`
  needs neither an existence nor a uniqueness theorem;
- the **existence** of a solution from `x` is exactly the content of the hypothesis `x in T_d`
  (the original definition already said "the orbit exists for all `t >= 0`"); it is *not* taken as a
  separate axiom, and the explicit example supplies its own solution;
- **uniqueness** is used nowhere in the barrier. It survives only to certify the explicit example
  (the rigid Lagrange triangle): with uniqueness that rotation *is* the maximal solution, so the
  example meets the universal clause of the definition. That single `sorry` is J-unique.

Strict closure is still **not** reached, and the precise obstruction is named: two hand steps no
program checks — the calculus chain rule (J-chain) and the elementary limit / open-set step (J-top).
Neither is an ODE existence or uniqueness fact. `T_d` is non-empty (J-unique + the rigid triangle);
rational points of `T_d` are **not** decided here (residual r14, handed to the exact-decision leaves).

## 0. What changed, and why it is a different reduction

The earlier two leaves (and the downstream `b4-cert-tangency-decision`) prove the same r27 statement
but route it through **J-flow**: the single curve `y(t) = lam q(lam^(-3/2) t)` is exhibited as a
solution, and *uniqueness* of the ODE from a start is invoked to identify it with "the flow" of
`s_lam x`, so that the one orbit's infimum `mu(s_lam x)` equals `lam mu(x)`. That reduction makes an
existence-and-uniqueness theorem a hypothesis of the barrier.

This leaf removes that hypothesis from the barrier by two moves, neither of which weakens the claim:

1. **Set-level `mu`.** Define `mu` over the whole solution set, not over one curve (section 2). The
   rescaling acts on curves and is a bijection of solution sets by algebra, so `mu` is homogeneous
   `mu(s_lam x) = lam mu(x)` with no curve-uniqueness. The old step "immediate from Lemma S and
   J-flow" (`b4-s1-excursions-tangency-open-barrier`, section 3) becomes "immediate from Lemma S and
   the set bijection".
2. **Existence is the hypothesis.** `x in T_d` already asserts that a solution from `x` exists.
   Reading it as "`S(x)` is non-empty, and every maximal solution is global, bounded with least gap
   `>= d`, infimum `d`" makes the source of existence explicit; it is the same assumption the earlier
   leaves used, not a new one.

The remaining gap is therefore *only* the analytically irreducible pair J-chain and J-top; the ODE
existence-and-uniqueness theorem has left the critical path. The `sorry` count of the barrier goes
from 1 to 0.

## 1. Sources, and what was read

| Source | Read? | Used for |
| --- | --- | --- |
| `c1-a4-tangency-class-has-no-open-certificate.md`, its `.chem.py` | **read in full** | the statement, the scaling proof, the two conventions |
| `b4-s1-excursions-tangency-open-barrier.md`, its `.chem.py` | **read in full** | the same r27 result; this file agrees and removes its J-flow gap from the barrier |
| `b4-s1-excursions-b4-cert-tangency-decision.md` | **read in full** | the downstream consumer (r14); it still names J-flow, which this leaf shows is unnecessary |
| `b4-s1-excursions-failure-set.md` (sibling, r28) | **read** | the reading of `T_d`; `x in T_d` iff `omega(x)` compact meeting `{gap = d}` |
| `CORE-c1-drift.md`, section 2 row a4 and section 4 remark 4 | **read** | the judge's verdict on a4 ("proved-conditional, sound-with-fixes; unconditional in spirit, and the cleanest result of the round"); it notes the elliptic Lagrange example is not in M1 |
| `B-NONH-AUDIT.md`, section on r25-r28 (line 118) | **read** | the residual id `s1-excursions-r27` ("T_d no open certificate") |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md` | **read** | the tree and the status words |
| chemlean `docs/specs/language.md` | **read** | the language and `sorry` |
| Chenciner-Montgomery (figure eight, Annals 2000) | **quoted from memory, not read** | nothing rests on it |
| any ODE / Kepler text | **not read** | J-unique used by name |

Nothing rests on a source that was only quoted. The figure-eight remark carries no weight; the only
named textbook fact (J-unique) is used by name and marked `sorry`.

## 2. Setting and the solution-set reading

Fixed: masses `m_1, m_2, m_3 > 0`, gravity `G > 0`, hit distance `d > 0`. A **start** is
`x = (q, v)` with all three gaps `|q_i - q_j| > 0`. Let `S(x)` be the set of **maximal
collision-free solutions** of Newton's equations from `x` (each defined on a maximal interval
`[0, T)`, `T <= infinity`); `S(x)` may be empty, and no existence theorem is assumed to define it.
For `z in S(x)` let `g(z)` be the least of the three gaps over `z`'s interval (in `[0, infinity]`),
and set

    mu(x) = inf { g(z) : z in S(x) }        (inf over the empty set is +infinity).

- **HIT(x):** some `z in S(x)` has a gap below `d` at some finite time. (Equivalently `mu(x) < d`.)
- **B_strict(x):** `S(x)` is non-empty and **every** `z in S(x)` is global (interval `[0, inf)`),
  bounded, with all gaps `> d`.
- **T_d(x):** `S(x)` is non-empty and every `z in S(x)` is global, bounded, with all gaps `>= d`,
  and `mu(x) = d`.

When the field has a unique solution from each start (true: it is `C^infinity` off collision, hence
locally Lipschitz), `S(x)` is the single orbit and these are literally the earlier definitions;
`HIT`, `B_strict`, `T_d` are then the same sets. The barrier below never uses that uniqueness, so it
holds under the verifiable reading above, which is the weaker and more honest hypothesis. The two
definitions of no-hit (`HIT` existential, `B_strict` universal) are disjoint: `B_strict` forces every
gap above `d`, so no solution dips below.

A **certificate** is a test `C` on starts; it is **open** if `{x : C(x)}` is open in the start space,
and **sound for** a set `S` if `C(x)` implies `x in S`.

## 3. The scaling law, from the solution side (Lemma S)

For `lam > 0` define `s_lam(q, v) = (lam q, lam^(-1/2) v)` on starts, and on a curve `z` define

    (sigma_lam z)(t) = lam · z(lam^(-3/2) t).

**Lemma S.** If `z` solves Newton without collision on `[0, T]`, then `sigma_lam z` solves Newton
without collision on `[0, lam^(3/2) T]`, and `start(sigma_lam z) = s_lam(start z)`. Moreover `z` is
maximal iff `sigma_lam z` is, so `sigma_lam : S(x) -> S(s_lam x)` is a bijection (inverse
`sigma_(1/lam)`), and the least gap obeys `g(sigma_lam z) = lam · g(z)`.

*Proof.* Write `tau = lam^(-3/2) t`. Then `(sigma_lam z)'(t) = lam · lam^(-3/2) z'(tau) =
lam^(-1/2) z'(tau)` and `(sigma_lam z)''(t) = lam^(-1/2) lam^(-3/2) z''(tau) = lam^(-2) z''(tau)`.
By the equations `z_i''(tau)` is `sum_j G m_j (z_j - z_i)/|z_j - z_i|^3` at `z(tau)`, a function of
the positions alone and homogeneous of degree `-2`, so `sum_j G m_j ((sigma z)_j - (sigma z)_i)/
|(sigma z)_j - (sigma z)_i|^3 = lam^(-2) z_i''(tau) = (sigma_lam z)_i''(t)`: it solves Newton. Every
gap scales by `lam > 0`, so no collision. `start(sigma_lam z) = (lam z(0), lam·lam^(-3/2) z'(0)) =
s_lam(start z)`. Maximality: an extension of `sigma_lam z` past `lam^(3/2) T` rescales back to an
extension of `z` past `T`, and conversely; so maximal is preserved. `[]`

**Corollary (the infimum law).** The least gap of `sigma_lam z` is `lam` times that of `z`, and
`sigma_lam` is a bijection of solution sets, so the multisets of least-gap values correspond
elementwise under multiplication by `lam`. Hence

    mu(s_lam x) = lam mu(x),

and `S(x)` is empty exactly when `S(s_lam x)` is. *Proof.* The infimum over the image set `lam·G` of
a set `G` is `lam·inf G`; the map is a bijection, so no value is lost or gained. `[]`

**What the program checks, exactly.** `the_newton_force_is_homogeneous_of_degree_minus_two` checks
`a(lam q) = lam^(-2) a(q)` in `R^3` with masses `1, 2, 3`, on two rational configurations whose
pairwise distances are rational, for rational `lam` on both sides of `1` (as close as `99/100` and
`101/100`); `the_stated_distances_are_the_true_pairwise_distances` shows the supplied distances are
the true ones; `the_pairwise_distances_scale_with_lam` checks `|lam r|^2 = lam^2 |r|^2`;
`the_scaling_exponents_are_consistent` checks `(lam·lam^(-3/2))^2 = lam^(-1)` and
`(lam^(-1/2)·lam^(-3/2))^2 = lam^(-4)` in doubled form (no root appears);
`the_cubic_rescaling_obeys_the_chain_rule` checks the chain rule **exactly for a cubic**: with
`y(t) = lam f(lam^(-3/2) t)`, the second central difference of a cubic *is* its second derivative,
and with `lam = mu^2` (rational `mu`) the scaled time `mu^(-3) t` and velocity factor `1/mu` are
rational, so `y''(t) = lam^(-2) f''(lam^(-3/2) t)` and the start velocity `lam^(-1/2) f'(0) = c1/mu`
are checked with exact fractions on both sides of `1`. The **general** chain rule for smooth `q` is
the hand step J-chain (section 7), not a program step.

## 4. The theorem, and the barrier

**Theorem 1.** Let `x in T_d`. For every `lam < 1`, `s_lam x` has HIT; for every `lam > 1`,
`s_lam x` is in `B_strict` with floor `lam d`. Since `s_lam x -> x` as `lam -> 1`, every
neighbourhood of `x` contains starts of both kinds.

*Proof.* Both directions use only Lemma S's set bijection and the arithmetic `lam d` vs `d`; no
uniqueness and no separate existence theorem.

- `lam > 1`. Let `y in S(s_lam x)` be arbitrary. By the bijection `y = sigma_lam z` for a unique
  `z in S(x)`. Because `x in T_d`, `z` is global and bounded with all gaps `>= d`. So `y = sigma_lam z`
  is global (its interval is `[0, lam^(3/2)·inf) = [0, inf)`), bounded (its positions are `lam` times
  `z`'s, so its diameter is `lam·diam(z) < inf`), and every gap of `y` is `lam` times the corresponding
  gap of `z`, hence `>= lam d > d`. As `y` was arbitrary, `s_lam x in B_strict` with floor `lam d`.
  In particular no solution from `s_lam x` dips below `d`, so `s_lam x` is not a HIT.
- `lam < 1`. Because `x in T_d`, `S(x)` is non-empty; pick `z in S(x)`. Also `mu(x) = d`, so there is
  `z' in S(x)` with `g(z') < d/lam` (as `d < d/lam` and `d` is the infimum of the `g`'s). Then
  `y = sigma_lam z' in S(s_lam x)` has least gap `lam · g(z') < d`: `y` dips below `d` at some finite
  time, so `s_lam x` has HIT.
- Neighbourhood. `lam -> s_lam x` is continuous at `1`, so a neighbourhood of `x = s_1 x` contains
  points `s_lam x` with `lam` on both sides of `1`: J-top, section 7. `[]`

**Corollary 2 (no open certificate at a point of `T_d`).** Let `C` be open and `x in T_d` with
`C(x)`; let `U` be the open acceptance set, `x in U`.

- `C` is not sound for NOHIT: `U` contains a HIT start (`s_lam x`, `lam < 1`).
- `C` is not sound for HIT: `U` contains a start in `B_strict` (`s_lam x`, `lam > 1`), and no
  solution from it dips below `d`, so it is not a HIT.
- `C` is not sound for `B_strict`: `U` contains a HIT start (`s_lam x`, `lam < 1`); a HIT start has a
  solution dipping below `d`, so it is not `B_strict`.
- `C` is not sound for `T_d`: `s_lam x` has least-gap infimum `lam d != d` for `lam != 1`
  (Lemma S corollary), so it is not in `T_d`.

So **no open test can prove any of the answers {HIT, NOHIT, B_strict, T_d} at a point of `T_d`**:
whichever it says, it says it also for a nearby start where it is false. In particular `int T_d =
empty` — an open `U` through `x in T_d` would itself be an open test sound for `T_d`, against the last
bullet. Along the curve `{s_lam x}` the level `{mu = d}` is met at `lam = 1` alone, since `lam -> lam d`
is strictly monotone and `s_lam x` is injective in `lam` when `q != 0` (a valid start has positive
gaps, so `q != 0`).

*The arithmetic is exact and program-checked.* `the_gap_infimum_set_scales_by_lam` and
`the_scaled_classification_is_the_same_as_the_original` check `min(lam·G) = lam·min G` and the sign
split on exact rational multisets for `lam` on both sides of `1`;
`a_gap_below_the_floor_witnesses_a_hit` and `a_strict_floor_rules_out_a_hit` check the witness logic;
`no_open_set_of_starts_lies_in_the_tangency_class` checks `mu = lam d != d` and
`lam < 1 <=> mu < d`, `lam > 1 <=> mu > d`;
`the_scaled_start_differs_from_the_point_for_every_lam_other_than_one` checks `lam q0 = lam' q0` iff
`lam = lam'`; `the_tangency_orbit_has_no_strict_gap_floor` checks that the Lagrange gap range has
minimum `d` attained with no gap below `d`, so the compactness certificate's strict-floor clause is
exactly what fails at `T_d`. The one topological input is J-top.

**Corollary 3 (what this does to c1).** A certificate for `B_strict` is a test whose acceptance set
lies in `B_strict`. If it is open it never accepts a point of `T_d`, nor a point of `cl HIT` that lies
in `T_d`. Any verifier built from open tests alone must answer "unknown" at a point of `T_d`, or search
forever. The obstruction is the level set `{mu = d}`, transverse to the scaling family (since `mu` is
strictly monotone along scaling curves). That `T_d` is a *hypersurface* is **not** claimed: `mu` is an
infimum over infinite time and its continuity as a function of the start is not shown. The proof needs
neither a stable manifold nor any estimate.

## 5. `T_d` is non-empty: the rigid Lagrange triangle

**Example 1 (the rotating equilateral triangle; hand proof + exact checks).** Take equal masses `m`,
any `G`. Let `q_0, q_1, q_2` be the corners of an equilateral triangle centred at `0` (`_TRI` in the
program: `(2/3,-1/3,-1/3)` and its cyclic images), and let `q_j(t) = O(omega t) q_j` with `O` the
rotation of angle `omega t` about the triangle's centre.

*Check.* The program confirms, on the rational triangle: all three pairwise squared gaps are `2` and
each `|q_j|^2 = 2/3`, so `side^2 = 3|q_j|^2` (`the_lagrange_triangle_is_equilateral_with_side_squared_two`);
`sum_{k != j} (q_k - q_j) = -3 q_j`
(`the_pull_on_each_lagrange_body_is_minus_three_times_its_position`); the pull is
`G m (-3 q_j)/side^3 = -mu~ q_j/|q_j|^3` with `mu~ = G m/sqrt(3)`
(`the_lagrange_constant_matches_the_kepler_parameter`, by squaring off the root), so the pull is
parallel and opposite to the position; and the rotation is an isometry that maps the triangle to
itself, so all three gaps stay **constant in time** (`a_rotation_preserves_the_gaps`). The rigid
rotation at angular speed `omega` with `omega^2 = 3G/side^3` therefore solves Newton: the centripetal
acceleration `-omega^2 q_j` is exactly the pull per unit mass.

It is global (periodic), bounded (positions on a circle of radius `sqrt(2/3)`), collision free (gaps
`= side > 0`), and **every gap is the constant `side = d`**. So `g = d` for the rotation, attained
with no gap below `d`; `x*` is in `T_d` once the maximal solution from a start is unique (J-unique),
so that the rotation is *the* maximal solution and every maximal solution from `x*` is global, bounded
with least gap `d`. Hence `T_d` is non-empty and the obstruction is not vacuous. Keep the strict
reading `gap < d`: under `gap <= d` the constant gap `d` is reached, so the start is a HIT (section 6).

**Rational starts.** Not claimed. Whether `T_d` has a point with exact rational masses, positions,
velocities, gravity and `d` is **not decided here** (residual r14, handed to
`b4-s1-excursions-b4-cert-tangency-decision`). The program does check that Lemma S keeps rationality:
`lam = mu^2` with rational `mu` sends rational `(q, v)` to rational `(mu^2 q, v/mu)`
(`a_square_rescale_keeps_rationality`). So **if** a rational point of `T_d` exists, the rational
starts near it on both sides do too.

**Example 2 (quoted).** The figure eight of Chenciner and Montgomery is a periodic collision-free
orbit of three equal masses; its least gap over a period is some `d`, attained, so it is in `T_d` for
that `d`. *Quoted from memory, not read. Nothing rests on it; Example 1 gives non-emptiness.*

## 6. The two hit conventions

Let "hit" mean "some gap `<= d`". Then `T_d` is re-read as the bounded global orbits with `mu = d` and
**no gap ever equal to `d`** (the infimum not attained).

- **Theorem 1 survives.** For `lam < 1`, some solution has a gap `< d` (below `d`, hence `<= d`): HIT
  under both readings. For `lam > 1`, every solution has all gaps `>= lam d > d`: no hit under either.
- **Corollary 2 survives** with the same proof: it uses only the infimum values `lam d != d`.
- **Example 1 does not survive.** The rigid triangle has constant gap `d`. Under `<` that is not a
  hit, so `x*` is in `T_d`; under `<=` it is a hit, so `x*` is **not**
  (`the_two_conventions_classify_the_lagrange_orbit_differently`).
- **Non-emptiness under `<=` is not decided here:** it needs a bounded global orbit whose gap
  approaches `d` without reaching it. None is given. This is the one place the two conventions differ
  in what is shown.

## 7. Joins made by reading (no program checks them)

1. **J-chain.** The chain rule for a smooth curve: `(d/dt) z(lam^(-3/2) t) = lam^(-3/2) z'(tau)` and
   `(d^2/dt^2) z(lam^(-3/2) t) = lam^(-3) z''(tau)`. Standard calculus; the program checks the exact
   cubical case (section 3). This is one of the two irreducible hand steps.
2. **J-top.** An open set `U` containing `x` contains the whole curve arc `{s_lam x : |lam - 1| <
   delta}`. *Proof.* `s_lam x -> x` as `lam -> 1`: since `U` is open there is `r > 0` with
   `B(x, r) <= U`, and `|s_lam x - x| = sqrt((lam - 1)^2 |q|^2 + (lam^(-1/2) - 1)^2 |v|^2) -> 0`, so
   for `lam` near `1`, `s_lam x in B(x, r) <= U`. The program checks the exact distance formula
   (`the_curve_approaches_the_tangency_point`); the passage "for every `r` there is a `delta`" is the
   join. This is the second irreducible hand step; the theorem is a statement about *open* sets, so it
   cannot be a closed chemlean theorem at all.
3. **J-def.** The solution-set reading of `mu`, `HIT`, `B_strict`, `T_d` (section 2) is the reading of
   the task fixed here; under uniqueness of the ODE it is the earlier definition.
4. **J-max.** Maximality is preserved by rescaling: an extension of `sigma_lam z` rescales back to an
   extension of `z`, and conversely (section 3). One line; makes `sigma_lam` a bijection of solution
   sets.
5. **J-bound.** "Global iff global" and "bounded iff bounded" for `sigma_lam z`, from the interval
   scaling `T -> lam^(3/2) T` and the diameter scaling `diam -> lam·diam` (section 3). One line each.
6. **J-kepler (not used).** The plane Kepler problem is *not* needed: the rigid triangle is the
   elementary explicit solution, so non-emptiness needs no Kepler theorem. The earlier leaves used
   J-kepler; this leaf drops it from the proof of non-emptiness, keeping only J-unique.

## 8. What is shown, and what is not

- **Shown.** Lemma S's algebraic core and exponent bookkeeping, exactly; the cubic chain rule,
  exactly; the **solution-set bijection** and the infimum law `mu(s_lam x) = lam mu(x)`, with no ODE
  existence or uniqueness; Theorem 1; Corollaries 2 and 3; `int T_d = empty`; the four-class
  non-soundness; the Lagrange force identity, the constant `mu~ = Gm/sqrt(3)`, rotation isometry, and
  non-emptiness of `T_d` (strict reading); the two-convention classification; rational preservation of
  `s_lam`; the exact distance formula behind J-top.
- **Not shown (the precise obstruction).** The general calculus chain rule (J-chain) and the open-set
  limit (J-top): both are hand steps, and J-top is a statement about open sets that chemlean cannot
  state closed. These two are the whole distance to strict closure; the earlier J-flow (existence
  **and** uniqueness) is no longer on the critical path.
- **One `sorry`.** J-unique (uniqueness of the collision-free Newton flow from a start): used **only**
  for non-emptiness, to make the rigid triangle *the* maximal solution. The barrier theorem does not
  rest on it.
- **Still open.** Whether `T_d` is non-empty under `<=`; whether `T_d` has a **rational** point (r14);
  that `T_d` is a hypersurface (`mu` continuous in the start).
- **Not made lax.** The statement is not weakened: the definitions reduce to the earlier ones under
  the ODE uniqueness that is true for this field, the conclusion is identical, and the `<=` gap in
  non-emptiness is reported, not hidden. No case is dropped.
- **Float runs.** None. Every number here is a `Fraction`.

**Downstream.** This leaf resolves r27 and sharpens the interface to
`b4-s1-excursions-b4-cert-tangency-decision` (r14): the barrier's only remaining inputs are J-chain
and J-top, so the downstream leaf's "single gap J-flow" can be replaced by that pair.

## 9. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-tangency-no-open-test.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-tangency-no-open-test.chem.py
```

Exact results, 2026-12-13:

- `uv run chemlean ...`: `not finished (24 theorems; resting 3 on sorry)`.
- `uv run chemlean --sorries ...`: lists **one** named `sorry`,
  `solutions_of_the_newton_field_from_a_start_are_unique` (J-unique), `waiting for` only
  `the_rigid_lagrange_orbit_is_a_point_of_t_d` and `the_tangency_class_is_non_empty`. The barrier
  `the_tangency_class_admits_no_open_test` is **not** in the waiting list: it rests on no `sorry`.
- `uv run ruff check` and `uv run ruff format --check` on the program: `All checks passed!` /
  `1 file already formatted`.
- `general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged (not re-run).
