# b4-s2-tail-p-reduction: the reduction is one-way, and P is at least as hard as slice-Herman

Node **b4-s2-tail** (S2 compact encounters and infinite tails); residual **s2-tail-r57**.
Program: `b4-s2-tail-p-reduction.chem.py` (`uv run chemlean FILE`, then `--sorries`).
This supersedes the first version of this leaf (2026-12-13). That version claimed S2's outputs are
*equivalent* to (a') plus (b') = Statement P, "replacing the three open sorries by the single sorry
P". This version attacks that lemma: the equivalence is **one-way**, and P is **not easier than the
core** — it implies the open slice-Herman conjecture, strictly.

**Status: reduced, with a precise obstruction.** `strict_closed = false`. Two results.
(i) Within class K the reduction is exact: class-K certifiability of the tail is exactly P. But
S2's obligation (T2/T3) is *class-agnostic*, so P only **implies** it; the converse is a separate
open statement NK, and the first version's "equivalence" is not valid. (ii) **P implies
slice-Herman**, and slice-Herman does not imply P, so P is *strictly stronger* than the core's
hardest open statement; the reduction does not lower the difficulty. A new exact lemma shrinks P's
domain: on a rational fibre a rational start has rational mutual distances.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `CORE-c5-s2tail.md` §5 (Statement P, the target `x0`) and §1 (S2's outputs, T / Q_II / Sw) | **read** in full (earlier round and this one). |
| `c5-s2tail-C4-...md` (class K; Theorem 1: `Cert_K ⊆ H`; Theorem 2: `H ∩ (E0<0, L0≠0) ⊆ Cert_K`; Corollary 3; §6; §7) | **read** in full. Used for `Cert_K = R ∩ H`. |
| `c5-s2tail-C5-a-...md` (R, `Fam`, Theorem A = Meyer density, Theorem 4, Lemma 3, T1', the explicit start, §7 thin case) | **read** in full. Used for `Fam` closed / empty interior and for the density. |
| `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` (Lemma 2.2 `FatFl ⟺ ¬H_M`; Lemma 2.6; Theorem 4.1 `¬H_M ⇒ R(Q)\Fam ≠ ∅`) | **read** in full. Theorem 4.1 is the same content as C5-a Theorem 4(a). |
| `a1-sqrt-independence.md` (distinct squarefree integer square roots are Q-independent) | **read** in full. Named `sorry` `a1`. |
| `b4-s2-tail-rational-o-points.md` (sibling; "the domain is not a rational variety", `E ∈ Q(√5,√10)\Q`) | **read** in full. Its non-fibre start has irrational energy; corrected in §4 below. |
| `c5-s2tail-C1-...md` (Theorem 2: the families carry no trap; J7) | statement **read** in earlier round. J7 reused. |
| Meyer / Hasse–Minkowski (Serre, *A Course in Arithmetic*, ch. IV) | **textbook, not re-read.** Named `sorry` `meyer`. |
| Bochnak–Coste–Roy (semialgebraic dimension) | **not read.** Named `sorry` `J2`. |
| Xiang Yu, arXiv 1911.12269; Arnold 1963; Fejoz 2004/2013 (Lagrange stability) | **quoted, not read.** Nothing rests on them. |
| B3 Theorem F (J-B3), B5 (J-B5), the EXT reading of Q_II, the L0 = 0 join | **read** in the earlier rounds of this node. Named `sorry`s. |

No float run is used. No web search was made. Nothing rests on a paper that was only quoted.

## 1. The lemma, and the two claims in the first version

Fix exact rational masses `m_a > 0`, a regular level `E0 < 0`, `L0 ≠ 0`, rational `d, S1 > 0`. `M`
is the planar fibre (a smooth 6-manifold off collisions), `Fl = Fl(d,S1) = {gmin ≥ d, diam ≤ S1}`,
`R = R(d,S1) = {x0 ∈ M : φ_t(x0) ∈ Fl for all t ≥ 0}` (closed, compact, forward invariant), `H` the
homographic set, `Q^8` the rational points of `M`, and **P** the statement `R(d,S1) ∩ Q^8 ⊆ H`.
A **certificate class** is a family of certificates with an exact finite membership check; a start
`x0` is *certifiable* if some certificate proves `NB(d,S1)` for it. **Class K** is the class of
compact, forward-invariant, semialgebraic `A ⊆ Fl` reached after a validated finite prefix.

The first version's lemma has two claims:

* **(CL)** Under C3\*, `Cert_K = R ∩ H`, so *class-K certifiability of every rational floored start*
  is exactly P. — **True** (C4 Theorem 1 + Theorem 2), and machine-checked in Part 1.
* **(EQ)** S2(b)'s obligation is *equivalent* to P. — **False.** S2(b)'s obligation is
  class-agnostic; P is class-K. §2.

## 2. Attack 1: the equivalence is one-way (class K is not the obligation)

S2's interface (T2/T3) requires, for every rational input, a finite exact certificate of the
correct fate. It does not fix the certificate class: it asks that *some* effective class cover each
start. Class K is one such class; a broader analytic class (an invariant torus, a Herman
hypersurface) is another. With `Cert_K = R ∩ H`:

* `R ∩ Q^8 ⊆ H` (P) says class K covers every rational floored start.
* S2(b)'s obligation says **some** sound class `CAll ⊇ Cert_K` covers every rational floored start.

So **P ⟹ S2(b)'s obligation**, and the converse needs the extra hypothesis that no class beyond K
covers a rational floored non-homographic start. Call that hypothesis **NK** (open). The obligation
is `P ∨ NK`; the first version kept only `P`.

The program's Part 1 makes this exact. Over *every* model with `CK = R ∩ H`, `(R∩Q ⊆ CK) ⟺
(R∩Q ⊆ H)`: claim (CL) is exact. But there is a model consistent with C3\* and soundness
(`CK ⊆ CAll ⊆ R`) in which `CAll` covers `R ∩ Q` while P fails (witness: `R = {0,1,2}`, `H = {0}`,
`Q = {1,2}`, `CAll = R`). Hence claim (EQ) is not valid: the reduction is the one-way implication
`(b') ⟹ (b)`. The genuine S2(b) remainder is `P ∨ NK`, and C4 §6 notes no mechanism is known for NK.

The "three sorries collapse to one" is therefore only the **class-K collapse**. Granting B5 (Sw off
the path) and the EXT reading of Q_II, the spin floor `T = NB` and Case-II do land on the class-K
question, whose statement is P; but the class-agnostic obligation and the difficulty of P both
survive (§3). The collapse is real inside K and removes nothing from the core.

## 3. Attack 2 (precise obstruction): P implies slice-Herman, strictly

The core's hardest open statement is the **slice-Herman conjecture**: `int_M R = ∅` (equivalently
`¬H_M`, C5-a Theorem 4 / herman-wall Lemma 2.2). The first version located P as the tail's
remainder without relating it to that conjecture. It is at least as hard.

**Lemma 3.1 (P ⟹ slice-Herman).** Assume `L0 ≠ 0`, C5-a Lemma 3 (`Fam ∩ M` is closed in `M` with
empty interior) and Meyer's density (C5-a Theorem A, `M(Q)` dense in `M`). Then
`¬(int_M R = ∅)` (i.e. `¬H_M`) implies `¬P`.

*Proof.* If `int_M R ≠ ∅` then `int_M R` is a non-empty open set. `Fam ∩ M` is closed with empty
interior, so `int_M R \ Fam` is open and non-empty. By density it contains a rational point `x0`.
Then `x0 ∈ R`, `x0 ∈ Q^8`, and `x0 ∉ Fam ⊇ H`, so `R ∩ Q^8 ⊄ H`, i.e. `¬P`. Taking the
contrapositive gives P ⟹ `int_M R = ∅` = slice-Herman. ∎

The program's Part 2 machine-checks the *set logic* of Lemma 3.1 over every topology on 3 points:
if `Q` is dense (every non-empty open meets `Q`), `H` is closed and of empty interior, and a
non-empty open set lies in `R`, then a rational point of `R` lies off `H`. The geometric inputs are
the named joins (C5-a Lemma 3, Meyer, herman-wall Theorem 4.1).

**Strictness.** Slice-Herman does **not** imply P. Under `int_M R = ∅`, `R` is closed and nowhere
dense but may still meet `Q^8` off `H` (C5-a §7, the thin case: "whether a specific closed nowhere
dense set, of positive measure if KAM applies, meets `Q^n`"). So P is *strictly stronger* than
slice-Herman. **The reduction to P does not lower the difficulty: it inherits, and exceeds, the
core's hardest open statement.** This is the precise obstruction to the first version's claim that
P is a genuine simplification.

## 4. A new exact lemma: rational starts on a rational fibre have rational distances

**Lemma 4.1.** Let `E0 ∈ Q`, and let `x0 = (q, v)` be a rational start of `M` (rational `q`, `v`).
Then all three mutual distances `r_ab = |q_a − q_b|` are rational.

*Proof.* `K = ½ Σ m_a |v_a|² ∈ Q` and `E0 ∈ Q`, so `U = K − E0 ∈ Q`. Write `s_ab = r_ab² = |q_a −
q_b|² ∈ Q_{>0}` and `√s_ab = c_ab √(f_ab)` with `c_ab ∈ Q` and `f_ab` a squarefree positive integer.
Then `U = Σ m_a m_b / r_ab = Σ (m_a m_b c_ab / s_ab) √(f_ab)`, a `Q`-linear combination of the
radicals `√(f_ab)` with **positive** coefficients. By a1 (distinct squarefree parts give
`Q`-independent square roots), `U ∈ Q` forces every coefficient of a non-trivial radical to vanish;
the coefficients are positive, so every `f_ab = 1`, i.e. every `s_ab` is a perfect square, i.e.
every `r_ab ∈ Q`. ∎

This **corrects the sibling leaf** `b4-s2-tail-rational-o-points`: for a rational start whose
*energy is rational* (a point of our fibre), the distances are rational, not in `Q(√5,√10)`. The
sibling's start `(0,0),(1,0),(3,1)` has distances `1, √5, √10`, hence potential
`1 + √5/5 + √10/10` and **irrational** energy: it is not on any rational fibre. The program's Part 3
checks both: the C5-a start has distances `1, 220/21, 221/21` and rational negative energy; the
off-fibre start has a non-zero radical part. Consequence for P: its domain is the rational-distance
starts of `R`, and a rational homographic (L0 ≠ 0) start is Euler collinear with rational ratio
(C4 Corollary 3). The exact homographic test of Part 4 is complete on this domain.

## 5. The corrected reduction

Under C3\* and the C4 joins J1–J7, taking `S2.FLOOR_FINITE` as the finite-segment certificate:

* **(a)** the launch side is finite: `(a) ⟺ (a')` by definition, and `(a')` is one bounded-window
  floor (B3 Theorem F). Unchanged from the first version.
* **(b)** *class-K* certifiability of the tail is **exactly P** (claim (CL), Part 1). S2(b)'s
  *class-agnostic* obligation is `P ∨ NK`; P implies it, not conversely (Part 1 witness). The first
  version's `(b) ⟺ (b')` is only `(b') ⟹ (b)`.
* **P ⟹ slice-Herman, strictly** (Lemma 3.1 and §3), so P is at least as hard as the core.

So the reduction is **one-way** and does **not** replace the three open sorries by a simpler single
one. What the first version got right — `Cert_K = R ∩ H`, the class-K equivalence, the finiteness of
the launch side — is kept. What it got wrong is the claim of *equivalence* and the implication that
P is the whole, and a lightened, remainder.

## 6. What is shown, and what still blocks S2

**Shown (machine-checked, no float).** `Cert_K = R ∩ H` gives the class-K equivalence (Part 1, all
models); the class-agnostic witness (Part 1); the set logic of P ⟹ slice-Herman (Part 2, all
topologies on 3 points); the rational-distance lemma on the C5-a and off-fibre starts (Part 3); the
Euler quintic identity, `(1,2,3)` has no rational Euler state (16 exact tests), a rational collinear
state off the quintic is not homographic, the `(19,38,230)` homographic state keeps its floor, the
C5-a start is off the families (Part 4); the soundness model (Part 0).

**Open, and still blocking S2.** (1) C3\* — the strategy's structural hypothesis. (2) The joins
J1–J7, J-B3, J-B5, the Q_II reading, the L0 = 0 join, Meyer (T0), a1, C5-a Lemma 3, C5-a
Theorem 4 / herman-wall Theorem 4.1. (3) **P** and **NK** — the two disjuncts of S2(b)'s
obligation; P is strictly stronger than slice-Herman, which is itself open. No node above S2 closes
from this leaf.

## 7. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-p-reduction.chem.py
# -> report line; "not finished (35 theorems; resting 24 on sorry)"; exit 0
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-p-reduction.chem.py
# -> 18 named sorries (below); exit 0
```

Named `sorry`s (18): `C3*`, `J1`, `J2`, `J3`, `J4`, `J5`, `J6`, `J7`, `J-B3`, `J-B5`, `Q_II`,
`L0-join`, `meyer`, `a1`, `fam-closed-empty-interior`, `herman-wall-negation`, `P`, `NK`.
