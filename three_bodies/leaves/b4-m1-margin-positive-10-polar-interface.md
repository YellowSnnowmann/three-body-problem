# b4-m1-margin-positive-10-polar-interface: the spatial-isosceles package as a signed H interface

Group `m1-margin`. Covers the inventory residuals **m1-margin-r3** (rational isosceles in regime A),
**m1-margin-r4** (invariant circle), **m1-margin-r5** (`kappa <= 1/4`) and **m1-margin-r6**
(`J_n >= j_*`). Serves node M1 of [LEAF_B.md](../../LEAF_B.md) outside subtree H, and the parent
`what_is_left_is_open` through node D. Kind: integration. Program:
[b4-m1-margin-positive-10-polar-interface.chem.py](b4-m1-margin-positive-10-polar-interface.chem.py)
(12 theorems; `--sorries` lists 5).

**Status: reduced.** This is an H interface, not an outside-H proof, and it claims no H result. It
fixes the exact H-free arithmetic of the symmetric family (sections 3, 6) and states the **sign** of
the interface (sections 2, 7, 8): every state of the spatial isosceles family is **polar** (`Theta =
0`), so every positive strategy-B result is a result inside subtree H's domain. The four residual
decisions each reduce to one named H obligation; none is decided here. No rational start is decided,
in either direction, and no invariant circle is certified. `strict_closed = false`.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [CORE-c1-drift.md](CORE-c1-drift.md) | **read in full.** The judge's synthesis, the polarity observation (section 4.3) and the J-margin sketch (section 4.5) are the point of this leaf. |
| [c1-b4-isosceles-section-map-and-twist-near-escape.md](c1-b4-isosceles-section-map-and-twist-near-escape.md) | **read in full.** The setting, Theorem A (regime A), Theorem B (regime B), the escape witness, and the near-Euler-orbit orientation (section 4.5). Its own joins are not re-checked. |
| [c1-b5-certified-invariant-circle-encloses-start.md](c1-b5-certified-invariant-circle-encloses-start.md) | **read in full.** Theorem V, the KAM step (named `sorry`), and Jordan-Brouwer (named `sorry`). |
| [c1-b2-isosceles-exact-gap-floor-from-integrals.md](c1-b2-isosceles-exact-gap-floor-from-integrals.md) | **read in full.** Pair spin = `L`, the Hill floor, and its "`J_n >= j_*` not shown" (section 6). |
| [c1-b1-isosceles-subspace-invariant-and-rational.md](c1-b1-isosceles-subspace-invariant-and-rational.md) | **read in full.** Invariance, the reduced Hamiltonian, the barrier, and its section 8 ("the polar configuration of subtree H"). |
| [c2-m1-c2-two-dimensional-invariant-subsystems.md](c2-m1-c2-two-dimensional-invariant-subsystems.md) | **read** (header, sections 5 and 6). The **cone inequality** and `Theta = 0` are its section 6. |
| [b4-m1-margin-positive-08-global-turn-m2.md](b4-m1-margin-positive-08-global-turn-m2.md), [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | read (sibling leaves of this group). |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `leaves/B-NONH-AUDIT.md` (group 6) | **read.** |
| FHL, arXiv:1601.00084, Thm 2.5 | **not read here.** Enters only as the named `sorry` `S2` (c1-b5 read it by an earlier draft; I did not re-read it). |
| Notes 183, 184 (the polar band `Z_delta`) | **not read here.** The identification of `Z_delta` with the family locus is c2-m1-c2's join J4, cited (`S4`). |
| Hu et al. (JEMS 2023, arXiv 2602.24025) | **quoted only**, through c1-b4 section 5. Nothing rests on them. |
| Kepler's laws; `R R''`/Jacobi; the B/O/P limit reading | textbook; hand-proved or cited below (each a named `sorry`). |

No paper was read for this leaf. Floats appear only where a sibling leaf reports them, marked as
evidence.

## Joins made by reading (no program checks them)

1. **J-polar.** That the family locus (all states of the isosceles family with `r x rdot != 0`) is
   exactly `Z_delta = {Theta <= delta^2}` for every `delta > 0`, using c2-m1-c2 section 6 and its join
   J4 to notes 183/184. Cited (`S4`).
2. **J-sign.** The logical step from J-polar to the interface of section 8: a statement about this
   family is a statement in H's domain, so outside-H lemmas cannot use it as an outside-H premise.
3. **J-turn.** The reading of "launch through `R = S`, `S >= S_0`" as a turn at large height (section
   7). From `the_end_state` as the other m1-margin leaves read it.
4. **J-split.** The total/exclusive B/O/P per-start split as the per-start form of node M1 (section 9).
5. **J-import.** The family statements of c1-b4 and c1-b5 are used as given (`S5`); their proofs and
   joins are theirs.

## 0. What this leaf decides, and what it does not

The task asks the leaf to "decide the complete spatial-isosceles package". It cannot be decided here:
its two positive branches are open in the literature-class sense (a KAM trapping and a validated circle
do not exist yet), and the honest output is an interface. Precisely:

* **Decided (H-free, exact).** The family is polar (section 2). The regime-A turn margin
  `u >= u_min = |E| - 1/(4 varpi^2) > 0` is an integral, and its threshold is `kappa = 1/4` (section
  3). The regime-A J-floor `J_n >= j_* = (2/a_hi)(varpi^2 - d)^2` holds (section 6). The regime-B
  partial return map is undefined on a nonempty **open** escape set (section 4). The B/O/P split is
  total and exclusive (section 9).
* **Reduced to H (open, named `sorry`).** r3: existence of a rational regime-A start **in M1**
  (`S1`). r4: the FHL `n = 1` circle with complex-strip inputs and Jordan-Brouwer (`S2`). r5: bounded
  `|zeta|` / uniform turn margin on the partial return map, and the `kappa = 1/4` case (`S3`).
* **Settled structurally (a negative reading).** The circles near the Euler orbit `dD` (b4 L6, b5
  Theorem V as instantiated) are aimed at **non-M1** orbits; the M1 orbits of the family are the
  large-`|zeta|` turns (section 7).

## 1. Setting (c1-b4's normalisation, join J-import)

`G = 1`, `m1 = m2 = 1`, `m3 = alpha > 0`, `varpi = Lz > 0`, `E < 0`, `kappa = varpi^2 |E|`,
`c = 1 + 4 alpha`. Bodies 1, 2 at `(+-x, +-y, h)`, body 3 at `(0, 0, z3)`, `zeta = z3 - h`,
`rho^2 = r^2 + zeta^2`:

    H = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho,   mu = 2 alpha/(2 + alpha).

The pair energy is `H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r)`; the margin is `u = H_b - E`. **Regime
A** is `kappa > 1/4`; **regime B** is `0 < kappa < 1/4`; **`kappa = 1/4`** is the boundary. The pair's
relative specific angular momentum is `h = 2 varpi` (c1-b2: the pair spin equals `Lz = varpi`; the
factor `2` is because c1-b2's spin is `(m/2)|r12 x v12|`). The pair's Kepler coupling is
`kappa_pair = G(m1 + m2) = 2`, so its semi-latus rectum is `p = h^2/kappa_pair = 2 varpi^2`.

## 2. The family is polar (the interface's foundation)

Let `jhat` be the unit direction of the pair's spin `j = r_rel x rdot_rel`, `N` the unit normal of the
third body's orbit about the pair, and `Theta = (1 - e^2) cos^2 i = (1 - e^2)(jhat . N)^2` with `e`
the pair eccentricity, `i` the inclination. c2-m1-c2 section 6 proves:

> **Cone inequality.** `N` is perpendicular to the outer position `R`. If `alpha' = angle(R, +-jhat)`,
> then `jhat . N = (jhat - (jhat . Rhat) Rhat) . N`, so `|jhat . N| <= sin alpha'`, hence
> `Theta <= sin^2 alpha'`.

The family has `R` parallel to `jhat` (the third body is on the pair's spin axis), so `alpha' = 0`,
`Theta = 0`, and the state lies in `Z_delta = {Theta <= delta^2}` for **every** `delta > 0`.

**Proof of the cone inequality** (program `C1`). Write `jhat = (jhat . Rhat) Rhat + j_perp` with
`j_perp . Rhat = 0`. Then `jhat . N = j_perp . N` (as `N . Rhat = 0`), so by Cauchy-Schwarz
`(jhat . N)^2 <= |j_perp|^2 = 1 - (jhat . Rhat)^2 = sin^2 alpha'`. QED. (`C1` checks the algebra at an
exact unit example, with equality, as a cone boundary must give.)

**Consequence (J-polar + J-sign).** Every theorem proved for the isosceles family — regime-A margins,
the J-floor, invariant circles, Theorem V bounds, the escape witness — is a statement inside H's
domain `Z_delta`. It is not a statement about outside-band starts. This is CORE-c1 section 4.3 and
c1-b1 section 8, made precise; it is the reason this leaf is an interface and not a strategy.

## 3. Regime A: r3 (existence) and r6 (J-floor)

**r6, the J-floor (decided, exact; program `C2`, `C3`).** The osculating `J` at a launch is
`J = h^2 - 2 kappa_pair d + kappa_pair d^2/a`, which factors as (program `C2`)

    J = (kappa_pair/a)(q - d)(Q - d),     q = a(1 - e), Q = a(1 + e), h^2 = kappa_pair a (1 - e^2),

so `J >= 0` iff the osculating pericentre `q >= d`. With `h = 2 varpi`, `p = 2 varpi^2`, and
`q >= p/2 = varpi^2` for every bound pair, if `varpi^2 >= d` then both factors are `>= varpi^2 - d >= 0`
and

    J_n >= (kappa_pair/a)(varpi^2 - d)^2 >= (2/a_hi)(varpi^2 - d)^2 =: j_* > 0     (program `C3`).

Here `a <= a_hi = 1/(|E| - 2 alpha/S)` at a launch through `R = S > 2 alpha/|E|` (the pair stays bound).
This **supplies the `J_n >= j_*` that c1-b2 could not define** (its section 6: "`j_*` is not defined in
c1-b1"), for regime A and for `varpi^2 > d`. It is the c1-b2 gap closed, conditionally on M1 membership.

**r3, the existence of a rational M1 start (open; `S1`).** The task asks to *exhibit* a rational
regime-A start with the nearly circular trap, explicit `delta_E`, and `j_*` as above — or to *prove no
such start exists*. Neither is done here. What is exact:

* the u-margin is **free** in regime A: `u >= u_min = |E| - 1/(4 varpi^2) = (4 kappa - 1)/(4 varpi^2) >
  0`, from `varpi^2 q^2/4 - q/2 + 1/(4 varpi^2) = (varpi q - 1/varpi)^2/4 >= 0` (c1-b4 Theorem A;
  program `C4`), and `u_min = 0` exactly at `kappa = 1/4`;
* the J-margin is `j_*` above;
* **M1 membership is the only missing thing.** It needs infinitely many launches through `R = S >= S_0`
  with the pair staying nearly circular, i.e. at a turn `rho = 2 alpha/u` and
  `u = (H_b - E*) + delta_E` with `E* = -1/(4 varpi^2)`; a turn reaches `S_0` iff the pair excitation
  `H_b - E*` is at most `2 alpha/S_0 - delta_E`. That is itself a trapping statement. It is c1-b7; it
  is H's obligation. No rational start is exhibited, and no proof that none exists is given.

So regime A is a **reduction**: (margins exact) `AND` (M1 membership open). The reduction is not a
proof of D and not a positive outside-H result.

## 4. Regime B: r4 (the invariant circle)

The task asks to *certify* the FHL `n = 1` circle with validated complex-strip inputs and
Jordan-Brouwer separation, or to *show its hypotheses fail*. Neither is done (`S2`, `S3`).

From c1-b5 (read this run) and c1-b4:

* **Theorem V** (c1-b5 section 4) traps a start on the near side of an invariant Jordan curve `Gamma`:
  `|zeta| <= Z_T` for all time, `r in [r-, r+]`, and `u >= 2 alpha/sqrt(r+^2 + Z_T^2) > 0` at every
  turn. It rests on the existence of `Gamma` (`Theorem K`) and on Jordan-Brouwer (`KJB`), both named
  `sorry` in c1-b5.
* **`Theorem K`** is FHL Theorem 2.5 at `n = 1`. Its **complex-strip inputs** (`K2`) are not available
  from the real validated flow of `r2-g8-o`; no instance is certified. c1-b5 section 8 records K3
  ("no run exists").
* **`KJB`** is Jordan-Brouwer in `S^3` and the plane Jordan curve theorem. Textbook, not looked up.

So r4 is **reduced**: the circle's existence is one a posteriori KAM theorem, quoted and unread here,
plus a textbook topology step. Its hypotheses are neither certified to hold nor shown to fail. This is
H's obligation. Program `S2` names it.

## 5. `kappa <= 1/4`: r5 (bounded `|zeta|` and the uniform turn margin)

**`kappa < 1/4` (regime B).** `u >= 0` is not an integral; z-escape along the axis is energetically
allowed. c1-b4 **Theorem B**: `P` (the first-return map) is **undefined on a nonempty open subset of
`D`** — there is an exact rational escape witness `alpha = 1/20`, `varpi = 1`,
`(r, p_r, zeta, p_z) = (5/6, 0, 0, 1/6)`, `E = -271/3600`, with `p_z >= 1/18` and `u <= -5/144` for all
`t >= 0`. The escape set is open (c1-b4 section 4.3, steps 3-4). Program `C5` checks the arithmetic
that makes the explicit escape barrier `D_esc = {E - H_eff > 2 alpha/r-}` nonempty:

    max_D (E - H_eff) = d^2/(4 varpi^2),   1/r- = (c + d)/varpi^2,   d^2 = c^2 - 4 kappa,

so `D_esc` is nonempty iff `d^2 - 8 alpha d - 8 alpha c > 0`, which forces `alpha < 1/12` (`C5` checks
`48 alpha^2 + 8 alpha - 1 = 0` at `alpha = 1/12`). On the **returning** set (a collar of `dD`), the
margin is `u = 2 alpha/rho >= 2 alpha/sqrt(r+^2 + Z_T^2)` only once a circle `Gamma` is certified
(c1-b5 Theorem V). So in regime B **no uniform `|zeta|` bound or turn margin holds on all of `D`**
(open escape set), and on the returning set it is exactly the r4 circle obligation.

**`kappa = 1/4` (boundary).** Open (`S3`). c1-b4 section 4: `u >= 0` holds with infimum `0` (`C4` shows
`u_min = 0` there), and parabolic escape is **not excluded**. No decision is made here.

## 6. Reconcile the exact J-floor with c1-b1 / c1-b2

* **c1-b2** gives `r >= r_min` (the Hill floor), every gap `>= r_min/2`, and pair spin `= L`, but
  states (section 6) "the clause `J_n >= j_*` is only reduced ... I have no definition of `j_*`".
  Section 3 above **defines** `j_*` for regime A and proves the floor from `h = 2 varpi` and `q >=
  varpi^2`. The reconciliation is exact: c1-b2's spin floor is `Lz = varpi`, hence `h = 2 varpi`.
* **c1-b1** (Proposition 6.1) gives a gap floor `r >= r_- = varpi^2/(A + sqrt(A^2 + 2 h varpi^2))`,
  `A = 1 + 4/alpha`, from `E` and `ell` alone, uniform in the trip index — but it is a **gap** floor,
  not the launch `J`-floor; and c1-b1 section 8 itself notes "the `u`-margin is a different object ...
  needs the invariant circle of the strategy, or K3". Section 3's `j_*` is consistent with c1-b1's
  floor (`varpi^2 > d` and `q >= varpi^2` imply `r >= varpi^2` at the launch turn, matching its
  `A = 1+4/alpha` in different units). No contradiction; the two floors are distinct objects and both
  are exact.
* **c1-b2's sharpness** (`inf over the level of the min gap = r_min/2`) shows the `(E, L)` data alone
  cannot force `j_* > 0` when `L` is below its threshold; section 3 needs `varpi^2 > d`, exactly the
  extra data c1-b2 said `j_*` must see. Reconciled.

## 7. Large-height M1 turns, not circles near the Euler orbit

CORE-c1 section 4.4 (judge's observation) and c1-b4 section 4.5 put the b4 L6 / b5 float collar near
the Euler orbit `dD`, where the third body stays near the pair's plane. The family's far-body distance
at a turn is `R = rho = sqrt(r^2 + zeta^2)`. An orbit confined to `r <= r+`, `|zeta| <= Z_T` has

    R <= sqrt(r+^2 + Z_T^2)      (program `C6`),

and a **launch needs `R = S >= S_0`**. For the c1-b5 float collar (`alpha = 1`, `E = -1`, `kappa = 0.2`,
`r+ = 2.48`, `Z_T = 0.8`; floats, evidence only) this gives `R <= 2.606`, while `S_0 = 12 a_hi = 12`:
`C6` checks `2.48^2 + 0.8^2 < 12^2`. So such orbits **never launch** and are **not M1**. The M1 orbits
of the family are those with `|zeta| ~ S_0` at a turn — the large-height turns, `w = -u` near `0`, where
c1-b4 places the stochastic layer, not the near-Euler-orbit collar. This is a negative structural
reading (join J-turn): the near-`dD` circle route, as instantiated, gives margins to orbits c1 does not
ask about.

## 8. The signed interface to the H fleet

**Interface I.** (a) The whole spatial isosceles family lies in the polar band `Z_delta` for every
`delta > 0` (section 2). (b) Hence every positive strategy-B statement is an **H-domain** statement.
(c) Outside-H lemmas may use a strategy-B conclusion (the regime-A `u_min` and `j_*`, invariant
circles, Theorem V bounds) **only as a proved H conclusion**. Until H proves it, it is not available
outside H, and it may not masquerade as an outside-H strategy.

**H obligations named by this interface.** `S1` (r3): exhibit a rational regime-A M1 start with the
nearly circular trap, or prove none exists (c1-b7). `S2` (r4): certify the FHL `n = 1` circle with
validated complex-strip inputs and Jordan-Brouwer, or show its hypotheses fail. `S3` (r5): decide
bounded `|zeta|` and the uniform turn margin on the partial return map, including the open escape set
and `kappa = 1/4`. `S4`: the band identity with notes 183/184. `S5`: the c1-b4/c1-b5 family imports.

**Available outside H without H (H-free, exact).** The polarity fact (section 2); the regime-A floors
`u_min` and `j_*` **conditional on M1 membership** (itself H's); the regime-B open escape set; the
total/exclusive B/O/P split. **Not available:** any M1 membership, any invariant circle, any decision
of a rational start. The interface therefore keeps the exact H dependency without claiming H and
without letting a polar positive result pass as an outside-H one.

## 9. Per-start split (total and exclusive; program `C7`)

For a start with `E < 0`, `NOHIT(d)`, no positive-speed escape, let `ls = limsup_t R`,
`li = liminf_t R`, `li <= ls` in the extended reals. Exactly one holds: `ls` finite (**bounded**, M1);
`ls` infinite and `li` finite (**oscillatory**, node O); `li` infinite (**escaping**, node R/P). This
is the per-start form of node M1 (c2-m1-c4, `b4-m1-margin-positive-08`); the classification is quoted,
only its limsup/liminf content is used. It sorts orbits; it does not decide which a rational start has.
No rational start is decided by this leaf.

## 10. What the program checks

`uv run chemlean three_bodies/leaves/b4-m1-margin-positive-10-polar-interface.chem.py` reports
`not finished (12 theorems; resting 5 on sorry, 1 on assumptions)`. The 7 checked theorems (exact
arithmetic, no float in any claim):

* `C1` the polar cone inequality `(jhat.N)^2 <= 1 - (jhat.Rhat)^2` at an exact unit example;
* `C2` the Kepler `J` factorisation `(kappa/a)(q-d)(Q-d) = h^2 - 2 kappa d + kappa d^2/a`;
* `C3` `p = 2 varpi^2`, `q >= varpi^2`, and the two-factor product `J >= (kappa/a)(varpi^2 - d)^2`;
* `C4` `u_min = (4 kappa - 1)/(4 varpi^2) > 0` at `kappa = 3`, and `= 0` at `kappa = 1/4`;
* `C5` `min H_eff = -c^2/(4 varpi^2)`, `max_D(E - H_eff) = c^2/(4 varpi^2)`, and the escape-set
  boundary `48 alpha^2 + 8 alpha - 1 = 0` at `alpha = 1/12`;
* `C6` the compact-set launch bound `r+^2 + Z_T^2 < S_0^2`;
* `C7` the total/exclusive B/O/P split on the finite limsup/liminf model.

`--sorries` lists exactly five: `S1_exists_a_rational_M1_start_in_regime_A`,
`S2_fhl_n1_circle_with_complex_strip_and_jordan_brouwer`, `S3_kappa_le_quarter_decision`,
`S4_family_is_the_polar_band_of_notes_183_184`, `S5_cited_inputs_of_c1_b4_and_c1_b5`.

## 11. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-10-polar-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-10-polar-interface.chem.py
```

Exact result: the first prints the `@main` line and
`not finished (12 theorems; resting 5 on sorry, 1 on assumptions)`. `--sorries` lists the five named
sorries above. No false claim; no float in any claim. `ruff`/`pytest` and `--sorries` on
`general_theorem.chem.py` are the final judge's, as instructed. No other file was edited; nothing was
committed. This leaf edits no H file and makes no chemlean change.
