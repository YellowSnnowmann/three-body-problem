# r2: the seventh pole on U_b (G6b-apsidal), second attempt

Program: [r2-g6b-ub-seventh-pole-nonvanishing.chem.py](r2-g6b-ub-seventh-pole-nonvanishing.chem.py)
(17 theorems, 6 asserts. Two named `sorry`s. One theorem waits on one of them.)

**Status: refuted, conditionally (adversarially checked).** The refutation holds only if rule V4 (open) and joins J1 to J3 hold. If V4 fails, one more order-seven row (r=3, L=p, d=1) exists and Q7 is not shown zero. The order-ten correction is not an obstruction proof (one sorry). Q7 is the pole pair of the order-seven row of
the series. Read that way, the lemma is false. At a = 0 the order-seven row is
**empty**, so Q7(+i) = Q7(-i) = 0 at every point, on U_b or off it. The
exceptional set is all of U_b. The quantitative version is false too
(section 3). This rests on joins J1 to J3 below and on the open rule V4.

Section 4 gives a corrected statement. It skips order seven and uses the
order-ten single tide (L = p+4). Its pole pair Q10± is an explicit polynomial,
nonzero on U_b, and it has an explicit bound
`max(|P+|,|P-|,|Q10+|,|Q10-|) >= min(mu^2/2, 3 mu^3/2)` (proved in chemlean).
Whether that pole really is an obstruction on U_b is reduced to one named gap.

## Joins made by reading (no program checks them)

* **J1.** I take the budget and rules V1 to V4 from leaf `r2-g6b-order-seven-row`
  (read in full, with its program). V4 is that leaf's open gap G3. Here it is
  the sorry `outer_bracket_rule_v4`.
* **J2.** Note 129 sec 3 (read): the mean quadrupole, the f B brackets and the
  primitives keep the ideal I of functions that vanish at zero inner
  eccentricity. A row whose initial component is in I gives zero at a = 0.
  I quote this. I did not re-derive it.
* **J3 (new, by hand).** This is rule V5 in section 1. It uses
  P_l = ±P_(p-1-l) mod p for (p-1)/2 < l < p. Note 129 sec 3 quotes this from
  note 127. I did not read 127. The program checks the congruence for
  p <= 23 only. That is evidence and not a proof.
* **J4.** The chart of note 187 (read in full): Y(u) = (1-u^2)N + 2uP,
  R = 1+u^2, Y3 = n(1-u^2)+2lu, and weights A = (N1-iN2)/2, C = (N1+iN2)/2.
  The weights come from h77 join 3. Nobody has checked their phase
  convention.
* **J5.** The order-ten row has the shape (4) of note 129 with P_2 replaced by
  P_4 (section 4). This is my reading of 129 sec 4 and 5. Nobody has computed
  it in the series.

Sources: notes 129 (read in full), 187 (read in full), leaves h77 and
r2-g6b-order-seven-row (read in full), and the earlier text of this leaf.
Notes 74, 127 and 130 are quoted only, through 129 and 187. Nothing rests on
them except J3, which the program checks for small p. Two standard facts are
proved by hand below, so nothing rests on an outside source: the Lucas
congruence for Legendre polynomials and the addition theorem for means over
a circle. No float run.

## 1. The order-seven row is empty at a = 0

The order-seven leaf finds two rows at Delta = 7, a = 0:

    R7a: r = 1, L = p+1, b = 1, k = 1;      R7b: r = 2, L = p, b = 1, k = 1.

Each has one mean quadrupole (b = 1). By J2 that row is zero at a = 0 as soon
as its initial component at frequency σp lies in I. That leaf used the ideal
rule only for L < p (its V1). It applies to both rows here.

**R7a (exact, any p).** Take zero eccentricity, any inner plane and any
semimajor axis. The inner position is q = a cos λ + b sin λ, and λ is the mean
longitude. A tide of multipole L is a sum of terms (Y·q)^(L-2m) |q|^(2m) times
powers of R. Each (Y·q)^(L-2m) has only frequencies of the parity of L. For
L = p+1 that parity is even, so the odd frequency p is absent. The σp
component is therefore zero on the whole set {e = 0}, so it lies in I. By J2
it gives zero.

**R7b (mod p).** There are two tides with l1 + l2 = p, each at least 2. So one
of them, say l1, satisfies (p-1)/2 < l1 < p. By J3, P_l1 = ±P_(p-1-l1) mod p,
which drops its angular degree to p-1-l1. The total angular degree in q is
then at most p-1-l1+l2 <= p-2 < p. On a circle of any plane, a form of degree
below p has no frequency p. So mod p the σp component vanishes on {e = 0}.
Write it as f = (f - f|_(e=0)) + p h. The first part is in I and gives zero
by J2. The second part has an extra factor p ("loss"), and it does not survive
the factor p^j (J0 + b = j < j + loss). The drop argument does **not** cover two tides with L = p+2: the pair (p, 2) has no
multipole in the drop range, and P_p P_2 = X^p P_2 mod p keeps degree p+2. So V5b is
restricted to L-p in {0, 1} (the case 1 is dead by parity anyway). The order-seven
conclusion does not use L = p+2.

Rule V5 removes rows with a = 0 and odd L-p, and rows with a = 0, r = 2,
L-p = 0 and no loss. It removes nothing at orders five and six (asserted), so
the tables of note 129 are unchanged. At order seven it removes R7a and R7b
(`r7a_dies_by_parity_and_r7b_by_the_drop`), and **nothing is left**
(`order_seven_row_is_empty_at_a_zero`, which waits on V4). The only row with
a > 0 at Delta = 7 and Taylor cost 5 is row two of 129 sec 7 (scalar E/G_σ).
G_σ has no zero at u = ±i (187 sec 2), so that row has no pole there.

**Consequence.** Q7(+i) = Q7(-i) = 0 identically. The guess in the first
attempt, Q7+ = ±Q7- "by evenness", is moot. It was also unfounded: on U_b,
G_σ(-T) is not G_(-σ)(T), because P1 = -nl/N1 is not zero.

**The t-reading.** One can instead read Q7 as the next power of the arc
parameter. The order-seven leaf (sec 2.3) gives Q7± = 4D(dE ± dO). On an arc
that stays inside U_b we have E = O = 0 identically, so this Q7 vanishes too.
Either way, order seven gives no contradiction on exact U_b.

## 2. Why the method needs a fixed scalar

Note 129 sec 5 and 187 sec 4 get their contradiction from one thing: a scalar
that reduces mod p to a **fixed nonzero number** (D = 3c αγ(α²-γ²)/4). It
multiplies a function whose top pole nothing with an unknown scalar can
reach. If a row carries only unknown, p-dependent scalars, its equations hold
with those scalars zero, and the row gives no contradiction. So the question
"is Q7 nonzero" has two parts: a fixed scalar, and a pole that cannot be
cancelled. The order-six row has the fixed scalar D, but on U_b its function
collapses to N1 n²/R³ (order-seven leaf, 2.2), which lies in the span. Order
seven has no row at all.

## 3. The quantitative version, as asked, is false

Q7 ≡ 0, so the claim reduces to max(|P+|,|P-|) >= mu' on {|nl| >= mu}. That
fails whenever U_b meets the set. For example, take n = l = 3/5,
N = (4/5, 0, 3/5) and P = (-9/20, P2, 3/5) with P2² = 175/400. Then N and P are
orthonormal, |nl| = 9/25, and P+ = P- = 0. This is checked exactly in
`a_point_of_u_b_with_nl_equal_nine_over_twenty_five`. So no mu' > 0 exists
for mu <= 9/25. U_b meets {|nl| >= mu} exactly when mu <= 1/2, since on U_b
|nl| = n² <= 1/2.

## 4. Corrected statement: the order-ten single tide

**Rows past order seven.** The program prints how many rows survive V1 to V5
at a = 0: 5 at Delta = 8, 10 at Delta = 9, 11 at Delta = 10. Rows with
r = 1, L = p and loss = 1 carry M_p/p. Note 129 sec 5 shows M_p/p ≡ 0 from
order N-1, so those rows drop out. What is left:

* Delta = 8: r = 4, L = p (unknown scalar, radial shape R^-4), and the row
  r = 2, L = p+2, b = 0 (tides (p, 2); unknown scalar; not removed, see sec 1).
* Delta = 9: the order-six tide (r = 1, L = p+2) with one mean-quadrupole
  bracket (b = 1, k = 0 or 1), with fixed scalars D and M_2. There are also
  rows with unknown scalars (r = 3) and the order-six tide with one extra
  f B bracket (x = 1). **I did not compute the b = 1 rows.** They could give
  an obstruction themselves (at order nine), or they could cancel.
* Delta = 10: the single tide r = 1, L = p+4, b = 0, k = 0, with a fixed
  scalar. There are also b = 1, d = 1 rows from the same order-six tide, and
  rows with unknown scalars (r = 3, r = 5).

**The order-ten single tide (proved, given J5).** Three facts.

* **Lucas.** P_(p+m)(X) ≡ X^p P_m(X) mod p for 0 <= m < p. Proof: the
  generating function is (1-2Xt+t²)^(-1/2) = (1-2Xt+t²)^((p-1)/2) ·
  (1-2Xt+t²)^(-p/2). The second factor is ≡ (1-2X^p t^p + t^(2p))^(-1/2)
  = Σ P_k(X^p) t^(pk). The first is a polynomial of degree p-1, and its
  coefficients agree with P_0..P_(p-1) mod p (compare both sides below
  degree p). Take the coefficient of t^(p+m). The program checks this for
  p <= 23. The case m = 2 is the one note 129 uses.
* **The mass moment.** M_(p+4) = α(-γ)^(p+4) + γα^(p+4) ≡ αγ(α²-γ²)(α²+γ²)
  by Fermat. It is nonzero when α ≠ γ (`mass_moment_reductions_are_fixed`).
  So the scalar is fixed, like D.
* **The mean.** Frobenius gives X^p ≡ Σ_σ (G_σ/R)^p e^(σipλ). So the σp
  component is (G_σ/R)^p times the mean of P_4 over the inner circle. By the
  addition theorem, that mean is P_4(0) P_4(Y3/R) = (9 - 90 Y3²/R² +
  105 Y3⁴/R⁴)/64. Proof: the means of (Y·q)² and (Y·q)⁴ are |Y_perp|²/2 and
  3|Y_perp|⁴/8, with |Y_perp|² = R² - Y3². The identity is
  `mean_of_p4_over_the_circle`. Taking the radial powers as in (4), the row
  function is

      F10 = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9).

**Its pole pair.** At u = ±i we have R = 0 and Y3(±i) = 2(n ± il). With
w = n + il, the coefficients of R^-9 in A F10(u) + C F10(-u) are 105/4 times

    Q10+ = A w^4 + C w̄^4 = N1 Re w^4 + N2 Im w^4,
    Q10- = A w̄^4 + C w^4 = N1 Re w^4 - N2 Im w^4,

with Re w^4 = x² - y², Im w^4 = 2xy, x = n²-l², y = 2nl. This is checked in
`top_pole_pair_real_form`, which treats complex numbers as real pairs. Compare
P± = N1 x ± N2 y.

**On U_b**, Q10+ = Q10- = -4 n⁴ N1. This is nonzero, since n² >= mu and
N1² = 1-n² >= n² > 0 on U_b (`order_ten_pole_pair_on_u_b`). Better, the whole
function on U_b is a polynomial in 1/R:

    (N1/64) [ (9 - 90 n^2 + 105 n^4) R^-5 + 1680 n^4 (R-1)(R-2)^2 R^-9 ].

Its R^-9 coefficient is -6720 N1 n⁴/64 = -105 N1 n⁴, a pole of order nine at
both u = ±i (`order_ten_function_on_u_b_is_a_ninth_pole`). So on U_b, unlike
order six, it is not a multiple of R^-3.

**Exceptional set of Q10.** Q10+ = Q10- = 0 exactly when N1 Re w⁴ = 0 and
N2 Im w⁴ = 0. That set is {N1 = 0, 8θ ≡ 0 mod 2π} ∪ {N2 = 0, 8θ ≡ π mod 2π},
with tan θ = l/n. On U_b, θ ≡ π/4 mod π/2, so 8θ ≡ 0 and N2 = 0. U_b is
disjoint from both pieces.

**Quantitative lemma (proved; chemlean for each step, the joins between steps
by hand).** On {N1²+N2² = 1-n², |nl| >= mu, N and P orthonormal},

    max(|P+|, |P-|, |Q10+|, |Q10-|) >= mu' := min(mu^2/2, 3 mu^3/2).

Proof. First, n² + l² <= 1 and n²l² >= mu² give n² <= 1 - mu²
(`n_squared_is_at_most_one_minus_mu_squared`), so N1² + N2² >= mu². Next,
max(|a+b|,|a-b|) = |a| + |b| (`max_of_the_two_signs` gives the square form).
So max|P±| = |xN1| + |yN2| and max|Q10±| = |(x²-y²)N1| + |2xyN2|. Suppose
max|P±| < mu²/2. Since y² >= 4mu², we get N2² < mu²/16 (`step_one_n2_is_small`).
Then N1² > 15mu²/16, and x² < mu² (`step_two_x_is_small`). Then
y² - x² > 3mu², so ((y²-x²)N1)² >= 9mu⁶/4
(`step_three_order_ten_pole_is_large`, with N1² >= mu²/4). Hence
max|Q10±| >= 3mu³/2. QED. The constant is explicit and depends only on mu.

**Corrected lemma.** Replace Q7 by Q10±, the R^-9 pole pair at u = ±i of the
order N+4 single-tide row. Then (a) Q10± ≠ (0,0) on U_b, and (b) the bound
above holds. Both are proved given J4 and J5. What is **not** shown is that
this pole is an obstruction. That needs the sorry
`order_ten_row_is_not_cancelled_on_u_b`:

1. Compute the fixed b = 1 rows at Delta = 9 and 10 (the order-six tide with
   one mean-quadrupole bracket). Either they give a contradiction themselves,
   or their pole order at u = ±i is at most 8 on U_b. Their shape involves the
   time integral Φ of the order-seven leaf (3.1), which may carry arctan
   (log) terms.
2. Every row with an unknown scalar at Delta <= 10 has pole order at most 8
   at u = ±i. By weight counting (G_σ^p R^(-2p) times a form of degree
   L-p over R^(2(L-p)+r)), rows with b = x = d = 0 reach pole order
   2(L-p)+r: that is 4 (r=4), 7 (r=3, L=p+2) and 5 (r=5). Each B0 adds 2, so
   the rows with x or d need checking.
3. The arc variations of lower rows add no pole of order 9 (gap G2 of the
   order-seven leaf).
4. J5 itself.

If item 1 gives a fixed row at Delta = 9 with an uncancelled pole, U_b closes
at order nine, and the same compactness argument gives a bound there.

## 5. What is shown, what is not

Shown in the program: the enumeration with V5 (order seven empty, given V4);
the Legendre congruences for p <= 23 (evidence); the reductions of the mass
moments; the U_b witness against the quantitative claim; the real form of
Q10±; the order-ten function on U_b and its R^-9 coefficient; Q10± = -4n⁴N1 on
U_b; the five inequality steps of the explicit bound.

By hand: the parity argument for R7a; the drop argument for R7b in every
plane; the Lucas congruence and the addition theorem in general; joining the
inequality steps.

Not shown: V4 (`outer_bracket_rule_v4`, inherited from the order-seven leaf
as G3), and the claim that the order-ten pole cannot be cancelled
(`order_ten_row_is_not_cancelled_on_u_b`). `uv run chemlean --sorries` on the
program lists exactly these two. `order_seven_row_is_empty_at_a_zero` waits
on the first. I ran chemlean and `--sorries` on this file only. I did not run
the test suite, ruff, or `--sorries` on `general_theorem.chem.py`. No other
file was edited.
