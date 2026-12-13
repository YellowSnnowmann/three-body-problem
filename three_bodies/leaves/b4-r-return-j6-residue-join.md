# b4-r-return-j6-residue-join: J6, the reduction at every degree-one prime

Residual `r-return-r7` (node R / M0: the residue J6 and its sources). This is
revision 3. It supersedes revision 1 of this file (and
`b4-r-return-residue-arithmetic`) for the **J6 join**; it edits neither of those,
and no other leaf.

Revision 3 changes two things over revision 2. First, it machine-checks the
order count "the first possible order is `N_j`" of notes 124/126/127 as exact
arithmetic (section 3.3): this is the uniformity-in-`p` core of S5, and it now
holds in the program. Second, it corrects the trace reduction: the identity is
`a_p = (-1)^d F_p(lambda)`, which is `a_p = F_p(lambda)` only at `p = 1 mod 4`;
revision 1's prime list was entirely `1 mod 4`, so it never saw the sign
(section 4).

**Status: proved-conditional. `strict_closed = false.`** J6 is *not* an
independent hand proof, and revision 1's claim that it was ("a uniform identity
over `O_k[1/M]`") does not hold in that form. J6's logical content is a finite,
checked assembly; its mathematical content is exactly two read inputs (J6a, S5).
Section 8 gives the precise obstruction to closing it here. **No step here
decides a rational start, and none closes node R or M0.** This is an asymptotic
arithmetic exclusion, not RETURN and not a radius bound.

Files: this note and `b4-r-return-j6-residue-join.chem.py` (31 theorems;
`--sorries` lists the seven gaps of section 8).

## 0. Joins by reading, and sources

Joins that no program checks (each is a named `sorry` or a read step in the
program):

- **J6a.** Bounded denominators: the arc's directing data lie in one fixed
  `O_k[1/M]`. Note 74 section 6, read. Named gap.
- **S5.** The residue identity (1) of note 127 holds modulo `p` at *every* prime
  `p > B(j)`, not merely at the infinitely many primes note 124 section 4
  constructs. Notes 124/126/127, read. Named gap. **S5 is J6's real content.**
- **S1.** Hasse, `|a_p| <= 2 sqrt(p)`. Quoted (Sutherland 18.783 notes 8, thm
  8.3); proof unread.
- **S2.** Frobenius on `E[l]` has trace `a_p` and determinant `N(p) mod l`.
  Quoted (Sutherland 18.786 notes 22, cor 22.2); proof unread.
- **S3.** Chebotarev (Dirichlet density `#C/#G`). Quoted (Sutherland 18.785
  notes 28, thm 28.9); proof unread.
- **S4.** Note 128 sections 4-5: the hypergeometric monodromy has no invariant
  line, so the elliptic parts cancel, and the uncancelled `X^4` pole contradicts
  constancy. Read; not machine-checked.
- **S6.** Note 177 section 3: the excess-one half
  `B0^j H_(2p+3)^sigma = 0` at the constant point. Read; the reflection/sign count
  is by hand.
- **J4.** That notes 127, 177, 128 supply the normalisation of the residues (1)
  and (2) is read (base leaf `r2-g6-r-note179-sec1-2-two-residues`).

Sources (read status):

| Source | Status |
| --- | --- |
| Note 74 section 6 (bounded denominators) | read |
| Note 124, all sections | read |
| Note 126 sections 1-2 | read for the order count |
| Note 127 sections 1-6 | read |
| Note 128 sections 1-5 | read |
| Note 177 sections 1-5 | read |
| Note 178, all sections | read |
| Note 179, all sections | read |
| base leaves `r2-g6-r-note179-sec1-2`, `-sec3-4` | read |
| `b4-r-return-residue-arithmetic` (revision-1 sibling) | read |
| Sutherland 18.783 notes 8, thm 8.3 (Hasse) | statement read, proof unread |
| Sutherland 18.786 notes 22, cor 22.2 (Frobenius) | statement read, proof unread |
| Sutherland 18.785 notes 28, thm 28.9 (Chebotarev) | statement read, proof unread |

No float run is used as proof; every number below is exact.

## 1. What J6 is, and what it is not

Node R asks: a launch reached by the same orbit, at any trip index, forces a
return, or the orbit already has a global radius bound. The route through the
residue theorem is: on a returning spatial excursion whose peak is large, the
six-component record cannot be well approximated by real algebraic tuples of
bounded degree and polynomial height (note 178), because the two residues
`S(xi)`, `S'(xi)` cannot both be fixed at all large degree-one primes (note 179
section 1) and, on an algebraic arc of ties, the residues force prescribed
equations and then exclude the arc (note 179 sections 2-4).

Both halves need the residue computation at a set of primes of **positive
density**, not merely an infinite set:

- the trace argument needs all but a density-zero set of degree-one primes to
  have one trace (then Chebotarev);
- note 179 section 2 asserts the residue identity "at every degree-one prime
  outside a finite set" and does not prove it.

Note 124 section 4 only constructs an infinite set of primes where the reduction
works (an elementary root-existence argument). It does not say the reduction
holds at all but finitely many degree-one primes. That gap is J6.

**Revision 1's error.** Revision 1 proved J6 as "a uniform identity over a fixed
ring `O_k[1/M]`", then reduced it by applying the quotient `O_k[1/M] -> F_p`.
There is no such single identity. The residue identity is a *family* of
congruences, one for each prime, and the derivation depends on `p` three ways
(section 3.4). Applying one ring homomorphism "to the whole computation" is not
available. What *is* available is a per-prime derivation (S5) plus the elementary
observation that a degree-one prime reduces the fixed directing data. This
revision separates these and calls the assembly what it is.

## 2. Precise statement of J6 and the exceptional set

Let `k` be a number field containing `i`. Let `(q, u, r, e, z)` be an **algebraic
arc**: each entry a power series in `t` with coefficients in `k`, regular at `0`,
satisfying the physical identities (`r^2 = q^2`, `e^2 = 1`, `A = m`), with
`s = t^b`, `b >= 1`. Fix a positive integer `j`, and let `N_j = 2p + 2 + 3j`.

**Claim (J6).** There is a finite set `Z_J6` of primes of `k` such that for every
prime `p` of `k` of residue degree one with `p` not in `Z_J6`, the residue
identity of note 127 (1) holds:

    p^j J_{N_j}  ==  -4cm (-A)^j/(fm) sum_sigma h_sigma^p (sigma i)^(-j)
                       (B0^j Q_sigma)(e,z)   mod p,

where all arc constants are reduced `mod p`, evaluated at `Y = e, V = z` after
differentiation, and `Q_sigma = -m S(a_sigma.Y/R)/R + 3(a_sigma.V)^2/2`.

The exceptional set for this residue statement is

    Z_J6 = { p : p | M }  union  { p : N(p) <= B(j) },

where `M` is a fixed integer whose prime divisors are the denominator primes of
the arc's directing data and the norms of the designated nonzero arc constants
`h_+ h_-`, `w`, `K + w^2`, `m_1 - m_2`, `det Gram(q,u)`, `4K - m`, `3K - w^2`,
`2K - w^2` at `t = 0` (the conditions (1)-(2) of notes 124, 128, 177), with `2`
and `i` inverted; and `B(j)` is a fixed bound depending on `j` and the order
cutoff, not on the arc.

For the trace argument (note 179 section 1) `Z` adds the primes where `xi^2` is
`0` or `1 mod p`, or where `s_0, s_1` fail to reduce — finitely many more.

Both sets are finite, so `Z_J6` is finite; the complement is cofinite, hence of
Dirichlet density one (degree-one primes have density one, section 3.1).

## 3. The proof, restructured

### 3.1 The elementary degree-one assembly (checked)

Let `p` be a prime of `O_k` of residue degree one, so `O_k / p = F_p`. The
quotient `rho_p : O_k -> F_p` is a ring homomorphism. It is nonzero on integers
not divisible by `p`, so it extends to `O_k[1/M] -> F_p` whenever `p` does not
divide `M`. This is the point note 124's root-existence argument was reaching
for: it is only needed to *produce* primes at all; at a degree-one prime the
reduction is automatic. (For a prime of degree `d > 1` the residue field is
`F_{p^d}`, and the Fermat/Legendre reductions below would be wrong — that is why
only degree-one primes are used.)

Several elementary facts are checked in the program:
`the_fixed_denominator_set_inverts_at_every_prime_outside_it` (for `M = 2*3*5*7*11`
and every odd prime `p <= 800`, `M` is invertible `mod p` exactly when `p` is not
one of the five); `degree_one_primes_have_density_one` (the finite majorant
`sum_{q>=2} 1/q^2 < 1`, the standard count of higher-degree primes). A field `k`
containing `i` has `O_k/p = F_p` with `i in F_p`, so `p = 1 mod 4`; `p = 2` is
excluded. All of this is elementary; it is the *whole* of J6 that is genuinely
free of new input.

### 3.2 J6a: bounded denominators (read)

**Fact (note 74 section 6, read).** An algebraic power series over a number field
has only finitely many bad primes: a finite set `S_0` of primes of `k` such that
every coefficient lies in `O_k[1/S_0]`. The argument there: a minimal polynomial
relation over `k` in the series, substitute the truncation through degree `m`
past the order `r` of the derivative's vanishing, divide by `s^(r+m+1)`; at
`s = 0` the equation is linear in the tail with nonzero slope, and the recursion
adds no new denominator prime. Component-wise it holds for each of `q, u, r, e,
z`. So the directing data lie in `O_k[1/M_0]` for one fixed `M_0`.

Only the **constant terms** of the arc enter the residue identity's right side
(it is evaluated at `Y = e, V = z`, `R = 1`): these are the launch point, finitely
many algebraic numbers. J6a supplies their reduction. It is read, not re-proved;
the program records it as the named gap `bounded_denominators_of_the_directing_data`.

### 3.3 S5: the per-`p` validity of the residue formula (read) — J6's real content

The residue identity of note 127 (1) is derived by the normal-form computation of
notes 124 (sections 1-3), 126 (section 1) and 127 (sections 2-5). That
computation:

- uses ring operations, and divides only by the frequency `p` (cleared by the
  factor `p^j`), by factorials of indices at most `N_j/3 < p` (which needs
  `p > 3j + 2`), by `2, 4, i`, and by the designated units of `M`;
- uses the Legendre reductions `P_(p-1) = 1`, `P_(p-2) = x`, the hypergeometric
  recurrence, and the polynomial identity `S_0 + S_2 = (1+3x^2)/2`;
- is stated in the notes "for all sufficiently large odd primes `p`".

The threshold is fixed: `max(17, 3j+2)` (note 126 takes `p > 17`). So the
derivation is a computation that runs for every `p` above the fixed bound. What
the program re-checks exactly, at **all odd primes below 60** (not at the five of
revision 1):

- `binom(d,j) = (-1)^j binom(2j,j)/4^j mod p` for `j <= d` (denominators powers
  of 2, so this holds at every odd prime);
- the hypergeometric recurrence `(k+1)^2 f_(k+1) = (k+1/2)^2 f_k mod p`;
- `P_(p-1) = 1`, `P_(p-2) = x mod p`;
- `S_0 + S_2 = (1+3x^2)/2 mod p`, whose sum ranges `[2,p-3]`, `[3,p-4]` move with
  `p` — one of the three `p`-dependences of section 3.4, not the only one.

The uniformity that S5 needs is the **order count** ("first possible order
`N_j`") of notes 124/126/127, and it too is checked. Model the bracket costs of
note 126 section 1 as arithmetic: an outer `Z_2` bracket raises the order by 3
and adds one denominator, an inner `Z_2` bracket raises it by 2 and adds none,
every other bracket raises it by at least 4 and adds at least one. From a source
of order `s` (`s = 2p+1` for note 126's odd residue, `2p+2` for note 127's even
residue), the least order at which `j` denominators have accumulated is `s+3j`,
attained **only** with `j` outer `Z_2` brackets and nothing else. The program
checks this for `s = 1, 2` and `j = 1..10`
(`the_order_count_forces_the_residue_structure`): the minimiser is unique, so
`N_j = 2p+1+3j` or `2p+2+3j` is the first possible order, with the `p`-dependence
only in the source order `s`. This is the arithmetic core of S5's uniformity, and
it holds for every `p` simultaneously. What remains of S5 is the identification of
this count with the actual Lie-series coefficient — the normal-form step — which
is read.

The derivation itself is read, not machine-checked; the program names it
`the_residue_formula_holds_for_every_prime_above_the_bound` (gap S5, now
supported by the order count and the polynomial ingredients above). An
independent exact check of the residue at small primes already exists in the
repository: `tests/test_b_clock_residue.py` recovers note 124's residue and note
179's `j = 1` log term from the radial clock series at `p = 5, 7`; it is finite
evidence, not a proof, and it is not run here.

### 3.4 Why there is no single fixed-ring identity

Revision 1's reduction needs the residue identity to be the reduction of one
element of `O_k[1/M]`. It is not, for three independent reasons, all visible in
the notes:

1. **Moving sum ranges.** `S_0 + S_2 = (1+3x^2)/2` is a family of identities, one
   per `p`, over ranges `[2,p-3]` and `[3,p-4]`. There is no fixed polynomial sum.
2. **`p`-dependent binomials.** `binom((p-1)/2, j)`, the coefficients of `F_p`,
   depend on `p` (they reduce to the fixed `(-1)^j binom(2j,j)/4^j`, but only as a
   congruence).
3. **A Frobenius power.** The right side carries `h_sigma^p`, which equals
   `h_sigma` **only in the prime field** `F_p`, i.e. only at a degree-one prime.
   This is exactly why note 179 restricts to degree-one primes.

So the honest statement is a family of congruences, `{ Congruence_p }`, each
derived by the same normal-form computation (S5), one per degree-one prime. The
assembly (3.1 + 3.2 + S5) is what gives J6; nothing is gained by pretending it is
one ring statement. This is the precise sense in which revision 1 oversold J6.

### 3.5 Why it is not circular

Revision 1's base leaf worried that "section 1's proof does not extend to
arbitrary infinite sets of primes (it uses density)". Correct, and that is why
J6 matters: the reduction must hold on a set of density one. But `Z_J6` is
**finite**, so its complement is cofinite, and a cofinite set of degree-one
primes has Dirichlet density one. Nothing assumes what it proves: 3.1 is the
definition of residue degree one, 3.2 is note 74 section 6, 3.3 is S5.

## 4. The trace-reduction half, fully shown (no unread input)

The trace half of note 179 section 1 is unconditional and machine-checked here.
Fix `xi in k` with `xi^2 != 0, 1`. If `S(xi) = s_0` and `S'(xi) = s_1` reduce at
a prime, then by the polynomial identity

    F = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S'

the trace `a_p = F_p(xi^2)` reduces to `alpha = 2(1+xi^2)(1-s_0) +
2xi(1-xi^2)s_1 in k`. The program:

- proves the identity for unknowns with no division by `xi`
  (`F_is_recovered_from_value_and_derivative`), from the ODE
  `y(1-y)F'' = (2y-1)F' + F/4` as a hypothesis;
- verifies the reduction numerically at every `xi` and every prime `p = 1 mod 4`
  below 60: `s_0 = S(xi)`, `s_1 = S'(xi)` built from `F_p`, and
  `alpha = F_p(xi^2) = a_p` by point count
  (`value_and_derivative_reduce_to_the_trace_at_every_listed_point`);
- proves `a_p = (-1)^d F_p(lambda)` for **every** odd prime `p` and every
  `lambda != 0,1`, by counting the points of `v^2 = u(u-1)(u-lambda)`
  (`the_trace_equals_plus_or_minus_F_of_lambda`), `a_p = F_p(lambda)` at the
  `p = 1 mod 4` primes (`the_trace_equals_F_of_lambda_at_degree_one_primes`), and
  the failure of the naive form at each `3 mod 4` prime below 60
  (`the_naive_trace_identity_fails_at_primes_three_mod_four`);
- checks the Hasse bound as `a_p^2 <= 4p` at all those points
  (`the_listed_traces_obey_hasse`, the finite part of S1).

**A correction the wider prime list exposed.** Revision 1 tested only
`p in {5,13,17,29,37}` — every one `1 mod 4` — so it checked `a_p = F_p(lambda)`
and never saw the sign. The identity is really `a_p = (-1)^d F_p(lambda)`, with
`d = (p-1)/2`; at `p = 3 mod 4`, `a_p = -F_p(lambda)`. The program confirms the
failure of the naive form at `p = 7, 11, 19, ...` for the odd/even split, and the
`1 mod 4` restriction is exactly the degree-one condition of a field containing
`i`. This is a genuine sharpening of the source-reading support; it does not
change the conclusion (degree-one primes are `1 mod 4`), but it says the trace
step is only valid where the notes use it.

## 5. The three quoted theorems (S1, S2, S3) and their application

Given J6, the trace argument reduces to a statement about Frobenius traces.

**The count (shown).** Each trace `a` with `P(a) != 0` (`P` the primitive min
poly of `alpha`) has `|P(a)| <= C X^{deg P/2}`, hence `O(log X)` prime divisors,
and at most `[k:Q]` primes lie over each `p`. So exceptions of norm in `(X, 2X]`
number `O(sqrt X log X)`, and the sum of `1/N(p)` over them is `O(log X /
sqrt X)`; over dyadic blocks this converges. The program checks the majorant
`sum_{n<=200} n / 2^(floor(n/2)) < 11` (its limit is `10`). So the exceptional set
has Dirichlet density zero.

**The application (shown, conditional on S3).** By J6 and the count, outside a
density-zero set `a_p` is one fixed integer `a_0`. Fix an odd prime `l`. For any
conjugacy class `C` of `G`, S3 gives positive density of primes with `Frob in C`;
removing the density-zero exceptional set leaves one, so every `g in G` has
`tr g = a_0 mod l`. The identity has trace `2`, so `a_0 = 2 mod l`. Then `M` and
`M^2` lie in `G`, so `tr M = tr M^2 = 2`, and `tr(M^2) = tr(M)^2 - 2 det M` gives
`2 = 4 - 2 det M`, so `det M = 1 mod l` (`l` odd). The program proves the matrix
identity for unknowns. Fix one good prime `p_0` of norm `N` and take `l > N - 1`
odd, `l` not dividing `N`; its Frobenius is in `G` with `det = N mod l`, so
`N = 1 mod l`, impossible since `0 < N - 1 < l`. The program checks this for all
`N <= 4000`; it is trivial in general. Hence no fixed integer works.

This does not use that `E` has no complex multiplication, and `l` is arbitrary.

## 6. The read analytic steps (S4, S6)

**S4 (isotropic case at zero).** If `d_0 != 0` but `d_0^2 = 0` at zero, the exact
central solution is `R = X^(-2)`, `Y = R e + (2/W)(R - sqrt R) d_0`,
`V = W X e + (2X - X^2) d_0`, `W^2 = 2K`. Some `B_sigma = a_sigma . d_0 != 0`
(the orthogonal complement of the nondegenerate inner plane contains no nonzero
isotropic vector); the loop-lifting of note 128 section 4 (hypergeometric
monodromy has no invariant line; the image `F -> (F + 2yF')/R` is irreducible)
kills the elliptic parts; the remaining polynomial in `X(sigma T)` has a nonzero
`X^4` term and blows up at `1 + 3W sigma T/2 = 0` while the other branch is
regular, contradicting constancy. So `d_0(0) = 0`. Read and hand-argued; not
machine-checked.

**S6 (excess-one half).** At order `2p+3`, the degree bound gives `D_0 = p` with
odd `sum l` (vanishing at the pole by the reflection `q,u -> -q,-u`) or `D_0 =
p+1` with excess one. In the excess-one case a single shifted tide has `l = p-1`,
whose unshifted polynomial reduces to a multiple of `R^(-p)` independent of
direction by `P_(p-1) = 1` (checked here: `the_top_two_legendre_polynomials_reduce_trivially`);
the other choice is one outer bracket of two static tides, which vanishes because
static tides are independent of `V`. Hence `B0^j H_(2p+3)^sigma = 0` at the
constant point `mod p`. Read; the sign/reflection count is by hand.

## 7. Program results, exactly

Command: `uv run chemlean three_bodies/leaves/b4-r-return-j6-residue-join.chem.py`.

    b4-r-return-j6-residue-join.chem.py: not finished
      (31 theorems; resting 11 on sorry, 5 on assumptions)

`uv run chemlean --sorries` on the same file lists seven named gaps:

1. `bounded_denominators_of_the_directing_data` (J6a, note 74 section 6, read);
2. `the_residue_formula_holds_for_every_prime_above_the_bound` (S5 = J6's real
   content, notes 124/126/127, read);
3. `hasse_bound_for_the_legendre_curve` (S1, quoted);
4. `frobenius_acts_on_torsion_with_trace_a_and_determinant_p` (S2, quoted);
5. `chebotarev_density_for_the_torsion_field` (S3, quoted);
6. `the_isotropic_case_at_zero_uses_note_128_sections_4_and_5` (S4, read);
7. `the_excess_one_half_of_note_177_vanishes_at_the_constant_point` (S6, read).

The program's passing theorems are the exact finite checks of sections 3-6 (the
`binom` reduction, the hypergeometric recurrence, the two top Legendre
reductions, the `S_0 + S_2` identity, the **order count** for `s = 1,2` and
`j = 1..10`, the `a_p = (-1)^d F_p` point count across many primes, the concrete
`(S,S') -> alpha -> a_p` reduction, the `(S,S') -> F` identity for unknowns, the
two matrix identities, the norm step, the dyadic majorant, the M-invertibility
model, and the two extreme-row determinants). None of these is J6; J6 is the
assembly `J6_follows_from_the_elementary_reduction_and_S5` of section 3.

## 8. Verdict, and the precise obstruction to strict closure

**What is proved here.** The logical content of J6 — that a degree-one prime
outside `Z_J6` reduces the fixed directing data (`J6a`) and that the residue
identity holds there (`S5`) together give the cofinite statement — is a finite
assembly, and it is checked. The trace half of note 179 section 1 is fully shown,
including the sign correction of section 4. The count, the matrix and norm steps,
and the polynomial layer of the residue derivation are checked.

**What is read, and why `strict_closed` fails.** J6's mathematical content is
exactly the two named inputs, and neither is fully machine-checkable in chemlean:

- **S5** is a derivation in the Poisson algebra of formal series (the normal
  form of notes 122-128). chemlean proves scalar and polynomial identities and
  finite arithmetic; it cannot express the split/primitive/bracket recursion that
  produces the residue, so S5 cannot be re-derived in a `*.chem.py`. What the
  program *does* check is S5's uniformity core — the order count of section 3.3,
  which is the part whose proof could in principle depend on `p` — and its
  polynomial ingredients, at many primes. That is strong support for S5 but not
  S5 itself; the remaining step is the identification of the Lie series with the
  count.
- **J6a** is note 74 section 6, an argument about denominators of an algebraic
  series; read, not re-proved.
- **S1, S2, S3** are deep standard theorems (Hasse's bound, the Frobenius action
  on torsion, Chebotarev); their proofs were not read and cannot be supplied here.
- **S4** is an analytic monodromy fact; **S6** a combinatorial parity count.

The exact obstruction, therefore, is: J6 is *not* an independent theorem. It is
the pair (J6a, S5) plus an elementary degree-one reduction. Revision 1's
"proved by hand" referred only to the elementary reduction; the substance is
read. The obstruction is sharp: the three `p`-dependences of section 3.4 resolve
(the sum-range identity `S_0 + S_2` and the binomial congruence are general
identities, re-checked here at many primes, and the Frobenius power
`h_sigma^p = h_sigma` is exactly the degree-one hypothesis), so the part of S5
that is not a general identity is the order count together with the
identification of the Lie/Darboux series with it. The count is machine-checked;
what blocks strict closure is precisely (i) that identification (a normal-form
computation outside chemlean's language) and (ii) the unread deep theorems
S1-S3. No `*.chem.py` here can close J6 — the status stays
`proved-conditional` until either S5 is formalised as a new proof rule in
chemlean (a separate PR) or the residue route is replaced.

**Consequences for R and M0.** The residue theorem is cofinite, hence
density-one, which is what the trace argument needs. But this is an asymptotic
exclusion only: `note 178`'s last line holds ("Nothing here forces even one
approximation that accurate on a motion starting at a rational point"), so
**no rational start is decided, and nodes R and M0 stay open.** The companion
leaf `b4-r-return-ap-height-at-records` shows that even the exclusion `(Ex)` that
this residue route supports needs an approximant of exponent above `C(H,D)`,
which is open in space; J6 does not alter that.

## 9. Smaller statements left

1. Formalise S5 (the normal form) as a chemlean proof rule, so the residue
   identity is machine-checked rather than re-checked ingredient by ingredient.
2. Prove S1, S2, S3 (quoted; nothing rests on their proofs except their
   statements).
3. Machine-check note 128 section 4 (the hypergeometric monodromy) and re-derive
   the residue formula at `xi != 0` (note 127's appendix checks only the radial
   pole).
4. Recheck the sign of the log term of note 177 (3). It is not load-bearing.
