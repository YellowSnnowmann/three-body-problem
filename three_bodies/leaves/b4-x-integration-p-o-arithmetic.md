# b4-x-integration-p-o-arithmetic: deciding the two extreme rational-existence questions

Group x-integration, the P and O arithmetic sub-lemma. Kind: new-math / integration.
Residuals covered: `x-integration-r16` (ledger E), `r65` (P2 no open certificate), `r66`
(P2 decidable separation), `r77` (O rational start in N).

Status: **reduced.** This file decides neither existence question. It (i) fixes the two
questions exactly, (ii) proves the exact decision **interface** for each kind, which is what
the "no open certificate" parent needs, (iii) proves two families where the answer is settled
(collinear and mirror/pair-axis isosceles strata, where it is *empty*), (iv) exhibits the one
clean model where the P answer is *yes*, and (v) reduces the node statements (P coverage, O
coverage) to the interfaces plus the already-open B, O pieces. The generic critical value and
the thin set remain open, and nothing here closes them. No step of this file rests on a
`sorry` of its own; the conditional parts rest on named hypotheses that other leaves carry.

Program: [b4-x-integration-p-o-arithmetic.totum.py](b4-x-integration-p-o-arithmetic.totum.py)
(12 theorems, all true, 7 resting on their `given` hypotheses; no sorry). Run:
`uv run totum three_bodies/leaves/b4-x-integration-p-o-arithmetic.totum.py`.

## 0. The two questions, and what "decide" means

Setting, exactly as `what_is_left_is_open` and `LEAF_B.md` fix it: positive rational masses,
`G = 1`, hit distance `d > 0`, a start `x0` in `Q^18` (rational positions and velocities), and
`X` the promise set `{E < 0, NOHIT(d) for all t >= 0, no escape with positive limit speed}`.
By [the Chazy partition](r2-g9-t3-chazy-partition.md) (proved up to two textbook joins,
`LEAF_B.md` T row) `X = B ⊔ P ⊔ O`, split by the limsup and liminf of the size. Let

- `W` = the set of starts of kind **P** (one body leaves with `R -> infinity` and `R' -> 0`, the
  other two a bound pair). `Z = W ∩ Q^18`. This is node P.
- `N` = the **itinerary set** of the O construction: the starts carried by the finite cycle rule
  of [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) (note 143's chain of boxes).
  This is node O.

The two questions:

- **Q1 (P existence).** Is `Z = W ∩ Q^18` empty?
- **Q2 (O existence).** Is `N ∩ Q^18` empty?

Both are membership questions of a *thin* (null, empty-interior) invariant set in the countable
set of rational starts. "Decide" means a Turing machine on `x0` that halts and answers. The
task asks for the exact interface of such a machine, not an open neighbourhood of the set.

The two prior results this file integrates:

- [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md):
  a **robust** (open) predicate can never be sound for P; `Sigma` has empty interior.
- [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md):
  at a fixed section, `Z_sec` is decidable iff a computable separation `phi` exists.

The judge [CORE-c3-p2.md](CORE-c3-p2.md) section 4 and [CORE-c4-t3.md](CORE-c4-t3.md)
section 4 both record: no rational start of P or O has been decided either way.

## 1. Joins by reading, and sources

Read in full for this file: `c3-p2-s2-l1-decidable-iff-computable-separation.md`,
`r2-g5-p2-no-open-certificate-for-equality.md`, `c3-p2-s1-l3-liouville-gap-ladder.md`,
`r2-g8-o-rational-start-in-N.md`, `c4-t3-s3-l3-sitnikov-test-model.md`, `CORE-c3-p2.md`,
`CORE-c4-t3.md`, `LEAF_B.md`, `CONTINUE.md`. Read in part: `c4-t3-s1-l4-herman-on-the-standard-strata.md`
(sections 0 to 3), `r2-g9-t3-rational-points-on-thin-sets.md` (header and section 0),
`B-NONH-AUDIT.md` (sections 1, 11), `ROUND2.md` (g5-p2, g8-o, g9-t3).

| Source | Status |
| --- | --- |
| `c3-p2-s1-l1`, `c3-p2-s1-l2` (expansion, small height) | via `c3-p2-s1-l3`; **not reopened** |
| Note 143 (infinite matches), Note 182 (spin) | as read in `r2-g8-o-rational-start-in-N`; **not read by me** |
| Fermat `x^4 - y^4 = w^2` has no positive integer solution | **quoted** from `c4-t3-s3-l3`; not read |
| Alekseev, Sitnikov, McGehee, Chazy | **quoted** from the O leaves; not read |
| `a1-sqrt-independence` (multiquadratic independence) | statement only, via a2/a3; **not reopened** |
| Moser / KAM, Pila-Wilkie, Herman | **quoted** from the leaves; nothing here rests on them |

Hand joins (no program checks them): the assembly Theorems 5.1 and 5.2; the interface
consolidation Theorem 2.1 (its inequalities are checked, its reduction to `phi` is the same
dovetail as `c3-p2-s2-l1`, re-derived by hand here); the phrasing of the generic case in
section 3; the model reading in section 4. Each is flagged where it is used.

## 2. The P interface (what the no-open-certificate parent needs)

Fix `S >= S0` rational and the compact family `K` of H16. The section is `x = (d, v)`, `d in K`,
`v in (0, vmax]`; `Sigma = {Delta = 0}` is the graph `v = v*(d; S)`; `Z_sec = Sigma ∩ Q^{n-1}`.
`D_sec` is the rational section states; `S_sec` the finite certificate scheme (sound + complete)
of the task of `c3-p2-s2-l1`.

**Theorem 2.1 (P interface; on H16(a+), (c), J1, J3, J5 of `c3-p2-s2-l1`).** *For rational
section states, the four are equivalent: (i) `Z_sec` is decidable; (ii) a computable
separation `phi > 0` exists with `Delta != 0 => |Delta| >= phi`; (iii) a sound and complete
finite certificate scheme `Cert(x, c)` exists; (iv) `Z_sec` is `Delta^0_1` relative to `D_sec`.*

*Proof.* (ii) => (i) is the zero test: with `A_n` the rational approximation `|A_n - Delta| <=
2^-n`, answer "in" iff `|A_n| < phi/2` for `n` with `2^-n <= phi/3`. Correctness is the two
branches of the sign (program: `separation_gives_a_zero_test_positive_branch`,
`separation_gives_a_zero_test_negative_branch`). (i) => (ii): run the decider; on "not in",
search the first `n` with `|A_n| > 2^-n` and set `phi = |A_n| - 2^-n <= |Delta|` (program:
`the_approximate_value_bounds_delta_from_below`). (i) <=> (iii) is Post's theorem on the two
c.e. sides, (i) <=> (iv) is the definition. The quantifier form is the rectangle: `Z_sec`
is `Sigma^0_2` (`exists` crossing, `forall` tolerance) and the searches are `Sigma^0_1` per
side; the equivalence (i) <=> (ii) is the van der Hoeven zero-test shape. QED
(J1; re-derived here, not copied).

**Corollary 2.2 (the interface is closed, not open; on J2).** *No robust predicate is sound for
P; consequently the interface of any machine deciding `Z_sec` is a pair `(phi, proof that phi is
valid)`, equivalently a closed condition (an exact identity or symmetry forcing the start onto
`Sigma`) together with an infinite-time witness (a stable manifold, cone or Lyapunov argument).
It is never a finite bracket, however narrow.*

*Proof.* Corollary C1 of `c3-p2-s2-l1` shows the decision machine of (ii) => (i) answers on the pair; and
`r2-g5-p2-no-open-certificate` (J2) shows no open set holds a sound predicate at a point of
`Sigma`. So the certificate cannot be an enclosure. QED.

**Corollary 2.3 (pointwise, not uniform).** *The separation is pointwise. For every `eps > 0`
there is a state with `0 < |Delta| < eps`, so no positive constant bounds `|Delta|` off
`Z_sec`* (program: `no_uniform_separation_near_sigma`). This is why uniformity is the wrong
target and height is the right one (section 3).

Theorem 2.1 is exactly the interface the task asks for: a machine deciding P is a machine
deciding P **iff** it is handed a valid separation, and a valid separation is a
closed-condition-plus-infinite-time object, never an open one. This resolves the parent
`r2-g5-p2-no-open-certificate-for-equality` (residual `r65`) at the interface level: the parent
proved "no open certificate"; Theorem 2.1 says the only non-vacuous certificate is the
separation pair, i.e. a closed condition.

## 3. The generic critical value (Q1 off `D = 0`)

At the first outward crossing, `x = (x', S, w)` with `x'` the inner data, `S >= S0` rational,
`w = |V|^2` rational, and `D = S w - 2K` rational with denominator `g`. By `c3-p2-s1-l3` (J3),
`D` and `Phi(x', S)` are compared by the sign of `v - v*(d; S)`:

    x in Sigma  <=>  D = Phi(x', S),      sign(Delta) = sign(D - Phi(x', S)).

`Phi` has the expansion `Phi = sum_{k>=4} d_k(x') S^(-k/2) + rho_N`, `|rho_N| <= C_N
S^(-(N+1)/2)`, with `d_k` independent of `S`, `d_5 = 0`, and `d_k` in the ring
`Q(m)[sqrt(2K), 1/nu]` (J3, resting on l1's `NF_N`).

**The two arithmetic regimes.**

- **Exceptional (`D = 0`).** Here `x in Sigma` iff `Phi(x', S) = 0`, and the descent of
  `c3-p2-s1-l3` (Theorem L3) applies: with `N* = N*(x')` the least `k >= 4` with `d_k(x') != 0`,
  `S^(1/2) > C_{N*} / |d_{N*}(x')|` excludes `x` from `Sigma`, and `sign(Delta) = -sign(d_{N*})`.
  `T(x') = (C_{N*}/|d_{N*}|)^2` is free of the arithmetic of `S` (program:
  `the_threshold_is_free_of_the_arithmetic_of_S`). This is the one place the Galois/height method
  bites: `d_{N*}(x')` is algebraic over the rational data (degree `<= 2` for `N* = 4`), so
  Liouville bounds it, and the height is `1/c` for a bounded-denominator rational (program:
  `height_of_a_nonzero_bounded_denominator_rational`). On the `D = 0` slice, the rational
  section states of `Sigma` lie in the bounded window `S0 <= S <= T(x')`, for each `x'`; and
  the circular 1:3 binary in its plane has `d_4 = 9/16` (program:
  `d4_of_the_circular_one_three_binary_in_its_plane`), a number.
- **Generic (`D != 0`).** Now `x in Sigma` iff `Phi(x', S)` equals the rational number
  `D`. `Phi` is a value of the flow, a real-analytic function of `(x', S)` that is **not** a
  function in the multiquadratic ring `Q(m)[sqrt(2K), 1/nu, sqrt(S)]`: it is the graph function
  of the parabolic stable manifold. So the sign-tower/Galois method of a1/a3 — the only exact
  method in the tree — decides `D = Phi` only for those states where the value is algebraic of
  bounded degree, and is **silent** on the generic state, because that state's `Phi` is not
  representable in the tower. This is not a defect of the method; it is the content of
  `c3-p2-s1-l3` section 5 (A).

**Proposition 3.1 (Galois/height decides only the algebraic-value strata).** *On the family
where `Phi(x', S) ∈ F := Q(m)[sqrt(2K), 1/nu, sqrt(S)]` (the algebraic-value strata, of which
`D = 0` with `d_{N*} != 0` is the first), membership `D = Phi` is decidable by the multiquadratic
independence of distinct square-free radicals (a1/a3): a rational `D` equals a sum of distinct
square-free radicals iff the sum is a single rational term, and the sign tower halts. On the
complementary generic set the method gives no decision; there membership is the separation
question (Theorem 2.1 (ii)).* Proof: independence is a1/a3; the reduction to `phi` is 2.1. The
generic-set reading is the *statement* that `Phi` is not in `F` off the strata, which is the
open core (A) below; only the algebraic-value half is proved here. QED (J8, partly open).

So Q1 splits exactly as `c3-p2-s1-l3` section 5 says, and this file adds no new exclusion on the
generic case:

    Z_sec(Q) ∩ {S >= S0}  ⊂  {D != 0, S^2 <= C_F g}      (A, the generic case)
                           ∪ {D = 0, S0 <= S <= T(x')}   (B, bounded window)
                           ∪ {D = 0, x' in V_inf}.       (C, the thin set)

**(A)** is a transcendence question about one real-analytic function; **(B)** is a finite
question about the zeros of one function of `S`; **(C)** is whether `V_inf` has a rational
point. All three are open; (C) reduces, on l4's sorries, to whether l4's `a_8` is the full
`d_8` (J3 section 5). No rational point of `Sigma` is known and none is excluded in the generic
case.

## 4. Decided sub-cases: two families where Q1 and Q2 are answered "empty"

**Theorem 4.1 (collinear and mirror/pair-axis isosceles strata are empty for P and O; on
c4-t3-s1-l4 Theorems 1, 2).** *Let `x0 ∈ Q^18` be a rational start on the fixed-line (collinear)
stratum, or on the planar mirror isosceles or pair-axis isosceles stratum. Then `x0` is not in
`X`, hence not in `W` and not in `N`. So on these strata `Z = ∅` and `N ∩ Q^18 = ∅`.*

*Proof.* `c4-t3-s1-l4` (J4) proves those strata never meet `X`: the outer gap `c = a + b` is
strictly concave, `c'' = -G m2(1/a^2 + 1/b^2) - G(m1+m3)/c^2 < 0` (program:
`collinear_outer_gap_is_strictly_concave`), so `c -> infinity`; then one inner gap is eventually
concave and reaches `0`, a hit. With `E < 0` there is no escape and the body pair hits, so the
start is not in `X` and in particular is neither B, P nor O. QED (J4).

This settles Q1 and Q2 negatively on two rational families: no collinear and no mirror/pair-axis
isosceles rational start is a P-start or an O-start. It is genuine coverage, not a decision of
the generic case.

**Theorem 4.2 (the Sitnikov model answers Q1 "yes", unconditionally in the model; on
c4-t3-s3-l3 Theorem 1).** *In the Sitnikov test model at `e = 0` (primaries of mass 1/2,
`z'' = -z/(z^2 + 1/4)^{3/2}`), the parabolic curve is `v^4(4 z^2 + 1) = 16`, and its rational
points are exactly `(0, +-2)`. So the model's `Z` is nonempty: `(z, v) = (0, 2)` is a rational
parabolic start.*

*Proof.* `c4-t3-s3-l3` (J5): `h = v^2/2 - (z^2 + 1/4)^{-1/2}`, so `h = 0` iff
`v^4(4 z^2 + 1) = 16`; at `(0, 2)`, `16 = 16` (program:
`the_centre_parabolic_point_is_on_the_curve`); the substitution `u = 2 z p^2`, `v = p/q` gives
`u^2 + p^4 = (2q)^4` (program: `e0_energy_zero_gives_the_fermat_form`), which Fermat's quartic
(k, quoted) forces to `u = 0`, i.e. `(0, +-2)`; off the axis there is no point (program:
`a_rational_point_off_the_axis_is_not_on_the_parabolic_curve`). QED (J5, Fermat quoted).

So Q1 is not vacuously negative: a rational parabolic start exists in at least one model, and in
that model the answer is the exact point `(0, ±2)`. At `e = 0` the model's `O` set is empty too
(`c4-t3-s3-l3` Theorem 1), so Q2 is "no" in the model at `e = 0`; for `e > 0` the model's answer
is the Mahler germ `N7` (`c4-t3-s3-l3` section 7.7), open.

## 5. The O interface

`N` is the itinerary set of the finite cycle rule. Two sourced facts:

**Theorem 5.0 (N is null and thin; on r2-g8-o-rational-start-in-N Theorem 1).** *Under FIN, MEAS,
INJ of that leaf, `N` has measure zero in the section, hence empty interior; the entry set is
null in the shell.* Proof: the peak counting of that leaf, whose arithmetic step is program
`a_grown_peak_clears_the_bound` (J6). Nullness does **not** exclude a rational start (J6, r7:
countable sets survive nullness).

**Theorem 5.1 (O interface; on the finite cycle rule, J6).** *Entry of a rational start `x0`
into `N` is a `Pi^0_2` statement on `X`: `x0 ∈ N` iff there is `n` with, for all `k`, the `k`-th
cylinder condition `G^n(x0) ∈ N_k` holds; non-entry is `Sigma^0_2`. Consequently: no finite
arithmetic test of the enclosure form decides entry, and no open predicate is sound for `N`
(N is null). The decision interface is: (a) at the first section point, the sign-tower test of
a1/a3 (a finite rational polynomial comparison), which is the `t* = 0` case of (N5); and (b) for
later crossings, an exact-plus-infinite-time witness, never a bracket.*

*Proof.* `r2-g8-o-rational-start-in-N` section 6 (iii): write `N` as an intersection of cylinder
sets `N_k`; entry is `exists n forall k`, non-entry `forall n exists k`; neither has a finite
witness of the enclosure form. Nullness is Theorem 5.0. The first-section-point decision is that
leaf's (ii), a finite list of rational polynomial inequalities decided by the sign tower (a1, a3,
a4, named, not reopened). QED (J6).

So Q2's interface mirrors Q1's: a closed/algebraic condition at the first crossing (decidable by
the sign tower), plus an infinite-time witness for the later returns. It resolves the O parent
`r77` at the interface level the same way Theorem 2.1 resolves P.

## 6. Assembly: node coverage from the interfaces

**Theorem 6.1 (P coverage).** *Given the Chazy partition `X = B ⊔ P ⊔ O`, the P node's
coverage obligation ("every rational start of kind P has a finite certificate") holds iff every
rational start of `X \ B` that is not of kind O has a certificate, i.e. iff the P interface
(Theorem 2.1) is supplied on the P-part of `X \ (B ∪ O)`. So P coverage = (P interface) ∧
(O coverage to exclude the O part).* Proof: set algebra on the partition (J7; hand join).

**Theorem 6.2 (O coverage).** *Symmetrically, O coverage = (O interface, Theorem 5.1) ∧ (B, P
coverage) to exclude the non-O parts.* Proof: the same partition (hand join).

These two show that closing the P node and the O node does not need a new open neighbourhood of
`Sigma` or `N` — it needs exactly the two interfaces above, plus the already-open B and O (resp.
B and P) pieces. This is the integration content the group asks for. Nothing here closes either
node, because the interfaces are conditional on H16/`NF_N` (P) and on the finite cycle rule (O),
and because existence is open in both.

## 7. Exact open core

1. **(A)** the generic critical value: for `D != 0` and `den(D) >= S^2/C_F`, no rational section
   state lies on `Sigma`. A transcendence question about `Phi` (`c3-p2-s1-l3` section 5 A).
2. **(B)** the bounded window on `D = 0`: no rational zero of `Phi(x', ·)` in `[S0, T(x')]` with
   `2KS` a rational square.
3. **(C)** `V_inf ∩ Q^n = ∅` (or `V_inf` empty); reduces to l4's `a_8 = d_8` question.
4. **Q2 generic:** `N ∩ Q^n = ∅`, or a rational start in `N`. Entry is `Pi^0_2` (Theorem 5.1);
   nullness does not decide it (J6). Model form: the Mahler germ `N7` of `c4-t3-s3-l3`.
5. **Newtonian barrier:** that the method limit of Proposition 3.1 holds for the true Newtonian
   field, not only over the abstract class `C` of `c3-p2-s2-l4` (J7).
6. **Later legs (GL):** every result above is on the first outward crossing with `S >= S0`; a
   later crossing has no exact rational data (`c3-p2-s1-l3` section 5). Untouched.

## 8. Checks run

`uv run totum three_bodies/leaves/b4-x-integration-p-o-arithmetic.totum.py`:
"ok (12 theorems; resting 7 on assumptions)". All 12 are true; the 7 "on assumptions" are the
`given` hypotheses of the inequality lemmas, each shown for all reals under its hypotheses.
`--sorries`: the same line; **the program has no `sorry`**. It rests on the joins J1 to J8 of
the header, which are reads of other leaves, not missing steps of this file's arithmetic.

Not run, as instructed: ruff, pytest, `general_theorem.totum.py --sorries`. Nothing here touches
`general_theorem.totum.py`, so its sorry list is unchanged (sole sorry `what_is_left_is_open`).

Verdict: **reduced.** Q1 and Q2 are not decided. Decided: the P and O decision interfaces
(Theorems 2.1, 5.1) — the exact interface the no-open-certificate parent needs; two empty
rational families (Theorem 4.1); the model existence for Q1 (Theorem 4.2); and the node-coverage
assembly (Theorems 6.1, 6.2). Strict closure is not reached, and no step of this file should be
read as closure of the P or O parent node.
