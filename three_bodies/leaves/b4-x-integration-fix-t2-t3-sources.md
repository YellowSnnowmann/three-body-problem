# b4-x-integration-fix-t2-t3-sources: the source and T2/T3 residuals, corrected and named

Group **x-integration** of the non-H fleet, second fix pass. It takes the residuals the
initial strategies left with a sourced or effective dependency and does one of three things:
closes what the claim allows (a finite core), corrects a claim that does not survive reading,
or names the exact open step as a `sorry`. The inventory residual IDs are

**r73** (o3, the Sitnikov shift), **r74** (o4, the note-39 Lam constants), **r83** (T2 dovetail),
**r84** (T2 finite check / L5'), **r85** (T3 necessity), **r86** (T3 coverage),
**r87** (T3 hardness-or-collapse), **r88** (GMPS U and LS), **r89** (note 16 / H16),
**r90** (note 179 / Fejoz / Zhao), **r91** (BFM / Herman / Pila-Wilkie / Julliard-Tosel /
Moeckel / Meyer / Chazy), **r92** (notes 23-26 and 39).

Program: [b4-x-integration-fix-t2-t3-sources.chem.py](b4-x-integration-fix-t2-t3-sources.chem.py)
(23 theorems; 14 rest on nothing but their own numbers, 9 on a named `sorry`).

**Status: reduced. `strict_closed = false`.** The finite cores of T2 and T3 are checked. The
source residuals are **read or named**, never left resting on a quoted paper. Two claims of the
previous pass are **corrected** (section 1): the GMPS constants it asserted are not in GMPS, and
the note-39 constant is not the shape a known effectivity theorem needs. No theorem is weakened,
no case dropped, no refutation treated as closure. No rational start is decided. No H theorem is
assumed.

## 0. What I read, and what was only named

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` | **read** |
| Sibling x-integration leaves: `gmps-sources`, `source-h16`, `source-fejoz-zhao`, `source-library`, `source-halting`, `effective-t2-t3`, `t3-alternative`, `t3-hardness`, `verifier-ledger`, `o-node` | **read** |
| Base leaves: `t2-dovetail-semidecision`, `t2-finite-checkability-of-witnesses`, `t3-necessary-semidecidability`, `r2-g9-t3-coverage-reduction`, `r2-g9-t3-effective-thresholds`, `r2-g9-t3-hardness-or-collapse`, `o3-sitnikov-prototype-model`, `o4-derivative-or-sign-test-checkable`, `r2-g8-o-n39-explicit-const` | **read** |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351, local copy `/home/ubuntu/gmps-src/gmps.txt` | **statements read**: Thm 4.3 (36)-(41) and its parameterization; Prop 4.2; Thm 5.2; Thm 5.4 and the sections (57), the normal form (55); Prop 6.4/6.5 (cited). Internal proofs of §§7-12 and Appendices A-C **not read**. |
| note 16 (`16-b-radial-graph.md`), note 39 (`39-b-reentry.md` §§1-2), note 179 (`179-b-axis-trace.md` §§1-2) | **read** |
| notes 23, 24, 25, 26 | **top sections read**; not re-derived |
| Fejoz 2002/2001; Zhao (CPAM); BFM Cor 2.11; Herman ICM 1998; Pila-Wilkie; Julliard-Tosel; Moeckel; Meyer; Chazy 1922; Sitnikov 1960; Alekseev 1968-69; Moser 1973; McGehee 1973 | **not read by me**; named `sorry`s (read as text only inside `source-library` / `source-fejoz-zhao`, whose proofs are unread there too) |

Nothing in this leaf rests on a source only quoted. No float run is used for any claim.

## 1. What this pass adds, and the two corrections

The previous pass on this stem reached the same residuals and named them. This pass does not
repeat it. It (a) reads the GMPS text and finds the previous pass's GMPS arithmetic is **not the
paper's**, (b) reads note 39 and decides the shape question the effective-thresholds leaf left
open, and (c) integrates the effective-thresholds theorem into the T3 fork, which changes what
blocks the collapse horn.

**Correction 1 (r88): the GMPS constants `27/64`, `125/64` are not in GMPS.** The previous
program's `the_gmps_pair_sandwich_constants`, `the_gmps_nearest_pair_threshold` and
`the_pair_eccentricity_is_small` presented `c1 = 27/64`, `c2 = 125/64` and a threshold as facts
extracted from GMPS. They are not. They follow from the **unstated** hypotheses `e <= 1/4` and
`L/L0 in [3/4, 5/4]`; GMPS states only `L0 in [1/2, 2]` (fixed), and its section is **local**
(Theorem 5.4: `C rho < 3/5`, `0 < rho < 1`, `0 < a <= rho`, `0 < delta < a/2`, with `C`, `rho`
**existential**). So no numeric annulus and no numeric `Theta_U` follow. The arithmetic is kept
here only as the **conditional** it is (`the_pair_distance_bound_needs_an_unstated_L_range`), and
the section-radius fact is checked as existential (`the_gmps_section_radius_is_existential`). The
sibling `gmps-sources` reached the same conclusion (its `c1 = 1/8`, `c2 = 4` are a different
conditional, from `L in [L0/2, 3L0/2]`, `e <= 1/2`). **Neither numeric pair is GMPS**; the two
readings conflict, and this leaf records the conflict rather than picking one as the paper's.

**Correction 2 (r74, r92): the note-39 constant is not an explicit sup.** The effective-thresholds
leaf left sub-lemma `note39-shape` open: "read note 39 estimate 1 and decide whether its constant
is the sup of an explicit expression on a box; if so H-LAM falls to Theorem 5." Read, the answer
is **no**. Note 39 estimate 1 says the map `(E,x,w,theta) -> (E,beta,Z,theta)` "differs from
`(E,1-x^2/2,w,theta)` by `O(S^(-1/2))` in `C^1`", and the proof of that difference (its section 2)
bounds it by a **sum of terms**, each carrying a constant from note 38 (`|lambda| <= C r^(3/2)`,
`|lambda'| <= C`, the cutoff constant, `L`, `M`, ...). None of those constants is given a value.
So the resulting constant is a composite of unwritten bounds, **not** the sup of one closed-form
expression in `+ - * / x^2 sqrt` over a rational box, which is exactly what the effective-thresholds
Theorem 5 needs. Hence Theorem 5 does **not** make H-LAM effective: H-LAM is blocked by note 38's
constants being unwritten, a concrete and prior obstruction. The `2^171` integer remains
computability, not usability.

**What is unchanged and kept.** The T2/T3 finite cores (section 4) are correct and are re-checked
here, with a wider dovetail table. The H16 review, the per-fixed-mass correction (r90) and the
source naming (r91) are kept (sections 3, 5). The coverage inventory (section 6) is kept.

## 2. r88. GMPS U and LS: uniform, but with no numbers

**U (uniform control).** For every orbit of the horseshoe `X` and every real `t`, the pair
separation `|q(t)|` stays in a fixed annulus and the far body satisfies `|Q(t)| >= 2|q(t)|`. This
is a genuine consequence of GMPS, uniform in `t` and in the symbol, with **no** non-uniform step.
The grounded ingredients, all read:

* GMPS (10), (15): with `Gamma = L - N`, `e^2 = 1 - Gamma^2/L^2`, so `e^2 L^2 = N(2L-N)`; with
  `0 <= N <= 2L` and `L >= 1/2`, `e^2 <= 4N`. Checked in exact arithmetic
  (`the_pair_eccentricity_identity`, `the_pair_eccentricity_is_small`).
* GMPS §5.1: on the section, with `x = a + p`, `y = a - p`, `x^2 - y^2 = 4 a p`, so
  `L = L0 + (1/(2 nu))(x^2 - y^2) + O2 = L0 + O(a p / nu)`. Checked
  (`the_section_normal_form_gives_x2_minus_y2`).
* GMPS Thm 4.3 (36): the manifold parameterizations satisfy `|Y*| <= Theta^-3`,
  `|Lambda*| <= C Theta^-6`, `|alpha*| <= Theta^-3`, `|beta*| <= C Theta^-3 ln Theta`, on the
  `(u, gamma)`-domain `(u1, u2) x T`; and (40), (41) for the difference and its derivatives.
* GMPS Thm 5.4: the local Poincaré map `Psi_loc : Lambda^-_{a,delta} -> Lambda^+_{a,delta^{1-Ca}}`
  is well defined for `C rho < 3/5`, `0 < rho < 1`, `a <= rho`, `delta < a/2` (existential `C`, `rho`).
* GMPS Prop 6.4/6.5: `sup_n Lip h^+_{2,n} < infinity` and the cone constants, **uniform in `n`**.

**The two joins that are not machine-checkable, named as one `sorry`
(`gmps_uniform_control_and_symbol_size`).** (i) **J-leg**: GMPS states its estimates at the
returns and along the manifold graphs, not for **all real `t`**; the passage from the return data
to an all-`t` statement is a reading. (ii) the **LS strip conjugacy**: carrying a symbol `omega_n`
to the `k`-th return uses the strip structure of GMPS §6/§12, read, not machine-checkable.

**LS (large symbol => far excursion).** There are increasing `r_-, r_+ : N -> (0,inf)` with
`r_-(n) -> inf` and the `n`-th apocentre in `[r_-(omega_n), r_+(omega_n)]`. This follows from
Thm 5.4 (strips `H_n -> {p=0}`), Prop 6.4 (`h^+_{1,n} -> 0` uniformly), and the apocentre tending
to infinity at the tip of `W^u`. Same named `sorry`.

**What blocks the parent.** Every GMPS threshold is **existential** (`Theta* >> 1`, `rho_*`,
`kappa_0`, `C(i,j,k)`); `Theta_U` is not a number, so no exact rational start is decided. This is
an effectiveness obstruction, not a failure of uniformity. GMPS also require `m0 != m1` (the
octupole `N3` is proportional to `m1 - m0`), so the equal-mass interface is outside the regime.

## 3. r89, r90, r91, r73. The remaining sources

**r89. Note 16 / H16.** `source-h16` read note 16 in full, found the hand proof of H16 (a)-(f)
**sound**, and (this pass) **derived** the transport join JD and the outer-force linearisation JE
by hand rather than reading them. The growth-clock constant `C = 64 J B^2` fits: substituting
`|Delta eps| <= 5J[(w0+w)/sqrt(S) + (z+d)/m^2]`, `|Delta T| <= 40(z+d)/m^2`, `|T_1| <= 8/m^2` into
`|d/dt Delta U| <= B^2|Delta eps| + B|Delta T| + B d|T_1|` gives the bracket
`(5 + 40 + 8) J B^2 (z+d)/m^2 <= 64 J B^2 (z+d)/m^2` for `J, B >= 1`; checked
(`the_h16_growth_clock_constant_fits`). Strict closure still needs the **reading joins** JA
(Newton to Jacobi), JB (note 15's exterior bounds), JC (the compact Kepler derivative bounds), JF
(continuous dependence, sketched) and JG (the comparison shots are the true three-body motions).
Note 16 **section 6** (a uniform gap over all later crossings) is separate, open, and not used by
H16 (a)-(f). Named `sorry`: `note16_review_joins`.

**r90. Note 179 / Fejoz / Zhao.** Fejoz 2001 Thm 4.1, Fejoz 2002 Thm 3.2/3.3/3.5 and Zhao Thm 1.1
are **per-fixed-mass**: Theorem 3.3's proof applies Theorem 3.2 with `h = (a1, a2, c)` (semi-axes
and angular momentum, uniform in `h`), and Zhao §4.2 fixes the masses. So a positive-measure set of
suitable orbits exists **for every rational mass triple**, and the task's "mass-times-phase, so
'for some rational masses' does not follow" is **wrong**. The genuine residual is a rational
**start** on a surviving torus (open). Note 179 (the node-R elliptic-curve trace) has no link to
Fejoz/Zhao; its §1 rests on three Sutherland theorems whose proofs are unread. Named `sorry`:
`fejoz_zhao_measure_is_per_fixed_masses`.

**r91. The remaining sources.** BFM Cor 2.11, Herman ICM 1998, Pila-Wilkie, Julliard-Tosel,
Moeckel, Meyer, Chazy 1922: named, not read by me. `source-library` read the text or statements of
several but not their proofs. Nothing here rests on any of them. Named `sorry`:
`the_remaining_sources_are_quoted`.

**r73. o3 Sitnikov.** The shift theorem T (Sitnikov 1960; Alekseev 1968-69; Moser 1973) is quoted;
the Melnikov simple zeros and McGehee's parabolic stable manifold are quoted. Only the peak law
`peak^3 = 8 n^2` is checked (`the_sitnikov_peak_law`). Named `sorry`:
`sitnikov_shift_theorem_quoted`.

## 4. T2 and T3: the finite cores, and the exact open halves

### T2 (r83, r84). Checking is finite; the dovetail is a semi-decision

`D(x)` enumerates stages `s = 1, 2, ...`; at stage `s` it runs `V_j(x,w)` for `s` steps over
`j <= min(n,s)` and witnesses `|w| <= s` in shortlex order. Each stage ends. With the cost index
`c(j,w) = max(j, |w|, t_j(x,w))` and `s* = min c` over accepting pairs, `D` halts **exactly at
stage `s*`** and returns an accepted pair. Checked exhaustively over the `5^6` tables of the shape
`j in 1..3`, `|w| in 0..1`, `t in {none,1,2,3,4}` (`the_dovetail_halts_at_the_cost_index_minimum`).
The runtime claim "a computable function of the shortest witness length alone" is **refuted**
(`the_runtime_is_not_a_function_of_witness_length_alone`): same witness length `0`, stages `1` and
`3`. With `H_S` (accept => true answer) and `H_X` (answers disjoint) the returned answer is correct
and unique. The four witness encodings (finite horizon, exact identity, vector barrier, closed
graph) are total exact tests; their **soundness** is `t2`'s analysis and a named `sorry`
(`the_four_encodings_are_sound`). The box-and-variety dichotomy (`t2` Thm 5) leaves `L5'` open for
P and `H_O` for O.

### T3 (r85, r86, r87). Necessity and coverage are proved; hardness and collapse are both open

**Necessity (r85).** Assuming the Chazy trichotomy `X = B u P u O` (J3), a decision method on `X`
exists **iff** `B, P, O` are each r.e. relative to `X`; then each is `Delta_1` relative to `X`.

**Coverage (r86).** "Complete + sound on `X`" is equivalent to "complete + exclusive on `X`" and to
"`K = X n A_K` for all three kinds"; soundness off `X` is free. Checked
(`the_coverage_reduction_and_the_delta1_collapse`,
`soundness_on_x_is_weaker_than_soundness_everywhere`,
`a_kind_without_a_complete_witness_is_the_maximal_boundary`).

**The effectivity sharpening (new here).** By the effective-thresholds leaf's Theorem 3,
completeness needs only **existence** of a witness, not a computable threshold. Checked on the
finite model (`completeness_needs_only_existence_not_effectivity`). So the existential thresholds
of GMPS and note 39 block only **soundness** (`V` must be a program); the **collapse horn** of T3
is blocked by witness **existence** (`L5'` for P, `H_O` for O, and the quoted `Q_P`, `Q_T`), not
by effectivity. This is sharper than the previous pass, which listed "effective thresholds" as if
it blocked both halves.

**Hardness-or-collapse (r87).** Let `C` = T3 holds. `C` and `not-C` exhaust the possibilities, and
`C` is exactly the existence of a decision method (by necessity). So the fork is **collapse `C`**
or **`not-C`**, and:

- the collapse horn is the constructive form (three complete `Sigma_1` schemes), open for every
  rational start outside the Kepler, homographic and Sitnikov-type strata;
- the hardness horn needs one of two routes, both open: **UM** (a computable map from Turing
  machines to rational starts in `X` with `x_M in B` iff `M` never halts; the shift embeddings of
  notes 5, 27 give program-input hardness only), or a **direct non-`Sigma_1`** proof.

The c4-t3 frame is a **conditional** `Her and VAC => no certificate`, and `VAC` is the exact
negation of the collapse alternative `H0(M_c)`, so the frame is **vacuous** where `H0(M_c)` holds.
Neither horn is closed; the parent is redirected, not decided.

### The open inputs, named exactly (the `--sorries` list)

`gmps_uniform_control_and_symbol_size`, `the_four_encodings_are_sound`,
`chazy_trichotomy_on_X` (J3), `completeness_L5prime_Qp_Qt_Ho`, `note16_review_joins`,
`fejoz_zhao_measure_is_per_fixed_masses`, `the_remaining_sources_are_quoted`,
`the_notes_23_26_39_six_sorries`, `sitnikov_shift_theorem_quoted`. Also inherited, kept open, not
re-derived: `H_S`, `H_X`, `universal_simulation_and_sigma1_equals_re`, and the rational-start
question.

## 5. r92. Notes 23-26 and 39 (six named sorries; the shape decided)

The six sorries of `t3-rational-halting-reduction`, read against notes 23-26 and 39:
`flow_computable_on_X`, `note27_tower`, `count_upper_bound`, `alekseev_measure_zero`,
`rational_point_on_the_limit_set` (EX), `programmable_rational_tails` (TAIL). Notes 23-26 and 27
give a halting reduction for **program (computable-real) inputs only**; no finite rational holds
the witness bit, so EX and TAIL stay open. The note-39 Lam covector `d(beta) = d(1 - x^2/2) +
O(S^-1/2)` has an explicit **form** but no value: its constant is a composite of note-38 bounds
(correction 2, section 1), so the effective-thresholds Theorem 5 does not apply and H-LAM is open
for a prior reason. The region-II freeze `K_xi = K_zeta = 2^171` is an **exact integer** (checked,
`the_lam_constant_is_exact`), a witness that `C(E,L,d)` is a **computable rational** but **not
usable** (no validator runs with it). Named `sorry`: `the_notes_23_26_39_six_sorries`.

## 6. Cross-node completeness: the inventory check

`B-NONH-AUDIT.md` groups every non-H obligation into **eleven** inventories with a residual index
each (totals 58+37+34+64+28+53+41+106+53+64+99 = **637**). This leaf belongs to the **eleventh
(x-integration, 99)**. The other **ten** groups and their main open core:

| Group | Residuals | Main open core |
| --- | ---: | --- |
| f-foundations | 58 | D parent; F1 sign; F3 clearance |
| a-admission | 37 | no single admission predicate; family tests diverge |
| s1-excursions | 34 | DR uniform in the launch radius; grazing band |
| s2-tail | 64 | spin floor / `NB(d,S1)`; `Q_II`; pair identity |
| r-return | 28 | AP / height at records; statement P |
| m1-margin | 53 | common margin; `c1`/`c2`; GMPS U and LS |
| m2-transfers | 41 | orbit-level carry; `Q_II`; finite changes |
| p-parabolic | 106 | `c3-p2` `Z_Q`; finite equality certificate |
| o-oscillatory | 53 | rational start in `N`; peak divergence; HN2/HN3 |
| t-termination | 64 | T3 coverage; c4 `H0`/Herman/Zariski |

The x-integration index (r1-r99): r1-r10 the assembly implications and the H interface; r11-r17
clearance C and the ledger rows; r18-r22 a1-a7; r23-r28 F3; r29-r34 S1; r35-r41 S2; r42-r47 R;
r48-r53 M1/M0; r54-r60 M2 and the launch chain; r61-r70 P; r71-r80 O; r81-r87 T; **r88-r92
sources**; r93-r99 coverage insurance.

**Omission detection (from the indexes).** I checked that every residual in each group's index
names a carrying leaf, and cross-checked against the `b4-*` inventory. Findings:

- r88 and r90 are claimed by **both** x-integration (the audit) and other groups (`source-library`
  asserts they belong to `m1-margin`/`s2-tail`). This leaf asserts the x-integration ownership the
  audit gives and reads the sibling carriers, so neither residual is dropped. This is the one real
  ownership conflict in the index.
- The audit's r93-r99 insurance residuals are handled by `b4-x-integration-dependency-dag` and the
  assembly leaves; this leaf adds the stale-correction item for `LEAF_B.md`'s T3 row
  ("exceptional sets of zero measure can contain every rational point" is false for open sets,
  `r2-g9-t3-rational-points-on-thin-sets`), which `LEAF_B.md`'s owner must carry.

No group is closed: each has at least one conditional, reduced, refuted or missing leaf, so under
the strict rule no node closes and the parent `what_is_left_is_open` remains the sole direct
`sorry`.

## 7. Joins made only by reading (no program checks them)

- **T2 schedule.** "Run a machine for `s` steps" is decidable; shortlex witness lists are finite
  and grow. Textbook (`t2-dovetail` hand joins 1-2).
- **T3 logic.** `Sigma_1 = r.e.`; a set both r.e. and co-r.e. is decidable; complete+sound <=>
  complete+exclusive; soundness off `X` is free. Textbook recursion theory.
- **J3.** The Chazy trichotomy (Chazy 1922), from `r2-g9-t3-chazy-partition`.
- **r88 J-leg / LS conjugacy.** GMPS states the estimates at the returns and along manifold
  graphs, not for all real `t`; the strip conjugacy is read.
- **r89 JA, JB, JC, JF, JG.** Note 16's modelling reduction and imports; JD and JE are now derived.
- **r90 / r91.** The KAM proof and every other cited theorem's proof; Sutherland's three theorems
  inside note 179.

## 8. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-fix-t2-t3-sources.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-t2-t3-sources.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-t2-t3-sources.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-t2-t3-sources.chem.py
```

Recorded exactly:

* `uv run chemlean`: prints
  `b4-x-integration-fix-t2-t3-sources: T2/T3 cores checked; GMPS corrected; reduced.` then
  `b4-x-integration-fix-t2-t3-sources.chem.py: not finished (23 theorems; resting 9 on sorry)`,
  exit 0. No theorem is false.
* `--sorries`: lists exactly the nine named gaps of section 4, in order.
* The 14 theorems resting on nothing: the dovetail stage and its refutation; the coverage
  reduction and `Delta_1` collapse; soundness-on-`X`; the maximal boundary; completeness-as-
  existence; the eccentricity identity and smallness; the section normal form; the conditional
  `27/64`/`125/64`; the existential section radius; the H16 growth-clock constant; the Sitnikov
  peak law; the `2^171` exactness. All exact `Fraction`/integer arithmetic; no float.
* `ruff check`: `All checks passed!` `ruff format --check`: `1 file already formatted`.
* Not run: `pytest` and `--sorries` on `general_theorem.chem.py` (no shared file changed). No
  chemlean file and no old leaf was edited; only the two files of this stem were written. No commit.

## 9. Verdict

**reduced. `strict_closed = false`.** Each residual r73, r74, r83-r92 is closed at the level the
claim allows (a finite core checked) or stated as a named `sorry` (a source or existence step).
Two previous claims are corrected: the GMPS constants `27/64`/`125/64` are not in GMPS (they are a
conditional, and the sibling reading conflicts), and the note-39 constant is not the explicit sup
the effectivity theorem needs (so H-LAM is open for a prior reason). The T3 fork is sharpened:
completeness needs only existence, so the existential thresholds block only soundness, and the
collapse horn is blocked by witness existence. The T2 dovetail is a sound semi-decision; T3's
necessity and coverage are proved. No node closes; no rational start is decided; the parent stays
open.
