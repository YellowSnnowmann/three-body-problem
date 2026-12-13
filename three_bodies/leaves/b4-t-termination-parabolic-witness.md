# b4-t-termination-parabolic-witness: the parabolic-witness questions of node T3

Serves node T (T3), the coverage question of [LEAF_B.md](../../LEAF_B.md), through
[r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md) and
[t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md), and the hard core
c4-t3. Kind: new-math. Program:
[b4-t-termination-parabolic-witness.chem.py](b4-t-termination-parabolic-witness.chem.py).

This is the **second pass**. It supersedes the first pass of this same file, which ended
`reduced` with twelve sorries, the first of them S-J1. It does not edit any other leaf.

Inventory residuals covered: **r20** (Q_P, Q_T), **r32** (the barrier Q), **r33** (S-J1, S-N16,
S-FAM, S-M), **r38** (Q1, Q2).

## What this pass decides, and what it leaves

The lemma asks nine things. This pass resolves **one** of them fully and sharpens the statement of
the rest:

* **S-J1 is proved** (section 1). The bound `R'' <= -M/(4R^2)` on the floored region is not an
  analytic input: the two "tidal and spin estimates" the first pass named as a `sorry` are the
  triangle inequality and the conservation of angular momentum, both exact. The whole chain is
  rational algebra, checked in the program (the first pass's sorry
  `the_tidal_and_spin_bounds_give_the_radial_bound` is gone). This is the one new theorem of the
  pass, and it removes one open dependency from the sigma1 leaf's Lemma 1 and Theorems A, C, E
  (and Theorem B through Lemma 1(c)).
* **The local blow-up is shown** (section 2): the parabolic point of the radial flow is a saddle
  with rate product `-K`, so the local stable set is a graph of codimension one. What Q_P still
  needs on top of this is the analyticity input AN and global connectedness; section 2 states the
  exact interface.
* **The barrier form Q is placed downstream of Q1** (section 6): a rational barrier forces a
  rational P start, so `Q => Q1`. This is new and it makes the two questions ordered rather than
  parallel: if Q1 has no rational P start, Q is vacuous.
* Q_P, Q_T, S-N16, S-FAM, S-M, Q, Q1, Q2 stay open. They are stated precisely; the first pass's
  arguments for them are not repeated, only referenced.

The refuted parents stay open and are recorded, not re-derived: `{R >= b, R' >= 0}` is not forward
invariant; a strict barrier cannot certify a P point; `C*_b` is not a finite inequality system.

Run for this leaf (exact, no float):

- `uv run chemlean FILE` passes, ending `not finished (30 theorems; resting 11 on sorry, 16 on
  assumptions)`.
- `uv run chemlean --sorries FILE` lists exactly the 11 sorries of section 8.
- `uv run ruff check` and `uv run ruff format --check` pass on the program.
- The `16 on assumptions` are the `given` side conditions of the symbolic identities (positivity
  of masses, radii and closeness, exactly as in the vehicle programs).

## 0. The lemma, and its sub-questions

Fix masses `m_i > 0`, `G = 1`, `E < 0`, NOHIT (all distances `>= d > 0`), centre of mass at rest.
Work in the lifted polynomial coordinates of t2 (the gaps become `s_ij = 1/r_ij`), so the field `X`
is polynomial and the flow `Phi_t` is real analytic where it exists. For a fixed far pair `p` write
`r = r_p` (the inner pair), `R = R_p` (the far body), and put

    C*_b = { x : R(Phi_t x) >= b for all t >= 0 },    Z_b = { x in C*_b : lim_t R' = 0 },

with `b >= max(4 a, 10 H^2/M, S0)`, `a = P/e` as in the sigma1 leaf and `H` the outer
angular-momentum bound of section 1. `Z_b` is the zero-speed escapes with `R >= b` throughout; the
P orbits are exactly their tails (`Z_b ∩ {R > b}`). The lemma asks:

* **Q_P.** The local stable set `W_loc` of parabolic infinity in `M` is a connected, embedded real
  analytic hypersurface of `M`, forward invariant, that contains every P orbit.
* **Q_T.** For the data of `x`, the stable and unstable manifolds of parabolic infinity meet
  transversally; by a lambda lemma `W^s` has infinitely many pairwise disjoint sheets converging in
  `C^1` to a disk `D` of `W_loc`.
* **S-J1.** On `G_b = {r <= a, R >= b}` one has `R'' <= -M/(4 R^2)`.
* **S-N16.** At every section `S >= S0` with data in the compact family, there is one critical
  speed `v*`: `v < v*` turns and re-enters, `v > v*` escapes fast, `v = v*` escapes with zero speed.
* **S-FAM.** Every state of `C*_b` with `R > b` has its inner state in the compact family of note 16.
* **S-M.** The energy-level form of the sigma1 Theorem B (Remark 7.1 there).
* **Q.** A rational `x` in `Z_b` and a polynomial `L` over Q, with the Lie chain stopping, such
  that `D = {L <= 0}` near `x` lies inside `C*_b`.
* **Q1, Q2.** Does kind P have a rational start? For a rational `x` in P, is `dim V_x <= n-3`?

## 1. S-J1 is a theorem

**Setting.** Jacobi coordinates for the fixed far body 3 and the inner pair (1,2). With
`M = m_1+m_2+m_3`, the pair centre of mass `C = (m_1 q_1 + m_2 q_2)/(m_1+m_2)`, the inner
relative `r = q_1 - q_2` and the outer relative `Q = q_3 - C`, one has

    q_1 = -(m_3/M) Q + (m_2/(m_1+m_2)) r,   q_2 = -(m_3/M) Q - (m_1/(m_1+m_2)) r,
    q_3 = ((m_1+m_2)/M) Q,

and the same linear relations for the velocities. Write `u_i = q_i - C`, so `q_3 - q_i = Q - u_i`,
`|u_1| = (m_2/(m_1+m_2)) r`, `|u_2| = (m_1/(m_1+m_2)) r`, hence `|u_i| <= r <= a`. Let
`R = |Q|`, `ell = |Q × Q'|` (the outer specific angular momentum), and let `L` be the total
angular momentum about the centre of mass.

**The two constants.** Let `U_0 = sum_{i<j} m_i m_j / d`. Under NOHIT the potential obeys
`U >= -U_0`, so the kinetic energy obeys `KE = E - U <= E + U_0 =: K` at every time. Let
`mu_r = m_1 m_2/(m_1+m_2)`, `mu_Q = m_3(m_1+m_2)/M`. Put

    H = ( |L| + a sqrt(2 mu_r K) ) / mu_Q.

`H` is a fixed rational-plus-one-square-root computable from the start and `d`; it is the `h` of
note 5 section 4. Then:

**Theorem S-J1.** Let `b >= max(4a, 10 H^2/M)`. On `G_b = {r <= a, R >= b}`,

    R'' <= -M/(4 R^2) < 0,

and `R'` is strictly decreasing along any orbit that stays in `G_b`.

*Proof.* Five exact steps; the algebraic ones are checked in the program (a theorem of part A is
named for each).

1. **The outer relative acceleration.** Newton's equations give `q_3'' = -m_1 a_1 - m_2 a_2` with
   `a_i = (q_3 - q_i)/|q_3 - q_i|^3`, and the internal terms cancel in `m_1 q_1'' + m_2 q_2''`, so
   `C'' = m_3 (m_1 a_1 + m_2 a_2)/(m_1+m_2)`. Therefore
   `Q'' = q_3'' - C'' = -(M/(m_1+m_2)) (m_1 a_1 + m_2 a_2)`
   (`the_outer_relative_acceleration_is_the_weighted_pair_pull`).
2. **The geometric (tidal) part.** Write `P_i = (Q - u_i)·Q` and `Bc_i = |Q - u_i|`. Since
   `|u_i| <= a` and `|Q| = R`, `P_i >= R^2 - a R = R(R-a) > 0`, and by the triangle inequality
   `Bc_i <= R + a`. Hence `P_i / Bc_i^3 >= R(R-a)/(R+a)^3`
   (`a_pull_term_exceeds_R_times_R_minus_a_over_R_plus_a_cubed`). With `X_i := P_i/Bc_i^3` the
   tangential part of the pull is `(Q·Q'')/R = -(M/(m_1+m_2)) (m_1 X_1 + m_2 X_2)/R`, so
   `(Q·Q'')/R <= -M (R-a)/(R+a)^3`
   (`the_outer_pull_is_at_most_minus_M_times_R_minus_a_over_R_plus_a_cubed`). For `R >= 4a`,
   `(R-a)/(R+a)^3 >= 0.38/R^2` (`the_pull_of_the_pair_is_at_least_038_over_R_squared`): the
   constant is exact, `(R-a) R^2 - 0.38 (R+a)^3 = a^3 (0.5 + 11.5 s + 5.3 s^2 + 0.62 s^3) >= 0`
   with `s = R/a - 4 >= 0`. So `geo := (Q·Q'')/R <= -0.38 M/R^2`
   (`the_pull_is_at_most_minus_038_over_R_squared`).
3. **The centrifugal part.** Differentiating `R = (Q·Q)^{1/2}` twice, `R'' = ell^2/R^3 + (Q·Q'')/R`
   (the Lagrange identity `|Q|^2|Q'|^2 - (Q·Q')^2 = |Q×Q'|^2`). The angular momentum splits,
   `L = L_pair + L_rel` with `L_pair = mu_r (r × r')` and `L_rel = mu_Q (Q × Q')`
   (`the_angular_momentum_splits_into_pair_and_outer_parts`). So `ell = |L_rel|/mu_Q <= (|L| +
   |L_pair|)/mu_Q`. The pair spin obeys `|L_pair| = mu_r |r × r'| <= mu_r r |r'| <= mu_r a |r'|`,
   and the kinetic energy splits, `KE = (1/2) mu_r |r'|^2 + (1/2) mu_Q |Q'|^2`
   (`the_kinetic_energy_splits_into_pair_and_outer_parts`), so `(1/2) mu_r |r'|^2 <= K` and
   `|L_pair| <= a sqrt(2 mu_r K)` (`the_pair_spin_is_bounded_by_a_times_root_two_mu_K`). Hence
   `ell <= H`, and for `R >= 10 H^2/M` the centrifugal term obeys `ell^2/R^3 <= 0.1 M/R^2`
   (`the_centrifugal_push_is_small_beside_the_pull`).
4. **Combination.** `R'' = ell^2/R^3 + geo <= 0.1 M/R^2 - 0.38 M/R^2 = -0.28 M/R^2 <= -M/(4 R^2)`
   (`the_radial_acceleration_bound`).
5. **Monotonicity.** `R'' < 0` throughout `G_b`, so `R'` is strictly decreasing along an orbit that
   stays in `G_b` (the fundamental theorem of calculus).

QED.

**What S-J1 discharges.** The sigma1 leaf used S-J1 (there called J1, with the tidal and spin
bounds as an input) in Lemma 1, Theorem A, Theorem C and Theorem E. Those arguments now rest on a
proved lemma instead of on note 5 section 4. Note 5's own text is a hand proof;
section 4's "tidal and spin estimates" are exactly steps 2 and 3 above.

**What S-J1 does not need.** No self-similarity, no asymptotics, no limiting binary; the bound is
pointwise on `G_b`. It also does not need the resolution of the pair: `r <= a` alone.

## 2. The local blow-up, and what Q_P still needs

In the McGehee-type coordinates `x = R^{-1/2}`, `y = R^{1/2} R'`, the radial equations near
parabolic infinity read `x' = -x y/2`, `y' = y^2/2 - K + h^2 x^2 + c x^4 + ...`. At the parabolic
point `(x, y) = (0, sqrt(2K))` the linearisation is diagonal with rates `-y_0/2` and `y_0`, whose
product is `-K` (`the_parabolic_blowup_has_a_saddle_with_rate_product_minus_K`). So the parabolic
point is a hyperbolic saddle and its local stable set is a graph, of codimension one. This is the
local content of Q_P.

**The exact interface of Q_P.** On a section `{R = S}`, `W_loc ∩ {R = S}` is by H16 the graph
`Sigma = {v = v*}` of a `C^1` function of the inner data; it is codimension two in `M`. The three
parts of Q_P enter differently:

* **Q_P.a (containment).** Every P orbit enters `W_loc`. Locally this is the saddle step above
  together with S-N16, which puts the critical-speed point on `Sigma`; globally it is open.
* **Q_P.b (regularity).** `W_loc` is an embedded real analytic hypersurface of `M`. The
  codimension-one and `C^1` part is the flow-out `W_loc = union_{t<=0} Phi_t(Sigma)` (a regular
  section, by hand); the **analyticity** is the separate input AN (`v*` real analytic, r16 of the
  p-parabolic run), which no leaf here proves.
* **Q_P.c (connected).** The graph property gives connectedness near `x`; global connectedness of
  all of `W_loc` is open and is what t2 Theorem 7's analytic-identity step needs.

So Q_P is not one theorem. This pass adds no sorry for it: the saddle and the flow-out are shown,
and the analyticity AN and the global connectedness are named elsewhere. The first pass's
decomposition is confirmed and the only change is that the section-graph interface is now stated
against the proved saddle rather than a quote.

## 3. Q_T: used, not idle

Q_T has two parts, `Q_T.a` (transversality of `W^u, W^s`) and `Q_T.b` (the lambda-lemma sheets
converging in `C^1` to a disk `D ⊆ W_loc`). It enters exactly one place: the last step of t2
Theorem 7, where "`V_0` equals `D` near a smooth point" needs sheets `C^1`-close to `D` while
disjoint from it. Without the `C^1` convergence the contradiction has no input, and then an
invariant algebraic hypersurface through a P point is not excluded by that route. Q_T is quoted,
not read, and the sources give it only in some mass and angular-momentum regimes, not for the
exact data. Unchanged from the first pass and from L5' section 9.

## 4. S-N16 and S-FAM

**S-N16 = H16** (note 16, a hand proof under review): at a section `S >= S0` with data in the
compact family there is one critical speed `v*`, the turn set is `[0, v*)`, the fast-escape set is
`(v*, vmax]`, and `v = v*` gives `R -> infinity`, `R' -> 0`. It is the analytic input behind
`Sigma = {Delta = 0}` and sigma1 Theorem B. It is an H obligation; its interface to this leaf is
exactly the graph `Sigma`, and the dependency is left to the H fleet.

**S-FAM.** Every state of `C*_b` with `R > b >= S0` has its inner state in the compact family of
note 16 (inner Kepler energy bounded away from `0`, inner angular momentum bounded away from `0`).
It is the input that lets S-N16 apply at the tail of a P orbit. No program checks it. Open.

## 5. S-M: the energy-level form of Theorem B

The sigma1 Theorem B is posed in the full phase space with `E < 0`. On one level `M` of all
integrals, the proof must produce nearby turning states inside `M`; replacing `R'` by `v* - delta`
changes the energy, so those states are not in `M` (Remark 7.1).

**S-M.** Let `x` in `Z_b` with `R(x) > b`, a smooth point of `M`. Then no set `S`, open in `M` and
containing `x`, satisfies "`R(Phi_t y) >= b` for all `t >= T`" for a fixed `T`, `b`.

**Reduction (proof).** Let `Sigma_S = {R = S} ∩ M`, with `S = R(x)`, a manifold of dimension
`n-2` near `x`. Define `Delta(y) = R'(y) - v*(y)` on `Sigma_S` (the defect to the critical speed
of `y`'s own data). By S-N16 applied at each `y` — whose inner data S-FAM puts in the compact
family — a point `y` of `Sigma_S` is on the escape side of the first leg iff `Delta(y) >= 0`, and
on the turn side (`R` drops back to `b`) iff `Delta(y) < 0`. The point `x` lies on the boundary
curve `{Delta = 0}`. So `S-M` follows as soon as `{Delta < 0} ∩ Sigma_S` meets every neighbourhood
of `x` in `Sigma_S`, i.e. as soon as `Delta` is not locally constant at `x`:
`grad_{Sigma_S} Delta(x) != 0`. This is strictly weaker than the first pass's
`grad_M Delta(x) != 0` (it lets the gradient lie along the `R`-direction) and it is the exact
non-degeneracy S-M needs. Open: `the_gradient_of_delta_is_nonzero_along_the_level`.

## 6. The barrier form Q: Theorem E, the tangent geometry, and `Q => Q1`

**Theorem E (sigma1, restated).** If `x` in `Z_b` with `R(x) > b` and `L` is continuous with
`D = {L <= 0}` forward invariant inside `C*_b`, then `L(Phi_t x) = 0` for all `t >= 0`; in
particular `L(x) = 0` and no `L` with `L(x) < 0` certifies `x`. Its proof uses only that
`Phi_t x` stays on the boundary of `C*_b` (sigma1 Theorem C). With S-J1 proved, Theorem C and
Theorem E now rest on a proved radial bound.

**Lemma T (tangent geometry of a barrier, hand, given S-N16 and Theorem E).** Let `x` in `Z_b`
with `R(x) > b`, a smooth point of `M`, and let `L` be `C^1` near `x` with `L(x) = 0`,
`grad L(x) != 0`, `D = {L <= 0} ∩ U` forward invariant and `D ⊆ C*_b`. Then

(a) `L(Phi_t x) = 0` for all `t >= 0`; and
(b) `grad Delta(x)` is parallel to `grad L(x)`.

*Proof.* Near `x`, `C*_b = {Delta >= 0}` (sigma1 Lemma 1(e) and S-N16). `D ⊆ C*_b` and
`x in closure(D)`, so `{L = 0} = boundary(D) ⊆ C*_b`; hence `Delta >= 0` on `{L = 0}` with
`Delta(x) = 0`. Since `{L = 0}` is a `C^1` hypersurface through `x`, the restriction
`Delta | {L = 0}` has a minimum `0` at `x`, so `dDelta(x)` vanishes on `T_x{L = 0} = ker dL(x)`.
A linear functional vanishing on the kernel of a nonzero one is a multiple of it. (a) is
Theorem E. QED

**The new ordering: `Q => Q1`.** A barrier of the form Q is a rational `x` in `Z_b` together with
`L`. But a state of `Z_b` with `R > b` is itself a P state (its orbit is a zero-speed escape), so
`Z_b ∩ Q ⊆ P ∩ Q`. **So the existence of a barrier in the form Q forces `P ∩ Q != empty`, which is
Q1 (a rational start of kind P exists).** A negative answer to Q1 makes Q vacuous; there is then
nothing for Q to certify. This is new and it orders the two questions rather than leaving them
parallel.

**What Lemma T gives, and what it does not.**

* It gives the forced vanishing and the tangency: the orbit lies on the Q-invariant variety
  `V(I_{k0})` of the Darboux device, and `grad Delta(x) || grad L(x)`.
* It does **not** give `{L = 0} = W_loc` near `x`: `{L = 0}` carries the orbit (a curve, of
  codimension `n-2` in `{L = 0}`), and `Delta >= 0` holds on `{L = 0}` only with equality on the
  orbit. So t2 Theorem 7, which rules out an invariant hypersurface carrying an open `n-2`-piece
  of `A_P`, does **not** close Q. The barrier's `{L = 0}` carries a one-parameter orbit, not an
  open piece. This is the first pass's reading, kept and confirmed with S-J1 now proved.
* **The reduction.** Q is equivalent to: there is a rational `x` in `Z_b` and a Q-invariant
  variety `V` through `x`, with a one-sided region `D` between `V` and `C*_b` that is forward
  invariant and inside `C*_b`. By Lemma T this is the L5' datum (an invariant Q-variety through a
  P point) **plus** the one-sidedness inside `C*_b`. Both halves are open, and the whole thing
  presupposes Q1.

## 7. Q1 and Q2

**Q1.** Does kind P have a rational start, `Z_b ∩ Q != empty`? The f3-style predicate route is
**blocked**: P is Zariski dense in `M` (Prop 7 of L5'), so no Q-polynomial vanishes on all of P
and no congruence can exclude it. Q1 is a Diophantine statement about the specific critical speed
`v*`, not a polynomial equation. By section 6 it is the gate in front of Q: Q implies Q1. Open.

**Q2.** For a rational `x` in P, is `dim V_x <= n-3`, with `V_x` near `x` inside P? By t2
Theorem 5 and Corollary 5.1, `2 <= dim V_x` always, and a P witness needs `dim V_x <= n-3` with an
open piece of `V_x` inside `A_P`. By the rank loci `V_x` is the level of the intrinsic ideals
`I(y)`. Open. `Q1`, `Q2` and the equivalent barrier form Q are the exact residue of T3 for kind P
at a rational start; none is closed here.

## 8. Coverage: the precise obstruction this leaf can state

T3 needs a sound, complete verifier. The result this leaf can state, now with S-J1 proved, is a
**precise obstruction for one named class of verifiers**:

**Theorem (open-verifier obstruction; sigma1 Theorem B with S-J1).** Assume S-N16, S-FAM, CONT,
NOHIT, and S-J1. Let `x` in `Z_b` with `R(x) > b`. Then no **open** acceptance set `S` (a
validated enclosure over a box plus a comparison `R >= b for all t >= T`) contains `x` and forces
`R >= b for all later time`. The nearby turning states `v* - delta` exist by S-N16; by S-J1
(sigma1 Lemma 1(b)) each falls back to `R = b` in finite time; they approach `x` by CONT.

Consequence: any verifier that certifies a P start must use the exact arithmetic of the rational
input, not a continuous enclosure. No **undecidability reduction** to rational starts is found.
Whether T3 holds for P is the pair `Q1` (section 7) and `Q2`; the coverage core (CORE-c4-t3)
records the same.

## 9. The lifted Sitnikov model at e = 0 (retained)

The model: two primaries of mass 1/2 on a Kepler ellipse, a third body on the axis. At `e = 0` the
far coordinate `z` obeys `z'' = -z/(z^2+1/4)^{3/2}`; with `s = 1/sqrt(z^2+1/4)` the field is
polynomial, `z' = v`, `v' = -z s^3`, `s' = -s^3 z v`. Exact checks (program, part D):

* `l = v^2 - 2 s` is a **first integral** (`X l = 0`): the Lie chain stops at `k = 0` and `(l)` is
  closed under `X`, a Q-invariant algebraic hypersurface.
* `g = s^2 (z^2 + 1/4) - 1` is a Darboux polynomial: `X g = -2 s^2 z v g`, so `g = 0` holds for
  all time (`s rho = 1`).
* On `l = 0`, `g = 0`: `v^4 (4 z^2 + 1) = 16`, a Fermat quartic.
* A finite exact search over rational `(z, v)`, `|v| <= 4`, denominator `<= 30`, finds only
  `(0, 2)`: the small rational points of the quartic are the two axis points.

**Theorem (model, conditional on Fermat).** At `e = 0` the only rational points of the parabolic
set are `(0, +-2)`, so `Z_b ∩ Q = empty` for every `b > 0`. The descent: `v = p/q` in lowest terms
gives `u^2 + p^4 = (2q)^4` with `u = 2 z p^2`; Fermat (`x^4 - y^4 = w^2` has no positive solution,
named sorry) forces `u = 0`, so `z = 0`, `p = 2q`, `q = 1`, `v = 2`. Hence the barrier form Q has a
**realisable** polynomial barrier at `e = 0` (`L = 2 s - v^2`) yet **no rational start to attach
it to**: Q is vacuous there exactly because Q1 fails. This is the f3-style exclusion, and it works
only because `e = 0` is integrable. The c4-t3-s3-l3 leaf shows the coincidence does not persist:
`v_0(e) = 2 + c e + O(e^2)`, `7/12 <= c <= 17/12`, so the arithmetic core for `e > 0` is the
Mahler-type question N7.

This is a model, not the three-body field; it is labelled evidence plus the exact checks.

## 10. Sorries, joins, sources

**The 11 sorries** (all "open work", none a disguised case of a proved lemma):

| name | content | kind |
| --- | --- | --- |
| `q_p_parabolic_infinity_has_a_connected_analytic_hypersurface` | Q_P: `W_loc` connected analytic hypersurface of `M` | quoted, not read |
| `q_t_the_transverse_homoclinic_gives_infinitely_many_sheets` | Q_T: transverse homoclinic, `C^1` sheets | quoted, not read |
| `s_n16_the_turn_fast_dichotomy_at_every_section` | S-N16 = H16: critical speed `v*` | note 16, under review |
| `s_fam_orbits_in_the_corridor_stay_in_the_compact_family` | S-FAM: compact-family containment | not checked |
| `the_gradient_of_delta_is_nonzero_along_the_level` | `grad_{Sigma_S} Delta(x) != 0`, the input of S-M | open |
| `s_m_the_energy_level_version_of_theorem_b` | S-M: open sets in `M` miss `Z_b` | open |
| `the_barrier_forces_the_orbit_onto_an_invariant_q_variety` | Theorem E: `L(orbit) = 0`, orbit on a Q-variety | open |
| `q_barrier_has_a_rational_start_in_z_b_whose_lie_chain_stops` | Q: rational P start with a one-sided barrier | open |
| `q1_a_rational_start_of_kind_p_exists` | Q1: a rational P start | open |
| `q2_the_orbit_variety_of_a_rational_p_start_is_thin` | Q2: `dim V_x <= n-3` | open |
| `the_fermat_quartic_has_no_positive_integer_solution` | Fermat `x^4 - y^4 = w^2` | textbook, not read |

Note: S-J1 is **not** in this list. Its former sorry, `the_tidal_and_spin_bounds_give_the_radial_bound`,
is discharged by the part-A chain.

**Checked without sorry** (program, exact rationals): the S-J1 chain (the angular-momentum split,
the relative-acceleration identity, the kinetic-energy split, the single-pull triangle bound, the
geometric pull bound, the `0.38` constant, the pair-spin bound, the centrifugal bound, the final
combination); the corridor derivative and the finite fall-back time; the Darboux identity, the
first integral, and the saddle rate identity; the model Fermat-quartic identity, the finite
rational search, and the one-sided invariant barrier.

**Joins made by reading** (no program checks them):

* **J-L5'.** Definitions, Theorems 1 and 5, Corollary 5.1, Theorems 7 and 8, Proposition 7, and
  the questions Q1, Q2 of the L5' leaf, read as written.
* **J-t2.** t2 Theorems 5, 7, 8, Corollary 5.1 (read as statements): `2 <= dim V_x <= n-3`, the
  relative P-neighbourhood, and the two thinness statements.
* **J-sigma.** The sigma1 leaf's Lemma 1, Theorems A to E, Corollary E.1 (read): the corridor
  split `C*_b = O_b |_| Z_b`, the open-verifier Theorem B, the strict-barrier Theorem E, and the
  Darboux device.
* **J-SJ1.** The S-J1 assembly: the definition of the Jacobi coordinates; conservation of `L`;
  the NOHIT energy bound `KE <= K`; and the combination of the checked steps into Theorem S-J1.
* **J-fam.** H16 / S-N16 and the compact family (note 16, a hand proof under review), and S-FAM.
* **J-level.** `M` is the level of all classical integrals, `dim M = n - 1` (L5' section 0(b)).

**Sources and read status.**

| Source | Status |
| --- | --- |
| `r2-g9-t3-parabolic-witness-L5prime.md`, `r2-g9-t3-parabolic-sigma1-via-limit-binary.md`, `t2-finite-checkability-of-witnesses.md` | **read** |
| `CORE-c4-t3.md`, `c4-t3-s1-l3`, `c4-t3-s3-l3`, `c4-t3-s3-l4` | **read** |
| `b4-t-termination-b4-exact-parabolic-finite-witness.md`, `b4-x-integration-parabolic-geometry.md`, `b4-p-parabolic-b1-stable-manifold-and-integral-structure.md` | **read** |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` | **read** |
| note 5 section 4 (the radial bound) | **read** (this pass; the tidal and spin estimates are now proved) |
| note 16 (the radial graph and the dichotomy) | read only through p1 and the sigma1 leaf, **not** in the original |
| McGehee 1973; Robinson 1984; Baldoma, Fontich, Martin (Q_P) | **quoted, not read** |
| Moeckel 2007; Guardia, Martin, Paradela, Seara 2022 (Q_T) | **quoted, not read** |
| Fermat's quartic descent; Herman (ICM 1998) | named, **not read** |

Nothing rests on an unread source: each load-bearing one is a named `sorry`.

## 11. Verdict

* **Proved (up to named hand joins).** **S-J1** (the centerpiece), plus the corridor and fall-back
  arithmetic, the Darboux/Lie-chain device, the barrier tangent geometry (Lemma T), and the model
  first integral and the model exclusion at `e = 0`.
* **Decided in the model only.** At `e = 0` the barrier form Q is vacuous (no rational P start);
  for `e > 0` it is the Mahler-type question N7.
* **Open (recorded, not proved).** Q_P, Q_T, S-N16, S-FAM, S-M, Q, Q1, Q2, and the inputs of the
  open-verifier obstruction other than S-J1 (S-N16, S-FAM, CONT), and reduced Herman.
* **New logical structure.** `Q => Q1`: the barrier question presupposes a rational P start.
* **Strict closure.** `strict_closed = false`. Eight of the nine sub-questions are open or quoted;
  there are read-only joins (J-L5', J-t2, J-sigma, J-SJ1, J-fam, J-level); the Fermat descent is a
  sorry. S-J1 alone is fully shown. The refuted parents are kept open, not closed.
