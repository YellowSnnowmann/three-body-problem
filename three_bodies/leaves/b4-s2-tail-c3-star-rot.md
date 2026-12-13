# b4-s2-tail-c3-star-rot (second pass): C3-rot by the arithmetic of rotation numbers

Serves group **s2-tail**, node **S2**, core **c5**, residual **`s2-tail-r51`**. Program:
[b4-s2-tail-c3-star-rot.chem.py](b4-s2-tail-c3-star-rot.chem.py)
(`uv run chemlean`: 22 theorems, runs and prints one line; `--sorries` lists the ten named sorries
below). This is the **second pass** of this leaf. It **supersedes the first pass of this id and
`b4-s2-tail-b4-algebraic-c3rot`**, and it does **not** repeat their reduction.

The first pass reduced C3-rot to **L1-rot** ("every nonconstant rational first integral on a
regular negative planar fibre is rotation invariant" = a per-fibre Bruns problem, open) and added a
sufficient condition (its Theorem B: *if the relative periodic orbits of irrational rotation number
are Zariski dense in the fibre, C3-rot holds*). The second pass keeps that equivalence as a
**cited** step (not re-proved), and attacks the lemma from a different side: the **exact arithmetic
of the rotation numbers of relative periodic orbits**. It recovers the first pass's Theorem B as a
special case, adds a second, parametric sufficient condition (Theorem B2, **variation** of the
rotation number instead of density), and isolates a single obstruction (the **torsion regime**).

## Status

**reduced.** C3-rot is not closed. The change of the second pass: the failure of C3-rot is now
localised to one precise regime (the *torsion regime* of section 5), and a second, different
sufficient condition (Theorem B2) is added. Two routes to C3-rot are named and independent:

* the first pass's **L1-rot** (per-fibre Bruns; open), kept and cited;
* the second pass's **ND** (rotation-number non-degeneracy of the reduced flow `X_N`; open).

Proved outright here, with no open input:

* **Lemma Q** and **Lemma Q2** (quantization): a weight-`k` first integral forces every relative
  periodic orbit it does not vanish on to have rotation number `2 pi p / q` with `q | k`; so the
  consistent rotation numbers form the **finite subgroup** `2 pi (1/k) Z`.
* **Theorem B2** (rotation-number family criterion, section 4): a faithful continuous family of
  relative periodic orbits covering an open set, with a rotation number that is continuous and **not
  locally constant**, forbids every weight `k >= 1`. Theorem JC below generalises the first pass's
  Theorem B; B2 is its practical criterion.
* **Theorem JC** (the obstruction, section 5): if for every finite subgroup `Gamma` of `R / 2 pi Z`
  and every proper algebraic subset `P` of `M` some relative periodic orbit is outside `P` with
  rotation number outside `Gamma`, then C3-rot holds. Its negation is the **torsion regime**:
  rotation numbers pinned inside one `2 pi (1/Q) Z`.
* two exact models. The linear resonance model shows the statement is arithmetic (minimal invariant
  weight `p + q`). The escape model, **strengthened**: it has a smooth solution but no polynomial
  *and no rational* invariant, so algebraicity is essential.

## What is new, and why it is not the same reduction

The first pass converts C3-rot into an **integrability** statement about one fibre (no weight-`k`
rational first integral) and stops there; the residual is a Bruns-type problem with no dynamics.
The second pass does not go through integrability at all. It asks instead what a *single* integral
forces on the **rotation numbers** of the reduced flow, and gets:

* the force is an **arithmetic** one (`q | k`, Lemma Q2), and it lands in a **finite** set;
* hence any **variation** of the rotation number kills the integral (Theorem B2, Theorem JC);
* hence the only way C3-rot can fail is the **torsion regime** (all rotation numbers in one finite
  subgroup), which is the analogue, in the reduced flow, of a rational frequency ratio.

This uses the rationals and the Zariski structure (the arithmetic of `q | k`, the Zariski density
and irreducibility of `M`), exactly as the group's rational-arithmetic pivot asks, and it is a route
that does not pass through the per-fibre Bruns problem.

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| [c5-s2tail-C3](c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md) | setting, section 5 (the `u`-form), section 6 (Lemma RR), the escape-set remark | **read in full** (this pass) |
| [CORE-c5-s2tail](CORE-c5-s2tail.md) | the three open pieces, the pivot | **read in full** (this pass) |
| [b4-s2-tail-b4-algebraic-c3rot](b4-s2-tail-b4-algebraic-c3rot.md) | Theorem E (the equivalence, cited as J-EJZ), Proposition Z | **read in full** (this pass) |
| [c4-t3-s2-l1](c4-t3-s2-l1-lifted-bruns-no-rational-integral.md) | L1-fibre / the generic-fibre theorem (J-S), the `Z_d` union | **read** (this pass) |
| [c4-t3-s2-l2](c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md) | Jouanolou-Hrushovski finiteness (J-H) | **read** (via c3rot leaf) |
| Julliard-Tosel, *Bruns' theorem*, CMDA 76 (2000) | L1 on the generic fibre (J-S) | **abstract only**, quoted |
| Bell, Moosa, Topaz, arXiv:1812.08346 | finiteness (J-H) | **statement read** |
| Chazy (1922), final motions | the continuous C3-rot is false on the escape set | **not read**, quoted; used only as a remark |

Nothing below rests on a source that was only quoted, except the two `sorry` lines J-S and J-H and
the Chazy remark (marked, and not used).

## 1. Setting and the statement

Planar, `G = 1`, masses `m_a > 0`, extended coordinates `(q, v, rho_ab = 1/r_ab)`: the field `X` is
polynomial and the true phase space is `{rho_ab^2 |q_ab|^2 = 1, rho > 0}` (c5-s2tail-C3, checked in
C2). The **fibre** is `M = M_{h,c} = {E = h, L = c}`, `(h, c)` a regular value, `h < 0`: dimension 6,
irreducible (c5-s2tail-C3 section 1; c4-t3-s2-l1 Proposition 4). `SO(2)` acts freely by
`R_alpha (q, v) = (Rot_alpha q, Rot_alpha v)`; the reduced level `N = M / SO(2)` has dimension 5.
`phi = arg(q_12)`, `Omega = rho_12^2 (q_12 x v_12) = d phi / dt`, a weight-0 polynomial on `M`, hence
a function on `N` (exact check R2).

**C3-rot.** On every regular negative planar fibre `M`, every flow-invariant irreducible real
algebraic hypersurface of `M` is rotation invariant.

A **weight-`k`** function on `M` is one with `s(R_alpha p) = e^{i k alpha} s(p)`. A **relative
periodic orbit** (RPO) is a point `p` and `tau > 0` with `phi_tau p = R_beta p`; its **rotation
number** is `beta = int_0^tau Omega dt`, taken mod `2 pi`.

**The equivalence used (J-EJZ, cited, not re-proved).** C3-rot holds on `M` iff `M` has no
nonconstant rational first integral of weight `k != 0`. This is the chain of
[b4-s2-tail-b4-algebraic-c3rot](b4-s2-tail-b4-algebraic-c3rot.md) Theorem E (Proposition Z, the
weight decomposition, and the `u`-form of c5-s2tail-C3 section 5). It is hand-proved there and read
here. The second pass takes it as given and does **not** re-derive it; the new content is sections
3 to 5.

## 2. Weights (J-W)

For a rational `f` on `M`, its weight-`j` part `f_j(p) = (2 pi)^-1 int_0^{2 pi} f(R_theta p)
e^{-i j theta} d theta` is rational in `p`, and `f = sum_j f_j`. Since `[X, R_alpha] = 0` (R1),
`X f_j = (X f)_j`: the weight parts of a first integral are first integrals (J-W, hand, cited from
the same two leaves).

## 3. Lemma Q and Lemma Q2: the force of one integral on one RPO

**Lemma Q (quantization).** Let `g` be a rational first integral of weight `k != 0`, and let `p`
lie on an RPO with rotation number `beta`. If `g(p) != 0` then `k beta in 2 pi Z`.

*Proof.* `g(phi_tau p) = g(p)` (a first integral), and `g(R_beta p) = e^{i k beta} g(p)` (weight
`k`). Since `phi_tau p = R_beta p`, the two left sides are equal, so `(e^{i k beta} - 1) g(p) = 0`;
with `g(p) != 0`, `e^{i k beta} = 1`. QED

**Lemma Q2 (denominator).** With `beta = 2 pi p_0 / q`, `p_0, q` coprime, `q >= 1`: `k beta in
2 pi Z` iff `q | k`.

*Proof.* `k beta = 2 pi k p_0 / q in 2 pi Z` iff `q | k p_0`; with `gcd(p_0, q) = 1` this holds iff
`q | k`. QED (exact: check Q).

**Consequence (the finite set).** A weight-`k` integral that does not vanish on an RPO forces its
rotation number into the **finite subgroup** `2 pi (1/k) Z = {2 pi j / k : j = 0..k-1}` of
`R / 2 pi Z`, of order `k` (exact: check QG). An irrational rotation number is in no such subgroup
for any `k >= 1`; a rational `2 pi p_0 / q` enters `2 pi (1/k) Z` exactly when `q | k`. So the set
of rotation numbers *permitted* by weight `k` is finite, and it shrinks the more we ask of it.

## 4. Theorem B2: a moving rotation number forbids every weight

**Theorem B2.** Let `(O_s)_{s in S}` be a family of RPO of `X_N`, `S` connected, such that
(i) `s -> beta(s)` is continuous and **not locally constant**;
(ii) the family is **faithful**: for every proper algebraic subset `P` of `M`, the set of `s` with
`O_s` not contained in `P` has nonempty interior (this holds, for instance, if the orbits cover a
nonempty open set of `M` and `s -> O_s` is continuous);
then C3-rot holds on `M`.

*Proof.* Suppose a nonconstant rational first integral `g` of weight `k != 0` exists. Put
`P = {g = 0} union {poles of g}`, a proper algebraic subset of the irreducible `M`. By (ii) there is
a nonempty open set `I` of parameters with `O_s` not contained in `P`. For `s in I`, `O_s` has a
point `p` with `g(p)` defined, finite and nonzero, so by Lemma Q2 the rotation number `beta(s)` lies
in the finite subgroup `2 pi (1/k) Z`. A continuous function into a finite set is locally constant,
so `beta` is locally constant on `I`, hence constant on `I`, and (being continuous into a finite
set) locally constant along `S`; that contradicts (i). QED

**Why this generalises the first pass's Theorem B.** That theorem needed the *irrational*-rotation
RPO to be **Zariski dense**. It is the special case of Theorem JC with any finite `Gamma` (whose
elements are rational multiples of `2 pi`): a Zariski-dense set of orbits is not contained in the
proper algebraic `P`, so one of them is outside `P`, and its irrational rotation number is outside
`Gamma`. Theorem B2 is the **practical criterion** for JC's hypothesis: it asks only for
**variation** of the rotation number along a family, not for density. If `beta` were constant on the
whole family (e.g. a torsion regime), B2 would not apply -- and that is exactly the difficulty.

## 5. Theorem JC: the obstruction, and the torsion regime

**Theorem JC.** Suppose that for **every** finite subgroup `Gamma` of `R / 2 pi Z` and **every**
proper algebraic subset `P` of `M` there is an RPO `O` with `O` not contained in `P` and rotation
number not in `Gamma`. Then C3-rot holds on `M`.

*Proof.* Suppose a nonconstant rational first integral `g` of weight `k != 0` exists (J-EJZ). Take
`Gamma = 2 pi (1/k) Z` (finite) and `P = {g = 0} union {poles of g}` (proper algebraic, as `M` is
irreducible and `g` is nonconstant and not identically infinite). By hypothesis there is an RPO `O`
with `O` not contained in `P` and `beta(O)` not in `Gamma`. `O` not contained in `P` gives a point
`p` of `O` where `g` is defined, finite and nonzero, so Lemma Q2 gives `beta(O) in 2 pi (1/k) Z =
Gamma` -- contradicting `beta(O)` not in `Gamma`. So no such `g` exists, and C3-rot holds (J-EJZ).
QED

**Theorem B2 satisfies JC's hypothesis.** If a family as in Theorem B2 exists, then for every
finite `Gamma` and every proper `P`: faithfulness puts `O_s` outside `P` on a nonempty open set of
`s`; on that set, `beta(s)` avoids the finite set `Gamma` somewhere (a continuous map into a finite
set is locally constant, so if `beta` lay in `Gamma` throughout an open set it would be locally
constant there, contradicting (i)); that `s` is the required orbit. (Hand; the case `Gamma` infinite
is not needed, since only finite subgroups `2 pi (1/k) Z` occur.)

**The torsion regime (the precise obstruction).** By Theorem JC, C3-rot can fail **only** in the
situation where there is a finite subgroup `Gamma_0 = 2 pi (1/Q) Z` and a proper algebraic set `P_0`
such that *every* RPO outside `P_0` has rotation number in `Gamma_0`. That is: the rotation numbers
are **pinned** to one finite subgroup away from a thin algebraic set, i.e. the reduced flow behaves
like a rational-frequency (resonant, "torsion") system along its returns. This is exactly the
regime of the linear resonance model of section 6, where the allowed weight is a multiple of the
common denominator (minimal weight `p + q`). If instead the rotation numbers are not contained in
any single finite subgroup after deleting any proper algebraic set (the hypothesis of Theorem JC),
then **no** weight works, at any `k`: the intersection of the subgroups `(1/q) Z` over unbounded
denominators is `{0}` (exact: check UD).

**Consequences for the refutation path.** To refute C3-rot one now needs only the **torsion
regime**: a fibre whose RPO rotation numbers (off some thin algebraic set) lie in one finite
subgroup `2 pi (1/Q) Z`, together with a weight-`k` integral for some `k` a multiple of `Q`. So the
search for a counterexample is over **one** integer (`k = Q`, its multiples) instead of all `k`.
Conversely, the honest residual **ND** is: on a prescribed regular negative planar fibre, does the
reduced flow `X_N` have an RPO family as in Theorem B2? Theorem JC is a *different* open problem
from the first pass's L1-rot; neither implies the other, and each is a genuine route.

## 6. The two models

**Linear resonance model (arithmetic).** `C^2`, `z_j' = i w_j z_j`, `SO(2)`: `z_j -> e^{i a} z_j`. A
monomial `z_1^{A_1} conj(z_1)^{B_1} z_2^{A_2} conj(z_2)^{B_2}` is invariant iff
`(A_1 - B_1) w_1 + (A_2 - B_2) w_2 = 0`, and has weight `(A_1 + B_1) + (A_2 + B_2)`. With
`(w_1, w_2) = (p, q)` coprime the nonzero integer relations are `(u_1, u_2) = m (q, -p)`, so the
**minimal nonzero weight is `p + q`**, with witness `z_1^q conj(z_2)^p` (exact: M1a). Thus the
model "C3-rot" **fails** and its allowed weight is a multiple of the common denominator `q` (here
`k = p + q` is one such multiple): the exact arithmetic of `q | k` (Lemma Q2) is visible. If
`w_1 / w_2` is irrational, `1` and `w_1/w_2` are `Q`-independent, the only invariant is weight 0, and
the model "C3-rot" holds. The model is not a three-body fibre; it is the cleanest exhibit of the
torsion/resonance mechanism the obstruction is about.

**Escape model (algebraicity is essential, strengthened).** `N = R`, flow `z' = 1`, `Omega(z) = z`.
The equation `X_N u = -i k Omega u` reads `u'(z) = -i k z u(z)`, whose smooth solution is
`u = exp(-i k z^2 / 2)`, of modulus one. So the **continuous** version of C3-rot is false here.
There is **no polynomial** `u` (M2a, exact rank) and, new here, **no rational** `u = P/Q`: the
identity `P' Q - P Q' = -i k z P Q` has left degree at most `deg P + deg Q - 1` against right degree
`deg P + deg Q + 1`, impossible (M2c, exact degree bound and samples). And
`exp(-i k z^2/2)` is not algebraic (an algebraic function has polynomial growth; `exp` of a
quadratic has an essential singularity at infinity; hand). So **algebraicity** is what makes the
statement true, exactly as c5-s2tail-C3 section 6 says. Lemma Q is vacuous here (no closed orbit,
M2b): that is why the smooth obstruction is invisible and only algebraicity bites.

## 7. Joins made by reading, and the sorries

Ten named sorries, exactly those `--sorries` lists. Each is a step that chemlean does not check.

* **J-W** (`weight_decomposition_of_a_rational_function`). The Fourier projection is rational and
  commutes with the field; weight parts of a first integral are first integrals. Hand, section 2.
* **J-EJZ** (`C3_rot_iff_no_weight_k_integral`). The equivalence C3-rot iff no weight-`k` rational
  integral, hand-proved in `b4-s2-tail-b4-algebraic-c3rot` Theorem E and c5-s2tail-C3 section 5,
  **read there and cited, not re-proved**.
* **J-Q** (`lemma_Q_quantization_of_a_relative_periodic_orbit`). Lemma Q, one line, section 3.
* **JC** (`rotation_number_obstruction_gives_C3_rot`). Theorem JC, section 5.
* **JB2** (`parametric_rotation_number_family_gives_C3_rot`). Theorem B2, section 4.
* **J-R** (`lemma_RR_rotational_recurrence`). Lemma RR, c5-s2tail-C3 section 6, hand. (The third,
  topological route; not used in the proof here.)
* **J-S** (`bruns_julliard_tosel_generic_fibre`). Bruns / Julliard-Tosel on the generic fibre,
  quoted, not read.
* **J-H** (`jouanolou_hrushovski_finiteness_gives_rotation_invariance`). Finiteness gives C3-rot,
  Bell-Moosa-Topaz statement read.
* **L1-rot** (`L1_rot_every_rational_first_integral_is_rotation_invariant`). The first pass's open
  route, kept.
* **ND** (`rotation_number_non_degeneracy_of_the_reduced_flow`). The second pass's residual: the
  existence of a Theorem B2 family on a prescribed fibre. Open.

No step of Lemma Q, Lemma Q2, Theorem B2 or Theorem JC is a sorry beyond these named ones.

## 8. Checks and sorries

`uv run chemlean three_bodies/leaves/b4-s2-tail-c3-star-rot.chem.py` runs and prints

```
C3-rot by rotation numbers: acts (R1,R2); k in 2pi(1/k)Z (Q,QG); no k if denominators
unbounded (UD); resonance weight p+q (M1a); escape has no rational invariant (M2c).
```

and ends `not finished (22 theorems; resting 12 on sorry)`. The nine exact checks (no float
literal appears):

* **R1.** `acc(R_alpha q) = R_alpha acc(q)`, masses `(2,3,5)`, `q = (0,0),(3,0),(0,4)` (a 3-4-5
  triangle), exact rotation `(3/5, 4/5)`. This is `[X, R_alpha] = 0`.
* **R2.** `q_12 x v_12` and `|q_12|^2` are rotation invariant, so `Omega` is weight 0 on `N`.
* **Q.** `q | k p` iff `q | k` on a grid of `(p, q)` coprime and `k = 1..4q`, computed as
  `(k p) mod q == 0` iff `k mod q == 0`.
* **QG.** The residues `j/k mod 1` are `k` distinct classes closed under addition mod 1, `k = 1..12`.
* **UD.** With the primes `q <= 97` as denominators, every `k = 1..120` has some `q` with
  `k mod q != 0`: no positive weight is a multiple of unbounded denominators.
* **M1a.** The resonance model's relations, minimal weight `p + q`, and invariance of
  `z_1^q conj(z_2)^p`, on a grid of coprime `(p, q)`.
* **M2a, M2b, M2c.** The escape model has no polynomial invariant (`k = 1..3`, `deg = 0..6`, exact
  rank zero), no closed orbit, and no rational invariant (degree bound plus explicit samples).

The ten named sorries are listed in section 7. The grid checks are samples that confirm the algebra
of the hand arguments; the general statements are the hand proofs. No float literal appears; no
other leaf and no chemlean file was edited; nothing was committed.

## 9. Where each claim stands

| Claim | Status | Rests on |
| --- | --- | --- |
| Lemma Q (quantization) | **proved** (hand) | -- |
| Lemma Q2 (denominator divides weight) | **proved** (hand) | Q (arithmetic) |
| Finite-subgroup structure of allowed rotation numbers | **proved** (hand) | Q, QG |
| Theorem B2 (moving rotation number forbids every weight) | **proved** (hand) | Q2; JB2 |
| Theorem JC (the obstruction) | **proved** (hand) | Q2, J-EJZ |
| Torsion regime = the only failure mode | **proved** (Theorem JC) | JC |
| The equivalence C3-rot iff no weight-`k` integral | cited (read) | b4-algebraic-c3rot Thm E |
| Resonance model (arithmetic; weight `p + q`) | **proved** (exact) | M1a |
| Escape model (smooth `u`, no polynomial / rational `u`) | **proved** (exact + hand) | M2a, M2b, M2c |
| C3-rot on the generic fibre / off a countable union | proved-conditional | J-S (quoted) |
| C3-rot when `I(M)` is finite | proved-conditional | J-H (statement read) |
| **L1-rot** (first pass's route) | **open** | Q2 of `c4-t3-s2-l1` |
| **ND** (rotation-number non-degeneracy; this pass's route) | **open** | -- |
| **C3-rot** (the lemma) | **reduced** | JC, and one of L1-rot / ND |

**Verdict.** The second pass does not repeat the first pass's reduction. It keeps the equivalence
(cited) and adds a different, arithmetic route: a weight-`k` integral forces every relative periodic
orbit it does not vanish on into the finite subgroup `2 pi (1/k) Z`, so any family of orbits with a
*moving* rotation number forbids every weight (Theorem B2), and in general forbids every weight
unless the rotation numbers are pinned in one finite subgroup (Theorem JC). The single obstruction
is therefore the **torsion regime**; the refutation path shrinks to one integer `k`; the new
residual is ND, independent of L1-rot. Nothing is weakened; no node is closed; the escape model now
also excludes rational invariants, sharpening where algebraicity must do the work.
