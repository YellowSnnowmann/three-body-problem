# b4-r-return-p2-boundary-interface: the R-versus-P2 interface at the circular limit (corrected)

Serves node **R** (the circular-limit branch) and the interface to node **P2**, residual
`r-return-r24` ("circular P2 boundary", `B-NONH-AUDIT.md` section 5). Kind: **integration**.
Files: this note and
[`b4-r-return-p2-boundary-interface.chem.py`](b4-r-return-p2-boundary-interface.chem.py).

**Status: proved-conditional, and no `sorry`.** The interface asked for is stated exactly. Both
certificates read **one functional** — the limit `B_inf` of the outer energy — and R's **exact**
degeneracy set is **exactly** P2's equality stratum `Sigma = {B_inf = 0}`. The earlier version of
this leaf asserted that R's **section-level** proxy `{B_s = 0}` **is** `Sigma`; that is **false**,
and section 3 corrects it: `{B_s = 0}` is a *different* stratum, shifted from `Sigma` by the tidal
correction, disjoint from it off the magic angle. The program checks the correction in exact
arithmetic. No rational P start is decided either way, no node closes, and `strict_closed` is
**false** (two hand joins read from the tree, J-D and J-U; no second-agent check has run).

What the lemma asks, and what this file does with it:

* **Asked.** State the exact interface between R's certificate at `e_inf = 0` (the circular limit)
  and P2's equality condition `Sigma = {Delta = 0}`, and confirm it does not smuggle in a P2
  proof. Leave the P2 existence and certificate to the P fleet.
* **Done.** Section 2 shows the two certificates are one functional, `B_inf`, read two ways; R's
  exact degeneracy is `Sigma`. Section 3 states which section quantities coincide and corrects the
  earlier stratum identification. Section 4 shows no P2 proof is smuggled and gives the precise
  obstruction: R has no independent route. Section 5 confirms no rational P start is decided and
  no open test can certify equality.
* **Superseded.** The earlier version of this leaf (same file names, 2026-12-13) rested on a named
  `sorry` for the p2 graph and identified `{B_s = 0}` with `Sigma`. That identification is wrong
  (section 3); with it removed the `sorry` is no longer needed.
* **Not done, and not this file's job.** Deciding whether a rational start has a zero-speed
  departure, or producing a certificate for one. That is the P fleet's (`CORE-c3-p2.md`).

## Sources, read status, joins

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R row, node P2 row, the B table, D to Q), `CONTINUE.md`, `leaves/README.md` R rows, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` section 5 (r-return) | read |
| [CORE-c3-p2](CORE-c3-p2.md) | read in full (the arena; the interface target) |
| [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md) | read in full (R's functional `B`, `B_inf = B_s + Ubar`, `b6`; joins J-D, J-U) |
| [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | read in full (R's first-leg dichotomy and boundary layer) |
| [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) | read in full (the first rung, the `Delta = D - Phi` convention, D4) |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | read in full (`Sigma = {Delta = 0}`, Theorems A, B, C1; Prop. D, E; sorries AN, GL) |
| [b4-r-return-parabolic-rational-locus](b4-r-return-parabolic-rational-locus.md) | read in full (`Z_sec`, the decoupled rational witness, the coupling defect) |
| [b4-r-return-return-induction-interface](b4-r-return-return-induction-interface.md) | read in full (node R's exact output (R) RETURN) |
| [r5-circular-limit](r5-circular-limit.md), [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | read in full (the circular limit; the outer motion is radial) |
| [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md), [b4-r-return-a5-completeness-for-r](b4-r-return-a5-completeness-for-r.md) | read (the `e_inf = 0` branch and the two non-start limits `v*`, `e_inf`) |
| note 16 (`16-b-radial-graph.md`) | **not read.** Its conclusions are hypothesis **H16** as `p2-equality-is-stable-manifold` states them; nothing here rests on note 16 beyond the existence of `v*`. |
| Chazy, McGehee, Marchal-Saari, GMPS, BFM, Pila-Wilkie | **not read.** Cited only as where a question lives; nothing here rests on them. |

Joins made by reading, checked by no program (`J-D` and `J-U`, the two the program rests on,
are also named at its top):

* **J-D (the outer-energy dichotomy).** R's fate is the sign of the outer-energy limit `B_inf`:
  escape if `B_inf > 0`, parabolic if `B_inf = 0`, turn if `B_inf < 0`. Read from
  `b4-r-return-statement-p-radial-circular` section 2 (eqs. (2.1), (2.2)) and
  `b4-r-return-radial-circular-p` section 5; not re-derived here.
* **J-U (the tidal correction).** `B_inf = B_s + Ubar(Y_s)` with the phase-averaged tide
  `Ubar = b6/S^3 + O(S^-4)`, `b6 = -C(1 - 3 e3^2)`, `C = G mu a^2 K/(4 m) > 0`. Read from
  `b4-r-return-statement-p-radial-circular` section 2 (eq. (2.3)) and sections 3 to 4 (eq. (4.1)).
* **J-3 (the Jacobi split, for Lemma A).** The Jacobi energy split `E = E_in + E_out + W` and the
  vanishing `E_out, W -> 0` on a zero-speed departure (r5 Facts 1.1, 1.2), so the limiting inner
  pair is bound; and the definitions of kind P (Chazy) and of the two outer-energy functionals.
* **J-S (the p2 definitions).** `Sigma = {Delta = 0} = {v = v*}` is the set of section states whose
  forward orbit has `R -> infinity`, `R' -> 0` (p2 Theorem A); `v*` is the unique such speed. Used
  only to name `Sigma`; no p2 graph or global read (the earlier version's sorry) is used.
* **J-L (the reading of section 1).** R's `e_inf = 0` branch is the zero-speed (parabolic)
  departure with radial outer motion (bounded `h`). Read from
  `r2-g6-r-circular-below-threshold-obstruction` section 3 and note 132 section 1; not re-derived
  here.
* No float run is used as proof.

## 0. The setting, and the two obligations made exact

Fix masses `m1, m2, m3 > 0`, `G = 1`, `E < 0`, and NOHIT with floor `d`. Jacobi data: inner pair
`(q, u)`, outer `Y, V`, `R = |Y|`, outward radial speed `v = R'`. At a section `R = S`,
`V = v e + b/S` with `e` a unit vector and `b ⟂ e` bounded; the section data is `d = (y, e, b)`,
`y = (q, u)` in the compact family `K` of note 16. `h = |b|` is the outer spin. The **outer
energy** is

    B = R'^2/2 - K/R + h^2/(2R^2) = V^2/2 - K/R,     K = m + m3,

and `B_s = B(S)`, `B_inf = lim_{R->inf} B` (the limit exists: `dB/dR = e.W = O(R^-4)`, integrable
on `R ~ t^(2/3)`).

**Node R's obligation** (LEAF_B tree, "R Exclude a last outward leg with no return"; the exact
restatement (R) RETURN is `b4-r-return-return-induction-interface` section 5): for every launch
`y` reached by the orbit, either `tau(y) < infinity` (a return), or the forward orbit is bounded
and floored. The second alternative is a global radius bound. A start that escapes fails both.

**Node P2's obligation** (LEAF_B tree, "Certify equality at the escape threshold"). On the
section family, put

    Sigma = {Delta = 0} = {v = v*(d; S)},

the set of section states whose forward orbit has `R -> infinity`, `R' -> 0` while staying in
`R >= S` (p2 Theorem A, J-S). By p2 Proposition E the global set of starts with a parabolic final
motion meets the section in `{Delta = 0}` **union its return-map preimages**. P2 asks to certify
the equality `Delta = 0` at the actual crossing.

**Kind P and the two sets.** A start has **kind P** when one body leaves with `R -> infinity`,
`R' -> 0`, and the other two stay a bound pair that never hits (Chazy's parabolic-elliptic final
motion). Let

    W       = {starts of kind P},
    Z       = W ∩ Q^n                     (rational kind-P starts; CORE-c3-p2 section 1),
    W_circ  = {x0 in W : the limiting inner binary is circular, e_inf = 0},
    Z_circ  = W_circ ∩ Q^n.

The circular condition is the inner-binary equality `L_in_inf^2 = L_circ(E)^2` (r5 Fact 1.3,
program `circular_limit_is_L_equal_L_circ`); `L_circ^2 = G^2 m1^3 m2^3/(2 m |E|) = mu^2 G m a`.

## 1. The branch of node R that meets P2

Node R's residual at the circular limit is the set of no-return legs whose limiting inner binary
is circular. On such a leg the outer speed tends to zero: a limiting **circular** pair carries a
fixed inner energy `E_in(∞) = E`, and the outer motion is radial with bounded outer angular
momentum `h = Y x V` (`r2-g6-r-circular-below-threshold-obstruction` section 3, from r5 Fact 1.2
and note 132 §1). So the leg is a zero-speed (parabolic) departure, and the section crossing at
its last outward leg is a point of `Sigma` with circular inner data. This is the reading the
strategy "Circular-limit first-leg test and forced eccentricity (node R, `e_inf = 0` branch)"
uses, and it is why R's residual there **is** the membership question for the P2 equality
boundary on the circular locus.

Two warnings, both from the read leaves, kept here because they bound the claim:

* `Sigma` is the **full** P2 boundary. It also contains the non-circular (`e_inf > 0`)
  departures. R at `e_inf = 0` is the **circular sub-locus** of `Sigma`, not all of it. The
  non-circular part is covered by the note-182 route and the transfer of statement P
  (`r2-g6-r-circular-below-threshold-obstruction` section 3 table); the circular part is the
  uncovered strip.
* A positive-speed escape (`B_inf > 0` at the last crossing) is a *different* no-return leg; it is
  not a zero-speed departure and is not in this branch. The Q-branch assumption "no positive-speed
  departure" (LEAF_B, D to Q) removes it, so on the B branch the only no-return leg that survives
  is the parabolic one, `B_inf = 0`.

## 2. The interface: one functional, two certificates

The heart of the interface is that R and P2 read the **same** functional, the outer-energy limit
`B_inf`, in two ways:

    R   decides the leg by  sign(B_inf):   > 0 escape,  = 0 parabolic,  < 0 turn   (J-D),
    P2  asks whether         B_inf = 0     at the actual crossing          (J-S, J-D).

So the set where R's certificate **cannot decide** is exactly the zero set `{B_inf = 0}`, and that
set is exactly `Sigma`:

    {B_inf = 0}  =  {Delta = 0}  =  Sigma.                                          (*)

This is definitional: `v*` is defined as the unique speed with `R -> infinity`, `R' -> 0`, which
is the same as `B_inf = 0` (the limit of `B` is zero iff the leg is parabolic). The program's
`all_three_are_read_by_one_functional` records the identity at the level of the definitions.
Read `(*)` at a **last** outward crossing (the case R meets, section 1), where there is no further
return: there `Delta = 0` and `B_inf = 0` are both the statement that the leg escapes parabolically.
At an earlier crossing the identification is only for the local stable set; the global set adds the
return-map preimages (p2 Proposition E, the `GL` gap), which section 4 keeps open and which is why
the interface is stated on `Q^n`.

**Lemma A (definitional; proved by hand, resting only on join J-3).** Let `x0` be a rational start
with `E < 0`, NOHIT, and no positive-speed departure, reached by the orbit at its last outward
leg. Write `R_circ(x0)` for "node R's obligation holds for `x0` on the circular branch" — i.e.
`x0` has no last outward leg with no return at `e_inf = 0`. Then

    R_circ(x0)   ⟺   x0 ∉ W_circ   ⟺   x0 ∉ Z_circ.
    Consequently, on Q^n,   R_circ holds for every x0   ⟺   Z_circ = empty.

*Proof.* A "last outward leg with no return at `e_inf = 0`" is a final leg that runs to
`R -> infinity` with `R' -> 0`, outer speed to zero, and circular limiting inner binary. Its
inner pair is **bound**: by the Jacobi energy split `E = E_in + E_out + W` with `E_out -> 0`,
`W -> 0` (r5 Facts 1.1, 1.2), the limiting inner energy is `E_in(∞) = E < 0`. It never hits by
NOHIT. So the leg is exactly a kind-P final motion with circular limiting binary — that is, by
the definition of kind P, `x0 ∈ W_circ`. Its negation on the rational starts is `Z_circ = empty`.
The only input beyond the definition is the Jacobi split and the vanishing of `E_out, W` on a
zero-speed departure, which are r5 Facts 1.1 and 1.2 (join J-3). `QED`

**The general-branch form.** Without the `e_inf = 0` restriction, the same argument over the
whole B branch gives the lemma's stated form: node R's exclusion on the B branch holds for every
rational start **iff** `Z = W ∩ Q^n` is empty. Lemma A is its restriction to the circular locus,
where the first-leg notes stop (section 1).

Lemma A alone is a tautology. What turns it into a statement *about the section* — and hence into
a P2 problem rather than a definition — is the identification `(*)` plus the section read of
section 3.

## 3. The interface at the section, and the corrected stratum identification

The section-level observables are R's `B_s` and P2's `Delta = v - v*`. Both are read off the same
section data `(S, d, v)`, and the exact coincidences are checked in the program:

| R's certificate reads | P2's certificate reads | coincidence (program) |
| --- | --- | --- |
| the section `R = S`, data `d = (y, e, b) in K` | the same section and family | by construction |
| radial speed `v = R'` | `v` in `Delta = v - v*` | same symbol |
| the critical speed `v*` (a NONALG import, `b4-r-return-a5-completeness-for-r` section 5) | the unique speed with `R -> inf`, `R' -> 0` (p2 Theorem A) | same `v*` (J-S) |
| outer energy `B_s = v^2/2 - K/S + b^2/(2S^2)` | `F(0) = v^2 + b^2/S^2 - 2K/S`, `D = S F(0)` (`b4-x` section 1) | `D = 2 S B_s` (`the_section_energy_is_the_b4x_functional_over_two_S`) |
| the inner limit `e_inf` (a second NONALG import, `a5` section 5) | the circular condition `L_in_inf^2 = L_circ(E)^2` | r5 Fact 1.3 (`circular_limit_is_L_equal_L_circ`) |
| rational starts `Q^n` | the global set `Z = W ∩ Q^n` | same set |

**The correction (this is what the earlier version got wrong).** The earlier version wrote
`{B_s = 0} = {D = 0} = Sigma` and called the section-zero stratum "P2's equality stratum". That
is false. `Sigma = {D = Phi}` (b4-x section 4: `x in Sigma iff D = Phi`, `Phi = D` at `v*`), not
`{D = 0}`. The two section strata differ by the tidal correction, and the program checks the
arithmetic:

* `B_inf = B_s + Ubar` (J-U). If both `B_s = 0` and `B_inf = 0` then `Ubar = 0`
  (`both_section_strata_force_the_tide_to_vanish`). So `{B_s = 0} ∩ Sigma ⊆ {Ubar = 0}` (exact).
* With the leading tide `Ubar = b6/S^3`, `S > 0`, both conditions force `b6 = 0`
  (`off_the_magic_angle_the_two_strata_are_disjoint`). Since `Ubar = b6/S^3 + O(S^-4)` and
  `b6 != 0` off the magic angle `e3^2 = 1/3`, `Ubar` does not vanish for large `S`; so for
  `S >= S0` the section-energy stratum `{B_s = 0}` and `Sigma` are **disjoint**.
* On `Sigma` the section energy is the shifted level `B_s = -Ubar = -b6/S^3 + O(S^-4)`
  (`on_the_equality_stratum_the_section_energy_is_the_tidal_shift`), a definite nonzero level off
  the magic angle.
* The b4-x first rung gives the same shift: `Phi = d_4 S^-2 + d_6 S^-3 + O(S^-7/2)`, so
  `Sigma = {B_s = Phi/(2S)} = {B_s = d_4/(2 S^3) + d_6/(2 S^4) + ...}`
  (`the_first_rung_places_the_stratum_at_the_shifted_level`).
* On the section-energy stratum `{D = 2 S B_s = 0}` the defect is `Delta = -Phi = -d_4 S^-2 + ...
  != 0` when `d_4 != 0` (b4-x D4; `on_the_energy_zero_stratum_the_defect_is_the_first_rung`).
  So `{B_s = 0} ∩ Sigma = {Phi = 0}`.

For the circular 1:3 binary in its orbit plane (`m1, m2, m3 = 1, 3, 2`, `a = 1`) the two leaves'
leading coefficients tie: `d_4 = 9/16` and `b6 = -9/32 = -d_4/2`, so the shift is
`d_4/(2 S^3) = 9/(32 S^3)` (`the_circular_one_three_shift_is_d4_over_two_S_cubed`). In the
**decoupled** model there is no tide, `Ubar = 0`, and the two strata do coincide,
`Sigma_dec = {B_s = 0}`; the exact rational point `K = 2`, `S = 4`, `v = 1`, `b = 0` is on it
(`the_decoupled_model_has_coincident_strata`). So the earlier version's identification was a
**decoupled-only** statement, carried over to the coupled problem by mistake.

**The interface, stated exactly.** On `Q^n`, at the circular locus,

    R_circ  ⟺  Z_circ = empty
            ⟺  no rational start has its last outward crossing with B_inf = 0 and e_inf = 0
            ⟺  R's exact degeneracy set {B_inf = 0} = Sigma carries no rational point (circular),
            ⟺  P2's equality is decided "not on Sigma" for every rational start, at the circular
               branch.

And the lemma's disjunction: R's exclusion there holds **iff** `Z_circ = empty` **or** every
`x0 ∈ Z_circ` is certified as a rational P start (P2 equality plus the P3 tail clearance), a
certificate the P fleet produces. R supplies neither arm; it supplies only the equivalence.

## 4. Why the interface does not smuggle in a P2 proof, and the precise obstruction

The interface is an identity of obligations, not a proof of either. Read direction by direction:

* **`R_circ ⟹ Z_circ = empty` uses nothing about `Sigma`.** It is Lemma A, a definition. It does
  not prove `Z_circ` is empty; it relabels "R holds on rationals" as "`Z_circ` is empty". A closed
  proof of R at the circular branch would still have to show `Z_circ = empty` (or build the
  certificate) — the open existence question.
* **`Z_circ = empty ⟹ R_circ` is the same relabelling backwards.** It does not prove R; it says
  the emptiness, once shown, is exactly what R needs.
* **No step assumes `Z_circ = empty` to prove R, and no step assumes R to prove P2.** The two
  sides are complementary (`x ∈ Sigma` for P2, `x ∉ Sigma` for R), and `(*)` prevents using one
  as the other.

**The precise obstruction.** Because the two certificates read the *same* functional, R at the
circular limit has **no independent route**. R's certificate would have to decide the sign of
`B_inf` with a positive margin at every rational section state; a uniform positive margin on the
zero set would be exactly a computable separation `phi` for `Sigma` (`c3-p2-s2-l1`), and no robust
(interval/perturbation) verifier accepts a P start (`c3-p2-s2-l6` Theorem R). So:

* R's **executable** certificate reads the section value `B_s` and the first tidal coefficient; it
  separates escape from turn only off the boundary layer `|B_s| = O(S^-3)` (b4-r-return-radial-
  circular-p section 5), and `Sigma` lies **inside** that layer (`B_s = -b6/S^3` on `Sigma`). So
  R's finite-order test cannot resolve `Sigma`.
* R's **exact** criterion degenerates exactly on `Sigma`; deciding it is deciding whether the zero
  set of `B_inf` meets `Q^n`, which is P2's existence question.

The in-repo refutations of the candidate shortcuts confirm this and are inherited, not re-proved:

* **Measure and codimension are dead.** `Sigma` has empty interior (p2 Theorem C1: it is a `C^1`
  hypersurface of codimension one) and is null; rational starts are themselves countable-null, so
  neither nullness nor codimension excludes them (`r7-soft-exclusion-impossible`, cited in
  `r2-g6-r-circular-below-threshold-obstruction` section 6; `CORE-c3-p2` section 4.2).
* **No open or robust test decides equality.** No interval/perturbation verifier can accept a P
  start (`c3-p2-s2-l6`, Theorem R); no other first route exists
  (`r2-g5-p2-no-open-certificate-for-equality`). So R's boundary certificate cannot be a search
  that brackets `v*`.
* **The grid/Liouville route is dead** (`C(H) > 2H + 5`, `r2-g6-r-ch-exponent-chain`), and the
  Pila-Wilkie route gives sparsity, never emptiness (`CORE-c3-p2` section 4.2).
* **Even full success of the ladder decides `Z_sec`, not `Z`**: a rational start whose last leg
  comes after a return has an irrational crossing state (the `GL` gap), which is why the interface
  is stated on `Q^n` and not only on rational section states.

Hence "the interface does not smuggle in a P2 proof" is not a slogan here: every candidate
in-repo shortcut to R at the circular limit is either the definitional relabelling (Lemma A,
`(*)`) or is refuted, and the residual is exactly the P2 equality question, handed on.

## 5. No rational P start is decided; no open test certifies equality

The interface deliberately decides nothing about membership.

* **Existence is open, both ways.** No rational start is shown to lie in `W_circ` (or in `W`), and
  none is shown not to. `CORE-c3-p2` section 4: "No rational point of `Sigma` is known, and none is
  excluded in the generic case." The decoupled model **does** have an exact rational point on its
  separatrix — `K = 2`, `S = 4`, `v = 1`, `b = 0`, exact
  (`b4-r-return-parabolic-rational-locus` Theorem 4.1) — but it is **not** on the true stratum: the
  coupling defect `Ubar = b6/S^3` shifts `B_s` off the decoupled value by a definite amount (that
  leaf's section 4.2, and section 3 here). So the decoupled witness is not routed to P2 and is not
  a rational P start.
* **The certificate half is open in the same way.** `Z` is decidable iff a computable separation
  `phi` exists (`c3-p2-s2-l1`), and no robust verifier accepts P (`c3-p2-s2-l6`); so "a certificate
  for a rational P start" is, at present, only an exact closed equality certificate, which no
  result supplies.
* **No open test can certify equality.** The equality `v = v*` (equivalently `B_inf = 0`) is not
  decidable by any open computation (`Sigma` has empty interior; LEAF_B P2 row: "narrow brackets
  do not prove equality"; `c3-p2-s2-l6` Theorem R). This is the same statement R's boundary
  certificate meets: it is non-open.

This file decides neither side. It states that node R at the circular limit **is** this question,
and that the question belongs to the P fleet.

## 6. What is shown, what is not, and the sorries

**Shown here by hand, modulo joins J-3, J-D, J-U:** Lemma A (section 2), the branch reading of
section 1, the correction of section 3, and the "does not smuggle" argument of section 4.

**Shown by the program, exact arithmetic, no float:** the section-functional identity `D = 2 S B_s`
(`the_section_energy_is_the_b4x_functional_over_two_S`); the fate criterion (`the_fate_is_the_sign_
of_the_outer_energy_limit`); the interface identity and the strata relation
(`all_three_are_read_by_one_functional`, `both_section_strata_force_the_tide_to_vanish`,
`off_the_magic_angle_the_two_strata_are_disjoint`,
`on_the_equality_stratum_the_section_energy_is_the_tidal_shift`,
`the_first_rung_places_the_stratum_at_the_shifted_level`,
`on_the_energy_zero_stratum_the_defect_is_the_first_rung`); the decoupled coincidence
(`the_decoupled_model_has_coincident_strata`); the circular 1:3 shift
(`the_circular_one_three_shift_is_d4_over_two_S_cubed`); and the circular condition on Kepler
samples (`circular_limit_is_L_equal_L_circ`).

**Named sorry, none.** The earlier version's sorry `the_p2_graph_and_the_global_read` (the p2
graph and the global read) is gone: the corrected interface uses only the *definitions* of `v*`
and `B_inf` and the two hand joins J-D, J-U. The p2 graph (H16, J1 to J9 of
`p2-equality-is-stable-manifold`) and the global read (Prop. E; sorry `GL`) are still needed by the
P fleet for the *existence* of `v*` and the transport to later crossings; nothing here rests on
them.

**Not shown, owned elsewhere:** the p2 graph and Prop. E (`GL`) are the P fleet's; statement P
(`b4-r-return-statement-p-radial-circular` section 8) and the transfer are separate open leaves;
the H16 invariant bound is the H fleet's.

**Not claimed:** that R holds or fails at the circular limit; that P2 holds or fails; that a
rational start has (or has not) a zero-speed departure; that `Sigma` carries or avoids a rational
point; that node R or node P2 closes.

## 7. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-r-return-p2-boundary-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-p2-boundary-interface.chem.py
uv run ruff check three_bodies/leaves/b4-r-return-p2-boundary-interface.chem.py
uv run ruff format --check three_bodies/leaves/b4-r-return-p2-boundary-interface.chem.py
```

Recorded exactly. `chemlean` prints the `@main` line then

    three_bodies/leaves/b4-r-return-p2-boundary-interface.chem.py: ok (12 theorems; resting 8 on assumptions)

`--sorries` prints the same `ok (...)` line and lists **nothing** (no named sorry). The 8
"assumptions" are the `given` hypotheses of the eight conditional-exact theorems. `ruff check`
prints `All checks passed!`; `ruff format --check` prints `1 file already formatted`. No float run
is used. The general-theorem `--sorries`, pytest and repo-wide ruff are the final judge's; no file
outside this leaf's two files was changed.

## 8. Verdict on the lemma

The interface is stated exactly, and it is now **one functional, `B_inf`, read two ways**: R asks
for its sign, P2 asks whether it vanishes, so R's exact degeneracy set is exactly `Sigma`. The
earlier version's identification of R's **section-level** proxy `{B_s = 0}` with `Sigma` was
wrong; the corrected statement is that `{B_s = 0}` is a different stratum, shifted from `Sigma` by
the tidal correction `-b6/S^3` (equivalently `d_4/(2 S^3)`), disjoint from it off the magic angle
and coincident only in the decoupled model. The section quantities that do coincide — the section
`(S, d)`, the speed `v`, the critical speed `v*`, the functional `D = 2 S B_s`, the rational set
`Q^n`, the circular condition `L_in^2 = L_circ^2` — are named and machine-checked. No P2 proof is
smuggled in; the precise obstruction is that R has **no independent route**: its exact degeneracy
set is `Sigma` itself. The P2 existence and certificate are left to the P fleet, and **no rational
P start is decided**.

`status = proved-conditional`; `strict_closed = false` (the joins J-D, J-U, J-3, J-S are made by
reading, and no second-agent sound check has run; there is no `sorry` and no open reduction).
