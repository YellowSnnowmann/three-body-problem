# h4-k9-uc-selected-prime-transfer-and-carry: the census, corrected; the transfer chain; the apsidal obstruction

Leaf `h4-k9-uc-selected-prime-transfer-and-carry` (serves k9-uc, the `U_b` branch of H77/H774).
Kind: reduction. Program:
[h4-k9-uc-selected-prime-transfer-and-carry.chem.py](h4-k9-uc-selected-prime-transfer-and-carry.chem.py)
(exact integer and rational arithmetic and the finite census; `uv run chemlean` and `--sorries` run
on this file only).

**Status: reduced.** This pass keeps the transfer chain of the previous pass and adds three things,
one of which corrects a factual claim of the previous pass.

1. **The census is corrected.** The previous pass's "538-shape vocabulary, 436 with `a = 0`" is
   **not** the census of note 129's recursion: it counts tuples that include the total small-variable
   degree `k`, allows `loss` up to `10` (instead of the two-valued flag `loss ∈ {0,1}` of note 129
   sec 2), omits the outer-bracket cap `d <= r+b-1`, and omits the eccentricity/tilt parity
   `Lp ≡ k_e (mod 2)`. With the **proved** caps of `h4-k9-uc-row-universe-complete` (its section 3,
   no `sorry`) the census at `Δ <= 10` is **659 rows, 41 at the first-digit window `Δ <= 6`**
   (program). The finiteness half of the census is re-proved with these caps; the previous count is
   withdrawn.
2. **`(Q-fixed)` and `arc-supplies` are not independent gaps of this lemma.** `(Q-fixed)` is settled
   by the sibling `h4-k5-tie-qfixed-quantifier` (stated `proved-conditional`; its residual is the
   apsidal adaptation `J4ap`, not the quantifier). `arc-supplies` is the reduction-consistency face
   of the same second-digit statement (`K5`) that the census already carries. So the named steps fall
   from five to **three**: the census (with the assembly), the term classification `S2`, and the
   `a > 0` band.
3. **A precise obstruction, new.** The census and `S2` are read from note 129 sections 2 to 4 and 7,
   whose standing hypotheses (note 129 section 1) include `√K ≤ w ≤ √(3K)` for the outer radial
   velocity `w = e·z`, plus the three lower bounds (1) there. The **exact apsidal set `U_b` has
   `w = 0`** (`Y·V = 0`, and `Y·V = R s w`). So the row calculus is invoked at a point of its own
   degenerate locus, and the reading is **unlicensed** there, not merely unproved. This is the
   content of `J4ap` (`h4-k5-tie-qfixed-quantifier` section 6) and of the "cannot be note 125
   verbatim" step of `h4-k9-uc-arithmetic-descent-carry` section 1, restated here for the row
   calculus rather than for the descent engine.

**Not closed:** the three named steps and a second-agent check. Strict closure: **no**.

## Joins made by reading (no program checks these)

* **J1. The budget and the recursion (note 129 sec 2).** Read. `chi = delta^-1[(1-M)H1 + {Z0,chi}]`,
  `f J = Z0 + M H1 - {Z0,chi}`, and the surviving-row inequality
  `2r+b+3a+2(L-p+b+a)+3loss+d <= 6` of (2). It contains no `j`.
* **J2. The leading rows and the exact division (note 129 sec 4).** Read. At order `N(j+1)` the
  leading rows are the `r=1,L=p` (order `N-1`), `r=1,L=p+2` and `r=3,L=p` rows; each `f B` division
  is by `sigma i p` at the circle; the `r=3` coefficient is "integral at `p` and independent of `j`,
  since the input `H1` is fixed before any of the `j` divisions"; `p^j J` is integral through `N`
  and vanishes mod `p` below `N-1`.
* **J3. `(Q-fixed)` (note 125 secs 2,4; sibling `h4-k5-tie-qfixed-quantifier`).** Read. The
  interface (ID1)-(ID4) there yields one arc over `K` fixed before any prime, `B(A)` a fixed finite
  set, and a selected prime outside it (Schur). Its residual `J4ap` is the apsidal adaptation, which
  is the same open statement as the census below (section 5).
* **J4. The apsis fixes `w = 0` (note 129 sec 1; `h4-k9-uc-arithmetic-descent-carry` sec 1).** Read.
  `w = e·z` with `e = Y/R`, `z = V/s`, `s = R^{-1/2}`, so `Y·V = R s w`; the apsis `Y·V = 0` gives
  `w = 0`. Note 129 section 1's standing hypothesis is `√K ≤ w ≤ √(3K)`.
* **J5. The chart and the two quadratics (note 187 sec 2).** Read. `Y(u) = (1-u^2)N + 2uP`,
  `R = 1+u^2`, `aT = u+u^3/3`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`, `A = N.g_+`, `C = N.g_-`,
  `J = P.g_+`, `D = P.g_-`; the minus branch is `F(u)`, not `F(-u)`; the axes are the oriented
  binary axes, `n = N_3`, `l = P_3`.
* **J6. The exact `U_b` hypotheses (note 187 secs 1,2; `h4-k9-uc-ub-monodromy-nonzero` sec 0).** Read.
  `N2 = 0`, `l^2 = n^2`, `nl != 0`, `N1 != 0`, `Dbar != 0`; `N1^2+N2^2 = 1-n^2`; `0 < n^2 <= 1/2`.
* **J7. The term classification `S2` (note 129 secs 4,7; `h4-k9-uc-ub-monodromy-nonzero` Lemma 9).**
  Read. Every term of the second-digit identity other than the plus leading logarithm is rational in
  `u`, a single time-convolution (constant residue), or a data-derivative of the outer Kepler flow;
  its monodromy at a zero `u0` of `G` is zero or a constant.
* **J8. The row-shift identity (note 129 secs 2,4).** Read. A surviving row has `J0+b = j+loss`, so
  `x = J0+b-j-loss`, `J0 = n-1+x+loss-b`, `B0 = d/dT`, each `f B` bracket acts as `-B0`; the row's
  generating function over `n` is `B0^{n-1}` of a fixed function.
* **J9. The assembly `S1a` (`h4-k9-uc-characteristic-zero-lift` S1a; `r2-g6b` join 6).** Read. The
  `n`-equations with `T^n/n!` package into one analytic identity `sum_i u_i phi_i(T) = P(T)`.
* **J10. Schur's theorem.** Proved in the sibling `h4-k5-tie-qfixed-quantifier` section 3; used only
  to know a selected prime outside the finite `B(A)` exists.

## Sources, with read or quoted status

| Source | Status |
| --- | --- |
| Note 129 sections 1 to 7 | **read in full** (this pass) |
| Note 187 sections 1 to 5 | **read in full** (this pass) |
| Note 125 sections 1 to 7 | **read** |
| Leaves `h4-k9-uc-row-universe-complete`, `h4-k9-uc-ub-monodromy-nonzero`, `h4-k9-uc-characteristic-zero-lift`, `h4-k9-uc-arithmetic-descent-carry`, `h4-k5-tie-qfixed-quantifier`, `r3-k5-tie-wieferich-per-prime-audit`, `r3-k9-uc-ub-order-eight-nine-rows` | **read** |
| Previous pass of this leaf (`.md`, `.py`), `H-README.md`, `H-ROUND3.md`, `LEAF_B.md` (H/H6/H7) | **read** |
| Notes 74, 126, 127, 130, 181, 186, and the other `h4-k9-uc-*` leaves | **quoted only**, through the leaves above; nothing here rests on them |

No outside paper is used. No float appears anywhere; every number below is an exact integer or
rational. The census is re-enumerated in the program and cross-checked against the independent
`659 / 41` of `h4-k9-uc-row-universe-complete` section 9 (plain integer Python, `/tmp`, not
chemlean).

## 0. The lemma, stated exactly

Fix rational inner masses `α, γ > 0` with `α+γ = 1`, `α != γ`, a mass scale `c > 0`, `K = 1+c`, and
`μ > 0`. Let `U_b` be the exact apsidal family of note 187 section 1: exact rational data of height
at most `S^B`, `E <= -1/4`, `Y·V = 0`, `μ <= T`, `μ <= ρ²`, `|z| <= 1/μ`, and `|nl| >= μ`. Put
`n = k·N`, `l = k·P` with `N = Y/|Y|`, `P = V/|V|`.

**Lemma (transfer and carry).** Assume `(Q-fixed)` (J3); the **census** `S1` of section 1, read as
its two halves: the **finite shape vocabulary** of 1.2 (a theorem here), the **`n`-free scalars** of
1.3 (read), and the **assembly** `S1a` (J9, read); the term classification `S2` (J7); and the
`a = 0` band. Then `J = 0` cannot hold on any algebraic arc `A` in `{n² = l²}` through exact `U_b`
with `nl != 0`, `N1 != 0`, `α != γ`. Hence no exact `U_b` launch of the family is a tie,
including at the boundary `n² = 1/2`.

Equivalently, the lemma establishes the no-arc theorem `D4` of
`h4-k9-uc-characteristic-zero-lift`: "no convergent algebraic arc through exact `U_b` has `J = 0` to
all orders". `D4` is what the carry `h4-k9-uc-arithmetic-descent-carry` consumes to produce the
no-near-tie conclusion `C1`.

The proof is sections 1 to 4. Section 1 is the census. Section 2 is the transfer, which consumes it.
Section 3 is the H772 carry to exact `U_b`. Section 4 locates the obstruction.

## 1. The census `S1`, corrected

### 1.1 The previous count is not the note-129 census

The previous pass enumerated `(r,b,a,Lp,k,loss,x,d,e)` under
`Δ = 2 Lp + 2r + 3b + 5a + 3loss + d + e + 3x <= 10`, with `loss` in `0..10`, `d` in `0..10`, and
`k` in `max(0,-Lp) .. b+a`, and reported 538 tuples (436 with `a = 0`). That object is **not** the
census of note 129's recursion:

* it carries the total small-variable degree `k = k_e + k_n` as a free coordinate, so it counts the
  same shape many times over;
* it allows `loss` up to `10`, whereas note 129 section 2 defines `loss` as the two-valued flag "an
  extra factor `p` divides the initial component, write `loss = 1`, otherwise use zero";
* it allows `d` up to `10`, whereas `d` counts outer brackets between two tide-bearing terms, so
  `0 <= d <= r+b-1` (note 129 section 2);
* it imposes the parity rule "`k = 0` forces `Lp` even", not the eccentricity parity
  `Lp ≡ k_e (mod 2)` of `h4-k9-uc-row-universe-complete` section 2.

The program prints both objects side by side and they are different sets; the previous 538 is
withdrawn as a census count.

### 1.2 The corrected census

Adopt the row data and the **proved caps** of `h4-k9-uc-row-universe-complete` section 3 (its
program has no `sorry`): a row is `(r,b,a,Lp,k_e,k_n,loss,x,d,e)` with

    r >= 1;  b,a,x,d >= 0;  loss ∈ {0,1};  e even, e > 0 only if b >= 1;
    k_e + k_n <= b+a;  Lp >= -(k_e+k_n);  Lp ≡ k_e (mod 2);  0 <= d <= r+b-1;
    Δ = 2Lp + 2r + 3b + 5a + 3 loss + d + e + 3x <= 10.

**Census Lemma (S1, finiteness half).** The solutions of this system are a fixed finite set, the
same for every index `n = j+1`, with every coordinate bounded by a constant free of `j` and `n`.

*Proof.* The budget `Δ <= 10` together with `Lp >= -(k_e+k_n) >= -(b+a)` gives
`Δ >= 2Lp + 2r + 3b + 5a >= b + 3a + 2r`, so `b + 3a + 2r <= 10`; hence `r <= 5`, `a <= 3`,
`b <= 10`, and then `e <= 10`, `3x <= 10`, `d <= r+b-1 <= 14`, `k_e + k_n <= b+a <= 13`. These are
exactly the loop bounds of the program's `universe`, so the enumeration is exhaustive **by
construction**, not by a widening check. The set depends on no `j` and no `n`, because the system
mentions neither. The program enumerates **659** rows at `Δ <= 10` and **41** at the first-digit
window `Δ <= 6`, by `Δ` `[0,0,1,1,4,12,23,47,97,170,304]`, identical to
`h4-k9-uc-row-universe-complete` section 4. QED.

The corrected finiteness is what the transfer consumes; the exact total is not load-bearing (any
fixed finite vocabulary serves), only that the vocabulary is finite and `n`-free.

### 1.3 The one remaining census input: the scalars are `n`-free

The finiteness of the **vocabulary** is a theorem (1.2). The transfer additionally needs that each
surviving shape carries **one** unknown scalar and that this scalar is `n`-free. This is the part left
open by note 129, which states it only for the `r=3` coefficient ("independent of `j`, since the
input `H1` is fixed before any of the `j` divisions", J2). The structural reason it holds for every
shape:

* the scalar of a shape is a coefficient of the Neumann recursion `chi = delta^-1[(1-M)H1 +
  {Z0,chi}]`, whose input `H1` and `Z0` are fixed before any of the `j` exceptional divisions
  (J1, J2), so the recursion output carries no `j` and no `n`;
* the `n`-dependence of a row sits in the shape `B0^{n-1}` and in the factor `(-1/(σi))^n`, both known
  and `n`-free as unknowns (J8).

The `n`-indexed equations are the Taylor coefficients of one fixed function (`J9`, the assembly
`S1a`). Together with 1.2 this makes the second-digit system `A u = b` with finitely many `n`-free
columns `phi_s` and one `n`-free unknown per column, the `n`-th row the `n`-th Taylor coefficient of
`sum_s u_s phi_s - P`.

**This `j`/`n`-freeness is the single census input that is not a theorem here** (named step `S1`).
The program's `shape_scalars_are_j_free` names it; the correction of 1.1 is what makes the
surrounding enumeration honest (the previous pass enumerated a different set, so its finiteness
argument, while true of that set, was evidence about the wrong object).

## 2. The transfer chain

The census of section 1 makes the transfer a finite linear-algebra statement. It is the `K5`/`D4`
content of the sibling leaves; it is reproduced here because the lemma is the transfer.

**Lemma 2.1 (rank off a finite set).** Let `A` be the second-digit coefficient matrix over the
number field `K`, with finitely many (`n`-free) columns and `M` rows or infinitely many; let
`r = rank_K A`. There is a nonzero `r x r` minor `δ(A)`. For every prime `p` outside the finite set of
prime divisors of `δ(A)` and of the arc denominators, `rank_{F_p} A = r`. *Proof.* The chosen minor
is a unit at `p`, so `rank >= r`; every nonzero mod-`p` minor reduces from a nonzero minor over `K`,
so `rank <= r`. QED. The program checks the model `[[2,1,0],[1,3,1],[0,1,2]]` (determinant 8, rank 3
mod every prime `p < 200`, `p != 2`).

**Lemma 2.2 (a characteristic-zero solution reduces mod `p`).** Let `δ(A)` be a nonzero `r x r`
minor of `A` on pivot columns `I` (Lemma 2.1, `r = rank_K A`), and let `B(A)` be the finite set of
prime divisors of `δ(A)` and of the arc denominators. For `p` outside `B(A)`, a solution of
`A u = b` over `K` may be taken supported on `I` with denominators dividing `δ(A)` (Cramer), so it
reduces to a solution of `A u = b` mod `p`. *Proof.* Since `b` lies in the column space of `A`
(there is a solution) and the pivot columns `I` are a basis of that space, `b` lies in their span;
set every non-pivot coordinate of `u` to zero and solve the square subsystem `M s = b` on `I`. Its
solution is `adj(M) b / δ(M)` in `O_{K,p}` because `δ(M) = δ(A)` is a unit at `p`. QED. This is the
one-prime direction the contradiction uses; the reverse direction (mod-`p` solution for infinitely
many `p` gives a `K`-solution) is **not** claimed here and is supplied solely by Lemma 2.3.

**Lemma 2.3 (compactness, infinite rows).** If the reduction of `A u = b` is consistent mod `p` for
infinitely many `p` outside a finite set, then it is consistent over `K`. *Proof.* Lemma 2.1 fixes
`rank_{F_p} A = r` off a finite set; mod-`p` consistency gives `rank_{F_p}[A|b] = r`, i.e., every
`(r+1)`-minor of `[A|b]` vanishes mod `p`. A nonzero element of `K` is divisible by only finitely
many primes, so every such minor vanishes in `K`, whence `rank_K[A|b] = r`. QED. The program checks
an inconsistent `3 x 2` model that stays inconsistent at every prime `p < 200`, `p != 3`, and becomes
consistent at `p = 3`.

**Lemma 2.4 (the chain stops).** A decreasing sequence of nonempty affine subspaces of the finite
space `K^M` has eventually constant dimension, and nested affine subspaces of equal dimension are
equal; hence one point lies in every member. *Proof.* Dimension is a nonincreasing sequence of
nonnegative integers. QED. The program checks a stabilizing chain.

**Proposition 2.5 (the transfer).** Assume the census `S1` (section 1: finite vocabulary 1.2,
`n`-free scalars 1.3, and the assembly `S1a` = J9) and `S2` (J7). If `J = 0` on the arc `A`, then
the second-digit system has one `K`-solution `u*` serving every `n`, and hence the analytic identity
`sum_i u*_i phi_i(T) = P(T)` holds near `T = 0`, with `P` a polynomial of degree at most one.
*Proof.* Under `J = 0` the coefficient whose vanishing is the second-digit equation vanishes
exactly; expanding it `p`-adically, the first-digit carry is removed and the residual second digit,
reduced mod `p`, is a solution of the relaxed system `A u = b` at every selected prime outside the arc
denominators. (This is the `arc-supplies` face — the second-digit consistency of `K5`, not a separate
hypothesis; the relaxation only enlarges the solution set of the same linear system, so a solution of
it still yields the identity.) The selected primes are infinite (J10), so Lemma 2.3 gives a
`K`-solution. The solution sets `S_n` are nested nonempty affine subspaces of the fixed `K^M`
(the finite, `n`-free column set of 1.2 and 1.3), so Lemma 2.4 gives one point in every `S_n`.
Package the `n`-equations as Taylor coefficients (`S1a` = J9) to get the identity. QED.

## 3. The H772 carry to exact `U_b`, including the boundary `n² = 1/2`

The program checks the exact algebra; the analytic monodromy is the read `S2` (J7) and the sibling
`h4-k9-uc-ub-monodromy-nonzero`.

**3.1 The disjoint-zero comparison (exact).** The H772 identity is `C G - A F = 2u(CJ + AD)`
(program). For `G = -A u² + 2J u + A` and `F = -C u² - 2D u + C`,
`Res(G,F) = -4(AD + JC)²` (program, Sylvester formula), so `G` and `F` share a zero **exactly** when
the single scalar `AD + JC` vanishes. At the apsis, in the binary axes, `AD + JC = (N1P1 + N2P2)/2`
with zero imaginary part, and `N1P1 + N2P2 = -N3P3 = -nl` (program); on exact `U_b` `nl = ±n² != 0`,
so `AD + JC != 0` and the two quadratics have no common zero. Directly, `N2 = 0` gives `A = C = N1/2`
hence `G - F = 2uP1` with `P1 = -nl/N1 != 0` (program); a common zero would need `u = 0`, but
`G(0) = A != 0`. At a zero `u0` of `G`, `F(u0) = -2P1 u0 != 0` (program). The zeros are not at
`u = ±i` (the discriminants `A²+J² = P1J` and `C²+D² = P1D` are nonzero), so `T'(u0) != 0` and a small
loop about `u0` is a small loop about `T(u0)`; the minus-branch logarithm is analytic there.

**3.2 The distinguished logarithm is nonzero (exact).** With `N_+(u) = C_+ R² + Dbar Y3²` and
`H_+ = N_+/R⁵`, the `u`-coefficient of `N_+` is `4 nl Dbar`, independent of the unknown `C_+`
(program). Since `nl != 0` and `Dbar != 0`, this is nonzero; the separating functional
`ell(phi) = lim_{u→i}(u-i)⁵ phi(u)` gives `ell(H_+) = Dbar nl/4 != 0`.

**3.3 The monodromy contradiction.** By `S2` every term of the identity of Proposition 2.5 other
than the plus leading logarithm has monodromy zero or a constant in `u`; the plus logarithm
contributes `2πi κ_+ H_+(u)`, a nonzero function direction. Applying `ell` kills the constant and
gives `2πi κ_+ Dbar nl/4 != 0`. But a polynomial in `T` has zero monodromy. Contradiction; hence
`J != 0` on `A`.

**3.4 The boundary `n² = 1/2`.** On exact `U_b`, `N1² Q = 1 - 2n²` with `Q = P2²`, so `Q = 0` is
exactly `n² = 1/2`. There `N1² = 1/2`, `nl = ±1/2`, `Dbar nl/4 = ±Dbar/8 != 0`, and `P1 = -nl/N1 != 0`
(program). Every input of 3.1 to 3.3 is a unit, so the boundary is covered; the earlier draft's
strict range `0 < n² < 1/2` came from the withdrawn reading of the minus branch as `F(-u)`.

**3.5 Why the rank-5 H772 certificate is not the route.** On `U_b` the order-six tie determinant
`8 i nl (n² - l²)` vanishes (program), so the rank-5 certificate of H772 gives no contradiction
there. The carry uses only the disjoint-zero part of H772 (3.1), which survives at `n² = l²`.

## 4. The obstruction

### 4.1 The transfer chain is complete given the census

Given `S1` (finite vocabulary 1.2, `n`-free scalars 1.3, assembly `S1a`), `S2` and `(Q-fixed)`,
Proposition 2.5 and section 3 close the lemma: `J = 0` is
impossible on any arc in `{n² = l²}` through exact `U_b`. The only inputs that are not finite algebra
are `S1` (the census) and `S2` (the term classification); `(Q-fixed)` is the sibling's
`proved-conditional` theorem (J3), and `arc-supplies` is folded into `S1` (Proposition 2.5).

### 4.2 The precise obstruction: the reads are unlicensed at `w = 0`

The census (section 1) and `S2` (J7) are read from note 129 sections 2 to 4 and 7. **Every one of
those sections is derived under the standing hypotheses of note 129 section 1**, among them

    √K ≤ w ≤ √(3K),        w = e·z = the outer radial velocity.

The exact apsidal set has `w = 0` (J4: `Y·V = R s w`, and `Y·V = 0`), so the whole family lies outside
`√K ≤ w`. Since `S2` is the statement that "every term other than the plus log is rational, a single
convolution, or an arc variation" — i.e. the **row calculus** `K4` of note 129 sections 4 and 7 — the
census and `S2` are invoked at a point of their source's own degenerate locus.

This is not a new worry invented here; it is the recorded reason the carry
`h4-k9-uc-arithmetic-descent-carry` section 1 cannot be note 125 verbatim ("the apsidal family is the
degenerate locus of notes 125/126/129/186"), and it is the open step `J4ap` ("the apsidal adaptation
exists") of `h4-k5-tie-qfixed-quantifier` section 6. What is new here is the location: the degeneracy
is not only in the descent engine (the note-125 commutative algebra) but in the note-129 **row
calculus** that the census and `S2` encode.

Consequences, stated plainly:

* A reader may **not** treat the census or `S2` as licensed by note 129 at `U_b`. Either the row
  calculus is re-derived in the apsidal chart (`w = 0`), or the transfer lemma's hypotheses are not
  met on `U_b` and the lemma is vacuous there.
* The bound `√K ≤ w ≤ √(3K)` is not used in the *proof* of the budget (2) of note 129 section 2
  (that is a frequency count) and not in the local monodromy at `u0` (sibling leaf Propositions 4 to
  8 are exact algebra). The open content is the **coverage** `S1-S3` of
  `h4-k9-uc-row-universe-complete` section 7 — that the enumerated rows are exactly the second-digit
  contributions — which is precisely what note 129 derives with `w != 0`.

### 4.3 What the transfer contributes, and what it does not

**It gives.** Given the census (section 1), `S2`, and `(Q-fixed)`, no algebraic arc in `{n² = l²}`
through exact `U_b` has `J = 0` to all orders. This is the no-arc theorem `D4` the carry consumes; it
is at order `N(j+1)`, one `p`-adic digit down, and uses neither the order-ten pole nor the rows
`O7`, `R7c`, `V4`.

**It does not give.** (1) A licence for the note-129 reads at `w = 0` (section 4.2). (2) The
dynamical conclusion (that is the carry and notes 185/186). (3) The `a > 0` (`s³`) band. (4) `U_a`
(`nl -> 0`), `U_c` and `Σ` (`nl = 0`). (5) A second-agent check.

## 5. Named steps, residuals, checks

Named `sorry` steps (`--sorries` output, exact, listed with the program):

* **S1** (`second_digit_census_and_assembly`). The second-digit system is `A u = b` over `K` with
  finitely many `n`-free columns and `n`-free unknowns, and the `n`-equations are the Taylor
  coefficients of one fixed function (the assembly). Finiteness of the vocabulary is a theorem
  (section 1.2, program); the `n`-freeness of the scalars and the assembly are the read (J8, J9,
  and note 129 sec 4 for the `r=3` coefficient). This is the open core, and, by section 4.2, its
  note-129 source is unlicensed at `w = 0`.
* **S2** (`term_classification_monodromy`). Every term of the second-digit identity other than the
  plus leading logarithm has zero or constant monodromy at a zero `u0` of `G` (note 129 secs 4, 7;
  `h4-k9-uc-ub-monodromy-nonzero` Lemma 9; read).
* **a>0** (`a_positive_band_is_open`). The `a > 0` (`s³`) rows carry `1/G_sigma`, whose time
  integrals branch at `u0` with unknown-coefficient residues, so the fixed logarithm is not isolated
  there (note 129 sec 7, read). The lemma is stated at `a = 0`.

Three steps, down from the previous pass's five: `(Q-fixed)` is settled by
`h4-k5-tie-qfixed-quantifier` (cited, not re-proved), and `arc-supplies` is the reduction-consistency
face of `S1` (Proposition 2.5), not an independent gap.

Residuals outside the named steps:

* **R1.** The axis/phase convention `A = (N1-iN2)/2`, `C = (N1+iN2)/2`, `g_±`, and the identification
  `n = N_3`, `l = P_3` in the binary axes; inherited from note 187 sec 2 and h77 join 3, used but not
  independently checked. Only sign-free facts (`A = C = N1/2`, `AD+JC = -nl/2`) load on it.
* **R2.** The parent leaves' own read joins (note 129 secs 2,4,7; note 187 sec 2) are inherited.
* **R3.** No second-agent check of the whole argument.

Checks run (branch `h-polar-leaves`):

```text
$ uv run chemlean three_bodies/leaves/h4-k9-uc-selected-prime-transfer-and-carry.chem.py
corrected census (window 10): 659 rows, 41 first-digit
previous object: 538 tuples (a different set: True)
transfer chain, H772 carry, and the apsidal degeneracy checked
...: not finished (16 assertions, 25 theorems; resting 3 on sorry, 9 on assumptions)   [exit 0]

$ uv run chemlean --sorries ...chem.py
... the same counts, and exactly the three named steps S1, S2, a>0.

$ uv run ruff check ...chem.py ; uv run ruff format --check ...chem.py
All checks passed!  /  1 file already formatted
```

The `on assumptions` are the `given` blocks: the exact chart and `U_b` relations of the hypotheses,
not hidden steps. The program checks only exact integer and rational algebra, finite linear algebra,
the finite census and the apsidal identity `Y·V = R s w ⟹ w = 0`. The corrected census was
cross-checked against the independent `659 / 41` of `h4-k9-uc-row-universe-complete` section 9. No
float appears anywhere. Only this leaf's `.md` and `.chem.py` were written; no round-1/2/3 leaf, note,
chemlean source or other worktree was touched; nothing was committed.
