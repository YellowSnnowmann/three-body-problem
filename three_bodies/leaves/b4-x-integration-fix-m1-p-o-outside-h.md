# b4-x-integration-fix-m1-p-o-outside-h

Group **x-integration**. Closes M1 outside the polar band and nodes P and O on unrefuted routes
only. Residuals `x-integration-r52..r57, r61..r72, r75..r80` (24 of the audit's 99). `r58..r60`
(M2) and `r73..r74` (o3, o4) belong to other groups and are left to them.

Program: `b4-x-integration-fix-m1-p-o-outside-h.chem.py` (32 theorems; 11 on `sorry`).
Status: **proved-conditional**. `strict_closed = false`. No node is closed.

## 0. What this pass changes, and why it is not the first attempt again

The first attempt at this leaf (same filename, 14:11) integrated the **old** leaves (`c1-*`,
`c2-m1-*`, `r2-g*`, `p1-*`, `p2-*`, `p3-*`, `o1..o8`). The **ten groups** then wrote their own
leaves at 15:20-16:44 — *after* that file. So the first attempt could not have used them. This
pass does the integration those leaves need. Its new content is a **supersession ledger** and a
**retirement ledger** over the ten groups' leaves, and the cross-node assembly that results. It is
not another inventory of the same old leaves.

Two deliverables:

**(i) Supersession.** Ten citations of the first attempt are re-carried by the ten groups' leaves:

| old carrier (first attempt) | new carrier | kind |
|---|---|---|
| c2-m1-* U/LS ("no leaf read GMPS") | `b4-m1-margin-b1/b2` | stronger: GMPS read; U mod J-CA |
| m1o circular-launch J4 rule | `b4-m1-margin-c9-circular-launch-j4-repair` | corrected: clock mode clean |
| c2-m1-b4 equal-mass H6b model | `b4-m1-margin-b7-equal-mass-splitting-h6b-h6c` | corrected: m=0 term degree 0 |
| s1/c1 per-trip drift summing | `b4-m1-margin-positive-08-global-turn-m2` | retired: margin = sup R_n |
| m1o re-entry S^-3/2 | `b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes` | proved: exponent sharp |
| m1o "no summable loss" abstract | `b4-m1-margin-c2` Part A5 | proved: sum diverges |
| p3-limit-binary R^-3 rate | `b4-p-parabolic-a7-limit-binary-exists-corrected-rate` | corrected: eps R^-3, s,A R^-3/2 |
| p3 strict-clearance hypotheses | `b4-p-parabolic-a8/a9` | proved: H_conv, H_R, H_prefix |
| r2-g8-o HN2 close-encounter | `b4-o-oscillatory-b6-hn2-compact-certificate` | corrected: width route |
| r2-g8-o "rational start in N" | `b4-o-oscillatory-a1-rational-start` + `cycle-rational-entry` | sharper: (S') |

**(ii) Retirement.** `b4-m1-margin-positive-08`'s global-turn theorem reads the common turn margin
off a single bound `sup_n R_n = D < infinity`, and its hypotheses mention no per-trip sum, no
finite switch count and no gate. So four obligations are **retired from D's path** (retired, not
solved): the K1/K4 per-trip summable loss, the K4 finite switch count, the note-107 gate, and the
188-ungated-level obligation F. The program checks the four are distinct and absent from the named
open cores (section 7).

## 1. Sources and whether read

Read in full by this agent: `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`; `B-NONH-AUDIT.md`
section 11; and the result and status sections of the ten groups' key leaves this pass integrates
(`b4-m1-margin-*`, `b4-p-parabolic-*`, `b4-o-oscillatory-*`, and the audit's group list).

Named, **not read** by this agent: Guardia-Martin-Paradela-Seara (arXiv:2207.14351, "GMPS"),
Fejoz, Herman, Pila-Wilkie, Chazy, McGehee, Alekseev, Sitnikov, Chenciner-Montgomery, FHL.
`b4-m1-margin-b1/b2` report reading GMPS from a local `pdftotext` copy; that reading is theirs, not
mine, and is carried as their named result. Nothing in this file rests on any of these sources
except as a leaf's own named `sorry`.

## 2. Joins made by reading

The program checks the shape of these; it does not check their content.

- **J1** Residual to leaf. Each row of `RESIDUALS` maps a residual to the leaf the audit and the
  indexes now name.
- **J2** "Closed" is the strict rule (no `sorry`, no read-only join, no open reduction). None of
  the 24 reaches it; the status words record this.
- **J3** Supersession and retirement are readings of the leaves; the program checks their shape
  (counts, disjointness) and the numbers they move.
- **J4** The H dependency (polar band, H16, the isosceles cone) is an interface only.

## 3. M1 outside the polar band (r52-r57)

- **r53, the structural question.** `b4-m1-margin-positive-08` proves: a common turn margin holds
  **iff** `sup_n R_n = D < infinity` iff the diameter is bounded, for all masses, planar and
  spatial, equal and unequal inner masses, the inner pair free to change, with **no gate and no
  finite switch count**. Pinch `104 B_min/441 <= u_n R_n <= B_max/(1 - b0/R_n)` and the soft
  `(2/21) c_min <= u_n R_n <= (6/5) c_max`. `S = max(S1, 6 b0, 2 b0/delta)`, `b0 = Sigma/W`. This
  **retires** c1 and K4 from D's path (section 0). Open: the per-start B/O/P decision `Q_II` and
  the finitely-given invariant certificate (node A).
- **r53, GMPS inputs.** `b4-m1-margin-b1` proves **U** (the pair-size sandwich and the far gap on
  the whole GMPS invariant set X) from GMPS's published statements **plus one open estimate**
  `J-CA/J-PAR` — the far body's floor at its closest approach `u = 0`, where GMPS Thm 4.3's graph
  does not reach. `b4-m1-margin-b2` proves **LS** from GMPS Lemma 11.1 and Prop 6.4 (and corrects
  the SEC for one fixed pair). So U/LS move from "unread" to "conditional on J-CA".
- **r53, equal masses.** `b4-m1-margin-b7` corrects the model: the `m = 0` term of `L^[1]` is
  degree 0 in z, ratio `Theta^(-3/2)..Theta^-1`, **not** `Theta^-3` (GMPS eq. (283)). H6b (a
  second-order GMPS Thm 4.3 with the linear-in-z first harmonic) and H6c remain the open estimate.
- **r54, circular launch.** `b4-m1-margin-c9` repairs J4: the clock is **mode-separated** at
  `p = 7`, `N' = 4p + 2 + 3j` gives 33 (j=1) and 36 (j=2); the summed first poles are 26, 29, 32
  in the modes `+-(p-3), +-(p-1), +-(p+1) = +-4, +-6, +-8`. Range (iii) **closes for every failing
  arc**, conditional on `J4'-mode` (the `+-2p` clock component realises the summed J at
  `lambda = 0`), `J5'`, `R1`, `J-e`. The single real knot is `J4'-mode`. The first attempt's "J4
  rule refuted, still open" is superseded.
- **r55, r56.** `b4-m1-margin-c2` proves the per-trip spin-loss exponent **3/2 sharp**,
  `c_* = (9 sqrt2/40) mu a_0^2 e_0 |s_0| / (kappa sqrt Gamma)`; proves the sum **diverges**
  (non-summable, so no uniform lower bound); proves a **symmetric zero-drift excursion exists**
  (discharging `symmetric_excursion_exists`), the carry lemma, and the non-plunge threshold
  `h^2 >= 2 M0 R_c`; and gives the excursion-energy barrier `256 < 2048` (see section 7).
- **r52, r57.** `b4-m1-margin-c1-drift-uniform-in-b` proves the drift bounds **free of the launch
  radius B** (the earlier DR exponent `sorry` is discharged), conditional on the true flow.
  `b4-m1-margin-a10` (c1-b7) gives the new dichotomy: off-plane `zeta zeta'' < 0`, so every
  excursion is one arch; unboundedness gives a monotone plume (P) or unbounded oscillation (O);
  the plume is a forced harmonic oscillator needing exact tuning (codim-1); the FHL n=1 circle
  cannot be instantiated in the M1-relevant region; the open core S5 = S7 = node O.

## 4. Node P (r61-r70)

- **r61, P1.** `b4-p-parabolic-a1-hypothesis-a-from-h16` derives Hypothesis A from the energy
  (E < 0, NOHIT, `R_p -> infinity`), **not** from H16 — fixing a relabelling. The bound pair is
  the one that stays (inner distance bounded), the far gaps grow.
- **r62, r63.** `b4-p-parabolic-a2/a3` validate the prefix (soundness and completeness);
  `a4-effective-section-constants` supplies the effective-section constants.
- **r64, P2.** Equality at the threshold **is** the stable manifold `p2-equality-is-stable-manifold`,
  conditional on H16.
- **r65, r66.** `b4-p-parabolic-b3-robustness-barrier` sharpens Theorem R to **(RES)**: no open
  ball of rational starts lies inside P (the topological core is proved).
  `b4-p-parabolic-b2-computable-separation-equivalence` proves equality is decidable **iff** a
  computable separation function exists, with a proved obstruction (Theorem O there); the dovetail
  of Step A is now proved.
- **r67, P2 ladder.** `b4-p-parabolic-c3-first-rung-explicit-remainder` proves FR1
  `|Phi(x',S) - d_4(x') S^-2| <= C_5 S^-3` with explicit rational `C_5 = D_6 + C_1 S0^{-1/2}`,
  `D_6 <= (2 K mu/m)(2 a_max)^3`; no `sorry`. The first rung descends iff `S > C_5/|d_4|`.
- **r68, r69, r70, P3.** `b4-p-parabolic-a7` gives the **exact** rates: eps at `R^-3` (the tide is
  a gradient), s and A at exactly `R^-3/2`, N at exactly `R^-1/2`; no `sorry`. `a8/a9` prove the
  periapse floor `a(1-e)`, the tail sign `-sign(G)` with
  `G = (15/2) m3 a_inf^{5/2} m^{-1/2} e_inf sqrt(1-e_inf^2) n_x n_y`, the tail exponent `R_k^-3/2`,
  and the clearance hypotheses `H_conv, H_R, H_prefix` (proved, not reduced); `rho_inf = d` iff
  `eps_inf d^2 + m d - S/2 = 0`, `d < a_inf`.

## 5. Node O (r71-r80)

- **r71, r72.** `o1-rational-peak-obstruction` and `o2-visit-peak-time-lower-bound` are hand
  proofs. o1: with `|D - R| <= r < a`, D and R share limsup and liminf; the B/E/W trichotomy
  partitions the four cases. o2: the visit-peak time lower bound, `c2 = 2 c1`, exponent 3/2.
- **r75, o6.** `o6-peaks-diverge-along-cycle` plus `real-peak-assembly`: at a turn
  `2 beta M^2 = 2M - h^2` with `0 <= h^2 <= M/2`, so `3/4 <= beta M <= 1`; the peaks diverge.
- **r79, close encounters.** `b4-o-oscillatory-b6-hn2-compact-certificate`: HN2 holds if
  `R >= rho` and `|q| <= Qb` with `rho - c Qb > d` on a cover of Q; every failure is a deep passage
  `R <= c|q|`. The positive-width route is proved; the decision on the saturated set is open.
- **r77, o7.** `b4-o-oscillatory-a1-rational-start` reduces the rational-start core to one
  statement **(S')** (a rational start at the entry of a rule set N, or a rational flow-image),
  with three no-go propositions (Prop 3.1: a Q-defined semialgebraic set need not contain a
  rational point, `x^2 + y^2 = 3`; Prop 4.1/4.2: base representation decides only the linear
  model, no transfer; Prop 5.1: measure, dimension and category are blind).
  `cycle-rational-entry` assembles from a rule set with (N1)-(N5); open core r44.
- **r76, o5.** `o5-symmetric-self-return-edge` reduces to the single statement **(E\*)** (a
  self-matching edge with an isometry, a codim-2 condition in a 4-parameter family).
- **r78, o8.** `o8-long-gap-and-tangent-histories` leaves the (UG) case and the wrong-side
  tangency open.
- **r80, machinery.** `b4-o-oscillatory-cycle-*` and `real-*` (7 leaves) plus
  `b4-o-oscillatory-c8-pi2-trichotomy` (O is Pi-2; trichotomy sharpened to (B) or (C), (C) under
  Herman) and `c10-caseii-interface` (Case I closed; A1 pinned to the GMPS object U).

## 6. The cross-node assembly

Dependencies (all by reading):

```
D -> { M1, P, O, T }
M1 -> Q_II           (margin iff bounded diameter; positive-08)
P  -> { P1 (Hyp A from energy), P2 (separation + H16), P3 (H1-H5) }
O  -> { O-assembly, O-entry (S') }
T  -> T3
```

The margin `u_* = c B_min / D_max` with the sharp `c = 104/441` (soft `2/21`), from positive-08;
`c2-m1-c4`'s H-free Theorem 2c and Theorem 3 (GMPS) give the negative-07 final assembly's
Theorem D ("no total open scheme"). The H subtree enters as three interfaces only: M1's
polar-band branch, P2's H16, and the isosceles cone in `Z_delta`. The M1-hypothesis of negative-07
excludes the polar band, so its Theorems A-D are H-free.

The cross-leaf constants reconciled by the program: `104/441 = 8/9 - 32/49` (positive-08 and M2
agree on the pinch); `2/21` soft and `6/5` soft; the J4 clock orders 33, 36 and poles 26, 29, 32;
the per-trip barrier `256 < 2048 = 8*256`, `2304 = 9*256`, `4096/3 = 2*2048/3`; the P rates
`-3 < -3/2 < -1/2` and the tail `3/2 - 3 = -3/2`; the P2 first-rung threshold `S > C_5/|d_4|`; the
O peak window `3/4 <= beta M <= 1`; the c5 regime `|L|^2 d > 2 S1^2 mu_out mu_s`; the HN2 width
`rho - c Qb > d`.

## 7. Named open cores (the program's `sorry`s)

The program rests 11 theorems on `sorry`, one per open core. `--sorries` lists them:

1. **Q_II** — which of B, O, P holds for a given exact rational start (positive-08 / negative-07 /
   c10-caseii). No rational start is decided anywhere in the repo.
2. **node A** — a finitely-given **non-open** invariant certificate J for the bounded branch
   (negative-07 / c2-m1-c4; by Thm 3 no open-in-start certificate works near GMPS).
3. **U** — the far-body floor at the closest approach `u = 0` (J-CA / J-PAR, GMPS Thm 4.3 at u=0),
   which would make U unconditional.
4. **H6b / H6c** — the equal-mass second-order splitting and the `Theta^-3` ring modulation.
5. **J4'-mode** — the `+-2p` clock component separates from the summed J at `lambda = 0`.
6. **H16** — note 16 (d), (e): existence, continuity and uniqueness of `v*`.
7. **computability of Delta** — a computable separation function for Sigma (b2 / J6).
8. **c5** — the spin floor in the complement regime `|L|^2 d <= 2 S1^2 mu_out mu_s`.
9. **HN2** — `min_Q (R - c Qb)` from the validated flow, plus the deep-band dynamical join.
10. **O entry (S')** — a rule set N whose entry is a rational start or a rational flow-image.
11. **O3 (E\*)** — the edge of o5, and the o8 (UG) / wrong-side-tangency cases.

The barrier fences checked beside each (in the program): `275/686 <= 1` (node A); `c1 <= c2`
positive (U); `3/2 > 1` (H6b); `2p = 14` (J4'); the speed window `3/sqrt S - 1/sqrt S = 2/sqrt S > 0`
(H16); `decidable iff computable` (Delta); `1/10 > 0` (c5); the codimension count `(n-1)+1 >= n`
(HN2); `(S')` is the rational-entry statement; `{E*, o8-UG, o8-tangency}` are distinct.

## 8. Refuted routes used nowhere

`planar-slow-reduction`, `moser-herman-trap`, `adiabatic-energy-defect`, `leg-as-secular-flow`,
`J4-rule-as-stated`, `grid-route-to-R`, `per-trip-loss-S^-2`, `m2-frozen-Case-II`,
`t3-zero-measure-as-posed`, `U-as-read-unread-gmps`. The program checks none is among the used
routes (`global-turn-margin-eq-diameter`, `drift-uniform-in-B`, `J4-prime-clock-mode`,
`exact-P3-rates`, `width-route-to-HN2`, `rational-entry-S-prime`).

## 9. What the program proves

Exact arithmetic only; no float. Theorems 1-21 are unconditional checks: the residual map is
exactly the assigned 24; no covered residual is an unconditional closure; the supersession ledger
has 10 distinct carriers and 5 change-kinds; the four retirements are distinct and absent from the
open cores; the margin is a function of the radius bound alone; the pinch constants agree; the J4
clock orders and poles; the per-trip barrier constants; the 3/2 exponent; the drift free of B; the
P1 energy bound; the P3 rate ordering and tail sign; the P2 first-rung threshold; the O1
trichotomy; the O6 window; the c5 regime; the HN2 width; the cross-node DAG; the refuted routes;
the H interface. Theorems 22-32 rest on the 11 named `sorry`s of section 7. **No theorem in this
program closes M1, P or O.** The program proves the cross-node consistency the separate leaves
must agree on; it does not prove any leaf.

## 10. Checks run

```
$ uv run chemlean three_bodies/leaves/b4-x-integration-fix-m1-p-o-outside-h.chem.py
residuals covered: 24 of the task's 24 (r52-r57, r61-r72, r75-r80)
supersession: 10 citations re-carried by the ten groups' leaves
retired from D's path: summable-loss, switch-count, gate, 188-level F
M1: margin iff diameter; drags Q_II and node A (open)
P: rates -3/-3/2/-1/2; P2 first rung S>6; P3 floor a(1-e)
O: peaks 3/4<=betaM<=1; HN2 width route; entry (S') open
none of the 24 residuals is an unconditional closure
three_bodies/leaves/b4-x-integration-fix-m1-p-o-outside-h.chem.py: not finished (32 theorems; resting 11 on sorry)

$ uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-m1-p-o-outside-h.chem.py
... not finished (32 theorems; resting 11 on sorry)
  to show: Q_II ...  (11 named gaps, section 7)

$ uv run ruff check <file>          -> All checks passed!
$ uv run ruff format --check <file> -> 1 file already formatted
```

Two theorems were false on first run and were fixed by finding what was wrong, not by bending:
`the_j4_clock_orders_are_33_and_36` (the partner-pole index was `3(j+1)`, giving 29,32,35; the
pole set is `2p + 9 + 3j` = 26,29,32) and `the_p3_limit_rates_...` (a `-3 < -3` typo for the
ordering `-3 < -3/2 < -1/2`).

## 11. Verdict

M1 outside the polar band, and nodes P and O, are **proved-conditional**, not closed. The
integration's new content is the supersession ledger (10 citations re-carried) and the retirement
ledger (4 obligations retired from D's path by positive-08), plus the cross-node constant
reconciliation. Every leaf this integration cites carries its own named `sorry`; each is kept open
and mapped to its residual above. No node is closed; `strict_closed = false`. The strict-closure
rule needs a second-agent sound check with no `sorry`, no read-only join, no open reduction and no
missing case; none of the 24 residuals meets it.
