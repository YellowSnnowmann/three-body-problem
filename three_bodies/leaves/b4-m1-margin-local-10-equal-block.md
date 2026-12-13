# b4-m1-margin-local-10-equal-block: the equal-inner-mass (N3 = 0) block, and the first estimate that fails

Residual id `m1-margin-r13` (equal-mass splitting; T1/T3/T4 of `c2-m1-b5`). Group
`m1-margin`, node M1 outside H. Program:
`b4-m1-margin-local-10-equal-block.chem.py` (16 theorems; `--sorries` lists 5 named
steps, section 8). Markdown: this file. **Nothing else was edited.**

**Status: reduced, and sharper than b4/b5.** I do not prove the lemma and I do not refute
it. New in this attempt:

1. I **read the proofs**, not only the statements: GMPS sections 9.1 (proof of Thm 4.5) and
   9.2 (proof of Thm 4.7) in full, with the section list and a search of sections 5, 7, 8,
   10 to 12. No earlier leaf read these. The audit in section 2 below replaces the guess in
   `c2-m1-b5` T1 ("I expect it to go through unchanged") with a finding.
2. **Finding.** The hypothesis `m0 != m1` is used **nowhere explicitly** in the proofs.
   It enters only through three consequences, each carried by `N3` alone (section 2). So the
   equal-mass question is exactly: which of the three consequences the proofs really need.
3. **The first estimate that fails** (section 6): the lower bound `L^[-1] >~ Theta^{-1/2}` on
   the domain, used in 9.1 (line 6938) to divide and to fix the two channel phases at
   `sigma = (j-1) pi`. At `N3 = 0` it is false by a factor `e^{-a}` on the annulus, and the
   phases rotate with `arg eta0`. This corrects `c2-m1-b5` T1.
4. **H7 cannot be proved "without assuming a ring-breaking term"** (section 4). I prove the
   no-go: at `N3 = 0` the leading scattering maps are rotations about the origin, so their
   compositions preserve `I = |eta0|^2`, so `D S` has the eigenvalue 1 and is not hyperbolic.
   A term depending on `arg eta0` is **necessary**. Section 5 gives the conditional block
   once such a term is supplied.
5. **No start is produced.** The equal-mass fixed-pair OS+ orbit is reduced to `H6b`, `H6c`,
   `H6d`, `H7` and `T4`. The inner pair stays the equal pair `{0, 1}` at every step; I never
   relabel to an unequal pair.

## 0. Sources, read status, joins by reading

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1 (PDF text). | **Read this pass**: sections 9.1 and 9.2 in full (their proofs of Thm 4.5 and Thm 4.7); the statements of Prop 4.2 (with (35)), Thm 4.3, Remark 4.4, Thm 4.5 with (44) to (48), Prop 4.6 with (49), (50), Thm 4.7 with (51) to (54); the paragraph after Thm 4.5 (Poincare-Cartan reduction). **Read in outline / searched for `N3` and `m0 != m1`**: sections 5, 7, 8, 10, 11, 12 and Appendices A, B, C. The search finds `N3` only in Appendix C (the Melnikov potential) and in the definition (35); none of sections 5, 7, 8, 10 to 12 mentions it. |
| `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.md` | read in full (T1 to T4; sections 4, 5, 7). |
| `c2-m1-b4-audit-where-gmps-use-n3.md` | read in full (H6a to H9; sections 1, 2, 7, 9). |
| `c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md`, `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md` | read (heads). Join J-G taken from the latter. |
| `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `CORE-c2-m1.md` | read. |
| GMS16 (arXiv:1207.6531), GSMS17, Heggie-Rasio | **quoted only.** Nothing rests on them. |

Joins that no program checks:

1. **J-45** (read): the printed maps (45), the constants `A1, A2, A3` (46), the fixed points
   (47), the separation (48), Prop 4.6 with (49), (50), and the normal-form and block lemmas
   9.1 to 9.7 of sections 9.1 and 9.2, typed into the program as printed.
2. **J-N2N3** (read): the exponents of `N2` and `N3` in (35) are read off the printed formula.
3. **J-Kep** (textbook, recalled): the Kepler/Delaunay facts behind the parity statement
   (section 2) and the Legendre/Hansen weight parity.
4. **J-red** (read): the Poincare-Cartan reduction after Thm 4.5, which makes `L0` a fixed
   parameter and carries (45) over to the reduced Hamiltonian `L`.

Float runs: none. Every number in the program is an exact `Fraction` or a `show` identity.

## 1. The lemma

> **b4-m1-margin-local-10-equal-block.** With `m_i = m_j =: m > 0` and any `m_k > 0`,
> planar, reconstruct GMPS Theorem 4.5 on the annulus `D0` **without** its fixed-point
> clause, and Theorem 4.7's block and return map **at a zero of `Delta_J`**, with the uniform
> pair and gap controls. Prove the hyperbolicity and isolating-block estimates (`H5`, `H7`)
> rather than assuming a ring-breaking term. Then produce a real equal-inner-mass fixed-pair
> OS+ orbit and its block, or name the first estimate that fails.

Labels: GMPS bodies 0 and 1 are the inner pair (`m0 = m1`), body 2 the far body. `N2, N3` are
their (35); `Theta` the (large) parameter; `eta0 in C` the scattering variable; `L0 in [1/2, 2]`.

## 2. Where `m0 != m1` is used in GMPS (reading report)

I read the two proofs and searched the rest. Result: **the proofs never use `m0 != m1`
directly.** They use only three consequences, all carried by `N3` (35):

* **(a) The excluded ball is off-centre.** `D~ = D_{rho Theta^{-3/2}}(0,0) \ D_{rho Theta^{-2}}(eta_bad, eta_bad)`,
  `eta_bad = N3 L0^{5/2} Theta^{-2}/(24 sqrt2 N2)` (Prop 4.2). At `N3 = 0`, `eta_bad = 0` and
  `D~` is an annulus `rho Theta^{-2} <= |eta0| <= rho Theta^{-3/2}`.
* **(b) A lower bound on the first harmonic.** Section 9.1 divides `M_Lambda = 0` by `-2 L^[-1]`
  (their line 6939), using `L^[-1] >~ Theta^{-1/2}` on `D~` (their line 6938), to reach
  `sin(omega u* - gamma) + O(Theta^{-1/2}) = 0` and fix the two channels at
  `gamma^j = omega u* + (j-1) pi + O(Theta^{-1/2})` (their (156)). The `Theta^{-1/2}` size and
  the phase lock come from the **constant term** of `L^[1]`, which is `(N3/32) sqrt(pi/2) L0^6 Theta^{-1/2}`
  (Prop 4.2), i.e. `propto N3`.
* **(c) Two fixed points.** (47), `eta0^j = (5 N3/(8 N2)) sqrt(L0^3/(2 L0)) Theta^{-2} + O(Theta^{-3} log^2 Theta)`,
  is **linear in `N3`**, so both fixed points sit at the origin at `N3 = 0`. Their separation
  (48), `eta0^2 - eta0^1 = -(4/sqrt pi) L0^{1/2} Theta^{9/2} e^{-a} (1 + O(Theta^{-1} log^2 Theta))`,
  carries `N3` to the power **0** and survives.

The program checks (a) to (c) as exact algebra (sections A and B). Everything the two proofs
do is then a consequence of (b) and (c). So:

* **Thm 4.5 (T1).** Fails at (b). At `N3 = 0`, `|L^[1]| = b |eta0|` with
  `b = nu~ (3 N2/4) sqrt(pi) L0^{7/2} Theta^{3/2} e^{-a}` (parity, b4 section 4). On the inner
  rim `|eta0| = rho Theta^{-2}` this is `propto Theta^{-1/2} e^{-a}`, a factor `e^{-a}` below the
  printed `Theta^{-1/2}`. And `arg L^[1] = arg eta0` rotates over `D~`, so (156)'s phase lock
  at `sigma = (j-1) pi` is false. The two channels **do** exist (they are the critical points
  of `sigma -> Re(L^[1] e^{i sigma})`), but their phases are `omega u* + (j-1) pi - arg eta0 + ...`,
  which rotate with the point. Therefore `c2-m1-b5` T1 ("goes through unchanged") is **wrong
  as stated**; the corrected T1' has a `z`-dependent channel phase and a remainder that (161)
  does not justify at `N3 = 0`.
* **Thm 4.7 (T3).** Fails at (c). Lemma 9.1 does a finite Birkhoff normal form **around the
  elliptic fixed point `z0^1` of `S^1`**. At `N3 = 0`, `z0^1 = 0` is not fixed: `S^j(0) = 0`
  by parity but `D S^j(0)` is the rotation by `-nu~ pi L0^4 A1 Theta^{-3} = O(Theta^{-3})`, not
  the identity. So Lemma 9.1 has no input, and the whole chain 9.1 to 9.7 (KAM torus, normal
  form, block) is not started.

## 3. The `N3 = 0` algebra (proved, exact)

All in the program, exact and mass-free where stated.

* `N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5)`, so `N3 = 0` iff `m0 = m1` (section A).
* `A3 = -(15/64) sqrt(2) L0^{3/2} N3`, so `A3 = 0` iff `m0 = m1`; the maps (45) then have no
  constant translation term (section B). The printed constant is a join (J-45).
* The fixed points (47) are `propto N3`, so at `N3 = 0` both are at the origin (section B).
* The separation (48) is `N3`-free and equals the ring diameter `2 r*`,
  `r* = b/(kappa A1) = (2/sqrt pi) L0^{1/2} Theta^{9/2} e^{-a}` (section B).
* Write `I = |eta0|^2`. The linear part of (45) at `A3 = 0` is
  `eta0 [1 - i kappa (A1 + 2 A2 I)]`, `kappa = nu~ pi L0^4 Theta^{-3}`. Its modulus squared is
  `1 + kappa^2 (A1 + 2 A2 I)^2 = 1 + O(Theta^{-6})`. So to the printed order `Theta^{-5}` it is
  a **rotation about 0** of angle `-kappa (A1 + 2 A2 I)` (section C). The modulus defect is
  `O(Theta^{-6})`, the same order as the printed remainder `R^j` of Thm 4.5.

## 4. H7 needs a ring-breaking term (proved)

Claim (section C of the program): at `N3 = 0` the leading maps are rotations, so **no
isolating block exists at that order.** Proof by hand.

* To the order GMPS print, `S^j(eta0) = e^{-i kappa (A1 + 2 A2 I)} eta0 (1 + O(Theta^{-6}))`.
  Both maps preserve `I` to `O(Theta^{-6})`: `S^j = e^{i phi_j(I)} (1 + O(Theta^{-6}))`.
* A composition of maps `e^{i phi(I)}(1 + O(Theta^{-6}))` is again of that form. So
  `S~ = (S^1)^M o S^2 = e^{i Phi(I)}(1 + O(Theta^{-6}))` preserves `I` to that order. Every
  orbit of `S~` stays in a level set `{I = const}` up to `O(Theta^{-6})`.
* `I(S~(z)) = I(z)` gives `grad I` as a left eigenvector of `D S~(z)` with eigenvalue `1`. So
  `D S~(z)` has the eigenvalue `1` and is **not hyperbolic**.
* GMPS Lemma 9.7 needs `D S~(z)` hyperbolic with eigenvalue `>~ kappa~^{-1} > 1` on a rectangle
  `R`. With eigenvalue `1` present, `R` is not an isolating block.

Therefore **a term depending on `arg eta0` is necessary.** The task's "prove H7 rather than
assuming a ring-breaking term" cannot be met unconditionally: the leading order is
rotation-symmetric, and the theorem is false there. This is the same conclusion as
`c2-m1-b4` section 7.1, now located in GMPS's own coordinates and traced to (45) with `A3 = 0`.

## 5. The conditional block, given a ring breaker

The ring `{I = r*^2}` is where the rotation `-kappa(A1 + 2 A2 I) + (-1)^{j-1} b/sqrt(I)` of
channel `j` vanishes to two terms. With a `psi = arg eta0`-dependent modulation
`eps = eps(nu, L0)` (b4 section 8), `S^1` near the ring is close to the time-one map of
`H_1 = omega I - 2 b sqrt(I)(1 + eps cos 2(psi - psi0))`, `omega = kappa A1 = b/r*`. This is a
`1:1` resonance, so the modulation does **not** average out. Then, exactly as in GMPS 9.2:

1. `H_1` has `2` elliptic and `2` hyperbolic fixed points on the ring (islands).
2. Birkhoff normal form about the elliptic point (**GMPS Lemma 9.1**) and action-angle
   coordinates (**9.2**) apply, because there is now an elliptic fixed point. The constants
   `C1 = T Theta^{-3} + O(Theta^{-5})` with `T != 0` (from `N2`, no mass hypothesis) are
   unchanged.
3. KAM (**9.3**) gives an invariant torus `T*` for `S^1`.
4. Normal form about `T*` (**9.4**) gives `B~(J) = b0 + b1 J` with `b1 != 0`.
5. The transversality of `T*` with `(S^2)^{-1}(T*)` is the analogue of **9.5**, `g_1(psi) = C2 Theta^{-2} cos psi`, but at `N3 = 0` the displacement is the island shift
   `2 omega r* ~ r* Theta^{-3}` rather than `(lambda_2 - 1) Delta / rho ~ Theta^{-2}`. Its ratio
   to the island half-width `dr = 2 r* sqrt(eps) ~ r* Theta^{-3/2}` (program, section D) is
   `~ Theta^{-3/2}`. So the cross-angle is real but smaller than GMPS's; the block can be taken
   with `kappa~ ~ dr`, and the trace argument of **9.7** gives `D S~` hyperbolic with eigenvalue
   `>~ kappa~^{-1}`.

The island and ring sizes `dr = 2 r* sqrt(eps)`, `2 omega r* = 2 kappa A1 r*`, and
`dI = 4 r*^2 sqrt(eps)` are checked as exact algebra (program, section D). What is **not**
written out here is the derivative bookkeeping that proves the transversality is above the
remainder — that is exactly `H7`, and it needs `H6b` (the second-order splitting) to know
`eps` at the printed order.

## 6. The first estimate that fails

**GMPS section 9.1, line 6938: the lower bound `L^[-1] >~ Theta^{-1/2}` on `D~`,** used to
divide `M_Lambda = 0` and to lock the channel phases at `sigma = (j-1) pi` (their (156)). At
`m0 = m1` it fails by `e^{-a}` on the annulus, and the phase is `arg eta0`, not a constant.
Equivalently, in Thm 4.7's chain, the first failing input is **GMPS Lemma 9.1's hypothesis**
that `z0^1` is an elliptic fixed point; (47) is `O(N3)` and `D S^j(0) = e^{-i kappa A1}` is a
rotation by `O(Theta^{-3})`.

I name this rather than a start. The equal-mass fixed-pair OS+ orbit is **not** produced.

## 7. Programming notes

| Section | What |
| --- | --- |
| A | `N3 = 0` iff `m0 = m1`; odd multipole weights vanish at equal masses (sampled). |
| B | `A3 propto N3`; fixed points `propto N3`; separation (48) `N3`-free. |
| C | The leading map at `A3 = 0` is a rotation to `O(Theta^{-6})`; a rotation is not hyperbolic; an `I`-preserving map has eigenvalue `1`. |
| D | Ring radius, island half-width `dr = 2 r* sqrt(eps)`, the shift `2 omega r*`, the channel-angle difference `2 b/r*`. |
| E | `H6b`, `H6c`, `H6d`, `H7`, `T4` as named `sorry`s, and the assembly. |

Run: `uv run chemlean three_bodies/leaves/b4-m1-margin-local-10-equal-block.chem.py` gives
"not finished (16 theorems; resting 6 on sorry, 2 on assumptions)". The "assumptions" are the
`given` blocks of the every-case proofs. `--sorries` lists 5 named steps: `H6b`, `H6c`,
`H6d`, `T4`, `H7`.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run; this leaf
edits no shared file and does not touch `what_is_left_is_open`.

## 8. What this does and does not do

* It does **not** close M1 for equal masses, in either direction, and produces **no** start.
* It moves the equal-mass question onto the exact GMPS steps, having read them. The single
  new estimate is still `H6b` (a second-order splitting of the invariant manifolds at
  `m0 = m1`, to relative `o(Theta^{-3/2}) e^{-a}` for the linear first harmonic and
  `o(Theta^{-6})` for the power-law linear part), with `H6c` (the `Theta^{-3}` ring modulation
  is not identically zero in `L0`) and `H6d` (resonant normal form). `T4` (uniform gaps) is
  the same join the unequal case needs.
* It **corrects** `c2-m1-b5` T1: Thm 4.5's proof does not go through unchanged at `N3 = 0`;
  the channel phases rotate with `arg eta0`, and the printed `O(Theta^{-6})` remainder in
  (161) is not justified there.
* It **proves** the necessity of a ring-breaking term (section 4), so the task's wording
  "rather than assuming a ring-breaking term" is discharged in the honest direction: no block
  exists without one.
* The inner pair stays the equal pair `{0, 1}`. No relabelling to an unequal pair is used
  anywhere. For `m0 = m1 != m2` the unequal pair `{0, 2}` is covered separately by `c2-m1-a3`;
  this leaf is only about the fixed equal pair.
