# r3-k9-uc-uc-fall-tracks-kepler: the fall tracks the Kepler plunge

Leaf `r3-k9-uc-uc-fall-tracks-kepler` (serves k9-uc, kind new-math). It is
sorry 1 of [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md).
Program: [r3-k9-uc-uc-fall-tracks-kepler.chem.py](r3-k9-uc-uc-fall-tracks-kepler.chem.py)
(20 theorems, 3 `sorry`, listed in sec 9).

**Status: proved-conditional, for a corrected statement.** The statement as
given is partly ill-posed (sec 0). The corrected one (sec 2) has a complete
hand proof (sec 3 to 7). Its numbers are checked in chemlean. The hand joins
are in the next list. The explicit constants are crude and not optimised.

## Joins made by reading (no program checks them)

1. Units: G(m1+m2) = 1, so m1 + m2 = 1, nu = m1 m2, gamma = m3, K = 1 + gamma.
   The energy law E = eps + rho B - Psi, rho = gamma/(K nu), is derived by
   hand in sec 1. It is the same law as note 95 sec 1 (read, in the
   neighbouring leaf), but nothing here rests on note 95.
2. The bounds |F| <= 12 K r^2/R^4 and |Psi| <= 8 gamma r^2/R^3 for r <= R/2
   (sec 1). They use Taylor to second order and |D^3 (1/|x|)| <= 6/|x|^4
   (Legendre P_3, and Banach's polarisation for symmetric forms). Textbook, not
   read. Float scan of 2*10^4 random configurations: largest ratios 7.4 against
   the bound 48, and 1.9 against 8. It is evidence, not proof.
3. The continuity (bootstrap) argument of sec 4 is a hand proof. The program
   checks only the numbers in it.
4. NOHIT up to t1: the inner pair has no collision on [0, t1] (the solution
   exists there). It is a hypothesis, not shown.
5. Sec 8 is a float run: evidence only.

**Sources.** Read: [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md)
sec 0 to 3 and its program (the point-mass formulas of its part 1). Not read:
notes 183 to 187, LEAF_B.md beyond the leaf brief. The leaf's torque estimate
"r^2/R^3" is re-derived here (sec 1), not quoted. No outside paper was read.
Nothing rests on a quoted theorem except join 2 (calculus).

## 0. What is wrong with the statement as given

The task has three claims. Their status:

* **Delta h <= C r^2 r_p^(-3/2).** True (sec 5). Relative size P^(-2).
* **r_p = S T/(2K-T) (1 + O(P^-2)).** True (sec 6).
* **The osculating outer elements stay within relative O(P^-2).** True for h
  and for the eccentricity vector A (absolute O(P^-2), sec 5). **False or
  unproved for the osculating energy B, hence for the osculating semi-major
  axis a and for 1 - e.** Reason: |B0| = K/(2a) ~ K/S is tiny. The
  quadrupole potential at pericentre is of order r^2/r_p^3 ~ P^(-3), which is
  larger than |B0| as soon as S > P^3 (up to a constant). The osculating B at pericentre moves by
  that much (upper bound in sec 5, float run in sec 8: dB/|B0| = 0.14 at P = 20,
  S = 2000). So the osculating apocentre of the orbit at pericentre is not the
  launch one. This does not matter for r_p, which depends on h and on B h^2/K^2
  only (sec 6).
* **"The torque, not h, sets the direction of the first deflection" for
  R ~ S.** Moot for P >= P0. h0 = sqrt(K P) is not small, and the torque
  integral over R >= R1 is at most c r^2 R1^(-3/2) (sec 5). The torque would
  dominate h only for P below about r^4 S^(-3), which is not U_c-mid. (For
  P < P0 the crude constants here do not close; the lemma for P between about
  32 and P0 is not proved here, and not refuted.)

## 1. Set-up, exact equations, two bounds

Jacobi coordinates. x = relative position of the pair (r = |x|), u = x',
Y = third body relative to the pair centre, V = Y', R = |Y|, with m1 + m2 = 1.
Bodies sit at x1 = -m2 x, x2 = m1 x. Then

    Y'' = -K Y/R^3 + F,   F = -K ( sum_i m_i f(Y - x_i) - f(Y) ),  f(y) = y/|y|^3.

Since sum m_i x_i = 0 (centre of mass), the first-order Taylor term cancels, and
sum m_i |x_i|^2 = nu r^2. The second-order remainder with |D^2 f| = |D^3 (1/|x|)|
<= 6/|y|^4 and |y| >= R/2 (for r <= R/2) gives

    (1.1)   |F| <= K * (1/2) * 96 * nu r^2/R^4 <= 12 K r^2/R^4      (join 2).

This is the torque estimate: torque on the outer angular momentum is
|Y x F| <= R |F|, of order r^2/R^3.

The inner relative motion has eps = |u|^2/2 - 1/r. The total energy, divided
by the reduced mass nu of the pair, is

    (1.2)   E = eps + rho B - Psi,   B = |V|^2/2 - K/R,   rho = gamma/(K nu),
            Psi = (gamma/nu) ( sum m_i/|Y - x_i| - 1/R ).

(Kinetic term of the third body is (1/2) (gamma/K) |V|^2, its potential is
-gamma sum m_i/|Y-x_i|.) With |D^2 (1/|x|)| = 2/|x|^3 and the same Taylor step,

    (1.3)   |Psi| <= 8 gamma r^2/R^3      (r <= R/2).

Also exactly: with h = Y x V (a vector in space, a number in the plane),

    h' = Y x F,     B' = V . F,     R'' = |h|^2/R^3 - K/R^2 + F . Y/R,
    R'^2 = 2B + 2K/R - |h|^2/R^2,
    A = V x h - K Y/R,   A' = F x h + V x h'.

The Kepler comparison, with launch data S, T, h0^2 = S T = K P, V0 = h0/S,
B0 = T/(2S) - K/S:

    e0 = (K - T)/K,  r_p(Kepler) = h0^2/(K (1 + e0)) = S T/(2K - T) = (P/2)/(1 - T/(2K)),
    B0 >= -K/S, B0 < 0.

(Checked: `kepler_eccentricity_is_K_minus_T_over_K`,
`kepler_pericentre_is_h_squared_over_K_one_plus_e`,
`kepler_pericentre_is_half_P_up_to_T_over_K`,
`apocentre_binding_is_at_least_minus_K_over_S`.)

## 2. The corrected statement

Constants. Let P0 >= 3*10^4 with P0^3 >= 2.1*10^7 gamma/nu + 7*10^4 gamma. (The
number 3*10^4 comes from sec 4 and is crude. The mass condition is only used in
hypothesis (c).)

**Lemma.** Take a three-body orbit with masses m1 + m2 = 1, nu = m1 m2, gamma =
m3. At t = 0: Y = S, Y . V = 0 (so R'(0) = 0), the pair has semi-major axis
a_inner in [1/2, 2] (so eps(0) <= -1/4), h0^2 = |Y x V|^2 = K P, with P >= P0 and S >= P^3 (U_c has P <= C0 (ln S)^(2/3)/K, so this
holds for S large). Let t1 be the first time t > 0 with R'(t) = 0, assuming the
solution exists on [0, t1] (join 4). Then t1 < infinity and on [0, t1]:

1. **Distance.** R(t) >= 0.4 P and R is strictly decreasing on (0, t1).
2. **Torque.** |h(t) - h0| <= 4.5*10^5 sqrt(K) R(t)^(-3/2) while R(t) <= 8P;
   at t1,
   |h(t1) - h0| <= 4.5*10^5 sqrt(K) P^(-3/2), i.e. relative 4.5*10^5 P^(-2).
   In words: Delta h <= C r^2 r_p^(-3/2) with r <= 8, r_p ~ P/2.
3. **Eccentricity vector.** |A(t1) - A(0)| <= 2.2*10^6 K P^(-2). So the apsidal
   line at t1 is the Kepler one, to angle O(P^-2).
4. **Energy, upper bound only.** |B(t) - B0| <= 2.55*10^6 K P^(-3) on [0, t1]
   (and <= 10^6 K R(t)^(-3) while R(t) >= 8P). This is the best the proof gives.
5. **Inner pair.** |eps(t) - eps(0)| <= 1/8 on [0, t1]; so r <= 8 and
   a_inner(t) in [4/9, 4].
6. **Pericentre.** R(t1) = S T/(2K - T) (1 + theta), |theta| <= 3*10^6 P^(-2).
7. **Time.** 0.24 S^(3/2)/sqrt(K) <= t1 <= 1.9 S^(3/2)/sqrt(K).

The true t1 differs from the Kepler value pi sqrt(a^3/K) by an amount the proof
does not bound sharply; only the order S^(3/2) is claimed (sec 7).

## 3. Plan of the proof

Let tau* be the largest tau <= t1 such that on [0, tau] these hold:

* (a) |h - h0| <= h0/50, so h^2 in [0.96, 1.05] K P
  (`h_tolerance_gives_h_squared_window`);
* (b) |B - B0| <= K/(40 R);
* (c) eps <= -1/8, so r <= 8 (from eps >= -1/r + u^2/2 >= -1/r).

At t = 0 all hold with room (a: 0, b: 0, c: -1/4). By continuity tau* > 0. In
sec 4 and 5 I show on [0, tau*] the bounds (a), (b), (c) hold with strictly
better constants. Then tau* = t1 (or tau* is not a closed condition and the
argument below shows t1 is finite). Everything uses (1.1) and (1.3), which
need r <= R/2: true since r <= 8 and R >= 0.4 P >= 12000 (sec 4 step 1).

## 4. Consequences of (a), (b), (c) on [0, tau*]

**Step 1: R >= 0.4 P.** R'^2 >= 0 gives |h|^2 <= 2 K R + 2 B R^2. By (b), B <= B0 +
K/(40 R) < K/(40 R), so 2 B R^2 <= K R/20. Hence h^2 <= 2.05 K R, and with
h^2 >= 0.96 K P, R >= 0.468 P >= 0.4 P (`radius_stays_above_two_fifths_of_P`).
So |F| <= 12 K * 64/R^4 = 768 K R^-4 and |h'| <= 768 K R^-3.

**Step 2: speed.** |V|^2 = 2 B + 2 K/R <= 2.05 K/R, so |V| <= 1.432 sqrt(K/R)
(`closure_of_B_tolerance_in_the_inner_zone`, first line).

**Step 3: apocentre zone R in [S/4, S].** R'' = (|h|^2/R - K)/R^2 + F.Y/R <=
(1.05 P/R + 768/R^2 - 1) K/R^2 <= -K/(2 R^2) <= -K/(2 S^2), since R >= S/4 >=
250 P (`apocentre_zone_acceleration_is_negative`). With R'(0) = 0, R'(t) <=
-K t/(2 S^2) < 0 for t > 0, and R(t) <= S - K t^2/(4 S^2). It leaves the zone
by time t_a = sqrt(3) S^(3/2)/sqrt(K). The zone contributes at most
(S/4)^-3 t_a <= 111 S^(-3/2) K^(-1/2) to int R^-3 dt.

**Step 4: middle zone R in [8P, S/4] (R decreasing).** R'^2 = 2B + 2K/R - h^2/R^2.
Use 2B >= 2 B0 - K/(20 R) >= -2K/S - K/(20 R) >= -(0.5 + 0.05) K/R (R <= S/4)
and h^2/R^2 <= 1.05 K P/R^2 <= (105/800) K/R. So R'^2 >= K/R
(`middle_zone_radial_speed_squared_at_least_K_over_R`). Then dt <= sqrt(R/K) dR
and int R^-3 dt <= K^(-1/2) (2/3) (8P)^(-3/2) (tiny), int R^(-9/2) dt <= K^(-1/2)
(1/3)(8P)^-3.

**Step 5: zone A, R in [0.7P, 8P].** Same, with S >= 1000 P so 2K/S <= 0.016 K/R:
R'^2 >= 0.434 K/R (`inner_zone_A_radial_speed_squared`). Time in A is at most
(2/3)(8P)^(3/2)/sqrt(0.434 K) <= 34.4 P^(3/2)/sqrt(K).

**Step 6: zone B, R in [0.4P, 0.7P], the turning point.** R'' >= (0.96 P/R - 1)
K/R^2 - 768 K/R^4 >= 0.3 K/R^2 >= 0.612 K/P^2 (`inner_zone_B_convexity`,
R >= 0.4 P >= 110). Entering B at R = 0.7P the speed is at most 1.72
sqrt(K/P). So R' increases from -1.72 sqrt(K/P) at rate >= 0.612 K/P^2 and
reaches 0 within 2.82 P^(3/2)/sqrt(K) (`inner_zone_B_turning_time_constant`),
while R stays >= 0.4 P (step 1). So t1 exists and is finite. R is strictly
decreasing on (0, t1) because R' < 0 there by definition of t1 as first zero.
Time spent in R in [0.4 P, 8 P] is at most 37.3 P^(3/2)/sqrt(K)
(`time_in_zones_A_and_B_is_at_most_37_3`).

**Step 7: time integrals.** Using R >= 0.4 P in zones A and B:

    I3 = int_0^t1 R^-3 dt <= 37.3 (2.5)^3 P^(-3/2) K^(-1/2) + tails <= 583 P^(-3/2) K^(-1/2),
    J  = int R^(-9/2) dt <= 37.3 (2.5)^(9/2) P^-3 K^(-1/2) + tails <= 2310 P^-3 K^(-1/2),
    I4 = int R^-4 dt <= 37.3 (2.5)^4 P^(-5/2) K^(-1/2) + tails <= 1460 P^(-5/2) K^(-1/2),
    I7 = int R^(-7/2) dt <= 37.3 (2.5)^(7/2) P^-2 K^(-1/2) + tails <= 922 P^-2 K^(-1/2).

The tails (apocentre and middle zones, steps 3 and 4) are below 1 percent of
the main term: S >= P^3 >= 1000 P makes S^(-3/2) <= 3.2*10^-5 P^(-3/2).

## 5. Closing (a), (b), (c) and items 2 to 5 of the lemma

**Closing (a).** |h(t) - h0| <= int |h'| <= 768 K I3 <= 4.48*10^5 sqrt(K) P^(-3/2).
Need <= h0/50 = sqrt(K P)/50, i.e. P^2 >= 768 * 583 * 50 = 2.24*10^7: true for
P >= 3*10^4 (`closure_of_h_tolerance`). For a time t with R(t) = R, only the
part of the integral at radii >= R enters, which gives item 2.

**Closing (b).** B' = V . F. |B(t) - B0| <= 768 K * 1.432 sqrt(K) J <= 2.55*10^6 K P^-3
over the whole of [0, tau*] (`closure_of_B_tolerance_in_the_inner_zone`).
At a time with R(t) <= 8P need this at most K/(40 R(t)) >= K/(320 P):
P^2 >= 320 * 2.55*10^6 = 8.2*10^8, true for P >= 3*10^4. At a time with
R(t) >= 8P only the part of the integral at larger radii enters. In the middle
zone it is at most 367 K R^-3 (dt <= sqrt(R/K) dR). The apocentre zone adds at
most 2.864 * 196608 * 1.75 K S^-3 <= 10^6 K S^-3 (|V| <= 2.864 sqrt(K/S), |F| <=
768*256 K S^-4, time <= 1.75 S^(3/2)/sqrt(K)), which is <= 1.6*10^4 K R^-3 for
R <= S/4. So the total is at most 10^6 K R^-3 <= K/(40 R)
(`closure_of_B_tolerance_outside_the_inner_zone`), since R >= 8P >= 2.4*10^5.
(An earlier draft had 367 here and left the apocentre zone out. Fixed in review.)

**Closing (c).** By (1.2), eps(t) - eps(0) = -rho (B(t) - B0) + Psi(t) - Psi(0),
so |Delta eps| <= rho * 2.55*10^6 K P^-3 + 8 gamma * 64/(0.4 P)^3 + (tiny) <=
(2.55*10^6 gamma/nu + 8001 gamma) P^-3, using rho K = gamma/nu. It is at most
1/8 if P^3 >= 8 (2.55*10^6 gamma/nu + 8001 gamma), which follows from the mass
condition of sec 2 (`closure_of_inner_energy`). So eps <= -1/4 + 1/8 = -1/8.
Also eps >= -1 - 1/8, so a_inner = 1/(2|eps|) in [4/9, 4] (item 5).

Everything is strict, so by continuity tau* = t1. That proves items 1, 2, 4, 5
and the finiteness of t1.

**Item 3 (eccentricity vector).** |A'| <= |F||h| + |V||h'| <= 768 K R^-4 * 1.02 sqrt(K P)
+ 1.432 sqrt(K/R) * 768 K R^-3. Integrate: 768 * 1.02 * 1460 K P^(-2) = 1.14*10^6 K P^-2
from the first term, and 1.432 * 768 * 922 K P^-2 = 1.01*10^6 K P^-2 from the
second. Together at most 2.2*10^6 K P^-2. At t = 0, A(0) = V0 x h0 - K Y/S points
along -Y with length K e0, e0 = (K-T)/K > 0.999 (Kepler identity above; by hand), so the angle of A(t1) from the Kepler direction is
at most 2.3*10^6 P^-2 (small for P >= 3*10^4).

## 6. Item 6: the pericentre

At t1, R' = 0, so with B1 = B(t1), h1 = h(t1):

    2 B1 R^2 + 2 K R - h1^2 = 0,   R(t1) = h1^2/(K (1 + sqrt(1 + x))),   x = 2 B1 h1^2/K^2.

Here x = 2 B0 h1^2/K^2 + 2 (B1 - B0) h1^2/K^2. First part: |.| <= 2 (K/S) 1.05 K P/K^2 =
2.1 P/S <= 2.1 P^-2 (S >= P^3). Second part: <= 2 * 2.55*10^6 K P^-3 * 1.05 K P/K^2 <=
5.4*10^6 P^-2. So |x| <= 5.5*10^6 P^-2 <= 0.01 (P >= 3*10^4: 5.5*10^6/9*10^8 = 0.006).
Then 1 + sqrt(1+x) = 2 (1 + theta1) with |theta1| <= 0.26 |x| <= 1.45*10^6 P^-2.
Also h1^2 = h0^2 (1 + theta2), |theta2| <= 2 d + d^2 <= 9*10^5 P^-2 with
d = 4.48*10^5 P^-2. So

    R(t1) = (P/2) (1 + theta3),   |theta3| <= 2.4*10^6 P^-2 (1.01).

Finally S T/(2K - T) = (P/2)/(1 - T/(2K)), T/(2K) = P/(2S) <= P^-2/2, which adds at most
10^5 P^-2. Total at most 3*10^6 P^-2 (`final_constant_for_pericentre`).

This is where the osculating B is not needed to Kepler accuracy: x is a
sum of a tiny term (the launch energy, 2 P/S) and a term of order P^-2 (the
quadrupole shift of B at pericentre times h^2/K^2). The first is invisible,
the second is the claimed error P^-2 itself.

## 7. Item 7: the time

Lower bound. For R in [S/2, S] we have |R'| <= |V| <= 1.432 sqrt(K/R) <=
2.03 sqrt(K/S). The fall from S to S/2 takes at least (S/2)/(2.03 sqrt(K/S)) >=
0.24 S^(3/2)/sqrt(K). Upper bound. t1 <= t_a (step 3) + time in the middle zone
(2/3)(S/4)^(3/2)/sqrt(K) + 37.3 P^(3/2)/sqrt(K) <= 1.9 S^(3/2)/sqrt(K) since
P^(3/2) <= S^(1/2). A sharp statement
t1 = t1(Kepler) (1 + o(1)) is **not claimed**. It would need the time lag
integral of the tide; by the estimates above the lag is O(P^(-1/2)) in time units, which
I believe but did not write (not needed downstream).

## 8. Float evidence (a guess, not a proof)

My own integration (scipy DOP853, rtol 1e-12, atol 1e-14, script not kept):
masses 3/4, 1/4, 1 (K = 2, nu = 3/16, gamma = 1), inner circular r = 1.2,
S = 2000, launch Y.V = 0, h0 = sqrt(K P). First zero of Y.V after 0.5 t1(Kepler).

| P | inner phase | t1 / t1(Kepler) | r_p / r_p(Kepler) | dh / h0 | dB / abs(B0) |
|---|---|---|---|---|---|
| 20 | 0   | 1.0000001 | 0.99933 | 2.4e-5 | 0.143 |
| 20 | 1.5 | 1.0000004 | 0.99934 | -3.2e-5 | 0.120 |
| 40 | 0   | 1.0000000 | 0.99983 | 1.3e-6 | 0.017 |

(The P = 40 run with phase 1.5 timed out and is not claimed.) Here
r_p(Kepler) = S T/(2K-T) = 10.05 (P = 20), 20.20 (P = 40). Reading: r_p error is
about 7*10^-4 at P = 20 (bound P^-2 = 2.5*10^-3 times constants: consistent, and far
below my crude constants), dh/h0 is far below P^-2, and **dB/|B0| is 0.14 at
P = 20 and 0.017 at P = 40, a factor 8 for a factor 2 in P: it scales as P^-3 and
is not O(P^-2) relative to |B0|.** This is what makes the osculating-a claim fail
(sec 0). The inner energy is not shown here.

## 9. What is not shown

`uv run chemlean --sorries` lists three (nothing hidden):

1. `taylor_bounds_on_force_and_potential`: (1.1) and (1.3), constants 12 and 8
   (join 2, calculus).
2. `bootstrap_continuity_argument`: the continuity argument of sec 3 is hand only.
3. `osculating_energy_deviation_is_attained`: the lower bound that makes the
   literal claim false. Only float evidence (sec 8). **Not needed** for the
   corrected lemma. It only says the literal statement cannot be rescued.

What else is hand and not checked: sec 7's sharp time (not claimed); the
statement that A(0) has length K e0 (one line); that e0 > 0.999 needs T < 10^-3 K,
which is S >= 1000 P with P >= 1 (true here). The assumption that the inner pair does
not collide on [0, t1] (join 4) is a hypothesis.

## 10. What this gives downstream

For the kick formula and the sign change (sorries 2 and 3 of the
low-spin-plunge leaf): the orbit reaches pericentre at t1 ~ S^(3/2), with
pericentre distance P/2 (1 + O(P^-2)), pericentre line within O(P^-2), angular
momentum within relative O(P^-2), and the inner pair intact with energy
within 1/8 (in fact within O(P^-3) in absolute terms, sec 5 closing (c)). Those
are the controlled inner phase and the Kepler curve. What it does **not**
give: a leading-order value of B (and so of the exchange of energy) at
pericentre: for that the true B is the conserved quantity E - eps + Psi,
and the kick formula has to be done on the true energy, not on the osculating one.
