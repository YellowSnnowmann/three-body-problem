# h4-k5-tie-frequency-swap: the reversibility engine, with the frequency split proved

Leaf `h4-k5-tie-frequency-swap` (parent: core k5-tie, the tie sign of note 187; node
H77 / H771 to H774 of [LEAF_B.md](../../LEAF_B.md)). Kind: new-math. Program:
[h4-k5-tie-frequency-swap.totum.py](h4-k5-tie-frequency-swap.totum.py).

**Status: proved.** The frequency-swap lemma (parts 1 to 3) and Corollary B (the tie
doubles) are proved in full: every step is shown, there is no `sorry`, no open reduction,
no missing case, and no join made only by reading **inside the lemma**. The former read
joins **T** (time reversal is antisymplectic and `G0`-even), **O** (the spatial `O(3)` is
symplectic and fixes `G0`) and **K** (`delta` is diagonalisable with integer Kepler
frequencies) are discharged from the definitions in sections 2 and 3.

**Beyond the first version.** This pass adds section 7: the note-126 residue
`sum_sigma h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j` is itself **T-even**, so its two
signed columns are the `+-p` frequency parts of one clock element and are equal at a
symmetric launch. That is the doubling of the tie *at the level of the actual residue
formula*, not only for the abstract clock `J`, and the check carries a consequence to the
parent: the round-2 **signed-time** reading in which the two columns carry an antisymmetric
scalar (`c_+ - c_-` given by (★), nonzero at a `Sigma` launch and a non-Wieferich prime)
cannot be the real-time conventional reading if the residue term is its frequency part
(join **Id**). The tension bites only where (★) is nonzero; where (★) vanishes the two
readings agree.

**Strict closure is withheld** (`strict_closed = false`). The lemma and Corollary B have
no read join of their own, but the leaf's purpose, the tie doubling on `Sigma`, is reached
only through the read join **Id** (the sigma-term of the note-126 residue is the frequency
`+-p` part of `p^j J`) and the Sigma identification `T x0 = g x0` (the Sigma leaf), and the
section-7 computation leaves an unresolved tension with the round-2 radial scalar reading.
Those are named in sections 6, 7 and 9; they are not gaps in the lemma.

What the leaf removes is real: the two joins **J3** (the count `n = k`) and **I** (row
independence) on which the single-convention and reality-parity leaves rest do not appear.
The tie sign is a structural T-parity, forced by reversibility alone, and no count of
derivatives or divisions enters.

## 0. The claims, exactly

Let the state carry the regularised inner variables `q, u` and the outer variables `Y, V`,
with `r = |q|`, `R = |Y|`, `lambda > 0` fixed, and put

    G0 = n (A - m),   A = r (u^2 + lambda) / 2,   delta = {., G0},

brackets with momenta `n u` and `f V` (note 122 sec 1). Time reversal and the spatial
rotation group are

    T : (q, u, r, Y, V) -> (q, -u, r, Y, -V),    g in O(3) : (q,u,Y,V) -> (gq, gu, gY, gV).

Let `A = S(V)[e,z]` be the clock algebra of section 3 (the generators of note 122 together
with the outer letters `e = Y/R`, `z = V/s`, `s = R^(-1/2)`), `delta` its frequency
derivation. Write `F o T` and `F o g` for composition with the state maps, which act on the
letters as in section 2.

**Lemma (frequency swap).** Let `F` be an element of `A` with the frequency expansion
`F = sum_w F_w`, `delta F_w = i w F_w`, the `w` distinct. Then

1. if `F o T = q_F F` with `q_F` in `{+1, -1}`, then `F_{-w} = q_F F_w o T` at every state:
   `F_{-w}(x) = q_F F_w(T x)`. In particular a **T-even** `F` obeys `F_{-w}(x) = F_w(T x)`;
2. if `F o g = F` for `g` in `O(3)`, then `F_w(g x) = F_w(x)` for every `w`;
3. if `F` is real, then `conj(F_w(x)) = F_{-w}(x)` at every real `x`.

Part 1 needs the T-parity of `F`, the uniqueness of the split, and `T`'s antisymplecticity
(Lemma 3, itself proved from the definitions); part 2 only rotation-invariance, which uses
the symplecticity of `g` (Lemma 2); part 3 only reality. No count of derivatives `B0^j`, no
division by `s i p`, no normalisation of the sigma-multiplier appears. Parts 1 and 2 are
identities of the polynomials, valid at every (even complex) state; part 3 is stated at
real `x` only.

**Corollary B (the tie doubles).** Let `x0` be a real launch with `T x0 = g x0` for some `g`
in `O(3)`. Then for every `w`, `F_{-w}(x0) = F_w(x0)`, the common value is real, and the
pair sums to `2 F_w(x0)`. For a T-odd `F` the pair instead cancels: `F_{-w}(x0) = -F_w(x0)`
with `F_w(x0)` purely imaginary.

**Section 7 (the residue form).** For `v_j = B0^j V` (`B0` the unit point-mass outer flow of
note 126) and integers `p, j`, the element

    Res_j = sum_{sigma = +-1} h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j

is T-even; its `sigma = +1` and `sigma = -1` columns are the frequency `+p` and `-p` parts
and are equal at a symmetric launch.

## 1. The setting

`G1 = r (H - E) = G0 + r W` with `W = f V^2/2 - c sum_i m_i / |Y + b_i q|`, `b_1 = m_2/m`,
`b_2 = -m_1/m` (notes 122 sec 1, 124 sec 1). In the outer variables `s = R^{-1/2}`,
`e = Y/R`, `z = V/s`, expanding `W` in powers of `s` gives `G1 = G0 + sum_{j>=2} s^j F_j`,
`F_j` in `A` (note 122 sec 2). The normal-form loop of note 122 sec 2 splits each order with
`X = delta M/(lambda k^2)`, `chi <- chi - X`, `M <- M + delta X`, transforms by
`exp({., s^j chi})`, and puts `T_comp G1 = G0 + Z`, `delta Z = 0`, `J = lambda T_comp^{-1}
Z / (f m)`. Note 124 sec 1 removes the point-mass part exactly with the preliminary
transform `exp({., chi0})`, `chi0 = D tau(B)`, `B = V^2/2 - K/R`. Note 126 sec 1 adds the
high orders with `chi = delta^{-1}((1 - M) H + {Z, chi})` and `M` the frequency-zero
projection, and gives the residue (3), whose leading shape is the `Res_j` of section 7.

The **clock algebra** is `A = S(V)[e,z]`, `V = span{1, r, D, q_i, P_i, A, C_i, L_ij}`, with
`D = q.u`, `P = r u`, `L_ij = q_i u_j - q_j u_i`, `C = (lambda - u^2) q/2 + D u` (note 122
sec 1). `S(V)` is the free commutative algebra on these sixteen letters; the function
algebra on the phase space is the image of `A` under evaluation. Every step below is an
identity on the letters of `A`, coefficientwise in the order grading.

## 2. T and O are symmetries (the former reads T and O, now proved)

**Lemma 1 (T is antisymplectic; `G0` is T-even).** `T^2 = id`, `T` negates the momenta
`(n u, f V)`, and for all `F, H`

    {F o T, H o T} = -{F, H} o T.                                            (1)

Also `G0 o T = G0`, since `A = r(u^2 + lambda)/2` depends on `u` only through `u^2` and on
`q` only through `r = |q|`.

*Proof.* Write `(F o T)(q, p) = F(q, -p)`. The chain rule gives
`d(F o T)/dq_i = (dF/dq_i)(q,-p)` and `d(F o T)/dp_i = -(dF/dp_i)(q,-p)`. Summing
`(dF/dq_i)(-dH/dp_i) - (-dF/dp_i)(dH/dq_i)` over `i` gives the negative of `{F,H}` at
`(q,-p)`. That is (1). The `G0` claim is immediate. QED

The sign is the whole content: the momentum reversal makes the two chain-rule terms share
a negative sign. The program checks (1) on `x^i y^j`, exponents `<= 3`
(`time_reversal_anticommutes_with_the_bracket`).

**Lemma 2 (a rotation is symplectic; `G0` is invariant).** For `g` in `O(3)`,
`{F o g, H o g} = {F, H} o g` and `G0 o g = G0`, since `r`, `u^2`, `q.u` are rotation
invariants and `g^T g = I` preserves the Euclidean form. The program checks the
symplecticity for the ninety-degree rotation up to degree three
(`rotation_commutes_with_the_bracket`). The proof is unchanged for a complex orthogonal `g`
(the identity `g^T g = I` is polynomial), which is what the arc version of Corollary B
needs.

**Lemma 3 (`delta` flips T-parity and commutes with `O(3)`).** For every `F`,

    (delta F) o T = -delta(F o T),      (delta F) o g = delta(F o g).        (2)

*Proof.* By (1) and Lemma 1, `(delta F) o T = {F,G0} o T = -{F o T, G0 o T} =
-{F o T, G0} = -delta(F o T)`. By Lemma 2, `(delta F) o g = {F,G0} o g =
{F o g, G0 o g} = delta(F o g)`. QED

The program checks (2) on the actual note-122 generators of `V`, with `T` sending a
generator to `TPARITY[v] v` (`T^2 = 1`) and `T(delta v) = -delta(T v)`
(`clock_generators_delta_anticommutes_with_time_reversal`), and checks that `T` fixes
`1, r, q_i, A, C_i` and negates `D, P_i, L_ij`.

Consequences: `delta` maps even to odd and odd to even; it maps invariants to invariants;
`ker delta` is `T`-stable and `g`-stable.

## 3. The frequency split (the former read K, now proved)

**Lemma 4 (the oscillator algebra).** With the note-122 table (1),

    delta r = D,  delta D = A - lambda r,  delta q_i = P_i,  delta P_i = C_i - lambda q_i,
    delta A = delta C_i = delta L_ij = 0,

one has `delta(V)` inside `V`, `delta^2 = -lambda` on `V_osc = span{r - A/lambda, D,
q_i - C_i/lambda, P_i}`, and `delta = 0` on `V_inv = span{1, A, C_i, L_ij}`, with
`V = V_osc + V_inv` a direct sum.

*Proof.* The displayed identities are exactly `delta^2(r - A/lambda) = -lambda
(r - A/lambda)`, `delta^2 D = -lambda D`, `delta^2(q_i - C_i/lambda) = -lambda
(q_i - C_i/lambda)`, `delta^2 P_i = -lambda P_i`, and `delta = 0` on the invariants.
Checked in the program (`oscillator_algebra_delta_squared_is_minus_lambda`); the direct
sum is matching coefficients against the basis `{1, r, D, q, P, A, C, L}` of `V`. QED

On `V_osc`, the minimal polynomial of `delta` divides `x^2 + lambda`; its roots
`+- i sqrt(lambda)` are distinct because `lambda > 0`, so `delta|V_osc` is diagonalisable
with eigenvalues `+- i sqrt(lambda)`; on `V_inv`, `delta = 0`. Choosing a basis of `V` of
`delta`-eigenvectors, every monomial is again an eigenvector (a derivation satisfies
`delta(v_1...v_l) = (sum mu_i) v_1...v_l`), so `S(V)` is spanned by eigenvectors and
`delta` is diagonalisable on `S(V)` with eigenvalues `i k sqrt(lambda)`, `k` in `Z`. Write
`S(V)_k` for the eigenspace. The outer letters `e, z, s` are killed by `delta` (`G0` is
inner), hence frequency zero, so the same holds on `A`.

**Lemma 5 (existence and uniqueness of the split).** Every `F` in `A` has a finite
frequency expansion `F = sum_k F_k`, `delta F_k = i k sqrt(lambda) F_k`, and the expansion
is unique.

*Proof.* Existence: components in the eigenbasis of `V` and the `e, z, s`. Uniqueness: if
`sum_k G_k = 0` with `delta G_k = i k sqrt(lambda) G_k` and the `k` distinct, then all
`G_k = 0`. Suppose a relation has `r >= 2` terms; applying `delta` and subtracting
`i k_r sqrt(lambda)` times the relation kills the `k = k_r` term (the frequencies are
integers, so `i k sqrt(lambda)` are distinct) and leaves a shorter relation, a
contradiction. So `r = 1` and `G_1 = 0`. QED

**Lemma 5b (the split descends to functions).** The evaluation map `phi: A -> functions`
commutes with `delta`: both `phi o delta` and `{phi(.), G0}` are derivations `A ->
functions`, and they agree on the sixteen inner letters (the table is the actual bracket, up
to the positive constant `n`) and on `e, z, s` (killed on both sides). Hence `phi` maps each
eigencomponent to an eigenfunction with the same frequency, and the eigen-decomposition
descends. (The lemma itself needs this only for the phrase "at every state"; the identities
of section 5 hold in `A`.)

## 4. The clock coefficients lie in A, and are T-even and O(3)-invariant

First, `J` is an element of the algebra the split acts on. `G1 = G0 + r W`, and with
`Y = s^{-2} e`, `V = s z` one has `|Y + b_i q|^{-1} = s^2 sum_l (-b_i)^l s^{2l} T_l`, a
power series in `s` with coefficients in `A` (note 122 sec 2), so `G1 = G0 + sum_{j>=2} s^j
F_j`, `F_j` in `A`. The preliminary generator `chi0 = D tau(B)` is in `A[[s]]` with lowest
order `>= 2`; each loop generator `s^j chi_j` has order `>= j >= 2`; the outer bracket
raises the `s`-order, so every `exp({., .})` and its inverse is triangular and preserves
`A[[s]]`. Hence `T_comp`, `Z`, `J = lambda T_comp^{-1} Z/(f m)` lie in `A[[s]]`, and every
order coefficient `J_N` is a finite element of `A`, so Lemma 5 applies to it. The same
triangularity covers the note-126 recursion (`M` is the frequency-zero projection and
`delta^{-1}` is multiplication by `1/(i k sqrt(lambda))` on the nonzero frequencies, well
defined by Lemma 5).

`G1` is even and invariant: every block is a scalar contraction (`V^2`, `|Y + b_i q|`,
`r`, `A = r(u^2+lambda)/2`) and each is even and invariant by Lemmas 1 and 2. The
preliminary generator `chi0 = D tau(B)` is odd (`D` odd, `tau(B)` even) and invariant. The
split loop keeps `M` even and `chi` odd: if `M` is even then `delta M` is odd, so `X` is
odd, `chi` stays odd, and `delta X` is even. If `chi` is odd then `{., chi}` commutes with
`o T` (by (1): `(L_chi F) o T = {F, chi} o T = -{F o T, chi o T} = {F o T, chi} =
L_chi(F o T)`), so `exp({., chi})` does, and `T_comp` commutes with `o T`. Hence `Z` is
even, and `J` is even. The same lines with `o g` in place of `o T` give `J o g = J`. **No
count of derivatives or divisions enters**: only `delta` and division by the constant
`lambda k^2`. This is Lemma R of the reality-parity leaf, now proved from the definitions.

## 5. The swap (the lemma)

**Part 1.** Let `delta F_w = i w F_w`. By Lemma 3, `delta(F_w o T) = -(delta F_w) o T =
-i w (F_w o T)`, so `F_w o T` lies in frequency `-w`. Then `F o T = sum_w (F_w o T)`, a sum
of frequency-`-w` terms; relabelling, the frequency-`v` part of `F o T` is `F_{-v} o T`. If
`F o T = q_F F`, the frequency-`v` part of the left side is `q_F F_v`, and uniqueness
(Lemma 5) gives `F_{-v} o T = q_F F_v`, i.e. `F_{-v}(x) = q_F F_v(T x)`. Checked on the
general T-even element through degree two and all frequencies
(`t_even_element_swaps_its_frequency_parts`) and in the T-odd form
(`a_t_odd_element_anticommutes_with_the_swap`).

**Part 2.** If `F o g = F`, then by Lemma 3 each `F_w o g` lies in frequency `w`; summing
and comparing with the unique expansion of `F` gives `F_w o g = F_w`, i.e. `F_w(g x) =
F_w(x)`. Checked by `a_frequency_preserving_map_keeps_each_frequency_part`.

**Part 3.** `delta` has real coefficients, so it commutes with conjugation:
`delta(conj F) = conj(delta F)`. If `F` is real, `delta(conj F_w) = conj(i w F_w) =
-i w conj F_w`, so `conj F_w` lies in frequency `-w`; comparing the unique expansions of
`F = conj F` gives `conj F_w = F_{-w}`. Checked by
`real_element_conjugates_its_frequency_parts`.

No step uses a count of derivatives or divisions. After the normalisation `lambda = 1` of
note 124 sec 1 the frequencies are integers `w = k`.

## 6. Corollary B, and its exact use

Let `x0` be real with `T x0 = g x0`, `g` in `O(3)`. Apply part 1 at `w`:
`F_{-w}(x0) = F_w(T x0) = F_w(g x0) = F_w(x0)`, using part 2. By part 3,
`F_{-w}(x0) = conj F_w(x0)`, so `F_w(x0)` is real and the pair sums to `2 F_w(x0)`. Checked
by `a_t_even_real_element_doubles_at_a_symmetric_launch` and, on the pair itself, by
`the_residue_pair_doubles_on_sigma`. For a T-odd `F` the same three lines give
`F_{-w}(x0) = -F_w(x0) = conj F_w(x0)`, so `F_w(x0)` is purely imaginary and the pair
cancels.

**Where the lemma stops.** The identification `T x0 = g x0` at a launch on `Sigma` is the
Sigma leaf's Theorem 1 (`Sigma = {T x = g x}`), read and used as the explicit hypothesis.
For a **complex** arc the same corollary holds if the identification is known there; parts 1
and 2 are polynomial identities, so they hold on the arc as soon as it carries a family
`g(t)` in `O(3,C)`, and Lemma 2 covers the complex `g`. That identification is the read
**K2**/**W** of the reality-parity leaf, named downstream.

**By join Id** (note 126 sec 1, "only `+-p` need be followed"; note 181 sec 2) the two
signed Kepler terms of the descent are the frequency `+p` and `-p` parts of `p^j J`.
Corollary B makes them equal and real at a symmetric launch. The single-convention count
**J3** (`n = k`) and the row-independence join **I** are not used.

## 7. The note-126 residue is T-even (new)

The leading shape of the note-126 residue (3), for `1 <= j <= 4`, is

    Res_j = sum_{sigma = +-1} h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j,    v_j = B0^j V,

with `B0 = V . d_Y - K Y/R^3 . d_V` the unit point-mass outer flow (note 126 sec 1), and
`h_sigma = (r - A - sigma i D)/2`, `g_sigma = (q - C - sigma i P)/2` the frequency-`sigma`
oscillators (note 124 sec 1). Each factor is in `A`: the oscillators are polynomials in the
generators, and `v_j` is in `A` because `B0` is `f` times the outer bracket with the
point-mass energy `B` (a computation: `V . d_Y V_i = 0`, `K/R^3 Y . d_V V_i = K Y_i/R^3`, so
`B0 V = -K Y/R^3 = -K e s^4`), the outer bracket preserves `A` (the companion leaf's Lemma
3, on the note-122 table), and `B0` does. So `Res_j` is an element of `A` and has a
frequency expansion.

**Theorem 7.** `Res_j` is T-even, and its two signed columns are its frequency `+p` and
`-p` parts.

*Proof.* The `sigma`-column has frequency `sigma p`: `h_sigma` and `g_sigma` carry frequency
`sigma`, `v_j` and the scalar carry none, and `(p-1) sigma + sigma = sigma p` (checked by
`residue_row_frequency_is_sigma_p`). Under `T`: `T h_sigma = h_{-sigma}`,
`T g_sigma = g_{-sigma}` (the frequency sign flips), the scalar `(sigma i)^(1-j)` is a
constant, and `T v_j = (-1)^(j+1) v_j`. The last parity is computed: `B0(F) o T =
-B0(F o T)` (the same chain rule as Lemma 1, since `B0` is odd in `V`), and `V` is odd, so
`B0^j V` has T-parity `(-1)^(j+1)`. Therefore

    T( sigma-column ) = [ (-1)^(j+1) (sigma i)^(1-j) / ((-sigma) i)^(1-j) ] . (-sigma)-column,

and the bracket is `(-1)^(j+1) (-1)^(1-j) = (-1)^(2j) = 1`. So `T` maps the `sigma`-column
to the `-sigma`-column, i.e. `Res_j` is T-even. Checked for `j = 1..4`, both signs, by
`residue_columns_are_time_reversal_partners` (exact complex-pair arithmetic for the scalar
`(sigma i)^(1-j)` and the parity `(-1)^(j+1)`). QED

**Consequence (carried to the parent).** `Res_j` is a T-even element of `A`, so by the swap
(Lemma, part 1) its `-p` column equals its `+p` column at `T x`; at a symmetric launch the
two columns are **equal**. This is exactly the tie doubling, now at the level of the actual
residue formula. What it meets: the round-2 leaf `r2-g6b-cplus-minus-nonzero-A-a-B1`, in the
**signed-time** convention of note 187 section 2, derives (its (★))

    c_+ - c_-  ≡  -i c (M_p/p) N_1(t^p)        (signed time)

and marks "`c_+ - c_- != 0` at all large selected primes" **false**: it fails at `N_1 = 0`
and at Wieferich primes. On `Sigma` the classification leaf has `N2 = 0` and
`N_1^2 = 1 - n^2 >= mu` (note 186 (2)), so `N_1 != 0`; the vanishing case `N_1 = 0` is the
`{nl = 0, N_1 = 0}` configuration, which that leaf shows is **not** a symmetry of the flow
and so is not on `Sigma`. Thus at every `Sigma` launch and a non-Wieferich prime, (★) gives
`c_+ - c_- != 0`. The exact-finite-model
leaf `r3-k5-tie-exact-finite-model-check` resolves the comparison: under the weight note 127
(1) writes (real-time derivative, no `sigma` inside `B0`) the two conjugate halves **add** on
`Sigma` for every row and order; under the signed-time reading they cancel at odd total
derivative order. So (★) is the signed-time reading, and its nonzero difference is the same
object the exact-finite-model leaf flags in its join **H1** ("real time, no signed
derivative"). **If** the residue term is the frequency part (join **Id**) and the weight is
real-time, the columns are equal and `c_+ - c_- = 0`; that contradicts (★) at a `Sigma`
launch with `N_1 != 0` and a non-Wieferich prime, where (★) is nonzero, so **either**
`Id`/the real-time weight fails **or** (★) belongs to a convention the parent does not use.
Where (★) vanishes (`N_1 = 0`, which is not on `Sigma`, or a Wieferich prime) the two
readings agree and there is no contradiction; the tension bites only in the nonzero case.
This is the precise obstruction the parent must settle, and it is why the leaf is not reported
strictly closed. The parity result itself is convention-free: it is an identity of `Res_j` in
`A` at every state, so it holds whatever weight the parent later applies to the columns.

Note what is **not** claimed: that the doubled number is nonzero (that is the pole
comparison of the Sigma leaf section 6 and of
[r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)), nor the
values of the multipliers `c_sigma`.

## 8. Degenerate launches, `N1 = 0`, Wieferich primes

Parts 1 to 3 are identities of the polynomials, at every state and every frequency; they do
not involve the prime `p`, the order `N`, or a multiplicity `N1`. Section 7's T-evenness is
a parity statement on the letters of `A` and the sign algebra of the scalar `(sigma i)^(1-j)`,
with no reduction and no row count. So the identities hold unchanged:

* at a degenerate launch (`n l -> 0`, `n^2 = l^2` with `N2 = 0`, a low-spin plunge, an exact
  apsis `Y.V = 0`): no launch condition is used, so no launch is discarded;
* when `N1 = 0` or any multiplicity vanishes: a vanishing multiplicity changes nothing;
* over every prime `p`, Wieferich primes included: the identities are over the coefficient
  field in characteristic zero and involve no reduction modulo `p`; the passage of the
  identity to `F_p` is the external leaf
  [h4-k5-tie-doubling-reduces-mod-p](h4-k5-tie-doubling-reduces-mod-p.md), acting on both
  columns alike.

What can fail at such a launch is only the symmetry hypothesis `T x0 = g x0` of Corollary B,
never the swap or the T-evenness of `Res_j`.

## 9. Consequences of both refutations

* **If the clock were T-odd** (`q_J = -1`): Corollary B gives cancellation on `Sigma`,
  `J_{-p} = -J_p`, and the pair sums to `0`, refuting the Sigma merging lemma. No such
  refutation arises: sections 4 and 7 prove `q_J = +1`. Had any step failed to give `+1`,
  the failure would be carried to the Sigma merging claim.
* **If the two columns of the residue differed** (the signed-time reading (★)
  `c_+ - c_- ≡ -i c (M_p/p) N_1(t^p)`, nonzero at a `Sigma` launch `N_1 != 0` and a
  non-Wieferich prime): by section 7 that can happen only if `Res_j` is not the frequency
  part (join **Id** fails) or the parent uses the signed-time weight rather than the
  real-time one. Since `Res_j` is provably T-even, the reversibility route **refutes** the
  radial antisymmetric reading in the real-time convention. Which side the parent uses,
  (★) or Id, is a parent obligation; the lemma fixes the algebra.
* **If the doubled number were zero**: Corollary B still makes the columns equal, but the
  pole comparison carries no information. Whether it is nonzero is the pole comparison's
  business; this leaf supplies the equality, with scalar `2` and never `0` as a *scalar*.

## 10. Sources, joins and residuals

| Source | Status |
| --- | --- |
| Note 122 secs 1 and 2 (change of time, generator and bracket tables, split loop, `J`) | **read** |
| Note 124 sec 1 (`lambda = 1`; `G1 = G0 + f r B + r U`; the preliminary `exp(L_chi0)`; `h_sigma, g_sigma`) | **read** |
| Note 126 secs 1 and 2 (high-order recursion; "only `+-p` need be followed"; residue (3); the four sums `X.v_1, -P.v_2, ...`) | **read** |
| Note 181 sec 2 (the three row functions; "time replaced by `sigma` times time") | **read** |
| `tests/test_b_clock_brackets.py` (the note-122 table against direct differentiation) | **read and run** (1 passed) |
| Companion leaf `h4-k5-tie-clock-t-even-intrinsic` (same parity, proved independently) | **read**; this leaf reproves it and does not depend on it |
| Leaves `r3-k5-tie-reality-parity-principle`, `r3-k5-tie-single-convention-derivation` | **read**; their Theorem A is reproved, their joins `J3`, `I` dropped |
| Leaf `r3-k5-tie-exact-finite-model-check` (the real-time weight H1) | **read**; the resolution of section 7 rests on it |
| Leaf `r2-g6b-cplus-minus-nonzero-A-a-B1` (the signed-time formula (★); it marks universal nonvanishing false, at `N_1 = 0` and Wieferich primes) | **read**; section 7 shows a T-even residue forces equality in the real-time convention |
| Leaf `r3-k5-tie-radial-scalar-frobenius-join` (the radial column in signed time) | **read** |
| Sigma leaf `r2-g6b-sigma-symmetric-set-classification` (identification `Sigma = {T x = g x}`) | **read**; used only as the hypothesis of Corollary B |
| Note 187 secs 1 to 3 (the apsidal family, the two reflected quadratics, the pole comparison) | **read** |
| Note 127 (row sums; the real-time weight note 127 (1)) | **not read**; the weight is taken only as the exact-finite-model leaf reads it, and no row sum is used, which is the point |
| Antisymplectic time reversal, the chain rule, linear algebra of a diagonalisable derivation | textbook; proved in place |

Joins made only by reading, and residuals:

* **Id (downstream, parent; not used to prove the lemma).** The sigma-term of the note-126
  residue is the frequency `+-p` part of `p^j J`. Read from note 126 sec 1 and note 181
  sec 2. It is the step that carries the lemma to the residue; section 7's T-evenness is a
  property of `Res_j` itself, independent of Id.
* **The object (not a claim).** `G1`, `delta`, the normal-form loop, `T_comp`, `Z`,
  `J = lambda T_comp^{-1} Z/(f m)`, and `B0`, `v_j`, `h_sigma`, `g_sigma` are taken as
  defined by notes 122, 124, 126. A definition cannot be false.
* **The Sigma identification (read).** `T x0 = g x0` for `g` in `O(3)` at a launch on
  `Sigma` is the Sigma leaf's Theorem 1; for complex arcs it is the read K2/W. Downstream.
* **The descent to `F_p` (external).** The transfer to the prime field is
  [h4-k5-tie-doubling-reduces-mod-p](h4-k5-tie-doubling-reduces-mod-p.md), itself
  conditional on four reads. Not proved here; it acts on both columns alike.
* **Residual: the row convention.** Whether the round-2 antisymmetric radial scalar is a
  convention artifact (the exact-finite-model's H1) or join Id fails is open in the parent.
  Section 7 states the tension precisely; it does not choose.
* **Residual: the doubled number is nonzero.** The pole comparison; untouched here.
* **Residual: strict closure.** The lemma and Corollary B have no read join of their own,
  but the tie application engages Id and the Sigma identification, and section 7 leaves the
  row-convention tension open, so the node is not closed.

Nothing here rests on a paper that was only quoted. The two sorries of the reality-parity
leaf (`I`) and the two joins it could not remove (`J3`, `I`) do not appear.

## 11. Checks

Program: `three_bodies/leaves/h4-k5-tie-frequency-swap.totum.py`.

    uv run totum three_bodies/leaves/h4-k5-tie-frequency-swap.totum.py
    -> frequency-swap: all sections checked
    -> ok (14 theorems; resting 6 on assumptions)

    uv run totum --sorries three_bodies/leaves/h4-k5-tie-frequency-swap.totum.py
    -> ok (14 theorems; resting 6 on assumptions)   [ --sorries lists nothing ]

    uv run pytest tests/test_b_clock_brackets.py -q   ->   1 passed
    uv run ruff check three_bodies/leaves/h4-k5-tie-frequency-swap.totum.py   ->   All checks passed
    uv run ruff format --check three_bodies/leaves/h4-k5-tie-frequency-swap.totum.py   ->   already formatted

The fourteen theorems: the eleven of the first version (Lemmas 1, 2, 4, 3 on the generators,
the grading, the T-even, single-monomial and T-odd swap checks, reality, O(3)-invariance,
and the doubling at a symmetric launch) plus `the_residue_pair_doubles_on_sigma`,
`residue_row_frequency_is_sigma_p` and `residue_columns_are_time_reversal_partners`. The six
"on assumptions" are the hypotheses of the six statements proved under `given` (T-even,
T-odd, real, invariant, and the two doubling statements), not sorries; `--sorries` lists
nothing. I ran only the one bracket test and the checks on this file; the full suite, ruff
over the tree, and `--sorries` on `general_theorem.totum.py` belong to the final judge. No
float run is used: every check is exact arithmetic on parametric unknowns.
