# b4-x-integration-p2-equality. P2 equality, the first rung, with an explicit constant

Serves node P2 of `LEAF_B.md` (x-integration residuals r16 and r64 to r67: P2 analyticity AN, the
global reading GL, the hand joins J1 to J9, the s2-l3 parameter monotonicity, and the s2-l4 class
axioms). Kind: new-math. Strategy: constructive non-open certificates.

Status: **reduced.** The full lemma (on the whole H16 family, transport through every later
preimage GL, then either `Z = W ∩ Q^n` empty or a computable separation `phi` and finite exact
certificates on `Z`) is **not** proved here. What is proved:

- **(FR1)** the concrete first-rung estimate `|Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3` with an
  explicit constant `C_5`, proved-conditional on the named analytic inputs (H16, J1 to J9, the
  energy identity (K1'), and the first-order normal form NF_1). No uniform ladder order `<= 8` is
  assumed.
- **(D4)** the descent on `D = 0` re-derived: the `S^-3` remainder gives the **linear** threshold
  `S <= C_5 / |d_4(x')|`, a gain of `S^(1/2)` over s1-l3's quadratic threshold.
- **(Item 18)** the l5 cancelling point **does** lie in the H16 family: its section data satisfies
  every H16 hypothesis. So l4's "the circular magic angle dies at a_8" is refuted on the set c3-p2
  is about, and l3's `N* <= 8` reading fails on that family. The first-rung estimate is unaffected,
  because it never assumed a uniform order.

Program: [the checks](b4-x-integration-p2-equality.chem.py) (21 theorems, 1 named sorry: NF_1;
5 resting on assumptions).

## Joins by reading, and sources

- Note 16 (`notes/16-b-radial-graph.md`): **read**, sections 1 to 7. Its conclusions are the
  hypothesis **H16** of s1-l1 / the stable-manifold leaf, restated below. A hand proof that needs
  review. Section 6's fatal table and section 7's explicit section are the source for the family
  `K` and the critical-speed graph.
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): **read**, sections 0 to 6.
  Gives H16 (section 1), J1 to J9, Theorem A (the graph and the sign), Theorem C1 (`C^1`), and the
  sorries AN and GL. Its corrected statement does not use AN or GL.
- [c3-p2-s1-l1](c3-p2-s1-l1-critical-energy-expansion.md): **read in full.** The expansion, the
  closed form of `d_4`, `d_5 = 0`, the sign `+3/64`, the first phase term `d_7`, and the sorries
  NF_N and CHART. FR1 is the N = 4 row of its expansion, re-derived with a constant.
- [c3-p2-s1-l3](c3-p2-s1-l3-liouville-gap-ladder.md): **read in full.** The descent. Its Theorem
  L3 is re-derived in section 4 below with the improved `S^-3` remainder.
- [c3-p2-s1-l5](c3-p2-s1-l5-beyond-all-orders-remainder.md): **read**, sections 0, 2, 3, 4, 6, 8.
  The order table, Prop. S, the refutation of uniform order 8, and the exact cancelling point
  (`h^2 = 49/3456`). Section 4 is the source for item 18.
- `CORE-c3-p2.md`: **read in full.** Its section 6 proposes FR1; its section 3 item 18 asks the
  H16 question answered in section 5.
- [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md): **read in full.** The exact
  target (`Z_sec` decidable iff a computable `phi` exists). Nothing here proves either side.
- GMPS 2207.14351, BFM (Cor. 2.11), McGehee, Herman, Pila-Wilkie, van der Hoeven, Julliard-Tosel:
  **not read.** Quoted only as where the questions live. Nothing here rests on them.
- Hand joins no program checks (all in section 2): **(K1')** the energy identity in the combined
  form; **(A-mean)** the averaged-coupling work is a potential difference; **(NF_1)** the
  first-order normal form. The program checks the algebra that turns (K1') and the multipole
  means into `d_4 S^-2`, and all the constant arithmetic.

## 0. What this leaf is, and its honest result

The task asks, on the whole H16 family, to re-establish the radial graph, the `C^1` / real-analytic
`Sigma`, a computable modulus of `v*`, J1 to J9 and AN; transport through every later preimage GL;
then either prove `Z = W ∩ Q^n` empty, or produce a computable separation `phi` and finite exact
equality certificates on `Z`; and, as a concrete first step, prove `|Phi - d_4 S^-2| <= C_5 S^-3`
with an explicit rational `C_5`, reproducing `d_5 = 0` and the `d_4` signs, with no uniform order
`<= 8`.

This leaf does the concrete first step and the item-18 check, and reports the rest as open:

1. **Not done:** the existence question, the certificate half, the transport through GL, and any
   independent re-proof of the graph, `C^1`, AN or J1 to J9. Those are inherited as stated
   hypotheses; the interfaces are named in section 2 and 7. No program here recomputes them.
2. **Done:** FR1 (proved-conditional), the descent with the improved threshold (D4), and item 18.
3. **A genuine correction:** FR1 does not use a uniform ladder order, so the l5 refutation of
   "order `<= 8`" (section 5) leaves FR1 intact. This is the point of the warning "do not assume a
   uniform order `<= 8`".

## 1. Setting and notation

Positive masses, `G = 1`, `m = m1 + m2`, `K = m + m3`, inner reduced mass `mu = m1 m2 / m`, outer
reduced mass `mu_out = m m3 / K`. Jacobi data `d = (y, e, b)`: `y = (q, u)` the inner state in a
compact family of Kepler states (energy negative and bounded away from 0, spin bounded away from
0), `e` a unit vector, `b ⟂ e` bounded. At `R = S`, `V = v e + b/S`, `v ∈ [0, 3/sqrt(S)]`; the
outer spin is `h = Y × V`, `|h| = |b|` at the section.

Write `x' = d`. Let `F(0) = |V|^2 - 2K/S = R'^2 + |h|^2/S^2 - 2K/S` at the section, and

    Phi(x', S) = the value of D = S w - 2K = S F(0) at the critical speed v*(x', S).

By H16 (fatal table) and Theorem A: `Delta = v - v*` is negative exactly for turns, positive
exactly for fast escapes, zero exactly on the local stable set `W^s_loc(N)`. `Sigma = {Delta = 0}`
is the graph `v = v*`, `C^1` (Theorem C1), of codimension one. Define

    d_4(x') = (K mu / m) <3 (q.e)^2 - q^2> = (K mu a^2 / (2 m)) [1 - 6 |A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2],

with `a` the inner semi-major axis, `s = q × u` the spin, `A` the Laplace vector (`|A| = ecc`), and
`< >` the mean over the inner Kepler orbit (phase-independent). Define `d_6` (the octupole
coefficient, `O(S^-3)` in `Phi`) and the phase term `d_7 S^-7/2` as in s1-l1 section 6.

## 2. The first-rung estimate FR1

**Hypotheses.** H16 and J1 to J9 (from the stable-manifold leaf), and the three named inputs:

- **(K1') [hand join].** On the critical shot, `Phi = S F(0) = (2S/mu_out)[E_in(∞) - E_in(0) - W(0)]`
  (exact energy identity), and the phase-dependent parts combine so that
  `E_in(∞) - E_in(0) - W(0) = -<W_2>(0) + O(S^-4)`, uniformly on `K`.
  Here `W_2(0) = -(m3 mu / 2) Q(x') / S^3` with `Q = 3 (q0.e)^2 - q0^2`, and `<W_2>(0)` its phase
  mean. (Equivalently: the mean part of the inner-action change equals the oscillatory quadrupole at
  the section, times the boundary terms of the first-order normal form; the mean of the coupling
  work is a potential difference, **(A-mean)**. This is the model content of l1's NF_N at first
  order and l5's H-SEC / H-IBP.)
- **(NF_1) [sorry].** One averaging step over the inner circle action J5 leaves
  `rho = Phi - (d_4 S^-2 + d_6 S^-3)` with `|rho| <= C_1 S^(-7/2)` on `K`, `C_1 = C_1(masses, K)`.
  This is l1's NF_N at `N = 6`; it is the first-order (single-bracket) case, and it is a sorry.
- No uniform order `<= 8` and no `N* <= 8` are used.

**Theorem FR1 (proved-conditional).** Under the above, with

    C_5 := sup_K |d_6| + C_1 S0^(-1/2),

for every `x'` in `K` and every `S >= S0`,

    |Phi(x', S) - d_4(x') S^-2|  <=  C_5 S^-3.

*Proof.* By (K1'), `Phi = (2S/mu_out)[-<W_2>(0)] + (2S/mu_out) O(S^-4)`. The first term is
`(2S/mu_out)(m3 mu/2) <Q>/S^3 = (K mu/m) <Q> S^-2 = d_4 S^-2`, using `m3 mu/mu_out = K mu/m`
(program `the_coupling_ratio_is_K_mu_over_m` and `the_quadrupole_enters_as_d4_over_S_squared`).
The `O(S^-4)` term is `O(S^-3)`, and its leading coefficient is the octupole `d_6` (program
`no_S_to_the_five_halves_term_so_the_first_correction_is_S_cubed`). So
`Phi - d_4 S^-2 = d_6 S^-3 + rho` with `|rho| <= C_1 S^-7/2` by (NF_1). Then
`|Phi - d_4 S^-2| <= |d_6| S^-3 + C_1 S^-7/2 = (|d_6| + C_1 S^-1/2) S^-3 <= C_5 S^-3`,
using `S >= S0` (program `C5_assembles_from_the_box_and_the_first_order_remainder`). QED.

**The two stated signs.** For the circular 1:3 binary (`m1, m2, m3 = 1, 3, 2`, `a = 1`) in its
orbit plane, `d_4 = 9/16`, i.e. `+3/64` in the `e0 = S F(0)/(2K)` units of `b_shot_orbit.planar_phase`
(program `the_circular_one_three_binary_is_nine_sixteenths`, `in_e0_units_that_is_plus_three_sixty_fourths`).
Seen from the pole (`(s.e)^2 = m a`), the bracket is `1 - 3 = -2`, so `d_4 = -9/8` (program
`the_polar_view_of_the_same_binary_is_negative`). Both stated signs reproduced.

**Why the exponent is `S^-3`, not `S^-5/2`.** The index `k = 5` is empty: the multipole indices are
`4, 6, 8, ...`, the phase indices `7, 10, ...`, the `V_perp = b/S` indices `8, 11, ...` (s1-l1
section 6; s1-l5 section 2). So `d_5 = 0` and the first correction after `d_4 S^-2` is at `S^-3`
(program `no_S_to_the_five_halves_term_so_the_first_correction_is_S_cubed`). This is exactly the
improvement the task asks for; it is **not** a uniform-order statement, only that the first nonempty
index above 4 is 6.

## 3. What the program checks by exact arithmetic

`uv run chemlean three_bodies/leaves/b4-x-integration-p2-equality.chem.py`: 21 theorems, none
false, **1 resting on sorry** (NF_1) and 5 on assumptions. `--sorries` lists exactly
`the_first_order_normal_form_bounds_the_remainder` (NF_1). Checked without sorry: the energy
identity `F' = 2 V.T`; the coupling ratio `m3 mu/mu_out = K mu/m`; the quadrupole-to-`d_4` algebra;
the orbit mean `<q q>` for three Pythagorean eccentricities and the closed form of `d_4`; the signs
`9/16`, `+3/64`, `-9/8`; the index/order table and `d_5 = 0`; the descent arithmetic
(`S^-3 -> linear`, `S^-5/2 -> quadratic`); the `C_5` assembly and the leading circular `243/64`
piece; the Legendre weights `l = 0, 1, 2, 4`; and the l5 point's inner invariants and periapse. No
float is used.

## 4. The descent on `D = 0`: re-deriving l3 with the improved threshold

Let `x = (x', S, w)` be a rational section state with `S >= S0`. By Theorem A, at fixed `(x', S)`,
`dD/dv = 2 S v > 0`, so `x ∈ Sigma iff D = Phi(x', S)` and `sign(Delta) = sign(D - Phi)`.

**Theorem D4 (proved on FR1 and Theorem A).** Let `D = 0` and `d_4(x') != 0`. If

    S > C_5 / |d_4(x')|,

then `x` is not in `Sigma`, and `sign(Delta) = -sign(d_4(x'))`.

*Proof.* `D = 0` gives `Delta = -Phi` (program `on_D_zero_Delta_is_minus_Phi`). If `x ∈ Sigma` then
`Phi = 0`, so `|d_4| S^-2 = |Phi - d_4 S^-2| <= C_5 S^-3`, hence `|d_4| S <= C_5`, i.e.
`S <= C_5/|d_4|`. Contradiction (program `the_S_cubed_remainder_gives_a_linear_threshold`). For the
sign: `|rho| <= C_5 S^-3 < |d_4| S^-2`, so `Phi = d_4 S^-2 + rho` has the sign of `d_4`, and
`Delta = -Phi` has sign `-sign(d_4)`. QED.

**Comparison with s1-l3.** s1-l3's Theorem L3 uses l1's own remainder `C_4 S^(-5/2)` at `N* = 4`,
giving only `S^(1/2) <= C_4/|d_4|`, i.e. `S <= (C_4/|d_4|)^2` — quadratic (program
`the_S_five_halves_remainder_gives_only_a_quadratic_threshold`). Because `d_5 = 0`, FR1 supplies an
`S^-3` remainder and the threshold is **linear**. The two thresholds differ by `S^(1/2)` (program
`the_two_thresholds_differ_by_one_power_of_S`). For the circular 1:3 binary (`d_4 = 9/16`) the
bounded window is `S <= 16 C_5/9`, with `C_5 = 243/(64 S0) + ...` for the circular subfamily
(program `the_circular_one_three_leading_remainder_is_explicit`).

This is the concrete sense in which FR1 moves the round: on the `D = 0` stratum with `d_4 != 0`,
the ladder excludes every state with `S > C_5/|d_4|`, and it does so without any arithmetic of `S`.

## 5. Item 18: the l5 cancelling point lies in H16

s1-l5 section 4 exhibits a real point with `d_4 = d_5 = d_6 = d_7 = d_8 = 0`: circular inner
orbit `r = a = 1`, `m = 4` (equal masses), outer direction `N` with `cos^2 i = 1/3`, phase
`theta_0 = 0`, and `h^2 = 49/3456`. It refutes "the ladder has uniform order `<= 8`". `CORE-c3-p2`
section 3 item 18 asks whether that point lies in H16's family `K`, where `Sigma` is defined.

**Answer: yes.** H16's family `K` requires only: inner Kepler state with energy negative and bounded
away from 0, spin bounded away from 0; `e` a unit vector; `b ⟂ e` bounded. The point has

- inner Kepler energy `-m/(2a) = -2`, negative and bounded away from 0 (program
  `the_magic_point_inner_data_is_bounded_away_from_zero`);
- inner spin `|s| = sqrt(m a) = 2`, bounded away from 0;
- `e = N` unit, `b ⟂ N` with `|b| = h` bounded.

So all of H16's hypotheses hold, and no H16 clause mentions the outer periapse. The point's outer
Kepler periapse is `p = h^2/(2K) = 49/(6912 K) <= 49/27648 < 1 = a` (program
`the_magic_point_outer_periapse_is_inside_the_binary`): the outer periapse sits **inside** the
binary. That is irrelevant to the one-sided ladder, which uses only `R >= S`; it matters only for a
family that *imposes* an outer-periapse condition, and H16 as stated imposes none.

**Consequences, in both readings.**

- **If the point is in `K` (the literal reading; this is what the checks support).** Then `l4`'s
  "the circular magic angle dies at `a_8`" is refuted on the very set c3-p2 is about, and l3's
  reading `N* <= 8` (its section 5, item (C)) **fails** on `K`. The descent Theorem L3 still
  holds (it needs only `d_{N*} != 0`), but with `N*` possibly `>= 9`, so its effective threshold
  `T(x') = (C_{N*}/|d_{N*}|)^2` is larger, and for an eccentric orbit `d_{N*}` may involve arctan
  of an algebraic number (l2's OBS3), needing a Baker bound. FR1 does not use `N*` at all.
- **If H16 implicitly required the comparison family's outer periapse outside the binary** (the
  reading s1-l5's note suggests), then the point is *not* in `K`, `N* <= 8` might survive on `K`,
  and the descent's threshold is smaller. Either way, **FR1 is unchanged**, because its exponent
  `S^-3` comes from `d_5 = 0` alone, not from a bound on `N*`.

**Resolution.** The program settles the arithmetic (inner invariants, periapse); the reading is a
hand judgment. The literal H16 (stable-manifold leaf section 1) has no periapse clause, so this
leaf records **yes, the point is in `K`**, and flags the alternative for the H-review.

## 6. The generic case, `d_4 = 0`, beyond-all-orders remainders, flat directions

- **Generic `D != 0`.** FR1 is silent: `Delta = D - Phi` with `D != 0` is a transcendence question
  about `Phi` (s1-l3 section 5, item (A)), untouched. FR1 does not decide it.
- **`d_4 = 0`.** The bound `|Phi - d_4 S^-2| <= C_5 S^-3` still holds (it is an upper bound), but
  the descent D4 needs `d_4 != 0`. On `{d_4 = 0}` the descent runs at the next nonzero `d_{N*}`
  (l5's cancelling point has `N* >= 9`, section 5 above). FR1 gives no threshold there.
- **Beyond-all-orders remainders.** The task asks to cover them. FR1's remainder is polynomial
  (`C_1 S^-7/2`), so FR1 is stated independently of the BS-S question (s1-l5 section 6): whether a
  flat (exponentially small) remainder lives on `V_inf` does not affect the first rung. This is
  deliberate — the task says "no normal form beyond first order is needed".
- **Flat directions.** The directions on which the leading coefficients vanish (e.g. the circular
  magic angle, `V_inf`) are exactly where the higher coefficients `d_6, d_7, ...` decide. FR1 does
  not claim anything uniform there; D4 only handles `d_4 != 0`.

## 7. Transport through GL, and the global picture (open)

Every statement above is about a rational state on its first outward leg with `R >= S0`. The
transport the task asks for (through every later outward preimage GL, including irrational crossing
states of rational starts) is **not done**. The obstruction is the one s1-l3 and s2-l1 identify: a
later crossing state `x_k(x_0)` is a real point of `K`, not a rational one, so the descent's
arithmetic (`d_{N*}` algebraic, Liouville) does not apply, and the global separation `phi(x_0, k)`
requires the sorry J6 (a computable modulus of `v*` in `d`, s2-l1 section 5). FR1 reduces the size
of what J6 must control (a two-term expansion with an explicit constant), but does not remove it.

The exact target is s2-l1's: `Z_sec` (and `Z_glob` on the promise) is decidable iff a computable
`phi > 0` exists. FR1 supplies a per-start, non-open certificate for the `D = 0`, `d_4 != 0`
stratum: `S > C_5/|d_4|` proves `x not in Sigma`, with the sign of `Delta`. It is exactly the
"non-open, per-start" shape the strategy asks for. It is not `phi`: `phi` must be a single
computable function valid on all rational states, and FR1's threshold degenerates as `d_4 -> 0`.

## 8. Sorries, joins, and status table

Six unshown items:

| name | content | kind |
| --- | --- | --- |
| H16, J1 to J9 | the radial graph, `C^1` `Sigma`, the fatal table, the Lipschitz modulus | read (s1-l1, note 16) |
| (K1') | energy identity in combined form `ΔE_in - W(0) = -<W_2>(0) + O(S^-4)` | hand join |
| (A-mean) | averaged-coupling work is a potential difference | hand join (l1, l5) |
| NF_1 | first-order normal form, remainder `C_1 S^-7/2` | **sorry** (program) |
| AN, GL | real-analyticity; the global preimage reading | read sorries (not used) |
| item 18 reading | whether H16 has an implicit outer-periapse clause | hand judgment |

| claim | status |
| --- | --- |
| FR1 `|Phi - d_4 S^-2| <= C_5 S^-3`, explicit `C_5` | proved-conditional (H16, K1', NF_1) |
| `d_5 = 0`, first correction `S^-3`, both `d_4` signs | proved (program) |
| D4 descent, linear threshold | proved-conditional (FR1, Theorem A) |
| item 18: the l5 point is in H16 | proved (program) + hand reading of H16 |
| existence `Z = W ∩ Q^n = empty`, or a computable `phi` | **open** |
| transport through GL | **open** |
| independent re-proof of the graph / `C^1` / AN / J1-J9 | **not attempted** |

## 9. What is left, most useful first

1. **NF_1 with a numbered `C_1`.** Write the single averaging step and bound its remainder on the
   compact family, turning `C_5 = sup|d_6| + C_1 S0^-1/2` into a number. This is the one sorry FR1
   adds; it is first order (one bracket), unlike l1's general NF_N.
2. **Review (K1') and (A-mean).** The phase-cancellation in `ΔE_in - W(0)` is the whole content of
   the exponent `S^-3`; a reviewer should check the boundary-term signs (the program checks only the
   resulting coefficient and its sign).
3. **The `d_4 = 0` stratum and `V_inf`.** Push the circular magic-angle family to `k = 9, 10`
   (s1-l5's next leaf) to see whether `N* >= 9` is attained by a rational point, deciding whether
   l3's (C) can be restored on `K`.
4. **J6.** A computable modulus of `v*` in `d`, to carry FR1's constant to the later crossings GL.

Not run, as instructed: ruff, pytest, `general_theorem.chem.py --sorries` (the full suite is the
final judge's).
