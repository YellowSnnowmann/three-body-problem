# P1 effective section: an explicit S0 for notes 15 and 16

Status: **proved-conditional.** An explicit, computable S0 is written down
for every masses and every compact start data. It is correct if the hand
steps of notes 15 and 16 (sections 1 to 4) hold, and if the hand joins
below hold. Nothing is claimed sharp. For the family of note 16 section 7
the formula gives S0 above 10^780 (after rescaling to K = 1, see section 4,
Size), against the 10^16 proved there. (An earlier draft said 10^1900; it
fed physical K = 6 numbers into the K = 1 formula and is withdrawn.)
Seven steps are named `sorry`s in the chem file.

## Joins made by reading (no program checks these)

* J1. Note 15 (sections "A distance threshold", "Spin loss", "A sharper
  return test") and note 16 sections 1 to 4 are taken as correct hand
  proofs, with the constants they state. Not re-derived here. Their
  vector steps and continuity arguments are not checked by any program.
* J2. Note 16 section 3 is used in this form: if the near pair stays in
  the domain D' below, then C = 64 J B^2 and sqrt(S) >= 20000 C give
  D(t) <= z(t)/1000. Here B must bound |omega'|, |dPhi/dtheta|, ||DPhi||
  and the Lipschitz constant of DPhi **on D'**. I use that reading.
* J3. Section 3 of this file (Gronwall bounds for the Kepler flow) is by
  hand. The norm bound for the third derivative of 1/r uses that a
  symmetric trilinear form has its norm on the diagonal (Banach 1938:
  **quoted from memory, not read**). Nothing else rests on it.
* J4. The steps in Part 2 about the whole orbit (spin floor from the hit
  floor d) follow note 16 section 6. Read, not re-derived.
* J5. Existence of a critical speed in [0, 3/sqrt(S)] (connectedness) is
  note 16 section 2. It is not needed for the definition of S0 below. It
  is needed for the use.
* J6. Units. Take K = G(m1+m2+m3) = 1 by choosing the time unit. Lengths
  stay physical. Then G m_k <= 1 for each mass, as note 16 uses. The
  formulas of note 15 are physical and are used with K = 1.

Sources and status:

| Source | Status |
| --- | --- |
| `notes/15-b-excursion.md` | read in full |
| `notes/16-b-radial-graph.md` | read in full |
| `b_shot_bounds.chem.py` | read |
| `notes/61-b-work-tail.md` | **not read** here (only named in the task). Nothing rests on it. |
| `notes/18` (Kepler mean) | **not read.** Nothing rests on it. |
| Banach, symmetric multilinear norms | quoted from memory, not read |

## 1. The statement as given, and the corrected one

The task asks for S0(masses, E, L, d) and constants W, a, H, B such
that notes 15 and 16 sections 1 to 4 hold for S >= S0 on every state with
inner Kepler energy <= -W/(2n), inner spin >= sigma, no hit on d. Four
defects.

1. **sigma and W are not independent of the start.** S0 must depend on
   sigma, and on the inner energy through W. A bound depending only on
   (masses, E, L, d) cannot be right for "every state": a state with
   inner energy near 0 has a huge period, and B is unbounded as the
   energy tends to 0. So the family is a compact set fixed by (W, sigma),
   and S0 is a function of (masses, W, sigma, L, |b| <= H).
2. **The total energy varies in the family.** Note 16 varies v, so E
   changes by up to f(9+|b|^2)/(2S). W must bound -E for the whole
   family, not only for the actual start. Section 2 below fixes this.
3. **B must hold on a neighbourhood** of the compact set (J2), not only
   on it. Otherwise the Lipschitz estimate of the flow fails between two
   shots at distance below the neighbourhood size.
4. **r <= a is not a hypothesis.** It follows from energy (a = 2A/W).

**Corrected statement (P1-ES).** Fix masses, G, a pair (i,j) with third
body k, K = 1. Let eps0 < 0 and sigma > 0, and let the crossing be
R = S, with inner state y0 of inner energy eps0 and inner spin
s0 >= sigma, and outer data with |b| <= H. Set W = -n eps0/2. Then
there is an explicit S0 (section 4) such that for all S >= S0 and all
v in [0, 3/sqrt(S)]: the total energy of the shot is <= -W; the pair
stays in D (below) while the ascent is unresolved; and the conclusions
(1) and the graph-uniqueness of note 16 sections 3 and 4 hold.

Whether "for the actual orbit, the inner spin is >= sigma(d)" is
separate. It is Part 2.

## 2. Constants

Pair (i,j), third k. kappa = G(m_i+m_j), n = m_i m_j/(m_i+m_j),
A = G m_i m_j, Bp = G m_k (m_i+m_j) (this is "B" of note 15, renamed to
free the letter B), f = Bp, J = max(1, f/n). With K = 1, f = Bp/K = Bp.

* **W** = -n eps0 / 2. Then n eps0 = -2W.
* **a** = 2A/W. **H** = (L + sqrt(n A^2/W))/f; use any rational H' >= H.
  The outer angular momentum is the same for all shots, because
  Y x V = e x b does not depend on v.
* **Energy of the family.** E(v) <= n eps0 + f(9/S + |b|^2/S^2)/2
  (the outer potential only lowers E). So E(v) <= -W for all v if
  S >= f(9 + H^2)/W. (cond E)
* **Spin floor on the ascent.** By note 15 the pair spin loses at most
  (28/3) Q on an unresolved ascent, with Q = n G m_k a^2 / S^(3/2) at K = 1.
  So s >= sigma/2 if S^(3/2) >= 56 n G m_k a^2 / (3 sigma). (cond Q)
* **Domain D.** y = (q,u), with inner energy eps <= -w0 and specific
  spin h = |q x u| >= h0, where w0 = W/(2n) = -eps0/4 and h0 = sigma/(2n).
  Along the unresolved ascent the true inner state stays in D (note 15 for
  the energy, cond Q for the spin).

## 3. An explicit B (Kepler flow on D')

Let phi_t be the flow of F(q,u) = (u, -kappa q/|q|^3), P(eps) =
2 pi kappa (-2 eps)^(-3/2) the period, Phi(theta, y) = phi_{theta P}(y)
for 0 <= theta <= 1, and omega = 1/P. Work on
D' = {eps <= -w0/2, h >= h0/2}. The true states are in D, a margin
inside D' (the margin needed is made explicit in 3.5).

**3.1 Elementary bounds on D'** (put w1 = w0/2, h1 = h0/2).

* eps >= -kappa^2/(2 h^2) >= -kappa^2/(2 h1^2). Because |u|^2 >= h^2/r^2,
  eps >= h^2/(2r^2) - kappa/r = (h/r - kappa/h)^2/2 - kappa^2/(2h^2).
  (Checked in the chem file.)
* Periapse r_per = p/(1+e) >= p/2 >= h1^2/(2 kappa) =: r1, since
  p = h^2/kappa and e < 1.
* |u|^2 = 2(eps + kappa/r) <= 2 kappa/r1, so |u| <= u1 = sqrt(2 kappa/r1).
* P <= P1 = 2 pi kappa (2 w1)^(-3/2).
* Fm = u1 + kappa/r1^2 bounds |F| and |grad eps|.

**3.2 First variation.** J' = DF J, with DF = [[0, I], [G, 0]] and
G = -kappa (I - 3 qhat qhat^T)/r^3, so ||G|| <= 2 kappa/r^3 and
||DF|| <= 1 + 2 kappa/r^3. Gronwall over one revolution, with
dt = r^2 dphi/h and 1/r = (1 + e cos phi)/p:

    integral of 2 kappa/r^3 dt = (2 kappa/h)(1/p)(2 pi) = 4 pi kappa^2/h^3.

So for 0 <= t <= P:

    ||D phi_t|| <= M1 := exp(P1 + 4 pi kappa^2 / h1^3).

(The integral of the constant 1 is at most P.) Float check at kappa = 4, h
in {1, 0.6}, eps in {-0.9, -1.5}: measured ||D phi_t|| is at most 8e4,
bound at least 1e89. Evidence only. The bound is very loose.

**3.3 Second variation.** U' = DF U + D^2F[J,J], U(0) = 0. D^2F acts only
on the u-slot, with the symmetric tensor D^3(kappa/r). For a unit
vector qhat and unit a, its diagonal value is kappa(15 c^3 - 9 c)/r^4
with c = a . qhat. Since 6 - (15 c^3 - 9 c) = (1-c)(15 c^2 + 15 c + 6)
> 0 on [-1,1] (the quadratic has negative discriminant), and the
form is odd in c, the diagonal values are at most 6. By J3 the norm is
at most 6 kappa / r^4. Put L2 = 6 kappa/r1^4. Variation of constants
and the same Gronwall exponent give

    ||U(t)|| <= M2 := L2 P1 M1^2.

**3.4 The constants.** With L1 = 1 + 2 kappa/r1^3, P' = 6 pi kappa
(2 w1)^(-5/2), P'' = 30 pi kappa (2 w1)^(-7/2), g1 = P' Fm,
g2 = P'' Fm^2 + P' L1:

* |omega'| <= 3/(2 pi h1) (as |omega'| = 3 sqrt(-2 eps)/(2 pi kappa) and
  sqrt(-2 eps) <= kappa/h1).
* |d Phi / d theta| = P |F| <= P1 Fm.
* ||D Phi|| <= M1 + g1 Fm, because D Phi = D phi_t + theta F grad P^T.
* Lip(D Phi) <= M2 + L1 M1 g1 + L1 (M1 + Fm g1) g1 + Fm g2.

**B** := max(1, 3/(2 pi h1), P1 Fm, M1 + g1 Fm, that Lip bound, and
2 sup|Phi|/rho), where sup|Phi| <= r_max + u1 with r_max = kappa/w1 and
rho is the neighbourhood size of 3.5. Then B >= M1 >= exp(4 pi kappa^2/h1^3).

**3.5 The neighbourhood.** Two states of D at distance < rho have the
segment between them in D' if rho <= r1/2 and rho * Gm <= min(w0/2, h0/2),
where Gm bounds the gradients of eps and h on the r1/2-ball around D, e.g.
Gm = 4 kappa/r1^2 + u1 + r_max + 1. Take rho = min(r1/2, (w0/2)/Gm,
(h0/2)/Gm). For |Delta y| >= rho use |Delta Phi| <= 2 sup|Phi|, which
is <= (2 sup|Phi|/rho) |Delta y|. Both cases are inside B.

## 4. The explicit S0

S0 is the largest of these nine numbers (all computable from the data):

1. 4a, a + 2 Bp/W, 8 H^2 / 3  (note 15, K = 1)
2. 100  (normalisation of note 16 section 7; gives m >= 1)
3. 1024 a, and (4096 H)^2  (so that 4H/sqrt(S) + a/S <= 1/512)
4. (20000 C)^2 with C = 64 J B^2  (J2)
5. f (9 + H^2)/W  (cond E)
6. (56 n G m_k a^2 / (3 sigma))^(2/3)  (cond Q)

For every S >= S0 all the conditions hold at once (a one-line check in the
chem file). Everything is a computable function of the masses, G, eps0,
sigma, L and H.

**Size.** Take the pair of note 15. Its physical data (K = 6) are
kappa = 4, n = 3/4, n eps0 = -3/2, so eps0 = -2, W = 3/4, spin
sigma = 3/2, h0 = sigma/(2n) = 1, h1 = 1/2. The formulas of this file
need K = 1 (J6), so rescale time by c^2 = 1/K = 1/6: lengths stay,
speeds scale by c = 1/sqrt(6), kappa and energies per unit mass by 1/6,
and specific spin by c. Then kappa' = 2/3 and h1' = 1/(2 sqrt(6)). (The
first draft used the physical numbers kappa = 4, h1 = 1/2 in the K = 1
formulas. That was inconsistent and gave exponent 512 pi.) The exponent is
4 pi kappa'^2/h1'^3 = (768/9) pi sqrt(6) > 656 (pi > 3.14, sqrt(6) > 2.449,
integer check in the chem file). So B >= M1 >= exp(656), C >= B^2, and
S0 >= (20000 C)^2 >= B^4 >= exp(2624) > 2^2624 > 10^780. This is a
lower bound for the formula, not for the true threshold (the true
exponent is about 657 and gives about 10^1140, but only the integer
bound is checked). Note 16 section 7 proves 10^16 for the near-circular
start. The generic formula is far above it because of the Gronwall factor
exp(4 pi kappa^2/h^3): near periapse the Kepler flow can stretch by that
much, and the formula does not use that the flow stretches only
polynomially in time. A smaller B needs that (open, see section 6). The
exponent bound and `2^2624 > 10^780` are checked in the chem file; the
rescaling is by reading. Note: "w0" in section 2 (energy margin W/(2n))
is a different quantity from the speed difference w0 of note 16 (1); the
clock step in the chem file uses the speed difference.

## 5. Why the conditions in section 4 give notes 15 and 16

This is the chain, with where each condition is used.

1. Items 1 and 5 give note 15's hypotheses and E <= -W for every shot.
   Start R = S, r <= a (automatic from energy). Then r < a, the pair is
   nearest, R'' is between -2/R^2 and -1/(2R^2), outer spin <= H.
2. Item 6 gives pair spin >= sigma/2, so h >= h0 on the ascent. With
   energy <= -w0, the inner state stays in D.
3. Items 2 and 3 give the direction and clock estimates of note 16 s2.
4. Item 4 closes the transport estimate: D <= C(3z + 8(z+D))/sqrt(S) and
   sqrt(S) >= 20000 C give D <= z/1000 (checked, chem file).
5. Section 4 of note 16 (cone) uses D <= z/1000 only through
   (6/256)(5z/4) + 2D <= z/16 (checked: 0.0293 + 0.002 < 0.0625).
6. The clock (1): if two shots stay unresolved to t >= S^(3/2)/3 then
   w0^3 t <= 288. The scalar step is checked in the chem file.

The proofs of steps 1, 4 (as transport), 5 are those of notes 15 and 16
(J1, J2). Steps 2, 3, 6 are scalar and checked.

## 6. What remains, as strictly smaller statements

* **(R1) Transport estimate with the B of 3.4.** Note 16 section 3 with
  every constant tracked: the sum of error terms B^2 |Delta eps| +
  B d |T1| + B |Delta T| <= C [..]. The hand proof there is correct in
  outline, but it uses "m >= 1" and G m_k <= 1 (J6), which I accept.
  Not re-derived here. Named `sorry`: `transport_estimate_with_B`.
* **(R2) The Kepler variation bounds** of section 3, including the
  tensor-norm step (J3). Named `sorry`: `kepler_flow_variation_bounds`.
* **(R3) Neighbourhood segment lemma** of 3.5 (gradients of eps and h).
  Named `sorry`: `neighbourhood_segment_in_D_prime`.
* **(R4) Spin and energy persistence** (note 15 spin loss, section 2
  conditions). Named `sorry`: `spin_and_energy_persist_on_ascent`.
* **(R5) The cone improvement** (note 16 s4) with D <= z/1000. Named
  `sorry`: `cone_improvement`.
* **(R6) Existence of the critical speed** (J5). Named `sorry`:
  `critical_shot_exists`.
* **(R7) Part 2, discharging "inner spin >= sigma" from the floor d.**
  See below. Named `sorry`: `spin_floor_from_hit_floor`.
* **(Open) A non-exponential B.** Is there a B polynomial in (kappa,
  1/h1, 1/w1)? Not shown. Not needed for the existence of S0.

### Part 2. The spin floor from d (the original orbit)

For the actual orbit with E < 0, NOHIT at floor d, and a crossing at
R = S, note 16 section 6 shows the inner spin is >= sigma when

* sigma = n sqrt(kappa d)/4 (so 4 sigma^2/n^2 <= kappa d/4),
* V = 2 sqrt(2 P_pot/(d m_min)) with P_pot = sum of G m_a m_b,
  as the bound on |r'| (energy and NOHIT),
* T = 5 a^2 V/kappa (> 4 a^2 V/kappa, which gives T kappa/(2a^2) > 2V),
* S >= 2 V T, and the threshold S/2 of note 15 holds: S >= 2*(item 1),
* tidal spin change over T at most sigma: 128 n G m_k a^2 T/S^3 <= sigma,
* tidal radial perturbation <= kappa/(4 a^2): 128 G m_k a/S^3 <= kappa/(4a^2).

The factor 128 is 2 * 4^3: the derivative of X/|X|^3 has norm 2/|X|^3
(note 16 section 3), and |X| >= S/2 - a >= S/4 when S >= 4a (J4). All
are explicit computable conditions. The argument is: if the spin were <= sigma at the
crossing, then r'' <= -kappa/(2a^2) for time T while |r'| <= V, which
is impossible. The inequality chain 4 sigma^2/(n^2 r) <= kappa d/(4 r) <=
kappa/4 uses r >= d. The sum -kappa/r^2 + kappa/(4r^2) + kappa/(4a^2) <=
-kappa/(2a^2) uses r <= a. Both inequalities are checked in the chem file.

So the answer to the task is: **S0 = max(S0 of section 4 with this
sigma, the Part 2 numbers).** It depends on the input only through
(masses, G, E, L, d), as the task wanted, once eps0 is taken from the
crossing. It is not a function of (masses, E, L, d) alone: it also needs
the inner energy eps0 at the crossing, because the compact family (and B)
depends on it. That dependence cannot be removed (defect 1).

## 7. What this does for P1

* A dovetailed search that wants to recognise "a valid section" can now
  test S >= S0 by a finite computation, given a candidate crossing state
  and eps0. S0 is computable, with an exponential constant.
* It does **not** show that a crossing at R >= S0 exists on a given
  orbit. It does not show the whole past is certified (that is the
  leaf `p1-certified-prefix`, soundness only).
* The constant is impractical (above 10^780 in K = 1 units for the toy family). A
  smaller B is the thing to improve.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/p1-effective-section.chem.py
uv run chemlean --sorries three_bodies/leaves/p1-effective-section.chem.py
```
