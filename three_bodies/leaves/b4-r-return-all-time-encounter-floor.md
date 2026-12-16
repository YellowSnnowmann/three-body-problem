# b4-r-return-all-time-encounter-floor

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md). Residuals **r-return-r11**
(`NB(d,S1)`) and **r-return-r15** (forward-invariant `Y`, pair-energy sign). Kind: new math
plus a refutation of one claimed equivalence. Program:
[`b4-r-return-all-time-encounter-floor.totum.py`](b4-r-return-all-time-encounter-floor.totum.py)
(runs; no theorem is false; one named `sorry`, the open core; four theorems rest on their stated
`given(...)` hypotheses).

**Status: reduced.** The reduction "a positive nearest-pair spin floor gives `NB(d,S1)`" is
proved and made explicit. The claimed **equivalence** `NB ⟺ spin floor` is **refuted**: the two
conditions are not equivalent even as state predicates, and only the direction spin-floor ⇒ gap-
floor holds. The osculating pair-energy sign is classified (it is usually negative on a far
segment, positive near the third body), and its rate bound `|eps'| <= V0 · 16a/R^3` is derived.
The finite-stretch tide estimate is shown to admit **no** summable all-time form in its class
(sharpening `m1o-no-summable-shortcut`), so the remaining content is a genuine global invariant
of H type. That is the named `sorry`. No rational start is decided and no node is closed.

## Joins made by reading, and sources

No program checks these; the `.totum.py` checks only exact arithmetic and the algebra of the
stated steps.

- **J1.** Lagrange identity `|q x u|^2 + (q.u)^2 = r^2 |u|^2`, so `ell^2 <= r^2 |u|^2`. Hand
  join. Consistent with [m0-pair-floor-from-spin](m0-pair-floor-from-spin.md) J1 (read).
- **J2.** Jacobi split of the energy for the pair `{i,j}` with third body `k`:
  `E = mu eps + (1/2) mu3 |Y'|^2 - m_k m_i/r_ik - m_k m_j/r_jk`, with `mu = m_i m_j/(m_i+m_j)`,
  `mu3 = m_k(m_i+m_j)/M`, `Y = x_k - X_pair`, `eps = |u|^2/2 - (m_i+m_j)/r`. Standard; I derived
  it and checked it on the exact witness (`witness_jacobi_identity_holds`). The same identity is
  J1 of [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) (read).
- **J3.** The pair's relative acceleration is `q'' = -(m_i+m_j) q/r^3 + U_pert` with
  `|U_pert| <= 16 a / R^3`. This is note 41 section 1, `U` there. **Read**
  ([notes/41-b-matched-limits.md](../../notes/41-b-matched-limits.md), sections 1 and 2).
- **J4.** The tide bounds `|s'| <= 16 a^2/R^3` and the crossing integral bound `∫ dt/R^2 <= 8/√B`
  (note 41 (2)). **Read**, used in section 6.
- **J5.** Painlevé: a non-collision orbit has a positive gap floor on every finite window. Used
  only for the finite part; named in `r2-g3-s2`. Textbook, **not read** in a text.
- **J6.** Rolle/mean value/Taylor and the `C^2` regularity of a collision-free Newtonian
  trajectory. Standard real analysis, **not read** in a text; these are the joins of
  [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md) (read).

Sources, with read status ("read" = read in this worktree, by me).

| Source | Status |
| --- | --- |
| [m0-tail-spin-floor](m0-tail-spin-floor.md), [m0-pair-floor-from-spin](m0-pair-floor-from-spin.md), [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md), [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md), [m0-confinement-bound](m0-confinement-bound.md) | read in full |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) | read in full |
| [CORE-c5-s2tail](CORE-c5-s2tail.md), [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md), [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) | read in full |
| [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md) | read in full |
| [notes/41-b-matched-limits.md](../../notes/41-b-matched-limits.md), [notes/180-b-moving-masses.md](../../notes/180-b-moving-masses.md) | read in full |
| `fact_what_is_left.totum.py`, `the_end_state.totum.py` | statements read (via the leaves above) |
| GMPS, Chazy, McGehee, Herman, KAM, Zhao, Fejoz | **quoted only**, not read; nothing here rests on them |

No float run is used as proof.

## 1. Setting

`G = 1`, masses `m_1, m_2, m_3 > 0`, an exact rational start, `E < 0`. Fix a section `S1` and a
floor `d > 0`. For the pair `{i,j}` with third body `k`:

```
q = x_i - x_j,  u = v_i - v_j,  r = |q|,  kappa = m_i + m_j,
s = q x u,  ell = |s|,  eps = |u|^2/2 - kappa/r,  mu = m_i m_j/kappa,
Y = x_k - (m_i x_i + m_j x_j)/kappa,  R = |Y|.
```

`gmin = min(r_12, r_13, r_23)`. The **nearest pair** is the pair with the smallest gap; at a tie
any choice. Write `R(t)` for the distance of the third body from the centre of the nearest pair.
`NOHIT(d)`: all gaps `>= d` for all `t >= 0`. The **M0 compact tail** is the case with a
`t_0 < infinity` such that `R(t) <= S1` for all `t >= t_0`. Then

```
NB(d, S1):  gmin(t) >= d  and  R(t) <= S1   for all t >= t_0.
```

This is case (b) of S2 in [CORE-c5-s2tail](CORE-c5-s2tail.md) and case (IIb) of the dichotomy in
[b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md).

## 2. What `NB(d,S1)` is, and the part that is free

**Fact 2.1.** On the tail, the second conjunct `R <= S1` is the case hypothesis; the content of
`NB` is the floor `gmin >= d`. (The whole difficulty is that `t_0` is not known at the start — see
[m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) §5.)

**Fact 2.2 (restatement of the S2 floor).** `gmin >= d` for all `t >= 0` is equivalent to: the
closure of the forward orbit does not meet the collision set. Proof is Prop. 1 of
[r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md): `gmin` is continuous and
positive on the compact orbit closure iff it is bounded below; the energy bound makes the closure
compact inside the gaps-`>=d` set. The join is J5 for finite windows; the open content is
`t = infinity`.

So `NB` is exactly "the orbit never accumulates on collision while confined to `R <= S1`". A
certificate is a global lower bound on the gap.

## 3. The reduction: a spin floor gives `NB` (proved)

Everything in this section is proved. The constant is explicit.

**Theorem A.** Put `kappa_3 = m_k(m_i+m_j)`, `mu = m_i m_j/(m_i+m_j)`. Suppose on the tail the
third body satisfies the far condition `min(r_ik, r_jk) >= R - gmin` and `R >= 2 gmin` (so the
nearest pair is `{i,j}` and the third body is beyond it), and `E < 0`. Then

```
|u|^2 <= C / r,     C = (2/mu) ( m_i m_j + 2 kappa_3 ) > 0,
```

and hence, by Lagrange (J1),

```
ell^2 <= r^2 |u|^2 <= C r,      i.e.   gmin(t) >= ell(t)^2 / C.
```

Consequently, if the nearest pair keeps a **spin floor** `ell(t) >= sigma_0 > 0` for all `t >= t_0`,
then `gmin(t) >= sigma_0^2 / C` for all `t >= t_0`, and with the compact-tail hypothesis `R <= S1`
this is exactly `NB(sigma_0^2/C, S1)`.

*Proof.* From J2, `mu eps = E - (1/2) mu3 |Y'|^2 + m_k m_i/r_ik + m_k m_j/r_jk`. The energy term
is `E < 0` and the outer kinetic term is `<= 0`, so
`mu eps <= m_k m_i/r_ik + m_k m_j/r_jk <= m_k(m_i+m_j)/(R - gmin) <= 2 kappa_3/gmin`, using
`R >= 2 gmin`. Also `mu eps = (1/2) mu |u|^2 - m_i m_j/r`, so
`(1/2) mu |u|^2 <= m_i m_j/r + 2 kappa_3/gmin`. As `gmin = r` for the nearest pair, `1/gmin = 1/r`,
giving `|u|^2 <= (2/mu)(m_i m_j + 2 kappa_3)/r = C/r`. Lagrange (J1) gives `ell^2 <= r^2 |u|^2
<= C r`. Monotonicity of `x -> x/C` gives the floor. QED.

Checked in the program: `cap_and_lagrange_give_the_gap_floor` (the `ell^2 <= C r` step),
`a_spin_floor_floors_the_gap` (the monotone step).

**Theorem A' (sharper constant when `eps <= 0`).** If `eps <= 0` at a state, then
`|u|^2/2 <= kappa/r`, so `ell^2 <= r^2 |u|^2 <= 2 kappa r`, i.e. `r >= ell^2/(2 kappa)`. This is
[m0-pair-floor-from-spin](m0-pair-floor-from-spin.md) (read); it uses only the pair constant
`kappa = m_i+m_j` and needs no far condition. It is the sharper of the two when the third body is
close. Checked: `eps_le_zero_cap_uses_only_the_pair_constant`,
`equality_at_eps_zero_and_radial`.

So the spin floor is a **sufficient** certificate for `NB`. Equality in A' is attained exactly at
`eps = 0` and `q.u = 0` (parabolic pericentre); the strict inequality holds iff `eps < 0`.

## 4. Where the claimed equivalence fails (refutation)

The phrase in [CORE-c5-s2tail](CORE-c5-s2tail.md) §1 is "*By
`r2-g3-s2-tail-floor-invariant` this is a spin floor `|ell_P(t)| >= sigma_0 > 0` for all time*",
i.e. `NB ⟺ spin floor`. This is **not correct**. The reduction is one-directional.

**Proposition B.** The only algebraic relation in the setting between a gap `r` and a spin `ell`
is Lagrange's `ell^2 <= r^2 |u|^2` (J1). It bounds `ell` **above** by `r|u|`; it never bounds
`ell` below by a function of `r`. The implication "gap floor ⇒ spin floor" is therefore **false
as a statement about states**. In fact there is a state with all the pointwise properties of the
`NB` setting except the spin floor:

- masses `(1,1,1)`, `x_1 = (-1,0)`, `x_2 = (1,0)`, `x_3 = (4,0)`;
- velocities `v_1 = (1, 1/10)`, `v_2 = (-1, 1/10)`, `v_3 = (0, -1/5)` (total momentum zero);
- then `E = -1/300 < 0`; `gmin = r_12 = 2 >= d = 1/2`; `R = 4 <= S1 = 10`; for the nearest pair
  `{1,2}`, `q = (-2,0)`, `u = (2,0)`, so `ell = q_x u_y - q_y u_x = 0`; and
  `eps = |u|^2/2 - kappa/r = 4/2 - 2/2 = 1 > 0`.

Checked exactly: `witness_energy`, `witness_has_every_pointwise_property_and_zero_spin`,
`witness_jacobi_identity_holds`.

So at a state with `E < 0`, `gmin >= d`, `R <= S1` the spin may be zero. Hence no proof of `NB`
**must** pass through a spin floor: the spin floor is strictly stronger than `NB` as a condition.
What is true is the single implication of Theorem A:
`spin floor ⟹ gmin floor ⟹ NB` (with `R <= S1`). The converse is not available by algebra.
Whether an orbit with a gap floor can nonetheless have `ell(t_n) -> 0` is a dynamical question,
not an identity; it is **open** (it is the same hair as the c5/M1 core, section 8). What is
proved here is the precise location of the gap: **the sign of the osculating pair energy `eps`**
(section 5). The algebra of Lagrange's inequality is sharp only when `eps <= 0` (Theorem A'), and
`eps > 0` is attainable on the level (witness).

This **does not** close `M0` and does **not** decide any start. It corrects the interface: `NB`
is not equivalent to a spin floor; a spin floor is one sufficient certificate.

## 5. The osculating pair-energy sign, and its rate

This is the classification the task asks for. It is proved (J2, J3).

**Theorem C (sign of `eps`).** Fix the pair `{i,j}`. Then, exactly,

```
mu eps = E - (1/2) mu3 |Y'|^2 + m_k m_i/r_ik + m_k m_j/r_jk.
```

1. **Upper bound.** `mu eps <= E + m_k(m_i+m_j)/rho'`, where `rho' = min(r_ik, r_jk)`. Hence if
   the third body is at distance `rho' > m_k(m_i+m_j)/(-E) =: S_eps`, then `eps < 0`. In
   particular, on a segment where `R >= S_eps + gmin`, the nearest pair's osculating energy is
   **negative** (bound orbit).
2. **`eps > 0` is possible.** When the third body is close, the attraction terms
   `m_k m_i/r_ik + m_k m_j/r_jk` are large and `eps` can be positive; the exact witness of
   section 4 has `eps = 1 > 0` at `E = -1/300`. So `eps > 0` on an open set of states of the
   level, and the hypothesis `eps <= 0` of `m0-pair-floor-from-spin` is **not** automatic.
3. **Equality `eps = 0`.** Attained iff `(1/2) mu |u|^2 = m_i m_j/r`. Combined with `q.u = 0`
   this is parabolic pericentre, where `r = ell^2/(2 kappa)` exactly (checked:
   `equality_at_eps_zero_and_radial`). `q.u = 0` alone does not force `eps = 0`.

So at a general near-encounter the pair is bound (`eps < 0`) only when the third body is beyond
`S_eps`; inside that distance the pair can be instantaneously unbound even though the three-body
motion is confined. This is why the `eps <= 0` route (Theorem A') cannot be used at every
encounter, and why the `E < 0` route (Theorem A) — which needs no sign — is the honest one.

**Theorem D (rate of `eps`).** With `q'' = -kappa q/r^3 + U_pert` (J3), the central part cancels
in `eps'`:

```
eps' = (d/dt)(|u|^2/2 - kappa/r) = u . u' + (kappa/r^2) r' = u . U_pert,
```

because `u . (-kappa q/r^3) = -kappa (u.q)/r^3 = -kappa r'/r^2` and `(kappa/r^2) r' = +kappa r'/r^2`.
Hence, with `|u| <= V_0` (note 41 section 1) and `|U_pert| <= 16 a/R^3`,

```
|eps'| <= V_0 * 16 a / R^3.                                          (D)
```

Checked: `the_central_force_does_not_change_the_pair_energy` (the cancellation
`central = -potrate`); the bounds are J3, J4.

This **supplies** what [m0-pair-floor-from-spin](m0-pair-floor-from-spin.md) §"What is not shown"
reports missing: "a bound on `eps'` for the pair is not in this leaf". Here it is, `(D)`, with the
same `R^-3` shape as the spin rate `|s'| <= 16 a^2/R^3`.

## 6. The finite-stretch estimate has no summable all-time form (proved)

The naive route to an all-time floor: on a stretch of length `T` where `R > S`, integrate `(D)`:
`|eps|` and `|ell|` change by at most `16 a V_0 T / S^3`. This is the finite-stretch estimate of
[m0-tail-spin-floor](m0-tail-spin-floor.md) §7 item 5 and it is exactly what the task asks to
replace. It cannot be replaced within its class.

**Theorem E.** Let the trips have peaks `R_n -> infinity`. The summed local bound is
`sum_n 16 a V_0 * (∫_{trip n} dt/R^3)`. By J4 (note 41 (2)), `∫ dt/R^2 <= 8/√B` on a stretch
`R >= B`, so `∫ dt/R^3 <= (1/B) ∫ dt/R^2 <= 8/B^{3/2}` per trip, and the total is at most
`sum_n 16 a V_0 · 8 / S_n^{3/2}` up to the section constant. This series **converges iff**
`sum_n S_n^{-3/2} < infinity`. But `S_n -> infinity` can be arbitrarily slow: taking
`S_n = n^{2/3}` (or any `S_n` with `sum S_n^{-3/2} = infinity`, e.g. `S_n` growing like
`n^{2/3} (log n)^{2/3}`) makes the bound diverge. The class of the notes (their error bounds with
free signs) realises such growths, and [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md)
(Theorem, read) exhibits members of the class whose margin `u_n` crosses zero at a finite trip for
every starting value. Hence **no sum of the local tide bounds converges for all orbits**, and no
all-time floor follows from them.

Checked in the program: `finite_stretch_bound_is_not_summable_in_general` (the divergence model —
each dyadic block of `sum 1/n` adds at least `1/2`; here the exact block `k = 5..10` exceeds `1/2`,
and the general statement is the one-line dyadic argument of `m1o`, its named `sorry`).

So the finite-stretch estimate cannot be made to work by a better constant: its divergence is
structural. The alternative the task names — a **global encounter map or invariant surface** — is
subtree H (notes 183, 184; KAM/Herman), which is outside this leaf's scope and is itself open. No
such global invariant is produced here.

## 7. If a counterexample is produced: which hypothesis fails, and the parent alternative

Suppose an exact rational start is claimed to refute `NB(d,S1)` on the compact tail. By §2, `NB`
has two conjuncts, so a refutation can only be one of:

1. **A gap below `d` at some `t >= t_0`.** This is a hit, i.e. `NOHIT(d)` fails. The start is not
   in the class; it is a genuinely colliding start.
2. **`R(t) > S1` at some `t >= t_0`.** The compact-tail hypothesis fails; the start is **not**
   in case M0.

There is no third way: `NB` is the conjunction of the two hypotheses, both for all `t >= t_0`. So
a "counterexample" to `NB` given the hypotheses is impossible — it can only refute an assumption.
This is the exhaustive dichotomy of [b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md)
Theorem C read at the tail: for a launch reached at any trip index the orbit is either

- **(I)** turns for ever (`R = S1` infinitely often; node M's other leaves);
- **(IIa)** a final outward leg with no return (`R -> infinity`; node R's alternative, case P); or
- **(IIb)** a compact tail `R <= S1` for all large `t` (this is M0, and is where `NB` lives).

The parent alternative for a start that is not `NB` is thus **(IIa)** (a real departure, node R/P)
or **(I)** (infinitely many returns, node M1/M2/O). A counterexample to the **universal
over-the-reals** forms — a bounded collision-free orbit with `liminf gmin = 0` — is not a
counterexample to `M0` and is **not** closure: it decides no rational start and refutes only the
hypothesis `eps <= 0`-at-every-encounter of the sharp route. That is exactly the evidence recorded
in [CORE-c5-s2tail](CORE-c5-s2tail.md) §2 (A1–A3), which is conditional on unread literature.

## 8. What is left, and the named `sorry`

The genuine open content, unchanged and not made smaller:

- **The all-time spin floor** of the nearest pair on an M0 compact tail, `ell(t) >= sigma_0 > 0`
  for all `t >= t_0`. Equivalently, by §4, the all-time **gap floor** `gmin >= d`. This is the
  `sorry` `all_time_spin_floor_on_the_compact_tail` in the program. It is the same object as
  `spin_floor_for_all_time` of [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md)
  §7 and `the_open_core` of [m0-tail-spin-floor](m0-tail-spin-floor.md) §8.
- **No global invariant is produced here.** By Theorem E no local sum works; by
  [m0-tail-spin-floor](m0-tail-spin-floor.md) Theorem B and Corollary B' no continuous Lyapunov
  function on positive measure can rank a confined orbit, and by Prop. N1 of
  [r2-g3-s2](r2-g3-s2-tail-floor-invariant.md) the integrals `(E, L)` alone contain near-collision
  points, so no classical invariant of `(E, L, masses, S1)` gives the floor. The surviving route is
  an invariant surface of KAM/Herman type — subtree H — not built here.

So the truth value of the task statement is: **the equivalence is refuted (only
spin-floor ⇒ `NB` holds), the sign and rate of the pair energy are settled, the local route is
proved non-summable, and the all-time floor remains open.** Not proved, not closed; the reduction
to the spin floor stands, and it is one-directional.

## 9. What the program shows, and checks run

`uv run totum three_bodies/leaves/b4-r-return-all-time-encounter-floor.totum.py` and
`--sorries`: `ok`, 10 theorems, 1 resting on `sorry` (the named open core, section 8), 4 resting
on their `given(...)` hypotheses. No theorem is false. Recorded exactly:

```
three_bodies/leaves/b4-r-return-all-time-encounter-floor.totum.py: not finished (10 theorems; resting 1 on sorry, 4 on assumptions)
  ...:123: theorem 'all_time_spin_floor_on_the_compact_tail'
    to show: the all-time spin floor on an M0 compact tail; equivalently the all-time gap floor NB(d,S1) or a global invariant, is the c5/M1 hard core and is not proved
```

The four "assumptions" are the `given(...)` hypotheses of Theorems A, A', C, D. The general-theorem
check `--sorries three_bodies/general_theorem.totum.py` was not run: no file there was changed.
No node closes.
