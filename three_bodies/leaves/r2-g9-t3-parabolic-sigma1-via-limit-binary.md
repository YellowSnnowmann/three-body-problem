# r2-g9-t3: a Sigma_1 presentation of P through the limit binary

Serves g9-t3 (node T3, kind new-math). Program:
[r2-g9-t3-parabolic-sigma1-via-limit-binary.totum.py](r2-g9-t3-parabolic-sigma1-via-limit-binary.totum.py)
(8 theorems, 5 checked outright, 3 named sorries: J1, N16, Noetherian chain).

## Status

**reduced, with part of the claim refuted as posed.** Three things are shown.

1. The candidate "R >= b closed and R' >= 0 is forward invariant" is **false** (section 2).
   The true maximal trap is C*_b, the set of states with R >= b for all later time. It is not
   given by a finite inequality system.
2. Every certificate whose accepting set is open (a box, a strict inequality system) and whose
   conclusion is "R >= b for all t >= T" misses every point of P (Theorem B). So P has no
   Sigma_1 certificate of the "validated box plus comparison" type, with or without an open
   box in the final step.
3. "Limit speed exactly zero" has an exact Pi_1 description: the closed corridor set Z_b
   (Theorem C). A barrier with a polynomial function L through a P state exists only if L
   vanishes on the whole future orbit (Theorem E). That turns the barrier question into the
   sublemma L5' of t2, in a sharper form (Question Q below). It is not settled here.

Not proved: whether a rational polynomial barrier exists (Q). So the answer to the task's last
question is: **a barrier of the usual strict kind cannot exist. A barrier through an exact
equality can exist only as an invariant algebraic variety, which is L5'.**

## Joins by reading, and sources

* Note 5 section 4 (Theorem 6, the claim "only if / if" with R'' <= -M/(4R^2)): **read.** Used
  for the bound J1 below. Its proof is a hand proof.
* t2-finite-checkability-of-witnesses, Theorems 5, 7, 8 and sections 4, 5: **read.**
* p1-zero-speed-iff-gap-zero, sections 1, 3, 4: **read** (the first part). It rests on notes 15, 16.
* Note 16, sections 1 and 2: **read.** Its header says it is a hand proof that needs review.
* p2-equality-is-stable-manifold: **read the status and joins only.** Used once, as a remark.
* Note 15: **not read**; only its bounds as quoted in p1 and note 5.
* Q_P and Q_T (McGehee, Robinson, Baldoma-Fontich-Martin, Guardia-Martin-Paradela-Seara):
  **quoted, not read.** Used only in remarks that say so. Theorems A to E do not use them.
* J1. On states with r_p <= a, R_p >= b >= max(4a, 10 h^2/M), the radial equation obeys
  R'' <= -M/(4R^2). Hand proof of note 5 section 4. The constants are checked in the program;
  the tidal and spin bounds behind them are not.
* J15. R'' >= -2/R^2 on the same states (note 15, quoted via p1). Not checked.
* PERS. On those states r_p <= a persists while R_p >= b (note 15, quoted via p1).
* FAM. Every state with R > b >= S0 on a trajectory under study has its inner state in the
  compact family of note 16, with outer angular part bounded. Not checked by any program.
* N16. Note 16 sections 1, 2: for S >= S0 and data in the family there is one v* such that, with
  all other data fixed, v < v* turns and re-enters (R reaches b again), v = v* gives R -> infinity
  with R' -> 0, v > v* escapes with positive speed. Energy is allowed to vary with v.
* CONT. Continuous dependence of the flow on the start for a finite time (no hit).
* NOHIT, E < 0, NOPOS are standing hypotheses where stated.
* No float run is used.

## 0. Setting and notation

Masses positive, G = 1, E < 0 (an open condition on the phase space Omega), NOHIT. Fix a pair p
and write r = r_p, R = R_p. Let a = P/e as in note 5 and let h bound the outer angular momentum.
Fix b >= max(4a, 10 h^2/M, S0). "Region G_b" means r <= a and R >= b.
Phi_t is the flow. Work in the full phase space Omega with E < 0, not on one energy level
(the dichotomy N16 moves the energy; the level version is Remark 7.1).

Define

* C*_b = { x in G_b : R(Phi_t x) >= b for all t >= 0 }. It is closed in G_b (it is an
  intersection of the closed sets Phi_{-t}{R >= b}) and forward invariant.
* Corridor U_b = { x in G_b : R' >= 0, R'^2 <= 4/R }.
* Fast set F_b = { x in G_b : R' > 0, R'^2 > 4/R }.
* Z_b = { x in C*_b : R'(Phi_t x)^2 <= 4/R(Phi_t x) for all t >= 0 }
  = the intersection over t >= 0 of Phi_{-t}(U_b), taken inside C*_b.

## 1. The radial facts (Lemma 1)

**Lemma 1 (J1 and J15 given).**

(a) The constants. For R >= 4a: (R - a) R^2 >= 0.38 (R + a)^3. For R >= 10 h^2/M the spin push
h^2/R^3 is at most 0.1 M/R^2. So -0.38 M/R^2 + h^2/R^3 <= -M/(4R^2). Checked in the program
(`the_pull_of_the_third_body_is_at_least_038_over_R_squared`,
`the_spin_push_is_small_beside_the_pull`). The bound R'' <= -M/(4R^2) itself is J1 (sorry).

(b) Let x be in G_b with R'(x) < 0 and suppose the orbit stays in G_b while R >= b. Then R''
< 0 along it, so R' <= R'(x) = -w < 0 and R(t) <= R(x) - w t, which is <= b once
t >= (R(x) - b)/w. So the orbit leaves {R >= b}. (Checked: `a_receding_R_falls_to_b_in_finite_time`.)

(c) Let x be in C*_b. Then R'(Phi_t x) > 0 for all t >= 0, R is strictly increasing,
R -> infinity, and R' decreases to a limit c >= 0.

Proof of (c). On C*_b the orbit stays in G_b (PERS), so R'' <= -M/(4R^2) < 0. If R'(Phi_s x) <= 0
for some s, then for t > s the derivative is strictly negative (R'' < 0), and (b) forces R below
b. So R' > 0 always. R is increasing and R' is decreasing, with a limit c >= 0. If R stayed bounded
by R_inf, then R'' <= -M/(4 R_inf^2) for all t, so R' -> minus infinity, contradiction. So
R -> infinity. QED

(d) The quantity Phi = R'^2 - 4/R has derivative 2R'(R'' + 2/R^2) (checked:
`the_fast_escape_quantity_has_this_derivative`), so under J15 and R' > 0 it is non-decreasing.
So F_b is forward invariant, and every orbit from F_b has limit speed c with c^2 >= Phi(start) > 0.

(e) Hence C*_b splits as

    C*_b = O_b  union  Z_b,

where O_b is the set of x in C*_b whose orbit meets F_b at some time (those with c > 0), and
Z_b is the rest. For x in C*_b with c > 0, the quantity Phi tends to c^2 > 0, so Phi > 0 at a
finite time: the orbit meets F_b. For c = 0, Phi <= 0 for all t, because Phi is non-decreasing
with limit 0, so R'^2 <= 4/R always: x is in Z_b. Conversely a point of Z_b has c = 0. So
Z_b = { x in C*_b : c = 0 } = the zero-speed escapes with R >= b throughout.

## 2. The first candidate is false

**Claim as posed.** "{R >= b, R' >= 0} is forward invariant".

**False.** Take the inner pair on a Kepler ellipse of size at most a, the third body at distance
R >= b at rest relative to the pair, and E < 0 (possible: the outer kinetic term is zero and the
outer potential is negative). Then R' = 0 and R'' < 0 by J1, so R' < 0 immediately after.
So the state is in the set and leaves it. Every orbit of kind B or O that makes an outward turn at
R_max >= b passes through such a state.

**Corrected statement.** The maximal forward-invariant subset of {R >= b, R' >= 0} in G_b is
C*_b (Lemma 1(c) shows C*_b is inside {R' > 0}). C*_b is closed, but it is the intersection over
all future times, so no finite inequality system names it. Its two parts are O_b (positive
limit speed; a union of open sets, see Theorem A) and Z_b (the speed-zero orbits). So the
sentence "it traps only escaping orbits of positive speed, and the speed-zero ones are exactly
its boundary orbits" becomes Theorems A and C below, under N16.

## 3. The positive-speed part is open and nonempty-interior

**Theorem A.** Under J1, J15, PERS and CONT, O_b minus the points with R = b contains an open
set of Omega. In particular the set of states from which the closed inequality system
(r <= a, R >= b for all t, and the barrier R'^2 >= 4/R, R' >= 0) forces escape has nonempty
interior.

Proof. F_b is open (strict inequalities) and forward invariant by Lemma 1(d) and PERS, and is
nonempty (the example of section 2 with R' large enough and E < 0 still: add speed to the third
body, keeping E < 0, which is open). F_b is inside C*_b: every orbit from F_b stays in G_b
and, with R' > 0 and the monotone Phi, never loses R >= b. For fixed t, Phi_{-t}(F_b) intersected
with {R > b on [0,t]} is open by CONT. These are the sets O_b. QED

So the answer to "does the set where the inequality system forces escape have nonempty
interior": **yes**, and it is the positive-speed part.

## 4. Open certificates miss P (Theorem B)

A *finite-checkable acceptance rule* with an *open acceptance set* means: a set S in Omega, open,
such that every x in S satisfies "R(Phi_t x) >= b for all t >= T", where T and b are part of the
witness and fixed on S. A validated enclosure on [0,T] over a full box plus a strict inequality
system gives such an S.

**Theorem B.** Assume N16, FAM, CONT, NOHIT. Let x be in Z_b with R(x) > b (so x is the tail of a
zero-speed escape). Then no open set S containing x has the property "R >= b for all t >= T"
for any fixed T, b.

Proof. Let T be given. Let s = R(Phi_T x) > b, and put x_T = Phi_T x. By Lemma 1(c) and
p1 section 3, x_T is in Z_b, with R' = v*(x_T), the critical speed for its section S = s and its
data (FAM, N16, uniqueness at every S: p1 section 3 item 3). For delta > 0 let y_delta be x_T
with R' replaced by v* - delta, all other data the same. N16: y_delta turns and re-enters; by Lemma 1(b) its R falls to b at a finite time tau(delta) > 0.
As delta -> 0, y_delta -> x_T. By CONT, z_delta = Phi_{-T}(y_delta) -> x, so z_delta is in S for
small delta. The orbit of z_delta has R <= b at time T + tau(delta) >= T, so "R >= b for all
t >= T" fails on a point of S. So S is not an accepted set. QED

Note. Nothing here uses the resolution-time bound of note 16 (1). Only finiteness of tau(delta) is used.

Corollary B.1 (the answer to "Sigma_1 without an open box"). Let a rule accept a start by (i) a
finite validated enclosure of Phi on [0,T] over a box B and (ii) a closed condition on the
enclosed endpoint set, such that the rule implies R >= b for all later time on all of B. If B
has nonempty interior in Omega and Phi_T(x) is in the interior of B, then x is not in Z_b
(Theorem B). So P (whose tails are Z_b) is not accepted. The same is true when the closed
condition is replaced by a closed invariant set C with C inside C*_b: see Theorem E for what
the closed set must look like.

For the escape claim of note 5, "R -> infinity with any speed", the open part O_b is accepted
by Theorem A. The obstruction is the zero-speed part only.

## 5. Zero speed is Pi_1, not Sigma_1 (Theorem C)

**Theorem C.** Under Lemma 1: Z_b = the set of x in G_b such that for all t >= 0,
R(Phi_t x) >= b and 0 <= R'(Phi_t x)^2 <= 4/R(Phi_t x) hold. This is a closed set. Under N16
and FAM, **every point of Z_b with R > b is a boundary point of C*_b**, and the speed-zero
part is exactly

    Z_b  intersect  {R > b}  =  boundary of C*_b  intersect  {R > b}.

Proof. First line: Lemma 1(e) (for x with all later R'^2 <= 4/R, limit speed is zero because
R -> infinity; if R stayed bounded then R is below b eventually or ...: the condition
R >= b for all t is part of the set). The set is an intersection of the closed sets
Phi_{-t}{ R >= b, R'^2 <= 4/R, R' >= 0 }, so it is closed.

Boundary: let x be in Z_b with R(x) > b. The points x_delta = x with R' replaced by R' - delta
turn by N16 (x is critical at its own section by p1 section 3 item 3), so x_delta is not in C*_b,
and x_delta -> x. So x is in the boundary of C*_b. Conversely let x be in the boundary of C*_b
with R > b. C*_b is closed, so x is in C*_b, hence in O_b or Z_b. O_b is a union of open sets
inside C*_b (Theorem A, since R(x) > b, the open set contains x), so x is an interior point.
Hence x is in Z_b. QED

So "the speed-zero ones are exactly the boundary orbits" holds as a theorem, for R > b. The
phrase "a certificate that x has limit speed exactly zero" means placing x on the boundary of
C*_b, and the form of that statement is a closed set: ordinary Pi_1.

**Corollary C.1 (complexity, with no new claim for rational data).** For a rational start x
without access to exact flow values: "x has escape with positive speed" is Sigma_1 (find a time
and a validated enclosure with R' ^2 > 4/R and R >= b in G_b, then Lemma 1(d)). "x has escape
with zero speed" is Sigma_2 as "there is a crossing time T with Phi_T x in Z_b", with Pi_1
inside. Theorem B shows the Sigma_2 form cannot be made Sigma_1 by an open validated enclosure.
For rational x nothing prevents some other, non-validated, Sigma_1 description (for example an
exact algebraic one); that is Theorem E.

## 6. A barrier through x (Theorem E)

A *barrier certificate* here is a continuous function L on a neighbourhood, with D = {L <= 0},
such that (i) x is in D, (ii) D is in G_b and D is forward invariant, (iii) D is inside C*_b.
(Prajna-style: L' <= 0 on {L = 0} gives (ii) for nice L; the next theorem needs only (ii).)

**Theorem E.** Assume N16 and FAM. If x is in Z_b with R(x) > b and a barrier L for x exists
with D = {L <= 0}, then L(Phi_t x) = 0 for every t >= 0. In particular L(x) = 0, and
**no strict inequality L(x) < 0 can certify x**.

Proof. By Theorem C, Phi_t x is in Z_b with R > b for every t >= 0 (Lemma 1(c): R is increasing,
and Z_b is invariant), hence in the boundary of C*_b. Phi_t x is in D (invariance). An interior
point of D is an interior point of C*_b, so Phi_t x is not in the interior of D. Points of D
with L < 0 are interior (L continuous), so L(Phi_t x) = 0. QED

**Corollary E.1 (what rational data can do).** Take L a polynomial or rational function over Q and
x rational, with the vector field X (regularised so that it is polynomial; this multiplies time by
a positive factor and keeps the orbit). Since t -> L(Phi_t x) is real analytic and vanishes, all
Lie derivatives X^k L (x) = 0, k >= 0. The ideals I_k = (L, XL, ..., X^k L) form an ascending chain
in a polynomial ring, which stops (Hilbert basis theorem; named sorry
`the_noetherian_chain_of_lie_derivatives_stops`), at some k0, and then X(I_k0) is contained in I_k0.
So the infinite family of equalities reduces to finitely many exact rational checks
L(x) = XL(x) = ... = X^k0 L(x) = 0, **decidable**, and the variety V = V(I_k0) is an invariant
variety through the whole orbit of x. This is the Darboux device of t2 section 3.

Hence a barrier through x with rational data has a finite exact certificate for the *invariance
and for x on V*. What remains, and what no finite exact check at x gives, is

> **Q (barrier form of L5').** Is there a rational start x in Z_b and a polynomial L over Q,
> with the Lie chain stopping, such that D = {L <= 0} intersected with a neighbourhood of x lies
> inside C*_b?

If D contains a ball around any boundary point it contains states with R' < v* (N16), which
turn. So the V(I_k0) points near x that lie in D must all lie on the escaping side. In t2's
terms this is: V near x inside W^s (L5'), now with D a one-sided region touching Z_b.

**Reading of Q.** If L has non-zero gradient at x, then {L = 0} is a hypersurface through x
and {L <= 0} a one-sided region. Then D is a one-sided region inside C*_b whose boundary
point x is in Z_b. That is geometrically possible (C*_b itself near x is {Delta <= 0},
where Delta = v* - R' is the C^1 function of p2, not shown here). But D must also be forward
invariant, and since Phi_t x stays on {L = 0} for all t (Theorem E), {L = 0} is a hypersurface
that is invariant near the orbit of x. t2 Theorem 7 says that, under Q_P and Q_T (unread),
**no** invariant real algebraic hypersurface carries an open piece inside the stable manifold.
That is not the same statement (here {L = 0} must be inside C*_b only on one side, and may be
only locally invariant along the orbit of x), so Theorem 7 does not close Q. I do not claim it.

## 7. Conclusions and corrected statements

1. **Statement as posed, part 1.** "Exists a witness (T, enclosure, a, b, comparison) such that
   every orbit satisfying the enclosure at T and r <= a, R >= b, E < 0 has R -> infinity."
   *True for the closed condition read as "for all t >= T"*, by Lemma 1(c), but then the
   hypothesis is not a finite check. It is the Sigma_2 form of note 5.
2. **Part 2.** "The set of states from which the inequality system forces escape has nonempty
   interior." True (Theorem A). "If so, then P cannot be certified this way." True for open
   acceptance sets and conclusion R >= b for all t >= T (Theorem B, Corollary B.1).
3. **Part 3.** "R >= b, R' >= 0 forward invariant." False (section 2). Corrected: the maximal
   invariant set is C*_b, with C*_b = O_b union Z_b, and Z_b (speed zero) is exactly the
   boundary of C*_b in R > b (Theorem C).
4. **Part 4.** "Can a barrier to the boundary with a Lyapunov function whose level set contains x
   exist with rational data?" A function L with L(x) < 0 or with strict barrier decrease cannot
   (Theorem E). A function with L = 0 on the whole orbit, i.e. an invariant algebraic
   variety V through x with a one-sided region inside C*_b, can be *verified* by finitely
   many exact rational checks (Corollary E.1) **if it exists**. Whether it exists is Q. So the
   Sigma_1 description of "limit speed exactly zero" of the type "exact algebra at x" is
   equivalent to Q; nothing weaker works.

**Remark 7.1 (the energy level).** All of the above is in the full phase space with E < 0. On one
level M, the proof of Theorem B needs the near-by turning states inside M. This follows from
p2's C^1 function Delta if its gradient along M is non-zero at x (p2 is conditional), or from
t2 Theorem 8 (nowhere density of P in M under Q_P, unread) as: an open subset of M cannot
lie inside A_P. Neither is shown here.

**Sublemmas (strictly smaller, precise).**

* S-J1. R'' <= -M/(4R^2) on G_b (note 5 section 4; arithmetic checked, tidal and spin bounds not).
* S-N16. The dichotomy of note 16 at every S >= S0 with data in the family.
* S-FAM. Orbits in C*_b with R > b stay in the compact family of note 16.
* S-Q. Question Q: a rational barrier through some P start with D inside C*_b.
* S-M. The energy-level version of Theorem B (Remark 7.1).

## 8. What was not done

No hit or collision is treated beyond NOHIT. Q is open. The full tests, ruff and `--sorries` on
`general_theorem.totum.py` were not run, as instructed. No other file was edited.
