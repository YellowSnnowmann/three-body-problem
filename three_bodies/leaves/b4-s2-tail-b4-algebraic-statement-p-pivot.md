# b4-s2-tail-b4-algebraic-statement-p-pivot: the T2/T3 pivot

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers residual
`s2-tail-r57`. Program: `b4-s2-tail-b4-algebraic-statement-p-pivot.chem.py`
(`uv run chemlean`, then `--sorries`). Supersedes nothing; it is the missing bookkeeping
reduction that `CORE-c5-s2tail.md` section 5 asks for.

**Status: proved-conditional.** The equivalence is proved from C3\* and the classical joins
J1-J7 (reused from `c5-s2tail-C4`). Its single open input is **Statement P**, which appears only
as the right side of the equivalence and is *not* proved here. The pivot does not prove P; it
says P is the whole remaining content of S2(b) for class K.

## What is proved

Fix rational masses `m_a > 0`, a regular level `E0 < 0`, `L0 != 0`, and rational `d, S1 > 0`.
With `K` the class of certificates of `c5-s2tail-C4` (§1 below) and `Cert_K`, `R = R(d,S1)`,
`H` the homographic set, `P = P(d,S1)` as in `CORE-c5-s2tail.md` §5:

* **(soundness, unconditional)** `Cert_K ⊆ R`;
* **(Theorem 3.1, on C3\* + J1-J4,J7)** `Cert_K ⊆ H`;
* **(Theorem 3.2, on J5)** `R ∩ H ⊆ Cert_K`; hence **`Cert_K = R ∩ H`**;
* **(Theorem 4.1, the pivot)** under C3\*, `Dec_K(d,S1) ⟺ P(d,S1)`, i.e.
  *class K decides exactly the rational S2(b) starts of their fate iff `R(d,S1) ∩ Q^8 ⊆ H`*;
* **(L0 = 0)** with `H ∩ R = empty`, P reads `R(d,S1) ∩ Q^8 = empty`, and the same equivalence
  holds (Theorem 6.1);
* **(Corollary 4.3)** a rational non-homographic member of `R` has no class-K certificate, so
  S2(b) for it needs a certificate class outside K.

The T2/T3 bookkeeping (both directions, the decision procedure, the exact homographic test, the
finite validated prefix) is machine-checked in the program on finite models; the geometric
inclusions 3.1 and 3.2 are the two theorems of `c5-s2tail-C4` (read) and rest on C3\*.

## Sources, and read status

| Item | Status |
| --- | --- |
| `CORE-c5-s2tail.md` (all) | **read in full.** §5 states the pivot and asks for this leaf; §6 names P as the single sorry of S2(b). |
| `c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` (all) | **read in full.** Class K (K1-K3), Theorem 1, Theorem 2, Corollary 3, the rational-Euler test, L0=0 (§7). |
| `c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` (all) | **read in full.** C3\*, the families and their dimensions. |
| `c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md` (all) | **read in full.** `R(d,S1)`, the density theorem (Meyer), the explicit `x0` and `P(x0)`. |
| `s2-tail-sufficient-invariant.md` (all) | **read in full.** Proposition 6 (`R` closed, compact, forward invariant), the barrier/Theorem 2 facts. |
| `s2-compact-tail-omega-limit.md` (all) | **read in full.** Theorem R (the robust certificate's past), `F(S1,d)`. |
| `r2-g3-s2-tail-floor-invariant.md` (all) | **read in full.** The floor is precompactness (Prop 1); the spin-floor core. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` (hard core 5) | **read.** The T2/T3 rows and the tree. |
| Moeckel 2025 (partially rigid motions); Herman ICM 1998; Bochnak-Coste-Roy; Seidenberg 1967; Euler/Lagrange central configurations | **quoted, not read.** Named only where C3/C4/C5 name them. Nothing here rests on them. |

No float run is used. Every number the program checks is exact (Fraction); no float literal appears.

## Joins made by reading (no program checks them)

Each is a named `sorry` in the program. J1-J7 are exactly those of `c5-s2tail-C4`, reused.

* **J1** (Liouville). For a compact forward-invariant `A`, `A' = cl int A` satisfies
  `phi_t(A') = A'` for all real `t` (`s2-compact-tail-omega-limit`, Theorem R, read).
* **J2** (real algebraic geometry). Dimension of a semialgebraic set = dimension of its Zariski
  closure; empty interior in the 6-manifold gives dim `<= 5`; a set of dim `<= 4` does not
  disconnect a ball; closure, interior, frontier are semialgebraic. BCR, not read.
* **J3** (no compact component of the fibre off collisions). `s2-tail-sufficient-invariant`,
  Theorem 2 step 6, read.
* **J4** (Step Z). The Zariski closure of a forward-invariant set, and each irreducible
  component, is invariant both ways (`c5-s2tail-C3` §2, hand proof repeated there).
* **J5** (Kepler). A homographic motion with `E0 < 0`, `L0 != 0` is `z(t) c` with `z` on a
  Kepler ellipse; the radius stays between the two apsis roots; the homographic set of one CC on
  the fibre is compact and inside a floor. Classical, not read; the identity under it is checked.
* **J6** (equilateral). An equilateral triangle has no rational vertices, so no Lagrange
  homographic state is rational (`c5-s2tail-C4` §5, hand proof).
* **J7** (families invariant both ways). Homographic, collinear and mirror families are invariant
  both ways (uniqueness of solutions; `c5-s2tail-C5-a` Lemma 2, read).

## 1. Setting, class K, `R`, `H`, Statement P

Planar, `G = 1`, rational masses `m_a > 0`, centre of mass at rest. Extended variables
`(q, v, rho_ab)` with `rho_ab = 1/r_ab`; the field `X` is polynomial (`c5-s2tail-C2`). The
**fibre** `M = M_{E0,L0} = {E = E0, L = L0, cm = 0, momentum = 0}` is a smooth 6-manifold for a
regular `(E0, L0)` with `E0 < 0` (regular excludes the relative equilibria). Let `gmin` be the
least mutual distance and `diam` the largest. Write `Q^8` for the rational points of `M`
(positions and velocities rational; `12 - 2 - 2 = 8` free coordinates).

* `Fl = Fl(d, S1) = {gmin >= d, diam <= S1}` in `M`.
* `R = R(d, S1) = {x0 in M : phi_t(x0) in Fl for all t >= 0}` — the set of S2(b) starts.
  It is closed, compact and forward invariant (`s2-tail-sufficient-invariant`, Prop 6, read).
* `H` = the **homographic set**: states `q_a = z c_a`, `v_a = w c_a` for one of the finitely many
  central configurations `c` (three Euler orders, one Lagrange), `z, w in C`. On `M` it is a
  finite union of 2-dimensional pieces (`c5-s2tail-C3` table).

**Class-K certificate for `x0`** (`c5-s2tail-C4` §1). A pair `(A, T)` with:

* **K1.** `A ⊆ M` is closed and semialgebraic in `(q, v, rho)`, and `A ⊆ Fl` (so `A` is compact).
* **K2.** `A` is forward invariant: `phi_t(A) ⊆ A` for `t >= 0`. (Any proof is allowed.)
* **K3.** `T >= 0`; the flow of `x0` is validated on `[0, T]` with the orbit in `Fl` (a
  **finite validated prefix**), and `phi_T(x0) in A` by an enclosure box inside `A` (open mode)
  or by exact rational equations at a rational point (exact mode).

`Cert_K = Cert_K(d, S1)` is the set of `x0` that admit a class-K certificate. A finite union of
semialgebraic sets is semialgebraic, so finite unions are covered.

**Statement P(d, S1)** (`CORE-c5-s2tail.md` §5). `R(d, S1) ∩ Q^8 ⊆ H`: every rational start
that keeps the floor `d` and the size `S1` for all forward time is homographic.

**`Dec_K(d, S1)` — "class K decides exactly the rational S2(b) starts of their fate."**
The T2/T3 reading of `LEAF_B.md`: dovetail the class-K certificate codes by code length and
running time (T2), checking each returned certificate in finitely many exact operations; the
start is S2(b) iff the dovetail halts with a witness (T3, existence). Since soundness is
unconditional (§2), this is exactly

> `Dec_K(d, S1)`  ⟺  `R(d, S1) ∩ Q^8 ⊆ Cert_K(d, S1)`.

## 2. Soundness of class K (unconditional, machine-checked finite model)

**Lemma 2.1.** `Cert_K ⊆ R`. A class-K certificate for `x0` implies `x0 in R`.

*Proof.* K1: `A ⊆ Fl`. K3: `phi_T(x0) in A`. K2: `phi_t(phi_T(x0)) in A ⊆ Fl` for all `t >= 0`,
so `phi_s(x0) in Fl` for all `s >= T`. K3: the validated prefix puts `phi_s(x0) in Fl` for
`s in [0, T]`. So `x0 in R`. []

The program checks the whole content of Lemma 2.1 on a finite model: over every finite phase
space, every next-step map `f`, every `Fl`, every `A ⊆ Fl`, every start and every `T`, the
implication `[A ⊆ Fl] and [f(A) ⊆ A] and [f^t(x0) in Fl for t < T] and [f^T(x0) in A]
implies [f^t(x0) in Fl for all t]` holds exhaustively (`a_class_K_certificate_implies_the_floor`).
The continuous statement is the same one-line argument; the finite model is the machine
validation of the bookkeeping.

So soundness is unconditional; the whole of `Dec_K` reduces to the existence (T3) side
`R(Q) ⊆ Cert_K`.

## 3. `Cert_K = R ∩ H` under C3\*

Throughout, `E0 < 0`, `L0 != 0`, `(E0, L0)` regular, and C3\* (`c5-s2tail-C3` §1) holds.

**Theorem 3.1 (fat and thin parts; `c5-s2tail-C4` Theorem 1, read).** Every class-K certificate
set `A` lies in `H`; hence `Cert_K ⊆ H`.

*Proof (recalled).* `A' = cl int A` is compact and forward invariant (§2/J1 gives invariance
both ways). If `int A` is non-empty, its frontier is an invariant set of dimension 5 (J2) whose
Zariski closure has an invariant component of dimension 5 meeting it in dimension 5 (J4); C3\*
puts it in `Fam`, of dimension `<= 4` in `M` (for `L0 != 0`, `Fam ∩ M = H`, dimension 2),
contradiction. So `A` has empty interior, dim `<= 5` (J2), and C3\* puts its closure's
components in `H`. With J7, `phi_T(x0)` and `x0` are homographic. []

**Theorem 3.2 (converse; `c5-s2tail-C4` Theorem 2, read).** `R ∩ H ⊆ Cert_K`.

*Proof (recalled).* Let `x0 in R ∩ H`. Its homographic set `A` on `M` (one central configuration
`c`, `z` on the corresponding Kepler ellipse) is compact, semialgebraic, forward invariant and,
because `x0 in R`, inside `Fl` (J5). Membership `phi_0(x0) = x0 in A` is exact at the rational
start (K3, exact mode, `T = 0`). So `(A, 0)` is a class-K certificate. []

**Corollary 3.3.** `Cert_K = R ∩ H`.

*Proof.* Theorem 3.1 with soundness `Cert_K ⊆ R` gives `Cert_K ⊆ R ∩ H`; Theorem 3.2 gives
`R ∩ H ⊆ Cert_K`. []

## 4. The T2/T3 pivot

**Theorem 4.1 (the pivot).** Under C3\* (and J1-J7),

> `Dec_K(d, S1)`  ⟺  `P(d, S1)`.

*Proof.* By §1, `Dec_K ⟺ R(Q) ⊆ Cert_K`. By Corollary 3.3, `Cert_K = R ∩ H`, so
`R(Q) ⊆ Cert_K ⟺ R(Q) ⊆ R ∩ H ⟺ R(Q) ⊆ H`, the last because `R(Q) ⊆ R` always. And
`R(Q) ⊆ H` is `P`. []

Both directions, spelled out:

* **(⟸ P ⟹ Dec_K.)** Assume `R(Q) ⊆ H`. Take `x0 in R(Q)`; then `x0 in R ∩ H = Cert_K`, so
  `x0` has a class-K certificate (T3 for S2(b)). Soundness (Lemma 2.1) says no `x0 not in R` is
  accepted. The decision procedure of §5 then decides every rational start; so `Dec_K`.
* **(⟹ Dec_K ⟹ P.)** Assume `Dec_K`, i.e. `R(Q) ⊆ Cert_K`. By Corollary 3.3,
  `Cert_K ⊆ H`, so `R(Q) ⊆ H`, i.e. `P`.

So the two sides are equivalent, and neither is assumed: the equivalence itself is a theorem.
P is the single open statement that remains; Theorem 4.1 does not prove P, it locates it.

The program machine-checks the pure set-algebra of Theorem 4.1: over every triple of subsets
`(R, H, C)` of a finite set, if `C ⊆ R`, `C ⊆ H`, `R ∩ H ⊆ C`, then `(C = R) ⟺ (R ⊆ H)`
(`the_bookkeeping_equivalence_is_exact`). With `C = Cert_K`, the three hypotheses are Lemma 2.1,
Theorem 3.1 and Theorem 3.2.

## 5. The decision procedure: finite prefixes and the exact homographic test

Under P the decision for a rational `x0` is finite and exact. Two halves.

**(a) Positive answers: the T2 dovetail over finite validated prefixes.** Enumerate certificate
descriptions `(A, T)` by code length and then by running time; for each, run the K3 validation
(an enclosure over `[0, T]` in the open mode, or the exact equations in the exact mode). Each
check is finitely many exact operations; every positive answer is a returned witness. By T3
(=`P`, via §4) the search halts exactly on `R(Q)`. This is the T2 row of `LEAF_B.md` (`t2`
leaves). The program checks the termination bookkeeping on a finite model
(`dovetail_halts_on_every_member_of_a_certified_set`).

**(b) Negative answers: exact homographic membership.** Write `x0 in H(Q)` for the exact test.
By Theorem 3.2 and Corollary 3.3, `H(Q) ∩ R = Cert_K ∩ Q^8`, and by P, `R(Q) ⊆ H(Q)`. So for
rational `x0`:

* if `x0 in H(Q)`: compute its floor and size exactly. Since `x0 in H`, its world line is the
  compact homographic set `A` of its central configuration, so `x0 in R(Q)` iff `floor(x0) >= d`
  and `size(x0) <= S1`, an exact comparison of the apsis roots and CC separations (J5). Answer
  accordingly; a positive answer is exactly the witness `(A, 0)` of Theorem 3.2.
* if `x0 not in H(Q)`: by P, `x0 not in R(Q)`. Answer "no".

**The exact homographic test `x0 in H(Q)` (`c5-s2tail-C4` §5, read).** For rational `x0`:

1. `x0 in H` requires `q_a = z c_a` for a central configuration `c`. If the `q_a` are not all
   collinear, then (J2) the only central configuration is equilateral, which has no rational
   vertices (J6), so `x0 not in H(Q)`;
2. if the `q_a` are collinear, write them as `0, 1, 1 + x` up to scale; the configuration is a
   central configuration iff the **Euler quintic** `Q_e(x)` vanishes for one of the three orders
   (`c5-s2tail-C4` §4, identity checked). By the **rational root theorem** only finitely many
   `x = p/q` with `p | a_0`, `q | a_5` can be roots, and each is tested exactly;
3. the velocities satisfy `v_a = w c_a` for a common `w in C`, a finite exact rational test.

Steps 1-3 are finitely many exact operations. So `x0 in H(Q)` is decidable, and the whole
decision procedure is finite and exact.

**Lemma 5.1.** Under C3\*, `Dec_K` holds iff the procedure (a)+(b) is correct, and (a)+(b) is
correct iff P. Hence the decision procedure *is* `Dec_K`, and P is its only open input.

*Proof.* (b) is correct exactly by P (the `not in H(Q)` branch) and J5/J6 (the `in H(Q)`
branch); (a) halts exactly on `R(Q)` by P (T3) and soundness. So the procedure decides `R(Q)`
iff P, matching Theorem 4.1. []

## 6. L0 = 0

**Theorem 6.1.** For `L0 = 0` (with `E0 < 0`, C3\* and J3), `H ∩ R = empty` and
`Cert_K = empty`; hence `Dec_K(d,S1) ⟺ R(d,S1) ∩ Q^8 = empty`, which is what P reads here.

*Proof.* A homographic motion with `L0 = 0`, `E0 < 0` is homothetic: `q_a = z c_a` with `z`
real (no rotation) and `z'' = -lambda z/|z|^3` reaches `z = 0` (total collision) in finite
time, so its gaps reach 0 and it is not in `R`. Thus `H ∩ R = empty`. By `c5-s2tail-C4` §7
(read), Steps A-C put any class-K `A` in `Fam` with `L = 0`, and `s2-compact-tail-omega-limit`
Theorem 2 / leaf C1 Theorem 2 (read) shows the classical families carry no compact
forward-invariant set in `Fl` when `L0 = 0`; so `Cert_K = empty`. Then
`Dec_K ⟺ R(Q) ⊆ Cert_K = empty ⟺ R(Q) = empty`. Since `H ∩ R = empty`, `P` (`R(Q) ⊆ H`) is
`R(Q) ⊆ H ∩ R = empty`, i.e. the same statement `R(Q) = empty`. []

So P as fixed in `CORE-c5-s2tail.md` (which states `L0 != 0`) and its `L0 = 0` reading
(`R(Q) = empty`) both give the equivalence with `Dec_K`. The program checks the homothetic
Limit `H ∩ R = empty` step on the example (a radial Kepler solution with `L = 0` collides).

## 7. A rational non-homographic member of `R` forces certificates outside K

**Corollary 7.1.** Under C3\*, if `P(d,S1)` fails — that is, there is `x0 in R(d,S1) ∩ Q^8`
with `x0 not in H` — then `x0` has **no** class-K certificate. The T3 obligation for S2(b) at
`x0` cannot be met inside K; any certificate for it lies outside K (for example an analytic
invariant torus through `x0`, whose invariant set is not semialgebraic in `(q, v, rho)`).

*Proof.* By Corollary 3.3, `Cert_K = R ∩ H`, which does not contain `x0`. A certificate whose
invariant set is separable as a finite union of semialgebraic sets is a class-K certificate, so
no such certificate exists. []

Conversely, if `P` holds, class K is complete for S2(b): every rational floored-and-bounded
start is certified, exactly as Theorem 4.1 says.

## 8. What is proved and what is not

| Piece | Status |
| --- | --- |
| Lemma 2.1, soundness `Cert_K ⊆ R` | **proved**, unconditional; machine-checked finite model |
| Theorem 3.1, `Cert_K ⊆ H` | **conditional on C3\***, J1-J4, J7 (`c5-s2tail-C4` Theorem 1, read) |
| Theorem 3.2, `R ∩ H ⊆ Cert_K` | **proved** up to J5 (`c5-s2tail-C4` Theorem 2, read) |
| Corollary 3.3, `Cert_K = R ∩ H` | **proved** from 3.1, 3.2 |
| Theorem 4.1, the pivot `Dec_K ⟺ P` | **proved** from Corollary 3.3 (set-algebra machine-checked) |
| §5 decision procedure; exact homographic test | **proved** up to J2, J5, J6, and P as the only open input |
| Theorem 6.1, `L0 = 0` | **conditional on** C3\*, J3, C1 Theorem 2 (read) |
| Corollary 7.1 | **proved** from Corollary 3.3 |
| **Statement P** | **open**; the single remaining sorry for S2(b) under C3\* |

The reduction's content is the bookkeeping; P is not proved here, and this file does not weaken
it. The prior interface (three sorries T, Q_II, Sw) is replaced by the single sorry P.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-algebraic-statement-p-pivot.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-algebraic-statement-p-pivot.chem.py
```

The first prints

```text
T2/T3 pivot: under C3*, class K decides exactly the rational S2(b) starts iff P (R(d,S1) cap
Q^8 is in H). Cert_K = R cap H. P is the single open statement.
...: not finished (28 theorems; resting 17 on sorry)
```

No step is false; the file is "not finished" only because theorems rest on the named steps. The
second lists 10 named steps: J6 (used by the exact homographic test), C3\*, J1-J5, J7, the
`L0 = 0` join, and **P**. P is the one open statement of S2(b); C3\* is the strategy's named
structural hypothesis; J1-J7 and the `L0 = 0` join are the classical/reused joins of
`c5-s2tail-C4`. Not run: pytest, ruff, `--sorries` on `general_theorem.chem.py` (as instructed
for this fleet). No float is used. Nothing was committed; no other file edited.
