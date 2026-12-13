# b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter

Serves node M1 outside H (group `m1-margin`) and the inventory residual ids **m1-margin-r38** (the
mirror defect) and **m1-margin-r39** (`m1_fixed_pair_diameter`). Kind: new-math. Program:
[b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py](b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py)
(16 theorems; `--sorries` lists four named steps plus the one theorem waiting on them).

**Status: refuted.** The lemma has two halves. The second half, `m1_fixed_pair_diameter` ("a Case II
orbit with no final departure has a common margin"), is **false as written**, and this revision
refutes it and corrects it: "no final departure" (RET) is exactly the union of the bounded branch
(i) and the fixed-pair OS+ branch (ii), and (ii) is non-escaping and unbounded, so it carries no
common margin. Revision 1 of this file asserted the false equivalence
`m1_fixed_pair_diameter <=> (i)`; Section 6 shows why that step was an error. Two leaves this
worktree already holds make the refutation: **c5-s2tail-A1** ("the leaf `m1_fixed_pair_diameter`
of `m2-frozen-reduces-to-M1` is false as written") and **c2-m1-a4 Corollary 5**. The first half,
"the compact phase is a radial mirror up to small errors", is kept as a named blocker (`S1`, node
S2) with a **new precise obstruction** (Section 3, `T11`): with `h = O(S^-1/2)` the far body's free
outer pericentre falls below the pair size, so the distant/adiabatic mechanism the mirror needs
cannot reach the regime where it is needed. No node closes; `strict_closed = false`.

The lemma this file answers: *is the compact phase a radial mirror up to small errors, transporting
the outer axis and the angular-momentum split so the spin oscillates rather than drifting; and does
`m1_fixed_pair_diameter` hold for Case II orbits in which the far body does not escape?* The answer
recorded here: the first clause is open with the obstruction of Section 3; the second clause is
false, for the reason of Section 6.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md` | **read in full.** GMPS oscillatory (OS+) orbits meet the Case II gate; "the leaf `m1_fixed_pair_diameter` ... is false as written"; conditional on the GMPS join J-G, not read. |
| `c2-m1-a4-no-open-certificate-near-the-horseshoe.md` | **read in full.** Corollary 5: fixed-pair NOHIT orbits with **no final departure** and `liminf u_n = 0`; **no mass condition on the far body**. |
| `c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md` | **read in full.** The fixed-pair OS+ orbit, conditional on GMPS. |
| `c2-m1-c4-rescope-node-m1.md` | **read in full.** The per-start trichotomy (i)/(ii)/(iii) and the routing (ii) -> node O. |
| `b4-m1-margin-positive-01-compact-trichotomy.md` | **read in full.** The H-free margin equivalence and the same trichotomy. |
| `b4-m1-margin-positive-05-mirror-defect.md` | **read in full.** *J*-conservation eliminates the wall; the reduced pendulum; `S1`/`S2`. |
| `r2-g2-m1-reversibility-sign-cancellation.md` | **read in full** (the radial mirror, Prop 10, the sorry `compact_phase_is_a_radial_mirror_up_to_small_errors`, the "free pericentre of order `S^-1`, far inside the pair" remark). |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (the turn sandwich) | **quoted through** `b4-m1-margin-positive-01` and `b4-m1-margin-positive-05`, which state it (`c = 275/686`, `C = 345/343`); `c2-m1-a1` and `b4-m2-transfers-uniform-turn-sandwich` themselves **not opened**. |
| `m2-frozen-reduces-to-M1.md` | **read in full** (the Case II escaping start; the statement of `m1_fixed_pair_diameter`). |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` section 6 (rows r38, r39) | **read** for status and the residual ids. |
| `chemlean/docs/specs/language.md`, `each-n.md` | **read.** |
| GMPS (arXiv:2207.14351), Chazy, McGehee, Herman, Moser, Heisler-Tremaine | **quoted, not read.** Reached only through the leaves above; nothing here rests on their unread wording. |
| Newtonian *J*-conservation, the Kepler pericentre relation `q_o = p/(1+e) <= p = h^2/M0`, the turn sandwich | textbook, hand-argued or cited below. |

Joins that no program checks:

1. **J-eq.** The Newtonian equations in Jacobi variables and the exact conservation of
   `J = mu_in s + mu_o h` about the centre of mass. Textbook; the program checks the scalar algebra.
2. **J-mirror.** The radial mirror acts on `Y'` alone, keeping the pair state `(q, u)`. This is the
   definition of the model in `r2-g2`, not a claim that the true compact phase keeps the pair state;
   that gap is the named sorry `S1`.
3. **J-pendulum.** The reduction of the trip map to the frozen-axis secular flow on `(s, h, psi)`
   (`r2-g2` section 10, `positive-05` Prop 5-6). Only the exponents are checked.
4. **J-sand.** The pointwise turn sandwich `c B_k <= u R <= C B_k`, c2-m1-a1; the "R is largest on a
   trip at its turn" step, `b4-m1-margin-positive-01`.
5. **J-tri.** The per-start trichotomy (i)/(ii)/(iii) by limsup/liminf, `b4-m1-margin-positive-01`,
   `c2-m1-c4`.
6. **J-peri.** The osculating outer Kepler pericentre `q_o <= p = h^2/M0` (G = 1); the binary
   semi-major axis `a_p = kappa/(2|I|)`. Textbook two-body.
7. **J-gmps.** The existence of a fixed-pair NOHIT orbit with no final departure and `liminf u_n = 0`
   (the OS+ orbit). Quoted through `c5-s2tail-A1` and `c2-m1-a4`; conditional on the GMPS proofs no
   leaf read. The program names it `S3`.

No float run is used anywhere in this file. Every number is an exact fraction or an exact exponent.

## 1. Setting

`G = 1`. The inner pair is `{i, j}` and the far body is `k`. Jacobi variables: `q = x_j - x_i`,
`u = q'`, `r = |q|`, `s = q x u` (signed spin, planar), `I = |u|^2/2 - kappa/r` with
`kappa = m_i + m_j`; outer `Y = x_k -` (pair centre), `R = |Y|`, `N = Y/R`, `h = Y x Y'`. Total
angular momentum about the centre of mass splits exactly as

    J = mu_in s + mu_o h,   mu_in = m_i m_j/kappa,   mu_o = kappa m_k/M0,   M0 = kappa + m_k.

The margin at a far turn is `u = I - E` (`E` the total energy); the turn sandwich is
`c B_k <= u R <= C B_k`, `c = 275/686`, `C = 345/343`, `B_k = m_k kappa`. A *trip* is a maximal
interval with `R > S`; a *compact phase* is a maximal interval with `R <= S`. **RET** ("no final
departure") is `liminf R(t) < infinity`. Branch **(i)** is `limsup R < infinity`; **(ii)** is
`limsup R = infinity, liminf R < infinity` (fixed-pair OS+); **(iii)** is `liminf R = infinity`
(the escaping branch).

## 2. Part A, exact: the transport and the mirror

**Theorem 1 (proved, T1).** `J = mu_in s + mu_o h` is an exact first integral, hence over any
interval `s = (J - mu_o h)/mu_in` and `Delta s = -(mu_o/mu_in) Delta h`, exactly.

*Proof.* `J` is the total angular momentum about the centre of mass; in Jacobi variables it is the
sum of the pair spin and the outer angular momentum. Solve for `s`. QED (J-eq).

So the "angular-momentum split" half of the lemma is exact: the spin is an exact affine function of
`h`, and every spin change is exactly `-(mu_o/mu_in)` times an outer-angular-momentum change.

**Theorem 2 (proved, T2).** The **radial mirror** `M(Y') = Y' - 2 (Y'.Y)/(Y.Y) Y` keeps `Y`, keeps
`h = Y x Y'` (because `Y x Y = 0`), and flips `Y.Y' -> -Y.Y'`. It keeps the pair state `(q, u)` and
`N = Y/R`, hence `s` and `psi`: the **identity on `(s, h, psi)`**. (Checked on four rational vector
pairs.)

**Corollary.** The **wall** `Y' -> -Y'` keeps `s`, flips `h`, so `Delta J = -2 mu_o h != 0`
(T3): the wall is not the true flow. The two reversible compact-phase models of `r2-g2` differ
exactly in their `h`-action: the mirror is `h`-trivial, the wall `h`-flipping.

**Reduction (T5).** By Theorem 2, "the compact phase is a radial mirror up to small errors" is
*exactly* "the compact phase's action on `(s, h, psi)` is trivial up to small errors", which by
Theorem 1 is *exactly* "the compact phase's accumulated `h`-kick is small". So the whole content of
Part A is the single scalar estimate `S1`.

## 3. Part A: two obstructions — the structural one and the geometric one

`b4-m1-margin-positive-05` shows the wall is not realizable, so a counterexample must be
`J`-conserving. It is tempting to conclude that `J`-conservation confines the spin. It does not.

**Theorem 3 (proved, T4).** There is a compact-phase model that keeps `J` exactly and drives the
spin to `0` in finitely many trips: the per-trip map `h -> h + c`, `s -> s - (mu_o/mu_in) c` with
constant `c != 0`. Then `J_n = J_0` for every `n` while `s_n = s_0 - (mu_o/mu_in) n c` hits `0`.

*Proof.* Substituting, `mu_in s_n + mu_o h_n = mu_in s_0 + mu_o h_0` for every `n`; and `s_{n_*} = 0`
at `n_* = mu_in s_0/(mu_o c)`. QED (checked exactly, `s_0 = 6/5`, `c = 1/10`, `n_* = 9`.)

**Consequence (obstruction 1, structural).** Exact `J`-conservation together with reversibility is
**necessary but not sufficient** for confinement: a `J`-conserving compact phase that kicks `h`
one-signedly drifts the spin to `0`. So the mirror property is **not a structural consequence** of
the hypotheses the leaf can use; it is an extra analytic fact about the true close encounter.

**Theorem 4 (proved, T11; obstruction 2, geometric).** The osculating outer Kepler pericentre obeys
`q_o = p/(1+e_o) <= p = h^2/M0` (G = 1). Under the drift regime `h^2 <= c_drift^2 / S`, so

    q_o <= c_drift^2 / (M0 S).

The distant-encounter (adiabatic / mirror) reading needs the far body to stay outside the pair,
`q_o >= a_p` with `a_p = kappa/(2|I|)` the pair's semi-major axis. The two are **incompatible** once

    S > c_drift^2 / (M0 a_p):

there `q_o < a_p`, the free pericentre is strictly below the pair's axis, and the compact phase is a
close three-body encounter, not a distant passage. Here `c_drift = 1/2` is the drift-bound constant,
distinct from the turn-sandwich constant `c = 275/686` of Theorem 5. Checked at exact rationals
(`M0 = 3`, `a_p = 1/100`, `c_drift = 1/2`, `S = 10000`; threshold `25/3`, `q_o <= 1/120000 < 1/100 = a_p`).

**Consequence.** The mechanism that would produce a small `h`-kick — averaging the tide over a
distant passage, where the far body never enters the pair — is available only when
`h >= sqrt(M0 a_p)`. The drift bound needs `h = O(S^-1/2)`, i.e. `h <= c_drift S^-1/2`. For a pair of
fixed size and large `S` these regimes are disjoint. So `S1` cannot be discharged by the adiabatic
mechanism in exactly the regime where the leaf needs it, and the true compact phase there is a
genuine close encounter. This is the precise reason the leaf's Part A stays open, and it is the
reason `r2-g2`'s own remark (free pericentre of order `S^-1`, "far inside the pair") makes `S1`
hard, not merely unproved.

## 4. Part A, conditional: the pendulum, and the blocker

Assume `S1` (the compact phase is `h`-trivial up to summable errors) and `S2` (the reduced pendulum
lifts to the true return map). Then the per-trip map on `(s, h, psi)` is the secular flow of `r2-g2`
section 10,

    ds/dn = K e^2 sin 2 psi,   d psi/dn = B h,   h = (J - mu_in s)/mu_o,   e^2 = 1 - s^2/(kappa a),

with `K ~ S^-3/2` and `B ~ S^-1/2`, whose small oscillations are a pendulum with
`h_max^2 = 2 (D/B) sin^2 psi_0`, `D = (mu_in/mu_o) K e^2`, period `2 pi/sqrt(2 B D)`.

**Proposition (conditional, T6).** `D/B ~ S^-1`, `B D ~ S^-2`, so `h_max ~ S^-1/2` and the period
`~ S`; hence `|s_n - s_0| <= (mu_o/mu_in) h_max = O(S^-1/2)` **for every `n`**, and the spin
oscillates rather than drifts. This confines the spin (the eccentricity stays away from `1`), but
it is not a margin floor, and by Section 3 the numerical (not structural) input `S1` is the blocker.
**Named sorry `S1`** (node S2) and **`S2`** (the lift, J-LEG / J-RED).

## 5. Part B: the turn sandwich is one margin, one diameter

**Theorem 5 (proved, T7).** For a fixed-pair `NOHIT(d)`, `E < 0` orbit, a common turn margin
`u_n >= u_* > 0` holds iff the turn radii are bounded: `u_n >= u_*` forces `R_n <= C B_k/u_*`, and
`R_n <= S` forces `u_n >= c B_k/S`. So

    (exists u_* > 0, for all turns n: u_n >= u_*)  <=>  sup_n R_n < infinity.

*Proof.* The sandwich `c B_k <= u_n R_n <= C B_k` is a pointwise inequality between `u_n` and
`B_k/R_n`; divide by `u_n` and by `R_n`. QED (checked, T7, on the two directions.)

**Theorem 6 (proved, T8).** On an unbounded-diameter fixed-pair orbit, `liminf u_n = 0`: there is no
common margin. If the turn radii pass every bound and `u_n >= u_*`, then `u_* count <= C B_k` for
each `count`, so `u_* <= 0` (Archimedes). QED (checked, T8).

## 6. Part B: `m1_fixed_pair_diameter` is false as written

`m2-frozen-reduces-to-M1` section 4 states the residual as:

> **m1_fixed_pair_diameter.** Let `d > G0` and `2 W d <= m_i m_j`. Suppose the orbit has **no final
> departure of k** (no escape at positive or zero speed). Then there is a common margin at every
> turn beyond `max(S1, 3b)`, for the fixed pair `{i, j}`.

**Theorem 7 (proved, T9; the logic).** Cut the fixed-pair orbits by `(limsup R finite?, liminf R
finite?)` with `liminf <= limsup`. The reachable classes are exactly: bounded `(T,T)`; fixed-pair OS+
`(F,T)`; escape `(F,F)`. So "no final departure" (`RET`, i.e. `liminf R` finite) is exactly
`(i) UNION (ii)`, and **`(ii)` is `RET` and unbounded**. Therefore "no final departure implies
bounded" is **false**: the bounded/orbit split is a trichotomy, not the implication the residual
asserted. QED (truth table checked, T9; `b4-m1-margin-positive-01` section 6, `c2-m1-c4` Theorem 1.)

**Theorem 8 (proved, T10; the refutation).** `m1_fixed_pair_diameter` as stated is **false**. A
fixed-pair NOHIT orbit with no final departure and `liminf u_n = 0` exists (sorry `S3`), by Theorem 6
it has no common margin, and by Theorem 7 such an orbit satisfies the hypothesis ("no final
departure") while failing the conclusion ("a common margin"). QED.

The two leaves that supply the orbit (`S3`):

* **c5-s2tail-A1** (read): the GMPS oscillatory orbits are Case II, fixed-pair, NOHIT, with **no
  final departure**, `limsup R = infinity`, and `liminf u_n = 0`. Its verdict: *"If J-G holds, the
  leaf `m1_fixed_pair_diameter` of `m2-frozen-reduces-to-M1` is false as written."*
* **c2-m1-a4 Corollary 5** (read): fixed-pair NOHIT orbits with **no final departure** and
  `liminf u_n = 0` exist for masses not all equal, and *"no mass condition on the far body is
  needed"*. This is the same statement without the Case II gate.

**The error in revision 1.** Revision 1 stated `m1_fixed_pair_diameter (non-escaping) <=> (i)` on
the ground that "no final departure rules out (iii), so it leaves (i) and (ii)". That last step does
not give the equivalence: leaving (i) and (ii) possible means the implication is exactly the
assertion that (ii) does **not** occur, which revision 1 neither proved nor named, and which the two
leaves above deny. The correction is to read `m1_fixed_pair_diameter` as a **trichotomy** (i)/(ii)/(iii),
with the margin asserted only on (i).

**Corrected residual r39.** The residual is **not** "prove the implication". It is the named sorry
**`S4`**: *the Case II gate `(d > G0, 2 W d <= m_i m_j)` excludes the OS+ branch (equivalently, kind
O is empty on the gate)*. `S3` exhibits the failure of that statement; whether a further restriction
restores it is open. The positive side (a start in branch (i)) is what a non-open, per-start
certificate must produce (`c2-m1-c4`, `b4-m1-margin-positive-01`), and it is untouched here.

**What the refutation does and does not say.** It refutes the residual **as a statement about all
orbits** (and hence the leaf's Part B), conditional on the GMPS join `J-G` that `c5-s2tail-A1` names.
It does **not** decide any exact rational start: the OS+ orbits form a thin set (a Cantor set times a
circle) and no leaf shows it contains a rational point (`c5-s2tail-A1` section 5). So branch (ii) is
avoided, if at all, only by the arithmetic of the start.

## 7. The corrected Case II routing

| Fate of `k` | Route |
| --- | --- |
| bounded (branch (i), `limsup R < infinity`) | **M1 branch (i)**: one diameter bound / margin (residual r39, positive side) |
| fixed-pair OS+ (branch (ii)) | **node O** (O1-O3) |
| final departure at positive speed | **F2** |
| final departure at zero speed | **P** |

Checked (T12). Revision 1's routing sent every non-escaping start to (i); it omitted node O, which
is exactly the branch `S3` realizes.

## 8. What is shown and what is not

Shown by hand and checked by program:

1. **T1** the exact transport `s = (J - mu_o h)/mu_in`, `Delta s = -(mu_o/mu_in) Delta h`.
2. **T2** the radial mirror is the identity on `(s, h, psi)`; the wall flips `h` and breaks `J` (T3).
3. **T4** exact `J`-conservation plus reversibility (the explicit involution `R(h, s) = (-h, a - s)`
   with `R M R = M^{-1}`) do not confine the spin (the kick model); both halves checked.
4. **T5** the mirror claim is exactly the `h`-kick estimate.
5. **T6** the pendulum amplitude `~ S^-1/2`, period `~ S`.
6. **T7** a common turn margin is exactly bounded turn radius; **T8** unbounded radius gives no
   margin.
7. **T9** `RET` = bounded `UNION` OS+ (the logic).
8. **T11** the free outer pericentre falls below the pair for `S > c_drift^2/(M0 a_p)` (the
   obstruction).
9. **T12** the corrected Case II routing.

**T10** (`m1_fixed_pair_diameter` is false) uses T9's truth table but also needs an OS+ orbit, so it
rests on the named step `S3`; it is not a finished proof and appears in the program only on that
assumption.

Not shown; named in the program:

* **`S1`** the compact phase's accumulated `h`-kick is `o(S^-1/2)` (node S2). Open; Section 3 gives
  the obstruction.
* **`S2`** the lift of the reduced pendulum to the true 4-D return map (J-LEG, J-RED).
* **`S3`** a fixed-pair NOHIT orbit with no final departure and no common margin exists
  (`c5-s2tail-A1`, `c2-m1-a4` Cor 5; conditional on GMPS).
* **`S4`** the corrected residual r39: the Case II gate excludes the OS+ branch.

Program results (exact): `not finished (16 theorems; resting 5 on sorry, 2 on assumptions)`. The
`5 on sorry` are `S1`, `S2`, `S3`, `S4`, and `T10` (which waits on `S3`); the `2 on assumptions` are
`T7` and `T8`, which each rest on their `given` hypotheses (`--evidence` prints them). No false
claim. `strict_closed = false`.

## 9. Relation to the existing leaves

This leaf **supersedes revision 1** of itself and **edits no old leaf**. It reproduces the exact
`J`-conservation and mirror triviality of `b4-m1-margin-positive-05` and the margin-diameter
equivalence of `b4-m1-margin-positive-01` / `b4-m1-margin-a2`. It **corrects** revision 1's false
`m1_fixed_pair_diameter` equivalence, using `c5-s2tail-A1` and `c2-m1-a4` Corollary 5, and **adds**
the free-pericentre obstruction of Section 3. The two hard pieces — `S1` (the mirror) and `S4` (the
corrected residual) — stay open; `S3` refutes the residual as written.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c6-radial-mirror-and-fixed-pair-diameter.chem.py
```

Recorded results, exactly:

* `uv run chemlean` -> prints the `@main` line and
  `not finished (16 theorems; resting 5 on sorry, 2 on assumptions)`. Exit 0; no false claim.
* `uv run chemlean --sorries` prints the same and lists exactly `S1_compact_phase_h_kick_is_summable`
  (`to show: the compact phase's accumulated h-kick over all trips is o(S^-1/2)`),
  `S2_reduced_pendulum_lifts_to_the_true_return_map`,
  `S3_a_fixed_pair_orbit_with_no_final_departure_and_no_margin` (with
  `waiting for it: theorem 'T10_m1_fixed_pair_diameter_is_false_as_written'`), and
  `S4_case_two_gate_excludes_the_oscillatory_branch`.
* `uv run ruff check` and `uv run ruff format --check` on the owned `.chem.py` both pass. (The
  repository-wide ruff run is not clean: that baseline already fails on many other leaf files, none
  of them touched here.)

No float run; every number is an exact fraction or an exact exponent. This file edits only its own
two files and touches no `h-*`, `r3-*`, `h4-*`, `CORE-H-*`, the main checkout, another worktree, or
chemlean. `strict_closed = false`.
