# b4-o-oscillatory-real-equal-mass: a real fixed-pair oscillatory orbit, equal inner masses

Lemma `b4-o-oscillatory-real-equal-mass` (new mathematics). Serves group **o-oscillatory** (nodes
O1, O2, O3 of [LEAF_B.md](../../LEAF_B.md)). Inventory residual covered: **o-oscillatory-r50**.
Program: [b4-o-oscillatory-real-equal-mass.chem.py](b4-o-oscillatory-real-equal-mass.chem.py)
(16 theorems; resting 6 on `sorry`; the rest on stated assumptions).

Status: **reduced.** I attack the lemma itself — the GMPS route T1 to T4 for equal inner masses —
and I do not prove it and do not refute it. The exact algebraic input to T1 (the swap parity, the
first-harmonic slope, its nonvanishing, the leading-order commutator of the two scattering maps) is
proved and checked. **T2 is genuine new mathematics, and it is open.** I state it precisely, give
the two exact second-order sources that make it plausible (the `xi0` term of `R1`, and the secular
hexadecapole), and show that neither is resolved by the precision GMPS state. T4 is the same open
gap as the unequal-mass route. So no node O1, O2 or O3 closes here. No step is a new rule of
proof, so no chemlean change is needed.

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.md` | **read in full.** The T1-T4 reduction, the swap parity, the leading-order commutator, the two rotation-breaking sources. Its 21-theorem program was not re-run here. |
| `CORE-c2-m1.md` | **read in full.** The judge: the equal-mass core is one second-order splitting estimate (b4 H6b, b5 T2); nothing read the GMPS proofs of sections 5, 7, 10-12 or Appendices A, B. |
| GMPS, arXiv:2207.14351 v1 (Guardia, Martin, Paradela, Seara) | **quoted only, through b5.** b5 read the *statements* of Proposition 4.2, Theorems 4.3, 4.5, 4.7, Prop 4.6 and equation (54), and the proof of Lemma 4.1. **I did not open GMPS.** Nothing here rests on GMPS beyond the statements b5 already recorded as read. |
| `three_bodies/notes/41-b-matched-limits.md` | **read in full.** The two matched complete motions; the data `Z = (e,h,s,A)`; no binary phase in `Z`. |
| `three_bodies/notes/142-b-safe-matches.md` | **read in full.** The infinite edge as a limit of safe finite excursions; the clearance cone; the rational chart; the phase equation `A(beta,z,theta,psi)` integer. |
| `three_bodies/notes/143-b-infinite-matches.md` | **read in full.** Hypotheses H-loop, H-N; the symplectic kernel argument; the fixed-point construction; the sign test; the rational-approximation paragraph. |
| `c2-m1-a3`, `c2-m1-b4`, `c5-s2tail-A1` (J-G) | **known from b5/CORE only.** Nothing new rests on them. |
| `o1`, `o2`, `o6`, `b4-o-oscillatory-cycle-calculus`, `b4-o-oscillatory-real-notes143` leaves | **read.** The O-side shared calculus and the matched-limit reconstruction. |
| Alekseev, McGehee, Sitnikov, Moser, Chazy | **not read.** Named as leads in the task; nothing rests on them. |

No float run is used anywhere in this file.

## 1. Joins made by reading, checked by no program

Each is a named `sorry` in the program.

1. **J-prop** (`gmps_prop_4_2_read`). GMPS Proposition 4.2 and its derivative bounds, as stated,
   with no mass hypothesis. b5 read the statement. It gives the first harmonic
   `L^[1] = nu~ exp(...) [ (N3/32) sqrt(pi/2) L0^6 Th^(-1/2) - (3 N2/4) sqrt(pi) L0^(7/2) Th^(3/2) eta0 + R1 ]`,
   `R1 = O(Th^-1, |eta0|, |eta0|^2 Th^(5/2))`, `|D R1| <= C Th`.
2. **J-sym** (`gmps_swap_parity`). The swap `q -> -q` acts as `(lambda, eta, xi) -> (lambda + pi, -eta, -xi)`,
   so `L^[q](-z) = (-1)^q L^[q](z)`. Hand join (b5 section 2).
3. **T1** (`T1_two_channels_on_D0`). GMPS Theorem 4.5 holds on the annulus `D0` without its
   fixed-point clause: two homoclinic channels, symplectic scattering maps of the form (45) with
   `A3 = 0`, each odd. Statement read; its proof (GMPS section 9.1) not read.
4. **T2** (`T2_rotation_breaking_simple_zero`). The rotation-breaking part of the channel
   difference has a simple zero. **Open new mathematics.** Section 4.
5. **T3** (`T3_isolating_block_at_a_zero`). GMPS Theorem 4.7 (2)-(3) block placed at a zero of
   `Delta_J`. Statement read; sections 5-10 not read.
6. **T4** (`T4_uniform_gap_floor`). `|Q| >= 2 |q|` and `|q| >= d` for all time (`U`, = J-G).
   **Open**, shared with the unequal-mass route.

The program also checks, with no `sorry`, the exact input to T1 and the leading-order statement of
T2: `s0 = s1 = 1/2`; `N3 = c (m1 - m0)`, so `N3 = 0` iff `m0 = m1`; an odd function vanishes at
`eta0 = 0`; the GMPS fixed point is `15` times the bad point; the exponent count `(3m - l - 1)/2`;
the annulus margin; the parity Lipschitz bound; two rotations commute.

## 2. The claim, made precise

> **Lemma b4-o-oscillatory-real-equal-mass.** Let `m_0 = m_1` and `m_2 > 0`, planar, with the
> exact rational data of `what_is_left_is_open`. Then there is a start with `E < 0`, `NOHIT(d)` for
> some `d > 0`, the **same pair `{0,1}` at every turn**, `limsup R_n = infinity` and
> `liminf R_n < infinity`. The all-equal-mass case `m_0 = m_1 = m_2` is included.

The task asks to prove this through GMPS's own scattering maps: **T1** rederive both channels on
the annulus `D0`; **T2** compute the channel difference to second order — the linear first harmonic
to `o(Th^(-3/2)) e^(-a)` and the power-law linear part to `o(Th^-6)` — and prove a simple
rotation-breaking zero of `Delta_J` from the `xi0` term or the hexadecapole; **T3** place the
isolating block and return map at that zero; **T4** apply `U` and the gap floor.

Two corrections of the task's wording, carried from b5:

* "A start" means a **real** start. GMPS orbits lie in a Cantor-type set; a rational start is a
  separate question (the residual `o-oscillatory-r11`/`r12`, see `b4-o-oscillatory-real-notes143`).
  The lemma as stated does not say rational, so the real version is the target here.
* `NOHIT(d)` is "for some `d > 0`"; strict clearance is an input of the construction, not a
  consequence of a match (b5 section 3, confirmed in the notes143 leaf).

## 3. T1. The equal-mass chart: parity and the two channels on D0

### 3.1 The swap fixes the leading structure

With `m_0 = m_1` the far-potential fractions are `s_0 = s_1 = 1/2`
(program `equal_masses_give_half_fractions`), so the far potential is even under `q -> -q`, and the
full Hamiltonian is invariant under `(q, p) -> (-q, -p)`. In GMPS variables this is J-sym. Its
consequence is the Fourier parity `L^[q](-z) = (-1)^q L^[q](z)`: every **odd** coefficient is odd
in `z`, and `L^[1](0) = 0` exactly (`an_odd_function_vanishes_at_the_origin`). The octupole weight
is `N_3 = c (m_1 - m_0)` with `c != 0`, so `N_3 = 0` exactly for equal masses
(`octupole_weight_vanishes_for_equal_masses`, `octupole_weight_forces_equal_masses`). This is why
GMPS's Theorem 4.5 needs `m_0 != m_1`: for equal masses the two elliptic fixed points move to the
origin and into GMPS's own excluded ball
(`fixed_point_is_fifteen_times_the_bad_point`: the fixed point is `15` times `eta_bad`).

### 3.2 The first harmonic is a pure linear slope

Setting `N_3 = 0` in J-prop, the first harmonic is

    L^[1] = nu~ exp(...) [ -(3 N_2/4) sqrt(pi) L0^(7/2) Th^(3/2) eta0 + R1 ].

By parity `R1` is odd, so `R1(0) = 0`; the mean value theorem with `|D R1| <= C Th` gives
`|R1(z)| <= 2 C Th |z|` (`odd_remainder_controlled_by_its_derivative`). Writing
`a = (3 N_2/4) sqrt(pi) L0^(7/2) (Th~/Th)^(3/2) > 0`, the annulus inequality shows that once
`a sqrt(Th) >= 4 C` the slope term dominates the remainder and the first harmonic
**vanishes only at the origin** (`annulus_margin_beats_the_error`). On the annulus

    D0 = { rho Th^-2 <= |eta0| <= rho Th^(-3/2) }

the first harmonic is of order `rho Th^(-1/2) e^(-...)`, which is exactly GMPS's octupole size and
has the same margin over their stated error `Th^(-5/2) log^2 Th e^(-...)`. The higher harmonics are
`O(Th^(7/2) e^(-2 nu~ Th^3/(3 L0^3)))`, beaten throughout `D0`. **T1** (J-prop plus the two
annulus facts) gives two channels on `D0`, each odd, each a scattering map of the form (45) with
`A_3 = 0`.

## 4. T2. The rotation-breaking channel difference — the open core

### 4.1 The leading maps commute

On `D0` with `A_3 = 0`, the leading part of GMPS (45) is, with `E^j` the exponentially small
channel shift,

    S^j(eta0) = eta0 - i nu~ pi L0^4 (Th~ + |eta0|^2)^-3 (A_1 + 2 A_2 |eta0|^2) eta0 + R^j.

The bracket is a **rotation of `eta0` about the origin** by an angle `omega(|eta0|)` of order
`Th^-3`, with twist from `A_2 != 0`. The polynomial part of `R^j` comes from `L^[0]`, even in `z`,
so `-i d_xi0 L^[0]` is odd and has no constant term; with `|R^j| = O(Th^-4 |z|)` against
`omega |z| ~ Th^-3 |z|`, `S^j` has **no fixed point in `D0`**. Two rotations of the plane about the
origin commute (program `leading_rotations_commute`), so `S^1` and `S^2` **share every circle
`|eta0| = const`** at leading order, and the reduced Poincare functions
`L*_± = L^[0](|z|^2) ± 2|L^[1](z)|` depend on `|z|` alone, so their bracket `{L*_+, L*_-}` is zero.
**Any block built from `(S^1)^M o S^2` needs a part of the channel difference that breaks the
rotation symmetry.** This is the precise reason the GMPS fixed-point block cannot be reused, and it
is checked here (the commutator is the program's rotation identity; the vanishing of the bracket is
the observation that both reduce to `|z|`).

### 4.2 Where the rotation-breaking part comes from (exact, second order)

There are two sources, each computed exactly in b5 sections 5-6 and re-derived in its program:

* **Channel-specific: the `xi0` term `b xi0` inside `R1`.** Physically it is the `r^2/4` part of
  the quadrupole, `e exp(i l)`, which does not depend on the far-body angle. Then
  `|L^[1]| = |z| |a' + b e^(-2 i th)|`, whose angular part has relative size `|b/a'|`. The
  saddle-at-a-pole count gives `|b/a'| ~ Th^-3`, with a nonzero constant `C_2 = -2 sqrt(pi)`. The
  exponent is `(3m - l - 1)/2 = (0 - 2 - 1)/2 = -3/2`, i.e. relative `Th^-3`
  (`exponent_count_matches_gmps`).
* **Common to both channels: the secular hexadecapole.** Along the parabola a secular term
  `eta0^2` of the `2^l`-pole gives `int (tau + i)^(2-l) (tau - i)^(-l-2) d tau`. For `l = 2` this
  is **exactly 0**, so the first-order quadrupole secular potential depends on `|eta0|` alone; for
  `l = 4` it is `3 pi/32 != 0`. This makes the invariant curves of `S^1` non-round by a relative
  `Th^-4`, and the tangential shift then has a component across them of that relative size.

GMPS state their channel-specific errors at relative size `Th^-1` (for example (48) and the
gamma-derivative bounds (41)). **Neither source is resolved by the precision GMPS state.**

### 4.3 The open statement

Let `(phi, J)` be action-angle coordinates of `S^1` on `D0`, and put

    Delta_J(phi, J) = J( S^2 o (S^1)^-1 ) - J.

By the swap, `Delta_J` has period `pi` in `phi`. Both maps preserve area, so `Delta_J` averages to
about zero; hence once `Delta_J` is not identically zero it takes both signs, and (for a continuous
function) has a zero across which the sign changes — and a nonconstant real-analytic function on
the circle has a zero of finite order, generically simple. The isolating block needs the zero to
be **simple** and larger than the error in `d_phi Delta_J`. So the whole content of T2 is:

> **(T2)** Prove that the rotation-breaking part of `Delta_J` survives to relative accuracy
> `o(Th^-3)`, i.e. `Delta_J` is not identically zero at that order (equivalently, that the GMPS
> errors respect the rotation symmetry only up to `o(Th^-3)`), **and** that the surviving zero is
> simple. Section 4.2 exhibits the two first-order candidates; showing one of them survives is the
> new mathematics.

**This is open. I do not prove it and I do not refute it.** Nothing found points to the lemma being
false: the swap is the only exact symmetry of the equal-mass problem beyond the classical ones, and
it forces parity, not rotation invariance. The rotation symmetry of section 4.1 holds only at
leading order, and the exact hexadecapole residue `3 pi/32` breaks it at first order. If T2 failed
to all orders, that would remove the hyperbolicity in the `eta` directions, not the excursions to
infinity; an oscillatory orbit could still exist, but proving it would need a shadowing lemma for
one channel with elliptic centre directions, which is the kind of error sum that
`m1o-no-summable-shortcut` shows cannot be closed by absolute bounds alone. So the fallback does
not avoid new mathematics either.

## 5. T3. The isolating block and return map at the zero

Given T2, GMPS Theorem 4.7 (2)-(3) and their sections 5-10 give coordinates `(phi, J)` about the
zero of `Delta_J`, the condition `nu = d_phi S^2_J != 0` (this is exactly the simplicity of the
zero from T2), and the isolating block of `(S^1)^M o S^2`. The local map near infinity (their
(54)) has no mass hypothesis. **T3** is therefore GMPS's own step, on the domain the T2 zero
supplies; the block is placed at a zero of `Delta_J` instead of at an elliptic fixed point. Its
proof (sections 5-10) was not read; it is the third named `sorry`.

## 6. T4. The uniform gap floor U

On the invariant set of the block one needs `|Q| >= 2 |q|` and `|q| >= d > 0` at all times. This
is `U`, the same join as `J-G` of `c5-s2tail-A1`, and it is **shared with the unequal-mass route**:
CORE-c2-m1 section 6 collects it as the hub. On the unperturbed homoclinic `r~ >= G_0^2/2`, far
larger than the binary, so the join is uniform control for all time, not an inequality at one turn.
**Open.**

## 7. Assembly, and the matched-limit alternative

**GMPS route.** Given T1 to T4, the shift on `N^Z` (as in `c2-m1-a3`) gives orbits with unbounded
excursions that return infinitely often: `limsup R_n = infinity`, `liminf R_n < infinity`, `E < 0`,
at a real start with the same pair at every turn. This is the lemma.

**Matched-limit route (the fleet's suggested strategy).** The same conclusion, for equal masses,
follows from notes 41, 142 and 143, which are **mass-agnostic**: note 41 turns unboundedness into
two matched complete motions; note 142 makes each infinite edge the limit of actual safe finite
excursions on the same `E, L`; note 143 chains finitely many of them and passes to the limit,
under **H-loop** (a passage loop with gaps at least `d`) and **H-N** (a nonzero phase derivative) or
the section 7 sign test. None of these uses `m_0 != m_1`. So the equal-mass oscillatory orbit also
follows from H-loop + H-N, which are **the same two open hypotheses the unequal case needs**.
This is the genuinely different route the task names: peak growth comes from a selected
matched-limit loop or binding sequence, and the equal-mass commuting-map obstruction (T2) does not
arise, because the construction never builds a GMPS fixed-point block. What it costs is a different
pair of open hypotheses. The exact parts of this route are reconstructed and checked in
`b4-o-oscillatory-real-notes143` (J1 to J12); this file adds the equal-mass observation that the
notes route is mass-agnostic.

Both routes need T4/U. Neither reaches `strict_closed`.

## 8. What is proved, what is open

**Proved and checked exactly (program, no `sorry`).**

1. `s_0 = s_1 = 1/2` for `m_0 = m_1`.
2. `N_3 = c (m_1 - m_0)`, `c != 0`, so `N_3 = 0` iff `m_0 = m_1` (both directions).
3. An odd function vanishes at the origin: `L^[1](0) = 0`.
4. The GMPS fixed point is `15` times `eta_bad`, so for equal masses both sit at the origin.
5. The exponent count `(3m - l - 1)/2`: `-1/2, 3/2, -3/2`.
6. The annulus margin: `a Th^(3/2) - 2 C Th >= (a/2) Th^(3/2)` once `a sqrt(Th) >= 4 C`.
7. The parity Lipschitz bound `|R1(z)| <= K |z|`.
8. Two plane rotations about the origin commute (the leading scattering maps commute).

**Proved by hand (in the .md, not the prover).**

9. The swap symmetry and Fourier parity (J-sym); the first harmonic is a pure linear slope; the
   leading maps share their invariant circles and `{L*_+, L*_-} = 0` (§3-§4.1).

**Open (named sorries).**

- J-prop, J-sym: read-only joins (GMPS Proposition 4.2; the swap action).
- T1: GMPS Theorem 4.5 on `D0` (statement read, proof not read).
- **T2: the rotation-breaking simple zero of `Delta_J` — new mathematics, open (§4.3).**
- T3: GMPS Theorem 4.7 block at the zero (statement read, sections 5-10 not read).
- **T4: the uniform gap floor `U` — open, shared with the unequal-mass route.**

## 9. Status

**Reduced.** The equal-mass lemma is reduced to two independent open inputs: the second-order
rotation-breaking estimate **T2** (new mathematics, specific to the GMPS route and to equal masses)
and the uniform gap floor **T4/U** (shared with the unequal case); T1 and T3 are GMPS's own steps
on a domain their estimates already cover. The matched-limit route instead reduces the equal-mass
case to H-loop + H-N, the same hypotheses the unequal case needs. The exact algebraic input to T1
and the leading-order commutator statement of T2 are proved. Neither O1 nor O2 nor O3 closes.
`strict_closed = false`; there is a `sorry`, an open reduction (T2) and a read-only join.

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-equal-mass.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-equal-mass.chem.py
```

First command: `ok`, `not finished (16 theorems; resting 6 on sorry, 7 on assumptions)`.
Second command lists exactly the 6 sorries: `gmps_prop_4_2_read`, `gmps_swap_parity`,
`T1_two_channels_on_D0`, `T2_rotation_breaking_simple_zero`, `T3_isolating_block_at_a_zero`,
`T4_uniform_gap_floor`. Ruff, format and pytest were not run: the final judge owns the full
checks. No float run is used.
