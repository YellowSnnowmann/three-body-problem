# b4-r-return-certificate-obstructions-w-torus-wall: hypothesis W, and the torus-or-wall certificate at node R/M0

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md). Residuals **r-return-r17**
(hypothesis W; also `s2-tail-r45`) and **r-return-r20** (the exact torus-or-wall certificate,
the audit's "robust certificate forms"). Kind: new math. Program:
[b4-r-return-certificate-obstructions-w-torus-wall.totum.py](b4-r-return-certificate-obstructions-w-torus-wall.totum.py)
(`uv run totum FILE`, then `--sorries`; 24 theorems, 6 rest on a named `sorry`).

**Status: reduced, with three new results added and one earlier claim corrected.** The lemma asks
two things at one prescribed exact rational compact-tail start `x0`:

* **(W)** Decide hypothesis W: does `closure(Hit)` meet `{g > 0}`? A proof on a confined set would
  show that every continuous explicit lower bound `f` for the minimum gap vanishes there
  (Theorem E of [m0-tail-spin-floor](m0-tail-spin-floor.md)), so no continuous certificate exists
  at such a start.
* **(Q)** Produce **(Q-torus)** a proved invariant torus through one exact rational start, **or**
  **(Q-wall)** a compact invariant hypersurface of the level inside `{gmin >= d'}` separating the
  level component, with `x0` on the confined side. A strict barrier is impossible.

This revision keeps the sound core of the earlier version (Theorem N and its corollaries, the
soundness of the three named certificate outcomes, the arithmetic no-gos) and adds:

* **Theorem V (new, §2).** For the exact rational start `x0` the compact-tail conclusion is
  *exactly* membership `x0 in R(d, S1)` for some `d, S1`; `R(d, S1)` is an **invariant-set**
  certificate, though in general not a *finite* one. So the **invariant-set** certificate
  existence does not mention W, while existence of the *finite* certificate that node R/M0 asks
  for is not settled by this equivalence. W does not force a *thin* certificate either: a **fat**
  certificate with the witness on its boundary exists — the floored set itself. The earlier
  reading "W forces a thin certificate" is corrected to the sharp true statement "W puts the
  witness off the *interior* of every certificate".
* **Theorem T (new, §3).** At a W-witness the collision times of the colliding approximants
  **escape to `+infinity`**: if `x_n in Hit`, `x_n -> z` and `g(z) > 0`, then `tau(x_n) ->
  +infinity` (Corollary T2 gives W the exact "collide at infinity" form). Proved from the
  well-posedness of the flow (join J-CONT) and checked by the sandwich inequality.
* **Theorem R-impossibility (new, §5).** No **robust** certificate (one with `x0` in its interior,
  as any open-condition / finite-precision verifier produces) accepts a W-witness; a W-witness needs
  an exact, non-robust object (the orbit closure, the full floored set, a torus through it, or an
  invariant hypersurface containing it). This is the precise finiteness-of-certificate obstruction
  the R/M0 strategy asks for, and it is the correct form of the earlier "thin certificate"
  intuition.

What this leaf does **not** do: it does not decide W, and it produces neither a torus nor a wall for
`x0`. Both constructive branches are open (Herman's question; the anchor). It is **not** `proved`
and `strict_closed` is **false**: read-only joins J-CONT, J1–J3, the quoted fact J4, and the six
named `sorry`s (one of them the topology of C2 Theorem D, J5-D) remain.

This leaf **supersedes** the two earlier r-return leaves by reading and combining them
([b4-r-return-hit-closure-test](b4-r-return-hit-closure-test.md), residual r-return-r17;
[b4-r-return-exact-torus-or-wall](b4-r-return-exact-torus-or-wall.md), residual r-return-r20),
taking their reductions as given, and adding Theorems T, V and R-impossibility. No timeout is used
as proof.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `LEAF_B.md` (nodes R, M0, B, Q; the D-to-Q and B-to-encounter tables) | read |
| [b4-r-return-hit-closure-test](b4-r-return-hit-closure-test.md) (whole) | **read.** Theorem R (codimension), Theorem W (the `W <=> closure(Hit) cap bd{g>0} != empty` dichotomy), Theorem D (the continuous-bound regime), Theorem I. Used as the parent for (W). |
| [b4-r-return-exact-torus-or-wall](b4-r-return-exact-torus-or-wall.md) (whole) | **read.** Theorem 2.1 (trichotomy), 2.2 (closure minimal), 4.1 (tori cannot separate), 4.2 (algebraic wall empty). Used as the parent for (Q). |
| [m0-tail-spin-floor](m0-tail-spin-floor.md) (whole) | **read.** Theorem A (existence of J is NOHIT), B (region-type J is invariant both ways; Corollary B' no strict barrier), E (a continuous bound vanishes on closure(Hit)), §6 defines W, `Hit`, `g`. |
| [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md) (whole) | **read.** Proposition 6 (floor iff precompact), Theorem 2 (no strict barrier), §2 the reading argument, §4 (Q-wall), §5 (Q-torus). |
| [b4-s2-tail-b4-analytic-herman-wall-dichotomy](b4-s2-tail-b4-analytic-herman-wall-dichotomy.md) (whole) | **read.** Lemma 2.2 / Corollary 2.3 (`wall <=> int R != empty`), Lemma 2.4 (Lyap), Lemma 2.6 (`H_M => CK-fat`). |
| [b4-s2-tail-b4-analytic-rational-anchored-tori](b4-s2-tail-b4-analytic-rational-anchored-tori.md) (whole) | **read.** The anchored-certificate class, Reduction 1 (valid certificate => floor), Reduction 2 (grid-plus-Lipschitz), Theorem A (reversibility anchors no distinct-mass non-collinear start). |
| [c1-c3-invariant-tori-cannot-trap-in-the-4D-section](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) (§9, Theorem C3) | **read via** the exact-torus-or-wall leaf. A closed set of dimension at most `n-2` in the `n = 4` section does not separate. |
| [c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) (Theorem D) | **read directly** (2026-12-17), section 4.4 and the program's Theorem D part. Its algebra is re-checked here for every mass; its topology is a named `sorry` (J5-D, §7.3). |
| `B-NONH-AUDIT.md` §5, `CORE-c5-s2tail.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | **read.** The residual index (r11–r20: NB, Q_II, forward-invariant Y, turn accumulation, pair energy sign, negative side, hypothesis W, finitely specified J, omega-limit, robust certificate forms) and the R/M0 status. |
| Herman, ICM 1998, §7 | **quoted** by note 9 and the C-leaves; **not read.** Names the open wall statement. Nothing proved rests on it. |
| Hurewicz–Wallman / Engelking, Bruns / Poincaré, Levi-Civita / Kustaanheimo–Stiefel, Morse–Sard, Smale–Birkhoff, Figueras–Haro–Luque, Fejoz, Meyer / Hasse–Minkowski, Picard–Lindelöf | **quoted, not read.** Named where used. |

**Hand joins, no program checks them.**

* **J-CONT (new, load-bearing for Theorem T).** The flow `(t, x) -> phi_t x` of a smooth
  vector field is continuous on its collision-free domain; away from the singular set a smooth ODE
  has continuous dependence on initial data (Picard–Lindelöf). Textbook; not read here. Used only
  in §3.
* **J1.** Liouville volume on a regular level of `(E, L)` is finite on compacts and positive on
  open sets.
* **J2.** A closed subset of `R^n` of covering dimension at most `n-2` does not separate `R^n`
  (Hurewicz–Wallman / Engelking, quoted); the reduced planar launch section is a smooth
  4-manifold. Used only in §7.3.
* **J3.** Reversibility: every anti-symplectic involution of the planar flow is
  `(q, v) -> (pi sigma q, -pi sigma v)` with `sigma` orthogonal and `pi` a mass-preserving
  relabelling (Theorem A of the anchored-tori leaf, its J-SYM). Used in §6.3.

**Quoted facts held as named `sorry`s:** **J4** Bruns–Poincaré (no first integral beyond `E`, `L`,
centre of mass). **J5-D** (2026-12-17, was the quoted fact J5): C2 Theorem D, re-derived in §7.3,
with its algebra checked for every mass and its topology the narrower named `sorry` of
`the_fibre_has_no_compact_open_and_closed_part`.

No float run is used; every number in the program is exact rational or integer.

## 1. Setting and the exact lemma

Planar, `G = 1`, positive rational masses, exact rational start, `E = -W < 0`, angular momentum
`L0 != 0`, centre of mass and momentum zero. Following
[b4-r-return-no-zeno-turns](b4-r-return-no-zeno-turns.md), fix an exterior size `S1` and let
`M = {E = E0, L = L0}` be a **regular negative fibre**, a smooth 6-manifold off collisions. Write

    gmin(x) = min_{i<j} |r_i - r_j|,   diam(x) = max_{i<j} |r_i - r_j|,
    g(x) = inf_{t >= 0} gmin(phi_t x),   g = 0 on Hit,
    Fl(d, S1) = {x in M : gmin(x) >= d, diam(x) <= S1}   (closed, compact),
    R(d, S1) = {x in M : phi_t(x) in Fl(d, S1) for all t >= 0}   (closed, forward invariant, compact),
    Hit = {x in M : the forward orbit reaches a collision (a gap equal to 0) at a finite t > 0},
    tau(x) = the first collision time, defined on Hit.

`R` is the set of **compact-tail starts** at floor `d` and diameter `S1` (Proposition 6 of
[s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md)). **Hypothesis W** ([m0](m0-tail-spin-floor.md)
§6): `closure(Hit)` meets `{g > 0}`. **Lemma (the task).** For the prescribed `x0`: decide W, and
produce a torus or a wall for `x0`.

## 2. Theorem V: the compact-tail conclusion is membership in R

Two notions are in play and must not be conflated.

* An **invariant-set certificate** for `x0` is a compact forward-invariant set `C` with `x0 in C`,
  contained in `Fl(d, S1)` for some `d, S1`. It need not be finitely described.
* A **finite certificate** is an invariant-set certificate *shown by a finite computation* — the
  object node R/M0 actually asks for: an anchored torus tuple, a wall given by finitely many
  inequalities, or a finite description of the orbit closure. The parents already flag that
  membership in `R` is not by itself a finite certificate (Theorem A of
  [m0-tail-spin-floor](m0-tail-spin-floor.md); §1 of
  [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md)).

The three **named** finite certificate objects are **(torus)** an anchored invariant torus `T`
(`x0 in T`), **(wall)** a separating compact invariant hypersurface `Sigma_w` inside `{gmin >= d'}`
confining `x0`, and **(closure)** a finite description of the orbit closure `K0 =
closure{phi_t(x0)}`.

**Theorem V(a).** The compact-tail conclusion for `x0` holds **iff** `x0 in R(d, S1)` for some
`d > 0`, `S1`. Hence an invariant-set certificate exists iff `x0 in R(d, S1)`, and `R(d, S1)`
itself is an invariant-set certificate.

*Proof.* (`=>`) The compact-tail conclusion says `gmin(phi_t x0) >= d > 0` and `diam(phi_t x0) <=
S1` for all `t >= 0`, i.e. `x0 in R(d, S1)`. (`<=`) Membership gives exactly that. Finally
`R(d, S1)` is closed, forward invariant, and compact in the collision-free space, so it is an
invariant-set certificate. ∎ (Program: `the_certificate_question_is_membership_in_the_floored_set`,
a finite table.)

**Consequence, and the definitional caveat.** The equivalence is definitional: membership in `R` is
a restatement of the compact-tail conclusion, so it does **not** by itself produce a *finite*
certificate. `R(d, S1)` is in general a closed set built from the flow (KAM tori and their
closures, Cantor-like in the parameters) and is not finitely described. What the equivalence does
show is that W is irrelevant to the existence of an **invariant-set** certificate. The existence of
a **finite** certificate — the R/M0 question — is not settled by it, and §5 shows that W obstructs
its robust (open) forms. The torus, the wall and the closure are attempts to make membership
*finitely checkable*; a torus or a wall is a finite exact object that implies membership.

**Corollary V(b) (the corrected statement).** If `z` is a W-witness with `z in R(d, S1)` then
`z in bd R(d, S1)` (Theorem N, §4), i.e. `z` is not in `int R`. But `R` may still be **fat**
(`int R != empty`): the invariant-set certificate `R` is then a region whose boundary passes
through `z`. So the true constraint W imposes is "the witness is off the **interior** of every
certificate", not "the certificate is thin". The earlier reading of
[b4-r-return-certificate-obstructions-w-torus-wall](b4-r-return-certificate-obstructions-w-torus-wall.md)
that "W forces a thin certificate … never a fat region" is **corrected**: a fat region with the
witness on its boundary is admitted. (Program:
`the_floored_set_is_a_fat_certificate_with_the_witness_on_its_boundary`, on a model where `R` is
fat and the witness lies on `bd R`.)

## 3. Theorem T: collision times escape at a safe accumulation point

The earlier leaves used only that `Hit` is meager and null and that W is "not decided by the
codimension count". Here is a sharp structural fact about W that does not need the count.

**Theorem T.** Let `x_n in Hit` with `x_n -> z`, and let `g(z) > 0`. Then `tau(x_n) -> +infinity`.

*Proof.* Suppose not: pass to a subsequence with `tau(x_n) -> T*` for some `T* in [0, infinity)`.
Fix `K = [0, T* + 1]`. Since `g(z) > 0`, the arc `Gamma = {phi_s z : s in K}` is compact and
collision-free, and a small closed ball `B` about `z` has `{phi_s x : s in K, x in B}`
collision-free. On the compact set `K x B` the map `(s, x) -> gmin(phi_s x)` is continuous hence
uniformly continuous (J-CONT); let `omega` be its modulus of continuity. Then for every `s in K`,

    |gmin(phi_s x_n) - gmin(phi_s z)| <= omega(|x_n - z|) -> 0     (uniformly in s).

Hence `inf_{s in K} gmin(phi_s x_n) -> inf_{s in K} gmin(phi_s z) >= g(z) > 0`. But for all large
`n`, `tau(x_n) in K` (as `tau(x_n) -> T* <= T* + 1`), and `gmin(phi_{tau(x_n)} x_n) = 0`, so
`inf_{s in K} gmin(phi_s x_n) = 0`. Contradiction. ∎ (Program:
`collision_times_escape_at_a_safe_accumulation_point`, the sandwich `gap_*(tau_n) - err_n =
c > 0` at exact samples; `bounded_collision_times_give_no_witness`, the finite routing.)

**Corollary T2 (the exact form of W).** `W` holds **iff** there are `z in {g > 0}` and `x_n in Hit`
with `x_n -> z` and `tau(x_n) -> +infinity`.

*Proof.* (`<=`) such a `z` is a W-witness. (`=>`) given a W-witness `z` and `x_n in Hit -> z`, apply
Theorem T. ∎

So W is exactly the statement that some safe orbit is the limit of collision orbits whose
**collision time escapes to infinity** — not merely that `Hit` is dense somewhere. A bounded
collision-time window never produces a witness (the same uniformity argument on `K = [0, T]`), so the
escape is the whole content. This is the geometric reading: a W-witness is instantaneously a
"collide-at-infinity" point.

## 4. Theorem N and the sharp W-corollaries

**Theorem N.** For every `d > 0`, `S1 > 0`: `int_M R(d, S1) cap closure(Hit) = empty`.

*Proof.* (i) `R cap Hit = empty` (a point of `R` keeps `gmin >= d` for all `t`, so its orbit never
reaches gap 0). (ii) So `Hit <= M \ R`; `R` is closed, so `closure(Hit) <= closure(M \ R) = M \ int R`.
(iii) Intersecting with the open set `int R <= R` gives `int R cap closure(Hit) <= int R cap (M \ int R)
= empty`. ∎ (Program: `the_open_floored_region_avoids_the_hitting_closure` on a finite topological
model where `R = {0,1,2}` is closed, `Hit = {3}`, `int R = {0,1}` is a strict subset of `R` and
`closure(Hit) = {2,3}` a strict superset of `Hit`; the closure operator is verified Kuratowski by
`the_model_closure_is_a_topology`.)

**Corollary N1.** A W-witness `z in R(d, S1)` lies on `bd R(d, S1)`: `z in R` (by hypothesis) and
`z not in int R` (Theorem N), and `R` closed gives `bd R = R \ int R`. ∎ (Program:
`a_witness_of_W_lies_on_the_boundary_of_every_floored_set`.)

**Corollary N2 (sharp).** Every compact forward-invariant `C` with `x0 in C` inside `Fl(d, S1)`
satisfies `x0 not in int C` when `x0` is a W-witness.

*Proof.* `C <= R`, so `int C <= int R`; apply Theorem N at `x0`. ∎

Corollary N2 is the correct reading of the earlier N2/N3; it says the witness is not *interior*,
which by Theorem V(b) is compatible with a fat certificate (`C = R`) whose boundary carries the
witness. This is why the prior "thin certificate" inference was too strong.

## 5. Theorem R-impossibility: no robust certificate at a W-witness

Call a certificate `C` **robust at `x0`** when `x0 in int_M C`, i.e. the certificate carries a whole
open neighbourhood of `x0` (a single certificate, with fixed `d, S1`, so no varying of the floor
across the neighbourhood). Any verifier whose acceptance is an **open condition** — reading finitely
many digits, or interval arithmetic with a positive error — produces precisely such a certificate
of the input: the reading argument of [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md)
§2.

**Theorem R-impossibility.** If `C` is a certificate with `x0 in int_M C`, then `x0` is not a
W-witness. Equivalently: if `x0` is a W-witness, no certificate contains `x0` in its interior.

*Proof.* `C <= Fl(d, S1)` and `C` forward invariant give `C <= R(d, S1)`; `int C` is open inside `R`,
so `int C <= int_M R(d, S1)`. Hence `x0 in int_M R(d, S1)`. But a W-witness lies in `closure(Hit)`,
and Theorem N forbids `int_M R(d, S1)` from meeting `closure(Hit)`. Contradiction. ∎ (Program:
`no_robust_certificate_accepts_a_W_witness`, a finite table: no consistent assignment has both
`witness` and `robust`; the exact branch is genuinely open, not forced.)

**Consequence (the finiteness obstruction).** Every proof route that decides a W-witness by an open
condition fails: a robust certificate containing `z` in its interior would certify a colliding start
`x_n in Hit` arbitrarily close to `z`, and `x_n` is not a compact-tail start. So a W-witness can be
certified only by an **exact, non-robust** object: the orbit closure `K0`, the full floored set
`R`, a torus through `z`, or an invariant hypersurface containing `z` — each with `z` off its
`M`-interior. This is the level at which W does obstruct the certificate search, and it is the
sharp form of the earlier leaves' "no continuous certificate". The three **named** outcomes of
node R/M0 (torus, confining wall, closure) are sound but **not exhaustive** over invariant-set
certificates: `R` itself is a fourth, generally non-finitely-given, invariant-set certificate
(Theorem V). The named trichotomy classifies the finite/constructive objects the lemma asks for,
not every possible certificate.

## 6. The torus branch (Q-torus)

An **anchored invariant torus** for `x0` is `C = (K, omega, theta0, rho, gamma, tau, eta)` with `K :
T^3 -> M` analytic, `omega` Diophantine, `theta0` rational with `K(theta0) = x0` **exactly**, and
the a posteriori inequality valid (Definition 3.1 of the anchored-tori leaf). Then a true invariant
torus `T = range(K_inf)` exists within `eta` and `x0 in T`; Reduction 1 (valid certificate `=>`
tail floor) and Reduction 2 (grid-plus-Lipschitz cap on `min gmin`, `max diam`) apply verbatim.

### 6.1 What is exact

* **Rational frequencies are never Diophantine** (`(b,-a,0).(a,b,c) = 0`), so a torus carrying the
  flow has an **irrational** frequency (`a_rational_frequency_vector_is_never_diophantine`).
* **The golden frequency is the worst**: Cassini `F(n-1)F(n+1) - F(n)^2 = (-1)^n` and all partial
  quotients `1` fix `tau = 1` and, by Hurwitz (quoted), `gamma = 1/sqrt(5)`
  (`the_golden_frequency_is_the_worst_approximable_cassini`, `the_partial_quotients_...`).
* **The anchor is arithmetic, not topological**: `x^2 + y^2 = 3` has no rational point while
  `x^2 + y^2 = 2` contains `(1,1)`
  (`the_circle_of_squared_radius_three_has_no_rational_point`).

### 6.2 What is open

* **A posteriori KAM for the flow with three angles, checked constants** (`sorry`
  `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles`); the repo has only the `n = 1` map
  form (note 9).
* **The anchor**: positive-measure KAM does not place `x0` on a torus, and the one standard exact
  mechanism — reversibility — is blocked for a non-collinear distinct-mass start (Theorem A of the
  anchored-tori leaf; J3) (`sorry` `the_prescribed_rational_point_lies_on_a_true_invariant_torus`).

So the torus branch reduces to two named obligations, and by Corollary V(b) a W-witness can lie on a
torus (a torus has empty interior, so it is a thin certificate) — W does not exclude this branch.

## 7. The wall branch (Q-wall)

The lemma's (wall) outcome is a compact invariant hypersurface `Sigma_w` of `M` inside
`{gmin >= d'}` that separates the level component of `x0`, with `x0` on the confined side.
Theorem 7.1 gives the wall's **existence** with no reference to `x0`; Corollary 7.1' then says
exactly when such a wall confines the prescribed start.

**Theorem 7.1 (wall existence).** A compact invariant hypersurface of `M` bounding a fat floored
subregion exists **iff** `int_M R != empty`: it is the boundary of the invariant core of a compact
forward-invariant `A <= Fl` with `int A != empty`.

*Proof.* (`<=`) Let `A <= Fl` be compact, forward invariant, with `int A != empty`. Its invariant
core `A_inf = cap_{t >= 0} phi_t(A)` is compact and forward invariant, `mu(A \ A_inf) = 0`, and
`phi_s(A_inf) = A_inf` for every `s` (Theorem B of [m0-tail-spin-floor](m0-tail-spin-floor.md)),
so `A_inf` is invariant under the full flow; also `int A <= phi_t(A)` for every `t` (a relatively
open null set is empty, J1), hence `int A <= A_inf`, so `int A_inf != empty`. Then `bd A_inf` is a
compact invariant hypersurface (dimension `dim M - 1 = 5`) separating the open set `int A_inf` from
its complement; and `A = R` is admissible whenever `int R != empty`. (`=>`) A wall bounding a fat
floored region gives such an `A`, hence `int R != empty`. ∎ (This is Lemma 2.2 / Corollary 2.3 of
the herman-wall leaf transported to the R node; the program checks `wall <=> int R != empty` in
`the_wall_is_the_frontier_of_the_floored_set_and_not_a_strict_barrier`.)

**Corollary 7.1' (when the wall confines `x0`).** A wall confining `x0` exists **iff**
`x0 in int_M R`. In particular, if `x0` is a W-witness then no wall confines it.

*Proof.* If a wall confines `x0`, then `x0` lies in the confined component `C`, a compact
forward-invariant set inside `Fl`; `C` is open in `M`, so `x0 in int C <= int_M R`. Conversely if
`x0 in int_M R`, take `A = R` in Theorem 7.1; `int R <= A_inf` and `int R` open give
`int R <= int A_inf`, while `A_inf <= R` gives `int A_inf <= int R`, so `int A_inf = int_M R` and
`x0 in int A_inf`; then `bd A_inf` confines `x0`.
A W-witness lies in `bd R = R \ int R` (Corollary N1), hence not in `int_M R`, so no wall confines
it. ∎

The earlier version of this leaf stated Theorem 7.1 with the confinement clause built into the
equivalence ("a wall for `x0` exists iff `int R != empty`"). The proof only ever builds `A = R`,
whose frontier confines `x0` **only when `x0 in int_M R`**, so that formulation was unproved for a
start on `bd R` and is corrected here: existence of a wall is independent of `x0`, and confinement
is the separate condition `x0 in int_M R`. For a W-witness the (wall)-confining outcome of the
lemma is therefore not merely open but **impossible**.

**Theorem 7.2 (no strict barrier).** There is no compact `A <= M` cut out by finitely many smooth
inequalities `p_a >= 0` with `dp_a/dt > 0` on every boundary point. *Proof.* A strict inward step
sends a boundary point into `{p_a > 0}` immediately, so `A = cl(int A)`; by Liouville (J1) `A` is
invariant both ways, so `dp_a/dt = 0` on `{p_a = 0}`, contradicting `dp_a/dt > 0`. ∎ (Theorem 2 of
[s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md).)

**7.3 The dimension count, and the algebraic no-go.** In the reduced planar section (dimension 4) a
closed union of invariant 2-tori indexed by a set of dimension 0 has dimension at most `2 = n-2`
and does **not** separate (J2; Theorem C3 of c1-c3); so a separating wall must have dimension
`3 = n-1` in the section (`tori_separate_the_section_only_in_two_degrees_of_freedom`). The
collision-free fibre has no non-empty compact open-and-closed subset (J5-D, below), and a separating invariant hypersurface of
dimension 3 would be a first integral beyond `E`, `L`, the centre of mass (J4, `sorry`
`no_first_integral_lies_beyond_the_classical_ones`). So the algebraic wall is empty.

**J5-D (2026-12-17): C2 Theorem D, re-derived for every mass.** Planar, any masses `m_a > 0`,
any `G > 0`, any `E0`, `L0`; `M` is the fibre `{E = E0, L = L0}` off collisions, centre of mass at
rest at 0; `f = E0 + U - L0^2/(2I)` on the configurations `W` with centre of mass 0, minus
collisions (`W°`); `Lap_m = sum_a (1/m_a) Lap_{q_a}`. Checked by the program, for every mass:
`Lap_m U = G sum (m_a + m_b)/r_ab^3 > 0` (`the_potential_is_strictly_subharmonic`, true
distances, no `rho` variables); `Lap_m (E0 - L0^2/(2I)) = 0` (`the_spin_term_is_harmonic`); and
the Lagrange identity `2TI - L^2 = (sum m q.v)^2 + sum m_a m_b |q_a v_b - q_b v_a|^2`
(`the_lagrange_identity_puts_the_fibre_over_the_hill_region`). (c5-s2tail-C2 checks the same
algebra at the masses 2, 3, 5 only.) Not checked, and the narrower named `sorry` of
`the_fibre_has_no_compact_open_and_closed_part`: the topology, a hand proof from c5-s2tail-C2 md
section 4.4 (read in full):
Step 1, over `q` the fibre is an affine 3-plane at squared distance `L0^2/I` from 0 cut by a sphere
of squared radius `2(E0 + U)`, so a 2-sphere, a point or empty as `f > 0`, `= 0`, `< 0`, and
connected; Step 2, the projection is proper, so closed; Step 3, a compact open-and-closed `A` is a
union of whole fibres and projects to a non-empty compact open-and-closed part `K` of `{f >= 0}`;
Step 4, `f` takes its largest value on `K` at some `q*`, a local maximum of `f` on `W°`. Then, in
place of C2's J7: `U` and `I` do not change under a translation, so `F(q) = f(q - centre)` on the
collision-free plane configurations of all six coordinates has a local maximum at `q*` too; each
second derivative of `F` along a coordinate is at most 0 there (the second derivative test), so
`Lap_m F (q*) <= 0`; but `Lap_m` is linear and `Lap_m F = Lap_m U > 0`. So no such `A` exists. ∎

**7.4 What is open.** The **analytic** wall — a compact invariant hypersurface that is not a level
set of a polynomial — is Herman's question (ICM 1998, §7; quoted, not read), equal by Corollary 2.3
of the herman-wall leaf to the negation of `int_M R = empty` (i.e. to `int_M R != empty`). `sorry`
`the_floored_component_contains_a_separating_compact_invariant_hypersurface`. By Corollary 7.1' a
W-witness is never on the confined side of any wall: the wall branch of the lemma cannot certify a
W-witness, which is the wall-side form of Theorem R-impossibility (§5).

## 8. Interface to H and cross-node bookkeeping

The polar band (subtree H) is owned by the H fleet; this leaf does not use H and H does not supply
S, T2 or T3. Exact interface: the wall branch restricted to the band is the invariant surface
H41–H44 build, whose separating circle (H43) supplies (Z4); the torus branch in the band is Herman's
theorem as a single `sorry` in H (`CONTINUE.md` item 7); the W-obstructions (Theorem T, Corollaries
N1/N2, Theorem R-impossibility) are independent of H and apply to any confined start.

**Cross-node bookkeeping fed by R and M0** (stated, not discharged): the t1 induction interface
needs a forward-invariant set and a least trip time from `t1-invariant-set-induction`; `Ret(S1)`,
the isosceles and tangency-class coverage, and the trichotomy routing are the remaining assembly
layer. This leaf supplies, at R/M0, Theorem V (the compact-tail conclusion is membership in `R`,
which is an invariant-set certificate but not a finite one; the two sub-conditions are the floor —
node S2 — and the diameter bound — nodes R/M0), Theorem T, and the named-outcome routing; the
induction and `Ret(S1)` remain open.

## 9. Sub-lemmas (program names)

Checked exactly (no `sorry`): `the_prescribed_start_is_a_rational_triangle_with_a_positive_floor`;
`a_rational_frequency_vector_is_never_diophantine`;
`the_golden_frequency_is_the_worst_approximable_cassini`;
`the_partial_quotients_of_the_golden_frequency_are_all_one`; `a_sum_of_two_squares_is_never_three_mod_four`;
`the_circle_of_squared_radius_three_has_no_rational_point`;
`collision_times_escape_at_a_safe_accumulation_point` (Theorem T);
`bounded_collision_times_give_no_witness` (Corollary T2); `the_model_closure_is_a_topology`;
`the_open_floored_region_avoids_the_hitting_closure` (Theorem N);
`a_witness_of_W_lies_on_the_boundary_of_every_floored_set` (N1);
`the_floored_set_is_a_fat_certificate_with_the_witness_on_its_boundary` (V(b));
`the_certificate_question_is_membership_in_the_floored_set` (V(a));
`no_robust_certificate_accepts_a_W_witness` (R-impossibility);
`the_wall_is_the_frontier_of_the_floored_set_and_not_a_strict_barrier` (§7.1–7.2);
`the_certificate_trichotomy_at_the_R_node` (§2, §5);
`the_orbit_closure_is_the_smallest_forward_invariant_set_containing_the_start`;
`tori_separate_the_section_only_in_two_degrees_of_freedom`.

Named `sorry` (what `--sorries` lists):

1. `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles` (§6.2);
2. `the_prescribed_rational_point_lies_on_a_true_invariant_torus` (§6.2, the anchor);
3. `the_floored_component_contains_a_separating_compact_invariant_hypersurface` (§7.4, Herman);
4. `hypothesis_W` (the open question itself, §3);
5. `the_fibre_has_no_compact_open_and_closed_part` (C2 Theorem D, its topology, J5-D);
6. `no_first_integral_lies_beyond_the_classical_ones` (Bruns–Poincaré, J4).

Since 2026-12-17 the algebra of C2 Theorem D is checked for every mass (three theorems of §7.3),
and the `sorry` of `the_fibre_has_no_compact_open_and_closed_part` keeps only its topology.

Theorems T, V, N, N1, N2, R-impossibility, 7.1, Corollary 7.1', 7.2 and the soundness of the three
named outcomes are proved by hand above, with J-CONT, J1–J4 and J5-D (its topology a `sorry`). The arithmetic no-gos (§6.1) are
proved exactly by the program.

## 10. Status: what is proved, what is not

Shown (hand and program, exact):

* **Theorem V**: the compact-tail conclusion is membership `x0 in R`; the **invariant-set**
  certificate exists iff `x0 in R` (definitional), while the finite certificate remains the R/M0
  question; the "thin certificate" reading is corrected to "witness off the interior".
* **Theorem T / Corollary T2**: at a W-witness the collision times escape to `+infinity`; W has the
  exact "collide at infinity" form.
* **Theorem R-impossibility**: no robust (open, finite-precision) certificate accepts a W-witness.
* Theorem N: `int_M R(d,S1) cap closure(Hit) = empty`; Corollaries N1, N2.
* The three named outcomes (torus/wall/closure) are sound; they are not exhaustive over
  invariant-set certificates (`R` itself is a fourth, §2), though they are the finite objects node
  R/M0 names. The closure is minimal.
* A wall exists iff `int R != empty`; a wall confines `x0` iff `x0 in int R`, so no wall confines a
  W-witness (Corollary 7.1'); a strict barrier is impossible; the wall has dimension `n-1` and must
  be non-algebraic.
* Rational frequencies are never Diophantine; the golden frequency is the worst; `x^2 + y^2 = 3`
  misses `Q^2`.

Not shown, and not claimed:

* **W is undecided** (residual r-return-r17): neither a proof nor a refutation; Theorem T sharpens
  its form but does not decide it.
* neither constructive branch for `x0` (residual r-return-r20): the 3-dof a posteriori KAM theorem,
  the exact anchor, and the analytic (Herman) wall are all open;
* a **finite** certificate for `x0`: Theorem V(a) characterises membership but does not finitely
  describe `R`, and the wall-confining branch is impossible at a W-witness (Corollary 7.1');
* the closure obligation (C1), a finite description of `K0`, is undecided;
* the algebraic no-gos rest on the quoted fact J4 and the topology of J5-D (both named
  `sorry`s); J-CONT and J1–J3 are joins by reading;
* no float run and no timeout is used as proof.

`status`: **reduced**. `strict_closed`: **false** — read-only joins J-CONT, J1–J3, the quoted
fact J4, and the six `sorry`s (one the topology of J5-D) remain. Conditional progress is not
closure.

## 11. Checks run

```sh
uv run totum three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.totum.py
uv run totum --sorries three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.totum.py
uv run ruff check three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.totum.py
uv run ruff format --check three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.totum.py
```

The totum runs report `not finished (24 theorems; resting 6 on sorry)` and exit 0; `--sorries`
lists exactly the six named `sorry`s of §9. `ruff check` reports `All checks passed!` (exit 0) and
`ruff format --check` reports the file already formatted (exit 0) for this program. The earlier
version of this section said ruff raised "only stylistic codes"; that was inaccurate — the file
then also carried `E501`. It is now clean. The full test suite and `--sorries` on
`general_theorem.totum.py` belong to the final judge and were not run. No other file was edited;
nothing was committed; totum and subtree H were not touched.

2026-12-17 (round 3): totum 0.6.0 `--sorries` gives `not finished (27 theorems; resting 6 on
sorry, 3 on assumptions)` and lists the six named `sorry`s of §9, the topology of C2 Theorem D
among them (line 744); the three new theorems of §7.3 rest on assumptions only (no collision,
`I > 0`).
