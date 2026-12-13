# b4-r-return-source-existence-and-rationals

Serves node R of `LEAF_B.md` (gap g6-r, residual `r-return-r9`; the "r7 sources" slot of the
r-return audit). Kind: source reading and reduction, with **two obstructions proved** and one
hypothesis removed. Files: this note and
[`b4-r-return-source-existence-and-rationals.chem.py`](b4-r-return-source-existence-and-rationals.chem.py).

**Status: reduced.** The three cited source hypotheses are re-stated exactly (section 2); the
third, H-null, is now **proved from the second** (Theorem A, section 3) so it is no longer a
separate `sorry`; and the last demand, *decide whether the parabolic-escape set `Z` meets the
countable set `Q_data` of rational starts*, is **not decided** but is now **proved undecidable by
two whole families of arguments**:

- **Theorem B (section 4):** rational membership of the separatrix value is not a function of the
  separatrix's **finite-order ladder** — two real-analytic functions with identical jets at
  infinity disagree on whether their value at a rational point is rational. So the **ladder
  sub-route** (`c3-p2` S1) provably cannot decide `Z ∩ Q_data`. The route the sibling leaves call
  *surviving* is a different one — the Diophantine condition `(W)` on the record `X(R)`
  (`b4-r-return-record-arithmetic`, `b4-r-return-ap-height-at-records`) — which Theorem B does
  **not** touch. What Theorem B shows is that any decision must use the beyond-all-orders content,
  which is exactly the open `(W)`/`Z_sec`.
- **Theorem C (section 5):** every hypothesis of the source route (H-exist, H-stable, H-null, and
  all measure/dimension/category structure) is **countably monotone**, so no argument built from
  them can conclude `Z ∩ Q_data = ∅`. This extends `r7` (which covered only the measure/structure
  subclass) by adding **existence** to the forbidden class.

The leaf is honest about the limit: `Z ∩ Q_data` is not a source question, it is node R at
rational input and the `c3-p2` core, and (section 6) this leaf's demand is *equivalent to its
parent's target*, so it cannot be strictly closed as a leaf. No timeout, no measure, and no
`strict_closed` claim is made.

This leaf does not depend on subtree H, and states no interface to H.

## Joins by reading, and sources

Joins that no program checks (all hand readings):

- **J1.** The dimension counts `(12, 8, 6, 5)` — used as `n = 5` in section 3 — are the standard
  reduction of the planar three-body problem by the centre of mass, energy, angular momentum and
  the rotation. Same count `r7` uses.
- **J2.** The identification `Z = W^s(S^3) ∩ {admissible shell}` (section 2) is a reading of
  Easton 1984 / Robinson 1984 through Robinson's 2011 slides, not a single quoted theorem.
- **J3.** The Kepler scaling `E -> E/lambda`, `L -> lambda^(1/2) L` (used in section 2 for the
  per-shell gap) is standard; the program checks the exponent bookkeeping and one exact instance.
- **J4.** The **identification of the true separatrix with the graph `v = v*(d; S)`** and the
  leading order `v*(d;S)^2 = 2K/S - |b|^2/S^2 + O(S^-3)` (section 4) are taken from
  `p2-equality-is-stable-manifold` (Prop. D, read) and `b4-r-return-parabolic-rational-locus`
  (section 4.2, read). Program does not check them.
- **J6.** **`e` is transcendental** (Hermite 1873). Quoted, not read; standard. Used once, in B2.

Hand proofs, not joins by reading and not machine-checked: **A1, A2** (Theorem A: a `C^1`
immersion of dimension `<= n-1` into `R^n` is Lebesgue-null, and a countable union of null sets
is null), **B1** (`exp(-S)` is flat at `S = +∞`), **B2** (the two-model rationality split),
**C1–C3** (the countably-monotone lemmas). These are complete proofs in sections 3 to 5. The
prior version listed B1 and A1+A2 under the joins as J5 and J7; that misclassified hand proofs
as readings and is corrected here.

Sources, and how far each was read:

| Source | Read status |
| --- | --- |
| Chazy 1922, 1929; McGehee 1973, 1974; Marchal-Saari 1976; Saari 1984; Easton 1984; Robinson 1984; Robinson-Saari 1983; Robinson 2011 slides; notes 132, 178, 179, 182 | **Not read by me this pass.** These papers are not in the repository. The prior attempt's readings (section 1) were software output I did not repeat; I record them as **cited, not read**. Nothing in this leaf's proofs rests on them. |
| Hermite 1873 (transcendence of `e`) | **Quoted, not read** (J6). Standard. |
| `r7-soft-exclusion-impossible.md` | **Read.** Its Theorem is the measure sub-case of my Theorem C; cited as such. |
| `CORE-c3-p2.md`, `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` | **Read.** `r-return-r9` is the "r7 sources" slot; `c3-p2` Q1 is the same decision. |
| `p2-equality-is-stable-manifold.md`, `b4-r-return-parabolic-rational-locus.md`, `b4-r-return-ap-height-at-records.md`, `b4-o-oscillatory-real-parabolic-manifolds.md`, `b4-r-return-r3-textbook-layer.md`, `b4-r-return-record-arithmetic.md` | **Read (headers and cited sections).** Used only to locate the open core and the dead/ live arithmetic routes. |
| note 143 | **Read (header), by the prior attempt.** It builds kind O, not a parabolic escape; the task's citation of it for existence of `Z` is a mismatch and is dropped. |

Nothing in sections 3 to 6 rests on a source that was only quoted.

## 0. The lemma, and what is corrected

The lemma asks four things: **(H-exist)** `Z(e,l)` nonempty for each admissible shell;
**(H-stable)** `Z(e,l)` is a countable union of codimension `>= 1` immersed pieces, giving nullness
on every shell, not only almost every; **(H-null)** `Z_all` is null; and **(decide)** whether `Z`
meets the countable set `Q_data` of rational starts.

Corrections to the statement as given (each also found by `r7`; kept here so the leaf is
self-contained):

1. **The countable form is the honest one.** The parabolic-elliptic set is a union of stable sets
   over the *continuum* of equilibria at infinity (`r7` section 3), so it is not a finite union of
   pieces; only a countable sub-covering yields nullness. This leaf keeps the countable form
   because Theorems A and C need exactly that form, and they are what the leaf is about.
2. **"Each admissible shell" is not what the sources state.** Existence is supplied at fixed
   `(e,l)`, not on a prescribed shell; the Kepler scaling of J3 moves only along `E L^2 = const`.
   This stays a gap (section 2) and is not the load-bearing one.
3. **Existence is not from note 143.** Note 143 gives kind O, not a parabolic escape.

## 1. What the prior pass reported, and how I treat it

The prior pass reported reading Chazy 1922 (in part), Chazy 1929 (intro), McGehee 1973 (abstract),
Saari 1984 (in part), Robinson 2011 slides, and note 143. I did **not** repeat those readings: the
papers are not in this repository and I had no network access this pass. I therefore treat every
external statement as **cited, not read**. This costs nothing here, because the new results of
sections 3 to 5 rest on no external source: Theorem A rests on the constant-rank theorem and
Fubini; Theorem B on the flatness of `exp` and the transcendence of `e`; Theorem C on order
theory. The D-item is not made to depend on any citation.

## 2. The three hypotheses, stated exactly, and why two stay open

Fix a mass triple and an admissible shell `Sh(e,l)` (reduced planar `{E = e < 0, L = l}`). Let
`Z(e,l)` be the starts on `Sh(e,l)` with NOHIT, one body leaving with speed `-> 0`, and the other
two a bound pair.

- **H-exist** (cited: Chazy 1922 / McGehee 1973; not read). For each fixed mass triple and each
  admissible `l`, `Z(e,l) != empty`. **Not established here.** A per-shell existence proof needs an
  example in each level or a continuity argument that the stable manifold meets each level;
  neither is in anything read. This stays a named `sorry`.
- **H-stable** (cited: Easton 1984, Robinson 1984, McGehee 1973; not read). `Z(e,l)` is a countable
  union of immersed `C^1` pieces of codimension `>= 1` in `Sh(e,l)`. **Not established here.**
  The planar `L != 0` case is the Easton/Robinson `W^s(S^3)` result; the collinear `L = 0` case is
  McGehee's; the **spatial** parabolic-elliptic case (a bounded binary, up to three directions) is
  covered by no source I can name with confidence (Robinson-Saari 1983 handles only the completely
  parabolic case). This stays a named `sorry`.
- **H-null.** *Removed as a hypothesis:* it is **proved from H-stable** in section 3.

## 3. Theorem A: H-stable implies H-null (proved)

Let `n = dim Sh(e,l)`. Planar: `n = 5` (J1). Fix `Z = Z(e,l)` and suppose H-stable: `Z = union_i
Z_i`, `i` in a countable index set, each `Z_i` the image of a `C^1` immersion `phi_i : U_i -> Sh`
with `dim U_i <= n - 1`.

**A1 (a codimension-`>= 1` immersed piece is null).** The image of a `C^1` immersion
`phi : U -> R^n` with `dim U = k <= n - 1` has `n`-dimensional Lebesgue measure zero.
*Proof.* `U` is second-countable, so `U` is a countable union of open sets `U_m` on each of which
`phi` is an embedding onto an embedded `k`-submanifold (the constant-rank theorem: an immersion is
locally an embedding). Fix `m` and a point `p in U_m`. By the constant-rank / implicit-function
theorem, near `phi(p)` the image `phi(U_m)` agrees with the graph of a `C^1` map
`psi : D -> R^{n-k}` over an open set `D` of a `k`-plane, `k <= n - 1`. A graph of a function of
`m := k <= n - 1` variables is `n`-null: by Fubini it suffices that each vertical fibre has
`(n - k)`-dimensional measure zero, and a fibre is a point (`psi` is single-valued), which is
null when `n - k >= 1`. A countable union of null graph-pieces is null (A2). Hence
`phi(U)` has measure zero. ∎

**A2 (a countable union of null sets is null).** If `N_1, N_2, ...` are null in `R^n`, so is
`union_j N_j`. *Proof.* Fix `eps > 0`. Nullness of `N_j` gives a cover of `N_j` by boxes of total
measure `< eps / 2^j`. The union over `j` covers `union_j N_j` and has total measure
`< sum_j eps / 2^j = eps`. Since `eps` was arbitrary, the union is null. ∎

**Theorem A.** `H-stable` implies `Z(e,l)` is Lebesgue-null in `Sh(e,l)`, for **every** `(e,l)`
(the collapsed chart of `Sh` is a chart of `R^n`). Hence the per-shell form of H-null, which the
lemma asks for, follows from H-stable alone. ∎

*Consequence.* The two `sorry`s `h_null` and `countable_union_of_null_is_null` of the prior
program are **removed**: they are now the hand-proved A1 + A2 applied to the single hypothesis
H-stable. This agrees with `r7` section 1 item 1, which already notes that the per-shell nullness
comes *from H-stable*, not from Fubini on Marchal-Saari.

## 4. Theorem B: no finite-order ladder decides rational membership

Two arithmetic routes to `Z ∩ Q_data` are on the table. The grid route `(CH)` is dead
(`C_H > 2H + 5`, `r2-g6-r-ch-exponent-chain`; `CONTINUE.md`). The **ladder sub-route** (`c3-p2`
S1) reads the separatrix from its **finite-order ladder** `d_k` in
`v*(d;S)^2 = 2K/S - |b|^2/S^2 + sum_{k>=4} d_k S^{-k/2}` (J4). Theorem B shows *that* route is
provably incapable, before any question of computing the `d_k`. The route the sibling leaves
(`b4-r-return-record-arithmetic` section 7, `b4-r-return-ap-height-at-records` section 5) call
*surviving* is the Diophantine condition `(W)` on the record `X(R)`; that is **not** a ladder
statement and is **not** touched by Theorem B (section 9).

Let `K > 0`. Consider two real-analytic functions on `(S_0, +∞)`:

    f(S) = 2K / S,             g(S) = 2K / S + exp(-S).

**B1 (`exp(-S)` is flat at `+∞`).** For every `N`, `lim_{S->+∞} S^N exp(-S) = 0`; hence every
coefficient of the asymptotic expansion of `exp(-S)` in powers of `1/S` at infinity is `0`.
*Proof.* `d^k/dS^k exp(-S) = (-1)^k exp(-S)`, and `S^N exp(-S) -> 0` as `S -> +∞` for every `N`
(L'Hopital, `N` times). So `exp(-S)` is `o(S^{-N})` for every `N`, i.e. flat; a function that is
`o(S^{-N})` for all `N` has all its `1/S`-coefficients zero. ∎

**B2 (the two functions have identical jets and opposite answers).** `f` and `g` have the **same**
`1/S`-expansion coefficient at every finite order (B1: the `exp(-S)` term contributes `0` to every
order). Yet at the rational point `S = 4`, `K = 2`:

- `f(4) = 2·2/4 = 1 = 1^2` is a rational square, so `v_A = 1` is a **rational** point of the
  model-A separatrix `v^2 = f(S)`;
- `g(4) = 1 + e^{-4}`. `e` is transcendental (Hermite, J6), so `e^{-4} = 1/e^4` is transcendental,
  so `1 + e^{-4}` is transcendental and in particular irrational. If `v_B = sqrt(g(4))` were
  rational, then `v_B^2 = 1 + e^{-4}` would be rational — a contradiction. So `v_B` is
  **irrational**: model B has **no** rational point at `S = 4`.

**Theorem B.** Two real-analytic separatrix functions with **identical finite-order ladder data**
have **opposite** rational-membership answers at a rational point. Therefore "is the separatrix
value rational at `(d,S)`" is **not a function of the finite-order ladder**: adding a flat term
`c exp(-S)` to any separatrix leaves every `d_k` fixed while changing the value at a rational `S`.
Any decision of `Z ∩ Q_data` whose every step is a statement about the ladder `{d_k}` is therefore
impossible. This closes the **ladder sub-route only**; a decision must use the **beyond-all-orders /
transcendental content** of the separatrix, which no finite-order expansion exposes — exactly the
open statement `(W)`/`Z_sec`, which is not advanced here. ∎

This is a complete proof of the insufficiency; it sharpens `c3-p2` s3-l3's "no finite ladder order
can show non-algebraicity" into a two-model witness of the *rationality* question itself. It uses
no unread source. The same flat-perturbation argument applies to the true separatrix: `v*^2 + c
exp(-S)` has the true ladder and a different value at a rational `S`, so no ladder-only method
decides the true function either.

## 5. Theorem C: the whole source route is countably monotone, hence insufficient

Fix a set `Omega` (a shell). Call a property `P` of subsets of `Omega` **countably monotone** if
`P(Z)` implies `P(Z ∪ C)` for every countable `C ⊆ Omega`.

**C1.** `H-exist` (`Z != empty`) is countably monotone. *Proof.* `Z != empty => Z ∪ C != empty`. ∎
**C2.** `H-stable` (`Z` is a countable union of codimension-`>= 1` immersed pieces) is countably
monotone. *Proof.* A countable set `C` is a countable union of its points; a point is a
`0`-dimensional immersed piece, of codimension `n - 0 = n >= 1` since `n >= 1`. So `Z ∪ C` is
again such a union. ∎
**C3.** `H-null` (`Z` is null) is countably monotone. *Proof.* `C` is countable hence null (cover
point `c_j` by a box of measure `< eps/2^j`); `Z ∪ C` is a union of two null sets, null. ∎
Also countably monotone: "Hausdorff dimension `<= d`", "of the first Baire category", "contained in
a set of measure `<= mu`" — each only grows (or is unchanged) on adjoining countably many points.

**Theorem C.** Let `Q_data` be the countable, non-empty set of rational starts and `Z` the
parabolic-elliptic set. Let an argument conclude `Z ∩ Q_data = ∅` using about `Z` only hypotheses
that are countably monotone (in particular H-exist, H-stable, H-null, alone or together with any
other countably monotone measure/dimension/category property). The same argument applies to
`Z' = Z ∪ Q_data`, since each hypothesis holds for `Z'` by monotonicity. But `Z' ∩ Q_data =
Q_data != empty`, so the conclusion is **false** for `Z'`. Hence no such argument decides the leaf.
∎

**Relation to `r7`.** `r7` proved this for the class `{null, countable union of codim->=1, ...}` and
recorded that "the impossibility claim does not need" existence. Theorem C **enlarges the forbidden
class to include H-exist and every other countably monotone property**, so it also rules out using
existence (or non-vacuity) of `Z` toward the decision. The proof is the same two-line construction
applied to the larger class.

*What Theorem C licenses.* The only proofs of `Z ∩ Q_data = ∅` that survive must use a property of
`Z` that can **fail** when points are added, i.e. a property that *distinguishes* `Z` from
`Z ∪ Q_data`. Every such property in the repository is **arithmetic** (height, algebraicity) — the
`r3`-`r4` grid route (dead) and the `(AP)`/height route (open,
`b4-r-return-ap-height-at-records`, `b4-r-return-record-arithmetic`). So the source route is
provably closed and the decision is *forced into* exact arithmetic, which section 4 then also
walls off at finite order.

## 6. The exact missing input, and why this leaf cannot be strictly closed

By Theorems B and C the decision `Z ∩ Q_data` needs an **exact arithmetic statement that is not
countably monotone**. Via the section-graph `Sigma = {Delta = 0} = {v = v*(d;S)}` (J4, `c3-p2`
section 1) the decision is exactly `c3-p2`'s **Q1**:

> **(Z_sec)** For rational section data `d` and rational `S`, is `v*(d;S)` ever rational?

This is a **transcendence / irrationality** statement about one real-analytic function at rational
arguments — not an existence fact about any source paper. Named `sorry`
`z_meets_rational_starts`.

**Circularity.** `p2` Prop. E (read) and `b4-o-oscillatory-real-parabolic-manifolds` section 7
(read) record that node R's target for a rational start is exactly "the start is not in `Z`", and
`c3-p2` Q1 is "is `Z ∩ Q_data` empty". So **this leaf's decision demand equals its parent's
target**: the leaf is a restatement of node R (and of `c3-p2` Q1), not a strictly smaller lemma.
A leaf equal to its parent can only be closed by proving the parent. That is the honest reason
`strict_closed = false`: it is not that a step was skipped, it is that the demand is the open core
itself.

## 7. No timeout, no measure, no silence

This leaf uses **no** timeout, **no** failed search, and **no** measure argument as proof. Theorem A
proves `Z` is null but section 5 proves nullness cannot exclude rational starts, so the nullness is
used only to say what it cannot do. Node R (a last outward leg with no return) and M0
(no more distant excursions) are **not** closed here; the alternatives "return or global bound"
and "exact rational witness" are both untouched, and the incomplete alternative "no rational start
departs at zero speed" is exactly `Z_sec` and stays open.

## 8. What the program checks, and its sorries

`uv run chemlean b4-r-return-source-existence-and-rationals.chem.py` reports
`not finished (4 assertions, 9 theorems; resting 3 on sorry)` and prints five lines. It checks,
in exact arithmetic (no float is used as proof):

- the dimension counts `(12, 8, 6, 5)` and the stable-manifold codimension `5 - 4 = 1`;
- the Kepler scaling exponents `(-1) + 2·(1/2) = 0` and one exact instance of `E L^2` invariance;
- the number of choices of the escaping body, `3` (printed as bookkeeping; no structural claim
  about `Z` is made here — the prior "finite union of pieces" theorem was false, because `Z` is
  only a countable union over the continuum of equilibria at infinity, and is removed);
- **Theorem B core:** the exact rational point of model A (`K = 2, S = 4`: `2K/S = 1`) and that
  model B's value `1 + exp(-4) > 1` (strictly above the model-A value), so the two models — with
  identical finite-order ladders by B1 — disagree at a rational point;
- **Theorem C core:** the codimension bookkeeping that makes H-stable and H-null countably
  monotone (an added point is a `0`-dimensional piece of codimension `n = 5 >= 1`).

`--sorries` lists exactly **three** named sorries: `h_exist`, `h_stable`, `z_meets_rational_starts`.
The prior program's `h_null` and `countable_union_of_null_is_null` are gone: they are hand-proved
as A1 and A2 in section 3. The prior near-vacuous theorems `z_is_a_finite_union_per_shell`
(which asserted the false finiteness corrected in section 0) and `models_share_the_finite_order_ladder`
(a hardcoded list compared with itself) are removed; the ladder and flatness content is B1, a
hand proof. The program does **not** claim to check A1/A2 (real analysis) or the
flatness/transcendence facts of B; those are complete hand proofs above (A1, A2, B1, B2).
`uv run ruff check` and `uv run ruff format --check` pass on the program.

## 9. Residuals and interfaces

- **H-exist per shell.** Not established (no source read). Secondary: Theorem C shows existence is
  countably monotone, so it cannot decide the leaf.
- **H-stable.** Not established (no source read); planar cited to Easton/Robinson, collinear to
  McGehee, spatial **not covered**. Still load-bearing for the *structure* the parent might use,
  but not for the decision (Theorems A, C).
- **H-null.** Now a **theorem** from H-stable (section 3).
- **`Z ∩ Q_data` / `Z_sec`.** Open. Proved undecidable by the finite-order ladder (Theorem B) and
  by every countably-monotone hypothesis (Theorem C). Equals node R at rational input and `c3-p2`
  Q1; the leaf is a restatement of the parent.
- **Interface to node R.** This leaf supplies: (i) H-null for free from H-stable (Theorem A);
  (ii) a proof that the source route cannot decide the last leg (Theorem C); (iii) a proof that the
  finite-order ladder route cannot (Theorem B). It supplies **no** exclusion of a last outward leg
  with no return and **no** global radius bound; those need the exact arithmetic statement `Z_sec`,
  which is open.
