# b4-m2-transfers-c1-source-gate

Group `m2-transfers`, covering inventory residuals **m2-transfers-r5** (derive the note-107
gate) and **m2-transfers-r6** (the exact, uniform gate decision). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: source reading, plus exact arithmetic. Program:
[b4-m2-transfers-c1-source-gate.chem.py](b4-m2-transfers-c1-source-gate.chem.py)
(17 theorems; `--sorries` lists none).

**Status: proved-conditional.** This file supersedes the earlier reduction of the same name.
The earlier file concluded that all four leaves A1 to A4 stay conditional, each with one named
gap (`J-PAR`, `J3(a)`, Zhao, fixed-mass Féjoz). Reading the sources in full changes that:

1. **A4 is not conditional on `J3(a)`. The `J3(a)` "gap" was a misreading of the measure space.**
   Féjoz's perturbing region is a subset of `P x M`, but the paper never puts a measure on the
   mass space `M`; the only measure it uses is the Liouville measure on the phase-space fibre of
   the bundle `Pi_dot -> M x R^2` (Proposition 2.1). So Theorem 3.3 holds for each **fixed** mass
   vector, rational included. The Fubini objection the earlier file made needs a product measure
   on `P x M`, which does not exist here. Section 2.
2. **A3's gap-floor refutation is firm.** Zhao Theorem 1.1 is a fixed-mass phase-space statement
   on each negative energy surface; Féjoz's planar version is Theorem 4.1 of JDE 175 (2001),
   "for any given set of masses", whose complete proof is Theorem 3.5 of JDE 183, with the same
   phase-space measure as in point 1. Section 3.
3. **A1's and A2's outer-body gap floor (the earlier file's `J-PAR`) reduces to ONE explicit
   estimate, `J-MAP`**, and their angular-momentum half and their model (unperturbed) half are now
   proved outright. The rest of A1's derivation (the scaling `J-S` and Theorem T of the trichotomy
   leaf) is carried as in the A1 file, unchanged here. GMPS Lemma 4.1, read in full, gives
   the outer body's distance on the unperturbed separatrix in **closed form**:
   `r = G0^2 rhat_h(u)`, `rhat_h(u) = (tau(u)^2+1)/2 >= 1/2`, with `G0 = Theta - L0 + eta0 xi0`.
   So `r >= G0^2/2 >= c Theta^2` on the model orbit. `G0 >= Theta/2` follows from conservation of
   angular momentum and the near-circularity of the pair. The one open estimate is the perturbed
   control of the same floor through the fold at `u = 0`, which the paper's own domains (81)
   exclude. Section 4.
4. **r6 is answered** as before: the note-107 gate is an exact arithmetic predicate on
   `(W, L^2, masses)`, monotone in `W`, so the 195-start decision is exact. Section 1.

Nothing here closes a node. The companion program has no `sorry`; the open steps are the joins
`J-*` and the estimate `J-MAP` below.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martín, Paradela, Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351 | **read** from the arXiv text. Sections 1-2; section 4.1 (equations (22)-(29), Lemma 4.1 **in full**); section 4.2 (Theorem 4.3, 4.5, the change of variables (71), the Hamiltonian (74)-(78)); section 6 (Theorem 6.1, 6.3, Propositions 6.4 and 6.5 and their statements); section 7.1-7.2 (the domains (81) and why the graph parameterization excludes `u = 0`); Lemma 7.8 (asymptotics of `rhat_h`). The long derivative inductions in sections 8, 12 are read for scope only; nothing here uses their constants. |
| J. Féjoz, *Quasiperiodic motions in the planar three-body problem*, J. Differential Equations 183 (2002) 303-341 | **read** from the author's PDF. Abstract; section 1.1-1.3; section 2.1 (Definition 2.1, the perturbing region `Pi`; the fibered sets; **Proposition 2.1 in full**, in particular the fibre and the Liouville-measure clause); section 3.1 (Theorem 3.1, 3.2); section 3.2 (Theorem 3.3 **and its proof**) and 3.3 (Theorem 3.4, Theorem 3.5 **and its proof**). |
| J. Féjoz, *Averaging the planar three-body problem in the neighborhood of double inner collisions*, J. Differential Equations 175 (2001) 175-187 | **read** from the author's PDF: the abstract and **Theorem 4.1**, the announcement of the planar punctured-torus statement whose complete proof is the 2002 Theorem 3.5. It is the fixed-mass form ("for any given set of masses") used in section 3. |
| J. Féjoz, *On the periodic and quasiperiodic motions of the planar three-body problem* (survey) | **read in part.** The KAM statements (Kolmogorov's theorem, Rüssmann's theorem): "the invariant tori of `H` form a set of positive Lebesgue measure in the **phase space**." Used only to confirm the measure space of Féjoz 2002. |
| L. Zhao, *Quasi-periodic almost-collision orbits in the spatial three-body problem*, Comm. Pure Appl. Math. | **read** from the arXiv text: the introduction and **Theorem 1.1 in full**. |
| `three_bodies/notes/107-b-handover-gate.md`, sections 1 to 4 | **read in full.** |
| `c5-s2tail-A1`, `-A2`, `-A3`, `-A4`; `CORE-c5-s2tail.md`; `m2-gate-exact-decision`, `s2-switch-gate-all-levels`, `b4-m2-transfers-independent-gate-census`; `b4-m2-transfers-gate-from-first-principles` | **read.** The census program was **run** and reproduces its counts. |
| Arnold, Herman, Chierchia-Pinzari, Moeckel | **quoted only, not used.** Nothing rests on them. |

No float run is used. The Google-Scholar and arXiv texts are the only outside sources; all were
read as text.

## 1. The gate is an exact arithmetic predicate (r6)

Notation from note 107, sections 1-2 (read in full). For a middle body `i`, the other two `j, k`:

    M = m_i + m_j + m_k,  A = m_j m_k,  B = m_i(m_j + m_k),  K = 2 W M L^2,  n = A/(m_j+m_k),
    f_h(t) = (A/t + B)^2 (A t^2 + B h^2),  C(t) = B h^2 + n (M z - m_i z^2),  z = min(t, M/(2 m_i)),
    eta(t) = 1 - (A+B)^2 C(t) / K.

`A, B, M, n` depend only on the masses. `K` is linear in `W` with coefficient `2 M L^2`; `L^2` is
rational (rational masses, positions, velocities); `W = -E` is algebraic but not rational, since
the potential carries square roots of rational pair distances. The program proves, for every value
of its unknowns (sections A-G of the program):

* **The `h = 1` threshold is mass-only.** `f_1(1) = (A+B)^3`, `f_1(2) = (A/2+B)^2(4A+B)`.
* **`K` grows with `W`**, strictly when `L != 0`.
* **The gate is monotone in `W`.** A gate at `W_low` gives a gate at every larger `W`; a failure at
  `W_high` gives a failure at every smaller `W`.
* **The existential gate is monotone in `K`.** Written as "`K > f_h(1+h)` and some `t in (0,1)` has
  `f_h(t) < K` and `(A+B)^2 C(t) < K`", the same witness `t` serves at every larger `K`.
* **`eta` increases with `K`**, and `C` is nondecreasing in `t`.
* **`G_0` falls with `W`**: `G_0 = A/(W - B^2 D/(2 M L^2))`, and `A/(W-c)` is nonincreasing in `W`.

**The exact decision.** Enclose the algebraic `W` by rationals `W_low <= W <= W_high` (outward
brackets on every pair distance; the census does this to width below `1e-30`), and compute the
label at both ends. Each ingredient is monotone in `W`: the gate inequalities and `eta > 0` are
upward in `W` (`K` grows), and `G_0` falls in `W`, so the `G_0 >= d` clause is downward in `W`.
Hence the gate inequalities at `W_low` hold at the true `W`, `G_0 >= d` at `W_high` holds at the
true `W`, `neither` at `W_high` gives `neither` at the true `W` (downward closed), and `frozen` at
`W_low` gives `frozen` at the true `W` (upward closed). So when the two ends agree the label is
exact, with no error beyond the one outward rounding of `W`; in the census the two ends agree in
every case (the transitions are only `neither->neither` and `gate->gate`, so no one-ended fallback
is used). The census program's own `decide()` carries a latent fallback that returns `gate` where
the true label could be `frozen`; that branch is never taken here. An independent check over all
1170 `(start, middle, h)` cases confirmed the label at `W_low` equals the label at `W_high` (only
`neither->neither` 1118 and `gate->gate` 52), so the reported census does not rest on it.

**Census** (re-run; `h = 1` and `h = 501/500`, 195 starts, 3 middle bodies, 585 cases): 585
decided, **0 open**; `gate` 26 cases on 12 starts (7 fully gated, 5 partly); `neither` 559 cases
on 183 starts; `frozen` 0. This is the exact, uniform decision of r6. The 183 `neither` levels are
**certified gate failures** (`f_h(1+h) >= K` for all three middle bodies and every real `t`), not
a sampling gap; whether a pair change actually occurs on them is the separate open M2/B-O question
and is untouched here. The `h = 1` endpoint equivalence is the hand join `J-dec`, proved in
`b4-m2-transfers-gate-from-first-principles`; `r5` is re-derived there too.

## 2. Féjoz's measure space: `J3(a)` is not a gap (A4)

**What the earlier file said.** "Theorem 3.3 asserts positive measure in `P x M` ... a product
measure statement does not restrict to a rational mass vector ... `J3(a)` is open." This needs a
measure on `M`. There is none.

**What the paper actually defines.** Definition 2.1 defines the perturbing region
`Pi^k_eps ⊂ P x M` by an inequality in the masses and the ellipses. Proposition 2.1, read in full,
then produces an open set `Pi_dot^k_eps` of `Pi_breve^k_eps` that is **"a fibre bundle over the
base point `(m, Lambda0, nu0)` of `M x R^2`"**, with phase-space fibres `Pi_dot^k_eps(m, Lambda0,
nu0)`, and states the measure clause:

> "for the **Liouville measure** associated to the symplectic form `omega / Lambda0`, the relative
> measure of `Pi_dot^k_eps` in `Pi_breve^k_eps` tends to 1 when `eps` tends to 0."

The only measure named anywhere in the paper is the Liouville measure on the phase space `P`. No
measure on the mass space `M` is ever introduced, and the base of the bundle is `M x R^2`, the two
extra parameters `(Lambda0, nu0)` being explicitly "meant to localize the particular region on
which we focus in the phase space". So `(m, Lambda0, nu0)` is a **parameter**, held fixed, and the
relative-measure statement is **fibrewise** in `P`.

**What Theorem 3.2 gives.** Its parameters `h` range over a ball `B^t_eps` of the action space
(`t = p+q`), and the conclusion holds for every `h` whose frequency is Diophantine; the frequency
map `h -> (alpha0(h), beta0(h))` is a local diffeomorphism whose image contains a ball of radius
`Cst eps`, so the Diophantine pull-back has positive measure. In the application (proof of Theorem
3.3) `h = (a1, a2, c)`, the **secular actions**, and the frequency map is "seen ... as a function
of the semi major axes `aj` and of the angular momentum `c`". The actions are phase-space
functions, so positive measure over `h` is positive measure in the phase space, for **fixed
masses**. Féjoz even notes the alternative ("Rather than adjusting the semi major axes, it would
be possible to adjust the masses") — an alternative, not the chosen parametrization. The survey
confirms the target: "the invariant tori of `H` form a set of positive Lebesgue measure in the
**phase space**."

**Conclusion.** Theorem 3.3 gives, for each fixed mass vector in the region (rational masses are
in the open region, being a dense subset of it), a positive Liouville measure of phase points on
invariant tori. This is exactly `J3(a)`, and it is **stated**, not missing. The earlier Fubini
objection is refuted: Fubini needs a product measure on `P x M`, and the paper supplies no measure
on `M`.

**Consequence for A4.** With `J3(a)` granted by the source, A4's construction goes through: the
KAM tori are compact, lie off collisions (`Delta < 1`), and give a closed set `F_d(S1)` of positive
measure for some `d, S1` (A4's steps 1-3), and a positive-measure set of levels by coarea (A4's
step 4). A4's remaining inputs are then the textbook joins `J1` (Liouville volume and `E, L`),
`J2` (coarea off the critical set) and `J4` (the torus is compact and collision-free), all hand
proofs shown in the A4 file. **A4 becomes proved, up to those textbook joins and Theorem 3.3.**

## 3. A3's gap-floor refutation is firm (Zhao, and Féjoz's planar theorem 4.1 of JDE 175)

A3 refutes the existence of a uniform gap floor. Two sources:

* **Spatial.** Zhao Theorem 1.1, read in full: "In the spatial three-body problem, there exists a
  set of positive measure of quasi-periodic almost-collision orbits on **each negative energy
  surface**." An almost-collision orbit has two bodies with `liminf` of their distance `0` and
  `limsup` strictly positive; the orbits lie on KAM tori, hence are bounded. The measure is on the
  energy surface, i.e. the phase space at fixed masses (Zhao's masses are in the lunar range).
  This is a **fixed-mass** positive-measure statement: no floor `c(E, L, m, S, h) > 0` can exist.
* **Planar.** Féjoz's planar statement is Theorem 4.1 of JDE 175 (2001), read: "for any given set
  of masses, there exists a transversally Cantor set of positive **Liouville measure** which
  consists of diophantine quasiperiodic punctured tori" along which the two inner bodies come
  arbitrarily close infinitely often. Its wording fixes the masses. Its complete proof is
  Theorem 3.5 of JDE 183 (2002), read with its proof: in the extended asynchronous region
  `EA^k_eps ⊂ P x M`, a "transversally Cantor set ... which has positive **Liouville measure**"
  consists of punctured tori. The measure is the same Liouville measure on `P` as in section 2
  (the paper defines none on `M`). Note that Theorem 3.5's proof text adjusts the frequency vector
  "using the semi major axes, the angular momentum and the masses of the bodies", so the
  fixed-mass form is taken from the announcement (Theorem 4.1 of JDE 175), which states it
  directly, not from Theorem 3.5 alone.

Both halves now rest on a source that was read, and the planar half's only objection (the
`P x M` caveat) is the `J3(a)` misreading, now resolved. So the **gap-floor refutation**
(`liminf gmin = 0` on a positive-measure set, hence no uniform floor `c(E, L, m, S, h)`) is firm.
(What this does to A3's separate remark that the kept pair's *spin* can tend to zero is A3's own
question; the sources above settle the gap floor, not the spin.)

## 4. `J-PAR` resolves to one explicit estimate (A1, A2)

A1's all-time floor on the gaps splits as before into `G1` (the inner pair, supplied by the
near-circular Poincaré control) and `G2` (the outer body `k = 2`). The earlier file named `G2`
`J-PAR` and left it open, citing that GMPS's graph estimates fail at `u = 0`. Reading lemma 4.1
and the domains (81) in full replaces that with a closed form and one bounded residual.

### 4a. The model floor is a closed-form fact (proved)

GMPS Lemma 4.1, read in full, parameterizes the unperturbed homoclinic manifold of the periodic
orbit `P_{eta0,xi0}` of the parabolic infinity by

    r = G0^2 rhat_h(u),   rhat_h(u) = r0(tau(u)),   r0(tau) = (tau^2 + 1)/2,
    u = (tau + tau^3/3)/2,   G0 = Theta - L0 + eta0 xi0,

with the radial momentum `yhat_h(u) = 2 tau/(tau^2+1)`, zero exactly at `tau = 0`. Hence

    rhat_h(u) >= 1/2 for every real u,   with equality exactly at u = 0,

so on the model orbit `r >= G0^2/2`. This is proved in the program
(`the_unperturbed_separatrix_radius_has_a_floor`, `the_third_body_radius_floor_on_the_separatrix`).
The turning point `yhat_h = 0` sits at `rhat_h(0) = 1/2`, i.e. `r = G0^2/2`: the closest approach
is exactly at `u = 0`.

### 4b. The outer angular momentum is at least half the total (proved)

The outer body's Kepler angular momentum is `G0 = Theta - L0 + eta0 xi0`. With `xi0 = eta0` (GMPS
note 3), `eta0 xi0 = eta0^2 >= 0`, and `L0` is the inner pair's Delaunay action, of order the
pair's axis `a = O(1)`, so `L0 = O(1)`. The pair's angular momentum is `L0 - eta0^2` (the pair is
near-circular, `|eta0| <= rho_* Theta^{-3/2}`, and its speed is the Kepler speed `O(1)`), hence
also `O(1)`. So there is a constant `C` fixed by the masses and the energy with `|L0| <= C`, and

    G0 = Theta - L0 + eta0^2 >= Theta - C >= Theta/2   for   Theta >= 2C.

This is proved in the program
(`the_outer_angular_momentum_is_at_least_half_the_total`). It uses only conservation of the total
angular momentum and the near-circularity of the pair, both part of GMPS's regime.

### 4c. The Kepler barrier gives the numeric lower bound (proved)

A bound outer ellipse (`ecc <= 1`) with angular momentum `Gamma` has pericentre
`r_p = Gamma^2/(mu(1+ecc)) >= Gamma^2/(2 mu)`. With `Gamma >= Theta/2`, this is
`r_p >= Theta^2/(8 mu)` (program: `the_kepler_pericentre_floor`,
`the_third_body_floor_from_the_angular_momentum`). With `mu = O(1)` this is the "`c Theta^2`" of
the earlier file, with `c = 1/(8 mu)`. The model floor of 4a gives the same bound with the cleaner
`c = 1/8` directly, no `mu`.

### 4d. The one open estimate: `J-MAP`

> **`J-MAP`.** Along the perturbed homoclinic channel of GMPS (the perturbed unstable manifold of
> `P_{eta0,xi0}` that returns to the parabolic infinity), the outer body's distance satisfies
> `r >= c Theta^2` for a constant `c > 0` independent of `Theta`, **uniformly in `u`, including the
> fold neighbourhood of `u = 0`**.

Why the paper's estimates do not give it, with the exact passage: the perturbed invariant manifolds
are graphs in `(u, gamma)` only on the domains (81),

    D^s_{kappa,delta} = {u in C : |Im u| < tan(beta1) Re u + 1/3 - kappa G0^{-3},  |Im u| > -tan(beta2) Re u + 1/6 - delta},

and the paper says of them: **"which do not contain `u = 0`"**; the real parts of `D^s` and `D^u`
do not intersect, and the section 7.5 extension is used precisely to compare the two manifolds
(the Melnikov difference of Theorem 4.3) on `(u, gamma)`-graphs, still away from the fold. The fold
`u = 0` is where `d r / d u = G0^2 rhat_h'(0) = 0` (the chart (71) degenerates) and where the
turning point sits — the single place a pericentre bound must be read off is the single place the
parameterization stops.

Why it is nevertheless true, in one line: at `r ~ G0^2/2 ~ Theta^2` the coupling to the inner pair
is the perturbing potential `Wtilde = O(Ltilde / r^3) = O(Theta^{-6})`, while the unperturbed radial
force in the scaled chart (equation (27), `d ŷ/ds = 1/rhat^3 - 1/rhat^2`, whose value at `rhat = 1/2`
is the `O(1)` number `4`) is `O(1)`. The turn point therefore shifts by `O(Theta^{-6})` in `rhat`,
i.e. by `O(Theta^{-1})` in `r`, far smaller than `G0^2/2 ~ Theta^2/2`. The barrier of 4b-4c gives
the same conclusion from the conserved angular momentum alone. Both are elementary; neither is an
estimate the paper states.

**Consequence for A1/A2.** `G1` and the outer angular-momentum floor 4b are proved; `G2` reduces to
`J-MAP` alone. With `J-MAP`, A1's all-time gap floor holds and A1 is as it was stated; without it,
A1 is `proved-conditional on J-MAP`. A2 ("`Q_II` is false over the reals") inherits the same single
condition. This replaces the earlier file's twin gaps ("no distance estimate" plus "the paper fails
at `u = 0`") by one bounded estimate with a proved model value and the correct scaling.

## 5. Joins made by reading, and named open steps

Joins and open steps, none checked by the program:

| Name | Content | Status |
| --- | --- | --- |
| `J-FEJMEAS` | Féjoz's positive measure is the Liouville measure on the phase-space fibre of `Pi_dot -> M x R^2`, for each fixed mass; no measure on `M` exists. | read in the source (Prop. 2.1, 3.2, 3.3); resolves `J3(a)` |
| `J-ZHAO` | Zhao Theorem 1.1 is a fixed-mass positive-measure statement on each negative energy surface. | read in the source |
| `J-FEJPLANAR` | Féjoz's planar punctured-torus statement is fixed-mass: Theorem 4.1 of JDE 175 says "for any given set of masses"; its complete proof, Theorem 3.5 of JDE 183, uses the masses to adjust, so the fixed-mass form is the announcement's. | read in the source |
| `J-MAP` | The perturbed outer-body floor `r >= c Theta^2` uniform in `u`, including `u = 0`. | **open**; A1/A2's single residual |
| `J-GMPS` | GMPS Propositions 6.4/6.5 are H1/H2 for the return map on section coordinates; Theorem 6.1 gives the hyperbolic set `X`. | read in the source |
| `J-107` | note 107 sections 1-2: the gate excludes the band and gives `E_jk < -eta W < 0`. | read; re-derived in `b4-m2-transfers-gate-from-first-principles` |
| `J-dec` | endpoint form = existential gate (`f_h` decreasing on `(0,1]`, `C` nondecreasing). | read; proved in the same file |
| `J-195` | the 195 numbers are the residual set of `data/any_start_longer.csv`; the census draw equals `any_start_map.draw`. | data join, certified by the census program |
| `J1, J2, J4` | Liouville volume and `(E,L)`; coarea off the critical set; every KAM torus is compact and collision-free. | textbook hand joins in the A4 file |

The companion program has **no `sorry`**; its 17 theorems rest only on their `given` assumptions.
`J-MAP` is an open estimate, not a `sorry` inside the program.

## 6. What this file changes, and what it does not

* **A4 is no longer conditional on `J3(a)`.** The measure space was misread; Féjoz's theorem is a
  fixed-mass phase-space statement. A4 is proved up to its textbook joins.
* **A3 is firm**: Zhao (spatial) and Féjoz (planar, Theorem 4.1 of JDE 175, whose complete proof
  is the 2002 Theorem 3.5), both fixed-mass.
* **A1/A2**: the angular-momentum floor and the closed-form model floor are proved; the all-time
  gap floor reduces to the single estimate `J-MAP`.
* **r5, r6**: r6 answered (exact, monotone predicate; 195 decided, 183 certified gate failures);
  r5 re-derived in `b4-m2-transfers-gate-from-first-principles`.
* **Not done**: `J-MAP` remains open, so A1/A2 are not firm refutations; and no rational start is
  decided. Subtree H is not touched; no old leaf is edited.

## 7. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-c1-source-gate.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-c1-source-gate.chem.py
uv run ruff check three_bodies/leaves/b4-m2-transfers-c1-source-gate.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-c1-source-gate.chem.py
```

Results:

* `chemlean`: `ok (17 theorems; resting 16 on assumptions)`, exit 0; `@main` prints
  "the note-107 gate is a monotone exact predicate on (W, L^2) and the masses".
* `--sorries`: lists **no** theorem (no `sorry`).
* `ruff check`: all checks passed; `ruff format --check`: already formatted.
* The census was run separately: `ok (15 theorems)`, "counts h=1: gate 26 on 12 starts
  (7 full, 5 part), neither 559, ungated 183, frozen 0".

`general_theorem.chem.py`, the full test suite and `--sorries` on it are left to the final judge,
by instruction.

**Strict closure: not reached.** `status = proved-conditional`, `strict_closed = false`. A3 and A4
are firm; A1 and A2 rest on the single open estimate `J-MAP`; the gate arithmetic is proved.
