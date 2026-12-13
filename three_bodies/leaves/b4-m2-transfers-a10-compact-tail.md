# b4-m2-transfers-a10-compact-tail: the compact tail, its spin bootstrap, and the barrier impossibility

Group **m2-transfers** (M2: a change of the nearest binary). Residual ids
**m2-transfers-r25** (spin bootstrap), **m2-transfers-r26** (omega-limit and `H_I`) and
**m2-transfers-r27** (tail invariant / no strict barrier). Serves nodes **M2**, **S2** and
**M0** of [LEAF_B.md](../../LEAF_B.md). Kind: assembly of a read reduction with exact checks
of the load-bearing algebra. Program:
[b4-m2-transfers-a10-compact-tail.chem.py](b4-m2-transfers-a10-compact-tail.chem.py).

**Status: reduced.** This leaf assembles the three residuals into the precise compact-tail
interface that Strategy 2 (`mechanical-sandwich`) consumes. It **does not prove bounded
diameter and never calls H proved.** Of the six named `sorry`s, three are textbook (the
continuation, the spin-rate calculus, the omega-limit facts) and three are open (`H_I`,
`(c')`, the empty-interior statement). `strict_closed` is **false**.

**This pass corrects one proof and reduces one join set.** The previous attempt's
`Theorem J` had an invalid step (it applied the Liouville measure argument to the *open*
`W = int R`, where `W \ phi_t(W)` is closed, not open); the corrected proof applies Lemma T
of [C1](c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md) to the compact closure
of `int R`. And the no-strict-barrier theorem (`r27`, first half) is now **proved** here by
the short `Lemma T + Theorem D` route, which removes the four unread textbook joins of the
source's six-step proof and strengthens the statement to every regular planar fibre. §0 gives
the details. `r25` and `r26` are unchanged and re-verified; per-residual verdicts are in §6.

## 0. What changed this pass

The previous attempt is [b4-m2-transfers-a10-compact-tail.md](b4-m2-transfers-a10-compact-tail.md)'s
recorded summary. Two things change, both in `r27`; `r25` and `r26` are unchanged and
re-verified.

1. **The `Theorem J` proof is corrected.** The old proof wrote: "if `phi_t(W)` were a
   proper subset of the open `W`, then, since `phi_t(W)` is open in `M`, `W \ phi_t(W)`
   would contain a nonempty open ball". This is false: the complement of the *open* set
   `phi_t(W)` is *closed*, so `W \ phi_t(W)` is closed in `W`, not open, and a closed
   measure-zero set can be nonempty. The claim that a compact forward-invariant set with
   interior is backward invariant is false for a planar polynomial Hamiltonian flow
   ([C1](c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md) §2, the Duffing
   double well, checked exactly there). The repair is to use Lemma T of C1 on the
   **compact regular-closed** set `W_bar = closure(int R)`; `W` itself is not compact and
   the argument does not apply to it. The conclusion of `Theorem J` is unchanged, and its
   object `F` is now the frontier of `W_bar`, which *is* invariant both ways.
2. **The no-strict-barrier theorem is proved, not `sorry`-ed.** The source
   ([s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md)) proves it in six
   steps, whose step 6 needs the Hill region and the central-configuration list (Moulton,
   Lojasiewicz, path lifting, mirror symmetry — all unread textbook). With
   `Theorem D` of [C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md)
   (no nonempty compact open-and-closed subset of a collision-free fibre, **read**, proved
   by strict subharmonicity) the contradiction with steps 1-5 is immediate and step 6 is not
   needed at all. The proof here rests on `J1` (Liouville) and `Theorem D` only, and works
   on every regular planar fibre (no `E0 < 0`).

## 1. Sources, joins, and what was read

Read in full this pass, in `three_bodies/leaves/`:
[c5-s2tail-C1](c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md) (Lemma T §3,
the Duffing toy §2), [c5-s2tail-C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md)
(Theorem D §4.4 and its algebra), [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md),
[s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md),
[s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md), [CORE-c5-s2tail](CORE-c5-s2tail.md),
[b4-m2-transfers-omega-limit-and-inertia](b4-m2-transfers-omega-limit-and-inertia.md),
[b4-m2-transfers-spin-bootstrap-completion](b4-m2-transfers-spin-bootstrap-completion.md),
[b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md),
and `LEAF_B.md`, `CONTINUE.md`, [README](README.md), [ROUND2](ROUND2.md),
[B-NONH-AUDIT](B-NONH-AUDIT.md) (section 7), and the `chemlean` language spec.

Quoted, **not read** (nothing rests on them except the named `sorry`s): Sundman 1912 and
McGehee on total collision (a total collision needs `L = 0`, finite or infinite time);
Levi-Civita / Kustaanheimo-Stiefel regularisation; Liouville's theorem; Poincare
recurrence; the omega-limit facts for a flow on a compact metric space. Notes 107 and 108
are **not read**; they enter only through the leaves above. No paper is used.

Joins made by reading, that no program checks:

* **J-ODE.** Local existence, continuity of the flow and of the gaps, and the blow-up
  criterion. Named `sorry` `the_continuation_of_a_solution_with_a_gap_floor` (§3.1).
* **J-calc.** The product rule `d/dt (q x q') = q x q''` and the reverse triangle
  inequality `|d|v|/dt| <= |v'|`. Named `sorry`
  `the_product_rule_and_the_reverse_triangle_inequality` (§3.3).
* **J-omega.** The omega-limit facts on a compact metric space. Named `sorry`
  `omega_limit_facts_on_a_compact_metric_space` (§4.1).
* **J4.** Compactness of `K = {I >= c, R <= S1}` in the regularised `X`; read, named in §4.1.
* **J-HI.** The strong form of Sundman / McGehee. Named `sorry`
  `inertia_stays_away_from_zero` (§4.2). (Distinct from the elementary `(EB)`.)
* **J-cprime.** `(c')`. Named `sorry` `existence_for_c_prime` (§4.4).
* **J-barrier.** Proved by hand in §5.2 (Theorem I) from **Lemma T** and **Theorem D**; two joins:
  **J1** (Liouville volume on a regular fibre is invariant and positive on open sets,
  textbook, named `sorry` in C1/C2) and **J2** (`Theorem D`, read from C2, itself hand
  topology over exact algebra re-checked here). No Moulton, Lojasiewicz, lift or mirror.
* **J-wall.** Proved by hand in §5.3 (Theorem J) from Lemma T and Theorem D; same two joins.
* **J-empty.** Empty interior of the floored set. Named `sorry`
  `the_floored_set_has_empty_interior_in_every_level` (§5.3).
* **J-chart.** `I = sum m_i |x_i|^2` is a function of the physical positions, so it does not
  change when the nearest pair (the Jacobi chart) changes. A definition, not a theorem.
* **J-split.** The Jacobi split of the energy, and `L = ell_P + f (Y x Y')`. Hand; the
  angular-momentum half is checked elsewhere
  ([b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md)).

No float run is used in any claim. Every number in the program is an exact rational.

## 2. Setting and the compact-tail object

`G = 1`, masses `m_i > 0`, `M = sum m_i`, centre of mass at rest, kinetic energy `T`,
potential `U = sum_{i<j} m_i m_j / r_ij`, energy `E = T - U = -W < 0`. `L` is the angular
momentum vector, `L^2 = |L|^2 != 0`, and `I = sum m_i |x_i|^2` is the moment of inertia
about the centre of mass. Write `R = max_{i<j} r_ij`, `g = min_{i<j} r_ij`, and fix the hit
distance `d > 0` and a section `S1 >= d`. Put `I0 = L^2 / (4W)` (positive, because `L != 0`).

**Standing hypotheses `(S)`.** Exact rational start; `E < 0`; `L != 0`; the orbit is bounded,
`R(t) <= S1` for all `t >= 0` (no launch); and collision-free, `g(t) > 0` for all `t >= 0`
(no hit). `(S)` does **not** assume a gap floor `g >= d`; that floor is what the tail
question `NB(d, S1)` asks for.

`X` is the phase space regularised at binary collisions with triple collision removed; `Z` is
the binary-collision set in `X`; `phi_s` is the regularised flow in the regularised time `s`;
`Omega = Omega(x0)` is the omega-limit set of the orbit in `X`.

**The compact-tail object.** A state `y` is a *compact-tail candidate* for `(d, S1)` if its
orbit satisfies `(S)` and has no outward crossing beyond a section `S_star >= S1` for all
later time, and `g(t) >= d` for all `t >= 0` would be the positive verdict `NB(d, S1)`. The
three residuals settle the structure of this object: `r25` gives the finite-time certificate
machinery, `r26` the omega-limit and the inertia floor, `r27` the impossibility of an open
certificate.

**Why this is an M2 leaf (J-chart).** A change of the nearest pair changes the Jacobi chart
but not `I`, `R`, `g` or `E`: they are functions of the physical positions. So the
compact-tail analysis below is invariant under the M2 handovers. The pair *identity* at the
next launch (`ID`, `r2-g4-ledger-L4`) is separate and stays open; this leaf does not touch
it. Where a handover gate (note 107) picks the label, it affects only which pair carries the
spin floor, not the floor's existence; the gate is covered by the other `m2-transfers` leaves
and is not used here.

## 3. r25: the spin bootstrap, its good-time set, and the iteration question

### 3.1 The finite good-time set is open and closed

Let `I_t = [t0, t0 + Theta]`, `Theta >= 0`. Fix a pair `{i, j}` with third body `c`, and use
the notation of [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md): `n = m_i m_j/(m_i+m_j)`,
`k = m_i m_j`, `s_ij = n |q_ij x q_ij'|`, `E_cap = max(0, E + (k_ic + k_jc)/d)`,
`sigma_ij^2 = 2 n d (k + d E_cap)`, `K_ij = min(2 n S1^2/d^3, 4 n S1/d^2)`.

**Theorem A (good-time set).** Assume (H1) every gap is `<= S1` on `I_t`; (H2) every gap is
`>= d` at `t0`; (H3) for each pair `Theta K_ij <= s_ij(t0) - sigma_ij`. Define
`A = { t in I_t : all three gaps are >= d on [t0, t], and the solution exists there }`. Then
`A = I_t`: the solution exists on `I_t`, all gaps are `>= d` there, and
`s_ij(t) >= s_ij(t0) - K_ij (t - t0)`.

*Proof.* `A` is nonempty: `t0 in A` by (H2). `A` is closed: if `t_m in A` increases to `t`,
each gap is `>= d` on `[t0, t]` by continuity, and the solution exists on `[t0, t]` by local
existence up to the limit. `A` is open in `I_t` at each interior `t`: Lemma C below gives all
three gaps *strictly* above `d` at `t`; by continuity they stay `>= d` on `[t, t+eps]`, and by
J-ODE the solution extends there. `A` is a nonempty closed-and-open subset of the connected
interval `I_t`, so `A = I_t`. The endpoint is covered by closedness. `[]`

This is exactly the "good-time set open and closed" of the task. The only non-algebraic input
is J-ODE (the continuation), a named `sorry`. The quantitative chain is Lemma C, checked by
the program.

### 3.2 Lemma C: the good-time chain (checked)

By [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) §4 steps 1-3, on `A` the spin
obeys `s_ij(t) >= s_ij(t0) - K_ij (t - t0)`, and the size-from-spin step
(`s^2 <= 2 n r (k + r E_cap)`) with `r <= S1` gives `s_ij(t)^2 >= sigma_ij^2  =>  r_ij(t) >= d`.
Hence if `K_ij Theta <= s_ij(t0) - sigma_ij`, then for `t < t0 + Theta`,
`s_ij(t) >= s_ij(t0) - K_ij (t - t0) > sigma_ij`, and at the endpoint `>= sigma_ij` (program:
`a_good_time_before_the_horizon_is_strict`, `the_endpoint_of_the_horizon_is_a_good_time`). So
all three gaps are `> d` at every interior good time. `[]`

### 3.3 The spin rate is the tide in the plane (checked algebra, calculus sorry)

With `q = x_i - x_j`, `a = x_c - x_i`, `b = x_c - x_j`, and the pulls written with scalar
multipliers `g(x) = lam_x x` (planar), Newton's equations give
`q'' = -(m_i + m_j) lam_q q + m_c (lam_a a - lam_b b)`, and, because `q x q = 0`, the central
pair pull has no torque: `q x q'' = m_c ( lam_a (q x a) - lam_b (q x b) )`. This is the planar
identity `the_spin_rate_in_the_plane_is_the_tide`, checked componentwise for every pair of
planar vectors and every mass. The tide bound `|q x (g(a) - g(b))| <= r^2 (a+b)/(a^2 b^2)`
then follows from the planar cross bound
`the_planar_cross_is_at_most_the_product_of_the_lengths` and Lemma T of
[s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) (checked there). What the program
does **not** check is the two calculus facts J-calc (the product rule and the reverse triangle
inequality), held as the named `sorry`
`the_product_rule_and_the_reverse_triangle_inequality`. So "the spin rate is the tide in the
plane" is reduced to two textbook calculus facts plus checked algebra.

### 3.4 Theorem D: iteration to all time is impossible from the linear loss alone

The natural hope is to restart the bootstrap at `t1 = t0 + h < t0 + Theta*` and pass `Theta*`.
The restart knows only `s1 >= s0 - K h`; it reaches
`t1 + (s0 - K h - sigma)/K = t0 + (s0 - sigma)/K = t0 + Theta*`, identically — the certified
horizon is a fixed point of the restart (program: `a_restart_reaches_the_same_horizon`). Two
restarts, and hence any number, reach the same `Theta*`. If instead the *actual* net loss is
`s0 - s1 = rho K h` with `rho in [0,1]`, the restart ends at `t0 + Theta* + (1 - rho) h`
(program: `the_restart_gain_is_the_cancellation`): only cancellation `rho < 1` extends the
horizon. `rho` is the net signed exchange over the absolute loss, a property of the whole
orbit segment, not of the state. So:

* **The finite bootstrap cannot be iterated to all time by itself.** The task's "iterating to
  all time" is answered in the negative for the linear-loss route.
* **The all-time good-time set.** On `[t0, infinity)` define
  `A_inf = { t : all gaps >= d on [t0, t], solution exists }`. The closedness argument of
  Theorem A applies verbatim. Openness at `t in A_inf` requires a *fresh* spin bound:
  `s_ij(t) >= sigma_ij + delta` for some `delta > 0` (so Lemma C gives strict gaps). Hence a
  uniform spin floor `inf_t s_ij(t) > sigma_ij` makes `A_inf` open, and `A_inf = [t0,
  infinity)`. Without such a floor, no openness argument is available: the gap floor alone does
  not give a spin floor (the kept pair can be radial while the third body carries `L`), so the
  converse is not claimed. That floor is exactly the compact-tail spin floor of
  [CORE-c5-s2tail](CORE-c5-s2tail.md) item (T). So `r25` supplies a sufficient route to the
  tail and reduces it to `r26`/`r27`; it does not close the tail. `[]`

## 4. r26: the omega-limit set and `H_I`

### 4.1 The omega-limit set, conditional on `H_I`

**Theorem E.** Under `(S)` and `H_I`: `inf_{t>=0} I(t) >= c > 0`. Then the orbit lies in
`K = { I >= c, R <= S1, E = E0 }`, which is compact in the regularised space `X`.
Consequently `Omega` is nonempty, compact, invariant under `phi_s`, and
`dist(x(s), Omega) -> 0`.

*Proof.* In `X` the binary-collision strata are regularised, so `K` is closed there: `R <= S1`
bounds the positions, the regularised energy bounds the regularised velocities, and `I >= c > 0`
forbids the triple-collision end, which is not in `X`; hence `K` is compact in `X` (J4). The
collision-free part of `K` alone is **not** closed (velocities blow up at collision), which is
why compactness is taken in `X`. The omega-limit facts are J-omega. `[]`

**Correction (this pass).** The previous attempt justified compactness by "`I >= c`, so no
pair approaches collision". That is **false**: `I = sum m_i |x_i|^2` can stay `>= c` while a
*binary* gap vanishes. Exact counterexample: masses `(1,1,1)`, `x_1 = p + (eps/2) e`,
`x_2 = p - (eps/2) e`, `x_3 = -2 p` (centre of mass `0`); then `r_12 = eps -> 0` while
`I = 6 |p|^2 + eps^2/2 >= c` for `|p| >= sqrt(c/6)`. So `I >= c` does **not** bound a binary
gap below; `K` is compact in `X` only because binary collisions are regularised (J4). The
conclusion of Theorem E is unchanged.

Without `H_I`, `Omega` need not be compact: it may meet the triple-collision end of `X`, which
is not in `X`. This corrects the task's "regularisation is valid because triple collision is
impossible by Sundman": Sundman forbids total collision in **finite** time; the uniform
`inf I > 0` is `H_I`, stronger.

### 4.2 Lemma F: `H_I` from the one-sided entry-speed bound (checked)

Let `I0 = L^2/(4W)`. The Lagrange-Jacobi identity `I'' = 4E + 2U` and Sundman's slack
`L^2 + (I'/2)^2 <= 2 I T = I (I'' + 2W)` give, on `{I <= I0}`, `I I'' >= L^2/2 + I'^2/4` and
`I'' >= 2W > 0`. With `u = I^{3/4}`,
`u'' = (3/4) I^{-5/4} (I I'' - I'^2/4) >= k u^{-5/3}`, `k = 3 L^2 / 8 > 0`. On a descent
`u' < 0` the sum `H_d = u'^2/2 + (3k/2) u^{-2/3}` does not increase. If `M` bounds `|I'|` at
the downward entry to `{I < I0}`, the bottom `I_min` of the dip satisfies
`I_min >= I0 / (1 + M^2/(2L^2))^2 > 0` (program:
`a_uniform_entry_speed_gives_the_inertia_floor`, the final arithmetic). There is no eventual
stay below `I0`: on `{I <= I0}`, `I'' >= 2W > 0`, so `I(T+s) >= I(T) + I'(T)s + W s^2 ->
infinity`, contradicting `I <= M S1^2`. Hence

> **(EB).** If `|I'|` at every downward entry to `{I < I0}` is bounded by one constant `M`,
> then `H_I` holds, with `inf I >= I0/(1+M^2/(2L^2))^2`.

So the "one-sided derivative bound at entry to `{I < I0}`" does yield `H_I` — **as a
condition**. The identities are the dip calculus of
[b4-m2-transfers-omega-limit-and-inertia](b4-m2-transfers-omega-limit-and-inertia.md) §2-3
(read there; quoted here), and the last arithmetic step is re-checked in this leaf's program.

### 4.3 Lemma G: `(EB)` is not a state-level consequence

`|I'|/2 = |sum m_i x_i . v_i| <= sqrt(2 I T)` at `I = I0`, with `T = E + U`. At a downward
entry with a tight pair `eps = r_ij -> 0` whose third body carries the binding energy,
`2 T_out ~ m_i m_j/eps`, so the outer part of `|I'|/2` is
`sqrt(2 T_out (I0 - n eps^2)) -> infinity`. Exact sample: `2 (1 - q^2)/q > 120` at `q = 1/64`
(program: `the_state_level_entry_bound_fails`,
`the_outer_entry_term_is_two_outer_energy_times_the_outer_inertia`). So `(EB)` cannot follow
from the size bound, the energy or the angular momentum alone.

The energy budget does exclude one case. If the tight pair's spin `ell_ij >= l0 > 0`, then
`ell_ij^2/(2 n eps^2) <= E + m_i m_j/eps + U3` fails for small `eps`, because the left side
grows like `eps^{-2}` and the right like `eps^{-1}`; exact sample at `eps = 1/100` (program:
`a_bounded_pair_spin_is_impossible_at_small_gap`). Hence a large entry speed forces the tight
pair to be a near-binary-collision with small spin. The remaining case is

> **(EB-2), open.** Under `(S)`, at a downward entry whose tight pair has `eps -> 0`, pair
> spin `ell_ij -> 0`, and pair kinetic energy `O(1)` (near-apocentre), either the entry speed
> `|I'|` is bounded, or no such entry exists.

`(EB-2)` is not settled. `H_I` is the named `sorry` `inertia_stays_away_from_zero`; the honest
route is the strong form of Sundman / McGehee (a total collision needs `L = 0`), quoted, not
read. The heuristic is the Sundman slack at `I -> 0`: `L^2 <= 2 I T`, and a homothetic total
collision has `T ~ C/sqrt(I)`, so `L^2 <= 2 C sqrt(I) -> 0`, forcing `L = 0`; making the
asymptotic rigorous is exactly the quoted theorem. **`H_I` is not proved here.**

### 4.4 Part (b) corrected, and `(c')`

The statement "`inf g >= d` iff (b1) `g >= d` on `[0,T0]` and (b2) `Omega subset {g >= d'}`,
`d' > d`" is false both ways. (b) `=>` gives only `Omega subset {g >= d}` (closed), not a
strict `d'`. (b) `<=` fails on the transient window between `T0` and the time the orbit is near
`Omega`; `dist(x(t), Omega) -> 0` is not monotone and `Omega` need not be stable.

**Theorem H (corrected (b)).** For `d > 0`, `T0`: `g(t) >= d` for all `t >= 0` iff `g >= d` on
`[0, T0]` and there is a closed set `N` with `phi_t(N) subset N` for all `t >= 0`,
`N subset {g >= d}`, and `x(T0) in N`.

*Proof.* (=>) `N = closure{x(t) : t >= T0}` is closed, forward invariant, and inside the
closed set `{g >= d}`. (<=) `x(T0) in N` and forward invariance put `x(t) in N subset {g >= d}`.
`[]`

So the finite data must name a **forward-invariant set inside `{g >= d}`**; a statement on
`Omega` alone with an arbitrary `T0` is not enough, and the tautological `N = closure(orbit)`
is not finitely given. `(c')` — an orbit under `(S)` with `liminf g = 0`, equivalently `Omega`
meeting `Z` — is open and named `existence_for_c_prime`.

## 5. r27: the barrier impossibility and the wall-forcing theorem

### 5.1 Lemma T (the abstract Liouville step), from C1

**Lemma T.** Let `T` be compact with `phi_t(T) subset T` for `t >= 0`, and let `nu` be a
measure with `nu(phi_t(E)) = nu(E)` for Borel `E subset T`, `nu(T)` finite, and `nu(U) > 0` for
every nonempty relatively open `U subset T`. Then `phi_t(T) = T` for `t >= 0`.

*Proof.* `B = T \ phi_t(T)` is relatively open in `T`, since `phi_t(T)` is compact.
`nu(B) = nu(T) - nu(phi_t T) = 0`, so `B` is empty. `[]` (This is Lemma T of
[c5-s2tail-C1](c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md) §3; `nu` is the
Liouville measure on the regular fibre, J1.)

The compactness of `T` is **used**: it is what makes `B` relatively open. This is the point
the previous attempt's `Theorem J` missed (it applied the argument to the open, non-compact
`W`).

### 5.2 Theorem I: no strict barrier (proved here; joins reduced)

Work in the planar problem on a regular level `M = {E = E0, L = L0, centre of mass at rest}`
(the fibre `M_{h,c}`), a smooth manifold carrying the Liouville measure `nu` (J1). A **barrier
set** is `A = {x in M : p_a(x) >= 0, a = 1..m}` with `p_a` smooth, `A` compact, and at every
boundary point the flow derivative of the vanishing `p_a` is `> 0`.

**Theorem I.** No nonempty barrier set exists on `M`.

*Proof.* Let `A` be a barrier set.
(1) `A` is forward invariant: if the flow left `A` at a first time, some `p_a` would be `0` and
not increasing there, against (B). (2) `A = closure(int_M A)`: a point with no vanishing `p_a`
is interior; a point with some `p_a = 0` has `p_a(phi_s x) > 0` for small `s > 0` by (B), so
`phi_s x in int A` and `phi_s x -> x` (program: `a_strict_inward_step_leaves_the_set_behind`,
the scalar toy). (3) By Lemma T applied to `T = A` (compact, forward invariant, regular closed
by (2), and `nu` is positive on relatively open subsets because each meets `int A`), `A` is
invariant both ways. (4) No `p_a` vanishes on `A`: if `p_a(x) = 0` then `p_a(phi_{-s} x) < 0`
by (B), so `phi_{-s} x` is not in `A`; but `x = phi_s(y)` with `y in A` by (3), so
`y = phi_{-s}(x) in A`, a contradiction. So `A = {all p_a > 0}` is open. (5) `A` is closed
(compact) and open and nonempty compact in `M`. But `Theorem D` of
[c5-s2tail-C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) §4.4
(read; its algebra is re-checked here as
`the_mass_laplacian_of_the_potential_is_a_positive_sum_of_squares_on_the_fibre` and
`the_inverse_moment_of_inertia_is_harmonic_in_dimension_four`) says `M_{h,c}` has **no**
nonempty compact open-and-closed subset, because `f = h + U - c^2/(2I)` is strictly
subharmonic on the four-dimensional centre-of-mass configuration space. Contradiction. `[]`

**What this changes.** Steps 1-5 are exactly steps 1-5 of Theorem 2 of
[s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md); the source's step 6 (the Hill
region and the central-configuration list) is **replaced** by `Theorem D`. So this leaf's proof
rests on `J1` and `Theorem D` only, and the four unread textbook joins (Moulton's list,
Lojasiewicz path connectivity, the lift of a path of shapes, the mirror symmetry) are
**removed**. The statement also strengthens: it holds on **every** regular planar fibre, not
only for `E0 < 0`. **Consequence:** the robust finite check certifies no start; a compact
forward-invariant set with nonempty interior has an invariant boundary, and strict inwardness
is never available there.

### 5.3 Theorem J: a nonempty interior forces an invariant wall (corrected)

Let `R = R(d, S1)` be the floored set in `M`: the states of the regular fibre whose forward
orbit keeps every gap `>= d` and the diameter `<= S1`. `R` is closed (`R = cap_{t>=0}
phi_t^{-1}(D)`, `D = {g >= d, R <= S1}` closed), compact in `M` (`D` bounds `U`, hence the
velocities), and forward invariant.

**Theorem J.** If `int_M R != empty`, then `R` contains a nonempty compact subset `F` with
empty interior that is invariant both ways and is a union of whole orbits — a compact invariant
wall inside `{g >= d}`.

*Proof.* Let `W = int_M R` (open, nonempty) and `W_bar = closure_M(W)`. `W` is forward
invariant: `phi_t(W)` is open and inside `R`, so inside `W`. Hence `phi_t(W_bar) subset W_bar`
by continuity. `W_bar` is compact (`W subset R`, `R` compact), and **regular closed**:
`int_M W_bar` contains the open `W`, so `closure(int_M W_bar) = W_bar`. By Lemma T applied to
`T = W_bar` (compact; `nu(W_bar)` finite; every nonempty relatively open subset of `W_bar`
meets the open `W`, hence has `nu > 0`), `phi_t(W_bar) = W_bar`: `W_bar` is invariant both
ways. Then `int_M W_bar` is invariant both ways (a homeomorphism maps interior to interior),
so the frontier `F = W_bar \ int_M W_bar` is invariant both ways. `F` is compact (closed in
`W_bar`) and `subset W_bar subset R subset {g >= d}`. `F` has empty interior: `F =
boundary(int_M W_bar)`, the boundary of the *open* set `int_M W_bar`, and the boundary of an
open set is nowhere dense. Finally `F` is nonempty: if `F` were empty, `W_bar = int_M W_bar`
would be open and closed and nonempty compact in `M`, contradicting `Theorem D`. `[]`

**The correction.** The previous attempt claimed `phi_t(W) = W` for the *open* `W = int R` by
"`W \ phi_t(W)` contains an open ball", which is false (`W \ phi_t(W)` is closed in `W`). The
underlying claim fails for a planar polynomial Hamiltonian flow
([C1](c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md) §2, the exact Duffing
double well). The repair is Lemma T on the compact regular-closed `W_bar` with `F` its
frontier; the conclusion is unchanged. In the semialgebraic setting `F` has dimension
`dim M - 1`; unconditionally it is a nonempty compact invariant wall.

**Theorem K (what empty interior means).** `int_M R = empty` is equivalent to: there is no
nonempty compact invariant frontier of an open floored region inside `R`. The
semialgebraic / analytic refinement of this frontier is exactly the **Q-wall** of
[s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md) §4 and
[b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md) §5.2:
an invariant hypersurface inside `{gmin >= d}`. Whether one exists, or whether an open set of
starts has the floor, is **Herman's question for the floored set**, open and not claimed either
way. It is the named `sorry` `the_floored_set_has_empty_interior_in_every_level`.

**What is proved, and what is not.** The no-strict-barrier theorem (I) and the wall-forcing
theorem (J) are unconditional up to `J1` and `Theorem D`. The statement "the floored set has
empty interior in every level" is **not** proved: it is Q-wall / Herman, open. In particular
`Theorem I` does **not** imply empty interior (an open floored set need not have a strict
barrier boundary), and `J` shows the two questions are adjacent: empty interior is precisely
the non-existence of that invariant frontier.

### 5.4 Theorem L: empty interior cannot decide rational membership (checked count)

A closed set of empty interior can be large and can miss every rational point. Fix a cube `B`
and remove round its `k`-th rational point an open cube of volume `vol(B) 2^{-(k+1)}`. The
remainder `K` is closed, has measure at least `vol(B)/2`, has no interior and contains no
rational point. The program checks the first ten removal volumes and their total
`1/2 - 2^{-11} < 1/2` (`the_removed_boxes_leave_half_the_measure`). So "closed, invariant,
nowhere dense" never yields a rational point; and a finite check of an open condition near
`x0` cannot prove `x0` lies on a nowhere dense set (the robust-certificate obstruction of
[b4-m2-transfers-omega-limit-and-inertia](b4-m2-transfers-omega-limit-and-inertia.md) §8). The
Cantor lemma is the quantitative statement behind the task's "quantitatively".

**Consequence for Strategy 2 (`mechanical-sandwich`).** Kind B cannot be closed by exhibiting
an open invariant barrier: no strict barrier set exists (I), and a nonempty interior would
already give an invariant wall (J), which is Herman's open question. Hence the compact tail
must be decided by a **per-start exact certificate**, one of the three alternatives of
[b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md) §5
(invariant torus through the rational point; invariant wall; empty interior plus a
rational-point decision), each open. This is exactly what `r27` supplies to Strategy 2.

## 6. Where this leaves the compact tail, and the H interface

* **r25.** The finite good-time set is open and closed (Theorem A), with the continuation J-ODE
  as its only non-algebraic input. The spin rate is the tide in the plane, modulo the two
  calculus facts J-calc. Iteration to all time from the linear loss is impossible (Theorem D);
  the all-time floor follows from a uniform spin floor, which is the open input.
* **r26.** The omega-limit set is nonempty, compact and invariant **conditional on `H_I`**
  (Theorem E). `H_I` is reduced to `(EB)` (Lemma F) and `(EB)` is not a state-level bound
  (Lemma G). `(EB-2)` is the exact open residual. Part (b) is corrected (Theorem H); `(c')` is
  open.
* **r27.** No strict barrier exists (Theorem I, joins now `J1` + `Theorem D`); a nonempty
  floored interior forces an invariant wall (Theorem J, corrected), so empty interior is
  Q-wall / Herman, open (Theorem K); empty interior cannot decide rational membership
  (Theorem L).
* **Interface with subtree H.** Subtree H's invariant circle, if closed, is one instance of the
  wall of Theorem J restricted to the polar band. It has no strict inward flow, so it does not
  contradict Theorem I, and it supplies no general certificate for a rational start off the
  band. This dependency is left to the separate H fleet; no `h-*`, `r3-*`, `h4-*` or
  `CORE-H-*` file is touched and no H claim is used as a premise here.
* **No node closes.** The compact tail remains one open question: a spin floor for all time,
  equivalently `NB(d, S1)` for a rational non-homographic start, plus the label `ID`.

This leaf **supersedes** the `m2-transfers` content of
[s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md) sections 2-6,
[b4-m2-transfers-omega-limit-and-inertia](b4-m2-transfers-omega-limit-and-inertia.md) and
[b4-m2-transfers-spin-bootstrap-completion](b4-m2-transfers-spin-bootstrap-completion.md) for
the `a10` assembly, and it supersedes the earlier `a10` `Theorem J` proof and its
six-join no-strict-barrier proof. The old leaves are not edited; where they differ, this one is
the corrected assembly for this group.

## 7. Sub-lemmas and checks

**Checked by chemlean (exact, no `sorry`):**

1. `the_spin_rate_in_the_plane_is_the_tide` — the planar tide identity.
2. `the_planar_cross_is_at_most_the_product_of_the_lengths` — the planar Lagrange identity.
3. `the_tide_torque_is_at_most_the_radius_times_the_tide` — squared-to-linear torque step.
4. `a_good_time_before_the_horizon_is_strict`, `the_endpoint_of_the_horizon_is_a_good_time` —
   the good-time chain.
5. `a_restart_reaches_the_same_horizon`, `the_restart_gain_is_the_cancellation` — Theorem D.
6. `a_uniform_entry_speed_gives_the_inertia_floor` — Lemma F's final arithmetic.
7. `the_state_level_entry_bound_fails`,
   `the_outer_entry_term_is_two_outer_energy_times_the_outer_inertia` — Lemma G samples.
8. `a_bounded_pair_spin_is_impossible_at_small_gap` — the Case-1 exclusion sample.
9. `the_mass_laplacian_of_the_potential_is_a_positive_sum_of_squares_on_the_fibre`,
   `the_inverse_moment_of_inertia_is_harmonic_in_dimension_four` — `Theorem D`'s algebra
   (exact polynomial ring, masses `2, 3, 5`, `rho` free): `Lap_m U = sum (m_a+m_b) rho^3`
   modulo `R_ab`, and `I Lap_m I = 2|grad_m I|^2`, `Lap_m I = 8`.
10. `a_strict_inward_step_leaves_the_set_behind` — the first-exit scalar toy (step 2).
11. `the_removed_boxes_leave_half_the_measure` — Theorem L count.

**Named `sorry`s (what `--sorries` lists, six):** the continuation
`the_continuation_of_a_solution_with_a_gap_floor`; the calculus
`the_product_rule_and_the_reverse_triangle_inequality`; the omega-limit facts
`omega_limit_facts_on_a_compact_metric_space`; `inertia_stays_away_from_zero` (`H_I`);
`existence_for_c_prime` (`(c')`); `the_floored_set_has_empty_interior_in_every_level`
(Q-wall / Herman). The previous attempt's seventh `sorry`,
`no_strict_barrier_certifies_the_floored_set`, is now **proved** (§5.2, Theorem I) and is no
longer a `sorry`.

**Hand joins:** J-ODE, J-calc, J-omega, J4, J-HI, J-cprime, J1, J2, J-barrier, J-wall,
J-empty, J-chart, J-split (§1). Nothing unproved is used as a premise without being named.

**Checks run.**

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-a10-compact-tail.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a10-compact-tail.chem.py
```

The first prints `b4-m2-transfers-a10-compact-tail: algebra checked; six inputs are sorries.`
then `not finished (21 theorems; resting 6 on sorry, 10 on assumptions)`. The second lists
exactly the six `sorry`s above. `ruff check` and `ruff format --check` on the program are
clean. The full test suite and `--sorries` on `general_theorem.chem.py` are the final judge's
job and were not run here (per the task).
