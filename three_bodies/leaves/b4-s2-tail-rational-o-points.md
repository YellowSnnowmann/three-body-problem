# b4-s2-tail-rational-o-points: rational points of the kind-O set in Case II

Node `b4-s2-tail`, group `s2-tail` (S2 compact encounters and infinite tails); inventory residual
`s2-tail-r8`. Program:
[b4-s2-tail-rational-o-points.chem.py](b4-s2-tail-rational-o-points.chem.py).

**Status: reduced.** The lemma — *for every rational Case-II datum the kind-O set `O` contains no
rational start, `O ∩ Q^8 = ∅` on the fibre* — is **not proved and not refuted** here. This run is a
second attack, and it does **not** repeat the earlier reduction to Statement P. What is new:

* a **refutation of the earlier reduction, conditional on `J-ident` and `J-alg`**. The first version
  of this file turned the lemma into "the value of a rational-analytic function at a rational anchor"
  through `J9` (the kind-O set is a real-analytic germ). That step is withdrawn: `O` is a **Cantor
  set** (compact, perfect, totally disconnected, empty interior), and a real-analytic level set is
  locally a finite union of analytic submanifolds; an infinite perfect totally disconnected set is
  none of these. So `q ∈ O` is **not** the value of a real-analytic equation, and the lemma is
  **not** a transcendence question. The Cantor-set fact is now read at statement level from GMPS
  (Theorem 6.1); the identification `O = X` is the read join `J-ident`, and the structure theorem is
  `J-alg` (quoted textbook), so this refutation is conditional on both.
* a **corrected reduction** to the emptiness of an `r.e.` (`Sigma_1`) set of rational points — the
  shape `b4-o-oscillatory-arithmetic-t3` uses — with the set logic machine-checked. Its substantive
  input is the dichotomy `J2`, which is assumed, not proved; the program checks only the resulting
  set statement.
* two **exact structural facts** about the lemma's domain: on a rational fibre a rational start has
  rational mutual distances, so `Q^8 ∩ {E = -W}` is a rational-distance locus, not a union of
  multiquadratic strata (this **corrects** the first version), and the lemma is invariant under the
  exact rational square scaling `x -> s^2 x, v -> v/s`, so it is a statement about the shape, not the
  scale.
* the one exact positive constraint kept: `O ∩ H = ∅`.

`strict_closed` is **false**. The lemma is open. The only source that was quoted and not read is
`J-alg` (the structure theorem, a textbook); `J-cantor` is now read at statement level from GMPS, and
the identification `O = X` is a read join (`J-ident`). All three are marked below.

## 0. The lemma, made exact

Planar three bodies, `G = 1`, positive rational masses `m_a`. A **start** has `8` free real
coordinates after the centre-of-mass and momentum conventions; `Q^8` is the rational starts. Its
energy is `E`, its total angular momentum `L`. A **Case-II datum** is `tau = (m, W, L, d)` with
`W = -E > 0`, a frozen pair `{i,j}` fixed by the note-107 gate, and

> `d > G0`  and  `2 W d <= m_i m_j`.

`O` is the set of starts on the fibre of `tau` whose forward orbit has `E < 0`, no hit at `d`, no
final departure (`liminf R < infinity`), and is **kind O**: `sup_t R(t) = infinity`, equivalently
(dichotomy J2) `inf_n u_n = 0` at the turns, with `u = E_pair(i,j) - E`.

> **Lemma (b4-s2-tail-rational-o-points).** For every rational Case-II datum, `O ∩ Q^8 = ∅` on that
> fibre: no rational start with no hit and no final departure is kind O.

This is the "yes" direction of `Q_II`, the same predicate as `s2-tail-r4`, `J10` and Statement P.
The earlier leaf reduced it to Statement P; this run does not.

## 1. The earlier reduction is withdrawn (the new pivot)

The first version of this file proved (its Theorem 2.2), on `J9`, that each component of `O` through
a rational basepoint is the stable manifold of parabolic infinity, a **real-analytic germ** whose
Taylor coefficients are rational, so that `q ∈ O` "decodes to: the value at `q` of a specific
rational-analytic return graph equals a prescribed value". Two things are wrong with that.

**(a) It was never established.** `J9` was quoted from a sibling leaf and flagged "not read in
full". A reduction whose only non-elementary input is an unread ODE-theory quote is not a reduction
of the lemma; it is a reduction of a conjectured lemma.

**(b) Under the accepted description of `O`, it is false — conditional on `J-ident` and `J-alg`.**
On the fibre of one datum — the energy level with `L` fixed, i.e. one section — `O` is a Cantor set:
compact, perfect, totally disconnected, of empty interior. This is now **read at statement level**
from GMPS (arXiv:2207.14351v1, local copy in `leaves/sources/gmps/`): **Theorem 6.1** (pp. 30-31)
gives the reduced return map `F` on `Q2δ ⊂ R^4` a subset `X` and a homeomorphism `h: X -> N^Z`,
`h ∘ F|_X = σ ∘ h`, and **Remark 6.2** makes `X` hyperbolic; `N^Z` is the Cantor set. In the
rotation-restored coordinates **Theorem 1.4** (p. 4) gives the invariant set as `N^Z × T` — the
task's "Cantor set times a circle" — while the leaf's section is the rotation-reduced one. Two
qualifications stay open: the **identification** `O = X` is a separate read join (`J-ident`, taken
from the sibling `b4-s2-tail-qii-rational`, its `J9'`), and the proofs of GMPS Sections 7, 8, 11, 12
are not audited. Now:

> **Structure theorem (J-alg; Bochnak-Coste-Roy, quoted).** A real-analytic subset of `R^n` is,
> locally, a finite union of analytic submanifolds.

Hence a set that is locally the zero set of a nonconstant real-analytic function is a finite union
of positive-dimensional analytic pieces, together with a finite set of isolated points. An infinite
**perfect totally disconnected** set is not such a finite union: every positive-dimensional analytic
piece contains an arc, and `O` contains none; the remaining pieces are points, and a finite union of
points is finite, while a Cantor set is infinite in every neighbourhood.

> **Correction (conditional on `J-ident` and `J-alg`).** `O` is not, even locally, the zero set (or
> a branch of a level set) of a real-analytic function. The part of the earlier leaf's Proposition
> 4.1 that the reduction uses — a **positive-dimensional** analytic germ through `q`, `O` locally
> equal to a hypersurface — fails: the components of a Cantor set are single points, so every germ
> of `O` is `0`-dimensional. (A point is itself a real-analytic immersed submanifold of codimension
> `8 >= 1`, so the codimension count in Proposition 4.1 is not the error; what fails is its
> identification of the components with positive-dimensional stable manifolds.) Its Theorem 2.2,
> which rests on that identification, is **withdrawn**.

**Consequence for the routes.** The earlier leaf listed measure, category, dimension, semialgebraicity
and Pila-Wilkie as "blind". That list is now sharper:

* measure, category and dimension are blind because rational points are countable and null — unchanged;
* **Pila-Wilkie does not even apply.** Its hypothesis is definability in an o-minimal structure. The
  kind-O set is an invariant Cantor set of the gate return map (a horseshoe, `J-ident`); it is not
  given as a definable set, so the theorem's quantitative refinement of rational points off the
  algebraic part has no hypothesis to run on. The earlier leaf's reading ("no algebraic part to
  remove") understates this: there is no definable set at all;
* semialgebraic (class-K) certificates cover only homographic starts (under C3\*), and `O ∩ H = ∅`
  (Section 4), so a kind-O rational start, if any, would need a certificate class outside class K —
  unchanged.

So the lemma is a **membership question for a non-definable Cantor set**, not a value of an analytic
function. The correct shape of the obstruction is in Section 3.

## 2. Two exact structural facts about the domain (Part 1 of the program)

**(a) The fibre is a rational-distance locus, not a multiquadratic one.** For a rational start,
`L = sum m_a x_a × v_a` is rational automatically, and `K = sum m_a |v_a|^2/2` is rational. On the
fibre `E = -W` is rational, so `U = K + W = sum m_a m_b / |x_a - x_b|` is rational. Each
`|x_a - x_b| = sqrt(s_ab)` with `s_ab` a rational square-sum, and `U` is a `Q`-linear combination of
the radicals `sqrt(s_ab)` with **positive** coefficients; by the `Q`-independence of distinct
squarefree square roots (`a1-sqrt-independence`), `U ∈ Q` forces every `s_ab` to be a perfect square.
So **every rational start of the fibre has rational mutual distances** (this is Lemma 4.1 of the
sibling `b4-s2-tail-p-reduction`, read). This **corrects** the earlier claim that the fibre is "a
countable union of multiquadratic strata": it is not. What the program checks exactly
(`a_rational_start_can_have_irrational_mutual_distances`) is the converse: the unit-mass start at
`(0,0)`, `(1,0)`, `(3,1)` has squared mutual distances `1, 5, 10`, of which `5` and `10` are not
perfect squares, so its energy is irrational and it is **off every rational fibre**, not a point of
the lemma's domain.

**(b) The lemma is a shape statement.** The scaling `x -> s^2 x`, `v -> v/s` with `s` rational `> 0`
is the standard Kepler self-similarity (`J-scale`): it sends solutions to solutions and multiplies
`E` by `1/s^2`, `L` by `s`, the hit distance by `s^2`. The program checks each exponent exactly, and
that `2 W d <= m_i m_j` is preserved. The gate `d > G0` is preserved too: with
`G0 = A/(W - B^2 D/(2 M L^2))` (`b4-a-admission-m2-gate`, read), both `W` and `B^2 D/(2 M L^2)`
scale by `1/s^2` while `A, B, D, M` depend only on the masses, so `G0` scales by `s^2` and `d > G0`
becomes `s^2 d > s^2 G0`:

> `tau = (m, W, L0, d)` and `tau_s = (m, W/s^2, s L0, s^2 d)` are equivalent Case-II data; `O ∩ Q^8 = ∅`
> for one holds iff it holds for the other. The lemma is about the shape, not the scale.

This does not decide the lemma. It does show that the family of Case-II data in the lemma is
one-dimensional in shape, so no amount of varying the scale changes the answer — a constraint any
proof or refutation must respect.

## 3. The corrected reduction: an `r.e.` emptiness (Part 3 of the program)

On the fibre of a rational Case-II datum, among the rational starts with no hit and no final
departure, by the dichotomy `J2` exactly one of kind B (`sup_n R_n < infinity`) and kind O holds.
Given that partition, the program checks over all `2^3 × 2^3 = 64` labelings of a three-start model
(kind and rationality independent) that the following three are the same statement, and that both
truth values occur (`the_lemma_is_the_vacuous_O_coverage_in_case_two`):

* **(L)** `O ∩ Q^8 = ∅` — the lemma;
* **(Q_II')** every rational start of the fibre with no hit and no final departure is kind B;
* **(T3-O vacuous)** the O-conjunct of the T3 coverage on Case II accepts nothing.

What is checked is **only the set logic**: the substantive mathematical input is `J2`, which is
assumed and not proved here, and the program does not test it. The third form is the `r.e.` form:
"the accepted set of the O-scheme is empty". The O-scheme is `r.e.` (`Sigma_1`), so its emptiness is a
`Pi_1` statement. So the lemma is an **emptiness** statement about the rational points of an `r.e.`
set of finite objects (rational starts), i.e. a computability-shaped statement, not a transcendence
statement. This is the shape `b4-o-oscillatory-arithmetic-t3` works in, and it is the corrected
replacement for the withdrawn `J9`/germ form. It also matches the CORE file's "yes means a finite
search decides the tail": if the `r.e.` O-scheme accepts nothing, the tail is decided by
B-certification.

**No soft invariant decides it.** The program checks (`no_soft_invariant_decides_the_lemma`) two
models on `u = {c, r}` — one with `O = ∅` (the lemma holds), one with `O = {r}` (the lemma fails) —
each with `O` a proper subset of `u`. Nullness, empty interior, being a Cantor set and
non-definability are all satisfied in both, so none of them fixes the lemma's truth value; only exact
arithmetic could.

## 4. The one exact positive constraint kept (Part 4)

`O ∩ H = ∅`. A homographic state has `x_a = rho c_a` for one fixed configuration `c`, so every size
scales with the single scalar `rho` (`a_homographic_start_keeps_every_size_proportional`). For a
homothetic motion `rho` obeys `A rho'^2/2 = E + C/rho` with `A, C > 0`, so `E < 0` gives
`rho <= C/(-E)`, bounded (`a_negative_energy_keeps_the_homothety_radius_bounded`). Hence a
homographic start of negative energy is kind B, not kind O: `O ∩ H = ∅`. This is the earlier leaf's
Theorem 1.15, re-checked; it is the only *positive* fact about the lemma that survives, and it says a
kind-O rational start, if one exists, is non-homographic.

## 5. The obstruction, stated precisely

Collecting Sections 1 to 4:

> **Obstruction.** The lemma is the statement that a non-definable Cantor set `O` (an invariant Cantor
> set of the gate return map, restricted to a rational Case-II fibre; `J-ident`) meets no rational
> point. It is **not** a value of a real-analytic function (`O` is a Cantor set; Section 1, on
> `J-ident` and `J-alg`), **not** a rational-points question for a definable set (Pila-Wilkie's
> hypothesis fails; Section 1), and **not** decided by any measure, category, dimension, semialgebraic
> or scaling argument (Sections 2, 3). Given `J2` it is equivalent to the emptiness of an `r.e.`
> (`Sigma_1`) set (Section 3) and to the vacuity of the T3 O-coverage on Case II. The one exact
> constraint is `O ∩ H = ∅` (Section 4). No rational kind-O start is exhibited and none is excluded.

This is genuinely different from the earlier Statement-P reduction: the earlier file located the
lemma on the *value* of one rational-analytic function; this one locates it on the *membership* of a
rational point in a Cantor set, and shows the value reading is false (conditional on `J-ident` and
`J-alg`). A height/Liouville route, a Pila-Wilkie route, an o-minimality route and a germ route are
each blocked at a different step, and the obstruction is now a statement about an invariant Cantor
set, not about a function.

## 6. Status

* **Proved (exact, `Fraction`, machine-checked):** the fibre's rational starts have rational mutual
  distances, so the fibre is a rational-distance locus, not a multiquadratic one (Part 1a);
  the lemma is scaling-invariant with the exponents `E -> E/s^2`, `L -> s L`, `d -> s^2 d` (Part 1b);
  given `J2`, the three forms `(L)` `<=>` Q_II' `<=>` vacuous T3-O on Case II coincide, checked over
  all `64` labelings of a three-start model (Part 3); no soft invariant decides it (Part 3);
  `O ∩ H = ∅` (Part 4); the turn-pinch identity (Part 4). The `J2` dichotomy itself is assumed, not
  proved.
* **Withdrawn:** the earlier leaf's `J9`-based Theorem 2.2 (the "rational-analytic value" reduction).
  Unconditionally, it rested on an unread quote; conditionally on `J-ident` and `J-alg`, it is false.
* **Not proved, not refuted:** `O ∩ Q^8 = ∅` for any rational Case-II datum. No rational kind-O start
  is exhibited, and none is excluded. Both branches of the earlier Section 4 remain conditional on
  the lemma. **`strict_closed` is false.**

## 7. What would decide it

* **Empty (`O ∩ Q^8 = ∅`).** Then every rational Case-II start with `E < 0`, no hit, no final
  departure is kind B (Section 3), with the common turn margin `(2/21) c_min / sup R_n`, and the
  tail is decided by a finite search. This is the CORE file's "yes".
* **Non-empty (one rational `q ∈ O`).** Then `O` is not empty and the universal `Q_II` is false for
  that datum; `q` routes to node O (O1-O3) and needs a certificate class outside `class K`
  (Section 4). By Section 1 (conditional on `J-ident` and `J-alg`), no germ/value certificate exists
  for it either.

Neither branch is decided. The smallest remaining statement is exactly `(L)` itself, in the `r.e.`
form of Section 3.

## 8. Sources, with read status

| Source | Status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Theorem T, (U), (L), Theorem A, Theorem V, Corollary O-II, the joins J1-J7. |
| `CORE-c5-s2tail.md` (all) | **read in full.** The three open pieces; the Statement-P pivot. |
| `b4-s2-tail-rational-o-points.md` (first version, all) | **read in full.** The reduction this run withdraws. |
| `b4-s2-tail-b4-analytic-kind-o-arithmetic.md` (all) | **read in full.** The pinch, the dichotomy, Props 4.1-4.4, J9/J10. |
| `b4-o-oscillatory-arithmetic-t3.md` (all) | **read in full.** The `Sigma_1` form, the vacuous O-coverage, HS (Moeckel/GMPS Cantor sets). |
| `b4-s2-tail-b4-analytic-herman-wall-dichotomy.md` (all) | **read in full.** `R`, `Fl`, H_M, class-K completeness. |
| `b4-s2-tail-qii-rational.md` (all), `b4-s2-tail-p-reduction.md` (head; its section 4 Lemma 4.1 read) | **read.** The same residual by other leaves; p-reduction's Lemma 4.1 is the rational-distance fact of Part 1a. |
| `a1-sqrt-independence.md` | **read.** The `Q`-independence of distinct squarefree square roots, used in Part 1a. |
| `b4-a-admission-m2-gate.md` (the `G0` formula) | **read.** Used only for the gate scaling in Part 1b. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read.** |
| Moeckel 2007 | **quoted, not read.** Via `HS` of `b4-o-oscillatory-arithmetic-t3`; the Cantor-set content is now carried by GMPS below, so nothing rests on Moeckel here. |
| Guardia-Martin-Paradela-Seara 2022, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351v1, local copy `leaves/sources/gmps/2207.14351v1.pdf` | **read at statement level.** Title, abstract, Theorem 1.3, Theorem 1.4 (p. 4), Theorem 6.1 (pp. 30-31), Remark 6.2, Theorem 6.3, Prop. 6.4/6.5 statements, and the discussion after Thm 6.3. The proofs of Sections 7, 8, 11, 12 are **not audited**. Supports `J-cantor` (the horseshoe `X = N^Z`); `O = X` is the read join `J-ident`. |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* (structure of real-analytic sets) | **quoted, not read.** `J-alg`, textbook. Used only for Section 1(b), and the Section 1(b) refutation is conditional on it. |

A float run is used nowhere; every number the program checks is an exact `Fraction`.

## 9. Joins and named `sorry`s

Hand joins (each named `sorry` in the program, or prose in a cited leaf):

* **J1-J3.** The Jacobi equations and the energy split; the B xor O dichotomy and `kind O <=> inf u_n
  = 0`; kind O forces Case II. From the trichotomy leaf, read; reused, not re-derived. `J2` is the
  substantive input to the Section 3 equivalence; the program checks only its set-logic consequence.
* **J-cantor.** GMPS Theorem 6.1 (read at statement level, arXiv:2207.14351v1, pp. 30-31): the
  reduced return map on `Q2δ ⊂ R^4` has an invariant set `X` with a homeomorphism `h: X -> N^Z`,
  `h ∘ F|_X = σ ∘ h`; Remark 6.2 makes `X` hyperbolic. `N^Z` is compact, perfect, totally
  disconnected, of empty interior — a Cantor set. Theorem 1.4 (p. 4) gives `N^Z × T` in the
  rotation-restored coordinates; the leaf's section is the reduced one (see Section 1(b)). The
  proofs of GMPS Sections 7, 8, 11, 12 are **not audited**.
* **J-ident.** The kind-O set `O` of the lemma is the GMPS horseshoe `X`. **Read join**, from the
  sibling `b4-s2-tail-qii-rational` (its `J9'`); not proved here. With `J-alg`, it makes Section
  1(b) a refutation rather than only a withdrawal.
* **J-alg.** A real-analytic set is locally a finite union of analytic submanifolds (Bochnak-Coste-
  Roy). **Quoted, not read.** Used only in the note; the program models the consequent failure of the
  "single function value" reading (`a_cantor_set_is_not_a_positive_dimensional_analytic_piece`,
  `the_perfect_thin_model_has_no_single_value_characterisation`).
* **J-scale.** The scaling `x -> s^2 x, v -> v/s` is the Kepler self-similarity. Hand; the exponents
  and the Case-II preservation are checked exactly in the program.
* **The lemma.** `no_rational_start_is_kind_O_in_case_two`. The open statement.

`--sorries` lists exactly two names: `the_kind_O_set_is_a_perfect_totally_disconnected_cantor_set`
(`J-cantor`) and `no_rational_start_is_kind_O_in_case_two` (the lemma).

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-rational-o-points.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-rational-o-points.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-rational-o-points.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-rational-o-points.chem.py
```

`chemlean`: exit 0, `not finished (11 theorems; resting 2 on sorry, 2 on assumptions)`. `--sorries`
lists exactly the two names above and nothing else. `ruff format --check`: already formatted.
`ruff check`: all checks passed. All numbers are exact `Fraction`; no float is used. No other file was
edited; nothing committed. This supersedes only the earlier version of this same leaf (and its
`J9`/Theorem 2.2); it does not edit `b4-s2-tail-b4-analytic-kind-o-arithmetic.md` or any other leaf.
The second repair pass changed: the Part 3 model now separates kind and rationality labels (64
labelings) and states that `J2` is assumed, not checked; the `J-cantor` citation was read from the
local GMPS copy and the `O = X` identification is recorded as the join `J-ident`; the Section 1(b)
refutation is marked conditional on `J-ident` and `J-alg`; "maximal invariant set" was corrected to
"an invariant Cantor set".
