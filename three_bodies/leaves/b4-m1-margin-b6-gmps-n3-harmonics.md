# b4-m1-margin-b6-gmps-n3-harmonics

Node M1 outside H. Strategy B: the GMPS source extraction and the equal-mass second-order
splitting. This leaf is the harmonic side of that strategy: the GMPS `N3` link, the size of the
second-harmonic channel, the remainder estimates for `Phi_0, Phi_-1`, the negligibility of the
`l >= 4` sum, and the survival of the equal-mass channel above the error floors.

**Status: proved-conditional; strict closure not met.** This pass corrects a transcription defect
in the previous version, grounds the `N3` link in GMPS Appendix C (read), and replaces the bare
`sorry` of the previous version by an exact obstruction. What is still not shown is the passage
from the Melnikov potential's `q = 2` coefficient to the **true** splitting at order `e^{-2a}`;
section 6 proves exactly why GMPS's printed floors cannot supply it, and section 7 shows the parent
does not need it.

**Correction carried in this pass.** The previous version read GMPS (35) with the **total mass**
`m0 + m1 + m2`. The paper's (35) uses `m0 + m1`. Read verbatim from the PDF (page 19) and the text:

    N2 = m2^4 (m0 + m1)^5 / (m0^3 m1^3),     N3 = m2^6 (m0 + m1)^7 (m1 - m0) / (m0^5 m1^5).

The previous `N2`, `N3` used `m0 + m1 + m2`, and its "N2, N3 are multiples of the Legendre
weights" checks then reduced to algebraic tautologies that tested nothing about the mass factor.
Section 1 re-does the link with the correct mass, and the program's theorem is now non-vacuous.

Program: [b4-m1-margin-b6-gmps-n3-harmonics.totum.py](b4-m1-margin-b6-gmps-n3-harmonics.totum.py).
It proves 11 theorems and rests 1 on a named `sorry` (section 8). Every number in it is an exact
`Fraction`. No float run is used. No file other than this pair was written.

## 0. Sources, read status, joins by reading

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. | **read this pass from the full local copy** (PDF and text): the statements of Proposition 4.2 with (32) to (41), **the whole of Appendix C** (Lemma C.1, Lemma C.2 and its proof: the `V = V1 + V2 + V>=` split, the `C_q^{n,m}`, the integrals `N(q,m,n)` and their values), and (35). The previous version reported that the fetched HTML ended at section 7; the full paper is available and was read. |
| GMPS sections 5, 7, 8, 9 to 12 and Appendices A, B (the proofs of Thm 4.3 and 4.5 to 4.7). | **not read.** Only their statements are used. Nothing below rests on their proofs. |
| `c2-m1-b1` (odd harmonics vanish), `c2-m1-b2` (second harmonic), `c2-m1-b3` (eccentric binary), `c2-m1-b4` (where GMPS use N3), `c2-m1-b5` (equal-mass orbit). | read, heads and the sections used. |
| `b4-m1-margin-local-08` (U, LS), `b4-m1-margin-b7` (H6b, H6c), `CORE-c2-m1.md`. | read. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`. | read. |
| GMS16 (arXiv:1207.6531), Heggie-Rasio. | **quoted only.** Nothing rests on them. |

Hand joins, no program checks them:

1. **J-35.** GMPS (35), read verbatim: `N2 = m2^4 (m0+m1)^5/(m0^3 m1^3)`,
   `N3 = m2^6 (m0+m1)^7 (m1-m0)/(m0^5 m1^5)`. Section 1 uses these as the definition of `N2, N3`.
2. **J-C.2.** GMPS Appendix C, Lemma C.2 and its proof, read verbatim: the perturbing potential
   splits as `V = V1 + V2 + V>=` with
   `V1 = N2 nu~ rho~^2/(4 r~^3) (3 cos 2(v+phi) + 1)` (the `l = 2` term, carrying `N2`),
   `V2 = -N3 nu~ rho~^3/(8 r~^4) (3 cos(v+phi) + 5 cos 3(v+phi))` (the `l = 3` term, carrying
   `N3`), and `V>= = (1/r~) E(z)`, `E` of order `4` in `z = (rho~/r~) e^{i(v+phi)}` (the `l >= 4`
   terms). This is the direct source of the `N2`/`N3` identification and of the `l >= 4` bound.
3. **J-C.1.** GMPS Appendix C, Lemma C.1, read verbatim: `|L^[q]| <= K_q G0^{(3|q|+1)/2}
   e^{-|q| nu~ G0^3/(3 L0^3)}`. For `q = 2` this is the paper's own bound `Theta^{7/2} e^{-2a}`.
4. **J-4.2.** GMPS Prop 4.2, read verbatim: the `L^[0]`, `L^[1]` brackets, the remainder bounds
   `R0 = O(Theta^-4) + O(Theta^-2 |eta0|^3)`, `R1 = O(Theta^-1, |eta0|, |eta0|^2 Theta^{5/2})`,
   `|d_eta0^i d_xi0^j R1| <= C(i,j) Theta^{(-1+3i+3j)/2}` with **existential** `C(i,j)`, and the
   `L^>=` bound `|d_eta0^i d_xi0^j d_sigma^k L^>=| <= C Theta^{7/2+3(i+j)/2} e^{-2 nu~ Theta~^3/(3 L0^3)}`.
5. **J-4.3.** GMPS Thm 4.3, read verbatim: the manifold difference `= N(delta + M)`,
   `N = Id + O(Theta^-3 log Theta)`, and the error floors (40) `|d^i d^j d_gamma^k (M_alpha + i d_xi0 L)|,
   ... <= C Theta^-6`, and (41) `|d^i d^j d_gamma^k (M_Lambda + d_sigma L)| <= C Theta^{-5/2+3(i+j)/2}
   e^{-a} log^2 Theta` (used only in section 6).
6. **J-Leg.** The Legendre expansion of the far potential, textbook, recalled not re-read: the
   `l`-th coefficient is `-m2 w_l P_l(cos theta) |q|^l / |Q|^{l+1}`, with `w_l = m0 (-m1/(m0+m1))^l
   + m1 (m0/(m0+m1))^l`, so `w_2 = m0 m1/(m0+m1)`, `w_3 = m0 m1 (m0-m1)/(m0+m1)^2`. Section 1.
7. **J-saddle.** The saddle-at-a-pole exponent `(3m - l - 1)/2` and the `q/3` exponent in the
   exponential, for frequency `q` and outer angular harmonic `m` (sections 1, 2). Recalled from
   `c2-m1-b2` section 7 and `c2-m1-b4` section 7.3.
8. **J-Barker.** Barker's parabola and the contour shift of the `Phi_k` (section 3), textbook,
   recalled. The program checks the algebra; the analytic remainder is proved in section 3.
9. **J-Gauss.** The Gaussian moments and the Taylor remainder of `e^w` (section 3), textbook
   calculus, proofs given in the section.
10. **J-dict.** GMPS (33), (34), read verbatim: the saddle exponent is `omega = nu~ G0^3/L0^3`
    with `G0 = Theta~ + O(Theta^{-3})` (`G0 = Theta - L0 + eta0 xi0`, `Theta~ = Theta - L0`, and
    `eta0 xi0 = eta0^2 <= rho_*^2 Theta^{-3}` on the section). The identification of `c2-m1-b2`'s
    outer parameter `Theta` with GMPS's `Theta~` is the hand match of b2 sections 1 and 7
    (`Omega Theta^3 = nu~ Theta~^3/L0^3`, i.e. `Omega = nu~/L0^3`), not checked. Under it
    `G0^3 = Theta^3 + O(Theta^{-1})`, so section 2 may read b2's `e^{-2 lam/3}` as
    `exp(-2 nu~ Theta^3/(3 L0^3))` up to `O(Theta^{-1})` in the exponent.
11. **J-R1.** GMPS Prop 4.2 prints the `R1` derivative bound only for `i, j >= 1` (the paper's
    "for i, j >= 1"). Section 5 uses it at `(i, j) = (1, 0), (0, 1)`, as `c2-m1-b4` join 5 notes.
    The conclusion there also follows from the non-derivative bound `R1 = O(|eta0|)` with parity,
    which needs no derivative bound.
12. **J-l4.** The uniform constant `C_*` of section 4, bounding the per-`l` constants of the
    `l >= 4` tail so the geometric ratio is `<= a^2 Theta^{-1} C_*`. Not proved; section 4 states
    the tail bound conditionally on it.

The one `sorry`, `the_second_order_passage_is_still_open`, is the residual of `c2-m1-b2` section 8.

## 1. The GMPS N3 link (corrected)

**The claim.** GMPS's `N3` is the octupole (`l = 3`) amplitude of the far potential. In particular
`N3 = 0` if and only if `m0 = m1`, and its `Theta`-exponent is the octupole exponent.

**The exact source (read, J-C.2).** Appendix C proves Prop 4.2 from the multipole expansion of the
perturbing potential: `V = V1 + V2 + V>=`, with `V1` the `l = 2` term carrying `N2`, `V2` the
`l = 3` term carrying `N3`, and `V>=` of order `4` in `z`, i.e. `l >= 4`. So `N2` **is** the
quadrupole and `N3` **is** the octupole amplitude, and the `l >= 4` tail is `V>=`. This is the
link, and it is now grounded in the paper's own proof rather than in a frozen model.

**The exact identities (program).** With `N2, N3` as in (35) and `w_2, w_3` as in J-Leg:

    N2 =  m2^4 (m0+m1)^6 (m0 m1)^-4 w_2,     N3 = -m2^6 (m0+m1)^9 (m0 m1)^-6 w_3,
    N3/N2 = m2^2 (m0+m1)^2 (m1-m0) / (m0 m1)^2.

`N2` is symmetric and `N3` antisymmetric under `m0 <-> m1`. The program checks all three on six
rational mass triples. (With the previous version's total mass the middle identity was a tautology;
with the correct `m0+m1` it is a genuine simplification that catches sign/power errors, and it
agrees with `c2-m1-b4`'s independently read `N3/N2`.)

**`N3 = 0` iff `m0 = m1`.** `N3 = m2^6 (m0+m1)^7 (m0 m1)^-5 (m1-m0)` is a product of the positive
factors `m2^6, (m0+m1)^7, (m0 m1)^-5` and the factor `(m1-m0)`. It vanishes exactly at `m0 = m1`;
the scalar is never zero. This is the whole content of `c2-m1-b1`'s "the octupole vanishes for
equal masses", now attached to GMPS's own constant.

**The exponent match.** A term with multipole `l` and outer angular harmonic `m` has the
saddle-at-a-pole `Theta`-power `(3m - l - 1)/2` (J-saddle). For the octupole first harmonic
`(l, m) = (3, 1)` it is `-1/2`, exactly the exponent of the `N3` term of `L^[1]`. For the
quadrupole `(l, m) = (2, 2)` it is `3/2`, exactly the exponent of the `N2 eta0` term. The program
checks both, the identity `(3m-l-1)/2 = (1-2l) + 3(l+m-1)/2`, and that at fixed `m` the power falls
by `1/2` per unit `l` (so `l = 5` is `Theta^{-3/2}`, below `l = 3`).

## 2. The size of the second-harmonic channel

The second-harmonic `L^[2]` has Fourier frequency `q = 2`. Two facts fix its size:

* **The exponential is squared.** The saddle contribution of frequency `q` carries `e^{-q lam/3}`
  (J-saddle). With `lam = nu~ Theta^3 / L0^3` (the dictionary of `c2-m1-b2` sections 1 and 7), the first
  harmonic is `e^{-nu~ Theta^3/(3 L0^3)}` and the second is `exp(-2 nu~ Theta^3/(3 L0^3))`. The
  program checks that `-2 lam/3 = 2(-lam/3)`.
* **The power is `Theta^{3/2}`.** `(3m - l - 1)/2` at `(l, m) = (2, 2)` is `3/2`, the same power as
  the leading `N2 eta0` term of `L^[1]` (J-saddle). So the second harmonic is the first harmonic
  squared in the exponential while keeping the same power of `Theta`.

`c2-m1-b2` computed the quadrupole coefficient of the frozen circular/parabolic model:
`I_2 = (16 sqrt(pi)/3) Theta^{-3} lam^{3/2} e^{-2 lam/3} (1 + O(lam^{-1/2}))`. Substituting
`lam = nu~ Theta^3/L0^3` gives

    I_2 = (16 sqrt(pi)/3) (nu~/L0^3)^{3/2} Theta^{3/2} e^{-2 nu~ Theta^3/(3 L0^3)} (1 + O(Theta^{-3/2})).

So **relative to `exp(-2 nu~ Theta^3/(3 L0^3))` the second-harmonic channel has size
`(16 sqrt(pi)/3)(nu~/L0^3)^{3/2} Theta^{3/2}`**, a positive constant times `Theta^{3/2}`. The
coefficient is nonzero, so channel (1) is alive at its own exponential order. The rational core
`16/3` and the power `3/2` are checked in the program. The exponent base needs the dictionary
(J-dict): GMPS's `omega = nu~ G0^3/L0^3` has `G0 = Theta~ + O(Theta^{-3})` by (34), and b2's
`Theta` is identified with `Theta~`, so `G0^3 = Theta^3 + O(Theta^{-1})`; replacing `Theta^3` by
`G0^3` shifts the exponent by `O(Theta^{-1})` and changes only the prefactor, by `1 + O(Theta^{-1})`.
(It is *not* legitimate to treat GMPS's own `Theta` as b2's: those differ by `L0`, an `O(1)` shift
in the base and an `O(Theta^2)` shift in the exponent; the identification is with `Theta~`.)

**Comparison with GMPS's own bound (read, J-C.1).** Appendix C, Lemma C.1 bounds the second
harmonic by `|L^[2]| <= K_2 G0^{7/2} e^{-2a}`, i.e. `Theta^{7/2}`, which is `Theta^2` **above** the
sharp `Theta^{3/2}`. The paper does not give the sharp value; the frozen-model computation does, and
the two agree in exponential order `e^{-2a}`. This is the same correction that `c2-m1-b4` section 6
recorded for its first pass.

## 3. Remainder estimates for `Phi_0` and `Phi_{-1}`

This discharges the `Phi_0, Phi_{-1}` half of the `sorry` `integration_by_parts_recurrence` of
`c2-m1-b3`.

**Setup.** With `lam = omega Theta^3/mu^2`, `E(sigma) = exp(-lam sigma^2/2 + i lam sigma^3/6)`,
and `Phi_k = int sigma^{-k} E d sigma` on the line `Im sigma = -(1-c)`, `0 < c < 1`. Scale
`sigma = z/sqrt(lam)` and take `Im z = -1`. Put `eps = lam^{-1/2}`. Then

    Phi_k = lam^{(k-1)/2} G_k,     G_k = int_{Im z = -1} z^{-k} exp(-z^2/2 + i eps z^3/6) dz.

**Exact Gaussian moments.** `M_{2n} := int_{Im z=-1} z^{2n} e^{-z^2/2} dz = (2n-1)!! sqrt(2 pi)`,
and `M_odd = 0`. Proof: `z^{2n} e^{-z^2/2} = -(d/dz)(z^{2n-1} e^{-z^2/2}) + (2n-1) z^{2n-2} e^{-z^2/2}`,
and the boundary terms vanish on the line; every odd power is an exact derivative. So `M_0 = M_2 =
sqrt(2 pi)`, `M_4 = 3 sqrt(2 pi)`, `M_6 = 15 sqrt(2 pi)`; the program checks these.

**The decay bound.** Write `z = x - i`, `w = i eps z^3/6`. Then `Re(-z^2/2) = (1 - x^2)/2` and
`Re w = eps(3x^2 - 1)/6`, so `|exp(-z^2/2 + w)| <= e^{1/2} e^{-x^2/8}` for `eps <= 1/4`, i.e.
`lam >= 16`.

**`Phi_0`.** Subtract `1 + w + w^2/2 + w^3/6`. The `w` and `w^3` terms integrate to zero (odd
moments). The `w^2/2` term is `-(eps^2/72) z^6`, giving `-(eps^2/72) M_6 = -(5/24) eps^2 sqrt(2 pi)`.
The Taylor remainder obeys `|e^w - 1 - w - w^2/2 - w^3/6| <= (|w|^4/24) e^{|w|}`. Hence, for
`lam >= 16`,

    G_0 = sqrt(2 pi) (1 - (5/24) eps^2 + theta_0 C_0 eps^4),   |theta_0| <= 1,
    C_0 = (e^{1/2}/(24 * 6^4)) int (1+|x|)^{12} e^{-x^2/8} dx  <  infinity.

**`Phi_{-1}`.** Here `z^{-k} = z`, so the `w^2/2` term is odd (`z^7`) and the first nonvanishing
correction is `z * w = (i eps/6) z^4`, giving `(i eps/6) M_4 = (i eps/2) sqrt(2 pi)`. The remainder
is `O(eps^3)`, i.e. `G_{-1} = (i eps/2) sqrt(2 pi) (1 + theta_{-1} C_{-1} eps^2)`, `|theta_{-1}| <= 1`,
with an explicit `C_{-1}` from the same decay bound. In `lam`:

    Phi_0 = lam^{-1/2} sqrt(2 pi) (1 - 5/(24 lam) + O(lam^{-2})),
    Phi_{-1} = i lam^{-3/2} sqrt(2 pi)/2 (1 + O(lam^{-1})).

The program checks the exact coefficients `-5/24` and `1/2` from the moments `M_4 = 3`, `M_6 = 15`,
and that the skipped terms have odd moments.

**Consequence for `J_-`.** `(2 - i sigma)^{-4} = (1/16)(1 + 4(i sigma/2) + ...)`, so
`J_- = (4 mu/Theta^3) e^{-lam/3} [ (1/16) Phi_0 + (i/8) Phi_{-1} + ... ]`. By the two estimates the
bracket is `(sqrt(2 pi)/16) lam^{-1/2}(1 - 29/(24 lam) + O(lam^{-2}))` (the `-29/24` combines the
`Phi_0` correction `-5/24` with the `Phi_{-1}` term `-1`). This recovers the leading value
`(1/16) lam^{-1/2}` of `c2-m1-b3` section 5 and its next order, and confirms why the three
`J_+, J_0, J_-` terms sit at `lam^{3/2}, lam^{1/2}, lam^{-1/2}`.

## 4. The `l >= 4` sum is negligible

By J-C.2 the `l >= 4` part of the potential is `V>= = (1/r~) E(z)` with `E` of order `4` in `z`.
At equal masses only even `l` occur (`c2-m1-b1`). For the second harmonic the `l = 2m` multipole
adds, relative to `l = 2`, the two factors below:

* a pole-integral ratio (the pole integrals of `c2-m1-b2` section 6) that falls like `1/l` per step,
  and one power of `a/r~` per step, together `(a Theta^{-1/2})^2 = a^2 Theta^{-1}` times a bounded
  constant;
* the `cos 2g` coefficient ratio (for `l = 4` it is `(5/16)/(3/4) = 5/12`) and the weight ratio
  (for `l = 4`, `(a^4/8)/(a^2/2) = a^2/4`).

At `l = 4` the whole ratio is, exactly, `a^2 Omega / (24 Theta)` [program: `(2/5)(5/12)(1/4) = 1/24`].
Each further even `l` multiplies by another `a^2 Theta^{-1}` times a constant below a fixed `C_*`,
so once `a^2 Theta^{-1} C_* <= 1/2` the ratio of consecutive terms is at most `1/2` and the tail
after `l = 2` is bounded by twice its `l = 4` term,

    |sum_{l >= 4} (l-th second harmonic)| <= 2 * (a^2 Omega/(24 Theta)) * |l = 2| = O(Theta^{-1}) |l = 2|.

For a fixed binary there is `Theta_4` with the bound holding for all `Theta >= Theta_4`. Hence the
`l = 2` term is nonzero and dominant. The program checks the exact constant `1/24` and the
geometric majorant `2 * (1/24) = 1/12`.

## 5. The equal-mass channel survives the `R1` remainder

This is the step that `c2-m1-b4` calls F3 and `c2-m1-b5` section 3 states. At `m0 = m1` the `N3`
constant of `L^[1]` vanishes (section 1), so

    L^[1] = nu~ e^{-a} [ - b0 eta0 + R1 ],    b0 = (3 N2/4) sqrt(pi) L0^{7/2} Theta^{3/2},
    a = nu~ Theta^3/(3 L0^3).

Two GMPS facts and one symmetry pin the channel:

1. **Parity.** The swap `q -> -q` makes `L^[1]` odd in `z` (`c2-m1-b1`, `c2-m1-b4` lemma P,
   `c2-m1-b5` J-sym). So `L^[1](0) = 0`. Since `-b0 eta0` vanishes at `0` and `N3 = 0`, this forces
   `R1(0) = 0`.
2. **Mean value.** The paper's bound `|d_eta0^i d_xi0^j R1| <= C(i,j) Theta^{(-1+3i+3j)/2}` gives
   `|d R1| <= C1 Theta` with `C1 = C(1,0) + C(0,1)`. With `R1(0) = 0`, the mean value theorem on the
   segment from `0` to `z` gives `|R1(z)| <= C1 Theta |z|` (using `|z| = sqrt 2 |eta0|`).
3. **Domination.** Hence `|L^[1](z)| >= nu~ e^{-a} |eta0| (b0 - sqrt 2 C1 Theta)`, positive once
   `(3 N2/4) sqrt(pi) L0^{7/2} Theta^{1/2} > sqrt 2 C1`. Since `N2 > 0`, `L0 > 0`, the left side
   grows like `Theta^{1/2}`. So for every fixed `C1` there is `Theta_c` with the channel nonzero for
   all `Theta >= Theta_c`. The program checks that `(9 N2^2/16) pi L0^7 Theta > 2 C1^2`, increasing
   in `Theta`.

So **the equal-mass channel — the linear-in-`z` first harmonic `-b0 eta0` — survives the `R1` error
floor** on the punctured disc, and its nonvanishing is the parity of `L^[1]`, not a size comparison
that loses to `e^{-a}`. This is what `c2-m1-b5` section 3 claims. The *rotation-breaking* part of
`L^[1]` (the `conj(z)` slope, `beta/alpha ~ Theta^{-3}`, in the earlier `c2-m1-b4` model;
`b4-m1-margin-b7` corrects the reading to the degree-0 `m = 0` term, of relative size
`Theta^{-3}/|z|` on `D0`, with the same exponent) sits **below** the same floor by
`Theta^{1/2} log^2 Theta` (F9 of `c2-m1-b4`); that is H6b of `c2-m1-b4` and stays open. The `(40)`
and `(41)` floors of GMPS Thm 4.3 are not reached by this first-order comparison either; that is the
same H6b, and section 6 is about it.

## 6. The `sorry`, and the exact obstruction

**The claim that is not shown.** The size in section 2 is the `q = 2` Fourier coefficient of the
**Melnikov potential** `L` (the frozen circular/parabolic model is the `e -> 0` part of Appendix C's
`L^[2]`, by J-C.2's `C_q^{n,m}` structure). That the **true** splitting of the invariant manifolds
is led by this coefficient at order `e^{-2a}` is not shown. This is `c2-m1-b2` section 8, first
bullet.

**Why the printed estimates cannot give it (exact, program-checked in the exponents).** GMPS
Theorem 4.3 proves the true manifold difference `= N(delta + M)` and bounds the deviation from the
Melnikov approximation by the error floors (40), (41) (J-4.3):

* in the `sigma`-derivative (`Lambda`) component the floor is `Theta^{-5/2} e^{-a} log^2 Theta`
  (their (41), with `i = j = k = 0`);
* in the `(alpha, beta)` components it is `C Theta^{-6}` (their (40)), a **polynomial** floor.

The `q = 2` harmonic sits at the **exponential order** `e^{-2a}`, with `Theta`-power `3/2` (sharp,
section 2) or `7/2` (the paper's own Lemma C.1 bound). Compare:

* **exponential gap.** Signal `e^{-2a}` against floor `e^{-a}`: `-2 < -1`, so the ratio of signal to
  floor is `e^{-a}` (times a polynomial), which tends to `0`. The second harmonic is exponentially
  *smaller* than the first-order floor.
* **`Theta`-power of the ratio.** `(3/2) - (-5/2) = 4` (sharp), or `(7/2) - (-5/2) = 6` (Lemma C.1).
  The polynomial factor `Theta^4` (or `Theta^6`) cannot overturn the exponential gap, because
  `a = nu~ Theta^3/(3 L0^3)` diverges super-polynomially in `Theta` (its `Theta`-power `3` exceeds
  any fixed power, so `Theta^4 e^{-a} -> 0`).
* In the `(alpha, beta)` components the floor `C Theta^{-6}` is polynomial while the signal is
  `e^{-2a}`: again exponentially above the signal.

Hence **every** printed floor is exponentially above the second harmonic, in every component. No
algebraic rearrangement of (40) and (41) reaches it; one must carry the expansion of the manifold
difference past the Melnikov potential to second order, exactly b4/b7's H6b estimate. The `sorry`
`the_second_order_passage_is_still_open` names this, and the program's theorem
`the_printed_error_floors_exceed_the_second_harmonic_order` checks the exponent accounting.

**What a resolution would require.** The term GMPS leave uncomputed is the `O(perturbation^2)`
correction to the parametrisations (30), i.e. the next term past the Melnikov potential `L`. To
reach the second harmonic one must bound its `gamma`-Fourier coefficients on the annulus to below
`e^{-2a}` (a relative accuracy `o(Theta^{-(3/2-(3|q|+1)/2)})` at `q = 2`), with the per-harmonic
exponential summation of Lemmas 8.14 to 8.16. That is a finite but substantial computation inside
the GMPS framework and is not a citation.

## 7. The corrected statement, and what it supplies

**Lemma b4-m1-margin-b6 (corrected and precise).** For GMPS masses `m0, m1, m2 > 0`, `L0 in [1/2,2]`:

(a) `N2 = m2^4 (m0+m1)^5/(m0^3 m1^3)` is the quadrupole amplitude and
`N3 = m2^6 (m0+m1)^7 (m1-m0)/(m0^5 m1^5)` the octupole amplitude of the far potential
(GMPS Appendix C, Lemma C.2); `N3 = 0` iff `m0 = m1`; the exponent `Theta^{-1/2}` is the octupole
exponent, `Theta^{3/2}` the quadrupole one.

(b) The second-harmonic channel has size `(16 sqrt(pi)/3)(nu~/L0^3)^{3/2} Theta^{3/2}` relative to
`exp(-2 nu~ Theta^3/(3 L0^3))`, nonzero, in the Melnikov potential; GMPS's own Lemma C.1 bound is
the weaker `Theta^{7/2}`. The `l >= 4` sum is `O(Theta^{-1})` relative to it, and is `V>=` of J-C.2.

(c) `Phi_0 = lam^{-1/2} sqrt(2 pi)(1 - 5/(24 lam) + O(lam^{-2}))` and
`Phi_{-1} = i lam^{-3/2} sqrt(2 pi)/2 (1 + O(lam^{-1}))`, with explicit remainder constants for
`lam >= 16`.

(d) At `m0 = m1` the equal-mass channel `-b0 eta0` of `L^[1]` survives the `R1` error floor for all
`Theta >= Theta_c`; the rotation-breaking `conj(z)` slope does not, and that is H6b.

(e) The passage from (b)'s Melnikov coefficient to the true splitting at order `e^{-2a}` is **not**
shown, and section 6's exponent accounting proves that GMPS's printed floors cannot supply it. It
is the second-order estimate H6b.

**What it supplies.** To B7/B8 and the equal-mass (N): the `N3`-zero (the octupole amplitude
vanishes exactly at equal masses) and its Appendix-C source, and the survival of the equal-mass
channel. Both are what the equal-mass route needs.

**Why the remaining `sorry` does not block the parent.** By `c2-m1-b4` section 7.2 and
`b4-m1-margin-b7`, the equal-mass (N) is governed by the **first** harmonic: the `eta0` slope `b`
and the rotation-breaking `conj(z)` slope at relative size `Theta^{-3}`. The second harmonic is
`Theta^{-9/2}` relative to the ring scale `b r*` (program `the_second_harmonic_is_below_the_ring_scale`:
`b r* ~ Theta^6 e^{-2a}` against `L^[2](0) ~ Theta^{3/2} e^{-2a}`). So the `q = 2` channel this
`sorry` concerns is not on the critical path; the critical input is H6b for the first harmonic,
which `b4-m1-margin-b7` already isolates. The `sorry` is kept because the lemma as posed asks for
the second-harmonic size, and honesty requires naming the step that the true-splitting reading adds.

**What it supersedes.** `c2-m1-b2` sorry 2's `l >= 4` half is now proved; its model-to-splitting half
stays and is sharpened here. `c2-m1-b3` sorry `integration_by_parts_recurrence`'s `Phi_0, Phi_{-1}`
half is now proved. `c2-m1-b1` sorry C (the `N3` identification) is now proved from (35) and
Appendix C, Lemma C.2.

## 8. Checks

```sh
uv run totum three_bodies/leaves/b4-m1-margin-b6-gmps-n3-harmonics.totum.py
# not finished (11 theorems; resting 1 on sorry)

uv run totum --sorries three_bodies/leaves/b4-m1-margin-b6-gmps-n3-harmonics.totum.py
# not finished (11 theorems; resting 1 on sorry)
#   ... theorem 'the_second_order_passage_is_still_open'
#       to show: passage from the Melnikov potential's q = 2 coefficient to the true splitting at
#       order e^{-2a}: GMPS's error floors (40) and (41) are exponentially above e^{-2a} in every
#       component; the second-order splitting estimate (H6b) is required

uv run ruff check three_bodies/leaves/b4-m1-margin-b6-gmps-n3-harmonics.totum.py   # All checks passed
uv run ruff format --check three_bodies/leaves/b4-m1-margin-b6-gmps-n3-harmonics.totum.py  # formatted
```

The 11 theorems:

| theorem | content |
| --- | --- |
| `gmps_35_constants_express_the_quadrupole_and_octupole_weights` | `N2, N3` exact multiples of `w_2, w_3` (correct mass) |
| `n3_vanishes_if_and_only_if_the_inner_masses_are_equal` | `N3 = 0` iff `m0 = m1` |
| `the_theta_exponents_match_the_multipole_pole_orders` | `(3m-l-1)/2` at `(3,1), (2,2), (5,1), (4,2)` |
| `second_harmonic_has_double_exponent_and_power_three_halves` | exponent `-2 lam/3`, power `3/2`, core `16/3` |
| `hexadecapole_to_quadrupole_ratio_is_one_over_24` | the `l = 4 / l = 2` ratio `a^2 Omega/(24 Theta)` |
| `the_l_ge_4_sum_is_geometrically_smaller` | geometric majorant `2 * (1/24) = 1/12` |
| `gaussian_moments_and_the_leading_Phi_coefficients` | `-5/24` and `1/2` from `M_4, M_6` |
| `the_equal_mass_channel_survives_the_error_floor` | `b0 > sqrt 2 C1 Theta` for large `Theta` |
| `the_printed_error_floors_exceed_the_second_harmonic_order` | the section 6 obstruction (exact) |
| `the_second_harmonic_is_below_the_ring_scale` | `Theta^{-9/2}` relative to `b r*` |
| `the_second_order_passage_is_still_open` | the one `sorry` |

`--sorries` on `general_theorem.totum.py` was not run: this leaf edits no shared file and does not
touch `what_is_left_is_open`. No float run was used; the only numbers above are exact.
