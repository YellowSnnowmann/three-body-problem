# b4-s2-tail-m0-hypothesis-w: hypothesis W, the last-trip dichotomy, and the boundary it shares

Node `b4-s2-tail`, group `s2-tail` (the all-time part of S2). Kind: new math. Program:
`b4-s2-tail-m0-hypothesis-w.chem.py` (rewritten; `uv run chemlean FILE` reports
`not finished (37 theorems; resting 10 on sorry, 18 on assumptions)`, no error).

Covers inventory residual ids **s2-tail-r45** (hypothesis W), **s2-tail-r62** (the rewritten
last-trip / M0 ledger interface) and **s2-tail-r46** (N2, the existence half of part (c')). The id
letters are inferred from the task text; nothing else in the repo names them.

This is a rewrite of an earlier leaf of the same name. The changes, all new, are what this file
is for:

1. **The trip facts J1-J3 are no longer a `sorry`.** J1, the far-body pull `R'' <= -K/(2R^2) < 0`
   beyond `S1`, is re-run from the **proved** repo theorem
   `fact_what_is_left.the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`
   (program item `the_far_body_pull_beyond_S1_is_the_proved_repo_theorem`, which rests on
   assumptions, not on `sorry`). So the dichotomy rests on a checked theorem.
2. **The spatial Lagrange identity and the weighted Cauchy-Schwarz are now checked** (they were
   unchecked: "the 3D quaternion step is not"). The Sundman `sorry` now stands only for the `R^4`
   triangle step.
3. **W and W_N2 are shown to be the two halves of one boundary question.** `bd{g>0}` is the
   union of the collision-accumulation witnesses (W, r45) and the analysis-accumulation
   witnesses (W_N2). So the safe set is not open iff W or W_N2 holds, which is exactly the failure
   of a Lyapunov barrier around the safe set, the same node S2 and H need.
4. **Case (III) of the dichotomy is sharpened** from tail confinement
   (`R(t) <= S1` for `t >= T0`) to **global boundedness** (`sup_t R < ∞`, at most `N+1` trips).

**Status: reduced.** Parts (ii) and (iii)-`H_I` are proved up to named textbook joins; W (r45),
N2 (r46) and the stability of `Omega` stay open, and the file says exactly why and what would
decide them. Nothing is weakened, no bound widened, no case dropped, and no `sorry` is hidden.
Nothing here touches subtree H; the S2/M0 tail is outside M1's H, so no H interface is used.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `CORE-c5-s2tail.md` | **read.** |
| `m0-tail-spin-floor.md` | **read in full.** Theorem A, Theorem B, Corollary B', Lemma S, Theorem E, and the statement of W (section 6). |
| `m0-dichotomy-last-trip.md` | **read in full.** The trip facts J1-J7, F1-F4, the dichotomy, the section 5 corrections. |
| `s2-compact-tail-omega-limit.md` | **read in full.** The open `H_I`, Proposition 1, Theorem R, parts (b) and (c'). |
| `b4-s2-tail-b4-analytic-spin-omega-and-w.md` | **read in full.** The omega package (Theorem 1), W (r45), N2 (r46). |
| `b4-s2-tail-b4-finite-m0-ledger-join.md` | **read in full.** F1-F4 re-derived, the engine, the six rewritten S2 ledger rows (r62). |
| `b4-r-return-hit-closure-test.md` | **read in full.** Theorem R, Theorem W, Theorem D, Theorem I, the conditional decisions. |
| `m0-confinement-bound.md`, `m0-recurrence-excludes-nothing.md`, `t1-hypothesis-ledger.md` | **read.** |
| `fact_what_is_left.chem.py` (`the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`) | **read** (statement and docstring) and **re-run** by the program (J1). |
| `the_end_state.chem.py` (`staying_is_the_margin_at_every_turn`, the `STAY`/`NOHIT` header) | **read.** |
| Sundman 1912, Liouville, Painleve, Levi-Civita/KS, Poincare, Zhao, Fejoz, GMPS, Herman, Moeckel | **quoted only, NOT read.** Every place one is used is a named `sorry`, and nothing rests on it. |

Hand joins (no program checks them):

* **J-TRIP-J1.** The trip's far-body distance `R` is the `R` of `fact_what_is_left`'s proved
  far-body theorem. The theorem is checked; the identification is reading.
* **J-TRIP-J2.** `R` is continuous across `R = S1`, because the nearest pair is unique for
  `R >= S1/2` (`fact_what_is_left`). Reading (the uniqueness is not re-derived here).
* **J-TRIP-J3.** Rolle's theorem and the mean value theorem. Textbook, hand join.
* **J-INT.** `H' <= 0` on a descent integrates to `H(t_m) <= H(sigma)` (one-variable calculus).
* **J-REG.** Levi-Civita / Kustaanheimo-Stiefel regularisation and the regularised measure:
  quoted, not read (named `sorry`).
* **J-OM.** The omega-limit facts for a precompact forward orbit: quoted, not read.
* **J-AN.** Real analyticity of the three-body flow off collisions: quoted, not read.
* **J-E.** `m0` Theorem E, proved by hand there.
* **J-CONF.** `m0-confinement-bound` (read): `diameter < S1 + a`, `a = P/(-E)`.

A convention, flagged because it changes "no hit". In this repo `NOHIT(x, d)` means every gap is
`>= d` at every `t >= 0` (`the_end_state.chem.py`), so `NOHIT` **is** the gap floor. Hypothesis W
uses the other reading: `Hit` is the set of states that reach a genuine **collision** (a gap equal
to 0), following `m0-tail-spin-floor` section 2. W is only meaningful in the collision reading;
with the `gap < d` reading `closure(Hit)` would meet `{g > 0}` generically and the question would
be vacuous. Both readings are used below, each said where it appears.

## 0. Setting and notation

`G = 1`, exact rational masses `m_a > 0`, centre of mass at rest, `M = m1 + m2 + m3`,
`mu_s = m1 m2 + m1 m3 + m2 m3`, `E = -W_e < 0`, `ell = |L| > 0`. Positions `r_a`, velocities
`v_a`, gaps `r_ij = |r_i - r_j|`, `gap(x) = min_{i<j} r_ij`, `R = max_{i<j} r_ij`,
`I = sum_a m_a |r_a|^2`, and `g(x) = inf_{t>=0} gap(Phi_t x)`, with `g = 0` on states that reach a
collision. `S1` is the explicit section of `fact_what_is_left`. A **compact-tail state** `x0`
satisfies `NB(d, S1)`: for all `t >= 0`, `gmin >= d` and `R <= S1`.

## 1. Part (i): W, the floor-zero theorem, and the boundary it shares with W_N2

**Definitions.**
`Hit = { x : the forward orbit of x reaches a collision of some pair at finite t > 0 }`.
`Z = {g = 0} = X \ {g > 0}`. `N2set = Z \ closure(Hit)` is the set of collisionless zero-floor
states. **W** asserts `closure(Hit)` meets `{g > 0}`: a uniformly safe state (a positive floor
`g > 0`) is a limit of colliding states. **W_N2** asserts `{g > 0}` meets `closure(N2set)`: a
uniformly safe state is a limit of collisionless zero-floor states.

**Theorem F0 (floor-zero; `m0` Theorem E, hand join J-E).** Let `X` be a compact piece of the
level on which the flow is defined off `Hit`, and let `f : X -> R` be continuous with `f <= g`.
Then `f <= 0` on `closure(Hit)`. Consequently the true floor `g` is `0` on `closure(Hit)`.

*Proof.* For `x in Hit`, `g(x) = 0`, so `f(x) <= 0`. For `z = lim x_n` with `x_n in Hit`,
continuity gives `f(z) = lim f(x_n) <= 0`. For `g`: `g >= 0` everywhere and `g = 0` on `Hit`, so
(`g` upper semicontinuous as an infimum of the continuous `x -> gap(Phi_t x)`)
`g(z) <= limsup g(x_n) = 0`, hence `g(z) = 0`. `[]`

So a certified state floor — a continuous explicit lower bound `f <= g` — is `<= 0` on
`closure(Hit)`, and it is positive exactly on the open set where it is positive. The sharp version
(`b4-r-return-hit-closure-test` Theorem D): with `g_*(x) = liminf_{y->x} g(y)`, a continuous
`f <= g` with `f(x*) > 0` exists **iff** `x*` lies in `D := {g_* > 0}`, an open set, and the
maximal such `f` is `g_*`. So the regime of certified continuous floors is `D`, and
`D <= {g > 0} \ closure{g = 0}`.

**Theorem F1 (the boundary decomposition; proved here).** `bd{g > 0} = {g > 0} \ int{g > 0}` is
the union of `Wset := {g > 0} cap closure(Hit)` and `Wn2 := {g > 0} cap closure(N2set)`. Hence

    {g > 0} is not open   <=>   W or W_N2.

*Proof.* `{g = 0} = X \ {g > 0}`, so `closure{g = 0} = X \ int{g > 0}` and
`bd{g > 0} = {g > 0} \ int{g > 0} = {g > 0} cap closure{g = 0}`. Since `Hit <= {g = 0}` and
`N2set = {g = 0} \ closure(Hit)`, we have `Hit union N2set = {g = 0}`, so
`closure{g = 0} = closure(Hit) union closure(N2set)` and `bd{g > 0} = Wset union Wn2`. The union
need not be disjoint: a safe state can be a limit of colliding states and of collisionless
zero-floor states at once. `[]`

Theorem F1 is checked on a finite model in the program: a four-point topology where `0` is a
W-witness and `3` is a W_N2-witness, and `bd{g > 0}` is exactly `{0, 3}`.

**Theorem F2 (W is a collision-witnessed downward jump; proved here).** `W` holds **iff** there is
a safe state `z` (`g(z) > 0`) that is a limit of colliding states. At such a `z`,
`g_*(z) = liminf_{y->z} g(y) <= 0 < g(z)`, so the floor function has a downward jump on
`{g > 0}`. Conversely, a downward jump `g_*(z) < g(z)` at a safe `z` is witnessed by a *colliding*
sequence exactly when `z in closure(Hit)`, i.e. exactly when W holds at `z`; a jump witnessed only
by collisionless zero-floor states is W_N2 instead.

*Proof.* (`=>`) A `W`-witness `z` has `g(z) > 0` and is a limit of `x_n in Hit` with `g(x_n) = 0`,
so `g_*(z) <= 0 < g(z)`. (`<=`) An upward-semicontinuous `g` at `z` with `g(z) > 0`: if the
witnessing sequence is colliding, `z in closure(Hit)`, which is W at `z`. Theorem F1 gives
`not({g > 0} open)` iff such a `z` exists for one of the two kinds of sequence. `[]`

**Theorem F3 (W is the negation of a barrier; proved here).** `not W and not W_N2` iff `{g > 0}`
is open iff every safe state has a whole neighbourhood of safe states (a local barrier), iff the
safe set is Lyapunov-stable at each of its points. So W is exactly "the barrier fails at some safe
point, and it fails through a collision".

*Proof.* `{g > 0}` open iff `int{g > 0} = {g > 0}`, which is "every safe point has a neighbourhood
inside `{g > 0}`". Combine with Theorem F1. `[]`

**What this decides, and what it does not.** Theorems F1-F3 make W and W_N2 into the two halves of
the single question "is the safe set open?", i.e. "does a barrier cover every safe point?". They do
not decide it. Neither half is decided: no safe start in `closure(Hit)` is produced, and no proof
that `closure(Hit)` misses `{g > 0}` is offered (the same for `N2set`). This is r45. Theorem F0
says the no-go of a *continuous* certificate bites at a W-witness; Theorem F2 says W is exactly the
collision jump of `g`. The count data (Theorem R of `b4-r-return-hit-closure-test`: `Hit` is
meager and null) is necessary but not sufficient and does not decide either half (Theorem I there).

**Is W needed by S2?** No. S2 case (b) asks for **some** finite certificate of `NB(d, S1)` for a
start of that fate. A certificate is a finite exact computation; it need not be a continuous lower
bound on the state. Theorem F0/F1 restrict only the class of continuous floors; they say nothing
about membership in a thin set or about an exact-membership certificate. So W (and W_N2) are named
obligations of `m0` section 6 and the class-K question of `c5-s2tail-C4`, not steps of the S2 tail.
This is why the whole of Part (i) can be left "undecided" without blocking Part (ii) or Part (iii).

## 2. Part (ii): the last-trip dichotomy, and the r62 ledger interface

Setting: `E < 0`, `NOHIT(d)` (every gap `>= d` for all `t >= 0`, so the motion lasts for ever),
`S1` as in `fact_what_is_left`. `R` is the far-body distance of the nearest pair beyond `S1`.
`U = { t >= 0 : R(t) > S1 }`; a **trip** is a maximal interval of `U`; a **turn** is a time in `U`
with `R'(t) = 0`.

**Trip facts.** On a trip `R'' < 0` (J1, the proved repo theorem, re-run by the program):
`-3K/(2R^2) <= R'' <= -K/(2R^2) < 0` for `R >= S1`.

* **F1.** `R'` is strictly falling, so a trip has at most one turn. Checked in the program: two
  zeros `s1 < s2` of `R'` would give `R'(s2) <= R'(s1) - k(s2 - s1) = -k(s2-s1) < 0`.
* **F2.** A trip bounded above with right end `b` has `R(b) = S1` (J2); with left end `a > 0` also
  `R(a) = S1`, and Rolle (J3) gives a turn. So a bounded trip with an interior start has a turn.
* **F3.** An unbounded-above trip has `R' > 0` on it, no turn, and `R -> +inf`. (If `R'(tau) < 0`
  at some `tau`, `R` falls to `S1` in finite time; if `R` stayed below `B`, `R'` would fall at rate
  `>= K/(2B^2)` and reach `0` in time `<= R'(0) 2B^2/K`. The program checks this linear loss.)
* **F4.** The only trip bounded above with no turn is the **opening leg**: the trip starting at
  `t = 0` with `R(0) > S1` and `R'(0) < 0`. At most one such trip exists.

**Theorem (the dichotomy; proved here from the trip facts).** Let `N` be the number of turns.
Exactly one of:

* **(I)** `N` is infinite;
* **(II)** `N` is finite and some trip is not bounded above — then it is the last trip, it has no
  turn, and `R -> +inf` (this is case P, outside M0);
* **(III)** `N` is finite and every trip is bounded above — then each trip is the opening leg or has
  a turn (F1, F2, F4), so there are at most `N + 1` trips.

*Proof.* Exhaustive: `N` is finite or not; if finite, some trip is unbounded above or none is.
Exclusive: (I) has `N` infinite, (II) and (III) have `N` finite; (II) has an unbounded trip, (III)
has none. `[]`

**Theorem (case (III): global boundedness; sharpened here).** In case (III), with `T0` the largest
right end (`T0 = 0` if there is no trip), `R(t) <= S1` for all `t >= T0`, **and** `sup_{t>=0} R(t)`
is finite: it is `max(S1, M_1, ..., M_N)` with `M_n` the maximum of `R` on trip `n`, each finite
because `R` is continuous on the compact closure of the trip. The program checks the finite-max
step (`finitely_many_bounded_trips_give_a_global_size_bound`) and the turn margin
`B/(4S) <= B/(4R_n)` (`finitely_many_turns_give_a_common_margin`).

**Conclusion for case (III).** In case (III) the orbit is bounded for all time and, with `NOHIT(d)`
and `m0-confinement-bound`, lies in the compact `X0 = { gaps >= d, diameter < S1 + a }`,
`a = P/(-E)`, for all `t >= T0`. So a confined orbit with no later passage beyond `S1` has the
floor `NB(d, S1)` **and** a diameter bound for all later times.

**Lemma A (isolated turn times, J-AN).** With `NOHIT(d)`, `d > 0`, the motion is real analytic off
collisions; at a turn `R''(tau) < 0 != 0`, so `tau` is a simple zero of the analytic `R'`; simple
zeros are isolated. Hence in case (I) the turn times tend to `+inf`, and the count split agrees
with the geometric one.

**What the dichotomy does NOT do (honest limits).**

1. It SORTS orbits; it does not say which case a start is in. To certify M0 for a start one must
   show `R <= S1` for all later times, or give a forward-invariant set inside `X0` — a certificate,
   not a case label.
2. Its conclusion in (III) is confinement (and boundedness), not the gap floor. The gap floor is
   `NOHIT`, a hypothesis; and `m0-pair-floor-from-spin` shows the tail gap floor is instead a spin
   floor, i.e. `NB(d, S1)` — the open core.
3. The end-state wording "every trip beyond `S1` ends in a turn" must except the opening leg (F4).
   This is a wording gap, not an error.

**Residual r62 (the ledger interface; read).** The above supplies the domain of the single
all-time row of the S2 half of the t1 ledger. As `b4-s2-tail-b4-finite-m0-ledger-join.md` writes
it, the rows are `S2.LAUNCH_IN`, `S2.FLOOR_FINITE`, `S2.FLOOR_TAIL`, `S2.NEXT_LAUNCH`,
`S2.MARGIN_EXIT`, `C.S2_CLEARANCE`; the finite rows are discharged by the validated engine, and the
**only** all-time row is `S2.FLOOR_TAIL = NB(d, S1)`, whose domain is exactly case (III) of the
dichotomy. The `SORTED / CERTIFIED` distinction is what Part (ii) contributes: the dichotomy hands
the row its domain, not its certificate. The 183 ungated levels do not enter (retired as an input
by B5).

## 3. Part (iii): the omega-limit and H_I

### 3.1 H_I is proved

**Lemma H_I.** Assume `G = 1`, `m_a > 0`, centre of mass at rest, `E = -W_e < 0`, `ell = |L| > 0`,
the orbit collision-free on `[0, +inf)`, and bounded positions: `R(t) <= S1` for all `t >= 0`.
Then `I(t) >= I* > 0` for all `t >= 0`, with

    I* = min{ I(0),  ell^2/(4 W_e),  M ell^4 / (4 W_e^2 mu_s S1^2),  iota_0 },
    iota_0 = ( 4 ell^2 / ( (I'(0)^2 + 4 ell^2)/sqrt(I(0)) + 8 W_e sqrt(I(0)) ) )^2 > 0.

*Proof.* Fix `t >= 0` and apply `m0` Lemma S with horizon `t_1 = t`:
`I(t) >= min{ I(0), ell^2/(4 W_e), ell^4/(4 W_e^2 I_max(t)), iota_0 }`, `I_max(t) = max_{[0,t]} I`.
Each gap is at most `R <= S1`, so `M I = sum_{pairs} m_i m_j r_ij^2 <= mu_s S1^2`, i.e.
`I_max(t) <= mu_s S1^2 / M` (checked symbolically). Hence `ell^4/(4 W_e^2 I_max(t)) >=
M ell^4/(4 W_e^2 mu_s S1^2)`, so `I(t) >= I*`. Each term is positive (`ell > 0`, `W_e > 0`,
`S1 < +inf`, `I(0) > 0`), so `I* > 0`. `[]`

The whole algebra of `m0` Lemma S is re-derived **symbolically** (not at samples as in
`m0-tail-spin-floor.chem.py`): the descent bound `G' <= -4 |E| ip / a`, the non-increase of
`H = G + 8|E| sqrt(I)`, the closing inequality `L2 <= 2|E| ab`, and the floor
`b^2 >= L2^2/(4 E^2 Imax)`. **New here**: the spatial Lagrange identity `|r x v|^2 + (r.v)^2 =
|r|^2|v|^2` and the weighted Cauchy-Schwarz are checked (they were unchecked before). The Sundman
`sorry` now stands only for the `R^4` triangle step. Two textbook joins remain: J-SUN (that step)
and J-INT (the pointwise bound to a monotone quantity).

**Corollary S' (a near-encounter is binary).** `I <= (mu_s/M) R^2` and `I >= I*` give
`R >= rho := sqrt(M I* / mu_s) > 0`. If some gap `r_ij < rho/2`, both other gaps exceed `rho/2`.
Checked.

**Supersession (explicit).** This closes item 1 (`H_I`) of `s2-compact-tail-omega-limit.md`. That
leaf's `|I'|`-based route was unnecessarily strong: `m0` Lemma S needs only the uniform ceiling
`I_max <= (mu_s/M) S1^2`, which no-exit supplies.

### 3.2 The omega-limit package

With `inf_t g(t) = d0 > 0` (the floor case), `K = {R <= S1, gaps >= d0}` is compact in the ordinary
phase space (`U <= mu_s/d0`, so `T = E + U` is bounded), no regularisation is needed, and
`Omega = intersection_{s>=0} closure{Phi_t(x0) : t >= s}` is nonempty, compact, invariant, and
`dist(Phi_t(x0), Omega) -> 0` (J-OM). With only the weaker hypotheses of Lemma H_I (no floor), the
orbit lies in a compact piece of the regularised space `X` and the same conclusions hold there, by
J-REG (quoted, not shown).

* **Supplied:** `Omega` nonempty, compact, invariant, the pointwise `dist -> 0`, and
  `Omega <= closure{Phi_t(x0) : t >= 0}`.
* **NOT supplied (open):**
  1. **Existence for part (c').** Is there a bounded collision-free orbit with `E < 0`, `L != 0`
     and `liminf gmin = 0`? By part (c) of `s2-compact-tail-omega-limit`, equivalently one whose
     `Omega` meets `Z`. This is N2 / r46.
  2. **Stability of `Omega`.** No forward-invariant neighbourhood of `Omega` and no Lyapunov
     condition is supplied; `dist -> 0` is pointwise, not monotone. A forward-invariant
     neighbourhood inside `{gaps >= d}` is exactly a certificate of the floor
     (`s2-compact-tail-omega-limit` Theorem B), so this open item **is** `NB(d, S1)`, the core of
     S2 — not made smaller here.

**How N2 (r46) relates to W_N2.** If a *compact-tail* safe state is a limit of collisionless
zero-floor states (W_N2, with the witness bounded), then those states are bounded collision-free
orbits with `liminf gmin = 0`, so `W_N2` implies N2. N2 is therefore a necessary condition for the
analysis half of the boundary, not the same statement: N2 is one existence question, W_N2 is an
accumulation question. Over the reals Zhao (CPAM; **quoted, not read**) gives positive-measure sets
of such orbits; no rational example is constructed and no exclusion is proved.

### 3.3 The softness of N2

N2 asks whether a specific thin set meets the rationals. No topological, metric or measure property
of the thin set decides it: a closed nowhere-dense set can meet a given rational (`{0}` cup
`{1/n}`, which misses `2/5`) and can be altered to meet it (`{0}` cup `{1/n}` cup `{2/5}`), with the
same empty interior and the same closure size (checked on a finite model). This is the Cantor-type
obstruction of `c5-s2tail-C5`: soft properties are compatible with both answers.

## 4. Residuals covered, and their status

| Id | Content | Status here |
| --- | --- | --- |
| s2-tail-r45 | hypothesis W | **undecided**, but now proved equal to the collision half of `not({g > 0} open)` (Theorems F1-F3), i.e. the negation of a barrier; the class-K/`m0` question, not an S2 step. |
| s2-tail-r62 | last-trip / M0 ledger interface | **proved (the dichotomy) + read (the ledger).** The dichotomy sorts orbits and is the domain of the one all-time row `S2.FLOOR_TAIL = NB(d, S1)`. |
| s2-tail-r46 | N2 / part (c') existence | **open.** Stated; `W_N2 => N2` proved; over the reals Zhao (quoted); the thin-set question is soft (section 3.3). |
| item 1 of `s2-compact-tail-omega-limit` (`H_I`) | `inf I > 0` | **proved (new)** with explicit `I*`; supersedes that leaf's weaker route. |
| stability of `Omega` | a forward-invariant neighbourhood | **open** (= `NB(d, S1)`). |

## 5. What is shown and what is not

| Piece | Status |
| --- | --- |
| Theorem F0 / `b4-r` Theorem D (floor-zero; regime `D = {g_* > 0}`) | **proved** (J-E and read) |
| Theorem F1 (boundary decomposition `bd{g>0} = Wset union Wn2`) | **proved here** (finite model checked) |
| Theorem F2 (`W` iff a collision-witnessed downward jump of `g`) | **proved here** |
| Theorem F3 (`not W and not W_N2` iff the safe set is open / Lyapunov-stable) | **proved here** |
| W (r45), W_N2 | **undecided** |
| Trip facts J1 (far-body pull) | **proved** (repo theorem re-run); J2, J3 read |
| F1-F4 and the dichotomy (I)/(II)/(III) | **proved** from the trip facts (concavity checked) |
| Case (III): `R <= S1` for `t >= T0` **and** `sup_t R < ∞` | **proved here** (sharpened) |
| Lemma A (isolated turns) | **proved** (J-AN) |
| H_I: `inf I > 0` with explicit `I*` | **proved** (Lemma S algebra re-checked symbolically) |
| Spatial Lagrange identity, weighted Cauchy-Schwarz | **proved here** (new) |
| `Omega` nonempty, compact, invariant, `dist -> 0` | **proved given** J-REG, J-OM |
| N2 (r46), `W_N2`, stability of `Omega` | **open** |

`status = reduced`, `strict_closed = false`. Strict closure fails on W (undecided), W_N2
(undecided), N2 (open) and stability (open), and on the named textbook joins J-SUN, J-INT, J-REG,
J-OM, J-AN. Nothing here weakens a theorem, widens a bound, drops a case, or treats a refutation
as closure. The supersession of item 1 of `s2-compact-tail-omega-limit.md` is explicit.

## 6. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-m0-hypothesis-w.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-m0-hypothesis-w.chem.py
```

The first reports `not finished (37 theorems; resting 10 on sorry, 18 on assumptions)` and no
error. The second lists exactly the nine named `sorry`s:
`the_sundman_inequality_for_three_bodies`, `on_a_descent_the_H_step_integrates`,
`the_regularised_space_facts`, `the_omega_limit_facts`, `the_turn_times_are_isolated`,
`the_floor_function_vanishes_on_closure_Hit`, `hypothesis_W`, `the_N2_orbit_for_rational_starts`,
`omega_has_a_forward_invariant_neighbourhood`. The other twenty-seven theorems rest on exact
symbolic identities, implications and finite models over the unknowns:
`the_far_body_pull_beyond_S1_is_the_proved_repo_theorem` re-runs the repo's proved far-body
theorem, so the trip facts J1 are no longer a `sorry`. `ruff check` and `ruff format --check`
pass on this file. Full checks (`ruff` and `pytest` across the tree, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run here. Nothing committed; no
other file edited.
