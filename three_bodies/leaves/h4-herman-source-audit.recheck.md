# Recheck of the revised h4-herman-source-audit

**Soundness verdict: conditionally sound; the three substantive review findings are resolved.**
No residual mathematical error was found in the revised translated-graph application. One source-status
sentence remains incorrect and should be corrected before the source account is called consistent.

`strict_closed: false`

## Resolution of the previous findings

1. **Constants: resolved.** The audit now distinguishes the printed `(5.04,0.153)` pair from the
   recomputed conservative lambda-free pair `(5,0.154)`. It records the opposite inequalities certified
   from VII.11.8--11.9 and keeps the formula transcription and monotonicity joins open. The replacement
   threshold is correctly computed as `5/16 = 0.3125`. The output estimate is also correct:
   `0.154*5 = 0.77`, hence at `Gamma=1/4` the numerator is `0.1925`, and
   `0.1925/84 < 0.0023`. The injectivity consequence becomes `2 N4(phi) <= 0.625 < 1`, as printed.
2. **Density domain and flux factor: resolved.** D now requires the one-signed density on the open strip
   `|r| < 0.51`. Since `|psi| < 0.0023` and `|mu| <= 1/2`, the whole swept region lies in
   `|r| < 0.5023`, hence in that strip. The displayed integral now has the explicit factor `mu`; in the
   case `mu != 0`, the one-signed nonzero integral gives the contradiction. This proves `mu=0` from
   exactness on the one output loop, without the all-curves intersection property.
3. **Current H42 dependency: resolved mathematically.** Section 5 now correctly describes H42's
   canonical real lift, obtained by integrating the turning rate, and its J6 nondegeneracy hypothesis.
   It no longer treats the obsolete winding join J3 as a remaining blocker. H42's other joins correctly
   remain open.

## Residual incorrect statement

The source list still says that the author read “H42's exactness claim **as reported by H43**.” That is
inconsistent with the new discussion of current H42's canonical-lift argument: H43 reports the old J3
account, not the J6 replacement. The source entry should say that current
[h42-exact-reduced-return](h42-exact-reduced-return.md) was read directly, if that is what occurred;
otherwise the canonical-lift claim is only a sibling report and must be labelled as such. This is a
source-attribution defect, not a gap in the `mu=0` proof once current H42 is assumed.

## Remaining status

The audit remains conditional on Herman's existence theorem and the recomputation's source/transcription
and monotonicity joins, R1--R3 and the invariant-surface/chart construction, one-loop exactness, and the
one-signed density on the stated strip. It does not establish `d`-uniform smallness, exponential-in-`d`
ranges, transport to the actual finite traverse, or H4 as a whole. The bibliography correction, Herman
seminorm and translated-graph statement, golden-ratio bounds, `C^0` chart bound, and regularity claims
remain consistent with the primary source excerpts independently read for the first review.

## Sources read for this recheck

- The revised [h4-herman-source-audit](h4-herman-source-audit.md), in full.
- The previous independent review,
  [h4-herman-source-audit.review.md](h4-herman-source-audit.review.md).
- The primary Herman and LMS excerpts and the current H42/normal-form/constant-recomputation dependencies
  listed in that review were read for the first review and used again here; no new external source is
  claimed in this recheck.
