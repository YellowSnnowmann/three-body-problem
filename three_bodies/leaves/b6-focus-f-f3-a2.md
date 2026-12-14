# b6-focus-f-f3-a2: independent attempt at child F3 (zero-energy clearance)

Child **f3 of parent F** of [LEAF_B.md](../../LEAF_B.md): on rational `E = 0` starts that are not
already a HIT or a positive-speed ESC, decide clearance. The four named residuals are the attained
future gap `m(x) > d`, the positive limiting/scattering spin floor, the join
`conditional_report_is_sound` (with `not ESC`), and `no_bounded_orbit_at_zero_energy` (the
HIT/NOHIT join). This is independent attempt 2/3, adversarial counterexample search first.

**Status: stuck, with a precise blocker. `strict_closed = false`.** The exact child is not
proved. No counterexample to its truth was found. The attempt sharpens the blocker in four ways:
(i) the CP half is exactly rational parabolic membership (r38/O1) together with the gap
comparison (r37); the ESC half is the limiting-spin comparison `c_inf^2` against
`Theta(d) = 2 g d + 2 h_inf d^2`, with equality the tail tie (r37); (ii) the positivity half of
the spin floor **is provable** on the no-hit ESC branch, so positivity is not the obstruction,
the limit value is; (iii) the upstream HIT/NOHIT join `no_bounded_orbit_at_zero_energy` is
**unsound as stated** (`HIT(d)` is not a collision), though its conclusion is true; (iv) the
sentence "the only central configurations with rational places are the collinear Euler ones" is
**false in space** (an explicit rational 3-D Lagrange configuration exists), but it still yields
no rational homothetic start. Details and the corrected statements are below.

Companion program: [b6-focus-f-f3-a2.chem.py](b6-focus-f-f3-a2.chem.py) (10 theorems; one named
`sorry`, the open child; 7 conditional on `given` hypotheses). Checks in section 10.

## Sources, and whether they were read

| Source | Read? | Used for |
| --- | --- | --- |
| `b4-x-integration-f3-node.md`, `.chem.py` | read, full | the node's four residuals; the proof defects |
| `b4-x-integration-effective-f1.md` | read, full | style; the effective-sign background |
| `b4-f-foundations-three-kinds-and-search-joins.md` | read, full | F-a/F-b/F-c and the read joins |
| `b4-f-foundations-f3-clearance-of-parabolic-orbits.md`, `.chem.py` | read, full | Theorem P/R, the two readings, r37/r38 |
| `b4-x-integration-fix-f3-node.md` | read, full | the corrected Theorem R and Claim 7 |
| `f3-cp-structure.md` | read, full | `HE'`, the CP set, codimension and nullity |
| `f3-verdict-semantics-cp.md` | read, full | the report, R0, the timeout witness |
| `b4-f-foundations-rational-cp-and-pericentre.md` | read, full | r37, r38/O1, the scaling ray, Theorem T |
| `r2-g7-f3-rational-cp-non-homothetic.md` | read, full | BP, Theorem A, HYP-F3 |
| `f3-no-open-clearance-near-euler-cp.md` | read, full | no open certificate near a CP state |
| `r2-g7-f3-gate-holds-at-E0-escape.md` | read, full | the pair limits `h_inf`, `c_inf` |
| `f3-never-near-without-negative-pair-energy.md` | read, full | Part A (gate-free inequality) |
| `f3-exact-homothetic-clearance.md` | read, first half | the homothetic law, `R^n`, `n = 2, 3` |
| `r2-g7-f3-U2-unstable-branch-near-binary.md` | read, first 120 lines | collinear dichotomy context |
| `LEAF_B.md` (F, F3, D-to-Q), `general_theorem.chem.py` (top), `fact_what_is_left.chem.py` (zero-energy theorems) | read | the parent, the hit convention, F-a/F-b/F-c |
| `/home/ubuntu/work/chemlean/docs/specs/language.md`, `every-case.md` | read | the program |
| Moulton, Chazy, Marchal-Saari, McGehee, Fenichel/HPS, Saari, Bruns/Poincare, Danby | **not read** | named only where a quoted result is used; nothing here rests on them |

No float is used. The one numerical check is exact rational arithmetic. The 3-D configuration
check is rational; the irrational constant `3/(2 sqrt 2)` is stated and not machine-evaluated.

## 1. The exact child, and what "not already HIT or ESC" means

Fix the exact rational masses, `G = 1`, a rational `d > 0`, and a rational `E = 0` start `x`.
Write `r_ij` for the pair gaps and `m(x) = inf_{t >= 0} min_{ij} r_ij(t)`.

- **HIT(d):** some gap is at most `d` at a finite time. **CLEAR(d)** is its negation: every gap is
  `> d` at every finite time. A **collision** is a gap reaching `0`; it is `HIT(d)` for every `d`.
- **noCOLL:** every gap stays `> 0`. `HIT(d)` with `d > 0` does **not** imply a collision.
- **CP** (completely parabolic): `noCOLL` and all gaps `-> infinity`. **ESC:** `noCOLL` and one
  body leaves with positive limiting speed. **STAY:** exists for all time and every gap bounded.
- **R0:** exact rational `E = 0`, no positive-speed escape certificate, not a decided homothetic
  orbit.

The phrase "not already HIT or positive-speed ESC" is **operational**: the hit search and the
leaver search have not (yet) certified either event. So the residual contains four classes of
actual behaviour: actual HIT (the search halts eventually, section 7 of the source
`f3-verdict-semantics-cp`); actual CP (neither search halts); actual ESC (the leaver search halts
eventually, because the escape is found some day); and actual HIT with a grazing gap `= d` (the
implemented strict search at `1.003 d` may never see it). There is no fifth class: by **F-b**
(`fact_what_is_left.what_is_left_at_zero_energy`), `E = 0`, `NOHIT(0)` (no collision) and
`not ESC` give ALLPART. The last non-trivial sub-class is the *attained* tie, and its clearance
verdict is HIT.

Therefore a terminating per-start decision must dovetail three things: the hit search; the escape
search; and a decision of clearance for the starts on which both are silent. The silent starts are
the CP starts and the actual-ESC starts before their certificate is found. On the CP starts the
verdict is `m(x) > d` (Theorem R/P). On the actual-ESC starts it is the limiting-spin comparison
(section 3). That is the exact child. It is not one question but those two plus the tie.

## 2. Residual A: the attained future gap `m(x) > d`

**Theorem P (restated, source read).** If `x` is a classical solution on `[0, infinity)` with all
`r_ij -> infinity`, then `m(x)` is attained at a finite time and `m(x) > 0`; for every `d > 0`,
`CLEAR(d)` iff `m(x) > d`.

The proof is the compactness argument of the source: choose `T_ij` with `r_ij(t) > r_ij(0) + 1`
beyond it, then the infimum is a minimum on the compact `[0, T_ij]`. **No counterexample was
found.** The one point to watch is that `m` is a minimum over the three pairs and over time; the
pair attaining it attains it at a finite time, and `m(x) > 0` on a CP orbit. The attainment is
real analysis the prover does not check; it is hand-shown in the source and again by Lemma M of
`b4-f-foundations-rational-cp-and-pericentre`, read.

**Theorem R (restated with the corrected split).** For every exact `E = 0` start with actual
`not ESC` and every `d > 0`: `CLEAR(d)` iff `m(x) > d`. The proof splits on `CLEAR(d)` itself
(not on `noCOLL`): if `CLEAR(d)`, then `NOHIT(0)` holds, F-b applies, the orbit is CP, and Theorem
P gives the attained minimum, which is `> d`. The converse is immediate. The earlier split on
`noCOLL` / collision in `b4-f-foundations-f3-clearance-of-parabolic-orbits` is repaired in
`b4-x-integration-fix-f3-node`; the theorem is unchanged. This is a read join to F-b, not a
mathematical gap.

**Why "effective" fails.** `m(x)` is a limit-min of the motion. It is not a finite-time datum and
there is no known procedure that finds its attaining time. Deciding `m(x) > d` is exactly:

- **r38/O1.** Is there a rational point of `W^s(N) \ N` for a stable manifold `N` of the reduced
  flow? The CP set is a countable union of codimension-1 or -2 immersed submanifolds, hence
  Lebesgue-null ([f3-cp-structure](f3-cp-structure.md), H1/H3 quoted). Rationals are countable and
  dense, so neither measure nor density decides it. Nothing here finds or excludes such a point.
- **r37.** Given `m(x) > 0`, compare `m(x)` with `d`. On the CP set the minimum is attained, so
  `m(x) = d` is a genuine finite-time gap `= d`; it is a HIT, not a tail tie, but it is a boundary
  the strict search does not see.

The scaling ray shows an **open** certificate cannot decide this: for any start with
`0 < m(x) < infinity`, the scaled start `x_lam = (lam^2 x, v/lam)` has `m(x_lam) = lam^2 m(x)`
and `E = 0` (Lemma S of
[b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md),
shown there). At `m(x) = d` every relatively open `V` around `x` contains a scaled start on each
side of `d`, so no finite strict-inequality certificate proves either verdict (Theorem T there).
A decision therefore needs a **closed** exact certificate at the specific point. No such
certificate exists for a non-homothetic `W^s` point: the curve has no known algebraic
description. This is the precise blocker on residual A.

## 3. Residual B: the limiting/scattering spin floor

On the ESC branch the two bodies that stay behind are bound. The Jacobi split at `E = 0` is

    0 = E = mu h + mu_R V^2/2 + U,   U >= -m3 M/Lam,

with `mu = m1 m2/M`, `mu_R = m3 M/(M + m3)`, `h` the pair energy per reduced mass, `V` the
leaver's speed about the pair centre, and `U` the coupling (source
[r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md), read). If `V >= w > 0`
and `Lam` is large, `mu h <= -mu_R w^2/2 + m3 M/Lam < 0`; so the pair is bound and the `q > 0`
branch of the never-near test is **empty** at `E = 0`. This is checked exactly in the source and
rechecked in the node program. The same leaf proves, under `noCOLL`, that `h(t) -> h_inf < 0`
and `c(t) -> c_inf` exist, with `c` the pair spin. These are the two reads used below.

**Lemma (new here): on an `E = 0` ESC orbit with `NOHIT(d)`, the limiting spin satisfies
`c_inf > 0`; indeed `c_inf^2 >= g d` (with `g = G(m1 + m2)`), and if `c_inf = 0` the pair comes
within `d` at a finite time.**

*Proof.* At every moment the true pair coordinates satisfy the polar identity

    h = r'^2/2 + c^2/(2 r^2) - g/r.

At a radial turning point `r' = 0`, put `H = -h > 0`; then `c^2 = 2 r (g - H r)`, so `r` is a
root of `2 H x^2 - 2 g x + c^2 = 0`. Let `q- <= q+` be the roots. Vieta gives
`q- + q+ = g/H` and `q- q+ = c^2/(2 H)`, hence

    c^2/(2 g) <= q- <= c^2/g.                                        (1)

The program checks both inequalities exactly (section 1 of the program). The lower bound follows
from `c^2 = 2 g q- - 2 H q-^2 <= 2 g q-`; the upper from `q+ >= g/(2H)` and `q- = c^2/(2 H q+)`.

If the pair has infinitely many radial turning points `t_n -> infinity` that are local minima,
then `q-(t_n)` is the smaller root: at the larger root the Kepler part of `r''` is
`(c^2 - g r)/r^3 <= 0`, bounded away from `0` for large `t`, while the tidal radial acceleration
`f_r -> 0` because the leaver recedes. So `q-(t_n) <= c(t_n)^2/g`, and `c(t_n) -> c_inf = 0`
forces `q-(t_n) -> 0`. Then for every `d > 0` some finite `t_n` has gap `< d`, a `HIT(d)`,
contradiction.

If eventually `r'` has one sign, then `r` is monotone and bounded (the bound-pair estimate
`r <= g/H_inf` is in the source), so `r -> r*` and `r' -> 0`. Consistency of `r' >= 0` with
`r' -> 0` forces `r'' -> 0`: a negative liminf would drive `r'` below `0`, a positive limsup would
drive it above `0`. The exact radial acceleration then gives
`0 = lim r'' = c_inf^2/r*^3 - g/r*^2`, so `c_inf^2 = g r*`, and the energy limit reads
`h_inf = -g/(2 r*)`, i.e. `r* = g/(2(-h_inf)) = Q/2` with `Q = g/(-h_inf)`. The same conclusion
holds with `r' <= 0`. So the monotone case is an asymptotic approach to the circular orbit of
radius `Q/2`; its `c_inf` is positive and equals `sqrt(g r*)`. In particular, if `r* = 0` the pair
comes within `d`; otherwise `r* > d` on `NOHIT(d)` and `c_inf^2 = g r* >= g d`. Since the
function `2 r (g + h_inf r)` is increasing on `[0, Q/2]`, `r* > d` gives
`c_inf^2 = 2 r*(g + h_inf r*) > 2 d(g + h_inf d) = Theta(d)`, with equality exactly at `r* = d`.
Either way `c_inf = 0` gives a hit. So on `NOHIT(d)`, `c_inf > 0`. Finally, if `c_inf > 0`
and the pair has pericentres `q- -> q-_inf`, the limit of (1) gives `c_inf^2 >= g q-_inf`; on
`NOHIT(d)` the pericentres are at least `d`, so `c_inf^2 >= g d`. QED (hand; two reads: the pair
limits of the gate leaf and `f_r -> 0`).

**The quantitative threshold.** Let `Theta(d) = 2 g d + 2 h_inf d^2`, with `h_inf < 0`. The apsis
relation at `r = d` is `c^2 = 2 g d - 2 H d^2 = 2 g d + 2 h_inf d^2 = Theta(d)`. Since the leading
coefficient is `-H < 0`, the quadratic is positive exactly below the smaller root `q-`; so
`q-_inf > d` iff `c_inf^2 > Theta(d)`. At equality `q-_inf = d`.

On the **no-hit** branch the actual pericentres converge to `q-_inf` from above. Hence:

    q-_inf > d   => CLEAR(d);
    q-_inf < d   => HIT(d);
    q-_inf = d   => the tail tie: every gap is > d and the infimum is d, not attained, so CLEAR(d).

Therefore, on an actual `NOHIT` ESC start, `CLEAR(d)` iff `c_inf^2 >= Theta(d)`. The strict
`c_inf^2 > Theta(d)` used in `b4-x-integration-fix-f3-node` Claim 7 is sufficient but **not sharp
at equality**: equality is exactly the tail tie, and on the no-hit branch the verdict is CLEAR.
The program checks the factorisation
`c^2 - Theta(d) = 2 (q- - d)(g - H(q- + d))` and the strict direction (section 2).

**The residual.** Positivity of `c_inf` is not the obstruction; it follows from `NOHIT(d)`. The
obstruction is the **value** of `c_inf`. The angular-momentum split is exact:
`L_tot = c + mu_R (R x R')`, so `c_inf = L_tot - mu_R b_inf`, where `b_inf = lim R x R'` is the
leaver's asymptotic angular momentum about the pair centre, an impact parameter times the speed
(source, checked). It is not a function of `(E, L_tot, masses, d)` and not a finite-time datum.
Deciding `c_inf^2 >= Theta(d)` is therefore the same type of question as residual A: a real level
condition at a rational start, with equality the tie r37. No finite exact test is known. The
named sorry `c_inf_positive_at_zero_energy_escape` should be split: the positivity half is proved
here; the threshold half is the open one.

## 4. Residual C: `conditional_report_is_sound`, restoring `not ESC`

**Claim.** For every exact `E = 0` start, `CP(x)`: "if `NOHIT(0)` and `not ESC`, then all three
gaps tend to infinity and all limiting speeds are `0`" is true.

This is F-b then F-c, as the source proves. The `not ESC` hypothesis is genuinely needed: at
`E = 0` a body leaving a bound pair is exactly the case F-b excludes, and F-c's docstring omits
it. The implication is true whatever the search did; a found hit or a timeout cannot falsify an
implication whose antecedent then fails. So the mathematical content is settled.

**Why it stays a read join.** The two ingredients are `.chem.py` theorems with no `sorry`
(`what_is_left_at_zero_energy`, `at_zero_energy_all_speeds_shrink_with_the_distances`). What is
not checked is the **model-to-code** step: that the report's `NOHIT`/`ESC` predicates are the
hypotheses of those theorems, and that the Python solver passes the same objects. Chemlean has no
theory of Python programs, so no rule of proof turns "the code passes `now` to `all_part`" into a
checked sentence. Closing it needs a new rule of proof in chemlean (with its tests and an ADR),
as the sibling [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
argues. That is a precise reason, not a missing mathematical step. This residual cannot be
discharged inside the present leaf.

## 5. Residual D: `no_bounded_orbit_at_zero_energy`, and its HIT/NOHIT wording is wrong

The conclusion is true: at `E = 0` no motion both exists for all time and stays bounded. The
**stated proof** is unsound. `b4-x-integration-f3-node` and `b4-x-integration-fix-f3-node` write
"Case HIT: no all-time solution". That is false for `HIT(d)` with `d > 0`: a gap at most `d` is
not a collision, and the motion can continue for ever.

**Exact rational counterexample to the proof step** (checked, section 3 of the program). Masses
`2, 1, 2` at places `-3, 0, 3` with speeds `-1, 0, 1`. The energy is `T = U = 2`, so `E = 0`; the
start is the expanding Euler homothetic orbit with `lambda = 1/3 > 0`; the gaps are `3, 3, 6`, so
`m(x) = 3`. With `d = 10` it is `HIT(10)` at `t = 0`. The homothetic law gives
`s(t)^(3/2) = 1 + t/2`, so `s(t) >= 1` for every `t >= 0`, all gaps grow, and the motion exists
for all time. So `HIT(d)` does not end the motion.

**Corrected split and proof.** The alternatives are **collision** / **noCOLL**, not HIT / NOHIT.
If some gap reaches `0`, there is no all-time solution, so not STAY. If `noCOLL` and the motion
is bounded, let `S0` bound every gap. Each pull term is at least `m_i m_j/S0`, so

    U = sum_{i<j} m_i m_j / r_ij >= (m1 m2 + m1 m3 + m2 m3)/S0 > 0.

At `E = 0`, `I'' = 2 T - U = U` (Lagrange-Jacobi), so `I'' >= c > 0` for the constant
`c = (sum m_i m_j)/S0`; the repo's
`a_quantity_pushed_by_at_least_c_goes_past_every_bound` then makes `I` pass every bound, a
contradiction. So a bounded non-colliding `E = 0` motion is impossible. The algebra `U >= c > 0`
is checked in the program (section 4); the step `I'' >= c > 0 => I unbounded` is a repo theorem.
This repairs the join. Its conclusion did not need a HIT/NOHIT split at all, only
collision/noCOLL.

## 6. Counterexample search: what was tried and why each candidate fails

1. **A start that is `HIT(d)` but not a collision** (to refute the boundedness join): found, and
   it does refute the **proof step**, not the conclusion. Section 5.
2. **A non-collision singularity at `E = 0`** (a finite-time blow-up with every gap bounded away
   from `0`, which would evade F-b): for three bodies every finite-time singularity is a
   collision. This is classical (Painleve / von Zeipel; **not read**); the repository's model
   uses it as the "only a collision can end the motion" join. No counterexample is constructed.
3. **A rational non-collinear central configuration in space** (to refute the node's "only
   collinear rational central configurations"). Found: equal masses at `(1,0,0)`, `(0,1,0)`,
   `(0,0,1)`. All places rational; the three squared distances are `2`, so the triangle is
   equilateral and non-collinear; the force on body 1 is a positive multiple of `(-2,1,1)`, and
   `-3(place_1 - centre) = (-2,1,1)`, so it is a central configuration with
   `kappa = 3/(2 sqrt 2)`. This **refutes the sentence "the only central configurations with
   rational places are the collinear Euler ones"** in space. It does **not** give a rational
   start: `lambda^2 = 2 kappa = 3/sqrt 2` is irrational, so the velocities `lambda a_i` are
   irrational. A rational homothetic start would need a rational equilateral configuration with
   **rational side** (so that `kappa = 3/(2 s^3)` is rational) and then a rational square
   condition on `lambda`. Whether a rational-side equilateral triangle exists in `R^3` is a
   separate number-theory question; I did not settle it. So the node's sentence is refuted as
   stated, but its reduction of the rational **homothetic** stratum to collinear Euler is not
   thereby refuted; it needs that extra step, which the node does not give.
4. **A rational CP start off the collinear slice** (would make the child non-vacuous and hard):
   not found. This is exactly r38/O1.
5. **A rational tail tie `m(x) = d` not attained**: would be r37; not found. Lemma M says at
   `E = 0` it lies on the ESC branch. No construction is known.
6. **`m(x)` not attained on a CP orbit**: false; Theorem P's compactness proof is correct.
7. **A homothetic rational start from the 3-D Lagrange configuration**: impossible, because
   `lambda` is irrational. Section 6.3.

No candidate refutes the child. The child remains open, not false.

## 7. Alternative exact routes tried

- **Closed-form homothetic routes.** Collinear Euler and (in the plane) Lagrange rational starts
  are decidable: `x_i(t) = s(t) a_i`, `s >= 1`, clearance iff `min r_ij(0) > d`. The spatial
  Lagrange configuration gives no rational start. This covers a thin, exactly known stratum, not
  the child.
- **Collinear dichotomy.** In the collinear slice at `E = 0`, a no-collision state is CP, and a
  non-CP state collides (Lemma BP, read). So on that slice the only undecided input is membership
  in the 1-D stable curve `W^s(e*)`, the same thin-set question. This does not extend off the
  line.
- **Scaling.** The rational ray changes `m` by `lam^2`; it reaches a fixed `d` only when
  `d/m(x)` is a rational square (Theorem R/R2, read). It cannot decide a general start.
- **Exact algebraic certificate for `W^s(e)`.** The stable curve has no known algebraic
  description; the only known closed certificates are the homothetic ansatz and the classical
  first integrals. Bruns/Poincare (quoted, not read) rules out a new algebraic integral, but that
  is not a proof that `W^s(e)` contains no rational point.
- **Compute `c_inf` from the scattering data.** The split gives `c_inf = L_tot - mu_R b_inf`.
  `b_inf` is a free impact parameter, a limit of the motion; it is not a function of the conserved
  quantities. No finite exact route computes it from the rational start.
- **Replace the report join by checked code.** Not possible without a model-to-code rule in
  chemlean; the mathematical implication is already a repo theorem.

Every route either covers a thin stratum or meets the same wall: a rational point on a
real-analytic / transcendental level set (r37, r38/O1), or the model-to-code join. None closes
the child.

## 8. What is proved, what is open

| Item | State |
| --- | --- |
| Theorem P/R: on the actual `not ESC` branch, `CLEAR(d)` iff `m(x) > d` | proved-conditional on F-b and Theorem P's hand attainment |
| `m(x) > d` decided for every rational CP start | **open** = r38/O1 + r37; no open certificate (Theorem T) |
| positivity `c_inf > 0` on the no-hit ESC branch, with `c_inf^2 >= g d` | **proved by hand** here (section 3), conditional on the gate leaf's pair limits |
| exact ESC criterion `c_inf^2 >= Theta(d)` on the no-hit branch; `=` is the tail tie | **proved by hand**; the strict `>` in the node is not sharp at equality |
| decision of `c_inf^2` against `Theta(d)` for a rational start | **open** = the value of a limit / r37 |
| `conditional_report_is_sound` | true; **read join** (model-to-code), not machine-checkable here |
| `no_bounded_orbit_at_zero_energy` | conclusion true; **stated proof false** for `HIT(d)`; corrected collision/noCOLL proof given; the algebra is checked |
| "only collinear rational central configurations" | **false in space** (explicit rational 3-D Lagrange config); **no rational homothetic start**, but the node's proof is incomplete |
| the exact child | **not proved; no counterexample; precise blocker above** |

## 9. Joins made by reading (no program checks them)

- F-a, F-b, F-c from `fact_what_is_left.chem.py`; the hypothesis match, including `not ESC`.
- Theorem P's attainment (hand analysis; source and Lemma M).
- The pair limits `h_inf < 0`, `c_inf` exist on the ESC branch, and `f_r -> 0`
  ([r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md)).
- The apsis relation `c^2 = 2r(g+hr)` at `r' = 0` and the Vieta bounds; the program checks the
  algebra, the identification of local minima with the smaller root is hand.
- The angular-momentum split and `c_inf = L_tot - mu_R b_inf` (source check; re-read here).
- The collinear dichotomy BP and the `W^s(e*)` description ([f3-cp-structure](f3-cp-structure.md),
  [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md)).
- The model-to-code reading of the report and the search (sibling leaf's section 6).
- Vectors: `(1,0,0)`, `(0,1,0)`, `(0,0,1)`; the force direction and the central direction on
  body 1. The program checks the rational part; `kappa = 3/(2 sqrt 2)` is stated by hand.
- The classical "for three bodies a finite-time singularity is a collision" (quoted, **not read**).

## 10. Checks run, in `worktrees/leaf-b-leaves`

```sh
uv run chemlean three_bodies/leaves/b6-focus-f-f3-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f3-a2.chem.py
uv run ruff check three_bodies/leaves/b6-focus-f-f3-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f3-a2.chem.py
```

Exact results:

- `chemlean`: passes; prints the `@main` line; reports
  `not finished (10 theorems; resting 1 on sorry, 7 on assumptions)`.
- `--sorries`: lists exactly `the_child_clearance_decision` (the open child). The 7 "on
  assumptions" are the `given`-conditional apsis, threshold and boundedness implications; none is
  a hidden gap.
- `ruff check`: All checks passed. `ruff format --check`: already formatted.

Not run here: `pytest`, and `--sorries` on `general_theorem.chem.py` (the final judge runs them).
Only the two owned files were written; no existing proof, no chemlean file, and no H file was
edited.
