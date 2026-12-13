# b4-s2-tail-b4-algebraic-c3rot: C3-rot, no shifting algebraic integral on a fibre

Serves group s2-tail, node S2, core c5, residual `s2-tail-r51`. Program:
[b4-s2-tail-b4-algebraic-c3rot.chem.py](b4-s2-tail-b4-algebraic-c3rot.chem.py)
(`uv run chemlean`: 13 theorems, runs; `--sorries` lists 5 named joins and the one open input).

## Status

**reduced.** C3-rot is proved equivalent, by hand and exactly, to a per-fibre integrability
statement (Theorem E: *every rational first integral on a regular negative planar fibre is
rotation invariant*, called **L1-rot**). L1-rot is implied by **L1-fibre** = "no nonconstant rational
first integral on the fibre" (Q2 of `c4-t3-s2-l1`), which is open. So C3-rot holds on every fibre
with L1-fibre — in particular the **generic** fibre, on Bruns / Julliard-Tosel (quoted) — and on
every fibre off a countable union of proper Q-closed sets. It is **not** unconditionally closed.

The two things proved outright here:

* **Proposition Z.** A flow-invariant irreducible algebraic hypersurface of M that is not rotation
  invariant produces a nonconstant rational first integral of weight `D != 0` on M (the `sigma_Z`
  construction). This is the "algebraic stratification" of the task: it converts the geometric
  obstruction into an algebraic integral, with no dynamical input.
* **Theorem F.** If M has only finitely many flow-invariant algebraic hypersurfaces, then every one
  is rotation invariant (the SO(2)-orbit argument). So finiteness gives C3-rot, via Jouanolou-Hrushovski.

No step of the proof is a `sorry`. The single open input (L1-rot / L1-fibre) is named and is **not**
a step of any proof here; it is the residual of the core.

## Joins made by reading (no program checks them)

* **J-W (Lemma W).** The rotation Fourier projection of a rational function on M is rational, and
  `[X, R_alpha] = 0`, so a first integral splits into weight components, each a first integral.
  Standard; the program checks the underlying `[X, R_alpha] = 0` at exact rational data (R1, R2).
* **J-Z (Proposition Z).** `sigma_Z` is a rational first integral of weight `-D`. Hand proof below;
  the program checks one instance exactly (T2, the isotropic-oscillator toy).
* **J-E.** The equivalence of C3-rot with the cohomological statement "open V in N, k >= 1,
  semialgebraic u with `X_N u = -i k Omega u`" is the Proposition of
  [c5-s2tail-C3](c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md) section 5. Hand.
* **J-R.** Lemma RR (rotational recurrence): a closed forward-invariant Z meets a rotationally
  recurrent orbit in whole rotation circles (C3 leaf, section 6). Hand.
* **J-S.** Bruns / Julliard-Tosel: no nonconstant rational first integral on the generic fibre
  (`c4-t3-s2-l1`, **abstract only read**; the proof was not read). Rests on a quoted theorem.
* **J1.** Jouanolou-Hrushovski finiteness (Bell-Moosa-Topaz Corollary 1.2, **statement read** via
  `c4-t3-s2-l2` J1). Used only in Corollary 1; Theorem F needs no source.

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| Julliard-Tosel, *Bruns' theorem: the proof and some generalizations*, CMDA 76 (2000) | L1 on the generic fibre (J-S) | **abstract only**, quoted |
| Bell, Moosa, Topaz, *Invariant hypersurfaces*, arXiv:1812.08346 | finiteness (J1) | **statement read** (via `c4-t3-s2-l2`) |
| Chazy (1922), final motions | continuous C3-rot is false on escape | **not read**, quoted; only the remark rests on it |
| [c5-s2tail-C3](c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md) | setting, sections 1, 5, 6 | **read** |
| [c4-t3-s2-l1](c4-t3-s2-l1-lifted-bruns-no-rational-integral.md), [c4-t3-s2-l2](c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md) | the Bruns/JH layer, the SO(2) argument | **read** |
| [c5-s2tail-C4](c5-s2tail-C4-class-K-certificates-force-a-classical-family.md), [c5-s2tail-C5](c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md) | how C3 is used | read by grep |

Nothing below rests on a source that was only quoted, except the two lines of J-S (marked) and the
Chazy remark (marked, and not used).

## 1. Setting

Planar, `G = 1`, masses `m_a > 0`, extended coordinates `(q, v, rho_ab = 1/r_ab)`: the field `X` is
polynomial and the true phase space is `{rho_ab^2 |q_ab|^2 = 1, rho > 0}` (C3 leaf, checked in C2).
The **fibre** is `M = M_{h,c} = {E = h, L = c}`, `(h, c)` a regular value, `h < 0`: dimension 6,
irreducible (C3 leaf; `c4-t3-s2-l1` Proposition 4). Regular values exclude the relative equilibria.

`SO(2)` acts on M by `R_alpha (q, v) = (Rot_alpha q, Rot_alpha v)`, freely; the quotient `N = M/SO(2)`
has dimension 5. Write `phi = arg(q_12)`, so `R_alpha` sends `phi -> phi + alpha`, and
`Omega := rho_12^2 (q_12 x v_12) = d phi / dt` (the angular velocity of the pair `{1,2}`). `Omega` is
a weight-0 polynomial, hence a function on N (checked exactly: T, R2).

**C3-rot.** On every regular negative planar fibre M, every irreducible flow-invariant real algebraic
hypersurface `Z` of M (dimension 5) is rotation invariant.

**Reformulation (C3 section 5, J-E).** C3-rot holds on M iff there are no open `V` in N, integer
`k >= 1` and semialgebraic `u: V -> S^1` with `X_N u = -i k Omega u`.

## 2. Weights (Lemma W, J-W)

For a rational function `f` on M, its **weight-j part** is
`f_j(p) = (2 pi)^-1 int_0^{2 pi} f(R_theta p) e^{-i j theta} d theta`, a rational function of p
(the integrand is rational in p and trigonometric in `theta`), and `f = sum_j f_j` (finitely many
nonzero). Since `R_alpha` is an automorphism and `[X, R_alpha] = 0` (the field is rotation
equivariant, checked in R1), we get `X f_j = (X f)_j`. So a first integral `X f = 0` has `X f_j = 0`
for every j: **the weight components of a first integral are first integrals.** `f` is rotation
invariant (a function on N) iff `f = f_0`.

## 3. Proposition Z: an invariant hypersurface gives a weight-k rational integral

**Proposition Z (J-Z).** Let `Z` be an irreducible flow-invariant algebraic hypersurface of M that is
not rotation invariant. Then M carries a nonconstant rational first integral `sigma_Z` of weight
`-D`, `D >= 1`.

*Proof.* Let `g` generate the ideal of `Z` inside the ideal of M. For `p` in M put
`W_p = {theta in R/2 pi Z : R_theta p in Z}`, finite (Z is a proper algebraic subset). The function
`theta -> g(R_theta p)` is a trigonometric polynomial; writing `w = e^{i theta}`, it is `P_p(w)` for
a Laurent polynomial whose coefficients are polynomials in p. Clearing the negative powers gives a
polynomial `P_p(w) in C[p][w]` of some degree `D`, constant generically, with the elements of `W_p`
(counted with multiplicity) its roots on `|w| = 1`. Define
`sigma_Z(p) = prod_{theta in W_p} e^{i theta} = (-1)^D c_0(P_p) / c_D(P_p)`, a ratio of two
polynomials in p: **rational**. Under `p -> R_alpha p` we have `W_{R_alpha p} = W_p - alpha`, so
`sigma_Z(R_alpha p) = e^{-i D alpha} sigma_Z(p)`: **weight `-D`**. Since Z is invariant,
`phi_t R_theta = R_theta phi_t`, so `W_{phi_t p} = W_p` and `sigma_Z(phi_t p) = sigma_Z(p)`:
**a first integral**. It is nonconstant because a constant has weight 0, and `D >= 1` because Z is
nonempty. QED

**Converse.** If `G` is a nonconstant rational first integral with a nonzero weight component `G_k`
(`k != 0`), then a generic irreducible component of a level set `{G_k = c}` is an invariant algebraic
hypersurface of dimension 5, and it is not rotation invariant (its image under `R_alpha` is
`{G_k = e^{-i k alpha} c} != {G_k = c}` for `alpha` with `e^{i k alpha} != 1`). So a weight-k first
integral gives back a non-rotation-invariant hypersurface.

## 4. Theorem E: the equivalence

**Theorem E.** For a regular negative planar fibre M, the following are equivalent.

* (a) C3-rot holds on M.
* (b) M has no nonconstant non-rotation-invariant rational first integral.
* (c) M has no nonconstant rational first integral of weight `k != 0`.
* (d) There are no open `V` in N, `k >= 1`, semialgebraic `u: V -> S^1` with `X_N u = -i k Omega u`.

*Proof.* (b) implies (a): contrapositive is Proposition Z. (a) implies (b): if `G` is nonconstant and
not rotation invariant, some weight component `G_k` (`k != 0`) is nonzero, and the converse above
gives a non-rotation-invariant invariant hypersurface, so C3-rot fails. (b) iff (c): Lemma W shows a
first integral is non-rotation-invariant iff one of its weight components has `k != 0`. (a) iff (d):
the Proposition of C3 section 5 (J-E). QED

So C3-rot is exactly the statement: **every rational first integral on a regular negative planar
fibre is rotation invariant (L1-rot).** In particular it is *not* harder than L1-fibre; L1-fibre
implies it. The whole content of the task is now an algebraic-integrability statement about one
fibre, with no dynamics left.

## 5. Theorem F: finiteness gives C3-rot

Let `I(M)` be the set of irreducible flow-invariant algebraic hypersurfaces of M.

**Theorem F.** If `I(M)` is finite, then C3-rot holds on M.

*Proof.* `SO(2)` acts on M; `R_alpha` is an algebraic automorphism with `R_alpha X = X R_alpha`, so it
permutes `I(M)`. For a fixed `Z` in `I(M)`, the orbit `{R_alpha Z : alpha in SO(2)}` is a subset of the
finite `I(M)`, hence finite; its cardinality is the index `[SO(2) : Stab(Z)]`. The stabiliser is a
closed subgroup. A finite-index subgroup of the connected divisible group `SO(2) = R/2 pi Z` is the
whole group (its only finite quotient is trivial). So `Stab(Z) = SO(2)` and `Z` is rotation
invariant. QED

**Corollary 1 (L1-fibre).** If M has no nonconstant rational first integral, then `I(M)` is finite by
Jouanolou-Hrushovski (J1), and C3-rot holds on M.

**Corollary 2 (generic fibre).** L1 holds on the generic fibre by Bruns / Julliard-Tosel (J-S), so
C3-rot holds on the generic fibre, and on every fibre outside the countable union `union_d Z_d` of
proper Q-closed sets of `c4-t3-s2-l1` section 7.

**Residual (open).** Whether every *rational* level satisfies L1-fibre is Q2 / L1-fibre of
`c4-t3-s2-l1`, open. Equivalently by Theorem E, whether L1-rot holds at every rational level is open.
This is the one input of the reduced statement. It is a per-fibre Bruns problem, and it is not
implied by the classical Bruns theorem (which bounds the whole phase space, not one fibre).

## 6. Why algebraicity is essential

The **continuous** version of C3-rot is false. On the open set of hyperbolic-escape states (Chazy,
not read, quoted) the asymptotic direction of escape is a continuous flow-invariant function that
shifts under rotation; it has weight `k != 0` and solves the cohomological equation (d) on that open
set. So a proof cannot use recurrence alone: the escape set is open, not measure zero, and carries a
genuine continuous solution.

Lemma RR (J-R) locates the obstruction precisely. If `Z` is a non-rotation-invariant invariant
algebraic hypersurface, put `C = {p in M : SO(2) p in Z}`, a rotation-invariant invariant algebraic
subvariety of dimension `<= 4` (`C` proper in the irreducible `Z`). For `p` in `Z \ C` the rotation
circle is not inside `Z`, so by Lemma RR `p` is **not** rotationally recurrent. Thus `Z \ C` carries
no rotationally recurrent point and lives entirely in the escape-type exceptional set. Algebraicity is
used exactly here: Proposition Z builds `sigma_Z` as an algebraic object defined across all of `Z`
(including `Z \ C` and its closure), so the continuous escape integral is replaced by a rational one,
and the problem becomes the algebraic statement L1-rot. That is the "algebraic stratification that
excludes the escape-type exceptional set": first `C` (rotation-invariant part), then `Z \ C` (no
recurrent points), with `sigma_Z` algebraic over the whole of `Z`.

## 7. If a solution exists (the refutation path, not taken)

Suppose some fibre M realises (c)-(d): an open `V` in N, `k >= 1`, semialgebraic `u`, weight `k`. Then
`s = e^{i k phi} u` is a semialgebraic flow-invariant weight-k function on `pi^{-1}(V)`; its level set
`{s = 1}` has Zariski closure `Z`, a non-rotation-invariant invariant algebraic hypersurface
(C3 section 5), and `sigma_Z` is a weight-k rational first integral. If this happened, the revisions
would be:

* **C3\*.** Its C3-rot half would be false. C3\* would be replaced by C3\*-inv (the rotation-invariant
  classification) together with a description of the exceptional fibres `M_{h,c}` that carry a
  weight-k integral; these would be a countable union of proper Q-closed conditions on `(h, c)`.
* **Class K.** The class-K barrier of `c5-s2tail-C4` ("semialgebraic certificates decide exactly the
  homographic starts, under C3\*") would enlarge: semialgebraic certificates would also decide every
  start on an exceptional fibre, so K would gain the weight-k semialgebraic invariants.
* **Statement P.** The pivot `R(d, S1) ∩ Q^8 ⊆ H` would exclude the exceptional fibres; the
  non-homographic rational start `x0` of `c5-s2tail-C5` could then admit a weight-k semialgebraic
  certificate, and the impossibility half of P would be weakened accordingly.

No such `u`, and no exceptional fibre, is known; Theorem E shows it would be a genuine algebraic
integrability of the three-body fibre. Nothing here constructs one, so the branch is not taken.

## 8. The program and the checks

`uv run chemlean ...b4-algebraic-c3rot.chem.py` runs and prints

```
C3-rot equivalence: rotation acts (R1,R2); toy C3-rot fails (T1,T2) and holds (T3).
```

and ends `not finished (13 theorems; resting 6 on sorry)`. `--sorries` lists exactly five named
joins plus the one open input, and no unshown step of the proof. The exact checks:

* **R1.** `acc(R_alpha q) = R_alpha acc(q)`, masses `(2,3,5)`, `q = (0,0),(3,0),(0,4)` (distances
  3, 4, 5), `(cos, sin) = (3/5, 4/5)`. This is `[X, R_alpha] = 0`, which makes weights well defined.
* **R2.** `q_12 x v_12` and `|q_12|^2` are rotation invariant, so `Omega` is a function on N.
* **T1.** Toy, isotropic planar oscillator (`x' = u, y' = w, u' = -x, w' = -y`): `E_x = x^2 + u^2` is a
  first integral whose curve is not rotation invariant, and `g = (x+iy)^2 + (u+iw)^2` is a nonconstant
  weight-2 rational first integral (`g' = 0` identically). The toy "C3-rot" **fails**, as the
  equivalence predicts.
* **T2.** The `sigma_Z` construction on the toy energy curve: with `A = x^2+u^2`, `B = y^2+w^2`,
  `C = xy+uw`, the roots' product is `((A-B)/4 - iC/2) / ((A-B)/4 + iC/2) = conj(g)/g`, rational,
  nonconstant, weight `-4`. This is Proposition Z in one exact instance.
* **T3.** Toy, uniform rotation (`z' = i z`): every orbit is a circle, so every invariant is a function
  of `|z|^2`; the rotation generator `Y = -y d/dx + x d/dy` has kernel dimension 1 on even-degree
  monomials and 0 on odd-degree ones (exact rank). No weight-k `(k != 0)` integral; the toy "C3-rot"
  **holds**. T1/T2 versus T3 are the two sides of Theorem E.

The grid/toy checks are exact rational samples that confirm the algebra of the hand proofs; the
general statements are the hand arguments of sections 2 to 5. No float is used.

## 9. Where each claim stands

| Claim | Status | Rests on |
| --- | --- | --- |
| Lemma W (weight decomposition) | proved (hand) | J-W |
| Proposition Z (`sigma_Z` weight-k rational integral) | proved (hand) | J-Z; T2 checks one case |
| Converse (weight-k integral gives hypersurface) | proved (hand) | level-set construction |
| Theorem E (fourfold equivalence) | proved (hand) | Prop Z, W, J-E |
| Theorem F (finiteness gives C3-rot) | proved (hand) | SO(2) argument |
| Corollary 1 (L1-fibre gives C3-rot) | proved-conditional | J1 (JH) |
| Corollary 2 (generic fibre) | proved-conditional | J-S (Bruns/JT, quoted) |
| Algebraicity essential; escape set | remark (hand) | J-R, Chazy (quoted) |
| **L1-rot / L1-fibre** (the residual) | **open** | Q2 of `c4-t3-s2-l1` |
| **C3-rot** | **reduced** | Theorem E; open exactly as L1-rot |

**Verdict.** C3-rot is reduced to L1-rot, a per-fibre algebraic-integrability statement, and is proved
on the generic fibre and off a countable union of proper Q-closed sets. It is not unconditionally
closed, and the residual is open. The task's requested content is delivered: the equivalence is
proved, `sigma_Z` is the "algebraic stratification", rotational recurrence (Lemma RR) is placed, and
the refutation path is stated. No node is closed; no other file was edited; nothing was committed.
