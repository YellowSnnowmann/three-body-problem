# b4-m2-transfers-b2-frozen-split: the frozen-gate split, and the exact reach of the note-107 method

Group `m2-transfers`, residual **m2-transfers-r3**. Serves node M2 (changes of the nearest pair) of
[LEAF_B.md](../../LEAF_B.md). Kind: reduction. Program:
[b4-m2-transfers-b2-frozen-split.chem.py](b4-m2-transfers-b2-frozen-split.chem.py).

**Status: reduced.** The frozen-gate split is proved, conditional on the named hand joins below. It
splits M2 when `d > G0` and the order of `r_ij, r_ik` is frozen:

* **Case I** (`2 W d > m_i m_j`) gives a finite diameter (note 107 section 4). The pair `{i,j}` is
  then the nearest at every far turn, so **M2 has no change to carry and reduces to M1 for the fixed
  pair**. The far-turn common margin is supplied by the bounded turn sandwich; M1's re-entry and
  next-launch propagation stays open.
* **Case II** (`2 W d <= m_i m_j`) gives **no** diameter bound from the frozen data: an exact
  rational start (section 4) stays frozen for all time and escapes. So the gate's conclusion ("the
  pair stays frozen") is not a boundedness statement; for a frozen Case II orbit with no final
  departure the question is **exactly Q_II** (section 5), which is open.
* M2 is vacuous only **above the section `max(S1, 3b)`** (section 6); compact pair changes below it
  belong to S2 and M1's re-entry, not to M2.

**New here (sections 2, 3, 5).** (a) The comparison constant `H(R0)` of the note-107 / note-92
concavity estimate is at most `2 delta`, so it is **nonpositive for every `R0` in Case II**; and it
can be made positive in Case I. The split `2 W d > m_i m_j` is therefore exactly the boundary of that
method, not a convenience: **no diameter bound can come from the concavity estimate in Case II**.
This is machine-checked for all masses, and it is the precise sense in which Case II is the hard case.
(b) L1 (`m_i > 2 m_k` in Case II) and every number of the escaping start and its bootstrap are
machine-checked; the escaping bootstrap is re-walked step by step rather than cited.

This file **supersedes** the frozen-split coverage of
[m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) for residual `m2-transfers-r3`; it does not
edit it. It proves no new existence of a bounded Case II orbit and decides no rational start.
`strict_closed = false`: three joins are hand proofs in read sources (J1, J2, J3), one is a reading of
a proved sibling (J4), one is a routing reading (J5), and Q_II (with M1) is open.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md`, sections 1, 2, 4 | **read in full.** The gate (1), the width `b`, `d > G0` giving `dW > A`, the section 4 concavity estimate and its constant `H`. |
| `three_bodies/leaves/m2-frozen-reduces-to-M1.md`, sections 1 to 7 | **read in full.** The Case I/II split, L1, the exact escaping start and its bootstrap, the compact-change remark. |
| `three_bodies/leaves/r2-g3-s2-caseII-restated-trichotomy.md`, sections 1, 8.3, 8.4, 8.5 | **read.** The section correction `max(S1, 6b)`, Corollary O-II (Case I excludes kind O), the case-II limit-axis window `[d, b)`, the sharpened Q_II. |
| `three_bodies/leaves/b4-m2-transfers-all-pair-trichotomy.md` | **read.** Theorem T / Lemma B4: a common turn margin iff `sup_n R_n < infinity`. |
| `three_bodies/leaves/b4-m2-transfers-case-two-exchange-decision.md`, `...-b1-carry-iff-diameter.md` | **read at head and status.** The same residual r3 by a new-math route, and `MAC <=> BR <=> bounded diameter`; used only as a cross-check, nothing new rests on them. |
| `three_bodies/leaves/b4-m2-transfers-a1-turn-sandwich.md`, `...-b5-interface-completion.md` | **read at head and status.** The turn sandwich and the `MG <=> BR <=> bounded diameter` equivalence. |
| `three_bodies/leaves/m2-gate-exact-decision.md`, `m2-turn-margin-formula.md` | **read in part.** The gate formula `G0`; the turn sandwich form. Nothing here rests on a step not re-derived or named. |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | **read.** |
| `CORE-c2-m1.md`, `CORE-c5-s2tail.md` | **read.** M1 outside the band is open; the tail decision is open. |
| Note 92, GMPS, the O literature (Sitnikov, Chazy, Alekseev, Llibre-Simo), notes 183, 184 | **quoted through the sources above only, not read. Nothing here rests on them.** Subtree H is untouched. |

No outside paper is used. Every number below is exact (`Fraction`); the printed decimals are for
reading only. No float run is used.

## Joins that no program checks

1. **J1. The gate freezes the order and gives `dW > A`.** Note 107 sections 1 and 2 (read in full):
   with `d > G0` the order of `r_ij` and `r_ik` never changes on a safe prefix, and `dW > A` with
   `A = m_j m_k`. Program `the_gate_freezes_the_order` (a named `sorry`).
2. **J2. The Case I concavity diameter bound.** Note 107 section 4 (read in full): with the width `b`
   and `2Wd > m_i m_j`, the note 92 concavity estimate bounds the diameter on the whole safe prefix.
   Program `the_case_one_concavity_diameter_bound` (a named `sorry`). Section 3 restates the
   argument and proves the constant `H` is positive exactly in Case I.
3. **J3. The escaping bootstrap.** `m2-frozen-reduces-to-M1.md` section 5 (read in full): for the
   explicit start of section 4, the motion exists for all time, `d* < |q| < rho`,
   `R >= 1 + 3t/2`, so the diameter is unbounded. The analysis (Jacobi equations, tide bound, radial
   identity, continuity) is a hand proof written there; every step is re-walked and every number
   re-checked here. Program `the_bootstrap_for_the_escaping_start` (a named `sorry`).
4. **J4. The turn trichotomy.** `b4-m2-transfers-all-pair-trichotomy.md` (read): under NOHIT and NFD
   with the nearest pair free to change, a common turn margin `u_n >= u* > 0` holds iff
   `sup_n R_n < infinity`; bounded turn radii is the same as bounded diameter. Program
   `the_rmax_margin_iff_bounded` (a named `sorry`).
5. **J5. The section and the routing of compact changes.** That a larger section `max(S1, 3b)`, and
   the still larger `max(S1, 6b)` used for the margin remark, are allowed in `the_end_state` (its
   proof uses only that `S1` is large enough; the same correction is stated in
   `r2-g3-s2-caseII-restated-trichotomy.md` section 1, read), and that a compact
   moment with `jk` nearest (`R <= 2b`) belongs to S2 and M1's re-entry, not to a change of inner
   pair between trips. By reading of `the_end_state` and `m2-frozen-reduces-to-M1.md` section 3.
   The arithmetic `R <= 2b` is checked; the routing is a reading.
6. **J6. The energy split.** `E = E_pair + nu |Q'|^2/2 - Phi`, so `E - E_pair <= 0` and hence
   `U = -E + T >= W = -E`. Textbook; used only to turn `W <= U` into the width bound. Hand.
7. **J-arch. The archimedean step.** In Case I there is `T > 0` with `delta T^3 > P T^2 + n1 c b^2`
   (a cubic beats a quadratic). Hand; used in `a_large_turn_radius_makes_the_concavity_constant_positive`.

The program checks: the reciprocal monotonicity; the interaction decomposition
`U <= A/d + B/r_ij`; the width `r_ij <= b`; the Case I/II sign equivalence to `delta > 0`; the
limit axis `d <= a_W < b`; the L1 inequality `m_i > 2 m_k` in Case II; the concavity constant
`H <= 2 delta`, hence `H <= 0` in Case II; the Case I positivity of `H` from a large `R0`; the
nearest-pair arithmetic beyond `2b` and beyond `3b`; the compact bound `R <= 2b`; and all exact
numbers of the escaping start and its bootstrap. It does **not** check J1, J2, J3, J4, J5, J6,
J-arch (hand or reading).

## 1. Setting

`G = 1`, masses `m_i, m_j, m_k > 0`, centre of mass at rest, energy `E = -W < 0`, a hit floor `d > 0`
with **NOHIT(d)**: every gap is `>= d` for all `t`. Body `i` is the middle body, `j` its nearer
neighbour, `k` the far body. Jacobi coordinates

    q = x_j - x_i,   r = |q| = r_ij,   Q = x_k - (m_i x_i + m_j x_j)/mu,   R = |Q|,
    mu = m_i + m_j,   M = mu + m_k,   nu = mu m_k / M.

The masses and energy factors of note 107:

    a = m_i m_j,   A = m_j m_k,   B = m_i (m_j + m_k),   K = 2 W M L^2,
    D = B + A t^2 (h = 1),   G0 = A / (W (1 - B^2 D / K)),   b = B / (W - A/d).

**Frozen hypothesis.** `d > G0`, and the order of `r_ij` and `r_ik` is frozen on the safe prefix; by
J1 this is the gate's conclusion, and it gives `dW > A`, i.e. `W > A/d > 0`. So `b > 0`.

**Case I** is `2 W d > m_i m_j`. **Case II** is `2 W d <= m_i m_j`. Put

    delta = W - m_i m_j/(2d),   a_W = m_i m_j/(2W).

## 2. The frozen order gives the width `b`

> **Lemma 2.1.** Under NOHIT, the frozen order, and `d > G0`, the pair width satisfies
> `r_ij <= b = B/(W - A/d)`.

*Proof.* `T >= 0` gives `U >= W` (J6). By NOHIT, `r_jk >= d`; by the frozen order, `r_ik >= r_ij`.
Hence

    U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk
      <= m_i m_j/r_ij + m_i m_k/r_ij + m_j m_k/d = B/r_ij + A/d.

So `W <= A/d + B/r_ij`. With `W > A/d` (J1) the excess is positive, and `r_ij <= B/(W - A/d) = b`.
QED

Program: `the_reciprocal_falls_with_distance`,
`the_interaction_is_at_most_A_over_d_plus_B_over_r`, `a_positive_excess_gives_the_width_b`,
`the_frozen_order_bounds_the_pair_by_b`.

This bound is independent of Case I or II: it uses only the frozen order, the floor `d`, and the gate.
It is the first half of the task's "Case I gives `r_ij <= b`", but it is in fact a frozen-case fact.

> **Lemma 2.2 (L1, machine-checked).** Under the gate, `dW > A = m_j m_k`. With `2 W d <= m_i m_j`
> this gives `2 m_j m_k < m_i m_j`, so `m_i > 2 m_k`: in Case II the middle body is more than twice
> the far body. Hence whenever `m_i <= 2 m_k` a frozen input is in Case I and has a diameter bound.

*Proof.* `2 m_j m_k < 2 W d <= m_i m_j`, then divide by `m_j > 0`. QED. Program:
`case_two_needs_a_heavy_middle_body`. This machine-checks the L1 step the m2 leaf cited.

## 3. The note-107 concavity constant is positive exactly in Case I

Note 107 section 4 bounds the diameter with the concavity estimate of note 92. Its comparison
constant (note 107 section 4) is

    H(R0) = 2W - a/d - 2P/(R0-b) - 2 n1 c b^2/(R0-b)^3,
    a = m_i m_j,   P = (m_i + m_j) m_k,   n1 = a/(m_i + m_j),   c = m_k.

The estimate needs `R0 > b` with `H(R0) > 0`.

> **Lemma 3.1 (machine-checked).** For `R0 > b` and `P, n1, c > 0`, `H(R0) < 2W - a/d = 2 delta`. In
> Case II (`2 W d <= a`) this is `<= 0`. So `H(R0) <= 0` for **every** `R0 > b` in Case II.

*Proof.* The last two terms of `H` are strictly positive, so `H(R0) < 2W - a/d`. Case II gives
`2W <= a/d`, i.e. `2W - a/d <= 0`. Hence `H(R0) <= 0`. QED

> **Lemma 3.2 (machine-checked, on J-arch).** In Case I (`2 W d > a`), `delta > 0`, and for any
> `R0 = b + T` with `T > 0` and `delta T^3 > P T^2 + n1 c b^2`, `H(b+T) = 2 delta - 2P/T -
> 2 n1 c b^2/T^3 > 0`. Such a `T` exists for every datum (J-arch), so the constant can be made
> positive exactly in Case I.

*Proof.* Multiply `delta T^3 > P T^2 + n1 c b^2` by `2/T^3 > 0`: `2 delta > 2P/T + 2 n1 c b^2/T^3`,
i.e. `H(b+T) > 0`. QED

> **Corollary 3.3 (the method's exact reach).** The note-107 / note-92 concavity route to a diameter
> bound is available **iff** `2 W d > m_i m_j` (Case I). In Case II its constant is nonpositive for
> every `R0`, so that route proves nothing there; a diameter bound in Case II, if it exists, must
> come from a different argument.

Program: `the_concavity_constant_is_nonpositive_in_case_two`,
`a_large_turn_radius_makes_the_concavity_constant_positive`. This is why the task's split is the
sign of `delta`, not an arbitrary threshold.

## 4. Case I: bounded diameter, M2 vacuous, reduced to M1

> **Lemma 4.1 (note 107 section 4, J2).** If `2 W d > m_i m_j` (equivalently `delta > 0`), then every
> NOHIT orbit in the frozen case has finite diameter.

*Proof (the note's argument, read in full; the constant is checked in section 3).* With `a = m_i m_j`,
`c = m_k`, `P = (m_i+m_j)c`, `n1 = a/(m_i+m_j)`, `f1 = P/M`, choose `R0 >= max(2b, R_initial)` with

    H = 2W - a/d - 2P/(R0-b) - 2 n1 c b^2/(R0-b)^3 > 0,

possible because `2W - a/d > 0` (Case I) and the last two terms tend to `0` as `R0 -> infinity`
(section 3). On `R >= R0` the function `g = n1 r_ij^2/2` has `g'' <= -H`: from `g'' = 2E_pair +
a/r_ij + n1 q.tau`, `E_pair = -W - K + Phi <= -W + P/(R0-b)` (with `K = nu|Q'|^2/2 >= 0`), the tide
bound `|tau| <= 2 c b/(R0-b)^3`, and `a/r_ij <= a/d`. Since `0 <= g <= n1 b^2/2`, any excursion at
`R >= R0` lasts at most `2 sqrt(n1 b^2/H)`. Since `|R'|^2 <= 2(a+P)/(d f1)`, an excursion raises `R`
by at most `sqrt(2(a+P)/(d f1)) * 2 sqrt(n1 b^2/H)`. Below `R0`, `R` is bounded by `R0`. So the
diameter is bounded. QED

> **Corollary 4.2.** In Case I the pair `{i,j}` is the nearest pair at every far turn, so M2 (a change
> of the inner pair) has no instance there.

*Proof.* Lemma 2.1 gives `r_ij <= b`. At a far turn `R = |Q| > S >= 3b > 2b`, so Lemma 7.1 below
(`r_ij <= b`, `R > 2b`) makes `{i,j}` the strict nearest pair. Lemma 4.1 makes the turn set and hence
the whole orbit bounded. So the inner pair is `{i,j}` at every far turn, with no change to carry. QED

> **Corollary 4.3 (the case split is the sign of `delta`).** `2 W d > m_i m_j` iff `delta > 0`, and
> `2 W d <= m_i m_j` iff `delta <= 0`. Under the gate, in Case II `d <= a_W`; always `a_W < b`.

*Proof.* `delta = (2Wd - m_i m_j)/(2d)`; divide by `d > 0`. Case II gives `dW <= a/2`, i.e.
`d <= a/(2W) = a_W`. For the upper side, `a_W < b` is `a(W - A/d) < 2WB`; with `a = m_i m_j`,
`A = m_j m_k`, `B = m_i(m_j+m_k)` this is `m_j(W - A/d) < 2W(m_j + m_k)`, true because the left side is
below `m_j W` and the right is above `2Wm_j`. QED

Program: `case_one_is_delta_positive`, `case_two_is_delta_nonpositive`,
`case_two_puts_the_limit_axis_at_or_above_d`, `the_limit_axis_is_below_b`.

**Reduction of M2 to M1 in Case I.** Because the inner pair never changes at far turns (Corollary
4.2), the M2 obligation — carry one common margin *across a change* — has nothing to carry: it is
vacuous. What remains for the fixed pair `{i,j}` is exactly the M1 obligation: propagate one common
margin through re-entry and the next launch. In addition the *far-turn* common margin is supplied
here by boundedness: by J4 (Theorem T) a bounded-diameter orbit has `u_n >= (2/21) c / sup R > 0` at
every turn with `R_n >= 6b`. (The turn-sandwich lower bound needs `R_n >= 6b`; the section
`max(S1, 3b)` used in Corollary 4.2 is smaller, and the margin statement is read on the larger
section `max(S1, 6b)` that J5 allows. See the correction in `r2-g3-s2-caseII-restated-trichotomy.md`
section 1.) So Case I reduces M2 to M1 and hands over the far-turn margin; the re-entry and
next-launch propagation of M1 (and the whole M1 core of `CORE-c2-m1.md`) stays open. This leaf does
not claim M1.

**Independent cross-check (Corollary O-II).** `r2-g3-s2-caseII-restated-trichotomy.md` section 8.3
(read) proves Case I closure by a different route that does not use the concavity estimate: the pair
virial at a far turn gives `u_n >= delta/2` for `R_n >= R_I` (an explicit `R_I`), and `(U)` gives
`R_n <= b + 2c/delta`; so every turn radius is bounded and the orbit is kind B. Equivalently, a frozen
orbit of kind O forces `2Wd <= m_i m_j` (its Corollary O-II). The two routes agree; this leaf rests on
J2 and cites the virial route only as a check.

## 5. Case II: no diameter bound from the frozen data

> **Lemma 5.1 (the exact escaping start).** There is an exact rational NOHIT start with `d > G0`, the
> frozen order `r_ij < r_ik`, `2 W d <= m_i m_j`, and unbounded diameter.

The start (from `m2-frozen-reduces-to-M1.md` section 5, read; numbers re-checked here):
`G = 1`, `d = 1/1000`, `m_i = m_j = 1`, `m_k = 1/100`; with the centre of mass at rest,

    q(0) = (3/1000, 0, 0),  q'(0) = (0, 26, 0),
    Q(0) = (1, 0, 0),       Q'(0) = (3, 1, 0).

It is collinear, so every gap is rational: `r_ij = 3/1000`, `r_ik = 2003/2000`,
`r_jk = 1997/2000`. The program checks, in exact fractions and with gate parameter `t = 1/2`:

* `W > 0` (`W` about `164.30`) and the gate (1) at `y = 1/2` and `y = 2`, with `K > (A/y+B)^2(Ay^2+B)`
  (`K` about `1.583`, the right sides about `1.074` and `1.082`);
* `B^2 D < K` and `d > G0` (`G0` about `0.000175`), so the order is frozen (J1);
* `2 W d <= m_i m_j` (`2Wd` about `0.329`), i.e. Case II;
* `r_ij < r_ik` and `r_ij < r_jk`, and `m_i > 2 m_k` (L1);
* the bootstrap inequalities (`the_bootstrap_numbers_close`).

Then **J3** (the hand bootstrap of the m2 leaf, read and re-walked step by step) gives for all
`t >= 0`: the motion exists, `1/500 < |q(t)| < 1/250`, and `R(t) >= 1 + 3t/2`. The four steps are:
(1) `|q'|^2 <= 2(e0 + DE + mu/d*) <= V^2`; (2) `|tide| <= 2 m_k rho/(X + w s)^3`, whose integral over
`[0, oo)` is `tau = m_k rho/(w X^2)`, giving `|e - e0| <= V tau < DE` and `|c - c0| <= rho tau < DC`;
(3) the radial identity `f(|q|) = 2e|q|^2 + 2 mu |q| - c^2 >= 0` with `f < 0` at `d*` and `rho`, `f > 0`
at `m = mu/(-2e0)`, so `d* < |q| < rho`; (4) `R(s) >= 1 + s(3 - M/(wX))` with `3 - M/(wX) > w`; then
continuation makes `H(t)` hold for all `t`. Hence `r_ij < 1/250 < R - rho <= r_ik` for all `t`, so
the frozen order persists; every gap stays above `d`; and the diameter `>= r_ik >= R - rho` tends to
infinity. So `sup_t R = infinity`: the far body departs. The m2 leaf states the departure is at
positive speed, which routes this start to node F2 (join J3); in any case it is not in B and not kind
O. Program: `the_start_is_in_the_frozen_case_two`, `the_bootstrap_numbers_close`,
`the_bootstrap_for_the_escaping_start`, `case_two_has_no_diameter_bound`.

> **Corollary 5.2.** No inequality that holds on the frozen Case II data alone bounds the diameter.
> In particular the frozen order and the gate, without extra data distinguishing escape from return,
> do not give `sup_t R < infinity`. By Corollary 3.3 the concavity estimate is likewise unavailable,
> so this is not an artifact of one method.

The escaping start satisfies every frozen-data hypothesis and has unbounded diameter, so such an
inequality cannot exist. This is a refutation of "the frozen pair is automatically bounded in Case
II"; it is **not** a refutation of boundedness for the Case II orbits that do not escape.

## 6. "The pair stays frozen" is exactly Q_II

The gate's conclusion is the frozen order. Corollary 5.2 shows that conclusion does not decide
boundedness: the frozen order holds in two opposite dynamical situations. Removing the settled and
the escaping parts leaves one question.

> **Lemma 6.1.** For NOHIT orbits in the frozen case with `d > G0`:
> (i) Case I is settled: `sup_t R < infinity` (Lemma 4.1). (ii) Case II with a final departure is
> the F2 branch (positive speed, decideable in finite time up to its witness) or the P branch
> (zero speed, node P is itself open); in neither case is it in B, and the explicit start of Lemma
> 5.1 is an instance. (iii) The only frozen orbits whose boundedness the gate does not settle are
> the **Case II orbits with no final departure**. For these, "is `sup_n R_n < infinity`?" is exactly
> the open question **Q_II**.

*Proof.* (i) is Lemma 4.1. (ii) A final departure has `R -> infinity` with a limit speed that is
positive or zero; a positive-speed departure is the F2 branch of `LEAF_B.md`, a zero-speed one is the
P branch (itself open), and both are outside B (a B orbit has finite diameter). Lemma 5.1 exhibits a
Case II frozen orbit of this kind. (iii) Every frozen Case I orbit is settled by (i); every frozen
Case II orbit either has a final departure (branch (ii)) or has none. For an orbit with no final
departure, NFD holds and the trichotomy J4 applies: a common turn margin holds iff
`sup_n R_n < infinity`. That is precisely the sharpened Q_II of
`r2-g3-s2-caseII-restated-trichotomy.md` section 8.5: "in Case II, for an exact rational start with
no hit and no final departure, can there be turns with `R_n -> infinity`?" QED

So the task's phrase "the statement 'the pair stays frozen' is exactly Q_II" is read precisely as
Lemma 6.1(iii): after Case I is closed and the escaping orbits are routed to F2/P, the residual
content of the frozen hypothesis is Q_II. The frozen order itself is not equivalent to kind O: a
frozen orbit may be B (Case I, or a bounded Case II orbit), O (the open Case II question), or
escaping (F2/P, Corollary 5.2). Only the Case II no-departure residual is Q_II.

**Consequence for M2.** By J4, the M2 margin-across-changes condition is equivalent to
`sup_n R_n < infinity`. Case I makes it true; Case II with no departure leaves it exactly Q_II; Case
II with departure hands it to F2/P. This is the sense in which M2 is not a separate summability
problem: on every branch it is the bounded-diameter side of the B/O trichotomy, and the gate plus the
concavity estimate only supply the Case I branch.

## 7. M2 is vacuous only above `max(S1, 3b)`; compact changes

> **Lemma 7.1 (beyond `2b`).** If `r_ij <= b` and `R > 2b`, then `r_ik, r_jk >= R - r_ij > b >= r_ij`,
> so `{i,j}` is the strict nearest pair.

*Proof.* `x_k - x_i = Q + (m_j/mu) q` and `x_k - x_j = Q - (m_i/mu) q`, so
`r_ik, r_jk >= R - r_ij` (triangle inequality through the centroid). With `R > 2b` and `r_ij <= b`,
`R - r_ij > b >= r_ij`. QED. Program: `beyond_two_b_the_pair_is_the_nearest`.

> **Lemma 7.2 (above the section `3b`).** Let `S >= 3b` and suppose the largest gap exceeds `S`.
> Then `r_ij <= b < S <` largest gap, so the largest gap is `r_ik` or `r_jk`, say `r_ik`. Then
> `r_ik <= R + (m_j/mu) r_ij <= R + r_ij`, so `R >= r_ik - r_ij > 3b - b = 2b`, and Lemma 7.1 makes
> `{i,j}` the strict nearest pair. The same holds if the largest gap is `r_jk`.

*Proof.* `R >= r_ik - r_ij` and `r_ik > 3b`, `r_ij <= b`. QED. Program:
`above_the_section_the_pair_is_the_nearest`.

> **Corollary 7.3.** With the section `S = max(S1, 3b)`, every trip beyond `S` has inner pair `{i,j}`.
> Hence between consecutive trips above `S` the inner pair does not change: M2 is vacuous there.

So M2 is vacuous **only** above `max(S1, 3b)`: this proof needs the section to exceed `3b` (Lemma
7.2 needs `3b`, not the `2b` of Lemma 7.1, because the largest gap, not `R`, is what the trip
measures). Below the section, or in a compact moment, `jk` can be the nearest pair.

> **Lemma 7.4 (compact changes stay near).** If `r_jk <= r_ij <= b` then `R <= r_jk + r_ij <= 2b`.

*Proof.* `x_k - centre_ij = (x_k - x_j) + (x_j - centre_ij)` and `|x_j - centre_ij| = (m_i/mu)r_ij <=
r_ij`, so `R <= r_jk + r_ij`. With `r_jk <= r_ij <= b`, `R <= 2b`. QED. Program:
`a_compact_pair_change_keeps_the_far_body_near`.

Such a moment is compact: the far body is within `2b`. By reading (J5), it lies between a re-entry and
the next launch, in the span owned by S2 (gaps in compact encounters) and by the re-entry step of M1.
It is a real part of S2 and M1, **not** a change of inner pair between trips, so it is not an M2
transfer. This answers the earlier open item `compact-pair-change`: it is not an M2 matter; it stays
open inside S2 and M1.

## 8. The interface to H (stated, untouched)

This leaf uses **no** result of subtree H and edits no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file. If a
parent theorem needs the polar-band uniform bound, the exact interface is the **B certificate**: a
finite `D` with `sup_t R_ij <= D`, which yields the common margin `u* = 104 B_min/(441 D) > 0` at
every far turn with `R_n >= 8b` (J4, sharp form; the pinch constant `104/441` uses the strict
nearest pair beyond the section `8b`). Here `D` is supplied unconditionally only in Case I (Lemma
4.1); in Case II no `D` is supplied by this leaf. The uniform polar-band `D` is the H fleet's
obligation and is left to it, not assumed.

## 9. What is proved, what is open

| Item | Status |
| --- | --- |
| Frozen order gives `r_ij <= b` (Lemma 2.1) | proved (program; J6, J1 for `W > A/d`) |
| L1: `m_i > 2 m_k` in Case II (Lemma 2.2) | **proved (program, all data)** |
| Concavity constant `H <= 2 delta`, `H <= 0` in Case II (Lemma 3.1) | **proved (program, all data)** |
| `H > 0` from a large `R0` in Case I (Lemma 3.2) | **proved (program, on J-arch)** |
| The concavity method is available iff Case I (Cor 3.3) | proved on 3.1, 3.2 |
| Case I: finite diameter (Lemma 4.1) | note 107 section 4, read; join J2 |
| Case I: `{i,j}` at every far turn; M2 reduced to M1 (Cor 4.2) | proved on Lemma 2.1, 7.1, 4.1 |
| Case split = sign of `delta`; `d <= a_W < b` (Cor 4.3) | proved (program) |
| Case II: exact escaping start (Lemma 5.1) | numbers checked; hand bootstrap J3 |
| Frozen order does not bound in Case II (Cor 5.2) | refuted claim, proved on Lemma 5.1, 3.3 |
| "Frozen" residual in Case II = Q_II (Lemma 6.1) | proved (reading of F2, P, J4) |
| M2 vacuous above `max(S1, 3b)` (Cor 7.3) | proved on Lemma 7.2; J5 allows the larger section |
| Compact `jk`-nearest moments are S2/M1, not M2 (Lemma 7.4) | arithmetic checked; routing a reading (J5) |
| `Q_II` (is O empty in Case II, no departure) | **open** |
| M1 for the fixed pair in Case I (re-entry, next launch) | **open** (M1; `CORE-c2-m1.md`) |
| Case II with no departure: bounded or unbounded | **open** (= Q_II) |

**Covered residual: m2-transfers-r3.** The split is proved; Case I reduces M2 to M1 (an open node);
Case II is returned to Q_II (open); escaping Case II orbits go to F2/P. The concavity estimate is
shown to be unavailable in Case II, so no diameter bound in Case II can come from that route. No chain
closes a node: M2, M1 and Q_II stay open, and `strict_closed = false`.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b2-frozen-split.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b2-frozen-split.chem.py
```

Recorded results:

    b4-m2-transfers-b2-frozen-split.chem.py: not finished
        (22 theorems; resting 6 on sorry, 15 on assumptions)

`--sorries` lists exactly four named steps, all hand joins of section "Joins":

    theorem 'the_bootstrap_for_the_escaping_start'   (waiting for it: case_two_has_no_diameter_bound)
    theorem 'the_gate_freezes_the_order'             (waiting for it: the_frozen_gate_split)
    theorem 'the_case_one_concavity_diameter_bound'  (waiting for it: the_frozen_gate_split)
    theorem 'the_rmax_margin_iff_bounded'            (waiting for it: the_frozen_gate_split)

Every other claim is checked by chemlean for all masses and all states, or is algebra. The two new
theorems of section 3 are machine-checked and add no `sorry`. No false claim was reported; no float
is used. `general_theorem.chem.py` was not touched, so its `--sorries` check was not run. No other
file was edited; nothing was committed.
