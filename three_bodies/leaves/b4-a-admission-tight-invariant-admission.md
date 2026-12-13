# b4-a-admission-tight-invariant-admission

Serves node A (residual `a-admission-r9`, invariant-set admission K5/t1) of `LEAF_B.md`.
Kind: new math. Program: `b4-a-admission-tight-invariant-admission.chem.py`
(13 theorems: 8 shown, 5 on `sorry`; `--sorries` lists the five).

**Status: reduced, with the soundness reduction and the tightness theorem proved.** The
task is to build a *decidable exact* admission format whose boundaries are proved
invariant objects, that escapes the K5 no-go (`r2-g4-ledger-K5` Prop N) by using
non-strict inclusion instead of the old strict box certificate. I give the format
(section 2), prove the reduction that it delivers T1's hypotheses (section 3), prove the
tightness/flux theorem that says exactly why it is consistent where the strict box is not
(section 4), prove decidability of membership for the algebraic boundary kind and prove
integral saturation (sections 5, 6), prove the least-return-time / no-Zeno / partial-map
clause (section 7), state the all-time tail clause as a reduction to M0/S2 (section 8),
and route a rejected start (section 9). The open part is exactly the transcendental
boundary kind (H-bd), the tail floor, and T3 exhaustiveness; none is hidden.

## Joins made by reading, and sources

Joins that no program checks (named `sorry` in the program):

* **J1.** The flow, the section `Sigma'`, the trip map `F`, the flux measure `nu` and the
  real sets `K`, `B_i` are not modelled. The program checks only the arithmetic: the
  finite membership count, two exact samples, the flux bookkeeping, the covering of time,
  and the cofactor identity.
* **J2.** Boundary invariance of the **torus**, the **invariant graph** and the
  **stable manifold** is by the named theorems of those subjects (KAM; the invariance
  equation; the stable-manifold theorem). It is a `sorry` here and is a `sorry` in
  `c1-b5` (the `n = 1` a-posteriori KAM step). Not re-proved.
* **J3.** The return time `tau` is `C^1` near a transversal crossing (implicit function
  theorem), so a compact returning set has a least return time `tau0 > 0`. Textbook. A
  `sorry` here.
* **J4.** Liouville: the flow keeps the phase volume, so the first-return map keeps the
  flux measure `nu` on the section `Sigma'`, and `nu` is positive on open sets. Used in
  section 4. Textbook; also a `sorry` in `r2-g4-ledger-K5` and `m0-tail-spin-floor`.
* **J5.** `a1` to `a4` (the sign of an algebraic number) and `a6` (Tarski-Seidenberg)
  are used as stated in their own `.md` files. Read as files, not re-proved.
* **J6.** `t1-invariant-set-induction.md` Theorem A is used as stated. Read in full.
* **J7.** `m0-tail-spin-floor.md` Theorem A (existence of `J*(d)` is `NOHIT(d)`) is used
  as stated. Read in full.
* **J8.** `r2-g4-ledger-K5` Proposition N and its setting (the section, `F` injective,
  flux measure) are used as stated. Read in full.

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` (g4-ledger rows) | read |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` | read in full |
| `t3-bounded-class-coverage-obstruction.md` | read in full |
| `m0-tail-spin-floor.md` | read in full |
| `a7-section-propagation.md` | read in full |
| `c1-b5-certified-invariant-circle-encloses-start.md` | read in full |
| `t1-invariant-set-induction.md` | read in full |
| `t1-hypothesis-ledger.md` | head read |
| `B-NONH-AUDIT.md` section 2 (a-admission, 37 residuals); `CORE-c4-t3.md` sections 1, 2 | read |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` | only as quoted in K5 |
| Figueras-Haro-Luque KAM Thm 2.5; Liouville; implicit function theorem; stable-manifold theorem | textbook or held by name, **not read here**. Nothing rests on their wording; each is a named `sorry` |

No float run is used. No outside paper.

## 1. What the task asks, and the two defects in its wording

The task: *construct a decidable exact invariant-set admission format in which every
boundary component is a proved invariant variety, torus, stable manifold or analytic
invariant graph, and membership at a rational start is a finite exact test. Prove forward
invariance without strict inclusion, handle integral saturation, least return time,
partial maps and Zeno accumulation, and supply the all-time tail argument.*

Two defects must be corrected before anything can be proved.

* **(D1) "Membership at a rational start" has no meaning for a launch set.** The trip map
  `F` acts on launch states, a subset of the section `Sigma'`. A general rational start is
  not on `Sigma'`; its first launch `y_0` is obtained at a crossing time that is
  transcendental (`t1-invariant-set-induction` section 5, `a7-section-propagation`
  section 2). So a test "is `y_0` in `K`" cannot be run in rational arithmetic. Correct
  form: either the start `x0` **is** a launch state (`x0` in `Sigma'`, with rational
  coordinates), or a finite **prefix** certificate (`a7` procedure P) supplies a rational
  ball `B(c, r)` that provably contains `y_0` and provably lies in `int K`. The single
  entry step is robust; the infinite chain is tight. I keep both modes (section 5).
* **(D2) "Forward invariance" must be non-strict, or it is impossible.** `r2-g4-ledger-K5`
  Proposition N: if `F` keeps the flux measure `nu` and `F(K)` lies in the **interior** of
  a compact `K`, then `int K` is compact and open, contradicting that every component of
  `Sigma'` is noncompact. So the old **strict box certificate** (K5 C3, with the ball
  strictly inside) never accepts for an orbit that returns for ever. The correct invariance
  is `F(K) subset K` (non-strict), with the loss carried on an **invariant boundary**.
  Section 4 proves this is consistent and that the strict certificate is not reused.

The rest of the file builds the format for the corrected statement.

## 2. The format

Fix masses `m_i` in `Q_{>0}`, `G = 1`, hit distance `d` in `Q_{>0}`, and a rational
energy level `E < 0`. Phase space is `P = { sum m_i q_i = 0, sum m_i v_i = 0 }`; the flow
`phi_t` is defined on the regular part (all gaps `> 0`). `M = M_E` is the energy surface,
codimension one and invariant. For a far-body label `k` let `rho_k = |Y_k| - S`,
`Sigma_k = { rho_k = 0, rho_k-dot > 0 }`, and `Sigma' = union_k (Sigma_k ∩ M)`. A point of
`Sigma'` is a **launch state**. `F : Dom F subset Sigma' -> Sigma'` is the first-return
(trip) map, `tau : Dom F -> (0, infinity)` its return time. `F` is injective and, at a
transversal crossing, a local diffeomorphism. `nu` is the flux measure on `Sigma'` (J4).

**Definition 1 (admission datum).** An *admission datum* is
`T = (K; B_1, ..., B_m; A_1, ..., A_r; d_T; D_T; tau_T; tail_T)` where

* each **boundary object** `B_i` is a subset of `Sigma'` of one of four kinds, each
  carrying a proof of invariance under `F` (forward and, where the kind allows, backward):
  * **(V) variety.** `B_i = { z in Sigma' : p_i(z) = 0 }`, `p_i` in `Q[z]` a polynomial
    that is a first integral on `M` (`dp_i/dt = 0`) or a Darboux polynomial
    (`dp_i/dt = kappa_i p_i` on `M`). Examples: `{|L|^2 = c}`, `{E = E_0}`, cofactor
    hypersurfaces. **Invariance is proved** (section 6, Theorem 6.1).
  * **(T) torus.** `B_i` is a compact invariant `n`-torus carried by a conjugacy
    (Diophantine frequency `omega`, validated graph over `T^n`). Invariance by a named
    a-posteriori KAM theorem (J2).
  * **(S) stable manifold.** `B_i = W^s(Lambda_i)` or `W^u(Lambda_i)` of a hyperbolic
    invariant set `Lambda_i subset M`. Invariance by the stable-manifold theorem (J2).
  * **(G) analytic invariant graph.** `B_i` is the graph of a function `g` solving the
    invariance equation `g ∘ F = F ∘ g` exactly on its base. Invariance by the equation
    (J2).
* each **atom** `A_j` is an exact relation `p_j(x) >= 0`, `p_j(x) > 0`, or `p_j(x) = 0`,
  with `p_j` in `Q[x]` a polynomial in the state. `K` is the subset of `Sigma'` cut out by
  the Boolean combination of the atoms, and the datum requires
  **(C-bnd)** `boundary K subset union_i B_i`, **(C-reg)** `K = closure(int K)` in `Sigma'`,
  and **(C-cov)** a finite cover of `int K` by rational boxes whose `F`-images are
  enclosed strictly inside `K`.
* `d_T, D_T, tau_T` in `Q_{>0}` are a gap floor, a diameter bound and a least return time.
* `tail_T` says whether the tail clause of section 8 is invoked.

**The membership test `chi(x0)`.** For a rational launch state `x0 in Sigma'`, evaluate the
`r` atoms exactly; accept iff the Boolean combination holds. Each `p_j(x0)` is an exact
rational, so the test is finite and exact. For a general rational start, a `a7` prefix
certificate supplies `B(c, r)` with `c` rational, `r` rational, `B(c, r) ⊂ int K`
(decided exactly); the test is the prefix plus the check that `B(c, r) ⊂ int K`.

## 3. Theorem 3.1 (soundness: accepted implies the orbit of `x0` lies in `K`)

**Theorem 3.1.** Let `T` be an admission datum with all four boundary kinds invariant, with
(C-bnd), (C-reg), (C-cov) and `d_T, D_T, tau_T > 0`. Let `x0` be a rational launch state
with `chi(x0)` true. Then

1. `x0` is in `K`;
2. `F(K ∩ Dom F) subset K`, and `F(boundary K ∩ Dom F) subset boundary K`;
3. the orbit of `x0` exists for all `t >= 0`, every gap is at least `d_T`, every pair
   distance at most `D_T`, and every launch state of the orbit is in `K`.

*Proof.* (1) Accept means the atoms hold, so `x0` in `K` by the definition of `K`.

(2) Take `z` in `K`. By (C-reg) either `z` in `int K` or `z` in `boundary K`.
If `z` in `int K`: the finite cover (C-cov) encloses `F` on a box containing `z`
strictly inside `K`, so `F(z)` in `K` (in fact in `int K`). If `z` in `boundary K`: by
(C-bnd) `z` in `B_i` for some `i`, and `B_i` is invariant, so `F(z)` in `B_i subset
boundary K` (invariance is forward and, for (V), backward; for (T),(S),(G) forward,
which is all the induction needs). Taking the union over `z`, `F(K ∩ Dom F) subset K`.

(3) The hypotheses (a), (c), (d) of `t1-invariant-set-induction` hold with `K = K`,
`u0` the common margin (part of `K`'s definition, as an atom `u >= u0`), `D` the constant
`D_T`. Hypothesis (b) is the floor `d = d_T`, which is carried as an atom of `K` and hence
holds on every trip by (2). Hypothesis (b2) is `tau0 = tau_T > 0` (section 7). Theorem A
of `t1-invariant-set-induction` then gives items 1, 2, 3, 4 of that theorem: the orbit
exists for all `t >= 0`, `NOHIT(d_T)`, diameter at most `D_T`, and every launch state in
`K` (J6). QED.

**Where the content is.** Items 1 and 3 are the abstract induction, which `t1` already
proves. The content of this leaf is (i) that (C-bnd) with invariant `B_i` makes item (2)
true *non-strictly* (section 4 shows the strict version is impossible), and (ii) that the
membership test is finite and exact (section 5).

**Remark 3.2.** Nothing in the proof evaluates `F` at a real state. `chi` is run once, at
`x0` (or at the rational ball centre `c` of the prefix). Invariance `F(K) subset K` is a
universal statement over real states, delivered by the four boundary proofs and the cover
(C-cov). This is the D1 correction.

## 4. Theorem 4.1 (tightness: non-strict inclusion is consistent, the old certificate is not)

**Theorem 4.1.** In the setting of `r2-g4-ledger-K5` (J8), with `F` injective and keeping
the flux measure `nu`, and `K` a compact subset of `Sigma'` with `nu(K) < infinity`:

1. **Non-strict is consistent.** If `F(K) subset K`, then `nu(K \ F(K)) = 0`. No
   contradiction with `nu` preservation arises.
2. **Strict is impossible.** If `F(K) subset int K`, then `nu(K) > nu(F(K))`, contradicting
   `nu(F(K)) = nu(K)`. So no strict box certificate accepts.

*Proof.* (1) `F` injective and `nu`-preserving on `Dom F ⊇ K` gives `nu(F(K)) = nu(K)`.
Since `F(K) subset K`, the set `K \ F(K)` is measurable and `nu(K \ F(K)) = nu(K) -
nu(F(K)) = 0`.

(2) `F(K) subset int K` and `F(K)` compact give a relatively open set `int K \ F(K)` in
`Sigma'`. `K = closure(int K)` (the section's compact `K` is the closure of its interior),
so `int K \ F(K)` contains an open subset of `Sigma'` (as in K5 Prop N), of `nu`-measure
`> 0` by J4. Then `nu(K) >= nu(F(K)) + nu(int K \ F(K)) > nu(F(K))`, contradiction. QED.

**The program** checks the bookkeeping of both parts: from `vFI <= vI` and
`vgap = vI - vFI` it shows `vgap >= 0`; from `vFI = vI` and `vgap == vI - vFI` it shows
`vgap = 0`.

**Why boundary invariance is needed (and exact).** Part (1) says `K \ F(K)` is null, but it
does not say *which* points of `K` are missed. For a finite exact certificate one must know
that the missed set is the boundary, and that the boundary maps *into itself*. A set that
is only *almost* invariant is not a finite test. So (C-bnd) with each `B_i` exactly
invariant is the decidability requirement, not a convenience. For a **null** `K` (a single
torus, a stable manifold) part (1) is trivially satisfied and no boundary is needed; the
region case is the one that forces (C-bnd).

**The old strict-box certificate is not reused.** The K5 certificate C1-C3 requires the
enclosure ball strictly inside the union of boxes and `mu(c') - L r > u` (strict). By part
(2) it never accepts for a returning orbit. The format here is the "S-exact" form K5
section 8 named as the honest shape: non-strict `F(K) subset K` plus an exactly invariant
boundary. It is a different object, and the K5 no-go does not apply to it.

## 5. Theorem 5.1 (membership is a finite exact test for kind (V), and the prefix for a general start)

**Theorem 5.1.** (a) If every atom has rational coefficients and `x0` in `Sigma'` has
rational coordinates, then `chi(x0)` halts in finitely many steps and is correct for the
real set `K`. (b) If `x0` has algebraic coordinates over a fixed number field, the sign of
each atom is decided by `a1` to `a4` (J5). (c) For a general rational start, the `a7`
prefix certificate reduces `chi` to the exact test `B(c, r) subset int K`, decidable in
rational arithmetic.

*Proof.* (a) `p_j(x0)` is a polynomial with rational coefficients at a rational point,
hence an exact rational; the sign is decided by integer arithmetic on numerator and
denominator. Finitely many atoms, so finitely many steps. Correctness is that `K` is
exactly the atom set. (b) `a1` gives `Q`-independence of squarefree radicals, `a2`
soundness of the stop test, `a3` the multiquadratic reduction, `a4` the sign tower; these
are used as stated (J5). (c) `a7` procedure P produces rational `c`, `r` with
`y_0 in B(c, r)`; `B(c, r) subset int K` is a finite conjunction of strict rational atom
checks (a6, J5). The entry is robust; the infinite chain is tight (Theorem 3.1). QED.

**The program** shows the finite count declines to zero (the membership test halts), and
two exact samples: `L = 2` accepts the atom `|L|^2 == 4`, `L = 3` rejects it. It also
shows, by `a6`-style case split, that the test's value is a Boolean function of the atoms.

## 6. Theorem 6.1 (kind (V) invariance, and integral saturation)

**Theorem 6.1 (kind (V) is invariant).** Let `p` in `Q[z]` satisfy `dp/dt = kappa p` along
the flow on `M` (a Darboux polynomial with cofactor `kappa`; `kappa = 0` for a first
integral). Then `B = { p = 0 } ∩ Sigma'` is forward invariant; for `kappa = 0` it is
invariant in both directions.

*Proof.* Along an orbit, `p(t) = p(0) exp( integral_0^t kappa )`. If `p(0) = 0` then
`p(t) = 0` for all `t`: the zero set is invariant. For `kappa = 0`, `p(t) = p(0)` for all
`t`, so `{p = c}` is invariant both ways. QED. The program checks the finite model:
`p -> p + h kappa p` keeps `p == 0`; `p -> p + h * 0` keeps `p` at its start value.

**Theorem 6.2 (integral saturation is invariant and decided at the start).** Let
`I = (E, |L|^2, ...)` be the exact polynomial integrals, `I : M -> R^k`. For a target
`Omega subset Sigma'` define the saturation `Omega* = { c in I(Sigma') : for every y in
Sigma', I(y) = c implies y in Omega }`. Then

1. `I(x0) in Omega*` implies `Phi(x0) in Omega` (`a7` Theorem 1);
2. `Omega*` is semialgebraic over `Q` (`a6`, J5), so membership of the rational vector
   `I(x0)` is a finite exact test;
3. the set `Sigma' ∩ I^{-1}(I(K))` is flow-invariant: `I` is constant on orbits.

*Proof.* (1) is `a7` Theorem 1 (J5), included for completeness. (2) is `a6` quantifier
elimination (J5). (3) `I(phi_t z) = I(z)` for a first integral, so the level set is a
union of orbits. QED.

**Consequence.** For the integral part of the boundary, invariance is *fully proved* (no
KAM, no stable-manifold theorem). The saturation makes the admission depend only on the
rational vector `I(x0)`, decided at the start. This is the one boundary kind whose
invariance is not a `sorry`.

## 7. Theorem 7.1 (least return time, partial maps, no Zeno)

**Theorem 7.1.** Let `K` be compact in `Sigma'`, the section transversal on `K`, and
`K_ret = K ∩ Dom F` closed in `Sigma'`. Then `tau : K_ret -> (0, infinity)` is `C^1` and
attains a positive minimum `tau0 > 0`. Hence the launch times `t_k` satisfy `t_k >= k
tau0`, so `t_k -> infinity`: there is no Zeno accumulation. The map `F` is partial (defined
only on `K_ret`); on `K \ K_ret` (the tail) its behaviour is section 8.

*Proof.* At a transversal crossing `rho(y) = 0`, `rho-dot(y) > 0`. By the implicit function
theorem the first positive zero `tau(y)` of `s -> rho(phi_s y)` is `C^1` in `y` near such
a `y`, and `F(y) = phi_{tau(y)}(y)` is `C^1` (J3). A positive continuous function on a
nonempty compact set attains its minimum, which is `> 0`. The cover of `K_ret` by boxes
with per-box lower bounds `t_lo,i > 0` (as in K5) makes `tau0 = min_i t_lo,i > 0`
decidable. Then `t_k = sum_{j<k} tau(y_j) >= k tau0` by induction. QED. The program shows
`T_k >= k tau0` by `repeats`.

**Remark 7.2.** The format *requires* `K_ret` closed and transversal (an atom of `K`). If
`K_ret` were merely open (a tangency at the boundary), `tau` could fall to `0` and Zeno
would return; the closedness is what rules it out. `F` is deliberately partial: `Dom F` is
a proper subset of `Sigma'`, and the format records the tail as section 8.

## 8. The all-time tail clause (reduction to M0/S2)

On `K_tail = K \ Dom F`, no further outward crossing occurs, and the orbit must be kept
floored for all later time. The tail certificate asserts, for every `z` in `K_tail`:
no outward crossing for all `t >= 0`, all gaps `>= d_T`, diameter `<= D_T`. This is exactly
`NOHIT(d_T)` from `z` (`m0-tail-spin-floor` Theorem A, J7): existence of a forward
invariant floored set through `z` is *equivalent* to `NOHIT(d_T)`, so all the content is in
the *finite description*. The invariant part is reached by kind (V) Hill-type objects
(`{E <= E_0} ∩ {|L|^2 >= c}`), but the *floor* on the pair gaps is not an integral, and the
finite description of the floor on the infinite tail is the open core of M0/S2 (the pair
spin floor). I keep it open: the tail clause is a named `sorry`
(`the_compact_tail_keeps_the_floor_for_all_time`).

## 9. Routing a rejected start

If `chi(x0)` rejects, the reason is a violated atom; the *sign pattern* of the `r` atoms is
itself a decidable description of a complementary family. So rejection is routed by the
same finite test, with no second procedure (program section 2, sample). The **meaningful**
routing — that every rejected rational start lies in one of the classified branches `B`,
`P`, `O` on the promise `X` — is exactly T3 coverage: the families partition `Sigma'`
decidably, but that the partition refines the `B/P/O` classification for every rational
start is open (`t3-bounded-class-coverage-obstruction`; `CORE-c4-t3.md`). Named `sorry`
(`every_rejected_rational_start_lies_in_another_decidable_family`).

## 10. What is proved, what is open

Proved by hand here (with the named joins J2-J4, J6-J8):

* **Theorem 3.1** soundness: accepted implies the orbit lies in `K` with floor `d_T` and
  diameter `D_T`, via T1 Theorem A. (reduction)
* **Theorem 4.1** tightness: non-strict inclusion is consistent; the strict box certificate
  is impossible. The old certificate is not reused.
* **Theorem 5.1** membership decidability for kind (V) (exact, rational) and via a1-a4 for
  algebraic starts; prefix mode for a general start.
* **Theorem 6.1** kind (V) invariance (Darboux / first integral), by hand.
* **Theorem 6.2** integral saturation: invariant, semialgebraic, decided at the start.
* **Theorem 7.1** least return time, partial maps, no Zeno.

Open (named `sorry`):

* **H-bd / S-exact (transcendental boundary kinds).** That a given rational start lies on a
  KAM torus, invariant graph or stable manifold is *not* decided by evaluating atoms; the
  format must verify the finite hypotheses of the named theorem at the start. Whether that
  always succeeds for the starts of D is H-bd (`a7` section 4) and the S-exact statement of
  K5 section 8. `c1-b5` holds the KAM step as a `sorry`.
* **Tail floor (M0/S2).** Section 8.
* **T3 exhaustiveness (routing).** Section 9.

**Strict closure is not claimed.** The node A is not closed: kind (T)/(S)/(G) invariance
rests on named theorems, the tail floor is open, and the routing exhaustiveness is T3.

## 11. Checks run

* `uv run chemlean three_bodies/leaves/b4-a-admission-tight-invariant-admission.chem.py`:
  13 theorems, none false; 5 rest on `sorry`, 4 on assumptions.
* `uv run chemlean --sorries ...`: lists the five gaps
  `the_tight_format_supplies_the_t1_hypotheses`,
  `the_kam_torus_the_invariant_graph_and_the_stable_manifold_are_invariant`,
  `a_compact_returning_set_has_a_least_return_time`,
  `the_compact_tail_keeps_the_floor_for_all_time`,
  `every_rejected_rational_start_lies_in_another_decidable_family`.
* Shown without `sorry`: the finite membership count, two exact rational membership
  samples, the flux bookkeeping (non-strict and strict), the covering of time by
  `repeats`, and the cofactor identity (kind (V)).
* Full tests, ruff, and `--sorries` on `general_theorem.chem.py` were not run, as
  instructed. This leaf edits no other file. Nothing is committed.
