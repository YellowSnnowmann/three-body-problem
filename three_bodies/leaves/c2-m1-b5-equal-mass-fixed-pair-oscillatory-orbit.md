# c2-m1-b5: equal inner masses, same pair at every turn, oscillatory orbit

Core problem c2-m1, strategy B (a counterexample to M1 for `m_i = m_j`). Kind: reduction.
Program: `c2-m1-b5-equal-mass-fixed-pair-oscillatory-orbit.chem.py`. It checks 21 theorems.
`--sorries` lists 4 (T1 to T4, section 7). This is the second attempt, and it replaces the first.

**Status: reduced, more sharply than before.** I do not prove the lemma and I do not refute it.
New in this attempt:

1. I read the GMPS paper up to its Theorem 4.7. The hypothesis `m0 != m1` is **not** in their
   splitting results (Proposition 4.2, Theorem 4.3). It enters only in the scattering maps and the
   isolating block (Theorem 4.5, Proposition 4.6, Theorem 4.7).
2. The equal-mass channel already lives **inside GMPS's own chart**. It is the term
   `-(3 N2/4) sqrt(pi) L0^(7/2) Theta^(3/2) eta0` of their Proposition 4.2. No new chart at O(1)
   eccentricity is needed, and neither is the second-harmonic channel. This corrects the first attempt.
3. An exact symmetry (the swap `q -> -q`) makes the first harmonic nonzero on the whole punctured
   disc, and puts the GMPS "bad point" and both GMPS elliptic points at the origin.
4. **The real gap is precise now.** At leading order, both equal-mass scattering maps commute with
   every rotation `eta0 -> e^(i th) eta0`. So they share their invariant circles, and the GMPS block
   argument has nothing to work with at that order. The first attempt's hypothesis H-twist ("the
   bracket of h1 and h2 is nondegenerate") is false at leading order. What is needed is a
   rotation-breaking part of the channel difference. I name two sources and compute their size. Both
   are below the error terms that GMPS state.

## 0. Joins by reading, and sources

| Source | Status |
| --- | --- |
| GMPS, arXiv:2207.14351 v1 (Guardia, Martin, Paradela, Seara). Fetched text, characters 14000 to 94000: sections 1.2 to 4.3 and the start of 5.1 | **read**: coordinates (5)-(19), Lemma 4.1 with its proof, and the **statements** of Proposition 4.2, Theorem 4.3, Theorem 4.5, Proposition 4.6, Theorem 4.7, and equation (54). **Not read**: Appendix C and sections 7 to 10, which hold the proofs. |
| GMS16, arXiv:1207.6531, restricted circular problem | **quoted only** (from the first attempt's search excerpts). Nothing here rests on it now. |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md` | read (the join J-G, its line 33). |
| `m1o-no-summable-shortcut.md` | read (head, section 0). |
| `c2-m1-a3-fixed-pair-oscillatory-orbit-exists.md` | read (head, sections 1 and 2). |
| `LEAF_B.md`, `ROUND2.md` (hard core list) | read. |
| Lemmas c2-m1-b1 to b4 | not read. Nothing rests on them. |

Joins that no program checks:

1. **J-sym** (hand, section 2). The swap acts in GMPS variables as
   `(lambda, eta, xi) -> (lambda + pi, -eta, -xi)`. It fixes the unperturbed homoclinic family of
   their Lemma 4.1, so the Melnikov potential (32) satisfies `L(sigma + pi, -z) = L(sigma, z)`.
2. **J-4.2** (read). Proposition 4.2 of GMPS as stated, with its derivative bounds, for `N3 = 0`. Its
   statement has no mass hypothesis.
3. **J-heur** (heuristic, section 6). The saddle-at-a-pole count of powers of `Theta`. It is used
   only to check my reading (it reproduces two GMPS exponents) and to size T2. Nothing proved rests on it.
4. **J-Kep** (textbook, recalled). `x = cos E - e`, `y^2 = (1 - e^2) sin^2 E`, `dM = (1 - e cos E) dE`.
5. T1 to T4 (section 7) are open, not joins.

Float runs: none in this attempt.

## 1. The statement, read carefully

> **Lemma b5.** For `m_i = m_j` and every `m_k > 0`, planar: there is a start with `E < 0`,
> NOHIT(d), the same pair at every turn, `limsup R_n = infinity`, `liminf R_n < infinity`.

This part is unchanged from the first attempt. "The same pair" has to mean the equal pair
`{i, j}`, because when `m_i = m_j != m_k` the unequal pair `{i, k}` is already covered by GMPS
(c2-m1-a3). "A start" means a real start: the orbits lie in a Cantor-type set, and a rational start
is a separate question. NOHIT(d) means "for some `d > 0`". The lemma covers all three masses equal,
which GMPS exclude. Below, GMPS's labels are used: bodies 0 and 1 form the inner pair (`m0 = m1`), and
body 2 is the far body.

## 2. The swap symmetry and what it forces (proved, plus one hand step)

With `s0 = m1/(m0+m1)` and `s1 = m0/(m0+m1)`, the far potential is
`m0 m2/|Q + s0 q| + m1 m2/|Q - s1 q|`. For `m0 = m1` we get `s0 = s1 = 1/2`. Then `q -> -q`
exchanges the two distances (program, section A), so the full Hamiltonian is invariant under
`(q, p) -> (-q, -p)`. In GMPS's Poincare variables (their (15) and (19)), `q -> -q` adds `pi` to
the argument `theta = v + g` of `q`. This means `g -> g + pi` with `l` fixed. Then `phi = g - alpha`
gains `pi`, `lambda` gains `pi`, and `eta = sqrt(L - Gamma) e^(i phi)` changes sign. That is J-sym.

**Parity (hand).** Write `L(sigma, z) = sum_q L^[q](z) e^(i q sigma)`. Then J-sym gives
`L^[q](-z) = (-1)^q L^[q](z)`. So every odd Fourier coefficient is odd in `z = (eta0, xi0)`, and
`L^[1](0) = 0` exactly, at every multipole order. The same argument applies to the true splitting,
because the swap is a symmetry of the full flow.

Consequences for the GMPS formulas, all checked as exact rationals in section B of the program:

- The GMPS "bad point", where the first harmonic vanishes, is
  `eta_bad = N3/(24 sqrt2 N2) L0^(5/2) Theta~^-2`. It is the zero of their two-term `L^[1]`
  (`1/32 * 4/3 = 1/24`).
- The fixed points of their scattering maps, (47), are `-A3 Theta~^-2/A1`, which equals
  `(5/8) N3/(N2 sqrt2) L0^(5/2) Theta~^-2`. That is 15 times `eta_bad`.
- `A1` and `A2` of their (46) are the `xi0`-derivative of the bracket of `L^[0]`. (This was checked
  with unknowns. It confirms that I read (45) correctly.)
- `N3 = 0` if and only if `m0 = m1` (sampled). Then `eta_bad = 0` and `A3 = 0`, and the two elliptic
  points move to `O(Theta^-3 log^2 Theta)`. That is inside the ball of radius `rho Theta^-2` that
  GMPS cut out around `eta_bad`. **For equal masses, GMPS's elliptic points fall into their own
  excluded ball.** This is exactly why their Theorem 4.5 needs `m0 != m1`.

## 3. The equal-mass channel is inside the GMPS chart (proved from J-4.2)

Proposition 4.2 of GMPS (read) gives, for `|eta0| Theta^(3/2) <= rho*` and `xi0 = conj(eta0)`:

    L^[1] = nu~ exp(-nu~ (Theta~ + eta0 xi0)^3 / (3 L0^3)) [ (N3/32) sqrt(pi/2) L0^6 Theta~^(-1/2)
            - (3 N2/4) sqrt(pi) L0^(7/2) Theta~^(3/2) eta0 + R1 ],
    R1 = O(Theta^-1, |eta0|, |eta0|^2 Theta^(5/2)),   |D R1| <= C Theta.

Set `N3 = 0`. By the parity, `R1` is odd, so `R1(0) = 0`. The mean value theorem along the segment
from 0 to `z` gives `|R1(z)| <= 2 C Theta |z|`. Put `a = (3 N2/4) sqrt(pi) L0^(7/2) (Theta~/Theta)^(3/2)`.
Once `a sqrt(Theta) >= 4C` (program, section C, proved for every case):

    |L^[1](z)| >= nu~ e^(...) (a/2) Theta^(3/2) |z| > 0   for every z != 0 in the GMPS disc.

So **the first harmonic vanishes only at the origin**. On the annulus

    D0 = { rho Theta^-2 <= |eta0| <= rho Theta^(-3/2) }

it is at least of order `rho Theta^(-1/2) e^(...)`. That is the size of GMPS's octupole term, and it
has the same margin over their stated error in `M_Lambda` (`Theta^(-5/2) log^2 Theta e^(...)`).
The higher harmonics are bounded by `Theta^(7/2) e^(-2 nu~ Theta^3/(3 L0^3))`. That bound is beaten
as soon as `|eta0| >> Theta^2 e^(-nu~ Theta^3/(3 L0^3))`, which holds throughout `D0`.

The physical term is the binary's eccentricity coupled to the quadrupole. In Delaunay variables
it is `e exp(i(l + 2 phi))`, the Hansen coefficient `-3e` of `(x + iy)^2` at the first harmonic of
the mean anomaly (first attempt, kept in the reasoning). It is `O(e)`, at the **same exponential
order** as GMPS's octupole, and it never needs `e` of order one.

**Corrections to the first attempt.**

- S-A' asked for a new chart at fixed eccentricity `e0`. That is not needed. `D0` is inside the
  GMPS chart.
- The second-harmonic channel S-A is not needed for the lemma. It would only matter for exactly
  circular binaries, and the lemma asks for one start.
- The bound `|c_1| >= 7e/8` "for every psi" adds two terms that have **different powers of Theta**
  once they are integrated along the parabola. The `l = 2, m = 2` piece (the `eta0` term, `Theta^(3/2)`)
  dominates the `m = 0` piece (`r^2/4`, the `xi0` term, `Theta^(-3/2)`) by `Theta^3` (section 6). The
  correct leading coefficient is the `eta0` term alone. Its nonvanishing is what is proved above.

## 4. Where `m0 != m1` is used in GMPS (read)

- Proposition 4.2 and Theorem 4.3: no mass hypothesis in the statement.
- Section 4.3, Theorem 4.5: "Assume that `m0 != m1`". The domain is the GMPS disc minus a ball
  of radius `rho Theta^-2` about `eta_bad`. The theorem gives the scattering maps (45) and two fixed
  points `z0^1`, `z0^2`. Their distance (48) is exponentially small, `-(4/sqrt pi) L0^(1/2) Theta~^(9/2) e^(...)`,
  with relative error `O(Theta^-1 log^2 Theta)`.
- Proposition 4.6: the expansions about `z0^j`, a twist `T != 0` (from `A2`, so from `N2`, which is
  nonzero for every mass).
- Theorem 4.7: coordinates `(phi, J)` about the fixed point of `S^1`, the condition
  `nu = d_phi S^2_J(0, 0) != 0`, and the isolating block of `(S^1)^M o S^2`.
- Equation (54) (local map near infinity): no mass hypothesis.

So for `m0 = m1`, everything before Theorem 4.5 is available as stated. Theorem 4.5 has to be
redone on `D0` (T1). Theorem 4.7 fails as stated, because there is no fixed point in the domain
(section 5) and the leading `nu` is zero.

## 5. The leading scattering maps commute (hand, from (45) and section D of the program)

On `D0`, with `A3 = 0`, the leading part of (45) is

    S^j(eta0) = eta0 - i nu~ pi L0^4 (Theta~ + |eta0|^2)^-3 (A1 + 2 A2 |eta0|^2) eta0 + R^j.

This is a rotation of `eta0` about 0 by an angle `omega(|eta0|)` of order `Theta^-3`, with twist from
`A2 != 0`. The polynomial part of `R^j` is the same for both channels. It comes from `L^[0]`, which is
even in `z`, so `-i d_xi0 L^[0]` is odd and has no constant term. That gives `R^j(0) = 0` at polynomial
order, and with `|R^j| = O(Theta^-4 |z|)` against `omega |z| ~ Theta^-3 |z|`, **`S^j` has no fixed
point in `D0`**.

The channels themselves. Write `L^[1] ~ a' eta0` and `L^[-1] ~ conj(a') xi0`. The two channels sit at the two
critical points `sigma_j` of `sigma -> 2 Re(a' eta0 e^(i sigma))`, that is `e^(i sigma) = +- |a' eta0|/(a' eta0)`.
The exponentially small shift of channel `j` is `-i d_xi0 L = -+ i |a'| eta0/|eta0|`. This is **tangential**:
it moves `eta0` along its circle. (For `N3 != 0` the same computation, taken relative to `eta_bad`,
makes the two fixed points differ in the radial direction. That is GMPS's (48), and it agrees with it.)
Each channel is mapped to itself by the swap, because `sigma_j(-z) = sigma_j(z) + pi` and `D0` is
connected. So each `S^j` is odd: `S^j(-z) = -S^j(z)`.

**Result.** Up to terms that break the rotation symmetry, `S^1` and `S^2` are both rotations about
0, by `omega(rho) + |a'|/rho` and `omega(rho) - |a'|/rho` (in suitable units). They commute, and they
share every circle `|eta0| = const`. The reduced Poincare functions `L*_+- = L^[0](|z|^2) +- 2|L^[1](z)|`
both depend on `|z|` alone at this order, so their bracket `{L*_+, L*_-}` is zero. **Any block
built from `(S^1)^M o S^2` needs a part of the channel difference that breaks the rotation
symmetry.** The first attempt missed this.

Where could that part come from? There are two sources, each computed in sections D to F of the program:

- **Channel-specific: the `xi0` term `b xi0` inside `R1`.** Physically it is the `r^2/4` part of the
  quadrupole, `e exp(i l)`, which does not depend on the far-body angle. Then
  `|L^[1]| = |z| |a' + b e^(-2 i th)|`, and its angular part is of relative size `|b/a'|`. The
  saddle-at-a-pole count (section 6) gives `|b/a'| ~ Theta^-3`. The constant is nonzero:
  `C_2 = -2 sqrt(pi)`, checked.
- **Common to both channels: the secular hexadecapole.** Along the parabola, a secular term
  `eta0^2` of the `2^l`-pole gives `int (tau + i)^(2-l) (tau - i)^(-l-2) d tau`. For `l = 2` this
  is **exactly 0**. Together with `<r^2 e^(2if)> = (5/2) e^2` (exact), this means the first-order
  quadrupole secular potential depends on `|eta0|` alone, at every power of `e`. For `l = 4` it is
  `3 pi/32 != 0`, with `<r^4 e^(2if)> = (21/8) e^2 (2 + e^2)` (exact), `W_4 = m/8` and
  `h_2(P_4) = 5/16`. This makes the invariant curves of `S^1` slightly non-round, by a relative
  `Theta^-4`. The tangential shift then has a component across them of that relative size.

GMPS state their channel-specific errors at relative size `Theta^-1` (for example (48), and the
gamma-derivative bounds (41)). **Neither source is resolved by the precision GMPS state.** This is
the content of T2, and it is the one point where the equal-mass case is truly harder than GMPS.

## 6. The exponent count (heuristic J-heur, used as a check)

A Melnikov term from the `2^l`-pole carrying `e^(i lambda) e^(i(m-1) phi_h)` has a pole of order `l + m`
at `tau = i`. The phase `u = (tau^3/3 + tau)/2` has its saddle at the same point. Scaling
`tau - i ~ omega^(-1/2)`, with `omega ~ Theta^3`, gives the power `Theta^((3m - l - 1)/2)` times
`exp(-nu~ Theta^3/(3 L0^3))`. Checks against GMPS Proposition 4.2 (read):

| term | `(l, m)` | count | GMPS |
| --- | --- | --- | --- |
| octupole, circular | (3, 1) | `Theta^(-1/2)` | `N3 Theta~^(-1/2)`: agrees |
| quadrupole, `eta0` | (2, 2) | `Theta^(3/2)` | `N2 Theta~^(3/2) eta0`: agrees |
| quadrupole, `xi0` | (2, 0) | `Theta^(-3/2)` | inside `R1 = O(|eta0|)`: consistent |

The integration-by-parts constants `C_2 = -2 sqrt(pi)` and `C_4 = (4/3) sqrt(pi)` are nonzero, and
GMPS's coefficients carry `sqrt(pi)` too. This is a check that I read GMPS correctly, and a size estimate
for T2. It is not a proof of either.

## 7. The reduction: what remains (the four sorries)

Lemma b5 follows from T1 to T4. The program's last theorem rests on exactly these four.

* **T1 (channels on `D0`).** For `m0 = m1`, every `m2 > 0` and `Theta` large, GMPS Theorem 4.5 holds on
  `D0`, without its fixed-point clause. That is: two homoclinic channels, and symplectic scattering
  maps of the form (45) with `A3 = 0`, each odd. The inputs it uses from Proposition 4.2 and Theorem 4.3
  hold with GMPS's margins (section 3). Its proof (GMPS section 9.1) was not read. I expect it to go
  through unchanged, because `D0` is the GMPS domain with `eta_bad = 0`.
* **T2 (the rotation-breaking gap). This is the weakest open hypothesis, and the new mathematics.**
  In action-angle coordinates `(phi, J)` of `S^1` on `D0`, let
  `Delta_J(phi, J) = J(S^2 o (S^1)^-1) - J`. Then `Delta_J` has a simple zero in `phi` at some `J`, with
  `|d_phi Delta_J|` larger than the error in `d_phi Delta_J`. By the swap, `Delta_J` has period `pi`
  in `phi`. It averages to about zero, because both maps preserve area. So zeros exist once
  `Delta_J` is not identically zero. **What has to be proved** is the splitting to relative accuracy
  `o(Theta^-3)` in its rotation-breaking part. (Alternatively, prove that the GMPS errors respect the
  rotation symmetry up to that order.) Then show that the `b xi0` term, or the hexadecapole, survives.
  Both survive at first order (section 5), so T2 is expected. It is not shown.
* **T3 (block and return map).** GMPS Theorem 4.7 (2)-(3) and their sections 5 to 10. The block
  is placed at a zero of `Delta_J` from T2, instead of at an elliptic fixed point of `S^1`. Not read.
  The local map (54) has no mass hypothesis.
* **T4 (gaps).** On the invariant set: `|Q| >= 2|q|` and `|q| >= d > 0` at all times. This is
  J-G of c5-s2tail-A1. Given it, the program proves (section G, for every case) that both far gaps
  exceed `|q|`, so `{0, 1}` is the closest pair at every turn. On the unperturbed homoclinic,
  `r~ >= G0^2/2`, which is far larger than the binary. The open part is the uniform control for
  all time.

Given T1 to T4, the shift on `N^Z` gives orbits with unbounded excursions that return infinitely
often (as in c2-m1-a3): `limsup R_n = infinity`, `liminf R_n < infinity`, `E < 0`, at a real start.

## 8. If T2 failed

Suppose `Delta_J` vanished to all orders, so that `S^1` and `S^2` shared their invariant curves.
That **would not refute lemma b5**. It would remove the hyperbolicity in the `eta` directions, not
the excursions to infinity. The `eta` dynamics would then sit on near-invariant circles. An
oscillatory orbit could still exist, but proving it would need a shadowing lemma for one channel
with elliptic centre directions (call it T2'). Such a lemma has to control the drift of
`|eta|` over infinitely many returns. That is the kind of error sum that m1o-no-summable-shortcut
shows cannot be closed by absolute bounds alone. So T2' is not a cheap way around T2, and I do not
propose it as the route.

Nothing I found points to the lemma being false. The swap symmetry is the only exact symmetry I
know of in the equal-mass problem beyond the classical ones. It forces parity, not rotation
invariance. The rotation symmetry of section 5 holds only at leading order, and the exact residue
`3 pi/32` breaks it at first order (the hexadecapole).

## 9. The program

Checked exactly, with no floats:

| Section | What |
| --- | --- |
| A | `s0 = s1 = 1/2` for `m0 = m1`. The swap exchanges the far distances (every case). Odd multipoles vanish (`3 <= l <= 15`, sampled). |
| B | GMPS consistency: `eta_bad` (1/24), `A1, A2` as `d_xi0` of `L^[0]` (every case), fixed point (5/8), ratio 15. `N3 = 0` iff `m0 = m1` (sampled). |
| C | `a Theta^(3/2) - 2 C Theta >= (a/2) Theta^(3/2)` once `a sqrt(Theta) >= 4C` (every case). The annulus margin: exponents `-1/2 > -5/2`. |
| D | Residues: `l = 2`: `eta0 xi0` term `pi/2`, `eta0^2` and `xi0^2` terms 0. `l = 4`: `3 pi/32` for both. |
| E | Exponent count `(3m - l - 1)/2` against GMPS. Constants `C_2`, `C_4` (rational parts). |
| F | `r^2 = (1 - e cos E)^2`. `<r^2 e^(2if)> = (5/2) e^2` and `<r^4 e^(2if)> = (21/4) e^2 + (21/8) e^4`, exact. |
| G | If `|Q|^2 >= 4|q|^2 > 0`, both `|Q +- q/2|^2 > |q|^2` (every case). |
| H | Sorries T1 to T4, and the lemma resting on them. |

The run gives "not finished (21 theorems; resting 5 on sorry, 4 on assumptions)". The 5 are T1 to T4
and the final theorem. The "assumptions" are the `given` blocks of the every-case proofs.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` lists one sorry, as before:
`what_is_left_is_open`. This leaf does not touch it, and no other file was edited.

## 10. What this does and does not do for the core

- It does not close M1 for equal masses, in either direction.
- It moves the whole equal-mass question onto one precise statement, T2: the rotation-breaking part
  of the difference between the two scattering maps. The other steps are GMPS's own steps, on a
  domain that their estimates already cover (T1, T3), plus the gap join that the unequal case also
  needs (T4).
- It removes S-A, S-A' and the elementary sorry of the first attempt. It replaces H-twist with T2,
  because H-twist is false at leading order.
