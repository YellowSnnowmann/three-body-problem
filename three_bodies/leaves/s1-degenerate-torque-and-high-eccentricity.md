# Leaf s1-degenerate-torque-and-high-eccentricity: the grazing band and its next order

Serves node S1 of `LEAF_B.md`, kind new-math.

**Status: reduced, and the statement as given is ill-posed.** It asks for a next-order
quantity that decides the sign for "every exact rational launch outside a recognisable
set". That cannot be true as a theorem about any fixed expansion (part 2). The octupole is
not "next order beyond the band": it sits inside the band (part 3). The corrected
statement is a precise smaller one (part 5). Nothing here is proved for the flow. The
program checks exact scalar facts and lists three named sorries.

## 0. Joins by reading, and sources

Sources:

- `notes/87-b-grazing.md`: **read in full** (sections 1 to 10). I use only: the quartic `B`
  and the verdict (2), the estimates `|1/R - P| <= 216/S^2`, `|N - N0 - w D| <= 1000/S`,
  the error `|J - B| <= 10^6 S^(-5/2)` (4), and the exact arithmetic of section 6. I did
  not redo any of its proofs.
- `leaves/m1o-equal-mass-octupole-vanishing.md`: **read, sections 0 to 8.** I use the offset
  weights `kappa_l = beta^(l-1) - (-alpha)^(l-1)` (re-derived below as a parity check), and
  its finding that at equal masses the next tide term is the hexadecapole.
- `leaves/s1-compact-launch-set-interval-validation.md`: **read in full.** It sends the
  band to node M as a margin requirement. This leaf agrees and says why it cannot do more.
- `notes/103-b-pericentre-clearance.md`: **not read** (the task text says header read; I did
  not open it). `notes/89`, `notes/105`, `notes/183`, `notes/184`: **not read.** The polar
  case belongs to subtree H and I do not work on it. Nothing rests on these.
- No outside paper is used. Murray and Dermott, Bernstein and the Legendre series appear
  only through the m1o leaf, where they are marked recalled, not read.

Hand joins (no program checks them):

- **J1** The tide on the relative vector comes from the outer field at the two offsets
  from the inner centre of mass, so the multipole weights are `kappa_l` above. Taken from
  the m1o leaf.
- **J2** The octupole torque is a relative factor `lambda r / R` times the quadrupole
  one, where `lambda = (m1 - m2)/(m1 + m2)` (m1o: `kappa_3 = -lambda`). So against
  `dt/R^3` it integrates against `dt/R^4`.
- **J3** `dt/R^k = dw / (R^(k-2) Lambda)` with `Lambda = 1 + O(1/S)` (note 87, section 2
  and 4). To leading order `1/R = P(w)`.
- **J4** The exact flow is continuous in the launch data, and `min_t J` over a fixed
  excursion window is continuous in `d`. Used in part 2. Not proved here.

Program: `s1-degenerate-torque-and-high-eccentricity.totum.py`. `uv run totum` says: not
finished, 8 theorems, 3 resting on sorry. `--sorries` lists three, named in part 6. No float
run was made. 2026-12-17, totum 0.6.0: `not finished (9 theorems; resting 3 on sorry, 2 on
assumptions)`, about 3 s; still three named sorries, the first narrowed (part 6).

## 1. The statement, taken apart

The statement has four parts and one quantifier.

1. A band `|J0| <= C S^(-5/2)` where the leading estimate is silent.
2. Equal inner masses, where the octupole vanishes.
3. Polar or circular geometry, where the quadrupole averaged torque vanishes.
4. A claim: "the sign of `min_t J` is determined by an explicit next-order quantity,
   with a uniformly bounded remainder, so the verdict is available for every exact
   rational launch outside a set that the verifier can recognise, and `J = 0` is decided
   exactly".

The quantifier in 4 is empty: a verifier can call any set it likes "recognised". The
content must be that the recognised set is small and described. Parts 2 and 3 below show
that such a set exists at each order, and that it cannot be made empty. Part 4 shows the
real obstruction to "decided exactly".

## 2. A finite order never closes the band

Let `B_k` be any expansion of `J` in powers of `S^(-1/2)` through order `k`, with a
remainder `C_k S^(-(k+1)/2)`, uniform on the admitted set. The honest test is the same
as note 87's (2): it decides when `|min B_k| > C_k S^(-(k+1)/2)`.

**Claim (regress).** For every `k` the undecided set is not empty. In fact it
contains launches of every admitted type, in any open neighbourhood.

Argument (hand, J4). Fix all data except the floor `d`. Then `J0 = |s0|^2 - kappa d (2 - d/a)`
has `dJ0/dd = -2 kappa (1 - d/a) < 0` for `d < a` (the program checks the derivative
identity at sample data). The integral part of `B_k` does not depend on `d`. So
`d -> min B_k` is continuous and strictly decreasing in `d` (the minimum of a polynomial
in `w` plus a strictly decreasing term). Hence it crosses `0` at one `d`, and all `d`
near it are undecided at order `k`. The same data, with `d` rational, give exact rational
launches. QED, modulo J4 and the continuity of the min.

**A missing step, found 2026-12-17.** "Hence it crosses `0`" needs more than continuity and a
strict fall: `min B_k = J0 + c_k` has to change sign on the admitted range of `d`. The program
now shows, for all data, that `J0` falls strictly on `[0, a]` from `J0(0) = |s0|^2 > 0` through
`J0(p) = 0` to `J0(a) = -kappa a e0^2` (`J0_falls_strictly_as_the_floor_rises`). So the sign
changes if `-|s0|^2 < c_k < kappa a e0^2`: for `S` large, as `c_k = O(S^(-3/2))` (note 87, read),
when `e0` is bounded below, as in note 87's admitted set (`e0 >= 1/10`). It can fail as
`e0 -> 0`: then `J0 >= 0` on `[0, a]` and a `c_k > 0` leaves no zero. Also `c_k` is free of `d`
only below order `S^-3`, since the term `kappa d^2 (1/a - 1/a0)` of `J` depends on `d`; it is
`O(S^-3)` and does not change the conclusion. The sign change is now part of the named sorry.

So no finite order removes the band. The most any expansion can give is a **three-valued
verdict** (clear, hit, undecided) with an undecided set of width about `S^(-(k+1)/2)` in
`d`. The statement's phrase "for every exact rational launch" is therefore false for
this method and for every `k`. Whether another method decides every rational launch is
not touched here.

## 3. Where the octupole sits: inside the band

Write `w = v0 z`, `a = v0^2 S`, `x = sqrt(a)`, so `v0 = x S^(-1/2)` and `0 < x <= 2`.
The program checks these exact integrals on the return window `z in [0, 2]`, with
`P(v0 z) S = 1 - a z + a z^2 / 2`.

| Term | Integral against `dw` | Order |
| --- | --- | --- |
| quadrupole, first order, `F` | `x S^(-3/2) (2 - 2a/3)` | `S^(-3/2)` |
| quadrupole, `F1` (weight `w`) | one more factor `v0 z`: order `S^(-2)` | `S^(-2)` |
| quadrupole, `w^2` bending of `N` | `x^3 S^(-5/2) (8/3 - 4a/5)` | `S^(-5/2)` |
| octupole, `dt/R^4 = P^2 dw` | `x S^(-5/2) (2 - 4a/3 + 4a^2/15)` | `S^(-5/2)` |
| hexadecapole, `dt/R^5 = P^3 dw` | order `x S^(-7/2)` (J3, not tabulated) | `S^(-7/2)` |

Checks (theorems in the program). The octupole factor `g(a) = 2 - 4a/3 + 4a^2/15`
has discriminant `16/9 - 32/15 < 0`, so it is **positive for all `a`**: the radial
integral never cancels. The factor `8/3 - 4a/5` is positive on `a < 10/3`, which contains
the return range. The `F` factor `2 - 2a/3` is positive for `a < 3` and vanishes at `a = 3`
in the escape range, where `W` is not `2 v0` (so that root is a remark, not a claim).

Consequences.

- **The octupole is at the same power as the band** `10^8 S^(-5/2)`, not beyond it. So the
  statement's picture "when `J0` is in the band, the octupole decides" is wrong in order:
  the octupole is one of several contributions of size `S^(-5/2)`. Others are the
  `w^2` bending of `N` (table), the `O(S^-2)` change in `1/R`, and the averaging
  remainders. Note 87 bounds all of these together by `10^6 S^(-5/2)` in (4).
- To make the octupole usable one must keep **all** `S^(-5/2)` terms, with a remainder of
  order `S^(-3)`. That is part 5, item (a).
- The radial factor of the octupole is controlled and signed. The angular factor, the
  Kepler mean of the degree-3 tide `<(5u^2 - r^2) q x N>/2`, can vanish for special
  orientations. I did not compute it for the grazing orientations.

## 4. Equal masses, polar geometry, and exact equality

**Equal inner masses (`lambda = 0`).** True: `kappa_3 = 0` and every odd `kappa_l` vanishes
(m1o; the program re-derives `kappa_l` for `l <= 13`). False: that this decides the
sign. The weights at even `l` stay: `kappa_2 = 1`, `kappa_4 = 1 - 3 nu`. So the band
at `lambda = 0` is still filled by the quadrupole terms at `S^(-5/2)` (table, row 3 and the
other quadrupole corrections), not by an octupole term. The hexadecapole is `S^(-7/2)`.

**A swap lemma (proved, given J1).** Swap `m1` and `m2` at the same relative vector `q`.
Then `alpha -> 1 - alpha`, every odd `kappa_l` changes sign, every even one stays. The
program checks this for `l = 2..13` at six values of `alpha`. Note 87's `B` depends on the
masses only through `kappa` and `mu`, so it is **blind to the swap**. Hence any decision
of a launch inside the band that differs between the two mass orders must use an odd
multipole, and the leading one is the octupole. This is the only exact thing that the
octupole decides in the band: the **odd part in `lambda`** of the minimum. It is not the
whole sign.

**Polar example, the first-order terms vanish (hand, quadrupole-only picture).** Take
`N0` along the spin `s0`, `h0 = (1, 1, 0)`, `i = x`, `j = s x i = y`. Then `X = Y1 = 0`,
so `F = F1 = 0` exactly, while `D = h0 x N0 = (1, -1, 0)` and `(D.i)(D.j) = -1`. The product
`(N.i)(N.j)` is `w^2 (D.i)(D.j) + O(w^3)`. The averaged quadrupole integrand then
acts first at `w^2`, i.e. the "second-order quadrupole" of the statement, and its
size is the third row of the table: `S^(-5/2)`. This is the example the program checks
(exact vectors). Subtree H owns the polar band, and I did not read notes 183 and 184, so I
make no claim about the full polar problem: in particular I do not claim that the
other averaging remainders of note 87 vanish here, nor that tilt of the spin direction
is harmless.

**Circular and near-circular launches.** Outside note 87's range: it assumes
`e0 >= 1/10`, and divides by `e` in the apse-rotation bound (section 5 there, `|(b/e)'|`).
Its torque amplitude is `e0^2`, so near circular the leading torque is small, and the
band condition `|J0| <= C S^(-5/2)` and the extra terms that do not carry `e0^2` need
a separate treatment. Not done.

**High eccentricity.** Note 87 stops at `e0 <= 9/10` and `d <= .95`. The title of this leaf
mentions it. I did not extend the range. The argument that `r = p` occurs on every
interval of length 1000 needs `|s| > .2`, which fails as `e -> 1` at fixed `a`.
Not done.

**Exact equality `min_t J = 0`.** `B` has coefficients in a multiquadratic field (note 87,
section 6), so `min B = 0` and the sign of `J0` are decidable exactly. But `min J` is a
property of the true flow, and `J - B` is a sum of terms from part 3. Even if
`min B = 0` exactly, the sign of `min J` depends on those terms. Equality of the true
`min J` with zero is a tangency of the flow with the floor. Whether a finite check can
recognise it is **not shown, and not shown false**. In particular the statement's last
clause ("equality is decided exactly") has no support here.

## 5. The corrected statement and its precise reductions

**Corrected statement (S1-band).** For the admitted set of note 87, a rational launch
gets one of three verdicts: `clear` (every gap `> d` on the whole excursion), `hit`
(a strict breach), or `undecided`. `clear` and `hit` are decided by the test
`|min B_k| > C_k S^(-(k+1)/2)`. The undecided set is a band of width `O(S^(-(k+1)/2))` in
`d` around the single crossing value. It is never empty (part 2).

What this does for S1: the S1 node closes in the generic case. The band goes to node M,
as in the S1-compact leaf: the launch states that M produces must carry a
margin `|s0|^2 - g0(d) >= m` independent of `S`, and `S` is chosen so that the band
`S^(-(k+1)/2)` is below `m`. That is a statement about the **set of launches that M can
produce**, not about S1. It is the real requirement.

The smaller statements that remain, each precise:

- **(a) Next-order expansion.** For `S >= S_0(masses, d)` in the admitted set,
  `J(w) = B(w) + S^(-5/2) B5(w) + R5(w)` with `|R5| <= C S^(-3)`, where `B5` is explicit in
  `(kappa, lambda, q, u, N0, h0, x)`. It collects the octupole row, the `w^2` row, the
  change of `1/R`, the outer-path feedback and the averaging remainders. This is note 87,
  sections 2 to 4, kept one order further. Named sorry below. Expected to be long.
- **(b) The odd part.** `J(lambda) - J(-lambda) = 2 lambda S^(-5/2) * <octupole> + O(S^-3)`
  with `<octupole>` the radial factor `x g(a)` times a Kepler mean of the degree-3 tide.
  This follows from (a) and the swap lemma. The angular mean is a polynomial in `e0` and
  the unit vectors; its sign pattern is not computed here.
- **(c) Equality.** A decision procedure or an obstruction for `min_t J = 0` on rational
  data. Open.
- **(d) Range.** Extend (2) of note 87 to `e0 < 1/10` and `e0 > 9/10`. Open. This is a
  condition that M must in any case exclude or supply.

## 6. Named sorries (as listed by `--sorries`)

1. `the_band_cannot_be_closed_by_any_finite_order_of_the_same_expansion`: continuity of
   `min B_k` in `d` (J4 above), and the change of sign of `min B_k` on the admitted range of `d`
   (part 2). Elementary but not shown. Since 2026-12-17 the strict fall of `J0` in `d` is shown
   (`J0_falls_strictly_as_the_floor_rises`) and is no longer in this step.
2. `the_next_order_coefficient_of_J_at_S_to_the_minus_five_halves_with_a_remainder_of_order_S_to_the_minus_three`:
   item (a) above.
3. `the_equality_J_equals_zero_for_exact_rational_data_is_decided`: item (c) above.

## 7. Verdict

- Equal masses: octupole vanishes (true, m1o). It does not decide the sign. The next
  contributions at `S^(-5/2)` are quadrupole ones.
- The octupole is the same order as the band of note 87. It is positive in its radial
  factor and odd under a swap of the inner masses. It decides only the odd part.
- The band cannot be closed at any finite order. A three-valued verdict is the correct
  output. Node M must supply the margin that keeps launches out of the band.
- Not shown: any bound on `J - B` finer than note 87's; the polar case beyond the example;
  circular and high-eccentricity ranges; exact equality.
