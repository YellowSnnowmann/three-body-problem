# b4-a-admission-global-p2-separation

Node A (admission) joined to node P2 (exact equality at the escape threshold), for the
**global** stable set on the section `R = S`, on the first section and on every later
crossing. Covers inventory residuals `a-admission-r24` (p2 Diophantine) and `a-admission-r34`
(T3 semidecidability), and the interface P2 -> T3.

Kind: new-math. Status: **reduced.** The global separation equivalence and the two-outcome
dichotomy are proved, conditional on H16 and the named joins. The determination of `Z_Q`
(empty, or a finite exact description of its rational points) is **not** reached: it is cut
into three mandatory open pieces, N2, LATER and the pull-backs `P^-k({Delta = 0})`. No rational
start is shown to escape parabolically, and none is excluded off the first section.

Program: [b4-a-admission-global-p2-separation.totum.py](b4-a-admission-global-p2-separation.totum.py)
(16 theorems; 4 fully checked, 7 on assumptions, 5 named sorries).

## Joins by reading, and sources

- [CORE-c3-p2.md](CORE-c3-p2.md): **read in full.** Its section 1 fixes `Z_Q`, `Z_sec`, and
  the logical level; section 4 is the verdict I sharpen. It reads nothing outside the repo.
- [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md):
  **read in full.** Theorem L1 and L1-glob are the local form of section 3 here. Its joins
  J-a (Post), J-b (arithmetic by reading), J-c (inherited open searches) are used as given.
- [p2-equality-is-stable-manifold.md](p2-equality-is-stable-manifold.md): **read in full.**
  Theorem A (the sign), Theorem C1 (`v*` is C^1), Proposition D (`v*` size), section 8
  (Proposition E, the billiard of pull-backs) and the proof of H16(f) in section 6.2 are the
  base. AN and GL are its named sorries.
- [p2-rational-start-diophantine.md](p2-rational-start-diophantine.md): **read in full.**
  Proposition W, Theorem D and its grid, and the F = 0 discussion (its section 4) are the
  first-section input; its sorries W, N2, LATER are the three open pieces here, W being a
  dynamical join of the same kind as H16.
- [r2-g5-p2-open-searches-halt-off-sigma.md](r2-g5-p2-open-searches-halt-off-sigma.md):
  **read in full.** The two open searches, the partition `T = (0, v*)`, `F = (v*, vmax]`, and
  the correction at `v = 0` are used as given.
- Note 16 (hypothesis H16): **not read.** Used only as the leaf p2-equality states it. A hand
  proof, its header says it needs review.
- Notes 132 and 182: **read in part** (by p2-rational-start-diophantine, not re-read here);
  used only for a negative statement about heights at later crossings.
- Baldoma-Fontich-Martin, Guardia-Martin-Paradela-Seara, Pila-Wilkie, van der Hoeven: **quoted,
  not read.** Nothing here rests on them except as the sources the supervising leaves name.
- Hand joins no program checks:
  - (JA) the reduction `Z_Q = union_k P^{-k}(Sigma)` (section 2), from Proposition E;
  - (JB) the graph/implicit-function structure of each pull-back (section 2);
  - (JC) the k-indexed steps B and C of the equivalence (section 3), the arithmetic of which
    is the only part in the program;
  - (JD) the symmetry closure that gives the dichotomy (section 4), which is s2-l2 read as given;
  - (JE) the logical classification `Sigma^0_2` (section 5), a recursion-theory join;
  - (JF) J6 from H16(f) (section 7);
  - (JG) the non-symmetric first-section exclusion (section 8), which re-uses Theorem D and the
    program's dipole identity, both symmetry-free.
- No float run is used. No new source was read.

## 0. The statement, and the two things wrong with it as posed

The lemma asks to **determine `Z_Q`** on the first section and every later crossing, and: either
prove `Z_Q` empty by an argument valid beyond all finite expansion orders, or give a finite exact
description and a sound complete certificate for every rational point of the global stable set;
in both outcomes construct a pointwise computable `phi(x, k) > 0` with `Delta_k != 0 =>
|Delta_k| >= phi`; prove J6 and the global return-map reading; derive the terminating equality
test.

Two corrections, both found before.

1. **"Construct `phi`" cannot be an obligation of both outcomes, only of one.** `phi`'s existence
   is *equivalent* to `Z_Q` being decidable (Theorem L1-glob below). If `Z_Q` is empty then a
   `phi` exists (the constant `phi = 1`), but it is built from the emptiness proof, not the other
   way. So "construct `phi`" is the content of the positive (nonempty-and-decidable) outcome; in
   the empty outcome it is vacuous. The lemma is right that both outcomes must *report* a `phi`;
   it is wrong to ask for the same construction in both.
2. **"On the first section and on every later crossing" is two problems.** A rational start
   reaches `Sigma` only at its **last** outward crossing. If that is the first crossing, its
   state is rational and has a height (Theorem D). If it is a later crossing, the state is the
   image of a rational point under the return map, is not rational and has no known height
   (p2-rational-start-diophantine, section 5). So the first section and the later crossings are
   not one argument; the second is strictly harder and open.

## 1. Setting

Positive rational masses, `G = 1`, `E < 0`, NOHIT, any far body, as in `general_theorem.totum.py`.
Fix `S >= S0` and the compact family `K` of note 16 (H16(a)). On the section `R = S` write
`Delta(d, v) = v - v*(d; S)` (p2-equality, section 1); `Sigma = {Delta = 0}` is the graph of
`v*`, a `C^1` hypersurface (H16, Theorem C1). Let `P` be the **return map**: an outward crossing
with `Delta < 0` (a turn, r2-g5-p2-correction 1a) is carried to the next outward crossing, where
that exists. `P` is a local `C^1` diffeomorphism (flow-time to a transverse section;
p2-equality section 8).

For a rational start `x0` in `Q^n`, let `x_1, x_2, ...` be its outward crossings of `R = S` and
`Delta_k(x0) = v_k - v*(d_k)`. Put (as c3-p2-s2-l1, section 5)

    D_glob = { (x0, k) : x_1, ..., x_k exist and lie in K },        (a promise, not decidable)
    Z_Q    = { x0 in Q^n : the orbit of x0 escapes parabolically }.

By p2-equality Theorem A and Proposition E, `x0 in Z_Q` iff `x_k` is unresolved forever for
some `k`, and then `x_k` is the last crossing and `Delta_k(x0) = 0`. The first-section part is
`Z_sec = Z_Q ∩ (the section states)`; the rest is the later-crossing part.

## 2. The global reduction: `Z_Q` is a countable union of pull-backs of one graph (JA, JB)

**Proposition G1 (reduction; JA, from Proposition E).** Within the promise `D_glob`,
`Z_Q = Sigma ∪ P^{-1}(Sigma) ∪ P^{-2}(Sigma) ∪ ...`, and no start of `Z_Q` has any crossing with
`Delta > 0`.

*Proof.* If `Delta_k(x0) = 0`, then `x_k` is unresolved forever (r2-g5-p2, step 2), so it is the
last crossing and `x_0 in P^{-(k-1)}(Sigma)`. Conversely if `x_0 in P^{-(k-1)}(Sigma)` then the
`k`-th crossing is on `Sigma`, hence unresolved forever, so `x0 in Z_Q`. The union over `k >= 1`
is disjoint by crossing index (the last crossing is unique). A crossing with `Delta > 0` is a fast
escape (r2-g5-p2, step 4), after which the outer body does not return, so it cannot be a last
crossing of an escape with speed zero. QED

**Proposition G2 (each pull-back is an analytic graph; JB).** Assume Theorem C1 (`v*` is `C^1`)
and GL (the return map is defined and smoothly invertible on its domain). Then each
`P^{-k}(Sigma)` is a `C^1` hypersurface of the section, the graph of a `C^1` function of the
section data, and `Z_Q` is the union of the **rational** points of these graphs.

*Proof.* `Sigma` is the graph of `v*` (Theorem C1). `P` is a local diffeomorphism (setting), so
`P^{-1}(Sigma)` is `P^{-1}(graph)` = the zero set of `Delta o P`, whose gradient is
`(D Delta) DP != 0` since `D Delta != 0` and `DP` is invertible; by the implicit-function theorem
it is a `C^1` graph. Induct. The rational points of a countable union are the union of the
rational points. QED

`Z_Q` is thus the set of rational points of a countable union of `C^1` graphs, one for each
crossing index. This is the "finite exact description" the lemma asks for in outcome (b),
**conditional on G2** — provided one can say which of the rational points of each graph escape.
That last word is the whole problem, and it is the arithmetic content below.

## 3. The global separation equivalence (JC; the k-indexed Theorem L1-glob)

**Theorem S (global equality is separation).** Assume H16(a+), H16(c), J1, J3, J5 of
r2-g5-p2-open-searches (so the two searches halt off `Sigma`), J6 (section 7), and that a7
computes `x_k(x0)` to any precision on `D_glob`. Then, on the promise `D_glob`,

    Z_Q is decidable  <=>  there is a computable phi(x0, k) > 0 with
                           Delta_k(x0) != 0 implying |Delta_k(x0)| >= phi(x0, k).

*Proof.* `Delta_k` is a computable real on `D_glob` (the named sorry
`the_third_global_delta_is_computable_on_the_promise`: `x_k` is a computable section point by
a7, `v*` is computable at rational data and Lipschitz in `d` by J6, and a computable function
with a computable modulus extends to computable reals of `K`). Steps B and C of c3-p2-s2-l1
then apply verbatim with `Delta_k`, `D_glob` in place of `Delta`, `D_sec`:

- (<=) Given `phi`, compute `phi(x0,k)` and `A_n(x0,k)` with `|Delta_k - A_n| <= phi/3`; answer
  `k`-th crossing on `Sigma` iff `|A_n| < phi/2`. The program checks that `Delta_k = 0` gives
  `|A_n| <= phi/3 < phi/2` and `|Delta_k| >= phi` gives `|A_n| >= 2 phi/3 > phi/2`.
- (=>) Given the decision machine, on a "not in `Z_Q`" answer search for the first `n` with
  `|A_n| > 2^-n` and set `phi = |A_n| - 2^-n > 0`, and `phi <= |Delta_k|` (program). QED

So the "terminating equality test" **is** the separation function, uniformly in the crossing
index. This is the sharp form of CORE-c3-p2's "decidable iff a computable separation exists,"
extended from the first section (c3-p2-s2-l1) to every crossing. It does not say which side
holds; it says the two sides are the same problem.

## 4. The dichotomy: `Z_Q` is empty, or infinite (JD; s2-l2 read as given)

**Proposition D1.** `Z_Q` is closed under the positive part of the rational symmetry group
`G_Q` of the three-body problem (Pythagorean rotations; scalings `r -> lam r`, `lam in Q_{>0}`;
rational translations and boosts; equal-mass swaps). Hence `Z_Q` is **empty or infinite.**

*Proof.* s2-l2 (rational symmetry closure) read as given: the parabolic-escape condition is
invariant under these maps, and the scaled state of a section state is again a section state
(the program checks that `F = S w - 2 K` and `eps = S E / K` are scale-invariant /
scale-homogeneous, so `Delta = 0` is scale-free). A nonempty `G_Q`-orbit of a rational point has
infinitely many rational points. QED

So the two outcomes of the lemma are exhaustive and exclusive: **(a)** `Z_Q = ∅`, or **(b)**
`|Z_Q| = infinity` with the certificate scheme of Theorem S. Nothing here decides which.

## 5. The logical level, and the calibrated negative result (JE)

**Proposition L1.** `Z_Q` is `Sigma^0_2` and not `Sigma^0_1`; its complement is `Pi^0_2`. Hence
no open (finitely witnessed, `Sigma^0_1`) test decides membership in `Z_Q`.

*Proof.* `x0 in Z_Q` iff `exists k: Delta_k(x0) = 0`. For fixed `k`, `Delta_k(x0) = 0` is
unresolved-forever, a `Pi^0_1` condition on the computable trajectory `x_k` (r2-g5-p2, step 2).
So `Z_Q` is `exists k Pi^0_1 = Sigma^0_2`. Its complement is `forall k exists t
(search halts at t) = Pi^0_2`. Neither is `Sigma^0_1` in general, so no `Sigma^0_1` predicate
decides it. QED

This is exactly the "correctly calibrated" statement of the strategy: it does **not** claim the
problem is undecidable over Newton's field (it may be empty, hence decidable). It fixes the
level: the naive search is a semi-decision of neither side, because a "yes" needs an infinite
witness and a "no" needs an infinite witness too. This upgrades r2-g5-p2-no-open-certificate and
s2-l6 Theorem R ("no robust verifier accepts a P start") from the first section to every
crossing, and it is why CORE-c3-p2's section 6 says no better search can close P2.

**Calibrated undecidability (imported).** Over the explicit class `C` of fields of s2-l4,
membership of a fixed rational point in `Sigma(U_M)` is `Pi^0_1`-complete, and for each
consistent r.e. theory there is a field in `C` where membership is true and unprovable. That
result is about `C`, not about Newton's field, and is the honest negative calibration: it is a
method limit, not a proof that Newton's `Z_Q` is undecidable.

## 6. The three mandatory open pieces: N2, LATER, pull-backs (the integer part of the lemma)

The lemma insists that the non-square Diophantine bound is **only the first case**. Here are the
three cases, in order of the crossing index, and why each is not reachable by a finite expansion.

**Case 1 (first section, `2 K S` not a rational square). Done, in closed form (r24, via
Theorem D).** For a rational section state, `F = S w - 2 K = N/(b d q)` with `N` an integer
(program). If `2 K S` is not a rational square then `N != 0`, so `|F| >= 1/(b d q)`; and
`Delta = 0` forces `|F| <= C_F / S^2` (Proposition W). Above the threshold `S^2 > C_F b d q`,
`Delta != 0`. The algebra is symmetry-free (the program's dipole cancellation proves the leading
constant `K = m_1 + m_2 + m_3` for arbitrary masses), so this covers **non-symmetric** points.

**Case 2 (first section, `2 K S` a rational square; obligation N2). Open.** Here `F = 0` is
attainable, the floor is silent, and `Delta = 0` forces the second-order term
`eps = c_2(d) S^{-2} + O(S^{-5/2})` to vanish, `c_2` the orbit-averaged quadrupole of the inner
binary (p2-rational-start-diophantine, section 4). The leading order is exactly zero (program:

`w = 2K/S` gives `E = w/2 - K/S = 0`). Two things are missing: the formula for `c_2(d)`, and the
rational zero set of `c_2`. `c_2 = 0` is codimension one on the inner family, so no uniform
exclusion holds; and `c_2(d) = 0` for rational inner data is itself a sign/zero test on an
algebraic number, decidable by a1-a4 **if** the formula is known. N2 is the second order the task
names.

**Case 3 (later crossings; LATER and the pull-backs `P^{-k}({Delta = 0})`). Open.** By
Proposition G1 this is the residual of `Z_Q` after Case 1 and Case 2. At a later crossing `x_k`
is `P^{k-1}` of a rational point; it is not rational (the return time is an elliptic-type
integral) and has no known height. Two sub-statements, neither shown:

- L1 (analytic): is `P^{-k}(Sigma)` nonempty over the start family, i.e. does some real orbit
  return and then escape? Not covered by H16, which bounds one outward leg.
- L2 (arithmetic): an effective height bound for the `k`-th-crossing value of `F` in terms of
  `k` and the start. With it, Theorem D's floor would run at the later crossing; without it, a
  rational start can sit within `C_F/S^2` of `0` by accident and nothing excludes it. Note 132
  says only that small-height algebraic tuples are far from such states; it does not say
  `Delta_k = 0` is impossible.

**Why no finite expansion settles Cases 2 and 3.** A finite gap ladder bounds the first nonzero
coefficient `d_{N*}` of the expansion of `S F(0)` and excludes rational states above a threshold
`T(x')` on `{F = 0}` (c3-p2-s1-l3). But (i) every coefficient is algebraic in the start, so no
finite order shows non-algebraicity (c3-p2-s3-l3, Prop. F); (ii) the beyond-all-orders amplitude
on `Sigma` is absent in the model (c3-p2-s1-l5); and (iii) at a later crossing there is no height
for the coefficients to act on (r2-g5-p2). So Cases 2 and 3 need a global arithmetic argument —
algebraic independence, or a height descent on the iterated return map — and not a refinement.
This is the "different, non-local route" the strategy names.

## 7. J6: the computable modulus (JF)

**Proposition J6.** H16(f) gives `|v*(d) - v*(d')| <= L |d - d'|` on `K`, with `L` a computable
constant depending only on the masses and the family. Then `|d - d'| <= e / L` implies
`|v*(d) - v*(d')| <= e` (program), so `v*` has a computable modulus of continuity and the global
`Delta_k` is computable (Theorem S).

*Proof.* H16(f) is the Lipschitz bound; p2-equality section 6.2 recovers it as
`|dv*/dd| <= C S^{1/2}` with `C` explicit, `v* = lim v_T` uniform. The map `e -> e/L` is the
modulus. QED, given H16. So J6 is not a new hypothesis: it is H16(f) with its constant made
explicit. Without it the global equivalence fails in both directions (c3-p2-s2-l1, section 5).

## 8. Non-symmetric points (r24, r34)

The family `K` and `Sigma` carry no symmetry hypothesis, and the certificate must be per-point.
The first-section exclusion of section 6 Case 1 is proved for **arbitrary** rational masses and
data: the dipole cancellation, the leading constant `K`, and `F = N/(b d q)` are checked for
symbolic masses `m_1, m_2, m_3` (program). So Case 1 covers non-symmetric points. The
symmetric-reduction route of s3-l2 (a rational quotient by `G`) is **not** used and would not
help: `Z_Q` is closed under `G_Q` (Proposition D1), so a certificate for a symmetric point is
not a certificate for a non-symmetric one, and the quotient has fewer rational points than `Z_Q`.
r24 is covered in the non-square case and open at `F = 0` (N2). r34 (T3 semidecidability over the
actual verifier list) is the interface: Theorem S says a complete finite certificate scheme exists
iff `Z_Q` is decidable; Proposition L1 says no `Sigma^0_1` scheme exists; so T3 for node P2 is
exactly the emptiness/decidability of `Z_Q`, which is open.

## 9. H16 and AN, to the extent used

- **H16 used:** (a) the compact inner family and the `R''` bounds (the section and `P`), (c) the
  single unresolved speed, (e) continuity, (f) the Lipschitz bound (= J6). H16 is a hand proof
  under review (p2-equality, header); every statement above is conditional on it.
- **AN not used.** Real-analyticity of `v*` is not needed for the equivalence, the dichotomy, the
  logical level, or the three cases. It would only feed Pila-Wilkie sparsity (s3-l4), which bounds
  the number of rational points but cannot prove emptiness. So the lemma's "prove AN only to the
  extent used" is satisfied by not using it. GL **is** used (Proposition G2), and is a named
  sorry of p2-equality.

## 10. Verdict

| Claim | Verdict |
| --- | --- |
| `Z_Q = union_k P^{-k}(Sigma)` | Shown (G1), from Proposition E, on the promise. |
| each pull-back is a `C^1` graph | Shown (G2), on Theorem C1 and GL. |
| `Z_Q` decidable iff a computable `phi` exists | Shown (S), on J6, a7, the open searches. |
| `Z_Q` is empty or infinite | Shown (D1), from s2-l2. |
| `Z_Q` is `Sigma^0_2`, not `Sigma^0_1` | Shown (L1). |
| first section, `2KS` non-square: `Delta != 0` above threshold | Shown (Theorem D; symmetry-free). |
| first section, `F = 0`: exclusion | **Open** (N2). |
| later crossings: exclusion | **Open** (LATER, pull-backs). |
| `Z_Q` nonempty from a rational start | **Not shown and not excluded**. |
| `Z_Q` decidable over Newton's field | **Open**; `Pi^0_1`-complete only over the class `C` (s2-l4). |

## 11. Checks run

    uv run totum three_bodies/leaves/b4-a-admission-global-p2-separation.totum.py
    -> not finished (16 theorems; resting 5 on sorry, 7 on assumptions)

`--sorries` lists exactly the five named sorries and no error:

- `h16_and_the_return_map_reading` (H16, GL);
- `the_third_global_delta_is_computable_on_the_promise` (J6, a7);
- `n2_the_second_order_coefficient_and_its_zero_set` (N2);
- `later_crossings_have_no_controlled_height` (LATER, pull-backs);
- `the_global_separation_equivalence_uses_j6_and_the_promise` (the k-indexed steps B, C).

The seven on assumptions are the `given` hypotheses of the deciding test, the floor, the `F = 0`
case and the Lipschitz modulus. Four theorems are fully checked (scaling invariance, `eps`
homogeneity, the floor identity, the `F = 0` leading cancellation). The program was run; the
output above is exact. Not run: ruff, pytest, `general_theorem.totum.py --sorries` (deferred to
the final judge).

## 12. What is left

1. **N2.** Derive `c_2(d)` and its rational zero set on the inner family. This is the first
   section's `F = 0` case and is the only first-section gap.
2. **LATER / pull-backs.** L1 (nonemptiness of `P^{-k}(Sigma)` over the family) and L2 (an
   effective height bound for `F` at the `k`-th crossing). This is the whole later-crossing gap.
3. **H16 and GL.** Both are hand proofs under review; the equivalence and the reduction rest on
   them. Neither is closed.
4. **One rational start.** The hard core: exhibit a rational start in `Z_Q`, or prove `Z_Q`
   empty. Theorem S and Proposition L1 say the first is a separation problem and the second is
   not reachable by any finite search; the three cases above are where a global arithmetic
   argument would go.
