# b4-p-parabolic-b1. P2 equality: the stable manifold, the integral structure, and the sharp residue

Serves node P2 of [LEAF_B.md](../../LEAF_B.md) and the c3-p2 core. Kind: **source /
assembly, with two new theorems and one obstruction.** Covers inventory residuals
**p-parabolic-r16** (the analyticity `AN`), **p-parabolic-r17** (the global reading
`GL`), **p-parabolic-r18** (the hand joins J1 to J9), **p-parabolic-r87** (equality as
an exact energy integral) and **p-parabolic-r88** (the IVT criterion) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

Status: **proved-conditional.** This second pass does not re-derive the assembly of
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md),
[r2-g5-p2-equality-as-exact-energy-integral](r2-g5-p2-equality-as-exact-energy-integral.md)
and [r2-g5-p2-ivt-criterion-for-later-preimages](r2-g5-p2-ivt-criterion-for-later-preimages.md);
it attacks the lemma where the first pass stopped. What is new:

- **Theorem S (new), section 2.** The residue `GL` (r88) is turned from a *sufficient*
  criterion (NICE + SIGN on the whole arrival set `Lambda`) into a *biconditional up to
  one degenerate case*, on the smaller connected limit set `L`. Sufficiency: opposite
  strict signs of `Delta o Pi` on `L` force a zero of the return defect, so `GL` holds.
  Necessity: `GL` near `x*` forces `0` to be a value of `Delta o Pi` on `L`. The gap
  between the two is exactly a one-sided touch at an extremum.
- **Theorem K (new), section 3.** The read-out route that gives `C^1` has an exact
  ceiling: its exponent ledger passes its *necessary* test for `C^1` and `C^2` and
  provably fails from `C^3`, so the read-out route cannot reach real-analyticity. The
  ledger is a necessary test only, and p2 stops at `|d^2 F(T)| <= C log T`, so `C^2`
  itself is not written out here. This is a precise obstruction behind the sorry `AN`
  (r16): this route cannot close it, so an independent analytic input is needed.
- **The obstruction, section 4.** `GL` is decided by `Delta o Pi` restricted to `L`, a
  datum of the passage kick over one compact excursion, which none of H16's hypotheses
  constrains. So no proof of `GL` from H16-structure alone exists.

The conditional inputs are **H16** (note 16, a hand proof under review), H16 in its
**exterior reading** (the `R''` bounds on descent too), **H_ret** (the reversed return
state is again in the family), and the joins **J1 to J9**. The two named sorries remain
`AN` (r16) and `GL` (r17, in the sharpened form of Theorem S). `strict_closed` is
**false**: the base is an unverified hand proof, the joins are read-only, and the two
leaves are open. No rational start is decided; no later preimage is shown to exist.

Program: [the checks](b4-p-parabolic-b1-stable-manifold-and-integral-structure.chem.py)
(16 theorems, 2 named sorries, 3 resting on assumptions). `--sorries` lists exactly AN
and GL.

## Joins by reading, and sources

Read in full: [p2-equality-is-stable-manifold.md](p2-equality-is-stable-manifold.md);
[r2-g5-p2-equality-as-exact-energy-integral.md](r2-g5-p2-equality-as-exact-energy-integral.md);
[r2-g5-p2-ivt-criterion-for-later-preimages.md](r2-g5-p2-ivt-criterion-for-later-preimages.md);
[CORE-c3-p2.md](CORE-c3-p2.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

Read in part: [LEAF_B.md](../../LEAF_B.md) (head and rows P1 to P3);
[r2-g5-p2-first-return-defect-all-orders.md](r2-g5-p2-first-return-defect-all-orders.md)
(header, introduction where the passage kick `mu(theta)` is defined, and sections 0 to 2);
[r2-g5-p2-return-both-signs-witness.md](r2-g5-p2-return-both-signs-witness.md)
(sections 1 to 3); the headers of
[b4-p-parabolic-b2](b4-p-parabolic-b2-computable-separation-equivalence.md),
[b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md),
[b4-p-parabolic-b4](b4-p-parabolic-b4-honest-d-prime-and-dichotomy.md),
[b4-p-parabolic-b7](b4-p-parabolic-b7-zq-and-rational-points-reduction.md) and
[b4-p-parabolic-b10](b4-p-parabolic-b10-relativization-and-witness-dimension.md).

Quoted through the leaves above, not opened here: `r2-g5-p2-no-open-certificate-for-equality`,
`r2-g5-p2-open-searches-halt-off-sigma`, `c3-p2-s2-l1`, `c3-p2-s3-l1`.

Not read, and nothing rests on them: Chazy 1922, Marchal-Saari, McGehee, Robinson,
Fenichel, Baldoma-Fontich-Martin (BFM), Guardia-Martin-Paradela-Seara, Pila-Wilkie,
Herman, Julliard-Tosel, Neishtadt. They are named only as where the questions live.
`c3-p2-s3-l1` records that it read the BFM abstract and section 2; the BFM **proof** is
unread there, so nothing here rests on BFM.

Hand joins that no program checks (the sources' labels, kept):

- **H16**, note 16, a hand proof that needs review: the radial graph and the sign
  dichotomy. Sections of note 16 read in the sources: 1 to 4, 6, 9.
- **J1 to J9** of the p2 leaf (r18); **J1 to J4** of the energy leaf; **J1 to J7** and
  `C_tide` of the IVT leaf.
- **Theorem S's** topological inputs: the flow is continuous in `(t, state)` away from
  collisions; the limit set `L` is compact, non-empty and connected (a nested
  intersection of continua); the intermediate value theorem.
- **Section 4's obstruction** (`GL` is not decidable from H16-structure alone): an
  informal hand argument, carried here as a join and not as a sorry, because it assumes
  nothing the ledger does not already assume and proves no lower bound on the residue.
- The textbook facts held as sorries in the round-2 leaves.

No float run is used anywhere. Every constant in the program is exact.

## 0. The lemma, and its exact hypothesis ledger

**Setting.** Positive rational masses, `G = 1`, `K = m + m3` with `m = m1 + m2`. At the
section `R = S`, the data are `d = (y, e, b)`: `y` an inner Kepler state in the compact
family `K` of H16 (energy negative and bounded away from 0, spin bounded away from 0),
`e = Y/R` a unit vector, `b ⟂ e` bounded. The speed is `v = R'`, with `0 <= v <= vmax =
3/sqrt(S)`, and `V = v e + b/S`, so `|h| = |b|` at the section. Write

    Delta = v - v*(d; S),      Sigma = { Delta = 0 },
    F = R'^2 + |h|^2/R^2 - 2K/R,     twice the outer Kepler energy per reduced mass,
    tau(x) = first return time to R = S   (tau = infinity if R stays above S).

The lemma's four clauses (A) to (D) are quoted in section 1 from the three source leaves.
**The ledger is the point of this section.** The clauses rest on exactly these
conditional inputs, and on no others:

| Input | Content | Kind | Used by |
| --- | --- | --- | --- |
| H16 (a)-(f) | radial graph, sign dichotomy, Lipschitz modulus of `v*` | note 16, hand proof under review | A, B, C, D |
| exterior reading | the `R''` bounds hold on descent too (H16 (a+)) | extra hypothesis, not in H16 as stated | C, D |
| H_ret | reversed return state of a turning start is in the family | extra hypothesis | D |
| J2 (p2) | r1 (3.2) and (6.2) on the critical shot, H16 for r1's hypotheses | hand | B |
| J1, J3-J9 (p2) | outcome topology, slow-fast form, Prop. D integrations, circle action, averaged-field bounds, bootstrap, implicit-function/Cauchy, second variations | hand | A, B |
| J1-J4 (E), J1-J7, C_tide (I) | energy-leaf and IVT-leaf joins | hand | C, D |

Two corrections the first pass already recorded, kept: H16 as stated gives its `R''`
bounds on **ascent**; the energy leaf uses them on the whole exterior and the IVT leaf
needs **H_ret**. So the assembly rests on H16 **plus** the exterior reading **plus**
H_ret, three inputs, not one. And clause (B) uses **J2**, the two-sided bound
`3K/(2R) <= R'^2 <= 5K/(2R)`, which is strictly stronger than H16 (a) alone: the upper
half follows from `F = O(R^-3)` and `|h| <= H`, but the lower half needs `F` not to fall
below `-K/(2R)`, which H16 (a) does not give.

## 1. The assembled clauses (A) to (D), kept

These are the first pass's clauses, quoted (not re-derived); the sources are the three
leaves above. The program re-checks only their shared algebra.

- **(A) [r18] `v*` is `C^1`, and `Sigma` is a `C^1` hypersurface.** The turn set is
  `[0, v*)`, the fast-escape set `(v*, vmax]`, and `v*` the only speed with `R` to
  infinity and `R'` to 0 (p2 Theorem A). `v*` is `C^1` by the averaging bootstrap of p2
  section 5 (one averaging step over the inner Kepler circle action) and the read-out of
  section 6 (`Sigma` is the graph `v = v*`, hence codimension one, closed, nowhere dense,
  null). Program: the read-out identity, the first-variation exponents, the Cauchy
  exponents.
- **(B) [r18] `Sigma` is the local stable set.** `Delta = 0` iff the orbit stays in
  `R >= S` with `R -> infinity` and `R' -> 0` (p2 Theorem B). The blow-up
  `x = R^(-1/2)`, `y = R^(1/2) R'`, `ds = dt/R^(3/2)` has the saddle `N = {x = 0,
  y = sqrt(2K)}`, a family of phase circles; `x ~ t^(-1/3)`. Uses H16 and J2.
- **(C) [r87] equality is an exact infinite-time integral.** `I(x) = F(0) + int_0^tau F'`
  equals `vinf^2 >= 0` on `{tau = infinity}`, and
  > **(C2)** `Delta = 0` iff ( `tau = infinity` and `I = 0` ) iff
  > ( `tau = infinity` and `F(0) = -int_0^infinity F'` ),
  with the tail `|F| <= 32 sqrt2 K a^2 R^-3`. Program: the identity `F' = 2V.W`, the
  telescoping `I = vinf^2`, the nonnegativity, the tail constant.
- **(D) [r88] the global reading reduces to a sign check.** NICE + SIGN on the arrival
  set `Lambda(x*, D)` gives `v_n -> v*`, `v_n < v*`, with `P(x_{v_n})` in `Sigma`. This
  is the first pass's form; **section 2 sharpens it to Theorem S.**

## 2. Theorem S (new): the sharpened residue `GL`, on the limit set `L`

The first pass left `GL` (r88) as "NICE + SIGN on `Lambda`": a *sufficient* condition on
the whole compact arrival set. This section replaces it by a biconditional on the
**limit set** `L`, the object the winding lemma actually produces.

**Setting.** Fix `x* = (d, v*)` in `Sigma`, `d` in the family. For `v < v*` put
`x_v = (d, v)`; let `P_in(x_v)` be the first inward crossing of `R = S` and
`P(x_v) = Pi(P_in(x_v))` the next outward crossing (p2 Proposition E). Let

    L = { limit points of P_in(x_v) as v -> v* from below },
    W = { Delta(P(x_v)) : v in (v*-e0, v*) },   the return defect along the speed line.

`L` is compact, non-empty and connected (the nested intersection of the continua
`closure{P_in(x_v) : v in (v*-e, v*)}`, as `e -> 0`; `v |-> P_in(x_v)` is continuous by
IVT Lemma E(2)), and every point of `L` is a limit of the curve `v |-> P_in(x_v)`. `L`
lies in `Lambda(x*, D)` (IVT leaf section 5).

**Theorem S.** Assume H16 (exterior reading), H_ret, NICE at every point of
`Lambda(x*, D)` (the passage reaches its first outward crossing with no collision and no
graze, in the interior of the family), and the joins **J1 and J5 of the p2 leaf** (outcome
topology; second variations and Proposition E), **J4 of the energy leaf** (tail calculus),
and **J1 to J7 of the IVT leaf with `C_tide`** (its Lemmas E(1), E(2), S, W). Then:

- **(i) [structure]** `Delta o Pi` is continuous on a neighbourhood of `L`, `P(x_v) =
  Pi(P_in(x_v))` for `v` close to `v*`, and the **cluster values** of `W` as `v -> v*`
  from below (the limits `lim Delta(P(x_{v_n}))` over `v_n -> v*`) are exactly
  `Delta o Pi(L)`. For `e0 > 0` small enough that every `x_v`, `v` in `(v*-e0, v*)`, has
  `P_in(x_v)` inside the NICE neighbourhood of the compact `Lambda(x*, D)` (possible by
  IVT Lemma E(2) and the openness of NICE), `W` is the continuous image of the interval
  `(v*-e0, v*)`, hence an interval.
- **(ii) [sufficiency]** If `Delta o Pi` takes a strictly positive value and a strictly
  negative value on `L`, then `0` is in `W`: there are `v_n -> v*`, `v_n < v*`, with
  `P(x_{v_n})` in `Sigma`. So `GL` holds and `P^-1(Sigma)` accumulates at `x*`.
- **(iii) [necessity]** If there are `v_n -> v*`, `v_n < v*`, with `P(x_{v_n})` in
  `Sigma` (`GL` near `x*`), then `0` is a value of `Delta o Pi` on `L`.
- **(iv) [classification]** Hence: if `Delta o Pi` keeps one strict sign on `L`, then
  `GL` fails near `x*` by this route; if it changes sign on `L`, `GL` holds near `x*`;
  the only undetermined case is a one-sided touch, `Delta o Pi >= 0` (or `<= 0`) on `L`
  with `0` attained as the extremum.

*Proof.* (i) NICE makes `Pi` continuous near `L` (IVT Lemma S) and `Delta` is continuous
(H16 (e)), so `Delta o Pi` is continuous there. By IVT Lemma E(1) there is no outward
crossing in `(0, tau]`, so `P(x_v) = Pi(P_in(x_v))`. If `w_n = Delta(P(x_{v_n})) -> w`
with `v_n -> v*`, a subsequence of `P_in(x_{v_n})` converges to some `z` in `L`, and
continuity gives `w = Delta o Pi(z)`; so the cluster values of `W` lie in `Delta o Pi(L)`.
Conversely, every `z` in `L` is a limit of the curve, so `Delta o Pi(z)` is a cluster
value of `W`. The image of an interval is connected, hence an interval.

(ii) Pick `z+`, `z-` in `L` with `Delta o Pi(z+) = +p > 0` and `Delta o Pi(z-) = -q <
0`. Since `z+-` are limits of the curve, there are speeds `v_n^+ -> v*` with
`Delta(P(x_{v_n}^+)) -> +p`, so for `n` large the defect is `> p/2 > 0`, and speeds
`v_n^- -> v*` with defect `< -q/2 < 0`. The interval `W` contains a positive and a
negative value, so it contains `0`: some `v` in `(v*-e0, v*)` has `Delta(P(x_v)) = 0`,
i.e. `P(x_v)` in `Sigma`. Letting `e0 -> 0` gives the sequence.

(iii) If `Delta(P(x_{v_n})) = 0` with `v_n -> v*`, then a subsequence of `P_in(x_{v_n})`
converges to some `z` in `L`, and `0 = lim Delta(P(x_{v_n})) = Delta o Pi(z)`.

(iv) Immediate from (ii) and (iii). QED.

**What Theorem S changes.** `SIGN` on `Lambda` (both signs on whole fibres of the
arrival set) is *stronger* than the hypothesis of (ii): `L` meets every fibre `{phi =
alpha}` (IVT Lemma W) and `L` is a subset of `Lambda`, so both signs on `Lambda` give
both signs on `L`, and (ii) recovers the IVT leaf's Theorem N. The new content is the
**necessity (iii)** and the **classification (iv)**: `GL` near `x*` is exactly "the
return defect attains `0`", and it is *obstructed* whenever `Delta o Pi` keeps one strict
sign on the connected set `L`. The finite, semi-decidable form of the check can be run on
a neighbourhood of `L` rather than all of `Lambda` (IVT section 7), which shrinks the
enclosure.

**Program.** `opposite_signs_in_the_return_defect_force_a_parabolic_return` (the
interval model of (ii): opposite strict signs force a zero strictly inside the speed
box), `a_single_signed_return_defect_has_no_parabolic_return_near_the_threshold` (the
obstruction of (iv)), `a_one_sided_touch_at_an_extremum_is_the_only_undetermined_case`
(the degenerate case of (iv)), and
`the_limit_values_of_the_return_defect_are_the_values_on_the_limit_set` (the finite
bookkeeping of (i)). Exact rationals; no dynamics.

## 3. Theorem K (new): the read-out ceiling, and why `AN` needs an outside input

The first pass left `AN` (r16) as "open, not needed by (A) to (D)". This section shows
*why* the read-out route cannot close it, with the exact exponent. It is a ceiling on
that route, not a proof of `C^2`: the exponent test below is necessary, not sufficient.

**Theorem K.** The read-out of p2 section 6 reads `C^k` of `v*` off the shooting roots
`v_T` only if the `(k+1)`-st data-variation of the finite-time read-out `F(T)` is
`o(T^2)`. The phase-to-the-`(k+1)` term of the averaged field drives the integrand like
`tau^(-3 + k + 1) = tau^(k-2)`, whose integral over `[0, T]` is `T^(k-1)`. Hence the phase
contribution is `o(T^2)` exactly when `k - 1 < 2`, i.e. for `k <= 2`, and provably not
from `k = 3`.

*Proof.* The exponent of the phase term in the `(k+1)`-st variation of `F(T)` is read off
the averaged field: the phase enters `F'` at order `tau^-3` (p2 6.1, `F' = O(tau^-3)`),
and each further data derivative of the phase block multiplies by `tau`, giving
`tau^(k-2)`; the integral over the leg `[0, T]` with `tau ~ T` is `T^(k-1)`. The Cauchy criterion for the `k`-th
derivative of `v_T` needs this contribution `o(T^2)` uniformly. `k - 1 < 2` iff `k <= 2`.
The arithmetic is exact in the program. QED.

**Consequences.** (1) The route proves `C^1` (the first pass's clause A). Its ledger
passes the necessary test for `C^2` too, but `C^2` is not written out (p2 stops at
`|d^2 F(T)| <= C log T`, a `log T` from the phase-phase second variation), so the ledger
is a ceiling on this route, not a proof of `C^2`. (2) It cannot prove `C^3`, let alone
real-analyticity: the phase term at `k = 3` grows like `T^2`, which is not `o(T^2)`. So
`AN` is not a gap in the write-up but a **ceiling of this route**: an independent
analytic input is required. The repo's
`c3-p2-s3-l1` supplies one (BFM's parabolic invariant-manifold theorem, Corollary 2.11),
whose proof is unread; so `AN` is *reduced to BFM*, not proved here. (3) `AN` is
independent of (A) to (D): `C^1` already gives the hypersurface, and `AN` does not imply
`C^2` by this route (p2 section 6). So the four clauses stand whether `AN` is true or
false, and Theorem K is a *precise obstruction to the structural route*, not to `AN`
itself.

**Program.** `the_read_out_ceiling_is_exactly_c_two` checks the exponent ledger for
`k = 1, 2, 3, 4` in exact integers.

## 4. The obstruction: `GL` is not decidable from H16

Theorem S isolates the residue exactly. `GL` near `x*` is equivalent to the return defect
`Delta o P` attaining `0`, which (Theorem S (i), (iii)) is a property of the single
function `Delta o Pi` restricted to the connected limit set `L`.

Now read H16's hypotheses. They constrain the **radial** graph (`R''` and `R'^2` bounds,
the sign dichotomy) and the **compactness** of the inner family (`r <= a`, `|h| <= H`).
They say nothing about the **passage kick**: the dependence of the return state on the
inner phase over one compact excursion through the periapse. That dependence is exactly
what `Delta o Pi` on `L` measures. Hence:

- **No proof of `GL` from H16-structure alone.** Any structural argument that uses only
  H16 (and the joins) sees `v*`, the graph, and the sign dichotomy, but not the function
  `alpha |-> Delta o Pi(L ∩ {phi = alpha})`. So it cannot decide whether that function
  takes both signs, which is the residue. This is the same shape as
  [b4-p-parabolic-b7](b4-p-parabolic-b7-zq-and-rational-points-reduction.md) Theorem B
  (the H16 hypotheses do not determine `Z_Q`) and
  [b4-p-parabolic-b10](b4-p-parabolic-b10-relativization-and-witness-dimension.md)
  (the fixed-field obstruction): the obstruction is about what the hypotheses carry, not
  about the physical system.
- **What does decide it.** An explicit passage computation. The IVT leaf's route needs a
  validated integrator and an explicit `C_tide` (r88 section 10); the first-return-defect
  leaf's route needs the passage kick `mu(theta)` on the circle (its section 5), whose
  first non-zero term is not found there. Neither exists in the repo. So `GL` stays open,
  and the residue is exactly `SIGN` on `L`.

This is a *precise obstruction*: it names the single datum (`Delta o Pi` on `L`) that
H16 does not fix, and it shows why no amount of H16 bookkeeping closes `GL`.

## 5. Clause (C): the precision repair, kept

The lemma's shorthand "`Delta = 0` iff `tau = infinity` iff `F(0) = -int F'`" is
imprecise, and the assembly uses the corrected form (C2). Two failures of the shorthand:
`Delta = 0` is **not** equivalent to `tau = infinity` (`Delta > 0` also has `tau =
infinity`); and the bare integral equation needs the clause "stays in `R >= S`" on the
same side. The program checks both: `I = vinf^2` is a nonnegative square, and a
`Delta > 0` orbit has `I = vinf^2 > 0`. The source already has the corrected form
(Theorem 1 (b) of the energy leaf); only the one-line summary needed repair.

**Why only structure certifies (r87).** On `{tau = infinity}`, `I = vinf^2 >= 0`, so
`Delta = 0` is a **minimum**: a bracket `|I - r| <= eps` proves `vinf^2 <= eps + r` at
best and cannot prove `I = 0`. This is the energy-side form of
[r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md),
and it is the reason the finite-time test `|F(T)| <= 32 sqrt2 K a^2 R(T)^-3` can refute
`Delta = 0` at a finite time for every `Delta != 0` orbit but cannot certify it.

## 6. Coverage, and the residual ledger

The P2 obligation is: on the section, decide the sign of `Delta` and certify `Delta = 0`
for a final parabolic departure, with the second-order structure used for later legs.

| P2 need | Clause | Source | Status |
| --- | --- | --- | --- |
| The threshold is a graph, `C^1`, codimension one | (A) | p2 5-6 | proved-conditional |
| `Delta = 0` is the local parabolic stable set | (B) | p2 3 | proved-conditional |
| Equality is an exact condition, not an open test | (C) | r87 4 | proved-conditional |
| Later preimages: the residue is a sign check on `L` | (D) + **S** | r88 6, section 2 | proved-conditional; residue open |
| Real-analyticity of `Sigma` | **AN** | r16 | open; ceiling **K**, section 3 |
| Whether any later preimage exists | **GL** | r17 | open; sharp form **S**, section 2 |

| Residual | Disposition here |
| --- | --- |
| r16 (`AN`) | Theorem K fixes the read-out ceiling at `C^2` (`C^2` itself not written out); `AN` reduced to BFM (unread), sorry |
| r17 (`GL`) | Theorem S sharpens it to `SIGN` on `L`; open, sorry |
| r18 (J1-J9) | kept as hand joins; ledger in section 0; clause (B)'s J2 is stronger than H16 |
| r87 (energy integral) | kept as (C); shorthand repaired in section 5 |
| r88 (IVT criterion) | sharpened by Theorem S; necessity (iii) and classification (iv) are new |

The four clauses cover the node *except* the two open leaves. They never use `AN`; (B)
and (C) together give the local stable set and its integral character; (D)/Theorem S is
the only statement about later legs. So the assembled lemma is proved **modulo** {H16,
the exterior reading, H_ret, J1 to J9} with exactly the two sorries `AN` and `GL`. This is
a coverage claim by reading, not a program check.

**Scope.** All of (A) to (D) and Theorem S is about a state on its **current** outward
leg with `R >= S0`. A rational start whose last leg comes after a return has an irrational
crossing state; Theorem S is exactly the (open) statement that reaches it. So even full
success here decides `Z_sec`, not `Z` (CORE-c3-p2 section 1).

## 7. Program: what it checks, and the exact output

`uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-b1-stable-manifold-and-integral-structure.chem.py`:

    16 theorems; resting 2 on sorry, 3 on assumptions

`--sorries` lists exactly:

- `the_critical_speed_is_real_analytic_in_all_data` (AN, r16);
- `a_returning_crossing_can_later_escape_parabolically` (GL, r17; sharp form `SIGN` on
  `L`, section 2).

The 3 assumption-backed theorems take `given(rr > 0)`, `given(finf == vinf^2)` and
`given(vinf >= 0)`. Checked without sorry: the read-out identity `F' = 2 R' w + 2 h h'/R^2`;
the telescoping `I = vinf^2`; the nonnegativity of `I`; the `Delta > 0` counterexample to
the bare chain; the tail exponents `-9/2 + 1/2 = -4`, `-4 + 1 = -3` with constant
`(2 sqrt2/3) C_W = 32 sqrt2 K a^2`; the time law `2/3`, `A0^2 = 9K/2`; the first-variation
bound `-5/3 < -1/3`; the `C^1` Cauchy exponents `-2` and `-1`; the crossing-maximum
bookkeeping; **Theorem K** (the `C^k` ceiling, exact integers); and **Theorem S** (the
four finite models of the L-criterion). No float is used; every number is an exact
`Fraction`. `uv run ruff check` and `ruff format --check` pass on the file.

## 8. Verdict

| Claim | Verdict |
| --- | --- |
| (A) `v*` is `C^1`; `Sigma` is a `C^1` hypersurface | proved-conditional (H16, J5-J9) |
| (B) `Sigma = W^s_loc(N)` on the section | proved-conditional (H16, J2) |
| (C) equality is an exact energy integral, with the `32 sqrt2` tail | proved-conditional (H16 exterior, J1-J4) |
| (D) `GL` reduces to a sign check | superseded by Theorem S |
| **S** `GL` near `x*` iff the return defect attains `0`; forced by opposite signs on `L` | **proved-conditional** (H16 exterior, H_ret, NICE, p2 J1/J5, energy J4, IVT J1-J7) |
| **K** the read-out's ledger passes for `C^2` and fails from `C^3` | **proved-conditional** (the J5-J9 ledger; `C^2` itself not written out) |
| `AN`: `v*` real-analytic | **open** (r16), sorry; reduced to BFM (unread) |
| `GL`: some later preimage exists | **open** (r17), sorry; sharp form `SIGN` on `L` |
| The obstruction: `GL` is not decidable from H16-structure | hand argument, section 4 |
| Existence: a rational P start, or none | **open**, untouched here (r22, r37, b7) |
| Strict closure | **false**: H16 unreviewed, joins read-only, AN and GL open |

The single most useful next step is now sharper than `CORE-c3-p2`'s: settle `SIGN` on an
explicit enclosure of `L` (or of `Lambda`) for one `x*`, which needs a validated
integrator and an explicit `C_tide` (r88 section 10), or compute the passage kick
`mu(theta)` and its sign (first-return-defect leaf section 5). Nothing here removes that,
and nothing here should be read as deciding any rational start.
