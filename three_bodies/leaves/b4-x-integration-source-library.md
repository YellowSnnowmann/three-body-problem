# b4-x-integration-source-library: the source-and-hand-proof replay

Group `x-integration` of the non-H fleet. A source-and-hand-proof audit of the remaining
load-bearing citations, as a **theorem-by-theorem dependency replay**, not a bibliography.
Covers inventory residuals **x-integration-r89** (H16 / note 16), **x-integration-r91**
(BFM / Herman / Pila-Wilkie), **x-integration-r92** (notes 23-26 and 39). Residuals r88
(GMPS source) and r90 (note 179 / Fejoz) belong to the `m1-margin` and `s2-tail` groups;
their interface is recorded here only where this DAG needs it. Program:
[b4-x-integration-source-library.chem.py](b4-x-integration-source-library.chem.py)
(`--sorries` lists 6; 6 theorems checked on exact arithmetic).

**Status: reduced. `strict_closed = false`.** Each load-bearing citation is classified:
**FORMALISED** (the needed consequence is an exact theorem in the program), **DELETED** (the
dependency is removed and a separately named open step is retained), or **RETAINED-OPEN**
(a source reading that stays a named `sorry`). No theorem is weakened, no bound widened, no
case dropped, and no refutation is treated as closure. Nothing here decides any rational
start. No H theorem is assumed.

## 0. Sources, and whether I read them

| Source | Read status |
| --- | --- |
| note 16 (`16-b-radial-graph.md`) = **H16** | **read in full.** A hand proof; its header says it needs review. |
| notes 23, 24, 25, 26, 39 (`*-b-*.md`) | **read in full** (this audit). Hand proofs. |
| BFM = Baldomá, Fontich, Martín, "Invariant manifolds of parabolic fixed points (I)", arXiv:1603.02533; and arXiv:2401.05742 | **text read** (abstract, intro, §2 including **Corollary 2.11**, §2.2). **Proofs of §§6-8 not read.** |
| Herman, "Some open problems in dynamical systems", ICM 1998, Documenta Math. extra vol., 797-808 | **text read** (§7.3, the n-body question; §2 from the EMS extract). Proofs: none exist; it is a problems list. |
| Pila-Wilkie, "The rational points of a definable set", Duke 2006 | **statement read** (Theorem; several expositions). Proof not read. |
| Julliard-Tosel, "Brun's theorem: the proof and some generalizations", CMDA 2000; thesis 1999 | **abstract read.** Proof not read. |
| Moeckel, "Partially rigid motions in the planar three-body problem", arXiv:2506.13570 (2025); and n-body, arXiv:2407.17812 (2024) | **abstract + intro read.** |
| Chazy, Ann. ENS 1922 (39, 29-130); J. Math. Pures Appl. 1929 | **text read** (intro and the seven-class statement, via the paper and Gorodetski-Kaloshin's restatement). |
| McGehee, Invent. Math. 27 (1974) 191-227; JDE 14 (1973) 279-307 | **abstract read.** |
| Meyer, "Periodic Solutions of the N-Body Problem", Springer LNM 1719 | **text read** (front matter, ch. 6). |
| Robinson, Fenichel, Hirsch-Pugh-Shub (stable manifold); Alekseev; Marchal-Saari 1976 | **quoted only, not read.** |

Nothing rests on a source I only quoted. Where a needed consequence is not formalised here, it
stays a named `sorry`. No float run is used.

## 1. The dependency DAG, theorem by theorem

Each row is one load-bearing citation: the theorem it feeds, the exact hypotheses the user
takes, the consequence needed, and the disposition.

| # | Citation | Feeds (theorem) | Hypotheses taken | Consequence needed | Disposition |
| --- | --- | --- | --- | --- | --- |
| D1 | note 16 = H16 | `p2` Theorems A,B,C1, Prop D; `c3-p2-s1-l1/l3`, `-s2-l3`, `-s3-l1`; `b4-a-admission-global-p2-separation` | compact family of Kepler states (energy $<0$ bounded away from 0, spin bounded away from 0), unit $e$, bounded $b\perp e$; existence, continuity, Lipschitz of $v^*$; bounds (a)-(f) | a unique critical speed $v^*(d;S)$, the radial graph $\Delta=v-v^*$, its Lipschitz modulus in $d$ | **RETAINED-OPEN** (second-agent review); joins J-N15, J-comp, J-clock listed §2 |
| D2 | BFM Cor 2.11 | `c3-p2-s3-l1` (definability AN) | normally parabolic torus; linear part roots of unity; $\nu$ Diophantine; $A_f>b_f\max\{1,N-P\}$ | a real-analytic parametrisation $K$ of the local stable set, $\ C^1$ at $x=0$ | **FORMALISED** as a hypothesis J-BFM; §3 |
| D3 | Herman ICM 1998 §7.3 | `c4-t3` S1, S3 | energy surface $H^{-1}(e)$, flow reparametrised so collisions take infinite time | "non-wandering set of $H_E$ on $H^{-1}_E(0)$ is nowhere dense" — the **energy-level** question | **RETAINED-OPEN**; §4 distinguishes it from reduced Herman |
| D4 | Pila-Wilkie 2006 | `c3-p2-s3-l4` | $X$ definable in an o-minimal expansion of $(\mathbb R,<,+,\cdot)$ | $\#X^{\mathrm{trans}}(Q,H)\le c(X,\varepsilon)H^\varepsilon$ — a **count** | **FORMALISED** (`a_counting_upper_bound_never_forces_zero`); §5 |
| D5 | Julliard-Tosel / Bruns | `c4-t3-s2-l1`, `-s2-l4` | Newtonian $n$-body, $1\le d\le N$ | every first integral algebraic in positions, momenta, time is algebraic in the classical ones | **FORMALISED** as a named hypothesis (no rational first integral on the generic fibre); §6 |
| D6 | Moeckel no-partially-rigid | `c5-s2tail-C3` (C3*) | one mutual distance constant $\Rightarrow$ relative equilibrium | no partially rigid motion, **for unequal masses** | **RETAINED-OPEN** (unequal case); equal-mass planar now proved; §7 |
| D7 | Meyer (LNM 1719) | `c5-s2tail-C5` ("rational points dense in the planar level, up to Meyer's theorem") | — | density of $Q^n$ in the level | **DELETED** (misattribution): density is elementary; §8 |
| D8 | Chazy 1922/1929 | `t3-necessary-semidecidability`; `r2-g9-t3-chazy-partition` | complete orbits, $t\to+\infty$ | the seven final-motion classes $HP,HE,PE,P,B,OS$ (+$H$); $E=0\Rightarrow HP,PE,P$ | **FORMALISED** (the partition is a `.chem.py` theorem); §9 |
| D9 | McGehee 1973/1974; BFM | `p2` (stable manifold of $N$), `b4-x-integration-zero-energy` (U1) | degenerate/parabolic fixed point, or triple-collision manifold | the parabolic orbit set is an analytic immersed submanifold; local stable/unstable manifolds | **RETAINED-OPEN** as a name; §10 |
| D10 | notes 23-26 (via 27) | `t3-rational-halting-reduction`, `r2-g9-t3-hardness-or-collapse` | a rational launch curve with the exterior estimates; steering | a halting reduction | **DELETED** for rationals; program-input only; §11 |
| D11 | note 39 + `r2-g8-o-n39-explicit-const` | `b4-o-oscillatory-cycle-n39`, O validator LAMBOX | admitted section state; inner state in the Kepler set | explicit $C,S_0,D$ in note-39 estimate 1 | **FORMALISED** the arithmetic (2^171 $\to$ 2^26); **RETAINED-OPEN** item S2; §12 |

## 2. H16 / note 16 reviewed (r89)

**The object.** Note 16 fixes masses, Jacobi coordinates $y=(q,u)$, $Y=Se$, $V=ve+b/S$, varies
$v\in[0,3/\sqrt S]$, and claims a **unique** critical speed $v^*(d;S)$: below it the outer body
turns and re-enters, above it escapes with speed to spare, and at it $R\to\infty$ with $R'\to0$.
It is a hand proof; its scalar steps are checked in `b_{cone,low_spin,parabolic_clock,radial_graph,
shot_bounds}.chem.py`; the dynamical steps are by reading.

**The load-bearing joins inside note 16** (I list what no program checks):

| Join | Where | Content |
| --- | --- | --- |
| J-N15 | §2 ¶1, §6 ¶1 | the note-15 import: a common positive lower bound $W$ on $-E$, the pair-size bound $r\le a$, the spin floor. **Note 15 is a separate hand proof.** |
| J-cmp | §3 | on the compact inner set, $B\ge1$ bounds $\lvert\omega'\rvert,\lvert\partial_\theta\Phi\rvert,\lVert D\Phi\rVert$ and its Lipschitz constant. "These bounds exist." A hand compactness/regularity argument. |
| J-clock | §4 ¶3 | the growth clock $w_0t\le z\le2(S^{3/2}+3t)^{2/3}$, giving inequality (1). Hand. |
| J-exist | §2 ¶3 | connectedness of the two open outcome sets forces a unique unresolved speed. Hand (IVT on a hand-continuous set). |
| J-lip | §9 | Lipschitz bound $\lvert\Delta v^*\rvert\le Nd_0+10p_0$. Hand; the whole of `c3-p2-s3-l1` §6 and `p2` (f) rest on it. |
| J-dir-eq | §2 ¶2 | "each outer-to-end vector differs from $Re$ by at most $R/512$" (the direction estimate). Hand, with the $S\ge10^{16}$ example in §7 following the same route. |

**Verdict on H16.** The *statement* is self-consistent: §1's uniqueness, § parametrises the
graph, §9 the Lipschitz bound; the scalar identities ($288$, the $\beta$ integrals, the
$b_{shot\_bounds}$ inequalities) are program-checked. The *proof* is not verified here: J-N15,
J-cmp, J-clock, J-exist, J-lip are hand. I did **not** find a gap in note 16, but I confirm the
observation of `p2` §1: H16 (a) as stated in the header is a statement on the exterior
$R\ge S$, while §2 derives it that way; the reading "on an unresolved ascent" used by `p2`
Theorem A is a genuine part of H16 (a), not shown separately. **Every P2 use** is: `p2`
Theorems A, B, C1 and Prop D; `c3-p2-s1-l1` (NF/CHART), `-s1-l3` (EXPANSION), `-s2-l3`
(H16 for the pushed field, "same constants, only $S_0$ larger"), `-s3-l1` (the field is the
BFM shape, §3), and `b4-a-admission-global-p2-separation`. All consume (a)-(f) as a package.
This stays **RETAINED-OPEN** (an independent second-agent soundness check), matching the
`LEAF_B` P2 row and `CONTINUE.md`, which say H16 needs review.

## 3. BFM Corollary 2.11 (r91)

**Exact statement I read** (Baldomá-Fontich-Martín, arXiv:1603.02533 §2.2, arXiv:2401.05742):
for a family $G_\lambda$ of the form $G_\lambda(x,y,\theta)=(A x+f^{\ge N},\ B y+g^{\ge M},\
\theta+\omega+h^{\ge P})$ with $\mathrm{Spec}\,A,\mathrm{Spec}\,B\subset\{z^m=1\}$, an invariant
normally **parabolic** torus, $\nu$ Diophantine, and the spectral gap condition
$A_f>b_f\max\{1,N-P\}$ (and $B_q>-Na_p$ when $M=N$), the stable set is parametrised by a map $K$
that is real-analytic jointly in $(x',t,\lambda)$ **iff $A_p>b_p$** (their Corollary 2.11 with
§9).

**Use in `c3-p2-s3-l1`.** The three-body field in $\theta$-time has shape $N=M=4$ with
$a_p=a>0$, so $A_p=4a>b_p=a$: the analytic clause holds. The direction-angle drift (degree 4)
is killed by the analytic shear $\psi=\phi+2hx/y$. So BFM supplies one inclusion
($K\subset W^s$), and the open-closed argument promotes $v^*=v^K$ to real-analytic on the
interior of the family. **Hypotheses exactly matched, one proof (their §§6-8) unread.**

**Disposition: FORMALISED** as the named hypothesis `bfm_corollary_2_11...` in the `s3-l1`
program, with the completeness of the $\theta$-time order table (their J2) and the transport
domain (J3) named. I confirm the `s3-l1` reading: the analytic clause is *if $A_p>b_p$*, and
$a_p>0$ gives it; the "not analytic at $x=0$" caveat is theirs (only $C^1$ at the parabolic
point), and `$x=S^{-1/2}>0$` avoids it. Nothing else is needed from BFM.

## 4. Herman ICM 1998: reduced Herman is not Herman's question (r91)

**Exact statement** (§7.3 of the ICM survey, read in the Documenta Math. text): after fixing the
centre of mass and reparametrising the flow so collisions take infinite time, **is the
non-wandering set of $H_E$ on $H_E^{-1}(0)$ nowhere dense?** This implies bounded orbits are
nowhere dense. Known: every complete orbit at $E\ge0$ is wandering (Jacobi-Lagrange); wandering
sets exist at $E<0$ (Birkhoff, Chazy); Arnold announced positive Lebesgue measure of bounded
orbits for an open set of masses. Herman also asks the planetary question (wandering domains
near circular orbits) — a different, restricted-regime question.

**The distinction the task demands.** `c4-t3` S1/S3 use "**reduced Herman**": *an open subset of
the level of all integrals $M_{\mathrm{full}}$ consists of non-wandering points refutes
$\mathrm{Herman}(M_{\mathrm{full}})$*. The quoted question is about the **energy surface**. These
differ: $M_{\mathrm{full}}$ fixes $E$ **and** the angular momentum, so it has positive
codimension in $H^{-1}(e)$ (planar: $\dim=8$, $\dim H^{-1}(e)=7$, $\dim M_{\mathrm{full}}\le6$),
and an open subset of $M_{\mathrm{full}}$ is a **null set** of $H^{-1}(e)$. Hence an open set of
non-wandering points of $M_{\mathrm{full}}$ need not be an open set of the energy level, and
"reduced Herman fails" does not give "Herman's question fails" (nor conversely). `c4-t3` §4.3
item 2 states this; I re-derive it as a codimension count.

**Disposition.** The codimension count is **FORMALISED**
(`an_open_set_in_a_proper_submanifold_is_null_in_the_energy_level`). The non-implication is
**RETAINED-OPEN** (`reduced_herman_does_not_give_hermans_question`): the S1 obstruction is tied to
the variant on $M_{\mathrm{full}}$, not to the named problem. **Correction carried:** the `c4-t3`
T3 row and the `LEAF_B.md` T3 row should say "reduced Herman on the level of all integrals",
never "Herman's question".

## 5. Pila-Wilkie, retained only as a count (r91)

**Exact statement** (Pila-Wilkie 2006, "The rational points of a definable set"): for $X\subset
\mathbb R^n$ definable in an o-minimal expansion of $(\mathbb R,<,+,\cdot)$, and every
$\varepsilon>0$, there is $c(X,\varepsilon)$ with $\#X^{\mathrm{trans}}(Q,H)\le c(X,\varepsilon)
H^\varepsilon$ for all $H\ge1$, where $X^{\mathrm{trans}}=X\setminus X^{\mathrm{alg}}$.

**Use and limit.** `c3-p2-s3-l4` reduces to: *at most $c(\varepsilon,C)h^\varepsilon$
$G$-orbits of rational starts per box*, given L1-AN, H-ARC and PW. This is an **upper bound**
$\ge1$ for every $H\ge1$ once $c\ge1$; it excludes no rational point and never implies
$\#X=0$. Hence S3 (definability plus counting) cannot reach c3-p2 existence, exactly as
`CORE-c3-p2` §4.2 concludes.

**Disposition: FORMALISED** (`a_counting_upper_bound_never_forces_zero`) that a counting bound
$\ge1$ is consistent with a non-empty rational set; the non-existence statement is
**RETAINED-OPEN** (`the_transcendental_count_is_not_emptiness`). PW is used **only as a count**.

## 6. Julliard-Tosel / Bruns (r91)

**Exact statement** (Julliard-Tosel, CMDA 2000; thesis 1999, generalising Bruns 1887): in the
Newtonian $(n+1)$-body problem in $\mathbb R^p$, $1\le p\le n+1$, every first integral
algebraic in positions, linear momenta and time is an algebraic function of the classical
integrals (energy, angular momentum, centre-of-mass integrals). The associated non-integrability
(meromorphic) results are Morales-Ruiz–Simón 2009, Theorem 3.1.

**Use.** `c4-t3-s2-l1` ("no rational first integral on the generic fibre", on Julliard-Tosel) and
`-s2-l4` compile the Q-equations; `CORE-c4-t3` §5 lists it as a literature join. The needed
consequence is "no additional algebraic (hence rational) first integral on the generic fibre".

**Disposition: FORMALISED** as a named hypothesis in the `c4-t3` programs (it is a
literature-quoted input, correctly *not* reduced to anything in-repo). I read the abstract, not
the proof; nothing here rests on its wording.

## 7. Moeckel, no partially-rigid motion (r91)

**Exact statement** (arXiv:2407.17812, 2024, and arXiv:2506.13570, 2025). *Definition:* a
solution is **partially rigid** if at least one, but not all, mutual distances are constant.
*Conjecture:* there are no partially rigid solutions; only relative equilibria. *Proved:* the
$n=3,4$ problems are **unhinged** (two constant distances force the third; the 2024 paper); and
the planar **equal-mass** three-body problem has no partially rigid solutions (Theorem 1, 2025).
*Open:* unequal masses and $d>2$ — "even the reduction to two unknowns was not feasible". The
conjecture is false if a mass is zero (the circular restricted problem).

**Use.** `c5-s2tail-C3` says C3* "contains Moeckel's no-partially-rigid-motion conjecture for
unequal masses", quoted only there. **Correction carried:** the equal-mass planar case is now
*proved* (2025), so C3*'s unequal-mass need is the genuinely open residual, and even the
two-unknown reduction is unfeasible there.

**Disposition: RETAINED-OPEN** (`moeckel_partially_rigid_for_unequal_masses_is_open`). C3* keeps
this as a named open step, not a proved input.

## 8. Meyer — a corrected attribution (r91)

`c5-s2tail-C5` writes "rational points are dense in the planar level, up to Meyer's theorem
(textbook, from memory)". I read Meyer's *Periodic Solutions of the N-Body Problem* (LNM 1719)
front matter and ch. 6: it contains Hamiltonian/symplectic theory and the cylinder theorem for
periodic orbits, **not** a density-of-rational-points theorem. Density of $Q^n$ in a smooth level
$M_{E,L}\subset\mathbb R^8$ follows from density of $Q$ in $\mathbb R$ plus the implicit function
theorem on the rational defining equations; it needs no source.

**Disposition: DELETED** (misattribution). C5 should cite the elementary density argument, not
Meyer. (The related Pugh-Robinson density of periodic orbits is $C^1$-generic, not rational-point
density; it does not apply.) This is a stale-citation fix, recorded for the notes.

## 9. Chazy 1922 (r91)

**Exact statement** (Chazy, Ann. ENS 1922; JMPA 1929; restated by Gorodetski-Kaloshin 2026): every
solution defined for all large positive times is one of seven classes: $\mathcal H$ (hyperbolic),
$\mathcal{HP}_k$ (hyperbolic-parabolic), $\mathcal{HE}_k$ (hyperbolic-elliptic),
$\mathcal{PE}_k$ (parabolic-elliptic), $\mathcal P$ (parabolic), $B$ (bounded), $OS$
(oscillatory). For $E>0$ only $\mathcal H,\mathcal{HP},\mathcal{HE}$; for $E<0$ only
$\mathcal{HE},\mathcal{PE},B,OS$. Oscillatory existence: Sitnikov 1960.

**Use.** `t3-necessary-semidecidability` and `r2-g9-t3-chazy-partition` turn this into
$X=B\sqcup P\sqcup O$; `CORE-c4-t3` §1 records it as "proved up to two textbook sorries".

**Disposition: FORMALISED** — the partition is a `.chem.py` theorem in the t3 leaves (its two
textbook `sorry`s are the ODE-limsup facts). The exact class list matches `CORE-c4-t3` §1.

## 10. McGehee / Robinson / Baldomá-Fontich-Martín — the parabolic manifold (r91)

**Exact statements.** McGehee (Invent. Math. 27, 1974): the collinear triple-collision set is
studied by a blow-up with an invariant triple-collision manifold $C$, on which the flow is
gradient-like with two fixed points $c,d$; the triple-collision orbits form the stable manifold of
$c$, a real-analytic imbedded 2-submanifold of the 3-dimensional energy surface (Siegel's
corollary). McGehee (JDE 14, 1973): a stable-manifold theorem for degenerate fixed points gives
that the parabolic orbits form an analytically immersed submanifold, in the restricted, Sitnikov
and collinear cases. BFM (see §3) gives the parabolic-manifold regularity with parameters.

**Use.** `p2` (Theorem B, the stable manifold of $N$, a phase-circle family) and
`b4-x-integration-zero-energy` §6a (collinear U1, the hyperbolic saddle $e^*$, no Fenichel). The
needed consequence is "the parabolic/triple-collision orbit set is an analytic immersed
submanifold" and "the stable set has empty interior".

**Disposition: RETAINED-OPEN** as a name. `p2` Theorem B is proved directly (H16 + r1), so it
does **not** rest on McGehee; the planar/spatial U1 (`b4-x-integration-zero-energy` §6b) *does*,
and names the normally-hyperbolic stable manifold theorem (Fenichel; Hirsch-Pugh-Shub) as a
`sorry`. I read abstracts, not proofs.

## 11. Notes 23-26 (and 27): does any give a halting reduction? (r92)

This is a question the task asks to settle. The answer, read from the notes:

* Note 23 controls the binary phase over a distant flight ($\varepsilon$-scaled, $C^1$).
* Note 24 builds a Cantor set of bounded parameters and, on the **same** launch curve, rational
  parameters giving $k$ complete flights then escape (its §8).
* **Note 25 §3** turns this into a reduction: with a machine code $M$, run a search for the first
  halt; map $M\mapsto t_M$ with $t_M=t_0^*$ if $M$ never halts and $t_M=t_n$ if $M$ first halts
  at step $n$. "A terminating decision procedure for these approximation programs would decide
  nonhalting." So **notes 23-26 give a halting reduction for program (computable-real) inputs**.
* **They give no reduction for exact rational starts.** A rational is a finite object fixing
  finitely many leading symbols; the running bit (halt vs never-halt) is never present in the
  finite data. Note 27 (the return-code tower, resting on 23-26) is unverified (hypothesis N27),
  and even it is oracle-style: the infinite code lives in the digits of the start.

**Disposition: DELETED for rationals, retained as program-input.** The reduction to nonhalting is
real but does not reach $Q^n$; the missing statement is **UM** (a universal machine inside the
flow, driven by finite rational data, kept in $X$) — `t3-rational-halting-reduction` `(TAIL)` and
`r2-g9-t3-hardness-or-collapse` §2. **FORMALISED:** a finite prefix cannot commit the running bit
(`two_codes_agreeing_on_a_finite_prefix_can_differ_later`). **RETAINED-OPEN:**
`notes_23_26_give_no_rational_halting_reduction`.

## 12. Note 39 and the `2^171` Lam estimate (r92)

**Exact statement.** Note 39 gives, in the volume/flux argument, that on the section the map
$(E,x,w,\theta)\mapsto(E,\beta,Z,\theta)$ extends $C^1$ to $\beta=0$ and differs from
$(E,1-x^2/2,w,\theta)$ by $O(S^{-1/2})$ in $C^1$; and $\beta^{5/2}\partial_\beta\alpha_\sigma\to
-\sigma c(E)$, $\partial_\theta\alpha_\sigma\to l_\sigma>0$ with $l_\sigma$ of integral one over a
phase circle.

**The `2^171` chain.** `r2-g8-o-n39-explicit-const` bounds region II ($M/16\le r\le M$) by
freezing $a=(41/20)(M/r)^3\le8396.8$ and $\omega s=110.4$, giving $e^{110.4}\le2^{161}$ and
$K_\xi=K_\zeta=2^{171}$. The figure shows **computability, not use** (`ROUND2.md` g8-o row), and
the O validator **cannot be run** with it (`r2-g8-o-lam-boxes` §Sources: "astronomically large…
cannot be run on a real box").

**The replacement (done in `b4-o-oscillatory-cycle-n39` §3, re-derived here).** Keep the
coefficient variable: in scaled time $s=\tau/M^{3/2}$, $a(s)=(41/20)(M/r(s))^3$, and with
$p^2\ge2(1-\gamma)(1/r-1/M)$, $\gamma\le1/25$,
$$
\int\sqrt a\,ds\le\sqrt{41/20}\cdot\frac{5}{4\sqrt3}\int_{1/16}^1\sigma^{-1}(1-\sigma)^{-1/2}d\sigma
=\frac{5}{4\sqrt3}\cdot2\ln(4+\sqrt{15}),\quad
\frac{36}{25}\cdot\frac{73}{100}\cdot\frac{21}{5}=\frac{13797}{3125}<4.42,
$$
so $e^{13797/3125}<83$ (down from $110.4$). Then, exactly,
$u_{\mathrm{fac}}=1+\frac72\frac65+512(\frac65)^2=\frac{18562}{25}$,
$w_{\mathrm{fac}}=\frac72+1024\frac65=\frac{12323}{10}$, and
$K_\xi\le512\cdot\frac{18562}{25}\cdot83<2^{25}$, $K_\zeta\le8\cdot\frac{12323}{10}\cdot83<2^{20}$.
**Down from $2^{171}\sim10^{51}$ to $\sim10^7$.**

**What the O validator actually needs.** LAMBOX (`r2-g8-o-lam-boxes` step 1) uses the half-width
$\varepsilon=C\,r$ with $r=k/m\ge S^{-1/2}$; the validator needs only the **single number**
$C_{\mathrm{chart}}=C\cdot\kappa$, and $\kappa\le3+\kappa_0+\kappa_1+\kappa_2+\kappa_3+\omega_1$
is the Kepler derivative constant (item S2). So the whole O3 constant chain has **one** numerical
input.

**Disposition:** the exponent bound and the constant arithmetic are **FORMALISED**
(`the_variable_coefficient_exponent_bound`, `the_note_39_constants_drop_below_2_26`,
`the_o_validator_needs_one_numerical_input`); the runnable constant is **RETAINED-OPEN** as item
S2 (`kepler_flow_derivative_constants_S2`), a finite validated computation on the compact Kepler
set, not an analytic gap. **Honest caveat:** "checkable in the O validator" is reached *only
after* S2 is evaluated; until then no rational constant is emitted, and $2^{26}$ is still too
large to run without S2. This is stated, not hidden.

## 13. Omissions in the other ten groups (from the indexes)

The integration mandate is to detect omissions. Reading the eleven group indexes against each
other and `B-NONH-AUDIT.md` §11:

1. **No assembly program exists** ("the largest unowned obligation"). Every leaf is standalone;
   nothing imports another; the nine cross-node implications are prose in the CORE notes. This
   audit supplies none of the wiring; it records the source inputs each wire needs.
2. **Source residual r88 (GMPS) and r90 (note 179 / Fejoz)** are owned elsewhere (`m1-margin`,
   `s2-tail`) but are consumed by `c5`, `c4`, `o-oscillatory`. They are named `sorry`s there;
   nothing here duplicates or discharges them.
3. **Stale citations to carry into the notes** (found here): §4 (say "reduced Herman", not
   "Herman's question"); §7 (Moeckel equal-mass planar is now proved); §8 (the Meyer
   "rational points" attribution is wrong — it is elementary). These add to the corrections in
   `CONTINUE.md`.
4. **Leaves without programs / review.** Six `c4-t3` leaves and `s1-l1` lack independent review;
   H16 lacks a second-agent soundness check. These are coverage caveats, not counterexamples.

## 14. What is shown, and what is not

**Proved by the program (exact arithmetic/logic, 6 theorems).** The counting bound never forces
zero; the codimension count for the Herman variant; the finite-prefix model for the
program/rational halting gap; the note-39 exponent and constant arithmetic; the LAMBOX
$r\ge S^{-1/2}$ step.

**Proved-conditional (on the cited theorem, hypotheses matched).** BFM Cor 2.11 (analytic
parametrisation); Pila-Wilkie (count only); Julliard-Tosel (no extra algebraic integral); Chazy
(partition).

**Kept open (named `sorry`).** H16 second-agent review; reduced-Herman vs Herman; notes 23-26
rational reduction (UM); the O3 Kepler constants (item S2); Moeckel unequal masses.

**No node is closed. `D` is still open.** No rational start is decided, in either direction, and
no tree node is closed under the strict rule.

## 15. Joins made by reading (no program checks them)

| Join | Statement | Source |
| --- | --- | --- |
| J-N15 | common energy floor, pair-size bound, spin floor | note 15 |
| J-comp, J-clock, J-exist, J-lip | H16 compactness, growth clock, existence, Lipschitz | note 16 §§2-4, 9 |
| J-BFM | BFM Cor 2.11 analytic clause with $A_p>b_p$ | BFM arXiv:1603.02533 §2.2 |
| J-PW | Pila-Wilkie count | PW 2006 |
| J-JT | no extra algebraic first integral | Julliard-Tosel 2000 |
| J-Moeckel | no partially rigid motion (unequal case open) | Moeckel 2024/2025 |
| J-Chazy | seven final-motion classes | Chazy 1922 |
| J-n39 | the two limits of note 39 estimate 1 | note 39 §1-3 |
| J-n27 | note 27 return-code tower (unverified) | note 27 |

## 16. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-source-library.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-source-library.chem.py
```

Exact result: the first prints the `@main` line and
`not finished (12 theorems; resting 6 on sorry)`, exit 0. `--sorries` lists exactly six:
`the_transcendental_count_is_not_emptiness`, `reduced_herman_does_not_give_hermans_question`,
`notes_23_26_give_no_rational_halting_reduction`, `kepler_flow_derivative_constants_S2`,
`h16_review_is_a_second_agent_task`, `moeckel_partially_rigid_for_unequal_masses_is_open`. No
float appears in any claim. `ruff`, `pytest` and `--sorries` on `general_theorem.chem.py` belong
to the final judge. Nothing here modifies chemlean or any old leaf; no other file is edited.
