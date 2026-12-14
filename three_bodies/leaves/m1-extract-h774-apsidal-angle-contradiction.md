# m1-extract-h774-apsidal-angle-contradiction: mechanical micro-ledger for child h774 under parent H7

**Scope.** Child **h774-apsidal-angle-contradiction** (leaf of H774 under H77, inside parent **H7**
"Exclude that interval on a family of rational inputs"), with its statement in
[h774-apsidal-angle-contradiction.md](h774-apsidal-angle-contradiction.md) and its algebra in
[h774-apsidal-angle-contradiction.chem.py](h774-apsidal-angle-contradiction.chem.py). This is a
ledger, not a proof: it writes no chemlean program, edits no existing file, and closes no node.
h774 stays **proved-conditional** on its two open joins. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `three_bodies/leaves/h774-apsidal-angle-contradiction.md` (324 lines) and
  `three_bodies/leaves/h774-apsidal-angle-contradiction.chem.py` (457 lines).
- Read as the directly linked dependency for the blockers: `three_bodies/notes/100-b-polar-alignment.md`
  section 1 and the start of section 2 (the statement of (1) and the small-eccentricity
  maintenance), plus its section 3 (the limiting bracket and the case split quoted by h774). These
  are the only pages the blocker J1 rests on that were opened here.
- Read for standing only: `LEAF_B.md` lines 164 to 226 (the H6/H7 trees and H771 to H774) and
  `H-README.md`/`H-CLOSURE.md` status rows ("H774 NOT CLOSED; J1 and J5 open").
- Not opened here: note 187, note 186, note 185, note 95, note 183, note 89, note 98. The leaf
  quotes them; nothing eligible below rests on them. Note 95 (5), (6) and note 89 (3), used inside
  note 100, are marked unread by the leaf.
- No outside paper is used. No source supports an eligible row.

**Method.** Each eligible row is one self-contained elementary implication: exact hypotheses, one
exact conclusion, exactly one proof step. The step is a finite polynomial/rational identity, a
substitution, a cross or dot product, or an order comparison. A scalar or geometric hypothesis is
admitted only as the exact antecedent of the implication, never as a desired conclusion. No limit,
compactness, recurrence, or trigonometric-parametrisation step is admitted. No new or lax proof
rule is proposed.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2/integrals), A15
(symbolic trigonometry), wave-integral composition, a cited source, an unproved read-only join,
external analysis (limits, compactness, recurrence), or numerical evidence, or is the open
conclusion itself.

## 0. The exact remaining claim

h774's algebra is closed by its program (37 theorems; `--sorries` lists one gap). What remains is
the contradiction itself, assembled from two joins and one limit argument:

- **R1 (J1, program `note_100_alignment_at_the_launch`).** From `P -> oo`, `E + 1/2 = o(1/P)`,
  `|A| -> 1` at a test point with pair 12 closest, and a safe future through a `tau`-interval of
  length one past it, note 100 sections 2 and 3 give `k x A -> 0` at that point. The note's own
  section 3 needs the limiting equation, `c = o(1)` by compactness, and "neither component of `A`
  is identically zero during a nontrivial rotation". All of that is a hand argument resting on
  note 95 (5), (6) and note 89 (3), which h774 marks unread.
- **R2 (J5).** Under NOHIT the positive-sign launches reach the window of note 100 section 3. This
  is note 187 section 5 and note 185, outside the leaf; recurrence is not proved in h774.
- **R3 (the clash).** The eligible rows give `|k x A|^2 >= c0^2/4` at every launch once
  `16 eta <= mu`. R1 gives `k x A -> 0`. A fixed positive lower bound against a null limit is the
  contradiction. The limit half is R1; the finite lower-bound half is eligible.

Notation is h774's: `A = V x h/K - N`, `B = |V|^2/2 - K/R`, `h = Y x V`, `s = q x u`,
`k = s/|s|`, `L = s + rho h`, `E = eps + rho B - Psi`, `p = rho sqrt(K)/|L|`,
`P = |h|^2/K = S T/K`, `n = k.N`, `l = k.P`, `c = k.m`, `m = h/|h|`, `T = |N x z|^2`, `w = N.z`.
The identification of these scaled quantities with the physical launch state is J2 (D03). The
algebra below takes the scaled definitions as its antecedents.

## 1. Case coverage of h774's claim

Every part of the child's statement is assigned eligible rows, marked already machine-checked, or
entered in section 4. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | launch `Y.V = 0` gives `w = 0` (§1, §2) | E01 |
| C02 | `V x (Y x V) = N|z|^2 - z w` and `|h|^2 = S T` (§2) | E02, E03; program |
| C03 | `A` is normal to `h` for any `Y, V` (§2) | E04; program |
| C04 | `A.N = T/K - 1` (§2) | E05; program |
| C05 | `w = 0` makes `A = sN` exactly, `s = T/K - 1` (§2) | E06; program |
| C06 | `|A|^2 = s^2` (§2, §3) | E07 |
| C07 | scaled outer energy `B = (T - 2K)/(2S)` (§2) | E08, E09; program |
| C08 | conic-identity check `K^2(|A|^2-1) = T(T-2K)` (§2) | E10; program |
| C09 | `P = S T/K >= S mu/K` (§3) | E11; program |
| C10 | total spin `|L|^2 >= (rho H)^2/4` (§3) | E12; program |
| C11 | `p^2 H^2 <= 4K` and `p^2 P <= 4` (§3) | E13, E14; program |
| C12 | `|E + 1/2| P <= 4 eta` (§3) | E15; program |
| C13 | `|B| <= eta p^2` pins `|T - 2K| T <= 8 eta K` (§2) | E16; program |
| C14 | `|s - 1| mu <= 8 eta`, then `s >= 1/2` (§2) | E17, E18; program |
| C15 | note 100 (1) at launch: finite inequalities | E11, E14, E15; limits dropped (D07) |
| C16 | bracket in frame `(m, e, e')` (§4) | E19; program |
| C17 | the two bracket factors never vanish together (§4) | E20; program |
| C18 | `k x X = (q x2, -c x2, c x1)` (§4) | E21; program |
| C19 | `c != 0` and `k x X = 0` force `X = 0` (§4) | E22 |
| C20 | `X != 0` when `A != 0` (§4) | E23 |
| C21 | polar case `|c| = 1`: `F = -1`, `|k x A|^2 = |A|^2` (§4) | E24; program |
| C22 | equatorial case `c = 0`: `k x X = (k x A)/4` (§4) | E25; program |
| C23 | the limiting equation, `c = o(1)`, `k x A -> 0`, trig nonvanishing (§4) | dropped (D01, D08, D09) |
| C24 | `k = (n, l, c)` orthonormal gives `l^2 <= 1 - n^2` (§5) | E26; program |
| C25 | `|k x A|^2 = s^2 (1 - n^2)` for `A = sN` (§5) | E27; program |
| C26 | `|nl| >= c0` gives `l^2 >= c0^2` and `1 - n^2 >= c0^2` (§5) | E28; program |
| C27 | `s >= 1/2` gives `|k x A|^2 >= c0^2/4` (§5) | E29; program |
| C28 | the clash with `k x A -> 0` (§5) | dropped (D01, D10) |
| C29 | example masses and constants (§6) | E30; program |
| C30 | example binary frame (§6) | E31; program |
| C31 | example inner state (§6) | E32; program |
| C32 | example outer state, `B_physical = 0` (§6) | E33; program |
| C33 | example spin projections (§6) | E34; program |
| C34 | example `A = N`, `|k x A|^2 = 5/9` (§6) | E35; program |
| C35 | example `|L|^2 <= 16 s^4` (§6) | E36; program |
| C36 | example `p^2 >= 4/(27 s^4)` (§6) | E37; program |
| C37 | reciprocal gap `|1/d - 1/R|` (§6) | E38; program |
| C38 | example coupling `|Psi| <= 3/(8 s^8)` (§6) | E39; program |
| C39 | example energy excess in `(0, 2 t^5]` (§6) | E40; program |
| C40 | example excess below `eta p^2` (§6) | E41; program |
| C41 | launch table's arithmetic rows (§6) | E42 |
| C42 | the launch-condition list, the height bound, nonemptiness (§6) | dropped (D04, D06, D11) |
| C43 | J1, J2, J4, J5 and the final assembly (§0, §5) | dropped (D01, D02, D03, D05, D10) |
| C44 | sections 7 and 8: what is not proved, and the corrections | prose, no obligation (D16, D17) |
| C45 | any route through A06, A15, wave-integral composition, cited sources, floats | excluded (D13, D14, D15) |

## 2. Eligible obligations

**H774-E01. The launch orthogonality is `w = 0`.**
*Hypotheses:* `r > 0`, `S = r^2`, `Y = S N`, `V = z/r`, `w = N.z`, `Y.V = 0`.
*Conclusion:* `w = 0`, and conversely `w = 0` iff `Y.V = 0`.
*Step:* `Y.V = S N.z/r = r w`; `r > 0`, so `Y.V = 0` iff `w = 0`.
*Route:* `show`; substitution.

**H774-E02. The scaled spin vector identity.**
*Hypotheses:* `r > 0`, `S = r^2`, `Y = S N`, `V = z/r`, `h = Y x V`, `w = N.z`.
*Conclusion:* `V x h = N |z|^2 - z w` (all three components).
*Step:* `h = r(N x z)`, so `(z/r) x r(N x z) = z x (N x z) = N|z|^2 - z(N.z)`.
*Route:* `show`; polynomial cross product. Program `scaled_outer_spin_and_eccentricity_vector`.

**H774-E03. The squared outer spin.**
*Hypotheses:* the same, `T = |N x z|^2`.
*Conclusion:* `|h|^2 = S T`.
*Step:* `|h|^2 = r^2 |N x z|^2` and `r^2 = S`.
*Route:* `show`; polynomial identity. Same program theorem as E02.

**H774-E04. `A` is normal to the outer plane.**
*Hypotheses:* `R > 0`, `K > 0`, `Y.Y = R^2`, `h = Y x V`, `A = V x h/K - Y/R`.
*Conclusion:* `A.h = 0`.
*Step:* `(V x h).h = 0` and `(Y/R).(Y x V) = Y.(Y x V)/R = 0`, so each term vanishes.
*Route:* `show`; polynomial identity. Program `A_lies_in_the_outer_plane`.

**H774-E05. The normal component of `A`.**
*Hypotheses:* `|N| = 1`, `|z|^2 = w^2 + T`, `w = N.z`, `K > 0`,
`A = (N|z|^2 - z w)/K - N`.
*Conclusion:* `A.N = T/K - 1`.
*Step:* `A.N = (|z|^2 - w^2)/K - 1 = T/K - 1`.
*Route:* `show`; substitution. Program `A_dot_N_equals_T_over_K_minus_one`.

**H774-E06. At an apsidal launch `A = sN` exactly.**
*Hypotheses:* `K > 0`, `w = 0`, `|z|^2 = w^2 + T`, `A_i = (N_i|z|^2 - z_i w)/K - N_i`.
*Conclusion:* `A_i = (T/K - 1) N_i` for `i = 1, 2, 3`, that is `A = sN` with `s = T/K - 1`.
*Step:* substitute `w = 0` and `|z|^2 = T`: `A_i = (N_i T)/K - N_i`.
*Route:* `show`; substitution. Program `apsidal_launch_makes_A_a_multiple_of_N`.

**H774-E07. The norm of `A` is `|s|`.**
*Hypotheses:* `|N| = 1`, `A = sN`.
*Conclusion:* `|A|^2 = s^2`.
*Step:* `|A|^2 = s^2 |N|^2 = s^2`.
*Route:* `show`; polynomial identity.

**H774-E08. The scaled outer energy.**
*Hypotheses:* `S > 0`, `R = S`, `|V|^2 = |z|^2/S`, `B = |V|^2/2 - K/R`.
*Conclusion:* `B = (|z|^2 - 2K)/(2S)`.
*Step:* put over `2S`: `|z|^2/(2S) - K/S = (|z|^2 - 2K)/(2S)`.
*Route:* `show`; rational identity. Program `scaled_outer_energy`.

**H774-E09. The outer energy at launch.**
*Hypotheses:* `S > 0`, `w = 0`, `|z|^2 = w^2 + T`, `B = (|z|^2 - 2K)/(2S)`.
*Conclusion:* `2 S B = T - 2K`, hence `B = (T - 2K)/(2S)`.
*Step:* substitute `|z|^2 = T` and multiply by `2S`.
*Route:* `show`; substitution.

**H774-E10. The conic-identity cross-check.**
*Hypotheses:* `K > 0`, `T > 0`.
*Conclusion:* `K^2 ((T/K - 1)^2 - 1) = T (T - 2K)`.
*Step:* `K^2((T-K)^2/K^2 - 1) = (T-K)^2 - K^2 = T^2 - 2TK`.
*Route:* `show`; polynomial identity. Program
`apsidal_A_agrees_with_the_conic_identity_of_note_95`.

**H774-E11. `P` is at least the floor over `K`.**
*Hypotheses:* `S > 0`, `K > 0`, `T >= mu > 0`, `P = S T/K`.
*Conclusion:* `P >= S mu/K`.
*Step:* `T >= mu`, divide by `K > 0`, multiply by `S > 0`.
*Route:* `show`; order. Program `note_100_P_grows_with_the_launch_radius`.

**H774-E12. The total spin is at least half the outer spin.**
*Hypotheses:* `rho > 0`, `H > 0`, `sig >= 0`, `Ln >= rho H - sig`, `rho H >= 2 sig`.
*Conclusion:* `Ln^2 >= (rho H)^2/4`.
*Step:* `Ln >= rho H - sig >= rho H/2 >= 0`; square.
*Route:* `show`; order. Program `total_spin_is_at_least_half_the_outer_one`.

**H774-E13. The `p` bound in `H`.**
*Hypotheses:* `rho > 0`, `H > 0`, `K > 0`, `pp >= 0`, `rho^2 pp = pp|L|^2` with
`|L|^2 >= (rho H)^2/4` (E12).
*Conclusion:* `pp H^2 <= 4K`.
*Step:* `pp (rho H)^2/4 <= pp |L|^2 = rho^2 K`; cancel `rho^2 > 0`.
*Route:* `show`; quotient identity. Program `p_squared_is_at_most_four_over_P`.

**H774-E14. The `p` bound in `P`.**
*Hypotheses:* `H > 0`, `K > 0`, `P = H^2/K`, `pp H^2 <= 4K`.
*Conclusion:* `pp P <= 4`.
*Step:* `pp P = pp H^2/K <= 4K/K = 4`.
*Route:* `show`; substitution.

**H774-E15. The energy excess is small against `1/P`.**
*Hypotheses:* `eta >= 0`, `P > 0`, `pp >= 0`, `pp P <= 4`, `x <= eta pp`, `-x <= eta pp`.
*Conclusion:* `x P <= 4 eta` and `-x P <= 4 eta`.
*Step:* `|x| P <= eta pp P <= 4 eta`.
*Route:* `show`; multiplication and order. Program
`energy_excess_is_small_against_one_over_P`.

**H774-E16. The launch energy bound pins `T` near `2K`.**
*Hypotheses:* `S > 0`, `T > 0`, `K > 0`, `eta >= 0`, `pp >= 0`, `2 S B = T - 2K`,
`|B| <= eta pp`, `pp S T <= 4K`.
*Conclusion:* `|T - 2K| T <= 8 eta K`.
*Step:* `|T - 2K| T = 2 S |B| T <= 2 S eta pp T = 2 eta (pp S T) <= 8 eta K`.
*Route:* `show`; multiplication and order. Program `outer_energy_bound_pins_T_near_2K`.

**H774-E17. The scalar is within `8 eta/mu` of one.**
*Hypotheses:* `K > 0`, `mu > 0`, `T >= mu`, `|T - 2K| T <= 8 eta K`, `s = T/K - 1`.
*Conclusion:* `|s - 1| mu <= 8 eta`.
*Step:* `|s - 1| mu = |T - 2K| mu/K <= |T - 2K| T/K <= 8 eta`.
*Route:* `show`; order. Program `scalar_tends_to_plus_one` (finite part only).

**H774-E18. The scalar is at least one half.**
*Hypotheses:* `mu > 0`, `eta >= 0`, `16 eta <= mu`, `(1 - s) mu <= 8 eta`.
*Conclusion:* `s >= 1/2 > 0`.
*Step:* `1 - s <= 8 eta/mu <= 1/2`.
*Route:* `show`; order. Program `scalar_is_at_least_a_half_once_eta_is_small`.

**H774-E19. The bracket in the rotating frame.**
*Hypotheses:* `q^2 = 1 - c^2`, `k = (c, q, 0)`, `m = (1, 0, 0)`, `A = (0, a1, a2)`,
`F = (1 - 5c^2)/4`, `X = F A + (5/2)(k.A)(k - c m)`.
*Conclusion:* `k.k = 1` and `X = (0, (11 - 15c^2)a1/4, F a2)`.
*Step:* `k.A = q a1` and `k - c m = (0, q, 0)`, so
`X1 = a1[(1 - 5c^2)/4 + (5/2)(1 - c^2)] = (11 - 15c^2)a1/4`, with `X0 = X2` as stated.
*Route:* `show`; polynomial identity. Program `note_100_bracket_in_the_rotating_frame`.

**H774-E20. The bracket factors never both vanish.**
*Hypotheses:* `1 - 5c^2 = 0`.
*Conclusion:* `(11 - 15c^2)/4 = 2`.
*Step:* `c^2 = 1/5`, so `(11 - 3)/4 = 2`.
*Route:* `show`; substitution. Program `note_100_two_factors_never_vanish_together`.

**H774-E21. The cross product with a vector normal to `m`.**
*Hypotheses:* `k = (c, q, 0)`, `X = (0, x1, x2)`.
*Conclusion:* `k x X = (q x2, -c x2, c x1)`.
*Step:* write the three components of the cross product.
*Route:* `show`; polynomial cross product. Program
`note_100_cross_with_a_vector_normal_to_m`.

**H774-E22. Nonzero `c` makes `k x X` injective on normal vectors.**
*Hypotheses:* `k = (c, q, 0)`, `X = (0, x1, x2)`, `c != 0`, `k x X = 0`.
*Conclusion:* `x1 = 0` and `x2 = 0`.
*Step:* the third component `c x1 = 0` gives `x1 = 0`; the second `-c x2 = 0` gives `x2 = 0`.
*Route:* `show`; zero product and division by `c != 0`.

**H774-E23. A nonzero normal `A` gives a nonzero bracket.**
*Hypotheses:* `q^2 = 1 - c^2`, `A = (0, a1, a2)`, `a1^2 + a2^2 != 0`, `X` as in E19.
*Conclusion:* `X != 0`.
*Step:* if `X = 0` then `F a2 = 0` and `(11 - 15c^2)a1/4 = 0`; with `A != 0` one factor
vanishes, but E20 shows they cannot both vanish and each alone forces the other component of `A`
to vanish.
*Route:* `show`; case split on `a1 = 0` or `a2 = 0`, using E19 and E20.

**H774-E24. The polar case is `-A`.**
*Hypotheses:* `c^2 = 1`, `F = (1 - 5c^2)/4`, `k = (c, 0, 0)`, `A = (0, a1, a2)`.
*Conclusion:* `F = -1` and `|k x A|^2 = a1^2 + a2^2`.
*Step:* `c^2 = 1` gives `F = -4/4 = -1`; `k x A = (0, -c a2, c a1)`, whose norm squared is
`c^2(a1^2 + a2^2) = a1^2 + a2^2`.
*Route:* `show`; polynomial identity. Program `note_100_polar_case_bracket_is_minus_A`.

**H774-E25. The equatorial case leaves `k x A`.**
*Hypotheses:* `c = 0`, `k = (0, 1, 0)`, `A = (0, a1, a2)`,
`X = A/4 + (5/2)(k.A) k`.
*Conclusion:* `k x X = (k x A)/4`.
*Step:* `k.A = a1`, so `X = (0, 11a1/4, a2/4)` and `k x X = (a2/4, 0, 0) = (k x A)/4`.
*Route:* `show`; polynomial identity. Program `note_100_equatorial_case_leaves_k_cross_A`.

**H774-E26. The spin components obey `l^2 <= 1 - n^2`.**
*Hypotheses:* `n^2 + l^2 + c^2 = 1`.
*Conclusion:* `l^2 <= 1 - n^2`.
*Step:* `l^2 = 1 - n^2 - c^2 <= 1 - n^2`.
*Route:* `show`; order. Program `spin_components_in_outer_frame`.

**H774-E27. The alignment defect is `s^2(1 - n^2)`.**
*Hypotheses:* `|k| = 1`, `|N| = 1`, `n = k.N`, `A = sN`.
*Conclusion:* `|k x A|^2 = s^2 (1 - n^2)`.
*Step:* `|k x N|^2 = |k|^2|N|^2 - (k.N)^2 = 1 - n^2`, then multiply by `s^2`.
*Route:* `show`; polynomial identity. Program `cross_with_a_multiple_of_N`.

**H774-E28. The transverse part is bounded below by `c0`.**
*Hypotheses:* `c0 > 0`, `(n l)^2 >= c0^2`, `n^2 + l^2 <= 1`, `n^2 <= 1`.
*Conclusion:* `l^2 >= c0^2` and `1 - n^2 >= c0^2`.
*Step:* `l^2 >= n^2 l^2 >= c0^2`, and `1 - n^2 >= l^2 >= c0^2`.
*Route:* `show`; order. Program `transverse_part_bounded_below_by_nl`.

**H774-E29. The alignment defect has a fixed lower bound.**
*Hypotheses:* `c0 > 0`, `s >= 1/2`, `1 - n^2 >= c0^2`.
*Conclusion:* `s^2 (1 - n^2) >= c0^2/4`.
*Step:* `s^2 >= 1/4` and `1 - n^2 >= c0^2`, multiply the two bounds.
*Route:* `show`; order. Program `alignment_defect_has_fixed_lower_bound`.

**H774-E30. The example masses and constants.**
*Hypotheses:* `alpha = 3/4`, `beta = 1/4`, `m3 = 1/3`, `nu = alpha beta`,
`gamma = m3/(alpha + beta)`, `K = 1 + gamma`, `lambda = gamma/nu`, `rho = lambda/K`.
*Conclusion:* `alpha != beta`, `alpha + beta = 1`, `nu = 3/16`, `gamma = 1/3`, `K = 4/3`,
`lambda = 16/9`, `rho = 4/3`, `2 lambda nu = 2 gamma`.
*Step:* rational arithmetic on the stated fractions.
*Route:* equality checks. Program `example_masses`.

**H774-E31. The example binary frame is orthonormal.**
*Hypotheses:* `k = (1, 2, 2)/3`, `qh = (2, 1, -2)/3`, `uh = k x qh`.
*Conclusion:* `uh = (-2, 2, -1)/3`; `|k| = |qh| = |uh| = 1`; the three are mutually
orthogonal; `qh x uh = k`.
*Step:* evaluate the cross product and the six dot products.
*Route:* equality checks. Program `example_binary_frame`.

**H774-E32. The example inner state is circular.**
*Hypotheses:* `g > 0`, `q = g^2 qh`, `u = uh/g`, `eps = |u|^2/2 - 1/g^2`.
*Conclusion:* `|q|^2 = g^4`, `|u|^2 = 1/g^2`, `q x u = g k`, `eps = -1/(2g^2)`.
*Step:* substitute the unit frame: `q x u = g (qh x uh) = g k`, and
`|u|^2/2 - 1/g^2 = 1/(2g^2) - 1/g^2`.
*Route:* `show`; polynomial identity. Program `example_inner_state`.

**H774-E33. The example outer state has zero energy.**
*Hypotheses:* `s > 0`, `R = 8s^4/3`, `v = 1/s^2`, `K = 4/3`, `Y = (0, R, 0)`,
`V = (v, 0, 0)`, `h = Y x V`.
*Conclusion:* `Y.V = 0`, `v^2/2 - K/R = 0`, `h = (0, 0, -8s^2/3)`, `R v^2 = 2K`,
`|h|^2/K = 16s^4/3`.
*Step:* `v^2/2 = 1/(2s^4)` and `K/R = (4/3)/(8s^4/3) = 1/(2s^4)`; then `R v^2 = 8/3 = 2K`.
*Route:* `show`; rational identity. Program `example_outer_state`.

**H774-E34. The example spin projections.**
*Hypotheses:* `k = (1/3, 2/3, 2/3)`, `N = e_y`, `P = e_x`, `m = -e_z`.
*Conclusion:* `n = 2/3`, `l = 1/3`, `k.m = -2/3`, `n l = 2/9`, `n^2 - l^2 = 1/3`,
`1 - (k.m)^2 = 5/9`, `1 - n^2 = 5/9`.
*Step:* evaluate the dot products.
*Route:* equality checks. Program `example_spin_projections`.

**H774-E35. In the example `A = N` and misses `k` by a fixed angle.**
*Hypotheses:* `K = 4/3`, `T = 8/3`, `k = (1/3, 2/3, 2/3)`, `A = (0, 1, 0)`.
*Conclusion:* `T/K - 1 = 1` and `|k x A|^2 = 5/9`.
*Step:* `T/K - 1 = (8/3)/(4/3) - 1 = 1`; `k x A = (-2/3, 0, 1/3)`, norm squared `5/9`.
*Route:* equality checks. Program `example_A_equals_N_and_misses_k_by_a_fixed_angle`.

**H774-E36. The example total spin is `O(s^4)`.**
*Hypotheses:* `1 <= g <= 2`, `s >= 3`, `L = (g/3, 2g/3, 2g/3 - 32s^2/9)`.
*Conclusion:* `|L|^2 <= 16 s^4`.
*Step:* `|L|^2 = 5g^2/9 - 128 g s^2/27 + 1024 s^4/81`; the middle term is negative and
`5g^2/9 <= 20/9`, so `|L|^2 <= 20/9 + 1024 s^4/81 <= 16 s^4` for `s >= 3`.
*Route:* `show`; polynomial identity with certificate `s^4 - 81`. Program
`example_total_spin_is_large`.

**H774-E37. The example `p^2` is bounded below.**
*Hypotheses:* `s >= 3`, `L2 > 0`, `pp L2 = 64/27`, `L2 <= 16 s^4`.
*Conclusion:* `pp >= 4/(27 s^4)`, equivalently `27 pp s^4 >= 4`.
*Step:* `pp = 64/(27 L2) >= 64/(27 * 16 s^4) = 4/(27 s^4)`.
*Route:* `show`; quotient and order. Program `example_p_squared_from_below`.

**H774-E38. The reciprocal-distance gap.**
*Hypotheses:* `R > x >= 0`, `d - R <= x`, `R - d <= x`.
*Conclusion:* `|1/d - 1/R| <= x/((R - x) R)`.
*Step:* `|1/d - 1/R| = |R - d|/(d R) <= x/(d R)` and `d >= R - x`, so `1/d <= 1/(R - x)`.
*Route:* `show`; rational identity and order. Program `reciprocal_distance_gap`.

**H774-E39. The example coupling is tiny.**
*Hypotheses:* `s >= 3`, `0 < r <= 2`, `R = 8s^4/3`, `bound = 2(1/3) r/((R - r)R)`.
*Conclusion:* `bound <= 3/(8 s^8)`.
*Step:* `r <= 2` and `R - r >= R/2` (as `R >= 4`) give
`bound <= (4/3)/((R/2)R) = 8/(3R^2) = 3/(8s^8)`.
*Route:* `show`; rational identity with certificate `s^4 - 81`. Program
`example_coupling_is_tiny`.

**H774-E40. The example energy excess is small.**
*Hypotheses:* `0 < t <= 1/3`, `e = t^5`, `g = 1 + e`, `excess = (g^2 - 1)/(2g^2)`.
*Conclusion:* `0 < excess <= 3e/2`, `excess > 3t^8/8`, `3e/2 + 3t^8/8 <= 2t^5`.
*Step:* `g^2 - 1 = 2e + e^2 <= 3e` and `g >= 1`; `excess >= e/(1+e)^2 > 3t^8/8`; and
`3t^8/8 <= t^5/2` because `3t^3 <= 4`.
*Route:* `show`; rational identity and order. Program `example_energy_excess`.

**H774-E41. The example excess is below `eta p^2`.**
*Hypotheses:* `t > 0`, `eta > 0`, `27 t <= 2 eta`, `|x| <= 2 t^5`, `27 pp >= 4 t^4`.
*Conclusion:* `|x| <= eta pp`.
*Step:* `eta pp >= eta 4t^4/27 >= (4/27)(27t/2)t^4 = 2t^5 >= |x|`.
*Route:* `show`; multiplication and order. Program
`example_energy_excess_is_below_eta_p_squared`.

**H774-E42. The example launch table's arithmetic rows.**
*Hypotheses:* `mu = 1/2`, `c0 = 2/9`, `T = 8/3`, `zz = 8/3`.
*Conclusion:* `T >= mu`, `zz mu^2 <= 1`, `2/9 >= c0`, `1/3 >= c0`.
*Step:* `8/3 >= 1/2`; `(8/3)(1/4) = 2/3 <= 1`; `2/9 >= 2/9`; `1/3 >= 2/9`.
*Route:* equality and order checks. Program `example_meets_the_launch_conditions` (arithmetic
clauses only).

## 3. Already machine-checked, not open obligations

The program h774-apsidal-angle-contradiction.chem.py already closes E02 to E06, E08, E10 to E12,
E19 to E21, E24 to E27, E29 to E41, and the arithmetic clauses of E42, as the theorems named in
the rows. It runs to `not finished (37 theorems; resting 2 on sorry, 30 on assumptions)`. E01,
E07, E09, E13 to E18, E22, E23, E28 and E42 are the same kind of finite step and are not yet
written as separate program theorems; none is a dynamical claim. Every row is an implication
between explicit finite expressions, so each is ready for a chemlean `show` in its own program.

## 4. Dropped pieces, with reasons

- **D01. J1, the note 100 alignment at the launch** (program `note_100_alignment_at_the_launch`,
  the named sorry). The conclusion `k x A -> 0` from `P -> oo`, `E + 1/2 = o(1/P)`, `|A| -> 1`
  and a safe future is a hand argument of note 100 sections 2 and 3, resting on note 95 (5), (6)
  and note 89 (3), which h774 marks unread. A cited mathematical source plus a read-only join
  plus external analysis. Ineligible. E11 to E18 and E19 to E25 keep only the finite algebra that
  the argument consumes; they do not assert its conclusion.
- **D02. J5, the contradiction sequence.** NOHIT, the positive sign, and a safe future that
  reaches the window of note 100 section 3 are hypotheses of note 187 section 5 and note 185.
  h774 does not prove recurrence. A read-only join. Ineligible.
- **D03. J2, the definitions.** Identifying `A, B, h, s, L, E, Psi, p, B_physical` and the scaled
  variables `N = Y/S`, `z = sqrt(S) V`, `w = N.z`, `T = |N x z|^2` with the physical launch state
  is a read join across notes 95, 183, 185 and 186. The algebra after the definitions is eligible;
  the identification is not.
- **D04. J3, the list of launch conditions.** That the conditions of notes 186 section 1 and 187
  section 1 are exactly the table of h774 section 6 is a read join. No program checks the list is
  complete. The table's individual arithmetic is E42; the verdict "these are all the conditions"
  is ineligible.
- **D05. J4, the distance triangle inequalities.** `|d1 - R| <= beta r` and `|d2 - R| <= alpha r`
  are recorded as a join by reading. The reciprocal algebra after them is E38; the geometric
  bound is ineligible.
- **D06. The height bound `height <= S^B`, `B = 3`.** h774 states this row is by hand: `g^2` has
  denominator `s^10` and the centre-of-mass shift multiplies by fixed fractions. A hand estimate,
  external analysis. Ineligible.
- **D07. Every limit and asymptotic statement.** `s -> 1`, `s -> -1` impossible, `P -> oo`,
  `|A| -> 1`, `E + 1/2 = o(1/P)`, `|b|/p^2 -> 0`, `k x A -> 0`, `c = o(1)`, `S -> oo`,
  `eta -> 0`, and nonemptiness for every `S_0`. These quantify over sequences and use external
  analysis (and, for `|b| = o(p^2)`, note 100 section 2). Ineligible; the eligible rows give only
  the finite inequalities from which such limits would be read.
- **D08. The trigonometric nonvanishing in note 100 section 3.** "Neither component of `A` is
  identically zero during a nontrivial rotation" writes `A.e = a cos(theta) + b sin(theta)` and
  uses the turning rate `c`. Symbolic trigonometry (A15) and a read join. Ineligible; E23 keeps
  only the algebraic fact `X != 0` when `A != 0`.
- **D09. The compactness step.** Passing to a convergent subsequence, then getting `c = o(1)` and
  `k x A = o(1)` uniformly on the window, is external analysis. Ineligible.
- **D10. The final contradiction assembly.** Program `the_apsidal_family_contradicts_alignment`
  composes E06, E16, E17, E18, E27, E26, E28, E29 with the J1 sorry. The clash of the lower bound
  `c0^2/4` with the limit `k x A -> 0` is a limit argument, and the assembly's conclusion is the
  open claim itself. Ineligible as an obligation; no eligible row asserts `k x A -> 0`.
- **D11. The assembled "the family is nonempty".** The claim that the example meets every launch
  condition, and that for each `eta` and `S_0` there is a member with `S > S_0`, depends on D04,
  D05 and D06 and on the limit `S -> oo`. The individual exact-rational identities are E30 to E42;
  the assembled verdict is a read join and is ineligible.
- **D12. The coupling definition and its physical bound.** `Psi = lambda[alpha/|Y + beta q| +
  beta/|Y - alpha q| - 1/R]` is J2 (note 95), and the two distance bounds are J4. Ineligible as a
  derivation; E38 and E39 keep only the rational gap and the rational bound.
- **D13. Any route through A06, A15, or wave-integral composition.** No eligible row performs a
  definite integral, uses a symbolic angle, a trigonometric parametrisation, or a phase average.
  Such a route is excluded by the round rule.
- **D14. Cited sources.** Notes 187, 186, 100, 185, 95, 183 and 89 are quoted; the leaf marks
  note 95 (5), (6) and note 89 (3) unread. No outside paper is used. A quoted result supports no
  eligible row; every eligible row is re-derived here as finite algebra.
- **D15. Numerical evidence and floats.** h774 states no float run. All example values are exact
  rationals and the identities are exact algebra, not numerical evidence; no row rests on a float,
  a sampling, or an order test.
- **D16. The outcome sentence of section 6.** "If J1 holds, no safe future reaches the window",
  and the comparison with note 100 section 6 and note 186 section 7, rest on D01 and D02 and on
  other examples. Prose, not an obligation.
- **D17. The section 8 precision points.** `A = sN` exactly, `s -> 1` from the launch bound alone,
  and the remark that only `|nl| >= c0` is used are corrections to the text of note 187. Their
  finite content is E06, E17 and E28; the limit `s -> 1` is D07. No separate obligation.

## 5. What the eligible rows give, and what they do not

- They give the **finite skeleton** of h774: the apsidal reduction `A = sN` and its norm (E01 to
  E09), the conic cross-check (E10), the note 100 hypothesis arithmetic `P`, `p`, `P` and the
  energy excess (E11 to E15), the launch bound on `T` and the scalar (E16 to E18), the note 100
  section 3 bracket and its case split (E19 to E25), the transverse and alignment-defect bounds
  (E26 to E29), and every exact-rational number of the example launch (E30 to E42).
- They do **not** prove h774. The missing inputs are exactly the dropped ones: the alignment
  conclusion R1 (D01), the reach-and-recurrence join R2 (D02), the definitions and launch list
  (D03, D04), the distance join (D05), the height bound (D06), the limits and compactness (D07,
  D09), the trigonometric nonvanishing (D08), and the final assembly (D10). No eligible row
  asserts `k x A -> 0` or that a safe future reaches the window.
- **No strict closure.** `strict_closed` is not asserted. h774 remains `proved-conditional` on R1
  and R2; H774 under H77, and parent H7, stay open.
