# b4-o-oscillatory-c9-m1-interface, second pass: the M1/H interface re-pinned, and a precise obstruction for the equal-inner-mass splitting

Group **o-oscillatory** (serves O1, O2, O3 and the cross-node M1/H assembly). Residual IDs:
**o-oscillatory-r49** (GMPS U/LS) and **o-oscillatory-r50** (equal-inner-mass T1-T4). Both are **real
existence** statements; no rational start is decided here.
Program: [b4-o-oscillatory-c9-m1-interface.chem.py](b4-o-oscillatory-c9-m1-interface.chem.py)
(44 theorems; 12 named `sorry`s; the rest exact algebra or stated assumptions).

**Status: reduced.** This pass supersedes the predecessor draft. It does **not** repeat its reduction.
Three things change, and each is sharper:

1. **U is no longer one read-only join.** It is factored (section 3) into three named GMPS read
   statements composed with **one named FLOW premise `U-esc`**: on every excursion of `X` the far
   body's McGehee coordinates stay bounded. `U-esc` is exactly the blocking step, and it is not in
   GMPS Theorem 1.4, which is a statement about the map `P^M` on the section, not the flow between
   sections.
2. **The LS "no rate" remark is turned into a checked obstruction** (section 4): two positive
   decreasing width profiles, both consistent with GMPS Proposition 6.4's stated content, give
   apocentres differing by an unbounded factor, so no return count `n(B)` follows. O2's demand for a
   named constant is therefore not met for LS by the paper, and this is provable, not a reading gap.
3. **The equal-mass "T2 is open" remark becomes a precise obstruction** (sections 5-6): the
   equal-mass elliptic center is the origin, **outside** GMPS's annulus `D0`; the leading scattering
   map `(45)` at `A3 = 0` is rotation-equivariant; its only non-equivariant term carries `A3`, which is
   proportional to `N3 = 0`; and GMPS's stated precision on the channel difference is **polynomial**
   `Theta^-5` (an upper bound, no lower bound, no difference computed), while the only stated quantity
   that distinguishes the channels is the center offset `(48)` (exponentially small in the
   unequal-mass case, and `0` at `N3 = 0`). Hence T2 is new mathematics, and T3
   is **not** GMPS Theorem 4.7 read off — it needs the T2 zero. (The predecessor called T3 "GMPS's own
   step on a covered domain"; that is corrected.)

Strict closure: **no** — `U-esc`, `U1`, `U2`, `LS`, the H input and T1-T4 are all open or read-only
joins, and T2 is open new mathematics. No theorem is weakened and no bound widened; the refuted or
absent sub-claims are named, not closed.

## 0. What the predecessor claimed, and what this pass changes

The predecessor consolidated `b4-o-oscillatory-real-gmps-control` and
`b4-o-oscillatory-real-equal-mass` into one interface leaf: it stated the M1/H dichotomy, called `U`
and `LS` "read-only joins from GMPS", and reduced the equal-mass case to T1-T4 with T2 open. It read
GMPS only **through** the sibling leaves. This pass **opens GMPS directly** and sharpens each of the
three claims, as listed above. The exact-algebra content of the predecessor (the dichotomy, the `U`
sandwich, the scaling, the dictionary, the equal-mass input, the leading commutator) is kept and
extended; nothing is deleted.

## 1. Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS = M. Guardia, P. Martin, J. Paradela, T. M. Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351v1 (28 Jul 2022) | **Read directly this pass** (extracted text `/tmp/gmps-read-u/gmps.txt`, 536 kB): Thms 1.3, 1.4 (Sec. 1.1); Sec. 3 (eqs (8)-(21)); Thms 4.3, 4.5, 4.7, Prop 4.6, eqs (44)-(51); Sec. 5.1 (the Hamiltonian `J`, the pointwise relation after (53)-(54), eq (54)); Prop 6.4, Thm 6.3 and the paragraph after (Sec. 6). **Not read:** the proofs of Sec. 5, 7, 9-12 and App. A, B. |
| `c2-m1-a1` (turn identity), `c2-m1-a3` (unequal-pair (N)), `c2-m1-b5` (equal-mass reduction), `c5-s2tail-A1` (join J-G), `CORE-c2-m1` (the judge) | **read.** |
| `b4-o-oscillatory-real-gmps-control.md`, `b4-o-oscillatory-real-equal-mass.md` (predecessors), `b4-o-oscillatory-c1-note143.md` (the alternative route) | **read.** |
| notes 41, 142, 143 | **read** (via `b4-o-oscillatory-c1-note143`). The mass-agnostic matched-limit route. |
| Alekseev, BFM, Sitnikov, Moser, Chazy, Fejoz, Herman | **not read.** Named as leads; nothing here rests on them. |

No float run is used. Every join a program does not check is a named `sorry` (section 8).

## 2. The M1/H interface, exact

Node M1 of `LEAF_B.md`: *same binary and a returning visit, propagate membership through re-entry and
the next launch, preserving one common margin.* The turn identity (`c2-m1-a1`) makes it one quantity.
At a far turn `n`, radius `R_n = |Y(t_n)|` and margin `u_n = I(t_n) - E`:

> **Turn identity.** `(275/686) B <= u_n R_n <= (345/343) B` at every far turn, `B > 0` fixed.

The constant `B` belongs to the current inner pair; over the three possible pairs one common
`B* = max_j B_j` serves all (program `one_turn_constant_serves_every_pair`). Therefore **M1 holds for
one orbit exactly when `sup_n R_n < infinity`**, and that split *is* the M1/H interface:

* **(P) bounded diameter.** `sup_n R_n <= B*/m < infinity`, a compact forward-invariant set, one common
  margin. This is **H**'s obligation; the H fleet owns it. This leaf states the interface only and
  edits no H file.
* **(N) fixed-pair OS+.** `limsup R_n = infinity`, `liminf R_n < infinity`, same pair at every turn,
  `E < 0`, `NOHIT(d)`. This is the outside-H route, supplied by the GMPS symbolic dynamics (`c2-m1-a3`
  for unequal inner masses, T1-T4 for equal inner masses).

The two cross-node objects the interface runs on are **U** and **LS**, exactly what the symbolic
dynamics needs to produce pair-size bounds and a gap floor. The split is exhaustive because `R_n` is
either bounded above or not; no assumption is added to D.

## 3. U: the exact factorization (r49)

**U1 (pair size).** On every orbit of `X` and for all real `t`, `c1 L0^2 <= rho~ <= c2 L0^2` (scaled
units of GMPS eq (11)), hence the same for `|q0 - q1|` up to the fixed factor of eq (8).

The predecessor called U1 a single "read-only join". It is the composition of **three read statements
and one flow premise**, each named:

* **R1.** GMPS Sec. 5.1, after (52)-(54): on the energy level `J = -nu/(2 L0^2)`, in a neighborhood of
  `x = y = 0`, the **pointwise** identity `L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2)` holds (read, text
  after eq (53)). It is pointwise, not integrated: there is no accumulated drift.
* **R2.** The GMPS Thm 4.3 domain `|eta0| Theta^{3/2} <= rho*` gives `e_c = O(Theta^{-3/2})`, via the
  formula `e_c = (1/L) sqrt(eta xi) sqrt(2L - eta xi)` (GMPS, after eq (15)); write `e_c <= eps`.
* **R3.** GMPS eq (11): `rho~ = L^2 (1 - e_c cos E)`.
* **U-esc (the named flow premise).** On every excursion of `X`, the far body's McGehee coordinates
  stay bounded: `x^2 + y^2 <= rho^2` for a fixed `rho`, equivalently the far-body periapsis along an
  excursion is at least `2/rho^2`.

Composition: `U-esc` bounds `|x|, |y| <= rho`; R1 gives `|L - L0| <= rho^2/(2 nu)` **exactly**
(program `the_mcgehee_deviation_is_quadratic`); with `d = rho^2/(2 nu L0)`, R2 and R3 give

    c1 L0^2 <= rho~ <= c2 L0^2,   c1 = (1-d)^2 (1-eps),  c2 = (1+d)^2 (1+eps),

both **independent of time and of the symbol** (program `the_pair_size_sandwich`,
`the_pair_size_floor_is_positive`; `c1 > 0`, so the pair never collides).

**Why `U-esc` is the exact blocking step.** GMPS Theorem 1.4 is a statement about the Poincaré map
`P^M` on the section, and `X ⊂ Q^2_delta` is compact in the block (Thm 6.3, read). But U1 is about the
whole flow orbit, including the excursion between sections. `U-esc` would follow from `X` compact
*composed with* the identification of the block coordinate `p` with the McGehee `x` (Thm 5.2's change
of variables `Phi`) — a composition GMPS do **not** state. That composition is join `U_esc`. So U1 is
now **three named reads + one named flow premise**, not one opaque join.

**U2 (far gap).** On every orbit of `X` and for all `t`, `|Q| >= 2 |q0 - q1|`. The far body is
near-parabolic with mass parameter `mu` (eq (8)) and angular momentum `G = Theta - L + eta xi ~ Theta`
(eq (16)); its periapsis is `r_p = G^2/(2 mu)` (program `the_parabolic_periapsis_is_G_squared_over_two_mu`),
and `G^2 >= 4 mu c2 L0^2` gives `r_p >= 2 c2 L0^2 >= 2 rho~` (program
`the_far_gap_follows_from_a_threshold_on_G`). `G >= g0` holds once `Theta` exceeds the explicit
threshold `g0 + L0(1+d)`. The all-`t` periapsis floor along a whole `X`-orbit is join `U2` — the same
`U-esc` obstruction.

**The joint statement pinned (r49, U half).** `0 < c1 <= c2` and `Theta_U` exist so that for every
orbit of `X` and all real `t`: `c1 L0^2 <= |q0(t) - q1(t)| <= c2 L0^2` and `|Q(t)| >= 2 |q0(t) - q1(t)|`.
Named `U1_pair_size_for_all_time`, `U2_far_gap_for_all_time`, both resting on `U_esc_excursion_stays_far`.

## 4. LS: existence, and the checked rate obstruction (r49, the failing half)

**LS.** There are increasing functions `r_-, r_+ : N -> (0, infinity)` with `r_-(w) -> infinity`
such that the far-body apocentre on the `k`-th return of an orbit of `X` with symbol sequence `omega`
lies in `[r_-(omega_k), r_+(omega_k)]`.

The pin: GMPS Prop 6.4 gives rectangles `H_n` with half-widths `h_{1,n}^+ -> 0` **uniformly in `n`**
and `H_n -> {p = 0}`; Thm 5.2 makes `W^u(E_inf) = {p = 0}` the manifold along which the trajectory
reaches infinity; the paragraph after Thm 6.3 (read) says "the larger the symbol the closer the strip
is to the invariant manifolds". So the apocentre is a strictly decreasing function `Phi` of the
proximity `p`, with `Phi(p) -> infinity` as `p -> 0+`. Checked (`a_shrinking_strip_increases_the_apocentre`,
`a_strip_below_the_threshold_exceeds_any_target`): `h_{n+1} <= h_n` and `Phi` decreasing give
`r_-(n+1) >= r_-(n)`; for every target `T`, `h <= p_T` with `Phi(p_T) > T` gives `Phi(h) > T`, so
`r_-(n) = Phi(h_{1,n}^+) -> infinity`. **Existence holds.**

**The rate obstruction (now a checked theorem, not a remark).** Prop 6.4 fixes **no rate** for
`h_{1,n}^+ -> 0`: its proof (Sec. 12.2) iterates the return map with Lipschitz bounds and no explicit
`n`-dependence. The predecessor merely noted this. Here it is pinned:

> **Proposition (program `two_shrinking_widths_give_different_rates`).** Consider two width profiles,
> both positive, both decreasing, both tending to 0, so both satisfy Prop 6.4's stated content:
> `h^A_n = 2^-n` and `h^B_n = 1/(n+1)`. With the exact apocentre `Phi(p) = 1/p`, the 10th-return
> apocentres are `2^10 = 1024` and `11`. The effective return count `n(B)` for a prescribed bound `B`
> is `log2 B` for `h^A` and `B` for `h^B`.

So the stated content of Prop 6.4 determines **no** `n(B)`. This is the honest finding: the task's
demand for a named constant is met for U and **not** met for LS by the published statement, and the
deficit is provable, not merely unread. One must not claim `r_-(n) = c n^a` from GMPS. The program
checks the arithmetic; the step "both profiles are consistent with Prop 6.4" is the hand reading that
"h_n -> 0" is all that is stated.

## 5. The equal-inner-mass route: the T1-T4 reduction and three structural facts (r50)

For `m0 = m1` GMPS Theorem 4.5 excludes the case: `(46)` gives `A3 = -N3 (15/(64 sqrt2)) L0^{3/2}`,
`N3 = c (m1 - m0) = 0`, and the two elliptic centers `(47)` move to the origin
(`fixed_point_is_fifteen_times_the_bad_point`: the fixed point is `15` times `eta_bad = N3/(24 . ) .`).
The exact algebraic input to T1 is checked (program part 6): `s0 = s1 = 1/2`; `N3 = c (m1 - m0)`
vanishes iff `m0 = m1` (both directions); `L^[1](0) = 0` by parity; the exponent count `(3m-l-1)/2`;
the annulus margin; the parity Lipschitz bound.

Three **new** structural facts are added and checked:

* **F1 (`the_equal_mass_fixed_point_lies_outside_the_annulus`).** For `N3 = 0` the elliptic center is
  the origin. The scattering domain `(44)` is the annulus
  `D0 = { % Theta^-2 <= |z| <= % Theta^-3/2 }` (`% > 0`), so `0` is **not** in `D0`. Hence `S^1` has
  **no fixed point in the domain** GMPS Thm 4.5/4.7 use. (Checked: `lo <= |z|` and `lo > 0` give
  `|z| > 0`.)
* **F2 (`the_leading_equal_mass_map_commutes_with_rotations`).** On the domain `xi0 = conj(eta0)`
  (GMPS `(47)`) one has `eta0 xi0 = |z|^2`, so at `A3 = 0` the leading `(45)` map is
  `z -> z - i F(|z|^2) z = (1 - i F(|z|^2)) z` with `F` real
  (`F = nu~ pi L0^4 (Theta~ + |z|^2)^-3 (A1 + 2 A2 |z|^2)`), to leading order a radial map composed
  with one fixed rotation. It commutes with every rotation `z -> e^{i theta} z` and sends each circle
  `|z| = const` to a concentric circle (the `O(Theta^-6)` scaling is dropped). The program checks the
  scalar commutator `R_theta (F z) = F (R_theta z)`; the radial form of `(45)` is the hand reading.
* **F3 (`the_rotation_breaking_term_carries_N3`).** The only term of `(45)` that is not of the radial
  form `f(|z|^2) z` is the `A3` term: a **constant shift** `-i nu~ pi L0^4 (Theta~ + |z|^2)^-3 A3 Theta~^-2`,
  which is not equivariant under `z -> e^{i theta} z`. Since `A3 ∝ N3 = 0`, the leading `(45)` map has
  no rotation-breaking term at all for equal masses.

Consequence: at leading order `S^1` and `S^2` are rotations about the **same** center (the origin),
so they commute and share their invariant circles. The rotation-breaking content, if any, is confined
to the remainders `R^1 - R^2`. This is the precise reason the GMPS block cannot be reused.

## 6. T1-T4, and the precise obstruction

* **T1** (`T1_two_channels_on_D0`). GMPS Thm 4.5 on `D0` **without its fixed-point clause**: two
  homoclinic channels, maps of the form `(45)` with `A3 = 0`, each odd. The fine print of `(45)` is
  available for equal masses (F2, F3); the fixed-point clause is **not** (F1). Statement read;
  proof (GMPS Sec. 9.1) not read.
* **T2** (`T2_rotation_breaking_simple_zero`). The rotation-breaking part of the channel difference
  has a simple zero, surviving to relative accuracy `o(Theta^-3)`. **Open new mathematics.**
* **T3** (`T3_isolating_block_at_a_zero`). GMPS Thm 4.7 (2)-(3) block placed at a zero of `Delta_J`.
* **T4** (`T4_uniform_gap_floor`). `|Q| >= 2 |q|` and `|q| >= d` for all time, i.e. `U`. **Open,
  shared with the unequal-mass route.**

**The precise obstruction.** F2 and F3 confine the rotation-breaking content of the channel difference
to the remainders: `S^1 - S^2 = R^1 - R^2`. GMPS state about `R^j` only an **upper bound**, Prop 4.6:
`R^j = O(Theta^-5, Theta^-4 |z|)` — a **polynomial** bound, with no lower bound and no computation of
the difference `R^1 - R^2` itself. The one quantity that GMPS do compute and that distinguishes the two
channels is the elliptic-center offset `(48)`,

    eta0^2 - eta0^1 = -(4/sqrt pi) L0^{1/2} Theta~^{9/2} e^{-nu~ Theta~^3/(3 L0^3)} (1 + O(Theta^-1 ln^2 Theta)),

whose algebraic prefactor `Theta~^{9/2}` beats the bound's prefactor `Theta^-5` by `Theta~^{19/2}` but
which is multiplied by an **exponential** factor, so the computed channel offset lies far below the
stated polynomial precision; and it is an offset of the centers, not the rotation-breaking part of
`R^1 - R^2`. At equal masses it degenerates: `N3 = 0` makes `A3 = 0` and sends both centers to the
origin, so `(48) = 0`, and GMPS's stated scattering maps do not even apply (their `m0 != m1` is used
there). Hence:

> The rotation-breaking content of `S^1 - S^2` is **not determined** by GMPS's stated results: the
> explicit `(45)` part is common to both channels and is rotation-equivariant for equal masses (F2,
> F3), so the difference is `R^1 - R^2`, which GMPS bound only by a polynomial `Theta^-5` with no lower
> bound and compute nowhere. To decide T2 one must **compute** the rotation-breaking part of
> `R^1 - R^2`. So **T2 is not a reading of GMPS; it is new mathematics.**

The program checks the arithmetic of this gap (`the_channel_splitting_exponent_gap`: `9/2 + 5 = 19/2 > 0`,
so the algebraic ratio grows while the exponential dominates). The step "exponential beats any
polynomial" is the hand join `J-exp`, which is standard analysis, not a prover statement.

**T3 is not GMPS Thm 4.7 read off.** GMPS Thm 4.7(1) requires `nu = d_phi S~^2_J(0,0) != 0`, a
splitting condition at the fixed point of `S^1`, and `S~^2_J(0,J) = 0`. At `N3 = 0` the fixed point is
the origin, outside `D0` (F1), so this condition is vacuous as stated. The GMPS hyperbolicity is created
by the **center offset** `z0^1 - z0^2` (`(48)`; exponentially small in the unequal-mass case, `0` at
`N3 = 0`) together with the twist `T |z|^2 z`, which is itself rotation-equivariant (F2). Thus T3
genuinely needs the T2 zero to supply
its `nu != 0`; it is **not** a self-contained GMPS step. This corrects the predecessor's claim that T3
is "GMPS's own step on a covered domain".

**Given T1-T4**, the shift on `N^Z` gives a real start with `E < 0`, `NOHIT(d)`, the same pair `{0,1}`
at every turn, `limsup R_n = infinity`, `liminf R_n < infinity` (the assembly of `c2-m1-a3`). This is
(N) for equal inner masses.

## 7. The alternative route, and why r50 is not cheaper than r49

The mass-agnostic matched-limit route (notes 41, 142, 143, read via `b4-o-oscillatory-c1-note143`)
resolves the equal-mass case **without** T2: it builds the oscillatory orbit from a passage loop
(`H-loop`) and a phase derivative (`H-N`), never through the GMPS fixed-point block, so the
commuting-map obstruction does not arise. It is genuinely different and avoids T2. But
`b4-o-oscillatory-c1-note143` proves that note 143's hypotheses `H-loop`, `H-N` are **not** the
theorem's hypotheses, and they are **open**. So the alternative costs a different pair of open
hypotheses, and it **also** needs T4 = U. The equal-mass case is therefore not cheaper than the
unequal case; it needs `U` regardless.

## 8. What is proved, what is open

**Proved and checked exactly (program, no `sorry`).** The interface dichotomy with a common constant
over pairs (part 1); the McGehee deviation is quadratic and the U sandwich with its positive floor,
the parabolic periapsis and the far-gap threshold (part 2); the LS monotonicity, unboundedness and the
rate obstruction (part 3); the scaling (part 4); the binding/turn dictionary (part 5); the equal-mass
exact input and the three structural facts F1-F3 (part 6); and the obstruction arithmetic (part 7).

**Open (named sorries).**

| Sorry | Statement | Read? |
| --- | --- | --- |
| `gmps_setting_and_theorem_1_4` | GMPS Thms 1.3, 1.4 and the Sec. 1.1-4 setting. | read; proofs not read |
| `gmps_scattering_map_expansion_structure` | GMPS (45)-(51): the scattering maps, the centers, the twist `T != 0`. | read; proofs not read |
| `gmps_channel_difference_precision` | GMPS Prop 4.6: `R^j = O(Theta^-5, Theta^-4 |z|)`. | read |
| `U_esc_excursion_stays_far` | the far body stays McGehee-bounded on every excursion (flow premise). | read (Thms 5.2, 6.3); the composition is the join |
| `U1_pair_size_for_all_time` | `c1 L0^2 <= rho~ <= c2 L0^2` for all `t` on `X` (= R1+R2+R3+`U-esc`). | read |
| `U2_far_gap_for_all_time` | `|Q| >= 2 |q0-q1|` for all `t` on `X`. | read |
| `LS_symbol_to_apocentre` | symbol -> apocentre, existence; **no rate** (section 4). | read (Prop 6.4, Thm 5.2) |
| `H_bounded_diameter_input` | the (P) branch (diameter bound / common margin). | the H fleet's obligation |
| `T1_two_channels_on_D0` | GMPS Thm 4.5 on `D0`, no fixed-point clause. | statement read; proof not read |
| `T2_rotation_breaking_simple_zero` | the rotation-breaking simple zero of `Delta_J`. | **open new mathematics** |
| `T3_isolating_block_at_a_zero` | GMPS Thm 4.7 block at a `Delta_J` zero; **needs T2's `nu != 0`**. | statement read; needs T2 |
| `T4_uniform_gap_floor` | `|Q| >= 2|q|`, `|q| >= d` for all time (= U). | **open, shared** |

## 9. Joins made by reading (no program checks them)

* **J-GMPS.** Thms 1.3, 1.4, 4.3, 4.5, 4.7, Prop 4.6, Prop 6.4, eqs (8)-(21), (44)-(51), (54): read as
  statements this pass; the proofs of Sec. 5, 7, 9-12, App. A, B were not read by this leaf.
* **J-R.** R1: the pointwise relation of Sec. 5.1 (read, text after (53)).
* **J-esc.** `U-esc`: the flow premise of `U1`/`U2` (read; the composition `X ⊂ Q^2_delta` (Thm 6.3) with
  the Thm 5.2 coordinate change is the join).
* **J-LSpr.** Prop 6.4 and the paragraph after Thm 6.3 (read); the rate obstruction of section 4.
* **J-exp.** "Exponential beats any polynomial": `Theta^{-c} e^{-a Theta^3} < C Theta^{-5}` for `Theta`
  large. Standard; the algebraic exponents are checked, the asymptotic is a hand join.
* **J-H.** the H input (the (P) branch) — stated as the interface only; owned by the H fleet.
* **J-turn.** the turn identity `(275/686) B <= u_n R_n <= (345/343) B` of `c2-m1-a1` (read).

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c9-m1-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c9-m1-interface.chem.py
```

First command: `ok`, `not finished (44 theorems; resting 14 on sorry, 26 on assumptions)`. Second
lists exactly the 12 sorries above, each with its dependents `the_m1_h_interface_reduction` and
`the_precise_obstruction_for_both_residuals` (hence "resting 14 on sorry"). `uv run ruff check` ->
`All checks passed!`; `uv run ruff format --check` -> `1 file already formatted`. Pytest and the full
`general_theorem.chem.py` check were not run: the final judge owns the full checks. No float run is
used. No chemlean or other worktree was touched; no commit was made.
