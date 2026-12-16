# r2-g9-t3: B, P, O cover the promise set, and P has the shape J2 needs

Node g9-t3, kind textbook. Status: **proved**, by hand, with Chazy's
classification **not used**. The statement is true as written, with the
readings fixed in Section 1. Two textbook steps are named `sorry`s in the
program. One block of far-body bounds is taken from
`fact_what_is_left.totum.py` by reading.

## Joins made by reading, and sources

- J-A. Hand join. "size" is the largest of the three distances, a
  continuous function of t. B, O, P are the three cases of its limsup and
  liminf. The program checks the case split on the four finite or infinite
  pairs. That these are limits of that function is by reading.
- J-B. Textbook, `sorry` `a_connected_half_line_has_one_close_pair`.
  A half line is connected, so it is not the union of two disjoint
  non-empty closed sets.
- J-C. Textbook, `sorry` `the_jacobi_split_of_the_energy`.
  E = E_pair + h - c (Section 3). Vector calculus.
- J-D. Hand join. The unknowns of the program (E_pair, h, c, W) are the
  quantities of the same names here.
- J-E. Textbook. For three bodies the only singularities of a solution
  are collisions (Painleve). So "no collision at any t >= 0" means the
  solution exists on [0, infinity). Not used by a program, and not read.
- J-F. Hand join. The far-body facts of Section 4 are statements of
  `fact_what_is_left.totum.py`: `the_far_body_is_pulled_between_two_bounds_
  beyond_an_explicit_size`, `the_far_body_is_pulled_as_by_one_mass`,
  `the_spin_of_the_far_body_is_bounded`, `a_far_body_goes_out_or_turns_back`.
  They are proved there with no `sorry` (I read their statements and
  docstrings, and `the_split_is_by_plain_logic`). I did not re-audit each
  proof. A leaf program cannot `use` that file, so the program does not
  call them. **Review fix:** the repo's spin bound
  (`the_spin_of_the_far_body_is_bounded`) uses the hit distance d > 0, which
  this lemma does not assume. It is replaced here by the d-free bound of
  Section 4, (ii-spin). The other facts use distances only.
- J-G. Hand join, a sketch only, not needed for the lemma. The rate
  t^(2/3) in Section 6.

Sources and whether they were read:

- Chazy 1922, Alekseev (1976 survey), Marchal and Saari 1976, Saari and
  Xia survey: **not read**, cited from memory. **Nothing rests on them.**
  They are used in Section 7 only to say which of their names this proof
  lands on.
- `notes/5-is-there-a-method-for-every-start.md`, section 4 (the unique
  close pair argument, a = P / e): read.
- `three_bodies/general_theorem.totum.py`, `fact_what_is_left.totum.py`
  (docstrings and the statements named above): read.
- `r1-parabolic-asymptotics.md`: only its README line was read.

## 1. The statement, and what had to be fixed

Setting. Masses m1, m2, m3 > 0, gravity G, planar or spatial. The start has
E < 0. There is no collision for any t >= 0, so the solution exists on
[0, infinity) (J-E). Let r_ij be the distances and

    S(t) = max(r12, r13, r23)       the size.

Readings that the statement needs (without them it is vague, not false):

1. **Size** is the largest distance. Any norm-equivalent choice (diameter,
   radius of gyration) gives the same three classes, since they bound each
   other up to constants. I use the largest distance.
2. **Escape with positive limit speed.** There is a body k, and the other
   two stay at bounded distance from each other, and the speed of body k
   relative to the centre of the other two has a limit l > 0. The promise
   X excludes this. This is the reading of "speed to spare" in
   `general_theorem.totum.py`.
3. **Bound pair.** The pair energy E_pair(t) = (mu/2)|r'|^2 - G m_i m_j / r_ij
   is below a negative number from some time on. (It is not constant: the
   far body disturbs the pair.)
4. **Relative speed of the leaver.** The speed of body k relative to the
   centre of mass of the other two. It is |R'| in Section 3. Its radial part
   is d|R|/dt.

The three classes, for a forward orbit in X:

- **B**: limsup S < infinity.
- **O**: limsup S = infinity and liminf S < infinity.
- **P**: S(t) -> infinity.

**Lemma.** Let the start have E < 0, no collision for t >= 0, and no
escape with positive limit speed.

(a) Exactly one of B, O, P holds.

(b) If P holds, there are a body k (the leaver) and a time T such that
for t >= T: the other two form one fixed pair {i, j}, r_ij(t) <= a with
a = G(m1 m2 + m1 m3 + m2 m3) / |E|; both r_ik and r_jk tend to infinity;
E_pair(t) <= E/2 < 0; the speed of k relative to the pair tends to 0; and
E_pair(t) -> E.

(c) Conversely, if one body leaves and the other two stay bounded, then S
tends to infinity (trivial), so P holds. So P, defined by S -> infinity,
is the same as "one body leaves a bound pair, with relative speed tending
to 0".

(b) uses the promise. (a) and (c) do not use the promise or E < 0.

No correction to the statement is needed. A weaker reading would be wrong:
"S -> infinity" alone does **not** give speed -> 0 without the promise.
With l > 0 allowed, S -> infinity also holds for hyperbolic-elliptic
motion. The promise is exactly what removes it.

## 2. (a): the cover and the disjointness are logic

limsup S and liminf S are in [0, infinity] with liminf <= limsup.

- limsup finite: B.
- limsup infinite and liminf finite: O.
- liminf infinite: P (then limsup is infinite too).

These three cases do not overlap and use every case. So (a) is a tautology
on the function S. This is the whole "cover". The program
`the_cover_is_the_case_split` checks the four pairs.

The content is only that P has the shape of (b), because J2 and the
P semidecider use that shape. That is Sections 3 to 5. Chazy's list is not
needed for this, as Section 7 says.

## 3. (b), steps 1 to 3: one close pair, fixed, bound

**Step 1. Some pair is within a at every time.** E = T - U with T >= 0, so
U = T + |E| >= |E|, where U = G sum of m_i m_j / r_ij over the three pairs.
Put P0 = m1 m2 + m1 m3 + m2 m3 and a = G P0 / |E|. If every r_ij > a, then
each term G m_i m_j / r_ij < |E| m_i m_j / P0, and the sum is less than
|E|. That contradicts U >= |E|. So some r_ij <= a. This is the first
step of `the_nearest_pair_is_at_most_this_far`, with a = rho0, and of notes/5,
section 4.

**Step 2. When S > 2a, exactly one pair is within a.** Two different pairs
among three bodies share a body. If both are within a, the third distance is
at most 2a by the triangle inequality, so S <= 2a. This is
`two_near_pairs_mean_a_small_size`. With Step 1, when S > 2a there is exactly
one pair within a.

**Step 3. The close pair is the same from some time on.** Let S -> infinity.
Choose T with S(t) > 2a for t >= T. Put C_ij = { t >= T : r_ij(t) <= a }.
Each C_ij is closed (r_ij is continuous). They are pairwise disjoint and
their union is [T, infinity) (Steps 1, 2). The half line is connected, so
only one C_ij is non-empty (J-B). Call it {1,2}; the leaver is 3. So
r_12 <= a for all t >= T, and r_13, r_23 > a.

Since S > 2a >= r_12, the maximum is r_13 or r_23. And
|r_13 - r_23| <= r_12 <= a. So both go to infinity. Hence "exactly one body
leaves": the pair {1,2} stays within a (before T it is bounded by
continuity on [0,T]), and body 3 recedes from both.

This step did not use the hit distance d. (The spin bound of Section 4
is also d-free, by (ii-spin).) No collision is enough. (The program
`far_body_cannot_change` in the repo uses d > 0 for a stronger statement:
for any start it holds a window of 20 a. Not needed here.)

**Step 4. The pair is bound.** Let r = r_2 - r_1 (so mu = m1 m2 / (m1 + m2)),
and R = r_3 - (centre of mass of 1 and 2), nu = m3 (m1 + m2) / M. Then
T = (mu/2)|r'|^2 + (nu/2)|R'|^2 and U = G m1 m2 / r_12 + c with
c = G m3 (m1 / r_13 + m2 / r_23). So (J-C)

    E = E_pair + h - c,    h = (nu/2)|R'|^2 >= 0,    c >= 0.

Now r_13, r_23 -> infinity gives c -> 0. So for t large, c <= |E|/2, and
E_pair = E - h + c <= E + c <= E/2 < 0.
The program `the_pair_is_bound_once_the_far_body_is_far` checks this
inequality. So the pair {1,2} is bound in the sense of reading 3.

## 4. (b), step 5: the far body has a limit speed

Write R = |R| (the distance of body 3 from the centre of the pair), and
K = G M with M the total mass. J-F lists the facts that are used. They hold
once S is above an explicit size L1 (which is S1 or 20 a, plus 2a), and the
pair is within 2a:

- (i) R'' <= -K / (2 R^2) < 0 (the far body is pulled as by one mass).
- (ii) The spin j of the far body, taken per unit of its reduced mass, is
  bounded, and R'' + K / R^2 <= C / R^3 for a constant C that depends on
  a, K and the spin bound.
- (ii-spin) The spin bound without d (review fix; the repo's version uses
  d > 0 through T <= G P0 / d, which "no collision" does not give, since
  the distances need not stay above a fixed d). From Step 4, for t >= t0
  we have E_pair < 0, so the pair kinetic energy (mu/2)|r'|^2 is at most
  G m1 m2 / r12. The pair spin is Lp = mu r x r', so
  |Lp|^2 <= mu^2 r12^2 |r'|^2 <= 2 mu G m1 m2 r12 <= 2 mu G m1 m2 a.
  The total spin L is conserved, and in the frame of the centre of mass it
  is Lp plus the spin Lf of the far body, so |Lf| <= |L| + |Lp| is bounded
  and j = Lf / (reduced mass of 3) is bounded. (Hand join, same size as the
  repo's step; not checked by a program.)

Step 5a. **R' >= 0 from some time on.** S -> infinity, so R >= L1 from some
time t1 on. Suppose R'(t0) < 0 for some t0 >= t1. By (i), R' is strictly
decreasing there, so R'(t) <= R'(t0) < 0 for t >= t0. Then R falls at least
linearly, and reaches the size S1 < L1 in finite time. That contradicts
R >= L1 for t >= t1. So R' >= 0 for t >= t1. (This is the "goes out, or
turns back" split of `a_far_body_goes_out_or_turns_back`.)

Step 5b. **R'^2 has a limit.** Put Phi = R'^2/2 - K/R + C/(2 R^2). Then
Phi' = R' (R'' + K/R^2 - C/R^3) <= 0 by (ii) and R' >= 0. Also
Phi >= -K/R >= -K/L1 for R >= L1, so Phi is bounded below. A bounded
nonincreasing function converges: Phi -> Phi_inf (the `settles` step of the
repo). Since R -> infinity,
R'^2/2 = Phi + K/R - C/(2R^2) -> Phi_inf, and Phi_inf >= 0. Put
l = sqrt(2 Phi_inf) >= 0. So R' -> l.

Step 5c. **The full relative speed.** |R'|_vec^2 = R'^2 + j^2 / R^2 (radial
plus tangential), and j is bounded and R -> infinity. So the full relative
speed of body 3 also tends to l.

## 5. (b), step 6: the promise forces l = 0

If l > 0, body 3 leaves with limit speed l > 0, and the other two stay
within a of each other for ever (Step 3), with bounded pair distance and a
bound pair (Step 4). That is the escape with positive limit speed of
reading 2. The promise excludes it. So l = 0.

Then h = (nu/2)|R'_vec|^2 -> 0 and c -> 0. So for each delta > 0,
h <= delta and c <= delta from some time on, and from E_pair = E - h + c,
E - delta <= E_pair <= E + delta. So **E_pair -> E**. The program
`with_limit_speed_zero_the_pair_energy_tends_to_E` checks this inequality.

This ends (b). (c) is trivial: if r_13, r_23 -> infinity with r_12 bounded,
S -> infinity. So in X the class P is exactly the shape that J2 needs: one
fixed leaver, one fixed bound pair, speed tending to 0, pair energy tending
to E.

## 6. The partial classes, and the rate (not needed)

No reduction by "partial" classes is used in this proof. Everything with
S -> infinity and E < 0 is handled directly in Sections 3 to 5, so there is
no partial case left over: the proof lands in one of two cases only,
l = 0 (shape of (b)) or l > 0 (excluded by the promise).

The rate. J-G (sketch). With R' >= 0 and (ii), for t >= t1,
0 <= Phi(t) - Phi_inf = integral from t to infinity of (-Phi') dt, and
-Phi' <= R' * 2C / R^3 (using the two bounds R'' + K/R^2 between
-C/R^3 and C/R^3; the lower one needs the matching lower bound on R'', in
the repo as the 3K/2 side, which is cruder than needed and might give a
worse constant). So Phi - Phi_inf = O(R^-2) and, with Phi_inf = 0,
R'^2 R / (2K) -> 1. Hence R^(3/2) has derivative -> (3/2) sqrt(2K), and
R ~ (9K/2)^(1/3) t^(2/3). This is the parabolic law, and
`r1-parabolic-asymptotics` is the leaf for it. I did not re-check the
sketch against that leaf. The sketch is needed only for the next remark.

## 7. How this meets Chazy's names (from memory, unread)

As I remember Chazy's seven final motions for three bodies: bounded (B),
oscillatory (OS: limsup r = infinity, liminf r < infinity), hyperbolic (H),
hyperbolic-parabolic (HP), hyperbolic-elliptic (HE), parabolic (P),
parabolic-elliptic (PE). None of this is used above, and I did not read it.

- Our B is Chazy's B, and our O is OS. They are the same two cases of
  limsup and liminf of the size.
- With S -> infinity and E < 0, Section 3 shows one pair stays within a
  for ever, and body 3 leaves it. As I remember, H, HP and P need at least
  two of the three pairs, or all three, to grow without bound. Here
  r_12 is bounded, so none of them occurs, with no use of the energy
  limit. What is left is one body leaving a bound pair. By Section 5 that
  is HE if l > 0 and PE if l = 0.
- So **our P is PE** (with the rate J-G), and HE is the promise's
  exclusion. The promise "no escape with positive limit speed" is exactly
  "not HE". Under it, E < 0 and S -> infinity are the same as PE.
- "Partial" classes (a sub-system of a larger system escaping while others
  do not) matter for n >= 4 as I recall. For n = 3 each of them is a case
  covered by Section 3: the only sub-system is the pair, and it is bound.
  So a partial hyperbolic motion with bound pair and E < 0 is HE
  (excluded) and a partial parabolic motion with bound pair is PE (our P).

Whether Chazy's list is complete (every orbit is in one of the seven) is
not used. Our (a) is a tautology, and (b) is proved from the equations
directly. So the repo does not depend on that theorem here, as
`general_theorem.totum.py` already says: its three kinds rest on no
`sorry`.

## 8. What this does and does not give the t3 leaf

- J3 of the t3 leaf (the trichotomy hypothesis) holds on X: X is the
  disjoint union of B, O, P. No gap in X is left for the semideciders.
- J2 and the P branch can be stated: in P there is one fixed leaver and one
  fixed bound pair, the speed goes to 0, and E_pair -> E.
- Not shown, and not claimed: that any of B, P, O is recognized in finite
  time. The definition of P is a Pi-2 statement about the orbit. This lemma
  only says that the three classes are the right ones.
- The hit distance d of the repo is stronger than "no collision". In the
  proof above only "no collision" is used. If a source states the promise
  with d, this lemma is also true there.

## 9. Check

    uv run totum three_bodies/leaves/r2-g9-t3-chazy-partition.totum.py
    uv run totum --sorries three_bodies/leaves/r2-g9-t3-chazy-partition.totum.py

The program is "not finished": two `sorry`s (J-B and J-C), each a
textbook step. The inequalities of Steps 4 and 6 and the case split of
Section 2 are checked. The rest is by hand as listed at the top.
