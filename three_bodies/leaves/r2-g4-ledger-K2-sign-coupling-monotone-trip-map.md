# r2-g4-ledger-K2-sign-coupling-monotone-trip-map

Node M1 of `LEAF_B.md`, kind new-math. Serves g4-ledger.

**Status: reduced, and the statement as given is corrected.** The conclusion "u_n >= u* for
every trip, with u* independent of n" is **not** what a sign-coupling argument can give. I prove
a smaller true statement (section 3) and show the margin u* is out of reach of every bound of
the form |d_n| <= K u_n^q, however well the signs are coupled (section 4). What would give u*
is named exactly (section 6). Nothing here is checked against a real orbit.

Program: `r2-g4-ledger-K2-sign-coupling-monotone-trip-map.chem.py` (9 theorems, 4 rest on
named sorries; `uv run chemlean --sorries` lists them).

## 0. Joins made by reading, and sources

Joins that no program checks:

- **J-T (read, ill-posed).** The task speaks of "the averaged trip map T0 on the admitted set".
  The repo has no object with that name for the trip map. `T0` appears only as the tide term
  in `r2-g1-drift-averaging-remainder-h3.md` and as `T0_k` in section 7 of
  `m1o-quadrupole-secular-classification.md`. I read the phrase as: the map on turn states
  obtained by running the secular (orbit averaged) flow of that leaf over one excursion. Under
  that reading a, h = sqrt(Theta) and Phi are exactly conserved (statement (A) there, itself
  conditional on its joins J1 to J7).
- **J-C (read).** The per-trip bound |d_n| <= C R_n^-3 and the constant C are taken from
  note 108 and from `m1o-no-summable-shortcut.md` section 1. I did not recheck them.
- **J-K (hand, new, section 2).** The turn radius is tied to the margin by R_n >= k1 / u_n.
  This is a Kepler fact with a tide correction. It is the one new join that the argument
  rests on. It is not shown for the full problem.
- **J-S (hand).** Section 3 and 4 treat the margin as a real sequence only. How u_n is read
  off the orbit is J-K. The admitted set enters only through u_0 > 0 and R_n >= S1.
- All proofs below are by hand. The program checks exact finite instances of each inequality.
  The universal-n steps are named sorries, with the one-line proof given here.

Sources:

| Source | Status |
| --- | --- |
| `m1o-no-summable-shortcut.md` sections 3 to 5 | read |
| `m1o-quadrupole-secular-classification.md` sections 1 to 2 (statement (A)) | read |
| LEAF_B.md section H | read. Polar band is owned elsewhere. Not used. |
| Herman 1998 and KAM theory for twist maps; Birkhoff on invariant circles | quoted by the repo, **not read**. Nothing rests on them. Section 5 proves the one topological fact it needs. |
| Sitnikov, Alekseev oscillating motions (via leaves `o3`, `o6`, note 143) | quoted, **not read**. Used only to say "arbitrarily large returns are an allowed fate", marked as a quoted fact. |

No float is used as proof. The program rounds iterates down to a dyadic grid, which gives a
rigorous lower bound (section 3).

## 1. What is wrong with the statement

1. **Option (a) is a tautology.** Let z_n be the orbit and u(z) the margin. Put
   Q*(z) = sup over n >= 0 of ( -u(T^n z) ). Then Q*(z_{n+1}) <= Q*(z_n) always, and
   {Q* <= -u*} = {u(T^n z) >= u* for all n}. So "a Lyapunov function Q with Q monotone and
   {Q <= q0} inside {u >= u*}" is equivalent to the conclusion. It has content only when Q is
   given by a formula that does not run the orbit. Section 6 says what formula would do.
2. **Option (b) is the same, for a non-autonomous map.** The trip maps T_n change with n
   (they depend on R_n). A "circle" must move as G_{n+1} = T_n(G_n). Defining G_n that way
   is free, so the content is again the uniform bound on G_n.
3. **The class A of m1o treats R_n and u_n as independent. They are not** (J-K). That class
   contains u_n -> -infinity only because it lets the turn radius stay finite while the margin
   goes negative. A turn is an apocentre of a bound outer orbit. With u_n <= 0 there is no
   apocentre. So u_n -> -infinity is not a counterexample to anything physical. This is a
   correction of the framing in `m1o-no-summable-shortcut` section 5, not of its theorem. The
   theorem there is true for the abstract class and is not used here.
4. **The conclusion with u* independent of n fails for the abstract coupled class** (section 4),
   and it fails in a way that no sign coupling of the usual kind repairs. Real orbits with
   u_n -> 0 are the unbounded-returns fate O of `LEAF_B.md`. If the admitted set contains
   a start of fate O, the conclusion is false for it. (Quoted, not read: Sitnikov type
   examples. Leaf `o6` and note 143 build such starts under hypotheses.) So the admitted
   set must be the set of starts of fate B, which is M1's own goal. Used as an assumption
   the conclusion is circular.

## 2. The coupled class

Units: G m mu = 1 for the outer Kepler problem, so that an outer orbit of energy -u has
semi-major axis 1/(2u). Let u_n > 0 be the margin at turn n (inner pair energy minus total
energy). Let R_n >= S1 be the turn radius.

**J-K.** R_n >= k1 / u_n for a constant k1 > 0.

Reason (hand). Without the tide the outer motion is Kepler with energy -u_n. The apocentre
is at least the semi-major axis 1/(2u_n), so k1 = 1/2. The tide changes the outer energy at
the turn by at most c a^2 / R_n^3. This is below u_n / 2 once S1 is large, because
R_n >= k1 / u_n gives R_n^-3 <= u_n^3 / k1^3. That is a bootstrap, and it is part of the join.

With (1) |d_n| <= C R_n^-3 this gives, while u_n > 0,

    |d_n| <= K u_n^3,   K = C / k1^3.                                         (2)

Also |d_n| <= D := C S1^-3 always.

**Class B(K, D).** Real sequences with u_0 > 0, u_{n+1} = u_n + d_n, (2) while u_n > 0, and
|d_n| <= D. Signs are free. Assume D <= K u_1^3 with u_1 := 1 / (2 sqrt K) (that is S1 large).

## 3. Theorem P: positivity and a rate, for every sign pattern

**Theorem P.** Every member of B(K, D) has u_n > 0 for all n, and

    u_n  >=  ( m_0^-2 + 4 K n )^(-1/2),     m_0 = min(u_0, u_1).

*Proof.* Put g(u) = u - K u^3. On [0, u_1], g'(u) = 1 - 3 K u^2 >= 1/4 > 0, so g is increasing
and g(u) <= u_1.

Step 1. Put m_n = min(u_n, u_1). Claim m_{n+1} >= g(m_n) if u_n > 0.
- If u_n < u_1: u_{n+1} >= u_n - K u_n^3 = g(u_n) by (2), and g(u_n) < u_1. So
  m_{n+1} = min(u_{n+1}, u_1) >= g(u_n) = g(m_n).
- If u_n >= u_1: u_{n+1} >= u_n - D >= u_1 - K u_1^3 = g(u_1) = g(m_n), using D <= K u_1^3.
  And g(u_1) <= u_1. So the claim holds.

Step 2. By induction m_n >= phi_n := g^n(m_0) (g is increasing, so g(m_n) >= g(phi_n)).
Also phi_n > 0 for all n: phi_n in (0, u_1] gives g(phi_n) = phi_n (1 - K phi_n^2) >= (3/4) phi_n > 0.
So u_n >= m_n >= phi_n > 0 (and u_n > 0 is what lets (2) apply at the next step, so the
induction is on the pair "u_n >= phi_n > 0").

Step 3 (rate). Put x = K phi_n^2 <= 1/4. Then phi_{n+1}^-2 = phi_n^-2 (1 - x)^-2. For
0 <= x <= 1/4,

    (1-x)^2 (1 + 4x) - 1 = x (2 - 7x + 4x^2) >= 0,

since 2 - 7x + 4x^2 is decreasing there and equals 1/2 at x = 1/4. So (1-x)^-2 <= 1 + 4x and

    phi_{n+1}^-2 <= phi_n^-2 + 4 K.

Summing, phi_n^-2 <= m_0^-2 + 4Kn. []

Program: `cubic_drift_orbit_stays_above_the_rate_bound` checks n <= 3000 with the lower rounded
orbit at K = 1, m_0 = 1/4, exact fractions (rounding down is a rigorous lower bound because g
is increasing). `one_step_polynomial_inequality_on_a_grid` checks the polynomial step on a grid.
The universal x and universal n are the sorries `one_step_polynomial_inequality_for_all_x`
and `decay_to_zero_for_every_n`. Both proofs are the lines above.

**What Theorem P says about M1.** No finite-trip escape can come from per-trip error control
once J-K is used. The margin cannot cross zero. The turn radius grows at most like
R_n <= (1/u_n) k2 <= k2 (m_0^-2 + 4Kn)^(1/2). This is the corrected form of the lemma
(section 7).

## 4. Theorem Q: no uniform margin from any such bound

**Theorem Q (sharpness).** For u_0 <= u_1 the sequence u_{n+1} = g(u_n) is in B(K, D) (take
d_n = -K u_n^3 and R_n = k1 / u_n, so (1) holds with c = C and p = 3). It satisfies

    u_n  <=  ( u_0^-2 + 2 K n )^(-1/2)  ->  0,    u_n > 0 for all n.

*Proof.* (1-x)^-2 >= 1 + 2x for 0 <= x < 1 (convexity). So phi_{n+1}^-2 >= phi_n^-2 + 2K. []

Program: `the_extremal_orbit_lies_in_the_error_class` and
`extremal_orbit_decays_to_zero_with_the_upper_rate` (exact, first 8 iterates; the universal
n is again `decay_to_zero_for_every_n`).

So for this orbit R_n -> infinity like sqrt(n), which is the unbounded-returns fate, while

    sum R_n^-3  <  infinity     (R_n^3 ~ n^(3/2)).

The sum is finite. The dichotomy of m1o (u_0 > C sum R_n^-3 gives u_n > 0) fails here,
because the sum depends on the orbit and equals u_0 / K exactly along the extremal one. It is
a critical case, not a counterexample to that dichotomy.

**Consequence.** No uniform u* follows from (1), (2) and trip-uniform constants, even with
all signs free replaced by "monotone decreasing". A monotone drift d_n <= 0 is the extremal
case. Coupling the *signs* is not what is missing. What is missing is that the *size* of the
drift vanishes at the margin where it matters.

**Higher exponents.** If the true bound is |d_n| <= K2 u_n^q with q > 3 (see section 5), the
same argument gives u_n > 0 and u_n >= (m_0^(1-q) + c_q n)^(-1/(q-1)), with u_n -> 0 possible.
(Hand: the step is (1-x)^(1-q) - 1 <= (q-1)(4/3)^q x for x <= 1/4; for q > 3 the monotone
range of g shrinks, u_1 changes.) I did not write this out for q > 3. So the exponent only
changes the rate, never the conclusion.

## 5. Where sign coupling does help, and what it does not

**5.1 At T0 the lemma holds trivially.** On the secular reading (J-T), the pair semi-major
axis a is exactly conserved (statement (A) of `m1o-quadrupole-secular-classification`:
a' = 0, Theta, Phi constant). Then d_n^(T0) = 0 and Q = -a is a Lyapunov function with
equality. The conclusion u_n = u_0 holds for T0. This says nothing about the true map: the
true d_n is the remainder r_n = d_n - d_n^(T0), with |r_n| <= C R_n^-3. These r_n are
exactly the free-sign errors of m1o.

**5.2 Coboundary criterion (proved, abstract).** Suppose there is a function w on turn
states with |w| <= Omega, such that

    d_n = w(z_{n+1}) - w(z_n) + rho_n,        |rho_n| <= K2 u_n^q.                (3)

Put v_n = u_n - w(z_n). Then v_{n+1} - v_n = rho_n and |rho_n| <= K2 (v_n + Omega)^q. So v is
in a class of the same shape as B with exponent q. By section 3 (with the shift by Omega),
u_n >= v_n - Omega is bounded below by a positive sequence only when q-class holds. The
proof is the proof of Theorem P with u replaced by v + Omega. The coboundary part of the drift
cancels exactly, and signs of d_n are coupled through w: that is the content of (a) in a
non-tautological form. The gain is the exponent: q instead of 3.

**5.3 Is (3) true for the real map? Partly, by hand, open for the compact part.** Standard
first order averaging writes the osculating pair energy as E_avg + w1(state) with |w1| of
the order of the tide, a^2 / R^3. Then the first order part of d_n is a coboundary with
|w| <= C' R_n^-3 <= C'' u_n^3 (so Omega is small at small u). The second order remainder is
of order R^-6, which is q = 6. This holds along the **exterior** excursion where the
inner Kepler period is much shorter than the outer time. It does not cover the compact
segment between trips (S2, next-launch admission, leaf L), where the pair is not
separated from the third body. That is a three-body scattering, and it is the place the
per-trip drift is actually created. So (3) for the whole trip is open. Named sorry
`true_map_has_the_coboundary_form`.

**5.4 The circle option (b) (proved, topological).** Let T: Cyl -> Cyl be a homeomorphism of
the cylinder T^1 x R isotopic to the identity, so it fixes both ends. Let G be an essential
simple closed curve with T(G) = G, and U the component of Cyl minus G that contains the upper
end. Then T(U) = U. Reason: T maps components of the complement to components, and
preserves the ends. So every orbit that starts above G stays above G, and u_n >= min of u on
G. This is the whole of what (b) can give in two dimensions. It uses no KAM theory.

What it does not give:
- For T_n changing with n, G must move as G_{n+1} = T_n(G_n). Then u_n >= min_G_n u needs
  min over n of min u on G_n to be positive. That is the margin again.
- The turn-state space of the real problem is not a cylinder. After the node is removed
  and a, h, Phi are fixed, one angle pair is left, but the leaves change with the integrals,
  and the dimension of the full reduced map is above 2. A circle does not separate then.
  Confinement by invariant tori in higher dimension needs the Arnold diffusion question
  to be settled. (Quoted: KAM theory. Not read. Not claimed.)
- KAM tori give positive measure, not every start. The task asks for every start.

So (b) works only where the whole admitted set sits above a known invariant essential
circle. This is the polar-band surface of H4, not here.

## 6. What would give a uniform margin

The mathematics reduces to one of three statements. Each is strictly smaller than the lemma.
None is proved here.

- **(M-i) A zero drift at the margin.** The true drift satisfies |d_n| <= K2 u_n^q with
  q > 3 and, **in addition**, a second exactly conserved quantity J (not a bound) with
  u >= g(J) on its level sets and J(z_{n+1}) = J(z_n) for the true map. Such a J is a
  first integral of the full problem (energy, angular momentum) or an invariant of the
  trip map. The only exact first integrals of the three-body problem are E, the angular
  momentum, and the centre of mass. u is built from E and the osculating pair energy, and the
  pair energy is not a first integral.
- **(M-ii) Exact adiabatic invariance at all orders.** The pair energy is conserved by the
  true trip map up to a remainder that is summable **and** whose sum is less than u_0
  uniformly on the admitted set. The extremal orbit of Theorem Q shows the second half is
  needed. Summability alone gives the extremal orbit as a critical case, not a margin.
- **(M-iii) An a priori bound on R_n** (not on drifts), for example a diameter bound from
  `m0-confinement-bound` applied from outside. That is what the margin is equivalent to
  (R and M together are equivalent to bounded diameter, LEAF_B.md B section). So this is the
  original goal, and a sign-coupling lemma cannot replace it.

## 7. The corrected statement

> **Lemma K2' (proved under J-K, J-C).** Let u_n be the margins at the turns of an orbit with
> u_0 > 0 and R_n >= S1, with S1 large (D <= K u_1^3). Then for every sign pattern of the
> per-trip drifts, u_n > 0 for all n, and u_n >= (m_0^-2 + 4Kn)^(-1/2), so, if also R_n <= k2 / u_n (the upper half of J-K), R_n grows at most like sqrt n. No uniform u* > 0 follows, and none can
> follow from any bound of the form |d_n| <= K u_n^q. The sharp example is u_{n+1} = u_n - K u_n^3.
>
> **Reduction.** A uniform margin u* on a set of starts is equivalent to a diameter bound on
> those starts, and is implied by a coboundary form (3) only together with (M-i) or (M-ii).

**Falsifiers.** The stated lemma is false for any admitted set that contains a start of fate O
(quoted fact). It is ill-posed as a statement about "the" map T0, since the repo does not
define one (J-T). The m1o-no-summable-shortcut framing (u_n -> -infinity) is not physical
once J-K is used. Its theorem for the abstract class stands.

## 8. What is not shown

- J-K in the full problem (tide correction, large outer angular momentum, outer orbit not
  Kepler near the compact region).
- That the extremal orbit of Theorem Q is realised by a true orbit. This is not claimed.
  The lemma says the bounds cannot rule it out.
- The coboundary form (3) across the compact segment (`true_map_has_the_coboundary_form`).
- The higher exponent version of Theorem P for q > 3 (hand sketch only).
- The universal x and universal n steps, held as named sorries. Their one-line proofs are in
  sections 3 and 4.

Run: `uv run chemlean three_bodies/leaves/r2-g4-ledger-K2-sign-coupling-monotone-trip-map.chem.py`
prints "not finished (9 theorems; resting 4 on sorry)" and no errors. `--sorries` lists the four.
