# c2-m1-a4: no open certificate of M1 meets the GMPS horseshoe

Core problem c2-m1 (structural argument for M1), strategy A, lemma a4.
Program: `c2-m1-a4-no-open-certificate-near-the-horseshoe.chem.py`
(runs clean; `--sorries` lists four).

**Status: proved-conditional, with a corrected statement.** The topology and the
arithmetic are shown. Four steps are not: the GMPS conjugacy as a homeomorphism
onto a subspace, the symbol-to-excursion link, the all-time pair and gap control
on X, and K6 Theorem S. The original text is changed in four places (section 6).

## Sources and joins made by reading

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara). Abstract, section 1 (Theorems 1.1 to 1.4), Theorem 6.1, Remark 6.2, Theorem 6.3, Propositions 6.4 and 6.5 (statements), and the paragraph after Prop. 6.5 on symbols | **read** (text extracted from the PDF in this task) |
| GMPS section 2.5, sections 9 and 12 (isolating block, strips, cone fields) | only the table of contents and the outline lines seen. **Not read.** Nothing proved here rests on them, but J-G would. |
| `r2-g4-ledger-K6-...md`, section 2 (Theorem S) and section 3 (Corollary E) | read |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md`, sections 1 to 4 | read |
| `ROUND2.md` (ranked core, refutations), `LEAF_B.md` (M1, margin) | read |
| `m1o-no-summable-shortcut.md`, section 1 | read |
| Notes 183, 184 (polar band) | only a grep for "polar", "inclination". Not read. |

Joins by reading, that no program checks:

* **J-top.** `h : X -> N^Z x T` is a homeomorphism for the subspace topology of
  the section (GMPS Thm 1.4 says "homeomorphic" and "topologically conjugated",
  read as the subspace topology, Thm 6.1 gives `h : X -> Sigma`, `Sigma = N^Z` with basis
  `J_j = {s : s_k = s*_k, |k| < j}`). Sorry `gmps_conjugacy_is_a_homeomorphism_onto_the_subspace`.
* **J-sym.** The symbol steers the size of the excursion. GMPS states only this,
  in the paragraph after Prop. 6.5 (end of the proof of Thm 1.4): "the larger the symbol the closer the strip is to the invariant
  manifolds of infinity". "By construction" a bounded sequence gives a bounded
  orbit. A sequence unbounded in both directions gives `OS^- cap OS^+`. They also
  say bounded on one side and unbounded on the other gives `B^- cap OS^+` and `OS^- cap B^+`.
  There is no formula `R(omega)`. Sorry `symbol_controls_the_excursion`.
  Two more joins sit inside J-sym. (i) The alphabet `N` of the paper is the index set of the
  strips `V_n`, `n` large (proof of Prop. 6.4, eq. 243). Reading it as `{1,2,...}` with label 1 allowed, and
  larger label meaning larger excursion, is a relabelling by reading. Only a smallest allowed label
  and an infinite alphabet are used. (ii) The section is near `E_inf` (paper, outline), so `R` at `Pi`
  is large but fixed. This is what gives `liminf R < c` in (c): `c` is that fixed value. It is not small.
* **J-G.** For every orbit of X and all time: the pair {0,1} is the nearest pair,
  and all gaps stay at least `d`. Same status as in c5-s2tail-A1: **not extracted**.
  Sorry `gmps_uniform_gap_and_pair_control`.
* **J-S.** K6 Theorem S (turn sandwich). It holds three textbook sorries
  and J-val in its own file. Sorry `theorem_S_of_K6`.
* **J-end.** The "turns" of the repo are apocentres `R' = 0, R'' <= 0` of the outer
  Jacobi distance (K6, J-def). That the maximum of `R` over a window is such a turn is
  shown in section 3 by hand.

## 1. The question, and what it is not

M1 asks for one common margin `u_n >= m > 0` at all turns of orbits with the same inner
pair on consecutive trips. K6 (Corollary E) turns that into a bound on the turn radii
`R_n` (for far apocentres). So M1 for one orbit means `sup R_n < infinity`.

The lemma a4 is not about error sums. It is about **which sets of starts could be
certified**. A *certified set* is a set `C` of starts such that every orbit from
a point of `C` has `inf_n u_n > 0`. Any Lyapunov function `V`, invariant `J`, interval
test or twist argument gives such a `C`: the set `{V >= m}`, the set `J`, or the
union of accepted boxes. A certified set that is *open* is what an interval test
or a continuous `V` with `{V > m}` produces. The lemma shows that no open certified
set comes near X.

## 2. Setting (GMPS, read)

Planar 3 body problem, masses with `m0 != m1`, centre of mass fixed. The energy
is negative and fixed. The total angular momentum `Theta` is large. Bodies 0 and
1 are nearly circular. Body 2 is far and near-parabolic. Thm 1.4: there is a section
`Pi` (transverse to the flow) with return map `P`, an `M` in N, and an invariant
set `X` of `P^M` homeomorphic to `N^Z x T`, with `P^M|X` conjugate to
`(omega, theta) -> (sigma omega, theta + f(omega))`, `f` continuous. `X` is hyperbolic after
reduction. `T` is the extra rotation angle, which is cyclic.

Facts used about `X`:

* X lies in one energy level and one level of angular momentum. So X is nowhere dense in
  the section (the section is 7-dimensional in the 8-dimensional phase space of
  the planar problem with centre of mass fixed; X has dimension 1 as a set of the form Cantor times circle). This is a count by hand, not a read statement.
* Every point of X has all time forward and backward fates `B` (bounded) or `OS` (J-sym).
* The symbol sequence of an orbit is the `N^Z` coordinate of `h`.

## 3. Lemma A4 (corrected form)

**Lemma A4.** Assume J-top, J-sym, J-G, J-S. Let the masses be not all equal. Choose
as inner pair two bodies of unequal mass and call the third far. Let `W` be a
relatively open subset of the section with `W cap X` nonempty. Then `W cap X` contains

1. a point `x_b` whose symbol sequence is bounded as `k -> +infinity`. Its forward orbit has
   a bounded diameter, the same inner pair at all turns, and `inf u_n >= 0.484 B/S > 0`
   for a bound `S` of the turn radii. M1 holds for it as a one-orbit statement.
2. a point `x_u` whose symbol sequence is unbounded as `k -> +infinity`. Its forward orbit has
   `limsup` diameter infinite and `liminf` finite, the same inner pair, and
   `liminf_n u_n = 0` along far apocentres. M1 fails for it.

*Proof.*

**(a) Topology.** `W cap X` is nonempty and open in `X` (J-top). Its image under `h` is
open and nonempty in `N^Z x T`. So it contains a basic set `J_j x I`, with `J_j` the
cylinder of a word `w` on `|k| < j` and `I` an open arc. Take `theta in I` and two sequences:

* `s^b_k = w_k` for `|k| < j`, `s^b_k = 1` for `|k| >= j`.
* `s^u_k = w_k` for `|k| < j`, `s^u_k = 1` for `k <= -j`, `s^u_k = k` for `k >= j`.

Both lie in `J_j`. `s^b` is bounded by `max(1, max w)`. `s^u` is unbounded as `k -> +infinity`
because for every `B >= 0` the index `k = j + B + 1` carries the symbol `k > B`. (Program:
`a_window_has_a_bounded_extension`, `a_window_has_an_unbounded_extension_past_every_bound`,
`the_two_extensions_agree_on_the_window`.) Let `x_b = h^-1(s^b, theta)` and `x_u = h^-1(s^u, theta)`.
No condition on the past is needed, since only forward fates are used.

**(b) Bounded point.** By J-sym a bounded forward symbol sequence gives a bounded forward
orbit, so `sup R_n = S < infinity` over the turns. By J-G the pair is fixed and the
gaps are above `d`. K6 Corollary E (from Theorem S, lower side) gives
`u_n >= (2325/4802) B/S`. Program: `a_far_apocentre_has_positive_margin_so_u_is_not_the_obstruction`.
This needs `R >= 8 r` at the apocentres used. Apocentres with `R < 8 r` are
finitely many classes of bounded size: their margin is the pointwise value of a continuous function on a compact set, which is a join not shown here. I call it **J-near** and I state it as part of J-sym: *a bounded orbit has a common margin.* It is
the reading "bounded diameter implies a margin" of `r2-g4-ledger-K3-margin-from-diameter-bound`, which I
did not re-read in this task. So item 1 rests on K3 too.

**(c) Unbounded point.** By J-sym `limsup` of the diameter is infinite and `liminf` is finite
(the orbit returns to `Pi`, and the part of `Pi` where X lives is bounded, which J-sym includes).
Since `liminf R < c` for some `c`, take any `T >= c`. There is a time `t0` with `R(t0) > T`,
and later times with `R < c`, and, since small `R` recurs at times arbitrarily late and large `R` too,
a time `t_a < t0 < t_b` with `R(t_a) < c` and `R(t_b) < c`. The maximum of `R` on `[t_a, t_b]` exceeds `T`
and is not at an end (program `a_far_apocentre_exists_past_every_bound`). So it is a turn, with
`R' = 0` and `R'' <= 0`. By J-G the inner distance is at most `b` and `R >= 8b` once `T >= 8b`.
So Theorem S applies: `u <= (345/343) B/R < (345/343) B/T`. As `T` is arbitrary,
`liminf u_n = 0`. (Program `margin_is_small_at_a_far_apocentre`.) []

**What (c) uses about the diameter.** `R` is the outer Jacobi distance and the diameter is
within a bounded factor of `R` when `r <= b`. By hand.

## 4. Consequences

Take a certified set `C` (section 1).

**Corollary 1 (open sets).** If `U` is open in the section and `U` is contained in `C`, then
`U cap X` is empty. *Proof.* If not, `U cap X` is a nonempty relatively open set of
X and Lemma A4 gives a point of it with `liminf u_n = 0`. That point is in `C`, which
contradicts `C`. [] So `U` misses the closure of `X` too, since `U` is open.
(Program `a_certified_set_misses_the_closure_of_X`, whose logic is the contrapositive, with a model of finite cells for illustration.)

**This is stronger than the usual picture.** It holds for points of `X` whose own orbit has the
margin. A periodic orbit in `X` (a constant symbol) has a common margin, but no open
set that contains it is certified, since arbitrarily near it lie points of `X` with an
unbounded symbol. So the point is not certifiable by any open test, though M1 holds there.

**Corollary 2 (Lyapunov function).** Let `V` be continuous on an open set `W` meeting `X`.
Suppose every orbit from `{V >= m}`, for some `m > 0`, has a common margin. Then
`{V > m}` misses X. In particular any `V` with `V > m` at a point of X is not a certificate.
Forward invariance is not used. It is a stronger hypothesis than needed. A certificate with
forward invariance on `W` is also not a way round: the orbit of `x_u` leaves `W`
at some time (this is not shown, and is not needed).

**Corollary 3 (an invariant J).** An `J` with nonempty interior that meets X and satisfies
"every point has a common margin" does not exist (Corollary 1 with `U = int J`). If the
conditions (a) to (d) of the task's J include "every orbit from J has the margin", this applies.
The (a) to (d) are not in the files I read. This is a join by name.

**Corollary 4 (interval tests).** Suppose a test accepts a closed box `B` only if every orbit
from `B` has a common margin. An accepted box with a point of X in its **interior** is
impossible. A box that meets X only in its boundary is not excluded by this lemma. A finite
union of accepted boxes has a point of X in the interior of the union is also impossible (Corollary 1 applied
to the interior of the union). So an interval test can accept near X only
boxes that avoid the closure of X, or touch it at the boundary.

**Corollary 5 (M1 fails as a lemma).** Take masses not all equal. Choose the inner pair as
two of unequal mass and call the third far. Under J-top, J-sym, J-G and J-S the orbits `x_u`
exist (Lemma A4 with `W` the whole section), they have NOHIT, a fixed inner pair, no final
departure, and `liminf u_n = 0`. So M1, stated as a common margin for all orbits
with a fixed inner pair and no hit, is false. This is the content of c5-s2tail-A1,
reached here for a different reason (K6 and symbols, no Case II gate, no mass window).
**No mass condition on the far body is needed**: `m_k < m_i/2` of A1 was needed
for that leaf's `d`-window and does not enter here.

## 5. What this does not say

1. **Rational points.** X has no known rational point (A1, section 5). Nothing here says
   that a rational start has no certificate. The thin set X may hold none.
2. **Points near X, not on X.** A point of `W` off `X` has no fate known from this
   argument. It follows an orbit of `X` for a finite time and then leaves. So the
   lemma gives "the open set is not entirely certified", not "every point near `X` fails".
   The set of failing starts, `F`, has `F cap X` dense in `X`. Nothing says that `F` has interior,
   or even positive measure. Arnold's question (Lebesgue measure of the oscillatory set) is open and
   untouched.
3. **Equal inner masses.** GMPS needs `m0 != m1`. With masses `(1, 1, m)`, `m != 1`, the unequal
   pair is `(1, m)` and the far body has mass 1. The orbits `x_u` exist there but with inner
   pair of unequal masses. M1 for **equal inner masses** (the case LEAF_B names) is **not
   touched**. All masses equal is not touched either (GMPS exclude it).
4. **The polar band H.** GMPS is planar, so inclination 0 or pi. The polar band is
   inclination near pi/2 (notes 183, 184; only grepped, not read). I read this as
   *outside the band*. It is a join by name. Large `Theta` also keeps the orbit away from the band on
   any definition that uses small angular momentum. This was not checked.
5. **Float evidence.** None is used.
6. **Why "no barrier".** It is not that no invariant set exists in the region. Subshifts such as
   "symbols at most `N`" are invariant. They are closed sets of X and nowhere dense in the
   section. The lemma says only that such a set has empty interior, so no open test sees it.

## 6. Changes from the statement

1. **"Assume `R(omega_k) -> infinity`."** Replaced by J-sym. The paper gives a qualitative
   link and no function `R(omega)`. Both halves are needed: bounded symbols give
   bounded orbit (for item 1), unbounded symbols give unbounded diameter (for item 2).
   The statement as given had only the second half.
2. **"No V ... can be forward-invariant."** Forward invariance is not needed.
   The corrected statement is Corollary 2. A forward-invariance version needs the orbit to stay in
   the domain of `V`, which fails for `x_u`.
3. **"Every open set meeting X contains starts of both fates."** True for points of X in `W`
   only. `W` is open in the section but `X` lies in one energy and one
   angular-momentum level. Starts off the level are not controlled.
4. **"No J with interior meeting X satisfies (a) to (d)."** The conditions (a) to (d) are not
   in the files I was given. I used only "every point of J has a common margin". If (a) to (d)
   is weaker (for example, margin only for orbits that also satisfy a hypothesis X-points
   may violate), Corollary 3 needs a check.

## 7. What is left (precise)

* **S-top.** J-top. Read GMPS section 6 and the proof that the section `Pi` and
  `Q_{2 delta}` carry the subspace topology. A footnote of the paper, `delta`-neighbourhoods.
* **S-sym.** A quantitative `R(omega)`: a function with `R(s) <= R_max(N)` for `s <= N` and
  `R(s) -> infinity`. Read GMPS sections 9 and 12.
* **S-G.** J-G: the uniform-in-time gap and pair control on X. Also open in c5-s2tail-A1.
* **S-near.** The step of (b) for apocentres with `R < 8 r`: a bounded orbit has a margin
  (K3).
* **S-S.** K6 Theorem S (three textbook sorries).

If S-top, S-sym, S-G, S-near and S-S are shown, Lemma A4, Corollaries 1, 2, 4, 5
follow from the shown parts. Corollary 3 needs the (a) to (d) text.

## 8. Is it a barrier or a block?

For the hard core item "a structural argument for M1": **this closes the structural route on
the open sets near X, and it does so by a refutation.** For starts outside the closure of
`X`, nothing is said. A structural certificate must avoid `cl(X)`. A Lyapunov function whose
level set `{V >= m}` reaches into X is impossible. So a certificate that works for **all** orbits
with a fixed pair and NOHIT does not exist, and that is Corollary 5. The remaining question
is whether one exists for the *rational* starts or for a family that excludes `cl(X)`
(for example, a family with a lower bound on the angular momentum of a different kind, or an upper
bound on `Theta` that keeps off the GMPS regime). That is what the repo needs. It is not
answered here.

## Checks

```sh
uv run chemlean three_bodies/leaves/c2-m1-a4-no-open-certificate-near-the-horseshoe.chem.py
uv run chemlean --sorries three_bodies/leaves/c2-m1-a4-no-open-certificate-near-the-horseshoe.chem.py
```
