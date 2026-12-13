# b4-a-admission-gmps-effective-theta

Node A (admission), inventory residual **a-admission-r16** (GMPS regime membership). Serves the
M1 core c2 and the Q/T interfaces. Kind: source reading plus exact cores. Program:
[b4-a-admission-gmps-effective-theta.chem.py](b4-a-admission-gmps-effective-theta.chem.py)
(`uv run chemlean`: `not finished (9 assertions, 16 theorems; resting 7 on sorry, 10 on
assumptions)`; `--sorries`: six named `sorry`s plus the assembling theorem).

## Status

**reduced**, with corrections against the previous two revisions of this leaf.

* **Neither branch of the effectivity question is settled.** The previous revision claimed branch
  (b) ("no effective `Theta*(masses, L0)` exists") was **refuted**, on the reading that every
  unnamed GMPS constant is a supremum of an explicit analytic expression over an explicit compact
  set. That reading does not carry (section 4): a supremum of a computable function over a
  compactum is only left-computable without an effective modulus of continuity, and analyticity
  alone does not supply one; and the chain also imports Herman's KAM smallness, whose quantitative
  form is asserted from a source this leaf did not read. So branch (b) is **not established**, and
  branch (a) is **not carried out**: no numeric `Theta*` is produced. The paper prints no numeric
  `Theta*`; whether an effective one exists is left open.
* **`U` is open at a named step; `LS` is half-discharged** (section 5). `U` is not merely a
  matter of unprinted constants. The graph parameterizations of the invariant manifolds are not
  defined in a fixed neighbourhood of `u = 0`, the unperturbed far-body pericentre, and the common
  real domain `D_{κ,δ}` (115) excludes a fixed interval around it (§7.2, §7.5, §4.2). No estimate
  in §5, 7, 9-12 controls the far distance there, so no uniform `r̃(t) >= c Theta^2` is printed:
  this is the first step where a constant is not uniform in time. `LS`'s lower half
  (`r_-(w) -> infinity`) follows from Lemma 11.1 (202)-(209) and Prop 6.4 (`h^+_{1,n} -> 0`), but
  a finite `r_+` needs a uniform positive lower bound on `h^-_{1,n}`, which the paper does not
  print, so `r_+` must be allowed to be `+infinity`. Both remain named sorries.
* The membership frontier is stated exactly (section 6), and corrected: the alphabet is infinite,
  so `X ~ N^Z x T` is **non-compact** and `X` is **not closed**; the closed object is `cl(X)`.
  Membership in `cl(X)` is co-semi-decidable, membership in `X` is not, and `X` has empty interior
  so no robust verifier exists. Decidability needs the computable itinerary (`J5`). The
  **effectiveness of `Theta*` is orthogonal** to all of this.

`status=proved` and `strict_closed=true` remain false: branch (a) is reduced to evaluating a finite
list (not done), branch (b) is not established, `U` is open at the `u = 0` gap and `LS`'s upper
half is open, `J5` and the membership test are open. The rational-start answer is unchanged and
exact (section 7).

This leaf is the sharp form of `a-admission-r16`; the broader
[b4-a-admission-effective-gmps-rational-membership](b4-a-admission-effective-gmps-rational-membership.md)
covers r16 with r20 (`Sigma_2` hardness) and the equal-mass reduction. This leaf supersedes the
previous revision of itself only.

## 1. The lemma, made precise

**Setting.** `m0, m1, m2 > 0`, `G = 1`, hit distance `d > 0`, energy `E < 0`, NOHIT(d) on
`[0, inf)`. Let `X` be the invariant set of GMPS Thm 1.4 (an invariant set of an iterate of a
Poincaré map, homeomorphic to `N^Z x T`, on which the map is conjugate to the shift). Write
`L0 in [1/2, 2]` for the energy-level parameter, `TE` for the conserved size of a5
(`TE^2 = 2|E| Theta^2/(mu^3 M^2)`, `mu`, `M` the reduced and total mass of the inner pair), and
`L0*TE` for a start's GMPS size.

**Lemma.** Decide the GMPS regime question:

> (a) exhibit an effective `Theta*(masses, L0)` with `U` (uniform control) and `LS` (symbol size)
> discharged by reading GMPS sections 5, 7, 9-12; **(b)** or prove no effective `Theta*` exists, so
> that "the 195 repository starts lie in `X`" is not decidable. In either case, decide whether any
> rational start lies in `X`, or show that none is known.

**Two corrections to the wording** (kept from the previous revision; both still stand).

1. Branch (b)'s implication is too strong. "No effective `Theta*`" would not imply "the 195 starts
   lie in `X` is not decidable": 165 starts are excluded by planarity rank for every `Theta*`
   (section 7). The two statements are not equivalent.
2. Neither branch settles membership. A numeric `Theta*` decides only the **necessary** test
   `L0*TE >= Theta*(L0)`; `X` is totally disconnected times a circle (`N^Z x T`), and passing the
   test is not lying on `X` (section 6). The honest target of the lemma is: (i) does a computable
   threshold exist; (ii) can any start be placed on `X`.

## 2. Sources, and what was read

| Source | Read status |
| --- | --- |
| GMPS: Guardia, Martín, Paradela, Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351 v1 (local text `gmps.txt`) | **read** in this pass: §1 (Thms 1.3, 1.4); §2.6; §3.1-3.2; §4.1-4.3 (Lemma 4.1, Prop 4.2 **with its remainder constants**, Thms 4.3, 4.5, 4.7, Remark 4.4, Prop 4.6, and the `u = 0` remark after Thm 4.3); §5.1-5.2 (§5.1 McGehee coordinates and the identity `L = L0 + (x²-y²)/(2ν) + O2`, Thm 5.2, Thm 5.4 in full); §6.1-6.2 (Thm 6.1, Thm 6.3, Props 6.4-6.5 with the printed `H_n` and `h^±_{1,n} -> 0`, H1-H2, and the paragraph at the proof of Thm 1.3 on the symbol); §7.1-7.5 (the chart (71)-(74), the graph domains (80)-(81), and **the three `u = 0` remarks**: §7.2 p.34, §7.5 p.43, and (115)); §9.1-9.2 (Lemma 9.1 small divisors, **Thm 9.3 = Herman's KAM**, Lemma 9.4); §10.3, §11 (Lemma 11.1 with its passage estimates (202)-(209), proof of Thm 5.4); §12.1-12.2 (statements, including the statement of Prop 6.4 in §12.2); **Appendix B** (proof of Lemma B.1, including the compact domain `1/2 <= a <= 2` of (276)) and **Appendix C** (Lemmas C.1, C.2 and their proofs) in full. |
| GMPS §6.2 proofs, §7.4 (fixed-point argument), §8 (splitting), §9.2 (block construction), §10, §11 (Lambda Lemma proof beyond Lemma 11.1), §12.2-12.4 (strip and cone proofs), Appendix A | **statements read, proofs not read in full.** The quoted statements of §5.1, §7.2-7.5 and §11 Lemma 11.1, and Appendices B-C, are read in full; the surrounding proofs are not. |
| Herman [Her83, Her86], [DdlLS00], Wiggins [Wig90], Soare | **quoted, not read.** Wiggins gives the horseshoe Thm 6.1 and Soare the recursion-theory fact. The effectivity reading of section 4 **does** rest on the quantitative form of Herman's KAM theorem (Thm 9.3), so that step is not independent of a source only quoted. |
| `c2-m1-a5-...-gmps-regime`, `c2-m1-a3`, `c2-m1-a4`, `c2-m1-c3`, `c2-m1-c4`, `CORE-c2-m1.md` | read. The `TE` formula, the GMPS dictionary, the `Sigma_2` reduction, the rescope of node M1. |
| `b4-a-admission-effective-gmps-rational-membership` | read. Names `C(i, j)` and the `U`/`LS`/`J5` joins; this leaf sharpens the effectivity decision, names the `u = 0` failure of `U` and records the half-discharge of `LS`. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` | read. |
| `any_start_map.draw("litmas", n)`, `data/any_start_longer.csv` | rerun / read as data. Exact fractions. |

A float run is a guess, not a proof. No float decides anything here: the start facts are exact
rational arithmetic and exact rational intervals, and the symbolic lemmas are proved for every case.

## 3. Joins made by reading (no program checks them)

* **J-top / horseshoe.** The conjugacy `h(w, th) = x` of Thm 1.4 comes from the general horseshoe
  Theorem 6.1 (Wiggins [Wig90, Thms 2.3.3, 2.3.5]) applied to the return map via Props 6.4-6.5.
  Statement read; proofs of 6.1, 12.2-12.4 not read in full.
* **J-star.** Every GMPS threshold is printed existential: `Theta*`, `rho*`, `kappa~0`,
  `M(kappa~)`, the `C(i, j)` of Prop 4.2, and the `C̃1..C̃5` of Thm 5.4.
* **J-U.** `U` is not discharged. The named failure is the fixed real interval around `u = 0`
  excluded from every graph-parameterization domain: (81), (112), and the common domain `D_{κ,δ}`
  (115) have `Im u = 0` intersection `((1/6 - δ)/tan β2, (1/3 - κG0^{-3})/tan β1)`, a bounded
  interval whose lower endpoint is a positive constant independent of `G0`, while `u = 0` is the
  unperturbed pericentre (`r̂_h = (τ²+1)/2` is least at `τ = 0`, i.e. `u = 0`, Lemma 4.1 (24)).
  No estimate in §5, 7, 9-12 bounds the far distance there from below; the orbit-level sentence
  after Thm 6.3 bounds it above. The missing statement is `r̃(t) >= c Theta^2` (equivalently
  `|h_o| <= C/Theta^2`), which would give `r̃ >= c L0^2` and hence both halves of `U`. It is not
  printed. A hand join: this is where the paper stops, not a missing constant.
* **J-LS.** The lower half `r_-(w) -> infinity` follows from Lemma 11.1 (202)-(209) and Prop 6.4
  (`h^+_{1,n} -> 0` uniformly): the local-passage estimates give a two-sided bound on the passage
  apocentre as a power of the incoming `q0`, and `q0` is the strip coordinate `p ∈ [h^-_{1,n},
  h^+_{1,n}]`, so the upper edge `h^+_{1,n} -> 0` sends `r_-(n) -> infinity`. The upper half needs
  a uniform positive lower bound on `h^-_{1,n}`, which Prop 6.4 does not print; a strip meeting
  `{p = 0}` would give `r_+(w) = +infinity`. This derivation is a hand join, not a printed theorem.
* **J-effectivity.** The reading of section 4: every unnamed constant is a sup over an explicit
  compactum. Whether such a sup is computable is left open (no effective modulus; Herman unread).

## 4. The effectivity question: neither branch is settled

**The reading (J-effectivity), and why it does not refute branch (b).** The proof of Thm 1.4 is a
finite composition of estimates, and each estimate's constant is *presented* as a supremum of an
explicit expression over an explicit compact set. Reading the individual steps:

* **Prop 4.2 / Appendix C.** The remainders `R0, R1`, `L>=` are bounded by `C(i, j)`, `C(i, j, k)`
  ("independent of `Theta`", printed). Appendix C produces them: `L[q]` for `|q| >= 2` is
  `|L[q]| <= K q^{3|q|+1} G0^{(3|q|+1)/2} e^{-|q|ν̃G0³/(3L0³)}` with **Lemma C.1**, and the leading
  harmonics `L[0]`, `L[1]` are reduced (**Lemma C.2**) to the explicit contour integrals
  `N(q, m, n) = G0^{-(2m+2n-1)}(...) ∫_{-inf}^{inf} e^{iqω(τ+τ³/3)}/((τ - i)^{2m}(τ + i)^{2n}) dτ`
  of (282). Every ingredient is an explicit analytic function on an explicit contour.
* **Lemma B.1 (the load-bearing constant).** `|Pb1^[q]| <= K /(G0³ |rbh(u)|³)` "for some `K > 0`,
  independent of `G0` and `q`". The proof writes the Fourier integral over one period `s in [0, 2π)`
  and bounds it by an explicit expression in `a, ec, (η0+α), (ξ0+β)` on the compact domain
  `1/2 <= a <= 2` (with `a = (1 + ec + sqrt(1 - ec²))/2`), `|η0+α| + |ξ0+β| <= ζ0`,
  `ζ0 G0^{3/2} << 1` — the previous revision wrote the domain as "`ec in [1/2, 2]`", which
  misquotes the printed condition on `a`. So `K` is a supremum of an explicit expression over an
  explicit compactum. The printed "there exists `K`" is the only gap of reading.
* **Thm 4.3 (§8):** `|Λ*| <= C Θ^{-6}`, `|β*| <= C Θ^{-3} ln Θ`; `C` from the norm estimates of §7-8,
  again sups of explicit expressions (the analytic domains are explicit; the singularities of the
  homoclinic are at explicit complex times, Lemma 7.8).
* **Lemma 9.1 (§9.1):** the small divisors `|k Θ̃^{-3} - 1| >~ Θ^{-3}` are **explicit**.
* **Thm 9.3 (§9.2), the first imported threshold.** It is Herman's quantitative KAM theorem
  ([Her83, Her86], stated in [DdlLS00]): an exact symplectic `C^ℓ` map `f = f0 + δf1` with
  `|∂_I A| >= M`, `kf1k_{C^ℓ} <= 1` has invariant tori for Diophantine `τ = 5/4` **if
  `σ = δ^{1/2} M^{-1}` is sufficiently small**. GMPS apply it with `M ≳ Θ^{-3} ρ` and `δ = ρ⁶`, so
  `σ ≲ ρ² Θ³`; the `ρ` of Lemma 9.2 is itself exponentially small,
  `ρ < (1/2) Θ̃^{-11/2} e^{-ν̃Θ̃³/(3L0³)}`, so `σ` is exponentially small. The printed statement says
  only "sufficiently small"; that the threshold is effective is a claim about Herman/[DdlLS00],
  which this leaf did not read.
* **Thm 5.4 / Lemma 11.1 (§11):** `C̃1 q^{-3(1-Ca)/2} <= t1 - t0 <= C̃2 q^{-3(1+Ca)/2}`,
  `q^{1+Ca} <= p1 <= q^{1-Ca}`, with `C, C̃i` from the Lambda Lemma (section constants) — explicit
  in the compact set `K` and the section parameter `a`.
* **Thm 6.3 / Props 6.4-6.5 (§12):** `δ`, `kappa~` small enough so that H1, H2 hold; the horseshoe
  Theorem 6.1 applies with those explicit `δ, kappa~`.

The threshold chain (`Thm 1.4 <- Thm 6.3 <- Props 6.4,6.5 <- Thm 4.7 <- Thm 4.5 <- Thm 4.3 <-
Prop 4.2`) is a finite list of "`Theta >= t_i`" conditions. By
`a_finite_chain_of_bounds_has_one_effective_threshold`, `Theta* = max_i t_i` works if the finite
list `t_i` is computable. But **the computability of each `t_i` is not shown**:

1. A supremum of a computable function over a compact set is computable only when the function is
   *effectively* uniformly continuous, i.e. has a computable modulus. Analyticity does not by
   itself give one: the derivative bound `sup |f'|` on the compactum need not be computable, and
   the GMPS expressions are built from the implicitly defined homoclinic parameterization
   `r_h(u), φ_h(u)`, not from a computable power series. So the printed `K`, `C(i, j)` are
   left-computable (approximable from below) but their computability is not established here. This
   is the load-bearing line, and it is unproved.
2. The chain also imports Herman's threshold, whose effectivity is asserted from a source only
   quoted, which the leaf's own rule forbids as a resting point.

**Consequences.**

* **Branch (b) is not established.** The paper prints no numeric `Theta*`, and the effectivity of
  its constants is plausible but not shown. So "no effective `Theta*` exists" is neither proved
  nor refuted here. The previous revision's "Branch (b) is false as mathematics" was an overclaim.
  The first unnamed GMPS constant is `K` of Lemma B.1 / `C(i, j)` of Prop 4.2; the first imported
  threshold is Herman's `σ` of Thm 9.3.
* **Branch (a) is reduced, not carried out.** Evaluating the finite list means bounding the
  Appendix B-C integrals explicitly; that is the extraction `a5-2`, still open. No numeric `Theta*`
  is produced here.
* **A numeric `Theta*` still would not decide `X`.** The test is necessary, not sufficient
  (section 6); and `J5` is open. Neither branch delivers a procedure for `start in X`.

## 5. U open at `u = 0`; LS half-discharged

**U (uniform control).** On every orbit of `X`, for all real `t`: `c1 L0^2 <= |q0 - q1| <= c2 L0^2`
and `|Q| >= 2 |q0 - q1|` (in GMPS scaling, `c1 L0^2 <= ρ̃(t) <= c2 L0^2` and `r̃(t) >=
2κρ̃(t)/(µ1 m0 m1)`). What the paper gives:

* **At returns and on the manifolds.** `X` is built from the scattering map through the isolating
  block `R` of Thm 4.7(2), a compact rectangle in the `(φ, J)` chart (so `R` does not contain the
  non-compact `X` of section 6, but carries its symbol dynamics). On the local passage, Thm 5.4
  and Lemma 11.1 keep `q, p <= a` with `a` small, and §5.1 gives `L = L0 + (x² - y²)/(2ν) +
  O2(x², y²)` in the McGehee chart `x, y = O(a)`, so the pair action `L` is near `L0` and the pair
  size near `L0^2` there. On the graph-parametrized invariant manifolds `r̃ = G0² r̂_h(u)` with
  `r̂_h(u) = (τ²+1)/2 >= 1/2` (Lemma 4.1 (23)-(24)), so `r̃ >= G0²/2`.

* **The gap at `u = 0`.** The graph parameterizations (80) are *not defined in a neighbourhood of
  `u = 0`*: §7.2 p.34 says so explicitly (`y_h(0) = 0`, the transformation (71) is not defined
  there), and §7.5 p.43 repeats that the parameterizations cannot be extended to a common domain
  containing a real interval. The common domain `D_{κ,δ}` (115), restricted to real `u`, is the
  bounded interval `((1/6 - δ)/tan β2, (1/3 - κG0^{-3})/tan β1)` with `δ ∈ (0, 1/12)`, so its
  lower endpoint is a positive constant independent of `G0`: a fixed interval around `u = 0` is
  excluded, not a shrinking one. But `u = 0` is exactly the unperturbed pericentre, since
  `r̂_h(u) = (τ²+1)/2` is least at `τ = 0`, i.e. `(1/2)(τ + τ³/3) = u = 0`. No estimate in §5, 7,
  or 9-12 bounds the perturbed far distance `r̃` from below on that passage; the only orbit-level
  sentence, after Thm 6.3 (p.31-32), bounds `r̃` *above*. The passage from "at the returns" to "all
  real `t`" is exactly what fails.

So `U` is **not** reduced to unprinted constants: the required uniform lower bound on `r̃` is
absent, and with it the constants `c1, c2`. The missing statement is `r̃(t) >= c Theta^2` for every
orbit of `X` and all `t` (equivalently the far-body monopole energy obeys `|h_o| <= C/Theta^2`);
the weaker `r̃ >= c L0^2` would already give both halves of `U`. Named sorry
`gmps_uniform_control_U_from_the_isolating_block`, the same join as a2, a3, a4, c4,
`c5-s2tail-A1`, and the same named failure as the c2 source check in this worktree.

**LS (symbol size).** Increasing functions `r_-, r_+ : N -> (0, inf)`, `r_-(w) -> infinity`,
bounding the far-body apocentre on the `k`-th return of a symbol sequence. The symbol in `N`
**indexes the horizontal rectangles** `H_n` of H1 / Prop 6.4: `H_n = {(p, τ, φ, J) : h^-_{1,n}(τ, φ)
<= p <= h^+_{1,n}(τ, φ), ...}`, with `h^-_{1,n}, h^+_{1,n} -> 0` uniformly as `n -> infinity` and
`∪_n H_n = Ψ(H_{τ1,τ2}) ∩ Q²_δ`. The paragraph at the proof of Thm 1.3 reads "the larger the symbol the closer
the strip is to the invariant manifolds ... these points get closer to infinity".

* **Lower half, follows by reading.** Lemma 11.1 (202)-(209) bounds a local passage by powers of the
  incoming `q0`: `q0^{1+Ca} <= p1 <= q0^{1-Ca}` and `q0 e^{(1-Cρ)s} <= q <= q0 e^{(1+Cρ)s}`,
  `a e^{-(1+Cρ)s} <= p <= a e^{-(1-Cρ)s}`. With `r̃ = 2/x²`, `x = q + p + O2` and `x² >= 4qp`
  (AM-GM, dip at `q = p`), the passage apocentre `A_k` obeys a two-sided power bound in `q0` up to
  the free choice of `ρ` (`Cρ < 1/3` suffices; the printed `3/5` alone would not). The incoming
  `q0` is the strip coordinate `p`, lying in `[h^-_{1,n}, h^+_{1,n}]` (Prop 6.4), and
  `h^+_{1,n} -> 0`, so `r_-(n) -> infinity`. This is a hand derivation from printed estimates, not
  a printed theorem.

* **Upper half, open.** A finite `r_+(n)` needs a uniform positive lower bound on `h^-_{1,n}` over
  the strip base. Prop 6.4 prints only `h^-_{1,n}, h^+_{1,n} -> 0`; a strip meeting `{p = 0} =
  W^s(E_inf)` would give `r_+(w) = +infinity`. So `r_+` must be allowed to be `+infinity`, and the
  literal two-sided `LS` is not discharged. Named sorry `gmps_symbol_size_LS_from_the_strips`, the
  same join as a2, a3, a4, c4.

The previous revision called both "reduced to the printed construction"; `U` is not, and only the
lower half of `LS` is.

## 6. The membership frontier

Two exact facts about `X` as a set (from Thm 1.4 and Thm 6.1 alone), the first corrected:

* **`cl(X)` is closed and co-semi-decidable; `X` is not closed.** The alphabet `N` is infinite (the
  Bernouilli shift has "infinite symbols"; H1 of §6.2 has infinitely many rectangles `H_n`), so
  `X ~ N^Z x T` is **non-compact**: the strips `H_n -> {p = 0} = W^s(E_inf)` give points of `X`
  arbitrarily close to `{p = 0}`, which lies in `cl(X)` but not in `X`. Hence `X` is not closed.
  The previous revision called `X` the maximal invariant set of the isolating block `R` of Thm
  4.7(2) and hence closed; `R` is a 2D block for the scattering map, while `X` is the horseshoe set
  of Thm 6.1, so that identification is wrong. What is closed is `cl(X)`. A start outside `cl(X)`
  leaves a compact block at a finite computable time, so membership in `cl(X)` is
  co-semi-decidable; membership in `X` is **not** (a point of `cl(X) \ X` never leaves).
* **`X` has empty interior and no robust verifier.** `X ~ N^Z x T` is totally disconnected times a
  circle, so it has empty interior in the section: for every start and every `eps > 0` there is a
  start within `eps` with a different itinerary. Hence no open-in-the-section certificate exists
  and no robust (ball/interval) verifier can accept membership. Decidability can only come from an
  exact-arithmetic **non-open** certificate: the symbol sequence of the start. That is `J5`, the
  computable conjugacy, open in the sibling leaf.

**The lemma's framing conflates two orthogonal questions.** Whether `Theta*` is effective decides
the *domain* ("is the start in the range where `X` is defined"); it says nothing about the *orbit*
("does the start lie on `X`"). The two are independent: `the_regime_verdict_depends_on_the_start_
only_through_TE` shows the regime test is a function of the conserved size `TE` (for fixed `L0` and
masses), so it gives the same verdict to two starts of equal `TE` whose orbits differ (one on `X`,
one not). So branch (a) — an effective `Theta*` — is **necessary but not sufficient** for the
promised conclusion "exact membership in `X` is decidable with explicit constants". The sufficient
ingredient is `J5`, which no branch of the lemma mentions. Named sorry
`membership_frontier_X_is_not_closed_but_has_no_robust_verifier`.

## 7. Rational starts: none known in `X`, 165 excluded by rank

The exact facts are unchanged (recomputed in the program).

* **165 of the 195 starts are spatial** (rank 3 of the six place-and-velocity vectors) and lie on
  no `X` of the planar Thm 1.4, for every `Theta*` (`a_spatial_start_lies_on_no_planar_X` plus the
  rank count). The one unconditional exclusion.
* **30 starts are planar** (rank 2), the candidates for the planar theorem. None is shown on `X`;
  none is shown outside `cl(X)` with a non-open certificate. The class of repo starts *proved* in
  `X` is empty.
* **15 starts carry one equal pair** (317, 341, 431, 497, 626, 805, 829, 906, 1146, 1211, 1558,
  1664, 1749, 1783, 1917); each start has at least two unequal pairs. The equal pair is outside
  GMPS (`m0 != m1`); for those starts only the (open) equal-mass route remains.
* **The A1 exclusion.** `MAX_4TE2 = 2732287.7` over the 87 planar unequal pairs, attained at start
  726 (`k = 0`), is below `1653^2 = 2732409`; so `4 TE^2 < 1653^2` for every planar unequal pair and
  `Theta* > 1653` excludes all 30 planar starts along the whole orbit, with no eccentricity join.
* **No rational start is decided either way**, and nothing here excludes all rational starts.

## 8. What would close it, and result

* **What the program proves.** The start facts (`30/165`, `15`, the A1 bound and its attaining
  start), the regime arithmetic (`the_regime_verdict_depends_on_the_start_only_through_TE`,
  `the_best_L0_endpoint_is_TE_times_two`, `the_worst_L0_endpoint_is_TE_over_two`,
  `theta_star_above_twice_TE_excludes_every_L0`), the monotonicity and non-decision of the regime
  test, the scale-invariance of `TE`, the finite-chain reduction, and the rank exclusion. All
  exact, no floats. Each proved theorem is a substitution or arithmetic step (the finite-chain one
  is only the `max` step); none evaluates a GMPS constant. The docstrings state only the step each
  proves: the regime verdict is a function of `(TE, L0, masses)`, not of `TE` alone.
* **What would close it.** (i) Evaluate the finite list `t_i` (Appendices B-C, §9) into a numeric
  `Theta*(masses, L0)` — `a5-2`. (ii) `U`: prove the missing uniform lower bound `r̃(t) >= c
  Theta^2` on the `u = 0` passage; `LS`: prove a uniform positive lower bound on `h^-_{1,n}` for a
  finite `r_+`. (iii) The computable itinerary `J5`, for membership. None is done here.
* **Open (named sorries).** `gmps_theorem_1_4_statement`;
  `gmps_bounds_are_suprema_over_explicit_compacta`;
  `gmps_uniform_control_U_from_the_isolating_block`; `gmps_symbol_size_LS_from_the_strips`;
  `membership_frontier_X_is_not_closed_but_has_no_robust_verifier`;
  `no_rational_start_is_known_to_lie_in_X`.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-gmps-effective-theta.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-gmps-effective-theta.chem.py
```

Recorded exactly:

```
195 starts: 30 planar, 165 spatial; 15 with one equal pair, 0 with more.
planar unequal pairs: 87; max 4 TE^2 = 2732287.7 (start 726) < 2732409: A1 needs no eccentricity join.
three_bodies/leaves/b4-a-admission-gmps-effective-theta.chem.py: not finished
(9 assertions, 16 theorems; resting 7 on sorry, 10 on assumptions)
```

`--sorries` lists the six named `sorry`s of section 8, each "waiting for" the assembling theorem
`b4_a_admission_gmps_effective_theta`. No theorem is false; no float is used as proof.
`general_theorem.chem.py` was not run (unchanged). No node closes.
