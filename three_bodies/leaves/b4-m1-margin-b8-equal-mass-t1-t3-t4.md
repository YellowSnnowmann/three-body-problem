# b4-m1-margin-b8: the equal-inner-mass T1, T3, T4, and the two exact obstructions to T3

Residual id `m1-margin-r13`. Group `m1-margin`, node M1 outside H (the margin for every trip;
same inner pair on consecutive trips). Program:
[b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py](b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py)
(17 theorems; `--sorries` lists 5 named steps, section 7). Markdown: this file. **Nothing else
was edited.**

**Status: reduced, with the obstruction located in GMPS's own printed estimates.** The lemma asks
for GMPS Theorem 4.5 on the annulus `D0` at `N3 = 0` without its fixed-point clause (T1), Theorem
4.7's block at a zero of `Delta_J` (T3), and the uniform gaps (T4), then a real equal-inner-mass
fixed-pair OS+ orbit and its block. This pass **reads GMPS Appendix C (Lemma C.2 and its proof) and
Sections 9.1-9.2 first-hand**, and shows:

1. **T1'** (the corrected T1) is proved-conditional on GMPS Prop 4.2 and Thm 4.3 as published and
   on one hand step (channel existence by the implicit function theorem). The original T1 is false
   as stated, in its phase-lock clause only.
2. **T3's no-go is proved relative to GMPS's printed formulas (45)/(161)**: at `N3 = 0` the
   leading map is a rotation about the origin, so it preserves `I = |eta0|^2` to `O(Theta^-6)`,
   is not hyperbolic, and no isolating block exists at that order. A `psi`-dependent ring breaker
   is necessary. This is unconditional only in that relative sense: the argument uses (45)/(161)
   at `N3 = 0`, which lies outside Theorem 4.5's stated hypothesis `m0 != m1` and rests on the
   channel-existence step (`channel_existence_by_the_implicit_function_theorem`).
3. **The two exact obstructions to T3.** (A) The ring of the equal-mass channels sits at
   `r* = (2/sqrt pi) L0^(1/2) Theta^(9/2) e^(-a)`, which lies **below the inner rim** `rho
   Theta^-2` of GMPS's domain `D~` (exponent gap `9/2 + 2 = 13/2`, and the factor `e^(-a)` beats
   every power of `Theta`). (B) GMPS's scattering map is printed only to `O(Theta^-6)` (eq (161)),
   while the channel shift is `~ Theta^(3/2) e^(-a)`, below it by `Theta^(15/2) e^(-a)`. So
   neither the domain nor the remainder reaches the ring breaker: T3 is not reachable from GMPS as
   published.
4. **T4** is proved from the hypothesis `U` (the triangle inequality, exactly).
5. The assembly of the OS+ orbit is conditional on T1', the ring breaker, T3' and T4.

This supersedes the first pass of this leaf on the framing: the first pass called the ring breaker
a *second-order* splitting estimate and sized it at relative `Theta^-3`; the reading below locates
the gap exactly in GMPS's printed errors (relative `Theta^(-3/2)` in Lemma C.2, and `O(Theta^-6)`
in (161)), which is the honest reason the estimate is needed. `strict_closed = false`.

## 0. Sources, read status, joins by reading

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. | **Read this pass** (ar5iv HTML, downloaded and read as text): the **statements** of Prop 4.2 with (32)-(35), Thm 4.3 with (36)-(41), Remark 4.4, Thm 4.5 with (44)-(48), Prop 4.6 with (49)-(50), Thm 4.7 with (51)-(54); **Section 9.1** (eqs (154), (156), (161), the `E_alpha`, `E_beta` and the derivatives of `M_alpha`, `M_beta`); **Section 9.2** (Lemmas 9.1-9.5); and **Appendix C** in full (Lemma C.1, Lemma C.2 with its proof, eqs (278)-(284), the saddle integrals `N(q,m,n)`, the Hansen coefficients `C_q^{n,m}` and their leading values). |
| GMPS sections 5, 7, 8, 10-12, Appendices A-B | **not read by me.** Prior leaves read parts of 5-8. Nothing here rests on them. |
| `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.md` | read in full (T1-T4, sections 4, 5, 7). |
| `c2-m1-b4-audit-where-gmps-use-n3.md` | read in full (H6a-H9, sections 1, 2, 4, 7, 9). |
| `b4-m1-margin-b7-equal-mass-splitting-h6b-h6c.md` | read in full. |
| `b4-m1-margin-local-08-gmps-control.md`, `b4-m1-margin-local-10-equal-block.md` | read. |
| `CORE-c2-m1.md`, `LEAF_B.md`, `ROUND2.md` | read. |
| GMS16, GSMS17, Heggie-Rasio, Wig90 | **quoted only** (from the prior leaves). Nothing here rests on them. |

Joins that no program checks:

1. **J-C2** (read this pass): Lemma C.2 and its proof, typed as printed. Its explicit bracket at
   `N3 = 0` is `-(3 N2/sqrt L0) eta0 + error`, with error terms
   `O(G0^(-5/2), G0^(-3/2) eta0, eta0 xi0, eta0^2 G0, xi0^2 G0)`: a constant, a `eta0`-linear term,
   and quadratic terms. There is **no printed `xi0`-linear term**.
2. **J-161** (read this pass): eq (161) and the power-law `O(Theta^-6)` remainder.
3. **J-45** (read): the printed maps (45), the constants (46), the fixed points (47), the
   separation (48), and Thm 4.7 with (49)-(54).
4. **J-par** (read, `c2-m1-b4` section 4): the swap `q -> -q` makes `L^[1]` odd in `z`.
5. **J-Kep** (textbook, recalled): the Kepler/Delaunay facts behind the parity.

Float runs: none. Every number in the program is an exact `Fraction` or a `show` identity.

## 1. The lemma, and what is proved

Notation (GMPS bodies 0 and 1 are the inner pair, `m0 = m1 =: m > 0`; body 2 the far body,
`m2 > 0`). `N2, N3` are (35); `L0 in [1/2, 2]`; `Theta` the large parameter; `Theta~ = Theta - L0`;
`eta0 in C` the scattering variable; `xi0 = conj(eta0)`; `a = nu~ Theta~^3/(3 L0^3)`;
`kappa = nu~ pi L0^4 Theta~^-3`; `A1 = 3N2/(8L0)`, `A2 = -3N2/(16L0^2)`,
`A3 = -N3 (15/(sqrt2 64)) L0^(3/2)`;
`D~ = D_{rho Theta^(-3/2)}(0,0) \ D_{rho Theta^-2}(eta_bad, conj eta_bad)` with
`eta_bad = N3 L0^(5/2) Theta~^-2/(24 sqrt2 N2)`. At `N3 = 0`, `eta_bad = 0` and `D~` is the
annulus `D0 = {rho Theta^-2 <= |eta0| <= rho Theta^(-3/2)}`. Write `I = |eta0|^2`,
`b = nu~ e^(-a) (3 N2/4) sqrt(pi) L0^(7/2) Theta^(3/2)`, and `r* = b/(kappa A1)`.

| Step | Verdict |
| --- | --- |
| T1' (corrected Thm 4.5 on `D0`, no fixed-point clause) | **proved-conditional** (Prop 4.2 + Thm 4.3 as published, and channel existence by hand) |
| T1 as worded (phase lock at `sigma = (j-1) pi`) | **false** at `N3 = 0` (the phase is `-arg eta0 + ...`) |
| T3 (Thm 4.7 block) | **no-go proved** relative to GMPS's printed (45)/(161) (outside Thm 4.5's `m0 != m1`); **not reachable from GMPS as published** (sections 3-4) |
| T4 (uniform gaps) | **proved** from the hypothesis `U` |
| Assembly (real equal-mass fixed-pair OS+ orbit) | **proved-conditional** on T1', the ring breaker, T3', T4 |
| the ring breaker (RB) | **open** — not supplied by GMPS's printed estimates |

## 2. T1': Theorem 4.5 on `D0` at `N3 = 0`

**The corrected statement.** For `m0 = m1 = m > 0`, every `m2 > 0`, `L0 in [1/2, 2]` and
`Theta >= Theta*`, on the annulus `D0`:

1. The two channels exist. Their phases are `sigma_j = -arg eta0 + (j-1) pi + O(Theta^(-1/2))`,
   `j = 1, 2`: **antipodal**, and **rotating with `arg eta0`**.
2. Each scattering map has the form
   `S^j(eta0) = eta0 [1 - i kappa (A1 + 2 A2 I)] + i (-1)^(j-1) b eta0/|eta0| + O(Theta^-6)`,
   is odd (`S^j(-z) = -S^j(z)`), and preserves `d eta0 ^ d xi0`. The shift is **tangential**: it is
   `-i d_xi0 L` at the true critical phase `sigma_j = -arg eta0 + (j-1) pi`, of modulus `b`, so it
   moves `eta0` along its circle and the fixed set is the **ring** `|eta0| = b/(kappa(A1 + 2 A2 I))`.
   GMPS print (161) at the phase-locked `sigma = j pi`, which gives the constant `i (-1)^(j-1) b`
   instead; the two forms differ by `O(b)`, below the `O(Theta^-6)` remainder, and only the
   tangential form is odd. The size `b` and everything below are unchanged.

**Why the original T1 fails.** GMPS fix the two phases at `sigma = (j-1) pi` by dividing
`M_Lambda = 0` by `-2 L^[-1]` and using `L^[-1] >~ Theta^(-1/2)` on `D~` (section 9.1). That lower
bound comes from the **constant term** of `L^[1]`, `(N3/32) sqrt(pi/2) L0^6 Theta~^(-1/2)`, which
vanishes at `N3 = 0`. What survives is the odd term `-b eta0` (parity, J-par), whose phase is
`arg eta0`, so the phase lock is false and the phases rotate.

**The proof, in pieces.**

* *Parity (J-par).* For `m0 = m1` the swap `q -> -q` is a symmetry, so `L^[1]` is odd and
  `L^[1](0) = 0`. With the printed `L^[1] = nu~ e^(-a)[-b0 eta0 + R1]`,
  `b0 = (3N2/4) sqrt(pi) L0^(7/2) Theta^(3/2)`, the remainder `R1` is odd.
* *The bracket is dominated by `-b0 eta0`.* The exponential prefactor `e^(-a)` multiplies the
  whole bracket. The printed bound `|D R1| <= C Theta` with `R1(0) = 0` gives `|R1(z)| <= C Theta
  |z|`, so `|L^[1]| >= nu~ e^(-a) |z| (b0 - C Theta)`, positive once `b0 Theta^-1 = (3N2/4)
  sqrt(pi) L0^(7/2) Theta^(1/2) > C`. So the bracket is `-b0 eta0 (1 + O(Theta^(-1/2)))`.
  (Program: the exponent `3/2 - 1 = 1/2 > 0`.)
* *Two channels.* The reduced Poincare function is `L* = L^[0] - 2|L^[1]| cos(sigma - psi)` with
  `psi = arg eta0`. Its critical points in `sigma` satisfy `sin(sigma - psi) = 0`, i.e.
  `sigma = psi + (j-1) pi`.
* *Channel existence and the map form.* At the nondegenerate critical phase the scattering time and
  map exist by the implicit function theorem, and (161) gives the form above with `A3 = 0`. This is
  the one hand step; it is named `channel_existence_by_the_implicit_function_theorem`.

## 3. The scattering map, read from GMPS (161)

GMPS (161) reads, at the two channel phases,

    S^j(eta0, xi0) = ( eta0 - i d_xi0 L(j pi, eta0, xi0) ,  xi0 + i d_eta0 L(j pi, eta0, xi0) )
                     + O(Theta^-6).

The remainder is a **power-law** `O(Theta^-6)`. This is the strongest printed control on the map.
Expanding `L = L^[0] + L^[1] e^(i sigma) + L^[-1] e^(-i sigma) + L^>=` at `sigma = j pi`:

* the `L^[0]` part gives `d_xi0 L^[0] = eta0 g(|eta0|^2)` (a function of `|eta0|` alone times
  `eta0`), so `-i d_xi0 L^[0] = -i kappa A1 eta0 + ...`: the **rotation** `z -> z (1 - i kappa A1)`
  about the origin, which preserves `I` exactly;
* the `L^[1] + L^[-1]` part gives the **shift** `i (-1)^(j-1) b` (constant at the printed phase
  `sigma = j pi`, tangential at the true phase `sigma_j`, section 2), of size
  `b ~ Theta^(3/2) e^(-a)`.

At `N3 = 0`, by J-C2 the explicit bracket of `L^[1]` is `-(3 N2/sqrt L0) eta0 + error`; it carries
**no printed `xi0`-linear term**. The `xi0`-linear part (the "ring breaker") is the term
`(xi0/eta0)^(1/2) C_1^(2,0) N(1,1,1)` of eq (283) — the `m = 0` Hansen coefficient `C_1^(2,0)`,
which is `O(e_c)` and nonzero, crossed with the `eta0` slope. Its **coefficient ratio** to the `eta0`
slope is `Theta^-3`, which lies **inside** Lemma C.2's stated relative error `O(G0^(-3/2)) =
O(Theta^(-3/2))`. (With the `|z|` in `(xi0/eta0)^(1/2)`, the *on-`D0` relative size* is
`Theta^-3/|z| = Theta^(-3/2)` to `Theta^-1`, i.e. **at** that error floor, not inside it; see
`b4-m1-margin-b7` sections 4-4.1.) So even with Appendix C read, GMPS do not print the ring breaker.

## 4. The two exact obstructions to T3

**The no-go (proved relative to (45)/(161)).** To the order GMPS print, both `S^j` are `O(Theta^-6)`-close to rotations
about 0 (section 3). A finite composition of rotations is a rotation, which preserves `I = |eta0|^2`
exactly; so `S~ = (S^1)^M o S^2` preserves `I` to `O(Theta^-6)`. Then `grad I` is a left
eigenvector of `D S~` with eigenvalue `1 + O(Theta^-6)`, so `D S~` is **not hyperbolic** and the
block condition `lambda >~ kappa~^-1 > 1` of GMPS Lemma 9.7 fails. A `psi`-dependent term is
**necessary**. (Program: `the_leading_map_at_n3_zero_is_a_rotation_about_the_origin`,
`an_i_preserving_map_has_eigenvalue_one_and_is_not_hyperbolic`.)

**(A) The ring is below GMPS's domain `D0`.** The ring of zero rotation of channel 1 is
`|eta0| = r* = b/(kappa A1)`. From the printed constants (Prop 4.2's `b` and (46)'s `A1, kappa`),
`r* = (2/sqrt pi) L0^(1/2) Theta^(9/2) e^(-a)`. This is exactly GMPS's (48) halved: (48) prints
`2 r* = (4/sqrt pi) L0^(1/2) Theta^(9/2) e^(-a)`. But `D0`'s inner rim is `rho Theta^-2`, and

    r* / (rho Theta^-2) = (2/(rho sqrt pi)) L0^(1/2) Theta^(13/2) e^(-a).

The exponent gap is `9/2 - (-2) = 13/2 > 0`, and `e^(-a)` with `a = nu~ Theta~^3/(3 L0^3) > 0`
beats every power of `Theta`, so the ratio tends to `0`: **the ring is strictly below the inner
rim of `D0` for large `Theta`.** GMPS's Theorems 4.5/4.7 are stated on `D~`, which does not reach
the ring. (Program: `the_ring_radius_...`, `the_ring_lies_below_the_inner_rim_of_the_gmps_domain`.)

**(B) The shift is below (161)'s remainder.** The channel shift is the constant `i(-1)^(j-1) b`,
of size `Theta^(3/2) e^(-a)`, while (161)'s remainder is `Theta^-6`. The ratio is

    b / Theta^-6 = (nu~ (3 N2/4) sqrt(pi) L0^(7/2)) Theta^(15/2) e^(-a),

with exponent gap `3/2 - (-6) = 15/2 > 0` and the same `e^(-a)`: the shift tends to `0` relative
to the remainder. So (161) cannot see the shift, hence cannot certify the ring breaker. This is
exactly why GMPS prove the exponentially small separation (48) from the exact equations (153)-(154)
and not from (161). (Program: `the_scattering_map_is_printed_only_to_theta_minus_six`,
`the_channel_shift_lies_below_the_printed_remainder_of_161`.)

**T3' (conditional).** Given a `psi`-dependent ring modulation `RB` of relative size `Theta^-3`
(section 5), `Delta_J` has a simple zero and the GMPS 9.2 chain transposes to `N3 = 0` at that zero:
Birkhoff normal form about the elliptic island (9.1), KAM torus (9.3), normal form about the torus
(9.4), transversality (9.5), and the isolating block (9.7). Note that GMPS Lemma 9.1 needs an
**elliptic fixed point** of `S^1`; at `N3 = 0` the fixed points (47) are `O(N3)` and vanish, so the
chain has no input without `RB`. (Program:
`t3_prime_isolating_block_at_a_zero_of_delta_j`; the zero of `Delta_J`:
`a_nonzero_zero_mean_pi_periodic_function_has_a_zero`.)

## 5. T4: the uniform gaps from `U`

**The triangle inequality (proved).** If `|Q| >= 2|q| > 0` then the two far distances `|Q +- q/2|`
are each at least `|Q| - |q|/2 >= (3/2)|q| > |q|`. In general, for `0 < s < 1`,
`|Q| - s|q| >= (2-s)|q| > |q|`. So `{0, 1}` is the closest pair at every turn. (Program:
`t4_the_two_far_gaps_exceed_the_pair_distance`; `t4_covers_both_halves_of_the_pair` checks
`s0 + s1 = 1` and `0 < s0, s1 < 1`.)

**The hypothesis `U`.** The uniform control `|Q| >= 2|q|` and `|q| >= c1 L0^2` for all time on the
invariant set is `U` (= J-G), read in GMPS by `b4-m1-margin-local-08`, not by me. It is named
`t4_uniform_three_gap_control_U`. Given `U`, T4 holds.

## 6. Assembly, and the single open input

Given T1', `RB`, T3' and T4: the horseshoe of `S~ = (S^1)^M o S^2` has a shift on `N^Z`. A symbol
sequence unbounded forward gives `limsup R_n = infinity`; the orbit keeps visiting a fixed
neighbourhood of the homoclinic channel, so `liminf R_n < infinity`. The inner pair stays `{0, 1}`
at every turn by T4. This is a **real** planar start with `E < 0`, `NOHIT(d)`, the same pair at
every turn, and `limsup R_n = infinity`, `liminf R_n < infinity`: an equal-inner-mass fixed-pair
OS+ orbit. It is **not** unconditional, and it is **not** a rational start.

**`RB`** is a `psi`-dependent ring modulation of relative size `Theta^-3`, not supplied by GMPS's
printed estimates (sections 3-4). It is the bottleneck of `c2-m1-b4` (H6b, H6c) and `c2-m1-b5`
(T2), and it is named `rb_ring_breaker_second_order_splitting`.

**Alternatives ruled out.** *Continuity in `N3`:* the excluded ball radius `rho` of Thm 4.5
depends on `N3/N2` and is not uniform as `m0 -> m1`; the block degenerates to a ring. *Shadowing
without the block:* if `Delta_J` vanished to all orders, the `eta` dynamics would sit on
near-invariant circles; an oscillatory orbit would need a shadowing lemma controlling the drift of
`|eta|` over infinitely many returns, which `m1o-no-summable-shortcut` shows cannot be closed by
absolute bounds alone.

## 7. Joins, sorries and assumptions

Sorries named by the program (5):

```
gmps_prop_4_2_and_theorem_4_3_as_published
channel_existence_by_the_implicit_function_theorem
rb_ring_breaker_second_order_splitting
t3_prime_isolating_block_at_a_zero_of_delta_j
t4_uniform_three_gap_control_U
```

The 2 "assumptions" are the `given` blocks of the two `given` proofs (the T4 triangle inequality
and the ring-below-rim exponent model). The textbook intermediate value theorem used in section 4
is stated in the `a_nonzero_zero_mean_pi_periodic_function_has_a_zero` docstring and is not a
separate `sorry`. Joins by reading: J-C2, J-161, J-45, J-par, J-Kep (section 0). Nothing here rests
on a source only quoted.

## 8. Program run

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py
uv run ruff check three_bodies/leaves/b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b8-equal-mass-t1-t3-t4.chem.py
```

Results: `not finished (17 theorems; resting 6 on sorry, 2 on assumptions)`; `--sorries` lists the
5 named steps above, each waiting for `b8_equal_mass_t1_t3_t4_assembly` (the count of 6 includes
that assembly theorem, which rests on all five); ruff check and format pass. No float is used.
`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **not** run; this leaf edits
no shared file and does not touch `what_is_left_is_open`.

## 9. What this does and does not do

* It does **not** close M1 for equal masses, in either direction, and produces **no** start.
* It reads GMPS Appendix C and Sections 9.1-9.2 first-hand and locates the two exact reasons T3 is
  not reachable from GMPS as published: the ring is below `D0`'s inner rim, and the shift is below
  (161)'s `O(Theta^-6)` remainder. This replaces the first pass's "second-order splitting, relative
  `Theta^-3`" framing by the precise gaps `Theta^(13/2) e^(-a)` and `Theta^(15/2) e^(-a)`.
* It proves the no-go for T3 relative to GMPS's printed (45)/(161) at `N3 = 0` (unconditional only
  in that relative sense; the argument lies outside Thm 4.5's `m0 != m1` and rests on the
  channel-existence step), so the task's "prove H7 rather than assuming a ring-breaking term" is
  discharged in the honest direction: no block exists without one.
* It proves T4 from `U`, and T1' conditional on GMPS as published.
* The inner pair stays the equal pair `{0, 1}`. No relabelling to an unequal pair is used.
