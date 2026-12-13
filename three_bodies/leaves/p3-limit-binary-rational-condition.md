# P3: can the equality rho_inf = d be excluded by note 132?

Status: **reduced**. The route as stated is **invalid** (section 3). The premise "a_inf and e_inf
are algebraic of controlled height" is not an extra hypothesis: under the equality it is true
and explicit (section 2, proved under H1 to H5). What the route needs next is a statement about
the record X(R) that nothing here gives, and it is named as one `sorry` (section 5).
The equality is neither excluded nor shown possible.

## Joins by reading, and sources

- Note 132, all: **read**. Its proof (sections 1 to 4) is **not audited**. It is conditional on
  "the proposed first-leg results" (notes 125, 126, and 177 or 179 for equal masses).
- `p3-limit-binary-exists.md`, sections 1 to 4: **read**. Its hypotheses H1 to H5 and its
  theorem are used as given. It is itself proved-conditional.
- `p3-strict-limit-clearance.md`, start: **read**.
- Note 126, sections 3 and 4 (statements about unequal masses): **read**. Note 178, first page:
  **read**. Note 179, first 30 lines and last 15: **read**, proof **not read**. It uses
  standard results from Sutherland's MIT lecture notes, whose statements it read and whose
  proofs it did not check. Nothing here rests on 179 beyond its stated claim.
- Notes 41, 122, 125, 131: **not read**. Used only as quoted inside note 132.
- No literature, no float run.
- J1. Hypotheses H1 to H5 of `p3-limit-binary-exists.md` (zero-speed departure). Taken as given.
- J2. Conservation of total energy and the Jacobi split of the energy. Textbook. The split is
  checked at rational samples in the `.chem.py` file. Samples are not a proof of the identity.
- J3. The size `R^(-3/2)` of the element error is the upper bound of the P3a leaf. That it is
  attained is hand, leading order, unproved (P3a section 6).
- J4. The phase and angle argument of section 3 is by hand. It is a reason, not a theorem.

## 1. The statement as given, and the corrections

The lemma says: for a rational start, `rho_inf = d` cannot occur with `a_inf`, `e_inf` algebraic of
controlled height, because the crossing records `X` of note 132 stay farther than `R^(-C)` from
every real algebraic tuple of degree at most D and height at most `R^H`.

1. **Hypothesis not needed.** Under the equality, `a_inf` and `e_inf` are fixed algebraic
   numbers (section 2). Their height is a constant, so it is `<= R^H` for large R. Nothing is
   assumed.
2. **The "because" does not follow.** Closeness of `a, e` to algebraic limits is not closeness
   of `X(R)` to an algebraic 4-tuple at precision `R^(-C)`. Section 3 gives three reasons.
3. **Hypotheses of note 132 that are not proved** are listed in section 4.
4. **"Equal inner masses"** is not a change to the lemma but to note 132. The algebra of
   section 2 does not use the masses at all. The exclusion for equal masses is note 179 (proof
   unread here).
5. **"M = infinity, last leg only"** is already inside note 132: it states zero-speed departures
   with `M = infinity`, so `M >= R^C` holds for every C. No extension is needed there. The
   needed input is that the limit vector `A_inf` has norm `e_inf > 0`, so that (2) of note 132
   holds from some R on with `eta < e_inf/2`. That is the P3a limit, error `R^(-3/2)`.

## 2. Part A (proved under H1 to H5): the equality fixes the limit elements

Notation as in P3a. `m = m1 + m2` (the pair whose periapse is `rho`), `M_in = m1 m2 / m`,
`E` the total energy, `eps = |u|^2/2 - m/r` the inner energy. `E` is algebraic for a rational
start (sums of three square roots of rationals, degree at most 8).

**A1. `eps_inf = E / M_in`, so `a_inf = m1 m2 / (2 |E|)`.**
The Jacobi split is exact:

    E = M_in eps + (M_out/2)|Y'|^2 - m3 (m1/rho1 + m2/rho2).

Along the departure `R' -> 0` (H2) and `|Y' - R' N| = |h|/R <= H/R -> 0` (P3a, `|h| <= H`), so
`|Y'| -> 0`. Also `rho_i >= R - r >= 7R/8 -> infinity`. Hence `M_in eps -> E`. By P3a (d) the limit
`eps_inf` exists, so it equals `E / M_in`. With `a_inf = m/(2|eps_inf|)` this is `m1 m2/(2|E|)`.
Checked in the `.chem.py` file (`the_limit_semi_major_axis_is_fixed_by_the_energy`).
This sharpens P3a (e), which only gave `|eps_inf| >= |E|/(2 M_in)`.

**A2. Under `rho_inf = d`: `e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2)`.**
Since `rho_inf = a_inf (1 - e_inf)`. So `e_inf` is algebraic, of degree at most that of E, and
of fixed height.

**A3. Circular or not is decided by the data.** `e_inf > 0` iff `2 d |E| < m1 m2`. And
`e_inf >= 0` iff `2 d |E| <= m1 m2`. If `2 d |E| > m1 m2` then `rho_inf <= a_inf < d`, and
equality is impossible. The case `2 d |E| = m1 m2` is the circular limit, with `a_inf = d`.
It is not covered by note 132 and belongs to r6.

**A4. `s_inf^2 = m^2 (1 - e_inf^2) / (2 |eps_inf|)`** is also algebraic. So is `h_inf` up to the sign
choice, by `L = M_in s + M_out h`. (Planar: signed scalars, no choice. Spatial: only
`|s_inf|` and the norm relation are fixed.)

Consequence: **for a departure that meets the equality, everything in the limit binary except the
phase and the apse angle is a fixed algebraic number.** A generic departure has `e_inf` not
known to be algebraic at all (`s_inf` depends on the angular momentum exchange). So algebraicity of
`e_inf` is a real feature of the equality case, though not by itself an obstruction.

## 3. Why the route does not close

Note 132 says `X(R) = (q.e, q.Je, u.e, u.Je)` at integer R is farther than `R^(-C)` from
algebraic tuples. For a contradiction with the equality one would need the opposite: some
integer R with an algebraic tuple within `R^(-C)`. The equality gives only A1 to A4. Three gaps.

1. **Precision.** The elements at radius R differ from their limits by `O(R^(-3/2))` (P3a (d)).
   The `R^(-C)` of note 132 has `C >= 3` (its section 2 asks `C >= 3`, and section 3 asks
   `C > p + 3`). Since `R^(-C) < R^(-3/2)` for `R > 1`, the algebraic limit is not within the
   distance in question of the true state. The element error is only a bound from above. P3a
   section 6 argues that `R^(-3/2)` is expected to be sharp (hand, leading order). So even the
   *elements at R* are not claimed to be near algebraic numbers at precision `R^(-C)`.
   Checked: `x^6 < x^3` for `0 < x < 1` (chemlean file).
2. **Phase.** `X(R)` depends on the mean anomaly at the time `t(R)` of the crossing of radius R.
   That time is `t(R) = t_0 + int dR/R'`, with an integration constant from the whole
   history and a transcendental integral. The phase advances by `n dR / R'`, which grows like
   `R^(1/2)` per unit radius, so no fixed algebraic relation tracks it. Equality of
   `rho_inf` with `d` places no constraint on the phase.
3. **Frame.** The record is in the frame of `e = Y/R`. The direction `N` converges only at
   rate `R^(-1/2)` (P3a (f)). So the angle between the apse line and `e` is the limit angle
   `psi_inf` (unconstrained by the equality) plus an `O(R^(-1/2))` term.

Heuristic count (not a proof): algebraic 4-tuples of degree at most D and height at most `R^H`
form a net of spacing about `R^(-H(D+1))` in the unit box, and note 132 chooses `C` above that
spacing. So its exclusion looks like a no-accidental-approach statement for any orbit. It does
not distinguish orbits with the equality from other orbits. That agrees with what the
`.chem.py` shows: the premise of the route is true and yields no contrast.

**Conclusion.** The derivation fails. The proposition "equality is impossible" may still be true or
false. It cannot be derived from note 132 plus algebraic `a_inf`, `e_inf`.

## 4. Hypotheses of note 132 that are not proved here

For the equality case with `d < a_inf` (noncircular), the following must hold. Each is stated by
note 132 or its dependencies, and **none is proved in this repository**.

- (H132-a) The proposed first-leg theorems of notes 125 and 126 (planar, unequal masses),
  177/178 (space), and 179 (equal masses). Hand, unaudited. The statement of 126 says
  "unequal inner masses" explicitly. Exact equality is excluded there and handled only by 179.
- (H132-b) Note 131, section 2: a clock order p with `|J_p| > 2 error_p`. Not read.
- (H132-c) Note 41, the matched limits `R'' = -K/R^2 + O(R^(-3))` and the visit structure. P3a
  gives its own proof of the zero-speed part (conditional, H1 to H5).
- (H132-d) Spin bounded away from zero on crossings: note 132 proves it by a limit argument.
  Under H1 to H5 P3a gives `|s_inf| >= sigma/2` directly (conditional on H4).
- (H132-e) A positive distance floor for all time. For the departure it follows from no
  collision (H5) and `r >= a(1 - e) -> d > 0`; this is a join by reading.
- (H132-f) Algebraic `E` and `L`. True for a rational start (J2), so not open.
- (H132-g) Fixed unequal masses (or note 179).

The conclusion of 132 is also **conditional on the orbit being a zero-speed departure**, which is
the P2 equality-set question, not shown here.

## 5. The smaller statements

- **A (proved under H1 to H5).** Section 2: `a_inf = m1 m2/(2|E|)`; under `rho_inf = d`,
  `e_inf = 1 - 2d|E|/(m1 m2)` and noncircular is `2d|E| < m1 m2`.
- **B (corrected lemma).** Under H1 to H5, a rational start and `rho_inf = d`: `a_inf, e_inf, |s_inf|`
  are fixed algebraic numbers (A). Note 132 then reads: the record `X(R)` is not within `R^(-C)`
  of an algebraic tuple. These two facts are consistent and independent.
- **C (named `sorry`: `H_phase`).** Needed for the original route: under the equality, for
  infinitely many (or a long range of) integer R, `X(R)` is within `R^(-C)` of an algebraic tuple
  of degree at most D and height at most `R^H`. Not implied by A, not shown, and section 3
  gives reasons to expect it to be false. If it is false the route cannot work at all.
- **D (open).** Exclude the equality by another means: for instance a refinement showing the
  record near the stable manifold carries extra algebraic constraints (P2). Not attempted.

## 6. Checks

`uv run chemlean three_bodies/leaves/p3-limit-binary-rational-condition.chem.py` finishes with 7
theorems, one resting on a `sorry` (`H_phase`) and the rest on stated assumptions only. The
checks are: the Jacobi split at rational samples, the algebra of A1 to A4, and `x^6 < x^3`.
`--sorries` lists the single `sorry`. Nothing is a float run. The hand parts (the limits, the
phase argument) are not checked by any program.
