# m1-extract-h65: mechanical micro-ledger for H65 under H6

This is a read-only extraction, not a proof and not a closure. It breaks the exact
remaining claim of the child **H65** (`Convert one physical maximum to a bound on all
turns`) under parent **H6** into one-step elementary obligations. It keeps only
self-contained implications that current chemlean can check, and it names every
excluded piece with the reason it is ineligible. **H65 stays OPEN and parent H6 stays
OPEN.** No node or leaf is closed, no `sorry` is discharged, and no proof program is
written or edited. This file is new.

## Read basis

- [`185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md) section 6 (H65), and
  sections 1, 2, 5 and 7 for the notation, the hypotheses and the two inputs H65
  consumes. Read in full. The note is a hand proposal: it says no program establishes
  the barrier.
- [`r2-g6c-h65-turn-radius-diameter-bound.md`](r2-g6c-h65-turn-radius-diameter-bound.md):
  the directly linked dependency ledger for H65. Read in full. It is the source of the
  precise statement, the added items 1 to 4, the joins J1 to J7 and the split into
  Steps A to G.
- [`r2-g6c-h65-turn-radius-diameter-bound.chem.py`](r2-g6c-h65-turn-radius-diameter-bound.chem.py):
  read in full. Eight scalar theorems and one `sorry` function holding J1 and J2 by
  name. The rows below follow its scalar steps.
- [`LEAF_B.md`](../../LEAF_B.md) H6 tree and the H61 to H66 bullet: read for the parent
  and child framing. [`m1-micro-inventory.md`](m1-micro-inventory.md) line 277: H65 has
  no dedicated original leaf; note 185 is its only source.
- Format exemplar [`m1-extract-h11-diameter-from-spin.md`](m1-extract-h11-diameter-from-spin.md):
  read for the row conventions and the dropped-piece style.

**Joined by reading, not checked here.** The physical identifications
`xi_ph = 1/(p^2 R_ph)`, `y = 1/(p^2 M)`, `t` as the centered action coordinate, and
`D(t)` as the same `t`. The bound `B_ph >= -K/R_ph`. The radial equation and its sign
at a radial maximum. Equation (2) of H61. The crossing exclusion of H64. The
continuity of `t`. The uniform floor `R >= c/p^2`. The bounded binary diameter. The
existence of a safe prefix and of one physical radial maximum with the stated
cutoff. No program checks these; they are dropped below with names, and the rows that
need their scalar consequences take those consequences as explicit hypotheses.

## The exact remaining claim

Notation of note 185. `h_*` is the positive cutoff `exp(-a/p^3)`; `a,p > 0`.
`xi_ph = 1/(p^2 R_ph)` at a point, `y = 1/(p^2 M)` at a physical radial maximum of
radius `M`. `t` is the centered action coordinate of section 2; `D(t) = t
(I+I_inf)/(2 I^2 I_inf^2)`. Let `rho, K, c_1, d_0 > 0` be the fixed constants of H61
and H64 and let `C_1 > 0` be the constant of the global bound `t <= C_1 xi_ph`.

The child claims: there is a constant `C > 0` such that any physical radial maximum of
radius `M` with

    1/(p^2 M) >= C h_*

bounds the diameter of the entire safe prefix by `C M`. The same holds on the whole
safe future if there is one such maximum. Both conclusions allow arbitrarily many
other returns.

The dependency ledger adds four items that the note leaves implicit, and the rows use
them: `p < p_0` and `|E+1/2| <= eta p^2` (the H64 hypotheses); `M >= M_0` for a fixed
`M_0` (so the radial inequality has `e <= 1/3`); every point of the prefix has 40
units of safe time in at least one direction (a prefix of length 80 suffices); and
`C` depends only on the constants of H61, H64 and the radial estimate, not on the
prefix or on the number of returns.

The load-bearing split is this. H61 equation (2) supplies `t <= C_1 xi_ph` and the
turn value of `t`; the radial equation supplies the binding energy at the maximum; H64
supplies `t >= 2d` everywhere. None of those three is proved here. Once their scalar
consequences are taken as hypotheses, what remains is the finite order algebra below.

## Conventions

"One step" is one substitution, one order comparison, one addition of inequalities,
one division by a positive quantity, one product of nonnegative factors, or one
expansion. A row may cite an earlier row in its step. A geometric or scalar antecedent
that is itself a hand join appears only as an explicit hypothesis of a self-contained
implication and is listed in the dropped section. No row states as a hypothesis the
conclusion it is meant to prove. The final conclusion `R <= C M` and the diameter
conclusion `diam <= C M` appear in no hypothesis. `h_*` is carried as a positive
symbol; the rows never expand the exponential. The rows use only polynomial and
rational order arithmetic; no square root and no float appears in a row. `C` is one
fixed positive constant carrying three order conditions (`C c_1 >= 5`,
`C >= C' + b`, and `y >= C h_*` as the input hypothesis); the existence of such a `C`
is discussed in the coverage table.

## Eligible ledger

### Group P: positivity and the cutoff relation

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-P01 | `rho > 0`, `K > 0` | `rho K > 0` | product of two positives |
| H65-P02 | `h_* > 0`, `C > 0`, `y >= C h_*` | `y > 0` | positive times positive, then chain |
| H65-P03 | `c_1 > 0`, `C > 0`, `C c_1 >= 5`, `h_* > 0`, `t_turn >= c_1 y`, `y >= C h_*` | `t_turn/5 >= h_*` | chain `t_turn >= c_1 C h_* >= 5 h_*`, then divide by 5 |

### Group B: binding energy at the radial maximum

The scalar antecedent `2Q <= K(1+e)` with `e <= 1/3` is the radial-inequality
consequence `H_ph^2 <= K M (1+e)` written with `Q = H_ph^2/(2M)`; its derivation from
`R'' <= 0` is dropped (D-03). `B` below is `B_ph = H_ph^2/(2M^2) - K/M`.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-B01 | `M > 0`, `B = H2/(2 M^2) - K/M`, `Q = H2/(2 M)` | `B M = Q - K` | multiply `B` by `M` and substitute `Q` |
| H65-B02 | `2 Q <= K (1+e)` | `Q <= K (1+e)/2` | divide by 2 |
| H65-B03 | `e <= 1/3` | `(1-e)/2 >= 1/3` | `1-e >= 2/3`, then divide by 2 |
| H65-B04 | `K > 0`, `Q <= K (1+e)/2`, `(1-e)/2 >= 1/3` | `K - Q >= K/3` | `K-Q >= K - K(1+e)/2 = K(1-e)/2 >= K/3` |
| H65-B05 | `M > 0`, `B M = Q - K`, `K - Q >= K/3` | `-B >= K/(3 M)` | `B = -(K-Q)/M <= -K/(3M)`, then negate |

### Group T: the turn value of `t`

Equation (2) at the turn gives `t_turn >= rho(-B_ph)/p^2 - err` with
`err <= c_0 p^4 xi^3`; that display is dropped (D-01). `a` is the leading term
`rho(-B_ph)/p^2`; `m_0 = rho K y`.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-T01 | `rho > 0`, `p > 0`, `M > 0`, `-B >= K/(3 M)`, `y = 1/(p^2 M)` | `rho(-B)/p^2 >= rho K y/3` | substitute `1/(p^2 M) = y` |
| H65-T02 | `err <= c_0 p^4 xi^3`, `c_0 p^4 xi^2 <= m_0/6`, `xi > 0`, `c_0 >= 0`, `p^4 >= 0` | `err <= m_0 xi/6` | `err <= (c_0 p^4 xi^2) xi <= (m_0/6) xi` |
| H65-T03 | `t_turn >= a - err`, `a >= m_0/3`, `err <= m_0/6` | `t_turn >= m_0/6` | `m_0/3 - m_0/6 = m_0/6` |
| H65-T04 | `m_0 = rho K y`, `t_turn >= m_0/6`, `c_1 = rho K/6` | `t_turn >= c_1 y` | substitute `m_0` and `c_1` |

### Group D: the choice of `d` and its two cases

`d = min(d_0, t_turn/5)`. The two cases are `d = d_0` and `d = t_turn/5`.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-D01 | `d = min(d_0, t_turn/5)` | `d <= d_0` and `d <= t_turn/5` | property of the minimum |
| H65-D02 | `d = d_0`, `d_0 >= h_*` | `d >= h_*` | substitute `d` |
| H65-D03 | `d = t_turn/5`, `t_turn/5 >= h_*` | `d >= h_*` | substitute `d` |
| H65-D05 | `d_0 > 0`, `c > 0`, `y > 0`, `c y <= 1`, `k <= d_0 c`, `d = d_0` | `d >= k y` | `d_0 >= d_0 c y >= k y` |
| H65-D06 | `c_1 > 0`, `y > 0`, `t_turn >= c_1 y`, `k <= c_1/5`, `d = t_turn/5` | `d >= k y` | `t_turn/5 >= c_1 y/5 >= k y` |

### Group R: the radius bound

The pointwise lower bound `t >= 2d` is the conclusion of the dropped H64 join
(D-05); no row derives it. The pointwise upper bound `t <= C_1 xi` is the scalar
consequence of the dropped H61 equation (2) (D-01).

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-R01 | `t >= 2d`, `t <= C_1 xi` | `C_1 xi >= 2d` | chain the two comparisons |
| H65-R02 | `d >= k y`, `C_1 xi >= 2d`, `k > 0` | `C_1 xi >= 2k y` | substitute `2d >= 2k y` |
| H65-R03a | `xi >= (2k/C_1) y`, `xi = 1/(p^2 R)`, `y = 1/(p^2 M)`, `p > 0` | `1/R >= (2k/C_1)/M` | substitute both reciprocals and cancel `p^2` |
| H65-R03b | `1/R >= (2k/C_1)/M`, `R > 0`, `M > 0`, `C_1 > 0`, `k > 0` | `R <= (C_1/(2k)) M` | reciprocate the positive inequality |

### Group DI: the diameter

`b` is a fixed nonnegative bound on the binary diameter `O(1)`; that the binary
diameter is bounded is dropped (D-10). Put `C' = C_1/(2k)`.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-DI01 | `diam <= R + b`, `R <= C' M`, `b >= 0`, `M >= 1` | `diam <= (C' + b) M` | `R + b <= C' M + b <= C' M + b M` |
| H65-DI02 | `C >= C' + b`, `diam <= (C' + b) M`, `M > 0` | `diam <= C M` | `(C'+b) M <= C M` |

### Group F: the safe-future case

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H65-F01 | the pointwise bound `R(T) <= C M` holds at every time `T` of every finite prefix containing the maximum; `T_0` is a time of the safe future | `R(T_0) <= C M` | instantiate the pointwise bound at `T_0`, which lies in some finite prefix |

## Coverage of every case of H65's claim

| Clause or case of the claim | Where it enters | Status |
|---|---|---|
| `rho, K, c_1, d_0, C_1 > 0` | H65-P01, the named constants | positivity eligible; physical identification of the constants dropped, D-07 |
| `h_* > 0` and the input `1/(p^2 M) >= C h_*` | H65-P02, H65-P03, as hypothesis `y >= C h_*` | relation eligible; `h_* = exp(-a/p^3)` and the `p -> 0` choice dropped, D-08 |
| Global bound `t <= C_1 xi_ph` at every point | H65-R01 uses it as hypothesis | **dropped**, D-01 (H61 equation (2)) |
| Binding energy `-B_ph >= K/(3M)` at the maximum | H65-B01 to H65-B05 | algebra eligible from the scalar antecedent; radial equation dropped D-03; `M >= M_0` and `e <= 1/3` dropped D-04 |
| Turn value `t_turn >= c_1 y` | H65-T01 to H65-T04 | algebra eligible; equation (2) at the turn dropped D-01; relative-error smallness dropped D-13 |
| `d = min(d_0, t_turn/5)`, case `d = d_0` | H65-D01, H65-D02, H65-D05 | eligible; `d_0 >= h_*` for small `p` dropped, D-08 |
| `d = t_turn/5`, case `d = t_turn/5` | H65-D01, H65-D03, H65-D06, H65-P03 | eligible |
| `h_* <= d <= d_0` (the H64 band) | H65-D02, H65-D03, H65-D01 | eligible |
| `d >= k y` | H65-D05, H65-D06 | eligible; `c y <= 1` and `k <= d_0 c` from the floor `R >= c/p^2` dropped, D-11 |
| `t >= 2d` everywhere, both sides of the turn | H65-R01 uses it as hypothesis | **dropped**, D-05 (H64 exclusion) and D-06 (continuity/IVT); the algebra is direction-free |
| `R <= (C_1/(2k)) M` at every point of the prefix | H65-R01 to H65-R03b | eligible; the identifications `xi = 1/(p^2 R)`, `y = 1/(p^2 M)` dropped, D-07 |
| Diameter of the configuration `<= C M` | H65-DI01, H65-DI02 | eligible; bounded binary diameter dropped, D-10 |
| Whole safe future, one such maximum | H65-F01 | instantiation eligible; existence of the safe future and the maximum dropped, D-09 |
| Arbitrarily many other returns | none | no obligation: the constants do not depend on the count; the union is not taken over returns |
| Direction `5d -> 2d` or the reverse, and both sides of the turn | none in the algebra | **dropped**, D-05 and D-06; the radius algebra is direction-independent |
| `p < p_0`, `|E+1/2| <= eta p^2` | none directly | inherited H64 hypotheses; they enter only through the dropped H64 join, D-05 |
| `M >= M_0` | none directly | dropped as a limit, D-04; `e <= 1/3` is taken as a scalar hypothesis |
| `C` exists and depends only on the constants | the three order conditions on `C` | finite-max step eligible in isolation; the small-`p` limit `d_0 >= h_*` is dropped, D-08, so the unconditional existential stays open |
| `--sorries` on any proof file | none written | no proof program is written; no closure is claimed |

## Dropped pieces and why each is ineligible

- **D-01. H61 equation (2) and the resulting global bound.** The display
  `D(t) = -rho B_ph/p^2 + O(p^4 xi^3)`, the turn form of it, and the consequent
  `t <= C_1 xi_ph` at every point of a safe prefix. Read from note 185 section 2 as a
  hand proposal. **Ineligible: unproved read-only join.** Rows H65-T01, H65-T03 and
  H65-R01 take its scalar consequences as explicit hypotheses.
- **D-02. The physical Kepler energy and its floor.** `B_ph = V^2/2 - K/R_ph` and
  `B_ph >= -K/R_ph`. Read as the physical identification of H61. **Ineligible:
  unproved read-only join.** The rows use `B` only as a symbol whose algebra is
  H65-B01 and H65-B05.
- **D-03. The radial equation and its sign at a radial maximum.** `R'' = H^2/R^3 -
  K/R^2 + a` with `a = O(R^-4)`, and `R' = 0`, `R'' <= 0` at a radial maximum, hence
  `H^2 <= K M (1+e)`. Textbook calculus plus the vanishing dipole. **Ineligible:
  cited mathematical source and external analysis of the noncentral force.** H65-B02
  takes `2Q <= K(1+e)` as an explicit scalar hypothesis.
- **D-04. `e <= 1/3` from `M >= M_0`.** The uniform `M_0` and the limit `M -> infinity`
  are real analysis. **Ineligible: external analysis.** `e <= 1/3` is an explicit
  scalar hypothesis of H65-B03.
- **D-05. The H64 crossing exclusion.** For `p < p_0`, `|E+1/2| <= eta p^2` and
  `h_* <= d <= d_0`, no safe segment goes from `t = 5d` to `t = 2d`, or the reverse.
  Read from note 185 sections 1 and 5 as a hand proposal built on the invariant-circle
  theorem. **Ineligible: unproved read-only join, and the invariant-circle theory is
  external analysis.** It is the only source of `t >= 2d`; H65-R01 takes that as an
  explicit hypothesis. It is not a desired conclusion of H65, which is the diameter
  bound.
- **D-06. Continuity of `t` and the intermediate value argument.** `t` is continuous
  along the prefix, so a segment from the turn to any point with `t < 2d` contains a
  subsegment `5d -> 2d`. **Ineligible: unproved read-only join.** No row derives
  `t >= 2d` or takes a sign case.
- **D-07. The coordinate identifications.** `xi_ph = 1/(p^2 R_ph)`, `y = 1/(p^2 M)`,
  `t` as the centered action coordinate, and `D(t) = t (I+I_inf)/(2 I^2 I_inf^2)`.
  Read from notes 95, 183 and 185. **Ineligible: unproved read-only joins from cited
  sources.** The algebraic substitutions that use them are eligible; the physical
  identification is not.
- **D-08. The exponential cutoff and the small-`p` choices.** `h_* = exp(-a/p^3)`,
  its positivity, its vanishing as `p -> 0`, the choice `a(B+J+10) < b_0`, the choice
  `C c_1 >= 5`, and `d_0 >= h_*` for small `p`. **Ineligible: exponential and limit
  analysis (external), and the constants are ineffective by the note's own remark.**
  `h_* > 0`, `C c_1 >= 5` and `d_0 >= h_*` are explicit hypotheses; the existence of
  a single `C` is conditional on them.
- **D-09. Existence of the safe prefix, of the safe future and of one maximum.** The
  setup of note 185 section 1, including the 40-unit safe-time convention. **Ineligible:
  external analysis and assumed input.** H65-F01 instantiates a pointwise bound; it
  does not prove the future or the maximum exists.
- **D-10. The bounded binary diameter.** `r, |s| = O(1)` from note 185 section 2, so
  the binary diameter is bounded by a constant `b`. **Ineligible: unproved read-only
  join.** H65-DI01 takes `b >= 0` as an explicit constant bound.
- **D-11. The uniform floor and the `k` constants.** `R >= c/p^2` (note 95 section 2,
  J5), hence `xi_ph` bounded, `c y <= 1`, and `d >= c_2/(p^2 M)` with a fixed `k`.
  **Ineligible: unproved read-only join.** H65-D05 takes `c y <= 1`, `k <= d_0 c`
  and H65-D06 takes `k <= c_1/5` as explicit hypotheses.
- **D-12. The relative-error smallness at the turn.** `c_0 p^4 xi^2 <= m_0/6` from
  `p` small and `xi` bounded, and the absorption of `O(p^7 xi^4)` coordinate-change
  errors into the constants. **Ineligible: external analysis and a read join.**
  H65-T02 takes the smallness as an explicit scalar hypothesis.
- **D-13. The finite-max construction of `C` and the dependency claim.** "`C`
  depends only on the constants, not on the prefix or the returns." The finite maximum
  of finitely many positive lower bounds is order arithmetic, but the claim as stated is
  structural and its small-`p` half is D-08. **Ineligible as one proof step:
  structural/definitional, and partly a limit.**
- **D-14. A06, A15, wave-integral composition and the other H machinery.** A06
  (definite integrals and FTC2), A15 (symbolic trigonometry), wave-integral
  composition, the averaging of notes 52, 89, 100 and 184, and the invariant-circle
  argument of H4. **Ineligible: A06, A15, wave-integral composition, cited sources and
  external analysis.** No eligible row above uses any of them; they enter only through
  the dropped H61 and H64 joins.
- **D-15. Numerical or float evidence.** Neither the note nor this ledger uses a float
  run. A float run would be a guess, not a proof. **Ineligible: numerical evidence.**
- **D-16. The scope remark on returns and effectiveness.** "Arbitrarily many other
  returns", "the constants are ineffective", "it leaves the exponentially small region
  open" (note 185 section 7). **Ineligible: out of scope, not proof obligations of
  H65.** The diameter bound is pointwise and does not count returns.

## What this ledger does and does not do

- It isolates the mechanical part of H65: the positivity and cutoff relation, the
  binding-energy algebra at a radial maximum, the turn-value chain, the two cases of
  `d`, the radius chain, and the diameter absorption. These are one-step implications
  that current chemlean can check once their scalar antecedents are given.
- It does **not** prove H61 equation (2), the H64 crossing exclusion, the radial
  equation, the continuity of `t`, the uniform floor, the bounded binary diameter, or
  the existence of the safe prefix, the safe future or the maximum. Each is dropped
  with a named reason.
- It writes no proof program and edits no existing file. Every `sorry`, open reduction
  and hand join of H65 remains open.
- **No strict closure is claimed.** Several eligible rows take dropped joins as
  explicit scalar antecedents, which is allowed, but the joins themselves are not
  claimed. Child **H65 stays OPEN** and parent **H6 stays OPEN**.
