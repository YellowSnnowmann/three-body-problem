# b4-p-parabolic-b4 (second pass): the honest D', Theorem L split, and the fixed-section dichotomy

Group p-parabolic (node P, node P2, core c3-p2). Kind: reduction / computability, with one
impossibility. Residuals covered: `p-parabolic-r72` (F-verifier soundness and the halting of the
dovetail `D'`), `p-parabolic-r74` (Proposition E, and Theorem L on separation completeness) and
`p-parabolic-r92` (the effective dichotomy at fixed `S`; E5, U, Lemma M). Files: this note and
[the program](b4-p-parabolic-b4-honest-d-prime-and-dichotomy.chem.py).

**Status: proved-conditional.** The first pass left Theorem L's direction `(<=)` as one named
`sorry` cut into four unnamed obligations. This pass proves it instead: `(<=)` is *the same
statement* as the global separation equivalence (Theorem L-glob below), and both directions are
proved here, so the `sorry` `a_separation_gives_a_complete_P_verifier` is gone. What remains is
the H16 base (note 16, a hand proof under review), b2's two computability sorries (`Delta` and
`Delta_k` computable), the C¹ claim (U), and the general-theorem check `(J-F)`. `strict_closed` is
**false**: the base is a hand proof and the joins are read-only. No rational start is shown to
escape parabolically, and none is excluded.

This leaf supersedes the *assembly* (not the proofs) of
[c3-p2-s2-l6-honest-D-prime](c3-p2-s2-l6-honest-D-prime.md) and
[r2-g5-p2-effective-dichotomy-at-fixed-S](r2-g5-p2-effective-dichotomy-at-fixed-S.md). It edits
neither. The robustness barrier (Theorem R) is proved in
[b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md) and is **cited**, not re-proved; the
separation equivalence and its two computability sorries are the sibling
[b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md), **cited**. The
exact-arithmetic exclusion (b5), the L5' window (b7) and the relativization barrier (b10) are
separate leaves, named not repeated.

## 0. Sources, and joins made by reading

Read in full for this file: `CORE-c3-p2.md`; the first pass of this leaf (both files);
[c3-p2-s2-l6-honest-D-prime](c3-p2-s2-l6-honest-D-prime.md);
[c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md)
(leaf; its program not read);
[r2-g5-p2-effective-dichotomy-at-fixed-S](r2-g5-p2-effective-dichotomy-at-fixed-S.md) (leaf and
program); [note 16](../notes/16-b-radial-graph.md).

Read in part: [b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md) (leaf
sections 0 to 3 and the theorem list of its program);
[b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md) (leaf sections 0 to 2);
[b4-p-parabolic-b7](b4-p-parabolic-b7-zq-and-rational-points-reduction.md) (header);
[b4-p-parabolic-b10](b4-p-parabolic-b10-relativization-and-witness-dimension.md) (header);
`t2-dovetail-semidecision` and `t2-finite-checkability-of-witnesses` (headers);
`LEAF_B.md` (rows P1 to P3, T1 to T3); `CONTINUE.md`; `B-NONH-AUDIT.md` (section 8);
`ROUND2.md` (g5-p2 rows). `r2-g5-p2-no-open-certificate-for-equality`,
`r2-g5-p2-open-searches-halt-off-sigma`, `r2-g5-p2-return-both-signs-witness` and
`p2-equality-is-stable-manifold` are **not read here**; they enter only through the leaves above,
which report them.

| Source | Status |
| --- | --- |
| **note 16** ([`notes/16-b-radial-graph.md`](../notes/16-b-radial-graph.md)), sections 1, 4, 5, 7 and 9 in particular | **read in full.** A hand proof whose own header says it needs review; the scalar steps live in `b_cone`, `b_shot_bounds`, `b_radial_graph` (named, not read). |
| `general_theorem.chem.py` (`what_goes_on_for_ever_is_one_of_three_kinds`, `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`) | **read** (docstrings and bodies), **not called**. |
| McGehee 1973, Robinson 1984, Chazy 1922, Marchal-Saari 1976, Moeckel 2007, Guardia-Martin-Paradela-Seara 2022, Baldoma-Fontich-Martin | **quoted, not read.** Nothing here rests on them; they enter only through `t2`, b2, b3 and b7, which say so. |
| Rogers, Sipser (dovetailing, Post), computable reals | **textbook, not looked up.** The dovetail proof is self-contained in `t2`. |

**Joins no program checks them.** `(J-U)` the `t2` schedule: a verifier is a table of acceptance
times, each stage a finite step-bounded simulation. `(J-X)` HIT, LEAVE, B, P, O partition the
starts of energy below 0. `(J-F)` the F-verifiers below 0 are sound and complete: the checked
`general_theorem` theorem, read, not called. `(J-Z)` `Z = P`: a start of P has a last outward
crossing on `Sigma`, and a section state on `Sigma` is in P (p1 and g5-p2 J2, conditional on H16).
`(J-Z'')` the global reading `Pi` of section 3: every start of P has *all* its outward crossings in
the H16 family with no hit before the last one (note 16 section 6; the promise of `c3-p2-s2-l1`
section 5). `(J-R)` the flow from a rational start exists on a finite interval and depends
continuously on the start, so strict finite-time inequalities hold on an open set (g5-p2 section 3).
`(J-S)` every verifier in the list is sound on rational starts. `(J2)` the separation test of
`c3-p2-s2-l1` section 3. `(J-TURN)` / `(J-FAST)` the two `Sigma^0_1` searches halt exactly off
`Sigma` and certify a strict turn / a positive-speed leaver (open-searches leaf, H16(a+), J1, J3).
**Theorem R** (a robust sound verifier accepts no start of P) is proved in b3; cited here. The
section equivalence `Z_sec` decidable <=> computable separation, and the two computability sorries
(`Delta`, `Delta_k`), are b2's; cited here. The **global** equivalence L1-glob is stated in
`c3-p2-s2-l1` section 5 and is **proved in this leaf** (Theorem L-glob, section 3.3), so it is not
a citation. No float run is used as proof. No source outside the repository was read.

## 1. Setting and names

A start is a rational tuple: masses, positions, velocities, `G`, and hit size `d`. Fix the masses,
`G`, `d`. Write `Q` for the rational points of the position-velocity space and `Dom` for the starts
in `Q` with `E < 0`. By `(J-X)`, `Dom` splits into the disjoint kinds HIT, LEAVE, B, P, O; let
`X = Dom` minus (HIT and LEAVE). `Z = P` is the set of starts with a parabolic (zero-speed) final
escape; by `(J-Z)`, `Z = P`, and "outside `Z`, B and O" is `Dom` minus `X`, that is HIT and LEAVE.

On a section `R = S >= S0` the H16 family meets the stable set `W` in `Sigma = {Delta = 0}`, the
graph `v = v*(d; S)` (H16). Write

    D_sec = { x = (d, v) : d in the family K, v rational, 0 < v <= vmax },  Delta(x) = v - v*(d; S).
    Z_sec = { x in D_sec : Delta(x) = 0 },

as in `c3-p2-s2-l1`. For a rational start `x0` whose first outward crossing of `R = S` is defined,
let `x_k(x0) = (d_k, v_k)` be its `k`-th outward crossing state, `Delta_k(x0) = v_k - v*(d_k)`, and

    D_glob = { (x0, k) : Pi(x0, k) },   Z_glob = { (x0, k) in D_glob : Delta_k(x0) = 0 },

where the promise `Pi(x0, k)` is: the first `k` outward crossings exist, each state `x_j` lies in
`K` with `v_j` in `(0, vmax]`, and there is no hit up to the `k`-th crossing. `D_glob` is a promise,
not assumed decidable. `Z_sec` nonempty implies `Z` nonempty, not the converse: a rational start
can reach `Sigma` only at a later, irrational crossing.

## 2. D' is sound and halts on the F branch (r72)

Fix a finite list `V_1, ..., V_n` of verifiers, each with an answer `a_j` in {HIT, LEAVE, B, P, O}.
Let `D'` be the `t2` dovetail over the list, run on `x` in `Dom`.

**Theorem D'.** *Assume `(J-S)`, `(J-F)`, `(J-X)` and `(J-U)`. Then:*

1. **(Sound.)** *If `D'(x)` halts, its answer is the true kind of `x`.*
2. **(Halts on HIT and LEAVE.)** *If the list contains the two F-verifiers, `D'(x)` halts for
   every `x` in `Dom` minus `X`.*
3. **(Exactly the certified set.)** *`D'(x)` halts iff some `V_j` accepts `x` on some witness. On B
   and O it halts only through a verifier with answer B or O.*
4. **(Time.)** *`D'(x)` halts at stage `c(x) = min` over accepting `(j, w)` of
   `max(j, |w|, t_j(x, w))`. The runtime is not a function of the witness length alone.*

*Proof.* (1) is `t2` (ii): the output is an accepted pair, and soundness gives its answer. (2) is
`(J-F)` plus `t2` (i). The F-verifiers accept every `x` with a hit, or with a positive-speed leaver
of a bound pair. **Pair energy.** If a body leaves with limit speed `c > 0` and reduced mass
`mu > 0`, then in the limit `E = (1/2) mu c^2 + E_pair`, so `E_pair < E < 0` and the pair left
behind is bound. This is why the leaver case for `E < 0` has no zero-speed clause, and why `(J-F)`
covers it; the algebra is checked for every case
(`a_positive_speed_leaver_leaves_a_bound_pair_below_zero_energy`). So some pair accepts, `D'` halts,
and by (1) the answer is true. (3) is `t2` (iii) and (i), plus soundness and the disjointness of the
kinds. (4) is `t2`. QED

The finite model checks (1) to (3) over every list of three verifiers, every true kind and every
sound acceptance table (`a_sound_dovetail_never_outputs_a_wrong_kind`,
`halts_on_every_start_of_the_F_branch_when_the_F_verifiers_are_complete`,
`a_halt_on_B_or_O_needs_a_B_or_O_verifier`, `with_no_verifier_for_P_the_dovetail_never_halts_on_P`).
The model covers the schedule logic only, not the dynamics. `r72` is answered: D' is sound and
halts on HIT and LEAVE.

## 3. Proposition E, and the two directions of Theorem L (r74)

### 3.1 Proposition E: divergence on Z is the existence question

**Proposition E.** *Some sound `D'` halts on some start of `Z` iff `Z` contains a rational start.*

*Proof.* (=>) `D'` runs only on rational starts, so a halt on a start of `Z` means that start is a
rational point of `Z`. (<=) Let `z` be a rational start in `Z`. The verifier "accept `x` iff `x = z`,
with answer P" is computable, since equality of rational tuples is decided. It is sound, since `z`
is in `Z = P`. Put it in the list; then `D'` halts on `z`. QED

So **"every sound `D'` diverges on `Z`" is the same statement as "no rational start has a parabolic
final escape"**, the open existence question of c3-p2. The point verifier is not robust: its
accepting set is a single point (`the_point_verifier_is_sound_and_not_robust`). That is why the
direction `(<=)` of Proposition E needs a non-robust verifier. By **Theorem R** (b3, cited): a
*robust* sound verifier accepts no start of P. The F-verifiers and every bracket or interval
verifier are robust by `(J-R)`, so the `D'` the repository has today diverges on all of `Z`,
whatever its answers. This upgrades round 2's "no open certificate" from sections to starts. The
finite model checks both directions of Proposition E
(`a_sound_point_list_halts_on_Z_exactly_when_Z_is_nonempty`,
`a_halt_on_a_start_of_Z_names_a_rational_point_of_Z`).

### 3.2 Theorem L-sec, on the section: proved outright

Call a *section P-verifier* a computable relation `V(x, c)` on `D_sec` that is sound (`V(x, c)`
implies `x` in `Z_sec`) and complete (every `x` in `Z_sec` has some `c`).

**Theorem L-sec.** *Assume `(J-TURN)`, `(J-FAST)`, so that `{Delta != 0}` is c.e. on `D_sec`, and
that `Delta` is a computable real on `D_sec` (b2's sorry, H16(a+), H16(c), J5). Then TFAE:*
*(a) `Z_sec` is decidable; (b) a section P-verifier exists; (c) a computable separation `phi` exists.*

*Proof.* (a) <=> (c) is b2's `z_sec_is_decidable_iff_a_computable_separation_exists`. (a) => (b):
the decision machine `M` is a verifier with the empty witness, `V(x, c) := M(x)` says "in Z".
(b) => (a): `Z_sec = { x : some c, V(x, c) }` is c.e. (search `c`); its complement in `D_sec` is
c.e. (`(J-TURN)` and `(J-FAST)` both halt on `{Delta != 0}`); `D_sec` is enumerable (rationals in a
box). Two c.e. complements on an enumerable domain are decidable by Post. QED

This is the section-level statement in full; the first pass stated only the global one. It uses
nothing about starts, so it is exactly as strong as b2's equivalence.

### 3.3 Theorem L-glob: both directions, and why `(<=)` is not four obligations

For a rational start `x0` and index `k`, call a verifier `V_P` *indexed* if it accepts pairs
`(x0, k)` with answer "`x0` is in P, and the last outward crossing of section `S` is crossing `k`".
Crossing `0` is the start itself when it lies on the section and moves outward. It is *complete* if
every `x0` in P is accepted with its true `k`. Let `D_P = { (x0, k) : x0` in P with last crossing
`k` `}`. By `(J-Z'')`, `D_P` is contained in the promise `D_glob`, and on `D_glob` the last crossing
`k` satisfies `Delta_k = 0` exactly when `x0` is in P:

> **Lemma K (index).** On `D_glob`, `(x0, k)` is in `D_P` iff `Delta_k(x0) = 0`. Because at
> `Delta_k = 0` the state `x_k` lies on `Sigma`, so by `(J-Z)` the orbit from `x_k` escapes
> parabolically with `R >= S` and no later crossing; whereas `Delta_k < 0` is a turn, which returns
> to a later crossing (`(J-TURN)`), and `Delta_k > 0` is a positive-speed escape (`(J-FAST)`). The
> earlier crossings `x_1, ..., x_{k-1}` are turning on `D_glob`, since a crossing after each of them
> exists.

**Theorem L-glob.** *Assume `(J-Z'')`, Lemma K, `(J-TURN)`, `(J-FAST)`, `(J-S)`, and that
`Delta_k` is a computable real on `D_glob` (b2's sorry, J6 + a7). Then TFAE:*
*(i) a sound and complete indexed P-verifier exists; (ii) `Z_glob` is decidable on the promise
`D_glob`; (iii) a computable separation `phi` exists on `D_glob` with `Delta_k != 0` implying
`|Delta_k| >= phi`.*

*Proof.* (ii) => (iii) is b2 steps B and C with `Delta_k` in place of `Delta` (proved by hand in
`c3-p2-s2-l1` section 5; the program re-checks the threshold arithmetic). (iii) => (ii) is step B.
(ii) => (i): let `M` decide `Z_glob` on `D_glob`. Define `V_P` to accept `(x0, k)` iff the promise
check `Pi(x0, k)` halts **and** `M(x0, k)` answers "yes". *Sound:* acceptance gives `(x0, k)` in
`D_glob` with `Delta_k = 0`, and Lemma K gives `(x0, k)` in `D_P`. *Complete:* if `x0` in P has last
crossing `k` then `(x0, k)` is in `D_P`, so by `(J-Z'')` it is in `D_glob` and by Lemma K in
`Z_glob`, so `M` halts "yes". (i) => (ii): let `V_P` be sound and complete. On input `(x0, k)` in
`D_glob`, dovetail three c.e. tests: (A) `V_P(x0, k)` accepts; (B) `(J-TURN)` halts at `x_k` (a
strict turn, `Delta_k < 0`); (C) `(J-FAST)` halts at `x_k` (`Delta_k > 0`). Answer "yes" on (A),
"no" on (B) or (C). This halts on every `(x0, k)` in `D_glob`: if `Delta_k = 0` then Lemma K puts
`(x0, k)` in `D_P`, so by completeness `V_P` accepts; if `Delta_k != 0` then exactly one of (B), (C)
halts. The three tests cannot disagree: (A) with (B) or (C) would give `x0` in P at `Delta_k != 0`,
false. So `M'` decides `Z_glob` on `D_glob`. QED

**Consequence for the first pass.** Its direction `(<=)`, "a computable `phi` gives a sound and
complete `P`-verifier", together with `(=>)`, is *literally* `(iii) <=> (i)` above: both are
equivalent to `Z_glob` decidable on `D_glob`. So it is not a construction with four independent
obligations. Its four items map onto already-named objects:

| first pass | what it is |
| --- | --- |
| (L-i) global `phi` of `c3-p2-s2-l1` (its J6) | not a separate obligation: `phi` is what b2's step B outputs from `Delta_k` once `Delta_k` is computable (b2's sorries `delta_..._rational_section_states` and `global_delta_at_the_k_th_crossing...`, J5 and J6); this row is the `(iii)` side of the equivalence |
| (L-ii) uniform computable crossing states | a7, the integrator join of `c3-p2-s2-l1` section 5 |
| (L-iii) decided membership in `K` | the promise `Pi` (a join, `(J-Z'')`) |
| (L-iv) no hit before/after the crossing | the promise `Pi` and `(J-Z)` |

So the `sorry` `a_separation_gives_a_complete_P_verifier` is **discharged**: `(<=)` is proved here
modulo b2's two computability sorries and the promise. The only part not in any leaf is the promise
`Pi` itself, which is the global reading `(J-Z'')` of H16. No new sorry replaces it.

Why the index `k` is needed: without it a P-verifier accepts `x` in `D_sec` when `Delta(x) < 0`, if
the orbit comes back and is parabolic at a later crossing; that is the global question GL, which is
open. The separation test `|A_n| < phi/2` (`the_separation_test_decides_equality`) is the one
non-robust part, consistent with Theorem R. The finite model checks the identification
(`a_global_decision_machine_is_a_sound_and_complete_P_verifier_on_the_model`,
`a_complete_indexed_P_verifier_decides_Z_sec`, `a_correct_section_verifier_decides_Z_sec`,
`the_three_tests_are_exclusive_and_the_answer_is_right`); the models cover the schedule logic only,
not the dynamics.

## 4. The effective dichotomy at fixed S0 (r92)

Setting: the explicit family `𝔉` of `r2-g5-p2-effective-dichotomy-at-fixed-S`, masses
`m1, m2, m3 = 1, 3, 2`, `G = 1`, `K = 6`, `S0 = 10^16`. The inner state has `|h - 2| <= 1/200`,
`|Ecc| <= 1/200`; the outer direction `e` is a unit vector, `b` perpendicular to `e` with
`|b| <= 1`; the section is `R = S`, `Y = S e`, `V = v e + b/S`, with `v` in `[0, 5/sqrt S]`.

**Theorem D-fixed.** *Assume E5. For `𝔉` at `S >= S0`:*

- **(a) The family is kept on an unresolved ascent.** `R >= S`, the inner box holds with room,
  `-2K/R^2 <= R'' <= -K/(2R^2)`, `int_0^t ds/R^2 <= 1.7/sqrt S`,
  `R^(3/2) <= S^(3/2) + 3 sqrt 6 t`, and the drift of `(h, Ecc)` is at most `17/S^(3/2)`.
- **(c) At most one speed is unresolved.** Two shots with `w0 > 0` unresolved on `[0, t]` with
  `t >= S^(3/2)/(3 sqrt 6)` satisfy `w0^3 t <= 1728 = 288 K`. So at most one speed is unresolved
  forever, `v*` exists and is unique, and `Delta = v - v*` has a certifiable sign at every
  `v != v*` within time `max(S^(3/2)/(3 sqrt 6), 1728/g^3)`, `g = |v - v*|`.
- **Lemma M.** On the unresolved window, `F = |V|^2 - 2K/R` is strictly increasing in `v`:
  `F2 - F1 >= 11.8 z/(R1 R2) > 0`.

*Proof.* (a) is Lemma A of the source (note 16 section 7 and note 15's `R''` bounds); the
arithmetic is re-checked here. (c) is Theorem U: `z >= w0 t` and `z <= R1 + R2 <= 2(a + b t)^(2/3)`
with `a = S^(3/2)`, `b = 3 sqrt 6`, `b^2 = 54`, so `z^3 <= 32 b^2 t^2 = 1728 t^2`. Existence and
uniqueness of `v*` follow because the turn set and the fast-escape set are open, disjoint, contain
`0` and `5/sqrt S`, and `[0, 5/sqrt S]` is connected. Lemma M is the source's hand proof (E4):
`Delta F = Delta V . (V1+V2) + 2K rho/(R1 R2)` with `rho >= 0.99 z`, the potential part
`2 * 6 * 0.99 = 11.88`, and the loss below `0.02`. QED

### 4.1 E5 is note 16 sections 4 and 7, read

The first pass named E5 as "re-derive note 16 section 7". The note is in the repository and was
read in full. Its section 7 states, and derives by hand, three of the four constants E5 needs;
the fourth, the closing of the unresolved-ascent inequality, is section 4's `z'' >= 31 beta z/16`:

- `|F_c| <= 3`, `|F_cc| <= 10`, `|Theta_c| <= 21`, `|Theta_cc| <= 70` (function `F` and its
  `varphi`-integral `Theta`, note 16 section 7, "The angle with uniform Kepler rate");
- `D <= 10 (|Delta phi| + |Delta Ecc| + |Delta h|)` (the inverse-map step, same subsection);
- the closing `z'' >= 31 beta z/16` (note 16 section 4, "Why two unresolved outward speeds
  separate").

The quoted bounds `|Delta h|, |Delta Ecc| <= 400(Z+D)/S^(3/2)` and
`|Delta theta| <= 400(Z+D)/sqrt S + 40000(Z+D)/S^(3/2)` are note 16 section 7. The only residue is
that note 16 is a **hand proof under review**; its scalar steps are checked in `b_cone`,
`b_shot_bounds`, `b_radial_graph`. The full chain is re-checked here in exact fractions:
`|Delta phi| <= 2(|Delta theta| + 21|Delta Ecc|)` and `D <= 10(...)` give

    D/Z <= 1.001 (8000/root + 976000/root^3),     root = sqrt S,

which is `<= 1/1000` for `root >= 8.01e6` and `> 1/1000` at `8.0e6`
(`the_full_cone_chain_closes_at_root_8_point_01_million`). So E5's *arithmetic* is now proved here;
only the correctness of note 16's four hand-derived constants (three in section 7, the closing
bound in section 4) is assumed. The named `sorry` is
`the_cone_estimates_of_note_16_section_7_hold`; its name mentions section 7 only, but the item it
stands for includes section 4's closing bound. It is a *read, reviewed-source* dependency, not an
unnamed gap.

All dichotomy constants are re-checked in exact rationals in the program:
`the_jacobi_constants_of_masses_1_3_2`, `the_deadline_constant_is_1728`,
`the_clock_time_at_S0_is_at_least_1_point_36e23`,
`the_full_cone_chain_closes_at_root_8_point_01_million`,
`the_monotonicity_coefficient_is_11_point_8`.

### 4.2 The derivative bound (U): the C¹ claim only, and why the cone cannot give it

Part (b) of the source, `dF(T)/dv >= S^(-1/2)` uniformly in `T`, is **not** obtained. From the cone
alone, `dF/dv >= 11.8 t (a + b t)^(-4/3)`; in units of `S^(-1/2)` with `t = u a` this is
`g(u) = 11.8 u/(1 + b u)^(4/3)`, `b <= 7.35`; `g(1/2) >= 0.69`, and `g(u) -> 0` like `u^(-1/3)`. So
the bound is about `0.7 S^(-1/2)` near `t ~ S^(3/2)/2` and decays; a bound `>= 1` for every `T` is
out of reach of the cone (`the_cone_only_derivative_decays_and_is_not_uniform`).

**What (U) is, precisely.** `dF/dv = 2v + int_0^T d_v F' dt` with `F = |V|^2 - 2K/R`, and
`F' = 2 V . W` (`W` the third-body anomaly). Because `2 v* ~ 6.9/sqrt S`, the claim holds iff
`|int_0^inf d_v F' dt| <= 5.9/sqrt S` on a neighbourhood of the critical shot (this is (U);
`the_U_implication_gives_the_derivative_lower_bound`). The sharp clock is a real requirement: with
`Q = R R'^2 - 2K` and `|Q| <= C/R` (p2 section 6.1), `R^(3/2) ~ (3/2) sqrt(2K) t`, so `z` solves
`z'' = (4/9)(1 +- eps) z / t^2`, whose exponents are `4/3` and `-1/3`
(`the_sharp_clock_has_exponents_4_over_3_and_minus_1_over_3`). The crude cone clock gives exponent
`2.8` instead, and then the integrand `w W ~ tau^(-0.87)` is not integrable. So (U) needs the
Sublemma V bootstrap with the sharp clock and explicit constants; that bootstrap is not computed
here.

**Why this does not touch r72 or r74.** (U) feeds only the smoothness of `v*`: it is the lower bound
in `p2-equality-is-stable-manifold` section 6 (Theorem C1, "`v*` is `C^1`"), whose only consumer
outside the counting route is "`Sigma` is a `C^1` hypersurface", and `Sigma` being closed with empty
interior uses only *continuity* of `v*` (H16(d), (e)), not `C^1`. The certificate chain (Theorem
L-sec, L-glob) needs `Delta_k` **computable**, which a Lipschitz bound on `v*` in `d` supplies (note
16 section 9: `|Delta v*| <= N d0 + 10 p0`, with `N` a uniform constant), not `C^1`. So (U) is
neither a dependency of r72 nor of r74; it is the one open piece of the `C^1` claim, and r92's
dichotomy substance (a), (c), Lemma M is complete modulo E5.

## 5. Status, residuals, and what is left

| Claim | Status |
| --- | --- |
| D' sound; halts on HIT and LEAVE; exactly certified set; time | proved-conditional (`(J-S)`, `(J-F)`, `(J-X)`, `(J-U)`) |
| Pair energy below zero | checked for every case |
| Proposition E (divergence = existence) | proved-conditional (`(J-Z)`, `(J-R)`, Theorem R of b3) |
| Point verifier sound and not robust | proved (program) |
| Theorem L-sec (three-way equivalence on `D_sec`) | proved-conditional (b2's equivalence + `(J-TURN)`, `(J-FAST)`) |
| Theorem L-glob (both directions) | proved-conditional (`(J-Z'')`, Lemma K, b2's J6+a7) |
| Theorem L `(<=)` (the first pass's sorry) | **discharged**: it is Theorem L-glob `(iii) <=> (i)` |
| Effective dichotomy (a), (c), Lemma M | proved-conditional (E5 = note 16 sections 4 and 7, read) |
| E5 arithmetic (the cone chain closes) | proved (program) |
| `dF/dv >= S^(-1/2)` uniformly in `T` ((U)) | **not obtained**; reduced to the sharp-clock Sublemma V; `C^1` only |
| A rational start of kind P; `Z` empty | **open** |

Residuals: `p-parabolic-r72` by Theorem D'; `p-parabolic-r74` by Proposition E and Theorem L-sec +
L-glob (both directions, no sorry of this leaf); `p-parabolic-r92` by Theorem D-fixed, with (U) left
as the `C^1`-only reduction.

What is left, most useful first:

1. **E5.** Audit note 16's four hand-derived constants (`|F_c| <= 3`, `|Theta_c| <= 21`, and
   `D <= 10(...)` in section 7; `z'' >= 31 beta z/16` in section 4). This is a review of a written
   hand proof, not a gap.
2. **(U).** The sharp-clock Sublemma V bootstrap with explicit constants, for `C^1` of `v*`.
3. **The promise `Pi` = `(J-Z'')`.** The global reading of the H16 family: every start of P has all
   its crossings in the family. It is the one object of Theorem L-glob not in any leaf.
4. **The existence half.** A rational start in `Z`, or a proof that `Z` is empty. By Proposition E
   and Theorem R this needs a non-robust (exact closed) verifier, not a better search.

No node is closed. `strict_closed` is false: the file rests on H16 (note 16, a hand proof under
review), on the named joins, on b2's two computability sorries (J5, J6), and on the `C^1` claim (U).

## 6. The program and its checks

The program has no `a_separation_gives_a_complete_P_verifier`; the first pass's four obligations are
replaced by the identification of section 3.3 and the finite model of it. It has 25 theorems: 20
that are exact rational or symbolic identities and finite checks, one resting on a `given` (the
pair-energy algebra), three named `sorry`s, and one (`the_effective_dichotomy_at_S0`) that rests on
a sorry transitively through E5. The run:

```
uv run chemlean three_bodies/leaves/b4-p-parabolic-b4-honest-d-prime-and-dichotomy.chem.py
-> not finished (25 theorems; resting 4 on sorry, 1 on assumptions)          exit 0
```

`uv run chemlean --sorries ...` lists exactly the three named sorries and no error:

- `the_F_verifiers_below_zero_are_sound_and_complete` (`(J-F)`: the checked `general_theorem`
  theorem, read, not called here);
- `the_cone_estimates_of_note_16_section_7_hold` (E5: note 16 sections 4 and 7, read, a hand
  proof under review; the chain arithmetic is proved separately, only the four constants are
  assumed);
- `the_derivative_of_F_in_v_is_at_least_S_to_the_minus_a_half_for_every_T` ((U), the `C^1` claim).

`the_effective_dichotomy_at_S0` is the fourth theorem that rests on a sorry, transitively through
E5. The count of named sorries went from four to three: the `(<=)` direction is discharged.
`uv run ruff check` and `uv run ruff format --check` pass on the program. Not run: pytest and
`general_theorem.chem.py --sorries` (this leaf changes no repository program, so that sorry list is
unchanged, sole sorry `what_is_left_is_open`). No float run is used as proof.
