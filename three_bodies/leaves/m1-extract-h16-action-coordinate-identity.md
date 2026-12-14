# m1-extract-h16-action-coordinate-identity: mechanical micro-ledger for h16 under H1

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child `h16-action-coordinate-identity` under parent **H1** into
elementary obligations with one proof step each, and it names every piece that is not
eligible and why. It claims no strict closure.

## Sources read

- [`h16-action-coordinate-identity.md`](h16-action-coordinate-identity.md) and
  [`h16-action-coordinate-identity.chem.py`](h16-action-coordinate-identity.chem.py), the
  whole child.
- [`H-README.md`](H-README.md), the H1 leaf table, which records the status
  `proved-conditional`, the joins J1 to J6, and the corrections to the band
  `[d/4, 24d]`, `d < rho K/48` and the `O(p^7)` scaled-binding rate.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child as an H1 leaf,
  non-strict.
- The directly linked blocker ledger: [`h21-equivariant-normal-form.md`](h21-equivariant-normal-form.md)
  header and joins, and [`notes/183-b-polar-torque.md`](../notes/183-b-polar-torque.md)
  section 1 opening. These are the source of join J1 and of the `sorry` the child holds.

I opened no other leaf for this ledger. The child names note 184 section 1, note 95, and
H21; all three are read or quoted joins, and none is a program-checked dependency. chemlean's
`docs/specs/language.md` and `src/chemlean/prover.py` were inspected only to decide which
steps the current prover can show.

## The exact remaining claim of h16

Write `f = -rho B_phys / p^2` with `B_phys = |V|^2/2 - K/R` at the physical point, and
`t = (I-1)/p^2` with `I` the transformed action of the H21 estimate (1). Fix `d > 0` small
and take `p` small for that `d`. Then, uniformly on the wider band,

1. **(A)** `f = t - (E+1/2)/p^2 + O_d(p^2)`.
2. **(B)** With `Z = (E+1/2)/p^2`: if `|Z| <= d/4` and `f` traverses `[d,6d]` from above,
   then `t` traverses `[2d,5d]` from above and stays in `[d/2, 13d/2]` meanwhile.
3. **(C)** For every fixed `N` there is `n` so that `t` changes by `O_d(p^N)` over one outer
   revolution, or any part of one.

The child's proof uses the H21 normal form (1) and the joins J1 to J6. The scalar skeleton
below is what can be stated and, for the rows marked `shown`, what the child's program already
checks. The assembly of (A), the existence of the traverse in (B), and the drift bound in (C)
all consume read-only joins and are DROPPED in the last section.

## Eligible obligations

Every row is a self-contained implication over the reals. Hypotheses are exact scalar
antecedents; no row assumes (A), (B), (C), the normal form (1), or its own conclusion. The
`supplies` column says which part of the claim the row feeds. In the route column, `shown`
means the exact theorem is already checked by `h16-action-coordinate-identity.chem.py` (which
reports 13 theorems, 12 shown and one `sorry`), and `rule` means the row composes the same
order, division and substitution rules those theorems use; `rule` rows were not separately
run, since this extraction writes no program.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H16-01 | `x >= 0` | `(1+x)^2 * (1-2x) <= 1` | expand `(1+x)^2(1-2x) = 1 - 3x^2 - 2x^3`; `x^2 >= 0` and `x^3 >= 0` make the excess at most zero | (A), upper error on `x >= 0` | shown · `action_expansion_lower_side` |
| H16-02 | `x >= 0` | `(1+x)^2 * (1-2x+3x^2) >= 1` | expand `(1+x)^2(1-2x+3x^2) = 1 + 4x^3 + 3x^4`; both added terms are nonnegative | (A), lower error on `x >= 0` | shown · `action_expansion_upper_side` |
| H16-03 | `x >= -3/2` | `(1+x)^2 * (1-2x) <= 1` | expand `= 1 - x^2(3+2x)`; here `x^2 >= 0` and `3+2x >= 0`, so the excess is at most zero | (A), upper error on `-1/2 <= x <= 0` | shown · `action_expansion_lower_side_any_sign` |
| H16-04 | `-1/2 <= x <= 0` | `(1+x)^2 * (1-2x+12x^2) >= 1` | expand `= 1 + x^2(9+22x+12x^2)`; on this interval `9+22x+12x^2 >= 1`, so the added term is nonnegative | (A), lower error on `-1/2 <= x <= 0` | shown · `action_expansion_upper_side_negative_x` |
| H16-05 | `x >= 0`, `I = 1+x` | with `e1 = -1/(2*I^2) - x + 1/2`: `-(3/2)*x^2 <= e1 <= 0` | divide H16-01 and H16-02 by `I^2 = (1+x)^2 > 0`, multiply by `-1/2`, subtract `x - 1/2` | (A), `\|e1\| <= 3x^2/2` on `x >= 0` | rule · H16-01, H16-02 with positive division, as in `tide_over_p_squared_is_p_fourth` |
| H16-06 | `-1/2 <= x <= 0`, `I = 1+x` | with `e1 = -1/(2*I^2) - x + 1/2`: `-6*x^2 <= e1 <= 0` | divide H16-03 and H16-04 by `I^2 > 0`, multiply by `-1/2`, subtract `x - 1/2` | (A), `\|e1\| <= 6x^2` on `-1/2 <= x <= 0` | rule · H16-03, H16-04 with positive division |
| H16-07 | `I > 0` | `2*I^2 * (-1/(2*I^2) + 1/2) = I^2 - 1` | distribute: `2I^2*(-1/(2I^2)) = -1` and `2I^2*(1/2) = I^2`; `I^2 != 0` | (A), Kepler energy rewritten | shown · `energy_of_circular_kepler_in_action` |
| H16-08 | `C > 0`, `0 < p <= 1`, `0 <= Psi`, `Psi <= C*p^6` | `Psi/p^2 <= C*p^4` and `C*p^4 <= C*p^2` | divide the `Psi` bound by `p^2 > 0`; `p^2 <= 1` and `C > 0` give the second | (A), tide error `O(p^4)` | shown · `tide_over_p_squared_is_p_fourth` |
| H16-09 | `Lip > 0`, `0 < p <= 1`, `0 <= dB`, `dB <= p^2*(Lip*p^7)` | `dB/p^2 <= Lip*p^7` and `Lip*p^7 <= Lip*p^2` | divide by `p^2 > 0`; `p^5 <= 1` and `Lip > 0` give the second | (A), outer-shift error | shown · `outer_shift_gives_p_seventh` |
| H16-10 | `d > 0`, `-d/4 <= Z <= d/4`, `-d/4 <= e <= d/4` | `-d/2 <= Z + e <= d/2` | add the two lower bounds, and the two upper bounds | (B), `\|t-f\| <= d/2` with `off = Z+e` | rule · order addition, as in `traverse_of_f_gives_traverse_of_t` |
| H16-11 | `d > 0`, `-d/2 <= off <= d/2`, `d <= f <= 6d`, `t = f + off` | `d/2 <= t` and `t <= 13d/2` | substitute `t = f+off`; `d - d/2 = d/2` and `6d + d/2 = 13d/2` | (B), containment and wider band | shown · `traverse_of_f_gives_traverse_of_t` |
| H16-12 | `d > 0`, `-d/2 <= off <= d/2` | `6d + off > 5d` | `off >= -d/2` gives `6d + off >= 11d/2 > 5d` | (B), top endpoint above `5d` | shown · `top_endpoint_lands_above_five_d` |
| H16-13 | `d > 0`, `-d/2 <= off <= d/2` | `d + off < 2d` | `off <= d/2` gives `d + off <= 3d/2 < 2d` | (B), bottom endpoint below `2d` | shown · `bottom_endpoint_lands_below_two_d` |
| H16-14 | `d > 0` | `13d/2 <= 12d` | `13/2 = 6.5 <= 12`; multiply by `d > 0` | (B), `[d/2,13d/2]` sits in `[d/2,12d]` | rule · order multiplication by a positive |
| H16-15 | `p > 0` | `p^17 / p^3 / p^2 = p^12` | exponents: `17 - 3 - 2 = 12` | (C) at `n = 17`, `N = 12` | shown · `drift_per_revolution_exponent` |
| H16-16 | `p > 0` | `p^6/p^5 = p` and `p^7/p^5 = p^2` | exponents: `6-5 = 1` and `7-5 = 2` | (C) at `n = N+5` for `N = 1,2` | shown · `drift_exponent_general` |
| H16-17 | `p > 0`, `x = p^2 * t` | `t = x / p^2` | divide `x = p^2 t` by `p^2 > 0` | (A) and (C), `x` and `t` interchanged | rule · positive-division substitution |
| H16-18 | `rho > 0`, `K > 0`, `0 < d`, `48d < rho*K` | `24d/rho < K/2` | multiply `48d < rho K` by `1/(2rho) > 0` | section 5.4, band top below `K/2` | rule · order multiplication by a positive |
| H16-19 | `d > 0`, `C > 0`, `-C*p^2 <= e <= C*p^2`, `C*p^2 <= d/4` | `-d/4 <= e <= d/4` | transitivity of order | (B), smallness of `e` | rule · order transitivity |

H16-05 and H16-06 together cover every sign of `x` in the expansion: `x >= 0` and
`-1/2 <= x <= 0`. H16-03 also covers the lower side on the negative branch; H16-04 is the
sharper upper side needed there. H16-10 encodes the reviewed correction `|Z| <= d/4` (not
`d/2`): with `|e| <= d/4`, the offset is at most `d/2`, so the `d/4` split is essential, not
cosmetic.

## Coverage of the claim

- **(A).** H16-01 to H16-07 give the two-sided expansion of `-1/(2I^2)` and the error
  `e1`. H16-08 gives the tide term's order after division by `p^2`. H16-09 gives the scalar
  order of an outer-variable shift once a shift `dB` is supplied. H16-17 supplies `t = x/p^2`.
  The premise (1), the solve for `rho B`, the summation of the four error sizes, and the
  comparison of transformed `B` with physical `B_phys` are D-H21, D-SOLVE, D-ERROR-ASSEMBLY
  and D-J6. So the eligible rows supply the algebra of (A) but do not prove (A).
- **(B).** H16-10 turns `|Z|,|e| <= d/4` into `|t-f| <= d/2`. H16-12 and H16-13 place the
  endpoints above `5d` and below `2d`. H16-11 keeps `t` in `[d/2,13d/2]`, and H16-14 puts
  that interval inside the wider band `[d/2,12d]`. The continuity of `t`, the intermediate
  value theorem, the last/first crossing selection and the "from above" direction are D-J5.
  The hypothesis `|Z| <= d/4` is a scalar antecedent and is not derived here; in the child it
  comes from the contradiction sequence, which is D-DYNAMICS.
- **(C).** H16-15 and H16-16 check the exponent arithmetic `n - 3 - 2 = n - 5` at the stated
  instances, and H16-17 carries `|Delta I|` to `|Delta t|`. The input bounds
  `dI/dt = O(p^n)` (J3 and the derivative estimate of J1) and the period `O(p^-3)` (J4) are
  D-J3, D-J1 and D-J4. The general symbolic exponent identity is D-EXP-SCHEMA. No total drift
  over many revolutions is claimed; that is D-MANY-REV.
- **Section 5.1.** The transformed `I` differs from physical `sqrt(a)` by `O(p^6)`, so physical
  `t` differs by `O(p^4`); this comparison is D-PHYSICAL-I.
- **Section 5.4.** H16-18 is the pure arithmetic of `d < rho K/48`. The bound on `b1` and the
  lower edge `b0 = d/(4rho)` come from note 183, which is D-H21.

Every clause of the claim is either an eligible row or a named dropped piece below. Nothing
is left unaccounted for.

## DROPPED (ineligible, with reason)

**D-H21 (join J1).** The normal form (1) `E = -1/(2I^2) + rho B - <Psi> + p^12 D + R_n` with
`R_n = O(p^n)` and derivative estimates, on the wider band, together with the rotation-
equivariant canonical change that moves the inner variables by `O(p^6)` and the scaled outer
variables by `O(p^7)`. Reason: this is the H21 black box. The child holds it as the `sorry`
`estimates_of_one_h21_remainder` and reads it from note 183 section 1; H21's own J1, J2 and J4
are hand or textbook joins there, and the cited textbook was not read. It is a cited
mathematical source and an unproved read-only join. The domain `[d/4,24d]` of section 5.2
belongs to this same join.

**D-J2.** `Psi = O(p^6)` on the band, the quadrupole size. Reason: read from note 184
section 1 and explicitly not rechecked. H16-08 keeps only the scalar consequence once the
size is granted; the size itself is dropped.

**D-J3.** The Hamilton equation `dI/dt = -(1/m0) dE/dlambda`, up to the fixed mass factor.
Reason: read join from the units of note 95, not rechecked.

**D-J4.** One outer revolution takes `O(p^-3)` physical time on the band. Reason: read from
note 183 section 1, not rechecked. It is the time factor in (C).

**D-J5.** While `f` lies in the band the orbit stays in the domain of the change, `t` is
continuous along it, and the traverse exists from above. Reason: hand join. The intermediate
value theorem, the last/first crossing selection, and the "from above" monotonicity are
external one-variable analysis. H16-11 to H16-13 keep only the endpoint arithmetic; they do
not produce the traverse.

**D-J6.** The scaled outer energy `B_s = B/p^2` has a bounded gradient on the band, so a
`O(p^7)` move of the scaled outer variables changes `B_phys` by `O(p^7)` and
`|B' - B_phys|/p^2 = O(p^7)`. Reason: hand join, and it consumes the `O(p^7)` half of J1.
H16-09 keeps only the arithmetic `dB/p^2 <= Lip p^7` once a `dB` is granted.

**D-SOLVE.** Solving (1) for `rho B`, the substitutions
`rho B = (E+1/2) - x - e1 + <Psi> - p^12 D - R_n`, division by `p^2` and change of sign.
Reason: the algebra is elementary, but its premise is (1), which is D-H21. It is dropped with
J1 rather than restated with a join as hypothesis.

**D-ERROR-ASSEMBLY.** Combining `e1/p^2 = O_d(p^2)`, `<Psi>/p^2 = O(p^4)`, `p^10 D` and
`R_n/p^2 = O(p^{n-2})` into one `O_d(p^2)` remainder, and concluding (A) uniformly on the
band. Reason: the triangle combination is elementary, but the sizes of `p^10 D` (D bounded)
and `R_n/p^2` (the `O(p^n)` remainder, `n >= 4`) are read from J1, and the physical comparison
is J6. The assembly's conclusion is (A) itself, so it is not restated as a hypothesis.

**D-PHYSICAL-I.** The transformed `I` differs from the physical `sqrt(a)` by `O(p^6)`, so the
physical `t` differs from the transformed `t` by `O(p^4)`, which is inside `O_d(p^2)`.
Reason: read join from section 5.1; the identity is asserted for the transformed action and
the transfer is not derived.

**D-DYNAMICS.** `Z` is a constant of motion, `t - f` is constant up to `O_d(p^2)`, and in the
contradiction sequence `E + 1/2 = o(p^2)` gives `Z -> 0` and hence `|Z| <= d/4` for large
`n`. Reason: dynamical facts about the flow and a limit statement, not scalar algebra. H16-10
takes `|Z| <= d/4` as a hypothesis and does not derive it.

**D-EXP-SCHEMA.** The general symbolic exponent identity `p^n / p^3 / p^2 = p^{n-5}` and
choosing `n = N + 5` for arbitrary fixed `N`. Reason: chemlean has no symbolic integer
exponent variables; only the concrete instances H16-15 and H16-16 are expressible. The schema
itself is outside the prover's fragment, not a mathematical gap.

**D-UNIFORMITY.** An effective `p0` or a size for the `O_d` constants, and the choice of `p`
small enough that `|e| <= d/4`. Reason: section 6 explicitly does not give one; an effective
threshold would need external analysis. H16-19 only records the arithmetic once `C p^2 <= d/4`
is granted.

**D-MANY-REV.** A total drift over many revolutions, or a bound uniform in the number of
revolutions. Reason: the child states (C) per revolution only and says H4 must not read it as
a total (section 4). It is outside this claim, not an obligation of it.

**D-NUM.** Any float run or numerical order test. Reason: the child uses none as proof, and
this ledger uses none. The 13-theorem count is a program report, not evidence for the claim.

**D-A06, D-A15, D-WAVE.** Empty for this child. h16 uses no definite integral or FTC (A06),
no symbolic trigonometry or `pi` (A15), and no wave-integral composition or phase averaging.

## What this does and does not do

This file isolates 19 eligible elementary obligations: 12 are the exact scalar theorems the
child's program already checks, and 7 compose the same order, division and substitution rules
and were not separately run. It does not prove (A), (B) or (C). The H21 normal form, the tide
size, the Hamilton equation, the period, the domain and continuity, the Lipschitz comparison,
the solve-for-`B` rearrangement, the error assembly, the physical-action transfer, the
dynamics and the general exponent schema remain in DROPPED, unweakened and unproved. No
existing file was edited and no chemlean program was written for this extraction. This is not
a strict closure.
