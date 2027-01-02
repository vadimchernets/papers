# The Verifiable Architecture Checklist
### A one-page rubric for assessing how much of an AI assistant or agent system's trustworthiness can actually be independently checked

**Version 0.4 · CC-BY 4.0**
**Derived from two working papers:** Chernets, V. (2026). *Architectural Trust.* SSRN Working Paper, https://ssrn.com/abstract=7191261 — and *The Missing Variable in AI-Assisted Litigation.* SSRN Working Paper, https://ssrn.com/abstract=7120940
**Cite as:** Chernets, V. (2026). *The Verifiable Architecture Checklist* (Version 0.4). https://github.com/vadimchernets/papers/blob/main/architectural-trust/verifiable-architecture-checklist.md

---

### Why this exists

When an AI system produces a **consequential decision** — one where the stakes are high, the action is hard to reverse, or the output is presented as something to rely on — the safest question is not *"How confident is the model?"* Self-reported confidence is not, by itself, a reliable indicator of correctness. The better question: **which properties of the architecture around the model can a third party actually inspect and verify?**

Score each item **Yes / Partial / No** (or **N/A** where marked).
- **Yes** = substantially present and independently checkable by someone other than the provider.
- **Partial** = present but incomplete, conditional, or resting in part on the provider's assertion.
- **No** = absent, or asserted but not meaningfully verifiable.

The goal is not a total score. It is a map of where trustworthiness can be independently checked and where the user must still rely on the provider's word.

## A. Independence — independent cross-checking

**1.** Is each consequential decision checked by **at least one separate system** (e.g., a different model family or vendor)? *(Necessary but not sufficient — see item 3.)*

**2.** When the checks disagree, is that **disagreement surfaced to the user** — not hidden or silently averaged into one confident answer?

**3.** Is the claim of independence **measured, not just asserted** — e.g., error correlation across checkers on held-out questions, or a nontrivial disagreement rate on a known hard/failure set, plus documented differences in base models, training data, retrieval, and tools (guarding against shared blind spots)?

## B. Evidence — a record you can check

**4.** Is there a **tamper-evident record sufficient to reconstruct and inspect** the decision — the systems that participated, the **model / tool / index versions used**, and the sources cited, **with those sources checkable as real and as actually supporting the claim** (not merely named)?

**5.** Can a defined third party — **user, opposing party, court, or independent auditor** — **verify relevant parts of that record without trusting the provider's word** (**verification-transparency**), rather than only being told that AI was involved (**disclosure-transparency**)?

**6.** *Where outcomes are later observable:* are **confidence claims recorded and testable** against those outcomes, so calibration can be audited? *(Mark N/A where outcomes are not observable.)*

## C. Neutrality — conflicts of interest

**7.** Is the layer that **evaluates or arbitrates the decision structurally separated** from parties that benefit from a particular **model, vendor, product, or recommended action** — with any remaining conflicts disclosed?

**8.** Are the system's **data uses, incentives, and conflicts disclosed and auditable** from the record, an explicit policy, or the governance structure — for example, objectives set for accuracy and user benefit rather than steering toward sponsored outcomes — **rather than merely asserted**?

## D. Human deferral — an operational safeguard

*(Deferral is a safeguard layered on top of the three architectural properties above — it draws on the access-to-justice setting of the second paper — not a fourth component of the construct.)*

**9.** Does the system **defer to a human at defined triggers** — high stakes, low agreement among checkers, insufficient or unverifiable evidence, or irreversible action?

**10.** Is **each deferral logged**, so an auditor can check whether the system deferred when its own rules required it to?

**11.** On deferral, is the human handed the **underlying disagreement and record** (not an already-averaged answer) with **real authority to stop or change the action** — and can the **user themselves stop or contest** a decision, with that request logged?

---

### Boundary caution — do not skip

**Agreement is not proof of correctness.** Independent checkers can share training blind spots, data dependencies, or tools and converge on the same error — and surfacing agreement can even make a user *more* likely to accept a confident but incorrect answer.

Independent cross-checking **detects some classes of error; it does not guarantee truth.** Weight agreement accordingly; never treat consensus as certainty.

### How to read your result

A system that scores mostly **"No"** leaves key parts of its trustworthiness **on the provider's word.** A system that scores mostly **"Yes"** exposes more of those claims to independent checking.

The checklist does **not** measure whether the underlying model is correct, intelligent, or generally safe. It measures something narrower: **how much of the basis for trusting the system can actually be inspected and verified by someone other than its provider.**
