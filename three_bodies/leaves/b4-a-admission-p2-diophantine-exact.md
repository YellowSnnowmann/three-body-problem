# b4-a-admission-p2-diophantine-exact. The exact P2 equality test at the section

Serves node A (admission) joined to node P2 (exact equality at the escape threshold), first
section. Covers inventory residual **a-admission-r24** (the P2 Diophantine test). Kind:
computation. Strategy: the exact-arithmetic admission tower (a1-a7) applied to the section state.

Status: **reduced.** The exact rational-arithmetic test decides non-equality (and its sign) off the
non-generic locus, above an explicit threshold. The non-generic locus is reduced to a bounded-quantity
test with the second-order coefficient computed exactly and made decidable. Three things stay open
and are named: the first-order normal form **NF_1**, the later-crossing real criterion **LATER-real**,
and the later-crossing rational height bound **LATER-rational**. No step here is a float run.

Program: [the checks](b4-a-admission-p2-diophantine-exact.chem.py)
(29 theorems; 3 resting on sorry, 13 on assumptions).

This supersedes the earlier attempt of the same stem. What changed: the loose identity
`Delta = D - Phi` is corrected (it was false as an identity; its sign form is true); the headline "equality decided exactly off the locus" is corrected (the exact
arithmetic is a *semi-decision of non-equality*, and needs a threshold); the work bound **W** is
discharged as a cited proved-conditional theorem with an **explicit constant**, so it is no longer a
bare sorry; and the second-order coefficient `d_4` is shown to be exactly decidable for rational
inner data.

## Joins by reading, and sources

- [p2-rational-start-diophantine.md](p2-rational-start-diophantine.md) and its `.chem.py`:
  **read in full.** Its Proposition W, Theorem D and grid, the `F = 0` discussion (section 4) and the
  later-crossing discussion (section 5) are the base. Its three sorries W, N2, LATER are what this
  leaf corrects. Its Theorem D gives only the nonvanishing `Delta != 0`, and reads the sign from
  note 16's sign test; it does not state the identity below. The loose identity `Delta = D - Phi`
  that the repo uses (b4-x-integration-p2-equality section 4 and section 6; its sign form is (J-A)
  of c3-p2-s1-l3-liouville-gap-ladder) is false as an identity and is corrected here.
- [r2-g5-p2-equality-as-exact-energy-integral.md](r2-g5-p2-equality-as-exact-energy-integral.md):
  **read.** Its Theorem 1 (equality is a minimum) and **Theorem 2(v)**: on `Delta = 0` the critical
  shot has `|F(0)| <= 32 sqrt(2) K a^2 S^-3`. This is the work bound with an explicit constant; it is
  proved-conditional there on H16, (H) and J1 to J4. It discharges W here.
- [CORE-c3-p2.md](CORE-c3-p2.md): **read in full.** Its section 3 item 18 and section 4 fix the
  verdict; the generic case and the later legs are the two things it leaves open. Item 5 is the P2
  separation `c3-p2-s2-l1` that this leaf's on-locus case reduces to.
- [b4-x-integration-p2-equality.md](b4-x-integration-p2-equality.md) and its `.chem.py`:
  **read.** The closed form of `d_4`, the orbit mean `<q q>`, the two signs `9/16` and `-9/8`, the
  order table `d_5 = 0`, the descent threshold `S <= C_5/|d_4|`, and the named sorry NF_1.
- [c3-p2-s1-l1-critical-energy-expansion.md](c3-p2-s1-l1-critical-energy-expansion.md): **read.**
  The same closed form of `d_4`, the order table `k = 4, 6, 7, 8, ...` with `d_5 = 0`, and the
  statement that the octupole `d_6` is zero for a circular inner orbit (section 8). The source for
  "`d_6 = 0` for circular" here; b4-x does not state it.
- [b4-a-admission-global-p2-separation.md](b4-a-admission-global-p2-separation.md): **read.** Its
  section 6 Case 1 is the same exclusion in the global setting; its Case 2 (N2) and Case 3 (LATER)
  are the two open pieces this leaf sharpens.
- [r2-g5-p2-ivt-criterion-for-later-preimages.md](r2-g5-p2-ivt-criterion-for-later-preimages.md):
  **read.** Theorem N and the criterion `G_k` give the real later crossing; NICE + SIGN on the
  compact set `Lambda` is its open residue.
- Note 16: **quoted only, not read here.** It is the hypothesis H16 as p2-equality states it, a hand
  proof under review. Nothing here rests on note 16 beyond H16.
- Notes 132 and 182: **quoted, not read here.** Used only for what they do not give (a later-crossing
  height bound). Nothing rests on them.

Hand joins no program checks:

- **(J-ID)** the exact identity `Delta = (F - Phi)/(S (v + v*))` with `F = S w - 2K`,
  `w = v^2 + |b|^2/S^2`, `Phi = F` at the critical speed. Proved exactly in the program
  (`delta_is_the_energy_defect_over_S_v_plus_vstar`).
- **(J-W')** the work bound `|Phi| <= C_F/S^2` with the explicit constant `C_F = 32 sqrt(2) K a^2`,
  valid for `S >= S* = max(1, 2a, 2 c2/K)`, `c2 = H^2 + 48 K a^2`: Theorem 2(v) of
  r2-g5-p2-equality-as-exact-energy-integral (read; proved-conditional there on H16, (H), J1 to J4).
  Here it enters as a `given` bound. The arithmetic of the constant is checked in the program.
- **(J-NF)** the first-order normal form `Phi = d_4/S^2 + d_6/S^3 + rho` with `|rho| <= C_1 S^(-7/2)`,
  uniform on the compact family; it pins `C_5 = sup|d_6| + C_1 S0^(-1/2)`. Named sorry.
- **(J-D4)** the closed form of `d_4` and the orbit mean, checked in b4-x-integration-p2-equality.
- **(J-SF)** a positive rational is a rational square iff every prime has an even valuation in it
  (the 3-adic parity argument, J4 of p2-rational-start).
- **(J-L)** later crossings: Theorem N of r2-g5-p2-ivt-criterion-for-later-preimages (read),
  conditional on H16, `H_ret`, NICE and SIGN; and L2 (no height bound at a later crossing).

No float run is used.

## 0. The statement, and the corrections

The task: give the exact rational-arithmetic equality test for P2 at the section, corrected on the
non-generic locus; when `2 K S` is a rational square, `F` may be zero, so replace the false claim
"`F != 0` for every rational start" by the proved bound `|F| <= C/S^2` there; prove the second-order
correction is nonzero on the critical ascent (or name where it can vanish) and that a later crossing
can satisfy `Delta = 0`.

Three corrections, all established here.

1. **The loose identity `Delta = D - Phi` is false.** `Delta = v - v*` is a difference of *speeds*;
   `D - Phi = F - Phi` is a difference of *energies*. They are related by
   `Delta = (F - Phi)/(S (v + v*))` (J-ID). Only the sign and the zero set were ever used — and the
   sign form `sign(Delta) = sign(D - Phi)`, which is (J-A) of c3-p2-s1-l3, is *true*; the corrected
   identity gives both: `sign(Delta) = sign(F - Phi)` and `{Delta = 0} = {F = Phi}`.
2. **"Equality is decided exactly off the locus" is too strong.** The exact arithmetic computes a
   nonzero integer numerator `N` and floors `|F|`, so it can prove `Delta != 0` and its *sign*; it can
   never prove `Delta = 0`. It is a sound semi-decision of *non-equality*, and only above the
   threshold `S^2 > C_F b2 d q`. Off the locus *alone* is not enough (the program exhibits an
   off-locus state below the threshold on which the test is silent).
3. **The second-order correction is not always nonzero.** It is the orbit-averaged quadrupole
   `c_2 = d_4/(2K)`. It is `3/64` for the circular 1:3 binary in its plane, but it vanishes on a
   codimension-one set (the magic angle `cos^2 i = 1/3` for a circular inner orbit). The correct
   statement is "nonzero off `{d_4 = 0}`, and `{d_4 = 0}` is decidable", not "nonzero on the
   critical ascent".

## 1. Setting

Positive rational masses, `G = 1`, `K = m_1 + m_2 + m_3`, `m = m_1 + m_2`. At the section `R = S`,
the outer velocity is `V = v e + b/S`, so `w = |V|^2 = v^2 + |b|^2/S^2` is rational when `v` and
`|b|` are. Write

    E = w/2 - K/S,     F = S w - 2K,     eps = F/(2K) = S E / K.

`F = D` is the same quantity as `D = S F(0)` of b4-x. `Delta = v - v*(d; S)` is the defect, and
`Sigma = {Delta = 0}` is the graph of the critical speed `v*` (H16, Theorem A of p2-equality). The
critical speed is `v*` with `F|_(v*) = Phi(x', S)`.

## 2. The exact identity and its sign

`F(v) = S (v^2 + |b|^2/S^2) - 2K`, so `F(v) - F(v*) = S (v^2 - v*^2) = S (v - v*)(v + v*)`. Hence

    Delta = v - v* = (F(v) - F(v*)) / (S (v + v*)) = (F - Phi) / (S (v + v*)).

This is exact, and `S (v + v*) > 0` for `v >= 0`, `v* > 0` (program
`delta_is_the_energy_defect_over_S_v_plus_vstar`). It corrects the loose identity and gives
`sign(Delta) = sign(F - Phi)` and `{Delta = 0} = {F = Phi}` directly.

## 3. The exact test off the locus: floor, threshold, and the fate sign

Write `2K = a2/b2`, `S = n/d`, `w = p/q`, all in lowest terms. Then

    F = (n/d)(p/q) - a2/b2 = N / (b2 d q),     N = b2 n p - a2 d q,

a whole number (program `F_is_the_whole_number_over_the_denominator`).

**Theorem D (exact, off the locus).** Let `N != 0` and `S >= S*` (the family hypothesis of
(J-W')). Then `|F| >= 1/(b2 d q)`. If also
`S^2 > C_F b2 d q`, then `|F| > C_F/S^2`, so by (J-W') the shot is not critical and `Delta != 0`.
Moreover `sign(Delta) = sign(N)`: `N > 0` gives `Delta > 0` (fast escape), `N < 0` gives `Delta < 0`
(a turn).

*Proof.* `N` is a nonzero whole number, so `|N| >= 1` and `|F| = |N|/(b2 d q) >= 1/(b2 d q)`
(program `a_nonzero_numerator_gives_the_exact_floor`). The threshold `S^2 > C_F b2 d q` is exactly
`1/(b2 d q) > C_F/S^2` (program `the_floor_beats_the_bound_at_the_stated_threshold`). Then
`|F| > C_F/S^2 >= |Phi|`, so `F - Phi` has the sign of `F`, i.e. of `N`, and is nonzero (programs
`off_the_locus_above_the_threshold_a_fast_escape`, `..._a_turn`). QED, given (J-W').

This is sharper than the earlier "`Delta != 0`": it decides the *fate* (fast escape or turn) exactly.
But it is a semi-decision: it certifies non-equality and its sign, never equality.

**Off the locus alone is not enough (correction 2).** The threshold is a genuine extra condition.
Masses 1, 3, 2 (`2K = 12`), `S = 1`, `w = 1`: `N = -11 != 0`, yet `S^2 = 1 <= C b2 d q` for every
`C >= 1`, so the floor does not beat the work bound and the test is silent (program
`off_the_locus_alone_does_not_reach_the_threshold`). This example is the arithmetic point at small
`S`, and `S = 1` is below the family's `S >= S*`; the threshold is still a genuine hypothesis of
Theorem D, and within the family it can fail too: for `S = n/d` in lowest terms with `d` large,
`S^2 = (n/d)^2` stays near `S0^2` while `b2 d q` grows with `d` (a rational `w` has denominator
`O(n^2)`), so `S^2 > C_F b2 d q` can fail on states of the family.

**The procedure.** Given a rational section state `(a2, b2, n, d, p, q)` and the constant `C_F`:
compute `N`; if `N != 0` and `S^2 > C_F b2 d q`, answer `Delta != 0` with `sign(Delta) = sign(N)`.
This terminates and is sound by Theorem D. Below the threshold it is silent (the floor and the work
bound may overlap). Example: masses 1, 3, 2 with `a = 1`, so `C_F = 192 sqrt(2) < 272`, and
`S = 25`, `w = 1`: `N = 13`, `|F| = 13 > 272/625` and `S^2 = 625 > 272` (program
`off_the_locus_the_start_is_excluded_above_the_threshold`). A state at `S = 7` would need
`S^2 = 49 > C_F >= 271`, which fails, so it is not excluded at the true constant (`C = 12` there was
below `C_F`).

## 4. The work bound, with an explicit constant

(J-W') `|Phi| <= C_F/S^2` with `C_F = 32 sqrt(2) K a^2`, from Theorem 2(v) of
r2-g5-p2-equality-as-exact-energy-integral: on `Delta = 0` the critical shot has
`|F(0)| <= 32 sqrt(2) K a^2 S^-3`, and `|Phi| = S |F(0)|`. The bound holds for `S >= S*` with
`S* = max(1, 2a, 2 c2/K)`, `c2 = H^2 + 48 K a^2`, as Theorem 2 requires; that hypothesis is part of
the family and is kept below. The constant is effective. It sharpens
the cruder figure `48 K a^2` by the factor `2 sqrt(2)/3`:
`(2 sqrt(2)/3 * 48)^2 = (32 sqrt(2))^2 = 2048` exactly (program
`the_explicit_work_bound_constant_is_32_root_two_K_a_squared`). So W is no longer a bare sorry: it is
a cited proved-conditional theorem with a computed constant, entering the program as a `given`.

## 5. The non-generic locus: `F = 0`

The integer floor is silent exactly when `N = 0`, i.e. `S w = 2K`. This is the true locus, for any
rational `w`. When the speed `u = |V|` is rational (`w = u^2`), `F = 0` iff `(S u)^2 = 2 K S`
(program `F_vanishes_exactly_when_two_KS_is_a_square`), so on that part `N = 0` iff `2 K S` is a
rational square. Without the perfect-square restriction on `w`, `F = 0` can occur with `2 K S` not a
square: masses 1, 3, 2 (`2K = 12`), `S = 7`, `w = 12/7` (not a perfect square) give `N = 0` and
`F = 0` while `2 K S = 84` is not a square (program
`a_general_rational_speed_can_give_F_zero_off_the_square_locus`). The `N`-test and the reduction
below handle both cases identically.

The rational-square test is decided by valuation parity: `is_rational_square` returns whether
`num/den` in lowest terms is a rational square, and it agrees with the integer square roots on a grid
(program `the_rational_square_test_is_exact_on_a_grid`); `12` is not a rational square and `16`,
`36` are (program `twelve_is_not_a_rational_square_but_sixteen_is`). An example on the locus (program
`on_the_locus_a_rational_start_has_F_zero`): masses `(1/2, 1/2, 1)`, `K = 2`, `2K = 4`, `S = 4`,
`w = 1`, `2 K S = 16` a square, `F = 0` exactly with rational speed `1`.

What survives on the locus is (J-W'): `|Phi| <= C_F/S^2`, a bound, so it excludes nothing. By (J-ID),
`D = F = 0` gives `Delta = -Phi/(S (v + v*))`, so the state is in `Sigma` iff `Phi = 0`. And
`Phi = d_4/S^2 + d_6/S^3 + ...` (J-NF). So the equality question on the locus is: is the bounded
quantity `Phi` exactly zero? This is the "bounded-quantity test" the lemma names, and it is exactly
the P2 separation (section 8).

## 6. The second-order correction, exactly and decidably

The leading coefficient of `Phi` is the orbit-averaged quadrupole (J-D4):

    d_4 = (K mu a^2 / (2 m)) [1 - 6 |A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2],

with `a` the inner semi-major axis, `A` the Laplace vector (`|A|` the eccentricity), `s = q x u`
the inner spin, and `e` the outer direction. The S^-2 coefficient of `eps` is `c_2 = d_4/(2K)`.

**Circular inner orbit.** `|A| = 0` and `|s|^2 = m a`. Writing `cos^2 i = (s.e)^2/(m a)`, the bracket
is `1 - 3 cos^2 i` (program `the_circular_bracket_is_one_minus_three_cos_squared`), so
`d_4 = (K mu a^2/(2m)) (1 - 3 cos^2 i)`.

**The correction is not identically zero.** For the circular 1:3 binary (`m = 1, 3, 2`, `a = 1`) the
prefactor is `9/16`, so in the orbit plane `d_4 = 9/16` and `c_2 = 3/64`; from the pole `d_4 = -9/8`
(program `the_one_three_circular_values`). Both signs of b4-x are reproduced.

**Where it can vanish.** `d_4 = 0` iff `1 - 3 cos^2 i = 0` iff `cos^2 i = 1/3` (program
`the_correction_vanishes_exactly_at_the_magic_angle`): the magic angle, nonempty, so no statement
"`F = 0` forces `Delta != 0`" holds uniformly. This is the correction to the false claim that the
second-order correction is nonzero on the critical ascent: it is nonzero off `{d_4 = 0}`, and the
zero set is the magic angle.

**`d_4` is decidable for rational inner data.** For rational inner Kepler data the inner energy, `a`,
`|A|^2 = 1 + 2 E_in |s|^2/kappa^2`, `A.e` and the bracket all lie in the real quadratic field
`Q(sqrt D)` with `D = |q|^2`; for a circular rational orbit `D` is a perfect square and `d_4` is
rational. The program carries an exact `Q(sqrt D)` class with an exact zero test (valuation/perfect
square detection) and an exact sign (comparison of `a^2` with `b^2 D` on the mixed-sign branch), both
grid-tested (`the_quadratic_field_arithmetic_is_exact_on_a_grid`), so `d_4 = 0` and `sign(d_4)` are
decided by rational arithmetic on the pair `(a, b)`. A worked eccentric case: masses 1, 3, 2
(`m = 4`, `K = 6`, `mu = 3/4`), `q = (1, 2, 0)`, `u = (1, 0, 0)`, `e = (0, 0, 1)`, `D = 5`. There
`a = (20 + 32 sqrt 5)/59`, `|A|^2 = 5/4 - 2 sqrt 5/5`, `A.e = 0`, and `d_4` is a nonzero element of
`Q(sqrt 5)` whose sign is decided exactly (program
`the_eccentric_rational_start_has_d4_decidable_in_Q_sqrt5`). So the stratum `{d_4 = 0}` is not a
black box: membership is decidable.

**The descent on the locus.** On `D = 0`, `Phi = d_4/S^2 + rho` with `|rho| <= C_5/S^3` (J-NF). If
`d_4 > 0` and `S > C_5/d_4` then `d_4/S^2 > C_5/S^3 >= |rho|`, so `Phi > 0` and
`Delta = -Phi/(S(v+v*)) < 0`: not in `Sigma` (program
`on_the_locus_a_nonzero_d4_coefficient_excludes_equality`; the sign case `d_4 < 0` is the same with
`|d_4|`). So the exact exclusion extends to the locus wherever `d_4 != 0` (decidable), with the
threshold `S > C_5/|d_4|`.

**Where it stops.** On `{d_4 = 0}` the first term is zero and the next coefficient `d_6` decides.
For a circular inner orbit `d_6 = 0` too (the octupole carries the eccentricity; c3-p2-s1-l1
section 8, "`d_6` octupole, zero for circular"; the order table of c3-p2-s1-l5 section 2), so
the descent runs to the phase term at `S^(-7/2)`. The coefficient's exact form and its zero set are
the open obligation **N2** of p2-rational-start. This leaf computes `d_4` and its zero set and makes
them decidable; `d_6` and beyond are not computed here.

## 7. Later crossings

A later crossing state is `P^{k-1}` of a rational start. The return time is an elliptic-type
integral, so the state is not rational and has no known height; the exact test of section 3 cannot
run there (program `the_first_section_decision_does_not_reach_later_crossings`).

- **Real starts: a later crossing can satisfy `Delta = 0`.** On a connected set of section states
  carrying a later crossing, if `Delta` at that crossing takes both signs, the intermediate value
  theorem gives a state where it is zero. This is Theorem N / criterion `G_k` of
  r2-g5-p2-ivt-criterion, conditional on H16, `H_ret`, NICE and SIGN on the compact arrival set
  `Lambda` (program `a_later_crossing_can_satisfy_delta_zero` checks the scalar model of a
  transversal crossing; `the_later_crossing_ivt_criterion` is the named sorry). So the blanket
  "not decided" of the sorry LATER is corrected: for real starts the answer is (conditionally) yes.
- **Rational starts: open.** A rational start reaches `Sigma` at a later crossing only if it lands
  on the pull-back `P^{-k}(Sigma)`. Deciding this needs an effective height bound for the `F`-value
  at the `k`-th crossing (L2 of p2-rational-start). Note 132 (quoted) only separates small-height
  algebraic tuples from the crossing states; it gives no exact vanishing statement. This is the named
  sorry `the_rational_later_crossing_needs_a_height_bound`.

## 8. The precise obstruction

The exact rational test proves `Delta != 0` and its *sign*; it never proves `Delta = 0`. Off the
locus above the threshold that is the whole story (Theorem D). On the locus it reduces to `Phi = 0`,
i.e. `v* = v_par = sqrt(2K/S - |b|^2/S^2)` (program `the_on_locus_question_is_the_separation`): an
exact equality of the computable critical speed with the square root of a rational. That equality is
exactly the P2 separation (`c3-p2-s2-l1`, CORE-c3-p2: decidable iff a computable separation exists),
and it is not decided by rational arithmetic. So the lemma's honest shape is:

- the exact arithmetic is a **sound semi-decision of non-equality** (with the sign), complete off the
  locus above the threshold `S^2 > C_F b2 d q`;
- on the locus it is reduced to the bounded-quantity test `Phi = 0`, decidable on the `{d_4 != 0}`
  part (with threshold `S > C_5/|d_4|`) and open on `{d_4 = 0}` (needs `d_6`, obligation N2);
- equality is *never* certified by the rational arithmetic; the residual is the P2 separation itself,
  plus NF_1 and the later-crossing legs.

## 9. What the program checks

    uv run chemlean three_bodies/leaves/b4-a-admission-p2-diophantine-exact.chem.py
    -> not finished (29 theorems; resting 3 on sorry, 13 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/b4-a-admission-p2-diophantine-exact.chem.py
    -> the three sorries below

`--sorries` lists exactly three:

- `the_first_order_normal_form` (NF_1; the shared P2 sorry, pins `C_5`);
- `the_later_crossing_ivt_criterion` (LATER-real; H16, `H_ret`, NICE, SIGN);
- `the_rational_later_crossing_needs_a_height_bound` (LATER-rational, L2).

Checked with no sorry: the exact identity `Delta = (F - Phi)/(S(v+v*))`; the numerator identity; the
exact floor; the threshold algebra; the fast-escape and turn sign theorems; the off-locus-not-enough
example; the explicit constant `(2 sqrt2/3 * 48)^2 = (32 sqrt2)^2`; the `F = 0` iff `2 K S` square
identity; the rational-square test on a grid; the `12`/`16`/`36` cases; the two `F = 0` examples; the
circular bracket `1 - 3 cos^2 i`; the magic angle; the `9/16`, `-9/8`, `3/64` values; the
`Q(sqrt D)` arithmetic grid (zero, sign, inverse on non-square `D`); the eccentric `Q(sqrt 5)` `d_4`;
the on-locus sign reductions; the descent `d_4 S > C_5`; the on-locus separation identity; the IVT
scalar model. No float is used.

## 10. Status, and what is left

| Claim | Verdict |
| --- | --- |
| `Delta = (F - Phi)/(S(v+v*))` (corrects the loose `Delta = D - Phi`) | Proved (program). |
| `F = N/(b2 d q)`, `N` a whole number | Proved (program). |
| `N != 0` gives `|F| >= 1/(b2 d q)` | Proved (whole-number fact). |
| off the locus, `S^2 > C_F b2 d q` gives `Delta != 0`, `sign(Delta) = sign(N)` | Proved, on (J-W'). |
| off-locus alone is not enough (threshold needed) | Proved (example). |
| `|Phi| <= C_F/S^2`, `C_F = 32 sqrt(2) K a^2` explicit | Cited (J-W'), proved-conditional. |
| `F = 0` iff `S w = 2K`; for `w = u^2` iff `2 K S` a square | Proved (identity + (J-SF)). |
| the rational-square locus is decidable | Proved (valuation parity; grid). |
| on the locus, `x in Sigma` iff `Phi = 0` | Proved, on (J-ID). |
| `c_2 = d_4/(2K)`, circular bracket `1 - 3 cos^2 i` | Proved (program). |
| `c_2` not identically zero; vanishes at the magic angle `cos^2 i = 1/3` | Proved (program). |
| `d_4` and `{d_4 = 0}` decidable for rational inner data | Proved (program, `Q(sqrt D)`). |
| on the locus, `d_4 != 0` and `S > C_5/|d_4|` gives `Delta != 0` | Proved, on (J-NF). |
| `{d_4 = 0}` stratum: `d_6` and beyond | **Open** (N2). |
| later crossing, real start: `Delta = 0` attainable | Proved-conditional (H16, NICE, SIGN). |
| later crossing, rational start | **Open** (L2). |
| on-locus `Phi = 0`, i.e. `v* = v_par` | **Open** (P2 separation `c3-p2-s2-l1`). |
| NF_1 | Named sorry (normal form). |

**Strict closure is not reached.** Every arithmetic step is shown, but the exclusion rests on the
cited (J-W') and on NF_1 (a named sorry), and the later-crossing rational case on L2. So the parent
r24 is **reduced**: the exact test is a sound semi-decision of non-equality off the locus above the
threshold; the locus is reduced to the bounded-quantity test `Phi = 0` with the second-order
coefficient computed exactly and made decidable, its vanishing locus named, and the next stratum
`{d_4 = 0}` left to N2; the later crossing is reduced to the real (conditional) existence and the
rational height bound.

## 11. The three sorries of p2-rational-start, corrected

- **W** (`work_bound_on_the_critical_ascent`): discharged. Not re-proved here, but replaced by the
  cited Theorem 2(v) of r2-g5-p2-equality-as-exact-energy-integral, with the explicit constant
  `C_F = 32 sqrt(2) K a^2`; it enters as a `given`, and the constant's arithmetic is checked.
- **N2** (`second_order_correction_is_nonzero_when_F_is_zero`): corrected. The claim "nonzero for
  all inner data" is false; the coefficient is `c_2 = d_4/(2K)`, not identically zero, and vanishes
  exactly at the magic angle `cos^2 i = 1/3` for a circular inner orbit. This leaf also makes `d_4`
  decidable in `Q(sqrt D)`. What remains open is the next coefficient `d_6` on `{d_4 = 0}`.
- **LATER** (`a_later_crossing_can_satisfy_delta_zero`): corrected. For real starts a later crossing
  can satisfy `Delta = 0` (Theorem N of r2-g5-p2, conditional on H16, NICE, SIGN); for rational
  starts it stays open, needing the height bound L2.
