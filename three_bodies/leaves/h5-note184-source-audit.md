# h5 note 184 source audit

Date: 2026-12-14. Audit of the exact source support for the read joins of the two
children of **H5**:

* `h5-hyperbolic-max-step`: J1 and J2.
* `h5-two-sided-zero-threshold-decay`: originally J1, J2 and J3. J3 was subsequently proved by
  the strict extended-cylinder micro-lemma; its (D1)/(G1) antecedents remain source inputs.

The question is only whether [note 184](../notes/184-b-polar-band.md) supplies what
the children say it supplies. Leaf summaries and the two strict-assembly reports are
not trusted; every claim below is checked against the note text. No downstream child
is proved, no proof is edited, no agent is launched, nothing is committed.

## Sources read

* [note 184](../notes/184-b-polar-band.md), all 443 lines. **Read in full.**
* [note 183](../notes/183-b-polar-torque.md), all 238 lines. **Read in full**, for
  `Δ`, `Λ`, `a₀` and the fast/slow eigenvalues.
* The two children: `h5-hyperbolic-max-step.md`, `h5-two-sided-zero-threshold-decay.md`.
  **Read in full.**
* Their strict assemblies and reviews: four files. **Read in full.**
* [`b_polar_shadow.chem.py`](../b_polar_shadow.chem.py). **Read.**
* Not read: notes 52, 95, 100, 101, 104, 105, 185; any external source.
* Not run: chemlean. This is a source-reading audit, not a machine check.

---

## A. `h5-hyperbolic-max-step`

### A.1 J1: the row form (F)

The child says (its §3) that the exact return map in weighted coordinates centred on
`z_*(t)` has

    y_{j+1,i} = (1 + s_i a_{j,i}) y_{j,i} + d_{j,i},
    s_i = +1 on U, -1 on S,   |d_{j,i}| <= theta a_{j,i} M_j + eps,

with rates `a` in `[gamma, Gamma]`, `gamma = c_d p^5`, `Gamma = O(p^3) <= 1/8`,
`m = 4`, and U and S each holding one fast and one slow row.

Note 184 §3 supplies exactly this construction:

* Coordinates. Line 248–251: “Use the exact eigenbasis at `z_*` and put
  `T = t/p¹²`, `y = (normal displacement in this basis)/p¹²`, `x = (λ,T)`.”
* Row form. Line 253–256: “On `|y| ≤ 1` the map has the form
  `x₊ = F(x,y),  y₊ = D(T)y + r(x,y)` with `D` diagonal.”
* Contraction gap. Line 257–258: “Stable entries and reciprocals of unstable entries
  have norm `≤ 1−κp⁵` for some `κ > 0`.”
* Base regularity. Line 259–260: “The lift `F` minus the identity has derivatives of
  orders one through seven `O_d(p⁹)` by the frequency estimate.”
* Remainder. Line 261–264: “`D` has positive-order derivatives `O_d(p¹²)` or smaller.
  The nonlinear remainder `r` has `C⁷` norm `O_d(p¹²)`, and `r(x,0)` has `C⁷` norm
  `O_d(p^N)` for arbitrarily large fixed `N`, allowing for the coordinate changes.”

The eigenvalues are on line 221–223: “the fast and slow eigenvalues of the normal map
are respectively

    1 ± Δ(√6 + o(1)),          1 ± Δ p² (√Λ e(t) + o(1)).”

Constant match, item by item:

| leaf item | leaf value | note source | verdict |
|---|---|---|---|
| fast rate | `Δ√6` | note 184 l.223 `1 ± Δ(√6+o(1))` | match |
| slow rate | `Δp²√Λ e(t)` | note 184 l.223 `1 ± Δ p²(√Λ e(t)+o(1))` | match |
| `Δ` | `p³` | note 183 l.98 `Δ = 2π a₀ p³`, `a₀ = 3γ/(4√K)` l.32 | match up to the fixed `2πa₀` |
| `Λ` | `√Λ` | note 183 l.227 `Λ = (15−35ν+w²)/32 > 0` | match |
| `e(t)` | `√(1−2t/(ρK))` | note 184 l.183 exactly `e(t) = √(1−2t/(ρK))` | match |
| `gamma` | `c_d p⁵` | slow gap `Δp²√Λe = 2πa₀√Λe p⁵` | match, `c_d = 2πa₀√Λ e_min` |
| `Gamma` | `O(p³) ≤ 1/8` | fast gap `Δ√6 = 2πa₀√6 p³` | match for small `p` |
| `theta` | fixed `≤ 1/8` | l.375–377 “coupling and nonlinear errors … smaller than a fixed fraction of the diagonal gaps” | match, `theta` chosen |
| `m = 4`, U/S split | one fast + one slow row each | one fast pair + one slow pair (4 eigenvalues) | match in the body; the header phrase “two fast and two slow pairs” is loose |
| `eps` | `≤ theta gamma mu` | l.262–264 `r(x,0) = O_d(p^N)`; l.387–388 “Take the remainder small compared with `p^(M+5)`” | supported for `N > M+5`; the inequality is the leaf's, not printed |
| centre | `z_*(t)` | l.217–219 defines `z_*(t)`; l.304–306 graph differs from `z_*` by `O_d(p^J)` | match, offset absorbed into `eps` |

Domain. Note 184 §1 fixes the band `[d,6d]` with `6d < b₀`, `12d < ρK` (l.50–52).
The section construction is on the fixed band; `e(t) > 0` there because
`e(t)² = 1−2t/(ρK) ≥ 1−12d/(ρK) > 0`. The `o(1)` terms are uniform in `t` because the
limit depends smoothly on `e ∈ (0,1]` and “the two gaps stay positive” (l.236–238).

Exact-map derivative bound. Note 184 l.190–191: “the exact map differs by `O_d(p^N)`
in `C⁸` for any preassigned `N`”. This is the leaf's “exact return map” input. The
basis change `t → t₊` is bounded on l.385–386: “Changes of basis from `t` to `t₊` cost
only the arbitrarily small `t` increment.”

**Verdict on J1: supported by note 184 §3, with note 183 §2/§4 for `Δ` and `Λ`.**
One citation fix: the leaf names only note 184, but `Δ = 2πa₀p³` and
`Λ = (15−35ν+w²)/32` are defined only in note 183. The leaf's `Δ = p³` is correct up
to the fixed constant `2πa₀`.

### A.2 J2: the neighbourhood tube

The child says (J2) every node of the traverse lies in `M ≤ r0`, citing H3 and note
184 §2. Note 184 §2 l.84–92 says:

> “We need the following uniform consequence on the central portion `2d ≤ t ≤ 5d`.
> Given a sufficiently small fixed neighborhood of either of the two points
> `u₁ = u₂ = v = 0, φ = 0 or π`, a sufficiently small fixed `d` and then sufficiently
> small `p` force the traverse to stay inside the union of these neighborhoods.”

And §3 l.235–238: “This is the neighborhood needed in section 2.”

The child's segment has endpoints “near `5d` and `2d`” (l.425), so it lies in the
central portion. The two-neighbourhood union reduces to one tube because “The choice
of sign is constant on a connected portion for small `p`” (l.122–123). Choosing `r0`
as the fixed neighbourhood radius gives `M_j ≤ r0`. This is exactly H3 of
[LEAF_B.md](../../LEAF_B.md) (“Force a long safe crossing into the local
neighborhood”), and note 184 §2 is its argument.

**Verdict on J2: supported.** Caveats: the note's `r0` is existential and may depend
on the fixed `d`; it is not a printed numerical radius. That is harmless because the
leaf's `L` depends on `r0` only through `ln r0`, and `d` is frozen per diagonal term.

### A.3 Remaining gaps in A

1. `Δ` and `Λ` come from note 183, not note 184; the leaf's source line should say so.
2. The leaf header says “two fast and two slow pairs of eigenvalues”. Note 184 has
   **one** fast pair and **one** slow pair (4 eigenvalues in all). The body's
   “U and S each hold one fast and one slow row” is correct; only the header phrase is
   loose.
3. The `eps ≤ theta gamma mu` inequality is the leaf's assembly of note 184's
   `r(x,0) = O_d(p^N)` and “small compared with `p^(M+5)`”. The note never prints
   `theta`, `gamma`, `mu` or the inequality. The reading is sound, but it is a reading.
4. J1 and J2 remain read joins: note 184's own review boundary (l.435–439) says the
   derivative estimates, persistence of the graph and the symplectic restriction “have
   no machine verification”. Nothing here changes that.

---

## B. `h5-two-sided-zero-threshold-decay`

### B.1 J1: unstable/stable maximum rows, growth `1+a`, zero threshold

The child assumes (H1)/(H2): if `U_j ≥ S_j` then `U_{j+1} ≥ (1+a)U_j`, and if
`S_j ≥ U_j` then `S_{j-1} ≥ (1+a)S_j`, with `a = κ₁p⁵`, and the `O_d(p⁹)|w|` row error
absorbed into `a`.

Note 184 §5 l.375–380:

> “In the divided rows the coupling and nonlinear errors can be made smaller than a
> fixed fraction of the diagonal gaps. Thus a maximum absolute component of size above
> `p^M` in those coordinates increases by a factor at least `1+κ₁p⁵` on the next step
> if unstable, or on the previous step if stable.”

Note 184 §5 l.393–397:

> “Use the small scaled coordinates there. Subtract the invariant graph value at the
> actual base point, writing the difference as `w`. Its map is `D(T)w` plus an error
> bounded by `O_d(p⁹)|w|` since the constant term cancels. The same maximum argument
> now has **zero threshold**.”

Match: `a = κ₁p⁵` (l.377); zero threshold (l.397); `O_d(p⁹)|w|` row error (l.395);
stable reciprocal `≤ 1−κp⁵` (l.258) gives the backward growth `1+κp⁵`. The child uses
a single `κ₁`; the note uses `κ` on l.258 and `κ₁` on l.377. A single `a` works as the
minimum of the two gaps, so the child's `a` is a common lower bound. Supported.

Two reading notes:

* The note states growth of “a maximum absolute component”, not of block sup norms
  `U_j, S_j`. The child's block packaging is its own; the source supplies the component
  statement.
* The note's crude “The difference between consecutive vectors is bounded by
  `O_d(p³)` times their maximum” (l.382) is the total consecutive difference
  (dominated by a fast row), not the slow-row error. The next clause, “Substitution in
  each row costs that row's step size times this error, absorbed by its diagonal gap”,
  is the actual bookkeeping, and it gives the child's `theta · gap · M` bound. The
  leaf's §3 reading is faithful.

**Verdict on J1: supported.**

### B.2 J2: base map versus graph map, `bD = c p⁹`

The child assumes (H3): `|x_{j+1} − G(x_j)| ≤ bD M_j` with `bD = c p⁹`.

Note 184 §5 l.402 says, word for word:

> “The actual base map differs from the graph map at node `j` by at most
> `O_d(p⁹)|w_j|`.”

This is (H3) with `M_j = |w_j|`. The constant is `O_d`; the child's `c` is an
`O_d` constant. Supported.

**Verdict on J2: supported.**

### B.3 J3: the Lipschitz hypothesis `bL = c p⁹ < a` — historical wording

The child assumes (H4): `G` and `G^{-1}` are `(1+bL)`-Lipschitz “in the comparison
coordinates … on the extended cylinder”, with `bL = c p⁹`, and `bL < a`. Its own §5
item 2 warns: “The full return map is hyperbolic with rates `1 ± κp⁵`, so its
Lipschitz constant on the whole cylinder is at least `1+a`; it would then violate
`bL < a`. … The note does not say this. This is the one place where the statement may
be ill-posed.”

The note text at issue, §5 l.402–409:

> “The actual base map differs from the graph map at node `j` by at most
> `O_d(p⁹)|w_j|`. Start an exact graph orbit with the same base at the middle node and
> follow it forwards and backwards. In both directions the Lipschitz bound is
> `1+O_d(p⁹)`. The accumulated base error is bounded by
>
>     O_d(p⁹) Σ_(l≥0) exp(−κ₂ p⁵ l) (1+O_d(p⁹))^(l+1)
>        = O_d(p⁴).”

plus the scalar induction, l.411–420:

> “With normal growth `1+a` and base Lipschitz bound `1+b`, the normalized error
> satisfies `e_next ≤ (1+b)e/(1+a) + b` … The induction … preserves
> `(1−(1+b)/(1+a))e ≤ b` for every length.”

and l.421–423: “This works on the extended cylinder, so it assumes no prior
confinement of the comparison orbit.”

Decision, in two parts.

**(i) The comparison coordinates are supplied.** The note's comparison is the
**base** orbit: “the actual **base** map” (l.402), “the accumulated **base** error”
(l.406). The defect `w` is the transverse displacement from the invariant graph
(l.393–395). The relevant map is the graph map on the base coordinates
`x = (λ,T)` of §3, not the full return map. Its derivative is the derivative of `F`
along the graph; note 184 §3 l.259–260 gives `F − I` derivatives of orders one to
seven `O_d(p⁹)`, and the graph slope is bounded, so the graph map is `1+O_d(p⁹)`
Lipschitz. Note 184 §3 l.274–278 also states `f_h` is an invertible cylinder map, which
supplies `G^{-1}`. The literal words “comparison coordinates” do not occur, but the
construction is unambiguous: base coordinates are the comparison, `w` is the defect.
Read instead as the full return map, `1+O_d(p⁹)` would be **false** — the unstable
eigenvalue is `1+Δ√6 = 1+O(p³)` — but the note's adjacent “base map” / “base error”
wording fixes the reading. So the source does **not** contradict the leaf on this
point; the leaf's fix (base variables, `w` as defect) is what the note already does.

**(ii) `bL < a` is supplied, but implicitly.** The note never prints `b < a` as a
hypothesis. It asserts the sum is `O_d(p⁴)`, which converges only if
`(1+O_d(p⁹)) exp(−κ₂p⁵) < 1`, i.e. `O_d(p⁹) < κ₂ p⁵`, i.e. `p⁴` small. The scalar
induction `(1−(1+b)/(1+a))e ≤ b` is a preserved invariant only when `1+b < 1+a`,
i.e. `b < a`. The note's scalar check file supplies this directly:
`b_polar_shadow.chem.py` proves
`diagonal_rate_gap_gives_strict_contraction_factor` (`a > b ≥ 0 ⇒ q = (1+b)/(1+a) < 1`,
l.14–20), `geometric_shadow_injection_is_bounded` (l.32–39) and
`every_length_of_the_normalized_comparison_has_the_same_bound` (l.52–63). Note 184
l.33–34 says these scalar checks “cover the row inequality and the error induction in
section 5”. So `bL < a` is a consequence the note asserts and checks, not an extra
hypothesis the leaf invented. With `a = κ₁p⁵`, `bL = cp⁹`, it holds for small `p`.

**Verdict on J3: the comparison coordinates and `bL < a` are supplied. The leaf's
“may be ill-posed” caveat should be downgraded: the base-coordinate reading is the
intended and consistent one, and the note's `O_d(p⁴)` conclusion asserts `bL < a`.**
This is **not** a source contradiction and **not** `math-open` on these grounds.

### B.4 The former residual in J3, now resolved

**Update:** [h5-extended-cylinder-lipschitz](h5-extended-cylinder-lipschitz.md) supplies the
missing differentiation and global inverse argument. Independent review passed the hand proof,
but it is **not chemlean-strict**. Its explicit fixed-band return-map and `C^5` graph
inputs. With `K=C_F(2+C_sigma)` and `K p^9<=1/2`, both maps are `(1+2Kp^9)`-Lipschitz;
`2Kp^4<kappa_1` gives exactly `bL<a`. This resolves the source gap without confining the orbit to
the working band. The original audit finding is retained below for provenance.

The note says “This works on the extended cylinder” (l.421), but the derivative
estimate it relies on, `F − I` derivatives `O_d(p⁹)`, is stated on the working band
(§3 l.259). The extension in §3 l.267–272 replaces `t` in the coefficients by a smooth
function equal to `t` on the band and constant inside a slightly wider band. The note
does not differentiate that smoothing, and “This extension need not preserve area”
(l.272) shows it is not required to be symplectic. So the `1+O_d(p⁹)` Lipschitz bound
**on the extended cylinder** is asserted, not estimated. This is a small, local,
hand-proof gap in the source; it is not a contradiction, and it is exactly the sort of
step the note's review boundary (l.437–439) says needs review. If one keeps J3 on the
working band only, the gap disappears; Part B only needs the comparison orbit between
the endpoints near `2d` and `5d` (l.425), but the note deliberately uses the extended
cylinder to avoid assuming confinement.

### B.5 Remaining gaps and wording in B

1. **Resolved after this audit:** the extended-cylinder Lipschitz bound is now proved and
   independently reviewed in `h5-extended-cylinder-lipschitz`, with explicit constants.
2. The note has two constants, `κ` (l.258) and `κ₁` (l.377); the child collapses them
   into one `a`. Sound as a minimum, but the child should say so.
3. The note's `C` in `|w_j| ≤ C exp(...)` (l.400) is not defined there. The child
   identifies it as `max(M_0,M_n)`, which is the correct reading of the note's
   endpoint-controlled comparison; supported.
4. The note's row statement is component-wise; the child's block sup norms `U_j, S_j`
   and the pointwise family over `j` are the child's packaging. The source supplies
   the component growth and the set of four eigenvalues, not the family notation.
5. J4 (`ln(1+x) ≥ x/(1+x)`), J5 (index bookkeeping) and J6 (induction glue) are not
   source claims; they are textbook or internal, correctly labelled by the child.

---

## Summary decision on the crux

* **Comparison coordinates:** supplied. They are the base coordinates
  `x = (λ,T)` of note 184 §3, with `w` the transverse defect. The note's Lipschitz
  sentence is about the base/graph map, not the full return map; under that reading it
  is consistent (`F−I` derivative `O_d(p⁹)`). The old leaf warning that “the note does not
  say this” was fair about the wording but wrong about the substance; that warning is removed.
* **`bL < a`:** supplied implicitly. The note's `O_d(p⁴)` geometric sum and its
  `(1−(1+b)/(1+a))e ≤ b` invariant require `b < a`; the scalar file checks `a > b ⇒
  q < 1`. With `a = κ₁p⁵` and `bL = cp⁹` this holds for small `p`. No contradiction.
* **Former residual, now closed:** the extended-cylinder Lipschitz bound is proved in
  `h5-extended-cylinder-lipschitz`. Its fixed-band return-map and graph bounds are explicit
  antecedents; the whole child remains open.

---

## `strict_closed` booleans

| child | strict_closed | reason |
|---|---|---|
| `h5-hyperbolic-max-step` | **false** | J1 and J2 are supported by note 184 on reading, but they are read-only dynamical inputs with no machine proof; the discrete lemma still rests on the J1/J2 `sorry`, the chain induction and the log bound. Source support does not make a machine composition. |
| `h5-two-sided-zero-threshold-decay` | **false** | J3 is now an independently reviewed hand proof, not a strict leaf. Its (D1)/(G1) fixed-band return-map and graph inputs remain unshown source dependencies. J1/J2 also remain source joins, and Parts A/B/C still need symbolic exponents, `exp`/`log`, and a pointwise family. No parent is promoted. |

Neither boolean is changed by this audit from the assemblers' `false`; what changes is
the **classification reason** for the two-sided child: J3 is now proved, while J1/J2 and J3's
(D1)/(G1) antecedents remain `source-join (read)` and composition remains
`missing-chemlean-feature`, not `math-open`.

## Boundary

Only this file was written. No canonical proof, statement, ledger or program was
edited. No chemlean run, agent, workflow or commit was made. All quotations are from
the note text as it stands in this worktree.
