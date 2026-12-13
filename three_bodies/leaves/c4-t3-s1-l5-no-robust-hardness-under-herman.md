# c4-t3-s1-l5: no robust hardness under Herman

Serves node T3 of `LEAF_B.md`, hard core 4, strategy S1.
Program: `c4-t3-s1-l5-no-robust-hardness-under-herman.chem.py`
(`uv run chemlean FILE` passes; `--sorries` lists 5 named sorries, 6 theorems rest on them).

**Status: proved-conditional, with four corrections to the statement.**
The core is a lemma (Lemma R, section 3) shown by hand, on Liouville's theorem and on a
hypothesis ADM about the variety (an invariant measure). The reduction theorem (section 5) is
then short. The statement as given is true in the form of section 5, but its wording needs the
corrections of section 6. The main one: "Herman on each invariant variety" is false for some
varieties (a periodic orbit), so the class of varieties must be named.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| J-L. Liouville: the flow keeps the Liouville measure of the level. | textbook, recalled, **not read**. Named sorry. |
| J-ADM. A given invariant variety V has a flow-invariant measure that is positive on open sets and finite on the sets C_S of section 2. | hand, per V. Shown by hand for the energy level (section 2). **Not shown** for any smaller V. |
| J-T. Herman's reparametrised flow has the same orbits and the conclusion carries over. | `c2-m1-c1` section 6 (read). The step "new time tends to infinity" is shown in section 4 (corrected on adversarial review: it no longer uses completeness). Herman's own text: **not read**. |
| J-LS. An injective Borel map sends Borel sets to Borel sets (Lusin-Souslin). | textbook, **not read**. |
| J-K. Kinds B, P, O and the promise set X (E < 0, no hit, no positive-speed escape). | `t3-necessary-semidecidability.md` sections 1 to 3 (read). |
| t2 Theorem 5 and Corollary 3.1 (an accepted start is interior to its kind inside an invariant variety; the smallest such variety is the Zariski hull of the orbit). | read through `r2-g9-t3-bounded-certificate-boundary.md` sections 1 and 6, and the statement in `t2-finite-checkability-of-witnesses.md`. Proofs not re-audited. |
| Theorem 8 of t2 (P has empty interior in M, on Q_P). | statement read. Q_P is a quoted theorem, **not read**. Used only in remarks. |
| `r2-g9-t3-hardness-or-collapse.md` sections 2, 3 (Theorem A, Theorem E, UM). | **read**. |
| Herman, ICM 1998, section 7.3 (the question about the non-wandering set). | **quoted** in `c2-m1-c1` from search snippets. **Not read** by me. Only the name of the question is used. |
| Moore 1990 (Turing machines in generalised shifts); Miranda and Ramos 2026. | **abstracts only, and from memory**. Nothing rests on them. |
| Notes 5 and 27 (program-input hardness by shifts). | read only as summarised in `r2-g9-t3-hardness-or-collapse.md` section 2. Not verified. |

The leaves "l1" and "l2" that the task cites (a B-version and an O-version of the recurrence
lemma) are **not in the tree**. Lemma R below proves both at once, so nothing here waits on them.
No float run is used. Hand joins no program checks: J-L, J-ADM, J-T, J-LS, and that the toys
match the text.

## 1. Setting and definitions

Fix masses, G = 1, and a hit distance d > 0 (part of the problem, as in `general_theorem`).
P is the collision-free phase space with the centre of mass at rest at 0. H the energy, E < 0
a value. `gap(y)` is the least pair distance, `diam(y)` the largest. phi_t is the flow, defined
on an open set D_t.

* **X_d.** The set of y in the level whose orbit exists for all t >= 0 with gap > d always (no hit).
  Write X'_d for the same with gap >= d. X_d is inside X'_d, so the choice of "<" or "<=" in the
  hit convention does not matter below. X'_d is Borel: it is the intersection over rational
  t >= 0 of the sets {y in D_t : gap(phi_t y) >= d} (continuity in t gives all real t).
* **Kinds** on X_d: B (diam bounded), P (diam tends to infinity), O (limsup infinite, liminf
  finite). On X_d with E < 0, these partition the set (J3 of t3; Chazy).
  Key fact: **y in B or O iff liminf of diam is finite**. P is exactly liminf infinite.
* **Variety.** V is a subset of the level, closed in P, flow invariant (phi_t maps V to V where
  defined), with the subspace topology. M denotes the joint level of the known integrals
  (energy, angular momentum, centre of mass), as in t2. The pure energy level is M_E.
* **ADM(V, nu).** nu is a Borel measure on V with: (a) nu of every non-empty open subset of V is
  positive; (b) nu(C_S) < infinity for every S, where C_S = {y in V : diam <= S, gap >= d};
  (c) nu(phi_t(E)) = nu(E) for every Borel E in V inside the domain of phi_t.
  V is **admissible** if some nu has these three. Call 𝒜 a class of admissible varieties
  (each with its nu).
* **Non-wandering in V.** Omega_V = {x in V : for every neighbourhood U of x in V and every T
  there is t > T with phi_t(U) meeting U}. It is closed in V.
* **Herman(V).** Omega_V is nowhere dense in V (equivalently, as Omega_V is closed, has empty
  interior in V). For V = M_E and the reparametrised flow this is the question of Herman's
  section 7.3 as quoted in c2-m1-c1. For V = M it is its Birkhoff form (section 6).
  Herman(𝒜) means Herman(V) for every V in 𝒜. **This is a hypothesis, not a theorem.**
* **Robust.** A start x in X_d is *robust* if there are V in 𝒜 with x in V and a set W open in V
  with x in W inside the kind of x. (An open ball in V of kind B is the usual example.)

## 2. The energy level is admissible (J-ADM, shown by hand)

M_E is a smooth manifold of dimension 11 (spatial) with a smooth positive Liouville density
(F1, F2 of c2-m1-c1; Euler's identity q . grad U = -U). Condition (a) holds. (c) is J-L.
For (b): C_S is closed in M_E, and bounded. Positions are bounded by S (centre of mass at 0,
diam <= S). The kinetic energy is KE = E + U, and U <= u_d := the sum of m_i m_j over pairs, over d,
because gap >= d. With E < 0, KE <= u_d, so momenta are bounded. Gap >= d keeps C_S away from
collisions. So C_S is compact in P, and the density is bounded on it, so nu(C_S) < infinity.
The same bound gives a speed bound (used in section 3):

    every body has |v_i| <= v_max := sqrt(2 u_d / min m_i)   on X'_d.   (1)

The program checks the numbers at the rational Euler start: KE = 1/4, U = 1/2, E = -1/4, and
KE <= u_d = 3/5 for d = 5 (`the_euler_start_has_exact_energy_and_a_kinetic_bound`).

For the joint level M and smaller varieties, (a) to (c) are **not shown** (section 6).

## 3. Lemma R (this is l1 and l2 together)

**Lemma R.** Let V be admissible with measure nu. Let W be a non-empty open subset of V with
W inside X'_d and with liminf of diam along phi_t(y) finite for every y in W. (So W may lie in
B, or in O, or in both.) Then for every non-empty open W' inside W and every T0 there is
n > T0 with phi_n(W') meeting W'. Hence W is inside Omega_V, and Herman(V) fails.

The proof is new compared to `c2-m1-c1`: that lemma needs a compact forward invariant set, which
O never gives (the diameter is unbounded). Here only the returns to a compact set of finite
mass are used.

*Proof.* Put T = phi_1, restricted to X'_d cap V. T maps this set into itself, is injective
(the flow is), continuous, and by (c) keeps nu. Iterates T^n are injective and keep nu.
Images of Borel sets under T^n are Borel (J-LS).

**Step 1. Integer times.** By (1),
|d/dt |q_i - q_j|| <= |v_i| + |v_j| <= 2 v_max, so diam is Lipschitz in t with constant
Lambda := 2 v_max along orbits in X'_d. For y in W' let ell be its liminf over real t. There are
t_k tending to infinity with diam(phi_{t_k} y) < ell + 1; the integers n_k = floor(t_k) have
diam(T^{n_k} y) < ell + 1 + Lambda. So for the integer S above ell + 1 + Lambda,
T^n y lies in C_S for infinitely many n (gap >= d is automatic on X'_d).

**Step 2. A set of positive mass.** Let A_S be the set of y in W' with T^n y in C_S for
infinitely many n. It is Borel. W' is the union of the A_S, S = 1, 2, ..., and nu(W') > 0 by
(a). So some A_S has positive mass. Fix it. Let A_{S,m} = {y in A_S : T^m y in C_S}. Every y in A_S lies in some A_{S,m}, so some
A_{S,m} has positive mass. Put A* = T^m(A_{S,m}). It is Borel, nu(A*) = nu(A_{S,m}) > 0 by (c),
and it lies inside Lam := {z in C_S : T^n z in C_S for infinitely many n}.

**Step 3. First return.** For z in Lam let r(z) >= 1 be the least n with T^n z in C_S, and
R(z) = T^{r(z)} z. Then R(z) is in C_S and visits C_S infinitely often, so R maps Lam to Lam.
*R is injective.* Suppose R(z) = R(z') with r(z) <= r(z'). If equal, T^r is injective, so
z = z'. If r(z) < r(z'), then T^{r(z)} z = T^{r(z')} z' gives z = T^{r(z')-r(z)} z' by
injectivity, and z is in C_S, with 0 < r(z')-r(z) < r(z'). That contradicts the minimality of
r(z'). *R keeps nu.* For Borel E inside Lam, put E_n = {z in E : r(z) = n}, Borel. R(E) is the
disjoint union of the T^n(E_n) (disjoint since R is injective), so nu(R E) = sum of nu(E_n) =
nu(E). Also nu(Lam) <= nu(C_S) < infinity by (b).

**Step 4. Finite Poincare, with large times.** Let E be a Borel set in Lam with nu(E) > 0, and N >= 1.
Put Q = R^N. The sets E, Q E, Q^2 E, ..., Q^J E lie in Lam and each has mass nu(E). Take
(J+1) nu(E) > nu(Lam). Then two of them, Q^i E and Q^j E with i < j, overlap in positive mass
(else the mass of the union would be (J+1) nu(E) > nu(Lam)). By injectivity,
Q^i E cap Q^j E = Q^i(E cap Q^{j-i} E), and Q^i keeps nu, so nu(E cap Q^k E) > 0 for k = j - i >= 1.
Take z' in E cap Q^k E: z' = Q^k z'' with z'' in E. So z'' is in E and R^{Nk} z'' is in E,
with Nk >= N.

**Step 5. Back to W'.** Apply Step 4 to E = A* and N = T0 + 1: there are z'' in A* and K >= T0 + 1
with R^K z'' in A*. The elapsed time is n = sum of r(R^i z'') over i < K, so n >= K > T0.
Write z'' = T^m y with y in A_{S,m}, and R^K z'' = T^n z'' = T^m y' with y' in A_{S,m}.
So T^m(T^n y) = T^m y', and by injectivity of T^m on X'_d cap V, T^n y = y'. Both y and y' are
in W'. So phi_n(W') meets W' with n > T0. As W' was any non-empty open subset of W, every point
of W is non-wandering. QED (hand; the program checks the first-return facts on all 1546 partial
injections of 5 points: `the_first_return_map_is_injective_and_returns`).

**Where each hypothesis is used.** (a): W' has positive mass. (b): Poincare in Step 4.
(c): Steps 2, 3. Compactness of C_S: only through (b). No use of E < 0 beyond (1).
The toy `a_translation_has_a_full_support_invariant_measure_and_no_recurrence` shows that an
invariant full-support measure alone is not enough; the visits to a set of finite mass are
what carry the proof. For kind P, liminf is infinite, Step 1 fails, and the lemma says nothing.

## 4. Herman's flow is a time change

Herman works with H_e = phi_e (H - e), phi_e > 0 smooth on P (J-H of `c4-t3-s1-l1`; his text not
read). On the level, and on any invariant V, its field is phi_e X_H: the same orbits, run at the
rate phi_e. The earlier draft of this section argued "the new flow is complete, so new time tends
to infinity". That does not follow: a complete new flow does not force the old orbit to use all
of new time. It is replaced by a direct bound that needs only phi_e positive and continuous.

In Step 5, fix S as there and let K_S be the set of states with gap >= d and diam <= S + Lambda
on the level. It is compact in P (as in section 2), so phi_max := sup of phi_e over K_S is finite.
Along the orbit from z'' to R^K z'' there are K visits to C_S at distinct integer times t_0 < ...
< t_{K-1}. On each [t_i, t_i + 1] the orbit stays in K_S (diam is Lambda-Lipschitz), where the new
time elapsed is at least 1/phi_max. The intervals are disjoint, so the new time from y to y' is at
least K / phi_max. Choose T0 >= phi_max * T. Then for any new-time bound T there are y in W' and a
new time s > T with Psi_s(y) = y' in W'. So W' is non-wandering for the new flow too. This is J-T
and is what `herman_reparametrisation_keeps_the_conclusion` names. It rests on the form of
Herman's flow, taken from `c2-m1-c1` section 6 and not checked in his text. It uses no
completeness. The measure nu of Lemma R is the one of the old flow; Lemma R never needs one for
the new flow.

## 5. The theorems

**Theorem 1 (no robust start of kind B or O).** Assume Herman(𝒜). Then no start x of kind B or O
is robust.

*Proof.* A robust x of kind B gives V in 𝒜 and W open in V, W inside B, containing x. W lies
in X_d inside X'_d, and every y in W has diam bounded, so liminf finite. Lemma R: W is inside
Omega_V, so Omega_V has interior in V, contradicting Herman(V). Kind O the same (liminf finite). QED

Contrapositive, as a result for T3: **if x of kind B or O is robust for some V in 𝒜, then
Herman(V) is false.** This holds for rational x as for real x. Nothing in Lemma R sees
rationality.

**Corollary 1.1 (certificates, via t2).** Let a verifier of the formats of t2 accept a start x
of kind B or O. By t2 Theorem 5 and Corollary 3.1 x is interior to its kind relative to its
Zariski hull V_x (the smallest invariant variety through x). So if V_x is in 𝒜, Herman(V_x)
fails. Therefore, *under Herman(𝒜), a start x of kind B or O accepted by such a verifier has V_x
not in 𝒜*: either V_x has no admissible measure, or Herman fails on it. In particular if the
orbit of x is Zariski dense in M, then M = V_x, and an accepted x of kind B or O refutes
Herman(M) (when M is admissible). This is the result of the task, read the other way. (The
`c2-m1-c1` Corollary 5.1 is the version for M_E, by Baire.)

**Theorem 2 (l5, no robust hardness).** Assume Herman(𝒜). Let S be a set of integers with S not
empty and not all of the integers (every undecidable set is so). Let K be a union of kinds
(K = B, or P, or O, or two of them). Let f from N to X (any map; rational values and
computability are not used) satisfy: n in S iff f(n) in K. Then **not every f(n) is robust**.
More exactly: for any n in S and n' not in S, at least one of f(n), f(n') is of kind B or O,
and that one is not robust.

*Proof.* Take n in S, n' not in S. Then kind(f(n)) is in K and kind(f(n')) is not in K, so the
two kinds differ. Two different kinds from {B, P, O} cannot both be P, so one is B or O
(`a_point_in_K_and_a_point_outside_K_have_different_kinds_one_of_them_B_or_O` checks all
cases). By Theorem 1 it is not robust. QED

So **if S undecidable reduces to B, P or O with every target robust, Herman(𝒜) is false.**
That is the lemma "c4-t3-s1-l5-no-robust-hardness-under-herman". It needs only *one* robust
target of kind B or O. The hypothesis "every f(n) robust" can be weakened to "f(n) robust at
the n whose kind is B or O".

**What robust-hardness would give back.** A proof of hardness (Sigma_1, Sigma_2, whatever)
whose targets are interior to their kind inside a V of the class would be a negative answer to
Herman's question for V. So it would be a major result on its own.

## 6. Corrections to the statement, and limits

**C1. "Herman on every invariant variety a scheme uses" is false as written.**
The rational Euler start of `r2-g9-t3-bounded-certificate-boundary` (equal masses, gaps 5, 5, 10)
has Zariski hull V_x = a circle: a periodic orbit (a rigid rotation, shown there with the
prover). The circle carries an invariant measure (the time measure), positive on open sets, finite.
So it is admissible. Every point of it is of kind B and open in V_x. And Omega_V = V_x, the
whole circle. So Herman(V_x) is false, trivially (toy: `a_rotation_of_a_finite_circle_is_all_recurrent`).
Any variety on which the flow is integrable-recurrent, such as invariant tori, fails the same way.
So 𝒜 must be a *named class* of varieties on which Herman is believed. Lemma R and Theorem 1
hold for every admissible V; only the step "so Herman(V) fails, a contradiction" needs V in 𝒜.
For V = a periodic orbit there is no contradiction, and the rational Euler start is the example.
The right reading: the starts that robust schemes accept are on **varieties where recurrence is
all of V**: periodic orbits, tori, integrable subsystems, symmetric subsystems with the same
property. This matches what t2 and the o- and p-leaves found.

**C2. "Proper invariant variety" is empty as stated.** Every start lies in the level of the
known integrals (energy, angular momentum, centre of mass), which is a proper variety of
phase space. So "every accepted start lies in a proper invariant Q-variety" is always true. The
content is: V_x is *smaller than the level of the known integrals M*, or M itself fails to be in 𝒜.
Herman's question is for M_E, the energy level. The relevant Herman for a start with V_x = M is for M, the joint
level (a Birkhoff-type form; `c2-m1-c1` section 7, item 2, Albouy et al. Problem 7, quoted). The
two questions are not implied by each other. A point of M_E has a neighbourhood in M_E whose
returns may land on other angular momenta, so interior in M does not give interior in M_E, and the
reverse implication also fails. So Theorem 1 and 2 contradict the **Birkhoff-type** question for M, not
Herman's for M_E, unless the start is robust in M_E. State which one.

**C3. "Undecidable" and "reduction" are idle.** Theorem 2 needs only that S is not empty and not
everything, and that the reduction is a map into the kinds. Computability of f and
undecidability of S are not used. The real statement is Theorem 1: **under Herman(𝒜), no robust start
of kind B or O exists**. The hardness frame only adds the bookkeeping that a reduction must hit both
sides. That is the right fix of the statement: not a theorem about reductions but about the set of
robust points.

**C4. "Nowhere dense targets" should read "empty interior in every V of the class".**
Under Herman(𝒜) the starts of kind B or O have *empty interior in each V of the class*
(Theorem 1, applied to open sets of V of kind B or O). Nowhere dense is not shown for B cup O.
From the proof, almost every point of B cup O (for nu) is recurrent, hence in the closed nowhere dense Omega_V
(a countable-base argument as in c2-m1-c1 step 3, which I do not repeat). So B cup O is inside
(nowhere dense closed set) union (null set), which has empty interior. That is the sharp form:
a hardness proof must land in a set that is nu-null away from Omega_V. "Exact arithmetic
coincidences" is an interpretation of this, not a theorem: nothing here says the target is
algebraic. A wandering point of kind B or O, say a point on a stable manifold of a periodic orbit,
is a null set that is not an arithmetic coincidence.

**C5. Kind P is not covered.** For kind P liminf is infinite and Lemma R fails. Robust P is
not excluded by Herman. On M_E and under Q_P, P has empty interior (t2 Theorem 8, quoted), and on
V of codimension one under Q_P and Q_T as well (t2 Theorem 7). On a V of codimension at least two
lying in the stable set of parabolic infinity it can be open: this is L5' of t2, an open question.
The toy translation shows a full-support invariant measure with escape. So a *robust P target*
is not ruled out. But Theorem 2 does not need it: in a reduction onto K, if K = P, the targets of
n not in S are of kind B or O. If K = B or O, the targets of n in S are. Either way one side
is B or O, and robustness fails there. A reduction whose hard side is P and whose easy side is
B or O must have the easy-side targets non-robust. This is the part of the shape of a hardness
proof that Theorem 2 fixes.

**C6. ADM is the weak point.** Lemma R needs nu. For M_E it is shown (section 2). For the joint
level M (energy, angular momentum, centre of mass) a candidate is the Leray measure
(the volume form) / (dH ^ dL ^ ...), which the flow keeps because H and L are first integrals and the flow keeps
the volume (hand join, `levels_of_first_integrals_are_admissible`). I do not show that C_S has finite
mass for it: near the singular points of the level (collinear and central configurations) the
density may blow up. So Theorem 1 is proved for V = M_E and for any V with ADM, and for M only if that
finiteness holds. A V with a wandering open piece has **no** such nu: if W in V is wandering with
orbits converging into a compact part, then T^n W are disjoint of equal positive mass in a set of
finite mass, impossible. So for the stable manifold of a hyperbolic periodic orbit (every point
of kind B, open in itself, wandering) Lemma R does not apply. Such a V is **not algebraic as far
as anyone knows**, and t2 uses algebraic V only. That an invariant *algebraic* variety of the
three-body field is admissible is **not shown**. If one is not, a robust B acceptance on it is not excluded.
This is the sharpest hole, named as `levels_of_first_integrals_are_admissible` and J-ADM.

## 7. What this does to the earlier routes

1. **Shifts and Turing embeddings (notes 5, 27; UM; Moore-style).** The shift embeddings produce
   targets in Cantor sets of a hyperbolic set. These are nowhere dense (quoted from `o`-leaves, not
   read). Theorem 1 shows why this is forced for B and O: a target robust in an admissible V would
   refute Herman. So a universal-machine embedding that works with open targets cannot exist unless
   Herman fails. That is a **conditional** explanation, and it concerns real starts as much as
   rational ones. It does not say hardness at rational starts is impossible: only that it must
   be non-robust (for B and O).
2. **Theorem E of `r2-g9-t3-hardness-or-collapse`.** That theorem says a robust certificate scheme
   leaves infinitely many program starts y_n uncovered (given N27). Theorem 1 says more, under
   Herman: a robust scheme accepts *no* start of kind B or O in V of the class at all. The two
   fit: the y_n of note 27 are the uncovered ones, and in fact so is every start of the class.
3. **Verifier schemes.** Corollary 1.1 is the statement for T3: a scheme complete on rational B or
   O starts accepts, at a start with a Zariski dense orbit in M (when M is in 𝒜), only if
   Herman(M) fails.
4. **Hardness at the level of the open sets.** If one wants UM with the whole open set inside the
   kind (a robust start), one needs ¬Herman. If one wants UM with non-robust targets, the targets
   are a null set of a thin set (C4) with an exact-arithmetic relation to the orbit, and nothing
   here constrains that.

## 8. Remaining smaller statements

1. **ADM for the joint level M**: finite mass of C_S for the Leray measure. Or: a different
   argument avoiding nu for M. (J-ADM, sorry `levels_of_first_integrals_are_admissible`.)
2. **ADM for invariant algebraic varieties**: does every invariant real algebraic variety through a
   rational start carry an invariant measure with ADM, or at least: can an invariant algebraic
   variety contain a wandering open piece of kind B or O? Open.
3. **The class 𝒜_H.** Name the varieties on which Herman is expected (a variety with no open
   invariant subsets of integrable behaviour). Needed to make Corollary 1.1 non-empty.
4. **Herman's flow, its exact form** (section 4): read from his text, not from c2-m1-c1's snippet.
5. **The converse of Theorem 1.** If Omega_V has interior, does B or O have interior in V? Not
   shown. Interior of Omega_V could consist of kind P or hit starts of nonwandering type.
6. **Liouville** (J-L). Textbook.

## 9. Sorries, by name

1. `liouville_keeps_the_measure_of_the_level` (J-L).
2. `the_energy_level_is_admissible` (section 2, hand).
3. `levels_of_first_integrals_are_admissible` (C6; the finiteness is open).
4. `lemma_R_recurrence_for_B_or_O_open_pieces` (section 3, shown by hand, not coded).
5. `herman_reparametrisation_keeps_the_conclusion` (section 4).

`the_main_theorem` waits on 1, 2, 4 and 5 (3 is needed only for V = M). What the program checks outright: the first-return facts
(all 1546 partial injections of 5 points, 31 sets C), the kind case split, the Euler start
energies, and two toys.

## 10. Answer to the task

The lemma as stated is **true after correction**: under Herman on a class of admissible varieties,
no start of kind B or O is robust, and a reduction landing in robust targets on both sides gives a
counterexample to Herman. It is **proved conditionally** (Liouville, ADM, Herman's flow), with Lemma R
shown by hand. Four corrections: Herman cannot hold on every variety (periodic orbits), "proper
variety" is always true so the right object is the hull against the joint level, undecidability is
not used, and nowhere dense should read empty interior with a null part. It does **not** give a
lower or upper bound on T3: it limits what a hardness proof can look like, and it ties robust
certificates for B and O to Herman, and nothing more.
