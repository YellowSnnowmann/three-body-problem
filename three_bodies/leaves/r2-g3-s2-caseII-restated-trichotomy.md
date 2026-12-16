# r2-g3-s2-caseII-restated-trichotomy: what the Case II leaf really asks

Serves g3-s2 (leaf `m1_fixed_pair_diameter` of m2-frozen-reduces-to-M1). Kind: reduction.

**Status: reduced.** The trichotomy and the equivalence are proved, up to four named joins.
The leaf as written is the same as "kind O is empty in Case II". That is open. A corrected leaf
is stated, and it is a theorem here.

**Round 2 (section 8) goes further, up to three more named joins.**

* The outer radial identity (Lagrange's identity, the outer form of the Kepler identity the task
  asked for) and a bound on the outer angular momentum give **u_n R_n -> c** along far turns.
  So an O orbit has u_n = c/R_n (1 + O(1/R_n)), not only u_n -> 0.
* A **pair virial** over a window of length R_n after a far turn gives
  W - m_i m_j/(2d) - err_n <= u_n <= W - m_i m_j/(2b) + err_n, with err_n of order 1/R_n.
* In Case I this is an **explicit common margin**, so kind O is empty there, by a route that does not
  use the concavity estimate of note 107 section 4. Equivalently: **O in a frozen orbit forces Case II.**
* In Case II the limit pair axis m_i m_j/(2W) lies in [d, b) for all data (checked). So energy,
  angular momentum and the pair virial **cannot** exclude O. Q_II needs the compact passages.

## Sources and joins

| Source | Status |
| --- | --- |
| `m2-frozen-reduces-to-M1.md`, sections 1 to 7 | read (section 5 in full in round 2, for the tide and far-force bounds) |
| `r2-g3-s2-caseII-trip-energy-exchange.md` | read; cited in section 8.5 only, nothing rests on it |
| `LEAF_B.md`, section "B to the encounter problems" | read |
| `the_end_state.totum.py`, the reduction and S1 | read |
| `what_staying_rests_on.totum.py`, `at_a_turn_the_pair_keeps_back` | docstring read; not re-proved; nothing here rests on it |
| `general_theorem.totum.py` classification (three kinds) | read through `LEAF_B.md`; not used in the proofs below |
| Note 107, sections 1, 2, 4 | read through the m2 leaf only. Not reopened. |

No outside paper. The O literature (Sitnikov, Chazy, Alekseev, Llibre and Simo) is
named only for the open question and **not read**. Nothing rests on it.

Round 2 uses no further outside source. It takes the tide and far-force bounds from section 5 of the
m2 leaf (read), and cites `r2-g3-s2-caseII-trip-energy-exchange.md` (read) in its last remark only.

Joins that no program checks (all seven are `sorry` in the `.totum.py`; J5 to J7 are round 2):

1. **J1.** Note 107: on a safe prefix, the gate gives r_ij <= b. (Same as the m2 leaf.)
2. **J2.** The Jacobi equations, and R R'' = |Q'|^2 - R'^2 + Q.Q''. Hand calculus, below.
3. **J3.** Real analysis: a continuous function on a closed interval has a maximum, and at an
   interior maximum of a C^2 function R' = 0 and R'' <= 0.
4. **J4.** "Final departure of k" means R(t) -> infinity, with a limit speed that is positive or
   zero. By reading of `the_end_state` and `fact_what_is_left`.
5. **J5.** With the centre of mass at rest, L = mr q x q' + nu Q x Q' and the kinetic energy is
   mr |q'|^2/2 + nu |Q'|^2/2 (mr = m_i m_j/mu); L and E are conserved. Standard, by hand.
6. **J6.** The pair equation q'' = -mu q/|q|^3 + tau, the bounds |tau| <= 2 m_k |q|/(R - |q|)^3 and
   |Q''| <= M/(R - b)^2 (as in section 5 of the m2 leaf), and e' = q'.tau, (q.q')' = 2e + mu/|q| + q.tau.
7. **J7.** Global existence under no hit; the window bootstrap of section 8.2 (Taylor with integral
   remainder, then continuity); integrating pointwise bounds over the window.

The step from the algebra to the statement (the choice of times in section 4) is hand, written
out below. The program checks only the algebra. Section 3 says which inequality each theorem is.

## 1. Setting and one correction

Case II: d > G0, 2Wd <= m_i m_j. Pair {i,j} frozen. E = -W < 0, no hit (all gaps >= d), and no
final departure of k. By J1, r_ij = |q| <= b for all t. Jacobi coordinates as in the m2 leaf:

    q = x_j - x_i,   Q = x_k - (m_i x_i + m_j x_j)/mu,   R = |Q|,   mu = m_i + m_j,
    M = mu + m_k,    nu = mu m_k / M,   a_i = m_i/mu,   a_j = m_j/mu.

**Correction to the task.** The section must be S = max(S1, 6b), not max(S1, 3b). The factor 3b
was enough for M2 to be empty (F2 of the m2 leaf). For the sign of u at a turn one needs R above
b(5 + sqrt 17)/2, about 4.56 b. The theorem
`the_numerator_is_positive_from_five_b` shows 5b is enough, and 6b gives the constant 2/21.
Raising S is allowed under the same join as in the m2 leaf (section 3 there: `the_end_state` uses only
that S1 is large). I did not re-read that proof for a larger section.

Define a **turn** as a time with R > S, R' = 0 and R'' <= 0 (a local maximum of R beyond S).
Every maximum of R over a whole excursion beyond S is a turn. The `the_end_state` turns (one
per trip) are among these. Section 6 shows the choice does not change the results.

At a turn, with E_pair the energy of {i,j} and u = E_pair - E (as in `the_end_state`).

## 2. Energy at a turn

Energy splits as E = E_pair + K - Phi, where

    K   = nu |Q'|^2 / 2 >= 0                  (outer kinetic energy),
    Phi = m_k (m_i / r_ik + m_j / r_jk) > 0   (interaction of k with the pair).

So **u = Phi - K <= Phi** (`the_energy_split_at_a_turn`). Since r_ik, r_jk lie in [R - b, R + b]
(|q| <= b, and the gaps from k are within a_j|q|, a_i|q| of R), with c = m_k mu:

    c/(R + b) <= Phi <= c/(R - b).                                       (1)

The upper bound is `the_interaction_is_between_two_bounds`. So

    **u <= c/(R - b).**                                                  (U)

## 3. A lower bound from R'' <= 0

At R' = 0 the second derivative gives R R'' = |Q'|^2 + Q.Q''. Now (J2)

    Q'' = -(M/mu) [ m_i F(Q + a_j q) + m_j F(Q - a_i q) ],   F(x) = x/|x|^3.

For a point x = Q + (small) with |x| >= R - b: F(x).Q = x.Q/|x|^3 <= R/|x|^2 <= R/(R - b)^2.
So -Q.Q'' <= (M/mu)(m_i + m_j) R/(R - b)^2 = M R/(R - b)^2. R'' <= 0 gives |Q'|^2 <= -Q.Q'', so

    |Q'|^2 <= M R/(R - b)^2,   K <= mu m_k R / (2 (R - b)^2).     (checked: `the_turn_gives_a_bound_...`)

With (1):

    u = Phi - K >= c/(R + b) - c R/(2 (R - b)^2) = c (R^2 - 5 b R + 2 b^2) / (2 (R + b)(R - b)^2).

The numerator is positive for R >= 5b. For R >= 6b the ratio R^2 - 5bR + 2b^2 over R^2 is at least
8/36 (it falls with b/R, and b/R <= 1/6), and (R + b) <= 7R/6, (R - b)^2 <= R^2. So

    **u >= (2/21) c / R   for every turn.**                              (L)

This is `the_margin_at_a_turn_is_positive_from_six_b` (checked exactly, for all R >= 6b, b, c > 0).
No Case II hypothesis is used. Only the frozen bound r_ij <= b (J1).

**Remark.** The radial identity of the m2 leaf, `the_kepler_radial_identity` (2 e r^2 + 2 mu r -
c^2 = r^2 rdot^2 >= 0), is the decomposition |Q'|^2 = R'^2 + L_out^2/R^2 for the inner pair. For the outer
motion I use the same kinematic splitting, but at a turn only through R'' <= 0 as above. The outer
motion is not Kepler, so the identity is not applied to it directly. The two-sided bound (U), (L) replaces it.
Section 8.1 applies the kinematic part of the identity to the outer vector, with a bound on the outer
angular momentum, and gets the sharp form u_n R_n -> c.

So at every turn

    (2/21) c / R_n <= u_n <= c / (R_n - b),    in particular u_n > 0.   (2)

That is: u_n is of the order 1/R_n, in both directions.

## 4. The theorem

**Theorem T.** Let the orbit be in the frozen Case II setting of section 1, with E < 0, no hit,
no final departure (R does not tend to infinity, i.e. liminf R < infinity). Then exactly one of:

* **B.** sup R < infinity. The diameter is bounded (r_ik, r_jk <= R + b, r_ij <= b; and the time
  inside R <= S is bounded by S + b). And inf over turns of u_n >= (2/21) c / sup R > 0.
  (If there are no turns, inf is +infinity.)
* **O.** sup R = infinity. There are infinitely many turns, R_n is unbounded along them, and
  u_n > 0 with inf u_n = 0, u_n -> 0 along any subsequence with R_n -> infinity.

And: **a common margin** (some e > 0 with u_n >= e at every turn) **holds iff the orbit is B.**

*Proof.* Exclusive: sup R is finite or not. Exhaustive: the same.

(B gives a margin.) Every turn has R_n <= sup R, so (L) gives u_n >= (2/21) c/ sup R.

(Margin gives B.) Suppose u_n >= e at every turn and the orbit is not B. Then sup R = infinity,
and liminf R < infinity (no final departure). By (U), every turn has e <= c/(R_n - b), so
R_n <= R* := b + c/e (`a_margin_bounds_the_turn_radius`). Choose C with R < C at arbitrarily late
times, and t3 with R(t3) < C. Let M0 > max(C, S, R*) and M0 above the maximum of R on [0, t3] (compact).
Since sup R = infinity there is t1 > t3 with R(t1) > M0. Pick t2 > t1 with R(t2) < C. R is
continuous on [t3, t2], with R(t3), R(t2) < C < M0 < R(t1). So its maximum is at an interior
time, where R > M0 > S, R' = 0, R'' <= 0 (J3; R > 0, so R is smooth). That is a turn with R > R*.
This contradicts R_n <= R*.

(O has the stated turns.) The same argument, with no margin assumed, gives for every M0 a turn with R_n > M0. So there
are infinitely many turns, with R_n unbounded. By (U), u_n <= c/(R_n - b) -> 0 along any
subsequence with R_n -> infinity. By (L) u_n > 0 for every n. So inf u_n = 0 (an infimum of positive
numbers that has a subsequence tending to 0). QED

Corollaries, all from (2):

* **C1.** inf_n u_n > 0 iff sup_n R_n < infinity.
* **C2.** If inf_n u_n = 0 then sup_n R_n = infinity. Proof: take u_n -> 0 along a subsequence.
  By (L), R_n >= (2/21) c/u_n -> infinity (`a_small_margin_means_a_large_radius`). Note u_n > 0 always,
  so inf = 0 is not attained and a subsequence exists. This is the claim "inf u_n = 0 gives unbounded
  turn radii", and it needs no assumption that u_n -> 0 along the whole sequence.
* **C3.** If sup_n R_n < infinity then inf_n u_n > 0. This is (L) with R_n <= sup R.
* **C4.** The product u_n R_n lies in [(2/21) c, c R_n/(R_n - b)]. Both ends tend to constants. So
  "u_n small" and "R_n large" are the same thing, to a fixed factor.

## 5. The leaf as written

The leaf in the m2 file reads:

> **m1_fixed_pair_diameter.** Let d > G0 and 2Wd <= m_i m_j. Suppose the orbit has no final
> departure. Then there is a common margin at every turn beyond max(S1, 3b).

By Theorem T this is: **for every such orbit, B holds**, that is **kind O is empty in Case II**.

* It is **not false by the work here**. It is false iff some Case II orbit is of kind O.
  Nobody has shown one for an exact rational start, and nobody has shown none.
  (The task said "false unless the exclusion is a theorem". That is too strong: its truth
  value is the open question. It is unproved, and it is not a lemma.)
* It is **not a diameter bound in the old sense**: Case II contains escapes (m2 leaf, section 5),
  and the claim is only for orbits with no final departure.
* It **depends on node O.** To prove it one must prove O empty. The nodes O1, O2 are
  built to certify an O instance, and give no way to exclude it. So no proof of the leaf can come from them.
  M for Case II is the exclusion of what O certifies.
* In Case I O is empty (note 107 section 4, a diameter bound; join J1 and the m2 leaf).
  So O in a frozen orbit can occur only in Case II. A necessary look at this: along a
  subsequence of turns u_n -> 0, so E_pair(n) -> E: the binding of the pair tends to the
  whole binding W. Its Kepler axis tends to m_i m_j/(2W) >= d in Case II. In Case I that axis is below d,
  a pair of that axis cannot keep all gaps above d with the far body away. This was a consistency
  remark in round 1. Section 8.3 now proves it (Corollary O-II), up to J1 and J5 to J7.

## 6. The corrected leaf

> **m1_fixed_pair_diameter, restated.** For every Case II orbit with E < 0, no hit, and no final
> departure of k, **either** there is a common margin at every turn beyond S = max(S1, 6b), and then the
> diameter is bounded, **or** the orbit is of kind O: sup R = infinity, infinitely many turns,
> inf_n u_n = 0, u_n R_n between (2/21) c and c R_n/(R_n - b).

This is Theorem T. It is proved, conditional on J1 to J4. In `LEAF_B.md` terms:
"R and M together are equivalent to bounded diameter" (read there) is shown here in the frozen case,
without the quoted theorem `at_a_turn_the_pair_keeps_back`.

**Choice of turn.** If turns are restricted to the maximum of R on each maximal excursion beyond S
(as `the_end_state`), the results are the same. Margin on all local maxima implies margin on
excursion maxima. Conversely a margin e on excursion maxima gives R <= R* there, so all local maxima
beyond S are at most R*, and (L) gives u >= (2/21) c/R* on all turns. The argument for O uses an
excursion maximum (the interior maximum over [t3, t2]) is at most the excursion maximum).
An infinite excursion that never returns and has no maximum is monotone in the end. If it is bounded
it is kind B. If not, it is a final departure and excluded.

## 7. The open question

> **Q_II.** Is kind O empty in Case II? That is: for any exact rational start with masses
> m_i > 2 m_k (necessary, by L1 of the m2 leaf), d > G0, 2Wd <= m_i m_j, E < 0, no hit, and no final
> departure of k, is it true that sup R < infinity?

What is known by reading, and what is not:

* Nothing here shows O is non-empty, or that a Case II start of kind O exists (real or rational).
* Oscillatory motions exist in related problems (Sitnikov, restricted problems). I have not read those
  sources. Whether they can have the pair frozen with the gate d > G0 is not shown. Nothing here rests on that.
* For exact rational starts, nullness arguments cannot exclude O (r7-soft-exclusion-impossible, known from the
  README row only, not read). O1 (read in its head only) is
  said in the README to prove the one-sided piece that O2 needs. I did not compare it with Theorem T.
* A proof of Q_II "yes" is a statement that no Case II orbit oscillates. A proof of "no" needs one start
  with infinitely many turns whose R_n diverge, with the pair frozen. The second is node O's job
  (O1 to O3). The first needs a Lyapunov-type quantity for the outer motion.

**Where this leaves g3-s2.** The unproved content of the leaf is exactly Q_II. A start with a certified
invariant set J (B) gives a margin and an instance of B. For a start that is not certified B, the
alternatives are B uncertified or O, and a method cannot tell them apart without Q_II or a certificate.

## 8. Round 2: the outer identity and the pair virial

Same setting as section 1. Write mr = m_i m_j/mu (so mr mu = m_i m_j), and
Um = (m_i m_j + m_i m_k + m_j m_k)/d, the largest value of U = sum m m / r under no hit.

### 8.0 Two bounds that hold at all times

**Pair speed.** By J5 the kinetic energy is mr |q'|^2/2 + nu |Q'|^2/2 = E + U <= Um - W. So

    |q'|^2 <= V^2 := 2 (Um - W)/mr.                    (`the_pair_speed_is_bounded`)

**Outer angular momentum.** By J5, L = Lp + Lo with Lp = mr q x q', Lo = nu Q x Q'. Then
|Lp| <= mr |q| |q'| <= mr b V, so

    |Lo| <= Lam := |L| + mr b V                         (`the_outer_angular_momentum_is_bounded`)

at every time. Lam depends only on the data.

### 8.1 The outer radial identity: u_n R_n -> c

Lagrange's identity |Q|^2 |Q'|^2 = (Q.Q')^2 + |Q x Q'|^2 (`lagrange_identity_in_space`, checked as
a polynomial identity) is the kinematic core of the Kepler radial identity of the m2 leaf,
2 e r^2 + 2 mu r - c^2 = r^2 rdot^2. Applied to the outer vector Q with R R' = Q.Q', it reads
nu^2 R^2 |Q'|^2 = nu^2 R^2 R'^2 + |Lo|^2. At a turn R' = 0, so

    K = nu |Q'|^2/2 = |Lo|^2/(2 nu R^2) <= Lam^2/(2 nu R^2).   (`at_a_turn_the_outer_kinetic_energy_is_angular`)

This needs only R' = 0, not R'' <= 0, and not the Jacobi equations J2. With (1) and u = Phi - K,
for every turn with R >= 2b:

    c - (c b + Lam^2/(2 nu))/R  <=  u R  <=  c + 2 c b/R.      (`u_times_R_tends_to_c`)

**Theorem A.** Along any sequence of turns with R_n -> infinity, u_n R_n -> c. In particular an O
orbit has u_n = c/R_n (1 + O(1/R_n)) along its far turns. Also u > 0 at every turn with R >= b and
R > Lam^2/(nu c) (`the_turn_margin_is_positive_beyond_an_angular_threshold`).

Remarks.

* This is the proof the task asked for, "with the Kepler-type radial identity", in its correct form:
  the identity is used for the outer vector, where it is exact, and the outer energy is never
  assumed to be Kepler. The section-3 bound (L) is kept: its threshold 6b does not depend on L.
* The outer orbit at a far turn is therefore close to a radial parabola in the sense that its
  binding u is close to the whole interaction c/R. In O the outer motion is asymptotically
  parabolic at its apocentres. This is the usual picture of oscillatory motion. It is a reading of
  Theorem A, not a further claim.
* C2 of section 4 (inf u_n = 0 forces sup R_n = infinity) now also follows from Theorem A for turns
  beyond the angular threshold: u_n -> 0 along a subsequence and u_n R_n >= c/2 there.

### 8.2 The pair virial at a far turn

Fix a turn at time t_n with R_n >= max(1, 4b, 32M, S). Look at the window [t_n, t_n + T] with
T = R_n. The motion exists for all time (J7).

**The window stays far** (J7 for the bootstrap; the algebra is `the_window_stays_far`). Since
Q(t_n).Q'(t_n) = 0, |Q(t_n) + s Q'(t_n)| >= R_n, so R(t_n + s) >= R_n - (s^2/2) sup |Q''|. While
R >= R_n/2, J6 gives |Q''| <= M/(R_n/2 - b)^2 <= 16 M/R_n^2. For s <= R_n and R_n >= 32M this gives
R >= 3 R_n/4 > R_n/2, so by continuity R >= 3 R_n/4 on the whole window. Then R - b >= R_n/2 and the
tide satisfies |tau| <= 2 m_k b/(R - b)^3 <= 16 m_k b/R_n^3. So G := integral of |tau| over the
window is at most 16 m_k b/R_n^2.

**The virial.** Write e = |q'|^2/2 - mu/|q|, so that E_pair = mr e and u_n = W + mr e(t_n). By J6,
(q.q')' = 2e + mu/|q| + q.tau. Integrate over the window, with I1 = integral of mu/|q|,
Ie = integral of e, Iq = integral of q.tau, P0, P1 the end values of q.q':

    P1 - P0 = 2 Ie + I1 + Iq.

The hypotheses are: d <= |q| <= b (no hit, J1), so mu T/b <= I1 <= mu T/d; |P0|, |P1| <= b V;
|Iq| <= b G; and |e(t) - e(t_n)| <= V G since e' = q'.tau, so T(e0 - VG) <= Ie <= T(e0 + VG). The
algebra (`the_pair_virial_over_a_window`, checked) gives

    mu/(2b) - err <= -e(t_n) <= mu/(2d) + err,      err = b V/T + b G/(2T) + V G.

With T = R_n and the bound on G (`the_window_error_at_length_R_n`, checked):

    err_n <= b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2.

Multiply by mr and use u_n = W - mr (-e(t_n)):

**Theorem V.** At every turn with R_n >= max(1, 4b, 32M, S),

    W - m_i m_j/(2d) - mr err_n  <=  u_n  <=  W - m_i m_j/(2b) + mr err_n.

In words: at a far turn the pair, averaged over a window that is long for the pair and short for the
outer orbit, has its Kepler axis a_p = m_i m_j/(2 |E_pair|) between d and b, up to O(1/R_n).

### 8.3 Case I: kind O is empty, with an explicit margin

Let delta = W - m_i m_j/(2d). Case I is delta > 0. Put

    R_I = max(1, 4b, 32M, S, 6 mr b V/delta, 48 mr m_k b^2/delta, 96 mr m_k b V/delta).

At a turn with R_n >= R_I each of the three error terms is at most delta/6, so mr err_n <= delta/2
and u_n >= delta/2 (`case_one_turns_far_out_keep_a_margin`, checked). By (U), u_n (R_n - b) <= c, so
R_n <= b + 2c/delta (`a_far_turn_in_case_one_is_not_too_far`, checked). Hence **every** turn has

    R_n <= R_max := max(R_I, b + 2c/delta),

and by (L) every turn has u_n >= (2/21) c/R_max. By Theorem T the orbit is of kind B.

**Corollary O-II.** If a frozen orbit (E < 0, no hit, no final departure) is of kind O, then
2 W d <= m_i m_j, that is, it is in Case II. (`kind_O_is_empty_in_case_I_by_the_pair_virial`.)

This turns the consistency remark of section 5 into a theorem, up to J1 and J5 to J7. It does not
use the concavity estimate of note 107 section 4, which the m2 leaf quotes for the Case I diameter
bound. It still uses the gate (J1) for r_ij <= b. So it is an independent check on the Case I
conclusion, with a margin that is explicit in the data.

### 8.4 Case II: the static bounds cannot exclude O

As R_n -> infinity, Theorem V says W - m_i m_j/(2d) <= liminf u_n and limsup u_n <= W - m_i m_j/(2b).
An O orbit has u_n -> 0 along a subsequence. So it needs

    d <= a_W := m_i m_j/(2W) <= b.

The left half is the Case II inequality. The right half always holds: with A = m_j m_k,
B = m_i (m_j + m_k), d W > A (from d > G0) and b (W - A/d) = B (note 107, read through the m2 leaf),
2 W b > 2 B > m_i m_j. So a_W lies in [d, b) for every Case II datum
(`case_two_puts_the_limit_axis_in_the_window`, checked; the example is the m2 start, with W = 164).

So in Case II:

* the energy split, the outer radial identity with bounded angular momentum, and the pair virial
  are all consistent with u_n -> 0 (`in_case_II_the_virial_does_not_exclude_O`);
* the Case I / Case II split of note 107 is exactly the threshold of the pair virial. That is why
  Case II is the hard case, and why the m2 leaf found a Case II escape.

These are statements about the bounds of this file. They do not show that an O orbit exists in
Case II. A limit object that meets every bound here is a circular pair of axis a_W in [d, b) with
k at rest at infinity, and an outer angular momentum chosen to make up L. That is a remark about
the bounds, not about the motion.

### 8.5 The open question, sharpened

> **Q_II (sharpened).** In Case II (m_i > 2 m_k, d > G0, 2 W d <= m_i m_j), for an exact rational
> start with no hit and no final departure, can there be turns with R_n -> infinity? By Theorem A
> and Theorem V such turns have u_n R_n -> c, and the pair Kepler energy at them tends to -W,
> with axis tending to a_W in [d, b).

What Q_II now needs is information the static bounds do not carry: the change of u over a compact
passage. That is the question Q_exch of `r2-g3-s2-caseII-trip-energy-exchange.md` (read): a
state function G with |G| <= C u^3 such that u - G is invariant over the whole step would give
"yes". A "no" needs one start whose far turns diverge, which is the job of node O (O1 to O3).
Neither is shown here.

### 8.6 Status of each piece

| Piece | Status |
| --- | --- |
| Energy split, (U), (L), margin and radius bounds | checked (algebra), on J1, J2 |
| Theorem T (B or O, margin iff B) | proved on J1 to J4; the choice of times is hand |
| Leaf as written equals "O empty in Case II" | proved (reading of Theorem T) |
| Theorem A, u_n R_n -> c | checked (algebra), on J1, J5 |
| Theorem V, pair virial at a far turn | checked (algebra), on J1, J5, J6, J7 |
| Case I: explicit margin, O empty | checked (algebra), on J1 to J7 |
| Case II: a_W in [d, b) for all data | checked (algebra) |
| Q_II | **open** (named sorry) |

## 9. Checks

~~~sh
uv run totum three_bodies/leaves/r2-g3-s2-caseII-restated-trichotomy.totum.py
uv run totum --sorries three_bodies/leaves/r2-g3-s2-caseII-restated-trichotomy.totum.py
~~~

The first runs with no false claim: 33 theorems, 14 resting on a sorry, 24 on assumptions.
`--sorries` lists eight: J1 `note_107_gate_gives_r_ij_below_b`, J2
`the_jacobi_equations_and_the_radial_second_derivative`, J3 `a_maximum_of_R_over_an_interval_is_a_turn`,
J4 `a_final_departure_is_R_going_to_infinity`, J5
`the_jacobi_split_of_angular_momentum_and_kinetic_energy`, J6 `the_pair_equation_and_its_two_identities`,
J7 `the_window_after_a_far_turn`, and the open `is_kind_O_empty_in_case_II`. The program checks the
algebra. The choice of times in Theorem T and the window bootstrap are hand. No float is used.
