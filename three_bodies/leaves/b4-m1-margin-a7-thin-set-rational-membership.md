# b4-m1-margin-a7-thin-set-rational-membership (round 2): rational points of T_d, the equality test TD, and exact rational starts on non-open invariant sets

Group `m1-margin`; inventory residuals **m1-margin-r7** ("rational points of `T_d`") and
**m1-margin-r45** ("non-open invariant set") of `B-NONH-AUDIT.md` section 6. Serves node M1 of
[LEAF_B.md](../../LEAF_B.md) outside subtree H and the parent `what_is_left_is_open` through node D.
Kind: new-mathematics. Program:
[b4-m1-margin-a7-thin-set-rational-membership.chem.py](b4-m1-margin-a7-thin-set-rational-membership.chem.py)
(`uv run chemlean FILE`: 18 theorems, 6 resting on a named `sorry`, 12 exact and passing;
`--sorries` lists the six).

**Status: reduced, with four new exact theorems and a sharpened obstruction.** Round 1 separated
the task's two readings of `T_d` (a closed class `mu = d` and a strict class `g > d` always with
`inf g = d`) and produced a rational witness for the **closed** one. This round does not repeat that
reduction. It answers *which* starts can be in the strict class at all, and it turns the rational
question into a proved knife-edge obstruction:

* **Theorem N1 (new).** No homographic orbit (any central configuration, Lagrange or Euler, of any
  eccentricity) lies in the strict `T_d`: its least gap is a bounded Kepler conic times a constant,
  and the periapse — hence the minimum — is attained.
* **Theorem N2 (new).** No periodic orbit lies in the strict `T_d`: a periodic least-gap function
  attains its minimum, and the strict class needs the minimum *not* attained at `d`. So the rigid and
  figure-eight type witnesses are all closed-class only, and every point of the strict class has a
  non-recurrent, asymptotically grazing orbit.
* **Theorem N3 (new, the r7 obstruction).** Along the scaling ray through any rational point of the
  closed class, the *rational* points are exactly the square dilations `s_{sigma^2}` (a closed-class
  orbit is bounded and not at rest, so `q` and `v` are nonzero; rational coordinates then force `lam`
  rational while `lam^{-1/2}` rational forces `lam` to be a rational square), and their floor is
  `sigma^2 d`, equal to `d` only at `sigma = 1`. So every rational point of the closed class is a
  limit of rational points outside it: **the closed class has empty relative interior in `Q^8`**, and
  no density, measure or rational-sampling certificate can decide membership. (This sharpens
  `c1-a4` Corollary 2, which is about open sets, to the rational stratum that the task asks about.)
* **Theorem N4 (new, the r45 yes for algebraic sets).** The rigid rational start has angular
  momentum `L = (0,0,5)` and is planar; so it lies on three invariant, non-open, rational-algebraic
  sets (planar, energy, `L`). (Its velocities are perpendicular to its position line, so it is *not*
  on the collinear configuration manifold, and the position-collinear set alone is not invariant.) A
  rational start **does** lie on a lower-dimensional invariant set.

What is **not** decided, honestly: whether the strict `T_d` (equivalently `T_d^exc ∩ M1`) contains
any rational point, i.e. TD off the closed/homographic classes; and whether a rational point lies on
a *non-algebraic* thin invariant set (a KAM torus, the GMPS set `X`). Both are named as the exact
open statements they are. `strict_closed = false`.

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `leaves/B-NONH-AUDIT.md` section 6 | **read** |
| [c1-a3-failure-set-is-O-P-or-tangency.md](c1-a3-failure-set-is-O-P-or-tangency.md) | **read in full.** B, O, P, `T_d` (strict), turn, launch, M1; Theorem 3 (`x in T_d` iff `omega(x)` compact and meets `{g = d}`); the open `int T_d = empty` remark (section 5). |
| [c1-a4-tangency-class-has-no-open-certificate.md](c1-a4-tangency-class-has-no-open-certificate.md) | **read in full.** Lemma S (flow scaling), Corollary 2 (no open certificate, `T_d` has empty interior), Example 1 (Lagrange), section 6 (`<` versus `<=`). |
| [c1-c4-margin-procedure-decides-B-on-M1.md](c1-c4-margin-procedure-decides-B-on-M1.md) | **read in full.** M1+, TD, MOD; Theorems 5 to 7 (models A, B, C: TD independent of P1 to P5). |
| [CORE-c1-drift.md](CORE-c1-drift.md) | **read in full.** `T_d^exc` (section 4.1); the failure set O, P, `T_d`. |
| [CORE-c2-m1.md](CORE-c2-m1.md) | **read in full.** The per-start trichotomy; the "no open certificate" bar. |
| [c2-m1-c1-certifying-set-with-interior-is-nonwandering.md](c2-m1-c1-certifying-set-with-interior-is-nonwandering.md) | **read in full.** Fact F2 (`grad U != 0`), the open-verifier corollary, section 7 (thin sets open). |
| [r2-g9-t3-rational-points-on-thin-sets.md](r2-g9-t3-rational-points-on-thin-sets.md) | **read in full.** Theorem B (a null set cannot contain all rationals of an open piece), Theorem C (a null nowhere-dense set can carry a Zariski-dense rational set: model). |
| [b4-m1-margin-positive-02-exact-invariant.md](b4-m1-margin-positive-02-exact-invariant.md) | **read in full.** Theorem E (`K*` exists iff bounded); the OS2 positive-width obstruction; the rational relative equilibrium. |
| [b4-m1-margin-positive-03-tail-pivot.md](b4-m1-margin-positive-03-tail-pivot.md) | **read in full.** The pivot P (`R(d,S1) ∩ Q^8 ⊆ H`); Theorem 1 (homographic floor is a finite exact test); the Cantor remark. |
| [b4-m1-margin-positive-09-tangency-mod.md](b4-m1-margin-positive-09-tangency-mod.md) | **read in full.** TD-1/TD-2 (rational `T_d` points), TD-3 (rigid, no excursion), TD-4 (the reduction). |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md), [b4-m1-margin-positive-10-polar-interface.md](b4-m1-margin-positive-10-polar-interface.md), [c1-b4](c1-b4-isosceles-section-map-and-twist-near-escape.md), [c1-b6](c1-b6-isosceles-coverage-limits.md) | **read** (header, verdict, cited sections). |
| `three_bodies/general_theorem.chem.py` | **read** (header and the "no two bodies come within d" wording). |
| Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (GMPS); Figueras, Haro, Luque, arXiv:1601.00084 (FHL); Moeckel; Bruns/Poincare; Herman | **quoted, not read.** Named only where the open items live. Nothing rests on them. |
| Wintner/Saari (central configurations); Picard-Lindeloef; Weierstrass; Bolzano-Weierstrass; Heine-Borel | textbook, **recalled, not read from a text.** |

No float run is used in any claim. Every program number is an exact rational identity.

## 1. Setting, and the definitional fault

Masses `m_i > 0`, `G > 0`, hit distance `d > 0`, centre-of-mass phase space away from collisions.
For a start `x = (q, v)` write `g(t)` for the least pairwise distance while the orbit exists, and
`mu(x) = inf_{t >= 0} g(t)`. A start is **bounded** if its orbit is global and its diameter is
finite. `E < 0` throughout.

The corpus holds **two inequivalent tangency classes**, and the task's two phrasings pick different
ones:

* **Closed class** `T_d^cl` (`c1-a4` section 0, `c1-c4` section 0): `T_d^cl = {x : global, bounded,
  mu(x) = d}`. The least gap may be **attained** at `d` (a grazing orbit).
* **Strict class** `T_d` (`c1-a3` section 1): `T_d = {x : global, bounded, g(t) > d for all t,
  inf_t g(t) = d}`; the infimum is **not** attained, equivalently (`c1-a3` Theorem 3) `omega(x)` is
  compact and meets `{g = d}`. This is the class the task's parenthetical names.
* **Relation.** `T_d ⊂ T_d^cl`, and `T_d^cl \ T_d = {mu = d, the minimum is attained at d}` is the
  grazing set. `T_d^exc` (`CORE-c1-drift` section 4.1) is the sub-part of `T_d` whose launch margin
  `J_n -> 0` along excursions; it is the part that can meet M1.

**TD** (`c1-c4` section 5): for a bounded `x`, decide `mu(x) = d` against `mu(x) < d`. This is the
**closed**-class membership question.

**M1+** (`c1-c4` section 0): `E < 0`, no positive-speed escape, and the same inner pair at every turn
that occurs before any hit. It contains starts with finitely many turns, including starts with **no**
turn beyond the section `S1` (so membership can be vacuous).

The fault stands: the task's "(the compact omega-limit case meeting `{gap = d}`)" is the **strict**
class of `c1-a3`, while "the exact equality test TD" is the **closed** class of `c1-c4`. Round 1
exhibited one rational point and showed it is in the closed class only. This round shows that this is
not an accident of that example: **every** exactly-written rational candidate in the corpus is in the
closed class only (Theorems N1, N2).

## 2. Theorem N1: no homographic orbit is in the strict class

**Theorem N1.** Let `x` be a homographic start with `E < 0`. Then the least gap of its orbit attains
its minimum, so `x` is not in the strict `T_d`. In particular no Lagrange (equilateral) and no Euler
(collinear) orbit, at any eccentricity, is in the strict `T_d`.

*Proof.* By the homographic reduction (S5) the motion is `x_i = rho(t) Q(t) a_i` with `a` a central
configuration and `rho` a Kepler conic `rho(theta) = p/(1 + e cos theta)`, `0 <= e < 1` (the orbit is
bounded, so `rho` is bounded, which rules out `e >= 1`). The gaps are `r_ij(t) = rho(t) |a_i - a_j|`
(homogeneity of the Euclidean distance), so `g(t) = rho(t) phi_min` with
`phi_min = min_{i<j} |a_i - a_j| > 0`. For the
conic, `1 + e cos theta <= 1 + e` (because `cos theta <= 1`), with equality at `theta = 0`, so
`rho(theta) >= p/(1+e) = rho(0)` for every `theta`: the denominator is largest, hence `rho` smallest,
at the periapse, which the Kepler orbit passes through once per period. So `min_t rho = p/(1+e)` is
**attained**, and `min_t g = phi_min p/(1+e)` is attained. A start whose least gap attains its
minimum is not in the strict class (which requires `g > d` for all `t` with `inf g = d`). QED.
(Program `T8`, exact at `p = 4`, `e = 1/3`: `rho_min = 3`, `rho_max = 6`, denominator largest at
`cos theta = 1`.)

**Consequence.** The strict class has **no homographic member at all**, with or without excursions.
Round 1's rigid witness (masses `(1,1,1)`, `q = (-5,0),(0,0),(5,0)`, `omega = 1/10`, `d = 5`) and
`positive-09` TD-1/TD-2 are the `e = 0` case, and the Lagrange elliptic family of `c1-a4` Example 1 is
the `e > 0` case: all attain their minimum. The rigid witness is in M1+ only **vacuously**: its
diameter is `10 < 2a = 24` and the far-body distance `15/2 < S1`, so it makes no trip and no turn, and
the M1+ clause is empty for it. It therefore decides the closed-class rational question without
exercising any of the "one margin for all trips" content of M1 — the reason this leaf's positive
result is structural, not a step in the c1 certificate.

## 3. Theorem N2: no periodic orbit is in the strict class; the class is asymptotically grazing

**Theorem N2.** Let `x` be a periodic start (global orbit with period `T > 0`). Then the least gap
attains its minimum, so `x` is not in the strict `T_d`. Hence every point of the strict `T_d` has a
non-periodic orbit; combined with `c1-a3` Theorem 3, its `omega`-limit is a compact invariant set that
does not contain its orbit, on which the minimum gap `d` is attained.

*Proof.* `t -> g(t)` is continuous and `T`-periodic; by Weierstrass (S6) it attains its minimum on
`[0, T]`, and periodicity makes that the global minimum. So `inf g = min g` is attained. The strict
class needs `g(t) > d` for all `t` (so the attained minimum is `> d`) **and** `inf g = d` (so the
attained minimum is `= d`); these are mutually exclusive, the arithmetic checked in program `T9`
(the attained minimum `5` equals `d = 5` and is not `> 5`). For the second sentence, if `x` is in the
strict `T_d` then by Theorem 3 of `c1-a3` (`S3`) `omega(x)` is compact, invariant, contains no
periodic orbit of `x` itself, and meets `{g = d}`. QED.

**What this settles.** Every exactly-written periodic orbit in the corpus — the relative equilibria
(`positive-02` Theorem 3.1), the figure-eight type (quoted), the entire rigid family — is in the
**closed** class only. The strict class is realised (if at all) only by non-recurrent,
asymptotically grazing orbits: those that approach the tangency set `{g = d}` without reaching it
(`c1-a4` section 6, the KAM picture). No such orbit is exhibited here.

## 4. Theorem N3: the closed class is knife-edge on the rationals (the r7 obstruction)

**Theorem N3 (rational-square dilations).** Let `x in T_d^cl` be rational. For every rational
`sigma > 0` the point `s_{sigma^2} x = (sigma^2 q, sigma^{-1} v)` is rational, and its floor is
`mu(s_{sigma^2} x) = sigma^2 d`, equal to `d` only at `sigma = 1`. Hence `s_{sigma^2} x -> x` as
`sigma -> 1` through **rational** points **outside** `T_d^cl`: the closed class has empty relative
interior in `Q^8`, and every rational member is a limit of rational non-members.

*Proof.* By the flow scaling law (S2) `mu(s_lam x) = lam mu(x) = lam d`, and `s_lam` keeps global
existence and boundedness; with `lam = sigma^2` (`sigma` rational) the image `(sigma^2 q, sigma^{-1} v)`
of rational data is rational, and `lam^{-1/2} = sigma^{-1}` is rational. So
`mu(s_{sigma^2} x) = sigma^2 d`, which equals `d` exactly when `sigma = 1`. For `sigma != 1` the
point is bounded and global but has floor `!= d`, so it is **not** in `T_d^cl` (it is `B_strict` for
`sigma > 1`, a hit for `sigma < 1`). The map `sigma -> s_{sigma^2} x` is continuous with value `x` at
`sigma = 1`. QED. (Program `T5`, exact for `sigma = 2, 3, 1/2`: rational images, floors
`20, 45, 5/4 != 5`; program `T6`: the ray meets the class only at `lam = 1`.)

**Why this is the obstruction for r7.** The task asks whether `T_d` "contains a rational point". The
closed class does (round 1), but Theorem N3 shows the property is not detectable from rational
samples: no test that is locally constant on rational points, and sound and complete for `T_d^cl`,
exists, because every rational member has rational non-members arbitrarily close. This is the exact
form of the `c1-a4` Corollary 2 statement (about **open** sets) transported to the **rational
stratum**, which is what "rational points of `T_d`" means. Together with `r2-g9` Theorem C (a null
nowhere-dense set can carry a Zariski-dense rational set) it says no measure or Baire argument
decides it either.

**Honest boundary.** Theorem N3 is about `T_d^cl`. For the **strict** class the same scaling is used
by `c1-a4` Corollary 2 (no open certificate; `int T_d = empty`), and the strict class has *no* known
rational member to apply N3 to. So N3 decides the *closed*-class rational question decisively (the
answer is "the set is knife-edge, and I exhibit the rational members") while the *strict*-class
rational question stays open (section 5).

## 5. TD in M1+: the exact state, and the soft no-go (r7 proper)

**Theorem N4-status.** On M1+, TD (for bounded `x`, decide `mu(x) = d` against `mu(x) < d`) is:

* **decided** on the class of starts whose orbit is homographic: by Theorem 1 of
  `b4-m1-margin-positive-03` the gaps are `rho(t)|a_i - a_j|`, so `mu = rho_min phi_min` and
  `diam = rho_max phi_max`, a finite exact test on rational data; and by Theorem N1 such a start is
  never in the strict class;
* **open** off it, in the exact form: `T_d^exc ∩ M1` is non-empty iff there is a rational start with
  `E < 0`, NOHIT(d), infinitely many excursions through `S1` with the same inner pair, and launch
  margin `J_n -> 0` (equivalently the inner-pair periapsis tends to `d` from above). This is
  `positive-09` TD-4, re-derived; it is route (I) of round 1, and its negation on rational starts is
  route (II), the pivot P of `b4-m1-margin-positive-03`.

**No soft proof (new framing).** TD is **independent of the five soft properties P1 to P5** (scaling,
`mu` upper-semicomputable, size lower-semicomputable, hits r.e., margin = B_strict): in `c1-c4`
model B, `B_strict` is decidable yet `T_d` is not, so no argument using only P1 to P5 decides TD.
Any decision of TD must use a property of the Newtonian flow beyond scaling and semicomputability.
This is `c1-c4` Theorem 6 (its S5 here is that theorem). So r7 proper is **not** decided by N1 to N3,
and cannot be decided softly; it is exactly the analytic question "does a bounded M1 orbit have
`inf g = d` not attained with a rational start", i.e. an exact asymptotic-tangency statement on the
periapsis sequence.

**The route the corpus then has.** By `positive-09` TD-4, deciding `T_d^exc ∩ M1` is deciding
`{J_n -> 0}` for rational M1 starts. It is a `Pi_2`-flavoured exact-equality event (a limit of a
computable sequence of periapsides), not a boundedness or drift statement, so it is disjoint from
node R and node M and is not closed by the compactness certificate.

## 6. The second question (r45): exact rational starts on non-open invariant sets

The lemma's second clause: "decide whether an exact rational start can lie on a non-open invariant
set (a KAM torus or lower-dimensional invariant set)". It splits into an algebraic half (decided) and
a transcendental half (open, with a proved obstruction).

**Theorem N4 (decided, algebraic).** The rigid rational start of section 2 lies on the planar set,
the energy level `{E = -1/4}` and the angular-momentum level `{L = (0,0,5)}`, three invariant,
non-open, rational-algebraic sets. So an exact rational start **can** lie on a lower-dimensional
invariant set.

*Proof.* All data are rational. The angular momentum is `L = sum m_i q_i × v_i` with
`q_1 = (-5,0,0)`, `v_1 = (0,-1/2,0)`, etc.; the `z`-component of `q_i × v_i` is `5/2` for `i = 1, 3`
and `0` for `i = 2`, so `L = (0,0,5) != 0` (program `T10`). Every `q_i, v_i` has `z = 0`, so the
orbit is planar: the planar set (all `z = 0`) is invariant (the forces have no `z`-component when all
`z` are zero), non-open (codimension `>= 1`) and rational-algebraic, and the start is in it. The
energy level and the `L` level are each invariant and non-open, and by S4 the energy level is a
regular codimension-one level. **The start is *not* on the collinear configuration manifold:** its
positions lie on the `x`-axis and its velocities on the `y`-axis, so no common line carries both, and
the position-collinear set alone is not invariant (a perturbation with a transverse velocity leaves
it). QED.

**Theorem N6 (the transcendental half: obstruction proved, existence open).** For a non-algebraic
thin invariant set — the graph `I = V(theta)` of an analytic KAM torus, or the GMPS hyperbolic set
`X` — membership of a rational point is an exact codimension equality that no positive-width or
interval test decides; and whether a specific rational point lies on a specific torus (OS2) is open,
with no rational point of `X` known.

*Proof.* Membership of `x = (theta_0, I_0)` on the graph is the equality `I_0 = V(theta_0)`. A test
`I_0 in (V(theta_0) - eps, V(theta_0) + eps)` with `eps > 0` also accepts the non-member
`(theta_0, V(theta_0) + eps/2)`, strictly inside the interval and not equal to `V(theta_0)` (program
`T12`). So only an exact identity decides; the KAM value `V(theta_0)` is analytic and non-constant,
generally irrational, and has no finite rational certificate (`positive-02` Theorem 4.1). Existence:
OS1 (the torus exists) is FHL Theorem 2.5, quoted; OS2 (rational membership) is open; and no rational
point of the GMPS set `X` is known (`c2-m1-a3` section 6(d), `c2-m1-a4` section 5.1, quoted). QED.

**Answer to r45, in one line.** Yes for algebraic lower-dimensional invariant sets (Theorem N4,
decided); for a KAM torus or `X` the question is exactly OS2 / rational membership in `X`, open, with
the positive-width obstruction of Theorem N6 proved. The literal question is answered; the hard
(non-algebraic) one is not.

**Why the hard version does not collapse to the closed class.** A rational point of a KAM torus with
least gap `d` would be a point of the **strict** `T_d` (`c1-a4` section 6). So r45's hard case is one
way r7's strict case can be realised: it is a *sufficient* condition for the strict class to contain a
rational point, but not a necessary one (a strict-`T_d` rational point need not lie on a torus). The
common content of the two is the statement "a rational point lies on a bounded invariant set whose
least gap is `d` but is attained only in the limit". This leaf records that r45's hard case would
settle r7's strict case positively, and adds the N1/N2 exclusions (no homographic, no periodic such
point), but does not decide either.

## 7. The H interface (stated, not claimed)

The only known positive instances of "a rational start on a bounded non-open invariant set with a
certified all-time margin", outside the homographic set, lie in the spatial isosceles family, which
is the polar band `Z_delta` (`CORE-c1-drift` section 4.3; `b4-m1-margin-positive-10`). Their margin
comes from the integrals below the pair threshold `kappa = varpi^2 |E| > 1/4` (`c1-b4` Theorem A) or
from a certified invariant circle (subtree H, `c1-b5` Theorem V, whose KAM step is a named `sorry`).
They are **inside** subtree H's domain and do not touch outside-H M1. Per the brief this leaf excludes
the polar subcase and states the interface only: any outside-H use must go through the H fleet's
`H4`/`C_new` results, which are not assumed here.

## 8. What is shown, what is not, and the joins

**Shown (exact, by program and hand).**

1. The closed class `T_d^cl` contains an exact rational point of M1+ (round 1; program `T1`–`T4`,
   `T11`).
2. **New.** No homographic orbit, at any eccentricity, is in the strict `T_d` (N1, `T8`).
3. **New.** No periodic orbit is in the strict `T_d`; strict points are asymptotically grazing (N2,
   `T9`, `S3`, `S6`).
4. **New.** Every rational point of `T_d^cl` is a limit of rational non-members; `T_d^cl` has empty
   relative interior in `Q^8` (N3, `T5`, `T6`, `S2`).
5. TD is decidable on the homographic class by a finite exact test, and is independent of the soft
   properties P1 to P5 (N4-status, `T7`, `c1-c4` Theorem 6).
6. **New.** An exact rational start lies on three invariant, non-open, rational-algebraic sets
   (planar, energy, `L = (0,0,5)`) (N4, `T10`, `S4`).
7. **New.** No positive-width test decides rational membership on a KAM graph (N6, `T12`).

**Not shown (open).**

* r7 proper: whether the strict `T_d`, or `T_d^exc ∩ M1`, contains any rational point (route I/II).
* r45 hard: whether a rational point lies on a KAM torus or on the GMPS set `X` (OS2).
* r45's hard case (a rational point on a KAM torus or on `X`) is a sufficient condition for r7's
  strict case, not an equivalent one (section 6).

**Named `sorry` in the program (`--sorries` lists these six).**

1. `S1_the_finite_time_flow_exists_unique_and_continuous` (textbook ODE).
2. `S2_the_flow_scaling_law` (`c1-a4` Lemma S; hand-proved there).
3. `S3_an_omega_limit_is_compact_and_nonempty` (`c1-a3` Lemma 3.0, Theorem 3).
4. `S4_the_energy_level_is_a_regular_codimension_one_set` (`c2-m1-c1` F2).
5. `S5_the_homographic_reduction` (`b4-m1-margin-positive-03` J-hom; includes the periapse traversal).
6. `S6_a_continuous_function_on_a_compact_set_attains_its_minimum` (textbook Weierstrass).

**Joins made by reading (no program checks them).** J-def (mu, B, closed and strict `T_d`, M1+,
`T_d^exc`: `c1-a3`, `c1-a4`, `c1-c4`, `CORE-c1-drift`); J-hom (= S5); J-C3 (the pivot P and C3* of
`b4-m1-margin-positive-03` / `CORE-c5-s2tail`); J-soft (P1 to P5 and model B, `c1-c4` section 9);
J-KAM (OS1 = FHL Theorem 2.5, quoted); J-GMPS (no known rational point of `X`, quoted).

No theorem was weakened, no bound widened, no case dropped. Nothing rests on a source that was only
quoted except where a named `sorry` says so. Only this leaf and its program were edited; nothing was
committed.

## 9. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run ruff check three_bodies/leaves/b4-m1-margin-a7-thin-set-rational-membership.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-a7-thin-set-rational-membership.chem.py
uv run chemlean three_bodies/leaves/b4-m1-margin-a7-thin-set-rational-membership.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a7-thin-set-rational-membership.chem.py
```

Results: `ruff` clean; `format --check` clean. `chemlean` prints the `@main` line and
`not finished (18 theorems; resting 6 on sorry)`. `--sorries` lists exactly the six named inputs
above. `general_theorem.chem.py` was not touched, so its sorry list is unchanged (not re-run here).
