# r2-g5-multipole-parity-table

Status: **proved**, for the statement as corrected in section 1. The proof for all n is by
hand (section 3). The program checks every claim for n = 2..10 and does the counting.
Two steps are named `sorry` in the program, and both are listed below as hand joins.
This closes the **multipole part** of the h24 `sorry` (join 2 of
[h24](h24-slow-row-correction-terms.md)). It does not close the rest of that join
(items (a) to (d) of h24 section 4).

Program: [r2-g5-multipole-parity-table.chem.py](r2-g5-multipole-parity-table.chem.py).
`uv run chemlean` on it passes, and `--sorries` lists two items, H1 and H2 below.

## Sources, and joins made by reading

- [h24](h24-slow-row-correction-terms.md), sections 2 and 4. **Read.** The geometry, the
  means for n = 2, 3, 4, and the case-by-case argument up to n = 6.
- [Note 183](../notes/183-b-polar-torque.md), section 4. **Read.** The p^4 terms.
- Legendre polynomials and Bonnet's recurrence
  `(n+1) P_{n+1} = (2n+1) t P_n - n P_{n-1}`, with P_0 = 1, P_1 = t. Textbook (Jackson
  ch. 3). **Quoted from memory, not read this session.** It is the definition used here.
  The program checks the recurrence output for n = 2, 3 against the explicit forms.
- The Kepler orbit with eccentric anomaly E, `q = (cos E - e) bhat + sqrt(1-e^2) sin E fhat`,
  and the mean-anomaly weight `dM = (1 - e cos E) dE`. Textbook. **Quoted.** The program
  does not use it beyond the same formulas of h24.
- Analytic functions: the homogeneous parts of a Taylor series, and uniqueness of a power
  series in one variable. Standard. **Quoted.** Nothing else outside is used.

Joins that no program checks:

1. **H1. All n.** The program checks n = 2..10 by exact arithmetic. For every n the proof
   is the hand proof of section 3. Nothing numeric rests on it.
2. **H2. The tail.** Terms n >= 7 are shown below to be at most p^10 relative to the
   leading scale (a crude bound, shown). Their derivative in the angle theta, which the torque
   needs, is by Cauchy's estimate in N and is **not written out**. The table itself (section 4)
   is about the terms of the potential, and does not use H2.
3. **Hypothesis for sizes.** The sizes of section 4 assume `|b| <= K p^2` and
   `1/R <= K p^2` for a constant K. This is the setting of the task and of note 183. It is not
   proved here.
4. **Torque rule and W-weights.** To go from a term of the potential to a term of the torque
   one differentiates in theta and multiplies by `W^(n-1)`. That keeps the order, because
   W = 1 + X x + Y1 y has bounded coefficients. This is h24 join 1. Not redone.

## 1. The statement, and what changes

Setting (h24 section 2, c = 0): inner Kepler orbit with a = 1, eccentricity vector
`b = e bhat`, 0 <= e < 1. Unit outer direction N. Mass factors `c_n`. Define

    U_n(b; N) = (1/2pi) Int_0^{2pi} (1 - e cos E) r^n P_n(qhat . N) dE,   r = |q| = 1 - e cos E.

The claim (i), (ii), (iii) is **true, with three precisions**.

- **P1. Polynomial in b, with coefficients that depend on N.** U_n is a polynomial in the
  two components of b, of degree at most n. Its coefficients depend on N, through the
  projection N_par of N on the orbit plane. At e = 0 the value is not constant in b.
  The circle term is `U_2(0; N) = (3/4) S - 1/2`, S = |N_par|^2.
  "Polynomial in b" does **not** follow from `r^n P_n` being a polynomial in q. The vector
  q is not polynomial in b: it carries `sqrt(1 - e^2)` and depends on the phase of the
  orbit. The proof in section 3 needs the analytic form of q in b. This is the one real step.
- **P2. The size of a term is relative to the scale `c_2 / R^3`.** The term (2,0) is
  `(3S/4 - 1/2)`, which is zero at S = 2/3. So "relative to the leading circle term" means
  relative to the scale `c_2/R^3` in which `|U_2(0; N)| <= 1`, and not pointwise relative
  to U_2(0; N) itself.
- **P3. The orders are multiples of 4.** Not only p^5 and p^6 are empty. The orders of all
  terms are `2(n+j-2)`, and n + j is even, so every order is 0, 4, 8, 12, ... in p. The orders
  p^1, p^2, p^3, p^5, p^6, p^7, p^9, ... are all empty. Also the h24 remark "n >= 5 costs at
  least p^6" is true but not sharp: the first term with n = 5 is (5,1), at p^8, and (5,0)
  is zero.

## 2. The solid harmonic (statement (i), first half)

**Lemma A.** For every n, `r^n P_n(q.N/r)` equals `G_n(T, r^2)`, a polynomial in T = q.N and
r^2 = q.q, of the form `sum_k a_k T^(n-2k) r^(2k)`.

Proof. By Bonnet's recurrence, P_n has degree n and only powers of the parity of n:
induction, since `t P_n` and `P_{n-1}` both have the parity of n+1 and degree n+1, n-1.
Write `P_n(t) = sum_k a_k t^(n-2k)`. Then `r^n P_n(T/r) = sum_k a_k T^(n-2k) r^(2k)`, and
r^2 = q.q is a polynomial in the components of q. The recurrence for the solid forms is

    (n+1) G_{n+1} = (2n+1) T G_n - n r^2 G_{n-1}.

The program uses this recurrence (not the explicit formula) to build G_n for n <= 10, and
checks G_2, G_3 against the explicit forms of h24. QED.

Consequence: `G_n(-q) = (-1)^n G_n(q)`, since T changes sign and r^2 does not.

## 3. The parity theorem (statements (i), (ii), and the degree)

Notation. `bhat` is a unit vector in the orbit plane, `fhat = J bhat`, J the quarter turn.
`rho(F) = (cos F, sin F)` is a point on the unit circle of the plane, and the plane is given
a fixed basis. The angle F is the eccentric longitude: `rho = cos E bhat + sin E fhat`,
that is `F = E + phi` with phi the angle of bhat. Then `e cos E = b . rho` and `dE = dF`.

**Step 1. q in terms of rho and b.** From the Kepler formula,

    q = (cos E - e) bhat + w sin E fhat,   w = sqrt(1 - e^2)
      = rho - b - (1 - w)(rho . fhat) fhat.

Use `1 - w = e^2 / (1 + w)` and `e fhat = J b`:

    q(F; b) = rho - b - (rho . J b) J b / (1 + w),     w = sqrt(1 - |b|^2).      (3.1)

Here `w` depends only on |b|^2, and `w > 0`. So `q(F; b)` is **real-analytic in b on the
open unit disk, uniformly in F**, and (3.1) has no bhat on its own, so it is also defined and
analytic at b = 0. The weight is `1 - b . rho`. Hence

    U_n(b; N) = (1/2pi) Int_0^{2pi} (1 - b . rho(F)) G_n(q(F; b), N) dF,           (3.2)

with G_n a polynomial in q (Lemma A). The integrand is analytic in b, jointly continuous
with all b-derivatives in F on the compact circle. So **U_n is real-analytic in b on |b| < 1.**

**Step 2. The homogeneous parts are polynomials.** Write U_n(b) on the ray `b = e bhat`,
for fixed bhat, as a power series in e. Its coefficient of e^j is the value at bhat of the
degree-j homogeneous part P_j of the Taylor series of U_n at b = 0. The coefficient is a
homogeneous polynomial of degree j in the components of b. So `e^j T_j(bhat) = P_j(b)`,
a polynomial in b, for every j.

**Step 3. The degree in e is at most n + 1.** On the ray, with c = cos E and
`X = w sin E (N . fhat)`:

    G_n = sum_k a_k T^(n-2k) r^(2k),   T = (c - e) A + X,   A = N.bhat.

Expand `T^m`. Odd powers of X contain an odd power of sin E, and they integrate to zero
against the weight, which is even under E -> -E. Even powers `X^(2l)` carry
`(1 - e^2)^l`, degree 2l in e, and are accompanied by `T^(m-2l)` terms of degree at most
`m - 2l`. So `T^m` has e-degree at most m after averaging, `r^(2k)` has degree 2k, and the
weight has degree 1: the total is at most `(n - 2k) + 2k + 1 = n + 1`. So `P_j = 0` for
`j > n + 1`.

**Step 4. Parity (statement (ii)).** From (3.1), replacing b by -b and F by F + pi,

    q(F; -b) = rho(F) + b - (rho(F) . J b) J b / (1 + w) = - q(F + pi; b),

since `rho(F + pi) = -rho(F)` and J b enters twice. The weight satisfies
`1 + b . rho(F) = 1 - b . rho(F + pi)`. In (3.2) put F' = F + pi (the integral is over a
full period):

    U_n(-b; N) = (1/2pi) Int (1 - b . rho(F')) G_n(-q(F'; b), N) dF' = (-1)^n U_n(b; N).

(This is the step "E -> E + pi, e -> -e" of the statement, written without a choice of bhat.)
Now U_n(-b) = sum_j (-1)^j P_j(b), so `P_j = 0` unless `j = n mod 2`. With step 3 this
removes `j = n + 1` and gives `j <= n`. QED for the polynomial, degree and parity claims:

> **Theorem.** For every n >= 2, `U_n(b; N) = sum_{j <= n, j = n mod 2} P_{n,j}(b; N)`, with
> `P_{n,j}` a homogeneous polynomial of degree j in b whose coefficients are polynomials in N.

**Corollary 1 (odd n).** At b = 0 parity gives `U_n(0; N) = -U_n(0; N) = 0` for odd n. That
is `P_n(0) = 0` for n odd (the circle limit of the h24 remark). So `(n odd, j = 0)` is absent,
and for odd n the lowest term is `j = 1`.

**Corollary 2 (the bound by the polynomial form).** On the ray, `A = N.bhat` and `S = |N_par|^2`
are the only N-data, and each monomial of U_n is `e^j A^i S^k`. The theorem says
`e^j A^i` has `j >= i` and `j = i mod 2` (since `e^j A^i = e^(j-i) (b.N)^i` and the left
side is a polynomial in b). The program checks that for n = 2..10, and that the **only**
degrees present are j = n mod 2 up to n, and that for n <= 8 **every** such degree is present
(so the table below has no empty allowed entry for n <= 8).

What the program does, in order (exact rational arithmetic with `Fraction`; an earlier draft used Python floats in the recurrence and the cos moments, which was replaced after review):

1. Builds `G_n` by the recurrence and reduces it: odd X dropped, `X^2 = (1-e^2)(1-c^2)(S-A^2)`,
   mean of `c^(2a)` equal to `(2a-1)!!/(2a)!!`, weight r.
2. Checks the degrees j in U_n are exactly `{j <= n, j = n mod 2}`, for n = 2..8 (and a subset
   of it, with top degree n, for n = 9, 10).
3. Checks `j >= i` and `j = i mod 2` for every monomial, n = 2..10.
4. Checks that `0` is among the degrees for even n and not for odd n.

## 4. The table of orders (statement (iii))

**Sizes.** The n-th term of the potential of the outer body, averaged over the inner orbit,
is `c_n U_n(b; N) / R^(n+1)`. Its piece of degree j in b is `c_n P_{n,j}(b; N) / R^(n+1)`.
The coefficients of `P_{n,j}` are fixed numbers in N (bounded, since |N| = 1), and `|c_n| <= nu`
(`alpha, beta` in [0,1]). With the hypothesis `|b| <= K p^2`, `1/R <= K p^2`, the term
`(n, j)` is of size

    c_n P_{n,j} / R^(n+1)  =  O( p^(2j) p^(2(n-2)) ) times the scale c_2 / R^3,

that is, of **relative order p^(2(n-2) + 2j)** on the scale `c_2 / R^3` (see P2).

**Counting.** The allowed pairs are `n >= 2`, `0 <= j <= n`, `j = n mod 2`. Then n + j is
even, and the order exponent is `2(n + j - 2)`, a multiple of 4. Write n + j = 2m + 2:

| order | m | pairs (n, j) |
| --- | --- | --- |
| p^0 | 0 | (2,0) |
| p^4 | 1 | (2,2), (3,1), (4,0) |
| p^8 | 2 | (3,3), (4,2), (5,1), (6,0) |
| p^12 | 3 | (4,4), (5,3), (6,2), (7,1), (8,0) |

The pair (2,4) is **not allowed** by `j <= n`: U_2 is exact in e^2, as h24 saw. The pair
`(odd n, 0)` is not allowed by parity. So:

- The terms of relative order at most p^4 are (2,0), (2,2), (3,1), (4,0). **Nothing else.**
- **There is no term of relative order p^1, p^2, p^3, p^5, p^6 or p^7.** The multipole sector
  goes from p^4 to p^8, and the p^8 terms are (3,3), (4,2), (5,1), (6,0).
- Of the odd n, (3,1) is the only term at p^4: for odd n one needs n + j = 4 with j odd,
  j <= n, n >= 2, so (3,1) alone ((1,3) has n = 1, which is not in the series about the
  pair centre; (5,-1) has j < 0).
- A term (n, j) with n >= 7 has `n + j >= 8`, so order at least p^12 (the program checks this
  for n up to 59).

The program checks the counting (theorems on the allowed set, n up to 60) and the small
table `_terms_at(0), _terms_at(1), _terms_at(2)`.

## 5. The tail n >= 7 (needed for a rigorous "nothing between p^4 and p^8")

The exact finite sum of the terms n <= 6 is covered by the table. For n >= 7 use a crude bound
that needs no table: `|q| = r <= 1 + e`, `|P_n| <= 1`, so `|U_n| <= (1+e)^(n+1)`. Then

    |sum_{n>=7} c_n U_n / R^(n+1)|  <=  nu (1+e)^8 R^-8 / (1 - (1+e)/R),

and with `|b| <= K p^2`, `1/R <= K p^2` and p small enough that `(1+e)/R <= 1/2`, this is at
most `2 nu (1+K p^2)^8 R^-8`. Divide by the scale `c_2/R^3 = nu R^-3` (R is only bounded
below, so the scale may be far smaller than p^6; divide directly, do not use p^6): the
ratio is at most `2 (1+K p^2)^8 R^-5 <= 2 (1+K p^2)^8 K^5 p^10`, so the tail is `O(p^10)`. So **the tail has relative order at least p^10, which is
below the p^8 terms and nothing in orders p^5 to p^7 comes from it.** (The sharper statement,
at least p^12, follows termwise from section 4 but needs a bound summable over n; not
done.) The same bound holds for the derivative in the angle of N by Cauchy estimates on the
polynomial `G_n` in N, **not written out**: this is H2.

## 6. The four closed forms (reproduce h24)

With `beta = b . N` and `b2 = |b|^2`, and S = |N_par|^2 (so S = y^2 in h24, where
N = x k + y g and the orbit plane is (m, g) with k the plane normal, b along g):

    (2,0)  (3/4) S - 1/2
    (2,2)  (15/4) beta^2 - (3/4)(S + 1) b2
    (3,1)  beta (15/4 - 75 S/16)
    (4,0)  3/8 - 15 S/8 + 105 S^2/64

The sum of the first two is `3y^2/4 - 1/2 + e^2 (3 y^2 - 3/4)` in the geometry of h24 with
`beta^2 = e^2 y^2`, `b2 = e^2`, S = y^2. That is the h24 mean exactly. The (3,1) term is
`(15/4) e y - (75/16) e y^3`, and the (4,0) term is `3/8 - 15 y^2/8 + 105 y^4/64`. These are
the three h24 means (the program checks all five equalities in the program theorem
`the_four_terms_agree_with_the_kepler_means_of_h24`, and the closed forms in terms of S,
`beta`, `b2` in three further theorems). The normalisation by 3/4 and the factors
`c_n / c_2` that give Phi_2, Phi_3, Phi_4 are as in h24 section 2 and are already checked
there. They are not redone.

As a check of the general form: `(1 - b2)/2 delta + (5/2) b b` is the second moment of q
(`<q q>`), polynomial in b as the theorem says, and the (2,2) form follows from it:
`U_2 = (3/2) N.<qq>.N - (1/2) <r^2>` with `<r^2> = 1 + (3/2) b2`.

## 7. What this closes, and what it does not

Closed: **no other multipole term enters the averaged potential at relative order p^4**,
and the multipole sector has nothing between p^4 and p^8. This replaces the case-by-case
argument of h24 section 4 up to n = 6 and removes its remark that n >= 5 might cost p^6.

Not closed (still the `sorry` of h24, items):

- (a) the difference `a = I^2 = 1 + O(p^2)` of the semi-major axis, which multiplies the
  potential by a factor `1 + O(p^2)`. A factor `1 + O(p^2)` on a p^4 term gives a p^6 term.
  Whether a p^6 **torque** term arises this way is the same question for the frame,
  and this note does not say. The potential's multipole sector has no p^6 term, but the
  relation of the potential to the torque carries `Q`-powers of the form `1 + O(p^2)`, and
  the cancellation of those against the circle mean of (2,0) is not in this note.
- (b) the canonical change of H21, (c) the frame terms, (d) the finite-circuit averages.

So the h24 `sorry` is **reduced**: its multipole part is proved here. The rest is unchanged.

## 8. If a reader wants to check the key step by hand

For n = 2, `q = rho - b - (rho.Jb) Jb/(1+w)`. Take b = (e, 0), so Jb = (0, e), and then
`q = (cos F - e, sin F - sin F e^2/(1+w)) = (cos F - e, w sin F)` since `1 - e^2/(1+w) = w`.
That is the Kepler form with E = F. So (3.1) is right at the ray of bhat = (1,0), and by
the rotation covariance of (3.1) at every bhat.
