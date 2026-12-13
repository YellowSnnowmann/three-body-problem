# h4-k5-tie-return-map-decision: the return map on the apocentre section and the U_c decision

Leaf `h4-k5-tie-return-map-decision` (core k5-tie; parent H7/H77 through
[note 187](../notes/187-b-apsidal-reflection.md), residue `U_c` of
[h77](h77-degenerate-apsidal-cases.md) sec 4). Kind: **new-math**.
Program: [h4-k5-tie-return-map-decision.chem.py](h4-k5-tie-return-map-decision.chem.py).

**Status: reduced.** The lemma asks for a rigorous decision procedure for `U_c` built
entirely from the first-return map on the apocentre section. This leaf **formulates** that
procedure precisely, **proves soundness of the return-state enclosures** (Theorem C) and
**proves the orbit classification is exhaustive and mutually exclusive** (Theorem D), which
is the part that needs no dynamics. It **does not decide** `U_c`: the classification is
reduced to the named open pieces `KM` (which branch occurs), the kick remainder `(Rem)`
(needed only for the escape/energy branch) and the exceptional sets `X, X'`. The task's
four-way partition is shown **not exhaustive** (it drops zero-speed escape), and `CLEAR`
is shown **not** to imply `S1` or `S2` of the tree. No unbounded recurrent orbit is
constructed; therefore **H77 is not refuted** here, and the bounded-only reading is refuted
only conditionally (through the sibling escape leaf, given its hypothesis H). Every
dynamical join is read. Under the repo's strict rule this is **not closure**.

This leaf is the `U_c` complement of the k5 tie route. The tie sign and the universal
residue certificate of the sibling `h4-k5-tie-*` leaves are an **algebraic** method for the
**apsidal** family, where `|nl|` and `|n^2 - l^2|` are bounded below. Note 187 sec 1 states
itself that it "does not control apsidal launches whose `|nl|` tends to zero", and sec 2
adjoins the reciprocals of `nl` and `n^2 - l^2` to make the arc argument run. `U_c` is
exactly where those reciprocals are unbounded and the algebraic method has no arc: it is a
dynamical, not a pole, problem. So the two routes are disjoint by construction, and `U_c`
needs a separate decision procedure. This leaf is that procedure, stated honestly.

## Joins made by reading, and sources

Nothing here is checked by a program except the scalar algebra of section 9.

* **J1. Units, symbols, `U_c`, the section.** The units of note 95 sec 1 as read in
  [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 0 to 1: `G(m1+m2)=1`,
  `K = 1 + gamma`, `B = |V|^2/2 - K/R`, `h^2 = |Y x V|^2 = S T` at an apsis,
  `P = S T/K`, `rho = gamma/(K nu)`, the conserved `E = eps + rho B - Psi`. `U_c` is
  `0 < P <= C0 (ln S)^(2/3)/K`. **Read** (through the r2 and r3 leaves), not re-derived.
* **J2. The certified polygon and its a posteriori bound.** The Euler polygon with dyadic
  rounding, its defect `delta`, the differential inequality `g' <= (2L+1) g + delta^2`, the
  Gronwall bound `2^n (a + c/Kg)`, and the bootstrap keeping gaps `>= 1/2`. Program-proved in
  [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md)
  sec 3.2 to 3.3 (its joins 3, 4). **Read**; this leaf's Theorem C is the return-state form
  of that bound.
* **J3. Existence, uniqueness and continuous dependence.** The flow `Phi_t` of the three-body
  field is a smooth flow on the open collision-free set `O` (equivalently: the ODE has a
  unique maximal solution through every state of `O`, depending continuously on data). Textbook,
  **not read**; a named sorry in the program (`flow_exists_unique_continuous`).
* **J4. The Poincaré section is symplectic.** The first-return map of a Hamiltonian flow to a
  transverse codimension-two section, in the induced coordinates, is symplectic (area
  preserving in the planar case). Textbook (Poincaré's section theorem), **not read**; a named
  sorry (`return_map_is_area_preserving`). Used only for structure, never as a proof of a
  branch.
* **J5. The trapping lemma.** Positive-speed escape certifiable from a finite state: Lemma A of
  [r3-k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md)
  sec 2 (hand proof, given H1 to H3). **Read.**
* **J6. The kick remainder `(Rem)`.** The same-exponent lower bound of
  [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) sec 6. **Read**;
  open. `HeggIE`, Roy-Haddow, Petrosky-Broucke, Neishtadt-type remainder theorems were **not
  read**; nothing here rests on them.
* **J7. `CLEAR` is not `S1`/`S2`; the fixed-`P0` split is false.** The logical points of
  [r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md)
  sec 5 and [H-ROUND3.md](H-ROUND3.md) k9. **Read.**

| Source | Status |
| --- | --- |
| note 187 sections 1 to 5 | read |
| notes 185 sections 6, 7; 186 sections 1, 4, 8 | read in part, through the k9 leaves |
| `r3-k9-uc-uc-*` leaves (near-exact, kick, escape, fall, P0) | read |
| `r2-g6b-low-spin-plunge-Uc`, `h77`, `h774` | read |
| Heggie 1975, Roy-Haddow 2003, Petrosky-Broucke, Neishtadt, Arnold-Kozlov-Neishtadt | **not read; nothing rests on them** |

## 0. The object, stated exactly

Fix rational masses with the first two unequal (H1 of note 187) and sum one, the floor and
hit distance of `general_theorem.chem.py` (distance one). A state is
`(q, u, Y, V)`: `q` the inner relative position, `u = q'`, `Y` the third body relative to the
pair centre, `V = Y'`, `R = |Y|`.

**The apocentre section.** `Sigma = { Y.V = 0, d(Y.V)/dt < 0 }` (outward-to-inward crossing,
`phi = Y.V`, `phi' = |V|^2 + Y.A < 0`). A launch of `U_c` lies in `Sigma`: at an apsis
`Y.V = 0` and `phi'(0) < 0` by the family's definition.

**The first-return map.** For `x` in `Sigma`, let `t_1(x)` be the first `t > 0` with
`phi(Phi_t x) = 0` and `phi' < 0` there, provided `Phi_t x` has all pair distances positive on
`(0, t]`. For `x` in its domain, `Phi(x) = Phi_{t_1(x)}(x)`, the next inward apocentre
crossing. `Phi` is defined where a return exists before any tangential touch or grazing.

**`U_c`.** The launch family with `0 < P = S T/K <= C0 (ln S)^(2/3)/K` (`P` the outer
semi-latus rectum of the Kepler model, `S = |Y|` the launch apocentre). It is a slice of
`Sigma` fixed by rational data alone: `S` rational, `V` rational perpendicular to `Y`, inner
data rational with `eps <= -1/4`.

**The exceptional sets.** `X = { x in U_c : min over the forward orbit of min_ij d_ij = 1 }`
(grazing), `X' = { x : phi = Y.V has a double zero before its first simple zero }` (a
tangential touch of the section). Both are read from the sibling near-exact-test leaf (its
sec 3.5).

## 1. What the lemma asks, and the shape of the honest answer

The lemma asks for a **computable first-return map** whose **sound enclosures** of the return
state feed a **classification** of the forward orbit into hit, certified escape, compact
motion, or an explicitly constructed unbounded recurrent orbit; the recurrent case would
refute H77; a phase-dependent-kick classification would need the same-exponent remainder
`(Rem)`; and the exceptional section and grazing cases must be handled without a fixed `P0`
and without the false implication `CLEAR ⟹ S1 or S2`.

The honest decomposition is:

* **Computability and sound enclosures (Theorem C).** Provable, modulo the textbook joins
  J2 to J4: the flow is computable, so `Phi` is computable with a computable modulus, and its
  output is enclosed by rational intervals that are **sound** (contain the true value).
* **The classification is a partition (Theorem D).** Provable from continuity alone; no
  dynamics. It is **5-way**, not 4-way.
* **Which branch occurs (the decision).** Reduced. It is `KM`. Certifiability splits by branch
  (Theorem E): hit and positive-speed escape are finitely certifiable; compact, zero-speed
  escape and recurrence are not, in general.
* **`(Rem)`.** Needed only where the classification reads the **energy** of the return
  (the kick route). Theorem D does not use it; Theorem E's escape branch does, through H.
* **The refutations.** `CLEAR ⟹ S1/S2` is refuted (logically). The fixed-`P0` split is
  refuted. H77 is **not** refuted: no recurrent orbit is constructed.

## 2. Theorem C: computable, sound enclosures of the return state

**Theorem C.** There is an algorithm that, on input a state `x` of `Sigma`, a precision
`2^-m`, and the rational data, either

* (C1) halts and returns rational open boxes `T ⊃ t_1(x)` and `Z_1 ⊃ Phi(x)` with
  `diam T <= 2^-m`, `diam Z_1 <= 2^-m`, together with a **certificate** that `phi` has exactly
  one simple zero with `phi' < 0` on the segment bracketing `t_1(x)`; or
* (C2) halts and reports `HIT` (some pair distance in a computed box is certified `< 1`); or
* (C3) runs for ever, only when `x` lies in `X ∪ X'` or a pair becomes deeply grazing.

**Proof (outline).** (i) *The flow is computable.* By J3 the maximal solution through `x` is
unique and depends continuously on `x`. The certified Euler polygon of J2 is a rational,
exactly-computed approximation of that solution, with a computed rational error bound
`eps_j → 0` as the step and rounding are refined (J2, its Gronwall bound `2^n (a + c/Kg)` and
the bootstrap on the gaps). So for every finite horizon `[0, H]` and every `2^-m`, finitely
many polygon steps produce a rational box enclosing the true state on `[0, H]`.

(ii) *The sign test.* `phi(t) = Y(t).V(t)` is a polynomial in the state. Along the polygon its
enclosure is computed with the state (J2). If a node has `phi > 0` certified and a later node
has `phi < 0` certified, then by the intermediate value theorem `phi` has a zero on the
segment between them. If on that segment `phi' < 0` is certified throughout, the zero is
simple and unique, and it is the first return after the outward crossing (the higher
pre-pericentre crossing `Y.V = 0` with `phi' > 0` is separated by the sign of `phi'`). This is
exactly the (A4) construct of J2's leaf, applied to `Phi` rather than to `HIT`.

(iii) *Soundness.* The boxes are built from the polygon's rational enclosure and the computed
error `eps_j`; the true state lies in them (J2) and the true `t_1` lies in `T` by (ii). So the
return time and state are enclosed, not merely approximated. Refining `j` shrinks `T` and
`Z_1` to any `2^-m` at a finite cost. If the sign test never resolves, then either `phi` has a
double zero (a tangential touch, `X'`) or a pair distance reaches the enclosure of `1` before
it resolves (grazing, `X`): (C3). This is the usual line between an open and a closed
condition (J2, sec 3.5). `QED`

**Computed structure (J4, used only for structure).** `Phi` is the first-return map of a
Hamiltonian flow to the codimension-two section `Sigma`; on the induced two-dimensional
coordinates it is symplectic (area preserving). The conserved energy `E` restricts `Sigma` to
a level set. This is what makes `Phi` a planar area-preserving map, not an arbitrary
map; it is used in section 6 to say what kind of statement the recurrent branch is.

**What is not in Theorem C.** `Phi(x)` is a **computable real**, not rational: at a return the
data are transcendental in general (J2, Theorem B fact 4). Rationality is lost after the first
return, so the exact algebraic sign tests at `t = 0` (J1) are not available at later returns;
`Sigma` membership (`phi' < 0`) is certified by the polygon instead. Join **J5 of the
near-exact-test leaf** (rational height descent of H73) is not read and is not assumed.

## 3. Theorem D: the orbit classification is a partition

**Theorem D.** Let `x` have a forward orbit that stays in the collision-free set with all pair
distances `> 1` (i.e. `x` is **NOHIT** for all time). Put `R(t) = |Y(t)|`,
`M = limsup_{t->inf} R(t)`, `m = liminf_{t->inf} R(t)`, each in `[0, inf]`. Then exactly one of
the following holds:

* **(D-compact)** `M < inf`. The closure of the forward orbit is compact; its omega-limit set
  `Omega(x)` is nonempty, compact and invariant. The motion is bounded.
* **(D-escape)** `M = m = inf`, i.e. `R(t) -> inf`. The third body escapes. If in addition the
  orbit enters the forward-invariant trapping region `W` of J5 at some finite time, the escape
  is **positive-speed** and certified; otherwise the escape is **zero-speed** (`R' -> 0`, the
  parabolic `P`-node case).
* **(D-recurrent)** `M = inf` and `m < inf`. Then `R` is unbounded above and returns to a
  bounded set infinitely often: there are `t_n -> inf` with `R(t_n) -> inf` and `s_n -> inf`
  with `R(s_n)` bounded. The orbit is **unbounded recurrent**.

If instead `x` is HIT (some `t >= 0` with `min_ij d_ij(t) <= 1`), it is in the separate
**HIT** class. HIT and (D-compact), (D-escape), (D-recurrent) are mutually exclusive, and
their union is every forward orbit with no pair collision.

**Proof.** If `x` is HIT, done. Otherwise NOHIT. `R: [0, inf) -> (0, inf)` is continuous
(J3). `M` and `m` exist in `[0, inf]`. Three exclusive cases: (a) `M < inf`; (b) `M = m = inf`;
(c) `M = inf`, `m < inf`. They are exhaustive because if `M < inf` we are in (a), and if
`M = inf` then either `m = inf` (b) or `m < inf` (c).

* (a) `R <= M` gives a closed bounded set containing the orbit; the flow is continuous on it
  (distances stay `> 1 >= ` margin, J3), so `Omega(x) = ∩_{T>0} closure{Phi_t x : t > T}` is a
  decreasing intersection of nonempty compact sets, hence nonempty and compact; it is invariant
  by continuity of the flow. This is (D-compact).
* (b) `R(t) -> inf` is the definition of escape (J5's Lemma A gives the positive-speed sub-case
  from the trapping region; the zero-speed sub-case is the complement, the `P`-node).
* (c) `M = inf` gives a sequence `t_n -> inf` with `R(t_n) -> inf` (the sup is attained along a
  sequence). `m < inf` gives a sequence `s_n -> inf`, after passing to a subsequence, with
  `R(s_n) <= m + 1` bounded. This is (D-recurrent). `QED`

**Remark (the task's four-way partition is not exhaustive).** The task lists
`{hit, certified escape, compact, recurrent}`. `(D-escape)` with zero speed is none of the
four: it is not compact, it is not a positive-speed escape, and (unlike recurrence) `R` does
not return to a bounded set. So the honest partition is **five-way**, and a decision procedure
that names only four classes silently drops the parabolic `P`-node. This is the first
correction this leaf carries.

**Remark (H77 is not refuted here).** H77's alternative (note 187 sec 1) is, per launch, a
disjunction: bounded diameter, or permanent positive-speed departure. Theorem D says this
disjunction is **false for (D-recurrent)** and for **zero-speed escape**, but this leaf does
**not construct** an orbit in either class. So the alternative stands, neither proved nor
refuted, on the strength of this work. The near-exact-test leaf sec 5 point 2 and the r2 leaf
sec 5 give the **mechanism** by which a phase-dependent kick would produce (D-recurrent)
orbits (kick changes sign in the inner phase, by the intermediate value theorem, and apocentres
exceed any power of `S`), but that rests on `(Rem)` and is conditional (section 5 below). No
recurrent orbit is exhibited. To refute H77 one must produce a `U_c` launch whose orbit is in
(D-recurrent); that is a construction this leaf does not have.

## 4. Theorem E: which branches are finitely certifiable

A **certificate** for a branch is a finite rational computation plus a finite proof, valid for
all time.

**Theorem E.** For a NOHIT launch of `U_c` off `X ∪ X'`:

* **HIT** is finitely certifiable: some polygon segment certifies `dt + 2 eps < 1`, so `d < 1`
  (J2, its sec 3.4). Off `X` the search halts (J2, Theorem A1).
* **(D-escape), positive speed** is finitely certifiable: integrate to a finite `T_1` with
  enclosures and check H1 to H3 of J5; then Lemma A of J5 gives `R(t) >= R_1 + (3v/4)(t-T_1)`
  for all `t >= T_1`, hence `R -> inf` with limiting speed `>= 3v/4 > 0`.
* **(D-compact)** is certifiable only by a **uniform** bound `R <= R_max` for all time, i.e. a
  barrier/H6-type argument, or the S2 certificate of the tree (a positive margin on all turns).
  A finite computation alone never certifies it: any finite run is compatible with a later
  excursion. In `U_c` the barrier has no uniform constant (`P -> 0`), so this is the open S2
  branch.
* **Zero-speed escape** requires certifying `R -> inf` with `R' -> 0`, i.e. the `P`-node
  equality at the escape threshold (P2 of the tree). No finite certificate is known; this is
  the zero-speed branch.
* **(D-recurrent)** is **not** finitely certifiable in general: infinitely many returns cannot
  be certified by a finite run, and no invariant-set construction (horseshoe, KAM torus with
  the right rotation number, or Aubry-Mather set) for `Phi` on `U_c` is available. This is the
  open `O1/O3` branch.

**Consequence (the decision is `KM`).** The procedure runs the HIT search and the escape search
in parallel (dovetail). By Theorem E it halts on the HIT set off `X`, and on the positive-speed
escape set. On the complement it runs for ever; that complement contains (D-compact),
zero-speed escape and (D-recurrent), and separating them is exactly `KM`
[J2, sorry `kepler_map_decision_problem_O3`]. So the lemma's decision procedure is **reduced**
to `KM`, not supplied.

## 5. The kick remainder `(Rem)`, and where the classification needs it

Theorem D uses no kicks: the partition is topological. A kick enters only when the
classification is asked to read the **energy of the return** — i.e. the escape/energy branch
and the r2-leaf mechanism for (D-recurrent).

**Statement of `(Rem)` (J6).** Let `delta(B)` be the true change of the osculating outer energy
from one apocentre to the next, with inner elements `(a, e, l0, varpi)` in a fixed compact set
`e in [e0, 1-e0]`, `a in [1/2, 2]`, outer semi-latus rectum `P` in `[P1, C0 (ln S)^(2/3)/K]`,
`S >= P^2`. Then

    | delta(B) - (A_1/rho) sin(l0 + 2 varpi) | <= o(1) A_1,   o(1) -> 0 as P -> inf,

uniformly, with `A_1 = gamma a^2 |Y_1| sqrt(pi) n^(5/2) (2/K)^(5/4) (P/2)^(3/4)
exp(-n P^(3/2)/(3 sqrt K))`, `n = a^(-3/2)`. The exponent is `2/3` of the outer fall time
(`P^(3/2)` in `P`); the remainder must have the **same exponent** `2/3` with a smaller
prefactor for the first term to dominate.

**Where it is needed, and where it is not.** It is needed for:

* the r2-leaf mechanism (kick beats binding, sign change by IVT) that would produce a
  (D-recurrent) or escape launch — a **conditional** construction, the strongest available
  negative result;
* certifying that the limiting outer energy is strictly positive in the escape branch, i.e.
  turning (D-escape) into positive-speed escape when the trapping region is not reached directly.

It is **not** needed for Theorem C (enclosures), Theorem D (partition), the HIT branch, or the
positive-speed escape branch reached through J5's trapping region (which assumes H1 to H3 but
not `(Rem)`). So `(Rem)` is a hypothesis of the **energy** reading, not of the decision
procedure.

**Status of `(Rem)` (J6).** Open. Its upper bound (`exp(-c P^(3/2))`) is Neishtadt-type and
not read; its lower bound with the exact exponent is the open exponentially-small-splitting
problem. `HeggIE`, Roy-Haddow and Petrosky-Broucke were **not read**; the leaf's own reading is
that they are physics-level asymptotic series, not remainder theorems. Nothing here rests on
them.

## 6. Exceptional section and grazing cases; no fixed P0; `CLEAR` is not `S1`/`S2`

* **Grazing (`X`).** If `min_ij d_ij = 1` exactly along the orbit, no finite enclosure
  separates `< 1` from `= 1` (J2, `a_grazing_distance_has_no_certificate`). The search does not
  halt. Whether `X` meets the rational launches is **open** and may be false (J2, sorry
  `rational_launches_avoid_the_exceptional_set`). Nothing in this leaf decides it.
* **Tangential touch of the section (`X'`).** If `phi = Y.V` has a double zero before its first
  simple zero, the sign test of Theorem C does not resolve. On `X'` the run does not halt
  (C3). This is a codimension-one set in the section, and it is `Phi`'s non-transversality.
* **No fixed `P0`.** The fixed-`P0` near/mid split is **refuted** (J7): `P0` is a function
  `P0(mu, S)` of the inner floor margin and of the prograde/retrograde sense, not a constant;
  the float evidence (about `11.9` at `S = 200`, `12.3` at `800`, prograde; at most `5`
  retrograde) is evidence only. This leaf therefore states `U_c` as one family and uses no
  `P0` threshold anywhere. The classification and enclosures are uniform in the launch; only
  the **certifiability** differs by branch.
* **`CLEAR` does not imply `S1` or `S2`.** A launch `CLEAR` on a finite window `[0, N]` says
  nothing about later times; `S1` and `S2` are certificates `D` must **produce**, not
  consequences of a finite window. This is refuted as worded (J7). In Theorem D language,
  `CLEAR` on `[0, N]` does not put the orbit in (D-compact) or (D-escape); it may still be
  (D-recurrent). No implication `CLEAR ⟹ S1/S2` is used here.

## 7. Consequences of both refutations, carried through

**Refutation 1 (the four-way partition).** `{hit, certified escape, compact, recurrent}` is not
exhaustive: zero-speed escape (the parabolic `P`-node) is outside all four (Theorem D remark).
Carried through: the decision procedure of section 4 must name **five** residual classes, and
the `P`-node is not absorbed into "escape" unless a positive-speed certificate exists.

**Refutation 2 (`CLEAR ⟹ S1/S2`).** False as worded (section 6). Carried through: no step of
Theorem C or Theorem E infers a global branch from a finite `CLEAR`; the compact branch is
certified only by a uniform bound, which `U_c` does not have at any fixed order.

**Not refuted: H77.** No (D-recurrent) orbit and no zero-speed escape orbit is constructed.
The mechanism (section 5) is conditional on `(Rem)`, which is open. So H77, and the
corresponding piece of the tie/pole route for the apsidal family, stand. This leaf's honest
position: `U_c` is **classified in principle** (Theorem D) and its return state is **enclosed
in practice** (Theorem C), but **not decided** (`KM`, `(Rem)`, `X`, `X'`).

## 8. Relation to the k5 tie

The tie sign and the universal residue certificate of the sibling `h4-k5-tie-*` leaves act on
the **apsidal** family (note 187 sec 1: `|nl| >= m_y`, `|n^2 - l^2| >= m_x` bounded below).
`U_c` is precisely the complement where `|nl| -> 0` (note 187 sec 1, last sentence). On `U_c`
the two quadratics `G, F` of note 187 sec 2 become near-coincident, and the pole comparison
degenerates; the residue ideal has no arc to run on. This leaf supplies the separate decision
procedure that `U_c` needs, so that the `k5-tie` core's obligation "handle `U_c`" is met by a
method of the right kind (dynamical, via `Phi`), not by appending an unproved bound on `R`.
The tie sign is **not** an input here, and no step of this leaf depends on it.

## 9. Program and checks

```sh
uv run chemlean three_bodies/leaves/h4-k5-tie-return-map-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-return-map-decision.chem.py
```

Both commands print:

    not finished (21 theorems; resting 4 on sorry, 17 on assumptions)

`--sorries` lists exactly `flow_exists_unique_continuous`, `return_map_is_area_preserving`,
`kepler_map_decision_problem_O3`, `kick_remainder_same_exponent`. The 17 "assumptions" are the
`given` nondegeneracy hypotheses of the identities; nothing else is assumed.

The program checks the scalar algebra: the return-map apse identities (the new apocentre is the
larger root; the section relation `T = 2 S B + 2 K`; monotonicity of the apocentre in the
binding), the radial-speed closure of the trapping region (J5), the **branch arithmetic** of
Theorem D (mutual exclusivity of the three `limsup/liminf` cases, and the remark that the
four-way partition drops zero-speed escape), the **same-exponent** bookkeeping of `(Rem)`
(successive exponential terms decrease by a factor equal to the first, so the remainder has the
same exponent with a smaller prefactor), and the `P0`-dependence identity (the plunge radius
`r_p = S T/(2K - T)` grows with `T`, so no constant `P0` exists). The four textbook/open steps
are the named sorries.

## 10. Why this is not closure

Under the repo's strict rule this leaf is **not closed**. Closure would need a second agent to
check the whole argument sound, with no `sorry`, no join made only by reading, no open
reduction and no missing case. The unshown pieces are: the computability of the flow (J3), the
symplectic structure (J4), the trapping lemma (J5), the kick remainder `(Rem)` (J6), and the
open decision `KM`; plus the read joins J1, J2, J7 and the notes. The classification (Theorem
D) is complete as mathematics; the enclosures (Theorem C) are complete modulo the textbook
joins; the decision (section 4) is genuinely reduced to `KM` and `(Rem)`. No false claim is
made: the four-way partition is corrected, the fixed-`P0` split and `CLEAR ⟹ S1/S2` are
refuted and carried through, and H77 is left standing.
