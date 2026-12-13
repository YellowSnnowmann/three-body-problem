# b4-f-foundations-siegel-moser-fence

Group **f-foundations** (node F, the staying branch), residual **f-foundations-r14** of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1 (r11-r14: "dependency sorries ... `for_ever_fence`
(1)"). The obligation is the one named `sorry` **`a_twist_makes_fences`** in
[`three_bodies/for_ever_fence.chem.py`](../../three_bodies/for_ever_fence.chem.py) line 420, the
classical invariant-curve theorem that `a_third_near_the_middle_never_leaves` consumes.

**Status: proved-conditional.** The sorry is a cited theorem; it is not discharged, and
`strict_closed = false`. What this leaf adds over the earlier pass:

1. the elementary dictionary between the theorem's wording and the four numbers the fence
   program computes -- share of a turn, eigenvalue, trace, resonant shares -- is now
   **machine-checked** in [the companion program](b4-f-foundations-siegel-moser-fence.chem.py)
   (5 theorems), not left as a hand join;
2. a **precise obstruction**: exactly why the sorry cannot be discharged from anything the fence
   program computes, and what a computer-assisted discharge would instead need (section 5);
3. the **rigorous alternative** already in the repository: note 22 / `b2_barrier.py` proves an
   invariant curve for the start B2 with *no* KAM theorem at all, and this leaf pins the exact
   gap between that start and the four fence shapes (section 6).

No hypothesis is weakened, no bound widened, no case dropped. The residual is a citation with
side conditions, reduced (section 6) to a *finite* computer-assisted computation.

## 1. The claim, and the sorry it rests on

`for_ever_fence.chem.py` watches the two equal masses m at their nearest, from nearest to
nearest, and reads the return map of the third body M near the middle. `_turning` reads off
`trace`, `twist`, and three structural numbers; `_has_a_twist` requires `-2 < trace < 2`,
`trace` away from `-1` and `0`, `twist` away from `0`, and the three structural numbers
consistent with `0`. Then `a_third_near_the_middle_never_leaves` calls `a_twist_makes_fences`,
the sorry, to turn those numbers into closed invariant curves round the middle. Any start inside
one never leaves it.

## 2. The pinned theorem, and its hypotheses

**Theorem (Moser 1962; Siegel-Moser §31-34).** Let `U` be a neighbourhood of `0` in `R²` and
`F: U -> R²` a real-analytic diffeomorphism onto its image with `F(0) = 0`. Write `λ, λ̄` for the
eigenvalues of `DF(0)`. Assume

- **(H1) area.** `F` preserves area and is orientation-preserving (`det DF = +1`). For a return
  map of a fixed-energy Hamiltonian flow both hold.
- **(H2) elliptic.** `|λ| = 1` and `λ ∉ R`; equivalently `-2 < tr DF(0) < 2`.
- **(H3) non-resonant to order 4.** `λ^k ≠ 1` for `k = 1, 2, 3, 4`; equivalently
  `tr DF(0) ∉ {2, -2, -1, 0}`.
- **(H4) twist.** In the Birkhoff normal form `F(z) = z exp(2πi(ω + b₁|z|²)) + O(|z|⁴)`,
  `z ∈ C ≅ R²`, the first Birkhoff coefficient `b₁` is not `0`.

Then:

- **(C1) Diophantine curves.** For `C > 0`, `β > 0` there is `ε > 0` such that every rotation
  number `ω' = ω + b₁r² + ...` with `|ω' - ω| < ε` and `|ω' - p/q| >= C q^{-(2+β)}` for all
  `p/q ∈ Q` has a real-analytic `F`-invariant Jordan curve round `0`, on which `F` is
  analytically conjugate to the rotation by `2πω'`. The earlier pass, reading Moser (1962),
  records (C1) with exponent `5/2`: its condition (1.10) `|nω - 2πm| >= ε n^{-3/2}`, i.e.
  `|ω - 2πm/n| >= ε n^{-5/2}`; this pass did not reach that source, so that detail is quoted,
  not relied on.
- **(C2) curves in every disc.** Consequently, in every neighbourhood of `0` there are
  `F`-invariant closed curves round `0`; hence `0` is Lyapunov stable.

*Proof of (C2) from (C1).* By (H4), `b₁ ≠ 0`, so `r ↦ ω + b₁r²` sweeps a half-interval with `ω`
as endpoint; Diophantine numbers are dense, so for every `δ` some `r₀ ∈ (0, δ)` has a Diophantine
rotation number, and (C1) gives a curve near radius `r₀`. This is the same statement as the
sorry: the sorry's "no power 1, 2, 3, 4 equal to 1" is (H2)+(H3), its "first Birkhoff coefficient
other than 0" is (H4), and "curves in each neighbourhood" is (C2). The Diophantine side condition
is implicit and recovered by the density step. The sorry is therefore a correct *consequence* of
the theorem, not a weakening of it.

## 3. Sources, and what was read

| Source | Status |
| --- | --- |
| A. Chenciner, *Perturbing a planar rotation* / *From elliptic fixed points ...* | **read in part.** States Theorem 3 (Moser 1962): with `λ^q ≠ 1` for `q` from 1 to 4 the normal form is `z exp(2πi(ω + b₁|z|²))`, and circles with a Diophantine rotation close to `ω` give invariant curves; `b₁ ≠ 0` is what makes the angles differ. This is the statement used. |
| J. Moser, *On invariant curves of area-preserving mappings of an annulus*, Nachr. Akad. Wiss. Göttingen (1962) 1-20 | **not obtained here.** Note 30, section 2.3, records the same ("Siegel and Moser's book and Moser's paper of 1962 were **not obtained**"). The earlier pass claimed to have read a translation PDF; this pass could not reach that URL (TLS failure) and web search returned nothing, so nothing here rests on that claim. |
| C. L. Siegel and J. K. Moser, *Lectures on Celestial Mechanics* (1971), §31-34 | **located, body not read** (paywalled). §31 Area-Preserving Transformations p.220, §32 Existence of Invariant Curves p.225, §33 Proof of the Lemma p.235, §34 Application to the Stability Problem p.243. |
| J. Féjoz, *Introduction to KAM theory* | **read in part**: the Diophantine set `D_{γ,τ}` is non-empty iff `τ >= n-1`, and `∪_γ D_{γ,τ}` has full measure, hence is dense. |
| C. Simó, *Stability of degenerate fixed points ...*, Astérisque 98-99 (1982) | **read in part** (abstract, §1): the elliptic corollary of Moser's twist theorem; non-resonance `k <= 2p+2` and one of the first `p` Birkhoff coefficients nonzero. |
| M. R. Herman, Astérisque 144 (1986); D. Aharonov and U. Elias, ETDS 10 (1990) | **read in excerpt**: first Birkhoff invariant nonzero; eigenvalues not 3rd or 4th roots of unity. |

Nothing rests on a source that was only quoted. The statement rests on the read restatement
(Chenciner), whose agreement with the source the repository's own check (note 30.2.3) recorded,
and on the machine-checked dictionary below. The primary sources are marked not obtained.

## 4. The fence satisfies the hypotheses

The fence is `a_third_near_the_middle_never_leaves` for the four shapes `(M/m, e)`:
`(1/10, 3/4)`, `(1/10, 4/5)`, `(1/10, 9/10)`, `(1/1000, 1/2)`. The map is the return from
nearest to nearest of the third at fixed energy, in the `(x, v) = (h, h')` coordinates.

- **(H1) area, orientation.** `spread = ad - bc - 1` is consistent with `0` (so `det = 1`),
  and `slip = a - d` is consistent with `0`; both are checked by `_has_a_twist` against the
  program's certified interval arithmetic. The geometric fact -- the return map of a fixed-energy
  Hamiltonian flow preserves area -- is **joined by reading** to the Hamiltonian structure. Note
  22, section 2, gives a proof of exactness for this family (the primitive `p_r dr + p_h dh`, and
  `det DP = 1` by exterior differentiation); that is a stronger reading than a bare citation.
- **(H2) elliptic.** `_turning` computes the trace by a validated Taylor integration over one
  return; `_has_a_twist` requires `-2 < trace < 2`. The four certified intervals lie inside.
- **(H3) non-resonant.** `_has_a_twist` requires the trace interval to exclude `-1` and `0`;
  `-2 < trace < 2` excludes `2` and `-2`. The four intervals exclude all four. Section 4a makes
  the trace-resonance dictionary exact.
- **(H4) twist.** `_has_a_twist` requires the twist interval to exclude `0`. The four certified
  twist intervals are around `13.8-14.2`, bounded away from `0`.
- **Analyticity.** The Newton equations `_NEWTON` are rational with `d`, `r` bounded below on the
  fence region, so the return map is real-analytic there. **Joined by hand** (analytic dependence
  of ODE solutions on initial data).

### 4a. The dictionary, machine-checked

[The companion program](b4-f-foundations-siegel-moser-fence.chem.py) proves, with chemlean's
*exact* amplitudes (`turn(1/4)` is `i`, not a rounded root), the facts that carry (H2)+(H3)
(four bullets covering its five theorems):

- `turn(s) ** k == 1` exactly when `k s` is a whole number (checked for the shares of order up to
  4): so "no power 1, 2, 3, 4 equal to 1" is "`s` is not `0, 1/2, 1/3, 1/4` of a turn".
- the trace `turn(s) + turn(-s) = 2 cos(2πs)` is exactly `2, -2, -1, 0` at `s = 0, 1/2, 1/3, 1/4`:
  so "trace away from `2, -2, -1, 0`" is exactly the non-resonance asked for.
- `turn(s) + turn(-s) = turn(1 - s) + turn(s - 1)`: the trace cannot tell `s` from `1 - s`, so
  `{0, 1/2, 1/3, 1/4}` is a full set of resonant-share representatives (`2/3`, `3/4` repeat `1/3`,
  `1/4`).
- a share `p/12` coprime to `12` first returns to `1` at `k = 12`, not before: the finite content
  of "the only low-order resonances are those four".

This is what the earlier pass listed as hand join J5; it is now a checked theorem. It changes
nothing about the existence statement -- it only makes the *hypothesis* side exact.

Certified trace and twist, printed by `uv run chemlean three_bodies/for_ever_fence.chem.py`
(exact interval arithmetic on `Quantity`s, not float point values):

| M/m | e | trace | in (-2,2), not -1, 0 | twist |
| --- | --- | --- | --- | --- |
| 1/10 | 3/4 | 0.5486185074 ± 9.8e-12 | yes | 13.81375052 ± 2.7e-09 |
| 1/10 | 4/5 | 1.452012669 ± 2.5e-10 | yes | 13.85052352 ± 1.9e-09 |
| 1/10 | 9/10 | 1.003616947 ± 3.6e-10 | yes | 13.94847485 ± 9.1e-10 |
| 1/1000 | 1/2 | 1.946540723 ± 2.1e-11 | yes | 14.1909654 ± 2.8e-10 |

All four pass `_has_a_twist` and `_could_part`, so the fence is non-vacuous: the third *could*
leave and does not.

## 5. The precise obstruction

The sorry is an implication whose hypothesis is a *finite jet* and whose conclusion is not.

- The program computes exactly the right data: the jet of the return map at the fixed point to
  order 4 (trace and first Birkhoff coefficient `b₁`). (H1)-(H4) are the hypothesis of Moser's
  theorem, and section 4 checks them. So the data is not the obstruction.
- What is missing is the *proof of the implication* (H1)-(H4) `=>` (C2). The gap is not
  finitely many numbers: an analytic argument bridges it. The hypothesis is a *jet* at `0`; the
  conclusion is an existence statement about curves in a *neighbourhood*. Moser's proof is a
  small-divisor (KAM) Newton-type iteration with a Diophantine denominator estimate
  `Σ 1/|1 - e^{2πi k ω}|²`, not a finite algebraic identity in the jet. So the sorry is not
  decidable from the finitely many Taylor coefficients the fence program reads; only the theorem
  itself, or a machine-assisted analytic certificate, supplies it.
- The program's own outputs cannot feed a *computer-assisted* discharge either, and this is the
  sharp point. An a-posteriori KAM/Newton certificate (below) needs, for the specific map, a
  bound on the return map and its derivative over a **complex polydisc** round the curve, so that
  Cauchy's estimate bounds the tail of a Fourier series. `_first_orders` produces the opposite: it
  integrates the return with real interval boxes over real starts, and its Taylor remainder is a
  bound taken along the real angle. Its enclosure lives in the real `(x, v)` plane, never in a
  complex polydisc: nowhere in `for_ever_fence.chem.py` is the return map enclosed over a complex
  start. (The one piece of complex arithmetic there, `_turned`/`_turning`, is the fixed point's
  jet, not an enclosure over a polydisc of starts.) So the fence's data is real and local to the
  fixed point; a certificate is complex and holds on a neighbourhood. That is the gap.

Of the hand joins listed in section 8 (J1-J4 and J6; J5 is machine-checked), two are worth
naming beside the theorem:

- **J-density.** Diophantine (badly-approximable) numbers are dense; used to pass from (C1) to
  (C2). A standard real-analysis fact (Féjoz: `∪_γ D_{γ,τ}` has full measure). Not checkable here.
- **J-twist.** That the program's `twist` is the first Birkhoff coefficient `b₁` of the normal
  form. `_turning`'s docstring argues this from the third-order Birkhoff reduction; the program
  checks the structural zeros (`growth` = real part of the third-order coefficient ≈ 0). The
  identification itself is a hand join from the Birkhoff normal form.

## 6. The rigorous alternative, and the reduction

The sorry is *not the only route*. The repository already proves an invariant curve for a
specific start with **no KAM theorem at all**:

- **Note 22** ([notes/22-b2-barrier.md](../../three_bodies/notes/22-b2-barrier.md), **read**) and
  [`b2_barrier.py`](../../three_bodies/b2_barrier.py) give a computer-assisted argument for start
  B2: it bounds the return map P on complex polydiscs, bounds a trial curve's self-miss by
  `10^-22`, runs a **Newton iteration** on the space of analytic curves (sections 4-5: the
  contraction `e_new <= 7·10^7 e²/δ⁴ <= e/32`), and separates the inside by a torus in the energy
  surface (section 6). Note 22 states plainly: "The KAM paper cited there was not consulted for
  this argument. Its theorem and the old program's `sorry` are not premises here."
- This is the *rigorous alternative*: for a named start, the invariant curve is a finite,
  machine-assisted computation, not a citation. It rests on the Taylor integrator
  (`kam_b2_taylor.py`), Cauchy's estimate, and interval arithmetic -- checked by
  `b2_barrier.py --replay` and `test_b2_barrier.py`.

**Why it does not immediately cover the four shapes.** B2 is a *different* start. It has the third
moving (`h' = 1/2`, so `H = -22627/26250 ≈ -0.8620`), while a fence shape's fixed point is the
third *at rest* in the middle, with `H = -(1 + 8k)²(1 - e²)`, where `k = M/(2m)` is the
program's `k` (half the mass ratio; e.g. `-0.8575` for `(1/10, 3/4)`, where `M/m = 1/10` so
`k = 1/20`).
B2 is near, not equal to, shape `(1/10, 3/4)`. The named route
([`for_ever_fence_named.chem.py`](../../three_bodies/for_ever_fence_named.chem.py), third moving
at `1/10`) is a third distinct start, and *does* cite a KAM theorem
(`the_kam_theorem_of_figueras_haro_luque`, a sorry in
[`for_ever_fence_kam.chem.py`](../../three_bodies/for_ever_fence_kam.chem.py)).

**The reduction.** So the residual `f-foundations-r14` is now: *run note 22's Newton/Krawczyk
method on the return map of each of the four fence shapes.* The exact missing ingredient is a
Taylor model of that return map over complex discs, keyed to each shape's numbers -- the
`kam_b2_taylor.py` machinery, which is keyed to B2. This is a finite computation, not a deep
theorem; the earlier pass left the residual as a citation. `strict_closed` stays `false` because
that computation is not carried out here.

## 7. Checks run

```
uv run chemlean three_bodies/leaves/b4-f-foundations-siegel-moser-fence.chem.py
  -> share 0 of a turn: eigenvalue 1, trace 2
     share 1/2 of a turn: eigenvalue -1, trace -2
     share 1/3 of a turn: eigenvalue (-1/2) + i (0.8660254038...), trace -1
     share 1/4 of a turn: eigenvalue (0) + i (1), trace 0
  -> ok (5 theorems)

uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-siegel-moser-fence.chem.py
  -> ok (5 theorems); no gap listed (the program carries no sorry)

uv run chemlean three_bodies/for_ever_fence.chem.py
  -> the four trace/twist lines of the table above
  -> not finished (10 theorems; resting 2 on sorry, 4 on assumptions); no theorem false

uv run chemlean --sorries three_bodies/for_ever_fence.chem.py
  -> line 420: theorem 'a_twist_makes_fences'
       to show: known: C. L. Siegel and J. K. Moser, ...
       waiting for it: theorem 'a_third_near_the_middle_never_leaves'
```

The one sorry is the external theorem pinned in section 2; the program's dictionary carries none.
`for_ever_fence_named.chem.py` is the independent named route: its one cited sorry is the
Figueras-Haro-Luque theorem of `for_ever_fence_kam.chem.py`, and it does not rest on the Moser
sorry (it calls none of `for_ever_fence`'s theorems that reach `a_twist_makes_fences`).

## 8. Joins and hand joins

- **J1 (area).** The return map of a fixed-energy Hamiltonian flow preserves area; cited to the
  Hamiltonian structure and, more strongly, note 22 section 2's exactness proof. Hand.
- **J2 (analyticity).** The return map of the analytic Newton field is analytic on the fence
  region. Hand (standard ODE).
- **J3 (structural zeros).** `slip = a - d = 0` (reversibility), `spread = det - 1 = 0` (area),
  `growth = 0` (area preservation kills the radial normal-form part). Hand; the program checks the
  computed intervals contain `0`.
- **J4 (density).** Diophantine numbers are dense. Hand, from Féjoz.
- **J5 (dictionary).** Now **machine-checked** in the companion program, not a hand join.
- **J6 (twist identity).** The program's `twist` is the first Birkhoff coefficient. Hand.

## 9. What changes for f-foundations-r14

- The hypothesis side of the pin is now exact and checked (section 4a); the primary sources are
  honestly marked not obtained, correcting the earlier pass's "read" claim, which nothing rested
  on in any case.
- The obstruction is now precise (section 5): no check of the fixed point's Taylor coefficients
  alone can discharge the sorry, and the fence program's real-angle data cannot feed a complex
  certificate.
- The residual is *reduced to a finite computation* (section 6), with the KAM-free route of note
  22 named as the alternative. It remains a residual: `strict_closed = false`.
