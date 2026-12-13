# r2-g6a-clock-lemma: the clock lemma behind (3) of note 89 (serves G6a-note89, kind new-math)

Status: **proved-conditional.** The statement is true as written. The argument is not
circular once it is done as a continuation (section 3). It rests on S1 and S3 from sibling
leaves (the joins below) and on calculus that is shown by hand here and is three named
sorries in [the program](r2-g6a-clock-lemma.chem.py). The program runs: `chemlean` says
"not finished (12 theorems; resting 3 on sorry, 9 on assumptions)". `--sorries` lists
exactly `sorry_duhamel`, `sorry_integrated_twice`, `sorry_integrals_over_a_turn`.

## Joins by reading, and sources

* **Source.** Note 89 section 4 (`three_bodies/notes/89-b-binary-clock.md`): **read**, in
  full, with sections 1 and 2. Its section 3 is not used. No outside paper. Variation of
  constants for the oscillator is textbook calculus and **not quoted from any source**: it is
  proved in section 4 below.
* **Siblings read.** `r2-g6a-hit-test-contrapositive` (read; it sketches the same Steps and
  uses this lemma as its S4) and `r2-g6a-constants-rational-check` (read; the arithmetic of
  39.2, 156.8, 6.53). `r2-g6a-bootstrap` (its file exists; its Lemma statement was checked to match J1, its proof not audited) and `r2-g6a-kepler-identities` were **not
  read as proofs**: I use their statements S1 and S3 as hypotheses.
* **J1 (S3, bootstrap).** On [0,7], with condition (1) of note 89 (R0 + 7 min(0,w0) - 2.04 c > D + 49(1+gamma)/(2 D^2), lambda = 2 gamma/D^3 <= .001), rho0 = 1, and all gaps at least d, the solution
  exists without collision and: |rho - 1| < 15 lambda, r < 2.04, |B| <= lambda r^2, where
  B = q.T. Used, not proved. Everything below holds on any interval where S3 holds.
* **J2 (S1, Kepler identities).** With rho = 2/r - |u|^2, y = q.u, s = q x u, X = 1 - rho r,
  Z = sqrt(rho) y: X^2 + Z^2 = 1 - rho |s|^2. And for dtau = dt/r: dr/dtau = y and
  d^2r/dtau^2 + r = 1 + f with f = (1 - rho) r + r B. Used, not re-derived here.
* **J3 (units).** rho0 = 1 (the initial inverse axis is one, note 89 section 1 and
  `r2-g6a-units-dictionary`). Used.
* **J4.** pi < 3.1416 is classical and quoted, not proved. 22/7 also works.
* **J5.** The calculus in sections 4 and 5 is by hand. Three program theorems are sorries
  for it. No float is used anywhere.

## Setting

Take the setting of note 89 sections 1, 2: units with the initial inner parameter and axis
one, so rho0 = 1; gamma, D with condition (1) of note 89 (see J1; the lemma assumes it, the bootstrap needs it), lambda = 2 gamma/D^3 <= .001; the state at time 0 is collision
free and every gap stays at least d > 0 on [0,7]. r(t) = |q(t)| is one of the gaps, so
r >= d > 0 on [0,7]. By J1, |rho - 1| < 15 lambda, r < 2.04, |B| <= lambda r^2 on [0,7].

Define the clock tau(t) = int_0^t ds / r(s). Since 1/r > 1/2.04 > 0 and r is continuous and
positive, tau is C^1, strictly increasing, and tau' = 1/r. So tau is a bijection of
[0,7] onto [0, T*], with T* = tau(7) and inverse t(tau), also C^1, with dt/dtau = r.
Write r(tau) for r(t(tau)). Put

    k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau,   e0 = sqrt(1 - |s0|^2).

## The statement

**Lemma.** In this setting, with f(tau) = f(t(tau)) on [0, T*]:

* (a) |f| <= 39.2 lambda on [0, T*] (that is, while t <= 7).
* (b) T* >= 2 pi. So tau reaches 2 pi at a time t* = t(2 pi) <= 2 pi (1 + 39.2 lambda) < 7.
  (6.53 for lambda = .001, pi < 3.1416.) The first exit of t from [0,7] does not come first.
* (c) For tau in [0, 2 pi]: r(tau) = k(tau) + int_0^tau f(z) sin(tau - z) dz, so
  |r - k| <= 156.8 lambda < 157 lambda.
* (d) |s0| <= 1, and there is tau_m in [0, 2 pi] with r(tau_m) <= 1 - e0 + 157 lambda.

Also shown on the way: k >= 1 - e0 >= 0, and the identity
int_0^T (r - k) dtau = int_0^T f(z)(1 - cos(T - z)) dz for every T in [0, T*].

## Is it circular? Where (b) and (c) must be ordered

Step (b) uses a bound on f, valid only while t <= 7, to show tau reaches 2 pi, while (c)
is a statement about tau up to 2 pi. Read naively, (c) needs tau <= 2 pi to be inside
t <= 7, and that is what (b) proves. The cure is the continuation below: work on
tau in [0, tau1] with tau1 = min(T*, 2 pi), where t <= 7 holds by the definition of T*,
prove the bounds there, and then show T* >= 2 pi by contradiction. Nothing is assumed
beyond tau1. (In the present setting J1 gives S3 on all of [0,7], so (a) holds on all of
[0, T*] at once. The ordering still matters if one wants the lemma to rely on S3 only on a
prefix: replace 7 by sup{t : S3 holds on [0,t]}. The argument is the same, and then the
contradiction "t(T*) = 7 yet t(T*) < 7" reads "t(T*) is the exit time of S3, yet less
than it". I do not need that variant and do not claim it.)

## 1. (a), the bound on f

Where t <= 7, i.e. on [0,T*]: |1 - rho| < 15 lambda, 0 < r < 2.04, |B| <= lambda r^2. So

    |f| <= |1 - rho| r + r |B| < 15 lambda (2.04) + lambda (2.04)^3
        = (30.6 + 8.489664) lambda = 39.089664 lambda < 39.2 lambda.

Program: `forcing_bound_is_below_39_2_lambda` (for every real lambda >= 0, rho, r in (0, 2.04],
B with the hypotheses; checked, not a sorry). The same arithmetic is in
`r2-g6a-constants-rational-check`.

## 2. The amplitude and the minimum of k

With rho0 = 1, J2 at time 0 gives X0 = 1 - r0, Z0 = y0:

    (r0 - 1)^2 + y0^2 = 1 - |s0|^2.

The left side is >= 0, so |s0|^2 <= 1, so |s0| <= 1 and e0 = sqrt(1 - |s0|^2) in [0,1]
(program `amplitude_is_at_most_one`). Put a = r0 - 1, b = y0, so a^2 + b^2 = e0^2. Then
k(tau) = 1 + a cos tau + b sin tau. Two facts:

* **Lower bound.** For every tau, with c = cos tau, s = sin tau: Lagrange's identity gives
  (a c + b s)^2 + (a s - b c)^2 = (a^2 + b^2)(c^2 + s^2) = e0^2. So (a c + b s)^2 <= e0^2,
  and since e0 >= 0 this gives a c + b s >= -e0 (programs
  `cosine_sine_form_is_at_least_minus_amplitude` and
  `a_square_below_a_square_bounds_below`). So k >= 1 - e0 >= 0, as e0 <= 1.
* **The minimum is attained.** If e0 = 0, then a = b = 0, k = 1 = 1 - e0, any tau_m will do.
  If e0 > 0, take (c, s) = (-a/e0, -b/e0). Then c^2 + s^2 = 1 and a c + b s = -e0 (program
  `minimum_of_k_is_attained_at_the_opposite_phase`). A point of the unit circle is
  (cos tau_m, sin tau_m) for some tau_m in [0, 2 pi) (hand: polar angle, classical). At
  tau_m, k = 1 - e0.

So there is tau_m in [0, 2 pi] with k(tau_m) = 1 - e0 = min k. No condition d <= 1/2 and
no condition on e is used. This holds also at e0 = 0.

## 3. The continuation: (b) with (c) on the way

Let tau1 = min(T*, 2 pi) > 0. For tau in [0, tau1], t(tau) <= 7, so (a) holds.

**The ODE.** By J2, r satisfies r_tau = y and r_tauu + r = 1 + f. Here y(t) =
q.u is C^1 in t (the motion is collision free, so q, u are C^1), and t(tau) is C^1, so r_tau
is C^1 in tau and r is C^2 in tau, with f continuous. The function k solves k_tauu + k = 1,
k(0) = r0, k_tau(0) = y0. Put delta = r - k. Then

    delta_tauu + delta = f,    delta(0) = 0,   delta_tau(0) = 0   on [0, tau1].

**Duhamel (section 4)** gives delta(tau) = int_0^tau f(z) sin(tau - z) dz on [0, tau1].
That is (c) on [0, tau1].

**The time.** t(tau) = int_0^tau r dtau' (as dt/dtau = r and t(0) = 0). So for
tau in [0, tau1]:

    t(tau) = int_0^tau k + int_0^tau delta.

* int_0^tau k <= int_0^{2 pi} k = 2 pi, because k >= 0 and tau <= 2 pi (the integral of a
  non-negative function grows with the range), and int_0^{2 pi} (1 + a cos + b sin) = 2 pi
  (the antiderivative tau + a sin tau - b cos tau is 2 pi-periodic apart from tau).
* int_0^tau delta = int_0^tau f(z)(1 - cos(tau - z)) dz (section 5), and 1 - cos >= 0, so
  |int_0^tau delta| <= 39.2 lambda int_0^tau (1 - cos u) du = 39.2 lambda (tau - sin tau)
  <= 39.2 lambda * 2 pi. The last step: 1 - cos >= 0 so the integral over [0, tau] with
  tau <= 2 pi is at most the integral over [0, 2 pi], which is 2 pi.

Hence for all tau in [0, tau1]:

    t(tau) <= 2 pi (1 + 39.2 lambda) <= 2 pi (1.0392) < 3.1416 * 2.0784 < 6.53 < 7.

(Program `one_turn_time_is_below_seven`: for all real pi in (0, 3.1416), lambda in [0, 1/1000].)

**The conclusion.** Suppose T* < 2 pi. Then tau1 = T* and t(T*) = 7 by definition of T*, but
the display gives t(T*) < 7. Contradiction (program `clock_cannot_stop_short_of_a_turn`).
So T* >= 2 pi, tau1 = 2 pi, t* = t(2 pi) <= 2 pi (1 + 39.2 lambda) < 7, which is (b). And
(c) holds on all of [0, 2 pi].

The case T* = 2 pi is also excluded: it would give t(2 pi) = t(T*) = 7, against t(2 pi) < 7. So in fact T* > 2 pi.

## 4. Duhamel (c), with the constant

Claim: if delta is C^2 on [0, tau1] with delta'' + delta = f, f continuous, delta(0) =
delta'(0) = 0, then delta(tau) = int_0^tau f(z) sin(tau - z) dz.

Hand proof. Let g(tau) = int_0^tau f(z) sin(tau - z) dz. By Leibniz, g' = f(tau) sin 0 +
int_0^tau f(z) cos(tau - z) dz = int_0^tau f(z) cos(tau - z) dz, and g'' = f(tau) cos 0 -
int_0^tau f(z) sin(tau - z) dz = f - g. So g'' + g = f, g(0) = 0, g'(0) = 0. Then w = delta
- g solves w'' + w = 0 with w(0) = w'(0) = 0, so w = 0 by uniqueness for a linear
constant-coefficient ODE (or: (w')^2 + w^2 has derivative 0 and equals 0 at 0). **Hand.**
(Program: sorry `sorry_duhamel`.)

Bound: |delta(tau)| <= 39.2 lambda int_0^tau |sin(tau - z)| dz = 39.2 lambda int_0^tau
|sin u| du. The integrand is non-negative, so this is at most int_0^{2 pi} |sin u| du = 4,
for tau <= 2 pi (hand: 2 int_0^pi sin = 4). So |delta| <= 156.8 lambda < 157 lambda
(program `error_bound_is_below_157_lambda`; note 89's 157/4 > 39.2 is the same statement).
(Program: the calculus 4 is in `sorry_integrals_over_a_turn`.)

## 5. The integrated-twice identity

Claim: for T in [0, tau1], int_0^T delta(tau) dtau = int_0^T f(z)(1 - cos(T - z)) dz.

Hand proof. By section 4, int_0^T delta = int_0^T (int_0^tau f(z) sin(tau - z) dz) dtau. The
integrand f(z) sin(tau - z) is continuous on the triangle 0 <= z <= tau <= T, so Fubini
swaps the order: = int_0^T f(z) (int_z^T sin(tau - z) dtau) dz, and int_z^T sin(tau - z)
dtau = 1 - cos(T - z). **Hand.** (Program: sorry `sorry_integrated_twice`.) The kernel is
>= 0 on [0, T], so the sign of f is not needed, only |f| <= 39.2 lambda.

## 6. (d), the minimum

By section 2 there is tau_m in [0, 2 pi] with k(tau_m) = 1 - e0. By (c), r(tau_m) - k(tau_m)
<= 156.8 lambda <= 157 lambda. So r(tau_m) <= 1 - e0 + 157 lambda (program
`minimum_value_gives_the_hit_test_bound`). Also tau_m corresponds to a time
t(tau_m) <= t* < 7, so r(tau_m) is a gap of the safe prefix and r(tau_m) >= d. This gives
d <= 1 - e0 + 157 lambda, i.e. note 89's (3) in contrapositive form. (That last step is the
consumer's, `r2-g6a-hit-test-contrapositive`.)

## What is checked, what is by hand, what is open

* **Checked by program** (no sorry, quantified over reals): the constant 39.089664 < 39.2 in the
  form of a bound on f; 4 * 39.2 <= 157; 2 pi (1 + 39.2 lambda) < 7; e0 <= 1; the Lagrange step
  and the minimum of the cosine-sine form; the final combination.
* **By hand, program sorries:** Duhamel, the integrated-twice identity, the integrals of |sin|,
  1 - cos and k over [0, 2 pi].
* **Used, not proved here:** J1 (S3 bootstrap, the sibling leaf), J2 (S1, Kepler identities,
  the sibling leaf checked polynomially there), J3 (rho0 = 1), J4 (pi < 3.1416).

## Remarks and corrections to the task text

* The task says "(a) |f| <= 39.2 lambda on the interval where t <= 7". That is shown in section 1.
* "k >= 0 used for the time bound": yes, shown (e0 <= 1), and it needs rho0 = 1. With rho0 != 1 the constants are not those here; I did not redo that case.
* The note says "On [0, 2 pi] it has magnitude at most 157 lambda". Here it is 156.8 lambda,
  which is below 157 lambda, as the task says.
* The strictness "t* < 7": here t* <= 6.53. The proof gives T* > 2 pi.
* Nothing false was found. The only ill-posedness is the need to state S3 on [0,7], which the
  hypothesis "all gaps >= d on [0,7]" with note 89's section 2 provides.

## Reproduce

`uv run chemlean three_bodies/leaves/r2-g6a-clock-lemma.chem.py` (12 theorems, 3 on sorry,
9 on assumptions) and `uv run chemlean --sorries` on the same file lists the three calculus
steps. Not run: the full suite, ruff.
