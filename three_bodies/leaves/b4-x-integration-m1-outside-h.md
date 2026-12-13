# b4-x-integration-m1-outside-h: M1 outside the polar band, integrated

Group `x-integration` of the non-H fleet. This is the M1-outside-H sibling of
[b4-x-integration-uniform-margin](b4-x-integration-uniform-margin.md); it covers the margin,
the circular launch and the same-pair re-entry, and the positive-route obstruction. Program:
[b4-x-integration-m1-outside-h.chem.py](b4-x-integration-m1-outside-h.chem.py)
(`uv run chemlean FILE`: 26 theorems; `--sorries` lists 10 resting on `sorry` plus the assembly).

Inventory residuals covered: **x-integration-r52** (c1 drift), **r53** (c2 M1), **r54** (circular
launch: corrected J4, J5', J6'), **r55** (same-pair re-entry loss `S^-3/2` and the next-launch pair
identity), **r56** (no summable shortcut), **r57** (the tangency class `T_d`).

**Status: reduced.** `strict_closed = false`. The obligation is cut into named pieces; **no node is
closed, no rational start is decided in either direction, no H theorem is assumed, and no polar
(isosceles) instance is used in the outside-band positive case.** Two things changed this round,
both against the previous version of this leaf:

* **r56 is now proved outright, for every exponent, with no `sorry`** (§3.1). The limit step the
  previous version left to the reader as `the_monotone_decay_reaches_zero` is discharged by
  chemlean's `for_each_n`. So `no_per_trip_exponent_bound_forces_a_uniform_margin` is a theorem.
* **The r54 reduction in the previous version is stale and is corrected** (§4.3). The `J7m` knot it
  named is dissolved in the current `b4-m1-margin-c9-circular-launch-j4-repair`; range (iii) now
  closes on the interfaces `J4'-mode` + `J5'` + `R1` + `J-e`. The named `sorry`
  `the_j7m_shifted_residue` is removed and replaced by `J4'-mode` and `J-e`.

## 0. Verdict in one place

| Residual | Piece | Where it stands |
| --- | --- | --- |
| r52 | c1 drift / one margin for all trips | **proved-conditional**: the H-free turn sandwich with one diameter bound; the per-trip-sum alternative is **proved impossible** (r56) |
| r53 | c2 M1 (structural) | **reduced**: unequal pair to GMPS `U`+`LS` (unread); equal pair to the splitting `H6b`+`H6c` (new math) |
| r54 | circular launch J4/J5/J6 | **reduced, corrected**: J4 refuted mode-summed, repaired mode-separated (`J4'`); J5' proved; range (iii) now closes on `J4'-mode`+`J5'`+`R1`+`J-e` (the `J7m` knot is dissolved) |
| r55 | same-pair re-entry loss and pair identity `ID` | **proved-conditional** for the loss `S^-3/2`; the next-launch pair identity is **open** (node S2) |
| r56 | no summable shortcut | **proved, sorry-free**: no per-trip exponent bound forces a margin |
| r57 | tangency class `T_d` | **proved**: `T_d` has a rational point; **proved**: no open certificate at `T_d`, on rational data; **proved**: the rational `T_d` points are rigid; **open**: `T_d^exc` meets M1 |
| — | the first rational M1 start with a uniform margin | **not produced**; the only constructive route is H's domain and non-M1 |

## 1. The obligation, exactly

Fix `G = 1`, rational masses, `E < 0`, hit distance `d > 0`, `NOHIT(d)` on `[0, inf)`. A **turn**
is `R' = 0`, `R'' <= 0`, `R >= S1` (`S1 = max(8 rho, 2C/K)`, `fact_what_is_left`); the inner pair
`{i,j}` is nearest and the far body `k` sits at `R = |Y|` from the pair centre. The turn margin is
`u = E_pair - E`, the launch margin `J = |s|^2 - 2 kappa d + kappa d^2/a`, `kappa = m_i + m_j`.
**M1 outside the polar band** means: the same `{i,j}` at every turn `n >= n0`, with infinitely many
launches, `NOHIT(d)`, no positive-speed escape, and the start outside `Z_delta`.

The parent asks for **one margin for all trips**: `S >= S_0`, `u_* > 0`, `j_* > 0`, depending on the
start but not on `n`, with `u_n >= u_*`, `J_n >= j_*` for every `n`, and a finite checkable reason.
Or a start where no such certificate exists. The group adopts the judge's rescoping
(`CORE-c1-drift` §4.1): this is **B-certification plus the compact floor**, not a sum of per-trip
drift losses. By `c2-m1-c4` Theorem 1 the right object is per start, not per family; an all-orbit
lemma is false (`CORE-c2-m1`, the GMPS set `X`).

## 2. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [b4-m1-margin-positive-01](b4-m1-margin-positive-01-compact-trichotomy.md), [a3](b4-m1-margin-a3-per-start-trichotomy.md) | **read in full.** The H-free margin equivalence; the turn sandwich `c = 275/686`; the per-start trichotomy. |
| [b4-m1-margin-negative-06](b4-m1-margin-negative-06-mechanism-dichotomy.md) | **read in full.** Theorem A (no exponent bound yields a margin, every real `q`), Theorem B (the mechanisms collapse to a radius bound), Theorem C. Its limit `sorry` (`the_monotone_decay_has_limit_zero`) is the one §3.1 now discharges. |
| [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md) | **read in full.** The abstract class `A`; the divergent member; "no summability closes M1". |
| [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md) | **read in full.** Lemma S and Corollary 2 (no open certificate at `T_d`); the rational-points caveat of §5–6. |
| [b4-m1-margin-c9-circular-launch-j4-repair](b4-m1-margin-c9-circular-launch-j4-repair.md) | **read in full.** J4' (mode-separated); J5' at `p = 3 mod 4`; J6'; the corrected residue lemma J7m'; the interfaces `J4'-mode`, `R1`, `J-e`. **This is the revised version** (see §4.3). |
| [r2-g2-m1-circular-launch-j4-order-audit](r2-g2-m1-circular-launch-j4-order-audit.md) | **read in full.** Rule B refuted; the early mode-summed poles at orders 26, 29, 32. |
| [m1o-equal-mass-circular-launch](m1o-equal-mass-circular-launch.md) | **read** (header, §1, §5, joins). Range (iii); the clock at `p = 3 mod 4`. |
| [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) | **read in full.** Loss `S^-3/2`, sharpness, `c_* = (9/40) mu a0^2 e0 |s0|/(kappa sqrt Gamma)`. |
| [r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md) | **read in full.** The box test; the exact rational tied re-entry; the S2 handoff. |
| [c2-m1-c4](c2-m1-c4-rescope-node-m1.md), [c2-m1-a2](c2-m1-a2-gmps-dictionary.md), [c2-m1-b4](c2-m1-b4-audit-where-gmps-use-n3.md) | **read in full.** The per-start trichotomy; the GMPS dictionary `U`,`LS`; the equal-mass splitting residual. |
| [b4-m1-margin-b7-equal-mass-splitting-h6b-h6c](b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.md) | **read in full.** H6b/H6c; **b7 read GMPS Appendix C**, so the "GMPS unread" caveat is narrowed (below). |
| [b4-m1-margin-positive-09-tangency-mod](b4-m1-margin-positive-09-tangency-mod.md) | **read in full.** The rational `T_d` point; `T_d^exc ∩ M1` open. |
| [b4-x-integration-spine](b4-x-integration-spine.md), [b4-x-integration-uniform-margin](b4-x-integration-uniform-margin.md) | **read in full.** The assembly layer; the sibling M1 statement. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | read. |
| GMPS (arXiv:2207.14351) | **Appendix C read** (by `b7`); Prop 4.2, Thm 4.3, eq. (161) read (by `b7`); **sections 5, 7, 9–12 and Appendices A, B unread by every leaf.** |
| Herman, Chazy, McGehee, FHL, Moser, Liouville, Baire, Tarski–Seidenberg, Pila–Wilkie, Turing | **quoted, not read.** Each is a named `sorry` where load-bearing, or named for orientation only. |

Joins made by reading (no program checks them; each a named `sorry` in the program or a hand step):

* **J-chazy.** `X = B ⊔ O ⊔ P`. Used only as logic on limsup/liminf.
* **J-sand.** The turn sandwich `c B_k <= u R <= Cup B_k`, `c = 275/686`, `Cup = 345/343`
  (`b4-m2-transfers-uniform-turn-sandwich`; its two calculus `sorry`s stand there).
* **J-scale.** `mu(s_lam x) = lam mu(x)` (`c1-a4` Lemma S, hand-proved). The program checks only its
  algebraic core (the scaling of the exact Euler orbit and the rationality of `lam = mu^2`).
* **J-rigid.** A relative equilibrium has all three gaps constant, so there is no launch and no turn;
  hence it is not an M1 start. Hand reading of "turn" as a crossing of `R = S`.
* **J-polar-iso.** Every isosceles state is polar (`Theta = 0`), so the family lies in `Z_delta`
  (`c1-b1` §8, `c2-m1-c2` §6, `CORE-c1` §4.3).
* **J-S2.** Node S2 carries the pair from the inward crossing to the next outward crossing.
* **J-U, J-LS.** GMPS uniform control and large-symbol excursion. **Quoted, not read.**
* **J-H6.** The equal-mass second-order splitting `H6b` and the ring modulation `H6c`.
* **J-J4.** The mode-separated clock `J4'`, its separation `J4'-mode`, and `J5'`, `R1`, `J-e`
  (`b4-m1-margin-c9`, revised).
* **J-H.** The polar band emits only `H_invariant_theorem`; no H theorem is assumed here.

## 3. What is new in this version

### 3.1 r56: no per-trip exponent bound forces a margin — now proved, sorry-free

> **Theorem (no uniform margin from per-trip bounds).** For every real `q` and every `K > 0`, the
> class `E(q,K)` of positive sequences with `|u_{n+1} - u_n| <= K u_n^q` contains a sequence with
> `inf_n u_n = 0`.

The engine is unchanged from `b4-m1-margin-negative-06` Theorem A: for `q <= 3` the cubic orbit
`u_{n+1} = u_n - K u_n^3` lies in `E(q,K)` because `u^3 <= u^q` on `(0,1]`; for `q >= 3` the orbit
`u_{n+1} = u_n - K u_n^q` lies in `E(q,K)` with equality in the bound. Each satisfies the exact
one-step identity below, so `1/u_n^2` (resp. `1/u_n^{q-1}`) grows linearly.

> **The new step (the limit).** The previous version left "a monotone positive `u_n` with
> `1/u_n^2 >= 1/u_0^2 + 2n` has `lim u_n = 0`" as the `sorry` `the_monotone_decay_reaches_zero`,
> with `chemlean has no limits`. It can be shown without limits: the statement **"no `m > 0` has
> `u_n >= m` for every `n`"** is finite. With `count = 1/u_n^2` (or `1/u_n^{q-1}`) and the growth
> `count >= step`, `step` as large as one likes, the margin assumption gives `count m^2 <= 1` for
> each `n`; then `for_each_n` takes the `n` that makes `count m^2 >= 2` (Archimedes) and shows
> `m <= 0`. So there is no positive uniform margin — no limit step, no `sorry`.

Program: `the_cubic_one_step_raises_the_inverse_square_by_two` (the polynomial inequality
`(1 - u^2)^2 (1 + 2u^2) <= 1` for the arbitrary unknown `u`), `the_high_exponent_one_step_raises_the_inverse_power`
(the convexity inequality `(1 - z)^r (1 + r z) <= 1` at `r = 3, 4`; valid for every real `r >= 1` by
convexity of `(1 - z)^{-r}`, so for every `q`), `the_cubic_margin_stays_in_the_error_class_for_every_low_exponent`,
`no_margin_survives_any_per_trip_exponent` (`for_each_n`), and the assembly
`no_per_trip_exponent_bound_forces_a_uniform_margin`. None rests on a `sorry`. **Consequence.** The
r52/r56 impossibility redirects the parent from "sum the per-trip losses" to a structural bound on
the turn radii: raising the exponent is not a mechanism.

### 3.2 r57: the rational scaling cone, and rigid `T_d` points

> **Theorem (rational cone).** Let `s_lam(q,v) = (lam q, lam^(-1/2) v)` and `lam = mu^2` for rational
> `mu`. The exact rational Euler point `x_E` gives exact rational starts `s_{mu^2}(x_E)`; along the
> cone `mu(s_{mu^2} x_E) = 5 mu^2`, so against the fixed `d = 5` the cone carries an exact rational
> **HIT** start (`mu < 1`), the exact rational **`T_d`** point (`mu = 1`), and an exact rational
> **`B_strict`** start (`mu > 1`). Hence **no open (start-open) test is sound at the exact rational
> point `x_E` of `T_d`**, and it fails on rational data.

This is `c1-a4` Corollary 2 made fully rational. `c1-a4` proved the scaling bound for general `x` and
had only the irrational Lagrange family for non-emptiness; the previous version of this leaf used
sample fractions at the rational Euler point. Here every witness is an exact rational start.

> **Theorem (rigid points are not M1).** `x_E` and every `s_{mu^2}(x_E)` have all three gaps constant
> (`5,5,10` scaled by `mu^2`), so the far radius is constant, there is no launch and no turn, and the
> start is **not** an M1 start. In particular the rational points of `T_d` this leaf exhibits lie in
> `T_d \ T_d^exc` and do **not** decide `T_d^exc ∩ M1`. (`c1-a4` §5 called the rational points of
> `T_d` open; `positive-09` settled existence; this fixes their M1 status.)

Program: `the_rational_scaling_cone_carries_every_fate_on_rational_data`,
`the_rigid_relative_equilibria_are_never_in_M1`.

### 3.3 The precise impossibility that redirects the parent

Nothing above decides M1. What is proved, and what the parent must take instead of an open
certificate:

> **No total open certificate scheme for M1 outside the band exists.** A sound scheme whose
> acceptance sets are open in the start cannot be total. Two bars: (i) an open `(B)`-certificate
> anywhere forces an open set of non-wandering points (`c2-m1-c4` Theorem 2c: from Liouville + Baire
> + ODE continuation, H-free); and (ii) near the GMPS set `cl(X)` no open certificate establishes
> `(B)` at all, even at periodic points where `(B)` is true (`c2-m1-c4` Theorem 3, conditional on
> GMPS). At `T_d` the bar is unconditional (`c1-a4` Corollary 2; §3.2).

So an M1 start with a uniform margin is a start in class (i) of `c2-m1-c4`, and its certificate must
be **non-open** (an exact periodic orbit, a torus with exact frequencies, an explicit bounded part of
a hyperbolic set) — or the start is handed to node O, R or T3. The repo has no such certificate
outside the polar band, and the only constructive mechanism on the table (the invariant circle of
`c1-b7`) is polar (§5). **This is the redirect: the positive obligation of M1-outside-band is not a
missing estimate; it is a missing non-open exact certificate, and no instance exists in the repo.**

## 4. The six residuals, assembled

### 4.1 r52 — the margin is compactness, not a drift sum

By `r2-g1-drift-uniform-S-star` (`CORE-c1-drift` §1), `J_n >= j_*` at launch already gives the
one-excursion floors; c1 is the demand for a fresh `j_*` at every launch. Under M1 and `RET` (no
final outward leg), `b4-m1-margin-positive-01` and `a3` prove the equivalence: a uniform turn margin
`u >= u_* > 0` holds **iff** the turn radii are bounded (`sup_n R_n < inf`), and then it is read off
the turn sandwich against one diameter bound: at every turn `c B_min <= u R` and `R <= D`, so
`u >= c B_min / D`. This uses **no H** (the diameter bound is the hypothesis, not sourced from a
band) and **no sum over trips** — the same `D` is read at each turn. The program checks the numeric
core `u >= c B_min/D` exactly. The honest caveats: the direction "bounded diameter ⇒ margin" needs
the trip maximum to be at a turn and Painlevé continuation; the converse needs `RET`. The
compact-phase floor (hard core c5) is a *different* obligation and is not supplied here. **r52 is
proved-conditional on the sandwich and `RET`.**

### 4.2 r53 — c2, the structural statement, split by pair type

**(a) Unequal inner masses.** `c2-m1-a2` writes the GMPS counterexample in the repo's terms,
conditional on two extractions from proofs **no leaf read**:

* **U:** on every orbit of `X`, for all time `c1 L0^2 <= |q| <= c2 L0^2` and `|Q| >= 2|q|`;
* **LS:** increasing `r_-, r_+` with `r_-(w) -> inf`, and the far apocentre on the `k`-th return of
  a symbol-`omega` orbit of `X` lying in `[r_-(omega_k), r_+(omega_k)]`.

With `U`,`LS`, a real planar `NOHIT(d)` orbit outside the band keeps the same pair and has
`sup_n R_n = inf`, so `liminf u_n = 0` (`c2-m1-a3`; `b4-m1-margin-negative-05` Corollary 6.1). So M1
is **not** an all-orbit property. This is a **real** statement only; the orbit is not rational.
`c2-m1-a5` sharpens it: every GMPS threshold is existential, so the regime test decides no exact
rational start. The branch is a reading task, not new mathematics, and it is **not done**.

**(b) Equal inner masses.** With `m_i = m_j` the odd harmonics vanish (`c2-m1-b1`); the one new piece
is a **second-order splitting estimate** `H6b` (the linear-in-`z` first harmonic to
`o(Theta^(-3/2)) e^(-a)`, the power-law linear part to `o(Theta^-6)`) and the ring modulation `H6c`.
This is new mathematics; `b7` sharpened the target and showed the `m = 0` term sits at GMPS's Lemma
C.2 error floor, so no printed GMPS estimate reaches it. Neither decides a rational start.
**r53 is reduced** to `U`+`LS` (reading) or `H6b`+`H6c` (new math).

### 4.3 r54 — circular launch: J4 repaired, J5' proved (**corrected**)

The old rule B — "`p^j J`, read at the launch with all modes summed, is `p`-integral through
`N' = 4p+2+3j`, residue (5.1)" — is **refuted** (`r2-g2-m1-circular-launch-j4-order-audit`): at
`p = 7` the whole series already has poles of valuation `-1,-2,-3` at orders `26, 29, 32`
(below `N' = 33`), in the modes `±4, ±6, ±8`. The repair (`b4-m1-margin-c9`) is **mode by mode**:

> **J4'** the `±2p` modes of `p^j J` are `p`-integral through `N'_j = 4p+2+3j`, vanish mod `p`
> below it, and carry the residue (5.1) at `N'_j` (computed exactly at `p = 7`, `j = 1, 2`).

The program checks the counts (`N'_1 = 33`, `N'_2 = 36`, clock mode `±14`) and that the early
mode-summed poles are never in the clock mode. **J5'** is proved-conditional on textbook algebra and
works at a prime `p = 3 mod 4` (the program checks `7 = 3 mod 4`). **J6'** holds in the box
(`w^2 >= 61K/32`, `3w^2 - K >= 151K/32`).

**The correction (new this round).** The previous version of this leaf read the older c9 sketch,
found the residue vanishing at the constant point on `m > 0` arcs, and reduced range (iii) to an open
`J7m`. **That is stale.** The revised `b4-m1-margin-c9` reads the residue as a **power series in the
arc parameter** and constrains its **leading** coefficient, not its constant term; its Lemma J7m'
then forces `e_1^2 + e_2^2` to vanish identically on any range-(iii) arc, and the only such arc (the
circular Sitnikov family, `e` on the normal axis) violates the tilt condition (T). So **range (iii)
closes**, conditional on the interfaces `J4'-mode` (the arc forces the `±2p` component to vanish),
`J5'`, `R1`, and `J-e` (J4' for every prime). The named `sorry` `the_j7m_shifted_residue` is removed;
`the_mode_separation_of_the_2p_clock` and `the_mode_2p_pole_law_for_every_prime` take its place.
**r54 is reduced** to those four interfaces; the old `J7m` knot is gone.

### 4.4 r55 — same-pair re-entry: loss `S^-3/2`, and the pair identity is S2

**The loss.** The claimed floor `d - C S^-2` is **false** (`m1o-reentry-same-pair-gap-floor`
Theorem B): for planar radial launches the gap on the inward leg falls below `d - c_* S^-3/2`, with
`c_* = (9/40) mu a0^2 e0 |s0| / (kappa sqrt Gamma)`. The corrected floor `d' = d - C S^-3/2` is
proved (Theorem A) with an explicit `S_0` and no eccentricity floor. The program checks the two
constants `(18/5)/8 = 9/20 = 2(9/40)` and that `S^-3/2` beats every `S^-2`. The energy drift is only
`O(S^-3)`; the spin drift is `O(S^-3/2)`, constant in `n`, so the sum over trips **diverges** — the
per-trip-sum route is closed by r56 (§3.1).

**The pair identity `ID`.** At the inward crossing the next launch pair is **not** readable from the
re-entry box; between the crossings the third body is inside `S`, the tide is `O(1)`, and the pair
can change (node S2). `r2-g4-ledger-L4` makes this exact: its box test `decide`/`route` is sound and
complete for a strict minimum, but `L4` exhibits an **exact rational `E < 0` start** that re-enters
`R = S` with the two smallest gaps tied, so for that start every enclosure gives "undecided". The
program checks its arithmetic (`E = -10207/510000 < 0`, pair `{a,b}` strictly nearest). So `ID` is a
genuine S2 obligation, named `compact_phase_carries_the_pair`; it is **not** reducible to the re-entry
state. **r55's loss is proved-conditional; `ID` is open (node S2).**

### 4.5 r56 — no summable shortcut (proved, §3.1)

See §3.1. **r56 is proved, sorry-free.**

### 4.6 r57 — the tangency class `T_d` (§3.2)

> **Theorem (rational point).** `q = ((-5,0),(0,0),(5,0))`, `v = ((0,-1/2),(0,0),(0,1/2))`, masses
> `1`, `G = 1`, is an exact rational bounded global solution with least gap `5 = d` for all time.
> So `T_d` (strict reading of hit) has an exact rational point.

The program checks the force balance (`1/25 + 1/100 = 1/20 = -(1/100) q_1`), the constant gaps, and
`E = -1/4 < 0`. **§3.2** adds the rational scaling cone and the rigid status. Whether `T_d^exc ∩ M1`
is non-empty stays **open** (`positive-09` Theorem TD-4 reduces it to a vanishing-launch-margin
equality). **r57's rational existence and no-open-certificate are proved; `T_d^exc ∩ M1` is open.**

## 5. The positive route: the first rational M1 start with a uniform margin

### 5.1 What c1-b7 asks

`CORE-c1-drift` §6 proposes the lemma `c1-b7-nearly-circular-pair-traps-M1-starts` in the isosceles
units of `c1-b4`: an exactly circular pair at the fixed point `x_c` of the half map `Q`, an invariant
circle `Gamma` of `Q` around `x_c` (FHL `n = 1` / a Moser twist), and a tube check so that every
rational start inside `Gamma` is in M1 with `u_n >= delta_E` and `J_n >= j_*`. That is the only
proposed route to a **first rational start provably in M1 with a certified uniform margin**. (The
leaf `c1-b7-*` does **not** exist; the obligation lives in `CORE-c1-drift` §6.)

### 5.2 Why it does not produce the start

Three independent obstructions, each from a leaf read in full:

1. **The route is H's domain.** `b4-m1-margin-a9` and `a10` show the whole isosceles locus is polar
   (`Theta = 0`, J-polar-iso), so it lies in the band `Z_delta`: every positive result of the family
   is subtree H's. This leaf claims none; the H fleet owns the separating-circle obligation.
2. **The route cannot be instantiated in the M1-relevant region.** `a10` §3: FHL `n = 1` needs `P`
   defined on a full annulus with a uniform return and a validated complex strip. In regime B the
   escape set is open and `P` is undefined on it; at the threshold `kappa = 1/4` the parabolic set
   does the same. The one annulus where `P` *is* defined with a uniform return is the collar of the
   Euler orbit `dD`, whose trapped orbits are **not M1** (`r_+^2 + Z_T^2 <= 29/4 < 144 = S_0^2`).
3. **Outside the band, no positive instance is on the table** (§4.2): the unequal-mass branch needs
   `U`+`LS` (unread); the equal-mass branch needs `H6b`+`H6c` (new math).

### 5.3 What the parent must take

The precise impossibility of §3.3: the only sound method outside the band at a general point is a
**non-open exact certificate**, and at `T_d` it is *required* (§3.2: no open test is sound on
rational data). The repo has no such certificate. So the first rational M1 start is expected to need
route (B) — an exact periodic orbit, an exact torus, or an explicit bounded hyperbolic part — whose
construction the repo does not contain; or the positive obligation is genuinely H's. The parent
should read `M1 outside the band` as **"the non-open per-start certificate problem"**, with the H
interface named (§7).

## 6. Cross-node completeness, and the stale corrections

Read against `B-NONH-AUDIT.md` §11 (99 x-integration residuals), the omissions that block a non-H
proof of `D`:

| Gap | Group(s) | Status |
| --- | --- | --- |
| No assembly program is wired into `general_theorem.chem.py` (the parent is the sole direct `sorry`) | x-integration | **open**; the spine proves the composition only |
| GMPS `U`, `LS` (unequal pair) | m1-margin, o-oscillatory, s2-tail, t-termination | **open**, source essentially unread (r53, r88) |
| `H6b`/`H6c` (equal pair) | m1-margin | **open**, new math (r53) |
| circular-launch `J4'-mode`, `J-e` (the corrected r54 knot) | m1-margin | **open** (r54) |
| `T_d^exc ∩ M1`; rational points of `X` | m1-margin, r-return | **open** (r57) |
| compact-tail spin floor / `NB(d,S1)`, `Q_II` | s2-tail | **open** |
| `P2` equality `Delta = 0`, `Z_Q` finite certificate | p-parabolic | **open** (c3) |
| `T3` coverage / hardness; c4 Herman and the Zariski-dense start | t-termination | **open** (c4) |
| `R`/`M0` bounded-diameter equivalence and `AP` at records | r-return | **open** |

**Corrections found this round, carried where they bite.**

* **r54 is stale in the previous version of this leaf and in any index copied from it.** The `J7m`
  knot is dissolved in the revised `b4-m1-margin-c9`; the interfaces are `J4'-mode`, `J5'`, `R1`,
  `J-e`. Anywhere `J7m` still appears as an open r54 obligation, it should be replaced.
* **The "GMPS fully unread" caveat is now too strong.** `b4-m1-margin-b7` read Prop 4.2, Thm 4.3,
  eq. (161) and Appendix C; sections 5, 7, 9–12 and Appendices A, B remain unread. Nothing rests on
  the read parts beyond what `b7` states.
* **The carried corrections of `CONTINUE.md` that bite here**: the re-entry loss is `S^(-3/2)` not
  `S^(-2)` (§4.4); the S1 distance test holds for `d <= a`, not `d <= 2a`. The others (T3 zero
  measure, notes 183/184/187, note 89, H41 uniformity, the grid route) are carried by their own
  groups.

The one structural omission the audit names, and this leaf confirms: **the missing assembly layer is
larger than any missing leaf** — and this leaf shows the M1 wire cannot be made unconditional: it
terminates in the open pieces of the table above.

## 7. What is proved, what is open, the sorries and the joins

**Proved here (checked by the program, exact arithmetic).**

* The per-start trichotomy `B / O / P` is exhaustive and mutually exclusive.
* **No per-trip exponent bound forces a uniform margin — for every exponent, with no `sorry`**
  (§3.1).
* The outer Euler start is an exact rational point of `T_d`: force balance, constant gaps, `E = -1/4`.
* The rational scaling cone carries rational HIT/`T_d`/`B_strict` starts, so no open test is sound at
  the rational `T_d` point; the rigid starts are not M1 (§3.2).
* The re-entry sharpness constants (`(18/5)/8 = 9/20 = 2(9/40)`, `S^-3/2 >= S^-2`).
* The corrected J4 counts at `p = 7` and `p = 3 mod 4`.
* The re-entry handoff start is exact rational with `E < 0`.
* The H-free margin numeric core `u >= c B_min/D`.

**Proved-conditional (on the named inputs of §2).** The margin equivalence (turn sandwich, S2,
Painlevé); the isosceles threshold sum-of-squares; the `(B)` object is exactly `B`.

**Open.** `U`, `LS` (unread source); `H6b`, `H6c` (new math); `J4'-mode`, `J-e` (corrected r54);
the next-launch pair identity (node S2); `T_d^exc ∩ M1`; the divergent-class realisability by the
true trip map; the first rational M1 start with a uniform margin. **No node is closed.**

**Named `sorries` (10, from the program).** `gmps_uniform_control_U`, `gmps_large_symbol_ls`,
`equal_mass_second_order_splitting_H6b`, `equal_mass_ring_modulation_H6c`,
`the_mode_separation_of_the_2p_clock`, `the_mode_2p_pole_law_for_every_prime`,
`whether_the_excursion_part_of_T_d_meets_M1`,
`a_divergent_margin_member_is_realised_by_the_true_trip_map`, `the_isosceles_family_is_polar`,
`the_h_interface_is_left_to_the_h_fleet`, plus the assembly that calls them. No refuted leaf is used
as a premise.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-x-integration-m1-outside-h.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-m1-outside-h.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-m1-outside-h.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-m1-outside-h.chem.py
```

Exact results. The first prints the `@main` line and
`not finished (26 theorems; resting 11 on sorry, 7 on assumptions)`, exit 0. `--sorries` lists the
10 named gaps above, each with what it must show. `ruff check` prints `All checks passed!` and
`ruff format --check` prints `1 file already formatted`. No float literal appears; the one float
figure (the collar `Z_T`) is quoted from `c1-a5`/`a10` as evidence only and nothing rests on it.
`general_theorem.chem.py` and chemlean were not touched, so the general theorem's sorry list is
unchanged; `ruff`/`pytest` and `--sorries` on `general_theorem.chem.py` belong to the final judge.
