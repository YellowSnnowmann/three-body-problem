# b4-s2-tail-switch-gate-transfers: the switch/gate bookkeeping, the note-107 mechanics proved, the open carry

Node S2, compact encounters and infinite tails. Group s2-tail. Residuals **s2-tail-r30** (the 183
ungated levels and their state-level margin), **-r31** (the gate table), **-r32** (certificate
carry), **-r33** (the m2 band transfer), **-r35** (the note-107 mechanics). Program:
`b4-s2-tail-switch-gate-transfers.chem.py` (`uv run chemlean`, then `--sorries`).

**Status: reduced.** One real change over the previous attempt of this leaf: the note-107 section-1
mechanics are now **proved in general unknowns** (section A0 of the program), so the former hand join
**J1** (`note_107_band_geometry`) is **discharged**. The program grew from 17 theorems resting 5 on
`sorry` to 25 resting **4**. The four that remain (R2-a, R2-b, C-orbit, C-lyap) are the genuinely open
core, named in section 5. **State-level carry stays refuted; only orbit-level carry or a Lyapunov
function is left.** The C-orbit/C-lyap pieces are *not* advanced here; the previous "reduction to
`sup R_n < infinity`" is recorded as an interface and explicitly **not** claimed as progress (section
5). No node closes.

## 1. Setting and the lemma, split into pieces

`G = 1`, positive masses, centre of mass at rest, `E = -W < 0`, angular momentum of size `L`, hit
floor `d = 1/1000`. With `m_i, m_j, m_k`, middle body `i`, `A = m_j m_k`, `B = m_i (m_j + m_k)`,
`M = m_i + m_j + m_k`, `K = 2 W M L^2`, `p = min(r_ij, r_ik)`, `l = r_jk`, `y = l/p`, and
`F_h(y) = (A/y + B)^2 (A y^2 + B h^2)`. The **band of height `h >= 1`** is `max(r_ij, r_ik) <= h p`. A
**gate for `(i, h)`** is a rational `t` in `(0,1)` with `F_h(t) < K`, `F_h(1+h) < K` and `eta > 0`,
where `z = min(t, M/(2 m_i))`, `C = B h^2 + n(M z - m_i z^2)` (`n = A/(m_j+m_k)`), and
`eta = 1 - (A+B)^2 C / K`. The switch rule (J3) gives, at a change, the shape
**(S)** `r_ij = h r_ik`, `r_jk >= r_ik`, and the margin of the new pair is `u_Q = E_ik - E = U_j - T_j`
(J2), with `U_j = m_j(m_i/r_ij + m_k/r_jk)` and `T_j` the kinetic energy of the far body `j` relative
to the pair `{i,k}` centre.

The lemma asks for four pieces. Their status here:

| Piece | Statement | Status here |
| --- | --- | --- |
| **L1** mechanics | the note-107 gate `y < t` in the band, for every input and middle body, as exact arithmetic | **proved** (§3.1, A0); only J-mono (elementary) is hand |
| **L2** table | the exact gate table (12/195 gated, 183 ungated, at `h = 1` and `501/500`) and the carry | **proved** (table); gate holds on every band passage, not across the exit (§3.2) |
| **L3** witnesses | on each of the 183 ungated levels an exact state with (S) and `u_Q < 0` | **proved-conditional** on J2 (the certificate) and J4 (data) (§3.3) |
| **L4** transfers | the switch bookkeeping, and the margin carry across a change of binary | state-level carry **refuted**; orbit-level carry **open** (§3.4, §5) |
| **R2-a** | reachability of a witness from an admitted launch | **open** (`sorry`) |
| **R2-b** | the history form of the lower bound | **open**; it is R2-a (`sorry`) |
| **C-orbit / C-lyap** | orbit-level carry, or a Lyapunov function with summable decrease | **open** (`sorry`, `sorry`) |

## 2. Joins and sources

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` sections 1-2 | **read in full** (all 211 lines). Section 1 is **re-derived and proved** here (A0); nothing rests on it now by trust. |
| `s2-switch-gate-all-levels.md` | **read in full.** The 12/195 table is re-derived here, not quoted. |
| `m2-gate-exact-decision.md` | **read in full.** The reduction "(1) for some real t iff `F_h(1) < K` and `F_h(1+h) < K`" is Lemma 1 there; used for the endpoint test. Its `sorry` was the old J1, now proved in A0. |
| `r2-g3-s2-switch-state-margin-decision.md` | **read in full.** The 183 witnesses and the criterion (C) are reproduced here. |
| `s2-switch-certificate-carry.md` | **read in full.** Theorem A, the additive-loss failure, C1-C3. |
| `m2-band-transfer.md` | **read in full.** The exact crossing state of §3.4 is reproduced here. |
| `s2-hysteresis-dwell-time.md` | **read** (rule of section 3). The rule (S) is from it. |
| `leaves/README.md`, `ROUND2.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/CORE-c5-s2tail.md` | **read.** The tree, the c5 core statement, the current verdict. |
| `b4-s2-tail-b4-finite-gate-history-density.md`, `b4-s2-tail-b4-finite-turn-margin-no-carry.md` | **read in full.** The siblings this leaf supersedes (§7). |
| GMPS, Zhao, Fejoz, Herman, Mather, Chenciner-Montgomery | **quoted in the CORE file, not read.** Named only where a sibling names them; nothing here rests on them. |

Joins that no program checks:

- **J-mono** (elementary). `F_h` decreases on `(0,1]` (proved: `the_ratio_decreases_on_the_unit_interval`)
  and on `[1, 1+h]` its maximum is at an endpoint (because `F_h'` has the sign of `y^3 - h^2`, proved
  exactly). So `K > F_h(1)` and `K > F_h(1+h)` exclude the whole band range `y in [t, 1+h]`. This is
  one line of calculus from a proved derivative; not a `sorry`.
- **J2** (Jacobi split and velocity split). `E = E_pair + T_far - U_far` in the centre frame, and the
  criterion (C): budgets `a, b >= 0` admit angular momentum of size `L` iff
  `L <= s sqrt(2 mu a) + R sqrt(2 nu b)`. Textbook / hand (`r2-g3-s2` section 2). The split is checked
  exactly on three collinear states in the program.
- **J3** (switch rule). (S) is the hysteresis rule: at a change the old gap is `h` times the global
  minimum and the new pair is a minimizer. Read from `s2-hysteresis-dwell-time`.
- **J4** (data). `three_bodies/data/what_staying_needs.csv` lists the 195 residual starts and
  `any_start_map.draw("litmas", n)` is the exact row of start `n`; `-energy(rows).hi` bounds `W` below
  and `-energy(rows).lo` above (outward rounding; monotone, so the decision at the rounded `W` is the
  decision at the true `W`).

No float decides anything. Floats appear only in the printed lines. Every number checked is a
`Fraction`.

## 3. What is proved, exactly

### 3.1 L1: the note-107 mechanics, PROVED (program section A0)

The old hand join J1 said: in the band, `M I <= p^2 (A y^2 + B h^2)` and `U <= (A/y + B)/p`. Both, and
the whole chain that uses them, are now proved by chemlean in general unknowns (no named starts, no
samples), so they hold for **every input and middle body**:

- `the_lagrange_inequality` — for three planar bodies, `L^2 <= 2 T I` with
  `L = sum m_a (x_a w_a - y_a u_a)`, `I = sum m_a (x_a^2 + y_a^2)`,
  `T = sum m_a (u_a^2 + w_a^2)/2`. **Rests on nothing** (proved by completing the square).
- `the_band_inertia_bound` — `M I = sum m_a m_b r_ab^2 <= p^2 (A y^2 + B h^2)`, from
  `r_ij, r_ik <= h p` and `r_jk = y p`. Proved.
- `the_potential_bound` — `U = sum m_a m_b / r_ab <= (A/y + B)/p`, from `r_ij, r_ik >= p` and
  `r_jk = y p`. Proved.
- `the_third_inequality` — `K = 2 W M L^2 <= (M I) U^2`, from `M L^2 <= 2 T (M I)` and `W = U - T`
  (the step `4 W T <= U^2`, i.e. `(U - 2W)^2 >= 0`, is exactly note 107's "third inequality"). Proved.
- `the_combination` — `K <= X Y^2` from `K <= MI U^2`, `MI <= X`, `U <= Y` (all `>= 0`). Proved.
- `the_gate_bound_in_the_band` — chains the last four: in the band with energy `-W` and angular
  momentum of size `L`, **`K <= F_h(y)`**, i.e. `2 W M L^2 <= (A/y+B)^2 (A y^2 + B h^2)`. Proved.
- `the_ratio_derivative_is_exact` — `F_h'(y) = 2 A B (A + B y)(y^3 - h^2)/y^3`, an exact identity.
- `the_sign_step` and `the_ratio_decreases_on_the_unit_interval` — for `0 < y < 1`, `h >= 1`,
  `F_h'(y) < 0`: `F_h` strictly decreases on `(0,1]`. Proved.

So the gate is a finite chain of proved steps. With `K > F_h(1)` and `K > F_h(1+h)` at the level
(exact per level, §3.2) and `K <= F_h(y)` for any band state, a band state with `y in [t, 1+h]` would
give `K <= F_h(y) < K`, a contradiction (the `<` from J-mono). Hence **`y < t` in the band** — the
note-107 exclusion, now proved rather than quoted. This is residual **r35** and discharges the
`note_107_mechanics` / `the_gate_itself_is_note_107` `sorry` the sibling leaves carried.

### 3.2 L2: the exact gate table, and the carry

Re-decided for all 195 starts, 3 middle bodies, `h in {1, 501/500}` (1170 cases), exact `Fraction`
arithmetic:

- **12 of 195 levels are gated** for some middle body, the same set at both `h` (r31):
  `101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987`.
- **183 are ungated**: for every middle body and both `h`, `F_h(1+h) >= K`, so (1) fails at `y = 1+h`
  for **every** real `t in (0,1)`, not only on a grid.
- **Gating pattern by middle body:** 7 levels gated for **all three** bodies (`314, 341, 376, 1102,
  1544, 1947, 1987`), 5 for **exactly one** body (`101` i=1, `551` i=2, `1059` i=0, `1320` i=0,
  `1561` i=1), and 183 for none.

**Carry beyond the band.** The gate is a statement about the **closed** band, so by the mechanics it
holds at every time the shape is in the band, however many visits: the set of band times is contained
in `{t : E_jk(t) < -eta W}`. It uses no floor and no history. But it is **instantaneous**: note 107
section 2 says it is not known to persist after the shape leaves the band, and no step here shows it
does. The carry across a **switch** uses only `y < t < 1`: by Theorem A of
`s2-switch-certificate-carry`, on a level where the gate holds for the shared body, the change of the
pair sharing that body **cannot happen at all** after `t = 0`. So on the 7 fully gated levels the
transfer question is **empty** (M2 reduces to M1 for the same binary); on the 5 partly gated levels,
only changes between the two **non-gated** bodies remain, which the gate does not exclude; on the 183
the gate says nothing.

### 3.3 L3: the 183 witnesses

`every_ungated_level_has_a_state_with_negative_margin` reproduces the certificate of
`r2-g3-s2-switch-state-margin-decision`: on each of the 183 ungated levels an exact state with the
collinear shape `x = r_jk/r_ik = 1 + h`, (S), the level energy `E = -W`, angular momentum of size `L`,
all gaps at least `d = 1/1000`, and margin

    u_Q = E_ik - E = U_j - T_j < 0.

The certificate is the criterion (C) of J2, with exact rational square-root lower bounds: `s < B/W` is
small enough that the pair budget `a >= 0`, the far budget `b > 0`, and
`L <= s sqrt(2 mu a) + R sqrt(2 nu b)` holds at the worst `h` in `[1, 501/500]`. The smallest
certificate gap is `6.88e-06` (level 1783). The margin `u_Q = U_j - T_j` is a function of the **full
state**: with the coarse data `(m, E, L, h, eta, t, G0)` fixed, the witness has `u_Q < 0`. So **no
margin `e'' > 0` that is a function of the state** at the switch exists on any of the 183. This is
r30's state half.

**The refutation is an open condition (new, elementary).** The certificate (C) holds at each witness
with a strictly positive slack (the certificate gap, `>= 6.88e-06`). The quantities in (C) are
continuous in `(s, x, u)` and in the velocity data, so a whole neighbourhood of states with (S) and
`u_Q <= 0` exists in the level, not one isolated point. Hence no perturbation, regularisation, or
generic-position argument can restore a state-level margin: the failure is robust.

### 3.4 L4: the transfer bookkeeping and the state-level refutation

**(a) Transit bound (r35, the time half).** `the_transit_time_arithmetic`: the gap difference
`D = r_ij - r_ik` has `|D'| <= 2V`, so a full crossing of the band costs at least `c = (h-1) d / V` of
time, on which (by §3.2) `E_jk < -eta W`. Hence every switch costs `c` of "binding time", and `N`
switches cost `N c` — a **lower** bound on time per switch (note 107 section 3).

**(b) State-level carry is refuted (r32/r33).**
`the_state_level_carry_is_refuted_at_the_exact_crossing_state` reproduces the exact state of
`m2-band-transfer`: masses `(7/20, 21/100, 11/50)`, all distances rational, `r_ij = r_ik = 1`,
`r_jk = 400/10001`. It has `W > 0`, passes the gate test
`K > max((A+B)^3, (A/2+B)^2 (4A+B))`, has `u_ij > 0` (old pair), and has `u_ik < 0` (new pair), with
the far-body formula equal to the direct energy difference. So **no function of the state alone**
bounds the new pair's margin below by a positive constant: the state-level carry is false as worded.
The additive per-switch form `e - Nc` is unusable on an orbit with more than `e/c` switches
(`s2-switch-certificate-carry` section 4).

## 4. What the finite substrate gives, and what it cannot

The finite substrate — the gate table, the band mechanics (now proved), the 183 witnesses, the transit
bound — is complete and exact. It rules out the **state-level** carry and shows the **additive**
per-switch accounting cannot reach closure for an orbit with infinitely many switches. It does **not**
touch the **orbit-level** question: whether an orbit that starts at an admitted launch can arrive at a
switch state where the new pair's margin is negative. That is section 5.

## 5. The open core, precisely

Four named `sorry`s remain, all genuinely open.

- **R2-a** (`the_witness_is_not_known_to_be_reachable`). On each of the 183 ungated levels a state
  with (S) and `u_Q < 0` exists (§3.3), but nothing shows such a state lies on the **forward orbit of
  an admitted launch**. A validated forward enclosure from the compact launch set, or a backward
  enclosure of the switch state, would decide it. Open.
- **R2-b** (`the_history_bound_R2b_is_open`). A history lower bound `u_Q >= f(e_prev, elapsed)` needs
  `T_j` bounded from the history, which is exactly a bound on the **reachable set** of switch states,
  i.e. R2-a. The two are one question. Open.
- **C-orbit** (`the_orbit_level_carry_is_the_bounded_diameter_claim`). Carry the margin across a
  change of binary on an actual orbit. Open.
- **C-lyap** (`the_lyapunov_function_with_summable_decrease_is_open`). A Lyapunov function `J >= j0 >
  0` with summable decrease across a change of binary. Open; the same target as M1.

**Why the state-level refutation does not close the orbit-level carry.** The exact state of §3.4(b)
has (S), the level data and the gate, and `u_ik < 0`; but it is a **state**, not shown to lie on an
orbit that reaches it from an admitted launch. If no such backward orbit exists, the example says
nothing about the history. The two cases are separated by one validated finite integration for that
state, which is not done here. "State-level carry is refuted" therefore does **not** refute orbit-level
carry.

**The reduction, recorded and not claimed as progress.** The program's
`carrying_a_margin_forces_a_radius_ceiling` shows: if at every turn `u <= 2 B_k/R` and `u >= u* > 0`,
then `R <= 2 B_k/u*` — a carried margin is a radius ceiling. In the other direction a bounded radius
gives the margin. So the orbit-level carry is **equivalent** to `sup_n R_n < infinity`, which is Q_II =
statement P = Herman (CORE-c5-s2tail) and is open for rational starts. The previous attempt of this
leaf presented this as its main result. **It is a reduction, not a solution.** It does not decide any
start, and it is recorded here only as the interface C-orbit must meet, so that the next agent does not
re-derive it. It is *not* a step toward closure, and no new tentative step toward a Lyapunov function is
offered, because the additive form provably fails (§3.4(b)) and the state-level form provably fails
(§3.3, robustly). A summable-decrease rule would be a genuine new object; none is exhibited.

**What would move the core.** Either (i) a validated finite enclosure deciding R2-a for one witness
(a forward box from the launch, or a backward box of the switch state); or (ii) one rational
non-homographic start proved to have the all-time floor, which by C4 of CORE-c5-s2tail would need a
certificate class beyond semialgebraic sets; or (iii) a proof that every rational start with an
all-time floor is homographic (statement P). None is reached here.

## 6. Interface with H, and with the other nodes

The lemma uses **no** H input. The radius-ceiling step of §5 is the outside-H B4/B5 dichotomy (turn
radii bounded `<=>` a common margin `<=>` bounded diameter). If H (owned by the separate H fleet)
supplies a uniform safe-prefix diameter `D_max`, then `sup R_n <= D_max` and the reduction gives the
explicit margin `104 B_min/(441 D_max)`; conversely a margin gives the radius ceiling. H does **not**
supply the decision `sup R_n < infinity` for a given start (that is Q_II), so the interface is: **H, if
it holds, feeds the constant; it does not decide the orbit.** Downstream, the S1 drift leaves would be
fed by the turn margin `u*` only if the per-orbit `Sigma` is returned; that proviso is named `J-S1` in
`b4-s2-tail-b4-finite-turn-margin-no-carry` and is unchecked here.

## 7. Verdict

- **L1 (the note-107 mechanics) is now PROVED** (A0): Lagrange, band inertia, potential bound, the
  third inequality, the chain `K <= F_h(y)`, the exact derivative, and the monotonicity. J1 is
  discharged. Only J-mono (elementary calculus) is hand.
- **The finite substrate is complete and exact**: the gate table (12/195), the gating pattern
  (7/5/183), the band exclusion as exact arithmetic on every gated pair, the 183 exact witnesses with
  `u_Q < 0` (and, new, an open family of them), and the transit time `c`.
- **The state-level carry is refuted** by an exact crossing state, robustly.
- **The orbit-level carry is open**, equivalent to `sup R_n < infinity` = Q_II = statement P = Herman;
  the equivalence is recorded as an interface, not offered as progress. No Lyapunov function with
  summable decrease is exhibited.

Overall status: **reduced.** `status = proved` and `strict_closed = true` require every step shown
with no `sorry`, no read-only join and no open reduction; here the four open pieces (R2-a, R2-b,
C-orbit, C-lyap) and the hand joins (J-mono, J2, J3, J4) rule that out, though L1 is now proved.

## 8. What this supersedes

This is a Sonnet-only re-run of the transfer space. It **supersedes**, for the transfer question, the
parts of `b4-s2-tail-b4-finite-gate-history-density` (residuals r30, r31, r35) and of
`b4-s2-tail-b4-finite-turn-margin-no-carry` (residuals r32, r33) that overlap it, with the same
verdicts except that the note-107 mechanics are now proved rather than hand. It also reproduces the
witness certificate of `r2-g3-s2-switch-state-margin-decision` and the crossing state of
`m2-band-transfer`. It claims no closure any sibling did not already have.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-switch-gate-transfers.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-switch-gate-transfers.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-switch-gate-transfers.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-switch-gate-transfers.chem.py
```

All exit 0. `chemlean` prints:

```
gate table: 12 of 195 gated at h=1 and h=501/500; 183 ungated; ok
gating pattern: 7 fully / 5 partly / 183 none; ok
witnesses: 183 exact states with u_Q < 0; smallest certificate gap 6.88e-06 at level 1783
state-level carry refuted at the exact crossing state; ok
three_bodies/leaves/b4-s2-tail-switch-gate-transfers.chem.py: not finished (25 theorems; resting 4 on
sorry, 9 on assumptions)
```

`--sorries` lists exactly four: `the_witness_is_not_known_to_be_reachable` (R2-a),
`the_history_bound_R2b_is_open` (R2-b), `the_orbit_level_carry_is_the_bounded_diameter_claim`
(C-orbit), `the_lyapunov_function_with_summable_decrease_is_open` (C-lyap). The former fifth,
`note_107_band_geometry`, is gone. New in this run: `the_lagrange_inequality` and
`the_ratio_derivative_is_exact` rest on **nothing but their own numbers**; the rest of A0 rests only on
their stated hypotheses. Soundness probe: a deliberately false variant of `the_band_inertia_bound`
(dropping `rik <= h p`) was rejected by chemlean with an explicit case, so the new step is genuinely
checked, not trusted. Full tests, repo-wide ruff, and `--sorries` on `general_theorem.chem.py` are
deferred to the final judge. No other file was edited; nothing was committed.
