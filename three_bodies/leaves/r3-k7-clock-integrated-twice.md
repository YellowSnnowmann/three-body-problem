# r3-k7-clock-integrated-twice: the clock integrated twice

Status: **proved-conditional**. Every step is shown by hand below. The program checks the scalar
steps; two calculus steps stay named sorries in the program (they are textbook, shown here by hand).
The statement is true as posed. Nothing was false or ill-posed.

## Joins by reading, and sources

* Hand join H1: Fubini for a continuous integrand on a triangle. Textbook; quoted, not looked up.
  Here it is replaced by a direct proof (section 2), so nothing rests on the quoted theorem.
* Hand join H2: `int_0^T (1 - cos u) du = T - sin T` and `T - sin T <= 2 pi` on `[0, 2 pi]`
  (section 3). Elementary calculus, shown by hand.
* Hand join H3: `pi < 3.1416` for the last numeric line. Classical, quoted.
* Source read: `r2-g6a-clock-lemma.md` section 5 (read). It gives the same claim and the same
  sketch. Nothing outside the repo was read.
* Not proved here: that `delta` is the Duhamel integral (sibling `sorry_duhamel`), and the bound
  `|f| <= 39.2 lambda`. This leaf takes `f` continuous on `[0, T]` as given.

## Statement

Let `f` be continuous on `[0, T]` and `delta(tau) = int_0^tau f(z) sin(tau - z) dz`. Then

    int_0^T delta(tau) dtau = int_0^T f(z) (1 - cos(T - z)) dz.

Consequence: if `|f| <= M` on `[0, T]` and `0 <= T <= 2 pi`, then
`|int_0^T delta| <= M (T - sin T) <= 2 pi M`.

## 1. A proof with no Fubini

Define `G(T) = int_0^T f(z) (1 - cos(T - z)) dz` and `D(T) = int_0^T delta(tau) dtau`.
`delta` is continuous (it is `g` of the Duhamel check; by Leibniz it is even C^1), so `D` is C^1
with `D' = delta`, and `D(0) = 0`.

Differentiate `G` by the Leibniz rule (the kernel `f(z)(1 - cos(T - z))` is continuous in
`(z, T)` and has continuous `T`-derivative `f(z) sin(T - z)`):

    G'(T) = f(T) (1 - cos 0) + int_0^T f(z) sin(T - z) dz = 0 + delta(T).

Also `G(0) = 0`. So `G` and `D` have the same derivative on `[0, T]` and the same value at 0.
Hence `G = D` (the difference has zero derivative and is 0 at 0). **Hand (H1 replaced).**

## 2. The Fubini route, for the record

On the triangle `0 <= z <= tau <= T` the integrand `f(z) sin(tau - z)` is continuous, hence
bounded and integrable. Fubini swaps the order:

    int_0^T int_0^tau f(z) sin(tau - z) dz dtau = int_0^T f(z) (int_z^T sin(tau - z) dtau) dz.

The inner integral is `[-cos(tau - z)]_{tau=z}^{tau=T} = -cos(T - z) + cos 0 = 1 - cos(T - z)`.
This is the same identity. Section 1 does not need it. (Program: sorry `sorry_fubini_triangle`
names this route; the identity itself is shown by section 1.)

## 3. The consequence

Let `|f| <= M` on `[0, T]` with `M = sup |f|` (finite, `f` is continuous on a compact set).
The kernel `K(z) = 1 - cos(T - z)` is `>= 0` (the program checks `1 - c >= 0` from `c <= 1`). So

    -M K(z) <= f(z) K(z) <= M K(z),

and integrating over `[0, T]` (monotone, since all three are continuous):

    |int_0^T f K| <= M int_0^T K.

Substituting `u = T - z`: `int_0^T (1 - cos(T - z)) dz = int_0^T (1 - cos u) du = T - sin T`.

For `T <= 2 pi`: let `g(T) = T - sin T`. Then `g' = 1 - cos T >= 0`, so `g` is non-decreasing,
and `g(2 pi) = 2 pi`. Hence `0 <= g(T) <= 2 pi` on `[0, 2 pi]` (and `g(0) = 0`).
**Hand.** (Program: sorry `sorry_kernel_integral_over_a_turn`; the chain
`|I| <= M (T - sin T)`, `T - sin T <= 2 pi` gives `|I| <= 2 pi M` is checked in
`sup_times_kernel_integral_bound`.)

No sign condition on `f` is used. Only `|f| <= M` and the sign of the kernel.

## 4. Use downstream (time bound)

With `M = 39.2 lambda`, the bound is `2 pi * 39.2 lambda`. Then the time estimate
`2 pi (1 + 39.2 lambda) < 7` holds for `0 <= lambda <= 1/1000` and `pi < 3.1416`: at the
endpoint it is `6.2832 * 1.0392 = 6.5295...`. Program: `time_bound_is_below_7`, which uses H3.
How `t(tau)` is related to `tau + int delta` is the consumer's (`k7-clock`) step, not shown here.

## What is checked, by hand, open

* **Checked by program (no sorry):** kernel sign from `cos <= 1`; `|I| <= M K, K <= 2 pi`
  gives `|I| <= 2 pi M`; `2 pi (1 + 39.2 lambda) < 7`.
* **By hand:** the identity (section 1, no Fubini needed; section 2 gives the Fubini form);
  integral monotonicity; `int (1 - cos) = T - sin T` and `T - sin T <= 2 pi`.
* **Program sorries (2):** `sorry_fubini_triangle`, `sorry_kernel_integral_over_a_turn`.
* **Open:** nothing in this leaf. Chemlean has no integrals, so the calculus stays by hand.

## Reproduce

`uv run chemlean three_bodies/leaves/r3-k7-clock-integrated-twice.chem.py` (5 theorems, 2 on
sorry, 3 on assumptions); add `--sorries` to list the two. Not run: the full suite, ruff.
