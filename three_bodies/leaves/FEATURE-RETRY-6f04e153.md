# Feature retry at chemlean 6f04e153

Date: 2026-12-14. Run `wf_d78bdf41-092`. Every target had an author attempt and an independent
review with fresh `chemlean`, `--sorries` and `--proofs` runs. No result here is promoted to strict
pending the follow-up repair PR for chemlean #123--#128. No hand proof counts.

## Verdict: zero newly closed children

| Child | Actual blocker after the retry |
| --- | --- |
| `h323-diagonal-neighborhood` | Taylor/MVT accepts polynomials, not `sin` or symbolic `pi`; the universal sine chord remains open. |
| `h15-traverse-selection` | `hits` needs a fixed positive rise below the level. The original hypotheses give only a two-sided rate cap, and general IVT/first-last crossing is absent. |
| `h313-traverse-extraction` | The same first-hit/rise mismatch remains; no continuous-function IVT rule discharges the original claim. |
| `m0-dichotomy-last-trip` | The universal Rolle/concavity and last-trip statements remain outside polynomial Taylor and fixed-rise `hits`. |
| `s1-tidal-force-and-potential-bounds-general` | The needed scalar inequality is derived from a non-polynomial vector inverse-distance function; no scalar sorry was removed. |
| `s2-exit-margin-lipschitz` | The mixed scalar/vector Lipschitz statement is not a polynomial Taylor obligation; the original sorry remains. |
| `m2-turn-margin-formula` | The inverse-distance Hessian/Taylor step is not polynomial in the stated variables; no sorry was removed. |
| `h23-outer-eccentricity-drift` | Finite geometric-sum/tail rules do not supply the claimed analytic normal-form and multipole estimates. Both sorries remain. |
| `a1-sqrt-independence` | Explicit finite lists do not express every finite squarefree family, rational-valued unknowns, squarefreeness, or induction over symbolic length. |
| `a2-radical-sign-sound` | The general a1 independence dependency remains; the new features do not express its full quantifier. |
| `a3-multiquad-reduction` | Three sorries remain: arbitrary-polynomial induction, the gcd/class-set ring law, and a1 independence. Six exact scalar certificate groups were retained for separate package review. |

The three scalar-only Taylor retries did not close even their intended scalar micro-obligations.
They do not count as partial strict advances. The A3 review also rejected an overbroad description
of its two restricted triple-product identities: `s23=s12*s13` is not the general rank-two merge.

Each `*.feature-retry.md` and `*.feature-retry.review.md` records exact outputs and certificates.
No theorem was replaced by examples, no bound was widened, and no parent was promoted.

## K7 and consumers rechecked

At the same chemlean commit, I01a, I06a, I07a, I08a and I11a all retain their exact zero-sorry
status. Their five `*.6f04e153-recheck.md` files include fresh proof-certificate checks.

- Direct Sundman: 14 theorems, no sorry, 12 on explicit assumptions.
- Lifted periapsis: 23 theorems, one sorry, seven on assumptions.
- Lifted hit: 36 theorems, seven sorries, eight on assumptions.

The seven lifted-hit sorries are still the abs-sin, abs-cos, cos-times-abs-sin,
cos-squared-times-abs-sin, integration-by-parts, angle-lift and angle-time-substitution steps.
No consumer or tree parent closed. The separate `a3-multiquad-scalar-package` subsequently passed
independent review as one strict non-H micro-leaf. The strict count is therefore **468**, while a3
itself remains non-strict with three sorries.

## Focused K7 update at e7eb8693

One author and one independent checker applied the merged wave, by-parts and angle-lift rules to
`h4-k7-clock-lifted-hit`. The full-period I02, I03, I09 and I10 equalities, contained I02/I10
windows, strict-width I14, and preservation of a supplied differentiable matching angle now prove.
The sharp-bound consumers still use these results by reading. No child or parent closes.

The independent review rejected the first draft's narrowed I02, I14 and A17 claims. The exact
uncovered cases are now named sorries:

- **I02 arbitrary periodic window:** for every real `a` and `0<=L<=2pi`, the interval is
  `[a,a+L]` and `int_a^{a+L}|sin u|du<=4`. The full period and windows contained in `[0,2pi]`
  are proved. Arbitrary whole-turn translation is not.
- **I14 zero width:** with integer `k`, real `e0`, C1 `e`, and `e(2pi k)=e0`, on
  `W=[2pi k,2pi k]`, `int_W(e-e0)cos t dt=-int_W e' sin t dt`. Strict width is proved.
- **A17 general existence:** for continuous nonvanishing `(X,Z)` on a closed bounded `[0,T]`
  and a matching initial `theta0`, prove existence of a continuous `theta` with `theta(0)=theta0`
  and `(X,Z)=sqrt(X^2+Z^2)(cos theta,sin theta)` throughout. Only preservation of a supplied
  differentiable matching angle is proved.
- **I13:** on `[0,t]`, for C1 `theta` with `theta'>0` and C1 `s`, prove angle-time substitution;
  separately, for nonnegative `2pi`-periodic integrable `f`, every real `a`, and `0<=L<=2pi`,
  prove `int_a^{a+L}f<=int_0^{2pi}f`. The rejected cache-key substitution rule is not used.

Fresh checks at `e7eb8693`: 42 theorems, exactly these four sorries, 16 certificate entries covering
18 statements checked again, and scoped Ruff checks green. See
`h4-k7-clock-lifted-hit.e7eb8693.md` and `K7-MICRO-LEDGER.md` for exact hypotheses and outputs.
Tree wiring remains held until the coordinated name repair makes `main` load.
