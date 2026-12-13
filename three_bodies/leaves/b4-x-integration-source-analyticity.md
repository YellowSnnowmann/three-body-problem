# b4-x-integration-source-analyticity: the analyticity source, read and verified

Group `x-integration` of the non-H fleet. Residual **x-integration-r91**. This leaf
reads, source by source, the seven citations the task names, states the exact content read
this round, checks the finite consequence where one exists, and marks each unread proof a
named `sorry`. It is the analyticity-focused companion of
[b4-x-integration-source-library](b4-x-integration-source-library.md); where the two differ,
this leaf is the later read and says so.

Program: [b4-x-integration-source-analyticity.chem.py](b4-x-integration-source-analyticity.chem.py).

**Status: proved-conditional. `strict_closed = false`.** Every source was read this round
at the level stated in §0; the finite consequences are checked in chemlean. The conclusions
that lean on a cited theorem (the real-analyticity of the stable graph, the c5 rational
start, the t3 partition) are conditional on the named `sorry`s. No theorem is weakened, no
bound widened, no case dropped, and no refutation is treated as closure. Nothing here
decides any rational start. No H theorem is assumed.

## 0. The sources, and what I read this round

| Source | Read status (this round) |
| --- | --- |
| **BFM (I)** = Baldomá–Fontich–Martín, *Invariant manifolds of parabolic fixed points (I)*, arXiv:1603.02533 | **read** (statements §1, §2 incl. Thm 2.4/Cor 2.5/Thm 2.8/Cor 2.9/Thm 2.10/**Cor 2.11**; proof cores §7.3–7.4, §8, **§9 verbatim**, §10; §11 references). §3–6 and §7.1–7.2 (algorithm, differentiable bounds) not read page by page. |
| **BFdlLM07** = Baldomá–Fontich–de la Llave–Martín, DCDS **17**(4):835–865 (2007) | **statement + abstract read.** This is the paper §9 cross-references. Its Theorem 2.1 is the **one-dimensional** case; its contraction operator is `S⁰∘F` (their (4.53)). |
| **BFM (II)** = same authors, *…(II). Approximations by sums of homogeneous functions*, **arXiv:1603.02535** | **statements read** (title/abstract verified; Thm 2.2 and 2.9 as quoted by BFM (I)). Proofs not read. **Not** arXiv:2401.05742 (the degenerate-tori paper). |
| **Herman**, ICM 1998, Doc. Math. extra vol. II, 797–808, DOI 10.4171/DMS/1-2/76 | **read** (§7, quoted verbatim in §4). |
| **Pila-Wilkie**, Duke Math. J. 133 (2006) | **statement read** (standard form). Proof not read. |
| **Julliard-Tosel**, CMDA **76**(4):241–281 (2000), DOI 10.1023/A:1008346516349 | **abstract read verbatim this round** (§6). Proof not read. |
| **Moeckel**, arXiv:2506.13570 (2025); arXiv:2407.17812 (2024) | **abstracts read this round** (§7). |
| **Meyer**, K. R. *Periodic Solutions of the N-Body Problem*, LNM 1719 (1999) | **table of contents read this round** (§8); no rational-points chapter. |
| **Chazy**, Ann. ENS 1922 / JMPA 1929 | **read via Gorodetski–Kaloshin**, arXiv:2610.25750, Theorem 1 (§9, quoted verbatim). The 1922 original not read. |
| arXiv:1812.01286 (BFM, *Whiskered parabolic tori…*) | **distinguished** (§1): it, not BFM (I), carries the Diophantine condition. |

Nothing rests on a source only quoted: where a needed consequence is not one of the exact
checks, it stays a named `sorry` in the program. No float run is used.

## 1. BFM (I) — the analytic clause and the hypothesis set, read

**The analytic clause (read).** BFM (I) gives it in six places, all consistent:
Theorem 2.4 (map case), Corollary 2.5 (existence), Theorem 2.8 (parametric map),
Corollary 2.9 (parametric existence), Theorem 2.10 and **Corollary 2.11** (flow case):

> *if `F, K^≤` and `R` are real analytic, `A_p > b_p` and item (c) holds for `j = 0`, then
> `K` is also real analytic* (Theorem 2.4); *if `F` is real analytic and `A_p > b_p`,
> `K` is also real analytic* (Corollaries 2.5, 2.9, 2.11).

The constants are BFM (2.4), read verbatim:

```
a_p = -sup (‖x + p(x,0)‖ - ‖x‖)/‖x‖^N,   b_p = sup ‖p(x,0)‖/‖x‖^N,
A_p = -sup (‖Id + D_x p(x,0)‖ - 1)/‖x‖^{N-1},   B_p = sup (‖Id - D_x p(x,0)‖ - 1)/‖x‖^{N-1},
B_q = -sup (‖Id - D_y q(x,0)‖ - 1)/‖x‖^{M-1},
c_p = a_p if B_q ≤ 0 else b_p,   d_p = a_p if A_p ≤ 0 else b_p.
```

**The hypothesis set (read).** Map case: H1 (`a_p > 0`), H2 (`q(x,0) = 0`; `B_q > 0` if
`M < N`, `B_q > -N a_p` if `M = N`), H3 (distance to the complement `≥ a_V ‖x‖^N`), and
`r > ℓ0`. Existence/flow: H1' (`a_p > 0`; `A_p/d_p > -1` if `M > N`), H2' (`q(x,0)=0`;
`B_q > 0` if `M < N`, `2 + B_q/c_p > max{1 - A_p/d_p, 0}` if `M = N`), H3, Hλ (uniform in
λ), HP (`D_z^j f = O(‖(x,y)‖^{N+1-j})`, `D_z^j g = O(‖(x,y)‖^{M+1-j})`, `j = 0,1`), Hλ' for
the parametric existence, and `r > max{ℓ0, ℓ1}` with

```
ℓ0 = N - 1 + B_p/a_p + max{η - A_p/d_p, 0},   ℓ1 = N - 1 + B_p/a_p + (η - 1),   η = 1 + N - L.
```

**The match with the three-body field (checked).** c3-p2-s3-l1 uses the field in `θ`-time
with `N = M = 4`, `p(x,0) = -a x^N`, `a = y₀/(2ν) > 0`, `n = 1`. Then:
- `a_p = a > 0` (H1'); `A_p = N a = 4a`; `b_p = a`; so `A_p > b_p` ⟺ `N > 1`, which holds;
- `A_p > 0` so `d_p = b_p = a`, `A_p/d_p = 4`, `1 - A_p/d_p = -3` (the value H2' uses);
- `B_q = 0` (the operator norm is 1), so `c_p = a_p = a`; H2' reads `2 + 0 > max{-3, 0} = 0`;
- `B_p = 4a`, so `ℓ0 = ℓ1 = 3 + 4 + 0 = 7`; the field is analytic, so `r = ∞ > 7`.

The program checks the whole set (`the_theta_time_field_meets_the_full_bfm_flow_hypothesis_set`),
not just `A_p > b_p`. So BFM supplies one inclusion `K ⊂ W^s` and the analytic clause; the
open–closed argument of c3-p2-s3-l1 §5 promotes `v*` to real-analytic on the interior.

**Two corrections to the source-library D2 row.**

1. **The hypothesis set has no Diophantine condition and no `A_f > b_f max{1, N-P}`
   clause.** The D2 row lists "normally parabolic torus; linear part roots of unity; ν
   Diophantine; `A_f > b_f max{1, N-P}`". None of these is in BFM (I) for the
   fixed-point / periodic-orbit theorem used here: the linear part is the **identity** (the
   fully resonant case; the companion reference `[BF04]` is "linear part equal to identity");
   no Diophantine condition on ν appears in Thm 2.4/2.8/2.10/Cor 2.11 or BFM (II) Thm
   2.2/2.9 (the inner phase in the periodic-orbit formulation is the time); and the
   Diophantine normally-parabolic-torus theorem is **arXiv:1812.01286**, a different result.
   And a rational frequency could not be Diophantine anyway: for `ν = p/q`, `k = q` gives
   `‖kν‖ = 0` (checked). This resolves the conflict with the source-library leaf in favour
   of this leaf.
2. **BFM (II) is arXiv:1603.02535, not 2401.05742.** 2401.05742 is *Invariant manifolds of
   degenerate tori and double parabolic orbits to infinity*. The companion that gives
   `K^≤, R` is 1603.02535.

## 2. BFM §9 and its published cross-reference — resolved

**§9 is read.** It sets `A_p > d_p = b_p`, works on the complex set `Ω(ρ,γ) × Λ(γ)` with
`Ω(ρ,γ) = {x : Re x ∈ V_ρ, ‖Im x‖ ≤ γ‖Re x‖}`, `Λ(γ) = {λ : Re λ ∈ Λ, ‖Im λ‖ ≤ γ²}`, proves
**Lemma 9.1** (the weak contraction `‖R(x,λ) - x‖ ≤ b‖x‖^N`,
`‖R(x,λ)‖ ≤ ‖x‖(1 - a‖x‖^{N-1})`, and `R(Ω_k) ⊂ Ω_{k+1}`), defines the Banach space

```
Z_k = {h analytic on U(ρ,γ) × Λ(γ),  ‖h‖_k = sup ‖h(x,λ)‖/‖x‖^k < ∞},
```

and states that `S⁰∘F` is contractive on a suitable ball of `Z_{ℓ-N+1}`. Then:

> *"We skip the details which are very similar to the ones in [3]."*

**What [3] is.** The §11 reference list of BFM (I) gives `[BFdlLM07]` = Baldomá, Fontich,
**de la Llave**, Martín, *The parameterization method for one-dimensional invariant manifolds
of higher dimensional parabolic fixed points*, DCDS **17**(4):835–865 (2007). Its Theorem 2.1
is exactly the **one-dimensional** case (`F : R^{1+n} → R^{1+n}`, a single stable direction),
and its contraction operator is `N = S⁰∘F` (their (4.53)) — the same operator.

**Why this is not a gap.** The θ-time three-body field has one stable direction `x`, i.e.
`n = 1`. So the cross-referenced proof is in **exactly the setting that matches the field**;
it is a published, peer-reviewed, complete proof, not an open piece. What remains a `sorry`
(`bfm_section_9_contraction_is_a_published_cross_reference_not_a_gap`) is only that the
contraction is not re-derived in chemlean here. The program checks the degree bookkeeping
(`the_section_9_plan_matches_the_bfdl_lm2007_setting`): the condition
`ℓ - N + 1 - B a^{-1} > 0` reads `ℓ - 7 > 0` with `B_p/a_p = 4`, `ℓ0 = 7`.

## 3. BFM (II) — the approximate solution `K^≤`

**Statement (read).** BFM (II) Theorem 2.2: under H1, H2, H3 and `F ∈ C^r`, for any
`N ≤ ℓ ≤ r` there are `K, R` with `F∘K - K∘R ∈ H_{>ℓ}`, sums of homogeneous functions; and
"(1) if either `A_p > d_p` or `M < N`, `K, R` are analytic in a complex neighbourhood of
`V`". Theorem 2.9 is the flow version. This is the `K^≤` on which BFM (I)'s analytic clause
rests. Statements read; proofs not — the named `sorry`
`bfm_part_ii_supplies_the_approximate_solution_and_its_analyticity`.

## 4. Herman ICM 1998 §7.3 — read

**Exact statement (read verbatim).** After fixing the centre of mass at 0 and
reparametrising the flow by `φ_e(H - e) = H_e` so collisions take infinite time (§7.2):

> **§7.3 Question.** *Is for every e the non wandering set of the Hamiltonian flow of `H_e`
> on `H_e^{-1}(0)` nowhere dense in `H_e^{-1}(0)`?* In particular, this would imply that the
> bounded orbits are nowhere dense and no topological stability occurs.

Herman notes: *"It follows from the identity of Jacobi-Lagrange that, when `e ≥ 0`, every
point such that its orbit is defined for all times, is wandering. The only thing known is
that, even when `e < 0`, wandering sets do exist (Birkhoff and Chazy …)."* He also records
Arnold's announced positive Lebesgue measure of bounded orbits for an open set of masses,
and asks a separate **planetary** question (wandering domains near fixed circular orbits for
small `ε`).

**The distinction c4-t3 needs (checked).** The question is about the **energy surface**
`H_e^{-1}(0)`. c4-t3's S1/S3 use "reduced Herman" on the level of **all integrals** `M_full`
(energy *and* angular momentum fixed). Planar, centre of mass removed: `dim = 8`,
`dim H^{-1}(e) = 7`, `dim M_full = 6`, so `M_full` has **codimension 1** in the energy level
and every open subset of `M_full` is null there. So the two questions are not equivalent,
and the c4 obstruction is tied to the variant. The program checks the codimension count.

## 5. Pila-Wilkie — a count

**Statement (read).** For `X ⊂ R^n` definable in an o-minimal expansion of `(R, <, +, ·)`
and every `ε > 0`, there is `c(X, ε)` with `#X^{trans}(Q, H) ≤ c(X, ε) H^ε` for all `H ≥ 1`,
where `X^{trans} = X \ X^{alg}`.

**Use and limit (checked).** c3-p2-s3-l4 reduces to an upper bound of this form. Such a
bound is `≥ 1` for every `H ≥ 1` once `c ≥ 1`; it excludes no rational point and never
implies `#X = 0`. The program checks the count is monotone (`C H^e ≥ 1`). **Consequence for
this leaf:** PW is used only as a *statement* (a count), and that count never reaches
`#X = 0`, so **PW's proof is not load-bearing** for any in-repo conclusion. The dependency is
the statement; the `sorry` is recorded honestly (`pila_wilkie_proof_not_read`). **Read note:**
c3-p2-s3-l4 quotes PW **through** BJST, arXiv:2301.09883.

## 6. Julliard-Tosel — generalised Bruns

**Exact statement (abstract read, verbatim).** "**Generalized Bruns' Theorem.** In the
Newtonian `(n+1)`-body problem in `R^p` with `n ≥ 2` and `1 ≤ p ≤ n+1`, every first integral
which is algebraic with respect to positions, linear momenta and time, is an algebraic
function of the classical first integrals: the energy, the `p(p-1)/2` components of angular
momentum and the `2p` integrals that come from the uniform linear motion of the center of
mass."

**Use.** c4-t3-s2-l1 uses it once, as a named hypothesis: "`F` algebraic and an integral
implies `F` algebraic over `C(H, P, L, K)`", hence no extra rational first integral on the
generic fibre. The proof is not read; nothing here rests on its wording beyond the abstract
(`julliard_tosel_proof_not_read`).

## 7. Moeckel — no partially rigid motion; the unequal case is open

**Statements (abstracts read).** *Definition:* a solution is **partially rigid** if at least
one, but not all, mutual distances are constant. *Conjecture:* only relative equilibria.
*Proved:* arXiv:2407.17812 (2024) — the three- and four-body problems in `R^d` are
**unhinged**; arXiv:2506.13570 (2025) — **"For the planar three-body problem with equal
masses, we show that partially rigid motions are impossible"** (one constant mutual distance
forces a relative equilibrium). *Open:* **unequal masses and `d > 2`**. The conjecture is
false if a mass is zero (the circular restricted problem). The program records the split.

**Use.** c5-s2tail-C3\* contains Moeckel's conjecture for unequal masses; that case is the
genuine open residual (`moeckel_unequal_masses_and_dimension_greater_than_two_open`).
**Correction carried:** the equal-mass planar case is proved (2025); only unequal masses and
`d > 2` remain open.

## 8. Meyer — two different things

The task's "Meyer (density of rationals)" conflates two objects; this leaf separates them.

1. **K. R. Meyer, LNM 1719 (1999).** Its table of contents (read this round; twelve
   chapters: Introduction; Equations of celestial mechanics; Hamiltonian systems; Central
   configurations; Symmetries, integrals, and reduction; Theory of periodic solutions;
   Satellite orbits; The restricted problem; Lunar orbits; Comet orbits; Hill's lunar
   equations; The elliptic problem) has **no** chapter on rational points or on density of
   rational points. The program checks this list. So c5-C5's "up to Meyer's theorem
   (textbook, from memory)" is a **misattribution**: density of `Q^n` on a smooth level
   `M_{E,L}` is the **elementary** argument (`Q` dense in `R` plus the implicit function
   theorem on the rational defining equations).
2. **Meyer's theorem (number theory).** A nondegenerate indefinite quadratic form over `Q`
   in `n ≥ 5` variables is isotropic (the `n ≥ 5` case of Hasse–Minkowski). This is the
   input c5-C5 needs to land a rational point. The program checks that the five-variable c5
   shape is nondegenerate indefinite (signature `(4,1)`); the existence of the rational zero
   is Meyer's theorem, a named `sorry`. **Partial discharge:** the program's illustrative
   instance `F = v₁² + v₂² + v₃² + v₄² - v₁ z + (1/8) z²` has the **explicit rational zero**
   `(v₁,v₂,v₃,v₄,z) = (1,1,0,0,4)` (since `F = (v₁-z/2)² + v₂²+v₃²+v₄² - z²/8`), so for
   that instance no indefinite-form theorem is needed. The general c5 form still needs it.
   (Pugh–Robinson density of periodic orbits is `C¹`-generic, not rational-point density, and
   does not apply.)

## 9. Chazy 1922 — the seven classes

**Exact statement (read verbatim, via Gorodetski–Kaloshin, arXiv:2610.25750, Theorem 1).**
"Every solution of the three-body problem that is defined for all sufficiently large
positive times belongs to one of the following seven classes:" `H⁺` (hyperbolic), `HP_k⁺`
(hyperbolic-parabolic), `HE_k⁺` (hyperbolic-elliptic), `PE_k⁺` (parabolic-elliptic), `P⁺`
(parabolic), `B⁺` (bounded), `OS⁺` (oscillatory). "Notice that for positive energy only
`H^±, HP^±, HE^±` are possible and for negative energy only `HE^±, PE^±, B^±, OS^±` are
possible." The program checks the split: 3 classes for `E > 0` (`H, HP, HE`), 4 for `E < 0`
(`HE, PE, B, OS`), `P` at `E = 0`, and the union is all seven (`HE` lies in both energy
lists). The 1922 original is not read (`chazy_1922_original_not_read`).

**Use.** `t3-necessary-semidecidability` and `r2-g9-t3-chazy-partition` turn this into
`X = B ⊔ P ⊔ O`. r1-parabolic-asymptotics names Chazy, Alekseev and Marchal-Saari and rests
on none of them.

## 10. What the program checks, and what stays open

**Checked exactly (rational/integer arithmetic, finite logic; 14 theorems):** the BFM
analytic clause `A_p > b_p` for the θ-time field; **the full BFM flow hypothesis set
H1'/H2'/Hλ'/HP with `ℓ0 = ℓ1 = 7`**; the §9 plan and its `n = 1` published cross-reference;
the parabolic point's linear part is the identity; a rational frequency is not Diophantine;
the BFM order table's degree bookkeeping; the Herman-variant codimension count; the PW count
excludes nothing; Moeckel's proved/open split; Meyer's LNM 1719 has no rational-points
chapter; the five-variable c5 form is nondegenerate indefinite; **the illustrative c5 form
has an explicit rational isotropic vector**; the Chazy `3+4` energy-sign split.

**Named `sorry` (7):** `bfm_section_9_contraction_is_a_published_cross_reference_not_a_gap`;
`bfm_part_ii_supplies_the_approximate_solution_and_its_analyticity`;
`pila_wilkie_proof_not_read`; `julliard_tosel_proof_not_read`;
`meyers_theorem_on_indefinite_forms_in_five_variables`; `chazy_1922_original_not_read`;
`moeckel_unequal_masses_and_dimension_greater_than_two_open`.

**No node is closed. `D` is still open.** The one genuinely open input is Moeckel's
unequal-mass (and `d > 2`) case; the others are published theorems whose statements are read
and whose proofs are not reproduced here.

## 11. Joins made by reading (no program checks them)

| Join | Statement | Source |
| --- | --- | --- |
| J-BFM-hyp | the θ-time field meets H1', H2', H3, Hλ', HP and `A_p > b_p`; no Diophantine input | BFM (I) §2.1–2.2 |
| J-BFM-S9 | the §9 contraction of `S⁰∘F` on `Z_{ℓ-N+1}`; cross-referenced to BFdlLM07, whose Theorem 2.1 is the `n = 1` case matching the field | BFM (I) §9; BFdlLM07 DCDS 2007 |
| J-BFM-II | `K^≤, R` are the analytic approximate solutions | BFM (II) Thm 2.2/2.9 |
| J-Herman | the energy-surface non-wandering question | Herman ICM 1998 §7.3 |
| J-PW | the counting statement, quoted via BJST | Pila-Wilkie 2006; BJST arXiv:2301.09883 |
| J-JT | every algebraic first integral is algebraic in the classical ones | Julliard-Tosel 2000 |
| J-Meyer-1 | LNM 1719 has no rational-points chapter | Meyer 1999 (TOC) |
| J-Meyer-2 | an indefinite form in `≥ 5` variables over `Q` is isotropic | Meyer's theorem |
| J-Moeckel | no partially rigid motion; unequal masses open | Moeckel 2024/2025 |
| J-Chazy | the seven final-motion classes | Chazy 1922 via Gorodetski-Kaloshin 2026 |
| J-BFM-torus | the Diophantine parabolic-torus theorem is a different paper | arXiv:1812.01286 |

## 12. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-source-analyticity.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-source-analyticity.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-source-analyticity.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-source-analyticity.chem.py
```

Exact result. The first prints the four `@main` lines and
`not finished (21 theorems; resting 8 on sorry, 3 on assumptions)`, exit 0. The second lists
exactly seven named `sorry`s (section 10), each "waiting for it: theorem
`b4_x_integration_source_analyticity`". `ruff check` reports "All checks passed!";
`ruff format --check` reports the file unchanged. No float appears in any claim. `pytest` and
`--sorries` on `general_theorem.chem.py` belong to the final judge.

## 13. Corrections carried into the notes

- **BFM (II) is arXiv:1603.02535**, not 2401.05742 (source-library D2 row).
- **The BFM hypothesis set has no Diophantine condition and no `A_f > b_f max{1, N-P}`
  clause**; the Diophantine parabolic-torus theorem is arXiv:1812.01286 (source-library D2
  row). This resolves the source-library/source-analyticity conflict in favour of this leaf.
- **BFM §9's cross-reference is [BFdlLM07]** = DCDS 17(4):835–865 (2007), whose Theorem 2.1
  is the `n = 1` case matching the θ-time field; the analyticity is a citation to a published
  proof, not a gap.
- **c5-C5's "Meyer's theorem (textbook)" for density is a misattribution** to LNM 1719; the
  density is elementary, and the genuine "Meyer's theorem" is the indefinite-form one (§8).
- **Moeckel equal-mass planar is proved (2025)**; only unequal masses and `d > 2` are open.
- **c3-p2-s3-l4 quotes PW through BJST**; the PW statement is read here, the proof is not.

## 14. What is not done

- The contractions in BFM §9 / BFdlLM07, and the proofs of BFM (II), Pila-Wilkie,
  Julliard-Tosel and Meyer's theorem, are not reproduced in chemlean.
- The Chazy 1922 original is not read (only the Gorodetski–Kaloshin restatement).
- Moeckel's unequal-mass (and `d > 2`) case is open.
- No chemlean change; no old leaf edited; this file and its program are the only writes.
