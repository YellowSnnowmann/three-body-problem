# b4-m1-margin-a4: no open certificate on M1 outside H

Group `m1-margin`, node M1 outside H. Covers inventory residual **m1-margin-r9** ("X not a
limit of int(B)", [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6). Supersedes the r9 status of
[b4-m1-margin-negative-04](b4-m1-margin-negative-04-herman-neighbourhood.md) and joins
[c1-c5](c1-c5-local-herman-implies-no-open-B-certificate-on-M1.md) (the stable set) and
[c1-a4](c1-a4-tangency-class-has-no-open-certificate.md) (the scaling law). It edits no old
leaf. Program: [the checks](b4-m1-margin-a4-no-open-certificate-on-m1.chem.py)
(`uv run chemlean` then `--sorries`: 44 theorems; 13 rest on `sorry`, 8 named; 31 exact finite
checks pass). The polar band H is excluded; the H interface is section 7.

**Status: proved-conditional, `strict_closed = false`.** Three parts.

* **A. Stable set near the GMPS horseshoe X.** Under J-SEC, J-WIN and J-LS+, `int B` misses
  `W^s(X)` and therefore `cl(W^s(X))` (Theorem A). Every step is shown; the joins are named.
  **New in this round:** J-WIN and J-LS+ are now **read** from GMPS, not merely quoted
  (section 1, sources table), so Theorem A no longer rests on an unread source. J-SEC stays
  textbook (a5 shows it cannot be stated in chemlean).
* **B. Tangency class `T_d`.** The Newton flow scales: `mu(s_lam x) = lam mu(x)`. At any point
  of `T_d`, `lam < 1` hits and `lam > 1` is `B_strict` with floor `lam d`, so no open test is
  sound for HIT, NOHIT, `B_strict` or `T_d` there, and `int(T_d)` is empty (Theorem B). This is
  unconditional modulo the flow scaling law. No derivative hypothesis.
* **C. The precise obstruction (new, the main content).** Conditional on the read join J-OFF, the
  residual r9 (`X cap cl(int B) = empty`) is **not determined** by the strip data that H1
  constrains. GMPS's H1 says `F(V_n) = H_n` homeomorphically on the strip families; H2's cone
  condition is asserted only at points of the strip unions, and J-WIN and J-LS+ speak only about
  points that stay in the windows. So none of that data constrains where a point goes when it
  **leaves** the strips. Two finite models share the same strip map (`F(v_i) = h_i`, H1's
  clause; `F(h_i) = v_i`, added so the finite strip union is invariant) and the far region `f`,
  and differ only on the leaving cell: in ESC it escapes and r9 holds, in TRAP it is trapped in a
  bounded region accumulating on `X` and r9 fails (section 3). The strip model has two strip
  families but no H2 cone condition, no infinite strip families and no full shift (its `X` is four
  periodic points, the finite shadow of the horseshoe); the three-cell model is the minimal
  abstract instance. So the non-implication is conditional on J-OFF, including the reading that
  H2, J-WIN and J-LS+ constrain only strip/window points; the faithfulness of the finite models to
  that data is exactly J-OFF, asserted, not shown. It shows r9 needs a new dynamical input (the
  off-window / parabolic behaviour); more symbolic dynamics cannot settle it.

A precise correction to the task's wording. The task writes "prove `int(B)` misses
`cl(W^s(X))`; equivalently no point of X is a limit of `int(B)`". These are **not** equivalent
in point-set terms. Theorem A gives the left statement; the right one is
`X cap cl(int B) = empty`, the neighbourhood statement, and it is strictly stronger (section 5
and the finite model in the program). Part C explains why the neighbourhood statement is not
reachable from the read structure.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara), *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem* | **read in part, in this task** (ar5iv HTML fetched and searched; spot-checked verbatim against the local text `/home/ubuntu/gmps-src/gmps.txt` lines 1890-2000). Read: the abstract; the section list; Theorem 1.4 and its statement of `X ~ N^Z x T`; Theorem 6.1 (the conjugacy `h: X -> Sigma` under H1, H2) and H1 (the strip families `H_n -> {p=0}`, `V_n -> {tau=0}`, `F(V_n) = H_n`); H2 (the cone condition on the strip unions); Proposition 6.4 (the strips); Theorem 6.3; the passage at the end of section 6 on the symbol steering proximity to infinity; the section 2.5 outline. **Not read:** the detailed proofs of sections 7 to 12 (the parameterization, the Melnikov potential, the normal form, the strip and cone estimates). |
| [c1-c5](c1-c5-local-herman-implies-no-open-B-certificate-on-M1.md) and its program | **read in full.** Theorems 1, 5, 6, 7; Corollaries 2, 8; sections 5, 7. The spine of Theorem A. |
| [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md) and its program | **read in full.** Lemma S, Corollary, Theorem 1, Corollary 2, section 2 (scaling). The spine of Theorem B. |
| [c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) | **read in full.** Section 6 states `c1-a2-T` ("`T_d` has empty interior"), open there; Theorem B answers it for open tests. |
| [c2-m1-a4](c2-m1-a4-no-open-certificate-near-the-horseshoe.md) | **read in full.** Setting of X, joins J-top/J-sym/J-G/J-S, Corollary 5. |
| [b4-m1-margin-negative-04](b4-m1-margin-negative-04-herman-neighbourhood.md) | **read in full.** Its Theorems 1 to 5, `J-PAR-inf`, and the recognition that `X cap cl(int B)` is stronger than Theorem A. |
| [b4-m1-margin-a5](b4-m1-margin-a5-jhw-jsec-textbook.md) | **read in full.** J-SEC and J-HW: textbook, and not statable in chemlean (its section 3.1). |
| [CORE-c1-drift](CORE-c1-drift.md), [CORE-c2-m1](CORE-c2-m1.md) | **read.** Their verdicts on c1-a4, c1-c5, c2-m1-a4. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 | **read.** Node M1, the r9 row, "no node closed". |
| Herman, *Some open problems in dynamical systems*, ICM 1998, section 7 | **quoted, not read by me.** c1-c5 reports reading sections 6 to 7.3. Used only in section 4, as the earlier name for the positive branch. |
| K6 (turn sandwich, Corollary E), K3 (margin from diameter bound) | **quoted, not read by me.** Via c1-a2 and c1-c5. |
| Baldoma-Giralt-Guardia arXiv:2312.13819, Thm E | **quoted, not read.** Evidence only; nothing rests on it. |
| Wiggins, *Global Bifurcations and Chaos* (1990), Thms 2.3.3, 2.3.5 | **quoted by GMPS, not read by me.** GMPS cite it for the horseshoe coding that J-WIN names. |
| Liouville, Baire, Poincare recurrence, Picard-Lindeloef, the Kepler problem | textbook, **recalled, not read in repo form.** Named `sorry` where used. |

No float run is used. Joins that no program checks: J-SEC, J-WIN (read), J-LS+ (read),
J-margin, J-Liouville, the flow scaling law (hand proof in section 2), uniqueness of the
collision-free flow, the reading of "open certificate", and the reading J-OFF that H1/H2/J-WIN/
J-LS+ constrain only strip/window points and leave the off-strip image free, including the
faithfulness of the finite models to that data (section 3).

## 0. Setting and words

Fix the masses, `G`, and a negative energy `E`. `L` is the reduced section (fixed energy and
angular momentum, rotation divided out; a 4-manifold by the c1-c3 count), and "open" means
open in `L`. `P` (or a power `P^M`) is the return map of `L`. `X` is the GMPS invariant set,
hyperbolic, homeomorphic to `N^Z x T` (GMPS Theorem 1.4, read).

* **M1** is the region of starts with NOHIT at some `d`, the same inner pair at every turn, and
  no positive-speed escape (LEAF_B, node M1).
* **B** is the set of starts of M1 with bounded forward diameter. It is forward invariant: a
  time shift does not change a limsup. By **J-margin** (K6 Cor E, K3) membership of `B` is the
  same as a common turn margin with no final departure.
* **A sound open certificate** is an open set `U` accepted by a rule sound for every point of
  `U`. The largest one on the section is `int B` (c1-c5 Theorem 1).
* **Full start space.** For Theorem B only, a "start" is any `(q, v)` with all gaps positive,
  and "open" means open in that space. This is c1-a4's setting.
* **HIT / NOHIT / B_strict / T_d.** With `mu(x) = inf over t >= 0 of the least gap` and a hit
  distance `d > 0`: HIT is `mu < d`; NOHIT is `mu >= d`; B_strict is "global in forward time,
  bounded, `mu > d`"; `T_d` is "global in forward time, bounded, `mu = d`".
* **`X+` and `W^s(X)`.** `X+` is the set of points whose forward `P^M`-orbit stays in the
  windows `Q_k` (k in N). `W^s(X) = union over m >= 0 of P^{-mM}(X+)`. Since `X` is inside
  `X+`, it is inside `W^s(X)`.
* **The windows, read.** GMPS build the return map on a section `Q_delta^2` with horizontal and
  vertical strip families `H_n`, `V_n` (H1), with `H_n -> {p=0}` and `V_n -> {tau=0}` in the
  Hausdorff distance and `F(V_n) = H_n` homeomorphically (Proposition 6.4, read). The coding
  `h: X -> N^Z` of Theorem 6.1 is the conjugacy; the symbol of a point records the proximity of
  its strip to the invariant manifolds of infinity.

## 1. Theorem A: int B misses the stable set of X

**Theorem A.** Assume J-SEC, J-WIN and J-LS+. Then `int B` misses `W^s(X)`, and therefore
`cl(W^s(X))`.

*Proof.* This is c1-c5 Theorem 7; I go over it because everything on the X side rests on it.
Suppose `y` is in `int B` and `P^{mM} y` is in `X+` for some `m >= 0`. Put `V = int B` and
`z = P^{mM} y`.

1. **`V` is forward invariant.** `P` is open (J-SEC) and `P(B)` lies in `B`. So `P(V)` is an
   open set inside `B`, hence inside `V`; likewise for `P^M`. Thus `z` lies in `V`.
   (Program: `an_open_map_keeps_the_interior_of_a_forward_invariant_set`.)
2. **A cylinder in `V`.** `V cap X+` is open in `X+` and contains `z`. By J-WIN its image under
   the itinerary `iota` is open in `N^N` and contains `s = iota(z)`, so it contains the cylinder
   of all sequences agreeing with `s` on `k < n`, for some `n`.
3. **An unbounded sequence in the cylinder.** Let `t_k = s_k` for `k < n` and `t_k = k` for
   `k >= n`. Then `t` is in the cylinder; and for every bound `K` the index `n + K + 1` carries
   a symbol above `K`. (Program: `every_cylinder_holds_an_unbounded_sequence`.) By J-WIN (onto)
   there is `z'` in `V cap X+` with `iota(z') = t`.
4. **`z'` escapes.** `P^{kM} z'` lies in the window `Q_{t_k}`. By J-LS+ its excursion reaches
   `R -> infinity` along `t_k -> infinity`. The diameter is at least `R/2` (section 5), so the
   forward diameter is unbounded and `z'` is not in `B`. But `z'` lies in `V`, which lies in
   `B`. Contradiction. So `V cap W^s(X)` is empty.
5. **Closure.** `V = int B` is open and misses `W^s(X)`, so it misses `cl(W^s(X))`.
   (Program: `an_open_set_missing_a_set_misses_its_closure`.) []

**Corollary A'.** No open sound certificate accepts a point of `cl(W^s(X))`. *Proof.* If `p`
lies in `cl(W^s(X))` and in an open `U` inside `B`, then `p` lies in `int B`, contradicting
Theorem A. (Program: `no_open_certificate_accepts_a_point_of_a_set_that_misses_the_interior`.)
[]

**The joins, and their new source status.**

* **J-WIN (read).** GMPS Theorem 6.1 gives a homeomorphism `h: X -> Sigma = N^Z` conjugating
  `F|X` to the shift, and H1 (Proposition 6.4) gives the strip families. The forward itinerary
  `iota: X+ -> N^N` is then continuous, open and onto by the standard horseshoe coding GMPS cite
  (Wiggins, Thms 2.3.3 and 2.3.5). This is the statement Theorem A step 2 and step 3 use. It is
  a join by reading; it is not machine-checked.
* **J-LS+ (read).** GMPS state, at the end of section 6, that the symbol records the proximity
  of the strip to the invariant manifolds of infinity, "the larger the symbol the closer the
  strip is to the invariant manifolds", so "these points get closer to infinity". Theorem A step
  4 needs only the qualitative form "unbounded forward symbol gives unbounded excursion"; the
  quantitative `R >= B_k before the next return` is c2-m1-a2's stronger LS and is not needed
  here. Read, not machine-checked.
* **J-SEC (textbook).** The return map of a transverse section of a smooth flow is a local
  diffeomorphism, hence open and injective. b4-m1-margin-a5 writes the standard proof (quotient
  manifold, regular value, flow box, implicit function, Liouville / Marsden-Weinstein) and shows
  in its section 3.1 that no chemlean program can state it. So it stays a named `sorry`, and
  `strict_closed` is false whatever effort is spent.

## 2. The scaling law and Theorem B

**Lemma S.** For `lam > 0` put `s_lam(q, v) = (lam q, lam^(-1/2) v)`. If `(q(t), v(t))` solves
Newton's equations without collision, then `y(t) = lam q(lam^(-3/2) t)` solves them without
collision, with start `s_lam(q, v)`. Hence `Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x)`.
*Proof.* Chain rule: `y' = lam^(-1/2) q'`, `y'' = lam^(-2) q''`. The force is homogeneous of
degree `-2`, so `y''` is the force at `y`. Uniqueness identifies the orbits. (Program:
`the_force_is_homogeneous_of_degree_minus_two`, `the_scaling_maps_form_a_group`,
`the_chain_rule_exponents_are_exact`; the flow scaling is the named `sorry`
`the_flow_scales_with_the_start`.)

**Corollary S.** `mu(s_lam x) = lam mu(x)`; the scaled orbit is global exactly when `x`'s is;
boundedness is preserved; the energy scales as `E(s_lam x) = E(x)/lam`, keeping its sign.
(Program: `gaps_scale_linearly`, `the_minimum_gap_scales`.)

**Theorem B.** Let `x` be in `T_d`. Then: (1) for `lam < 1`, `s_lam x` has HIT; for `lam > 1`,
`s_lam x` is `B_strict` with floor `lam d`; and `s_lam x -> x` as `lam -> 1`. (2) No open set
containing `x` is sound for HIT, NOHIT, `B_strict`, or `T_d`. (3) `int(T_d)` is empty.
*Proof.* `mu(s_lam x) = lam d`; `lam < 1` gives `mu < d` (HIT), `lam > 1` gives floor `lam d`
above `d` (B_strict, global and bounded by Corollary S); `lam -> s_lam x` is continuous and the
identity at `1`. Any open `U` around `x` contains `s_lo x` (`lo < 1`, HIT) and `s_hi x`
(`hi > 1`, B_strict), so `U` is contained in none of the four truth sets; and `mu(s_lam x) != d`
for `lam != 1`, so no point of `T_d` is interior. (Program:
`the_tangency_dichotomy`, `every_open_interval_around_one_holds_both_fates`,
`no_open_interval_around_td_is_sound_for_any_of_the_four_predicates`,
`the_tangency_class_has_empty_interior`.)

This uses no derivative hypothesis. It answers `c1-a2-T` for open tests in the full start space.
`T_d` is not empty (the elliptic Lagrange orbits, c1-a4 section 5, read); that example is not in
M1 and is not used here.

## 3. The precise obstruction: r9 is not implied by the strip data H1 constrains

This is the new content. The residual r9 is `X cap cl(int B) = empty`: no point of `X` is a
limit of bounded orbits. The previous attempts reduced it to a local Herman question or to
`J-PAR-inf` (negative-04). Here it is shown, conditional on the read join J-OFF, that r9 is
**not determined** by the strip data H1 constrains, so those reductions are not the whole story:
r9 needs a genuinely new input.

**The reading (a join).** GMPS verify H1 and H2 for the return map `F = Psi~` (Theorem 6.3,
read). H1 says: there are strip families `{H_n}`, `{V_n}` with `H_n -> {p=0}`, `V_n -> {tau=0}`
and `F(V_n) = H_n` homeomorphically. H2 is a cone condition asserted only at points of
`union_n V_n` and `union_n H_n`. J-WIN is about the itinerary on `X+`, and J-LS+ about the
excursion of points whose orbit stays in the windows. **All four are statements about the
strip/window set.** They say nothing about `F(p)` for a point `p` of the section that is
**outside** it: such a point's orbit leaves the strip region, and where it goes is not
constrained. The symbolic coding, the conjugacy and the window itineraries all live on the strip
set. Call this join **J-OFF**: the off-strip image of the return map is free.

**Theorem C (the obstruction).** r9 is not determined by the strip data that H1 constrains.
There are two return maps, `F_ESC` and `F_TRAP`, that keep the same strip data and the same far
bounded region `f`, such that r9 holds for one and fails for the other. **Limitation (this is not
closure).** The strip model carries H1's strip map in finite form but has no H2 cone condition,
no infinite strip families and no full shift (its `X` is four periodic points, the finite shadow
of the horseshoe); the three-cell model is the minimal abstract instance. Neither model satisfies
J-WIN or J-LS+ (both concern points that stay in the windows). The step from these finite models
to the actual H1/H2 return map is exactly the read join J-OFF, including its faithfulness
reading; that step is asserted, not shown. So the non-implication holds conditional on J-OFF.

*The strip model (the main one).* Take a section with vertical strips `v0, v1`, horizontal strips
`h0, h1`, a far bounded region `f`, and a leaving cell `t`, with the topology whose open sets are
`{}, {t}, {f}, {f, t}, {v0, v1, h0, h1, t}, S` (checked to be a topology). The return map on the
strips is `F(v_i) = h_i` (H1's clause `F(V_n) = H_n` in finite form) and `F(h_i) = v_i` (an added
choice, not an H1 hypothesis, making the strip union `X = {v0, v1, h0, h1}` invariant, four
periodic points). Both models have this same map on every strip and `F(f) = f` on the far region;
they differ only on `t`:

* `F_ESC(t) = e` (the leaving cell escapes off the section). `B_ESC = {v0, v1, h0, h1, f}`;
  `int(B_ESC) = {f}`; `cl(int B_ESC) = {f}`, which misses `X`. So r9 **holds**.
* `F_TRAP(t) = t` (the leaving cell is trapped). `B_TRAP = S`; `int(B_TRAP) = S`;
  `cl(int B_TRAP) = S`, which contains `X`. So r9 **fails**: an open set of bounded orbits
  accumulates on the strip union, and it is an open sound certificate there.

*The three-cell model (minimal).* On `{x, f, t}` with opens `{}, {t}, {x, t}, {f}, {f, t},
{x, f, t}`, both maps fix `F(x) = x` and `F(f) = f` and differ only on `t` (escape or trap); the
same two conclusions follow with `X = {x}`. This is the smallest instance of the same freedom,
without strips. (Program: `the_strip_model_is_a_topology`,
`the_strip_model_realises_the_h1_strip_map`,
`the_strip_models_agree_on_every_strip_and_on_the_far_region`,
`in_the_strip_escape_model_no_open_bounded_set_accumulates_on_the_strip_union`,
`in_the_strip_trap_model_an_open_bounded_set_accumulates_on_the_strip_union`,
`the_h1_strip_map_does_not_decide_the_neighbourhood_statement`,
`the_obstruction_model_is_a_topology`,
`the_horseshoe_point_is_closed_and_the_far_region_does_not_accumulate_on_it`,
`the_escape_and_trap_models_agree_off_the_leaving_cell`,
`in_the_escape_model_no_open_bounded_set_accumulates_on_the_horseshoe_point`,
`in_the_trap_model_an_open_bounded_set_accumulates_on_the_horseshoe_point`,
`the_window_structure_does_not_decide_the_neighbourhood_statement`.)

**Consequence.** The two models realise the two branches of r9 on the same strip data. So,
conditional on J-OFF, no argument from the strip data H1 constrains — nor from the strip map,
which H1 does constrain — can decide r9. A proof of r9 must use the off-strip behaviour — the
`J-PAR-inf` input of negative-04 (the parabolic structure at infinity), which the read parts of
GMPS do not provide. A refutation must exhibit the trap: an open set of bounded orbits attached
to `X` off its stable set.

**Why the trap is not forbidden by the other joins.** `J-LS+` is about points of the windows
whose orbit **stays** in the windows; the trap cell `t` is off the windows, so `J-LS+` does not
constrain it. `J-WIN` is about the itinerary on `X+`, which is the forward-invariant window set;
the trap is outside `X+`. So the trap is consistent with J-WIN and J-LS+ as read. (It is not
claimed to be realised by the three-body problem; it is a model of the hypothesis set.)

## 4. Relation to the Herman reduction (why this is not a repeat)

negative-04 and c1-c5 proved the equivalence: the **positive** branch of r9 (`X` meets
`cl(int B)`) is equivalent to "an open set of non-wandering points accumulates on `X`", a local
negative answer to Herman's question, and the negative branch follows from `J-PAR-inf` plus
`J-MEAGRE`. That is an equivalence to a known hard question.

Theorem C is a different statement, and more decisive about the state of knowledge: conditional
on J-OFF, it shows r9 is **not determined** by the strip data H1 constrains (nor by the strip
map, which H1 does constrain). The Herman equivalence says *what r9 is equivalent to*; Theorem C
says *r9 cannot be decided from the strip/window data read so far, whatever its truth*. Both can
hold at once, and they do: the missing input for r9 is exactly the off-window input that Herman's
question and `J-PAR-inf` name, and Theorem C shows no argument from the window constraints alone
substitutes for it. This is why the escalation's "do not repeat the reduction" is met: the
reduction is kept but is no longer the whole account of r9.

## 5. The point-set core, checked

**Proposition 5.1 (the gap is real).** Theorem A gives `int B` misses a closed set containing
`X`; the neighbourhood statement `X cap cl(int B) = empty` is strictly stronger. *Model.* On
`{0, 1, 2}` with opens `{}, {1}, {0,1}, {1,2}, {0,1,2}`: `G = {0,1}`, `W = {2}`, `X = {2}`.
Then `int G = {0,1}` misses `cl(W) = {2}`, but `cl(int G) = {0,1,2}` contains `2`. (Program:
`the_stable_set_exclusion_does_not_give_the_neighbourhood_statement`.)

**Proposition 5.2 (the equivalence).** In any space, some open `R` with `X` inside `R` and
`R cap int B = empty` exists iff `X cap cl(int B) = empty`. (Program:
`a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior`, every topology on
4 points, every `X`, every `B`.)

**Proposition 5.3 (the certificate equivalence).** A start has an open sound certificate iff it
is in `int B`. (Program: `an_open_certificate_exists_exactly_at_interior_points`, every topology
on 4 points.)

## 6. Diameter geometry (the step Theorem A uses)

**Lemma D.** In Jacobi coordinates with the inner pair's barycentre at the origin and the outer
body at distance `R`, the least outer-to-inner distance is at least `R - r` (`r` the inner gap),
so the diameter `S >= max(r, R - r) >= R/2`. (Program:
`the_diameter_is_at_least_half_the_outer_radius`, exact rational data;
`a_far_excursion_beats_every_diameter_bound` records that `B_k -> infinity` forces `limsup`
diameter infinite.)

## 7. What this does not say, and the H interface

1. **No rational start is decided.** Theorem B is topological, about all starts near a `T_d`
   point. Theorem C is a non-implication, not a statement about any orbit.
2. **Full space versus section.** Theorem B is about the full start space, where the scaling law
   acts; on a fixed energy level the scaling changes the energy, so it does not give
   `T_d cap int_L(B) = empty`. Theorem A and Theorem C are section statements.
3. **Equal inner masses.** GMPS needs an unequal pair, so `X`, `X+` and the stable set need an
   unequal inner pair; for an equal inner pair only Theorem B and the point-set facts apply.
4. **The polar band H.** Excluded. The polar band (high angular momentum, unequal inner pair) is
   owned by the H fleet. This leaf proves nothing about H and depends on nothing in H. If H
   supplies a bounded-diameter set of M1 starts on its band, that is a certificate only if it
   has interior in `L`; Theorem A then does not apply to it, because its band lies apart from
   `cl(W^s(X))` as read in c2-m1-a4 section 5 (a join by name, not checked).
5. **No float, no interval test.** No numerical evidence is used.

## 8. Sorries and joins, by name

From the program (`--sorries` lists these 8):

1. `solutions_of_the_collision_free_field_are_unique` — uniqueness of the maximal collision-free
   Newton orbit (Picard-Lindeloef), textbook, recalled not read.
2. `the_flow_scales_with_the_start` — Lemma S (hand proof in section 2; the program checks only
   its algebraic core).
3. `margin_and_stay_is_membership_of_B` — J-margin (K6 Cor E, K3), quoted.
4. `the_return_map_is_open` — J-SEC, textbook; a5 section 3.1 shows it is not statable in
   chemlean.
5. `forward_itinerary_is_open_onto_the_full_shift` — J-WIN, **read** (GMPS Thm 6.1, Prop 6.4).
6. `a_large_symbol_means_a_far_excursion` — J-LS+, **read** (GMPS, end of section 6).
7. `interior_of_B_is_nonwandering` — J-Liouville, textbook; used only for the Herman reading of
   the positive branch.
8. `the_off_window_fate_is_free` — J-OFF, **read**: H1 (`F(V_n) = H_n`), H2 (the cone condition
   on the strip unions), J-WIN and J-LS+ all constrain only strip/window points, so the image of
   a point that leaves them is free. This join is also the faithfulness reading of the finite
   strip and three-cell models, and it is asserted, not shown.

Theorems waiting on these: `interior_of_B_misses_the_stable_set_of_X` (2,3,4,5,6),
`no_open_certificate_accepts_a_point_of_the_stable_set`, `no_open_test_is_sound_at_a_point_of_T_d`
(1,2), `the_neighbourhood_statement_is_not_implied_by_the_window_structure` (8, and the models),
`no_open_certificate_on_m1_outside_h` (all). The other 31 theorems are exact finite checks.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-a4-no-open-certificate-on-m1.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a4-no-open-certificate-on-m1.chem.py
```

Both report: `not finished (44 theorems; resting 13 on sorry)`. `--sorries` lists the eight
sorries of section 8. The 31 non-resting theorems are exact finite checks (scaling algebra and
homogeneity, the mu-scaling dichotomy, the interval model of the `T_d` obstruction, the 355
topologies of point-set logic, the strip and three-cell obstruction models of section 3, the
cylinder unbounded-sequence step, and the diameter geometry). No float literal appears. Nothing
here modifies `general_theorem.chem.py` or chemlean.
