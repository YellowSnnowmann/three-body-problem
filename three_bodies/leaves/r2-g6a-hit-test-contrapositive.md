# r2-g6a-hit-test-contrapositive (serves G6a-note89, kind reduction)

Status: **proved** (round 2), with the joins by reading listed below. Every step is shown,
either by program here or by hand in a sibling leaf that I read and rechecked. The round 1
version of this leaf was "reduced" because four siblings were missing. They now exist, and their
statements fit the inputs this assembly needs. Program:
[r2-g6a-hit-test-contrapositive.chem.py](r2-g6a-hit-test-contrapositive.chem.py).
`uv run chemlean` says "not finished (23 theorems; resting 5 on sorry, 18 on assumptions)".
`--sorries` lists four named hand steps: `bootstrap_items_on_the_window`, `clock_and_duhamel`,
`polar_angle_of_the_minimum` and `time_reversal_for_past_window`. Each is proved by hand in the
sibling leaf it names. The fifth theorem resting on sorry is the assembly, which waits on them.

New in round 2:

* A **d-free form (3\*)**: the hypothesis "all gaps >= d" can be dropped completely. What is left
  is a bound on the minimum of r over one clock turn. That turn ends before time 6.53. (3') is
  one line from (3\*), for every d > 0. So no hypothesis on d is needed, and not even d itself.
* The interfaces were checked against the actual sibling statements (section 2). They fit,
  with one note: the tide-bound leaf takes r <= 2.04 as a hypothesis, and the bootstrap proves it.
* Two Kepler identities and the bound |f| <= 39.2 lambda are now checked in this program. They
  no longer rest on a sorry here.
* The spin form in physical units is checked in all three cases. Round 1 showed only one.

## Joins by reading, and sources

Sources (all in this repo):

* Note 89 (`three_bodies/notes/89-b-binary-clock.md`), sections 1, 2, 4, 5: **read in full**.
  Section 3 (the clock used for (2)) is not used.
* h14 section 3 step 3 and h311 section 4: **read in round 1**. They are the consumers. h12
  quotes (3) through notes 95 and 89 and is not used here.
* Siblings, **read in round 2**: `r2-g6a-bootstrap` (all of it), `r2-g6a-clock-lemma` (all of it),
  `r2-g6a-kepler-identities` (sections on (i) and (ii)), `r2-g6a-tide-bound` (statement and
  section 3), `r2-g6a-units-dictionary` (section 6), `r2-g6a-window-geometry` (steps 4 and 5).
* No outside paper is used. Variation of constants, Fubini and the polar angle are textbook
  calculus. They are proved or stated by hand in the clock-lemma leaf and **not quoted**.

Joins that no program here checks:

* **J1. Bootstrap items 1 to 4 on [0,7].** Proved by hand in `r2-g6a-bootstrap` sections 2 to 4:
  the tide estimate (Claim A), R'' >= -|Y''| (Claim B), and the first-exit argument. Its scalar
  steps are checked in its own program. Sorry `bootstrap_items_on_the_window` here.
* **J2. Clock lemma.** Proved by hand in `r2-g6a-clock-lemma` sections 3 to 5: tau is a C^1
  bijection, Duhamel, the integrated-twice identity (Fubini), int |sin| = 4 and int k = 2 pi over
  a turn. Sorry `clock_and_duhamel` here.
* **J3. Vector facts** behind the two identities checked here: Lagrange's identity
  y^2 + |s|^2 = r^2 |u|^2, q.q'' = -1/r + B, and the chain rule d/dtau = r d/dt. All are one
  line. They are also in `r2-g6a-kepler-identities` (proved, 17 theorems, no sorry).
* **J4. Polar angle.** A point of the unit circle is (cos t, sin t) for some t in [0, 2 pi).
  Sorry `polar_angle_of_the_minimum`.
* **J5. Time reversal** for the past window: `r2-g6a-bootstrap` section 5 and
  `r2-g6a-window-geometry` step 3. Sorry `time_reversal_for_past_window`.
* **J6. pi < 3.1416.** Classical, quoted. 22/7 works too.
* **J7. Physical units.** Lengths scale by a, |s_phys|^2 = kappa a |s|^2. This is in
  `r2-g6a-units-dictionary`, which is proved.
* **J8.** The program's scalar theorems are joined by substituting equal quantities.
* No float is used anywhere.

## 1. Statement

Axis units: lengths in a, times in sqrt(a^3/kappa), kappa = G(m1+m2). Here a is the osculating
inner axis at time 0, so the inner energy at time 0 must be negative. Notation of note 89: q, u,
r = |q|, y = q.u, s = q x u, rho = 2/r - |u|^2, B = q.T, Y, V, R = |Y|, w = Y.V/R,
gamma = m3/(m1+m2), c = max(m1,m2)/(m1+m2), lambda = 2 gamma/D^3, e0 = sqrt(1 - |s0|^2).

**Hypotheses.**

* H0. rho(0) = 1. This is the choice of unit.
* H1+ (future window). For some D > 0: lambda <= .001 and
  R0 + 7 min(0, w0) - 2.04 c > D + 49(1+gamma)/(2 D^2).
  H1- (past window): the same with min(0, -w0). Both follow from the form with -7|w0|
  (`size_of_w_covers_both_windows`).
* H2. The solution exists on [0,7] (resp. [-7,0]). A classical solution exists only while there
  is no collision, so this is the same as "collision free on the window".

**Theorem (3\*), d-free.** Under H0, H1+ and H2 on [0,7], there is a time
t_m <= 2 pi (1 + 39.2 lambda) < 6.53 with

    r(t_m) <= 1 - e0 + 157 lambda.

The same holds on [-7,0] under H1-, with some t_m >= -6.53.

**Corollary (3'), the contrapositive of note 89 (3).** Let d > 0 be any number. If moreover all
three gaps stay >= d on the window, then

    1 - sqrt(1 - |s0|^2) + 157 lambda >= d.

Proof: the pair gap r is one of the three gaps, so d <= r(t_m). Only the pair gap is used. The
other two gaps play no role once H2 holds. The bootstrap shows they stay above D anyway.

**Physical form.** Put D = R/(2a), with R = |Y| physical and a the osculating axis at the test
time. Then lambda = 16 gamma a^3/R^3. With p = a(1 - e) and d_phys = a d:

    p >= d_phys - 2512 gamma a^4/R^3,
    |s|^2 - kappa d_phys (2 - d_phys/a) >= -5024 kappa gamma a^4/R^3.

In the physical form H1 is a real assumption on R' = R/a and w' (axis units):
R'/2 + 7 min(0, w') - 2.04 c > 98(1+gamma)/R'^2 and 16 gamma/R'^3 <= .001
(`hypothesis_one_at_half_the_distance`). It does not follow from lambda <= .001 alone.

## 2. The interfaces: what each sibling gives, and what is used

| Input used here | Sibling statement (read) | Fit |
| --- | --- | --- |
| (r0-1)^2 + y0^2 = 1 - \|s0\|^2 at rho0 = 1 | kepler-identities (i): \|b\|^2 = (r\|u\|^2 - 1)^2 + rho y^2 = 1 - rho\|s\|^2, and r\|u\|^2 - 1 = 1 - rho r | exact; also checked here (`amplitude_identity_from_the_inverse_axis`) |
| r_tautau + r = 1 + f, f = (1-rho) r + r B | kepler-identities (ii) | exact; also checked here (`radial_equation_in_the_clock`) |
| \|rho-1\| < 15 lambda, r < 2.04, \|B\| <= lambda r^2 on [0,7] | bootstrap items 1 to 3 | exact. Bootstrap needs H0, H1+, lambda <= .001 and a solution on [0,7]; gaps are used only for existence |
| \|T\| <= lambda r when the segment is farther than D | tide-bound; also bootstrap Claim A | tide-bound assumes r <= 2.04 and R >= D + 2.04 c; bootstrap items 2 and 4 supply both, and bootstrap repeats Claim A itself |
| \|f\| <= 39.2 lambda | clock-lemma (a) | exact; also checked here, both signs (`forcing_bound_from_the_bootstrap*`) |
| tau(7) > 2 pi; \|r - k\| <= 156.8 lambda on [0, 2 pi]; tau_m with k(tau_m) = 1 - e0 | clock-lemma (b), (c), (d) | exact. Clock-lemma was "proved-conditional" on kepler-identities and bootstrap, which are now both proved |
| Reversal sends w0 to -w0 and keeps rho, \|s\|, r, R, gaps | bootstrap section 5 | exact. e0 depends only on \|s0\| at rho0 = 1, so the conclusion is the same |

Nothing in a sibling is weaker than what is used here. One point a reader could miss: the
clock lemma's text assumes "all gaps >= d" only to get existence and r > 0. Under H2 alone,
r > 0 on the compact window, since a classical solution has no collision, so min r > 0 there.
This is what makes (3\*) d-free.

## 3. Proof of (3\*)

Assume H0, H1+, H2 on [0,7].

**Step 0 (bootstrap, J1).** On [0,7]: |rho - 1| < 15 lambda, r < 2.04, |B| <= lambda r^2.
r > 0 because the solution is classical on [0,7]. By compactness, min r > 0 there.

**Step 1 (amplitude).** At rho0 = 1 the identity gives (r0 - 1)^2 + y0^2 = 1 - |s0|^2 = e0^2,
so |s0| <= 1 and 0 <= e0 <= 1 (`e0_from_spin_when_rho_is_one`). Put
k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau. Then k >= 1 - e0 >= 0. The minimum 1 - e0 is taken
at some tau_m in [0, 2 pi) (`kepler_circle_has_minimum_one_minus_e0`, J4). At e0 = 0, k = 1.
**d <= 1/2 does not enter here.** Note 89 needs it only for e > .49 in its section 3.

**Step 2 (forcing).** f = (1 - rho) r + r B obeys |f| <= 15 lambda (2.04) + lambda (2.04)^3
= 39.089664 lambda <= 39.2 lambda on [0,7]. This is checked here for every real rho, r in
(0, 2.04] and B, both signs.

**Step 3 (clock, J2).** tau(t) = int_0^t ds/r is a C^1 increasing bijection of [0,7] onto
[0, T\*]. On [0, min(T\*, 2 pi)], delta = r - k solves delta'' + delta = f with zero data
(`radial_equation_in_the_clock`, and k'' + k = 1, k(0) = r0, k'(0) = y0). By Duhamel,
|delta| <= 39.2 lambda * 4 = 156.8 lambda <= 157 lambda
(`error_of_clock_solution_is_at_most_157_lambda`). Next,
t(tau) = int k + int delta <= 2 pi + 39.2 lambda * 2 pi < 6.53
(`time_error_integral_is_at_most_39_2_lambda_two_pi`, `total_time_of_one_turn_is_below_seven`).
If T\* <= 2 pi, this gives 7 = t(T\*) < 6.53, which is false (`clock_must_reach_a_full_turn`).
So T\* > 2 pi, and the estimates hold on all of [0, 2 pi].

**Step 4 (the minimum).** t_m := t(tau_m) <= t(2 pi) < 6.53. Then
r(t_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda
(`minimum_of_the_gap_within_one_turn`). QED.

**Past window.** Apply (3\*) to the reversed solution q~(t) = q(-t), Y~(t) = Y(-t). Its data are
(q0, -u0, Y0, -V0). They have the same rho0 and |s0|, and w~0 = -w0. H1+ for the reversed
solution is H1- for the original (J5).

**(3') from (3\*).** `hit_test_contrapositive_axis_units`: d > 0, r(t_m) >= d and
r(t_m) <= 1 - e0 + 157 lambda give d <= 1 - e0 + 157 lambda. The program has no other
hypothesis on d.

## 4. Physical form (J7)

With rho0 = 1, a(1 - e0^2) = |s0|^2 in axis units, so 1 - e0 = p/a. Multiply (3') by a:

    p >= a d - 157 a lambda = d_phys - 157 * 16 gamma a^4/R^3 = d_phys - 2512 gamma a^4/R^3

(`periapsis_in_physical_units`, `spin_inequality_constant_5024`).

Spin form. In axis units p(2 - p) = |s0|^2. Put c = 157 lambda. From (3'), d <= p + c, and
0 <= p <= 1. Then p(2 - p) - d(2 - d) = (p - d)(2 - p - d) >= -2c. The program checks all
three cases: p >= d; p < d with 2 - p - d >= 0; p < d with 2 - p - d < 0
(`spin_inequality_both_cases`, three paths, each shown). Multiply by kappa a. Since
2c kappa a = 5024 kappa gamma a^4/R^3:

    |s|^2 - kappa d_phys (2 - d_phys/a) >= -5024 kappa gamma a^4/R^3.

Note 89 section 5 writes d for d_phys. The formula is the same.

## 5. Is a hypothesis on d needed?

**No.** (3\*) has no d at all. (3') holds for every d > 0. If d > 1 + 157 lambda, (3') says that
H2 with all gaps >= d is impossible. That is right, since r(t_m) <= 1 + 157 lambda.

Where note 89 uses d <= 1/2: only in section 3, the proof of (2), through e > 1 - rho d > .49
and the denominator .94. Note 89 (2) does need it. (3) does not. It uses only k >= 0 and
e0 <= 1, and both follow from rho0 = 1.

## 6. What the consumers must check

* **Side of the window.** H1+ covers only [0,7]. A consumer who wants the past window needs H1-.
  `r2-g6a-window-geometry` step 4 has an explicit state where H1+ holds and H1- fails. h14 and
  h311 bound 7|w|, so they check the -7|w0| form and get both sides
  (`size_of_w_covers_both_windows`). Route B of window-geometry uses forward windows only, so
  for h12's (b') the point does not matter.
* **Which gap.** Only the pair gap r = |q| of the chosen pair is needed in (3'). The other gaps
  are not used.
* **Negative inner energy at the test time.** Otherwise there is no a and the statement is empty.
* **H1 at D = R/(2a)**, i.e. R'/2 + 7 min(0, w') - 2.04 c > 98(1+gamma)/R'^2 and
  16 gamma/R'^3 <= .001 in the axis units of the test time. This is h14 step 3's own estimate
  and `r2-g6a-hypothesis-check`. It is not shown here.
* **Window length.** 7 axis units are 7 a^{3/2}/sqrt(kappa) physical time, and the minimum
  comes before 6.53 of them.

## 7. What is not claimed

* That 157 is sharp. 156.8 works, and so would 4 * 39.089664 = 156.358656.
* Anything about the lower bound on the minimum in note 89 section 4. It is not needed.
* That H1 holds in any application. That is the consumers' job (section 6).

## 8. Verdict

**Proved**, with hand joins J1 to J8, all shown in this file or in sibling leaves that are
proved and that I read. Corrections to the wording of the task:

1. "Window on one side" means H2 on that side, together with H1+ (future) or H1- (past).
   Note 89's min(0, w0) form gives only the future side.
2. "Collision free" means H2: the solution exists on the window. The gap floor d is not needed
   for (3\*). It enters (3') only through the pair gap at one time.
3. The physical form needs H1 at D = R/(2a). This is an assumption on R/a and w'.
4. No hypothesis on d is needed for (3). (2) needs d <= 1/2.

Reproduce: `uv run chemlean three_bodies/leaves/r2-g6a-hit-test-contrapositive.chem.py` and the
same with `--sorries`. Not run: the full test suite and ruff, as instructed.
