# h4-k6-herman-read-11-8-11-9-pair: 11.8/11.9 read term by term, the pair (5, 0.154), and its robustness

Serves the k6-herman core. Program:
[h4-k6-herman-read-11-8-11-9-pair.chem.py](h4-k6-herman-read-11-8-11-9-pair.chem.py)
(31 theorems, none false; **2** named `sorry`). Parent: node H43 (Herman's invariant circle theorem)
of [LEAF_B.md](../../../LEAF_B.md), through the k6-herman core. This leaf writes only its own two files.

**Verdict: proved-conditional.** The chain of Herman, *Sur les courbes invariantes par les
difféomorphismes de l'anneau*, vol. 2, **Asterisque 144** (1986), sections **11.5-11.10** was read here
as page images, not as OCR text, and transcribed verbatim (section 2); every majoration was re-derived
by hand (section 3); the scalar assemblies and the evaluation are machine-checked. At the point the
sibling leaves use, `(x, v) = (0.77, 5)`, `k = (1,1,1)`, `gamma = (3 - sqrt 5)/2`, `r = 1`, the chain
gives `A = 4.31391`, `d2 = 0.239158`, `C2 = 0.153390 < 0.154`, `x / C2 = 5.01989 >= 5`, so the pair
`(c, C2) = (5, 0.154)` **is licensed** by the printed 11.8/11.9, and the threshold `c Gamma^2 = 5/16`
follows. The result is **robust** in the one place the derivation has a choice: a cruder but still
valid bound on `A`'s `Dg` term (an extra factor `f0^2` on its `D^2 psi` part) gives `C2 = 0.153400` and
`x / C2 = 5.01955`, still licensing the pair.

Since the previous pass of this leaf, the following are no longer mere read-joins:

- **join M** (monotone substitution) is now a **complete hand proof** in section 7, including the two
  closures of the chain (`H_y` and `exp`) that are not plain sums, proved by their partial derivatives;
- **join G** (validity of the value at `gamma = (3 - sqrt 5)/2`, `r = 1` for every constant type)
  follows from M by composition — the majorant is nondecreasing in `gamma` and nonincreasing in `r`,
  so the value at `gamma_0`, `r = 1` dominates every constant type (`gamma <= gamma_0`, `r >= 1`);
- **join H** (`h0` below the least fixed point of `H_y`) is proved from the same derivative signs;
- **the four non-definition parts of join In** (the `L2` and `C0` inequalities of 11.8) are now derived
  by hand from Bessel/Cauchy-Schwarz and `zeta(2) = pi^2/6`, `zeta(4) = pi^4/90` (section 3.a).

What remains a read-join is the **transcription** (join R), the **u/k ratio bounds** of 3.8, and the
**Schauder interface** (join P). The program therefore rests on **two** named sorries
(`eleven_point_eight_norm_inputs` for the u/k ratio bounds, `eleven_point_nine_bounds_the_fixed_point`
for P), down from three. Strict closure is `false`: a transcription of a printed paper is a join made
only by reading, so no second agent can turn it into a checked step here.

A **new, sharp fact** (section 6, machine-checked): the pair `(5, 0.154)` holds at `(0.77, 5)` and
**fails at Herman's own printed point `(0.77, 5.04)`** — there the printed chain gives
`C2 = 0.15637 > 0.154` and `x / C2 = 4.924 < 5`. So `(5, 0.154)` is a statement about `(0.77, 5)`,
and `v = 5` is within ~0.15% of the best `v` (float, evidence).

## 1. Sources, and what was read

**Read as page images in this run** (`AST_1986__144__1_0.pdf`, Numdam, 249 pages; book page = PDF page
- 1 here): Asterisque 144 **book pages 181-188** (PDF 182-189) at 200 dpi, plus 500 dpi crops of the
formula blocks. The pages carry: 11.4 remark 5 and 11.5 (`D^2 a`, `Dg`, `D^2 g`) and 11.6
(`D^2 Log a`) on book 182; 11.7 (`D^2 eta`, `B2`, `DB2`, `D^2 B2`) and the inequalities of 11.8 on book
183; `f0`, `y`, `A`, `A'`, `A1`, `A2`, `g` (11.8) on book 184; `J1`, `J2`, `J3`, `J3'`, `J3''`,
`J3'''` (11.8) and the start of 11.9 on book 185; 11.9 steps 1) to 4) (`h0`, `K`, `H`, `b0`, `lambda_-`)
on book 186; 11.9 steps 4) to 7) (`C1` (14) and (15), `d2`, `C2`, `c`) and 11.10 on book 187. Every
formula below was read off those images; the scan's text layer is garbled for formulas. In this pass
every formula of 11.5-11.10 was read again off the scan and matched the transcription line by line, and
the two print defects of section 6 (`J3'` second line, book p. 185; `lambda_-` printed with `x`, book
p. 186) were confirmed on those pages.

For the **inputs** of 11.8 (`cf. 3`, 7.6): the proof of 10.3 and chapters 3 and 7 of VII were read by
the sibling leaves [r3-k6-herman-p-formulas-valid](r3-k6-herman-p-formulas-valid.md) and
[h4-k6-herman-read-9-3-9-6-c1](h4-k6-herman-read-9-3-9-6-c1.md); 3.6, 3.7, 3.8 are quoted here (not
re-read in full). **Not read:** chapters 4-9 in full, 11.11-11.12, 12, 13, V, VI, VIII; Herman,
Publ. IHES 49 (the references [H,II], [H,III.4], [H,IX]).

**Read via the sibling leaves, not re-read here:** the transcription of 11.8/11.9 and the tables A.1-A.4
of [r2-g4-herman-second-source](r2-g4-herman-second-source.md); the constants `u`, `k` and the misprint
list of [r3-k6-herman-p-formulas-valid](r3-k6-herman-p-formulas-valid.md); the pair's use in
[h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md) (join S5).

**Quoted (textbook; no proof opened):** Agmon interpolation, Sobolev embedding on `T`, Cauchy-Schwarz,
Fourier decay, `zeta(2) = pi^2/6`, `zeta(4) = pi^4/90`, `zeta(6) = pi^6/945`, Schauder-Tychonoff,
Poincare. Nothing below rests on a paper seen only quoted.

## 2. The transcription of 11.5-11.10, verbatim

Write `X = x gamma`, `k = (k1,k2,k3)`, `u = (u1,u2,u3) = (1/4, 1/32, 1/192)` (3.8), `t = X/(12 sqrt 5)`,
`q = 1/(4 pi sqrt 3)`, `f0 = e^{||Log Df||_{C0}}`, `s = 16 pi sqrt 3 r`, `r = sin(pi||alpha||)/(2||alpha||)`.

**11.5** (`a = (Df)^{-2} g`, `g = 1 - D psi o f + phi_r o G`, `G(theta) = (theta, psi(theta))`):

    D^2 a = (-2 D^3 f/(Df)^3 + 6 (D^2 f)^2/(Df)^4) g - 4 (D^2 f/(Df)^3) Dg + (1/(Df)^2) D^2 g,
    Dg    = - D^2 psi o f . Df + phi_{theta r} o G + phi_{r r} o G . D psi,
    D^2 g = - D^3 psi o f (Df)^2 + D^2 psi o f D^2 f + phi_{theta theta r} o G + 2 phi_{theta r r} o G D psi
            + phi_{r r r} o G (D psi)^2 + phi_{r r} o G D^2 psi,   Df = 1 + D psi, D^2 f = D^2 psi, D^3 f = D^3 psi.

**11.6**: `Log a = -2 Log Df + Log g`, so `D^2 Log a = -2 D^2 Log Df - D^2 g/g - (Dg)^2/g^2` (the
printed middle sign is `-`; for a norm bound it does not matter).

**11.7**: `eta = (Df)^{-2} B2`, and

    D^2 eta = (-2 D^3 f/(Df)^3 + 6 (D^2 f)^2/(Df)^4) B2 - 4 (D^2 f/(Df)^3) DB2 + (1/(Df)^2) D^2 B2,
    B2    = phi_{theta theta} o G + 2 phi_{theta r} o G D psi + phi_{r r} o G (D psi)^2,
    DB2   = phi_{theta^3} + 3 phi_{theta^2 r} D psi + 3 phi_{theta r^2} (D psi)^2 + phi_{r^3} (D psi)^3
            + 2 phi_{theta r} D^2 psi + 2 phi_{r r} D psi D^2 psi,
    D^2 B2 = phi_{theta^4} + 4 phi_{theta^3 r} D psi + 6 phi_{theta^2 r^2} (D psi)^2 + 4 phi_{theta r^3} (D psi)^3
            + phi_{r^4} (D psi)^4 + 5 phi_{theta^2 r} D^2 psi + 10 phi_{theta r^2} D^2 psi D psi
            + 5 phi_{r^3} D^2 psi (D psi)^2 + 2 phi_{theta r} D^3 psi + 2 phi_{r r} D^3 psi D psi + 2 phi_{r r} (D^2 psi)^2.

**11.8** uses (cf. 3): `||D^3 psi||_{L2} <= X`, `||D^2 psi||_{L2} <= X/(2 pi)`, `||D psi||_{L2} <= X/(2 pi)^2`,
`||D^2 psi||_{C0} <= X/(2 sqrt 3)`, `||D psi||_{C0} <= X/(12 sqrt 5)`, and for `k >= 2`,
`||(D psi)^k||_{L2} <= ||D psi||_{C0}^{k-1}||D psi||_{L2}`, `||D^2 psi o f . D^2 psi||_{L2} <= ||D^2 psi||_{C0}||D^2 psi||_{L2}`,
`||D^3 psi o f (Df)^{1/2}||_{L2} = ||D^3 psi||_{L2}`.

**11.8 outputs** (book pages 184-185), all read verbatim:

    f0 <= (1 - t)^{-1},
    y  = (1/gamma)||D^2 Log Df||_{L2} <= x f0 (1 + X f0 q) =: l_gamma(x) <= c2,
    A  <= 2 f0^3 x (1 + 3 X f0 q) (1 + t + gamma^2 k3 v)
          + 4 f0^2 (x/2pi)( X/(2 sqrt 3) + f0 gamma^2 v (u2 + k2 t) )
          + f0^{1/2} x + f0^2 A1,
      A1 = x^2 gamma /(4 pi sqrt 3) + v gamma A2,   A2 = u1 + (X/(2 pi)^2)(2 u1 + k1 t) + k2 X/(2 pi),
    A' <= 2 y + A1' A2' + A1'^2 A2'^2 gamma/(4 pi sqrt 3),
      A1' = ||1/g||_{C0} <= (1 - X/(12 sqrt 5) - k3 gamma^2 v)^{-1},   A2' = x f0^{3/2} + A1 f0^2,
    J1 = 2 X f0^3 (1 + 3 X f0 q)(u2 + u2 X/(6 sqrt 5) + k2 t^2),
    J2 = 4 (X/(2 pi)) f0^3 (J2' + J2''),
      J2' = u1(1 + 3t + 3t^2) + k1 t^3,   J2'' = 2 u2 X/(2 sqrt 3) + 2 k2 X^2/((2 sqrt 3)(12 sqrt 5)),
    J3 <= f0^2 (J3' + J3'' + J3'''),
      J3' = 1 + 4X/(2 pi)^2 + 6 X^2/((2 pi)^2 (12 sqrt 5)) + 4 X^3/((2 pi)^2 (12 sqrt 5)^2) + X^4/((2 pi)^2 (12 sqrt 5)^3)
            = (3 sqrt 5/pi^2)(1 + X/(12 sqrt 5))^4   [second line is a misprint, section 6],
      J3'' = 5 u1 X/(2 pi) + 10 u1 X^2/(24 pi sqrt 5) + 5 k1 X^3/(2 pi (12 sqrt 5)^2),
      J3''' = 2 u2 X + 2 k2 (X^2/(12 sqrt 5) + X^2/(4 pi sqrt 3)).

**11.9** (book pages 186-187): `H_y(t) = (s - t y)/(s - y(t + t^{5/2}))`, `z = A' H`,
`b0 = e^{||Log b||_{C0}} <= e^{z/s}`, with

    K = ||D Log Dh||_{L2} <= y h0^{3/2} / (8 pi r (1 - h0 y/s))    (10.3 (1)),
    H = h0^{3/2} + h0 K / (2 sqrt 3)                               (7.5),

(`K`, `H` as transcribed in [r3-k6-herman-p-formulas-valid](r3-k6-herman-p-formulas-valid.md), read
there; the program uses these formulas) and

    C1 = 1/(4 pi (1 + lambda_-) r) b0^2 (1 + b0^3 (b0 - 1)) Q      [lambda != 1],
    C1 = 1/(8 pi r) b0^2 (1 + b0 (b0 - 1)) Q                       [lambda = 1],
      Q = z/(8 pi r)( b0 (b0 - 1)/(2 pi) + 1/(2 sqrt 3) ) + 1,
      d2 = ((h0 - 1)/2 + 1/sqrt 3) A H C1,   C2 = C1/(1 - d2) h0^{1/2} H J,   c = inf(x/C2, v).

**11.10**: 1) `v > 0`, `0 < x <= c3`; 2) `X/(6 sqrt 210) < delta`; 3) `X/(12 sqrt 5) + k3 v gamma^2 < 1`;
4) `d2 < 1`. Remark 1 of 11.10: the intersection property gives `lambda = 1` (only at an invariant graph).

## 3. How each majoration of 11.8 follows (hand derivation), and the program checks

Each norm is bounded by the triangle inequality (`||f + g|| <= ||f|| + ||g||`), the product rule
`||fg||_{L2} <= ||f||_{C0} ||g||_{L2}`, and the 11.8 inputs of section 2. The program machine-checks the
scalar *assemblies* (the composition of the sub-bounds into the printed expressions) and the algebraic
identity that turns the `L2 x Linf` split of `A`'s `Dg` term into the printed value, as the sibling
[read-9-3-9-6-c1](h4-k6-herman-read-9-3-9-6-c1.md) does for 9.3-9.6.

### 3.a The 11.8 input inequalities (join In), derived

Let `psi` be the normalised solution (`||phi||_{C4} = 1`), a periodic function of `theta` on `T = R/Z`
with Fourier coefficients `psi_n` and mean `psi_0`; `||.||_{L2}` is the `L2` norm over `T`, and `D = d/d theta`
multiplies the `n`-th coefficient by `2 pi i n`. The first input, `||D^3 psi||_{L2} <= X = x gamma`, is
the **definition** of the ratio Herman bounds (`x = ||D^3 psi||_{L2}/(gamma ||phi||_{C4})`). The other
four follow from it.

**The two `L2` inputs.** For `k = 1, 2`,

    ||D^{3-k} psi||_{L2}^2 = sum_n |2 pi n|^{2(3-k)} |psi_n|^2
                           = sum_n |2 pi n|^{-2k} . |2 pi n|^6 |psi_n|^2
                           <= (2 pi)^{-2k} sum_n |2 pi n|^6 |psi_n|^2 = (2 pi)^{-2k} ||D^3 psi||_{L2}^2,

because `|2 pi n|^{6-2k} <= (2 pi)^{-2k} |2 pi n|^6` for every `|n| >= 1`. Hence
`||D^2 psi||_{L2} <= ||D^3 psi||_{L2}/(2 pi) <= X/(2 pi)` and `||D psi||_{L2} <= X/(2 pi)^2`.

**The two `C0` inputs.** For a mean-zero periodic `h` with coefficients `h_n` (`n != 0`),
`sup|h| <= sum_{n != 0} |h_n|`. Apply this to `h = D^j psi` and split each term
`|2 pi n|^j |psi_n| = |2 pi n|^{j-3} . |2 pi n|^3 |psi_n|` by Cauchy-Schwarz:

    sup|D^j psi| <= sum_{n != 0} |2 pi n|^j |psi_n|
                  <= ( sum_{n != 0} |2 pi n|^{2(j-3)} )^{1/2} ( sum_{n != 0} |2 pi n|^6 |psi_n|^2 )^{1/2}
                  = ( sum_{n != 0} |2 pi n|^{2(j-3)} )^{1/2} ||D^3 psi||_{L2}.

Take `j = 2`: `sum_{n != 0} |2 pi n|^{-2} = 2 zeta(2)/(2 pi)^2 = 2(pi^2/6)/(4 pi^2) = 1/12` and
`sqrt(1/12) = 1/(2 sqrt 3)`, so `sup|D^2 psi| <= ||D^3 psi||_{L2}/(2 sqrt 3) <= X/(2 sqrt 3)`. Take
`j = 1`: `sum_{n != 0} |2 pi n|^{-4} = 2 zeta(4)/(2 pi)^4 = 2(pi^4/90)/(16 pi^4) = 1/720` and
`sqrt(1/720) = 1/(12 sqrt 5)` (because `(12 sqrt 5)^2 = 720`), so
`sup|D psi| <= ||D^3 psi||_{L2}/(12 sqrt 5) <= X/(12 sqrt 5)`. This proves the four inequalities of
11.8's input line. **Still read, not derived:** the derivative-ratio bounds `u = (1/4, 1/32, 1/192)` and
`k = (k1, k2, k3)` of 3.8 and 11.1 (they come from the Green kernel/Favard constants; the sibling
[r3-k6-herman-p-formulas-valid](r3-k6-herman-p-formulas-valid.md) re-derives `u` and is relied on here).
This is the residual of join `In`, named in `eleven_point_eight_norm_inputs`.

### 3.b The outputs, term by term

- **`f0`.** `sup Df <= 1 + t`, `sup 1/Df <= 1/(1 - t)`; `f0 = max(sup Df, sup 1/Df) <= (1 - t)^{-1}`
  (7.1). At the point `f0 = 1.011082`.
- **`y`.** `D^2 Log Df = D^3 f/Df - (D^2 f/Df)^2`. `(1/gamma)||D^3 psi/Df||_{L2} <= (1/gamma) f0 X = x f0`
  and `(1/gamma)||(D^2 psi/Df)^2||_{L2} <= (1/gamma) f0^2 ||D^2 psi||_{C0}||D^2 psi||_{L2}
  <= f0^2 X^2 q/gamma = f0^2 x X q`. So `y <= x f0 + x X f0^2 q = x f0(1 + X f0 q)`. The outer factor is
  `x f0`, the inner `X f0 q`. (A sibling text writes the outer factor as `X f0`; the printed page 184
  and the program have `x f0`.)
- **`A`.** `D^2 a = A_1 g + 2 A_2 Dg + A_3 D^2 g` with `A_1 = D^2((Df)^{-2})`, `A_2 = D((Df)^{-2}) =
  -2 D^2 f (Df)^{-3}`, `A_3 = (Df)^{-2}`. Then
  - `||A_1||_{L2} <= 6 f0^4 ||D^2 psi||_{C0}||D^2 psi||_{L2} + 2 f0^3 ||D^3 psi||_{L2}
    = 2 f0^3 X (1 + 3 X f0 q)`, giving the first term `2 f0^3 x (1+3Xf0q)(1+t+gamma^2 k3 v)` with
    `||g||_{C0} <= 1 + t + gamma^2 k3 v`;
  - `||2 A_2 Dg||_{L2}` — derived in section 4: the printed term
    `4 f0^2 (x/2 pi)( X/(2 sqrt 3) + f0 gamma^2 v (u2 + k2 t) )`, the `f0^2` on `(Df)^{-2}`;
  - `||A_3 D^2 g||_{L2} <= f0^2 ||D^2 g||_{L2}`; the printed splits `(1/gamma)||D^2 g||` into
    `sqrt(f0) x` (from `-D^3 psi o f (Df)^2`) and `A1 = x^2 gamma/(4 pi sqrt 3) + v gamma A2`.
- **`A'`.** `D^2 Log a = -2 D^2 Log Df - D^2 g/g - (Dg)^2/g^2`, so with `A1' = sup 1/g`, `A2' = (1/gamma)||D^2 g||`:
  `2y`, `A1' A2'`, and `(1/gamma)A1'^2 ||(Dg)^2||_{L2} <= A1'^2 A2'^2 gamma/(4 pi sqrt 3)`. The printed line.
- **`J1`.** `||D^2((Df)^{-2})||_{L2} ||B2||_{C0}/||phi||_{C4} = 2 f0^3 X(1 + 3 X f0 q)(u2 + 2 u2 t + k2 t^2)`.
  The printed `u2 + u2 X/(6 sqrt 5) + k2 t^2 = u2 + 2 u2 t + k2 t^2` (`= 2u2 t`).
- **`J2`.** `2 ||D((Df)^{-2})||_{L2} ||DB2||_{C0}/||phi||_{C4} = 2 . (2 f0^3 X/(2 pi)) . (J2' + J2'')`.
- **`J3`.** `||(Df)^{-2}||_{C0} <= f0^2` (`sup(Df)^{-2} <= f0^2`).

## 4. The derivation of `A`'s `Dg` term equals the printed value

The `Dg` piece of `A` is `(1/gamma) 2 ||D((Df)^{-2}) Dg||_{L2}` with `D((Df)^{-2}) = -2 D^2 f (Df)^{-3}`, so

    (1/gamma) 2 ||-2 D^2 f (Df)^{-3} Dg||_{L2} = (4/gamma) || D^2 f (Df)^{-2} (Dg/Df) ||_{L2}.

Bound `sup(Df)^{-2} <= f0^2` and split the remaining `L2` factor one term at a time, `L2 x Linf`:

    ||D^2 f . (Dg/Df)||_{L2} <= ||D^2 f (D^2 psi o f)||_{L2} + ||D^2 f (phi_{theta r} o G)/Df||_{L2}
                                + ||D^2 f (phi_{r r} o G) D psi/Df||_{L2}
    <= ||D^2 psi||_{L2} sup|D^2 psi o f| + ||D^2 psi||_{L2} sup|phi_{theta r}| sup(1/Df)
       + ||D^2 psi||_{L2} sup|phi_{r r}| sup|D psi| sup(1/Df)
    <= (X/(2 pi))(X/(2 sqrt 3)) + (X/(2 pi)) f0 gamma^2 v (u2 + k2 t),

using `||D^2 psi||_{L2} = X/(2 pi)`, `sup|D^2 psi o f| = X/(2 sqrt 3)` (11.5), `sup 1/Df <= f0`,
`sup|phi_{theta r}| <= u2 gamma^2 v`, `sup|phi_{r r}| <= k2 gamma^2 v` (3.8, Favard), and
`sup|D psi| <= t` (11.7). Multiplying by `(4/gamma) f0^2` and `X/gamma = x` gives exactly the printed

    4 f0^2 (x/2 pi)( X/(2 sqrt 3) + f0 gamma^2 v (u2 + k2 t) ).

The identity between the two displayed forms (the denominator-cleared version, in free positive symbols
for `2 pi` and `2 sqrt 3`) is proved by `A_dg_term_equals_its_printed_value`. So the printed `A` is a
valid majoration. The **loose** variant replaces `sup(Df)^{-2} <= f0^2` by `sup(Df)^{-4} <= f0^4` on the
`D^2 psi` part, giving `4 f0^4 (x/2 pi) X/(2 sqrt 3) + 4 f0^2 (x/2 pi) f0 gamma^2 v(u2 + k2 t)`; it is
larger (`f0 >= 1`) and still valid.

## 5. The chain at the lambda-free point, and its robustness

At `k = (1,1,1)`, `gamma = (3 - sqrt 5)/2`, `r = 1`, `x = 0.77`, `v = 5`, the printed `lambda_-`
(using `x`), and the `h0` bound `Z = 1.0094545` (checked: `H_y(Z) = 1.009454443 < Z`, positive
denominator, `Z > 1`). Float values below are **evidence only**; the program proves the inequalities
with exact fractions and bounded `sqrt`, `pi`, `exp`. `f0 = 1.011082`, `t = 0.010961`, `y = 0.789170`.
An independent double-precision replication (a scratch script kept outside this repo) reproduces the
rows to six significant figures.

| quantity | printed `A` | cruder valid `A` (extra `f0^2`) |
|---|---|---|
| `A` | 4.313913 | 4.314862 |
| `A'` | 7.393167 | 7.393167 |
| `b0` | 1.090810 | 1.090810 |
| `C1` | 0.0930489 | 0.0930489 |
| `d2` | 0.239158 | 0.239211 |
| `C2` | **0.153390** | **0.153400** |
| `x / C2` | 5.01989 | 5.01955 |

The program proves `the_printed_A_at_the_lambda_free_point_licenses_the_pair` and
`the_loose_A_at_the_point_still_licenses_the_pair`: at the point the side conditions of 11.10 hold,
`C2 < 0.154` and `x / C2 >= 5`. Then `the_pair_c_5_c2_0_154` (from `x/C2 >= 5`, `v >= 5`:
`c = inf(x/C2, v) >= 5`) and `threshold_5_gamma_squared_is_5_16` (`5 (1/4)^2 = 5/16`) close the pair.

**Sensitivity (evidence).** Scaling `A` by ~2% inflates `C2` past `0.154`, so the pair is tight but the
`f0`-power ambiguity (~0.02% in `A`) is far inside the margin. The margin is `0.154 - 0.153390 =
6.1e-4` on `C2` and `5.01989 - 5 = 1.99e-2` on `x/C2`; under the loose `A`, `6.0e-4` and `1.955e-2`.

## 6. The print defects, and the `v`-sharpness of the pair (re-read here)

1. **`J3'` second line (book page 185).** `= (3 sqrt 5/pi^2)(1 + X/(12 sqrt 5))^4`; the order `>= 1`
   coefficients agree, but the constant terms are `1` and `3 sqrt 5/pi^2 = 0.682 < 1`, so the second line
   is smaller than the first and is not an upper bound. The first line is used. **Checked**
   (`printed_j3_prime_identity_is_not_an_upper_bound`).
2. **`lambda_-` (book page 186).** Printed `1 - x/(12 sqrt 5) - k3 v gamma^2`, while the derivation on
   book page 179 (`|D psi| <= x gamma/(12 sqrt 5)`) gives the larger `1 - x gamma/(12 sqrt 5) - k3 v
   gamma^2`. The printed (smaller) line is the safe one; the pair uses it. **Checked**
   (`printed_lambda_minus_is_the_x_not_the_x_gamma_one`).
3. **11.4 remark 5 (book page 182)** says `c` is decreasing in `gamma` and `r` and increasing in `k_i`.
   Page 180 and the tables say otherwise for `r` and `k` (join G). Recorded, not used.
4. **The pair is `v`-sharp.** The chain of 11.8/11.9 is nondecreasing in `v` (section 7), so the pair
   `(5, 0.154)` is a statement about the point `(0.77, 5)`, **not** about Herman's own printed A.4 point
   `(0.77, 5.04)`. At `(0.77, 5.04)` the printed chain gives `A = 4.328404`, `A' = 7.560648`,
   `b0 = 1.092960`, `C1 = 0.0943413`, `d2 = 0.243295`, `C2 = 0.156370 > 0.154`, `x/C2 = 4.924 < 5`
   — both halves of the pair fail. Machine-checked:
   `the_pair_is_licensed_at_x_0_77_v_5_and_not_at_herman_own_v_5_04`. A float one-dimensional scan over
   `v` at `x = 0.77` puts the crossing `x/C2 = v` at `v ~ 5.007`, so `v = 5` is within ~0.15% of the
   best `v`, and `max_v min(x/C2, v) ~ 5.007`. This reconciles the sibling
   [r2-g4-herman-second-source](r2-g4-herman-second-source.md), whose A.4 row reports `c ~ 5.02` with
   `C2 ~ 0.1535` using `lambda_-` with `x gamma`; with the printed `lambda_-` (using `x`) at `v = 5.04`
   the same row is `C2 = 0.1564`, `x/C2 = 4.92`.

## 7. Monotone substitution M (complete hand proof)

Every sub-bound of 11.8/11.9 is a composition of `+`, `*`, `1/x` (`x > 0`), `sqrt`, `exp` and positive
powers. Each is nondecreasing in each argument on the positive orthant, so each printed quantity is
nondecreasing in each input that appears with a nonnegative coefficient and a nonnegative exponent. The
inputs are `f0, x, X = x gamma, gamma, v, r, k = (k1,k2,k3), u = (u1,u2,u3)`, all `> 0` (`k, u >= 0`).

**Positivity of denominators (the domain).** On the domain of 11.10 every denominator that occurs is
positive: `1 - t > 0` (11.10-3 forces `t < 1`, so `f0` finite), `lambda_- = 1 - t - k3 gamma^2 v > 0`
(`A1'` finite; the printed `lambda_-` is positive at the point), `1 - h0 y/s > 0` (`K` finite),
`1 - d2 > 0` (11.10-4), `s - y(t + t^{5/2}) > 0` (`H_y` finite). A reciprocal is *decreasing* in its
denominator, so a bound `1/g` grows when `g > 0` shrinks. The only two denominators that actually close a
loop of the chain (they contain a quantity the chain produces next) are `H_y`'s and `z/s`; both are
handled by their derivatives below, and both numerator and denominator move the right way.

**(a) `H_y` grows with `y`, falls with `r`.** `H_y(t) = (s - t y)/(s - y(t + t^{5/2}))`, `s = 16 pi sqrt 3 r`.
Differentiating on `s - y(t + t^{5/2}) > 0`:

    d H_y / d y = [(-t)(s - y(t + t^{5/2})) - (s - t y)(-(t + t^{5/2}))] / (s - y(t + t^{5/2}))^2
                = s t^{5/2} / (s - y(t + t^{5/2}))^2  > 0,
    d H_y / d s = [(s - y(t + t^{5/2})) - (s - t y)] / (s - y(t + t^{5/2}))^2
                = - y t^{5/2} / (s - y(t + t^{5/2}))^2  < 0.

Hence `H_y` increases with `y` and decreases with `s`, i.e. with `r`. Herman 10.5 gives
`h0 <= ` the least fixed point of `H_y` above `1`; a nondecreasing map of a parameter has a least fixed
point that is nondecreasing in that parameter, so this `h0` bound grows with `y` and falls with `r`. In
particular, for `r >= 1` the `h0` bound is largest at `r = 1`.

**(b) `z / s` and `exp`.** `z = A' H`, `b0 = e^{z/s}`. `exp` is increasing, so `b0` grows with `z/s`;
with `s` fixed, `b0` grows with `z`; since `z = A' H` grows with `A'` and `H`, `b0` grows with each
input of `z`. As `r` grows, `s` grows and `z` falls (see `C1`/`K` below), so `z/s` and `b0` fall with
`r`. This is the exp step; it is not encoded because chemlean refuses `exp` of an unknown
(`cannot take exp of b: it is not an exact number or quantity` — a probe confirmed this).

**The printed expressions, term by term** (each a sum of terms `coeff * (positive factor)^m`, `coeff > 0`
`theta`-independent). Direction of monotonicity in `f0, x, gamma, v, k, u` is as marked; "↑" abbreviates
"nondecreasing in", "↓" "nonincreasing in":

- `t = x gamma/(12 sqrt 5)`: ↑ x, gamma. `f0 = (1 - t)^{-1}`: ↑ t, hence ↑ x, gamma.
  `y = x f0 (1 + X f0 q)`: ↑ x (outer `x`, inner `X`), ↑ gamma (via `X`, `f0`), ↑ f0.
- `A2 = u1 + (X/(2 pi)^2)(2 u1 + k1 t) + k2 X/(2 pi)`: ↑ gamma, x, k1, k2, u1.
  `A1 = x^2 gamma/(4 pi sqrt 3) + v gamma A2`: ↑ x, gamma, v, k.
  `A1' = (1 - t - k3 gamma^2 v)^{-1}`: ↑ x, gamma, v, k3 (denominator ↓).
  `A2' = x f0^{3/2} + A1 f0^2`: ↑ x, gamma, v, k, f0.
- `A = T1 + T2 + sqrt(f0) x + f0^2 A1`, with
  `T1 = 2 f0^3 x (1 + 3 X f0 q)(1 + t + gamma^2 k3 v)` ↑ f0, x, gamma, v, k3;
  `T2 = 4 f0^2 (x/2 pi)(X/(2 sqrt 3) + f0 gamma^2 v (u2 + k2 t))` ↑ f0, x, gamma, v, u2, k2;
  `sqrt(f0) x` ↑ f0, x; `f0^2 A1` ↑ f0, x, gamma, v, k. So **A ↑ f0, x, gamma, v, k** (and ↑ u2 via T2).
- `A' = 2 y + A1' A2' + A1'^2 A2'^2 gamma/(4 pi sqrt 3)`: each of the three terms ↑ in its arguments,
  so **A' ↑ y, x, gamma, v, k, f0**.
- `J = J1 + J2 + f0^2 (J3a + J3b + J3c)`, `J1 = 2 X f0^3 (1 + 3 X f0 q)(u2 + u2 X/(6 sqrt 5) + k2 t^2)`,
  `J2 = 4 (X/2 pi) f0^3 (J2' + J2'')`, `J3a,b,c` the printed polynomials in `X` with nonnegative
  coefficients and the nonnegative `k, u` factors; each term ↑ f0, x, gamma, k, u. So **J ↑ f0, x, gamma, k, u**.
- `K = y h0^{3/2}/(8 pi r (1 - h0 y/s))`: numerator ↑ y, h0; for fixed `y`, ↑ h0 (denominator ↓); but
  `8 pi r` ↑ and `1 - h0 y/s` ↑ as `r` ↑ (since `s` ↑), so **K ↓ r`. `H = h0^{3/2} + h0 K/(2 sqrt 3)`:
  ↑ h0, K. `z = A' H`: ↑ A', H. `b0 = e^{z/s}`: ↑ z, ↓ r (from (b)).
- `Q = z/(8 pi r)(b0 (b0 - 1)/(2 pi) + 1/(2 sqrt 3)) + 1` (with `b0 >= 1` at the point so `b0 - 1 >= 0`):
  ↑ z, b0; ↓ r.
- `C1 = 1/(4 pi (1 + lambda_-) r) b0^2 (1 + b0^3 (b0 - 1)) Q`: `(1 + lambda_-)^{-1}` ↑ x, gamma, v, k3;
  `b0` ↑; `Q` ↑; `1/r` ↓ r. So **C1 ↑ x, gamma, v, k, f0, ↓ r**.
- `d2 = ((h0 - 1)/2 + 1/sqrt 3) A H C1` (bracket `>= 0` for `h0 >= 1`): **d2 ↑ A, H, C1** (↑ x, gamma, v, k, f0), ↓ r.
- `C2 = C1/(1 - d2) . sqrt(h0) . H . J`: `1/(1 - d2)` ↑ as `d2` ↑ (on `d2 < 1`); `C1, H, J` ↑. So
  **C2 ↑ x, gamma, v, k, f0, ↓ r**.

**Composition, join M and join G.** Because every printed upper bound is nondecreasing in every input
(interior of the domain), the whole chain is a monotone substitution: `C2(x, gamma, v, r, k)` computed
at one tuple dominates `C2` at every tuple with `gamma' <= gamma`, `r' >= r` and the other inputs held
fixed; likewise `d2`. The domain is nested in the right way: if 11.10 holds at `(gamma, r)` then for
`gamma' <= gamma` (with `x, v, k` fixed) `t' <= t`, `k3 v gamma'^2 <= k3 v gamma^2`, `d2' <= d2 < 1`,
`lambda_-' >= lambda_- > 0`, so 11.10-2), -3), -4) and every positivity still hold. Hence evaluating at
`gamma_0 = (3 - sqrt 5)/2`, `r = 1` (the largest `gamma`, smallest `r`) bounds every number of constant
type (`gamma <= (3 - sqrt 5)/2`, `r >= 1`). This proves **join M and join G**, given the point value of
section 5. This is the hand proof that the program's numeric theorems do not encode; the program checks
the sum/product/reciprocal/sqrt steps that are expressible and the growths listed in section 8.

**`v` is not monotone (why the point is chosen).** The composition gives no direction in `v` for the
ratio `x/C2`: both `x` and `C2` rise with `v`, and a float scan shows `C2` rising then falling in `v`, so
`c = min(x/C2, v)` is maximised near the crossing `v ~ 5.007` (section 6). The leaf takes `v = 5`, inside
the pair.

**Obstruction (why `A`'s per-variable growth is hand-only).** chemlean's prover cannot expand the printed
`A` in feasible time: a probe pinning the monotonicity of `A` in `f0` alone did not finish in 110 s,
because of the nested divisions by the unknowns `2 pi`, `2 sqrt 3`, `12 sqrt 5` and the `sqrt(f0)`. So the
per-variable growth of `A, A', J` is the hand argument above and is not an encoded theorem. This is a
prover limitation, not a gap in the argument.

## 8. Joins made by reading (no program checks these)

- **R** — the transcription of 11.5-11.10 from the page images (section 2). A transcription is a join
  made only by reading; no program can check it.
- **In** — the inputs of 11.8. The four `L2`/`C0` inequalities are now **derived by hand** (section 3.a);
  what remains read is the `u`/`k` ratio bounds of 3.8 (via the sibling r3 leaf). Named
  `eleven_point_eight_norm_inputs`.
- **P** — that the chain 11.9 bounds `||D^3 psi||_{L2}/(gamma||phi||_{C4})` for the Schauder fixed point
  of 10.3, via 10.3, 10.6, 9.4, 9.6. Read, not re-derived. Named
  `eleven_point_nine_bounds_the_fixed_point`. This is the interface to the sibling leaves
  read-9-3-9-6-c1, read-10-3-conjugacy, read-publ-ihes-ix-ii.
- **M** — monotone substitution: **hand-proved in section 7** (composition + the `H_y` and `exp`
  derivatives). No longer a read-join.
- **G** — validity at `gamma_0`, `r = 1` for every constant type: **hand-proved in section 7** from M
  (the majorant ↑ gamma, ↓ r, and the domain is nested).
- **H** — `h0` below the least fixed point of `H_y`: **hand-proved in section 7(a)** from
  `d H_y/d y > 0`, `d H_y/d s < 0`; the fixed-point-below-`Z` test is machine-checked at the point.

## 9. Consequences for the parent, and what is NOT claimed

- The sibling [h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md) gets `(5, 0.154)`
  and the threshold `5 Gamma^2 = 5/16` from this leaf through its join S5. This leaf supports that: at the
  point the pair holds with margin `6.1e-4` on `C2` and `1.99e-2` on `x / C2`, and under the cruder valid
  `A` still with `6.0e-4`. The margin is thin, so a later change to a shared input (a norm of 3.3-3.8, or
  `Z`) could flip it; the point and the two variants are recorded so that such a change is caught.
- The pair is licensed at `(0.77, 5)` for **every** constant type, because the majorant is ↑ in `gamma`
  and ↓ in `r` (section 7), so the value at `gamma_0, r = 1` dominates. It is **not** licensed at Herman's
  own `v_0 = 5.04` (section 6.4).
- **Not claimed.** No statement that the printed `A`'s `f0` power needs correcting (section 4 shows it is
  right under the `L2 x Linf` split). No proof of the `u`/`k` ratio bounds or of the Schauder interface
  (join P). No uniqueness. No formula (15), no A.2 row, no intersection property. The `(5, 0.154)` and
  `5/16` are conditional on join R (transcription), the `u`/`k` bounds of join In, join P, and the two
  named sorries.
- **Strict closure is `false`** (`strict_closed = false`): join R (a transcription) is a step made only
  by reading, and the two sorries remain.

## 10. Program checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-read-11-8-11-9-pair.chem.py
    -> not finished (31 theorems; resting 2 on sorry, 23 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-read-11-8-11-9-pair.chem.py
    -> lists exactly the two sorries: eleven_point_eight_norm_inputs,
       eleven_point_nine_bounds_the_fixed_point.

No `sorry` was replaced by finitely many cases; each names the step it stands for. No float run is used as
proof. The independent replication is a scratch script kept outside this repo. `--sorries` was not run on
`general_theorem.chem.py`; no other file was edited; ruff and the full test suite were not run (the task
assigns those to the final judge).
