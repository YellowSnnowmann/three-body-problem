# b4-p-parabolic-b10-relativization-and-witness-dimension

Node P (parabolic escape), the c3-p2 certificate half, and node T3. This leaf assembles the
relativization barrier for equality in P2, the dimension window for a parabolic witness, and the
effective thresholds, and fixes what the first pass left open. It covers inventory residuals
`p-parabolic-r65` (class axioms / `eps0`), `r66` (`Pi^0_1` hardness), `r67` (incompleteness),
`r68` (real field in `C`), `r97` (the seven sorries of L5'), `r98` (witness codimension) and `r99`
(effective thresholds) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

**Status: reduced, with the relativization half proved-conditional and a proved obstruction.**
The parent (deciding equality in P2, equivalently `Z_Q`) is untouched: no route through this leaf
reaches it, and section 3 shows why none can. What changed from the first pass:

1. **The barrier does not use A1 (the uniform finite-witness part of H16).** The first pass
   carried the axiom `A1` (H16 on a window) and routed the co-r.e. half through "H16 gives a
   finite witness". Neither is needed. The class is weakened to **`C'` = A2 + A3 + A4** (section
   1): a computable family `eps -> v*(eps)`, strictly increasing, of computable analytic fields.
   Membership is then `Pi^0_1` by a direct reading of the equivalence as *equality of a computable
   real to a rational* (section 2). A1 is dropped. A2 still presupposes that `v*(eps)` exists and
   is unique, which is H16's existence/uniqueness half; for the real family that half, with A3, is
   what notes 15 and 16 supply (section 3.3). The complexity argument uses neither A1's constants
   nor any finite witness of non-membership.
2. **The fixed-field obstruction (new, section 3).** By A3 the equation `v*(eps) = v0` has the
   *unique* solution `eps0`. So among the fields `{eps U}` of the family exactly **one** carries
   the fixed rational point on its `Sigma`. The barrier's `Pi^0_1`-completeness is therefore a
   property of the non-injective encoding `M -> U_M`, not of the fields: it measures the
   undecidability of "this program computes `eps0`" (equality of computable reals). It is silent
   about any fixed field, in particular the physical one. This is the precise obstruction asked
   for.
3. **`r68` is the wrong bridge (section 3.3).** "The real field lies in `C`" is essentially
   available: the pushed Newtonian family of sibling
   [s2-l3](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md) satisfies A1-A3 with the start on the
   section, conditional on notes 15 and 16 (which P2 already carries). So `r68` is not an
   independent open bridge; the genuinely open content is the *rationality* of the barrier
   instance, i.e. `Z_Q` again.
4. **The witness window and the formats (sections 4, 5)** are kept as the first pass had them
   (conditional on `Q_P`, `Q_T`, J4, Bezout), with the residual ledger sharpened. The vacuous
   threshold "checks" of the first-pass program are removed and replaced by one non-vacuous scalar
   fact (section 5).

It does **not** decide `Z_Q`. No rational start of kind P is shown to exist or not to exist, and
none is excluded. No finite equality certificate is constructed. `status=proved` and
`strict_closed=true` would need every step shown with no sorry and no read-only join; that is false
and is reported false.

Program: [the program](b4-p-parabolic-b10-relativization-and-witness-dimension.chem.py)
(26 theorems; 7 checked outright, 7 checked under hypotheses, 12 named sorries).

## Joins by reading, and sources

Hand joins (no program checks them):

- **J-setup.** The lifted polynomial field, the level `M` of all classical integrals, and
  `n-1 = dim M`, are as in [L5'](r2-g9-t3-parabolic-witness-L5prime.md) section 0(b). `Sigma`,
  `Z`, `Z_sec`, `Q1`, `Q2` are as in [CORE-c3-p2](CORE-c3-p2.md) section 1.
- **J-trisection.** On a computable, strictly monotone `v*` a trisection step keeps a subinterval
  of length at most `2/3` of the old one, and the two strict sign tests are decidable; plain
  bisection would need to decide `v*(mid) = v0`. Textbook; the contraction and a run are in the
  program.
- **J-recursion.** Halting is `Pi^0_1`-complete (Post); equality of a computable real to a rational
  is `Pi^0_1`; the second incompleteness theorem. Textbook, not formalised.
- **J-formal.** In Corollary 2 the theory `T` formalises the reduction of section 2 (join J3 of
  [c3-p2-s2-l4](c3-p2-s2-l4-relativization-barrier.md)).
- **J-real.** A1, A2, A3 for the **pushed Newtonian family** (start on the section) are (A) and
  (B) of sibling [s2-l3](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md), conditional on notes 15
  and 16 and the hand joins K-H, K-C, K1 there. Used only in section 3.3.
- **J-geometry.** Hilbert basis / Noetherian Zariski topology (L5' Theorems 1 to 2); Bezout for a
  curve and a hyperplane (L5' Theorem 5). Textbook; named sorries in the program.
- **J-dynamics.** `Q_P` and `Q_T` are the quoted dynamical facts of t2 and L5' (McGehee 1973;
  Robinson 1984; Baldoma-Fontich-Martin; Moeckel 2007; Guardia-Martin-Paradela-Seara 2022), and
  the limit binary of kind P is leaf `r1`/`p3` (index read, proof not re-audited). They carry L5'
  Theorems 4 and 6. Named sorries.

| Source | Status |
| --- | --- |
| [CORE-c3-p2.md](CORE-c3-p2.md) | read in full |
| [c3-p2-s2-l4-relativization-barrier.md](c3-p2-s2-l4-relativization-barrier.md) (+ program header) | read in full |
| [c3-p2-s2-l3-parameter-monotonicity-of-vstar.md](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md) | read in full |
| [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md) (+ `--sorries` run) | read in full |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) sections 5, 5.1, 7, 8 | read in full |
| [r2-g9-t3-effective-thresholds.md](r2-g9-t3-effective-thresholds.md) sections 6, 7, 8 | read in full |
| [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md) header, sections 0 to 1 | read |
| [c3-p2-s2-l6-honest-D-prime.md](c3-p2-s2-l6-honest-D-prime.md) header, section 0 | read |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8 | read |
| notes 15 and 16 (through s2-l3, not directly) | **not read**; quoted as s2-l3 reports |
| McGehee 1973; Robinson 1984; Baldoma-Fontich-Martin; Moeckel 2007; GMPS 2022 | quoted, **not read** (Q_P, Q_T) |
| G\"odel, Post, computable reals | textbook; nothing rests on a paper |

No float run is used as proof. Every number in the program is an exact Fraction or the prover.

## 0. The two exact statements

Setting of `general_theorem.chem.py`: positive rational masses, `G = 1`, `E < 0`, NOHIT on the whole
future, any far body. On a section `R = S`, `W` meets the compact family in `Sigma = {Delta = 0}`,
the graph of `v*`. Let `Z = W cap Q^n` and let `Z_sec` be the rational section states on `Sigma`.

- **Statement R (relativization).** Over the class `C'` of section 1, membership of the fixed
  rational point `(d0, v0)` in `Sigma(U_M)` is `Pi^0_1`-complete; and for each consistent r.e.
  theory `T` there is a non-halting `U_M` in `C'` with the membership true and unprovable in `T`.
  It is **not** a statement about Newton's field, and section 3 says why it cannot be turned into
  one by the same method.
- **Statement W (witness dimension).** For a rational start `x`, the smallest invariant variety
  `V_x` is a finite rational object. If `x` is of kind P and a finite witness of the formats
  D1 to D4' is accepted, then `2 <= dim V_x <= n-3` and a neighbourhood of `x` in `V_x` lies in
  kind P. Starts of kind P with a witness are a null set in the stable manifold. `Q1` and `Q2`
  are open.

## 1. The class C' and the computable eps0 (r65)

Fix an analytic tidal potential `U`, rational section data `d0`, and rational `v0`. Let `v*(eps)`
be the unique outward speed of H16 for the field `F_eps = eps U` at data `d0`, and let
`Sigma(eps U) = {Delta = 0}`, the graph of `v*`.

- **A2.** `eps -> v*(eps)` is computable on a window `W = [e_lo, e_hi]`, uniformly.
- **A3.** `v*` is strictly increasing on `W`, and `v*(e_lo) < v0 < v*(e_hi)`.
- **A4.** Each `eps U`, `eps` computable, is a real analytic field given by a program.

The first pass also carried **A1** (H16 on the window, constants independent of `eps`). **A1 is
dropped**: it is used nowhere below. By A2 and A3, trisection finds a **computable** `eps0` in the
interior of `W` with `v*(eps0) = v0`. A trisection step keeps a subinterval of length at most
`2/3` of the old bracket, and every test is the decidable strict comparison `v*(a) < v0` or
`v*(c) > v0`; plain bisection would need the undecidable test `v*(mid) = v0`. The program checks the
contraction (`trisection_contracts_by_at_least_two_thirds`) and runs an exact trisection for the
concrete strictly increasing `v*(eps) = 3 eps - 1`, finding `eps0 = 1/2`
(`a_concrete_strict_increasing_speed_has_its_rational_root_found_by_trisection`). Put
`kappa = min(eps0 - e_lo, e_hi - eps0) > 0`.

**r65, resolved.** The class axioms are explicit and now weaker (A2 to A4, not A1 to A4); `eps0` is
a computable construction from A2 + A3, not a choice. What `eps0` is *as a number* is not decided:
it is computable and generally not rational (s2-l3 section 7, K3). That matters in section 3.

## 2. The equivalence, Pi^0_1-completeness (r66), incompleteness (r67)

For a machine `M` put `t_M = kappa 2^{-(n+1)}` if `M` halts at its step `n >= 0`, else `0`, and
`U_M = (eps0 + t_M) U`. The shift `n -> n+1` is the harmless one-step convention that lets a
machine halting at step `0` fall under the same bound `t_M <= kappa/2`; it changes no case.

**Lemma 1.** `M -> t_M` is a computable real, uniformly in `M`: to precision `2^-k` run `M` for
`k` steps; a later halt changes `t_M` by at most `kappa 2^-k`. So `U_M` is given uniformly by a
program and A4 holds. Textbook; named sorry not needed (it is the definition of the halting
encoding).

**Lemma 2.** `0 <= t_M <= kappa/2`, so `eps0 + t_M` is in `W`. (Program:
`the_halting_shift_stays_in_the_window`.)

**Lemma 3.** `(d0, v0)` lies on `Sigma(U_M)` iff `M` never halts. If `M` never halts, `t_M = 0`,
`U_M = eps0 U`, and `v*(eps0) = v0`: on `Sigma`. If `M` halts, `t_M > 0`, so by A3
`v*(eps0 + t_M) > v0`: off the graph, hence off `Sigma`. (Program checks the linear model of A3:
`a_halting_machine_leaves_sigma_in_the_linear_model`, `a_nonhalting_machine_stays_on_sigma`.)
**This uses A3 only; no H16 and no A1.**

**Theorem 1 (r66).** Membership over `C'` is `Pi^0_1`-complete.
*Proof.* By Lemma 3, membership is the set `{M : v*(eps0 + t_M) = v0}`. The number `x_M :=
v*(eps0 + t_M)` is a computable real, uniformly in `M` (A2, A4, Lemma 1): a program `p_M` with
`|x_M - p_M(k)| <= 2^-k` exists effectively from `M`. Then
`x_M = v0  iff  for all k, |p_M(k) - v0| <= 2^-k + 2^-k`,
a `Pi^0_1` predicate, so membership is co-r.e. **This step does not use H16** and does not need a
finite witness of non-membership; it is the direct reading of the equivalence as equality of a
computable real to the rational `v0`. For hardness, `M` halts iff membership is false (Lemma 3), so
`M -> U_M` is a many-one reduction of the complement of halting (`Pi^0_1`-complete, Post) to
membership. Hence membership is `Pi^0_1`-complete. QED.

The first-pass route ("non-membership has a finite witness by H16") is replaced by this; the
complexity statement no longer rests on H16. Named sorries: `membership_is_equality_of_a_computable_real_to_a_rational`,
`membership_is_pi_one_complete_over_c_prime` (textbook).

**Corollary 2 (r67).** Let `T` be a consistent, r.e. theory containing arithmetic and axioms A2
to A4, proving Lemma 3 as a theorem about programs (J-formal). There is a machine `M_T` that never
halts, such that `T` does not prove "`(d0, v0)` on `Sigma(U_{M_T})`". *Proof.* Let `M_T` search for
a `T`-proof of `0 = 1`; it never halts since `T` is consistent. If `T` proved the membership, then
by Lemma 3 inside `T` it would prove that `M_T` never halts, which is `Con(T)`. Second
incompleteness. QED. (Named sorry `a_consistent_r_e_theory_misses_a_nonhalting_member`.)

So no single theory proves the conclusion for all members of `C'` that satisfy it; each theory has
its own `M_T`. A proof for one specific `U_M` is still possible when the theory knows more about
`M`.

## 3. The fixed-field obstruction, and the correction of r68

### 3.1 The family has a unique member with membership

**Proposition 3.1.** Assume A3. The set of fields `{F_eps : eps in W}` with `(d0, v0) in
Sigma(F_eps)` is the singleton `{F_{eps0}}`.
*Proof.* `(d0, v0) in Sigma(F_eps)` iff `v*(eps) = v0`. By A3, `v*` is strictly increasing, so this
holds for exactly one `eps = eps0`. QED. (Program:
`a_strictly_increasing_family_has_a_unique_member_with_membership`, and
`a_halting_shift_moves_off_the_special_member` for the halting shift.)

### 3.2 The completeness is an artifact of the encoding (obstruction O1)

**Proposition 3.2.** For every fixed field `F in C'`, the predicate "`(d0, v0)` in `Sigma(F)`" is a
single yes/no, decided by the two-constant algorithm on that field. The `Pi^0_1`-completeness of
Theorem 1 is a property of the map `M -> U_M` alone.
*Proof.* For a fixed field the predicate has no free machine argument, so any one of "yes" and "no"
is a constant program that is correct. Formally, by Proposition 3.1 the image target is the
singleton `{F_{eps0}}`, and `(M -> U_M)^{-1}({F_{eps0}}) = {M : t_M = 0} = {M : M non-halting}`
(Lemma 3), which is the halting problem and `Pi^0_1`-complete. So the completeness measures
the undecidability of "this program computes `eps0`", i.e. the equality of computable reals, and
**nothing about `Sigma` or the dynamics.** In particular it carries no information about a fixed
field. QED.
(Only this concrete preimage is used; the proof does not assert a general criterion for preimages
of singletons under computable surjections.)

**Obstruction O1.** Because A3 forces a unique member with membership, no `Pi^0_1`-hardness
statement that is uniform over the family can decide membership for the physical field. A proof of
`Z_Q`, or of the non-existence of a rational P start, must use the arithmetic of the single field
(the rationality/algebraicity of its data), which the barrier does not touch. This is the precise
obstruction: the barrier is at the wrong quantification and the wrong complexity.

### 3.3 r68 is the wrong bridge

The first pass reads `r68` as "the real field lies in `C`", an open bridge. That is mis-stated.

**Proposition 3.3.** (i) A real family in `C'` containing the physical field exists conditionally:
by [s2-l3](c3-p2-s2-l3-parameter-monotonicity-of-vstar.md) sections 3, 4 and 7, the pushed
Newtonian family `Y'' = (Newton) - eps grad U(|Y|)` with `U = c (1+R^2)^-2` satisfies A1 (H16 for
the pushed field, same constants, larger `S0'`), A2 (uniform computability of `eps -> v*_eps`) and
A3 (strict monotonicity), for starts **on the section** `R = S`, conditional on notes 15 and 16 and
the hand joins there. So "the physical field is a member of a class-`C'` family" is available
conditional on the same hand inputs P2 already carries; it is **not** an independent open bridge.
(ii) Nevertheless the barrier does not decide the physical field. Its member with membership is
`F_{eps0}`, whose parameter `eps0` is a computable real, generally not rational (s2-l3 section 7,
K3), while the physical field is the single member `eps = 0`. (iii) Therefore `r68`, read as "the
barrier bears on Newton's field", is the wrong bridge: there is nothing to cross, because
membership over a parameterized strictly-monotone family is a singleton at the field level
(Proposition 3.1) and undecidable only in the parameter (Proposition 3.2). The genuine open content
of `r68` is the **rationality** of the barrier instance, which is `Z_Q` again.
*Proof.* (i) is s2-l3 (A), (B), section 7, read. (ii) is s2-l3 K3 plus the construction. (iii) is
Propositions 3.1 and 3.2. QED.

**Consequence for the task's claim.** The task says "any proof must use the exact Newtonian
algebraic form". Corrected (weaker, and sharper than the first pass): the barrier rules out one
**uniform** procedure over computable-real parameters of the family; it does not rule out a proof
for the single physical field, and by Proposition 3.2 it cannot, because the family's hardness lives
in the parameter. What a proof must use is the arithmetic of the single field. Nothing here crosses
into `Z_Q`. (Named sorry `the_real_three_body_field_lies_in_c`, now read as the rational-parameter
question.)

## 4. The witness dimension window (r97, r98)

Sections 2.1 to 2.4 of the first pass are kept; nothing in them changes. In brief, from
[L5'](r2-g9-t3-parabolic-witness-L5prime.md):

- The smallest invariant variety `V_x` through a rational start is a finite rational object (L5'
  Theorems 1 to 3). The missing part is the dimension, not the finiteness.
- Under `Q_P` and `Q_T`, an accepted witness of the covered formats forces `dim V_x <= n-3` and a
  relative `P`-neighbourhood in `V_x` (L5' Theorem 4). Under J4 and Bezout, `dim V_x >= 2` for
  every `x` of kind P (L5' Theorem 5). Hence **Corollary 5.1: `2 <= dim V_x <= n-3`**, empty iff
  `n <= 4` and non-empty iff `n >= 5`. The program checks both boundary directions and the
  codimension arithmetic.
- Almost no **real** start of kind P has a witness (L5' Theorem 6: a countable union of algebraic
  sets of dimension `<= n-3` inside the `(n-2)`-dimensional stable manifold). Rational starts are
  countable and this says nothing about them.

**r97, classified.** The `--sorries` run on the L5' program lists exactly seven (verified this
pass): `the_orbit_ideal_has_a_finite_basis_and_the_rank_loci_are_algebraic` (Hilbert basis,
textbook), `a_kind_p_orbit_has_a_limit_binary_whose_coordinates_change_sign_infinitely_often`
(leaf r1/p3, index read), `a_curve_not_in_a_hyperplane_meets_it_in_finitely_many_points` (Bezout,
textbook), `parabolic_infinity_has_an_analytic_stable_manifold_of_codimension_one_in_the_classical_level`
(Q_P, quoted not read), `the_stable_manifold_of_parabolic_infinity_accumulates_on_itself` (Q_T,
quoted not read), `the_stable_set_of_parabolic_infinity_is_inside_kind_p` (W^s inside P; used only
in L5' Proposition 7), `a_rational_start_of_kind_p_exists` (Q1). So two are textbook algebra, three
are quoted/index dynamical facts, one is remark-only, and one (`Q1`) is the genuine open question.

**r98, proved.** The window is `2 <= dim V_x <= n-3` with `n-1 = dim M`. **Precise obstruction:**
the window is a *necessary* condition for a witness, so it settles neither `Q1` (does a rational P
start exist) nor `Q2` (does every rational P start have `dim V_x <= n-3` with a relative
P-neighbourhood). `Q1` and `Q2` are also untouched by measure or category (L5' Lemma 8), and `Q2`
is exactly "every rational point of `W^s` lies on a `Q`-variety of dimension between 2 and `n-3`".
No rational P start is known or excluded.

## 5. The P2/P3 formats and effective thresholds (r99)

[t2](t2-finite-checkability-of-witnesses.md) section 7 records the P2/P3 row: the witness is an
invariant variety `V0` of codimension at least 2 in `M` (t2's table writes "in `W^s`", which its
section 5.1 and L5' read as codimension at least 2 in the level `M`, i.e. `dim V0 <= n-3`) with
chains relative to `V0`; the
robust part is empty under `Q_P` (t2 Theorem 8), a hypersurface `V0` is empty under `Q_P + Q_T`
(t2 Theorem 7), and the rest is L5'. So P2 and P3 are **not finitely checkable unconditionally**.
This is the same conclusion as the first pass.

[r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) section 6 classifies every
soundness threshold. The P2/P3 rows are:

| Format | Threshold | Side | Effective | Inherits |
| --- | --- | --- | --- | --- |
| P2 | `S* = max(1, 2a, 2 c2/K)` of the energy integral | S | yes, given (H) | (H) needs the certificate `H-H2`; open |
| P2 | equality `Delta = 0` | S | **n/a**: no finite certificate off invariant varieties | L5'; open |
| P3 | `T_tail = max(T0, 2K/delta)` | S | yes, given `K, T0, delta` | constants follow |
| P3 | `K, T0` of `H_conv`; `H_R` | S | open | `H-CONV` |
| P3 | `delta <= rho_inf - d`, `delta > 0` | C | yes, carried in `w` | absent at `rho_inf = d` |

**r99, classified, no new value.** The P2 energy threshold is effective only after (H) is certified
(`H-H2`, open); the P2 equality threshold does not exist as a number (it is `n/a` off invariant
varieties, and L5' is its only carrier); the P3 tail threshold is effective given `K, T0, delta`,
but `K, T0` are the open `H-CONV` inputs. The first-pass program's Part 3 "checks" of these rows
were vacuous (`2a <= 2a`, `eps > 0`, `T0 <= T0`); they are replaced by the one non-vacuous scalar
fact that the open equality test has no positive threshold (the program's
`the_open_equality_test_has_no_positive_threshold`). The dynamical content is t2 Theorem 7, L5'
and section 4. The other c3-p2 inputs, (H) for P2 and `H_conv` for P3, are the open pieces the S1
and P3 leaves already carry.

## 6. Residual ledger

| Residual | What it is | Disposition |
| --- | --- | --- |
| `r65` | class axioms and `eps0` | **resolved**: class weakened to A2 + A3 + A4 (A1 dropped); `eps0` a computable trisection from A2 + A3 (program); A2/A3 for the real family are s2-l3 (A)/(B), conditional on notes 15/16 |
| `r66` | `Pi^0_1` hardness | **resolved**: Theorem 1 over `C'`; the co-r.e. half no longer rests on H16 |
| `r67` | incompleteness | **resolved**: Corollary 2 over `C'` |
| `r68` | real field in `C` | **corrected**: the literal bridge is available (s2-l3, conditional on notes 15/16); the barrier cannot decide Newton's field (Propositions 3.1, 3.2); the genuine open content is `Z_Q` |
| `r97` | seven sorries of L5' | **classified**: 2 textbook, 3 quoted/index, 1 remark-only, 1 open (`Q1`); verified by `--sorries` |
| `r98` | witness codimension | **proved**: `2 <= dim V_x <= n-3`, window empty iff `n <= 4`; a necessary condition only |
| `r99` | effective thresholds | **classified**: P2 inherits (H)/`H-H2` and L5'; P3 inherits `H_conv`; no new value |

What is still open, in the parent's terms:

- `Q1`: a rational start of kind P, equivalently the non-emptiness of `Z_Q`. Untouched here, and
  the obstruction of section 3 says the barrier cannot reach it.
- `Q2`: `dim V_x <= n-3` for every rational P start, with a relative P-neighbourhood.
- The rational-parameter question behind `r68`: whether the barrier instance can be taken with
  rational data, which is `Z_Q` again.
- The base facts: A2/A3 for the real family (notes 15/16, hand, under review), `Q_P` and `Q_T`
  (quoted), the limit binary of kind P (index read).

## 7. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-b10-relativization-and-witness-dimension.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-b10-relativization-and-witness-dimension.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: the program's print line
  (`b4-p-parabolic-b10: window, trisection, unique-member and dimension arithmetic checked; the
  barrier uses no A1 (H16 constants dropped; existence stays in A2); C'-bridge and Q1/Q2 open`),
  then `not finished (26 theorems; resting 12 on sorry, 7 on assumptions)`. No false claim.
- `--sorries`: lists exactly the 12 named sorries of the program:
  `membership_is_equality_of_a_computable_real_to_a_rational`,
  `membership_is_pi_one_complete_over_c_prime`,
  `a_consistent_r_e_theory_misses_a_nonhalting_member`,
  `the_real_three_body_field_lies_in_c`,
  `the_orbit_ideal_has_a_finite_rational_basis_and_algebraic_rank_loci`,
  `a_kind_p_orbit_has_a_limit_binary`,
  `a_curve_not_in_a_hyperplane_meets_it_in_finitely_many_points`,
  `parabolic_infinity_has_a_codimension_one_stable_set_in_the_level`,
  `the_stable_manifold_of_parabolic_infinity_accumulates_on_itself`,
  `the_stable_set_is_inside_kind_p`, `a_rational_start_of_kind_p_exists`,
  `every_rational_p_start_has_dim_at_most_n_minus_three`. No other step rests on one.
- `uv run ruff check` on the program: `All checks passed!`; `uv run ruff format --check`: formatted.
- No float run is used. `general_theorem.chem.py --sorries` was not run: no file there changed.

The leaf was not independently checked by a second agent. Under the strict rule it is **not
closed**: `Q1`, `Q2`, the rational-parameter question, and the base facts are open, so
`strict_closed=false`.
