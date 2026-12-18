# h322. The limit secular equations on the central band (H32)

Status: **proved conditional on three joins made by reading** (J1 to J3).
Given those, every step is shown, by hand or by the program next to this
file. Since 2026-12-18 J3 is not a sorry of its own: it is leaf
[h311](h311-floor-small-eccentricity.md)'s lemma, which rests on note 89
(3) (h311's J1, a named sorry) and on leaf h11. The statement in note 184 sec 2 is right, but it is not note 100 as
written, and it needs one extra hypothesis (unequal inner masses, `delta != 0`).
Section 7 lists what changes.

## Joins made by reading, and sources

No program checks J1 and J2; J3 is leaf h311's lemma since 2026-12-18 (below).

* J1. **Circuit laws with uniform constants.** Laws (a) to (e) of section 2.
  They are read from [note 95](../notes/95-b-forced-pair.md) (5) and (6),
  [note 100](../notes/100-b-polar-alignment.md) (3) and (5), and
  [note 183](../notes/183-b-polar-torque.md) sec 2. In the sources they are
  hand estimates for launch data. Here I use them at an arbitrary circuit of
  a traverse. Their constants come from bounds on smooth functions on a
  compact set of scaled states, so they should not depend on the circuit.
  That is the least supported step. I did not rederive them.
* J2. **A window after every central circuit.** Every circuit of the central
  portion `2d <= t <= 5d` has, after it, secular time `T + 1/(M p)` that
  stays in the wide band `d <= t <= 6d` and in the safe prefix. Source: note
  184 sec 1 (the traverse, the buffer) and note 183 (1) (the action `t`
  changes by `O_d(p^N)` per revolution). Read, not rechecked.
* J3. `|b| <= C d p^2` on the wide band: note 184 sec 1 with note 89 (3).
  Read, not rechecked. Since 2026-12-18 the program calls leaf h311 for
  it, which proves exactly this lemma of note 184 sec 1 from note 89 (3)
  (h311's J1, a named sorry shared with h14 and h12) and h11. **J3'
  (read):** a node of the wide band (`d <= t <= 6d`, `t = (I-1)/p^2`) has
  `x = -rho B/p^2 = t - off` with `|off| <= d/2` for p small (note 184
  sec 1: `off = (E+1/2)/p^2 + O_d(p^2)`, `E + 1/2 = o(p^2)`, as in leaf
  h16), so `x` lies in `[d', 6d']` for `d' = d/2` or `d' = 13d/12`
  (checked); it lies in the safe prefix with a forward window of 7 inner
  units inside it (J2's window); `|E+1/2| <= d' p^2` and `p^4 <= d'/C` for
  p small. So h311's lemma at `d'` gives `|b| <= 60 d' p^2 <= 65 d p^2`.
  **Read without the window J3 is false**
  ([r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md):
  `e = 1/2` at a point of a short safe prefix). Every node used here has
  J2's window.
* H2 (a) to (d), the reading around Step H2, which the program checks since
  2026-12-17 (section 4). (a) The limit of H1 on `[0, T]`, in the frame
  `m = e_3` of Step 3, is a motion of `k' = c k x m` with `c`, `m`, `A` fixed.
  (b) `W = 0` at every moment gives `F Q = 0` and `G P = 0` at every moment,
  by the algebra of Step 3 at each moment. (c) `F`, `G` and
  `r2 = (1 - c^2)|A|^2` of the program are the numbers of Step 3. (d) A
  motion with `t = t0` at every moment is a window of no length, not `T > 0`.

Sources, all read in this repository: notes 89 (statement used through note
184), 95, 100, 183 secs 1 and 2, 184 secs 1 and 2. No outside paper is used.
Nothing here rests on a quoted source. No float run was made. The program
`h322-limit-secular-equations.totum.py` checks the real algebra and the budgets
of the hand proof, Step H2, and since 2026-12-18 the band step of J3 (21
theorems). Its `--sorries` lists J1, J2 and the two hand steps H1 and H3 of
sections 4 and 5, and the two sorries that J3 rests on through h311 (note
89 (3), and the intermediate value theorem under h11).

## 1. What is claimed

Units, `p`, `k = s/|s|`, `m = h/|h|`, `c = k.m`, `A`, `b`, `z = b/p^2` are
those of notes 95 and 183. (The `p` of note 183 and the `p` of note 95 differ
by a factor `1 + O(p)`. That is harmless here.) Fix masses with `delta != 0`,
so `w = 5 delta/4 != 0`. Put

    F(c) = (1 - 5c^2)/4,     G(c) = (11 - 15c^2)/4,
    W    = k x [ F(c) A + (5/2)(k.A)(k - c m) ].

**Theorem.** Let `alpha_-`, `alpha_+` be bounds with `0 < alpha_- <= |A| <=
alpha_+`. Assume J1, J2, J3. Then:

1. (Quantitative secular limit.) There is a modulus `iota(ep)` such that at
   every circuit of the central portion
   `|c| + |k x A| <= ep` as soon as `d <= iota(ep)` and then `p <= p(d)`.
   In words: `c -> 0` and `k` is nearly parallel to the line of `A`,
   uniformly over the starting circuit.
2. (The limit equations.) On every window of fixed secular length, `m` and
   `A` are constant up to `O(p)`, `c` is constant up to `O(p^2)`, and `k`
   follows `k' = c k x m` up to `O(p)`: a rotation about `m` at angular speed
   `-c`. The scaled `b` equation reduces to `W = 0` in the sense of
   Lemma A below: `sup |W| <= C sqrt(sup|z| + p)` on the window.
3. (`c = O(p)`.) There is `M`, independent of `d`, such that `|c| <= M p` at
   every central circuit, for `d` small and `p <= p(d)`.

Item 3 is sharp in order: `c = sigma p + O(p^2)` with `sigma = nu sqrt(K)/(2
gamma) = 1/(2 rho sqrt(K)) != 0` (note 183 sec 2). So `c` is not `o(p)`.

## 2. The circuit laws that are used (J1)

Nodes are the section circuits `j = 0, 1, ...` with secular spacing
`Delta_j` (secular time `tau` of note 95), `c1 p^3 <= Delta_j <= C p^3`.
`D x` is the forward increment of `x` over one circuit divided by `Delta_j`.
`C` is one constant that depends on the masses, `alpha_-`, `alpha_+` and
the compact band. It does not depend on `d`.

* (a) `|Dk - c k x m| <= C p`.
* (b) `|Dc| <= C p^2`.
* (c) `|DA| <= C p`; `|h - h_0| <= C` on the whole window, so `|m_j - m_0| <=
  C p` and `|Dm| <= C p`; `A.m = 0` exactly (since `A.h = -N.h = 0`).
* (d) `Dz = w W + r`, with `|r| <= C(|z| + p)`.
* (e) `|k| = |m| = 1`, `alpha_- <= |A| <= alpha_+`.

Where they come from. (a) is note 95 (6) for `Dk`, which has error `O(p)`;
note 100 (3) has `O(p^3)` and I do **not** use that. (b) is note 95 (6) for
`Dc`, which has `O(p^2)`; note 100 (3) has `O(p^3)` and I do not use that
either. (c) is note 95 (5) and the weak floor. (d) is note 95 (6) for `Dz`.
The terms `2 k x z + c z x n - 5 (z.n) k x n` are bounded by `C|z|`.
Replacing the fixed normal `n = L/|L|` by `m` changes the bracket by `O(p)`,
because `n - m = O(p)`. This is why the error is `C(|z| + p)`.

Note on `n` and `m`. `k.n = (|s| + rho |h| c)/|L| = c + O(p)`, which is the
same order as `c` itself (`c ~ sigma p`). So `c = k.n` and `c = k.m` are not
interchangeable at order `p`. Everything below uses `c = k.m`, as note 183
does. Law (a) in the `m` frame is what note 100 (3) states.

Weaker laws than note 100 are enough. This is a gain: the `O(p^3)` sharpening
of note 100 sec 4 (its octupole and freezing argument) is not needed for
`c = O(p)`. Section 5 uses only (a) and (b) as written.

## 3. Lemma A. Small `z` forces the residual `W` to be small

**Lemma A.** On a window of secular length `T > 0` at a node, put `zeta =
max_j |z_j|` and `eps_1 = C'(zeta + p)`, with `C'` from (d) and `w`. If
`eps_1 < L T^2/2` then `sup_j |W_j| <= max( 4 L Delta, sqrt(8 L eps_1) )`,
where `L` is a Lipschitz constant of `W` in `tau` (below).

*Proof.* Slopes. By (a), (b), (c) the quantities `k, c, A, m` have slopes at
most a constant, so `W`, a smooth function of them on a compact set, is
Lipschitz in `tau` with some constant `L`.

Summing (d) over circuits `j1 <= j < j2`:

    z_{j2} - z_{j1} = w sum_j Delta_j W_j + sum_j Delta_j r_j.

So `|sum_j Delta_j W_j| <= (2 zeta + C (zeta + p) T)/|w| =: eps_1` for **every**
sub-window. (This is where "throughout the interval" of note 100 sec 3 comes
from: the bound holds on every sub-window at once, because `z` is small at
every node and not only at the ends.)

Suppose `mu = |W_{j*}| = sup |W|`. Put `u = W_{j*}/mu` and `lam = min(T,
mu/(2L))`. Take a sub-window of length `lam` inside `[0,T]` that contains
`tau_{j*}`. There `W.u >= mu - L lam >= mu/2`, so

    eps_1 >= |sum Delta_j W_j| >= (mu/2)(lam - Delta).

Case `lam = mu/(2L)`. If `mu > 4 L Delta` then `lam - Delta >= lam/2`, so
`mu^2 <= 8 L eps_1`. Otherwise `mu <= 4 L Delta`. (Program: theorem
`sum_over_a_window_beats_a_lipschitz_residual`.)
Case `lam = T` (that is `mu >= 2 L T`). With `Delta <= T/2` this gives
`eps_1 >= L T^2/2`, which the hypothesis excludes. (Program: theorem
`a_long_subwindow_is_ruled_out`.) QED.

Since `zeta <= C d` by J3 and `Delta = O(p^3)`, Lemma A gives `sup|W| <=
C'' sqrt(d + p)`. This is the exact content of "the scaled `b` equation
reduces to the displayed vector equation": it holds up to an error that goes
to zero with `d` and `p`, and it holds **for each circuit as the start of its
own window**.

## 4. Lemma B. A small residual forces `c` and `k x A` small

**Lemma B.** For every `ep > 0` there are `mu_0 > 0` and `p_0 > 0` such that
any data on a window of length `T` with laws (a) to (e), `p <= p_0` and
`sup |W| <= mu_0` have `|c_0| + |k_0 x A_0| <= ep`.

*Proof by contradiction.* Suppose not. Then there are data sets with
`p_n -> 0`, `sup|W| <= mu_n -> 0`, and `|c_0| + |k_0 x A_0| >= ep`.

Step H1 (hand; named `sorry` in the program). Extend `k_j, c_j, A_j, m_j` to
Lipschitz functions of `tau` on `[0,T]`, by linear interpolation. The
Lipschitz constants are uniform by (a) to (c). By Arzela and Ascoli a
subsequence converges uniformly to `k_inf, c_inf, A_inf, m_inf`. The slopes
of `c, A, m` are `O(p^2), O(p), O(p)`, so `c_inf`, `A_inf`, `m_inf` are
constants. Summing (a) over circuits and passing to the limit (Riemann sums of
a continuous integrand, error `O(p T)`) gives

    k_inf' = c_inf k_inf x m_inf,   |k_inf| = 1,   k_inf.m_inf = c_inf,
    A_inf . m_inf = 0,   alpha_- <= |A_inf| <= alpha_+.

`W_n` converges uniformly to `W_inf`, built from the limits by the same
formula, so `W_inf = 0` on `[0,T]`. Write `c, A, k, m` for the limits.

Step 1: `|c| = 1`. Then `k = c m`, `F = -1`, `W = -c (m x A)`, `|W| = |A| >=
alpha_- > 0`. (Program: `the_pole_case_is_not_a_zero`.) Impossible.

Step 2: `c = 0`. Then `k' = 0` and `W = (1/4) k x A` (the `(k.A)` term has
`k x k = 0`). (Program: `zero_c_leaves_only_k_cross_A`.) So `k x A = 0`. With
`c = 0` this contradicts `|c_0| + |k_0 x A_0| >= ep`, in the limit.

Step 3: `0 < |c| < 1`. Put `l = sqrt(1 - c^2)`, `k = c m + l e`, `g = m x e`,
and `A = a_e e + a_g g`. The program checks the algebra: with `P = l a_e`
and `Q = l a_g` (these are `x a_1 + y a_2` and `x a_2 - y a_1` in the frame
`m = e_3`),

    l^2 W = c [ -F Q (x,y,0) + G P (-y,x,0) ] + l^2 F Q e_3,

with `F = (1-5c^2)/4` and `G = F + (5/2) l^2 = (11-15c^2)/4`. (Program:
`residual_in_the_frame_of_m`, `the_two_multipliers_never_vanish_together`.)
`W = 0` with `c != 0`, `l != 0` gives `F a_g = 0` and `G a_e = 0` on the
whole window. `G - F = (5/2)(1 - c^2) > 0`, so `F` and `G` are not both zero.

Step H2 (shown since 2026-12-17, with the joins H2 (a) to (d)). From
`k' = c k x m` the unit vector `e`
satisfies `e' = -c g` and `g' = c e`. Hence `a_e' = -c a_g` and `a_g' = c
a_e`, so `(a_e, a_g)` turns at angular speed `c` with constant length `|A| >=
alpha_- > 0`. If `F != 0`, `a_g = 0` on an interval forces `a_g' = c a_e = 0`,
so `a_e = 0` and `A = 0`. If `F = 0`, then `G > 0` and `a_e = 0` on an
interval forces `a_g = 0` the same way. Both are impossible.

The program shows it for every `F`, `G` not both zero, with no derivative of a
function that is zero on an interval. In the frame `m = e_3`, `x' = c y`,
`y' = -c x`, so `P' = -c Q` and `Q' = c P`
(`the_limit_spin_turns_about_m_at_the_speed_c`). Let `s` be the angle turned,
`s = c (t - t0)`. If `F Q = 0` and `G P = 0` at every moment, then
`F Q - F P s` and `G P + G Q s` have the rates `c F Q s = 0` and `c G P s = 0`,
so they stay 0 (`lasts`), and `F P s = G Q s = 0`. Then
`s^2 (F^2 + G^2)(P^2 + Q^2) = (F P s)^2 + (G Q s)^2 + s^2 (F Q)^2 + s^2 (G P)^2 = 0`
with `P^2 + Q^2 = l^2 |A|^2 > 0`, so `s = 0` and `c (t - t0) = 0` at every
moment (`joined`), and `t = t0` as `c != 0`. A window of length `T > 0` has no
such motion.

All three steps contradict the assumption. QED.

Corollary (item 1). Lemma A with `zeta <= C d` and Lemma B give `|c| + |k x
A| <= ep` at every circuit with a forward window of length `T`, once `C''
sqrt(d + p) <= mu_0(ep)`. Choose `d` small and then `p` small. Nothing is
required of the circuit but J2. This is the "tested circuit arbitrary"
uniformity. The modulus is not explicit (compactness).

Item 2 is Step H1 together with Lemma A.

## 5. Lemma C. `c = O(p)`

Pick `ep` and `M` below. By item 1, at every central circuit `|c| <=
ep_1` and `|k x A| <= ep_1`, with `ep_1 <= min(alpha_-/10, 1/10)`.

Suppose some central circuit has `|c_0| > M p`. Put `S = 1/|c_0| <= 1/(M p)`
and let `J` be the last circuit with `tau_J <= S`. By J2 the circuits up to
`J` are in the wide band, and `J` is a central circuit again after possibly
shrinking `S` by one circuit; it has its own forward window, so item 1
applies at 0 **and** at `J`.

Estimates over `[0, S]`, from (a) to (c):

* `c`: `|c_j - c_0| <= C p^2 (S + Delta) <= 2 C p^2/|c_0| <= (2C/M^2)|c_0|`,
  since `p <= |c_0|/M`. So `c` changes by a small relative amount.
  (Program: `the_relative_change_of_c_is_small`.) This is the "relative change
  of `c` tends to zero". It needs `D0 c = O(p^2)`, not `O(p^3)`, once `M` is
  large.
* `m`: `|m_j - m_0| <= C p`.
* `A`: `|A_J - A_0| <= C p (S + Delta) <= 2C/M`.

Step H3 (hand; named `sorry`). Let `ktilde` solve `ktilde' = c_0 ktilde x m_0`
from `k_0`. Both `k_j` and `ktilde` obey a rotation law whose right side is
Lipschitz with constant `|c_0|`, and `k_j` differs from it by at most
`|c_0| (2C/M^2 + C p + C/M)` per unit `tau`, where the term `C p` of (a) was
written as `C |c_0|/M`. Gronwall on `S = 1/|c_0|` (the factor is `e`) and the
spacing error `O(p^3 |c_0|)` give

    |k_J - ktilde(tau_J)| <= C_4/M     for p small.

`ktilde` is the rotation of `k_0` about `m_0` through the angle `|c_0| S = 1`
radian. Its horizontal part `k_0 - c_0 m_0` has length `sqrt(1 - c_0^2) >=
0.99` (for `|c_0| <= 0.1`; note `sqrt(0.99) < 0.995`), so the chord is

    |ktilde(S) - k_0| = 2 sin(1/2) sqrt(1 - c_0^2) >= 0.958 * 0.99 > 0.94,
    |ktilde(S) + k_0|^2 = 4 - chord^2 >= 3.

(Program: `the_chord_of_one_radian`. Note: `ktilde` is rotated by the angle `-c_0 S`
about `m_0`; sign does not matter for the chord.) So both `|k_J - k_0|` and
`|k_J + k_0|` are at least `0.94 - C_4/M`. (The second is at least `1.7 -
C_4/M`.)

The alignment of item 1 at 0 and at `J` gives, for unit vectors,
`min_{+-} |k -+ u| <= sqrt(2) |k x u|` (program:
`unit_vector_near_a_line_is_near_a_signed_unit`: `2 - 2t <= 2 x^2` for `t =
|k.u| in [0,1]`, `x^2 = 1 - t^2`). With `u = A/|A|`, `|k x u| <= ep_1/alpha_-`
and `|u_J - u_0| <= 2|A_J - A_0|/alpha_- <= 4C/(M alpha_-)`:

    min_{+-} |k_J -+ k_0| <= 2 sqrt(2) ep_1/alpha_- + 4C/(M alpha_-).

Now take `ep_1 <= min(alpha_-/10, 1/10)` and `M >= 2(4C/alpha_- + C_4)`. The right side
plus `C_4/M` is at most `0.283 + 0.5 < 0.94`. (Program:
`the_budget_of_the_divergence_contradiction`.) That contradicts the lower
bound `0.94 - C_4/M`. Hence `|c_0| <= M p` at every central circuit. `M`
depends on `C`, `C_4` and `alpha_-` only. It does not depend on `d`. QED.

Why a small `c` makes the turn matter. `k` is nearly horizontal (`|c| <=
0.1`), so one radian of rotation about `m_0` moves it by about one radian of
arc. `A` has moved by at most `2C/M`. The alignment lemma holds at both ends.
A unit vector cannot be near the line of `A` at both ends and also have
turned one radian while `A` stood still.

## 6. What the proof needs from each source

* From note 95 (6): `Dk`, `Dc`, `Dz` and (5) for `Dh`, `DA`. Used as read.
* From note 100: the **idea** of sections 3 and 4 (null residual, then the
  one-radian turn). The proof above is a quantitative restatement, not a
  quotation: note 100 takes a convergent subsequence of launch data, and
  needs `b = o(p^2)` along it. Here `b` is only `O(d p^2)`, so the limit is
  taken in `d` too (a diagonal). Lemma A and B make this explicit.
* From note 183 sec 2: only the size of the frame `k, m, c` and `c = sigma p
  + p^2 v + O(p^3)` as a remark (it shows item 3 is sharp). It is not used in
  the proof.
* From note 184 sec 1: the band, J2, J3.

## 7. What changes in the notes

These are corrections or additions to what H32 and H33 import. I edit no
other file; this is a list for the author.

1. **`delta != 0` must be a hypothesis.** The residual is multiplied by `w =
   5 delta/4`. For equal inner masses `w = 0`, the `b` equation gives no
   information and neither item 1 nor item 3 follows from it. Note 184 does
   say "unequal inner masses" at the top, but note 100 does not, and H32
   imports note 100.
2. **Note 100 secs 3 and 4 do not apply as written.** They assume `b = o(p^2)`
   along a sequence, and a recurrent future. In the band `b` is `O(d p^2)`
   and the future is a traverse. The restatement is Lemmas A to C. The
   uniformity over circuits is real, but it rests on J1 and J2, not on
   note 100.
3. **The `O(p^3)` laws of note 100 (3) are not needed** for `c = O(p)`. The
   `O(p)` and `O(p^2)` laws of note 95 (6) are enough, with `M` large. The
   sharper laws may still be needed for H33 (the `D0 phi` and `D0 C` rows).
   I did not check that.
4. **`n` versus `m`.** Note 95 uses the conserved `n = L/|L|`; note 100 sec
   4 and note 183 use `m`. `k.n - k.m = O(p)`, the order of `c`. Anything that
   quotes `c = O(p)` or `c = sigma p` must say which. This lemma is in the `m`
   frame.
5. **Not a bounded window.** Item 3 needs a window of secular length up to
   `1/(M p)`, much longer than the fixed `T` of item 1. J2 asks for it.
   The traverse is long enough (the action drifts `O_d(p^N)` per
   revolution), but this is a hand join.

## 8. What would close it

* J1: restate note 95 (5), (6) and note 100 (3), (5) as one lemma about the
  circuit map on the wide band, with the uniformity constants written. Prove
  it from note 183 (1) (the normal form), since the normal-form error terms
  there are already uniform on the band. This is the weakest join.
* J2 and J3: they are the output of H1 and H21. When those are closed they
  are consequences, not assumptions. J3 is leaf h311's lemma since
  2026-12-18.
* The hand steps H1 and H3 are routine. H1 needs compactness, which totum
  does not have. totum has `gronwall` for one motion, but H3 compares a
  node sequence with a rotation; it is a `sorry` with the argument in this
  file. H2 is shown (section 4).
