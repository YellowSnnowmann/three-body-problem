# H332. The two section rates, with sources for each error

Leaf of H33 in [LEAF_B.md](../../LEAF_B.md). Kind: computation.
Program: [h332-section-rates.totum.py](h332-section-rates.totum.py).

**Status: proved-conditional.** The exact algebra, the two circle-mean
identities and the size bookkeeping are shown and checked. Two
dynamical size estimates are named sorries (J2, J3). Since 2026-12-18
J1, J4 and J5 are not sorries of their own: J1 rests on the H21
statements of note 183 (1) (two sorries of
[h21-return-map-differentiated](h21-return-map-differentiated.md)), J5
on the H21 order counts and on J3, and J4 on J1 and checked algebra
(section 10). Two points of note 183 and note 184 are corrected
(section 7). The claim that the constants do not depend on `d` was
**dropped** in review: it contradicts J6 of h22 (constants blow up as
`|A| -> 1`), see section 1. Nothing else was weakened. `--sorries`
lists J2, J3 and the four H21 sorries that J1 and J5 call.

## Joins made by reading (no program checks these)

* J1. The normal form (1) of [note 183](../notes/183-b-polar-torque.md)
  section 1 and the size of its remainder: for every N there is an
  order n, and for each fixed band parameter d a constant, such that
  the remainder moves C and phi by at most `C(d,N) p^N` per circuit.
  This is the `C^8` statement of [note 184](../notes/184-b-polar-band.md)
  section 3, paragraph on the derivative count. Since 2026-12-18 it is
  shown from H21's N1 and N2 (section 10), with the readings J1 (a) to (c)
  listed there.
* J2. `dH/dt = d_theta <Psi>/rho`, with `<Psi>` the circular quadrupole
  mean `gamma a^2 (1 - 3 l^2 x^2)/(4 R^3)`, with relative error `O(p^4)`
  (octupole times `b`, `b^2`, hexadecapole). In particular no correction
  of relative size `p^2` that is not a constant multiple of `x y W`.
  Note 183 section 3 and [h22](h22-spin-rate-and-frame-lock.md) J3.
* J3. `d(X,Y1)/d theta = nu p^4 (F_I, G_I) + O(p^6)` for the in-plane
  part, and `Omega = -2 a0 p^3 c W x^2 + O(p^6)`, both given `c = O(p)`.
  [h22](h22-spin-rate-and-frame-lock.md) sections 4 and 6.
* J4. `|s| = 1 + O(p^2)`, `b = O(p^2)`, `a = I^2` fixed,
  `H = sqrt(K)/p (1 + O(p^2))`, and `1/sqrt 6 <= |A| <= 1 - eps(d)`.
  The lower bound on `|A|` is used only in the phi row. (It follows
  from `e(t)^2 = 1 - 2t/(rho K) >= 1/6` for `t <= 5d`, `12 d < rho K`.)
  Since 2026-12-18 shown from the setting S(M), J1 and checked algebra
  (section 10).
* J5. The outer force is the gradient of the inner mean of `Psi` over
  `rho`, and one circuit takes `chi = 2 pi (1 + O(p^4))` (exact (E3)
  of h22). Since 2026-12-18 shown from the H21 order counts and J3,
  with `lasts` for the length (section 10).

Sources, all in this repository and **read** (not only quoted): note 183
sections 1 to 3; note 184 sections 1 to 3; leaves h22, h23 and h331
(statements and proofs). The scripts `b_polar_averages.py` and
`b_polar_torque.totum.py` were **not run** by me; I did not use them. The
identity (4), `5 nu X Y1/16`, is not needed for this lemma and is
covered by [h23](h23-torque-integration-by-parts.md) (itself
proved-conditional). No outside source. No float run.

## 1. The statement, in corrected form

Notation of note 183. `D0` is the increment of a quantity between two
consecutive sections `theta = 0 mod 2 pi`, divided by `Delta = 2 pi a0 p^3`.

**Setting S(M).** At a section, on the circuit that follows it,

    |c| <= M p,   |b| <= M p^2,   |I - 1| <= M p^2,   1/sqrt 6 <= |A| <= 1 - eps.

Here `eps = eps(d) > 0` comes from the band `t in [2d, 5d]` of note 184
(`|A| = e(t) < 1`). This is the compact range of h22 J6. h22 says its
constants blow up as `|A| -> 1` (`W` near 0), and this leaf does not
re-prove uniformity there. The exact circle means hold for every `X, Y1`.

There is **no** hypothesis on `v = (C - sigma p)/p^2`. From `c = O(p)`
only `|v| = O(1/p)` follows (h331 section 2).

**Lemma.** Fix `M` and `eps`. There are constants `M1, M2` depending on `M`, `eps`,
`nu, gamma, K` only (so on `d` through `eps`; `M2` also uses the lower
bound for `|A|`), and a threshold `p0`, such that for
`0 < p <= p0(d)` in the setting S(M):

* **(C1, the C-slope)**  `|D0 C| <= M1 p^4`.
* **(C2, the phi-rate)**  `|D0 phi - (C - sigma p)| <= M2 p^3`, with
  `phi` the lift, `C - sigma p = p^2 v`.

Subclaims:

* (a) No bound on `v` is used in C1 or C2.
* (b) The remainder of (1) in note 183 at order `n`, with `n` chosen
  from `N = 8`, changes `D0 C` by at most `C(d) p^5` and `D0 phi` by at
  most `C(d) p^5`. For `p <= p0(d)` this is inside `M1 p^4` and `M2 p^3`.
  The diagonal choice is only this: `p0(d)` is taken so that the
  remainder constant is absorbed. (`M1, M2` depend on `d` through `eps`
  as above, so the order is: fix `d`, then `M1, M2`, then `p0`.)
* (c) The coefficients of the leading terms (circle means) are bounded
  uniformly as `d` decreases; the error constants are not claimed to be.

The refinement `D0 C = p^4 [T + O(p)]` of note 183 (2) is **not** claimed
here. It needs the expansion of (3) to relative `p^4` with an `O(p)`
error; that is the sorry S1 of h23. H331 uses only that `T` is bounded,
which is C1.

## 2. Exact identities (checked)

**(I1) The C-slope is exact in H.** From
`C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` with `|L|` conserved,

    dC/dH = -(rho + C/H).

Checked as `the_slope_of_C_in_H_is_exact`.

**(I2) `C` and `c`.** From `|L|^2 = S^2 + 2 rho H c S + rho^2 H^2`,
`S = |s|`:

    C = c S + (S^2 - 1)/(2 rho H).

Checked. With J4, `S = 1 + O(p^2)` and `1/H = O(p)`:
`C = c + O(p^2 c) + O(p^3)`, so with `c = O(p)`

    c - C = O(p^3).                                              (2.1)

**(I3) The prefactor.** With `eta = sqrt K/(p H)` (so `p^2 Q = eta^-2`, `eta = 1 + O(p^2)`)
and `K = s^2`, `a0 = 3 gamma/(4 s)`: `(3 gamma/2) K/H^3 = 2 a0 p^3 eta^3`.
Checked.

**(I4) The circular torque.** On the circle `x' = -y`, so
`d_theta (1 - 3 l^2 x^2) = 6 l^2 x y`. Checked.

## 3. The C-slope has the form (factor) times `x y W`

Use J2 and J5. Then `dH/dt = d_theta <Psi>/rho = 3 gamma a^2 l^2 x y/(2 rho R^3)`.
Use `dt = R^2 dchi/H`, `d theta = (1 - Omega) d chi` (E3 of h22, exact),
`R = Q/W` (E1, exact) and (I1). This gives, up to the relative `O(p^4)`
of J2,

    dC/dtheta = Lambda(theta) W(theta) x y,
    Lambda = -2 a0 p^3 eta^3 a^2 l^2 (1 + C/(rho H)) / (1 - Omega).        (3.1)

This is note 183 (3). The point: `W` enters only as the one factor
`W` (no inverse power), because `R^2/R^3 = W/Q` and `Q` does not
contain `W`. So no smallness of `1 - |A|` is lost, and `W <= 2`.
`Lambda` is a function of `C, H, l, Omega` alone. The velocity
`v` appears nowhere; `c` appears only through `l^2 = 1 - c^2` and
`Omega`.

**Bootstrap.** Let `|c(0)| <= M p`. As long as `|c| <= 2 M p` on
`[0, theta]`, (3.1) with `|eta|, |a|, |1/(1-Omega)| <= 2` and
`|Omega| <= 2 a0 p^3 (2 M p) 2 <= 1/2` gives `|dC/dtheta| <= B p^3`, with
`B` from `M`. Since `c' = C'/S + O(p^6)` with `S = 1 + O(p^2)` (so `c' = C' + O(p^5)`, enough here), 
`|c(theta) - c(0)| <= 2 pi B' p^3 <= 7 B' p^3`. If `7 B' p^2 <= M`
then `|c| <= M p + 7 B' p^3 <= 2 M p` (checked:
`the_bound_on_c_closes_by_bootstrap`). Continuity closes the loop. So
on the whole circuit `|c| <= 2 M p`, `|C| <= 3 M p`, `|dC/dtheta| <= B p^3`.
This used only the size of `c`, never of `v`.

**Variation of Lambda within the circuit.** Each factor moves slowly:

* `l^2`: `d l^2/dtheta = -2 c c' = O(p * p^3) = O(p^4)`.
* `H`: `dH = -dC/(rho + C/H)`, so `d log H/dtheta = O(p^3 * p) = O(p^4)`;
  hence `eta^3` moves by `O(p^4)`.
* `C/(rho H)`: derivative `C'/(rho H) + C d(1/H) = O(p^4)`.
* `Omega = -2 a0 p^3 c W x^2 + O(p^6)` (J3) has size `O(p^4)` and
  derivative `O(p^4)`: `c'` gives `p^6`, while `x^2` and `W` give
  `p^3 * p`. So `1/(1 - Omega)` moves by `O(p^4)`.
* `a` is fixed. `b` moves by `O(p^5)`: no effect at this order.

So `|d Lambda/d theta| <= K1 p^7` and `|Lambda(theta) - Lambda(0)| <= 2 pi K1 p^7`.
Also `|Lambda(0)| <= K p^3`. And `X, Y1` move by `O(p^4)` over the circuit
(J3), so `|W(theta) - W(0)| <= K2 p^4`.

## 4. Proof of C1

Over one circuit `Delta C = integral_0^{2 pi} Lambda W x y d theta`. Write
`Lambda W = Lambda(0) W(0) + [Lambda W - Lambda(0) W(0)]`. Then

* the first part is `Lambda(0) * mean(x y W(0)) * 2 pi = 0` for every
  `X, Y1`, since the frozen mean vanishes (checked:
  `the_frozen_torque_has_zero_circle_mean`);
* the bracket is at most `|Lambda - Lambda(0)| |W| + |Lambda(0)| |W - W(0)|`
  `<= 2 * 2 pi K1 p^7 + K p^3 K2 p^4`, and `|x y| <= 1/2`.

So `|Delta C| <= 2 pi (2 K1 + K K2) p^7`. Divide by `2 pi a0 p^3`:
`|D0 C| <= ((2 K1 + K K2)/a0) p^4` (checked as scalar algebra:
`the_circuit_budget_for_C_is_p_to_the_fourth`). The `O(p^4)` relative
error of J2 adds `O(p^7)` to `Delta C` in the same way. QED for C1,
modulo J1 to J5.

**Where the notes were too coarse.** Note 183 writes
`dC/dtheta = -2 a0 p^3 W x y + O(p^5)`. An absolute error `O(p^5)` per
unit `theta` gives `Delta C = O(p^5)` and `D0 C = O(p^2)`, which is
larger than `p^4`. The true structure is (3.1): the `O(p^5)`
terms, of relative size `p^2`, are constant multiples of `W x y`
(frozen part of `Lambda`) and have zero mean. Only the variation of
`Lambda`, relative `p^4`, survives. The proof above uses exactly that.

## 5. Proof of C2

From h22: in the moving frame
`phi' = (X (A'.g) - Y1 (A'.f))/|A|^2 - Omega` per unit `chi`
(needs `|A| > 0`, J4). Integrate over the circuit in `theta`, with
`dchi = d theta/(1 - Omega)`; the factor `1/(1 - Omega) = 1 + O(p^4)`
multiplies an integrand of size `p^4`, so costs `O(p^8)`, `D0`:`O(p^5)`.

Freeze `X, Y1` at the section (they move by `O(p^4)`, changing an
integrand of size `p^4` by `p^8`). Two circle-mean identities, both
exact for every `X, Y1` and **independent of the dynamics** (checked):

* (M1) `mean(W x^2) = 1/2`, so `mean(Omega) = -a0 p^3 c + O(p^6)`.
* (M2) `mean(F_I) = 3 Y1/8`, `mean(G_I) = -3 X/8`, so
  `mean((X G_I - Y1 F_I)/|A|^2) = -3/8` for every `|A| > 0`; the
  mean of the first term of `phi'` is `-(3 nu/8) p^4 = -a0 sigma p^4`
  (checked: `a0 sigma = 3 nu/8`).

Hence the mean of `phi'` is `a0 p^3 (c - sigma p)` up to errors:

| error | size per unit theta | source |
|---|---|---|
| `l^2 - 1 = -c^2 = O(p^2)` times `nu p^4 (E_f, E_g)` | `p^6` | J3, h22 section 6 |
| relative `p^2` in `Omega` times `p^4` | `p^6` | J3, `c = O(p)` |
| `c` varies by `O(p^3)` in a circuit | `p^6` in `Omega` | section 3 |
| freezing `X, Y1` | `p^8` | J3 |
| `1/(1 - Omega)` | `p^8` | above |
| `O(p^6)` in-plane rate error | `p^6` | J3 |

Each is at most `K p^6` in `Delta phi`; divide by `2 pi a0 p^3`:
`O(p^3)`. So `D0 phi = c - sigma p + O(p^3)`. By (2.1),
`c = C + O(p^3)`. So `D0 phi = C - sigma p + O(p^3)`. This is C2.

Note the form: the right side is `C - sigma p`, not "`p^2 v` with
`v` bounded". The two are the same thing by definition, and the error
`O(p^3)` is uniform whether or not `v` is bounded.

## 6. No bounded `v` is needed; the remainder of (1) is negligible

**No bounded `v` (claim a).** `v` enters only by `c = sigma p + p^2 v
+ O(p^3)`, a renaming of `c` (section 2). In section 3 each
estimate uses `|c| <= 2 M p`. In section 5 each error uses `|c| = O(p)`
and the mean `-a0 p^3 c` is exact in `c`. So both constants are
functions of `M`. If `v` is `O(1/p)` the signal `p^2 v` is `O(p)` and is
not small, but its rate is still the exact `C - sigma p`. h22 listed
"v bounded" as its J5. That hypothesis is not needed; `c = O(p)` suffices.
h331 uses exactly the unbounded form.

**The remainder of (1) (claim b).** By J1 with `N = 8` the remainder
moves `C` and `phi` by at most `C(d) p^8` per circuit, so `D0` by
`C(d) p^5`. The `p^12 D` term of (1) costs `O(p^9)` in the spin (note
183 section 1), so `O(p^6)` in `D0 C`; in `phi` (scaled outer
position `O(p^10)`) it is smaller. All are `<= C(d) p^5 <= p^4` when
`p <= p0(d)` (checked: `the_remainder_of_one_is_negligible_in_both_rows`).
Why `d` matters: the constants in J1 depend on `d`, those in
sections 3 to 5 do not (they use `1/sqrt 6 <= |A| <= 1 - eps`, `|c| <= 2 M p`; the
`eps`-dependence of the constants is not made explicit). Hence the order
of choice: fix `M`, then `d` with `eps(d)` and `C(d)`, then `p0(d)`. This is the diagonal choice of note
184 section 2, and it is the only thing it does here.

## 7. Corrections and remarks on the notes

1. Note 183 section 3: `dC/dtheta = -2 a0 p^3 W x y + O(p^5)`. For
   the first estimate the error must be read as in (3.1): relative
   `p^2` terms are constant multiples of `W x y`. With `O(p^5)` alone
   one gets only `D0 C = O(p^2)`. (Same type as the h22 remark on
   `d(X,Y1)/dtheta`.)
2. Note 184 section 2 says "the varying factors change by `O(p^4)` and
   `|Omega| = O(p^4)`". True, and it is enough, but the variation of
   `X, Y1` in `W` must be listed too (rate `nu p^4`), and the bound
   `|c| <= 2 M p` must be closed by the bootstrap of section 3.
3. h22 J5 (`v` bounded) is not needed (section 6).
4. In (2) of note 183 the third row reads `p^2 v + O(p^3)`. For
   unbounded `v` the better reading is `C - sigma p + O(p^3)`, as in
   note 184 (2) and h331 J1.

## 8. What is checked, what is a join

Checked by totum (`uv run totum h332-section-rates.totum.py`,
23 theorems; 5 rest on sorry, J2, J3 and the H21 sorries):

* `dC/dH = -(rho + C/H)`; `C = c S + (S^2 - 1)/(2 rho H)`; the
  prefactor `2 a0 p^3 eta^3`; the circular torque derivative;
* `mean(x y W) = 0`; `mean(W x^2) = 1/2`; `mean(F_I) = 3 Y1/8`,
  `mean(G_I) = -3 X/8`, `a0 sigma = 3 nu/8` (the two moment
  identities, apart from the dynamics);
* the bootstrap inequality, the `p^4` budget, and the exponent counts
  `p^N/p^3`;
* since 2026-12-18 the steps of J1, J4 and J5 (section 10).

Joins by reading: J2 and J3, named as sorries; the readings of J1, J4
and J5 listed at the top of the program and in section 10. J2 is a
small-size estimate and J3 the in-plane rate. The h22 and h23 leaves,
on which J2 and J3 lean, are themselves proved-conditional.

## 9. Statement for H331

H331 may take, for `p <= p0(d)` and `|c| <= M p` on the circuit,

    |D0 C| <= M1 p^4,       |D0 phi - (C - sigma p)| <= M2 p^3,

with `M1, M2` depending on `M`, `eps(d)` and the mass parameters, not on
`v` (not claimed uniform in `d`), conditional on J2, J3 and H21 (through J1, J4
and J5). It must not assume `v` bounded.

## 10. J1, J4 and J5 from H21 and J3 (2026-12-18)

**J1.** H21 states the normal form (1) of note 183 (N1) and the `C^9`
bound `O(p^n)` of its remainder `D` in the chart `zeta` (N2), on any
band `0 < b0 <= -B/p^2 <= b1 < K/2` of note 183. These are the two
sorries of h21-return-map-differentiated, which J1 calls. Read:

* (a) the circuits of S(M) lie in such a band: note 184 section 1 has
  `-rho B/p^2` in `[d, 6d]`, and `6d/rho < K/2` as `12 d < rho K`;
* (b) the bracket sizes of that chart (h21-return-map-differentiated
  section 7): the outer pairs carry the factor `p/rho`, the inner pairs
  the factor 1. C, phi and I have bounded derivatives in that chart
  (its section 3: `C = |s| c + p (|s|^2 - 1)/(2 rho H~)`, `phi = arg A`
  with `|A| >= 1/sqrt 6` by S(M)); C and phi feel the spin (through
  `|s|` and `k`) as well as the outer pair, so both kinds of pairs
  enter. With `|dD| <= cD p^n` (D here is the `O(p^n)` remainder, not
  the `p^12 D` of note 183) the part of the rate of C, phi and I that
  D gives is at most `G p^n` in time t, G a constant of the band
  (Cauchy-Schwarz over the pairs); and
  `dt/dtheta = R^2/(H (1 - Omega)) <= cT/p^3`;
* (c) that part of the change over a circuit is the `q` of the `lasts`
  theorem `a_rate_of_at_most_m_moves_a_quantity_by_at_most_m_theta`,
  with theta from 0 to `2 pi`; and `n >= N + 3` with `p <= 1` gives
  `p^n <= p^3 p^N`.

Checked: `|f| <= G p^n` and `dt/dtheta <= cT/p^3` give a rate in theta
of at most `m = G cT p^n/p^3`, and a move over the circuit of at most
`2 pi G cT p^N`; for C, the outer pairs give `2 gC cD/rho`
(`the_remainder_moves_a_slow_quantity_by_p_to_the_n_over_a_circuit`).

**J4.** S(M) holds on the circuit. So `b = O(p^2)` and the range of
`|A|` are S(M) itself. `|s|^2 = I^2 (1 - |b|^2)` (Kepler, read; h311
section 1 (a)) with `|I - 1|, |b| <= u = M p^2 <= 1/2` gives
`|s - 1| <= 4 u` (checked). `a = I^2` is fixed by the truncated system
(N1 has no lambda, so I is a first integral) and moved by D by at most
`C p^N` per circuit (J1 at I). H: h22-spin's checked J2 theorems at
`|c| <= 2 M p` (S(M) and the bootstrap of section 3) and `|s| <= 3/2`
(for `8 M p^2 <= 1`) give `|p H/sqrt K - 1| <= (4 M m/(rho sqrt K) +
m^2/(rho^2 K)) p^2`, `m = 3/2`, with `|L| = rho sqrt K/p` and
`|L|^2 = |s|^2 + 2 rho H c |s| + rho^2 H^2` read as in h22-spin.

**J5.** (a) Below weight 12 the truncated normal form is
`-1/(2 I^2) + rho B - <Psi>`, `<Psi>` the inner mean of Psi (the order
counts of h21-equivariant-normal-form, and N1). The outer equations of
the energy `eps + rho B - Psi` of note 95, for the pair `(Y, rho V)`,
then give the force `grad <Psi>/rho`, up to weight 12 (relative `p^6`).
(b) `dtheta/dchi = 1 - Omega` exactly ((E3) of h22). J3 gives
`Omega = -2 a0 p^3 c W x^2 + O(p^6)`, so `|Omega| <= (4 a0 M' + c6) p^4`
on the circuit (checked, with `|c| <= M' p`, `M' = 2 M`, `0 <= W <= 2`). By `lasts`,
`(1 - m) chi <= theta <= (1 + m) chi` from `theta = chi = 0`; at the end
of the circuit `theta = 2 pi`, so `|chi - 2 pi| <= 2 m (2 pi)` for
`m <= 1/2` (checked): `chi = 2 pi (1 + O(p^4))`.
