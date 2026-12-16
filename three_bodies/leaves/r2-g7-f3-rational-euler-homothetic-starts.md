# r2-g7-f3: rational E = 0 starts on an expanding Euler homothetic orbit

Serves g7-f3 (node F3). Kind: computation. Program:
`r2-g7-f3-rational-euler-homothetic-starts.totum.py` (16 theorems pass; two named
`sorry`s, listed in section 8). No float is used anywhere.

## Joins made by reading, and sources

- J1. A motion `x_i = S(t) a_i` solves Newton's equations iff `a` is a central
  configuration (CC) and `S'' = -kappa / S^2`. The scaling of the pull is shown
  in section 5; the program does not check it.
- J2. The true motion from the start is that one, for all `t >= 0`
  (Picard-Lindelof). Read from [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md),
  steps 1 and 4. Not re-derived beyond what is in section 5.
- J3. `S' > 0` for all `t >= 0`: hand argument in section 5. Not in the program
  (a `sorry`).
- J4. The elimination of `kappa` that turns "CC" into "`P(rho) = 0`" (section 2) is
  by hand. The program checks the cleared identity and the coefficients, not the equivalence.
- J5. An integer is a rational square iff it is an integer square (unique factorisation).
- J6. Equal-mass existence is read from [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) and
  [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md). It is re-checked here
  (section 4), including the constant. Both files were read in part: only the statements about the Euler family.
- Sources. Moulton (1910) for the quintic: quoted from memory, NOT read. The quintic below is
  derived here and does not rest on it. Nothing else is cited.

## 1. The statement, corrected

Take `G = 1`, rational masses `m_i > 0`. A **start** is `(X, V)` with `X_i, V_i` rational
in `R` (collinear), centre of mass at 0 (`sum m_i X_i = 0`, `sum m_i V_i = 0`), the three `X_i`
distinct. (A start with the centre elsewhere is a rational translation and boost of one of
these; E = 0 means the energy in the centre frame.)

A start is **homothetic expanding** if the true motion is `x_i(t) = S(t) a_i`, `S > 0`,
with `S'(0) > 0`, `v_i = lambda a_i` as in the task.

Two points in the task text need fixing.

1. **The constant.** The task writes `lambda^2 s^2 = 2 kappa_1 / s`. With `x = s a`, `v = lambda a`
   and `kappa_1 = kappa(a)` for the fixed normalised `a`, energy 0 gives
   `lambda^2 = 2 kappa_1 / s`. (The task's `lambda^2 s^2` is off by `s^2`.) In terms of
   the data `(X, V)` with `V = mu X`: `mu = lambda / s` and `mu^2 = 2 kappa(X) = 2 kappa_1 / s^3`.
2. **The squarefree test.** It is not needed to decide existence. Once a rational shape exists,
   the set of admissible `s` is always non-empty (section 3). It is a coset of the rational squares,
   and the only squarefree-type test is membership of a given `s` in it.

**Theorem.** Fix rational masses.

(a) *Shapes.* Number the bodies by the middle one `k`, ends `i, j`. Put the bodies at
`0, 1, 1 + rho` along a line (end `i`, middle `k`, end `j`; `rho > 0` the ratio of the gaps).
This is a CC iff `P_k(rho) = 0`, where, with `(M1, M2, M3) = (m_i, m_k, m_j)`,

    P(rho) = M1 rho^3 (rho^2 + 3 rho + 3) + M2 (rho + 1)^2 (rho^3 - 1) - M3 (3 rho^2 + 3 rho + 1)
           = (M1+M2) rho^5 + (3M1+2M2) rho^4 + (3M1+M2) rho^3
             - (M2+3M3) rho^2 - (2M2+3M3) rho - (M2+M3).

`P_k` has exactly one positive root `rho_k`, for each `k`.

(b) *Existence.* A homothetic expanding rational E = 0 start exists iff for some `k` the root
`rho_k` is rational. Then, with `a` = the centred points `(0, 1, 1+rho_k)` (order and labels by `k`,
`i`, `j`) and `kappa_1 = U(a) / I(a)` (rational, positive), the set of such starts for this `k` is

    X = s a,  V = lambda a,  s = 2 kappa_1 u^2,  lambda = 1 / u,   u in Q, u > 0,

and the same with `a` replaced by `-a` (the mirror image). In terms of `mu`: `mu = 1 / (2 kappa_1 u^3)`.

(c) *Equal masses.* `a = (-1, 0, 1)`, `kappa_1 = 5/4`; `s = (5/2) u^2`, `lambda = 1/u`.
With `u = 2/q`: `s = 10 / q^2`, `lambda = q/2`. The task's constant `10/q^2` is right.

(d) *Recognition and decision.* Given `(X, V)`, it is a homothetic expanding E = 0 start iff
`X` is a CC (exact rational pull test), `V = mu X` with `mu > 0`, and `E = 0` (exact rational
arithmetic). Existence for given masses is decided by three rational-root tests on integer quintics.

(e) *Clearance.* On such an orbit every `r_ij(t)` strictly increases, and
`r_ij(t) = r_ij(0) (1 + (3/2) mu t)^(2/3)`. So `r_ij(t) > d` for all `t >= 0` iff
`min_ij r_ij(0) > d`, and for the normalised shape `min r_ij(0) = s min(1, rho)`.

## 2. Proof of (a): the quintic

Place the bodies at `x = (0, 1, 1+rho)` in line order (the labels are `M1, M2, M3`). Let
`A_i = sum_j M_j sign(x_j - x_i) / (x_j - x_i)^2` be the pull along the line. Then

    A_1 = M2 + M3/(1+rho)^2,
    A_2 = -M1 + M3/rho^2,
    A_3 = -M1/(1+rho)^2 - M2/rho^2.

*CC means:* `A_i = kappa (c - x_i)` for all `i`, with `c` the centre of mass and `kappa` a number.

*Reduction.* If CC holds, subtract the equations: `A_1 - A_2 = kappa (x_2 - x_1) = kappa` and
`A_2 - A_3 = kappa (x_3 - x_2) = kappa rho`. Eliminating `kappa`:

    rho (A_1 - A_2) = A_2 - A_3.                                 (E)

*Conversely,* let `(E)` hold and define `kappa = A_1 - A_2`. Then `A_2 - A_3 = kappa rho` also, so
`D_i := A_i - kappa (c - x_i)` is the same number `D` for all `i` (differences vanish). Now
`sum M_i A_i = 0` (pairs cancel) and `sum M_i (c - x_i) = 0` (definition of `c`), so `M D = 0`,
`D = 0`. So CC holds. Hence CC iff `(E)`. (J4; this step is by hand.)

*Clearing.* Multiply `(E)` by `rho^2 (1+rho)^2`. The program shows, as an identity in `M1, M2, M3, rho`
(`the_cleared_elimination_is_the_moulton_quintic`):

    rho^2 (1+rho)^2 [ rho (A_1 - A_2) - (A_2 - A_3) ] = P(rho).

The expanded coefficients are `the_coefficients_of_the_quintic`. This is Moulton's quintic up
to labelling; it is derived here, not read.

*One positive root.* `P(rho) / rho^3 = c5 rho^2 + c4 rho + c3 - d2/rho - d1/rho^2 - d0/rho^3` with
all of `c5, c4, c3, d2, d1, d0 > 0`. For `t > rho > 0` the program shows
`f(t) - f(rho)` equals an explicit sum of positive terms (`p_over_r_cubed_goes_up_strictly`). So
`P / rho^3` is strictly increasing on `(0, infinity)`. It tends to `-infinity` at 0 and to
`+infinity`. Exactly one positive root. This is the Descartes count, shown directly.

*Gaps.* Different middle bodies give different orderings. Reversing the line swaps `i, j` and sends
`rho -> 1/rho`; it is the mirror image, and `rho` rational iff `1/rho` is. So there are at most
three shape classes. QED (a).

Remark. For a fixed rational `rho`, `P(rho) = 0` is linear in the masses. The rational mass
triples that have the shape `rho` are the positive points of a plane. Equal end masses `M1 = M3`
always give `rho = 1`: `P(1) = 0` (`symmetric_end_masses_always_give_rho_1`).

## 3. Proof of (b)

*Reading the data.* Let `(X, V)` be a rational start on a homothetic orbit, `X = s a`, `V = lambda a`
(`a` any CC shape, here the normalised one). The positions `X_i` are rational. So
the gap ratio `rho = (X_j - X_k) / (X_k - X_i)` is rational, and by (a) it is the root `rho_k`. So
a rational `rho_k` is necessary.

*Sufficient, and the whole set.* Suppose `rho_k` is rational. Then `a = centre(0, 1, 1+rho_k)` is
rational. `U(a) = sum M_i M_j / |a_i - a_j|` and `I(a) = sum M_i a_i^2` are rational and positive, so
`kappa_1 = U/I` is a positive rational. A start `(s a, lambda a)`, `s, lambda` rational, `s > 0`,
`lambda > 0`, has energy

    E = (1/2) lambda^2 I(a) - U(a) / s.

So `E = 0` iff `lambda^2 = 2 U / (s I) = 2 kappa_1 / s`. Given rational `s > 0`, a rational positive
`lambda` exists iff `2 kappa_1 / s` is a rational square, iff `2 kappa_1 s` is (multiply by `s^2`, a square).
Write `2 kappa_1 s = w^2`, `w` rational. Then `s = w^2 / (2 kappa_1)`. Put `u = w / (2 kappa_1)`:
`s = 2 kappa_1 u^2` and `lambda^2 = 1/u^2`, `lambda = 1/u`. Conversely each rational `u > 0`
gives such a pair. So the set is `{(2 kappa_1 u^2, 1/u)}`, and the set of `s` is `2 kappa_1 (Q*)^2`,
never empty. The mirror image `-a` gives the same orbit reflected. The start is the one in section 5
(it is on the homothetic orbit, by J1, J2) with `kappa(s a) = kappa_1 / s^3`.
Also `mu = lambda / s = 1 / (2 kappa_1 u^3)`. QED (b).

*Not on the orbit.* A start with `V = mu X` and `E = 0` but `X` not a CC is **not** homothetic:
by section 5, a homothetic orbit forces CC. That is why recognition (d) must test CC.

## 4. Proof of (c): equal masses, the constant recomputed

Masses 1, 1, 1; `a = (-1, 0, 1)`; centre 0.

- Pull on body 1 (at -1): `(0 - (-1)) / 1 + (1 - (-1)) / 2^3 = 1 + 1/4 = 5/4`. On body 2: `1 - 1 = 0`.
  On body 3: `-5/4`. So pull `= -kappa a_i` with `kappa = 5/4` (body 1: `-kappa (-1) = 5/4`). CC.
- `U(a) = 1/1 + 1/1 + 1/2 = 5/2`, `I(a) = 1 + 0 + 1 = 2`, `kappa_1 = U/I = 5/4`. They agree
  (`equal_masses_collinear_shape_is_a_central_configuration_with_kappa_5_over_4`).
- `lambda^2 = 2 kappa_1 / s = 5 / (2 s)`. With `s = 10/q^2`: `lambda^2 = 5 q^2 / 20 = q^2/4`. So
  `lambda = q/2`. Check by energy: `T = (1/2)(q/2)^2 (1 + 1) = q^2/4` and `U = (5/2)/s = (5/2)(q^2/10) = q^2/4`.
  So `E = 0` (`equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero`, with unknown `q`).
- The quintic for `(1,1,1)` is `2 rho^5 + 5 rho^4 + 4 rho^3 - 4 rho^2 - 5 rho - 2`; its only
  positive rational root is 1 (program).
- The set of `s` is `(5/2)(Q*)^2 = 10 (Q*)^2`. So **every** `s = 10/q^2` works, and no other `s`.
  `s = 1` does not (`5/2` is not a square). Program: `equal_masses_s_set_is_ten_times_the_squares`
  and `equal_masses_starts_are_recognised_for_many_q` (q = 1, 2, 3/2, 7/5, 10).

The constant in the task is therefore right: `s = 10/q^2`, `v = (q/2)(-1, 0, 1)`.

An unequal example, also from the program. Masses `(19, 19, 167)`: `P(2) = 19*8*13 + 19*9*7 - 167*19 = 1976 + 1197 - 3173 = 0`.
So `rho = 2`, the shape is `(0, 1, 3)` centred, with `kappa_1 = 533/36`. The start `u = 1` is
`x = (-676/9, -91/2, 247/18)`, `v = (-104/41, -63/41, 19/41)`, and the program confirms CC, `V = mu X` and
`E = 0` with exact rational arithmetic. A mass triple with no rational shape: `(1, 2, 3)`: no
ordering has a rational root, so no rational start exists
(`masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start`).

## 5. Why the homothetic orbit is the true motion, and why clearance holds

Let `a` be centred with distinct places. Put `x_i(t) = S(t) a_i`, `S > 0` smooth. Then
`|x_j - x_i| = S |a_j - a_i|`, and the pull on `i` is `S^(-2) sum_j M_j (a_j - a_i)/|a_j - a_i|^3`. The
acceleration is `S'' a_i`. So Newton's equations hold iff
`S'' a_i = S^(-2) pull_i(a)` for each `i`. Since `a_i != 0` for at least two `i`, `pull_i(a)` is a fixed
multiple `-kappa a_i` of `a_i` with one `kappa`, and `S'' = -kappa / S^2`. In particular
**a homothetic orbit forces `a` to be a CC.** (J1.) By the weighted sum `kappa = U/I > 0`
(`f3-exact-homothetic-clearance`, Step 0).

By Picard-Lindelof the solution from `(a s, lambda a)` is unique on the open set where all distances are positive; the
scaled curve is a solution that stays in it, so it is the true motion while `S` stays finite and positive (J2).
The initial data are `S(0) = s`, `S'(0) = lambda`, and energy 0 reads `lambda^2/2 = kappa_1/s` for the normalised `a`.

*Energy and sign.* `(S'^2/2 - kappa_1 / S)' = S'(S'' + kappa_1/S^2) = 0`, so
`S'^2 = 2 kappa_1 / S > 0`. So `S'` never vanishes; it starts positive and is continuous;
`S' > 0` for all `t >= 0`. (J3.) The `sorry` `radial_speed_stays_positive` stands for this one-line
argument; it needs no closed form. Hence `S(t) > s` for `t > 0`.

*Closed form.* `y = S^(3/2)` has `y' = (3/2) S^(1/2) S' = (3/2) sqrt(S S'^2) = (3/2) sqrt(2 kappa_1)`, a constant.
At `t = 0`, `sqrt(2 kappa_1) = lambda s^(1/2)`. So `S(t)^(3/2) = s^(3/2) (1 + (3/2) mu t)` with `mu = lambda/s`,
and `r_ij(t) = r_ij(0) (1 + (3/2) mu t)^(2/3)`. The program shows the radial identity `S'^2 S = s^3 mu^2`
(`the_radial_identity_on_the_closed_form`), the constant `2 kappa_1`.

*Clearance (e).* `r_ij(t) / r_ij(0) = S(t)/s > 1` for `t > 0`, so every distance rises, and
`min_{t >= 0} r_ij(t) = r_ij(0)`. So "no distance is ever `<= d`" holds iff `min_ij r_ij(0) > d`. For
the normalised shape the smallest distance is the smaller of the two gaps, `s min(1, rho)`, and
the third is `s (1 + rho)`. With `s = 2 kappa_1 u^2` the test is the rational inequality
`2 kappa_1 u^2 min(1, rho) > d`. It is exact, so this is a NOHIT certificate: for all `t >= 0` the three
distances exceed `d`, and also `r_ij -> infinity`. If the strict inequality fails, the start itself has a pair at
distance `<= d`, and there is no clearance. (Checked: shape `(1, 2)` has gaps 1, 2, 3 in
`clearance_distance_is_the_starting_distance_times_s_over_s0`.)

A caution. This is the **one** orbit through the start. It says nothing about nearby starts; see
[f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), which says
open-set certificates around it fail (conditional on U1, U2). The recogniser gives an exact verdict
at the point, which is what is needed.

## 6. (d): decision, in steps

Input: rational masses `m`, rational start `(X, V)`.

1. Check `sum m X = 0`, `sum m V = 0`, `X_i` distinct. (Else translate and boost by rational vectors,
   then continue: the test below is on the centred data.)
2. Compute `U = sum m_i m_j / |X_i - X_j|` (rational: collinear rational places give rational distances),
   `I = sum m_i X_i^2`, `kappa = U/I`.
3. CC test: `pull_i = sum_j m_j (X_j - X_i) / |X_j - X_i|^3 = -kappa X_i` for the three `i`
   (rational equalities). Fail: not homothetic.
4. `V = mu X` with `mu > 0` rational, and `T = (1/2) sum m V^2 = U`. Equivalent: `mu^2 = 2 kappa`, and
   `2 kappa` must then be a rational square (integer square root of numerator and denominator).
5. Accept. Then NOHIT for distance `d` is `min |X_i - X_j| > d`.

The program has `recognise`. Cases that must fail do fail: wrong speed, wrong sign, wrong scale.

Existence for given masses: for each `k`, clear denominators of the masses, take the integer
quintic, test the finitely many `p/q` (`p` divides the constant term, `q` the leading
coefficient). The root is unique and positive, so at most one hit per `k`. At most three tests. If one hits:
`kappa_1`, then the set `s = 2 kappa_1 u^2`. The test "is a given `s` in the set" is: reduce `2 kappa_1 s`
to lowest terms; both parts must be perfect squares. That is the only squarefree-type step.

## 7. What this does for the tree

- **Recognisable.** Rational starts on the Euler homothetic orbit are decided by exact rational
  arithmetic and three finite root tests. For `T`-soundness this is an exact verdict (`NOHIT`, plus the
  rate `r_ij ~ t^(2/3)`) at those points.
- **A thin family.** Zero angular momentum, three shapes per mass triple at most, a one-parameter
  rational family `u` each. Not a cover of the E = 0 branch.
- **Not open.** It does not give an interval certificate (see the caution above).
- **Lagrange.** The other central configurations of three bodies are the equilateral ones. By
  f3-no-rational-lagrange-cp a rational equilateral start never has E = 0. So among rational
  homothetic E = 0 starts only the collinear ones above occur. (That a three-body CC is collinear
  or equilateral is quoted, not read here.)

## 8. Sorries and status

`uv run totum three_bodies/leaves/r2-g7-f3-rational-euler-homothetic-starts.totum.py`: 16 theorems,
no failures, "not finished" on two `sorry`s (both in `the_homothetic_motion_sorries`).
`--sorries` lists:

1. `homothetic_motion_is_the_true_motion`: J1 and J2. Hand proof in section 5 (scaling) and in
   f3-exact-homothetic-clearance (Picard-Lindelof). Standard ODE.
2. `radial_speed_stays_positive`: J3. One line, in section 5.

Everything else is exact rational arithmetic or polynomial identities checked by the program,
except J4 (the elimination), J5 and J6 (reading).

**Status: proved, conditional on those two named hand steps** (J1/J2 and J3, each shown in this
file in words; the program has them as `sorry`). The statement is corrected in section 1:
the condition is `lambda^2 = 2 kappa_1 / s` and not `lambda^2 s^2 = ...`, and the squarefree
test is not needed for existence.

Full tests, ruff and `general_theorem.totum.py --sorries` were not run, as asked.
