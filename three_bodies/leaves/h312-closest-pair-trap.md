# h312. The closest-pair trap, with constants

Leaf of H31 in [LEAF_B.md](../../LEAF_B.md). It makes the first
step of [note 184](../notes/184-b-polar-band.md), section 1,
into an inequality chain with explicit constants.

**Status: conditional, partly mechanized.** The scalar
inequalities and the vector inequalities are checked by
totum in [the program](h312-closest-pair-trap.totum.py).
The vector part of J1 (the Jacobi split of the kinetic energy,
the angular-momentum bound, the centre offset) and J2 (the
three gap triangle inequalities) are mechanized. Since
2026-12-17 the program has no `sorry` of its own. J1a, the
identification of the Jacobi formulas with the physical energy
and spin, is h11's checked `jacobi_energy_and_spin_are_the_notes`.
J3, the persistence of the closest-pair label, is h11's
`nearest_pair_tie_is_an_interval_crossing`, the same claim. It
rests on the intermediate value theorem, a named textbook sorry
(J5 of the validated-tracking leaf). Run `--sorries` to list it. The prose below is exposition and does not count as a
machine proof. The lemma is exact (no asymptotics) and needs
no outside paper.

## Joins made by reading, and sources

* J1a. The physical energy and spin are the Jacobi forms
  E = T - U and L = s + rho h, with Y = al (x3-x1) +
  be (x3-x2) and |q| = r12 (section 1). Matching these
  formulas to the physical quantities is derived in section 2
  from the units of note 95. Since 2026-12-17 it is checked in
  leaf h11 for every masses, positions and velocities. Read: the
  names (lam = lambda, al = alpha, be = beta = 1 - al) and h11's
  readings (units, centre-of-mass frame, sizes).
* J1b. The vector bounds: the Jacobi split of the kinetic
  energy, |L| <= D(|u| + rho |V|) from the two cross products,
  and |Y| <= al r13 + be r23. Mechanized in the program by
  `jacobi_kinetic_split`, `angular_momentum_bound` and
  `centre_offset_bound`.
* J2. The three triangle inequalities for the gaps.
  Mechanized by `gap_triangle`, with the third side the vector
  sum of the other two.
* J3. Continuity of gaps in time makes the closest-pair label
  constant. The prose argument is section 5. totum has no
  continuity or intermediate-value rule, so the program calls
  h11's J3, the same claim, which rests on the intermediate
  value theorem (a named textbook sorry). Section 5 records it.
* Units and the definitions of E, L, rho, K, lambda are those of
  [note 95](../notes/95-b-forced-pair.md), section 1, which I read.
  I also read [note 99](../notes/99-b-polar-survival.md) (opening),
  [note 101](../notes/101-b-cubic-clearance.md) (sections 1 and 2),
  [note 183](../notes/183-b-polar-torque.md) (section 1) and
  [note 184](../notes/184-b-polar-band.md) in full.
* The energy and spin formulas were also compared with the
  total energy and angular momentum of a random triple, as a float
  run. It agreed to 15 digits. That is a guess, not a proof; the
  mass-ratio identification J1a is derived in section 2, and the
  vector bounds that follow it are mechanized in the program.
* No outside paper is used. Nothing here is only quoted.

## 1. Setting

Positive masses m1, m2, m3 (the inner masses may be equal or
unequal; this is never used). Write m = m1+m2, alpha = m1/m,
beta = m2/m, nu = alpha beta, gamma = m3/m, K = 1+gamma,
lambda = gamma/nu, rho = lambda/K. Units: length d, time
sqrt(d^3/(G m)), energy G m1 m2 / d, as in note 95. In the
barycentre frame let q = x2-x1, c = alpha x1 + beta x2,
Y = x3-c, u, V the velocities of q, Y. Put

    r = |q|,  R = |Y|,  s = q x u,  h = Y x V,
    r12 = r,  r13 = |Y+beta q|,  r23 = |Y-alpha q|,
    T = |u|^2/2 + rho |V|^2/2,
    U = 1/r12 + lambda alpha / r13 + lambda beta / r23,
    E = T - U,      L = s + rho h.

This E equals the E of note 95 (epsilon + rho B - Psi). Both
E and L are conserved.

**Safe prefix.** A time interval [0,t1] on which every gap
r12, r13, r23 is at least 1 (the weak floor, in these units).
Pair 12 is closest at time 0.

**Hypotheses (H).**

    |E + 1/2| <= e,    e = eta p^2 <= 1/4,    |L| = rho sqrt(K) / p,
    p < p0 = min( 1/(2 sqrt(eta)),  c2 / (8 (1+lambda)) ),
    c2 = rho sqrt(K) / sqrt( 2 (1+rho)(1+lambda) ).

Only E <= -1/4 is used; the lower bound on E is not needed.
The constants depend on the masses only through lambda,
rho, K.

## 2. Statement and proof

**Lemma.** Under (H), at every time of the safe prefix:

(i) Speeds. T <= 1+lambda, so
    |u| <= sqrt(2(1+lambda)),   |V| <= sqrt(2(1+lambda)/rho),
and every body has |v_i| <= |u|+|V|.

(ii) Diameter. The largest gap D satisfies D >= c2 / p.

(iii) No tie. Order the gaps g1 <= g2 <= g3 = D. Then
    1 <= g1 <= 4(1+lambda),    g2 >= D/2 >= c2/(2p) > g1.
So the closest pair is unique at each time, and pair 12 is the
closest pair throughout the safe prefix.

(iv) Bounds. With rbar = 4(1+lambda), ubar = sqrt(2(1+lambda)):
    1 <= r <= rbar,    |s| <= rbar ubar,
    | H - sqrt(K)/p | <= rbar ubar / rho,     H = |h|,
    R >= c2/p - rbar.
In particular H = sqrt(K)/p + O(1) with the explicit constant.

**Proof.**

*J1, the Jacobi form.* The kinetic energy is
sum m_i |v_i|^2 / 2. In Jacobi variables it equals
mu |u|^2/2 + M3 |V|^2/2 with mu = m1 m2/m and M3 = m3 m/(m+m3).
Divide by mu (the energy unit, with G m = 1). Then
M3/mu = m3/(nu (m+m3)) = gamma/(nu K) = rho. The potential
is -G sum m_i m_j / r_ij. Divided by mu and using G m = 1 it is
-(1/r12 + lambda alpha/r13 + lambda beta/r23). For example
G m1 m3 / mu = alpha gamma / nu = lambda alpha, using G m = 1
and mu = nu m. So E = T - U.
For the spin, sum m_i x_i x v_i = mu (q x u) + M3 (Y x V),
and dividing by mu gives L = s + rho h.
Geometry: the points x1, x2 and c = alpha x1 + beta x2 lie on one
segment, so |q| = r12 <= D and
|Y| = |alpha (x3-x1) + beta (x3-x2)| <= alpha r13 + beta r23 <= D.
The mass-ratio identities above are J1a, checked in leaf h11
since 2026-12-17. The vector inequalities they feed are
mechanized in the program:
`jacobi_kinetic_split` splits the kinetic energy,
`angular_momentum_bound` gives |q x u + rho Y x V| <=
D(|u| + rho |V|), and `centre_offset_bound` gives the bound on
|Y|.

*(i).* Every gap is at least 1, so each of 1/r12, 1/r13, 1/r23
is at most 1 and, as alpha+beta = 1,
U <= 1 + lambda alpha + lambda beta = 1+lambda. Then
T = E + U <= -1/2 + e + 1 + lambda <= 3/4 + lambda <= 1+lambda.
Since |u|^2 <= 2T and rho |V|^2 <= 2T the speed bounds follow.
The velocities of the bodies are v1 = -beta u - (gamma/K) V,
v2 = alpha u - (gamma/K) V, v3 = V/K; each has size at
most |u|+|V|.

*Smallest gap.* Let g1 be the smallest gap. Every term of U is
at most its numerator over g1, so U <= (1+lambda)/g1.
Also T >= 0 and E <= -1/4 give U = T - E >= 1/4. Hence
g1 <= 4(1+lambda). The floor gives g1 >= 1.

*(ii).* From |L| <= |q||u| + rho |Y||V| <= D (|u| + rho |V|) and
Cauchy-Schwarz, (|u| + rho|V|)^2 <= (1+rho)(|u|^2 + rho |V|^2)
<= 2 (1+rho) T <= 2 (1+rho)(1+lambda). So
|L|^2 <= 2 (1+rho)(1+lambda) D^2, that is
D >= |L| / sqrt(2(1+rho)(1+lambda)) = c2 / p.

*(iii).* Triangle inequality (J2): g3 <= g1 + g2 <= 2 g2. So
g2 >= D/2 >= c2/(2p). Since p < c2/(8(1+lambda)), we get
c2/(2p) > 4(1+lambda) >= g1. This is the tie argument: a tie of
the two smallest gaps would make the whole triangle have
diameter at most 2 g1 <= 8(1+lambda), which the spin forbids.
It does not need H to be large beyond (ii), and it does not use
the energy near -1/2 except through E <= -1/4.

*(iv).* r12 = g1 once 12 is closest (see section 5), so
1 <= r <= rbar. Then |s| <= r |u| <= rbar ubar. From
L = s + rho h, rho |H - sqrt(K)/p| <= |s|, since
|L| = rho sqrt(K)/p and ||rho h| - |L|| <= |s|. Finally
r13, r23 <= R + max(alpha,beta) r <= R + rbar, and D is one of
them because D >= c2/p > rbar >= r12. So
R >= D - rbar >= c2/p - rbar. QED.

## 3. The chain in one line

    E <= -1/4,  gaps >= 1   =>   T <= 1+lambda,   g1 <= 4(1+lambda)
    |L| = rho sqrt(K)/p     =>   D >= c2/p
    triangle                =>   g2 >= c2/(2p) > g1  for p < p0.

## 4. Checks of the note, and corrections

Against note 184, section 1, and the same step in
[note 95](../notes/95-b-forced-pair.md), section 2:

* The lemma needs the floor on the **whole** prefix, not only
  at launch. This is built into "safe prefix". The text
  "all gaps >= 1" in the hypothesis of note 184 should be read
  that way.
* Note 184, section 1, says only "Two closest pairs cannot tie
  for small p" and that the weak floor and energy bound the
  nearest gap. It gives no chain. (An earlier draft of this
  file quoted a sentence about "a tie at distance about 1"; that
  sentence is not in note 184 or any note, and is dropped.) The
  clean argument is the triangle inequality above: a tie of the
  two smallest gaps puts the whole triangle inside diameter
  2 g1, against D >= c2/p. It needs E <= -1/4 only.
* Two-sided closeness of E to -1/2 is not needed here. It is
  used later (the value of the action I and the tide size).
* Unequal inner masses are not needed. The lemma holds for all
  positive masses. The note's wording "for unequal inner
  masses" can be dropped for this step.
* The bound |h| = sqrt(K)/p + O(1) is correct, with the explicit
  O(1) constant above. In note 184 the constants are
  asserted without a chain. Here they are:

| quantity | bound |
| --- | --- |
| speeds | sqrt(2(1+lambda)), sqrt(2(1+lambda)/rho) |
| r | between 1 and 4(1+lambda) |
| s | at most 4(1+lambda) sqrt(2(1+lambda)) |
| H - sqrt(K)/p | at most 4(1+lambda) sqrt(2(1+lambda)) / rho |
| diameter D | at least rho sqrt(K) / (p sqrt(2(1+rho)(1+lambda))) |
| R | at least D - 4(1+lambda) |
| p0 | min( 1/(2 sqrt(eta)), c2/(8(1+lambda)) ) |

The constants are crude. For example T <= 1/2 + lambda + e holds,
and g1 <= (1+lambda)/(1/2-e) is sharper than the 4(1+lambda) used
for e <= 1/4.

## 5. J3. The closest pair is constant

Let S = { t in [0,t1] : r12(t) < r13(t) and r12(t) < r23(t) }.
Gaps are continuous in t (positions are continuous; the gaps are
at least 1, so no collision). Hence S is open in [0,t1].
Pair 12 is closest at time 0 by hypothesis, and g2 > g1 by (iii)
makes it strictly closest, so 0 is in S. S is also closed: if
t_n in S tends to t, then r12(t) <= r13(t) and r12(t) <= r23(t),
and an equality would make g1 = g2 at time t, against (iii).
An interval is connected, so S = [0,t1]. Pair 12 is closest at
every time and (iv) applies with r = r12 = g1.

This argument uses that the gaps are continuous and that the
prefix is connected, so S is both open and closed. totum
has no rule for continuity, connectedness, or the intermediate
value theorem. The feature `hits` proves only that a level
starting below zero reaches zero at a fixed positive rate
(`docs/specs/first-hits.md`); it cannot say that a continuous
nonzero level keeps its sign. So the program calls h11's
`nearest_pair_tie_is_an_interval_crossing`. That is this step
in the form "the nearest pair changes only through a tie of the
nearest gaps", shown from the intermediate value theorem for
D = min(r13, r23) - r12, which is continuous. The theorem itself
is J5 of the validated-tracking leaf, a named textbook sorry.

## 5b. A floor other than 1

The statement fixes the floor at 1, as in notes 95 and 184.
For a floor f > 0 (all gaps >= f on the prefix; note 95 also
uses f = 1/2) put W = (1+lambda)/f. Then U <= W, T <= W
(since E <= 0), and (i), (ii) hold with 1+lambda replaced by W,
so c2 = rho sqrt(K)/sqrt(2(1+rho)W). The bound g1 <= 4(1+lambda)
is unchanged (it uses only U <= (1+lambda)/g1 and U >= 1/4),
and f <= g1 is automatic. Replace 1+lambda by W in |u|, |V|
and c2 only; p0 is then min(1/(2 sqrt(eta)), c2/(8(1+lambda))).
The rest, with rbar = 4(1+lambda), ubar = sqrt(2W), is as
above. This is a hand remark and is not in the program.

## 6. What this does and does not give

It gives the first sentence of H31: all speeds bounded,
diameter at least c/p, no tie, r and s bounded, H of size
sqrt(K)/p. It does not give the compact band (that uses
R p^2 large and -rho B/p^2), nor any bound on R from above.
Those remain in note 184, sections 1 and 2.

## Checks

    uv run totum three_bodies/leaves/h312-closest-pair-trap.totum.py
    uv run totum --sorries three_bodies/leaves/h312-closest-pair-trap.totum.py
    uv run totum --proofs /tmp/h312-closest-pair-trap-ba63-proofs.json three_bodies/leaves/h312-closest-pair-trap.totum.py

The first reports no false claim: `not finished (20 theorems;
resting 1 on sorry, 17 on assumptions)`. The second lists one
step, the intermediate value theorem of the validated-tracking
leaf (since 2026-12-17; before, J1a and J3). `--proofs` writes 19
theorems about every case and checks them again:
`ok (19 theorems about every case, checked again)`. The
editable totum checkout is `ba63d6b4`. The exact outputs
are in the [retry note](h312-closest-pair-trap.ba63d6b4-retry.md).
