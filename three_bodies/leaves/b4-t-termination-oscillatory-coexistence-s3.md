# b4-t-termination-oscillatory-coexistence-s3: the coexistence / Sitnikov route for T3

Group **t-termination**, node T3 of [`LEAF_B.md`](../../LEAF_B.md) (the S3 route to
"coverage of every remaining rational input"). Covers the inventory residual IDs
**t-termination-r21** (H_O), **t-termination-r36** (the O-scheme FH trichotomy), and
**t-termination-r50** … **r54** (the five `c4-t3-s3-*` leaves), of
[`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 10. Kind: alternative / precise obstruction.
Program: [b4-t-termination-oscillatory-coexistence-s3.chem.py](b4-t-termination-oscillatory-coexistence-s3.chem.py).

**Status: reduced (corrected). `strict_closed = false`. The lemma is neither proved nor refuted,
and no rational start is decided either way.** This pass does **not** repeat the previous pass's
reduction. It makes two corrections and closes three steps, and it replaces the previous pass's
headline ("r21, r36, r50 are one arithmetic statement `H0(M_c)`") with a precise obstruction.

* **Correction A (the "unification" is one implication, not one equivalence).** The previous pass
  said r21 (`H_O`), r36 (the trichotomy) and r50 (`H0(M_c)`) are *the same statement*. What is
  actually derivable, given FH, completeness and R3, is the **one-way** implication
  `H_O ⟹ H0(O)` (Section 2). The converse is open, and `H_O` (a statement about the *interior of
  the set O*) and `H0(O)` (a statement about the *orbit closures of rational points*) are
  different objects. `H0(M_c)` is a statement about the top stratum; it is neither necessary nor
  sufficient for T3.
* **Correction B (T3 is not `H0(M_c)`; the route is vacuous or fails at the top stratum).** The
  previous pass ended "T3 off `Z(c)` ⟺ `H0(M_c)`". That equivalence is correct *for the off-`Z(c)`
  part*, but that part is **empty** unless a rational start with a Zariski-dense orbit exists
  (r50's `H0_M_c`, open; no example known, `c4-t3-s3-l4` L-Z). If it is empty, the equivalence
  says nothing about any actual input; if it is nonempty, the route *fails* there (no certificate
  exists, Theorem 1.3). Every rational `X` start that is *known* lies **on** `Z(c)` (the central,
  homographic and Sitnikov strata, `c4-t3-s1-l4`), and the S3 route has no coverage mechanism for
  a rational `X` start whose intrinsic stratum has `Her` true and is a proper subvariety
  (Section 3, the coverage gap). So the S3 route does not reduce T3, and `H0(M_c)` is only the
  clause at one stratum of an infinite family.

**Closed this pass** (proved by hand, checked exactly in the program):

1. **P1 (the dovetail is lift-free).** The dovetail of Theorem 1.2 uses only halting on a rational
   start, never the lift. So it is total on any set `S` of rational starts iff `S` misses `X`,
   lifted or not. The lifted-rational gap is therefore *only* about the classification "off `Z`",
   not about the dovetail (Section 2).
2. **P2 (the Q-closure of an irrational line is two Galois-conjugate lines).** The conic
   `y^2 - 2 x^2` is irreducible over `Q` but factors over `R`. So for a non-rational point the
   Q-Zariski closure can be strictly larger than the real orbit closure. This is the proved
   mechanism of the lifted-rational gap (Section 5): a rational start of `T3` lifts to a
   non-rational point of the lifted space, where the previous pass's `V_x` is the wrong object.
3. **P3 (a rational start on a KAM circle is one of infinitely many).** For an exact twist map
   with rational coefficients, the orbit of a rational point is rational, so a rational start on a
   KAM circle of irrational rotation number forces a dense rational orbit on that circle. S3-a is
   therefore "does a KAM circle contain a rational point", not "one coincidence" (Section 6).

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../LEAF_B.md) (T, T3, O rows), [`CONTINUE.md`](../../CONTINUE.md), [`leaves/README.md`](README.md), [`CORE-c4-t3.md`](CORE-c4-t3.md) | **read.** The T3 row's stale words re-checked against the leaf bodies. |
| [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 10 (t-termination, 64 residuals) | **read.** r21 = H_O; r36 = FH trichotomy; r50-r54 = `c4-t3-s3-l1`..`l5`. |
| All five [`c4-t3-s3-l*`](CORE-c4-t3.md) leaves and their programs | **read** (statements, sections, joins). S3-l3 and S3-l5 have no independent review; used as reported. |
| [`b4-o-oscillatory-c8-pi2-trichotomy`](b4-o-oscillatory-c8-pi2-trichotomy.md) (FH, Theorem D', R3, the reading of `O`/`Z`) | **read in full.** The O-scheme objects are theirs; I restate and rejoin. |
| [`c4-t3-s1-l1`](c4-t3-s1-l1-bounded-interior-is-nonwandering.md), [`c4-t3-s1-l2`](c4-t3-s1-l2-oscillatory-interior-is-nonwandering.md), [`c4-t3-s1-l4`](c4-t3-s1-l4-herman-on-the-standard-strata.md) (non-wandering; strata meeting X) | **read** (statements, the sections used). The central-stratum rational X start is there. |
| [`c4-t3-s2-l3`](c4-t3-s2-l3-codimension-two-strata.md) (Picard VI), [`c4-t3-s2-l4`](c4-t3-s2-l4-standard-strata-exact.md) (lifted-rational correction), [`c4-t3-s2-l6`](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md) (A1, genericity) | **read** (statements). |
| [`r2-g9-t3-oscillatory-sigma1`](r2-g9-t3-oscillatory-sigma1.md) (FH, TS, HS, INV, R3), [`t2-finite-checkability-of-witnesses`](t2-finite-checkability-of-witnesses.md) (Theorem 5, OC, L5') | **read** (statements). |
| Herman (ICM 1998), Moeckel 2007, GMPS 2022, Alekseev, McGehee 1973, Julliard-Tosel, Lins Neto, Pila-Wilkie, Bombieri-Pila, Fermat/Euler | **quoted, not read.** They name hypotheses or the state of the art. Only Herman (as Her), R3, FH and OC-rel are load bearing, and each is a named hypothesis, never a proved fact. Nothing here rests on an unread source. |
| Float runs (S3-l5 §7) | **evidence only, and withdrawn** for S3. No float is used as proof. |

Joins made by reading (no program checks them):

* **J-F.** F1 and F2 of `LEAF_B`: the hit search and the positive-speed escape search are sound and
  halt under their event; after an escape the clearance is decided. Read in
  `general_theorem.chem.py`; not re-proved.
* **J-L5'.** L5' Theorem 1 and Corollary 2.1: `V_x` exists, is invariant and Q-irreducible, and
  `Z_all = {y : V_y is not M}`. Section 1 re-proves the part used (Lemma 1.1).
* **J-FH.** The format hypothesis FH (`b4-o-oscillatory-c8`; t2 Theorem 5 read as a format).
* **J-R3.** R3: a degenerate box witness reduces to a variety one. Read; open in its own leaf.
* **J-D'.** Theorem D' of `c4-t3-s3-l1`/`b4-o-oscillatory-c8`: FH + completeness ⟹ (B) ∨ (C). Read.
* **J-NL.** The non-wandering Lemma for `R_d` (`c4-t3-s1-l2`), resting on Liouville only. Read.
* **J-Her / J-OC.** Her(W) (Herman on the level) and OC-rel (t2 Theorem 5(b)), each a named
  hypothesis. Read.
* **J-G / J-M.** Gordan's alternative; countable subadditivity of Lebesgue measure. Textbook.

## 0. The lemma, as a conjunction

Fix rational masses `m_i > 0`, `G = 1`, a hit distance `d > 0`. Work in the lift of t2: coordinates
`y = (q, v, s)`, `s_ij r_ij = 1`, a polynomial field `L` with rational coefficients. A **level**
`M_c` is the lifted level of the classical integrals at rational `c`. A **rational start** of the
task is a point of `Q^N` (asymmetric masses, positions, velocities all rational). A
**lifted-rational start** is one whose lift has `q, v, s` rational (so every `r_ij` rational);
this is a proper subset of the task's inputs. `X` is the promise set: `E < 0`, NOHIT(d) for all
`t >= 0`, no escape with positive limit speed; `X* = X ∩` (lifted-rational starts), the set the
previous pass's equivalences use. By the Chazy partition `X = B ⊔ P ⊔ O`.

* `V_x` = the zero set of the orbit ideal `I(x) = {f ∈ Q[y] : f(Φ_t x) = 0 for all t}`.
* `Z_all(W)` = the union of the proper invariant Q-subvarieties of a Q-irreducible invariant `W`.
* `D(W)` = the rational starts of `W` off `Z_all(W)`; **H0(W)**: `X* ∩ D(W) = ∅`.
* `Her(W)`: `X ∩ W` has empty interior in `W`. `T3-BV(W)`: every `x ∈ X* ∩ D(W)` is accepted by a
  sound certificate, under OC-rel.

The lemma `b4-t-termination-oscillatory-coexistence-s3` is the conjunction of r21, r36 and
r50-r54. The honest content of the route, after the corrections, is Sections 1 to 9.

## 1. The S3 equivalence chain, and the lift-free dovetail (r50, P1)

**Lemma 1.1 (intrinsic strata; L5' Lemma 2.1, re-proved for the part used).** (a) `I(x)` is a
prime ideal, closed under `L`, so `V_x` is an invariant, Q-irreducible subvariety holding `x`.
(b) An invariant Q-subvariety `W` holds `x` iff it holds `V_x`. (c) For a Q-irreducible invariant
`W` holding `x`: `V_x = W` iff `x` is off `Z_all(W)`. (d) Each rational start lies in exactly one
`D(W)`, namely `W = V_x`.

*Proof.* (a) For `f ∈ Q[y]`, `g(t) = f(Φ_t x)` is real analytic with `g^(k)(0) = (L^k f)(x)`. If
`f ∈ I(x)` then `g = 0`, so `Lf ∈ I(x)`; and `I(x)` is prime because a product of analytic
functions on an interval that is zero has a zero factor. (b) If `W` holds `x` and `f ∈ I(W)`, every
`L^k f ∈ I(W)` vanishes at `x`, so `g` has zero Taylor series, `g = 0`, `f ∈ I(x)`; so
`I(W) ⊆ I(x)` and `W` holds `V_x`. (c) `V_x = W` and `x ∈ W' ⊊ W` gives `W'` holds `V_x = W`, a
contradiction; conversely `V_x ⊊ W` (by (b)) holds `x`, so `x ∈ Z_all(W)`. (d) By (a), (c). ∎
(Program: `the_intrinsic_stratum_obeys_lemma_2_1_c`, `the_strata_D_of_W_partition_the_points`.)

**Theorem 1.2 (dovetail; S3-l1 Theorem 1, sharpened to be lift-free, P1).** Fix any set `S` of
rational starts of the task (points of `Q^N`, lifted or not). Run the hit search and the escape
search on `x ∈ S` in turn; it halts iff `x ∉ X`, with the right answer. Hence the dovetail is
total on `S` iff `S ∩ X = ∅`. With `S = D(W)`: the dovetail is total on `D(W)` iff `H0(W)`.

*Proof.* Soundness of both searches gives correctness. If `x ∈ X` neither event occurs and neither
search halts. If `x ∉ X`, `x ∈ Hit ∪ Esc` and that search halts, and the clearance test after an
escape decides. Neither search names the lift: each asks the rational data of `x` for an event, so
`S` may be any set of rational starts. ∎ (The search facts are J-F; the program checks the logical
shape, `the_dovetail_is_lift_free`.) **Verified this pass.** The previous pass stated Theorem 1.2
for lifted-rational starts only; it holds for all rational starts.

**Theorem 1.3 (per-stratum converse; S3-l1 Theorem 3).** Let `W` be a Q-irreducible invariant
stratum with `Her(W)`. If `x ∈ X*` has `V_x = W`, no sound certificate accepts `x` under OC-rel.
Hence `T3-BV(W)` and `Her(W)` give `H0(W)`.

*Proof.* Let `c = (t, Y, V)` be sound and accept `x` with `y = Φ_t(x) ∈ int_V(Y ∩ V)`. Then `V`
holds `V_x = W` (1.1b). There is an open set `O` of `V`, `y ∈ O ⊆ Y ∩ V`. The flow maps a
neighbourhood of `x` in `W` homeomorphically onto a neighbourhood of `y` in `W`, so
`U = Φ_t^{-1}(O ∩ W)` is open in `W` and holds `x`. For `z ∈ U`, `Φ_t(z) ∈ O ⊆ Y ∩ V`, so
`z ∈ T(c) ⊆ A_a ⊆ X`. So `U` is a nonempty open set of `W` inside `X`, against `Her(W)`. ∎

**Corollary 1.4 (the equivalence; S3-l1 Theorem 5).** For a Q-irreducible invariant `W` with
`Her(W)`: `(i) T3-BV(W) ⟺ (ii) H0(W) ⟺ (iii)` the dovetail is total on `D(W)`.

## 2. Correction A: H_O, the trichotomy and H0(O) are linked one way (r21, r36)

**Definition 2.1.** `H_O := int_M(O) = ∅`: kind O has empty interior in the integral level `M`.
Its negation is the trichotomy disjunct (B) `O` has nonempty interior in `M`.

**Theorem 2.2 (the trichotomy logic; r36, from FH + completeness).** With witness types `robust`
(`V_w = M` and `int_M(Y_w) ∩ U_{t_w} ≠ ∅`), `variety` (a proper invariant Q-variety) and
`degenerate` (`V_w = M`, empty interior): (1) a robust witness exists iff `¬H_O`; (2) FH and
completeness force `(B) ∨ (C)`, where `(C)` = every rational O start has a thin accepted witness;
(3) `(A)` ("O has no rational start") is subsumed by `(C)`; (4) under `Her(M)` (hence `H_O`) and
R3, `(B)` is false, so `(C)` holds. (Program: `the_complete_scheme_forces_B_or_C_not_A`,
`a_robust_witness_exists_exactly_when_O_has_interior`.)

**Theorem 2.3 (Correction A).** Assume FH, completeness and R3. Then **`H_O ⟹ H0(O)`**, where
`H0(O)` says no rational O start has `V_x = M`. The converse is **not** derivable and is open.

*Proof.* `H_O = ¬(B)`; Theorem 2.2(2) gives `(B) ∨ (C)`; so `(C)`. A thin accepted witness is a
proper invariant Q-variety `V_w` with `Φ_{t_w}(x) ∈ V_w`; invariance puts the tail in `V_w`, so
`V_x ⊆ V_w ⊊ M`, i.e., `H0(O)`. For the converse, `H0(O) ∧ ¬H_O` is consistent: if `O` has an
open piece `U`, the rational points of `U` are `O` starts (kind is invariant, and `U ⊆ O`), and
each may have `V_x` a proper invariant variety through it (as in the dense-family model of
`c4-t3-s3-l1` section 3, where `z` is a first integral). So `H0(O)` need not force `H_O`. ∎
(Program: `H_O_implies_H0_but_not_conversely`; the converse is the sorry `H0_O_vs_H_O`.)

**Consequence.** The previous pass's claim that r21, r36 and r50 are "the same statement" is an
overclaim. The derivable content is: `H_O ⟹ H0(O)`, and r36 is the trichotomy `(B) ∨ (C)`, decided
to `(C)` under `H_O`. `H_O` and `H0(O)` are statements about different objects (a set's interior
and rational points' orbit closures), and the direction `H0(O) ⟹ H_O` is a new open statement.

## 3. Correction B: the precise obstruction (r50)

**Lemma 3.1 (Theorem 1.2 applied to each stratum).** By Lemma 1.1(d) the rational starts of the
level split into the disjoint strata `D(W)`, `W` running over the Q-irreducible invariant
subvarieties. So `T3 = ∧_W T3-BV(W)`, and for each `W` with `Her(W)`, `T3-BV(W) ⟺ H0(W)`. In
particular the top stratum gives only the clause `T3-BV(M_c) ⟺ H0(M_c)`, about `D(M_c)` alone
(cf. the previous pass's Corollary 2.1: the dovetail is total on *all* rational starts iff
`H0(W)` holds for every `W`, iff `X* = ∅`). (Program:
`the_dovetail_covers_only_the_off_stratum_starts`.)

**Theorem 3.2 (Correction B: the S3 route is vacuous or fails at the top stratum).**
`H0(M_c)` is `X* ∩ D(M_c) = ∅`, a statement only about the rational starts whose orbit is Zariski
dense in `M_c`. Two cases:

1. **`H0(M_c)` holds.** Then `D(M_c) ∩ X* = ∅`: the top-stratum equivalence is satisfied
   *vacuously* (no rational start is off `Z(c)` and in `X`). It says nothing about the rational `X`
   starts, which by the case hypothesis all lie **on** `Z(c)`. T3 is not done: those starts need
   certificates that the top-stratum equivalence does not provide.
2. **`H0(M_c)` fails.** Then some `x ∈ X* ∩ D(M_c)` has `V_x = M_c`; by Theorem 1.3 no sound
   certificate accepts it (under OC-rel and `Her(M_c)`). So the S3 route *fails* at `x`: the "Yes"
   branch is a genuine input with no certificate of the route's kinds.

So `H0(M_c)` is neither sufficient (case 1) nor a certificate of success (case 2): it is the
vacuity of the top-stratum clause. Every rational `X` start that is *known* lies on `Z(c)` (the
central, homographic and Sitnikov strata, `c4-t3-s1-l4`), so case 1 is the live case and the route
has no mechanism for the on-`Z(c)` starts.

**The coverage gap (the precise obstruction).** For a stratum `W` and a start
`x ∈ X* ∩ D(W)`: if `Her(W)` is true, Theorem 1.3 shows that no sound certificate accepts `x`. So
the route reaches `x` only through `Her(V_x)` **false** (then the answer set has an interior piece
in `V_x`, though a certificate for `x` itself is still a separate requirement that `Her` false does
not supply). Hence T3, through this route, needs `Her(V_x)` false for every rational `X` start `x`.
`Her` is *known* to fail only on the central, homographic and Sitnikov strata (`c4-t3-s1-l4`,
`c4-t3-s3-l4` §3). Whether some other proper invariant Q-variety `W` carries a rational `X` start
with `Her(W)` true is open, and that is the class the route cannot reach: an *infinite family* of
open conditions (one per stratum), not the single statement `H0(M_c)`.

**The existence gap.** Case 1 above holds if no rational start has a Zariski-dense orbit. `c4-t3-s2-l6`
gets Zariski-dense rational starts only from A1 (`Z_all(M_c)` closed and proper), and `c4-t3-s2-l3`
shows A1 cannot come from any general D-variety theorem (Picard VI). No rational start with
`V_x = M_full` is known (`c4-t3-s3-l4` L-Z). So the existence gap is real and open.

## 4. The O-side of the route (r21, r36)

The non-wandering input. `c4-t3-s1-l2` (J-NL): an open set inside `R_d = B_d ∪ O_d` is
non-wandering, resting on Liouville (LIO) only. Hence if `O` had nonempty interior in `M`, then
`int(Ω) ≠ ∅`, contradicting Herman (HND). So HND `⟹ H_O`. This is the only route to `H_O` in the
frame; `H_O` itself is open (a robust O witness would force positive measure on `M`). `c4-t3-s3-l3`
§6.4 records that a positive **O** certificate needs `int O ≠ ∅`, which "contradicts Kolmogorov's
conjecture" and is not known. This leaf takes `Her(M_c)` / `H_O` as hypotheses.

## 5. OC-rel and the lifted-rational gap (r50, P2)

**Theorem 5.1 (without OC-rel the frame is vacuous; S3-l1 Theorem 4).** Let `V` be the level
`M_c`, or any invariant Q-subvariety, and `x` a rational regular point of `V` whose tangent space
contains no coordinate axis. Then a rational box `Y` with `x` at a corner and `Y ∩ V = {x}` exists,
so `c = (0, Y, V)` is a sound certificate that accepts `x` at the boundary of `Y`. (Gordan's
alternative, J-G.) Consequently the bare box-and-variety frame must be read with **OC-rel**
(acceptance in the interior of `Y ∩ V` relative to `V`), which is taken as the hypothesis
`OC_rel`. Whether the actual t2 formats satisfy OC-rel is a question about those formats.

**Theorem 5.2 (P2: the lifted-rational gap is a proved phenomenon).** A rational start of the task
lifts to a point `y = (q, v, s)` with `s_ij = 1/r_ij` irrational in general, so `y` is **not** a
rational point of the lifted space. For such a point the Q-Zariski closure `V_y = V(I(y))` can be
**R-reducible** and strictly larger than the real orbit closure. Exact model: on `R^2` take the
rational field `L = y ∂_x + 2 x ∂_y`; its invariant lines are `y = ±√2 x`, i.e. `q = 0` for
`q = y^2 - 2 x^2` (a first integral: `(y^2-2x^2)' = 2y·2x - 4x·y = 0`). `q` is irreducible over
`Q` (no rational `λ` has `λ^2 = 2`) but `q = (y - √2 x)(y + √2 x)`. The orbit of the point `p =
(1, √2)` is the single line `y = √2 x`, but its Q-Zariski closure is `{q = 0}`, the **union of
the two Galois-conjugate lines**. So for a non-rational point, "`V_x = W`" no longer means "the
orbit is real-Zariski dense in `W`". (Program:
`the_q_closure_of_an_irrational_line_is_two_galois_conjugate_lines`, exact with `√2` built from
`turn`.)

**Consequence.** This is the *mechanism* of the gap. For a lift-rational start, `V_x` is a single
real-irreducible variety and "`V_x = W`" matches the real orbit closure. For a non-lift-rational
start the lifted point is non-rational and `V_y` can be R-reducible, so "`V_y = W`" is a Q-variety
statement that need not mean the real orbit fills `W` (the orbit may fill only one Galois-conjugate
component). The previous pass stated the whole equivalence for `X*`, the rational points of the
lift, which is a proper subset of the task's inputs; the residual gap is that `V_y`, the object the
D(W)/`Z_all` classification names, is the wrong criterion for a non-lift-rational start. By P1
(Theorem 1.2) the dovetail itself is unaffected; the gap is in the classification, not the search.

## 6. S3-a and S3-b (r51)

**Theorem 6.1 (an integrable exact twist decides S3-a, vacuously off the strata).** Let
`T(θ, I) = (θ + a(I), I)` with `a` a rational polynomial, `a' ≠ 0`. Then `I` is a first integral,
so each level curve `{I = I_0}` is a proper invariant rational algebraic curve. Every rational
start `(θ_0, I_0)` lies on the proper invariant Q-variety `{I = I_0}`, hence its intrinsic stratum
`V_x` is contained in it; there are no rational starts "off the strata", and S3-a is vacuous for an
integrable twist. (Program:
`the_shear_twist_keeps_its_action_so_a_rational_level_holds_the_start`.)

**Theorem 6.2 (P3: a rational start on a KAM circle forces a dense rational orbit).** Let `T` be
an exact twist map with rational polynomial coefficients and an invariant circle `C` of irrational
rotation number, a graph over the angle. If `C` contains a rational point `p`, then `T^n(p)` is
rational for every `n` (rational coefficients keep the rationals) and is dense in `C`; so `C`
contains a **dense orbit of rational points**. Hence S3-a is "does some KAM circle contain a
rational point", and a positive answer gives infinitely many, not one coincidence. (Program:
`a_rational_coefficient_map_keeps_the_rationals`.)

**Theorem 6.3 (S3-a is decided for an integrable twist; open only for the non-integrable case;
S3-l2).** The model of `c4-t3-s3-l2` gives two closed invariant sets with the profile of `X`,
`K1^T = R × P1` with no rational point at all, and `K2^T = R × F` with a Zariski-dense rational
set; the pure twist structure does not decide whether a KAM set holds a rational point. The
question bites only for a **non-integrable** exact twist map with a positive-measure KAM set
(sorry `S3_a`).

**S3-b (open).** Find a function `q` on the energy level whose level sets contain the hit/escape
sets, and compute `D = q(rational starts)`. No such `q` is known; the three-body flow is not known
to be of the form `K(P)` for an invariant `q` (sorry `S3_b`).

## 7. The Sitnikov test model (r52, N0-N8)

The model is `z'' = - z / (z^2 + r(t)^2)^{3/2}`, `r(t) = (1 - e cos E)/2`, `E - e sin E = t`,
`0 <= e < 1`, `e` rational. It is a **test model**, not the three-body flow; the arithmetic core is
a statement about one analytic germ, and the reference measure is the height law, not Lebesgue.

* **Theorem 7.1 (N3 at `e = 0`, complete).** Kind is decided by one rational comparison, and the
  rational parabolic points are exactly `(0, ±2)`. `v^4 (4 z^2 + 1) = 16` becomes
  `u^2 + p^4 = (2 q)^4` with `u = 2 z p^2`, a Fermat quartic forcing `z = 0`, `v = ±2`. (Program:
  `the_parabolic_relation_reduces_to_the_fermat_quartic`,
  `the_only_small_rational_parabolic_points_are_the_centre_starts`. Fermat is a named step.)
* **Theorem 7.2 (N7, the axis Mahler question).** For small `e`, `v_0(e) = 2 + c e + O(e^2)` with
  `c = 1 - I/8` and `7/12 <= c <= 17/12`. So `(0, 2)` leaves the primary branch for `e > 0`, and
  the axis question is: **is `v_0(e)` rational for some rational `e`?** A Mahler-type question
  about a nonlinear-flow germ with Kepler's equation in its coefficients; no tool applies.
  (Program: `the_parabolic_slope_lies_between_7_12_and_17_12`,
  `the_melnikov_integrand_is_below_its_power_tail`,
  `the_convergence_factor_of_the_axis_change_of_variables`.)
* **N0-N2, N4-N6, N8.** Island coverage, no exact variety, transcendence of `W^s_e`, interior of
  `O_e`, certification of one rational `e`, the effective `e1`, the fate of `(0, 2)`: open as
  stated in S3-l3 §10. N3 and N7 are the arithmetic core (sorries `N3_T_e_cap_Q2`, `N7_axis_mahler`).

The model shows the S3 question lives in the thin set `T_e`, which has empty interior: no open
certificate reaches it, so any answer is arithmetic.

## 8. Theorem 4 (codimension two) and J-S (r53)

**Theorem 8.1 (S3-l4 Theorem 4).** Let `A` be flow-invariant with `H_A` (empty interior in the
joint level `W`). Let `x ∈ A` be a smooth point of `W` with `V_x = W`, `n = dim W`. Let `S` be a
semialgebraic set with `x ∈ S` and `S ∩ W ⊆ A`. Then the local dimension of `S ∩ W` at `x` is at
most `n - 2`. (Case `k = n`: `N` open in `W`, inside `A`. Case `k = n - 1`, transversal: the
flow-box sweeps an open set of `W`. Case `k = n - 1`, tangent: the ideal is `L`-closed, so `V_x ⊆
Y'`, `dim Y' = n - 1`, contradiction.) (Program:
`a_transversal_slice_and_the_field_span_the_full_tangent_space`,
`codimension_two_sets_can_cover_every_rational_point`.)

**What 8.1 does not reach.** (i) Non-semialgebraic acceptance sets: for an analytic hypersurface
`N`, the step `dim Y' = dim N` fails; the stable manifold of parabolic infinity `W_loc` is exactly
such an invariant analytic hypersurface inside `A_P` (t2 §5.1). (ii) Infinitely many open
conditions: a KAM-type proof checking `|k.omega| >= gamma |k|^{-tau}` for every `k` is a
non-semialgebraic acceptance set of empty interior and positive measure. So 8.1 rules out stable,
weakly stable and semialgebraic codimension-one proofs, and nothing more.

**J-S (open).** The secular frequencies at rational data come from Laplace coefficients
(hypergeometric in the semi-axis ratio) and are not controlled; values of hypergeometric functions
at algebraic points can be transcendental, so the toy-2 finiteness of S3-l5 §6 need not survive
(sorry `J_S`).

## 9. The count, and the withdrawn float (r54)

**Theorem 9.1 (count = decision; S3-l5 Theorem A).** `N_X(H)` is computable from above as the
limit of `N(H) - #{starts of height <= H whose dovetail has halted within s steps}`. From the
number `N_X(H)` alone, membership in `X` of every start of height at most `H` is computable, and
conversely. A finite simulation proves only upper bounds: it can confirm "No at height `H`" and
never "Yes". (Program: `the_count_recovers_membership_and_only_upper_bounds_are_certified`.)

**Theorem 9.2 (the reference measure; S3-l5 Theorem B).** The rational points of height at most
`H` equidistribute to the height law `nu_B`, not to Lebesgue; the measure bounds the asymptotic
share from above only. Under Herman the window is `[0, nu(closure X)]`, and a fat nowhere dense
set may hold no rational point.

**Theorem 9.3 (the two-degree-of-freedom float is withdrawn).** The S3-l5 float run is in a system
where an invariant torus separates the level, so `X` there can have interior; the Herman premise
is a statement for three or more degrees of freedom. The run does not test the S3 regime and is
withdrawn as evidence; it only illustrates 9.1.

## 10. Refuted and corrected claims

1. **Correction A.** "r21, r36 and r50 are one statement." False as stated: the derivable relation
   is the one-way `H_O ⟹ H0(O)` (Theorem 2.3); the converse is open.
2. **Correction B.** "T3 off `Z(c)` is `H0(M_c)`" is correct, but that part is empty unless a
   rational start with `V_x = M_c` exists, and T3 also needs the on-`Z(c)` starts (Theorem 3.2).
3. **"Every invariant variety obeys Herman."** False: a periodic orbit (S1-l5). The line is "carries
   an invariant measure", not "proper".
4. **"`V_x = M` for a rational start."** Never: the angular momentum is a polynomial first integral
   not constant on the energy level (S3-l4 Correction 1). The ambient set is the joint level `W`.
5. **"`T3-BV` holds for free."** In the bare frame it does, trivially, at any rational regular point
   with a generic tangent (Theorem 5.1); the fix is OC-rel.
6. **"The count's reference measure is Lebesgue."** False: it is the height law `nu_B` (9.2).
7. **"Rational data give a rational energy."** False in general: `E` lies in the multiquadratic
   field `Q(√u12, √u13, √u23)` (`b4-t-termination-oscillatory-coverage-transitions`).

None of these closes the parent; they remove tempting but false routes and correct overclaims.

## 11. Status, sorries, and what is left

**Status: reduced (corrected).** Shown by hand (with the arithmetic checked exactly): Lemma 1.1,
Theorems 1.2 (lift-free, P1) to 1.4, 2.2 and 2.3 (Correction A), 3.1 and 3.2 (Correction B, the
precise obstruction), 5.1 and 5.2 (OC-rel; the Galois mechanism, P2), 6.1 to 6.3 (S3-a, P3), 7.1
and 7.2 (Sitnikov), 8.1 (codimension two), 9.1 to 9.3 (the count).

**The precise obstruction (three gaps, no reduction).** (G1) *Existence:* the S3 route at the top
stratum is vacuous unless a rational start with a Zariski-dense orbit exists, and none is known;
if one exists the route *fails* there (Theorem 3.2). (G2) *Coverage:* a rational `X` start is
covered only if `Her(V_x)` is false, which is *known* only on the central, homographic and Sitnikov
strata; the middle class is an infinite family of open conditions, not one statement. (G3) *Inputs:*
the task's `X ∩ Q^N` includes starts whose lift is non-rational, where `V_x` can be R-reducible
(P2) and the D(W) classification does not apply. `H0(M_c)` is only the top-stratum clause, and the
route has no content on the on-`Z(c)` starts.

**Named sorries in the program** (`uv run chemlean --sorries`), 10, each a statement about every
rational start (or every rational `e`), not a case: `H0_M_c`, `Herman_on_the_level`,
`A1_z_all_is_closed_and_proper`, `OC_rel`, `H0_O_vs_H_O` (Correction A's open converse), `S3_a`,
`S3_b`, `N3_T_e_cap_Q2`, `N7_axis_mahler`, `J_S`. Joins by reading: J-F, J-L5', J-FH, J-R3, J-D',
J-NL, J-Her, J-OC, J-G, J-M.

**Not shown.** No rational start is decided either way. `H0(M_c)`, `H0(O) ⟹ H_O`, `Her(M_c)`, A1,
S3-a (non-integrable), S3-b, N0-N8 and J-S all stay open. The tree's single `sorry`
`what_is_left_is_open` is untouched; `general_theorem.chem.py` was not modified.

## 12. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-oscillatory-coexistence-s3.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-oscillatory-coexistence-s3.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-oscillatory-coexistence-s3.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-oscillatory-coexistence-s3.chem.py
```

Run 2026-12-13. `chemlean`: `not finished (22 theorems; resting 1 on sorry)`. The one theorem
resting on a sorry is `the_open_statements_are_named`; `--sorries` lists exactly the 10 names of
Section 11. `ruff check`: all checks passed; `ruff format --check`: already formatted. The 21
non-sorry theorems all evaluate `True` (the strata partition, the dovetail and trichotomy logic,
the class-bound separation, the Fermat/e=0 identities, the axis-slope bounds, the twist model, the
count, Theorem 4's steps, and the five new checks added this pass). No float is
used. Full checks
(ruff on the whole tree, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final
judge; `general_theorem.chem.py` was not modified, and no other file was edited or committed.
