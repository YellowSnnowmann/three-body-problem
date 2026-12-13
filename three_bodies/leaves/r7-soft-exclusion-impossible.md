# r7-soft-exclusion-impossible

Status: **proved-conditional, with the statement corrected.** The impossibility claim (sections 2
and 4) is proved by hand and rests on nothing cited. The dynamical facts in section 3 are
cited, not read, and nothing in the impossibility claim rests on them. Two parts of the
statement as given are wrong or too strong; section 1 says which.

Files: this note and `r7-soft-exclusion-impossible.chem.py`
(`uv run chemlean --sorries` lists 3 named sorries: one standard fact, two cited facts).

## Joins by reading, and sources

- J1. "A measure argument" is made exact in section 2 (it uses Z only through its Lebesgue
  measure class). That this is what R's "soft" route would need is a reading of LEAF_B.md,
  T3 row ("exceptional sets of zero measure can contain every rational point"). Read.
- J2. The dimension count (planar, 12, 8, 6, 5) is by hand and uses only the standard
  reduction by the centre of mass, energy, angular momentum and rotation. The program only
  adds the numbers.
- J3. Node R as stated in LEAF_B.md (read). I take Z to be the "no return, last outward leg"
  case in its parabolic form: NOHIT and a final departure with speed tending to zero.
- Chazy 1922 (final motions): **not read, named only.**
- McGehee 1974 (triple collision) and the later parabolic-orbit work in the same blown-up
  coordinates: **not read, named only.** I do not know which paper proves which statement.
- Marchal and Saari 1976 (escape and parabolic sets): **not read, named only.**
- Note 143: header and section 1 read. It builds an orbit with arbitrarily high returns
  (kind O), not a parabolic escape. **It does not give Z.** The task text cites it for existence
  of Z. That is a mismatch and is dropped here.
- Notes r3 (`r3-grid-approximation.md`): header read. It is the arithmetic route that the
  conclusion points to. Nothing here depends on it.

## 1. What is wrong in the statement as given

1. **"Fixed rational (E,L)" does not give a null slice.** The cited measure result is a
   statement about the whole phase space: the set Z_all of all parabolic-escape starts is null
   there. By Fubini, the slice of Z_all on the shell {E=e, L=l} is null in the shell for
   **almost every** (e,l). It need not be null for a given (e,l). A single shell is itself a null
   set of the (E,L) plane, so Fubini says nothing about it. Example in the plane: Z_all =
   {x = 1/2} is null, and its slice on the shell x = 1/2 is the whole shell. So "Z is null on
   the shell for rational (E,L)" is **not** implied by Marchal-Saari. It needs the stable
   manifold structure (section 3), which is cited and not read.
2. **Rational data and rational (E,L) are different.** The initial data of LEAF_B are rational
   positions and velocities. Then E contains terms 1/|q_ij|, with |q_ij| a square root of a
   rational. So E lies in a field of square roots and is usually irrational. A shell with
   rational (E,L) may contain few or no rational starts. R is about rational starts, not rational
   shells. The corrected object is the set Q_data of rational starts, which is countable, and
   the question is whether Z meets it.
3. **Existence of Z is not from note 143.** See the sources. Existence of Z on each shell is
   cited from Chazy and McGehee, not read. The impossibility claim does not need it.

## 2. The impossibility claim (proved)

Let S be any set of phase-space points (the reduced phase space is a real manifold, with
Lebesgue measure class in charts). Let C be a countable set of points. Write
mu for the Lebesgue measure class.

**Lemma 1.** A countable set C is null.
*Proof.* Write C = {c_1, c_2, ...}. For eps > 0 cover c_n by a ball of measure at most
eps / 2^n. The total measure is at most eps. So C is null. ∎

**Lemma 2 (insensitivity).** If Z is null, so are Z ∪ C and Z \ C, for every countable C.
*Proof.* Subsets of null sets are null. Finite or countable unions of null sets are null, and
Z ∪ C is the union of Z and C, both null. Z \ C is a subset of Z. ∎

**Theorem (no measure-only exclusion).** Let Q_data be the set of rational starts (countable). Let
Z be the set from node R. Suppose a proof of "Z ∩ Q_data = ∅" used about Z only that Z is null (or
that Z is a countable union of null sets, or that Z is a subset of a null set of any given
kind closed under countable change). Then the same proof would show "Z' ∩ Q_data = ∅" for
Z' = Z ∪ Q_data. But Z' is null by Lemma 2, and Z' ∩ Q_data = Q_data, which is nonempty. So the
proof proves a false statement. Hence no such proof exists.
*Proof.* Lemma 2 gives that Z' has every property of Z that is "null" or "a
countable-change-closed class" (null, measure zero, Hausdorff dimension at
most d, and so on). The conclusion fails for Z'. A valid argument cannot conclude it. ∎

What is used: Lemma 1 and the fact that Q_data is countable and nonempty (rational starts exist).
Nothing about dynamics, no citation.

**Corollary.** Marchal-Saari (Z_all null) cannot close R. Chazy's classification cannot either,
nor any theorem of the form "the bad set is null, or small in dimension, or of the first Baire
category" for sets closed under countable change. A route to R must use something that
distinguishes Q_data from a general countable set: its arithmetic (heights, algebraic
numbers). This is what notes r2 to r4 do.

**Second form (class with structure).** The reply "Z is not an arbitrary null set but an
immersed submanifold" does not help alone. In R^k the class of immersed hyperplanes holds both
{x_1 = 1/2}, which contains rational points, and {x_1 = sqrt 2}, which contains none. So the class
does not decide membership. What decides it for the real Z is the arithmetic of its defining
equations, which is again the r3 to r4 route.

## 3. Part (a) with hypotheses (conditional, cited, not read)

Fix rational masses m_1, m_2, m_3 > 0. Planar problem. Count: 12 coordinates, minus 4 for the
centre of mass is 8, minus E and L is 6 on a shell, minus rotation is 5.

Define, for a shell Sh(e,l) with e < 0:
Z(e,l) = the set of starts on Sh(e,l) whose orbit is defined for all time, has no collision
(NOHIT), and has one body leaving with speed tending to 0 while the other two stay bound
(zero-speed final departure).

Hypotheses (named; none is shown here):

- **H-exist** (cited, Chazy 1922 / McGehee, not read): Z(e,l) is nonempty for each
  e < 0 and each l that the binary can carry, for fixed masses. My reasoning for plausibility
  only: a binary with energy e_b < 0 and a far body on a parabolic Kepler orbit carry total
  energy e_b and any outer angular momentum. This is a heuristic, not a proof, and
  perturbative existence needs a stable manifold theorem at infinity.
- **H-stable** (cited, McGehee style blow-up, not read): Z(e,l) is a union of
  stable sets of the non-hyperbolic equilibria at infinity. Each is an immersed submanifold
  of codimension at least 1 in the shell (the outer relative energy is 0, one condition).
  The equilibria at infinity form a continuum, so a union over them is not null just because
  each piece is. Nullness needs the whole union to sit in a countable union of codimension
  >= 1 immersed pieces (or a fibration argument). That is part of what H-stable must say.
- **H-null** (cited, Marchal and Saari 1976, not read): Z_all is null in the reduced phase
  space. Under H-stable in the countable form above (not implied by H-null), each Z(e,l) is null in
  Sh(e,l) for every (e,l), not just almost every.

**Statement (a), corrected.** Under H-exist and H-stable, Z(e,l) is a nonempty, codimension at
least 1, Lebesgue-null subset of the shell. Under H-null alone one has only: null for
almost every (e,l) (section 1, item 1).

## 4. Part (b): what is and is not claimed

Proved (section 2): null-ness, dimension, or codimension of Z cannot show Z ∩ Q_data = ∅.

**Not claimed:**

- That Z contains a rational start. I do not know. Nobody is known to know.
- That Z contains no rational start. This is the content of node R at rational input and is open.
- That Q_data is dense in Z or in any shell. Rational starts need not be dense on a shell,
  because the energy of a rational start is a combination of square roots.
- That any of H-exist, H-stable, H-null holds or has been checked.
- That R is true or false. The result is only that R is not a null-set statement.
- Anything about positive-measure or generic claims. A measure argument may still show
  that "almost every start" behaves. R is about every rational start.

## 5. What a future attempt should read as the rule

Do not replace r4 by a measure argument. If a proposed argument would stay true after adding
a countable set of points to Z, it does not prove R.

Remaining sublemmas (none proved here):

1. H-exist, shell by shell, with the actual parameter ranges (needs reading Chazy / McGehee).
2. H-stable, with the codimension count in the shell.
3. Whether Z meets the rational starts at all (the arithmetic question for r3 to r4).
