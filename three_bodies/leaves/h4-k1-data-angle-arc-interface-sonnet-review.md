# Independent review (sonnet): `h4-k1-data-angle-arc-interface`

Status: **gap; not strictly closed.** This is a fresh independent read of the current
proof chain, not a proof. It replaces a stopped Opus review and uses Sonnet only.
The reviewer read the `.md`, the `.chem.py`, the earlier issue list
`h4-k1-data-angle-arc-interface-review.md`, the chemlean language spec
`/home/ubuntu/work/chemlean/docs/specs/language.md`, and `H-ROUND3.md` for context.
No outside paper was used. No float run is relied on; all numbers below are exact
fractions or are flagged as approximate.

## What was reviewed, and the hash

Reviewed, then re-read (hashes re-taken immediately before this verdict; unchanged):

```
e3fcd35b5b69d886dcc5406d9f516aa5dd68b25c   (HEAD, branch h-polar-leaves)
sha256 h4-k1-data-angle-arc-interface.md         0cbf7c7e6daca7c1fc609e4c14fd2f0a82dd07433c853cee5b4db98c1bea7b40
sha256 h4-k1-data-angle-arc-interface.chem.py    63a20f3693ae0d49a1d19fea1f5a0d1d5a47c5ecfdadee30ca8c47e6abc13a1e
sha256 h4-k1-data-angle-arc-interface-review.md  f6e95e20d0769921f7668c7cd78a0784a3e33c576861fecb01046bb59ee00ca3
```

The two proof files are untracked (`??`) in this worktree, so the hashes above, not a
commit, pin the reviewed text. If the workflow edits the proof after this file was
written, the hashes go stale and this verdict must be re-taken.

## Checks run

From `worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
  -> "Lambda band and all smallness conditions: checked"
     forward  C_F*sigma_F = 1/100
     inverse  C_I*sigma_I = 1/288,  c2*C_I*sigma_I = 1/192
     ok (7 theorems)
uv run chemlean --sorries three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py
  -> ok (7 theorems), no sorry listed
uv run ruff check    three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py  -> All checks passed
uv run ruff format --check three_bodies/leaves/h4-k1-data-angle-arc-interface.chem.py -> already formatted
uv run ruff check three_bodies/  -> 8822 pre-existing errors repo-wide (not from this file)
```

```sh
uv run chemlean --sorries three_bodies/general_theorem.chem.py
  -> not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
     line 328: theorem 'what_is_left_is_open'  (open: ... the three stay within some size ...)
```

The parent general theorem is not finished: it carries one named `sorry`
(`what_is_left_is_open`, line 328) and 9 theorems rest on assumptions. That is the
parent's status, not this leaf's, but it confirms at the top level that no whole-chain
strict closure exists yet.

Reminder on what chemlean proves here: `@theorem` only checks that a Python function
returns `True` (language spec, "Unit tests"). Every theorem in this file is a
finite-rational arithmetic check at the single instantiation
`rho=1/8, k0=1, Lambda_-=1/2, Lambda_+=2, d0=1/1024`. It does not check the general
statement in the `.md`. So the `.md` hand proof, not the passing program, is what carries
the claim.

## The reported correction `q_s = w^3 u` — verified, and its use is correct

The author reports the derivative correction `q_s = w^3 u` (not `w*u`). This is right,
and I checked both the algebra and the step it feeds.

Algebra (`.md` lines 143-149). With `w = sqrt(a)`:

- `q_F = (ar/w) u` from (K): `(ar/w) u = a(-sinE (b/e) + sqrt(1-e^2) cosE (k x b/e))`,
  which is exactly `dq/dE`.
- `F_s = a/r`: `dE/dM = a/r` (Kepler), `dF/dt = dE/dt = a^(-1/2)/r`, `dlambda/dt = a^(-3/2)`,
  so `dF/dlambda = a/r`.
- Therefore `q_s = q_F * F_s = (ar/w)(a/r) u = a^2 u / w = a^(3/2) u = w^3 u`.

`w*u` would be wrong by a factor `w^2 = a`; the exponent is pinned in the program at
`a=4, w=2`, where `w^3 u = 8u != 2u = w u` (`.chem.py` lines 213-219, verified by hand).

Use in the proof. The vector field `X_I = w^3 (u, -q/r^3)` is the Kepler field
`(u, -q/r^3)` scaled by `dt/dlambda = a^(3/2) = w^3`, i.e. `dq/dlambda = u * a^(3/2)`,
`du/dlambda = -q/r^3 * a^(3/2)`. So `T_s` (shift `lambda -> lambda+s`) has exactly the
velocity field `X_I`, and ODE uniqueness (`.md` lines 149-152) identifies `T_s = g_s`.
The algebra and this identification are correct.

## The author's two named fixes — verified

- **Section 6 inclusion reversal** (`.md` lines 414-420, `.chem.py`
  `a_fixed_chart_polydisc_does_not_fit_the_shrinking_forward_tube`). The old
  `R_(sigma_F d) subset R_(C_I sigma')` is refuted: a fixed rational frame rotation of
  `(ehat,nhat)` moves `Y` by a d-free relative amount `2(1-cos t)`, which exceeds
  `(sigma_F d)^2` for small `d`. The replacement target is the d-free relative induction
  tube (19). This is sound.
- **Constant collection** (`.md` sections 3-4, `.chem.py` `the_forward_constant_recipe_closes`,
  `the_inverse_constant_recipe_closes`). `C_F`, `C_I`, `sigma_F`, `sigma_I` are now given
  as finite mass-only recipes, and the program confirms `C_F*sigma_F = 1/100 = sigma'_cap`.
  The two errors the `.md` header names are genuinely repaired.

## Earlier issue list, item by item

The earlier list is `h4-k1-data-angle-arc-interface-review.md` (items 1-6). Checked
against the current files:

1. **`sigma_D` definition — NOT repaired (gap).** `sigma_D` is used but never defined.
   It appears only in `.md` lines 393-403 (`T_(sigma_D/8)`, `T_(sigma_D/2)`), with no
   "where `sigma_D` is ..." clause and no identification with the `sigma` of
   `r3-k1-data-d-free-induction-constants`. The same section instead writes `T_tau(c)`
   (line 391, (17)), so the tube is named with two different letters and only one is
   bound. That `T_(sigma_D/2)` is verbatim the d-free induction theorem's domain remains
   a hand join.

2. **Symbol collisions — NOT repaired (gap).** No symbol table was added and the
   overloaded names remain. `A`: `A=e cosE` (line 109), `A=(21/10)sqrt(8 rho)k0`
   (line 211), note-95 `A=V x h/k0-N` (line 317). `B`: `B=e sinE` (line 109) vs `B_e`
   (line 225). `E`: eccentric anomaly (line 104) vs `E=N.(ehat+i nhat)` (line 236).
   `F`: `F=varpi+E` (line 104) vs the forward constants `C_F,...`. `v`: outer velocity
   (line 50, `|v|` in (4)) vs the contract's `v=(C-sigma p)/p^2` (line 337). `tau`:
   energy (line 50) vs `T_tau(c)` (line 391). `K`: `k0` "called `K` in the force"
   (line 47) vs `k=s/|s|`. This is the item the earlier reviewer asked to fix with a
   table or renames; neither was done.

3. **Circular-orbit Jacobian — partly repaired (partial).** Section 1.1 (lines 117-139)
   now gives the linear map `dq=(A-aK)N+al T`, `du=-(H+l)/sqrt(a) N +(2aK-A)/(2a^(3/2)) T`,
   derived from `delta a` and `db`, and the program checks the 4x4 eccentricity block
   (`the_inner_kepler_identities_are_polynomial`, lines 220-234) at `a=1` and `a=4`.
   But the claim that the "semimajor-axis, longitude, and sphere blocks are non-singular
   as well" (line 130) is still asserted, not derived, and the full 6x6 Jacobian is not
   built. The earlier reviewer's exact objection — "checks a displayed 4 by 4 linear map,
   not the derivative of the actual chart (K)" — is only partly met.

4. **`omega` interval — NOT repaired; the stated interval is false.** `.md` line 174:
   "On the real box `1.07<omega<1.35`". The real box is `a in [7/10,13/10]` (line 66) and
   `omega=a^(-3/2)`, whose true range is approximately `[0.6747, 1.7075]`
   (`0.7^(-3/2)=1.7075`, `1.3^(-3/2)=0.6747`). The stated interval `[1.07,1.35]`
   corresponds to no sub-box of `[7/10,13/10]`. The conclusion (no small divisor) does
   survive, because the true range is bounded away from zero, but the sentence as written
   is a false statement and is unverified by the program (no `omega` occurs in the
   `.chem.py`).

5. **Program docstring overstatement — partly repaired (partial).**
   `the_inner_kepler_identities_are_polynomial` (`.chem.py` lines 190-198) still opens
   "The regularized inverse satisfies `q.q=r^2` and `u.u=2/r-1/a`", while the body only
   checks the polynomial identity `a(B0^2+1-kappa^2-eta^2)=2r-r^2/a` in
   `kappa,eta,cosF,sinF` — it never forms a `(q,u)` from (K). The added closing sentence
   "This is the identity used in section 1" is more honest, but the opening claim is
   still stronger than what the program checks. Neither branch of the earlier reviewer's
   instruction (check the actual (K)/(L) substitutions, or narrow the docstring) was
   fully taken.

6. **Remaining hand joins — NOT repaired (gap).** `.md` line 13 asserts "There are no
   read-only chart joins and no named `sorry` in this version." The earlier reviewer's
   item 6 lists `C_ev`, `C_T`, `C_w`, `C_r`, `C_Y`, `C_V`, plus the IFT, flow, and slice
   steps, as hand steps that no program checks. Those steps are still only hand-derived:
   the program checks finite rational instantiations, not the general inequalities, and
   no per-step "open join" register was added. The flat "no ... joins" claim therefore
   overstates the file's completeness and conflicts with the earlier list.

## Cross-cutting checks the task asked for

- **Theorem-to-theorem dependencies.** No theorem in the `.chem.py` calls another, and
  there is no `use(...)` of any other leaf; each is a self-contained boolean over exact
  rationals. No circular dependency exists. (The costs of this: the theorems build no
  shared lemma, so a false constant recipe cannot be caught by composition.)
- **Exact hypotheses/conclusions.** For the checked instances the statements match the
  `.md`: `the_lambda_band_is_proved_on_the_enlarged_real_set` checks `13/10 <= (5/4)^2`,
  `(2/5)(5/4)=1/2`, `1/2=Lambda_-`, `3/2<=Lambda_+`, and `16 d0 Lambda_+^2 <= rho k0^2/2`;
  `direction_I_enters_the_actual_induction_tube` checks the four ratios (18) and the
  order-`d` theta radius at `d in {d0, d0/2, d0/100}`. These agree with `.md` lines
  69-72, 185-203, and 391-411. The general forms remain hand statements.
- **Strict-closure status.** Honestly marked. `.md` lines 6-7 and 434-435 state the leaf
  is "proved as an interface theorem; not strictly closed" and needs a second-agent
  whole-chain check. That matches `H-ROUND3.md`, which records no k1 leaf as strictly
  closed. The leaf does not overclaim closure.

## Verdict

**gap.** The reported correction `q_s = w^3 u` is correct and correctly used, and the
two errors the `.md` header names (section-6 inclusion, uncollected `C_F/C_I`) are
genuinely fixed. But the interface is **not strictly closed**: `sigma_D` is undefined
(needed at `.md` 393-403), the overloaded symbols were not disambiguated, the `omega`
interval at `.md` line 174 is a false statement, the inner-identity docstring still
overstates what the program checks, and the file's claim of "no read-only chart joins"
is not backed by a per-step join register. One statement (the `omega` interval) is
literally false, but it does not falsify the interface theorem — its conclusion (no
small divisor) survives — so the verdict is gap, not refuted. The leaf should be
renamed/repaired to define `sigma_D`, correct `omega` to `[2/3, 12/7]` (or the exact
`[0.6747,1.7075]`), narrow the docstrings, and either discharge or list the remaining
hand joins as open, before any strict-closure claim is made.
