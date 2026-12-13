# CORE-H-k6-herman: strict judge verdict

Judge of the core **k6-herman** (nodes H43/H44 of [LEAF_B.md](../../LEAF_B.md)). This file reads the
round-4 `h4-k6-herman-*` leaves, their round-3/round-2 dependencies, and the notes they cite; it runs
`chemlean` and `--sorries` on the leaves; and it decides whether their conjunction closes the core under
the strict rule. It does not trust the workflow JSON. It writes only itself.

## 1. The exact original obligation

From the **exact section return map** of the polar problem, written in the normal-form chart
`F(lambda,r) = (lambda + gamma0 + r, r + phi(lambda,r))` on `A_1 = T x [-1,1]` (note 184 sec 3;
[h43-herman-normal-form](h43-herman-normal-form.md)), the core asserts:

> there is an essential `F`-invariant graph `C_psi = {(lambda, psi(lambda))}` whose lift
> `Gamma = Phi(C_psi)` to the invariant surface `M` is a `C^2` embedded essential `P`-invariant circle
> in the 6-D section `(lambda,t,z)`, lying in the open shrinking band `(2d,5d)` with `t`-oscillation
> `O(p^3)`, separating the two ends of the band on `M`, so a safe orbit cannot cross the band.

The task splits this into six requirements, all open under the strict rule:
(1) an invariant-curve theorem from a genuinely **read** source; (2) the constants
`(c1,C2) = (5, 0.154)` with threshold `5 Gamma^2 = 5/16` at `Gamma = 1/4`; (3) `C^4` (in fact `C^5`)
estimates for `phi` through the h43 chart; (4) flux zero and the essential-circle intersection property
on the band; (5) `d`-uniformity of the graph construction down to `d = exp(-a/p^3)`; (6) transport to
the exact return map with `d`-free constants.

**Strict closure** means a second agent checked the whole argument sound, with no `sorry`, no join made
only by reading, no open reduction and no missing case.

## 2. Verdict

**closed = false.** The conjunction of the round-4 leaves does **not** close the core.

- Requirement (1) is not met: the invariant-curve theorem rests on an **unread** source. The Herman
  route reads Asterisque 144 VII.10.3, 9.3-9.6, 11.8-11.9 and Publ. IHES 49 IX.5.1 down to one unread
  floor (the **Annexe A.2**, the local Arnold-Moser conjugacy, plus Denjoy quoted); the alternative
  Rüssmann engine's two sources were **not obtained**. Reading a proof is itself a read join, so even
  that would not close it.
- Requirements (4), (5), (6) rest on open reductions: the `d`-uniform graph `S4(EXCL)` is open on the
  physical input `ROWS`; flux zero is open on the density comparability `FZQ`; the transport is open on
  `E2` (`=S4(EXCL)`) and `BUD`.
- The barrier endpoint reaches `exp(-a/p^3)` only on the read-only collar route; on the Banach route
  its `d`-uniformity needs the open k2 obligation `H6` (`d_lambda h` small).
- Only **one** of the 28 leaf programs is `ok` (no `sorry`): `output-graph-invariance`. Every other
  rests on named `sorry`. No second agent has checked any whole k6 argument. This matches H-ROUND3:
  "none of k1 to k9 is closed", and the k6 row "Herman's proof not read; 29/80 not licensed".

Conditional progress is not closure. The honest status is the same as H-ROUND3 k6: **not closed**, with
the constant dispute settled, the invariance step proved as an implication, and every statement about
the real map conditional.

## 3. The leaves, and what each supplies

| Leaf | Status | What it supplies |
|---|---|---|
| lambda-free-existence | proved-conditional | existence of the translated graph, `(5,0.154)`/`5/16`, on six read joins |
| moser-complete-proof | proved-conditional | reduction to Theorem M (Rüssmann); proof not read |
| read-10-3-conjugacy | proved-conditional | printed proof of 10.3 read; input localised to LOCAL |
| read-9-3-9-6-c1 | proved-conditional | `C1` in formulas (14)/(15); (14) lambda-free |
| read-11-8-11-9-pair | conditional | chain 11.8/11.9 re-derived; `(5,0.154)` certified |
| read-publ-ihes-ix-ii | proved-conditional | IX.5.1 read to the unread Annexe A.2 |
| read-russmann-finite-smooth | proved-conditional | 103-104 IV.5.4 proof read; Rüssmann sources unobtainable |
| constant-type-to-diophantine | proved-conditional | dictionary + golden Markoff `g0`; theorem T read |
| c5-to-holder-reduction | proved-conditional | `C^5` inside `C^{4+beta}`/`C^{3+beta}`; graph input open |
| seminorm-and-embedding | proved-conditional | `F` a `C^4` embedding; seminorm read from p.174 |
| uniqueness-of-mu-psi | **gap** | end-preservation false as stated; needs Schoenflies join |
| essential-graph-output | proved-conditional | engine output `=>` invariant graph; sharp (toy) |
| output-graph-invariance | proved-conditional | `mu = 0` from exactness on one loop; **no sorry** |
| exactness-to-generating-function | proved-conditional | exactness `=>` `S(x,X)`; 8 named sorries |
| geometric-exactness | proved-conditional | `Phi^*theta - theta = dW`; joins |
| fiber-darboux | proved-conditional | flat Darboux chart `dy^dlambda` |
| standard-twist-estimates | proved-conditional | twist value/sign; needs FZQ, RD5, SUP_lam |
| darboux-smallness / darboux-transport | reduced | `p0` assembly; open reductions |
| transport-d-free-constants | **reduced** | transport proved given `S,R,E1,E2,BUD`; E2,BUD open |
| uniform-exact-transport | **reduced** | oscillation `O(p^3 d^{5/2})`; `R1'-R3'`, `E1'-E2'` open |
| d-uniform-graph-s4excl | proved-conditional | `S4(EXCL)`; open on `ROWS, CT, J-GRAPH, IPOLE` |
| scaled-c4-budget | proved-conditional | the `C^4` budget; `SUP_lam` input |
| flux-zero-d-uniform | proved-conditional | flux zero; open on `FZQ` |
| intersection-topology-complete | proved-conditional | intersection property; 8 standard facts |
| barrier-endpoint-on-surface | proved-conditional | barrier; `(B)` needs open `H6` |
| direct-band-separation | proved-conditional | band-local separation; confinement join |
| i2-twist-error-decision | proved-conditional | centred twist error `O(p^4)`, no `1/W` pole |

## 4. Strategy 1: certify Herman's lambda-free existence by reading Asterisque 144

**Outcome: the existence half is a conditional implication, not a read theorem.**

`lambda-free-existence` proves: for `phi` of class `C^4` with `||phi||_{C^4} <= 5 Gamma^2`, there are
`mu` and `psi in W^{3,2}(T)` with the translated-graph equation
`F(theta,psi(theta)) = (f(theta), psi o f(theta) + mu)` and `||psi||_{W^{3,2}} <= 0.154 Gamma^{-1} ||phi||`.
The proof is a transcription of Herman's printed 11.3 with formula **9.4 (14)** (lambda free). It rests
on **six named read joins**: S1 (rotation-number shift), S2 (10.3), S3 (10.6), S4 (Schauder-Tychonoff),
S5 (the source proof of 11.3), S6 (norm convention). The round-4 read leaves attack S1-S3 and S5:

- `read-10-3-conjugacy` reads the printed proof of 10.3 (pp.163-167) as page images and localises the
  global [H,IX] input to **LOCAL** (a small `C^inf` perturbation of a Diophantine rotation is
  `C^inf`-conjugate), which is the one deep residual; it is strictly weaker than [H,IX] IX.5.1 and
  cannot be removed by bookkeeping (the linearised operator loses a derivative).
- `read-9-3-9-6-c1` re-derives 8.2-9.7 and confirms **(14) is lambda-free** and **(15) needs `lambda=1`**;
  it leaves four standard-analysis sorries and printed line (19) transcribed.
- `read-11-8-11-9-pair` re-derives 11.8/11.9 term by term and certifies `(c,C2)=(5,0.154)` at
  `(x,v)=(0.77,5)`, `gamma=(3-sqrt5)/2`; its three sorries are the 11.8 inputs, the 11.9/Schauder output
  and monotone substitution.
- `read-publ-ihes-ix-ii` reads IX.5.1 and Corollaire 5.2 down to the **Annexe A.2**, the one unread
  source on which the regularity (not the existence of a conjugating homeomorphism) rests; Denjoy is
  quoted.

So the existence half is read to a single unread floor (the Annexe), and every step is a read join.
Under the strict rule this is not a read theorem.

**Constants.** The requested `(5.8, 0.081)` with threshold `29/80` is **not licensed**: row A.2 of
Herman's table 11.11 is computed with formula **(15)**, which needs `lambda = 1` at *every* `psi_1` of
the Schauder set `K_x`; for `phi = 0` and non-constant `psi_1`, `lambda < 1` strictly, so (15) is
unavailable off an invariant graph (statement **L**, false as a general claim). The licensed pair is
`(5, 0.154)` at threshold `5/16` (`5/16 < 29/80`, so the lambda-free threshold is the *stronger* demand).
`29/80` is open only if L is proved. This refutation is carried to the parent H4/H43.

## 5. Strategy 2: the independent finite-smoothness engine (Rüssmann)

**Outcome: not independent; the sources are unobtainable.**

`moser-complete-proof` reduces the lemma to **Theorem M** (Rüssmann 1970 `C^{4+beta}`; Rüssmann-Herman
1983 `C^{3+beta}`): an exact area-preserving twist map with a `C^{k}` displacement small enough has an
essential invariant `C^2` graph. Reductions A-D (the map is exact twist; `C^5` inside `C^{4+beta}`;
constant type is Diophantine; exactness gives a generating function) are shown. But Theorem M's proof
is a named `sorry`: the Newton/quadratic scheme and the small-divisor estimates are **not** re-derived,
and `read-russmann-finite-smooth` confirms the two Rüssmann sources are **not obtained** (not
digitized), so the independent engine is unavailable. `constant-type-to-diophantine` proves the
dictionary and the golden Markoff constant `g0 = (3-sqrt5)/2` (attained at `q=p=1`), but its own theorem
T is read only. Choosing this route trades one read `sorry` (Herman) for another (Moser-Rüssmann); it
does not reduce the read-gap count to zero.

## 6. Strategy 3: the symplectic completion (flux zero, intersection, transport, barrier)

**Outcome: reduced, with the physical input open.**

- **Transport.** `transport-d-free-constants` and `uniform-exact-transport` prove `Gamma = Phi(C_psi)`
  is a `C^2` embedded essential `P`-invariant circle in the section, in the acting chart `(3.3, 3.7)`
  (i.e. `t in (3.3d, 3.7d) subset (2d,5d)`), rotation number `n + gamma0 = gamma0 (mod 1)`, and the
  sharpened oscillation `osc t <= C d nu = C p^3 d^{5/2}` with `C = (4/3)G^{-1}5^{5/2}` absolute. This
  is proved **given** the readings `S, R, E1, E2, BUD`. `E2` (the `d`-uniform graph) and `BUD` (RD5 and
  SUP_lam) are the shared open analytic core.
- **`d`-uniformity (`S4(EXCL)`).** `d-uniform-graph-s4excl` proves the graph half and `SUP_lam` given
  `ROWS`, `CT`, `J-GRAPH`, `IPOLE`. It fixes a genuine `p`/`eps` conflation: the graph threshold is
  `b0 > a(B+12+N_av)`, not `b0 > a(B+12)`; note 185's single cutoff `a(B+J+10) < b0` covers it because
  `J` is free above a finite bound (take `J >= N_av+2`). The one open physical input is **`ROWS`**.
- **Flux zero.** `flux-zero-d-uniform` proves `c(G;C)=0` for `p <= p0 = (s/2)^{1/3}` (free of `d`) on
  the whole exponential range, given the density comparability **FZQ** (`0 < 1+e <= 2`), which is
  exactly the `d`-free `O(p^2)` `lambda`-flatness of the graph (`S4(EXCL)` via `ROWS`) and of the
  section (`CH-lambda/FT`). The drift clause `RD5sup` is discharged from note 185 sec 3.
- **Intersection property.** `intersection-topology-complete` proves it (given (R),(F),(i),(ii),(iii))
  from eight named standard facts (Sard-1, TR, IFT, C1M, mod2, smoothing, Green, REG), read through
  r3-k8/r3-k6-topology-sources, not re-derived.
- **Barrier.** `barrier-endpoint-on-surface` proves `Gamma` is a continuous graph over the whole circle
  (`H-graph`) and separates `M` into two sides preserved by `f_h`, from `H-graph` and the map-side
  input `(B)`; `H-N2` is shown unnecessary and false for the natural extension. The `T`-row of `(B)` is
  `d`-free in the centred chart; the genuine obstruction is the **`lambda`-row**
  `d_lambda b_lambda = d_z omega * d_lambda h = O(p d^{-3/2})`, which is not `O(p^9)` at the floor, so
  `(B)` needs the open k2 obligation `H6`.

## 7. The one sorry-free argument (the invariance step)

`output-graph-invariance` is the only k6 program that reports `ok` (7 theorems, no `sorry`). Given the
lambda-free existence theorem **EXIST** (translated graph) and **EXACT** (exactness of the reduced
return on loops of the working band), it shows by a difference of two line integrals and one sign:

    c(F; C_psi) = mu * I,   I = int_0^1 int_0^1 a(lambda, psi(lambda) - sigma mu) dsigma dlambda > 0,
    so   mu = 0   and   f(C_psi) = C_psi.

This removes the round-3 all-circles intersection/WIND/Stokes machinery from the invariance step: only
the one output loop is used. But EXIST and EXACT are joins made only by reading, so it is an
unconditional implication from named hypotheses, not an unconditional result about the real map.

## 8. Refutations and their parent consequences

1. **`29/80` and `(5.8, 0.081)` are not licensed.** Row A.2 needs `lambda = 1` on all of `K_x`
   (statement L), false off an invariant graph. Parent H4/H43 must cite threshold **`5/16`** with
   `(5, 0.154)`; `29/80` only if L is proved. Not a weakening (`5/16 < 29/80`).
2. **The physical `t_B` chart is vacuous for `d < p^4 theta_m/12`.** The centred twist error is
   `O(p^4)` (not `O(p^4/d)`); the `O(p^4/d)` is the physical chart, attained only for `d >= C p^4` and
   disjoint from the H6 band. The p0 ledger, contract C0/REM_C8, TWIST-ERR and h64 must be re-based on
   the centred `j`-chart, not relabelled.
3. **The toy map kills every constant-only route.** `F(theta,r) = (theta + alpha + r, r + eps)`,
   `eps > 0`, is area-preserving (`det = 1`), twist-exactly-one, has `T x {0}` as a translated
   essential graph with shift `eps`, and has **no** invariant essential curve (orbits drift `eps` a
   step). It satisfies (R),(F),(i),(iii) but not (ii): smallness plus exactness alone never gives the
   barrier, so the flux/intersection input is indispensable.
4. **`H-N2` is false for the natural extension.** Note 184 makes `t` constant outside the band, so
   `r_T = 0` and the chart is not injective there. It is not needed (the circle is already a graph in
   the acting chart), so the parent H4/H5 is not blocked by it.
5. **The `lambda`-row obstruction, carried to H6.** `(B)`'s `d`-uniformity is not a chart artefact; it
   needs `d_lambda h` small (`H6`, conditional on `CH-H`). Without `H6` the Banach route gives the
   barrier only for `d >= p^{2/3}`; the barrier reaches `exp(-a/p^3)` on the collar route (read-only
   Jordan/Schoenflies/invariance-of-domain), not on the Banach route.
6. **`uniqueness-of-mu-psi` is a gap.** The end-preservation of a twist-form `C^1` cylinder map is
   *not* implied by "homotopic to the identity" (the counterexample `(theta+alpha+r, -r)` is
   orientation-reversing, `det = -1`); end-preservation for 11.3 needs the Schoenflies/collar join. The
   leaf is corrected, but uniqueness is not needed by the lambda-free route, so this does not block the
   core.

## 9. Verified unconditional results

Machine-checked with no `sorry`, or exact scalar arithmetic (all 28 programs exit 0, no false theorem):

- The flux argument of `output-graph-invariance`: `c(F;C_psi) = mu*I`, `I > 0`, hence `mu = 0` (7
  theorems, no sorry). Unconditional as an implication from EXIST, EXACT, DENSITY.
- The constants: `C2 = 0.1533896903 < 0.154`, `x/C2 >= 5`, threshold `5/16`, graph bound `0.1925`,
  `sup|psi| < 0.0023`; the split budget `5/32 + 5/32 -> 5/16`; the two-scaling identity
  `nu = (p eps)^{3/2}`; the graph threshold `b0 > a(B+12+N_av)` and its covering by note 185's cutoff
  with `J >= N_av+2` (with the counterexample against the old `b0 > a(B+12)`); the oscillation
  constant `C = (4/3)G^{-1}5^{5/2}`; the flux bound `|c| <= 4 pi p^2 d` and `p0 = (s/2)^{1/3}`; the
  FZQ equivalence `1+e <= 2 iff Omega_w(v_l,v_t) >= -2 pi p^2`; the I2 pivot.
- The constant-type dictionary, the golden Markoff constant `g0 = (3-sqrt5)/2`, and `C^5` inside
  `C^{4+beta}`/`C^{3+beta}` with constant `2`.
- The sharpness obstruction (the toy has no invariant curve).

None of these is an unconditional statement about the real three-body return map; each is an implication
from named read hypotheses or a scalar identity.

## 10. Remaining blockers (mathematical)

1. **The invariant-curve theorem is not from a read source.** The Herman route reads to the unread
   **Annexe A.2** (plus Denjoy quoted); the Rüssmann sources are unobtainable. Under the strict rule a
   read proof is itself a read join, so requirement (1) is not met.
2. **`ROWS`.** The leading divided return field of note 183 (2) — the sole open physical input of
   `S4(EXCL)`, the `d`-uniform graph (H6's weakest link), and (through it) of the transport `E2` and
   the density `FZQ`. Read, not derived; the checking program in the k2 sibling fails.
3. **`FZQ`.** The `d`-free density comparability `0 < 1+e <= 2`, equivalently the `d`-free `O(p^2)`
   `lambda`-flatness of the graph (via `ROWS`) **and** of the section (`CH-lambda/FT`); both open. Note
   184 sec 3's `C^8/C^4` estimates cannot give it (the constant is `O_d`).
4. **`BUD` and `E2`.** RD5/`SUP_lam` and the `d`-uniform `C^5` graph; the shared open analytic core of
   the transport.
5. **`H6`.** The `lambda`-row `d_lambda h` small, so `(B)` is `d`-uniform; open, conditional on `CH-H`.
6. **No second-agent check** of any whole k6 argument, and only one sorry-free program.

## 11. One precise highest-value next step

**Prove `ROWS`: derive the leading divided return field of note 183 (2),
`(2 u2 + w Y1/4, 3 u1, v, Lambda X Y1)`, `Lambda = (15 - 35 nu + w^2)/32 > 0`, together with its
differentiated corrections, from the explicit Hamiltonian (the two Legendre inner means and the
averaged torque), so the normal-form data are proved rather than read.**

Why this step: `ROWS` is the **sole physical input** of `S4(EXCL)` (the `d`-uniform graph,
`h4-k6-herman-d-uniform-graph-s4excl`, H6's weakest link) and, through it, of the transport input `E2`
and of the density comparability `FZQ` (which decides flux zero and the intersection property). It is a
**finite, explicit, checkable** computation — the leading field of the divided return — not an analytic
continuation or a ~40-page literature proof, and it is currently only "read" from note 183 with the
sibling program that is meant to check it failing. Doing it, and repairing the checking program, clears
the single largest read join in the `d`-uniformity half.

It is **not** by itself sufficient: the co-equal blocker is requirement (1), the unread invariant-curve
theorem. `ROWS` should be paired with settling the existence half — either opening the **Annexe A.2**
(local Arnold-Moser conjugacy) or carrying out `read-publ-ihes-ix-ii` Part D's Annexe-free route, or
obtaining a complete Rüssmann proof. Until both `ROWS` and a read existence source are settled, and the
whole chain gets an independent second-agent check, the core stays **not closed**.

## 12. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` (branch `h-polar-leaves`):

- `uv run chemlean` on all 28 `h4-k6-herman-*.chem.py`: **all exit 0**, no false theorem. 27 report
  `not finished (... resting N on sorry ...)`; **only `h4-k6-herman-output-graph-invariance.chem.py`
  is `ok`** (7 theorems; 2 on assumptions, no sorry).
- `uv run chemlean --sorries` on the central leaves confirms their named open inputs:
  `lambda-free-existence` (S1-S6), `moser-complete-proof` (Theorem M, dictionary, generating function),
  `read-10-3-conjugacy` (LOCAL, R3, Rellich), `uniqueness-of-mu-psi` (Denjoy),
  `essential-graph-output` (engine S, intersection J, shift M),
  `transport-d-free-constants` (S, E1, E2, BUD, CT), `d-uniform-graph-s4excl` (ROWS, CT, J-GRAPH,
  IPOLE, EXP), `flux-zero-d-uniform` (quantisation, density bound),
  `intersection-topology-complete` (8 standard facts), `barrier-endpoint-on-surface` (4 topology
  statements, proved in words).
- Representative exact outputs: `lambda-free-existence` prints `threshold 5 Gamma^2 = 5/16`,
  `C2 < 77/500` (chain `0.1533896903 +- 3.4e-12`), `graph sup bound < 11/4800`;
  `read-10-3-conjugacy` prints `c1/r = 9.662819993 +- 2.3e-10`, `r(golden) = 1.220046282`;
  `barrier-endpoint-on-surface` prints the `T`-row d-free (`c p^9`) and the `lambda`-row obstruction
  `O(p d^{-3/2})`.
- Read for this verdict: `LEAF_B.md` H/H6/H7, `H-README.md`, `H-ROUND3.md`, the 28 k6 leaves, and the
  cited r3/r2 dependencies (`r3-k6-herman-constants-rewrite`, `r3-k6-herman-theorem-hypothesis-lambda-mu`,
  `r2-g4-herman-second-source`, `r3-k6-herman-intersection-property-on-band`, `r3-k8-topology-*`,
  `h43-herman-hypotheses-and-separation`).
- **Not** run (the final judge's checks): full-repo `ruff`, `pytest`, and `--sorries` on
  `general_theorem.chem.py`. No float run is used as proof. Only this file was written; no round-1/2/3
  leaf, chemlean, or other worktree was touched; nothing was committed.
