# Independent review of h4-herman-source-audit

**Soundness verdict: NEEDS CORRECTION; conditional only.** The translated-graph application and the
one-loop argument for `mu = 0` are sound once the density hypothesis is stated on the whole swept
region. The bibliography, seminorm, golden-ratio arithmetic, and chart arithmetic check out. However,
the audit does not follow from its density hypothesis as worded, and it wrongly dismisses the already
verified conflict between Herman's printed A.4 pair and his displayed formulas.

`strict_closed: false`

This is not a promotion of H43, H4, or the physical three-body claim. Herman's existence theorem and
the physical normal form remain external/read joins, and exactness and density remain conditional.

## Findings

### 1. Important: `(5.04, 0.153)` is printed, but is not an uncontested licensed pair

The scan does print `c = 5,04`, `C2 = 0,153` in VII.11.3 and VII.11.11.A.4. Thus the audit's
transcription is accurate. Its conclusion that “No recomputed replacement constant is needed” is not.
It ignores [r2-g4-herman-second-source](r2-g4-herman-second-source.md), which specifically recomputed
this row from VII.11.8--11.9 and found a contradiction.

I read the displayed formulas in the scan and ran the existing exact-arithmetic program. Its theorem
`row_a4_is_not_given_by_the_printed_formulas` proves, from the transcribed formulas and the monotonicity
join, that at Herman's own `(x0,v0)=(0.77,5.04)` one has both `C2 > 0.153` and `5.04 C2 > 0.77`, even
with the more favourable reading of `lambda_-`. The preceding theorem certifies the lower bound on the
admissible `h0` used there. This is material because VII.11.11 says `c` is rounded down and `C2` up.
It does not prove Herman's theorem false: a transcription or source misprint remains possible. It does
mean that the pair cannot be presented as reconciled or independently licensed merely by quoting the
headline.

**Correction.** Use the already recomputed conservative lambda-free pair `(c,C2)=(5,0.154)`, while
retaining Herman's proof and the formula transcription as named joins. At `Gamma=1/4` this gives

    N4(phi) <= 5/16 = 0.3125,
    ||psi||_W <= 0.154*5*Gamma = 0.1925,
    ||psi||_C0 < 0.1925/84 < 0.0023.

Thus the audit's graph bound `<0.0023` and all its chart margins survive unchanged. If the author instead
wishes to assume the literal printed headline as an external axiom, that must be stated as an additional
unresolved source discrepancy, not called settled. The replacement is preferable and already present in
the dependency tree.

The audit is right that LMS's `(14,0.097)` comes from A.1 and needs both `lambda=1` and the small
`k`-vector; VII.11.1 licenses that vector for an `r`-periodic function, while `(1,1,1)` always works.
It is also right not to rely on A.2's `lambda=1` formula without a further argument on the Schauder set.

### 2. Important: the density hypothesis must cover `R`, not merely a neighbourhood of `C`

Section 3 assumes **D** on “a neighbourhood of `C`,” but then integrates over

    R = {(theta,psi(theta)+s mu): theta in T, 0 <= s <= 1}.

With `|mu|` allowed to be as large as `1/2`, an arbitrary neighbourhood of `C` need not contain `R`.
The displayed contradiction therefore does not follow from D as written. Section 5 repeats the same
under-localized requirement “near the output graph.”

**Correction.** Require the one-signed continuous density on an open set containing the closed region
`R`, or simply on the chart strip `|r| <= 0.5023` (with margin, for example `|r|<0.51`). Note 184's
claimed working-band density estimate is intended to supply the stronger statement, but that remains a
hand/read join. With this correction, the direct change-of-variables argument is valid. Strictly, the
parametrized integral is `mu` times the displayed double integral; since the proof is in the case
`mu != 0`, the nonzero conclusion is unchanged.

### 3. Dependency correction: current H42 no longer has the old winding join J3

The audit says E-one “inherits H42's re-rotation winding join J3.” That describes the old H43 report,
not the current [h42-exact-reduced-return](h42-exact-reduced-return.md). Current H42 constructs a
canonical real lift by integrating the turning rate and proves zero winding from it, under **J6** (the
slice vector retains a nonzero component perpendicular to `L`). Smallness and zero winding are not
separate hypotheses. The other H42 joins remain, including J1, J2, J4, J5, J6 and, for the second
averaged-chart route, J7.

**Correction.** Cite current H42's exactness theorem and its actual joins. Do not reinstate the obsolete
J3 as a blocker, and do not treat H42 as unconditional.

### 4. Strict closure fails independently of the numerical correction

The audit itself assumes H, N, E-one, and D. R1--R3 and the invariant-surface construction are not
proved in the audited document. The stronger H4 uniformity and finite-traverse transport claims are
also expressly excluded. Consequently neither the source audit nor its H43 consequence is strictly
closed. The elementary arguments in sections 2--4 do not remove those dependencies.

## Checks that passed

1. **Bibliography.** Herman's NUMDAM title page identifies volume II as *Asterisque* 144 (1986), and
   its table of contents places chapter VII there. LMS's bibliography does print “Vol. 2” with the
   incompatible “103--104 (1983).” The audit's correction is right.
2. **VII.11.3 statement.** The source has the exact twist form, the order-1-through-4 seminorm with no
   `C^0` term, the translated-graph equation, rotation number `alpha`, the Sobolev estimate, and
   `|mu| <= ||phi||_C0`. It has no intersection, exactness, or area-preservation hypothesis. The map
   targets `T x R`, not necessarily `A_delta`. The `0.123` strip condition concerns the actual Markoff
   constant. V.4.7 does say that intersection plus a translated graph gives invariance.
3. **Golden-ratio arithmetic.** For `alpha=(sqrt(5)-1)/2`, the proved lower bound `g >= 1/4` and the
   `q=p=1` upper bound `g <= (3-sqrt(5))/2` give `delta=1 >= g` and `delta/g > 2.6`. Also
   `5.04/16=63/200=0.315`, `2*0.315=0.63<1`, and the first-order injectivity sufficient condition is
   met. This arithmetic is correct, subject to finding 1 about the chosen pair.
4. **Output arithmetic.** `0.153*5.04=0.77112`; at `Gamma=1/4`, the resulting numerator is `0.19278`,
   and `0.19278/84<0.0023`. The zero of `psi` follows from rotation number `alpha` by the stated
   telescoping argument. The Fourier bound supplies the factor `1/(6 sqrt(210))`; `W^(3,2)(T)` does
   embed in `C^2` in one dimension.
5. **`C^0` chart bound.** The normal-form leaf bounds a full `C^4` norm including the zeroth-order term,
   so shrinking `p` at fixed `d` also supplies `||phi||_C0(A1) <= 1/2`. Together with
   `|mu| <= ||phi||_C0`, this puts the swept region inside `|r| < 0.5023`, well inside the chart
   `|r| <= 2`. This is an application/chart requirement, not a hypothesis of VII.11.3.
6. **Translated graph to invariant graph.** Once D covers `R`, equality of the two boundary integrals
   and one-signed density force `mu=0`. Surjectivity of `f` gives `F(C)=C`. Only the output loop is
   needed; smoothing arbitrary Jordan curves and proving the all-curves intersection property are not
   needed for this step.
7. **Normal-form interface.** The first component has coefficient one and no correction. R1--R3 make the
   full `C^4` norm tend to zero at fixed `d`, so any fixed positive threshold is eventually met. This is
   conditional on those estimates and does not supply `d`-uniformity or transport to the actual traverse.

## Sources actually read

- Herman, *Sur les courbes invariantes par les diffeomorphismes de l'anneau*, volume II, NUMDAM scan
  <https://numdam.org/item/AST_1986__144__1_0.pdf>. Read the title/plan pages; V.4.7 (printed p. 36);
  VII.11.1--11.3 and the proof text through printed p. 181; VII.11.8--11.11, including the displayed
  formulas and A.1--A.4 tables. Page images were read for printed pp. 173--178 and 183--190, and the
  text layer was used for the adjacent pages. The proof was read as source text, not independently
  reproved.
- Lazzarini--Marco--Sauzin, arXiv:1507.02050, <https://arxiv.org/pdf/1507.02050>. Read section 3.6,
  the application at the start of 3.7, and bibliography entry `[He02]`.
- In this worktree: the audit under review; both H43 markdown files; note 184 sections 3--5;
  [h42-exact-reduced-return](h42-exact-reduced-return.md);
  [r2-g4-herman-second-source](r2-g4-herman-second-source.md) and its program;
  [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md);
  [h4-k6-herman-seminorm-and-embedding](h4-k6-herman-seminorm-and-embedding.md);
  [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md); and
  [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md).

## Program check

`uv run chemlean three_bodies/leaves/r2-g4-herman-second-source.chem.py` completed with no false claim:
17 theorems, two `sorry`, and seven resting on assumptions. `--sorries` listed the validity of Herman's
formula chain/fixed-point proof and the intersection-property implication. These remain open. No float
computation is used as proof in this review.
