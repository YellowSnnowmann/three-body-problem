# Focused independent recheck: H5 extended-cylinder micro-lemma and parent wiring

Recheck of the corrected [h5-extended-cylinder-lipschitz.md](h5-extended-cylinder-lipschitz.md)
and its wiring into the two-sided H5 child. No proof or ledger was edited, no agent was launched,
and no commit was made.

## Verdict

**The corrected micro-lemma remains sound. `strict_closed: true` for this micro-lemma only, under
its explicit (D1)/(G1) antecedents.** All three requested corrections are present and mathematically
adequate. The forward/inverse estimates and `bL < a` margin are unchanged and correct.

**The whole child correctly remains `strict_closed: false`; no parent promotion has occurred.** The
wiring is not fully clean, however. The parent and assembly sometimes omit the still-unshown
(D1)/(G1) antecedents, and several stale phrases still call J3 a read join or an open requirement.
Those are documentation/dependency-wiring defects, not a counterexample to the micro-lemma.

## Sources checked

* Corrected `h5-extended-cylinder-lipschitz.md`, all 216 lines.
* `h5-two-sided-zero-threshold-decay.md`, all 202 lines, including its join list, status, section 5
  and unshown-step ledger.
* `h5-note184-source-audit.md`, all 319 lines, including the retained historical B.3/B.4 text and
  updated strict-closure table.
* `h5-two-sided-zero-threshold-decay-strict-assembly.md`, all 201 lines, including the later update,
  requirements table, read-join list and closure conditions.
* `h5-two-sided-zero-threshold-decay-strict-assembly.review.md`, checked for stale live warnings.
* `CONTINUE.md`, the current strict-count and H5 handoff paragraphs.
* Note 184 and the first independent review were read in the immediately preceding review pass; the
  relevant source definitions and estimates were checked again against the corrected formulas here.

No external source or float computation was used.

## 1. The three proof corrections

### D1 now uses the source's scaled variables

(D1) now bounds `D_(lambda,T) A`, matching note 184's `x=(lambda,T)`, `T=t/p^12`. The chain rule
still gives

    d_T [sigma(p^12 T)/p^12] = sigma'(p^12 T),

so there is no hidden `p^-12`. The resulting base and normal estimates and the graph-composition
estimate are unchanged.

### G1 now has the available graph regularity

(G1) now says `h in C^5` and `||h||_{C^5} <= p^M`, matching note 184's `C^5` limit. This supplies
both `|h| <= 1` and `||Dh|| <= p^M`; no sixth derivative is used anywhere.

### The `K=0` threshold is now well formed

Both entries with `K` in the denominator are omitted when `K=0`, leaving `0<p<1`. For `K>0`, the
same displayed threshold gives `Kp^9<1/2` and `2Kp^4<kappa_1`. The algebra remains

    bL = 2Kp^9,    a = kappa_1 p^5,
    2Kp^4 < kappa_1  ==>  bL < a.

The inverse estimate still uses `ell=Kp^9<=1/2` and
`(1-ell)^-1 <= 1+2ell`; global Banach bijectivity and quotient descent are unaffected by the edits.

## 2. Parent wiring findings

### Finding 1: the parent's unshown-input list is too short

In `h5-two-sided-zero-threshold-decay.md`:

* Lines 75-77 say the child is conditional on J1, J2 and J4-J6 and call J3 strict with explicit
  fixed-band antecedents.
* Lines 197-201 say the unshown steps are J1, J2 and J4-J6, while J3 is proved.

This omits **(D1) and (G1) themselves**. The strict micro-lemma proves an implication from those
inputs; it does not prove the fixed-band return-map estimates or the invariant graph's existence.
Those inputs are not J1 (the section-5 growth rows) or J2 (the base defect). They remain unshown
source dependencies when the child applies the micro-lemma.

The accurate parent status is therefore conditional on J1, J2, J4-J6 **and the micro-lemma's
(D1)/(G1) antecedents**. Removing the old J3 smoothing join is correct; removing all mention of its
antecedents from the unshown-input ledger is over-strong. This does not change the child's already
false strict status.

The same omission appears in `h5-note184-source-audit.md` lines 305-312, whose child reason names
only J1/J2 as remaining source joins. It should also retain the fixed-band return-map and graph
inputs as source dependencies.

### Finding 2: the assembly still contains stale statements that J3 is open or read-only

In `h5-two-sided-zero-threshold-decay-strict-assembly.md`:

* Lines 10-11 still say the child rests on read-only source joins “J1 to J5”.
* Lines 47-48 still say the child's own status line reads “conditional on J1 to J6 only”; that is no
  longer the current child text.
* The requirements table at lines 104-105 still lists J3 provenance as something needed for both
  halves of Part B, without marking it supplied by the new micro-lemma.
* Line 166 still says Parts B and C rest on “the read joins J2 and J3 and on orbit existence”.
  J3 is no longer a read join, and the micro-lemma's global homeomorphism supplies orbit existence
  under the same antecedents.
* The closure recipe at lines 195-197 correctly says J3 is supplied, but should also say that
  closing the whole child requires discharging (D1)/(G1), not merely J1/J2 and J5/J6.

The later update at lines 13-16 and the replacement J3 bullet at lines 141-144 are correct, but they
do not neutralize these contradictory live statements.

### Finding 3: the parent's source and join headings are stale

The child now links and relies on the extended-cylinder micro-lemma, but its source paragraph at
lines 31-36 still says “No other source was read” after naming only note 184 section 5 and
`b_polar_shadow.chem.py`. It should name the micro-lemma and the note-184 section-3 inputs.

Likewise, the heading “Joins made by reading” now contains item J3, which is instead a strict proved
dependency. The clean wiring is to separate J3 from the remaining read joins and carry its explicit
antecedents alongside them.

### Finding 4: older warnings should be marked historical, not current

The source audit's retained B.3 text at lines 187-192 says the child's current section 5 warns that
J3 “may be ill-posed”. The corrected child no longer says that. The audit's summary at lines
289-293 also refers to “the leaf's worry”. These are harmless if explicitly treated as provenance,
like the retained B.4 gap, but currently read as live descriptions.

The older `h5-two-sided-zero-threshold-decay-strict-assembly.review.md` similarly retains its J3
possibly-ill-posed warnings and lists J3 among residual read joins. It is a review of the earlier
assembly and need not be rewritten as mathematics, but it should not be cited as a current blocker
without a superseded/historical label.

### Finding 5: minor over-attribution inside the micro-lemma

Lines 193-194 say “bounded displacement also supplies the global orbit existence”. Bounded
displacement alone does not supply backward iterates. The just-proved **global homeomorphism** does.
The conclusion is correct, and the assembly uses the correct homeomorphism wording; only this one
phrase attributes it to the wrong property.

## 3. Wiring that is correct

* The parent identifies J3 as the base/graph map, not the full hyperbolic return map.
* The explicit Lipschitz constant and strict margin are transcribed correctly.
* The fixed-band and `C^5` graph hypotheses are at least named wherever J3 is introduced.
* The assembly retains the symbolic-exponent, `exp`/`log`, and pointwise-family blockers.
* Both the child and the source-audit table keep `strict_closed=false` for the whole child.
* `CONTINUE.md` adds exactly one strict H micro-lemma, retains zero closed tree nodes, and explicitly
  denies closure of the two-sided H5 child. That is the correct promotion boundary.

## Final status

* Micro-lemma soundness: **confirmed after the three corrections**.
* Micro-lemma `strict_closed`: **true**, conditional exactly on (D1)/(G1) and the stated smallness.
* Whole two-sided H5 child `strict_closed`: **false**.
* Parent/assembly wording: **needs the dependency and stale-language corrections above**, especially
  restoring (D1)/(G1) to every list of unshown inputs. No mathematical gap in the micro-lemma was
  found.

No chemlean run was needed because this recheck writes only Markdown and changes no program. No
parent, child, proof, source note or canonical theorem was promoted or edited.
