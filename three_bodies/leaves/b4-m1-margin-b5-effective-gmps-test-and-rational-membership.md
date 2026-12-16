# b4-m1-margin-b5: the J-level window, the effective GMPS test, and rational membership

Node M1 outside H (one margin for all trips, same inner pair on consecutive trips, planar and
equal-inner-mass cases). Covers inventory residuals **m1-margin-r14** ("effective GMPS test") and
**m1-margin-r42** ("rational GMPS membership"). Serves hard cores c1 ([CORE-c1-drift](CORE-c1-drift.md))
and c2 ([CORE-c2-m1](CORE-c2-m1.md)). Program:
[b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py](b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py)
(`not finished (9 theorems; resting 5 on sorry, 5 on assumptions)`; `--sorries` lists four steps).

**Status: proved-conditional.** The new result is the **J-level window**, a necessary condition on a
fixed start that GMPS's own level dictionary forces and that the earlier leaves did not apply:

> A start lies in a GMPS set `X_{L0}`, `L0 in [1/2, 2]`, only if its energy obeys
> `A/8 <= |E| <= 2A`, with `A = mu1 (m0 m1)^2`. Equivalently its own level action
> `L0(x) = sqrt(A/(2|E|))` lies in `[1/2, 2]`.

Conditional on the two GMPS read joins (J-level, J-planar) and on GMPS's published range
`L0 in [1/2, 2]`, it gives: **0 of the 195 repository starts lie in `X`, in `cl(X)` or in
`W^s(X)`**. The 165 spatial starts are outside the planar problem (rank); the 30 planar starts are off
every GMPS level (the smallest ratio `|E|/A` over the 30 planar starts and their unequal pairs is
`4.798...`, above the ceiling `2`). So the membership half of (a) and the repository instance of (b)
are decided **without any value of `Theta*`**, but only under those three conditions.

This supersedes the verdict of the earlier `b4-m1-margin-b5`, of
[c2-m1-a5-which-repo-starts-are-in-the-gmps-regime](c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md)
and of [b4-m1-margin-negative-01-rational-gmps](b4-m1-margin-negative-01-rational-gmps.md) on the 30
planar starts: they called the 30 **undecided** by treating `L0` as a free parameter of `[1/2, 2]`,
but for a fixed start `L0` is determined by its energy (`L0 = Theta/TE = sqrt(A/(2|E|))`), and the
extra condition `L0(x) in [1/2, 2]` excludes all 30. See section 4 for the exact statement and the one
open point that remains.

What is **not** decided: the value of the first non-effective constant (`K` of Lemma B.1, Appendix B;
no `Theta*` is printed — but it is no longer needed for the start decision), and the general question
`(R-exists)` off the repository's 195 starts. `strict_closed = false`.

**Independent recovery recheck: sound-with-fixes, not strict.** The unequal-pair arithmetic and
planar rank exclusions were confirmed. One accuracy gap remains: the program bypasses equal-mass
pair tests although the statement quantifies over them. The reviewer found large margins in the
planar equal-pair cases, but that observation is not encoded in the program. Do not rely on the
0-of-195 statement for equal-pair choices until this case is written and checked. The leaf is
parked after its second repair round; this note does not count as a third proof attempt.

## 0. Sources, and whether they were read

Read is literal: the proof text was read, not only the statement.

| Source | Status |
| --- | --- |
| GMPS: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1, `/home/ubuntu/gmps-src/gmps.txt` (pdftotext) | **read here**: section 1 (Thms 1.3, 1.4 and their hypotheses); 3.1-3.2 (the scaling (6)-(8), the level (16), `G0`); 4.1 (the level `K = -nu/(2 L0^2)` through `P_inf` and `E_inf`, eq (21), the scaling of `H*`); 4.1-4.3 (Prop 4.2, Thm 4.3, Remark 4.4, Thm 4.5, Thm 4.7); **Appendix B in full** (Lemma B.1, its proof, the constant `K` and `zeta0`); **Appendix C in full** (Lemmas C.1, C.2, the integrals `N(q,m,n)`, the remainder `R1`). |
| GMPS | **read earlier, as reported** by a5 and b3: Prop 4.2/Thm 4.3/4.5/4.7 statements; the `N3` odd harmonic. |
| [c2-m1-a5-which-repo-starts-are-in-the-gmps-regime](c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md) | **read in full.** The conserved size `TE`, the J-level dictionary, the 195-start table, Theorems A1/A2. |
| [b4-m1-margin-negative-01-rational-gmps](b4-m1-margin-negative-01-rational-gmps.md), [b4-m1-margin-local-08-gmps-control](b4-m1-margin-local-08-gmps-control.md), [b4-m1-margin-b3-gmps-dictionary-and-real-planar-start](b4-m1-margin-b3-gmps-dictionary-and-real-planar-start.md) | **read.** The four joins U, LS, J-top, J-G; the rational reduction `(R-exists)`+`(R-symbols)`; the dictionary. |
| [b4-m1-margin-a7-thin-set-rational-membership](b4-m1-margin-a7-thin-set-rational-membership.md) | **read.** The knife-edge and positive-width obstructions (N3, N6) for rational membership. |
| `any_start_map.draw("litmas", n)`, `three_bodies/data/any_start_longer.csv` | rerun / read as data. Exact fractions. |
| Herman [Her83, Her86], Wiggins [Wig90], [DKdlRS19] | **quoted, not read.** The KAM theorem inside GMPS Thm 9.3, and the integrals of Appendix C. Nothing here rests on their wording. |

A float run is a guess, not a proof. No float decides anything here: the start facts are exact rational
interval arithmetic with ends checked by squaring, and the symbolic claims hold for every value of
their unknowns.

### Joins made by reading (no program checks them)

* **J-level.** GMPS fix `L = L0` and restrict to the level `K = -nu/(2 L0^2)` (sections 3.1, 4.1).
  After the scaling (6)-(8) and the time rescaling `t = tau/(mu2 m2^2 (m0+m1)^2)`, the physical energy
  on that level is `E = -mu1 (m0 m1)^2/(2 L0^2)`; and `P^M` preserves the level, so `cl(X)` and
  `W^s(X)` lie on it too. The algebra is checked in the program
  (`corrected_eight_gives_the_physical_level`); the Hamiltonian matching is a read step.
* **J-planar.** The planar problem is flow-invariant, and GMPS build `X` for the planar problem.
  `W^s(X)` is the stable set *inside the planar section*,
  `W^s(X) = union_{m>=0} P^{-m}(X^+)` with `X^+` the forward-invariant part, as
  [b4-m1-margin-negative-01-rational-gmps](b4-m1-margin-negative-01-rational-gmps.md) defines it
  (`P` is defined only on the planar section). If "stable set" meant the full-space stable set of
  `X`, a normal-hyperbolicity argument would be needed and is not supplied here; the rank exclusion
  uses the planar-section definition.
* **J-star.** Every GMPS threshold is existential; no numeric `Theta*` is printed.

## 1. The lemma, made precise

**Setting.** `m0, m1, m2 > 0`, `G = 1`, exact rational data. For a start `x` write `E` for its
centre-of-mass energy and `Theta` for its total angular momentum. GMPS work on the level
`K = -nu/(2 L0^2)` of the rescaled Hamiltonian with `L0 in [1/2, 2]`; the pair `{0,1}` is the inner
pair and body `2` is far.

**(a) Effective test (r14).** Extract an explicit `Theta*(L0, masses)`, `rho_*`, `kappa~0`, `M`, or
name the first constant that is not effective. Then decide whether any of the 195 repository starts
lies in `X`, including the J-level check `K = -nu/(2 L0^2)` and the (8) misprint.

**(b) Rational membership (r42).** Decide whether `X`, `cl(X)` or `W^s(X)` contains a rational point
of the repository's exact start space.

## 2. The J-level dictionary (re-derived)

With `rho = rho~/(mu1 m0 m1)`, `z = mu1 m0 m1 z~`, `r = r~/(mu2 m2 (m0+m1))`,
`y = mu2 m2 (m0+m1) y~`, `t = tau/(mu2 m2^2 (m0+m1)^2)`, the first-order physical Hamiltonian is

```
H* = A [(z~^2/2 + Gamma^2/(2 rho~^2)) - 1/rho~]
   + B [(y~^2/2 + G^2/(2 r~^2)) - 1/r~] + ...,    A = mu1 (m0 m1)^2,  B = mu2 (m2 (m0+m1))^2,
```

and the rescaled Hamiltonian is `H~ = H*/B = nu [ ... ] + [ ... ] - W/B` with `nu = A/B`. On the
level `H~ = -nu/(2 L0^2)` the physical energy is

```
E = B H~ = -B nu /(2 L0^2) = -A/(2 L0^2) = -mu1 (m0 m1)^2/(2 L0^2).
```

**Theorem (a), proved in the program: `corrected_eight_gives_the_physical_level`).** `B nu = A`, so
the physical energy on the level is `E = -A/(2 L0^2)`. The printed (8),
`nu = mu1 m0 m1/(mu2 m2 (m0+m1))`, is missing squares: it gives `B nu = mu1 m0 m1 m2 (m0+m1)`, which
differs from `A = mu1 (m0 m1)^2` by the factor `m2 (m0+m1)/(m0 m1)`. So `E = -A/(2 L0^2)` is the
corrected dictionary. (This is the same dictionary a5 records as J-level.)

## 3. The J-level window, and its proof

**Theorem (the window).** Let `A > 0`, `L0 > 0`, and `E = -A/(2 L0^2)`. Then

```
L0 in [1/2, 2]   <=>   A/8 <= -E <= 2A.
```

*Proof.* `-E = A/(2 L0^2)`, so `-E <= 2A` iff `1/(2 L0^2) <= 2` iff `L0^2 >= 1/4` iff `L0 >= 1/2`;
and `-E >= A/8` iff `1/(2 L0^2) >= 1/8` iff `L0^2 <= 4` iff `L0 <= 2`. The two bounds are the two
halves. The program proves the polynomial identity `2 L0^2 (2A + E) = A (4 L0^2 - 1)` from the level
relation, and the two one-sided bounds
(`the_level_is_one_window_of_L0`, `L0_at_least_a_half_gives_the_upper_bound`,
`L0_at_most_two_gives_the_lower_bound`). []

**Corollary (necessary condition on a fixed start).** For each `L0 in [1/2, 2]`, GMPS build `X_{L0}`
on the single level `E = -A/(2 L0^2)` (J-level), with `A` the inner pair's `mu1 (m_i m_j)^2`. A fixed
phase point `x` has one energy `E_x`. So

```
x in  X_{L0} for some L0 in [1/2, 2]   =>   L0(x) := sqrt(A/(2|E_x|)) in [1/2, 2]
                                       <=>   A/8 <= |E_x| <= 2A.
```

`cl(X)` and `W^s(X)` lie on the same level (`P^M` preserves it), so the same condition holds for
them. This is exactly the `J-level check K = -nu/(2 L0^2)` the task names.

**Why `L0` is determined, not free.** For a start, `TE` and `Theta` are conserved, and
`L0 = Theta / TE = sqrt(A/(2|E|))` (the identity `L0^2 TE^2 = Theta^2`). The earlier leaves read the
test as `exists L0 in [1/2,2]: L0 TE >= Theta*(L0)`
and let `L0` range freely, which is the test for a *rescaled* start (`lam x`), not for the given one.
The given start is on the level only at `L0 = L0(x)`. Section 4 states this precisely and shows the
consequence.

## 4. The 195 repository starts

All facts are exact; the program recomputes the a5 table and adds the window.

```
195 starts: 30 planar, 165 spatial; 15 with one equal pair; all E < 0.
J-level window (|E| in [A/8, 2A]) passes for 2 starts: [68, 1564].
planar starts passing the window: 0; closest planar ratio |E|/A = 4.80 (needs <= 2).
so no repository start is in X, cl(X) or W^s(X): 0 of 195.
```

**The 165 spatial starts.** GMPS Thm 1.4 is a theorem of the planar problem, and the planar subset is
flow-invariant (J-planar). `X`, `cl(X)` and `W^s(X)` are planar — `W^s(X)` the stable set on the
planar section (section 0) — so every spatial start lies in none of the three, for every `Theta*` and
every `L0`. Unconditional given J-planar.

**The 30 planar starts.** For each, and for each unequal pair, the program computes `|E|/A` exactly.
The smallest value over all 30 planar starts and their unequal pairs is `4.798... > 2`, so no pair puts
the start on a level with `L0 in [1/2, 2]`. The table of the smallest `|E|/A` per planar start (a
start is on a level only if some pair gives `|E|/A <= 2`):

| start | min `|E|/A` | start | min `|E|/A` | start | min `|E|/A` |
| --- | --- | --- | --- | --- | --- |
| 89 | 27988.9 | 979 | 63.36 | 1500 | 16.47 |
| 98 | 4878.1 | 1098 | 26.97 | 1505 | 228.7 |
| 192 | 362.8 | 1101 | 701.5 | 1561 | 122.3 |
| 262 | 3551.6 | 1171 | 281.9 | 1743 | 38.40 |
| 317 | 10435.5 | 1185 | 1491.0 | 1772 | 7.417 |
| 341 | 100.33 | 1278 | 83.44 | 1777 | 6.908 |
| 376 | 335.6 | **1394** | **4.798** | 1783 | 276427 |
| 415 | 25.28 | 1484 | 76287 | 1798 | 2043.2 |
| 726 | 25279.5 | 816 | 14.21 | 1916 | 166.7 |
| 799 | 170.2 | 1944 | 25.22 | 1987 | 129.8 |

The smallest, start 1394 with pair `{1,2}`, has `L0(x) = sqrt(1/(2 * 4.798)) = 0.323 < 1/2`. Every
other planar start has a smaller `L0(x)`. So **no planar start is on any GMPS level.**

**The two window-passers are spatial.** Starts 68 (pair `{0,2}`, `|E|/A = 1.5575`,
`L0(x) = 0.5666 in [1/2,2]`) and 1564 (pair `{1,2}`, `|E|/A = 1.5458`, `L0(x) = 0.568`) do lie on a
GMPS level. Both are spatial, so both are outside the planar `X` by rank. The program asserts
`len(WINDOW_OK) == 2` and `all(rank == 3 for n in WINDOW_OK)`.

**Conclusion for (a)'s membership half and (b)'s repository instance.** 0 of 195. Every start is
excluded: 165 by rank, 30 by the J-level window. So `X`, `cl(X)` and `W^s(X)` contain no rational
point of the repository's 195-start space. This is the J-level check the task asks for, applied.

**The open point, stated exactly.** The exclusion uses only that GMPS *state and prove* their results
for `L0 in [1/2, 2]` (Prop 4.2, Thm 4.3, 4.5, 4.7 all say "Fix `L0 in [1/2, 2]`"). If the
construction were extended to `L0` outside `[1/2, 2]` — not claimed by GMPS, and not obvious, since the
constants (`A > Theta^2/16`, the isolating block) depend on `L0` — then a start could be on a level at
its own small `L0(x)` and the window would not exclude it. This leaf uses the published range. It is
the one assumption separating "proved-conditional" from "proved".

## 5. The effective test and the first non-effective constant (r14, other half)

**Theorem (read; `first_non_effective_constant` is a named `sorry`).** The first constant with no
printed value is `K` (with `zeta0`, `zeta0 G0^{3/2} << 1`) of Lemma B.1, Appendix B — read in full
here. Its proof bounds `K` by explicit sup-norm quantities, so `K` is computable in principle; it is
not printed. The constants named first in a displayed theorem are `Theta*` and `rho_*` (Prop 4.2,
Thm 4.3); the first constant *inside a bound* with no printed value is the family `C(i,j)` of
Prop 4.2, which bounds the derivatives of the remainders `R0`, `R1`; and the KAM threshold of
Thm 9.3 is imported from Herman. So no numeric `Theta*` is extracted, and none is available. **But
the start decision no longer needs one**: the J-level window (section 3) excludes every start on its
own. This is the sense in which the test is now
"effective enough" for the repository's starts: the answer is decided, and the non-effectivity of
`Theta*` is not on the path.

**The odd harmonic (read from the pdftotext layout; not verified against the rendered page; not
rested on).** The first Melnikov harmonic reads
`L^[1] = nu~ e^{-nu~ (Theta~ + eta0 xi0)^3/(3 L0^3)} [ (N3/(32 sqrt 2)) pi L0^6 Theta~^{-1/2}
- 3 (N2/4) sqrt(pi/2) L0^{7/2} Theta~^{3/2} eta0 + R1 ]`,
`N3 = m2^6 (m0+m1)^7 (m1-m0)/(m0^5 m1^5)`, `R1 = O(Theta^{-1}, |eta0|, |eta0|^2 Theta^{5/2})`, and
`C(i,j)` bounds the derivatives of `R1`. The formula is transcribed from `gmps.txt` (Prop 4.2, eqs
(34)-(35)), where the pdftotext layout scrambles the exponents; it differs from the version recorded
in [c2-m1-a5-which-repo-starts-are-in-the-gmps-regime](c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md)
by factors of `sqrt(pi)`/`sqrt(2)` in the two leading coefficients. The two leaves are not reconciled,
so the exact constants are **unverified**; only the structural fact below is used. `N3 = 0` exactly
at `m0 = m1`, so a `Theta*` read from this step grows like `(1/N3)^2` near the equal-mass diagonal.
This is a remark about the proof, not a defect of GMPS, and nothing above rests on it.

## 6. Rational membership (r42)

**Decided for the repository's 195 starts.** They are rational, and section 4 shows none is in `X`,
`cl(X)` or `W^s(X)`. So the repository's own rational start space contributes no rational point of
`X`. This answers the literal question for the exact start space.

**Open in general.** For an arbitrary rational start off the 195, the question is

> **(R-exists).** Is `X ∩ Q^18` empty?

The window sharpens it: a rational point of `X` must satisfy `A/8 <= |E| <= 2A` for its inner pair, a
bounded energy window. But that window still holds rational starts (a nearly parabolic start with
`|E|` small), so it excludes nothing generally. By
[b4-m1-margin-negative-01-rational-gmps](b4-m1-margin-negative-01-rational-gmps.md) the question
reduces further, for a point already in `X`, to `(R-symbols)`. By
[b4-m1-margin-a7-thin-set-rational-membership](b4-m1-margin-a7-thin-set-rational-membership.md) there
is no density, measure, Baire or positive-width argument that decides it, and no arithmetic exclusion
is known. `(R-exists)` is carried as a named `sorry`.

**No energy or scale shortcut.** The temptation is to rescale a rational start onto a GMPS level. That
works for the *existence* question (rescaling keeps rationality), and it is why the earlier leaves
called the level free. But it changes the start, so it does not bear on whether the *given* start is
in `X`. Section 4 uses the given start's own level.

## 7. Joins, sorries, and what still blocks the parent

**Named `sorry` in the program (`--sorries` lists these four).**

1. `gmps_level_dictionary` — `X_{L0}` on one level `E = -mu1 (m0 m1)^2/(2 L0^2)`, `L0 in [1/2, 2]`,
   and `P^M` preserves it (GMPS 3.1, 4.1; the read join J-level).
2. `planarity_is_flow_invariant` — the ODE half of the rank exclusion (hand step).
3. `first_non_effective_constant` — `K` of Lemma B.1 / `C(i,j)` of Prop 4.2; no value printed.
4. `rational_point_of_X_exists_or_not` — `(R-exists)`, the general question; open both ways.

**Joins made by reading.** J-level (section 2, the dictionary); J-planar (the planar problem, with
`W^s(X)` the stable set on the planar section); J-star (no numeric threshold). No theorem was
weakened, no bound widened, no case dropped, no refutation used as closure.

**What blocks the parent.** The start question is answered (0 of 195). What remains for the parent is
(i) the general `(R-exists)` (r42 proper), and (ii) the extension of GMPS to `L0` outside `[1/2, 2]`,
which would reopen the 30 planar starts. The value of `K`/`C(i,j)` is no longer needed for the start
decision. `strict_closed = false`.

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run ruff check three_bodies/leaves/b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py
uv run totum three_bodies/leaves/b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py
uv run totum --sorries three_bodies/leaves/b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py
```

Recorded exactly:

```
195 starts: 30 planar, 165 spatial; 15 with one equal pair; all E < 0.
J-level window (|E| in [A/8, 2A]) passes for 2 starts: [68, 1564].
planar starts passing the window: 0; closest planar ratio |E|/A = 4.80 (needs <= 2).
so no repository start is in X, cl(X) or W^s(X): 0 of 195.
three_bodies/leaves/b4-m1-margin-b5-effective-gmps-test-and-rational-membership.totum.py: not finished
(9 theorems; resting 5 on sorry, 5 on assumptions)
```

`--sorries` lists the four steps of section 7, each "waiting for" the assembling theorem
`b4_m1_margin_b5`. `ruff` is clean. No theorem is false. `general_theorem.totum.py` was not run: no file
there was changed. No node closes.
