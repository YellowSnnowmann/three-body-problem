# h4-k5-tie-degenerate-arc-cover

Lemma `h4-k5-tie-degenerate-arc-cover` (core k5-tie; node H7/H77 of
[LEAF_B.md](../../LEAF_B.md); the repair of [note 187](../notes/187-b-apsidal-reflection.md)).
Kind: **new-math**.
Program: [h4-k5-tie-degenerate-arc-cover.chem.py](h4-k5-tie-degenerate-arc-cover.chem.py).

**Status: reduced.** Two degeneracies are attacked.

* **U_a** (`nl -> 0`, the merged pair of quadratics): the normalised change of coordinates, the
  `2P+1` independence (both `t^2 != -1` and the collapsed case `t^2 = -1`), the actual right-hand
  side, and the scalar ratios are **proved by hand** (the algebraic parts are program-checked). The
  descent **coverage** is reduced to two precise conditions R1, R2; R2's constants are **not
  computed**, so U_a is not closed.
* **U_b** (`n^2 = l^2, N2 = 0`): the ordered `p`-adic jet sequence is built; O7 and R7c are proved
  independent and the individual killing of their scalars at the `p^(j+1)` level is stated; the
  difference-ten row Q10 is placed below them. The exclusion of U_b is reduced either to the
  difference-**nine** logarithmic obstruction of K4/K5 (**unwritten**) or to the difference-ten row
  after the `a > 0`, arc-variation and `b = 1, d = 1` pole bounds (**open**). So U_b is not closed.

No `sorry` is replaced by a few cases; each names the whole statement it stands for. Under the
repo's strict rule `strict_closed = false`: six named sorries, and several joins are reads.

## Sources, with read / quoted status

| Source | Status | Used for |
| --- | --- | --- |
| [note 187](../notes/187-b-apsidal-reflection.md) sec 1 to 5 | **read** | the chart, the two quadratics, the order-six step, the family |
| [note 129](../notes/129-b-circular-transverse.md) sec 2 to 5, 7 | **read** | normal form, rows, order count, the single tide |
| [note 130](../notes/130-b-near-circles.md) sec 1 to 4 | **read** | difference table, `A_a`, `B_1`, loss rule |
| [note 181](../notes/181-b-cubic-transition.md) sec 2, 5 | **read** | rows one and two, nonvanishing multipliers |
| [note 125](../notes/125-b-descent.md), [note 126](../notes/126-b-four-derivatives.md) | **read in part** | the descent, the ideal quotient, the second digit |
| [r2-g6b-merged-limit-kernel](r2-g6b-merged-limit-kernel.md) | **read in full** | normalised kernel, Result 2, Result 3, Result 4 |
| [r2-g6b-near-coincident-minor](r2-g6b-near-coincident-minor.md) | **read in full** | rank 7, the one-power `1/nl`, the `Q^(a-1)` form |
| [r2-g6b-uniform-reciprocal-bound-descent](r2-g6b-uniform-reciprocal-bound-descent.md) | **read in full** | R1/R2, `delta`, `gamma`, the coverage statement |
| [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) | **read in full** | O7, R7c, the level ordering, Q10 |
| [r3-k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md) | **read in full** | the difference-nine logarithm, K4, K5 |
| [h4-k5-tie-reversible-sign-radial](h4-k5-tie-reversible-sign-radial.md) | **read in full** | the reversible lemma on Sigma |
| [h4-k5-tie-full-formal-tie-space](h4-k5-tie-full-formal-tie-space.md) | **read** | the substrata `F_ord`, `F_a`, `F_b` |
| [h77-degenerate-apsidal-cases](h77-degenerate-apsidal-cases.md) | **read** | U_a, U_b, U_c descriptions; Lemma 1 |
| notes 74, 128, 177, 185, 186, 89, 95, 100, 101 | **quoted only**, through the above | nothing rests on them beyond the named joins |
| Murray-Dermott ch. 2; Arnold-Kozlov-Neishtadt; Witt; Zariski density | **not read** | nothing rests on them |

## 0. The lemma, split

Note 187 sec 1 covers launches with fixed positive lower bounds on `|nl|` and `|n^2 - l^2|`.
The uncovered degenerate launches are `U_a = {|nl| -> 0}`, `U_b = {|nl| >= mu, n^2 = l^2, N2 = 0}`,
and `U_c` (low-spin plunge, outside the model). This lemma attacks `U_a` and `U_b`. Write
`n = k.N`, `l = k.P`, `k` the binary normal, `g_s = (1, -s i, 0)/2`, `G = A(1-u^2) + 2Ju`,
`F = C(1-u^2) - 2Du`, `R = 1+u^2`, with `A = N.g_+`, `C = N.g_-`, `J = P.g_+`, `D = P.g_-`,
and (join J1) `AD + JC = -nl/2`. The two exact identities used throughout are

    A F - C G = nl u,        (n^2 - l^2)^2 + (2nl)^2 = (n^2 + l^2)^2 = rho^4.

Both are program-checked (the first, in cleared form `A F - C G = -2u(AD+JC)`).

## 1. U_a: the normalised quadratics and the change of coordinates

Put `Gh = G/A`, `Fh = F/C`. From `A F - C G = nl u`,

    Fh - Gh = delta u,        delta = nl/(AC).                              (1)

Put `E = Gh + delta u`, so `Fh = E`. The factorisation `E^a - Gh^a = delta u S_a` with
`S_1 = 1`, `S_2 = E + Gh`, `S_3 = E^2 + EGh + Gh^2` is program-checked (the telescoping identity).
The difference of the two same-sign functions is

    psi_a := phi_F^a - phi_G^a = R^(2a-2)(Fh^-a - Gh^-a)
           = -delta u R^(2a-2) S_a / (Gh^a E^a).                            (2)

Dividing by `delta` and letting the two poles merge (`delta -> 0`, so `S_a -> a Gh^(a-1)`),

    psi_a / delta  ->  -a g_a,     g_a = u R^(2a-2) / Gh^(a+1).            (3)

The coordinates of the task are `s_a = c_G^a + kappa^{-a} c_F^a` and
`d_a = (phi_F^a - phi_G^a)/nl`. Because `phi_F^a = kappa^{-a} phi_G^a + kappa^{-a} psi_a`
(with `kappa = C/A`; in the normalised basis `kappa = 1`), and since `psi_a = nl d_a`, the
combination is `s_a phi_G^a + kappa^{-a} (nl c_F^a) d_a + gamma/R^3` with
`s_a = c_G^a + kappa^{-a} c_F^a`, which is the task's `s_a`. In the normalised basis
(`kappa = 1`) this is exactly `s_a phi_G^a + (nl c_F^a) d_a + gamma/R^3`. The change
`c -> (s_a, nl c_F^a, gamma)` is unit lower triangular; this is program-checked as the
algebraic identity `c_G phi_G + c_F (phi_G + psi) = (c_G + c_F) phi_G + c_F psi`.

**Kernel at the merged limit.** At `delta = 0`, `Fh = Gh`, so the two same-sign columns coincide.
The matrix `M~ = [phi_G^a | psi_a/delta | 1/R^3]` has limit `M0 = [phi_G^a | -a g_a | 1/R^3]`
(program-checked leading values `-a u R^(2a-2) Gh^(a-1)`). The kernel of the leading part in the
normalised basis is `c_F^a = -c_G^a` for every `a`, i.e. `s_a = 0`, with `gamma = 0`
(program-checked). In the **raw** basis the same relation reads `c_F^a = -kappa^a c_G^a`
(merged-limit-kernel Result 1). This is the leading cancellation of note 187's A'.

## 2. U_a: the 2P+1 independence

The independence is the input the descent needs. It is stated for general `P` and proved in two
cases.

**Proposition U1 (`t^2 != -1`, distinct simple zeros).** *For that case let `z_1, z_2` be the two
simple zeros of `G`; `z_1 z_2 = -1` and `R(z_j) != 0`. Then the `2P+1` functions*

    f_a = R^(2a-2)/Gh^a,   g_a = u R^(2a-2)/Gh^(a+1)  (a = 1..P),   1/R^3

*are independent modulo constants.*

*Proof.* At a simple zero `z` of `G`, `f_a` has a pole of order `a` with leading coefficient
`R(z)^(2a-2)/Gh'(z)^a`, and `g_a` a pole of order `a+1` with leading coefficient
`z R(z)^(2a-2)/Gh'(z)^(a+1)`; their ratio at order `k` is `rho(z) = z/R(z)^2`. Suppose a
combination is constant. The order-`P+1` pole at `z_1` is `g_P` alone (`z_1 != 0`), so its scalar
is `0`. Order `k` (`2 <= k <= P`) is the pair `f_k` and `g_(k-1)`; the two equations at `z_1` and
`z_2` force both scalars to zero exactly when `rho(z_1) != rho(z_2)`. The identity
`z_1^3 (z_1 R(z_2)^2 - z_2 R(z_1)^2) = R(z_1)^3` (program-checked, using `z_2 = -1/z_1`) gives
`rho(z_1) != rho(z_2)`. Order `1` is `f_1` alone, so `alpha_1 = 0`; then `gamma = 0` by the pole
of `1/R^3` at `u = i`. QED.

This is Result 3 of `r2-g6b-merged-limit-kernel`, whose hand proof covers `t^2 != -1` and whose
`t^2 = -1` case was left to a computation (its program `sorry`). Proposition U1 keeps the hand
proof; the missing case is settled next.

**Proposition U2 (`t^2 = -1`, collapsed double zero).** *Let `t = J/A` and `t^2 = -1`. Then
`G(u) = -A(u-t)^2`, the double zero sits at `u = t = +-i` on the `R`-pole, and the `2P+1`
functions above are still independent modulo constants.*

*Proof.* The factorisation `u^2 - 2tu - 1 = (u-t)^2 - (t^2+1)` and `t^2 = -1` give
`G(u) = A(1-u^2+2tu) = -A(u-t)^2` (program-checked). Take `t = i`; the case `t = -i` is the
reflection `u -> -u`. Write `v = u - i` and `Q(v) = (2i+v)^2 = -4 + 4iv + v^2`, a nonconstant
quadratic (program-checked as a pair identity). With `G = -A v^2` and `R = v(2i+v)`,

    g_a = u R^(2a-2)/Gh^(a+1) = -(i+v) Q(v)^(a-1) (-A)^{-(a+1)} v^{-4},
    f_a = (2i+v)^(2a-2) (-A)^{-a} v^{-2},     1/R^3 = v^{-3} (2i+v)^{-3}.

The `v^{-4}` layer is carried by the `P` functions `g_a`. Their `v^{-4}` coefficients are the
values `-(i) Q(v)^(a-1)|_{v=0}` with the further terms `v^{-3}, v^{-2}, ...` carrying `Q^(a-1)`;
because `Q` is a nonconstant quadratic, the polynomials `Q^0, ..., Q^(P-1)` are independent
(distinct degrees), so the `P` scalars vanish. The `v^{-3}` layer then forces the `1/R^3` scalar
to zero, and the `v^{-2}` layer, whose coefficients are again powers `Q^(a-1)`, forces the `f_a`
scalars. Hence independence. QED.

The program checks the algebraic core of both propositions (the pole-ratio identity, the
factorisation, `Q = (2i+v)^2`, `R = v(2i+v)`); the two Laurent read-offs are the named sorries
`S-poleUa`, `S-poleUa0`.

## 3. U_a: the right-hand side, and the scalar ratios

The two quadratics being near each other, the tie is a relation

    sum_a s_a phi_G^a + sum_a (delta c_F^a) (psi_a/delta) + gamma/R^3 = const + r(u),   (T)

and `r` is "whatever the tie carries beyond the `2P+1` functions". With `M~ d = r` and
`d = (s_a, delta c_F^a, gamma)`, `M~(delta)` is polynomial with `M~(0) = M0` of rank `2P+1`
(Proposition U1, U2), so on `|delta| <= delta_0` the pseudo-inverse `M~^+` is bounded. Then, as
exactly derived in `r2-g6b-merged-limit-kernel` Result 2 (read):

* `s_a = (M~^+ r)_G,a = O(|r|)`, with **no** loss in `nl`;
* `c_F^a = (M~^+ r)_psi,a / delta = O(|r| / |nl|)` and not larger;
* `c_- = -c_+ (1 + O(nl))` holds **iff** `d_G,a / d_psi,a = O(1)`, a condition on `r`: it is
  **false for general `r`** (take `r = phi_G^1`, which forces `c_F = 0`, `c_G = 1`, so `s_1 = 1`
  and `c_-` is not `-c_+` at all).

So the task's phrase "identify the actual right-hand side and scalar ratios" resolves to: the loss
is exactly **one** power of `1/|nl|`, carried only by the **difference** coordinates `c_F^a`, while
the **sum** coordinates `s_a` carry none. In the raw basis the scalar ratio of sign `-` to sign `+`
at degree `a` is `q_a = kappa^a mu^p nu^a` (merged-limit-kernel sec 4, read), with `kappa = C/A`
(unit modulus on the real family) and `mu, nu` the inner-orbit ratios; the kernel condition
`c_F = -c_G` becomes `mu^p nu^a = -1`, a condition on the orbit, **not** implied by `nl -> 0`.
Nothing here needs the ratio to be `-1`.

## 4. U_a: the descent constants and the coverage

The descent of notes 125/126 adjoins the reciprocal `w = 1/q` for each nonvanishing quantity `q`
(`nl`, `n^2 - l^2`, ...). By Lemma 1 of `h77` (read), a rational launch has `q = 0` or
`|q| >= S^{-c}` for a fixed `c` depending on the height exponent `B`; so `|w| <= S^{c}`, a
**polynomial** reciprocal. Whether the descent tolerates that is the exact question of
`r2-g6b-uniform-reciprocal-bound-descent`, whose corrected statement (sec 5, read) is

> **Statement R.** Let `c > 0` be the exponent of Lemma 1 and `eta > 0`.
> (R1) there is no formal arc `x(t)`, `s = t^a`, satisfying the identities of note 125 sec 1 (3)
> with `F = 0`, in which `q` has order `gamma` in `[0, c + eta]` (the other coordinates bounded);
> and (R2) `eps kappa_w < 1` for `eps = c + eta`, with `kappa_w = delta + gamma`, `delta` the
> limit of `deg_w(J_j)/j` and `gamma` the cost in `w`-degree per power of `s` of one division by
> `s`. Then the descent goes through.

For `U_a`, `q = nl`, and the arcs of (R1) are exactly the arcs on which the two quadratics are
near-coincident and the scalars satisfy the relation (T) beyond the `2P+1` functions:

* **(R1) for `U_a` is the `2P+1` independence of sections 1 to 3, at order `ord(nl) = gamma`.**
  On an arc with `nl = t^gamma nl_0`, the tie equation (T) has, after dividing by the lowest
  powers, the leading matrix `M0` of Prop U1/U2, whose rank is `2P+1`. Hence **no** nontrivial
  combination of the `2P+1` functions vanishes, so no formal tie exists on such an arc. This is
  exactly (R1). The independence is proved down to `gamma = 0` (the ordinary case) and covers
  every `gamma` in `[0, c + eta]`, i.e. every arc with `ord(nl)` up to the rational-height bound
  `c + eta` of Lemma 1. (R1) is **proved** up to the two read-offs `S-poleUa`, `S-poleUa0`.
* **(R2) is not computed here.** The constants `delta, gamma` of the physical `J_j` are not in
  notes 125/126. The toy of that leaf shows they are not zero in general; whether
  `eps kappa_w < 1` holds for the physical family is open. Named `S-descUa`.

The rescaling `x -> x S^{-c'}` does not remove the requirement: it moves it into (R1) (Prop 1 of
the descent leaf, proved there). So (R1) is the real content of the coverage, and the polynomial
reciprocal is harmless exactly on the arcs where (R1) holds.

## 5. U_a: exact Sigma and the reversible lemma

On exact `Sigma = {nl = 0, symmetric inner phase}` the two quadratics **merge** (`F = (C/A) G`),
`ord(nl) = infinity`, and (R1) cannot hold. This is not a hidden gap: the reversible lemma
(join J4) shows that **no method of this type can exclude Sigma**. On `Sigma` the clock `J_N` is
T-even and `O(3)`-invariant (Lemma R of `h4-k5-tie-reversible-sign-radial`, sec 4), and
`T x_0 = g x_0` at a symmetric launch, so `J_{N,-p}(x_0) = J_{N,p}(x_0)` (Theorem A, Corollary B),
and reality makes the sigma-pair sum to `2 J_{N,p}(x_0)`: the rows **double**. The tie on `Sigma`
is therefore forced, not accidental. So `Sigma` is exactly the boundary `ord(nl) = infinity` of
(R1), and `U_a` must be treated off the exact symmetric set. This is the case the descent cannot
reach; it is not a case where a claim is false. Named `S-sigma` (a read of J4).

## 6. U_b: the ordered p-adic jet sequence

On `U_b = {n^2 = l^2, N2 = 0}` (so `l = +-n`, `N2 = 0`), the data reduce to `A = C = N1/2`
(program-checked), `nl = +-n^2 != 0`, and the order-six pole pair of note 187 sec 4 is

    P_+ = (n^2-l^2) N1 + 2 nl N2 = 0,    P_- = (n^2-l^2) N1 - 2 nl N2 = 0

(program-checked as the split identities; the vanishing then follows). So the order-six fifth-order
pole dies and the next order is needed. The rows, in the order the equations occur, are as follows.

**Step U_b-1 (the `p^(j+1)` equation comes first).** Since `N(j) + 4 = N(j+1) + 1`
(program-checked), at `t`-degree `l(N(j)+4)` the terms with `j+1` net divisions — the difference-seven
rows relative to `j+1` — give an equation one power of `p` higher than the single tide Q10 (which
has only `j` divisions). So the first equation at this degree is the `p^(j+1)` equation for `j+1`.
The only difference-seven functions are R7c and O7 (join J5).

**Step U_b-2 (O7 and R7c are independent).** *At `u = +i` (and `u = -i`), O7 has a pole of order
five and R7c a pole of order four; the leading coefficient of O7 is proportional to `Y3(i)^2`, and
`Y3(i) = 2w = 2n(1+i) != 0` on `U_b` (program-checked). Hence `alpha O7 + beta R7c = const` forces
`alpha = 0` then `beta = 0`: the two are independent modulo constants.* QED. The leading
coefficient of O7 is nonzero because its generating function is `(1/G_s)(T) . int_0^T W_s(s) ds`
with `W_s R` of pole six at `u = +-i`, so the integral has pole five and `1/G_s` is a nonzero
regular factor there (join J5, the O7 integral, read). Named `S-poleUb`.

**Step U_b-3 (individual scalar killing at `p^(j+1)`).** The `p^(j+1)` equation forces **each** of
the R7c, O7 scalars to `0 mod p` **separately**: a relation `sum_i c_i Phi_i = 0 mod p` with some
`c_i != 0` would leave `(sum_i c_i Phi_i)/p` in the next (`p^j`) equation, bringing in the next
`p`-adic digits of Lucas and of `B0(G^p)` with no controlled shape; when each `c_i = p c_i'`, the
`p^j` equation receives `c_i' Phi_i'` with `Phi_i' = D Phi_i` fixed (join J5, the level argument,
read).

**Step U_b-4 (difference ten).** Only after U_b-3 does the `p^j` equation exist, and it contains
the single tide Q10. Its `R^-9` coefficient at `u = +-i` is `105 c M_(p+4) n^4 N1`, with
`Q10+ = Q10- = -4 n^4 N1` (program-checked from `w^4 = -4n^4` on `U_b`), nonzero since
`n^2 >= mu > 0` and `N1^2 >= n^2`. Its pole is order nine. **Q10 is not leading.**

**The two routes for the U_b exclusion.**

* **Route (A), the difference-nine logarithm (K4/K5).** At `a = 0`, the second `p`-adic digit of
  the leading rows at order `N(j+1)` contains the fixed term `g D_bar (log G - log G(0)) H_+`,
  with a branch point at the zeros of `G` (join J5, `r3-k9-uc-ub-order-eight-nine-rows` sec 6.1,
  6.2). Every other term of valuation `-j` there is meromorphic at those zeros **provided** K4
  (the arc-variation and lower rows are meromorphic) and K5 (the second-digit equation lifts to
  characteristic zero). Then, since the `u`-coefficient of `Y3^2 + c R^2` is `4nl != 0`, the
  coefficient of the logarithm is not zero, and `J = 0` fails at order `N(j+1)` **below** Q10.
  This excludes `U_b` whenever `alpha != gamma`, `A != 0`, `nl != 0`. **K4 and K5 are unwritten**
  (the k9 leaf calls the argument a gap and warns it would exclude every launch with `alpha !=
  gamma`, `A != 0`, `nl != 0`). Named `S-logUb`.
* **Route (B), continue to Q10.** If (A) is not taken, Q10 is the survivor after the scalars of
  R7c, O7 vanish. To use it one must first prove (join J5, the open items of the order-ten-row
  leaf): (i) the `a > 0` rows at difference ten; (ii) the arc-variation rows add no pole nine;
  (iii) the `b = 1, d = 1` rows have pole at most eight at **every** point (shown at two points
  only). Then Q10, with fixed nonzero scalar and pole nine, is the top row and the equation is
  inconsistent. **All three are open.** Named `S-logUb`.

Because Q10 is not leading, calling order ten "the obstruction" is wrong: R7c and O7 live at
difference seven, one level above Q10. The parent `U_b` case therefore stays open.

## 7. The next-minimal-jet rule

If at the minimal difference `rho` every present scalar is `0 mod p`, the equation does **not**
declare success: each scalar `c_i = p c_i'` and the next equation contains `sum_i c_i' Phi_i'`
with `Phi_i' = D Phi_i` fixed, so a **new** minimal jet is exposed and the induction continues.
This is the rule that the earlier "premature Q10" pass violated (it treated all difference-ten rows
at one level). Applied here: if the first fixed coefficient at difference seven vanishes at a
selected prime, the analysis moves to the next minimal jet (the next `p`-adic digit of O7/R7c),
exactly as `r3-k9-uc-ub-order-ten-row-J5` sec 3.2 requires, rather than declaring the row absent.
The program checks the level arithmetic `N(j) + 4 = N(j+1) + 1`.

## 8. What is proved, read, and open

**Proved by hand** (algebra program-checked): the cross identity and `rho^4`; the normalised
quadratics and the `psi_a` telescoping identity; the `s_a`/`d_a` change of coordinates; Proposition
U1 (`t^2 != -1`) and Proposition U2 (`t^2 = -1`) for the `2P+1` independence, modulo the two
Laurent read-offs; the U_b data `A = C = N1/2`, the vanishing order-six pole pair, `w^4 = -4n^4`,
`Q10 = -4 n^4 N1`, and the level ordering.

**Reduced to precise statements** (open): (R2) `eps kappa_w < 1` (`S-descUa`); the K4/K5
difference-nine logarithm (`S-logUb`); the `a > 0`, arc-variation and `b = 1, d = 1` pole bounds
(`S-logUb`); the exact-Sigma reversible case (`S-sigma`, read).

**Read joins** (no program checks them): J1 (chart and `AD+JC = -nl/2`), J2 (order rules), J3 (the
radial scalar is `kappa_p e_1(t^p)`, optional), J4 (reversible lemma on Sigma), J5 (O7/R7c poles,
level ordering, the difference-nine logarithm, K4/K5), J6 (the descent and the rational height).

**Named sorries** (exactly six; `--sorries` lists them): `S-poleUa`, `S-poleUa0`, `S-poleUb`,
`S-descUa`, `S-logUb`, `S-sigma`.

## 9. Program and checks

    uv run chemlean three_bodies/leaves/h4-k5-tie-degenerate-arc-cover.chem.py
    -> h4-k5-tie-degenerate-arc-cover: polynomial identities verified
       ...: not finished (28 theorems; resting 6 on sorry, 8 on assumptions)

    uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-degenerate-arc-cover.chem.py
    -> lists S-poleUa, S-poleUa0, S-poleUb, S-descUa, S-logUb, S-sigma (exactly six).

The "8 on assumptions" are the `given` blocks (`E = Gh + delta u`, `z_1 != 0`, `N2 = 0`) and the
pair arithmetic. No float is used. I ran `chemlean` and `--sorries` on this file only; the full
suite, ruff and `--sorries` on `general_theorem.chem.py` belong to the final judge. No round-1/2/3
leaf, note, main checkout or chemlean was touched; only the two files named at the top were written.

## 10. Files

Wrote only `three_bodies/leaves/h4-k5-tie-degenerate-arc-cover.md` and
`three_bodies/leaves/h4-k5-tie-degenerate-arc-cover.chem.py`.
