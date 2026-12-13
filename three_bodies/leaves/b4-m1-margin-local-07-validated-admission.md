# Lemma b4-m1-margin-local-07: validated admission on the augmented field

Serves node m1-margin (residual **m1-margin-r30**), the L1/L2/L3 obligations of
`r2-g4-ledger`. Kind: computation. Round 4 (non-H strict-closure fleet).

Status: **proved-conditional.** Every local step is shown, by hand or in chemlean. The
remainder is four textbook facts, held as the named sorries of the program. No strict
recurrent invariant enclosure is asserted: the conclusion is a **sound finite-prefix
admission** map and its one-excursion estimates only.

Program: `b4-m1-margin-local-07-validated-admission.chem.py`. Runs: **21 theorems,
resting 15 on assumptions and 4 on the four named sorries**. `--sorries` lists exactly
those four.

## What this lemma does, and what it deliberately does not

It closes, with explicit constants, the parts of L1/L2/L3 that are genuinely
one-excursion:

1. the **wrapping rate of the routine's own augmented field**, which
   `r2-g4-ledger-L1-validated-return-enclosure.md` names as *not derived* (its
   "Caveat (added in review)", Theorem 3/4). Here the rho-coupling entries are given
   and bounded.
2. the **Lipschitz constants for admission**, including L2's crossing-time correction
   `r = w + F (|rho(c)| + w)/tau`.
3. a **finite exact chain** that verifies `P1.LAUNCH` on an exact rational start, in the
   soundness direction (L3).
4. a **machine-checked validated enclosure** (`reaches`) of the augmented field for a
   concrete rational start, sound for *every* motion of the start box.

It does **not** assert an invariant set carried from trip to trip (that is node K /
`r2-g4-ledger-K5`), and it does **not** decide any rational start's fate. It stops at a
finite horizon, as the fleet strategy requires.

## Sources, and whether they were read

- `r2-g4-ledger-L1-validated-return-enclosure.md`, `.chem.py`: **read in full.** Its
  routine V, its Theorems 1-4, and its joins list are the base. This leaf reuses its
  parts A/B and corrects the wrapping-rate caveat.
- `r2-g4-ledger-L2-launch-admission-from-enclosure.md`: **read in full.** Its Theorem 2
  (point case), the corrected radius `r = w + F (|rho(c)| + w)/tau`, and its H-A join
  are the base. This leaf replaces its undefined `A_u` with the map `A(x)` below.
- `r2-g4-ledger-L3-p1-launch-finite-chain.md`, `.chem.py`: **read in full.** Its chain
  induction Q(i) and its `repeats` bookkeeping are the base.
- `s2-exit-margin-lipschitz.md`: **read** by L2, not here. Its box lemma (`mu(z*) >=
  mu(c) - L_j |z* - c|`, its mean-value step a sorry there) is imported as a
  hypothesis, used only through the identity `the_admission_follows_from_the_inflated_loss`.
- `CONTINUE.md`, `LEAF_B.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md`
  (rows r1-r53), `CORE-c1-drift.md`, `CORE-c2-m1.md`: **read** for the residual and the
  core context.
- **Not read:** Lohner, Moore, Tucker, Makino and Berz; GMPS; any validated-integration
  paper. They are named only as where the textbook facts live. Nothing rests on an unread
  source except the four sorries, which say so.
- **chemlean `docs/specs/language.md`, `orbits.md`, `every-case.md`, `growth.md`:**
  read, to use `reaches`, `repeats` and `gronwall` correctly.
- Float runs: none. No number here is a float result. The one machine-checked enclosure
  is exact rational, checked by chemlean's certificate checker, not a simulation.

## Setup

Bodies `i = 1,2,3`, masses `m_i > 0`, `G = 1`, positions in `R^D`, `D = 2` or `3`,
`M = m_1+m_2+m_3`. The augmented state is `y = (x, v, rho)` with one `rho_ij` for each
pair, meant to be `1/|x_i - x_j|`. The **augmented field** `F` is

    x_i' = v_i,   v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i),   rho_ij' = -rho_ij^3 (w_ij . z_ij),

with `w_ij = x_i - x_j`, `z_ij = v_i - v_j`. It is polynomial of degree 4, with no
division and no singularity. The **constraint** is `c = rho_ij^2 |w_ij|^2 - 1`.

**Part 1 (program `the_inverse_gap_constraint_is_invariant_in_space`).** `c' =
-2 rho_ij^2 (w_ij.z_ij) c`. So `c = 0` at one time gives `c = 0` for all time, and on
`c = 0` a gap `|w_ij|^2 = 1/rho_ij^2 > 0` never vanishes. A lift on the constraint
projects to a collision-free three-body solution.

## Part 2. The wrapping rate of the augmented field, derived

L1 proved the Lipschitz norm `L_alg = sqrt(2 (1 + 3 sqrt D)(M - m_min)/d^3)` for the
**original** acceleration field, and then wrote (its caveat) that the routine's own
interval Jacobian has extra entries, `d rho_ij'/d w = rho_ij^3 z_ij`, "of size
`|v_rel|/d^3`", so the routine's wrapping rate was **not** derived. Here it is.

Let `B` be a box with every gap in `[d, Delta]` (so `rho_ij <= 1/d`) and every relative
speed `|z_ij| <= V`. The interval Jacobian `J_F` of `F` on `B` has these blocks, each
bounded below (program, Part 2):

| entry | value | bound | theorem |
|---|---|---|---|
| `d v_i'/d x_j` (`j != i`) | `m_j rho_ij^3 I` | `m_j / d^3` | `the_velocity_block_mass_entry_is_bounded` |
| `d v_i'/d rho_ij` | `3 m_j rho_ij^2 (x_j - x_i)` | `3 m_j Delta / d^2` | `the_velocity_to_rho_entry_is_bounded` |
| `d rho_ij'/d v_i` | `-rho_ij^3 z_ij` | `V / d^3` | `the_rho_to_velocity_entry_is_bounded` |
| `d rho_ij'/d x_i` | `-rho_ij^3 z_ij` | `V / d^3` | `the_rho_to_position_entry_is_bounded` |
| `d rho_ij'/d rho_ij` | `-3 rho_ij^2 (w_ij . z_ij)` | `3 Delta V / d^2` | `the_rho_diagonal_entry_is_bounded` |

Each row bound is division-free in the program: `(m rho^3)^2 d^6 <= m^2` from `rho d<=1`;
the rho-coupling and diagonal bounds use `(w.z)^2 <= |w|^2 |z|^2` (Cauchy-Schwarz, proved
by completing the square in `cauchy_schwarz`) and `rho^4 d^4 <= 1`. Every entry is a
single polynomial, so these are real proofs for `D = 3` (`D = 2` is `e_3 = z_3 = 0`).

**The row sums.** Summing the entries over the row of `v_i'` (diameter of the box
`Delta`, so `|x_j - x_i| <= Delta`):

    Lambda_v = (M - m_i)(1/d^3 + 3 Delta/d^2),

with the `1/d^3` from the mass block (its operator norm, unit `I` per entry) and the
`3 Delta/d^2` from the rho coupling. The row of `rho_ij'` has two positions (`x_i, x_j`)
and two velocities (`v_i, v_j`) of norm `V/d^3`, plus the diagonal `3 Delta V/d^2`:

    Lambda_rho = (2 V + 2 Delta)/d^3 + 3 Delta V/d^2.

The max-norm row sum, i.e. the **wrapping rate of the augmented field**, is

    Lambda_F = max over rows of the row sum,   L_F = sqrt(Lambda_F),

a bound with `L_v, L_rho` and the masses. (Program: the summands; the summation and the
max are a hand step, `the_augmented_interval_jacobian_row_is_bounded`, because a max over
rows is not one polynomial.) With `G` general, `L_F` scales by `sqrt(G)`. This resolves
L1's caveat: the routine's own growth is `e^{L_F s}`, not `e^{L_alg s}`, and `L_F` is
`O((V + Delta)/d^2 + 1/d^3)`, larger than `L_alg` when a speed or diameter bound is large.

## Part 3. The Gronwall input

Two solutions `y, y'` of the augmented field on the same window differ by `delta = y - y'`
with `delta' = J_F(t) delta`. With `g = |delta|_L^2` (the weighted norm of L1) and
`|J_F| <= L_F` on the window, `g' <= 2 L_F g`. The wrapping recursion of the routine adds
a Taylor inflow `C h^p` per step, so on the window `g' <= 2 L_F g + c` with `c = C h^p`
per unit time. The **input** of Gronwall's inequality is exactly `g' <= K g + c` with `K, c`
fixed; the inequality itself is the rule `gronwall` and is machine-checked
(`the_wrapping_recursion_obeys_gronwall`):

    g' = K g + c, g < g_0 at the start  =>  g < g_0 E + W,
    E' = K E (E = 1), W' = c E (W = 0), so E = e^{K t}, W = (c/K)(e^{K t}-1).

This is the drift step that turns the routine's error into a proof about the true orbit.
The scalar Gronwall is proved inside chemlean; the reduction `g' <= 2 L_F g + c` from the
Jacobian bound is the hand step `|J_F| <= L_F` of Part 2.

## Part 4. The a priori inclusion and the gap test

The Picard step and the Taylor step need two algebraic inputs, both proved:

- **Gap test (program `a_positive_lower_end_gives_a_square_lower_bound`,
  `a_negative_upper_end_gives_a_square_lower_bound`,
  `the_box_gap_test_implies_the_true_gap_above_d`).** For each pair and coordinate, let
  `delta_a` be the interval of `w_a` over the box `B` and `g_a` the distance from `0` to
  it. Then `Gsq = g_1^2 + ... + g_D^2` is rational, and `Gsq >= d^2` on the box forces
  `|w|^2 >= d^2` for **every** state of the box, hence for every true orbit in it. The test
  is on the whole box, which is why the mean-value/Lipschitz estimate may be applied on the
  convex box even though `{gaps >= d}` is not convex (L1, "Problems", item 5).
- **A priori inclusion (input of Picard).** `Z + [0,h] F(B) subset B` with `B` a closed
  convex box inside `{gaps >= d}`. The program does not re-check the search for `B`
  (widening `Z + [0,h]F(Z)` by `(1+eta)`); it is the routine of L1 step 2, terminating by
  the halving cap `hmin` (L1 Theorem 1, re-stated below).

## Part 5. The crossing-time correction and the admission loss

This is L2's corrected point case. Let `c` be an exact rational centre, `w >= 0` an
enclosure radius, `tau > 0` the transversality floor (`Y.V/|Y| >= tau` on the ball), and
`F >= 0` a speed bound. Put `r = w + F (|rho(c)| + w)/tau`.

- **Bracket (program `the_section_function_brackets_the_root`).** `L_rho = 1`, because
  `| |Y| - |Y'| | <= |z - z'|`. Then `|rho(z')| <= |rho(c)| + w = tau theta` with
  `theta = (|rho(c)| + w)/tau`, and on the window `rho` has slope `>= tau`, so
  `rho(t'+theta) >= 0` and `rho(t'-theta) <= 0`: the window brackets a zero. The *existence*
  of the zero is interval Newton / the intermediate value theorem (a named sorry).
- **Radius (program `the_crossing_radius_is_w_plus_flown`).** `|z* - c| <= w + F|t* - t'|
  <= w + F (|rho(c)| + w)/tau = r`. The additive term `F|rho(c)|/tau` is exactly the
  crossing-time correction: when the enclosure is of the state at a nearby time `t'`, the
  radius grows by the distance flown, and transversality bounds the flight time by
  `|rho(c)|+w`/`tau`. For a box that straddles the section, `0 in rho(B)`, this is the form
  needed. It reduces to `L_j w` (L2 Theorem 1) only when `c` is on the section.
- **Admission (program `the_admission_follows_from_the_inflated_loss`).** With
  `mu` the margin vector and `L_j` its Lipschitz constant on the ball
  `B(c,r)` (from `s2-exit-margin-lipschitz`, a hypothesis),
  `mu(z*) >= mu(c) - L_j |z* - c| >= mu(c) - L_j r`. So `mu(c) - L_j r >= u' > 0` and
  `rho(z*) = 0` put `z*` in the admitted set. The explicit loss carries the crossing-time
  term. The constant is `L_j (w (1 + F/tau) + F |rho(c)|/tau)`, and its cost over the
  tube case is the factor `(1 + F/tau)` on `w` plus the additive `F |rho(c)|/tau`.

**Outward rounding.** Every rational interval operation (`+`, `-`, `*`, and the gap test's
distance-to-zero) returns an interval that contains the real result. This is the
*definition* of the arithmetic, not a theorem here, so no sorry and no join: the program's
claims are ordinary rational inequalities, and the routine's enclosure is sound by this
definition. There is no transcendental and no irrational in the routine except the three
named sorries' constants.

## Part 6. The finite exact chain for P1.LAUNCH

Fix an exact rational `x` with `E < 0`, on the section `Sigma = {R = S}` going outward.
Let `A(x)` be the **actual first-admission map**:

    A(x) = z(t_A),  t_A = inf{ t > 0 : rho(z(t)) = 0, d rho/dt >= tau, mu(z(t)) >= u' },

the first later time at which the true orbit both crosses `Sigma` outward (transversally,
with margin at least `tau`) and is admitted (`mu >= u'`); `A(x)` is undefined if there is
none. This is the map L2's H-A join left undefined: L2 defined the *set* `A_u`; here `A`
is the map that lands in it.

A **witness** `W` is a number `k >= 1`, times `0 = t_0 < t_1 < ... < t_k` given as
validated intervals, and boxes `B_0 = {x}, ..., B_k`, with `sup T_{i-1} < inf T_i`. The
chain is verified by the routine V of L1 (through step 5) plus the admission test of
Part 5 at each step. The bookkeeping is program
`a_chain_of_many_launches_takes_at_least_n_tau0`: if each excursion lasts at least
`tau0 > 0`, the `k`-th launch is no earlier than `k tau0`, so the witness is finite and the
count is the number of outward crossings on `[0,t_k]`.

**Claim (P1.LAUNCH, soundness direction).** If the routine accepts the witness `W` for
`x` (L1 success on each step and the admission test at each `B_i`), then for every `i` up
to `k`: `X` on `[0,t_i]` lies in the union of the tubes of steps `1..i`; `X(t_i) in B_i`;
`B_i` is admitted; and the outward crossings of `X` on `[0,t_i]` are exactly `t_1..t_i`.
Proof by induction on `i`, as in L3 section 3. The only input is `B_0 = {x}` exact; there
is no existence statement about the orbit beyond what the check certifies. This is a
**soundness** statement: accept implies the claim. It does not claim a chain exists for
every `x` (that is T3), and it does not claim `B_k` is the *last* outward crossing.

## Part 7. A machine-checked validated enclosure

Program `the_circular_pair_returns_to_the_section_without_collision` runs `reaches` on the
augmented field of two equal unit bodies in the plane, started at the exact rational
circular pair (`x_0 - x_1 = 2`, relative speed `1`, so `rho = 1/2 = 1/|x_0 - x_1|`, on
the constraint). `reaches` follows **every** motion of the start box, keeping a bound on
each rounding, and its result is checked by chemlean's certificate checker, so it is a
validated enclosure, not a simulation:

> Every motion of the box that starts on the constraint reaches `x_0 - x_1 = 0` within
> time 4, and does not stop before then.

By Part 1, `c = 0` throughout, so `rho = 1/|w|` and no gap vanishes; the true three-body
orbit is enclosed on the whole finite window with no collision. This is an *instance* of
the routine's soundness: chemlean's `reaches` is itself a validated return enclosure
(Taylor models + Lohner turning + outward rounding), and Part 2 supplies the wrapping rate
that governs its step size. The `reaches` rule is machine-checked and adds no sorry.

## What is shown, and what is not

**Shown.** Part 1 (constraint invariance); Part 2 (all five entry bounds, machine-checked);
Part 3 (the Gronwall input, machine-checked); Part 4 (gap test and inclusion inputs);
Part 5 (bracket, radius, admission loss, exact inflation factor); Part 6 (chain
bookkeeping, machine-checked); Part 7 (a validated enclosure, machine-checked).

**Hand steps (no program checks them, listed so nothing is hidden).** The summation and the
max in `Lambda_F` of Part 2; `L_rho = 1`; the reduction `g' <= 2 L_F g + c` of Part 3; the
definition of `A(x)`; the chain induction Q(i) of Part 6; `E_hi` for a rational energy
bound in `j_0` (L2 section 2).

**The four named sorries (textbook; not read here).** `picard_a_priori_enclosure_gives_existence_and_inclusion`
(inputs: Part 4 inclusion and convexity); `lagrange_remainder_encloses_the_taylor_step`
(inputs: Part 2 box bounds and convexity); `interval_newton_locates_the_crossing_time`
(inputs: Part 5 bracket and derivative bound); `validated_enclosure_convergence`
(completeness for one window: the constants `C, eps` of L1 Theorem 4, with `L_F` from
Part 2 in place of `L_alg`).

**Not shown.** An invariant set carried trip to trip (no strict recurrent invariant
enclosure is asserted); completeness of the chain (T3); that `B_k` is the last outward
crossing (node Z/K); the first-return property of `A` beyond one step; any decision of a
rational start's fate; and no rational start is put in M1. The four sorries are exactly the
L1/L2/L3 textbook reduction; nothing in S2, M1 or P1 is supplied beyond sound finite-prefix
admission.

## Verdict

**Proved-conditional.** The local mechanics of the validated return enclosure and of launch
admission are complete and explicit: the wrapping rate of the *augmented* field (L1's
caveat, now derived), the admission Lipschitz constant with the crossing-time correction
(L2's corrected point case), the finite exact chain (L3), and a machine-checked enclosure
instance. The remainder is four named textbook sorries. This is a **strictly finite-prefix**
result: it supplies sound inputs to the all-time strategies without presenting local error
control as an M1 proof.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-local-07-validated-admission.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-local-07-validated-admission.chem.py
```

The first: `not finished (21 theorems; resting 4 on sorry, 15 on assumptions)`. The second
lists exactly the four sorries above. Every other claim is proved by chemlean; the machine
checker verifies the `reaches` certificate and the `gronwall`/`repeats` proofs.
