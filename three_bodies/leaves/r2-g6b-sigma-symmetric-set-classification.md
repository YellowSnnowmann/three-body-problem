# r2-g6b: the symmetric set Sigma (second attack)

Status: **classification proved; tie decision is a GAP (round 2 review).**
Theorems 1 to 3 stand. The "doubles, not cancels" decision does not: it
turns on one sign, whether the sigma in -A/(sigma i) is a separate factor
or is the chain-rule sigma of "time replaced by sigma times time" (note
181 sec 2). If the two are the same sigma, a signed derivative of order m
gives (-1)^m and the odd rows cancel, as in the first attempt. Section 6
uses "kappa_- = kappa_+ with signed derivatives" (merging lemma) and
"multiplier -q kappa_- with unsigned derivative" (bookkeeping) as if they
were one convention; they are not, and note 187 sec 2 itself says the sign
must be kept. Not settled without rederiving the note 127 sums. Nothing
should rest on "not an obstruction" until K1 is rederived.

Previous status: proved-conditional. The symmetric set is classified
exactly. One half of the task statement is false and is corrected
(section 3). The branch n = 0 is now treated as well (section 4). The main new
result is about the tie. On Sigma it does **not** block G6b. The two
signed terms of every row **add**. None cancels. So the pole comparison
of note 187 runs on one quadratic instead of two. This rests on one
reading join (K1), which is about how sigma enters the multipliers of
note 181. I read that note and quote the lines. The first attempt said
row two cancels. That came from dropping the factor sigma in the
division factor -A/(sigma i) (section 6).

Check file: `r2-g6b-sigma-symmetric-set-classification.chem.py`.
It has 17 theorems and **no sorry**. `chemlean` prints "ok (17 theorems;
resting 14 on assumptions)". `--sorries` lists nothing. Every claim is a
real polynomial claim, and complex numbers are split into real and
imaginary parts.

## Joins by reading and sources

Joins that no program here checks:

* J1. Newton's equations are O(3)-equivariant and time-reversal
  invariant, and solutions are unique while there is no collision
  (textbook; the proof in section 2 uses only this).
* J2. Two lists of vectors in R^3 with equal Gram matrices differ by an
  element of O(3) (textbook linear algebra).
* J3. The frame is the one in note 130 section 5 and note 181 section 1:
  first axis along the inner separation q, second along its transverse
  velocity, third the binary normal k. At the constant point,
  g_sigma = (1, -sigma i, 0)/2. I read both places.
* J4. A, C, J, D, G, F, R, u and the order-six weights are as in note
  187, sections 2 and 4. I read them, and section 5 uses them as written.
* K1. **The sigma-structure of the multipliers.** Each outer time
  derivative B0 in a signed term comes with one division factor
  -A/(sigma i), from dividing by the inner frequency sigma p. Apart from
  that, sigma enters only through h_sigma, g_sigma and E_sigma. The
  constants do not depend on sigma. Evidence I read:
  - note 181 sec 2: "its reduction is a sum of jth derivatives along the
    central flow ... with time replaced by sigma times time". Row two:
    "One extra derivative and its factor -A/(sigma i) give the second
    row".
  - note 129 (3), (4): the factor (-1/(sigma i))^j stands with B0^j.
  - note 130 sec 2: for the B_a row, "the extra constant divisor" is
    absorbed "into its scalar".
  - note 177: c_sigma = ... h_sigma^p W0/(sigma i) for the extra
    derivative.
  I did not rederive the row-one sums of note 181 (taken from note 127
  sections 3 and 4). As written, they contain no factor sigma.
* K2. A sequence of launches that lie exactly on Sigma lets the descent
  impose the Sigma equations as identities on the arc. These are
  r.rdot = 0, Y.rdot = 0, and kt.V = 0 or kt.Y = 0, with
  kt = r x rdot. Note 187 imposes w = 0 in the same way. This is read,
  not rederived. Each equation is an exact rational test (h77 Lemma 1).

Sources:

* Note 187 (all of it), note 186 (sections 1 to 6), note 181 (all of
  it), note 130 (all of it), note 129 (sections 4 and 5, the lines on
  (3) and (4)), note 177 (section 1 and the c_sigma display): **read**.
* Note 127 sections 3 and 4, and note 74: **only quoted** through 181
  and 130. Nothing rests on them beyond K1 and the "nonzero multiplier"
  claims of 181 and 130, which G6b needs everywhere anyway.
* Leaf `h77-degenerate-apsidal-cases.md` (where Sigma is defined) and
  the first attempt at this leaf: read.
* Float runs (scipy, rtol 1e-12) and an exact sympy check, done in
  scratch space and not committed. They are **evidence, not proof**
  (sections 3, 4 and 7).

## 1. Notation

Jacobi data at t = 0: r is the inner separation and rdot its velocity.
Y is the outer position and V the outer velocity. k is the unit vector
along r x rdot. N = Y/|Y|, P = V/|V|, n = k.N, l = k.P. On the apsidal
family Y.V = 0. Time reversal T sends (r, rdot, Y, V) to
(r, -rdot, Y, -V). Call a state (T,g)-symmetric if g r = r,
g rdot = -rdot, g Y = Y and g V = -V. In the frame J3 write
N = (N1, N2, n) and h_sigma = (r - A_c - sigma i D)/2 (note 177), where D
is q.u, the radial velocity of the binary.

## 2. Theorem 1 (general classification), proved

A state is (T,g)-symmetric for some g in O(3) **iff**

    r.rdot = 0,  Y.rdot = 0,  V.r = 0,  Y.V = 0.                (S)

Then x(-t) = g^{-1} x(t) on the whole maximal interval.

*Proof.* Only if: g keeps dot products, and each of the four pairs in
(S) changes sign under the map. If: the lists (r, rdot, Y, V) and
(r, -rdot, Y, -V) then have equal Gram matrices, so by J2 the map is a
g in O(3). The curve y(t) = g x(-t) solves Newton's equations by J1 and
has the same data at t = 0, so y = x by uniqueness. QED.

If the four vectors span R^3, g is unique. It fixes two independent
directions and negates one, so it is a mirror. Otherwise g can be chosen
in more than one way.

## 3. Theorem 2 (branch l = 0), proved; the statement corrected

**The task statement says** "on the projection of N or on its
perpendicular". **The perpendicular half is false.**

Let Y.V = 0, l = 0 and 0 < |n| < 1. The state is symmetric **iff**
r.rdot = 0 and r is parallel to N' = N - n k (so N2 = 0, at either
apsis). Then g = diag(1,-1,1), the mirror in the plane (N, k), and
V is parallel to rdot.

*Proof.* (S) forces r.rdot = 0, so (r, rdot, k) is an orthogonal frame
with r = (rho,0,0), rdot = (0,w,0), V = (v1,v2,0). V.r = rho v1 = 0
gives v1 = 0. Y.rdot = w Y2 = 0 gives Y2 = 0, so N2 = 0. Y.V then holds
by itself. The converse reads the same lines backwards. (Chem theorem
`gram_conditions_for_apsidal_launch_frame`.)

*Perpendicular.* If r is perpendicular to N' and r.rdot = 0, then rdot
is parallel to N', so Y.rdot != 0 and no g exists
(`perpendicular_placement_violates_gram_condition`).

*Float evidence.* Masses 0.6, 0.4 and 1.3, |Y| = 40, binary speed 0.9.
Integrate T = 6 forward and backward and compare with g applied. On
Sigma_l the defect is 0 to machine precision. In the perpendicular phase
N = (0, 0.6, 0.8) with V along e1, the defect is 1.76 for the mirror in
e1, and about 48 for the mirror in e2 and for the half turn about k.

## 4. Theorem 3 (branch n = 0), proved (was open as S3)

Let Y.V = 0, n = 0 (N in the binary plane) and l != 0. The state is
symmetric **iff** r.rdot = 0 and r is parallel to N (again N2 = 0). Then
V.r = 0 holds by itself, and g = diag(1,-1,-1), the half turn about N.

*Proof.* (S) gives r.rdot = 0 and Y.rdot = 0. Y lies in the binary plane
and is perpendicular to rdot, so Y is parallel to r. V.r = 0 then
follows from Y.V = 0. The vector V = (0, V2, V3) with V3 != 0 must be
negated while N = e1 is fixed, which forces g = diag(1,-1,-1). QED.

Float evidence: N = e1, P = (0, 0.6, 0.8). The defect is 0 for the half
turn and 1.92 for the mirror in (N, k).

The corner cases lie outside the hypotheses of note 186 (2).
n = l = 0 is the planar problem (no tilt). l = 0 with |n| = 1 means
N is parallel to k, so A = C = 0.

**Corrected Sigma.** Under (2) of note 186 (1 - n^2 >= mu and
n^2 + l^2 >= mu):

    Sigma = Sigma_l u Sigma_n,
    Sigma_l = {Y.V = 0, l = 0, r.rdot = 0, N2 = 0},
    Sigma_n = {Y.V = 0, n = 0, r.rdot = 0, N2 = 0}.

"Inner phase symmetric" means exactly: the binary is at an apsis, and its
separation lies along the projection of N.

## 5. The ties on Sigma, proved from J3, J4 and K1

Let gamma = diag(1,-1,1) on Sigma_l and diag(1,-1,-1) on Sigma_n.

1. **The frame vectors swap.** gamma g_sigma = g_{-sigma}
   (`mirror_and_half_turn_swap_the_signed_vectors`). Away from the
   constant point the general vector (q - C - sigma i P)/2 of note 177
   also swaps. q and C (the eccentricity vector, which points along q at
   an apsis; note 181 sec 1) are fixed by gamma, while P = r u is
   negated.
2. **The outer arc is reflected.** With Y.V = 0, the outer central flow
   satisfies Y(-T) = gamma Y(T). On both branches gamma restricted to the
   outer plane is the reflection that fixes N and negates P. Hence
   G_sigma(-T) = G_{-sigma}(T). In note 187's u-chart this reads A = C
   and D = -J, so **F = G** (`two_quadratics_coincide_on_sigma`). The
   radius R is even, and Y3^2 is even.
3. **The scalars tie.** e.g_+ = e.g_- = N1/2, since N2 = 0. h_+ = h_-,
   since D = q.u = 0 at an apsis. E_+ = E_- because E_2 = -v1 v2 = 0
   (note 130 sec 5) (`signed_eccentricity_factors_tie_at_an_apsis`). By
   K1 the constants do not depend on sigma. So in the signed convention
   each row has kappa_+ = kappa_- as series on the whole arc (K2).

## 6. The decision: the tie doubles, it does not cancel

**Merging lemma (proved, given K1).** Fix a row with signed term
kappa_sigma Phi_sigma(sigma T), where every derivative is taken in
signed time. By 5.2, Phi_-(-T) = Phi_+(T). By 5.3, kappa_- = kappa_+.
So the two signed terms add to **2 kappa_+ Phi_+(T)**
(`signed_terms_double_on_sigma`).

The unsigned bookkeeping gives the same answer. Row two in 181 has
multiplier q kappa_sigma times -A/(sigma i), which is odd in sigma. The
unsigned derivative of the minus function at -T is -Phi_+'(T). The two
sign flips cancel, and the sum is 2 q kappa_+ Phi_+'
(`unsigned_bookkeeping_gives_the_same_doubling`).

**What was wrong in the first attempt.** It used the same multiplier for
both signs with the unsigned derivative. That drops the sigma in
-A/(sigma i), and gives s X - s X = 0
(`dropping_the_sigma_of_the_division_factor_would_cancel`). Note 181
sec 2 writes that factor explicitly, so the cancellation does not occur.

An invariance check points the same way. Under T∘g the data map as
h_sigma -> h_{-sigma}, g_sigma -> g g_{-sigma}, e -> g e, B0 -> -B0 and
G_sigma(T) -> G_{-sigma}(-T). A row term is T∘g-invariant iff its
constant is even in sigma. It is anti-invariant, and so vanishes on
Sigma, iff the constant is odd. So "double" against "cancel" is exactly
the parity of the constant, and K1 makes it even for all three rows.

**Single-quadratic pole comparison (proved).** On Sigma the identity of
187 sec 3 becomes

    2 c1 R^2/G^3 + 2 c2 (a/R) d(R/G)/du + c3 a d(1/R)/(R du) = const,

where c1 and c2 are the leading row scalars, with at least one nonzero
by 181, and c3 is the merged radial scalar.

* G(i) G(-i) = 4(A^2 + J^2), which is the discriminant
  (`values_at_the_critical_points_give_the_discriminant`). On Sigma_l it
  equals -n^2, and on Sigma_n it equals l^2 (`discriminant_on_sigma_l`,
  `discriminant_on_sigma_n`). Both are nonzero by the tilt condition. So
  **G has two simple zeros and neither is at u = +-i**. A direct check on
  Sigma_l: the zeros are u = iy with (N1 y + eps)^2 = n^2 and
  (1 - y^2)^2 = n^2 (1 + y^2)^2
  (`zeros_on_sigma_l_are_simple_and_off_the_critical_points`).
* Let u0 be a zero of G. Then R(u0) != 0 and G'(u0) != 0. Near u0,
  R^2/G^3 has a cubic pole with coefficient R(u0)^2/G'(u0)^3, which is
  not zero. The term (1/R) d(R/G)/du = R'/(R G) - G'/G^2 has a double
  pole with coefficient -1/G'(u0), also not zero. The radial term is
  regular at u0.
* Compare at u0. The cubic pole forces c1 = 0, and then the double pole
  forces c2 = 0. The radial term -a R'/R^3 has a cubic pole at u = i,
  which forces c3 = 0. This is the comparison of 187 sec 3 with one
  zero set in place of two. It never needed the zero sets to be apart,
  only that each column has its own pole.
* An exact sympy check (evidence, not proof) agrees. For N = (3/5, 0, 4/5)
  the zeros are -3i and -i/3, and the cubic coefficients are 125i and
  -125i/81. For N = e1, P = (0, 3/5, 4/5) the zeros are +-4/5 - 3i/5. In
  both cases the coefficient at i is 1/4.

So 2 c1 = 2 c2 = 0, which contradicts the nonzero row multiplier of 181.
The range of note 187 sec 3 (note 181) is **not obstructed** on Sigma.

**Nearly circular range (187 sec 4).** Below order six the columns are
B0(1/R) together with A_a and B_1 for each sign. They merge pairwise with
scalars 2 kappa, because E_+ = E_- and so delta_+ = delta_-. The pole
orders a and 2 at the zeros of G, and 3 at +-i, are as in 187. At order
six the weights are A = C, and the fifth pole at u = +-i has coefficient

    A[(2n + 2il)^2 + (2n - 2il)^2] = 8 A (n^2 - l^2)

(`complex_conjugate_squares_add_to_a_real`,
`order_six_fifth_pole_on_sigma`, and the sign cases in
`order_six_fifth_pole_on_sigma_other_signs`). With nl = 0,
(n^2 - l^2)^2 = (n^2 + l^2)^2 >= mu^2
(`tilt_controls_the_difference_on_nl_zero`), and A = N1/2 with
N1^2 = 1 - n^2 >= mu. So the order-six pole survives. Here 187's
determinant 8i nl(n^2 - l^2) is zero, but it is not needed: on Sigma
A and C are not two unknowns, they are equal. This agrees with h77's
formula P+- = (n^2 - l^2) N1 at nl = 0.

**All-time step (187 sec 5).** The final alignment argument gives k
parallel to N in the limit. 187 rules that out with |nl| >= mu. On
Sigma, use instead 1 - n^2 >= mu, which is (2) of note 186. On Sigma_n
it is automatic, since n = 0.

**Decision.** The tie on Sigma is **compatible with** the contradiction
of 186 sec 5 and 187. The symmetry is what makes it work: it merges the
two signed columns with scalar 2 kappa (not 0), and the existing pole
comparison then runs on the single quadratic G = F. **Sigma is not an
exception.** The hypotheses |nl| >= mu and |n^2 - l^2| >= mu of 187 are
replaced on Sigma by the equations of Sigma (K2) and by (2) of note 186.

## 7. Where cancellation really happens (a sharper pointer, not Sigma)

Take nl = 0 with N1 = 0 instead, so that r is perpendicular to N'. This
is h77's second phase. It is **not** a symmetry of the flow (section 3).
Formally, however, the outer reflection there sends g_sigma to
-g_{-sigma}, so e.g_- = -e.g_+, C = -A and F = -G. A row with
G-degree -d and weight (e.g)^p then merges with sign (-1)^{p+d}. For an
odd prime p:

* Rows one (d = 3) and two (d = 1) add. They also need h_+ = h_-, that
  is D = 0, before the scalars tie.
* The radial row (d = 0) cancels. A_a cancels for even a.
* The order-six fifth pole cancels: A(2n)^2 + C(2n)^2 = 0
  (`antisymmetric_phase_kills_the_order_six_pole`). This matches h77's
  P+- = (n^2 - l^2) N1 = 0.

So the set {nl = 0, N1 = 0} is where note 187 sec 4 (the nearly circular
range) loses its last pole. It belongs to U_a in h77 and is not part of
Sigma. I did not decide whether a higher order rescues it there.

## 8. What is proved and what is not

Proved here (by hand, with chemlean for each polynomial step):

* Theorem 1 (from J1 and J2), Theorem 2 with its correction, and Theorem
  3 (the branch n = 0, formerly S3).
* The ties of section 5 from J3 and J4, and the merging lemma given K1.
* The single-quadratic pole data on Sigma: simple zeros, none at +-i,
  nonzero cubic and double pole coefficients, and the nonzero order-six
  pole 8A(n^2 - l^2).

Conditional on:

* **K1**, the sigma-parity of the 181 row constants. This was S1 and S2
  of the first attempt. S2 no longer matters: whichever row carries the
  nonzero multiplier, it doubles. Only K1 matters. K1 is read from the
  lines of notes 181, 129, 130 and 177 quoted above. If a row constant
  were odd in sigma, that row alone would cancel on Sigma (section 6).
  Settling this needs a rederivation of the note 127 sums.
* **K2**, imposing the Sigma equations in the descent, in the same way
  note 187 imposes w = 0.
* All of notes 181, 186 and 187, which are hand proposals. Nothing here
  makes them stronger off Sigma.

Not treated here: launches with nl -> 0 but nl != 0 (U_a), and the
antisymmetric phase of section 7.

Sorries: none. `chemlean --sorries` on this file lists none. I did not
run it on `general_theorem.chem.py`, the full test suite or ruff, as the
task instructed.
