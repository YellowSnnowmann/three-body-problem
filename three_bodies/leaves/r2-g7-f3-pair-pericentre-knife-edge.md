# r2-g7-f3-pair-pericentre-knife-edge: the tie q_inf = d

Node F3 (clearance verdict at E = 0), kind impossibility. Status: **reduced**.
The statement as given is ill-posed in three places (Section 1). Parts (a) and
(b) are proved from three named hypotheses. Part (c) is replaced by a theorem
that is proved: no open (bracketing) certificate decides the tie, and which
side the tie falls on is not decided by q_inf. That the tie has rational points
is **not** shown, and so "undecidable" is **not** shown. It may be false.

## Joins made by reading, and sources

- J1. Kepler: q is the smaller root of 2 hn x^2 - 2 mu x + c^2 = 0, the roots
  sum to mu/hn, and e^2 = 1 - 2 hn c^2 / mu^2. Textbook (Danby). **Not read.**
  Same as join J1 of `f3-no-open-clearance-near-euler-cp.md` (read there).
- J2. Claim K, c^2/(2 mu) < q <= c^2/mu. Proved in
  `f3-no-open-clearance-near-euler-cp.md` (read, and checked in its program).
  The upper half is not used here.
- J3. The osculating pericentre rho(t) of the pair satisfies r(t) >= rho(t) at
  every time. Proved in `p3-strict-limit-clearance.md` step 1 (read).
- J4. The pair has limits (c_inf, hn_inf) with a rate (H_lim, Section 2).
  `p3-limit-binary-exists.md` (header and Section 1 read) proves it for the
  zero-speed escape only, and only conditionally. For E = 0 with positive speed
  I expect the same with a better rate, because the tide r/R^3 is integrable
  when R grows like v t. **Not proved here. A sorry.**
- J5. The real pair minimum on pass n is within delta_n -> 0 of the osculating
  pericentre (H_pass). Hand, no constants. **A sorry.**
- J6. Scaling symmetry of the three-body flow with G and masses fixed. Textbook,
  **not read**. The exponents are checked in the program.
- J7. An interval-enclosure certificate over finite time is valid on a whole
  neighbourhood of the start (Lipschitz dependence on data). Hand join, not
  checked. It is what "open certificate" means below.
- J8. The tail clearance for q_inf > d is `p3-strict-limit-clearance.md`
  (conditional on H_conv, H_R, H_prefix). Read. Nothing new is shown for it.
- No float run is used. No paper was read.

## 0. The setting

G = 1, positive masses, exact rational start x with total energy E = 0. The
escape branch is the positive-speed escape: the leaver k tends away with speed
v_inf > 0, and the pair (i, j) stays bound. At E = 0 the pair energy tends to
minus the outer kinetic energy, so

    hn_inf = lim (-pair energy per reduced mass) > 0  exactly when v_inf > 0.

(That is the sign relation only; it is not used below except to say that
hn_inf > 0 gives a finite Kepler period.) Write mu = G(m_i + m_j), and for the
limit pair

    c^2 = c_inf^2,   hn = hn_inf,   2 hn c^2 <= mu^2,
    q = q_inf = c^2 / (mu (1 + e)),   e^2 = 1 - 2 hn c^2 / mu^2.

If hn = 0 the limit is parabolic. That is the zero-speed branch, where q =
c^2/(2 mu) and the pair need not return. This file treats hn > 0.

Words. **NEAR(d)**: some gap is <= d at a finite time. **CLEAR(d)**: every gap is
> d for all t >= 0. They are opposite. **NOHIT** only says no gap is 0; it is
weaker than CLEAR(d). The task says NOHIT in (a). It means CLEAR(d).

## 1. What is wrong with the statement as given

**1a. NOHIT should read CLEAR(d).** NOHIT is implied by CLEAR(d) and not the
other way.

**1b. The "adjusted" condition is not c^2 > 2 mu d.** That is sufficient (Claim
K, Section 3a) but not the exact test. The exact test is Section 3a:
q > d if and only if Phi(d) > 0 and 2 hn d < mu, where
Phi(d) = c^2 + 2 hn d^2 - 2 mu d. On the side 2 hn d >= mu the clean sign test
on Phi alone fails (d may lie above the apocentre, with Phi(d) > 0 and q < d).

**1c. "NEAR(d) means <= d, so q_inf = d is NEAR" is a misreading.** NEAR(d)
needs an actual gap <= d at a finite time. The limit q_inf is a limit of the
osculating pericentres. A limit equal to d does not make any gap equal to or
below d. Whether the gap ever reaches d depends on the *approach*: if the pass
minima m_n are > d for every n and tend to d from above, the orbit is CLEAR(d)
and q_inf = d. If some m_n <= d, it is NEAR(d), and q_inf = d is consistent with
it. So at q_inf = d the verdict is not a function of q_inf. Section 4.

**1d. "c_inf and h_inf not computable to arbitrary equality" blurs two things.**
Under H_lim and H_pass with computable constants, c_inf and hn_inf are
*computable reals*: any precision is available. What fails is the *test of
equality* of a computable real with a rational, which is only co-semi-decidable.
Nothing in this file shows that c_inf or hn_inf is not computable.

**1e. "Rational start family where c_inf, h_inf are not computable" is not
exhibited and is not claimed.** The statement is replaced by Theorem T below.

## 2. Hypotheses (named, not shown)

- **H_lim.** There are T0, K with |c(t) - c_inf| + |hn(t) - hn_inf| <= K/t for
  t >= T0 on the positive-speed escape, K computable from a certified
  enclosure. (Sorry `the_osculating_pair_has_limits_with_a_rate`.)
- **H_pass.** hn_inf > 0, so passes recur, and the minimum of the actual gap r_ij
  on the n-th pass is within delta_n -> 0 of the osculating pericentre rho_n at
  that pass. (Sorry `a_passage_minimum_is_within_a_tidal_error...`.)
- **H_tail.** The tail clearance for q_inf > d of
  `p3-strict-limit-clearance.md`. (Sorry `the_tail_is_clear_when...`.)

## 3. Parts (a) and (b)

### 3a. The exact test for the osculating pair (proved, checked)

Let q <= q2 be the roots of f(x) = 2 hn x^2 - 2 mu x + c^2 (pericentre and
apocentre). Vieta: hn (q + q2) = mu and 2 hn q q2 = c^2. Then

    Phi(d) := f(d) = c^2 + 2 hn d^2 - 2 mu d = 2 hn (d - q)(d - q2).      (F)

Checked: `the_clearance_polynomial_factors_through_the_two_apsides`.

**Lemma 1.** For hn > 0: d < q if and only if Phi(d) > 0 and 2 hn d < mu.

*Proof.* (=>) d < q <= q2, so both factors in (F) are negative and Phi(d) > 0.
Also 2 hn d < 2 hn q <= hn (q + q2) = mu. (<=) 2 hn d < mu = hn (q + q2) <= 2 hn
q2 gives d < q2. Then (d - q2) < 0 and Phi(d) > 0 give (d - q) < 0. QED
(both directions are programs: `a_gap_below_the_pericentre_gives_...` and
`a_positive_polynomial_and_a_small_two_hn_d_give_...`).

**Corollary 2 (Claim K, shown by the program).** If c^2 >= 2 mu d then q > d.
From c^2 = 2 mu q - 2 hn q^2 and hn q^2 > 0: c^2 < 2 mu q, so 2 mu d <= c^2 < 2 mu
q. Program: `a_spin_squared_of_at_least_two_mu_d_clears_the_gap`.

Also: q = d if and only if Phi(d) = 0 and 2 hn d <= mu. The program checks
Phi(q) = 0. The tie set in the (c^2, hn) plane is therefore the **straight
segment**

    Sigma_d :  c^2 = 2 mu d - 2 hn d^2,    0 <= hn <= mu / (2 d).      (T)

On it, mu^2 - 2 hn c^2 = (mu - 2 hn d)^2, so e = 1 - 2 hn d / mu, and
c^2 = d (2 mu - 2 hn d) = d mu (1 + e), so q = d. Checked
(`on_the_knife_edge_line_...`). One end, hn = 0, c^2 = 2 mu d, is parabolic. The
other end, hn = mu/(2d), c^2 = mu d, is circular of radius d, and the segment is
**tangent** there to the curve e = 0, 2 hn c^2 = mu^2 (both have slope -2 d^2;
checked on a rational example). So the (c^2, hn) domain is cut by Sigma_d into
CLEAR_pair = {Phi > 0, 2 hn d < mu} and the rest.

### 3b. Part (a): CLEAR(d) certified when q_inf > d

**Claim (a).** Assume H_lim, H_pass, H_tail. Suppose the finite computation
returns rationals lo_hn <= hn_inf <= hi_hn and lo_c <= c_inf^2 with

    lo_c + 2 lo_hn d^2 - 2 mu d > 0    and    2 hi_hn d < mu,

or the simpler sufficient test lo_c >= 2 mu d (Corollary 2, which needs no hn
bound). Then q_inf > d, and there is T so that every pair gap exceeds d for
t >= T. With a clear prefix on [0, T] (p1-certified-prefix) the orbit is CLEAR(d).
The condition is **open**: it holds on a neighbourhood of x, since the
enclosures depend continuously on the data (J7).

*Why this bracket.* Phi is increasing in c^2 and in hn (d > 0). So Phi > 0 is
shown from the lower bounds on both. The second condition 2 hn d < mu is shown
from the upper bound on hn. Lemma 1 then gives q_inf > d.

What stays unproved is the tail and the prefix. The tail is H_tail, which is
conditional. The tail time depends on the margin Phi(d) > 0 and on K. So (a) is
**conditional on three sorries**, and the open condition is the open condition
above. It is not a statement of the open set of starts unless the enclosures
vary continuously, J7.

### 3c. Part (b): NEAR(d) certified when q_inf < d

**Claim (b).** Assume H_lim and H_pass, hn_inf > 0. If q_inf < d strictly, then
NEAR(d) happens in finite time, with strict inequality r < d at some t. The
finite search terminates.

*Proof.* q_n -> q_inf and delta_n -> 0, so for large n, m_n <= q_n + delta_n < d.
Here q_n is the osculating pericentre at pass n and q_n -> q_inf by H_lim
(continuity of the map (c^2, hn) -> q on 2 hn c^2 <= mu^2, from
q = c^2 / (mu (1 + e))). The pair has infinitely many passes because hn_inf > 0
gives a finite period. A validated integrator that follows x to such a pass
encloses r(t) < d strictly, which is a finite certificate (an open condition).
QED, given the two sorries.

Which q_inf < d are covered. All of them: q_inf < d includes both
Phi(d) < 0 and the case 2 hn d > mu with Phi(d) >= 0 (d above the apocentre).
Also c_inf = 0 gives q_inf = 0 < d, covered too (e = 1; the pair is
rectilinear in the limit).

A case outside (b): hn_inf = 0 and q_inf < d. The pair is parabolic in the
limit and may be past its pericentre. No pass need occur in the future. This is
the zero-speed branch and is not covered by (b).

## 4. Part (c): the tie

### 4a. Which side is NEAR and which is CLEAR

Let m(x) = inf over t >= 0 and over the three pairs of the gap r_ij(t) (on the
no-hit orbit). The tail infimum is lim inf m_n and, under H_lim and H_pass,
equals q_inf.

| m(x) vs d | verdict |
| --- | --- |
| m(x) < d | NEAR(d), with a strict dip, so some gap is below d |
| m(x) > d | CLEAR(d) |
| m(x) = d, attained at a finite time | NEAR(d), because NEAR means <= d |
| m(x) = d, not attained (a limit from above) | CLEAR(d) |

The two tie rows are different verdicts at the same real number. So the
statement "NEAR means <= d, so equality is NEAR" holds only when the minimum is
attained. On the tail alone, q_inf = d decides nothing.

### 4b. The scaling ray (proved from the scaling symmetry J6)

For rational s > 0 put x_s = (s^2 positions, velocities / s). If x(t) is the
orbit of x, then s^2 x(t / s^3) is the orbit of x_s (exponents checked: the
acceleration scales as s^-4 and so does the force; the energy as s^-2, so E = 0
is kept). Hence, exactly,

    m(x_s) = s^2 m(x),
    (c^2, hn, q) of x_s = (s^2 c^2, hn / s^2, s^2 q),

and the energy relation (K) is kept and Phi_{c2,hn}(d) for the scaled data equals
s^2 Phi_{c2,hn}(d / s^2) (checked: `scaling_sends_the_polynomial_at_d_...`). If x is rational, x_s is rational for every
rational s, and x_s -> x as s -> 1. So the ray {x_s} crosses the tie once, at
s^2 = d / m(x) if m(x) > 0, and the verdict changes from NEAR to CLEAR in the
direction of increasing s.

### 4c. Theorem T (proved, given J6 and J7)

**Theorem T.** Let x be a rational start with m(x) = d > 0 (tie). Then no open
certificate proves CLEAR(d) at x, and none proves NEAR(d) at x.

*Proof.* An open certificate of a verdict V at x is a proof that V holds for all
starts in some neighbourhood U of x (J7: this includes any finite-time interval
enclosure over a neighbourhood and strict inequalities). Suppose it proves
CLEAR(d). For s < 1 near 1, x_s is in U and m(x_s) = s^2 d < d, so x_s is NEAR(d).
Contradiction. Suppose it proves NEAR(d). For s > 1 near 1, x_s is in U and
m(x_s) = s^2 d > d, so x_s is CLEAR(d). Contradiction. QED.

Remarks.

1. Theorem T does not use the escape branch. It holds for the clearance verdict
   of **any** orbit at its tie. The knife-edge is a property of the verdict, not
   of Kepler pairs. The Kepler computation in Section 3 is what places the tie
   for the tail at the line (T).
2. The tie is two-sided with no differentiability or continuity of the limit map.
   The scaling ray does the work. (An argument from "the limit map is a
   submersion" would need J4 and more.)
3. A bracketing method with a **non-open** step can still decide: an exact
   argument at the tie (a symmetry, a homothetic solution, an algebraic
   identity). The sibling `f3-exact-homothetic-clearance` is of this type.
4. The certificate for the strict sides is open and finite: m(x) > d or m(x) < d.

### 4d. What the tie set is, and whether it has rational points

- **Trivial rational ties exist.** At t = 0 take any exact start whose smallest
  initial gap equals d and for which the exact homothetic Euler orbit is
  expanding (equal masses, bodies at -1, 0, 1 scaled so the gap is d; see J5 of
  `f3-no-open-clearance-near-euler-cp.md`, **not rechecked here**). There
  m(x) = d is attained at t = 0, and the verdict NEAR(d) is read exactly from the
  data. This is decidable by exact arithmetic on x. It is not the escape branch,
  and not the tail knife-edge. It shows only that m(x) = d can happen at rational
  data.
- **Tail ties at rational data: not shown, not refuted.** On the ray of a fixed
  rational x with 0 < m(x) < infinity, the tie is at s^2 = d / m(x). It is
  rational exactly when d / m(x) is the square of a rational. So rational tail ties
  exist if and only if some rational start x has m(x) = d / s^2 for a rational
  s. For generic orbits m(x) is a limit with no closed form. I do not know
  whether any non-trivial rational tie exists. The program lists this as the
  sorry `there_is_a_non_trivial_rational_tie_or_there_is_none`.

### 4e. The dichotomy that replaces "undecidable"

Let TIE be the set of rational starts on the escape branch with m(x) = d.
Assume m is a computable real on that branch (sorry
`the_minimum_gap_is_a_computable_real...`).

1. The set {x : m(x) != d} is **semi-decidable**: enumerate, with rational
   brackets, until a bracket for m(x) misses d. So both strict verdicts are found
   in finite time.
2. **If TIE is empty**, a dovetailed search (a) or (b) terminates for every
   rational start. No tie argument is needed, and T3 of the tree is not blocked by
   the knife-edge. This case is not excluded.
3. **If TIE is not empty**, a complete verifier needs an extra exact argument for
   a point of TIE (Theorem T says bracketing cannot). Whether the argument exists
   for each point of TIE is not decided here. That the *set* TIE is undecidable
   would need a reduction from a hard problem, which I do not have. I do not claim
   it. It is the corrected form of "(c) not decidable".

So the leaf says: the clearance verdict has a genuine knife-edge, and its
exact location is the line (T) at the level of the limit pair and m(x) = d at
the level of the orbit. A sorry in the clearance branch that pretends a verdict
exists at every rational start is **not** supported unless the empty-TIE case is
proved, or each tie is given an exact argument.

## 5. Corrected statement

Let the masses and G be fixed, d > 0 rational, x an exact start with E = 0 on the
positive-speed escape branch (hn_inf > 0), and assume H_lim, H_pass, H_tail.

- (a') If lo_c + 2 lo_hn d^2 - 2 mu d > 0 and 2 hi_hn d < mu (in particular if
  lo_c >= 2 mu d), then q_inf > d, and with a clear prefix the orbit is CLEAR(d).
  The condition is open.
- (b') If q_inf < d, then NEAR(d) occurs at a finite time with a strict dip.
- (c') The set of limit pairs with q_inf = d is the segment (T) in the
  (c^2, hn) plane. At q_inf = d the verdict is **not** determined by q_inf. In
  terms of m(x): NEAR if m < d, CLEAR if m > d, and at m = d it is NEAR if the
  minimum is attained and CLEAR if not. No open certificate decides m(x) = d
  (Theorem T, by the scaling ray). Whether a non-trivial rational tie exists is
  open. Undecidability of TIE is not shown.

## 6. What stays open

1. H_lim for v_inf > 0, with explicit constants (hand, expected).
2. H_pass with explicit delta_n.
3. H_tail, and the other two gaps (leaver far), from p3.
4. Existence of non-trivial rational ties. Equivalent: some rational start with
   m(x) = d / s^2, s rational.
5. If ties exist: an exact argument per tie, or a proof that the verdict of the
   program may output "open" there. If no tie exists: a proof (arithmetic of
   m(x)), which I cannot give.
6. The zero-speed branch (hn_inf = 0) is not covered. Passes may not recur.

## 7. Check of the program

`uv run chemlean three_bodies/leaves/r2-g7-f3-pair-pericentre-knife-edge.chem.py`
runs with no failed theorem. The prover shows the factoring (F), both directions
of Lemma 1, Corollary 2, the line (T) identities, the scaling identities.
`--sorries` lists six: H_lim, H_pass, H_tail, the scaling symmetry, the
computability of m, and the existence of a non-trivial rational tie.
