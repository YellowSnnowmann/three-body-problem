# F3 leaf: exact clearance on a homothetic parabolic orbit

Serves node F3 of `LEAF_B.md`. Companion program:
`three_bodies/leaves/f3-exact-homothetic-clearance.totum.py`.

## Status

**Proved, with two small corrections to the statement, and no `sorry` (since 2026-12-17).**
The hypothesis is that `a` is a central configuration. It is part of the lemma, so it is
not a gap in the proof. It was a `sorry` in the program only because the program showed it for
the equilateral family and not for the collinear one. Now the program shows which
configurations are central, for all masses: the equilateral ones and Euler's collinear ones,
and no others (section "Which configurations are central").

## Read first: joins and sources

**Sources, not read.** Wintner, *Analytical Foundations of Celestial Mechanics*, on
homographic solutions. Moeckel, lecture notes on central configurations. Both are named in the
task text. Euler (1767) and Lagrange (1772) found the two kinds of central configuration of three
bodies. None was read. Nothing here rests on them. Every step below is shown here.

**Joins made by reading (no program checks them):**

0. For the classification (2026-12-17): the `r_ij` of the equations are the distances
   `|a_i - a_j|` (the theorem holds for any positive numbers, so this only names them);
   `|(a_2 - a_1) x (a_3 - a_1)|^2 = 0` means that the three places are on one line; and on a
   line, the readings of the Euler leaf and the exact-equation leaf (the vector equation is the
   axis equation times the unit vector of the line, the signs read from the order, the six
   namings of the bodies, the scale, and the `happens` reading of the root).
1. The three axes add up. The program checks one axis; the pull is a vector.
2. The scaling step: `x_i = s a_i` solves Newton's equations when `s'' = -kappa / s^2`.
3. The true motion is that one, by uniqueness of solutions.
4. The solution lives for all `t >= 0`, by the closed form.
5. The closed form `s^(3/2) = 1 + (3/2) l t` satisfies the radial equation.
6. The unknowns of one theorem in the program stand for the same quantity in the next.
7. The meaning of "all three part" and "all speeds tend to 0" used here (see the end).
8. `a` is a central configuration. This is the hypothesis. The program shows which
   configurations meet it (no `sorry`); that the start of the lemma is one of them is the
   hypothesis itself.

**What a float run did.** Nothing. No float is used.

## The statement, corrected

As given, two things are off.

- **The constant.** The task says `lambda^2` is of the type `U / (2 I)`. With
  `I = sum m_i |a_i|^2` and `U = G sum_{i<j} m_i m_j / r_ij`, it is
  `lambda^2 = 2 U / I`, which equals `2 kappa`. (With the other usual convention,
  `I = (1/2) sum m_i |a_i|^2`, it is `U / I`.) `U / (2 I)` is wrong by a factor 4 in the first
  convention. The size of the constant does not change the lemma. It does change the
  closed form, so it is fixed here.
- **The frame.** "Central configuration" must be taken with the centre of mass at 0, and
  `sum m_i a_i = 0`. Then `v_i = lambda a_i` also has the centre at rest, so the energy
  `E = 0` is the energy in the centre frame. The lemma needs this.

Two remarks that are not errors:

- The motion has zero angular momentum, since every `v_i` is parallel to `a_i`. It is the
  radial (homothetic) member of a family. A homographic parabolic orbit that also turns
  (Wintner) does not have `v_i = lambda a_i`, and it is not covered.
- `lambda > 0` matters. With `lambda < 0` and `E = 0` the orbit is the time reverse. It falls
  to a total collision at `t = 2 / (3 |lambda|)`. That is the orbit that every hit-free
  clearance excludes.

## Lemma (corrected)

Let `m_1, m_2, m_3 > 0` and `G > 0`. Let `a_1, a_2, a_3` in `R^n` (`n = 2` or `3`) be a central
configuration with centre 0:

    sum_i m_i a_i = 0,
    sum_{j != i} G m_j (a_j - a_i) / r_ij^3 = -kappa a_i   (i = 1, 2, 3),   kappa > 0,

where `r_ij = |a_i - a_j| > d > 0`. Let the initial state be `x_i(0) = a_i`,
`v_i(0) = lambda a_i` with `lambda > 0` and `E = 0`. Then:

1. `kappa = G U_1 / I` and `lambda^2 = 2 kappa`, with `U_1 = sum m_i m_j / r_ij`.
2. `x_i(t) = s(t) a_i` for all `t >= 0`, with `s(t) = (1 + (3/2) lambda t)^(2/3)`.
3. `s' > 0`, so `s(t) >= 1` and `r_ij(t) = s(t) r_ij(0) > d` for all `t >= 0`.
4. So there is no hit, and there is a clearance `d` at all times (NOHIT).
5. `r_ij(t) -> infinity` for every pair (all three part).
6. `|v_i(t)| = lambda |a_i| s(t)^(-1/2) -> 0` (all speeds tend to 0).

## Proof

### Step 0. The constants

Write `a_i` for the places and `r_ij` for the distances. Put `I = sum m_i |a_i|^2`.
Let `U = G sum_{i<j} m_i m_j / r_ij`.

Dot the central configuration equation of body `i` with `m_i a_i`, and add over `i`:

    sum_i sum_{j != i} G m_i m_j a_i . (a_j - a_i) / r_ij^3 = -kappa I.

Group each pair `{i, j}` once. Its two terms are
`G m_i m_j [a_i . (a_j - a_i) + a_j . (a_i - a_j)] / r_ij^3`. The bracket is `-r_ij^2`.
This is checked on one axis in the program (`the_pair_identity_on_one_axis`).
So the left side is `-G sum_{i<j} m_i m_j / r_ij = -U`. Hence `kappa = U / I`. (Join 1: axes add.)

The energy at the start is `E = (1/2) sum m_i |lambda a_i|^2 - U = (1/2) lambda^2 I - U`.
With `E = 0`: `lambda^2 = 2 U / I = 2 kappa`. This is item 1.

### Step 1. The scaling step (join 2)

Let `s: [0, T) -> (0, infinity)` be smooth, and put `x_i(t) = s(t) a_i`. Then
`|x_j - x_i| = s r_ij`. The pull on body `i` per unit mass is

    sum_{j != i} G m_j (x_j - x_i) / |x_j - x_i|^3
      = s^(-2) sum_{j != i} G m_j (a_j - a_i) / r_ij^3
      = -kappa s^(-2) a_i.

The acceleration is `s'' a_i`. So Newton's equations hold exactly when
`s'' a_i = -kappa s^(-2) a_i`, that is when `s'' = -kappa / s^2`. The `a_i` are not all 0
(as `r_ij > 0`), so this is also necessary.

The start is `x_i(0) = a_i` and `v_i(0) = lambda a_i`, which asks `s(0) = 1`, `s'(0) = lambda`.

### Step 2. The radial parabola, from the equation alone (checked by program)

Let `w = s'`. Take `s'' = -kappa / s^2` with `kappa > 0`, `s(0) = 1`, `w(0) = lambda > 0`,
and `w(0)^2 / 2 - kappa / s(0) = lambda^2 / 2 - kappa = 0`.

- **Energy.** `(w^2 / 2 - kappa / s)' = w w' + kappa w / s^2 = 0`. Program:
  `the_radial_energy_is_kept`. So `w^2 / 2 = kappa / s`, and `s w^2 = 2 kappa`.
- **The push.** `(s w^2 - 2 kappa)' = (w / s)(s w^2 - 2 kappa)`. Program:
  `the_radial_push_changes_as_w_over_s_times_its_gap`. It is the same fact, from a second
  side: a quantity whose rate is a multiple of itself, and which is 0 at the start, stays 0.
- **`w` never turns.** `w^2 = 2 kappa / s > 0`, so `w` is never 0. It starts above 0 and is
  continuous, so `w > 0` at all times. This is `lasts`, in the program:
  `the_radial_motion_at_zero_energy_never_turns_and_never_falls_in`. The program shows that
  `w > 0` and `s > s_0 / 2` last, with `s >= s_0`, and the energy 0, kept. (The program's `lasts` rests
  on the kept energy at the start, which is a hypothesis of that theorem. It is true here.)
- **So `s` is increasing,** and `s(t) >= s(0) = 1` for `t >= 0`.

### Step 3. The closed form (join 5)

Put `y = s^(3/2)`. Then `y' = (3/2) s^(1/2) w = (3/2) sqrt(s w^2) = (3/2) sqrt(2 kappa)`.
Here `w > 0` gives the positive root. And `sqrt(2 kappa) = lambda`, by Step 0.
So `y' = (3/2) lambda`, constant, and `y(0) = 1`:

    s(t)^(3/2) = 1 + (3/2) lambda t,    s(t) = (1 + (3/2) lambda t)^(2/3).

Check against the equation. `s' = lambda (1 + (3/2) lambda t)^(-1/3) = lambda s^(-1/2)`.
So `s'^2 = lambda^2 / s = 2 kappa / s`. And
`s'' = -(lambda^2 / 2)(1 + (3/2) lambda t)^(-4/3) = -kappa / s^2`, as `s^2 = (...)^(4/3)`.
Both match. (A by-hand join: it is the derivative of a power. The Step 2 facts come
before it in the proof, and do not use it.)

### Step 4. The orbit is this one for all `t >= 0` (joins 3 and 4)

The three-body equations have a smooth right side on the set where all `r_ij > 0`.
By Picard and Lindelof, from one initial state there is one maximal solution. The function
`x_i(t) = s(t) a_i`, with `s` as in Step 3, is smooth on `[0, infinity)`, stays in `r_ij >= r_ij(0) > 0`,
and solves the equations by Step 1. It is the maximal solution, and it lives for all `t >= 0`.

### Step 5. Clearance and parting (items 3 to 6)

- `r_ij(t) = s(t) r_ij(0) >= r_ij(0) > d` for `t >= 0`, since `s >= 1` and `s' > 0`. Item 3, item 4.
- `s(t) = (1 + (3/2) lambda t)^(2/3) -> infinity`, so `r_ij(t) -> infinity` for all three pairs. Item 5.
  The program has this without the closed form too: `s^3` goes up at a rate of at least `c`, with
  `c^2 <= 18 kappa (1 m)^3` (`s_cubed_goes_up_at_a_fixed_rate_from_s_at_least_1_m`), since
  `(3 s^2 w)^2 = 9 s^3 (s w^2) = 18 kappa s^3`. And `so_s_passes_every_length_in_time` uses `happens`
  on this. Its `example` lines name one case for the search, and are not a claim.
- `|v_i(t)| = s'(t) |a_i| = lambda |a_i| s^(-1/2) -> 0`. Item 6. In the program:
  `so_the_speed_tends_to_0` gives `w^2 < 2 kappa / N` once `s > N`.

QED, given the hypothesis and joins above.

## The hypothesis, by program: the equilateral family

For any masses and any triangle with all sides equal to `L`, the pull on body `i` is a
multiple of its place from the centre, on each axis. Pull on `i` (per unit `G`):
`sum_{j != i} m_j (x_j - x_i) / L^3 = (M / L^3)(c - x_i)`, with `c` the centre.
So it is a central configuration with `kappa = G M / L^3`.
Program: `equal_sides_make_the_pull_proportional_to_the_place`. As a check of Step 0:
`U / I = M / L^3` (`kappa_is_the_pull_over_the_inertia_for_equal_sides`), using the identity
`M I = sum m_i m_j r_ij^2` (`the_lagrange_identity_on_one_axis`).

## Which configurations are central (checked, 2026-12-17)

`a_is_a_central_configuration` used to be a `sorry` because the collinear (Euler) case was not
shown. It is shown now, and so is that there is no third kind:

1. **Off a line, all sides are equal.** Let `n_i > 0`, any `k`, any `r_ij > 0`, and places with
   `n_1 a_1 + n_2 a_2 + n_3 a_3 = 0` that meet `sum_j n_j (a_j - a_i) / r_ij^3 = -k a_i` for
   bodies 1 and 2. Put `u = a_2 - a_1`, `v = a_3 - a_1`, `N = n_1 + n_2 + n_3`. Since
   `N a_1 = -(n_2 u + n_3 v)`, the equation of body 1 reads
   `n_2 (1/r_12^3 - k/N) u + n_3 (1/r_13^3 - k/N) v = 0`
   (`the_equation_of_body_1_with_the_centre_is_a_combination_of_its_two_sides`, an identity).
   If `u x v != 0`, both numbers are 0
   (`two_vectors_off_one_line_have_no_combination_0_but_the_trivial_one`), so
   `1/r_12^3 = k/N = 1/r_13^3` and `r_12 = r_13`. Body 2 gives `r_12 = r_23` the same way.
   Program: `a_central_configuration_off_a_line_has_equal_sides`, in space, for every case.
2. **Every equilateral one is central**, with `kappa = M / L^3` (the section above).
3. **On a line**, the Euler leaf
   ([b4-f-foundations-euler-cc-and-homothetic-clearance](b4-f-foundations-euler-cc-and-homothetic-clearance.md),
   with the exact-equation leaf it uses) shows for all masses that the equations hold exactly
   when the gap ratio `rho` is a root of the Moulton quintic, with `kappa = U1 / I > 0`, and
   that this root exists and is the only positive one. There is one such configuration for each
   choice of the middle body. They have no closed form in the masses.

So `a_is_a_central_configuration` calls items 1 to 3, and no `sorry` is left. The readings it
needs are join 0 above. The Euler leaf used this program before; now this program uses it, and
the splice of the Euler case with the radial law
(`exact_homothetic_clearance_for_the_euler_collinear_case`) moved here, as two programs cannot
use each other.

Also not shown: that a central configuration with `r_ij > d` exists for a given `d`. It does
(scale any one), but the lemma does not need it.

## What this does for the tree

- It is **exact**: no float, no limit of floats. It rests only on the hypothesis `a` is a
  central configuration, and the program shows exactly which configurations those are.
- It is a **thin family**: zero angular momentum, one-parameter (up to scale and rotation) for each
  mass triple. It is a base case, and not a cover of the F3 branch. Any orbit that is not exactly
  homothetic needs another argument (the zero-energy theorem of `fact_what_is_left.totum.py`
  gives "all three part" for the branch, without clearance).
- Clearance for this family is a statement about `s' > 0`, and does not need the closed form.

## Terms used

- **NOHIT:** `r_ij(t) > 0` for all `t >= 0`. Here the stronger `r_ij(t) > d`.
- **All three part:** every pair distance tends to infinity.
- **All speeds tend to 0:** `|v_i(t)| -> 0`, as seen from the centre.

If `LEAF_B.md` uses these words differently, join 7 must be revisited. It was not
cross-checked word by word.

## Checks run

- 2026-12-17, totum 0.6.0: `ok (20 theorems; resting 12 on assumptions)`, and `--sorries` lists
  nothing. `--proofs` checks the 17 proofs about every case again. The check now takes about
  30 s, most of it the Euler leaf that it uses.
- Before 2026-12-17: `uv run totum three_bodies/leaves/f3-exact-homothetic-clearance.totum.py`:
  all 11 theorems pass. It reports "not finished", resting on 1 `sorry` and on 4 assumptions.
  Confirmed with `--evidence`: the 4 are the four theorems that rest on assumptions, not on their
  own numbers. They are `the_radial_motion_at_zero_energy_never_turns_and_never_falls_in` (start
  values of `lasts`: `w > 0`, `s >= s0`, energy 0),
  `s_cubed_goes_up_at_a_fixed_rate_from_s_at_least_1_m`, `so_the_speed_tends_to_0` (their `given`
  lines), and `so_s_passes_every_length_in_time` (its `given` lines and the `throughout` facts).
  Each is the hypothesis of the step, met by the earlier theorems on reading (join 6). The other
  six theorems (the two identities, the two equilateral checks, the two radial rates) rest on
  nothing but their own numbers.
- `uv run totum --sorries` on the same file listed one `sorry`, `a_is_a_central_configuration`.
- The full test suite and ruff were not run (deferred, as asked).
