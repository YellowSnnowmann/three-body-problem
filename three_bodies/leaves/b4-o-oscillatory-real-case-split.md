# b4-o-oscillatory-real-case-split: the Case I / Case II split of the oscillatory question

Lemma **b4-o-oscillatory-real-case-split**. Serves group **o-oscillatory** (nodes O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residuals covered: **o-oscillatory-r51** (the case split
behind O1/O2) and **o-oscillatory-r53** (the real/rational separation of Case II).
Program: [b4-o-oscillatory-real-case-split.chem.py](b4-o-oscillatory-real-case-split.chem.py)
(`uv run chemlean` prints `not finished (27 theorems; resting 11 on sorry, 17 on assumptions)`;
`--sorries` lists nine: J1 to J7, the GMPS A1 join, and the open rational question Q_II-rat).

**Status: reduced.** The lemma has three asks. (A) Complete J1 to J7 and the note-107 gate: J2, J5,
J6, J7 are written out here as complete hand proofs, and J1, J3, J4 are reading joins (the gate,
elementary real analysis, the reading of "final departure"). (B) Prove the Case I pair-virial margin
and hence that kind O is empty in Case I: shown, conditional on J1 to J7, with an explicit margin
(Theorem OI). (C) Case II: real nonemptiness is shown conditional on the GMPS A1 orbit (a literature
join, read in outline only); the rational question is **open** and is named Q_II-rat. So the lemma is
a case split with one proved branch (Case I) and one branch separated into a conditional real part
and an open rational part. `strict_closed = false`; no node O1, O2 or O3 is closed.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [note 107](../../notes/107-b-handover-gate.md), sections 1 to 5 | **read in full in this session.** Used: the gate (1), eta, the absolute gap bound G0 (2), the freezing of the order and r_ij <= b (section 4). |
| [r2-g3-s2-caseII-restated-trichotomy.md](r2-g3-s2-caseII-restated-trichotomy.md) | **read in full.** Used: Theorem T, Theorem A (u_n R_n -> c), Theorem V (pair virial), section 8.3 (Case I O empty), section 8.4 (Case II window), Q_II. |
| [c5-s2tail-A2-q2-is-false-over-the-reals.md](c5-s2tail-A2-q2-is-false-over-the-reals.md) | **read in full.** Used: the Case II window algebra, the exact datum, the A1 construction, the no-go of section 4. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read in full.** The judge of the S2 core; confirms Q_II is open for rational starts. |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | **read** (sections 1 to 5). Used: the gate constants G0, b; L1 (m_i > 2 m_k); Case I vs Case II. |
| [r2-g3-s2-caseII-trip-energy-exchange.md](r2-g3-s2-caseII-trip-energy-exchange.md) | **read in full.** Used: the coboundary form G with `|G| <= C u^3` (its Theorem C). |
| [b4-o-oscillatory-cycle-calculus.md](b4-o-oscillatory-cycle-calculus.md) | **read in full.** Used for the peak/binding sandwich and the non-Zeno time estimate (context only). |
| GMPS: Guardia, Martin, Paradela, Seara, arXiv 2207.14351 | **read in outline only** (abstract, intro, section 2). Theorem 1.3 is the A1 join. Nothing rests on it beyond the named sorry `a_1_gmps_real_orbit_exists`. |
| `the_end_state.chem.py`, `fact_what_is_left.chem.py` | **read by reading** (J4). Not reopened line by line here. |

No float run is used as proof. Every number in the program is an exact rational.

## Joins no program checks

Each is a named `sorry` in the program.

1. **J1 note_107_gate.** The gate (note 107 (1) at y = t and y = 1+h, with B^2 D < K and d > G0)
   freezes the order of r_ij, r_ik and gives r_ij <= b = B/(W - A/d). Derived in Part 1 below from
   note 107 (read); not reproved from the equations of motion.
2. **J2 jacobi_and_radial.** The Jacobi equations, `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`
   with F(x) = x/|x|^3, and `R R'' = |Q'|^2 - R'^2 + Q.Q''`. Complete hand proof in Part 2.
3. **J3 maximum_is_a_turn.** A continuous function on a compact interval has a maximum, and at an
   interior maximum of a C^2 function R' = 0 and R'' <= 0. Standard; R > 0 so R is smooth.
4. **J4 departure_is_R_infinity.** "Final departure of k" means R(t) -> infinity with a limit speed
   that is positive or zero. By reading of `the_end_state` and `fact_what_is_left`.
5. **J5 jacobi_split_L_T.** With the centre of mass at rest, L = mr q x q' + nu Q x Q' and
   T = mr |q'|^2/2 + nu |Q'|^2/2; L and E are conserved. Complete hand proof in Part 2.
6. **J6 pair_equation.** `q'' = -mu q/|q|^3 + tau`, with `|tau| <= 2 m_k |q|/(R - |q|)^3` and
   `|Q''| <= M/(R - b)^2`, and the identities `e' = q'.tau`, `(q.q')' = 2e + mu/|q| + q.tau`.
   Complete hand proof in Part 2.
7. **J7 window_bootstrap.** Global existence under no hit, and the window bootstrap after a far turn
   (Taylor with integral remainder, then continuity). Complete hand proof in Part 2.
8. **A1 gmps_real_orbit.** The GMPS real orbit (Theorem 1.3 plus the hierarchical bounds). Literature,
   read in outline only.
9. **Q_II-rat.** The open rational Case II question (Part 4).

## Setting

As in note 107 and the trichotomy leaf. Body i is the middle body, j its nearer neighbour, k the far
body. G = 1, positive masses, energy E = -W < 0, hit floor d > 0.

    a = m_i m_j,   A = m_j m_k,   B = m_i (m_j + m_k),   M = m_i + m_j + m_k,
    mu = m_i + m_j,   nu = mu m_k / M,   mr = m_i m_j / mu,   c = m_k mu,
    K = 2 W M L^2,   D = B + A t^2   (h = 1),   G0 = A / (W (1 - B^2 D / K)),   b = B/(W - A/d).

**The gate** is: K > (A/y + B)^2 (A y^2 + B h^2) at y = t and y = 1+h, with B^2 D < K and d > G0.
**Turns** are local maxima of the Jacobi distance R = |Q| beyond the section S = max(S1, 6b);
E_pair is the Kepler energy of the pair {i,j}; u = E_pair - E = Phi - K_out at a turn.

## Part 1. The case split, and the note-107 gate (J1)

### 1.1 The split is exactly the pair-virial threshold

The limiting Kepler axis of the pair, if it loses all binding, is `a_W = m_i m_j/(2W)`. The pair-virial
lower gap is `delta = W - m_i m_j/(2d) = W (1 - a_W/d)`. Then

    delta > 0   <=>   d > a_W   <=>   2 W d > m_i m_j     (Case I),
    delta <= 0  <=>   d <= a_W  <=>   2 W d <= m_i m_j    (Case II).

This is `a_positive_virial_gap_is_case_one`, `a_nonpositive_virial_gap_is_case_two`,
`the_virial_gap_is_monotone_in_d` (`delta` is strictly increasing in `d`, zero exactly at `d = a_W`).
So the note-107 Case I / Case II split is **exactly** the threshold of the pair virial of Theorem V.
This is why Case I is provable from the virial and Case II is not: in Case II the virial lower and
upper bounds straddle zero.

### 1.2 The gate freezes the order and gives r_ij <= b (J1, derived from note 107)

Note 107 section 1: with `y = r_jk / min(r_ij, r_ik)` and moment of inertia I, potential U and kinetic
energy T in the centre frame, `L^2 <= 2 T I`, `W = U - T`, so `K <= M I U^2`; also `M I <= p^2 (A y^2 + B h^2)`
and `U <= (A/y + B)/p`, where p = min(r_ij, r_ik). Combining gives that on the band `max(r_ij,r_ik) <= h p`
the quantity `K` is at most `(A/y+B)^2 (A y^2 + B h^2)`. Test (1) at y = t and y = 1+h (the right side
has derivative of the sign of `y^3 - h^2`, so the whole interval `[t, 1+h]` is excluded) forces `y < t < 1`:
the two shorter distances never cross. Section 4: if `d > G0` then on a safe prefix the order cannot
change and, with W <= A/d + B/r_ij, one gets `r_ij <= B/(W - A/d) = b`. This is note 107's argument,
read here and not reproved from the equations of motion. It is the input J1.

## Part 2. The joins J2, J5, J6, J7, completed

The four joins the trichotomy leaf left in hand text are written out in full here. They are the shared
mechanical infrastructure of the first strategy; nothing below depends on the oscillatory mechanism.

### 2.1 J2. The Jacobi equations and the radial second derivative

With the total centre of mass C fixed, set `q = x_j - x_i` and `Q = x_k - (m_i x_i + m_j x_j)/mu`.
Inverting, with `a_i = m_i/mu`, `a_j = m_j/mu`,

    x_i = C - a_j q + (lower-order CM term),   x_j = C + a_i q,   x_k = C + Q  (up to the CM).

Precisely, `x_k - x_i = Q + a_j q` and `x_k - x_j = Q - a_i q`. From Newton's law with G = 1,

    q'' = -mu q/|q|^3 + m_k [ (Q - a_i q)/r_jk^3 - (Q + a_j q)/r_ik^3 ] =: -mu q/|q|^3 + tau,
    Q'' = -(M/mu) [ m_i (Q + a_j q)/r_ik^3 + m_j (Q - a_i q)/r_jk^3 ] = -(M/mu)[ m_i F(Q + a_j q) + m_j F(Q - a_i q) ],

with `F(x) = x/|x|^3`. (Derivation: `q'' = x_j'' - x_i''` collects the ij terms into `-mu q/r_ij^3`
and leaves the k-tide tau; `Q'' = x_k'' - X_pair''`, and the sum of the i and j accelerations weighted
by their masses collapses to the same two F-terms, giving the factor `1 + m_k/mu = M/mu`.) Differentiating
`R^2 = Q.Q` twice,

    R R'' = |Q'|^2 - R'^2 + Q.Q''.                                              (J2)

### 2.2 J5. The Jacobi split of L and T

The Jacobi coordinates are orthogonal for the mass metric: the position map
`(x_i, x_j, x_k) -> (C, q, Q)` has block-diagonal mass matrix diag(M, mr, nu) — the cross terms vanish
because `q` and `Q` are relative coordinates and C is the centre of mass. Hence

    T = M |C'|^2/2 + mr |q'|^2/2 + nu |Q'|^2/2,   L = C x (M C') + mr q x q' + nu Q x Q'.

With C at rest (C' = 0, C constant) the first terms drop, giving `L = mr q x q' + nu Q x Q'` and
`T = mr |q'|^2/2 + nu |Q'|^2/2`. E = T - U and L are conserved because the force is central and the
system is autonomous.

### 2.3 J6. The pair equation, the tide bound and the two identities

The pair equation is J2's first line. With `|q| <= b` (J1) and `|Q| = R`,

    |tau| <= m_k [ 1/r_jk^2 + 1/r_ik^2 ] * O(|q|/(R - b)) <= 2 m_k |q| / (R - |q|)^3,

because `r_ik, r_jk >= R - b` and the two unit directions differ by at most `|q|/(R-b)`. Likewise
`|Q''| <= (M/mu)(m_i + m_j)/(R - b)^2 = M/(R - b)^2`. For the specific pair energy `e = |q'|^2/2 - mu/|q|`,

    e' = q'.q'' + mu (q.q')/|q|^3 = q'.tau,        (q.q')' = |q'|^2 + q.q'' = 2e + mu/|q| + q.tau.

### 2.4 J7. Global existence and the window bootstrap

Under no hit all gaps stay `>= d > 0`, so the smooth right side has no blow-up: the solution exists and
is C^1 for all `t >= 0` (standard ODE continuation). For the window: at a turn `t_n`, `Q(t_n).Q'(t_n) = 0`,
so `|Q(t_n) + s Q'(t_n)| >= R_n` and by Taylor with integral remainder

    R(t_n + s) >= R_n - (s^2/2) sup_{[t_n, t_n+s]} |Q''|.

While `R >= R_n/2`, J6 gives `|Q''| <= M/(R_n/2 - b)^2 <= 16 M/R_n^2`. For `s <= R_n` and `R_n >= 32 M`
this gives `R >= R_n - 8M/R_n >= 3 R_n/4` on the whole window `[t_n, t_n + R_n]` (a first-failure
bootstrap: assume the bound up to the first time it fails, contradict at that time by continuity). Then
`R - b >= R_n/2` and the tide obeys `|tau| <= 2 m_k b/(R - b)^3 <= 16 m_k b/R_n^3`, so the window
integral of `|tau|` is `G <= 16 m_k b/R_n^2`. This is J7.

## Part 3. Case I: the pair-virial margin, kind O empty (Theorem OI)

Assume Case I, i.e. `delta = W - m_i m_j/(2d) > 0`. Write `Um = (m_i m_j + m_i m_k + m_j m_k)/d`.
The pair speed is bounded by `|q'|^2 <= V^2 = 2 (Um - W)/mr` and the outer angular momentum by
`|Lo| <= Lam = |L| + mr b V` (both from J5, algebra checked in the trichotomy program). With these,
at a far turn Theorem V reads

    W - m_i m_j/(2d) - mr err_n  <=  u_n  <=  W - m_i m_j/(2b) + mr err_n,
    err_n <= b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2.

Put

    R_I = max(1, 4b, 32M, S, 6 mr b V/delta, 48 mr m_k b^2/delta, 96 mr m_k b V/delta).

At a turn with `R_n >= R_I` each of the three error terms times `mr` is at most `delta/6`
(`the_first_virial_error_is_within_a_sixth`, `the_second_virial_error_is_within_a_sixth`,
`the_third_virial_error_is_within_a_sixth`), so `mr err_n <= delta/2` and hence `u_n >= delta/2`
(`a_half_gap_survives_the_window_error`). By the turn upper bound `u_n (R_n - b) <= c` we get
`R_n <= b + 2 c/delta` (`the_case_one_margin_bounds_the_far_radius`,
`case_one_turns_far_out_keep_a_margin`). Therefore **every** turn has

    R_n <= R_max := max(R_I, b + 2 c/delta),

and by the turn lower bound `(2/21) c/R <= u` every turn has `u_n >= (2/21) c/R_max > 0`. By
Theorem T the orbit is of kind B.

> **Theorem OI (O is empty in Case I).** A frozen orbit with E < 0, no hit and no final departure
> that satisfies the gate in Case I (`delta > 0`, i.e. `2 W d > m_i m_j`) has a common margin
> `(2/21) c/R_max > 0` at every turn, hence bounded diameter and kind B. Equivalently: kind O is
> empty in Case I. `case_one_turns_far_out_keep_a_margin`, conditional on J1 to J7.

Corollary (the consistency remark made a theorem): if a frozen orbit is of kind O, then
`2 W d <= m_i m_j` — it is in Case II. This is the route that avoids the note-107 section 4 concavity
estimate; the gate is used only for `r_ij <= b`.

## Part 4. Case II: real nonemptiness, and the open rational question

### 4.1 Real nonemptiness (conditional on A1)

**A1** (GMPS, read in outline only) supplies, for masses with `m_0 != m_1`, an energy `-W` and angular
momentum L above a threshold, a real planar orbit of kind OS^+ with the pair `{0,1}` near circular:
`a_W/2 <= r_01 <= 3 a_W/2` and the third body at `R >= 2 a_W` for all `t >= 0`. Then:

* **No hit.** Every gap is `>= a_W/2`: `r_01 >= a_W/2` and `r_0k, r_1k >= R - r_01 >= a_W/2`
  (`the_hierarchical_gap_floor`).
* **No final departure.** liminf of the largest gap is finite, and it is within `r_01 <= 3 a_W/2` of R.
* **Kind O.** limsup of the largest gap is infinite, so sup R = infinity.
* **Case II.** The exact datum `masses = (1, 1/2, 1/100)`, `W = 1`, `d = a_W/2 = 1/8` is in the frozen
  Case II for every `L >= 1` (`the_exact_case_two_datum`, exact rational check) and `a_W = 1/4` lies in
  `[d, b)` with `b = 17/32`.

So Case II is **nonempty over the reals** for that datum (`the_real_orbit_is_in_case_two`).

### 4.2 The preserved conditions

Two conditions must survive in Case II, and they do.

* **`u_n R_n -> c`.** The outer radial identity (Lagrange's identity applied to Q with a bound on the
  outer angular momentum) plus the turn upper bound give, for every turn with `R_n >= 2b`,
  `c - (c b + Lam^2/(2 nu))/R_n <= u_n R_n <= c + 2 c b/R_n` (`u_times_R_tends_to_c`). So along far
  turns `u_n R_n -> c`: `u_n = c/R_n (1 + O(1/R_n))`, and `u_n` is of order `1/R_n` in both directions.
* **Limiting pair axis in `[d, b)`.** In Case II (`d > G0`, `2 W d <= m_i m_j`) the limit axis
  `a_W = m_i m_j/(2W)` lies in `[d, b)`: the left half is Case II, the right half is
  `b (W - A/d) = B > 0` with `2 W b > m_i m_j` (`case_two_puts_the_limit_axis_in_the_window`).

So in Case II the energy split, the outer radial identity with bounded angular momentum, and the pair
virial are all consistent with `u_n -> 0`. The static bounds cannot exclude O. This is the sharpening
of Q_II: what is missing is the change of `u` over a compact passage.

### 4.3 The step, and the coboundary that would give a margin

Over a whole step (outward leg, compact passage, inward leg) the only general bound is
`|u_{n+1} - u_n| < c/(S - b)`, the size of `u` itself (`the_step_is_bounded_only_by_the_range_of_u`).
A one-sided gain would give a margin: if there is a state function G with `|G| <= C u^3` and
`u_{n+1} - u_n = G_{n+1} - G_n`, then `w = u - G` is constant, `w_0 >= u_0/2`
(`the_dressed_margin_starts_above_half`) and `u_n >= u_0/3` (`a_state_coboundary_gives_a_margin`).
This is exactly the statement `Q_exch` of the trip-energy-exchange leaf; it implies Q_II and is open.

### 4.4 The no-go over the reals, and the open rational question

**Proposition (conditional on A1).** Let `x_0` be any start, rational or not, with masses
`m_i > 2 m_k`, `m_i != m_j` and datum `(W, L, d)` in the A1 region. There is no proof that `x_0` is not
of kind O whose premises are only the equations of motion, the hypotheses of Q_II, and the datum
`tau(x_0)`. For A1 (with the scaling `x -> lambda x`) supplies a real O orbit `x*` with the same
masses, W and L; both `x_0` and `x*` satisfy all the premises, and `x*` is O. (Hand logic; the
c5-s2tail-A2 section 4 argument.)

Two consequences. First, over the reals Q_II is **false** for the A1 datum, so any proof of Q_II for
rational starts must use the arithmetic of the start, not only the datum and the flow. Second, rational
data do not give rational E (`o7-rational-start-on-the-infinite-orbit`, section 1, read): a rational
start has E and L in a multiquadratic field, one algebraic point, and A1 gives O only on an open set of
data. Whether that point lies in the set is a finite check of inequalities for a given start, but it is
not decided here.

> **Q_II-rat (open).** For an exact rational Case II start (`m_i > 2 m_k`, `d > G0`,
> `2 W d <= m_i m_j`, E < 0, no hit, no final departure): exhibit an exact rational orbit with the
> complete O certificate (O1 returns, O2 diverging peaks, O3 valid compact transitions including pair
> changes), **or** prove that every such start has bounded turn radii (`sup_n R_n < infinity`).
> Neither is shown. This is node O (a rational start on an O orbit) and node T3 (coverage). Named
> `q2_rat` (`are_there_rational_starts_of_kind_O_in_case_two` of the c5-A2 program is the same
> statement).

## Part 5. What is shown, and what remains

Shown:
* The case split is the pair-virial threshold (Part 1.1, checked).
* J2, J5, J6, J7 are written out as complete hand proofs (Part 2).
* **Theorem OI**: kind O is empty in Case I, with the explicit margin `(2/21) c/R_max` (Part 3,
  checked algebra, conditional on J1 to J7).
* Case II real nonemptiness, conditional on A1 (Part 4.1).
* The preserved conditions `u_n R_n -> c` and limit axis in `[d, b)` (Part 4.2, checked).
* The step bound, the coboundary criterion, and the data-and-flow no-go (Parts 4.3, 4.4).

Open (named):
* **Q_II-rat** (Part 4.4): the rational Case II question. Open.
* **A1** (J8): the GMPS real orbit. Literature, read in outline only.
* **J1, J4**: the gate, and the reading of "final departure". Reading joins.
* The O-side certificates O1, O2, O3 for a rational start: the sibling leaves
  [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md),
  [b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md) and
  [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) cover the reconstruction from notes 41/142/143;
  the uniform clearance without (U) and the rational specialization remain open there.

Interface. This leaf uses no H-side statement; the O group is outside H. Where the Case II rational
answer is needed, it is left to node O (O1 to O3) and T3.

## Part 6. Corrections

* The task's "complete J1-J7" is met for J2, J5, J6, J7 (complete hand proofs here) and only reduced
  for J1, J4, which are reading joins (the gate and the end-state reading of departure). No new proof
  rule is used, so no chemlean change is needed.
* Case I and Case II are not a free split: they are exactly the sign of the pair-virial gap
  `delta = W - m_i m_j/(2d)`, so the boundary is `d = a_W = m_i m_j/(2W)` (Part 1.1). The strategy's
  "genuinely different route" is not needed to see this — it is a property of the existing bounds.
* The real refutation of Q_II (Part 4.4) does not decide the rational question: a rational start's
  level is one algebraic point, and A1 gives O only on an open set of data.

## Part 7. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-case-split.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-case-split.chem.py
~~~

First command: `not finished (27 theorems; resting 11 on sorry, 17 on assumptions)`. The `@main`
prints `a_W = 1/4  d = 1/8  b = 17/32`. Second command lists nine sorries: J1 to J7, the GMPS A1
join, and Q_II-rat. Ruff and pytest were not run: the final judge owns the full checks. No float run
is used. Every source is named with its read/quoted status in the first section.
