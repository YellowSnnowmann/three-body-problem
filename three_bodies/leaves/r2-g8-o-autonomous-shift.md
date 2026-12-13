# r2-g8-o-autonomous-shift: a shift for the autonomous full problem

Serves g8-o (H4 of Sitnikov in the full planar problem, o3 section 5 items 2 and 5). Kind: new math.
Status: **reduced.** The statement as posed is ill-posed in three places (section 2). A corrected
statement is split into one result that follows from note 143 by reading (C1 and C2 for a set of
starts), one conditional existence statement (a shift-type itinerary theorem), and five smaller
open statements (section 6). Nothing here proves a shift for the real flow.

## Joins made by reading, and sources

Read by me, as text:

| Source | Status |
|---|---|
| `notes/143-b-infinite-matches.md` sections 1 to 6 | read, hand proofs not rechecked |
| `leaves/r2-g8-o-transversality-m3pos.md` (all) | read |
| `leaves/o3-sitnikov-prototype-model.md` (all), `leaves/r2-g8-o-sitnikov-statement.md` (first 150 lines) | read |
| `leaves/r2-g8-o-parabolic-manifolds-3body.md` first 60 lines (joins, section 1) | read. The rest is not read. |
| `LEAF_B.md`, `leaves/README.md` | read |

NOT read, nothing rests on them: Moser (1973) Ch. 3, Alekseev (1968-69), McGehee (1973), Llibre-Simo
(1980). I know the Moser symbol convention (integer part of gap over 2 pi) only through
`r2-g8-o-sitnikov-statement`, which quotes secondary texts. Notes 38, 39, 41, 92, 142 are used only as
quoted by the leaves above. I did not open them.

Joins that no program checks (each is a named sorry in the `.chem.py`, or a hand argument below):

- **J-dur.** The duration law of an excursion and the peak law (section 3). Hand, from notes 38, 39.
- **J-loop.** A passage loop with gaps at least d whose base point is fixed (section 5). Open.
- **J-N.** Nonzero derivative of the outgoing binding along the phase. Open.
- **J-cov.** Window covering with two neutral directions (section 5). Not shown.
- **J-hyp.** A hyperbolic base map, needed for a conjugacy and not for existence (section 5). Not shown.
- **J-dim.** The section has dimension 4, with a two-dimensional base. Taken from the transversality
  leaf and o3 section 5 item 3 (a count). My reading of which four variables, in section 1, is a hand
  reading of notes 39 and 143 as they are quoted. It may differ from the original charts.

The program checks four exact facts (the peak constant, non-injectivity of the one-sided shift, a power
inequality, an arithmetic remark). It checks nothing about the flow. No float run is used anywhere.

## 1. The setting, fixed

Planar, masses `m1, m2, m3 > 0`, `E < 0`, `L` fixed, rotation quotiented. Section `R = S` with `S` large,
dimension 4 (J-dim). Write `mu = m1 + m2`, `M = mu + m3`, `G = 1`.

Variables near the parabolic set `N`, my reading:

- `beta`: binding, outer energy up to a positive scale. `beta = 0` is parabolic.
- `phi`: binary phase, an angle.
- `Z`: the outer angular momentum (equivalently the binary one, since `L` is fixed).
- `theta`: the angle between the outer direction and the binary pericentre.

`N` is foliated by circles (the binary phase turns at rate `omega(E, Z)` on it). Its base, the circle
space, has coordinates `(Z, theta)`. It is two dimensional. So the section is a base of dimension two
and a fibre `(beta, phi)` of dimension two. In the Sitnikov problem there is a point as base. Here
there is a two-parameter family of binaries. That is the new feature, and it is why the problem is not
a copy of Moser (section 2c).

The return time is not constant. The section is `R = S` crossed outward then inward, with `R` large.
An excursion is the piece of orbit from an outward crossing to the next outward crossing. Its duration
is `D`. `D` is a smooth function of the state, close to an outer Kepler period (section 3).

## 2. What is wrong with the statement as posed

**(a) A diffeomorphism cannot be conjugate to a one-sided shift.** The task asks for a conjugacy of the
return map on `Lambda` with the full shift on sequences `(n_i)`, `i >= 0`. The return map of a flow on a
section is injective. The shift on `i >= 0` is not (`(n_0, n_1, ...) -> (n_1, ...)` forgets `n_0`). A
homeomorphism onto a conjugate cannot exist. Program: `one_sided_shift_is_not_injective`, a finite
witness of the non-injectivity only. The correct objects are:

- a two-sided shift on `i in Z` (Moser's form), for a conjugacy; or
- the one-sided shift for forward itineraries: a continuous surjection `pi : Lambda -> sequences` with
  `pi o F = shift o pi` (a semiconjugacy), or just existence of an orbit for each sequence.

Downstream (C1, C2) needs only forward existence. So the one-sided existence form is the right target.

**(b) "The integer nearest to duration over binary period" is not a symbol, unless the period is the right
one.** Two things change with the excursion.

1. The binary period depends on the binary energy. During an excursion of outer energy `h < 0` the
   binary energy is `E_b = E - h = E + |h|`, so `|E_b| < |E|` and `T_b(E_b) = T_b(E) (1 - x)^(-3/2)` with
   `x = |h| / |E|`. The outer orbit has semi-major axis `a` with `|h| = m3 mu / (2 a)` (this is the
   leading-order form, J-dur). With `a = c' w^(2/3)` the shift in the number of revolutions is

       D / T_b(E) - D / T_b(E_b) = (3/2) x w (1 + o(1)) = kappa w^(1/3) (1 + o(1)),   kappa > 0,

   where `w` is the number of binary revolutions in the excursion. This is unbounded in `w`. (The
   inequality `(1 - x)^(-3) >= 1 + 3x` behind it is checked on a grid in the program. The expansion
   itself is by hand.)
2. The phase at the return is not exactly the phase at the start. It must land in a window of width
   `delta` around a fixed phase (the homoclinic phase), not on a point.

So `round(D / T_b(E))` equals the winding number `w` plus `kappa w^(1/3)` plus an `O(1)` term. It is a
function of the excursion, but not a bijection onto integers: its fibres are of size one or two and it
skips or doubles integers as `w` grows, when the windows are narrower or wider than the excess spacing
`1/(3 w^(2/3))`. A full-shift statement in the variable `round(D / T_b(E))` is therefore not what the
construction proves, and I do not claim it is false either (I did not decide the fibre structure).

**Corrected symbol.** Lift the binary phase to `Phi(t)` in `R`. At the start of excursion `i`, `Phi_i`.
At the end, `Phi_{i+1}`. Define `w_i` as the integer with

    Phi_{i+1} - Phi_i = 2 pi w_i + phi* + eta_i,   |eta_i| <= delta < pi,

where `phi*` is a fixed shift fixed by the homoclinic passage. `w_i` is unique. This is how "the phase
is an extra angle and the symbols tolerate the phase shift" is made exact: the shift `phi*` is a
constant of the construction and the `eta_i` are the tolerated error. The duration then obeys
`D_i / T_b(E) = w_i + kappa w_i^(1/3) + O(1)`, by hand.

**(c) With a two-dimensional base the full conjugacy is not what hyperbolicity gives.** In Moser's proof
the fixed point at infinity is one orbit, the return map is two dimensional, and every direction is
hyperbolic on the strips. Here, to the strip directions `(beta, phi)` add the base `(Z, theta)`.

- The far leg changes the base slowly. `Z` is nearly conserved. `theta` advances by a quantity that
  tends to a limit as `w -> infinity`.
- The passage changes `(Z, theta)` by an `O(1)` amount (the scattering map `S`).
- The twist in `(Z, phi)`, the amount `phi` depends on `Z` over a leg, is `w omega'(Z)`, large. But it
  is a shear that couples `phi` to `Z`, and `phi` is a strip direction. The base `(Z, theta)` has only
  an `O(1)` twist. So the large parameter `w` gives hyperbolicity in the strip pair and none in the base.

So a full two-sided conjugacy with a unique orbit per sequence needs the base map to be hyperbolic
(J-hyp). It is not given by `w -> infinity`, and it fails for example if the base map `S o Theta` is
elliptic at the fixed point (then there is a family of orbits per sequence). So the statement as posed
asks for more than the structure supports. Without J-hyp one gets existence (shadowing with centre
directions), not conjugacy. I do not know that J-hyp holds for any masses. I have not shown it fails.

**(d) The base point has to come back.** For a shift on all sequences the base datum at the end of each
passage must be a point from which the next trip can start, again and again. A homoclinic point of
`Z_in` and `Z_out` (transversality leaf) joins base point `c_in = (Z_in, theta_in)` to
`c_out = S(c_in)`. These are different in general. A loop needs `c_out` equal to `c_in` up to the far
leg's own base shift `Theta`, i.e. a fixed point of `S o Theta`, or a passage given up to an isometry
preserving `L` (note 143 section 6 last paragraph). That is an extra condition on the homoclinic point,
on top of E-sym. In Sitnikov it is automatic because the base is a point.

**(e) Existence of the homoclinic passage is open.** Whatever is built needs a passage with gaps at
least d and a nonzero derivative. That is E-sym and N of the transversality leaf, open for every choice
of masses. So no unconditional statement can be proved from what is in the tree.

## 3. What is shown: the excursion size law

Leading order, J-dur. An excursion of far body with total relative mass `M` and period `P = w T_b` is a
Kepler arc of semi-major axis `a`, with `a^3 = M P^2 / (4 pi^2)`. The binary has
`T_b^2 / (4 pi^2) = a_b^3 / mu`. Hence

    a^3 = (M / mu) a_b^3 w^2,   peak = a (1 + e_out) = 2 a - O(1)  (e_out -> 1 since L is fixed),
    peak = c w^(2/3) (1 + O(w^(-2/3))),   c = 2 a_b (M / mu)^(1/3),   a_b = m1 m2 / (2 |E|).

`c` depends only on `E` and the masses, as required. The `pi` cancels, so `c^3 = 8 a_b^3 M / mu` is
rational (checked on a grid, `peak_constant_cubed_is_rational`). The relative error `O(w^(-2/3))`
comes from `E_b = E + |h|` (section 2b) and the `O(1)` in time. The additive `O(1)` in the peak is
the pericentre-side geometry. All of this rests on J-dur: the duration is the outer period up to a
bounded error, uniformly in `beta`. That is the content of notes 38 and 39 as quoted. Sorry `duration_law`.

For the symbol `n_i := w_i`, `i >= 0`: peak radius of excursion `i` is `c n_i^(2/3) (1 + O(n_i^(-2/3)))`.
If one prefers `round(D_i / T_b(E))` the exponent law is the same, since it differs from `w_i` by
`kappa w_i^(1/3) + O(1)`, which is a relative change `O(w^(-2/3))`.

**Gaps at least d.** On the far part the nearest pair is the binary and the other two are at distance
`~ R >= S`. All gaps there are above `d` for `S` large. On the passage use the loop's clearance and
continuity (note 143 section 3). Nothing new is claimed.

## 4. What follows from note 143 by reading (C1 and C2)

Hypotheses (143 section 1), in the loop case (143 section 6, last paragraph):

- **H-loop** (J-loop). A parabolic leg `q`, an actual passage `P` from `q` to a leg `p` with `p = q` up
  to an isometry preserving `L`. All gaps above `d` on `P` and on the legs, including the pericentre limit.
- **H-N** (J-N). The outgoing binding has a nonzero derivative along the incoming phase at `q`.

**Claim C-143 (by reading).** Under H-loop and H-N, on the same `E, L`, for every sequence of
tolerances and targets there is one orbit that makes infinitely many safe trips returning to `R = S`,
with maxima tending to infinity, and does not escape. So C1 (limsup radius is infinity) and C2
(infinitely many returns) hold for this start, and for a set of starts since the construction has free
parameters (an open choice at each step). This is note 143 sections 3, 4 and 6, whose hand proofs I did
not recheck. It uses no shift and no time-periodic primary.

What C-143 does not give: arbitrary sequences. The `m_i` are chosen recursively huge (143 section 3). So
the itinerary grows as fast as the construction needs, and it is not prescribed. Nor does it give a
rational start (o3 section 5 item 7).

This is the useful fact for O1 and O2. The full shift adds nothing to C1 and C2. It adds a large family
of itineraries, which O1 and O2 do not need. The whole weight is on H-loop and H-N.

## 5. The corrected shift statement, conditional

**Theorem R (conditional, not shown).** Assume H-loop, H-N, and J-dur. Fix `N` large and the box `B` for
the base around the loop's base point. There is a compact set `Lambda` in the section, and a continuous
surjection `pi` from the forward-invariant part of `Lambda` onto all sequences `(n_i)`, `i >= 0`,
`n_i >= N`, with `pi o F = shift o pi` (semiconjugacy), such that for `x` in `pi^{-1}(n)`:

1. the `i`-th excursion has winding number `w_i = n_i` in the sense of section 2b;
2. its peak radius is `c n_i^(2/3) (1 + O(n_i^(-2/3)))`, the constant in the `O` depending only on `E`,
   the masses, the passage and `delta`, not on `i` or on `n`;
3. every excursion returns to `R = S`, with all gaps at least `d`.

If in addition the base map has a hyperbolic fixed point with uniform cones (J-hyp), `pi` is a
homeomorphism on the two-sided version.

**Where the proof is, and where it stops.** The route is Moser's: strips and windows.

- *Strips.* For each `n >= N` the set of states at the outward crossing whose excursion has
  winding number `n` is a strip `V_n` in the fibre, narrow in `beta` (width about `n^(-5/2)`
  relative to note 39's `beta^(-5/2)` derivative, quoted) and `delta`-wide in `phi`. Strip estimates
  need `beta` is `C^1` across `beta = 0` (quoted from notes 38, 39).
- *Windows.* `V_n` is mapped by the far leg and the passage `P` across the target window
  `W = {|beta| <= b} x {|phi - phi_0| <= delta}` in the fibre, properly (it crosses in `phi`, is thin in
  `beta`). Transversality (H-N) is what makes the passage turn the strip `V_n` to cross `W` instead of
  being tangent to it.
- *Base.* The base coordinates stay in `B`. This needs `S o Theta` to map `B` into itself (J-loop).
- *Existence.* Covering of windows with a two-dimensional neutral part: a Brouwer-degree argument in the
  spirit of covering relations gives an orbit for each sequence (J-cov). It gives no uniqueness.

Not shown: the strip estimates in the 4-dimensional section with the explicit constants; the base box
invariance; the covering with centre directions; J-hyp. Each is a named sorry (section 6). I did not
find a place in this tree where any of them is proved.

**What the time shift per excursion needs.** Because the return time is not constant, the section map
on strips is `F(x) = phi_{D(x)}(x)` with `D` smooth. The derivative of `F` has a term `dD` times the
vector field, which is not small. But `dD` is a differential of `beta`, so it acts only in the fibre,
and the covering uses the combination `(beta, phi)` as a single window. The tolerance for the phase
shift is `delta`. So the construction does not ask that `D` be constant, only that `D` be a continuous
function of the state with the leading law of section 3.

## 6. The smaller statements left, in order of what blocks most

1. **E-loop (J-loop).** A passage with gaps at least d, `p = q` up to an isometry. Includes E-sym of the
   transversality leaf. Open. If false for some masses, nothing downstream stands for those masses.
2. **N (J-N).** The derivative is nonzero at that passage. A finite computation once a witness exists.
3. **Duration law (J-dur).** Uniform in `beta`: elapsed time is the outer period plus a bounded error,
   peak is `2a - O(1)`. Hand, from notes 38 and 39. A proof means reading them.
4. **Covering with centre directions (J-cov).** The strip estimates in dimension 4 and the box invariance
   of the base. The biggest piece of new work. Not shown.
5. **Hyperbolic base (J-hyp).** Only for a conjugacy. Not shown, not known true. Do not claim uniqueness
   of itineraries without it.

Which of these O1 and O2 need: C1 and C2 need only 1, 2, and the hand proofs of note 143. They do not
need 3 to 5. 3 to 5 are needed only to state Theorem R with its peak law.

## 7. Verdict

- **Statement as posed:** ill-posed in (a) the one-sided conjugacy, (b) the nearest-integer symbol with a
  fixed binary period, (c) full conjugacy with two neutral base directions. Corrected in sections 2 and 5.
- **Not refuted.** I found no obstruction to Theorem R (existence form). I did not show one for J-hyp
  either, so a full conjugacy is open and may be false.
- **Not proved.** Theorem R is not shown. The homoclinic loop does not exist in the tree.
- **Status: reduced.** Shown: the peak constant (section 3, leading order and grid check), the
  non-injectivity point, the symbol drift (hand), and the reading that C1 and C2 follow from note 143
  under H-loop and H-N alone. Open: the five items of section 6.

Tests: `uv run chemlean three_bodies/leaves/r2-g8-o-autonomous-shift.chem.py` runs 9 theorems, 4 checked
and 5 named sorries (`duration_law`, `homoclinic_loop`, `phase_derivative`, `window_covering`,
`base_hyperbolic`). `--sorries` on `general_theorem.chem.py`, the test suite and ruff were not run.
