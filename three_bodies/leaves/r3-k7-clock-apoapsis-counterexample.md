# r3. The eccentricity form at a short prefix: a counterexample (serves k7-clock, kind impossibility)

Status: **proved-conditional.** The claim "e <= C p^2 at every time of a short safe prefix" is
**false**, for every constant C. The hypotheses of h12 are consistent with an inner Kepler ellipse
with a = 1, e = 1/2, with the third body at R of order 1/p^2, and the prefix [0, 4] is safe. Every
number is checked by a program. Three steps are hand proofs written out below (a Gronwall step,
an outer-distance bootstrap, and the Jacobi form of the equations). Float runs agree and are marked
as evidence.
Program: [r3-k7-clock-apoapsis-counterexample.chem.py](r3-k7-clock-apoapsis-counterexample.chem.py).
`uv run chemlean` says "not finished (20 theorems; resting 3 on sorry, 16 on assumptions)".
`--sorries` lists exactly the three hand steps of section 8.

Two things in the sketch of r2-g6a-inner-floor-from-periapsis section 5 are corrected here.

1. **Apoapsis start does not give a prefix of length 4.** From apoapsis (E = pi) the pair is at
   r >= 1 only until cos E = 0, that is for pi/2 + 1/2 = 2.07 time units. The "pi + 1 > 4"
   of the sketch is the whole arc with cos E <= 0, which is centred on apoapsis. So the prefix [0, 4]
   needs a start **two time units before apoapsis**, where r = 1.03 and e is still exactly 1/2.
   (A start at apoapsis itself works with the prefix [0, 2], by the same proof.)
2. **The outer binding is consistent, but not with every b0.** See section 3.

## Joins by reading, and sources

Each is read, not checked by a program, unless marked.

* **J1. The Jacobi form** of note 95 section 1: definitions of q, Y, u, V, r, R, s, h, eps, B,
  b = u x s - q/r, L = s + rho h, E = eps + rho B - Psi, Psi, p = rho sqrt(K)/|L|, with
  alpha, beta, nu, gamma, K = 1 + gamma, lambda = gamma/nu, rho = lambda/K, in units d = 1, time
  sqrt(d^3/(G(m1+m2))), energy G m1 m2/d. **Read** (note 95 sections 1 and 2). Not rederived,
  except that the equation q'' = -q/r^3 + T is derived in section 4 from Newton's law.
  Sorry `hand_the_jacobi_form_and_the_definitions_of_note_95`.
* **J2a. Caveat on T.** h12's hypotheses list also asks for a safe prefix with T >= tau1 = 20. The
  prefix here has T = 4 and cannot be longer (the pair crosses r = 1 soon after). So the example
  satisfies every hypothesis of h12 **at t = 0** and the safe-prefix hypothesis only with T = 4. It refutes the
  statement about *short* prefixes (the sketch's claim), not a claim that already assumes T >= 2 sup W.
* **J2. The hypotheses of h12 at t = 0:** pair 12 closest, all gaps >= 1, 0 < p < p0,
  |E + 1/2| <= eta p^2, -rho B >= b0 p^2 with b0 > 0, masses fixed, a safe prefix [0, T].
  Source: h12 (the hypotheses list, **read**) and r2-g6a-inner-floor-from-periapsis J3 (**read in
  full**). h12 (i), (ii) hold on a safe prefix of any length (that leaf's J3). I did not reread
  h12's proof of that. The "T >= tau1 = 20" in h12's hypotheses list is for part (b) only
  (that leaf, section 4, "What tau1 does now"). So a prefix of length 4 is admissible input to the
  parts of h12 that are not (b').
* **J3. The statement refuted:** "e <= 50 d p^2 at every time of a short safe prefix" in the
  sketch of r2-g6a-inner-floor-from-periapsis section 5, and the form `e <= (3/2)(4 C p^2 + theta)`
  that h14 and h311 consume. **Read** (the first, and r3-k7-clock-eccentricity-window section 1).
* **J4. Window geometry:** W(t) = 7 a^(3/2); the lemma of r3-k7-clock-eccentricity-window
  (proved-conditional, **read**) gives e small only at times with a window. This example has none
  (section 7). It is consistent with that lemma.
* **S. Classical facts, quoted:** pi > 3.14; e < 2.7183; sin x >= x - x^3/6 and cos x >= 1 - x^2/2
  for x >= 0; Kepler's equation t = E - e sin E and r = a(1 - e cos E); the Gronwall inequality;
  Newton's law of gravitation. No outside paper was read.
* **Float run:** section 6, evidence only.

## 1. The statement, made precise

Fix masses m1, m2, m3 > 0 and the constants eta, b0 with 0 < b0 < eta. Let K, lambda, rho be as in J1.

> **Claim (refuted).** There are constants C_e and p0, depending only on the masses and eta, b0,
> such that for every configuration at t = 0 satisfying the hypotheses of J2 with p < p0, and every
> safe prefix [0, T], every t in [0, T] has e(t) <= C_e p^2.
>
> **Theorem (counterexample).** Let 0 < b0 < min(eta, lambda/2). There is a sequence p_n -> 0 and
> configurations x_n at t = 0 satisfying all the hypotheses of J2 with p = p_n and with R(0) of order
> 1/p_n^2, such that the solution exists on [0, 4], has all three gaps >= 1 there, and has
> e(0) = 1/2 exactly and e(t) >= 1/2 - 10^(-3) on [0, 4]. Hence for every C_e, e(0) > C_e p_n^2 once
> p_n^2 < 1/(2 C_e) (`the_floor_is_not_the_eccentricity_one_half_start_for_any_constant`).
> In particular e(0) > 50 p^2 for p < 1/10 (`the_eccentricity_one_half_exceeds_fifty_p_squared...`).

The restriction b0 < lambda/2 is **necessary**, see section 3. For b0 >= lambda/2 the hypotheses
are empty for small p, and the claim holds vacuously.

## 2. The configuration

Bodies of masses m1, m2, m3. Write alpha = m1/(m1+m2), beta = 1 - alpha, nu = alpha beta,
gamma = m3/(m1+m2). Units as in J1, G = 1 and m1 + m2 = 1 (so the unit time is sqrt(d^3/G(m1+m2))).

**Inner pair.** Take the Kepler ellipse q_B(t) of the equation q'' = -q/r^3 with a = 1, e = 1/2,
counter-clockwise, with apoapsis at t = 2: r_B(t) = 1 - (1/2) cos E, t - 2 = E - (1/2) sin E - pi.
Its energy is eps = -1/2 exactly and s = q x u = sqrt(a (1 - e^2)) = sqrt(3)/2 exactly. The start
is (q, u)(0) = (q_B, q_B')(0), the point two time units before apoapsis, where r(0) = r_B(2) > 1.0299
(section 4, step 1). So pair 12 has gap about 1.03 at t = 0.

**Outer body.** Pair centre c at the origin. Y(0) = (R, 0), V(0) = (0, w), counter-clockwise, with

    w = sqrt(K/(kappa R)),   kappa > 1 solving   2 b kappa^2 - 2 lambda kappa + lambda = 0,

where b is any number with b0 < b < min(eta, lambda/2). The root exists:
f(k) = 2 b k^2 - 2 lambda k + lambda has f(1) = 2b - lambda < 0 and f(2 lambda/b) > 0, so a root
above 1 exists (`the_quadratic_has_a_root_above_one_when_b_is_below_half_lambda`). With kappa = 1 the
outer orbit would be circular; kappa > 1 puts the start at **apoapsis of the outer orbit**.
R is the free large parameter. p is then **defined** by J1, p = rho sqrt(K)/|L|.

## 3. Compatibility of the hypotheses (E, B, outer orbit) with this inner state

This is the check the task asked for. Everything is exact.

* L = s + rho h with s = sqrt(3)/2 and h = R w = sqrt(K R/kappa). Put X = rho h = rho sqrt(K R/kappa)
  and theta = X/(s + X) in (0, 1). Then p = rho sqrt(K)/(s + X), so p^2 (s+X)^2 = rho^2 K, and
  R rho^2 K = kappa X^2. Hence **p^2 R/kappa = theta^2**, and theta -> 1 as R -> infinity:
  **R = kappa theta^2/p^2** is of order 1/p^2, as the sketch said. (This also satisfies
  h12 (ii), R >= c1/p - 2 C1, for small p.)
* B = w^2/2 - K/R = -(K/R)(2 kappa - 1)/(2 kappa), so
  **-rho B = lambda (2 kappa - 1)/(2 kappa R)** (rho K = lambda), and by the quadratic of section 2
  `nb R = b kappa` (`the_binding_times_R_is_b_times_kappa`), where nb = -rho B. Then
  **-rho B/p^2 = b/theta^2** (`minus_rho_B_is_b_times_one_over_theta_squared_of_p_squared`,
  which is nb X^2 = b p^2 (s+X)^2). Since theta < 1, -rho B > b p^2 > b0 p^2. **So -rho B >= b0 p^2 holds
  for every R**, not only large R.
* Psi: by |1/|Y + z| - 1/R| <= |z|/(R(R - |z|)) and the weights alpha, beta,
  |Psi| <= 4 lambda nu/(R(R-2)) <= 8 lambda nu/R^2 for R >= 4 and r <= 2
  (`the_Psi_bound_is_second_order_in_one_over_R`; the first-order cancellation is not used).
  So |Psi|/p^2 <= 8 lambda nu/(kappa theta^2 R) -> 0.
* E = eps + rho B - Psi, eps = -1/2, so E + 1/2 = rho B - Psi and
  |E + 1/2|/p^2 <= b/theta^2 + |Psi|/p^2. For R so large that theta^2 >= 2b/(eta + b) and
  |Psi|/p^2 <= (eta - b)/2 this is at most eta
  (`the_binding_exceeds_b0_and_the_energy_offset_is_within_eta`). So **|E + 1/2| <= eta p^2**.
* Gaps at t = 0: d12 = r(0) > 1.0299, d13, d23 >= R - 2 >= 1. Pair 12 is the closest.
* **The hypotheses of J2 are all satisfied** at t = 0 for every R above a threshold R_*(masses, eta, b, b0).

**Why b0 < lambda/2 is necessary (hand, any configuration).** B = |V|^2/2 - K/R >= |h|^2/(2R^2) - K/R
>= -K^2/(2|h|^2) (the minimum over R of the right side), since |V| >= |h|/R. And
|h| >= (|L| - |s|)/rho with |L| = rho sqrt(K)/p and |s| bounded, so
-rho B <= (lambda/2) p^2 (1 + O(p)). With b0 > lambda/2 the hypothesis -rho B >= b0 p^2 fails for
small p. The binding is also not free in the other direction: the example reaches every b in
(0, lambda/2), by the choice of kappa.

**Remark (eta <= b0).** In the example eps = -1/2 exactly, so E + 1/2 is about -b p^2, which needs
eta > b0. If eta <= b0, set eps = -1/2 + b p^2 (change the speed at apoapsis by O(p^2)). Then E + 1/2 =
O(R^-2) and any eta > 0 works. This changes a to 1 + O(p^2) and e to 1/2 - O(p^2). I did not
write out the (routine) changes; nothing here rests on it.

## 4. The safe prefix: perturbation of the Kepler ellipse (hand, with programs)

**The equation of q.** Let g(z) = z/|z|^3. Newton gives
x1'' = m2 q/r^3 + m3 (x3 - x1)/d13^3 and x2'' = -m1 q/r^3 + m3 (x3 - x2)/d23^3. Subtract:

    q'' = -(m1+m2) q/r^3 + m3 [ g(x3 - x2) - g(x3 - x1) ] = -q/r^3 + T,     m1 + m2 = 1.

**The tide.** Dg(z) = (I - 3 n n^T)/|z|^3 has norm 2/|z|^3. The segment from x3 - x1 to x3 - x2 is
the set of x3 - x_s with x_s on the pair segment. The mean value inequality gives
|T| <= gamma r sup 2/|z|^3 = 2 gamma r/D^3, D the least distance of body three to the pair segment.
This is the tide bound of r2-g6a-tide-bound (read through r2-g6a-inner-floor-from-periapsis J5),
here re-derived in three lines. With r <= 2 and |Y| > 3R/4 (the closed bootstrap of section 5, which uses only r <= 2 and so does not
depend on this step), every segment point is at least 3R/4 - 2 >= R/2 from body three for R >= 8: **|T| <= 32 gamma/R^3** (`the_tide_is_at_most_32_gamma_over_R_cubed`). If R^3 >= 2400000 gamma
then |T| <= tau := 1/75000 (`a_large_enough_R_gives_the_tide_below_one_over_75000`).

**Step 1. The base orbit stays outside the floor.** r_B(t) = 1 - cos(E)/2 with E - sin(E)/2 = pi + (t-2).
r_B is symmetric about t = 2 and decreasing in |t - 2|. At t = 0 and t = 4 (two time units from
apoapsis): put E1 = 3 pi/2 - x, x = 3/50. The mean anomaly M(E1) - pi = pi/2 - x + cos(x)/2 > 2 and
r(E1) = 1 + sin(x)/2 > 1.0299 (`the_kepler_orbit_is_still_outside_the_floor_two_time_units_from_apoapsis`).
M is increasing in E, so the time 2 is reached at some E < E1; r decreases there, so
r_B(0) = r_B(4) > 1.0299. So **1.0299 < r_B(t) <= 3/2 on [0, 4]**. (Float: r_B(0) = 1.0348.)

**Step 2. Gronwall with a bootstrap.** Let delta = q - q_B, y = |delta| + |delta'|; y(0) = 0 because
the data agree. While the solution exists and |delta| <= 1/50 on [0, t]:
the points on the segment from q_B to q have r >= 1.0299 - 0.02 > 1
(`the_jacobian_bound_two_over_r_cubed_is_at_most_two_on_the_tube`), so
|F(q) - F(q_B)| <= 2|delta| with F(q) = -q/r^3, norm of DF equal to 2/r^3 < 2. Then
|delta''| <= 2|delta| + |T|, so y' <= 2y + tau and y(t) <= tau (e^(2t) - 1)/2 <= tau e^8/2 on [0, 4].
With e^8 < 3000 (`e_to_the_eight_is_below_3000`) and tau <= 1/75000: y < 1/50
(`the_gronwall_bound_stays_inside_one_fiftieth`). So |delta| < 1/50 strictly, and the continuity
argument closes: the set of t where |delta| <= 1/50 and the solution exists is closed and, by the
strict inequality, open in [0, 4]. In the same range 1 < r < 2
(`the_perturbed_orbit_stays_between_one_and_two`), which is what the tide bound used. This is the
sorry `hand_the_perturbed_kepler_orbit_stays_within_one_fiftieth_on_zero_to_four`; the numbers are
program theorems, the Gronwall inequality is quoted.

**The eccentricity along the prefix.** e = |b| with b = u x s - q/r, a smooth function of (q, u) on
r in [1, 2], |u| <= 2, with a Lipschitz constant below 20 there. So |e(t) - 1/2| <= 20 y(t), and y <= tau e^8/2 <= 1500 tau gives e(t) >= 1/2 - 3 * 10^4 tau, and tau = 32 gamma/R^3 can be made
below 10^-8. So **e(t) >= 1/2 - 10^-3 on [0, 4]** once R is large (hand; the Lipschitz constant is
not checked by a program, and nothing but the "at every time" remark uses it). At t = 0 the value
e(0) = 1/2 is exact, which is all the refutation needs.

## 5. The outer body stays far (hand, with a program step)

Let D0 = min(d13, d23). From x3'' = -[m1 (x3 - x1)/d13^3 + m2 (x3 - x2)/d23^3] and
c'' = alpha x1'' + beta x2'' = m3 [alpha (x3 - x1)/d13^3 + beta (x3 - x2)/d23^3] (the inner
forces cancel since alpha m2 = beta m1), Y'' = x3'' - c'' has |Y''| <= (m1 + m2 + m3 (alpha + beta))/D0^2 = K/D0^2.

Bootstrap: suppose |Y| >= R/2 and r <= 2 on [0, t*]. Then D0 >= |Y| - 2 >= R/4 for R >= 8, so
|Y''| <= 16 K/R^2 and |Y(t) - Y(0)| <= 4 w + 8 * 16 K/R^2 = 4 w + 128 K/R^2, with
w <= sqrt(K/R) (kappa >= 1). For R >= 100 (1 + K) this is below R/4, so |Y(t)| > 3R/4 > R/2
(`the_bootstrap_on_the_outer_distance_closes`). The two bootstraps (this and section 4) are run
together on the largest t* where both hold; neither can fail first. Result: d13, d23 >= |Y| - 2 >= R/2 - 2 >= 1
on [0, 4], and d12 = r > 1. **So [0, 4] is a safe prefix.** Existence: the vector field is smooth
while all gaps are positive. This is the sorry `hand_the_outer_body_stays_beyond_half_of_R_on_zero_to_four`.

## 6. Float evidence (not proof)

A fourth-order Runge-Kutta run (step 0.002, all three bodies, plain Cartesian, double precision) of the
full three-body problem. Masses m1 = m2 = 1/2, m3 = 1 (so nu = 1/4, K = 2, lambda = 4, rho = 2,
lambda/2 = 2), b = 3/4, kappa = 4.775, start two time units before apoapsis. The diagnostics use the
definitions of J1. The script is at the end of this file.

    R      p        E+1/2      -rhoB/p^2   e(0)       min gap on [0,4]   e on [0,4]            50 p^2
    1e2    0.2048   -3.58e-2   0.8537      0.500000   1.03477            [0.499998, 0.500000]  2.1
    1e3    0.06767  -3.58e-3   0.7821      0.500000   1.03477            [0.500000, 0.500000]  0.229
    1e4    0.02171  -3.58e-4   0.7601      0.500000   1.03477            [0.500000, 0.500000]  0.0236
    1e5    0.006895 -3.58e-5   0.7532      0.500000   1.03477            [0.500000, 0.500000]  0.00238
    1e6    0.002184 -3.58e-6   0.7510      0.500000   1.03477            [0.500000, 0.500000]  0.000238

Read: -rho B/p^2 tends to b = 0.75 from above, as section 3 says (b/theta^2). |E + 1/2| = 0.75 p^2
(eta = 1 is enough, and so is any eta > 3/4). The minimum gap is the base orbit's 1.0348, the
smallest r_B at the two ends of [0, 4]. e is 0.5 to six digits all along. 50 p^2 < e for p < 0.0995,
which the table shows at R >= 1e3. R p^2 -> kappa = 4.775 (check: 1e6 * 0.002184^2 = 4.77).

## 7. What this says about the eccentricity form and the window clause

* **The form `e <= C_e p^2` at every time of a short safe prefix is false.** For every C_e, take
  p_n with p_n^2 < 1/(2 C_e). The hypotheses of h12 at t = 0 do not bound e; they bound E and B, and the
  inner energy eps = -1/2 is compatible with every e in [0, 1) (a = 1 is fixed by eps; e is free).
* **It is consistent with the window lemma.** Here a = 1, W = 7 a^(3/2) = 7 and T = 4 < 7, so no time of
  [0, 4] has a window on either side (`a_prefix_of_length_four_is_shorter_than_one_window_at_a_equal_one`).
  The lemma of r3-k7-clock-eccentricity-window says e is small **only** at times with a window. Here
  the pair would cross r = 1 within 2.07 time units of apoapsis, so this start has no safe prefix of
  length 7 or more at all. It is the reason the window clause is there. Nothing is contradicted.
* **Status of the eccentricity form.** Answer to the question of the task: the hypotheses are
  consistent with such a start, the refutation stands, and the form needs the window clause
  (`T >= 2 W`, or a window on one side of t). The corrected statement is the lemma of
  r3-k7-clock-eccentricity-window, which is true as written there, and is **sharp in this sense**:
  the window clause cannot be replaced by a bound uniform over short safe prefixes.
* **What is not claimed.** I did not check where h14 and h311 apply the form (their prefixes). If
  they apply it at a time of a safe prefix shorter than 2W, they need the window clause. I did not
  reread them for this. If h12's (b') needs a long prefix, nothing here changes (b'): the energy floor
  holds at all times, with the drift step (r2-g6a-inner-floor-from-periapsis section 3); only the
  eccentricity form fails.
* **A start at apoapsis itself** (t = 0 at E = pi) has the safe forward time pi/2 + 1/2 = 2.07 only;
  the proof of sections 4 and 5 with [0, 2] in place of [0, 4] gives the same conclusion with
  y <= tau e^4/2. I ran only the [0, 4] start in the float run.

## 8. What is open (precise)

* **O1.** `hand_the_perturbed_kepler_orbit_stays_within_one_fiftieth_on_zero_to_four`: written out in
  section 4. Gronwall, a bootstrap, and the norm of DF (an eigenvalue computation). Not a program.
* **O2.** `hand_the_outer_body_stays_beyond_half_of_R_on_zero_to_four`: written out in section 5.
* **O3.** `hand_the_jacobi_form_and_the_definitions_of_note_95`: J1, read. The equation of q is
  derived in section 4. The definitions of p, E, B, Psi, L and the identity E = eps + rho B - Psi are
  note 95's; the program uses them only through the algebra of section 3, which assumes
  p = rho sqrt(K)/(s + X) and B = w^2/2 - K/R, both by the definitions of J1 with s, h along the same axis.
* The Lipschitz constant 20 for e = |b| and the remark on eta <= b0: hand, unshown, not needed for
  the refutation (only e(0) = 1/2 is).

## Checks run

`uv run chemlean three_bodies/leaves/r3-k7-clock-apoapsis-counterexample.chem.py`: "not finished (20
theorems; resting 3 on sorry, 16 on assumptions)". `--sorries` lists the three steps of section 8.
Negative control (a copy in the scratch folder): replacing 1.0299 by 1.0310 in the Kepler margin
theorem is rejected (it fails for sn = 31/500). The full suite and ruff were not run, by instruction.

## Appendix. The float script (run with plain `python3`, about a minute)

```python
import math
# units G=1, m1=m2=1/2, m3=gam=1, d=1
m1=m2=0.5; gam=1.0; m3=gam
al=m1/(m1+m2); be=1-al; nu=al*be; K=1+gam; lam=gam/nu; rho=lam/K
def kepler_pt(M,a=1.0,e=0.5):
    E=M
    for _ in range(100): E=E-(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    x=a*(math.cos(E)-e); y=a*math.sqrt(1-e*e)*math.sin(E)
    n=1.0; rr=a*(1-e*math.cos(E)); vx=-a*a*n*math.sin(E)/rr; vy=a*a*n*math.sqrt(1-e*e)*math.cos(E)/rr
    return (x,y,vx,vy)
def acc(X):
    x=[ (X[0],X[1]),(X[2],X[3]),(X[4],X[5]) ]; m=[m1,m2,m3]
    a=[]
    for i in range(3):
        ax=ay=0
        for j in range(3):
            if i==j: continue
            dx=x[j][0]-x[i][0]; dy=x[j][1]-x[i][1]; d=math.hypot(dx,dy)**3
            ax+=m[j]*dx/d; ay+=m[j]*dy/d
        a+=[ax,ay]
    return a
def f(S):
    return S[6:]+acc(S[:6])
def rk4(S,h):
    k1=f(S); k2=f([s+h/2*k for s,k in zip(S,k1)]); k3=f([s+h/2*k for s,k in zip(S,k2)]); k4=f([s+h*k for s,k in zip(S,k3)])
    return [s+h/6*(a+2*b+2*c+d) for s,a,b,c,d in zip(S,k1,k2,k3,k4)]
def diag(S):
    x1=S[0:2];x2=S[2:4];x3=S[4:6];v1=S[6:8];v2=S[8:10];v3=S[10:12]
    q=[x2[0]-x1[0],x2[1]-x1[1]]; u=[v2[0]-v1[0],v2[1]-v1[1]]
    c=[al*x1[i]+be*x2[i] for i in range(2)]; cv=[al*v1[i]+be*v2[i] for i in range(2)]
    Y=[x3[i]-c[i] for i in range(2)]; V=[v3[i]-cv[i] for i in range(2)]
    r=math.hypot(*q); R=math.hypot(*Y)
    s=q[0]*u[1]-q[1]*u[0]; h=Y[0]*V[1]-Y[1]*V[0]
    eps=(u[0]**2+u[1]**2)/2-1/r; B=(V[0]**2+V[1]**2)/2-K/R
    d1=math.hypot(Y[0]+be*q[0],Y[1]+be*q[1]); d2=math.hypot(Y[0]-al*q[0],Y[1]-al*q[1])
    Psi=lam*(al/d1+be/d2-1/R)
    E=eps+rho*B-Psi; L=s+rho*h; p=rho*math.sqrt(K)/abs(L)
    # b vector
    b=[u[1]*s-q[0]/r, -u[0]*s-q[1]/r]
    e=math.hypot(*b)
    return dict(r=r,R=R,eps=eps,B=B,Psi=Psi,E=E,p=p,e=e,d12=r,d13=d1,d23=d2)
def run(R,bstar,T0=4.0,h=2e-3):
    lamb=lam
    kap=(lamb+math.sqrt(lamb*lamb-2*bstar*lamb))/(2*bstar)
    M0=math.pi-2.0
    x,y,vx,vy=kepler_pt(M0)
    q=[x,y]; u=[vx,vy]
    # pair centre at origin; zero total momentum: v of centre cv=-(m3/(1))... choose c at rest, x3 moving: set Y,V relative to c; total momentum nonzero okay (c at rest)
    w=math.sqrt(K/(kap*R))
    Y=[R,0.0]; V=[0.0,w]
    x1=[-be*q[0],-be*q[1]]; x2=[al*q[0],al*q[1]]; v1=[-be*u[0],-be*u[1]]; v2=[al*u[0],al*u[1]]
    S=x1+x2+[Y[0],Y[1]]+v1+v2+[V[0],V[1]]
    d0=diag(S)
    n=int(T0/h); mind=1e9; emin=9; emax=0
    for i in range(n+1):
        d=diag(S); mind=min(mind,d['d12'],d['d13'],d['d23']); emin=min(emin,d['e']); emax=max(emax,d['e'])
        S=rk4(S,h)
    return kap,d0,mind,emin,emax
for R in [1e2,1e3,1e4,1e5,1e6]:
    kap,d0,mind,emin,emax=run(R,0.75)
    p=d0['p']
    print(f"R={R:.0e} p={p:.4g} kappa={kap:.3f} E+1/2={d0['E']+.5:.4g} ({(d0['E']+.5)/p**2:.4f} p^2) -rhoB/p^2={-rho*d0['B']/p**2:.4f} e0={d0['e']:.6f} mingap={mind:.5f} e range [{emin:.6f},{emax:.6f}] 50p^2={50*p*p:.3g}")
```
