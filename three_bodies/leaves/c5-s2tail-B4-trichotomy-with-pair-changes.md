# c5-s2tail-B4-trichotomy-with-pair-changes: Theorem T when the nearest pair may change

Serves core c5-s2tail, strategy B4. Kind: reduction (a theorem, up to named hand joins).

**Status: proved-conditional.** The statement is true as given, with three corrections in section 6
(the section S, the meaning of "turn", and the meaning of "sup R_n"). Every inequality is checked in
`c5-s2tail-B4-trichotomy-with-pair-changes.totum.py`. Four steps are named `sorry`s there (hand
calculus, hand real analysis, one reading). **It does not settle the core.** It turns the margin
question into one question about turn radii, with no gate and no switch. That question is open.

## Sources and joins made by reading

| Source | Status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md`, sections 1 to 4 (Theorem T, (U), (L)) | read, in full |
| same file, section 8 (outer identity, pair virial) | read; used only in section 7 as a remark |
| `m2-turn-margin-formula.md`, section 1 (exact energy split) | read |
| `LEAF_B.md`, the table for S2 and M2 | read |
| Note 107 (the gate) | not used. This is the point of B4. |
| `the_end_state.totum.py`, `fact_what_is_left` (final departure) | read only through the files above |
| Outside literature | none used, none read |

Joins that no program checks. All are textbook or are reading, and none is a new claim.

1. **J1.** The Jacobi equations: for the far body k and pair {i,j},
   Q'' = -(M/mu) [ m_i F(Q + a_j q) + m_j F(Q - a_i q) ], F(x) = x/|x|^3 (G = 1), and
   R R'' = |Q'|^2 - R'^2 + Q.Q''. Hand calculus. They hold at every time and for every choice of
   far body. They do not use the gate.
2. **J2.** With the centre of mass at rest, E = E_pair + nu |Q'|^2/2 - Phi (Phi the pull of k on the
   pair). Hand algebra.
3. **J3.** Real analysis. A local maximum of Rmax = max_k R_k is a local maximum of one R_k. A
   continuous function on a closed interval whose ends lie below an interior value has an interior
   maximum, which is a local maximum.
4. **J4.** "Final departure" means some R_k tends to infinity (a limit speed that is positive or zero).
   Read from the_end_state and fact_what_is_left, as in the r2-g3 file. Section 4 shows it is the
   same as Rmax -> infinity.
5. **J5.** Triangle inequalities between the Jacobi distances and the gaps (section 3).

## 1. Setting

Masses m_1, m_2, m_3, G = 1, centre of mass at rest. E = -W < 0. All gaps stay at least d (no hit),
so the motion exists for all time. No final departure. The nearest pair may change.

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,       b0 = Sigma / W,
    delta = min over ordered pairs (a, b) of  m_a / (m_a + m_b)   (in (0, 1/2]),
    c_k = m_k (m_i + m_j)  (k the far body),   c_min = min_k c_k,   c_max = max_k c_k.

For a body k with the other two i, j: q = x_j - x_i, Q = x_k - (m_i x_i + m_j x_j)/mu, R_k = |Q|,
mu = m_i + m_j, M = mu + m_k, nu = mu m_k / M. Let

    Rmax(t) = max_k R_k(t),      D(t) = the largest of the three gaps.

For a time t with the pair {i,j} and far body k, u = E_pair(i,j) - E, where E_pair is the Kepler energy
of the pair {i,j} alone.

**Definition (turn).** Let S = max(S1, 6 b0, 2 b0/delta), with S1 the section of `the_end_state`.
A *turn* is a time t_n with Rmax(t_n) > S that is a local maximum of Rmax. Write R_n = Rmax(t_n).
The *far body* of the turn is the k with R_k(t_n) = R_n, and its pair is the other two.

Note that Rmax is continuous but not smooth (it is the maximum of three smooth functions). A turn of
Rmax is the right object: it needs no choice of pair in advance.

## 2. The energy alone bounds the nearest gap

Kinetic energy K >= 0 and E = K - U = -W, with U = sum over pairs of m_a m_b / r_ab. So U = W + K >= W.
Let g be the smallest gap. Each term is at most m_a m_b / g, so W <= U <= Sigma / g, hence

    **g <= b0 = Sigma / W   at every time.**                           (N)

(`the_nearest_gap_is_bounded_by_the_energy`, checked.) No gate, no hit distance, no history. The
frozen leaf had to take r_ij <= b from note 107; here the bound is free but the pair is the nearest
pair, whichever it is at that time.

## 3. At a turn the far body is the third body of the nearest pair

Fix a time with Rmax > S. Then D >= Rmax > S, because R_k is the distance from x_k to a convex
combination of x_i and x_j, so R_k <= max(r_ki, r_kj) <= D. (`a_turn_radius_is_at_most_the_largest_gap`,
checked: S >= 2 b0/delta gives D > 2 b0/delta.)

Let {i,j} be the nearest pair (r_ij <= b0 by (N)) and k' the third body. Since D > b0, the largest gap
is r_k'i or r_k'j, and the other two gaps are both at least D - b0 > b0, so the nearest pair is unique.

* R_k' >= D - b0. Reason: x_k' - cm_ij = (x_k' - x_i) + (m_j/mu)(x_i - x_j), so
  R_k' >= r_k'i - r_ij >= r_k'i - b0, and the same with j.
* For i of the pair: R_i = |x_i - cm(j, k')| <= r_ij + (m_k'/(m_j + m_k')) r_jk' <= b0 + (1 - delta) D.
  The same for j.

With D delta > 2 b0 we get D - b0 > b0 + (1 - delta) D, so **R_k' > R_i and R_k' > R_j**
(`the_far_body_has_the_largest_jacobi_distance`, checked). Therefore Rmax = R_k' with k' the third body
of the nearest pair, and this identification is strict, so it is locally constant in time. This is J5.

**Consequence.** At every turn the far body k is the third body of the unique nearest pair {i,j}, and
r_ij <= b0 at that instant. Also R_n > S >= 6 b0.

## 4. Local maximum of Rmax and final departure

* **Turn gives a turn of R_k (J3).** At a turn t_n with far body k, near t_n we have R_k <= Rmax <=
  Rmax(t_n) = R_k(t_n). So R_k has a local maximum at t_n. R_k > 0 there, so it is smooth, and
  R_k'(t_n) = 0, R_k''(t_n) <= 0.
* **Final departure is Rmax -> infinity (J4).** If some R_k -> infinity then Rmax -> infinity. If
  Rmax -> infinity then D -> infinity (Rmax <= D), and by section 3 the nearest pair is unique and its
  identity is locally constant, hence constant on the connected set of late times. So one body k has
  R_k >= D - b0 -> infinity. Thus "no final departure" means **liminf Rmax < infinity**.
  (A limit speed that is positive or zero is part of J4's reading and is not used otherwise.)

## 5. The bounds (U) and (L) at a turn, with no gate

At a turn the three facts of section 3 and 4 hold: b := b0 >= r_ij, R := R_n >= 6b, R' = 0, R'' <= 0.
The proof of (U) and (L) in r2-g3, sections 2 and 3, uses only these instantaneous facts:

* **(1)** r_ik, r_jk lie in [R - b, R + b] (since r_ik = |Q + a_j q|). So
  c_k/(R + b) <= Phi <= c_k/(R - b). (`the_interaction_is_between_two_bounds`, checked.)
* **(U)** u = Phi - K <= Phi <= c_k/(R - b) (J2, K >= 0). Here K = nu |Q'|^2/2 is the outer kinetic
  energy of J2, not the total kinetic energy used in section 2.
* **(L)** R R'' = |Q'|^2 + Q.Q'' <= 0 at R' = 0 (J1). Each force term obeys
  F(x).Q <= |Q|/|x|^2 <= R/(R - b)^2, because |x| >= R - b. So |Q'|^2 <= -Q.Q'' <= M R/(R - b)^2 and
  K = nu |Q'|^2/2 <= c_k R/(2 (R - b)^2) (since nu M = c_k). Then
  u >= c_k [ 1/(R+b) - R/(2 (R-b)^2) ] = c_k (R^2 - 5bR + 2b^2) / (2 (R+b)(R-b)^2) >= (2/21) c_k / R
  for R >= 6b. (`the_margin_at_a_turn_is_positive_from_six_b`, checked exactly.)

Nothing in (U) or (L) refers to a previous time, a switch, an order of gaps or the hit distance d.
Collecting, with c_min <= c_k <= c_max:

    (2/21) c_min / R_n  <=  (2/21) c_k / R_n  <=  u_n  <=  c_k/(R_n - b0)  <=  c_max/(R_n - b0).   (2)

(`the_common_constants_cover_every_far_body`, checked.) In particular **u_n > 0 at every turn.**

## 6. The lemma

**Lemma B4.** Let the orbit have E = -W < 0, no hit at d, no final departure, with pair changes
allowed. Let S, turn, R_n be as in section 1. Then exactly one of the following holds.

* **(B)** sup_n R_n < infinity (an empty set of turns counts, sup = 0), and every turn has
  u_n >= (2/21) c_min / sup_n R_n > 0.
* **(O)** The R_n are unbounded (so there are infinitely many turns), every u_n > 0, and inf_n u_n = 0,
  with u_n -> 0 along every subsequence with R_n -> infinity.

A common turn margin (some e > 0 with u_n >= e at every turn) holds if and only if (B).

**Proof.** Exclusive and exhaustive: sup_n R_n is finite or not. (B) holds first, then (O).

*(B gives a margin.)* By (2), u_n >= (2/21) c_min / R_n >= (2/21) c_min / sup R_n. With no turns the
margin is vacuous.

*(Margin gives (B).)* Let u_n >= e > 0 at every turn. By (2), e <= c_max/(R_n - b0), so
R_n <= R* := b0 + c_max/e (`a_margin_bounds_the_turn_radius`, checked). So sup R_n <= R* < infinity.

*(O has the stated properties.)* Suppose sup_n R_n = infinity. Then there are turns, and u_n > 0 by (2).
Along a subsequence with R_n -> infinity, u_n <= c_max/(R_n - b0) -> 0, so inf u_n = 0. It is not
attained (every u_n > 0), so this is consistent. Conversely a small margin forces a large radius:
u_n <= e gives R_n >= (2/21) c_min/e (`a_small_margin_means_a_large_radius`, checked).

*Not needed to state, but the point:* the dichotomy is about turns only. It is also equivalent to a
statement on all of time:

**Proposition B4'.** Under the same hypotheses, sup over turns of R_n < infinity iff
sup_t Rmax(t) < infinity.

*Proof.* (Right to left) every turn radius is a value of Rmax. (Left to right) suppose
sup_t Rmax = infinity. Since liminf Rmax < infinity there is C with Rmax < C at arbitrarily late times.
Fix M0 > max(C, S). Let t3 be a time with Rmax(t3) < C. The set [0, t3] is compact, so enlarge M0
above max Rmax on [0, t3]. As sup Rmax = infinity there is t1 > t3 with Rmax(t1) > M0, and a t2 > t1
with Rmax(t2) < C. On [t3, t2] the continuous function Rmax has its maximum at an interior time (it is
above M0 at t1 and below C < M0 at the ends). That time is a local maximum of Rmax with value
> M0 > S, a turn (J3). So there are turns with R_n > M0 for every M0 and the turn radii are unbounded.
QED

So the margin question for an orbit with pair changes is **exactly** "is sup_t Rmax < infinity" (the
diameter is bounded), the question the project already has for M1 and M2.

## 7. What this does and does not give

**Does.**

1. Theorem T of the frozen leaf extends to M2 as stated, with b0 = Sigma/W in place of the gate bound
   and S = max(S1, 6 b0, 2 b0/delta) in place of max(S1, 6b). The switch (Sw) and the gate are not
   needed. A pair change is not an event the proof sees: a turn is a local maximum of Rmax, and at such a
   time the nearest pair is determined by (N) and section 3.
2. Merges Q_II and the switch margin: one per-orbit question, kind O empty or not, for all orbits with
   no final departure.
3. Corrects the constant: the section must exceed 2 b0/delta as well as 6 b0 (section 3).

**Does not.**

1. It does not prove (B). Kind O is not shown empty. B4 is a statement of equivalence, not a bound.
   The "183 ungated levels" are not addressed: this lemma is silent on whether they stay bounded.
2. It does not give a spin floor for all time on an infinite compact tail (the S2 request). A turn
   exists only when R > S. An orbit that stays in R <= S for ever (B with no turns) has a vacuous margin
   and its compact tail is exactly the open S2 question.
3. The statement mentions "no hit at d" only to make the motion global. (N), (U), (L) do not use d.
   The bound b0 depends on W, and gets large as W -> 0, and S with it.
4. It does not use d, so it cannot see the Case I / Case II split. That split is where the frozen leaf
   gets leverage (the pair virial of r2-g3 section 8). **Not checked here:** at a far turn the window
   [t_n, t_n + R_n] stays far (section 8.2 of r2-g3), so the nearest pair is constant on it, and Theorem V
   there would hold with b0 for b. If so, kind O is empty when 2 W d > max over pairs m_a m_b, for orbits
   with pair changes too. This is a guess from reading, not a proof, and nothing here rests on it.

## 8. What the O orbit would look like

Everything in r2-g3 section 8.1 about u_n R_n -> c applies with the same proof along far turns (it
uses R' = 0 and the bound on the outer angular momentum, which uses |q| <= b0 and the pair speed). Not
re-proved here. Nothing rests on it.

## 9. Hand joins and sorries, summary

* `the_jacobi_equations_and_the_energy_split`: J1, J2.
* `a_local_maximum_of_Rmax_is_a_turn_of_one_R_k`: J3.
* `final_departure_is_Rmax_going_to_infinity`: J4 (reading) and constancy of the pair (section 3, J5).
* `the_geometry_of_the_jacobi_distances`: J5.
* `is_kind_O_empty_with_pair_changes`: the open question, a sorry that rests nothing on it
  (`trichotomy_with_pair_changes` does not depend on it).

`uv run totum three_bodies/leaves/c5-s2tail-B4-trichotomy-with-pair-changes.totum.py` reports
"not finished" with the sorries listed above and no failed step. Float evidence: none was run, and
none is needed. This is not a numerical claim.
