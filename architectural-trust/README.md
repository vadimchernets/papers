# Architectural Trust: Why Consumer Trust in Agentic Commerce Migrates from AI Models to Verifiable Architecture

**Vadym Chernets**, PhD, AI systems architect · ORCID [0009-0007-4845-3163](https://orcid.org/0009-0007-4845-3163)

**NeurIPS 2026:** Two follow-up papers built on this study's blind multi-model collection were accepted (poster) at NeurIPS 2026 workshops: [Verification Theater (Who Verifies the Agents?)](https://neurips.cc/virtual/2026/loc/sydney/173020) · [Weakly Discriminative… Self-Confidence in LLM Evaluation (TAE)](https://neurips.cc/virtual/2026/178299)

Agentic commerce turns AI from an advisor into a transacting party, collapsing search, comparison, cart, and payment into a single delegated act and removing the review points where humans once caught errors. It arrives at an awkward moment: sixty percent of UK consumers surveyed say they would abandon an AI shopping agent after a single mistake, and most would trust no organization at all to run one on their behalf. This paper introduces *architectural trust*. As consumers delegate consequential decisions to AI agents, I argue, warranted trust migrates from the properties of the AI model to the verifiable architecture of the service above it. The constructs already available attach trust to organizations, to a single automated system, or to algorithmic advice, and none of them makes the decision-producing process verifiable by the truster under autonomous delegation. Architectural trust fills that gap with three checkable properties: diversity (independent models whose agreement calibrates confidence and whose divergence is surfaced), evidence (tamper-evident, replayable decision records), and neutrality (auditable independence from any vendor, merchant, or outcome).

## Where this paper lives

| | |
|---|---|
| **Version of record** | [SSRN 7191261](https://ssrn.com/abstract=7191261) · DOI [10.2139/ssrn.7191261](https://doi.org/10.2139/ssrn.7191261) |
| **Archived, citable** | [github.com/vadimchernets/papers/tree/main/architectural-trust](https://github.com/vadimchernets/papers/tree/main/architectural-trust) — concept DOI, always resolves to the latest version |
| **Readable HTML** | [https://polyhelper.ai/research/architectural-trust/](https://polyhelper.ai/research/architectural-trust/) |
| **Full text here** | [paper.md](paper.md) |
| **PDF here** | [architectural-trust.pdf](architectural-trust.pdf) · 4.4 MB |
| **Decision-receipt code** | [decision-receipt/](decision-receipt) |

The same text is on four surfaces so that it can be reached when one of them cannot serve it. SSRN holds the version of record; cite that one. SSRN also disallows AI crawlers site-wide in its `robots.txt`, which is why these mirrors exist.

## Code (reference implementation)

An open-source reference implementation of cross-lab verification on a smartphone (ChatGPT and Claude side by side; no server, no API key): [github.com/vadimchernets/poly-duo](https://github.com/vadimchernets/poly-duo) · [polyhelper.ai/duo/](https://polyhelper.ai/duo/). Its modes are not evaluated in the paper.

## Code (agent decision receipt)

The reference verifier, JSON Schema, and three example receipts for the agent decision receipt specified in the section "Decision evidence at dispute time": [decision-receipt/](decision-receipt). Run `node verify.mjs` and `node bench.mjs` (Node.js 18 or later, no dependencies); the output is in [decision-receipt/RESULTS.md](decision-receipt/RESULTS.md).

## Keywords

architectural trust; trust migration; agentic commerce; AI agents; consumer trust; consumer delegation; multi-model orchestration; decision evidence; verifiable AI; dispute resolution; agent decision receipt

## Licence

Text and figures CC BY 4.0, matching the GitHub copy. The SSRN copy is governed by the licence granted there.
