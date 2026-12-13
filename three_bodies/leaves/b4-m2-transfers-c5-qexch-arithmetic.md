# b4-m2-transfers-c5-qexch-arithmetic: Q_exch, the explicit Case I coboundary, and the exact Case I / Case II arithmetic of a start

Group `m2-transfers`, residual id **m2-transfers-r29** (Q_exch, the compact-passage exchange as a
state coboundary). Serves node M2 of [LEAF_B.md](../../LEAF_B.md). Kind: new math, exact
arithmetic. Program:
[b4-m2-transfers-c5-qexch-arithmetic.chem.py](b4-m2-transfers-c5-qexch-arithmetic.chem.py)
(19 theorems; `--sorries` lists the 7 named steps of section 7).

This file **supersedes** the earlier version of the same name. It keeps the telescoping identity,
Theorem C and the no-sign correction, and records the Case I arithmetic: in Case I the exchange
**is** a section state coboundary (the trivial `floor => coboundary` direction), with explicit
arithmetic. It does not close Q_exch.

**Status: reduced.** The lemma is cut at the Case I / Case II boundary. In **Case I** clause (a)
holds: a datum floor `u_* > 0` makes `G(x) = u(x) - u_*` a genuine **section** state coboundary
with the explicit constant `C = 1/u_*^2`. This is the *trivial* direction of the b8 equivalence
(`floor => coboundary`), built from the floor, and it is **not** an independent route to Q_II:
Theorem C also needs `C u_n^2 <= 1/2`, which **fails** here (`C u_*^2 = 1`), so Q_II in Case I is
Theorem OI (the floor itself). The residue is exactly **Case II**, where the section
coboundary **is** Q_II and is open. Clause (b) is corrected (a step-local **magnitude** bound holds;
a step-local **sign** does not; the no-sign law is the unconditional reversal). Clause (c) is
corrected: the exhaustive dichotomy is Case I (telescopes) versus Case II, not "telescopes versus a
stratum". `strict_closed = false` (7 named `sorry`s and the reading joins of section 8). No theorem
is weakened, no bound widened, no case dropped, and the refutation over the reals is **not** treated
as a closure of Q_II for rational starts.

## 0. The lemma, exactly, and what is corrected

The task's lemma has three clauses, in the frozen setting of
[r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md):

> **(a)** the compact-passage energy exchange is a state coboundary `|G| <= C u^3` for a state
> function `G`; **(b)** "(so it has no step-local sign)"; **(c)** "either the exchange telescopes
> over the passes and Q_II holds for that start, or the passes are forced to a specific rational
> stratum."

The earlier version read the lemma as about Case II only and called it **refuted**. That was too
narrow. The correct reading is a **dichotomy on the datum**, and the split is

    delta := W - m_i m_j / (2 d):     Case I  <=>  delta > 0,     Case II  <=>  delta <= 0,

an exact predicate (section 1). On the two sides:

* **(a) in Case I holds**, with explicit arithmetic (sections 2, 3): the exchange is a section
  coboundary `G(x) = u(x) - u_*`, `|G| <= C u^3`, `C = (21 R_max / (2 c))^2`. This is the trivial
  `floor => coboundary` direction of the b8 equivalence, not a route to Q_II (section 3).
* **(a) in Case II** has no data floor, and a section coboundary there **is** Q_II (sections 3, 6):
  open for rational starts, false over the reals if A1 holds.
* **(b) is corrected** (section 4): the no-sign **law** is the unconditional reversal, which does
  not use Q_exch; Q_exch's own step-local content is a **magnitude** bound.
* **(c) is corrected** (section 5): the exhaustive dichotomy is Case I / Case II. The "stratum"
  reading is not a theorem, and it is backwards: the homographic strata have `u` constant, so they
  are exactly the case where the exchange telescopes trivially (`G = 0`).

## 1. Setting and the exact Case arithmetic

The frozen case: `G = 1`, exact rational masses `m_i, m_j, m_k > 0`, `E = -W < 0`, the pair
`{i,j}` frozen by the note-107 gate, `k` the far body, `R = |Q|` its Jacobi distance,
`mu = m_i + m_j`, `c = m_k mu`, `d` the hit distance, `b` the gate width, `S = max(S1, 6b)`. A
**turn** is a local maximum of `R` above `S`. With `E_pair` the Kepler energy of `{i,j}` and the
margin `u = E_pair - E`, at every turn

    (2/21) c / R_n <= u_n <= c / (R_n - b).                                        (2)

The step is `D_n = u_{n+1} - u_n`. Write `delta = W - m_i m_j/(2d)`. The **exact predicates**
([m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md), trichotomy section 8.4):

    Case I : delta > 0  <=>  2 W d > m_i m_j  <=>  d > a_W := m_i m_j/(2 W);
    Case II: delta <= 0 <=>  2 W d <= m_i m_j <=>  d <= a_W.

Both are exact comparisons of the exact data (`W` algebraic in a multiquadratic field, the rest
rational). The program checks them exactly on two data:

* **Case I datum.** masses `(1, 1/2, 1/100)`, `W = 1`, `d = 1/2`: `2 W d = 1 > 1/2` and
  `delta = 1/2 > 0`.
* **Case II datum (A2).** masses `(1, 1/2, 1/100)`, `W = 1`, `d = 1/8`: `2 W d = 1/4 <= 1/2`,
  `delta = -1 <= 0`, and `m_i = 1 > 2 m_k = 1/50`.

`the_case_split_is_an_exact_predicate`, `the_case_two_rational_datum`. These are the only places the
start's arithmetic enters the exchange question, and they decide **which Case**, not whether Q_exch
holds.

## 2. Case I: the exchange IS a section state coboundary, with explicit arithmetic

Two ingredients: the imported floor, and the algebra that turns it into a coboundary.

**(i) The Case I floor is a DATA constant.** At a turn with `R_n >= R_I` each of the three
window-virial errors of Theorem V is at most `delta/6`, so `u_n >= delta/2`; by (2) the turn radius
is bounded by `R_n <= b + 2c/delta`. With

    R_I = max(1, 4b, 32M, S, 6 mr b V/delta, 48 mr m_k b^2/delta, 96 mr m_k b V/delta),
    R_max := max(R_I, b + 2c/delta),   M = m_i+m_j+m_k,   mr = m_i m_j/mu,   V^2 = 2(Um-W)/mr,

**every** turn of a frozen Case-I orbit has `R_n <= R_max`, a constant fixed by the datum, and so by
(2),

    u_n >= u_* := (2/21) c / R_max > 0.                                            (3)

This is [b4-o-oscillatory-real-case-split](b4-o-oscillatory-real-case-split.md) Theorem OI (its
Part 3), on the joins J1-J7 of the trichotomy leaf; re-used here, not re-derived (named `sorry`
`the_case_one_turn_floor_is_a_data_constant`). The point is that (3) is pointwise on the section:
it holds at the turn of **every** Case-I orbit, so `u_*` is a floor on the whole turn section, not
per orbit.

**(ii) A DATA floor makes the shifted margin a section coboundary.** If `u(x) >= u_* > 0` at every
turn `x` of the section, put

    G(x) := u(x) - u_*.                                                          (4)

`G` is a function of the **state** (the margin `u` is one, and `u_*` is a datum constant), and
`G ∘ Phi - G = u ∘ Phi - u = D`: the exchange is exactly a coboundary of `G`. Its size, exact:
`u >= u_*` gives `u_*^2 <= u^2`, hence `u <= u^3/u_*^2`; and `|G| = u - u_* <= u`, so

    |G(x)| <= u(x)^3 / u_*^2, i.e.  C = 1/u_*^2  works.                          (5)

`a_data_floor_gives_a_section_coboundary` (both one-sided bounds `|G| u_*^2 <= u^3`, exact
rational algebra), `the_shifted_margin_is_a_coboundary` (the step of `G` is the step of `u`).

**Therefore, in Case I, clause (a) holds at the SECTION level, with explicit arithmetic:**

> **Theorem (Case I, the trivial direction).** For every Case-I datum, the compact-passage exchange
> is a section state coboundary `G(x) = u(x) - u_*` with `|G(x)| <= C u(x)^3`,
> `C = 1/u_*^2 = (21 R_max / (2 c))^2`. `C` is an explicit function of the exact data, and
> `u_* = (2/21) c / R_max`. This is the `floor => coboundary` half of the b8 equivalence; it does
> **not** give Q_II (section 3).

On the Case I datum of section 1, `b = m_i(m_j+m_k)/(W - m_j m_k/d) = 17/33`, `c = 3/200`,
`M = 151/100`. The dominant term of `R_I` is `32 M = 1208/25`; with `S1 <= 32M` the constant is
`R_max = 1208/25`, so

    u_* = (2/21) (3/200) / (1208/25) = 1/33824,   C = 33824^2 = 1144062976.

`the_case_one_coboundary_constant_is_explicit` checks `u_* = 1/33824` and `C = 1144062976` in exact
rationals, given `R_max = 1208/25`. (If the fixed section `S1` exceeds `32M` the same formula gives a
larger `R_max` and a larger `C`; the constant is explicit in every case.)

## 3. The chain, and why it is not a route to Q_II

The tempting chain is: by Theorem C (`a_state_coboundary_gives_a_margin`, restated self-contained
from [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md)) a section
coboundary with `|G| <= C u^3` forces `w = u - G` constant and `u_n >= u_0/3`, so

> **Case I  =>  section Q_exch  =>  u_n >= u_0/3  =>  Q_II.**

**This chain does not close, and it is circular.** Two independent reasons.

1. **Theorem C's smallness hypothesis fails.** Theorem C needs not only `|G| <= C u^3` but also
   `C u_n^2 <= 1/2` at every turn. Here `C = 1/u_*^2` and the floor gives `u_n >= u_*`, so
   `C u_n^2 >= C u_*^2 = 1 > 1/2`. The hypothesis is violated at every turn, and the conclusion
   `u_n >= u_0/3` does not follow. (The program's own `a_state_coboundary_gives_a_margin` carries
   `C u_n^2 <= 1/2` as a `given`; the Case-I constant cannot satisfy it.)
2. **The construction is circular.** `G = u - u_*` is built from the Case-I floor `u_*` of
   Theorem OI, and the floor *is* the statement "kind O is empty in Case I". The direction that does
   hold is b8's `(C)`: a section coboundary with constant `C` gives the floor `u_n >= 1/sqrt(C)`,
   which for `C = 1/u_*^2` is exactly `u_n >= u_*` -- the same floor the coboundary was built from.
   Nothing new is obtained; `G = u - u_*` is the "coboundary alone is empty" object the source warns
   against, since *any* step `u_{n+1} - u_n` is a coboundary of `u - const`.

So Q_II in Case I is **Theorem OI** (the virial floor), not the coboundary. What clause (a) adds in
Case I is only the (trivial) observation that the floor can be *written* as a state coboundary with
the explicit constant `C = (21 R_max/(2c))^2`; it is the `floor => coboundary` half of the b8
equivalence, not a new route. This is exactly why the b8 leaf concludes Q_exch is *equivalent* to a
margin floor, not a lever toward it.

`the_turn_differences_telescope` records the only thing clause (c)'s "telescopes" can mean at the
level of the sequence: `D_n = u_{n+1} - u_n` is a definition, and `u_N = u_0 + sum D_n` exactly. The
content is never the identity -- it is the **size** (5) and the **section** nature (4).

## 4. Clause (b) corrected: a magnitude bound, not a sign

The parenthetical "(so it has no step-local sign)" mixes two statements. Both are settled exactly.

* **A step-local MAGNITUDE bound holds.** `|G| <= C u^3` at the two ends gives
  `|D_n| = |G_{n+1} - G_n| <= C (u_n^3 + u_{n+1}^3)`. So Q_exch **does** have step-local content;
  it is the compact passage's failure of **this** bound that makes Q_exch fail
  (`a_coboundary_step_has_a_magnitude_bound`).
* **A step-local SIGN does not hold.** A coboundary step may be one-signed: exact datum `u_0 = 1`,
  `G_0 = 0`, `u_1 = 9/8`, `G_1 = 1/8` has `D_0 = 1/8 > 0` while `|G_1| = 1/8 <= u_1^3 = 729/512`
  (`a_coboundary_step_can_be_positive`). So "(coboundary), so (no one-signed step)" is false.
* **The no-one-sided-sign LAW is the reversal**, and it does **not** use Q_exch. With `rho` the
  reversal (`rho Phi rho = Phi^-1`, `u ∘ rho = u`), `Delta(rho Phi x) = -Delta(x)` at every state
  with a next turn; a one-sided law `Delta >= 0` then forces `Delta = 0`
  (`the_reversal_no_sign_law`, from the complete hand proof in
  [b4-m2-transfers-case-two-exchange-decision](b4-m2-transfers-case-two-exchange-decision.md)
  section 6). This is a statement about the **map** `Phi`, independent of the size of any primitive.

So the honest column is: magnitude, yes (and required); sign, no; and the sign-blindness is the
reversal, holding whether or not Q_exch does.

## 5. Clause (c) corrected: the dichotomy is Case I / Case II, and the strata telescope

Clause (c) offers "telescopes, or a stratum". The true exhaustive dichotomy on the datum is

    Case I   (delta > 0):  the section coboundary exists (section 2), so section-level Q_exch
                            holds; Q_II also holds, but by Theorem OI (the floor itself), NOT
                            via the coboundary (section 3);
    Case II  (delta <= 0):  no section coboundary is available from the bounds; the exchange is
                            open, and a section coboundary there IS Q_II (section 6).

Case I and Case II are exhaustive and exclusive by the sign of `delta` (section 1); nothing is
dropped. The "specific rational stratum" disjunct is **not** the complement of Case I:

* **On the classical strata the exchange telescopes trivially.** A homographic start (Lagrange /
  Euler rigid rotation) has the pair configuration constant up to rotation, so `E_pair`, hence
  `u`, is constant: `D ≡ 0` and `G ≡ 0` is a section coboundary with every `C`
  (`a_rigid_rotation_has_zero_step`; the values `u = 5/4` (Lagrange) and `u = 9/16` (Euler) are
  read from [r2-g3-s2-margin-as-state-function](r2-g3-s2-margin-as-state-function.md) section 4,
  named `sorry` `a_homographic_start_has_a_constant_margin`). So the strata are where the exchange
  **telescopes**, not where it fails. "Does not telescope => stratum" has the implication backwards.
* **Over the reals it is false.** Failure of the exchange to telescope is, on the orbit,
  **equivalent** to `inf_n u_n = 0` (section 3), a dynamical condition, not an algebraic one. The
  A2 orbit is a kind-O orbit that is **hierarchical**, not collinear, isosceles or homographic
  ([b4-o-oscillatory-real-case-split](b4-o-oscillatory-real-case-split.md) Part 4.1, on A1). So the
  disjunction is not a theorem, and the stratum reading is false over the reals.
* **For rational starts it is statement P, open.** The rational version ("the passes are forced to a
  homographic stratum") is, under C3\*, exactly the assertion that the set of rational starts with
  an all-time floor lies in the homographic family -- statement P of
  [CORE-c5-s2tail.md](CORE-c5-s2tail.md) section 5, and the class-K barrier of
  [b4-m2-transfers-c4-classk-barrier](b4-m2-transfers-c4-classk-barrier.md). Open (named `sorry`
  `the_passes_are_forced_to_a_specific_rational_stratum`).

## 6. The Case II obstruction, precisely

In Case II, `delta <= 0`, so the Case-I inequality has no margin: `R_I` is not finite in the sense
used above (its `delta`-terms diverge), and there is **no data floor**. The only pointwise turn bound
is `u >= (2/21) c / R`, whose infimum over the section is `0` (the section contains turns with `R`
arbitrarily large, where `u ~ c/R -> 0`). So the construction (4)-(5) of section 2 gives nothing,
and no `G = u - u_*` with a datum constant `u_*` exists.

What would a Case-II section coboundary do? A section coboundary with a single constant `C` forces,
by b8's `(C)`, the floor `u_n >= 1/sqrt(C)` on every orbit through the section, i.e. **Q_II**. The
implication that holds is one way:

    (section-level Q_exch in Case II)  =>  Q_II on the section.

* **`=>` (the coboundary gives Q_II).** b8's `(C)`: a section coboundary with constant `C` gives the
  uniform floor `u_n >= 1/sqrt(C)`, hence Q_II. This is the valid direction. (Theorem C is *not* the
  right tool here: its extra hypothesis `C u_n^2 <= 1/2` is not available for a section constant.)
* **The converse `<=` is not established, and is false as stated.** Q_II says each Case-II orbit is
  kind B, with its *own* floor `u_*(orbit)`; those floors are not bounded below on the section
  (kind-B orbits with arbitrarily large `sup R` have arbitrarily small floors), so there is no single
  constant `C` for the whole section. Section-level Q_exch is strictly stronger than Q_II.
* **Over the reals it is false if A1 holds.** Q_II is false over the reals for the A2 datum (a real
  kind-O orbit), so no section coboundary exists over the reals
  ([c5-s2tail-A2-q2-is-false-over-the-reals](c5-s2tail-A2-q2-is-false-over-the-reals.md), on A1).
* **For rational starts it is open.** The rational Case-II question is Q_II-rat / node O.

The remaining obligation is therefore one statement, in Case II only:

> **Q_II-rat (r3 / r29, open).** For an exact rational Case II start, prove the section coboundary
> `G` with `|G| <= C u^3`, or exhibit an exact rational kind-O orbit. Neither branch is produced.

This is the precise obstruction: not "an exchange of unknown size", but "the Case-II section
coboundary, which is Q_II". The Case-I half is recorded with explicit arithmetic, but only as the
trivial `floor => coboundary` direction; the obstruction sits entirely at `delta <= 0`.

## 7. What is proved, what is open, and the named `sorry`s

**Proved exactly here (no `sorry`, exact algebra):**

| Step | Theorem |
| --- | --- |
| Telescoping identity `u_3 = u_0 + sum D_n` | `the_turn_differences_telescope` |
| Theorem C: `|G|<=C u^3`, `D = G∘Phi-G`, `C u^2<=1/2` `=>` `u_n >= u_0/3` | `a_state_coboundary_gives_a_margin` |
| **A DATA floor gives a section coboundary `|u-u_*| <= u^3/u_*^2`** | `a_data_floor_gives_a_section_coboundary` |
| The shifted margin's step is the exchange `G∘Phi - G = u∘Phi - u` | `the_shifted_margin_is_a_coboundary` |
| Exact Case predicates on the two data (Case I / Case II) | `the_case_split_is_an_exact_predicate`, `the_case_two_rational_datum` |
| Explicit constant `u_* = 1/33824`, `C = 1144062976` on the Case I datum | `the_case_one_coboundary_constant_is_explicit` |
| Coboundary step obeys `|D| <= C(u_n^3+u_{n+1}^3)` (magnitude) | `a_coboundary_step_has_a_magnitude_bound` |
| A coboundary step can be positive (no sign) | `a_coboundary_step_can_be_positive` |
| Reversal: a one-sided sign law forces `D = 0` | `the_reversal_no_sign_law` |
| A rigid rotation has `D = 0`, `G = 0` (strata telescope) | `a_rigid_rotation_has_zero_step` |

The data-floor row and the Theorem C row are both exact, but they do **not** compose here: Theorem C
carries the extra hypothesis `C u^2 <= 1/2`, and the Case-I constant `C = 1/u_*^2` gives
`C u_*^2 = 1 > 1/2`. So the coboundary does not yield `u_n >= u_0/3`; it yields only the floor
`u_n >= u_*` (b8's `(C)`), which is where it started. No program theorem asserts the composition, so
the program is sound; only the prose application of Theorem C was wrong (section 3).

**Open / imported (named `sorry`s).** `--sorries` lists exactly seven:

* `the_case_one_turn_floor_is_a_data_constant` -- the imported Case I floor (3), the trichotomy
  joins J1-J7.
* `a_homographic_start_has_a_constant_margin` -- the Lagrange/Euler values, read from a sibling.
* `a_gmps_real_kind_o_orbit_exists` -- A1, the literature join.
* `q_two_is_false_over_the_reals_from_a1` -- the conditional refutation, reading and logic.
* `the_case_two_section_coboundary_is_q_two` -- **Q_exch in Case II**, open.
* `the_passes_are_forced_to_a_specific_rational_stratum` -- statement P, open.
* `is_kind_O_empty_in_case_II` -- **Q_II**, open.

The 12 theorems "resting on assumptions" are the `given`-based exact-algebra steps of sections 1 to
5.

## 8. Joins made by reading, and sources

Joins that no program checks:

1. **J-T.** Theorem T, the turn bounds (U), (L) of (2), and section 8.3 (the Case I floor (3)) of
   [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md), read on its joins
   J1-J7. Not re-derived.
2. **J-OI.** Theorem OI of [b4-o-oscillatory-real-case-split](b4-o-oscillatory-real-case-split.md),
   which is the explicit Case I margin used in (3). Read.
3. **J-B8.** The equivalence "orbit-level Q_exch `<=>` `inf u_n > 0`", the weak-form remark, and the
   compact-passage step bound of
   [b4-m2-transfers-b8-margin-state](b4-m2-transfers-b8-margin-state.md). Read in full.
4. **J-rev.** The reversal symmetry of the ODE (complete hand proof in
   [b4-m2-transfers-case-two-exchange-decision](b4-m2-transfers-case-two-exchange-decision.md)
   section 6). Restated, not re-derived.
5. **J-G.** The gate: note 107 gives `r_ij <= b` and `b (W - A/d) = B`, `A = m_j m_k`,
   `B = m_i(m_j+m_k)`. Read through the m2 leaves; note 107 not reopened.
6. **J-A1.** The GMPS real kind-O orbit (Guardia, Martin, Paradela, Seara, arXiv 2207.14351), read
   in outline through c5-s2tail-A2 / b4-o-oscillatory-real-case-split. Used **only** for the
   refutation over the reals; nothing about a rational start rests on it.
7. **J-hom.** That a rigid rotation has a constant pair margin, and the values `5/4`, `9/16`, from
   [r2-g3-s2-margin-as-state-function](r2-g3-s2-margin-as-state-function.md) section 4. Read.

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 7 | **read** |
| [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md) | **read in full.** Theorem T, A, V, sections 8.3, 8.4 |
| [b4-o-oscillatory-real-case-split](b4-o-oscillatory-real-case-split.md) | **read in full.** Theorem OI, the Case I/II threshold |
| [b4-m2-transfers-b8-margin-state](b4-m2-transfers-b8-margin-state.md) | **read in full.** Q_exch = floor, the compact-passage obstruction |
| [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) | **read in full.** Q_exch, Theorem C, the no-sign theorem, the refuted twist map |
| [b4-m2-transfers-case-two-exchange-decision](b4-m2-transfers-case-two-exchange-decision.md) | **read in full.** The frozen decision, the reversal, Theorems R and S |
| [c5-s2tail-A2-q2-is-false-over-the-reals](c5-s2tail-A2-q2-is-false-over-the-reals.md), [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read.** The A2 datum, the real kind-O orbit, statement P |
| [b4-m2-transfers-c4-classk-barrier](b4-m2-transfers-c4-classk-barrier.md), [b4-m2-transfers-c2-finite-changes-rational](b4-m2-transfers-c2-finite-changes-rational.md) | **read.** The class-K barrier, the Case predicates |
| [b4-m2-transfers-switch-density-and-accumulated-exchange](b4-m2-transfers-switch-density-and-accumulated-exchange.md) | **read.** The signed-partial-sum criterion |
| [r2-g3-s2-margin-as-state-function](r2-g3-s2-margin-as-state-function.md) | **read.** The exact jump, the rigid-rotation values |
| chemlean `docs/specs/language.md` | **read** |
| Guardia, Martin, Paradela, Seara (arXiv 2207.14351) | **quoted only** (through c5-s2tail-A2). Nothing about a rational start rests on it |
| note 107, C3\*, Herman | **quoted only**; nothing rests on them |

No float run is used as proof; every number in the program is exact.

## 9. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-m2-transfers-c5-qexch-arithmetic.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-c5-qexch-arithmetic.chem.py
```

Recorded exactly:

    b4-m2-transfers-c5-qexch-arithmetic: Q_exch, the explicit Case I coboundary, and the exact Case I / Case II arithmetic of a start
    three_bodies/leaves/b4-m2-transfers-c5-qexch-arithmetic.chem.py: not finished (19 theorems; resting 8 on sorry, 12 on assumptions)

The first command reports no false claim (exit 0). `--sorries` lists exactly the seven named steps of
section 7. `ruff check` and `ruff format --check` pass on the program. The `--sorries` check on
`three_bodies/general_theorem.chem.py` was **not** run: no file there changed and this leaf is not
joined into it.

## 10. Status

**reduced.** Clause (a) holds in Case I: the floor `u_*` writes as a section coboundary
`G(x) = u(x) - (2/21)c/R_max` with constant `C = (21 R_max/(2 c))^2` (on the Case I datum,
`u_* = 1/33824`, `C = 1144062976`). This is the trivial `floor => coboundary` direction of the b8
equivalence; it does **not** give Q_II (Theorem C's `C u_n^2 <= 1/2` fails, and the construction is
circular), and Q_II in Case I is Theorem OI. The residue is exactly Case II. Clause (b) is corrected: a
step-local magnitude bound holds, a sign does not, and the no-sign law is the unconditional reversal.
Clause (c) is corrected: the exhaustive dichotomy is Case I (telescopes) versus Case II, and the
homographic strata telescope trivially. The open content is the single Case-II statement `Q_II-rat`,
which the section coboundary **is**. `strict_closed = false` (7 named `sorry`s and the reading joins
of section 8). No theorem is weakened, no bound widened, no case dropped, and the refutation over the
reals is **not** treated as a closure of Q_II for rational starts.
