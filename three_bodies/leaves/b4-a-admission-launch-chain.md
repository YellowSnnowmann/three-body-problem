# b4-a-admission-launch-chain: one-step launch admission, the finite chain, A_u, and a
# precise obstruction to completeness

Node A, residuals **a-admission-r11** (L2 one-step launch admission) and **a-admission-r12** (L3
finite chain) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2. Kind: integration plus new math. It
supersedes the two named `sorry`s of
[r2-g4-ledger-L2](r2-g4-ledger-L2-launch-admission-from-enclosure.md)
(`the_lipschitz_bound_on_the_ball`, `the_orbit_stays_in_the_ball_for_time_theta_and_the_root_is_unique`)
and the `sorry` of [r2-g4-ledger-L3](r2-g4-ledger-L3-p1-launch-finite-chain.md)
(`the_chain_claim_on_real_orbits`). Program:
[b4-a-admission-launch-chain.chem.py](b4-a-admission-launch-chain.chem.py).

## Status

**proved-conditional, with three named `sorry`s.** Every algebraic inequality and every induction
is shown in the program (`42 theorems`). The three analytic facts the argument uses and does not
show — the two-sided intermediate value theorem, the vector fundamental theorem of calculus giving
`|z(t) - z'| <= F|t - t'|`, and existence plus `C^1` continuation of the flow off collisions — are
held as named `sorry`s in section 7 of the program, so `--sorries` lists exactly those three and
nothing else. The L2 statement is conditional on L1 (H-enc) and on those three facts. They are the
steps the two round-2 L2 `sorry`s stood for: the leaf removes the mean-value step outright, and
the residual analytic content is now visible as three `sorry`s rather than prose. The Lipschitz
bound of the margin on the ball is
proved directly, with no mean value theorem and no convexity. The orbit-stays bound is proved from
`|f| <= F`, the root existence by `happens`, and the root uniqueness by strict monotonicity. The
chain claim is proved as an induction, with L1(c) and L2 as its per-step hypotheses. The exact
criterion for `A_u` is now **point-wise** (section 4), so it needs no compactness attainment.

The revision here adds two things the first pass left open. (i) The exact nonemptiness of `A_u` is
restated without the Weierstrass attainment of `m4*`. (ii) A precise **obstruction** (section 5):
an exact rational Kepler pair state with gap above the hit distance `d` but pair floor below `d`,
so the local hypotheses do not force the completeness margin `mu(z*) > 0`. What stays open is the
completeness gap itself (now located exactly: it is the S1 excursion floor), the read-only joins,
and the persistence of a small enclosure radius across trips (node K, not here).
**`strict_closed = false`.**

## Sources, read or quoted

| Source | Status |
| --- | --- |
| `LEAF_B.md` (A, S1, S2, R, M, P rows), `CONTINUE.md`, `three_bodies/leaves/README.md` | read |
| `B-NONH-AUDIT.md` section 2 | read |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` and `.chem.py` | read in full |
| `r2-g4-ledger-L3-p1-launch-finite-chain.md` and `.chem.py` | read in full |
| `s2-exit-margin-lipschitz.md` | read in full |
| `s2-validated-segment-floor.md` | read in full |
| `m0-pair-floor-from-spin.md` | read (the floor `r >= s^2/(2 kappa)` for `eps <= 0`) |
| `s1-compact-launch-set-interval-validation.md` | read in part (statement, the `g(x)` test, the floor) |
| `b4-a-admission-launch-chain-grazing.md` and `.chem.py` | read in full |
| `b4-a-admission-b3-turn-admission.md`, `b4-a-admission-later-crossing-hypotheses.md` | read in part |
| chemlean `docs/specs/language.md`, `every-case.md`, `sorry.md`, `orbits.md`, `growth.md` | read in part |
| CORE-c1-drift, CORE-c2-m1, CORE-c5-s2tail | **not read** here; only their summaries in `CONTINUE.md` |
| GMPS, Herman, KAM, McGehee, Chazy | **quoted** by the sources; **not read**; nothing rests on them |
| Textbook ODE continuation, IVT, fundamental theorem of calculus, Kepler turning points | **not read** from a source; named where used |
| Float runs | none; the program is exact |

No source outside the repository was read. Nothing rests on an unread source.

## Joins made by reading (no program checks them)

* **J-A.** `A_u` is **defined** here as the admitted set inside the certificate's ball,
  `A_u = {z in Sigma cap K : mu(z) >= u}`. The repo defines no `A(x)` (same H-A join as L2). The
  five slots `j_0, j_ij, j_ik, j_jk, j_R` and the thresholds `theta_*` are those of
  [s2-exit-margin-lipschitz](s2-exit-margin-lipschitz.md); the pair-floor threshold is `theta_ab = d`.
* **J-radius.** `w` is the L1 enclosure radius, `tau` the H-trans bound, `F` the H-F bound,
  `r = w + F(|rho(c)|+w)/tau`. The scalar inflation and radius bounds are section 1 of the program;
  that they describe the true crossing is L2 section 4.
* **J-label.** H-label (the far-body label is fixed on the window) is what makes `rho = |Y| - S`
  `C^1` and the crossing time unique. Read from `s2-transversal-exit-section` via L2.
* **J-flow.** The quantities checked here are the flow quantities. The program checks statements
  about numbers; that the numbers are `q, Y, u, V`, the gaps, speeds and cross products of the true
  orbit is read.
* **J-norm.** For a Jacobi pair `r = alpha q + beta Y`, `v = alpha u + beta V`, the row norm is
  `c = sqrt(alpha^2 + beta^2) <= sqrt 2`; so `|dr| <= c s1` and `|dv| <= c s2`, where `s1, s2` are
  the position and velocity parts of `dz`. Read from `s2-exit-margin-lipschitz` section 2.
* **J-vector.** The vector assembly of the cross-product bound (section 2) and of
  `|z(t) - z'| <= F|t - t'|` (section 6) is by hand. The program checks their scalar ingredients
  (AM-GM, two-term Cauchy-Schwarz, reverse triangle, and the scalar drift by `lasts`).
* **J-floor.** The pair-floor slot is the m0 floor `r >= s^2/(2 kappa)` (`s = |r x v|`) for
  `eps <= 0`, minus `d`; used in section 5. Read from `m0-pair-floor-from-spin`, `s2-exit-margin-lipschitz`.
* **J-S1.** The excursion floor (pericentre above `d` over the whole excursion) is the s1-compact
  test `(|s0| - Delta_s)^2 > g(d)`, `g(x) = 2 kappa x + 2 eps x^2`. Read, not re-proved; it is the
  input completeness needs (section 5).

## 1. The L2 statement, corrected

Fix `G = 1`, exact rational masses, a ball centre `c`, radius `w >= 0`, transversality `tau > 0`,
field bound `F >= 0`. Put

    r = w + F (|rho(c)| + w)/tau,     K = closed ball B(c, r),     theta = (|rho(c)| + w)/tau.

**Hypotheses.** H-box (every gap in `[d, Delta]`, `d > 0`), H-vel (`|v_ab| <= V_ab`), H-label (the
label `k` is fixed on the window), H-trans (`Y != 0`, `Y.V/|Y| >= tau` on `K`), H-F (`|f| <= F` on
`K`), H-enc (the true orbit passes through `z'` with `|z' - c| <= w` at time `t'` and is enclosed by
a validated tube on `[t' - theta, t' + theta]`).

**Theorem L2 (soundness).** Under these hypotheses:

1. there is exactly one `t*` with `|t* - t'| <= theta` and `rho(z(t*)) = 0`, it is outward
   (`d rho/dt >= tau`), and it is the **only** crossing in the window;
2. `|z* - c| <= w + F|t* - t'| <= r`;
3. if `mu(c) - L_j r >= u' > 0`, then `z* in A_{u'}`.

Here `L_j` is the ball Lipschitz constant of section 2. Part 3 is the loss bound `L_j r`.

**Corrections.** (a) The "first return" of L2 is the unique crossing *in the window*, not globally
the first crossing of the orbit; the global no-overshoot is L1(c) of the chain (section 7). (b) H-enc
must enclose the true orbit on the window, not only at `t'`: the point form inflates by `F theta`
(part 2), and the tube form is Theorem 1 of L2. (c) The hypotheses hold on `K = B(c,r)`, not on
`B(c,w)`. (d) `A_u` can be empty; section 4 decides exactly when.

**Proved in the program** (section 1): the inflation identity, `|t* - t'| <= theta`, the radius
bound, the admission `jz >= u1 > 0`, outwardness, and the field bound `20 M^2/d^4`.

## 2. The Lipschitz bound on the ball, proved directly

The margin is `mu = min(j_0, j_ij, j_ik, j_jk, j_R)` with

    j_0 = E_pair - E - theta_E,    E_pair = n|v|^2/2 - k/|r|,
    j_ab = |r_ab x v_ab|^2/(2 kappa_ab) - theta_ab,
    j_R = dist(|Y|, Sigma_A) - theta_R.

`E` and the thresholds are fixed, so each slot differs by the same function as the quantity named.
Write `dz = z - z'` and `|dz|` its Euclidean norm. The bounds below hold on a ball `B(c, R_K)` of
radius `R_K`: `|dz| <= R_K`. In the L2 statement the ball is `K = B(c, r)` and `R_K = r`, so the
loss is `L_j r` with the constant at `R_K = r`.

**E_pair slot.** `|Delta E_pair| <= n V |dv| + (k/d^2)|dr|`.

*Kinetic half.* `| |v|^2 - |v'|^2 | = | |v| - |v'| | (|v| + |v'|) <= 2 V |v - v'|` (reverse
triangle for squares, `|v|, |v'| <= V`); multiply by `n/2`.
*Potential half.* `|1/|r| - 1/|r'|| = ||r'| - |r||/(|r||r'|) <= |r - r'|/d^2` (reverse triangle,
`|r|, |r'| >= d`); multiply by `k`. Then the triangle inequality adds the halves.

With `|dv| <= c|dz|`, `|dr| <= c|dz|`, this gives `L_E = c (n V + k/d^2)`, a valid Lipschitz
constant of `j_0` on the ball. (The s2 leaf's `sqrt(n^2V^2 + k^2/d^4)` is at most `nV + k/d^2`, so
this is no weaker after collecting terms.)

**Floor slot.** `|Delta G| <= L_floor |dz|`, `G = |r x v|^2`, with

    L_floor(G) = Delta V ( c sqrt(Delta^2 + V^2) + (c^2/2) R_K ) / kappa_ab,

the Lipschitz constant of `j_ab = G/(2 kappa_ab) - theta_ab`.

*Proof.* Reverse triangle for norms: `| |r'xv'|^2 - |rxv|^2 | <= (|r'xv'| + |rxv|) |r'xv' - rxv|`,
and `|r x v| <= |r||v| <= Delta V`, so the first factor is at most `2 Delta V`. Bilinearity:
`r'xv' - rxv = dr x v + r x dv + dr x dv`, hence
`|r'xv' - rxv| <= c V s1 + c Delta s2 + c^2 s1 s2`
`<= c sqrt(Delta^2 + V^2) |dz| + (c^2/2) |dz|^2` by two-term Cauchy-Schwarz and AM-GM, and
`<= [ c sqrt(Delta^2 + V^2) + (c^2/2) R_K ] |dz|` since `|dz| <= R_K`. Divide by `2 kappa_ab`.

As `R_K -> 0`, `L_floor -> c Delta V sqrt(Delta^2+V^2)/kappa_ab`, the derivative constant `L_f` of
the s2 leaf. For a wide ball it is larger.

**R slot.** `|Delta j_R| <= |dist(|Y|,Sigma_A) - dist(|Y'|,Sigma_A)| <= |Y-Y'| <= |dz|`, so `L_R = 1`
(for a state-dependent `Sigma_A`, its Hausdorff Lipschitz constant plus 1).

**The minimum.** `mu` is the minimum of five slots. If `|j_a(z) - j_a(z')| <= L_a |dz|` for each,
then `|mu(z) - mu(z')| <= max_a L_a |dz|`: for the upper side take the slot attaining the minimum at
`z`; the lower side is symmetric. Hence

    L_j = max( c(nV + k/d^2),  Delta V (c sqrt(Delta^2+V^2) + (c^2/2)R_K)/kappa_ab,  1 )

evaluated at `R_K = r`, a finite algebraic function of `d, Delta, V, r, kappa, c` and the masses,
with no dynamical input beyond H-box, H-vel. This is the ball constant used in Theorem L2 part 3.

**Why this is a proof and not a citation.** The s2 leaf proves gradient bounds and leaves the mean
value inequality as a `sorry`. The argument above uses no mean value theorem and no convexity:
every step is an elementary inequality between values at `z` and `z'`. The program checks the
reverse-triangle, speed-square, inverse-distance, triangle-combination, AM-GM, Cauchy-Schwarz and
floor-assembly steps exactly. The only hand step is the vector assembly "`|dr| <= c s1`,
`|dv| <= c s2`, `|r x dv| <= |r||dv|`", the definition of the norm and of the cross product (J-norm).

## 3. The orbit stays in the ball, and the crossing is unique

**B1 (a priori bound, proved).** While the solution exists and lies in `K`, `z(t) - z' =
int_{t'}^t f(z(s)) ds`, so `|z(t) - z'| <= F |t - t'|` (fundamental theorem of calculus and
`|f| <= F`). Hence at every such `t`, `|z(t) - c| <= w + F |t - t'| <= w + F theta = r`. So the
orbit cannot leave `K` before it stops existing: at a first exit `|z(t) - c| = r` while
`|z(t) - z'| <= F|t - t'| <= F theta`, giving `|z(t) - c| <= w + F theta = r`, a contradiction.
Existence on the whole window is then supplied by H-enc/L1 (B2), not by this estimate. The program
checks the scalar drift bound (one coordinate) exactly by `lasts`: `F t - (X - X0)` and
`F t + (X - X0)` never fall from 0 when `X' = Vrate` with `-F <= Vrate <= F`. The vector version is
the named `sorry` `the_vector_fundamental_theorem_of_calculus_gives_the_drift_bound` (J-vector).

**B2 (existence, from L1).** Existence of the solution on the window is **not** derived from an ODE
continuation theorem here. It is supplied by the validated enclosure H-enc / L1: the enclosure test
already certifies that the true orbit exists on `J` and lies in the tube. This is the "tube" reading
of L2: the crossing time lies in the enclosed window, so no continuation step is needed. If only a
point enclosure at `t'` is available, the point form of L2 inflates by `F theta` and still needs the
continuation; that step is the named `sorry`
`the_flow_exists_and_is_c1_off_collisions` (section 7 of the program).

**B3 (root, proved).** `g = rho o z = |Y| - S` is `C^1` on `J` (H-label, gaps `>= d`), with
`g' = Y.V/|Y| >= tau > 0`. Write `g0 = g(t')`; `|g0| = |rho(z')| <= |rho(c)| + w = tau theta`
(`L_rho = 1`). Then `g(t' - theta) <= g0 - tau theta <= 0 <= g0 + tau theta <= g(t' + theta)`: the
window brackets the root. `g` is strictly increasing, so there is **at most one** zero; the
intermediate value theorem gives **at least one**, hence exactly one `t*`, and
`tau|t* - t'| <= |g0| <= tau theta`. The crossing is outward since `g'(t*) >= tau > 0`. The program
checks the forward crossing by `happens` (goal `g >= 0` from `g0 < 0` at rate `g' >= tau`) and
uniqueness by strict monotonicity (`g2 - g1 >= tau(t2 - t1)` and `g1 = 0` force `g2 > 0`). The full
two-sided IVT — including the case `g0 >= 0`, which `happens` does not cover — is the named `sorry`
`the_two_sided_intermediate_value_theorem_gives_the_root`.

## 4. A_u: the exact point-wise criterion, with no compactness

Let `Sigma = {rho = 0} = {|Y| = S}` and `Sigma_A` the set of section values required by A. On
`Sigma`, `j_R` is the constant `c_R - theta_R` with `c_R = dist(S, Sigma_A) >= 0`. Write
`m4(z) = min(j_0, j_ij, j_ik, j_jk)(z)` for the quadruple margin at a point `z`.

**Theorem A (point-wise criterion).** For `u > 0` and `z in Sigma cap K`,

    z in A_u    if and only if    m4(z) >= u   and   c_R - theta_R >= u.

*Proof.* `(=>)` `u <= mu(z) = min(m4(z), c_R - theta_R)`, so both hold. `(<=)` `mu(z) =
min(m4(z), c_R - theta_R) >= u`, and `rho(z) = 0` by `z in Sigma`. The program checks both halves
(`a_point_of_Sigma_lies_in_A_u_exactly_when_its_pair_margin_and_R_slot_reach_u`,
`a_point_with_pair_margin_and_R_slot_at_least_u_lies_in_A_u`). **This criterion needs no maximum
and no compactness.** ∎

**Theorem A' (the set form, and the R sign).** `A_u` is nonempty iff **some** `z in Sigma cap K` has
`m4(z) >= u` and `c_R - theta_R >= u`. In particular:

* if `c_R - theta_R <= 0`, then no point of `Sigma` qualifies when `u > 0`, so `A_u = {}` for every
  `u > 0` (program: `A_u_is_empty_when_u_exceeds_the_R_slot`,
  `the_R_threshold_condition_evaporates_when_the_R_slot_is_not_positive`);
* for the L2 certificate `Sigma_A = {S}`, `c_R = 0`, so `A_u` is empty unless `theta_R < 0` and
  `u <= -theta_R`.

**The maximum form, and why it needs attainment.** If in addition `m4` attains its maximum `m4*` on
the compact slice `Sigma cap K` (continuity plus compactness, Weierstrass, the named fact H-compact),
then `A_u` is nonempty **iff** `0 < u <= min(c_R - theta_R, m4*)`. Without attainment this closed
form can fail at `u = m4*` (a supremum not reached), which is why Theorem A above is the version
stated as the criterion; the max form is program
`the_max_form_of_the_criterion_holds_when_the_maximum_is_attained`. The first pass used the max form
as though it were unconditional; the correction is that attainment is a hypothesis, not a consequence.

## 5. Obstruction: the hypotheses do not imply the completeness margin

The parent's completeness gap is:

> **(COMP)** the true crossing state `z*` has `mu(z*) > 0`,
> so for small enough `r` the admission test `mu(c) - L_j r >= u' > 0` passes and `z* in A_{u'}`.

COMP is **not** a consequence of the leaf's hypotheses H-box, H-vel, H-trans, H-F. H-box bounds the
**current** pair gap `|r_ab| >= d` on the small ball `K`; it says nothing about the pair's
**pericentre**, and the pair-floor slot `j_ab = |r_ab x v_ab|^2/(2 kappa_ab) - d` is a lower bound
for the pericentre, not for the current gap. A state can have the current gap above `d` and the
floor below `d`.

**Exact witness.** Take a bound Kepler pair (J-floor) with `kappa = 1`, specific energy
`eps = -1/2`, pericentre `q = 1/2`, apocentre `Q = 3/2`, hit distance `d = 1`. Both turning points
satisfy the energy-spin relation `h^2 = 2 kappa x + 2 eps x^2` with `h^2 = 3/4` (program:
`the_obstruction_state_is_a_bound_kepler_pair`:

    2*1*(1/2) + 2*(-1/2)*(1/2)^2 = 3/4 = 2*1*(3/2) + 2*(-1/2)*(3/2)^2 ).

At the apocentre the gap is `Q = 3/2 >= 1 = d`, so H-box holds there, but the pair floor is
`h^2/(2 kappa) = 3/8 < 1 = d`, so

    j_ab = 3/8 - 1 = -5/8 < 0 <= u'

(program: `the_pair_floor_is_below_the_hit_distance_while_the_gap_is_above_it`,
`the_local_gap_hypothesis_does_not_force_the_completeness_margin_positive`). The witness is a
**pair** state; it embeds in a three-body state at a transversal `S`-crossing by taking the third
body at `S` with the label fixed (H-label) and choosing `V` (H-vel), `tau` (H-trans) and `F` (H-F)
to hold with room, since those are independent bounds. So `mu(z*) < 0` is consistent with every
local hypothesis: the leaf **cannot** prove COMP from its hypotheses, whatever the certificate does.

**What the missing input is.** COMP is the statement that the pericentre of the inner pair stays
above `d` over the **whole next excursion** — the s1-compact launch test
`(|s0| - Delta_s)^2 > g(d)`, `g(x) = 2 kappa x + 2 eps x^2` (J-S1), whose boundary is the S1 grazing
band, is a **sufficient** certificate for it, up to the drifts `Delta_s, Delta_eps`; the converse is
not shown. It is a node-S1 output. The second obstruction is the energy slot: `j_0 = E_pair - E -
theta_E` can be negative even with a cleared pair floor, since `E_pair - E = -E_outer` and `E_outer`
need not be below `-theta_E`. And the third is the sign condition of Theorem A' (`theta_R < 0`).
So COMP is the conjunction of three S1/S2-side conditions; it is a genuine dynamical input, not a
consequence of the local certificate. This is the precise obstruction: the gap is real and exactly
located, and it is **not** closed and **not** claimed here.

## 6. The chain: L3 proved as an induction

Fix a witness `w = (k, T_1..T_k, B_0..B_k)` with `B_0 = x` and strictly ordered time intervals.
**L1** (hypothesis): a validated enclosure of the true flow from `B_{i-1}` to `B_i`, giving (a) the
tube on `[t_{i-1}, t_i]`, (b) existence of an outward crossing `t_i in T_i` with `X(t_i) in B_i`, and
(c) **no outward crossing of `S` in `(t_{i-1}, t_i)`**. **L2** (hypothesis): `B_i` is admitted, i.e.
section 1 with `B_i in A_{u'}`.

**Theorem C (chain).** If L1(c) and L2 hold at every step, then for every `i`:

    Q(i):  X on [0, t_i] lies in the union of the tubes; X(t_i) in B_i; B_0..B_i admitted;
           the outward crossings of S on [0, t_i] are exactly t_1..t_i.

*Proof.* Induction on `i`. Base: `X(0) = x in B_0`, and `B_0` is admitted (A.FAM). Step: L1(a)
encloses `X` on `[t_{i-1}, t_i]`; with `Q(i-1)` the union covers `[0, t_i]`. L1(b) puts `X(t_i) in
B_i` and makes `t_i` an outward crossing. L1(c) says no outward crossing lies strictly between
`t_{i-1}` and `t_i`, so the crossing list grows by exactly one. L2 admits `B_i`. This is `Q(i)`. ∎

The program proves the **bookkeeping** of this induction as `repeats`
(`the_chain_claim_is_the_induction_on_the_witness` keeps `enc = adm = cross = step` and `e >= 0`
under a step that adds one enclosure, one admission, one listed crossing and a positive time). The
induction on the flow itself — that L1(a)+(b)+(c) and L2 give `Q(i)` — is by hand (Theorem C); it
is not modelled in chemlean, which has no flow. The step list *is* L1(c)+L2; the only `each` is the
strictly ordered witness times `dt > 0`. Both are hypotheses, listed in the evidence, not `sorry`s.

**The three L3 corrections, kept.**

1. **True orbit.** L1 encloses the true flow, not an approximating orbit; `Q(i)` is about `X(t)`.
2. **No skipped crossing.** Without L1(c) an outward crossing can sit inside a tube unchecked and
   the claim "the entire past is admitted" fails. The program shows the crossing count can exceed
   the chain length (`without_the_next_crossing_property_the_chain_undercounts`) and equals it with
   L1(c) (`with_the_next_crossing_property_the_chain_length_is_the_crossing_count`).
3. **`k` is not the trip count.** The chain index counts outward crossings of `S`; the M/S trip index
   counts inner turns. Two `S`-crossings bracket many inner turns (program:
   `the_chain_index_is_not_the_dynamical_trip_count`). And `k` is part of the witness: with shrinking
   trip times a chain of any length fits in bounded time
   (`the_chain_length_is_not_bounded_by_the_time_it_reaches`).

## 7. What the lemma gives, node by node

* **A.** Membership is exact and decidable given the certificate: `A_u` is empty or not by Theorem A'
  (point-wise, no interval test, no compactness).
* **S2.S1 launch admission (r11).** One launch is admitted with the loss `L_j r`, all three parts of
  Theorem L2 shown, and the two L2 `sorry`s replaced: the Lipschitz bound by the direct proof of
  section 2, the orbit-stays/root by section 3. The replacement is conditional on L1 (H-enc) and the
  three analytic facts now held as named `sorry`s (IVT, vector FTC, flow continuation); it is not a
  formalization of them.
* **L3 finite chain (r12).** The induction is proved, not assumed; L1 and L2 stay as named
  hypotheses; the three corrections are incorporated.

**Soundness versus completeness.** r11 and r12 are the **soundness** direction the ledger needs:
*accept implies the conclusion*. That direction is fully proved here (conditional on L1 and the
three named analytic `sorry`s). The reverse — that a certificate exists, i.e. COMP — is a separate
obligation
(T3 / node S1), and section 5 shows it is not a consequence of this leaf's hypotheses. So the
conclusion is: **launch admission is sound and finitely composable, up to the completeness gap,
which is now a precise obstruction rather than an unproved step.**

## 8. What is not shown, the named `sorry`s, and the joins

* **Completeness (COMP).** Section 5: not implied by H-box / H-vel / H-trans / H-F, with an exact
  witness. It is the S1 excursion floor plus the energy slot plus the `theta_R < 0` sign — a
  node-S1/S2 input, dynamically true or false per orbit. Not proved and not claimed.
* **H-compact.** Removed from the criterion (Theorem A needs no maximum). It is needed only for the
  closed max form of Theorem A'. Standard Weierstrass, not formalized.
* **Three analytic facts**, not read from a source and not formalized, held as named `sorry`s in
  section 7 of the program: the two-sided intermediate value theorem (the program shows only the
  monotone forward crossing via `happens`); the vector fundamental theorem of calculus giving
  `|z(t)-z'| <= F|t-t'|`; and existence plus `C^1` regularity of the flow off collisions. The last
  is supplied by L1 on the window (B2); the point form still needs a continuation theorem. The
  independent sibling `b4-m1-margin-c8-l1-l2-l3-launch-chain` holds the same kind of analytic
  content as named `sorry`s.
* **J-flow, J-norm, J-vector, J-A, J-radius, J-label, J-floor, J-S1.** Listed at the top; joined by
  reading or proved by hand.
* **No infinite chain, no last outward leg, no T3.** A finite chain proves only the prefix `[0,t_k]`;
  it does not prove an infinite chain, that `B_k` is the last crossing (P1), or coverage of every
  rational input (T3). Those are other nodes.
* **Node K.** The uniform bound on the enclosure radius `w` across all trips is not shown; each trip
  recomputes `mu` at its own centre, so the losses are not summed, but `w` must be small at each
  trip. That is K, not this leaf.

## 9. Exact checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-launch-chain.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-launch-chain.chem.py
```

Recorded result:

* `uv run chemlean`: prints `done`, then
  `b4-a-admission-launch-chain.chem.py: not finished (42 theorems; resting 3 on sorry, 36 on
  assumptions)`. The `not finished` is correct: the three named `sorry`s are unfinished.
* `--sorries`: the same line, and exactly three gaps, each named and with its statement:
  `the_two_sided_intermediate_value_theorem_gives_the_root`,
  `the_vector_fundamental_theorem_of_calculus_gives_the_drift_bound`, and
  `the_flow_exists_and_is_c1_off_collisions`. Nothing else is listed. The 36 "assumptions" are the
  `given`/`throughout`/`each` hypotheses of `show`, `repeats`, `lasts` and `happens`, each named in
  sections 2, 3 and 6 (H-box, H-vel, H-trans, H-F, L1(c), L2, the drift bounds, and the exact
  arithmetic of the section-5 witness).
* `uv run ruff check` and `uv run ruff format --check` on the program: both pass.
* No float run. The program is exact rational arithmetic. `--sorries` on
  `general_theorem.chem.py` was not run: no file there was changed. No node closes;
  **`strict_closed = false`**.

## 10. What this leaf closes and does not close

Closes as a proof (up to the joins above and the three named analytic `sorry`s): the L2 Lipschitz
`sorry`, the L2 orbit-stays/root `sorry` (reduced to L1's existence and the named IVT/vector-FTC/
continuation `sorry`s), the L3 chain `sorry`, the exact point-wise emptiness condition for `A_u`
(with no compactness), and a precise obstruction showing why completeness is not deducible from
the local hypotheses. It leaves open the completeness gap (located as the S1 excursion floor plus
the energy slot plus the `theta_R < 0` sign), the three named analytic `sorry`s, H-compact (now
needed only for the max form), node K, and the infinite/last-leg/T3 obligations. It edits only its
two owned files and adds no chemlean rule. **`strict_closed = false`.**
