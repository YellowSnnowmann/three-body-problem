# h4: from the exact U_b contradiction to the Laurent-arc exclusion

Leaf `h4-k9-uc-logarithm-descent-assembly` (serves k9-uc, the U_b descent required
by H774). Kind: new-math. Program:
[h4-k9-uc-logarithm-descent-assembly.chem.py](h4-k9-uc-logarithm-descent-assembly.chem.py)
(16 theorems, no false claim; 3 named `sorry`).

**Status: proved-conditional.** The assembly from the order-nine second-digit
obstruction to the Laurent-arc exclusion (R1) is shown in full at exact `U_b` with
`0 < n^2 < 1/2`, given the named `sorry` steps S1 to S3 and the read joins below. The
reciprocal bookkeeping (R2) is settled: for `U_b` there is nothing to spend, because
the obstruction is carried by `nl` and not by `n^2-l^2`; and the literal
reciprocal route is *shown to fail* at the height exponent in its model ring. Strict
closure is **no**: three `sorry` steps, several read joins, the boundary `n^2 = 1/2`,
and the arc-before-prime quantifier remain.

This leaf supplies no dynamical conclusion on its own. It converts one arithmetic
contradiction into the arc statement that the H774 descent consumes.

## Joins made by reading or by hand (no program checks them)

* **J1.** Note 125 sections 1 and 3 (read in full): `F = sum s^j J_j` with `J_j`
  polynomials of degree `O(j+1)` in the bounded coordinates; the identity set (3); and
  the Claim that `F` is a unit in `Ohat[1/s]`, whose failure produces a convergent
  algebraic arc with `F = 0`. This leaf uses the arc as the object to exclude.
* **J2.** Note 126 section 4 (read): the height descent with subpower coordinates, and
  the substitution `s = sigma^m` used in the rescaling argument.
* **J3.** Notes 186 section 4 and 187 sections 1 to 4 (read in full): the apsidal
  family, the chart `Y(u) = (1-u^2)N + 2uP`, `R = 1+u^2`, `aT = u+u^3/3`,
  `Y3 = n(1-u^2)+2lu`, and the adjoined reciprocals of `nl`, `n^2-l^2`, the squared
  projection onto the binary plane and the tilt numerator. Note 187 section 2 imposes
  `w = Y.V = 0` on the arc.
* **J4.** Note 129 sections 4, 5 and 7 — **quoted only** in this pass; read in full by
  the leaves cited in J5 and J6. The leading rows at order `N(j+1)`, the second
  `p`-adic digit, and the `a > 0` rows `A_a`, `B_1`, `A_2`.
* **J5.** Leaves [h4-k9-uc-ub-monodromy-nonzero](h4-k9-uc-ub-monodromy-nonzero.md)
  and [h4-k9-uc-second-digit-fixed-part](h4-k9-uc-second-digit-fixed-part.md) (read in
  full): the exact `U_b` algebra, the nonzero monodromy of the distinguished logarithm,
  and the order-nine second-digit obstruction at `a = 0`. Their `sorry`s S1 to S3 are
  the same three named below; nothing here weakens or strengthens them.
* **J6.** Leaf [r2-g6b-uniform-reciprocal-bound-descent](r2-g6b-uniform-reciprocal-bound-descent.md)
  (read in full): `delta`, `gamma`, Statement R, the toy of its section 4, and
  Proposition 1 (rescale invariance).
* **J7.** Leaf [h4-k9-uc-selected-prime-transfer](h4-k9-uc-selected-prime-transfer.md)
  (read in full): the arc-before-prime quantifier (Q-fixed), its J1 to J4, and the
  finite bad set `B(A)`.
* **J8.** Leaf [h4-k9-uc-complete-row-universe](h4-k9-uc-complete-row-universe.md)
  (read in full): the `a > 0` row shapes `A_1 = 1/G_sigma`, `B_1 = B0(R/G_sigma)`,
  `A_2 = R^2/G_sigma^2`, and the row census. Used only to know that a row's first-digit
  function is rational in `u`.
* **J9.** The transport between the note-122 chart of notes 125/126 and the apsidal
  chart of 186/187 is by hand: notes 186 section 4 and 187 section 2 say "height descent
  applies as in note 129 section 6". I use the apsidal chart and the identities of
  note 187 section 2, not note 125's coordinates.
* **J10.** The analytic continuation of the generating identity from `T = 0` to a loop
  about `T(u0)` is a hand step. It is the last sentence of section 6.4 of the r3 leaf:
  "section 6.2 continues that identity analytically in `u`".

Sources, with read or quoted status:

| Source | Status |
| --- | --- |
| Notes 125, 126, 186, 187 | **read in full** |
| Note 129 | quoted only (read in full by the J5/J6 leaves) |
| Notes 128, 130, 181, 185 | quoted only, through J3 to J8 |
| Notes 74, 122, 124, 127 | quoted only; nothing here rests on them |
| The two h4 leaves, the r2 leaf, the selected-prime and row-universe leaves | **read in full** |
| Dirichlet/Chebotarev, Dedekind factorisation | textbook, not formalised; used only inside J7 |

No outside paper is used. No float run appears anywhere in this leaf.

## 0. The two questions, stated exactly

Fix rational inner masses `alpha, gamma > 0` with `alpha + gamma = 1` and
`alpha != gamma`, a mass scale `c > 0`, `K = 1+c`, and `mu, B > 0`. A launch lies in
the apsidal family of note 187 section 1 when: the exact rational data have height at
most `S^B`; all distances exceed one; `E <= -1/4`; `Y.V = 0`; `mu <= T` with
`T = |N x z|^2`; `mu <= 1-(k.m)^2`; and `|z| <= 1/mu`. Put

    N = Y/|Y|,  P = V/|V|,  n = k.N,  l = k.P,  m = N x P,  rho^2 = n^2+l^2.

The vectors `N, P, m` are orthonormal at an apsis, so `rho^2 = 1-(k.m)^2`, hence
`mu <= rho^2 <= 1`. `N2 = N.e2` is the second component of `N` in the binary axes.

**Exact `U_b`** is the set `n^2 = l^2`, `N2 = 0`, with `|nl| >= mu`. A **near-tie
sequence** is a sequence in the family with `q1 = n^2-l^2 -> 0` and `q2 = N2 -> 0`.
The parent leaves h77 and r2-g6b leave both open: h77 at "the order-seven row", r2-g6b
at "S5, the order-seven row", and later at the order-nine row.

**Q1 (R1).** Is there a formal tie on an algebraic arc through `U_b` on which `q1`, or
`q2`, has order at most the height exponent `c`? (Statement R of the r2 leaf.)

**Q2 (R2).** Do `delta` and `gamma` satisfy `eps(delta+gamma) < 1` after bounded
rescaling?

Answers, short:

* Q1: **no**, and in fact for *every* order, so the window `[0, c+eta]` is subsumed
  (Theorem 1). The reason is that the debarring functional is `q`-independent: it reads
  the `u`-coefficient `4 Dbar nl`, and `nl != 0` on `U_b`.
* Q2: for the `U_b` descent **yes and trivially**, because no unbounded reciprocal
  needs to be adjoined: `eps = 0` (Proposition 4). With the reciprocal adjoined
  at the literal height exponent, the inequality **fails** in the model ring (Proposition
  5). The two answers are consistent because the correct assembly drops the reciprocal.

## 1. The fixed units at the constant point

Let the constant point `t = 0` of an arc lie on exact `U_b` with `0 < n^2 < 1/2`.
Then, by the programme and the algebra of the parent leaves:

1. `nl = +-n^2` and `|nl| = n^2 >= mu > 0`; so `n != 0` and `l != 0`.
2. `A = C = N1/2`, and `N1^2 = 1-n^2 >= 1/2 > 0`; so `A = C != 0`.
3. `P1 = -nl/N1`, so `P1 != 0`.
4. `Dbar = 3 c alpha gamma (alpha^2-gamma^2)/4 != 0` (J5, J3).
5. `N1^2 P2^2 = 1-2n^2`, so `P2 != 0` exactly when `n^2 != 1/2`; the strict range
   `0 < n^2 < 1/2` excludes the boundary.

Every quantity 1 to 5 is a polynomial or rational function of the launch data with a
nonzero value at `t = 0`, except that item 5 is read through the square `P2^2`. Each is
therefore a unit in the ring of convergent power series at `t = 0`: a rational function
of the data whose value at the constant point is defined and nonzero, and a power series
with a nonzero constant term is a unit. This is the *only* place where the deformation
enters the nonvanishing conditions, and none of 1 to 5 involves `q1 = n^2-l^2` or
`q2 = N2`. This is the observation the whole leaf turns on.

## 2. The monodromy module under the deformation

The chart is `Y(u) = (1-u^2)N(t) + 2uP(t)`, `R = 1+u^2`, `T = (u+u^3/3)/a(t)` with
`a(0) != 0`, and

    G = A(1-u^2)+2Ju,   F = C(1-u^2)-2Du,   A=N.g_+, C=N.g_-, J=P.g_+, D=P.g_-,
    g_+ = (1,-i,0)/2,   g_- = (1,i,0)/2,   Y3 = n(1-u^2)+2lu,
    Dbar = 3c alpha gamma(alpha^2-gamma^2)/4.

All of `A, C, J, D, n, l` are convergent power series in `t`. At `t = 0` the
quadratics `G` and `F` have simple zeros, none at `u = +-i`, and no common zero
(parent leaves; the identities are `A^2+J^2 = P1 J`, `C^2+D^2 = P1 D`,
`G-F = 2uP1 != 0`). These are open conditions, so for `|t| < r` there is a simple zero
`u0(t)` of `G` with `R(u0(t)) != 0`, no zero of `F` at `u0(t)`, and no zero of either
at `+-i`.

**Lemma 1 (the module at `u0`).** Fix `t != 0`. Every term of the second-digit
generating identity of the order-`N(j+1)` equation is, as a function of `u` near
`u0(t)`, of one of the following forms:

1. a rational function of `u` (with poles only at `+-i`, at zeros of `G` and at zeros
   of `F`), hence single-valued at `u0`;
2. the leading plus logarithm `kappa_+(t) (log G(u) - log G(0)) H_+(u,t)`, whose
   monodromy about `u0` is `2 pi i kappa_+(t) H_+(u,t)`;
3. the leading minus logarithm `kappa_-(t) (log F(u) - log F(0)) H_-(u,t)`, analytic at
   `u0` when `P2 != 0`;
4. a single time-convolution of a rational function of `u`, whose monodromy is
   `2 pi i c(t)` with `c(t)` the residue at `u0` — a scalar in `u`;
5. an iterated integral of such terms, hence a finite sum `sum_k a_k(u,t) L^k` with
   `L = log(u-u0)` and `a_k` analytic at `u0`.

Item 5 is what the task means by computing the module rather than asserting
meromorphy. Any row that carries a factor `1/G_sigma^a` (`a > 0`) is rational in `u`
(J8); its time integral is of form 4. A term that is a product of a logarithm and such
a factor integrates to form 5 with one extra power of `L`. Its monodromy is again a
finite sum `sum_k b_k(u,t) L^k`.

**Lemma 2 (the jump).** Under one positively oriented loop about `u0`, a term
`a_k(u) L^k` changes by

    a_k(u) [ (L+2 pi i)^k - L^k ] = sum_{m<k} binom(k,m) (2 pi i)^{k-m} a_k(u) L^m .

So the total monodromy `Mon(u,t)` is a finite sum `sum_m b_m(u,t) L^m` whose
coefficients are the same functions `a_k` multiplied by powers of `2 pi i`. In
particular:

* if some `b_m` with `m >= 1` is not the zero function of `u`, then `Mon` is not zero;
* if all `b_m` with `m >= 1` vanish, then `Mon(u,t) = 2 pi i [ kappa_+(t) H_+(u,t) +
  K(t) ]`, where `K(t)` collects the scalar contributions of forms 3 and 4. `K(t)` is
  independent of `u`.

**Proof of the second bullet.** Forms 1 and 3 have zero monodromy. Form 2 contributes
`2 pi i kappa_+(t) H_+(u,t)`. Form 4 contributes `2 pi i c(t)`, a constant in `u`. For a
form-5 term, the coefficient of `L^(k-1)` in its jump is `k (2 pi i) a_k(u)`. If all
`b_m` with `m >= 1` vanish, then `a_k = 0` for every `k >= 1` (take `m = k-1`), so no
iterated-integral term contributes at all, and the only `u`-dependent part left is the
form-2 term. Hence `Mon = 2 pi i [kappa_+ H_+ + K]` with `K` the scalar sum of the form-4
residues and the form-3 contribution (zero). QED.

**Proposition 3 (the separating value).** With
`N_+(u,t) = C_+(t) R^2 + Dbar Y3(u,t)^2` and `H_+ = N_+/R^5`, the `u`-coefficient of
`N_+` is `4 Dbar n(t) l(t)`, independent of the unknown scalar `C_+(t)`. Hence

    ell(H_+) := lim_{u -> i} (u-i)^5 H_+(u,t) = N_+(i,t)/(2i)^5 = Dbar n(t) l(t)/4.

At `t = 0` this is `Dbar n(0) l(0)/4 = +- Dbar n(0)^2/4 != 0`.

**Proof.** `Y3^2` has odd part `4nl(u-u^3)` and `R^2` is even, so the `u`-coefficient
of `N_+` is `4 Dbar nl` (program). At `u = i`, `R(i) = 0` and
`Y3(i) = 2(n+li)`, so `N_+(i) = 4 Dbar (n+li)^2`; on `U_b`, `(n+li)^2 = 2nli` because
its real part is `n^2-l^2 = 0`. Thus `N_+(i)/(2i)^5 = 8 Dbar nli/(32i) = Dbar nl/4`
(program). At `t = 0`, `nl = +-n^2`, `n^2 >= mu`, and `Dbar != 0` by section 1. QED.

## 3. Theorem: no formal tie on any arc through U_b

**Theorem 1.** Assume the hypotheses of J1 to J10, the named `sorry` steps S1 (K5),
S2 (Lemma 1), S3 (Lemma 1 item 3), and let `A` be a convergent algebraic arc
(`s = t^{a0}`, coordinates convergent power series in `t` on `|t| < r`) whose constant
point lies on exact `U_b` with `0 < n^2 < 1/2` and on which the identities of note 187
section 2 hold as power series and `J = 0` to all orders. Then `A` does not exist.

**Proof.** Suppose `A` exists. Since `J = 0` to all orders on `A`, the second-digit
equation of the order-`N(j+1)` equation holds for every `j` **with the actual second
digits of the arc**: every coefficient of `J` vanishes, so each congruence is `0 = 0`
mod `p`, and the second digit of the actual expansion satisfies it. By S1 (K5) the
generating sum of those actual second digits is a polynomial in `T` of degree at most
one near `T = 0`:

    Sum(T,t) = p_0(t) + p_1(t) T.                                   (3.1)

By J10, continue (3.1) analytically in `u` along a path from `T = 0` to a loop about
`T(u0(t))` that avoids the zeros of `G` and `F` and `+-i`. The right side becomes
`p_0(t) + p_1(t) T(u,t)`, a rational function of `u` — single-valued. So the loop
sends the right side to itself, and the total monodromy of the left side must vanish:

    Mon(u,t) = 0  for every `u` near `u0(t)` and every small `t != 0`.       (3.2)

Lemma 1 and Lemma 2 give the shape of `Mon`. If some coefficient `b_m` with `m >= 1`
is not the zero function, then `Mon != 0`, contradicting (3.2). Otherwise

    Mon(u,t) = 2 pi i [ kappa_+(t) H_+(u,t) + K(t) ].                        (3.3)

Apply `ell` of Proposition 3. It annihilates `K(t)` (a constant in `u`) and gives

    ell(Mon) = 2 pi i kappa_+(t) Dbar n(t) l(t) / 4.                        (3.4)

The factor `kappa_+(t)` is `(-1/i)^n (e.g_+(t))^p = (-1/i)^n A(t)^p` (J5, section 2),
and `A(0) = N1(0)/2 != 0` by section 1, so `kappa_+(t)` is a unit. `Dbar != 0` is
fixed. `n(t) l(t)` has the nonzero constant term `+-n(0)^2`. Hence (3.4) is a
convergent power series with nonzero constant term, so it is nonzero for every `t` in
some punctured neighbourhood of `0`. That contradicts (3.2). QED.

**Theorem 2 (R1, and the two `q`s).** Under the hypotheses of Theorem 1, for
`q = q1 = n^2-l^2` and for `q = q2 = N2`, and for every exponent `c >= 0`, there is no
formal tie on an arc with `0 <= ord(q) <= c`. In particular the window
`0 <= ord(q) <= c+eta` of Statement R is empty.

**Proof.** Theorem 1 excludes every arc, whatever the order of `q1` or `q2`. The
window is a subset. QED.

**Remark.** The proof nowhere uses `n^2-l^2 != 0`. On a near-tie arc `q1` vanishes at
`t = 0` and is nonzero for `t != 0`; on exact `U_b` it vanishes identically. Both cases
are covered, because the separating coefficient `4 Dbar nl` does not see `q1`. The same
holds for `q2`: `A(0) = C(0) = N1/2` is read off at the constant point, and the
argument at `t != 0` uses only continuity of simple zeros and of `P2 != 0`.

## 4. The descent assembly: R2 needs no reciprocal

Statement R of the r2 leaf has two parts: R1 (no tie on arcs with bounded `ord(q)`) and
R2 (`eps(delta+gamma) < 1` for the adjoined reciprocal `w = 1/q` of size
`|w| <= s^{-eps}`). Theorem 2 disposes of R1. For R2:

**Definition (the r2 leaf's letters).** `delta = lim_j deg_w(J_j)/j` is the growth of
the degree in the adjoined reciprocal `w` in the coefficient polynomials; `gamma` is
the growth in `w`-degree per power of `s` of one division in the ideal quotient of
note 125 section 6. The final count loses a factor `s^{-eps(delta+gamma)}` per step
(note 125 sections 1 and 6; r2 leaf sections 1 and 3). Statement R asks for
`eps(delta+gamma) < 1`.

**Proposition 4 (nothing to spend).** For the `U_b` descent as assembled here, no
reciprocal of `q1` or `q2` is adjoined, so there is no `w` coordinate: `delta = 0` and
`gamma = 0` by definition (no monomial carries `w`, and no division produces one). Every
other coordinate of the ring has size exponent `0`. Hence `eps = 0` and
`eps(delta+gamma) = 0 < 1` for every bounded rescaling `s = sigma^m`.

**Proof.** The descent needs a reciprocal adjoined only when a quantity must be kept
away from zero at the constant point of every complex arc (note 187 section 2). The
units the order-nine obstruction needs are those of section 1: `nl` (with
`|nl| >= mu`), `N1` (with `N1^2 >= 1/2`), and the fixed mass constant `Dbar`; the last
is not a coordinate at all. `P2` is *not* adjoined: S3 uses only `P2(0) != 0`, and
continuity gives `P2(t) != 0` on a short arc without any lower bound. By J3 the family
also supplies the fixed lower bounds on `T`, on the tilt numerator `1-(k.m)^2` and on
`w(3K-w^2)` used in note 186 section 4; these are the reciprocals notes 186 and 187
actually adjoin. All are bounded below by constants depending only on `mu`, the masses
and `K`. The coordinates of the descent are the *scaled* ones of notes 186 and 187: the
unit directions `N, P` with `|N| = |P| = 1`, the scaled velocity `z` with
`|z| <= 1/mu`, and the inner data, bounded by the energy bound and the floor. The
radius `S` is the sequence parameter, not a coordinate. None of these bounds degrades as
`s -> 0`; each is a fixed constant, i.e. size exponent `0`. The programme checks that a
bounded coordinate has loss `s^0 = 1` and that `0 (delta+gamma) = 0 < 1`. QED.

**Proposition 5 (the literal reciprocal fails).** Suppose instead that `w = 1/q` is
adjoined, with `w' = s^E w` and relation `q w' = s^E`, `E = c+eta`. In the model ring
in which the relation is the only tie (`s^E w = 1`, the r2 leaf's toy), one division by
`s^E` costs exactly one `w`, so `gamma = 1/E`; with `eps = E`,

    eps (delta + gamma) = E delta + 1 >= 1  for every delta >= 0.            (4.1)

By the r2 leaf's Proposition 1, the substitution `s = sigma^m` sends
`(eps, kappa) -> (m eps, kappa/m)`, so `eps(delta+gamma)` is unchanged. Hence no
bounded rescaling makes the inequality strict.

**Proof.** The toy computation is the r2 leaf's section 3 and its `weight_...` theorem.
The identity `E(delta + 1/E) = E delta + 1` and the inequality are checked in the
program; rescaling invariance is checked too. The physical `gamma` is not computed
here; the model shows the borderline is attained and that no rescaling moves it. QED.

**Where the height exponent would enter.** For `q1 = n^2-l^2`, write

    q1 = [ (kt.Y)^2 V^2 - (kt.V)^2 Y^2 ] / ( |kt|^2 Y^2 V^2 ),

with `kt` the inner angular momentum of the closest pair before normalisation. This is
a rational function of total degree `d` in the rational launch data (both numerator and
denominator are polynomials of degree bounded by `d`). If the data have height at most
`S^B`, a rational function of degree `d` has height at most `S^{dB+O(1)}`, so h77
Lemma 1's exponent may be taken as `c = dB + O(1)`. The same holds for
`q2 = N2 = N.e2`, of degree `1` in `N` and the binary axes (whose own coordinates are
rational in the inner data). This bound is *not used*: Theorem 1 covers every order.
It is recorded because the task asks for `c` and because a different assembly, one that
adjoins the reciprocal, would need it.

**Conclusion for the `U_b` descent.** Every rational near-tie sequence in the `U_b`
family is excluded. If the descent's claim failed for such a sequence, J1 (note 125
section 3) would produce a convergent algebraic arc through exact `U_b` with `J = 0`,
which Theorem 1 excludes. This holds with no height exponent, no reciprocal and no
`1/|nl|` loss. The exact `U_b` launch is excluded directly by the parent leaves'
second-digit obstruction at the constant point, without any arc.

## 5. What this gives H774, and what it does not

**It gives.** The arithmetic obstruction on the `U_b` branch of H774, which h77 and
r2-g6b left at "order seven" and the later leaves moved to order nine, is now an
exclusion of the *arcs and sequences*, not only of one constant point:

* no formal tie on any algebraic arc through exact `U_b` (`0 < n^2 < 1/2`), for either
  `q1` or `q2`, at any order (Theorem 1, Theorem 2);
* the height exponent is irrelevant, and the only adjoined reciprocals are fixed-bounded
  on `U_b` (Proposition 4), so R2 costs nothing;
* the literal reciprocal route is refuted at the height exponent (Proposition 5), so
  the r2 leaf's S4 cannot be closed by rescaling; the assembly must drop the reciprocal,
  which Theorem 1 permits.

**It does not give.** The leaf is an arithmetic and analytic input to H774, not the
dynamical conclusion. In particular it does not give:

1. `R <= S^c` under NOHIT on the `U_b` family. That is the barrier/drift chain of notes
   185 and 186 sections 5 to 8 (H61 to H66), open as recorded in H-ROUND3 (k2, k6).
2. `U_c` (the low-spin plunge), `U_a` (`nl -> 0`), or `Sigma` (`nl = 0` with symmetric
   inner phase). `U_a` and `Sigma` are excluded from this lemma by `|nl| >= mu`; `U_c`
   is the separate case of section 5 of h77.
3. The boundary `n^2 = 1/2`. There `P2 = 0`, `J = D`, `F(-u) = G(u)`: the two
   logarithms coincide and the relative sign of `kappa_+`, `kappa_-` decides whether the
   two contributions add or cancel. That is residual R1 of the monodromy leaf, kept
   open here.

## 6. Residuals, named sorrys, and checks

Named `sorry` steps (`--sorries` output, exact, listed with the programme):

* **S1 (K5).** The second `p`-adic digit lifts to characteristic zero and its generating
  sum is a polynomial in `T` of degree at most one. Read in section 6.4 of
  `r3-k9-uc-ub-order-eight-nine-rows`; not written out.
* **S2 (module, Lemma 1).** Every term of the second-digit generating identity is
  rational in `u`, a leading logarithm, an analytic minus logarithm, a single
  convolution of a rational function, or an iterated integral of these; the convolution
  monodromy is a scalar residue in `u`, and the only `u`-dependent log coefficient is
  `kappa_+ H_+`. The row calculus is read from note 129 sections 4 and 7 (quoted only
  here; read in full by the J5/J8 leaves).
* **S3 (minus branch, Lemma 1 item 3).** For `0 < n^2 < 1/2` the unit `P2 != 0` holds
  at `t = 0`; by continuity `F(-u0(t)) != 0` and `log F` is analytic at `u0(t)` on the
  arc.

Residuals:

* **R1.** The boundary `n^2 = 1/2` (section 5, item 3).
* **R2.** The band. The second-digit equation and the row census are those of the `s^5`
  band, where `a = 0` at the relevant order (J5, J8). A row that carried both a
  `G_sigma^p` factor and an `a > 0` factor would produce a product of logarithms, not
  covered by S2. Whether the H7 arc can lie in the `s^3` band of note 129 section 7, or
  can contain such a row, is not settled; note 129 section 7 is quoted only.
* **R3.** The quantifier. The transfer of the mod-`p` finite contradiction to
  characteristic zero is (Q-fixed): the arc is fixed before the prime (J7). The
  (Q-circular) alternative, in which the descent chooses the arc after the prime, is
  open; a uniform polynomial bound on the bad set `B(A)` is needed and notes 186 and
  187 do not supply one.
* **R4.** The phase convention of the weights `A = (N1 - i N2)/2`, `C = (N1 + i N2)/2`
  and of `g_+`, `g_-` is inherited from h77 join 3 and was not checked by anybody; the
  programme's complex identities are checked as real identities.
* **R5.** `|nl| >= mu` is a family hypothesis of note 187. It is what keeps `nl` a unit;
  it fails exactly on `U_a`/`Sigma`, which this lemma does not address.
* **R6.** The parent leaves' own read joins (note 129 sections 4, 5, 7; note 187
  section 2; the selected-prime leaf's J1 to J6) are inherited, not re-derived.

**Strict closure: no.** Theorems 1 and 2 are complete as arguments given S1 to S3 and
J1 to J10, but S1 to S3 are `sorry`, several joins are read only, the boundary and the
band/quantifier residuals are open, and no second agent has checked the whole
argument.

Checks run:

    uv run chemlean three_bodies/leaves/h4-k9-uc-logarithm-descent-assembly.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-logarithm-descent-assembly.chem.py

The first prints the `@main` line, then
`not finished (16 theorems; resting 1 on sorry, 14 on assumptions)`, and no false claim.
The second lists exactly the three steps S1, S2, S3 above, all waiting on the theorem
`ub_assembly`. `uv run ruff check` and `uv run ruff format --check` pass on the
programme. I did not run pytest or `--sorries` on `general_theorem.chem.py`; those
belong to the final judge. I wrote only the two files of this leaf; no round-1,
round-2 or round-3 leaf, no note, and no other worktree was edited.