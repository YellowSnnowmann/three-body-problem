# b4-s2-tail-b4-analytic-kind-o-arithmetic: rational points on the kind-O manifolds

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers the s2-tail
residuals r4, r5, r8, r34 (the Q_II / kind-O residue of core c5, its pinch, its assembly into
`m2_fixed_pair_diameter`, and the Case II datum). Program:
`b4-s2-tail-b4-analytic-kind-o-arithmetic.chem.py` (runs; 20 theorems; `--sorries` lists 2).

**Status: reduced.** Two of the four things the lemma asks for are proved here, exactly, and they
do not assume BR:

* **the two-sided pinch** `(2/21) c_min/R_n <= u_n <= c_max/(R_n - b0)` at every turn, and its
  sharp far-turn form `104 B_min/441 <= u_n R_n`, `u_n (R_n - b0) <= B_max`, with
  `104/441 = 8/9 - 32/49`;
* **the B4/B5 kind-B alternative**: `sup R_n < infinity` (kind B, with the common margin
  `(2/21) c_min / sup R_n`) **xor** `R_n` unbounded (kind O, `inf u_n = 0`), exclusive and
  exhaustive, for frozen pairs and for pair changes.

The **arithmetic-dynamical classification of rational points on the kind-O manifolds** is *not*
decided. It is cut into one technical ODE-theory join (J9, the stable-manifold germ is
rational-analytic) and one genuinely open arithmetic-dynamical statement (J10 = statement P /
Herman: is the rational kind-O set empty?). The two conditional assemblies the lemma asks for are
proved on J10: emptiness gives Q_II, the common turn margin and `m2_fixed_pair_diameter` (after
escapes move to F2/P); a rational kind-O start would refute the *universal* Q_II and route to
node O, keeping the D trichotomy exhaustive. No rational start is decided either way here.

This leaf does not touch the other two S2 pieces: the spin floor for all time (T) and the 183
ungated levels' margin (Sw). They are left to their own leaves. It also does not touch subtree H.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full.** Sections 1-6 are the dichotomy and the pinch here; its joins J1-J5 are reused. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full.** B1-B4 facts, the sharp pinch constant `104/441`, the kink-free far-set lemma. |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Theorem T, (U), (L), Theorem A (`u_n R_n -> c`), Theorem V (pair virial), Case I/II split. |
| `CORE-c5-s2tail.md` (all) | **read in full.** The three open pieces and the "most promising next step" (statement P). |
| `LEAF_B.md`, `CONTINUE.md` | **read.** The tree and the current hard-core verdict. |
| `m2-frozen-reduces-to-M1.md` (head, sections 1-5) | **read.** Case II (`d > G0`, `2Wd <= m_i m_j`), the escaping start, the corrected `m1_fixed_pair_diameter`. |
| `m2-band-transfer.md` (all) | **read.** The state-level transfer counterexample and margin-floor equals radius-ceiling. |
| `c5-s2tail-C5-a-...md` (head) | **read, sections 1-7.** The rational start `x0` and the "closed nowhere dense set meets `Q^n`" residue. |
| `b4-a-admission-cross-interface-closure.md` (L5-L8) | **read.** The turn/orbit-level replacement of the switch margin. |
| GMPS (arXiv 2207.14351), Herman ICM 1998, Pila-Wilkie 2006, Mather | **quoted, not read.** Named only where a leaf names them. Nothing here rests on them. |

Joins that no program checks (each a named `sorry` in the program). J1-J6 are hand calculus, real
analysis and reading, all taken from the three leaves above, none re-derived here.

1. **J1. Jacobi equations and energy split.** `Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)]`,
   `R R'' = |Q'|^2 - R'^2 + Q.Q''`, `E = E_pair + nu |Q'|^2/2 - Phi`. B4 section 1 and r2-g3 J2,
   hand calculus, **read, not re-derived**. Sorry `the_jacobi_equations_and_the_energy_split`.
2. **J3. Real analysis.** A local maximum of `Rmax = max_k R_k` is a local maximum of one smooth
   `R_k`; a continuous function on a closed interval with an interior value above both ends has an
   interior maximum. B4 J3, **read**. Sorry `a_local_maximum_of_Rmax_is_a_turn_of_one_R_k`.
3. **J4. Reading.** "No final departure" is `liminf Rmax < infinity`. r2-g3 J4, **read**.
4. **J6. Geometry.** The Jacobi distances `R_k` and the gaps: `R_k >= D - b0` for the far body, the
   nearest pair is strict beyond `S = max(S1, 6 b0, 2 b0/delta)`, hence locally constant. B4 J5,
   **read**.
5. **J-gate.** Note 107: on a safe prefix `r_ij <= b`. Only used through r2-g3/B4, **read**.
6. **J-T anon. Theorem A.** `u_n R_n -> c` along far turns, using Lagrange's identity on the outer
   vector and `|Lo| <= Lam`. r2-g3 section 8.1, **read**.
7. **J9. Stable-manifold germ, rational-analytic.** *New here.* The local stable/unstable manifold
   of a hyperbolic-or-parabolic invariant set of the three-body vector field, through a rational
   basepoint, is a real-analytic germ with rational Taylor coefficients. This is the standard
   stable-manifold theorem for a real-analytic vector field, plus the fact (checked here) that the
   local flow of a polynomial field with rational coefficients has rational Taylor coefficients; the
   graph transform on rational-analytic jets preserves rationality. The ODE-theory part is quoted,
   not read. Sorry `the_stable_manifold_germ_is_rational_analytic`.
8. **J10. The open statement.** Is the rational kind-O set empty? Equivalently statement P of
   CORE-c5-s2tail. Sorry `the_rational_kind_O_set_is_empty`.

Float evidence: none. Every number checked is exact (Fraction).

## 1. Setting and definitions

`G = 1`, masses `m_a > 0` rational, exact rational start, `E = -W < 0`. **NOHIT(d):** every gap
`>= d > 0` for all `t >= 0` (so the motion is analytic and global). **NFD:** `liminf diam <
infinity` (no final departure). `Sigma = m1 m2 + m1 m3 + m2 m3`, `b0 = Sigma/W`,
`delta = min_{a != b} m_a/(m_a + m_b)`. Section `S = max(S1, 6 b0, 2 b0/delta)`.

For a nearest pair `{i,j}` with far body `k`: `q = x_j - x_i`, `Q = x_k - cm_{ij}`, `R = |Q|`,
`c_k = m_k (m_i + m_j)`, `c_min = min_k c_k`, `c_max = max_k c_k`, `u = E_pair(i,j) - E`.

**Turn.** A time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`. `R_n = Rmax(t_n)`,
`u_n = u(t_n)`. Equivalently (J3) a local maximum of one `R_k`, and by J6 the far body is the
third body of the unique nearest pair. `R_n` is the value at the turns.

**Kind B.** `sup_n R_n < infinity`. **Kind O.** the `R_n` are unbounded. **MG (margin).** some
`u* > 0` with `u_n >= u*` at every turn. **BR.** `sup_n R_n < infinity` (the same as kind B).

Case I is `2 W d > m_i m_j`; Case II is `2 W d <= m_i m_j`. In the frozen reading `{i,j}` does not
change; in the general reading it may.

## 2. The two-sided pinch, with no BR (proved, exact)

**Fact (energy bound on the innermost gap).** `g <= b0` at every time
(`the_energy_scale_bounds_the_innermost_gap`). `U = W + K >= W` and `U <= Sigma/g`.

**Fact ((L), the lower bound).** At a turn with `R >= 6 b0`, `b > 0`, `c > 0`:
`u >= c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c/R > 0`
(`the_turn_margin_lower_bound`). Uses only `R' = 0`, `R'' <= 0` and `r_ij <= b`.

**Fact ((U), the upper bound).** At a turn `u = Phi - K <= Phi <= c/(R - b)`
(`the_turn_margin_upper_bound`).

**Theorem 2.1 (two-sided pinch).** At every turn, with `c_min <= c_k <= c_max`,
`(2/21) c_min / R_n <= u_n <= c_max / (R_n - b0)` (`the_two_sided_pinch`). In particular
`u_n > 0` at every turn. **Its hypotheses are local at the turn.** None says `sup R_n < infinity`.
`BR` is the *conclusion* of kind B, never a premise (`no_step_assumes_br`).

**Theorem 2.2 (sharp far-turn pinch).** At a far turn (`r <= b <= R/8`) the potential bound
`Phi R >= 8B/9` (since `d_i, d_j <= R + r <= 9R/8`) and the outer kinetic bound `K R <= 32B/49`
(at a turn, `f h^2/R^3 <= B/(R-r)^2`, J1) give `u R >= (8/9 - 32/49) B = 104 B / 441`, and
`u (R - b) <= B_max`. Hence, with `B_min <= B <= B_max`,
`104 B_min/441 <= u_n R_n` and `u_n (R_n - b0) <= B_max`, for every pair and any number of
changes (`the_sharp_pinch_at_a_far_turn`, `the_sharp_pinch_constant_is_104_over_441`). Along turns
with `R_n -> infinity`, `u_n R_n -> c` with `c = m_k (m_i+m_j)` (J-T anon, r2-g3 Theorem A); the
`104/441` form is the pair-free lower edge.

So `u_n R_n` is pinched between two data-only constants from both sides. This is why no inequality
on `u` alone can separate kind B from kind O: `u_n -> 0` and `R_n -> infinity` are the same thing,
to a fixed factor.

## 3. The kind-B alternative (proved, exact)

**Theorem 3.1 (dichotomy).** Exactly one of:

* **(B)** `sup_n R_n < infinity`; then every turn has `u_n >= (2/21) c_min / sup R_n > 0`, a common
  margin `u*`; and (r2-g3 / B5) `sup_t Rmax < infinity` — the diameter is bounded.
* **(O)** the `R_n` are unbounded; then there are infinitely many turns, `u_n > 0` at every turn,
  and `inf_n u_n = 0`, with `u_n -> 0` along every subsequence with `R_n -> infinity`.

Exclusive and exhaustive (`the_dichotomy_is_exclusive_and_exhaustive`). A common margin holds iff
(B) (`a_common_margin_gives_bounded_turn_radii`, `bounded_turn_radii_give_a_common_margin`,
`kind_o_has_a_vanishing_margin`). This is Lemma B4 of
`c5-s2tail-B4-trichotomy-with-pair-changes.md` and Theorem 4.1 of B5, re-checked here; its proof
uses only Theorems 2.1-2.2 and the elementary facts J1-J6. **No step assumes BR.**

**Consequence 3.2.** The margin question of S2 and M2 is *exactly* `sup_n R_n < infinity` — the
bounded half of the dichotomy — for frozen pairs and for pair changes (B4 Proposition B4', B5
Corollary 5.1). It is a relabelling, not a smaller problem: to know `u*` one must know `sup R_n`.

## 4. Arithmetic-dynamical classification of the rational kind-O points (reduced)

**The kind-O set.** Fix rational data `(m, W, L, d)`. Let `O` be the set of states of that level
whose forward orbit has `E < 0`, no hit at `d`, no final departure, and `sup_n R_n = infinity`
(kind O). By Theorem 3.1, `O` is a level set of the dichotomy, and by the pinch it equals
`{u_n -> 0 along turns}`.

**Proposition 4.1 (structure; on J9).** Each connected component of `O` is a real-analytic immersed
submanifold of codimension at least 1 — the local stable manifold of the parabolic-infinity
invariant set at one return time — and through a rational basepoint its germ has rational Taylor
coefficients. *Proof.* Kind O means the outer motion returns to apocentre `R_n -> infinity`
infinitely often, i.e. the compactified orbit meets parabolic infinity on a subsequence; the set of
such states is the stable manifold of that parabolic set, real-analytic by J9, and the Taylor
coefficients are rational because the vector field is polynomial with rational coefficients, so its
local flow has rational Taylor coefficients (`the_local_flow_of_a_polynomial_field_has_rational_
taylor_coefficients`, checked on the models `x' = x^2` and `x' = 1 + x^2`), and the graph
transform preserves rational-analytic jets (J9, quoted). QED.

**Proposition 4.2 (kind O forces Case II; proved, exact).** If a frozen orbit with `E < 0`, no hit,
no final departure is kind O, then `2 W d <= m_i m_j`. *Proof.* If `2 W d > m_i m_j`, then
`delta_I = W - m_i m_j/(2d) > 0`, and the pair virial (r2-g3 Theorem V, J-T anon) gives
`u_n >= delta_I/2` at every far turn, whence by (U) `R_n <= b0 + 2 c_max/delta_I` is bounded,
contradicting kind O (`kind_o_forces_case_II`). QED. So the kind-O manifold lives only in Case II.

**Proposition 4.3 (limit axis; proved, exact).** In Case II the pair-virial limit axis
`a_W = m_i m_j/(2W)` lies in the fixed rational window `[d, b)` (`the_limit_axis_lies_in_the_window`):
the left half is Case II, the right half is `d > G0`. So a kind-O orbit has its pair's Kepler axis
tending to the rational number `a_W` in `[d, b)`.

**Proposition 4.4 (homographic points are kind B; proved, exact).** A homographic orbit has
`x_a(t) = rho(t) Q(t) x_a(0)`; with `E < 0` the motion is bounded, so `R_k(t) = rho(t) R_k(0) <=
rho_max R_k(0)` and `sup_t Rmax < infinity` (`a_homographic_orbit_is_kind_B`). Hence no homographic
start is kind O, and Q_II holds for every homographic start. (The rational homographic starts are
Euler with a rational ratio; C4 lists them, and finds none for masses `(1,2,3)`. That reading is
not re-checked here.)

**The open step (J10).** Whether `O` contains a rational point is *not* decided. The structure of
Proposition 4.1 does not decide it: `O` is a meager, measure-zero union of analytic manifolds, but
rational points are dense, so neither emptiness nor non-emptiness follows from thinness alone. This
is exactly statement P of `CORE-c5-s2tail.md` and the Herman/Cantor residue of `c5-s2tail-C5-a`.
The membership question decodes, by Proposition 4.1, to: *is the value of a specific rational-
analytic function at a specific rational anchor rational (or zero)?* — a question no current tool
settles.

**What a decision would look like.**

* **Empty (`O ∩ Q^n = ∅`).** Then by Theorem 3.1 every rational start of the fibre with `E<0`,
  NOHIT, NFD is kind B: `sup R_n < infinity` (Q_II), with the common turn margin
  `(2/21) c_min/sup R_n`. This is the route the CORE file calls "yes means a finite search decides
  the tail".
* **Non-empty (one rational start `x0` in `O`).** Then `R_n > M` for every `M`, so
  `sup R_n = infinity`: the *universal* Q_II is false for that datum (`a_rational_kind_O_start_
  refutes_the_universal_Q_II`). `x0` is a genuine O instance for node O (O1-O3), and the D
  trichotomy stays exhaustive: kind O is a designed branch, not a gap in the classification. A
  counterexample is accepted only with this parent consequence, not as closure of Q_II.

## 5. The conditional assembly (proved, on J10)

**Theorem 5.1.** Assume J9 and J10-with-"empty". Then for every exact rational start of the frozen
Case II fibre with `E < 0`, NOHIT(d), NFD:

* **(Q_II)** `sup_n R_n < infinity`;
* **(margin)** every turn keeps the common margin `u* = (2/21) c_min / sup R_n > 0`;
* **(m2_fixed_pair_diameter)** after the escaping orbits are removed to F2 (positive speed) and P
  (zero speed) — those are not in B — the frozen pair has a common margin at every turn beyond
  `S`, and the diameter is bounded.

*Proof.* J10-with-"empty" says no rational start of the fibre is kind O. Theorem 3.1 then puts
every such start in (B): `sup R_n < infinity`, and the margin is `(2/21) c_min/sup R_n`
(`empty_rational_kind_O_gives_Q_II_and_the_margin`). The diameter bound is r2-g3 / B5 Theorem
4.1(c). The escape removal is the corrected `m1_fixed_pair_diameter` of `m2-frozen-reduces-to-M1`
(head, section 4); those starts are handled by F2/P, not by B. QED.

**Theorem 5.2 (opposite reading).** Assume a rational kind-O start `x0` exists in the Case II
fibre. Then the universal statement `forall rational y, sup R_n(y) < infinity` is false
(`a_rational_kind_O_start_refutes_the_universal_Q_II`); `x0` is an O instance; and the exhaustive
split B/P/O of r2-g3 section 8, and of `LEAF_B.md` node Q, is unchanged.

**Net for the parent.** The lemma turns Q_II into one arithmetic-dynamical question (J10), with
*all* the margin/pinch machinery supplied and *no* BR assumed. It is a reduction: the parent Q_II
and `m2_fixed_pair_diameter` are not proved for any rational start, but the only missing input is
the rational membership of the kind-O manifolds.

## 6. What is proved, and what is not

**Proved here (exact; conditional on the hand joins J1-J6):** the energy bound `g <= b0`; the (L)
and (U) bounds and the two-sided pinch at every turn; the sharp far-turn pinch `104/441`;
the dichotomy kind B xor kind O with `MG <=> BR`; kind O forces Case II; the limit axis
`a_W in [d, b)`; homographic starts are kind B; the rationality of the flow's Taylor coefficients;
the two conditional assemblies.

**New, not in B4/B5:** the classification framing (the kind-O set as a rational-analytic manifold,
Proposition 4.1), the mapping of the membership question to a rational-analytic value (section 4),
and the explicit conditional assemblies 5.1-5.2.

**Not proved (open):** J10 — is the rational kind-O set empty? No rational start is decided either
way. J9 is a quoted ODE-theory join. The spin floor for all time (T) and the 183 ungated levels
(Sw) are other leaves' obligations and are untouched.

**Refuted, as a by-product:** nothing new. The state-level "transfer forces a positive margin" is
already refuted by `m2-band-transfer` (read). The universal Q_II is refuted *iff* a rational kind-O
start exists (open here).

## 7. Checks

~~~sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-analytic-kind-o-arithmetic.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-analytic-kind-o-arithmetic.chem.py
~~~

First command: 20 theorems, no false step; "resting 3 on sorry, 16 on assumptions". `--sorries`
lists two named steps: `the_stable_manifold_germ_is_rational_analytic` (J9) and
`the_rational_kind_O_set_is_empty` (J10). The theorems resting on them are only the two assembly
theorems; the pinch and dichotomy theorems (Part 1, Part 2) rest on no sorry. All numbers are exact
(Fraction); no float is used.

Commands run, exact result lines:

```
...: not finished (20 theorems; resting 3 on sorry, 16 on assumptions)
  ...:236: theorem 'the_stable_manifold_germ_is_rational_analytic'
    to show: J9: stable-manifold theorem for real-analytic (rational-germ) vector fields
  ...:246: theorem 'the_rational_kind_O_set_is_empty'
    to show: J10 open (P / Herman): rational kind-O set empty for every Case II datum?
```

## 8. Summary

* **Proved (exact, on J1-J6):** the two-sided pinch `(2/21) c_min/R_n <= u_n <= c_max/(R_n-b0)`
  and its sharp far-turn form `104 B_min/441 <= u_n R_n` and `u_n (R_n-b0) <= B_max`, with **no
  BR assumed**; the B4/B5 kind-B alternative `sup R_n < inf xor R_n unbounded`, `MG <=> BR`; kind O
  forces Case II; the limit axis `a_W in [d,b)`; homographic starts are kind B.
* **Reduced:** the arithmetic-dynamical classification of rational points on the kind-O manifolds
  to J9 (technical) and J10 (open, = statement P / Herman).
* **Conditional assemblies proved:** empty rational kind-O set `=>` Q_II, the common turn margin and
  `m2_fixed_pair_diameter` (after escapes to F2/P); a rational kind-O start `=>` universal Q_II
  false, routed to node O, D trichotomy preserved.
* **Not closed:** Q_II, the spin floor T, the ungated levels Sw. No rational start decided.
