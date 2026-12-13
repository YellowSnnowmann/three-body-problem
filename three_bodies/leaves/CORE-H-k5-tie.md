# Core H k5-tie: the sigma-symmetric tie sign on the apsidal set

Strict judgement of the hard core `k5-tie` (= core `G6b-apsidal`, parent node H77 of
[LEAF_B.md](../../LEAF_B.md), note 187). I read all thirty-five `h4-k5-tie-*.md` leaves, the
`H-ROUND2.md` G6b section, the `H-ROUND3.md` k5 section (obligations (1) to (8)),
`LEAF_B.md` H/H6/H7, `H-README.md`, and note 187 in full; I read the cited r3/r2 leaves and
notes 129, 130, 181, 126, 127 through the leaves; and I ran `uv run chemlean` on twenty-five of
the programs and `--sorries` on the load-bearing ones. The program counts below are what I
reproduced, not what the leaves report.

## 1. The exact original statement

**Setting.** `G = 1`, unequal rational inner masses summing to one, floor one, the apsidal launch
family of note 187 section 1: `E <= -1/4`, the exact outer-apsis condition `Y.V = 0`, the launch
hypotheses of note 186 section 1, and fixed positive lower bounds `|nl| >= m_y > 0`,
`|n^2 - l^2| >= m_x > 0`. Write `n = k.N`, `l = k.P` with `k` the binary normal, and

    R = 1+u^2,  G = A(1-u^2)+2Ju,  F = C(1-u^2)-2Du,
    A = N.g_+,  C = N.g_-,  J = P.g_+,  D = P.g_-,  g_s = (1,-s i,0)/2,
    AD + JC = -nl/2.

**The symmetric set.** `Sigma = Sigma_l u Sigma_n`, the exact outer apsides with separated spin
projections: `Sigma_l = {Y.V=0, l=0, r.rdot=0, N2=0}` and `Sigma_n = {Y.V=0, n=0, r.rdot=0,
N2=0}` (r2-g6b-sigma-symmetric-set-classification Theorem 1: `Sigma = {T x = g x}`).

**The core claim (what must be proved).** On `Sigma`, the two signed-time branches
(`sigma = +1, -1`) of **every** row of the note-129/130/181 residue MERGE WITH THE SAME SIGN AND
A NONZERO SCALAR: the pair "doubles", `eps = kappa_-/kappa_+ = +1`. Consequence wanted: on
`Sigma` the second quadratic equals the first (`F = G`, since `C = A`, `D = -J`), so note 187
sections 3-4 compares poles on ONE quadratic and the identity

    al f3 + be f1 + ga f0 = const,   f3 = R^2/G^3,  f1 = (a/R)(R/G)',  f0 = a(1/R)'/R

is impossible (it forces `al = be = ga = 0`). Hence no formal tie exists on `Sigma`, `Sigma` is
not an exception to the descent, and H77 excludes the interval on this family of rational
launches.

**The full "repair note 187" package (H-ROUND3 obligations (1) to (8)).** (1) derive the sign in
ONE convention; (2) the radial scalar `c_+ - c_- = -i c (M_p/p) e_1(t^p)` is POSSIBLY ZERO
(`N1 = 0` at every prime; Wieferich primes when `N1 != 0`) — never "nonzero for all large `p`";
(3) no `A_a` occurs below difference 6; (4) transfer the char-0 pole comparison to `F_p` with an
explicit bad set `B(A)`; (5) the per-prime quantifier is (Q-fixed), not (Q-circular); (6) carry
both refutations to their consequences; (7) do NOT discard the degenerate launches `U_a`, `U_b`,
`U_c`.

## 2. Strategies and how far each got

### S1. Reversibility-forced doubling (join-free sign)

Two companion leaves are the strongest new content:

* **h4-k5-tie-clock-t-even-intrinsic** (`ok (8 theorems; resting 4 on assumptions)`, no sorry):
  from `G1 = G0 + f r B + r U` it proves `T` antisymplectic and `G1` `T`-even and `O(3)`-invariant,
  proves `delta = {., G0}` diagonalisable on the clock algebra with integer frequencies and the
  split unique, and proves the normal-form loop preserves the parity, so the clock `J` is `T`-even
  and `O(3)`-invariant. Its one read is the *object* (the loop of notes 122/124/126 imported as a
  definition) plus two hand inductions and the note-122 bracket table (checked by
  `tests/test_b_clock_brackets.py`, 1 passed).
* **h4-k5-tie-frequency-swap** (`ok (10 theorems)`, no sorry): `F_{-w}(x) = F_w(T x)`,
  `F_w(g x) = F_w(x)`, `conj F_w = F_{-w}` for a `T`-even `O(3)`-invariant `F`; Corollary B gives
  `J_{N,-p}(x0) = J_{N,p}(x0)` and reality makes the pair `2 J_{N,p}(x0)` at a symmetric launch.
* **h4-k5-tie-complex-arc-no-witt** (`ok (7 theorems)`, no sorry): replaces the quoted Witt theorem
  by an exact rank criterion; real arcs need no hypothesis; the complex isotropic-span case is a
  named open reduction `R`.

**Outcome.** Doubling on `Sigma` follows from `T`-evenness and the frequency split alone — no
count of divisions — so the two read joins `J3 (n=k)` and `I (row independence)` are removed
*from the sign*. What remains is join **Id** (the residue is the frequency `±p` part of `p^j J`)
and join **K2** (the descent imposes the `Sigma` identities on the arc). Both routes (reality-
parity and the single-convention count) agree: the verdict on `Sigma` is **doubling**.

### S2. Field descent and degenerate-launch coverage

* **h4-k5-tie-pole-comparison-fp** (`not finished (14 theorems; resting 2 on sorry)`): transfers
  `al f3 + be f1 + ga f0 = const => al=be=ga=0` to `F_p` outside an explicit `B(A)`; shows the
  derivative-list method needs `p > 12` (concrete failure at `p=5`); the honest object is the rank
  / Fitting ideal, not a single fixed minor. **proved-conditional** (J1-J4 reads).
* **h4-k5-tie-radial-column-dichotomy** (`not finished (40 theorems; resting 9 on sorry)`): the
  radial scalar is `kappa_p e_1(t^p)`, present at difference exactly 5 or absent below `5+p/l`;
  `N1=0` and Wieferich covered by a per-prime dichotomy. **proved-conditional** (seven reads).
* **h4-k5-tie-qfixed-quantifier** (`not finished (12 theorems; resting 5 on sorry)`): settles
  (Q-fixed) as the form the descent yields; (Q-bound) shown unnecessary/unavailable. **gap**
  (J4a read, J4ap open).
* **h4-k5-tie-nonzero-scalars-outside-ba** (`not finished (18 theorems; resting 2 on sorry)`):
  `c1` a unit, the note-181 row-two `c2` nonzero, the `B_1` multiplier `1/2`; no `A_a` below six.
  **proved-conditional** (J1-J3, J4 read).
* **h4-k5-tie-degenerate-launches-cover** (`not finished (37 theorems; resting 5 on sorry)`):
  near-`U_b` strip "closes" conditionally on a read sign structure `S-O7pair` that a checker found
  unsupported (see §5). **gap**.

### S3. Direct count determination and the cancel branch

* **h4-k5-tie-division-count-rederivation** (`not finished (13 theorems; resting 2 on sorry)`):
  `c = e - m = 0` for every listed row, given the read `P` (normal-form pairing). **proved-
  conditional**.
* **h4-k5-tie-cancel-branch-survivor** (`not finished (13 theorems; resting 4 on sorry)`):
  **gap** — the requested exact first-survivor difference is not supplied; the existence of the
  class-flipped survivor is an unlisted assumption.
* **h4-k5-tie-first-survivor-pole-ladder** (`not finished (10 theorems; resting 1 on sorry)`):
  Lemma PC (the pole ladder) proved; the closing reduced to read joins E, C. **proved-conditional**.
* **h4-k5-tie-refutation-carried-to-parent** (`not finished (13 theorems; resting 1 on sorry)`):
  **gap** — its load-bearing step `c odd => coefficient 16 i A n l` conflates two distinct "ties"
  and rests on the contested convention.

### The reconciliation round (later leaves)

* **h4-k5-tie-symmetry-verdict** (`not finished (13 theorems; resting 2 on sorry)`): proves the
  complete residue doubles on `Sigma` and exhibits the nonzero functionals (§4). Its two sorries
  are joins **Id** and **I**. **proved-conditional.**
* **h4-k5-tie-reversible-sign-radial** (`not finished (33 theorems; resting 15 on sorry)`):
  derives the radial count `n = k = j+1` and the signed-time expression, treats the radial column
  as optional. Eleven read joins. **proved-conditional.**
* **h4-k5-tie-finite-laurent-cover** (`not finished (25 theorems; resting 7 on sorry)`): writes
  explicit finite derivative functionals for the three stages (H772 five functions; H773 reduced
  list; order-six `T` outside the lower-pole span) and shows the char-`p` transfer as a short
  number-field argument. **proved-conditional** (J1-J4 reads + textbook sorries).
* **h4-k5-tie-integral-row-ledger** (`not finished (21 theorems; resting 6 on sorry)`): the finite
  integral row ledger — exactly seven rows through difference 6, the only two at order `N-1`,
  nothing below; the `B_1`, `Lambda`, `D` arithmetic. **proved-conditional** (NF, OR, ID, AR, W0,
  N181).
* **h4-k5-tie-minimal-jet-rule** (`not finished (17 theorems; resting 2 on sorry)`): a valid
  minimal-counterexample order and the transitions MT-a..MT-d; the induction closes the tie
  **through difference 6** and **stops at difference 7**, where per-level independence `IH`
  (`R7c` vs `O7`) is open. **reduced.**
* **h4-k5-tie-universal-residue-ideal**, **-p-adic-jet-tree**, **-full-formal-tie-space**,
  **-determinantal-prime-certificate**, **-nonzero-or-counterarc**, **-degenerate-arc-cover**,
  **-refutation-consequences**, **-universal-outcome-assembly**, **-arc-before-prime**,
  **-low-spin-h774**, **-merged-blowup**, **-physical-dichotomy-uc**, **-return-map-decision**:
  all **reduced** or **proved-conditional**; each names the same residual set (tie sign as input,
  `Q-fixed`, `U_a`/`U_b`/`U_c`, the `F_p` transfer, the external H6 barrier) and none claims
  closure.

**Outcome of S1-S3 plus the reconciliation round.** The doubling sign is very likely `+1` and is
now derived by two independent structural routes that agree; the single-quadratic pole comparison
is a complete characteristic-0 hand proof; the numeric functionals are nonzero. But **every leaf
reports `strict_closed = false`**, and the residual set is the same across all of them.

## 3. Refutations and their parent consequences

1. **"`c_+ - c_-` nonzero at all large primes" — FALSE.** `N1 = 0` makes the radial scalar zero at
   every prime; Wieferich primes (`p = 1093` for `alpha = 1/3`) make it zero when `N1 != 0`.
   Replaced by the per-prime dichotomy. **Consequence:** the radial column is optional; the
   order-six pole is the fixed term `8A(n^2-l^2)` (or `n l N2/(4i)` at `N1 = 0`), independent of
   the radial scalar, so note 187 survives this refutation.
2. **Reading the two `sigma`'s as two independent signs — ruled out.** They are one sign seen from
   two sides (division sign times chain-rule sign `= 1`). **Consequence:** the single-convention
   count and the reality-parity route agree; the sign is not a convention.
3. **A nonzero `A_a` below difference 6 — REFUTED** (the `r=2` bracket is `≡ 0 mod p`). **Conse-
   quence:** note 187 section 4's "at most one `A_a` per sign" must read "no `A_a`"; the finite
   list below six is the radial term and `B_1^+-`. *Caveat:* the adversarial check was cancelled,
   so this refutation is itself unverified.
4. **"Order seven on `U_b` is empty" — REFUTED** (`O7` exists, pole 5); `Q10` is **not** leading
   (the level identity `N(j)+4 = N(j+1)+1` makes the order-seven equation for `j+1` precede it).
   **Consequence:** the parent `U_b` case stays open; the honest next obstruction is at difference
   8 or 9, not order ten.
5. **"Add or cancel is a property of the Legendre sum" — ruled out.** The verdict is entirely the
   weight convention; the exact finite model over `p in {5,7,11,13}` is evidence only.
6. **A naive count `n = k+1` — ruled out** (the residue is the force-level quantity, so `n = k`).
7. **Rescaling the arc parameter, and the abstract "no formal tie" principle — ruled out.**
8. **The unconditional inner-eccentricity bound `e <= C p^2` and `R <= S^c` on `U_c-mid` — false.**
   Any `U_c` argument must use the window clause.

## 4. Verified results (exact, within their own statements)

I reproduced all of these; the numeric core I also checked by hand at the exact `Sigma_l` launch
`N = (3/5,0,4/5)`, `P = (0,1,0)` (`A = C = 3/10`, `J = -i/2`, `D = i/2`, `n = 4/5`, `l = 0`).

* `AD + JC = -nl/2`, `AF - CG = nl u`, `rho^4 = (n^2-l^2)^2 + (2nl)^2`; `F = G` on `Sigma`;
  `G` has two simple zeros, none at `u = +-i`.
* Nonzero pole functionals on `Sigma`: cubic poles `R(u0)^2/G'(u0)^3 = 125 i` (at `u0 = -3i`) and
  `-125 i/81` (at `-i/3`); double poles `-a/G'(u0) = +-5 i/4`; radial cubic pole `a/4 = 1/4`;
  order-six fifth pole `8A(n^2-l^2) = 192/125` (doubling), `16 i A n l = 0` (cancelling).
* The tie pair factor `1 + (-1)^(e+m) in {0,2}`; the row ledger: exactly seven rows through
  difference 6, the only two at order `N-1`, nothing below.
* The radial Frobenius shape `c_+ - c_- = -i c (M_p/p) e_1(t^p)`; the `N1 = 0` factorisation and
  the fifth-order pole `n l N2/(4i) != 0`.
* The determinantal certificate `det N = a^3 R(z)^2 R(w)^2 / (4 G'(z)^5 F'(w)^5) != 0` over a
  field of characteristic 0 (or `p > 12`), with the exact bad set `B(A)`.
* `J` is `T`-even and `O(3)`-invariant; `F_{-w}(x) = F_w(T x)`, `F_w(g x) = F_w(x)`.
* The level identity `N(j)+4 = N(j+1)+1`; the four loss modes `L771`-`L774` are algebraically
  distinct.

## 5. Remaining blockers (mathematical, not generic)

1. **The tie sign rests on read joins.** The doubling via `T`-evenness needs join **Id** (the
   order-`N_j` residue is the frequency `±p` part of `p^j J`) — the one *sorry* of
   symmetry-verdict — and join **K2** (the descent imposes `Sigma` on the arc); the per-row form
   needs join **I** (row independence / the note-177 sums behind the radial phase). `T` and `K` are
   proved in the companion leaves, but those rest on the imported object definition and hand
   inductions, and no leaf has a second-agent check. The count `n=k` for rows one and two is a read
   (`H1`); only the radial row's count is derived.
2. **`c1, c2` not both zero is a read** (note 181, `N181`). Without it the `(0,0)` pattern of the
   pole comparison is not excluded.
3. **The `F_p` transfer of the pole comparison (J12 / J5) is a read.** The determinantal
   certificate is char-0; its rank-persistence mod `p` is read from the h772 leaf, not re-derived.
   The transfer leaf (`pole-comparison-fp`) is itself conditional on four reads and shows the
   derivative-list method needs `p > 12`.
4. **The quantifier (Q-fixed) is conditional** on reads `J4a`, `J4b`, `J4c`; the competing
   "truncation" reading is open, and no uniform polynomial bound `P(S)` on `B(A_j)` is known.
5. **`IH` at difference 7 is open.** `R7c` and `O7` are derived but not shown independent modulo
   constants, so the minimal-jet induction stops at difference 7.
6. **Degenerate launches stay open.** `U_a` (`nl -> 0`) is reduced to the residual statement `(R)`
   about the orbit's `r`, with descent coverage `R1`/`R2` (`R2`'s constants `delta, gamma` not
   computed); `U_b` (`n^2 = l^2, N2 = 0`) is reduced to the difference-nine logarithm `K4`/`K5`
   (unwritten) or to the open route-B pole bounds (`a > 0` rows, arc variations, `b=1,d=1`); `U_c`
   (low-spin plunge) is reduced to the return-map decision problem `KM`, the kick remainder `Rem`,
   and a certified `P0` — all open. The near-`U_b` strip's conditional "closure" rests on the read
   sign structure `S-O7pair`, which a checker showed is not in the cited source and is contradicted
   by a direct derivation from `r3-k9`'s own `R^-6` integral.
7. **The orbit conclusion needs the external H6 shrinking barrier** (note 185, H61-H66), read only
   through notes 186/187; H6 is itself not closed.
8. **No leaf has been second-agent checked.** Every leaf is `proved-conditional`, `reduced` or
   `gap`; none is `proved` in the strict sense (the three `ok`-with-no-sorry leaves rest on read
   imports, hand inductions and a quoted textbook step).

**Verdict.** Under the strict rule — a second agent checked the whole argument sound, with no
`sorry`, no join made only by reading, no open reduction, no missing case — the conjunction of the
`h4-k5-tie` leaves does **NOT** close the original core. The conjunction closes the tie **through
difference 6 on the ordinary stratum, conditionally on the read joins**, and establishes the
sign is doubling on `Sigma` **conditionally**; it does not reach closure on `Sigma` (joins Id, K2),
in `F_p` (join J12), or on any degenerate launch. **`closed = false`.**

## 6. One precise highest-value next step

**Discharge join Id (with its row-table companion `H1`).** Write the note-126/129 normal-form
recursion as a chemlean computation over the launch's number field that proves, without reading the
notes' row tables: (i) the order-`N_j` residue `Res_j` is exactly the frequency `±p` part of
`p^j J`, with the one sigma-structure of `symmetry-verdict` section 1; and (ii) rows one and two
carry one division by `sigma i p` per real-time derivative (`n = k`), matching the count already
derived for the radial row in `reversible-sign-radial` section 7. This closes the single *sorry* of
`symmetry-verdict` and the join `universal-residue-ideal` names as the one thing the tie sign
rests on. With `T`-evenness and the frequency swap already proved in the companion leaves, the
doubling on `Sigma` would then follow without any read of the notes' row tables — the linchpin of
the whole core. It is the most self-contained remaining step: a finite normal-form computation, not
a new proof strategy.
