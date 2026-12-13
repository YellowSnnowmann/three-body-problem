# b4-m1-margin-a10-isosceles-threshold-and-circle

Group `m1-margin`. Covers inventory residuals **m1-margin-r4** (invariant circle) and
**m1-margin-r5** (`kappa <= 1/4`). Serves node M1 of [LEAF_B.md](../../LEAF_B.md) outside subtree H,
and the parent `what_is_left_is_open` through node D. Program:
[b4-m1-margin-a10-isosceles-threshold-and-circle.chem.py](b4-m1-margin-a10-isosceles-threshold-and-circle.chem.py).

**Status: reduced, but the reduction is new and strictly sharper than the first pass.** The lemma as
worded is ill-posed in two places. The FHL circle route is excluded on the escape/parabolic set, but
**not** in the M1-relevant region: the earlier headline overstated this and is corrected here (section
4, item 5 of section 0, item 3 of section 8); the general region is open and reduces to the S5
decision. What is **new** in this pass:

1. **A structural dichotomy for unbounded orbits.** Off the plane `zeta zeta'' < 0`, so `|zeta|` is
   strictly concave and **every** excursion is a single arch with one top turn (there is no bottom
   turn). Hence, with c1-b3's Lemma T (S6), an unbounded orbit is exactly one of: **(P)** a
   *monotone plume* (`zeta' > 0` for all `t`, no turn, `zeta -> infinity`), or **(O)** a sequence of
   returning excursions of unbounded
   height. The first pass left S5 as a bare "does an unbounded orbit exist"; it did not separate these
   two, so it could not say what an unbounded orbit looks like. Note that "escape through a turn" is
   not a mechanism: a top turn is a strict local maximum, so the orbit descends after it.
2. **The escape integral is exact** (new): `int_{zeta0}^{inf} (1/zeta^2 - zeta/rho^3) dzeta =
   1/zeta0 - 1/rho0`, so the total rise of the escape energy on any leg is `2 alpha (1/zeta0 - 1/rho0)`
   with `rho0 = sqrt(r^2 + zeta0^2)`, not the first pass's loose `(5/3) alpha r+^2/Z_0^3`. With
   `r <= r+` this gives the sharp plume certificate `u <= 2 alpha (1/rho - 1/rhop)`,
   `rhop = sqrt(r+^2 + zeta^2)`: **the pair excitation is `O(1/zeta^3)` on every escaping leg**, so
   the pair is pinned to the circular state.
3. **A precise obstruction** (new, named `sorry` S7): linearised at the circular state the pair is a
   forced harmonic oscillator `x'' + omega^2 x = -alpha varpi^2/rho^3`, `omega = 1/(2 varpi^3)`, with
   forcing `O(t^{-2})` along a plume. The forcing is integrable and the homogeneous amplitude is an
   adiabatic invariant, so a plume needs the pair action to vanish: a codimension-one exact-tuning
   condition. No elementary estimate (energy, concavity, or the C11 bound) excludes it; it needs the
   adiabatic control or the McGehee blow-up. This is the honest core, and it is the **same** question
   as the repo's node O / `p2-equality-is-stable-manifold` (the stable manifold of infinity at the
   critical level), not a new standalone one.
4. **Jordan-Brouwer corrected to Alexander duality** (new hand proof): c1-b5 named the wrong theorem
   (Jordan-Brouwer is for a sphere). The torus separation follows from Alexander duality, modulo that
   one textbook fact (`sorry` S3).

`strict_closed = false`. No rational start is decided; no circle is certified.

## Joins made by reading, and sources

Joins that no program checks:

- **J-dict.** [c1-b4](c1-b4-isosceles-section-map-and-twist-near-escape.md)'s units
  (`m_1 = m_2 = 1`, `m_3 = alpha`, `varpi = Lz`, `mu = 2 alpha/(2+alpha)`, `c = 1 + 4 alpha`), with
  `kappa = varpi^2 |E|` and the threshold `kappa = 1/4` at `E = E* = -1/(4 varpi^2) = min H_b`. The
  first pass's dictionary (`m = 1`, `c = varpi`, `E >= -m^5/(4c^2)`) is the same reading.
- **J-sym.** Invariance under `(zeta, p_z) -> (-zeta, -p_z)`; used to write `|zeta|`.
- **J-energy.** `K = -u + 2 alpha/rho` from `H = E`, `u = H_b - E` (algebra checked, C3, C7).
- **J-r.** On every orbit of the level `r- <= r <= r+` (c1-b4 Theorem A (ii)); the proof uses only `E`
  and `varpi`. Imported.
- **J-turn.** At a turn `p_z = 0`, so `u = 2 alpha/rho` (C7).
- **J-c1b3.** c1-b3's Lemma T (unbounded `|zeta|` is unbounded turns (O) or one last outward leg (P))
  and its Theorem (boundedness iff RETURN plus a positive turn margin). Imported hand proof; needed to
  read the equivalence.
- **J-calculus (new).** `int_{zeta0}^{inf} (1/zeta^2 - zeta/rho^3) dzeta = 1/zeta0 - 1/rho0` for fixed
  `r`, with primitive `1/rho - 1/zeta`; and `1/zeta^2 - zeta/rho^3` rises with `r`, so `r -> r+`
  upper bounds it. Hand calculus; the algebraic identities are checked (C12, C13).
- **J-osc (new).** The pair linearisation (C14) and the adiabatic reading of the forced oscillator
  (`omega` constant, forcing `O(t^{-2})`). Hand; the frequency is checked (C14), the adiabatic control
  is the named `sorry` S7.
- **J-polar.** Every isosceles state is polar (`Theta = 0`), so this whole leaf lies in the polar band
  `Z_delta` of subtree H.
- **J-import.** c1-b4 Theorems A and B, c1-b5 Theorem V, c1-b6's sets `H, A, X, U`. Imported.
- **J-FHL.** The reading of the FHL hypotheses as reported by c1-b5. FHL was not read here.

Sources.

| Source | Status |
| --- | --- |
| [c1-b3](c1-b3-isosceles-u-margin-iff-z-bounded.md) | **read in full.** Turn dichotomy, exact escaping start, RETURN correction. |
| [c1-b4](c1-b4-isosceles-section-map-and-twist-near-escape.md) | **read in full.** Setting, Theorem A, Theorem B, J-r, the return/escape barriers, the float collar. |
| [c1-b5](c1-b5-certified-invariant-circle-encloses-start.md) | **read in full.** Theorem V, the KAM step, the Jordan-Brouwer wording, the float collar. |
| [c1-b6](c1-b6-isosceles-coverage-limits.md) | **read in full.** The escape test, the sets H/A/X/U, the measure-zero scope, the zero-speed type P. |
| [CORE-c1-drift](CORE-c1-drift.md), [CORE-c2-m1](CORE-c2-m1.md) | **read in full.** The judge's synthesis, the polarity observation (4.3), the non-M1 collar (4.4), the c1-b7 proposal. |
| [b4-m1-margin-positive-10](b4-m1-margin-positive-10-polar-interface.md) | **read in full.** Superseded for r4/r5. |
| the earlier draft of this leaf (`.md`, `.chem.py`) | **read in full.** Its C1-C11 and the seven `sorry`s S1-S7 are the base of this pass. |
| `LEAF_B.md`, `CONTINUE.md`, `README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (section 6) | **read.** Node M1, the m1-margin residuals, "no node closed". |
| Figueras-Haro-Luque, arXiv:1601.00084, Theorem 2.5 | **quoted, not read.** Enters only as the named `sorry` S1. |
| Alexander duality / Spanier-Hatcher | textbook, **not read from a text.** Named `sorry` S3. |
| Hu, Liu, Ou, Salomao, Yu (JEMS 2023), Hu et al. 2026; GMPS (arXiv:2207.14351); Alekseev; Moeckel; McGehee; Herman; Moser | **quoted only**, through c1-b4/c1-b6 and CORE-c1. Nothing here rests on them. |
| Float runs (DOP853, `rtol 1e-10` to `1e-12`) | **evidence only**, section 6. Nothing rests on them. |

## 0. The verdict in short

1. **The lemma is ill-posed in two places.** (i) "decide `sup_t |zeta| < infinity`" is per-start, and in
   regime B the escape alternative has a finite certificate while the bounded alternative does not
   (c1-b6). (ii) "equivalently bounded diameter and a uniform turn margin" is **false without RETURN**:
   c1-b3's exact escaping start has infinite diameter and a vacuous margin. The corrected equivalence
   is c1-b3's Theorem (RETURN plus a positive turn margin).
2. **The threshold `kappa = 1/4` is a dichotomy, not a decision.** The margin is a sum of squares
   (`u >= 0`, zero on the circular pair); the escape energy is `<= 0` at every state with `zeta != 0`,
   so the positive-speed escape test never fires and any unbounded orbit is at most parabolic. Whether
   an unbounded orbit exists is **open**.
3. **NEW: any unbounded orbit is a monotone plume or an unbounded oscillation, and on either the pair
   is pinned circular.** Off the plane `zeta zeta'' < 0`, so each excursion is one arch; an unbounded
   orbit is a plume (P) or unbounded returning turns (O). Both force `u -> 0`; on an escaping leg the
   exact integral gives `u <= 2 alpha (1/rho - 1/rhop) = O(1/zeta^3)`.
4. **NEW: the plume is a forced harmonic oscillator with an integrable forcing.** `omega = 1/(2
   varpi^3)` is constant and the forcing `-alpha varpi^2/rho^3` is `O(t^{-2})`, so the homogeneous
   amplitude is an adiabatic invariant: a plume needs `u -> 0`, i.e. a vanishing homogeneous amplitude,
   an exact-tuning (codimension-one) condition. No elementary estimate excludes it (S7). The open core
   is the same as node O / the stable manifold of infinity.
5. **The FHL `n = 1` circle is excluded on the escape/parabolic set, not in the M1-relevant
   region.** Its hypotheses fail on every annulus meeting the escape set (regime B, S4) or the
   plume/oscillation boundary (threshold), and the only known safe annulus (the collar of the Euler
   orbit `dD`) traps non-M1 orbits (C15). But an annulus in the M1-relevant region (large-`|zeta|`
   turns, `w = -u` near `0`) that avoids the escape set is not excluded; that case is exactly the open
   question S5. The earlier headline overstated this and is corrected (section 4).
6. **NEW: the torus separation is Alexander duality, not Jordan-Brouwer.** c1-b5 named a sphere
   theorem; the correct statement has an explicit proof (section 4), modulo Alexander duality (S3).
7. **H interface.** Every isosceles state is polar, so all of this is H's domain; the invariant-circle
   instance is handed to the H fleet. Nothing here claims an H result.

## 1. Setting and the corrected statement

Units of c1-b4 (join J-dict): `G = 1`, `m_1 = m_2 = 1`, `m_3 = alpha > 0`, `varpi = Lz > 0`, `E < 0`,
`kappa = varpi^2 |E|`, `c = 1 + 4 alpha`, `mu = 2 alpha/(2 + alpha)`. On the symmetric locus

    H = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho,   rho^2 = r^2 + zeta^2.

`H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r)` is the pair energy, `u = H_b - E` the margin,
`K = p_z^2/(2 mu) = mu zeta'^2/2` the vertical kinetic energy, `e = K - 2 alpha/zeta` the escape
energy. The section is `Sigma+ = {zeta = 0, p_z > 0}`, the disc `D = {H_eff < E}` with
`H_eff = H_b - 2 alpha/r`, and `P` is the first return. A turn is `p_z = 0` and `zeta != 0`; it is
always a top turn (C10). The threshold is `kappa = 1/4`, i.e. `E = E* = -1/(4 varpi^2) = min H_b`.

**Corrected lemma (threshold).** Fix rational `alpha > 0`, `varpi > 0`, and `E = E*`. Let `x` be an
isosceles start. Then:

(a) `u = H_b - E* = p_r^2/4 + (r - varpi^2)^2/(4 varpi^2 r^2) >= 0`, zero exactly on the circular pair
    `{p_r = 0, r = varpi^2}` (C1).
(b) `K = -u + 2 alpha/rho`; for `zeta != 0`, `e = -u - 2 alpha (1/zeta - 1/rho) < 0`; on an outward
    leg `e` is nondecreasing (C3, C4).
(c) `|zeta(t)|^{3/2} <= |zeta(0)|^{3/2} + 3 sqrt(alpha/mu) t` (C5): no positive-speed escape, no
    finite-time blow-up.
(d) Off the plane `zeta zeta'' < 0` (C10): each excursion is a single arch, every turn is a strict top
    turn. So `sup_t |zeta| = infinity` iff (P) there is a monotone plume or (O) there are returning
    excursions of unbounded height. Both force `u -> 0` at the far points; on a plume
    `u <= 2 alpha (1/rho - 1/rhop) = O(1/zeta^3)` (C11, C12, C13).
(e) `sup_t |zeta| < infinity` iff the **turn margin** has a positive floor and RETURN holds (C6, C8,
    J-c1b3). The pointwise infimum of `u` itself is `0`, so `u` must not be asked for a pointwise floor.
(f) Whether (P) or (O) occurs for some rational isosceles start at `kappa = 1/4` is **open** (S5): the
    plume is a forced harmonic oscillator needing exact tuning (S7).

The lemma as worded asks for (f) as a decision and asserts (d) without RETURN; both are corrected.

## 2. The threshold theorem

### 2.1 The margin is a sum of squares (C1)

At `E = E*`, `u = p_r^2/4 + (r - varpi^2)^2/(4 varpi^2 r^2) >= 0`, equality iff `p_r = 0` and
`r = varpi^2`. This is why the threshold is special: the total energy equals the least pair energy, so
the pair can never be more bound than `E`.

### 2.2 No positive-speed escape (C3, C4, C9)

`K = -u + 2 alpha/rho`, so with `u >= 0` and `rho >= zeta > 0`,
`e = K - 2 alpha/zeta = -u - 2 alpha (1/zeta - 1/rho) <= -u <= 0`, strict since `r > 0` gives
`rho > zeta` (J-r). So the c1-b6 positive-speed test (`e > 0`) cannot fire (C3, C9). On an outward leg
`e' = 2 alpha zeta'(1/zeta^2 - zeta/rho^3) >= 0` (C4), since `rho >= zeta` gives `zeta/rho^3 <= 1/zeta^2`.

### 2.3 The parabolic bound (C5)

`K <= 2 alpha/rho <= 2 alpha/zeta` gives `zeta'^2 <= 4 alpha/(mu zeta)`, hence
`d/dt zeta^{3/2} = (3/2) zeta^{1/2} zeta' <= 3 sqrt(alpha/mu)`. So `|zeta(t)|^{3/2} <= |zeta(0)|^{3/2}
+ 3 sqrt(alpha/mu) t`: the third body reaches infinity at most like `t^{2/3}`.

### 2.4 The one-arch structure, and the (P)/(O) reduction (C10, S6, new)

The height equation is `mu zeta'' = -2 alpha zeta/rho^3`, so `zeta zeta'' = -2 alpha zeta^2/(mu rho^3)
< 0 for `zeta != 0` (C10). Hence **every** stationary point of `|zeta|` off the plane is a strict local
maximum: there is no bottom turn, and each excursion (a maximal interval of constant sign of `zeta`) is
a single concave arch with one top turn. **C10 gives the one-arch structure; the (P)/(O) partition of
unbounded orbits then follows from c1-b3's Lemma T (S6), not from C10 alone.** The cases are:

- **(P) A plume that never turns again.** A top turn is a strict local maximum, so an orbit that
  descends after a turn does not escape on that leg. An unbounded orbit that has a last turn and then
  rises without turning is a *plume*: `zeta' > 0` for all `t >= t_1` and `zeta -> infinity`. This is
  case (P) of c1-b3's Lemma T.
- **(O) Returning excursions of unbounded height.** Otherwise every excursion returns to the plane,
  and an unbounded orbit is case (O): returning excursions of unbounded height. Case (O) is exactly
  c1-b6's type "oscillatory" / `U`.

c1-b3's Lemma T says these are the only two ways `|zeta|` can be unbounded (S6); C10 rules out a
third way, an escape begun *through* a top turn, because a top turn is a strict maximum.

**Both cases force the far excitation to vanish.** On a plume there is no turn; on an oscillation the
turn heights `Z_n = |zeta(turn_n)| -> infinity` and `u_n = 2 alpha/rho_n <= 2 alpha/Z_n -> 0` (C7). A
plume needs `u -> 0` by C11. So in either case the pair converges to the circular state.

### 2.5 The exact escape integral, and `u = O(1/zeta^3)` (C11, C12, C13, new)

On a plume, `e` is nondecreasing (C4). It tends to `0`: the parabolic bound (C5) gives
`0 <= K <= 2 alpha/zeta -> 0`, and `2 alpha/zeta -> 0`, so `e = K - 2 alpha/zeta -> 0`; a
nondecreasing sequence with limit `0` has total rise `-e(zeta_1)` past height `zeta_1`. Then
the total rise of `e` past a height `zeta_1` equals `-e(zeta_1) = 2 alpha/zeta_1 - K(zeta_1)`, while
the exact integral bounds it:

    int_{zeta_1}^{inf} 2 alpha (1/zeta^2 - zeta/rho^3) dzeta
      = 2 alpha (1/zeta_1 - 1/rho_1)   [fixed r; primitive 1/rho - 1/zeta]  (C12)
      <= 2 alpha (1/zeta_1 - 1/rhop_1) [integrand rises with r <= r+, C13]

with `rho_1 = sqrt(r_1^2 + zeta_1^2)`, `rhop_1 = sqrt(r+^2 + zeta_1^2)`. Hence
`K(zeta_1) >= 2 alpha/rhop_1`, and with `K = -u + 2 alpha/rho`,

    u(zeta_1) <= 2 alpha (1/rho_1 - 1/rhop_1) = O(1/zeta_1^3).          (C11)

As `zeta_1 -> infinity` the right side is `alpha (r+^2 - r_1^2)/zeta_1^3`: the pair is pinned to the
circular state, `|r - varpi^2| = O(zeta^{-3/2})`, `|p_r| = O(zeta^{-3/2})`. This replaces the first
pass's C11 (`u <= 2 alpha r+^2/Z_0^3`, from a loose `(5/3)` integral estimate) with the exact identity
and the sharp `r+^2 - r^2` coefficient.

### 2.6 Boundedness is a positive turn-margin floor (C6, C8)

If `u >= u_0 > 0` at every time then `rho <= 2 alpha/u_0` and `|zeta| <= 2 alpha/u_0` (C6). Conversely
if `|zeta| <= Z` then at a turn `u = 2 alpha/rho >= 2 alpha/sqrt(r+^2 + Z^2) > 0` (C8). The pointwise
infimum of `u` is not a floor (`u = 0` at circular-pair states). With c1-b3's Lemma T this gives (e)
**with RETURN**. So at the threshold the bounded/boundedness question is exactly: does (P) or (O)
occur (S5)?

## 3. The plume is a forced harmonic oscillator (new; the obstruction S7)

Linearise the pair about the circular state. Write `W(r) = (r - varpi^2)^2/(4 varpi^2 r^2)`, so
`u = p_r^2/4 + W(r)`. Then `W''(r) = -1/r^3 + 3 varpi^2/(2 r^4)` and `W''(varpi^2) = 1/(2 varpi^6)`
(C14). With `r' = p_r/2` and `p_r' = -W'(r) - 2 alpha r/rho^3`, the departure `x = r - varpi^2`
obeys

    x'' + omega^2 x = -alpha varpi^2/rho^3 + (higher order in x),   omega = 1/(2 varpi^3).   (*)

Along a plume `rho^3 ~ zeta^3 ~ 9 alpha t^2/mu`, so the forcing is `O(t^{-2})`: **integrable**, and
`omega` is constant. A forced oscillator with an integrable forcing has a bounded particular solution
(`~ -varpi^2 mu /(9 omega^2 t^2) -> 0`) and a **conserved homogeneous amplitude** (the
adiabatic invariant). Therefore

    u -> 0  along a plume  <=>  the homogeneous amplitude vanishes  <=>  exact tuning of (r, p_r).

So the plume starts satisfy a codimension-one condition on the section `D` (one equation on the two
parameters `(r, p_r)`: a curve, not an open set). This is the precise obstruction: the energy,
concavity and C11 estimates are all satisfied by the tuned starts and exclude nothing, so no
elementary estimate decides S5; it needs the adiabatic control (a quantitative averaging theorem) or
the McGehee blow-up at infinity. This is `S7`. It is the same question as the repo's node O and
[P2](p2-equality-is-stable-manifold.md): the plume set is the stable manifold of infinity at the
critical level.

**Float evidence (guesses, not proofs).** DOP853, `rtol 1e-10`, `alpha = varpi = 1`, `E = -1/4`. The
exactly circular start `(r, p_r, zeta, p_z) = (1, 0, 0, sqrt(8/3))` returns (it is **not** a plume):
it reaches `|zeta| = 13.6` and comes back. Section starts near it are a chaotic sea: over `t = 2e5`
the top-turn heights are a heavy-tailed sequence (mostly a few, with isolated excursions to
`|zeta| = 507` at `t = 1e5` and `|zeta| = 1982` near `t = 1.6e5`), each **returning**. A grid scan of
`41 x 25` section starts over `t = 4e3` found two starts that had not returned by `t = 4e3`, one of
them still rising at `|zeta| = 523` (long excursion or plume candidate, not decided). This is
consistent with "generic start bounded, plume a measure-zero tuning", but it proves neither that the
plume is empty nor that it is nonempty. Evidence only.

## 4. The FHL `n = 1` circle: excluded on the escape set, open in the M1-relevant region

FHL Theorem 2.5 at `n = 1` (S1) is an a posteriori KAM theorem for an exact symplectic annulus map. To
apply it to `P` (or the half map `Q`, `P = Q^2`) one needs (H1) `P` defined and analytic on a full
annulus `A` in `D` and on a complex neighbourhood of `A`; (H2) `P(A)` close to `A`; (H3) a
quantitative twist nondegeneracy; (H4) smallness relative to the twist; (H5) validated complex-strip
bounds on `P` and its first two derivatives.

**(H1) fails on the escape set: regime B, and the threshold boundary.** In regime B
(`0 < kappa < 1/4`), c1-b4 Theorem B (S4) shows `P` is undefined on a nonempty **open** escape subset
of `D`; no annulus meeting it works, and the return time diverges at its boundary, so no uniform
complex neighbourhood exists there. At the threshold the positive-speed set is empty (section 2.2),
but a plume or unbounded oscillation (S5), if it exists, again makes `P` undefined or the return time
unbounded on the corresponding boundary. So (H1) fails on every annulus that meets the escape set
(regime B) or the plume/oscillation boundary (threshold).

**What is not excluded: the M1-relevant region.** The M1 orbits of the family are the large-`|zeta|`
turns with `w = -u` near `0` (c1-b4 section 4.5; CORE-c1 section 4.4), which is where b4 places the
stochastic layer. Nothing above excludes an annulus `A` in that region that avoids the escape set: at
the threshold the escape test is empty, and whether an annulus of bounded (returning) orbits exists
there is exactly the open question S5, not a failure of (H1). The earlier draft's headline — that the
FHL circle route "cannot be instantiated in the M1-relevant region" — asserted more than is proved.
What is proved is the exclusion on the escape/parabolic set; an annulus in the M1-relevant region that
avoids the escape set is not ruled out.

**(H5) is missing, not shown to fail.** No validated complex-strip enclosure exists (S2). That is the
*absence* of the input FHL needs, not an independent proof that (H5) fails: if (H5) could be shown to
fail on every annulus, that would settle the FHL route negatively, but no such argument is given here.
The true statement is narrower: on an annulus whose closure meets the escape or plume boundary the
return-time divergence rules out a uniform strip, and such an annulus already violates (H1).

**Even a successful circle would not close c1.** The only annulus on which `P` is known to be defined
with a uniform return is the collar of the Euler orbit `dD` (c1-b4 section 4.4). Its trapped orbits
have `R = rho` bounded below the launch radius `S_0`; for the c1-b5 float collar (`alpha = 1`,
`E = -1`, `kappa = 0.2`, `r+ <= 5/2`, `Z_T <= 1`) the exact arithmetic gives
`r+^2 + Z_T^2 <= 29/4 < 144 = S_0^2` (C15), so no launch occurs and those orbits are **not M1**. This
is CORE-c1 section 4.4 made exact for the known collar; it is not a proof that every invariant circle
is non-M1, but it shows the only constructive route on the table gives margins to orbits c1 does not
ask about.

## 5. The torus separation is Alexander duality (S3), not Jordan-Brouwer

c1-b5 Theorem V needs: for the invariant torus `T` (the flow-sweep of an invariant Jordan curve
`Gamma`), the two local sides of `Gamma` in the section lie in different connected components of
`M \ T`, where `M = S^2 x R` is the energy level (c1-b5 Proposition 2.2). c1-b5 named
"Jordan-Brouwer for a compact connected smooth surface in `S^3`". That is the **wrong theorem**: the
Jordan-Brouwer theorem is for a sphere. The correct statement is the separation theorem for a closed
connected orientable surface in `S^3`, and it follows from **Alexander duality**:

- `S^3` is compact and orientable, and `T` is a closed connected orientable surface (genus 1). By
  Alexander duality the reduced `H_0(S^3 \ T)` is `H^2(T) = Z`; a space with reduced `H_0 = Z` has
  exactly two path components. So `S^3 \ T = V ∪ W` with `V, W` open, connected, and `T` the frontier of
  each (the frontier statement is the `H_2` part of the same duality plus local structure).
- `M = S^3 \ {p_+, p_-}` for the two ends of the `R` factor, and `p_±` lie off `T` (they are the
  collisions at `zeta = ±infinity`). Removing a point from a connected 3-manifold leaves it connected,
  so removing both leaves `M \ T = V' ∪ W'` with two components, and the two sides of `Gamma` (a
  flow-box chart at a point of `Gamma`, c1-b5 J3) lie one in each.

This is a valid proof modulo Alexander duality for a torus in `S^3`, a single named textbook fact
(S3). It is independent of the FHL route, so the failure of section 4 does not rest on it.

## 6. What the program checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-a10-isosceles-threshold-and-circle.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a10-isosceles-threshold-and-circle.chem.py
```

Exact result. The first prints the `@main` line and
`not finished (23 theorems; resting 8 on sorry, 14 on assumptions)`. The 8 resting on `sorry` are the
seven named gaps S1 to S7 plus the assembly theorem `T`. Checked exactly, with no float in any claim:
C1 (sum of squares), C2 (threshold), C3 and C9 (`e <= 0`), C4 (`e` nondecreasing outward), C5
(parabolic bound, squared), C6 (pointwise `u` floor gives bounded height), C7 (turn margin), C8
(bounded height gives a turn-margin floor), C10 (`zeta zeta'' < 0`, concavity), C11 (sharp plume
certificate `u = O(1/zeta^3)`), C12 (exact integral identity), C13 (integrand rises with `r`), C14
(pair frequency `omega = 1/(2 varpi^3)`). C15 is exact arithmetic on float-derived over-estimates
(marked). `--sorries` lists exactly S1 to S7. `uv run ruff check` and `uv run ruff format --check` pass
on the file.

The named sorries:

1. `S1_fhl_theorem_2_5_n1` — FHL Theorem 2.5 at `n = 1`, quoted and unread.
2. `S2_validated_complex_strip_enclosure` — c1-b5 K2, the complex-strip bounds.
3. `S3_alexander_duality_torus_separation` — the torus separation (Alexander duality), textbook, unread.
4. `S4_return_map_is_partial_in_regime_b` — c1-b4 Theorem B, imported.
5. `S5_threshold_plume_or_oscillation_decision` — the open core (node O at the critical level).
6. `S6_c1_b3_turn_dichotomy_and_return` — c1-b3's Lemma T and Theorem, imported.
7. `S7_plume_needs_exact_tuning` — the forced-oscillator adiabatic obstruction, hand.

## 7. What is left, as strictly smaller statements

1. **S5 = S7.** Decide whether a plume (or unbounded oscillation) exists at `kappa = 1/4`. By C11 and
   section 3 this is: does the pair action vanish along some escaping leg? The linearised plume is a
   forced oscillator with an integrable forcing; the required condition is codimension one. A proof
   needs the adiabatic control (a quantitative averaging theorem for `zeta'' = -(2+alpha) zeta/r(t)^3`
   with `r` bounded) or the McGehee blow-up at infinity. This is node O / `p2-equality-is-stable-manifold`.
2. **S1, S2.** Read FHL Theorem 2.5 and produce the validated complex-strip enclosure, or prove no such
   enclosure exists on any annulus meeting the escape/plume boundary. The open part is an annulus in
   the M1-relevant region that avoids the escape set: excluding (H1) there is exactly the S5 question,
   so no annulus-based failure of the FHL route is available in that region (section 4).
3. **S3.** Prove the torus separation from a read source; the dual statement (Alexander duality) is the
   right name. The proof of section 5 is complete modulo that one fact.
4. **A rational start.** No rational isosceles start is decided, in either direction, at any `kappa`.
   For `kappa < 1/4` the escape set is open and a finite integration to the explicit barrier decides the
   escape alternative (c1-b4 section 4.4); the bounded alternative has no finite certificate.
5. **The H instance.** One certified invariant circle for one rational datum, in the M1-relevant
   region, is still the missing positive instance (c1-b7, H's obligation).

## 8. Reduced statements

1. **(Proved by hand, joins J-dict to J-osc, algebra checked)** The threshold dichotomy (a) to (f) of
   section 1, including the one-arch structure, the exact escape integral, and `u = O(1/zeta^3)`.
2. **(Refuted)** The equivalence "bounded diameter iff uniform turn margin" without RETURN (c1-b3's
   exact escaping start has infinite diameter and a vacuous margin).
3. **(Shown to fail on the escape/parabolic set; open in the M1-relevant region)** The FHL `n = 1`
   circle route (section 4): (H1) fails on every annulus meeting the escape set (regime B, S4) or the
   plume/oscillation boundary (threshold), and (H5) is unavailable (S2) but not shown to fail. An
   annulus in the M1-relevant region that avoids the escape set is not excluded and is exactly the S5
   question. The known safe annulus is non-M1 (C15).
4. **(Corrected and reduced)** The torus separation is Alexander duality, with a complete proof modulo
   that one textbook fact (section 5); c1-b5 named the wrong theorem.
5. **(Open, named)** The threshold decision (S5), the FHL inputs (S1, S2), and the adiabatic
   obstruction (S7).
