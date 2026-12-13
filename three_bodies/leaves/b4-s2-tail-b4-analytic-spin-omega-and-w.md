# b4-s2-tail-b4-analytic-spin-omega-and-w

Serves node S2 of `LEAF_B.md` (the infinite compact tail, case (b)). Kind: new math.
Program: `b4-s2-tail-b4-analytic-spin-omega-and-w.chem.py`
(`uv run chemlean FILE`, then `--sorries`; 15 theorems, 7 named `sorry`s, no error).

**Status: reduced, with one proposed derivation refuted as written.** The lemma is cut into
one proved package (the omega-limit facts, with `H_I` discharged), one refuted step (the
"derive the pair spin floor from compactness" instruction, which rests on a one-directional
equivalence), and two decisions left open as precise statements (W and N2). No obligation of
S2 is closed here. Nothing is asserted for a start that is not already assumed to satisfy
`NB(d, S1)`.

Covered residual ids: **s2-tail-r3** (tail-floor invariant / spin floor, sections 3, 4),
**s2-tail-r44** (omega-limit facts, sections 2), **s2-tail-r45** (W, section 6),
**s2-tail-r46** (N2, section 7). The id letters are inferred from the task text; nothing
else in the repo names them.

## Sources and joins

| Item | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/ROUND2.md`, `CORE-c5-s2tail.md` | **read.** |
| `r2-g3-s2-tail-floor-invariant.md` | **read** in full. Lemma 2 and Corollary 3 are taken from it and re-derived here (section 3). Its N2 is section 7. |
| `m0-tail-spin-floor.md` | **read** in full. Theorem A (existence of J = `NOHIT(d)`), Theorem B (a region-type J is invariant both ways), Theorem E (a continuous bound vanishes on `closure(Hit)`), Lemma S (`I >= iota`). |
| `s2-compact-tail-omega-limit.md` | **read** in full. Proposition 1 (floor case needs no regularisation), Theorem R, and the open `H_I`. |
| `m0-pair-floor-from-spin.md` | **read** in full. The radial-plunge remark: "the tide cannot create a spin floor from s0 = 0; a radial plunge has s = 0 and no floor." |
| `s2-tail-sufficient-invariant.md` | **read** in full. C3\* is not used here except through leaf C4. |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` | **read** in full. The class-K barrier, conditional on C3\*. |
| GMPS, Fejoz, Zhao (CPAM), Herman (ICM 1998), Moeckel | **quoted only, not read.** Named where used; nothing rests on an unread part. |
| **J1.** Lagrange identity / centre-of-mass reduction | **proved** here symbolically (item 1 of the program). |
| **J2.** Textbook omega-limit theory in a compact metric space | **quoted, not read.** Named `sorry` `omega_limit_package`. |
| **J3.** Painleve and Levi-Civita/KS regularisation | **quoted, not read.** Not needed in the floor case (Prop. 1 of `s2-compact-tail-omega-limit`); reported for completeness. |
| **J4.** `R(d, S1)` is closed and forward invariant | read from `m0-tail-spin-floor` Theorem A. |
| **J5.** Radial plunge (a bound pair with spin 0 falls to collision) | read from `m0-pair-floor-from-spin`. |
| **J6.** Class-K barrier | read from leaf C4; itself conditional on C3\*. |

No float run is used. Every number in the program is exact rational.

## 1. Setting and the statements

`G = 1`, exact rational masses `m_a > 0`, positions `r_a`, velocities `v_a`, centre of mass
at rest, `M = m1 + m2 + m3`, `mu_s = m1 m2 + m1 m3 + m2 m3`. For a pair `{i,j}` with third
body `k`: `q = r_i - r_j`, `r = |q|`, `mu = m_i m_j/(m_i + m_j)`, `kappa = m_i m_j`,
`ell_P = mu (q x v)` (a number in the plane). `I = sum_a m_a |r_a|^2` is the moment of
inertia; `gmin` is the least pair gap; `R` is the largest mutual distance.

* **Level.** `M0 = {E = E0, L = L0, centre of mass at rest}`, with `E0 < 0`, `L0 != 0`.
* **`NB(d, S1)(x0)`.** For all `t >= 0`: `gmin >= d` and `R <= S1`. A `Pi_1` statement.
  **This is the hypothesis of the lemma, not its conclusion.** A start satisfying it is a
  **compact-tail state.**
* **`K(d, S1)`** `= {E = E0, L = L0, com = 0 : gmin >= d, R <= S1}`, the compact safe set.

The task asks for four things: (1) a finite exact analytic invariant-set certificate for
every compact-tail state; (2) the pair spin floor `|ell_P| >= sigma_0 > 0`; (3) the
omega-limit facts; (4) decisions of the hypotheses W and N2. Section 2 proves (3) and (1)'s
existence half; sections 3 and 4 concern (2); sections 5, 6, 7 concern (1)'s finiteness half,
W and N2.

## 2. The compactness and omega-limit package (proved, given `NB(d, S1)`)

**Theorem 1.** Assume `NB(d, S1)` for `x0`.

1. **(`K` compact)** `K(d, S1)` is compact in phase space. Positions are bounded by `S1`;
   `U = sum_{a<b} m_a m_b / r_ab <= mu_s / d`, so `T = E0 + U` is bounded, hence the speeds
   are bounded. `K` is closed, so compact.
2. **(`inf I > 0`, `H_I` discharged)** `I(t) = (1/M) sum_{i<j} m_i m_j r_ij(t)^2
   >= (mu_s / M) d^2 > 0` at every time. So `inf_t I(t) >= (mu_s/M) d^2 > 0`.
3. **(orbit closure)** `A = closure{phi_t(x0) : t >= 0}` is a nonempty compact subset of `K`,
   and `phi_t(A) = A` for all real `t`.
4. **(omega-limit set)** `Omega = intersection_{s>=0} closure{phi_t(x0) : t >= s}` is nonempty,
   compact, invariant, contained in `A`, and `dist(phi_t(x0), Omega) -> 0`.
5. **(stability)** `Omega` is the attracting limit set of `x0`: it is exactly the set of
   limits of `phi_{t_n}(x0)` over all `t_n -> infinity`, so it is stable in the precise sense
   that every orbit accumulates on it and on nothing else.

*Proof.* 2 is item 2 of the program, from the Lagrange identity `I = (1/M) sum m_i m_j r_ij^2`
(item 1; the checker expands `W - M I = -|sum m_a r_a|^2` and uses the centre of mass at rest).
The upper bound on `U` in 1 is `r_ab >= d`. 3 forward inclusion is immediate from `K` closed and
forward-invariant; the backward inclusion is the standard compact-recurrence argument of `m0`
Theorem A (`sorry`). 4 and 5 are the textbook omega-limit facts for a flow with a precompact
forward orbit in a compact metric space (`sorry` `omega_limit_package`, J2), applied since 3 puts
the orbit in the compact `K`. []

**What this corrects.** `s2-compact-tail-omega-limit` left `H_I` (`inf I > 0`) open, because it
studied the tail *without* a floor hypothesis. Here the floor `gmin >= d` is the hypothesis, and
it gives `H_I` outright (part 2, an exact constant). So **`H_I` is not a separate open step of
this lemma**: the open item of that leaf was an artifact of not assuming the floor. The explicit
replacement that yields precompactness, as the task asks, is simply `NB(d, S1)` itself.

Not proved here: that `Omega` is a *uniform* attractor (a Lyapunov function), only the
pointwise `dist -> 0`. That distinction matters for W (section 6) but not for the floor.

## 3. The spin/gap relation is one-directional (proved)

**Lemma 2** (r2-g3, re-derived). At a time when the pair `P` is the kept pair (`g_P <= h gmin`),
`ell_P^2 <= 2 mu K g_P`, with `K = kappa + m_k (m_i + m_j) h`. Program item 3, first theorem.
Equivalently `g_P >= ell_P^2 / (2 mu K)`.

**Corollary 3** (r2-g3, re-derived). If `inf_t gmin(t) = 0` then along some sequence `t_n`,
`g_P(t_n) -> 0` and `ell_P(t_n) -> 0`. Program item 3, second theorem: this is the *same*
statement as Lemma 2, read by contraposition (`g_P <= d` gives `ell_P^2 <= 2 mu K d`). The
small gap bounds the spin *above*; it never bounds it below.

**Consequence (this is the correction).** The claim in the sources that "the all-time gap floor
is *equivalent* to a spin floor" is, as an equivalence, **false**: only
`spin floor => gap floor` is proved (Lemma 2), and Corollary 3 is its contrapositive, not a
converse. The missing direction is `gap floor => spin floor`, which is exactly what the task
asks to derive. It does not follow from Lemma 2 and is not arithmetic.

## 4. The proposed derivation of the spin floor fails as written (refuted step)

The task asks to "derive `|ell_P(t)| >= sigma_0 > 0` from the resulting compactness and
NOHIT/spin equivalence". Call the intended statement

> **(Q-spin)** For every `x0` with `NB(d, S1)`, `inf_t |ell_P(t)| > 0` for the kept pair `P`.

**Proposition 4.** The instruction's stated route is invalid: membership in the compact safe
set does **not** force `ell_P != 0`, and `NOHIT` alone does not close the gap.

*Proof.* (a) `K(d, S1)` contains states with `ell_P = 0`. The program exhibits an exact
rational one (item 4): masses `(1,1,1)`, `r1 = (1,0)`, `r2 = (0,1)`, `r3 = (-1,-1)` (centre of
mass `0`), velocities `v1 = (1/2,-1/2)`, `v2 = (0,0)`, `v3 = (-1/2,1/2)` (momentum `0`). Then
`r12^2 = 2`, `r13^2 = r23^2 = 5`, all `>= d^2 = 1`; `q12 = (1,-1)`, `v12 = (1/2,-1/2)`, and
`cross(q12, v12) = 0`, so `ell_12 = 0` exactly; the total spin is `L = -3/2 != 0`; and
`E = T - U < 0` (item 5, `T = 1/2`, `U = 1/sqrt2 + 2/sqrt5 > 1/2`). So a *safe* state
(`gmin >= d`) exists with a zero-spin pair on a nonzero level: compactness (membership in `K`)
cannot give the floor. (b) `NOHIT` excludes only *collisions*. In the *isolated-pair* case the
radial plunge does close the gap: at a zero of `ell_P` with the pair moving inward and its
two-body energy `<= 0`, the pair reaches periapse `~ ell_P^2/(2 kappa) = 0` in finite time, a
collision (`m0-pair-floor-from-spin`, J5). But (i) the pair may be momentarily *unbound*
(`eps_P >= 0`), moving outward against the size bound; and (ii) at a genuine three-body passage
all gaps are comparable and there is no isolated pair. Neither (i) nor (ii) is excluded by
`NOHIT`. So the conclusion does not follow, and Proposition 4's state shows the premise does not
imply it as an arithmetic fact. (b) is the mechanism, J5; the program checks only (a). []

**Corrected form.** `Q-spin` splits at the moment of each zero of `ell_P` into (i) a
momentarily-unbound outward passage and (ii) an interacting passage, and is **open**. It is the
`sorry` `spin_floor_for_all_time` of `CORE-c5-s2tail` and the open core of `m0-tail-spin-floor`
section 7 item 5. Over the reals it is very likely **false** (`CORE-c5-s2tail` A1 to A3,
conditional on unread GMPS/Zhao/Fejoz). The honest use of Lemma 2 is one-directional: a *spin*
floor is a *sufficient* device for a gap floor, never a consequence of it. So the certificate
for case (b) must certify the gap floor directly (forward invariance of a safe set), and cannot
be built as a sublevel set of `|ell_P|`.

## 5. What a finite exact analytic certificate can be

**Definition.** A finite exact analytic invariant-set certificate for `x0` is a pair `(A, T)`:
`A` is a subset of `M0` cut out by finitely many analytic equalities and inequalities with
rational coefficients, `A` compact, `A` inside `{gmin >= d, R <= S1}`, `phi_t(A) subset A` for
`t >= 0`, and `phi_T(x0) in A` for some `T >= 0` verified exactly. Soundness is immediate
(`x0` then satisfies `NB(d, S1)`).

**Reduction.** By `m0` Theorem A, *existence* of a forward-invariant `J` with the floor is
equivalent to `NB(d, S1)`; the content is the phrase "finitely given". The orbit closure `A`
of Theorem 1 is forward and backward invariant and inside `K`, so it is a certificate *iff it is
analytically definable*. It is in general the closure of a countable orbit, not finitely
specified, so `NB(d, S1)` does not by itself give a finite certificate.

**The barrier.** Under C3\* (leaf C3), every class-K (semialgebraic in `(q, v, 1/r)`)
certificate forces `x0` to be homographic (`c5-s2tail-C4` Theorem 1, J6). So for a
non-homographic rational start a certificate must be *outside* class K: a *non-semialgebraic*
analytic invariant set through `x0`, for example an a-posteriori-validated invariant torus
passing exactly through the rational point `x0` (a three-degree-of-freedom Hamiltonian; two
things are missing, `a_posteriori_kam_for_three_degrees_of_freedom` and a rational point on the
torus, `s2-tail-sufficient-invariant` section 5). The certificate-existence question is
therefore **open** and start-dependent, exactly the statement P of `CORE-c5-s2tail`; it is a
`sorry` in the program. Nothing here decides it.

## 6. Hypothesis W

**W.** `closure(Hit)` meets `{gmin > 0}`: is some collision-free state a limit of colliding
states? (`Hit` = states that reach a collision at a finite positive time.)

**Equivalence.** Let `X` be a compact piece of the level on which the flow is defined off
`Hit`. Then W holds iff the set of hitting states is not relatively closed inside `{gmin > 0}`,
i.e. iff there is a sequence of colliding orbits converging, inside `{gmin > 0}`, to a
collision-free state. This is `∂R`-type: W holds iff some boundary point of the safe set `R`
has a positive gap.

**Decision: undecided here.** No proof either way is offered. The heuristic that `Hit` is a
countable union of codimension-one sets (`m0` section 6) suggests such limit points exist, but
that is not a proof. Two facts delimit W:

* **W is irrelevant to the tail obligation.** By `m0` Theorem E, W (and only W) decides whether
  a *continuous* lower-bound function `c(x0)` can be positive at a safe start that is a limit of
  hitting starts. It does not affect the existence of the floor, of `NB(d, S1)`, or of a
  *non-robust* (exact-membership) certificate. So S2 case (b) does not depend on W. This is why
  W is not on the critical path even though it is a named obligation.
* **If `R(d, S1)` has non-empty interior (the negation of Herman's question for the slice),
  then W is expected to hold** at boundary starts of the interior. I do not prove it: it needs
  hitting orbits accumulating on interior safe points, which the Hill-component argument
  (`s2-tail-sufficient-invariant` Theorem 2 step 6) reaches for *some* gaps but not at a point
  of `{gmin > 0}`.

## 7. N2

**N2.** Is there an exact rational bounded collision-free orbit with `liminf gmin = 0`?
(`E0 < 0`, `L0 != 0`, `R <= S1`, no collision, `gmin` tending to `0` along a sequence.)

**Consequence if N2 holds (the program's item 5 core, `sorry`-free).** By the scalar fact that
"all gaps `>= d`" fails exactly at a below-`d` witness, an orbit with `liminf gmin = 0` has
`gmin < d` at some finite time **for every `d > 0`**. Hence it satisfies `NB(d, S1)` for no
`d > 0`: it lies in no class `R(d, S1)`. Equivalently (`s2-compact-tail-omega-limit` part (c)),
its `Omega` meets the collision set `Z`. So N2 is exactly "some rational bounded collision-free
orbit has `Omega cap Z != empty`", the three-body form of approaching a collision without
reaching it.

**Decision: undecided here.** No rational example is constructed and no exclusion is proved.
Two facts delimit N2:

* **Over the reals the class is non-empty.** Zhao (CPAM; a positive-measure set of bounded
  collisionless orbits with `liminf gmin = 0` on each negative level) and Fejoz (planar) give
  such orbits; quoted by `CORE-c5-s2tail` A3 and **not read here**. These are not rational
  starts and reach no rational start.
* **N2 is the reason no floor function of the data exists** (`r2-g3` N1: the level set of the
  integrals contains near-collision points). N2 being *false* for rationals would mean every
  rational bounded collision-free orbit has a positive orbit-dependent floor `d(x0) > 0`,
  compatible with `N1` (no computable `d` from `(masses, E, L, S)`). Both ways are consistent
  with everything shown here.

## 8. Residual ids and what each is given

| Id | Content (inferred) | Status here |
| --- | --- | --- |
| s2-tail-r3 | tail-floor invariant / spin floor | proof route **refuted**; statement **open** (sections 3, 4) |
| s2-tail-r44 | omega-limit facts (`Omega` existence, compactness, invariance, stability; `H_I`) | **proved given `NB(d, S1)`**; `H_I` discharged (section 2) |
| s2-tail-r45 | hypothesis W | **equivalence stated; undecided**; shown irrelevant to the floor (section 6) |
| s2-tail-r46 | N2 | **consequence proved; undecided** for rationals (section 7) |

## 9. What is shown and what is not

| Piece | Status |
| --- | --- |
| Lagrange identity `I = (1/M) sum m_i m_j r_ij^2` | **proved**, program item 1 |
| `gmin >= d` gives `inf I >= (mu_s/M) d^2 > 0` (discharges `H_I`) | **proved**, program item 2 |
| Lemma 2 and its contrapositive (one-directional) | **proved**, program item 3 |
| exact safe state with a zero-spin pair, nonzero `L`, `E < 0` | **proved**, program items 4, 5 |
| `K` compact; orbit closure compact and invariant both ways | proved given `NB` (J4, `sorry`) |
| `Omega` nonempty compact invariant, `dist -> 0` | textbook, `sorry` (J2) |
| **(Q-spin)** gap floor => spin floor | **open**; the proposed route is refuted (section 4) |
| finite analytic certificate through a non-homographic rational start | **open** (section 5) |
| **W**, **N2** | **open** (sections 6, 7) |

`status = reduced`, `strict_closed = false`: the omega package is proved given `NB(d, S1)` and
`H_I` is discharged, but the spin floor, the certificate existence, W and N2 are not closed.
There is no circular use of the orbit closure as its own certificate.

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-analytic-spin-omega-and-w.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-analytic-spin-omega-and-w.chem.py
```

The first reports "not finished (15 theorems; resting 7 on sorry, 4 on assumptions)" and no
error. The second lists exactly the 7 sorries: `omega_limit_package`,
`the_orbit_closure_is_compact_and_invariant_both_ways`, `hypothesis_H_I_holds_under_NB`,
`the_spin_floor_is_not_a_consequence_of_the_gap_floor`,
`a_finite_analytic_invariant_certificate_exists`, `hypothesis_W`,
`the_N2_orbit_for_rational_starts`. The 8 proved items are items 1 to 5 of the program.

Not run (as instructed): `ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`. Nothing
committed; no other file edited.
