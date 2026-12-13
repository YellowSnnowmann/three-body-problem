# A-admission leaf (second pass): the O admission test, its complexity, and the separation criterion

Lemma `b4-a-admission-o-infinite-orbit`. Serves node A (admission) crossed with node O
(arbitrarily large returns) of `LEAF_B.md`, residual `a-admission-r23`. Kind: **reduction**.
Status: **reduced**, with the criterion and several pieces now proved and three claims of the
first pass corrected. `strict_closed = false`: the joins to `o1`, note 143 and the sibling
`b4-o-oscillatory-c8-pi2-trichotomy` are reads, and W1, W2, W3 stay open. This pass does not
repeat the first pass's reduction: it consumes the sibling leaves the first pass ignored,
**withdraws** the first pass's W1' (the "diameter tends to 0" contraction, unsupported by
note 143), **corrects** the first pass's `Pi-2` argument (it proved the complexity of a
different predicate), **corrects** the first pass's separation claim (a `Pi_2` set that is c.e.
need not be decidable), and **sharpens W2**: the level match is decidable by exact field
arithmetic **for an exact target level**, so the open part of W2 is membership, not the level.
An adversarial pass also corrects this pass's own Theorem 2(d) ("`A` closed" is not enough; the
complement must be c.e.) and scopes the W2 level-match to exact targets.

The program `b4-a-admission-o-infinite-orbit.chem.py` checks the arithmetic: the `1/(b q)`
gap, the gap/energy identities, the level-match identity, and the magnitude-test separation
that the criterion rests on. It holds one named `sorry`, the discreteness of `Z`.

## Sources, and whether they were read

* **S1. `o1-rational-peak-obstruction.md`, read whole.** Used: Claim 1 (`|D - R| <= r < a`),
  Theorem A (the B/E/W trichotomy), Lemma B items 1-4 (visits, `sup_k M_k`, the equivalences
  (a)-(e)). Its proofs are o1's, not rechecked. o1 is `proved` by hand on `Ret(S1)` and a gap
  floor. **Read-only join.**
* **S2. Note 143 (`three_bodies/notes/143-b-infinite-matches.md`), read whole.** Used: section 1
  hypotheses (strict clearance, finite passages, nonzero derivative), sections 3-4 (the box
  recursion (1),(2), the finite fixed point, the diagonal limit, "uniqueness of the limit for a
  given choice is not proved"), section 5 (the grazing sign test), section 6 (the `L`-isometry
  and "the new infinite orbit need not be that orbit"), section 7 (the backward sign test and
  "This approximation does not place a fraction on the infinite orbit"). Its proofs are note
  143's, not rechecked. **Read-only join.**
* **S3. `o7-rational-start-on-the-infinite-orbit.md`, read whole.** Used: Lemma 1 (measure and
  dimension are blind), Lemma 4 and Corollary 5 (the Liouville test and its two limits). Its
  program part is superseded by this leaf's program.
* **S4. `b4-o-oscillatory-c8-pi2-trichotomy.md`, read whole.** Used: section 1 (`B`, `P` are
  `Sigma_2`, `O` is `Pi_2` relative to the promise set, on J1 and J2); section 2 (the two models
  that refute "`Pi_2` hence not `Sigma_1`"); Theorem D' and section 3.2 (under FH and HND no
  robust witness accepts an oscillatory start); section 3.3 (`T3-O` is the statement ZD). These
  are that leaf's results, not rechecked here. **Read-only join.**
* **S5. `c3-p2-s2-l1-decidable-iff-computable-separation.md` and its program, read whole.** The
  shape of the separation equivalence (its Steps A-C and Theorems 3-5) is reused; its subject
  (the P2 equality) is different. **Read-only join.**
* **S6. `b4-o-oscillatory-arithmetic-decision.md` (header, sections 7-10) and
  `b4-a-admission-o-rational-in-n.md` (header), read in part.** Siblings covering the effective
  height/degree route (R-I to R-IV) and the null-set admission interface. Cited, not relied on.
* **S7. `LEAF_B.md` (rows A, O, O1, O2, O3, T3; F1), `leaves/README.md`, `CONTINUE.md`,
  `B-NONH-AUDIT.md` section 9. Read.**
* **S8. Note 41, note 16, note 182, `CORE-c4-t3.md`, Chazy, Alekseev, GMPS. Quoted only, not
  read.** Nothing here rests on them.
* **Hand joins** in sections 2-8 are marked "(hand)". The program does not check them. A float
  run is used nowhere.

## 1. Setting and the admission predicate

Fix rational masses `m_i > 0`, gravity `G > 0`, floor `d > 0`, section level `S > 0`. Let `X`
be the rational starts `x` (positions `q_i` in `Q^3`, velocities `v_i` in `Q^3`) with
**global existence and gap floor `d`** (NOHIT(d)) and `E(x) < 0`. By o1 J3 such an orbit
exists for all `t >= 0` and `D o phi_t` is continuous. Put `D(t) = max_{i<j}|q_i - q_j|`,
`g(t) = min_{i<j}|q_i - q_j|`, `phi_t` the flow, `a > P/(-E)` as in o1, `P = sum G m_i m_j`.

For `x` in `X` define

* `RetS(x)`: `for all T >= 0 there is t > T with D(phi_t x) <= S` (o1's `Ret(S)`).
* `PeakInf(x)`: `for all B >= 0 and all T >= 0 there is t > T with D(phi_t x) > B`
  (equivalently `limsup D = infinity`).
* `Trans(x)`: the note-143 section 1 transition hypotheses hold along the itinerary (strict
  clearance at every finite point, a nonzero derivative at each passage) or the section 7
  backward sign test holds (positive values of `g_i` arbitrarily near `theta_i^0`).

**O admission.** `Adm_O(x) := RetS(x) and PeakInf(x) and Trans(x)`.

This is O1 (`RetS`) with O2 (`PeakInf`) and O3 (`Trans`). Let `O` be the **oscillatory set** of
`b4-o-oscillatory-c8-pi2-trichotomy` (S4): `O = {limsup D = infinity and liminf D < infinity}`.
Since `RetS` gives `liminf D <= S < infinity` (o1, section 2 note 2) and `PeakInf` gives
`limsup D = infinity`,

    Adm_O(x)  implies  x in O.

The converse fails twice: `O` uses `liminf D < infinity` (any level), `Adm_O` fixes the level
`S`; and `Adm_O` carries `Trans`. The containment places `Adm_O` inside `O`, so the O-side
impossibility results (Lemma 2) apply to it. (hand)

## 2. The admission criterion (Theorem 1)

**Theorem 1 (the criterion).** For `x` in `X`, `Adm_O(x)` holds if and only if
`RetS(x) and NearPeaksInf(x) and Trans(x)`, where `NearPeaksInf(x)` says: for every `B` there is
a near-collision peak above `B` (a time `t` that is the maximum of a bounded component of
`{D > S}`, with `D(t) > B` and nearest gap `r(t) < a`). Under `RetS(x)`, `NearPeaksInf(x)` and
`PeakInf(x)` are equivalent.

*Proof.* Assume `RetS` and `PeakInf`. By o1 section 3 every component of `U_S = {D > S}` is a
bounded visit (RetS), its closure is compact, and it has a finite maximum `M_k` attained at a
turn time `p_k`. By o1 Lemma B item 3, `sup_k M_k = infinity` is equivalent to
`limsup D = infinity`, i.e. to `PeakInf`; so `sup_k M_k = infinity`. Each `p_k` is a local
maximum of `D` and, by o1 Claim 1 (`r < a` at every time), a near-collision, so `NearPeaksInf`
holds. Conversely `NearPeaksInf` gives peaks above every `B`, so `sup_k M_k = infinity`, and o1
Lemma B item 3 gives `PeakInf`. `Trans` is carried unchanged. QED. (hand, S1)

**Remark 1 (why `RetS` is needed).** Without `RetS`, an orbit in case (E) of o1
(`liminf D = infinity`) has a near-collision at every time but only finitely many peaks above
any level, so `NearPeaksInf` fails. This is o1 section 4's counterexample; the equivalence
`RetS and NearPeaksInf <=> RetS and PeakInf` is exactly o1 Lemma B. (hand, S1)

**Remark 2 (the criterion is node A's answer).** `LEAF_B.md` row A asks for exact membership of
a rational start in the family with its actual hypotheses. Theorem 1 is that membership: `Adm_O`
is an exact predicate and its three clauses are the O branch's hypotheses. It does not produce a
start (that is W2/W3). (hand)

## 3. Complexity: what is `Pi-2`, and what the first pass got wrong

Give `X` the topology inherited from `R^{6n}`. For fixed `t`, `D o phi_t` is continuous, so
`{D(phi_t x) <= S}` is closed and `{D(phi_t x) > S}` is open.

**Proposition A (the certificate-shaped predicate is `Pi-2`).** Let `CrossInf(x)` be: the orbit
crosses a fixed transverse annulus `Sigma_rho`, `rho > S`, infinitely often, the `k`-th crossing
in a prescribed open window `W_k`, with all gaps `> d` until then. Then `CrossInf` is a countable
intersection of open sets, hence `G_delta`, hence `Pi-2`.

*Proof.* For `k >= 1` let `R_k` be the set of `x` making at least `k` safe crossings, the `k`-th
in `W_k`, all gaps `> d` until the `k`-th. `R_k` is open: the crossing times depend continuously
on `x` through a transverse section (implicit function theorem), the conditions are strict
inequalities, and the flow is continuous in `x`. Then `CrossInf = Intersection_k R_k` is
`G_delta`. QED. (hand)

**Proposition B (the coarse diameter-return predicate is at most `Pi-3`).** The predicate
`RetS(x) = {D <= S at arbitrarily large times}` is at most `Pi-3` in the Borel hierarchy. (Its
exact class is not determined here; the argument below gives the upper bound, which is one level
above the certificate form of Proposition A.)

*Proof.* For integer `n >= 0` put `m_n(x) = min_{t in [n, n+1]} D(phi_t x)`. The map
`(x,t) -> D(phi_t x)` is continuous, so the minimum over the compact interval `[n,n+1]` is
continuous in `x`; hence `{m_n <= S}` is closed. Now `D(phi_t x) <= S` for some `t > T` iff
`m_n(x) <= S` for some integer `n >= 0` with `n + 1 > T`. So

    RetS  =  Intersection_{n >= 0} Union_{j >= n} {m_j <= S},

an intersection of countably many `Sigma_2` sets (`Union_j` of closed), hence `Pi-3`. QED. (hand)

**Remark 3 (the correction).** The first pass's Theorem 2 claimed `Adm_O` is `Pi-2` "under the
section-return form of `RetS`". But Proposition A's `CrossInf` is **not** `RetS`: crossing a
surface at radius `rho > S` is not `D <= S`, and the first pass's own section 1 defines `RetS`
with `D <= S`. So the first pass proved the complexity of a different (certificate-shaped)
predicate, not of `Adm_O`. Its Remark 3 also wrote "a countable union of closed sets is
`F_sigma`" while the union defining "infinitely often" is over real `t`, not countable;
Proposition B repairs this with the interval-minimum discretisation. The correct `Pi-2` facts
are Proposition C and the `Intersection_k U_k` form of `Omega(P)`. (hand)

**Proposition C (`O` is `Pi-2`, S4).** `O = X \ (B union P)` where
`B = {limsup D < infinity}` and `P = {liminf D = infinity}`; `B` and `P` are `Sigma_2`
(relative to `X`), so `O` is `Pi_2`. Since `Adm_O` implies `x in O` (section 1), the task's
"membership is `Pi-2`" holds for the oscillatory set the admission predicate targets, and
`Adm_O` sits inside it. (read, S4; `B` is `Union_{R in Q} {for all t: D <= R}` with
`{for all t: D <= R} = Intersection_{t in Q} {closed}`, so `Sigma_2`; `P` is `Sigma_2` by S4 J2.)

**Proposition D (`Pi-2` does not imply "no `Sigma-1` certificate", S4).** The class-bounds
axioms (`B, P` in `Sigma_2`, `O` in `Pi_2`) are satisfied by a model with `O` in `Sigma_1` and
by one with `O` not in `Sigma_1`; the halting set's complement is a `Pi_2` set that is not
`Sigma_1`. So Proposition C is silent on decidability. (read, S4 section 2)

**Where the task's "`Pi-2`" sits, and the correction.** Two different objects are in play.
The **oscillatory set** `O` (S4) and the **prescribed orbit** `Omega(P) = Intersection_k U_k`
(note 143's set, `U_k` c.e. open) are each `Pi_2`. The **coarse geometric admission predicate**
`Adm_O = RetS and PeakInf and Trans` (section 1) has its return clause `RetS` at most `Pi_3`
(Proposition B) and its `PeakInf` clause `Pi_2`; the class of the `Trans` clause is not
established here, so the bound `Adm_O` at most `Pi_3` is conditional on `Trans` being `Pi_2`
(an unproved bound, not used below). Its return clause is the closed condition `D <= S`
infinitely often. The first pass proved `Pi-2` for neither: it proved it for `CrossInf`
(Proposition A), a section-crossing predicate that is neither `RetS` nor `Omega(P)`. So the
task's "membership is `Pi-2`" is true for `O` and `Omega(P)`, the objects O1-O3 and W1-W3 are
about; the coarse `Adm_O` is at most one level higher, and `Omega(P) subset Adm_O`. (hand)

## 4. Measure, dimension and boxes

**Lemma 1 (measure and dimension cannot decide it).** Whether a set `K` in `R^n` meets `Q^n` is
not determined by the Lebesgue measure or the Hausdorff dimension of `K`.

*Proof.* Let `K` be a compact null set containing the origin (a Cantor set). Every translate
`K + t` has the same measure and dimension. `K + t` meets `Q^n` exactly for `t` in `Q^n - K`, a
countable union of null sets, hence null; so almost every translate misses `Q^n`, while `t = 0`
meets it. QED. (This is o7 Lemma 1, restated; hand, S3.)

So no count of measure or dimension gives either an inclusion or an exclusion of `Adm_O` in
`Q^{6n}`. It can only say the real `O` is nonempty (note 143) and probably null; nullness is the
Chazy and Alekseev question of S8, not read, so nothing rests on it.

**Lemma 2 (no robust box verifier accepts an oscillatory start, S4).** A robust verifier reads a
finite box `Y` around a time-`t_w` image and accepts when `int(Y) cap U_{t_w}` is nonempty, with
`V_w = M` the energy level. Under the format hypothesis FH, completeness, the non-wandering
Lemma NL and Herman's HND, no such witness accepts any `x` in `Z`. Hence no robust box verifier
is sound and complete for `O`, and none for `Adm_O`. (read, S4 Theorem D' and section 3.2)

**Remark 4.** The first pass's Lemma 2 ("no finite box test is sound and complete") is subsumed
and sharpened: by Proposition D a `Pi-2` bound does not by itself forbid a `Sigma-1` scheme, so
"not decided by boxes" is not a corollary of the complexity alone; it is either Lemma 2 (no
robust witness, conditional on FH and HND) or exactly `T3-O` (S4 section 3.3). (hand)

## 5. The separation criterion

Adapt `c3-p2-s2-l1` (S5). The decision problem is membership in a note-143 prescription: fix `P`
and let `A = Omega(P) = Intersection_k U_k` with the `U_k` uniformly c.e. open (each "`x` follows
the first `k` trips within tolerance and the section 1 transitions are strict" is decided by the
a7 validated integrator; strict inequalities make it open; S6, S4 J1). Then `A` is `Pi_2` by
construction (`A^c = Union_k U_k^c`, a `Sigma_2` set), and `A subset Adm_O` (section 1, 3). Say
`A` is **decidable on `X`** if a Turing machine halts on every `x` in `X` and answers "`x in A`"
correctly; a **certificate scheme** for `A` is a computable relation `Cert(x, c)` with `Cert`
implying `x in A` (sound) and every `x in A` having some `c` (complete); a **separation** for `A`
is a computable relation `Fail(x, c)` with `Fail` implying `x not in A` (sound) and every
`x not in A` having some `c` (complete on the complement) — a finite failure witness.

**Theorem 2 (corrected; the first pass's version was false).** For `A = Omega(P)` as above,

* (a) a certificate scheme exists if and only if `A` is c.e.;
* (b) a separation exists if and only if `A^c` is c.e.;
* (c) `A` is decidable if and only if a certificate scheme **and** a separation exist;
* (d) if `A` is closed **and** `A^c` is c.e. (i.e. `A` is *effectively* closed — for example
  `A = {g = 0}` for a computable `g`, which is the case for the equality problems of section 6),
  then `A` is c.e. if and only if it is decidable, and this is equivalent to a computable
  `phi > 0` with `dist(x, A) >= phi(x)` for `x not in A`.

*Proof.* (a) `A` c.e. iff a computable relation enumerates it, i.e. a scheme exists. (b) same
for the complement. (c) A set and its complement both c.e. is decidable (Post's theorem,
textbook), and decidable gives both. (d) If `A^c` is c.e. open, a separation exists
automatically and (c) collapses to `A` c.e.; then a rational ball about each `x not in A`
inside the open `A^c` gives `phi`, and the magnitude test of `c3-p2-s2-l1` Steps B and C
decides `A` from `phi`. QED. (hand, S5; the magnitude-test arithmetic is checked in the
program: `a_magnitude_test_with_a_separation_decides_the_level_match`,
`a_matched_level_gives_a_small_approximation`, `a_separation_below_the_gap_is_valid`.)

**Remark (why (d) needs `A^c` c.e., not merely `A` closed).** *Closed* and *co-c.e.* differ: a
closed set need not have a c.e. complement. Take `X = Q` and `alpha` a left-c.e. irrational that
is not computable (`alpha = sup_n r_n` for a computable increasing rational sequence `r_n`). Then
`A = Q cap (-inf, alpha] = {q in Q : q < alpha}` is closed in `Q` (it is `Q cap (-inf, alpha]`,
and `alpha` is irrational, so no rational equals `alpha`) and c.e. (enumerate the rationals `q`
with `q < r_n` for some `n`), but `A^c = {q in Q : q > alpha}` is not c.e.: a c.e. enumeration
of `A^c` would exhibit `alpha` as right-c.e., and a real that is both left- and right-c.e. is
computable, a contradiction. So `A` is closed and c.e. yet not decidable, and (d) with `A`
closed alone is false. The correct hypothesis is "`A` effectively closed" (`A^c` c.e.), which the
equality sets `{E = E(P)}` of section 6 satisfy because `E` is computable and `E(P)` is exact.
(hand)

**Correction (the first pass).** The first pass asserted "decidable iff c.e. iff a certificate
scheme iff a separation function". The first equivalence is false in general: `Sigma_1` is
contained in `Pi_2`, and the halting set is `Sigma_1`, `Pi_2`, and undecidable, so a `Pi_2` set
that is c.e. need not be decidable. The correct chain is (a)-(d): a certificate scheme alone is
only semi-decidability, and a *decision* needs the separation half as well; for an effectively
closed set (`A^c` c.e. open) the two collapse, which is where the program's magnitude test
lives. (hand, S5)

**Corollary (W3).** A certificate scheme for `A = Omega(P)` is exactly a rule assigning to each
`x in A` a finite structure covering every trip, i.e. O1's finite invariant set. So
`W3 <=> O1 <=> (Omega(P) c.e.)`. A full *decision* of membership additionally needs a
separation. (hand, S5)

## 6. The level: multiquadratic, decidable, dense

**Lemma 3 (the level is a multiquadratic number).** For `x` in `X` write `D_ij = sum_k
(q_i - q_j)_k^2` in `Q_{>0}`. Then `|q_i - q_j| = sqrt(D_ij)` and

    E(x) = T(x) - sum_{i<j} G m_i m_j / sqrt(D_ij)  in  Q(sqrt(D_12), sqrt(D_13), sqrt(D_23)),

a multiquadratic field of degree dividing `8 = 2^3`.

*Proof.* Each `G m_i m_j / sqrt(D_ij)` lies in `Q(sqrt D_ij)`; `T(x)` is rational; the compositum
of three quadratic extensions has degree dividing `8`. QED. (hand, S3, S6)

**Lemma 4 (the level-match is decidable by field arithmetic).** Write each `D_ij = t_ij^2 s_ij`
with `t_ij` in `Q_{>0}` and `s_ij` a square-free positive integer. Since
`1/sqrt(D_ij) = sqrt(s_ij)/t_ij`,

    E(x) = T(x) + sum_k rho_k(x) sqrt(s_k),   rho_k(x) in Q,

over the square-free radicals `s_k` appearing among the `D_ij`. By the `Q`-linear independence of
distinct square-free radicals (the sign characters of the multiquadratic field; `LEAF_B.md` F1),
the tuple `(T(x), (rho_k(x)))` determines `E(x)`. Hence

* `E(x)` is rational if and only if every `rho_k(x) = 0`; and
* `E(x) = E(y)` if and only if the tuples agree over a common basis of radicals,

and both are decided by exact rational arithmetic **when both sides are such exact numbers**
(`x` and `y` rational starts, or one side a rational target level). (hand; the algebraic identity
`(T - E)^2 D = c^2` for one gap is checked as `the_energy_lies_in_a_quadratic_field`.)

**Lemma 5 (a matched level pins the gap terms).** In the one-gap model `E = T - c/r`, matching
a prescribed level `Ep` gives `c = (T - Ep) r`; if also `T = Ep` then `c = 0`.

*Proof.* `T - c/r = Ep` gives `c = (T - Ep) r`; with `T = Ep` the right side is `0`. Both are
checked (`a_matched_level_forces_the_gap_terms`,
`a_rational_level_with_no_potential_pins_c_to_zero`). QED. (hand)

**Lemma 6 (the achievable levels are dense).** The set `{(E(x), L(x)) : x in X}` is dense in a
nonempty open subset of `R^2`.

*Proof.* Fix rational positions `q` with the three bodies distinct, so `U(x)` is fixed, and fix a
rational vector `w` not parallel to `q_1`. Vary only `v_1 in Q^3` and use the angular-momentum
component `L_w = w · (q_1 x v_1) = v_1 · (q_1 x w)`. Then `E = (1/2) m_1 |v_1|^2 + const` and
`L_w = v_1 · (q_1 x w) + const`. The Jacobian in `v_1` has the two rows `m_1 v_1^T` and
`(q_1 x w)^T`, independent for every rational `v_1` not parallel to `q_1 x w` (a rational
choice). There the map is a submersion from an open set of `R^3` onto an open set of `R^2`, and
`Q^3` is dense, so the image of the rational `v_1` is dense in that open set. QED. (hand)

**Correction for W2 (below).** The first pass reduced W2 to `W2'`: `V_e(Q)` dense in `V_e(R)`
(weak approximation). Lemma 6 gives density directly, and Lemma 4 makes the level-match
*decidable for an exact target level* (a rational or multiquadratic value). So for such a level
the level is not the obstruction the first pass made it; what remains is membership itself. For a
prescription whose real level `E(P)` is not given exactly, Lemma 4 does not apply and no
decidability of `E(x) = E(P)` is claimed.

## 7. W1, W2, W3

Let `P = (p_i, q_i, theta_i^0, r_i, b_i, m_i, eps_i)` be a note-143 prescription, `Omega(P)` the
real starts at its level following it, and for an integer sequence `m` let `U_k(m)` be the
starts following the first `k` trips within tolerance, so `Omega(m) = Intersection_k U_k(m)` and
`Omega(P)` is the union over admissible `m`.

**W1 (uniqueness / injectivity of the fibre).**

* *Proved (new assembly, on the read join to note 143 section 4):* for each admissible integer
  sequence `m`, `Omega(m)` is **nonempty**.
  Note 143 section 4 gives, for every finite `k`, a solution in the compact coordinate box; a
  diagonal subsequence of the coordinate states converges, and note 143 records that "every
  equation (1),(2) holds in the limit by continuity" and "all safety and tolerance conditions
  hold with room by construction", so the limit point lies in `Intersection_k U_k(m)`. (It is
  compact too, in the bounded coordinates, when the tolerance is read as a closed condition.)
  Hence `Omega(P) != empty`.
* *Withdrawn (first pass's W1'):* the first pass reduced W1 to `W1'`, "`U_k(m)` has diameter
  tending to 0". Note 143 does **not** support this: section 4's diagonal argument gives
  convergence of a subsequence in each coordinate by compactness only, and section 2's
  nonzero-derivative hypothesis controls one scalar coordinate (the binding `beta`), not the
  `z, theta, psi` directions of the state. No diameter bound in the state variables follows.
  W1' is withdrawn.
* *Open core (the contraction):* whether `Omega(m)` is a single point, i.e. whether the unstable
  directions contract. Also **injectivity is not established**: the target binding intervals
  `I_i(m)` of note 143 section 3 lie in `(0, b_i)` and are chosen per index, not per sequence, so
  the boxes for distinct `m` are not shown disjoint.

Status: **partly proved (nonempty compact), partly withdrawn, open core named.**

**W2 (a rational level).**

* *Proved (new):* the level-match `E(x) = E*` is **decidable** when the target level `E*` is
  exact — a rational number, or the energy of a rational start, hence an element of a
  multiquadratic field (Lemma 4) — and achievable levels are dense (Lemma 6). The one-gap
  model's level-match pins the gap terms (Lemma 5).
* *Sharpened and qualified:* W2 is not "find a rational `E`"; it is the self-referential
  condition `x in Omega(P)`, which needs the level to match *and* `x` itself to follow the
  itinerary. The second conjunct is W3. The first pass's `W2'` (weak approximation) is
  subsumed by Lemma 6. **Scope:** for a prescription whose real level `E(P)` is not given
  exactly, Lemma 4 does not decide `E(x) = E(P)` (comparing a multiquadratic number with an
  arbitrary real is not a decidable equality); the decidability is only for exact target
  levels. This does not change the open core, which is membership (W3).

Status: **level-match proved decidable; membership open (it is W3).**

**W3 (a certificate equals O1).**

* *Proved:* by Theorem 2(a), a computable certificate scheme for `Omega(P)` exists if and only
  if `Omega(P)` is c.e. A certificate scheme assigns to each `x in Omega(P)` a finite structure
  covering every trip; that is exactly O1's finite invariant set. So
  `W3 <=> O1 <=> (Omega(P) c.e.)`. A full *decision* of membership is stronger (Theorem 2(c)):
  it also needs a separation. (hand, S4, S5)
* *Open core:* O1 itself. By S4 section 3.3, under FH and HND, `T3-O` (a complete `Sigma_1`
  scheme for `O`) is the single statement ZD (a rational O start with a Zariski-dense tail).

Status: **equivalence proved, both sides open.**

## 8. The Liouville route and the missing rate

**Lemma 7 (the test, o7 Corollary 5).** Suppose `x*` is a point of `Omega(P)`, there are
rationals `x_k` with common denominators `q_k` tending to infinity, `x_k != x*` for infinitely
many `k`, and `|x* - x_k| < 1/(c q_k)` for every `c` and all large `k`, in some coordinate.
Then `x*` is not rational.

*Proof.* If `x*` had denominator `b`, o7 Lemma 4 gives `|x* - x_k| >= 1/(b q_k)`; the assumed
rate with `c > b` contradicts it. QED. (hand, S3; the cleared `1/(b q)` gap is checked as
`distinct_fractions_are_far_apart`.)

**The missing rate.** Note 143 section 7 gives, for every `k`, a rational start `x_k` following
the first `k` trips within tolerance, and says plainly: "The energy of the fractions can vary.
The required precision can grow with the prefix. This approximation does not place a fraction on
the infinite orbit." It gives no bound on the denominators `q_k`.

    RATE(k):  an explicit bound q_k <= F(k) on the common denominators of note 143 section 7's
              rational approximants, with |x* - x_k| < 1/(F(k)) for all large k.

**Lemma 8 (the interior obstruction; new).** If `Omega(P)` has more than one point, then a
rational `x0 in Omega(P)` lies in the interior of every tolerance box `U_k` for all large `k`,
so no box test excludes it; and the Liouville test needs a *unique* limit point `x*` and a
rational `x0 != x*`. Hence `RATE` presupposes W1 (uniqueness). (hand, S2)

So the Liouville route can only exclude a single point `x*`, only with a rate note 143 does not
supply, and only when `Omega(P)` is a point (W1). It never gives an inclusion. (hand, S2, S3)

## 9. What is shown, what is not; status

**Proved by hand, joins marked.** Theorem 1 (the criterion); Proposition A (`CrossInf` is
`Pi-2`); Proposition B (coarse `RetS` is at most `Pi-3`); Proposition C and D (`O` is `Pi-2`;
`Pi-2` does
not imply not-`Sigma-1`, S4); Lemma 1 (measure/dimension blind); Lemma 2 (no robust box
verifier, S4); Theorem 2 (the separation criterion for `Omega(P)`: a certificate scheme exists
iff `Omega(P)` is c.e.; a separation exists iff its complement is c.e.; a decision exists iff
both; for an effectively closed set (`A^c` c.e.) it collapses to a computable separation);
Lemmas 3-6 (the
level is multiquadratic; the level-match is decidable; a matched level pins the gap terms;
achievable levels are dense); Lemma 7 (the Liouville test); Lemma 8 (the interior obstruction).
W1's nonemptiness part.

**Checked in the program (exact):** `clearing_the_denominators_is_exact`,
`distinct_fractions_are_far_apart`, `the_nearest_gap_is_recovered_from_the_energy`,
`the_energy_lies_in_a_quadratic_field`, `a_matched_level_forces_the_gap_terms`,
`a_rational_level_with_no_potential_pins_c_to_zero`,
`a_magnitude_test_with_a_separation_decides_the_level_match`,
`a_matched_level_gives_a_small_approximation`, `a_separation_below_the_gap_is_valid`.

**Corrected in this pass.** (1) The first pass's Theorem 2 proved the complexity of `CrossInf`,
not of `Adm_O` or `Omega(P)` (Remark 3); the correct `Pi-2` facts are Proposition C (`O`) and
the `Intersection_k U_k` form of `Omega(P)`; the coarse `Adm_O` is at most `Pi-3` provided
the `Trans` clause is `Pi_2` (Proposition B for `RetS`; the `Trans` class is not proved here).
(2) The first pass's W1' ("diameter tends to 0") is withdrawn (section 7, W1). (3) The first
pass's W2' is subsumed by Lemmas 4 and 6, and the level-match is shown decidable for an exact
target level, not open.
(4) The first pass's separation equivalence ("decidable iff c.e.") is false for a `Pi_2` set;
Theorem 2(c) gives the correct two-sided form. (5) Theorem 2(d) is corrected in this pass: it held
for a *closed* set, which is not enough (a closed set can have a non-c.e. complement); `A^c` must
be c.e. (effectively closed), as the remark after Theorem 2 shows with a closed-and-c.e.-but-not-
decidable set. The level-match decidability of W2 is likewise restricted to exact target levels.

**Not shown (the open cores).** W1's contraction and injectivity; W2's membership (= W3); O1 /
`T3-O` / ZD; `RATE`; nullness of the oscillatory set (S8, not read). No rational start is decided
either way.

**Sorries.** `--sorries` on the program lists exactly one named `sorry`,
`a_nonzero_integer_has_square_at_least_one` (the discreteness of `Z`, not expressible in
chemlean's real closed field; proved by hand in o7 and in
`b4-o-oscillatory-c7-arithmetic-membership`). `general_theorem.chem.py` was not run and not
touched; its `--sorries` is unchanged.

**Status.** **Reduced.** The admission criterion is proved (on o1); the oscillatory set `O` and
the prescribed orbit `Omega(P)` are `Pi-2` (S4 and the `Intersection_k U_k` form) while the
coarse `Adm_O` is at most `Pi-3` provided `Trans` is `Pi_2` (not proved here); the separation
criterion and the level arithmetic are proved;
the
first pass's three wrong claims are corrected and W1' is withdrawn. W1, W2, W3 and `RATE` remain
open, so `strict_closed = false`.
