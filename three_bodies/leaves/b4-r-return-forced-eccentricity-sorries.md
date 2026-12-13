# Lemma b4-r-return-forced-eccentricity-sorries

Serves node **R** (and M0) of [LEAF_B.md](../../LEAF_B.md). Covers residual **r-return-r3**
("forced eccentricity", `B-NONH-AUDIT.md` section 5). It completes
[r6-forced-eccentricity](r6-forced-eccentricity.md) and supersedes the first version of this leaf
(the former `b4-r-return-forced-eccentricity-sorries.md`) on three of its four open items.
Program: [b4-r-return-forced-eccentricity-sorries.chem.py](b4-r-return-forced-eccentricity-sorries.chem.py)
(`uv run chemlean FILE`; `--sorries` lists **none**; 21 theorems, 3 resting on `given` assumptions).

Status: **proved-conditional**. Every step of this leaf is now shown, by exact program or by hand;
the three named `sorry`s of the first version are gone. What remains are the hand joins J1-J6,
inherited from r6, the sorry-A leaf, the sorry-B leaf and r1. `strict_closed` is **false** (the
joins are made by reading). No node closes; nothing here is about a specific orbit.

## 0. What this version adds over the first

The first version audited r6's four unshown steps and settled three, then left `r-return-r3` as
the union of four items: the comoving-frame bookkeeping of sorry A in **space** (one named
`sorry`), `N1`/`N2` (sorry C, equal masses beyond finite order), and the numeric value of `C_A`.
This version changes the outcome on all four, and finds a real gap in the first version's spatial
formula.

| Item of the first version | Now |
| --- | --- |
| `sorry_comoving_frame_bookkeeping` (A spatial) | **shown**: the frame couplings are strictly *below* the planar Z1 rate (section 3). No sorry. |
| `N1`, `N2` (equal masses to all orders) | **not needed**: a finite-order argument gives all that the conclusion uses (section 4). The all-orders claim stays open, but it is stronger than the leaf needs. |
| numeric value of `C_A` | **not a missing step**: `C_A` is a function of the orbit data, not one number (section 5). Only its finiteness is used. |
| the spatial leading coefficient | **corrected**: the first version dropped a factor `sin iota`, and missed the degenerate direction `iota = 0` (section 2). |

The last row is the substantive new result: the first version's spatial modulus
`e(R) = C |1 - 5 cos^2 iota_inf| (a/R)^(5/2)` is **incomplete**.

## 1. Reading, sources, joins

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R/M0 rows, tree), `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` (R rows), `B-NONH-AUDIT.md` section 5 | read |
| [r6-forced-eccentricity](r6-forced-eccentricity.md), [sorryA](r2-g6-r-circular-sorryA-averaging-remainder.md), [sorryB](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md), [sorryC](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) | read in full |
| [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) (+ its `.chem.py`) | read in full |
| [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) | read |
| [CORE-c1-drift](CORE-c1-drift.md) (header, 1, 4), [CORE-c3-p2](CORE-c3-p2.md) (header) | read |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | **not read here**; used only as quoted inside sorryB, sorryA and r6 |
| notes 41, 182 | **not read**; used only as quoted inside r6 |
| Kozai 1962, Lidov 1962, Ford-Kaula-Tremaine 2000, Naoz 2016, Banach 1938, Arnold/Neishtadt, Sanders-Verhulst, Chazy, McGehee, Marchal-Saari | **not read**; nothing rests on them |

**Joins made by reading (no program checks them).**

1. **J1.** r6's identities: the tidal force `f = G m3 [F(Y - a_m q) - F(Y + b_m q)]`, its Taylor
   multipole expansion, and `E' = 2(v.f)q - (q.v)f - (q.f)v` (`kappa = 1`).
2. **J2.** The outer-orbit inputs (O1)-(O6) of sorryA section 2, from r1 and the sorry-B leaf. In
   particular **(B3)**: the outer direction turns at `|Yhat'| = |h_o|/R^2 = O(R^-2)`.
3. **J3.** Every inequality and integral of sorryA sections 3-6: integration by parts, the
   Gronwall closure, the Lipschitz constants, the Taylor bound `|D^k F| <= sqrt2 (k+1)! |x|^(-k-2)`,
   the comoving-frame ordering of section 3, and the finite-order remainder of section 4.
4. **J4.** Units `kappa = a_inf = 1` and the passage back by dimension.
5. **J5.** Analytic dependence (Cauchy/Weierstrass) of the tail-integral map `G(E_0)` of section 6,
   uniformly in the section radius `R_0`.
6. **J6.** The 3D osculating chart `(h, E, phi)` and the reduction `E' = Phi(q, v; Y)` in it (the
   vector analogue of sorryA section 1); the planar version is machine-checked in the sorryA
   program, the 3D one is taken as standard.

No outside paper was opened. Nothing rests on an unread source.

## 2. The spatial leading coefficient carries `sin iota` (correction)

### 2.1 What the first version wrote, and why it is wrong

The first version's section 4.4 concluded, for `cos^2 iota_inf != 1/5`,
`e(R) = |E(R)| = C |1 - 5 cos^2 iota_inf| (a_inf/R)^(5/2) (1 + O(R^-1/2))`. The modulus of the
octupole averaged rate is, however, **not** `(15/16)|d| mu3 R^-4 |1 - 5 cos^2 iota|`. It is that
times `sin iota`:

    |<Phi_2>| = (15/16) |d| mu3 R^-4 |1 - 5 cos^2 iota| sin iota,      (2.1)
    |<Phi_2>|^2 = (225/256)(y1^2 + y2^2)(1 - 5 y3^2)^2,       cos iota = y3,   (2.2)

because the direction is `hhat x Yhat`, whose modulus is `sin iota`. The program checks (2.2)
exactly (`the_octupole_mean_modulus_carries_the_sine_of_the_inclination`) and the vector identity
from which it comes (`spatial_octupole_mean_is_one_minus_five_cos_squared_times_y_cross_h`). The
first version carried `(hhat x Yhat)` in its middle line and then dropped its modulus in the last
line; the modulus is `sin iota`. So the correct spatial modulus is

    e(R) = C |1 - 5 cos^2 iota_inf| sin iota_inf (a_inf/R)^(5/2) (1 + O(R^-1/2)),   (2.3)
    C = (3 sqrt2/16) |d| mu3 sqrt(kappa/K).

The planar value is recovered: in the plane `cos iota = 0`, `sin iota = 1`, so (2.3) is r6's
planar `C (a/R)^(5/2)`. r6's own space formula is written **vectorially** with `(hhat x Yhat)` and
is correct; the error is only in the first version's scalar restatement.

### 2.2 The degenerate directions are two, not one

(2.3) shows the leading coefficient `|1 - 5 cos^2 iota| sin iota` vanishes in **two** distinct
geometric ways:

- `cos^2 iota = 1/5` (so `sin^2 iota = 4/5 != 0`): the `1 - 5 cos^2 iota` factor dies;
- `sin iota = 0`, i.e. `iota = 0` or `iota = pi` (the outer direction along the inner angular
  momentum `hhat`): the direction `hhat x Yhat` dies while `1 - 5 cos^2 iota = -4 != 0`.

The first version named only `cos^2 iota = 1/5`. The program checks both, and that they are
distinct (`the_leading_octupole_modulus_vanishes_at_iota_zero`,
`the_two_degenerate_directions_are_distinct`). At either, the leading source is lost and the next
order takes over: `e(R) = O(R^-3)`, set by the quadrupole oscillation `Z0_vec` of section 3. At
`iota = 0` even the octupole averaged rate is the **zero vector**, not merely a small one. So the
corrected statement is: `e(R) ~ R^(-5/2)` off the set
`iota_inf in {0, pi} ∪ {cos^2 iota_inf = 1/5}`, and `e(R) = O(R^-3)` on it, `d != 0`.

This matters for node R: the first version reported a single degenerate inclination; there are
four points on the inclination circle `[0, pi]` (`iota = 0`, `iota = pi`, and the two solutions
`cos iota = +-1/sqrt 5` of `cos^2 iota = 1/5`). All give `R^-3`, not `R^(-5/2)`.

## 3. The comoving-frame bookkeeping, discharged

The first version kept `sorry_comoving_frame_bookkeeping` as the one unshown step of sorry A in
space. It is not needed. `Z0_vec` is the zero-mean antiderivative of `Phi_1` in the fast phase
`phi` (program: `z0_vec_is_the_zero_mean_antiderivative_of_the_quadrupole_rate`). Its time
derivative at fixed `phi` is the sum of four slow rates:

    Z0_vec' = d_R Z0_vec · R' + d_theta Z0_vec · theta' + d_hhat Z0_vec · hhat' + d_Yhat Z0_vec · Yhat'.  (3.1)

With `|Z0_vec| = O(R^-3)`, `|R'| = O(R^-1/2)` (sorryB (B1)), `|Yhat'| = |h_o|/R^2 = O(R^-2)`
(sorryB (B3), join J2), and `|hhat'| = O(R^-3)` (the averaged quadrupole torque, one power of
`R^-3`), the four rates are

    d_R Z0_vec · R'      ~ R^-4 · R^-1/2 = R^-9/2,
    d_theta Z0_vec · theta' ~ R^-3 · R^-2 = R^-5,
    d_Yhat Z0_vec · Yhat'  ~ R^-3 · R^-2 = R^-5,
    d_hhat Z0_vec · hhat'  ~ R^-3 · R^-3 = R^-6.                          (3.2)

Now `Z1_vec`, the second integration by parts, is the `phi`-antiderivative of `-Z0_vec'`. It exists
because `Z0_vec'` has zero `phi`-mean: `Z0_vec` has zero `phi`-mean for every `t` (it is defined as
a zero-mean antiderivative), so `d/dt <Z0_vec> = <Z0_vec'> = 0`. Dividing by the fast frequency
`n = O(1)`, its size is the largest rate of (3.2), namely `R^-9/2`:

    |Z1_vec| = O(R^-9/2).                                                     (3.3)

So the frame couplings `R^-5`, `R^-6` are **strictly smaller** than the planar `Z1` rate `R^-9/2`
(`9/2 < 5 < 6` in decay exponents), which the program checks
(`the_frame_couplings_are_below_the_planar_z1_rate`). The moving plane therefore needs no separate
estimate: `Z1_vec` already absorbs it, and `|Z1_vec| = O(R^-9/2) < R^-4` sits inside the remainder
`rho`. This is why sorry A survives in space with the planar structure and the spatial `Z0_vec`.

**Where the first version went wrong.** It recorded `|Yhat'| = O(R^-3/2)` and so put the `Yhat`
coupling at `R^-3 · R^-3/2 = R^-9/2`. sorryB (B3) gives `|Yhat'| = |h_o|/R^2 = O(R^-2)`, one factor
`R^-1/2` *smaller* (it decays faster) than stated, giving the coupling `R^-5`. Because `R^-5` is
still below `R^-9/2`,
the first version's conclusion (the frame terms are absorbed) survives; only its stated reason was
wrong, and it was wrong in the direction that made a separate estimate look necessary. There is no
separate estimate. `R^-3/2` is the `R`-derivative `d theta/dR = theta'/R'`, not the time derivative;
the bookkeeping is in time.

## 4. Equal masses: finite order suffices, `N1`/`N2` are not needed

The first version carried sorry C as the two named steps `N1` (all-order equivariant normal form)
and `N2` (its composition), and used them to reach `e(R) = |Z0_vec|(1 + o(1))`. That is stronger
than the leaf needs. The conclusion uses only a finite-order remainder:

- **Planar (sorry-A leaf section 7.1).** At `d = 0` the octupole force `f2` vanishes (`even_degrees_
  carry_the_mass_difference_factor`), so the secular map `M` and the oscillation `Z2` are zero.
  Removing `Z0`, `Z1`, `Z3` finitely and applying the reversed Gronwall closure gives
  `E = Z0 + O(R^-9/2)`; the program checks the two pure-number steps
  (`the_closure_step_doubles_the_forcing`, `the_sup_norm_pass_from_the_vector_to_the_modulus`).
- **Space.** The same finite removal, with `Z0_vec, Z1_vec, Z3_vec` and the frame couplings of
  section 3, gives `E = Z0_vec + O(R^-9/2)`. The frame couplings `R^-5, R^-6` are inside `R^-9/2`,
  so no new term appears.

Hence, for equal masses and `E_inf = 0`,

    e(R) = |Z0_vec| (1 + O(R^-3/2)),   for |Z0_vec| bounded below (section 7),            (4.1)

(When `|Z0_vec|` is not bounded below -- it can vanish off the plane, section 7 -- only the
upper bound `e(R) = O(R^-3)` is used, which is all the leaf needs.)

which is the content the leaf needs, obtained from a **finite** averaging. The all-orders
statement of sorry C ("the mean of `E` is zero beyond every finite order") is **not needed** and
is left open as a stronger claim; `N1`/`N2` as stated are not steps of this proof, so they are no
longer named `sorry`s here. This is not a weakening: (4.1) is exactly the finite-order statement
that the forced-eccentricity order and the sharpenings rest on.

## 5. `C_A` is a function of the orbit, not a missing number

The first version listed "the numeric value of `C_A`" as open (finite arithmetic). `C_A` (sorryA
section 6) is built from `a_P, V0, H, C_W, c2, c_a`, which depend on the masses, `E`, `L` and the
hit distance `d` of the orbit. It is therefore a **function of the orbit data**, not a single
number; a theorem that uses it only needs it finite, and its explicit formula shows every term
finite (`J_m = sqrt(2/(3K))/(m - 3/2)` with `m > 3/2`, and the orbit data finite). So this is not
an unshown step of the proof; it is a well-defined finite expression. The program checks the
pure-number pieces that enter it (`111/64`, `78`, the exponent table, the `9/128`).

## 6. The corrected spatial theorem, and D

Under (O1)-(O6), `E_inf = 0`, `d != 0`, and the section 3 bookkeeping:

    E(t) = T_vec(t) + Z0_vec(t) + rho(t),      |rho(t)| <= C_A' (a_inf/R)^4,
    T_vec(t) = (15/16) |d| mu3 n a_inf^4 int_t^inf R(s)^-4 (1 - 5 cos^2 iota(s)) (hhat x Yhat)(s) ds,

so, with `Z0_vec` as in section 5 and off the degenerate set of section 2.2,

    e(R) = C |1 - 5 cos^2 iota_inf| sin iota_inf (a_inf/R)^(5/2) (1 + O(R^-1/2)),   (6.1)
    C = (3 sqrt2/16) |d| mu3 sqrt(kappa/K),

and `e(R) = O(R^-3)` at `iota_inf in {0, pi}` or `cos^2 iota_inf = 1/5`. This is r6's spatial
claim, corrected by the factor `sin iota_inf` and with the two extra degenerate directions. It is
**proved conditional on** the joins J1-J6.

**D, the submersion.** Let `Phi: D -> R^2` map a parabolic departure to `E_inf`, parameterized at
`R = R_0` by `E_0` with `E_inf = E_0 + G(E_0)`, `G(E_0) = int_{t_0}^inf E'(s) ds`. Then
`|G| <= 4 mu3 J_3 R_0^(-3/2)` and, by J5, `|dG/dE_0| <= |G|/r < 1` for `R_0` large, so
`dPhi/dE_0 = I + dG/dE_0` is invertible (the program checks the rank-two arithmetic and the
threshold). Hence `{E_inf = 0}` is codimension two in the departure set, not the codimension one of
r6's first count. The only unshown input is J5; this discharges r6's item D, and it says nothing
about whether any specific rational start departs circularly.

## 7. The spatial quadrupole oscillation (unchanged, re-derived)

`Z0_vec` is the zero-mean antiderivative of `Phi_1`, in the instantaneous plane, independent of
`y3`. The program checks its modulus

    |Z0_vec|^2 = 9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2,   a = sin^2 iota,  X = cos^2(phi - theta),

and its range over `X in [0, 1]`:

| `a = sin^2 iota` | `min |Z0_vec| / (mu3 R^-3)` | `max |Z0_vec| / (mu3 R^-3)` |
| --- | --- | --- |
| `0 <= a <= 5/12` | `|1 - 4a|` | `1 + a` |
| `5/12 <= a <= 2/3` | `(4/3) sqrt(3a - 1)` | `1 + a` |
| `2/3 <= a <= 1` | `(4/3) sqrt(3a - 1)` | `4a - 1` |

The planar case `a = 1` recovers `[4 sqrt2/3, 3]`. Two facts carry over from the first version and
are re-checked: the spatial oscillation **can vanish** (`a = 1/4`, `X = 0`,
`the_spatial_oscillation_can_vanish`), so off the plane there is no positive lower bound and the
equal-mass lower bound `e >= (4 sqrt2/3) mu3 (a/R)^3` is **planar-only**; and the oscillation is
never larger than `3 mu3 (a/R)^3`, with equality only at `a = 1`.

## 8. Link to node R

The forced-eccentricity asymptotic is the first-leg tool of node R. At a circular-limit departure
with `d != 0`, `e(R) ~ C |1 - 5 cos^2 iota_inf| sin iota_inf R^(-5/2)` off the degenerate set of
section 2.2, and `e(R) = O(R^-3)` on it; at equal masses `e(R) = |Z0_vec| (1 + o(1))` with
`|Z0_vec| = O(R^-3)`. All of these **decay faster** than `R^(-1/2 - delta)` for every `delta < 2`
(their exponents `5/2` and `3` exceed `1/2 + delta`, so the quantities are *smaller*), so
note 182's eccentricity hypothesis `e >= R^(-1/2-delta)` fails at every such departure. This
removes note 182 as a route at circular-limit departures (it does not say note 182 is false),
consistent with `CONTINUE.md`'s "the grid route to node R fails". The genuinely open statement this
leaves in place is P (the radial circular first leg with no eccentricity lower bound), isolated in
[b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md); the asymptotic here supplies its
order and constants but not its truth. No node closes, and no rational start is decided either way.
No timeout is used as proof anywhere here.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-forced-eccentricity-sorries.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-forced-eccentricity-sorries.chem.py
```

Recorded exactly: `ok (21 theorems; resting 3 on assumptions)` for both. `--sorries` lists
**none**. The 3 "assumptions" are the `given(...)` hypotheses of
`the_vertex_value_is_16_3a_minus_1_over_9`, `the_closure_step_doubles_the_forcing`,
`the_sup_norm_pass_from_the_vector_to_the_modulus`. The new exact checks are
`the_octupole_mean_modulus_carries_the_sine_of_the_inclination` (the `sin iota` factor, (2.2)),
`the_leading_octupole_modulus_vanishes_at_iota_zero` and `the_two_degenerate_directions_are_distinct`
(the second degenerate direction), and `the_frame_couplings_are_below_the_planar_z1_rate` (the
section 3 ordering). An independent `sympy` recomputation of `|Z0_vec|^2` and of `|<Phi_2>|^2`
agreed with the program (scratch, not kept). No float run. The general-theorem check
`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run: no file there was
changed, and the final judge owns full checks. No node closes.

## 10. What stays open

- The all-orders equal-mass statement (sorry C as stated, `N1`/`N2`): open, but **stronger than
  needed** by this leaf (section 4).
- The joins J1-J6, of which J5 is load-bearing for D.
- The `E_inf != 0` case of sorry A (not asked).
- Node R itself, and statement P, which the asymptotic here orders but does not prove.
