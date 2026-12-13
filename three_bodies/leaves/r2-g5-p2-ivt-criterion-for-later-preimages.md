# G5-P2. An intermediate value criterion for later preimages (round 2)

Serves g5-p2, the sorry GL of [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md):
is some later preimage P^-k(Sigma), k >= 1, non-empty?
Kind: textbook, with a new reduction. Status: **reduced.** The statement as posed
is false in one detail, a graze (section 1). The corrected criterion is proved,
conditional on H16 (sections 3 and 4). This round adds two things:

1. **Grazes are not a real obstruction.** A graze can only break the escape side.
   Counting k crossings instead of one absorbs any finite number of grazes
   (Proposition G_k, section 4).
2. **The missing idea: look just below Sigma.** Take a point x* on Sigma and lower
   its speed. The return state then comes close to the reversed set rho(Sigma)
   of parabolic arrivals, and its inner angle winds round without end. Then the
   sign of Delta*P near x* is set by one compact set Lambda of parabolic
   arrivals (Theorem N, section 6). GL reduces to one finite, open check on
   Lambda (NICE and SIGN, section 7). No search for a path is needed.

GL itself is not shown. The residue is the named sorry
`nice_passages_and_both_signs_on_the_arrival_set`.

## Joins by reading, and sources

- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md), sections 0 to 3
  and 8 (H16, Theorems A and B, Proposition E): **read.** All here is relative to
  H16. That is note 16, a hand proof that needs review. Theorem B also rests on
  J1 to J9 of that file. Used: 1/sqrt(S) <= v* < 3/sqrt(S), and Delta = 0 means the
  orbit stays in R > S with R -> infinity.
- [r2-g5-p2-return-both-signs-witness](r2-g5-p2-return-both-signs-witness.md): **read.**
  Its float scan (evidence only) found collision walls between samples on a speed path.
- [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md),
  sections 0 and 1: **read.** Off Sigma, TURN and FAST certificates exist and are open.
  So v* can be bracketed as tightly as wished. That needs J3 there (a validated integrator).
- [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md),
  section 1, item 1 (|T| <= C1 r / R^3): **read, statement only.**
- The first version of this file (round 1): **read.** Sections 1 and 3 here keep its
  findings, shortened. The rest is new.
- Textbook, **not looked up**: the intermediate value theorem, continuous dependence
  on data (Picard-Lindelof), nested compact connected sets. Held as named sorries.
- **Quoted from memory, not read, nothing rests on them**: the classical oscillatory-motion
  picture of Sitnikov, Alekseev and Moser. Also Guardia, Martin, Paradela and Seara 2022
  (arXiv 2207.14351), on W^u and W^s of parabolic infinity crossing in the planar problem.
  Also the remark that the first-order energy kick of one passage has zero mean over the
  inner phase (section 7, heuristic only).
- Hand joins, no program checks them:
  - (J1) the flow is continuous in (t, state) away from collisions (sorry);
  - (J2) **H16 in its exterior reading.** On R >= S, with the inner state in the family,
    -2/R^2 <= R'' <= -1/(2R^2), on ascent and on descent. **H_ret**: the reversed return
    state of a turning start is again in Fam. The p2 file assumes the first. H_ret is
    the slack issue H16(a+) of the open-searches leaf. One sorry stands for both;
  - (J3) Theorems A and B of the p2 file, used as stated;
  - (J4) Newton's equations are reversible: if x(t) solves them, so does rho x(-t),
    where rho flips every velocity;
  - (J5) the slow data move at rate at most C_tide / R^3 on the exterior. This comes
    from |T| <= C1 r / R^3 and r <= a. The constant C_tide is not computed (sorry);
  - (J6) the local structure lemma (section 3), by hand;
  - (J7) the topology in sections 4 to 6, by hand plus the textbook sorries.
- No float run is used.

## 1. The statement as posed, and what is wrong

As posed: D0 is the set of section states with Delta < 0 that have a next outward
crossing, all in the family. P is the first-return map. "P is continuous because
an outward crossing is transversal."

1. **A graze breaks continuity.** Say the orbit of x0 touches R = S from below at tg,
   with R' = 0 there, before its first outward crossing at T0. Nearby states on one
   side cross outward near tg. Their first return jumps from about T0 to about tg.
   The crossing that is found being transversal does not help.
2. **The jump needs no zero.** A crossing born at a graze is slow, v about
   sqrt(2 c eps) (program). So its Delta is below -1/(2 sqrt S), since v* >= 1/sqrt(S).
   On the other side Delta*P may be positive. So Delta*P can go from negative to
   positive with no zero. The lemma as posed is not true across such a wall.
3. **Openness.** D0 is open only relative to the family, unless Fam is open. This is a
   remark. The criterion does not need openness.

The corrected k = 1 statement (section 4, with k = 1 and m = 0) excludes grazes. That
was round 1. Section 4 shows more. Only grazes before an **escape** matter, and
they can be absorbed.

## 2. Setting

Units K = 1 as in the p2 file. Sec is the section {R = S, R' >= 0}, with v = R'.
Fam is the compact family of H16 in it, and Fam° its interior relative to Sec.
Sigma = {Delta = 0}, where Delta = v - v*(d; S). Write kappa = 1/(2 sqrt S), so that
v* >= 2 kappa on Fam (Theorem A).

For a start x with Delta(x) < 0, an **outward crossing** is a time t > 0 with R = S
and R' > 0. A **graze** is a time t > 0 with R = S and R' = 0.

**Consequence of J2.** At a state of Fam with R = S, R'' < 0. So a graze is a strict
local maximum of R, touching S from below. R = S is never touched from above, and
never at an inflection.

**Order of crossings.** List the outward crossings c_1(x), c_2(x), ... in time order.
Stop after the first one with Delta >= 0. After a crossing with Delta > 0 the orbit
escapes with R' bounded below. After one with Delta = 0 it stays in R > S (Theorem B).
So there are no later crossings in either case. Then P^j(x) = c_j(x), and
P^-j(Sigma) is the set of x with Delta(c_j(x)) = 0.

## 3. Local structure lemma (J6)

**Lemma S.** Let x have Delta(x) < 0. Fix T* > 0 such that the orbit of x is
collision-free on [0, T* + eta] and R(T* + eta) != S. Also assume each outward
crossing and each graze in (0, T* + eta] has its state in Fam°. Then for every
epsilon > 0 there is a neighbourhood U of x in Sec where, for y in U, the outward
crossings of y in (0, T* + eta] are exactly:

- (a) one within epsilon of each outward crossing of x. Its time and state are
  within epsilon of those of x, so its Delta is within epsilon of that of x (H16(e));
- (b) at most one near each graze of x. Its speed is below kappa, so its Delta is
  below -kappa;
- (c) no others.

*Proof.* Let f(t, y) = R(t, y) - S. It is C^1 in (t, y) away from collisions (J1).

*Start leg.* R''(0, x) < 0 (J2), so R'' < 0 on [0, delta] x U for some delta > 0 and
some U. Thus f(., y) is strictly concave on [0, delta] with f(0, y) = 0. If
f'(0, y) > 0, the only other zero in (0, delta] has f' < 0. Otherwise there is
none. So there is no outward crossing in (0, delta]. Program: the model
v t + c t^2/2 has its second zero at -2v/c with R' = -v.

*The rest.* The zeros of f(., x) on [delta, T* + eta] are isolated. A transversal
zero is isolated. A graze has R'' < 0, so it is a strict local maximum and is
isolated. So there are finitely many on a compact interval.

Around each transversal zero t_i, take a window where |R'(., x)| >= m > 0. For y
near x the same bound holds with m/2. So f(., y) has exactly one zero in the
window, in the same direction. That zero is within 2|f(t_i, y)|/m of t_i
(program: the linear model has its zero at T0 - a/r).

Around each graze t_g, take a window [t_g - h, t_g + h] where R'' <= -c < 0
and |R'(., x)| < kappa/2. For y near x, R'' < 0 and |R'(., y)| < kappa there. So
f(., y) is strictly concave in the window. It has at most two zeros and at most one
outward. That one has speed below kappa. Its state is near the graze state of x,
which is in Fam°, so Delta is defined there. Then Delta < kappa - 2 kappa = -kappa
(program).

Off the windows, |f(., x)| >= c0 > 0 on a compact set, and so |f(., y)| > 0 for
y near x. Collision-freedom and the Fam° conditions are open, so they hold on U.
Then P^j and the flow are continuous in the sense of (a), by J1. QED

## 4. Proposition G_k: grazes can be absorbed

Fix k >= 1. Let D_k be the set of x in Sec with Delta(x) < 0 such that:

- (i) the orbit has at least k outward crossings, or it escapes at one of its first k.
  Let t_k(x) be the time of c_min(k, n)(x), where n is the number of crossings;
- (ii) it is collision-free on [0, t_k(x)];
- (iii) every outward crossing and every graze in (0, t_k(x)] has its state in Fam°.

Define g_k(x) = max of Delta(c_j(x)) over j <= min(k, n). For x that escape at
c_j, let m(x) be the number of grazes before c_j.

**Proposition G_k.** Assume H16 (exterior reading) and J1.

- (1) D_k is open in Sec, and {g_k < 0} is open.
- (2) If g_k(x) > 0 and j(x) + m(x) <= k, then g_k > 0 near x.
- (3) g_k(x) = 0 iff some c_j(x), j <= k, lies in Sigma. That is, x is in P^-j(Sigma).
- (4) **Criterion.** Let C be a connected subset of D_k. Suppose g_k takes a value
  < 0 and a value > 0 on C. Suppose also that j + m <= k at every point of C where
  g_k > 0. Then C meets P^-1(Sigma) or ... or P^-k(Sigma).

*Proof.* Apply Lemma S at x with T* = t_k(x) and a small eta. If x escapes at c_j,
then R > S after c_j, so R(T* + eta) != S. Otherwise c_k is transversal, so a small
eta works.

(1) Take y near x. The k crossings of x continue to y by (a). So y has at least k
crossings by time t_k(x) + eta, or an escape among them. So y is in D_k. If
g_k(x) < 0, then x has k crossings, all with Delta < 0. The first k crossings
of y are continuations, with Delta near those of x, or are graze-born, with
Delta < -kappa. So g_k(y) < 0.

(2) In y, the continuation of c_j has at most (j - 1) + m crossings before it. So its
index is at most k. Its Delta is near Delta(c_j) > 0. So y escapes there, and
g_k(y) > 0. The maximum is unchanged by the lower entries (program).

(3) The maximum of a finite set is attained. An entry with Delta = 0 is the last
crossing (section 2).

(4) Suppose C misses every P^-j(Sigma), j <= k. Then C is the union of {g_k < 0}
and {g_k > 0}, which are disjoint. Both are open in C, by (1), and by (2) with the
count condition. Both are non-empty. That is against connectedness. QED

**Corollary (round 1).** For k = 1 and no grazes before P(x), D_1 is D0*, and (4)
is the criterion of round 1. It is now allowed to have grazes on the negative side.

**Sharpness.** For fixed k the count condition cannot be dropped. At a point with
j + m > k, the escape crossing leaves the first k on one side of the wall. Then g_k
jumps from > 0 to < 0 with no zero (the model of section 1). Raising k mends this,
at a cost. Points on the negative side must then make k crossings, all turns.

**Why not k = infinity.** Take g as the maximum over all crossings. The negative side
then means "never escapes", which is not open. The boundary of the eventual-escape set
can consist of orbits that never escape. Their neighbours escape later and later,
and none of them is parabolic. (In chaotic scattering this is the usual shape of a
basin boundary. Quoted, not read.) A finite k excludes that case by fiat: every
point of D_k has its k-th crossing.

## 5. Three lemmas on one excursion

Fix x* = (d, v*) in Sigma, with d in Fam. For v < v*, let x_v = (d, v). Let tau(v)
be the first time after 0 with R = S, and P_in(x_v) the state there (an inward
crossing). Write y_v = rho P_in(x_v). That is an outward state whose forward orbit is
the reversed excursion (J4).

**Lemma E (the excursion).** Assume J2, J3 and H_ret. For v in [v*/2, v*):

- (1) R rises to one maximum Rm(v) and falls back. tau(v) is finite, R'(tau) < 0,
  and R > S on (0, tau). There is no outward crossing and no graze in (0, tau].
- (2) tau, Rm and P_in(x_v) are continuous in v, and tau(v), Rm(v) -> infinity as v -> v*.
- (3) y_v is in Fam and Delta(y_v) -> 0 from below. So every limit point z of
  P_in(x_v) as v -> v* has rho z in Sigma.

*Proof.* (1) R'' <= -1/(2R^2) on R >= S (J2). So R' strictly decreases. A turn
(Theorem A) gives R' = 0 at a finite t_a. After it, R' <= -(t - t_a)/(2 Rm^2), so
R reaches S in finite time with R' < 0. (2) The zeros of R' at t_a and of R - S at
tau are transversal (R'' < 0 and R' < 0). The step of Lemma S gives continuity.
From the start leg, R - S >= v t - t^2/S^2 > 0 for t < v S^2, so tau >= v S^2. The
critical orbit has R(t, x*) > S for all t > 0 and R -> infinity (Theorem B). If
tau(v_n) <= T along a sequence, a limit time tau_lim in [v* S^2/2, T] has
R(tau_lim, x*) = S, which is false. So tau -> infinity. Then Rm(v) >= R(T, x_v)
-> R(T, x*) for each T, and R(T, x*) -> infinity.

(3) The forward orbit of y_v turns at radius Rm(v). Its speed is
|R'(tau)| >= sqrt(1/S - 1/Rm) >= 1/sqrt(2S) once Rm >= 2S (the sandwich below, used
on the reversed descent). Fix delta > 0. The set K_delta = Fam ∩ {Delta <= -delta,
v >= 1/sqrt(2S)} is compact, and the turn radius is continuous on it, as in (2).
So the turn radius is bounded by some M_delta on K_delta. Once Rm(v) > M_delta,
y_v (which is in Fam by H_ret) is not in K_delta. So Delta(y_v) > -delta. At a limit
point, Delta(rho z) = 0, since Fam is closed and Delta is continuous (H16(e)). QED

**The ascent sandwich (checked).** On an ascent with -2/R^2 <= R'' <= -1/(2R^2),
the program shows by `lasts` that R'^2 - 4/R never falls and R'^2 - 1/R never
rises. At the apex they equal -4/Rm and -1/Rm. Hence

    1/R - 1/Rm  <=  R'^2  <=  4 (1/R - 1/Rm).

The descent is the ascent of the reversed orbit (J4), so the same bounds hold there.

**Lemma DR0 (drift over one excursion).** Let "slow data" be the inner energy, spin
and Laplace vector, and the outer angular momentum. Then over (0, tau(v)) the slow
data move by at most

    D = 2 C_tide (2 sqrt(2)/3 + 8) S^(-3/2),     uniformly in v.

*Proof.* The rate is at most C_tide / R^3 (J5). On the ascent, dt = dR / R'.
For R <= Rm/2 we have 1/R - 1/Rm >= 1/(2R), so 1/R' <= sqrt(2R). That part of the
integral is at most sqrt(2) times the integral of R^(-5/2) from S to infinity,
which is (2 sqrt(2)/3) S^(-3/2). For R in [Rm/2, Rm] the integrand is at most
sqrt(Rm) (Rm/2)^(-5/2) (Rm - R)^(-1/2). It integrates to 8 Rm^(-3/2), which is at
most 8 S^(-3/2). The descent gives the same. (The program checks the antiderivative
and the constant 8.) QED

**Lemma W (winding).** Let phi be the angle of the inner vector q. Its continuous
lift Phi(v) at P_in(x_v) is continuous in v and tends to infinity as v -> v*.
Hence the limit set L of P_in(x_v), as v -> v*, meets every fibre {phi = alpha}.

*Proof.* d phi/dt = s / r^2 >= s0 / a^2 > 0 on the exterior. Here the spin is at
least s0 and r is at most a, by the family bounds of J2 (program). So
Phi(v) >= Phi(0) + (s0/a^2) tau(v) -> infinity, and Phi is continuous by Lemma E(2).
By the intermediate value theorem, for each alpha there are v_n -> v* with
Phi(v_n) = alpha mod 2 pi. The P_in(x_{v_n}) lie in a compact set, so a subsequence
converges. Its limit is in L and has angle alpha. QED

**Where L lies.** L is compact, connected and non-empty, as the limit set of a curve
in a compact set (sorry, textbook). It lies in

    Lambda(x*, D) = { z inward at R = S : rho z in Sigma, z in rho(Fam),
                      |slow(z) - slow(x*)| <= D }.

This follows from Lemma E(3), Lemma DR0, and the fact that slow(x_v) = slow(x*).
Lambda is compact.

## 6. Theorem N: the sign just below Sigma

For an inward state z, let Pi(z) be its first outward crossing. Call Pi **nice at z**
if the orbit of z reaches Pi(z) with no collision and no graze, and Pi(z) is in Fam°.
Being nice is an open condition, and Delta*Pi is continuous where Pi is nice
(Lemma S, for k = 1 and m = 0).

**Theorem N.** Assume H16 (exterior reading), H_ret, J1, J4 and J5. Let x* be in
Sigma. Suppose:

- **NICE**: Pi is nice at every point of Lambda(x*, D);
- **SIGN**: there are angles alpha+ and alpha- with Delta(Pi(z)) > 0 for every z in
  Lambda ∩ {phi = alpha+}, and Delta(Pi(z)) < 0 for every z in Lambda ∩ {phi = alpha-}.

Then there are v_n -> v*, v_n < v*, with Delta(x_{v_n}) < 0 and P(x_{v_n}) in
Sigma. So **GL holds**, and P^-1(Sigma) accumulates at x*. Each such orbit turns
once, comes back, passes the inner pair, and leaves parabolically.

*Proof.* The nice set is open and contains the compact set Lambda, which contains L.
So, for v close to v*, P_in(x_v) is in the nice set. Otherwise some sequence would
have a limit point outside it, but every limit point is in L. No outward crossing
lies in (0, tau] (Lemma E(1)). So P(x_v) = Pi(P_in(x_v)), and Delta*P(x_v) is
continuous on some interval (v* - e, v*).

By Lemma W, L has points z+ and z- at angles alpha+ and alpha-. By SIGN,
+-Delta(Pi(z+-)) > 0. By continuity this holds on neighbourhoods of z+-. Since
z+- are limit points, every interval (v* - e', v*) contains speeds of both signs.
The intermediate value theorem on the segment between two of them gives a zero.
Letting e' -> 0 gives the sequence.

The segment lies in D0* of round 1. The excursion is concave, and the passage is
nice. So no graze condition and no path search is needed. QED

**Trichotomy (same proof).** Assume NICE. If Delta*Pi < 0 on all of Lambda, then
Delta*P < 0 on (v* - e, v*). If it is > 0 on all of Lambda, then Delta*P > 0 there.
So the sign of the first return just below x* is read off the compact set Lambda.

**Corollary B (an orbit parabolic at both ends).** Under NICE and SIGN, Delta*Pi is
continuous on the connected set L and takes both signs there. So it has a zero z0
in L. The past of z0 is a parabolic arrival, since rho z0 is in Sigma (Theorem B
reversed). Its future is a parabolic escape, since Pi(z0) is in Sigma. So W^u and
W^s of parabolic infinity meet. Whether they cross transversally is not claimed.

## 7. The residue, and why it is smaller

GL is now reduced to the following:

| Piece | Kind | Status |
| --- | --- | --- |
| H16 exterior reading, H_ret | hypothesis (note 16) | named sorry, under review |
| C_tide | constant from the s1 leaf | named sorry, not computed |
| NICE + SIGN on Lambda(x*, D), for one x* | finite, open check | **open**, named sorry |

**Why NICE + SIGN is strictly smaller than "two signs on a connected set".**

- It is about **one compact set** Lambda, fixed by x* and D. It does not ask for an
  unknown region or a path.
- Both are **strict conditions on a compact set**. If they hold, they hold on a
  neighbourhood U of Lambda. Lambda can be enclosed in a set that is checkable
  in finitely many steps, {z : |Delta(rho z)| <= eta, slow within D + eta}, with
  v* bracketed by TURN and FAST certificates (open-searches leaf). For a small
  eta this set lies in U. So NICE + SIGN, **if true, has a finite certificate**:
  a finite cover with validated passages. That is a semi-decision, conditional on a
  validated integrator (J3 of the open-searches leaf). None exists in the repo.
- Each passage in Pi starts at R = S and is finite. No infinite-time object is
  integrated. Sigma enters only through brackets.

**What can make it fail.**

1. **Collision walls (planar).** In the plane, binary collisions have codimension
   one in the data. Lambda has dimension at least one (the angle), so a close
   passage likely hits a collision for some angle. Then NICE fails. The way out
   is not shown. Options: the spatial problem, where collisions have codimension
   two; Levi-Civita regularisation (quoted, not read); or a version of Theorem N
   that needs NICE only near one arc of angles. That last version needs a stronger
   winding lemma (W+): P_in(x_v) follows one curve, parametrised by the angle, up
   to o(1). W+ is not shown. The slow data of the return depend on the angle
   during the passage, and the inner phase may drift like a logarithm.
2. **A one-signed kick.** SIGN needs the passage to give the outer body energy at
   some angle and take it at another, uniformly over the drift ball of radius D.
   Heuristic only: at first order the energy kick of one passage has zero mean over
   the inner phase. So when it is not zero it takes both signs, and D ~ S^(-3/2) is
   small. This is quoted from memory, and nothing rests on it.
3. **Lambda is larger than L.** SIGN is asked on whole fibres of Lambda, because L
   is not known exactly. That is stronger than needed. It is the price of a finite
   check.

If NICE holds and SIGN fails with one sign, the trichotomy gives information too.
There is then no later preimage of Sigma just below x* along this speed line. That
does **not** refute GL.

## 8. Verdict

| Piece | Verdict |
| --- | --- |
| P continuous on D0, from transversality (as posed) | **False** at a graze (section 1) |
| IVT criterion on a connected set without grazes (round 1) | Proved, the case k = 1 of G_k |
| Grazes on the negative side | Harmless (G_k (1)) |
| Grazes before an escape | Absorbed by raising k (G_k (2), (4)). Sharp for fixed k |
| No version with k = infinity | Explained. Non-escaping boundary orbits (section 4) |
| Excursion lemma, drift D, winding (Lemmas E, DR0, W) | Proved by hand on J2, J4, J5. Sandwich and constants checked |
| Theorem N: NICE + SIGN at one x* gives GL | Proved, conditional on H16 (exterior), H_ret, J1, J5 |
| Corollary B: an orbit parabolic at both ends | Proved under the same conditions |
| NICE + SIGN for some concrete x* | **Not shown.** The residue. Finite and open if true |
| GL | **Open.** Reduced, not answered |

## 9. Program

`uv run chemlean three_bodies/leaves/r2-g5-p2-ivt-criterion-for-later-preimages.chem.py`:
17 theorems. 11 are checked under assumptions (`given`, and `throughout` in the two
`lasts` claims), and 6 rest on sorry. Checked:

- the start-leg model: one more zero, which is inward;
- the linear crossing-time model;
- the graze-born speed sqrt(2 c eps), and Delta < -kappa below speed kappa when v* >= 2 kappa;
- an entry at most -2 kappa does not change the sign of a maximum;
- R'^2 - 4/R never falls and R'^2 - 1/R never rises on an ascent, by `lasts`, with
  rho = 1/R and the R'' bounds assumed `throughout`;
- 1/R - 1/Rm >= 1/(2R) for R <= Rm/2;
- the antiderivative behind (2 sqrt 2 / 3) S^(-3/2), and the constant 8 of the apex piece;
- the angle rate s / r^2 >= s0 / a^2.

`--sorries` lists 6:

- the intermediate value theorem, textbook;
- the limit set is compact, connected and non-empty, textbook;
- continuous dependence on data, textbook;
- H16 in the exterior reading, with H_ret, hypothesis;
- the tidal rate C_tide / R^3, from the s1 leaf, not re-derived;
- NICE + SIGN on Lambda, the open residue.

The topology (Lemma S, G_k, Lemmas E and W, Theorem N) is by hand and is not in
the program. Not run: ruff, pytest, `general_theorem.chem.py --sorries`.

## 10. What is left

1. Choose concrete masses, S and x*, preferably spatial, or with a passage far from
   collision. Certify NICE + SIGN on an enclosure of Lambda(x*, D). This needs a
   validated integrator and an explicit C_tide.
2. Prove W+ (the return follows a curve in the angle). Then NICE is needed only near
   one arc. This would lift the planar collision obstruction.
3. Review J2 in its exterior reading and H_ret (note 16).
4. Transversality in Corollary B would give symbolic dynamics, by the classical
   route (quoted, not read). It is not needed for GL.
