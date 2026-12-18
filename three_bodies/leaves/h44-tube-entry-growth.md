# h44. A long safe crossing enters the p^M tube

Lemma `h44-tube-entry-growth`. It serves H44 of the [proof tree](../../LEAF_B.md), kind reduction.
It makes precise the first half of [note 184](../notes/184-b-polar-band.md), section 5.
Checks: [h44-tube-entry-growth.totum.py](h44-tube-entry-growth.totum.py).

**Status: proved, conditional on the interface A1 to A5 below.** The interface is what H3 (H31 to H33)
and note 184 section 3 must supply. The lemma itself, from the interface, is shown in full by
hand (sections 2 to 4). The totum file checks the scalar inequalities and lists two joins (J1,
J2) as named `sorry` steps. It proves no dynamics. Section 7 records what totum `ba63d6b4` did
and did not reach. Section 8: J3 is checked since 2026-12-17, in two halves, with the reading
it rests on.

## Joins by reading, and sources

* [Note 184](../notes/184-b-polar-band.md), section 3 (lines 225 to 300) and section 5 (lines 370 to 395).
  **Read.** I did not rederive the invariant graph, the C^7 bounds, or the diagonalisation. I take the
  form of the map and the sizes in A1 to A5 from them.
* [Note 185](../notes/185-b-shrinking-band.md) lines 295 to 335 (tube of radius eps^M, M > 12).
  **Read, only to see the same step restated.** Nothing here uses it.
* Katok and Hasselblatt, chapter 6 (cone arguments). **Quoted from memory, not re-read.**
  Nothing rests on it: the argument below is a direct one-step estimate, not a cone theorem.
* No paper is used.

Joins that no program checks:

* **J1.** H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood, A1.
  This is not proved here. It is the interface owed. Since 2026-12-17 the program calls, for it,
  `traverse_stays_in_the_neighbourhood` of [leaf h5](h5-hyperbolic-max-step.md) (its J2, a sorry
  there), so one named step stands for both leaves. **J1' (read):** it is the same output of H3,
  for the same nodes (h5's traverse is the long safe crossing, our safe prefix) and the same
  weighted maximum norm of the displacement from z_*(t_j) (note 184 section 3), with h5's r0 our
  rho. A1 takes rho <= 1, and p^M < rho holds for p small. Section 5 below asks the weight
  w = 24 b_sf / a, so H3 must give the neighbourhood in that norm, for both leaves.
* **J2.** The form and sizes of A2 to A5 follow from note 184 section 3 (read, not rederived).
  The ones that need a check by their authors are the **cross coupling product** between fast and
  slow blocks in A4, and the bound |d| <= 2 on unstable rows in A3. Since 2026-12-18 the program
  calls, for it, `exact_return_map_has_the_row_form` of [leaf h5](h5-hyperbolic-max-step.md) (its
  J1, a sorry there). **J2' (read):** h5's J1 is the same reading of note 184 section 3, the
  exact return map in the weighted eigenbasis near z_*(t) (h5's section 3 is the dictionary from
  that form to its row form (F)); the merged sorry text names our form, y+ = D(T) y + r(x,y) with
  gaps kappa p^5, r with C^1 norm O(p^12), r(x,0) = O(p^N), t increments O(p^N_t), weights
  polynomial in 1/p.
* **J3.** Two elementary facts: ln(1+x) >= x/2 on (0,1], and the mean value inequality on a
  convex ball. Both are checked now (section 8). What is read: for v, v' in the ball |v| <= rho
  the segment v' + t (v - v'), 0 <= t <= 1, lies in the ball (it is convex); along it each
  component of r(x, .) has the rate of that component of D_v r (v - v') (the chain rule), at
  most L |v - v'| when the C^1 norm of r on the ball is at most L (weighted max norm).

## 1. The statement, made precise

Notation. A **node** j = 0..n is a section point of the safe prefix. Its coordinates are (x_j, v_j):
x_j is the base (lambda, T) and v_j in R^4 is the normal displacement from z_*(t_j), written in the
weighted eigenbasis at t_j and scaled as in note 184 section 3. Order the rows as two stable (s)
and two unstable (u). Write |v| for the **maximum absolute weighted component**, and m_j = |v_j|.

Constants. p is small. kappa > 0, M, N are fixed. Put a = kappa p^5.

* **A1 (neighbourhood, owed to H3).** m_j <= rho for every node, with rho <= 1 a fixed radius in the
  weighted norm. And p^M < rho.
* **A2 (form).** v_{j+1} = D_j v_j + e_j. Here D_j = D(T_j) is diagonal. This is the form
  y+ = D(T) y + r(x,y) of note 184, with the basis change t to t+ placed inside e_j.
* **A3 (gaps).** For a stable row |d_i| <= 1 - a. For an unstable row |d_i| >= 1 + a. All |d_i| <= 2.
  Note 184 states the stable entries and the *reciprocals* of the unstable entries are at most
  1 - kappa p^5. Then |d_i| >= 1/(1 - a) >= 1 + a.
* **A4 (errors).** If m_j <= rho then for every row i
  `|e_{j,i}| <= (a/4) m_j + delta`, with `delta <= (a/4) p^M`.
  The error is measured at the **source** node j of the step, in its own maximum.
  Section 5 shows how A4 follows from three separate bounds, and where the weights enter.
* **A5 (nodes are consecutive).** v_{j+1} is the image of v_j under the map of A2 for 0 <= j < n.

**Lemma.** Under A1 to A5, with p small enough that a <= 1 and M >= 1:

1. (Growth) Let j with m_j > p^M. If some row i attaining m_j is **unstable** and j < n, then
   m_{j+1} >= (1 + a/2) m_j. If every row attaining m_j is **stable** and j >= 1, then
   m_{j-1} >= (1 + a/2) m_j. So kappa_1 = kappa/2.
2. (No reversal) Call such a node of type U or type S. If j is of type U and j < n, then j+1 has
   m > p^M and is of type U. If j is of type S and j >= 1, then j-1 has m > p^M and is of type S.
3. (Entry) Let L = ceil( ln(rho p^-M) / ln(1 + a/2) ) <= 1 + 4 M ln(1/p) / (kappa p^5). Then
   m_j <= p^M for all j with L < j < n - L. So after deleting at most L nodes at each end the
   orbit is in the p^M tube.

The order of L is the O(p^-5 log(1/p)) of the note.

## 2. Growth

**Unstable row, forward.** Let row i attain m = m_j > p^M, with |d_i| >= 1 + a. Then

    |v_{j+1,i}| >= |d_i| m - |e_{j,i}| >= (1+a) m - (a/4) m - delta.

Since m > p^M we have delta <= (a/4) p^M < (a/4) m. So |v_{j+1,i}| >= (1 + a/2) m, and
m_{j+1} >= |v_{j+1,i}|. Checked in the file as `forward_step_for_an_unstable_row`.
The bound m_{j+1} <= rho (A1) is not used here.

**Stable row, backward.** Let row i attain m = m_j > p^M, with |d_i| <= 1 - a, and j >= 1.
Apply A2 at the node j-1 and write m' = m_{j-1}. Row i of v_j = D_{j-1} v_{j-1} + e_{j-1} gives

    m = |v_{j,i}| <= (1 - a)|v_{j-1,i}| + (a/4) m' + delta <= (1 - a) m' + (a/4) m' + delta,

because |v_{j-1,i}| <= m'. And delta <= (a/4) m. So m (1 - a/4) <= (1 - 3a/4) m', hence

    m' >= m (1 - a/4)/(1 - 3a/4) >= (1 + a/2) m,

since (1 + a/2)(1 - 3a/4) = 1 - a/4 - 3a^2/8 <= 1 - a/4. Checked as `backward_step_for_a_stable_row`.

**Why the backward step is valid.** The only risk is that the error of a stable row is large
because *another* component of v_{j-1} is large. A4 already measures the error by m', the maximum
over all components at the source node, so that risk is inside the bound. The worry is the other
side: m' must be allowed to be bigger than m. It may be, and then the claim is only easier. The
conclusion m' >= (1+a/2) m is what we want. So the stable row needs no inverse map, no use of
"the current vector in the linear part", and no bound on |v_j - v_{j-1}|.

This **differs from the note**, which writes the inverse increment and bounds the difference of
consecutive vectors by O(p^3) times the maximum. That detour is not needed. It is also not free:
it needs the coupling to be smaller than a fixed fraction of a divided by p^3, not of a.
My version asks only the weaker thing: the coupling is a fixed fraction of the gap a. I record
this as a correction of the proof, not of the claim. The claim is the same.

## 3. No reversal

Let G = { j : m_j > p^M }. For j in G say type U if some row attaining m_j is unstable, and type S
otherwise (all attaining rows are stable).

**U is closed under the next node.** Let j in G be of type U with j < n. By section 2,
m_{j+1} >= (1+a/2) m_j > p^M, so j+1 is in G. Suppose j+1 were of type S. Then (j+1 >= 1)
section 2 gives m_j >= (1+a/2) m_{j+1}. Together with m_{j+1} >= (1+a/2) m_j this gives
m_j >= (1+a/2)^2 m_j > m_j, since m_j > 0. This is impossible
(`the_two_steps_are_not_both_possible`). So j+1 is of type U.

**S is closed under the previous node.** Symmetric. Let j be of type S with j >= 1. Then
m_{j-1} >= (1+a/2) m_j so j-1 is in G. If j-1 were of type U, then m_j >= (1+a/2) m_{j-1}
>= (1+a/2)^2 m_j, impossible. So j-1 is of type S.

Hence if j in G is of type U, then every k with j <= k <= n is in G, of type U, and
m_k >= (1+a/2)^(k-j) m_j. If j is of type S, every k with 0 <= k <= j is in G, of type S, and
m_k >= (1+a/2)^(j-k) m_j. Growth does not reverse: an orbit is "large and growing forward" from the
first U node, or "large and growing backward" up to the last S node, and these two ranges do not
interleave.

## 4. Entry

Let j in G be of type U. Then for k = n, A1 and section 3 give
rho >= m_n >= (1+a/2)^(n-j) p^M, so (1+a/2)^(n-j) <= rho p^-M, so
n - j <= ln(rho p^-M)/ln(1+a/2) <= L. Thus every type U node has j >= n - L.
Likewise every type S node has j <= L (use m_0 <= rho). So the nodes with L < j < n - L are
outside G: m_j <= p^M. (If n <= 2L the range is empty and nothing is claimed.)

Size of L. For 0 < x <= 1: ln(1+x) >= x - x^2/2 >= x/2 (join J3, and the polynomial step is
`the_elementary_step_behind_the_exit_count`). With x = a/2 this gives ln(1+a/2) >= a/4. So
L <= 1 + 4 ln(rho p^-M)/a <= 1 + 4 M ln(1/p)/(kappa p^5), using rho <= 1. This is
O(p^-5 log(1/p)) for fixed M. The count is the same at both ends and each end is used
for one type only.

The proof of section 3 is where "growth cannot reverse" is shown. The note's phrase
"this would require a return to a larger value at the preceding smaller node" is the same argument.

## 5. The coupling and nonlinear errors are a fraction of the gap (A4)

A4 is what the note calls "the coupling and nonlinear errors can be made smaller than a fixed fraction
of the diagonal gaps". Here is how it follows from separate bounds. Let the exact map in the
eigenbasis at its source node be, with weights already applied,

    v' = (D + C) v + N(v) + n_0,     v' in the basis at t_j.

Let Q_j = P_{j+1}^-1 P_j be the change of basis from t_j to t_{j+1}, so v_{j+1} = Q_j v'.
Assume:

* **B1 (weighted coupling).** C has zero diagonal. Its row sums satisfy |C v| <= eps_c |v|.
* **B2 (nonlinear).** |N(v)| <= eps_n |v| on |v| <= rho. (From a C^1 bound for r on a convex ball
  and the mean value inequality, join J3. Note 184 gives r a C^7 norm O(p^12) in the scaled
  coordinate, which is far smaller than a.)
* **B3 (constant).** |n_0| <= delta_0. (This is r(x,0) = O(p^N) of the note: z_* is only an
  approximate graph.)
* **B4 (basis change).** |Q_j - I| <= eps_t. (Mean value: eps_t <= |P^-1| |P'| |t_{j+1} - t_j|.
  The note says only the exact error moves t, and it is made smaller than any fixed power of p.)

Then e_j = v_{j+1} - D v_j = (Q_j - I) D v_j + Q_j (C v_j + N(v_j) + n_0). With |D| <= 2 and
eps_t <= 1,

    |e_j| <= (2 eps_t + 2 eps_c + 2 eps_n) m_j + 2 delta_0.

So A4 holds if each of eps_t, eps_c, eps_n is at most a/24 (the sum is 6 a/24 = a/4;
see `the_row_error_budget_adds_up` for the constants with the factor 2) and 2 delta_0 <= (a/4) p^M,
i.e. delta_0 <= (a/8) p^M = (kappa/8) p^(M+5). With delta_0 = O(p^N) this holds if N > M + 5, for p small.
The note takes N > M + 6.

**Weights.** The note's weighting is between the **fast** and the **slow** coordinates, not between
the stable and the unstable ones. In the note the fast pair and the slow pair are diagonalised
separately, so inside each pair the stable and unstable rows are already uncoupled. What is left
is the coupling between the two pairs: b_fs (fast rows fed by slow coordinates, the "upper right
block", zero to leading order) and b_sf (slow rows fed by fast coordinates, the "lower left block",
bounded). Giving the fast coordinates a weight w turns the blocks into b_fs w and b_sf / w. Each must
be at most a/24 (a is the gap of every row, so it is the same bar for both pairs). That needs
w >= 24 b_sf / a and w b_fs <= a/24, which hold for w = 24 b_sf / a exactly when

    576 b_fs b_sf <= a^2.

(checked as `the_weight_balances_the_two_coupling_blocks`, with the names b_us, b_su there read as
b_sf, b_fs). With a unit-size b_sf this needs b_fs = O(p^10) or smaller. The note says only "zero to
leading order" and a *fixed* weight, so this product condition is **not** shown by the note. If
b_sf is of order one and b_fs is only O(p^3), it **fails**. This is join J2.
Remark: the note's later form y+ = D(T)y + r(x,y) has all off-diagonal parts inside r, with C^1
norm O(p^12) in its scaled coordinate. If that form holds in the unweighted basis, then
b_fs b_sf = O(p^24) <= a^2/576 = kappa^2 p^10/576 for small p, and no weight is needed. I did not
check that the two forms of the note are the same coordinates. This is read, not derived.

The weight w is of order p^-5 at most, a polynomial in 1/p. It enlarges the weighted norm of the
neighbourhood by that factor. So the radius rho in A1 is a radius in the weighted norm. H3 must
supply the neighbourhood in that norm, not in the unweighted one.

Also read, not checked: A3 asks |d_i| <= 2 for the unstable rows. Note 184 gives only the lower
gap for them (reciprocal <= 1 - kappa p^5). Eigenvalues of the form 1 + Delta(...) with small Delta
make 2 safe, but the note does not state it. It is part of J2. Any fixed bound D_max would do,
with the budget a/24 shrinking to a/(12 D_max) per term.

## 6. What is not shown, and the interface owed to H3

* **A1 is a hypothesis, not a theorem.** H31 (distance floor gives small binary eccentricity), H32
  (alignment) and H33 (scaled spin mismatch) must place every node of a *safe prefix*
  in the weighted ball m_j <= rho around z_*(t_j), including nodes far from either end.
  The lemma uses A1 twice: for the validity of A4 at each source node, and in section 4
  for the upper bound m_n, m_0 <= rho. If H3 gives A1 only on a sub-prefix, the lemma
  applies to that sub-prefix, and the tube entry is for it.
* **Not claimed.** The lemma does not say the orbit is in the tube *at* the ends, and does not
  say anything inside the tube. Inside it, the note's zero-threshold estimate is the next step
  (a separate lemma). The comparison with a graph orbit is H44 proper.
* **Self-consistency of A1 and growth.** The lemma shows that if the orbit were far from the
  tube at the first node of a long segment, it would leave the neighbourhood within L nodes.
  So A1 is not independent of the conclusion: a prefix of length more than 2L satisfying A1
  must be in the tube in the middle. That is the content of H44's entry step, and it is the
  reason A1 must come from H3 and not from the lemma.
* **Corrections to the note.** (i) The backward step needs no inverse expansion (section 2).
  (ii) The weight condition is a product condition (section 5), and the note's "bounded lower
  left block" suffices only together with a small upper right block.
* **No claim about the size of kappa, M, N.** They are those of note 184 section 3.

`--sorries` lists two named joins (J1, J2) and nothing else (J3 is checked, section 8). Since
2026-12-17 the place listed for J1 is leaf h5's step `traverse_stays_in_the_neighbourhood` (J1'),
and since 2026-12-18 the place listed for J2 is leaf h5's step `exact_return_map_has_the_row_form`
(J2').

## 7. What the exp/log and taylor-mvt features check at ba63d6b4

The five theorems added at the end of [the program](h44-tube-entry-growth.totum.py) are checked and
re-checked by the second checker; none closes a join. They separate the two halves of J3.

**The log step is one inequality, not two.** Write L = log(1+x). `e` only climbs, so
L >= x/2 follows from `1+x >= e^(x/2)`, and `e^(x/2) <= 1+x` follows from L >= x/2 through
`e^(L) = 1+x`. Both directions are checked:

* `the_log_step_follows_from_an_exp_upper_bound`: `x > 0` and `e^(x/2) <= 1+x` give
  `log(1+x) >= x/2`.
* `the_exp_upper_bound_follows_from_the_log_step`: the converse, from `x > 0` and
  `log(1+x) >= x/2`.

So J3's log fact and the upper bound `e^(x/2) <= 1+x` are the same obligation. Neither is proved
here. The second is what is missing from totum:

* `exp-log.md` and ADR 36 give `e^u >= 1+u` and `log y <= y-1` only, with monotonicity between
  named `exp` or `log` atoms. There is no `log` of a product, quotient or inverse, and no upper
  bound on `e^u`. ADR 36 lists `e^u <= 1/(1-u)` for `u < 1` under "Left for later"; that is the
  law this step needs.
* `e^t e^(-t) = 1` is not reachable either. The `exp_add` step needs an `exp` atom for the power
  `0`, but `exp(0)` is the number `1` before the checker sees it, so the prover has no atom to
  name the product and times out rather than proving the identity.
* A direct attempt `show(log(1+x) >= x/2)` from `0 < x <= 1` is refused (probe in
  `/tmp/h44scratch/`): `cannot show '- 1/2 x + log(1 + x) >= 0' for every case`. This is a missing
  law, not a missing search step.

**The mean value half of J3 stays analytic.** `mean_value` and `taylor_bound` accept a polynomial
of one runner only. A probe on `exp(u)` is refused with `the function has to be a polynomial in
unknowns`, and `log(1+u)` cannot even be formed while `u` runs, as the log's argument is not shown
above zero on the interval. J3's mean value inequality is on the analytic `r(x,y)` in a convex
ball in `R^4`; no multivariable rule and no rule for an elementary function exists at `ba63d6b4`.
This is a non-polynomial analytic blocker, recorded and not removed.

**The resulting count algebra is checked.** With `logr = ln(rho p^-M)`, `logden = ln(1+a/2)` and
`loginv = ln(1/p)` named by reading, the file checks:

* `the_exit_count_from_the_log_denominator`: `a > 0`, `logden >= a/4`, `logden > 0`,
  `logr <= M loginv` give `logr/logden <= 4 M loginv/a`.
* `the_exit_count_substitutes_the_gap`: `a = kappa p^5` turns `4 M loginv/a` into
  `4 M loginv/(kappa p^5)`.
* `the_ceiling_adds_at_most_one`: the `ceil` adds the `1` of `L <= 1 + 4 M ln(1/p)/(kappa p^5)`.

The identification of the three names with the three logs is a join by reading, and so is the
comparison `ln(rho p^-M) <= M ln(1/p)` for `rho <= 1`: totum has no `log` of a product or a
power. Both are recorded, not claimed.

So after this pass J3 still stands as one `sorry`, with its log half reduced to the single missing
upper bound on `e^u` and its mean value half a non-polynomial analytic step. J1 and J2 are
untouched. The child is not closed, and no count in the audit files, parents, totum or config
is changed.

## 8. J3 is checked (2026-12-17, totum 0.6.0)

* **The log half.** `joins_of_the_tube_entry_lemma` calls `ln_one_plus_x_at_least_half_x` of
  [leaf h5](h5-hyperbolic-max-step.md), shown there from the rate of `ln(1+u) - u/2`
  (`increases`). Its hypotheses, `0 < x <= 1`, and its claim, `log(1+x) >= x/2`, are those of
  J3. With `x = a/2` it gives `ln(1+a/2) >= a/4`, the step section 4 uses.
* **The mean value half.** `a_component_with_a_bounded_rate_moves_at_most_the_bound` shows, by
  `lasts`, that if `z' = g` with `|g| <= M` at every `t`, then `|z(t) - z(0)| <= M t`. Here `g`
  has no rate of its own, so it may be another number at each `t`. Read with `z` a component of
  `r(x, .)` along the segment, `g` its rate and `M = L |v - v'|` (J3 above), at `t = 1` this is
  `|r(x, v) - r(x, v')| <= L |v - v'|`. B2 of section 5 is this for its `N`, with `v' = 0`.

So the program's sorries are J1 and J2. Sections 6 and 7 are kept as they were written. Since
2026-12-17 J1 is leaf h5's sorry `traverse_stays_in_the_neighbourhood`, which the program calls
(J1' in the list of joins). Since 2026-12-18 J2 is leaf h5's sorry
`exact_return_map_has_the_row_form` (J2'), and the program has no sorry of its own.
