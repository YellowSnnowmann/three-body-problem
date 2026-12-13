# r3-k4-cnew-cov-rows34

Round 3 leaf, serves k4-cnew. Kind: computation.
Program: [r3-k4-cnew-cov-rows34.chem.py](r3-k4-cnew-cov-rows34.chem.py).
`uv run chemlean` on it: 14 theorems, none fail. `--sorries` lists one item (join J1).

Status: **proved-conditional**. Rows 3 and 4 of (2) are label covariant. Every number is
shown by the program. One join is by reading (J1). It is the only thing between this
note and "proved".

## Sources, and read status

- [r2-g5-label-covariance.md](r2-g5-label-covariance.md), sections 1 to 6. **Read.**
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** Rows (2), the term (4),
  the three means and the definitions of O0, F, G come from it.
- [h24-slow-row-correction-terms.md](h24-slow-row-correction-terms.md), section 2. **Read.**
  The offsets, c_2, c_3, c_4 and the Kepler means.
- [r3-k4-cnew-cov-p4-table.md](r3-k4-cnew-cov-p4-table.md). **Seen, not relied on.**
- The second-moment tensor of a Kepler orbit used in section 3 (item 2) is textbook.
  **Quoted, not read this session.** It is checked here against the h24 formula
  for b along g, and the h24 check for b along m is not redone. See J3.
- No outside paper is used.

Joins that no program checks:

- **J1. The normal form (1) is label free.** The canonical change of note 183 section 1 is built by
  zero-mean primitives over the inner mean longitude, from the Hamiltonian and the frame. The
  swap is, on the inner variables, the rotation by pi about s (section 1). It keeps the mean anomaly
  and shifts the longitude by pi. A zero-mean primitive and a circle mean commute with a shift.
  So C_new, and the section theta = 0, do not know which body is called alpha. This is the `sorry`.
- **J2. Geometry (S2 of r2-g5).** q -> -q gives b -> -b and fixes N, g, m, i, f, k, s. Stated again in
  section 1. The program checks the two formulas it uses (s fixed, the Laplace vector reverses),
  and that the swap exchanges the two bodies as a set. It does not check that a frame vector
  is defined by s, h only.
- **J3. General-u form of the potentials.** note 183 (4) and the three means are given on the graph.
  Section 3 uses their form for general (u1, u2). That form comes from the tensor
  <q q^T> = (1 - e^2) (I - s^ s^T)/2 + 5 b b^T/2 (a = 1), a textbook fact (the first part is the
  projector on the orbit plane, not the full I; with I the -u1^2 y^2 term would not appear.
  With the projector, and s^ . N proportional to y, it gives 5 u2^2 y^2 - (u1^2 + u2^2) y^2 and no
  u1 u2 term. Not checked by the program). The program applies the
  resulting angle parts. The parts for u1 = 0 agree with h24. The part with u1 is read.
- **J4.** The list of p^4 terms in T is the one of note 183 and h24 (the `sorry` of h24, completeness).
  Section 2 gives a proof of (b) that does not need the list. Section 3 checks the list only.

## 0. What is flipped, and what is not

The swap alpha <-> beta, with q -> -q, qdot -> -qdot. Then:

- Fixed: s = mu q x qdot, k, m, c = k.m, |L|, H, rho, C, v, p, sigma, X, Y1, phi, f, g, i, N, x, y,
  nu, c_2, c_4, and the section theta = 0. The spin s and c are fixed, not flipped.
- Flipped: b, hence u1, u2 (b = p^2 (u1 i + u2 g), and i, g are fixed); c_3, hence
  kappa = c_3/c_2 and w = 5 kappa/4.
- c_3, kappa and w are three names for one sign. They are not three independent flips.
  The rest of the list in the task ("S, c are fixed") is right.
- Note: note 183 writes w = 5 delta/4 and h24 writes w = 5 kappa/4 with kappa = -(alpha - beta).
  The two differ by the order of the inner bodies (join 3 of h24). Either way the swap
  flips w. Nothing below uses which one.

## 1. The swap on the inner orbit (join J2)

Positions: mass beta at -alpha q, mass alpha at +beta q. Under (alpha, q) -> (1 - alpha, -q)
the two (mass, position) pairs are exchanged. It is the same triple. Shown.

The map (q, qdot) -> (-q, -qdot) is the point reflection. For one orbit it keeps the plane and
s = mu q x qdot. In that plane it is the rotation by pi about s. So it keeps a, e, the mean
anomaly and the time, and turns the pericentre by pi. The Laplace vector b = qdot x (q x qdot) - q/r
has (-)(-)(-) from the first term and (-) from the second, so b -> -b. Shown for symbolic q, qdot.
The outer variables (R, V, h, A, N) and the frame do not involve q.

Mass factors (checked): nu, c_2, c_4 fixed, c_3 -> -c_3.

## 2. Rows 3 and 4

**(a) Row 3.** D0 phi = p^2 v + O(p^3).

phi = arg(X + i Y1) with A = X f + Y1 g. f, g are fixed by k and m, and A is an outer vector.
v = (C - sigma p)/p^2 with C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H), |L|^2 = s.s + 2 rho s.h + rho^2 H^2.
C is a function of s.s, s.h, h.h only, and s, h are fixed. So phi, v, p, sigma, Delta = 2 pi a_0 p^3
(a_0 = 3 gamma/(4 sqrt K)) are all fixed. The left side D0 phi is a difference of phi at two
sections, so it is fixed. The right side p^2 v + O(p^3) is fixed in its leading part. The remainder is
not a separate fact: it is the difference of two fixed quantities (see the next paragraph). Row 3
is invariant. (The program's theorem for the C step is a trivial identity: that C depends on s.s, s.h, h.h only is
by construction. That s and h are fixed is the only content, and s fixed is shown in section 1.)

**The reason that covers the remainders, and also row 4.** This is the clean argument.
By J1, D0 C_new and D0 phi are numbers attached to an orbit and its sections, and do not depend
on the labels. Write the orbit in the labelling (alpha, beta): coordinates (u, ..., w).
Write it in the other labelling: coordinates (-u, ..., -w), other coordinates unchanged.
Row 4 says D0 C_new = p^4 [T(u; w) + R(u; w; p)] with R = O(p) uniformly on the
compact domain, and the same in the other labelling with T(-u; -w) and R(-u; -w; p). The two left sides
are the same number. Subtract, divide by p^4 and let p -> 0 at fixed (u, X, Y1, w):

    T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w).

So, given J1, **(b) holds for the full T, with no list of terms**, and the same limit argument
applied to row 3 shows that its O(p^3) remainder is covariant too. Rows 1, 2 were done in r2-g5. All
four rows of (2) are covariant. Nothing needs T to be linear or the rows to be Hamiltonian.

## 3. Row 4 term by term (the check of the list; joins J3, J4)

The torque rule of h24 (join 1) gives each multipole n its term mean[-W^(n-1) d_theta Phi_n]. The
four contributions are listed. Variables: b = p^2 (u1 i + u2 g), N = x f + y g, so b.N = p^2 u2 y,
because i is normal to f and g.

1. **Circular quadrupole (4).** -2 nu mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 nu X Y1/16.
   O0 = -3 W x^2/4, and F, G are polynomials in x, y, X, Y1 only (the program builds them from
   X and Y1 and nothing else). No b, no w, no c_3. Fixed by the swap. Value shown (and mean F = mean G = 0).
2. **Phi_2, the u-dependent part.** With <q q^T> = (1 - e^2) (I - s^ s^T)/2 + 5 b b^T/2 (J3) and e^2 = u1^2 + u2^2 (units p^4):
   Phi_2 = y^2 (4 u2^2 - u1^2) + constants. On u1 = 0 it is 4 u2^2 y^2, which is z^2(x^2 + 5 y^2) of h24
   up to a constant. It is even in u. The mean m2 = mean[-W d_theta Phi_2] = 0 for every u1, u2 (the integrand has
   an odd power of x or y). So m2 is 0 and invariant. (note 183 writes 3 x^2 z^2 + 15 z^2 y^2 over 3.)
3. **Phi_3.** w (5 x^2 - 1) u2 y. The two flipping factors w and u2 appear once each. The
   mean is m3 = -w u2 X/4 for all u2 (shown), a product of w and u2, so it is fixed. On the
   graph u1 = 0, u2 = z = -w Y1/8 this is w^2 X Y1/32, the value of note 183.
4. **Phi_4.** (1 - 3 nu) P_4(x)/2, no b, no w at this order (the b-part is order p^8). m4 =
   15 (1 - 3 nu) X Y1/32. Fixed.

Sum, for general u:

    T = 5 nu X Y1/16 - w u2 X/4 + 15 (1 - 3 nu) X Y1/32.

Shown: T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w) as a polynomial identity in the symbols.
Control, shown: flipping w alone changes T by w u2 X/2, so it is the pairing that matters, which
is the content of r2-g5 section 4 again. On the graph T = (15 - 35 nu + w^2) X Y1/32 = Lambda X Y1,
even in w, as in (5).

Parity reason, in one line. Each multipole n contributes c_n times a mean over the inner orbit
of q^n P_n(q.N/|q|). Under the swap c_n gains (-1)^n and the mean, as a function of b, gains (-1)^n.
So each term is fixed alone. That is the content of r3-k4-cnew-cov-p4-table.

## 4. Orbit-level consequences (c)

By r2-g5 sections 2 and 3 and the above, the map Sigma = (u -> -u, w -> -w, all else fixed) takes the
system (2) with parameter w to the system (2) with parameter -w, in all four rows. Then:

- The orbits correspond one to one, with the same section times. So the period and the return
  map are conjugate by Sigma. The period does not change, and the return map's fixed points,
  multipliers and rotation numbers are the same. (Conjugacy, not linearity of (2) in u, is
  what is used. The r2-g5 text uses linearity; the argument here does not need it.)
- The fast rows: the matrix M = [[0, 2], [3, 0]] on u does not depend on w. Its eigenvalues
  are +-sqrt 6, as before, since Sigma M Sigma = M. The fast zero z = -w Y1/8 goes to -z.
- The slow rows on the graph: phi' = v, v' = Lambda X Y1, with Lambda even in w. Unchanged.
- Hence the barrier, which uses rows 3 and 4 (phi, v, and the p^4 coefficient), is stated in
  label-free quantities (phi, v, X, Y1, Lambda). No sign convention for the inner
  bodies enters it.

## 5. Corrections to the task text

- "Row 4 is covariant because T(-u1, -u2, X, Y1; -w) = T(u1, u2, X, Y1; w)": right as written. But
  the four contributions of note 183 section 4 are stated on the graph. Off the graph the
  second mean is -w u2 X/4, not w^2 X Y1/32. The two agree on u2 = -w Y1/8.
- The first term of section 4 of note 183, mean[-W d_theta(3 x^2 z^2 + 15 z^2 y^2)/3], is 0 for
  every z, not only on the graph. It is even in z, so it would be invariant even without being 0.
- In r2-g5 section 3 "T" is the period. Here T is the function in row 4. Different things.

## 6. Result

Proved-conditional:

- Row 3 and row 4 of (2) are covariant under the swap. Shown from J1 for the full remainders
  (section 2). Shown by the program for each of the four listed p^4 contributions (section 3).
- The consequences (period, return map, fast eigenvalues, Lambda) follow. Section 4.

Smaller statements left, each precise:

- **J1.** The change of variables (1) and the section are label free (zero-mean primitives commute with
  a shift of the inner longitude by pi). Elementary, but not written out.
- **J3.** For general u, that the u1-dependence of Phi_2 is -u1^2 y^2 (the tensor <q q^T>). The graph value does
  not need it.
- **J4.** Completeness of the p^4 list. It is not needed for the covariance, only for the value of T.
