# b4-m1-margin-b4: no open certificate of M1 near the GMPS horseshoe

Group `m1-margin`, node M1 outside H. Residual **m1-margin-r16** ("no open certificate", the r10-r17
block of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6). This leaf proves the **direct two-point
density in every open cell** and the certificate corollaries. It complements
[c2-m1-a4](c2-m1-a4-no-open-certificate-near-the-horseshoe.md) (the same bar, read from a "certified
set") and [b4-m1-margin-negative-03](b4-m1-margin-negative-03-computable-horseshoe.md) (the same
density with no certificate reading). Program:
[b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py](b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py)
(`uv run totum`: 36 theorems; `--sorries` lists five named steps).

**Status: proved-conditional; `strict_closed = false`.** Sections 3 to 5 are a complete hand proof of
the lemma and its corollaries, modulo five named inputs (section 8). Three things are new over the
first version of this leaf.

* **The GMPS source is read here, not quoted.** Thm 1.4, Thm 6.1, the topology footnote, Prop 6.4,
  Prop 6.5 and the paragraph after Prop 6.5 are read in the text of arXiv:2207.14351 on this box
  (section 0). The two joins J-top and J-LS are therefore **read** inputs, not second-hand quotes.
* **The certificate bar is sharpened.** A certified set is shown to have empty interior **in `X`**
  (Corollary 3'), which is strictly stronger than the first version's "its interior misses `cl(X)`",
  and strictly stronger than [c2-m1-a4](c2-m1-a4-no-open-certificate-near-the-horseshoe.md)'s
  Corollary 3 (section 5.3).
* **The dependency is split.** The pair/gap input is separated into a **pair-size bound** and a
  **nearest-pair-plus-gap** clause, and the **barrier** (Corollaries 1 to 5, the task's conclusion) is
  shown to need the pair-size bound alone; the nearest-pair and gap clauses are needed only for the
  positive witness `M` (section 6).

Nothing here settles what GMPS do not: the first version's reduction survives, and section 7 states
it as a precise obstruction — the lemma is exactly as hard as GMPS Thm 1.4.

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS, Guardia-Martin-Paradela-Seara, arXiv:2207.14351: **Thm 1.4** (p. 3), **Thm 6.1**, **Prop 6.4**, **Prop 6.5**, the **topology footnote (section 6, footnote 6)**, the **paragraph after Prop 6.5**, and the box around **eq (10)-(11)** | **read here**, in a text extraction of the PDF (`/home/ubuntu/gmps-src/gmps.txt`). I did not open the PDF image, and I did not read GMPS 3.1, 4.2, 9.2 (those are read in local-08, below). Quoted in section 2. |
| [b4-m1-margin-local-08-gmps-control](b4-m1-margin-local-08-gmps-control.md) and its `.totum.py` | **read in full.** It read GMPS sections 5, 6, 7, 9-12 and Appendices A-B; its (U) extraction is the source of J-SZ and J-NG. |
| [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) and its `.totum.py` | **read in full.** The far-turn sandwich `(275/686) B <= u R <= (345/343) B` at `R >= 8 r`, and the two calculus inputs it names. |
| [b4-m1-margin-local-01-turn-calculus](b4-m1-margin-local-01-turn-calculus.md) | **read in full.** The same sandwich in the group's language; it proves both constants. |
| [c2-m1-a4](c2-m1-a4-no-open-certificate-near-the-horseshoe.md) | **read in full.** The same lemma; this leaf is its direct re-proof and sharpening. |
| [b4-m1-margin-negative-03](b4-m1-margin-negative-03-computable-horseshoe.md), [b4-m1-margin-negative-04](b4-m1-margin-negative-04-herman-neighbourhood.md) | **read.** The same density without the certificate reading; the accumulation form `X cap cl(int B) = empty`. |
| [b4-m1-margin-a3](b4-m1-margin-a3-per-start-trichotomy.md), [b4-m1-margin-a6](b4-m1-margin-a6-robust-enclosure-impossibility.md) | **read.** The per-start trichotomy and the complementary global obstruction (no compact robust enclosure). |
| [c2-m1-c4](c2-m1-c4-rescope-node-m1.md), [r2-g4-ledger-K3](r2-g4-ledger-K3-margin-from-diameter-bound.md), [CORE-c2-m1](CORE-c2-m1.md), [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 | **read.** The trichotomy, K3's caveat on turns inside `S1`, the node M1, the residual block. |
| Wig90, Thm 2.3.3 and 2.3.5 (**inside** J-top) | **quoted, not read** (GMPS cite it; so does local-08). Nothing here rests on it beyond J-top, which is read in GMPS. |
| Herman, KAM, Liouville, Baire | **quoted, not read.** Not used: this leaf needs no invariant-circle or measure theory. |

No float run is used in any claim. Every program number is an exact fraction.

## 1. Setting and notation

Planar three-body problem (`G = 1`), masses `m0 != m1`, `m2 > 0`, centre of mass fixed, energy
`E < 0`, total angular momentum `Theta` large. GMPS build a section `Pi`, a return map `P`, and an
invariant set `X` of `P^M` with `h : X -> N^Z x T` a homeomorphism (J-top). The **symbol sequence**
of `x in X` is the `N^Z` coordinate of `h`. `N` is the index set of the strips, `{1, 2, ...}` up to a
relabelling.

Bodies `0` and `1` are the inner pair, body `2` the far body. With `q = x1 - x0`, `r = |q|`,
`Y = x2 - (m0 x0 + m1 x1)/(m0 + m1)`, `R = |Y|`, `B = m2 (m0 + m1)`, the margin at a turn is
`u = E_pair - E`, the excess two-body energy of the pair.

**Far turn.** A time with `R' = 0`, `R'' <= 0`, and `R >= S`, where `S >= 8 b0` is the section size and
`b0` the upper bound on the pair size from J-SZ. The turns of M1 are the far turns; apocentres inside
`S` are not M1 turns (K3 section 6.3). Write `R_n`, `u_n` for their radius and margin.

**Certified set.** A set `C` of starts such that every orbit from a point of `C` has the pair `{0,1}`
at every turn, `NOHIT(d)`, and a positive common margin `m > 0` with `u_n >= m` at every far turn. A
*sound* open test accepts an open set `U` only if `U` is certified. A continuous Lyapunov function `V`
certifies on `{V >= m}` if that set is certified. As in section 5, an accepted set is "every point of
it is certified"; only the margin conjunct is used in the barrier.

## 2. The GMPS statements, as read

Read here, verbatim where it matters.

* **J-top.** Thm 1.4: masses with `m0 != m1`, centre of mass fixed, then "there exists a section `Pi`
  transverse to `Phi^t` such that the induced Poincare map `P` satisfies ... There exists `M in N`
  such that the map `P^M` has an invariant set `X` which is homeomorphic to `N^Z x T`. Moreover ...
  `P^M : X -> X` is topologically conjugated to `(omega, theta) -> (sigma omega, theta + f(omega))`,
  `f : N^Z -> R` continuous." Thm 6.1 gives a homeomorphism `h : X -> Sigma` with
  `h circ F|X = sigma circ h`. The topology of `Sigma = N^Z` is given (section 6, with footnote 6
  supplying an equivalent metric) by the neighbourhood basis
  `J_j = {s in Sigma : s_k = s*_k, |k| < j}`. So `h` is a homeomorphism onto
  `N^Z x T` and the cylinders form a basis.
* **J-LS.** The paragraph after Prop 6.5 (end of the proof of Thm 1.4): "if one considers a bounded
  sequence in `Sigma`, the corresponding orbit in `X` is bounded. If one considers a sequence
  `{omega_k}` which is unbounded both as `k -> +-infinity`, the corresponding orbit belongs to
  `OS^- cap OS^+` ... the orbit keeps visiting for all forward and backward times a fixed neighborhood
  of the homoclinic channel ... but at the same time keeps getting closer and closer to infinity
  because the sequence is unbounded." The mechanism is in Prop 6.4 / Lemma 12.2: horizontal
  rectangles `H_n -> {p=0} = W^u(E_inf)` and vertical `V_n -> {tau=0} = W^s(E_inf)`, `F(V_n) = H_n`.

Two further facts, read in [b4-m1-margin-local-08](b4-m1-margin-local-08-gmps-control.md) and not in
the PDF here:

* **J-SZ.** GMPS 5.1 with eq (11) (`rho~ = L^2 (1 - e_c cos E)`, so the pair size is pinned between
  `L^2(1-e)` and `L^2(1+e)`) and 4.2: on every orbit of `X`, for all time, the inner pair size is at
  most `b0`.
* **J-NG.** GMPS 3.1 (`R ~ r~ = 2/x^2`; the triangle inequality gives `R > 2 rho`) and 9.2 (all
  pairwise distances `>= c1 L0^2`): on every orbit of `X`, for all time, `{0,1}` is the nearest pair
  and every pairwise distance is at least `d`.

## 3. The lemma, precise

Assume J-top, J-LS, J-SZ, J-NG, J-S. Let `W` be relatively open in `Pi` with `W cap X` nonempty. Then
`W cap X` contains two points.

**`x_b` (bounded).** Its forward symbol sequence is bounded. Its forward orbit has
`sup_t R = S_b < infinity`, the pair `{0,1}` at every turn, all gaps `>= d`, and

    u_n >= (275/686) B / S_b > 0        at every far turn.

So `x_b` has a common margin; M1 holds at `x_b` as a one-orbit statement.

**`x_u` (unbounded).** Its forward symbol sequence is unbounded. Its forward orbit has
`limsup_t R = infinity` and `liminf_t R < infinity`, the pair `{0,1}` at every turn, all gaps `>= d`,
and

    liminf_n u_n = 0                    over the far turns.

So every hypothesis of M1 except the margin holds at `x_u`, and the margin fails; M1 fails there.

## 4. Proof

### 4.1 The topology: every open cell holds both kinds

`W cap X` is nonempty and relatively open in `X`. By J-top, `h(W cap X)` is nonempty and open in
`N^Z x T` (since `h` is onto). The product topology has the basis `{J_j(w) x I}`, where
`J_j(w) = {s : s_k = w_k, |k| < j}` and `I` is an open arc of `T`. So `h(W cap X)` contains a basic
set `J_j(w) x I`. Fix `theta in I` and define two symbol sequences:

    s^b_k = w_k (|k| < j),    s^b_k = 1            (|k| >= j),
    s^u_k = w_k (|k| < j),    s^u_k = |k|          (|k| >= j).

Both lie in `J_j`. `s^b` is bounded by `max(max_k |w_k|, 1)`. `s^u` is unbounded in both directions:
for every bound `M`, the index `k = max(j, M + 1)` has `|k| > M`. Set `x_b = h^{-1}(s^b, theta)` and
`x_u = h^{-1}(s^u, theta)`; both lie in `W cap X`. Program:
`a_window_has_a_bounded_forward_extension`, `a_window_has_an_unbounded_extension_past_every_bound`,
`the_two_extensions_agree_on_the_window`, `every_nonempty_cylinder_holds_both_kinds`.

### 4.2 The bounded point

By J-LS a bounded forward symbol sequence gives a bounded forward orbit, so `sup_t R = S_b <
infinity`, and the orbit has the pair `{0,1}` and all gaps `>= d` by J-NG. At a far turn the radius
obeys `R_n >= S >= 8 b0 >= 8 r_n` (by J-SZ and
`a_bounded_pair_size_passes_the_far_turn_test`), so J-S applies: `u_n R_n >= (275/686) B`. Then

    u_n >= (275/686) B / R_n >= (275/686) B / S_b > 0,

because `R_n <= S_b`. This is one number for every far turn, so it is a common margin. If the orbit
has no far turn, the condition is vacuous and any `m > 0` works. Program:
`a_bounded_symbol_orbit_has_a_common_margin`, `a_radius_ceiling_gives_a_common_margin`.

### 4.3 The unbounded point

By J-LS, `s^u` unbounded both ways gives `limsup_t R = infinity` and `liminf_t R < infinity`. Choose
`c0` with `R(t) < c0` at arbitrarily large times. Fix any `T >= max(c0, S)` (this also gives
`T >= 8 b0`, since `S >= 8 b0`). Since
`limsup R = infinity` there is a time `t0` with `R(t0) >= T`; choose `t0` after a time `t_a` with
`R(t_a) < c0`, and choose `t_b > t0` with `R(t_b) < c0`. Let `t*` maximise `R` on `[t_a, t_b]`. Then

    R(t*) >= R(t0) >= T > c0 > R(t_a), R(t_b),

so the maximum is at an interior point and is strict. Hence `R'(t*) = 0` and `R''(t*) <= 0`: `t*` is
a turn. Also `R(t*) >= T >= S` and `S >= 8 b0 >= 8 r(t*)` by J-SZ, so `t*` is a far turn and J-S
applies:

    u(t*) <= (345/343) B / R(t*) <= (345/343) B / T.

As `T` is arbitrary, there are far turns with `u_n <= (345/343) B / T` for every `T`, so
`liminf_n u_n <= 0`. J-S's lower side with `R > 0` gives `u_n > 0` at every far turn, so
`liminf_n u_n >= 0`. Hence `liminf_n u_n = 0`. The pair is `{0,1}` and the gaps are `>= d` by J-NG;
the orbit does not escape (`limsup R = infinity` with `liminf R < infinity`), so there is no final
outward leg. Program: `an_unbounded_symbol_orbit_has_liminf_u_equal_zero`,
`an_unbounded_forward_symbol_forces_far_turns`, `a_radius_floor_forces_a_small_margin`,
`the_maximum_of_the_radius_is_an_interior_turn`, `the_margin_is_positive_at_every_far_turn`.

### 4.4 The two-point density

Points `x_b, x_u` lie in `W cap X`. Their fates differ as in 4.2 and 4.3. Program:
`every_open_set_meeting_X_has_both_fates`.

## 5. Consequences: the certificate bar

### 5.1 Open tests and open certified sets

**Corollary 1.** Let `U` be open in `Pi` and certified. Then `U cap cl(X) = empty`.

*Proof.* If `U cap X` were nonempty, apply the lemma with `W = U`: it gives `x_u in U cap X` with
`liminf u_n = 0` over the far turns. Then `x_u` fails the margin, so `x_u` is **not** certified —
certified needs a positive global margin, and `liminf_n u_n = 0` gives none. But `U` certified means
every point of `U` is certified. Contradiction. So `U cap X = empty`. Since `U` is open, a point of
`U cap cl(X)` would lie in a neighbourhood `U` meeting `X`; hence `U cap cl(X) = empty`. []

Note what this uses: only that `x_u` **fails** the certificate predicate. The predicate is a
conjunction (pair, `NOHIT`, margin); failing the margin conjunct is enough, and the pair clauses of
J-NG are not needed for the barrier. This is the refinement of section 6.

So no sound open test accepts any open set meeting `cl(X)`. A finite union of accepted open sets is
open, so the same holds for it.

### 5.2 Continuous Lyapunov functions

**Corollary 2.** Let `V` be continuous on an open `W0` with `W0 cap cl(X)` nonempty, and let `m > 0`.
Suppose `{V >= m}` is certified. Then `{V > m} cap cl(X) = empty`; equivalently `V <= m` on
`W0 cap cl(X)`.

*Proof.* `{V > m}` is open. If it met `cl(X)`, being open it would meet `X`; the lemma gives
`x_u in {V > m} cap X` with `liminf u_n = 0`, but `x_u` lies in `{V >= m}`, certified, contradiction.
[]

Forward invariance of `{V >= m}` is not needed. The bound `V <= m` on `cl(X)` is the exact bar: no
continuous Lyapunov level reaches positively into the closure of the horseshoe.

### 5.3 Certificate sets: the sharpened bar

The precise statement of "no certificate set with interior" is not `C cap cl(X) = empty` and not only
`int C cap cl(X) = empty`. The sharpest true form is about the **interior in `X`**.

**Corollary 3'.** Let `C` be certified. Then `C` has empty interior in the subspace topology of `X`
(it contains no relatively open nonempty piece of `X`); in particular `int C cap cl(X) = empty`.

*Proof.* Suppose `x in int_X C`. Then there is an open `V` in the section with `x in V` and
`V cap X` contained in `C`. `V cap X` is nonempty and relatively open in `X`, so the lemma gives a
margin-less `x_u in V cap X`, hence `x_u in C`. But `C` certified forces every point of `C`, in
particular `x_u`, to be certified. Contradiction. So `int_X C = empty`. The last clause follows: if
`V` were open with `V` contained in `C` and `V cap cl(X)` nonempty, then `V cap X` would be a
nonempty relatively open subset of `X` inside `C`, putting a point in `int_X C`. []

**Why it is sharper.** `int_X C = empty` implies `int C cap cl(X) = empty`, but not conversely: a set
can contain a relatively open piece of `X` (so `int_X C` is nonempty) while containing no section-open
set (so `int C = empty`), as `V cap X` with `V` open. Corollary 3' is the strongest of the three, and
it is what forbids `C` from swallowing even a relative piece of the horseshoe.

**This corrects the statement as posed, and sharpens the first version.** The literal
"no certificate set with interior" (i.e. `C cap cl(X) = empty`) is false: the bounded-symbol set

    M = {x in X : the forward symbol sequence of x is bounded}

is certified (4.2), meets `X` in all of `M`, is dense in `X` (every cylinder holds a bounded
extension, 4.1), and has empty interior in `X` (every basic open set of `X` holds an unbounded-symbol
point, 4.1). The finite model `the_model_certified_sets_have_empty_X_interior` and
`the_bounded_symbol_set_is_certified_dense_and_has_empty_interior` check exactly this. So the barred
object is the interior in `X`, and Corollary 3' is the right form.

### 5.4 Periodic points

**Corollary 4.** Let `x_p in X` have a periodic symbol sequence. Then M1 holds at `x_p`, and no open
neighbourhood of `x_p` is certified.

*Proof.* A periodic symbol sequence is bounded, so `x_p` is of the `x_b` kind and has a common margin
by 4.2 (with J-NG giving the pair and gaps). Every open `U` containing `x_p` meets `X` (it contains
`x_p`), so `U cap X` is a nonempty relatively open set, and the lemma gives `x_u in U cap X` with
`liminf u_n = 0`. So `U` is not certified. []

This is the "even at periodic points where M1 is true" clause. The existence of periodic points of
`X` is not asserted or used; any point of `X` with a bounded forward symbol behaves this way. The
model checks the periodic case (`a_periodic_point_has_the_margin_but_no_certified_neighbourhood`) and
the limit point off `X` (`a_limit_point_of_X_outside_X_has_no_certified_neighbourhood`).

### 5.5 M1 fails as an all-orbit lemma

**Corollary 5.** Take `W = Pi`, which is open and meets `X`. The lemma gives `x_u` with the pair
`{0,1}` at every turn (J-NG), `NOHIT(d)` for `d <= c1 L0^2`, no final outward leg, and
`liminf u_n = 0`. So M1 read as "same inner pair on consecutive trips gives a common positive margin,
for all orbits" is **false** for every choice of unequal inner pair and every far mass `m2 > 0`. This
agrees with a4 Corollary 5 and [c5-s2tail-A1](c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md); here
it is reached from the two-point density directly, with no Case II gate. Program:
`m1_fails_as_an_all_orbit_lemma`.

## 6. The dependency split (new)

The first version bundled the pair facts in one input `J-U`. Here they are split:

| Input | Content | Needed by the **barrier** (Cor 1-5)? | Needed by the **witness** `M` (Cor 3', 4)? |
| --- | --- | --- | --- |
| J-top | `h : X -> N^Z x T` homeomorphism | yes | yes |
| J-LS | bounded symbol `<=>` bounded orbit; unbounded both ways `=> OS^- cap OS^+` | yes | yes |
| J-SZ | pair size `<= b0` for all time | **yes** (only to meet the far-turn test `R >= 8 r`) | yes |
| J-NG | `{0,1}` nearest; all gaps `>= d` | **no** | yes |
| J-S | far-turn sandwich | yes | yes |

*Why the barrier needs no J-NG.* Corollary 1 concludes `U` is not certified from a single point
`x_u in U` that fails the certificate predicate. The predicate is a conjunction, and `x_u` fails the
margin conjunct (`liminf u_n = 0`, so no positive common margin). The other conjuncts of the predicate
— the pair, `NOHIT` — cannot rescue it, so they need not be established. The one place the pair input
enters the barrier is the far-turn test: J-S is stated for turns with `R >= 8 r`, and that is met only
because J-SZ bounds `r` by `b0`; the arithmetic is `a_bounded_pair_size_passes_the_far_turn_test`.
The nearest-pair and gap clauses enter only where `M` and Corollary 4 must genuinely satisfy the
certificate predicate, and where Corollary 5 needs the fixed-pair and `NOHIT` reading.

## 7. The precise obstruction (new)

**Claim.** Assume J-top. "Every nonempty relatively open `W` with `W cap X` nonempty contains a
bounded-symbol point and an unbounded-symbol point" is **equivalent** to: the bounded-symbol points of
`X` are dense in `X`, and the unbounded-symbol points of `X` are dense in `X`.

*Proof.* Given J-top, the statement of 4.1 is a pure statement about the full shift: every basic
cylinder `J_j` holds a bounded and an unbounded sequence, and that is all "dense in `X`" needs. The
two extensions `x_b, x_u` of 4.1 are exactly that; nothing about orbits enters. Conversely, density
of each kind makes every basic open set `J_j x I` hold a point of each kind, hence so does
`h(W cap X)`. []

So the **combinatorial** content of the lemma is trivial (section 4.1, checked in the program), and
the entire content is the **lifting**: J-LS (the symbol runs the excursion: GMPS 6.2, the paragraph
after Prop 6.5) plus J-SZ and J-S (the margin runs down with the radius: GMPS 5.1/4.2 and
c2-m1-a1). In particular the lemma entails the existence of an orbit of `X` in the Chazy class `OS`
with a fixed inner pair, which is exactly GMPS Thm 1.4's content. It cannot be closed in this repo
without GMPS, and a warning to the contrary would be false. This is the honest residual, not a step
that was overlooked: the barrier's truth and GMPS's horseshoe stand or fall together.

## 8. Corrections to the statement as posed

1. **"No certificate set with interior"** — the sharpest true form is `int_X C = empty` (Corollary
   3'), which implies `int C cap cl(X) = empty`. The literal `C cap cl(X) = empty` is false: `M` is a
   certified set meeting `X` with empty interior in `X`.
2. **"liminf u_n = 0"** is over the far turns. The full sequence of all apocentres may include
   apocentres inside `S`, where `u` can be negative (K3 section 6.3). Over all apocentres the correct
   statement would be `liminf u_n <= 0`, and it is not `= 0`.
3. **"No open test"** is under the soundness reading: the test accepts `U` only if every orbit from
   `U` is certified. An unsound test is not excluded, and cannot be: it may accept a wrong answer.
4. **"Even at periodic points"** holds for every point of `X` with a bounded forward symbol, which
   includes every periodic point (Corollary 4). No claim about periodic points outside `X` is made.
5. **The bounded margin** is `(275/686) B / S_b`, with `S_b` the supremum over the whole forward
   **orbit**, not just the turn radii.
6. **Equal inner masses and the polar band.** GMPS needs `m0 != m1` (the octupole `N3 ~ (m1 - m0)`
   vanishes at `m0 = m1`, c2-m1-b1). The lemma covers unequal inner masses only. It is planar
   (inclination 0 or pi); the polar band `H` (inclination near pi/2) is excluded and left to subtree
   H. For equal inner masses the conclusion is not claimed.
7. **The barrier needs only the pair size.** The first version's `J-U` bundled the pair size with
   `{0,1}` nearest and the gap floor. The barrier (Corollaries 1 to 5) needs the pair size alone;
   section 6 separates them and says where each is used.

## 9. What is not shown

1. **The five inputs are not re-proved here.** J-top and J-LS are read in GMPS (here); J-SZ and J-NG
   are read in local-08 (from GMPS 5.1, 4.2, 3.1, 9.2); J-S is read in c2-m1-a1 / local-01. No step
   of this leaf is strictly closed, because the horseshoe itself is external.
2. **Rational points.** `X` has no known rational point (local-08 section 5, a5, c2-m1-c3). The thin
   set `X` may hold none. Nothing here says a rational start has no certificate.
3. **Points of `W` off `X`.** Their fates are not known from this argument. The failing set `F` has
   `F cap X` dense in `X`; nothing says `F` has interior or positive measure. Arnold's question on the
   Lebesgue measure of the oscillatory set is untouched.
4. **The equal-inner-mass case and the polar band** (section 8.6).
5. **A certified set need not be open.** The bar is on open sets, sets with interior in `X`, and
   continuous Lyapunov levels. A non-open exact certificate (a tight-boundary invariant set, a
   periodic orbit with exact data, a torus with exact frequencies) is not excluded; see
   [b4-m1-margin-a6](b4-m1-margin-a6-robust-enclosure-impossibility.md),
   [b4-m1-margin-positive-02](b4-m1-margin-positive-02-exact-invariant.md), and
   [b4-m1-margin-a3](b4-m1-margin-a3-per-start-trichotomy.md) section 4. That is the surviving route
   for a per-start certificate, and it is open.

## 10. Joins made by reading, and the named sorries

Each is a named `sorry` in the program. None is re-proved here.

| Join | Content | Where read | Sorry |
| --- | --- | --- | --- |
| J-top | `h : X -> N^Z x T` is a homeomorphism; the cylinders `J_j` form a basis of `N^Z` | GMPS Thm 1.4, Thm 6.1, the section-6 topology (main text; footnote 6 gives an equivalent metric); **read here** | `J_top_homeomorphism_and_window_topology` |
| J-LS | bounded forward symbol `<=>` bounded orbit; unbounded both ways `=>` `limsup R = infinity`, `liminf R < infinity` | GMPS Prop 6.4 / Lemma 12.2, paragraph after Prop 6.5; **read here** | `J_LS_symbol_rate_and_windows` |
| J-SZ | pair size `<= b0`, all time on `X` | GMPS 5.1 eq (11), 4.2, Thm 7.4; read in local-08 | `J_SZ_pair_size_bound` |
| J-NG | `{0,1}` nearest, all gaps `>= d`, all time on `X` | GMPS 3.1, 9.2; read in local-08 | `J_NG_nearest_pair_and_gap_floor` |
| J-S | at a far turn `R >= 8 r`: `(275/686) B <= u R <= (345/343) B` | c2-m1-a1 sections 3-4; local-01 | `J_S_turn_sandwich` |

Two further readings, made by hand and checked in the finite model, are not sorries:

* **Definition of certified**: the margin is required at every far turn, with the pair `{0,1}` and
  `NOHIT(d)`. Section 1.
* **"Relatively open"** means open in the subspace topology of the section, as in J-top. Section 4.1.

## 11. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py
uv run totum --sorries three_bodies/leaves/b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py
uv run ruff check three_bodies/leaves/b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b4-no-open-certificate-near-horseshoe.totum.py
```

Exact result. The first prints the `@main` line

    b4-m1-margin-b4: the lemma, the sharpened bar and the finite model hold

then `not finished (36 theorems; resting 15 on sorry, 19 on assumptions)`; exit 0. The second lists
exactly five named steps — `J_top_homeomorphism_and_window_topology`,
`J_LS_symbol_rate_and_windows`, `J_SZ_pair_size_bound`, `J_NG_nearest_pair_and_gap_floor`,
`J_S_turn_sandwich`. `ruff check` prints `All checks passed!`; `ruff format --check` prints
`1 file already formatted`. No float literal appears; all program arithmetic is exact `Fraction`.
Full `ruff`/`pytest` and `--sorries` on `three_bodies/general_theorem.totum.py` belong to the final
judge; no file there changed. No other file was edited; nothing was committed.
