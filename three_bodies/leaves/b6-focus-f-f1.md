# b6-focus-f-f1: exact energy sign and certified finite tracking (canonical judgement)

Child **F1** of parent **F** of [LEAF_B.md](../../LEAF_B.md): *decide the exact energy
sign and perform certified finite tracking for each exact start*. Canonical judgement
over three independent attempts:

- [a1](b6-focus-f-f1-a1.md) and [a1.chem.py](b6-focus-f-f1-a1.chem.py) — proved-conditional;
- [a2](b6-focus-f-f1-a2.md) and [a2.chem.py](b6-focus-f-f1-a2.chem.py) — proved-conditional;
- [a3](b6-focus-f-f1-a3.md) and [a3.chem.py](b6-focus-f-f1-a3.chem.py) — claims `proved`,
  `strict_closed = true`.

**Status: proved-conditional. `strict_closed = false`.** The exact-sign half (S) is
proved and machine-checked. The Kepler joins and the enclosure interface are closed as
exact algebra. The tracking half (T) is sound per certificate and instantiated on the
figure-eight start, but its *totality* for every exact start is not proved: it is K4 of
[the validated-flow leaf](b4-x-integration-validated-flow.md), which a3 reproves by hand
with real analysis that chemlean cannot check, and which in any case is effective only
from a rational gap floor `d` that is not produced from the exact start. The exact
blockers are named in section 6. No statement is weakened, no bound widened, no case
dropped, and no axiom added.

This file writes one canonical verdict. It does not edit or replace the three attempts,
whose programs are the machine-checked evidence cited below.

## 1. The child, and the one scope correction

A **start** is `(m_1,m_2,m_3,G,x_1,x_2,x_3,v_1,v_2,v_3)` with rational entries, `m_i > 0`,
`G > 0`, and `x_i != x_j` for `i != j`. Write `q_ij = |x_i - x_j|^2 in Q_{>0}`,
`r_ij = sqrt(q_ij)`, and let `T` be the centre-frame kinetic energy. The total energy is

    E = T - G sum_{i<j} m_i m_j / r_ij
      = T - c_1 sqrt(z_1) - c_2 sqrt(z_2) - c_3 sqrt(z_3),
      c_i = G m_i m_j / q_ij > 0 in Q,  z_i = q_ij > 0 in Q,  T in Q.

F1 has two halves: (S) decide the exact sign of `E` and of every certificate scalar,
including exact zero; (T) perform certified finite tracking of the flow from the start so
later checks rest on a certified enclosure, not a simulation.

**Scope correction (not a weakening).** The literal "every exact start, every finite
horizon" is false. The collapsing Euler homothetic start (masses `1,1,1`; places
`-10,0,10`; speeds `1/2,0,-1/2`; `E = 0`) hits at `t = 40/3`
([b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md),
section 4). Past a hit there is no motion to track; the correct output is a hit witness,
which is **F2's** job. F1 is therefore the statement: *for every exact start, and every
finite horizon on which the motion is defined and collision-free, tracking.* This is the
repository's own hit convention, not a dropped case. All three attempts agree on it.

## 2. (S): the exact energy sign — proved, machine-checked

Take a2's route as canonical; it is the most direct of the three and a1/a3 are consistent
with it.

**Lemma T (one tower level).** With `s = sqrt(z)`, `z > 0`, `N = x^2 - y^2 z`:

    sg x | sg y | sg(x + y s)
    any  |   0  | sg x
      0  |  any | sg y
      +  |   +  | +
      -  |   -  | -
      +  |   -  | sg N
      -  |   +  | -sg N

*Proof.* `s > 0`, so `y s` has the sign of `y`; the first four rows follow. Row `(+,-)`:
`x > 0 > y`, so `x + y s > 0` iff `x > |y| s` iff `x^2 > y^2 z` iff `N > 0` (both sides
are nonnegative); likewise `= 0`, `< 0`. Row `(-,+)` is the mirror. The recursive call
drops the level by one, so it terminates. QED

**The F1 decision.** Put `X_1 = T - c_1 s_1`, `X_2 = X_1 - c_2 s_2`, `E = X_2 - c_3 s_3`,
and the norms `N_1 = T^2 - c_1^2 z_1`, `N_2 = X_1^2 - c_2^2 z_2`, `N_3 = X_2^2 - c_3^2 z_3`.
Each level is row `(+,-)` with `x > 0`, `y = -c_i < 0`, so its sign is `sg N_i`. The eight
branches `T = 0`; `T > 0, N_1 = 0`; `T > 0, N_1 < 0`; `T > 0, N_1 > 0, N_2 = 0`;
`T > 0, N_1 > 0, N_2 < 0`; `T > 0, N_1 > 0, N_2 > 0, N_3 = 0`; `... N_3 < 0`; `... N_3 > 0`
give `E < 0`, `< 0`, `< 0`, `< 0`, `< 0`, `= 0`, `< 0`, `> 0`. They are exhaustive by
trichotomy at each level. This is a finite chain of at most three applications of Lemma T,
not an induction schema, and no intermediate sign is assumed.

a2's program machine-checks the ten rows over arbitrary reals, the product and norm value
rules, the six two-radical leaves, the full eight-branch tree, and (as a check, not the
proof) agreement with an independent square-free bracket oracle on an exhaustive grid, on
dependent radicals (`sqrt 2`, `sqrt 8`, exact zero), and on the exact figure-eight start.
a3's program independently checks the same sign route (`the_tower_energy_sign_is_right_on_
an_exhaustive_grid`, `the_tower_is_order_independent_and_catches_a_dependent_zero`,
`the_energy_route_catches_an_exact_zero_three_body_start`). a1's hand Lemma T is the same
rule; note a2's sharp point that a1's *machine-checked* depth-two/three chains assume
positive bottom coefficients and so exhibit only the all-positive pattern, not the F1
energy, whose three radical terms enter with a minus. The canonical evidence is a2's tree.

**Certificate scalars.** In one tower that adjoins the three start roots first, `E`,
`E_in`, the margin `u = E_in - E`, `eps`, `e^2` and `a` are at depth at most 3; `e = sqrt(e^2)`
adds one level, and periapsis and apoapsis are at depth at most 4. Every comparison is one
tower sign, so its sign and exact zero are decided. No independence theorem, no quantifier
elimination, and no induction beyond depth 4 is used. All three attempts machine-check this.

## 3. The Kepler joins — closed as exact algebra

Let `q`, `u` be the inner pair's relative place and velocity, `r = |q|`, `uu = |u|^2`,
`qu = q.u`, `h^2 = |q times u|^2`, `K = G(m_i + m_j) > 0`; all rational at a start.

- **Lagrange identity.** `uu q = h^2 + qu^2`, and `h^2 >= 0` (a1/a2/a3 programs).
- **`eps` radical-free.** `eps = uu/2 - K/r`, so `eps >= 0` iff `uu r >= 2K` iff
  `uu^2 q >= 4K^2`: multiply by `2r > 0`, then square a nonnegative comparison
  (`the_eps_sign_is_a_radical_free_rational_comparison`). Both directions exact.
- **`e^2 >= 0` derived, not assumed.** `1 + 2 eps h^2/K^2 = (1 - h^2/(rK))^2 + qu^2 h^2/(rK)^2`
  by the Lagrange identity, a sum of squares; so `e = sqrt(e^2)` is real and the fourth
  tower level is legal (`the_eccentricity_squared_is_a_sum_of_squares`).
- **Apsides.** For `eps < 0`, `a = -K/(2 eps)`, `peri = a(1-e)`, `apo = a(1+e)` satisfy
  `2 eps rho^2 + 2K rho - h^2 = 0` at `rho = peri, apo`, with `peri + apo = 2a` and
  `peri apo = -h^2/(2 eps) = a^2(1-e^2)` (machine-checked over arbitrary reals).

This is the osculating-pair algebra. That the *actual* perturbed three-body pair reaches
these radii is not claimed and is not used. The critical speed `v*` is not on this route;
its equality is the excluded transcendental boundary image. The joins are closed: exact
algebra, no read step.

## 4. The enclosure interface — closed

An enclosure is a rational interval `[low, high]` containing a real `value`.

- `low > 0` implies `value > 0`; `high < 0` implies `value < 0`.
- If `low < 0 < high` the box holds both a negative and a positive number, so it never
  decides `value = 0` or `value != 0`: a positive-width box at a boundary is not an
  equality test.
- A point box `low = high` containing `value` decides `value = low`.

Hence the interface on the tower route: use an enclosure only for a strict sign with a
margin; decide equality and the exact start sign in the tower. For the energy this is
enough, because `E` is an exact integral of the flow: while no two bodies meet,
`dE/dt = 0` (`for_ever_after.the_energy_stays_the_same`, a checked repository theorem with
no `sorry`; also a3's `the_energy_of_the_three_bodies_is_kept`). The sign at any later
collision-free section point is the sign at the start, already decided by section 2. The
enclosure locates the *state* (F2/F3 work), not the sign. All three attempts machine-check
the four scalar interface facts.

## 5. (T) tracking: sound per certificate, one checked instance

**The rule.** Chemlean's `reaches` rule writes a tube-and-error certificate; the independent
checker `chemlean/certificates.py` accepts only if no motion from the start box leaves a
tube and the goal holds at the end. An accepted certificate is a proof about every motion in
the box, including a point box at one exact start (`docs/specs/orbits.md`,
`docs/specs/certificates.md`, read). Its soundness is part of the prover's certificate
machinery, not an added axiom.

**The instance.** a1 and a2 each machine-check the exact figure-eight start (masses `1,1,1`,
the decimals of `examples/follow_an_orbit.chem.py` read as exact fractions) tracked to
`t = 1/2` by `reaches` with a clock (`the_figure_eight_start_is_tracked_to_one_half`).
a1 re-read the written certificate with the independent checker, which printed the exact
start and `at some later moment: t - 1/2 == 0`. This is genuine certified tracking of one
start, not a simulation.

**What is not proved: existence for every start.** Its soundness is settled; its *totality*
is K4 of [b4-x-integration-validated-flow](b4-x-integration-validated-flow.md): on a finite
horizon with the orbit in a compact collision-free set of gap floor `d > 0`, for every
`eps > 0` there are rational parameters and a chain the checker accepts with final width
below `eps`. The b4 leaf records this as proved-conditional on textbook inputs J1-J4
(`the_field_is_real_analytic_off_collisions`,
`picard_inclusion_gives_existence_and_containment`,
`interval_extension_encloses_the_range`, `lohner_preconditioned_step_shrinks_the_enclosure`)
and a5's continuation. Chemlean has no real analysis, so K4's existence half is not a
chemlean theorem.

## 6. Judging a3, and the exact blockers

a3 claims `strict_closed = true` by proving the analytic inputs by hand: Banach fixed point,
Picard-Lindelöf (Lemma 7), a `C^2` bound, Taylor with integral remainder, the Euler error
recurrence `B(h) = (Fmax/2) h ((1+hL)^M - 1)`, and a first-exit bootstrap (Theorem 9). This
is the strongest *route* on offer and is mathematically the right idea: exact Euler points
plus an a priori error bound converging as `h -> 0`, entirely in the depth-at-most-4 tower.
But it does not close the child, for five reasons.

1. **It is not a chemlean proof.** The tracking theorem is not in a3's program; only the
   trivial linear recurrence and a linear-flow arithmetic check are machine-checked. The
   proof is hand analysis resting on the completeness of `C([0,h])`, the Banach fixed point
   theorem, and — quoted, not proved — the fundamental theorem of calculus and integration
   by parts. The repository rule is that proofs stay in Python with chemlean's prover, and
   that a new rule of proof belongs in chemlean with its `certificates.py` part, tests and
   an ADR. a3's Euler-enclosure rule is exactly such a new rule; a3 itself says it "would
   be a separate pull request". So the tracking half is a hand join (a proposed proof to
   audit), not a checked theorem. This is the same reason a1 and a2 stop at
   proved-conditional.
2. **It needs the gap floor `d` as input.** Theorem 9 is "effective from
   `(m_i, G, x_i, v_i, T, d, epsilon)`". The child says *for each exact start*, and the
   exact start does not contain `d`. Producing a rational `d` from the rational data, or
   deciding that a requested horizon is collision-free, is the first-hit/clearance problem
   T2/T3 (and F2/F3), which a3 explicitly leaves open. Without it the procedure is not a
   function of the exact start alone.
3. **It assumes the motion exists to `T`.** Theorem 9 is conditional on "the motion on
   `[0,T]` has all gaps at least `d`", i.e. on existence and positivity of the gap, supplied
   by `fact_a_motion_exists` and the continuation `fact_the_motion_goes_on`, themselves
   hand joins. a3 says "no certificate below depends on it", but the theorem's hypothesis
   does.
4. **A constant is wrong.** In section 4.2, `A = G sum_{i<j} m_i m_j / d^2` does not bound
   every body's acceleration. The acceleration of body `i` is at most `G(M-m_i)/d^2`, while
   `A` only dominates `G m_i(M-m_i)/d^2`; for `m_i < 1` (e.g. masses `1/10, 1, 1`) the
   claimed bound fails. It is repairable by taking `A = G M / d^2`. A wrong constant in a
   hand proof is a real defect, even though the repair is routine and does not weaken F1.
   Theorem 9 also claims the certificate proves gaps `>= d/2` "on `[0,T]`", but the Euler
   points exist only at grid times, so the check establishes the gap at grid times only.
5. **The literal statement is false.** As in section 1, "every horizon" fails past a hit;
   a3's own scope note says so. So even a successful hand proof of the collision-free
   branch is a corrected statement, not the literal child.

**Exact blockers, for the parent.**

- **K4 existence for every exact start and collision-free horizon**, checked in chemlean,
  or a hand proof audited and accepted under the repository's hand-join rules. This is the
  analytic core (ODE existence, Taylor with remainder, interval range containment, a width
  recursion). Either route is a separate PR: a validated-flow/tube rule with its
  `certificates.py` part, tests and ADR, or an independent second-agent sound check of the
  hand proof once the constant is fixed and the grid-time gap claim corrected.
- **From exact data to a gap floor `d`**: computing a rational clearance lower bound or
  deciding the collision-free horizon. This is T2/T3 (F2/F3), not F1, but it is required to
  make "for each exact start" effective.
- **Motion continuation to the horizon** (`fact_the_motion_goes_on`), a hand join.

**What is closed and may be used by the parent.** (S) the exact energy sign and exact zero,
machine-checked (sections 2); the certificate-scalar tower of depth at most 4; the Kepler
joins as exact algebra (section 3); the enclosure interface (section 4); and the soundness
of every `reaches` certificate, with one fully checked instance (section 5).

## 7. Checks run

All three programs pass ruff and format:

```sh
uv run ruff check       three_bodies/leaves/b6-focus-f-f1-a{1,2,3}.chem.py  # All checks passed!
uv run ruff format --check three_bodies/leaves/b6-focus-f-f1-a{1,2,3}.chem.py  # 3 files already formatted
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f1-a3.chem.py
#   energy tower vs oracle: -1 -1
#   ok (17 theorems; resting 9 on assumptions)   -- no `to show:` line, no sorry
```

a1 and a2 were also rerun and pass: a1 prints `ok (25 theorems; resting 21 on assumptions)`
with `exact figure-eight energy sign: -1`; a2 prints `ok (33 theorems; resting 29 on
assumptions)` with the F1 energy-tree line. Neither lists a `to show:` entry, so neither has
a `sorry`. The `reaches` instances make the a1 and a2 runs slow (minutes under this session's
load); they completed with exit code 0.

No `sorry`, no float, no `Decimal` appears in any claim of any attempt. This canonical file
writes no program: the machine-checked evidence for (S), the Kepler joins, the enclosure
interface and the tracking instance is in the three attempt programs. **This file is not the
independent second-agent sound check the repository's closure rule requires.**

## 8. Sources

Read: the three attempts and their programs; `LEAF_B.md` (F1 wording); `CONTINUE.md`;
`B-NONH-AUDIT.md` (F section); the b4 files named above,
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md),
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md),
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md),
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md),
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md),
[b4-x-integration-f3-node](b4-x-integration-f3-node.md); `a4-sign-tower`; and chemlean's
`docs/specs/language.md`, `cases.md`, `every-case.md`, `orbits.md`, `certificates.md`.

Quoted, **not** read: Picard-Lindelof (Coddington-Levinson, Hartman); Banach fixed point;
Moore, Neumaier, Lohner, Makino-Berz, Tucker; Tarski, Collins, Basu-Pollack-Roy. Nothing in
the proved part of this leaf rests on them; a3's hand tracking proof does, and that is part
of why it is not strict-closed.
