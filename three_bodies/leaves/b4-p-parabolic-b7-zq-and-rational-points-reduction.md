# b4-p-parabolic-b7: Z_Q is Σ⁰₂-complete over the H16 hypotheses

Group p-parabolic (node P, node P2, core c3-p2). Kind: new-math / reduction and
impossibility. Residuals covered: `p-parabolic-r22` and `p-parabolic-r37` (the zero set `Z_Q`),
`p-parabolic-r93` (rational points on `Sigma`), and `p-parabolic-r38` (the L5' witness, by the
window of Theorem E). Files: this note and
[`b4-p-parabolic-b7-zq-and-rational-points-reduction.chem.py`](b4-p-parabolic-b7-zq-and-rational-points-reduction.chem.py).

**Status: proved-conditional. `strict_closed` is false.** The lemma asks to cut the
rational-existence question `Z_Q` into sharp alternatives and to prove what cannot decide
it. That is done, and proved, in a different way from the earlier reduction: by the **exact
effective quantifier complexity** of the question, not by one more named route. It proves:
(A) the question is the rationality of one computable real, and it lies in `Σ⁰₂` (Theorem A);
(B) the H16 structural hypotheses do not determine it — an explicit family of admissible
graphs realises both answers (Theorem B); (C) over that class the question is
**`Σ⁰₂`-complete**, so it has no finite certificate of either answer and no `Δ⁰₂`
(limit-computable, halting-oracle) procedure decides it — the dovetail is `Σ⁰₁` and the
separation certificate is `Π⁰₁`, both strictly below it (Theorem C); (D) that complexity is
the common reason each earlier route lands short, and the decoupled Kepler stratum is the
easy `Σ⁰₁` layer (Theorem D). `Q1` (a rational P start) and `Q2` (the L5' dimension) stay
open, so no parent node is closed. The Kepler sub-item's existence half is proved; its
off-`Sigma` half is not (section 5).

This file **supersedes** the earlier content of `b4-p-parabolic-b7-zq-and-rational-points-reduction`
(its Theorems 1.2, 3.2, 4.1, 4.2 and Corollaries 3.3, 4.3), and the reduction parts of
`p2-no-algebraic-certificate`, `r2-g5-p2-rational-points-on-sigma`,
`r2-g9-t3-parabolic-witness-L5prime` and the P-arithmetic part of
`b4-x-integration-p-o-arithmetic`. It edits none of them. The L5' dimension window of the
earlier text is kept here as Theorem E, so residual `r38` stays covered. The earlier version of
this note is not preserved in the repository, so its numbered theorems are quoted from the
version read during the attack and are not rechecked here; nothing in Theorems A to E rests on
them.

## 1. Joins by reading, and sources

Read in full for this file: `CORE-c3-p2.md`; `c3-p2-s2-l1-decidable-iff-computable-separation`;
`c3-p2-s2-l6-honest-D-prime`; `r2-g5-p2-rational-points-on-sigma`; the earlier version of this note
`b4-p-parabolic-b7-zq-and-rational-points-reduction` (not preserved in the repository); `LEAF_B.md`;
`CONTINUE.md`. Read in part:
`c3-p2-s1-l1-critical-energy-expansion` (sections 0 to 3); `r2-g9-t3-parabolic-witness-L5prime`
(header, sections 0, 8, and Lemma 8; the Theorems 4, 5 and Corollary 5.1 used in Theorem E
are quoted through `t2`'s L5' and the earlier version of this note, not read directly);
`t2-finite-checkability-of-witnesses` (quoted through the
earlier version of this note); `p2-equality-is-stable-manifold` (quoted through the earlier version of this note and
`c3-p2-s1-l1`); `r2-g5-p2-open-searches-halt-off-sigma` (quoted through `c3-p2-s2-l1`).

| Source | Status |
| --- | --- |
| note 16 (H16), Theorem C1 of `p2-equality-is-stable-manifold` | **read through the leaves above**, not the note itself. Hand proofs under review. |
| McGehee 1973, Robinson 1984, Baldoma-Fontich-Martin; Moeckel 2007, Guardia-Martin-Paradela-Seara 2022 | **quoted, not read.** Nothing here rests on them; H16 is used as stated by the leaves. |
| `b4-x-integration-p2-equality` (FR1, NF_1) | **quoted through the earlier version of this note**, not read here. |
| Pila-Wilkie 2006, Bombieri-Pila 1989, van der Hoeven | **quoted through `c3-p2-s2-l1`, `c3-p2-s3-l4`**; not read here. |
| Post's theorem, the arithmetical hierarchy `Σ⁰₁ ⊂ Σ⁰₂`, "`W_e` finite is `Σ⁰₂`-complete" | **textbook**, stated by hand; not looked up. |
| Chazy 1922, Marchal and Saari; Bruns, Painleve | **quoted, not read.** Nothing rests on them. |

Hand joins no program checks them (all in this file, by hand):

- **(J1)** H16 and Theorem C1: `Sigma` is the graph of `v*` in `[1/sqrt S, 3/sqrt S)`; the H16
  structural hypotheses used in Theorem B are these plus the push monotonicity of `s2-l3`.
- **(J2)** `Delta(x) = v - v*(d; S)` is a computable real, uniformly on the rational section
  states (the sorry of `c3-p2-s2-l1` Step A, on `H16(a+)`, `H16(c)`, `J1`, `J3`, `J5`).
- **(J3)** The open searches halt exactly off `Sigma`, so `{Delta != 0}` is c.e. (`Σ⁰₁`).
- **(J4)** The closed-view dovetail `D'` of `c3-p2-s2-l6` is one procedure that halts exactly
  on the accepted set: a `Σ⁰₁` object.
- **(J5)** Theorem A's "countable `∃` of a `Π⁰₁` predicate is `Σ⁰₂`", and Theorem C's
  construction, are hand proofs, written out below; the program checks only their finite
  arithmetic.
- **(J6)** The L5' window, used only in Theorem E: `r2-g9-t3` Theorems 4 and 5 and
  Corollary 5.1, with Q_P and Q_T quoted. No program checks them.
- Read-only joins: note 16 (H16) and `C1` via the leaves; Q_P / Q_T (McGehee, Robinson,
  BFM; Moeckel, GMPS) quoted, nothing rests on them; Pila-Wilkie / Bombieri-Pila / van der
  Hoeven quoted, nothing rests on them.

No float run is used here. The program's numbers are exact `Fraction`s.

## 2. The exact object, and the upper bound (Theorem A)

Setting of `general_theorem.chem.py`: positive rational masses, `G = 1`, `E < 0`, NOHIT, any
far body. A start has **kind P** when one body leaves with `R -> infinity`, `R' -> 0`, and the
other two stay a bound pair that never hits. On a section `R = S`, `S >= S0`, the starts of
kind P meet the compact H16 family in

    Sigma = { Delta = 0 },   Delta(x) = v - v*(d; S),   x = (d, v),

a graph over the data `d` in the compact family `K` (J1). Let

    D_sec = { x = (d, v) : d in K with rational coordinates, v rational, 0 < v <= vmax },

the rational section states. **`Q1` is the question: is `Sigma ∩ D_sec` nonempty?** (a rational
section state on `Sigma`). This is `Z_Q` at the first outward crossing; the k-th crossing
version `Z_Q` of the task is the same question with `D_sec` replaced by the rational starts
whose k-th crossing exists. Write `U = { x in D_sec : Delta(x) != 0 }` and
`Sigma_sec = D_sec \ U`.

**Theorem A (the exact object, and the upper bound).** Assume (J1), (J2), (J3). Then:

- *(a) `U` is `Σ⁰₁` and `Sigma_sec` is `Π⁰₁`.*
- *(b) `Q1` — "`Sigma_sec` nonempty" — is `Σ⁰₂`.*
- *(c) For any candidate separation `phi`, "{phi} is valid" is `Π⁰₁` (validity of a given
  `phi`).*
- *(d) `Q1` is exactly "some computable real `v*(d)` is rational at a rational `d`"; it is
  not a question about the real graph, which is always nonempty.*

*Proof.* (a) `Delta(x) != 0` is a halting condition of the dovetailed searches, uniformly in
`x in D_sec` (J3): `U` is c.e. (`Σ⁰₁`), and its complement in `D_sec` is `Π⁰₁`. (b) `D_sec` is
countable and effectively enumerated (rationals are), and for each enumerated `x` the sentence
"`Delta(x) = 0`" is `Π⁰₁` (`for all n, |A_n(x)| < 2^-n`, with `A_n` the rational approximation
of (J2)). A countable `∃` of a `Π⁰₁` predicate is `Σ⁰₂` (J5). (c) `{phi valid}` is
`{ x in D_sec : Delta(x) != 0 => |Delta(x)| >= phi(x) }`; its complement is c.e. (exhibit
`x` with `0 < |Delta(x)| < phi(x)`), so it is `Π⁰₁` (this is `c3-p2-s2-l1` section 6, item 2,
restated for `Q1`). (d) `Sigma = {Delta = 0}` is the graph of `v*`, a nonempty real set for
every nonempty `K`; so the only content of `Q1` is meeting the rational points, i.e.
`v*(d) in Q` for some rational `d`. QED (J1 to J5).

**`Q1` bounds `Z_Q`.** A rational section state `x = (d, v)` is itself a rational start, in
Jacobi data, whose crossing at time 0 is itself; so `Sigma ∩ D_sec` nonempty implies `Z_Q`
nonempty (the `k = 0` case; join of `c3-p2-s2-l6`). The classification of `Q1` below is
therefore a lower bound for the classification of `Z_Q`, and `Z_Q` is `Π⁰₁` as a set by the
same argument with the k-th crossing state in place of `x` (the crossing state is a computable
real, `c3-p2-s2-l1` J6).

**Why the levels matter.** `U` is `Σ⁰₁` and `Sigma_sec` is `Π⁰₁`: the searches decide
non-membership one side at a time. `Q1` is `Σ⁰₂`: one quantifier higher. And the separation
certificate is `Π⁰₁` (part (c)). So "find a `phi`" (validity, `Π⁰₁`) and "find a rational
zero" (`Σ⁰₂`) are not the same statement and sit at different levels. This sharpens the
earlier version's Theorem 1.2, which said only that `Sigma_sec` empty and `Sigma_sec`
nonempty-decidable both admit a `phi`: they do, and `phi`-validity is `Π⁰₁`, one level below
the `Σ⁰₂` existence question.

## 3. The H16 hypotheses do not determine the answer (Theorem B)

Fix `S = 10000`, whose H16 bracket is `v^2 in (1/S, 9/S) = (1/10000, 9/10000)`, i.e.
`v in (1/100, 3/100)`. On `K = [0, 1]` (`k = 1` data coordinate), and a parameter `theta`,
define the affine graph

    v*_theta(d) = 11/1000 + (8/1000) theta + (8/1000)(d - d0),   d0 = 0.

**Theorem B (under-determination).** *Let `theta` be any real in `[0, 1]`. Then*

- *(a) `v*_theta` is real-analytic on `K`, strictly increasing in `d`, with values in the
  H16 bracket for every `theta in [0, 1]`; it is computable in `theta`. So every `v*_theta` is
  an admissible H16 graph with the same structure as `v*` (J1).*
- *(b) the family carries a monotone push: shifting `theta` up or down moves the whole graph up
  or down and keeps strict increase, so the push-monotonicity that `s2-l3` attributes to the true
  `v*` is realisable inside the family (an outward push reading as `theta -> theta - h`).*
- *(c) for rational `d`, `v*_theta(d) in Q` iff `theta in Q`. Hence `Q1` holds for `v*_theta`
  iff `theta in Q`. So the H16 structural hypotheses — computability, real-analyticity, strict
  monotonicity, the bracket, the push, and being a closed null graph — are satisfied by
  members with `Q1` true and members with `Q1` false.*

*Proof.* (a) An affine function is real-analytic; `8/1000 > 0` gives strict increase. The
range for `theta, d in [0, 1]` is `[11/1000, 27/1000]`, with squares in
`[121/10^6, 729/10^6] ⊂ (1/10000, 9/10000)` (program:
`the_family_is_strictly_increasing_and_inside_the_bracket`). (b) The shift `theta -> theta + h`
adds the constant `(8/1000) h` to the graph and keeps increase. (c) For rational `d`, the
term `(8/1000)(d - d0)` is rational, so `v*_theta(d) in Q <=> theta in Q` (program:
`a_rational_value_is_carried_entirely_by_the_shift`; the rational member `theta = 0` takes
rationally many rational values, program
`the_rational_member_hits_every_rational_section_state`). For `theta` irrational, `v*_theta`
takes no rational value at any rational `d`, since that would make `theta` rational. Existence
of an irrational is the standard `sqrt(2)`, closed by descent (program checks the finite table
`two_q_squared_is_never_a_square_for_q_up_to_400`). QED.

**Lemma B0 (`sqrt(2)` is irrational).** *No rational `p/q` has `(p/q)^2 = 2`.* Suppose
`p^2 = 2 q^2` with integers `p, q > 0` and `q` least. Then `p^2` is even, so `p` is even,
`p = 2 p'`; then `4 p'^2 = 2 q^2`, so `q^2 = 2 p'^2` and `q` is even, `q = 2 q' < q`, a
smaller solution `q'`, against leastness. QED. (Finite table checked by the program; the
descent is this hand proof.)

**Consequence.** No theorem that uses only the H16 structural hypotheses can decide `Q1`: all
of them hold of a `theta = 0` member (with `Q1` true) and of a `theta = sqrt(2)` member (with
`Q1` false). This is the exact sense in which the earlier version's Propositions 2.1 (no algebraic
invariant), 2.2 (no gap ladder) and 2.3 (no Pila-Wilkie count) fall short: each uses only such
structure. It strengthens the earlier version's Corollary 3.3 by adding real-analyticity, strict
monotonicity and the push, and by making both members explicit. It does **not** say the true
`v*` is affine, or that `Q1` is false; it says the statement cannot be proved from the listed
properties alone.

## 4. Q1 is `Σ⁰₂`-complete over the class (Theorem C)

Theorem A gives `Q1 in Σ⁰₂`. The matching lower bound is a classical recursion-theory
construction, made here for this class.

**Lemma C0 (a computable real rational exactly when `W_e` is finite).** *There is a computable
map `e -> alpha_e` into `[1/4, 3/4]` with: `alpha_e in Q` iff `W_e` is finite.*
Construction. Fix a computable enumeration `q_0, q_1, q_2, ...` of `Q ∩ (1/4, 3/4)`. A machine
builds a nested sequence of closed rational intervals `I_0 ⊇ I_1 ⊇ ...`, `|I_t| <= 2^-t`,
with a candidate point `p_t in I_t`; start `I_0 = [1/4, 3/4]`, `p_0 = 1/2`, counter `c = 0`. At
stage `t`, run the enumeration of `W_e` for `t` steps. If a new element of `W_e` appears,
increment `c`, let `q = q_{c-1}`, and replace `I_t` by a closed subinterval `J ⊆ I_t` with
`|J| <= |I_t|/2` and `q ∉ J` (possible: take a half of `I_t`, or, if `q` is the midpoint, a
quarter), then set `p_{t+1}` to the midpoint of `J` and `I_{t+1} = J`. If no new element
appears, set `I_{t+1}` to the half of `I_t` containing `p_t` and `p_{t+1} = p_t`.
Then `alpha_e := ∩_t I_t` lies in `[1/4, 3/4]` and is a computable real (the `n`-th
approximation is the midpoint of `I_n`, width `<= 2^-n`).
- If `W_e` is finite, from the stage `t_0` of the last element on, every step takes the half
  containing `p_{t_0}`, so `∩_t I_t = {p_{t_0}}`, a dyadic rational: `alpha_e in Q`.
- If `W_e` is infinite, infinitely many elements appear; the `j`-th new element carves `q_{j-1}`
  out of the nested interval, so `q_{j-1} ∉ I_t` for all `t` past that stage, and
  `alpha_e in I_t` gives `alpha_e ≠ q_{j-1}` for every `j >= 1`. Since the `q_j` enumerate
  `Q ∩ (1/4, 3/4)`, `alpha_e ∉ Q`. QED.

`{e : W_e finite}` is `Σ⁰₂`-complete (textbook; `∃n ∀m>n, m ∉ W_e`).

**Theorem C (the exact strength).** *Assume (J1), (J2), (J3). Let `𝒞` be the section graphs
satisfying the H16 structural hypotheses of Theorem B. Then:*

- *(a) `Q1` is `Σ⁰₂` on `𝒞` (Theorem A), and `Σ⁰₂`-hard on `𝒞`: the map
  `e -> v*_e := v*_{alpha_e}` of Lemma C0 lands in `𝒞` and `Q1(v*_e)` holds iff `W_e` is
  finite. So `Q1` is `Σ⁰₂`-complete on `𝒞`.*
- *(b) `not Q1` is `Π⁰₂`-complete on `𝒞`. So neither `Q1` nor `not Q1` is c.e.: there is **no
  finite certificate of existence and none of emptiness**, uniformly over `𝒞`.*
- *(c) No `Σ⁰₁`, `Π⁰₁` or `Δ⁰₂` procedure decides `Q1` on `𝒞`. In particular the closed-view
  dovetail `D'` (a `Σ⁰₁` object, J4) and any separation certificate (validity `Π⁰₁`, Theorem
  A(c)) are strictly below the question: neither can be the decision, even in the limit.*

*Proof.* (a) By Lemma C0, `alpha_e in Q` iff `W_e` is finite, and by Theorem B(c) `Q1(v*_e)`
iff `alpha_e in Q`. The map `e -> v*_e` is computable and lies in `𝒞` (Theorem B(a)). So the
`Σ⁰₂`-complete set `{e : W_e finite}` reduces to `Q1`, giving hardness; Theorem A gives the
upper bound. (b) The complement of a `Σ⁰₂`-complete set is `Π⁰₂`-complete; a c.e. set that is
also `Π⁰₂`-complete would make `Σ⁰₂ = Π⁰₂`, false. (c) A deciding procedure has a `Δ⁰₂`
decision set (a `Σ⁰₁` or `Π⁰₁` procedure is even lower). But `Q1` on `𝒞` is `Σ⁰₂`-complete,
hence not `Π⁰₂`, hence not `Δ⁰₂ = Σ⁰₂ ∩ Π⁰₂`. QED (J5).

**What Theorem C does and does not say.** It does not say the true `v*` gives an undecidable
question; the true `v*` is one member, and a proof about its special arithmetic could decide
`Q1`. It says: the only inputs are this value, no finite object of the built-in kinds can
settle it, and the question is exactly the rationality of a computable real — the hardest
`Σ⁰₂` shape of that kind. This is the sharp alternative the lemma asked for, replacing "open"
by "`Σ⁰₂`-complete over the hypotheses, so provably beyond every finite certificate and every
limit-computable procedure".

## 5. The routes, the Kepler stratum (Theorem D), and the L5' window (Theorem E)

**Theorem D (why each named route lands short, and the decidable stratum).** *Assume (J1) to
(J4). Then:*

- *(a) The three routes of the earlier version of this note — algebraic-invariant emptiness, the gap ladder,
  Pila-Wilkie — each produce a `Σ⁰₁` or `Π⁰₁` object: a non-membership event, a bounded window
  or a count. Since `Q1` is `Σ⁰₂`-complete over exactly such hypotheses (Theorem C), none can
  be complete as it stands. This is the shared reason the three stated routes land short; it is
  not a claim that no extension of those shapes could ever reach the question.*
- *(b) The decoupled (Kepler) stratum is the easy `Σ⁰₁` layer. The radial Kepler family
  `S = 2 K t^2`, `v = 1/t`, d0 = 0 has `F(0) = v^2 - 2K/S = 0` and `2 K S = (2 K t)^2` a
  rational square; for `K = 3`, `t = 2` it is a rational point `(S, v) = (24, 1/2)` inside the
  bracket, sitting in the `F = 0` exception `N2` of `p2-rational-start-diophantine`. Its
  membership is the decidable rational-square condition `2 K S = square`, a `Σ⁰₁` fact
  (program: `the_kepler_family_has_zero_outer_energy`,
  `the_kepler_stratum_has_a_decidable_rational_point`). So a rational Kepler parabola always
  exists, and the whole difficulty of `Q1` is the coupling: whether the coupled `v*` passes
  through such a rational point.*

*Proof.* (a) The earlier version's Prop. 2.1 is a property of the Zariski closure (`Π⁰₁`-flavoured
universal statement), Prop. 2.2 and Prop. 2.3 produce non-membership events and counting
bounds (`Σ⁰₁`); none is a `Σ⁰₂`-complete predicate, so by Theorem C none decides `Q1` over the
class it reads. (b) The program checks `v^2 = 2K/S` and `2KS = (2Kt)^2` exactly, both rational
conditions decided by clearing squares. QED.

The first statement of the lemma, "a Kepler-level rational parabola exists", is proved in the
sharpened form of Theorem D(b): the rational point `(24, 1/2)` exists and its membership in the
decoupled `F = 0` stratum is decidable. The second statement, "it lies off `Sigma`", is **not
proved here**. For a zero-tide (decoupled) start, `Delta = 0` iff `F(0) = - int_0^infty 2 V.W dt`
(`r2-g5-p2-rational-points-on-sigma` sections 3.2 and 3.3, read); with `F(0) = 0`, being off
`Sigma` is exactly the statement that the rational-start tidal integral does not vanish, which is
not established in this leaf or in `r2-g5`. The level analysis of Theorem C explains why the
existence question for the coupled `v*` is the `Σ⁰₂` obstruction; it does not place this
particular Kepler point off `Sigma`. The off-`Sigma` sub-item therefore remains open.

### The L5' window (residual `r38`)

**Theorem E (`r2-g9-t3` Theorems 4, 5 and Cor. 5.1; J6).** *Assume Q_P, Q_T. Let `x` be a
rational start of kind P with an accepted finite witness of the covered formats. Then
`2 <= dim V_x <= n - 3`, where `V_x` is the smallest invariant algebraic variety through `x`
and `n - 1 = dim M` is the level of all classical integrals. So the codimension of `V_x` in
`M` lies in `[2, n - 3]`, a window that is nonempty exactly for `n >= 5`.*

*Proof.* `r2-g9-t3` Theorem 5 gives `dim V_x >= 2` (the orbit of a P start is never an algebraic
curve, by Bezout against a hyperplane the limit Kepler ellipse crosses infinitely often);
`r2-g9-t3` Theorem 4 and Cor. 5.1 give `dim V_x <= n - 3`; so the codimension `(n-1) - dim V_x` lies
in `[2, n-3]` (program: `the_L5prime_dimension_window_has_codimension_two_to_n_minus_three`,
`the_L5prime_window_is_empty_below_n_five`). QED (J6). This is residual `r38`; whether the true
rational P start meets the bound is `Q2`, open.

## 6. What the program checks, and the sorries

`uv run chemlean three_bodies/leaves/b4-p-parabolic-b7-zq-and-rational-points-reduction.chem.py`:
`not finished (14 theorems; resting 4 on sorry, 2 on assumptions)`, exit 0. The eight theorems
that rest on neither a sorry nor an assumption are exact rational or symbolic: the finite-cover
least bound; the rational member's values; the bracket and strict increase at `S = 10000`; the
finite `sqrt(2)` table; the half-interval carve-out; the Kepler rational point; and the two L5'
window facts. The two "on assumptions" are the symbolic lemmas with a `given` hypothesis: the
shift identity (`given theta - lam d0 + lam q - r == 0`) and the Kepler energy identity
(`given t > 0`); `--evidence` names both.

`uv run chemlean --sorries ...` lists exactly four: `delta_is_a_computable_real_on_the_rational_section_states`
(`c3-p2-s2-l1` Step A, J2), `sigma_is_a_c1_graph_in_the_H16_family` (H16, C1, J1),
`a_rational_start_of_kind_P_exists` (Q1, open), `every_rational_P_start_has_dim_V_le_n_minus_three`
(Q2 / L5', open).

Not run, as instructed: `ruff` on the whole repo, `pytest`, and
`uv run chemlean --sorries three_bodies/general_theorem.chem.py`. The program is standalone
and changes no repository program, so `general_theorem.chem.py` keeps its sole sorry
`what_is_left_is_open`.

## 7. Status, residuals, and what is left

| Claim | Status |
| --- | --- |
| `U` is `Σ⁰₁`, `Sigma_sec` is `Π⁰₁`, `Q1` is `Σ⁰₂`, `phi`-validity is `Π⁰₁` (Theorem A) | proved-conditional (H16, `c3-p2-s2-l1` Step A, J1 to J5) |
| The H16 hypotheses do not determine `Q1` (Theorem B) | proved (hand, with Lemma B0; program checks the arithmetic) |
| `Q1` is `Σ⁰₂`-complete over the class; no finite certificate of either answer; no `Δ⁰₂` decider (Theorem C) | proved-conditional (J5, Theorem B, textbook hierarchy) |
| Each earlier route lands in `Σ⁰₁ ∪ Π⁰₁`; the Kepler stratum is decidable (Theorem D) | proved-conditional (the earlier leaves, by reading) |
| L5' window `codim in [2, n-3]` (Theorem E, residual `r38`) | proved-conditional (`r2-g9-t3` Theorems 4, 5 and Cor. 5.1; J6) |
| A Kepler-level rational parabola lies off `Sigma` | **not shown**: existence is Theorem D(b); off-`Sigma` is the nonzero rational-start tidal integral (`r2-g5` sections 3.2 and 3.3), open |
| `Q1` for the true `v*`, and `Q2` | **open** |

Residuals. `p-parabolic-r22` and `p-parabolic-r37` (the zero set `Z_Q`): now classified, not
settled — `Q1` is `Σ⁰₂`-complete over the H16 structural hypotheses, so it has no finite
certificate of either answer and no limit-computable decider, while the true `v*` is one
member and may be decidable. `p-parabolic-r93` (rational points on `Sigma`): the same
classification; the Kepler stratum is decidable and always nonempty, but the off-`Sigma`
placement of its rational point is not shown. `p-parabolic-r38` (the
L5' witness): the window `[2, n-3]` is Theorem E; whether the true rational P start satisfies
it is `Q2`, open.

What is left, most useful first:

1. **`Q1` for the true `v*`.** The classification says the only inputs are the value of the
   single computable real `v*(d)`; a decision must be a fact about that value. The affine
   family shows H16 cannot reach it; an arithmetic or transcendence input about the coupled
   flow is required. `Q2` (the dimension bound) is the corresponding gap for `r38`.
2. **The decidable stratum.** Sharpen Theorem D(b): which rational `(d, S)` sit in the `F = 0`
   exception, and which of those are on `Sigma` (needs the first rung `FR1` with a numeric
   `C_5`, NF_1, still a sorry).
3. **A sharper upper bound for the true value.** If one could show `v*(d)` is a fixed
   algebraic or `D`-finite function of `(d, S)`, `Q1` would drop from `Σ⁰₂` to a decidable
   question; no leaf reaches this.

`strict_closed` is false: `Q1` and `Q2` are open, and the file rests on the named joins
J1 to J6, several of them reads of hand proofs.
