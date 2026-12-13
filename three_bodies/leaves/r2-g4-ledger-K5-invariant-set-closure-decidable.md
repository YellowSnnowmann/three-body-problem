# r2-g4-ledger-K5: one invariant set closes L and K for the STAY verifier

Serves g4-ledger. Kind: reduction. Round 2. Program:
`r2-g4-ledger-K5-invariant-set-closure-decidable.chem.py` (8 theorems: 2 on
named `sorry`, 6 on assumptions; `--sorries` lists the two).

**Status: reduced, with a corrected statement and one negative result.**

1. The reduction is shown by hand (Theorem 1). A finite certificate of
   "F(I) inside I", built from L1, L2, L4 and the Lipschitz constants,
   gives, by induction on the trip count, the four ledger rows on x for
   every trip. It also gives for free the constants the induction needs:
   one gap floor d, one least trip time tau0, one margin u, one diameter D.
2. **The statement is not wrong, but its finite check can almost never
   pass.** If the check is robust (the certified image lies strictly inside
   I, as every enclosure with a positive error does), and every point of I
   returns, then no such I exists (Proposition N, section 6). The reason is
   that a first-return map of a Hamiltonian flow keeps volume, and a volume
   keeping map cannot send a compact set into its own interior. So in the
   returning case the finite enclosure check never accepts. The only
   absorbing part a robust certificate can have is a **tail** part
   (orbits that never launch again). Then class L and class K are not
   closed by enclosure arithmetic alone: the invariance must come from an
   analytic argument that is tight on the boundary of I, or from tails.
3. K1 and K2 are not defined in the repo. I give working definitions
   (section 1). If K2 fails for x, no I with (i) exists (Proposition 3).

Nothing here proves T3 (that I exists for every input) or any of K or L.

## Joins made by reading, and sources

Joins that no program checks:

* J1. K1 and K2 are my reading of the task's names (section 1). A grep of
  `three_bodies/` finds no definition of either.
* J2. The sentence "the trip map F, via L1, L2, L4" is read as: the
  validated tube of L1 over one trip, the crossing and radius of L2
  (Theorem 2 there), and the pair label at the exit read from the output
  ball by the box test of L4 part (I).
* J3. Soundness of the box certificate for every z in a box (section 3)
  is by hand, from the three leaves above, as they state it.
* J4. Section 6 is by hand: Liouville's theorem in the form "a first
  return map keeps the flux measure", invariance of domain, and "the
  energy section has no compact component". All textbook, none read.
* J5. The hysteresis label is constant on the last time window of every
  box (H-label of L2). A box test supplies it where one pair is the
  strict global minimum. Not re-proved.
* J6. The tail alternative (iv) is not a finite check. It is a named
  hypothesis, supplied by M0 and class C (floor on a tail).

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `leaves/README.md` | read |
| `t1-invariant-set-induction.md` | read in full (Theorem A, sections 1 to 4) |
| `t1-hypothesis-ledger.md` | read in full (Lemma 2, rows, sections 4 to 6) |
| `r2-g4-ledger-L1-validated-return-enclosure.md` | header, joins, list of theorems read. Not re-proved. |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` | sections 1 to 7 read |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | header and section 1 read |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | section 3 read (Claim A) |
| `s2-exit-margin-lipschitz.md` | only as quoted in the L2 leaf |
| Liouville, Poincare return map, invariance of domain | **not read**, textbook, used in section 6 only |

No float run. No outside paper.

## 1. The statement as given, and what is ill-posed

The task says: a family I is an *invariant admitted set* if (i) I is
inside A_u for one u > 0, (ii) F maps I into I whenever the orbit
returns, (iii) the orbit of x starts in I, (iv) every orbit in I returns,
or the non-return case is covered by R and Z.

Problems.

* **(P1) "F(I) inside I whenever the orbit returns" is not a property
  that can be checked by enclosure for the points that do not return.**
  An enclosure of F on a box B only speaks if the return is certified on
  all of B. So the certificate must say, per box, either "returns, and
  lands in I" or "tail". Section 2 puts this in the definition.
* **(P2) Part (iv) is not a finite check.** A tail (an infinite compact
  leg with no next launch) has no finite-time proof. It is the class Z
  and class C content (`M0.RADIUS_ALL_TIME`, `S2.FLOOR_TAIL`). I keep (iv)
  as a hypothesis and say so.
* **(P3) K1 and K2 are not in the repo.** Working definitions:
  * **K1** is the set of constants that make the exit margin and the
    trip map computable on a ball: the Lipschitz constants L_a of the
    margin vector mu (`s2-exit-margin-lipschitz`, as used in L2), the
    bound F_max on the vector field, and the transversality rate tau of
    the section function (L2, section 3).
  * **K2** is the common margin: there is u > 0 with mu(y_k) >= u at
    every launch y_k of the orbit of x (this is `M1.MARGIN_COMMON`).
    With K3 (diameter bound gives turn margin) it is equivalent to one
    bound on the diameter, for the turn margins.
* **(P4) The word "decidable" in the title.** Section 6 shows that, with
  strict enclosure and no tails, the check is decidable but never accepts.
  So "the closure is decidable" is true as a statement about the check
  and empty as a statement about orbits that return for ever.
* **(P5) The initial state is not on the section.** x is a rational
  start, maybe inside S. "The orbit of x starts in I" must mean that a
  first finite segment from x reaches a launch state in I. I handle it
  by a pre-trip certificate (section 2, item C0).

## 2. Definitions

Fix masses, G = 1, E < 0, d > 0. Section: for a far-body label k,
rho_k(z) = |Y_k| - S, Sigma_k = {rho_k = 0}, outward where Y . V > 0.
Write Sigma' for the disjoint union over k of the outward part of
Sigma_k intersected with the energy surface {E(z) = E}. A point of
Sigma' is a *launch state*. The margin vector mu and the admitted set
A_u = {z in Sigma' : mu(z) >= u} are as in L2, section 2 (my reading
H-A, kept).

**The trip map.** For a launch state y, F(y) is the state at the first
t > 0 with rho(z(t)) = 0 and outward, if it exists. The trip time is
tau(y) = that t. F is defined on a set Dom(F). F is injective: the
previous outward crossing of an orbit is unique.

**Certificate.** A finite list C = (C0; C1, ..., Cn):

* **C0 (pre-trip).** A box B_0 = {x} (exact) and a tube enclosure over a
  window [0, T_0], giving a ball K_0 around a rational centre, radius
  r_0, with: all gaps on the tube at least d, and the true first launch
  state of x lies in K_0 and in A_u, and K_0 is inside the interior of
  the union of the C_i boxes below, in the sense of item C3.
* **C_i (one box).** A closed rational box B_i of phase space with a
  far-body label k_i, a window pattern, and:
  * **C1 (the tube).** An L1 tube enclosure for the flow of every point
    of B_i over a time interval [0, T_i], with all gaps at least d on
    the tube and diameter at most D_i. (L1, Theorem 2: soundness.)
  * **C2 (the return).** A subdivision of [0, T_i] into windows of four
    kinds, each certified by interval arithmetic on the tube. P: rho > 0.
    N: rho < 0. U: rho' >= tau_i > 0 and rho changes sign. D: rho' <=
    -tau_i. The order is P, D, N, U, with the first window P starting at
    t = 0 on B_i intersect Sigma' and rho' >= tau_i there. Then every
    z in B_i intersect Sigma' has exactly one crossing in the U window,
    outward, and it is the first outward crossing after t = 0. The U
    window gives t_lo,i, t_hi,i with t_lo,i > 0. Then L2 Theorem 2
    gives a rational centre c_i' and radius r_i with F(z) in the closed
    ball B(c_i', r_i) for every z in B_i intersect Sigma'.
  * **C3 (the landing).** The closed ball B(c_i', r_i) lies in the union
    of the boxes B_j, and mu(c_i') - L_i r_i >= u. The first is decided by
    exact rational subdivision of boxes. The label at the exit is read
    from the ball by the box test of L4 part (I), and the box that
    receives the ball must have that label.
  * **C4 (tail alternative).** A box may instead be marked *tail*, with
    no C2 and C3, and a proof of two statements for every orbit through it:
    no further outward crossing, and floor d and diameter D_i for all
    time. This is hypothesis (iv), from M0 and class C. Not a finite check.

The set of the certificate is

    I(C) = { z in Sigma' : z in some B_i, mu(z) >= u },

and I_ret, I_tail are the parts in returning and tail boxes (a point in
both kinds of box is resolved by rule: returning box first; then the
certificate must be consistent, which is a finite check on overlaps).

**Accept.** V_S accepts x with C when C0 to C3 pass in exact rational
arithmetic (C4 only by hypothesis).

**Robust accept.** The same, with the ball inside the interior of the
union of boxes and mu(c_i') - L_i r_i > u (strict).

## 3. Theorem 1 (the reduction)

**Theorem 1.** Assume V_S accepts x with C. Assume the soundness of L1,
L2 and L4 as those leaves state them (J2, J3), and K1 as in P3. Let
d* = d, tau0 = min_i t_lo,i, D = max_i D_i, over the returning boxes. Then
for every y in I_ret:

1. y is in Dom(F), tau(y) >= tau0 and tau(y) <= max_i t_hi,i.
2. The flow of y exists on [0, tau(y)], with all gaps at least d and all
   pair distances at most D.
3. F(y) is in I(C), in particular mu(F(y)) >= u.
4. The pair label of F(y) is the one the receiving box carries.

Hence the hypotheses (b), (b2), (c), (d) of
`t1-invariant-set-induction` hold with K = I_ret union I_tail, tau0, u0 =
u, D(.) the constant D, and (a) holds by C0 on the rational x.

**Theorem 2 (the four rows, every trip).** Under the same assumptions,
let y_0 be the launch of C0 and y_{k+1} = F(y_k). Then for every trip
index k, as long as y_k is in I_ret:

* **S2.NEXT_LAUNCH:** y_{k+1} exists and is an admitted launch,
* **M1.REENTRY_LAUNCH:** the same state, read as the launch after the
  re-entry crossing of trip k (the re-entry crossing is the D window),
* **M1.MARGIN_COMMON:** mu(y_k) >= u > 0 for all k, one u, and the
  floor d and diameter D are one set of constants,
* **M1.TRIP:** every trip has floor d, diameter at most D, and turn
  margin at least u* = 104 B_min / (441 D) whenever its turn radius is
  at least S1 (K3, Claim A, with D_max = D).

If y_k is in I_tail for some k, the orbit has a last trip, floor d and
diameter D for ever after it (C4). The orbit exists for all t >= 0 with
NOHIT(d) and diameter at most D, by Theorem A of the induction leaf with
K = I.

### Proof of Theorem 1

Take y in I_ret, in box B_i. Because y is in Sigma' and in B_i, it is
in B_i intersect Sigma'.

*Item 1 and 2.* C1 and L1 Theorem 2 (soundness for every T): the true
orbit of y lies in the tube on [0, T_i]. All gaps on the tube are at
least d, so the orbit has no collision there, and the flow of y exists on
the window by continuation in a compact set (the textbook step named
`sorry` in L2, Lemma A). The diameter bound D_i is read off the tube.
C2: the window pattern P, D, N, U and the transversality rate tau_i
make rho strictly monotone on the first window (rho(0) = 0, rho' >=
tau_i, so rho > 0 after 0 on P), and on D, N, U by the sign tests. So
the zero set of rho on [0, T_i] is {0} and one point t* in the U window.
At t* the crossing is outward, by rho' >= tau_i on U. So t* = tau(y),
the first return, and t_lo,i <= t* <= t_hi,i, so tau(y) >= tau0.

*Item 3.* L2 Theorem 2 with centre c_i', radius r_i: the true state
F(y) = z(t*) lies in B(c_i', r_i). By C3 it lies in some B_j, and by the
Lipschitz bound (K1, box lemma of the Lipschitz leaf, used as in L2
part 3), mu(F(y)) >= mu(c_i') - L_i r_i >= u. F(y) is on Sigma' (the
energy is conserved, and rho = 0 at t*). So F(y) is in I(C).

*Item 4.* The label at the exit is read from B(c_i', r_i) by L4 (I). It is
the label the receiving box has (C3). Where the ball meets an equidistance
set the box test says "undecided" and the certificate is rejected.
This is how the "pair at the next launch" of L4 (II) is delivered here:
not by a bound on B alone at the re-entry, but by the whole tube over the
compact phase.

*The constants.* The cover is finite. A minimum over finitely many
positive numbers is positive. So tau0 > 0, d is one number, D one
number, u one number. No Zeno phenomenon (b2) and no drift of the margin
(K) can occur, since nothing is summed: each trip is certified from its
box, not from the previous trip's error. QED.

### Proof of Theorem 2

By induction on k. Claim P(k): y_k is a launch state in I(C), and the
orbit of x exists on [0, t_k] with gaps at least d, where t_0 = time of
the first launch and t_{k+1} = t_k + tau(y_k).

Base. C0 gives y_0 in A_u in a box, and the segment from x with gaps at
least d (L1 tube from the exact point, L2 for the crossing).
Step. Theorem 1 items 1 to 3 for y_k in I_ret. Then y_{k+1} is in I(C)
and the flow, by the group law, continues the orbit of x on
[t_k, t_{k+1}] with gaps at least d. If y_{k+1} is in a tail box, stop
(C4). Otherwise continue.
Covering all time: t_k >= k tau0 (the program shows this with
`repeats`: `the_trips_of_one_certificate_cover_all_time`). So the trips
cover [0, infinity) when there are infinitely many, and a last tail trip
covers the rest. This is Theorem A of the induction leaf, sections 3.2 and
3.3. The four rows are the statements of item 1 to 4 for every k.
M1.TRIP, turn margin: K3 Claim A needs a turn radius at most D_max; here
D_max = D. QED.

### How this closes the ledger rows at once (Lemma 2 of the ledger)

Lemma 2 of `t1-hypothesis-ledger` says: if the hypotheses of the proof
h_1, ..., h_m are each CHK on x, then S+(V) follows. Each row of the
four is an infinite family h^(k), k = 0, 1, .... Theorem 2 shows that all
members hold once C is accepted. So "CHK on x" for the family means: C is
a valid certificate for x. That is one finite object, so the four rows
(two of class L, two of class K) become one check. This is the induction
over an infinite chain: the order of the proof is the order of k, and each
step uses only the earlier ones and the box data.

What it does not close: `M2.FINITE_CHANGES` (pair changes are inside a trip
here, handled by the tube, but their count per trip is only checked
for the trips of C), `R.TRIP` and `R.FLOOR_UNIFORM` (the outward leg is
inside C2 for returning boxes only), `M0.RADIUS_ALL_TIME` and the C rows
on tails (C4). They are not claimed.

## 4. Which hypothesis supplies what

| Hypothesis of Theorem 1 | Supplied by | Used for |
| --- | --- | --- |
| Soundness of the tube for every point of B_i | **L1** Theorem 2 | gaps >= d, the diameter D_i, the orbit exists on the window |
| The enclosure of F(y) (crossing time, radius r_i) | **L2** Theorem 2 | F(y) in B(c_i', r_i) and exactly one first outward crossing |
| Label of the receiving box | **L4** part (I) (and `s2-hysteresis-dwell-time`) | the Jacobi variables of the next trip (item 4) |
| Margin loss from centre to the exact state | **K1** (Lipschitz constants, `s2-exit-margin-lipschitz`) | item 3: mu(F(y)) >= mu(c_i') - L_i r_i |
| One u > 0 along the orbit | **K2** (as defined here) | (i) I inside A_u; Proposition 3 below |
| Turn margin from the diameter | **K3** Claim A | `M1.TRIP` at turns |
| Tail boxes | M0 (confinement), class C (floor), **not L1, L2, L4** | (iv) |
| Least trip time, one d, one D | finiteness of the cover | (b), (b2), (c) of the induction |

**The Lipschitz constants used.** L2 takes L_j on the ball K = B(c', r)
from the box lemma, with inputs d, Delta (diameter bound on the ball),
velocity bounds V_ab, the masses. K1 is these constants. Its dependence is
the same on every box, so max over the n boxes is a finite number.

**What K2 is for.** It is not an input to the check. It is the *necessary
condition* for I to exist (Proposition 3), and the check C3 (mu >= u)
is its certificate on the boxes. So K2 enters as the choice of u.

## 5. Proposition 3: if K2 fails, no I exists

**Proposition 3.** Let x have the launches y_0, y_1, ... (finitely or
infinitely many) of its true orbit, and suppose K2 fails: for every
u > 0 there is k with mu(y_k) < u (so inf_k mu(y_k) = 0, which needs an
infinite chain). Then there is no family I with (i), (ii), (iii) and the
returning alternative: no accepted certificate exists.

*Proof.* Suppose I satisfies (i) to (iii) with margin u > 0. By (iii)
y_0 is in I. By (ii) and induction F(y_k) = y_{k+1} is in I as long as
the orbit returns. By (i) mu(y_k) >= u for all those k. So inf >= u > 0,
contradicting K2 failing. If the orbit has only finitely many returns
then inf over a finite set of positive numbers is positive, contrary to
the failing. QED.

This is a necessary condition, not a trade: the orbit with u_n -> 0 along
a subsequence (the O side, Theorem B of the induction leaf) cannot be
certified by any invariant set with a margin. It needs the other kind of
witness (class W). Conversely K2 holding for the orbit gives I_orbit =
{y_k} inside A_u and F-invariant, but without a finite description. That
is T3, not claimed.

Also if K2 holds only with u(x) unknown, the certificate must pick u. A
too large u makes C3 fail at the first box, so V_S rejects. A search over
u in a decreasing rational sequence is the dovetail of T2.

## 6. The negative result: robust finite invariance never accepts

**Proposition N.** Let Sigma' be as in section 2, with the induced flux
measure nu (smooth, positive on open sets). Let F be the first-return
map on its domain U (open in Sigma'). Let I be a nonempty compact subset
of U such that F(I) lies in the interior of I, relative to Sigma'. Then
the interior of I is a nonempty compact open subset of Sigma'. Every
component of Sigma' that it meets is compact.

*Proof (hand; J4).* F is injective on U (section 2) and keeps nu
(Liouville: the flow keeps the volume of the phase space, so a first
return map keeps the flux measure on a transversal section). F is C^1 and
a local diffeomorphism by the transversal crossing (implicit function
theorem; the C2 slope bound gives the transversality). So nu(F(A)) =
nu(A) for Borel A in U. I is compact so nu(I) is finite. Then
nu(F(I)) = nu(I). F(I) is compact and inside int I. The set
W = int I minus F(I) is open and has nu(W) <= nu(I) - nu(F(I)) = 0. An
open set of measure zero is empty. So int I = F(I), which is compact,
hence closed, and open. A nonempty compact open set of a manifold is a
finite union of compact components. QED. The program shows only the
bookkeeping `volume_preservation_leaves_no_room_for_a_strict_image`.

**Lemma N2 (no compact component; hand, J4).** Every component of Sigma'
is noncompact. Take a launch state and shrink the pair separation q while
raising the relative speed |u| so that the pair energy, hence the total
energy, stays the same. Keep Y, V fixed. The path stays in Sigma' (the
section and outward conditions only involve Y, V), the gaps stay positive,
and the pair gap goes to 0. A component that contains a path leaving
every compact subset of {gaps > 0} is noncompact.

**Corollary N3 (the finite check never robustly accepts, when all boxes
return).** If every box of C is a returning box, then no robust accept is
possible for any C with I(C) nonempty.

*Proof.* Robust accept gives F(I) in int I (the ball in the interior of
the union of boxes, strict margin, and mu continuous). I(C) is compact:
the boxes are bounded, gaps at least d on the tube keep it away from
collision, and {mu >= u} is closed. By Proposition N the interior of I
is compact and open, so a union of components, contradicting Lemma N2.
(Hand join: the label is constant on each box's window, so on a
neighbourhood of I the map F is the Poincare map of the smooth flow.)
QED.

**What survives.**

* A robust accept needs a positive-volume absorbing part: tail boxes
  (C4). F(I_ret) in int I is then consistent: the volume of I_tail fills
  the gap. So a robust certificate can cover orbits with a last trip.
  It can cover orbits with infinitely many returns only if they sit in
  a returning part that is eventually mapped into tail boxes on the
  rest of the neighbourhood, or into themselves on a set of measure
  zero. The first does not give an invariant set for the infinite
  orbit; the orbit lies in a measure-zero set inside I.
* A **non-robust** accept (images touching the boundary, nonstrict
  inequalities) is not excluded by Proposition N. But it needs F(boundary
  of I) in boundary of I. An enclosure ball of positive radius around a
  point of the boundary of I is not inside I, unless the boundary is
  mapped into a sphere or a face exactly. By invariance of domain a
  boundary piece of full dimension cannot map into a lower-dimensional
  set. So a non-robust accept holds only for an I whose boundary is
  invariant by an *exact* mechanism (a first integral, a symmetry, an
  invariant manifold), not for a box-union with enclosures. I do not
  claim this as a theorem: the step "the boundary piece has full
  dimension" is not shown for a general union of boxes (hand join).
* Any analytic proof of an invariant set that is robust and compact in
  Sigma' is excluded by Proposition N too. It is not a defect of the
  enclosure method. So the invariant sets that K can produce (the sets
  H aims at: a band between two invariant curves) must be tight at
  their boundary, as an invariant circle is. This matches the known shape
  of area preserving maps: no trapping region.

So the finite check is the right *shape* of V_S (it is a finite certificate
that is sound), but the part that matters, the infinite chain, can be
covered by it only with the exactness that only the dynamics of K can
supply. This is the corrected statement.

## 7. Corrected statement

**K5 (corrected).** Let C be a finite certificate as in section 2, with
exact rational checks C0 to C3 passing and tail boxes C4 granted by M0 and
class C. Then:

1. (Theorem 2) the four rows hold on x for every trip index, and the
   induction leaf's hypotheses (a), (b), (b2), (c), (d) hold with one d,
   tau0, u, D; the orbit of x exists for all time, with NOHIT and
   diameter at most D.
2. (Proposition 3) if K2 fails for x, no such C exists.
3. (Corollary N3) if all boxes of C return, C cannot satisfy the robust
   inclusion; a robust C must contain tail boxes. So a finite
   enclosure certificate alone cannot close class K for an orbit with
   infinitely many returns. It closes class L and class K for the trips
   of the certificate when the tail is covered, and the infinite part of
   K needs a tight analytic invariant.

The first two are shown (with hand joins J2 to J5). The last is shown by
Proposition N (hand, J4).

## 8. What is not shown, and the smaller statements

* **S-tail.** (C4): for a box of a tail, no outward crossing and a floor
  d and a diameter D for all time. This is Z and C. Open.
* **S-exact.** A finite certificate of a non-robust invariant set
  that is tight on its boundary: which exact mechanisms (first integrals,
  symmetries) make this possible and what the check is. Open. It is the
  honest form of "decidable invariant set closure".
* **S-label.** H-label on the last window of every box: a proof that
  the hysteresis label is constant. Used as J5.
* **S-nbhd.** That I(C) with a rational x in it has an F-image
  enclosure that avoids undecided equidistance sets. This is a7 reading
  (b), with the boundary starts undecided.
* **T3.** Existence of C for every input: not claimed.
* A float run is not used anywhere.

## 9. Checks

`uv run chemlean three_bodies/leaves/r2-g4-ledger-K5-invariant-set-closure-decidable.chem.py`
runs: 8 theorems, 6 on assumptions, 2 on named `sorry` (`--sorries`:
`the_dynamics_of_a_trip_is_the_flow` for Theorem 1 and 2,
`the_poincare_map_keeps_flux_volume_and_the_section_has_no_compact_component`
for Proposition N and Lemma N2). The program shows the arithmetic: a least
trip time and a common margin from a finite cover, the margin step
mnext >= u, the cover of time (T_n >= n tau0), the chain of margins, and the
volume bookkeeping of Proposition N.
