# b4-s2-tail-qii-rational: is kind O empty in Case II for rational starts?

Group **s2-tail** (S2 compact encounters and infinite tails). Covers inventory residual IDs
**s2-tail-r4** (Q_II) and **s2-tail-r34** (m2 frozen). Kind: new-math / reduction.
Program: [b4-s2-tail-qii-rational.totum.py](b4-s2-tail-qii-rational.totum.py).

**Status: reduced.** The lemma is **not proved and not refuted** for rational starts. This revision
**does not repeat** the earlier reduction (the arithmetic pivot to statement P, and the two
route-equivalence theorems, which stand in the siblings `b4-s2-tail-qii-rational`'s first version,
`b4-r-return-q-ii-case-two` and `r2-g3-s2-caseII-trip-energy-exchange`). It attacks the lemma itself
through three things none of the siblings did, each new:

* **§2, correction (a).** The over-the-reals kind-O set is **not** "the stable manifold of parabolic
  infinity." The source (GMPS), now **read**, builds a **horseshoe** `X`, homeomorphic to
  `N^Z x T` (Theorem 1.4) — a Cantor set times a circle, conjugate to the Bernoulli shift
  (Theorem 6.1, applied to the three-body map via Theorem 6.3). That the kind-O set is (part of)
  `X` is read join `J9'`. The stable manifold of parabolic infinity `W^s(E_infinity)` is the
  **parabolic-escape** set (a final departure, node P), a different set.
  So the earlier leaf's `J9` ("O is the stable manifold of parabolic infinity") names the wrong
  object, and the pivot's arithmetic object (a rational-analytic manifold) is not established.
* **§2, correction (b).** Q_II(rational) is **not** CORE's statement P (slice-Herman, "the rational
  floor set is homographic"). Each implication fails on a consistent finite model, refuting the
  earlier leaf's "pivot"; this is a model check, not a proof of incomparability in general.
* **§3, new obstruction.** The leading (phase-averaged) outer-energy drift **vanishes** (standard
  averaging; the scalar conservation identity and a two-point phase average are machine-checked):
  the averaged tidal Hamiltonian is autonomous, so its energy is conserved (for a circular binary
  it is moreover axisymmetric). So no secular/averaging argument can fix the fate, and the whole
  drift is the beyond-all-orders remainder. This is complementary to the finite-order obstruction of
  `b4-r-return-q-ii-case-two` (which ruled out reading the step's expansion).

`strict_closed = false`: Q_II is open, the file carries named `sorry`s, and the refutation over the
reals is a read-only literature join. No theorem is weakened, no bound widened, no case dropped,
and no refutation is treated as closure of the parent.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS = M. Guardia, P. Martin, J. Paradela, T. M. Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351 | **Read THIS PASS** (ar5iv HTML): title, abstract, the definition of oscillatory motion, **Theorem 1.3**, **Theorem 1.4** (`X` homeomorphic to `N^Z x T`), **Theorem 6.1**, **Remark 6.2**, **Theorem 6.3**, the `W^s(E_infinity)` discussion, and the sentence "parabolic-elliptic or hyperbolic-elliptic do not belong to `X`". **Not read**: the proofs of Sections 7, 8, 11, 12. Props 6.4/6.5 read as paraphrases only. |
| [b4-o-oscillatory-real-gmps-control.md](b4-o-oscillatory-real-gmps-control.md) | **Read in full** (earlier pass). Source of U1 (pair-size sandwich), U2 (far gap), LS, A1; it converted the full GMPS PDF. Not re-derived here. |
| [r2-g3-s2-caseII-restated-trichotomy.md](r2-g3-s2-caseII-restated-trichotomy.md) | **Read in full** (earlier pass). Theorem T, Theorem A (`u_n R_n -> c`), Theorem V (pair virial), Corollary O-II, the pinch (2). |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | **Read in full** (earlier pass). The gate constants, L1 (`m_i > 2 m_k`), Case I vs II, the exact Case II escape. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **Read in full.** Statement P, the pivot, the class-K barrier (C4). |
| [b4-r-return-q-ii-case-two.md](b4-r-return-q-ii-case-two.md) | **Read in full.** The finite-order obstruction; Q_exch. |
| [o7-rational-start-on-the-infinite-orbit.md](o7-rational-start-on-the-infinite-orbit.md) | **Read in full.** Measure/dimension blind to rationals (Lemma 1); membership is Pi-2; the Liouville gap. |
| [b4-o-oscillatory-a1-rational-start.md](b4-o-oscillatory-a1-rational-start.md) | **Read in full.** The semialgebraicity no-go; the base-representation no-go. |
| [c5-s2tail-A2-q2-is-false-over-the-reals.md](c5-s2tail-A2-q2-is-false-over-the-reals.md) | **Read in full.** The corrected over-the-reals refutation. |
| notes 107, 183, 184 | 107 **read through** the m2 leaf; 183, 184 **not read** (H subtree). |
| Herman ICM 1998, Pila-Wilkie, Meyer, Zhao, Fejoz | **quoted only** (through the sibling leaves). Nothing rests on them. |

No float run is used as proof. Every number in the program is exact (`Fraction`, `turn`).

## Joins that no program checks

* **J1** (read) note-107 gate: beyond the gate the order is frozen and `r_ij <= b`. Through the m2 leaf.
* **J2** (hand) the Jacobi equations, the energy split `E = E_pair + K - Phi`, and the radial second
  derivative. Hand calculus (the trichotomy leaf).
* **J3** (hand) real analysis: an interior maximum of `R` over an interval is a turn.
* **J4** (read) "final departure" is `R(t) -> infinity`, at positive or zero speed.
* **J9'** (read, corrected) the over-the-reals kind-O set is modelled by GMPS's horseshoe `X`,
  homeomorphic to `N^Z x T` (Thm 1.4; Thm 6.1 applied via Thm 6.3), not the stable manifold of
  parabolic infinity; the latter is the parabolic-escape (P) set. The program checks only the
  *definitional* content (kind O and final departure are disjoint; a horseshoe carries both a bounded
  and an unbounded symbolic orbit); the identification with GMPS's `X` is a read join.
* **J10** (open) the rational kind-O set is empty (statement P / slice-Herman).
* **J-A1** (literature, read) the GMPS oscillatory orbit meets the frozen Case II gate.

The pinch (2) itself is proved in the trichotomy leaf on J1-J4; it is re-checked, not re-derived, here.

## 1. The lemma, stated exactly

Fix `G = 1`, exact rational masses `m_i, m_j, m_k > 0` with `m_i > 2 m_k` (necessary in Case II, L1
of the m2 leaf), `E = -W < 0`, the hit distance `d`, the section `S = max(S1, 6b)`. The pair `{i,j}`
is frozen by the gate (`r_ij = |q| <= b`, `b = B/(W - A/d)`); `k` is the far body,
`Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `mu = m_i + m_j`, `c = m_k mu`. A **turn** is a time
with `R > S`, `R' = 0`, `R'' <= 0`. With `E_pair` the Kepler energy of `{i,j}` and `u = E_pair - E`,
at every turn

    (2/21) c / R  <=  u  <=  c / (R - b).                                       (the pinch)

> **b4-s2-tail-qii-rational.** *For every exact rational start in this setting, is `sup_n R_n <
> infinity`? Equivalently, is kind O empty in Case II?* (kind O: `sup R = infinity` with
> `liminf_t R(t) < infinity`, the "no final departure" hypothesis.)

`R_n` is the turn radius and `u_n` the margin at turn `n`. This is node R/M0's `NB(d, S1)` restricted
to the frozen pair, and it is the named `sorry` `is_kind_O_empty_in_case_II` / `m1_fixed_pair_diameter`.
By the trichotomy leaf the margin `inf_n u_n > 0` holds iff `sup_n R_n < infinity` (the pinch
inverts), so Q_II is word for word "a common margin for the one fixed pair"; and kind O forces Case II
(Corollary O-II). These are the parts of the earlier reduction that stand, and they are **cited, not
re-derived** (the program re-checks only the two algebra steps).

## 2. Two corrections to the earlier pivot

### (a) The over-the-reals kind-O set is modelled by a horseshoe, not the parabolic-escape manifold

The first version of this leaf (and `b4-s2-tail-b4-analytic-kind-o-arithmetic`) routed Q_II through
`J9`: "the kind-O set is the stable manifold of parabolic infinity, a meager null union of
rational-analytic manifolds." **The source does not support this.** GMPS (read this pass):

* **Theorem 1.3.** For masses `m0 != m1`, negative energy of order 1 and large total angular momentum,
  oscillatory orbits exist: `X^- ∩ Y^+ != empty` with `X, Y ∈ {OS, B, PE3, HE3}`.
* The construction is a **horseshoe**: **Theorem 1.4** gives an invariant set `X`, homeomorphic to
  `N^Z x T` (a Cantor set times a circle), topologically conjugate to
  `(omega, theta) -> (sigma omega, theta + f(omega))`. **Theorem 6.1** is the abstract horseshoe
  theorem: for a `C^1` diffeomorphism satisfying H1-H2 there is a subset `X` and a homeomorphism
  `h: X -> Sigma` with `h o F|_X = sigma o h`. **Theorem 6.3** says the three-body return map
  `Psi~` satisfies H1-H2, so Thm 6.1 applies to it. **Remark 6.2** makes `X` hyperbolic; the
  discussion after **Thm 6.3** says the symbol tracks the proximity of a strip to the invariant
  manifolds of infinity. So the over-the-reals kind-O set is modelled by a **Cantor set times a
  circle**, **not a manifold**; the identification of the whole kind-O set with `X` is read join
  `J9'`, not a program check.
* The stable manifold `W^s(E_infinity)` is a **different** set: it is the **parabolic-escape** set
  (`PE3`), i.e. a final departure (`R -> infinity`), which the "no final departure" hypothesis of Q_II
  **excludes**. Indeed GMPS say "parabolic-elliptic or hyperbolic-elliptic do not belong to `X`".

So `J9`'s identification is wrong: the object whose rational points Q_II is about is modelled by a
horseshoe (`X = N^Z x T`, a Cantor set times a circle), and the parabolic-infinity stable manifold is
the P set. The program checks the
*definitional* half exactly (`kind_O_and_final_departure_are_disjoint_predicates`: a radius history is
either oscillatory `liminf < infinity, limsup = infinity` or departing `R -> infinity`, never both;
`the_horseshoe_coding_separates_oscillatory_from_escape`: a horseshoe carries both an unbounded and an
eventually-constant symbolic orbit). The identification with GMPS's `X` is read join `J9'`.

**Consequence.** The earlier pivot landed Q_II on "rational points of a countable union of
rational-analytic manifolds." That is not the source object. The correct over-the-reals object is
modelled by a Cantor set times a circle (a horseshoe), and the rational-membership question is whether
that horseshoe meets `Q^n`. This
does not by itself decide Q_II — by o7 Lemma 1 measure, dimension and category are blind to it — but it
corrects where the question lives, and it removes `J9` from the load-bearing path.

### (b) Q_II(rational) is not CORE's statement P; each implication fails on a model

CORE-c5-s2tail's **statement P** is: `R(d, S1) ∩ Q^8 ⊆ H` — every rational start with the all-time
gap floor and a bounded diameter is **homographic**. Q_II(rational) is: every rational
no-hit-no-final-departure start is **kind B** (bounded). These are different universal statements.
The program checks (`q_ii_and_core_statement_P_are_incomparable`) that on consistent finite worlds of
rational starts, each tagged (bounded?, homographic?):

* a **bounded, non-homographic** start exists ⟹ P false, Q_II true (so `P ⟹ Q_II` fails);
* **all** bounded starts homographic **and** an unbounded (kind-O) start exists ⟹ P true, Q_II false
  (so `Q_II ⟹ P` fails) — a kind-O start is unbounded, so it is not in `R(d, S1)` and does not touch P.

Hence neither implication holds on these models. The earlier leaf's equation "Q_II(rational) ⟺
statement P" is an **overclaim**: Q_II is the *weaker* assertion "no rational kind-O start," not the
homographic claim. This is a model check, not a proof of incomparability in general: it exhibits one
consistent world of each failure, which is all that is needed to refute the identification.
The valid link to P is only through the certificate question (C4: under C3\*, class-K certificates
decide exactly the homographic starts), which is a statement about certificates, not about truth.

## 3. The new obstruction: the leading outer-energy drift vanishes

Q_II is decided by the **change of `u` over one outer step** (outward leg, compact passage, inward
leg). `b4-r-return-q-ii-case-two` showed this step cannot be read off from its expansion in `u` (any
finite order, indeed any infinite order, leaves the fate undecided). This section gives an
independent, dynamical reason the *leading* drift cannot be read off either.

The far body `k` moves in the time-dependent potential of the binary, periodic in the inner phase.
Averaging over one full turn of the binary gives an **autonomous** averaged Hamiltonian
`H_avg(R, p_R, theta, p_theta)` (no explicit time); an autonomous Hamiltonian is a first integral of
the averaged flow, so the averaged outer energy is conserved and the leading (phase-averaged) drift is
zero (`the_averaged_outer_energy_is_conserved_so_the_secular_drift_vanishes`). For a **circular**
binary the averaged potential is moreover **axisymmetric**, so the averaged problem is integrable:
the leading tidal term is the quadrupole `cos^2(phi - s)`, whose average over the four quarter-turns
`s = 0, 1/4, 1/2, 3/4` is `1/2` for every azimuth `phi` (the standard integral); the program checks
`1/2` at `phi = 0` and `1/2` at `phi = 1/8` turn with `turn()`
(`the_phase_average_of_the_quadrupole_potential_is_axisymmetric`). That the average is `1/2` for
every `phi` is standard, not shown in the program.

**Consequence.** The phase-average of the one-step drift of the outer energy is **zero to first order**
in the fast/slow ratio (the averaged energy is conserved). So no secular/averaging argument — computing
the mean drift, or the averaged potential — can fix the sign or the fate of the drift. The whole fate
is carried by the **non-averaged remainder**, which is `o(u^N)` for every `N` when the frequency ratio
is Diophantine (the beyond-all-orders regime). This locates the difficulty precisely and agrees with
GMPS (kind O is a horseshoe, i.e. a positive-entropy phenomenon, not a secular one).

This is a **route-refutation**, not a proof or refutation of Q_II: it says the leading order is zero,
so Q_II is not decided by it. It is complementary to the finite-order obstruction of
`b4-r-return-q-ii-case-two` (which is about the leg's expansion): the averaged route is a *different*
route, and it too fails.

## 4. The refutation over the reals, and what it leaves open

The corrected theorem of C5-A2, now resting on GMPS **read** (this pass, at statement level) and on
the sibling leaf's U1/U2:

> **Theorem (C5-A2, on J-A1).** For masses `m_i > 2 m_k`, `m_i != m_j`, and `(W, L)` with `L` large,
> there is a **real** start with no hit (floor `d`), no final departure, `E = -W`, in the frozen
> Case II, of kind O. So Q_II is **false over the reals**.

What the reading adds. GMPS Theorem 1.3 gives the oscillatory orbit; its construction is the horseshoe
`X` (Thm 6.1, applied via Thm 6.3; `X = N^Z x T` by Thm 1.4), and the symbol tracks proximity to
`W^s(E_infinity)` (after Thm 6.3). The sibling leaf
`b4-o-oscillatory-real-gmps-control` (read in full) derived U1 (`c1 L0^2 <= rho <= c2 L0^2`, the pair
stays bound and separated) from eq (11)/Section 5.1/Thm 4.3 (36), and U2 (`|Q| >= 2|q0-q1|`, the far
gap) from Section 3.1/Thm 4.5/Thm 5.4, with the constants named; and A1 (the whole-`X`-orbit gap floor
and the isolating-block uniformity). The proofs of GMPS Sections 7, 8, 11, 12 are **not audited**, and
the paper gives **no rate** for the strip widths `h_{1,n}^+ -> 0` (Prop 6.4). So the refutation over
the reals is **conditional** on the read statements U1, U2, A1 and on the unaudited proofs; the honest
status is "read at statement level."

**Why this does not decide the rational case.** `a_refutation_over_the_reals_does_not_decide_the_rational_case`
checks the abstract logic on two consistent two-point models `{q rational, r real-only}`: (1)
`P(q) = true, P(r) = false` and (2) `P(q) = false, P(r) = false`; both satisfy "not for all real `x`,
`P(x)`". So "false over the reals" is silent about "for all rational `x`, `P(x)`" and its negation.
Concretely: the kind-O set is modelled by a horseshoe (a Cantor set times a circle, of measure zero,
§2a); a rational start is a
point; whether the horseshoe contains one is not decided by the horseshoe's measure, dimension or
category (o7 Lemma 1), and the horseshoe is built by a perturbative argument that places no rational
point (the rational-specialization gap W1-W3 of o7).

## 5. The assembly for the parent

`m1_fixed_pair_diameter` (the m2 leaf, corrected): for `d > G0`, `2 W d <= m_i m_j`, an orbit with no
hit and no final departure has a common margin at every turn beyond `S`. The m2 leaf proved the
unconditional diameter bound **false** on Case II (an exact escaping start), so after the escaping
orbits are removed to F2 (positive speed) and P (zero speed), the residual is **exactly** Q_II.

* **(J10 empty).** Every rational Case-II start with `E < 0`, no hit, no final departure is kind B:
  Q_II, the common margin `(2/21) c_min / sup R_n > 0`, and (with the escape removal) the
  `m1_fixed_pair_diameter` margin. `empty_rational_kind_O_gives_Q_II_and_the_margin`.
* **(a rational kind-O start).** The universal Q_II is false for that datum; the start is a genuine O
  instance for node O (O1-O3), and the D trichotomy stays exhaustive.
  `a_rational_kind_O_start_refutes_the_universal_q_ii`.

Neither branch is closed in the repository.

## 6. What is open, by name, and the smallest pieces

| Item | Status |
| --- | --- |
| Pinch, kind O forces Case II | **proved** in the trichotomy leaf on J1-J4; the pinch's floor step re-checked here |
| two framings / disjoint / horseshoe coding | **finite-model checks** (definitional only, the fleet convention; not general proofs) |
| margin/radius equivalence (both directions) | **cited** from the trichotomy leaf; only the floor⟹ceiling step is re-checked here |
| kind O and final departure disjoint; over-the-reals kind-O set modelled by a horseshoe (J9') | **read** (GMPS Thm 1.4/6.1/6.3) + checked logic |
| Leading (phase-averaged) outer-energy drift is zero | **hand/standard averaging** (scalar identity + two-point phase average machine-checked; the general `1/2` is standard, not shown in the program) |
| Q_II(rational) vs CORE's P: each implication fails on a model | **model-checked** (refutes the identification; general incomparability not proved) |
| Refutation over the reals | **conditional** on J-A1 (GMPS read, Sections 7/8/11/12 not audited) |
| Q_II for every rational Case-II start | **open** (= J10 = the rational kind-O set empty) |
| A rational kind-O start | **not produced** |
| A rational proof of Q_II | **not available**: dynamics-only ruled out (§4), the averaged route is zero (§3), the expansion route is dead (`b4-r-return-q-ii-case-two`) |

The smallest remaining statement is **(J10)**: the rational kind-O set is empty. It is *not* CORE's P
(§2b). A "no" to it needs one exact rational kind-O start, which is node O's job; a "yes" needs a
rational-points argument on a horseshoe that no tool in the repository supplies.

## 7. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run totum three_bodies/leaves/b4-s2-tail-qii-rational.totum.py
uv run totum --sorries three_bodies/leaves/b4-s2-tail-qii-rational.totum.py
```

The first prints the five `# Prints:` lines and (exact):

```text
three_bodies/leaves/b4-s2-tail-qii-rational.totum.py: not finished (13 theorems; resting 3 on sorry, 5 on assumptions)
```

No theorem is false; the run exits 0. `--sorries` lists **two** named steps:

```text
  ...: the_rational_kind_O_set_is_empty
      to show: J10 open (P / Herman): the rational kind-O set is empty for every Case II datum?
      waiting for it: theorem 'the_parent_assembly'
  ...: the_gmps_oscillatory_orbit_meets_the_frozen_gate
      to show: J-A1: the GMPS real oscillatory orbit meets the frozen Case II gate (read)
      waiting for it: theorem 'the_parent_assembly'
```

`the_parent_assembly` is the third theorem resting on a `sorry` (it uses both). The joins J1-J4, J9'
are read/hand and are not separate `sorry`-theorems (as in the earlier leaves). `ruff check` and
`ruff format --check` on this file both pass (no `E501`, no `I001`). `--sorries` on
`three_bodies/general_theorem.totum.py` was not run: nothing there was changed, and this leaf is not
joined into it. No other file was edited; nothing was committed.

## 8. Status

**reduced.** The lemma is not proved and not refuted. The refutation over the reals is delivered
(C5-A2), conditional on GMPS as read here and by the sibling leaf (J-A1). Two corrections to the
earlier reduction are established: the over-the-reals kind-O set is modelled by a horseshoe, not the
parabolic-escape manifold (§2a), and each implication between Q_II(rational) and CORE's P fails on a
model (§2b). A new dynamical obstruction holds by standard averaging (with the scalar identity and a
two-point average machine-checked): the leading (phase-averaged) outer-energy drift vanishes (§3).
`strict_closed` is **false**: Q_II is open and the file carries the named `sorry`s above.
