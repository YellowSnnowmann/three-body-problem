# b4-r-return-residue-arithmetic: the residue theorem of note 179, completed

Residual id `r-return-r7` (node R / M0, the residue J6 and its sources). This
leaf supersedes, for the arithmetic layer only, the J6 `sorry` of
`r2-g6-r-note179-sec1-2-two-residues`; it does not edit that file.

**Status: proved-conditional.** The load-bearing logical join **J6** is proved
here by hand (section 3, the finite-presentation argument). The reduction
`(S, S') -> F -> trace` and the arithmetic count are shown, with the two
repairs R1, R2 stated and the exceptional set given exactly. Six steps stay
open and are named `sorry`: three quoted standard theorems (Hasse, the
Frobenius action on torsion, Chebotarev) whose proofs I did not read, and
three analytic steps (note 127 general `p`, note 128 sections 4-5, note 177
the excess-one half) that are read or hand-argued but not machine-checked.
**No step here decides a rational start, and none closes node R or M0.**

Files: this note and `b4-r-return-residue-arithmetic.totum.py` (22 theorems;
`--sorries` lists the six gaps of section 8).

## 0. Joins by reading, and sources

Joins no program checks (each is stated as a named step in the program):

- **J6.** "The residue computation holds at every degree-one prime outside a
  finite set." Note 124 section 4 gives only "infinitely many". Proved here,
  section 3.
- **S1.** Hasse, `|a_p| <= 2 sqrt(p)`. Quoted; proof unread.
- **S2.** Frobenius on `E[l]` has trace `a_p` and determinant `p mod l`.
  Quoted; proof unread.
- **S3.** Chebotarev (Dirichlet density). Quoted; proof unread.
- **S4.** Note 128 sections 4-5: the hypergeometric monodromy has no invariant
  line and the `X^4` pole contradicts constancy. Read; not machine-checked.
- **S5.** Note 127 sections 1-5: the general-`p` residue formula (1) at an
  arbitrary point. Read; its Legendre identities are re-checked here.
- **S6.** Note 177 section 3: the excess-one half. Read; the reflection/sign
  count is by hand.
- **J4.** That notes 127, 177, 128 supply the normalisation of residues (1)
  and (2) is read (base leaf `r2-g6-r-note179-sec1-2-two-residues`).

Sources (read status):

| Source | Status |
| --- | --- |
| Note 179 (this repo) | read, line by line |
| Note 124 section 4 | read |
| Note 126 sections 1-2 | read for the order count |
| Note 127 sections 1-6 | read |
| Note 128 sections 1-5 | read |
| Note 177 sections 1-5 | read |
| Note 178 | read |
| Sutherland 18.783 notes 8, thm 8.3 (Hasse) | statement read, proof unread |
| Sutherland 18.786 notes 22, cor 22.2 (Frobenius) | statement read, proof unread |
| Sutherland 18.785 notes 28, thm 28.9 (Chebotarev) | statement read, proof unread |

No float run is used as proof. Every number below is exact.

## 1. What the lemma supplies to R and M0

Node R asks: a launch reached by the same orbit, at any trip index, forces a
return, or the orbit already has a global radius bound. Node M0 asks
confinement after the last trip. The route here is the arithmetic obstruction
of note 178 at later crossings: on a returning spatial excursion whose peak
`M` is large, the six-component record cannot be well approximated by real
algebraic tuples of bounded degree `D` and height `R^H`. The two inputs are

1. note 179 section 1 (arithmetic non-incidence): the pair `S(xi)`, `S'(xi)`
   cannot be the reductions of two fixed algebraic numbers at all degree-one
   primes outside a finite set; and
2. note 179 sections 2-4 (the residue theorem): the two residues force the
   prescribed equations `m S(xi) = 3 K xi^2` and its derivative at all large
   degree-one primes, then exclude the arc.

**Honest scope.** Note 178 says in its last line: "Nothing here forces even one
approximation that accurate on a motion starting at a rational point." So this
lemma is an asymptotic exclusion only. It is not RETURN and not a global
radius bound; it decides no rational start. It is one honest ingredient, not
closure.

## 2. The reduction, the two repairs, and the exceptional set

Let `k` be a number field containing `i`. Fix `xi in k` with `xi^2 != 0,1`.
With `d = (p-1)/2`, `F_p(y) = sum_j binom(d,j)^2 y^j`, `A_0 = F + 2y F'`,
`S(xi) = 1 - A_0(xi^2)/2`. The base leaf proves and the program re-checks:

- `binom(d,j) = (-1)^j binom(2j,j)/4^j mod p` (denominators are powers of 2);
- `F_p` solves `y(1-y)F'' + (1-2y)F' - F/4 = 0` coefficient by coefficient;
- `F_p(xi^2) = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S'`, with no division by `xi`
  (the program proves it for unknowns);
- `a_p = F_p(lambda)` for the Legendre curve `v^2 = u(u-1)(u-lambda)`,
  `lambda = xi^2`, by counting points at `p = 5, 13, 17, 29, 37`.

So prescribing `(S, S')` at many primes fixes `a_p` as the reduction of a
fixed `alpha = 2(1+xi^2)(1-s_0) + 2 xi(1-xi^2) s_1 in k`.

**Repair R1 (primes over 2).** The note says "p = 1 mod 4", false at the prime
of `k` over 2 when `i in k` (that prime has residue degree one and `p = 2`);
the Legendre form also has bad reduction at 2. Exclude all primes over 2.

**Repair R2 (the finite excluded set Z).** For the arithmetic of section 1 the
excluded set is exactly the primes `p` of `k` with one of:

1. `p` divides 2 (R1);
2. `xi` is not `p`-integral, or `p` divides `xi`, `xi-1` or `xi+1` (so
   `lambda = xi^2` is a `p`-unit not `1 mod p`: good reduction of `E`);
3. `s_0` or `s_1` is not `p`-integral (fixed targets must reduce);
4. `p` divides the norm of a nonvanishing arc constant: `h_+ h_-`,
   `e.(q-C)`, `w`, `K+w^2`, `m_1-m_2`, `det Gram(q,u)`, `4K-m`,
   `3K-w^2`, `2K-w^2` (the conditions (1)-(2) of notes 124, 128, 177);
5. `N(p) <= B(j)` for the fixed list of derivatives (the "p large compared
   with j" bound of notes 126, 127).

`Z` is finite and explicit. It depends on `xi` through (2), on the targets
through (3), and not on `l`, `p`, or any Galois group. The leading coefficient
of the minimal polynomial need not be excluded (see the base leaf).

## 3. J6, the load-bearing join (proved)

**Claim (J6).** The residue identity of notes 126, 127, 177 holds at every
degree-one prime of `k` outside the finite set `Z` of section 2, not only at
the infinitely many primes note 124 constructs.

**Proof.** Note 124 section 4 fixes the constants of an algebraic arc by
reducing them to the prime field via a primitive element, and it needs only
that the primitive element's minimal polynomial has a root mod `p`. That
construction gives infinitely many primes. But the reduction needed is
automatic at every degree-one prime: if `p` is a prime ideal of `O_k` of
residue degree one, then `O_k/p = F_p`, so the quotient map `O_k -> F_p`
exists, and it extends to `O_k[1/M]` whenever `p` does not divide the fixed
finite integer `M` of inverted denominators. The constants of the arc (the
masses with their fixed denominators) and `i` all lie in `O_k[1/M]` for one
fixed `M`, so they reduce at every degree-one prime `p` not dividing `M`.

The residue identity `p^j J_N = RHS_p` is a statement whose two sides are
computed from the arc data and `p` by finitely many operations. Notes 126 and
127 derive it for all sufficiently large `p` (their order count, the Legendre
reductions `P_{p-1} = 1`, `P_{p-2} = x`, and the recurrence are valid for every
`p` above a fixed bound `B(j)`); note 124 supplied only the reduction of the
arc constants, which is what "infinitely many" was for. Therefore the identity
holds at every degree-one prime `p` with `p` not dividing `M` and `N(p) > B(j)`
and the nonvanishing conditions (4) satisfied. Those exceptions are exactly
the finite set `Z`. QED.

**Why it is not circular.** The old worry was that a cofinite statement might
need density. It does not: `Z` is finite, so the complement is cofinite, and
the section 1 count and the Chebotarev step both use density one, which a
cofinite set has. The remark in the base leaf that "section 1's proof does not
extend to arbitrary infinite sets of primes" is beside the point, since `Z` is
finite.

This step is a hand argument; no program checks it. It is the one place where
the old "believe" became "read", and it is the reason the residue theorem is
now cofinite rather than merely infinite.

## 4. The three quoted theorems, and their application

Given J6, the residue theorem reduces to the trace being fixed, then to a
contradiction among the traces. The three standard inputs:

- **S1 (Hasse).** `|a_p| <= 2 sqrt(p)`. Needed so that for `N(p) in (X, 2X]`
  there are `O(sqrt X)` possible traces; a trivial bound `|a_p| <= 2p` would
  give `O(X)` and a divergent reciprocal sum. The program checks the bound at
  the listed primes and the count arithmetic below.
- **S2 (Frobenius).** `Frob_p` acts on `E[l]` with trace `a_p` and determinant
  `N(p) = p mod l`.
- **S3 (Chebotarev).** Every conjugacy class of `G = Gal(k(E[l])/k)` has
  Dirichlet density `#C/#G > 0`.

**The count (shown).** Each trace `a` with `P(a) != 0` has `|P(a)| <= C
X^{deg P/2}` and so `O(log X)` prime divisors, and at most `[k:Q]` primes lie
over each `p`. So exceptions of norm in `(X, 2X]` number `O(sqrt X log X)`,
and the sum of `1/N(p)` over them is `O(log X / sqrt X)`; over dyadic blocks
this sums to a finite value. The program checks the majorant
`sum_{n<=200} n / 2^{floor(n/2)} < 11` (its limit is `10`). Higher-degree
primes contribute `sum 1/N(p) < infinity`. So the exceptional set has
Dirichlet density zero.

**The application (shown, conditional on S3).** By J6 and the count, outside a
density-zero set `a_p` is one fixed integer `a_0`. Fix an odd prime `l`. For
any conjugacy class `C` of `G`, S3 gives positive density of primes with
`Frob in C`; removing the density-zero exceptional set leaves one, so every
`g in G` has `tr g = a_0 mod l`. The identity has trace `2`, so `a_0 = 2 mod l`.
Then `M` and `M^2` lie in `G`, so `tr M = tr M^2 = 2`, and `tr(M^2) =
tr(M)^2 - 2 det M` gives `2 = 4 - 2 det M`, so `det M = 1 mod l` (`l` odd).
The program proves this matrix identity for unknowns. Fix one good prime `p_0`
of norm `N` and take `l > N - 1` odd, `l` not dividing `N`; its Frobenius is in
`G` with `det = N mod l`, so `N = 1 mod l`, impossible since `0 < N-1 < l`.
The program checks this for all `N <= 4000` and it is trivial in general.
Hence no fixed integer works, contradiction.

This does not use that `E` has no complex multiplication, and `l` is arbitrary.

## 5. The residue formula at an arbitrary point (note 127, S5)

Note 127 (1) states, for equal inner masses and any fixed `j`, with
`N = 2p+2+3j`:

    p^j J_N = -4cm (-A)^j/(fm) sum_sigma h_sigma^p (sigma i)^(-j)
                (B0^j Q_sigma)(e,z),   Q_sigma = -m S(x_sigma)/R + 3(a_sigma.V)^2/2,

valid for all sufficiently large `p`, evaluated at `Y = e`, `V = z` after
differentiation. This is the polynomial/algebraic layer of the normal-form
computation. What the program re-checks exactly:

- `P_{p-1} = 1` and `P_{p-2} = x mod p` (the top Legendre reductions);
- the closed form `E_l = -P_l(x)^2 + (1-x^2) P_l'(x)^2 / (l(l+1))` summed as
  `S_0 + S_2 = (1+3x^2)/2 mod p` (note 127 section 5), verified as a
  polynomial identity for `p = 5, 13, 17, 29, 37`;
- the extreme-row determinants `-44640` and `14549760` of note 177 section 4.

The normal-form derivation itself (notes 126, 127) is read, not machine-checked,
so it stands as the named gap `S5`.

## 6. The isotropic case at zero (note 128 sections 4-5, S4)

If `d_0 != 0` but `d_0^2 = 0` at zero, the exact central solution is
`R = X^{-2}`, `Y = R e + (2/W)(R - sqrt R) d_0`, `V = W X e + (2X - X^2) d_0`,
`W^2 = 2K`. The base program and this one check the scalar identities: `Y^2 =
R^2`, the radial speed condition, `Y' = V`, `V' = -K Y/R^3`; and that
`(3/2)(a.V)^2` has `X^4` coefficient `3 B_sigma^2/2 != 0`.

The argument: some `B_sigma = a_sigma . d_0 != 0` (the orthogonal complement
of the nondegenerate inner plane contains no nonzero isotropic vector); the
loop-lifting of note 128 section 4 (hypergeometric monodromy has no invariant
line, and the image `F -> (F + 2yF')/R` is irreducible) kills the elliptic
parts; the remaining polynomial in `X(sigma T)` has a nonzero `X^4` term and
blows up at `1 + 3 W sigma T/2 = 0` while the other branch is regular,
contradicting constancy. So `d_0(0) = 0`. Read and hand-argued; not
machine-checked (gap `S4`).

## 7. Note 177, the excess-one half (S6)

At order `2p+3`, the degree bound gives `D_0 = p` with odd `sum l` (vanishing
at the pole by the reflection `q,u -> -q,-u`) or `D_0 = p+1` with excess one.
In the excess-one case a single shifted tide has `l = p-1`, whose unshifted
polynomial reduces to a multiple of `R^{-p}` independent of direction by
`P_{p-1} = 1` (checked here), so the shift derivative vanishes mod `p`; the
other choice is one outer bracket of two static tides, which vanishes since
static tides are independent of `V`. Hence `B0^j H_{2p+3}^sigma = 0` at the
constant point mod `p`. Read; the sign/reflection count is by hand (gap `S6`).

## 8. Program results, exactly

Command: `uv run totum three_bodies/leaves/b4-r-return-residue-arithmetic.totum.py`.

    b4-r-return-residue-arithmetic.totum.py: not finished
      (22 theorems; resting 9 on sorry, 5 on assumptions)

`--sorries` lists six named gaps, `sorries` in this note's numbering:

1. `hasse_bound_for_the_legendre_curve` (S1, quoted);
2. `frobenius_acts_on_torsion_with_trace_a_and_determinant_p` (S2, quoted);
3. `chebotarev_density_for_the_torsion_field` (S3, quoted);
4. `the_reduction_holds_at_every_degree_one_prime` (J6, hand proof above);
5. `the_isotropic_case_at_zero_uses_note_128_sections_4_and_5` (S4, read);
6. `the_residue_formula_holds_at_an_arbitrary_point_for_all_large_p` (S5, read).

## 9. Final statements, with the exceptional set

**Theorem A (arithmetic non-incidence; note 179 section 1).** Let `k` contain
`i`, `xi in k` with `xi^2 != 0,1`. There are no fixed `s_0, s_1 in k` such
that `S(xi) = s_0` and `S'(xi) = s_1` reduce correctly at all degree-one
primes of `k` outside a finite set. Equivalently, the set of degree-one primes
where both hold is finite. (Outside `Z` of section 2 the traces are all equal;
the count and Chebotarev then forbid it. Conditional on S1, S2, S3.)

**Theorem B (residue theorem; notes 177, 179 sections 2-4).** On an algebraic
arc of ties with the nonvanishing conditions (4) of section 2, the prescribed
equations `m S(xi) = 3K xi^2` and its derivative hold at every degree-one
prime outside `Z`, and separate the powers `X^k`, `k = 2,3,4`, excluding the
arc. Conditional on S4, S5, S6 and J6.

**Transfer to note 178.** The exclusion applies to every choice of inner pair,
so the arithmetic obstruction on later crossings of note 178 holds. It gives
an asymptotic exclusion only; it forces no approximation on a rational start
and proves neither RETURN nor a global radius bound.

## 10. What is still open

- S1, S2, S3: quoted standard theorems; proofs unread.
- S4, S5, S6: read or hand-argued analytic steps; not machine-checked.
- J6 is proved here but only by hand; no program checks the finite-presentation
  step.
- No rational start is decided. Node R and node M0 stay open. An asymptotic
  exclusion is not closure.

Strict closure fails: there is a `sorry` (six of them) and a join made only by
reading (J6, S4, S5, S6). Conditional progress, not closure.
