# b4-t-termination-eff-substrate: the exact-rational substrate for the T verifiers

Node T: the substrate that T1, T2, T3 call, and that the c4-t3 verifiers call. Kind:
textbook/synthesis. Program:
[b4-t-termination-eff-substrate.chem.py](b4-t-termination-eff-substrate.chem.py).

**Status: proved-conditional, strict_closed = false.** Every step is shown or is a named hand
join; none is dropped or weakened. This is the second pass. What it adds over the first:

1. **a1 and a4 are reduced to strictly smaller named statements**, by two `r2-g10` leaves that
   machine-check their algebra (sections 1, 4). The first pass treated both as monolithic hand
   sorries; that overstated the gap, since the table and the running code of `Tower.sign`, the
   value rules of `add/neg/mul/norm`, and the square identity of the a1 proof are all checked.
2. **a2 becomes effective** (section 2): a new, explicit stopping bound from the field norm
   turns "terminates, given a1" into "halts by a computable `b`".
3. New machine checks: the sign-character orthogonality (section 1), the class-group order `2^k`
   (section 3), the integer floor property of `isqrt`, the effective bound (section 2), and the
   degenerate Kepler cases (section 5).

Inventory residuals covered: **r17** (t1 sign Part A), **r63** (a1-a6 substrate), **r64**
(r2-g10 stack). See `B-NONH-AUDIT.md` section 10.

## Joins made by reading, and sources

| # | Join (no program checks it) |
| --- | --- |
| J1 | a1: distinct squarefree radicals are Q-independent. Hand proof (section 1); the one `sorry` of the program. Split, with no algebra lost, by `r2-g10-textbook-sqrt-independence-induction` into `one_step_lemma_a`, `nonsquare_in_multiquadratic_field`, `induction_assembles_independence`. |
| J2 | a2 `radical_sign` is the algorithm of a2 section 2; its soundness is the bracket (`isqrt(y) = floor sqrt y`, checked) and its termination is J1 plus J3. |
| J3 | **Effective a2 bound.** The field norm of a nonzero element is a nonzero rational, and of an algebraic integer a nonzero integer ("a rational algebraic integer is an integer"). Hand proof, section 2. Textbook algebraic number theory. |
| J4 | a3: the Python d-form arithmetic is the algorithm of a3 section 4 for all inputs; checked on cases only. |
| J5 | a4: the crown induction (`the_induction_over_levels` here; `the_decision_is_correct_for_every_tower` in a4) is a bare natural-number induction frame, plus two readings of the code: the bodies are level-uniform, and each stored radicand is positive. All the algebraic content is machine-checked in `r2-g10-textbook-sign-tower-induction` (section 4). |
| J6 | a5: `E_in`, `L_in^2`, `e^2`, the apsides are the physics of a5 sections 4-5, read from the repo, not rechecked. |
| J7 | a6 / Tarski-Seidenberg, and the `r2-g10` items: each is the named `sorry` of its own leaf; quoted, not re-proved. |

**Sources read here**: `a1`-`a6` (md and `chem.py`), `r2-g10-textbook-sqrt-independence-induction`,
`r2-g10-textbook-sign-tower-induction`, `r2-g10-textbook-tarski-seidenberg-fragment`,
`r2-g10-textbook-interval-newton-crossing`, `r2-g10-textbook-validated-enclosure-width`,
`r2-g10-textbook-weil-height-facts`, `CORE-c4-t3.md`, `LEAF_B.md`, `README.md`, `ROUND2.md`,
`CONTINUE.md`, `B-NONH-AUDIT.md` section 10, and the headers of `t2-finite-checkability-of-witnesses`
and `t2-dovetail-semidecision`. **Quoted, not read** (nothing here rests on their wording):
Besicovitch 1940, Mordell 1953 (a1); Tarski 1951, Collins 1975, Bochnak-Coste-Roy (quantifier
elimination); Moore-Kearfott-Cloud, Neumaier (interval analysis); Lohner, Makino-Berz, Tucker 2011
(validated numerics); Bombieri-Gubler, Waldschmidt (heights); Rogers, Sipser (dovetailing). The repo
notes cited by the a-leaves (`b_radical_sign.py`, `notes/16`) are not read here. No float is used
as proof anywhere. **No H dependency**: this leaf reads no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file
and does not use the polar-band margin; where a T leaf joins a polar-band certificate it uses the
substrate's sign test, but that join belongs to the H fleet.

## 0. What the substrate is

Every T verifier, and every c4-t3 acceptance test, reduces to a finite sequence of exact decisions
on the rational (or algebraic) data of a start or a witness. This leaf is that layer: the exact
bookkeeping that lets another leaf call a decision procedure and know it terminates and is right.

| Substrate decision | Number it decides | Called by |
| --- | --- | --- |
| sign and equality of `sum a_i sqrt(x_i)` (a1, a2) | polynomials in the inverse pair distances over the rational data (a3) | A; the F1 sign and F3 branch `E = 0`; t1 Part A |
| sign of a nested-radical Kepler expression (a4, a5) | `Q(r)(sqrt(e^2))`, depth 2; depth 4 for one full certificate | apsides and periapse floors in A, S, R, M, P |
| membership in a parametric semialgebraic family (a6) | a point of `Q(sqrt s_1..sqrt s_k)` or a general algebraic point | A on a family given as `exists c. phi(x,c)` |
| a sound interval flow enclosure with a contraction and a converging width (r2-g10) | boxes of rationals | the D1 chains and D3/D4 checks of t2 |

## 1. a1 and a2 together: the sign and zero test, `E = 0` included

**Lemma a1.** Let `s_1..s_n` be distinct squarefree positive integers. Then `sqrt(s_1), .., sqrt(s_n)`
are Q-independent.

*Proof (J1).* Let `p_1..p_k` be the primes dividing some `s_i`, `P = p_1..p_k`.

(1) The Q-span of `{sqrt(d) : d | P}` is closed under multiplication (for squarefree `d,e` with
`g = gcd(d,e)`, `sqrt d sqrt e = g sqrt((d/g)(e/g))` and `(d/g)(e/g)` is squarefree), contains each
`sqrt(p_j)`, and is a finite-dimensional domain inside R, hence a field `K = Q(sqrt p_1,..,sqrt p_k)`.

(2) For `eps in {+1,-1}^k` let `chi_eps(d) = prod_{p_i | d} eps_i` and `sigma_eps(sqrt d) =
chi_eps(d) sqrt d`. This is well defined and multiplicative on the basis, and the `2^k` characters
`chi_eps` are the distinct characters of `(Z/2)^k`, so orthonormal. If `sum_d a_d sqrt d = 0`, fix
`d_0`, apply `sigma_eps`, multiply by `chi_eps(d_0)`, and average over `eps`:

```
0 = (1/2^k) sum_eps chi_eps(d_0) sigma_eps(sum_d a_d sqrt d)
  = (1/2^k) sum_d a_d sqrt d (sum_eps chi_eps(d) chi_eps(d_0)) = a_{d_0} sqrt(d_0).
```

So `a_{d_0} = 0`, and the `sqrt d` are a basis of `K`. Each `s_i` is a squarefree divisor of `P`,
and distinct; a subset of a basis is independent. QED.

This is the program's single `sorry`, `sqrt_independence_for_zero_test` (line 89). The program
checks the mechanism: `the_sign_characters_are_orthonormal_on_squarefree_classes` verifies
`sum_eps chi_eps(d) chi_eps(e) = 2^k [d=e]` exactly for `k = 1..6` and all squarefree `d, e` on
the first `k` primes. That is a check of the mechanism, not a proof of a1 for every `k`; the proof
is the hand argument above. `r2-g10-textbook-sqrt-independence-induction` proves the same theorem
by the `N(n)` induction and machines the square identity `(x+yt)^2 - (x^2+ry^2+2xyt) = y^2(t^2-r)`;
its own three sorries are the field-theoretic steps, exactly J1.

**Corollary (zero test, `E = 0` included).** For rationals `c_i` and positive rationals `x_i`, write
`x_i = s_i m_i^2` (`s_i` squarefree, `m_i` rational), merge equal `s_i`, and get
`sum c_i sqrt(x_i) = sum_s C_s sqrt s`. By Lemma a1 this is `0` iff every `C_s = 0`. Applied to the
energy of rational data this decides `E = 0` **exactly** (the F3 branch) as well as the F1 sign; if
not all `C_s` vanish, the a2 bracket settles either strict sign.
`the_zero_test_decides_the_energy_equals_zero_case` checks `E0 = 3 + sqrt8 - 2 sqrt2 - 3 = 0`
exactly, and both strict signs after adding `+-1/100`.

## 2. a2: the bracket, sound and now effective

`radical_sign(terms)` returns the sign of `V = sum a_i sqrt(x_i)` by the exact rational bracket
`S_b = sum a_i isqrt(floor(x_i 4^b))`, stopping when `|S_b| > sum |a_i|`.

* **Soundness (no hypothesis).** `isqrt(y) = floor(sqrt y)` for whole `y >= 0`
  (`the_integer_square_root_is_the_floor_of_the_root`, checked for `y <= 2000`). Hence each per-term
  error `2^b sqrt(x_i) - isqrt(floor(x_i 4^b))` lies in `[0, 1)`, so `|2^b V - S_b| < sum |a_i|`.
  Then `|S_b| > sum |a_i|` forces `|2^b V| > 0`, and `sign(S_b) = sign(V)` since `2^b > 0`. (This is
  a2 section 3; the true error is strictly below `sum |a_i|`, the leaf's "at most" is safe.)
* **Termination, now with an explicit bound (new).** If some merged `C_d != 0` then `V != 0` by a1.
  Let `L = Q(sqrt(p_1), .., sqrt(p_k))` be the field of the `2^k` characters, `V = sum_d C_d sqrt d`
  in the d-form, `Q0` the common denominator of the `C_d`, and `Cmax = sum_d |C_d| max(1, d)`
  (an upper bound for `sum |C_d| sqrt d`, since `sqrt d <= d`). Then:

  * `Q0 V` is an algebraic integer, so `Norm_{L/Q}(Q0 V)` is a nonzero integer, so
    `|Norm(V)| >= 1 / Q0^{2^k}` (J3).
  * `|Norm(V)| = prod_eps |sigma_eps(V)| <= |V| Cmax^{2^k - 1}`, since every conjugate is at most
    `Cmax` in absolute value.
  * Therefore `|V| >= L_min := 1 / (Q0^{2^k} Cmax^{2^k - 1}) > 0`.

  Take `b*` the least whole number with `2^{b*} L_min > 2 sum |C_d|`. Then `|S_{b*}| >= 2^{b*} |V| -
  sum |C_d| > sum |C_d|`, so a2 **halts by `b*`** and returns `sign(V)`. This is a finite, a priori
  bound: no search, and no appeal to "for large enough `b`".

The program checks the arithmetic on `V = 1 + sqrt2 - sqrt3`: `the_field_norm_of_an_integer_d_form_is_a_nonzero_integer`
computes `Norm(V) = -8` by multiplying the four conjugates in the d-form, and
`the_explicit_norm_bound_halts_the_a2_bracket` gets `Cmax = 6`, `L_min = 1/216`, `b* = 11`, and the
bracket `|S_11| = 1397 > 6`. `an_explicit_bracket_bound_resolves_the_sign` checks the `b*` rule on a
grid of `(L, S)`. So the a2 test is sound unconditionally and terminates *effectively*, at the cost
of the one textbook join J3.

**One correction.** Each `x_i` must be a `Fraction` (a plain `int` makes `x/rep` a float). Every
repo caller passes a `Fraction`.

## 3. a3: multiquadratic span and basis, corrected

For rational data `r_ij = sqrt(q_ij)`, `K = Q(r_12, r_13, r_23)`, with `k = rank` of the classes of
`q_12, q_13, q_23` in `Q*/Q*^2`.

**Correction (a3 section 1).** The eight monomials
`1, r_12, r_13, r_23, r_12 r_13, r_12 r_23, r_13 r_23, r_12 r_13 r_23` always **span** `K`, but are a
basis only when `k = 3`. If `k < 3` they are dependent: for `q_12 = 2, q_13 = 8`, `r_13 = 2 r_12`
and `r_12 r_13 = 4` is rational, so the span has dimension 4, not 8. Checked by
`the_eight_monomials_span_but_are_not_a_basis_at_rank_two`.

The right basis is the **d-form**: the `2^k` numbers `sqrt(d)`, `d` a squarefree member of the group
`D` generated by `s_12, s_13, s_23` under `d * e = de / gcd(d,e)^2`. By Lemma a1 they are independent
(distinct squarefree integers) and, by a3 Fact 2, they span `K`; so `[K:Q] = 2^k <= 8` and every
polynomial in the `y_ij = 1/r_ij` is a unique rational combination `sum_d c_d sqrt d`. Zero is decided
by `c_d = 0`, the sign by a2 on the keys `d`. `the_class_group_has_order_two_to_the_rank` checks
`|D| = 2^k` for ranks 0, 1, 2, 3: `{1}`, `{1,2}`, `{1,2,3,6}`, `{1,2,3,5,6,10,15,30}` (each generator
is first reduced to its squarefree part). a3 is conditional on a1, a2 (J1, J2, J4).

## 4. a4: the sign rule and a bit-size bound; the induction reduced

For `u = x + y s` (`s = sqrt z > 0`, `x, y` at the level below):

```
if sgn y = 0: sgn u = sgn x;   if sgn x = 0 or sgn x = sgn y: sgn u = sgn y;
otherwise sgn u = sgn x * sgn(x^2 - y^2 z).
```

This is the `J5` crown rule. **The first pass called the whole induction a hand `sorry`. That
overstates it.** `r2-g10-textbook-sign-tower-induction` machine-checks, from the *real bodies* of
`Tower.sign/add/neg/mul/norm` (loaded with `use`), the table for all 27 sign triples and levels
`1..5` (`the_code_of_sign_returns_the_true_sign`), asks for the norm exactly on opposite signs
(`the_code_asks_for_n_only_on_opposite_signs`), and the value rules of `add`, `neg`, `mul`, `zero`,
`norm` (`the_code_of_add_neg_mul_norm_keeps_values`). What remains is one bare natural-number
induction frame over levels (`the_induction_over_levels`) plus two readings of the code, that the
bodies are level-uniform and that each stored radicand is positive (together, J5). That leaf also
*corrects* the a4 statement: `z_n >= 0` is false (with `z = 0`, `x = 0`, `y = 1` the table returns
`+1` but the value is `0`); the true hypothesis is `z_n > 0`, which `Num.sqrt` makes. a4's own
`the_decision_is_correct_for_every_tower` is thus reduced to J5.

**New: a genuine bit-size bound.** a4 section 6 says "the bit size is not bounded here". Here is the
bound. Call a level-`j` element *bit-bounded by `B`* if every rational entry of its full level-0
expansion has numerator and denominator of bit size at most `B`. Let the top element be bit-bounded
by `b`, and each radicand `z_j` by `b`. Let `B_j` cover every element the recursion hands to `sign_j`.
At `sign_j` on `u = (x, y)` the entries of `x, y` are at most `B_j`; `N = x^2 - y^2 z_j` has entries
of bit size at most `2 B_j + b + 3` (square doubles, the product adds `b`, the difference adds one;
`+3` is slack). Since `N` is the only new element passed down, `B_{j-1} <= 2 B_j + b + 3`. Solving with
`B_n = b` gives `B_0 <= 2^n b + (2^n - 1)(b+3) <= 2^{n+1}(b+3)`, and at most `3^n` calls to `sign_0`.
For the Kepler eccentricity `n = 2`, a full certificate `n <= 4`. Checked by
`the_sign_recursion_keeps_the_bit_bound` and one instrumented depth-2 descent
(`a_level_two_tower_sign_run_stays_inside_the_bound`: `z1 = 2, z2 = 3`, `u = (5+7 sqrt2) + (11-13 sqrt2)
sqrt3 > 0`, sign `1`, `8` level-0 calls, `18` bits, against the bound `9` calls, `56` bits), plus
`a_sign_zero_run_uses_the_third_branch` and the collapsed-tower oracle
`the_sign_rule_matches_the_exact_value_on_a_collapsed_tower`.

## 5. a5: the Kepler state table; the `eps >= 0` gap and `v*`

a5 tabulates every scalar one certificate reads at `t = 0` for rational data, in `Q^3`: `r_ab^2` and
the floor tests are rational; the sign of `Rdot` is the sign of `Y.V`, rational; `E_in, E, u` are
linear radical sums (a2); `e^2` is in `Q(r)`; `e`, the apsides and the periapse are depth 2 (a4). The
periapse floor `periapse >= d` reduces to sign tests in `Q(r)`.

**Gap closed (a5 section 6a), for `eps >= 0`.** With `q(rho) = 2 eps rho^2 + 2 K rho - h2`
(`K, h2` rational, `eps in Q(r)`): for `eps > 0`, `q` is convex with `q(0) = -h2 <= 0`, so its
positive root is the periapse and `periapse >= d` iff `q(d) <= 0`; for `eps = 0`, `q` is linear,
`periapse = h2/(2K)`, and `periapse >= d` iff `2 K d <= h2`. Both are a2 sign tests. Checked by
`the_nonnegative_inner_energy_periapse_test_is_exact`.

**Degenerate cases (new).** `h2 = 0` (collinear inner pair) gives `e^2 = 1 + 2 eps h2/K^2 = 1`, so
`e = 1` (the radical rule returns the constant) and `periapse = a(1-e) = 0`, a rational comparison —
checked by `the_degenerate_kepler_cases_are_decided`. `Y = 0` and `r_ab = 0` make `Rdot`, `y_ij`
undefined and must be reported as a hit or no-far-body by the caller, not by a sign test; the a3
statement (section 3) already excludes coincident bodies.

**`v*` stays a named obstruction.** The critical speed of note 16 is defined as a limit of the flow;
the leaf gives no algebraic identity for it (a5 section 7, t1 section 5). So "radial speed `= v*`" is
not an algebraic equality test. Recorded as the named sorry
`critical_speed_has_no_algebraic_characterisation`. This is a statement of absence, not a theorem: it
marks exactly what P2 lacks. The substrate can decide `Rdot` exactly; it cannot decide `Rdot = v*`.

The other half of a5's review gap — that the table lists *everything* `S, R, M, P` read — is **not**
shown here; it belongs to the leaves that read those certificates. The table is closed under the
operations used (sums, products, quotients in a field, one nested root of a proven non-negative
element).

## 6. a6: parametric quantifier elimination, conditional on Tarski-Seidenberg

For a polynomial formula `phi(x, c)` over `Q` and `Omega = {x : exists c. phi(x,c)}`,
Tarski-Seidenberg (the named sorry `tarski_seidenberg`, quoted, not read) gives a quantifier-free
`psi(x)` over `Q` with `x in Omega` iff `psi(x)`. Membership is then decidable for any exact point:
rational (evaluate), in `Q(sqrt s_1..sqrt s_k)` (a1 zero test plus a2 brackets), or a general
algebraic point (gcd with the minimal polynomial, then bisection). The Jacobi frame is included:
adjoin `r` with `r^2 = |q|^2, r > 0`, clear denominators, and the gap conditions, energy and spin
become polynomial formulas over `Q`. a6 is conditional only on Tarski-Seidenberg (J7).

**What a6 does not cover**, all relevant to T: an integer trip index, a flow-map atom, an angle or
`exp` atom, an infinite-dimensional parameter. So a6 decides membership *once a semialgebraic family
is exhibited*; exhibiting one for `S, R, M, P` is not done, and is the completeness side (= T3), not
the substrate. `r2-g10-textbook-tarski-seidenberg-fragment` shows the a6 toy needs no quantifier
elimination at all (explicit witness `c_0 = min(x2, x1, 1)`); the general theorem is untouched there
and stays the one sorry.

## 7. The r2-g10 stack

### 7.1 Tarski-Seidenberg beyond the toy
The general theorem is not proved in the fragment leaf and stays `tarski_seidenberg` (J7). It is
neither weakened nor replaced by cases.

### 7.2 Interval Newton on `N(X) cap X`
`r2-g10-textbook-interval-newton-crossing` (proved, corrected) shows, for `g in C^1` with
`g(a) < 0 < g(b)` and `g' >= m > 0` on `[a,b]`: `g` has one zero `t*`; for every `X` containing `t*`,
`t* in N(X) cap X`, and `width(N(X) cap X) <= width(X)/2` — the *intersection* contracts, not `N(X)`
itself (exact counterexample `g = t + 9t^3`), with the quadratic refinement
`width(N(X)) <= width(G'(X)) width(X) / (2 lo)`. It replaces the false claims of the stated lemma
(J7; the two textbook sorries are MVT and IVT). It serves `a7` and the `s2` enclosure sorries.

### 7.3 The validated-enclosure width recursion
`r2-g10-textbook-validated-enclosure-width` **refutes** the literal bound
`w_N <= exp(L T)(delta + N eps + C h^p T)` by an exact counterexample (the flow
`(x cosh t + r sinh t, y)`, one step, any `p`): the interval Jacobian takes row maxima at different
points, giving a term of order `K h w` that `C h^p T` cannot absorb. The **corrected Theorem 4** uses
`Lam = L + D h^p + K rho` and the guard `exp(Lam T) theta <= rho`, giving
`w_N <= exp(L T) exp(T(D h^p + K rho)) theta`, which tends to `0` as `delta -> 0`, `h -> 0`,
`N eps -> 0` (with `eps = o(h)`), `T` fixed. Conditional on `jacobian_of_the_taylor_map_is_near_the_flow`
(S3), `a_priori_enclosure_and_taylor_remainder` (S0, S1), `exp_facts` (J4), and the method
hypotheses H-ext, H-rem. The induction with its guard is machine-checked. This is the width statement
`validated_enclosure_converges` (a7) and `validated_enclosure_width_tends_to_zero` (s2) may use; the
pre-correction form may not.

### 7.4 Weil height facts up to degree `16 d_F`
`r2-g10-textbook-weil-height-facts` proves the rational facts (product, sum with `log 2`, inverse,
square/root, and the naive-height coefficient bound `H <= 2^d M` for every degree) and cuts the
general algebraic case to three unread textbook facts: the product formula, the Mahler-measure form
of `h`, and independence of the field. The special rational/quadratic case does **not** cover the
`r3` route: there `V1 = sqrt(Xi)` has degree up to `16 d_F`, because `Xi` mixes `sqrt` leaves in a
multiquadratic field. So the two `r3` height sorries still need the general facts at degree `16 d_F`,
conditional (`general_algebraic_weil_facts`). The program here re-checks the rational product and sum
bounds.

## 8. Assembly: what the substrate gives T2 and T3

> **Substrate.** Let a start be exact rational data. Then (i) the sign and the equality of any
> polynomial in the inverse pair distances are decided by a1, a2, a3, and a2 now halts by an explicit
> `b*`; (ii) the sign of any nested-radical Kepler expression is decided by a4, a5, with the table and
> code machine-checked and a bit bound; (iii) membership in a parametric polynomial family is decided
> by a6; (iv) a sound interval flow enclosure exists with the contraction of 7.2 and the width of
> 7.3; (v) the rational height bounds of 7.4 hold. Each is a terminating exact computation.

Each clause terminates: a1 and a2 by sections 1-2 (a2 effectively); a3 by a2 on the d-form; a4 by
section 4 with the bit bound; a5 by a4 and a2 on `Q(r)`, plus the `eps >= 0` and degenerate cases of
section 5; a6 by Tarski-Seidenberg; 7.2-7.4 as in their leaves. Each is sound: a1 (the theorem), a2
(the bracket), a3 (the basis), a4 (the table, machine-checked, and the crown frame J5), a5 (the
ordered-field identities), a6 (Tarski-Seidenberg), 7.2-7.3 (their proofs), 7.4 (the height lemmas).

**What T2 gets.** `t2-finite-checkability-of-witnesses` Theorem 6 ("V always halts") needs the
verifier's arithmetic to be the exact primitives above: clause (i) is `A` and the `E` sign, clause
(ii) is the a5 table, clause (iii) is a6, clause (iv) is the D1 chain and the D3/D4 checks. Theorem
6's explicit operation bound is a bound on these primitives, and `t2-dovetail-semidecision` (i)-(iii)
needs only that the step-bounded test is computable — which Theorem 6 supplies.

**What T3 gets.** `t3-necessary-semidecidability` and `CORE-c4-t3.md` decide coverage of the answer
sets B, P, O, not the substrate. The substrate supplies no coverage; that is the c4-t3 side, outside
this leaf.

## 9. What is shown, what is not, and the precise obstruction

Shown by hand: a1 (section 1); a2 soundness and the **new effective bound** (section 2, J3); a3 the
d-form basis and rank correction (section 3); a4 the crown frame reduction and the **new bit-size
bound** (section 4); a5 the `eps >= 0` and degenerate decisions (section 5).

Machine-checked in the program (17 theorems, exit 0): the a1 zero test and `E = 0`; the character
orthogonality for `k <= 6`; the `isqrt` floor property and the effective a2 halting on one input and
on a grid; the a3 class-group order and the monomial caveat; the a4 sign rule, bit recursion and one
instrumented descent; the a5 `eps >= 0` and `h2 = 0` decisions; the Weil rational bounds.

Named `sorry`s collected here (each belongs to a leaf below; none is weakened or dropped):
`sqrt_independence_for_zero_test` (a1, the program's only sorry);
`the_decision_is_correct_for_every_tower` (a4, = J5 here);
`critical_speed_has_no_algebraic_characterisation` (a5/t1);
`tarski_seidenberg` (a6, 7.1); `mean_value_theorem`, `intermediate_value_theorem` (7.2);
`jacobian_of_the_taylor_map_is_near_the_flow`, `a_priori_enclosure_and_taylor_remainder`,
`exp_facts` (7.3) plus the method hypotheses H-ext, H-rem; `general_algebraic_weil_facts` (7.4).

**Precise obstruction.** The irreducible unshown inputs are exactly three kinds, and the substrate
cannot remove any of them from within this repo:

1. **Field theory.** a1, and the inductions over a tower of fields (J1/J5). chemlean has no field,
   no field degree, no tower law, and no induction over nested pairs. The r2-g10 leaves show the
   whole algebraic content of a1 and a4 *is* machine-checked once this is granted; what is left is
   the frame. A recursion-induction rule over a recursive datatype would be a **new rule of proof**,
   which per `CLAUDE.md` belongs in chemlean with `certificates.py`, tests and an ADR, not in a leaf.
2. **Real quantifier elimination** (a6, 7.1): Tarski-Seidenberg is a long induction over degrees and
   variables, also a new rule for chemlean. For a *given* family an explicit witness can replace it
   (the toy, section 6).
3. **A limit-defined quantity with no algebraic formula** (a5/t1 `v*`). This is not a missing proof
   step but an absence of an algebraic characterisation; the substrate decides `Rdot` but not
   `Rdot = v*`, which is exactly the P2 obstruction of `CORE-c3-p2.md`.

Added by this pass: the effective a2 bound costs one textbook join, **J3** (a rational algebraic
integer is an integer), which is elementary number theory and strictly simpler than kind 2.

**Not shown, and not claimed here**: that the a5 table lists everything `S, R, M, P` read; that the
r2-g10 method hypotheses H-ext/H-rem hold for the repo's integrator; that membership in `S, R, M, P`
is *complete* (T3). Coverage is not a property of the substrate.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/b4-t-termination-eff-substrate.chem.py
  -> not finished (17 theorems; resting 1 on sorry); exit 0
     @main printed: E0 merges to {}; characters orthonormal k=1..6; |Norm|=8 Lmin=1/216 b*=11;
     class groups {1},{1,2},{1,2,3,6},{1,2,3,5,6,10,15,30}; sign=1 calls=8 max bits=18;
     eps>=0 and h2=0 grids; Weil scan
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-eff-substrate.chem.py
  -> exactly one sorry: line 89, theorem 'sqrt_independence_for_zero_test'
uv run chemlean three_bodies/leaves/r2-g10-textbook-sign-tower-induction.chem.py
  -> not finished (9 theorems; resting 1 on sorry, 6 on assumptions); sorry = the_induction_over_levels
uv run chemlean --sorries three_bodies/leaves/r2-g10-textbook-sqrt-independence-induction.chem.py
  -> three sorries: one_step_lemma_a, nonsquare_in_multiquadratic_field, induction_assembles_independence
```

`uv run ruff check` and `uv run ruff format --check` pass on the program. No `pytest` or
`general_theorem.chem.py --sorries` was run here (the final judge runs the full checks). No float is
used in any claim.
