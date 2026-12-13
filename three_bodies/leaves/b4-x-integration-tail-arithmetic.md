# b4-x-integration-tail-arithmetic: the arithmetic alternative for bounded tails

Group x-integration. Covers the inventory residuals **x-integration-r35** (S2 tail),
**x-integration-r36** (Q_II) and **x-integration-r57** (T_d). Serves Statement P of
CORE-c5 / [c5-s2tail-C5](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) and
the tangency class of [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md).
Program: `b4-x-integration-tail-arithmetic.chem.py`.

## Status

**reduced**, with one **refutation** and three new exact facts.

* **New exact fact 1 (scaling covariance).** The Kepler scaling `s_lam(q, v) = (lam q, lam^(-1/2) v)`
  acts on the floor predicate as "R(d, S1) -> R(lam d, lam S1) on the scaled level", and preserves
  rationality at rational-square scales. So P for one datum is equivalent to P for its whole
  scaling orbit.
* **New exact fact 2 (T_d meets Q).** The planar **Euler collinear relative equilibrium** is a
  rational point of `T_d` (d = 5/4). c1-a4 exhibited only irrational (Lagrange) points and left
  "rational points of T_d" open; the Euler instance closes it positively. It is homographic and
  bounded, so it is **not** in M1.
* **New exact fact 3 — the headline.** The **spatial isosceles barrier** (c1-b3, section 2e) gives
  an exact rational start in `R_spatial(1/10, 3)` off the homographic set, for all time with no open
  input. **The spatial analogue of Statement P — the form D needs — is FALSE.** See section 4.
  Consequence: the spatial analogue of C3\* is false, so class K is *not* confined to homographic
  starts spatially, and C4's structure theorem does not transfer to D.
* **What stays open.** The **planar** P of C4/C5 is reduced to the arithmetic of rational points on
  a closed thin set (section 5), not decided. Q_II (section 6) and the C5 start `x0` (section 7)
  are likewise reduced. No `sorry` replaces a case.

## 1. Setting and the three questions

`G = 1`, masses `m_i > 0` rational, a level `M = {E = E0, L = L0}` with `E0 < 0`, `L0`. Write
`Fl(d, S1) = {all pair gaps >= d, diameter <= S1}` and `R(d, S1) = {x in M : the forward orbit of x
stays in Fl(d, S1)}`. `H` is the homographic set (states `q_a = z c_a`, `v_a = w c_a`, `c` a
central configuration). Gaps are the three pair distances; `diam` is the largest.

* **Dimensional note.** "`Q^8`" is the rational points of the **planar** phase space reduced by
  translations (4 positions + 4 velocities). The **spatial** reduced space (the one D uses; the
  general theorem allows "up to three directions") is `Q^12`. I treat both.
* **P-planar.** For fixed rational masses, `(E0, L0)`, `d`, `S1`: is `R(d, S1) ∩ Q^8 ⊆ H`?
  (CORE-c5, section 5.)
* **P-spatial.** The same with the spatial phase space and `Q^12`, the analogue D needs.
* **Q_II.** Case II (frozen pair, `d > G0`, `2Wd <= m_i m_j`): is kind O empty, i.e. does every
  rational start with no hit and no final departure have `sup R < infinity`?
* **T_d.** The tangency class of c1-a4: bounded global orbits with `mu(x) = d`, `mu` the infimum of
  the smallest gap. Question: decide `T_d ∩ M1 ∩ Q`.

## 2. Exact fact 1: scaling covariance

For `lam > 0` put `s_lam(q, v) = (lam q, lam^(-1/2) v)` (c1-a4, Lemma S: this is a symmetry of
Newton's equations after `t -> lam^(3/2) t`; the flow-scaling is join **J-flow**, not re-proved
here). The program checks the algebra:

* `T -> T/lam`, `U -> U/lam`, so `E = T - U -> E/lam` (`energy_scales_inversely`); the energy sign
  is kept, so a bounded orbit's level stays in the negative-energy case Q of LEAF_B.md.
* `|L| -> lam^(1/2)|L|` (`angular_momentum_scales`, written via `sigma^2 = lam`).
* every gap `g -> lam g`, `diam -> lam diam` (`floor_predicate_scales`).
* `g >= d` iff `lam g >= lam d`, both directions (`floor_predicate_scales`,
  `floor_predicate_scales_back`); and `diam <= S1` likewise.

**Proposition 1 (covariance of P).** `s_lam` maps `R(d, S1)` on the level `(E0, L0)` onto
`R(lam d, lam S1)` on the level `(lam^(-1) E0, lam^(1/2) L0)`, and `H` onto `H` (homographic
states scale to homographic states). At `lam = r^2`, `r` rational, `s_lam` sends rational states to
rational states (`rational_square_scaling_is_rational`). So **P for `(m, E0, L0, d, S1)` is
equivalent to P for `(m, lam^(-1)E0, lam^(1/2)L0, lam d, lam S1)` at every rational square `lam`.**
*Proof.* By the four scalings above and J-flow. `[]` (Joins: J-flow.)

**Proposition 2 (T_d covariance).** `mu(s_lam x) = lam mu(x)`, so `s_lam` maps `T_d` to
`T_{lam d}` (`T_d_is_transitive_under_scaling`). Along a scaling curve `lam -> s_lam x`, `mu` is
strictly increasing, so `T_d` meets the curve only at `lam = 1`. This is c1-a4 Theorem 1 and
Corollary 2, re-derived as the algebraic core. It is why no open certificate decides `T_d`.

## 3. Exact fact 2: T_d meets Q (planar Euler relative equilibrium)

c1-a4 section 5 proved `T_d` non-empty using the **elliptic Lagrange** family, whose positions carry
`sqrt(3)`, and left "rational points of T_d" **open**. The **Euler collinear** relative equilibrium
settles it.

Instance. Masses `(1, 1, 1)`, `G = 1`. Places `q = (-5/4, 0), (0, 0), (5/4, 0)`. Velocities
`v = (0, -1), (0, 0), (0, 1)`. This is a rigid rotation of the collinear central configuration
`(-1, 0, 1)` about the centre with rate `omega = 4/5`. Everything is rational. The program checks:

* `T = 1`, `U = 2`, `E = -1` (`euler_re_energy`);
* `L = 5/2` (`euler_re_spin`);
* the outer force `(-5/2)/(5/2)^3 + (-5/4)/(5/4)^3 = -4/5 = -(4/5)^2 (5/4)`, the relative-equilibrium
  condition (`euler_re_is_a_relative_equilibrium`);
* gaps `5/4, 5/4, 5/2` (`euler_re_gaps_and_diameter`).

So every gap is **constant** `= 5/4`, the infimum is attained, the orbit is bounded and global. With
`d = 5/4`, `S1 = 5/2`:

**Proposition 3.** The start is a **rational point of `T_d`** and of `R(5/4, 5/2)`, and it is
homographic. It is **not** in M1: the diameter is `5/2 <= S1`, so `R = |zeta|` never crosses `S1`
outward. (`T_d_has_a_rational_homographic_point`.) `[]` (Join J-central.)

This corrects the status line of c1-a4: `T_d ∩ Q^8 != empty` (it is not left open for these data).
The **homographic** slice of `T_d` is thus non-empty and exactly known; what remains open is the
**non-homographic** slice, and its intersection with M1 (section 7).

**Remark (the general rational-Euler instance).** For any rational masses whose Euler quintic has a
positive rational root (a finite exact test, r2-g7-f3-rational-euler-homothetic-starts), the rigid
rotation of that configuration gives a rational point of `T_d` at `d =` the least scaled separation.
The example above is the equal-mass case, where the middle body sits at the centre and the
configuration `(-1, 0, 1)` is central for every mass vector.

## 4. Exact fact 3: the spatial isosceles barrier refutes P-spatial

This is the decisive result. The **spatial isosceles** family (c1-b3, section 1; masses `m, m, m3`,
body 1 at `(rho, z)`, body 2 at `(-rho, z)`, body 3 at `(0, 0, z3)`, `zeta = z - z3`,
`s = sqrt(r^2 + zeta^2)`) has gaps `2r, s, s` and, by c1-b3 section 2 from the integrals alone:

* **(2a)** `r <= Pi/e`; **(2b)** `r >= c^2/(4 m Pi)`; here `e = -E`, `Pi = m^2/2 + 2 m m3`,
  `c = 2 m r^2 theta'`, `B = 2 m m3`, `k = m^5/(4 c^2)`;
* **(2e)** `E_pair = m r'^2 + c^2/(4 m r^2) - m^2/(2 r) >= -k`, so from `E = E_pair + (f/2) zeta'^2
  - B/s` we get `B/s >= e - k`. **If `e > k` then `s <= B/(e - k)`** for all time.

All three are for **all** `t`, with no KAM, no averaging, no open input.

Explicit rational start. `m = m3 = 1`, `G = 1`, `rho = (1, 0)`, `z = 1/4`, `z3 = -1/2`
(centre of mass at `0`), `theta' = 1/2`, `r' = 0`, `zeta' = 0`. Then `c = 1`, `s = 5/4`,
`E = -37/20`, `L = (0, 0, 1)`. The program checks (`spatial_isosceles_energy`,
`spatial_isosceles_spin`, `spatial_isosceles_barrier_applies`,
`spatial_isosceles_gaps_and_diameter`):

* `T = 1/4`, `U = 21/10`, `E = -37/20 < 0`; `L = (0, 0, 1)`, so `L0 = 1 != 0`;
* `k = 1/4`, `e = 37/20 > k`, so `s <= B/(e - k) = 2/(8/5) = 5/4` for all time; also
  `r <= Pi/e = 50/37` and `r >= c^2/(4 m Pi) = 1/10`;
* at the start `s = sqrt(1^2 + (3/4)^2) = 5/4` and `2r = 2`; for all time the gaps `2r, s, s` are
  `>= 1/10` and the diameter is `<= max(100/37, 5/4) = 100/37 < 3`.

Non-homographic. The configuration at `t = 0` has squared sides `4, 25/16, 25/16`: isosceles, not
equilateral (`4 != 25/16`), not collinear (the places `(1,0,1/4)`, `(-1,0,1/4)`, `(0,0,-1/2)` are
not on one line). So it is **not a central configuration**; the orbit's shape is not a fixed central
configuration, so the orbit is not homographic (`spatial_isosceles_is_not_homographic`, join
J-central).

**Theorem 4 (P-spatial is false).** With masses `(1, 1, 1)`, `G = 1`, level `(E0, L0) = (-37/20, 1)`,
`d = 1/10`, `S1 = 3`, the start above is rational, collision-free for all time, keeps every gap
`>= 1/10` and the diameter `<= 100/37 < 3` for all time, and is **not** homographic. Hence
`R_spatial(1/10, 3) ∩ Q^12 ⊄ H`, so the spatial analogue of Statement P is **FALSE**.
(`P_spatial_is_false`.) `[]` (Joins: J-iso, the reduced energy split of c1-b3; J-central, J-reg.)

**Consequences.**

1. **The spatial analogue of C3\* is false.** The trapping set `A = {isosceles states in the level
   with s <= 5/4}` is closed, semialgebraic (the isosceles conditions are linear, `s^2 <= 25/16` is
   polynomial), forward invariant (= c1-b3 section 2e), compact, and contained in `Fl(1/10, 3)`
   (gaps `>= 1/10`, diameter `<= 100/37`). It lies off `H`. So `(A, 0)` is a **class-K certificate
   for a non-homographic start**. Therefore C4's Theorem 1 ("under C3\*, a class-K certificate
   forces a homographic start") is a **planar** statement; its spatial analogue fails.
2. **Class K is not confined to homographic starts spatially.** So the spatial tail for the
   isosceles family is decided **positively** (verdict B with an exact floor and margin) inside class
   K, with no open reduction. No new witness class is needed *for this family*.
3. **It does not force a new class for D on the spatial tail either**, since the certificate is
   semialgebraic. What it shows is that the *answer to the containment question* is negative
   spatially: rational non-homographic floored starts exist, and C4's dichotomy is a planar artefact.

**Interface with subtree H (stated, not used).** The spatial isosceles family has `Theta = 0`, so it
lies in the polar band `Z_delta` (CORE-c1 section 4.3; c1-b1 section 8). The polar-band dynamics are
owned by the H fleet. This leaf uses only the **outside-H** barrier of c1-b3 (strategy B of c1,
committed before the H run). Nothing here depends on H.

## 5. The planar arithmetic alternative: P-planar is a thin-set question

For the **planar** problem, the circumstances of section 4 do not arise: the planar mirror-isosceles
family is fixed by a reflection, so its spin is `0` and it misses a level with `L0 != 0`
(`planar_mirror_data_has_zero_spin`; C5-a Lemma 1). There is no planar analogue of the `zeta`
barrier. So P-planar is not refuted by these means, and it reduces as follows.

**Proposition 5 (the dichotomy, up to density).** Fix rational masses, `(E0, L0)` regular with
`E0 < 0`, `L0 != 0`, rational `d`, `S1`. Let `R = R(d, S1)` in the 6-manifold `M`.

* (a) If `int_M R != empty` then `R(Q) \ H != empty`, so **P-planar is false**. Because `H` is
  closed with empty interior in `M` (dimension at most 2, C5-a Lemma 3), so `int R \ H` is open and
  non-empty, and `M(Q)` is dense in `M` (C5-a Theorem A, modulo Meyer's theorem). Hence every datum
  with `int R != empty` refutes P-planar.
* (b) Contrapositive: **P-planar implies `int_M R = empty`** — the slice form of Herman's
  conjecture (quoted, not read). So P-planar can only hold on the nowhere-dense side.

**Proposition 6 (no soft proof of (b)).** On the nowhere-dense side, `R(Q) ⊆ H` is not decided by
any measure, topology or openness property: the Cantor-type construction of C5-a Theorem 5 (a closed
nowhere-dense set with positive measure and no rational point) shows that a set can be large,
closed, invariant-looking and still contain no rational point, and conversely. So P-planar in case
(b) is a genuine arithmetic statement `Pi_1`-in-H: *no closed thin semialgebraic/analytic locus off
`H` carries a rational point of `R`.* No mechanism for it is known (`Cantor`-type lemmas, Pila-
Wilkie `H^eps` bounds, and the thin-set corollary `r2-g9-t3-rational-points-on-thin-sets` all fail
to decide it). I did not decide it.

**Per-start consequence (planar).** For a rational start `x` the tail is decided as:
1. An **exact homographic test**: `x` is homographic iff its configuration is a central
   configuration (collinear with a rational Euler-quintic root, or — impossible rationally — Lagrange,
   join J-desc) and its velocity is the similarity field; both are finite exact rational tests. If
   homographic, the tail is B and the floor/margin is the apsis-times-separation bound (C4 Theorem
   2), an exact class-K certificate with `T = 0`.
2. If non-homographic, run the **semidecision for hit or launch** (r2-g4-ledger L1/L2). It
   terminates **iff P-planar fails** for that datum. So the planar tail is *reduced to P-planar*,
   exactly as CORE-c5 section 5 predicts; it is not decided.

## 6. Q_II: reduced to P-planar, not decided

Q_II asks whether kind O is empty in Case II. CORE-c5 section 5 ties it to P: if every rational
start with an all-time floor is homographic, then a finite search decides the tail (class K is
complete), so Q_II holds; if some rational non-homographic start has the floor, then T2/T3 needs a
certificate class beyond class K.

* The **spatial** isosceles family provides rational non-homographic floored starts (section 4);
  but they are **kind B** (`sup R <= 5/4 < infinity`), not kind O. So they refute P-spatial, and
  they are consistent with Q_II (they are bounded). They do **not** produce an O orbit.
* In the **circular-pair** Sitnikov sub-family (`r` fixed, third body on the axis) the effective
  potential for `zeta` is `-B/sqrt(r^2 + zeta^2)`, monotone increasing to `0`, so the third body is
  either bounded or escapes monotonically — **no oscillatory (O) orbit**. A rational O orbit needs an
  **eccentric** pair (a genuinely chaotic Sitnikov map), which is the open Arnold-diffusion problem.
* **Verdict.** Q_II is **reduced**, not decided: a negative answer needs an exact rational O orbit
  (unbounded peaks with returns), which none of the repo's constructions produces. The task's
  "construct an exact rational O orbit if the answer is negative" is **not met**, because the
  negative answer is only known spatially for **B** orbits, not for O.

## 7. The C5 start, T_d ∩ M1 ∩ Q, and D's per-start certificate

* **The C5 start `x0`** (c5-s2tail-C5 section 4: masses `(1, 1/2, 1/10)`, `E0 = -0.2582`,
  `L0 = 0.7908`, `d = 1/2`, `S1 = 30`) is rational and off the families. Its all-time floor is the
  single `Pi_1` statement `P(x0)`; the float run to `t = 10^5` is evidence only. This leaf does not
  decide `P(x0)`, and no analytic torus through `x0` is certified here. By Proposition 1, the whole
  scaling family `{s_{r^2} x0}` (rational levels `(-E0/r^2, r L0)`, floors `(r^2/2, 30 r^2)`) carries
  the same statement, so the reduction is not tied to the one level.
* **`T_d ∩ M1 ∩ Q`.** By section 3 the **homographic** points are known and rational (Euler), but
  bounded, hence **not** in M1. A point of `T_d ∩ M1` would be a non-homographic bounded-or-
  oscillating orbit with the same inner pair at infinitely many launches and `inf gap = d`. Whether
  such a rational start exists is **open**; section 4 shows the spatial family supplies floored
  non-homographic starts but with `sup R < infinity` and no launches beyond `S1`, so not M1. So the
  question "produce the rational points of `T_d ∩ M1 ∩ Q`, or prove emptiness" is **reduced**: the
  only known rational points of `T_d` are homographic (not M1), and the non-homographic ones are
  governed by the same thin-set/launch-recurrence problem as P.
* **D's per-start certificate.** (i) Homographic rational starts: exact class-K certificate, `T = 0`
  (C4 Theorem 2, section 5 step 1). (ii) Spatial isosceles starts with `E < -m^5/(4c^2)`: exact
  all-time floor and margin certificate, semialgebraic (section 4), verdict B. (iii) General
  non-homographic: reduced to the hit/launch semidecision, terminating iff P-planar fails. So every
  start of (i) and (ii) has a **complete certificate**; the residual class (iii) is a **proven
  reduction to O/P**, not just support for P.

## 8. Sources

Read in this worktree: `CORE-c5-s2tail.md` (sections 1-6), `CORE-c1-drift.md` (sections 2, 4),
`LEAF_B.md`, `ROUND2.md`, `leaves/README.md`, `B-NONH-AUDIT.md` (sections 4, 11),
`c5-s2tail-C5-...md` (full), `c5-s2tail-C4-...md` (full), `c1-a4-tangency-class-...md` (full),
`c1-b3-isosceles-u-margin-iff-z-bounded.md` (full), `b4-x-integration-zero-energy.md` (full),
`chemlean/docs/specs/language.md`. The chemlean programs of none of these were re-run here except
this leaf's own.

Quoted, not read: Meyer's theorem / Hasse-Minkowski (C5-a, section 3), Herman's ICM 1998 conjecture
(C5-a, C4), Pila-Wilkie, Moeckel (partially rigid motions), Zhao (CPAM, almost-collision tori),
Guardia-Martin-Paradela-Seara, Fejoz 2002, Chenciner-Montgomery (figure eight). Nothing here rests
on them; each appears only where a cited leaf marks it as a named `sorry` or as background.

A float run is a guess. This leaf uses none; every program number is an exact fraction.

## 9. Joins (no program checks them)

* **J-flow.** The flow-scaling law of c1-a4 Lemma S: `Phi_t(s_lam x) = s_lam Phi_{lam^(-3/2) t}(x)`.
  Standard, textbook uniqueness. The program checks only the algebra of the scalings.
* **J-iso.** The reduced isosceles energy split and the barrier (2a), (2b), (2e) of c1-b3 sections 1-2,
  read in full. I did not re-derive the dynamics by program; the arithmetic of the explicit start is
  checked exactly.
* **J-central.** For three bodies the central configurations are collinear (Euler) or equilateral
  (Lagrange) (textbook, Lagrange). A non-central configuration is not homographic.
* **J-desc.** No non-degenerate equilateral configuration has all three places rational (mod-3
  infinite descent; b4-x-integration-zero-energy Claim 5). Used only to say the Lagrange slice is
  empty over `Q`.
* **J-reg.** The level `(E0, L0) = (-37/20, 1)` is a regular value of `(E, L)` (generic; not proved
  here).

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-tail-arithmetic.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-tail-arithmetic.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-x-integration-tail-arithmetic.chem.py
```

The first reports `ok (18 theorems; resting 7 on assumptions)`. The 7 "assumptions" are the
`given(...)` lines that let a law divide (for example `lam > 0`); no theorem rests on `sorry`.
`--evidence` confirms that the 16 numerical theorems (both explicit starts, the barrier arithmetic,
the assembled `P_spatial_is_false` and `T_d_has_a_rational_homographic_point`) rest on nothing but
their own numbers. Not run: pytest, ruff, `--sorries` on `general_theorem.chem.py` (the final
judge's job). No other file was edited; nothing was committed.
