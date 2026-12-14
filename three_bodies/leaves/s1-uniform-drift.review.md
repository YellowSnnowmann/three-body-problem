# Review: s1-uniform-drift (DR over one excursion)

Independent, adversarial review of `s1-uniform-drift.md` and `s1-uniform-drift.chem.py`.
Reviewed against both DR consumers: `s1-escape-and-return-endpoint-hypotheses.md` and
`b4-s1-excursions-parent-assembly.md` (which itself cites the older DR leaf
`r2-g1-drift-bootstrap-nohit`).

**Soundness verdict: the DR theorem is mathematically sound, conditional on J1-J5.
No counterexample found.**
**strict_closed: false.** It is `proved-conditional`, exactly as the file says. chemlean
checks only 10 scalar identities/inequalities. No vector, integral, bootstrap, or
element-construction step is encoded. J3 in turn rests on
`s1-tidal-force-and-potential-bounds-general`, whose program still has the named `sorry`
`taylor_remainder_and_segment_steps`.

## Checks run fresh

- `uv run chemlean three_bodies/leaves/s1-uniform-drift.chem.py`
  -> `ok (10 theorems; resting 9 on assumptions)`. Matches the 10 `@theorem`s in the file.
- `uv run chemlean --sorries ...` -> `ok`, no `sorry`.
- `uv run ruff check` -> clean; `uv run ruff format --check` -> already formatted.
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`
  -> still only `what_is_left_is_open` at line 328.

The claim "no `sorry`, no theorem asserting vectors or integrals" is accurate.

## What I verified myself, not trusting the author

1. **Exponent 3/2 and the radial-clock cancellation.** Re-derived §4.
   `d(v^2/2)=R'' dR`, `R''<=-mt/(2R^2)` gives `v^2>=mt(1/R-1/B)` on each monotone leg
   (both signs of `v`, and with the angular-momentum term folded into `Lambda>=1/2`).
   Then `int R^-3 dt <= mt^-1/2 B^-3/2 int_{S/B}^1 x^-5/2 (1-x)^-1/2 dx`. The Beta bound
   `<=9(S/B)^-3/2` cancels `B^-3/2` exactly, leaving `9 S^-3/2/sqrt(mt)` per leg and
   `c3=18/sqrt(mt)`. I checked the Beta bound numerically (ratio to `9 x0^-3/2` is about
   0.1 for `x0` in {0.01,...0.9}); the piecewise split at `x=1/2` also checks out.
   Conclusion: exponent `3/2`, independent of `B`, duration, and v0. Correct.
2. **Constants.** All of `K_eps=32 m3 a_hi sqrt(2kappa/r_min)`, `K_s=64 m3 a_hi^2`,
   `K_h=48 mt a_hi^2`, `C_a`, `C_s`, `S_geo`, `D*`, `S*` re-derive from `J3` and from
   `|u|<=sqrt(2kappa/r_min)`, `|u|^2=kappa(2/r-1/a)`. Each `D*` entry delivers exactly the
   bound §5 needs: `C_a S^-3/2<=min(alpha/2,a_lo/9)`, spin change `<=sqrt(kappa a_lo eta)/20`,
   `h` change `<=h_max/2`. The scalar checks encode the load-bearing ones
   (`axis_drift_bound`, `radial_acceleration_sign`, `spin_and_axis_factor`,
   `eccentricity_closure_factor`, `eccentricity_cap_from_square_bound`,
   `margin_loss_coefficient`, `loss_below_quarter_margin`).
3. **Lambda>=1/2.** `48/196 < 1/4` and `4h_max^2/(mt S)<=1/4` from `S>=14a_hi` and
   `mtS>=16h_max^2`. Correct; `14` is chosen tightly (48/196 = 0.2449).
4. **Partial legs, unbounded leg, re-entry.**
   - Every prefix: outward leg `<=9 S^-3/2/sqrt(mt)`, outward+partial-inward `<=18`.
     So the *same* `c3` bounds every `[t0,t]`, not only the full excursion. This is what the
     consumer's "same bounds on every prefix" needs. Correct.
   - `B=infinity`: `int_S^inf R^-5/2 dR=(2/3)S^-3/2<=9 S^-3/2`. Obtained from
     `v^2>=mt/R`, valid because no-return forces no turn and `R>=S` throughout.
   - Re-entry: estimates close by continuity at `R=S`. The case `v0=0` is correctly called
     empty (radial concavity moves `R` below `S` immediately); vacuous.
5. **Bootstrap / first failure.** At launch the box is strict in `a,e,h` (`e0<=1-eta`,
   `a0 in [a_lo+alpha,a_hi-alpha]`, `|h0|<=h_max`), and `R>=S` is tight only at `t0`
   (`v0>0` gives immediate slack). §5 maps the weak box to strictly stronger element bounds,
   giving openness; gaps and velocities are bounded, so J5 keeps the maximal solution alive.
   Sound.
6. **Nearest pair and inner clearance.** `r<2a_hi`, other gaps `>=R-r>=R-2a_hi>=12a_hi`,
   `R>=14a_hi`, so `r<R/2` and the pair stays strictly nearest. DR's `e<=1-eta/2` gives
   `r>=a(1-e)>=a_lo eta/2=2r_min>0`. This is a positive inner gap but **not** `r>=d`; the
   `d`-floor is the separate `J`-margin argument, and the file says so correctly.
7. **Launch-radius uniformity.** `C_a,C_s,K_h,c3` contain no `S`, `v0`, `B`, outer energy,
   duration, or trip index. `S*` depends only on fixed masses and launch data (`alpha`,
   `a_lo`, `a_hi`, `eta`, `h_max`). Uniformity claim holds.
8. **No averaging and no inner-revolution cap.** `T` is bounded pointwise by `16 m3 r/R^3`,
   so `eps',s',h'` are bounded by `const/R^3` with no inner phase entering. Only the outer
   integral `int R^-3 dt` remains, and it is the radial-clock bound above. So the open
   averaging leaf, its `S^(-5/2)` statement, and H3/Corollary C are genuinely not
   dependencies. The `3/2` here is the total spin/energy change, not an averaged remainder.
   The file correctly does not claim `5/2`.

## Exact remaining joins (not program-checked)

- **J1** Newton and vector identities in Jacobi variables plus FTC on them
  (`eps'=u.T`, `s'=q x T`, `h'=Y x U`, `R''=|h|^2/R^3-mt/R^2+N.U`, `Lambda` factorisation).
- **J2** osculating Kepler facts: `eps=-kappa/(2a)`, `|s|^2=kappa a(1-e^2)`,
  `a(1-e)<=r<=a(1+e)`, `|u|^2=kappa(2/r-1/a)`. Textbook, not looked up.
- **J3** tidal estimate `|T|<=16 m3 r/R^3`, `|U|<=12 mt r^2/R^4` at `theta=1/2`.
  Re-derivable from `s1-tidal-force-and-potential-bounds-general`, but that leaf itself is
  not strict (named `sorry` `taylor_remainder_and_segment_steps`).
- **J4** scalar real analysis: integration/monotonicity/change of variables on a monotone
  leg and the Beta antiderivative. Verified numerically here, not by chemlean.
- **J5** ODE continuation (first-failure / maximal-solution argument).
- The chemlean program checks only scalar algebra. It does not link the scalar unknowns to
  the physical `a,e,s,h` of the motion; that instantiation join is by reading.

## Consumer-side joins / corrections found (these are not defects in DR itself)

1. **`b4-s1-excursions-parent-assembly` (A1) shrink factor is off by two.** DR needs the
   launch in `[a_lo+alpha,a_hi-alpha]` and returns drift `<=alpha/2`. The assembly's (A1)
   shrinks by `da` and claims drift `<=da`; to invoke this theorem one needs `alpha = 2 da`
   (fixed `alpha`, larger shrink) or a restated theorem. As written, a launch admitted with
   only `da` of shrink may sit in `[a_lo+da, a_lo+alpha)`, outside the theorem's hypothesis.
   Fix the assembly, or restate DR with conclusion `<=alpha`; the theorem itself is consistent.
2. **Re-entry eccentricity.** DR gives `e<=1-eta/2` on the excursion. The assembly's (A1)
   requires `e<=1-eta` at a launch, so `e(t1)<=1-eta/2` does *not* re-admit with the same
   `eta` (it is weaker). Re-admission needs a fresh `eta'=eta/2`, or the S2 fresh-launch
   data that §8 already declares open. State this explicitly in the assembly.
3. **The assembly's `S_0` does not contain this leaf's `S*`.** It uses the older
   `C_L=320 s_max+1` from `r2-g1-drift-pointwise-from-integrals`. This DR leaf has its own
   (cruder) `C_a,C_s,K_h` and hence its own `S*=max(S_geo,(D*)^(2/3))`, which also enforces
   `S>=14a_hi` and `mtS>=16h_max^2` (nearest pair + `Lambda>=1/2`). Any consumer that uses
   this leaf must put its `S*` into `S_0`; the assembly's own `max(S*,4a_hi,2a_hi+d,...)`
   must not be read as already covering this proof's `S*`.
4. **Endpoint leaf.** This DR is stronger than what `s1-escape` assumed: it no longer needs
   NOHIT (`r>d`) up front, since it bootstraps a positive inner gap. That removes the
   endpoint's "DR read under NOHIT" join. The endpoint's TAIL (final-leg integrability) and
   the `J_infty=0` equality case remain outside DR and are still open there.
5. **Wording, §4.** "For a prefix ending before a turn, use its final radius in place of `B`"
   is imprecise: `v` is not zero at a prefix's final radius, so substituting `R_f` for `B`
   is not literally the same inequality. The bound still holds because a prefix integral is
   at most the full-leg integral computed with the true turn `B`. Correct the sentence so no
   consumer instantiates `B=R_f`.

## Bottom line

The hand mathematics closes the DR bottleneck at `gamma=3/2`, uniformly in turn radius,
launch speed, and outer energy, with explicit constants that re-derive. It is **not strict**:
J1-J5 are hand joins (J3 via a leaf with a named `sorry`), and chemlean checks only scalar
algebra. S1 remains `math-open` for the reasons in `s1-strict-assembly.md` (grazing band,
TAIL, P2/P3 equality, and these strict joins), and the two consumer interfaces above need
the small corrections listed before the assembly can cite this leaf as its DR.
