# b4-r-return-regularized-omega-limit: the regularised omega-limit set and H_I

Serves node R and M0 of `LEAF_B.md`. Covers residual **r-return-r19**
("omega-limit H_I"), which is all of section 6 of
[s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md). Kind: new math.
Program: [b4-r-return-regularized-omega-limit.chem.py](b4-r-return-regularized-omega-limit.chem.py).

**Status: reduced.** The elementary pieces are proved (sections 2, 5, 6, 7). The
all-time floor `H_I` and the existence question `(c')` are not proved; section 4
shows why the elementary route of Lemma 3 cannot reach `H_I`, and states the exact
missing step. `strict_closed` is **false**: two textbook inputs are named `sorry`s,
`H_I` is not derived, and `(c')` is open.

## 0. Sources and joins

Read in this pass: `s2-compact-tail-omega-limit.md` (all),
`m0-tail-spin-floor.md` (all), `CORE-c5-s2tail.md` (all),
`r2-g3-s2-inertia-section.md` (all), `b4-r-return-tail-calculus.md` (all),
`LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md`,
`ROUND2.md` (the summary and status tables). The identities of sections 2 and 3 are
re-derived here, not quoted from those files.

Quoted, **not read**: Sundman 1912 (total collision needs `L = 0`, and its strong
form that `L != 0` forbids total collision); Levi-Civita and KS regularisation of
binary collision; McGehee compactification; Liouville's theorem; Poincare
recurrence; Painleve's theorem; the standard omega-limit facts. Nothing rests on
these except the two named `sorry`s that say so. No paper was read. No float run is
used; the numbers in section 4 are exact rationals.

Joins made by reading (no program checks them):

- **J1.** Sections 1, 4, 5, 6, 7 are hand proof. The program checks only the scalar
  algebra of sections 2, 3, 4 and 7.
- **J2.** The step `|L|^2 + (I'/2)^2 <= 2 I T` (Sundman) is used in space; the
  program checks the weighted Cauchy-Schwarz form `(nqu + fYV)^2 <= (nq^2 +
  fY^2)(nu^2 + fV^2)` and `(q.v)^2 + (q x v)^2 = |q|^2|v|^2` in the plane.
- **J3.** The regularised space and the time change are quoted (section 1, `sorry`).
- **J4.** The compactness of `K = {I >= c, R <= S1}` in the regularised space is a
  hand join (section 5), standard, not written out; it is what the regularisation is
  for.
- **J5.** `H_I` is quoted from the strong form of Sundman's theorem (section 4,
  `sorry`). It is **not** proved here.

## 1. Setting

`G = 1`, masses `m_i > 0`, `M = m1 + m2 + m3`, centre of mass at rest. `T` kinetic
energy, `U = sum_{i<j} m_i m_j / r_ij`, energy `E = T - U < 0`, `W = -E > 0`. `L`
the angular momentum vector, `L^2 = |L|^2`. `I = sum m_i |x_i|^2`. `R = max_{i<j}
r_ij`, `g = min_{i<j} r_ij`. The flow is `x(t)`.

**Standing hypotheses (S).** Exact rational start; `E < 0`; `L != 0`; the orbit is
bounded, `R(t) <= S1` for all `t >= 0`; the orbit is collision-free, `g(t) > 0` for
all `t >= 0`. No gap floor `g >= d` is assumed.

`X` is the phase space regularised at binary collisions, with triple collision
removed; `Z` is the set of binary-collision states in `X`. `phi_s` is the flow in
the regularised time `s`. `Omega` is the omega-limit set of the orbit in `X`.

The two things this leaf is asked to settle are:

> **H_I.** `inf_{t>=0} I(t) > 0` under (S).
>
> **(c').** There is an orbit satisfying (S) with `liminf_t g(t) = 0`, or there is
  none.

## 2. The inertia identity and the Sundman slack (proved)

**Lemma 2.1 (Lagrange-Jacobi).** `I'' = 2T - 2W` exactly.

Proof. Newton gives `I'' = 4T + 2 sum_i x_i . F_i`, and for one pair the two terms
of `sum_i x_i . F_i` sum to `- m_i m_j / r_ij` (program, `euler_step_for_one_pair`
in `r2-g3-s2-inertia-section`; recomputed here as `inertia_second_derivative_
is_two_T_minus_two_W`). So `sum_i x_i . F_i = -U` and `I'' = 4T - 2U`. With
`T = E + U = U - W`, this is `I'' = 2T - 2W`. QED

**Lemma 2.2 (Sundman slack).** For all `t`:

    |L|^2 + (I'/2)^2 <= 2 I T = I (I'' + 2W).                                   (2.1)

Proof. `L = sum m_i x_i x v_i` and `I'/2 = sum m_i x_i . v_i`; these are the sum
of the vectors `(x_i x v_i, x_i . v_i)` over `i`, so by Minkowski and the Lagrange
identity `|x x v|^2 + (x.v)^2 = |x|^2|v|^2`,

    |L|^2 + (I'/2)^2 <= (sum m_i |x_i||v_i|)^2 <= (sum m_i |x_i|^2)(sum m_i
    |v_i|^2) = I * 2T.

J2. QED

Multiplying (2.1) by `I` and using `2T = I'' + 2W` gives, for every `t`,

    I I'' >= |L|^2 + I'^2/4 - 2 W I.                                            (2.2)

On the level `{I <= I0 := |L|^2/(4W)}` the last term is at most `|L|^2/2`, so

    I I'' >= |L|^2/2 + I'^2/4   on  {I <= I0}.                                  (2.3)

Dividing (2.2) by `I > 0`:

    I'' >= |L|^2/I - 2 W,   and   I'' >= 2 W   on  {I <= I0}.                   (2.4)

(The second is the program's `uniform_convexity_below_the_spin_threshold`.) So `I`
is **uniformly strictly convex** (curvature at least `2W`) on `{I <= I0}`.

## 3. The dip calculus (proved)

On `{I <= I0}` put `u = I^{3/4}`. From (2.3),

    u'' = (3/4) I^{-5/4} (I I'' - I'^2/4) >= k u^{-5/3},   k = 3|L|^2/8 > 0.     (3.1)

(program: `i_to_the_three_quarters_is_convex_when_i_i2_beats_a_quarter_of_i1_
squared`.) Hence the energy-like sum

    H_d = u'^2/2 + (3k/2) u^{-2/3}

has `H_d' = u'(u'' - k u^{-5/3}) <= 0` on a descent `u' < 0`. Let a **dip** be a
maximal interval on which `I < I0`, with entry time `a` (`I(a) = I0`, `I' < 0`) and
bottom `t_m` (`I' = 0`). Then

**Lemma 3.1 (dip depth).** `I(t_m) >= I0 / (1 + M^2/(2|L|^2))^2`, where `M` bounds
`|I'|` at the entry `a` of this dip.

Proof. At the bottom `H_d = (3k/2) u(t_m)^{-2/3}`, and at entry `H_d = (3/4)^2
I0^{-1/2} M^2/2 + (3k/2) I0^{-1/2}`. `H_d(t_m) <= H_d(a)` and `u^{-2/3} =
I^{-1/2}` give `I(t_m)^{-1/2} <= I0^{-1/2}(1 + M^2/(2|L|^2))`. QED
(program: `dip_depth_bound_from_the_decreasing_energy_like_sum`.)

**Lemma 3.2 (dip width).** A dip with `I'' >= c > 0` has half-width at most
`sqrt(I0/c)`; with `c = 2W`, at most `|L|/(2W)`.

Proof. `I(t) >= I(t_m) + (c/2)(t - t_m)^2` at the bottom, and `I(entry) = I0`.
QED (program: `the_dip_half_width_is_at_most_the_quadratic_estimate`.)

Two immediate consequences separate the cases.

**Lemma 3.3 (no infinite stay below I0).** It is impossible that `I(t) < I0` for
all `t` in some `[T, infinity)`.

Proof. If so, `I'' >= 2W > 0` throughout (2.4), so `I(t) >= I(T) + I'(T)(t-T) +
W(t-T)^2 -> +infinity`, contradicting `R <= S1`, hence `I <= M S1^2` bounded. QED

So under (S) either `I(t) >= I0` for all large `t` (then `inf I >= I0 > 0` and `H_I`
holds with no hypothesis), or the orbit crosses `I0` downward infinitely often, with
dips of width at most `|L|/(2W)`.

## 4. H_I: the reduction, and why the elementary route fails

**Lemma 4.1 (Lemma-3 route).** If `|I'|` at every downward entry to `{I < I0}` is
bounded by one constant `M`, then `H_I` holds, with `inf I >= I0/(1+M^2/(2|L|^2))^2
> 0`.

Proof. By Lemma 3.1 every dip has bottom above that value; by Lemma 3.3 the orbit is
not eventually below `I0`; outside the dips `I >= I0`. QED

So `H_I` follows from (EB): *a uniform bound on `|I'|` at downward entries to
`{I < I0}`.* The task asks for (EB), or an equivalent lower bound for `I`.

**(EB) is not forced by (S).** The crude bound is `|I'| <= 2 sqrt(I T)` at `I = I0`,
and `T` is not bounded at the level `{I = I0}`. Use Jacobi variables: with `q = x2 -
x1`, `Y = x3 - (m1 x1 + m2 x2)/m`, `m = m1 + m2`, `n = m1 m2/m`, `f = m m3/M`,

    I = n |q|^2 + f |Y|^2,   I' = 2 ( n q.u + f Y.V ).                          (4.1)

Fix `I0 > 0` and put `|q| = eps`. Choose the outer distance by `f |Y|^2 = I0 - n
eps^2` (so `I = I0`). The outer kinetic energy `2 T_out = f |V|^2` is a free
parameter of the state. Then

    |I'|/2 >= f |Y| |V| - n |q| |u| = sqrt(2 T_out (I0 - n eps^2)) - n eps |u|,

using `(f|Y||V|)^2 = 2 T_out (I0 - n eps^2)` (program: `outer_contribution_squared
_is_two_outer_kinetic_energy_times_the_outer_inertia`) and the bound `n^2 eps^2 u^2
<= 2 n eps^2 T + 2 n m1 m2 eps`, so `n eps |u| <= sqrt(2 n eps m1 m2 + 2 n eps^2
T)` (program: `tight_pair_inner_contribution_is_bounded_by_the_root_of_q`). The
inner term tends to `0` as `eps -> 0`. The outer term is `sqrt(2 T_out (I0 - n
eps^2))`. Take `T_out = m1 m2 / eps` (the state where the tight pair releases its
binding energy into the outer body). Then

    2 T_out (I0 - n eps^2) = 2 m1 m2 (I0 - n eps^2)/eps -> +infinity  (eps -> 0),

so `|I'|` at the state `{I = I0}` grows without bound. The program checks the
divergence at an exact rational sample (`entry_speed_grows_when_the_outer_body_
carries_the_tight_pair_energy`, with `m1 = m2 = I0 = n = 1`, `eps = 1/64`: the
value exceeds `100`). All these states have `R` bounded (`|Y|` and the bodies are
`O(1)` when `eps` is small). So no bound on `|I'|` on `{I = I0}` follows from the
size bound, the energy or the angular momentum alone.

This does **not** say that an actual orbit attains such a state *at a downward
entry*: a genuine entry is a crossing of the level, and energy conservation along
the orbit may force the outer energy to be small at the crossing. But it shows that
the crude state-level bound is unavailable, and I found no orbit-level argument that
recovers (EB). Therefore Lemma 4.1 does not close `H_I`.

**Where `H_I` really lives.** The states above are *a tight inner pair with an
energetic third body at the same `I = I0`*: exactly a close encounter seen at the
section. Their regularisation is the whole point of `X`. The standard strong form of
Sundman's theorem, or the McGehee blow-up where the centrifugal term `|L|^2/(2I)`
dominates, rules out `I -> 0` when `L != 0`. I have not read those sources. So:

> **`H_I` is a named `sorry`** (`total_collision_needs_zero_angular_momentum`),
> quoted from the strong form of Sundman's theorem / McGehee. It is **not** proved
> here. The reduction of Lemma 4.1 is the honest elementary statement, and section 4
> shows its hypothesis (EB) is not available.

Not proved here: that `H_I` holds; that it fails; that any orbit realises the states
of (4.1) as entries. No node is closed.

## 5. Compactness and invariance of `Omega` (proved, conditional on H_I)

Assume (S) and `H_I`, with `inf I >= c > 0`.

**Theorem 5.1.** The orbit is contained in the compact set `K = {I >= c, R <= S1,
E = E0}` of the regularised space `X`. Consequently `Omega` is nonempty, compact,
invariant under `phi_s`, and `dist(x(t), Omega) -> 0`.

Proof. Positions are bounded (`R <= S1`) and `I >= c` excludes total collision, so
`K` is closed and bounded in `X`; it is compact (J3, J4: `X` is metrisable and the
regularised coordinates are bounded on `K`, which is the content of the
regularisation). The orbit stays in `K`. The omega-limit facts for a flow in a
compact metric space give the rest: `Omega = intersection over t of closure{x(s): s
>= t}` is nonempty (by compactness, limits of a sequence `t_n -> infinity`),
compact (closed in `K`), invariant, and `dist(x(t), Omega) -> 0` (J1). QED

This discharges the leaf's Proposition 1 and 2 **given `H_I`**. Without `H_I`,
`Omega` in `X` need not be compact: it may meet the triple-collision end, which is
not in `X`.

## 6. `(c')` and the finite-prefix / all-time split (the equivalence is proved)

**Theorem 6.1 (the leaf's (c)).** `Omega` meets `Z` iff `liminf_t g(t) = 0`.

Proof. (`<=`) If `g(t_n) -> 0`, compactness of `K` (Theorem 5.1) gives a subsequence
`x(t_{n_k}) -> p in Omega`, and `g` continuous with `g(t_{n_k}) -> 0` gives `g(p) =
0`, so `p in Z`. (`=>`) If `p in Omega cap Z`, then `p = lim x(t_n)`, and `g`
continuous with `g(p) = 0` gives `g(t_n) -> 0`. QED

So `(c')` is exactly: *does some orbit under (S) have an omega-limit set meeting
`Z`?* This is the three-body form of "approach a collision without reaching it". It
is **open**; I offer no construction and no exclusion.

- The restricted (Sitnikov) model realises `(c')`: the third (massless) body crosses
  the primaries' plane at points converging to a primary. That is a restricted model,
  not the full three-body problem, and nothing transfers as a proof. Quoted, not
  read.
- Equivalently, by Theorem 6.1, `(c')` asks whether `liminf g = 0` is possible with
  no hit. The leaf's Proposition 4 gives only that `Omega` off `Z` implies a floor
  `inf g > 0`, with a value not computable from any finite segment.

> **`(c')` is a named `sorry`** (`existence_for_c_prime`): an open existence
> question, not a step of a proof.

**Finite prefix versus all-time floor.** The statement "`g(t) >= d` for all `t >=
t0`" is `Pi^0_1`. A finite computation over `[t0, T]` shows the floor on the
prefix only; it can never show the all-time floor, and it can never certify `(c')`.
The only finite data that can carry the all-time floor is a **forward-invariant set**
`N` with `N` inside `{g >= d}` and `x(t0) in N` (the leaf's Theorem B). This
separates the two questions cleanly:

- a **finite-prefix dip** below `d` is decided in finite time (a witness);
- the **all-time floor** `inf g >= d` is a `Pi^0_1` property whose only finite
  certificate is an inductive invariant.

An argument that only inspects `Omega` reaches the all-time floor only through such
an invariant; "the orbit is close to a safe `Omega`" is not enough, because
`dist(x(t), Omega) -> 0` is not monotone and `Omega` need not be stable (section 7).

## 7. Forward stability: an exact counterexample and the replacement certificate

The naive reading of Theorem 5.1 -- "`Omega` compact and invariant and `dist(x(t),
Omega) -> 0`, so the orbit is eventually trapped in a neighbourhood of a safe set"
-- is **false**.

**Counterexample 7.1 (exact, rational).** On the line take the flow `x' = x^2`. The
fixed point `0` is compact and invariant. The orbit `x(t) = x0/(1 - x0 t)` with `x0
< 0` satisfies `x(t) -> 0` as `t -> infinity`, so `Omega = {0}` and `dist(x(t),
Omega) -> 0`. But `0` is **not stable**: for every `eps > 0` the start `x0 = eps/2 >
0` has orbit `x(t) = x0/(1 - x0 t)`, which grows and leaves every bounded set at the
finite time `1/x0 = 2/eps` (program:
`the_squared_flow_zero_is_not_stable_when_x0_is_positive`,
`the_squared_flow_zero_is_reached_from_below`). So an orbit can converge to a compact
invariant set while arbitrarily near starts escape.

The same happens in the three-body setting: the leaf's own example is an orbit that
starts at `g = 2d`, passes a bad window in the middle, and then converges to a good
fixed point; `Omega` lies in the good set but the intermediate window dips below `d`.

**Replacement certificate.** Forward stability is replaced by a **forward-invariant
set**: to certify the floor `(S1, d)` for `x0` the finite data must name a closed
`N` with `phi_t(N) subset N` for `t >= 0` and `N subset {g >= d}`, containing the
state at some `t0` (this is Theorem B of the s2 leaf, restated). The tautology `N =
closure(forward orbit)` is not finitely given and is not a certificate. A robust
(open-box) certificate forces `N` to be the closure of an open set, invariant in
both time directions, hence to have a safe past (Corollary R1 of the s2 leaf). None
of this supplies `H_I` or `(c')`.

## 8. What is left

1. **`H_I`.** Prove `inf I > 0` under (S), or find (EB): a uniform bound on `|I'|`
   at downward entries to `{I < I0}`. Section 4 shows the state-level bound fails;
   the honest route is the strong Sundman / McGehee total-collision theorem, not
   read. Open.
2. **`(c')`.** Construct a no-hit bounded orbit with `liminf g = 0` (equivalently an
   `Omega` meeting `Z`), or prove none exists. Open.
3. **Regularised measure.** The invariance of the time-changed volume is quoted
   (section 1, J3), not shown.
4. **Compactness in `X`.** The boundedness of the regularised coordinates on
   `{I >= c, R <= S1}` is the hand join J4, not written out.

## 9. Check commands

```sh
uv run chemlean three_bodies/leaves/b4-r-return-regularized-omega-limit.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-regularized-omega-limit.chem.py
```

The first reports 17 theorems, `resting 3 on sorry, 13 on assumptions`. The second
lists exactly the three `sorry`s: `regularised_space_facts`,
`total_collision_needs_zero_angular_momentum` (`H_I`), `existence_for_c_prime`
(`(c')`). The 13 on assumptions are the `given(...)` hypotheses of the scalar
algebra lemmas (positivity of masses, `I`, `W`, and the stated inequalities); the
identities they conclude are also checked at exact samples where they are polynomial.
