# b4-s2-tail-c2-m-and-g — the two hypotheses M and G of Q-C2, and the reduction R

Node: S2 (the compact tail of core c5), group s2-tail. Covers residual `s2-tail-r49`.
Files: this note and `b4-s2-tail-c2-m-and-g.chem.py` (run with `uv run chemlean`, then `--sorries`).

**Claim under attack.** Q-C2 (from `c5-s2tail-C2`): no compact flow-invariant 5-dimensional
semialgebraic set Σ in the fibre `M_{h,c} ∩ {gmin ≥ d}` is the frontier of a compact regular
closed set. Q-C2 is reduced to two statements about the elliptic Lagrange homographic solution:

* **M** — the complex Zariski closure Z of any candidate frontier Σ contains a complex orbit Γ of
  an elliptic Lagrange homographic solution of the fibre, smooth at a point of Γ.
* **G** — the reduced rank-4 normal variational equation (NVE) of the flow along Γ, at eccentricity
  `e ≠ 0`, has differential Galois group fixing no line.

**Verdict of this leaf.** G is now **proved** (equal masses, every `e ≠ 0`) by an exact reduction
computation; the reduced NVE is derived from scratch and its Fuchsian data is fixed (the prior
round-4 leaf's exponents violate the Fuchs relation). M is **open**; this leaf shows why M is the
load-bearing obstruction and that the reduction cannot be completed through M. The reduction R
(M ∧ G ⟹ Q-C2) is valid and is re-stated. Status: **reduced** — Q-C2 depends on M alone, with G
discharged for equal masses. General masses and M remain open. Nothing is closed strictly.

---

## 1. The reduced NVE, re-derived; and the exponent correction

Planar three-body problem, `G = 1`, equal masses `m = 1`. The elliptic Lagrange (equilateral
homographic) solution is `q_a(t) = w(t) a_a`, with `a_a = ω^{a-1}`, `ω = e^{2πi/3}`, and `w` a
complex scalar solving `ẅ = -(1/√3) w / |w|³` (the Kepler problem with `μ = m/√3`). Every regular
fibre `(E = h < 0, L = c ≠ 0)` carries exactly one such orbit, and its Kepler eccentricity is fixed
by `e² = 1 + 2 L² E / (27 m⁶) ∈ (0, 1)`, so the orbit is elliptic, not circular.

**The shape mode.** Split a configuration as `q_a = S a_a + D ā_a` (`S, D ∈ C`). The equilateral
directions `a_a, ā_a` are the two eigenvectors of the Hessian of the potential at the equilateral
configuration, and the Hessian is **block-diagonal in this basis for every phase of `w`** (checked
exactly, §2/§3). The scale mode `S` carries the base motion `S = w` and the rotation field `X_L`;
the transverse **shape mode** `D` obeys, in the inertial frame,

    D̈ = (√3 / (6 ρ³)) D ,        ρ = |w| ,                                          (NVE)

a complex-linear scalar equation with **real** coefficient. (The equation has no first-derivative
term in the inertial frame; the rotating-frame form is what the prior leaf printed, and the two are
gauge-related by `d = e^{iθ} D`.) The rank-4 reduced normal bundle `N = TM / span(X, X_L)` is the
`D`-mode phase space (two real copies of (NVE), one for `D`, one for `conj D`).

**True anomaly.** Let `f` be the true anomaly, `z = e^{if}`, `Δ = e z² + 2 z + e`, `ρ = p/(1+e cos f)`.
With `X(z) = D(f(z))` and `' = d/dz`, (NVE) becomes the Fuchsian equation

    Δ z² X'' + z (3 e z² + 2 z − e) X' + z X = 0 .                                   (L)

*Derivation (J0, hand).* `ρ'/ρ = e sin f /(1+e cos f)`, `ḟ = h/ρ²`, `h² = μp = p/√3`. Changing
`t → f → z` in (NVE) gives (L) after clearing denominators; the algebra is reproduced by SymPy in
§2 as a cross-check. The equation is polynomial, `deg A = 4`, `deg B = 3`, `deg C = 1`, so it is
Fuchsian with the four regular singular points `0`, the two roots `r1, r2 = (−1 ± √(1−e²))/e` of
`Δ`, and `∞`.

**Exponents (e-independent integers).** Indicial polynomials, exact for every `e ≠ 0`:

| point | indicial polynomial | exponents |
|-------|--------------------|-----------|
| 0     | `e ρ(ρ−2)`         | `{0, 2}`  |
| r1,r2 | `ρ(ρ+1)`           | `{0, −1}` |
| ∞     | `e ρ(ρ−2)`         | `{0, 2}`  |

Fuchs relation `(0+2)+(0−1)+(0−1)+(0+2) = 2 = 4−2` holds. Every exponent **difference** is an
integer: `2` at `0`, `1` at each root, `2` at `∞`. The program checks the roots and the Fuchs
relation exactly (`the_indicial_polynomials_are_exact`).

**Correction of the prior round-4 leaf.** `b4-s2-tail-b4-algebraic-lagrange-meeting-galois` printed
the z-form `X'' + P X' + Q X = 0` with `P = 4iz(z+2)/Δ`, `Q = −(3z²+6z−1)/Δ` at `e = 1/2` and
claimed exponents `0:{+1,−1}`, `roots:{0,−2}`, `∞:{1,3}`. That exponent list is impossible: its
sum is `0 + (−2) + (−2) + 4 = 0 ≠ 2`, violating Fuchs. Its rotating-frame `(NVE)` was correct; the
error is in the chain rule to `z`. `c5-s2tail-C2`'s `(HZ)`/`(E)` — `Δ z² d'' + z(3ez²−e+2z)d' +
c z d = 0` — **is** (L) at `e = 1/2` (multiply (L) by 2), and its exponents `0:{0,2}`, `roots:{0,−1}`,
`∞:{0,2}` are the correct inertial ones. This leaf's (L) and exponents therefore agree with
`c5-s2tail-C2` and correct `b4-s2-tail-b4-algebraic-*`.

---

## 2. The reduced NVE, checked against the full linearisation (float run, evidence only)

A float run (SciPy DOP853, rtol 1e-11) of the **full 12-dimensional linearisation** of the
three-body flow about the eccentric Lagrange orbit, started in a pure `D`-mode displacement
`δq_a = ā_a` at `e = 1/2`, `m = 1`, `p = 1`, reproduces the scalar (NVE) over one Kepler period:
`D(T) = 68.9248188560` from the full linearisation against `68.9248188560` from (NVE) (agree to
`8·10⁻¹⁰`; the leak into the scale mode is `~10⁻¹³`). The Hessian blocks are diagonal in the
`(a_a, ā_a)` basis for every phase of `w`, which is what makes the `D`-mode decouple; the
projection of the Hessian on the `D`-mode equals `√3/(6ρ³)` exactly. This is a guess about numbers,
not the proof; the proof is the hand derivation J0 above. SymPy was used to re-derive (L) from
(NVE) independently and to confirm the coefficients `A = ez⁴+2z³+ez²`, `B = 3ez³+2z²−ez`, `C = z`.

---

## 3. G: the reduced NVE fixes no line for equal masses, every e ≠ 0

**Reducibility = rational solution.** All four exponent differences are integers. For a Fuchsian
second-order equation with integral exponent differences, the equation is reducible over `C(z)`
(equivalently its differential Galois group fixes a line) **iff** it has a rational solution, i.e.
a solution `X ∈ C(z)`. Indeed, if it is reducible then some solution has `X'/X = R ∈ C(z)`;
`R`'s poles are the singular points (residues = exponents, integers) and the zeros of the numerator
(positive-integer residues), the residue sum is `0`, and `R` has no polynomial part (`∞` exponents
`0, 2`), so `X = exp(∫R)` is a rational function. Conversely a rational solution spans a
1-dimensional invariant subspace. (This is Kovacic case 1.)

**The finite computation.** Every rational solution has the form

    X = z^a (z − r1)^b (z − r2)^c P(z) ,     a ∈ {0, 2},  b, c ∈ {0, −1},                (⋆)

with `P` a polynomial and `deg X = a + b + c + deg P ∈ {0, 2}` (the exponents at `∞`). This leaves
exactly six cases (program: `the_reducibility_search_is_exhaustive`):

    (a,b,c,ρ) ∈ { (0,0,0,0), (0,0,−1,0), (0,−1,0,0), (0,−1,−1,0), (0,−1,−1,2), (2,−1,−1,0) } ,

where `deg P = −ρ − (a+b+c)`. For each case the ansatz in (⋆) is substituted into (L); reducing the
powers of `r1` modulo `e r1² + 2 r1 + e = 0` in the field `Q(e)(r1)` gives an exact linear system in
the coefficients of `P`. The program builds all six systems (the exact, denominator-cleared
matrices are the data `MATS` in the program) and computes **every maximal minor** as an element
`α(e) + β(e) r1` of `Q(e)(r1)`. A minor vanishes at a real `e₀` iff `α(e₀) = β(e₀) = 0`. The
greatest common divisor of all these `α, β` is a nonzero constant times a power of `e` (the
program prints `e⁵`); hence the **only** real `e` at which every minor vanishes is `e = 0`.
Comparing with §1: a real singular point `r1` is non-real for `0 < e < 1`, so `α(e₀)=β(e₀)=0` is
the right vanishing test there.

**Conclusion.** For every `e ≠ 0` at least one maximal minor is nonzero, so every system has full
column rank, (L) has no rational solution, it is irreducible over `C(z)`, and the reduced NVE fixes
no line. **G holds for equal masses and every `e ≠ 0`** (program:
`the_reduced_nve_is_irreducible_for_equal_masses_at_e_nonzero`). At `e = 0` all minors vanish — and
the circular Lagrange orbit is known reducible — so G is genuinely false at `e = 0`, as it must be.

**Cross-checks.** The same computation, run outside the program on `c5-s2tail-C2`'s form `(E)` at
`e = 1/2` and at `e = 1/3, 2/5, 3/5`, gives full column rank for every one of the six systems (an
independent exact rank check, over `Q(√3)`, `Q(√2)`, `Q(√21)`, `Q` respectively, confirms
`rank = ncol` at `e = 1/2`). So the earlier sample-`e` conclusion of `c5-s2tail-C2` is confirmed and
now extended to all `e`.

**General masses (open).** For unequal masses the shape-mode Hessian eigenvalue depends on the mass
ratio, and the two in-plane shape modes can couple, so the reduced NVE is a genuine rank-4
Fuchsian **system** and is not derived here. G for general masses is the named sorry
`the_reduced_nve_is_irreducible_for_general_masses`.

---

## 4. M: the precise obstruction

**What Z is.** Let `Σ ⊂ M_{h,c} ∩ {gmin ≥ d}` be a candidate frontier (Q-C2). Its complex Zariski
closure `Z` is an `X`- and `X_L`-invariant complex hypersurface (`X` = flow, `X_L` = rotation) by
Theorem A + Lemma E of `c5-s2tail-C2`, of complex dimension 5, with a compact 5-real-dimensional
real part off collisions.

**M is a rigidity statement, not a checkable hypothesis.** Let `Λ` be the real Lagrange torus in
`M_{h,c}` (the elliptic homographic orbit, a single `X`- and `X_L`-orbit). Because `Z` is invariant
under the same group, `Z ∩ Λ` is a union of orbits; because `Λ` is a single orbit, `Z ∩ Λ` is either
`∅` or all of `Λ`. Hence, with `g` a local generator of the defining prime of `Z`:

    M   ⟺   Λ ⊆ Z   ⟺   g|_Λ ≡ 0 .

M is **not** one of the hypotheses of Q-C2. Q-C2 supplies `Z` only through: `Z` is `X`- and
`X_L`-invariant, height one, and its real part meets `{gmin ≥ d}` in a compact 5-dimensional
frontier. None of these mentions the Lagrange torus. M asserts, for **every** hypothetical
candidate `Z`, that `Z` happens to contain `Λ`; i.e. it is the universally quantified statement

    ∀ Z (X,X_L-invariant hypersurface with a compact floored frontier  ⟹  Λ ⊆ Z).

This is a rigidity statement about the (unknown) invariant hypersurfaces of the fibre. It is not
derivable from the definition of `Z`, and it is no easier than the classification route (`C3*` of
leaf `c5-s2tail-C3`), which is itself open. Two consequences, both honest:

* There is no example that refutes M and none that proves it. No invariant hypersurface of a
  rational regular fibre is known (so M cannot be refuted by exhibiting `Z` with `g|_Λ` a unit),
  and no argument forces `Λ ⊆ Z`.
* M is **strictly stronger in kind** than Q-C2: Q-C2 is a statement about the existence of a compact
  frontier; M is a statement about how *any* such frontier sits relative to one specific orbit.
  Q-C2 could be true while M is unprovable (if there is no candidate `Z`, M is vacuous but not
  proven), and R needs M for the hypothetical `Z`.

**Why this blocks the reduction, precisely.** Lemma F of `c5-s2tail-C2` gives a Galois-stable
hyperplane of the reduced NVE along **any** orbit contained in `Z` at a smooth point. So the
contradiction with G needs an orbit of `Z` whose NVE is irreducible. M is the device that names such
an orbit (the Lagrange orbit, whose NVE is now computable and, by §3, irreducible). Without M the
reduction produces no orbit: `Z` does contain its own orbits, but the Lagrange orbit is a specific
orbit and there is no reason it lies in `Z`.

**Sharpened residual (M′), and why it is not easier.** The reduction needs only *some* orbit of `Z`
with irreducible NVE. So the honest weakening is

    M′  every X- and X_L-invariant hypersurface Z of the fibre contains an orbit on which the
        reduced NVE is irreducible;

equivalently, `{x in M_{h,c} : the reduced NVE along orbit(x) is reducible}` has Zariski dimension
at most 4 (so it cannot contain a 5-dimensional frontier). §3 proves the Lagrange point lies in the
complement. M′ still requires knowing which non-homographic orbits have reducible NVE, which is an
integrability question for the planar three-body problem and is open. So neither M nor M′ is
tractable with the tools in this tree.

**The two routes to Q-C2.** (i) M + G (Galois), with G now done for equal masses and M open; or
(ii) the classification `C3*` (`c5-s2tail-C3`), open. M is the obstruction unique to (i); it is not
removable, and this leaf does not remove it.

---

## 5. The reduction R (M ∧ G ⟹ Q-C2)

*Hand argument; consumes M and G.*

Assume M and G. Let `Σ` be a candidate as in Q-C2 and `Z` its Zariski closure; by Theorem A and
Lemma E of `c5-s2tail-C2`, `Z` is an `X`- and `X_L`-invariant complex hypersurface. By M, `Z`
contains a complex Lagrange orbit `Γ`, smooth at a point. Lemma F of `c5-s2tail-C2` (the identity
`d(Xg) = X(dg) + (DX)^T dg` with `Xg = Kg`, checked exactly there) turns an invariant hypersurface
containing an orbit at a smooth point into a Galois-stable hyperplane of the reduced NVE along `Γ`.
But by G the reduced NVE along `Γ` (at the fibre's `e ≠ 0`) fixes no line. Contradiction. Hence no
such `Σ` exists: Q-C2 holds. The program's `the_reduction_R` records the implication and that it
consumes M and G; it is a named sorry (it is proved by hand, not in the program, and it rests on the
open M).

---

## 6. Sources, and whether they were read

* `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` — **read**. Source of
  Q-C2, the corrected statements, Lemma E, Lemma F, and the reduction R; its equation `(HZ)`/`(E)`
  and exponents are the ones confirmed here.
* `CORE-c5-s2tail.md` — **read**. Hard-core verdict on S2; names M, G, Q-C2 open, and records the
  `R(d,S1)`/Statement P pivot in §5.
* `b4-s2-tail-b4-algebraic-lagrange-meeting-galois.md` — **read**. Its rotating-frame `(NVE)` is
  right; its z-form exponents are wrong (they violate Fuchs, §1) and are corrected here.
* `b4-s2-tail-c2-m-and-g.md` (the previous attempt at this leaf) — **read**. Its equation and
  exponents are correct; its G is at sample `e`, here extended to all `e` (equal masses).
* `b4-s2-tail-b4-algebraic-statement-p-pivot.md` — **read**. The T2/T3 pivot; not used here.
* Meyer & Schmidt, *The stability of the Lagrange triangular point and a theorem of Arnold* —
  **quoted, not read**. The classical reference for the elliptic Lagrange variational equation.
  Nothing rests on it: (NVE) is derived and checked independently above.
* Kovacic, *An algorithm for solving second order linear homogeneous differential equations* —
  **from memory, not read**. The reducibility criterion (case 1) is restated explicitly in §3, so
  nothing rests on the reference alone.
* Bochnak–Coste–Roy, *Real Algebraic Geometry* — **quoted, not read**. J2.

---

## 7. Joins made by reading or by hand (not checked by any program)

* **J0** — the derivation of (NVE)/(L) from the full 6×6 linearisation in the basis `{a_a, ā_a}`,
  and the decoupling of the shape mode. Hand derivation; the numeric side-by-side of §2 is
  evidence, not the join.
* **J1** — reducing the ansatz (⋆) modulo `r1² = (−2r1−e)/e` in `Q(e)(r1)` gives the exact
  reducibility system whose data is `MATS`. Hand.
* **J2** — an independent-variable change (`t → z = e^{if}`) and a gauge change (`d → e^{iθ}d`)
  preserve reducibility, so irreducibility of (L) over `C(z)` is irreducibility of the reduced NVE
  along the orbit. Hand; standard.
* **J3** — Lemma E and Lemma F of `c5-s2tail-C2` (rotation saturation; invariant hypersurface ⇒
  Galois-stable hyperplane). Read from that file; consumed by R.
* **J4** — the reduction R itself (§5). Hand.
* **J5** — the vanishing test for a minor of the `Q(e)(r1)` matrix: a minor `α(e)+β(e)r1` vanishes
  at a real `e₀` iff `α(e₀)=β(e₀)=0` (because `r1` is non-real for `0<e<1`). Hand; elementary.

---

## 8. Status, sorries, and what blocks the parent

**Status: reduced.** G is discharged for equal masses (every `e ≠ 0`). Q-C2 is cut down to M, which
is open; general-mass G is open; J0–J5 are hand joins. Nothing is closed strictly.

**Sorries (named in the program; `--sorries` lists seven).**

* `the_reduced_nve_derivation` (**J0**).
* `the_ansatz_reduction_is_the_reducibility_system` (**J1**).
* `reducibility_is_preserved_by_the_change_of_variable` (**J2**).
* `the_reduced_nve_is_irreducible_for_general_masses` (**G**, general masses; open).
* `the_invariant_hypersurface_meets_the_lagrange_orbit` (**M**; open).
* `no_invariant_height_one_prime_on_a_rational_fibre` (**Q-C2**; open core).
* `the_reduction_R` (rests on M).

**Proved (no sorry).**

* `the_indicial_polynomials_are_exact` — the Fuchsian data of §1.
* `the_reducibility_search_is_exhaustive` — the six cases of §3.
* `the_common_divisor_of_all_minors_is_a_power_of_e` — `gcd = e⁵`.
* `the_reduced_nve_is_irreducible_for_equal_masses_at_e_nonzero` — **G**, equal masses, all `e ≠ 0`.

**What blocks the parent.** M (§4): a universally quantified rigidity statement about the unknown
invariant hypersurfaces, no easier than the classification route `C3*`. The genuine new step this
leaf supplies is G: the reduction now needs M alone (for equal masses). The next step for the parent
is to decide M by one of: a rigidity theorem on invariant hypersurfaces; or the classification
`C3*`; or the sharpened M′ with a bound on the reducible-NVE locus.

**Checks run (in the worktree `worktrees/leaf-b-leaves`).**

```text
uv run ruff check three_bodies/leaves/b4-s2-tail-c2-m-and-g.chem.py        -> All checks passed!
uv run ruff format --check three_bodies/leaves/b4-s2-tail-c2-m-and-g.chem.py -> already formatted
uv run chemlean three_bodies/leaves/b4-s2-tail-c2-m-and-g.chem.py
    -> common divisor of all minors (monic) : {5: Fraction(1, 1)}
    -> six reducibility systems, combined minors : 245
    -> not finished (11 theorems; resting 7 on sorry)
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-c2-m-and-g.chem.py
    -> lists the seven sorries above (J0, J1, J2, general-mass G, M, Q-C2, R)
```

No other file was edited; no `h-*`/`r3-*`/`h4-*`/`CORE-H-*` file was touched; nothing was committed.
This leaf depends on no H-subtree result; there is no H interface to state.
