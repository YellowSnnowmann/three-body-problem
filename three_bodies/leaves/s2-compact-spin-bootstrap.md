# Leaf S2: a spin bootstrap on a compact segment

Serves node S2 of `LEAF_B.md` (finite-segment half). Program:
`s2-compact-spin-bootstrap.totum.py` (run `uv run totum FILE`, and `--sorries`).

**Status: proved-conditional.** Every inequality is shown by program. The spin rate
from the equations of motion (J1) is now shown by program too (2026-12-16, item 9 of the
program), up to two joins by reading, J1a and J1b below. One step is read and is a named
`sorry`: the continuation argument in time (J3). It is standard and is written out in
section 4 by hand.

## Sources and joins (read first)

| Item | Status |
| --- | --- |
| `three_bodies/notes/13-j-nohit.md` sections 1-2 | **read.** Lemma T, the tide torque, `a_pair_has_a_least_size_from_its_spin`, `a_spin_floor_keeps_a_bound_pair_apart` are taken from it. I re-proved Lemma T here (item 1 of the program). |
| `three_bodies/j_nohit.totum.py` | read in part (head, 140 lines). Nothing here rests on its unread part. |
| Textbooks (Jacobi coordinates, ODE continuation) | **not read.** Used as standard facts in J2, J3. Marked as hand joins. |

Joins made by reading, not checked by any program:

- **J1.** The spin rate. With q = x_i - x_j, the relative acceleration is the central pair
  pull plus G m_c (g(x_c - x_i) - g(x_c - x_j)), g(x) = x/|x|^3. The central part has
  q x q = 0. So d(n q x q')/dt = n G m_c q x (g(a) - g(b)), and |d|s|/dt| is at most its size.
  **Now checked** (program item 9, totum 0.4.0 and main): from Newton's equations for the three
  bodies in space, the checker works out the rate of each axis of the spin vector and shows it
  is n G m_c q x (g(a) - g(b)), and the rate of its square is twice the spin times that. A
  vector l that moves at rate w and is not 0 has (d|l|/dt)^2 <= |w|^2; |p x e| <= |p||e|;
  a - b = -q; and A^4 B^4 |g(a) - g(b)|^2 = A^4 + B^4 - AB(A^2 + B^2 - c^2) with c = |a - b| and
  c^2 >= (A - B)^2, so item 1 applies (put in by `where`). A last scalar step multiplies these
  into |d s/dt|^2 A^4 B^4 <= (n G m_c)^2 r^4 (A + B)^2. Two joins stay by reading:
  - **J1a.** The size step is used with l the spin vector and w its rate along the motion: the
    chain rule, where s > 0 (the size has no rate where the spin is 0; step 3 uses it on the
    good set, where step 4 keeps s >= sigma > 0). For s^2 the rate is checked from Newton directly.
  - **J1b.** The general facts are stated for any vectors and used at the vectors named in their
    docstrings (l = spin, w = torque, p = q, e = g(a) - g(b), e = a, f = b), and the squared
    bound is read as the bound on |d s/dt|. This is universal instantiation, as in J4.
- **J2.** The Jacobi split and the Lagrange identity are checked per axis / in the plane.
  That three axes add, and that |q x v|^2 <= |q|^2 |v|^2 in space, are read.
- **J3.** Continuation in time (section 4, step 5): the set of good times is open and closed,
  and a solution with gaps bounded below extends. A named `sorry`.
- **J4.** The unknowns of one theorem stand for the same quantity in the next. Also the
  assembly: `the_whole_chain_for_all_three_pairs` is only a conjunction of the items. That they
  compose into the theorem of section 2 (steps 1-5, including the planar-to-space step and the
  Lemma T to tide-bound step with the squared form taken to a root) is read, not checked.

Float evidence (a guess, not a proof): 400,000 random triples of points in 3D, the torque
|q x (g(a) - g(b))| against the three bounds below. The worst ratios (torque over bound) were
0.15, 0.22 and 0.25. No violation. The script is not kept.

## 1. The statement as given, and what was wrong with it

The request asked for: if all gaps are >= d' > d at the start and s_ij(t0)^2 is above a
threshold, then all gaps stay >= d, when Theta K < s_ij(t0) - sqrt(2 n k d).

Three corrections.

1. **The threshold sqrt(2 n k d) is wrong in the compact region.** It comes from E_pair <= 0
   (`a_spin_floor_keeps_a_bound_pair_apart`). Inside the compact region the third body is near,
   and E_pair can be positive. The cap that is valid is
   E_cap = max(0, E + (k_a + k_b)/d), which is positive as soon as d E + k_a + k_b > 0. That
   holds for every small d. With it, the threshold becomes
   sigma^2 = 2 n d (k + d E_cap) = 2 n d (k + max(0, d E + k_a + k_b)).
   For small d this is about 2 n d K_tot, with K_tot = k_12 + k_13 + k_23.
2. **The extra margin d' > d is not needed.** Gaps >= d at t0 is enough. The spin threshold
   then gives the margin by itself. (The sharp form of `r >= d` needs no slack.)
3. **E < 0 is not used.** E is the total energy in the centre frame. Its sign does not enter.
   (It makes E_cap smaller when E is more negative.)

The K asked for, K = 2 n G m S1^3 / d^4, is valid, but two sharper ones hold (section 3).

## 2. The corrected theorem

Setting: three bodies, masses m_1, m_2, m_3, constant G, Newtonian motion, centre of mass at
rest, total energy E. For a pair ij with third body c:

- n_ij = m_i m_j / (m_i + m_j), k_ij = G m_i m_j, r_ij = |q_ij|, q_ij = x_i - x_j,
- s_ij = n_ij |q_ij x q_ij'|,
- E_pair = (1/2) n_ij |q_ij'|^2 - k_ij / r_ij.

Fix d > 0 and S1 >= d. For each ij put

- E_cap,ij = max(0, E + (k_ic + k_jc)/d), where the other two couplings are the pairs through c,
- sigma_ij^2 = 2 n_ij d (k_ij + d E_cap,ij),
- K_ij = min( 2 n_ij G m_c S1^2/d^3 , 4 n_ij G m_c S1/d^2 ).

Any larger number also works, in particular the K = 2 n G m_c S1^3/d^4 asked for.

**Theorem (spin bootstrap, all three pairs at once).** Let I = [t0, t0 + Theta] with Theta >= 0.
Suppose

- (H1) every gap is <= S1 at every time of I at which the solution exists (diameter <= S1),
- (H2) all three gaps are >= d at t0,
- (H3) for each of the three pairs, Theta K_ij <= s_ij(t0) - sigma_ij (so s_ij(t0) >= sigma_ij).

Then the solution exists on all of I, all three gaps are >= d on all of I, and for every t in I

    s_ij(t) >= s_ij(t0) - K_ij (t - t0),
    2 n_ij r_ij (k_ij + r_ij E_cap,ij) >= s_ij(t)^2.

The second line is the refined size from the spin: r_ij(t) >= s_ij(t)^2 /(2 n_ij (k_ij + r_ij E_cap,ij)),
as in the request, with E_pair replaced by its cap. It is the implicit form of
`a_pair_has_a_least_size_from_its_spin`. Since E_cap >= 0 and r >= d, it is at least
s^2 / (2 n (k + S1 E_cap)) when r <= S1.

The theorem does not presuppose a floor on the other two pairs. The three floors are won
together: step 5 shows they are carried by one common continuation.

Nothing here is a statement for all time. The longest certified time is

    Theta* = min over ij of (s_ij(t0) - sigma_ij) / K_ij .

## 3. The three tide bounds

With a, b the other two gaps (distances of c from the two ends), r = r_ij: r <= a + b (triangle),
r <= S1, and a, b >= d on the good set. Lemma T gives the torque

    tau <= n G m_c r^2 (a+b) / (a^2 b^2).

Three bounds on r^2 (a+b)/(a^2 b^2), each proved by the program:

| Bound | Needs | Program item |
| --- | --- | --- |
| 2 S1^3 / d^4 | a+b <= 2 S1 | `the_suggested_k_is_weaker_than_the_sharp_ones` |
| 2 S1^2 / d^3 | only a, b >= d | `the_sum_over_squares_is_below_two_over_d_cubed` |
| 4 S1 / d^2 | r <= a+b, r <= S1 | `the_tide_bound_with_the_size_cap` |

Hand proofs. Second: (a+b)/(a^2 b^2) = 1/(a b^2) + 1/(a^2 b) <= 2/d^3, since a b^2 >= d^3.
Third: if a <= b then a + b <= 2b, and r <= a + b <= 2b gives r^2/b <= 2r <= 2 S1, so
r^2 (a+b)/(a^2 b^2) <= 2 r^2/(a^2 b) <= 4 S1 / d^2. The other case is symmetric.
The third is the better one when S1 >= 2d, which holds whenever the third body is not within
the pair's neighbourhood; the second is the better otherwise. The first is never the best:
S1 >= d gives 2 S1^2/d^3 <= 2 S1^3/d^4.

**Lemma T** (item 1). Let A = |x|, B = |y|, c = |x - y|. With 2 x.y = A^2 + B^2 - c^2,

    A^4 B^4 |g(x) - g(y)|^2 = A^4 + B^4 - A B (A^2 + B^2 - c^2)
                            = (A-B)^2 (A^2 + AB + B^2) + A B c^2.

By the triangle inequality c^2 >= (A-B)^2, and A^2 + AB + B^2 = (A+B)^2 - AB, so the right side is
at most c^2 (A+B)^2. Hence |g(x) - g(y)| <= c (A+B)/(A^2 B^2). The program shows the identity
and the inequality.

## 4. Proof of the theorem

Write A_t = set of t in I such that all three gaps are >= d on [t0, t] and the solution exists there.
t0 is in A_t by H2.

**Step 1: the energy cap (item 5).** Let all three gaps be >= d at time t. In the centre frame the
kinetic energy T splits per axis (item 3) as
T = (1/2) n_ij |q_ij'|^2 + (1/2) mu |R'|^2, with mu = (m_i + m_j) m_c / M and R the position of c
from the middle of the pair. So T_pair <= T. And T = E + U, with U = k_ij/r_ij + k_ic/a + k_jc/b.
Hence E_pair = T_pair - k_ij/r_ij <= E + k_ic/a + k_jc/b <= E + (k_ic + k_jc)/d.
It needs no hypothesis on the far body. Also E_pair <= E_cap, since E_cap is the larger of that and 0.

**Step 2: the size from the spin (items 4, 6).** The Lagrange identity gives
s^2 = n^2 (r^2 |q'|^2 - (q.q')^2) <= n^2 r^2 |q'|^2 = 2 n r^2 T_pair = 2 n r^2 (E_pair + k/r).
So s^2 <= 2 n k r + 2 n r^2 E_pair <= 2 n r (k + r E_cap), using r > 0 and E_pair <= E_cap.
The map phi(r) = 2 n r (k + r E_cap) is strictly increasing for r > 0. So
s^2 >= phi(d) = sigma^2 forces r >= d, and s^2 > phi(d) forces r > d. (Item 6, both forms.)

**Step 3: the spin rate (J1, items 1, 3).** On A_t each of the three pairs has its two other gaps
>= d and its size <= S1. Then |d s_ij/dt| <= K_ij by section 3. So for t in A_t,
s_ij(t) >= s_ij(t0) - K_ij (t - t0). (This is a Lipschitz bound; |s| is Lipschitz with the constant of s.)

**Step 4: the chain (item 7).** For t in A_t: s_ij(t) >= s_ij(t0) - K_ij (t - t0). If t < t0 + Theta then
K_ij (t - t0) < K_ij Theta <= s_ij(t0) - sigma_ij (if K_ij > 0), so s_ij(t) > sigma_ij and so
s_ij(t)^2 > phi(d). If t = t0 + Theta the same gives >=. By step 2, r_ij(t) > d for t < t0 + Theta
and r_ij >= d at t0 + Theta, for all three ij at once.

**Step 5: continuation (J3, a `sorry`).** A_t is closed: if t_n in A_t increases to t, the gaps are
>= d at t by continuity. It is open in I at each t < t0 + Theta: step 4 gives all three gaps
strictly above d at t, so by continuity they are >= d on [t, t + eps]; and the solution extends,
because gaps >= d bound U above by K_tot/d, hence the speeds by the energy, and the standard
continuation theorem for ODEs applies (blow-up in finite time needs a collision). A_t is nonempty,
closed and open in the connected set I, so A_t = I. The end point t0 + Theta is covered by closedness.

This is exactly the open-and-closed continuation asked for. It uses the other two pairs only
through "the gaps are >= d on [t0, t]", which is the continuation hypothesis.

**Where each hypothesis is used.** H1: tide bound (step 3). H2: start of the continuation.
H3: step 4. E: only in E_cap. The masses: in n, k, K.

## 5. Quality of the result, honestly

- **It certifies only a very short time.** Take masses 1, 1, 1, G = 1, d = 1/10, S1 = 4, E = -1.
  Then E_cap = 19, sigma^2 = 29/100, and K = 800 (sharp), 16000, 640000 (as asked). With s0 = 1 the
  certified time is (1 - sigma)/800, about 0.00057 (program: exact check at Theta = 1/2000,
  as `(1 - Theta K)^2 >= sigma^2`). A circular Kepler orbit of that pair has period of the order of 1.
  So the bootstrap covers a small fraction of one orbit. In general Theta* is of order
  s d^2 / (n G m S1) (taking the constants as 1). For a pair near its hit floor, s ~ n sqrt(G m d),
  so Theta* ~ d^2.5 / (sqrt(G m) S1), while the dynamical time at size d is sqrt(d^3/(G m)).
  The ratio is d / S1. So the lemma certifies a fraction d/S1 of a local dynamical time.
- **It does not iterate.** The bound on s is linear in t, and it uses only s at t0. If one restarts
  at t1, the new s_ij(t1) is only known to be >= s_ij(t0) - K (t1 - t0), so the new margin is the
  old one minus the time used. The total certified time stays Theta*. A better start value at t1
  needs the actual state at t1, which is what a validated segment gives.
  So this lemma is a cheap first test, and it is the quantitative reason why a longer compact
  segment needs integration with enclosures (the next lemma in the tree).
- **It is a floor test, not an enclosure.** It never needs the orbit. It needs s_ij(t0) as an
  exact rational (or a certified lower bound), and a bound on the diameter.
- **Nothing is sharp.** The three bounds were tested against random vectors only for validity.

## 6. A remark on H1

H1 can be replaced by a bound at t0, at the price of an extra rate. With all gaps >= d on A_t,
T = E + U <= E + K_tot/d, so |q_ij'|^2 <= 2 (E + K_tot/d)/n_ij and the diameter grows at most
at rate v = max_ij sqrt(2 (E + K_tot/d)/n_ij) (the maximum over the three differences of
positions of the three bodies). So diam(t) <= D0 + v (t - t0). Putting S1 := D0 + v Theta in K_ij,
H3 becomes an inequality in Theta alone, whose left side increases with Theta, so the set of
good Theta is an interval [0, Theta*]. This is a hand argument and is not in the program. It needs
E + K_tot/d >= 0, which holds on A_t because T >= 0.

## 7. What remains for S2, as smaller statements

1. **J1 as a program.** Done (2026-12-16): program item 9, with the `change` model of Newton's
   equations in space. What is left of it is the reading J1a and J1b.
2. **J3 as a program.** The open-closed argument. It is a general ODE fact. No gap in the
   mathematics, but there is no totum tool for it.
3. **Infinite compact tail.** This lemma gives a finite time Theta* only. The infinite tail needs
   either a monotone certificate or the cancellation of node B. Open, and not this lemma.
4. **Segment chaining with state.** A validated segment (an enclosure at t1) can restart this
   bootstrap with a fresh s_ij(t1) bound. That is the next leaf. Its input is exactly H2, H3
   at t1, with the enclosure supplying s_ij(t1) and the gaps at t1.
