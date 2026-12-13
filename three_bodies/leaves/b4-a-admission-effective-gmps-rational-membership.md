# b4-a-admission-effective-gmps-rational-membership

Node A (admission), inventory residual IDs **a-admission-r16** (GMPS membership) and
**a-admission-r20** (Sigma_2 hardness). Serves the M1 core (c2) and its Q/T interfaces.
Program: `b4-a-admission-effective-gmps-rational-membership.chem.py` (18 theorems: 9 proved by
`show` from stated hypotheses, 8 sorries, and the assembling conjunction). This leaf supersedes
nothing; it uses a5, a3, c3 and b4 and says so.

**Status: reduced.** The lemma is one conjunction of hard parts. Three of them are settled here:
the exact facts about the 195 starts (recomputed), the arithmetic dichotomy for the GMPS regime
test, and the equal-mass `N3 = 0` locus. The hub (effective `Theta*`, uniform control `U`, symbol
size `LS`, computable conjugacy `J5`, and the equal-mass second-order splitting) is **not** shown.
No rational start is decided either way. The file names the first non-effective constant in GMPS,
which is the exact form of the residual a-admission-r16.

## 0. Sources, and what was read

| Source | Read status |
| --- | --- |
| GMPS: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1 | **read** (PDF text). Sections 1, 4.1-4.3 with Prop 4.2, Thm 4.3, Remark 4.4, Thm 4.5, Prop 4.6, Thm 4.7; section 5 (5.1, 5.2, Thm 5.2, Thm 5.4); section 7.1; the end of 9.1 and the start of 9.2 (Lemmas 9.1 to 9.3); section 11 (Lemma 11.1 and (200) to (206)); section 12.1 (Lemma 12.1). |
| GMPS sections 6.2, 8, 10, 12.2-12.4, Appendices A to C | **not read.** Statements only, or not at all. |
| `c2-m1-a5-which-repo-starts-are-in-the-gmps-regime` (a5) | read. Provides the conserved-size formula and the start table used here. |
| `c2-m1-b4-audit-where-gmps-use-n3` (b4), `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit` (b5) | read. The equal-mass reduction is theirs. |
| `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts` (c3) | read. The Sigma_2 reduction is theirs; reused with the correction below. |
| `data/any_start_longer.csv`, `any_start_map.draw("litmas", n)` | read/rerun. The 195 start numbers and the exact fractions. |
| Soare, *Recursively Enumerable Sets and Degrees*, ch. IV | **not opened.** Named for the recursion-theory facts only, as in c3. |

A float run is a guess, not a proof. No float decides anything here; the start facts are exact
rational arithmetic and the symbolic lemmas are proved for every case.

### Joins made by reading (no program checks them)

* **J-top.** The map `h(w, th) = x` of GMPS Thm 1.4 is a homeomorphism from `N^Z x T` onto `X`
  inside the section `Sigma`. Statement read; proof of 12.2-12.4 not read.
* **J-margin (a1).** At a far turn `(275/686) B <= u R <= (345/343) B`. So `sup R_n < inf` iff a
  common margin `u >= m > 0` exists. Proved-conditional in a1; the arithmetic direction is checked
  here (`margin_floor_iff_radius_bound`, `no_uniform_margin_when_radii_are_unbounded`).
* **J-star.** Every GMPS threshold is existential (see section 2).

## 1. The lemma, made precise

**Setting.** `m0, m1, m2 > 0`, `G = 1`, hit distance `d > 0`, energy `E < 0`, NOHIT(d) on
`[0, inf)`. Let `S1` be the section size of `fact_what_is_left`, `X` the GMPS invariant set of
Thm 1.4, and `L0 in [1/2, 2]` the energy-level parameter. Write `TE` for the conserved size of a5
(`TE^2 = 2 |E| Theta^2/(mu^3 M^2)`), so a start's GMPS size is `L0 * TE`.

**Lemma b4 (the task).** A conjunction:

1. **(Effective GMPS.)** Extract from GMPS sections 5, 7, 9 to 12 explicit `Theta*`, uniform control
   `U`, symbol-size functions `LS`, and prove the forward conjugacy `h` computable `J5` with its
   domain/codomain joins.
2. **(Equal inner mass.)** Supply the second-order splitting estimate that replaces the `N3 != 0`
   step when `m0 = m1`.
3. **(Rational membership.)** Decide membership of exact rational starts in `X`, in `W^s(X)`, and
   in the complement that M1 needs, including `m0 = m1`, or prove the relevant rational class empty;
   apply the decision to all 195 repository starts.
4. **(Sigma_2.)** Complete the promise-hardness proof on computable starts, and prove separately
   what does and does not follow for rational starts.

**Why the four parts cannot be separated.** Part 3 is the point of the file: a start is *admitted*
to M1 only through an exact object (`X`, `W^s(X)`, or a non-open certificate). Parts 1 and 2 are the
only routes to such an object that exist in the literature. Part 4 keeps hardness from being misread
as "rational starts are undecidable".

## 2. Part 1: what the GMPS proofs give, and the first non-effective constant

The proof of Thm 1.4 runs through a chain of thresholds, each "large enough":

```
Prop 4.2  Theta* = Theta*(L0)            > Thm 4.3  Theta* = Theta*(L0, u1, u2)
   -> rho* (Thm 4.3)                       -> Thm 4.5  Theta* = Theta*(L0, rho)
      -> kappa~0, M(kappa~) (Thm 4.7)      -> the isolating block R of (51)
```

**What is already explicit.** Reading the proofs, several objects *are* effective:

* The exponentially small radius of Lemma 9.1: `rho = Theta~^{11/2} e^{-nu~ Theta~^3/(3 L0^3)}`,
  with `Theta~ = Theta - L0`. This is the domain on which the scattering maps are defined.
* The small-divisor bound of Lemma 9.1: for `k = 1, ..., 2N-2`, `|k Theta~^{-3} - 1| >~ Theta^{-3}`,
  which holds once `Theta` is large; it is the only place the Birkhoff normal form needs a gap.
* The KAM data of Lemma 9.2: `delta = rho^6`, `M >~ Theta^{-3} rho`, and the small parameter
  `sigma = delta^{1/2} M^{-1} >~ rho^2 Theta^3`, which must be small. The normal-form frequencies
  `B(I) = C1 Theta~^{-3} + O(Theta~^{-4})`, `d_I B = rho^2 C2 Theta~^{-3} + ...`, `d_I^2 B = O(rho^4)`
  are printed.
* The parabolic lambda lemma, Thm 5.4 and Lemma 11.1: `q^{1+Ca} <= p1 <= q^{1-Ca}`,
  `|z1 - z0| <= 2^{-N} a^{N(1+Ca)} q^{N(1-Ca)}`, and the near-infinity time
  `C~1 q^{-3(1-Ca)/2} <= t1 - t0 <= C~2 q^{-3(1+Ca)/2}`.

**The first non-effective constant.** The remainder bounds of Prop 4.2 and Thm 4.3 carry unnamed
constants:

```
R0 = O(Theta^{-4} + Theta^{-2}|eta0|^3),   R1 = O(Theta^{-1}, |eta0|, |eta0|^2 Theta^{5/2}),
|d^i d^j R0| <= C(i, j) Theta^{-2},        |d^i d^j R1| <= C(i, j) Theta^{(-1+3i+3j)/2},
|d^i d^j d^k L>=| <= C(i, j, k) Theta^{7/2+3(i+j)/2} e^{-2 nu~ Theta^3/(3 L0^3)},
```

with "`C(i, j)` a constant independent of `Theta`" and no value. **I name `C(i, j)` of Prop 4.2 as
the first non-effective constant.** Every later threshold is a "large enough" that must dominate one
of these `C(i, j)`, so an effective `Theta*` cannot be quoted without them. The next unnamed
constants are `C~1, ..., C~5` of Thm 5.4, which depend on the compact set `K` and on `a` (Lemma
11.1 says "depending only on `a`"), and `M(kappa~)` of Thm 4.7, which depends on the block size.

**U (uniform control).** Join U / J-G / `c5-s2tail-A1`. On every orbit of `X`: `c1 L0^2 <= |q0 - q1|
<= c2 L0^2` and `|Q| >= 2 |q0 - q1|` for all time. The local control is section 5.2: the orbit stays
in `V_rho x W x T` with `W` compact, and the constants `C, C~i` depend on `W` and on `a`. Passing to
*all* of `X` and *uniformly* in the symbol needs (i) the constants for every compact `W` the orbit
meets, and (ii) the `C(i, j)` of Prop 4.2 to compare the pair action across passages. Both are
missing. **U is a named sorry** (`gmps_uniform_control_U`), the same join as a2, a3, a4, c4 and
`c5-s2tail-A1`.

**LS (symbol size).** Join LS / J-sym / `gmps_symbol_size`. Bounded symbols give bounded turn radii;
symbols to infinity give turn radii to infinity. The source is the near-infinity time estimate of
Thm 5.4(1)/Lemma 11.1: more iterates near infinity means a longer excursion and a larger apocentre.
But GMPS print no increasing functions `r_-, r_+ : N -> (0, inf)`, and the lambda lemma is stated at
a *fixed* `N > 10` (a `C^N` statement, Thm 5.2 and 5.4), so `LS` is not even a smooth statement as
printed. **LS is a named sorry** (`gmps_symbol_size_LS`).

**What this establishes.** The proofs of sections 5, 11, 9.2 are *constructive in form*: every
constant is produced by a graph transform, a KAM small-divisor estimate, or a Taylor remainder with
a printed exponent. So an effective `Theta*` exists *in principle*. It is not extracted, because its
value depends on the unnamed `C(i, j)`. This sharpens a5's "no numeric `Theta*` is printed" into: the
first missing number is a specific family, `C(i, j)` of Prop 4.2.

## 3. Part 1: J5, the computable forward conjugacy

**What the proof gives (section 12, read at 12.1).** The conjugacy is built from a countable
invariant family of graphs and cone fields, giving the coding `h(w, th)` from the shift to `X` via
nested boxes. The hyperbolic contraction is `lambda_bS(z) >~ kappa~^{-1}` (Thm 4.7(3)): the unstable
box shrinks by `kappa~` per iterate in the `J`-direction, and the stable direction is the dual.

**The domain/codomain joins.** `h` maps into the isolating block `R` of (51), which sits in the
section `Sigma`; the codomain is `X ⊂ R`, and the domain is `N^Z x T`. The joins are J-top (12.2-12.4
not read) and J-sym.

**Why the strong form of J5 fails.** c3's warning (its J5) is correct. Along the McGehee
"time"/center direction the map is *not* contracting: its rate is polynomial (the `q, p` dynamics of
(55), `z' = q^N p^N O1(q,p)`, driven by `q ~ e^{-s}` from Lemma 11.1). A large symbol means many
iterates near infinity, so a box `B_u` for a word `u` has a diameter that grows with the symbol even
though the `z`-components contract. Hence `diam B_u <= C 2^{-|u|}` with `C` symbol-free is **false**;
the correct hypothesis is `diam B_u <= g(|u|, max symbol in u)` with `g` computable and
`g(n, n+1) -> 0`, which is what c3's reduction needs (its `w^e_n <= n + 1`). Even the weak form is a
hypothesis, not a theorem, because it needs the `C(i, j)` made explicit. **J5 is a named sorry**
(`computable_conjugacy_J5`).

## 4. Part 2: equal inner mass, second-order splitting

GMPS Thm 1.4 needs `m0 != m1`; the file proves this is exactly the boundary:

* `n3_is_zero_at_equal_masses`: `N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5) = 0` at `m0 = m1`.
* `n3_is_positive_when_m1_exceeds_m0`, `n3_is_negative_when_m0_exceeds_m1`: `N3` is nonzero and
  signed off the diagonal. So the equal inner pair is the *only* pair outside GMPS.

At `m0 = m1`, b4 shows the two elliptic centres of the scattering maps collapse to a **ring of zero
rotation** (its section 7.1), and the isolating block of Thm 4.7 cannot exist to the printed order
(its F8). The ring is broken only by an angular term of relative size `Theta^{-3}`, and every
candidate breaker lies at or below the printed error floors (its F9, F10, F11). The precise open
statement is the file's **H6b**: a second-order version of Thm 4.3 with the linear-in-`z` first
harmonic known to `o(Theta^{-3/2}) e^{-a}` and the power-law linear part to `o(Theta^{-6})`. Its
companion **H6c** (the `Theta^{-3}` ring modulation is not identically zero in `L0`) is reduced here
to its leading part: `eps = Theta^{-3} L0^3 (p/nu + q nu L0)(1+o(1))` with `p != 0`, which is a
nonconstant affine function of `x = nu^2 L0`; `equal_mass_ring_modulation_has_at_most_one_root`
proves two roots coincide (the hand step `q != 0` is that `p != 0`). So `H6c` fails for at most one
`L0`, and one may take `L0` in `[1/2, 2]` away from it — a reduction, not the new analysis.

**The second-order splitting itself (H6b) is not shown**, here or in GMPS: **named sorry**
(`equal_mass_second_order_splitting`). With b4 and b5, the equal-mass counterexample to M1 remains
at most one estimate away, and that estimate is not done.

## 5. Part 3: rational membership, and the 195 starts

**No decision procedure exists from the published GMPS theorems.** Suppose a procedure `A(x)` decided
`x in X` for exact rational `x`. Then:
* `X` is given only by existence (Thm 1.4); the proof built it from the unnamed `C(i, j)` and an
  unknown `Theta*(L0)`. For the finitely many `L0` a rational start fixes, `A` would have to compare
  against a number no one has.
* Even granted `X`, membership of a *specific* rational `x` requires the symbol sequence of the orbit
  of `x`. J5 fails (section 3); the symbol sequence is not shown computable from `x`. So `A` cannot be
  built from GMPS.
This is not a proof that `A` is impossible — only that the published theorems do not supply one. The
honest statement is the named sorry `rational_start_membership_is_not_decided`.

**What IS decided, exactly (recomputed in the program over all 195 starts).**

* `195 starts: 30 planar, 165 spatial`. GMPS Thm 1.4 is a theorem of the **planar** problem. A
  nonplanar start (rank 3 of the six vectors) lies on no `X` of the planar theorem, for every
  `Theta*`. So **165 of the 195 starts are outside the GMPS regime by rank** — the one unconditional
  exclusion (`spatial_start_is_outside_the_planar_theorem`, and the rank count).
* `15 starts with one equal pair, none with more`: 317, 341, 431, 497, 626, 805, 829, 906, 1146,
  1211, 1558, 1664, 1749, 1783, 1917. Every start has at least two unequal pairs; the single equal
  pair is outside GMPS (section 4). So for these 15 starts the equal-mass route is the only one, and
  it is open.
* The 30 planar starts are the candidates for the planar theorem. Their float far bodies keep an
  unequal pair in the 15 listed in the program (`PLANAR_UNEQUAL_KEPT`); the rest stay undecided.

**The regime test decides no start.** `gmps_regime_test_is_monotone_in_theta_star` and
`gmps_regime_test_decides_no_start_without_theta_star`: the necessary condition `L0 TE >= Theta*(L0)`
is monotone in `Theta*`, and `Theta*` is any real, so a start is excluded only when `Theta*` exceeds
its own size `L0 TE`. No start is excluded for `Theta* = 1`. Since no numeric `Theta*` is printed
(section 2), the test decides no exact start. This is a5's Theorem A2 outcome, re-derived here as
arithmetic rather than as data.

**Negative result (the positive direction is empty).** The class of repository starts *proved* to lie
in `X` is empty: no start is shown on `X`, in `W^s(X)`, or outside `cl(X)` with a non-open
certificate. **Named sorry** `rational_start_membership_is_not_decided`. Nothing here decides a
rational start either way.

## 6. Part 4: Sigma_2 hardness, and what it does not say

c3 proves: *conditional on J1 to J6*, for every Sigma_2 set `A` there are total computable `g` and
starts `x_e = h(w^e, 0)` in `X` with `e in A iff M(x_e)`. So `{computable starts with M}` is
Sigma_2-hard as a promise problem. This is the recursion theory of c3 section 3, checked there in two
models; nothing here changes it. The file's part is the delimiter:

**Hardness does not reach rational starts.** The starts `x_e` are computable, in `X`, and **not
rational**: `h(w^e, 0)` is a point of a Cantor-type set with a computable but non-periodic symbol
sequence (c3 section 6, correction 3). So the reduction is silent about exact rational inputs; in
particular, Sigma_2-hardness on computable starts is **not** an impossibility proof for a rational
decision procedure. This is the correction the task asks for, and it is the named sorry
`sigma2_hardness_does_not_reach_rational_starts`. (Nothing new is needed mathematically; the statement
is the logical point, which c3 makes and this file records so it cannot be misquoted.)

The one unconditional topological fact (c3 section 5.2, uses only J1 and J3): inside `X ~ N^Z x T`,
`M` is the set of bounded-symbol points, which is meagre with dense complement. So `M` is not
continuous anywhere on `X`, and no open-in-`X` certificate exists at any point of `X`. This is the
"non-open certificate only" conclusion for fixed-pair M1.

## 7. Why this is "reduced" and not more

The three provable parts (`N3` locus, regime arithmetic, the start facts `30/165`, `15`) are shown.
The four that block the parent (effective `Theta*` with `C(i, j)`, `U`, `LS`, `J5`) are reading
tasks on GMPS sections 5, 7 and 9 to 12 that no leaf had done; this leaf *names the first missing
constant and the non-uniformity*, which is the precise open form of a-admission-r16. The equal-mass
estimate H6b is new mathematics. No part is closed, so no `strict_closed`. Closing the parent needs,
in order: (i) `C(i, j)` of Prop 4.2; (ii) `U` and `LS` from sections 5, 11, 9.2 with the constants;
(iii) H6b for `m0 = m1`; (iv) a rational-start test, which (i) to (iii) enable.

## 8. The open steps, collected (each a named sorry in the program)

| Sorry | Content | Needs |
| --- | --- | --- |
| `gmps_theorem_1_4_statement` | `X ~ N^Z x T`, `P^M` conjugate to the shift, `m0 != m1` | sections 6.2, 12.2-12.4 |
| `gmps_no_effective_theta_star` | extract `Theta*`; first non-effective constant `C(i, j)` of Prop 4.2 | sections 5, 7, 10-12 |
| `gmps_uniform_control_U` | pair pinned and nearest on all of `X`, uniformly | sections 5.2, 11, 9.2 |
| `gmps_symbol_size_LS` | increasing `r_-, r_+` from symbol to turn radius | section 11; `C^N` for fixed `N` only |
| `computable_conjugacy_J5` | `h` computable; weak box form `g(|u|, max symbol)` | effective GMPS, 12.2-12.4 |
| `equal_mass_second_order_splitting` | H6b for `m0 = m1` (with H6c reduced here) | new analysis; b4/b5 |
| `rational_start_membership_is_not_decided` | no `X`/`W^s(X)`/complement test for rational starts | follows from the four above |
| `sigma2_hardness_does_not_reach_rational_starts` | hardness is on non-rational computable points | c3; logical point |

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-effective-gmps-rational-membership.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-effective-gmps-rational-membership.chem.py
```

Both print, after the exact start line:

```
195 starts: 30 planar, 165 spatial; 15 with one equal pair, 0 with more.
... not finished (8 assertions, 18 theorems; resting 9 on sorry, 10 on assumptions)
```

`--sorries` lists the eight sorries above (the ninth "on sorry" is the assembling theorem). No
theorem is false. `general_theorem.chem.py` was not run; this file does not change it.
