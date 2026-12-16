# b4-o-oscillatory-c10-caseii-interface: the S2 / Case II interface of the oscillatory question

Lemma **b4-o-oscillatory-c10-caseii-interface**. Serves group **o-oscillatory** (nodes O1, O2, O3
of [LEAF_B.md](../../LEAF_B.md), and the cross-node S2 / M2 interface). Inventory residuals covered:
**o-oscillatory-r51** (Q_II for rational starts), **o-oscillatory-r52** (A1, the GMPS real
oscillatory orbit meeting the Case II gate), **o-oscillatory-r53** (kind O empty in Case I).
Program: [b4-o-oscillatory-c10-caseii-interface.totum.py](b4-o-oscillatory-c10-caseii-interface.totum.py).

**Status: proved-conditional.** The lemma has three asks. (r53) **Case I is closed**: kind O is
empty in Case I, with the explicit margin `(2/21) c / R_max`, from the pair virial and the turn
criterion, conditional on the seven joins J1 to J7 (J1 and J4 are reading joins). (r52) **A1 is a
literature statement**, not proved here: it is stated exactly, its uniform floor is pinned to the
GMPS object **U** of the sibling c9 leaf, and every piece of its *algebra* is checked exactly; the
all-time gap floor on the GMPS invariant set is the one big unread join. (r51) **Q_II for rational
starts is open**: over the reals it is false conditional on A1, and no rational start is reached
either way. **New here** (Part 4.2): the **pinch**, two exact theorems showing the pair's own Kepler
axis at a far turn is `> a_W` and `-> a_W` at rate `1/R_n`, so the Case II limit axis `a_W` (which
lies in the admissible window `[d, b)`) is the pair axis itself — the precise reason no static
inequality
decides Case II. `strict_closed = false`; no node O1, O2 or O3 is closed.

**What changed from the previous attempt, and why.** (i) The previous A1(ii) used the free
constants `1/2, 3/2, 2`; A1(ii) is now the pinned GMPS object `U` (pair-size sandwich and far gap
with named constants, c9 leaf), which is the honest sub-source of the floor. (ii) The Case I
theorem is restated so that its mathematical core needs only `r_ij <= b` and the window joins;
J4 is needed *only* to translate the parent's wording "no final departure", and the core is stated
with `liminf R < infinity` directly. (iii) The pinch (Part 4.2) is new and is the sharpened
obstruction in place of the old "the virial cannot exclude O". No rational start is decided.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [note 107](../../notes/107-b-handover-gate.md), sections 1 to 5 | **read in full by the sibling leaf** `b4-o-oscillatory-real-case-split` this run. Used: the gate (1), eta, the absolute gap bound G0 (2), the freezing of the order and `r_ij <= b` (section 4). Not reopened line by line here. |
| [r2-g3-s2-caseII-restated-trichotomy.md](r2-g3-s2-caseII-restated-trichotomy.md) | **read in full.** Used: Theorem T, Theorem A (`u_n R_n -> c`), Theorem V (pair virial), section 8.3 (Case I, O empty), section 8.4 (Case II window), Q_II, the joins J1 to J7. |
| [c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md](c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md) | **read in full.** Used: the d-window algebra, the second exact datum, the J-G join, S-G/S-G2. |
| [c5-s2tail-A2-q2-is-false-over-the-reals.md](c5-s2tail-A2-q2-is-false-over-the-reals.md) | **read in full.** Used: the Case II window algebra, the first exact datum, the A1 construction, the no-go of section 4. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read in full.** The judge of the S2 core; confirms Q_II is open for rational starts. |
| [b4-o-oscillatory-c9-m1-interface.md](b4-o-oscillatory-c9-m1-interface.md) | **read in full.** Used: the pinned GMPS object **U** (U1 pair-size sandwich `c1 L0^2 <= rho~ <= c2 L0^2`, U2 far gap `|Q| >= 2 |q0-q1|`), which is the honest sub-source of A1(ii). |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) | **read** (sections 1 to 5). Used: the gate constants G0, b; L1 (`m_i > 2 m_k`); Case I vs Case II. |
| [r2-g3-s2-caseII-trip-energy-exchange.md](r2-g3-s2-caseII-trip-energy-exchange.md) | **read in full.** Used: the coboundary form G with `|G| <= C u^3` (its Theorem C). |
| [b4-o-oscillatory-c8-pi2-trichotomy.md](b4-o-oscillatory-c8-pi2-trichotomy.md) | **read in full.** Used: O is Pi-2 (Part 1), Chazy totality (Part 3), the non-wandering corollary (Part 4). The class-level structural facts are owned there, not repeated here. |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv 2207.14351 | **read in outline only** (abstract, intro, section 2), through the c5-s2tail-A and c9 leaves. Theorem 1.3 is the A1 existence join; the floor is pinned to U. GMPS Propositions 6.4, 6.5 and sections 7-13 are **not read**. Nothing rests on GMPS beyond the named sorry `a_1_gmps_real_orbit_exists`. |
| Zhao (CPAM), Fejoz (2002), Sitnikov, Alekseev, Moser, Llibre-Simo, Moeckel, Gorodetsky-Kaloshin | **quoted only** (from the GMPS introduction and the CORE/B-NONH notes). Nothing rests on them. |
| `the_end_state.totum.py`, `fact_what_is_left.totum.py` | **read by reading** (J4). Not reopened line by line here. |

No float run is used as proof. Every number in the program is an exact rational.

## Joins no program checks

Each is a named `sorry` in the program.

1. **J1 note_107_gate.** The gate (note 107 (1) at `y = t` and `y = 1+h`, with `B^2 D < K` and
   `d > G0`) freezes the order of `r_ij, r_ik` and gives `r_ij <= b = B/(W - A/d)`. Derived in the
   sibling leaf from note 107; not reproved from the equations of motion. **Reading join.**
2. **J2 jacobi_and_radial.** The Jacobi equations and `R R'' = |Q'|^2 - R'^2 + Q.Q''`. Complete
   hand proof in Part 2.1.
3. **J3 maximum_is_a_turn.** A continuous function on a compact interval has a maximum, and at an
   interior maximum of a C^2 function `R' = 0` and `R'' <= 0`. Elementary real analysis.
4. **J4 departure_is_R_infinity.** "Final departure of k" means `liminf R = infinity`. By reading
   of `the_end_state` and `fact_what_is_left`. Needed **only** to translate the parent's wording;
   Theorem OI and the Case II facts are stated with `liminf R < infinity` directly. **Reading join.**
5. **J5 jacobi_split_L_T.** With the centre of mass at rest, `L = mr q x q' + nu Q x Q'` and
   `T = mr |q'|^2/2 + nu |Q'|^2/2`; `L` and `E` are conserved. Complete hand proof in Part 2.2.
6. **J6 pair_equation.** `q'' = -mu q/|q|^3 + tau`, `|tau| <= 2 m_k |q|/(R - |q|)^3`,
   `|Q''| <= M/(R - b)^2`, and the identities `e' = q'.tau`, `(q.q')' = 2e + mu/|q| + q.tau`.
   Complete hand proof in Part 2.3.
7. **J7 window_bootstrap.** Global existence under no hit, and the window bootstrap after a far
   turn (Taylor with integral remainder, then continuity). Complete hand proof in Part 2.4.
8. **A1 gmps_real_orbit** (r52). The GMPS real orbit (Theorem 1.3 plus the uniform floor, pinned to
   the c9 object U). Literature, read in outline only. Part 4.1.
9. **J_LOG no_proof_from_data_and_flow.** The c5-A2 section 4 no-go. Hand logic, Part 5.
10. **Q_II-rat** (r51). The open rational Case II question. Part 5.

## Setting

As in note 107 and the trichotomy leaf. Body i is the middle body, j its nearer neighbour, k the far
body. `G = 1`, positive masses, energy `E = -W < 0`, hit floor `d > 0`.

    a = m_i m_j,   A = m_j m_k,   B = m_i (m_j + m_k),   M = m_i + m_j + m_k,
    mu = m_i + m_j,   nu = mu m_k / M,   mr = m_i m_j / mu,   c = m_k mu,
    K = 2 W M L^2,   D = B + A t^2  (h = 1),   G0 = A / (W (1 - B^2 D / K)),   b = B/(W - A/d).

**The gate** is: `K > (A/y + B)^2 (A y^2 + B h^2)` at `y = t` and `y = 1+h`, with `B^2 D < K` and
`d > G0`. **Turns** are local maxima of the Jacobi distance `R = |Q|` beyond the section
`S = max(S1, 6b)`; `E_pair` is the Kepler energy of the pair `{i,j}`; `u = E_pair - E = Phi - K_out`
at a turn. `a_W = m_i m_j/(2W)` is the limiting pair axis. **Case I** is `delta = W - m_i m_j/(2d) > 0`;
**Case II** is `delta <= 0`.

## Part 1. The case split is the pair-virial threshold (r53 boundary)

The pair-virial lower gap is `delta = W - m_i m_j/(2d) = W (1 - a_W/d)`. Then

    delta > 0   <=>   d > a_W   <=>   2 W d > m_i m_j      (Case I),
    delta <= 0  <=>   d <= a_W  <=>   2 W d <= m_i m_j     (Case II).

This is `a_positive_virial_gap_is_case_one`, `a_nonpositive_virial_gap_is_case_two`,
`the_virial_gap_is_monotone_in_d` (`delta` strictly increasing in `d`, zero exactly at `d = a_W`).
So the note-107 Case I / Case II split is **exactly** the threshold of the pair virial: in Case I
the virial lower and upper bounds have a positive gap; in Case II they straddle zero. This is why
Case I is provable from the virial and Case II is not. This is the r53 boundary and it is exact.

## Part 2. The joins J2, J5, J6, J7, written out

The mechanical infrastructure. Nothing below depends on the oscillatory mechanism.

### 2.1 J2. The Jacobi equations and the radial second derivative

With the total centre of mass `C` fixed, set `q = x_j - x_i` and `Q = x_k - (m_i x_i + m_j x_j)/mu`.
Inverting, with `a_i = m_i/mu`, `a_j = m_j/mu`, one has `x_k - x_i = Q + a_j q` and
`x_k - x_j = Q - a_i q`. From Newton's law with `G = 1`,

    q'' = -mu q/|q|^3 + m_k [ (Q - a_i q)/r_jk^3 - (Q + a_j q)/r_ik^3 ] =: -mu q/|q|^3 + tau,
    Q'' = -(M/mu) [ m_i F(Q + a_j q) + m_j F(Q - a_i q) ],   F(x) = x/|x|^3.

Differentiating `R^2 = Q.Q` twice, `R R'' = |Q'|^2 - R'^2 + Q.Q''`. (J2)

### 2.2 J5. The Jacobi split of L and T

The position map `(x_i, x_j, x_k) -> (C, q, Q)` has block-diagonal mass matrix `diag(M, mr, nu)`
(the cross terms vanish because `q` and `Q` are relative coordinates and `C` is the centre of mass).
Hence `T = M |C'|^2/2 + mr |q'|^2/2 + nu |Q'|^2/2` and `L = C x (M C') + mr q x q' + nu Q x Q'`. With
`C` at rest the first terms drop, giving `L = mr q x q' + nu Q x Q'`, `T = mr |q'|^2/2 + nu |Q'|^2/2`.
`E = T - U` and `L` are conserved because the force is central and the system autonomous.

### 2.3 J6. The pair equation, the tide bound and the two identities

The pair equation is J2's first line. With `|q| <= b` (J1) and `|Q| = R`,

    |tau| <= m_k [ 1/r_jk^2 + 1/r_ik^2 ] * O(|q|/(R - b)) <= 2 m_k |q| / (R - |q|)^3,

because `r_ik, r_jk >= R - b` and the two unit directions differ by at most `|q|/(R-b)`. Likewise
`|Q''| <= (M/mu)(m_i + m_j)/(R - b)^2 = M/(R - b)^2`. For the pair energy `e = |q'|^2/2 - mu/|q|`,

    e' = q'.q'' + mu (q.q')/|q|^3 = q'.tau,        (q.q')' = |q'|^2 + q.q'' = 2e + mu/|q| + q.tau.

### 2.4 J7. Global existence and the window bootstrap

Under no hit all gaps stay `>= d > 0`, so the smooth right side has no blow-up: the solution exists
and is `C^1` for all `t >= 0`. At a turn `t_n`, `Q(t_n).Q'(t_n) = 0`, so `|Q(t_n) + s Q'(t_n)| >= R_n`
and by Taylor with integral remainder `R(t_n + s) >= R_n - (s^2/2) sup |Q''|`. While `R >= R_n/2`,
J6 gives `|Q''| <= M/(R_n/2 - b)^2 <= 16 M/R_n^2`. For `s <= R_n` and `R_n >= 32 M` this gives
`R >= 3 R_n/4` on the whole window (a first-failure bootstrap). Then `R - b >= R_n/2` and
`|tau| <= 2 m_k b/(R - b)^3 <= 16 m_k b/R_n^3`, so the window integral of `|tau|` obeys
`G <= 16 m_k b/R_n^2`. This is J7.

## Part 3. Case I: the pair-virial margin, kind O empty (r53)

Assume Case I, `delta = W - m_i m_j/(2d) > 0`. Write `Um = (m_i m_j + m_i m_k + m_j m_k)/d`. The
pair speed is bounded by `|q'|^2 <= V^2 = 2 (Um - W)/mr` and the outer angular momentum by
`|Lo| <= Lam = |L| + mr b V` (both from J5, algebra checked in the trichotomy program). At a far
turn Theorem V reads

    W - m_i m_j/(2d) - mr err_n  <=  u_n  <=  W - m_i m_j/(2b) + mr err_n,
    err_n <= b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2.

Put `R_I = max(1, 4b, 32M, S, 6 mr b V/delta, 48 mr m_k b^2/delta, 96 mr m_k b V/delta)`. At a turn
with `R_n >= R_I` each of the three error terms times `mr` is at most `delta/6`
(`the_first_virial_error_is_within_a_sixth`, `...second...`, `...third...`), so `mr err_n <= delta/2`
and hence `u_n >= delta/2` (`a_half_gap_survives_the_window_error`). By the turn upper bound
`u_n (R_n - b) <= c` we get `R_n <= b + 2 c/delta` (`the_case_one_margin_bounds_the_far_radius`).

> **Theorem OI (O is empty in Case I).** A frozen orbit (`r_ij <= b` on every safe prefix, J1) with
> `E = -W < 0`, no hit, and `liminf R < infinity`, in Case I (`delta > 0`), has every turn
> `R_n <= R_max := max(R_I, b + 2 c/delta)`, and by the turn lower bound `(2/21) c/R <= u`
> (`the_turn_lower_bound_is_positive`) every turn has `u_n >= (2/21) c/R_max > 0`. Hence
> `sup R < infinity` and the orbit is of kind B. Equivalently: kind O is empty in Case I.
> `case_one_turns_far_out_keep_a_margin`, conditional on J1 to J7.

**Dependency, made minimal.** The mathematical core of Theorem OI uses only: J1 for `r_ij <= b`,
J2 and J5 for the turn upper bound `u_n (R_n - b) <= c` and the lower bound `(2/21) c/R <= u`, J3
for "a maximum is a turn", J6 and J7 for the window `err_n`. It does **not** use the gate
inequalities beyond `r_ij <= b`. The step from "every turn `R_n <= R_max`" to "`sup R < infinity`"
uses J3 and `liminf R < infinity` (not `R -> infinity`); J4 enters only to read the parent's phrase
"no final departure" as `liminf R < infinity`. So J4 is a parent-facing translation, not a step of
the dynamics. The case split is exactly Part 1.

Corollary (the consistency remark made a theorem): if a frozen orbit is of kind O, then
`2 W d <= m_i m_j` — it is in Case II. This route avoids the note-107 section 4 concavity estimate;
the gate is used only for `r_ij <= b`.

## Part 4. Case II: the static facts, the pinch, and A1 (r52)

### 4.1 The static facts

The outer radial identity (Lagrange's identity applied to `Q`, with a bounded outer angular
momentum) plus the turn upper bound give, for every turn with `R_n >= 2b`,
`c - (c b + Lam^2/(2 nu))/R_n <= u_n R_n <= c + 2 c b/R_n` (`u_times_R_tends_to_c`). So along far
turns `u_n R_n -> c` at rate `1/R_n`: `u_n = c/R_n (1 + O(1/R_n))`, of order `1/R_n` in both
directions. In Case II (`d > G0`, `2 W d <= m_i m_j`) the limit axis `a_W = m_i m_j/(2W)` lies in
`[d, b)` (`case_two_puts_the_limit_axis_in_the_window`): the left half is Case II, the right half is
`b (W - A/d) = B > 0` with `2 W b > m_i m_j`. Over a whole step the only general bound is
`|u_{n+1} - u_n| < c/(S - b)` (`the_step_is_bounded_only_by_the_range_of_u`). A one-sided gain would
give a margin: if there is a state function `G` with `|G| <= C u^3` and `u_{n+1} - u_n = G_{n+1} - G_n`,
then `w = u - G` is constant, `w_0 >= u_0/2` (`the_dressed_margin_starts_above_half`) and
`u_n >= u_0/3` (`a_state_coboundary_gives_a_margin`). This is exactly `Q_exch` of the
trip-energy-exchange leaf; it implies Q_II and is open.

### 4.2 The pinch (new)

At a far turn the margin is positive and small: `0 < u_n < W` once `R_n > b + c/W`. The pair's **own**
Kepler axis is `a_p(t_n) = m_i m_j/(2 (W - u_n))`, because `u_n = W + mr e(t_n)` and
`e(t_n) = -mu/(2 a_p)`. Two exact facts (program, no sorry):

> **Pinch (i).** `the_pair_axis_exceeds_the_limit_axis`: `0 < u_n < W` gives `a_p > a_W`. In Case II
> `d <= a_W`, so at a far turn the pair's Kepler axis is strictly above `a_W >= d`: the pair is a
> near-Kepler orbit of axis `a_p in (a_W, ...)`, i.e. of axis at least the hit floor `d`.

> **Pinch (ii).** `the_pair_axis_is_pinned_to_the_limit_axis`: `u_n R_n = c + O(1/R_n)` (4.1) gives
> `u_n = c/R_n + s_n` with `|s_n| <= K_A/R_n^2` (`K_A = max(c b + Lam^2/(2 nu), 2 c b)`); with
> `R_n >= max(1, K_A)` and `u_n <= W/2`, one has `a_p - a_W <= 2 a_W (c + K_A)/(W R_n)`. So
> `a_p -> a_W` at rate `1/R_n`.

**Why this is the obstruction.** In Case II the pair axis at far turns is pinned to `a_W`, and `a_W`
lies in the allowed window `[d, b)` (Part 4.1: `d <= a_W < b`). So the state at a far turn is
consistent with a near-circular pair of axis `a_W >= d` (every gap `>= d` when the eccentricity is
small) and a far body at rest at infinity — the limit object the trichotomy leaf described. The
outer binding `u_n R_n -> c` (4.1) and the pair axis `a_p -> a_W` (pinch) are two faces of one fact,
both available from the state at the turn. Any inequality that could force a margin would have to
beat the pinch, i.e. produce a second-order (not `O(1/R_n)`) separation of `a_p` from `a_W`, or a
bound on how `a_p` moves from one turn to the next — exactly the missing Q_exch of 4.1. This is the
sharpened form of "the static bounds cannot exclude O": it is not only that they fail, it is that the
two static quantities are *tied*, at rate `1/R_n`, to the same threshold `a_W` that already sits in
the admissible window `[d, b)`.

### 4.3 A1, stated exactly (r52)

> **A1.** Let the masses be positive with `m_0 != m_1`, `G = 1`.
> **(i)** At negative energy `-W` and total angular momentum `L` above a threshold, there is a real
> planar orbit of kind `OS^+` in the sense of Chazy: `limsup` of the largest gap is infinite and
> `liminf` is finite. (GMPS 2022 Theorem 1.3 with `X = Y = OS`; the scaling `x -> lambda x` moves
> `W`, so (i) at one `W` gives it at every `W > 0` with the threshold scaled.)
> **(ii)** On that orbit, for all `t >= 0`, with `a = a_W`: `a/2 <= r_01 <= 3 a/2` and `R >= 2 a`
> (whence, since `r_ik, r_jk >= R - r_01`, every gap is `>= a/2`).

(i) is the content of Theorem 1.3. (ii) is the uniform hierarchy: the pair is a near-circle of axis
`a` (so `r_01 in [a/2, 3a/2]`), and the far body is on a near-parabola arbitrarily large compared
with the circle (so `R >= 2a`). **The honest sub-source of (ii)** is the GMPS object **U** of the c9
leaf: `U1` (the pair-size sandwich `c1 L0^2 <= rho~ <= c2 L0^2`, constants named) gives `r_01` a
positive floor and a bound; `U2` (`|Q| >= 2 |q0 - q1|`, from the near-parabolic periapsis
`r_p = G^2/(2 mu)`) gives `R >= 2 r_01`. So (ii) is `U1 + U2` with the constants of the c9 leaf,
not the free constants `1/2, 3/2, 2` of the previous attempt. The named failing pieces are **S-G**
(the uniform-in-time gap floor, GMPS Props 6.4, 6.5 and the return map, unread) and **S-G2** (the
explicit closest-approach bound, i.e. U2's periapsis estimate). If (ii) fails, the construction
fails at Part 4.4.

### 4.4 The real refutation of Q_II (conditional on A1)

Take masses `(1, 1/2, 1/100)`, `W = 1`, `d = a_W/2 = 1/8`, `t = 1/2`. Then `a_W = 1/4`, `A = 1/200`,
`B = 51/100`, `b = B/(W - A/d) = 17/32`, and `d <= a_W < b` with `3 a_W/2 = 3/8 <= b`
(`the_exact_case_two_datum`, `the_limit_axis_sits_in_the_window`, exact). By A1(i) there is a real
orbit `x*` of kind `OS^+` with this pair; rescale so `W = 1`. Using A1(ii) = `U1 + U2`: every gap is
`>= a_W/2 = d` (`the_hierarchical_gap_floor`), so no hit; `liminf` of the largest gap is finite, so
no final departure; `limsup` is infinite, so `sup R = infinity` and the orbit is of kind O; and the
datum is in the frozen Case II for every `L >= 1`. So `x*` meets every hypothesis of Q_II with
`sup R = infinity` (`the_real_orbit_is_in_case_two`). **Q_II is false over the reals for this datum,
if A1 holds.** A second window, masses `(2, 1, 1/2)`, `W = 1`, `d = 7/10`, is checked exactly
(`a_second_exact_datum_is_nonempty`); the masses can be changed to any `m_i > 2 m_k`, `m_i != m_j`
with `L` large enough.

Two cautions, unchanged. **Rational data do not give rational `E`**: a rational start has `E` and `L`
in a multiquadratic field, one algebraic point, and A1 gives O only on an open set of data; whether
that point lies in the set is a finite check of inequalities for a given start, not decided here.
And A1 is a statement about a set `X` (a Cantor set times a circle) that may hold no rational point
at all.

## Part 5. The no-go, and the open rational question Q_II-rat (r51)

**Proposition (conditional on A1; J_LOG).** Let `x_0` be any start with masses `m_i > 2 m_k`,
`m_i != m_j` and datum `(W, L, d)` in the A1 region. There is no proof that `x_0` is not of kind O
whose premises are only the equations of motion, the hypotheses of Q_II, and the datum `tau(x_0)`
(`no_proof_uses_only_the_data_and_the_flow`). For A1 (with the scaling) supplies a real O orbit `x*`
with the same masses, `W` and `L`; both `x_0` and `x*` satisfy all the premises, and `x*` is O. So
any proof of Q_II for rational starts must use the arithmetic of the start, not only the datum and
the flow. (This is the c5-A2 section 4 logic; c8 owns the class-level statement that O is Pi-2 and
that this does not decide Sigma-1.)

> **Q_II-rat (open).** For an exact rational Case II start (`m_i > 2 m_k`, `d > G0`,
> `2 W d <= m_i m_j`, `E < 0`, no hit, no final departure): exhibit an exact rational orbit with the
> complete O certificate (O1 returns, O2 diverging peaks, O3 valid compact transitions including pair
> changes), **or** prove that every such start has bounded turn radii (`sup_n R_n < infinity`).
> Neither is shown. Named `q2_rat` (`are_there_rational_starts_of_kind_O_in_case_two` of the c5-A2
> program is the same statement).

This is node O (a rational start on an O orbit) and node T3 (coverage). The over-the-reals
refutation of Part 4.4 does not touch it: a rational start's level is one algebraic point, and A1
gives O only on an open set of data. Nothing here decides any rational start.

## Part 6. The interfaces, stated exactly

**M1 interface (left to the H fleet).** M1 for one orbit of the frozen pair is exactly
`sup_n R_n < infinity`: the turn identity `R_n u_n <= B` (a fixed `B`) makes a positive margin
`u_n >= m` equivalent to `R_n <= B/m`, and unbounded radii force `u_n -> 0`. The H fleet owns the
bounded-diameter branch; this file owns the fixed-pair `OS^+` branch (A1) and adds no assumption to
D. Where an outside-H theorem needs H, only this interface is used; H itself is not touched here and
no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file is edited.

**S2 / Case II interface.** S2 receives an admitted inward crossing and must return a finite
certificate of (a) every gap `>= d` until the next launch with the launch admitted, or (b) no later
launch with every gap `>= d` for all time. The Case II content is Q_II-rat: the two outcomes are
exactly "an O certificate for a rational start" (node O) and "a proof of `sup_n R_n < infinity` for
every rational Case II start". This file settles the Case I half (Theorem OI) and states the Case II
half as `q2_rat`, with the pinch (4.2) as the precise obstruction.

## Part 7. What is shown, and what remains

Shown (checked algebra, exact rational):
* The case split is the pair-virial threshold (Part 1).
* J2, J5, J6, J7 written out as complete hand proofs (Part 2).
* **Theorem OI**: kind O is empty in Case I, with the explicit margin `(2/21) c/R_max` (Part 3),
  conditional on J1 to J7; the mathematical core uses only `r_ij <= b` and the window joins.
* The Case II static facts: `u_n R_n -> c`, `a_W in [d, b)`, the step bound, the coboundary
  criterion (Part 4.1).
* **The pinch (new)**: `a_p > a_W` and `a_p -> a_W` at rate `1/R_n` (Part 4.2) — the pair axis at a
  far turn is pinned to the Case II limit axis `a_W in [d, b)`.
* The two exact rational instances and the `b`-consistency of the A1 bound (Part 4.4).
* The M1 and S2/Case II interfaces stated exactly (Part 6).

Open (named):
* **Q_II-rat** (r51, `q2_rat`, Part 5): the rational Case II question. Open.
* **A1** (r52, `a_1_gmps_real_orbit_exists`, Part 4.3): the GMPS real orbit. Literature, read in
  outline only; `U1 + U2` (c9) is the sub-source, S-G and S-G2 the missing pieces.
* **J1, J4**: the gate, and the reading of "final departure". Reading joins.
* The O-side certificates O1, O2, O3 for a rational start: the sibling leaves
  [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md),
  [b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md) and
  [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) cover the reconstruction from notes
  41/142/143; the uniform clearance without (U) and the rational specialization remain open there.

Corrections to the task text:
* The three asks are not independent: the case split is the sign of the pair-virial gap
  `delta = W - m_i m_j/(2d)`, so Case I and Case II are separated by `d = a_W` and nothing else
  (Part 1).
* "Prove A1" cannot be more than a statement of it here: A1 is GMPS Theorem 1.3 plus a
  uniform-in-time floor; the floor is the c9 object U. The algebra of its window is checked; the
  dynamics is not.
* "Decide Q_II" is two problems: over the reals it is false conditional on A1 (Part 4.4); for
  rational starts it is open (Part 5). No rational start is reached either way.

## Part 8. Checks

~~~sh
uv run totum three_bodies/leaves/b4-o-oscillatory-c10-caseii-interface.totum.py
uv run totum --sorries three_bodies/leaves/b4-o-oscillatory-c10-caseii-interface.totum.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-c10-caseii-interface.totum.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c10-caseii-interface.totum.py
~~~

First command: `not finished (33 theorems; resting 12 on sorry, 20 on assumptions)`. The `@main`
prints `a_W = 1/4  d = 1/8  b = 17/32` then the Case I / Case II / rational status line. Second
command lists ten sorry sites: J1 to J7, the GMPS A1 join, the data-and-flow no-go
(`no_proof_uses_only_the_data_and_the_flow`), and the open `q2_rat`. Ruff: all checks passed.
Ruff format: already formatted. The full test suite and `--sorries` on `general_theorem.totum.py`
belong to the final judge. No float run is used. Every source is named with its read/quoted status
in the first section. Only this file and its program were edited.
