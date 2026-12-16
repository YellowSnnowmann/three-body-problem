# r2. Prefix bounds for H61 (serves H61, kind reduction)

Status: **proved-conditional**. The statement is true as given (two entries are weaker than what the
proof gives, see "Corrections"). Every step is shown except one named `sorry`: note 89 (3), the hit
test, which I take as an input. Program:
[r2-g6c-h61-prefix-bounds.totum.py](r2-g6c-h61-prefix-bounds.totum.py). It checks the real-number
steps only. `--sorries` lists exactly one step, `note_89_three_gives_the_periapsis_floor`.

## Joins by reading, and sources

Joins that no program checks:

* **J1. Jacobi reduction.** In the units of note 95 (G = 1, m1 + m2 = 1, length unit one, floor one),
  with nu = m1 m2, gamma = m3, K = 1 + gamma, rho = gamma/(K nu): the total energy is nu E with
  E = eps + rho B - Psi, the total angular momentum about the centre of mass is J = nu L with
  L = s + rho h, and the kinetic energy is nu |u|^2/2 + (gamma/K) |V|^2/2. The potential is
  nu/r + m3 m1/r13 + m3 m2/r23 = nu/r + gamma/R + nu Psi. I checked the signs of the last line by
  hand here (body 1 sits at Y + beta q from body 3). Note 95 section 1 states it. Read.
* **J2. Textbook steps.** Cauchy-Schwarz for three terms; the triangle inequality; the vector
  identities |V x h| = |V| H (h is orthogonal to V) and (V x h).N = H^2/R (shown in section 4);
  the Taylor remainder with the Hessian of 1/|y| of operator norm 2/|y|^3 (eigenvalues
  2/|y|^3, -1/|y|^3, -1/|y|^3).
* **J3. Meaning of "safe".** All three gaps are at least one at every time of the prefix [0,T] (the
  weak floor of note 95). "Length at least 40 in one direction at each point" is read as: T >= 40, so
  every t in [0,T] has a side of length at least 20 (t or T - t). This is the reading of
  r2-g6a-window-geometry (sibling leaf, in this tree, not re-read here).
* **J4. Continuity of the gaps** along the prefix (floor gives no collision), and that the prefix is
  an interval, hence connected.
* **J5. Note 89 (3), the one `sorry`.** On a point with a safe window of 7 a^(3/2) on one side, with
  D = R/(2a) in the hypothesis (1) of note 89,
  a(1 - e) >= 1 - 2512 gamma a^4/R^3 (note 89 section 5, "p >= d - 2512 gamma a^4/R^3", d = 1).
  This is the input the task names ("note 89 (3)").
  The conversion from (3) to this physical form is a hand join, checked in the second adversarial
  pass: with unit length a the osculating axis, rho = 1 at the instant so 1 - sqrt(1-|s0|^2) = 1 - e0;
  hit distance d/a = 1/a; lambda = 2 gamma/D^3 = 16 gamma a^3/R^3 for D = R/(2a); and 157 * 16 = 2512.
  Contrapositive: the floor forbids a gap below 1, so (3) fails, i.e. (1-e0) + 157 lambda >= 1/a,
  i.e. a(1-e) >= 1 - 157 a lambda = 1 - 2512 gamma a^4/R^3. The state is collision free (floor),
  the window of 7 scaled time units is one side of the prefix (J3), and (1) is the scalar check above.

Sources.

* **Note 185 section 2, first paragraph: read** (it is the text this lemma proves).
* **Note 95 section 1 and section 2: read** (units, E, L, the identities for 1/R and B, and the quoted
  (4)). I did re-open it; the task said "quoted", it is now read.
* **Note 89 sections 1 to 5: read this session.** Its proofs are hand arguments, and I did **not**
  re-derive their constants (157, 15, 29, 7, 2512). Nothing here goes beyond what (1), (3) and
  section 5 state. A sibling leaf, r2-g6a-inner-floor-from-periapsis, has the same input as its J1.
* **Leaf h12 (statement and steps 1 to 5): read.** My sections 1 and 2 repeat its argument in
  slightly different constants, so that this leaf stands alone.
* No outside paper. No float run is used. All numbers are exact.

## Statement

Units of note 95. Masses m1, m2, m3 > 0 fixed (unequal inner masses are **not used**, see below).
Fix eta > 0. Let the orbit have, on the prefix [0,T], T >= 40: all three gaps >= 1, total
conserved E and L with p = rho sqrt(K)/|L|, 0 < p < p0 and |E + 1/2| <= eta p^2. Let the inner pair
be the nearest pair at time 0. The constants C, c, p0 depend only on the masses and eta. Then at
every t in [0,T]:

1. the inner pair is the nearest pair at t, and it has a gap at most C1 while the other two gaps are
   larger than c1/p - 3 C1 (> 2 C1);
2. r = |q| in [1, C1] and |s| <= C;
3. H = sqrt(K)/p + O(1);
4. R >= c1/p - 2 C1 (first), and then R >= c p^-2;
5. B <= C p^2 and B >= -K/R >= -C p^2; so |V| <= C p;
6. a is in [1/2, 1 + C p^2] and a(1 - |b|) >= 1 - C p^3, so |b| <= C p^2.

This is the list of note 185 section 2 ("r, |s| = O(1), R >= c p^-2, |V| = O(p), |b| = O(p^2),
a_inner in [1/2, 1 + O(p)], B <= O(p^2)"), with the semimajor axis range improved.

## Corrections to the task wording

* **"a_inner in [1/2, 1 + O(p)]" is true but weak.** The proof gives 1 + O(p^2) above, and in fact
  a >= a(1-e) >= 1 - O(p^3) from below. The weaker range is what the *first* pass gives (before
  R >= c p^-2). I keep both: item 6 states the stronger one.
* **"|V| = O(p)" needs the second pass.** After R >= c/p only, V^2 = 2(B + K/R) gives |V| = O(sqrt p).
  The bootstrap must run twice. Order in section 5 below.
* **Unequal inner masses are not used.** Nothing here distinguishes m1 = m2. The nearest pair, the
  floor, and the energy are enough. (The hypothesis is needed elsewhere in H, e.g. for w = 5 delta/4.)
* **The 40 is more than needed.** Only 7 a^(3/2) <= 20 (a <= 2) is used.
* **"Excludes nearest-pair tie" is correct and it is a separate fact** (item 1): the unique gap at
  most C1. It uses the angular momentum, not note 89.

## 1. Speeds, the nearest gap, and the diameter

Write S = nu + gamma = m1 m2 + m1 m3 + m2 m3. With p0 so small that eta p0^2 <= 1/4 we have
E <= -1/4, so the total energy W = nu E <= -nu/4.

**Kinetic energy.** The potential U (positive, = minus the potential energy) is at most S, because
every gap is at least one. So T = W + U <= S (theorem `kinetic_energy_is_at_most_S`). Hence
|u|^2 <= 2S/nu, |V|^2 <= 2 S K/gamma, and every body has speed at most V0 in the centre of mass frame.

**Nearest gap.** U >= -W >= nu/4. If g is the smallest gap, U <= S/g. So g <= 4S/nu =: C1
(theorem `nearest_gap_is_bounded_by_the_energy`).

**Diameter.** Let Delta be the largest gap. Every body is within Delta of the centre of mass, and
sum m_i |v_i| <= sqrt(K) sqrt(2T) <= sqrt(2 K S) (Cauchy-Schwarz, J2). So
J <= Delta sqrt(2KS). With J = nu |L| = nu rho sqrt(K)/p this is
Delta >= nu rho/(p sqrt(2S)) =: c0/p (theorem `the_diameter_is_at_least_c0_over_p`, stated for the
squares). This holds at **every** time of the prefix, whichever pair is nearest.

**The third body.** Let the nearest pair be (i,j), third body k, gap g <= C1. The largest gap is
either g or d_ik or d_jk, and each of the last two is at most R + g (the pair centre lies on the
segment ij, within g of each end). So Delta <= R + 2 g, i.e. R >= c0/p - 2 C1
(theorem `the_third_body_is_far_from_the_pair`). Take c1 = c0 and p0 so small that
c1/p0 > 5 C1. Then both other gaps are at least R - g >= c1/p - 3 C1 > 2 C1.


## 2. The pair cannot change (item 1)

At each time exactly one gap is at most C1, and the other two exceed 2 C1. So the sets
{t : d12(t) <= C1} and {t : d12(t) > 2 C1} are disjoint, closed and open in the prefix
(continuity, J4), and cover it. The prefix is connected. At t = 0 pair 12 is the nearest, so
d12(0) <= C1. Hence d12 <= C1 throughout, and pair 12 is the nearest pair at every time. This is
the "nearest pair tie" exclusion: no tie is possible, because a tie would give two gaps at most C1.

Consequently r = d12 is in [1, C1] (floor and item above), |s| = |q x u| <= r |u| <= C1 sqrt(2S/nu),
and rho |h| is within |s| of |L| = rho sqrt(K)/p, so

    sqrt(K)/p - |s|/rho <= H <= sqrt(K)/p + |s|/rho,

which is item 3. For p < p0 small, H^2 <= 4K/p^2 and H^2 >= K/(4 p^2).

## 3. Energy floor on the inner pair: first pass (R >= c1/p)

From J1, rho B = E - eps + Psi.

**Tidal term.** Psi = gamma/nu [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R] with alpha + beta = 1,
alpha beta = nu. Let f(y) = 1/|y|. The first order terms cancel:
alpha beta q.grad f - beta alpha q.grad f = 0. So Psi is a sum of two Taylor remainders, each at most
half the Hessian norm times the square of the displacement:

    |Psi| <= (gamma/nu) (alpha beta^2 + beta alpha^2) r^2 / |y|^3 = gamma r^2/|y|^3,

where |y| >= R - r >= R/2 once R >= 2 C1 (theorem `the_tidal_term_is_third_order` checks the weights
alpha beta^2 + beta alpha^2 = nu and the order of the bound). So |Psi| <= 8 gamma C1^2/R^3
= O(p^3).

**The inner energy.** eps = |u|^2/2 - 1/r >= -1/r >= -1, since r >= 1. And B >= -K/R, so
rho B >= -rho K/R >= -C p (R >= c1/p - 2 C1). Then

    eps = E - rho B + Psi <= -1/2 + eta p^2 + C p + O(p^3) <= -1/2 + C' p.

So for small p: eps < 0, and a = -1/(2 eps) is in [1/2, 1 + 4 C' p]
(theorem `the_inner_energy_gives_the_semimajor_axis_range`). This is the *first pass* range in
note 185 ("[1/2, 1 + O(p)]"). It gives a <= 2, which is all that the next step needs.

## 4. Note 89 (3) with D = R/(2a)

Let t be a time of the prefix and use the side of length at least 20 (J3). Reverse the velocities
if it is the past side. In the units of note 89 (length a, time sqrt(a^3/kappa), kappa = 1 here):

* the window is 7 in these units, i.e. 7 a^(3/2) <= 7 * 2^(3/2) < 20 physical time units
  (theorem `the_window_of_note_89_fits_in_the_prefix`: 49 a^3 <= 392 <= 400);
* the hit distance is d = 1/a (physical gap one);
* scaled outer distance is R/a and D = R/(2a). The hypothesis (1) is
  R/a + 7 min(0, w0) - 2.04 c > D + 49 (1+gamma)/(2 D^2) and lambda = 2 gamma/D^3 <= 0.001.
  Here R/a - D = D = R/(2a) >= R/4 (a <= 2). |w0| <= sqrt(a) |V| <= 2 V0 (J2: speeds bounded),
  c <= 1, D >= 1. With R >= c1/p - 2 C1 and p small, D exceeds the constant
  14 V0 + 3 + 25 (1 + gamma), and 2 gamma/D^3 is small
  (theorem `hypothesis_one_of_note_89_holds_for_small_p`, a scalar check with a named example).
* eps is negative (section 3), and the state is collision-free (floor).

Then note 89 (3) says that if a(1-e) + 2512 gamma a^4/R^3 < 1 there would be a gap below one within
the window. The floor forbids this. So (J5, the `sorry`):

    a (1 - e) >= 1 - theta,       theta = 2512 gamma a^4/R^3 <= C p^3          (a <= 2, R >= c1/p - 3C1).

Since e = |b| >= 0 this gives a >= 1 - theta, so eps = -1/(2a) >= -1/2 - theta/(...) = -1/2 - O(p^3)
(for a >= 1/2: eps >= -1/(2(1-theta)) >= -1/2 - theta).

## 5. The bootstrap, in order

**(a) B <= O(p^2).** rho B = E - eps + Psi <= -1/2 + eta p^2 + 1/2 + theta + 8 gamma C1^2/R^3
<= C p^2 (theorem `the_inner_energy_is_close_to_minus_one_half`). This is item 5, upper bound.

**(b) |A| bounded.** The exact identities (J2; note 95 section 2):

    |A|^2 = 1 + 2 H^2 B/K^2,         1/R = K (1 + A.N)/H^2.

Proof of the first (theorem `the_conic_identity_for_the_outer_eccentricity` for the algebra). With
h = Y x V we have |V x h| = |V| H since V is orthogonal to h. And
(V x h).N = V.(h x N) = R(|V|^2 - (N.V)^2) = H^2/R, because |Y x V|^2 = R^2 (|V|^2 - (N.V)^2).
So |A|^2 = |V|^2 H^2/K^2 - 2 H^2/(K R) + 1 = 1 + (2H^2/K^2)(|V|^2/2 - K/R). The second identity is
A.N = (V x h).N/K - 1 = H^2/(K R) - 1.

Now B <= C2 p^2 and H^2 <= 4K/p^2 give |A|^2 <= 1 + 8 C2/K =: M^2
(theorem `the_outer_eccentricity_is_bounded`; if B < 0 the bound is weaker than the truth, still
valid since H^2 >= 0).

**(c) R >= c p^-2.** 1/R = K(1 + A.N)/H^2 <= K (1 + M)/H^2 and H^2 >= K/(4 p^2) give
1/R <= 4 (1 + M) p^2, i.e. R >= 1/(4 (1+M) p^2) =: c p^-2
(theorem `the_outer_distance_is_of_order_p_to_minus_two`). This is the claim R >= c p^-2.

**(d) |V| = O(p).** V^2 = 2 (B + K/R) <= 2 (C2 + 4 K (1+M)) p^2
(theorem `the_outer_speed_is_of_order_p`). Also B >= -K/R >= -4K(1+M) p^2, so |B| = O(p^2).

**(e) Second pass for a and b.** Now rho B >= -rho K/R >= -C p^2, so eps = E - rho B + Psi
<= -1/2 + eta p^2 + C p^2 + O(p^6) = -1/2 + C' p^2, so a <= 1 + 4 C' p^2
(theorem `the_inner_energy_gives_the_semimajor_axis_range`). With theta = O(R^-3) = O(p^6),
a(1-e) >= 1 - theta, e <= 1, a <= 1 + x, x = 4C'p^2:

    e <= x + theta = O(p^2)     (theorem `the_inner_eccentricity_is_second_order`).

This is |b| = O(p^2). (Even without (c), theta = O(p^3) and a <= 1 + O(p^2) from (e) would not
be available; it is (c) that upgrades a <= 1 + O(p) to 1 + O(p^2), and so b = O(p) to O(p^2).
That is why the bootstrap has two rounds.)

## 6. What this lemma does and does not give for H61

* It fixes the averaging domains: r, |s| = O(1), R >= c p^-2 i.e. xi = 1/(p^2 R) <= 1/c, |V|/p
  bounded so zeta = V/p is in a fixed ball, |b| = O(p^2) so the inner ellipse is p^2-close to
  circular, B <= O(p^2). All constants depend on the masses and eta only, **not on the orbit, T,
  or the point**. That is the "independent of the orbit" requirement.
* It does **not** give lower bounds on xi (xi can be arbitrarily small, R can be huge) nor a lower
  bound on -B/p^2 (B can rise through zero); note 185 uses neither here.
* It does **not** show that ellipse parameters keep the same sign of 1 + A.N: it does, since
  1/R > 0 gives 1 + A.N > 0 always, but |A| < 1 is not claimed, only |A| <= M. (|A| >= 1 means an
  unbound outer orbit and is allowed.)
* Dependence on p0: p0 depends on eta (through eta p0^2 <= 1/4) and on the masses.

## 7. What is left

* The one `sorry`: note 89 (3) with its constants. A proof would re-derive sections 2 to 4 of note
  89 (the trial bound, the clock, the Green's function estimate). A sibling leaf takes it as input
  too. No other step is open.
* J1, J3, J4 are routine hand joins. J2 is textbook.
* The result is conditional on "the prefix is safe", which is the hypothesis NOHIT of note 184, not
  something proved here.
