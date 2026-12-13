# r3-k3-twist-band-recentering: which chart the twist band lives in

Kind: reduction. Lemma for k3-twist. This is the second pass. It replaces the first pass (same file
name), and corrects three of its steps (section 7).

**Status: reduced.** The statement is partly right and partly mis-stated. The corrected statement
(section 1) is proved by hand and in `r3-k3-twist-band-recentering.chem.py` from four named joins:
S-SPLIT, POS, Z-LIP and C8-INV. The program has 16 theorems: 12 rest on assumptions, 4 are the named
sorries. `--sorries` lists exactly S-SPLIT, POS, Z-LIP, C8-INV.

## Joins made by reading, and sources

No program checks these joins.

* **S-SPLIT (read, hand join, not rederived).** On the periapsis section,

      t_B - t = p^4 Theta(t, z) + p^7 Theta1(lambda, t, z),

  with `Theta`, `Theta1` of class `C^8` on a **fixed** domain `|t| <= t1`, `z` in the fixed neighbourhood,
  `lambda` on the circle, norms at most `M`, free of `d`. Along the whole circuit `|t_B - t| <= M p^4 xi^3`.
  How I join it (section 2): note 185 (1) and (2), and note 183 (1). The `p^4` part is the inner mean of the
  quadrupole, which does not depend on `lambda`. The `p^7` part is the change of `B` under the canonical
  change, which does. The `C^8` claim with `d`-free norms in `t` (not in `s = t/d`) is the S-smooth join of
  `r3-k3-twist-chart-split`.
* **POS (read, conditional).** `Theta >= theta_m > 0` on that domain. Source: `r3-k3-twist-chart-split`
  section 1(b), `Theta = gamma W0^3/(2 q0) (1 + O(p))`, `W0 >= 1` near periapsis. That leaf rests this on
  its own sorries S-osc and J2. I cross-checked the **sign and the factor `W0^3`** a second way (section 2),
  with the inner mean of a circular quadrupole. That moment is textbook, **quoted from memory**. I did not
  check that the coefficient equals `gamma`.
* **Z-LIP (read).** The invariant graph `z_*(t)` is Lipschitz in `t` with a constant `L` free of `d`. Note
  185 section 3: "the implicit zero z_*(t) ... persist uniformly to t = 0". Used only in section 5.
* **C8-INV (standard, not written).** A `C^8` map `id + R` with `||R||_{C^8} <= eps <= eps0` has inverse
  `id + R'` with `||R'||_{C^8} <= C eps`. Faa di Bruno induction.
* **Sources read.** Note 185 sections 1 to 7 (**read**, not rederived). Note 183 sections 1 to 3 (**read**:
  the frame `k, m, f, g`, `c = k.m = O(p)`, `N = x f + y g`, section `theta = 0`, and (1)). Note 184
  section 3 (**read**: the chart `(lambda, t, z)`, `z = (u1, u2, phi, v)`, and the return map
  `(lambda, t, z) -> (lambda + omega, t, Z(t, z))` with `F` dropped). `r3-k3-twist-chart-split`
  (**read in full**). `r2-g2-corrected-interface-contract` section 3 (**read**: Step 1 to Step 3 and the drift
  bound `rho |B - B0| <= C_B p^6`). `r2-g2-p0-ledger-h41-h43` entry ii-b and TWIST-ERR (**read**).
  `r2-g2-scaled-secular-d-powers` sections 4.1 to 4.4 (**headings and formulas only**, read through grep).
* **Not reread.** h41 (B) and the h43 hypotheses. I take them as the contract and the ledger quote them.
* **No float run** was made in this pass.

## 1. The statement, corrected

Notation: `q = p^4`, `s = t/d`, `j = s`. The chart change is `Phi(lambda, t, z) = (lambda, t_B, z)`.

**Theorem (conditional on S-SPLIT, POS, Z-LIP, C8-INV).** Let `p` be small.

* **(i') No floor for the chart itself.** For **every** `d > 0` with `[d/2, 7d]` in the domain,
  `Phi = T o N`. Here `T(lambda, s, z) = (lambda, s + tau(z), z)` is a translation in `s` by
  `tau(z) = p^4 Theta(0, z)/d`, and `N = id + R` with `||R||_{C^8(lambda, s, z)} <= C (p^4 + p^7/d)`.
  So the slope `ds_B/ds` is `1 + O(p^4)`, `Phi` is monotone in `t` at fixed `(lambda, z)` for every `d`,
  and the twist at fixed `(lambda, z)` changes by a relative `O(p^4)`, with **no** `1/d`.
* **(i'') Bands.** If `d >= 8 M p^4`, the bands `{d <= t <= 6d}` and `{d <= t_B <= 6d}` each lie in the
  other's `[d/2, 7d]` window. Invariant circles and sets transfer exactly. The twist transfers with loss
  `O(p^4)`. Only a comparison with the model `Omega0(t) = K (rho/(2t))^(3/2)` evaluated **at `t_B`**
  loses the relative `p^4/d`, and that loss is attained (by POS).
* **(ii') Below the floor.** If `d < p^4 theta_m/12`, every point of the physical band
  `{d <= t_B <= 6d}` on the periapsis section has centred `t < 0`. The physical band is disjoint from
  the centred band, and from the whole H6 range `t > 0`. Also, along one circuit `t_B` moves by at least
  `p^4 theta_m/2` between the periapsis section and apocentre, while `t` does not move. So the set of
  centred values that "the physical band" picks out depends on where the section is put, and two choices
  give disjoint sets. And the C0 step `|B - B0|/|B0| <= 1/4` fails: the relative drift is at least `1/2`.

**Consequence.** h41 (B), C0 and h43 as written (in `t_B`, with `4 C_B p^4 <= d`) do not reach
`exp(-a/p^3) <= d <= p^4 theta_m/12`, and this is not a weakness of their proofs: in that range their band
is not in H6 at all. Re-based on the centred `t` of note 185, the chart floor goes away. On the tube the
`t_B` chart is also good after the constant translation, with a lower floor `d >= C p^7` (section 5).

### How this compares with the statement as posed

* (i) is **true**, and the near-identity part is stronger than posed: the `p^4/d` is a translation, not a
  distortion. The posed loss "relative `p^4/d`" is right for band position and for the comparison with
  `Omega0(t_B)`. It is wrong for the twist at fixed `z`, which loses `O(p^4)` (theorem
  `the_inverse_slope_is_within_four_m_q_of_one`).
* The hypothesis "`Theta~` in `C^8` in `(s, z)`, norm bounded independent of `d` after dividing by `d`"
  has one reading that is both true and useful: `Theta` is `C^8` in `(t, z)` with `d`-free norms (S-SPLIT).
  Then `Theta(ds, z) = Theta(0, z) + d s Theta_2(s, z)` with `Theta_2` bounded in `C^8(s, z)`. The part
  that is not divided by `d` is a function of `z` alone. That is `tau`.
* (ii) is **true** with "oscillates around the circuit" read **along the orbit** (from the section to
  apocentre and back). Read as "oscillates in `z` at a fixed section", it is **false on the tube** where
  h41 to h43 work (section 5), and it is not needed: the obstruction is a one-signed offset.

## 2. Where the shift comes from (the hand join S-SPLIT, made explicit)

From note 183 (1) the transformed energy is `E = -1/(2 I^2) + rho B - <Psi> + O(p^12)`. From note 185 (1),
`D(t) = [-1/(2 I^2) - E]/p^2`, with `I` the transformed inner action. The physical value is
`D_B = -rho B_phys/p^2`, and `t_B` solves `D(t_B) = D_B`. Subtract:

    D_B - D(t) = -<Psi>/p^2 + rho (B - B_phys)/p^2 + O(p^10) + (exp. small).

* **The `p^4` part.** `<Psi>` is the inner mean of the quadrupole, of size `p^6 xi^3`. It does not depend on
  the inner longitude `lambda` (note 185 (1): "U is independent of inner longitude"). On the section it is a
  function of `(t, z)`. Over `p^2` it is `p^4 xi^3` times a bounded smooth factor. That is `p^4 Theta`.
* **The `p^7` part.** Note 185 section 2: the changes of the scaled outer variables are `O(p^7 xi^4)`. With
  `B = p^2 (|zeta|^2/2 - K xi)` this moves `B` by `O(p^9)`, so `D_B` by `O(p^7)`. It comes from the
  first generator, which has zero mean in `lambda`, so it does depend on `lambda`. I claim only an upper
  bound for it. That is `p^7 Theta1`.
* **Sign and shape (cross-check of POS).** For a near-circular inner orbit (`|b| = O(p^2)`) the mean of
  `r_i r_j` is `(a^2/2)(delta_ij - k_i k_j)` (textbook, **quoted from memory**). So the mean of
  `r^2 P2(r.N)` is `(a^2/4)(1 - 3 (k.N)^2)`. At the section `theta = 0`, `N = f` and
  `k = c m + l f`, so `k.N = l = 1 - O(p^2)` (note 183 section 2). Then `<Psi> < 0`, so `D_B > D`, and
  `xi = W0/q0` gives the factor `W0^3`. This matches `r3-k3-twist-chart-split` (Theta) in sign and shape.
  I did not match the coefficient.
* **At apocentre** `W = 1 - e` and `1 - e^2 = 2 q0 D/(rho K)`, so `xi <= c d` there and
  `|t_B - t| <= M p^4 (c d)^3`. The physical binding at apocentre **is** the centred one, up to `p^4 d^3`.
  This is the remark at the end of note 185 section 2 ("useful at a remote turn"), and what section 6 there
  uses.

## 3. Proof of (i')

**The translation.** Put `tau(z) = p^4 Theta(0, z)/d`. Then

    s_B = s + tau(z) + R1 + R2,   R1 = p^4 (Theta(ds, z) - Theta(0, z))/d,   R2 = p^7 Theta1(lambda, ds, z)/d.

* `R1`: by the mean value theorem in `t`, `|Theta(ds, z) - Theta(0, z)| <= M d s`, so `|R1| <= 7 M p^4` for
  `s <= 7` (`the_part_left_after_the_translation_is_order_p4_in_s_units`). An `s`-derivative of order
  `k >= 1` is `p^4 d^(k-1) d_t^k Theta`, at most `M p^4`. A `z`-derivative is the same difference
  quotient for `d_z Theta`, at most `7 M p^4`. Mixed ones likewise. So `||R1||_{C^8} <= 7 M p^4`.
* `R2`: `|R2| <= M p^7/d`. Its `s`-derivatives carry `d^k`, so they are smaller. `lambda`- and
  `z`-derivatives are at most `M p^7/d`. So `||R2||_{C^8} <= M p^7/d`.
* `N = (lambda, s + R1 + R2, z)` and `T` add `tau(z)` to `s`. `T` is a `C^8` diffeomorphism with exact inverse
  (it fixes `z`). `N` is near the identity, and by C8-INV so is its inverse.

**Monotone for every `d`.** `ds_B/ds = 1 + p^4 Theta_t(ds, z) + p^7 Theta1_t`. With `4 M p^4 <= 1` this lies in
`[1/2, 3/2]` whatever `d` is (`the_slope_perturbation_has_no_one_over_d`). The first pass said the chart
stops being monotone below `d ~ p^4`. That came from treating `Theta` as `C^1` in `s` with `d`-free norm, which
gives `d_s` of size `p^4/d`. Under S-SPLIT `d_s Theta(ds, z) = d Theta_t`, and the `1/d` cancels.

**Twist.** Let `lambda'(lambda, s, z)` be the new longitude. In `t_B` at fixed `(lambda, z)`:
`d lambda'_B/d s_B = (d lambda'/ds) g_s` with `g_s = 1/(1 + x)`, `|x| <= 2 M p^4`. So the twist changes by a
relative factor within `4 M p^4` of 1 (`the_inverse_slope_is_within_four_m_q_of_one`). Sign kept. No `1/d`.

## 4. Proof of (i'') and (ii'): the bands

**Above the floor.** `|t_B - t| <= M p^4 + M p^7 <= 2 M p^4`, which is at most `d/4` once `d >= 8 M p^4`
(`the_shift_is_at_most_a_quarter_of_d_above_the_floor`). Then `t` in `[d, 6d]` gives `t_B` in `[d/2, 7d]`, and
the same computation the other way (`the_centred_band_maps_into_the_wide_physical_band`). Invariant sets of
`P` map to invariant sets of `Phi P Phi^-1`. `Phi` fixes `lambda` and `z`, so the rotation number on an
invariant circle is unchanged.

**What loses `p^4/d`.** The model slope `Omega0'(t)` is proportional to `t^(-5/2)`. If a leaf compares the
actual twist with `Omega0'(t_B)` instead of `Omega0'(t)`, the ratio is `(t_B/t)^(5/2) = (1 + x)^(5/2)`,
`x = (t_B - t)/t`. With `y = sqrt(1 + x) >= 1`, the identity

    y^5 - 1 - (5/2)(y^2 - 1) = (y - 1)^2 (y^3 + 2 y^2 + 3 y + 3/2)

gives `(1 + x)^(5/2) >= 1 + (5/2) x` (`the_model_slope_at_the_wrong_point_is_off_by_at_least_five_halves_x`).
By POS, `x >= (p^4 theta_m - M p^7)/(6d)` on the band. So the mismatch is at least about
`(5/12) theta_m p^4/d`. **This is TWIST-ERR's `p^4/d`, and it is attained.** It is a property of reading the
model at the wrong point, not of the map. This agrees with `r3-k3-twist-chart-split` (c), which states the
same for `omega` with exponent `3/2`.

**Below the floor.** At the periapsis section `t = t_B - p^4 Theta - p^7 Theta1`. If `t_B <= 6d` and
`6d + M p^7 < p^4 theta_m`, then `t < 0` (`below_the_floor_the_physical_band_has_negative_centred_t`). For small
`p` (`M p^3 <= theta_m/2`) this holds for every `d < p^4 theta_m/12`
(`the_floor_condition_is_met_for_d_below_a_fixed_multiple_of_p4`). The domain `|t| <= t1` of S-SPLIT contains
these `t`, since `p^4 M << t1`.

So below the floor the physical band is a band of **negative** centred `t`. That is the side where note 185
section 7 shows a recurrent orbit cannot stay. No statement about H6 (which is about `t` in `[d, 6d]`, `t > 0`)
can be read off a statement in that band.

**Section dependence (the oscillation, read along the circuit).** Fix one unperturbed circuit; `t` does not move
(note 184 section 3). At the periapsis section `t_B - t >= p^4 theta_m - M p^7`. At apocentre
`|t_B - t| <= M p^4 (c d)^3` (section 2). So `t_B` drops by at least `p^4 (theta_m - M c^3 d^3) - M p^7`
from periapsis to apocentre (`the_physical_value_moves_by_the_offset_between_periapsis_and_apocentre`). For
small `p` and `d` that is at least `p^4 theta_m/2`. A section at periapsis and one at apocentre then see the
centred windows `[d, 6d] - a` and `[d, 6d] - b` with `a - b >= p^4 theta_m/2`. Once `d < p^4 theta_m/10`
these are disjoint (`two_sections_see_disjoint_centred_windows`). This is the precise sense of "the physical band does not
contain a section-independent set of centred values", and "B_phys oscillates by about `p^4` in `D` units around
the circuit" is true, with the lower bound from POS. The first pass needed a separate lower bound LB here,
backed by a float run only. It is not needed: POS and the `xi^3` factor give it.

**C0 cannot be rescued below the floor.** C0 (contract section 3) uses `|B - B0|/|B0| <= 1/4` on the arc,
with `B0` at the start. In `D` units `-rho B0/p^2 = t + x` and at apocentre `-rho B/p^2 = t + y`, `x` and `y` the
two shifts. The relative drift is `(x - y)/(t + x)`, at least `1/2` once `x >= t + 2|y|`
(`the_relative_drift_of_the_osculating_binding_reaches_one_half`). Below the floor `x >= p^4 theta_m/2 > 6d + 2|y|`.
So the hypothesis `4 C_B p^4 <= d` of C0 is not an artefact of its proof: the osculating outer binding really
moves by more than its own size within one circuit. The physical return time below the floor has to be computed
from the centred `t`, as note 185 (5) does.

## 5. On the tube: the fixed-section oscillation is small

h41 to h43 work in a tube of radius `w = eps^M` (`eps = p d`) around the invariant graph `z = z_*(t)` (note 185
section 5). In that tube, `|z - z_*(0)| <= 7 L d + w` for `t <= 7d` (Z-LIP). So

    |tau(z1) - tau(z2)| <= 14 M L p^4 + 2 M p^4 w/d          (in units of d)

(`on_the_tube_the_translation_varies_by_order_p4_in_s_units`). Both terms are tiny for every `d` in H6, because
`w/d = p^M d^(M-1)`. So on the tube, `tau(z) = tau_* + O(p^4)` with the constant `tau_* = p^4 Theta(0, z_*(0))/d`.
In words: the physical band, read in centred `t`, is the centred band moved by the **constant** `p^4 Theta_*`,
up to `O(p^4 d + p^7)` in `t`. It does contain a product set `J x (tube)` of centred values, `J` of length
about `5d`. The trouble below the floor is only that `J` sits at `t < 0`.

So, at a fixed section, "B_phys oscillates by about `p^4` over `z`" is **false on the tube**. Over a fixed
`z`-neighbourhood it holds only through the `phi`-dependence of `W0 = 1 + e cos phi`, which is stationary at
the alignment `phi = 0`. Nothing in H6 needs it.

**The translated physical chart.** Put `t_B* = t_B - p^4 Theta_*`. On the tube, by section 3 and the bound
above, `t_B* = t + O(p^4 d + p^7)` in `C^8` (in `s` units `O(p^4 + p^7/d)`). The only `lambda`-dependent part is
`p^7 Theta1`. Conjugating the `F`-free map `(lambda, t) -> (lambda + omega, t)` on the graph by
`t -> t_B*` gives `s'_B - s_B = (p^7/d)[Theta1(lambda + omega, ...) - Theta1(lambda, ...)]`. So in `t_B*` the
map is integrable up to a relative `p^7/d`, a floor at `d ~ p^7`. In the centred chart there is no such term at
all, only `F`, which is exponentially small (note 185 (6)). This is why the centred chart, and not a translated
physical one, is the right base for H6. Caveat: `lambda`-derivatives of `p^7 Theta1` composed with
`lambda + omega(s)` pick up powers of the twist `omega_s ~ p^(-3) d^(-3/2)`. Whether that is harmless depends on
the twist-weighted norm h43 uses (HERMAN-NORM below). I do not claim it.

## 6. Which leaves change (list only; no other file is edited)

* **h41 (B), contract C0 and REM_C8, ledger (i) and (ii-b), h43 (Herman normal form, TWIST-ERR).** Each is
  stated in `t_B` with `4 C_B p^4 <= d` or `p^4 <= M d`. For `d >= 8 M p^4` they stand as written, with the
  loss of (i''). For `exp(-a/p^3) <= d < p^4 theta_m/12` they are vacuous for H6 (their band is at centred
  `t < 0`) and must be restated in the centred `t`. The detailed line list is in
  `r3-k3-twist-leaf-edit-list.md`. This note agrees with it on which leaves; it adds that the twist part of
  TWIST-ERR in the centred chart is `O(p^4)` **at fixed `z`** with no `1/d` (section 3), and that the `p^4/d` is
  the model mismatch of section 4.
* **Gap between the floors.** `exp(-a/p^3) << p^7 << p^4`. On a log scale almost all of the H6 range is below
  the floor. The re-based statements need their own constants in the centred chart (CENTRED-TWIST).

## 7. What the first pass got wrong, and why

1. **Non-monotone chart below `p^4`** (first pass 4(b)). False under S-SPLIT. The `1/d` in `d_s` cancels
   (section 3). The chart is monotone for every `d`.
2. **"`t_B <= 0` at centred `t = d`"** (first pass 4(a)). Wrong sign at the periapsis section. `t_B > t` there
   (POS). The failure is the other way: the physical band sits at centred `t < 0`.
3. **"The conjugate of `F` is not `F`: `s'_B - s_B = eps[theta(s, z + W) - theta(s, z)]`"** (first pass 2, Step
   4). This treated `z` as the angle of the twist map. The angle is `lambda`. `z` is the slow variable, which is
   fixed on the invariant graph. The `p^4` part of the shift does not depend on `lambda`, so it does not spoil
   integrability. What it changes is the band position (sections 4 and 5).
4. **LB** (first pass). Replaced. Read along the circuit it follows from POS (section 4). Read at a fixed section
   over the tube it is false (section 5).
5. **The two readings of H-Theta** (first pass 5). Both are partly right. The absolute `p^4` part exists, but it
   is a function of `z` only (a translation). The `t`-dependent part is `p^4 d` in size.

## 8. Strictly smaller statements left

1. **S-SPLIT.** Write out the `C^8` bound of `Theta`, `Theta1` on a fixed `(t, z)` domain, from the generators of
   note 183 (1) and note 185 section 2. Cauchy estimates on fixed domains. No `d` enters, since `t` ranges over a
   set of size `O(d)` inside a fixed domain.
2. **POS.** `Theta >= theta_m > 0` at the periapsis section. Rests on `r3-k3-twist-chart-split` S-osc and J2, or on
   the quadrupole mean with its coefficient checked.
3. **Z-LIP.** As note 185 section 3 states. Only section 5 uses it.
4. **C8-INV.** Standard.
5. **HERMAN-NORM** (not used for any claim above). Whether h43's smallness hypothesis is in the twist-weighted
   norm, and so whether the `p^7/d` term of section 5 matters for the translated physical chart.
6. **CENTRED-TWIST** (not claimed). The twist error `O(p^4)` in the centred chart, with constants for the
   re-based h41/h43. This is N185-3 and N185-4 of `r3-k3-twist-chart-split`; this note does not prove it.

## Run

```
uv run chemlean three_bodies/leaves/r3-k3-twist-band-recentering.chem.py
uv run chemlean --sorries three_bodies/leaves/r3-k3-twist-band-recentering.chem.py
```

Result: "not finished (16 theorems; resting 4 on sorry, 12 on assumptions)". `--sorries` lists exactly
S-SPLIT, POS, Z-LIP and C8-INV. The test suite and ruff were not run, as the task said.
