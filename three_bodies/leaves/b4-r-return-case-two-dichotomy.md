# b4-r-return-case-two-dichotomy: the frozen Case II dichotomy

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md) (residuals `r-return-r12` and
`r-return-r16`). Kind: new-math (a dichotomy and its exact limits).

Files: this note and [`b4-r-return-case-two-dichotomy.chem.py`](b4-r-return-case-two-dichotomy.chem.py).

**Status: reduced.** The dichotomy (Theorem T) is proved. **Q_II itself is not decided**: no proof
that `sup_n R_n < infinity` for every exact rational start is given, and no exact rational kind-O
start is produced. The two side obligations are handled:

* *Negative direction (a).* An exact rational **non-confined** start **exists**. Two witnesses:
  (i) the hierarchical escape start of `m2-frozen-reduces-to-M1` section 5 (a final departure,
  routed to F2); (ii) the Euler instability of Part B below, which gives a rational non-confined
  start **near a collinear Euler orbit**, conditional on the standard saddle/density joins.
* *Negative direction (b), the recurrence alternative.* Settled in the negative: Poincare
  recurrence is silent on a rational start (Part C), so recurrence cannot decide Q_II; the escape
  route is the hyperbolicity of Part B.

`status=proved` and `strict_closed=true` would require every step shown, with no `sorry`, no
read-only join and no open reduction. That is false here: Q_II is open, and the file carries seven
named `sorry`s (listed in section 7).

## 1. The lemma, exactly

**Setting.** `G = 1`, exact rational masses `m_i, m_j, m_k` with `m_i > 2 m_k` (necessary in Case
II, `L1` of the m2 leaf). `E = -W < 0`. The pair `{i,j}` is frozen by the note-107 gate, so
`r_ij = |q| <= b` on every safe prefix. `k` is the far body, `R = |Q|` its Jacobi distance. No hit
(all gaps `>= d`), and **no final departure** of `k`, i.e. `liminf_{t} R(t) < infinity`. A **turn**
is a time with `R > S`, `R' = 0`, `R'' <= 0` (a local maximum of `R`), `S = max(S1, 6b)`. With
`E_pair` the Kepler energy of `{i,j}` and `u = E_pair - E`, at every turn
`(2/21) c / R <= u <= c / (R - b)`, `c = m_k (m_i + m_j)`.

**Lemma b4-r-return-case-two-dichotomy (Q_II).** *For every exact rational start in this setting,
is `sup_n R_n < infinity`?* Equivalently, is kind O empty in Case II?

**Theorem T (the dichotomy).** *Exactly one of the following holds.*

* **B.** `sup R < infinity`. Then the diameter is bounded, and there is a **common margin**
  `u_n >= (2/21) c / sup R > 0` at every turn.
* **O.** `sup R = infinity`. Then there are infinitely many turns with `R_n` unbounded,
  `u_n > 0`, and `u_n -> 0` along any subsequence with `R_n -> infinity`; and `u_n R_n -> c`.

*And: a common margin `inf_n u_n > 0` holds if and only if the orbit is of kind B.*

This is Theorem T of [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md),
proved there on its joins J1 to J4, with Theorem A (`u_n R_n -> c`). I do not re-derive it; the
program's `the_case_two_dichotomy` re-checks the algebra (the energy split, the two-sided turn
bounds, the margin/radius inversion, `u_n R_n -> c`) and cites the joins as `sorry`. The lemma is
then **exactly** "O is empty in Case II". Nothing here narrows that.

## 2. Part A: the Kepler limit (why Q_II is a tidal question)

The interaction of `k` with the pair is `Phi = m_k (m_i/r_ik + m_j/r_jk)`. Collapse the pair to
its barycentre (`|q| = 0`): then `r_ik = r_jk = R` and `Phi = c/R` with `c = m_k (m_i + m_j)`
(`the_collapsed_pair_interaction_is_the_monopole`). The outer equation becomes the two-body problem
`Q'' = -M Q/R^3`, `M = m_i + m_j + m_k` (this is the outer Jacobi equation with the two inner force
terms equal and opposite at the barycentre; the tide `m_k (F(Q+a_j q) - F(Q-a_i q))` vanishes
exactly at `q = 0`, `the_tide_vanishes_exactly_when_the_pair_is_collapsed`).

In this limit the outer energy `E_out = nu |Q'|^2/2 - Phi` equals `nu (|Q'|^2/2 - M/R)` with
`nu = mu m_k/M`, `mu = m_i + m_j` and `c = nu M` (`the_monopole_is_the_kepler_potential`). This is
the **Kepler energy** with parameter `M`, so it is **conserved**. Hence `u = -E_out` is the same at
every turn, and `u (R - b) <= c` gives `R <= b + c/u_0` for the constant `u_0 = -E_out > 0`
(`in_the_kepler_limit_a_constant_margin_bounds_the_radius`).

**Consequence (the reduction).** *Q_II holds in the Kepler limit.* The only difference between the
frozen problem and the limit is the tide. So Q_II for exact rational starts is **exactly**:

> **Q_drift.** Is the outer Kepler energy drift over the compact passages bounded below by a
> positive constant, for every exact rational start with no hit and no final departure?

This is the statement `Q_exch` of
[r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md), in the form
`u_{n+1} - u_n = G(x_{n+1}) - G(x_n)` for a state function `G` with `|G| <= C u^3`. That leaf
proves: the first-order leg drift is such a coboundary; a `C u^3` state coboundary (Theorem C there)
gives the margin; and the class of `C R_n^{-3}` steps alone (Theorem S there) has a member with
`u_n -> 0`. So Q_drift is precisely the missing second ingredient, and it is open.

**What Part A is, and is not.** It is a clean isolation of the mechanism, not a step toward the
answer. It shows the Kepler limit is trivial and locates the difficulty in the tide. `m_i > 2 m_k`
(Case II) is exactly the regime where the pair axis `a_W = m_i m_j/(2W)` lies in `[d, b)`, so the
pair is not tight enough for the Case I concavity estimate; that is why the limit is not reachable
by the static bounds.

## 3. Part B: the Euler negative direction

This is a separate setting, the parent of R and M0, **not** the frozen Case II. It settles the
"non-confined rational start near an Euler orbit" obligation.

### 3.1 The configuration

Equal masses `m = 1`, `G = 1`, collinear at `x_1 = (-1, 0)`, `x_2 = (0, 0)`, `x_3 = (1, 0)`
(0-based: body 1 is the middle). This is the symmetric collinear central configuration. The outer
body feels `1/1^2 + 1/2^2 = 5/4`, so the rigid rotation has `omega^2 = 5/4`
(`the_euler_outer_force_gives_omega_squared`); the middle body has equal and opposite pulls. This is
the start of `m0-recurrence-excludes-nothing` section 4 (there with `a = 5`, scale-invariant).

### 3.2 The linearization is hyperbolic (exact)

In the rotating frame the configuration is a fixed point, so the linearized flow is autonomous:
`xi'' + 2 omega J xi' = (Dg_0 + omega^2 I) xi`, first-order matrix
`A = [[0, I], [Dg_0 + omega^2 I, -2 omega J_block]]`, `xi in R^6`. The Jacobian `Dg_0` (rows are
body, columns `(x,y)` per body) is
`the_euler_jacobian_entries_are_these_rationals`. The `12 x 12` characteristic polynomial is
(computed with a computer algebra system, **not** re-derived in chemlean):

    det(lam I - A) = lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203) / 1024.

The `lam^2` factor is the two centre-of-mass translation modes. The nontrivial in-plane factor is

    q(lam) = 16 lam^4 - 8 lam^2 - 203.

Write `mu = lam^2`: `q = 16 mu^2 - 8 mu - 203`
(`the_euler_lam_squared_substitution_is_the_quartic`). Then `q(0) = -203 < 0` and
`q(4) = 16*16 - 32 - 203 = 21 > 0` (`the_euler_reduced_quartic_changes_sign`). By the intermediate
value theorem (a named `sorry`), `q` has a root `mu*` in `(0, 4)`, so `lam* = sqrt(mu*)` is a
**real** Floquet exponent, `lam* = (1/2) sqrt(1 + 2 sqrt 51) ~ 1.955`
(`the_euler_linearization_is_hyperbolic`).

### 3.3 From hyperbolicity to a rational non-confined start

The join (`a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts`, a named `sorry`): a periodic
orbit of a smooth flow with a real Floquet exponent has a nontrivial local invariant manifold, so
some nearby starts leave a fixed ball `R <= S1`; the leaving condition is open; rationals are
dense, so the open set contains a **rational** start. That start is non-confined (it exceeds `S1`
at some later time). This is `an_exact_rational_nonconfined_start_exists_near_euler`.

**Honest limits.** (i) The characteristic polynomial is a CAS computation, not a chemlean check;
only the sign change and the `mu`-substitution are machine-checked. (ii) The saddle/density step is
standard but not machine-checked. (iii) The result is *local* (a start that exceeds a ball once);
whether that rational start then has no final departure, or is oscillatory, is not decided — it need
not be an M0 witness of the "never returns" kind. So the negative direction is met in the sense
"an exact rational non-confined start exists", not "an exact rational kind-O start exists".

### 3.4 The other exact rational non-confined start (F2 route)

Independently, `m2-frozen-reduces-to-M1` section 5 gives an exact rational start, in the frozen
Case II itself, with masses `(1, 1, 1/100)`, that is safe for all time with `R(t) >= 1 + 3t/2`; it
is a **final departure at positive speed**, decided by F2, so it is **not** kind O. I did not
re-run its program here; its numbers are checked there. It shows the frozen Case II is non-empty of
non-confined starts, but does not touch Q_II (which excludes final departures).

## 4. Part C: the recurrence alternative

The obligation: decide whether recurrence gives a certificate for M0 / Q_II on a rational start.

* **Countable null.** The rational starts of a section are countable. A countable set has measure
  zero for every atomless measure (`a_countable_set_is_null`, a named `sorry`; the argument is one
  line: a countable union of points of measure zero). Poincare recurrence holds "for almost every"
  start, so its exceptional null set may contain **all** rational starts. Recurrence therefore gives
  no certificate for a chosen rational start.
* **Recurrence does not bound the peaks.** A recurrent start returns near itself infinitely often,
  so `liminf R < infinity`, but recurrence gives no bound on `sup R`
  (`recurrence_does_not_bound_the_peaks`, by reading of the trichotomy and trip-energy-exchange
  leaves: the turn section is four-dimensional and no recurrence statement bounds the peak height).
  So recurrence is consistent with kind O and cannot certify Q_II.

**Verdict.** The recurrence alternative is settled **negatively**: recurrence neither confines nor
decides. The escape alternative is the hyperbolicity of Part B. This matches
`m0-recurrence-excludes-nothing` sections 2, 5 (read) and adds the exact Euler certificate.

## 5. What is decided, and what is open

| Item | Status |
| --- | --- |
| Theorem T (B or O dichotomy, margin iff B) | proved on the trichotomy leaf's J1-J4; algebra re-checked |
| Kepler limit: `u` conserved, `R` bounded, Q_II holds | proved here (algebra) |
| Q_II exactly = Q_drift = Q_exch (tidal drift bounded) | proved here (reduction) |
| Q_II / Q_drift for exact rational starts | **open** (named `sorry`) |
| Exact rational non-confined start in frozen Case II (F2) | `m2` section 5 (exact numbers there) |
| Euler orbit hyperbolic (real Floquet exponent) | sign change + IVT; CAS for the factor (join) |
| Exact rational non-confined start near Euler | proved, conditional on the saddle/density join |
| Recurrence is silent on a rational start | proved (countable null; joins) |
| Exact rational **kind-O** start in Case II | not produced; no counterexample either way |

## 6. Joins made by reading, and sources

Joins that no program checks:

* **J0.** Theorem T (the B/O dichotomy, margin iff B, and `u_n R_n -> c`) is the result of
  [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md), read here, on its
  own joins J1 to J4. Not re-proved (`the_trichotomy_theorem_T_of_the_neighbour_leaf`).
* **J1.** Note 107 (the gate freezes the order and gives `r_ij <= b`, the width `b`), as in the m2
  leaf. Read through [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md); note 107 itself was not
  reopened here.
* **J2.** The Jacobi equations and the outer/energy identities, as in the trichotomy leaf; not
  re-derived.
* **J3.** The Euler linearization: `the_euler_floquet_factor_is_the_reduced_quartic` is a CAS
  computation (sympy), not a chemlean check. Only `the_euler_lam_squared_substitution_is_the_quartic`
  and `the_euler_reduced_quartic_changes_sign` are machine-checked.
* **J4.** The intermediate value theorem.
* **J5.** The saddle/manifold + density step (`a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts`).
* **J6.** Countable-null and the reading of recurrence (`a_countable_set_is_null`,
  `recurrence_does_not_bound_the_peaks`).

Sources, with read status:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | read in full |
| [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md) and its `.chem.py` | read |
| [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) | read |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) | read |
| [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) | read |
| `three_bodies/the_end_state.chem.py` (S1, turns) | read |
| notes 107, 183, 184 | not read (subtree H; note 107 read only through the m2 leaf) |
| GMPS (arXiv 2207.14351), Zhao, Fejoz, Sitnikov, Alekseev, Poincare, Routh | **not read.** Named only; nothing here rests on them |

No float run is used as proof. Every number in the program is exact. The Euler characteristic
polynomial was computed with a computer algebra system; that is a computation, not a proof of
hyperbolicity, and it is marked as the join J3.

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-r-return-case-two-dichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-case-two-dichotomy.chem.py
```

Both report exactly:

    b4-r-return-case-two-dichotomy: the frozen Case II dichotomy
    ... : not finished (18 theorems; resting 10 on sorry, 5 on assumptions)

`--sorries` lists seven named steps: `the_trichotomy_theorem_T_of_the_neighbour_leaf`,
`intermediate_value_theorem`, `the_euler_floquet_factor_is_the_reduced_quartic`,
`a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts`, `a_countable_set_is_null`,
`recurrence_does_not_bound_the_peaks`, and the open
`q_ii_rational_case_is_the_kepler_energy_drift_question`. The `--sorries` check on
`three_bodies/general_theorem.chem.py` was **not** run: no file there was changed, and this leaf is
not joined into it.

## 8. Status

**reduced.** The dichotomy is proved; Q_II is reduced to the single tidal-drift statement Q_drift
(= Q_exch), which is open. The negative direction and the recurrence alternative are settled
(Q_drift aside), the first conditional on the standard saddle/density joins and a CAS computation,
the second with the countable-null argument. `strict_closed` is **false**: Q_II is open and the file
carries the seven named `sorry`s above. No theorem is weakened, no bound widened, no case dropped,
and no refutation is treated as closure of a parent.
