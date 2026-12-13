# b4-p-parabolic-b3: the robustness barrier (Theorem R), second pass

Group p-parabolic (node P, node P2, core c3-p2, strategy S2). Kind: **impossibility**.
Residuals covered: `p-parabolic-r73` (a robust sound verifier accepts no start of P),
`p-parabolic-r85` (continuous dependence, empty interior, sign dichotomy), `p-parabolic-r86`
(H16(a+) strict slack, continuous dependence, enclosure convergence) and `p-parabolic-r91`
(the both-signs witness was not produced). Files: this note and
[`b4-p-parabolic-b3-robustness-barrier.chem.py`](b4-p-parabolic-b3-robustness-barrier.chem.py).

**Status: proved-conditional.** The topological core (Sections 2 and 3) is shown by hand in
full, including the density step, which the first pass held as a `sorry`. The whole statement
rests on the named joins `(J-Z)` (conditional on H16, note 16, a hand proof under review),
`(J-TURN)` and `(LEAVE-open)` (the two sides of the sign dichotomy, FAST/TURN soundness,
conditional on H16(a+), J1, J3) and `(CD)` (continuous dependence, textbook). `strict_closed`
is **false**. No rational start is shown or excluded.

This pass changes the *shape* of the result, not just its wording:

- **Section 2 sharpens Theorem R to its exact content.** Theorem R is *equivalent* to the
  statement "(RES): no open ball of rational starts lies inside P". This corrects the first
  pass's "`Sigma` has empty interior": (RES) is about the **rational** starts a verifier can
  read, and it is strictly stronger than "P has empty interior" when the rationals can fill a
  ball. The residual is the same statement.
- **Section 3 proves the whole topological core — everything except the single dynamical
  input — unconditionally**, with the density step proved (removed from the sorry list) and
  `(H-dense)` derived by hand from the named joins and the checked sign dichotomy. This
  is the first pass's Steps 2 to 4, cleaned and completed.
- **Section 4 gives the precise obstruction**: Theorem R is *not* a formal consequence of
  robustness and soundness. A finite model is exhibited in which a cell lies inside P and a
  robust sound verifier accepts a start of P. So the theorem's entire content is `(H-dense)`,
  the H16 section structure. The both-signs witness (r91) is recorded, not needed.

This leaf supersedes the *proof* of Theorem R in
[c3-p2-s2-l6-honest-D-prime](c3-p2-s2-l6-honest-D-prime.md) section 4 and the *citation* in
[b4-p-parabolic-b4](b4-p-parabolic-b4-honest-d-prime-and-dichotomy.md) section 3.1. It edits
neither. It does **not** re-do the honest dovetail D' (b4), the separation equivalence (b2),
the exact-arithmetic exclusion (b5), the L5' window (b7) or the relativization barrier (b10);
those are separate leaves, named not repeated.

## 0. Joins made by reading, and sources

Read in full for this file: `CORE-c3-p2.md`; `c3-p2-s2-l6-honest-D-prime` (leaf, section 4);
`r2-g5-p2-no-open-certificate-for-equality` (sections 0 to 8);
`r2-g5-p2-open-searches-halt-off-sigma` (whole); `r2-g5-p2-return-both-signs-witness` (whole);
`b4-p-parabolic-b4` (whole); `b4-p-parabolic-b1` (sections 0, 1);
`p2-equality-is-stable-manifold` (sections 0, 1); `LEAF_B.md` (rows P1 to P3, T1 to T3);
`CONTINUE.md`; `three_bodies/notes/16-b-radial-graph.md`. Read in part: `B-NONH-AUDIT.md`
(section 8); `r2-g5-p2-effective-dichotomy-at-fixed-S` and `c3-p2-s2-l1` (through b4, quoted).

| Source | Status |
| --- | --- |
| note 16 (H16) | **read.** A hand proof that needs review. Supplies `(J-Z)` and `(LEAVE-open)`. |
| `general_theorem.chem.py` (`a_hit_or_a_leaver_with_speed_to_spare_is_always_found`) | **read** (docstring, body), not called. It is `(J-F)`, a checked theorem whose own joins are in its docstring. |
| BFM, McGehee, Robinson, Chazy, Marchal-Saari, GMPS | **quoted, not read.** Nothing here rests on them. |
| Post, computable reals, continuous dependence of an ODE flow | textbook; **not read in repo form.** |

**Hand joins that no program checks:**

- **(J-Z)** a start of P has a last outward crossing of each large section `S` at a finite
  time, at a state on `Sigma = {Delta = 0}`; and a section state on `Sigma`, taken as a start,
  is in P. Source: `p1` and `g5-p2` J2, conditional on H16.
- **(CD)** the flow from a start exists on a finite interval with no hit and depends
  continuously on the start, so a strict finite-time inequality on the flow holds on an open
  set of starts. Textbook; `g5-p2` section 3, read.
- **(J-TURN)** a section state with `Delta < 0` turns and returns to the section at a later
  time. The lower half of the sign dichotomy (open-searches leaf), conditional on H16.
- **(LEAVE-open)** a section state with `Delta > 0` positively escapes, and the escape is
  witnessed by strict finite-time inequalities with room, so an open neighbourhood of states
  (and of starts) also positively escapes. The upper half of the dichotomy, FAST soundness
  (open-searches leaf), conditional on H16(a+), J1, J3; the room form is `(J-F)`, read.
- **Density.** Rational starts are dense. **A complete proof** (Section 3), so not a `sorry`.

No float run is used as proof. No outside source was read.

## 1. Setting and names

A start is a rational tuple: masses, positions, velocities, `G` and hit size `d`. Fix the
masses, `G` and `d`. Write `Q` for the rational points of the position-velocity space and
`Dom` for the starts in `Q` with `E < 0`. By `(J-X)`, `Dom` splits into the disjoint kinds
HIT, LEAVE, B, P and O; `X = Dom` minus (HIT and LEAVE) is the union of B, P and O.

A start `x0` is of **kind P** when one body leaves with `R -> infinity` and `R' -> 0`, and
the other two stay a bound pair that never hits (Chazy's parabolic-elliptic final motion).
Write `Z = P`. By `(J-Z)`, `Z = P`. A **positive-speed leaver** is a start of LEAVE: one body
leaves with a positive limit speed and the pair left behind is bound.

A verifier `V` has an answer in {HIT, LEAVE, B, P, O}. **Robust**: for every rational start
`x0` that `V` accepts, there is an open ball `U` around `x0` such that `V` accepts every
rational start in `U`, possibly with other witnesses. Interval, bracket and float-free
validated runs are robust (`g5-p2` section 3, read). **Sound for P**: `V` accepts `x` only if
`x` is in P.

## 2. Theorem R, and its exact content

**Theorem R.** *Assume `(J-Z)`, `(J-TURN)`, `(CD)` and `(LEAVE-open)`. Let `V` be a verifier
with answer P that is robust and sound on rational starts. Then `V` accepts no start of P.*
(Proof: Section 3.)

The statement is not about verifiers; it is about the set P. Call a start `x0` in P a
**rational-interior** point of P when some open ball `U` around `x0` has `U ∩ Q` contained in
P. Let `IntQ(P)` be the set of these; equivalently,

    (RES)   no open ball `U` has `U ∩ Q` contained in P        (IntQ(P) is empty).

**Theorem R0.** *Theorem R holds if and only if `IntQ(P)` is empty, that is, if and only if
(RES) holds — over the class of all verifiers.*

*Proof.* (=>, contrapositive) Suppose `x0` in `IntQ(P)`, with a ball `U` and `U ∩ Q ⊆ P`. The
verifier "accept `x` iff `x` in `U`" is sound (`U ∩ Q ⊆ P`), is robust (every accepted rational
lies in `U`, and a smaller ball inside `U` contains only rationals in `U`, all accepted), and
accepts `x0`, which lies in `U` and is rational. So Theorem R fails. The membership test "accept
`x` iff `x` in P" would *not* do: its accepting set `P ∩ Q` need not be open at a rational point
of `P` off `IntQ(P)`, so it is not robust in general.

(<=) Suppose `V` robust and sound accepts `x0` in P. Robustness gives a ball `U` around `x0`
with `V` accepting every rational in `U`. Soundness makes each of those rationals a point of
P, so `U ∩ Q ⊆ P`, and `x0` is in `IntQ(P)`. QED

**Why (RES) and not "empty interior".** Empty interior of P means no open ball at all lies in
P. (RES) is stronger: if a ball `U` lies in P it certainly has `U ∩ Q ⊆ P`, so `IntQ(P)`
nonempty follows from `Int(P)` nonempty; but the converse fails in general, since `U ∩ Q ⊆ P`
needs all *rationals* in `U` to be in P, not all points. For a closed P the two agree (then
`U \ P` is open). A verifier reads only rational starts, so (RES) is the correct residual, and
it is the one the outward push supplies. The first pass's phrase "`Sigma` has empty interior"
is the weaker, non-closed statement of the same idea.

## 3. The core, proved

Sections 3.1 to 3.3 prove (RES); Section 3.4 proves Theorem R from it.

### 3.1 The sign dichotomy, exact

At fixed crossing data `d0`, `Delta(d0, v) = v - v*(d0)` is a function of `v` alone, and
`v*(d0)` is a single value (H16 (e)). So a push of the section speed at fixed data moves
`Delta` by the push exactly: `Delta(d0, v0 + w) = w` when `Delta(d0, v0) = 0`. The program
shows `(v0 + w) - v0 = w` for arbitrary `v0, w` under `given(w > 0)`, hence `Delta > 0` for the
pushed state (`an_outward_push_of_the_speed_raises_delta_by_the_push`), and checks in exact
fractions that a small push stays inside the section (`a_small_push_stays_inside_the_section`,
`S = 4`, `v0 = 1`, `w = 1/4`, `vmax = 3/2`).

### 3.2 (H-dense) gives (RES)

**Hypothesis (H-dense).** *Every point of P is a limit of positive-speed leavers: for every
`x0` in P and every open ball `U` around `x0`, there is a positive-speed leaver state `x1` in
`U`. The leaver need not be rational: the three joins give a leaver state, and the rational
leaver that `(RES)` needs is supplied below by the openness of the leaver set and the density
of the rationals.*

**Lemma (H-dense) holds.** Assume `(J-Z)`, `(J-TURN)`, `(CD)`, `(LEAVE-open)` and the sign
dichotomy. Let `x0` be in P and `U` an open ball around `x0`.

- By `(J-Z)`, the orbit of `x0` has a last outward crossing of a large section `S` at a finite
  time `t0`, at a state `y0 = (d0, v0)` on `Sigma`, with `Delta(y0) = 0`.
- *Why `Delta(y0) = 0` exactly.* (This also justifies the clause of `(J-Z)`.) If
  `Delta(y0) > 0`, `(LEAVE-open)` makes `y0` a positive-speed leaver, so its orbit has `R'` to
  a positive limit; but `x0` is parabolic, so its orbit has `R' -> 0`. Contradiction. If
  `Delta(y0) < 0`, `(J-TURN)` makes the state turn and return to the section at a later time,
  so `t0` was not the last crossing. Contradiction. Hence `Delta(y0) = 0`.
- For every small `w' > 0` the state `y_{w'} = (d0, v0 + w')` is still in the section (H16 (d):
  `v0 < vmax`), and by the sign dichotomy `Delta(y_{w'}) = w' > 0`. The push moves `v` only,
  at fixed `d0`, so it needs no interior point of the H16 family.
- By `(LEAVE-open)`, `y_{w'}` positively escapes with room, so a whole section neighbourhood of
  `y_{w'}` does too.
- By `(CD)`, the flow `Phi_{t0}` is a homeomorphism from a neighbourhood of `x0` onto a
  neighbourhood of `y0`, with inverse `Phi_{-t0}`; so `x_{w'} = Phi_{-t0}(y_{w'})` is defined,
  is a positive-speed leaver state, and tends to `x0` as `w' -> 0`. Hence for `w'` small it
  lies in `U`. This is `(H-dense)`: `x_{w'}` is a leaver state, not always a rational start,
  which is all the statement needs. QED

**Lemma (RES) follows.** Assume (H-dense), `(LEAVE-open)` and density. Let `x0` be in P and `U`
an open ball around `x0`.

- By (H-dense) at `U`, there is a positive-speed leaver state `x1` in `U`. Let `L` be the set
  of positive-speed leaver states. `L` is open: a positive-speed escape is certified by strict
  finite-time inequalities with room, and `(CD)` holds those inequalities on a ball. This is
  `(LEAVE-open)` read for states (the room form is `(J-F)`, the robustness of the F-verifier).
- So `U ∩ L` is open and nonempty (`x1` in it). By density it holds a rational start `x2`.
  Then `x2` is a positive-speed leaver, so `x2` is not in P. Hence `U ∩ Q` is not contained in
  P, so `x0` is not a rational-interior point of P. This is (RES). QED

### 3.3 Density, proved

`U ∩ L` is a nonempty open ball `B(x1, r)`, `r > 0`, in `R^m` (`m = 6n`, `n` the number of
bodies). Choose a rational `q_i` in each coordinate with `|q_i - (x1)_i| < r/(2 sqrt(m))` — a
rational in an open interval of positive length exists. Then
`|q - x1|^2 = sum_i |q_i - (x1)_i|^2 < m · r^2/(4m) = r^2/4 < r^2`, so the rational tuple `q`
lies in `B(x1, r)`. This is a complete proof, so density is not a `sorry`.

### 3.4 Theorem R

Assume `(J-Z)`, `(J-TURN)`, `(CD)`, `(LEAVE-open)`. Let `V` be robust and sound for P.
Suppose `V` accepts `x0` in P. Robustness gives an open ball `U` around `x0` such that `V`
accepts every rational start in `U`. By Theorem R0's (<=) direction, the accepted rationals
all lie in P, so `U ∩ Q ⊆ P`, and `x0` is in `IntQ(P)`. But Sections 3.2 and 3.3 give (RES),
`IntQ(P) = {}`, a contradiction. QED

**Remarks.** The proof uses nothing about how `V` computes; robustness is the only property
taken from it, and soundness on rational starts only. It uses the *global* reading of P: a
positive-speed escape is never P, whatever happens later, so the open sublemma GL-int of
`g5-p2` section 5 is not needed. The `(RES)` derivation (Section 3.2) uses only the
`Delta > 0` side of the dichotomy; the `Delta < 0` side is used once, to justify the clause
of `(J-Z)`. The both-signs witness (r91) is not needed anywhere.

## 4. The precise obstruction: (RES) is not formal

Theorem R0 says the content is (RES), a property of the set P. This section shows it is a
genuine dynamical input, and names it.

**Finite model.** A 9-point space `POINTS = 0..8`; a *cell* is a pair `(a, b)` with
`b - a >= 3`, and its points are the integers strictly between `a` and `b`. A subset `A` is
*robust* when every point of `A` has a cell through it whose points all lie in `A`; `A` is
*sound for P* when `A ⊆ P`. A *cell lies inside P* when all of the cell's points are in P.
The model's points are clopen, so a cell is the model of an open ball and "a cell lies inside
P" is the model of `IntQ(P) != {}`.

**Theorem R1 (checked).** *Over all `2^9` subsets `P`: a nonempty robust sound-for-P set exists
iff a cell lies inside P.* (Program: `the_barrier_holds_exactly_when_no_cell_lies_inside_P`,
by enumeration: both sides agree on every `P`.) This is Theorem R0 in the model.

**The obstruction.** R1 is not vacuous, and it cuts both ways:

- `a_P_with_a_cell_inside_admits_a_robust_sound_verifier`. Take `P = {3,4,8}`; the cell `(2,5)`
  has points `{3,4}` inside P, so `IntQ(P)` is nonempty there; `A = {3,4}` is nonempty, robust
  and sound for P, and accepts the start `3` of P. So when a cell lies inside P, a robust sound
  verifier **exists** and Theorem R fails. A proof of Theorem R using only "robust and sound"
  is therefore impossible: it must use a dynamical fact about P.
- `a_one_point_P_admits_no_robust_sound_verifier`. When `P = {STAR_I}` no cell lies inside P;
  the only subsets are `{}` and `{STAR_I}`, the first empty and the second not robust. So
  Theorem R holds there, and it is robustness, not soundness, that excludes the graph point.
  Kept from the first pass (`a_robust_set_through_the_graph_point_has_an_off_graph_point`,
  `the_point_verifier_is_sound_and_not_robust`).

So the entire content of Theorem R is the dynamical statement `(H-dense)` — P is contained in
the closure of the positive-speed leavers — which gives (RES). This is supplied by H16 through
the section structure, and by nothing weaker that this leaf can find:

- **Not from the energy alone.** Scaling all velocities by `1 + eps` raises `E` but keeps
  `E < 0` for small `eps`, so it does not carry a P start off P. The ground for `(H-dense)` is
  the radial structure at the section, not the sign of `E`.
- **Not from "P is codimension one" alone.** `{E = const}` is codimension one and can have
  interior. What is used is that `Sigma` is a *graph* whose two sides are the turn and the
  escape (H16 (e)), and that the escape side is open (`(LEAVE-open)`).
- **The dependency is exactly H16.** `(H-dense)` uses `(J-Z)` (the crossing lands on `Sigma`),
  the sign dichotomy (H16 (c)/(e) at the crossing data), and `(LEAVE-open)` (H16 (a+) slack and
  enclosure convergence, r86). No step uses more.

Recorded, not needed: **r91**. The both-signs witness of
[r2-g5-p2-return-both-signs-witness](r2-g5-p2-return-both-signs-witness.md) was **not**
produced; no validated integrator exists in the repo, and the float scan there suggests
collision walls cut a one-parameter path into pieces. That witness is for the *existence* half
(a rational point of `Sigma`); Theorem R needs only the `Delta > 0` side, so r91 is an
obstruction to the other half and is recorded only.

## 5. What changed against the first pass

| First pass | This pass |
| --- | --- |
| Theorem R stated as a fact about robust verifiers | Theorem R0: Theorem R is *equivalent* to (RES), `IntQ(P) = {}` (Section 2) |
| residual called "`Sigma` has empty interior" | corrected to (RES), about the rational starts a verifier reads (Section 2) |
| Steps 2 to 4 by hand, `rational starts are dense` a `sorry` | core proved unconditionally; **density proved** (Section 3.3) |
| `(J-Z)`, `(J-R)`, `FAST soundness`, `density` as four `sorry`s | one dynamical input `(H-dense)`, derived by hand from `(J-Z)`, `(J-TURN)`, `(CD)`, `(LEAVE-open)` |
| `Delta(y0) = 0` asserted | re-derived from the two sides of the dichotomy (Section 3.2) |
| finite model only for the one-point P | finite model for R0, and a P with a cell inside where Theorem R fails |

The primitive joins are unchanged in kind: `(J-Z)`, `(J-TURN)` and `(LEAVE-open)` rest on H16,
and `(CD)` is textbook. What is added is the exact identification of the residual and the
proof that it is a genuine input.

## 6. Status and checks

| Claim | Status |
| --- | --- |
| Sign dichotomy at the crossing data (`Delta(d0, v0 + w) = w`) | checked (exact) |
| A small push stays inside the section | checked (exact) |
| Density: every cell through the graph point holds another rational | checked (toy section); proved in general (Section 3.3) |
| Both signs of `Delta` in every cell through the graph point | checked (toy section) |
| **R0:** Theorem R equivalent to `IntQ(P) = {}` | proved by hand (Section 2) |
| **R1:** finite model, robust sound-for-P set exists iff a cell lies inside P | checked (all `2^9` subsets) |
| A P with a cell inside admits a robust sound verifier | checked (program) |
| The one-point P admits none; point verifier sound, not robust | checked (program) |
| **Theorem R** (no robust sound verifier accepts a P start) | **proved-conditional** (`(J-Z)`, `(CD)`, `(LEAVE-open)`; Sections 3.2 to 3.4) |
| `(H-dense)`: P is a set of limits of positive-speed leavers | proved-conditional from the three joins |
| Both-signs witness (r91) | **not produced**; recorded, not needed |
| `Z` has a rational start (existence half) | **open**; not touched here |

What is left, most useful first:

1. **H16 (note 16).** The load-bearing input of both `(J-Z)` and `(LEAVE-open)`. A hand proof
   under review.
2. **`(LEAVE-open)`** (r86): H16(a+), J1, J3. Named, not discharged.
3. **The existence half.** A rational start in `Z`, or a proof that `Z` is empty. By R0 and
   Proposition E this needs a non-robust (exact closed) verifier, not a better search.

No node is closed. `strict_closed` is false: the file rests on H16, on `(CD)` and on the named
joins.

**Checks run.**

```
uv run chemlean three_bodies/leaves/b4-p-parabolic-b3-robustness-barrier.chem.py
-> not finished (14 theorems; resting 4 on sorry, 1 on assumptions)          exit 0
```

`uv run chemlean --sorries ...` lists exactly three primitive sorries, and no error:

- `a_start_of_P_has_a_last_outward_crossing_on_sigma` (`(J-Z)`, conditional on H16);
- `the_finite_time_flow_depends_continuously_on_the_start` (`(CD)`, textbook);
- `a_positive_delta_section_state_has_an_open_neighbourhood_of_leavers` (`(LEAVE-open)`, FAST
  soundness, conditional on H16(a+), J1, J3).

The fourth theorem resting on `sorry` is `every_start_of_P_has_a_positive_speed_leaver_nearby`
(the hand join `(H-dense)`, Section 3.2), which calls the three and adds none of its own. The
one "on assumptions" theorem is the `given` of the sign-dichotomy theorem. The other checks
are exact rational or finite-enumeration, all shown.

`uv run ruff check` and `uv run ruff format --check` pass on the owned program (three lint
findings were fixed with no change to any claim, and the file was reformatted). `pytest` is
not needed for this leaf: it changes no repository program. `general_theorem.chem.py --sorries`
was not run here either, for the same reason; its sorry list is unchanged (sole sorry
`what_is_left_is_open`).
