# b4 T3 coverage obstructions (r56, r57, r58)

Node T3 of [LEAF_B.md](../../LEAF_B.md), in the f-foundations group (exact algebra and
computability / validated computation). This leaf covers the three residuals
**f-foundations-r56** (`t3-bounded-class-coverage-obstruction`), **f-foundations-r57**
(`t3-negative-energy-zero-measure-exceptional-set`) and **f-foundations-r58**
(`t3-rational-halting-reduction`). Program:
[b4-f-foundations-t3-coverage-obstructions.chem.py](b4-f-foundations-t3-coverage-obstructions.chem.py).

Status: **reduced.** No parent claim closes. Parts are proved, parts are refuted, and the
one shared residue (T3 coverage) is neither proved nor refuted. T3 coverage, and so the
`sorry` `what_is_left_is_open` of `general_theorem.chem.py`, stays open. This file re-checks
the three sources, carries four corrections (Section 5), and adds three results the sources
do not state in this form: Proposition 5 (a dense orbit kills the last slice-box residue),
Theorem D (which sharpens r57 Proposition E from `tau = 2` to `tau > 1`: the r57 exceptional
set is comeager with every rational, and for `tau > 1` null, unconditionally) and Theorem E
(the elementary method reaches exactly `tau > 1`). It adds no assumption and
uses no float.

## 0. The cluster statement and status

Let `X` be the T3 promise set: rational starts with `E < 0`, no hit at any `t >= 0`, and no
escape with positive limit speed. Let `B`, `P`, `O` be the bounded, escaping and oscillatory
kinds (`t3-necessary-semidecidability.md`, section 1). Assume the Chazy trichotomy
`X = B u P u O` (J8). By Theorem A of `r2-g9-t3-coverage-reduction.md`, T3 (a decidable
verifier list sound on `X` and complete on `B`, `P`, `O`) is equivalent to: `B`, `P`, `O` are
each r.e. relative to `X`.

The cluster attacks three proposed routes to T3 coverage.

* **R-box.** A certificate is an invariant set of finitely many validated boxes. Residual r56.
* **R-meas.** A measure, category or Diophantine fact says that almost every start, or every
  rational outside an exceptional set, is covered. Residual r57.
* **R-hard.** A total computable map from machine codes to rational starts in `X` splits `B`
  from `O`. If it exists, T3 is impossible. Residual r58.

**Lemma (T3 coverage obstructions).** (i) R-box is empty in full phase space: no finite union
of boxes is flow-invariant. On a regular energy slice strict box covering is impossible
(Prop 4) and a dense orbit forbids every proper exactly invariant box (Prop 5, new); only
exact equality in the slice remains, and it needs no dense orbit, which is open. (ii) R-meas,
as stated, is false: the Diophantine exceptional set is comeager and contains every rational,
and for `tau > 1` it is null, unconditionally (Theorem D). This neither covers nor excludes
three-body data (Section 3.4). (iii) R-hard is neither proved nor refuted; three propositions
reduce it to (EX), (TAIL), (BND), and T3 and (RED) refute each other (Section 4). Consequently
none of the three routes yields T3 coverage, and whether `B`, `P`, `O` are r.e. relative to
`X` remains open.

## 1. Sources, read and quoted

Opened and read for this leaf:

* The three residuals: `t3-bounded-class-coverage-obstruction.md` and program;
  `t3-negative-energy-zero-measure-exceptional-set.md` and program;
  `t3-rational-halting-reduction.md` and program.
* `r2-g9-t3-coverage-reduction.md` (Theorem A, Theorem B, Propositions C and D);
  `r2-g9-t3-rational-points-on-thin-sets.md`; `t3-necessary-semidecidability.md`;
  `leaves/README.md`; `leaves/ROUND2.md` section g9-t3; `CORE-c4-t3.md`; `LEAF_B.md`;
  `CONTINUE.md`.

Textbook or paper steps that are **named sorries and were not read**: the Liouville and
divergence theorems for polyhedral sets (J1); existence of regular boundary points (J2); `D`
open, connected, `a` analytic (J3); flow-invariance of the induced Liouville measure on a
regular energy level (J4); Khinchin, badly approximable numbers are null (J5); dimension
theory of semialgebraic sets (J6); validated Taylor integration making the flow computable on
`X` (J7). Chazy's trichotomy (J8) is inherited as a hypothesis. Alekseev, Moser and the
undecidability literature (Moore, Smale, Cubitt) are **quoted from memory, not read**; nothing
rests on them. The Baire, Borel-Cantelli and p-series arguments of Section 3 are elementary
and written out. No float run is used.

Joins made only by reading (no program checks them):

* **A1.** The finite "into itself means onto" model (program part A1) stands for the continuous
  measure argument; the passage is by counting measure, not by the program.
* **A2.** The four-case flux analysis of Theorem 1 is hand-proved; the program checks the exact
  algebraic identities it uses.
* **A3.** The telescoping and p-series bounds of Theorem D are hand-proved for the infinite
  series; the program checks per-term inequalities and finite partial sums.
* **A4.** Propositions 6 to 8 (recursion theory) are hand-proved; the program checks only the
  toy machine of Prop 7.
* **A5.** The assembly in Section 6 is by reading, not machine-checked.
* **A6.** Proposition 5 is a topological lemma, hand-proved; the program checks only the finite
  cycle model (part A2 of the program).
* **A7.** The measure step of Theorem D uses the union bound and `sum k^-tau < infinity` for
  `tau > 1`; the program checks the per-denominator bound and the partial sums for `tau = 2, 3,
  4`. The "comeager" and "dense" steps are hand (Baire), not machine-checked.

## 2. r56: the box-invariance obstruction

### 2.1 Theorem 1 (no box is flow-invariant)

Three bodies in `R^d`, `d = 2` or `3`, masses `m_i > 0`, `G = 1`. Remove the centre of mass:
`V = {q: sum m_i q_i = 0}`, `dim V = n` (`n = 4` planar, `6` spatial). Phase space is `V x V`.
`D` is the set of `q in V` with all `q_i` distinct. The field is `F(q,v) = (v, a(q))` with
`a_i(q) = sum_{j != i} m_j (q_j - q_i)/|q_j - q_i|^3`, homogeneous of degree `-2` and real
analytic on `D`; `D` is open and connected (J3).

A *box* is a product of intervals in fixed linear coordinates on `V x V`; a polytope facet
lies in a hyperplane `{(q,v): alpha(q) + beta(v) = c}` with `(alpha, beta)` a nonzero pair of
linear forms on `V`. Boxes are the case of coordinate normals.

**Theorem 1.** Let `P` be a finite union of closed bounded boxes with nonempty interior, `P`
inside `D x V`. Then `P` is not forward invariant: some `p in P` and `t > 0` have `phi_t(p)`
outside `P`. This holds in every choice of linear coordinates and for every finite union of
polytopes.

*Proof.* Step 1 (flux sign). Let `p` be a regular boundary point in the relative interior of a
facet with outward normal `n` (J2). If `F(p).n > 0` then `phi_t(p)` is outside the half-space
for small `t > 0`, hence outside `P`. So forward invariance gives `F.n <= 0` at every regular
boundary point.

Step 2 (flux sum). `F` is smooth near the compact `P`, and `div F = 0` because `a` does not
depend on `v` (J1). The divergence theorem over the polyhedral set `P` gives the boundary
integral of `F.n` equal to the integral of `div F`, which is `0`. The integrand is `<= 0`, so
`F.n = 0` almost everywhere on the boundary, hence by continuity `F.n = 0` on every regular
facet piece `W`, a nonempty relatively open subset of one hyperplane `H`.

Step 3 (no facet piece has zero flux). On `H` the flux is `f(q,v) = alpha(v) + beta(a(q))`. It
is not identically zero on any nonempty relatively open `W`. Four cases.

*Case 1:* `beta = 0`, `alpha != 0`. Then `H = {alpha(q) = c}` and `f = alpha(v)` with `v` free
on `W`; `f` takes nonzero values. Contradiction.

*Case 2:* `beta != 0`, `alpha` not a multiple of `beta`. There is `w in V` with `beta(w) = 0`
and `alpha(w) != 0` (else `ker beta` is inside `ker alpha`, so `alpha = c beta`). Move `v` to
`v + s w` along `H`; `f` changes by `s alpha(w) != 0`. Contradiction.

*Case 3:* `alpha = k beta`, `k != 0`. In `H`, `beta(v) = c - k beta(q)`, so
`f = k(c - k beta(q)) + beta(a(q)) = g(q)`. The point `q` ranges over an open set of `V` on
`W`, so `g = beta(a) - k^2 beta + k c` vanishes on an open set, hence on all of `D` (analytic,
`D` connected, J3). Pick `q_0 in D` with `beta(q_0) != 0`. Along `q = s q_0`,
`a(s q_0) = s^{-2} a(q_0)` (homogeneity; checked exactly in the program), so
`g(s q_0) = s^{-2} beta(a(q_0)) - k^2 s beta(q_0) + k c`, whose absolute value tends to
infinity because the `s` term dominates. Contradiction.

*Case 4:* `alpha = 0`, `beta != 0`. Then `H = {beta(v) = c}`, `q` is free on `W`, and
`f = beta(a(q))` vanishes on an open set of `q`, hence on `D`. Extend
`beta(x) = sum b_i . x_i`, choosing the extension with `sum b_i = 0` (so `w in V`; the
choice is unique), and put `w_i = b_i / m_i`. Since `a_i = -(1/m_i) dU/dq_i` for
`U = -sum_{i<j} m_i m_j / r_ij`, we get `beta(a(q)) = -dU(q)[w]`. So `dU(q)[w] = 0` on `D`.
Along the line `q + t w`, a moving pair (`w_i != w_j`) collides for at most one `t`, and a
fixed pair (`w_i = w_j`) has constant distance; so the line meets `D` in finitely many open
intervals and `U` is constant on each. The moving set is nonempty because `beta` is nonzero on
`V`, so not all `w_i` are equal (checked in the program). As `t -> +infinity` on the unbounded
final interval the moving terms tend to `0` and the fixed terms do not change, so `U` equals
the fixed-part sum there, hence on that interval `sum m_i m_j / r_ij(q + t w)` is `0`. But each
moving term is positive. Contradiction.

Step 4. `P` has a regular boundary point, so Step 2 gives a facet piece `W` with zero flux,
contradicting Step 3. QED.

Remarks. The reduction to `V` matters: in unreduced coordinates the face `v_cm = c` has zero
flux because `sum m_i a_i = 0`, and is invariant. A compact trapping region with strictly
inward flux is impossible by the same Liouville argument. The flow preserves `E` and the
angular momentum, so boxes drawn *in a slice* are not covered by Theorem 1; that is S3, and
Propositions 4 and 5 give its two halves.

### 2.2 Corollary, and the box class is empty

Reading Theorem 1 literally: a certificate that is "an invariant set of finitely many validated
boxes" in full phase space, in any linear coordinates, never certifies any start. This does not
say `B` is not r.e.; it says this certificate class is the wrong class. Real computer-assisted
boundedness proofs use integrals (the energy surface), invariant tori, or normal forms, not box
invariants. **Correction C1.** The source leaf concludes "the box-cover certificate certifies
nothing". That is true only for the full-phase-space box-invariance class; slice boxes are a
different class and are handled by Propositions 4 and 5.

### 2.3 Proposition 2 (time-T map: into itself means onto)

**Proposition 2.** Let `phi` be a volume-preserving homeomorphism of `R^N` (for example the
time-`T` map of a Hamiltonian flow) and `P` a compact set equal to the closure of its interior.
If `phi(P)` is inside `P` then `phi(P) = P`. If `phi(P)` is inside the interior of `P`, then
`P` is empty.

*Proof.* `P` minus `phi(P)` is relatively open in `P`; a nonempty relatively open subset of a
closure-of-interior set contains an open set, hence has positive volume. But `vol(phi(P)) =
vol(P)`, so `P` minus `phi(P)` is empty. For the second claim, `phi(P)` is compact inside the
open set `int P` and equals `P` up to a null set, so `phi(P) = P`; then `P` lies in `int P`,
impossible for a nonempty compact set. QED. (The program checks the finite model.)

Use: an interval computation that checks `phi_T(P)` lies *strictly* inside `P` cannot succeed.

### 2.4 Proposition 4 (strict box covering is impossible in a regular energy slice)

**Proposition 4.** Let `Sigma = {E = E_0}` be a regular energy level of the three-body
Hamiltonian, carrying the induced Liouville measure `mu` (`mu(A) = int_A d sigma / |grad E|`),
which the flow preserves (J4). Let `P` be a compact subset of `Sigma`, equal to the closure of
its relative interior in `Sigma`, with nonempty relative interior. Then for no `T > 0` is
`phi_T(P)` contained in the relative interior of `P`.

*Proof.* The relative boundary of `P` in `Sigma` lies in a finite union of smooth hypersurfaces
(the intersections of the box faces with `Sigma`), so it is `mu`-null; hence
`mu(P) = mu(int_Sigma P)`. If `phi_T(P)` is inside `int_Sigma P`, then
`mu(P) = mu(phi_T(P)) <= mu(int_Sigma P) = mu(P)`, so `int_Sigma P` minus `phi_T(P)` is an
open set of measure zero, hence empty (`mu` has positive density on relative open sets). Then
`P` equals the closure of `phi_T(P)`, which is `phi_T(P)` by compactness; so `phi_T(P) = P`,
not a strict inclusion. QED.

### 2.5 Proposition 5 (new: a dense orbit kills the last slice residue)

**Proposition 5 (topological lemma).** Let `M` be a topological space and `phi : M -> M` a
homeomorphism with a dense orbit. If `P` is closed with `phi(P) = P`, then `P = M` or `P` has
empty interior.

*Proof.* Let `O = {phi^n(x_0) : n >= 0}` be dense. If `O` meets `P`, say `phi^N(x_0) in P`,
then the tail `{phi^n(x_0) : n >= N}` is inside `P` (invariant, closed) and is dense (a tail
of a dense orbit is dense), so `M = closure(tail) <= P`, giving `P = M`. If `O` misses `P`,
then `O <= M minus P`, so `M = closure(O) <= closure(M minus P) = M minus int(P)`, giving
`int(P)` empty. Both cases together give the claim. QED.

**Consequence for S3(i).** Let `Y` be a regular energy level on which the time-`T` map is a
homeomorphism (the standard completeness of the regularised flow). If that map has a dense
orbit then the only closed invariant subset of `Y` with nonempty relative interior is `Y`
itself, so no *proper* compact slice box is exactly invariant. Combined with
Proposition 4: a slice box can survive only as an exact equality `phi_T(P) = P`, and even that
needs the time-`T` map on `Y` to have **no** dense orbit. Whether `Y` carries a dense orbit
(whether its orbits are dense or minimal) is open for the three-body flow, and it is the S3(i)
residue; it is the same dichotomy family as the Zariski-density question of `CORE-c4-t3.md`
section 6. This proposition only says: **S3(i) is incompatible with a dense orbit.** The
program checks the finite model (a single cycle has only trivial invariant subsets).

### 2.6 r56 result

Proved: Theorem 1 (from textbook J1-J3 and the hand four-case flux), Proposition 2 (hand,
textbook Liouville), Proposition 4 (hand, J4), Proposition 5 (hand, topological). Refuted: the
claim that R-box certifies any start. **Residual r56:** whether `B`, `P`, `O` are r.e. relative
to `X`, equivalently T3 completeness; and S3(i), exact slice equality, now known to need the
absence of a dense orbit. Neither is proved or refuted.

## 3. r57: the measure and Diophantine route

### 3.1 What was refuted

The source statement said, in effect, that the verifier's exceptional set is a countable union
of real-algebraic or real-analytic subvarieties, hence (being null) cannot contain the rational
points of an open piece. This is **false**. Two failures:

* Every rational frequency `omega = l/k` lies on the resonance surface `k omega - l = 0`. For
  every `gamma > 0` and `tau > 0`, `|k omega - l| = 0 < gamma k^{-tau}`, so every rational
  `omega` is in the bad set of `Dioph(gamma, tau)`; the rationals are not excluded, they are all
  included. (Checked exactly for `k <= 50` in the program.)
* The exceptional set is comeager, hence uncountable and in no countable union of proper
  analytic subvarieties of the line (those are countable). Theorem D.

Write `bad_tau(gamma) = {omega in [0,1] : |k omega - l| < gamma k^{-tau}` for some `k >= 1`,
`l}`, the *bad set* of one verified curve, and `E_tau = inter_m bad_tau(1/m)`, the set of
`omega` failing every curve. `E_tau` is the exceptional (uncovered) set of the family.

### 3.2 Theorem D (sharpens r57 Proposition E: unconditional for `tau > 1`)

**Theorem D.** (a) Each `bad_tau(gamma)` is open and contains every rational, so `E_tau` is
comeager (`G_delta`, dense) and contains every rational of `[0,1]`. (b) For `tau > 1`,
`mu(bad_tau(gamma)) <= 4 zeta(tau) gamma` and `mu(E_tau) = 0`. (c) For `tau = 1`, `mu(E_1) = 1`
(Khinchin, J5, **not read**).

*Proof.* (a) Open as a union of open intervals. Every rational `omega = l/k` has `k omega - l =
0 < gamma k^{-tau}`. Density follows. `E_tau = inter_m bad_tau(1/m)` is a countable
intersection of open dense sets, hence comeager and dense. (b) Fix `gamma`, `tau > 1`. For each
`k`, `{omega : |k omega - l| < gamma k^{-tau}` for some `l}` is covered by at most `k + 1`
intervals of length `2 gamma k^{-tau-1}`, so it has measure at most
`2 gamma (k+1) k^{-tau-1} <= 4 gamma k^{-tau}` (since `k+1 <= 2k`). Summing over `k` and using
`sum k^{-tau} = zeta(tau) < infinity` gives `mu(bad_tau(gamma)) <= 4 zeta(tau) gamma`. Then
`E_tau <= bad_tau(1/m)` gives `mu(E_tau) <= 4 zeta(tau)/m` for every `m`, so `mu(E_tau) = 0`.
(c) `E_1` is exactly the complement of the badly approximable numbers, which are null by
Khinchin (J5); its measure is `1`. QED (a, b elementary; c on J5).

The program checks the per-denominator bound and `sum k^{-tau} <= 2` for `tau = 2, 3, 4`, and
that rational samples lie in `bad_tau`. The infinite-series step and the Baire step are the
hand joins A3, A7.

### 3.3 Theorem E (new: the elementary-method boundary)

The bound of Theorem D(b) is the first-moment (union-bound / Borel-Cantelli) bound
`4 gamma sum_k k^{-tau}`, finite **iff** `tau > 1`. For `tau = 1` it is at least
`4 gamma (1 + n/2)` up to `K = 2^n`, which diverges like `log` (checked in the program, `n <=
12`). Hence:

* The elementary method proves the nullity of the exceptional set exactly for `tau > 1`, and
  proves nothing for `tau = 1`.
* The `tau = 1` nullity is exactly Khinchin (J5), a genuinely non-elementary input; note 9
  (the KAM curve actually used) has `tau = 1`, so the elementary route does not reach it.

This is the precise boundary the source blurs.

### 3.4 The domain separation (why the two leaves do not contradict)

`r2-g9-t3-rational-points-on-thin-sets.md` proves (Theorem B): a null exceptional set cannot
contain every rational point *of an open piece of data space*, for a semialgebraic
box-and-variety scheme. Theorem D says the opposite-sounding thing about the *frequency
parameter*: the fixed-`gamma` exceptional set is open and contains all rationals, and `E_tau`
is comeager. There is no conflict: they are about different spaces. Theorem D is about the
frequency line `omega`; the data-space acceptance set is the pullback under the frequency map
`x -> omega(x)`, which is a Fourier sum and is **not known** to be semialgebraic or even
algebraic. So Theorem D neither implies nor contradicts the thin-sets Theorem B.
**Correction C3.** The source leaf blurs this; the frequency line and the data space must be
kept apart, and Theorem D does not cover three-body data. It does show, unconditionally for
`tau > 1`, that "null except set excludes rationals" is false.

### 3.5 r57 result

Refuted: R-meas as stated. Proved unconditionally: Theorem D(a) and D(b) and Theorem E.
Conditional on Khinchin (J5): D(c). **Residual r57:** (i) for a rational three-body start `x`,
whether the rotation number `omega(x)` is Diophantine (it is a Fourier sum, not known
algebraic); (ii) the extension to `n >= 2` along a nondegenerate frequency map; (iii) pulling
any frequency statement back to data space. None is decided.

## 4. r58: the halting route

Define **(RED)**: a total computable `f` from machine codes `M` to rational starts `x_M`, such
that `x_M` is in `X` for every `M`, `x_M` is in `B` if `M` halts, and `x_M` is in `O` if `M`
does not halt.

**Proposition 6 (no separator).** Let `S_1`, `S_2` be disjoint sets of rational starts in `X`
and `f` total computable with `f(M) in S_1` if `M` halts and `f(M) in S_2` otherwise. Then
(a) no computable `D` has `S_1` inside `D` and `D` disjoint from `S_2`; (b) if `S_2 = O`, then
`O` is not r.e. relative to `X`; (c) no decision method for the kind exists on rational starts
of `X`. *Proof.* (a) `M` halts iff `f(M) in D`, deciding halting. (b) if `W` is r.e. with
`W cap X = O`, then `M` does not halt iff `f(M) in W`, so the complement of `K` is r.e.; with
`K` r.e. this decides `K`. (c) follows with Theorem A. QED. Unconditional.

**Proposition 7 (no computable modulus; J7).** Under (RED) there is no total computable `beta`
with `size(x_M, t) <= beta(M)` for all `t` for every halting `M`. *Proof.* If `beta` existed,
`M` halts iff for all rational `t`, `size(x_M, t) <= beta(M)`: true for halting `M`, false for
non-halting `M` because `x_M in O` is unbounded. By J7, `size(x_M, t) > b` is `Sigma_1` in
`(M, t, b)`, so `for all t size <= beta(M)` is `Pi_1` in `M` (negate the r.e. `exists t
size > b`). Halting is `Sigma_1`, so `K` is `Sigma_1` and `Pi_1`, hence decidable. QED.

**Corollary 7b (BND).** If a computable `beta` bounds the diameter of every rational `x in B`
by the bit length of `x`, then (RED) fails and `B` is `Pi_1` relative to `X` on rationals.
(BND) is open and is the natural way to prove the negative side.

**Proposition 8 (shape of a reduction; J7).** Under (RED): (a) the non-halting `x_M` form an
infinite computable family in `O cap Q`, so "some rational start in `X` is in `O`" (EX) is
necessary; (b) boundedness of a halting `x_M` must be proved for all time from the finite data
and `M` alone; (c) `B` on rationals is `Sigma_2`, and the family reduces `K`, the lowest level
of hardness. QED.

**Corollary 9 (T3 and RED refute each other; the converse direction is new).** If (RED)
holds then `O` is not r.e.
relative to `X` (Prop 6b), so T3 fails. Conversely if T3 holds there is a total decision
method `g` on `X`; composing with any (RED) map gives `M` halts iff `g(x_M) = B`, deciding `K`,
so (RED) fails. Hence **(RED) implies not-T3 and T3 implies not-(RED): a proof of either
refutes the other.** The coverage/hardness fork is exact, not merely a case split. QED.

**Correction C4.** The source leaf's "core obstruction" (one rational realising an entire
infinite code) is *not* a length or counting obstruction: a finite rational has enough bits to
describe a computable infinite code if the dynamics runs it. The true gaps are (EX) and (TAIL):
the flow must be a universal machine seeded by finitely many bits.

**r58 result.** Proved: Proposition 6 (unconditional), Propositions 7, 8 and Corollary 9 (on
J7). Reduced to: (EX) some rational start in `O`; (TAIL) a rational start whose flow runs the
machine; (BND) the computable diameter bound. (RED) and its negation are both open.

## 5. Corrections carried

1. **C1** (2.2): "box-cover certifies nothing" holds only for the full-phase-space
   box-invariance class; slice boxes are Propositions 4 and 5.
2. **C1b** (source r56 section 5): "these are exactly the rational points of `B` outside
   `int B_R`" is too strong: the source's Theorem 3 gives certified `subset of` `int B_R`, so
   the uncovered set is *at least* `B` minus `int B_R`; equality is not proved.
3. **C2** (3.2): the corrected Diophantine statement needs Khinchin only for `tau = 1`, not six
   sorries; the `tau > 1` part is elementary (Theorem D(b)).
4. **C3** (3.4): the frequency-line exceptional set (Theorem D) and the data-space thin-set
   theorem are different objects; the thin-sets Theorem B does not apply to Theorem D.
5. **C4** (4): the halting gap is (EX) and (TAIL), not a length count.

## 6. Assembly, and what still blocks T3 and D

Route R-box gives nothing (Theorem 1), cannot give a strict slice cover (Prop 4), and its only
remaining slice case needs no dense orbit (Prop 5). Route R-meas refutes the naive statement
and proves a sharp theorem about the frequency line (Theorem D, Theorem E), but it does not
reach the data space of the three-body flow (Section 3.4) and its `tau = 1` case rests on
Khinchin. Route R-hard is a genuine reduction (Propositions 6 to 8) with T3 and (RED) mutually
refuting (Corollary 9); its gaps are (EX) and (TAIL), with (BND) the opposing route.

Combining with Theorem A: **T3 coverage is equivalent to `B`, `P`, `O` each r.e. relative to
`X`, and no route here supplies that.** None of the three routes closes. The parent
`what_is_left_is_open` remains a `sorry`, and this leaf is **reduced**, not closed. The cluster
covers every certificate class named in the three residuals; it does not cover certificate
classes that use the exact algebraic structure of a single start (radical towers), and it does
not cover the `(E, L)` joint slice.

**Interface with H.** Subtree H (polar band) would supply all-time diameter bounds for the M1
sub-case and hence a *sufficient* `B`-certificate family. That is an interface, not a dependency
used here: nothing in this file assumes H, and H would not cover `P`, `O`, or the box classes.
The H fleet owns H1 to H7 and H771 to H774; this leaf does not contact them.

## 7. Checks run

* `uv run chemlean three_bodies/leaves/b4-f-foundations-t3-coverage-obstructions.chem.py`:
  `not finished (33 theorems; resting 15 on sorry, 1 on assumptions)`, exit 0, no theorem
  reported false.
* `uv run chemlean --sorries` on the same file lists the 15 names: eight joins (J1 divergence,
  J2 polyhedral regular points, J3 `D` connected/analytic, J4 energy-level Liouville, J5
  Khinchin, J6 semialgebraic dimension, J7 flow computable, J8 Chazy) and seven open pieces:
  r56 (`B` r.e. rel `X`), S3(i) (exact slice equality), S3(i) residue (a dense orbit on the
  energy level), r57 (`omega(x)` Diophantine), and r58 ((EX), (TAIL), (BND)). The one
  assumption is the hypothesis `A B u <= 1/2` of `retained_fraction_at_most_half`.
* `uv run ruff check` and `ruff format --check` on the program: all checks passed.
* The program's non-sorry theorems are exact rational identities and finite models: the finite
  "into itself means onto" model; the single-cycle dense-orbit model; homogeneity degree `-2`;
  momentum balance; nonzero accelerations; Case-3 linear growth; Case-4 moving-pair positivity;
  the annihilator fact; the `eps/2^n` cover; the `tau >= 2` per-denominator and p-series
  bounds; the `tau = 1` harmonic divergence; rational frequencies are resonant; the toy halting
  modulus; the retained-fraction inequality.
* Not run here (deferred to the final judge): pytest and `chemlean --sorries` on
  `general_theorem.chem.py`. This file edits no program besides its own, so that sorry list is
  unchanged.
