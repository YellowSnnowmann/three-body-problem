# b4-m2-transfers-case-two-exchange-decision: the frozen Case II exchange decision

Serves node **M2** of [LEAF_B.md](../../LEAF_B.md), the frozen case (residual ids
**m2-transfers-r3** frozen reduction, **m2-transfers-r7** Case I/II split, **m2-transfers-r29**
Q_exch / margin-as-state-function). Kind: new-math, reduced to one open question.

Files: this note and
[b4-m2-transfers-case-two-exchange-decision.chem.py](b4-m2-transfers-case-two-exchange-decision.chem.py)
(39 theorems; `--sorries` lists the 12 named sorry steps of section 9; 13 theorems rest on a sorry).

**Status: reduced.** The five component theorems the task names are proved here (the conservation
splits, the window-after-a-far-turn bootstrap, Theorem A, Theorem V, the reversing symmetry and the
power-loss rate theorem), and the Case I explicit radius and margin is derived. **Q_II itself is not
decided**: neither a proof (a state coboundary `G` with `|G| <= C u^3`, which would give
`u_n >= u_0/3` and hence `sup R < infinity`) nor a refutation (an exact rational start with
infinitely many validated turns and `R_n` unbounded) is produced. That is the honest result: the
either/or is stated exactly, and both branches are left open with their precise shape named.

`status=proved` and `strict_closed=true` would require every step shown, with no `sorry`, no
read-only join and no open reduction. That is false here, by the open Q_II and the named joins.
No theorem is weakened, no bound widened, no case dropped, and no refutation is treated as closure.

## 1. The lemma, exactly

**Setting.** `G = 1`, exact rational masses `m_i, m_j, m_k > 0` with `m_i > 2 m_k` (necessary in
Case II, `L1` of [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md)). `E = -W < 0`. The pair
`{i,j}` is frozen by the note-107 gate, so `r_ij = |q| <= b` on every safe prefix. `k` is the far
body, `R = |Q|` its Jacobi distance. `mu = m_i + m_j`, `M = mu + m_k`, `nu = mu m_k/M`,
`c = m_k mu`. No hit (all gaps `>= d`), and **no final departure** of `k` (`liminf_t R(t) <
infinity`). A **turn** is a time with `R > S`, `R' = 0`, `R'' <= 0` (a local maximum of `R`),
`S = max(S1, 6b)`. With `E_pair` the Kepler energy of `{i,j}` and `u = E_pair - E`, at every turn

    (2/21) c / R <= u <= c / (R - b).                                   (2)

**The lemma (Q_II).** *For every exact rational start in this setting, is `sup_n R_n <
infinity`?* Equivalently, is kind O empty in Case II?

By **Theorem T** of [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md)
(read there, on its joins J1 to J4), exactly one of

* **B.** `sup R < infinity`, with a common margin `u_n >= (2/21) c / sup R > 0` at every turn;
* **O.** `sup R = infinity`, infinitely many turns, `u_n R_n -> c`, `inf u_n = 0`;

holds, and a common margin `inf_n u_n > 0` holds **iff** the orbit is B. So the lemma is
word-for-word *"kind O is empty in Case II"*. This file does not re-derive Theorem T; it proves the
five component theorems the task lists and then states the decision exactly.

## 2. The conservation splits (Part I of the program)

The energy splits as `E = E_pair + K - Phi` with `K = nu |Q'|^2/2 >= 0` the outer kinetic energy
and `Phi = m_k (m_i/r_ik + m_j/r_jk) > 0` the interaction of `k` with the pair. Hence
`u = Phi - K <= Phi` (`the_energy_split_at_a_turn`). Since `r_ik, r_jk` lie in `[R - b, R + b]`
(`|q| <= b`),

    c/(R + b) <= Phi <= c/(R - b)      (`the_interaction_is_between_two_bounds`),   (1)

the Jacobi energy split used here being `the_jacobi_split_of_angular_momentum_and_kinetic_energy`
(a hand join, section 9): with the centre of mass at rest, `L = mr (q x q') + nu (Q x Q')` and
`Tk = mr|q'|^2/2 + nu|Q'|^2/2`, and `L`, `E` are conserved.

At `R' = 0` and `R'' <= 0`, `R R'' = |Q'|^2 + Q.Q'' <= 0`, so `|Q'|^2 <= -Q.Q''`; each force term
gives `F(x).Q <= R/|x|^2 <= R/(R-b)^2`, so `|Q'|^2 <= M R/(R-b)^2` and
`K <= mu m_k R/(2 (R-b)^2)` (`a_turn_gives_the_outer_kinetic_bound`). With (1),

    c/(R + b) - c R/(2 (R-b)^2) <= u <= c/(R - b)     (`the_two_sided_turn_bound`),

and the lower form is at least `(2/21) c/R` for `R >= 6b` (`the_margin_at_a_turn_is_positive_from_six_b`,
checked exactly). This is (2). The inversion `u >= e > 0` gives `R <= b + c/e`
(`a_margin_bounds_the_turn_radius`).

## 3. Theorem A: the outer radial identity, `u_n R_n -> c`

Lagrange's identity `|Q|^2 |P|^2 = (Q.P)^2 + |Q x P|^2` (`lagrange_identity_in_space`, checked as a
polynomial identity) is the kinematic core of the Kepler radial identity. Applied to the outer
vector `Q`, with `R R' = Q.Q'`: `nu^2 R^2 |Q'|^2 = nu^2 R^2 R'^2 + |Lo|^2` where `Lo = nu (Q x Q')`.
At a turn `R' = 0`, so `K = Lo^2/(2 nu R^2)`
(`at_a_turn_the_outer_kinetic_energy_is_angular`). The outer angular momentum is bounded by
`|Lo| <= Lam := |L| + mr b V` with `V^2 = 2 (Um - W)/mr`, `Um = (m_i m_j + m_i m_k + m_j m_k)/d`
(`the_outer_angular_momentum_is_bounded`, `the_pair_speed_is_bounded`). With (1) this gives, for
`R >= 2b`, `c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b/R`
(`u_times_R_tends_to_c`).

**Theorem A.** Along any sequence of turns with `R_n -> infinity`, `u_n R_n -> c`. So an O orbit has
`u_n = c/R_n (1 + O(1/R_n))` along its far turns: at its apocentres the outer motion is
asymptotically parabolic. The identity is used for the **outer** vector, where it is exact; the
outer energy is never assumed Kepler.

## 4. Theorem V: the pair virial over a window after a far turn

Fix a turn `t_n` with `R_n >= max(1, 4b, 32M, S)`. Over the window `[t_n, t_n + T]`, `T = R_n`, the
motion exists for all time (join, section 9). The window stays far: `Q(t_n).Q'(t_n) = 0`, Taylor
with integral remainder gives `R >= R_n - (s^2/2) sup|Q''|`, and `|Q''| <= M/(R-b)^2 <= 16M/R_n^2`
keeps `R >= 3 R_n/4` (`the_window_stays_far`). Then `R - b >= R_n/2`, so the tide satisfies
`|tau| <= 2 m_k b/(R-b)^3 <= 16 m_k b/R_n^3`, and `G = int |tau| <= 16 m_k b/R_n^2`.

With `e = |q'|^2/2 - mu/|q|`, `E_pair = mr e`, `u_n = W + mr e(t_n)`, and `(q.q')' = 2e + mu/|q| +
q.tau` (join, section 9), integrating over the window gives `P1 - P0 = 2 Ie + I1 + Iq`
(`the_pair_virial_over_a_window`), hence

    mu/(2b) - err <= -e(t_n) <= mu/(2d) + err,   err = b V/T + b G/(2T) + V G.

With `T = R_n` and the bound on `G`, `err_n <= b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2`
(`the_window_error_at_length_R_n`). Multiply by `mr`:

**Theorem V.** At every turn with `R_n >= max(1, 4b, 32M, S)`,
`W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(2b) + mr err_n`. In words: at a far turn the
pair, averaged over a window long for the pair and short for the outer orbit, has Kepler axis
`a_p = m_i m_j/(2|E_pair|)` between `d` and `b`, up to `O(1/R_n)`.

## 5. Case I: an explicit radius and margin (residual r7)

Let `delta = W - m_i m_j/(2d)`. **Case I is `delta > 0`.** Put

    R_I = max(1, 4b, 32M, S, 6 mr b V/delta, 48 mr m_k b^2/delta, 96 mr m_k b V/delta).

At a turn with `R_n >= R_I` each of the three error terms of Theorem V is at most `delta/6`, so
`mr err_n <= delta/2` and `u_n >= delta/2`
(`case_one_turns_far_out_keep_a_margin`, checked). By (2)'s upper bound, `u_n (R_n - b) <= c`, so
`R_n <= b + 2c/delta` (`a_far_turn_in_case_one_is_not_too_far`). Hence **every** turn has
`R_n <= R_max := max(R_I, b + 2c/delta)`, and by (2) every turn has the explicit common margin
`u_n >= (2/21) c/R_max`. By Theorem T the orbit is of kind B.

**Corollary O-II.** If a frozen orbit (no hit, no final departure) is of kind O, then
`2 W d <= m_i m_j`, that is, it is in **Case II**. Proof: Case I is excluded by the above. The
converse direction is why the split is the threshold of the pair virial: in Case II the limit axis
`a_W = m_i m_j/(2W)` lies in `[d, b)` for all data (`case_two_puts_the_limit_axis_in_the_window`,
checked: `d W > m_j m_k` and `b (W - m_j m_k/d) = m_i (m_j + m_k)` give `d <= a_W < b`). So the
energy, the angular momentum and the pair virial are all consistent with `u_n -> 0`. This is the
exact sense in which Case II is the hard case.

## 6. The reversing symmetry of the turn map (Part V)

Let `X(x, v) = (v, a(x))` be the three-body field (`a(x)` the acceleration, a function of `x` only)
and `rho: (x, v) -> (x, -v)` the reversal involution. Then `X(rho(x,v)) = (-v, a(x))` and
`rho(X(x,v)) = (v, -a(x))`, so `X(rho z) = -rho(X(z))`; equivalently `X = -rho X rho`. Hence the
flow satisfies `rho phi_t rho = phi_{-t}`, i.e. `phi_{-t} = rho phi_t rho`.

The turn set `{R' = 0, R'' <= 0}` is `rho`-invariant: `R' = Q.Q'/R` flips sign under `v -> -v`, and
`R''` is even (`R'' = (|Q'|^2 - R'^2 + Q.Q'')/R`, and `Q''` depends on positions only), so
`R' = 0` is preserved and the sign `R'' <= 0` is preserved. On the turn section
`Sigma = {R > S, R' = 0, R'' <= 0}` the turn map `Phi` is thus conjugated to its inverse:
`rho Phi rho = Phi^{-1}`.

Finally `u = E_pair - E` is even in the velocities: `E_pair = mr |q'|^2/2 - m_i m_j/|q|` and
`E = Tk - U` depend on `v` only through `|v|^2`. So `u o rho = u`.

**Consequence (checked algebra, `reversal_turns_a_step_into_its_negative`).** `Phi rho Phi = rho`,
so for a state `x` with a next turn, with `Delta(x) := u(Phi x) - u(x)`,

    Delta(rho Phi x) = u(Phi rho Phi x) - u(rho Phi x) = u(rho x) - u(Phi x) = u(x) - u(Phi x) = -Delta(x).

So every step with value `D` is paired with a step of value `-D`, and the paired state is a valid
start of the same kind (same `E`, same masses). If `Delta >= 0` at all states with a next turn then
`Delta = 0` (`a_one_signed_law_forces_zero_step`). **No one-step sign law** (`u` never falls, or
never rises) holds for all states; a sign can hold along an orbit only because of where the orbit
has been, an invariant-set property, not a one-step one. This discharges the join `J-rev` of
[r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) by a complete hand
proof (still a `sorry` in the program, since it is a symmetry of the ODE and not a polynomial
identity).

## 7. The power-loss rate theorems (Part VI)

`Delta_n = u_{n+1} - u_n = E_pair(n+1) - E_pair(n)` (`the_step_is_the_pair_energy_change`); it is a
definition, not a law. Over a whole step (outward leg, compact passage, inward leg) all that (2)
gives is `|Delta_n| < c/(S - b)`, the size of `u` itself
(`a_step_is_bounded_only_by_the_range_of_u`). A bound of order `R_n^{-3}` holds, if at all, only
for the legs.

**Hypothesis (D).** There is `C > 0` with `u_{n+1} >= u_n - C u_n^3` and `C u_n^2 <= 1/2`, at
every turn, for the whole step.

**Theorem R (p = 3).** Under (D), `u_n^{-2} <= u_0^{-2} + 6 C n`, so
`u_n >= (u_0^{-2} + 6 C n)^{-1/2} > 0` and `R_n <= b + c (u_0^{-2} + 6 C n)^{1/2}`. Proof: put
`x = C u_n^2 in (0, 1/2]`; (D) gives `u_{n+1} >= u_n(1-x)`, and
`(1-x)^2 (1+6x) >= 1` on `[0,1/2]` — checked exactly as `(1-x)^2 (1+6x) - 1 = x (1-2x)(4-3x) >= 0`
(`the_cubic_step_loses_at_most_six_C_in_inverse_square`). Hence `u_n^2 <= u_{n+1}^2 (1+6x)`, i.e.
`u_{n+1}^{-2} <= u_n^{-2} + 6C`; induct (`the_inverse_square_grows_at_most_linearly`, a hand
induction join). So (D) keeps `u_n` positive for ever and gives turn radii growing at most like
`sqrt(n)`.

**Theorem S (sharpness).** The step `u_{n+1} = u_n(1 - C u_n^2)` satisfies (D) with equality of the
loss, and `(1+2x)(1-x)^2 <= 1` on `[0,1/2]` (`the_extreme_step_is_in_the_class_and_has_cubic_loss_exactly`,
checked) gives `u_n^{-2} >= u_0^{-2} + 2Cn`, so `u_n -> 0` like `n^{-1/2}`. So **(D) alone cannot
give `inf u_n > 0`**; this is a statement about the abstract class, and it says a bound of size
`R^{-3}` on each step needs a second ingredient.

**General exponent (hand proof, `the_chord_bound_for_a_general_p`).** Let `p > 1`, `r = p - 1`, and
suppose the loss is at most `C u^p` with `C u_n^{p-1} <= 1/2`. Put `x_n = C u_n^{p-1}`. Then
`u_{n+1} >= u_n (1 - x_n)`, so `u_{n+1}^{-r} <= u_n^{-r} (1-x_n)^{-r}`. The function
`f(x) = (1-x)^{-r}` is convex on `(-inf, 1)` (`f'' = r(r+1)(1-x)^{-r-2} > 0`), so on `[0, 1/2]` it
lies under its chord `g(x) = 1 + 2(2^r - 1) x`. Hence `(1-x_n)^{-r} <= 1 + 2(2^{p-1}-1) C u_n^{p-1}`
and `u_{n+1}^{-r} <= u_n^{-r} + 2(2^{p-1}-1) C`. Induction gives

    u_n^{-(p-1)} <= u_0^{-(p-1)} + 2 (2^{p-1} - 1) C n,     so u_n = Omega(n^{-1/(p-1)}).

For `p = 3` the coefficient is `6C` (Theorem R); for `p = 9/2` the exponent is `2/7`. The `p = 3`
chord inequality is machine-checked (`the_chord_bound_for_the_general_exponent`); the general `p` is
the hand join `the_chord_bound_for_a_general_p`.

**Theorem C (the margin from a state coboundary).** Suppose there is a function `G` of the turn
state with `|G(x)| <= C u(x)^3` such that `u_{n+1} - u_n = G(x_{n+1}) - G(x_n)` for all `n`, and
`C u_n^2 <= 1/2`. Then `w = u - G` is the same at all turns and `u_n >= u_0/3 > 0`
(`a_state_coboundary_gives_a_margin`, checked algebra: `w_0 >= u_0/2`, and `u_n(1 + C u_n^2) >=
w_0 >= u_0/2` with `1 + C u_n^2 <= 3/2`). By Theorem T the orbit is of kind B. This is the exact
meaning of "`Delta_n` is a gradient": `G` must be a function of the **state** at the turn, of the
size of the step. The word "coboundary" alone is empty
(`without_a_state_function_every_orbit_is_a_coboundary`: for any orbit `u_n - u_0` is a difference
of `G_n := u_n`, which is not small).

## 8. The decision: Q_II (r3) and Q_exch (r29)

Assembling the branches:

* **Positive.** If **Q_exch** holds — a state function `G` with `|G| <= C u^3` making `u - G`
  invariant over the **full** step (outward leg, compact passage, inward leg) — then Theorem C gives
  `u_n >= u_0/3 > 0`, hence `sup R < infinity` and Q_II is answered **yes**. The legs give this at
  first order (the adiabatic-defect coboundary `g_E - g_L` of size `S^{-3}`, read from
  [r2-g2-m1-energy-adiabatic-defect](r2-g2-m1-energy-adiabatic-defect.md) header); the **compact
  passage is not a coboundary of anything known** and is the open part (r29).
* **Negative.** A refutation needs one exact rational start in the frozen Case II with infinitely
  many validated turns and `R_n` unbounded. None is produced. The escaping start of
  [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) section 5 is a **final departure at positive
  speed** (routed to F2) and does **not** answer the rational no-departure question. Constructing a
  kind-O start is the job of node O (O1 to O3), and no leaf does it (see
  [CORE-c5-s2tail.md](CORE-c5-s2tail.md) section 6).

Neither branch is discharged. **Q_II is not decided here, in either direction.** The exact
statement left open is:

> **Q_exch (r29).** For the full step in the frozen Case II, is `u - G` invariant for a state
> function `G` with `|G| <= C u^3`? Or at least, is there such a `G` with `u_{n+1} - u_n -
> (G_{n+1} - G_n)` summable uniformly in `n`?

Q_exch is stronger than Q_II: a yes to Q_exch gives a yes to Q_II (Theorem C), but a no to Q_exch
does not give a no to Q_II. Over the reals Q_II is very likely **false**
([c5-s2tail-A2](c5-s2tail-A2-q2-is-false-over-the-reals.md), conditional on the GMPS literature
join, which I did not read here); that leaf shows only that no proof of "**x0** is not kind O" can
use the data and the flow alone, and it reaches **no rational start**. So the rational Q_II remains
open, and the correct status is **reduced**.

## 9. Joins made by reading, and sources

Joins that no program checks (each a named `sorry` in the program):

* **J1 (note 107).** Sections 1, 2, 4: the gate freezes the order of `r_ij, r_ik` and gives
  `r_ij <= b` on every safe prefix. Read through [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md);
  note 107 itself not reopened here.
* **J2.** The Jacobi equations and the radial second derivative `R R'' = |Q'|^2 - R'^2 + Q.Q''`
  (hand calculus).
* **J3.** Real analysis: a continuous function on a compact interval has a maximum; an interior
  maximum of a C^2 function has `R' = 0`, `R'' <= 0`.
* **J4.** "Final departure of `k`" means `R(t) -> infinity` (reading of `the_end_state`).
* **J5.** The Jacobi split of `L` and `Tk`, and conservation of `L` and `E` (hand).
* **J6.** The pair equation `q'' = -mu q/|q|^3 + tau`, the tide and far-force bounds, and the
  identities `e' = q'.tau`, `(q.q')' = 2e + mu/|q| + q.tau` (hand).
* **J7.** Global existence under no hit, the window bootstrap (Taylor remainder and continuity),
  and integrating the pointwise bounds over the window (hand).
* **J-rev.** The reversing symmetry of the turn map (section 6); complete hand proof, not
  machine-checked.
* **J-p.** The general-exponent chord bound (section 7); complete hand proof via convexity, not
  machine-checked.
* **Open.** `the_compact_passage_exchange_is_a_state_coboundary` (Q_exch, section 8) and
  `is_kind_O_empty_in_case_II` (Q_II). Also one hand induction join `the_inverse_square_grows_at_most_linearly`.

Sources, with read status:

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [leaves/ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 7 | read |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) | read (all) |
| [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md) | read (all) |
| [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) | read (all) |
| [c5-s2tail-A2-q2-is-false-over-the-reals](c5-s2tail-A2-q2-is-false-over-the-reals.md), [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | read |
| [b4-r-return-case-two-dichotomy](b4-r-return-case-two-dichotomy.md) | read |
| [b4-m2-transfers-jacobi-chart-and-energy](b4-m2-transfers-jacobi-chart-and-energy.md), [m2-band-transfer](m2-band-transfer.md), [m2-turn-margin-formula](m2-turn-margin-formula.md) | read |
| [r2-g2-m1-energy-adiabatic-defect](r2-g2-m1-energy-adiabatic-defect.md), [r2-g2-m1-planar-slow-reduction](r2-g2-m1-planar-slow-reduction.md) | **header only**, used for the leg coboundary and the dimension remark; nothing rests on them |
| note 107 | **not reopened**; used through the m2 leaf only |
| notes 183, 184, subtree H | **not read** |
| Guardia–Martin–Paradela–Seara (arXiv 2207.14351), Sitnikov, Alekseev, Moser, Llibre–Simo | **quoted only** (through c5-A2 and the README); nothing here rests on them |

No float run is used as proof. Every number in the program is exact.

## 10. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-m2-transfers-case-two-exchange-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-case-two-exchange-decision.chem.py
```

Both report exactly:

    b4-m2-transfers-case-two-exchange-decision: the frozen Case II exchange decision
    ... : not finished (39 theorems; resting 13 on sorry, 24 on assumptions)

`--sorries` lists the 12 named steps: `the_inverse_square_grows_at_most_linearly`,
`note_107_gate_gives_r_ij_below_b`, `the_jacobi_equations_and_the_radial_second_derivative`,
`a_maximum_of_R_over_an_interval_is_a_turn`, `a_final_departure_is_R_going_to_infinity`,
`the_jacobi_split_of_angular_momentum_and_kinetic_energy`,
`the_pair_equation_and_its_two_identities`, `the_window_after_a_far_turn`,
`the_reversing_symmetry_of_the_turn_map`, `the_chord_bound_for_a_general_p`,
`the_compact_passage_exchange_is_a_state_coboundary`, and `is_kind_O_empty_in_case_II` (the last
two are the open ones). The `--sorries` check on `three_bodies/general_theorem.chem.py` was **not**
run: no file there was changed, and this leaf is not joined into it.

## 11. Status

**reduced.** The five component theorems the task names are proved: the conservation splits
(section 2), the window-after-a-far-turn bootstrap (section 4), Theorem A (section 3), Theorem V
(section 4), and the reversing symmetry plus the power-loss rate theorem (sections 6, 7). The Case I
explicit radius and margin is derived (section 5), and its corollary O-II is stated. **Q_II is not
decided**: the positive branch (Q_exch, a state coboundary of the full step) and the negative branch
(an exact rational kind-O start) are both left open, with their exact shape named. `strict_closed`
is **false** (the open Q_II and the named joins). No theorem is weakened, no bound widened, no
case dropped, and the refutation over the reals of c5-A2 is **not** treated as closure of Q_II for
rational starts.
