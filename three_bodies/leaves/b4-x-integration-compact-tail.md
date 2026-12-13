# b4-x-integration-compact-tail: the compact-tail decision, its reduction, and the cross-node assembly

Group **x-integration**. This is the integration leaf for the compact tail: it decides, for a
rational admitted tail state, among a validated hit, a validated later launch, and the all-time
statement `NB(d, S1)`; and it assembles the non-H obligations that feed it. Program:
[b4-x-integration-compact-tail.chem.py](b4-x-integration-compact-tail.chem.py)
(`uv run chemlean FILE`: "not finished (21 theorems; resting 9 on sorry, 2 on assumptions)", no
error; `--sorries`: the nine named steps below). No float enters any claim.

Residual ids covered: **x-integration-r15** (a ledger row), **-r35** (S2 tail), **-r36** (Q_II),
**-r48** (m0 confinement), **-r49** (pair floor), **-r50** (last-trip dichotomy), **-r51**
(recurrence), **-r58** (m2 frozen). The letters are inferred from the task text; nothing else in
the repo names them.

**Status: reduced. `strict_closed = false`.** Shown by hand or by exact arithmetic:
(1) `S1` is fixed a priori and the section may be chosen once from the start's invariants
(Prop 1); (2) the compact confinement radius from the energy bound (Prop 2); (3) a **unified
pair-floor valid for every sign of the pair energy**, `eps < 0`, `eps = 0`, `eps > 0` (Prop 3);
(4) the last-trip trichotomy is exhaustive and exclusive, with the exact statement that a finite
event search does **not** certify the tail ("silence is not Z", Prop 5); (5) the frozen-M2
routing of escaping vs non-escaping starts (Prop 6); (6) the pivot set-algebra (Prop 7). The
single **open** input is `NB(d, S1)` / `Q_II` / Statement P for rational non-homographic starts,
which is the c5 hard core; it is left named and is not weakened. No node is closed.

## Sources, and joins made by reading

| Source | Status | Used for |
| --- | --- | --- |
| `CORE-c5-s2tail.md` (all) | **read in full.** | §1 the three open pieces (T, Q_II, Sw); §5 Statement P; §6 the open items. |
| `B-NONH-AUDIT.md` §4, §5, §7, §11 | **read.** | Residual ids r15, r35, r36, r48-r51, r58; the "no assembly exists" gap. |
| `LEAF_B.md` (§B, M0/M1/M2 rows, P/O/T), `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read.** | The tree, the hard cores, the status words. |
| `b4-s2-tail-b4-finite-m0-ledger-join.md` (all) | **read in full.** | The trip facts F1-F4, the opening leg, the total M0 engine, the rewritten ledger. |
| `b4-s2-tail-b4-algebraic-statement-p-pivot.md` (all) | **read in full.** | The T2/T3 pivot `Dec_K ⟺ P`; the L0 = 0 reading. |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` (all) | **read in full.** | The total S2 procedure; the four routing outputs; the parent premise list. |
| `m0-confinement-bound.md`, `m0-dichotomy-last-trip.md`, `m0-pair-floor-from-spin.md`, `m0-recurrence-excludes-nothing.md` | **read in full.** | The confinement radius; the last-trip dichotomy; the pair floor; recurrence is silent. |
| `m2-frozen-reduces-to-M1.md` | **read in full.** | Case I/II; the escaping Case-II start; `m1_fixed_pair_diameter`. |
| `b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md` | **read in full.** | The M2 trichotomy (F)/(B)/(O) and the common margin. |
| `b4-r-return-case-two-dichotomy.md`, `b4-r-return-finite-tail-certificate.md` | **read in full.** | Q_II = Q_drift; the M0-side pivot; the Euler non-confined start. |
| `fact_what_is_left.chem.py`, `the_end_state.chem.py` | **read**: statements and docstrings. | J-FP (the far pull), S1, the turn/margin wording. |
| `c5-s2tail` A1-A5, B1-B5, C1-C5 | **read at status/summary** (B3, B5, C4, C5 in fuller detail). | The classification, the gate, the class-K barrier. |
| GMPS (arXiv 2207.14351), Zhao, Fejoz, Herman, Moeckel, Pila-Wilkie, Meyer, Chazy, McGehee | **quoted only, not read.** | Named where they bound the open question. Nothing here rests on them. |
| notes 107, 183, 184 | **not read** (107 read only through the m2 leaf). | Subtree H and the gate; nothing here rests on them. |

Joins that no program checks (each a named `sorry` in the program):

* **J-FP.** Beyond `S1`, `R` is `C^2` with `R'' <= -K/(2R^2) < 0` (the far-body pull; read from
  `fact_what_is_left`).
* **J-AN.** `NOHIT(d>0)` keeps the orbit off collisions, so `R` is real-analytic in `t`; simple
  zeros of an analytic function are isolated.
* **J-ENG.** Validated exact-rational enclosures (a7) certify, on a finite horizon, a gap `< d` or
  the first outward crossing `R = S`.
* **J-B3.** B3 Theorem F: a launch that keeps the gap floor on one bounded window is admitted.
* **J-B45.** B4/B5: `sup R_n < infinity` iff a common turn margin exists; the pinch
  `104 B_min/441 <= u_n R_n <= B_max`.
* **J-M2.** The note-107 gate and the Case-II bootstrap of `m2-frozen-reduces-to-M1`.
* **J-C4.** C4 Theorems 1-2 and the pivot, on **C3\*** (open).
* **J-TAIL.** `NB(d, S1)`, the single all-time input, and the spin floor `spin_floor_for_all_time`.
* Textbook: Rolle/MVT, the analytic ODE regularity, the triangle inequality.

## 1. Setting and the exact claim

`G = 1`, exact rational masses `m_a > 0`, exact rational start, energy `E = -W < 0`, fixed rational
hit distance `d > 0`, centre of mass at rest. `P = m_1 m_2 + m_1 m_3 + m_2 m_3`, `e = -E > 0`.
**HIT:** some gap `< d` at a finite time. **NOHIT(d):** every gap `>= d` for all `t >= 0`. For a
pair `{i,j}` with far body `k`, `R = |x_k - c_ij|` is the distance of `k` from the pair centre; `R`
is the far-body distance of the nearest pair, a `C^2` function of `t` by J-FP and J-AN.

**The lemma.** For every rational admitted tail state `y` (`E < 0`, `NOHIT(d)`, `y` an inward
crossing or the initial compact state), the following is exhaustive and exclusive:

* **HIT** — a gap `< d` at a certified finite time;
* **LAUNCH** — every gap stays `>= d` up to a later outward crossing `R = S`, and the launch state
  is admitted at `S` with clearance `(1 - theta) d`;
* **TAIL** — there is no later launch, and `NB(d, S_1)`: every gap `>= d` and `R <= S_1` for all
  `t >= t_0`; in this case a positive spin floor `|ell_P(t)| >= sigma_0 > 0` holds.

`S = max(S_1, 6 b_0, 2 b_0/delta, 8 P/e)` with `b_0 = P/e`, `delta = min m_a/(m_a + m_b)` is the
launch section; `S_1` is the section of `the_end_state`. HIT and LAUNCH are finite events; TAIL is
`Pi^0_1`. The decision is: HIT or LAUNCH when a finite search returns a witness; otherwise TAIL,
which requires an all-time certificate and is the open input.

## 2. Prop 1: `S_1` is fixed a priori

**Proposition 1.** The section `S_1` is a function of the start's invariants `(masses, W, L, d)`
and not of the orbit's later history. Consequently every section choice is monotone: if `R <= S_1`
for all `t >= t_0` then `R <= S_1'` for every `S_1' >= S_1`.

*Proof.* In `fact_what_is_left`, `S_1 = max(8 rho, 2 C / K)` where `rho` is the pair width bound,
`K = 2WML^2`, and `C = C(masses)`. `W` and `L` are conserved quantities of the start; `rho` and
`C` involve only the masses, the energy and the angular momentum, not a time or an orbit segment.
So `S_1` is a fixed number known at `t = 0` (this is J7 of `m0-dichotomy-last-trip`, re-derived
here). Monotonicity: `{R <= S_1} <= {R <= S_1'}` for `S_1 <= S_1'`. Program:
`a_larger_section_still_confines`. QED

This closes the one open check of `m0-confinement-bound` ("whether `rho` and `C` there are fixed in
advance") and lets the tail be examined against a section fixed before `t_0`.

## 3. Prop 2: the compact confinement radius

**Proposition 2.** With `a = 2 P/e > 0` and `S_1 > 0`, if `R <= S_1` for all `t >= t_0` (for a
chosen nearest pair) then for all `t >= t_0` the diameter of the three bodies is `< S_1 + a`. Hence
the tail orbit lies in the compact set

    X_0 = { all gaps >= d, diameter < S_1 + a }   (on the level E),

and on `X_0` the kinetic energy is `T = U - e <= P/d - e`, so the speeds are bounded.

*Proof.* `T >= 0` gives `U = T + e >= e`; each `r_ij >= g` (the smallest gap) gives
`U = sum m_i m_j/r_ij <= P/g`, so `e <= P/g`, i.e. `g e <= P < a e`, i.e. `g < a`. A pair body is
within `g` of the pair centre (a segment), so by the triangle inequality the two far gaps are at
most `R + g <= S_1 + g < S_1 + a`, and `d_ij = g < a < S_1 + a`. So the diameter is `< S_1 + a`.
With the floor `gmin >= d`, `U <= P/d`, so `T = U - e <= P/d - e`; the centre-frame speeds are
bounded by `sqrt(2 (P/d - e)/min m_a)`. `X_0` is closed and bounded once the closure at `gmin = d`
is taken, so it is compact in the centre frame. Program: `the_confining_set_arithmetic` (sample
`P = 1`, `d = 1/10`, `e = 1/2` gives `T <= 19/2`). This is `m0-confinement-bound`, re-derived. QED

**Correction carried from the audit.** `X_0` is **not** forward invariant: it is fixed by the
hypothesis `R <= S_1`, not by its own definition. So `X_0` alone is not a TAIL certificate; a
forward-invariant subset `Y <= X_0` containing the state is needed. That is `NB(d, S_1)`.

## 4. Prop 3: the pair-floor for every sign of the pair energy

This is the new, sharp piece. The existing leaf `m0-pair-floor-from-spin` proves only the `eps <= 0`
half, and its stated strict form is false at `eps = 0`. The unified statement is exact at every
sign.

**Setup.** A pair has relative coordinate `q`, velocity `u`, `r = |q| > 0`, `kappa = G m_i m_j > 0`,
`h2 = |q x u|^2`, and specific Kepler energy `eps = |u|^2/2 - kappa/r`. (So `|u|^2 = rdot^2 + h2/r^2`
with `rdot = r'`, giving `h2 = 2 eps r^2 + 2 kappa r - (r rdot)^2`.)

**Proposition 3.**
* **(A1, apsis).** `r_p = h2 / (kappa + sqrt(kappa^2 + 2 eps h2))` is the positive root of the
  apsis quadratic `2 eps x^2 + 2 kappa x - h2 = 0`, and it is the pericentre: `r(t) >= r_p` for
  all `t`. The cleared identity `(h2 - kappa r_p)^2 = r_p^2 (kappa^2 + 2 eps h2)` holds exactly.
* **(A2, bound).** If `eps < 0`: `r_p = kappa/(2|eps|) (1 - e)` and the apocentre
  `r_a = kappa/(2|eps|)(1 + e)`, `e = sqrt(1 + 2 eps h2/kappa^2)`, so `r_p <= r <= r_a`, and
  `2 kappa r - h2 = (r rdot)^2 + 2|eps| r^2 >= 2|eps| r^2 > 0` at every time (strict floor).
* **(A3, parabolic).** If `eps = 0`: `r_p = h2/(2 kappa)` and `2 kappa r - h2 = (r rdot)^2 >= 0`,
  **equality iff `q . u = 0`** (pericentre of the parabola). The strict `>` of the older leaf is
  false here; this is the correction.
* **(A4, hyperbolic).** If `eps > 0`: there is no uniform floor in the data alone beyond `r_p`;
  the correct floor is `r >= r_p = h2/(kappa + sqrt(kappa^2 + 2 eps h2))`, which tends to `0` as
  `h2 -> 0`, so a radial hyperbolic plunge has no positive floor (correct: the leaf says nothing
  when `h = 0`).

*Proof.* On the two-body flow, `eps` and `h2` are conserved (`eps` is the Kepler energy, `h2` the
squared angular momentum). Write `f(x) = 2 eps x^2 + 2 kappa x - h2`. A turning point of `r`
(`rdot = 0`) satisfies `f(r) = 0`; conversely, at `rdot = 0` the energy relation gives `f(r) = 0`,
so the turning points are exactly the roots of `f`. `f(0) = -h2 <= 0`. For `h2 > 0`, `f(x) > 0`
for large `x` when `eps >= 0` (one positive root) and `f` is a downward parabola for `eps < 0`
(two positive roots, since `f(0) < 0` and the vertex is at the positive `-kappa/(2eps)`). So the
smallest positive root is the pericentre `r_p` and `r >= r_p`. The formula `r_p = h2/(kappa +
sqrt(kappa^2 + 2 eps h2))` is the rationalisation of the positive root. For (A2), the second root
is the apocentre `r_a` and Vieta gives `r_p + r_a = kappa/(-eps)`, `r_p r_a = h2/(2(-eps))`. The
identity in (A2) is the energy relation with `eps` moved to the other side. (A3) and (A4) are
`eps = 0` and `eps > 0`. Program: `the_pericentre_satisfies_the_apsis_quadratic_for_every_energy_sign`,
`the_cleared_pericentre_identity_holds_for_every_energy_sign`,
`the_bound_pair_pericentre_lies_between_the_apsis_roots`, `the_pair_floor_identity_is_exact`,
`a_bound_pair_floor_is_strictly_positive_over_the_pericentre`. QED

**Why this matters for the tail.** In the frozen Case II, `u = E_pair - E` is the pair's Kepler
energy (minus the total energy); Prop 3 turns the sign of `u` into a clean pair-distance floor at
every turn. For `u < 0` the floor is strict; for `u = 0` (parabolic pair) it is weak and sharp
exactly at `q . u = 0`; for `u > 0` the pair can be tight and no static floor exists. This is
precisely why no inequality on `u` alone separates the bounded from the unbounded branch (B5
pinch), and it discharges the "handle `eps = 0` and every pair-energy sign" request.

## 5. Prop 4 and Prop 5: the last-trip dichotomy, and "silence is not Z"

**Proposition 4 (exhaustive, exclusive).** With `fch, bdd in {0,1}` (pair changes finitely often?
turn radii bounded?), the three outcomes

    isO = 1 - bdd,     isF = bdd * fch,     isB = bdd * (1 - fch)

satisfy `isO + isF + isB = 1` with every pairwise product `0`. The four cells `(fch, bdd)` map to
`(1,1) -> F`, `(0,1) -> B`, `(1,0),(0,0) -> O`.

*Proof.* `fch, bdd in {0,1}`; `(1-bdd) + bdd*fch + bdd*(1-fch) = 1 - bdd + bdd = 1`, and each
product has a zero factor (`bdd^2=bdd`). This is the m0 last-trip dichotomy in the turn-radius
reading (`m0-dichotomy-last-trip`: infinite turns / a final unbounded trip / confinement), and the
M2 verdict (`b4-m2-transfers-m2-bounded-or-oscillatory-verdict` Prop 1.1). Program:
`the_tail_trichotomy_cells_are_exhaustive_and_exclusive`, `the_four_tail_cells_are_the_declared_four`.
QED

**Proposition 5 ("silence is not Z").** A finite event search does **not** certify TAIL. For every
horizon `N` there are two continuations agreeing on the first `N` steps, one safe for ever and one
unsafe later; so "no hit and no launch found up to `N`" is consistent with both TAIL and a later
HIT/LAUNCH.

*Proof.* The safe/unsafe sequences `(1,...,1,1)` and `(1,...,1,0)` agree on the first `N` terms and
differ at term `N+1`. Program: `a_finite_safe_prefix_does_not_decide_the_tail`. This is the
`m0-recurrence-excludes-nothing` point (a finite run to time `T` gives nothing about `t > T`), and
the "silence from an event search does not prove this case" of the LEAF_B M0 row. QED

So TAIL is a `Pi^0_1` statement: a returned HIT or LAUNCH is a finite witness, but a **failed**
search is not a certificate of TAIL. A TAIL certificate must be a forward-invariant (or otherwise
exact all-time) object inside `X_0` — never a timeout.

## 6. Prop 6: Q_II for rational starts, and the frozen-M2 reduction

**Proposition 6 (the frozen routing).** In the frozen gate (`d > G_0 = A/(W(1 - B^2 D/K))` and
`2 W d <= m_i m_j`, Case II), split orbits by `esc` (a final departure of `k`) and `nfd = 1 - esc`.
The two cells are exhaustive and exclusive. Escaping orbits (`esc = 1`) have `R(t) -> infinity` and
belong to **R** (the final outward leg) or **P** (a zero-speed escape): positive-speed escapes are
F2 (a finite test), and zero-speed escapes are node P. Non-escaping orbits (`nfd = 1`) are **M1 for
the fixed pair `{i,j}`**, and the M1 obligation is an actual diameter certificate
(`m1_fixed_pair_diameter`), not a carried switch margin.

*Proof.* `m2-frozen-reduces-to-M1` §4-§6: in Case II the pair axis `a_W = m_i m_j/(2W) >= d`, so
the Case-I concavity estimate fails and `k` may leave for ever; §5 gives an exact rational Case-II
start (masses `(1, 1, 1/100)`) with `R(t) >= 1 + 3t/2`, decided by F2. The remainder is exactly M1
for one fixed pair on the orbits where `k` does not escape. Program:
`the_frozen_routing_cells_are_exhaustive_and_exclusive`. QED

**Q_II for rational starts.** Q_II asks: in Case II, is `sup_n R_n < infinity`? Equivalently, is
kind O empty? On the setting of Prop 6, `b4-r-return-case-two-dichotomy` reduces this **exactly**
to the tidal-drift statement `Q_drift` (= `Q_exch`): is the outer Kepler energy drift over each
compact passage bounded below by a positive constant? The Kepler limit (pair collapsed,
`Phi = c/R`) is integrable, `u = -E_out` is conserved there, and `R <= b + c/u_0`; the sole
difference is the tide. `Q_drift` is open. By `b4-m2-transfers-m2-bounded-or-oscillatory-verdict`
the margin `u* = c_lo B_min / Sigma` and the radius ceiling `Sigma` are the same statement, so
Q_II is a genuine dichotomy, not a missing bound: no inequality on `u` alone decides it.

**Honest statement.** Q_II is **not** settled here. What is settled: Q_II for rational Case-II
starts is exactly `Q_drift`, the frozen problem is exactly M1 on the non-escaping part, and the
escaping part is decided by R/P. No rational start is shown in (B) or (O). The negative direction
is met: an exact rational non-confined Case-II start exists (`m2` §5, F2), and an exact rational
non-confined start near the Euler orbit exists (`b4-r-return-case-two-dichotomy` §3, conditional
on the standard saddle/density joins). No exact rational **kind-O** Case-II start is produced.

## 7. Prop 7: Statement P and the homographic / non-homographic fork

Fix a regular level `E_0 < 0`, `L_0 != 0`, rational `d, S_1`. The fibre `M = M_{E_0,L_0}` is a
smooth 6-manifold; `Fl = {gmin >= d, diam <= S_1}`; `R(d, S_1) = {x in M : phi_t(x) in Fl for all
t >= 0}` is closed, compact and forward invariant; `H` is the homographic set (three Euler orders,
one Lagrange). Class K is the semialgebraic certificate class of `c5-s2tail-C4`.

**Proposition 7 (the pivot set-algebra).** Under C3\* and joins J1-J7, `Cert_K = R ∩ H`, and

    Dec_K  ⟺  P,     P : R(d, S_1) ∩ Q^8 ⊆ H.

*Proof.* `Cert_K ⊆ R` (soundness, unconditional); `Cert_K ⊆ H` (C4 Theorem 1, on C3\*);
`R ∩ H ⊆ Cert_K` (C4 Theorem 2, the homographic set of the start's central configuration, exact at
`T = 0`). So `Cert_K = R ∩ H`. The set-algebra `(Cert = R) ⟺ (R ⊆ H)` under the three inclusions
is machine-checked here on all 16 subsets of a 4-set (`the_pivot_equivalence_holds_on_every_finite_model`); with `Cert = Cert_K` the three inclusions are the three theorems. This is
`b4-s2-tail-b4-algebraic-statement-p-pivot` (S2) and `b4-r-return-finite-tail-certificate` (M0),
re-checked. QED

**The fork.**
* **If only homographic rational tails exist (P true):** class K is complete; the certificate for a
  homographic start is the exact central-configuration set (`c5-s2tail-C4` §5, the Euler quintic and
  the rational-root test), and every other rational start exits `Fl` in finite time, so a finite
  validated search decides it. The whole tail is then decided by exact arithmetic.
* **If a non-homographic bounded floor exists (P false):** there is `x_0 in R ∩ Q^8`, `x_0 not in
  H`; by Corollary 7.1 no class-K (semialgebraic) certificate exists, and by `m0-tail-spin-floor`
  Theorem E no continuous lower-bound certificate exists. The witness must then be a
  **non-semialgebraic** invariant object through `x_0` — a validated analytic invariant torus, or a
  stable/unstable manifold with an exact rational point on it. This is specified but **not
  validated**: a rational point is null in `M`, so measure-theoretic KAM statements do not reach
  it, and no a-posteriori theorem passing exactly through a prescribed rational point is known.

Neither branch is decided here. P, C3\*, and the second-branch class `C'` are all open.

## 8. Cross-node assembly, and detected omissions

This is the integration mandate of group x-integration. The nine cross-node implications of
`B-NONH-AUDIT.md` §11 are the assembly gaps. Reading the eleven group indexes against each other:

| Assembly gap (B-NONH-AUDIT §11 r1-r10) | Supplied by | Status here |
| --- | --- | --- |
| `F1 & F2 & F3 ⟹ F` | a1-a7, t1 (sign), f3-* | conditional; F3 clearance `f3_clearance_of_parabolic_orbits` open |
| `F u Q ⟹ D` | `general_theorem.what_is_left_is_open` | open; the parent sorry |
| `A & S & R & M ⟹ B` | a-*, s1/s2-*, r-*, m-* | the assembly of this leaf's Props 1-6 |
| `S1 & S2 ⟹ S` | s1-*, s2-* | conditional; DR one excursion, tail = `NB(d,S1)` |
| `M0 & M1 & M2 ⟹ M` | m0-*, m1-*, m2-* | conditional; Prop 6 + J-B45 |
| `P1 & P2 & P3 ⟹ P` | p1-p3, c3-p2-* | open; P2 equality (c3) |
| `O1 & O2 & O3 ⟹ O` | o1-o8 | open; a rational start in N |
| `T1 & T2 & T3 ⟹ T` | t1-t3, r2-g9-* | open; T3 coverage (c4) |
| `R & M ⟺ bounded diameter` | r-*, m-*, this leaf Prop 7 | the pivot, conditional on C3\* |

**Omissions detected in the other ten groups** (from the indexes, checked against leaf bodies):

1. **No assembly program exists.** `B-NONH-AUDIT.md` closing: "no assembly exists". Every leaf is
   standalone; nothing imports another. The nine implications above are stated in prose in the
   CORE notes but not machine-checked. This leaf supplies the S2/M0/M2/R part (Props 1-7); the
   rest (F, P, O, T) is still prose. This is the "largest unowned obligation" the audit names.
2. **Stale status headers.** The audit warns old status headers were checked against bodies, not
   trusted. Three corrections must be carried into the notes (CONTINUE.md §"Corrections not yet
   carried"): LEAF_B T3 zero-measure sentence (false for open sets); S1 far-gap `d <= a` not
   `d <= 2a`; re-entry loss `S^{-3/2}` not `S^{-2}`. None is fixed in `LEAF_B.md` yet.
3. **Unread sources.** GMPS §§5, 7, 9-12 and Props 6.4/6.5; Fejoz 2002 and Zhao (excerpts);
   Herman, Pila-Wilkie, Julliard-Tosel, Moeckel, Meyer, Chazy, McGehee-Robinson (quoted only);
   notes 23-26, 39, 125 (unread). Every load-bearing one is a named `sorry`; nothing here rests on
   them.
4. **The S1 drift / turn-margin feed.** B5 §7 flags as unchecked whether the S1 drift leaves can
   use the turn margin `u*` instead of a carried launch margin. Not discharged here.
5. **Leaves without programs / review.** The audit lists four x-integration leaves with no
   `.chem.py` and six c4 leaves without independent review; each is a coverage caveat, not a
   counterexample.

## 9. What is shown, and what is not

| Piece | Status |
| --- | --- |
| Prop 1 (`S_1` fixed a priori; monotone section) | **proved** (program + J7 re-derivation) |
| Prop 2 (compact confinement radius `X_0`) | **proved** (program; joins JA by reading) |
| Prop 3 (pair-floor, every energy sign, inc. `eps = 0`) | **proved** (program: A1-A4 exact identities) |
| Prop 4 (tail trichotomy exhaustive, exclusive) | **proved** (program: 0/1 cells) |
| Prop 5 ("silence is not Z") | **proved** (program: the two agreeing prefixes) |
| Prop 6 (frozen routing: esc -> R/P, nfd -> M1) | **proved** on `m2-frozen` §4-6 (J-M2) |
| Prop 7 (pivot `Dec_K ⟺ P`) | **proved** from C4 Thm 1-2 (J-C4), set-algebra machine-checked |
| HIT / LAUNCH decided by a finite search | **conditional** on J-ENG, J-B3 |
| TAIL = `NB(d, S_1)`, spin floor | **open** (J-TAIL); not weakened |
| Q_II for rational starts | **open** = `Q_drift`; reduced, not decided |
| Statement P, C3\*, `C'` | **open** |

`status = reduced`, `strict_closed = false`. The lemma as posed is cut down to the single named
open statement `NB(d, S_1)` (equivalently the c5 spin floor, Q_II, or Statement P); the finite
branches and the assembly props are proved conditional on named joins. No node is closed. A
returned HIT or LAUNCH is a finite witness, but no finite search certifies TAIL. Nothing here
weakens a theorem, widens a bound, drops a case, or treats a refutation as closure.

## 10. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-compact-tail.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-compact-tail.chem.py
```

Both report: "not finished (21 theorems; resting 9 on sorry, 2 on assumptions)", no error. The
nine named steps are `the_far_body_pull_is_concave_beyond_the_section`,
`the_collision_free_orbit_is_analytic`, `the_finite_engine_certifies_hit_or_launch`,
`the_window_floor_gives_launch_admission`, `the_turn_dichotomy_and_pinch_hold`,
`the_frozen_case_two_gate_and_bootstrap`, `the_class_K_pivot_needs_C3_star`,
`the_compact_tail_floor_is_the_open_core`, `the_spin_floor_for_all_time_is_open`. The twelve
theorems that pass on exact arithmetic are the A1-A4 pair-floor identities, the bound-pair
root ordering, the trichotomy cell counts, the finite-prefix model, the section monotonicity, the
confinement sample, the pivot set-algebra, and the frozen-routing cells. Two theorems rest on
`given` assumptions (the symbolic identities). No float literal appears.

Not run (as instructed): `ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`. Nothing was
committed; no other file edited.
