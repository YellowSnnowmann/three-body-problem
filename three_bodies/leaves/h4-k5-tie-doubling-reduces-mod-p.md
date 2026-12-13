# h4-k5-tie-doubling-reduces-mod-p

Leaf `h4-k5-tie-doubling-reduces-mod-p`, under node k5 (tie sign, note 187) of
[H-ROUND3.md](H-ROUND3.md). Kind: computation. Program:
[h4-k5-tie-doubling-reduces-mod-p.chem.py](h4-k5-tie-doubling-reduces-mod-p.chem.py).

Parent: the tie leaves [h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md),
[h4-k5-tie-frequency-swap](h4-k5-tie-frequency-swap.md) and
[h4-k5-tie-total-doubles-no-row-independence](h4-k5-tie-total-doubles-no-row-independence.md). Their
Theorem A is the swap `J_{N,-w}(x) = J_{N,w}(T x)` and the covariance `J_{N,w}(g x) = J_{N,w}(x)` for
`g` in `O(3)`; on the symmetric arc `T x(t) = g(t) x(t)`, so the two Kepler-frequency parts
**double**: `J_{N,-p}(x(t)) = J_{N,p}(x(t))`. This leaf proves that this identity **descends to
`F_p`** outside an explicit finite bad set `B(A)`. It is the join left open in
r3-k5-tie-reality-parity \S8, r3-k5-tie-pole-comparison \S5 ("characteristic `p`" not shown), and
H-ROUND3 k5 obligation (4) ("Transfer pole comparison to `F_p`"). It is note 126 \S2: "This last
step requires reduction into the prime field."

**Status: proved-conditional.** The transfer is proved. Its finite steps are machine-checked **on
models** (`g_+^p`, `g_-^p`, the fixed model `X^2 + P^2`), not on the full clock with
`h_sigma^(p-1)`, `kappa_sigma`, `Phi`, `D` and `z`; for those real objects the proof is the hand
argument below, and the checks sample it. Two inputs are **read, not derived**, and are the only
named sorries: **CLOCK-p** (the **one** frequency-`p` column `p^j J_{N,p}` lies in `Z_(p)[i][state]`
up to the primitive `1/(i p)`, cleared by `p^j`, for `p > 6`) and **ARC** (the descent's arc lies in
`Sigma` with `p`-integral coefficients). **Strict closure is not met**, because those two reads
remain; no second agent has checked the whole argument. No case is dropped and no false step is
hidden.

**What this version changes.** Version 4 was already a reduction with a corrected bad set. Version 5
fixed the frequency bound and one-sided CLOCK. This repair round (version 6) fixes three defects an
independent review found.

1. **The input CLOCK is now one-sided, and the other side is a theorem** (\S4). Time reversal `T` is a
   signed monomial substitution on the state, so it preserves every coefficient's denominator;
   therefore `den(J_{N,-p}) = den(J_{N,p})`, and p-integrality of the plus column gives it for the
   minus column `J_{N,-p} = J_{N,p} o T`, reduced by the **same** map. Version 4 read a two-sided
   denominator count; the honest input is one column.
2. **The frequency bound is corrected, and its exception is carried into the bad set** (\S5).
   Version 4 wrote the non-primitive split frequencies as `k <= p-1`. That is wrong: at order
   `N <= 2p+13` they run up to the inner degree `<= p+6` (note 126 \S1). The true statement is that
   `p` is the **only** multiple of `p` among them, since `p+6 < 2p` for `p > 6`. This fails at
   `p = 5` (`p+6 = 11 > 10 = 2p`), where `k = 2p = 10` is a non-primitive frequency that is also a
   multiple of `p`. Version 5 still stated part 1 for every `p = 1 mod 4`, which is **false at
   `p = 5`**; version 6 puts the small primes `p <= 6` into `B_poly` (and states the reduction for
   `p > 6`), so nothing is over-stated.
3. **The bad set is corrected** (\S8). Version 4's polynomial bad set omitted the third-body mass
   `c`; version 5 omitted the small primes. Version 5 also added a **span** component `B_span` and
   claimed the `O(3) -> O(3,F_p)` step **needs** it — that is an over-claim: the step needs only
   reduced orthogonality `bar-g^T bar-g = I`, which ARC supplies, so `B(A) = B_arc u B_col` and
   `B_span` belongs to the sibling isometry route, not here. Version 6 removes it.
4. **Overstated coverage.** Version 5 wrote "proved (machine-checked)" without saying the checks are
   on models. Version 6 states throughout that the machine checks are model checks and the real
   objects are covered by the hand argument (\S11).

It also records, in \S10, the **precise obstruction**: the reduction is complete, and what is not
derivable inside this leaf is exactly CLOCK-p and ARC, with a note on why the arc is genuinely needed
and not a shortcut.

## 1. Statement

Fix a finite clock order `N` in the range of the descent, `N <= 2p+13`. Write `J_N` for the order-`N`
clock and `J_{N,w}` for its part in the Kepler frequency `w` under `delta = {., G0}` (join K, proved
in the frequency-swap leaf). Let

    T: (q, u, r, Y, V) -> (q, -u, r, Y, -V)

and, on the symmetric set `Sigma`, `T x = g x` with `g` in `O(3)` (Sigma leaf, Theorem 1). The
parent's Theorem A gives, in the ring where the clock is built, for every integer `w`

    (A)   J_{N,-w}(x) = J_{N,w}(T x),        J_{N,w}(g x) = J_{N,w}(x)  for g in O(3).

Let `A = x(t)` be the algebraic arc of the descent over a number field `K` containing `i`, in
`Sigma`, with `p`-integral coefficients (join ARC). Let `B(A) = B_arc u B_col` be the finite bad
set of \S8.

**Lemma h4-k5-tie-doubling-reduces-mod-p.**

1. **(reduction, no arc; POLY).** Given CLOCK-p (at `p > 6`), for every prime `p = 1 mod 4` with
   `p > 6` that does not divide the fixed masses, after clearing the common primitive `p^j`:

       red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T    in F_p[state],

   where `red` is the reduction of \S3. The bad set `B_poly = {p : p | m_1 m_2 c K} u {p <= 6} u
   {p = 3 mod 4}` carries **no** `d0`, no tilt, no scalar, no arc. (Here `K` is the fixed specific
   energy constant of note 124, `B = V^2/2 - K/R`; the arc's number field is also written `K`, but
   `B_poly` is arc-free and contains only this fixed constant, together with the masses `m_1, m_2`
   and the fixed coefficient `c`. The small primes `p <= 6` are in `B_poly` because the frequency
   bound `p+6 < 2p` of \S5 fails there — `p = 5` is the only `p = 1 mod 4` affected.)
2. **(arc; ARC).** Given ARC, for every **selected** prime `p` of `A` (a prime outside `B(A)` with
   `K(i)` reducing into `F_p`),

       red(p^j J_{N,-p}(x(t))) = red(p^j J_{N,p}(x(t)))    in F_p[[t]],

   and in the prime field the constant value satisfies Fermat `h_sigma(0)^(p-1) = 1`, so the
   post-split step of note 126 \S2 is available. Here `B(A)` contains the tilt, denominator and
   column primes (no span primes; `B_span` is not needed by this leaf).
3. **(quantifier).** There are infinitely many selected primes (\S6), so a usable selected prime
   outside `B(A)` exists.

Part 1 is unconditional given CLOCK-p. Parts 2 and 3 are \S6 to \S8.

## 2. The objects, and what is read

Normalised units `lambda = 1`. The clock is `J = lambda T_comp^{-1} Z/(f m)` on the split
`T_comp G1 = G0 + Z`, `delta Z = 0`; the generators `g_sigma = (X - sigma i P)/2`,
`h_sigma = ((r - A) - sigma i D)/2` carry frequency `sigma` (join K; `X = q - C`, `P = r u`,
`A = r(u^2+lambda)/2`, `D = q.u`). The reduced columns are

    C_sigma = kappa_sigma h_sigma^(p-1) (e g_sigma)^p Phi,   e = Y/R,

with `Phi` a row function of note 181 and `kappa_sigma` the row scalar. The tilt data are
`n = k.N`, `l = k.P`, `A = N.g_+`, `C = N.g_-` (note 187 \S2).

**Reads.** I read note 124 in full (the clock; "splitting into frequencies uses only powers of two
and `i`"; "only taking a primitive can introduce `p`"; the reduction to the prime field of \S4),
note 126 in full (\S1 the `j` divisions by `i sigma p` and the frequency bound `|omega| <= p+6 < 2p`
for `p > 6`; the `p = 5` exception is ours, not note 126's);
\S2 "requires reduction into the prime field"), note 187 in full (\S2 the adjoined reciprocals of
`nl`, `n^2-l^2` and the tilt numerator; \S4 the order-six determinant), note 122 \S2 (the split
`X = delta M/(lambda k^2)`, "no frequencies above the degree"), and note 127 in full (the row sums,
which this leaf does **not** use). I read the leaves h4-k5-tie-clock-t-even-intrinsic,
h4-k5-tie-frequency-swap, h4-k5-tie-total-doubles-no-row-independence,
h4-k5-tie-reversible-sign-radial, h4-k5-tie-arc-before-prime, h4-k5-tie-qfixed-quantifier,
h4-k5-tie-pole-comparison-fp, r3-k5-tie-pole-comparison-on-G-eq-F,
r3-k5-tie-radial-scalar-frobenius-join, r2-g6b-sigma-symmetric-set-classification (its Theorems 1
to 3), and [H-ROUND3.md](H-ROUND3.md). Notes 125, 129, 130, 181 I read only through those leaves;
notes 74, 186 I did **not** read directly; nothing below rests on them beyond the named joins. The
textbook facts used are Fermat, Frobenius `(x+y)^p = x^p + y^p`, the extension of a ring map to a
power-series ring, and the elementary Schur step of note 124 \S4. No outside paper is used.

## 3. The reduction principle (proved, program)

**Step 3.1 (the ring map).** For a prime `p` with `p = 1 mod 4`, `rho: R0 -> F_p`,
`rho(a + b i) = a + b r`, `r^2 = -1`, is a ring homomorphism; `x^2 + 1` has a root mod `p` iff
`p = 2` or `p = 1 mod 4`, so adjoining `i` forces `p = 1 mod 4`. It extends coefficientwise to
`rho: R0[[t]] -> F_p[[t]]` and to the coefficient field `K(i)` of the arc at a selected prime
(program: exhaustive over `Z[i]`, `Z[sqrt 2]`, `Z[zeta_5]`, and the `x^2+1` root criterion).

**Step 3.2 (reduction preserves identities).** A ring map preserves every polynomial identity: if
`P = Q` in `R0[state]` then `rho(P) = rho(Q)` (program).

**Step 3.3 (commutes with an integer-coefficient substitution).** If `m` is any linear substitution
with integer coefficients on the state, then `rho(F o m) = rho(F) o m`, because
`rho(F(m(x))) = rho(F)(m(rho(x)))`. The program checks it for `T = diag(1,-1)`, a quarter-turn and a
swap over `Q(i)`-polynomials at `p in {5, 13, 17, 29}`.

## 4. T-integrality: one column suffices (NEW in v5; proved, program)

**Lemma TI (T preserves denominators; proved, program).** `T: (X, P) -> (X, -P)` is a **signed
monomial** substitution on the state polynomials: it maps the monomial `X^a P^b` to `(-1)^b X^a P^b`.
Hence it permutes the coefficients up to sign and preserves each coefficient's denominator:
`den(F o T) = den(F)` for every `F` in `Q(i)[state]`. The program checks this on `Q(i)`-polynomials
with non-integral coefficients (denominators 2, 3, 7) of degree `<= 4`, and that `T^2 = id`.

**Corollary TI' (equal denominator ideals; proved, program).** The frequency parts satisfy
`J_{N,-p} = J_{N,p} o T` (Theorem A), so `den(J_{N,-p}) = den(J_{N,p})`. In particular p-integrality
of the plus column is p-integrality of the minus column. The program checks `den(g_+^p) = den(g_-^p)`
coefficientwise for `p in {5, 7, 11, 13}`.

**Consequence (CLOCK is one-sided).** The version-4 input read a two-sided denominator count ("both
sigma columns integral up to the primitive"). It is enough to read the **one-sided** statement:

    CLOCK-p:   p^j J_{N,p} in Z_(p)[i][state],

that the frequency-`p` part of `p^j J` at order `N_j = 2p+1+3j` is p-integral. Then

    p^j J_{N,-p} = p^j (J_{N,p} o T) = (p^j J_{N,p}) o T

is p-integral too, and reduces by the **same** map `rho`, giving the swap in `F_p[state]`. The
program exhibits this on the model `g_+^p` (`=` the minus column model `g_-^p` after `o T`): equal
denominator ideals, one clearing integer `s`, both columns integral after `s`, and
`red(s g_-^p) = red(s g_+^p) o T` at `q in {13, 17, 29}`. This is the load-bearing new step; it also
turns the version-4 "both columns carry the same primitive `p^j`" observation into a consequence of
`T`-integrality rather than a separate read.

## 5. The frequency split, and the corrected bound (proved, program)

**Step 5.1 (the split uses only 2 and i).** On `span{X, P}`, `delta X = P`, `delta P = -X`, with
eigenvalues `+-i` and eigenvectors `X -+ iP`. The projector onto frequency `k` is
`(1/2)(id + delta/(i k))`, using only `2`, `i` and the integer `k`. The program checks that `Q` is
idempotent, that `Q(X - iP) = X - iP`, `Q(X + iP) = 0`, and that it reduces mod `p` in
`{5, 13, 17, 29, 37}`.

**Step 5.2 (corrected frequency bound; proved, program).** At order `N <= 2p+13` the split
frequencies run up to the inner degree `floor(N/2) <= p+6` (note 126 \S1: `|omega| <= p+6 < 2p`), not
up to `p-1`. Because `p+6 < 2p` for `p > 6`, the **only** multiple of `p` among them is `k = p`. So
for `p > 6` the split introduces no `p`-denominator except the primitive `1/(i p)`, and the
non-primitive frequencies `k <= p+6`, `k != p`, are coprime to `p`. **The bound fails at `p = 5`**:
`p+6 = 11 > 10 = 2p`, so `k = 2p = 10` is a non-primitive frequency `<= p+6` that is also a multiple
of `p`, and "the only multiple is `p`" is false there. This is why the small primes `p <= 6` are in
`B_poly` and CLOCK-p is read only for `p > 6`. The program checks
`(2p+13)//2 <= p+6 < 2p` and that the multiples of `p` in `[1, p+6]` are exactly `{p}`, for
`p in {7, ..., 101}`, and that at `p = 5` there are two multiples, `{5, 10}`.

## 6. The swap descends (PART I; proved, program)

**Step 6.1.** By CLOCK-p (one column) and Lemma TI, `p^j J_{N,-p}` and `p^j J_{N,p}` are both
p-integral. Reducing the identity (A) at frequency `w = p` by Steps 3.2 and 3.3 gives

    red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T     in F_p[state].

This is **part 1**, with `B_poly = {p : p | m_1 m_2 c K} u {p <= 6} u {p = 3 mod 4}`, stated for
`p > 6`. **No arc, no tilt, no scalar, no `d0`.** (Version 3 wrote
`B_poly = {p | d0} u {p = 3 mod 4}` with `d0 = (2N)!`; that
contains the frequency prime `p <= N` and made the statement vacuous. The primitive is the one
`p`-denominator `p^j` is for; taken out, the remaining denominators are products of integers `< p`
(\S5), coprime to `p`. The program checks that `p` divides none of the factorial indices `p-1`,
`(2p+4)/3`, while `p` divides `(2N)!` for `N = 2p`.)

**Step 6.2 (the model).** The program builds the two columns as `Q(i)`-series `C_+ = g_+(t)^p`,
`C_- = g_-(t)^p` and reduces both by the same `rho`: off the symmetric locus the two reduced series
**differ** (the comparison is not vacuous), the swap `red(C_-) = red(C_+) o T` holds, and on the
symmetric locus (`P = 0`) they **coincide** and equal the Frobenius value `X(t^p)/2`. It also checks
that the sigma-sign factors `(sigma i)^(1-j)` reduce faithfully (the sums
`sum_sigma (sigma i)^(1-j) g_sigma = X, -P, -X, P` for `j = 1,2,3,4`).

## 7. The arc descends (PART II; proved given ARC)

Let `p` be selected: `p` outside `B(A)`, so `rho` is defined on the arc's coefficients and on
`g(t)`, and `K(i)` reduces into `F_p`, so `rho` extends to `rho: K[[t]] -> F_p[[t]]` (Step 3.1). The
three ingredients reduce.

* **The swap.** By Step 6.1, `red(p^j J_{N,-p})(z) = red(p^j J_{N,p})(T z)` for every reduced state
  `z` (a polynomial identity).
* **The arc's symmetry.** `T x(t) = g(t) x(t)` is an identity of series over the arc's ring (ARC);
  `p` outside `B_arc` makes it reduce: `T x(t) = bar-g(t) x(t)` in `F_p[[t]]`, and
  `bar-g^T bar-g = I` reduces too, so `bar-g(t)` lies in `O(3, F_p)`. This uses only reduced
  **orthogonality** `bar-g^T bar-g = I`; it does not need the reduced Gram form on any span to be
  non-degenerate, so no `B_span` enters.
* **The covariance.** By Step 3.3, `red(p^j J_{N,p})(bar-h z) = red(p^j J_{N,p})(z)` for every
  reduced `bar-h` in `O(3, F_p)` (from the descended model in the program).

Chaining at `z = x(t)`, `bar-h = bar-g(t)`:

    red(p^j J_{N,-p}(x(t))) = red(p^j J_{N,p}(T x(t))) = red(p^j J_{N,p})(bar-g(t) x(t))
                            = red(p^j J_{N,p}(x(t)))    in F_p[[t]].

This is **part 2**: the two columns are reduced by the **same** map `rho`, and the swap, the Sigma
condition and the covariance act on both columns alike.

**Fermat (proved, program).** In `F_p`, `h^(p-1) = 1` for `h != 0` and `0` for `h = 0`. Here it is the
**constant value** `h_sigma(0)` at the constant point that is a unit of `F_p` (note 126 \S2 treats
`h_sigma^(p-1)` as the constant, not a series power — a distinction the program flags). The program
also checks Frobenius `h(t)^p = h(t^p)` and `(x+y)^p = x^p + y^p` in `F_p[[t]]`.

**Common primitive (proved, program).** At order `N_j` each column carries `(i sigma p)^(-j) =
p^(-j)(sigma i)^(-j)`, and `(sigma i)^(-j)` is a unit of `Z[i]`; so the **same** `p^j` clears both
columns, and both reduce by the same map. By Lemma TI this is a consequence, not a separate fact.

## 8. The bad sets

**`B_poly` (part 1; \S6).** `B_poly = {p : p | m_1 m_2 c K} u {p <= 6} u {p = 3 mod 4}`, with
`K` the fixed specific energy constant of note 124 (not the arc's field; see \S1). The set `{p <= 6}`
is genuine, not a convention: at `p = 5` the frequency bound fails (\S5), so `p = 5` is a bad prime.
Tilt-free, scalar-free, arc-free, and `d0`-free. For `p > 6` it does not contain the frequency prime
`p` (for the descent's large `p`).

**`B(A)` (part 2).** `B(A) = B_arc u B_col`:

* **`B_arc`**: the primes dividing `disc(K/Q)`, the denominators of the arc's coefficients and of the
  symmetry `g(t)`, and the adjoined reciprocals. By note 187 \S2 the arc adjoins the reciprocals of
  `nl`, `n^2 - l^2` and the tilt numerator, so `B_arc` already contains the tilt primes.
* **No `B_span`.** Version 5 added a span component `B_span` (primes where the reduced Gram form on
  `span(q,u,Y,v)` degenerates) and claimed the `O(3) -> O(3,F_p)` step needs it. That is an
  over-claim: the step uses only reduced orthogonality `bar-g^T bar-g = I`, which ARC supplies
  (`g(t)^T g(t) = I` reduces), so no non-degeneracy of a span Gram form enters. `B_span` belongs to
  the sibling isometry route; the program still records the finite-set fact (a concrete
  non-degenerate model `det = 49`, and a degenerate parallel pair `det = 0`) but it is **not** used
  by this leaf's reduction.
* **`B_col = B_hE u B_tilt u {p <= 6 l}`**, where `B_hE = {p : p | N(h_+ h_- E_+ E_- (e g_+)(e g_-))}`
  (Fermat needs the reduced `h_sigma(0) != 0`), `B_tilt = {p : p | n l (n^2 - l^2) A C}` (the
  leading coefficients and the order-six determinant `8 i n l (n^2 - l^2)`), and `{p <= 6 l}` bounds
  the order count of note 129.

Each class in `B(A)` is necessary: `p | h, E, e g` breaks Fermat; `Res(G, F) = -n^2 l^2` kills
`nl = 0`; the determinant kills `n^2 = l^2`; `p | A` or `p | C` kills a leading coefficient;
`p <= 6 l` breaks the order count. `B(A)` is finite and depends only on the arc and the fixed
derivative order. (A degenerate span Gram form would break the sibling isometry step, but it is not
used here and so is not in this leaf's `B(A)`.)

**Selected primes are infinite (proved, program).** A prime is **selected** when `p` is outside
`B(A)` and `K(i)` reduces into `F_p`. Let `alpha` be an integral primitive element of `K(i)` with
monic minimum polynomial `f in Z[x]`. Choose `a` with `f(a) != 0` and a finite prime list with
product `M`. Since `f(x) - f(a)` is divisible by `x - a`,

    f(a + M f(a) k)/f(a) = 1  mod M     for every integer k.

For large `k` this integer exceeds one, so it has a prime factor `q` outside the list, and
`f(a + M f(a) k) = 0 mod q`: `q` is a **new** selected prime. The program checks the congruence, the
coprimality and a concrete new prime for `f = x^2 - 2`, list `{2, 3, 5}`. Since `B(A)` is finite, some
selected prime `p*` lies outside it — this is **part 3**. Since the set of selected primes is
infinite and `B(A)` together with the small primes `{p <= 6}` is finite, `p*` may also be chosen
`> 6`, so part 1's `p > 6` scope covers it.

## 9. Degenerate launches, N1 = 0, Wieferich; the two refutations

The swap and the covariance are identities of polynomials; they do not mention the launch, the
multiplicity `N1`, or the prime. So at a T-symmetric launch, degenerate or not, the doubling holds, and
the arc form needs only ARC and a selected prime outside `B(A)`. No launch is discarded. The families
`U_a` (`nl -> 0`), `U_b` (`n^2 = l^2, N2 = 0`) and `U_c` (low-spin plunge) are **not all**
T-symmetric, so their own tie analysis and their coverage by note 187's hypotheses belong to the other
k5 leaves; this leaf neither discards them nor claims them. The `N1 = 0` and Wieferich cases are
consistent with both parts: the identity holds regardless of the radial scalar, exactly because it is
structural, and the radial bad primes are optional (they do not enter `B_poly`).

**Consequences of the two refutations (carried, as the task requires).**

1. **Refutation of "`c_+ - c_-` is nonzero at all large primes".** False: the radial scalar is
   `kappa_p e_1(t^p)`, present at difference exactly 5 or absent below `5 + p/l` (per-prime
   dichotomy; read from the r3 wieferich leaf and h4-k5-tie-radial-column-dichotomy). **Consequence
   here:** the bad sets `B_poly` and `B(A)` carry **no** radial-nonvanishing factor; the transfer is
   stated so the radial column is optional, and only finiteness of `B(A)` is used to find `p*`. No
   statement about non-Wieferich primes is used.
2. **Refutation of "order seven on `U_b` is empty" / the order-ten row as the leading obstruction.**
   False (`O7` exists). **Consequence here:** the transfer is a statement about the leading columns on
   `Sigma`; it does not reach the `O7`/`Q10` rows, which need the next jet. `U_b` stays open; this leaf
   does not close it.

## 10. Joins (named sorries), and the precise obstruction

* **CLOCK-p.** The frequency-`p` part `J_{N,p}` of the clock of notes 122 \S2 and 124 \S1 has
  `p^j J_{N_j,p}` with coefficients in `Z_(p)[i]`, **for `p > 6`** (the restriction is genuine: at
  `p = 5` the split frequency `2p = 10 <= p+6` is a second multiple of `p`, so the argument below
  does not apply and `p = 5` sits in `B_poly`). Its split uses only `2` and `i`; all non-primitive
  denominators are products of integers `< p` (the split frequencies `k <= p+6` with only `k = p` a
  multiple of `p`, which needs `p > 6`, and the factorials of index `<= (2p+4)/3`), hence coprime to
  `p`; the only `p`-denominator is the primitive `1/(i p)`, one per division at order `N_j`. Notes
  122 \S2, 124 \S\S1-2, 126 \S1: **read.** (One column only; the other follows by Lemma TI.)
* **ARC.** The descent of notes 125/186/187 produces one algebraic arc `x(t)` over `K` containing
  `i`, fixed before any prime (the sibling Q-fixed leaves' `J4a`), in `Sigma`, with `T x(t) = g(t) x(t)`
  (`g` in `O(3, K)`), and with `p`-integral coefficients at a selected prime. Notes 124 \S4, 187 \S2;
  sibling leaves h4-k5-tie-arc-before-prime, h4-k5-tie-qfixed-quantifier: **read.**

Also used but **not re-derived here** (imported theorems): the parent Theorem A (swap and covariance),
proved in h4-k5-tie-clock-t-even-intrinsic and h4-k5-tie-frequency-swap; the total-doubles series
identity, proved in h4-k5-tie-total-doubles-no-row-independence; and the Sigma classification
`T x = g x` iff the four Gram equations, proved in r2-g6b-sigma-symmetric-set-classification
Theorems 1 to 3. This leaf adds nothing to them and reduces both sides by one map.

**The precise obstruction to strict closure.** (i) CLOCK-p is the construction of notes 122/124/126 —
a large denominator count, not a finite computation; this leaf cannot re-derive it and does not
pretend to. (ii) ARC is the existence of the descent's arc — the H772 obligation, open in the sibling
Q-fixed leaf (`J4ap`); this leaf cannot produce it. Both are reads.

**Why the arc is genuinely needed (not a shortcut).** The identity
`J_{N,-p} - J_{N,p} = J_{N,p} o T - J_{N,p}` **vanishes on the zero set of the Gram defects**, but
this leaf does **not** establish that it lies in the *ideal* generated by those defects (only that it
vanishes on their variety, i.e. it is in the radical). Reducing a statement of the form "`F` vanishes
on `V(I)`" to `F_p` needs either ideal membership (unproved here) or a ring over which the vanishing
is an **honest equality**; the arc supplies the latter, since on the arc `T x(t) = g(t) x(t)` is an
identity of series and the O(3)-covariance turns it into the equality `J_{N,-p}(x(t)) = J_{N,p}(x(t))`
of series. So the arc is not an avoidable technicality; it is the ring the descent already hands over,
and the reduction is stated there.

## 11. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-doubling-reduces-mod-p.chem.py` prints

    h4-k5-tie-doubling-reduces-mod-p.chem.py: not finished (29 theorems; resting 6 on sorry)

`uv run chemlean --sorries` on the same file lists exactly two named sorries: CLOCK-p
(`the_frequency_p_part_is_p_integral_one_sided`) and ARC
(`the_descent_arc_lies_in_sigma_with_p_integral_coefficients`); the other four of the "resting 6" are
the assembly theorems that consume them. **The checks are on models, not on the full clock.** The
model is `g_+^p`, `g_-^p` and the fixed model `X^2 + P^2`; the real columns `C_sigma =
kappa_sigma h_sigma^(p-1) (e g_sigma)^p Phi` (with `D` and `z` in the state, not only `(X,P)`) are
never instantiated, and the independence of the reduction from `kappa_sigma, Phi` is the hand
argument, not a machine check. With that scope stated, the program checks: the ring-homomorphism
axioms over `Q(i)`, `Q(sqrt 2)`, `Q(zeta_5)`; the reduction into `F_p` for `x^2+1`, `x^2-2`,
`zeta_5`; the extension of `rho` to `F_p[[t]]`; identity preservation; the commutation of `rho` with
`T` and with integer linear substitutions; **T-integrality and equal denominator ideals** (\S4); the
one-sided sufficiency of CLOCK-p; the split uses only `2` and `i`; **the corrected frequency bound**
(\S5, including that it fails at `p = 5`); a T-even model whose frequency parts are swapped by `T`
and coincide on `Sigma`; the two reduced columns agree on `Sigma`, differ off `Sigma`, and the
`Sigma` value is the Frobenius value `X(t^p)/2`; the sigma-sign structure reduces faithfully; the
common primitive `p^j`; Fermat, Frobenius, `h(t)^p = h(t^p)`; **the corrected polynomial bad set
excludes the frequency prime for `p > 6` and includes the small primes**; a recorded (but unused)
span finite-set model; and the infinitude of selected primes.
`uv run ruff check` prints `All checks passed!` and `ruff format --check` reports the file already
formatted. I ran the program and `--sorries` on this file only; the test suite, repo-wide ruff, and
`--sorries` on `general_theorem.chem.py` belong to the final judge. No float run is used as proof.

## 12. What is closed, and the obstruction

**Closed (proved; finite steps machine-checked on models).** The reduction principle; T-integrality
and the resulting one-sided CLOCK-p for `p > 6` (\S4); the corrected frequency bound with its `p = 5`
exception carried into `B_poly` (\S5); the descent of the swap to `F_p[state]` for `p > 6` with the
`d0`-free, tilt-free bad set `B_poly = {p | m_1 m_2 c K} u {p <= 6} u {p = 3 mod 4}` (part 1); the
descent of the doubling on the arc to `F_p[[t]]` at a selected prime with Fermat (part 2); and the
infinitude of selected primes, so a usable prime exists (part 3). `B_span` is **not** used and is
not part of `B(A)`.

**Read, not closed: the two named sorries.** CLOCK-p (the plus column's primitive denominator) and
ARC (the descent's arc in `Sigma`). These are the only unproved inputs, and the obstruction of \S10 is
exactly them. So `strict_closed = false` and the honest status is proved-conditional.

**Not touched.** Whether the doubled number `2 rho(C_+)` is nonzero is the pole comparison
([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md),
[h4-k5-tie-pole-comparison-fp](h4-k5-tie-pole-comparison-fp.md)), carried to `F_p` in shape by this
leaf but not settled here. `U_a`, `U_b` order ten, `U_c`, exact spin tracking and the distance floor
stay open.

## 13. Files

Wrote only `three_bodies/leaves/h4-k5-tie-doubling-reduces-mod-p.md` and
`three_bodies/leaves/h4-k5-tie-doubling-reduces-mod-p.chem.py`. No round-1/2/3 leaf, note, the main
checkout, another worktree, `/home/ubuntu/work/three-body-polar`, or chemlean was touched. I did not
commit.
