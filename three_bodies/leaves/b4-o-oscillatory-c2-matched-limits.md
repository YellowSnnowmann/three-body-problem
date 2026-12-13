# b4-o-oscillatory-c2-matched-limits: two matched parabolic legs and the genuine return

Lemma b4-o-oscillatory-c2-matched-limits. Serves group **o-oscillatory** (nodes O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residual covered: **o-oscillatory-r12** ("matched `Z`").
Kind: source discharge of [note 41](../../notes/41-b-matched-limits.md) sections 2 to 3, with the
phase join of [note 142](../../notes/142-b-safe-matches.md) section 2 and
[note 39](../../notes/39-b-reentry.md) section 4, and the cross-node interface to O3/H3.
Program: [b4-o-oscillatory-c2-matched-limits.chem.py](b4-o-oscillatory-c2-matched-limits.chem.py)
(28 theorems; 11 resting on a named `sorry`, 16 on stated assumptions, 1 on nothing).

Status: **proved-conditional.** The matched limits are proved by hand (note 41 sections 2 to 3), and
the four slow-data rates of note 41 section 2 are now **derived** in the program from the two tidal
force bounds instead of taken whole from the note. The one open reduction left by the previous
attempt is **resolved**: it was the sufficiency reading "equal `Z` forces a connecting orbit", and
that statement is **refuted** here (section 4), not left open. The reading the parent actually needs
(an edge is realized as a limit of genuine returns, phase included) is note 142 section 4, which
stands as the named read J10. No open reduction remains; what remains are the named reads J1 to J11.
No step is a new rule of proof, so no chemlean change is needed. `strict_closed = false`.

Joins made by reading, checked by no program (each a named `sorry` in the program):

- **J1 force_bounds.** Note 41 section 1: `Y'' = -e/R² + W` with `|W| <= C/R⁴`, and
  `q'' = -κ q/r³ + U` with `|U| <= 16a/R³`.
- **J2 radial_and_integral.** Note 41 sections 1 to 2: `-2/R² <= v' <= -1/(2R²)`, `v² <= 4/R`, and
  `∫ dt/R² <= 8/√B` between the two crossings of a radius `B >= S`.
- **J3 uniform_bounds.** Note 41 section 1: on a visit `r <= a`, `|u| < V₀`, `|h| < H`, `|V| < V₀`,
  `|s| <= aV₀`.
- **J4 leg_limit.** Each parabolic leg has a limiting `Z` at infinity.
- **J5 z_match.** Note 41 section 3: the two legs' limiting `Z` agree.
- **J6 same_E_L.** Note 41 section 3: the two complete motions lie on the same level (`E`, `L`).
- **J7 weak_clearance.** Note 41 section 3: the limiting binary respects the floor `d`.
- **J8 compactness.** Arzela-Ascoli / diagonal extraction and the cutoff limit of note 41 section 3.
- **J9 note39_phase.** Note 39 section 4: the re-entry phase is fixed by `α₊ = α₋` (mod 1), with
  exactly one solution, not by `Z`.
- **J10 note142_edge.** Note 142 sections 2 and 4: a genuine finite trip is exactly a solution of the
  winding condition `A(β,z,θ,ψ) = m`, an integer; and every infinite edge is a limit of actual
  strictly safe finite excursions on the same `(E, L)`, phase included. This is the correct
  sufficiency.
- **J11 laplace_magnitude.** `|A| = κe` for a Kepler conic (Laplace vector magnitude).

The four rates of note 41 section 2 are **not** a join: they are derived from J1 and J3 and the frame
identities (`e' = (V − e(e·V))/R`, `h' = Y × W`, `s' = q × U`, `A' = U × s + u × (q × U)`).

## 1. Sources, and whether they were read

- [Note 41](../../notes/41-b-matched-limits.md), sections 1 to 3. **Read in full.** Used: the visit
  and its bounds `a`, `V₀`, `H`, `S` (section 1); the force bounds, the slow rates and the integral
  bound with the vector bounds (2) (section 2); the two complete motions, their matched limiting
  `Z`, same `E, L`, weak clearance (section 3). Proofs read, not rechecked.
- [Note 142](../../notes/142-b-safe-matches.md), sections 1 to 4. **Read in full.** Used: the
  winding condition `A(β,z,θ,ψ) = m` and the binding scaling `Bₘ ~ (4c/(3m))^{2/3}` (section 2);
  the cone of limit directions and the statement that every infinite edge is a limit of strictly
  safe finite excursions (section 4).
- [Note 39](../../notes/39-b-reentry.md), section 4 (lines 180 to 244), and section 3 in part.
  **Read in part.** Used: the re-entry phase equation `α₊(E,β,Z,θ) = α₋(E,β,Z,ψ)` (mod 1) with
  exactly one solution (section 4); the circle map `θ ↦ α_σ` has derivative nowhere zero, so it is
  an increasing diffeomorphism (section 3).
- [Note 92](../../notes/92-b-return-graph.md), section 1. **Read in part.** Used: the definition of
  the infinite excursion edge (an outward and an inward parabolic leg of the same binary with
  matching data), which is the object J10 realizes as a limit of genuine returns.
- [Note 143](../../notes/143-b-infinite-matches.md) and
  [o8-long-gap-and-tangent-histories.md](o8-long-gap-and-tangent-histories.md). **Read.** Used: the
  block-limit structure theorem (o8 Theorem A) whose step (2) is the statement proved here, and the
  infinite-edge hypotheses of note 143.
- [r2-g8-o-parabolic-manifolds-3body.md](r2-g8-o-parabolic-manifolds-3body.md), sections 2, 4, 7
  item 4. **Read.** Used: `N` is a disc times a phase circle (so the phase is a free circle
  coordinate), `W^s_loc` and `W^u_loc` map onto `N`, and matching `Z` is a codimension-2 condition
  on the disc with the asymptotic phases free.
- Sibling leaves [b4-o-oscillatory-real-notes143.md](b4-o-oscillatory-real-notes143.md) and
  [b4-o-oscillatory-c1-note143.md](b4-o-oscillatory-c1-note143.md). **Read.** They report the same
  residual r12 and the same phase repair; this leaf states the refutation of the sufficiency reading
  that they leave as a warning.
- External literature: none. No float run is used. Nothing rests on a source only quoted.

## 2. Setting and the exact statement

Fix masses `mᵢ > 0`, gravity `G`, energy `E < 0`, angular momentum `L`, floor `d > 0`, and the
section radius `S` of note 41 section 1 large. Work in relative Jacobi variables with one pair
`{i,j}` inside and the third body outside: `R = |Y|`, `e = Y/R`, `v = R'`, `s = q × u`,
`h = Y × V`, `L = n s + f h`; the Laplace vector `A = u × s − κ q/r`, `κ = G(mᵢ+mⱼ)`; put
`Z = (e,h,s,A)`. Let `x(t)`, `t >= 0`, be an orbit with **(H1)** strict clearance (every gap
`>= δ > d`) and **(H2)** infinitely many high visits with peaks `Mₙ -> infinity` (o8 setting). For
visit `n` let `αₙ < ωₙ` be its outward and inward crossings of `R = S`.

**Definition (the two legs).** Along a subsequence with `Mₙ -> infinity`, the ascending halves
`x([αₙ, peakₙ])` converge uniformly on compact time sets to an **outgoing parabolic leg** `L_out`
(`R -> infinity`, `R' > 0`, speeds `-> 0` as `t -> +infinity`), and the descending halves converge
to an **incoming parabolic leg** `L_in` (`R -> infinity` as `t -> -infinity`). (o8 Theorem A (2).)
The visit itself, from `αₙ` up to the peak and back to `ωₙ`, is the **passage** joining them.

**Lemma C2 (matched limits) — the necessity reading.**
1. `L_out` and `L_in` have the same limit `Z` at infinity.
2. Both lie on the level `(E,L)`.
3. The limiting binary motion is **weakly clear**: its minimum pair distance is at least `d`.
4. The passage is a **genuine return**: the visit is an actual orbit segment from `R = S` out to the
   peak `Mₙ` and back to `R = S`; the two legs are the limits of its two halves, and the matched
   edge of note 92 is a limit of genuine returns (J10).

**Reading (S), the sufficiency reading — the thing a certificate would want, and it is false.**
Any two abstract parabolic legs `L_in`, `L_out`, with equal `Z, E, L` and a weakly clear limiting
binary, are connected by a genuine orbit. Section 4 refutes (S). C2 (with J10) is what the parent
consumes; (S) is not, and is not true.

**Reconciliation (the point of the lemma).** `Z` carries no binary phase (note 41 section 2); the
re-entry phase of each visit is fixed by the actual orbit, equivalently by the winding condition
`α₊ = α₋` (mod 1) together with the integer `m` (note 39 section 4, note 142 section 2), not by
`Z`. So "same `Z`" is a **necessary** condition satisfied by the two legs of any genuine return; it
is not the source of genuineness, and it does not determine the phase. Parts 1 to 3 are proved
below; part 4 is J10 plus the actual visit; the phase statement is J9 and J10.

## 3. Proof of parts 1 to 3, and what the program now checks

**Part 1 (same `Z`).** Fix `B >= S`. On the excursion of an actual visit above radius `B`, note 41
section 2 bounds the change of the four slow vectors by

    |Δe| <= 8H/√B,   |Δh| <= 8C/B^(3/2),   |Δs| <= 128a²/B^(3/2),   |ΔA| <= 256a²V₀/B^(3/2),   (2)

each `O(B^{-1/2})` (for `e`) or `O(B^{-3/2})` (for `h,s,A`), whose constants come from the rates J1
(now derived, Part 1') and the integral bound J2. Passing to the subsequential limit (J8), the two
legs' data at their `B`-crossings differ by (2); since the leg limits exist (J4), `B -> infinity`
gives `Z_out = Z_in`. The program checks the two arithmetic steps:
`z_discrepancy_from_the_integral_bound` (`dZ <= K∫dt/R²`, `∫dt/R² <= 8u ⟹ dZ <= 8Ku`, i.e.
`8K/√B`) and `higher_rate_discrepancy` (`B∫dt/R³ <= ∫dt/R² <= 8u ⟹ B∫dt/R³ <= 8u`, i.e. `8/B^{3/2}`).
This is note 41 section 3 (J5).

**Part 1' (the four slow rates are now derived).** Note 41 section 2 states the rates
`|e'| <= H/R², |h'| <= C/R³, |s'| <= 16a²/R³, |A'| <= 32a²V₀/R³`. The previous attempt took all four
whole from the note. They are **algebra** once the two force bounds (J1) and the frame identities
are in hand, and the program now shows:

- `e_dot_squared_is_h_over_R_fourth`: `e = Y/R`, `e' = (V − e(e·V))/R`, so `|e'|² = h²/R⁴` exactly
  (the part of `V` across `Y` has length `|h|/R`); then `e_rate_bounded_by_H_over_R_squared`:
  `|h| <= H` (J3) gives `|e'| <= H/R²`.
- `lagrange_identity_for_the_outer_spin_rate`: `h = Y × V`, so `h' = Y × V' = Y × W` (the central
  term `Y × (−e/R²)` vanishes), and `(Y × W)² <= |Y|²|W|²` (Cauchy-Schwarz); then
  `h_rate_bounded_by_C_over_R_cubed`: `|W| <= C/R⁴` (J1) gives `|h'| <= C/R³`.
- `s_rate_is_q_cross_U_bounded_by_a_times_U`: `s = q × u`, so `s' = q × U`, and `(q × U)² <= a²|U|²`
  with `|q| <= a` (J3); then `s_rate_bounded_by_sixteen_a_squared_over_R_cubed`: `|U| <= 16a/R³`
  (J1) gives `|s'| <= 16a²/R³`.
- `A_rate_bounded_by_the_triangle_estimate`: `A' = U × s + u × (q × U)`, so
  `|A'| <= |U|(|s| + |u||q|)`, and with `|s| <= aV₀`, `|u| <= V₀`, `|q| <= a` (J3) and
  `|U| <= 16a/R³` (J1) this is `<= 32a²V₀/R³`.

So the rates now rest on J1 (the two force bounds) plus J3 (the energy bounds) and the elementary
frame identities; only J1 and J3 are read.

**Part 2 (same `E,L`).** `E` and `L` are first integrals, and each leg is a limit of states of the
single orbit `x`; limits preserve constants of motion. The `L` half is the identity `L = n s + f h`,
linear in the two spins, so matching `(s,h)` matches `L` exactly: `matched_spins_give_matched_L`.
The energy half is J6.

**Part 3 (weak clearance).** On either parabolic end, shift time toward infinity and extract a
limit of the inner pair `(q,u)`; on every fixed time interval the tidal term is `O(R^{-3}) -> 0`, so
the limit is a complete Kepler motion of the pair (note 41 section 3 / J7). It has negative energy
and is non-radial (an inward radial fall would reach distance `d` in finite time in at least one
time direction). Under H1 every actual pair distance is `>= δ > d`, and the limit is uniform on
compact time intervals, so the limiting Kepler orbit has every distance `>= δ > d`. In limiting
pericentre form this is `p* = (κ − |A|)/(2|I|) >= d`, i.e. `κ − |A| >= 2|I| d`, `I < 0`. The
program checks: `pericentre_from_laplace` (`A = κe`, `I = −κ/(2a) ⟹ (κ−A)/(2(−I)) = a(1−e)`),
`matched_data_gives_matched_pericentre` (matching `A,I,κ` matches `p*`), and
`weak_clearance_is_the_pericentre_inequality` (`p* >= d ⟹ κ − A >= 2(−I)d`).

**Part 4 (genuine return).** The passage is the visit, an actual orbit segment from `R = S` back to
`R = S` through a finite peak; the two legs are its limits. So the return is genuine by
construction. For the **limit edge** (`Mₙ -> infinity`), note 142 section 4 (J10) is the statement
that the edge is a limit of actual strictly safe finite excursions on the same `(E,L)`, phase
included: it is genuine in exactly that sense. Note 142 section 2 (J10) makes the phase side exact:
a genuine finite trip is exactly a solution of `A(β,z,θ,ψ) = m`, an integer, and the program checks
that fixing the winding integer `m` fixes the binding (`winding_scaling_solves_for_the_binding`:
`3BA = 4c`, `A = m`, `β³ = B²` gives `β³ = (4c/(3m))²`; and
`the_binding_is_unique_for_a_fixed_winding_number`: `β ↦ β³` is increasing, so `m` gives one positive
`β`). No part of part 4 uses `Z` alone.

## 4. The sufficiency reading (S) is refuted (resolution of the previous open reduction)

The previous attempt proved C2 conditional on its J1 to J10 and then added an **open reduction**: the
reading "two abstract legs with equal `Z, E, L` force a connecting orbit", flagged as O3/H3 and left
open. That reading is not open; it is **false**, and it is not an obligation of this leaf.

**Refutation of (S).** Two facts, both from the notes read:

1. **`Z` carries no phase** (note 41 section 2; parabolic-manifolds sections 2 and 4). `Z` records
   the point of the disc `N_k` (the two spin coordinates and the Laplace angle) and the outer
   direction; the phase `θ` at the section is not in it. On the level `(E,L)`, the legs asymptotic to
   a fixed data value `Z` therefore form a **circle**, one leg per phase: an outgoing leg `L_out` has
   a free phase `θ`, an incoming leg `L_in` has a free phase `ψ`, and the pairs at fixed `Z` form a
   **2-torus** `S¹ × S¹`.
2. **A connection is one equation** (note 39 section 4; note 142 section 2). An orbit leaving with
   phase `θ` re-enters (for the edge, has its backward leg) with phase `ψ` satisfying the winding
   condition `α₊(E,β,Z,θ) − α₋(E,β,Z,ψ) = m ∈ Z`. For fixed `θ`, `α₋` is an increasing
   diffeomorphism of the circle (note 39 section 3), so the connecting phases `ψ` form the countable
   set `{α₋^{-1}(α₊(θ) − m) : m ∈ Z}`. The set of connecting pairs in the 2-torus is a countable
   union of graphs, of dimension 1, **not** the whole torus.

Hence, for every data value `Z`, there exist equal-`Z` leg-pairs (all on the same `(E,L)`, all
weakly clear) whose phases are not connected, and no genuine orbit joins them. Same `Z` is necessary
but **not sufficient** for a return. The program records the count exactly
(`the_phase_connection_is_one_equation_on_a_two_torus`: two free phases, one connection equation,
`2 − 1 = 1 < 2`).

**Consequence for the residual.** The previous attempt left r12 "discharged for the necessity
direction (conditional)" with (S) open. With (S) refuted, r12 is settled in its correct form: its
content is the necessity direction C2, and the sufficiency the parent needs is the **weaker, correct**
statement (S'), which is note 142 section 4 (J10) — the edge is realized as a limit of genuine returns
**with its phase**. (S) and (S') differ exactly by the phase: (S') solves the winding integer `m` for
the given legs, while (S) tries to read the phase off `Z`, which note 41 section 2 forbids. So (S) is
not "still open"; it is a misreading, and the true obligation is a named read. This leaf has **no open
reduction**; its only unshown steps are the reads J1 to J11.

**What is not claimed.** This refutation does not touch note 142 section 4's positive content (an
edge *is* a limit of genuine returns), and it does not decide the transversality question of O3/H3
(whether the phase shift vanishes for a prescribed sequence of edges, i.e. H-loop plus H-N). It only
says that equality of `Z` cannot substitute for that question, and that no obligation of this leaf
depends on it.

## 5. Cross-node interface (outside H)

- To **O3**: C2 supplies the matched-data and genuineness facts for a parsed infinite edge. It does
  **not** validate the transverse branch or the sign test; those are O3 (the close-encounter
  transitions leaf, review gap HN2) and note 143 sections 1 and 7. The exact interface left to
  O3/H is: given a one-sided sequence of matched edges with genuine finite passages between them,
  the phase shift of the composed passage (H-loop) and the nonzero derivative or one-sided sign test
  (H-N) give one real orbit. This is H-loop + H-N of note 143, open for every choice of masses, and
  it is **not** renamed here as part of r12.
- To **O1, O2**: C2 (with J1 to J11) is the per-edge input to the diagonal limit of the
  autonomous-shift / real-diagonal leaves; the divergence of peaks is that leaf's Theorem C, and the
  rational start is that leaf's open item. The refutation of (S) matters here: one may not build the
  path by matching `Z` alone; one uses the actual visits and note 142's excursion limits.
- To **P** and **M1**: where an infinite gap intervenes, o8 Corollary B1 leaves a P-type matched pair
  with no finite passage; that side is node P and is left there, as the task directs. No H-side
  statement is used; the O group is outside H.

## 6. What is proved, what is open

Proved by hand, arithmetic checked (program):

1. Matching `(s,h)` matches `L = n s + f h` (`matched_spins_give_matched_L`).
2. The Z-discrepancy across the excursion above `B` is at most `8K/√B` for the `e` part and `8u/B`
   for the `h,s,A` parts (`z_discrepancy_from_the_integral_bound`, `higher_rate_discrepancy`); so
   `Z_out = Z_in` in the limit (Part 1).
3. The four slow rates of note 41 section 2, **derived** from the force bounds and the frame
   identities (Part 1'; the four rate theorems and the two identity theorems).
4. The limiting pericentre `p* = a(1−e) = (κ − |A|)/(2|I|)`, and matched-data/matched-pericentre
   identities (`pericentre_from_laplace`, `matched_data_gives_matched_pericentre`).
5. Weak clearance `p* >= d` is `κ − |A| >= 2|I| d` (`weak_clearance_is_the_pericentre_inequality`).
6. The winding scaling `β³ = (4c/(3m))²` and the uniqueness of the binding for a fixed winding
   integer (`winding_scaling_solves_for_the_binding`, `the_binding_is_unique_for_a_fixed_winding_number`).
7. The phase count of the obstruction: two free phases, one connection equation, a proper subset
   (`the_phase_connection_is_one_equation_on_a_two_torus`).

Proved by hand only, resting on the named reads (no program):

8. Parts 1 to 4 of Lemma C2, conditional on note 41 sections 1 to 3 (J1 to J8), note 142 sections 2
   and 4 (J10), note 39 section 4 (J9), and the Laplace magnitude (J11).
9. The reconciliation (Section 2) and the refutation of (S) (Section 4).

Open: the named reads J1 to J11 (each a `sorry` in the program). **No open reduction.** The
sufficiency reading (S) is refuted, not open. O3/H3 (H-loop + H-N), the rational start (r11) and the
infinite-gap P-type pair are other nodes' items, named in Section 5 and not claimed here.

## 7. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c2-matched-limits.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c2-matched-limits.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-c2-matched-limits.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c2-matched-limits.chem.py
```

First command: ok, no error; `not finished (28 theorems; resting 11 on sorry, 16 on assumptions)`.
Second lists exactly the eleven joins J1 to J11 above (`force_bounds`, `radial_and_integral`,
`uniform_bounds`, `leg_limit`, `z_match`, `same_E_L`, `weak_clearance`, `compactness`, `note39_phase`,
`note142_edge`, `laplace_magnitude`); the four rate joins of note 41 are derived, so they are not
`sorry`. Ruff check: `All checks passed!`. Format: `1 file already formatted`. The full suite,
`general_theorem.chem.py` and the other worktrees were not touched; the final judge owns those. No
float run is used. Every source is named with its read/quoted status in Section 1.

**Status: proved-conditional.** `strict_closed = false`. No open reduction remains; the only unshown
steps are the named reads J1 to J11, and the previous sufficiency "reduction" is refuted.
