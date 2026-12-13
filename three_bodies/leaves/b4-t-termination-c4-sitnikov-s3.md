# b4-t-termination-c4-sitnikov-s3 (second pass): the coincidence route, corrected, and the boundary of its obstruction proved

Group **t-termination**, node T3 of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining
rational input"), strategy **S3** (the coincidence route). Covers the inventory residual IDs
**r50**–**r54** (the five leaves `c4-t3-s3-l1..l5`), **r36** (the O-scheme FH trichotomy of
`r2-g9-t3-oscillatory-sigma1`) and **r21** (`H_O` empty interior, and the `Q_P/Q_T` interface).
It writes only its own two files and edits no other leaf.

Program: [b4-t-termination-c4-sitnikov-s3.chem.py](b4-t-termination-c4-sitnikov-s3.chem.py).
`uv run chemlean` reports `not finished (30 theorems; resting 13 on sorry, 10 on assumptions)`;
`--sorries` lists eleven named sorries (section 9). `ruff check` and `ruff format --check` pass.

**Status: reduced. `strict_closed = false`.** T3 is not decided in either direction and no
rational start is decided. What this pass adds, on top of the first pass's review, is **one
correction and one new rigorous theorem**, neither of which repeats the first pass's reduction:

* **The correction.** The first pass's "assembled obstruction" — the codimension-two statement
  that no sound verifier with an *algebraically bounded* acceptance set accepts a rational start
  with `V_x = W` under `Her(W)` and OC-rel — is a necessary condition **on acceptance sets**.
  It is **not** a completeness obstruction. A sound scheme can be complete while every one of
  its acceptance sets is thin (codimension `>= 2`), because the rational starts are countable.
  The completeness obstruction is a *different* statement: the `H0(W)` equivalence of
  `c4-t3-s3-l1` Theorem 5. The first pass presented the thinness statement as "the assembled
  obstruction", which overstates it (the source `c4-t3-s3-l4` itself says as much in its
  section 6: "Theorem 4 does not prove that no scheme covers X on rational points").
* **The new theorem (the boundary is exactly algebraic boundedness, and it is sharp).** In the
  polynomial field `x' = 1, y' = y` on the plane, the orbit of the rational point `(0, 1)` is the
  curve `V = e^U`; the program checks **exactly, over Q**, that no polynomial of degree at most 4
  vanishes on it, and by hand (section 3) that none of any degree does, so `V_{(0,1)}` is the
  whole plane. The curve is an invariant real-analytic hypersurface of dimension `dim W - 1` that
  carries an entire answer kind, so a sound scheme can be **complete** with a **non-algebraically-
  bounded** acceptance set. The first pass asserted this sharpness with the quoted stable
  manifold `W_loc`; here it is elementary, explicit, and machine-checked. It proves the AB
  hypothesis cannot be dropped *and* that thinness (AB or not) does not obstruct completeness.

The first pass's review of the five `c4-t3-s3-*` leaves, of the Sitnikov model, of the FH
trichotomy and of `H_O` stands; it is not redone here. Section 5 records what of it changes.

## 0. Definitions used below (from the first pass and its sources, read)

`X` is the promise set (no hit, no positive-speed escape). A **rational start** is a rational
point of the t2 lift (all mutual distances rational; `c4-t3-s3-l1` section 8 item 9). `V_x` is
the smallest *invariant* Q-subvariety through `x` (the Q-Zariski closure of the orbit, closed
under the field `L`), `W` a Q-irreducible invariant stratum, `D(W) = {` rational starts with
`V_x = W` `}`, `Z_all(W)` the union of the proper invariant Q-subvarieties of `W`.
`H0(W)`: `X ∩ D(W) = empty`. `Her(W)`: `X ∩ W` has empty interior in `W`.
A **certificate** is `c = (t, Y, V)`, `Y` a closed rational box with interior, `V` an invariant
Q-subvariety or the level; it *accepts* `x` when `Phi_t(x) ∈ Y ∩ V`; it is *sound* when
`Phi_t^{-1}(Y ∩ V)` lies in one answer set. **OC-rel**: acceptance counts only in the interior of
`Y ∩ V` relative to `V`.

## 1. The two statements the first pass ran together

The round leaves establish **two different necessary conditions** at a rational start `x` with
`V_x = W`. Keeping them apart is the whole correction.

**(C) The completeness obstruction** (`c4-t3-s3-l1` Theorem 5, read in full). Let `W` be a
Q-irreducible invariant stratum with `Her(W)`. Then

> `dovetail total on D(W)` `<=>` `H0(W)` `<=>` `T3-BV(W)`,

where `T3-BV(W)` says every `x ∈ X ∩ D(W)` is accepted by a sound certificate under OC-rel. The
content is the **converse** (`c4-t3-s3-l1` Theorem 3): under `Her(W)` and OC-rel, **no** sound
certificate accepts such an `x` — not "only a thin one", but none at all. The mechanism is
point-set: OC-rel acceptance puts a relatively open piece of `V = V_x = W` inside the answer set,
against `Her(W)`. So *if* `H0(W)` fails, completeness fails, at the explicit point `x`.

**(T) The thinness statement** (`c4-t3-s3-l4` Theorem 4, and its generalisations). Let `x` be a
smooth point of `W` with `V_x = W`, `n = dim W`. Let `S` be a sound acceptance set with `x ∈ S`
and `S ∩ W` inside the answer set. If `S ∩ W` is **semialgebraic** — or, more generally,
**algebraically bounded** (a finite union of connected real-analytic strata `N_a` with
`dim Zariski_closure(N_a) = dim N_a`) — then the local dimension of `S ∩ W` at `x` is at most
`n - 2`. Proof: a stratum of dimension `n` is open in `W` and lies in the answer set, against
`Her(W)`; a stratum of dimension `n - 1` is either transversal to the field at a point (a flow
box sweeps an open set of `W` into the answer set) or tangent everywhere (its ideal is
`L`-closed, its Zariski closure `Y'` is invariant with `dim Y' = n - 1` by algebraic boundedness,
so `V_x` lies in `Y'`, against `V_x = W`).

The first pass took (T) for the obstruction and called it "sharp". (T) is *weaker* than (C): it
forbids open and codimension-one acceptance sets but permits codimension-two ones, and those can
cover a countable set.

## 2. The correction: (T) does not obstruct completeness

**Proposition 1.** (T) is compatible with completeness. There is no contradiction between
"every acceptance set of a sound scheme has local dimension `<= n - 2` at a Zariski-dense start"
and "the scheme is complete on the rational starts of `D(W)`".

*Proof.* The rational starts of `D(W)` are countable. Any countable set is a countable union of
points, and each point has local dimension 0 `<= n - 2`. A scheme whose witness at the rational
start `x` has the singleton acceptance set `{x}` accepts `x` through a codimension-`n` (hence
codimension-`>= 2`) set. The only question is whether such a scheme is *sound*, i.e. whether
`{x}` lies in the true answer set; that is the decision problem `H0`/T3 is about, not a dimension
condition. So (T) says nothing about completeness. `QED`

This is not new mathematics; it is `c4-t3-s3-l4` section 6's own caveat ("a countable family of
codimension-two sets can cover all rational points; so Theorem 4 does not prove that no scheme
covers X on rational points"), which the first pass's assembly dropped. The point is worth making
because it changes what the leaf owes: **the only completeness obstruction in the S3 route is
(C)**, and its open core is `H0(M_c)`. The finite model
`thin_sets_can_cover_where_open_sets_cannot` checks the logic: in a model where `Her` holds, every
nonempty set of rational starts admits a cover by thin sets and none by sets with interior.

## 3. The sharpness of algebraic boundedness, proved and not quoted

The first pass said (T) "cannot be widened to real-analytic sets" because the stable manifold
`W_loc` of parabolic infinity is an invariant analytic hypersurface whose Zariski closure is all
of `W`. That is quoted from `t2` section 5.1 (not read). Here is an elementary, explicit, machine-
checked counterpart, which proves the same sharpness claim without the quote.

> **Theorem 1 (the exponential model).** Let `W = R^2`, `X = (1, y)` the (polynomial, integer-
> coefficient) field `∂_U + V ∂_V`, `Phi_t(U, V) = (U + t, V e^t)` its flow. Let `x0 = (0, 1)`,
> `Gamma = { (t, e^t) : t in R }` its orbit. Then:
> (i) `V_{x0} = W`;
> (ii) `Gamma` is an invariant real-analytic hypersurface of dimension `dim W - 1 = 1`, not
> algebraically bounded (`Zariski_closure(Gamma) = W`);
> (iii) with `A = Gamma` as the answer kind, `Her(W)` holds and the scheme `V(x) = [x in Gamma]`
> is sound and complete with acceptance set `A`.
> So at a rational start with `V_x = W`, under `Her(W)`, a sound *complete* scheme may have a
> non-algebraically-bounded acceptance set of dimension `dim W - 1`. Algebraic boundedness cannot
> be dropped from (T), and (T) — even in its AB form — is not a completeness obstruction.

*Proof of (i).* A polynomial `P in Q[U, V]` vanishes on `Gamma` iff `P(t, e^t) = 0` for all real
`t`. Write `P = sum_{j=0}^{d} p_j(U) V^j` with `p_j in Q[U]`. Then
`sum_j p_j(t) e^{jt} = 0` for all `t`. The functions `{ t^i e^{jt} }` are linearly independent
over `R`: if `sum_j p_j(t) e^{jt} = 0` identically, let `d` be the largest `j` with `p_d != 0`;
multiplying by `e^{-dt}` gives `p_d(t) = -sum_{j<d} e^{-(d-j)t} p_j(t)`, and the right side tends
to `0` as `t -> +inf`, so the polynomial `p_d` tends to `0`, hence `p_d = 0`, a contradiction.)
Hence every `p_j = 0` and `P = 0`. So no nonzero polynomial vanishes on
`Gamma`, i.e. the Zariski closure of `Gamma` is `W`, and `V_{x0} = W`. The program checks the
statement exactly for `deg P <= 4` by the jet-kernel matrix: `P` vanishes on `Gamma` iff every
`(L^k P)(0, 1) = 0`, `L = ∂_U + V ∂_V`, and the matrix `M[k, (i, j)] = (L^k (U^i V^j))(0, 1)
= (k!/(k-i)!) j^{k-i}` (`0` for `i > k`) is invertible for `deg <= 4`
(`no_low_degree_polynomial_vanishes_on_the_exponential_orbit`). The general degree is the named
sorry `the_exponential_orbit_is_not_algebraic`, whose proof is the hand argument above.

*Proof of (ii).* `Gamma` is the graph of `U -> e^U`, an entire analytic function, so it is a
real-analytic submanifold of dimension 1. It is invariant because it is an orbit. Its Zariski
closure is `W` by (i), so it is not algebraically bounded. Its normal direction `(e^U, -1)`,
against the field `(1, e^U)`, gives `det[[1, e^U], [e^U, -1]] = -1 - e^{2U} != 0` everywhere, so
`Gamma` is nowhere tangent to the field: a flow box transversal to it, not along it. The program
checks `-1 - e^{2U} < 0` with `e^{2U}` carried as an unknown above zero, and the count
`1 = 2 - 1 > 2 - 2`.

*Proof of (iii).* Take the answer kind to be `Gamma` itself (one orbit). `int(Gamma) = empty`, so
`Her(W)` holds (`X ∩ W = Gamma` has empty interior). The scheme accepts `x` iff `x in Gamma`;
membership `V = e^U` is decidable (compare the computable number `V` with `e^U`). Its acceptance
set is `Gamma ⊂ A`, so it is sound, and every point of `A = Gamma` is accepted, so it is complete.
`QED`

**Reading.** The model deliberately makes the answer kind an *explicit closed-form* curve, which
is why its membership is decidable. In the three-body problem the kinds `B`, `P`, `O` are
`limsup`/`liminf` properties with no closed form, and *that* is what makes T3 hard — not the
dimension of the acceptance sets. So the model locates the difficulty precisely: algebraic
boundedness is the exact boundary of the *thinness* statement (T), and the *completeness*
question is the separate arithmetic statement (C) = `H0(M_c)`. This is the same phenomenon as
the Sitnikov `N1`: at `e = 0` the parabolic set is the algebraic curve `V^4 (4 U^2 + 1) = 16`, so
a Fermat-style argument decides its rational points; at `e > 0` the set becomes transcendental,
and no mechanism decides them.

## 4. What this leaves, and the scope of the "analytic gap"

The first pass recorded a sorry `analytic_acceptance_gap`: (T) covers algebraically bounded
acceptance sets and not analytic ones. After sections 2–3 that sorry splits, and neither half is
a gap in the completeness obstruction:

* Inside the **frame** (t2's formats) there is no gap at all: the acceptance set of a t2 witness
  is **semialgebraic** (`c4-t3-s3-l4` J-fmt / Theorem 1, read), hence algebraically bounded. So
  the *frame* form of (T) holds with no extra hypothesis.
* For **T3-gen** (an arbitrary decidable verifier), the AB form of (T) fails, and Theorem 1 is the
  exact witness of the failure. But (T) is not the completeness obstruction (Proposition 1), so
  this failure does not obstruct completeness. What obstructs completeness is (C):

> Off the special strata, **T3 is exactly `H0(M_c)`** (`c4-t3-s3-l1` Theorem 5). Its hypotheses
> are `Her(M_c)` (`C5`), `A1` (`Z_all(M_c)` closed and proper) and OC-rel
> (`t2_formats_accept_in_the_relative_interior`), and it is vacuous unless a rational start with
> `V_x = M_c` exists (`c4-t3-s2-l7`). All four are open.

So the sharpened leaf owes one arithmetic statement, `H0(M_c)`, one variant of Herman, `A1`+OC-rel,
and the existence gate. The analytic gap is no longer one of them; it is a precise statement of
the boundary of the weaker (T), now proved sharp rather than quoted.

## 5. The other obligations, with what changes

* **r50 (s3-l1).** The correction above re-classifies its Theorem 5: it is `(C)`, the real
  obstruction, and the first pass's `(T)` never was. `A1`, OC-rel, the smooth-point restriction
  of Theorem 3, `H0(M_c)` and `Her(M_c)` are unchanged and open.
* **r51 (s3-l2).** Proved as stated. Nothing changes.
* **r52 (s3-l3).** Unchanged (`e = 0` complete; `N0`–`N8` open). New link: `N1` ("no invariant
  real algebraic curve of `P_e` for `0 < e < e0`") is the same algebraic-versus-transcendental
  dichotomy as Theorem 1; at `e = 0` the parabolic set is algebraic, at `e > 0` it is not, and the
  Fermat mechanism does not persist. `N7` (`T_e ∩ Q^2`, the axis Mahler question) is the arithmetic
  core, untouched.
* **r53 (s3-l4).** Theorem 4 stands. Its section-6 caveat is now a theorem (Proposition 1), and
  its `L-an` is closed as a *scope* statement by Theorem 1 rather than left as an unknown gap in
  the obstruction.
* **r54 (s3-l5).** The trichotomy `No / Yes-tame / Yes-wild` and the secular arithmetic `J-S`
  are open; unchanged.
* **r36 (FH trichotomy).** Which of (A) `O` has no rational start, (B) `int O != empty`, (C)
  every rational `O` start has `V_x` proper, holds is open. Unchanged; `H_O` (r21) is (B)'s
  negation.
* **r21 (`H_O`, `Q_P/Q_T`).** Open, as before. `H_O` is a Kolmogorov-type statement; `Q_P` is
  quoted from `t2` section 5.1 (not read).

No residual closes. The net change is that the inventory now has one obstruction (`(C)`,
arithmetic) and one sharpened necessary condition (`(T)`, dimension), where the first pass had a
single item that conflated them.

## 6. Sources, and their status

| Source | Status |
| --- | --- |
| `CORE-c4-t3.md`, `LEAF_B.md` (T, T3), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` §10 | **read** |
| `c4-t3-s3-l1-collapse-off-strata` (md, program), `c4-t3-s3-l3-sitnikov-test-model` (md), `c4-t3-s3-l4-stable-proof-implies-not-herman` (md, program) | **read in full** |
| `c4-t3-s3-l2-positive-measure-soft-barrier`, `c4-t3-s3-l5-heuristic-count-evidence` | **read** |
| `r2-g9-t3-oscillatory-sigma1` (Props A–C, Theorem D), `c4-t3-s2-l5-low-degree-darboux-search`, `c4-t3-s2-l6` (A1) | **read** |
| Herman (ICM 1998), Alekseev, McGehee, Moser, Kolmogorov, Figueras-Haro-Luque, `Q_P` (`t2` §5.1) | **quoted, not read.** Each enters only as a named hypothesis; nothing rests on its wording |
| linear independence of `t^i e^{jt}`; `o`-minimal algebraic boundedness; Bochnak-Coste-Roy (semialgebraic dimension = Zariski dimension) | textbook, **recalled, not read** |

No float is used. The `R2` programs were re-run and reproduce their reported counts.

## 7. Joins made by reading (no program checks them)

The point-set core of `(C)` (`c4-t3-s3-l1` Theorem 3 steps 2–4, the flow-box and the relative
interior); the exact-equivalence logic of Theorem 5; `J-fmt` (frame acceptance sets are
semialgebraic); the hand proof of Theorem 1(i) (linear independence of `t^i e^{jt}`) beyond
degree 4 — machine-checked for `deg <= 4`, the general degree is the named sorry; the FH
trichotomy change of variables; `Q_P`; `(Zmeas)`; `F1`, `F2` of `LEAF_B`. The first pass's joins
that remain in force are listed in its section 9 and are not repeated.

## 8. The program, and its exact output

`three_bodies/leaves/b4-t-termination-c4-sitnikov-s3.chem.py`, exact (no float):

* `e0_*`: the `e = 0` sign test, the Fermat reduction, the two sign directions.
* `hyperbolic_escape_threshold`, `hyperbolic_escape_integral`: Lemma E's two exact inequalities.
* `the_orbit_polynomial_vanishes_on_both_conjugate_lines`, `the_orbit_variety_is_not_invariant`:
  the shear-model fact that the orbit-line Q-closure is not the invariant Q-closure, in exact
  `Q(sqrt 2)` arithmetic.
* `the_dovetail_is_total_on_a_family_iff_the_family_misses_X`,
  `under_her_the_oc_rel_certificate_equivalence_holds`: finite models of Theorems 1 and 5.
* `a_robust_witness_gives_interior_of_the_answer_set`, `fh_trichotomy_is_a_partition`: the FH
  cores.
* **new** `thin_sets_can_cover_where_open_sets_cannot`: the finite model of Proposition 1.
* **new** `no_low_degree_polynomial_vanishes_on_the_exponential_orbit`: the exact jet-kernel
  determinant for `deg <= 4` (`D = 1,2,3,4`; the determinants are `-1, 16, 3981312,
  2271857773302207479808`, all nonzero).
* **new** `the_exponential_curve_is_an_invariant_graph`: Theorem 1(ii)'s determinant sign and
  dimension count.
* `axis_parabolic_slope_is_between_7_12_and_17_12`, `axis_first_order_energy_balance`: `N7`'s
  slope bounds.

Run: `uv run chemlean FILE` prints `not finished (30 theorems; resting 13 on sorry, 10 on
assumptions)`. `--sorries` lists the eleven named sorries: `fermat_quartic_descent`,
`lemma_e_bootstrap_and_converse`, `invariant_closure_is_the_plane`,
`the_exponential_orbit_is_not_algebraic`, `arithmetic_core_H0_open`, `herman_on_the_level_open`,
`existence_of_a_zariski_dense_rational_start_open`, `a1_and_oc_rel_open`, `sitnikov_thin_set_open`,
`kind_O_interior_and_Q_P_open`, `the_AB_boundary_is_sharp_and_scope_of_the_obstruction`. Of these,
seven are open statements, three (`fermat_quartic_descent`, `lemma_e_bootstrap_and_converse`,
`invariant_closure_is_the_plane`) are textbook or hand steps quoted from the source leaves, and one
(`the_exponential_orbit_is_not_algebraic`) is a hand proof machine-checked for `deg <= 4`.

## 9. What is shown, and what is not

Shown by program (exact): the `e = 0` model, Lemma E, the shear model, the two finite models of
`(C)`, the FH cores, the finite model of Proposition 1, the degree-`<= 4` proof that the rational
start `(0, 1)` has `V_x = W` in the exponential model, and `N7`'s bounds. Proved by hand: Theorem
1 (all degrees), Proposition 1. Corrected: the first pass's identification of the thinness
statement with the obstruction.

Not shown: any proof or refutation of T3 or `H0(M_c)`; any undecidability reduction to rational
starts; any rational start decided; the existence of a rational start with `V_x = M_c` in the
*three-body* problem; `Her(M_c)`; `A1`; `H_O`; `Q_P`; any Sitnikov `N0`–`N8`. `strict_closed =
false`. Runs made: `chemlean` and `--sorries` on this program, `ruff check`, `ruff format
--check`. Not run (the final judge's): the full suite and `--sorries` on `general_theorem.chem.py`.
