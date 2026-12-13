# b4-m2-transfers-omega-limit-and-inertia: the regularised omega-limit set and H_I

Group `m2-transfers` (M2: a change of the nearest binary). Residual id
**m2-transfers-r26** ("omega-limit"), the residual split off by
[B-NONH-AUDIT](B-NONH-AUDIT.md) section 7 line `r23-r29`. Serves nodes **M2**, **S2**
and **M0** of [LEAF_B.md](../../LEAF_B.md). Kind: new math. Program:
[b4-m2-transfers-omega-limit-and-inertia.chem.py](b4-m2-transfers-omega-limit-and-inertia.chem.py)
(23 theorems, 3 named `sorry`s, 19 resting on `given` assumptions; `--sorries` lists
the three).

**Status: reduced.** The exact identities (section 2), the dip calculus (section 3),
the universal potential bound `U >= C'/sqrt(I)` (section 4.2), the entry-speed
reduction and its Case 1 (section 4.4), the omega-limit facts conditional on `H_I`
(section 5), `Omega cap Z iff liminf g = 0` (section 6), the corrected part (b)
(section 7) and the robust-certificate necessity under its correct hypotheses
(section 8) are all proved. `strict_closed` is **false**: three inputs are named
`sorry`s (`regularised_space_facts`, `inertia_stays_away_from_zero` = `H_I`,
`existence_for_c_prime` = `(c')`), and section 4.4 leaves one honest sub-case open.

This leaf **supersedes** the homonymous content of
[s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md) sections 2-6 and of
[b4-r-return-regularized-omega-limit](b4-r-return-regularized-omega-limit.md), for the
`m2-transfers` group. It re-derives their identities and adds the universal bound, the
entry-speed reduction, and the honest hypotheses for Theorem R. The old leaves are not
edited; where they differ, this one is the corrected statement. It is a re-run of the
same obligation and closes no node.

## 0. Sources, joins, and what was read

Read in this pass (all in full): `s2-compact-tail-omega-limit.md`,
`b4-r-return-regularized-omega-limit.md` (+ `.chem.py`), `CORE-c5-s2tail.md`,
`r2-g3-s2-inertia-section.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`,
`ROUND2.md`, `B-NONH-AUDIT.md` (section 7), `b4-m2-transfers-jacobi-chart-and-energy.md`,
`b4-m2-transfers-orbit-level-carry.md`, `b4-m2-transfers-dwell-and-reentry-interface.md`,
`chemlean docs/specs/language.md`. The identities of sections 2-4 are re-derived here,
not quoted.

Quoted, **not read** (nothing rests on them except the named `sorry`s): Sundman 1912
(total collision needs `L = 0`; total collision is reached in finite time);
Levi-Civita/KS regularisation of binary collision; the McGehee blow-up at triple
collision; Liouville's theorem; Poincare recurrence; Painleve's theorem; the standard
omega-limit facts for a flow on a compact metric space. No paper was read. No float run
is used; every number in the program is an exact rational.

Joins made by reading, that no program checks:

- **J1.** Sections 1, 5, 6, 7, 8 are hand proof. The program checks only scalar algebra
  (sections 2, 3, 4, 8).
- **J2.** `|L|^2 + (I'/2)^2 <= 2 I T` (Sundman) is used in space; the program checks the
  planar scalar identity `(q.v)^2 + (q x v)^2 = |q|^2|v|^2` and the weighted
  Cauchy-Schwarz step separately.
- **J3.** The regularised space, the time change, and the invariance of the
  time-changed volume are quoted (section 1, `sorry regularised_space_facts`).
- **J4.** The compactness of `K = {I >= c, R <= S1}` in the regularised space is the
  standard hand join; it is what the regularisation is for.
- **J5.** `H_I` is quoted from the strong form of Sundman / McGehee (section 4.5,
  `sorry inertia_stays_away_from_zero`). It is **not** proved here. Section 4 is the
  honest reduction.
- **J6.** The `m2-transfers` reader: `I` is chart-independent (`I = sum m_i |x_i|^2`),
  so a change of nearest pair does **not** change `I`. This is the one place the M2
  context enters; it is a definition, not a theorem.

## 1. Setting and the two questions

`G = 1`, masses `m_i > 0`, `M = m1 + m2 + m3`, centre of mass at rest. `T` kinetic
energy, `U = sum_{i<j} m_i m_j / r_ij`, energy `E = T - U < 0`, `W = -E > 0`. `L` the
angular momentum vector, `L^2 = |L|^2 != 0`. `I = sum m_i |x_i|^2` (about the centre of
mass; chart-independent, J6). `R = max_{i<j} r_ij`, `g = min_{i<j} r_ij`. Flow `x(t)`.

**Standing hypotheses (S).** Exact rational start; `E < 0`; `L != 0`; the orbit is
bounded, `R(t) <= S1` for all `t >= 0`; the orbit is collision-free (no hit), `g(t) > 0`
for all `t >= 0`. No gap floor `g >= d` is assumed.

`X` is the phase space regularised at binary collisions with triple collision removed
(`sorry regularised_space_facts`); `Z` is the set of binary-collision states in `X`;
`phi_s` is the flow in the regularised time `s`; `Omega` is the omega-limit set of the
orbit in `X`. Put `I0 = L^2 / (4W)` (the spin threshold).

The two things the leaf is asked to settle:

> **H_I.** `inf_{t>=0} I(t) > 0` under (S).
>
> **(c').** There is an orbit satisfying (S) with `liminf_t g(t) = 0`, or there is none.

## 2. The exact identities (proved)

**Lemma 2.1 (Lagrange-Jacobi).** `I'' = 4T - 2U = 2T - 2W`.

Proof. Newton gives `I'' = 4T + 2 sum_i x_i . F_i`, and for one pair the two terms of
`sum_i x_i . F_i` sum to `- m_i m_j / r_ij`, so `sum_i x_i . F_i = -U` and `I'' = 4T - 2U`.
With `T = E + U = U - W`, this is `I'' = 2T - 2W`, and `I'' = 4E + 2U`. QED
(program: `inertia_second_derivative_is_two_T_minus_two_W`,
`the_energy_identity_for_the_second_derivative`).

**Lemma 2.2 (Sundman slack).** For all `t`: `|L|^2 + (I'/2)^2 <= 2 I T = I (I'' + 2W)`.

Proof. `L = sum m_i x_i x v_i` and `I'/2 = sum m_i x_i . v_i`; by Minkowski and
`|x x v|^2 + (x.v)^2 = |x|^2|v|^2`, both the cross and dot parts are bounded by
`(sum m_i |x_i||v_i|)^2 <= I * 2T`. J2, program `sundman_slack_gives_the_lower_bound`.
QED

Multiplying by `I > 0` and using `2T = I'' + 2W`:

    I I'' >= L^2 + I'^2/4 - 2 W I  for all t;  and, on {I <= I0},
    I I'' >= L^2/2 + I'^2/4,   I'' >= 2 W.                                      (2.1)

(The second is `half_spin_term_on_a_small_I`, `uniform_convexity_below_the_spin_threshold`.)
So `I` is **uniformly strictly convex** (curvature at least `2W`) on `{I <= I0}`.

## 3. The dip calculus (proved)

On `{I <= I0}` put `u = I^{3/4}`. From (2.1),

    u'' = (3/4) I^{-5/4} (I I'' - I'^2/4) >= k u^{-5/3},   k = 3L^2/8 > 0.         (3.1)

(program `i_to_the_three_quarters_is_convex_when_I_I2_beats_a_quarter_of_I1_squared`.)
Hence the energy-like sum `H_d = u'^2/2 + (3k/2) u^{-2/3}` has, on a descent `u' < 0`,
`H_d' = u'(u'' - k u^{-5/3}) <= 0`. A **dip** is a maximal interval with `I < I0`,
entry at `I = I0` (`I' < 0`), bottom where `I' = 0`.

**Lemma 3.1 (dip depth).** `I(t_m) >= I0 / (1 + M^2/(2L^2))^2`, where `M` bounds `|I'|`
at the entry. Proof: `H_d(t_m) <= H_d(entry)` with `H_d(t_m) = (3k/2) u(t_m)^{-2/3}` and
`H_d(entry) = (3/4)^2 I0^{-1/2} M^2/2 + (3k/2) I0^{-1/2}`; `u^{-2/3} = I^{-1/2}`.
QED (program `dip_depth_bound_from_the_decreasing_energy_like_sum`.)

**Lemma 3.2 (dip width).** A dip with `I'' >= c > 0` has half-width at most
`sqrt(I0/c)`; with `c = 2W`, at most `L/(2W)`. Proof: `I(t) >= I(t_m) + (c/2)(t-t_m)^2`
at the bottom and `I(entry) = I0`. QED (`the_dip_half_width_is_at_most_the_quadratic_estimate`.)

**Lemma 3.3 (no infinite stay below I0).** It is impossible that `I(t) < I0` for all `t`
in some `[T, infinity)`. Proof: there `I'' >= 2W > 0`, so `I(T+s) >= I(T) + I'(T)s +
W s^2 -> +infinity`, contradicting `I <= M S1^2` bounded. QED
(`the_quadratic_drag_eventually_beats_a_linear_drag`.)

So under (S): either `I(t) >= I0` for all large `t` (then `inf I >= I0 > 0`, `H_I` with
no hypothesis), or the orbit crosses `I0` downward infinitely often, each dip of width
at most `L/(2W)`.

## 4. H_I: the reduction, the universal bound, and the two routes

### 4.1 Route (EB): a uniform entry-speed bound

**Lemma 4.1 (Lemma-3 route).** If `|I'|` at every downward entry to `{I < I0}` is bounded
by one constant `M`, then `H_I` holds, with `inf I >= I0/(1+M^2/(2L^2))^2 > 0`.
Proof: Lemma 3.1 bounds every dip below; Lemma 3.3 rules out an eventual stay below
`I0`; outside the dips `I >= I0`. QED

So `H_I` follows from **(EB)**: a uniform bound on `|I'|` at downward entries. The crude
state-level bound is `|I'| <= 2 sqrt(2 I0 T)` at `I = I0`, and it is exactly the
potential `U` (equivalently `T = E + U`) at the entry that is not controlled. We
therefore (a) obtain a self-contained lower bound for `U` in terms of `I` (4.2),
(b) show the state-level bound still fails (4.3), and (c) reduce (EB) to one sub-case
(4.4).

### 4.2 The universal potential bound `U >= C'/sqrt(I)` (proved, new here)

**Lemma 4.2.** For every configuration, `r_ij <= sqrt(I) (1/sqrt(m_i) + 1/sqrt(m_j))`,
hence

    U >= C' / sqrt(I),   C' = sum_{i<j} (m_i m_j)^{3/2} / (sqrt(m_i) + sqrt(m_j)) > 0.

Proof. `I = sum m_k |x_k|^2 >= m_i |x_i|^2` gives `|x_i| <= sqrt(I/m_i)`, so with
`si = sqrt(m_i)`, `sI = sqrt(I)`: `|x_i| si <= sI` (program
`the_body_distance_bound_from_the_moment_of_inertia`). Then
`r_ij <= |x_i| + |x_j| <= sI (1/si + 1/sj)`, i.e. `r_ij si sj <= sI (si + sj)`
(`the_gap_is_bounded_by_root_I_times_the_mass_constant`). Hence
`m_i m_j / r_ij = si^2 sj^2 / r_ij >= si^3 sj^3 / (sI (si+sj))`
(`the_pair_potential_term_is_at_least_the_mass_over_root_I`). Summing over pairs gives
`U >= C'/sI`. QED

This is elementary and self-contained; the program checks the two algebraic steps.
Combining Lemma 2.1 (`I'' = 4E + 2U`) with Lemma 4.2 gives the **universal convexity
floor**

    I'' >= 4E + 2 C' / sqrt(I)  for all t                                     (4.1)

(program `the_universal_lower_bound_on_the_second_derivative`).

### 4.3 What (4.1) gives, and why it does not by itself give H_I

Near `I = 0` the right side of (4.1) is dominated by `+2C'/sqrt(I) -> +infinity`, so
(I) `U -> infinity` and `T -> infinity` whenever `I -> 0`: a deep dip is always a fast
close approach. But (4.1) is a **one-sided** bound on `I''`. Writing the motion of
`I` as a particle in the potential `calU(I) = 4|E| I - 4 C' sqrt(I)` (so `I'' >=
-calU'(I)`), the "energy" `calE = I'^2/2 + calU(I)` decreases on a descent and increases
on an ascent, and the turning point `I_min` of a dip satisfies only `calU(I_min) <=
calE(entry)`: the depth is governed by the entry speed, not fixed by (4.1). So (4.1) is
compatible both with bounded and with unbounded dip depths, and adds no bound on `M` in
Lemma 4.1.

The state-level failure of (EB) is the same one recorded in
[b4-r-return](b4-r-return-regularized-omega-limit.md) section 4 and re-checked here:
fix `I = I0`, take a tight pair `{i,j}` with `|q| = eps -> 0` and let the third body
carry the pair's binding energy, `2 T_out = m_i m_j / eps`. Then the outer part of
`|I'|/2` is `sqrt(2 T_out (I0 - n eps^2)) = sqrt(2 m_i m_j (I0 - n eps^2)/eps) -> infinity`
(program `the_outer_entry_term_is_large_when_the_outer_body_carries_the_binding_energy`,
sample `> sqrt(120)` at `eps = 1/64`). So `|I'|` on the level `{I = I0}` is unbounded;
(EB) cannot follow from the size bound, the energy or the angular momentum alone.

### 4.4 The entry-speed reduction, and its Case 1 (proved) and Case 2 (open)

Fix a downward crossing at `t_*` (`I = I0`). Pick the tightest pair `{i,j}` at `t_*`,
with gap `eps = r_ij`. Two cases.

**Case 1 (no tight pair, or pair spin bounded below): excluded or bounded.** Let
`{i,j}` be the tightest pair, `eps = r_ij`. In the Jacobi chart `(ij; k)`, `q = x_j - x_i`,
`n = m_i m_j/(m_i+m_j)`, `T_pair = (n/2)|q.|^2`, and the pair spin `l_ij = n |q x q.|`.
The tangential part of `T_pair` gives

    T_pair >= l_ij^2 / (2 n eps^2)                                              (4.2)

(program `the_pair_kinetic_energy_beats_its_angular_momentum`). Energy conservation in
the CM frame reads `T_pair + T_out = E + m_i m_j/eps + U3`, where `U3` is the
third-body pull. With `T_out >= 0`,

    l_ij^2 / (2 n eps^2) <= E + m_i m_j/eps + U3                                  (4.3)

(program `the_pair_angular_momentum_is_at_most_the_energy_budget`). If `eps` is bounded
below by a fixed `delta`, then `U <= (sum m_i m_j)/delta` is bounded, so `T = E + U` is
bounded and `|I'| <= 2 sqrt(2 I0 T)` is bounded — Case (EB) holds. If `eps -> 0` while
`l_ij` is bounded below by `l0 > 0`, then the left side of (4.3) is `l0^2/(2 n eps^2)`,
which grows like `1/eps^2` and outruns the right side `~ m_i m_j/eps` (like `1/eps`), a
contradiction for small `eps` (program
`the_bounded_spin_entry_is_impossible_at_small_eps`: at `eps = 1/100` the left side is
`5000` against a budget of `100`). So **a large entry speed forces `l_ij -> 0`**: the
tight pair must be a near-binary-collision.

**Case 2 (tight pair, small spin, small pair kinetic energy): open.** Here `eps -> 0`,
`l_ij -> 0`, and (4.3) allows `T_pair` anywhere in `[l_ij^2/(2 n eps^2), E + m_i m_j/eps + U3]`.
If `T_pair ~ m_i m_j/eps` (the pair carries its own binding energy), then `T_out = O(1)`
and the entry speed `|I'|/2 <= eps sqrt(2 n T_pair) + sqrt(2 I0 T_out) = O(1)`:
(EB) holds. If instead `T_pair = O(1)` (a tight pair at near-apocentre, the third body
carrying `T_out ~ m_i m_j/eps`), then `|I'|/2 ~ sqrt(2 I0 m_i m_j/eps) -> infinity`:
(EB) fails at that state. I have **no orbit-level argument** that an actual downward
crossing of `{I = I0}` realises this second alternative, and **no exclusion** of it.
This is the exact residual:

> **(EB-2), open.** Under (S), at a downward entry to `{I < I0}` whose tight pair has
> `eps -> 0` and `T_pair = O(1)` (pair spin `l_ij -> 0`, pair near-apocentre), the entry
> speed `|I'|` is bounded, or no such entry exists.

### 4.5 The two alternatives, and the honest status of H_I

The task offers two ways to settle `H_I`:

1. **Bound `|I'|` at every downward entry** (Lemma 4.1). Sections 4.2-4.4 reduce this to
   (EB-2) and show that everything else is handled. (EB-2) is not settled.
2. **Construct a bounded hit-free orbit with `inf I = 0`.** Not done. The natural
   candidates are restricted (Sitnikov-type) motions; they are not the full three-body
   problem and nothing transfers. If such an orbit exists, by Lemma 3.1 its dip depths
   `I_min -> 0` and, by (4.1), `U -> infinity` along the dips: the regularised orbit then
   has a limit set meeting the **triple-collision end** of `X`. Since `X` has triple
   collision removed, `Omega` would live in the **McGehee compactification** (`X` plus the
   total-collision manifold `T`), and the inertia floor `H_I` would be false there. That
   compactification requirement is stated but not carried out (it is textbook, not read).

Hence `H_I` is a named `sorry` (`inertia_stays_away_from_zero`). The reduction of
Lemma 4.1 plus the Case 1 exclusion is the honest elementary statement; section 4.3
shows the state-level argument cannot reach it, and (EB-2) is the only gap.

## 5. Omega: nonempty, compact, invariant (proved, conditional on H_I)

Assume (S) and `H_I`: `inf I >= c > 0`. The orbit lies in `K = {I >= c, R <= S1, E = E0}
subset X`, which is closed and bounded in the regularised space, hence compact (J3, J4:
`X` is metrisable and the regularised coordinates are bounded on `K`).

**Theorem 5.1.** `Omega` is nonempty, compact, invariant under `phi_s`, and
`dist(x(s), Omega) -> 0`. Proof. Omega-limit facts for a flow on a compact metric space
applied to `K` (J1): `Omega = intersection_s closure{x(s') : s' >= s}` is nonempty
(limits of a sequence with `s_n -> infinity`), compact (closed in `K`), invariant, and
attracts the orbit. QED

Without `H_I`, `Omega` need not be compact: it may meet the triple-collision end, which
is not in `X` (section 4.5). This is the whole content of "regularisation is valid
because triple collision is impossible by Sundman" — but Sundman forbids total collision
in **finite** time; the uniform `inf I > 0` needed for compactness in `X` is `H_I`,
stronger, and not derived.

## 6. `Omega cap Z` iff `liminf g = 0` (proved, conditional on H_I)

**Theorem 6.1.** Under (S) and `H_I`: `Omega` meets `Z` iff `liminf_t g(t) = 0`.

Proof. (<=) If `g(t_n) -> 0`, compactness of `K` (Theorem 5.1) gives a subsequence
`x(t_{n_k}) -> p in Omega`; `g` continuous gives `g(p) = 0`, so `p in Z`. (=>) If
`p in Omega cap Z`, then `p = lim x(t_n)` and `g(p) = 0`, so `g(t_n) -> 0`. QED

So `(c')` is exactly: does some orbit under (S) have an omega-limit set meeting `Z`? It
is **open**; I offer no construction and no exclusion. `(c')` is a named `sorry`
(`existence_for_c_prime`).

**The finite-prefix / all-time split (proved).** "`g(t) >= d` for all `t >= t0`" is a
`Pi^0_1` statement. A finite computation over `[t0, T]` shows the floor on the prefix
only; it can never show the all-time floor, and it can never certify `(c')`. The only
finite data that can carry the all-time floor is a **forward-invariant set**
(section 7). A finite-prefix dip below `d` is decided in finite time (a witness); the
all-time floor needs an inductive invariant.

## 7. Part (b) corrected: the forward-invariant set (proved)

Let `d > 0`. The statement "`inf g >= d` iff (b1) `g >= d` on `[0,T0]` and
(b2) `Omega subset {g >= d}`" is **false as written**, both ways:

1. (b) `=>` fails: `inf g >= d` gives only `Omega subset {g >= d}` (closed), not a
   strict `d' > d`.
2. (b) `<=` fails: `g >= d` on `[0,T0]` and `Omega subset {g >= d'}` with `d' > d` do
   not force `g >= d` on `[T0, T1]` for the transient window between `T0` and the time
   `T1` after which the orbit is near `Omega`. An orbit that starts at `g = 2d`, passes a
   bad window in the middle, and converges to a good fixed point has (b1) for small `T0`
   and (b2). `dist(x(t), Omega) -> 0` is not monotone and `Omega` need not be stable
   (section 8).

**Theorem B (corrected (b), proved).** For `d > 0` and a time `T0`: `g(t) >= d` for all
`t >= 0` iff `g >= d` on `[0,T0]` **and** there is a closed set `N` with
`phi_t(N) subset N` for all `t >= 0`, `N subset {g >= d}`, and `x(T0) in N`.

Proof. (=>) Take `N = closure{x(t) : t >= T0}`; it is closed, forward-invariant, and
inside `{g >= d}` since that set is closed and contains the forward orbit. (<=) Clear:
`x(T0) in N` and forward-invariance put `x(t) in N subset {g >= d}` for all `t >= T0`.

So the finite data must name a **forward-invariant set inside `{g >= d}` that contains
the state at `T0`**. A statement on `Omega` alone, with an arbitrary `T0`, is not enough;
the tautology `N = closure(forward orbit)` is not finitely given and is not a
certificate.

## 8. Robust-certificate necessity under the correct hypotheses (proved)

Let `F = F(S1, d)` be the set of states in the energy level with `R <= S1` and
`g >= d` for all `t >= 0`. `F` is closed and forward-invariant, and lies in the compact
`K` of section 5 (with `c` from `H_I`), so no regularisation is needed in `F`.

**Definition (robust certificate).** A finite computation is *robust* at `x0` if it
concludes the floor for **every** state of some open box `U` around `x0` (open in the
energy level or the full phase space). This is what interval / Taylor-model methods do
(J4). A certificate that uses exact membership of `x0` in a thin set (a symmetry plane,
an invariant torus) is not robust and is outside this theorem.

**Theorem R.** Suppose a robust certificate shows `x0 in F`. Then (i) `W = int F` is
open, nonempty, `x0 in W`, `phi_t(W) subset W`; and (ii) `A = closure(W)` is compact,
`A subset F`, and `phi_t(A) = A` for all real `t`, so the **whole past** of `x0` stays
in `A`: `R <= S1` and `g >= d` for all `t <= 0`.

Proof. (i) `U` open, `U subset F`, so `U subset int F = W`; `phi_t(W)` is open and in
`F`, so `phi_t(W) subset W`. (ii) `A` is compact and closed forward-invariant, so
`phi_t(A) subset A`. **Here J3 is used**: with the volume kept by the flow — Liouville in
the original coordinates on `F`, where no collision occurs, and the time-changed measure
in the regularised space (quoted, `sorry regularised_space_facts`) — `vol(phi_t(A)) =
vol(A) < infinity`; `A \ phi_t(A)` is open in `A` and has volume `0`; `A =
closure(int A)` and every nonempty open subset of `A` has positive volume; so
`A \ phi_t(A)` is empty and `phi_t(A) = A`. Then for `a in A`, `t > 0` there is
`a' in A` with `phi_t(a') = a`, and flow uniqueness gives `a' = phi_{-t}(a)`, so the
backward orbit lies in `A subset F`. QED

**Corollary R1 (a finite necessary test).** A robust certificate of the floor `(S1, d)`
for `x0` can exist only if the **past** of `x0` has `R <= S1` and `g >= d` for all
`t <= 0`. Integrating `x0` backward with validated enclosures to a time where `R > S1`
or `g < d` rules out every robust certificate of that `(S1, d)` for `x0`.

**Where the hypotheses bite.** Theorem R gives nothing for non-robust certificates, and
(iii) the invariance of `A` both ways holds **only** under J3 (the volume kept by the
time-changed flow). For the three-body flow this is the standard regularised measure,
quoted, not shown. If only the original-coordinate flow on a collision-free region is
used, `F` must be kept away from collision, i.e. `d > 0` and `I >= c > 0` — which is
`H_I` again. So Theorem R is a theorem about **robust certificates in a collision-free
open set**, no more.

## 9. What this leaf supplies to `m2-transfers`, and what remains

- **Supplies.** The chart-independent `I` (J6) with the dip calculus (section 3) and the
  universal bound (section 4.2) give the `m2-transfers` carry argument a floor for `I`
  that does not see which pair is inner. The compact-tail floor (S2) reduces to `H_I`
  (Lemma 4.1) or its failure (section 4.5); the corrected part (b) (Theorem B) and the
  robust-certificate test (Corollary R1) are the finite objects the M2 carry consumes.
- **Feeds the parent trichotomy.** The gate-free turn dichotomy and the compact tail need
  a separate exact invariant or a hit/launch, not a robust strict barrier (Corollary R3
  of the superseded leaf). This leaf confirms that the only finite certificate for the
  all-time tail is a forward-invariant `N` (Theorem B) or a robust open set with a safe
  past (Corollary R1); neither is supplied here.
- **Remains open.** (1) `H_I`, via (EB-2) or its failure; (2) `(c')`; (3) the
  regularised measure (J3), quoted; (4) `(EB-2)` is the exact elementary residual.

## 10. Check commands

```sh
uv run chemlean three_bodies/leaves/b4-m2-transfers-omega-limit-and-inertia.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-omega-limit-and-inertia.chem.py
```

The first reports 23 theorems, `resting 3 on sorry, 19 on assumptions`, and the file as
"not finished". The second lists exactly the three `sorry`s: `regularised_space_facts`,
`inertia_stays_away_from_zero` (`H_I`), `existence_for_c_prime` (`(c')`). The 19 on
assumptions are the `given(...)` hypotheses of the scalar lemmas; the identities they
conclude are also checked at exact rational samples where they are polynomial.
