# r3-k6-herman-conclusion-transport: Herman's circle carried back to the section

Round 3 leaf, serves k6-herman, kind reduction. Program:
[r3-k6-herman-conclusion-transport.chem.py](r3-k6-herman-conclusion-transport.chem.py)
(13 theorems, none false, 4 named sorries, 7 theorems resting on `given` assumptions).

**Verdict: reduced.** Every step that is ours is shown, by hand below or as a scalar step in the
program. Four named sorries remain, and each is a statement that was read and not re-proved:
Herman's theorem (S), the chart facts of h43 (R), the form of the exact return map in the scaled
eigen-coordinates of note 184 sec 3 on the working band (E1), and that the C^5 graph h of note 184
solves the two fixed point equations of its iteration (E2). The statement of the task is
slightly ill-posed in one place, corrected in section 1.

**What this round adds to the earlier attempt.**

- The old sorry E ("the graph is invariant under the true return map on the working band") is
  split. Its two inputs E1 and E2 are smaller and are pure readings of note 184 sec 3. The step from
  them to P(x, h(x)) = (f_h(x), h(f_h(x))) is now shown (section 3, and the program).
- The earlier attempt said lambda is *not* the mean longitude of the inner orbit (its join L). That
  was wrong. Note 184's "eccentric longitude minus the linear eccentricity term of Kepler's equation"
  is **exactly** the mean longitude, by Kepler's equation in regular form (section 5, and the
  program). So item (4) of the task holds as stated, with no gap but the reading of the note.

## Joins by reading, and sources

- **(S) Herman's theorem**, pair c1 = 5.8, C2 = 0.081 (Asterisque 144, VII 11.3 and 11.11 A.2),
  and the shape (3.53) to (3.56) in Lazzarini-Marco-Sauzin arXiv:1507.02050 sec 3.6. The
  statements were **read** (leaves r2-g4-herman-statement-read and r2-g4-herman-second-source).
  The proof was **not read**. Here it is the sorry `herman_theorem_a2_pair`. The first leaf read
  LMS only; the second read Herman's page images. Nothing here uses 14 and 0.097.
- **(R) The chart of h43-herman-normal-form**, items R1 to R3 and its sections 3 and 4: the inverse
  T(lambda, r), the bounds T_r = p^3 / W_t and T_lambda = -b_lambda / W_t, ||b||_{C^5} <= p^K,
  F = Psi G Psi^-1 on |r| <= 1 with |phi| <= 1/2. These come from note 184 sec 3 and note 185 sec 4,
  **read in parts, not rechecked**. Sorry `chart_facts_r1_to_r3`.
- **(E1) Note 184 sec 3, the form of the map.** With x = (lambda, T), T = t / p^12, and y the normal
  displacement z - z_*(t) in the eigenbasis at the point's own t, divided by p^12: on |y| <= 1 over
  the working band the exact return map is x+ = F(x, y), y+ = D(T) y + r(x, y). The extension
  replaces t in the coefficients and increments by a function equal to t on the working band, so
  at a point whose t is in the working band the extended map is the exact map. **Read, not
  rechecked.** Sorry `true_map_in_scaled_eigen_coordinates_on_band`.
- **(E2) Note 184 sec 3, the fixed point.** The iteration converges to a C^5 graph h with
  |h| <= p^M, f_h is invertible on the extended cylinder, and h solves
  h_s = (D_s h_s + r_s(., h)) o f_h^-1 and h_u = D_u^-1 (h_u o f_h - r_u(., h)) at every point
  ("The fixed point equations give the invariant graph"). **Read, not rechecked.** Sorry
  `graph_solves_the_fixed_point_equations`. The C^5 bound on h - z_* is R3 and sits in R.
- **(L) The longitude.** Note 184 sec 3 names lambda "inner mean longitude in turns", taken as the
  eccentric longitude measured from g minus the linear eccentricity term of Kepler's equation, in
  "unscaled inner elements". **Read.** That this is exactly the mean longitude is shown in
  section 5; what is left of L is only that the note means the osculating Kepler elements of the
  inner pair, which is how I read "inner elements".
- r2-g4-herman-statement-read (H1, H2): the lift integer m is 0, and the embedding constant. **Read**
  here, and used as printed. W^{3,2} norm bound 0.1175 and sup bound 0.0046 come from
  r3-k6-herman-constants-rewrite, **read**, taken as given.
- Textbook facts, **not looked up**: Kepler's equation M = E - e sin E and the angle-difference
  formula for sin; Parseval and Cauchy-Schwarz on T; the integral bound
  sum k^-s <= 1 + 1/(s-1); the mean value theorem; the intermediate value theorem; "a circle map
  of degree one with positive derivative is a diffeomorphism"; "a graph of a continuous function
  over T is simple, closed and essential in T x R".

Joins no program checks: S, R, E1, E2, the reading part of L, and the topological facts in
section 2 (hand).

## 0. Data

From h43 and the constants leaf, for each fixed d and p small:

- Chart: Psi(lambda, t) = (lambda, r), with r = omega~ - n - gamma0, a diffeomorphism from the part
  of the band over |r| <= 2 onto the cylinder T x [-2, 2]. That part lies in 3d < t < 4d. Its
  inverse is Psi^-1(lambda, r) = (lambda, T(lambda, r)). Write W = p^3 omega~ and mu = m_d / 2, so
  W_t has modulus at least mu. Then T_r = p^3 / W_t and T_lambda = -b_lambda / W_t (implicit
  function), so |T_r| <= p^3 / mu and |T_lambda| <= p^K / mu.
- Graph map G(lambda, t) = (lambda + omega~, t + tau) on the cylinder over the working band. In the
  chart it is F = Psi G Psi^-1: (lambda, r) -> (lambda + gamma0 + r mod 1, r + phi). On A_1 =
  T x [-1, 1], phi is C^4 with orders 1 to 4 at most 29/80 = c1 Gamma^2 for Gamma = 1/4, and
  |phi| <= 1/2, so F maps A_1 into |r| <= 3/2 and F is an embedding with the intersection property.
- The invariant surface is M = {(lambda, t, h(lambda, t))} in the section coordinates
  (lambda, t, z), z in R^4. G is the base map f_h of M. On M the return map P satisfies
  P(x, h(x)) = (G(x), h(G(x))) for x in the working band (section 3, from E1 and E2). Here h is
  written both as the scaled graph y = h(x) and as z = z_*(t) + p^12 B(t) h(x), B(t) the eigenbasis;
  the two are the same set.
- Herman's conclusion (S): psi in W^{3,2}(T), a C^1 diffeomorphism f with rotation number gamma0,
  F(theta, psi(theta)) = (f(theta), psi(f(theta))), ||psi||_W <= 0.1175 (3.55 with A.2, Gamma = 1/4),
  and ||psi||_C0 <= 0.0046 (3.56 and H1).

## 1. What the statement needs corrected

The task says the image is "an F-invariant essential circle in the band 2d <= t <= 5d of the
Poincare section". Two words need care.

1. **The section is six-dimensional**, with coordinates (lambda, t, z). A circle in "the band" is
   not a curve in the (lambda, t) plane alone. The object is the lift
   Gamma = Phi(C_psi), with Phi(lambda, r) = (lambda, T(lambda, r), h(lambda, T(lambda, r))). It
   lies on M. Its projection to the (lambda, t) cylinder is the C^2 graph t = T(lambda, psi(lambda)).
   "In the band" means: its t-coordinate lies in the band. This is what the barrier argument of
   notes 185 and 186 uses (it separates the two ends of the band on M). The corrected statement:
   **Gamma is a C^2 embedded circle in the section, contained in M, invariant under P, projecting
   one-to-one onto lambda in T, with t in the open interval (3d, 4d), contained in (2d, 5d).**
2. **The rotation number.** gamma0 is the rotation number of f in the chart. In the original
   longitude the lift of the return map on Gamma is lambda -> lambda + n + gamma0 + psi(lambda). So
   the lifted rotation number is n + gamma0, equal to gamma0 only mod 1. The task says "mod 1",
   so it is right; section 3(2) shows it.

Nothing else is changed. In particular 0.0046 is true. Where the leaf only needs smallness it uses
the proved bound |psi| <= 0.0046 and nothing sharper.

## 2. (1) A C^2 embedded essential invariant circle in A_1

**Claim 1.** C_psi = {(lambda, psi(lambda))} is a C^2 simple closed essential curve in A_1, and
F(C_psi) = C_psi.

*Proof.*

*Regularity.* Let a_k be the Fourier coefficients of psi. By Parseval, the sequence
((2 pi |k|)^3 a_k) is in l^2 with norm ||D^3 psi|| <= ||psi||_W. By Cauchy-Schwarz,

    sum over k != 0 of (2 pi |k|)^2 |a_k| <= (sum over k != 0 of (2 pi |k|)^-2)^(1/2) ||D^3 psi||
                                           = sqrt(2 S2) / (2 pi) * ||D^3 psi||,

with S2 = sum k^-2 <= 2 (compare with 1 + integral of x^-2 from 1). So the series for psi'' converges
absolutely and uniformly, and psi has a representative in C^2. The same with weights
(2 pi |k|)^-4 gives sup |psi'| <= sqrt(2 S4) / (2 pi)^2 ||D^3 psi||, with S4 <= 4/3. With 2 pi >= 6,
sqrt(2 S2) <= 2 and sqrt(8/3) < 1.64 and ||psi||_W <= 0.1175:

    sup |psi''| <= 0.1175 / 3 < 0.0392,      sup |psi'| <= 0.1175 * 1.64 / 36 < 0.0054

(program `the_second_derivative_of_psi_is_bounded`,
`the_derivative_of_psi_is_small_so_f_prime_is_positive`). This is the "indeed C^2" of the task.
The constants use only (3.55) with the A.2 pair; the qualitative C^2 does not.

*Position.* |psi| <= 0.0046 < 1 (program `the_circle_lies_in_the_open_window_of_the_chart`). So
C_psi is in A_1, and in the chart strip |r| <= 2.

*Simple, closed, essential.* theta -> (theta, psi(theta)) is a C^2 embedding of T into T x R, since
its first component is the identity. Its composition with the projection to T has degree one, so the
loop is non-trivial in pi_1(T x R) = Z, and is homotopic to {r = 0} by s * psi. This is "essential
in A_1" in the sense of the hypotheses of Herman's theorem (homotopic to {r = 0}).

*Invariance.* F(theta, psi(theta)) = (f(theta), psi(f(theta))) by (S). f is a diffeomorphism of T, so
it is onto, and F(C_psi) = {(f(theta), psi(f(theta)))} = C_psi. It is also clear directly: f' =
1 + psi' > 0.99. So f is a local diffeomorphism of degree one, hence a bijection. Hence F restricted
to C_psi is the circle diffeomorphism f. QED

## 3. (2) The image in the section

**Claim 2.** Gamma = Phi(C_psi) is a C^2 embedded circle in the section, contained in M, with
P(Gamma) = Gamma, and its rotation number is gamma0 mod 1.

*Proof.* Put t(lambda) = T(lambda, psi(lambda)). The curve in the cylinder (lambda, t) is
Gamma_t = Psi^-1(C_psi). T is C^5 (R) and psi is C^2, so t is C^2 and Gamma_t is a C^2 graph. The
map lambda -> (lambda, t(lambda), h(lambda, t(lambda))) is C^2 because h is C^5 (R3). It is
injective, since its first component is lambda, and an immersion for the same reason. So Gamma is a
C^2 embedded circle. It projects onto T with degree one, so it is essential in the section
minus nothing: the projection to lambda has degree one.

*Invariance under G.* By construction F = Psi G Psi^-1 on |r| <= 1 (R, h43 sec 4: r_+ is *defined*
as r(G(x)), and |r_+| <= 3/2 keeps it in the chart). So G(Psi^-1(c)) = Psi^-1(F(c)) for c in C_psi.
By Claim 1, F(C_psi) = C_psi, so G(Gamma_t) = Gamma_t: if x = (lambda, t(lambda)) then
G(x) = (f(lambda), t(f(lambda))).

*Invariance of the graph under P (from E1, E2).* Take x with t in the working band, and put
y = h(x), x+ = f_h(x) = F(x, h(x)). By E1 the exact map sends (x, y) to (x+, y+) with
y+ = D(T) y + r(x, h(x)), since |h| <= p^M <= 1 puts the point in the domain of the form (E2).
Stable components: read the first fixed point equation at the point x+ = f_h(x), that is, at
f_h^-1(x+) = x. It says h_s(x+) = D_s h_s(x) + r_s(x, h(x)) = y+_s. Unstable components: the
second equation at x says D_u h_u(x) = h_u(x+) - r_u(x, h(x)), so y+_u = D_u h_u(x) + r_u = h_u(x+).
So y+ = h(x+), that is P(x, h(x)) = (f_h(x), h(f_h(x))) (program
`the_fixed_point_equations_give_invariance_of_the_graph`). Because y is measured in the basis at
the point's own t, the z-coordinate of the image is z_*(t+) + p^12 B(t+) h(x+), the graph value
at x+. No point of the argument looks at t outside the working band, so the cut-off of the
extension plays no part. G of h43 is f_h written in (lambda, t), since its increments are those
of the exact map on the graph (h43 sec 1, tau = tau_e(lambda, t, h)).

*Invariance of Gamma under P.* Take x in Gamma_t. Then G(x) is in Gamma_t, so P(Phi(c)) = Phi(F(c)) for c in C_psi, and P(Gamma) = Gamma.
No iterate leaves the band: Gamma_t lies in 3d < t < 4d (section 4). This also gives that the
extension is not used outside the band: the cut-off only changes the coefficients where t is
outside the working band, and every point of Gamma has t inside it.

*Rotation number.* The lift of the return map on Gamma, in the unscaled longitude, is the
lift of lambda -> lambda + omega~(lambda, t(lambda)). By the definition of r this is
lambda + n + gamma0 + psi(lambda) (n integer, with r = omega~ - n - gamma0). Compare it with the chart
lift g(x) = x + gamma0 + psi(x): they differ by the integer n at every step, so the rotation
numbers differ by n. The rotation number of g is gamma0 + m for an integer m, and m = 0 by H1
of r2-g4-herman-statement-read: psi vanishes at some point x0 (rotation lemma), and
|m| <= (1 + 0.0067) ||psi||_W <= 1.0067 * 0.1175 < 1/2 (program
`the_lifted_rotation_number_is_n_plus_gamma_zero`). So m = 0. The rotation number of the section
map on Gamma is gamma0 mod 1, the golden mean mod 1, irrational. Because Gamma projects to T by a
degree-one map, any other degree-one angle coordinate on Gamma (see section 5) gives the same
rotation number mod 1. QED

## 4. (3) The t-oscillation is O(p^3), and the band is open

**Claim 3.** For 0 < p <= 1 small, Gamma_t lies in 3d < t < 4d, hence in (2d, 5d), and its t-oscillation is
at most p^3 / mu. So it is O(p^3) with constant 1/mu = 2/m_d, which depends on d only.

*Proof.* Band: |psi| <= 0.0046 <= 2, and the set |r| <= 2 of the chart lies in 3d < t < 4d (h43
sec 3, part 2: it is inside |t - 7d/2| < 4 p^3 / mu <= d/2). So t(lambda) is in (3d, 4d) for all
lambda, and then in (2d, 5d) (program `the_strip_window_lies_in_the_open_band`). The band is
open as required: neither end is touched, with margin d/2 on each side.

Oscillation: for lambda1, lambda2 on the circle choose the arc of length at most 1/2. By the mean
value theorem, in each slot,

    |t(lambda1) - t(lambda2)| <= |T(lambda1, psi1) - T(lambda2, psi1)| + |T(lambda2, psi1) - T(lambda2, psi2)|
                              <= sup |T_lambda| / 2 + sup |T_r| * (2 * 0.0046).

By (R), sup |T_lambda| <= p^K / mu (it is b_lambda / W_t, and b is O(p^K) for every fixed K) and
sup |T_r| <= p^3 / mu (it is p^3 / W_t, "each r-derivative gains p^3", h43 sec 4 and 6). With K >= 3 and
p <= 1, p^K <= p^3, so the oscillation is at most (1/2 + 0.0092) p^3 / mu <= p^3 / mu
(program `the_t_oscillation_is_at_most_p_cubed_over_mu`). QED

Two remarks.

- The count d_t r ~ p^-3 in the task is the same fact read the other way: t varies by p^3 / mu per unit
  of r, and the circle has r in an interval of length 0.0092. In t it is therefore much thinner than
  the strip (width 8 p^3 / mu), by the factor 0.0092 / 4 against the window.
- The O(p^3) uses T_lambda = O(p^3), which holds because b = O(p^K) for every fixed K (R3). With only
  T_lambda = O(p^K), K < 3, the band claim would hold but the O(p^3) claim would not follow.

## 5. (4) The angle

The chart (lambda, t) -> (lambda, r) does not touch lambda, so the theta of Herman's theorem is the
lambda of the section coordinates (lambda, t, z), in turns, unscaled (R1: the lift of lambda is
unscaled, and the same lambda that appears in omega~). Phi also leaves lambda alone. So the "image
of theta" in the section is exactly lambda, as a point of T = R/Z.

**lambda is the inner mean longitude, exactly.** Note 184 sec 3 takes the eccentric longitude
F = E + w (E the eccentric anomaly, w the pericentre angle, both from g in the inner plane) and
subtracts "the linear eccentricity term in Kepler's equation". Kepler's equation M = E - e sin E
has only one eccentricity term, e sin E, and with (k, h) = (e cos w, e sin w):

    lambda = M + w = F - e sin(F - w) = F - k sin F + h cos F.

The last form is linear in (k, h), and it is regular at e = 0, where it is the ordinary phase.
So "eccentric longitude minus the linear term" is not an approximation of the mean longitude:
it is the mean longitude, M + w (program `the_regular_longitude_is_exactly_the_mean_longitude`,
which proves the identity from the angle-difference formula taken as given). Its derivative in F
is 1 - e cos(F - w) >= 1 - e > 0, so for an elliptic inner orbit it is a monotone change of angle,
which is the "inverse is smooth by its positive derivative" of the note.

The earlier attempt said the opposite (that lambda is not the mean longitude and that joining
them was open). That was a misreading. What is left of join L is only the reading that the
"inner elements" of note 184 are the osculating Kepler elements of the inner pair, as the note's
words "unscaled inner elements" and "inner mean longitude in turns" say. With that reading, the
image of Herman's theta in the original angle is the inner mean longitude measured from g, in
turns, unscaled. The 2 pi in the area form 2 pi p^2 dt ^ dlambda of note 184 sec 4 confirms the
unit is turns.

## 6. Which hypotheses of notes 184 and 185 are used

Note 184:

- **Sec 3, paragraph on the frequency lift:** F - id has small derivatives; the iteration gives a C^5
  invariant graph z = h with ||h - z_*||_{C^5} <= C p^J. Used for: Phi is a C^2 embedding (h in C^5),
  and for b = O(p^K).
- **Sec 3, the scaled eigen-coordinates and the form x+ = F, y+ = D y + r on |y| <= 1** (E1), and
  **the extension** equal to the true map where t is in the working band (E1). Used for P = the
  extended map at the points of Gamma.
- **Sec 3, the iteration and its fixed point equations** (E2). Used for the invariance of M on the
  working band, shown in section 3 from these.
- **Sec 3, first paragraph, the coordinates:** lambda is the inner mean longitude in turns, via the
  regular longitude (L). Used for item (4).
- **Sec 3, remainder in C^8 (R1) and "p^3 omega tends in C^8" (R2):** through W = a + b, W_t >= mu, and
  the inverse T. These reach us through h43.
- **Sec 4, the circle:** r = lambda_+ - lambda - n - gamma0 and the form (lambda, r) -> (lambda + gamma0 + r,
  r + phi) with C^4 norm of phi tending to 0. The intersection property from the area form is used
  only through the hypothesis of Herman's theorem, supplied by r2-g4-stokes-intersection, not here.
- Not used: sec 5 (the finite traverse), the contraction scale p^12, and the area form itself.

Note 185:

- **Sec 4, claim (5)** (the relative error O(p^4) of p^3 omega through eight derivatives, so Omega0' has a
  fixed sign and the slope W_t is at least mu). Used for the chart, for T_r = p^3 / W_t.
- Nothing from secs 1 to 3 or 5 to 7, nor the use of the circle by the barrier. Section 7 below says
  what the barrier then needs.

## 7. What the barrier needs, and what is left

The barrier of notes 185 and 186 needs: an invariant essential circle on M, with both ends of the
band on different sides of it, and no leak through the extended map's cut-off. This leaf gives the
circle (Claim 2) and its place in the open band (Claim 3). It does not show that the circle
separates the two ends of the band *on M*. That is the topological leaf (r3-k8-topology-graph-separation):
Gamma_t is the graph of a continuous t(lambda) over T inside the cylinder (lambda, t), t in (2d, 5d), so
the points of the cylinder with t > t(lambda) and t < t(lambda) are the two components of its
complement, containing the two boundary circles. The statement as read in the notes is the first
sentence, and it is elementary for a graph; the second (separation on the 6-dimensional section) does
not follow by itself, because Gamma is a curve, and a curve does not separate a six-dimensional
section. What separates is M intersected with the working band, a surface, which Gamma cuts
into two halves. This is the content of the notes, and it uses that the trajectory stays on or near M. That
is the business of H44, not of this leaf.

## 8. Unshown steps

- **S.** Herman's theorem, with its constants. The proof is not read.
- **R.** The chart facts R1 to R3 of h43, from notes 184 and 185, as read.
- **E1.** The form of the exact return map in the scaled eigen-coordinates on |y| <= 1 over the
  working band, and the extension equal to it there.
- **E2.** The C^5 limit h exists, |h| <= p^M, and solves both fixed point equations.
- **L (reading only).** The "inner elements" of note 184 are the osculating Kepler elements of the
  inner pair. The identity "regular longitude = mean longitude" is shown.
- The topological facts of section 2 by name, textbook.
- Nothing is a float. Every number is a rational or a proved inequality.

`uv run chemlean three_bodies/leaves/r3-k6-herman-conclusion-transport.chem.py`: not finished, 13
theorems, 5 resting on a sorry (the four sorries and the lemma), 7 resting on `given`, none false.
`--sorries` lists four: `herman_theorem_a2_pair`, `chart_facts_r1_to_r3`,
`true_map_in_scaled_eigen_coordinates_on_band`, `graph_solves_the_fixed_point_equations`. Each
stands for a general statement, and no case was substituted for one.
