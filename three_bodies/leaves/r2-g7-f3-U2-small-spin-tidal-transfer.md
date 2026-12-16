# r2-g7-f3-U2-small-spin-tidal-transfer

Node F3, serves g7-f3, kind computation. Status: **proved-conditional**. A full hand proof is
below, with explicit constants. The program checks the arithmetic of the constants only. The
calculus steps are hand joins (J1 to J8). Two parts of the task as given are false or
ill-posed. They are corrected in Section 1. The link from "total angular momentum small" to
"pair spin small" is not proved (Section 6).

## Joins made by reading, and sources

- J1. Equation of the relative motion. With r = x_j - x_i, s = x_k - X (X the pair centre of
  mass), M = m_i + m_j = mu (G = 1), g(y) = y / |y|^3:
  r'' = -mu r / R^3 + F, F = m_k [ g(s - (m_i/M) r) - g(s + (m_j/M) r) ], R = |r|.
  Hand derivation, Section 2. Not machine checked.
- J2. The matrix Dg(y) = I/|y|^3 - 3 y y^T / |y|^5 has eigenvalues 1/|y|^3 (twice) and
  -2/|y|^3, so its norm is 2/|y|^3. Mean value inequality along a segment. Hand. This
  re-derives the constant of the tidal bound. The earlier leaves quote 16 a / R^3 from
  `for_ever_parting.totum.py` (docstring, read) and note 41 (read in `m0-pair-floor-from-spin`).
  The constant here is 2 m_k R / (Lam - R)^3, with no "R small against Lam" gap: Lam - R is kept.
- J3. d(r x r')/dt = r x F and dE/dt = r' . F. Hand, one line each.
- J4. R'' = c^2 / R^3 - mu / R^2 + (r/R) . F. Hand, from the Lagrange identity
  |r|^2 |r'|^2 - (r . r')^2 = |r x r'|^2.
- J5. If E < 0 then R <= mu / |E| (= 2a) and |r'|^2 = 2(E + mu/R) <= 2 mu / R. Hand.
- J6. Kinetic energy in the centre-of-mass frame is (1/2) mu_r |r'|^2 + (1/2) mu_k |s'|^2, with
  mu_r = m_i m_j / M and mu_k = m_k M / (M + m_k). Standard Jacobi split. Hand.
- J7. The continuation argument (Section 4, Step 5) and integration of R'' <= -eta. Hand.
- J8. Collinear invariance: if the three bodies and their velocities lie on one line, they stay
  on it, so c = 0 and F is along the line. Hand.
- Kepler relations (textbook): **not read**. Nothing here uses them. Only the energy identity
  J5 is used, and it is proved in line.
- `s1-far-gaps-and-pair-identity` and `m0-pair-floor-from-spin` (the estimates the task points
  to): the second was read in part and the tide step is its J2. The first was **not read**.
  Nothing rests on it.
- `f3-no-open-clearance-near-euler-cp.md`: read. It supplies Claim K and the corrected NEAR(d)
  reading. No result of it is used below except as motivation.
- No float is used. The worked example is exact rational arithmetic with rational upper bounds
  for two square roots.

## 1. What is wrong or loose in the statement as given

1. **"L" is used for two things.** The leaver distance and "L small" (total angular momentum).
   Here the leaver distance is Lam (and its value at t1 is called L below), and the total
   angular momentum is written L_tot.
2. **"Explicit L1 independent of h" is false.** A pair with energy close to 0 has a huge apocentre
   (R up to 2a = mu / |E|). No leaver distance fixed in advance makes it tidally small. The
   threshold L1 must depend on the pair size. Here it depends on rho_max = 2 mu / h0 where
   -h0 is the energy per reduced mass (so rho_max = 4 a0). Anything uniform in h0 is wrong.
3. **"Before the leaver can interact" has to be made a hypothesis on the leaver's motion.** The
   leaver is not at rest. At E_tot = 0 it leaves at speed of order sqrt(mu_r h0 / mu_k), the same
   order as the pair's own orbital speed. Section 4 bounds this speed by energy. It is one of
   the conditions that fix L1, and in fact the binding one in the example.
4. **"Next pericentre" is not what is proved.** The proof below shows R reaches d within an
   explicit time tau after t1. It does not identify that moment with a pericentre, and tau is
   far longer than one Kepler period (the radial restoring acceleration is only
   eta ~ mu d eps / rho_max^3). It is a cruder argument that needs no phase tracking. A one
   period version would need Kepler's equation with perturbations. I did not do it.
5. **"c' >= -r |f|" is one half of a two-sided bound.** We use |c|' <= R |F| both ways.
6. **"Planar problem with L small gives NEAR(d)" is not implied.** The hypothesis that works is
   c0^2 < mu d (1 - eps) for the pair's own spin c0. Small total L_tot does not give a small
   c0: the pair and the leaver can carry opposite spin. Section 6 says what is missing.
7. **Collision in the collinear slice** needs the same window conditions with one extra
   (Section 5). It is a binary collision of the pair (i, j), in time at most tau_c, and it
   holds in the problem with exact c = 0.

## 2. Setting and the tidal bound

Masses m_i, m_j, m_k > 0, G = 1, no collision before t1. Put M = m_i + m_j (the "mu" of the
pair), r, s, R = |r|, Lam = |s| as in J1. Then
x_i = X - (m_j/M) r, x_j = X + (m_i/M) r, so
x_k - x_j = s - (m_i/M) r and x_k - x_i = s + (m_j/M) r.
Acceleration of j minus acceleration of i gives J1. Both m_i/M and m_j/M are below 1, so every
point of the segment between the two arguments of g has norm at least Lam - R.

**Tide bound.** If R < Lam then |F| <= 2 m_k R / (Lam - R)^3.
Proof. The two arguments of g differ by r, and the segment between them stays at distance at
least Lam - R > 0 from 0. By J2 the norm of Dg on it is at most 2/(Lam - R)^3. QED.

**Cleaned form.** If also Lam >= L/2 and R <= rho_max <= L/4, then Lam - R >= L/4 and

    |F| <= phi := 128 m_k rho_max / L^3.                                  (T)

(`separation_gives_tidal_constant` in the program.) For comparison, the old 16 a / R^3 form
needs R small against Lam without saying how small. (T) holds as soon as R <= Lam/2 and is
explicit.

Osculating quantities of the pair: spin c(t) = |r x r'|, energy per reduced mass
E(t) = |r'|^2/2 - M/R. By J3, J5:

    |c|' <= R |F|,   |E'| <= |r'| |F|.                                    (D)

## 3. The statement

Fix d > 0, eps in (0, 1], E_tot (the total energy in the centre-of-mass frame) and
E_tot^+ = max(E_tot, 0). Let the pair (i, j), M = m_i + m_j, be bound at time t1:

    E(t1) = -h0 < 0,  rho_max := 2 M / h0 (= 4 a0),  d < R(t1),
    c0 := c(t1) with  c0^2 <= M d (1 - eps).                         (H1)

(If R(t1) <= d the conclusion is already true.) Let the leaver at t1 have Lam(t1) = L.
Put

    eta := M d eps / (4 rho_max^3),  V0 := sqrt(2 M / d),
    tau := V0 / eta + sqrt(2 rho_max / eta).

Let mu_r = m_i m_j / M and mu_k = m_k M / (M + m_k), and

    Vk^2 := (2 / mu_k) ( E_tot^+ + (3/2) mu_r h0 + 4 m_k M / L ).

**Theorem (U2, small-spin tidal transfer).** Assume (H1) and that L satisfies the five
conditions

* (a) L >= 4 rho_max,
* (b) L^3 >= 512 m_k rho_max^4 / (M d eps),
* (c) rho_max phi tau < eps sqrt(M d) / 5, with phi = 128 m_k rho_max / L^3,
* (d) V0 phi tau < h0 / 2,
* (e) Vk tau < L / 2.

Then the true pair distance satisfies R(t) <= d for some t in (t1, t1 + tau]. During that time
the leaver stays at distance Lam >= L/2, no other pair comes within L/4, the pair stays
bound with E in [-3 h0 / 2, -h0 / 2] and the spin stays below the threshold
c^2 <= M d (1 - eps/2). Each condition is monotone in L (tau does not depend on L; phi and
Vk decrease as L grows), so the conditions hold for every L >= L1, where L1 is the largest of the
five thresholds (explicit in each: (a) is linear, (b), (c), (d) are cube bounds; (e), once squared,
is the cubic L^3 > 4 tau^2 (A L + B) with Vk^2 = A + B/L).

The structure is a bootstrap. It is worth reading the five conditions as follows. (a) puts the
pair inside the tidal regime. (b) makes the tide weaker than the restoring acceleration. (c),
(d) make the spin and energy drift stay inside their margins over the window tau. (e) keeps the
leaver far away over the same window.

## 4. Proof (hand)

Suppose the conclusion fails: R > d on [t1, t1 + tau]. Let T* be the supremum of T in
[t1, t1 + tau] such that on [t1, T]:

* (B1) |E - E(t1)| <= h0 / 2,
* (B2) c <= c0 + eps sqrt(M d) / 5,
* (B3) Lam >= L / 2.

These hold at T = t1 (J: B1, B2 trivially, B3 as Lam(t1) = L). We show that they hold on
[t1, T*] with strict inequalities, which gives T* = t1 + tau by continuity.

**Step 1 (size).** On [t1, T*], B1 gives E <= -h0 / 2. By J5, R <= M/|E| <= 2M/h0 = rho_max.
By (a), R <= L/4 and with B3 we get Lam - R >= L/4. So (T) applies: |F| <= phi.

**Step 2 (spin).** By (D) and Step 1, |c|' <= rho_max phi, so on [t1, T*] the change of c is at
most rho_max phi tau < eps sqrt(M d) / 5 by (c). This is strict, so B2 holds with room.
With u = c0 / sqrt(M d), delta = (change)/sqrt(M d): u^2 <= 1 - eps and delta <= eps/5, so
(u + delta)^2 <= 1 - eps/2 (`spin_stays_below_threshold`). Hence

    c^2 <= M d (1 - eps/2)  on [t1, T*].                                  (S)

**Step 3 (energy).** R > d and E < 0 give |r'|^2 <= 2M/R <= 2M/d, so |r'| <= V0. By (D),
|E'| <= V0 phi, and the change of E on [t1, T*] is at most V0 phi tau < h0/2 by (d).
Strict again.

**Step 4 (leaver).** By J6 and energy conservation,
(1/2) mu_k |s'|^2 = E_tot - mu_r E + m_k (m_i / |x_k - x_i| + m_j / |x_k - x_j|).
Here |E| <= 3 h0 / 2 by B1 (Step 3 range) and both distances are at least L/4 by Step 1, so
|s'| <= Vk. Then Lam >= L - Vk tau > L/2 by (e). Strict.

(If the three bodies were also to meet the leaver, the distance bound Lam - R >= L/4 > 0
excludes it on the window.)

**Step 5 (closing).** Steps 2 to 4 give the three inequalities strictly on [t1, T*]. If
T* < t1 + tau, continuity would extend B1 to B3 past T*, contradicting the definition. So
the three hold on all of [t1, t1 + tau].

**Step 6 (radial equation).** By J4, R'' = (c^2 - M R) / R^3 + (r/R).F. By (S), R >= d, and
R <= rho_max:

    M R - c^2 >= M d eps / 2 = eta0 rho_max^3 >= eta0 R^3,  eta0 = M d eps / (2 rho_max^3),

(`radial_restoring_floor`). Hence (M R - c^2)/R^3 >= eta0. By (b), phi <= eta0 / 2
(`tidal_constant_below_half_restoring`). So

    R'' <= -eta0 + phi <= -eta0 / 2 = -eta   whenever d < R <= rho_max on the window.

**Step 7 (time).** With R > d on the whole window, R'(t) <= R'(t1) - eta (t - t1). Now
R'(t1) <= |r'(t1)| <= V0. So for t >= t0 := t1 + V0 / eta we have R'(t) <= -eta (t - t0). Then
R(t) <= R(t0) - eta (t - t0)^2 / 2 <= rho_max - eta (t - t0)^2 / 2. At
t = t0 + sqrt(2 rho_max / eta) = t1 + tau this is <= 0 (`time_to_pass_d`), which contradicts
R > d. Hence R <= d at some time in (t1, t1 + tau]. If R reaches 0 first the pair collides,
which also gives R <= d. QED, modulo J1 to J7.

## 5. Corollaries

**(i) Planar or spatial, small spin.** Under (H1) and (a) to (e) the real pair is NEAR(d) in the
sense of `f3-no-open-clearance-near-euler-cp` Section 1a: some distance at most d in finite
time. This is the transfer of Claim K. Claim K gives the osculating pericentre
q <= c0^2 / mu < d(1 - eps). Our window shows the real pair gets to d, with margin eps lost to
the tide. No claim that the actual minimum is below d(1 - eps).

**(ii) Collinear slice, c = 0 exactly.** Put all bodies on a line with velocities on it (J8).
Then c(t) = 0 for all t, H1 holds with every eps in (0, 1], and Step 2 is vacuous. Take eps = 1
in (b) to (e). Then on (0, rho_max], R'' = -M/R^2 + (r/R).F <= -M/rho_max^2 + phi <= -eta
(`collinear_restoring_floor`). After R reaches d, R' <= 0, so R' stays <= -eta(t - t_d)... and
R reaches 0 within another sqrt(2 d / eta) <= sqrt(2 rho_max / eta). The energy drift over this
collision leg is bounded by the total variation of R: |dE| <= phi * 2 rho_max, which replaces (d).
So **the pair (i, j) collides at a time at most t1 + V0/eta + 2 sqrt(2 rho_max/eta)** provided
(a), (b), (e) hold with tau replaced by that time and phi * 2 rho_max < h0/2. Conditions (c) is
void. This is a binary collision of two bodies in the collinear problem, not a triple collision.
I give this as a sketch. The only new facts are J8 and the monotone variation bound. They are
in the same hand status as above.

## 6. What is not shown

1. **From L_tot small to c0 small (U2c).** The total angular momentum splits as
   L_tot = mu_r (r x r') + mu_k (s x s'). So c0 <= (|L_tot| + mu_k |s x s'|) / mu_r. At large
   Lam the term |s x s'| = Lam times the transverse speed of the leaver. A bound on it is not
   in this leaf. In the near-Euler flow at E = 0 the leaver leaves nearly radially, but the
   transverse part is exactly the quantity U2 needs, and I did not bound it. Hence the
   planar "L small" is a hypothesis on c0, not a consequence of L_tot.
2. **The state at t1.** The theorem is a transfer from a bound pair with large Lam. It does not
   say that nearby non-stable orbits ever reach such a state. That is U2 proper (departure
   with a bound pair and a far leaver) in `f3-no-open-clearance-near-euler-cp` Section 4.
3. **Sharpness.** The window tau is much longer than a period. The conditions (c) to (e) are
   crude (they take worst-case drift over tau). L1 is therefore not sharp. In the example
   below, (e) binds and a smaller L fails (e) but is not proved to fail the claim.
4. **Textbook steps** tagged sorry in the program: Jacobi split, Hessian norm, bootstrap
   continuity (hand proof is in Section 4, but the machine has no continuity).
   The program has three named sorries: bootstrap continuity (J7), Jacobi split with Hessian norm
   (J2, J6), and U2c. J1, J3, J4, J5, J8 carry no sorry and are hand joins only.
   Adversarial re-check: Sections 2 to 4 and the example were re-derived and the constants
   recomputed; no false step found. Section 5 (ii) remains a sketch.

## 7. Worked example (exact rational, checked in the program)

m_i = m_j = m_k = 1, G = 1. So M = 2, mu_r = 1/2, mu_k = 2/3. Take h0 = 4 (a0 = 1/4,
rho_max = 1), d = 1/10, eps = 1/2, E_tot = 0, c0^2 = 1/10 = M d (1 - eps).

* eta = 1/40. V0 = sqrt(40) <= 7, sqrt(2 rho_max / eta) = sqrt(80) <= 9, so tau <= 289.
* (a) L >= 4. (b) L^3 >= 5120.
* (c) and (d) hold for L = 2400 with huge margin: phi = 128 / 2400^3 < 10^-8.
* (e): Vk^2 = 3 (3 + 8 / L) <= 9.02 <= 16, so Vk <= 4, and 4 * 289 = 1156 < 1200 = L/2.
  With L = 1100 it fails, `worked_example_L_just_below_fails_e`.

So L1 <= 2400 in units where the pair has semi-major axis about 1/4 and the pericentre
threshold is 1/10. The binding condition is the leaver's displacement over the long window.
This is the price of the crude time bound in Step 7, not a feature of the dynamics.

## 8. Reduced statements, for the caller

* **U2a (proved-conditional here).** The theorem of Section 3, for any bound pair with a far
  leaver and spin c0^2 <= M d (1 - eps). Joins J1 to J8.
* **U2b (open).** At the departure moment given by McGehee flow near Euler, produce L, h0 and
  c0 satisfying (H1) and (a) to (e). This is the content of U2 in the earlier leaf.
* **U2c (open).** Bound the leaver's angular momentum about the pair so small L_tot implies
  small c0 (Section 6, item 1).

Corrected statement in one line. If a pair (i, j) is bound at t1 with R(t1) > d,
E = -h0 < 0, spin c0^2 <= (m_i + m_j) d (1 - eps), and the leaver is at distance L from the pair's
centre of mass with (a) to (e), then R reaches d within time tau, and in the collinear slice the
pair collides. The constants depend on h0 through rho_max = 2 (m_i + m_j) / h0. No uniform-in-h0
version exists.
