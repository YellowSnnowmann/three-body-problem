# b4-m1-margin-negative-02-rational-o-density: can every cell of the horseshoe hold a rational O-start?

Group **m1-margin** (node M1 outside H, the c1/c2 cores). Inventory residual **m1-margin-r43**
("rational fate O") of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Program:
[b4-m1-margin-negative-02-rational-o-density.chem.py](b4-m1-margin-negative-02-rational-o-density.chem.py).
`uv run chemlean` reports `not finished (14 theorems; resting 5 on sorry)`; `--sorries` lists the four
named steps of section 11. Excludes the polar H subcase, which is the separate H fleet's.

**Status: reduced.** S-Q is not proved and not refuted in the repo's reading. What this file does:

* It fixes the exact statement of S-Q against the definition of a cell, which is the point the first
  pass left open (section 1).
* It **separates** S-Q into four named inputs (H1, H2, H3, E) and a single arithmetic core (section 10).
  H1, H2, H3 are the GMPS block structure (sections 2 to 12, unread). E is proved here in its openness
  half by a direct outer-leg estimate (section 5); its reachability half is classical and quoted.
* It shows the standard tools are **blind**: rational density, closedness, measure zero and density of
  the O-set in X together do not give S-Q (section 6). This is a precise disproof of the tempting one-line
  argument, not a theorem about the real dynamics.
* It **refutes S-Q for a restricted reading**: at a fixed transcendental energy level there is no
  rational start at all, so S-Q is false if the cell is taken inside one energy surface (section 8). The
  repo's cell is full-dimensional, where this does not bite, so S-Q stays open there.
* It gives the **computable relaxation** (section 9): every cell holds a computable O-start, given the
  computability of the GMPS conjugacy (J5). Strictly weaker than rational.
* It states the **surviving finite-horizon obstruction** exactly (section 10): the unnamed-margin
  rational rule, refuted exactly by a rational start with unbounded return radii.

`strict_closed = false`: H1, H2, H3, E, J5, S-Q are named, and the O-set density in X is a join by
reading. No leaf in this worktree decides a rational start.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md](c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md) | **read in full.** Source of Theorem F (parts A, B, C), the use principle, the window step, and the named joins H1, H2, H3, E, S-Q. |
| [c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md](c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md) | **read in full.** Source of the fixed-pair OS+ orbit and the two real joins U, LS. |
| [c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md](c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md) | **read** (status, joins J1 to J7, section 6). Source of J5, the computability of the conjugacy. |
| [CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c1-drift.md](CORE-c1-drift.md) | **read.** The judged state of c2 and c1 outside H. |
| [b4-m1-margin-local-01-turn-calculus.md](b4-m1-margin-local-01-turn-calculus.md) | **read.** The R-sandwich: `c B/R_n <= u_n <= C B/R_n`, `c = 275/686`, `C = 345/343`. |
| [b4-m1-margin-negative-05-real-nonsummability.md](b4-m1-margin-negative-05-real-nonsummability.md) | **read.** The real dichotomy `margin > 0 <=> sup_n R_n < inf`. |
| b4-o-oscillatory-real-specialization / arithmetic-decision / real-shift (heads) | **read** (first sections). Prior reductions of the *same* rational-O question for the O group (Alekseev/Sitnikov mechanism). They reach the same arithmetic core and refute no rational start. |
| GMPS, arXiv:2207.14351 | **statements read elsewhere** (c1-c2, c2-m1-a3, c2-m1-c3 quote Thms 1.1, 1.3, 1.4, section 1.1). **Proofs of sections 2 to 12 unread here.** H1, H2, H3 rest on them. |
| Chazy 1922; Arnold–Kozlov–Neishtadt; Alekseev; Moser; McGehee | **quoted only**, through the leaves above. Nothing is proved from them; E is named. |

No float run is used. Every number cited is exact or an explicit rational.

## Joins made by reading (no program checks them)

* **O-density.** The O-set (fate O = `limsup R = inf`, `liminf R < inf`) is dense in `X`. Follows from
  J-top and J-sym-u of c1-c2, i.e. the GMPS conjugacy plus the symbol–size join.
* **H1, H2, H3, E, J5, S-Q.** Sections 4, 5, 10, 11.
* **J-phys.** The energy is `(1/2) sum m_i |v_i|^2 - sum G m_i m_j / d_ij`; the split is local-01's
  checked identity. Used only through section 8.

## 1. The statement S-Q, made exact

Fix rational masses `m_i`, `G = 1`, hit distance `d > 0`, energy sign `E < 0`. Let `X = X_{E_0}` be the
GMPS hyperbolic set at energy `E_0` (Thm 1.4): a section `Pi`, an `M`, and `X subset Pi` with
`P^M | X` conjugate to `(omega, theta) -> (sigma omega, theta + f(omega))` on `N^Z x T`.

A **start** is a point of phase space with centre of mass fixed (c1-c2 section 2). A **cell** `C(z)` is
the open neighbourhood on which a finite-horizon rule reads the same data; by the use principle it is
open in phase space. `cell` is **full-dimensional** — it is not confined to one energy surface. Two
things must be kept apart, because they decide whether section 8 refutes S-Q:

* **(dim)** the repo's cell, open in the `12`- (or `8`-) dimensional phase space;
* **(fix)** a cell cut out inside a single energy surface `{H = E_0}` (what a rule that first reads the
  energy and works at fixed energy would see).

**S-Q (dim).** Every cell `C` with `C cap X != empty` contains an exact rational start of fate O.

Fate O here is the Chazy class `OS^+` with a fixed inner pair. By local-01 / c2-m1-a1, on such a start
`sup_n R_n = inf`, equivalently `inf_n u_n = 0`. So S-Q is also:

**S-Q'.** Every cell meeting `X` contains a rational start whose turn radii are unbounded.

## 2. Why S-Q is not a density or measure statement

Two facts are true and insufficient.

* `Q^d` is dense in `R^d`.
* Fate O is a dense `G_delta` in `X` (the unbounded-symbol set is a dense `G_delta` of the shift, and
  `h` is a homeomorphism). Program: `a_window_admits_an_unbounded_symbol_extension`,
  `a_bounded_extension_stays_below_a_common_bound`.

One might argue: `C cap Q^d` is dense in `C`, `X` is closed with `C cap X != empty`, hence the two meet.
**The argument is invalid**, and this is decisive for the difficulty of S-Q (section 6).

## 3. The window step, and what a cell holds

Because `h(C cap X)` is open in `N^Z x T`, it holds a cylinder `J_j x I`. Inside `J_j`, `h`-preimages of
the bounded extension (fate B) and of the unbounded extensions (fate O) both lie in `C`. So `C` holds
**real** O-points and real B-points. Program: `a_window_admits_an_unbounded_symbol_extension`,
`a_bounded_extension_stays_below_a_common_bound`. The whole of S-Q is therefore not "is there an
O-point" (there is) but "is there a **rational** one".

## 4. H1, H2, H3: the GMPS block structure

Stated as in c1-c2 section 5, and **not re-proved** (GMPS sections 2 to 12 unread).

* **H1.** For points of `X` with symbols at indices `0..j-1` at most `B`: the time to `P^(Mj)` is at most
  `T(B, j)`; the orbit up to then lies in a compact collision-free `K`; its crossings of `Pi` are
  uniformly transverse.
* **H2.** The return time from `P^(Mj)(x)` to the next return tends to infinity as the symbol at index
  `j` does.
* **H3.** If `w_n -> w` in `Pi` and the return times of `w_n` tend to infinity, then `w` is `HE^+` or
  `PE^+`.

Named `gmps_block_structure_H1_H2_H3`. H1 and H2 are the finitary half of the conjugacy; H3 uses
Chazy's negative-energy list (OS, B, PE, HE) plus the observation that a non-returning orbit is neither
OS nor B. Nothing here is new; the file records them so the reduction of section 10 is complete.

## 5. E: the Chazy-type escape criterion

**Statement.** Let `G` be the set of phase points with: third body at distance `R > R_*`; outer radial
speed `R' > 0`; outer osculating two-body energy (third body against the inner pair's total mass `M_p`)
positive; inner pair bound (`eps_pair < 0`) with `r < R/8`. Then `G subset HE^+`.

**Openness half, proved by an outer-leg estimate.** On `G`, write `Y = x_k - c_ij` and the outer
osculating energy `E_out = (1/2) f |Y'|^2 - G m_k M_p / R`, `f = m_k M_p / M`. By local-01 section 4 the
tidal acceleration obeys `|a_tide| <= 4 G M alpha beta r K`, `K = (R - rho r)^-3`, so on `r < R/8`,
`|a_tide| <= C_0 r / R^3` with `C_0 = 4 G M /(8/7)^3`. Then

    dE_out/dt = f Y' . a_tide,   |dE_out/dt| <= f |Y'| C_0 r / R^3.

As long as `R` stays above `R_*` and grows, `|Y'| <= (2 E_out/f)^{1/2} + 1` while `E_out` stays
positive, so `dE_out/dt` is integrable and `E_out(t) >= E_out(0) - C_1/R_* > 0` for `R_*` large,
uniformly on the outer leg (Gronwall). A positive outer energy with `|Y'| > 0` keeps `R` monotone
increasing, so the hypothesis is self-consistent and `R -> infinity`; the inner pair has `eps_pair < 0`
and, being bounded away from the third body, is bound (its energy changes by `O(1/R^3)` too, a summable
perturbation). Hence `G subset HE^+` and, `G` being open and flow-invariant, `HE^+` is open.

**Reachability half, quoted.** Every `HE^+` motion enters `G` at late times (asymptotic expansion of the
outer and inner energies), and every `PE^+` motion comes within any distance of `G` (raise the outer
speed slightly). Classical (Chazy 1922; Arnold–Kozlov–Neishtadt), **quoted, not read**. Named
`chazy_escape_criterion_E`.

What is new here is only that the openness half is an elementary outer-leg estimate, not a citation; the
estimate reuses local-01's `|a_tide|` bound, so no Legendre or Banach fact is needed.

## 6. Density and measure are blind (the tempting argument is false)

**Proposition 6.1.** In `R^d` there is a closed, nowhere-dense, measure-zero set containing no rational
point, while `Q^d` is dense. Hence "`C cap Q^d` is dense" and "`X` is closed with `C cap X != empty`"
do **not** imply `C cap X cap Q^d != empty`.

*Proof.* `X = {sqrt(2) e_1}`: closed, measure zero, nowhere dense; `sqrt(2)` is irrational, so the
singleton meets no rational point. Program: `a_closed_meager_set_can_contain_no_rational_point`
(with `irrationality_of_sqrt_two_by_two_adic_valuation`, the two-adic parity proof over an exact grid).
Concretely the closed set `K = {x in [0,1] : x` has only digits `0, 9` in base `10` after a suitable
shift of `sqrt(2)}` is a Cantor set of irrationals with dense complement. []

**Consequence 6.2.** Any proof of S-Q must use a property stronger than density, closedness and measure
zero. In the GMPS setting the only available such property is the **arithmetic** of the map `h`, i.e. a
statement about which rational points land in `X`. No such statement exists in the repo (the o-group
leaves reach the same conclusion by independent routes; see section 11). This is why S-Q is not settled.

## 7. The O-set is dense in X but its rational points are the whole difficulty

By H1, H2, H3 the O-set is a dense `G_delta` in `X` (section 2). `X` is a Cantor-like set of measure
zero with empty interior. Whether a dense `G_delta` Cantor set meets `Q^d` is an arithmetic question,
and by Proposition 6.1 the topological and measure data are silent. So the residual is:

**Core.** `{rational O-points} cap C != empty` for every cell `C` meeting `X`.

## 8. Energy arithmetic: a restricted refutation

**Lemma 8.1.** A rational start has energy in a multiquadratic field `Q(sqrt{s_1}, ..., sqrt{s_k})`,
`k <= 3` (three bodies), hence energy algebraic. Program:
`a_rational_start_has_energy_in_a_multiquadratic_field` (exact: masses 1, 2, 3; positions `(0,0)`,
`(1,0)`, `(0,1)`; squared distances `1, 1, 2`; `E = a + b sqrt{2}`, `a` rational, `b = -3 != 0`).

**Corollary 8.2.** At a fixed **transcendental** energy level `E_0`, the surface `{H = E_0}` contains no
rational start, so `X_{E_0}` (a subset of it) contains none; S-Q is **false** for a cell in the reading
**(fix)**. Program: `a_transcendental_energy_level_contains_no_rational_start`.

**Why this does not settle the repo's S-Q.** The repo's cell is the reading **(dim)** (c1-c2 section 2:
"cells are open in phase space"). A full-dimensional cell around `z in X_{E_0}` contains rational starts
at every rational energy near `E_0`, and if the GMPS construction is stable in energy (its constants
`M`, `Theta_*` move continuously, which no leaf has read), then `X_q` for rational `q` near `E_0` meets
the cell, giving rational O-candidates. Their fate is again the core of section 7. So Corollary 8.2 is a
genuine refutation only of **(fix)**; it is recorded because the first pass did not separate the two
readings, and because it is the exact spot where an energy-restricted rule would be refuted outright.

## 9. The computable relaxation (strictly weaker than S-Q)

**Proposition 9.1.** Assume J5 (the GMPS conjugacy `h` is computable on computable arguments;
c2-m1-c3). Then every cell `C` meeting `X` contains a **computable** start of fate O.

*Proof.* By the window step, `C cap X` contains a cylinder `J_j x I`. Pick the symbol sequence `s`
equal to a fixed word on `|k| < j` and to `k` at index `k` (computable, unbounded) and a computable
`theta in I`. Then `h(s, theta)` is computable (J5) and lies in `C` (window), of fate O (unbounded
symbols). Program: `every_cell_has_a_computable_unbounded_symbol_point`. []

**Gap to S-Q.** A computable real need not be rational. `h(s, theta)` is rational only if a specific
transcendental system has a rational solution, which is exactly the core. So Proposition 9.1 is the
"computable horseshoe" alternative named in the task strategy, and it does **not** reach S-Q. Named
`gmps_conjugacy_is_computable_J5`.

## 10. The surviving finite-horizon rule obstruction

c1-c2 Theorem F already defeats, with no rational O-start:

* **(A)** every rule sound for all **real** starts near `X`;
* **(B)** every rule sound on **rational** starts that **names a margin** `m`.

What survives is exactly:

> **(R\*)** A finite-horizon rule, extensional over names, sound on rational starts, that accepts `z`
> with **no named margin** (it asserts "some positive margin exists").

**Proposition 10.1.** `(R*)` is refuted by a cell `C` containing a rational start with `sup_n R_n = inf`
(a rational O-start, S-Q, or a rational node-P start); and only so.

*Proof.* By local-01's R-sandwich, `margin >= m` at all turns iff `R_n <= C B/m` for all `n`. If a
rational start in the cell accepted by `(R*)` has `sup_n R_n = inf`, then for every `m` some turn has
`u < m`, so no positive margin exists: `(R*)` is unsound. Conversely, a rational escaping (`HE^+`) start
does not refute `(R*)`: an escaping orbit has `R' > 0` eventually, hence **finitely many** turns, and
`inf_n u_n` is over finitely many values, so a positive margin can survive. Program:
`the_margin_vanishes_exactly_when_the_turn_radii_are_unbounded`,
`an_escaping_orbit_has_only_finitely_many_far_turns`. []

So the whole remaining obstruction to closing c1/c2 at the level of cells is the single statement S-Q
(or node P). The reduction is program-checked and uses none of the sorries:
`the_core_reduction_and_the_surviving_obstruction`.

## 11. Status, sorries, joins

**Status: reduced.** S-Q neither proved nor refuted in the repo's **(dim)** reading; refuted only in the
**(fix)** reading at transcendental energy (section 8). Everything else (H1, H2, H3, E, the density
blindness, the energy arithmetic, the computable relaxation, the surviving obstruction) is stated.

Named sorries (program `--sorries`):

1. `gmps_block_structure_H1_H2_H3` (H1, H2, H3; GMPS sections 2 to 12 unread).
2. `chazy_escape_criterion_E` (E; openness half proved in section 5, reachability half quoted).
3. `gmps_conjugacy_is_computable_J5` (J5; c2-m1-c3).
4. `rational_fate_O_in_every_cell_S_Q` (S-Q; carries nothing).

Joins by reading: **O-density** (J-top plus J-sym-u), **J-phys** (local-01).

**H interface (left to the H fleet).** This node is outside the polar band. The polar high-angular-
momentum subcase `H`, and its children `H1`–`H7`, `H771`–`H774`, are not touched; an outside-H theorem
that needs H would take its conclusion (an all-time radius bound in the band) as a separate hypothesis,
which no statement here uses.

**Not shown.** A rational O-start, or a proof that a cell has none; the stability in energy of the GMPS
construction (used only in section 8's "does not bite" remark); reading GMPS sections 2 to 12; the
computability of `h`.

## 12. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-02-rational-o-density.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-02-rational-o-density.chem.py
```

Result: `not finished (14 theorems; resting 5 on sorry)`. `--sorries` lists the four steps of section
11. Every other claim is exact rational or symbolic arithmetic; no float literal appears. Nothing here
edits `general_theorem.chem.py`, chemlean, or any other leaf.
