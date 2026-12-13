# r3-k5: the tie sign from one convention

Status: **proved-conditional** (kind: computation). Every algebraic step is shown and checked
by [the program](r3-k5-tie-single-convention-derivation.chem.py) (14 theorems, no sorry).
What is left are read joins (J1 to J4 below). The two readings that disagreed in round 2 are
shown to be one sign counted from two sides, once the count n = k of J3 is granted. Without
J3 the first-principles series (section 2) has n = k + 1 and the rows would cancel (section 5). With the formulas of notes 129 (3), (4) and
181 sec 2 as read, the s = -1 and s = +1 terms **add** on Sigma. The sign rests on one
read count, J3, and the leaf says exactly where it would flip.

## Joins made by reading, and sources

Nothing here is checked by a program.

* **J1. Fourier form of the forcing.** The inner Kepler motion gives the outer body a force
  `c_s e^{i s w T} f_s(Y(T))`, `s = +-1`, with `c_{-s} = conj c_s` and `f_{-s} = conj f_s`
  for real data. The harmonic `s*p` is the top one in the prime-order argument. Notes 129
  sec 4, 130 sec 2, 177 sec 1, 181 sec 2: **read**. The Fourier/Hansen series of Kepler
  motion itself (Murray and Dermott ch. 2) is **not read**. Only the form `e^{i s w T}`
  times a function of the outer arc is used, and that follows from periodicity alone.
* **J2. What a row is.** Row 1 is `B0^j (R^2/G_s^3)` with scalar carrying `h_s^3`. Row 2 is
  `B0^j B0(R/G_s)` with scalar carrying `h_s`. The radial row of (3) is `B0^(j+1)(1/R)`. The
  rows `A_a = R^(2a-2)/G_s^a` and `B_1 = B0(R/G_s)` carry `E_s^a (e.g_s)^p`. The order-six
  term is `D*Y3^2/R^5` with the real scalar `D` of 129 (4). Notes 129 (3), (4), 130 sec 2,
  181 sec 2: **read**. The sums of note 127 behind the `h` powers: **only quoted**, and
  nothing rests on the exponents (they enter only as `h_-/h_+ = conj`, see section 4).
* **J3. The count n = k.** In each row the number n of divisions by `s*p` equals the number
  k of real-time derivatives B0 on the function. Row 2 has "one extra derivative and its
  factor -A/(s i)": both counts grow by one. This is read from the displays (3), (4)
  of note 129: `(-1/(s i))^j` stands with `B0^j`, and `(-1/(s i))^(j+1)` with `B0^(j+1)`.
  **Read, not rederived.** It is the one join the sign rests on (section 5).
* **J4. Symmetry data on Sigma.** `Y(-T) = gamma Y(T)`, `g_- = gamma g_+`, `h_+ = h_-`,
  `E_+ = E_-`, `e.g_+ = e.g_-`, `R` even. Leaf r2-g6b-sigma-symmetric-set-classification
  sec 2 and 5 (**read**, and its theorems are proved there).

| Source | Status |
| --- | --- |
| Notes 129 (3), (4), 130 sec 2, 177 sec 1, 181 sec 2, 187 sec 2 | read |
| Leaf r2-g6b-sigma-symmetric-set-classification (md) | read |
| Note 127 sums | only quoted, not used |
| Murray and Dermott ch. 2 | not read |

## 1. The one convention

Every signed term is `kappa_s * Phi_s(T)`.

* `T` is real launch time, `s = +-1` the sign of the inner frequency `s*p`.
* `Phi_s(T) = D^k [f_s(Y(T))]` with `D = d/dT`, real time, `Y(T)` the forward outer flow.
  `B0` is the generator of that flow, so `B0^k F (e, z) = D^k F(Y(T))` at `T = 0`. It is
  a real-time derivative and has no sign in it.
* There is no "time replaced by s times time" anywhere. The signed time `s T` of note 129
  (5) is a rewriting, treated in section 3, and is not used to count anything.
* `kappa_s` holds: the division factor, the Fourier coefficient, and the row scalar.

## 2. Division by s*p, written once

Put `w = i * omega` with `omega = p` the inner frequency. For a fixed sign, `w -> s w`.
The exact formal series for the integral of `E F`, `E = e^{s w T}`, is

    integral(E F) = E * sum_{m>=0} (-1)^m (s w)^-(m+1) F^(m),

because the derivative of the truncation `sum_{m<=3}` is `E (F - (s w)^-4 F^(4))`
(`repeated_integration_by_parts_telescopes`; the same line for any length). So the division
factor is `(-1/(s w))` per division, with **real** derivatives `F^(m)` and nothing else.
Since `1/i = -i`,

    -1/(s i) = s i,    so the factor for n divisions is  (s i)^n = s^n i^n.

The ratio of the `s = -1` factor to the `s = +1` factor is therefore **(-1)^n**. This is
the "(-A/(s i))" of note 181 written once. (`division_factor_flips_with_the_sign_of_the_frequency`,
`sign_parity_rules`.)

## 3. Why the chain rule sign is not a second sign

Write `phi_s(tau) = f_s(Y(tau))`, `tau` the flow parameter. Notes 129 (4) use
`B0^n phi_s (0) = x_s`, a flow derivative with no `s`. Note 129 (5) and 181 sec 2 then talk
about `Psi_s(T) = phi_s(s T)`, "time replaced by s times time". The chain rule gives
`D^n Psi_s (0) = s^n x_s`. Because `s^2 = 1`, `x_s = s^n D^n Psi_s(0)`, so

    (division sign s^n) * x_s = s^n (s^n D^n Psi_s(0)) = D^n Psi_s(0)
(`division_sign_and_chain_rule_sign_are_one_sign`). In words: the division sign and the
chain-rule sign **cancel against each other** when the term is written with `Psi_s`. They
are one sign seen from two sides.

* Real-time form: multiplier has `(-1)^n` relative, derivative is `D^n phi_s`.
* Signed-time form: multiplier has no `s` left (the `i^n` is common), derivative is
  `D^n Psi_s`.

These are the same number. The theorems here are trivial algebra on the sign bookkeeping. The
real content is J3, which no theorem proves. Round 2's two readings were, as I read them: (A) keep the chain-rule sign but
drop the division sign, and (B) read both as separate. (A) sums to `K X (1 + b)` and cancels
for odd k (`dropping_the_division_sign_would_cancel_odd_rows`). (B) counts `a*a = 1`
twice and gets 2 by accident (`counting_both_signs_gives_no_sign_and_the_same_double`).
Neither is a derivation. Section 4 is.

## 4. The table of epsilon = kappa_-/kappa_+ in real time (general launch)

Let `S_s` be the product of the row scalars for sign `s` (powers of `h_s`, `E_s`, `e.g_s`,
and real fixed constants). For real data `S_- = conj S_+`. Write `q_row = S_-/S_+`. Then
`|q| = 1` (`modulus_of_scalar_ratio_is_one`) and `q = 1` iff `S_+` is real (y = 0 in
`scalar_ratio_is_a_unit_phase_and_one_on_real_scalars`). With `eta = h_-/h_+`,
`rho = (e.g_-)/(e.g_+)`, `zeta = E_-/E_+` (all unit complex numbers, conjugate pairs):

| row j | function Phi_s (real time) | n = k | epsilon = kappa_-/kappa_+ |
| --- | --- | --- | --- |
| row 1 | `D^j [R^2/G_s^3]` | j | `(-1)^j * eta^3 * rho` |
| row 2 | `D^j [B0(R/G_s)]` | j+1 | `(-1)^(j+1) * eta * rho` |
| radial (181) | `D^(j+1) [1/R]` | j+1 | `(-1)^(j+1) * rho` |
| radial (129 (3)) | `D^(j+1) [1/R]` | j+1 | `(-1)^(j+1) * rho` |
| `A_a` (a any) | `D^j [R^(2a-2)/G_s^a]` | j | `(-1)^j * rho * zeta^a` |
| `B_1` | `D^j [B0(R/G_s)]` | j+1 | `(-1)^(j+1) * rho * zeta` |
| order six | `D^j [Y3^2/R^5]` (also `D^j[C_s/R^3]`) | j | `(-1)^j * rho` (times `C_-/C_+` for the second part) |

Notes on the table.

1. The sign `(-1)^n` is the whole of the sign part. Everything else is a unit phase `q`.
2. Here `rho` is the factor `(e.g_s)^p`, written `rho` after `x^p = x` for the prime field
   reduction used in note 129 (5). In characteristic zero use `rho^p`. The row is the same.
3. The exponents of `eta` (3 and 1) come from the note 127 sums, **only quoted**. They matter
   only on non-symmetric launches. On Sigma, `eta = rho = zeta = 1` and the exponents drop out.
4. The radial row and the order-six row `D Y3^2/R^5` have no `s` in the function: `Phi_- = Phi_+`
   on any launch. The row `C_s/R^3` has `s` only through `C_s`.
5. Row 2 and `B_1` are the same function `B0(R/G_s)`, with scalars carrying `h_s e.g_s^p` and
   `E_s e.g_s^p` respectively.
6. In the notation of note 177 (1), `(s i)^(1-j) h_s^(p-1) g_s . B0^j V`: here n = j-1 net
   divisions (one factor `s i` multiplies), and `Phi_s = g_s . V` has k = j. This is the
   same count in other dress (section 5).

For comparison, the signed-time convention gives the same terms with multiplier `q` only and
derivative `D^n [phi_s(s T)]`. There the "table of epsilon" has no sign at all and
`Phi_-(T) = Phi_+(-T)` is replaced by `Phi_-(-T') = Phi_+(T')`, the identity of leaf sec 5.2.

## 5. The tie on Sigma

On Sigma (J4), for the rows whose function carries `G_s`: `G_-(Y(T)) = g_- . Y(T)
= g_+ . gamma Y(T) = g_+ . Y(-T) = G_+(Y(-T))`. So `Phi_-(T) = Phi_+(-T)`, and in real
time `D^k Phi_-(0) = (-1)^k D^k Phi_+(0)`. The sum of the two signed terms is

    kappa_+ Phi_+^(k)(0) * (1 + q (-1)^n (-1)^k) = kappa_+ Phi_+^(k)(0) * (1 + q (-1)^N),

where `N = n - k`. This is **the** criterion: on Sigma the terms add iff `q (-1)^N = +1`.
With J3 (n = k, so N = 0) and `q = 1`, the sum is `2 kappa_+ Phi_+^(k)(0)`
(`doubling_rule_when_divisions_equal_derivatives`). If N were odd, or the scalar odd in
`s`, they would cancel (`odd_net_count_cancels_even_net_count_doubles`).

* Row 1, row 2, `A_a`, `B_1` (rows with `G_s`): all have `n = k`, so all **double**.
* Radial and order-six: `Phi_- = Phi_+` (R even). The sum is `(1 + (-1)^k) Phi^(k)(0)`.
  For odd k the derivative `Phi^(k)(0)` of the even function is itself 0, so the "cancel"
  removes nothing that was nonzero. For even k it doubles
  (`radial_and_order_six_rows_are_even_functions`, `even_k_radial_row_doubles`).
* Note 177 (1): `Phi_s = g_s . V` and `gamma V(T) = -V(-T)`, so `Phi_-(T) = -Phi_+(-T)` and
  the derivative sign is `(-1)^(j+1)`; with `n = j-1` the product is `+1`
  (`vector_row_of_note_177_also_doubles`). Same answer from a different row.
* Adding one derivative and its division (row 2 against row 1) leaves `(-1)^N` alone
  (`one_more_derivative_and_its_division_leave_the_parity_alone`). So all rows at one j agree.

**Where it would flip.** The sign rests on J3. In the first-principles series of section 2,
the integral of a force has `n = k + 1`, which is N = 1 and would cancel. The notes' rows have
`n = k` because the residue of the prime-order argument is the force-level quantity: the
"overall inverse step" and the extra `s i p` from differentiating the phase supply the missing
multiplication (note 129 sec 4 text before (3)). I read this and did not rederive it from
note 127. Check by sympy (evidence only, run in scratch space, not part of the program; it assumes the coefficient c is real, as on Sigma): for a forcing with
`conj f(T) = f(-T)`, the series term `2 Re[binom(N+k-1,k) (-1)^k (i w)^-(N+k) c F^(k)(0)]`
is 0 for every k when N = 1, and nonzero for N = 0 and N = 2.

## 6. The answer to the task

* The factor by which the `s = -1` term differs from the `s = +1` term is
  `(-1)^n` times a unit phase `q`, with the division sign written once (section 2) and no
  chain-rule sign (section 3). The table is section 4.
* On Sigma, `q = 1` and `n = k`, so the two terms of every row add (or the row is already
  zero by evenness). This agrees with the merging lemma of the Sigma leaf. Its section 6
  conclusion stands, and K1 is now: **the net count `n - k` is even, with scalars even in `s`.**
  That is read from (3) and (4) of note 129, not proved from the Fourier series alone.
* Off Sigma nothing is claimed beyond the table. In particular for `N1 = 0` (leaf sec 7) the
  leaf's formal reflection sends `g_s` to `-g_-s`, so `q` can be `-1` there. Then the sum is
  `1 + q (-1)^N` with `q = -1` and the rows can cancel. That is a statement about `q`, not
  about n and k. I did not redo that case here.

## 7. What is proved and what is not

Proved (program, no sorry): the telescoping identity; `(-1/(s i)) = s i`; sign parity rules;
division sign times chain-rule sign is 1; the doubling and cancelling criterion
`1 + q (-1)^N`; the evenness cases; `|q| = 1` and `q = 1` for real scalars; the note 177 and
row-2 parity checks.

Joins by reading: J1 to J4. Not shown: that the notes' rows really have `n = k` (J3), the
`h` and `E` exponents (note 127), the Fourier coefficients' evenness beyond `S_+` real on
Sigma. `chemlean --sorries` on this file lists nothing. I did not run it on
`general_theorem.chem.py`, the full tests, or ruff, as instructed.
